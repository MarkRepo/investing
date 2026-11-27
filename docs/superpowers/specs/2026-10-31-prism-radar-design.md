# prism radar · 行业雷达 设计

> 日期：2026-10-31 ｜ 状态：待批 ｜ 归属：prism（`prism/radar/`）
> 前身：`prism/10x_prescan_20260721.md`（一次性手工预研）。radar 是它的**常态化、可追踪**版本。

## 1. 为什么做

prism 现在是「用户定行业 → 深研」。用户要的是反过来：**系统根据世界局势与行业跟踪，主动筛出未来 1–2 年可能 5 倍以上的行业**，再交 prism 深研。

**诚实前提（写进每期报告页首）**：1–2 年 5 倍的基础概率约 1–3%。radar 不承诺"找到 5 倍股"，目标是把候选的命中概率提到 15–25% 档，并让错的候选尽快被淘汰。成功标准是前向日志里"立项候选"的事后表现，不是单期报告写得多漂亮。

## 2. 目标 / 非目标 / 反目标

**目标**
- 每周维护一份「驱动力清单」（世界局势 → 受益/受损行业）
- 每月对固定行业宇宙全量打分，产出 Top 5 + 立项建议
- 每个候选行业挂 2–3 个领先指标，状态机推进（观察→升温→立项→淘汰），前向记录
- 立项 = 新建/复用 prism industry topic，深研交给现有 prism 链路

**非目标**
- 不做个股选择与估值（那是 prism company 的事）
- 不做交易计划、止损（那是 surf 的事）
- 不做历史回测（理由同 surf DESIGN §3：A 股板块历史有前视偏差，且无法区分真趋势与炒作）

**反目标（即使跑通也算失败）**
- 排行榜被已涨完的明星赛道霸占（"阶段错"，存储那轮的教训）
- 先看涨跌再编驱动力（事后合理化）
- 只增不减：候选只进不出，状态机里永远没有「淘汰」

## 3. 与 surf、prism 的关系（用户已定：方案 2）

```
           世界局势 / 产业事件
                  │
   radar 驱动力清单（自扫，12–24 月尺度）
                  │   ◄── 可选只读 surf/scans/{最新}/ : matrix.yaml、channel_A_industry_scan.md（过期则跳过）
                  ▼
   行业宇宙打分（月）→ 状态机（周）
                  │ 立项
                  ▼
   prism industry topic → arena → company（现有链路）
```

- **radar 只读 surf，surf 一行不改。** surf 的隔离边界（surf DESIGN 附录 B「prism 不感知 surf」）在本设计里**放宽为"prism/radar 只读 surf 的扫描产物文件"**；不 import surf 代码，不写 surf 任何文件。surf DESIGN 附录 B 需加一行注明此例外（这是唯一对 surf 侧的改动，纯文档）。
- **读 surf 的什么、用来干嘛**：
  - `matrix.yaml` 的 `too_early` 格 = radar 的天然候选来源（逻辑成立、市场未认，正是 1–2 年 5 倍的位置）
  - `follow` 格 = 「可能已被定价」的提示（判据仍以 radar 自拉行情为准）
  - `channel_A_industry_scan.md` 的宏观前提与证据表 = 驱动力的交叉参考，不是替代
- **radar 不依赖 surf 更新。** 硬否决与打分所需的行情（代表 ETF 250 日位置、ret250）**一律由 radar 自己用 `market_data` 拉**，不读 surf 的 ETF csv 作判据。surf 只是加分输入：`too_early` 格补候选、通道 A 作交叉参考。surf 最新扫描距今 > 14 天视为过期（当前就是：#002 停在 2026-09-22），过期时这两项跳过，报告标注「surf 输入过期 N 天」。不催用户跑 surf。
- **为什么 radar 要自扫驱动力而不完全依赖通道 A**：通道 A 是 3 周–3 个月的交易尺度，会忽略 12–24 月的慢变量（技术 S 曲线、产能周期、地缘重构）。

## 4. 核心方法

### 4.1 五种 5 倍原型

每个候选必须归入一种原型；原型决定看什么领先指标、怎么证伪。

| 原型 | 例子 | 领先指标 | 典型证伪 |
|---|---|---|---|
| 供需反转 | 存储、铀、航运 | 合约价、库存周数、扩产周期 | 价格环比转负、龙头宣布大扩产 |
| 渗透率 S 曲线 5%→20% | GLP-1、光模块 | 出货量、渗透率、大厂 capex | 渗透停滞、技术路线被替代 |
| 政策/地缘冲击 | 国产替代、关键矿产、军工 | 法规落地、订单、补贴额度 | 政策反转、执行低于预期 |
| 单一催化重估 | biotech 读出、license-out | 读出日期、BD 管线 | 数据失败 |
| 困境反转 | 资产负债表修复 | 债务重组、毛利拐点 | 再融资失败/定增（海目星教训） |

### 4.2 打分

**硬否决（任一即出局，写明哪条）**
1. 已涨完：代表 ETF/龙头 ret250 > 150% 或 250 日位置分位 > 85%，且领先指标二阶导已转负
2. 无小市值纯标的：找不到 ≥3 只市值 < 300 亿人民币（美股 < 50 亿美元）、该业务收入占比 > 50% 的 A 股/美股标的
3. 宏观逆风 × 依赖融资：`transmission_map` 判该行业 regime_hurt 命中当前体制，且行业普遍需外部融资扩张
4. 港股独占：可交易标的只在港股（用户当前不能交易港股）

**打分项（各 0–5，权重写在模板里，首期等权，前向复盘后再调）**
- 变化强度：领先指标的方向与二阶导
- 弹性：经营杠杆、利润率弹性、小市值集中度
- 未定价：一致预期上修是否滞后、卖方覆盖稀少、估值在自身历史分位
- 宏观顺逆风：读 `global-macro-rates-liquidity` 的 `transmission_map.yaml`
- 硬催化：12–24 月内有日期可锚的事件
- 证伪清晰度：领先指标能否每周/每月观测

打分由 LLM 在对话里做（prism 铁律：脚本零 LLM），每项必须附证据 URL 或数据出处，无证据记 0 分。

### 4.3 防自我欺骗

- **驱动力先于行情落笔**：`drivers.md` 写完后调 `radar.seal_drivers(date)`，把 sha256 + 时间戳写入 `scans/{date}/_seal.json`；读 surf 扫描和 `market_data` 的函数先校验封印存在且 hash 一致，否则拒绝。用脚本闸门而非自动 git commit（本仓 commit 只在用户要求时做）。与 surf 铁律 2 同源。
- **必写反面证据**：每个 Top 5 候选至少一条"为什么它可能不是 5 倍"。
- **淘汰必须发生**：每月报告必须列本期淘汰名单，空着要写理由。

## 5. 数据对象

```
prism/radar/
  universe.yaml          # 行业宇宙（~150 条）：slug、名称、市场(CN/US)、原型候选、代表 ETF、关联 prism topic、surf 主题键
  indicators.yaml        # 领先指标登记表：indicator_id、行业 slug、名称、来源/取数方式、频率、阈值(升温/淘汰)
  state.yaml             # 候选状态机：行业 slug → status(watch|heating|promoted|dropped)、since、reason、history[]（每次状态变化追加）
                         # dropped 非终态：可重新入册，但须由不同于淘汰时的驱动力触发；同一驱动力冷却 1 个月
  log.md                 # 前向日志，只追加不改历史（状态变化、立项、淘汰、事后回看）
  scans/{YYYY-MM-DD}/
    drivers.md           # 驱动力清单（看行情前写）
    scores.yaml          # 月度：全宇宙打分 + 否决原因（周扫可无）
    report.md            # 本期简报：Top 5、状态变化、淘汰名单、输入新鲜度
```

- `universe.yaml` 种子：合并 surf `theme_cache.json`/`themes.json` 的主题（去掉 HK 独占）与现有 prism industry/arena topic，LLM 去重归一。只给名称不给行情（同 surf 主题归一铁律）。
- `indicators.yaml` 模式参照 `prism/scripts/macro_registry.py` + `macro_inputs.yaml`：登记 + 取数函数 + 读数历史。

## 6. 工作流

新增 `prism/workflows/08-radar.md`，SKILL.md 路由加：

| 用户说 | 执行 |
|---|---|
| 「prism 雷达」/「雷达周扫」 | 周扫：Step 1 → 3 |
| 「雷达月扫」/「行业筛选」 | 月扫：Step 1 → 5 |
| 「雷达加扫 {事件}」 | Step 1（仅该事件）→ 3 |
| 「雷达立项 {行业}」 | Step 5（仅该行业） |

- **Step 1 驱动力**：web 检索（serper/tavily/exa，见 memory：别用 WebSearch 查 consensus）宏观、地缘、技术、政策四类近期事件 → 写 `drivers.md`，每条含：事件、证据 URL、受益/受损行业、原型、时间窗。先读 macro topic 的 `m_regime_read` 当前体制。
- **Step 2 读输入**：radar 自己用 `market_data` 拉代表 ETF 的 250 日位置/ret250；读 surf 最新扫描（可选，判新鲜度）、macro topic 的 `transmission_map.yaml` **`regime` 段**、领先指标读数。
  - `transmission_map` 按持仓公司组织，没有行业维度：radar 只读 `regime`（体制状态），**行业顺逆风映射由 radar 自己在 `scores.yaml` 里判**，不改 macro topic。
  - macro 读数过期（> 30 天）时同样标注照跑，体制判断以本期 `drivers.md` 的宏观段为准，报告里建议用户刷新 macro topic。当前 macro 停在 2026-07-28，之后美联储 9 月已加息，首期必然走这条。
- **Step 3 状态机推进**：逐个在册候选核对领先指标 → 升温/淘汰/维持，写 `state.yaml` 与 `log.md`，出 `report.md`。
- **Step 4（月）全宇宙打分，漏斗式**：
  1. 廉价预筛（全宇宙）：港股独占、代表 ETF 250 日位置/ret250、surf 已判格（有则用）、与本期驱动力是否挂钩。不挂钩任何驱动力且无在册状态的行业记 `not_evaluated`，不算否决。
  2. 深评（预筛幸存者，预期 20–30 个）：剩余硬否决 + 六项打分。可按原型分片派 subagent 并行，主 agent 汇总（文件落盘以主 agent `ls` 为准，见 memory）。
  3. 纯度（否决第 2 条）由 LLM 估计 + 出处（年报分部/公司公告/卖方），不要求逐股取财报。
  4. 没有登记指标的行业，"变化强度"与"二阶导"用代理判断（现场 web 查数 + URL），在 `scores.yaml` 标 `proxy: true`。
  新进 Top 5 的行业以 `watch` 入状态机，并在此时登记 2–3 个领先指标。
- **Step 5 立项**：`heating` 且总分达阈值（首期 Top 3）→ 查重 `list_variants` → 复用已有 topic 或 `create_topic(..., 'industry', ...)`，在 topic 研究问题里写入 radar 的原型、驱动力和证伪指标 → 状态置 `promoted`。立项需用户在对话中确认。

## 7. 调度

- 第一期**不做定时**，与 surf 一致：靠对话触发。
- P1 的领先指标读数由 LLM 在 Step 3 现场 web 查数后写入 `indicators.yaml` 读数历史（带 URL）；P2 才把能脚本化的指标改成取数函数。
- P2 可选：launchd 每周跑领先指标取数脚本（纯 CRUD，零 LLM），结果落 `indicators.yaml` 读数历史；判断仍在对话里做。

## 8. Web

`/prism/radar`：驱动力清单、Top 5、状态机看板（四列）、淘汰名单、输入新鲜度。
⚠ `app/routes/prism.py` 有 `@router.get("/{slug}")` 通配，`/radar` 路由必须在它之前注册，否则 `radar` 会被当成 slug。只读，不在页面写状态。

## 9. 分期

- **P1**：`08-radar.md` workflow、`universe.yaml` 种子、`state.yaml`/`indicators.yaml` 空模板与读写脚本（`prism/scripts/radar.py`，带测试）、SKILL 路由、surf DESIGN 附录 B 补一行；跑第一期月扫，产出首份 `report.md`。
- **P2**：领先指标取数函数 + 每周追踪 + `/prism/radar` 页面。
- **P3**：立项与 prism topic 打通（topic 反链 radar 来源）、季度前向复盘（立项候选实际表现 vs 打分），据此调权重。

## 10. 约束

- 市场：A 股 + 美股；港股标的可写入链条但标不可交易（同 surf 规则）
- 风险画像：可接受腰斩、可满仓；radar 报告建议组合层面同时持有 4–6 个**不同原型**的候选，不押单一主线
- 脚本零 LLM、碰行情用 `.venv/bin/python`、测试两棵树都跑（见 memory）

## 11. 留给实现者

打分模板的具体格式、`universe.yaml` 字段细节、`radar.py` 函数划分、报告版式、web 模板样式。

## 12. 我替用户做的决定（待其复核）

- radar 放在 `prism/` 内而非独立系统
- 驱动力自扫 + 行情自拉，surf 仅作可选输入（过期阈值 14 天）
- 硬否决的数字阈值（ret250 150%、位置分位 85%、市值 300 亿/50 亿美元、纯度 50%）
- 打分首期等权；立项阈值 Top 3 且需对话确认
- P1 不做定时任务
- 防事后合理化用脚本封印（hash+时间戳），不自动 git commit
- macro 过期 > 30 天标注照跑，行业宏观映射由 radar 自判，不改 macro topic
- 月扫漏斗式：预筛 → 20–30 个深评；纯度 LLM 估计带出处；无指标行业用代理判断
- 淘汰可复活，但须新驱动力；同驱动力冷却 1 个月
