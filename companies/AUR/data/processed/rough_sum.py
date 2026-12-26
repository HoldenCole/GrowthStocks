"""Rough sum for Aurora Innovation (AUR). Run from the repo root: python3 companies/AUR/data/processed/rough_sum.py
$M and M shares unless named. From the 30 Sep 2026 accounts to the end of 2031, then a second look at 2036.
Lists hold one value per year 2027..2031; fleet starts with the end of 2026. Fleet = trucks working with nobody in the cab.
New shares sell on the market price path (today -> the case's own 2031 price) less 10%; stock pay uses the path without the 10%.
Base and Bull 2031 price = average of (a) 2031 sales times the guide's formula and (b) the 2036 price brought back to 2031 at the discount rate. Bear uses (a) only."""
import sys
sys.path.insert(0,'shared/scripts')
from fair_multiple import look,peers
PRICE,CASH,Q4=3.50,1034.0,250.0
BASIC,RSU,OPT,STRIKE=2020.448,109.0,77.0,2.26
RATE,DISC=.12,.10
RATIO=peers('companies/AUR/data/processed/industry_peers.csv')[0]
C={
 'Bear':dict(odds=.55,fleet=[30,350,1000,2200,4000,6000],pertruck=.125,other=60,op=[-840,-650,-480,-350,-200],capex=[150,60,40,40,40],pay=[200,170,140,130,130],floor=300,g=(.45,.30),gm=.25,om=-.30,cut=.5),
 'Base':dict(odds=.35,fleet=[40,600,1800,4500,9000,15000],pertruck=.165,other=100,op=[-820,-770,-675,-400,150],capex=[170,90,60,60,80],pay=[220,220,230,240,250],floor=500,g=(.78,.45),gm=.50,om=.0,cut=1,
   y36=dict(trucks=45000,pertruck=.150,other=0,g=(.18,.15),gm=.60,om=.25,shg=.02)),
 'Bull':dict(odds=.08,fleet=[40,1000,5000,14000,30000,50000],pertruck=.192,other=200,op=[-780,-640,-40,900,1900],capex=[185,60,80,120,200],pay=[230,250,280,320,350],floor=500,g=(.60,.40),gm=.60,om=.25,cut=1,
   y36=dict(trucks=110000,pertruck=.180,other=0,g=(.15,.12),gm=.65,om=.30,shg=.01)),
}
# Big idea, end of 2036: 200,000 trucks, 240,000 miles, $0.75; 30% operating margin, 20 times operating profit, 3,300M shares
IDEA=dict(odds=.02,trucks=200000,miles=240000,fee=.75,om=.30,mult=20,sh=3300)
def tsm(n,k,p): return n*max(0,1-k/p)
def run(n,k=1.0,ratio=None,burn=1.0,rate=RATE,start=PRICE,trucks=1.0,fee=1.0,disc=DISC,mode='both'):
    c=C[n]; ratio=RATIO if ratio is None else ratio
    m=look(*c['g'],c['gm'],c['om'],ratio)['middle']*c['cut']*k
    tr=(c['fleet'][4]+c['fleet'][5])/2*trucks; S=tr*c['pertruck']*fee+c['other']; px=start
    for _ in range(3000):
        path=[start+(px-start)*i/5 for i in range(6)]; cash=CASH-Q4; sh=BASIC+RSU; log=[]; raised=0
        for i in range(5):
            use=c['op'][i]*(burn if c['op'][i]<0 else 1)-c['capex'][i]; cash+=use
            need=max(0,c['floor']-cash); sell=max(.05,(1-disc)*path[i+1])
            sh+=need/sell+c['pay'][i]/max(.05,path[i+1]); cash+=need; raised+=need
            log.append((2027+i,'price %.2f'%path[i+1],'use %.0f'%use,'raised %.0f'%need,'at %.2f'%sell,'sold %.0fM'%(need/sell),'cash %.0f'%cash,'shares %.0fM'%sh))
        full=sh+tsm(OPT,STRIKE,px); a=(S*m+cash)/full; new=a; d={}
        y=c.get('y36')
        if y:
            s36=y['trucks']*trucks*y['pertruck']*fee+y['other']; m36=look(*y['g'],y['gm'],y['om'],ratio)['middle']*k
            sh36=full*(1+y['shg'])**5; p36=(s36*m36+cash)/sh36; b=p36/(1+rate)**5; d=dict(s36=s36,m36=m36,sh36=sh36,p36=p36,b=b)
            new=(a+b)/2 if mode=='both' else a if mode=='31' else b
        px=.9*px+.1*new
    return dict(px=px,now=px/(1+rate)**5,sales=S,m=m,ev=S*m,cash=cash,a=a,full=full,raised=raised,log=log,**d)
def idea(rate=RATE):
    s=IDEA['trucks']*IDEA['miles']*IDEA['fee']/1e6; return s,s*IDEA['om']*IDEA['mult']/IDEA['sh']
def zone(odds=None,rate=RATE,bearpx=None,**kw):
    o=odds or [C[n]['odds'] for n in C]+[IDEA['odds']]; p=idea()[1]; i10=p/(1+rate)**10; i5=p/(1+rate)**5
    def f(k): return sum(w*(bearpx if n=='Bear' and bearpx is not None else run(n,k,rate=rate,**kw)['px']) for w,n in zip(o,C))
    v=lambda k:f(k)/(1+rate)**5+o[3]*i10*k
    top=(f(1)+o[3]*i5)/1.07**5
    return [round(x,2) for x in(v(.75),v(1),min(v(1.5),top),v(1.5),top)]
def needed(rate=RATE):
    """odds of Bull (taken from Bear, Base and idea fixed) at which fair value equals the price"""
    r={n:run(n)['now'] for n in C}; i=IDEA['odds']*idea()[1]/(1+rate)**10; b=C['Base']['odds']; left=1-b-IDEA['odds']
    return (PRICE-i-b*r['Base']-left*r['Bear'])/(r['Bull']-r['Bear'])
if __name__=='__main__':
    print('industry ratio %.2f'%RATIO)
    for n in C:
        x=run(n); print(n,C[n]['odds'],{k:(round(v,2) if isinstance(v,float) else v) for k,v in x.items() if k!='log'})
        for l in x['log']: print('   ',*l)
    print('idea sales, price 2036',[round(v,1) for v in idea()],'now',round(idea()[1]/(1+RATE)**10,2))
    P=lambda t,z:print(f'{t}: low {z[0]} middle {z[1]} top {z[2]} (high multiples {z[3]}, 7% cap {z[4]})')
    P('MAIN',zone())
    P('GOOD February, odds 44/42/11/3',zone([.44,.42,.11,.03])); P('WEAK February, odds 68/26/5/1',zone([.68,.26,.05,.01]))
    P('2031 only',zone(mode='31')); P('2036 only',zone(mode='36'))
    P('10% rate',zone(rate=.10)); P('15% rate',zone(rate=.15)); P('no industry ratio',zone(ratio=1.0))
    P('cash use 30% lower',zone(burn=.7)); P('cash use 30% higher',zone(burn=1.3))
    P('trucks 30% fewer',zone(trucks=.7)); P('trucks 30% more',zone(trucks=1.3)); P('price per mile 25% lower',zone(fee=.75))
    P('no 10% discount on new shares',zone(disc=0)); P('no idea',zone([.57,.35,.08,0]))
    P('bull 5, bear 58',zone([.58,.35,.05,.02])); P('bull 12, bear 51',zone([.51,.35,.12,.02])); P('base 45, bear 45',zone([.45,.45,.08,.02]))
    P('bear at the record, 0.27 of today',zone(bearpx=.27*PRICE))
    print('bull odds that make fair value equal the price: %.3f'%needed())
    for p in(1.75,3.5,7.0): print('full shares today at',p,round(BASIC+RSU+tsm(OPT,STRIKE,p),1))
