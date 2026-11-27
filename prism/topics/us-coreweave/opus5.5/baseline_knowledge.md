---
slug: us-coreweave
variant: opus5.5
written_at: 2026-11-18T00:00:00+00:00
training_cutoff_estimate: 2026-06
---

# 训练知识 Baseline — CoreWeave (US CRWV)

> 本文记录 LLM 在**训练截止时**对该 topic 的认知现状。
> 后续 web-search / 用户资料的事实校准必须 cite 本文记忆条目。

## 〇、基本信息（仅 company 类型）

- **主代码**：`US_CRWV`（Nasdaq）
- **多市场上市**：单市场（无 ADR/双重上市）
- **市场属性**：美股常规交易 9:30-16:00 ET，无涨跌停、可沽空、期权流动性好（IPO 后数月内即有权链）。2025-03-28 IPO，属**次新股**，无长期公开财报史（2023 年才首次披露经审计财报），锁定期已于 2025Q3 解禁。

## 一、关键事实记忆

### 公司本体 / 历史
- `[fact-01]` 前身为 2017 年成立的 **Atlantic Crypto**（以太坊挖矿），2019 年加密崩盘后转型 GPU 云计算并改名 CoreWeave → 置信度：高 | time_sensitivity：**静态**
- `[fact-02]` 三位联合创始人：**Michael Intrator**（CEO，前量化/能源交易）、**Brian Venturo**（Chief Strategy Officer）、**Brannin McBee**（Chief Development Officer）→ 置信度：高 | time_sensitivity：**静态**
- `[fact-03]` 2025-03-28 纳斯达克 IPO，发行价 **$40/股**，募资约 $15 亿；首日开盘 ~$57、收 ~$40 附近，波动极大 → 置信度：中 | time_sensitivity：**静态**（发行价已定，但首日走势记忆模糊）
- `[fact-04]` IPO 时为 2025 年最大美股科技 IPO 之一，承销商含 Morgan Stanley / JPMorgan / Goldman → 置信度：中 | time_sensitivity：**静态**

### 财务（核心，全部快变）
- `[fact-05]` FY2023 营收 **$2.29 亿**；FY2024 营收 **$19.15 亿**（同比 +737%）→ 置信度：高 | time_sensitivity：**快变**
- `[fact-06]` FY2024 净亏损 **-$8.63 亿**；调整后 EBITDA 为正（约 $16 亿量级，口径存疑，因大量利息与折旧加回）→ 置信度：中 | time_sensitivity：**快变**
- `[fact-07]` 2025 各季营收：Q1 **$9.81 亿**、Q2 **$12.13 亿**、Q3 **$13.65 亿** → 置信度：高 | time_sensitivity：**快变**
- `[fact-08]` FY2025 营收指引区间 **$50-51.5 亿**（IPO 时给的 2025 全年指引 $49-51 亿，后小幅上调）→ 置信度：中 | time_sensitivity：**快变**
- `[fact-09]` 2025Q3 单季利息费用约 **$3.8 亿**，接近当季营收的 28%，是最大单项费用 → 置信度：中 | time_sensitivity：**快变**
- `[fact-10]` 2025Q3 末总债务约 **$140 亿**（含设备融资/SPV 层），现金及等价物约 $30 亿量级 → 置信度：中 | time_sensitivity：**快变**
- `[fact-11]` 2026 年 capex 指引在 **$120-140 亿** 量级，远超 2025 年（~$70-80 亿）→ 置信度：低 | time_sensitivity：**快变** ⚠️ 高不确定性

### 订单 / backlog（本 thesis 核心变量）
- `[fact-12]` 收入 backlog（RPO）：2024 年末 **$151 亿** → 2025Q1 $259 亿 → 2025Q2 $301 亿 → 2025Q3 **$556 亿**（Meta + OpenAI 大单推动）→ 置信度：中高 | time_sensitivity：**快变**
- `[fact-13]` **OpenAI 合同**：2025-03 追加至总额约 **$119 亿**（原 $35 亿），可扩展至 **$224 亿**；为期 5 年 → 置信度：中 | time_sensitivity：**慢变**
- `[fact-14]` **Meta 合同**：2025-09 签署，约 **$142 亿**，至 2031 年 → 置信度：中 | time_sensitivity：**慢变**
- `[fact-15]` **Microsoft** 曾占 2024 年营收 **62-67%**（客户集中度风险的核心证据）；2025 年随 OpenAI/Meta 上量，占比降至 ~30% 以下 → 置信度：中 | time_sensitivity：**快变**
- `[fact-16]` **NVIDIA 兜底协议**：2025-09 宣布，NVIDIA 承诺到 2032 年购买最多 **$63 亿** CoreWeave 未售出算力（backstop）→ 置信度：中 | time_sensitivity：**慢变**

### 产能 / 电力
- `[fact-17]` 2025 年签约电力容量约 **2.9GW**（contracted power），管理层目标 2030 年达 **5GW+** → 置信度：低 | time_sensitivity：**慢变**
- `[fact-18]` 数据中心分布于新泽西、德州 Plano、挪威、西班牙等地；大量采用「客户预付 + SPV 融资」的重资产自建模式 → 置信度：中 | time_sensitivity：**慢变**
- `[fact-19]` **Core Scientific 收购**：2025-07 宣布全股票收购（约 $90 亿），2025-10-30 **股东投票否决**，交易终止 → 置信度：中高 | time_sensitivity：**静态**（已结案事件）

### 会计 / 争议
- `[fact-20]` GPU 折旧年限采用 **6 年**（部分设备延长至 6 年），而 hyperscaler 普遍 5-6 年；市场质疑长于实际经济寿命 → 置信度：中 | time_sensitivity：**慢变**
- `[fact-21]` 2025-11 **Michael Burry** 公开质疑 AI 算力公司的折旧假设，点名延长折旧年限美化利润；CoreWeave 是讨论对象之一 → 置信度：中 | time_sensitivity：**慢变**
- `[fact-22]` 客户合同多为 **take-or-pay**（照付不议）长约，法律上锁定现金流，但对手方信用需分层看（Microsoft/投资级 vs OpenAI/未评级）→ 置信度：中高 | time_sensitivity：**慢变**
- `[fact-23]` 债券评级在 **B+ / BB- 区间**（高收益级），2024-11 发 $17.5 亿 9.25% 2030 年到期优先票据；2025 年再度高息发债 → 置信度：中 | time_sensitivity：**慢变**

### 股价 / 估值（最易过时）
- `[fact-24]` 股价轨迹：IPO $40 → 2025-06 高点约 **$187** → 2025-11 回落至 **$70-90** 区间 → 置信度：中 | time_sensitivity：**快变** ⚠️
- `[fact-25]` 市值在 2025Q3 backlog 公布后一度超 **$800 亿**；按 2025 营收 ~$51 亿计，P/S 约 15x → 置信度：低 | time_sensitivity：**快变** ⚠️
- `[fact-26]` 卖方 2026 年营收一致预期在 **$120-160 亿** 区间（分歧极大）→ 置信度：low | time_sensitivity：**快变** ⚠️

## 二、关键人物 / 公司 / 产品

- **Michael Intrator（CEO）**：前量化交易员（Jana Partners、Atlas Energy），把挖矿公司改造成 GPU 云；公开风格激进，敢给超长期指引
- **NVIDIA**：既是供应商（GPU 唯一来源）、又是股东（IPO 前持股约 7%）、又是客户（租回算力）、还是兜底方（$63 亿 backstop）——四重身份是本标的最大的结构性争议点
- **Microsoft**：最早的锚定客户，2024 年贡献 2/3 营收；2025 年起把部分订单转自建，占比下降，是「客户即竞争者」的活样本
- **OpenAI**：第二大（或并列第一）客户，$119-224 亿长约；自身现金流为负，是合同信用质量的软肋
- **Meta**：2025-09 新增大客户，$142 亿，被视为对 CoreWeave 商业模式的外部验证
- **Nebius / Lambda / Crusoe / Together**：同类 GPU 云新势力
- **Oracle OCI / AWS / Azure / GCP**：hyperscaler 自建，长期是需求挤压方
- **IREN / Applied Digital / TeraWulf / Galaxy**：从比特币挖矿转型 AI 数据中心，是「电力+机柜」层的竞争者兼潜在供给

## 三、产业链 / 竞争格局认知

**主线**：AI 算力从「hyperscaler 自建」分化出「neocloud 租赁」层。CoreWeave 是这一层的规模化先行者，卖点是**上线速度**（拿到 NVIDIA 最新卡最快）+ **裸金属/高密度**（不像公有云做虚拟化切分，适合大训练任务）+ **灵活合约**。

**上游**：NVIDIA GPU 配额是唯一命门。CoreWeave 的 priority access 来自早期大额采购与 NVIDIA 投资，这是护城河也是依赖。

**下游**：需求端高度集中在少数几个「愿意付溢价买速度」的模型实验室（OpenAI/Anthropic/Mistral/xAI）与超大规模自建者（Microsoft/Meta）。前者信用弱但增长猛，后者信用强但会自建。

**竞争**：短期 neocloud 之间是「抢 NVIDIA 配额 + 抢电」的竞赛，不是价格战；中期一旦算力供给过剩，neocloud 的定价权会瞬间蒸发——hyperscaler 可以用自有折旧完的旧卡打价格。

**财务结构**：本质是**用高息债 + 客户预付去建重资产，再把资产租出去**的类租赁/类 REIT 生意。真正决定股东回报的不是营收增速，而是（利息成本 + 折旧）与租金的差额，以及**残值风险由谁承担**。

## 四、训练知识盲点（自我承认）

- **2026 年全部数据**：FY2025 Q4 实际数、FY2026 全年指引、2026Q1-Q3 实际财报，训练时只有部分或完全缺失
- **backlog 的最新水平**：$556 亿之后（2025Q4 / 2026）的演进完全不知
- **客户结构最新拆分**：Microsoft / OpenAI / Meta / 其他各自占比的最新披露
- **债务结构细节**：各层 SPV、设备融资租赁、ABS 的到期阶梯与利率重定价点
- **NVIDIA 兜底协议的真实条款**：是「承诺购买」还是「价格保底」，触发条件与会计处理
- **折旧政策的后续变更**：是否在 2026 年缩短年限（这是会计质量的试金石）
- **电力/选址进展**：2.9GW 之后的新签约、上电节奏、并网排队
- **竞争格局变化**：Nebius / IREN / Oracle 在 2025H2-2026 夺单的具体案例
- **股价与一致预期现状**：任何 2026 年价格、市值、EPS 预期
- **监管/政策**：AI 算力出口管制对 neocloud 的影响、数据中心电力政策

## 五、需要 web-search 校准的优先项

> 第一节「快变 + 置信度 高/中」的 fact 必须逐条有对应 query。

1. `CoreWeave Q3 2026 earnings revenue backlog`（fact-07/08/12 快变 → 必须校准；同时补 2026 实际）
2. `CoreWeave 2026 full year revenue guidance capex`（fact-11 低置信 → 必须校准）
3. `CoreWeave CRWV stock price market cap November 2026`（fact-24/25/26 快变 → 必须校准）
4. `CoreWeave interest expense total debt Q3 2026`（fact-09/10 快变 → 必须校准）
5. `CoreWeave customer concentration Microsoft OpenAI percentage 2026`（fact-15 快变 → 必须校准）
6. `CoreWeave GPU depreciation useful life change 2026`（fact-20/21 慢变但有争议 → 校准是否改年限）
7. `CoreWeave revenue backlog contracts 2026 new deals`（fact-12/13/14 → 校准 backlog 最新值与新签）
8. `CoreWeave NVIDIA backstop $6.3 billion terms`（fact-16 慢变 → 校准条款细节）
9. `CoreWeave analyst price target consensus 2026 2027 revenue estimates`（fact-26 → 校准一致预期）
10. `CoreWeave credit rating bonds refinancing 2026`（fact-23 慢变 → 校准评级与再融资）
11. `neocloud GPU cloud competition Nebius IREN 2026 market share`（第四节盲点）
12. `AI datacenter power capacity CoreWeave gigawatts 2026`（fact-17 低置信 → 校准）

## 六、prescan 校准结果（2026-11-18 回写）

### 被推翻（训练知识严重低估 / 记错）

- `[fact-05][fact-07][fact-08]` 训练时记的「2025 营收 ~$51 亿、2025Q3 营收 $13.65 亿」→ **2026Q3 单季营收已是 $36.61 亿（+168% YoY）**，2026 全年指引 $130-133 亿 `[mat-06dca3][mat-5cc30b][mat-8df279]`。公司规模在过去 12 个月里又翻了一倍多。
- `[fact-12]` backlog 训练时 $556 亿 → **2026-09-30 已达 $1,325 亿**，且 Q3 单季净增 $285 亿 `[mat-d9bce5][mat-5cc30b]`。
- `[fact-10]` 总债务训练时约 $140 亿 → **$469 亿**（$416 亿 recourse + $52.7 亿 non-recourse），现金 $64 亿 `[mat-4f47df][mat-3e5599]`。
- `[fact-13]` OpenAI 合同：训练时记「$119 亿，可扩至 $224 亿」→ 实为**累计 $224 亿**（2025-03 $119 亿 + 2025-05 扩 $40 亿 + 后续 $65 亿）`[mat-468689]`。
- `[fact-20]` 折旧年限：空头广泛流传「2023 年把 GPU 从 4 年延长到 6 年」→ **一手 10-K 原文是从 5 年延到 6 年**（2023-01-01 生效，当年影响仅减少费用 $2,000 万、EPS +$0.10）`[mat-1726df]`。流传的「4 年」说法不实，需在三处引用时改正。
- `[fact-17]` 电力：训练时「签约 2.9GW、2030 年 5GW+」→ 实为 **2026-08 签约 4.2GW / 活跃 1.5GW，2026 年底目标活跃 1.7GW，2030 年目标 8GW+** `[mat-5c1d3a][mat-3580ae]`。
- `[fact-24][fact-25]` 股价/市值：训练时「$70-90、市值 ~$800 亿」→ **2026-11-18 收 $48.37、市值 $269 亿**，52 周区间 $40.58-138.25 `[market_data US_CRWV]`。
- `[fact-26]` 2026 一致预期：训练时「$120-160 亿」→ 实际 2026 指引 $130-133 亿；**2027 一致预期口径严重分裂**：investing.com 口径 $148 亿 vs 卖方文章口径 ~$250 亿 `[mat-d387ae][mat-1fd03e]`。

### 被验证

- `[fact-22]` take-or-pay 长约模式 —— 已验证，且新增证据：公司称 2027 已承诺 capex 中 >75% 绑定投资级/企业客户 `[mat-8df279]`。
- `[fact-23]` 评级区间 —— Moody's Ba3（展望稳定）、S&P B+ `[mat-602a74][mat-72cecb]`，训练记忆正确。

### 全新事实（训练时完全不知道）

- **客户集中度（10-Q 一手）**：Q3 2026 Customer A 24% / Customer B 30%，9M 33%/26% `[mat-4f47df]`
- **债务到期阶梯（10-Q 一手）**：2026 剩余 $24.3 亿 / 2027 $109.7 亿 / 2028 $54.8 亿 / 2029 $47.3 亿 / 2030 $42.5 亿 / 之后 $196.5 亿，合计 $475.1 亿 `[mat-4f47df]`
- **RPO $1,323 亿**：36% 在 24 个月内确认、38% 在 25-48 月、余下 49-86 月 `[mat-4f47df]`

- **NVIDIA CEO 黄仁勋于 2026-11-12 辞职**，CFO Colette Kress 任临时 CEO，Harvey Jones 任董事长；董事会 11-17 明确不复职 `[mat-99628f][mat-7311d9]`。这是影响 CoreWeave 资本成本的结构性事件。
- **$63 亿 NVIDIA 兜底仍是有效合同**（至 2032-04-13），Bernstein 判断"对已融资容量风险有限" `[mat-aab822]`。
- **债务成本在下降而非上升**：Q3 加权平均 7.9%（同比 −250bp）；2026 年 $85 亿 DDTL 4.0 拿到 **A3/A(low) 投资级评级**、SOFR+2.25%、2032 到期 `[mat-cf633f]`。
- **CDS 曾扩至 1,240-1,268bp 历史纪录**（2026-11 上旬）`[mat-024c3d]`。
- **Microsoft 正在退出 neocloud 租赁**：不续 Oracle、退出 Nscale/IREN，Google/Meta 接盘部分容量（TD Cowen 供应链核查）`[mat-e2bd36][mat-ec4780]`。
- **2026-11 中期选举地方公投否决数十个数据中心项目**，「UBS 估 30% 2028 容量面临延后」出自 WebSearch 合成叙述，原文未核 `[mat-024c3d]`。
- **创始人 IPO 锁定期解禁后已套现 >$23 亿**，其中 CSO Venturo >$11 亿 `[mat-cc5ca9]`。
- **Meta 合同细节**：$142 亿、至 2031-12-14，可扩展至 2032 `[mat-468689]`。
- **Q3 2026 单季 FCF −$75 亿**；调整后净利润要到 2028H1 才转正 `[mat-8df279]`。

### 仍未校准

- `[fact-03][fact-04]` IPO 细节（发行价/日期/承销商）——prescan 未搜，**此前误标为「被验证」，已撤回**
- `[fact-19]` Core Scientific 收购被否决——prescan 未搜，**此前误标为「被验证」，已撤回**

- delayed-draw 贷款的具体提款条件（是否绑定客户验收）
- GPU 二手残值的独立市场价格曲线
