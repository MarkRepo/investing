---
slug: global-uranium-supply
variant: opus5.5
written_at: 2026-11-01T12:00:00+08:00
training_cutoff_estimate: 2026-06
---

# 训练知识 Baseline — 全球铀与核燃料链 (Uranium & Nuclear Fuel, GLOBAL)

> 本文记录 LLM 在训练截止时的认知。后续 web-search / 用户资料的事实校准必须 cite 本文记忆条目。
> industry 类型，跳过第〇节。
> ⚠ 本 topic 目录里有 49 份 2026-05-28 的旧 web-search 材料（manifest 已登记，source_type=web-search），只能当背景，**不得当作期事实**引用；本期事实一律以 Step 4.5 prescan 新入库材料为准。

## 一、关键事实记忆

**供给端**
- `[fact-01]` 全球天然铀年产量约 1.5–1.7 亿磅 U3O8，反应堆年需求约 1.7–1.9 亿磅，缺口靠二次供给（库存、俄军备铀、再浓缩尾料）填补 → 置信度：中 | time_sensitivity：**慢变**
- `[fact-02]` Kazatomprom 是全球最大铀生产商，产量约占全球 40%，其 2024–2025 多次下调产量指引；2026 指引"接近但不超过合同义务" → 置信度：中 | time_sensitivity：**快变** ⚠
- `[fact-03]` Cameo 之外的西方主力生产者：Cameo (CCJ)、Orano、Paladin（Langer Heinrich）、Boss Energy（Honeymoon）、NexGen（Rook I，未投产）、Denison（Wheeler River，未投产）、UEC（美国 ISR 项目组合） → 置信度：高 | time_sensitivity：慢变
- `[fact-04]` 铀转化（UF6）和浓缩是全球最紧的环节之一，西方产能高度集中在 Cameo、Orano、Converdyn、Urenco；Centrus 是美国唯一有 HALEU 生产能力的公司 → 置信度：中 | time_sensitivity：**慢变**
- `[fact-05]` 2024-05 美国《Prohibiting Russian Uranium Imports Act》生效，2028 年前有豁免窗口，2027 年底部分豁免到期 → 置信度：中 | time_sensitivity：慢变（日期是静态，执行细节慢变）
- `[fact-06]` 尼日尔 2023 年政变后 Orano 的 Somair 矿停摆，2025 年尼日尔要求收回矿权；尼日尔占全球产量约 4–5% → 置信度：中 | time_sensitivity：**快变** ⚠

**需求端**
- `[fact-07]` 全球在运反应堆约 440 座，在建约 60–70 座，中国是最大在建市场（每年核准 10 台左右） → 置信度：中 | time_sensitivity：慢变
- `[fact-08]` AI 数据中心带动核电重启与 SMR 订单：微软-Constellation 三哩岛重启（2027 目标）、Amazon-Talen、Google-Kairos/小型堆，以及 Google 与现有核电站签 20 年 PPA → 置信度：中 | time_sensitivity：**快变** ⚠
- `[fact-09]` 公用事业铀库存覆盖从 2021 年的约 2.5 年降到 2025 年的约 1.2–1.5 年（口径各家不同） → 置信度：低 | time_sensitivity：**快变** ⚠
- `[fact-10]` 长协签约量连续多年低于反应堆替代需求（约 1.6–1.8 亿磅/年），2024–2025 年签约量约 1.0–1.3 亿磅 → 置信度：低 | time_sensitivity：**快变** ⚠

**价格与市场**
- `[fact-11]` 铀现货 2024 年初冲高到 106 美元/磅（16 年新高）后回落，2025 年在 70–85 美元区间；长协价从 2023 年的约 65 美元升到 2025 年的约 80–85 美元 → 置信度：中 | time_sensitivity：**快变** ⚠（prescan 已显示 2026-10 长协 96.5、现货约 90，本条已被推翻，见第六节）
- `[fact-12]` Sprott Physical Uranium Trust（U.UN / SRUUF）2021 年成立，持仓约 6,500 万磅以上，是现货市场最大的金融买家，其 ATM 融资能力决定是否继续买入 → 置信度：中 | time_sensitivity：**快变** ⚠
- `[fact-13]` 铀矿股与铀价的背离在 2024–2025 多次出现：现货创新高而 URA/NLR 下跌，归因于流动性、加息预期和 Sprott 停止买入 → 置信度：中 | time_sensitivity：**快变** ⚠
- `[fact-14]` 铀 ETF：URA（Global X Uranium，含核燃料全链）、URNM（Sprott Uranium Miners，纯上游）、NLR（VanEck Uranium & Nuclear，含核电运营） → 置信度：高 | time_sensitivity：静态
- `[fact-15]` SMR 公司：NuScale（SMR）、Oklo（OKLO）、Nano Nuclear（NNE）、Lightbridge（LTBR），2024–2025 年股价大幅波动，多数无收入 → 置信度：高 | time_sensitivity：**快变** ⚠
- `[fact-16]` 中国铀业（中核集团旗下）是 A 股唯一纯铀标的，2025 年在深交所主板上市；中广核矿业（1164.HK）是港股唯一的铀矿运营标的 → 置信度：低 | time_sensitivity：**快变** ⚠（上市状态与代码必须校准）

**政策**
- `[fact-17]` 中国《核电中长期发展规划》目标 2030 年在运装机约 1.1 亿千瓦、2035 年约 1.5 亿千瓦 → 置信度：中 | time_sensitivity：慢变
- `[fact-18]` 美国 DOE 2024 年把 HALEU 列为战略优先，向 Centrus 拨款约 9 亿美元扩产 → 置信度：中 | time_sensitivity：慢变
- `[fact-19]` 欧盟将核能纳入清洁能源分类（taxonomy），2024 年核能联盟宣言 → 置信度：中 | time_sensitivity：慢变

**统计**：静态 1 条 / 慢变 7 条 / 快变 11 条。**快变 + 高/中置信度共 10 条**，是第五节优先 query 的强制来源。

## 二、关键人物 / 公司 / 产品

- **Kazatomprom（KAP.L / KAP.IL）**：哈萨克国家铀公司，成本最低、规模最大，指引是全球供给的锚。
- **Cameo（CCJ，NYSE）**：西方最大铀生产商，同时经营转化和燃料服务，长协价格披露最权威。
- **Orano（法国国企）**：尼日尔资产受挫，转化产能全球第二。
- **Urenco / Converdyn**：西方浓缩与转化产能，几乎没有新增供给。
- **Centrus（LEU，NYSE）**：美国唯一 HALEU 生产商，DOE 合同驱动。
- **Paladin（PDN.AX）**：Langer Heinrich 复产，纳米比亚。
- **Boss Energy（BOE.AX）**：Honeymoon 复产。
- **NexGen（NXE）**：Rook I 项目，加拿大，尚未投产，是"未来供给"的代表。
- **Denison（DNN）**：Wheeler River，许可推进中。
- **Uranium Energy Corp（UEC）**：美国 ISR 组合，产量小但弹性大。
- **Energy Fuels（UUUU）**：美国铀+稀土+钒，多元化。
- **NuScale（SMR）/ Oklo（OKLO）/ Nano Nuclear（NNE）/ Lightbridge（LTBR）**：SMR 与先进堆概念。
- **Constellation（CEG）/ Vistra（VST）**：美国核电运营商，AI 电力需求受益方。
- **中广核矿业（1164.HK）**：谢米兹拜伊等哈萨克合资矿的权益方。
- **中国铀业**：中核集团天然铀平台，A 股上市。

## 三、产业链 / 竞争格局认知

1. **上游采矿**：哈萨克（约 40%）、加拿大、纳米比亚、澳大利亚、尼日尔、乌兹别克。成本曲线陡峭，Kazatomprom 位于曲线左端。ISR（美国）成本高但启动快，硬岩矿（加拿大、澳洲）资本开支大、周期长（7–10 年）。
2. **转化 → 浓缩 → 燃料制造**：这是我最没把握的环节，也是西方最紧的一环。俄乌冲突后，西方试图摆脱俄罗斯的转化和浓缩能力，但替代产能建设要 3–5 年。
3. **二次供给**：库存、俄军备铀（LEU downblending）、再浓缩尾料（re-enrichment tails）。二次供给的枯竭是这轮牛市论的核心，但我对具体时间表信心低。
4. **需求侧**：存量反应堆是刚性需求；增量来自中国新建、日本重启、美国延寿与重启、SMR 订单，但 SMR 在 2030 年前基本不产生实际铀需求。
5. **金融化**：Sprott 把现货市场变成了库存转移市场，价格上涨更多反映金融持仓而不是实物紧张。这是"铀价与铀股背离"的结构性原因之一。

## 四、训练知识盲点（自我承认）

- 2026 年的长协价、现货价、签约量（fact-11/10 已明显过时）
- 2026 年 Kazatomprom 的产量指引与合同覆盖
- 尼日尔 Somair 的最新状态（是否复产、是否被国有化）
- 美国 2027 年底豁免到期的具体执行与俄罗斯进口替代进度
- 中国铀业的上市状态、代码、市值，以及中广核矿业的包销结构
- 2026 年 SMR 公司（NuScale/Oklo）的订单、现金流与融资情况
- 2026 年 AI 数据中心与核电的最新交易（fact-08）
- 铀矿股的估值（P/NAV、P/CF）与空头仓位最新水平
- 2026 年新出现的供给事件（例如新矿审批、复产、停产）
- 公用事业库存覆盖的最新数字（口径差异大）

## 五、需要 web-search 校准的优先项

1. `uranium term price October 2026 UxC TradeTech`（fact-11 快变 + 中）
2. `uranium spot price October 2026`（fact-11 快变 + 中）
3. `Kazatomprom 2026 production guidance contract book`（fact-02 快变 + 中）
4. `uranium term contracting volume 2026 utilities`（fact-10 快变 + 低）
5. `Niger Somair Orano 2026 status`（fact-06 快变 + 中）
6. `Sprott Physical Uranium Trust holdings October 2026`（fact-12 快变 + 中）
7. `中国铀业 上市 代码 市值`（fact-16 快变 + 低）
8. `中广核矿业 1164 2026 半年报 包销`（fact-16 快变 + 低）
9. `NuScale Oklo order backlog financing October 2026`（fact-15 快变 + 高）
10. `uranium miners short interest 2026 liquidity selloff`（fact-13 快变 + 中）
11. `utility uranium inventory coverage years 2026`（fact-09 快变 + 低）
12. `AI data center nuclear power purchase agreement 2026`（fact-08 快变 + 中）

## 六、prescan 校准结果（2026-11-01 回写）

### 被推翻
- `[fact-11]` 训练时「长协价 80–85、现货 70–85 美元」→ **错误**。UxC/TradeTech 月末均值：长协 **8 月 96.50 美元/磅**（名义值超过 2007/2008 年 95 美元峰值），9 月行业均值现货 **89.63**、长协 **96.50**；10 月现货约 90。来源：cameco.com 价格表、Crux Investor 2026-09-10、Purecore 报告引 UxC。
- `[fact-02]` 训练时「2026 指引接近但不超合同义务」→ **需更精确**：Kazatomprom 2026 指引维持 **27,500–29,000 tU（100% 口径，7,150–7,540 万磅）**，归属口径 14,500–15,500 tU；2Q26 产量 1,860 万磅（同比 +8%），上半年累计 3,460 万磅（2025 同期 3,180 万）。来源：Kazatomprom 2Q26 Operations and Trading Update（2026-08-03），经 Yellow Cake 季度运营更新转引。
- `[fact-16]` 训练时「中国铀业代码不确定」→ **已确认：001280（深交所）**，股价 58.48 元（新浪个股页快照，日期未标注，需 03 重核）。中广核矿业为 01164.HK（用户不可交易）。

### 被验证
- `[fact-03]` 生产商名单成立，且纯标的小市值：UEC 38.2 亿、UUUU 20.4 亿、DNN 20.0 亿、SMR 23.1 亿、URG 3.4 亿、EU 1.4 亿、NNE 6.3 亿、LTBR 1.8 亿美元（market_data 2026-10-30）。
- `[fact-13]` 背离成立：NLR ret250 -38.4%、250 日位置分位 1.9；URA 从 1 月高点跌约 42.5%，同期长协价从 89 涨到 96.5。Sprott 定性为流动性冲击而非论点破裂（2026-10-30）。
- `[fact-10]` 签约量低是事实，且比训练记忆更清楚：**2025 全年约 1.16 亿磅**（低于替代率约 1.5 亿磅）；**2026 上半年约 3,300 万磅**（去年同期 2,700 万），UxC 称上半年已完成的长协业务"minimal"；Goldman 估 2026 至 7 月的长协量低于五年均值。
- `[fact-09]` 库存覆盖可用更硬的替代口径：**截至 2025 年底，美国核电公用事业 2026–2035 年最大预期需求中 52%（1.863 亿磅）尚未锁定**；全球到 2045 年未覆盖需求约 **31 亿磅（≈65%）**；近五年全球签约 5.89 亿磅 ≪ 消耗 8.15 亿磅，缺口 2.26 亿磅（≈每年 4,500 万磅）。来源：EIA 2025 Uranium Marketing Annual Report（2026-07-29，rev. 2026-08-13）、UxC 经 Cameco 转引（Oregon Group 2026-09-09）。

### 新增（训练时不知道）
- `[fact-20]` 2026-07 长协价 95.50 vs 现货 86.38，价差 **+9.12 美元**（2026-01 时是长协 89 < 现货 94.28，价差反转）。来源：Cameco 价格表经 TSCS/Crux 引用。
- `[fact-21]` 2026 年上半年 Kazatomprom 产量同比 +8%，且公司维持不动指引——**哈萨克没有增量托市的意愿**，供给弹性仍被合同义务锁死。
- `[fact-22]` Sprott 论点（2026-10-30）：铀股跌幅远大于金属（股票 -25% 至 -90%，金属仅 -8%），定性为流动性冲击、非基本面；Q4 签约季四周后开启。
- `[fact-23]` 铀已在 2025 年被美国列入关键矿产清单；美国政府宣布最多 800 亿美元新建反应堆融资支持。来源：Sprott 2026 展望访谈。
