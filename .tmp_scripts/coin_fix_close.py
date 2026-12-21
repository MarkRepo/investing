import io
p='prism/topics/us-coinbase/opus4.8/outputs/c_investment_case.md'
t=open(p,encoding='utf-8').read()
t=t.replace('### 实时行情（2026-12-15 收盘；yfinance 当日限流，COIN 收盘由多源交叉：Yahoo 前收 $94.69、−4.64% → ≈$90.30，3:22pm 报 $90.65 与之吻合；**收盘价二手核，yfinance 恢复后须复核**）',
'### 实时行情（2026-12-15 收盘；yfinance 当日限流，但本地 dashboard 行情库（source=db）同一交易日收盘 = **$90.30**，与 Yahoo 前收 $94.69 × −4.64% 完全吻合 → **收盘价已双源确认**）',1)
open(p,'w',encoding='utf-8').write(t)
q='prism/topics/us-coinbase/opus4.8/outputs/07_decision_kit.yaml'
s=open(q,encoding='utf-8').read()
s=s.replace('收盘价二手核(Yahoo 前收 $94.69、-4.64%)。','收盘价双源确认(本地行情库 $90.30 = Yahoo 前收 $94.69×-4.64%)。',1)
open(q,'w',encoding='utf-8').write(s)
r='prism/topics/us-coinbase/opus4.8/topic.yaml'
u=open(r,encoding='utf-8').read().replace('（本轮 Yahoo 前收 $94.69、-4.64% ≈ $90.30，二手）','（已用本地行情库 source=db 双源确认 $90.30）',1)
open(r,'w',encoding='utf-8').write(u)
print('ok')
