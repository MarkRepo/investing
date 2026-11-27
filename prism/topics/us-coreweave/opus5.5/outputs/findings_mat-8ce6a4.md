---
mat_id: mat-8ce6a4
filename: prism/topics/us-coreweave/materials/sec/2025_CRWV_10-K_2026-03-02/item_1_business.md
source_type: sec-section
extracted: 2026-11-20T00:00:00+08:00
quality: medium
bias: bull
addresses: [K1, K2, K3, K5]
rings: [biz-moat-unit-econ, mgmt-capital-alloc, bull-bear]
---

## 核心数据点与事实

- [10-K Business] 规模轨迹：**FY23 末 10 个 DC / ~70 MW → FY24 末 32 个 / ~360 MW → FY25 末 43 个 / >850 MW active power**；**FY25 末 contracted power ~3.1 GW**，"预期在未来期间部署"。数据中心分布于美国、欧洲、加拿大共 **6 个国家**，多数靠近大都市区。
- [10-K Business] **商业模式核心句**：客户通过**多年期承诺合同、按 take-or-pay 方式**购买指定容量；另有按需 pay-as-you-go。**FY25 末承诺合同加权平均期限约 5 年**；RPO $60.7B（FY24 末 $15.1B）。
- [10-K Business] **融资模式核心句（K1）**："主要通过由 take-or-pay 客户合同支撑的**资产层面债务**为基础设施融资，辅以公司层面股权与债务融资"——资产层面债务的信用本质是客户信用（K2）。
- [推算·K3 关键错配] 承诺合同加权平均期限 **~5 年** vs thesis 所述 GPU 折旧年限 **6 年** → 平均每台 GPU 至少有约 1 年（≈1/6 原值）的折旧期落在合同覆盖期之外，需依赖续约或二手/按需市场回收；残值风险由公司股权承担、而非客户。
- [10-K Business] FY25/FY24/FY23 营收 $5.1B / $1.9B / $229M；净亏损 $1.2B / $863M / $594M。
- [10-K Business] **竞争（K5）**："主要与 hyperscaler 竞争，**其中若干家同时是 CoreWeave 的客户和合作伙伴**"，另与小型云厂商竞争。客户即竞争者在法定文件中被直接承认。
- [10-K Business] 自述护城河四要素：①最新 GPU **上市速度**（首批规模化交付 NVIDIA GB200、GB300 NVL72、RTX Pro 6000；预期为首批部署 Rubin 的云）；②自研软件与编排（Mission Control、CKS 裸金属 Kubernetes、SUNK）；③安全标准（SOC 2、ISO 27001、DPU 租户隔离）；④有吸引力的 TCO。并称能"快速、可互换地"服务各规模 AI 负载。
- [10-K Business] 第三方背书：2025 年第二次获 **SemiAnalysis ClusterMAX Platinum 评级，"业内唯一 Platinum"**；NVIDIA Exemplar Cloud 基准中训练/推理 MFU 超参考目标（未给具体数值）。
- [10-K Business] **基础设施可互换性（K3 多头论据）**：DC 采用模块化设计、"可在训练/推理/agentic 负载间互换"，小站点做低延迟推理、大站点做高密训练——公司以此暗示旧代 GPU 可降级做推理延长经济寿命，但未给出旧代 GPU 利用率或定价数据。
- [10-K Business] 技术栈：Quantum-X800（800Gbps）、Quantum-2 InfiniBand、Spectrum-X RoCE；闭环液冷；骨干网连接北美与欧洲（地面 + 海底光缆），Direct Connect 10/100/400 Gbps；"Zero Egress Migration"减免数据迁出费——降低客户从 hyperscaler 迁入的切换成本，但同样降低迁出壁垒。
- [10-K Business] **并购（mgmt-capital-alloc）**：2025 年收购 **Weights & Biases**（MLOps 平台）、**2025-09 OpenPipe**（RL 训练 agent）、**2025-10 Marimo**（AI-native notebook）、**2025-11 Monolith**（工业仿真 + ML）；2025-10 推出首个公开 serverless RL。战略意图：从裸算力租赁向上延伸软件层以提升粘性与毛利，但并购金额与收入贡献本节未披露。
- [10-K Business] **资本配置新方向**：在扩建既有站点与新开站点的同时"投资**自建（self-builds）**等新能力"，重点扩张欧洲并评估其他地区——从租赁 DC 转向自建意味着 capex 结构从 GPU 延伸到土建/电力，资本密度进一步上升（K1）。
- [10-K Business] 供应链：与半导体厂、OEM、ODM、软件商建立关系，强调长交期设备（冷水机、HVAC、液冷）的提前采购；设立 CoreWeave Apprenticeship 应对劳动力瓶颈——物理约束（电力、设备、人力）是 K5 的上线节奏风险。
- [10-K Business] 员工 FY25 末 **2,189 人**（美国 1,967、19 个其他国家 222）——人均营收约 $2.3M/人，属资本密集而非人力密集模式。
- [10-K Business] 监管：受美国出口管制（商务部）、能源与环境法规、AI/关键基础设施政策约束；称目前合规成本不重大，但 AI 治理、能源成本、电力基础设施要求、出口管制"可能需要重大投资或运营调整"。
- [10-K Business] 可持续：多数美国/欧洲站点为租户身份，范围 2 排放为主；PUE 数据仍在收集中——公司对多数 DC 不具控制权（租赁模式），与"自建"方向形成过渡。
- [10-K Business] 本节**未披露**客户名称、客户集中度百分比、治理结构（双层股权/创始人控制）与管理层履历——mgmt-capital-alloc 的治理维度需从 proxy/10-K Item 10 取。

## 叙事主线

因为 CoreWeave 以 take-or-pay 多年合同（加权 ~5 年）锁定容量、再以这些合同为抵押借资产层面债务买 GPU、并靠"最快上新卡 + 自研编排 + 唯一 Platinum 评级"赢得大客户（active 850 MW → contracted 3.1 GW）→ 所以管理层把护城河定义为"速度 + 软件 + 资本结构创新"，并通过 W&B 等四笔并购与自建 DC 向上下游延伸 → 对投资意味着护城河主要是时间窗口型（上新速度）而非结构型，且客户即竞争者（hyperscaler）、合同期短于折旧期，K2 与 K3 风险由股东承担。

## 反常识/分歧点

- 市场叙事："CoreWeave 有长期合同保护"；本文表明：加权平均合同期仅 ~5 年，短于 GPU 折旧期（6 年），尾部残值风险未被合同覆盖。
- 公司叙事"护城河在软件"；本文表明：软件资产多来自 2025 年密集并购（W&B/OpenPipe/Marimo/Monolith），法定文件未披露软件收入占比，难以验证软件对粘性/毛利的实际贡献；同时"Zero Egress"降低了客户迁出成本。
- 法定文件直接承认主要竞争者 hyperscaler"若干同时是客户和合作伙伴"——K5 自建挤压不是外部推测而是公司自述的结构性事实。

## 未回答问题

- 软件/托管服务收入占比与 W&B 等并购的对价与回报。
- 已退役/上一代 GPU（H100/A100）的实际利用率与再租价格，用以检验 6 年折旧与"可互换"叙事。
- 3.1 GW contracted power 的上线时间表与其中自建 vs 租赁比例。

## 质量备注

- 数据新鲜度：截至 2025-12-31（10-K 提交 2026-03-02），已落后 Q3'26 约 9 个月，MW 数据需用最新业绩稿更新。
- 倾向：偏多（Business 章节为公司自我叙事，营销性措辞多、量化少）；数字部分（MW、RPO、合同期、员工）为一手高可信。
- 与已有发现无直接数字冲突；合同期 5 年 vs 折旧 6 年的错配是新增 K3 证据。
