---
slug: us-crm
variant: opus5.5
written_at: 2026-09-23T00:00:00+08:00
training_cutoff_estimate: 2025-12
---

# 训练知识 Baseline — Salesforce (CRM, NYSE)

> 本文记录 LLM 在**训练截止时**对该 topic 的认知现状。训练截止估计 2025 年末，距今（2026-09-23）约 9 个月——
> FY26 全年、FY27 Q1/Q2 财报、2026 年软件股"AI 颠覆 SaaS"抛售行情、当前股价/估值全部是盲区。
> 后续 web-search / 用户资料的事实校准必须 cite 本文记忆条目。

## 〇、基本信息

- **主代码**：`US_CRM`（NYSE: CRM），单市场上市，美元计价
- **财年**：截至每年 1 月 31 日（FY26 = 2025-02-01 ~ 2026-01-31；FY27 = 2026-02 ~ 2027-01）。季报一般在 2 月末/5 月末/8 月末-9 月初/12 月初
- **市场属性**：美股，可卖空，期权流动性充足；道琼斯成分股

## 一、关键事实记忆（24 条）

### 财务（历史已报告，静态）
- `[fact-01]` FY25（截至 2025-01）总营收约 $37.9B，同比 +9%；订阅与支持收入约 $35.7B → 置信度：高 | time_sensitivity：静态
- `[fact-02]` FY25 non-GAAP 营业利润率约 33.0%，GAAP 营业利润率约 19% → 置信度：高 | 静态
- `[fact-03]` FY25 经营现金流约 $13.1B，自由现金流约 $12.4B → 置信度：高 | 静态
- `[fact-04]` 2021 年以 $27.7B 收购 Slack；2019 年 $15.7B 收购 Tableau；2018 年 $6.5B 收购 MuleSoft → 置信度：高 | 静态
- `[fact-05]` 2023 年初多家激进投资者（Elliott、Starboard、ValueAct、Jana、Third Point）介入，公司解散董事会并购委员会、转向利润率与股东回报；2024-02 首次派息（$0.40/季） → 置信度：高 | 静态

### 当前经营与指引（快变）
- `[fact-06]` FY26 营收指引约 $41.0-41.3B（含 Informatica 并表前约 +8-9%），有机增速高个位数（约 8-9%），固定汇率下接近 8% → 置信度：中 | 快变 ⚠️
- `[fact-07]` cRPO（当期剩余履约义务）约 $29-30B，同比增速约 10-11%（受大单与汇率扰动） → 置信度：中 | 快变 ⚠️
- `[fact-08]` Agentforce 于 2024-10 Dreamforce 发布，初始 $2/次对话定价；2025-05 推出 Flex Credits（约 $0.10/action）；FY26 Q3 左右 Agentforce ARR 约 $0.5B 级，"Data Cloud + AI" ARR 约 $1.2-1.4B → 置信度：中 | 快变 ⚠️
- `[fact-09]` 2025-05 宣布以约 $8B（$25/股现金）收购 Informatica，2025 年 11 月前后完成交割 → 置信度：中 | 慢变
- `[fact-10]` 2025 年 10 月投资者日给出 FY30 营收 $60B+ 目标（含 Informatica），暗含约 10% CAGR，并强调 "Rule of 50" → 置信度：中 | 快变 ⚠️
- `[fact-11]` 回购授权累计约 $50B（2025 年 9 月前后增加 $20B）；每年回购+股息总额接近或超过 FCF 的 100% → 置信度：中 | 快变 ⚠️
- `[fact-12]` 股价：2024-12 高点约 $360；2025 年受"AI agent 取代席位"叙事拖累全年下跌，2025 年末约 $230-260 区间 → 置信度：中（2025 年末值 低）| 快变 ⚠️
- `[fact-13]` 2025 年末估值约 20x 前瞻 non-GAAP P/E、约 5-6x EV/Sales、约 7-8% FCF yield（量级） → 置信度：低 | 快变 ⚠️
- `[fact-14]` Benioff 2025-09 称 AI agent 使客服团队从约 9,000 人减至约 5,000 人；公司总员工约 7.6 万 → 置信度：中 | 快变 ⚠️
- `[fact-15]` 2025 年 8 月起 Enterprise/Unlimited 版本平均提价约 6% → 置信度：中 | 慢变

### 管理层（快变）
- `[fact-16]` Marc Benioff 董事长兼 CEO；原 CFO Amy Weaver 2025 年卸任，由 Robin Washington 出任 President & Chief Operating and Financial Officer → 置信度：中 | 快变 ⚠️

### 格局 / 结构（慢变）
- `[fact-17]` 按 IDC 口径，Salesforce 全球 CRM 份额约 21-22%，连续十余年第一，领先 Microsoft、Oracle、SAP、Adobe → 置信度：中 | 慢变
- `[fact-18]` 按云拆分营收（FY25 量级）：Service ~$9B、Sales ~$8B、Platform & Other（含 Slack）~$7B、Marketing & Commerce ~$5B、Integration & Analytics（MuleSoft+Tableau）~$5.5B → 置信度：中 | 慢变
- `[fact-19]` 收入主体是按席位（per user per month）订阅，多年期合同、年付；客户流失率约 8%（多年稳定），NRR 约 100%+ 量级（公司不常规披露） → 置信度：中 | 慢变
- `[fact-20]` 股权激励约占营收 7-8%（约 $3B/年）；稀释后股本约 9.6 亿股 → 置信度：中 | 慢变
- `[fact-21]` AI-native 挑战者：Sierra（Bret Taylor，前 Salesforce 联席 CEO，2025 估值约 $10B）、Decagon、Clay、Attio、Glean；大厂：Microsoft Dynamics 365 + Copilot、ServiceNow 进 CRM、HubSpot 占中小企业 → 置信度：中 | 慢变
- `[fact-22]` 2025 年 Salesforce 限制第三方（如 Glean）通过 Slack API 批量读取数据，被视为"数据护城河"防御动作 → 置信度：低 | 慢变
- `[fact-23]` 公司 FY24-FY25 营收增速从 ~11% 降到 ~9%，增长降档主因宏观 IT 预算 + 席位扩张饱和 → 置信度：高 | 静态
- `[fact-24]` 2026 年初（我记忆模糊）出现大范围软件股抛售，市场担心 AI agent/编程工具让企业自建或以 agent 替代 SaaS 席位 → 置信度：uncertain | 快变 ⚠️

**统计**：静态 7 条（01/02/03/04/05/23 + 部分）｜ 慢变 7 条（09/15/17/18/19/20/21/22）｜ 快变 10 条（06/07/08/10/11/12/13/14/16/24），其中"快变 + 高/中" 8 条（06/07/08/10/11/12/14/16），全部在第五节有对应 query。

## 二、关键人物 / 公司 / 产品

- **Marc Benioff**：创始人、董事长兼 CEO，大股东；2025 年全力押注 Agentforce，公开称"数字劳动力"
- **Robin Washington**：President & COFO（2025 年起），此前为董事
- **Bret Taylor**：前联席 CEO（2023 年离开），现 Sierra 创始人 + OpenAI 董事会主席——直接对手
- **Agentforce**：Salesforce 的 AI agent 平台（客服、销售 SDR、营销 agent），依托 Data Cloud + Atlas 推理引擎；定价从按对话→Flex Credits→"Agentforce 1 Editions"（人均席位包）
- **Data Cloud（Data 360）**：统一客户数据层，是 Agentforce 的数据底座
- **Informatica**：数据集成/治理/MDM，收购目的是补齐 agent 所需的数据治理
- **Slack**：协作入口，被定位为"agentic OS"界面
- **Microsoft Dynamics 365 / Copilot**：最大平台型竞争者；**ServiceNow**：从 ITSM 切入 CRM/客服
- **Elliott / Starboard / ValueAct**：2023 年激进投资者，推动利润率从 ~22% 升到 ~33%

## 三、产业链 / 竞争格局认知

1. **位置**：Salesforce 是企业前台系统（system of record for customer）的绝对龙头——销售、客服、营销、电商、以及 MuleSoft/Informatica 数据集成与 Tableau 分析。收入 ~94% 为订阅，粘性高（替换成本极大，实施周期以年计，SI 生态 Accenture/Deloitte 等）。

2. **增长降档**：从 20%+ 的高增长公司变成 ~8-9% 的成熟现金牛；2023 年激进投资者之后转型为"利润率 + 回购 + 股息"故事，non-GAAP 利润率 33%+。

3. **AI 双面性（本 topic 核心张力）**：
   - 空头叙事：收入按人头席位收费，若 AI agent 替代销售/客服人员，席位数会压缩；AI-native 创业公司（Sierra、Decagon）以"按结果收费"直接吃客服预算；企业可用 LLM + 数据湖自建前台。
   - 多头叙事：agent 需要干净的客户数据、权限、工作流与审计——这些正是 Salesforce 20 年沉淀的"system of record"；Agentforce 把收费从席位扩到"数字劳动力"，TAM 从 IT 预算扩到人力预算。

4. **竞争**：大企业端主要对手 Microsoft（捆绑 M365/Copilot）；ServiceNow 在客服领域正面进攻；中小企业 HubSpot；AI-native 在客服 agent 上攻击性最强。

5. **资本配置**：FCF 约 $12-14B/年，大部分用于回购 + 股息；Informatica 是 2023 年后首次大额并购，曾引发"重回并购老路"的担忧。

## 四、训练知识盲点（自我承认）

- **FY26 全年实际业绩**（2026-02 末发布）与 FY27 全年指引——完全不知道
- **FY27 Q1（2026-05）、Q2（2026-08/09）财报**：营收增速、cRPO、利润率、Agentforce ARR、是否上调/下调指引
- **2026 年股价路径与当前估值**：是否经历"SaaSpocalypse"式暴跌、当前 P/E、EV/FCF、FCF yield
- **Agentforce 商业化真实进度**：付费客户数、ARR、是否贡献可见增速；定价模式最新演变（是否转向按消费/按结果）
- **席位压缩证据**：客户是否在续约时减少席位（尤其客服、SDR 岗位）
- **Informatica 整合**：并表后的营收贡献、有机增速口径
- **FY30 目标是否仍维持**；是否有新的中期指引
- **一致预期**：FY27/FY28 EPS、FCF 一致预期，卖方目标价区间与评级分布
- **管理层/治理**：2026 年高管变动、Benioff 继任、激进投资者是否重返
- **AI-native 对手 2026 年进展**：Sierra、Decagon 的 ARR/估值、Microsoft/ServiceNow 的 agent 定价战
- **回购执行**：FY26 实际回购金额、ASR、股本下降幅度

## 五、需要 web-search 校准的优先项

1. `Salesforce Q2 fiscal 2027 results revenue cRPO guidance September 2026`（fact-06/07 快变 → 最新季度）
2. `Salesforce fiscal 2026 fourth quarter results full year revenue free cash flow fiscal 2027 guidance`（fact-06/03 延续 + 盲点 FY26 全年）
3. `Salesforce Agentforce ARR paid deals Data Cloud 2026 quarter`（fact-08 快变）
4. `Salesforce stock 2026 decline AI disruption software selloff valuation`（fact-12/13/24 快变）
5. `Salesforce FY30 $60 billion revenue target reaffirm 2026`（fact-10 快变）
6. `Salesforce share buyback 2026 accelerated share repurchase dividend increase`（fact-11 快变）
7. `Salesforce Informatica acquisition closed revenue contribution organic growth 2026`（fact-09 + 盲点 Informatica 整合）
8. `Salesforce seat compression AI agents per-user pricing change 2026`（fact-19/15 + 盲点 席位压缩）
9. `Salesforce executive changes 2026 CFO Benioff succession`（fact-16 快变）
10. `Salesforce analyst price target consensus EPS fiscal 2027 fiscal 2028`（fact-13 + 盲点 一致预期）
11. `Salesforce layoffs headcount 2026 AI customer support agents`（fact-14 快变）
12. `Sierra AI Decagon customer service agents ARR valuation 2026 Salesforce competition`（fact-21 + 盲点 AI-native 对手）

**质检自检**：第一节快变+高/中 fact 共 8 条（06/07/08/10/11/12/14/16），第五节 12 条 query 全覆盖（fact-06→q1/q2，07→q1，08→q3，10→q5，11→q6，12→q4，14→q11，16→q9）。✓

## 六、prescan 校准结果（2026-09-23 回写）

> 来源：4.5a baseline 优先 query 12 条 → 入库 28 份；4.5b 覆盖槽 5 条 → 入库 17 份（去重后 manifest 共 42 份 web-search）。
> 另：市场数据 `market_data.get_quote`（yfinance，2026-09-23 美股开盘前取数）：$236.16（前收 $231.21），市值约 $194B，52 周区间 $146.32–$269.11，PE(TTM, GAAP) 21.9x。⚠️ 当日取数可能为盘前/盘中价，环② 锚价须改用正式收盘价。

### 被推翻（高优先级——thesis_v0 不要再引用原 fact）
- `[fact-06]` FY26 指引 ~$41.0-41.3B、+8-9% → `[mat-beb137]` FY26 实际营收 **$41.5B，+10%**；总 RPO $72B +14%；`[mat-1344ea]` FY27 指引上调至 **$46.1-46.4B（+11-12%，CC ~11%）**，其中 Informatica 贡献略高于 3pt → 有机约 8%；管理层口径"H2 FY27 有机营收再加速"
- `[fact-07]` cRPO ~$29-30B、+10-11% → `[mat-1344ea]` Q2 FY27（截至 2026-07-31）**cRPO $33.5B，+14% Y/Y 及 CC**（含 Informatica），总 RPO $66.3B +11%；Q3 指引 cRPO ~+14%；NNAOV 增速"四年最强"
- `[fact-08]` Agentforce ARR ~$0.5B → `[mat-1344ea]` Q2 FY27 **Agentforce ARR >$1.5B（+240%）**，但**口径已扩大**（自 Q2 起并入 AI 产品、Slackbot、Headless 360）；Agentforce + Data 360 ARR 近 **$3.9B（+210%）**；`[mat-2ccf72]` Q3 FY26 时组合 ARR 约 $1.4B、付费 Agentforce 交易 >9,500
- `[fact-10]` FY30 目标 $60B+ → `[mat-0983f9]`/`[mat-035a80]`/`[mat-b002c4]` 2026-09-16 Dreamforce 投资者日上调为 **FY30 $63B+**（含 Informatica，高于 Bloomberg 一致预期 $61.4B / LSEG $59.2B），"Rule of 50" 框架延续
- `[fact-11]` 回购授权 ~$50B（2025-09 追加） → `[mat-bb34f1]`/`[mat-d139f8]` 董事会 **2026-02 批准 $50B 回购**，2026-03-11 签 **$25B 加速回购（史上最大 ASR），举债融资**，首批交付 1.03 亿股；因利息支出 **FY27 FCF 增速指引腰斩至 ~4-5%**；`[mat-0983f9]` FY27 预计返还 **190% FCF**，股本预计减少 **≥14%**，ASR 预期均价约 $182，2026-10 最终结算
- `[fact-12]` 2025 年末股价 $230-260 → `[mat-849ebc]` 2025 年曾上 $300（注：yfinance 52 周高 $269.11），**2026-06 探底 $146.32（多年新低）**，截至 8-18 年内跌 >25%；`[mat-b002c4]` Q2 财报后单日涨约 23%（2020 年来最佳）；当前约 $231-236
- `[fact-13]` 前瞻 P/E ~20x → `[mat-849ebc]` 低点时前瞻 P/E 约 14x；按当前 ~$236 / FY27 non-GAAP EPS 指引 $16.69 ≈ **14.1x**（⚠️ 见下"新增 fact-N3"：该 EPS 含投资收益）
- `[fact-18]` 按云拆分（Sales/Service/Platform/M&C/I&A） → `[mat-3ab709]` **FY27 起新披露口径**："Agentforce Apps"（核心应用云）Q1 FY27 CC 增速仅 **7%**（上季 6%）vs "Data 360, Headless Platform & Other" **23%**（上季 21%）→ 核心席位型应用仍是个位数增长，加速主要来自数据层 + 并表
- `[fact-20]` 稀释股本 ~9.6 亿股 → `[mat-1344ea]` FY27 指引稀释股本 **~8.38 亿（Q3 为 8.27 亿）**，已扣除 ASR 首批 1.03 亿股
- `[fact-21]` Sierra 估值 ~$10B → `[mat-a878cf]` Sierra 2026-05 E 轮后估值 **$15.8B**，ARR 约 $200M（按解决结果约 $1.5/次收费）；Decagon 2026-01 估值 $4.5B

### 被验证（可继续引用，置信度提升）
- `[fact-09]` Informatica 2025-11 完成交割 → `[mat-7f62a5]`/`[mat-035a80]` 一致；Q2 FY27 贡献营收 $456M（订阅 $440M）→ 高+
- `[fact-14]` 客服人力 9,000→5,000 → `[mat-a4f6aa]` Benioff 确认 AI 削减约 4,000 客服岗；`[mat-5709d1]` 2026 年仍有针对 Agentforce/MuleSoft/Marketing Cloud 的小规模裁员 → 高
- `[fact-16]` Robin Washington 任 President & COFO → `[mat-0930de]` 一致；**另有更新**：2026-08 Miguel Milano 升任 COO，Srini Tallapragada（总裁兼首席工程官）离任，前微软高管 Rohan Kumar 任首席平台与工程官，Alexa Vignone 任首席营收官 → 高
- `[fact-24]` 2026 年软件股大抛售 → `[mat-bd5ee6]` 2026-02 美国软件股一周蒸发 $1T（"SaaSpocalypse"）；`[mat-a45161]` ServiceNow 财报暴跌引发二次传染，CRM 一度跌至 ~$171、距 2025 高点回撤近 50% → 高
- `[fact-23]` 增速降档至 ~9% → FY25 +8.7%（`[mat-362c65]` 历史表），之后回升至 FY26 +9.6% → 高

### 新增事实（训练知识完全没有）
- `[fact-N1]` 2026-06 宣布收购 **Contentful**（headless CMS）与 **Fin（原 Intercom，约 $3.6B）**，两者预计 Q3 FY27 交割，已计入 FY27 营收指引（+$200M）→ `[mat-e9da5f]`/`[mat-17daef]`/`[mat-74dbfc]`。含义：Informatica 之后连续并购，"并购纪律"重新成为争议点；Fin 是直接的 AI 客服 agent 对手（与 Sierra/Decagon 同赛道）
- `[fact-N2]` 2026-08-26 与 Anthropic 发布 **Claudeforce**（Salesforce 数据/工作流以插件形式进入 Claude）；Salesforce Ventures 持有 Anthropic 股权 → `[mat-d6324f]`/`[mat-4edd56]`/`[mat-b002c4]`。含义：从"防御型数据护城河"转向"把 Salesforce 作为 agent 的 enterprise harness（AIforce）"
- `[fact-N3]` Q2 FY27 利润中含 **约 $2.6B 战略投资收益**（Anthropic 相关），non-GAAP EPS $5.90（+103%）显著被抬高；FY27 non-GAAP EPS 指引 $16.67-16.71 **未剔除投资损益** → `[mat-b002c4]`/`[mat-1344ea]`。⚠️ 估值时必须拆出经常性 EPS（初步估算经常性 FY27 EPS ≈ $14 量级，待 03 核实）
- `[fact-N4]` 定价模式：Agentforce 至少 3 种并行计价（按对话、Flex Credits 按动作、Agentforce One / for Apps 席位包），Q2 FY27 高级席位包预订额环比翻倍；微软则把 Copilot 塞进涨价后的席位包（2026-07 生效）→ `[mat-8dc946]`/`[mat-1344ea]`
- `[fact-N5]` FY27 GAAP 营业利润率指引 20.1%，non-GAAP 34.3%（SBC 约 9.0% 营收、摊销 4.4%）→ `[mat-1344ea]`

### 仍未校准（thesis_v0 引用时标 uncertain）
- `[fact-15]` 2025-08 约 6% 提价 —— 本轮未搜到
- `[fact-17]` IDC CRM 份额 ~21-22% —— 未校准
- `[fact-19]` 客户流失率 ~8% / NRR —— 未校准（`[mat-a45161]` 仅称"流失率下降"）
- `[fact-22]` Slack API 限制第三方 —— 未校准
- FY26 全年 FCF 绝对值、FY27 FCF 金额、ASR 融资的新增债务规模与利率 —— 未校准（留 6.5a 10-K/10-Q 收料）

### 01-prescan 增补（2026-09-24，Role α 背景校准，不进 03 抽取——关键数字在此落账）
- `[mat-7febff]` Finsee Q2 FY27 点评：约 $2.6B 战略投资收益给 Q2 non-GAAP EPS 贡献 **$2.53**，剔除后经营性 EPS 约 **$3.37**（头条 $5.90）；「Agentforce Apps」（原 Sales/Service/Commerce）Q2 按 CC **+8%**（Q1 7%、Q4 FY26 6%）——核心云小幅改善但仍低于公司平均 11%。→ 修正 thesis_v0 对 K2 的基数（7%→8%），命门3 经常性 EPS 须以此为锚
- `[mat-869783]` SaaStr：Q1 FY27 组合「Agentforce + Data 360 ARR」$3.4B 中约 **$1.1B 是 Informatica Cloud ARR**，剔除后约 $2.3B（仍 >100%）；Agentforce 单项 $1.2B（+205%）为干净有机口径。→ K3 口径迁移的第一块量化证据
- `[mat-e404ed]` MarketScreener 一致预期（Jan 财年）：营收 FY27 **$46.27B**（+11.4%）/ FY28 **$50.83B**（+9.9%）/ FY29 **$55.66B**（+9.5%）；EBIT 利润率 34.3% / 35.0% / 35.8%。→ 一致预期 FY29 $55.7B 与管理层 FY30 $63B+ 之间隐含 FY30 需 +13%，市场并未完全买账
- `[mat-7e8adf]` 投资者日后卖方：某买入评级目标价 $325，基于 19.1x 日历 2026 年 EV/FCF
- `[mat-0b18ea]` $25B ASR 由 $25.0B 多档高级票据（净额约 $24.885B）融资，另签 $6B 五年期定期贷款再融资；ASR 首批约 80% 股份 2026-03-16 交付，Q4 2026 最终结算
- `[mat-625bae]` Dreamforce 期间（2026-09-16）Salesforce 发生全球性服务中断——可靠性事件，环⑤ 风险项
