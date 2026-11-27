---
slug: us-crm
variant: opus5.5
version: 0
written_at: 2026-09-23
convergence_status: open
based_on: thesis_v0 + baseline_knowledge §六（prescan 校准）
terminal: 买/卖/持有 + 期望收益(EV) + 目标价/介入纪律
---

# Decomposition v0 — Salesforce (CRM)

> B 轴 = 命门拆解（喂 case 决策环）+ primer 入门目标拆解（喂 primer）。v0 是薄拆解基线，04 按有界 delta 重拆到 v1。

## 1. 命门（终局拆解轴，≠ K# 复述）

| # | 命门（方向错了 thesis 就翻盘） | 机理 / 兑现路径 | 置信度 |
|---|---|---|---|
| 命门1 | **席位 × 单价 × agent 消费的净效应**：客户用 agent 替代人时，Salesforce 损失的席位收入，能否被 agent 计费（Flex Credits / Agentforce One 席位包溢价 / Data 360 消费）**同时同客户**补回来并反超？ | 收入 = 席位数 × 每席价格 + 消费量 × 单价。空头路径：客服/SDR 席位在 2027-28 续约周期集中压缩，而 agent 预算流向按结果收费的第三方（Sierra/Decagon）或模型厂商原生 agent。多头路径：席位数降、每席价格因 AI 版本升级上涨（Agentforce One 预订额环比翻倍），加上 agent 消费计费，同一客户钱包变大。**判别点在同客户的净留存（NRR）与"Agentforce Apps"分业务增速，而非 Agentforce ARR 总量。** | **低**（公司不披露 NRR/席位数；分业务口径 FY27 刚改，只有 3 个季度可比） |
| 命门2 | **增长质量——"有机再加速"是真实需求还是口径 + 并表 + 汇率的叠加？** | cRPO +14% 里含 Informatica（约 3-4pt）；Agentforce ARR 在 Q2 FY27 扩口径（并入 Slackbot / Headless 360）；Fin 与 Contentful 在 Q3 并表。若剥离后有机 cRPO 只有 ~10%、有机营收 ~8%，则"再加速"只是回到 FY26 水平，FY30 $63B+ 需要更多并购来凑。 | **中**（有 Informatica 贡献披露可反推，但有机 cRPO 需从电话会/10-Q 拆） |
| 命门3 | **每股价值路径的真实性——经常性 EPS / 每股 FCF 能否在 FY30 达到约 $20+ / $22+？** | 估值锚依赖：(a) 剔除战略投资损益（Q2 约 $2.6B）后的经常性 EPS；(b) $25B 举债 ASR 的利息成本对 FCF 的持续拖累（FY27 FCF 增速仅 4-5%）；(c) SBC 约占营收 9% 带来的持续稀释 vs 承诺的 ≥14% 股本减少；(d) non-GAAP 利润率从 34.3% 向 "Rule of 50" 的扩张空间。任何一项被高估都会让 14x "表观低估"变成 16-18x 的合理估值。 | **中** |

**K# ↔ 命门映射**：命门1 ← K2、K3；命门2 ← K1、K3；命门3 ← K4、K5。K 全覆盖，无"背景项"。

## 2. 每环 B 靶点（A 合同地板之上的命门特化补充）

| 环 | B 靶点（为支撑命门该环特别要挖什么） | 服务命门 |
|---|---|---|
| ① 看懂 | (a) FY27 新口径分业务收入（Agentforce Apps / Data 360 & Headless & Other / Slack / Informatica）3 个季度的绝对值与增速；(b) 席位型 vs 消费型收入占比、Agentforce 三种计价的收入贡献；(c) 资本配置史：Slack/Tableau/MuleSoft/Informatica/Fin 的收购价 vs 后续增长，2023 激进投资者事件 | 1, 3 |
| ② 定价反推 | (a) 经常性 EPS 拆分（剔除战略投资损益，并计入 ASR 债务利息）；(b) SBC 调整后 FCF 与 FCF yield；(c) 净负债与新发债条款；(d) 历史估值区间（2016-2026 前瞻 P/E、EV/FCF）与 peer（NOW/MSFT/ADBE/WDAY/HUBS/SAP）估值水位 | 3 |
| ③ WMBT | 把 FY30 $63B+ 拆成可证伪假设：有机 CAGR、每年并购贡献、定价提升、Agentforce/Data 360 ARR 路径；对照 NNAOV 与 cRPO 有机增速 | 2 |
| ④ 多空 + EV（**终局环 · 强制非空**） | (a) **一致预期**：FY27/FY28/FY29 营收、non-GAAP EPS、FCF 的一致预期与高低区间；(b) **卖方目标价分布**与其估值方法（Dreamforce 后 $280-315）；(c) **Investor Day 2026 财务框架**全文（FY30 $63B+、190% FCF 返还、≥14% 股本减少、ASR 预期均价 $182）；(d) 多头 / 空头代表性深度报告各 1-2 份（含"SaaS 末日"空头论证） | 1, 2, 3 |
| ⑤ 风险 / 镜鉴 | (a) 席位压缩的外部证据（CIO 调研、客服/SDR 招聘数据、Salesforce 自身裁员）；(b) AI-native 对手数据（Sierra/Decagon ARR、胜率、定价）；(c) **历史镜鉴**：Siebel 被 SaaS 颠覆的时序（本地→云迁移中，龙头订单滞后于实际流失 1-3 年）、Oracle/SAP 在云迁移中的估值压缩；(d) 并购失败镜鉴（Slack 收购后增速）| 1, 3 |
| ⑥ 行动 | 催化剂日历（ASR 最终结算 2026-10、Q3 FY27 财报 2026-12、Q4 FY27 + FY28 指引 2027-02）；历史回撤与波动率，以便定加仓 / 减持价位 | 3 |

**终局环 B 靶点非空** ✓（环④ EV 输入：一致预期 + 卖方目标价 + Investor Day 框架 + 多空深度报告）——已排进 Step 5.3 todo 的 P0。

## 3. primer 入门目标 v0（种子；理解性 / 教学性，非决策性）

门外人为投资读完本 topic 应能：

1. **说清 Salesforce 怎么赚钱**：按席位 × 版本 × 云订阅、多年期年付合同，以及 FY27 新业务口径（Agentforce Apps / Data 360 & Headless & Other）各装了什么 — `[收料]`（10-K / 10-Q 分业务披露）
2. **解释 RPO、cRPO、NNAOV、ARR、AWU 的区别**，以及每个指标可以被口径、并表、汇率、大单"美化"的地方 — `[训练知识展开]`
3. **解释 CRM 作为"客户数据权威系统"（system of record）的切换成本机理**：数据模型、定制代码、集成、权限、SI 生态 — `[训练知识展开]`
4. **解释 AI agent 在机制上如何同时威胁和扩展按席位计费**：席位压缩、每席单价升级、消费计费、按结果计费四种力量 — `[附带 K2]`（攻打 K2 的席位压缩证据料顺带覆盖）
5. **区分 Agentforce 的三种计价**（按对话 / Flex Credits 按动作 / Agentforce One 席位包）与 AI-native 的按结果计价，理解各自单位经济 — `[收料]`（定价页 + 定价分析材料）
6. **画出数据层产品地图**：Data 360、Informatica、MuleSoft、Headless 360、Claudeforce/AIforce 分别做什么、为何 agent 依赖数据层 — `[附带 K3]`（攻打 K3 的电话会 / 产品材料顺带覆盖）
7. **解释 GAAP 与 non-GAAP 的差异**（SBC、无形资产摊销、重组费、战略投资损益）以及如何自己算"经常性 EPS" — `[训练知识展开]`
8. **解释加速股份回购（ASR）机制**，以及举债回购如何同时抬高 EPS、压低 FCF 增速、提高杠杆 — `[训练知识展开]`
9. **说清竞争地图**：Microsoft Dynamics + Copilot、ServiceNow、HubSpot、Oracle/SAP、AI-native（Sierra / Decagon / Fin 被收购前）各自的定位与交锋点 — `[收料]`
10. **了解 Salesforce 的并购史与 2023 激进投资者事件**，理解市场为何对"再次大额并购"敏感 — `[收料]`
11. **列出判断席位压缩的可观测信号**：分业务口径增速、流失率、价格与席位拆分、客户客服 / 销售岗位招聘数据 — `[附带 K2]`
12. **理解软件业历史上"颠覆者被颠覆"的时序**（Siebel → Salesforce 的本地 → 云迁移：订单与收入滞后于客户流失）— `[收料]`（historical-mirror 料）

## 4. 机械自检

- [x] 每个 K# 都被某个命门覆盖：K1→命门2；K2→命门1；K3→命门1/2；K4→命门3；K5→命门3。
- [x] A 合同 company 8 项都排了收料：`biz-moat-unit-econ`（10-K/10-Q）、`mgmt-capital-alloc`（hard，并购与资本配置史 todo）、`financial-arc`（financial_data + 10-K）、`valuation-anchor`（market_data + 一致预期）、`consensus`（hard，一致预期 todo P0）、`valuation-percentile`（历史 + peer 估值 todo）、`bull-bear`（多空深度报告 todo）、`historical-mirror`（hard，Siebel / 云迁移镜鉴 todo）。
- [x] 命门置信度分布：高 0 / 中 2 / 低 1；低置信度命门1 → 环①(a)(b) + 环⑤(a)(b) B 靶点排 P0/P1 收料（分业务收入 + 席位压缩证据 + 定价材料）。
- [x] primer 入门目标 12 条逐条挂 tag，无合并桶：`[收料]` 1/5/9/10/12 → 已进 5.3 todo；`[训练知识展开]` 2/3/7/8 → **04 primer 必须各单列一节、主动展开到教学满深**；`[附带]` 4/6/11 → 写明搭 K2/K3。
- [x] 入门目标均为理解性 / 教学性（说清 / 解释 / 区分 / 列出信号），无"给 stance / 复述结论"的决策性条目。
- [x] 终局环（环④）B 靶点非空，已排 P0 收料（一致预期 + Investor Day + 卖方目标价 + 多空报告）。
