"""Rough sum for Serve Robotics (SERV). Run from the repo root: python3 companies/SERV/data/processed/rough_sum.py
$M and M shares unless named. Inputs were written before the first run. Horizon: 30 Sep 2026 accounts to the end of 2031.
op, capex, pay, robots: one value per year 2027..2031. New shares are sold on the market price path (today -> the case's own 2031 price) less 10%."""
import sys
sys.path.insert(0,'shared/scripts')
from fair_multiple import look,peers
PRICE,CASH,Q4=2.25,198.0,42.0
SH=98.3                     # 87.885 basic + 9.073 RSU + .860 PSU + .366 earnout + .038 restricted + options net of strike; warrants out of the money
RATE,DISC=.12,.10
RATIO=peers('companies/SERV/data/processed/industry_peers.csv')[0]
C={
 'Bear': dict(odds=.65,op=[-125,-60,-25,-15,-10],capex=[5,3,3,3,3],pay=[12,8,5,5,5],floor=15,
   robots=900,trips=4,fee=3.75,ads=4,hosp=200,hrev=.055,soft=6,g=(.08,.08),gm=.20,om=-.3),
 'Base': dict(odds=.25,op=[-130,-95,-70,-45,-25],capex=[10,25,30,30,30],pay=[20,20,20,20,20],floor=50,
   robots=4000,trips=9,fee=4.25,ads=5,hosp=500,hrev=.060,soft=12,g=(.35,.28),gm=.30,om=-.10),
 'Bull': dict(odds=.08,op=[-130,-70,-10,45,115],capex=[15,55,80,100,90],pay=[25,30,30,30,30],floor=60,
   robots=15000,trips=14,fee=4.25,ads=6,hosp=1500,hrev=.060,soft=40,g=(.45,.38),gm=.42,om=.10),
}
# Big idea, end of 2036: 100,000 robots, 20 trips a day, $3.50, plus $700M of other sales; 20% operating margin, 20 times operating profit, 400M shares
IDEA=dict(odds=.02,robots=1e5,trips=20,fee=3.5,other=700,om=.20,mult=20,sh=400)
DAYS=360
def sales(c):
    d=c['robots']*c['trips']*c['fee']*DAYS/1e6; a=c['robots']*c['ads']*DAYS/1e6; h=c['hosp']*c['hrev']
    return d,a,h,c['soft'],d+a+h+c['soft']
def run(n,c,k=1.0,ratio=None,disc=DISC,burn=1.0):
    ratio=RATIO if ratio is None else ratio
    r=look(*c['g'],c['gm'],c['om'],ratio); m=(r['bear_small'] if n=='Bear' else r['middle'])*k; S=sales(c)[4]; px=PRICE
    for _ in range(3000):
        path=[PRICE+(px-PRICE)*i/5 for i in range(6)]; cash=CASH-Q4; sh=SH; log=[]
        for i in range(5):
            op=c['op'][i]*(burn if c['op'][i]<0 else 1); cash+=op-c['capex'][i]
            need=max(0,c['floor']-cash); new=need/((1-disc)*path[i+1]); pay=c['pay'][i]/path[i+1]
            cash+=need; sh+=new+pay; log.append((2027+i,round(path[i+1],2),round(op-c['capex'][i]),round(need),round(new,1),round(pay,1),round(cash),round(sh,1)))
        px=.9*px+.1*(S*m+cash)/sh
    return dict(px=px,sales=S,m=m,ev=S*m,cash=cash,sh=sh,raised=sum(x[3] for x in log),log=log,now=px/(1+RATE)**5)
def idea():
    s=IDEA['robots']*IDEA['trips']*IDEA['fee']*DAYS/1e6+IDEA['other']; return s,s*IDEA['om']*IDEA['mult']/IDEA['sh']
def zone(odds=None,rate=RATE,bearpx=None,**kw):
    odds=odds or [c['odds'] for c in C.values()]+[IDEA['odds']]
    s,p=idea(); i10=p/(1+rate)**10; i5=p/(1+rate)**5
    f=lambda k:sum(o*(bearpx if n=='Bear' and bearpx is not None else run(n,c,k,**kw)['px']) for o,(n,c) in zip(odds,C.items()))
    v=lambda k:f(k)/(1+rate)**5+odds[3]*i10*k
    cap=(f(1)+odds[3]*i5)/1.07**5
    return [round(x,2) for x in(v(.75),v(1),min(v(1.5),cap),v(1.5),cap)]
if __name__=='__main__':
    print('industry ratio',round(RATIO,2))
    for n,c in C.items():
        x=run(n,c); d=sales(c); print(n,c['odds'],'sales: trips %.1f ads %.1f hospital %.1f software %.1f = %.1f'%d,{k:round(v,2) for k,v in x.items() if k!='log'}); 
        for l in x['log']: print('   ',l)
    print('idea sales, price 2036',[round(v,1) for v in idea()],'now',round(idea()[1]/(1+RATE)**10,2))
    P=lambda t,z:print(f'{t}: low {z[0]} middle {z[1]} top {z[2]} (high multiples {z[3]}, 7% cap {z[4]})')
    P('MAIN',zone()); P('10% rate',zone(rate=.10)); P('15% rate',zone(rate=.15)); P('no industry ratio',zone(ratio=1.0))
    P('new shares sold with no discount',zone(disc=0)); P('losses 30% lower',zone(burn=.7))
    P('bull 16, bear 57',zone([.57,.25,.16,.02])); P('coin toss 40/35/20/5',zone([.40,.35,.20,.05])); P('no idea',zone([.67,.25,.08,0]))
    P('March good 50/33/14/3',zone([.50,.33,.14,.03])); P('March bad 78/18/3/1',zone([.78,.18,.03,.01]))
    # Tests added after the first run (no input changed)
    P('bear held at the record for small loss-makers, 0.27 of today',zone(bearpx=.27*PRICE))
    P('bull 12, bear 61',zone([.61,.25,.12,.02])); P('bull 14, bear 59',zone([.59,.25,.14,.02])); P('bull 15, bear 58',zone([.58,.25,.15,.02]))
    P('base 40, bear 50',zone([.50,.40,.08,.02]))
    for n,c in C.items(): print(n,'trips a year, M',round(c['robots']*c['trips']*DAYS/1e6,1),'robots built? active',c['robots'])
