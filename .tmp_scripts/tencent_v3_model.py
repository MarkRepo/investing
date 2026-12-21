P0=359.2; k=90.8*0.8513; PF=9026
def val(ni,m,disc,nd,assoc=240): return ((ni-assoc)*m+PF*disc-nd)/k
D=dict(pb=.3,pm=.5,pu=.2,g=.1,bm=8,mu=14,mt=11,split=.5,um=18,nb=1850,nm=2280,nu=2590,dm=.7,pfr=1.0)
def parts(**o):
    p={**D,**o}; r=p['pfr']
    v=lambda ni,m,disc,nd: ((ni-240)*m+PF*r*disc-nd)/k
    B=v(p['nb'],p['bm'],.5,2000); M1=v(p['nm'],p['mu'],p['dm'],500); M2=v(p['nm'],p['mt'],p['dm'],500)
    U=v(p['nu'],p['um'],.85,0); G=v(2100,7,.5,500)
    M=p['split']*M1+(1-p['split'])*M2
    e=(1-p['g'])*(p['pb']*B+p['pm']*M+p['pu']*U+6)+p['g']*G
    return dict(B=B,M1=M1,M2=M2,M=M,U=U,G=G,EV=e)
def ev(**o): return parts(**o)['EV']
L=lambda e,mo=13: e/1.04**(mo/12)
ann=lambda e,mo=13: ((e/P0)**(12/mo)-1)*100
def show(n,e,mo=13): print(f'{n:34s} EV {e:6.1f} ann {ann(e,mo):5.1f}% line {L(e,mo):6.1f}')
if __name__=='__main__':
    x=parts(); print({kk:round(vv,1) for kk,vv in x.items()})
    show('v3 base',x['EV'])
    for n,o in [('bear 7x',dict(bm=7)),('bear 10x',dict(bm=10)),('geo 5',dict(g=.05)),('geo 15',dict(g=.15)),
                ('25/50/25',dict(pb=.25,pm=.5,pu=.25)),('40/45/15',dict(pb=.4,pm=.45,pu=.15)),
                ('depr100',dict(nm=2380)),('depr300',dict(nm=2180)),
                ('timewrong 30%',dict(split=.7)),('timewrong 70%',dict(split=.3)),
                ('old denom: 13x/17x',dict(mu=13,um=17)),('portfolio base 5zhe',dict(dm=.5)),
                ('r11: 11.9x/9.6x',dict(mu=0.807/0.068,mt=9.6)),('SBC: 12.0x',dict(mu=0.698/0.058)),
                ('portfolio -28%',dict(pfr=.72))]:
        show(n,ev(**o))
    need=P0*1.04**(13/12); lo,hi=8,25
    for _ in range(60):
        m=(lo+hi)/2; lo,hi=((m,hi) if ev(mu=m)<need else (lo,m))
    print('breakeven upper base mult',round(hi,2))
    lo,hi=0,1
    for _ in range(60):
        m=(lo+hi)/2; lo,hi=((m,hi) if ev(split=m)<need else (lo,m))
    print('breakeven on-time share',round(hi,3))
    print('--kills')
    show('k1',ev(pb=.45,pm=.4,pu=.15,nm=2200))
    show('k2 base all 11x',ev(mu=11))
    show('k1+k2',ev(pb=.45,pm=.4,pu=.15,nm=2200,mu=11))
    show('k6',ev(nm=2200))
    show('k7 timewrong 75%',ev(split=.25))
    show('k3 core+2%',ev(nm=2187))
    show('k9 portfolio -28%',ev(pfr=.72))
    t2=ev(pb=.25,pm=.55,pu=.2); show('t2',t2); print('  line 4m/7m',round(L(t2,4),1),round(L(t2,7),1))
    t3=ev(pb=.25,pm=.55,pu=.2,g=.05); show('t3',t3); print('  line 4m',round(L(t3,4),1))
    up=ev(pb=.2,pm=.5,pu=.3); show('up',up); show('up geo5',ev(pb=.2,pm=.5,pu=.3,g=.05))
    show('depr clarify 100',ev(nm=2380))
    e=x['EV']; print('strong',round(e*0.8,1),'reduce',round(up,1))
    print('k8', round((2435*7+PF*.5-137)/k,1),' bear-case 7x A′',round(parts(bm=7)['B'],1))
