# prism radar P1 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 在 prism 上游建「行业雷达」P1：零 LLM 的数据层脚本 + 工作流文档 + 行业宇宙种子，并跑出第一期月扫报告。

**Architecture:** `prism/scripts/radar.py` 一个模块负责 radar 全部文件 CRUD、状态机、封印闸门、行情位置计算与输入新鲜度读取；`prism/radar/` 存数据；`prism/workflows/08-radar.md` 规定对话里 LLM 怎么做判断。surf 只读、不 import。

**Tech Stack:** Python 3（`.venv/bin/python`）、PyYAML、akshare（A 股 ETF）、现有 quotes 管线（美股 ETF）、pytest。

**Spec:** `docs/superpowers/specs/2026-10-31-prism-radar-design.md`

## Global Constraints

- 脚本零 LLM 调用；所有判断在对话里做（prism 铁律）
- 一律用 `.venv/bin/python`；系统 python3 会静默失败
- 市场：A 股 + 美股；港股独占记否决 `hk_only`
- 硬否决阈值（spec §4.2，做成模块常量）：`PRICED_RET250 = 150.0`（%）、`PRICED_POS = 85.0`（分位）、`SMALLCAP_CN = 300e8`（元）、`SMALLCAP_US = 50e8`（美元）、`PURITY_MIN = 0.5`、`MIN_PURE_NAMES = 3`
- 过期阈值：`SURF_STALE_DAYS = 14`、`MACRO_STALE_DAYS = 30`；淘汰后同驱动力冷却 `REVIVE_COOLDOWN_DAYS = 30`
- radar 不 import `surf.*`，不写 `surf/` 下任何文件
- A 股取数清代理，美股取数挂代理 `http://127.0.0.1:7890`（见 memory launchd-service-proxy-env）
- 测试放维护树 `prism/scripts/test_radar.py`；每个 task 结束跑它，最后一个代码 task 结束时再跑一次 `tests/` 旧树，与 main 基线（约 22 红）对比不得新增红
- 提交前跑 gitnexus `detect_changes()`；commit 需用户授权

## Review Focus

- A 股 ETF 份额折算：新浪返回未复权价，折算日会出现约 -50% 的单日断崖；不修正会把 ret250/位置分位算成假跌 → Task 5 测试 `test_cn_split_adjusted`
- 上市不足 250 个交易日的新 ETF：应返回可用样本的读数并带 `n`，不能报错也不能静默按 250 算 → Task 5 `test_short_history_reports_n`
- 盘中未收盘 bar 被当成收盘价（memory：锚价须用收盘价）→ Task 5 `test_drops_unclosed_bar`
- `drivers.md` 封印后被改写，又去读行情 → Task 4 `test_tampered_drivers_rejected`
- surf 目录为空、或 `matrix.yaml` 缺 `too_early`/`follow` 格 → 返回 None/空表，不抛异常 → Task 6 `test_surf_missing_cells`

---

## File Structure

| 文件 | 职责 |
|---|---|
| Create `prism/scripts/radar.py` | 常量、路径、universe/state/indicators CRUD、状态机、封印、行情位置、输入新鲜度、scores 校验、建扫描目录 |
| Create `prism/scripts/test_radar.py` | 全部单测（tmpdir 隔离，monkeypatch `_RADAR_ROOT` / `_SURF_SCANS` / 取数函数，不联网） |
| Create `prism/radar/universe.yaml` | 行业宇宙种子（Task 9 由 LLM 生成） |
| Create `prism/radar/{state,indicators}.yaml`、`log.md` | 首次写入时由函数创建 |
| Create `prism/workflows/08-radar.md` | 工作流（Task 8） |
| Modify `.claude/skills/prism/SKILL.md` 路由表 | 加 4 行 radar 路由 |
| Modify `surf/DESIGN.md` 附录 B | 加一行只读例外 |
| Modify `prism/DESIGN.md` §1.3 流水线 | 加一句 radar 在 00 之前 |

---

### Task 1: 常量 + 行业宇宙读取与校验

**Files:** Create `prism/scripts/radar.py`, `prism/scripts/test_radar.py`

**Interfaces:**
- Produces:
  - `_RADAR_ROOT: Path`（= `prism/radar`），`_SURF_SCANS: Path`（= repo 根 `surf/scans`）
  - `ARCHETYPES = ("supply_demand","s_curve","policy_geo","catalyst","turnaround")`
  - `MARKETS = ("CN","US","CN/US")`，`ETF_MARKETS = ("CN","US")`
  - `read_universe() -> dict`（文件缺失返回 `{"industries": []}`）
  - `validate_universe(data: dict) -> list[str]`（空表 = 通过）
  - `industry_slugs() -> set[str]`
  - 私有 `_read_yaml(path) -> dict`、`_write_yaml(path, data)`、`_now_iso() -> str`（照 `macro_registry.py` 同名函数写法）

universe 条目 schema：`{slug, name, market, archetypes: [..], etf: {code, market} | null, prism_topics: [..], surf_themes: [..]}`

- [ ] **Step 1: 写失败测试**

```python
def test_universe_missing_file_is_empty(radar_env):
    assert radar.read_universe() == {"industries": []}

def test_validate_universe_catches_errors():
    data = {"industries": [
        {"slug": "a", "name": "A", "market": "CN", "archetypes": ["supply_demand"], "etf": None},
        {"slug": "a", "name": "dup", "market": "HK", "archetypes": ["bogus"], "etf": {"code": "X", "market": "HK"}},
    ]}
    errs = radar.validate_universe(data)
    assert any("duplicate slug a" in e for e in errs)
    assert any("market HK" in e for e in errs)
    assert any("archetype bogus" in e for e in errs)
    assert any("etf market HK" in e for e in errs)

def test_validate_universe_ok():
    data = {"industries": [{"slug": "cn-copper", "name": "铜", "market": "CN",
            "archetypes": ["supply_demand"], "etf": {"code": "sh512400", "market": "CN"},
            "prism_topics": [], "surf_themes": ["cn:有色金属"]}]}
    assert radar.validate_universe(data) == []
```

`radar_env` fixture：tmpdir，monkeypatch `prism.scripts.radar._RADAR_ROOT` 与 `_SURF_SCANS` 到 tmpdir 下子目录。

- [ ] **Step 2:** `.venv/bin/python -m pytest prism/scripts/test_radar.py -v` → FAIL（模块不存在）
- [ ] **Step 3:** 实现上述常量与函数（错误串格式即测试里的子串）
- [ ] **Step 4:** 同命令 → PASS
- [ ] **Step 5:** commit `feat(radar): universe schema + validator`

### Task 2: 候选状态机

**Files:** Modify `prism/scripts/radar.py`, `prism/scripts/test_radar.py`

**Interfaces:**
- Consumes: `industry_slugs()`, `_read_yaml/_write_yaml`
- Produces:
  - `STATUSES = ("watch","heating","promoted","dropped")`
  - `read_state() -> dict`（缺失返回 `{"candidates": {}}`）
  - `set_status(slug: str, status: str, *, reason: str, driver: str, today: date | None = None, topic_slug: str | None = None) -> dict`（返回该候选条目；非法时 `raise ValueError`）
  - 同时向 `log.md` 追加一行 `- {today} {slug}: {old}→{new} | {driver} | {reason}`（只追加）

合法转移（spec §2 反目标 + §5）：`None→watch`；`watch→heating|dropped`；`heating→promoted|watch|dropped`；`promoted→dropped`；`dropped→watch`（仅当 `driver` 与最近一次 dropped 的 driver 不同，或距其 ≥ `REVIVE_COOLDOWN_DAYS`）。`promoted` 必须带 `topic_slug`。slug 不在 universe → ValueError。条目结构 `{status, since, reason, topic_slug?, history: [{date, from, to, driver, reason}]}`。

- [ ] **Step 1: 写失败测试**

```python
def test_happy_path_and_history(radar_env_with_universe):
    radar.set_status("cn-copper", "watch", reason="r", driver="d1", today=date(2026,11,1))
    radar.set_status("cn-copper", "heating", reason="r", driver="d1", today=date(2026,11,8))
    c = radar.read_state()["candidates"]["cn-copper"]
    assert c["status"] == "heating" and c["since"] == "2026-11-08"
    assert [h["to"] for h in c["history"]] == ["watch", "heating"]
    assert "cn-copper: watch→heating" in (radar._RADAR_ROOT / "log.md").read_text()

def test_illegal_transition(radar_env_with_universe):
    with pytest.raises(ValueError):
        radar.set_status("cn-copper", "promoted", reason="r", driver="d", topic_slug="x")

def test_promoted_requires_topic(radar_env_with_universe): ...  # watch→heating→promoted 无 topic_slug → ValueError

def test_unknown_slug(radar_env_with_universe): ...  # ValueError

def test_revive_same_driver_cooldown(radar_env_with_universe):
    # watch@11-01 → dropped@11-01 (driver d1)
    # watch@11-15 driver d1 → ValueError；watch@11-15 driver d2 → ok
    # 另起：dropped@11-01 d1 → watch@12-01 d1 → ok（满 30 天）
```

- [ ] **Step 2:** 跑测试 → FAIL
- [ ] **Step 3:** 实现
- [ ] **Step 4:** 跑测试 → PASS
- [ ] **Step 5:** commit `feat(radar): candidate state machine with revive cooldown`

### Task 3: 领先指标登记表

**Files:** Modify `prism/scripts/radar.py`, `prism/scripts/test_radar.py`

**Interfaces:**
- Produces:
  - `upsert_indicator(entry: dict) -> None`：entry 必含 `id, industry, name, source, cadence ∈ ("weekly","monthly"), heat_rule, drop_rule`（后两者为自由文本）；`industry` 必须在 universe；缺字段/非法 → ValueError；按 `id` 覆盖，保留已有 `readings`
  - `record_reading(indicator_id: str, *, value: float | str, as_of: str, url: str, note: str = "") -> None`：追加到 `readings`，`url` 为空 → ValueError；未知 id → KeyError
  - `indicators_for(industry: str) -> list[dict]`

- [ ] **Step 1:** 测试：upsert 后 record 两次，`indicators_for` 返回 1 条、readings 长 2 且顺序为追加序；再次 upsert 同 id 改 name 后 readings 仍在；空 url 抛 ValueError；industry 不在 universe 抛 ValueError
- [ ] **Step 2:** FAIL → **Step 3:** 实现 → **Step 4:** PASS
- [ ] **Step 5:** commit `feat(radar): leading indicator registry`

### Task 4: 驱动力封印闸门 + 建扫描目录

**Files:** Modify `prism/scripts/radar.py`, `prism/scripts/test_radar.py`

**Interfaces:**
- Produces:
  - `class SealError(RuntimeError)`
  - `init_scan(scan_date: str, kind: str) -> Path`：kind ∈ `("weekly","monthly")`；建 `scans/{scan_date}/`，写 `drivers.md` 骨架（标题、`kind`、四类驱动力空节：宏观/地缘/技术/政策，每节表头 `事件 | 证据URL | 受益行业 | 受损行业 | 原型 | 时间窗`）；目录已存在且 drivers.md 已存在则不覆盖，直接返回路径
  - `seal_drivers(scan_date: str) -> dict`：写 `_seal.json` = `{sha256, sealed_at}`；drivers.md 仍是未改动骨架（与 init 时内容相同）→ SealError("drivers.md 未填写")；已有封印 → SealError
  - `verify_seal(scan_date: str) -> None`：无封印或 hash 不符 → SealError

- [ ] **Step 1: 写失败测试**

```python
def test_seal_roundtrip(radar_env):
    p = radar.init_scan("2026-11-01", "monthly")
    (p / "drivers.md").write_text("filled", encoding="utf-8")
    radar.seal_drivers("2026-11-01")
    radar.verify_seal("2026-11-01")  # no raise

def test_tampered_drivers_rejected(radar_env):
    # seal 后改写 drivers.md → verify_seal 抛 SealError

def test_unfilled_skeleton_cannot_seal(radar_env): ...
def test_verify_without_seal(radar_env): ...
def test_init_scan_does_not_overwrite(radar_env): ...
```

- [ ] **Step 2:** FAIL → **Step 3:** 实现（骨架内容存 module 常量以便比较）→ **Step 4:** PASS
- [ ] **Step 5:** commit `feat(radar): drivers seal gate`

### Task 5: ETF 行情位置

**Files:** Modify `prism/scripts/radar.py`, `prism/scripts/test_radar.py`

**Interfaces:**
- Consumes: `verify_seal`
- Produces:
  - `etf_position(code: str, market: str, scan_date: str, *, now: datetime | None = None) -> dict`：先 `verify_seal(scan_date)`；返回 `{code, market, date, close, ret250, pos_pct, n}`；取数失败返回 `{code, market, error}`（不抛）
  - 私有 `_fetch_cn_etf(code) -> list[tuple[str, float]]`：清代理后 `ak.fund_etf_hist_sina(symbol=code)`（code 形如 `sh512480`），返回 `(date, close)` 升序；**串行调用**（mini_racer 非线程安全）
  - 私有 `_fetch_us_etf(code) -> list[tuple[str, float]]`：挂代理后 `scripts.fetch_quotes_eod.run_for_ticker(code, "US")` + `app.io.quotes.history_for(code, limit=260)`
  - 私有 `_adjust_splits(rows) -> list[tuple[str, float]]`：从后往前，`close[i]/close[i-1] < 0.75` 视为折算点，之前全部价格乘该比值（阈值与理由同 surf DESIGN §6.4①，自行实现不 import）

计算口径：
- 先丢未收盘 bar：最后一行日期 == `now` 当天，且 CN 在 15:00 Asia/Shanghai 前、US 在 16:00 America/New_York 前
- 取末尾至多 250 行，`n = 行数`
- `ret250 = (close[-1]/close[0] - 1)*100`
- `pos_pct = (close[-1]-min)/(max-min)*100`（max==min 时记 50.0）
- 均保留 1 位小数

- [ ] **Step 1: 写失败测试**（monkeypatch `_fetch_cn_etf`/`_fetch_us_etf` 返回合成序列；已封印的 scan_date 用 fixture 准备）

```python
def test_position_basic(sealed_scan, monkeypatch):
    rows = [(f"d{i:03d}", 1.0 + i*0.01) for i in range(250)]  # 1.00 → 3.49
    monkeypatch.setattr(radar, "_fetch_us_etf", lambda c: rows)
    r = radar.etf_position("SOXX", "US", sealed_scan)
    assert r["n"] == 250 and r["pos_pct"] == 100.0 and r["ret250"] == 249.0

def test_cn_split_adjusted():
    rows = [("d1", 2.0), ("d2", 2.1), ("d3", 1.05), ("d4", 1.1)]  # d3 为 2:1 折算
    adj = radar._adjust_splits(rows)
    assert adj[0][1] == pytest.approx(1.0) and adj[-1][1] == 1.1

def test_short_history_reports_n(sealed_scan, monkeypatch): ...  # 100 行 → n == 100，正常出数
def test_drops_unclosed_bar(sealed_scan, monkeypatch): ...      # CN、末行=今天、now=10:00 上海 → date 为倒数第二行
def test_requires_seal(radar_env, monkeypatch): ...             # 未封印 → SealError
def test_fetch_error_returns_error(sealed_scan, monkeypatch): ... # fetch 抛异常 → 含 "error" 键
```

- [ ] **Step 2:** FAIL → **Step 3:** 实现 → **Step 4:** PASS
- [ ] **Step 5:** 手工 smoke（联网，非测试）：`.venv/bin/python -c "from prism.scripts import radar as r; print(r.etf_position('SOXX','US','<已封印日期>')); print(r.etf_position('sh512480','CN','<已封印日期>'))"`，两只都要出数。可借 Task 10 的真实封印一并验证
- [ ] **Step 6:** commit `feat(radar): ETF 250d position with split adjust`

### Task 6: 输入新鲜度（surf + macro）

**Files:** Modify `prism/scripts/radar.py`, `prism/scripts/test_radar.py`

**Interfaces:**
- Consumes: `verify_seal`；`prism.scripts.macro_registry.read_transmission_map(slug, variant)`
- Produces:
  - `latest_surf_scan(scan_date: str, *, today: date | None = None) -> dict | None`：先 `verify_seal`（surf matrix 含价格判断）；取 `_SURF_SCANS` 下最大日期目录里的 `matrix.yaml`；无目录/无文件 → None；返回 `{date, age_days, stale, too_early: [name], follow: [name]}`，缺格返回空表；`stale = age_days > SURF_STALE_DAYS`
  - `macro_freshness(*, today: date | None = None) -> dict`：读 `global-macro-rates-liquidity` / `opus4.8` 的 transmission_map；返回 `{generated, age_days, stale, regime}`（`regime` = 原样的 `regime` 段，不含 holdings）；缺文件 → `{stale: True, error}`

- [ ] **Step 1:** 测试：正常 matrix → too_early/follow 名称列表与 age_days；`test_surf_missing_cells`（matrix 只有 `cells: {}`）→ 两个空表；空 scans 目录 → None；age 15 天 → stale True；macro generated 距今 31 天 → stale True 且 `"holdings" not in result["regime"]`
- [ ] **Step 2:** FAIL → **Step 3:** 实现 → **Step 4:** PASS
- [ ] **Step 5:** commit `feat(radar): surf/macro input freshness readers`

### Task 7: scores.yaml 校验

**Files:** Modify `prism/scripts/radar.py`, `prism/scripts/test_radar.py`

**Interfaces:**
- Produces:
  - `VETOES = ("priced_in","no_pure_smallcap","macro_headwind_financing","hk_only")`
  - `SCORE_ITEMS = ("change_intensity","elasticity","unpriced","macro","catalyst","falsifiability")`
  - `validate_scores(data: dict) -> list[str]`
  - `top_n(data: dict, n: int = 5) -> list[str]`：按 `total` 降序取 scored 条目的 slug

scores schema：`{scan_date, industries: [{slug, status ∈ ("vetoed","scored","not_evaluated"), veto?, reason?, items?: {k: {score: int, evidence: str, proxy: bool}}, total?, counter_evidence?}], top5: [slug], dropped: [slug], dropped_none_reason?: str}`

校验规则（spec §4.2–4.3）：slug 必须在 universe；vetoed 必须有合法 `veto` + 非空 `reason`；scored 必须 6 项齐全、score ∈ 0..5、score > 0 时 evidence 非空、`total == sum`；`top5` 每个 slug 都是 scored 且有非空 `counter_evidence`；`dropped` 为空时必须有 `dropped_none_reason`。

- [ ] **Step 1:** 测试：每条规则一个反例 + 一个全通过样例
- [ ] **Step 2:** FAIL → **Step 3:** 实现 → **Step 4:** PASS
- [ ] **Step 5:** 跑旧树 `.venv/bin/python -m pytest tests -q`，与 `git stash` 前 main 基线对比，不得新增失败
- [ ] **Step 6:** commit `feat(radar): scores validator`

### Task 8: 工作流文档 + 路由 + 边界说明

**Files:** Create `prism/workflows/08-radar.md`; Modify `.claude/skills/prism/SKILL.md`, `surf/DESIGN.md`（附录 B 末尾）, `prism/DESIGN.md`（§1.3）

内容要求：
- `08-radar.md` 照 spec §6 的 Step 1–5 写，每步写清调用哪个 `radar.*` 函数、读写哪个文件。页首放 spec §1 的「诚实前提」原文。硬规则：
  - `seal_drivers` 之前禁止调用 `etf_position` / `latest_surf_scan` / `market_data`
  - web 检索用 serper/tavily/exa，consensus 不用 WebSearch
  - 漏斗：预筛全宇宙 → 深评 20–30 个，可按原型派 subagent，主 agent 以 `ls` 核落盘
  - 写完 `scores.yaml` 必须 `validate_scores` 返回空
  - 立项（Step 5）先 `list_variants` 查重，`create_topic(slug, name, 'industry', 研究问题, geo, 'deep', 'opus4.8')`，研究问题写入原型、驱动力、证伪指标；必须用户在对话中确认后才能 `set_status(..., 'promoted', topic_slug=...)`
  - `report.md` 页首写输入新鲜度（surf / macro 过期天数）
- SKILL.md 路由表加 spec §6 的 4 行，指向 `prism/workflows/08-radar.md`
- surf DESIGN 附录 B 加一行：「例外：`prism/radar` 只读 `surf/scans/*/matrix.yaml` 与 `channel_A_industry_scan.md` 作可选输入，不 import、不写 surf」
- prism DESIGN §1.3 加一句：radar（08）在 00 之前，负责选行业

- [ ] **Step 1:** 写四处文档
- [ ] **Step 2:** 自检：`grep -n "radar" .claude/skills/prism/SKILL.md surf/DESIGN.md prism/DESIGN.md`，每个文件都有命中；`08-radar.md` 引用的每个函数名都在 `radar.py` 里存在（`grep -o "radar\.[a-z_]*" prism/workflows/08-radar.md | sort -u` 逐个对照）
- [ ] **Step 3:** commit `docs(radar): workflow 08 + routing + surf boundary note`

### Task 9: 行业宇宙种子（LLM 操作）

**Files:** Create `prism/radar/universe.yaml`

- [ ] **Step 1:** 收集名称：`surf/theme_cache.json`（dict，508 条）里 `is_trend_carrier: true` 的 `theme` 字段去重（只取名称，**不读任何行情 csv**）+ `prism/topics/*/` 里 type 为 industry/arena 的 topic 的 display_name
- [ ] **Step 2:** LLM 去重归一为约 150 条。只能在港股交易的主题（如「医药·港股」）不入宇宙（spec §5）；`hk_only` 否决留给深评时才发现纯标的只在港股的行业；每条填 archetypes（可多选）、代表 ETF（A 股用新浪代码 `sh/sz` 前缀，美股 ticker；没有就填 null）、prism_topics、surf_themes
- [ ] **Step 3:** `.venv/bin/python -c "from prism.scripts import radar as r; print(r.validate_universe(r.read_universe()))"` → `[]`
- [ ] **Step 4:** commit `data(radar): seed industry universe`

### Task 10: 第一期月扫（按 08-radar.md 执行）

**Files:** Create `prism/radar/scans/2026-11-xx/{drivers.md,_seal.json,scores.yaml,report.md}`、`state.yaml`、`indicators.yaml`、`log.md`

- [ ] **Step 1:** `init_scan(today, "monthly")` → 写 drivers.md（先读 macro `m_regime_read`，再 web 检索四类事件）→ `seal_drivers`
- [ ] **Step 2:** 完成 Task 5 Step 5 的联网 smoke
- [ ] **Step 3:** 预筛 → 深评 → `scores.yaml`；`validate_scores` 返回 `[]`
- [ ] **Step 4:** Top 5 `set_status(..., "watch")`，每个 `upsert_indicator` 2–3 条并 `record_reading` 首个读数
- [ ] **Step 5:** 写 `report.md`（新鲜度、Top 5 与反面证据、淘汰名单或理由、立项建议），在对话中把立项建议交给用户确认；本 task 不自动立项
- [ ] **Step 6:** commit `docs(radar): scan #001 monthly`
