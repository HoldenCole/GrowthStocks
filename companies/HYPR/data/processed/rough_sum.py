"""Rough sum for Hyperfine, 26 December 2026. All inputs were written before the first run, unless rough_sum.md lists a change. $ millions, shares in millions, years end in December.
Run from the repo root: python3 companies/HYPR/data/processed/rough_sum.py"""
import csv,sys
from pathlib import Path
H=Path(__file__).resolve().parent; ROOT=H.parents[3]; sys.path.insert(0,str(ROOT/'shared/scripts'))
from fair_multiple import look,peers
import half
PRICE,R=.539,.12
IND=peers(H/'industry_peers.csv')[0]; MODE='industry'
S26=20.6                        # nine months 13.767 plus 6.83 in Q4; guide 20 to 22, consensus 20.4
CASH0,DEBT=37.872-4.9,15.0      # 30 September cash less about 4.9 in Q4 (guide 26 to 28 for the year, 22.4 used in nine months)
S0=91.144+15.055+5.823          # both share classes plus share units
OPT=((15.543,1.37),(4.257,1.33),(.5625,1.20))   # options and warrants, counted for the gain above their price
RATE=.108; FEE=.75; REPAY=[0,0,0,.75,.25]       # about 0.4 a quarter of interest; interest only for 48 months from March 2026; 5% final fee
DISC=.25                        # last three routes: public sale 43% below the last price, direct sale with free warrants, sales at market about 4%
MINCASH=8.0
YEARS=[2027,2028,2029,2030,2031]
C={ # growth; gross margin; costs besides product with stock pay (2026 pace is 42.6); stock pay in them; growth in year six
'Bad':dict(odds=.50,g=[.08,.03,.03,.03,.03],g6=.03,gm=[.52,.52,.52,.52,.52],opex=[39,33,28,26,26],sbc=[3,2.4,2,2,2],minsh=1.5,bearx=.5),
'Middle':dict(odds=.35,g=[.25,.24,.22,.19,.17],g6=.14,gm=[.55,.57,.58,.59,.60],opex=[42,42,42.5,43.5,45],sbc=[3.6,3.6,3.7,3.8,4],minsh=1.3,bearx=1),
'Good':dict(odds=.15,g=[.40,.42,.38,.32,.27],g6=.22,gm=[.57,.60,.62,.63,.64],opex=[44,47,51,56,61],sbc=[4,4.5,5,5.5,6],minsh=1.2,bearx=1)}
def multiple(g5,g6,gm,om,mode=None):
    m=mode or MODE; f=look(g5,g6,gm,om)['middle']
    return look(g5,g6,gm,om,IND)['middle'] if m=='industry' else f if m=='formula' else f*.26 if m=='tiny' else float(m)
def run(n,mult=1.0,disc=None,mode=None,shift=0.0,costs=0.0):
    c=C[n]; disc=DISC if disc is None else disc; s=S26; sales=[]; ebit=[]; base=[]
    for i in range(5):
        p=s; s*=1+c['g'][i]+shift; op=s*c['gm'][i]-c['opex'][i]*(1+costs); sales.append(s); ebit.append(op)
        base.append(op+c['sbc'][i]+.5-.4-.25*(s-p))      # wear and tear .5 back, equipment .4, a quarter of added sales tied up in stock and unpaid bills
    g5=sales[4]/sales[3]-1; om=ebit[4]/sales[4]; x=multiple(g5,c['g6'],c['gm'][4],om,mode)*(1 if (mode=='tiny') else c['bearx'])*mult; p5=PRICE
    for _ in range(3000):
        sh=S0; cash=CASH0; left=DEBT; raised=0; rows=[]
        for i in range(5):
            px=max(.02,PRICE+(p5-PRICE)*(i+.5)/5); pay=DEBT*REPAY[i]; flow=base[i]-RATE*(left-pay/2)-pay-(FEE if i==4 else 0)+.03*max(0,cash); left-=pay
            cash+=flow; new=max(0,MINCASH-cash); cash+=new; raised+=new; sh+=new/(px*(1-disc))+c['sbc'][i]/px; rows.append((YEARS[i],sales[i],ebit[i],flow,new,cash,sh,px))
        q0=max(.01,(x*sales[4]+cash)/sh); extra=max(0,c['minsh']*S0-sh); cash+=extra*min((PRICE+p5)/2,q0); sh+=extra
        w=sum(k*max(0,1-e/max(p5,.01)) for k,e in OPT)
        q=max(.01,(x*sales[4]+cash)/(sh+w))
        if abs(q-p5)<1e-7: break
        p5=.9*p5+.1*q
    return dict(om=om,x=x,p5=p5,v=p5/(1+R)**5,sales=sales,sh=sh+w,cash=cash,raised=raised,rows=rows)
IDEA=dict(odds=.03,sales=500.0,om=.20,sh=330.0)  # a brain scanner at the bedside becomes normal care: about 1,100 machines a year at $350,000 plus $115M of service in 2036
def total(mult=1.0,odds=None,io=None,mode=None,**k):
    io=IDEA['odds'] if io is None else io; o=odds or {n:C[n]['odds'] for n in C}; r={n:run(n,mult,mode=mode,**k) for n in C}
    ix=multiple(.15,.12,.65,IDEA['om'],mode)*mult; p10=ix*IDEA['sales']/IDEA['sh']; iv=p10/(1+R)**10; three=sum(o[n]*r[n]['v'] for n in C)
    return (1-io)*three+io*iv,(1-io)*sum(o[n]*r[n]['p5'] for n in C)+io*iv*(1+R)**5,three,p10,iv,ix
def zone(**k):
    t=total(**k); lo=total(.75,**k)[0]; hi=total(1.5,**k)[0]; cap=t[1]/1.07**5; return lo,t[0],min(hi,cap),hi,cap
def word(z):
    lo,v,top=z[:3]; return 'Buy more' if PRICE<=.75*top else 'Start buying' if PRICE<=top else 'Watch' if PRICE<=1.25*top else 'Avoid'
if __name__=='__main__':
    ev=PRICE*S0+15-37.872; print(f'shares {S0:.2f}, value {PRICE*S0:.1f}, EV {ev:.1f} = {ev/19.06:.2f} x last 12 months, {ev/S26:.2f} x 2026; industry ratio {IND:.3f}'); out=[]
    for n in C:
        r=run(n); print(f"\n{n}: {C[n]['odds']:.0%} margin {r['om']:.1%} multiple {r['x']:.2f} EV {r['x']*r['sales'][4]:.0f} cash {r['cash']:.1f} raised {r['raised']:.1f} shares {r['sh']:.0f} ({r['sh']/S0:.2f}x) 2031 price {r['p5']:.3f} ({r['p5']/PRICE:.2f}x) today {r['v']:.3f}")
        for a in r['rows']: print('  ',a[0],*('%.2f'%b for b in a[1:])); out.append([n]+[round(b,3) for b in a])
    csv.writer(open(H/'rough_sum.csv','w',newline='')).writerows([['case','year','sales','operating_result','cash_flow_after_loan','shares_sold_for','cash_end','shares','price_path']]+out)
    t=total(); print('\nthree cases %.3f; with idea %.3f; idea price 2036 %.2f, today %.2f, multiple %.2f'%(t[2],t[0],t[3],t[4],t[5])); T=[]
    def f(l,z): print(f'{l:58} low {z[0]:.2f} fair {z[1]:.2f} top {z[2]:.2f} (hi {z[3]:.2f}, 7% {z[4]:.2f}) {word(z)}'); T.append([l]+[round(a,3) for a in z]+[word(z)])
    od=lambda a,b,c:dict(Bad=a,Middle=b,Good=c)
    f('RANGE',zone())
    f('next report good',zone(odds=od(.42,.38,.20))); f('next report weak',zone(odds=od(.62,.29,.09)))
    f('no industry ratio',zone(mode='formula')); f('0.26 of the formula, like nine tiny device companies',zone(mode='tiny')); f('1.7 times sales, about today, bad case half',zone(mode='1.7')); f('2.8 times sales, bad case half',zone(mode='2.8')); f('4 times sales, bad case half',zone(mode='4'))
    f('no big idea',zone(io=0)); f('big idea at 5%',zone(io=.05)); f('shares sold 10% under the price',zone(disc=.10)); f('shares sold 40% under the price',zone(disc=.40))
    f('sales grow 5 points a year faster',zone(shift=.05)); f('sales grow 5 points a year slower',zone(shift=-.05)); f('costs 10% higher',zone(costs=.10)); f('costs 10% lower',zone(costs=-.10))
    f('odds 40/40/20',zone(odds=od(.40,.40,.20))); f('odds 60/30/10',zone(odds=od(.60,.30,.10)))
    for r in(.10,.15): R=r; f(f'yearly return asked {r:.0%}',zone())
    R=.12
    csv.writer(open(H/'rough_sum_tests.csv','w',newline='')).writerows([['test','bottom','fair_value','top','fair_at_high_multiples','price_for_7pct_a_year','word']]+T)
    x={n:half.lost(run(n)['p5']/PRICE,'loser') for n in C}; own=sum(C[n]['odds']*x[n] for n in C); print('lost half own %.2f record .52 middle %.2f'%(own,(own+.52)/2))
