---
mat_id: mat-86fe55
filename: 2026-09-23_the-future-of-saas-how-ai-agents-are-killing-the-p.md
source_type: web-search
extracted: 2026-09-24
quality: medium
bias: bear
addresses: [K2, K3, K4]
rings: [biz-moat-unit-econ, bull-bear]
conflicts_with: [thesis_v0]
conflict_note: 本文称 Agentforce ARR $1.2B、+205%；thesis_v0 引 Q2 FY27 为 Agentforce ARR >$1.5B（Agentforce+Data 360 约 $3.9B、+210%）。本文数字为更早口径或更早季度，可能与合并口径的增速混用
---

## 核心数据点与事实
- [BriefScript][2026-02-03][SaaS 抛售] 单日约 **$285B** SaaS 市值蒸发（"SaaSpocalypse"），市场在重估按席位计费的终值。
- [BriefScript][2026-02-03][CRM 当日表现] **Salesforce 当日只跌约 4%**；中小横向 SaaS 距 52 周高点跌 70-80%。文章归因于 Salesforce/微软/ServiceNow 在 2 月前就开始转定价模式。
- [BriefScript][2026-02 至 04][同业跌幅] HubSpot、Atlassian、Figma 距 52 周高点跌 70-80%；Workday、Adobe 年初至今跌 26-38%；iShares 软件 ETF 同期跌 20-30%。
- [BriefScript][2026-04-09][第二轮抛售] Cloudflare -12%、Snowflake -9%、ServiceNow -7%（单日）。
- [BriefScript][2026][Agentforce 价格点] $2/次对话，或 Flex Credits 下 $0.10/标准动作。
- [BriefScript][2026][微软 Copilot Studio 价格] $0.01/credit，或 $200/25,000 credits；M365 Copilot 按席位 $18-42.50/用户/月——**微软对没转型的客户继续收席位费，对已转型的收消费费**。
- [BriefScript][2026][ServiceNow Now Assist] Pro Plus 在原档位上加价 50-60%，另加按动作的 token 消耗。
- [BriefScript][2026][Intercom Fin] 按结果计费，**$0.99/次 AI 解决的对话**；较此前席位模式采用率提升 40%。
- [BriefScript 引][Salesforce AELA] Agentic Enterprise License Agreement：固定费用、2-3 年期，无限使用 Agentforce、Data Cloud 360、MuleSoft——把席位关系改成容量关系。
- [BriefScript][Salesforce Agentforce ARR] $1.2B，+205%（引自该站自己的 "Salesforce news 2026" 报告；与 thesis 口径冲突，见 frontmatter）。
- [BriefScript 引 Gartner][2030 预测] 到 2030 年，**40% 的企业 SaaS 支出**将转向用量/agent/结果计费。
- [BriefScript 引 Deloitte TMT 2026][席位收入占比] 按席位的收入占比从 21% 降到 15%（口径不清，见质量备注）。
- [BriefScript 引 Tropic Research][续约"AI 税"] 厂商通过 AI 功能捆绑或强制迁移到含 AI 的 SKU，续约涨价 **20-37%**。
- [BriefScript 引 SaaStr][历史涨价] SaaS 均价多年来每年涨 8-12%，主要靠按席位涨价。
- [BriefScript][毛利率] SaaS 毛利率将从约 85% 压缩到约 **65%**（推理成本进入 COGS）；VC 正在从 ARR 倍数转向毛利倍数估值。
- [BriefScript 引 Bain][2026 初] 18 个月内没完成定价转型的厂商将面临永久性收入侵蚀。
- [BriefScript][买方谈判条款] 建议续约时锁定年涨幅上限 3-5%、SKU 价格锁、12-18 个月中期复核条款（可以转为消费计费）。
- [BriefScript][并购预测] 18 个月内至少 3 家大型 SaaS 公司将以较 2025 年高点折价 ≥50% 的价格被收购。

## 叙事主线
因为 agent 执行工作不产生登录席位，而且 Gartner 预计 2030 年 40% 的 SaaS 支出转向消费/结果计费 → 席位收入池会缩小，推理成本又会把毛利从 85% 压到约 65% → 对 CRM 而言，就算 agent 收入补上了席位缺口，毛利率和估值倍数（从 ARR 倍数转向毛利倍数）也会下台阶，这是 thesis 里没有显式建模的第二条风险。

## 反常识/分歧点
- 市场焦点是席位压缩；本文认为**毛利压缩才是更深的故事**（85%→65%）。对 CRM 而言，Agentforce 收入占比越高，毛利结构性下移的风险越大，会影响 K4 的利润率假设。
- 常识认为大厂是受害者；本文指出 2-3 月 Salesforce 单日仅跌 4%，大厂有分发和数据，能成为 agent 编排层——相对受益。
- AELA（固定费用、无限使用）对 Salesforce 是双刃剑：短期锁住收入和留存，但无限使用 + 推理成本 = 毛利敞口。
- 续约"AI 税"20-37% 说明，席位数下降的同时单价在涨：短期净效应未必为负，这正是 cRPO +14% 与席位压缩并存的一个可能解释。

## 未回答问题
- AELA 在 Salesforce 大客户中的渗透率、合同价与原席位合同价相比是涨还是跌？
- Agentforce 的推理成本实际占收入多少？Salesforce 披露的订阅毛利是否已开始下移？

## 质量备注
- 发布于 2026-06-26，内容农场风格，大量二手转引（MindStudio、Taskade、Medium 等），可信度中等偏低。
- 明显错误：把 Jason Lemkin 称为 "Salesforce's own"（他是 SaaStr 创始人），说明编辑质量一般。
- "席位收入占比 21%→15%"口径不明（按常识，席位收入占 SaaS 收入远高于 21%），不宜作为量化锚。
- 与 thesis_v0：Agentforce ARR $1.2B/+205% 低于 thesis 引用的 Q2 FY27 >$1.5B，应视为更早时点的数字，以 thesis/公司披露为准。毛利压缩 85%→65% 是 thesis_v0 没覆盖的风险，建议在环④ 空方或 K4 利润率里补充。
