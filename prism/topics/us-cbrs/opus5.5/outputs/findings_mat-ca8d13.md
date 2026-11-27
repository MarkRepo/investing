---
mat_id: mat-ca8d13
filename: 2026-11-13_earnings-call-transcript-cerebras-systems-posts-re.md
source_type: web-search
extracted: 2026-11-13
quality: medium
bias: neutral
addresses: [K1, K3, K4]
rings: [biz-moat-unit-econ, mgmt-capital-alloc, consensus]
---

## 核心数据点与事实

来源：investing.com 电话会逐字稿页（"Earnings call transcript: Cerebras Systems posts record Q2 2026 revenue, shares sink after hours"，9CH-4856359）。**注意：标题写 Q2、URL 亦为 Q2，但检索 query 与 manifest 标注为 Q3。抓取内容为片段，仅 4 段 Q&A。** 从内容判断（"Q3 是 core 毛利低点"、"下一季度"），**这段讲话发生在 Q2 财报电话会（2026-08-12）上、谈论 Q3 展望**，故 Q2 稿无误。

**【回租系统（rent back）—— 本批最重要的一段管理层原话】**

- [Feldman/CFO 段，Q2 电话会] **"Had we not had higher costs due to increasing our private cloud capacity by renting back more of our systems, core gross margins would have been approximately 500 basis points higher and more similar to last quarter."**
  - 翻译要点：若不是因为**为扩大私有云容量而"回租更多自有系统"**导致的更高成本，core 毛利率会比实际高约 **500bps**，更接近**上一季度**水平
- [同上] **"Looking forward, we expect Q3 to be the low point for core gross margin before improving significantly in Q4 2026 as we bring on more data centers filled with lower-cost Cerebras owned systems. This will cause core cloud gross margin to step back up."**
  - 关键：**Q3 = core 毛利低点**；Q4 因"装满更便宜的自有系统"的数据中心上线而显著改善；改善的机制是**自有系统替代回租**
- [同上] **"Core gross margin will also…"**（句被截断，后续内容丢失）

**【Feldman 谈数据中心扩张与收入的关系】**

- [Feldman] "we are pursuing data center capacity around the world **every day**, and we're doing it because we have **tremendous demand for fast inference**. **The faster we can deploy, the faster revenue grows.**"
- [Feldman] "That's true **not just for our cloud business, but it turns out to be true for our customers' on-prem business**, right? **The faster they can get data centers, the faster we can ship them hardware.**"
  - 含义：**电力/机房是硬件收入的前置瓶颈**，不只是云的瓶颈。这直接反驳"硬件需求萎缩"的读法——硬件收入节奏由客户机房交付决定。

**【Feldman 谈与 AWS/hyperscaler 的合作模式】**

- [Feldman] "as you've seen with **Google**, there is an opportunity for **hyperscalers with their own parts to seek to deploy those parts outside of the boundaries of their own data centers**. That's something we'd be interested in, **not just with AWS, but with others**. I think that's very much **on the table for the future with AWS**."
  - 含义：Cerebras 在与 AWS 谈的模式是"帮 hyperscaler 把自研芯片部署到自己机房之外"——即 Cerebras 可能成为 **hyperscaler 自研 ASIC 的外部分发/托管渠道**，而不只是卖自家 WSE。

## 叙事主线

**因为** 管理层把 Q2 的毛利崩塌**明确定性为一次性、可逆、且给出了明确的拐点月份（Q4）**，并给出量化幅度（500bps 来自回租）→ **所以** 若 Q4 兑现，"云毛利走不出 20%"这个看空论点就在两个季度内被证伪 → **对投资意味着** K3 的裁决点被**压缩到 2026Q4 一份财报**，且管理层已把话说满（"low point"、"improving significantly"）。这种把话说满的管理层表态，**兑现则是最强多头证据，不兑现则是最强看空证据**——没有中间地带。

## 反常识/分歧点

- **市场预期**（thesis）：云毛利 19.5% 反映 token 通缩下单位经济结构性逆风。**管理层表明**：19.5% 里约 500bps（5 个百分点）是**回租租金**，剔除后 core 毛利率"更接近上一季度"——若上一季度是 Q1 约 48.9%，则 core 口径 Q2 应在 **30% 上下**（GAAP 14.2% + ~500bps 为管理层所述 core；两者口径差约 20 个点）。**GAAP 与 core 的鸿沟本身就是这里最大的信息不对称**：同一季度，GAAP 云毛利 19.5%、core 云毛利可能在 40%+。
- **市场预期**：硬件 −23% 是需求崩塌。**Feldman 表明**：硬件收入的节奏由**客户机房/电力的交付速度**决定（"the faster they can get data centers, the faster we can ship them hardware"）。这把硬件下滑从"需求问题"重述为"客户侧交付问题"——**是一个可被时间修复的解释，也是不可证伪的解释**（永远可以说"再等等"）。
- **反常识（最重要的一条）**：管理层主动承认"回租更多自有系统"是一种**为抢收入而牺牲毛利**的选择——即需求强到值得付租金。这与"需求疲软、要靠租机器撑收入"是完全相反的故事，且**两者在财务上无法区分**。这是 K3 的核心盲区。

## 未回答问题

- **回租的对手方是谁**？为什么自有系统要租回来（卖给客户后又租回？卖给 G42 后租回？卖给融资租赁方？）？这一段完全没答。
- **Q4 改善的量化指引**：只说"significantly"，无数字。Q3 财报后来给了 Q4 core 毛利率 47–49%（见同批 Q3 材料），即管理层确实给了数字——但**不在本文件里**。
- **2027 三倍**：本片段**完全没有**涉及 2027 收入三倍的原话。任务要求重点抽的"2027 三倍"原话在此文件中缺失，需从 Q3 电话会全文或其他材料补。
- **融资计划**：本片段**完全没有**涉及融资/稀释/SBC 的任何表述。任务要求重点抽的"融资计划"原话在此文件中缺失。
- 全文逐字稿的其余部分（Komin 的 CFO 财务细节、分析师问答的另外十几轮）未抓到。

## 质量备注

数据新鲜度：高（一手管理层原话，Q2 电话会）。分析师倾向：无（但为管理层自述，存在**框架选择权**——用"回租"解释毛利下滑，比"token 降价"更能保住叙事）。

可信度：**这是本批 7 份里对 K3 信息量最高的一份**，因为它是唯一一处把"20% 毛利区间"归因到具体可逆成本项、并给出拐点时点的管理层原话，可**逐字引用**。

## 附：本文件缺失项的外部补全（非本文件内容，来源单列）

任务要求重点抽的四件事，本文件只覆盖前两件。后两件已从外部检索补得**原话级**材料，供主 agent 直接引用（但**不可标注为本 finding 的文件内容**）：

- **2027 三倍 — 官方原文（新闻稿，2026-11-12）**：Feldman 原话 *"...and **expect to triple revenue in 2027**."*；前瞻性声明段亦列 *"tripling revenue in 2027"*。来源：investors.cerebras.ai Q3 2026 新闻稿。
- **2027 三倍的量化含义**：CNBC（2026-11-12）明写 "Cerebras said it expects revenue to triple in 2027. **That implies about $2.85 billion** in revenue. Analysts surveyed by LSEG were looking for **$2.92 billion**." → **指引隐含值低于共识，这是"三倍"没换来估值上修的原因之一**。
- **融资计划 — 原话（CNBC 电视采访，2026-11-12）**：Feldman "*Cerebras is **evaluating its financing options** to meet the ramping demand*"（CNBC 转述其采访原话）。**无规模、无工具类型、无时点** —— K4 仍未被量化，与 thesis 的"12 个月内 ≥$30 亿融资"待验问题直接对应。
- **Q4 毛利拐点的落地数字（Q3 新闻稿）**：Q4 core 毛利率指引 **47–49%**、Q4 core 收入 **$310–330M**；Q3 实际 core 毛利率落在 38–40% 指引下沿（"Q3 是 trough" 得到验证）。市场预期为 42.1% 毛利 / $271M 收入 —— **两项均大幅超预期，股价盘后 +13%**。→ **Q2 电话会上"Q4 显著改善"的承诺，在 Q3 财报时被量化为 47–49%，即兑现路径成立。**
- **AWS 贡献时点**（mat-475898 引 Mizuho）：实质收入要到 **2027**；**Microsoft 2026-10 签约，收入从 2027Q1 开始**（Feldman 对 CNBC）。

**对 K3 的净含义**：管理层在 Q2 给了"Q3 低点 → Q4 显著改善"的方向性承诺，在 Q3 给了 47–49% 的数字兑现承诺。**下一份 Q4 财报是唯一的裁决点**——若 core 毛利率落在 47–49%，则"云毛利走不出 20% 区间"的看空论点被证伪（注意：core 与 GAAP 差约 20 个点，47–49% core 对应的 GAAP 云毛利率仍在 30% 上下，**GAAP 口径的"20% 区间"问题只被部分解决**）。

**重大缺口（必须诚实标注）**：任务要求重点抽的四件事里，**只有"回租系统"和"毛利拐点"两件在本文件中出现**；**"2027 三倍"与"融资计划"两件完全缺失**。抓取只覆盖了 investing.com 转录页的 4 个段落，全文可能在正文页或需重新抓取。**不要在本 finding 基础上声称"管理层在电话会上谈了三倍指引与融资"**——那是别处的材料（mat-f3820f 提到三倍，但来自 24/7 WS 转述而非管理层原话）。

**口径勘误提示**：manifest 把本条 query 记为 "Q3 2026 earnings call transcript…"，但文件标题与内容均为 Q2。录入时若按 Q3 引用会与时点错配。
