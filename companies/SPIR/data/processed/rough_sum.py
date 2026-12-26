"""Rough sum for Spire Global, 26 December 2026. Inputs and reasons: inputs_chosen_before.md. $ millions, shares in millions, years end in December.
Run from the repo root: python3 companies/SPIR/data/processed/rough_sum.py"""
import csv,sys
from pathlib import Path
H=Path(__file__).resolve().parent; ROOT=H.parents[3]; sys.path.insert(0,str(ROOT/'shared/scripts'))
from fair_multiple import look,peers
import half
PRICE,R=8.12,.12
IND=peers(H/'industry_peers.csv')[0]; JAPAN=peers(H/'industry_peers_with_japan.csv')[0]; MODE='industry'
S26,CASH0,CASHNOW,DISC,MINCASH,TTM=76.0,73.0,78.0,.15,25.0,67.705
S0=39.261+2.784+.025                     # shares out, stock units, lender warrants
OPT=((1.260,18.21),)                     # options, counted for the gain above their price
WC=.10; NORTHSTAR=4.8
YEARS=[2027,2028,2029,2030,2031]
C={
'Bad':dict(odds=.45,g=[.10,.02,.02,.03,.03],g6=.03,gm=[.48,.48,.49,.50,.50],opex=[88,76,68,62,60],sbc=[11,9,8,7,7],da=[16,17,17,17,17],capex=[20,18,17,17,17],one=[10,8,2,0,0],minsh=1.5,bearx=.5),
'Middle':dict(odds=.40,g=[.26,.19,.15,.13,.11],g6=.10,gm=[.53,.56,.58,.59,.60],opex=[86,84,86,89,93],sbc=[12,12,13,13,14],da=[16,19,21,23,25],capex=[24,24,26,28,30],one=[4,1,0,0,0],minsh=1.3,bearx=1),
'Good':dict(odds=.15,g=[.33,.30,.27,.24,.20],g6=.17,gm=[.58,.61,.63,.65,.65],opex=[86,94,106,120,136],sbc=[13,14,16,18,20],da=[16,20,24,29,35],capex=[28,32,38,44,50],one=[3,0,0,0,0],minsh=1.2,bearx=1)}
def multiple(g5,g6,gm,om,mode=None):
    m=mode or MODE; return look(g5,g6,gm,om,IND)['middle'] if m=='industry' else look(g5,g6,gm,om)['middle'] if m=='formula' else look(g5,g6,gm,om,JAPAN)['middle'] if m=='japan' else float(m)
def run(n,mult=1.0,disc=None,mode=None,shift=0.0,costs=0.0,claim=0.0,gmx=0.0):
    c=C[n]; disc=DISC if disc is None else disc; s=S26; sales=[]; ebit=[]; base=[]
    for i in range(5):
        p=s; s*=1+c['g'][i]+shift; op=s*(c['gm'][i]+gmx)-c['opex'][i]*(1+costs); sales.append(s); ebit.append(op)
        base.append(op+c['sbc'][i]+c['da'][i]-c['capex'][i]-WC*(s-p)-c['one'][i]+(NORTHSTAR-claim if i==0 else 0))
    g5=sales[4]/sales[3]-1; om=ebit[4]/sales[4]; x=multiple(g5,c['g6']+shift,c['gm'][4]+gmx,om,mode)*c['bearx']*mult; p5=PRICE
    for _ in range(20000):
        sh=S0; cash=CASH0; raised=0; rows=[]
        for i in range(5):
            px=max(.05,PRICE+(p5-PRICE)*(i+.5)/5); flow=base[i]+.03*max(0,cash); cash+=flow; new=max(0,MINCASH-cash); cash+=new; raised+=new
            sh+=new/(px*(1-disc))+c['sbc'][i]/px; rows.append((YEARS[i],sales[i],ebit[i],flow,new,cash,sh,px))
        q0=max(.01,(x*sales[4]+cash)/sh); extra=max(0,c['minsh']*S0-sh); cash+=extra*min((PRICE+p5)/2,q0); sh+=extra
        w=sum(k*max(0,1-e/max(p5,.01)) for k,e in OPT); q=max(.01,(x*sales[4]+cash)/(sh+w))
        if abs(q-p5)<1e-7: break
        p5=.9*p5+.1*q
    return dict(om=om,x=x,p5=p5,v=p5/(1+R)**5,sales=sales,sh=sh+w,plain=sh,cash=cash,raised=raised,extra=extra,rows=rows)
IDEA=dict(odds=.03,sales=800.0,om=.22,sh=75.0)
def total(mult=1.0,odds=None,io=None,mode=None,**k):
    io=IDEA['odds'] if io is None else io; o=odds or {n:C[n]['odds'] for n in C}; r={n:run(n,mult,mode=mode,**k) for n in C}
    ix=multiple(.14,.12,.65,IDEA['om'],mode)*mult; p10=ix*IDEA['sales']/IDEA['sh']; iv=p10/(1+R)**10; three=sum(o[n]*r[n]['v'] for n in C)
    return (1-io)*three+io*iv,(1-io)*sum(o[n]*r[n]['p5'] for n in C)+io*iv*(1+R)**5,three,p10,iv,ix
def zone(**k):
    t=total(**k); lo=total(.75,**k)[0]; hi=total(1.5,**k)[0]; cap=t[1]/1.07**5; return lo,t[0],min(hi,cap),hi,cap
def word(z):
    top=z[2]; return 'Buy more' if PRICE<=.75*top else 'Start buying' if PRICE<=top else 'Watch' if PRICE<=1.25*top else 'Avoid'
if __name__=='__main__':
    ev=PRICE*S0-CASHNOW; print(f'full shares {S0:.2f}, value {PRICE*S0:.1f}, EV {ev:.1f} = {ev/TTM:.2f} x last 12 months, {ev/S26:.2f} x 2026; peers {IND:.3f}, with Japan {JAPAN:.3f}'); out=[]
    for n in C:
        r=run(n); print(f"\n{n}: {C[n]['odds']:.0%} margin {r['om']:.1%} multiple {r['x']:.2f} EV {r['x']*r['sales'][4]:.0f} cash {r['cash']:.1f} raised {r['raised']:.1f} extra shares {r['extra']:.1f} plain {r['plain']:.1f} ({r['plain']/S0:.2f}x) with options {r['sh']:.1f} 2031 price {r['p5']:.2f} ({r['p5']/PRICE:.2f}x) today {r['v']:.2f}")
        for a in r['rows']: print('  ',a[0],*('%.2f'%b for b in a[1:])); out.append([n]+[round(b,3) for b in a])
    csv.writer(open(H/'rough_sum.csv','w',newline='')).writerows([['case','year','sales','operating_result','cash_flow','shares_sold_for','cash_end','shares','price_path']]+out)
    t=total(); print('\nthree cases %.2f; with idea %.2f; idea price 2036 %.1f, today %.2f, multiple %.2f'%(t[2],t[0],t[3],t[4],t[5])); T=[]
    def f(l,z): print(f'{l:52} low {z[0]:.2f} fair {z[1]:.2f} top {z[2]:.2f} (hi {z[3]:.2f}, 7% {z[4]:.2f}) {word(z)}'); T.append([l]+[round(a,2) for a in z]+[word(z)])
    od=lambda a,b,c:dict(Bad=a,Middle=b,Good=c)
    f('RANGE',zone()); f('next report good',zone(odds=od(.35,.43,.22))); f('next report weak',zone(odds=od(.58,.34,.08)))
    f('good odds halved',zone(odds=od(.525,.40,.075))); f('odds 35/45/20',zone(odds=od(.35,.45,.20))); f('odds 55/35/10',zone(odds=od(.55,.35,.10)))
    f('formula without peers',zone(mode='formula')); f('two Japanese radar firms added to peers',zone(mode='japan'))
    for m in('2','3','4','6'): f(m+' times sales, bad case half',zone(mode=m))
    f('no big idea',zone(io=0)); f('big idea at 5%',zone(io=.05)); f('new shares 30% under the price',zone(disc=.30))
    f('sales grow 5 points a year faster',zone(shift=.05)); f('sales grow 5 points a year slower',zone(shift=-.05)); f('gross margin 5 points higher',zone(gmx=.05)); f('gross margin 5 points lower',zone(gmx=-.05)); f('costs 10% lower',zone(costs=-.10)); f('costs 10% higher',zone(costs=.10)); f('regulator costs 10 in every case',zone(claim=10.0))
    for r in(.10,.15): R=r; f(f'yearly return asked {r:.0%}',zone())
    R=.12
    csv.writer(open(H/'rough_sum_tests.csv','w',newline='')).writerows([['test','bottom','fair_value','top','fair_at_high_multiples','price_for_7pct_a_year','word']]+T)
    x={n:half.lost(run(n)['p5']/PRICE,'loser') for n in C}; own=sum(C[n]['odds']*x[n] for n in C); print('lost half own %.2f record .52 middle %.2f'%(own,(own+.52)/2))
    for y,sh in((2031,52),(2036,75)): print(y,'ten times =',10*PRICE,'sales at 6x',round(10*PRICE*sh/6),'at 4x',round(10*PRICE*sh/4))
