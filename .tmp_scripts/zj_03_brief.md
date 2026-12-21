# 紫金矿业 03 抽取简报（subagent 共用）

slug=cn-zijin-601899 variant=opus5.5 今天=2026-12-01。研究终局：买/卖/持有 + 期望收益 + 介入纪律。
现价锚 A股 ¥24.85（2026-11-27 收盘），总股本约265.9亿股，市值约6,600亿。金价从峰值$5,318跌到~$3,661，LME铜~$12,200。

先读 `prism/topics/cn-zijin-601899/opus5.5/thesis_v0.md`（K1-K5 定义、三情景）和 `decomposition_v0.md`（命门1正常化金价 / 命门2增长质量与并购ROIC / 命门3成本结构：权益金 vs 刚性成本）。

Killer Questions 速记：
- K1 金价体制（金月均<$3,200+加息→熊）；历史估值底
- K2 产量兑现（2026金≥100t/铜≥112万t；2027指引金≥120t/铜≥128万t）
- K3 成本（2027H1 矿产金单位成本>350元/克 或 铜>3.2万元/吨）——注意区分口径：金锭 vs 全部矿产金综合；记录各口径数值
- K4 资本配置（>200亿并购用股权/可转债、分红率<30%；回购>50亿加分；并购对价/吨资源）
- K5 地缘（刚果金/塞尔维亚/马里/苏里南/吉尔吉斯等征收/权益金上调≥5pct 且影响≥5%产量）

决策链 rings 代码（命中才标）：consensus, valuation-anchor, mgmt-capital-alloc, historical-mirror, biz-moat-unit-econ, bull-bear, peer-comparison-financials, financial-arc, valuation-percentile

## 抽取框架（每份资料一个文件）
A. 核心数据点与事实：「[来源] [时间] [主体/指标] [数值/结论]」。保留有数字的事实、分歧信息、独有测算；省略套话/常识。年报/研报/行业报告目标15-20条；公告（announcement）按事件1-3条即可；web 短摘要按实际内容抽（可少于15条，别编）。
B. 叙事主线：「因为 X → 所以 Y → 对投资意味着 Z」，3句内。
C. 反常识/分歧点：「市场预期/常识：xxx，本文表明：xxx」，无则写「无」。
D. 未回答问题（可选1-3条）。
E. 质量备注：数据新鲜度、倾向、可信度、与已知是否矛盾（如与 thesis_v0 的数字冲突要明说）。
F. 决策链勾：卖方目标价/EPS预测/价格假设（consensus）、管理层/并购/分红/回购金额（mgmt-capital-alloc）、历史复盘教训（historical-mirror）、单位成本/毛利率/分矿山（biz-moat-unit-econ）——命中就抽具体数字并在 rings 标出。

只用资料里的内容，不要用训练记忆补数字。资料只有摘要片段时如实说明"仅摘要"。

## 文件格式
路径 `prism/topics/cn-zijin-601899/opus5.5/outputs/findings_{mat_id}.md`

```
---
mat_id: {mat_id}
filename: {原始文件名}
source_type: {source_type}
extracted: 2026-12-01
quality: high|medium|low
bias: bull|bear|neutral
addresses: [K#...]
rings: [...]          # 没命中可省略
---

## 核心数据点与事实
## 叙事主线
## 反常识/分歧点
## 未回答问题
## 质量备注
```
