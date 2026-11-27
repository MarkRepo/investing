# Workflow 08 — 行业雷达 (Radar · 选行业)

**触发**：「prism 雷达」/「雷达周扫」→ 周扫 Step 1→3；「雷达月扫」/「行业筛选」→ 月扫 Step 1→5；「雷达加扫 {事件}」→ Step 1（只扫该事件）→3；「雷达立项 {行业}」→ 只跑 Step 5
**执行者**：对话里的 Claude。脚本 `prism/scripts/radar.py` 零 LLM，只做读写与机械计算
**定位**：prism 的上游。根据世界局势 + 行业跟踪，筛出未来 1–2 年可能 5 倍的行业，立项后交给 `00-research-topic.md`
**设计**：`docs/superpowers/specs/2026-10-31-prism-radar-design.md`

> **诚实前提（每期 report.md 页首照抄）**：1–2 年 5 倍的基础概率约 1–3%。radar 不承诺"找到 5 倍股"，目标是把候选的命中概率提到 15–25% 档，并让错的候选尽快被淘汰。成功标准是前向日志里"立项候选"的事后表现，不是单期报告写得多漂亮。

> **铁律**
> 1. **驱动力先于行情。** `seal_drivers()` 之前禁止调用 `radar.etf_position` / `radar.latest_surf_scan` / `market_data.*`，也不许读 `surf/scans/*/*.csv`。radar 的读行情函数会校验封印，未封印直接抛 `SealError`。
> 2. **淘汰必须发生。** 每期 report.md 必须有淘汰名单；空着要写理由（`dropped_none_reason`）。
> 3. **Top 5 必写反面证据**（为什么它可能不是 5 倍）。
> 4. **立项要用户点头。** Step 5 只出建议，用户在对话里确认后才 `create_topic` + `set_status(..., "promoted")`。
> 5. **radar 不依赖 surf。** surf 过期（> 14 天）照跑，只在报告里标注。不写 surf 任何文件。

```python
from prism.scripts import radar
```

一律用 `.venv/bin/python`。

---

## 五种 5 倍原型（打分时必须归类）

| 原型 key | 例子 | 领先指标 | 典型证伪 |
|---|---|---|---|
| `supply_demand` 供需反转 | 存储、铀、航运 | 合约价、库存周数、扩产周期 | 价格环比转负、龙头宣布大扩产 |
| `s_curve` 渗透率 5%→20% | GLP-1、光模块 | 出货量、渗透率、大厂 capex | 渗透停滞、技术路线被替代 |
| `policy_geo` 政策/地缘冲击 | 国产替代、关键矿产、军工 | 法规落地、订单、补贴额度 | 政策反转、执行低于预期 |
| `catalyst` 单一催化重估 | biotech 读出、license-out | 读出日期、BD 管线 | 数据失败 |
| `turnaround` 困境反转 | 资产负债表修复 | 债务重组、毛利拐点 | 再融资失败/定增（海目星教训） |

---

## Step 1：驱动力（看行情之前）

1. `p = radar.init_scan("{YYYY-MM-DD}", "weekly" | "monthly")` → 建 `prism/radar/scans/{date}/drivers.md` 骨架（已存在不覆盖）。
2. 读宏观体制：`radar.macro_freshness()` 只给 `regime` 段 + 过期天数（这一步不含行情，可以在封印前调）。再读 `prism/topics/global-macro-rates-liquidity/opus4.8/outputs/m_regime_read.md` 的结论段。**macro 过期（`stale: True`）**：照跑，本期宏观以 drivers.md 宏观节的新检索为准，报告建议用户刷新 macro topic。
3. web 检索四类近期事件：宏观 / 地缘 / 技术 / 政策。走 serper / tavily / exa（真实 URL）；**查一致预期别用 WebSearch**（会产出幻觉散文，见 memory）。路由细节见 `_web_search_routing.md`。
4. 每条驱动力填一行：`事件 | 证据URL | 受益行业 | 受损行业 | 原型 | 时间窗`。受益/受损行业尽量写 `universe.yaml` 里的 slug。周扫 5–10 条；月扫 10–20 条。
5. `radar.seal_drivers("{date}")`。封印后 drivers.md 不得改；要补就在 report.md 里写「封印后补记」并注明时间。

## Step 2：读输入（封印之后）

- `radar.latest_surf_scan(date)` → surf 最新 matrix 的 `too_early`（逻辑成立、市场未认 = radar 天然候选来源）、`follow`（可能已被定价的提示）、`speculation`（surf 判纯炒作）。返回 None 或 `stale: True` → 跳过这三项，报告标「surf 输入过期 N 天」，**不催用户跑 surf**。
- `radar.etf_position(code, market, date)` → 代表 ETF 的 `ret250` / `pos_pct` / `n`。**判"已被定价"一律以它为准**，不读 surf 的 csv。A 股 ETF 串行调用（新浪接口非线程安全）；返回 `error` 的写进报告，不臆造数字。
- 当前在册候选：`radar.read_state()`；每个候选的指标：`radar.indicators_for(slug)`。

## Step 3：状态机推进（周扫 / 月扫都做）

逐个在册候选（status 为 `watch` / `heating`）：

1. 对它的每个领先指标现场 web 查最新读数，`radar.record_reading(id, value=..., as_of=..., url=...)`（url 必填）。
2. 按指标的 `heat_rule` / `drop_rule` 与本期驱动力判断，调 `radar.set_status(slug, 新状态, reason=..., driver=...)`：
   - `watch → heating`：领先指标朝 `heat_rule` 方向兑现
   - `→ dropped`：`drop_rule` 触发，或驱动力消失，或 Step 2 显示已涨完（ret250 > `PRICED_RET250` 或 pos_pct > `PRICED_POS`，且指标二阶导转负）
   - `heating → watch`：降温但未证伪
   - `dropped → watch`：只能由**不同的**驱动力触发；同一驱动力须过 30 天冷却（脚本强制）
3. `driver` 填 drivers.md 里那条驱动力的事件名，便于日后复盘。
4. 写 `scans/{date}/report.md`（周扫版）：页首诚实前提 + 输入新鲜度（surf / macro 过期天数）→ 本期驱动力摘要 → 状态变化表 → 淘汰名单（或理由）→ 下期重点看什么。

周扫到此结束。

## Step 4：全宇宙打分（仅月扫，漏斗式）

宇宙：`radar.read_universe()`（约 150 条）。阈值常量在 `radar.py` 顶部。

1. **预筛（全宇宙，便宜）**：
   - 有代表 ETF 的跑 `etf_position`；ret250 > 150% 或 pos_pct > 85% → 候选否决 `priced_in`（深评时再确认指标二阶导；二阶导仍向上的降为"待深评"）
   - **`n < 250`（上市不足一年）时 `pos_pct` 只代表"上市以来"的位置**：`priced_in` 只作提示、不做否决，报告里注明 n
   - 与本期 drivers.md 任何一条都不挂钩、且不在状态机里的 → `not_evaluated`（不算否决）
   - surf 判 `speculation` 的 → 深评时重点查产业逻辑
2. **深评（幸存者，预期 20–30 个）**：先过剩余硬否决——
   - `no_pure_smallcap`：找不到 ≥3 只 市值 < 300 亿元（美股 < 50 亿美元）且该业务收入占比 > 50% 的 A 股/美股标的。纯度用 LLM 估计 + 出处（年报分部/公告/卖方），不要求逐股取财报
   - `macro_headwind_financing`：当前体制对该行业逆风，且行业普遍依赖外部融资扩张
   - `hk_only`：纯标的只在港股（用户当前不能交易港股）
   
   未否决的六项各打 0–5：`change_intensity`（领先指标方向与二阶导）、`elasticity`（经营杠杆、小市值集中度）、`unpriced`（一致预期上修滞后、覆盖少、估值历史分位）、`macro`（体制顺逆风，radar 自判，不改 macro topic）、`catalyst`（12–24 月内有日期的事件）、`falsifiability`（指标能否每周/月观测）。分数 > 0 必须带 evidence（URL 或数据出处）；没有登记指标的行业用代理判断并标 `proxy: true`。首期等权，`total` = 六项之和。
3. **可并行**：按原型分片派 subagent 深评，每个只回 yaml 片段；主 agent 汇总写文件。**落盘以主 agent `ls` 为准**，别信 subagent 报的写入成败（见 memory）。
4. 写 `scans/{date}/scores.yaml`（schema 见 `radar.validate_scores` docstring 与 spec §4.2），`top5` 用 `radar.top_n(data, 5)` 起草后人工复核，每个写 `counter_evidence`。
5. `radar.validate_scores(data)` 必须返回 `[]` 才算完成。
6. 新进 Top 5 且不在状态机里的：`set_status(slug, "watch", ...)`，并 `radar.upsert_indicator({...})` 登记 2–3 个领先指标（`heat_rule` / `drop_rule` 写成可观测的具体阈值），每个 `record_reading` 一个首读数。
7. report.md（月扫版）在周扫版基础上加：Top 5 表（原型 / 总分 / 核心驱动力 / 反面证据 / 领先指标）、否决分布统计、立项建议。

## Step 5：立项（需用户确认）

条件：`heating` 且本期总分进 Top 3（首期没有 heating 的，只出"建议观察"，不立项）。

1. 在对话里列出建议立项的行业 + 理由，**等用户确认**。
2. 确认后先查重：`from prism.scripts.topic import list_variants`，按 `universe.yaml` 的 `prism_topics` 和候选 slug 查。已有 topic → 复用，走「prism 推进」。
3. 新建：`create_topic(slug, 显示名, 'industry', 研究问题, geo, 'deep', 'opus4.8')`。研究问题里写清：原型、核心驱动力（引 drivers.md）、领先指标与证伪阈值、"1–2 年 5 倍是否成立"这一问。
4. `radar.set_status(slug, "promoted", reason=..., driver=..., topic_slug=新/复用的 topic slug)`。
5. 之后按 `00-research-topic.md` 走。

---

## 文件速查

| 文件 | 谁写 | 说明 |
|---|---|---|
| `prism/radar/universe.yaml` | 人/LLM 维护 | 行业宇宙；改完跑 `radar.validate_universe(radar.read_universe())` 须为 `[]` |
| `prism/radar/state.yaml` | `set_status` | 候选状态机，含 history |
| `prism/radar/indicators.yaml` | `upsert_indicator` / `record_reading` | 领先指标 + 读数历史 |
| `prism/radar/log.md` | `set_status` | 前向日志，只追加 |
| `prism/radar/scans/{date}/drivers.md` + `_seal.json` | Step 1 | 封印后不改 |
| `prism/radar/scans/{date}/scores.yaml` | Step 4 | 仅月扫 |
| `prism/radar/scans/{date}/report.md` | Step 3/4 | 每期简报 |
