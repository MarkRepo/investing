"""prism radar（行业雷达）的零-LLM 数据层。

radar 在 prism 上游，负责「根据世界局势 + 行业跟踪筛出未来 1–2 年可能 5 倍的行业」，
立项后交给现有 prism industry 链路。本模块只做文件 CRUD、状态机、封印闸门、
行情位置计算与输入新鲜度读取；所有判断在对话里做（prism 铁律）。
设计：docs/superpowers/specs/2026-10-31-prism-radar-design.md

数据目录 prism/radar/：
  universe.yaml    行业宇宙   {updated, industries: [{slug, name, market, archetypes, etf, prism_topics, surf_themes}]}
  state.yaml       候选状态机 {updated, candidates: {slug: {status, since, reason, topic_slug?, history: [...]}}}
  indicators.yaml  领先指标   {updated, indicators: [{id, industry, name, source, cadence, heat_rule, drop_rule, readings}]}
  log.md           前向日志（只追加）
  scans/{date}/    drivers.md（看行情前写）、_seal.json、scores.yaml、report.md

与 surf 的边界：只读 surf/scans/*/matrix.yaml，不 import surf、不写 surf。
"""
from __future__ import annotations

import hashlib
import json
from datetime import date, datetime, timezone
from pathlib import Path

import yaml

_PRISM_ROOT = Path(__file__).resolve().parent.parent
_RADAR_ROOT = _PRISM_ROOT / "radar"
_SURF_SCANS = _PRISM_ROOT.parent / "surf" / "scans"

ARCHETYPES = ("supply_demand", "s_curve", "policy_geo", "catalyst", "turnaround")
MARKETS = ("CN", "US", "CN/US")
ETF_MARKETS = ("CN", "US")

# 硬否决阈值（spec §4.2）
PRICED_RET250 = 150.0
PRICED_POS = 85.0
SMALLCAP_CN = 300e8
SMALLCAP_US = 50e8
PURITY_MIN = 0.5
MIN_PURE_NAMES = 3

# 过期 / 冷却（spec §3、§5）
SURF_STALE_DAYS = 14
MACRO_STALE_DAYS = 30
REVIVE_COOLDOWN_DAYS = 30


def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def _read_yaml(path: Path) -> dict:
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def _write_yaml(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        yaml.safe_dump(data, f, allow_unicode=True, sort_keys=False)


# ---------- universe ----------

def read_universe() -> dict:
    path = _RADAR_ROOT / "universe.yaml"
    if not path.exists():
        return {"industries": []}
    data = _read_yaml(path)
    data.setdefault("industries", [])
    return data


def validate_universe(data: dict) -> list[str]:
    errs: list[str] = []
    seen: set[str] = set()
    for ind in data.get("industries") or []:
        slug = ind.get("slug")
        if not slug:
            errs.append(f"missing slug: {ind.get('name')}")
            continue
        if slug in seen:
            errs.append(f"duplicate slug {slug}")
        seen.add(slug)
        if not ind.get("name"):
            errs.append(f"{slug}: missing name")
        if ind.get("market") not in MARKETS:
            errs.append(f"{slug}: market {ind.get('market')} not in {MARKETS}")
        archetypes = ind.get("archetypes") or []
        if not archetypes:
            errs.append(f"{slug}: archetypes empty")
        for a in archetypes:
            if a not in ARCHETYPES:
                errs.append(f"{slug}: archetype {a} not in {ARCHETYPES}")
        etf = ind.get("etf")
        if etf is not None:
            if not etf.get("code"):
                errs.append(f"{slug}: etf code empty")
            if etf.get("market") not in ETF_MARKETS:
                errs.append(f"{slug}: etf market {etf.get('market')} not in {ETF_MARKETS}")
    return errs


def industry_slugs() -> set[str]:
    return {i["slug"] for i in read_universe()["industries"] if i.get("slug")}


# ---------- state machine ----------

STATUSES = ("watch", "heating", "promoted", "dropped")
_TRANSITIONS = {
    None: {"watch"},
    "watch": {"heating", "dropped"},
    "heating": {"promoted", "watch", "dropped"},
    "promoted": {"dropped"},
    "dropped": {"watch"},
}


def read_state() -> dict:
    path = _RADAR_ROOT / "state.yaml"
    if not path.exists():
        return {"candidates": {}}
    data = _read_yaml(path)
    data["candidates"] = data.get("candidates") or {}
    return data


def _append_log(line: str) -> None:
    path = _RADAR_ROOT / "log.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        path.write_text("# radar 前向日志（只追加，不改历史）\n\n", encoding="utf-8")
    with open(path, "a", encoding="utf-8") as f:
        f.write(line.rstrip("\n") + "\n")


def set_status(
    slug: str,
    status: str,
    *,
    reason: str,
    driver: str,
    today: date | None = None,
    topic_slug: str | None = None,
) -> dict:
    """推进候选状态。非法转移/未知 slug/缺 topic_slug → ValueError，且不写任何文件。

    dropped→watch 复活规则：driver 须不同于最近一次 dropped 的 driver，
    或距那次 ≥ REVIVE_COOLDOWN_DAYS 天（防"淘汰了下月又因同一驱动力回来"空转）。
    """
    today = today or date.today()
    if status not in STATUSES:
        raise ValueError(f"status {status} not in {STATUSES}")
    if slug not in industry_slugs():
        raise ValueError(f"{slug} not in universe.yaml")
    state = read_state()
    cand = state["candidates"].get(slug)
    old = cand["status"] if cand else None
    if status not in _TRANSITIONS[old]:
        raise ValueError(f"{slug}: illegal transition {old}→{status}")
    if status == "promoted" and not topic_slug:
        raise ValueError(f"{slug}: promoted requires topic_slug")
    if old == "dropped":
        last_drop = next(h for h in reversed(cand["history"]) if h["to"] == "dropped")
        elapsed = (today - date.fromisoformat(last_drop["date"])).days
        if last_drop["driver"] == driver and elapsed < REVIVE_COOLDOWN_DAYS:
            raise ValueError(
                f"{slug}: same driver '{driver}' within {REVIVE_COOLDOWN_DAYS}d cooldown "
                f"(dropped {last_drop['date']})")

    cand = cand or {"history": []}
    cand["status"] = status
    cand["since"] = today.isoformat()
    cand["reason"] = reason
    if topic_slug:
        cand["topic_slug"] = topic_slug
    cand["history"].append({"date": today.isoformat(), "from": old, "to": status,
                            "driver": driver, "reason": reason})
    state["candidates"][slug] = cand
    state["updated"] = _now_iso()
    _write_yaml(_RADAR_ROOT / "state.yaml", state)
    _append_log(f"- {today.isoformat()} {slug}: {old}→{status} | {driver} | {reason}")
    return cand


# ---------- leading indicators ----------

_INDICATOR_REQUIRED = ("id", "industry", "name", "source", "cadence", "heat_rule", "drop_rule")
CADENCES = ("weekly", "monthly")


def _read_indicators() -> dict:
    path = _RADAR_ROOT / "indicators.yaml"
    if not path.exists():
        return {"indicators": []}
    data = _read_yaml(path)
    data["indicators"] = data.get("indicators") or []
    return data


def _write_indicators(data: dict) -> None:
    data["updated"] = _now_iso()
    _write_yaml(_RADAR_ROOT / "indicators.yaml", data)


def upsert_indicator(entry: dict) -> None:
    """按 id 覆盖登记；保留已有 readings。缺字段/cadence 非法/industry 不在宇宙 → ValueError。"""
    missing = [k for k in _INDICATOR_REQUIRED if not entry.get(k)]
    if missing:
        raise ValueError(f"indicator missing fields: {missing}")
    if entry["cadence"] not in CADENCES:
        raise ValueError(f"cadence {entry['cadence']} not in {CADENCES}")
    if entry["industry"] not in industry_slugs():
        raise ValueError(f"{entry['industry']} not in universe.yaml")
    data = _read_indicators()
    new = {k: entry[k] for k in _INDICATOR_REQUIRED}
    for i, old in enumerate(data["indicators"]):
        if old["id"] == entry["id"]:
            new["readings"] = old.get("readings") or []
            data["indicators"][i] = new
            break
    else:
        new["readings"] = []
        data["indicators"].append(new)
    _write_indicators(data)


def record_reading(indicator_id: str, *, value: float | str, as_of: str, url: str,
                   note: str = "") -> None:
    if not url:
        raise ValueError("reading requires url (无证据不记读数)")
    data = _read_indicators()
    for ind in data["indicators"]:
        if ind["id"] == indicator_id:
            ind.setdefault("readings", []).append(
                {"value": value, "as_of": as_of, "url": url, "note": note,
                 "recorded_at": _now_iso()})
            _write_indicators(data)
            return
    raise KeyError(indicator_id)


def indicators_for(industry: str) -> list[dict]:
    return [i for i in _read_indicators()["indicators"] if i["industry"] == industry]


# ---------- scans + drivers seal gate ----------

SCAN_KINDS = ("weekly", "monthly")
_DRIVER_SECTIONS = ("宏观", "地缘", "技术", "政策")


class SealError(RuntimeError):
    """drivers.md 未封印 / 封印后被改动 / 骨架未填就封印。"""


def _scan_dir(scan_date: str) -> Path:
    return _RADAR_ROOT / "scans" / scan_date


def _drivers_skeleton(scan_date: str, kind: str) -> str:
    lines = [
        f"# radar 驱动力清单 · {scan_date}",
        "",
        f"- kind: {kind}",
        "- ⚠ 本文件必须在查看任何行情数据之前写完并 seal_drivers()；封印后不得改动。",
        "",
    ]
    for sec in _DRIVER_SECTIONS:
        lines += [
            f"## {sec}",
            "",
            "| 事件 | 证据URL | 受益行业 | 受损行业 | 原型 | 时间窗 |",
            "|---|---|---|---|---|---|",
            "",
        ]
    return "\n".join(lines)


def init_scan(scan_date: str, kind: str) -> Path:
    """建 scans/{date}/ 与 drivers.md 骨架；已存在则不覆盖。"""
    if kind not in SCAN_KINDS:
        raise ValueError(f"kind {kind} not in {SCAN_KINDS}")
    d = _scan_dir(scan_date)
    d.mkdir(parents=True, exist_ok=True)
    drivers = d / "drivers.md"
    if not drivers.exists():
        drivers.write_text(_drivers_skeleton(scan_date, kind), encoding="utf-8")
    return d


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def seal_drivers(scan_date: str) -> dict:
    """给 drivers.md 打封印（sha256 + 时间戳）。读行情的函数据此校验。"""
    d = _scan_dir(scan_date)
    drivers = d / "drivers.md"
    seal_path = d / "_seal.json"
    if not drivers.exists():
        raise SealError(f"{drivers} 不存在，先 init_scan")
    if seal_path.exists():
        raise SealError(f"{scan_date} 已封印，不可重封")
    text = drivers.read_text(encoding="utf-8")
    if any(text == _drivers_skeleton(scan_date, k) for k in SCAN_KINDS):
        raise SealError("drivers.md 未填写")
    seal = {"sha256": _sha256(drivers), "sealed_at": _now_iso()}
    seal_path.write_text(json.dumps(seal, ensure_ascii=False, indent=2), encoding="utf-8")
    return seal


def verify_seal(scan_date: str) -> None:
    d = _scan_dir(scan_date)
    seal_path = d / "_seal.json"
    if not seal_path.exists():
        raise SealError(f"{scan_date} 未封印：先写完 drivers.md 并 seal_drivers()，再看行情")
    seal = json.loads(seal_path.read_text(encoding="utf-8"))
    drivers = d / "drivers.md"
    if not drivers.exists() or _sha256(drivers) != seal["sha256"]:
        raise SealError(f"{scan_date} drivers.md 在封印后被改动")


# ---------- ETF 250 日位置（判"已被定价"） ----------

_US_PROXY = "http://127.0.0.1:7890"
_PROXY_KEYS = ("http_proxy", "https_proxy", "all_proxy", "HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY")
_SPLIT_THRESHOLD = 0.75  # A 股 ETF 单日涨跌受限，单日跌破 25% 只可能是份额折算
_MARKET_CLOSE = {"CN": ("Asia/Shanghai", 15), "US": ("America/New_York", 16)}


class _proxy_env:
    """临时设定代理环境：A 股国内源须清代理，Yahoo 须挂代理。退出时原样恢复。"""

    def __init__(self, use_proxy: bool):
        self.use_proxy = use_proxy

    def __enter__(self):
        import os
        self._saved = {k: os.environ.get(k) for k in _PROXY_KEYS}
        for k in _PROXY_KEYS:
            os.environ.pop(k, None)
        if self.use_proxy:
            for k in ("http_proxy", "https_proxy", "HTTP_PROXY", "HTTPS_PROXY"):
                os.environ[k] = _US_PROXY
        return self

    def __exit__(self, *exc):
        import os
        for k, v in self._saved.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v
        return False


def _fetch_cn_etf(code: str) -> list[tuple[str, float]]:
    """新浪 ETF 日线（未复权），code 形如 sh512480。

    须串行调用：fund_etf_hist_sina 内部 mini_racer 的 V8 isolate 非线程安全。
    """
    import akshare as ak
    with _proxy_env(use_proxy=False):
        df = ak.fund_etf_hist_sina(symbol=code)
    if df is None or df.empty:
        return []
    rows = [(str(d)[:10], float(c)) for d, c in zip(df["date"], df["close"]) if c == c]
    return sorted(rows)


def _fetch_us_etf(code: str) -> list[tuple[str, float]]:
    """美股 ETF：直接调 yfinance adapter，只读不落库。

    不走 run_for_ticker：那条管线会把盘中半成品 bar upsert 进共享 quotes_daily，
    且之后判 uptodate 不再刷新，会污染 /prices 页面。radar 只需要临时序列。
    未收盘 bar 由 etf_position 的 _drop_unclosed 剔除。不做拆分校正（yfinance
    auto_adjust=False 的 Close 已按拆分调整，故无需）。
    """
    from datetime import timedelta
    from app.io.adapters import get_adapter
    end = date.today()
    with _proxy_env(use_proxy=True):
        quotes = get_adapter("US").fetch_daily(code, "US", end - timedelta(days=400), end)
    return sorted((q.date, float(q.close)) for q in quotes if q.close)


def _adjust_splits(rows: list[tuple[str, float]]) -> list[tuple[str, float]]:
    """份额折算前复权：从后往前找单日比值 < 阈值的折算点，之前价格全部乘该比值。"""
    closes = [c for _, c in rows]
    for i in range(len(closes) - 1, 0, -1):
        if closes[i - 1] > 0:
            ratio = closes[i] / closes[i - 1]
            if ratio < _SPLIT_THRESHOLD:
                for j in range(i):
                    closes[j] *= ratio
    return [(d, c) for (d, _), c in zip(rows, closes)]


def _drop_unclosed(rows: list[tuple[str, float]], market: str, now: datetime) -> list:
    from zoneinfo import ZoneInfo
    tz, close_hour = _MARKET_CLOSE[market]
    local = now.astimezone(ZoneInfo(tz))
    if rows and rows[-1][0] == local.date().isoformat() and local.hour < close_hour:
        return rows[:-1]
    return rows


def etf_position(code: str, market: str, scan_date: str, *,
                 now: datetime | None = None) -> dict:
    """代表 ETF 近 250 个交易日的 ret250 / 位置分位。须先封印 drivers（防事后合理化）。

    取数失败返回 {code, market, error}，不抛；上市不足 250 日按实际样本算并给 n。
    """
    if market not in ETF_MARKETS:
        raise ValueError(f"market {market} not in {ETF_MARKETS}")
    verify_seal(scan_date)
    now = now or datetime.now(timezone.utc)
    try:
        rows = _fetch_cn_etf(code) if market == "CN" else _fetch_us_etf(code)
    except Exception as e:  # 网络/源故障：照实返回，由调用方在报告里标注
        return {"code": code, "market": market, "error": f"{type(e).__name__}: {e}"}
    if market == "CN":
        rows = _adjust_splits(rows)
    rows = _drop_unclosed(rows, market, now)[-250:]
    if not rows:
        return {"code": code, "market": market, "error": "no closed bars"}
    closes = [c for _, c in rows]
    lo, hi = min(closes), max(closes)
    pos = 50.0 if hi == lo else (closes[-1] - lo) / (hi - lo) * 100
    return {
        "code": code,
        "market": market,
        "date": rows[-1][0],
        "close": closes[-1],
        "ret250": round((closes[-1] / closes[0] - 1) * 100, 1),
        "pos_pct": round(pos, 1),
        "n": len(rows),
    }


# ---------- 输入新鲜度：surf（可选）+ macro ----------

MACRO_SLUG = "global-macro-rates-liquidity"
MACRO_VARIANT = "opus4.8"


def _names(cells: dict, key: str) -> list[str]:
    return [c.get("name", "") for c in (cells.get(key) or [])]


def latest_surf_scan(scan_date: str, *, today: date | None = None) -> dict | None:
    """读 surf 最新一期 matrix.yaml（只读）。matrix 含价格判断，故须先封印 drivers。

    无任何可读扫描返回 None。surf 停更不影响 radar 运行，只在报告里标过期。
    """
    verify_seal(scan_date)
    today = today or date.today()
    if not _SURF_SCANS.exists():
        return None
    dated = []
    for d in _SURF_SCANS.iterdir():
        try:
            dated.append((date.fromisoformat(d.name), d))
        except ValueError:
            continue
    for scan_day, d in sorted(dated, reverse=True):
        matrix = d / "matrix.yaml"
        if not matrix.exists():
            continue
        cells = _read_yaml(matrix).get("cells") or {}
        age = (today - scan_day).days
        return {
            "date": scan_day.isoformat(),
            "age_days": age,
            "stale": age > SURF_STALE_DAYS,
            "too_early": _names(cells, "too_early"),
            "follow": _names(cells, "follow"),
            "speculation": _names(cells, "speculation"),
        }
    return None


def macro_freshness(*, today: date | None = None) -> dict:
    """macro topic 的 transmission_map：只取 regime 段（体制）+ 过期判断，不取 holdings。"""
    from prism.scripts import macro_registry
    today = today or date.today()
    tm = macro_registry.read_transmission_map(MACRO_SLUG, MACRO_VARIANT)
    if not tm or not tm.get("generated"):
        return {"stale": True, "error": f"{MACRO_SLUG} transmission_map 缺失"}
    generated = str(tm["generated"])
    age = (today - date.fromisoformat(generated[:10])).days
    return {
        "generated": generated,
        "age_days": age,
        "stale": age > MACRO_STALE_DAYS,
        "regime": tm.get("regime") or {},
    }


# ---------- scores.yaml 校验（月扫） ----------

SCORE_STATUSES = ("vetoed", "scored", "not_evaluated")
VETOES = ("priced_in", "no_pure_smallcap", "macro_headwind_financing", "hk_only")
SCORE_ITEMS = ("change_intensity", "elasticity", "unpriced", "macro", "catalyst", "falsifiability")


def validate_scores(data: dict) -> list[str]:
    """月扫 scores.yaml 的契约校验（spec §4.2–4.3）。空表 = 通过。

    schema:
      scan_date: str
      industries:
        - {slug, status: not_evaluated}
        - {slug, status: vetoed, veto: <VETOES>, reason: str}
        - {slug, status: scored, items: {<SCORE_ITEMS>: {score: 0..5, evidence: str, proxy: bool}},
           total: int(=六项之和), counter_evidence: str, archetype?: str, note?: str}
      top5: [slug]            # ≤5，均须 scored 且有 counter_evidence
      dropped: [slug]         # 本期淘汰；为空时必须写 dropped_none_reason
      dropped_none_reason?: str
    """
    errs: list[str] = []
    universe = industry_slugs()
    by_slug: dict[str, dict] = {}
    for ind in data.get("industries") or []:
        slug = ind.get("slug")
        if slug not in universe:
            errs.append(f"{slug}: not in universe.yaml")
        by_slug[slug] = ind
        status = ind.get("status")
        if status not in SCORE_STATUSES:
            errs.append(f"{slug}: status {status} not in {SCORE_STATUSES}")
        elif status == "vetoed":
            if ind.get("veto") not in VETOES:
                errs.append(f"{slug}: veto {ind.get('veto')} not in {VETOES}")
            if not ind.get("reason"):
                errs.append(f"{slug}: vetoed without reason")
        elif status == "scored":
            items = ind.get("items") or {}
            missing = [k for k in SCORE_ITEMS if k not in items]
            if missing:
                errs.append(f"{slug}: missing items {missing}")
            total = 0
            for k in SCORE_ITEMS:
                it = items.get(k)
                if it is None:
                    continue
                score = it.get("score")
                if not isinstance(score, int) or not 0 <= score <= 5:
                    errs.append(f"{slug}: {k} score {score} not int in 0..5")
                    continue
                if score > 0 and not it.get("evidence"):
                    errs.append(f"{slug}: {k} score {score} without evidence")
                total += score
            if not missing and ind.get("total") != total:
                errs.append(f"{slug}: total {ind.get('total')} != sum {total}")
    top5 = data.get("top5") or []
    if len(top5) > 5:
        errs.append(f"top5 has {len(top5)} entries (> 5)")
    for slug in top5:
        ind = by_slug.get(slug)
        if not ind or ind.get("status") != "scored":
            errs.append(f"top5 {slug}: not scored")
        elif not ind.get("counter_evidence"):
            errs.append(f"top5 {slug}: missing counter_evidence（必写反面证据）")
    if not data.get("dropped") and not data.get("dropped_none_reason"):
        errs.append("dropped 为空时必须写 dropped_none_reason")
    return errs


def top_n(data: dict, n: int = 5) -> list[str]:
    scored = [i for i in data.get("industries") or [] if i.get("status") == "scored"]
    scored.sort(key=lambda i: i.get("total") or 0, reverse=True)
    return [i["slug"] for i in scored[:n]]


# ---------- web 视图（/prism/radar 只读） ----------

def list_scans() -> list[str]:
    """scans/ 下的日期目录，新到旧。"""
    d = _RADAR_ROOT / "scans"
    if not d.exists():
        return []
    out = []
    for p in d.iterdir():
        try:
            date.fromisoformat(p.name)
        except ValueError:
            continue
        out.append(p.name)
    return sorted(out, reverse=True)


def _read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8") if path.exists() else ""


def view_model(scan_date: str | None = None) -> dict:
    """组装 /prism/radar 页面数据。scan_date 缺省取最新；指定了但不存在 → KeyError。"""
    scans = list_scans()
    if scan_date is None:
        scan_date = scans[0] if scans else None
    elif scan_date not in scans:
        raise KeyError(scan_date)

    names = {i["slug"]: i for i in read_universe()["industries"]}
    scores: dict = {}
    sealed = None
    drivers_md = report_md = ""
    if scan_date:
        d = _scan_dir(scan_date)
        if (d / "scores.yaml").exists():
            scores = _read_yaml(d / "scores.yaml")
        if (d / "_seal.json").exists():
            sealed = json.loads((d / "_seal.json").read_text(encoding="utf-8"))
        drivers_md = _read_text(d / "drivers.md")
        report_md = _read_text(d / "report.md")
    by_slug = {i.get("slug"): i for i in scores.get("industries") or []}

    def _ind_view(ind: dict) -> dict:
        readings = ind.get("readings") or []
        return {**ind, "latest": readings[-1] if readings else None}

    board: dict[str, list] = {s: [] for s in STATUSES}
    for slug, cand in read_state()["candidates"].items():
        sc = by_slug.get(slug) or {}
        board[cand["status"]].append({
            "slug": slug,
            "name": names.get(slug, {}).get("name", slug),
            "status": cand["status"],
            "since": cand.get("since"),
            "reason": cand.get("reason"),
            "topic_slug": cand.get("topic_slug"),
            "total": sc.get("total"),
            "archetype": sc.get("archetype"),
            "indicators": [_ind_view(i) for i in indicators_for(slug)],
        })

    def _row(i: dict) -> dict:
        return {**i, "name": names.get(i.get("slug"), {}).get("name", i.get("slug"))}

    scored = sorted((i for i in by_slug.values() if i.get("status") == "scored"),
                    key=lambda i: i.get("total") or 0, reverse=True)
    counts = {s: sum(1 for i in by_slug.values() if i.get("status") == s) for s in SCORE_STATUSES}
    return {
        "scans": scans,
        "scan_date": scan_date,
        "sealed": sealed,
        "board": board,
        "top5": [_row(by_slug[s]) for s in scores.get("top5") or [] if s in by_slug],
        "top5_note": scores.get("top5_note"),
        "scored": [_row(i) for i in scored],
        "vetoed": [_row(i) for i in by_slug.values() if i.get("status") == "vetoed"],
        "counts": counts,
        "score_items": SCORE_ITEMS,
        "drivers_md": drivers_md,
        "report_md": report_md,
        "log_md": _read_text(_RADAR_ROOT / "log.md"),
    }
