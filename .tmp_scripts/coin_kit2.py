p='prism/topics/us-coinbase/opus4.8/outputs/07_decision_kit.yaml'
t=open(p,encoding='utf-8').read()
old=t[t.index('market_implied:'):t.index('  +8.7%,盈亏平衡 ~$111。')+len('  +8.7%,盈亏平衡 ~$111。')]
new='''market_implied:
  metric: normalized_midcycle_operating_net_income_usd_bn
  value: 1.58
my_vs_market_delta:
  metric: normalized_midcycle_operating_net_income_usd_bn
  my_value: 1.4
  delta: '-11%'
  direction: below
  note: 同口径(扣金融资产 $3.36B、13x)市场隐含正常化净利 ~$1.58B(14x 口径 ~$1.47B);我 $1.4B,低约 11%(v8 时低 17%,
    分歧在收窄)。现价 $90.30 低于 base ~10%、与模型 A 最简式($89.9)持平;EV +8.4%,盈亏平衡 ~$98。'''
t=t.replace(old,new,1)
open(p,'w',encoding='utf-8').write(t)
import yaml; d=yaml.safe_load(t); print(d['market_implied'], d['my_vs_market_delta']['delta'])
