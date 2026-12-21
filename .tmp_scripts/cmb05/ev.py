P0=41.99; B0=47.24; D26=2.05; SH=252.2; PERP=65
def eps(ni): return (ni-PERP)/SH
def scen(ni27, ni28, pay, pb):
    e27,e28=eps(ni27),eps(ni28)
    b27=B0+e27*(1-pay); b=b27+e28*(1-pay)*11/12
    div=D26+pay*e27
    v=pb*b+div
    return dict(e27=round(e27,2),e28=round(e28,2),bvps=round(b,2),div=round(div,2),exitp=round(pb*b,2),val=round(v,2),ret=v/P0-1)
S={'Bull':(1660,1770,.35),'Base':(1607,1688,.35),'Bear':(1440,1420,.35),'Tail':(1294,1250,.30)}
def run(pbs,probs,show=True):
    out={k:scen(*S[k],pbs[k]) for k in S}
    ev=sum(probs[k]*out[k]['ret'] for k in S); val=sum(probs[k]*out[k]['val'] for k in S)
    if show:
        for k in S: print(k,probs[k],pbs[k],out[k],f"{out[k]['ret']*100:.1f}%")
    ann=(1+ev)**.5-1
    print(f"EV={ev*100:.1f}% ann={ann*100:.2f}% wval={val:.2f}")
    wb=sum(probs[k]*out[k]['bvps'] for k in S); wd=sum(probs[k]*out[k]['div'] for k in S); wpb=sum(probs[k]*pbs[k] for k in S)
    print(f"wBVPS={wb:.2f} wDiv={wd:.2f} wPB={wpb:.3f} breakevenPB={(P0*1.04**2-wd)/wb:.3f}")
    return val,ev
pbs={'Bull':1.00,'Base':0.82,'Bear':0.70,'Tail':0.55}
pr={'Bull':.15,'Base':.45,'Bear':.30,'Tail':.10}
print('== v2 main'); val,ev=run(pbs,pr)
for p in [38,40,41.99,44,46]:
    print(p, f"ann={((val/p)**.5-1)*100:.1f}%")
print('rule line', val/1.04**2)
print('== base exit PB sensitivity')
for pb in [0.75,0.78,0.80,0.82,0.85,0.90]:
    r=scen(*S['Base'],pb); print(pb, f"{r['ret']*100:.1f}% ann {((1+r['ret'])**.5-1)*100:.1f}%")
print('== all PB at 2026 low-ish: base0.75')
run({'Bull':0.90,'Base':0.75,'Bear':0.65,'Tail':0.55},pr)
print('== K-CREDIT trigger: Bull5 Base40 Bear45 Tail10')
run(pbs,{'Bull':.05,'Base':.40,'Bear':.45,'Tail':.10},False)
print('== K-RETAIL trigger: Bull5 Base35 Bear40 Tail20')
run(pbs,{'Bull':.05,'Base':.35,'Bear':.40,'Tail':.20},False)
print('== K-NIM trigger: Bull10 Base40 Bear40 Tail10')
run(pbs,{'Bull':.10,'Base':.40,'Bear':.40,'Tail':.10},False)
print('== K-VAL: PB<=0.78 + one bear signal -> base PB 0.75, probs Bull10 Base40 Bear40 Tail10')
run({'Bull':1.00,'Base':0.75,'Bear':0.65,'Tail':0.55},{'Bull':.10,'Base':.40,'Bear':.40,'Tail':.10},False)
print('== upgrade: Bull25 Base50 Bear20 Tail5')
run(pbs,{'Bull':.25,'Base':.50,'Bear':.20,'Tail':.05},False)
