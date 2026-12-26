"""Rough sum for York Space Systems, 26 December 2026. Inputs and reasons: inputs_chosen_before.md. $ millions, shares in millions, years end in December.
Run from the repo root: python3 companies/YSS/data/processed/rough_sum.py"""
import csv,sys
from pathlib import Path
H=Path(__file__).resolve().parent; ROOT=H.parents[3]; sys.path.insert(0,str(ROOT/'shared/scripts'))
from fair_multiple import look,peers
import half
PRICE,R,DISC=4.14,.12,.10
IND=peers(H/'industry_peers.csv')[0]; MODE='industry'
S26,CASH0,LOAN,TTM=390.0,259.0,147.0,398.41
S0=135.212148+1.776030+1.026977
WC=.10; YEARS=[2027,2028,2029,2030,2031]
C={
'Bad':dict(odds=.45,s=[350,300,285,295,310],g6=.04,gm=[.19,.19,.20,.21,.21],opex=[215,165,135,125,120],sbc=[22,14,11,10,10],da=[66,64,62,60,58],capex=[12,8,8,8,8],wc=[40,40,10,None,None],one=[20,15,5,0,0],mincash=60,keep=False,tax=0,minsh=1.2,bearx=.8),
'Middle':dict(odds=.40,s=[410,450,510,575,635],g6=.09,gm=[.21,.22,.23,.24,.25],opex=[230,210,200,190,185],sbc=[22,20,20,19,18],da=[66,65,64,63,62],capex=[14,12,12,12,13],wc=[40,20,None,None,None],one=[12,6,0,0,0],mincash=75,keep=False,tax=0,minsh=1.3,bearx=1),
'Good':dict(odds=.15,s=[470,640,840,1040,1250],g6=.17,gm=[.22,.245,.265,.28,.29],opex=[235,235,240,250,260],sbc=[26,28,30,32,35],da=[66,66,67,68,70],capex=[14,16,18,20,20],wc=[20,None,None,None,None],one=[10,0,0,0,0],mincash=75,keep=True,tax=.22,minsh=1.2,bearx=1)}
def multiple(g5,g6,gm,om,mode=None):
    m=mode or MODE; return look(g5,g6,gm,om,IND)['middle'] if m=='industry' else look(g5,g6,gm,om)['middle'] if m=='formula' else float(m)
def run(n,mult=1.0,disc=None,mode=None,shift=0.0,gmx=0.0,claim=0.0,costs=0.0,q4=0.0):
    c=C[n]; disc=DISC if disc is None else disc; sales=[]; ebit=[]; base=[]; p=S26
    for i in range(5):
        s=c['s'][i]*((1+shift)**(i+1)); op=s*(c['gm'][i]+gmx)-c['opex'][i]*(1+costs)-c['sbc'][i]
        w=c['wc'][i] if c['wc'][i] is not None else -WC*(s-p)
        base.append(op+c['sbc'][i]+c['da'][i]-c['capex'][i]+w-c['one'][i]-c['tax']*max(0,op)-(claim if i==1 else 0)); sales.append(s); ebit.append(op); p=s
    g5=sales[4]/sales[3]-1; om=ebit[4]/sales[4]; x=multiple(g5,c['g6']+shift,c['gm'][4]+gmx,om,mode)*c['bearx']*mult; p5=PRICE; debt=LOAN if c['keep'] else 0
    for _ in range(20000):
        sh=S0; cash=CASH0+q4; raised=0; rows=[]
        for i in range(5):
            px=max(.05,PRICE+(p5-PRICE)*(i+.5)/5); flow=base[i]+.03*max(0,cash)-(.075*debt if c['keep'] else (.075*LOAN/2+LOAN if i==0 else 0)); cash+=flow
            new=max(0,c['mincash']-cash); cash+=new; raised+=new; sh+=new/(px*(1-disc))+c['sbc'][i]/px; rows.append((YEARS[i],sales[i],ebit[i],flow,new,cash,sh,px))
        q0=max(.01,(x*sales[4]+cash-debt)/sh); extra=max(0,c['minsh']*S0-sh); cash+=extra*min((PRICE+p5)/2,q0); sh+=extra
        q=max(.01,(x*sales[4]+cash-debt)/sh)
        if abs(q-p5)<1e-7: break
        p5=.9*p5+.1*q
    return dict(om=om,x=x,p5=p5,v=p5/(1+R)**5,sales=sales,sh=sh,cash=cash,debt=debt,raised=raised,extra=extra,rows=rows)
IDEA=dict(odds=.03,sales=4000.0,om=.12,gm=.30,sh=260.0)
def total(mult=1.0,odds=None,io=None,mode=None,**k):
    io=IDEA['odds'] if io is None else io; o=odds or {n:C[n]['odds'] for n in C}; r={n:run(n,mult,mode=mode,**k) for n in C}
    ix=multiple(.14,.12,IDEA['gm'],IDEA['om'],mode)*mult; p10=ix*IDEA['sales']/IDEA['sh']; iv=p10/(1+R)**10; three=sum(o[n]*r[n]['v'] for n in C)
    return (1-io)*three+io*iv,(1-io)*sum(o[n]*r[n]['p5'] for n in C)+io*iv*(1+R)**5,three,p10,iv,ix
def zone(**k):
    t=total(**k); lo=total(.75,**k)[0]; hi=total(1.5,**k)[0]; cap=t[1]/1.07**5; return lo,t[0],min(hi,cap),hi,cap
def word(z):
    top=z[2]; return 'Buy more' if PRICE<=.75*top else 'Start buying' if PRICE<=top else 'Watch' if PRICE<=1.25*top else 'Avoid'
if __name__=='__main__':
    ev=PRICE*S0-(308.939-147.188); print(f'full shares {S0:.2f}, value {PRICE*S0:.1f}, EV {ev:.1f} = {ev/TTM:.2f} x last 12 months; peers {IND:.3f} -> x{IND**(1/3):.3f}'); out=[]
    for n in C:
        r=run(n); print(f"\n{n}: {C[n]['odds']:.0%} margin {r['om']:.1%} multiple {r['x']:.2f} EV {r['x']*r['sales'][4]:.0f} cash {r['cash']:.1f} debt {r['debt']:.0f} raised {r['raised']:.1f} extra shares {r['extra']:.1f} shares {r['sh']:.1f} ({r['sh']/S0:.2f}x) 2031 price {r['p5']:.2f} ({r['p5']/PRICE:.2f}x) today {r['v']:.2f}")
        for a in r['rows']: print('  ',a[0],*('%.2f'%b for b in a[1:])); out.append([n]+[round(b,3) for b in a])
    csv.writer(open(H/'rough_sum.csv','w',newline='')).writerows([['case','year','sales','operating_result','cash_flow_with_loan','shares_sold_for','cash_end','shares','price_path']]+out)
    t=total(); print('\nthree cases %.2f; with idea %.2f; idea price 2036 %.1f, today %.2f, multiple %.2f'%(t[2],t[0],t[3],t[4],t[5])); T=[]
    def f(l,z): print(f'{l:52} low {z[0]:.2f} fair {z[1]:.2f} top {z[2]:.2f} (hi {z[3]:.2f}, 7% {z[4]:.2f}) {word(z)}'); T.append([l]+[round(a,2) for a in z]+[word(z)])
    od=lambda a,b,c:dict(Bad=a,Middle=b,Good=c)
    f('RANGE',zone()); f('next report good',zone(odds=od(.30,.45,.25))); f('next report weak',zone(odds=od(.60,.32,.08)))
    f('network win of 500 or more',zone(odds=od(.20,.45,.35))); f('network lost',zone(odds=od(.70,.27,.03)))
    f('good odds halved',zone(odds=od(.525,.40,.075))); f('odds 35/45/20',zone(odds=od(.35,.45,.20))); f('odds 55/35/10',zone(odds=od(.55,.35,.10)))
    f('formula without peers',zone(mode='formula'))
    for m in('1','1.5','2','3'): f(m+' times sales, bad case 0.8 of it',zone(mode=m))
    f('no big idea',zone(io=0)); f('big idea at 5%',zone(io=.05)); f('new shares 30% under the price',zone(disc=.30)); f('Q4 uses 30 more cash',zone(q4=-30)); f('30 paid for lawsuits',zone(claim=30))
    f('sales grow 5 points a year faster',zone(shift=.05)); f('sales grow 5 points a year slower',zone(shift=-.05)); f('gross margin 5 points higher',zone(gmx=.05)); f('gross margin 5 points lower',zone(gmx=-.05)); f('other costs 10% lower',zone(costs=-.1)); f('other costs 10% higher',zone(costs=.1))
    for r in(.10,.15): R=r; f(f'yearly return asked {r:.0%}',zone())
    R=.12; csv.writer(open(H/'rough_sum_tests.csv','w',newline='')).writerows([['test','bottom','fair_value','top','fair_at_high_multiples','price_for_7pct_a_year','word']]+T)
    x={n:half.lost(run(n)['p5']/PRICE,'loser') for n in C}; own=sum(C[n]['odds']*x[n] for n in C); print('lost half own %.2f record .21 middle %.2f'%(own,(own+.21)/2))
    for y,sh in((2031,180),(2036,260)): print(y,'ten times =',10*PRICE,'sales at 3x',round(10*PRICE*sh/3),'at 2x',round(10*PRICE*sh/2))
