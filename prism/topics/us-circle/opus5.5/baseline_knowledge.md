---
slug: us-circle
variant: opus5.5
written_at: '2026-11-25T00:00:00+00:00'
training_cutoff_estimate: 2026-06
---

# 训练知识 Baseline — Circle Internet Group（CRCL, NYSE）

> 本文记录 LLM 在**训练截止时**对该 topic 的认知现状。
> 后续 web-search / 用户资料的事实校准必须 cite 本文记忆条目。

## 〇、基本信息（company）

- **主代码**：`US_CRCL`（NYSE: CRCL，与 topic.yaml `scope.ticker` 一致）
- **多市场上市**：单市场（NYSE 普通股；无 ADR / 无第二上市）
- **市场属性**：美股 9:30-16:00 ET，无涨跌停；IPO 于 2025-06，历史交易数据仅约 1.5 年，长周期估值锚（历史 PE/PS 分位）不可用，只能拿同业 + 自身 forward 倍数做锚

## 一、关键事实记忆（24 条）

- `[fact-01]` Circle Internet Group 2025-06-05 于 NYSE 上市，IPO 定价 $31/股，首日收盘约 $83（+168%），2025-06 下旬最高约 $298/股 → 置信度：高 | time_sensitivity：**快变**
- `[fact-02]` FY2024 营收及储备收入 $1.677B，持续经营净利润 $155.6M；distribution costs $1.01B（约占收入 60%）→ 置信度：中 | time_sensitivity：静态（已披露）
- `[fact-03]` 收入结构高度单一：储备收入（reserve income）占收入 95%+，其余为订阅服务费/交易费（"other revenue"）→ 置信度：高 | time_sensitivity：**慢变**
- `[fact-04]` 储备资产主要注入 BlackRock 管理的 Circle Reserve Fund（政府货币市场基金，短债/回购），BNY Mellon 托管 → 置信度：高 | time_sensitivity：慢变
- `[fact-05]` USDC 流通量 2025 年中约 $60B，2025 年底约 $70-75B；Tether USDT 约 $150-180B，USDC 份额约 25-30% → 置信度：中 | time_sensitivity：**快变**
- `[fact-06]` 分发成本核心是 Coinbase：Coinbase 平台持有的 USDC 对应储备收入按约 50% 分成，另有固定年费；该协议 2026 年到期需重谈 → 置信度：中 | time_sensitivity：慢变
- `[fact-07]` 美国 GENIUS Act 于 2025-07-18 签署成法：支付型稳定币须 1:1 储备（现金/短债等）、**禁止向持有人支付利息或收益**、流通量 >$100 亿由联邦监管（OCC/Fed 路径）、<$100 亿可选州监管 → 置信度：高 | time_sensitivity：静态
- `[fact-08]` Circle 向 OCC 申请设立国家信托银行（First National Digital Currency Bank），2025 年获**有条件批准** → 置信度：中 | time_sensitivity：慢变
- `[fact-09]` Circle 2025-01 收购 Hashnote（代币化货币基金 USYC），把储备资产代币化能力并入 → 置信度：中 | time_sensitivity：静态
- `[fact-10]` Arc：Circle 自建、以 USDC 为 gas 的 Layer-1 支付链，2025-10 上线测试网，主网原计划 2026 年 → 置信度：中 | time_sensitivity：**快变**
- `[fact-11]` Circle Payments Network（CPN）2025-05 上线，面向跨境支付/资金调拨，收交易费 → 置信度：中 | time_sensitivity：慢变
- `[fact-12]` 竞争格局：Tether（USDT，及合规版 USAT）、PayPal PYUSD（$1-3B 级）、Ripple RLUSD、Ethena USDe（合成美元）、银行联盟稳定币（JPMD 等）、Walmart/Amazon 传探索发行 → 置信度：中 | time_sensitivity：**慢变**
- `[fact-13]` Circle 曾披露储备收入对利率的敏感性：约 100bp 降息对应年化储备收入减少 $600M 量级（按当时 USDC 规模）→ 置信度：低 | time_sensitivity：**快变**
- `[fact-14]` 美联储 2025 年 9/10/12 月连续降息，政策利率降至 3.50-3.75% 区间 → 置信度：中 | time_sensitivity：**快变**
- `[fact-15]` 2025 Q2：收入及储备收入 $658M，净亏损 $482M（含 IPO 相关股权激励约 $424M）→ 置信度：中 | time_sensitivity：**快变**
- `[fact-16]` 2025 Q3：收入及储备收入约 $740M，净利润约 $214M，并上调全年"其他收入"指引 → 置信度：中 | time_sensitivity：**快变**
- `[fact-17]` 2025-12 IPO 锁定期到期，早期股东/内部人减持压力集中释放 → 置信度：中 | time_sensitivity：**快变**
- `[fact-18]` CRCL 股价 2025H2 自约 $298 的高点大幅回落，2026 年上半年大致在 $60-100 区间波动（具体点位不确定）→ 置信度：低 | time_sensitivity：**快变**
- `[fact-19]` IPO 发行约 3,400 万股 @$31，公司募资约 $1.05B；上市后总股本约 2.2-2.4 亿股（含 Class A/B）→ 置信度：中 | time_sensitivity：慢变
- `[fact-20]` USDC 在稳定币**链上转账金额**中的占比高于 USDT（USDC 约六成以上转账额），但存量规模远小于 USDT → 置信度：低 | time_sensitivity：慢变
- `[fact-21]` Circle 与 ICE（洲际交易所）等机构就代币化资产/结算有合作探索（细节不确定）→ 置信度：uncertain | time_sensitivity：慢变
- `[fact-22]` Circle 战略主线：从"发行方"转向"支付网络"——Arc 主网 + CPN 扩张，目标把"其他收入"做成第二增长曲线 → 置信度：中 | time_sensitivity：慢变
- `[fact-23]` 监管横向：欧盟 MiCA 下 USDC 属合规 EMT；香港《稳定币条例》2025-08 生效，发牌制 → 置信度：中 | time_sensitivity：慢变
- `[fact-24]` Circle 员工规模约 1,000 人量级，资产负债表持有大量自有现金及 USDC 相关资产 → 置信度：低 | time_sensitivity：慢变

**统计**：静态 3 条 / 慢变 8 条 / 快变 13 条。快变且置信度 高/中 的 fact：01、05、14、15、16、17（+ 13 为低置信也须校准）——第五节 query 必须逐条覆盖。

## 二、关键人物 / 公司 / 产品

- **Jeremy Allaire**：Circle 联合创始人兼 CEO，稳定币立法的主要游说者之一，公开叙事核心是"USDC 作为互联网货币层"。
- **Sean Neville**：联合创始人、董事会成员，偏技术/协议。
- **Heath Tarbert**：总裁，前 CFTC 主席，负责法律/监管与全球化。
- **Jeremy Fox-Geen**：CFO，负责 IPO 后资本市场沟通与指引口径。
- **Dante Disparte**：首席战略官兼全球政策负责人。
- **Brian Armstrong / Coinbase**：最大分发伙伴，也是最大成本项（分成）；双方 2026 年分成协议重谈是核心变量。
- **BlackRock**：Circle Reserve Fund 管理人；**BNY Mellon**：托管。
- **Tether**：最大竞争对手，USDT 存量约 USDC 的 2-3 倍；合规版 USAT 瞄准美国市场。

## 三、产业链 / 竞争格局认知

1. **发行方经济学**：稳定币发行 = 吸收美元负债 → 买入短债/回购 → 赚"储备收益率 − 分发分成 − 运营成本"的息差。收入几乎等于"流通量 × 短期利率 × 净留存率"，本质是一门**利率敏感的现金管理生意**，规模效应极强、边际成本近零。
2. **分发为王**：用户在哪，USDC 就在哪。Coinbase、Binance 等交易所/钱包掌握分发，议价权强，分成比例高（Coinbase 约 50%）。这使 Circle 的净息差远低于名义储备收益。
3. **合规护城河**：GENIUS Act 后美国路径清晰（1:1 储备、禁止付息），Circle 先发合规 + OCC 信托牌照 + MiCA 合规，理论上受益于"合规溢价"；但同一部法律也把银行、支付巨头合法地放进赛场。
4. **竞争分层**：USDT 主打新兴市场/离岸流动性；USDC 主打合规机构与链上 DeFi；PYUSD/RLUSD/银行币争夺支付与结算场景。GENIUS 禁止付息，意味着**收益型稳定币（USDe 等）与合规支付币分道**，Circle 所在的"合规支付币"赛道竞争加剧但天花板被法规打开。
5. **第二曲线**：Arc（USDC 为 gas 的 L1）+ CPN（跨境支付网络）+ USYC（代币化国债）试图把 Circle 从"卖美元利息"变成"收网络费"，但当前收入占比仍是个位数。

## 四、训练知识盲点（自我承认）

- **2026 年 1-11 月的全部财务与经营数据**（Q4 2025、Q1-Q3 2026 财报、USDC 最新流通量、指引变化）完全空白。
- **当前股价、市值、估值倍数、共识目标价、做空比例**：训练截止后已过 5 个月，全部不可用。
- **Coinbase 分成协议 2026 年重谈的进展与条款变化**：不知道是否已重签、比例是否下调/上调。
- **Arc 主网是否已上线、采用率、CPN 交易量**：不知道。
- **GENIUS Act 实施细则**（OCC 最终规则、州际互认、外国发行方过渡安排）落地到什么程度：不清楚。
- **银行系稳定币进展**（JPM/BofA/Citi 等联盟是否已发行、规模）与 Walmart/Amazon 是否入局：不清楚。
- **竞争份额变化**：USDT 合规版 USAT 的实际规模、PYUSD/RLUSD 的增速。
- **利率路径**：2026 年 Fed 已降息几次、市场对 2027 的定价——直接影响储备收入模型。
- **股本结构变化**：锁定期后增发/回购/可转债、SBC 稀释。

## 五、需要 web-search 校准的优先项

**质检**：快变+高/中 fact 共 6 条（01/05/14/15/16/17）+ 快变低置信（13/18）→ 下列 query 逐条覆盖。

1. `Circle CRCL stock price today November 2026`（fact-01/18 快变）
2. `Circle Q3 2026 earnings results USDC circulation reserve income`（fact-15/16 快变）
3. `USDC circulating supply November 2026 market share vs USDT`（fact-05 快变）
4. `Circle Coinbase revenue share agreement 2026 renewal terms`（fact-06 盲点）
5. `Circle Arc mainnet launch 2026 status adoption`（fact-10 快变）
6. `GENIUS Act OCC implementing rules stablecoin 2026 status`（fact-07/23 盲点）
7. `Fed rate cuts 2026 path December FOMC reserve income impact`（fact-13/14 快变）
8. `Circle CRCL analyst price target consensus 2026`（估值锚，盲点）
9. `Circle OCC national trust bank charter approval 2026`（fact-08）
10. `bank stablecoin consortium JPMorgan 2026 launch USDC competition`（fact-12 盲点）

## 六、prescan 校准结果（2026-11-25 回写，12 条 query，校准率 76% = partial）

### 被推翻（thesis_v0 不得再引原 fact）
- `[fact-01/18]` 训练时记得股价在 $60-100 → 实际 2026-11-20~25 收盘 **$46.59-51.34**，52 周高 $140，过去 12 个月 **−29%**（macrotrends / finviz / stocktitan）
- `[fact-10]` Arc「计划 2026 主网」→ 实际 **2026-09-16 主网已上线**；2026-05 已上线 Agent Stack，x402 agent 支付为主用例（circle.com / arc.io）
- `[fact-08]` OCC 信托银行「有条件批准」→ 实际 **2026-07-10 获最终批准**，实体名 Circle National Trust（investor.circle.com / Reuters）
- `[fact-05]` USDC 流通量 → 2026 年内**见顶 $79.2B 后回落**（Allium），2026-11-03 调整后链上供给约 **$62.84B**（另一口径 11-21 份额 24.2%）；USDT 约 $184B，比值 2.9:1。份额从 2025Q3 的约 29% 降至 **24.2%**
- `[fact-13/14]` 「降息周期」→ 2026-03 有效利率约 **3.65%**，2026 年市场一度定价**加息**（JPM 预计 12 月加息），单边降息假设不成立
- `[fact-06]` Coinbase 协议「2026 到期重谈」→ 实际为**每三年自动续约、近乎永久、不可单方终止**（Coinbase CFO 表述）
- `[fact-16]` Q3 2025 数字已过时 → Q3 2026：收入及储备收入 **$865M（+17% YoY / +23% QoQ）**，平均 USDC $73.3B（+8% YoY），adj EBITDA **$317M**（vs Q3'25 $171.5M）；另有 $182M 费用/亏损项待核（Yahoo）

### 被验证
- `[fact-03]` 储备收入占收入约 **94%**（Allium Q2'26 估算）→ 置信度 高 → 高+
- `[fact-07]` GENIUS Act 2025-07-18 成法；**OCC 最终规则 2026-11 发布，2027-01-18 生效**（occ.gov bulletin 2026-50 / Federal Register）
- `[fact-12]` 银行联盟：**21 家银行 2026-09-01 宣布成立发币公司，目标 2027H1 发行**，已出资约 $270M

### 新增事实（训练截止后）
- Q4 2025：储备收入 $733M，USDC 流通量 $75.3B（+72% YoY）
- Q1 2026：收入 $694.1M（+20% YoY），USDC $77.0B，**渠道分成 $405.4M = 58.4% 收入**
- Q2 2026：储备收入 $668M（**仅 +5% YoY**），平均 USDC +25% YoY（量增价减的拉扯已显现）
- 卖方共识：均值目标 **$89.6-104.7**（28-38 位分析师），区间 **$34-235**（marketbeat / benzinga / chartmill）——与现价差 ~90%
- 2026-11-17 DBS 与 Circle 合作，扩大亚洲机构 USDC 接入（Reuters）
- 2026-06 USDT+USDC 30 天净赎回 $16B，稳定币总供给收缩

### 仍未校准
- USDC 流通量下滑的归因（周期性去杠杆 vs 份额流失）无一手数据
- Coinbase 分成的精确条款（比例是否随规模变化）
- 其他收入（Arc/CPN/订阅）的拆分与增速

