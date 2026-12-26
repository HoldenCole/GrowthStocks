"""Rough sum for FlexQube, 26 December 2026. Every input is in this file. SEK millions, shares in millions, years end 30 September.
Run from the repo root: python3 companies/FLEXQ/data/processed/rough_sum.py"""
import csv,statistics,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[4]; sys.path.insert(0,str(ROOT/'shared/scripts'))
from fair_multiple import look,peers
import half
HERE=Path(__file__).parent
PRICE,R,Y5=31.70,.12,5.0
IND=peers(HERE/'industry_peers.csv')[0]
CASH0,DEBT,MINCASH=47.064,30.0+12.607+2.056-10.001,20.0          # 30 September 2026; DEBT = overdraft, loans, finance leases less the pledged deposit
S0=17.22036+.020*(1-23.62/PRICE)+.088*(1-15.59/PRICE)             # shares plus warrants under the price (treasury method)
LTM,LOSS0,VAR,WC,DEV=352.454,167.0,.12,.20,2.0
YEARS=[2027,2028,2029,2030,2031]
C={
'Bad':dict(odds=.48,own=[115,118,121,125,129],big=[100,30,25,20,20],mat=.48,fix=[100,84,76,77,79],intr=6,g6=.03,minsh=1.5,bearx=.5),
'Middle':dict(odds=.35,own=[135,150,167,185,204],big=[200,240,230,240,250],mat=.50,fix=[104*1.07**i for i in range(5)],intr=6,g6=.08,minsh=1.3,bearx=1),
'Good':dict(odds=.17,own=[150,200,270,360,460],big=[300,450,600,720,820],mat=.52,fix=[104,140,190,245,290],intr=8,g6=.15,minsh=1.2,bearx=1)}
def run(n,mult=1.0,bigx=1.0,gmx=0.0,price=None):
    c=C[n]; P0=PRICE if price is None else price; prev,loss=LTM,LOSS0; sales=[];ebit=[];base=[]
    for i in range(5):
        s=c['own'][i]+c['big'][i]*bigx; op=s*(1-c['mat']-VAR+gmx)-c['fix'][i]; pre=op-c['intr']; use=min(loss,max(0,pre)); loss+=max(0,-pre)-use; tax=.21*max(0,pre-use)
        sales.append(s); ebit.append(op-DEV); base.append(pre-tax-DEV-WC*(s-prev)); prev=s
    g5=sales[4]/sales[3]-1; om=ebit[4]/sales[4]; L=look(g5,c['g6'],1-c['mat']-VAR+gmx,om,IND)['middle']*c['bearx']*mult; p5=P0
    for _ in range(400):
        sh,cash,raised,rows=S0,CASH0,0,[]
        for i in range(5):
            px=P0+(p5-P0)*(i+.5)/5; cash+=base[i]; new=max(0,MINCASH-cash); cash+=new; raised+=new; sh+=new/(px*.9); rows.append((YEARS[i],c['own'][i],c['big'][i]*bigx,sales[i],ebit[i],base[i],new,cash,sh,px))
        q0=max(.05,(L*sales[4]+cash-DEBT)/sh); extra=max(0,c['minsh']*S0-sh); xp=min((P0+p5)/2,q0); cash+=extra*xp; sh+=extra
        q=max(.05,(L*sales[4]+cash-DEBT)/sh)
        if abs(q-p5)<1e-7: break
        p5=(p5+q)/2
    return dict(g5=g5,om=om,x=L,p5=p5,v=p5/(1+R)**Y5,sales=sales,sh=sh,cash=cash,raised=raised,rows=rows,ev=L*sales[4],extra=extra*xp)
IDEA=dict(odds=.04,sales=6000,om=.15,gm=.38,g=.15,sh=30.0); IDEA['x']=look(IDEA['g'],IDEA['g'],IDEA['gm'],IDEA['om'],IND)['middle']; IDEA['p10']=IDEA['x']*IDEA['sales']/IDEA['sh']
def total(mult=1.0,odds=None,io=None,**k):
    o=odds or {n:C[n]['odds'] for n in C}; io=IDEA['odds'] if io is None else io; r={n:run(n,mult,**k) for n in C}; iv=IDEA['p10']*mult/(1+R)**10; ip5=iv*(1+R)**5
    three=sum(o[n]*r[n]['v'] for n in C); return (1-io)*three+io*iv,(1-io)*sum(o[n]*r[n]['p5'] for n in C)+io*ip5,three
def zone(**k):
    v,p5,_=total(**k); lo=total(.75,**k)[0]; hi=total(1.5,**k)[0]; cap=p5/1.07**5; return lo,v,min(hi,cap),hi,cap
if __name__=='__main__':
    ev=PRICE*S0-CASH0+DEBT; print(f'industry ratio {IND:.3f}; shares {S0:.3f}; value of the company {ev:.0f} = {ev/LTM:.2f} times sales')
    out=[]
    for n in C:
        r=run(n); print(f"\n{n}: odds {C[n]['odds']:.0%} growth y5 {r['g5']:.1%} margin {r['om']:.1%} multiple {r['x']:.2f} value {r['ev']:.0f} cash {r['cash']:.1f} raised {r['raised']:.1f} extra {r['extra']:.1f} shares {r['sh']:.2f} ({r['sh']/S0:.2f}x) price 2031 {r['p5']:.2f} ({r['p5']/PRICE:.2f}x) today {r['v']:.2f}")
        for a in r['rows']: print('   ',a[0],*('%.1f'%b for b in a[1:])); out.append([n]+[round(b,2) for b in a])
    csv.writer(open(HERE/'rough_sum.csv','w')).writerows([['case','year_to_september','sales_without_large_customer','sales_large_customer','sales','operating_result','cash_flow','raised','cash_end','shares','price_path']]+out)
    print('\nidea',{k:round(v,2) for k,v in IDEA.items()},'today %.2f'%(IDEA['p10']/(1+R)**10)); print('three cases %.2f, with idea %.2f'%(total()[2],total()[0])); T=[]
    def f(t,z): print(f'{t:58} low {z[0]:.2f} fair {z[1]:.2f} top {z[2]:.2f} (high multiples {z[3]:.2f}, 7% test {z[4]:.2f})'); T.append([t]+[round(a,2) for a in z])
    f('RANGE',zone())
    yes=dict(Bad=.36,Middle=.42,Good=.22); no=dict(Bad=.72,Middle=.21,Good=.07)      # two-thirds yes, one-third no: average back to 48/35/17
    f('full order of about USD 30M signed by spring 2027',zone(odds=yes)); f('no full order by summer 2027',zone(odds=no))
    f('10 Feb 2027 report strong (Q4 sales over 90, cash up)',zone(odds=dict(Bad=.45,Middle=.37,Good=.18))); f('10 Feb 2027 report weak (Q4 sales under 60, cash down)',zone(odds=dict(Bad=.54,Middle=.31,Good=.15)))
    f('large customer buys 25% more',zone(bigx=1.25)); f('large customer buys 25% less',zone(bigx=.75)); f('gross margin 3 points higher',zone(gmx=.03)); f('gross margin 3 points lower',zone(gmx=-.03))
    f('no big idea',zone(io=0)); f('double the big idea odds',zone(io=.08)); f('odds of the quick sum 42/38/20',zone(odds=dict(Bad=.42,Middle=.38,Good=.20)))
    for r in(.10,.14): R=r; f(f'yearly return asked {r:.0%}',zone())
    R=.10; f('quick-sum odds and 10%',zone(odds=dict(Bad=.42,Middle=.38,Good=.20))); R=.12
    C['Bad']['bearx']=.8; f('bad case at 0.8 of the multiple',zone()); C['Bad']['bearx']=.5
    s=IND; IND=1.0; f('no industry discount',zone()); IND=s
    b0=C['Middle']['minsh'],C['Good']['minsh']; C['Middle']['minsh'],C['Good']['minsh']=1.6,1.4; f('more new shares: 1.6 and 1.4 times',zone()); C['Middle']['minsh'],C['Good']['minsh']=b0
    geek=1.55; m=run('Middle')
    def own(mult): t=total(mult); gap=(geek-m['x'])*mult*m['sales'][4]/m['sh']; w=(1-IDEA['odds'])*C['Middle']['odds']; return t[0]+w*gap/(1+R)**5,t[1]+w*gap
    med=statistics.median(float(a['EV/sales']) for a in csv.DictReader(open(HERE/'industry_peers.csv')))
    for geek,t in((med,"middle case at the peers' own middle, %.2f times sales"%med),(1.55,'middle case at Geekplus, 1.55 times sales')):
        lo,mid,hi=(own(k) for k in(.75,1.0,1.5)); cap=mid[1]/1.07**5; f(t,(lo[0],mid[0],min(hi[0],cap),hi[0],cap))
    # added after the first run: how much rests on the good case, and what the price needs
    f('good case at half the odds (57/35/8)',zone(odds=dict(Bad=.565,Middle=.35,Good=.085))); f('good case at half the odds and no big idea',zone(odds=dict(Bad=.565,Middle=.35,Good=.085),io=0))
    for b in [x/100 for x in range(48,90)]:
        o=dict(Bad=b,Middle=(1-b)*.35/.52,Good=(1-b)*.17/.52)
        if total(odds=o)[0]<PRICE: print('fair value falls to the price at bad odds of about %.0f%%'%(b*100)); break
    for b in [x/100 for x in range(48,95)]:
        o=dict(Bad=b,Middle=(1-b)*.35/.52,Good=(1-b)*.17/.52)
        if zone(odds=o)[2]<PRICE: print('top of the range falls to the price at bad odds of about %.0f%%'%(b*100)); break
    csv.writer(open(HERE/'rough_sum_tests.csv','w')).writerows([['test','bottom','fair_value','top','fair_at_high_multiples','price_for_7pct_a_year']]+T)
    x={n:half.lost(run(n)['p5']/PRICE,'loser') for n in C}; o=sum(C[n]['odds']*x[n] for n in C); print('lost half: own %.2f, record .52, middle %.2f'%(o,(o+.52)/2)); print({n:round(v,2) for n,v in x.items()})
