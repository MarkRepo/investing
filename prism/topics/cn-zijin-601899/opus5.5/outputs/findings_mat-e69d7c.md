---
mat_id: mat-e69d7c
filename: 2026-12-01_peer_valuation_yfinance.md
source_type: data
extracted: 2026-12-01
quality: medium
bias: neutral
addresses: [K1]
rings: [peer-comparison-financials, valuation-percentile]
---

## 核心数据点与事实
- [yfinance] [2026-12-01 拉取，最近收盘] [紫金 A 601899.SS] 收盘 ¥24.85，市值 6,621 亿元，PE(TTM) 9.1，PE(fwd) 7.4，P/B 3.12，EV/EBITDA 5.9，股息率 3.22%。
- [同上] [紫金 H 2899.HK] 收盘 HK$24.76，市值 6,722 亿港元，PE(TTM) 8.0，PE(fwd) 6.5，P/B 2.69，EV/EBITDA 5.9，股息率 3.72%。
- [同上] [海外纯金]
  - Newmont：$106.87，市值 1,101 亿美元，PE(TTM) 11.7，PE(fwd) 10.9，P/B 3.10，EV/EBITDA 6.1，股息率 0.97%。
  - Agnico Eagle：$173.30，市值 868 亿美元，PE 13.0 / 14.9，P/B 2.93，EV/EBITDA 8.0，股息率 1.04%。
- [同上] [海外纯铜]
  - Freeport：$50.77，市值 731 亿美元，PE 20.5 / 12.2，P/B 3.48，EV/EBITDA 9.2。
  - Southern Copper：$146.99，市值 1,250 亿美元，PE 18.7 / 19.4，P/B 9.53，EV/EBITDA 11.5，股息率 3.54%。
- [同上] [A 股同业]
  - 洛阳钼业：¥12.67，市值 2,724 亿元，PE 9.2 / 7.9，P/B 2.94，EV/EBITDA 4.5，股息率 3.01%。
  - 山东黄金：¥24.37，市值 1,135 亿元，PE 31.6 / 17.9，P/B 3.54，EV/EBITDA 7.7。
  - 江西铜业：¥29.76，市值 1,045 亿元，PE 7.7 / 7.6，P/B 1.14，EV/EBITDA 5.1，股息率 3.36%。
- [资料观察] 紫金 EV/EBITDA 5.9x，低于 Newmont 6.1x、Agnico 8.0x、FCX 9.2x、SCCO 11.5x，与洛阳钼业 4.5x 同档。AH 溢价约 9%（H 股折人民币约 ¥22.7，汇率按 0.917 粗算，未核）。
- [资料提示] Barrick 已改代码，原 GOLD 现为 Gold.com，已剔除，样本里缺一个纯金巨头。

## 叙事主线
因为紫金的 EV/EBITDA（5.9x）和 PE(fwd)（7.4x）低于海外金矿和铜矿龙头，与 A 股矿业同档 → 现价已经计入 A 股矿业折价，以及市场对高位 EBITDA 不可持续的怀疑 → 对投资而言，"相对同业便宜"是真的，但 forward 口径可能还没反映 11 月金铜价下跌，实际 PE(fwd) 会更高。

## 反常识/分歧点
- thesis_v0 用"8.7x 2026E PE"。本文 PE(TTM) 9.1 / PE(fwd) 7.4 大体一致，但 fwd 的 7.4x 依赖 Yahoo 的一致预期，可能没有按 11 月的 $3,661 金价下修。
- P/B 3.12 并不便宜，与 Newmont 3.10 相当。低 PE 来自高 ROE，而高 ROE 本身是周期性的。

## 未回答问题
- 紫金 PE 和 EV/EBITDA 在 10 年历史中处于什么分位（本文只是截面数据）？
- 加入 Barrick 新代码后，纯金巨头的对标是否会改变结论？

## 质量备注
yfinance .info 是二手数据聚合，quality 定为 medium。fwd 指标的时效有疑问（资料自己也注明了），EV/EBITDA 的口径未核实，AH 溢价使用的汇率未核实。A 股价格与 thesis_v0 锚价 ¥24.85 一致，市值 6,621 亿元与 brief 的约 6,600 亿一致。
