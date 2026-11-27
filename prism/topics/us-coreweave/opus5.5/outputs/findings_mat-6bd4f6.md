---
mat_id: mat-6bd4f6
filename: 2026-11-18_coreweave-closes-landmark-8-5-billion-financing-fa.md
source_type: web-search
extracted: 2026-11-20T10:30:00+08:00
quality: medium
bias: bull
addresses: [K1]
rings: [bull-bear, mgmt-capital-alloc]
conflicts_with: [findings_mat-998107]
conflict_note: sec-api(2026-08) 称 CRWV 定期贷款重定价至 SOFR+550bp；DDTL 4.0 浮动档为 SOFR+225bp——二者是不同工具（母公司/旧 DDTL vs 项目级 IG 级 non-recourse），合成时须按工具分层算加权成本，不能一个利差代全体
---

## 核心数据点与事实

- [CoreWeave IR 新闻稿] **DDTL 4.0**：首个获投资级评级的 GPU 资产支持 delayed-draw 定期贷款，评级 **A3 / A (low)**，**non-recourse**。
- [同上] 初始可借约 **$75 亿**，资产达稳定期后可扩至 **$85 亿**。
- [同上] 定价：浮动档 **SOFR + 2.25%**；固定档约 **5.9%**。
- [同上] 到期 **2032-03**；抵押为 CoreWeave Compute Acquisition Co. VIII, LLC 几乎全部资产（SPV 隔离）。

## 叙事主线

因为 DDTL 4.0 以 SPV 内 GPU 资产+合同现金流作抵押拿到 IG 评级、成本 ~5.9%/S+225 → 所以公司能把新增 capex 放在项目级 non-recourse 结构中，以显著低于母公司票据（9.6-9.75%）的成本融资 → 对 K1 意味着"2027 年母公司新增融资 <$50 亿、其余靠 DDTL"的路径有了一笔已落地的先例；但它把最优质的合同现金流隔离进 SPV，母公司债权人/股东的剩余索取权被结构性劣后。

## 反常识/分歧点

- 市场叙事："CRWV 融资越来越贵"。本件表明：项目级融资成本实际在下降（IG 评级）；真正贵的是母公司层（无担保票据 ~9.6-9.75%、CDS 高企）——融资成本分化而非整体恶化。

## 未回答问题

- DDTL 4.0 对应哪份客户合同（Meta？OpenAI？），抵押覆盖率与提款条件？
- 母公司是否对 DDTL 4.0 有任何完工担保/补足义务（10-K 称旧 DDTL 均由母公司担保，4.0 号称首个 non-recourse）？

## 质量备注

web-search 摘要，但来源为 CoreWeave IR 官方新闻稿（白名单），数字可信度高；摘要未含发布日期（10-Q 风险因素 finding mat-5896b6 称 DDTL 4.0 为相对 10-K 新增）。公司自述口径，偏多。
