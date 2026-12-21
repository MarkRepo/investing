# 海光信息 (688041) 03 抽取 — 共用简报

研究对象：海光信息（科创板 688041，x86 CPU + DCU 加速卡），topic slug `cn-hygon-688041`，variant `opus5.5`。今天 2026-12-01。
当前 thesis（thesis_v0）：**偏空观望**，强度 4/10。现价 186.37 元（11-27 收盘，市值约 4331 亿，总股本 23.24 亿）。理由是"量增利不增"：毛利率三连降，2026 前三季经营现金流 -24 亿，合同负债从 20 亿降到 0.12 亿。11 月 BIS 新规改变了代工门槛。卖方一致预期 2026E/27E 净利 43.85/68.45 亿，偏乐观。初判介入框 125-145 元。

## Killer Questions（finding 的 addresses 用这些标签）
- **K1 毛利率与放量**：综合毛利率能否守住 ≥55% 且营收增速 ≥40%；CPU/DCU 的收入、毛利拆分；股份支付与研发费用率。
- **K2 代工与 BIS**：晶圆代工厂与工艺节点（中芯/台积电/三星）、HBM 来源、供应商集中度、AMD x86 授权结构与管制风险。
- **K3 现金流与订单质量**：经营现金流、合同负债、存货及减值、预付款、应收；Q4 季节性。
- **K4 DCU 竞争位置**：DCU 出货量、单价、份额；运营商/互联网集采结果；对比昇腾、寒武纪、H200；类 CUDA 生态迁移成本。
- **K5 估值与介入纪律**：一致预期、目标价、历史 PE 分位、同业倍数、隐含增速。
- **K6 股东结构与关联**：曙光关联交易与客户集中度、股东减持、激励计划、董事会与管理层、回购、吸并历史。

命门：M1 = DCU 放量下的单位利润（关联 K1、K4）；M2 = 代工 + HBM 供给（K2）；M3 = 订单质量与现金转化（K3）。

## 决策链 rings 代码（命中才标）
biz-moat-unit-econ、mgmt-capital-alloc、financial-arc、valuation-anchor、consensus、valuation-percentile、bull-bear、historical-mirror、peer-comparison-financials

## 抽取框架（每份资料一个 finding 文件）
- **A. 核心数据点与事实**：每条写成「[来源] [时间] [主体/指标] [数值/结论]」，目标 15-20 条。
  - 保留：有具体数字的事实（量、价、时间、占比）、与其他资料矛盾的信息、客户/合同/供应商关系、报告独有的测算逻辑。
  - 省略：泛泛判断、行业常识铺垫、风险提示套话。
  - announcement 类只抽 1-3 条事件要点。
- **B. 叙事主线**：一句"因为 X → 所以 Y → 对投资意味着 Z"。
- **C. 反常识/分歧点**：写成"市场预期/常识：…，本文表明：…"；没有就写"无"。
- **D. 未回答问题**（可选，1-3 条）。
- **E. 质量备注**：数据新鲜度、倾向（偏多/偏空/中性）、可信度（高/中/低，附原因）、与已知事实是否矛盾。
  - 对 web-search 来源要警惕：二手估算、智能体生成的"深度报告"、自媒体，凡是这类都要标出来。
- **F. 决策链专项**：主动找一致预期/目标价的具体数字、管理层/资本配置史（回购/分红/激励/并购的金额）、历史镜鉴教训、单位经济学、同业对比数字。命中的就打进 rings。

## 文件格式
```markdown
---
mat_id: mat-xxxxxx
filename: <manifest 里的 filename>
source_type: <source_type>
extracted: 2026-12-01T00:00:00+08:00
quality: high|medium|low
bias: bull|bear|neutral
addresses: [K1, K3]
rings: [financial-arc]
conflicts_with: []   # 可选，没有就删掉这一行
conflict_note: ...   # 可选
---

## 核心数据点与事实
## 叙事主线
## 反常识/分歧点
## 未回答问题
## 质量备注
```
数字务必按原文照抄，注明单位和口径（例如合并口径/母公司口径、单季/累计）。不确定的写"原文未披露"，不要编造。

## 找文件路径
```bash
cd /Users/mark/investing && PYTHONPATH=. .venv/bin/python -c "from prism.scripts.manifest import get_material_path; print(get_material_path('cn-hygon-688041', '<filename>'))"
```
年报/招股书/半年报已经抽好章节，在 `prism/topics/cn-hygon-688041/materials/<文件名去掉.PDF>_extracted.md`；文件很大，请用 Read 的 offset/limit 分段读，或先用 grep 定位关键词（如 前五名客户、关联交易、合同负债、存货、经营活动产生的现金流量、毛利率、供应商、晶圆、股份支付、研发投入）。
季报和公告是 PDF，用这个命令读：`cd /Users/mark/investing && .venv/bin/python -I -c "import fitz,sys;d=fitz.open(sys.argv[1]);print('\n'.join(p.get_text() for p in d))" "<pdf路径>"`
