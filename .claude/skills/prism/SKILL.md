---
name: prism
description: LLM 驱动的投资研究系统。触发词：研究 X / prism / 开始研究 / 研究主题 / 推进研究 / 更新产出 / 查看研究进度 / 雷达 / 雷达月扫 / 行业筛选 / 帮我找行业。用于对行业、竞技场、公司开展结构化投资研究，产出决策链 case + 配套 sidecar，可在 /prism 查看。
allowed-tools: Bash Read Write
---

# Prism — 投资研究系统

## 触发场景与路由

| 用户说 | 执行 |
|--------|------|
| 「研究 X」/ 「开始研究 X」 | 读 `prism/workflows/00-research-topic.md`。**先查重**：定好 slug 后跑 `list_variants('{slug}')`，非空（已存在变体）则走 00 Step 3 意图分叉（续做/新变体复用/另起 slug），勿默认盲建 |
| 「prism 推进 {slug}」/ 「继续研究 {slug}」 | 读 `topic.yaml` 判断当前 stage，跳转对应 workflow。**stage→文件映射**：`01-roadmap`/`01-roadmap-pending`/`01-roadmap-reopen`/`02-gather-materials` 均读 `01-gather.md`（收料主线，原 01+02 合并，02 已退休）；`03-extracting`→`03-extract-findings.md`；`04-*`→按 type 读 `04-synthesize/` 路径；`05-critic-review`→`05-critic-review.md` |
| 「生成产出 {output}」/ 「更新 {slug} 的 {output}」 | primer → 见下行 `00-primer.md`；其余产出已并入单份决策链 case，按 `topic.type` 读对应路径文档（同「合成」行），由 `_shared.md` 增量重写判定（`list_affected_outputs`）只重写受影响的环/产出。**不再有 01-08/09/10 逐产出步骤文件** |
| 「合成 {slug}」/「生成产出 {slug}」 | 按 `topic.type` 读决策链路径文档（替代 _shared+01-08）：company → `04-synthesize/_case_chain.md` + `_type_company.md`；industry → `_case_chain.md` + `_type_industry.md`；arena → `_case_chain.md` + `_type_arena.md`；macro → `04-synthesize/_macro_regime.md`（横切宏观层：primer 读本 + m_regime_read 三体制活读数 + transmission_map 传导地图）。三类都是"理解先行 + 6 环决策链"，funnel 的环⑥ 折入旧 09/10 选拔 |
| 「生成入门 {slug}」/「primer {slug}」/「补 primer」 | 读 `prism/workflows/04-synthesize/00-primer.md`；**全类型统一 primer-first**——原材料 findings+thesis_v0+K#（+按 type 的财务/亲属产出），不依赖 01-08/thesis_v1。primer 由各路径 Step 2 在 case 之前调用 |
| 「评审 {slug}」 | 读 `prism/workflows/05-critic-review.md` |
| 「监控 {slug}」 | 读 `prism/workflows/06-daily-monitor.md` |
| 「深挖 {slug} 的 {问题}」 | 读 `prism/workflows/07-drilldown.md` |
| 「关联 {slug}」/「relink {slug}」 | 跑 `topic.suggest_relatives('{slug}','{variant}')` 出机械候选（geo/cluster_tags/ticker 跨 sidecar/slug-token 加权打分），把候选完整贴对话→**LLM 判读谁是真父/子**→调 `topic.set_parent('{slug}','{variant}', parent_slug)` 确认。可随时重跑（双向、顺序无关）。建链后合成路径 Step 1 亲属 hook 自动复用亲属成稿产出 |
| 「查看 {slug} 进度」 | 直接读 `topic.yaml` 输出当前状态表格 |
| 「prism 雷达」/「雷达周扫」 | 读 `prism/workflows/08-radar.md`，跑周扫 Step 1→3（驱动力→封印→状态机推进） |
| 「雷达月扫」/「行业筛选」/「帮我找行业」 | 读 `prism/workflows/08-radar.md`，跑月扫 Step 1→5（含全宇宙漏斗打分 + 立项建议） |
| 「雷达加扫 {事件}」 | 读 `prism/workflows/08-radar.md`，Step 1 只扫该事件 → Step 3 |
| 「雷达立项 {行业}」 | 读 `prism/workflows/08-radar.md` Step 5（须用户确认后才 create_topic） |

## Prism Root

所有 topic 数据在 `prism/topics/{slug}/`：
- `topic.yaml` — 主状态文件
- `manifest.yaml` — 资料清单
- `outputs/` — 决策链产出：00_primer 领域入门 + 按 type 的单份 case（company `c_investment_case` / industry `i_industry_case` / arena `a_arena_case` / macro `m_regime_read`）+ sidecar yaml（company `07_decision_kit` / industry `09_industry_to_arenas` / arena `10_peer_matrix` / macro `transmission_map`）+ `_prism_reading_guide`（`thesis_v{N}` / `decomposition_v{N}` 在 `{variant}/` 根下）

## Python Scripts（仅用于 CRUD，零 LLM 调用）

```bash
# 创建 topic（variant 以 model_registry 规范名为准，如 'opus4.8'；旧别名 'claude-opus-4-8' 会被自动归一）
python3 -c "from prism.scripts.topic import create_topic; create_topic('slug', '显示名', 'industry', '研究问题', 'CN', 'deep', 'opus4.8')"

# 读 topic
python3 -c "from prism.scripts.topic import read_topic; import json; print(json.dumps(read_topic('slug', 'opus4.8'), ensure_ascii=False, indent=2))"  # read_topic(slug, variant)：variant 必填，缺则 TypeError

# 更新阶段
python3 -c "from prism.scripts.topic import set_stage; set_stage('slug', '02-gather-materials')"

# 更新产出状态
python3 -c "from prism.scripts.topic import set_output_status; set_output_status('slug', '00_primer', 'fresh', 'variant', version=1)"  # variant 必填 positional

# 更新 next_actions
python3 -c "from prism.scripts.topic import set_next_actions; set_next_actions('slug', ['下一步内容'])"

# 更新 user_todos
python3 -c "from prism.scripts.topic import set_user_todos; set_user_todos('slug', ['用户待办'])"

# 创建 manifest
python3 -c "from prism.scripts.manifest import create_manifest; create_manifest('slug')"

# 添加资料
python3 -c "from prism.scripts.manifest import add_material; add_material('slug', 'filename.md', 'sell-side-note')"

# 标记已处理
python3 -c "from prism.scripts.manifest import mark_processed; mark_processed('slug', 'mat-abc123')"
```

## 关键规则

1. **所有 LLM 推断在对话里做** — Python 脚本只做文件读写
2. **每步结束后更新 topic.yaml** — 用脚本写 stage / next_actions / user_todos
3. **产出写入 `prism/topics/{slug}/outputs/{key}.md`**，然后调脚本更新状态
4. **Web 自动反映最新状态** — 无需手动刷新配置
5. **资料只在 topic 层**：用户手放进 `prism/topics/{slug}/inbox/`；脚本自动下载的年报/财报落 `prism/topics/{slug}/materials/`（已无全局 inbox）。`register_inbox_materials` **两个目录都扫**，`fetch_report_prism` 还会自登记 manifest——元数据登记后由 02/03 处理
6. **去锚定（硬规则 · 对所有带价格的 topic 生效：company / industry / arena）**——任何「合成 / 重评 / 更新」：**先冻结信息输入（写死 `data_freshness` 截止日，只用该日前事实改参数）→ 独立复算估值与价位 → 最后才读现价**。现价只许出现在环④ EV 与环⑥ 档位，**不许进模型参数**（增速 / 倍数 / 利润 / 概率 / K#）。环② 必写「去锚定四件套」，缺一不得进入 05 评审：① 二乘二归因（只换现价 / 只换输入）② `现价 ÷ base` 比值时间序列 ③ 翻转点倍数网格（敏感性必跨过动作门槛）+ 门槛价写成绝对价（离现价 <3% 标「刀尖」）④ 冻结输入反事实（输入冻在上一版、只换新价的 EV）。上一版买入框/阶梯若被改，必须写明「改框理由：输入变了，不是价格变了」。细则见 `prism/workflows/04-synthesize/_case_chain.md` §1.5；05 评审专查、坐实锚定不得 `approve`。
