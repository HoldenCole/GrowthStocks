"""Rough sum for NANO Nuclear (NNE). Run from the repo root: python3 companies/NNE/data/processed/rough_sum.py
All money in $M, shares in M. Inputs: rough_sum_inputs.csv, written before the first run. Horizon: 24 Dec 2026 to end of 2031."""
import sys
sys.path.insert(0,'shared/scripts')
from fair_multiple import look
PRICE,CASH,LIAB,SH=7.90,563.261,7.065,56.79
RATE,STOCKPAY,OTHER=0.12,12.0,35.0
RADNOSTIX=0.0                                   # its $9.0M still to pay sits inside the 2027 spending plan
RATIO=PRICE*SH/(CASH-LIAB)                      # what the market pays today for $1 of net cash
C={
 'A1 no permit or stopped':dict(burn=[30,110,60,40,35,30],adv=0,raise_=0,ry=3,sales=None),
 'A2 built late, no order':dict(burn=[30,140,150,160,130,90],adv=0,raise_=200,ry=3,sales=None),
 'B first orders':         dict(burn=[30,150,165,165,110,90],adv=50,raise_=400,ry=3,sales=120,g=(.35,.30),gm=.20,om=0),
 'C fleet':                dict(burn=[30,150,170,160,110,80],adv=200,raise_=700,ry=3,sales=500,g=(.50,.45),gm=.25,om=.05),
}
ODDS=(.18,.62,.14,.06)
def run(c,k=1.0,ratio=None,extra=0):
    ratio=RATIO if ratio is None else ratio
    px=PRICE
    for _ in range(800):
        path=[PRICE+(px-PRICE)*i/5 for i in range(6)]
        pay=sum(STOCKPAY/max(.2,p) for p in path[1:])
        new=c['raise_']/(.9*path[c['ry']]) if c['raise_'] else 0
        sh=SH+pay+new
        cash=CASH-LIAB-sum(c['burn'])-extra+c['adv']+c['raise_']
        if c['sales']: m=look(*c['g'],c['gm'],c['om'])['middle']*k; val=c['sales']*m+cash
        else: m=None; val=ratio*max(0,cash)+OTHER
        px=.5*px+.5*max(0,val/sh)
    return dict(px=px,sh=sh,pay=pay,new=new,sale_px=.9*path[c['ry']] if c['raise_'] else None,cash=cash,m=m,val=val,burn=sum(c['burn'])+extra)
def rng(odds,rate=None,ratio=None,years=5.0,extra=0):
    r=RATE if rate is None else rate
    f=lambda k:sum(o*run(c,k,ratio,extra)['px'] for o,c in zip(odds,C.values()))
    lo,mid,hi=(f(k)/(1+r)**years for k in(.75,1,1.5)); cap=f(1)/1.07**years
    return lo,mid,min(hi,cap),hi,cap
def p(n,o,**k): print(f'{n:44s}',[round(v,2) for v in rng(o,**k)])
if __name__=='__main__':
    print('ratio',round(RATIO,3),'net cash/share',round((CASH-LIAB)/SH,2),'gross',round(CASH/SH,2))
    for n,c in C.items():
        x=run(c); print(n,{k:(round(v,2) if v is not None else None) for k,v in x.items()},'today',round(x['px']/(1+RATE)**5,2))
    print('columns: low, middle, top used, 1.5x multiple, 7% test')
    p('base',ODDS)
    a1,a2,b,c=ODDS; ok=1-.10
    p('after permit, 30 Sep 2027',(.08/ok,a2/ok,b/ok,c/ok),years=4.25)
    p('after a year of delay, 31 Dec 2027',(.28,.58,.10,.04),years=4.0,extra=50)
    p('10% a year',ODDS,rate=.10); p('15% a year',ODDS,rate=.15)
    p('cash at full value in A1, A2',ODDS,ratio=1)
    p('C 12% (from A2)',(a1,a2-.06,b,.12)); p('C 3% (to A2)',(a1,a2+.03,b,.03))
    p('B 25%, C 15% (dated_us.md spirit)',(.18,.42,.25,.15))
    p('Illinois $100M dearer',ODDS,extra=100); p('Illinois $100M aid',ODDS,extra=-100)
    # cash left per share at each stage, planned spending, no share sales
    left=CASH-LIAB; sh=SH; print('30 Sep 2026',round(left,1),round(left/sh,2))
    for n,lo,mid,hi in (('Sep 2027',130,150,170),):
        s2=sh+STOCKPAY/PRICE; print(n,[(round(left-x,1),round((left-x)/s2,2)) for x in(lo,mid,hi)])
    c2=left-150; s=sh+STOCKPAY/PRICE
    for y,x in (('Sep 2028',160),('Sep 2029',165),('Sep 2030',120)):
        c2-=x; s+=STOCKPAY/PRICE; print(y,round(c2,1),round(c2/s,2))
    print('--- added after the first run')
    p('binding order signed (at once)',(.05,.35,.40,.20))
    p('stops spending more often: A1 40, A2 40',(.40,.40,.14,.06))
    p('C 17% (dated_us.md good odds)',(.18,.51,.14,.17))
    for tgt,i in (('middle',1),('top',2)):
        x=.06
        while rng((.18*(1-x-.14)/.80,.62*(1-x-.14)/.80,.14,x))[i]<PRICE and x<.6: x+=.005
        print('C odds needed for',tgt,'=',PRICE,round(x,3))
    import copy
    s=STOCKPAY; globals()['STOCKPAY']=s/4; p('stock pay a quarter in every case',ODDS); globals()['STOCKPAY']=s
    q=C['A2 built late, no order']; C['A2 built late, no order']=dict(q,burn=[30,140,150,60,40,30],raise_=0)
    p('A2 gives up in 2029, no share sale',ODDS); print('  A2 price then',round(run(C['A2 built late, no order'])['px'],2)); C['A2 built late, no order']=q
    p('others pay $200M of Illinois',ODDS,extra=-200)
    p('kind mix: A1 40, A2 28, B 20, C 12, $150M aid',(.40,.28,.20,.12),extra=-150)
    p('same mix, 10%, cash at full value',(.40,.28,.20,.12),rate=.10,ratio=1,extra=-150)
    # after a permit: the least good news that would put 7.90 at the top of the range
    print('stop and hand back at Sep 2027: $/share',round((CASH-LIAB-150)/(SH+STOCKPAY/PRICE),2))
    # ten times by end 2036: assumed 130M shares, 25%/20% growth, 25% gross and 12% operating margin
    m=look(.25,.20,.25,.12)['middle']; eq=79*130; print('10x: equity',eq,'multiple',round(m,2),'sales',round(eq/m),'units/yr at 7.5k,10k,15k per kW',[round(eq/m/(15*k)) for k in(7.5,10,15)])
    crf=.10/(1-1.10**-40); mwh=15*.92*8760
    print('crf',round(crf,4),'capital $/MWh',{k:round(k*15000*crf/mwh) for k in(6000,10000,20000,23333)},'fuel $/MWh at 0.9 t',{x:round(.9*x*1e6/(3*mwh)) for x in(14,30,62)})
