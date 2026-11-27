---
mat_id: mat-3af1ec
filename: 2026-09-23_salesforce-agentforce-pricing-2026-tiers-flex-cred.md
source_type: web-search
extracted: 2026-09-24
quality: medium
bias: neutral
addresses: [K2, K3]
rings: [biz-moat-unit-econ]
---

## 核心数据点与事实
- [Ekfrazo 引 salesforce.com/agentforce/pricing][2026-04 核实][Flex Credits] **$500/100,000 credits**，覆盖客户侧、员工侧、语音三类场景；有三种购买方式：预购（Pre-purchase）、按量付费（PAYG，月底后付）、PreCommit（按量议价，期末用量不足要 true-up 补差）。
- [同上][Conversations] **$2/次对话**，只适用于客户侧 agent，只能预购；一次完整交互不论多少轮都按一次算。
- [同上][互斥] Flex Credits 与 Conversations 不能在同一 org 共存；中途切换要替换全部 SKU。
- [同上][不结转] 未用完的 Flex Credits **不结转到下一期**，也不能转到其他 Salesforce 产品；预购超额部分按合同价月底后付，没有罚金。
- [同上][Salesforce Foundations 免费档] Enterprise Edition 客户永久免费获得 Agent Builder、Prompt Builder、**200,000 Flex Credits**（约值 $1,000）和 250,000 Data 360 credits。
- [同上][按用户档位] **Agentforce add-on（Sales / Service / Field Service）$125/用户/月**（员工侧 agent 不计量使用）；Industries add-on $150/用户/月；**Agentforce 1 版从 $550/用户/月起**（含 add-on，每 org 每年含 1M Flex Credits 和 2.5M Data 360 credits）；Agentforce User License $5/用户/月（需要 Flex Credits）。
- [同上][Salesforce 官方算例 1：案例管理] 100 用户 × 3 个案例/天 × 20 天，3 个动作 = 60 credits/案例 → 360,000 credits = **$1,800/月**（摊到每用户约 $18/月）。
- [同上][官方算例 2：现场服务排班] 10 名外勤 × 3 次预约/天 × 20 天，6 个动作 = 120 credits/预约 → 72,000 credits = **$360/月**（每人约 $36/月）。
- [同上][官方算例 3：员工入职] 20 名新员工/月 × 5 个问题，20 credits/问题 → 2,000 credits = **$10/月**。
- [同上][官方算例 4：语音预订] 300 通电话/月，4 个动作 = 120 credits/通 → 36,000 credits = **$180/月**（约 $0.60/通）。
- [同上][Voice 计量] Voice Actions 与 Voice Minutes 两种计量互斥，同时启用时以 Minutes 为准。
- [同上][隐性成本] Professional Edition 及以下须先升级基础许可；多团队推广的实施咨询费**可能与第一年许可费相当甚至更高**；Data Cloud 超出免费额度另收费。

## 叙事主线
因为 Salesforce 自己给的算例里，员工侧 agent 的计量消费只有每用户每月约 $18-36，而按用户的 add-on 是 $125/用户/月 → Salesforce 在员工侧主推按用户的 add-on 和 $550 的 Agentforce 1 版（本质上是**席位涨价**），在客户侧才真正按消费计费 → 对 CRM 而言，短期 Agentforce 收入很大一部分仍依附于席位（add-on/版本升级），这正是 K3"口径"风险所在：ARR 增长里有多少是按席位打包，多少是真正的消费？

## 反常识/分歧点
- 常识：Agentforce = 消费计费，与席位脱钩。本文表明：员工侧主力 SKU（$125 add-on、$550 Agentforce 1）**依然按用户计费**；消费计费主要在客户侧（$2/对话或 credits）。所以席位压缩会同时压到 Agentforce add-on 收入——agent 收入并不完全对冲席位压缩。
- 官方算例推导（非原文）：100 名用户的案例管理 agent 每月只产生 $1,800 消费，约相当于 10 个 $175 级别的席位（席位价为训练知识）→ 员工侧纯消费收入的规模很小；要对冲席位压缩，必须靠客户侧大量对话，或把用户推向 $550 的版本。
- 免费档（200K credits）+ 不结转 + PreCommit true-up：典型的"先免费铺量、再用承诺消费锁定"策略，会让早期 ARR/cRPO 看起来比实际消费更高。

## 未回答问题
- Agentforce ARR 中 add-on/Agentforce 1 版（按用户）和 Flex/Conversations（消费）的构成比例？
- PreCommit 的 true-up 条款是否会在消费不足时推高续约流失风险？

## 质量备注
- 渠道伙伴（Ekfrazo）博客，价格注明取自 salesforce.com 官方页、2026-04 核实；官方算例可信度较高，其余是渠道商解读。
- 与 mat-f9f92e（2026-08）价格点完全一致，说明 2026-04 到 08 之间价目没有变化。
- 与 thesis_v0 K3 直接相关：若 Salesforce 把 add-on/版本升级收入也计入 Agentforce ARR，那么"ARR +100%"里有一部分本质上是席位 ARPU 提升，不是消费变现。与 thesis 不矛盾，但提示 K3 需要拆分口径。
