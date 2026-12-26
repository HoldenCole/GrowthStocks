"""Rough sum for NuScale (SMR). Run from the repo root: python3 companies/SMR/data/processed/rough_sum.py
All money in $M, shares in M. Inputs were written before the first run. Horizon: 24 Dec 2026 to end of 2031."""
import sys
sys.path.insert(0,'shared/scripts')
from fair_multiple import look
PRICE,CASH,LIAB,SH=3.03,1864.1,39.0,439.2      # LIAB = total liabilities 45.6 less lease liability 6.6
RATE,STOCKPAY=0.12,24.0                         # stock pay a year
MC2=lambda y:16.44*1.05**(y-2025)               # per module, 35% step
MC3=lambda y:23.49*1.05**(y-2025)               # per module, 50% step
RATIO=PRICE*SH/CASH                             # what the market pays for $1 of its cash today
C={
 'A1 no contract':      dict(burn=[47,200,190,130,90,70],fees=0,adv=0,raise_=0,ry=3,sales=None),
 'A2 contract, no order':dict(burn=[47,210,230,220,170,120],fees=48*MC2(2027),adv=0,raise_=300,ry=3,sales=None),
 'B first plant':       dict(burn=[47,210,220,210,190,170],fees=24*MC2(2028)+12*MC3(2030),adv=300,raise_=400,ry=3,sales=350,g=(.35,.30),gm=.25,om=0),
 'C wide program':      dict(burn=[47,210,220,190,130,100],fees=48*MC2(2027)+24*MC2(2028)+48*MC3(2029),adv=48*MC3(2029)+300,raise_=800,ry=2,sales=1900,g=(.40,.35),gm=.30,om=.12),
}
def run(c,k=1.0,ratio=None):
    ratio=RATIO if ratio is None else ratio
    px=PRICE
    for _ in range(500):
        path=[PRICE+(px-PRICE)*i/5 for i in range(6)]
        pay=sum(STOCKPAY/max(.2,p) for p in path[1:])
        new=c['raise_']/(.9*path[c['ry']]) if c['raise_'] else 0
        sh=SH+pay+new
        cash=CASH-LIAB-sum(c['burn'])-c['fees']+c['adv']+c['raise_']
        if c['sales']: m=look(*c['g'],c['gm'],c['om'])['middle']*k; val=c['sales']*m+cash
        else: m=None; val=ratio*cash
        px=.5*px+.5*max(0,val/sh)
    return dict(px=px,sh=sh,pay=pay,new=new,cash=cash,m=m,val=val,burn=sum(c['burn']),now=px/(1+RATE)**5)
def rng(odds,rate=None,ratio=None,show=False):
    r=RATE if rate is None else rate
    f=lambda k:sum(o*run(c,k,ratio)['px'] for o,c in zip(odds,C.values()))
    lo,mid,hi=(f(k)/(1+r)**5 for k in(.75,1,1.5)); cap=f(1)/1.07**5
    return lo,mid,min(hi,cap),hi,cap
if __name__=='__main__':
    print('ratio',round(RATIO,3))
    for n,c in C.items():
        x=run(c); print(n,{k:(round(v,2) if v is not None else None) for k,v in x.items()},'fees',round(c['fees']))
    T={'mine .60/.18/.14/.08':(.60,.18,.14,.08),'signed today, terms as now 0/.45/.35/.20':(0,.45,.35,.20),
       'famous.md odds .45 split .35/.20':(.35,.10,.35,.20)}
    for n,o in T.items(): print(n,[round(v,2) for v in rng(o)])
    o=T['mine .60/.18/.14/.08']
    print('10%',[round(v,2) for v in rng(o,.10)]); print('15%',[round(v,2) for v in rng(o,.15)])
    print('cash at full',[round(v,2) for v in rng(o,ratio=1)])
    print('good 16% (from A1)',[round(v,2) for v in rng((.52,.18,.14,.16))]); print('good 4%',[round(v,2) for v in rng((.64,.18,.14,.04))])
    fee={k:dict(v) for k,v in C.items()}
    b=C.copy()
    # contract signed but the 35% step is moved to the module order (no fee unless ordered)
    C['A2 contract, no order']=dict(C['A2 contract, no order'],fees=0,raise_=0)
    print('signed, 35% step deferred to order',[round(v,2) for v in rng(T['signed today, terms as now 0/.45/.35/.20'])],'A2 px',round(run(C['A2 contract, no order'])['px'],2))
    A=CASH-LIAB-169.8
    for t,v in (('cash',CASH),('less liabilities and commitments',A),('less 48 MC2',A-48*MC2(2027)),('less 72 MC2',A-72*MC2(2027)),('less 72 MC2+MC3',A-72*(MC2(2027)+MC3(2027)))): print(t,round(v,1),round(v/SH,2))
