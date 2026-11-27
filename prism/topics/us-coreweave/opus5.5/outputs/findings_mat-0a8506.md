---
mat_id: mat-0a8506
filename: prism/topics/us-coreweave/inbox/silicondata_h100_index_20261118.md
source_type: market-data
extracted: 2026-11-20T10:00:00+08:00
quality: medium
bias: neutral
addresses: [K3, K5]
rings: [biz-moat-unit-econ, bull-bear]
conflicts_with: [findings_mat-d9e614, findings_mat-1fc965]
conflict_note: 各指数口径不同（Silicon Data 标准化 neo-cloud 指数 ~$2.8-3.1 vs Uvik 挂牌中位 $4.20 vs AIMultiple 中位 $3.38 vs gpurentalprices $3.43）；趋势判断用同一指数的时间序列，不跨指数比；页面 FAQ $2.53 与日序列不一致，以日序列为准
---

## 核心数据点与事实

- [Silicon Data SDH100RT, 2026-11-18] H100 neo-cloud 租赁指数 **$3.01/GPU-hr**（页面标 7D +5.6%，与日序列 11-14 $3.13→11-18 $3.01 方向不符，存疑）。
- [同上] 日序列：10-20 $2.85 → 10-31 $2.92 → 11-07 $3.04 → 11-14 **$3.13（区间高点）** → 11-18 $3.01；一个月内先涨约 10% 再回落约 4%。
- [Uvik 引 Silicon Data, 2026-10-07] 同一指数 $2.81 → 11-18 $3.01，**近 6 周 +7%**——短期 H100 租赁价并未加速下跌。
- [AIMultiple 摘要, 2026-08-25] H100 中位约 $3.38/hr，"2024 年初 >$7/hr"——两年半跌超一半。
- [Uvik 摘要, 2026-10-07] 16 家供应商按需挂牌中位 $4.20；hyperscaler 价为 GPU-cloud 的 1.7-2.7x。
- [Ornn 成交指数, 2026-10-06] $2.86/hr（实际成交口径，低于挂牌价）。
- [方法] 指数按机型规格、租期、平台性能、地理位置标准化；neo-cloud 与 hyperscaler 分开；声称覆盖全球 GPU 租赁市场 >80%。

## 叙事主线

因为 H100 租赁价从 2024 初 >$7 跌到 2026 年 ~$3（-55~60%），但 2026-10 至 11 月中标准化指数反而从 $2.81 升至 $3.0-3.1 → 所以老一代 GPU 价格已度过"断崖期"、进入 $2.8-3.1 的平台 → 对 CRWV 意味着 K3 残值风险集中在"上市后头两年价格腰斩"，而当前三年龄 H100 仍能租 ~$3/hr，6 年折旧的后半段现金流并未被证伪，但也远低于首签合约价。

## 反常识/分歧点

- 市场叙事："GPU 租赁价暴跌/加速下跌"（见 mat-1fc965 标题"Halve"）。本指数表明：2026Q4 H100 租价**短期企稳回升**，下跌主要发生在 2024-2025。偏 K3/K5 的多头反证（弱）。

## 未回答问题

- H200/B200 同口径序列：新一代上市后的价格曲线是否复制 H100 头两年腰斩？
- CRWV 长约（take-or-pay）价格与现货指数的差距，以及到期续约时按现货重定价的敏感度。

## 质量备注

页头与日序列为 exa verbatim 抓取，属一手指数数据，可信度中-高；但 7D 涨跌标注与日序列自相矛盾、FAQ 写 $2.53，说明页面有陈旧文本。Related 段（AIMultiple/Uvik/Ornn）为 adapter 摘要，非全文。仅一个月日序列，不足以判断长期残值曲线。
