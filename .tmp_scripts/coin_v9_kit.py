p='/Users/mark/investing/prism/topics/us-coinbase/opus4.8/outputs/07_decision_kit.yaml'
t=open(p,encoding='utf-8').read()
t=t.replace("""generated: '2026-11-25T00:00:00Z'
data_freshness: '2026-11-24'""","""generated: '2026-12-16T00:00:00Z'
data_freshness: '2026-12-15'""",1)
t=t.replace("""buy_box:
  strong_buy_max: 88
  accumulate_min: 88
  accumulate_max: 102
  hold_min: 102
  hold_max: 165
  current_price: 102.35
  price_as_of: '2026-11-24'""","""buy_box:
  strong_buy_max: 77
  accumulate_min: 77
  accumulate_max: 84
  hold_min: 84
  hold_max: 100
  current_price: 90.3
  price_as_of: '2026-12-15'""",1)
i=t.index("  note: 'v8 重算"); j=t.index("position_framework:")
t=t[:i]+"""  note: 'v9 重算(先复算后看价):fed 12-09 加息至 4.00-4.25% + 2027 点阵 4.6%(再2次) + Warsh 不兜底 → 倍数 14x→13x(唯一主观下调)、
    桥 $5.82B→$5.61B(自持币按 BTC ~$44k 重估);正常化经营净利维持 $1.4B(Q4 管理层口径偏好但无一手上修证据)。三模型 base
    $96/$113/$120→$90/$105/$109,中枢 $110→~$100($90-110);概率加权 $111→$97.9。现价 $90.30 EV +8.4%(24月年化 4.1%、18月
    5.6%),与 v8 的 +8.7% 几乎相同但现金利率已升到 4.00-4.25% → 维持 1% 试探、不加仓。价格虽下穿 v8 的 $95/$88 加仓梯,
    但 base 同步下移,加仓梯改 $84/$77/$70。若倍数保持 14x 则 base ~$109、主力线 ~$89,现价仍高于主力线。现框:≤$77 强买/
    $77-84 主力吸纳/84-100 薄边+1%试探/100-150 持有/≥155 减仓。收盘价二手核(Yahoo 前收 $94.69、-4.64%)。'
"""+t[j:]
t=t.replace("""  position_tier: 试探
  sizing_rationale: base ~$110、概率加权 $111、EV +8.7% 刚过现金门槛;beta 3.35 与加密敞口合并计风险预算。现价建 1%
    试探,主力等 ≤$95-100(EV +17%),强买 ≤$88(EV +27%)。公司 9-30 仍有 $2.0B 回购授权、本季在买,构成边际支撑但不构成估值证明。
  initial_max_pct: 1
  full_max_pct: 5
  add_ladder_prices:
  - 95
  - 88
  - 80""","""  position_tier: 试探
  sizing_rationale: base ~$100、概率加权 $97.9、EV +8.4%;24 月口径年化 4.1% 与现金 4.00-4.25% 平手、18 月 5.6% 才过线 →
    只够 1% 试探,已有仓位持有不加。主力线随 base 下移到 ≤$84(EV +17%),强买 ≤$77(EV +27%)。beta 3.4 与组合其他加密/高 beta
    敞口合并计风险预算。回购授权剩 ~$2.0B、本季在买,但回购额 2 月才披露。
  initial_max_pct: 1
  full_max_pct: 5
  add_ladder_prices:
  - 84
  - 77
  - 70""",1)
t=t.replace("""  base_fair_value:
  - 96
  - 96""","""  base_fair_value:
  - 90
  - 90""",1)
t=t.replace("label: SOTP 经营 PE 14x($1.4B) + 资产负债表全桥($5.82B)(主模型)","label: SOTP 经营 PE 13x($1.4B) + 资产负债表全桥($5.61B)(主模型)",1)
t=t.replace("""  bull_fair_value:
  - 185
  - 185""","""  bull_fair_value:
  - 177
  - 177""",1)
t=t.replace("""  bear_fair_value:
  - 55
  - 55
- name: ev_ebitda_blended_plus_bridge""","""  bear_fair_value:
  - 52
  - 52
- name: ev_ebitda_blended_plus_bridge""",1)
t=t.replace("label: EV/EBITDA 混合 12.5x(经营EBITDA $2.1B) + 金融资产桥$3.57B(净现金2.12+自持币0.93+战略股权0.52)","label: EV/EBITDA 混合 11.6x(经营EBITDA $2.1B) + 金融资产桥$3.36B(净现金2.12+自持币0.75+战略股权0.49)",1)
t=t.replace("""  bull_fair_value:
  - 238
  - 238""","""  bull_fair_value:
  - 225
  - 225""",1)
t=t.replace("""  base_fair_value:
  - 113
  - 113""","""  base_fair_value:
  - 105
  - 105""",1)
t=t.replace("""  bear_fair_value:
  - 53
  - 53""","""  bear_fair_value:
  - 50
  - 50""",1)
t=t.replace("label: P/S 同业横截面(base 5.5x × 收入 $5.8B)","label: P/S 同业横截面(base 5.0x × 收入 $5.8B)",1)
t=t.replace("""  bull_fair_value:
  - 272
  - 272""","""  bull_fair_value:
  - 257
  - 257""",1)
t=t.replace("""  base_fair_value:
  - 120
  - 120""","""  base_fair_value:
  - 109
  - 109""",1)
t=t.replace("""  bear_fair_value:
  - 72
  - 72""","""  bear_fair_value:
  - 67
  - 67""",1)
# k2 status wording + k3
t=t.replace("description: 【偏多】OCC 10-21 终稿删第三方奖励推定","description: 【有争议·v9 由偏多改】OCC 10-21 终稿删第三方奖励推定",1)
t=t.replace("或民主党版法案把分销方返奖并入禁令","；Fed 拟议『间接付息推定』未撤,Coinbase 11-30 致函请求确认分销商奖励合法、ABA 要求保留并扩到分销商；或民主党版法案把分销方返奖并入禁令",1)
t=t.replace("user_todos:","""user_todos:""",1)
open(p,'w',encoding='utf-8').write(t)
print('fffd' if '�' in t else 'ok')
