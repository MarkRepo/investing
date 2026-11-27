---
mat_id: mat-ca2be7
filename: 2026-09-23_how-salesforce-took-down-siebel-and-could-face-the.md
source_type: web-search
extracted: 2026-09-24
quality: low
bias: bear
addresses: [K2]
rings: [historical-mirror, biz-moat-unit-econ]
conflicts_with: [mat-4a24bf]
conflict_note: 本文沿用"Salesforce 击败 Siebel"的流行叙事；mat-4a24bf（前 Siebel 高管）认为两者核心收入池（70% 在客服中心）当时几乎不重叠，Salesforce 并非 Siebel 衰落的主因
---

## 核心数据点与事实
- [Medium/Ian Hayes][2025-01-30][Siebel 的销售门槛] 当年 Siebel 要求潜在客户**先有至少 $5M 的预批预算**才开始谈。
- [同上][Salesforce 早期定价] Salesforce："不管你有 1 个用户还是 10,000 个，我们都是 **$50/用户/月**。"——交付和定价模式的根本转变。
- [同上][2005 Dreamforce] Benioff 在台上宣布战胜 Siebel（Siebel 被 Oracle 收购之际）。
- [同上][Siebel 失败原因] 本地部署、昂贵的基础设施、实施周期长达数月乃至数年；Salesforce 的实施只花 Siebel 的零头。
- [同上][Salesforce 的"Siebel 化"] 从早期的点选配置走向 Apex 代码重度定制；很多企业级实施需要"数千行自定义代码"，复杂和昂贵程度接近当年的 Siebel。
- [同上][潜在颠覆者] Bubble、Airtable、AppSheet 等 no-code 平台；Salesforce 的应对：Flow、MuleSoft Composer、AppExchange、Einstein。

## 叙事主线
因为 Salesforce 当年用"$50/用户/月、无需预算门槛"击败了"$5M 起步、本地部署"的 Siebel → 颠覆来自入门价格和交付成本下降一个数量级 → 对 CRM 而言，今天同样的剧本由 AI agent 演出：Intercom $0.99/次解决、Sierra 约 $1.5/次解决，外加企业自建（mat-540f1c：自建 CRM 被提及最多），而 Salesforce 的实施复杂度（Apex、咨询费可达第一年许可费，见 mat-3af1ec）正是它自己当年攻击 Siebel 的弱点。

## 反常识/分歧点
- 作者 2025-01 把威胁定义为 no-code；到 2026 年，真正的威胁变成 AI agent + 按结果计费，no-code 的判断已被更大的范式覆盖。但"在位者自己变复杂、变贵"这个机制仍然适用。
- 历史镜鉴三要素（整理）：
  - **失败模式**：在位者的定价单位（大额许可证 / 按人席位）与新交付模式（订阅 / 按结果）不兼容，且在位者的实施复杂度高；
  - **幅度**：本文没有给出（参见 mat-4a24bf 质量备注中的训练知识幅度）；
  - **预警信号**：挑战者的入门价格比在位者低一个数量级；在位者的实施/咨询成本占 TCO 比例上升；在位者公开"宣布胜利"而挑战者仍在快速增长。

## 质量备注
- Medium 个人博客（作者 3 个关注者），无数据出处，可信度低；$5M 预算门槛和 $50/用户/月是流行说法，可作为定性锚。
- 与 mat-4a24bf 在"Salesforce 是否击败 Siebel"这一点上冲突（见 frontmatter）。
- 与 thesis_v0 不矛盾；支持反方观点 2 的"对手入门价格更低"逻辑。
