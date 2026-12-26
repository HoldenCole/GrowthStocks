"""Rough sum for Sensirion, 26 December 2026. Every input is in this file. CHF millions, shares in millions, years end 31 December.
Run from the repo root: python3 companies/SENS/data/processed/rough_sum.py"""
import csv,statistics,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[4]; sys.path.insert(0,str(ROOT/'shared/scripts'))
from fair_multiple import look,peers
import half
HERE=Path(__file__).parent
PRICE,R,S0,CASH0,LTM,S26=84.20,.10,15.62,81.7,336.8,357.0
IND=peers(HERE/'industry_peers.csv')[0]
TAX,SPEND,WRITE,WC,LUMI,H2=.16,.085,.065,.25,5.0,12.0-17.0
ROOM=[17,6,0,0,0]; YEARS=[2027,2028,2029,2030,2031]; BEARX=.8
C={
'Bad':dict(odds=.35,sales=[330,310,335,355,375],om=[.07,0,.03,.04,.05],gm=.48,g6=.04,sh=1.06,x=1),
'Middle':dict(odds=.47,sales=[392,424,458,495,534],om=[.129,.128,.127,.126,.125],gm=.515,g6=.075,sh=1.03,x=1),
'Good':dict(odds=.18,sales=[405,463,525,595,672],om=[.138,.146,.154,.162,.17],gm=.53,g6=.12,sh=1.03,x=1)}
def run(n,mult=1.0,salesx=1.0,dom=0.0,fix=None,shx=None):
    c=C[n]; prev,cash=S26,CASH0+H2; rows=[]
    for i,y in enumerate(YEARS):
        s=c['sales'][i]*salesx; op=s*(c['om'][i]+dom); fl=op-TAX*max(0,op)+s*(WRITE-SPEND+.006)-ROOM[i]-WC*(s-prev)-LUMI; cash+=fl; rows.append((y,s,op,fl,cash)); prev=s
    # .006: development on the balance sheet is already taken off the margin, so it is not taken off cash twice
    s=rows[-1][1]; g5=c['sales'][4]/c['sales'][3]-1; om=c['om'][4]+dom
    x=(fix if fix and n!='Bad' else look(g5,c['g6'],c['gm']+dom,om,IND)['middle']*(BEARX if n=='Bad' else 1))*mult
    sh=S0*(shx or c['sh']); p=max(.05,(x*s+cash)/sh)
    return dict(g5=g5,om=om,x=x,ev=x*s,cash=cash,sh=sh,p5=p,v=p/(1+R)**5,rows=rows,s=s)
IDEA=dict(odds=.03,sales=1300,om=.20,gm=.53,g=.10,sh=16.5,cash=600)
def idea(mult=1.0): return (look(IDEA['g'],IDEA['g'],IDEA['gm'],IDEA['om'],IND)['middle']*mult*IDEA['sales']+IDEA['cash'])/IDEA['sh']
def total(mult=1.0,odds=None,io=None,**k):
    o=odds or {n:C[n]['odds'] for n in C}; io=IDEA['odds'] if io is None else io; r={n:run(n,mult,**k) for n in C}; iv=idea(mult)/(1+R)**10
    three=sum(o[n]*r[n]['v'] for n in C); return (1-io)*three+io*iv,(1-io)*sum(o[n]*r[n]['p5'] for n in C)+io*iv*(1+R)**5,three
def zone(**k):
    v,p5,_=total(**k); lo=total(.75,**k)[0]; hi=total(1.5,**k)[0]; cap=p5/1.07**5; return lo,v,min(hi,cap),hi,cap
def O(a,b,c): return dict(Bad=a,Middle=b,Good=c)
if __name__=='__main__':
    ev=PRICE*S0-CASH0; print(f'industry ratio {IND:.3f}; company value {ev:.0f} = {ev/LTM:.2f} times last twelve months, {ev/S26:.2f} times 2026'); out=[]
    for n in C:
        r=run(n); print(f"\n{n}: odds {C[n]['odds']:.0%} growth y5 {r['g5']:.1%} margin {r['om']:.1%} multiple {r['x']:.2f} value {r['ev']:.0f} cash {r['cash']:.1f} shares {r['sh']:.2f} price 2031 {r['p5']:.2f} ({r['p5']/PRICE:.2f}x) today {r['v']:.2f}")
        for a in r['rows']: print('   ',a[0],*('%.1f'%b for b in a[1:])); out.append([n]+[round(b,2) for b in a])
    csv.writer(open(HERE/'rough_sum.csv','w')).writerows([['case','year','sales_chf_m','operating_result_chf_m','cash_flow_chf_m','net_cash_end_chf_m']]+out)
    print('\nidea price 2036 %.2f, multiple %.2f, today %.2f'%(idea(),look(IDEA['g'],IDEA['g'],IDEA['gm'],IDEA['om'],IND)['middle'],idea()/(1+R)**10)); print('three cases %.2f, with idea %.2f'%(total()[2],total()[0])); T=[]
    def f(t,z): print(f'{t:62} low {z[0]:.2f} fair {z[1]:.2f} top {z[2]:.2f} (high multiples {z[3]:.2f}, 7% test {z[4]:.2f})'); T.append([t]+[round(a,2) for a in z])
    f('RANGE',zone())
    f('16 March 2027 report strong',zone(odds=O(.28,.49,.23))); f('16 March 2027 report weak',zone(odds=O(.47,.41,.12)))
    f('franc 10% stronger, half won back (sales -9.5%, margin -3 points)',zone(salesx=.905,dom=-.03)); f('franc 10% weaker, half given away (sales +9.5%, margin +3)',zone(salesx=1.095,dom=.03))
    f('franc 10% stronger, nothing won back (margin -5.7 points)',zone(salesx=.905,dom=-.057))
    f('margin 2 points higher',zone(dom=.02)); f('margin 2 points lower',zone(dom=-.02)); f('no big idea',zone(io=0)); f('good case at half the odds (39.5/51.5/9)',zone(odds=O(.395,.515,.09)))
    f('odds of the quick sum, 35/43/17 plus 5% idea',zone(odds=O(.35/.95,.43/.95,.17/.95),io=.05)); f('shares 1.2 times in every case, no money in',zone(shx=1.2))
    for r in(.09,.12): R=r; f(f'yearly return asked {r:.0%}',zone())
    R=.10; s=IND; IND=1.0; f('no industry discount',zone()); IND=s
    med=statistics.median(float(a['EV/sales']) for a in csv.DictReader(open(HERE/'industry_peers.csv')))
    f('middle and good case at the peers own middle, %.2f times sales'%med,zone(fix=med))
    # added after the first run: today's dollar, the quick sum's sales, the company's own plan, and what the price needs
    f('dollar stays at CHF 0.865 (sales +6%, margin +2 points)',zone(salesx=1.06,dom=.02))
    keep={n:C[n]['sales'] for n in C}
    for n,e in(('Bad',430),('Middle',600),('Good',780)): C[n]['sales']=[S26*(e/S26)**((i+1)/5) for i in range(5)]
    f("the quick sum's 2031 sales (430, 600, 780), my margins",zone()); C.update({n:dict(C[n],sales=keep[n]) for n in C})
    for b in [i/100 for i in range(35,-1,-1)]:
        o=O(b,(1-b)*.47/.65,(1-b)*.18/.65)
        if zone(odds=o)[2]>=PRICE: print('top reaches the price at bad odds of %.0f%%'%(b*100)); break
    for b in [i/100 for i in range(35,-1,-1)]:
        o=O(b,(1-b)*.47/.65,(1-b)*.18/.65)
        if total(odds=o)[0]>=PRICE: print('fair value reaches the price at bad odds of %.0f%%'%(b*100)); break
    print('expected price 2031 %.2f, yearly return from today %.1f%%'%(total()[1],100*((total()[1]/PRICE)**.2-1)))
    x={n:half.lost(run(n)['p5']/PRICE,'recent') for n in C}; o=sum(C[n]['odds']*x[n] for n in C); rec=half.RECORD['earns money, but lost money within the last three years']; print('lost half: own %.3f, record %.2f, middle %.3f'%(o,rec,(o+rec)/2))
    csv.writer(open(HERE/'rough_sum_tests.csv','w')).writerows([['test','bottom','fair_value','top','fair_at_high_multiples','price_for_7pct_a_year']]+T)
