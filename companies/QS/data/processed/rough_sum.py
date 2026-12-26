#!/usr/bin/env python3
"""QuantumScape rough sum. USD million unless noted. Run: python3 rough_sum.py  (from any folder)
Inputs marked J are judgments; the others have a source in ../research.md. Valued at 1 January 2027.
Year-five sales are too early to judge a licence that starts about 2030 to 2031, so the middle and good cases are priced on 2036 sales
with the project's formula (shared/scripts/fair_multiple.py) and brought back ten years."""
import copy,csv,sys
from pathlib import Path
H=Path(__file__).resolve();sys.path.insert(0,str(H.parents[4]/'shared/scripts'))
from fair_multiple import look
Y=list(range(2027,2037));PRICE=2.58;RATE=.13
# opening position
CASH=819.8-57-12+0          # 30 Sep 2026 cash, less one quarter of operating use (57, last three quarters 55 to 60) and of plant spending (12, inside the 27 to 37 guide); PowerCo payments are paused
LEASE=29.2                  # finance lease, 30 Sep 2026
SHARES=622.059+29.183+10.755+1.0+3.35   # both classes 14 Oct 2026, unvested RSUs and PSUs, options after the treasury method (J), awards to officers in Nov and Dec 2026
FLOOR=200;DISC=.10;YIELD=.035           # J, guide, J
RATIO=.50                   # industry ratio of eleven battery makers, reused from AMPX
WINDUP=60                   # J: leases 65 less subleases, site clean-up 28.6 booked, staff
CASES={
 'A1 fades':dict(p=.40,floor=-1e9,end=2029,ev=120,cost=[250,180,90],capex=[30,10,5],bill=[20,15,10],pay=[50,30,15],gwh=[0]*3,roy=[0]*3,own=[0]*3,price=[0]*3,gm=[0]*3,prepay={}),
 'A2 small niche':dict(p=.28,end=2031,ev=400,cost=[250,220,150,110,90],capex=[50,80,25,15,15],bill=[25,30,30,25,25],pay=[50,40,25,20,15],gwh=[0,0,0,0,.3],roy=[5]*5,own=[0,0,.02,.05,.08],price=[400]*5,gm=[0,0,-.3,0,.10],prepay={2030:65}),
 'B middle':dict(p=.21,end=2036,cost=[250,235,200,185,180,180,185,190,195,200],capex=[55,85,35,25,30,40,40,40,40,40],bill=[30,40,50,55,60,60,55,50,45,40],pay=[55,55,55,55,55,60,60,60,60,60],
   gwh=[0,0,0,0,1,4,10,20,32,45,58],roy=[6.0]*11,own=[0,0,.03,.07,.10,.20,.35,.50,.65,.80,.95],price=[400,400,400,390,370,350,330,310,295,280,270],gm=[0,0,-.2,.05,.12,.16,.18,.20,.21,.22,.22],prepay={2029:130},da=40),
 'C good':dict(p=.11,end=2036,cost=[255,265,270,280,295,315,335,350,365,380],capex=[60,90,60,80,80,80,80,80,80,80],bill=[40,60,75,80,80,75,70,60,55,50],pay=[60,65,70,75,80,85,90,95,100,100],
   gwh=[0,0,0,2,8,22,48,82,120,165,210],roy=[8.0]*11,own=[0,.01,.06,.10,.30,.60,.95,1.3,1.65,2.0,2.35],price=[400,400,400,390,370,350,330,310,295,280,270],gm=[0,-.3,0,.10,.16,.20,.22,.24,.25,.25,.25],prepay={2028:130},da=60,floor=400),
}
IDEA=dict(p=.015,gwh=400,roy=8,other=1000,margin=.55,mult=18,shares=900,cash=1000)   # J: the ceramic separator becomes a standard part of premium cells by 2036
def run(c,r=RATE,m=1.0,price=PRICE,ratio=RATIO,disc=DISC):
    n=c['end']-2026;T=c['end'];rows=[];credit=0
    roy=[a*b for a,b in zip(c['gwh'],c['roy'])];own=[a*b for a,b in zip(c['own'],c['price'])];ops=[]
    for i in range(n):
        y=Y[i];pre=c['prepay'].get(y,0);credit+=pre;used=min(credit,roy[i]);credit-=used
        sales=roy[i]+own[i]+c['bill'][i];cashp=sales-own[i]*(1-c['gm'][i])-c['cost'][i]
        ops.append((y,c['gwh'][i],roy[i],own[i],c['bill'][i],sales,cashp,cashp-used+pre-c['capex'][i]))
    mult=op=None
    if T==2036:
        s=ops[-1][5];g5=s/ops[-2][5]-1;g6=(roy[10]+own[10]+c['bill'][-1])/s-1;gmx=(roy[9]*.98+own[9]*c['gm'][9]+c['bill'][-1]*.3)/s
        op=(ops[-1][6]-c['da']-c['pay'][-1])/s;mult=look(g5,g6,gmx,op,ratio)['middle'];ev=mult*s*m
    else: ev=c['ev']*m
    v=price
    for _ in range(500):
        end=v*(1+r)**n                                   # share worth at the end of the case
        p5=end/(1+r)**(n-5) if n>5 else end;N=min(n,5)   # market learns over five years, or by the end of a short case
        cash=CASH;sh=SHARES;out=[]
        for i,o in enumerate(ops):
            px=price+(p5-price)*(i+1)/N if i<N else p5*(1+r)**(i-4);px=max(px,.10)
            sh+=c['pay'][i]/px;cash+=o[7]+YIELD*max(cash,0);raised=0
            f=c.get('floor',FLOOR)
            if cash<f: raised=f-cash;sh+=raised/(px*(1-disc));cash=f
            out.append(o+(raised,cash,sh,px))
        w=max(ev+cash-(WINDUP if T==2029 else 0)-LEASE*max(0,1-n/8),0)/sh;nv=w/(1+r)**n
        if abs(nv-v)<1e-7: break
        v=.6*v+.4*nv
    return dict(v=v,end=w,p5=v*(1+r)**5,rows=out,ev=ev,mult=mult,op=op,sh=sh,raised=sum(x[8] for x in out))
def idea(r=RATE): return ((IDEA['gwh']*IDEA['roy']+IDEA['other'])*IDEA['margin']*IDEA['mult']+IDEA['cash'])/IDEA['shares']/(1+r)**10
def total(cs=CASES,odds=None,ip=None,**k):
    ip=IDEA['p'] if ip is None else ip;o=odds or [c['p'] for c in cs.values()]
    return (1-ip)*sum(a*run(c,**k)['v'] for a,c in zip(o,cs.values()))/sum(o)+ip*idea(k.get('r',RATE))
def zone(cs=CASES,odds=None,ip=None,**k):
    a,b,c=[total(cs,odds,ip,m=m,**k) for m in(.75,1,1.5)];return a,b,min(c,b*((1+k.get('r',RATE))/1.07)**5),c
def mod(**ch):
    cs=copy.deepcopy(CASES)
    for k,f in ch.items():
        for c in cs.values(): c[k]={a:b*f for a,b in c[k].items()} if isinstance(c[k],dict) else [x*f for x in c[k]]
    return cs
if __name__=='__main__':
    print('cash %.1f shares %.1f'%(CASH,SHARES));out=[]
    for n,c in CASES.items():
        z=run(c);print('%-15s p%.2f today %.2f (low %.2f high %.2f) end %.2f p5 %.2f ev %.0f mult %s op %s shares %.0f raised %.0f'%(n,c['p'],z['v'],run(c,m=.75)['v'],run(c,m=1.5)['v'],z['end'],z['p5'],z['ev'],z['mult'] and round(z['mult'],2),z['op'] and round(z['op'],3),z['sh'],z['raised']))
        for x in z['rows']: print('  ',x[0],' '.join('%.1f'%q if abs(q)>=10 else '%.2f'%q for q in x[1:]));out.append([n]+[round(q,2) for q in x])
    with open(H.parent/'rough_sum.csv','w',newline='') as h: w=csv.writer(h);w.writerow('case,year,licensed_gwh,royalty,own_cells,development_billings,sales,cash_operating_profit,free_cash_before_interest,raised,cash_end,shares_m,price_path'.split(','));w.writerows(out)
    s=lambda t,z:print('%-34s bottom %.2f fair %.2f top %.2f (high multiple %.2f)'%((t,)+z))
    print('idea today %.2f, weighted without it %.2f'%(idea(),total(ip=0)));t=zone();s('today',t);print('buy more %.2f to %.2f'%(t[0]*.75,t[2]*.75))
    G=[.28,.27,.29,.16];W=[.50,.28,.15,.07];gd=1.13**(40/365)
    s('good February',zone(odds=G,ip=.02));s('good February, day money',tuple(x*gd for x in zone(odds=G,ip=.02)));s('weak February',zone(odds=W,ip=.01));s('weak February, day money',tuple(x*gd for x in zone(odds=W,ip=.01)))
    G2=[.15,.25,.35,.25];W2=[.483,.29,.164,.063];s('2027 goals met',zone(odds=G2,ip=.03));s('2027 goals met, end-2027 money',tuple(x*1.13 for x in zone(odds=G2,ip=.03)));s('2027 goals missed',zone(odds=W2,ip=.01));s('2027 missed, end-2027 money',tuple(x*1.13 for x in zone(odds=W2,ip=.01)))
    L=[.02,.04,.62,.32];s('PowerCo licence signed',zone(odds=L,ip=.04));s('licence signed, end-2028 money',tuple(x*1.13**2 for x in zone(odds=L,ip=.04)))
    for a,k in (('royalty +50%',dict(roy=1.5)),('royalty -33%',dict(roy=.667)),('licensed GWh +50%',dict(gwh=1.5)),('licensed GWh -33%',dict(gwh=.667)),('costs -15%',dict(cost=.85)),('costs +15%',dict(cost=1.15)),('own cells x3',dict(own=3)),('no prepayment',dict(prepay=0)),('stock pay x1.5',dict(pay=1.5))): s(a,zone(mod(**k)))
    s('10% rate',zone(r=.10));s('15% rate',zone(r=.15));s('no industry ratio',zone(ratio=1.0));s('no idea',zone(ip=0));s('idea 5%',zone(ip=.05));s('good 20%, taken from the bad',zone(odds=[.34,.25,.21,.20]));s('good 5%',zone(odds=[.44,.30,.21,.05]))
    v=[run(c)['v'] for c in CASES.values()];b=[.40/.89,.28/.89,.21/.89];rest=sum(x*y for x,y in zip(b,v));q=((PRICE-IDEA['p']*idea())/(1-IDEA['p'])-rest)/(v[3]-rest);print('odds of the good case the price needs %.0f%%'%(100*q),'rest worth %.2f'%rest)
    q=((PRICE/((RATE+1)/1.07)**5-IDEA['p']*idea())/(1-IDEA['p'])-rest)/(v[3]-rest);print('odds of good for the top of the range (7%% a year) to reach the price %.0f%%'%(100*q))
    print('odds of the idea with good at 11%%: %.0f%%'%(100*(PRICE-total(ip=0))/(idea()-total(ip=0))))
    for g in (40,):
        for ry in (3.25,6,7,8,10): print('one 40 GWh plant, 85%% full, $%.2f per kWh: %.0f a year'%(ry,g*.85*ry))
    c=CASES['C good'];z=run(c);print('ten times today at the end of 2036 = $25.80, equity %.0f; needs ev %.0f, sales at the good multiple %.0f'%(25.8*z['sh'],25.8*z['sh']-z['rows'][-1][9],(25.8*z['sh']-z['rows'][-1][9])/z['mult']))
