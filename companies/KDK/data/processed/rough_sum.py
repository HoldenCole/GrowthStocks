"""Rough sum for Kodiak AI (KDK). Run from the repo root: python3 companies/KDK/data/processed/rough_sum.py
$M and M shares unless named. Inputs were written before the first run; two changes followed, both named in rough_sum.md. From the 30 Sep 2026 accounts to the end of 2031.
Lists hold one value per year 2027..2031. New shares sell on the market price path (today -> the case's own 2031 price) less 10%,
except the first raise, which is due by about May 2027 and so sells at today's price less 10% (changed after the first run).
Claims: loans are repaid out of cash; the preferred takes the larger of its accrued value or its converted shares; warrants and options by the treasury method."""
import sys
sys.path.insert(0,'shared/scripts')
from fair_multiple import look,peers
PRICE,CASH,Q4=1.455,113.6,43.0
BASIC=206.978-6.25            # 30 Nov 2026 less unvested sponsor shares
RSU=14.990+6.325/1.49         # 30 Sep 2026 plus the units given for 6.325M swapped options
OPT,STRIKE=47.066-6.325,1.07  # options left after the swap; most the average strike can be
RATE,DISC=.12,.10
REPAY=[10.5,8.35,20.0,4.1,0]  # loan principal by year with the final fee; interest sits in op
PREF0,PREFRATE=191.6,.0999    # accrued value 1 Dec 2026, compounding each half year
PREF31=PREF0*(1+PREFRATE/2)**10
FIRST=PRICE*(1-DISC)          # price of the first raise in 2027
RATIO=peers('companies/KDK/data/processed/industry_peers.csv')[0]
C={
 'Base':dict(odds=.27,fleet=[50,130,350,800,1350,2000],pertruck=.190,other=15,kit=[.20,.15,.11,.085,.07],op=[-140,-130,-100,-50,15],pay=[30,30,35,40,45],floor=60,g=(.55,.38),gm=.45,om=-.20),
 'Bull':dict(odds=.06,fleet=[50,200,900,2600,5000,8000],pertruck=.200,other=50,kit=[.18,.13,.09,.065,.05],op=[-145,-135,-60,90,300],pay=[35,40,50,60,70],floor=100,g=(.70,.45),gm=.60,om=.12),
}
BEAR=dict(odds=.65,sale_odds=.25,sale_ev=400,year=2,new=100)   # one in four: sold at the end of 2028 for today's whole-company value; else common gets nothing
# Big idea, end of 2036: 40,000 trucks, 225,000 miles, $0.80, plus $800M other; 25% operating margin, 20 times operating profit, 900M shares
IDEA=dict(odds=.02,trucks=40000,miles=225000,fee=.80,other=800,om=.25,mult=20,sh=900)
OTHERCAP=5
def tsm(n,k,p): return n*max(0,1-k/p)
def bear(rate=RATE):
    y=BEAR['year']; pref=PREF0*(1+PREFRATE/2)**(2*y); left=BEAR['sale_ev']-30-pref; sh=BASIC+RSU+BEAR['new']
    p=max(0,left)/sh; return BEAR['sale_odds']*p*(1+rate)**(5-y),p      # carried to 2031 so that one discount fits all cases
def run(n,k=1.0,ratio=None,conv=None,disc=DISC,burn=1.0,rate=RATE,start=PRICE,kitx=1.0,pertruck=None,first=None):
    c=C[n]; first=FIRST if first is None else first; ratio=RATIO if ratio is None else ratio
    m=look(*c['g'],c['gm'],c['om'],ratio)['middle']*k
    tr=(c['fleet'][4]+c['fleet'][5])/2; S=tr*(pertruck or c['pertruck'])+c['other']; px=start
    cap=[(c['fleet'][i+1]-c['fleet'][i])*c['kit'][i]*kitx+OTHERCAP for i in range(5)]
    for _ in range(4000):
        path=[start+(px-start)*i/5 for i in range(6)]; cash=CASH-Q4; sh=BASIC+RSU; log=[]; low=9e9
        for i in range(5):
            op=c['op'][i]*(burn if c['op'][i]<0 else 1); use=op-cap[i]-REPAY[i]; cash+=use
            need=max(0,c['floor']-cash); sell=first if i==0 and first else (1-disc)*path[i+1]
            if need: low=min(low,sell)
            sh+=need/sell+c['pay'][i]/path[i+1]; cash+=need
            log.append((2027+i,'price %.2f'%path[i+1],'use %.0f'%use,'raised %.0f'%need,'sold %.0fM'%(need/sell),'cash %.0f'%cash,'shares %.0fM'%sh))
        X=min(6.0,low) if conv is None else conv
        extra=lambda p: tsm(OPT,STRIKE,p)+tsm(92.3/X,X,p)+tsm(24.783,X,p)+tsm(38.904,9.28,p)+tsm(.559,2.24,p)
        eq=S*m+cash; Nc=PREF31/X
        p_paid=max(0.01,(eq-PREF31)/(sh+extra(px))); p_conv=eq/(sh+Nc+extra(px)); new=min(p_paid,p_conv)   # holders pick what is worse for common
        px=.93*px+.07*new
    return dict(px=px,now=px/(1+rate)**5,sales=S,m=m,ev=S*m,cash=cash,conv=X,pref='converts' if p_conv<=p_paid else 'paid',prefsh=Nc if p_conv<=p_paid else 0,prefcost=max(PREF31,Nc*px),wts=extra(px),sh=sh,full=sh+extra(px)+(Nc if p_conv<=p_paid else 0),raised=sum(float(l[3].split()[1]) for l in log),capex=sum(cap),log=log)
def idea(rate=RATE):
    s=IDEA['trucks']*IDEA['miles']*IDEA['fee']/1e6+IDEA['other']; return s,s*IDEA['om']*IDEA['mult']/IDEA['sh']
def zone(odds=None,rate=RATE,bearpx=None,**kw):
    o=odds or [BEAR['odds'],C['Base']['odds'],C['Bull']['odds'],IDEA['odds']]; p=idea()[1]; i10=p/(1+rate)**10; i5=p/(1+rate)**5
    b=bear(rate)[0] if bearpx is None else bearpx
    f=lambda k:o[0]*b+sum(w*run(n,k,rate=rate,**kw)['px'] for w,n in zip(o[1:3],C))
    v=lambda k:f(k)/(1+rate)**5+o[3]*i10*k
    top=(f(1)+o[3]*i5)/1.07**5
    return [round(x,2) for x in(v(.75),v(1),min(v(1.5),top),v(1.5),top)]
def count(p,X):
    """full share count today at price p, with the conversion and exercise price at X"""
    a=BASIC+RSU+tsm(OPT,STRIKE,p); return a,PREF0/X,tsm(92.3/X,X,p)+tsm(24.783,X,p)+tsm(38.904,9.28,p)+tsm(.559,2.24,p)
if __name__=='__main__':
    print('industry ratio %.2f; preferred at the end of 2031 %.0f'%(RATIO,PREF31)); print('bear, carried to 2031 and at the sale',[round(x,3) for x in bear()])
    for n in C:
        x=run(n); print(n,C[n]['odds'],{k:(round(v,2) if isinstance(v,float) else v) for k,v in x.items() if k!='log'})
        for l in x['log']: print('   ',*l)
    print('idea sales, price 2036',[round(v,1) for v in idea()],'now',round(idea()[1]/(1+RATE)**10,2))
    P=lambda t,z:print(f'{t}: low {z[0]} middle {z[1]} top {z[2]} (high multiples {z[3]}, 7% cap {z[4]})')
    P('MAIN',zone())
    P('GOOD money news: first raise at $1.455, holders keep $6, odds 49/36/11/4',zone([.49,.36,.11,.04],conv=6.0,first=1.455))
    P('BAD money news: raise and conversion at $0.80, odds 75.7/21/2.7/0.6',zone([.757,.21,.027,.006],first=.80,conv=.80))
    P('holders keep $6, same odds',zone(conv=6.0)); P('settled at $3',zone(conv=3.0))
    P('10% rate',zone(rate=.10)); P('15% rate',zone(rate=.15)); P('no industry ratio',zone(ratio=1.0)); P('losses 30% lower',zone(burn=.7))
    P('kits cost twice as much',zone(kitx=2.0)); P('kits at half',zone(kitx=.5)); P('bear at the record, 0.27 of today',zone(bearpx=.27*PRICE))
    P('no idea',zone([.67,.27,.06,0])); P('bull 3, bear 68',zone([.68,.27,.03,.02])); P('bull 9, bear 62',zone([.62,.27,.09,.02])); P('bull 11, base 26, idea 3 (first run odds)',zone([.60,.26,.11,.03]))
    P('base 37, bear 55',zone([.55,.37,.06,.02])); P('first run rule: first raise on the path',zone(first=0))
    for t,kw in(('$6 kept',dict(conv=6.0)),('good',dict(conv=6.0,first=1.455)),('bad',dict(first=.80,conv=.80))): print(t,{n:round(run(n,**kw)['px'],2) for n in C})
    for p in(1.455,.7275,2.91):
        for X in(6.0,1.31): a,b,c=count(p,X); print('price',p,'conversion',X,'common, units, options %.1f; preferred converted %.1f; warrants %.1f; total %.1f'%(a,b,c,a+b+c))
