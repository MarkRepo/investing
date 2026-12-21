---
mat_id: mat-16f1e2
filename: 2026-12-01_peer_pe_snapshot_yfinance.md
source_type: data
extracted: 2026-12-01T00:00:00+08:00
quality: medium
bias: neutral
addresses: [K4, K3]
rings: [peer-comparison-financials, valuation-anchor]
conflicts_with: [findings_mat-136d31]
conflict_note: 中泰 2026-01 可比组（富联/歌尔/蓝思/领益）平均 PE 2027E 19x；12-01 快照显示组装同业前瞻只有 9-12x，说明同业倍数在 2026 年明显压缩，取 12-01 快照
---

## 核心数据点与事实

- [yfinance 2026-12-01] 工业富联 601138.SS：45.79 元，TTM 15.6x / 前瞻 12.4x。
- [yfinance] 鸿海 2317.TW：227.5 新台币，TTM 13.9x / 前瞻 9.3x。
- [yfinance] 比亚迪电子 0285.HK：19.10 港元，TTM 16.6x / 前瞻 9.2x。
- [yfinance] 瑞声科技 2018.HK：36.00 港元，TTM 13.7x / 前瞻 10.5x。
- [yfinance] 歌尔股份 002241.SZ：23.96 元，TTM 19.8x / 前瞻 21.5x（前瞻高于 TTM，说明预期盈利下滑）。
- [yfinance] 安费诺 APH：79.04 美元，TTM 33.3x / 前瞻 21.7x。
- [快照] 立讯 50.60 元：TTM 约 20.5x（opitios 11-24 口径）/ 2026E 预告中值约 19x / 2027E 一致预期 13.6x。
- [快照结论] 组装/EMS 同业 TTM 中枢约 14-16x、前瞻约 9-12x；立讯 TTM 比同业高 4-6x；按 2027E 一致预期 13.6x 计算，与同业前瞻相比并不便宜。
- [快照结论] 安费诺 33x 是 AI 互连重估的上限参照（但前瞻口径只有 21.7x）。

## 叙事主线

因为 EMS 同业前瞻 PE 集中在 9-12x，连接器龙头安费诺前瞻约 22x → 立讯 2027E 13.6x 处于"EMS 上沿、连接器下沿"之间 → 对投资意味着：thesis Base 的 17x TTM 退出倍数需要 AI 互连拿到溢价；若只按 EMS 定价，退出倍数在 12-14x，相当于 Bear 情景。

## 反常识/分歧点

- 常识说"2027E 13.6x 很便宜"；横向看，组装同业前瞻普遍 9-12x，立讯已经包含溢价。
- 安费诺"33x 上限"是 TTM 口径；用前瞻口径只有约 22x，作为 Bull 倍数锚时要同口径。

## 未回答问题

- yfinance forwardPE 口径不统一，A 股和港股的前瞻覆盖样本未知。
- 缺少历史 PE 区间（例如鸿海长期 10-13x）。

## 质量备注

2026-12-01 快照，一手数据库，但前瞻口径不一致，只能用于量级参考。环② 做横比时 TTM 与前瞻须分列。
