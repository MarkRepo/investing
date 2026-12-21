FX=6.7; OZ=31.1035; SH=265.9; K=0.93; CONV=0.58; FIX=60; P=24.90
def val(g,c,gt,cut,gc,cc,oth,gr,div,PE=10.3):
    a=(gt-6)*1e6*(g*FX/OZ-gc)/1e8*K; b=(cut-14)*1e4*(c*6.5-cc)/1e8*K
    n27=CONV*(a+b+oth)-FIX; return n27*gr/SH*PE+div, n27
S={'极熊':[2600,8500,103,110,310,28500,180,1.03,0.60],'熊':[3000,9500,105,112,315,29000,220,1.04,0.70],
   '基':[3600,12000,112,118,325,30000,280,1.06,0.80],'牛':[4300,13500,118,122,340,31000,340,1.08,0.90]}
pr={'极熊':.10,'熊':.25,'基':.45,'牛':.20}
def ev(dg=0,dc=0,PE=10.3,ddiv=0,S=S,pr=pr):
    e=sum(pr[k]*val(v[0]+dg,v[1]+dc,*v[2:8],v[8]+ddiv,PE=PE)[0] for k,v in S.items()); a=(e/P)**(12/13)-1
    return e,a
pg=sum(pr[k]*S[k][0] for k in pr); pc=sum(pr[k]*S[k][1] for k in pr)
print(f'pw gold {pg} copper {pc}')
print('spot EPS27', val(3630,12270,112,118,325,30000,280,1.06,0.8)[1]/SH, '→ 10.3x = P/EPS27 =', P/(val(3630,12270,112,118,325,30000,280,1.06,0.8)[1]/SH))
for lab,dg,dc in [('原',0,0),('现货中心',3630-pg,12270-pc)]:
    for PE in (10.3,11.0,12.0):
        e,a=ev(dg,dc,PE); print(f'{lab} PE{PE}: EV ¥{e:.2f} 年化 {a*100:+.1f}%  4%框≤¥{e/1.04**(13/12):.2f} 15%框≤¥{e/1.15**(13/12):.2f}')
print('--- 远期中心（2027 均价近似：金 $3,710 / 铜 5.70$/lb≈$12,570/t COMEX） ---')
for PE in (10.3,):
    for ddiv in (0,0.25):
        e,a=ev(3710-pg,12570-pc,PE,ddiv); print(f'fwd PE{PE} div+{ddiv}: EV ¥{e:.2f} 年化 {a*100:+.1f}% 4%框≤¥{e/1.04**(13/12):.2f}')
e,a=ev(0,0,10.3,0.25); print(f'原情景 仅分红+0.25: EV ¥{e:.2f} 年化 {a*100:+.1f}%')
