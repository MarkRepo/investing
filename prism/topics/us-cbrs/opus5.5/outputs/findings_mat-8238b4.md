---
mat_id: mat-8238b4
filename: 2026-11-13_agentic-inference-costs-inferencex.md
source_type: web-search
extracted: 2026-11-13
quality: low
bias: neutral
addresses: [K3, K5]
rings: [valuation-anchor, biz-moat-unit-econ]
---

## 核心数据点与事实

- [InferenceX（SemiAnalysis）] 页面标题：**Agentic Inference Costs**（Agentic 推理成本）。
- [同上] 图表口径：「Hyperscaler cost · ↓ Lower is better」（越低越好）。
- [同上] 数据来源标注：**InferenceX & SemiAnalysis Market July 2026 Pricing Surveys & AI Cloud TCO Model**（2026 年 7 月价格调查 + AI 云 TCO 模型）。
- [同上] 指标定义：「**Cost per million total tokens**」，取自「each platform's **best observed serving envelope**」（各平台已观测到的最佳服务包络），按所示场景与模型给出。
- [同上] 对比维度明确包含三类：**Hyperscaler（超大规模云）**、各平台、各模型。
- **未披露（本页只抓到了标题与图注，图表的实际数值全部缺失）**：任何一家的 $/百万 token 数字、参与比较的平台名单、是否包含 Cerebras、是否包含 Groq。
- 未披露：TCO 模型的组件拆分（电力/折旧/运维占比）。

## 叙事主线

因为存在一个按「$/百万总 token、越低越好」横向比较各推理平台的公开基准 → 对投资意味着：**推理芯片的竞争优势正在被标准化为单一指标（成本/百万 token），而不是峰值算力或单卡速度**。这对 Cerebras 是一个定位问题：它的卖点是**延迟与吞吐（speed）**，而这个基准衡量的是**成本（cost per token）**。**速度优势如果不能转化为 $/token 优势，就不会出现在这张表上。**

## 反常识/分歧点

- **基准的度量口径本身对 wafer-scale 不利。** 「Cost per million **total** tokens」把所有 token（含 cache-read 这类极廉价 token）混在一起平均，而**低延迟架构的价值集中体现在输出 token 的时延上**，不体现在混合成本上。用这张表评价 Cerebras，会系统性低估其真实差异化。
- **「best observed serving envelope」是各平台自报或最佳实测，不是同等工作负载。** 不同场景/模型下的「最佳包络」不可直接横比——这是此类基准的通病，材料未讨论可比性问题。
- **Hyperscaler 被单列为一个成本类别**，说明比较的基准线是超大规模云的自建成本，而不是其他芯片创业公司。Cerebras 云若成本高于 hyperscaler 自建，在这张表上就是负分——**这正是 K3「云业务真实单位经济」要回答的问题，而本页恰好没给数字**。
- 本页与 mat-3c773c 同源（SemiAnalysis），方法论一致（AgentX/InferenceX），**两篇不能当独立证据**。

## 未回答问题

- **所有数字。** $/百万 token 的具体值、平台排名、Cerebras 是否在列、排名第几——全部缺失，因为抓取只拿到了页面标题和图注。
- 场景是什么（agentic coding？batch？交互式低延迟？）？
- 是否单列「输出 token 时延」或 TTFT/ITL 指标？页面口径只提成本。
- TCO 模型里的电力成本假设（$/MWh 或 $/kW-月）是多少？**K3 要的电力成本量级，本页没有。**

## 质量备注

**仅标题级，不足支撑论点。** 抓取到的是一个**交互式图表的容器页**，只有标题、图注、数据来源与指标定义，**图表内的所有数值均未被抓取**（图表通常由 JS 渲染，静态抓取拿不到）。方法学描述本身有价值（明确了指标是 cost per million total tokens、来源是 2026 年 7 月价格调查、口径是 best observed envelope），可作为**定义引用**，但**不能作为任何数值证据**。若要使用，必须另开浏览器截图或找该页的原始数据表。
