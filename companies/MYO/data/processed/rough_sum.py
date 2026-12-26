"""Rough sum for Myomo, written 26 December 2026. Every input is in this file and was written before the first run, except DISC. $ millions, shares in millions, years end in December.
Run from the repo root: python3 companies/MYO/data/processed/rough_sum.py"""
import csv,math,statistics,sys
from pathlib import Path
H=Path(__file__).resolve().parent; ROOT=H.parents[3]; sys.path.insert(0,str(ROOT/'shared/scripts'))
from fair_multiple import look,peers
import half
PRICE,R,Y5=.84,.12,5.0
BILLERS=1.63                                   # multiple_decision.md
IND=peers(H/'industry_peers.csv')[0]           # used only in a test
MODE='billers'
S26=34.148+12.4                                # nine months reported plus the middle of the implied Q4 guide (11.85 to 12.85) = 46.55
CASH0,DEBT0=11.946-.4,12.5+.406                # 30 September cash less about 0.4 of use in Q4; loan and its 3.25% final fee
S0=40.099+3.763+1.765                          # common, prepaid warrants, share units
WAR,WARX=1.367,.96; CONV,CONVX=3.0,1.15        # lender's warrant; loan part that turns into 2.609 shares
RATE=.12                                       # my assumption for the loan rate
DISC=.25                                       # changed after the first run (was .10): its two sales under $1 were 31% and 20% below the last price
MINCASH=4.0                                    # covenant is 2.5; a little room
EQUITY=6.0                                     # shares sold in 2027 in every case: equity is 2.75 against the exchange's 6.0
REPAY=[.29,.50,.21,0,0]                        # loan: 24 equal parts from June 2027
YEARS=[2027,2028,2029,2030,2031]
C={ # growth, gross margin, costs besides product (2026 pace is 42 with stock pay), stock pay inside those costs, growth in year six
'Bad':dict(odds=.47,g=[-.08,-.08,-.04,0,.02],g6=.02,gm=[.68,.67,.66,.66,.66],opex=[37,33,30,29,29],sbc=[2.2,2.0,1.8,1.8,1.8],minsh=1.5,bearx=.5,conv=False),
'Middle':dict(odds=.36,g=[.10,.12,.12,.11,.10],g6=.09,gm=[.72,.72,.73,.73,.73],opex=[42,44.5,47.5,51,54.5],sbc=[2.6,2.8,3.0,3.2,3.4],minsh=1.3,bearx=1,conv=True),
'Good':dict(odds=.17,g=[.18,.22,.21,.19,.17],g6=.15,gm=[.72,.73,.74,.75,.75],opex=[43.5,48,54,61,68],sbc=[3,3.4,3.8,4.2,4.6],minsh=1.2,bearx=1,conv=True)}
def multiple(g5,g6,gm,om,mode=None):
    f=look(g5,g6,gm,om)['middle']; m=mode or MODE
    return math.sqrt(BILLERS*f) if m=='billers' else look(g5,g6,gm,om,IND)['middle'] if m=='industry' else f*.26 if m=='tiny' else f if m=='formula' else float(m)
def run(n,mult=1.0,shift=0.0,disc=DISC,equity=None,price=None,mode=None):
    c=C[n]; P0=PRICE if price is None else price; eq=EQUITY if equity is None else equity; s=S26; sales=[]; ebit=[]; base=[]
    for i in range(5):
        p=s; s*=1+c['g'][i]+shift; op=s*c['gm'][i]-c['opex'][i]-(shift*0); sales.append(s); ebit.append(op); base.append(op+c['sbc'][i]+1.4-1.0-.15*(s-p))   # 1.4 wear and tear added back, 1.0 equipment, 15% of added sales tied up
    g5=sales[4]/sales[3]-1; om=ebit[4]/sales[4]; x=multiple(g5,c['g6'],c['gm'][4],om,mode)*(c['bearx'] if (mode or MODE)!='tiny' else 1)*mult; p5=P0
    for _ in range(400):
        principal=DEBT0-(CONV if c['conv'] and p5>CONVX else 0); left=principal; sh=S0+(CONV/CONVX if c['conv'] and p5>CONVX else 0); cash,raised,rows=CASH0,0,[]
        for i in range(5):
            px=P0+(p5-P0)*(i+.5)/5; pay=principal*REPAY[i]; flow=base[i]-RATE*(left-pay/2)-pay+.02*max(0,cash); left-=pay; cash+=flow; new=max(eq if i==0 else 0,MINCASH-cash); cash+=new; raised+=new; add=new/(px*(1-disc))+c['sbc'][i]/px; sh+=add
            rows.append((YEARS[i],sales[i],ebit[i],flow,new,cash,sh,px))
        q0=max(.02,(x*sales[4]+cash)/sh); extra=max(0,c['minsh']*S0-sh); cash+=extra*min((P0+p5)/2,q0); sh+=extra
        w=WAR*max(0,1-WARX/max(p5,.01)) if p5>WARX else 0
        q=max(.02,(x*sales[4]+cash)/(sh+w))
        if abs(q-p5)<1e-8: break
        p5=(p5+q)/2
    return dict(g5=g5,om=om,x=x,p5=p5,v=p5/(1+R)**Y5,sales=sales,sh=sh+w,cash=cash,raised=raised,rows=rows,ev=x*sales[4])
IDEA=dict(odds=.03,sales=400.0,om=.20,sh=80.0)  # the arm brace becomes normal care after a stroke: about 7,000 a year in 2036 at a lower price than today
IDEA['x']=multiple(.15,.12,.70,.20); IDEA['p10']=IDEA['x']*IDEA['sales']/IDEA['sh']
def total(mult=1.0,odds=None,io=None,**k):
    o=odds or {n:C[n]['odds'] for n in C}; io=IDEA['odds'] if io is None else io; r={n:run(n,mult,**k) for n in C}; iv=IDEA['p10']*mult/(1+R)**10; ip5=iv*(1+R)**5
    three=sum(o[n]*r[n]['v'] for n in C); return (1-io)*three+io*iv,(1-io)*sum(o[n]*r[n]['p5'] for n in C)+io*ip5,three
def zone(**k):
    v,p5,_=total(**k); lo=total(.75,**k)[0]; hi=total(1.5,**k)[0]; cap=p5/1.07**5; return lo,v,min(hi,cap),hi,cap
if __name__=='__main__':
    ev=PRICE*S0-11.946+12.5; print(f'shares {S0:.2f}; value of the company {ev:.1f} = {ev/45.5:.2f} times sales; with leases {(ev+7.77)/45.5:.2f}; industry ratio {IND:.2f}')
    out=[]
    for n in C:
        r=run(n); print(f"\n{n}: odds {C[n]['odds']:.0%} margin {r['om']:.1%} multiple {r['x']:.2f} value {r['ev']:.0f} cash {r['cash']:.1f} raised {r['raised']:.1f} shares {r['sh']:.1f} ({r['sh']/S0:.2f}x) price 2031 {r['p5']:.2f} ({r['p5']/PRICE:.2f}x) today {r['v']:.2f}")
        for a in r['rows']: print('   ',a[0],*('%.2f'%b for b in a[1:])); out.append([n]+[round(b,2) for b in a])
    csv.writer(open(H/'rough_sum.csv','w',newline='')).writerows([['case','year','sales','operating_result','cash_flow_after_loan','shares_sold_for','cash_end','shares','price_path']]+out)
    print('\nidea',{k:round(v,2) for k,v in IDEA.items()},'today %.2f'%(IDEA['p10']/(1+R)**10)); print('three cases %.2f, with idea %.2f'%(total()[2],total()[0]))
    T=[]
    def f(t,z): print(f'{t:56} low {z[0]:.2f} fair {z[1]:.2f} top {z[2]:.2f} (high multiples {z[3]:.2f}, 7% test {z[4]:.2f})'); T.append([t]+[round(a,2) for a in z])
    f('RANGE',zone())
    f('Q4 report strong',zone(odds=dict(Bad=.36,Middle=.42,Good=.22))); f('Q4 report weak',zone(odds=dict(Bad=.56,Middle=.31,Good=.13)))
    f('sales grow 5 points a year faster',zone(shift=.05)); f('sales grow 5 points a year slower',zone(shift=-.05))
    f("guide's usual route: formula with the industry ratio",zone(mode='industry')); f('tiny growing device companies: 0.26 of the formula',zone(mode='tiny'))
    f("the billers' own 1.41 today, bad case half",zone(mode='1.41')); f('no exception, no industry ratio (as in the quick sum)',zone(mode='formula')); f("today's 0.85 times sales in every case, bad case half",zone(mode='.85'))
    f('no big idea',zone(io=0)); f('shares sold 10% under the price (first run)',zone(disc=.10)); f('15 of shares sold in 2027',zone(equity=15)); f('no shares sold for the exchange rule',zone(equity=0)); f('odds of the quick sum 40/42/18',zone(odds=dict(Bad=.40,Middle=.42,Good=.18))); f('bad case at 60%',zone(odds=dict(Bad=.60,Middle=.28,Good=.12)))
    for r in(.10,.15): R=r; f(f'yearly return asked {r:.0%}',zone())
    R=.12
    # added after the first run: five more tests, no input changed
    t=total(); b=run('Bad'); k=.97*C['Bad']['odds']; g=lambda m:(total(m)[0]-k*run('Bad',m)['v']); lo,mid,hi=g(.75),g(1),g(1.5); cap=(t[1]-k*b['p5'])/1.07**5; f('bad case ends worthless',(lo,mid,min(hi,cap),hi,cap))
    f('middle case stays at 5% growth a year',(lambda sv:(C['Middle'].update(g=[.05]*5,g6=.05),zone(),C['Middle'].update(sv))[1])(dict(g=C['Middle']['g'],g6=C['Middle']['g6'])))
    old={n:list(C[n]['g']) for n in C}
    for n,v in(('Bad',-.15),('Middle',0),('Good',.10)): C[n]['g'][0]=v
    f('2027 as the funnel says today (-15%, 0%, +10%)',zone())
    f("both: weak 2027 and the billers' own 1.41",zone(mode='1.41'))
    for n in C: C[n]['g']=old[n]
    a,z=.3,3.0
    for _ in range(40):
        m=(a+z)/2; a,z=(m,z) if zone(mode=str(m))[2]<PRICE else (a,m)
    print('the top of the range equals the price when buyers pay %.2f times sales in 2031 (bad case half)'%m)
    for n in C:
        r=run(n,equity=0); c0=CASH0; print(n,'cash at the end of 2027 with no shares sold: %.1f, use %.1f'%(CASH0+r['rows'][0][3],-r['rows'][0][3]), 'use in 2028 %.1f'%-r['rows'][1][3])
    csv.writer(open(H/'rough_sum_tests.csv','w',newline='')).writerows([['test','bottom','fair_value','top','fair_at_high_multiples','price_for_7pct_a_year']]+T)
    x={n:half.lost(run(n)['p5']/PRICE,'loser') for n in C}; own=sum(C[n]['odds']*x[n] for n in C); print('lost half: own %.2f, record .52, middle %.2f'%(own,(own+.52)/2))
    for m,t in((.61,'Nevro 2025'),(1.1,'Hanger 2022'),(2.5,'IRRAS 2025'),(4.7,'Paragon 28 2025')): print('sale today at %.2f times sales: %.2f a share (%s)'%(m,(m*45.5-.55)/S0,t))
