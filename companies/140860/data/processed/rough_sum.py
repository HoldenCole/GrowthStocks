"""Rough sum for Park Systems (140860). Run from the repo root: python3 companies/140860/data/processed/rough_sum.py
Money in KRW billion, shares in million, prices in KRW. Inputs written 26 Dec 2026 before the first run. Horizon: 24 Dec 2026 to end of 2031."""
import sys
sys.path.insert(0,'shared/scripts')
from fair_multiple import look
PRICE=162800; RATIO=0.95; RATE=.10
SH=6.959874+0.027                       # outstanding after treasury stock, plus options in the money (treasury method)
NET=83.269+36.0-82.327-6.816-1.797      # cash + bank deposits - borrowings - leases - unpaid purchase price, 30 Sept 2026
BOND,BOND31,STRIKE,WSH=100.0,120.0,267747,0.373486   # June 2026 perpetual bond; repayment sum by end of 2031; strike; new shares if used
TAX,WC,DA,CAPEX,DIV=.21,.45,.05,.05,3.5 # tax; working capital per extra won of sales; depreciation and ordinary plant spending as shares of sales; dividends a year
S9,OP9=154.352,18.373                   # nine months 2026, reported
C={ # sales and operating margin 2026..2031; growth in 2032; gross margin 2031; Uiwang building; share growth
 'Bad':   dict(s=[225,240,222,235,256,269],om=[.140,.12,.04,.07,.09,.10],g6=.04,gm=.65,bld=0, sg=1.20,odds=.35),
 'Middle':dict(s=[234,275,311,330,369,417],om=[.165,.19,.205,.19,.21,.22],g6=.12,gm=.66,bld=60,sg=1.05,odds=.45),
 'Good':  dict(s=[240,300,372,428,513,626],om=[.184,.23,.26,.25,.27,.28],g6=.18,gm=.68,bld=60,sg=1.05,odds=.20),
}
LAND,BUY,BACK=23.5,40.0,5.0             # Uiwang land still owed; bond money set aside for purchases; own-share buying to June 2027
def run(c,k=1.0,ratio=RATIO,mult=None):
    s,om=c['s'],c['om']
    free=0
    for i in range(6):
        part=1 if i else (s[0]-S9)/s[0]
        op=s[i]*om[i]-(OP9 if i==0 else 0)
        ds=s[i]-s[i-1] if i else 0
        free+=op*(1-TAX)+(DA-CAPEX)*s[i]*part-WC*ds-(DIV if i else 0)
    cash=NET+free-LAND-c['bld']-BUY-BACK
    g5=s[5]/s[4]-1
    r=look(g5,c['g6'],c['gm'],om[5],ratio); m=(mult or (r['bear'] if c is C['Bad'] or c.get('bad') else r['middle']))*k
    ev=s[5]*m
    base=SH*1.05
    px=PRICE; extra=SH*(c['sg']-1.05)
    for _ in range(400):
        def worth(sold):
            a=(ev+cash+sold-BOND31)/(base+extra)          # bond as debt
            b=(ev+cash+sold)/(base+extra+WSH)             # bond turned into shares
            return max(0,b if b*1000>STRIKE else a)*1000
        path=PRICE+(px-PRICE)*3/5
        sold=extra*min(.9*path,px)/1000
        px=.5*px+.5*worth(sold)
    return dict(px=px,now=px/(1+RATE)**5,m=m,ev=ev,free=free,cash=cash,sold=sold,sh=base+extra+(WSH if px>STRIKE else 0),g5=g5,as_shares=px>STRIKE)
def rng(odds=None,rate=RATE,C_=None,**kw):
    C_=C_ or C; odds=odds or [c['odds'] for c in C_.values()]
    f=lambda k:sum(o*run(c,k,**kw)['px'] for o,c in zip(odds,C_.values()))
    d=(1+rate)**5; lo,mid,hi,cap=f(.75)/d,f(1)/d,f(1.5)/d,f(1)/1.07**5
    return dict(low=round(lo),fair=round(mid),top=round(min(hi,cap)),hi=round(hi),cap=round(cap),px5=round(f(1)))
if __name__=='__main__':
    print('net cash',round(NET,1),'shares',round(SH,3))
    for n,c in C.items():
        x=run(c); print(n,{k:(round(v,3) if isinstance(v,float) else v) for k,v in x.items()},'x today',round(x['px']/PRICE,2))
    print('answer',rng())
    print('good Q4 and orders 25/45/30',rng([.25,.45,.30])); print('bad Q4 and orders 50/38/12',rng([.50,.38,.12]))
    print('AFM on the control list 55/35/10',rng([.55,.35,.10])); print('quick sum odds 30/45/25',rng([.30,.45,.25]))
    print('12%',rng(rate=.12)); print('9%',rng(rate=.09)); print('no industry ratio',rng(ratio=1.0))
    # added after the first run: checks only, no input above was changed
    import copy
    def alt(n,**kw):
        d=copy.deepcopy(C); d[n].update(kw); 
        if n=='Bad': d[n]['bad']=1
        d['Bad']['bad']=1
        return d
    lt=lambda **kw:rng(C_=alt(kw.pop('n'),**kw))
    print('middle sales -10% from 2028',lt(n='Middle',s=[234,275,280,297,332,375]))
    print('middle margin 18%',lt(n='Middle',om=[.165,.17,.18,.17,.18,.18]))
    print('middle margin 25%',lt(n='Middle',om=[.165,.20,.22,.22,.24,.25]))
    print('bad: China to zero, 200B sales, 4% margin',lt(n='Bad',s=[225,215,180,185,192,200],om=[.14,.05,-.03,.0,.03,.04]),'x',round(run(alt('Bad',s=[225,215,180,185,192,200],om=[.14,.05,-.03,.0,.03,.04])['Bad'])['px']))
    PE=22.3 # middle forward P/E of the seven peers, 26 Dec 2026
    for tag,pe in (('peer P/E 22.3',22.3),('P/E 28',28.0)):
        def m_(c,f=1.0): return pe*f*c['s'][5]*(1+c['g6'])*c['om'][5]*(1-TAX)/c['s'][5]
        def tot(k): return sum(c['odds']*run(c,k,mult=m_(c,.8 if n=='Bad' else 1))['px'] for n,c in C.items())
        d=1.1**5; print(tag,[(n,round(run(c,mult=m_(c,.8 if n=='Bad' else 1))['px'])) for n,c in C.items()],'low/fair/top',round(tot(.75)/d),round(tot(1)/d),round(min(tot(1.5)/d,tot(1)/1.07**5)))
    for n,c in C.items():
        x=run(c); ni=c['s'][5]*(1+c['g6'])*c['om'][5]*(1-TAX); print(n,'2031 OP',round(c['s'][5]*c['om'][5],1),'P/E on 2032 earnings',round((x['px']*x['sh']/1000)/ni,1),'2025-31 growth',round((c['s'][5]/205.613)**(1/6)-1,3))
    f=[run(c)['now'] for c in C.values()]
    b=(PRICE-(.45*f[1]+.20*f[2])/.65)/(f[0]-(.45*f[1]+.20*f[2])/.65); print('bad odds at which fair value = price',round(b,3))
    # ten years, good case only: sales +12% a year 2032 to 2036, 30% margin, 8% growth after
    s36=626*1.18*1.12**4; m36=look(.10,.08,.68,.30,RATIO)['middle']; cf=sum(626*1.18*1.12**i*.29*.79 - .45*(626*1.18*1.12**i-(626*1.18*1.12**(i-1) if i else 626)) for i in range(5))
    p=(s36*m36+192+cf)/(SH*1.05*1.05+WSH); print('good case 2036: sales',round(s36),'multiple',round(m36,2),'cash',round(192+cf),'price',round(p*1000),'x',round(p*1000/PRICE,1))
    need=(10*PRICE/1000*(SH*1.05*1.05+WSH)-192-cf)/m36; print('sales needed for ten times by 2036',round(need),'KRWbn = $M',round(need/1.3354),'growth a year from 2025',round((need/205.613)**(1/11)-1,3))
    print('QY market 2031 $M',round(508.69*1.1123**6),'2036',round(508.69*1.1123**11),'share 2025',round(205.613/1449.8/508.69*1000,3),{n:round(c['s'][5]/1.3354/(508.69*1.1123**6),2) for n,c in C.items()})
    b_=[43.673,51.921,61.225,63.633]; nx=[144.806,175.060,205.613,234]; print('opening backlog / next year sales',[round(a/z,3) for a,z in zip(b_,nx)])
