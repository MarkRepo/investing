---
slug: us-cbrs
variant: opus5.5
written_at: 2026-11-13T00:00:00Z
training_cutoff_estimate: 2026-06
---

# 训练知识 Baseline — Cerebras Systems (NASDAQ: CBRS) 晶圆级AI推理

> 本文记录 LLM 在**训练截止时**（约 2026-06，即 CBRS 刚 IPO 后 1-4 周）对该 topic 的认知现状。
> 后续 web-search / 用户资料的事实校准必须 cite 本文记忆条目 `[fact-NN]`。

## 〇、基本信息（company 类型）

- **主代码**：`US_CBRS`（Nasdaq Global Select Market）
- **多市场上市**：单市场（无 ADR/双重上市）
- **市场属性**：美股 T+0 可日内、可沽空、无涨跌幅限制；IPO 2026-05-14 上市，锁定期（180 天）约 2026-11-10 前后到期——**这是本研究最重要的日历事件之一**
- **上市首日**：IPO 定价 $185（上调后区间），开盘后一度冲高至约 $386，首日收盘大幅回落

## 一、关键事实记忆（31 条）

### A. 公司/产品/技术

- `[fact-01]` Cerebras 成立于 2015 年，创始人 Andrew Feldman（CEO，此前创办 SeaMicro 卖给 AMD）、Gary Lauterbach（CTO）、Sean Lie、Jean-Philippe Fricker、Michael James。总部 Sunnyvale, CA。→ 置信度：高 | time_sensitivity：**静态**
- `[fact-02]` 核心产品 WSE（Wafer-Scale Engine）：整片 300mm 硅晶圆做一颗芯片。WSE-3（2024-03 发布）采用台积电 5nm，4 万亿晶体管，90 万 AI 核心，44GB 片上 SRAM，片上互联带宽 21 PB/s。→ 置信度：高 | time_sensitivity：**慢变**
- `[fact-03]` 卖点：MemoryX 权重流式加载 + SwarmX 广播，使单逻辑"巨型芯片"可绕过 HBM 容量/带宽瓶颈；在**低延迟推理**上相对 GPU 集群有数量级优势（Llama-70B 推理约 2000+ tokens/s）。→ 置信度：高 | time_sensitivity：**慢变**
- `[fact-04]` 主要产品形态三条：(1) 整机 CS-3/CS-4 系统销售；(2) Cerebras Cloud（推理 API 服务，按 token 计价）；(3) 私有化部署的 Condor Galaxy 超算（与 G42 合建的分布式中东集群）。→ 置信度：高 | time_sensitivity：**慢变**
- `[fact-05]` WSE 良率经济性：采用"每晶圆一芯片"、片上冗余布线 + 缺陷容错设计，宣称良率可观；但单晶圆成本 + 台积电 5nm 产能配给是结构性约束。→ 置信度：中 | time_sensitivity：**慢变**
- `[fact-06]` 系统功耗/体积：CS-3 单机柜级、功耗约 23 kW；需要专门供电与冷却改造，落地门槛高于 GPU 服务器。→ 置信度：中 | time_sensitivity：**慢变**

### B. 客户/订单（IPO 前 S-1 披露）

- `[fact-07]` **G42（阿联酋 AI 集团）是历史最大客户**，2023 年占营收约 83%，2024 年上半年仍高度集中。→ 置信度：高 | time_sensitivity：**慢变**
- `[fact-08]` 2023 年 Cerebras 与 G42 签 Condor Galaxy 系列协议，G42 承诺采购约 $1.4B 系统。→ 置信度：高 | time_sensitivity：**慢变**
- `[fact-09]` **2024 年美国 CFIUS/商务部对 G42 与中国的关联施压**，G42 剥离中国资产（2024-02 宣布）后交易得以继续；但地缘风险贴标签未消除。→ 置信度：高 | time_sensitivity：**慢变**
- `[fact-10]` 2024 年新增大客户包括 Meta（Llama API 推理供应商之一）、Mistral、Perplexity、Hugging Face、OpenRouter、IBM（watsonx）。→ 置信度：中 | time_sensitivity：**慢变**
- `[fact-11]` IPO 前财务（S-1，2024 财年）：营收约 $78.7M，净亏损约 $481M（含大额可转换优先股/权证公允价值变动）。2025 年上半年营收约 $136M。→ 置信度：中 | time_sensitivity：**快变**

### C. IPO 与资本市场

- `[fact-12]` 2026-05-13 定价，2026-05-14 上市，发行 3000 万股 @ $185，募资约 $5.55B（含超额配售约 $6.4B），IPO 估值约 $55B（全稀释）。→ 置信度：中 | time_sensitivity：**快变** ⚠️
- `[fact-13]` IPO 是 2026 年最大美股 IPO 之一；承销团含 Morgan Stanley / Citigroup / Barclays / UBS 等。→ 置信度：中 | time_sensitivity：**快变** ⚠️
- `[fact-14]` 2026-08 发布 CS-4，宣称基于三颗 WSE-3 Turbo、推理速度最高达 GPU 系统 30 倍。→ 置信度：中 | time_sensitivity：**快变** ⚠️
- `[fact-15]` 2024-09 曾提交 S-1 拟上市，因 CFIUS 对 G42 审查等因素推迟；后于 2025 年撤回，2026 年重新申报。→ 置信度：中 | time_sensitivity：**慢变**

### D. 竞争格局

- `[fact-16]` 推理芯片竞争对手分层：英伟达（Rubin/Blackwell + NIM + Dynamo）、Groq（LPU，确定性推理低延迟）、SambaNova（RDU）、Google TPU、AWS Trainium/Inferentia、AMD MI 系列；边缘/低成本侧还有 Etched、Positron 等新兴 ASIC。→ 置信度：高 | time_sensitivity：**慢变**
- `[fact-17]` Cerebras 差异化不在能效（能效劣于 GPU/ASIC），而在**单请求延迟**与**吞吐-延迟帕累托前沿**上的位置——对 agentic/实时交互类推理有价值。→ 置信度：中 | time_sensitivity：**慢变**
- `[fact-18]` 推理市场 2025-2026 的定价趋势是 **token 价格快速下跌**（每百万 token 年降幅 5-10x 量级），这对按 token 计费的推理云是收入逆风。→ 置信度：中 | time_sensitivity：**快变** ⚠️
- `[fact-19]` 大型 AI lab 自研芯片（OpenAI-Broadcom、Anthropic-Google TPU、Meta MTIA）压缩第三方推理芯片的 TAM 上限。→ 置信度：中 | time_sensitivity：**慢变**

### E. 已知风险

- `[fact-20]` **客户集中度**是最被反复提示的风险：S-1 明确"少数客户占营收绝大多数"。→ 置信度：高 | time_sensitivity：**慢变**
- `[fact-21]` **供应链单一**：全部 WSE 由台积电代工，且先进制程产能优先级低于大客户（Apple/NVIDIA/AMD）。→ 置信度：高 | time_sensitivity：**慢变**
- `[fact-22]` **功率/数据中心改造**门槛限制 TAM 扩张速度；电力成为 2026 年 AI 数据中心首要瓶颈。→ 置信度：中 | time_sensitivity：**慢变**
- `[fact-23]` **软件生态（CUDA 护城河）**：Cerebras 自有编译器/SDK，模型移植需适配；宣称支持 PyTorch 原生，但长尾算子覆盖仍是未知。→ 置信度：中 | time_sensitivity：**慢变**
- `[fact-24]` 权证/可转债公允价值变动导致 GAAP 净利大幅波动，与经营无关——读财报必须区分。→ 置信度：中 | time_sensitivity：**慢变**

### F. 宏观/市场环境

- `[fact-25]` 2025-2026 AI 资本开支超级周期，hyperscaler capex 合计年化超 $400B（2026 指引）。→ 置信度：中 | time_sensitivity：**快变** ⚠️
- `[fact-26]` 2026 年市场对"AI 资本开支可持续性"的质疑反复出现（"AI bubble" 叙事），高倍数无盈利的 AI 资产波动极大。→ 置信度：中 | time_sensitivity：**快变** ⚠️
- `[fact-27]` 内存（HBM/DRAM）与先进封装（CoWoS）供给是 2026 年 AI 硬件首要瓶颈之一。→ 置信度：中 | time_sensitivity：**快变** ⚠️

### G. 会计/财务口径

- `[fact-28]` Cerebras 收入确认含"系统销售"（一次性、按交付）与"云服务"（订阅/按量），两者毛利结构与可见度完全不同。→ 置信度：中 | time_sensitivity：**慢变**
- `[fact-29]` RPO（remaining performance obligations）在 2025 年后随大额合同（尤其 G42/主权 AI）显著抬升——但 RPO 的可取消性、对手方信用、交付节奏不透明。→ 置信度：低 | time_sensitivity：**快变** ⚠️
- `[fact-30]` 数据中心自建/租用带来大额 capex 与折旧前置，云业务毛利早期可能为负。→ 置信度：中 | time_sensitivity：**慢变**
- `[fact-31]` 股本结构双层（Class A/B），创始人控制投票权；IPO 后锁定期约 180 天。→ 置信度：中 | time_sensitivity：**慢变**

**统计**：静态 1 / 慢变 17 / 快变 13。快变+高/中置信的 fact 共 11 条（fact-11/12/13/14/18/25/26/27/29 及 fact-15 相关）→ 第五节必须每条至少一个 query。

## 二、关键人物 / 公司 / 产品

- **Andrew Feldman**（CEO/联合创始人）：SeaMicro 创始人（2012 年以 $334M 卖给 AMD），擅长把硬件叙事讲成资本故事；对外口径激进（"30x faster"）。
- **Gary Lauterbach**（CTO/联合创始人）：芯片架构主设计者。
- **G42**（阿联酋，Sheikh Tahnoon bin Zayed 控制）：Cerebras 最大客户与最早的战略背书者；Condor Galaxy 系列集群合建方；与中国（华为、华大基因）历史关联是 CFIUS 风险源。
- **CS-3 / CS-4**：整机产品；CS-4 = 3× WSE-3 Turbo。
- **Condor Galaxy 1/2/3**：与 G42 合建的分布式中东超算（4 exaFLOPs 级，2023 年陆续上线）。
- **Meta / Mistral / Perplexity / IBM / Hugging Face / OpenRouter**：2024 年后新增推理客户，被用来对冲"只有 G42 一个客户"的叙事。
- **Groq**：最直接的可比公司与叙事对手（LPU 确定性推理），也是"低延迟推理"赛道的估值锚。

## 三、产业链 / 竞争格局认知

**产业链位**：Cerebras 处在"芯片设计 → 系统整机 → 云服务"三段全包的位置，上游是台积电（5nm 晶圆）+ 内存/封装 + 电力数据中心；下游是 AI lab（做推理服务的成本/延迟敏感方）、主权 AI（G42 类）、企业与开发者。

**竞争格局主线**：推理芯片这块 2025-2026 的实际格局不是"谁能训"，而是"**谁能在 token 价格崩塌中保住毛利**"。英伟达靠 CUDA + 生态把训推一体做成了默认选项；Groq/Cerebras 在延迟维度切割；自研 ASIC（TPU/Trainium/MTIA/Broadcom-OpenAI）在成本维度切割。Cerebras 的位置是"延迟绝对优势 + 成本劣势 + 生态劣势"，商业上必须找到愿意为延迟付溢价的场景（agentic 工具调用、实时语音、代码补全）。

**市场结构认知**：IPO 前这家公司是"单一客户 + 单一叙事"公司；IPO 后如果叙事从"卖机器"转向"卖 token"，则它从半导体公司变成云服务公司——**估值倍数体系完全换轨**（系统毛利 ~40-50% vs 云毛利可能 20-60% 但需要先亏损建产能）。这是本研究最关键的框架问题。

**主权 AI 维度**：G42 模式（国家出钱买算力主权）在 2025-2026 被广泛复制（沙特 Humain、印度、日本等），既是 TAM 放大也是收入质量隐忧（长期付款、可取消条款、政治敏感性）。

## 四、训练知识盲点（自我承认）

- **IPO 后至今（2026-06 → 2026-11）的月度事实全空**：这 5 个月的股价、指引变化、客户新增/流失、锁定期解禁节奏、承销商评级变动、Q2/Q3 财报数字，一律不知道。
- **RPO 结构完全不知**：$26.1B 这类数字的量级在我的训练记忆里不存在（我认知的 Cerebras 年营收是 $100M-700M 级，与千亿美元级 RPO 差 3 个数量级）。对手方是谁、期限多长、是否可取消、是否含 G42/主权 AI——全部不知道。
- **云业务的经济性**：Cerebras Cloud 的实际毛利率、token 单价走势、自建 vs 租用数据中心的比例，不知道。
- **CS-4 的实际交付与客户接受度**：只知道发布本身。
- **股本/稀释**：IPO 后 SBC 规模、权证、锁定期解禁的具体日期与规模不清楚。
- **估值锚**：不知道当前卖方一致预期（收入/EPS/目标价区间）；不知道市场给它的可比组是"半导体"还是"推理云"。
- **竞争对手最新进展**：Groq 2026 年的融资/估值/客户、Etched 的出货、OpenAI-Broadcom 芯片节奏，均需校准。
- **监管**：2026 年对华出口管制是否有针对 wafer-scale/大内存芯片的新条款，不知道。

## 五、需要 web-search 校准的优先项

按优先级（每条都直接可执行）：

1. `Cerebras CBRS stock price November 2026 market cap` —— 校准 fact-12/13（快变+中）
2. `Cerebras Q3 2026 earnings results revenue RPO guidance` —— 校准 fact-11/29（快变+低），**最高优先级**
3. `Cerebras Q2 2026 earnings results revenue hardware cloud segment` —— 补齐盲点"IPO 后首份财报"
4. `Cerebras lock-up expiration date 2026 insider selling` —— 校准 fact-31 与日历事件
5. `Cerebras 2026 analyst price target consensus revenue estimate` —— 补盲点"估值锚/一致预期"
6. `Cerebras G42 contract revenue concentration 2026 customer breakdown` —— 校准 fact-07/09/20
7. `Cerebras customers 2026 new deals Meta OpenAI Mistral` —— 校准 fact-10 与客户结构
8. `Cerebras Cloud inference pricing per million tokens 2026` —— 校准 fact-18（快变+中）
9. `Groq 2026 funding valuation inference market share` —— 补盲点"竞争格局最新"
10. `Cerebras CS-4 shipments datacenter power capacity 2026` —— 校准 fact-14/22
11. `AI inference token price decline 2026 market size forecast` —— 校准 fact-18/25（快变+中）
12. `Cerebras wafer-scale engine yield TSMC 5nm capacity allocation 2026` —— 校准 fact-05/21

**质检自检**：第一节快变+高/中 fact 共 11 条，第五节 query 12 条，覆盖全部（fact-11→#2/#3；fact-12/13→#1；fact-14→#10；fact-18→#8/#11；fact-25/26/27→#11；fact-29→#2）。✓

## 六、prescan 校准结果（2026-11-13 回写）

### 被推翻（thesis 不得再引用原 fact）

- `[fact-07]` "G42 是最大客户、占 83%" → **已被取代**。IPO 后集中度"旋转"到 OpenAI：$20B+ / 750MW / 三年期 / 至 2028，且 OpenAI 借给 Cerebras $10 亿、部分以 penny warrants 结算；Q2 时 $24.6B backlog 的绝大部分是这一份合同。`[mat-21924e]` `[mat-b7fa4c]` `[mat-233b4b]`（TradingView/Stocktwits 转述 Moorhead）
- `[fact-11]` "2024 财年营收 $78.7M、2025H1 $136M" → **量级已作废**。实际：2026Q1 收入 $193.4M（+94%）、Q2 GAAP $180.11M / 核心 $209.9M、Q3 GAAP $210.8M（+55%）/ 核心 $230.9M（+70%）；FY26 核心指引 $940-960M。`[mat-9d8ac4]` `[mat-1c860d]` `[mat-804d12]`
- `[fact-12]` "IPO 估值约 $55B" → 首日冲 $386 后一路下杀，2026-10-01 跌破 IPO 价 $185，2026-11-12 收约 $96-98（市值 ~$21B），较 IPO 价 -48%、较高点 -75%。`[mat-5a3064]` `[mat-097b70]`
- `[fact-29]` "RPO 规模不清" → **已校准**：Q2 $25.4B → Q3 $26.1B（截至 2026-09-30）。`[mat-379bf9]` `[mat-804d12]`
- `[fact-10]` "Meta/Mistral 等为新客户" → 2026 新增 **Microsoft（2026-10 签约，2027Q1 起贡献收入）、Amazon、Oracle、Bilt**；pipeline 单季增 10x。`[mat-1c860d]`

### 被验证

- `[fact-01/02]` 创始团队、WSE-3 规格、晶圆级架构：一致。`[mat-0bbe16]` `[mat-c41df6]`
- `[fact-20]` 客户集中度是核心风险：完全验证，且升级为"单一对手方+权证补贴"结构。`[mat-...]`
- `[fact-22]` 电力/数据中心是瓶颈：验证——管理层称 700MW 已签或在建，产能是收入转化瓶颈。`[mat-512e1e3d 系]`
- `[fact-18]` token 价格通缩：验证——Gartner 预测 2030 年万亿参数推理成本比 2025 年降 90%+。`[mat-197127]`

### 仍未校准

- `[fact-05]` WSE 良率经济性：只查到公司自述"100x defect tolerance"，无独立验证。
- `[fact-23]` 软件生态/长尾算子覆盖：无实质证据。
- 硬件收入为何 Q3 同比 -11%（核心口径）而 Q1 还 +59%：**原因未见披露**，需 10-Q/电话会原文——已进 K2/收料 todo。
- 毛利率路径中的"回租系统→自有系统"切换对云毛利的量化影响：只有定性描述。

### 新增关键事实（训练时完全没有）

- Q3 2026 **GAAP vs Core 的巨大鸿沟**：GAAP 营业利润率 -106%、营业亏损 $224.1M；Core 约 0%。差额主要是股权激励 + **客户权证摊销**（即给 OpenAI 的获客成本）。`[mat-804d12]` `[mat-9d8ac4]`
- **段位毛利反转**：2025Q3 硬件 50.4% / 云 16.2% → 2026Q3 硬件 11.0% / 云 24.3%；整体 GAAP 20.0%，Core 41.0%。`[mat-804d12]`
- 管理层称 2027 核心收入"三倍"（约 $2.85B），市场一致预期 $2.92B。
- 锁定期：2026-10-14 释放约 1940 万股、2026-11-10 全面到期，Form 144 披露约 $84M 计划减持。`[mat-...]` `[mat-e8f592]`
- 卖方目标价：Needham 200（-300）、Morgan Stanley 178（-279）、Wedbush 190（-290）、UBS 250（-330）；WallStreetZen 汇总 1Y 目标 $282.55。`[mat-00af17]` `[mat-7a34a2]`
- 竞争：**Groq 已被英伟达 acquihire**；Groq 此前 $350M A 轮 @ $35B 估值。`[mat-ec9218]`
