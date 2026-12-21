SH=23.238; MC=4641; H=1.0816
def ttm(y28,y27): g=y28/y27-1; return y28*(1+g)**-0.25, g
sc={}
# A unchanged
a,ga=ttm(98.98,68.45); sc['A']=(a,80)
# B: 2027 rev 310 x21.5%, 2028 390 x22%
b27=310*.215; b28=390*.22; b,gb=ttm(b28,b27); sc['B']=(b,70)
# C: 2026 rev 219.6 -> 2027 x1.33 =292 x18.5%, 2028 x1.22 x19.5%
r27=219.6*1.33; r28=r27*1.22; c27=r27*.185; c28=r28*.195; c,gc=ttm(c28,c27); sc['C']=(c,65)
d,gd=ttm(38,35); sc['D']=(d,45)
print('B',b27,b28,gb,b); print('C rev',r27,r28,'np',c27,c28,gc,c); print('A',a,ga,'D',d)
val={k:t*m/SH for k,(t,m) in sc.items()}
print({k:round(v,1) for k,v in val.items()})
def E(p,v=val): return sum(p[i]*v[k] for i,k in enumerate('ABCD'))
P={'base':(.15,.2,.45,.2),'Dheavy':(.10,.2,.45,.25),'worse':(.10,.15,.45,.30),'Azero':(0,.2,.6,.2),'C2A':(.2,.2,.4,.2),'C2D':(.15,.2,.4,.25),
   'Kup':(.3,.3,.3,.1),'KB':(.10,.35,.40,.15),'Kq4':(.05,.15,.45,.35),'Kq4worse':(.05,.10,.45,.40)}
for n,p in P.items(): e=E(p); print(n,round(e,1),'ret',round((e/199.70-1)*100,1),'thr',round(e/H,1))
# implied 2028 at 65x/90x/45x using C factor
fc=c/c28
for m in (90,65,45):
    for r in (1.0816,1.21): print('impl',m,r,round(MC*r/m/fc,1))
print('mult needed on my C TTM', MC*H/c)
# multiple sens for C
for m in (55,65,75,85,92,100,110):
    v=dict(val); v['C']=c*m/SH; e=E(P['base'],v); print('C',m,round(v['C'],1),round(e,1),round((e/199.7-1)*100,1),round(e/H,1))
# flip
lo,hi=65,150
while hi-lo>.01:
    mid=(lo+hi)/2; v=dict(val); v['C']=c*mid/SH
    if E(P['base'],v)/H>199.70: hi=mid
    else: lo=mid
print('flip C mult',hi)
for k,m2 in (('A',95),('A',65),('B',85),('B',55)):
    v=dict(val); v[k]=sc[k][0]*m2/SH; e=E(P['base'],v); print(k,m2,round(e,1),round(e/H,1))
v=dict(val); v['A']=sc['A'][0]*95/SH; v['C']=c*75/SH; e=E(P['base'],v); print('A95C75',round(e,1),round(e/H,1))
# sens table rows
for t in (37,50,round(c,1),round(b,1),90):
    print(t,[round(t*m/SH) for m in (45,55,65,75,85,100)])
print('need216', [round(216*SH/t,1) for t in (c,b,a)])
# H model
pe27=MC/c27; g27=c27/37-1; print('H pe27',pe27,'g',g27,'peg',pe27/(g27*100))
for peg in (1.2,1.5): print('fair',peg*g27*100, peg*g27*100*c27/SH)
# buy box checks
print('145 worse ret', E(P['worse'])/145-1, '160 C only', val['C']/160-1)
for px in (165,170): print(px,'C only',val['C']/px-1,'Dheavy',E(P['Dheavy'])/px-1)
print('>230 ret',E(P['base'])/230-1)
print('KB Dheavy', E((.10,.35,.35,.20))/H, E((.05,.35,.40,.20))/H)
print('ladder', [ (px, E(P['base'])/px-1) for px in (163,150,135)])
print('A share of E', .15*val['A']+.2*val['B'])
print('--- margin sens')
for m28 in (.195,.21,.22,.23):
    m27=.185+(m28-.195)
    c27m=r27*m27; c28m=r28*m28; cm,_=ttm(c28m,c27m)
    for mult in (65,75):
        v=dict(val); v['C']=cm*mult/SH; e=E(P['base'],v); print(m28,mult,round(v['C'],1),round(e,1),round((e/199.7-1)*100,1),round(e/H,1))
