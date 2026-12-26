"""Rough sum for Rank One Computing, 26 December 2026. Inputs and reasons: inputs_chosen_before.md. $ millions, shares in millions, years end in December.
Run from the repo root: python3 companies/ROC/data/processed/rough_sum.py"""
import csv,sys
from pathlib import Path
H=Path(__file__).resolve().parent; ROOT=H.parents[3]; sys.path.insert(0,str(ROOT/'shared/scripts'))
from fair_multiple import look,peers
import half
PRICE,R=3.80,.12
IND=peers(H/'industry_peers.csv')[0]; MODE='industry'
S26,CASH0,CASHNOW,DISC,MINCASH=23.4,6.5,7.473,.15,5.0
S0=19.592+.291                                 # shares out (with unvested restricted) plus stock units
OPT=((9.088,2.165),(.568,4.12),(.284,7.50))    # options and underwriter warrants, counted for the gain above their price
DA,CAPEX,WC,TAX=1.0,2.2,.30,.23                # capex includes capitalized software; tax from 2030, when old losses are used
YEARS=[2027,2028,2029,2030,2031]
C={
'Bad':dict(odds=.45,g=[-.08,.03,.03,.03,.03],g6=.03,gm=[.60,.59,.58,.58,.58],opex=[19.5,16.5,15,15,15],sbc=[1.8,1.4,1.2,1.2,1.2],one=[1,5,0,0,0],minsh=1.5,bearx=.5),
'Middle':dict(odds=.40,g=[.12,.13,.12,.11,.10],g6=.09,gm=[.64,.65,.65,.66,.66],opex=[20.5,21.5,22.5,23.7,25],sbc=[2,2,2.1,2.2,2.3],one=[0]*5,minsh=1.3,bearx=1),
'Good':dict(odds=.15,g=[.26,.30,.28,.24,.21],g6=.17,gm=[.66,.67,.68,.69,.70],opex=[21.5,25,30,35,40],sbc=[2.2,2.6,3,3.5,4],one=[0]*5,minsh=1.2,bearx=1)}
def multiple(g5,g6,gm,om,mode=None):
    m=mode or MODE; return look(g5,g6,gm,om,IND)['middle'] if m=='industry' else look(g5,g6,gm,om)['middle'] if m=='formula' else look(g5,g6,gm,om,.73)['middle'] if m=='twelve' else float(m)
def run(n,mult=1.0,disc=None,mode=None,shift=0.0,costs=0.0,claim=0.0):
    c=C[n]; disc=DISC if disc is None else disc; s=S26; sales=[]; ebit=[]; base=[]
    for i in range(5):
        p=s; s*=1+c['g'][i]+shift; op=s*c['gm'][i]-c['opex'][i]*(1+costs); sales.append(s); ebit.append(op)
        base.append(op+c['sbc'][i]+DA-CAPEX-WC*(s-p)-c['one'][i]-(claim if i==1 else 0)-(TAX*max(0,op) if i>=3 else 0))
    g5=sales[4]/sales[3]-1; om=ebit[4]/sales[4]; x=multiple(g5,c['g6'],c['gm'][4],om,mode)*c['bearx']*mult; p5=PRICE
    for _ in range(5000):
        sh=S0; cash=CASH0; raised=0; rows=[]
        for i in range(5):
            px=max(.05,PRICE+(p5-PRICE)*(i+.5)/5); flow=base[i]+.03*max(0,cash); cash+=flow; new=max(0,MINCASH-cash); cash+=new; raised+=new
            sh+=new/(px*(1-disc))+c['sbc'][i]/px; rows.append((YEARS[i],sales[i],ebit[i],flow,new,cash,sh,px))
        q0=max(.01,(x*sales[4]+cash)/sh); extra=max(0,c['minsh']*S0-sh); cash+=extra*min((PRICE+p5)/2,q0); sh+=extra
        w=sum(k*max(0,1-e/max(p5,.01)) for k,e in OPT); q=max(.01,(x*sales[4]+cash)/(sh+w))
        if abs(q-p5)<1e-7: break
        p5=.9*p5+.1*q
    return dict(om=om,x=x,p5=p5,v=p5/(1+R)**5,sales=sales,sh=sh+w,plain=sh,cash=cash,raised=raised,extra=extra,rows=rows)
IDEA=dict(odds=.03,sales=300.0,om=.22,sh=40.0)
def total(mult=1.0,odds=None,io=None,mode=None,**k):
    io=IDEA['odds'] if io is None else io; o=odds or {n:C[n]['odds'] for n in C}; r={n:run(n,mult,mode=mode,**k) for n in C}
    ix=multiple(.14,.12,.70,IDEA['om'],mode)*mult; p10=ix*IDEA['sales']/IDEA['sh']; iv=p10/(1+R)**10; three=sum(o[n]*r[n]['v'] for n in C)
    return (1-io)*three+io*iv,(1-io)*sum(o[n]*r[n]['p5'] for n in C)+io*iv*(1+R)**5,three,p10,iv,ix
def zone(**k):
    t=total(**k); lo=total(.75,**k)[0]; hi=total(1.5,**k)[0]; cap=t[1]/1.07**5; return lo,t[0],min(hi,cap),hi,cap
def word(z):
    top=z[2]; return 'Buy more' if PRICE<=.75*top else 'Start buying' if PRICE<=top else 'Watch' if PRICE<=1.25*top else 'Avoid'
if __name__=='__main__':
    dil=S0+sum(k*max(0,1-e/PRICE) for k,e in OPT); ev=PRICE*dil-CASHNOW; print(f'full shares {dil:.2f}, value {PRICE*dil:.1f}, EV {ev:.1f} = {ev/19.134:.2f} x last 12 months, {ev/S26:.2f} x 2026; peers {IND:.3f}'); out=[]
    for n in C:
        r=run(n); print(f"\n{n}: {C[n]['odds']:.0%} margin {r['om']:.1%} multiple {r['x']:.2f} EV {r['x']*r['sales'][4]:.0f} cash {r['cash']:.1f} raised {r['raised']:.1f} extra shares {r['extra']:.1f} plain {r['plain']:.1f} ({r['plain']/S0:.2f}x) with options {r['sh']:.1f} 2031 price {r['p5']:.2f} ({r['p5']/PRICE:.2f}x) today {r['v']:.2f}")
        for a in r['rows']: print('  ',a[0],*('%.2f'%b for b in a[1:])); out.append([n]+[round(b,3) for b in a])
    csv.writer(open(H/'rough_sum.csv','w',newline='')).writerows([['case','year','sales','operating_result','cash_flow','shares_sold_for','cash_end','shares','price_path']]+out)
    t=total(); print('\nthree cases %.2f; with idea %.2f; idea price 2036 %.1f, today %.2f, multiple %.2f'%(t[2],t[0],t[3],t[4],t[5])); T=[]
    def f(l,z): print(f'{l:52} low {z[0]:.2f} fair {z[1]:.2f} top {z[2]:.2f} (hi {z[3]:.2f}, 7% {z[4]:.2f}) {word(z)}'); T.append([l]+[round(a,2) for a in z]+[word(z)])
    od=lambda a,b,c:dict(Bad=a,Middle=b,Good=c)
    f('RANGE',zone()); f('next report good',zone(odds=od(.37,.43,.20))); f('next report weak',zone(odds=od(.57,.34,.09)))
    f('good odds halved',zone(odds=od(.525,.40,.075))); f('odds 35/45/20',zone(odds=od(.35,.45,.20))); f('odds 55/33/12',zone(odds=od(.55,.33,.12)))
    f('formula without peers',zone(mode='formula')); f('twelve peers, three dropped ones back',zone(mode='twelve'))
    for m in('1.7','2.5','3.5','5'): f(m+' times sales, bad case half',zone(mode=m))
    f('no big idea',zone(io=0)); f('big idea at 5%',zone(io=.05)); f('new shares 30% under the price',zone(disc=.30))
    f('sales grow 5 points a year faster',zone(shift=.05)); f('sales grow 5 points a year slower',zone(shift=-.05)); f('costs 10% lower',zone(costs=-.10)); f('costs 10% higher',zone(costs=.10)); f('claim costs 10 in every case',zone(claim=10.0))
    for r in(.10,.15): R=r; f(f'yearly return asked {r:.0%}',zone())
    R=.12
    csv.writer(open(H/'rough_sum_tests.csv','w',newline='')).writerows([['test','bottom','fair_value','top','fair_at_high_multiples','price_for_7pct_a_year','word']]+T)
    x={n:half.lost(run(n)['p5']/PRICE,'loser') for n in C}; own=sum(C[n]['odds']*x[n] for n in C); print('lost half own %.2f record .52 middle %.2f'%(own,(own+.52)/2))
    def need(m): # sales needed for ten times
        return [(y,round(38*sh/m)) for y,sh in((2031,30),(2036,40))]
    print('sales for $38 a share at 6 times sales',need(6),'at 4',need(4))
