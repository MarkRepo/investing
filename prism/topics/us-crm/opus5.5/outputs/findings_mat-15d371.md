---
mat_id: mat-15d371
filename: sec/2026_CRM_10-Q_2026-08-27/item_1a_risk.md
source_type: sec-section
extracted: 2026-09-24
quality: high
bias: bear
addresses: [risk, K1, K2, K3, K5]
rings: [bull-bear, mgmt-capital-alloc]
---

## 核心数据点与事实
> 方法：把本 10-Q Item 1A 与 FY26 10-K（2026-03-02 提交，materials/sec/2026_CRM_10-K_2026-03-02/item_1a_risk.md）按段落逐一比对，只列**新增或措辞有实质变化**的风险。10-K 里已有的套话不重复列出。

**按量计费 / AI 变现（K1/K3 直接相关）**
1. [10-Q 1A vs 10-K][风险摘要] 风险摘要的"客户流失"条目新增"**customer usage of consumption-based offerings**"——按量计费产品的使用量首次被列入摘要级风险。
2. [10-Q 1A vs 10-K][续约/按量] 10-K 写的是"按量产品使用低于预期 → our revenue could decline"；10-Q 改成"→ our revenue **and current remaining performance obligation** could decline" → **按量计费不及预期首次与 cRPO 挂钩**。
3. [10-Q 1A 新增][流失率预测] 流失难以预测的原因新增"our **shift toward consumption-based pricing models**"；流失驱动因素新增"customer mergers and acquisitions"；新增一句："our transition toward more complex pricing structures, including **AI-driven consumption models**, may make it more difficult to optimize our pricing, predict attrition rates, and accurately forecast revenue"。（注意："decreases in the number of users at our customers"（客户用户数减少，即席位压缩）这条风险 10-K 里就有，没有变化。）
4. [10-Q 1A 新增][Agentforce/Data 360 定价] 在"Agentforce 和 Data 360 的市场与变现策略仍然较新、不确定"（10-K 已有）之后新增："**If customer usage for these offerings is below expected levels, we may not be able to adequately forecast renewals or optimize pricing**, which may prevent us from meeting our revenue targets"；还新增了"We have limited experience with determining optimal pricing for our consumption-based contracts … **may result in suboptimal pricing**"，以及"the introduction of future platform changes and upgrades **may not result in long term revenue growth**"。
5. [10-Q 1A 修改][大客户销售] 10-K 原文是"enterprise-wide decision"；10-Q 改为明确点名"our newer AI and data-related offerings such as **Agentforce and Data 360**—may require … **extensive implementation planning**"，并需要"significant pricing and packaging flexibility"；新增"the pricing and packaging strategies … for our offerings, including Agentforce **and Data 360**, may not be widely accepted"（10-K 只提到 Agentforce）。

**增长与利润率（K1/K4 相关）**
6. [10-Q 1A 新增][增速可持续性] 新增："if sales through indirect channels or for consumption-based product offerings increase, this may lead to greater difficulty in forecasting revenue … **revenue growth rates may not be sustainable and may decline in the future. If we are not able to provide continued operating margin expansion, our business could be harmed and our stock price could decline**" → 管理层首次把"利润率持续扩张"写进风险披露，说明市场已经把利润率扩张当作估值前提。
7. [10-Q 1A 修改][运营] 规模化管理风险新增"refine our operating model, maintain effective governance and accountability, execute cross-functionally"。

**AI 供应链与基础设施（K3/Claudeforce 相关）**
8. [10-Q 1A 新增][大模型可得性] 新增："the **large language models** leveraged in our AI offerings may not continue to be available at reasonable prices … Access to certain **frontier AI models may also be subject to sudden suspension or restriction by providers or by governments** due to safety concerns, regulatory mandates, or shifting priorities among cloud platforms" → 对依赖第三方前沿模型（如 Claudeforce 的定位）的直接风险提示。
9. [10-Q 1A 新增][算力/电力] 新增："Increasing constraints on data center **power, land, and water** availability could limit our ability to expand data center capacity"；以及"public or governmental opposition to data centers"。
10. [10-Q 1A 新增][数据驻留] 部分司法辖区的数据驻留要求会限制灾备迁移（需要事先审批，或以追加本地基础设施投资为豁免条件），可能推高成本。
11. [10-Q 1A 新增][AI 安全] 前沿 AI 模型/自主 agent 被用于发现和武器化零日漏洞，"the time available to develop and deploy countermeasures is likely to be significantly compressed"，需要更频繁的紧急补丁；新增"AI models are probabilistic … cannot predict model output and subsequent AI agent behavior with complete accuracy"；AI 风险会"heightened … as **coding assistants increase the pace of development**"；新增"multi-organization and multi-agent interoperability"合规成本。

**资本结构 / 投资组合（K5 相关）**
12. [10-Q 1A 更新][债务] 明确列出：2026 年 3 月 $6.0B 定期贷款（置换 Informatica 过桥贷款）+ $25.0B 票据（2028-2066 年到期）用于 ASR；新增："under the ASR Agreements, **volatility in our stock price may obligate us to deliver shares of our common stock or make a cash payment** to the counterparty upon final settlement"（Q3 FY27 结算）。另有评级下调会抬高再融资成本、有限制性条款的提示。
13. [10-Q 1A 新增][战略投资集中度] 新增："Concentrations of portfolio value in specific industry sectors, such as emerging technology and **AI, or in one or more specific companies**, could increase our exposure to such volatility"（呼应 Anthropic 占组合 45%）；投资收益/损失措辞从"could be material"改为"**have been and** could be material"；投资方向从"cloud … technology startups"改为"technology and AI"。
14. [10-Q 1A 删除][税] 10-K 里"OBBBA 下国内研发费用可以立即抵扣，有利于经营现金流"这句**被删掉**，只保留 CAMT 等不利影响的表述（同期 H1 付现所得税 $461M vs $990M，见 mat-8934df）。

**法律/监管/政府**
15. [10-Q 1A 新增][客户滥用责任] 新增风险段落：公司被第三方起诉，理由是客户使用或滥用其产品（对应 Backpage 案；10-Q 法律附注显示原告已大幅增加，例如 G.G. 合并案 244 名原告、北加州 13 起诉讼 25 名原告、中加州转来的 16 起诉讼，均未给出损失估计）。
16. [10-Q 1A 新增][AI 立法] 点名 EU AI Act、犹他州 AI 政策法、科罗拉多州自动化决策法（SB 26-189）、德州 TRAIGA、CCPA 自动化决策技术（ADMT）法规等；隐私监管可能要求公司"mandate specific security configurations for our customers"。
17. [10-Q 1A 新增][政府客户] 新增："our relationships with certain government entities may result in negative publicity or reputational harm"；"pressures on and uncertainty regarding the **U.S. federal government's budget**"可能影响政府采购。
18. [10-Q 1A 新增][金融业] 金融服务客户外包某些职能前可能需要监管审批；如果无法取得第三方认证，可能影响业务。

## 叙事主线
因为 10-Q 相对 10-K 新增的风险高度集中在"按量计费/AI 定价难以预测、可能拖累 cRPO"、"增速可能不可持续、利润率扩张无法保证"以及"前沿模型可能被突然限制"上 → 所以管理层自己在为 Agentforce/Data 360 变现不及预期、以及从席位制转向按量制过程中的收入可见度下降预留免责空间 → 对投资意味着：K3（AI ARR 口径可信度）和 K1（有机再加速）的不确定性比电话会上的乐观口径更高，而且未来 cRPO 这个"定心丸"指标本身的预测力可能会下降（按量合同不能完全进入 RPO）。

## 反常识/分歧点
- 市场叙事："Agentforce 按量计费是 agent 抵消席位压缩的解药"。本资料表明：公司在 10-Q 里新写入"定价经验有限、可能定价不优"、"使用量不及预期会导致营收和 cRPO 下降"、"平台升级不一定带来长期增长"——管理层在法律文件里的口径明显比投资者日更保守。
- 常识："席位压缩风险是 2026 年新出现的"。本资料表明："客户用户数减少"和"AI 改变客户用工需求、冲击对我们产品的需求"两条风险 10-K 里就有，10-Q 没有加码；**新增的是按量计费带来的预测性风险**，而不是席位本身。
- 常识："Claudeforce 深度绑定 Anthropic 是护城河"。本资料新增"前沿模型访问可能被供应商或政府突然暂停/限制"——供应链依赖被正式列为风险。

## 未回答问题
- 按量计费（Flex Credits 等）目前占订阅收入的比例是多少？有多少没有进入 cRPO？
- ASR 最终结算时，如果需要支付现金或交付股票，规模会有多大？（取决于结算期 VWAP 相对首批价格 $198.34 的变化）
- Backpage 系列诉讼原告在 2026 年大幅增加，公司仍"无法估计"可能的损失——尾部风险有多大？

## 质量备注
- 一手 SEC 文件；新增/修改项通过与 10-K Item 1A 逐段 diff 得到，可信度高。风险因素本身带有法律免责倾向，不等于管理层预期会发生，所以 bias 标为 bear 只是指内容方向。
- 与 thesis_v0 关系：支持 thesis 反方①②（增长质量、定价模式转换）以及 K3 的担忧；**没有**新增关于"席位压缩"的具体表述，thesis 反方②所说的"席位压缩结构性发生"在风险披露里仍然只是泛泛之谈，没有加码。thesis 里提到的"Claudeforce 对冲大模型吃掉应用层的风险"，需要叠加本资料新增的"前沿模型访问可能被突然限制"这一反向风险。
- 本章节不含估值数字，没有抽估值信息。
