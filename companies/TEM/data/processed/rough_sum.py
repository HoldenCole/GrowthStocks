"""Rough sum for Tempus AI (TEM). $ millions, shares in millions. Inputs written before the first run, 26 December 2026.
Run: python3 companies/TEM/data/processed/rough_sum.py   (from the repository root)"""
import sys
sys.path.insert(0,'shared/scripts')
from fair_multiple import look
PRICE,RATE,YEARS,RATIO=66.57,0.10,5,1.12
YRS=[2026,2027,2028,2029,2030,2031,2032]
# full count: 182.40 outstanding 29 Oct + 14.45 for Personalis (I) + 7.87 Tempus units + 1.26 Personalis units + 2.77 options (half of 5.53, strikes missing)
SHARES0=182.40+14.45+7.87+1.26+2.77
NETDEBT_X=1886-1210-690          # Google note 176 + Ares 500, less about 690 of cash after closing. Converts are handled apart.
CONV=[(750,84.19,8.91),(460,69.26,6.64)]   # principal, conversion price, shares
C={
'Bear':dict(odds=.30,
  tests=[348],tg=[.14,.10,.08,.06,.05,.04],asp=[1875,2000,1980,1960,1940,1920,1900],
  mrd=[100,110,125,150,175,200,220],her=[436],hg=[.02]*6,data=[426],dg=[.12,.10,.08,.07,.06,.05],
  oth=[70,75,80,83,87,90,93],gm=.61,om=-.01,fcf=[-130,-60,0,50,100],raise_=400,xpay=[190,170,150,140,130],pathos=0,record=0),
'Base':dict(odds=.47,
  tests=[348],tg=[.17,.14,.12,.10,.09,.08],asp=[1875,2060,2180,2310,2330,2350,2370],
  mrd=[100,125,185,260,330,410,510],her=[436],hg=[.07]*5+[.06],data=[426],dg=[.22,.19,.17,.15,.14,.12],
  oth=[70,82,95,107,118,130,142],gm=.66,om=.08,fcf=[-60,40,140,250,360],raise_=0,xpay=[210,215,220,230,240],pathos=165,record=0),
'Bull':dict(odds=.23,
  tests=[348],tg=[.22,.19,.16,.14,.12,.10],asp=[1875,2080,2450,2650,2700,2750,2800],
  mrd=[100,135,220,340,490,660,860],her=[436],hg=[.10]*5+[.08],data=[426],dg=[.29,.27,.24,.22,.20,.18],
  oth=[70,90,112,135,158,180,200],gm=.69,om=.17,fcf=[-20,180,380,580,800],raise_=0,xpay=[220,235,250,265,280],pathos=330,record=0)}
MIN_SHARE_GROWTH={'Bear':1.30,'Base':1.25,'Bull':1.20}
def grow(a,g):
    a=list(a)
    for x in g: a.append(a[-1]*(1+x))
    return a
def lines(c):
    t=grow(c['tests'],c['tg']); onc=[a*b/1000 for a,b in zip(t,c['asp'])]
    h=grow(c['her'],c['hg']); d=grow(c['data'],c['dg'])
    return t,onc,c['mrd'],h,d,c['oth'],[sum(x) for x in zip(onc,c['mrd'],h,d,c['oth'])]
def case(name,k=1.0,show=False,rate=RATE,**over):
    c=dict(C[name],**over); t,onc,m,h,d,o,s=lines(c)
    g5,g6=s[5]/s[4]-1,s[6]/s[5]-1
    r=look(g5,g6,c['gm'],c['om'],RATIO); mult=r['bear'] if name=='Bear' else r['middle']
    ev=s[5]*mult*k; cash=-NETDEBT_X+sum(c['fcf'])+c['raise_']+c['pathos']
    px=PRICE
    for _ in range(400):                                    # price path needs the answer, so solve by repeating
        path=[PRICE+(px-PRICE)*(i+.5)/5 for i in range(5)]
        pay=sum(x/p for x,p in zip(c['xpay'],path))
        sold=c['raise_']/(.9*path[3]) if c['raise_'] else 0
        n=SHARES0+pay+sold
        extra=max(0,MIN_SHARE_GROWTH[name]*SHARES0-n)      # record match, sold at the lower of the path and the case's own worth
        own=[px/1.1**(4.5-i) for i in range(5)]
        extra_cash=extra*sum(min(a,b) for a,b in zip(path,own))/5
        debt=0;cs=0
        for p,cp,sh in CONV:
            if px>cp: cs+=sh
            else: debt+=p
        new=(ev+cash+extra_cash-debt)/(n+extra+cs)
        px=(px+new)/2
    if show:
        print(f"\n{name}  odds {c['odds']:.0%}")
        print('year            ',*[f'{y:>7}' for y in YRS])
        for l,v in [('CGP tests, 000',t),('price, $',c['asp']),('profiling',onc),('relapse + PSNL',m),('hereditary',h),('data',d),('other tests',o),('sales',s)]:
            print(f'{l:<16}',*[f'{x:7.0f}' for x in v])
        print('growth                  ',*[f'{s[i+1]/s[i]-1:7.1%}' for i in range(6)])
        print(f"five-year growth {(s[5]/s[0])**.2-1:.1%}; GM {c['gm']:.0%}; op margin {c['om']:.0%}; multiple {mult:.2f}; business {ev:,.0f}")
        print(f"cash less loans before converts {cash:,.0f}; converts as debt {debt}; stock-pay shares {pay:.1f}; sold {sold:.1f}; record shares {extra:.1f} bring {extra_cash:,.0f}; convert shares {cs:.1f}; total {n+extra+cs:.1f} ({(n+extra+cs)/SHARES0:.2f}x)")
        print(f"price 2031 {px:.2f} ({px/PRICE:.2f}x); value today {px/(1+rate)**5:.2f}")
    return px,s
def allc(k=1.0,rate=RATE,odds=None,over={},show=False):
    p={n:case(n,k,show,rate,**over.get(n,{}))[0] for n in C}
    w={n:(odds or {m:C[m]['odds'] for m in C})[n] for n in C}
    px5=sum(w[n]*p[n] for n in C); return px5/(1+rate)**5,px5,p
def zone(**kw):
    kw={a:b for a,b in kw.items() if a!='show'}
    v,px5,_=allc(**kw); lo=allc(k=.75,**kw)[0]; hi=allc(k=1.5,**kw)[0]; alt=px5/1.07**5
    return lo,v,min(hi,alt),hi,alt
if __name__=='__main__':
    allc(show=True)
    lo,v,top,hi,alt=zone(); print(f'\nfull count {SHARES0:.2f}; value at price {SHARES0*PRICE:,.0f}')
    print(f'RANGE {lo:.2f} / {v:.2f} / {top:.2f}   (1.5x multiples {hi:.2f}; 7% a year {alt:.2f}); price vs top {PRICE/top-1:+.0%}')
