
---

## 2026-08-06 批评者评审完成（verdict=request-rewrite）

**来源**：Workflow 05-critic-review，独立多方 subagent（干净上下文对抗式、押相反方向=做多）+ Step 6.5 web-search 三角验证

**关键信息**：
- 反方致命一击=NBM 长约把 SanDisk 从商品周期股重构成有 $93.9B 收入 floor 的类订阅可见度生意，直击作者"正常化 EPS $35-50"这个 EV −20% 的地基。
- Step 6.5 web 补入外部承重数字：Bernstein 测算即便 ASP 崩到 $0.11/GB、60% 覆盖，FY2030 EPS 仍 $214；Morningstar 说覆盖仅 ~1/3、$1,000 目标、cyclical-not-structural；街道均值目标 $1,659 > 现价 $1,260。
- case 完全漏掉 HBF（NAND+HBM、SK海力士 MoU、OCP 标准化）这一潜在结构性变量；且"ASP+248% 出货持平=纯涨价"未拆分 mix-shift（数据中心占比 12%→38%）。
- 反方"consensus 双标"指控被证伪：FY2029 −51% 是 30 家广泛 consensus（非单源），但出年仅 1 家覆盖属薄尾。

**对已有判断的影响**：
- 支持了：诚实度高——命门空心处（NBM floor GM 未披露）本就被 case 标为唯一承重空心命门、EV 反复标"中枢"，弱点没蒸发。
- 新增了：Bernstein floor 测算 / Morningstar 覆盖框架 / HBF / consensus 离散四组外部承重证据（本轮入库）。
- 调整了：承重定价锚需重写——区分"下行谷底 EPS"与"穿越周期正常化 EPS"，谷底数×中枢倍数系统性低估公允价值。

**当前判断更新**：
verdict=request-rewrite，c_investment_case 标 stale 待重写。方向（回避/偏空 at $1,260）不一定翻案（Morningstar 同判 cyclical、$1,000 目标），但 EV −20% 的数字地基需用新证据重校，很可能上修（EV 变没那么负）。重写前 EV −20% 视为中枢下沿而非结论。

---

## 2026-08-07 04 重写完成（05-critic request-rewrite 续跑）

**来源**：Workflow 05→04 本对话内续跑，吸收独立多方 + web 三角验证证据

**关键信息**：
- 立场上修：**回避/趋卖（EV −20%）→ 中性/持有（EV ≈ 0%，band −12%~+8%）**。方向仍偏谨慎（cyclical-not-structural，与 Morningstar 同侧），但不再是做空/回避。
- 正常化 EPS 中枢 $35-50 → **$65-85**（纠正"谷底数当中枢"方法论错误 + 计入 NBM 托底）。
- Bear FV $400 → **$720**（不再假设 2029 重演 GM −12%，锚可信空头 Morningstar $1,000）；Base $850 → $1,150。
- 新增 HBF（NAND+HBM/SK海力士 MoU/OCP）、mix-shift 拆解、Bernstein floor 测算、Morningstar 1/3 覆盖、consensus 多源三角验证。
- 命门1 重定义为"NBM 覆盖比例(1/3 vs 60%)×floor 单位经济"，capped 踢 07-drilldown。

**产出更新**：c_investment_case v2 / 00_primer v2 / 07_decision_kit v2 / thesis_v2 / decomposition_v1(capped)。

**当前判断更新**：现价 $1,260 大致公允，不建仓不做空；$850 以下试探、$700 以下较好赔率、$550 深度恐慌重仓。命门1（NBM 覆盖）披露前 EV ~0% 视为 band 中枢。

---

## 2026-11-23 拆股 + 重估 → case v3（观望；拆后框 强力≤$58(事件闸门)/标准$58-77/观望$77-84）

**来源**：用户报「拆股后 buy 区间异常」→ 本对话 web 重估（FQ1 FY27 财报/slides、TrendForce 11/19、拆股 8-K、一致预期）+ 独立 chain-critic

**关键信息**：
- **8:1 拆股**，11/19 收盘后生效，11/20 起拆后交易（收 $79.24 = 拆前 $634）。v2 sidecar 还是拆前框（强力≤550），dashboard 用拆后价比较，误判成「强力买入 −86%」。
- **kill 触发（已在 v3 吸收，并从 sidecar 换成新 kill）**：`nbm_coverage_thick_upgrade` → **triggered_bull**（一手披露 FY27 ~1/2、FY28 ~2/3 bits 锁定，floor 最低合同额 $93.9B，floor 价下毛利 ~80%，担保 $16.5B）；`nbm_coverage_thin_downgrade` → expired。
- **偏空新证据**：TrendForce 把合约价转跌提前到 1Q27（0~−5%），2Q27 起全品类下行；spot 跌超 20%；2027 bit 供给 +25-30%。`nand_contract_price_rollover` 目前只是预测，没有兑现，仍为 pending。
- FQ1 营收 $11.03B，毛利 85.1%，FQ2 指引 EPS 拆后 ~$7.0；高位回购均价拆后约 $195（毁值已兑现）。

**对已有判断的影响**：
- 估值主模型从「正常化 EPS × 倍数」改成「EPS 路径 DCF + 终值回到周期中枢」，因为合同有期限。概率加权价值 **$84**（区间 84-94），EV +6%，2 年年化 +2.8%，低于 4% 门槛 → **观望**。
- critic 修正：终值毛利、折现率 11%→12%、下行期 FCF 转换率、概率（Bull 20→15，Super 10→15）、强力档改成事件闸门。critic 说的「多扣 Q1」被驳回（初稿已经扣掉）。E 从 $127 修正到 $84。
- 贴共识版（FY28 用一致预期 $35.9）：E $94，标准上沿 $86.5。**结论取决于信 TrendForce 还是信卖方。**

**下一个检查点**：2027-01 下旬 FQ2 财报（RPO ≥ $80B？NBM 修订？FQ3 毛利指引 ≥75%？）
