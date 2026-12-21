FX=6.7; OZ=31.1035; SH=265.9; K=0.93; CONV=0.58; FIX=60; P=24.90
def gp(g,c,gt,cut,gc,cc,oth):
    return (gt-6)*1e6*(g*FX/OZ-gc)/1e8*K, (cut-14)*1e4*(c*6.5-cc)/1e8*K, oth
S={'极熊':(2600,8500,103,110,310,28500,180,1.03,0.60),'熊':(3000,9500,105,112,315,29000,220,1.04,0.70),
   '基':(3600,12000,112,118,325,30000,280,1.06,0.80),'现货':(3630,12270,112,118,325,30000,280,1.06,0.80),
   '牛':(4300,13500,118,122,340,31000,340,1.08,0.90)}
pr={'极熊':.10,'熊':.25,'基':.45,'牛':.20}
for PE in (10.3,11.0):
    res={}
    print(f'--- exit {PE}x ---')
    for k,(g,c,gt,cut,gc,cc,oth,gr,div) in S.items():
        a,b,o=gp(g,c,gt,cut,gc,cc,oth); tot=a+b+o; n27=CONV*tot-FIX; n28=n27*gr; e28=n28/SH; v=e28*PE+div; res[k]=v
        print(f'{k}: GP {a:.0f}+{b:.0f}+{o}={tot:.0f} 27E {n27:.0f} 28E {n28:.0f} EPS28 {e28:.2f} → ¥{v:.1f} ({(v/P-1)*100:+.0f}%)')
    ev=sum(pr[k]*res[k] for k in pr); r=ev/P-1; ann=(1+r)**(12/13)-1
    print(f'EV ¥{ev:.2f} 13m {r*100:+.1f}% ann {ann*100:+.1f}%  buy@4.3%≤¥{ev/1.043**(13/12):.2f}  @15%≤¥{ev/1.15**(13/12):.2f}')
# implied gold at Cu 12000 for required annual return h, exit 10.3
base=gp(3600,12000,112,118,325,30000,280); dg=(100*FX/OZ)*106*1e6/1e8*K
for PE in (10.3,11.0):
  for h in (0.0,0.04,0.09):
    tgt=P*(1+h)**(13/12); need=(tgt-0.8)/PE*SH/1.06; gpn=(need+FIX)/CONV
    print(f'exit {PE}x hurdle {h*100:.0f}%: implied gold ${3600+(gpn-sum(base))/dg*100:.0f}')
print('pw gold', .1*2600+.25*3000+.45*3600+.2*4300)
print('fwd→TTM 10.3x:', 10.3*2.51/2.37)
