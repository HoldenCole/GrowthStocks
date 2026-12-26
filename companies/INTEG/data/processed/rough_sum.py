"""Rough sum for Integrum, 26 December 2026. Every input is in this file. SEK millions, shares in millions, years end in October.
Run from the repo root: python3 companies/INTEG/data/processed/rough_sum.py"""
import csv,statistics,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[4]; sys.path.insert(0,str(ROOT/'shared/scripts'))
from fair_multiple import look,peers
import half
PRICE,R,Y5,USD=12.50,.12,5.0,10.51
IND=peers(Path(__file__).with_name('industry_peers.csv'))[0]
CASH0,LEASE,MINCASH=30.996,2.298,12.0                 # balance sheet 31 October 2026; no bank debt
S0=29.334701+.075*(1-8.59/PRICE)                       # shares, plus the only warrants under today's price (treasury method)
YEARS=[2027,2028,2029,2030,2031]                       # each ends 31 October
LTM,STUDY=108.234,6.2                                  # last 12 months; study income inside it
OPS_US,OPS_EM=127,68                                   # first operations, last 12 months
SALE_US=(85.135-STUDY)/OPS_US; SALE_EM=23.099/OPS_EM   # all sales of the region over its first operations: implant, second operation, safety device, parts
VAR=.17+.13                                            # product cost (Q2: 16.7% of sales) and commissions, freight and storage (11.9 of 91.4 in 2025/26)
FIX0,EXTDEV,OTHER=86.0,4.7,2.0                         # yearly cost at the Q2 2026/27 pace without commissions; bought-in development and tools; leases, interest and tax
C={
'Bad':dict(odds=.43,us=[.05,.02,.02,.02,.02],em=[.10,.05,.03,.03,.03],price=.01,study=[2,0,0,0,0],fix=[.02,.01,.01,.02,.02],g6=.03,minsh=1.5,bearx=.5),
'Middle':dict(odds=.40,us=[.14,.12,.11,.10,.09],em=[.20,.14,.12,.10,.09],price=.015,study=[4,3,2,0,0],fix=[.06,.06,.06,.06,.06],g6=.09,minsh=1.3,bearx=1),
'Good':dict(odds=.17,us=[.25,.24,.22,.20,.18],em=[.30,.28,.24,.20,.18],price=.02,study=[5,5,4,2,0],fix=[.12,.14,.14,.14,.13],g6=.17,minsh=1.2,bearx=1)}
def run(n,mult=1.0,shift=0.0,cut=1.0,price=None):
    c=C[n]; P0=PRICE if price is None else price; u,e=OPS_US,OPS_EM; fx=FIX0; pr=1.0; ops=[]; sales=[]; ebit=[]; prev=LTM; base=[]
    for i in range(5):
        u*=1+c['us'][i]+shift; e*=1+c['em'][i]+shift; pr*=1+c['price']; fx*=1+c['fix'][i]
        s=(u*SALE_US+e*SALE_EM)*pr+c['study'][i]; op=s*(1-VAR)-fx-EXTDEV-1.0       # development counted as a cost in full, as in the US; 1.0 of wear on tools
        ops.append((u,e)); sales.append(s); ebit.append(op); base.append(op-OTHER+1.0-.25*(s-prev)); prev=s
    g5=sales[4]/sales[3]-1; om=ebit[4]/sales[4]; L=look(g5,c['g6'],1-.17,om,IND)['middle']*c['bearx']*mult; p5=P0
    for _ in range(300):
        sh,cash,raised,rows=S0,CASH0,0,[]
        for i in range(5):
            px=P0+(p5-P0)*(i+.5)/5; flow=base[i]+.02*cash; flow=flow*cut if flow<0 else flow; cash+=flow; new=max(0,MINCASH-cash); cash+=new; raised+=new; sh+=new/(px*.9)
            rows.append((YEARS[i],ops[i][0],ops[i][1],sales[i],ebit[i],flow,new,cash,sh,px))
        q0=max(.05,(L*sales[4]+cash-LEASE)/sh); extra=max(0,c['minsh']*S0-sh); xp=min((P0+p5)/2,q0); cash+=extra*xp; sh+=extra    # shares added only to match the record create no value
        q=max(.05,(L*sales[4]+cash-LEASE)/sh)
        if abs(q-p5)<1e-7: break
        p5=(p5+q)/2
    return dict(g5=g5,om=om,x=L,p5=p5,v=p5/(1+R)**Y5,sales=sales,sh=sh,cash=cash,raised=raised,rows=rows,ev=L*sales[4],ops=ops)
# big idea: the label widens to below the knee, Medicare and most insurers pay, and e-OPRA is on sale. 2,000 first operations a year in 2036
IDEA=dict(odds=.03,ops=2000,per=.70,om=.25,sh=42.0); IDEA['sales']=IDEA['ops']*IDEA['per']; IDEA['x']=look(.18,.15,.70,.25,IND)['middle']; IDEA['p10']=(IDEA['x']*IDEA['sales'])/IDEA['sh']
def total(mult=1.0,odds=None,io=None,**k):
    o=odds or {n:C[n]['odds'] for n in C}; io=IDEA['odds'] if io is None else io; r={n:run(n,mult,**k) for n in C}; iv=IDEA['p10']*mult/(1+R)**10; ip5=iv*(1+R)**5
    three=sum(o[n]*r[n]['v'] for n in C); return (1-io)*three+io*iv,(1-io)*sum(o[n]*r[n]['p5'] for n in C)+io*ip5,three
def zone(**k):
    v,p5,_=total(**k); lo=total(.75,**k)[0]; hi=total(1.5,**k)[0]; cap=p5/1.07**5; return lo,v,min(hi,cap),hi,cap
if __name__=='__main__':
    print(f'industry ratio {IND:.3f}; shares {S0:.2f}; value of the company {PRICE*S0-CASH0+LEASE:.0f} = {(PRICE*S0-CASH0+LEASE)/LTM:.2f} times sales; sales per first operation US {SALE_US:.3f} other {SALE_EM:.3f}')
    out=[]
    for n in C:
        r=run(n); print(f"\n{n}: odds {C[n]['odds']:.0%} growth y5 {r['g5']:.1%} margin {r['om']:.1%} multiple {r['x']:.2f} value {r['ev']:.0f} cash {r['cash']:.1f} raised {r['raised']:.1f} shares {r['sh']:.1f} ({r['sh']/S0:.2f}x) price 2031 {r['p5']:.2f} ({r['p5']/PRICE:.2f}x) today {r['v']:.2f}")
        for a in r['rows']: print('   ',a[0],*('%.1f'%b for b in a[1:])); out.append([n]+[round(b,2) for b in a])
    csv.writer(open(Path(__file__).with_name('rough_sum.csv'),'w')).writerows([['case','year_to_october','first_operations_us','first_operations_other','sales','operating_result_us_style','cash_flow','raised','cash_end','shares','price_path']]+out)
    print('\nidea',{k:round(v,2) for k,v in IDEA.items()},'today %.2f'%(IDEA['p10']/(1+R)**10)); print('three cases %.2f, with idea %.2f'%(total()[2],total()[0]))
    T=[]
    def f(t,z): print(f'{t:52} low {z[0]:.2f} fair {z[1]:.2f} top {z[2]:.2f} (high multiples {z[3]:.2f}, 7% test {z[4]:.2f})'); T.append([t]+[round(a,2) for a in z])
    f('RANGE',zone())
    up=(1+R)**(47/365)
    good=dict(Bad=.36,Middle=.43,Good=.21); poor=dict(Bad=.548,Middle=.350,Good=.102)          # 63% strong, 37% weak: the two average back to today's odds
    f('report 11 Feb 2027 strong',zone(odds=good)); f('report 11 Feb 2027 weak',zone(odds=poor)); f('strong, money of that day',tuple(a*up for a in zone(odds=good))); f('weak, money of that day',tuple(a*up for a in zone(odds=poor)))
    cov=dict(Bad=.20,Middle=.45,Good=.35); f('Medicare rule or operation code with a set price',zone(odds=cov,io=.06))
    f('operations grow 5 points faster every year',zone(shift=.05)); f('operations grow 5 points slower every year',zone(shift=-.05))
    f('no big idea',zone(io=0)); f('double the big idea odds',zone(io=.06)); f('odds of the quick sum 38/42/20',zone(odds=dict(Bad=.38,Middle=.42,Good=.20)))
    for r in(.10,.11,.14): R=r; f(f'yearly return asked {r:.0%}',zone())
    R=.10; f('quick-sum odds and 10%',zone(odds=dict(Bad=.38,Middle=.42,Good=.20))); R=.12
    s=IND; IND=1.0; f('no industry discount',zone()); IND=s
    m=run('Middle'); med=statistics.median(float(a['EV/sales']) for a in csv.DictReader(open(Path(__file__).with_name('industry_peers.csv'))))
    def peers_own(mult):                                                                  # middle case at the peers' own middle multiple in place of the formula
        t=total(mult); gap=(med-m['x'])*mult*m['sales'][4]/m['sh']; w=(1-IDEA['odds'])*C['Middle']['odds']; return t[0]+w*gap/(1+R)**5,t[1]+w*gap
    lo,mid,hi=(peers_own(k) for k in(.75,1.0,1.5)); cap=mid[1]/1.07**5; f(f"middle case at the peers' own middle, {med:.2f} times sales",(lo[0],mid[0],min(hi[0],cap),hi[0],cap))
    csv.writer(open(Path(__file__).with_name('rough_sum_tests.csv'),'w')).writerows([['test','bottom','fair_value','top','fair_at_high_multiples','price_for_7pct_a_year']]+T)
    x={n:half.lost(run(n)['p5']/PRICE,'loser') for n in C}; own=sum(C[n]['odds']*x[n] for n in C); print('lost half: own %.2f, record .52, middle %.2f'%(own,(own+.52)/2))
    for mlt,t in((2.75,'Blatchford Norway'),(4.7,'Paragon 28'),(5.9,'Silk Road'),(9.9,'the failed 2025 bid')): print('sale today at %.2f times last-12-month sales: SEK %.1f a share (%s)'%(mlt,(mlt*LTM+CASH0-LEASE)/S0,t))
    print('bid of SEK 44: company value over sales of 2024/25 %.2f'%((44*21.334328+6.6-39.6)/91.1))
    for p in(.10,.20,.30): print('chance of a buyer at SEK 25 within three years %.0f%%: fair value %.2f'%(p*100,(1-p)*total()[0]+p*25/(1+R)**2))
