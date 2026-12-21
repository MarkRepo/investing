FX=6.7; OZ=31.1035; SH=265.9; K=0.93; CONV=0.58; FIX=60
def gp(g,c,gt,cut,gc,cc,oth):
    gp_g=(gt-6)*1e6*(g*FX/OZ-gc)/1e8*K     # 扣 ~6t 权益法金(Porgera/招金/海域)
    gp_c=(cut-14)*1e4*(c*6.5-cc)/1e8*K     # 扣卡莫阿权益 ~14万t(联营, 进投资收益)
    return gp_g,gp_c,oth
S={'极熊':(2600,8500,103,110,310,28500,180,1.03,0.60),
   '熊':(3000,9500,105,112,315,29000,220,1.04,0.70),
   '基':(3600,12000,112,118,325,30000,280,1.06,0.80),
   '现价不变':(3630,12270,112,118,325,30000,280,1.06,0.80),
   '牛':(4300,13500,118,122,340,31000,340,1.08,0.90)}
PE=11; P=24.90
res={}
for k,(g,c,gt,cut,gc,cc,oth,gr,div) in S.items():
    a,b,o=gp(g,c,gt,cut,gc,cc,oth); tot=a+b+o
    ni27=CONV*tot-FIX; ni28=ni27*gr; eps28=ni28/SH; v=eps28*PE+div
    res[k]=v
    print(f"{k}: 金GP {a:.0f} 铜GP {b:.0f} 其他 {o} 合计 {tot:.0f} | 2027E归母 {ni27:.0f} EPS {ni27/SH:.2f} | 2028E归母 {ni28:.0f} EPS {eps28:.2f} | ×{PE}={eps28*PE:.1f} +息{div} = ¥{v:.1f} ({(v/P-1)*100:+.0f}%)")
pr={'极熊':.10,'熊':.25,'基':.45,'牛':.20}
ev=sum(pr[k]*res[k] for k in pr); r=ev/P-1
print(f"EV ¥{ev:.2f} 13个月回报 {r*100:.1f}% 年化 {((1+r)**(12/13)-1)*100:.1f}%")
# sensitivities per share value
dg=21.5*0+ (100*FX/OZ)*(112-6)*1e6/1e8*K*CONV*1.06/SH*PE
dc=(1000*6.5)*(118-14)*1e4/1e8*K*CONV*1.06/SH*PE
print(f"每$100金 → 每股值 ¥{dg:.2f}; 每$1000铜 → ¥{dc:.2f}")
print("2027E归母 每$100金 %.1f亿, 每$1000铜 %.1f亿"%((100*FX/OZ)*(106)*1e6/1e8*K*CONV,(6500)*104e4/1e8*K*CONV))
# reverse: price -> implied gold at Cu 12000 for zero 13m return
need=(P-0.8)/PE*SH/1.06; gp_need=(need+FIX)/CONV
a,b,o=gp(3600,12000,112,118,325,30000,280)
dg_gp=(100*FX/OZ)*106*1e6/1e8*K
print(f"零回报隐含: 2027E归母 {need:.0f}亿, 需GP {gp_need:.0f}; 铜$12000下隐含金 ${3600+(gp_need-(a+b+o))/dg_gp*100:.0f}")
for tgt in [0.043,0.10,0.15]:
    print(f"年化{tgt*100:.1f}%所需买价: ¥{ev/((1+tgt)**(13/12)):.2f}")
# BVPS
print('BVPS 9月末', 2124.7/SH)
