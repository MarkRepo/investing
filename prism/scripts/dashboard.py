"""Generate prism/dashboard.md — investment decision dashboard.

Usage:
    python -m prism.scripts.dashboard
    python -c "from prism.scripts.dashboard import build; build()"
"""
from __future__ import annotations

import re
import sys
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any

import yaml

PRISM_ROOT = Path(__file__).resolve().parent.parent
DASHBOARD_PATH = PRISM_ROOT / "dashboard.md"


# ── helpers ──────────────────────────────────────────────────────────────────

def _load_sidecar(slug: str, variant: str) -> dict | None:
    path = PRISM_ROOT / "topics" / slug / variant / "outputs" / "07_decision_kit.yaml"
    if not path.exists():
        return None
    try:
        return yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    except Exception:
        return None


def _load_industry_sidecar(slug: str, variant: str) -> dict | None:
    path = PRISM_ROOT / "topics" / slug / variant / "outputs" / "industry_to_arenas.yaml"
    if not path.exists():
        return None
    try:
        return yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    except Exception:
        return None


def _load_arena_sidecar(slug: str, variant: str) -> dict | None:
    path = PRISM_ROOT / "topics" / slug / variant / "outputs" / "peer_matrix.yaml"
    if not path.exists():
        return None
    try:
        return yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    except Exception:
        return None


def _load_macro_sidecar(slug: str, variant: str) -> dict | None:
    path = PRISM_ROOT / "topics" / slug / variant / "outputs" / "transmission_map.yaml"
    if not path.exists():
        return None
    try:
        return yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    except Exception:
        return None


def _load_monitor_queue() -> list[dict]:
    """Read pending proposals from monitor_queue.yaml (daily-monitor staging).

    Read directly (not via monitor.py) to avoid a circular import — monitor.py
    imports dashboard.canonical_variant. Returns only awaiting_confirm proposals.
    """
    path = PRISM_ROOT / "monitor_queue.yaml"
    if not path.exists():
        return []
    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    except Exception:
        return []
    pending = data.get("pending") or []
    return [p for p in pending if p.get("status") == "awaiting_confirm"]


# sidecar 里写的「交易所前缀」≠ 行情 adapter 认的 market。get_adapter 只把
# US / HKEX 路由到 yfinance，其余一律打进 akshare（akshare 只认 A 股）——
# 于是 NYSE_IONQ / NASDAQ_AXTI 这类写法会报 unsupported market。
_EXCHANGE_ALIAS = {
    "NYSE": "US", "NASDAQ": "US", "AMEX": "US", "NYSEAMERICAN": "US",
    "NYSEARCA": "US", "ARCA": "US", "OTC": "US",
    "SEHK": "HKEX", "HK": "HKEX",
    "SHSE": "SSE", "SH": "SSE",
}

# 无前缀 ticker 的市场推断：全字母（可带 . 或 -）按美股处理，如 GPCR / BRK.B。
_US_TICKER_RE = re.compile(r"^[A-Z][A-Z.\-]{0,6}$")


def _resolve_ticker(ticker: str) -> tuple[str, str]:
    """sidecar ticker → (adapter market, 裸代码)。

    ``US_SPCX`` → (US, SPCX)；``NYSE_IONQ`` → (US, IONQ)；
    ``GPCR``（漏写前缀）→ (US, GPCR)；``TSE_5253`` → (TSE, 5253)（adapter 无 TSE，
    原样保留，由 _fetch_price 把失败原因带出去，而不是悄悄换 code 改坏数据）。
    """
    if not ticker:
        return "", ""
    if "_" in ticker:
        market, code = ticker.split("_", 1)
        return _EXCHANGE_ALIAS.get(market.upper(), market), code
    if _US_TICKER_RE.match(ticker.upper()):
        return "US", ticker
    return "", ticker


def _fetch_price(ticker: str) -> dict:
    """Fetch current price via the existing market_data machinery.

    取不到时返回 ``{"error": 原因}``（而不是空 dict），调用方据此把
    「这是 sidecar 快照、实时抓取失败」显式标在仪表盘上 —— 静默回落到
    sidecar 的冻结价会让人以为那是当日收盘。
    """
    if not ticker:
        return {}
    market, code = _resolve_ticker(ticker)
    error = ""
    res: dict = {}
    if not market:
        error = f"无法判定市场（ticker={ticker}）"
    else:
        try:
            from scripts.fetch_quotes_eod import run_for_ticker
            res = run_for_ticker(code, market) or {}
            if res.get("error"):
                error = f"{market} 行情抓取失败：{res['error']}"
        except Exception as e:
            error = f"{market} 行情抓取异常：{type(e).__name__}: {e}"
    fetch_meta = {
        "fetch_status": "error" if error else (res.get("status") or ""),
        "quotes_added": res.get("quotes_added") or 0,
        "refetched_partial": bool(res.get("refetched_partial")),
        "partial": bool(res.get("latest_partial")),
    }
    try:
        from app.io import quotes as quotes_io
        import datetime
        latest = quotes_io.latest_for(code)
        if latest:
            # 丢弃明显过时的行情（超过 60 天）：yfinance 可能把 pre-IPO ticker
            # 匹配到已有老公司，返回数月前的零成交数据，导致显示错误的历史价格。
            raw_date = latest.get("date")
            if raw_date:
                if isinstance(raw_date, str):
                    quote_date = datetime.date.fromisoformat(raw_date[:10])
                else:
                    quote_date = raw_date
                stale_days = (datetime.date.today() - quote_date).days
                if stale_days > 60:
                    return {**fetch_meta, "fetch_status": "error",
                            "error": f"库内行情已 {stale_days} 天未更新（最后 {quote_date}）"}
            return {
                **fetch_meta,
                "close": latest.get("close"),
                "date": str(latest.get("date", "")),
                "pe_ttm": latest.get("pe_ttm"),
                "error": error,
            }
    except Exception as e:
        error = error or f"读取行情库异常：{type(e).__name__}: {e}"
    return {**fetch_meta, "fetch_status": "error" if error else fetch_meta["fetch_status"],
            "close": None, "date": "", "pe_ttm": None, "error": error}


def _locate_zone(price: float, buy_box: dict) -> str:
    """Return buy zone label for a given price."""
    if not price or not buy_box:
        return "unknown"
    strong_max = buy_box.get("strong_buy_max")
    acc_max = buy_box.get("accumulate_max")
    hold_max = buy_box.get("hold_max")
    if strong_max and price <= strong_max:
        return "strong_buy"
    if acc_max and price <= acc_max:
        return "accumulate"
    if hold_max and price <= hold_max:
        return "hold"
    return "above_hold"


def _zone_emoji(zone: str) -> str:
    return {
        "strong_buy": "🟢 强力",
        "accumulate": "🔵 标准",
        "hold": "🟡 观望",
        "above_hold": "🔴 减持",
        "unknown": "⚪ 未知",
    }.get(zone, zone)


def _fmt_price_num(value: Any) -> str:
    """8.5 → '8.5'、14 → '14'、2100.0 → '2100'（去掉无意义的尾零）。"""
    if value is None:
        return ""
    try:
        num = float(value)
    except (TypeError, ValueError):
        return str(value)
    return f"{num:.2f}".rstrip("0").rstrip(".")


def _buy_box_bands(buy_box: dict | None) -> list[str]:
    """把 buy_box 拆成决策清单的四列：[强力买入, 标准买入, 观望, 减持]。

    统一口径（改列时必须与详情卡同步）：
      强力买入 ≤ strong_buy_max
      标准买入 accumulate_min – accumulate_max
      观望     hold_min – hold_max
      减持     > hold_max
    缺档位写 '—'，只有上界的写 '≤ X'（部分 sidecar 不填 _min）。
    """
    if not buy_box:
        return ["—", "—", "—", "—"]
    strong = _fmt_price_num(buy_box.get("strong_buy_max"))
    acc_min = _fmt_price_num(buy_box.get("accumulate_min"))
    acc_max = _fmt_price_num(buy_box.get("accumulate_max"))
    hold_min = _fmt_price_num(buy_box.get("hold_min"))
    hold_max = _fmt_price_num(buy_box.get("hold_max"))

    def _band(lo: str, hi: str) -> str:
        if lo and hi:
            return f"{lo} – {hi}"
        if hi:
            return f"≤ {hi}"
        if lo:
            return f"≥ {lo}"
        return "—"

    return [
        f"≤ {strong}" if strong else "—",
        _band(acc_min, acc_max),
        _band(hold_min, hold_max),
        f"> {hold_max}" if hold_max else "—",
    ]


def _gap_to_buy(price: float, buy_box: dict) -> str | None:
    """Distance from current price to the top of strong_buy zone."""
    if not price or not buy_box:
        return None
    strong_max = buy_box.get("strong_buy_max")
    if not strong_max:
        return None
    pct = (price - strong_max) / strong_max * 100
    sign = "+" if pct > 0 else ""
    return f"{sign}{pct:.0f}%"


def _days_stale(generated_str: str | None) -> int | None:
    if not generated_str:
        return None
    try:
        if isinstance(generated_str, datetime):
            dt = generated_str
        else:
            dt = datetime.fromisoformat(str(generated_str).replace("Z", "+00:00"))
        delta = datetime.now(timezone.utc) - dt.astimezone(timezone.utc)
        return max(0, delta.days)
    except Exception:
        return None


def _freshness_emoji(days: int | None) -> str:
    if days is None:
        return "⚪"
    if days <= 14:
        return "🟢"
    if days <= 45:
        return "🟡"
    return "🔴"


def _fmt_freshness(r: dict) -> str:
    days = r.get("freshness_days")
    emoji = r.get("freshness_emoji", "⚪")
    return f"{emoji} {'?d' if days is None else f'{days}d'}"


def _price_warning(r: dict) -> str:
    """当前价不是最新收盘时返回一句人话说明，否则空串。

    两种来源都要说：①回落 sidecar 快照（连库里的价都没有）；②库里价能用但
    这次抓取失败（可能已滞后数日）。沉默会让旧价冒充当日收盘。
    """
    if r.get("missing_sidecar"):
        return ""
    err = (r.get("price_error") or "").strip()
    if r.get("price_source") == "sidecar":
        reason = err or "未取到实时行情"
        return (f"当前价用的是 sidecar 快照（{r.get('price_date') or '日期未知'}），"
                f"不是最新收盘。原因：{reason}。")
    if err:
        return (f"本次实时抓取失败，用的是库内 {r.get('price_date') or '未知日期'} 收盘。"
                f"原因：{err}。")
    if r.get("price_partial"):
        return (f"{r.get('price_date') or '当日'} 尚未收盘，这是盘中价；"
                f"收盘后再刷新会自动覆盖为收盘价。")
    return ""


def _parse_signpost_date(date_str: Any) -> date | None:
    """Parse a signpost date string → date, or None on failure.

    Handles "2026-Q2" (quarter→month start), "2026" (year), "2026-08" (month),
    and ISO "2026-08-01". Shared by dashboard display (silently skips None) and
    monitor.scan (surfaces the None ones into an `unparseable` bucket — a mistyped
    date means the signpost would NEVER trigger, which is exactly what must be seen).
    """
    s = str(date_str or "").strip()
    if not s:
        return None
    try:
        if "Q" in s:
            year, q = s.split("-Q")
            month = (int(q) - 1) * 3 + 1
            return date(int(year), month, 1)
        if len(s) == 4:
            return date(int(s), 1, 1)
        if len(s) == 7:
            year, month = s.split("-")
            return date(int(year), int(month), 1)
        return date.fromisoformat(s)
    except Exception:
        return None


def _upcoming_signposts(signposts: list[dict], within_days: int = 60) -> list[dict]:
    """Filter signposts expected within `within_days` from today."""
    today = date.today()
    result = []
    for sp in signposts:
        if sp.get("triggered") is not None:
            continue  # already resolved
        sp_date = _parse_signpost_date(sp.get("date"))
        if sp_date is None:
            continue  # unparseable — dashboard skips; monitor.scan reports it
        if (sp_date - today).days <= within_days:
            result.append(sp)
    return result


def _kill_triggered(kill_criteria: list[dict]) -> list[dict]:
    return [k for k in kill_criteria if k.get("status") == "triggered_bull"
            or k.get("status") == "triggered_bear"]


# ── canonical variant (shared by dashboard + monitor) ─────────────────────────

def _sidecar_loader_for(topic_type: str):
    """Pick the sidecar loader matching a topic type (07 company / 09 / 10)."""
    if topic_type == "industry":
        return _load_industry_sidecar
    if topic_type == "arena":
        return _load_arena_sidecar
    if topic_type == "macro":
        return _load_macro_sidecar
    return _load_sidecar


def _canonical_variant(topics: list[dict]) -> dict:
    """Pick the canonical variant dict for a slug's topics.

    Order: explicit canonical=true → variant with type-matched sidecar → deepseek-v4-pro → first.
    Single source of truth so dashboard cards and monitor flips never land on
    different variants of the same slug. 用户在 /prism/{slug} 页"设为默认"会写 canonical=true。
    """
    if not topics:
        raise ValueError("topics 不能为空")
    for t in topics:
        if t.get("canonical"):
            return t
    loader = _sidecar_loader_for(topics[0].get("type", ""))
    for t in topics:
        if loader(t["slug"], t.get("variant", "")):
            return t
    for t in topics:
        if t.get("variant") == "deepseek-v4-pro":
            return t
    return topics[0]


def canonical_variant(slug: str) -> str | None:
    """Public: resolve a slug's canonical variant string. None if no topics.

    Used by monitor/watchlist to lock onto the same variant the dashboard renders.
    """
    from prism.scripts.topic import list_topics
    topics = [t for t in list_topics() if t.get("slug") == slug]
    if not topics:
        return None
    return _canonical_variant(topics).get("variant", "")


_peer_variant_cache: dict[str, str | None] = {}


def _peer_topic_link(topic_slug: str | None) -> str:
    """arena/peer 表里「已建 topic」的链接——variant 走 canonical_variant 解析
    （原硬编码 deepseek-v4-pro：无该变体的 slug 全部死链）。"""
    if not topic_slug:
        return "—"
    if topic_slug not in _peer_variant_cache:
        try:
            _peer_variant_cache[topic_slug] = canonical_variant(topic_slug)
        except Exception:
            _peer_variant_cache[topic_slug] = None
    v = _peer_variant_cache[topic_slug]
    return f"[✓](/prism/{topic_slug}/{v})" if v else "—"


# ── topic collection ─────────────────────────────────────────────────────────

def _noop_progress(event: str, payload: dict) -> None:
    pass


def _collect_company_rows(progress=None) -> list[dict]:
    """progress(event, payload) 回调：``companies``（总清单）、``ticker_start``、
    ``ticker_done``（含抓取结果）。供 web 端后台刷新显示逐只进度。"""
    from prism.scripts.topic import list_topics
    progress = progress or _noop_progress
    rows = []

    slug_variants: dict[str, list[dict]] = {}
    for topic in list_topics():
        if topic.get("type") != "company":
            continue
        slug_variants.setdefault(topic["slug"], []).append(topic)

    progress("companies", {"slugs": list(slug_variants)})
    for slug, topics in slug_variants.items():
        topic = _canonical_variant(topics)
        variant = topic.get("variant", "")
        sidecar = _load_sidecar(slug, variant)
        if not sidecar:
            # 缺 sidecar 也带上 ticker：决策清单的市场筛选（美股/A股/港股）靠它归类。
            scope = topic.get("scope") or {}
            ticker = scope.get("ticker", "") or ""
            progress("ticker_done", {
                "slug": slug, "name": topic.get("display_name", slug), "ticker": ticker,
                "status": "skipped", "error": "缺 07 sidecar",
            })
            rows.append({
                "slug": slug,
                "variant": variant,
                "display_name": topic.get("display_name", slug),
                "ticker": ticker,
                "missing_sidecar": True,
            })
            continue

        ticker = sidecar.get("ticker", "")
        name = sidecar.get("display_name", topic.get("display_name", slug))
        progress("ticker_start", {"slug": slug, "name": name, "ticker": ticker})
        price_data = _fetch_price(ticker)
        live_close = price_data.get("close")
        price = live_close or sidecar.get("buy_box", {}).get("current_price")
        price_date = price_data.get("date") or sidecar.get("buy_box", {}).get("price_as_of", "")
        # 实时抓不到时回落 sidecar 快照是允许的，但必须标出来 —— 否则一个
        # 冻结的旧价看起来和当日收盘没区别（GPCR 曾以 $20.00 挂了 10 天）。
        price_source = "db" if live_close else ("sidecar" if price is not None else "none")
        price_error = price_data.get("error") or ""
        if not ticker:
            status = "skipped"
            price_error = price_error or "sidecar 未填 ticker"
        elif price_source == "sidecar":
            status = "fallback"
        elif price_source == "none" or price_data.get("fetch_status") == "error":
            status = "error"
        else:
            status = price_data.get("fetch_status") or "ok"
        progress("ticker_done", {
            "slug": slug, "name": name, "ticker": ticker, "status": status,
            "close": price, "date": price_date, "source": price_source,
            "quotes_added": price_data.get("quotes_added", 0),
            "partial": price_data.get("partial", False),
            "refetched_partial": price_data.get("refetched_partial", False),
            "error": price_error,
        })
        buy_box = sidecar.get("buy_box", {})
        zone = _locate_zone(price, buy_box) if price else "unknown"
        gap = _gap_to_buy(price, buy_box) if price else None
        days = _days_stale(sidecar.get("generated"))
        upcoming = _upcoming_signposts(sidecar.get("signposts", []))
        kills = _kill_triggered(sidecar.get("kill_criteria", []))
        models = sidecar.get("valuation_models", [])

        rows.append({
            "slug": slug,
            "variant": variant,
            "display_name": sidecar.get("display_name", topic.get("display_name", slug)),
            "ticker": ticker,
            "price": price,
            "price_date": price_date,
            "price_source": price_source,
            "price_error": price_error,
            "price_partial": bool(price_data.get("partial")) and price_source == "db",
            "pe_ttm": price_data.get("pe_ttm"),
            "buy_box": buy_box,
            "zone": zone,
            "zone_label": _zone_emoji(zone),
            "gap_to_buy": gap,
            "position_initial_max": sidecar.get("position_framework", {}).get("initial_max_pct"),
            "position_full_max": sidecar.get("position_framework", {}).get("full_max_pct"),
            "position_tier": sidecar.get("position_framework", {}).get("position_tier"),
            "valuation_models": models,
            "kill_triggered": kills,
            "upcoming_signposts": upcoming,
            "freshness_days": days,
            "freshness_emoji": _freshness_emoji(days),
            "cluster_tags": sidecar.get("cluster_tags", []),
            "missing_sidecar": False,
        })
    return rows


def _collect_non_company_rows() -> list[dict]:
    """Summarise arena/industry topics enriched with 09/10 sidecar data.

    De-duplicates by slug: for slugs with multiple variants, picks the variant
    that has the richest sidecar (09 or 10), falling back to deepseek-v4-pro.
    """
    from prism.scripts.topic import list_topics

    # Group topics by slug, keeping all variants
    slug_variants: dict[str, list[dict]] = {}
    for topic in list_topics():
        if topic.get("type") in ("company", "macro"):
            continue
        slug_variants.setdefault(topic["slug"], []).append(topic)

    rows = []
    for slug, topics in slug_variants.items():
        topic = _canonical_variant(topics)
        slug = topic["slug"]
        variant = topic.get("variant", "")
        topic_type = topic.get("type", "")

        # 07 sidecar (kill/signposts — may not exist for non-company)
        sidecar = _load_sidecar(slug, variant)
        days = _days_stale((sidecar or {}).get("generated"))
        upcoming = _upcoming_signposts((sidecar or {}).get("signposts", []))
        cluster_tags = (sidecar or {}).get("cluster_tags", [])

        row: dict = {
            "slug": slug,
            "variant": variant,
            "display_name": topic.get("display_name", slug),
            "type": topic_type,
            "upcoming_signposts": upcoming,
            "freshness_days": days,
            "freshness_emoji": _freshness_emoji(days),
            "cluster_tags": cluster_tags,
        }

        if topic_type == "industry":
            ind = _load_industry_sidecar(slug, variant)
            if ind:
                row["industry_data"] = ind
                # override freshness from 09 sidecar if 07 absent
                if not days:
                    days09 = _days_stale(ind.get("generated"))
                    row["freshness_days"] = days09
                    row["freshness_emoji"] = _freshness_emoji(days09)
                if not cluster_tags:
                    row["cluster_tags"] = ind.get("cluster_tags", [])
        elif topic_type == "arena":
            arena = _load_arena_sidecar(slug, variant)
            if arena:
                row["arena_data"] = arena
                if not days:
                    days10 = _days_stale(arena.get("generated"))
                    row["freshness_days"] = days10
                    row["freshness_emoji"] = _freshness_emoji(days10)
                if not cluster_tags:
                    row["cluster_tags"] = arena.get("cluster_tags", [])

        rows.append(row)
    return rows


def _collect_macro_banner() -> dict | None:
    """收集唯一 macro topic 的体制读数 + 高暴露持仓，供 dashboard Section 0 banner。

    只取第一个 macro slug（设计上只期望一个宏观层）。无 macro topic 或无
    transmission_map.yaml → 返回 None（banner 整段不渲染）。
    """
    from prism.scripts.topic import list_topics
    slug_variants: dict[str, list[dict]] = {}
    for topic in list_topics():
        if topic.get("type") != "macro":
            continue
        slug_variants.setdefault(topic["slug"], []).append(topic)
    if not slug_variants:
        return None
    slug, topics = sorted(slug_variants.items())[0]
    topic = _canonical_variant(topics)
    variant = topic.get("variant", "")
    sidecar = _load_macro_sidecar(slug, variant)
    if not sidecar:
        return None
    holdings = sidecar.get("holdings", []) or []
    exposed = [h for h in holdings if h.get("exposure_score") == "high"]
    # —— 横切（3a）：过期持仓 + 覆盖率。零-LLM 派生，失败不拖垮 banner ——
    from prism.scripts import macro_xcut
    try:
        stale = [r for r in macro_xcut.scan_holding_staleness(slug, variant) if r.get("stale")]
    except Exception:
        stale = []
    try:
        coverage = macro_xcut.coverage_gaps(slug, variant)
    except Exception:
        coverage = {"missing": [], "provisional": [], "covered_count": 0, "total_company": 0}
    return {
        "slug": slug,
        "variant": variant,
        "display_name": topic.get("display_name", slug),
        "regime": sidecar.get("regime", {}) or {},
        "exposed": exposed,
        "freshness_days": _days_stale(sidecar.get("generated")),
        "stale_holdings": stale,
        "coverage": coverage,
    }


# ── markdown rendering ────────────────────────────────────────────────────────

def _render_valuation_table(models: list[dict]) -> str:
    if not models:
        return ""
    lines = [
        "| 估值模型 | Bull 公允值 | Base 公允值 | Bear 公允值 |",
        "|---------|----------|----------|----------|",
    ]
    for m in models:
        def fmt(v):
            if v is None:
                return "—"
            if isinstance(v, list):
                lo, hi = v
                if lo is None:
                    return f"<{hi}"
                if hi is None:
                    return f">{lo}"
                return f"{lo}–{hi}"
            return str(v)
        lines.append(
            f"| {m.get('label', m.get('name', ''))} "
            f"| {fmt(m.get('bull_fair_value'))} "
            f"| {fmt(m.get('base_fair_value'))} "
            f"| {fmt(m.get('bear_fair_value'))} |"
        )
    return "\n".join(lines)


def _render_dashboard(company_rows: list[dict], other_rows: list[dict], macro: dict | None = None) -> str:
    # 页面级「最后更新」= 本次构建时刻（本地时区），与行级「数据新鲜度」互补
    updated_str = datetime.now().strftime("%Y-%m-%d %H:%M")
    lines: list[str] = []

    n_industry = sum(1 for r in other_rows if r["type"] == "industry")
    n_arena = sum(1 for r in other_rows if r["type"] == "arena")
    lines += [
        f"# 投资仪表盘",
        f"",
        (f"> 最后更新：{updated_str}　　公司：{len(company_rows)} 个　　"
         f"行业：{n_industry} 个　　竞技场：{n_arena} 个"),
        f"",
    ]

    # ── Section 0: 宏观体制 banner ───────────────────────────────────────────
    if macro:
        rg = macro["regime"]
        fr = {"freshness_days": macro["freshness_days"],
              "freshness_emoji": _freshness_emoji(macro["freshness_days"])}
        lines += [
            "## 🌐 宏观体制",
            "",
            f"> [{macro['display_name']}](/prism/{macro['slug']}/{macro['variant']})　{_fmt_freshness(fr)}",
            "",
            "| 维度 | 体制 | 信心 | 说明 |",
            "|------|------|------|------|",
            f"| 利率 | {rg.get('rates', {}).get('state', '—')} | {rg.get('rates', {}).get('confidence', '—')} | {rg.get('rates', {}).get('note', '—')} |",
            f"| 流动性 | {rg.get('liquidity', {}).get('state', '—')} | {rg.get('liquidity', {}).get('confidence', '—')} | {rg.get('liquidity', {}).get('note', '—')} |",
            f"| 汇率 | {rg.get('fx', {}).get('state', '—')} | {rg.get('fx', {}).get('confidence', '—')} | {rg.get('fx', {}).get('note', '—')} |",
            "",
        ]
        quad = rg.get("quadrant")
        if quad:
            lines += [f"**增长/通胀象限**：{quad}", ""]
        composite = rg.get("composite")
        if composite:
            conv = rg.get("conviction")
            frag = rg.get("fragility")
            frag_str = f" · 脆弱度 {frag}" if frag else ""
            lines += [f"**综合判断**：{composite}（强度 {conv if conv is not None else '—'}{frag_str}）", ""]
        # regime-decay：待确认 macro 输入更新 → 沉默≠确认，提示重判
        n_macro_pending = sum(
            1 for p in _load_monitor_queue()
            if p.get("kind") == "macro_input" and p.get("slug") == macro["slug"]
        )
        if n_macro_pending:
            lines += [f"**⚠️ {n_macro_pending} 项宏观输入有更新待确认 —— 建议重判（沉默≠确认）**", ""]
        if macro["exposed"]:
            names = "、".join(h.get("display_name", h.get("slug", "")) for h in macro["exposed"])
            lines += [f"**当前体制最暴露持仓**：{names}", ""]
        # 横切（3a）：过期持仓（体制已变，建议重判）+ 覆盖率
        stale_holdings = macro.get("stale_holdings") or []
        if stale_holdings:
            lines += ["**⚠️ 过期持仓（体制已变，建议重判）**", ""]
            for h in stale_holdings:
                lines += [f"- {h.get('slug')}：{h.get('reason') or ''}"]
            lines += [""]
        cov = macro.get("coverage") or {}
        if cov.get("total_company"):
            cov_line = f"**横切覆盖率**：{cov.get('covered_count', 0)}/{cov.get('total_company', 0)} company 已入表"
            if cov.get("missing"):
                cov_line += "　·　漏注册：" + "、".join(cov["missing"])
            if cov.get("provisional"):
                cov_line += "　·　待复核：" + "、".join(cov["provisional"])
            lines += [cov_line, ""]
        lines += ["---", ""]

    # ── Section 1: Company decision table ────────────────────────────────────
    lines += _render_decision_table(company_rows)
    lines.append("")

    # ── Section 2: Company detail cards ─────────────────────────────────────
    lines += ["## 公司详情", ""]
    for r in company_rows:
        if r.get("missing_sidecar"):
            continue
        lines += _render_company_card(r)
        lines.append("")

    # ── Section 3: Kill alerts (all companies) ────────────────────────────────
    all_kills = [r for r in company_rows if not r.get("missing_sidecar") and r["kill_triggered"]]
    lines += ["## 🚨 Kill 触发警报", ""]
    if all_kills:
        for r in all_kills:
            for k in r["kill_triggered"]:
                lines.append(f"- **{r['display_name']}** — {k['description']}")
    else:
        lines.append("*当前无 Kill 触发。*")
    lines.append("")

    # ── Section 4: Signpost calendar (all topics) ────────────────────────────
    lines += ["## ⏰ 路标日历（60 天内）", ""]
    all_sp: list[tuple[str, str, dict]] = []
    for r in company_rows:
        if not r.get("missing_sidecar"):
            for sp in r.get("upcoming_signposts", []):
                all_sp.append((sp["date"], r["display_name"], sp))
    for r in other_rows:
        for sp in r.get("upcoming_signposts", []):
            all_sp.append((sp["date"], r["display_name"], sp))
    all_sp.sort(key=lambda x: str(x[0]))
    if all_sp:
        for date_str, name, sp in all_sp:
            event = sp.get('event') or sp.get('signal') or '—'
            lines.append(f"- **{date_str}** [{name}] {event}")
    else:
        lines.append("*60 天内无路标。*")
    lines.append("")

    # ── Section 4b: Pending monitor flips (daily-monitor staging) ─────────────
    queue = _load_monitor_queue()
    lines += ["## 🔔 待确认监控翻牌", ""]
    if queue:
        lines.append("> 由 daily-monitor 自动判读产出，**需在 web 端点确认后才回写**。")
        lines.append("")
        lines += [
            "| 标的 | 类型 | 建议翻牌 | 依据 | 证据 | 需重评 thesis |",
            "|------|------|---------|------|------|--------------|",
        ]
        thesis_review_slugs: list[str] = []
        for p in queue:
            kind = p.get("kind", "")
            target = p.get("locator", "") if kind != "price" else "buy_box"
            val = p.get("proposed_value", "—")
            rationale = (str(p.get("rationale") or "—")).replace("|", "\\|")[:50]
            ev = p.get("evidence_urls") or []
            ev_str = f"{len(ev)} 条" if ev else "⚠️ 无"
            needs = "🔺" if p.get("requires_thesis_review") else "—"
            if p.get("requires_thesis_review"):
                thesis_review_slugs.append(p.get("slug", ""))
            lines.append(
                f"| {p.get('slug', '')} | {kind} ({target}) | {val} "
                f"| {rationale} | {ev_str} | {needs} |"
            )
        lines.append("")
        review = sorted(set(s for s in thesis_review_slugs if s))
        if review:
            lines.append(
                "**🔺 建议重评 thesis**（kill/重大 signpost 触发，请在对话里发起交互式 "
                f"05-critic-review / 重新合成）：{', '.join(review)}"
            )
            lines.append("")
    else:
        lines.append("*当前无待确认翻牌。*")
        lines.append("")

    # ── Section 5: Industry layer ─────────────────────────────────────────────
    industry_rows = [r for r in other_rows if r["type"] == "industry"]
    lines += ["## 行业层：竞技场选择", ""]
    if not industry_rows:
        lines.append("*暂无行业 topic。*\n")
    for r in industry_rows:
        ind = r.get("industry_data")
        days_str = _fmt_freshness(r)
        lines += [
            f"### {r['display_name']} [{days_str}]",
            "",
        ]
        if ind:
            arenas = ind.get("arenas", [])
            deep = [a for a in arenas if a.get("tier") == "deep"]
            watch = [a for a in arenas if a.get("tier") == "watch"]
            elim = [a for a in arenas if a.get("tier") == "eliminated"]

            if deep:
                lines.append("**深度研究竞技场（Deep）**\n")
                lines += [
                    "| 竞技场 | 综合评分 | 已建 topic | 核心逻辑 |",
                    "|--------|---------|-----------|---------|",
                ]
                for a in deep:
                    scores = a.get("scores", {})
                    composite = scores.get("composite", "—")
                    topic_link = (
                        _peer_topic_link(a.get("topic_slug"))
                        if a.get("topic_created") else "—"
                    )
                    reason = (a.get("tier_reason") or "").replace("|", "\\|")[:60]
                    lines.append(
                        f"| {a['name']} | {composite} | {topic_link} | {reason} |"
                    )
                lines.append("")

            if watch:
                lines.append("**观察竞技场（Watch）**\n")
                lines += [
                    "| 竞技场 | 综合评分 | 升级触发器 |",
                    "|--------|---------|----------|",
                ]
                for a in watch:
                    scores = a.get("scores", {})
                    composite = scores.get("composite", "—")
                    triggers = "; ".join(a.get("upgrade_triggers", []))[:60] or "—"
                    lines.append(f"| {a['name']} | {composite} | {triggers} |")
                lines.append("")

            if elim:
                elim_names = ", ".join(a["name"] for a in elim)
                lines.append(f"**淘汰（Eliminated）**：{elim_names}\n")
        else:
            lines.append("*暂无 09 sidecar，请运行 workflow 09。*\n")
        lines.append("---\n")

    # ── Section 6: Arena layer ────────────────────────────────────────────────
    arena_rows = [r for r in other_rows if r["type"] == "arena"]
    lines += ["## 竞技场层：公司排名", ""]
    if not arena_rows:
        lines.append("*暂无竞技场 topic。*\n")
    for r in arena_rows:
        arena = r.get("arena_data")
        days_str = _fmt_freshness(r)
        lines += [
            f"### {r['display_name']} [{days_str}]",
            "",
        ]
        if arena:
            companies = arena.get("companies", [])
            shortlist = [c for c in companies if c.get("tier") == "shortlist"]
            watch_co = [c for c in companies if c.get("tier") == "watch"]
            elim_co = [c for c in companies if c.get("tier") == "eliminated"]

            if shortlist:
                lines.append("**入围（Shortlist）**\n")
                lines += [
                    "| 公司 | 代码 | 评分 | 已建 topic | 一句话逻辑 |",
                    "|------|------|------|-----------|-----------|",
                ]
                for c in shortlist:
                    topic_link = (
                        _peer_topic_link(c.get("topic_slug"))
                        if c.get("topic_created") else "—"
                    )
                    thesis = (c.get("thesis_one_liner") or "—").replace("|", "\\|")[:70]
                    lines.append(
                        f"| {c['name']} | {c.get('ticker') or '—'} "
                        f"| {c.get('score', '—')} | {topic_link} | {thesis} |"
                    )
                lines.append("")

            if watch_co:
                lines.append("**观察（Watch）**\n")
                lines += [
                    "| 公司 | 代码 | 评分 | 升级触发器 |",
                    "|------|------|------|----------|",
                ]
                for c in watch_co:
                    triggers = "; ".join(c.get("upgrade_triggers", []))[:60] or "—"
                    lines.append(
                        f"| {c['name']} | {c.get('ticker') or '—'} "
                        f"| {c.get('score', '—')} | {triggers} |"
                    )
                lines.append("")

            if elim_co:
                elim_names = ", ".join(
                    f"{'~~' if c.get('quarantine') else ''}{c['name']}{'~~' if c.get('quarantine') else ''}"
                    for c in elim_co
                )
                lines.append(f"**淘汰（Eliminated）**：{elim_names}\n")
        else:
            lines.append("*暂无 10 sidecar，请运行 workflow 10。*\n")
        lines.append("---\n")

    # ── Section 7: Cross-layer cluster view ──────────────────────────────────
    lines += ["## 跨层主题聚合（Cluster Tags）", ""]
    tag_map: dict[str, list[str]] = {}
    for r in company_rows + other_rows:
        for tag in r.get("cluster_tags", []):
            if not isinstance(tag, str):
                continue  # industry-schema sidecars store cluster dicts here; skip
            tag_map.setdefault(tag, []).append(r["display_name"])
    if tag_map:
        lines += [
            "| 主题标签 | 涉及研究 | 数量 |",
            "|---------|---------|------|",
        ]
        for tag, names in sorted(tag_map.items(), key=lambda x: -len(x[1])):
            names_str = ", ".join(names)[:80]
            lines.append(f"| `{tag}` | {names_str} | {len(names)} |")
    else:
        lines.append("*暂无 cluster tags。*")
    lines.append("")

    # ── Section 8: Data staleness alert ──────────────────────────────────────
    stale = [r for r in (company_rows + other_rows)
             if not r.get("missing_sidecar") and (r.get("freshness_days") or 0) > 45]
    lines += ["## 🟡 数据过期提醒（>45 天）", ""]
    if stale:
        for r in stale:
            lines.append(f"- **{r['display_name']}**：上次更新 {r['freshness_days']} 天前，建议重新生成产出")
    else:
        lines.append("*所有 topic 数据均在 45 天内。*")
    lines.append("")

    return "\n".join(lines)


# ── entry point ───────────────────────────────────────────────────────────────

# 决策清单不展示的市场（用户 2026-11-26 要求排除日股）。只影响 Section 1，
# 详情卡 / 路标日历 / Kill 警报照常包含。
_DECISION_TABLE_EXCLUDED_MARKETS = {"TSE"}


def _excluded_from_decision_table(r: dict) -> bool:
    market, _ = _resolve_ticker(r.get("ticker") or "")
    if market.upper() in _DECISION_TABLE_EXCLUDED_MARKETS:
        return True
    # 缺 sidecar 的行没有 ticker，按 slug 前缀兜底
    return not r.get("ticker") and str(r.get("slug", "")).startswith("jp-")


def _render_decision_table(company_rows: list[dict]) -> list[str]:
    """Section 1：决策清单。买入框四档价格各占一列，当前区间只做落点提示。"""
    company_rows = [r for r in company_rows if not _excluded_from_decision_table(r)]
    lines = [
        "## 公司层：决策清单",
        "",
        "| 公司 | 当前价 | 当前区间 | 强力 | 标准 | 观望 | 减持 "
        "| 距 Buy 区间 | Kill | 数据新鲜度 |",
        "|------|--------|---------|------|------|------|------"
        "|-----------|------|----------|",
    ]
    for r in company_rows:
        if r.get("missing_sidecar"):
            ticker_str = f" ({r['ticker']})" if r.get("ticker") else ""
            lines.append(
                f"| [{r['display_name']}](/prism/{r['slug']}/{r['variant']}){ticker_str} "
                f"| — | ⚪ 缺 sidecar | — | — | — | — | — | — | — |"
            )
            continue
        price_str = f"{r['price']:.2f}" if r.get("price") is not None else "—"
        if r.get("price_source") != "db":
            price_str += "⚠️"
        elif r.get("price_partial"):
            price_str += "⏳"
        kill_str = "🚨" if r["kill_triggered"] else "✅"
        b0, b1, b2, b3 = _buy_box_bands(r.get("buy_box"))
        lines.append(
            f"| [{r['display_name']}](/prism/{r['slug']}/{r['variant']}) ({r['ticker']}) "
            f"| {price_str} "
            f"| {r['zone_label']} "
            f"| {b0} | {b1} | {b2} | {b3} "
            f"| {r.get('gap_to_buy') or '—'} "
            f"| {kill_str} "
            f"| {_fmt_freshness(r)} |"
        )
    return lines


def _render_company_card(r: dict) -> list[str]:
    """Section 2：单公司详情卡（买入框表 + 估值矩阵 + Kill + 路标）。"""
    lines = [
        f"### {r['display_name']} ({r['ticker']})",
        "",
    ]

    # Buy box summary —— 四档口径与决策清单共用 _buy_box_bands，避免两处各写一套
    b0, b1, b2, b3 = _buy_box_bands(r.get("buy_box"))
    price_str_detail = f"{r['price']:.2f}" if r.get("price") is not None else "—"
    lines += [
        "**买入框**",
        "",
        "| 区间 | 价格 |",
        "|------|------|",
        f"| 🟢 强力买入 | {b0} |",
        f"| 🔵 标准买入 | {b1} |",
        f"| 🟡 观望 | {b2} |",
        f"| 🔴 减持 | {b3} |",
        f"| **当前** | **{price_str_detail}**（{r.get('price_date') or '—'}）→ {r['zone_label']} |",
        "",
    ]
    warn = _price_warning(r)
    if warn:
        icon = "⏳" if r.get("price_partial") and r.get("price_source") == "db" and not r.get("price_error") else "⚠️"
        lines += [f"> {icon} {warn}", ""]

    # Valuation matrix
    vm = r.get("valuation_models", [])
    if vm:
        lines += ["**估值矩阵**", ""]
        lines.append(_render_valuation_table(vm))
        lines.append("")

    # Kill criteria
    kills = r.get("kill_triggered", [])
    if kills:
        lines += ["**🚨 Kill 已触发**", ""]
        for k in kills:
            lines.append(f"- **{k['id']}**: {k['description']}")
        lines.append("")

    # Upcoming signposts
    upcoming = r.get("upcoming_signposts", [])
    if upcoming:
        lines += ["**近期路标（60天内）**", ""]
        for sp in upcoming:
            event = sp.get('event') or sp.get('signal') or '—'
            lines.append(
                f"- **{sp['date']}** {event}  "
                f"（多：{sp.get('bull_signal', '—')} / 空：{sp.get('bear_signal', '—')}）"
            )
        lines.append("")

    lines.append("---")
    return lines


def build(progress=None) -> Path:
    """Build dashboard.md and return its path.

    ``progress(event, payload)``：可选进度回调（见 ``_collect_company_rows``），
    另有 ``phase`` 事件标记阶段切换。
    """
    progress = progress or _noop_progress
    progress("phase", {"phase": "prices", "label": "拉取公司行情"})
    company_rows = _collect_company_rows(progress)
    progress("phase", {"phase": "others", "label": "汇总行业 / 竞技场 / 宏观"})
    other_rows = _collect_non_company_rows()
    macro = _collect_macro_banner()
    progress("phase", {"phase": "render", "label": "渲染并写入 dashboard.md"})
    content = _render_dashboard(company_rows, other_rows, macro)
    DASHBOARD_PATH.write_text(content, encoding="utf-8")
    # 进度输出仅为 CLI 反馈。当 build() 被 web 路由调用、而服务进程的 stdout
    # 是一个读端已关闭的管道时（例如服务在上个会话里以 `... 2>&1 |` 方式启动），
    # print 会抛 BrokenPipeError([Errno 32])，曾导致 /prism/dashboard?refresh 返回
    # 500。stdout 写入永远不该让构建失败 —— 管道已断时静默跳过。
    try:
        print(f"✅ dashboard.md 已生成 → {DASHBOARD_PATH}")
        print(f"   公司：{len(company_rows)} 个，行业/竞技场：{len(other_rows)} 个")
    except (BrokenPipeError, OSError):
        pass
    return DASHBOARD_PATH


if __name__ == "__main__":
    build()
