---
mat_id: mat-f9f92e
filename: 2026-09-23_salesforce-agentforce-pricing-2026-costs-flex-cred.md
source_type: web-search
extracted: 2026-09-24
quality: medium
bias: neutral
addresses: [K2, K3]
rings: [biz-moat-unit-econ]
---

## 核心数据点与事实
- [Mirketa][2026-08-25][Flex Credits 牌价] **$500 / 100,000 credits**（即 $0.005/credit）。
- [Mirketa][2026-08-25][标准动作] 1 次标准 Agentforce 动作 = **20 credits ≈ $0.10**（生产环境）；sandbox 为 16 credits。
- [Mirketa][2026 Flex Credit rate card][语音] 标准/自定义 Voice Action：生产环境 30 credits（≈$0.15），sandbox 24 credits。
- [Mirketa][2026-08-25][Conversations 模式] **$2/次对话**。
- [Mirketa][2026-08-25][互斥] Flex Credits 与 Conversations **不能在同一个 Salesforce org 中同时使用**。
- [Mirketa][2026-08-25][Agentforce User License] $5/用户/月，必须同时有 Flex Credits。
- [Mirketa][2026-08-25][Agentforce 1 Sales / Service 版] **从 $550/用户/月起**（按年付）；100 用户 = $55,000/月 = **$660,000/年**。
- [Mirketa][成本示例 A] 月 20,000 个客户请求 × 每请求 2 个动作 = 40,000 动作 × $0.10 = **$4,000/月（$48,000/年）**。
- [Mirketa][成本示例 B] 同样 20,000 个请求、每请求 5 个动作 → 100,000 动作 → **$10,000/月**；客户数和对话数没变，账单因 agent 设计变了 2.5 倍。
- [Mirketa][隐性成本] 数据整合、flows、Apex、集成、Knowledge、安全配置、监控、测试（自动化测试套件反复调用 agent 也会消耗 credits）、实施顾问——都不在 Agentforce 许可费里。

## 叙事主线
因为 Agentforce 的主力计价是按动作收费（$0.10/动作），一次对话通常要 2-5 个动作 → 单次对话在 Flex 模式下大约 $0.20-0.50，远低于 Conversations 模式的 $2 → 对 CRM 而言，agent 收入高度依赖用量规模和动作密度；按对话算，Flex 下的有效单价已经低于 Intercom 的 $0.99/次解决，价格竞争力不弱，但每单位被替代人力的变现取决于 Salesforce 能拿下多少对话量。

## 反常识/分歧点
- 市场把"$2/对话"当作 Agentforce 的标价锚。本文数据推导（非资料原文）：Flex 模式下 2-5 个动作的对话只需约 $0.20-0.50，**比 $2 便宜 75-90%**；客户迁移到 Flex 会压低 Agentforce 的有效单价——agent 收入增长需要用量增长远快于单价下降。
- 单位经济推导（含假设，非资料事实）：若一名人工坐席月处理约 1,000 次对话（假设），被 agent 替代后 Salesforce 每月可收 $2,000（Conversations）或约 $300（Flex，3 动作/对话）；训练知识中 Service Cloud Enterprise 席位约 $175/用户/月（2025-08 涨价后）→ **只要对话量留在 Salesforce 平台上，每替代一个人工席位的 agent 收入 ≥ 原席位收入**。这是 K2 多方的机制性论据，关键变量是份额（对手是 Sierra/Decagon/Fin），不是单价。

## 未回答问题
- 实际大客户合同里 Flex 与 Conversations 的选择比例？PreCommit 折扣有多深？
- Agentforce 每动作的推理成本（毛利）是多少？

## 质量备注
- 作者是 Salesforce 实施伙伴（Mirketa）的 QA 负责人，写于 2026-08-25，对应当前官方价目；价格点可信度较高，但属于渠道商视角（有推销咨询服务的倾向）。
- 与 mat-3af1ec（ekfrazo，2026-04 核实）的价目一致：$500/100K credits、$2/对话、$5 User License、$550 Agentforce 1。
- 与 thesis_v0 不矛盾；补充了 K3 所需的定价口径——若 Salesforce 下调 credit 单价或把 credits 大量打包进版本（Agentforce 1 含 1M credits），ARR 增长的质量需要单独审视。
