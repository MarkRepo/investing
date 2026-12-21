# v2 模型：情景 = 远期中心 + 宏观路径相对冲击；金铜不再完全正相关
FX=6.7; OZ=31.1035; SH=265.9; K=0.93; CONV=0.58; FIX=60; P=24.90
G0,C0=3710,12400      # 2027 均价远期：COMEX 金 G27-Z27 均 ~$3,710；LME 3M $12,289(11-30)+小幅升水
DIV_LOCK=0.56         # 2026 年度末期(2027 年中派)：2026 归母~745亿×35%−中期111亿 ≈150亿
CF_T,CF_ATTR=15,0.75*0.2585   # 赤峰约15t金(训练估计)，归母=税后75%×持股25.85%
def n27(g,c,gt,cut,gc,cc,oth):
    a=(gt-6)*1e6*(g*FX/OZ-gc)/1e8*K; b=(cut-14)*1e4*(c*6.5-cc)/1e8*K
    cf=CF_T*1e6*(g*FX/OZ-gc)/1e8*K          # 赤峰金毛利
    return CONV*(a+b+oth)-FIX-(CONV-CF_ATTR)*cf   # 0.58 系数在赤峰并表前校准，扣回多计归母
#        金    铜    金t  铜万t 金本 铜本  其他 增长
PATH={'双杀深熊':(2670, 8700,103,110,310,28500,180,1.02),
      '鹰派紧缩':(3080,12200,105,116,315,29500,230,1.03),
      '衰退'    :(3900, 9800,112,114,325,29000,200,1.03),
      '基(远期)':(3710,12400,112,118,325,30000,280,1.05),
      '牛'      :(4450,15000,118,122,340,31000,340,1.07)}
PA={'双杀深熊':.08,'鹰派紧缩':.20,'衰退':.12,'基(远期)':.35,'牛':.25}   # 层A：市场居中
PB={'双杀深熊':.10,'鹰派紧缩':.28,'衰退':.12,'基(远期)':.30,'牛':.20}   # 层B：宏观v5 overlay
base_n27=n27(*PATH['基(远期)'][:7]); CUR=P/(base_n27/SH); EXIT=9.65   # 同业前瞻PE中位(Barrick8.5/NEM10.8/FCX12.1/AEM14.8/洛钼7.9/江铜7.6)
print(f'今日A股同口径前瞻PE {CUR:.2f}x；H股 {21.51/(base_n27/SH):.2f}x；退出锚固定 {EXIT}x')
print(f'基(远期) 2027E {base_n27:.0f}亿 EPS {base_n27/SH:.3f}')
def val(k,pe=None,dg=0,dc=0):
    g,c,*r=PATH[k]; n=n27(g+dg,c+dc,*r[:5]); gr=r[5]
    return n*gr/SH*(pe or EXIT)+DIV_LOCK+0.14*n/SH, n
def ev(pr,pe=None,dg=0,dc=0):
    e=sum(pr[k]*val(k,pe,dg,dc)[0] for k in PATH); return e,(e/P)**(12/13)-1
for lab,pr in (('A 市场居中',PA),('B 宏观overlay',PB)):
    wg=sum(pr[k]*PATH[k][0] for k in PATH); wc=sum(pr[k]*PATH[k][1] for k in PATH)
    print(f'\n== {lab}: 加权金 ${wg:.0f} ({wg/G0-1:+.1%} vs 远期) 铜 ${wc:.0f} ({wc/C0-1:+.1%})')
    for k in PATH:
        v,n=val(k); print(f'  {k}: p={pr[k]:.0%} 2027E {n:.0f}亿 每股值 ¥{v:.1f} ({v/P-1:+.0%})')
    for pe in (8.7,9.0,9.3,EXIT,10.07,11.0):
        e,a=ev(pr,pe); print(f'  exit {pe:.1f}x: EV ¥{e:.2f} 年化 {a:+.1%}  4%线 ¥{e/1.04**(13/12):.2f}  15%线 ¥{e/1.15**(13/12):.2f}')
# 联动系数
e0=ev(PA)[0]; print(f'\n联动: 金+$100 → ¥{ev(PA,dg=100)[0]-e0:.2f}；铜+$1000 → ¥{ev(PA,dc=1000)[0]-e0:.2f}')
# 盈亏平衡：层A下 年化0% / 4% 需要远期金平移多少
import math
for h in (0.0,0.04):
    tgt=P*(1+h)**(13/12); lo,hi=-1500,1500
    for _ in range(60):
        m=(lo+hi)/2; (lo,hi)=(m,hi) if ev(PA,dg=m)[0]<tgt else (lo,m)
    print(f'层A 年化{h:.0%} 所需金价中心 ${G0+m:.0f}（远期 {m:+.0f}）')

# 股价不变性检验：固定锚下框不随股价漂移
# 循环检验：固定锚下 EV 不随股价变、回报随股价变
for p in (20,24.9,30):
    e=ev(PA)[0]; print(f'股价¥{p}: 层A EV ¥{e:.2f} 年化 {(e/p)**(12/13)-1:+.1%}')
for pe in (8.7,9.0,9.3,9.65):
    print(f'exit {pe}: 4%线 ¥{ev(PA,pe)[0]/1.04**(13/12):.2f}  0%线 ¥{ev(PA,pe)[0]:.2f}')

# 现货中心（5日均 金3611/铜12037）敏感性
e=ev(PA,dg=3611-3710,dc=12037-12400)[0]; print(f'现货中心: EV ¥{e:.2f} 年化 {(e/P)**(12/13)-1:+.1%}')
# 增长系数-0.01
import copy
P0=copy.deepcopy(PATH)
for k in PATH: PATH[k]=PATH[k][:7]+(PATH[k][7]-0.01,)
e=ev(PA)[0]; print(f'增长-0.01: EV ¥{e:.2f} 年化 {(e/P)**(12/13)-1:+.1%}')
PATH.update(P0)
# 隐含退出倍数
lo,hi=7,13
for _ in range(60):
    m=(lo+hi)/2; (lo,hi)=(m,hi) if ev(PA,m)[0]<P*1.04**(13/12) else (lo,m)
print(f'4%门槛隐含退出倍数 {m:.2f}x')
lo,hi=7,13
for _ in range(60):
    m=(lo+hi)/2; (lo,hi)=(m,hi) if ev(PA,m)[0]<P else (lo,m)
print(f'0%隐含退出倍数 {m:.2f}x')
# 强力买入线对应前瞻PE
print('强买线/基准EPS27 =', round(ev(PA)[0]/1.15**(13/12)/(base_n27/SH),2))
