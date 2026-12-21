exec(open('.tmp_scripts/zj_ev3.py').read().split('for lab,pr in')[0])
# 赤峰 15t 金：模型隐含归母~ CONV/0.74(=税后) ；实际 25.85%。按 (1-25%税)×(1-0.2585)漏损
def chifeng_leak(g,gc,t=15):
    gp=t*1e6*(g*FX/OZ-gc)/1e8*K
    model_attr=CONV*gp; true_attr=0.75*0.2585*gp; return model_attr-true_attr
for k,v in PATH.items(): print(k, '赤峰多计归母 %.0f 亿'%chifeng_leak(v[0],v[4]))
PATH2={k:v for k,v in PATH.items()}
def val2(k,pe):
    g,c,gt,cut,gc,cc,oth,gr=PATH[k]; n=n27(g,c,gt,cut,gc,cc,oth)-chifeng_leak(g,gc); return n*gr/SH*pe+DIV_LOCK+0.14*n/SH
for pe in (8.7,9.3,9.65,9.7):
    e=sum(PA[k]*val2(k,pe) for k in PATH); a=(e/P)**(12/13)-1
    print(f'赤峰修正 exit {pe}: EV ¥{e:.2f} 年化 {a:+.1%} 4%线 ¥{e/1.04**(13/12):.2f} 15%线 ¥{e/1.15**(13/12):.2f}')
# 现货中心（金 3611 / 铜 12037）同样赤峰修正
def evs(dg,dc,pe):
    tot=0
    for k in PATH:
        g,c,gt,cut,gc,cc,oth,gr=PATH[k]; g+=dg; c+=dc
        n=n27(g,c,gt,cut,gc,cc,oth)-chifeng_leak(g,gc); tot+=PA[k]*(n*gr/SH*pe+DIV_LOCK+0.14*n/SH)
    return tot
e=evs(3611-3710,12037-12400,9.65); print(f'现货中心+赤峰 9.65x: ¥{e:.2f} 年化 {(e/P)**(12/13)-1:+.1%}')
peers=[8.5,10.8,12.1,14.8,7.9,7.6]; import statistics; print('peer median',statistics.median(peers))
