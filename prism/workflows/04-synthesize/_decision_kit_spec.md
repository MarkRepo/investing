# 决策套件 sidecar 规范 — `07_decision_kit.yaml`

> **工具规范，非独立产出步骤。** company 的决策叙事由 `_type_company.md` 的 6 环决策链写进 `c_investment_case`；本文件只定义随 case 落盘的 **machine-readable sidecar**（`07_decision_kit.yaml`，dashboard 直接消费）的字段 schema。由 `_type_company.md` §sidecar + `_shared.md` 调度模式**逐字引用**（查 schema，不照搬结构）。industry / arena 的同性质规范见 `_arena_select_spec.md` / `_peer_matrix_spec.md`。

**output_key**：`07_decision_kit`　|　**文件**：`prism/topics/{slug}/{variant}/outputs/07_decision_kit.yaml`（随 case 由主 agent 直接 Write；文件名固定，即使本规范文档已改名也不变）

---

## Step 2.5：填写 data_freshness

写进 sidecar（及 case frontmatter）：
- `data_freshness`: 用到的最晚数据所在期（季度/月份）
- `data_freshness_basis`: 该期来自哪份 finding

---

## Step 3.5：sidecar YAML schema（严格 · dashboard 直接消费 · 禁自创字段）

写入文件：`prism/topics/{slug}/{variant}/outputs/07_decision_kit.yaml`

从决策链 case（环②/④/⑤/⑥）提取以下字段，写成严格 YAML。**所有数字不加引号，缺失用 null，日期统一格式（年 "2026"、季度 "2026-Q2"、月份 "2026-08"、具体日 "2026-08-27"）。**

```yaml
slug: {slug}
variant: {variant}
topic_type: {type}           # company / arena / industry
display_name: {display_name}
ticker: {ticker}             # "SZSE_001270" 格式；非 company 留空 ""
generated: {ISO8601 timestamp}  # ⚠️ 每次写/增量改本文件都必须刷新为当前时间——dashboard「数据新鲜度」只读它（us-applovin v8 原地改了 data_freshness 漏刷 generated，重估后仍显示 121d）
data_freshness: {date}       # 同 frontmatter

# ── 仅 company type 填写以下字段 ─────────────────────────
buy_box:
  strong_buy_max: {number or null}      # 强力买入上限价格
  accumulate_min: {number or null}      # 可建仓下限
  accumulate_max: {number or null}      # 可建仓上限
  hold_min: {number or null}            # 观望下限
  hold_max: {number or null}            # 观望上限（超过视为 above_hold）
  current_price: {number}
  price_as_of: {date}
  current_zone: {strong_buy|accumulate|hold|above_hold|unknown}

position_framework:
  position_tier: {试探|标准|重仓}        # 仓位档位——首要字段。黑箱/低信息/低信心标的落"试探"；
                                          # 信息充分+信心足才上"标准"，强确信+宽安全边际才"重仓"。
  sizing_rationale: {string}            # 一句话：凭什么是这档（露出判断假设,供评审攻假设而非攻数字）
  initial_max_pct: {number or null}     # 可选：档位对应的首仓上限 %（试探≤2-3 / 标准3-5 / 重仓>5）。
                                          # ⚠️ 这是档位的人工落点,不是机械算出的——给不出有依据的数就填 null,
                                          # 只留 position_tier。禁止用一个拍出来的精确 % 伪装严谨。
  full_max_pct: {number}                # 满仓上限 %
  add_ladder_prices: [{number}, ...]    # 加仓阶梯价格列表，升序
  max_cluster_pct: {number or null}     # 主题集中度约束 %

# 估值模型汇总（来自决策链②估值锚，每个模型独立）
valuation_models:
  - name: {snake_case_id}              # e.g. reverse_pe_dcf
    label: {显示名称}
    bull_fair_value: [{low}, {high}]   # null 表示无上界
    base_fair_value: [{low}, {high}]
    bear_fair_value: [{low or null}, {high or null}]
  # 追加更多模型...
# ── 所有 type 填写以下字段 ─────────────────────────────────

kill_criteria:
  - id: {snake_case_id}
    description: {一句话描述触发条件}
    status: pending                    # pending / triggered_bull / triggered_bear / expired
    check_at: {date}                   # 预计验证时间点

signposts:
  - date: {date}
    event: {事件描述}
    bull_signal: {多方信号}
    bear_signal: {空方信号}
    triggered: null                    # null=pending, "bull", "bear"

# 主题标签（用于跨 topic 相关性分组）
cluster_tags: [{tag1}, {tag2}]        # e.g. [ai-compute, china-defense]

# ── 可观测层字段（B2/B3/B4 · observability.md §4.2-4.4 · 合成收尾顺手落）──
# 把"质量判断的输入"机械化盖进 sidecar，让被动观测层读出来（零 LLM 复判）。
chain_links:                          # B2：6 环结构 + 交叉引用断言（被动断链探针 04.Q1 读）
  rings_present: [1, 2, 3, 4, 5, 6]   # 6 环 section 实际写齐了哪几环（缺哪环就别列）
  r4_anchors_r2: {true|false}         # ④核心分歧是否引用了②的隐含数
  r6_takes_r4_ev: {true|false}        # ⑥仓位是否接④的 EV
  r5_has_kill_signpost: {true|false}  # ⑤是否有 kill 触发 + signpost
honest_gaps:                          # B3：诚实缺口标记（04.Q3 读；确无缺口写 []，别省字段）
  - ring: {1-6}
    kind: {data-missing|training-estimate}
    note: {一句话：缺什么 / 为何只能估}
market_implied:                       # B4：②从现价反推的市场隐含关键变量（无则整块 null）
  metric: {snake_case_id}             # e.g. implied_rev_cagr_3y
  value: {number}
my_vs_market_delta:                   # B4：④我的判断 vs 市场隐含 的差（无则整块 null）
  metric: {snake_case_id}             # 须与 market_implied.metric 同指标（04.Q2 代理校验锚回②）
  my_value: {number}
  delta: {string}                     # e.g. "+7pct"
  direction: {long|short}
```

> **可观测层字段是 sanctioned schema 的一部分**（不算"自创字段"）。它们纯被动给诊断页用，不进 dashboard 决策视图、不设闸。`chain_links` 三个布尔 + `rings_present` 由被动探针机械判断链完整性；语义侧（是否*真*锚回命门）仍挂复核旗给人。详见 `prism/specs/observability.md` §4.2-4.4。

**写入命令：**

```bash
python3 -c "
from pathlib import Path
import yaml

content = '''
{上面填好的 yaml 内容}
'''
path = Path('prism/topics/{slug}/{variant}/outputs/07_decision_kit.yaml')
path.write_text(content, encoding='utf-8')
print('sidecar 写入完成')
"
```
