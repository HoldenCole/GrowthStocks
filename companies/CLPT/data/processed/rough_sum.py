"""Rough sum for ClearPoint Neuro, 26 December 2026. Every input is in this file. USD millions, shares in millions.
Run from the repo root: python3 companies/CLPT/data/processed/rough_sum.py"""
import csv,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[4]; sys.path.insert(0,str(ROOT/'shared/scripts'))
from fair_multiple import look,peers
PRICE,R,Y5=7.01,.12,5.0
IND=peers(Path(__file__).with_name('industry_peers.csv'))[0]      # 36 device companies, the list another model here had fixed before this work, copied whole
CASH0,MINCASH=46.184,15.0
YEARS=[2027,2028,2029,2030,2031]
def topup(prin,months_left,part):                                          # payment above principal that lifts the lender to a 9.5% yearly return
    q=(1.095)**.25-1; bal=prin; pv=-.98*prin
    for k in range(1,25):
        i=bal*.0825/4; cash=i/2 if k<=6 else i; bal+=i/2 if k<=6 else 0
        pv+=(cash+(part/4 if k>6 else 0))/(1+q)**k
    return bal,-pv*(1+q)**24-bal
d1,t1=topup(30,0,.00375*50); d2,t2=topup(20,0,.0015*50); DEBT=d1+d2+max(0,t1)+max(0,t2)
S0=32.054+1.0345*(1-5.96/PRICE)+1.463+.19                                    # basic 21 Oct 2026, options (treasury method), unvested stock units, IRRAS shares held back
RSU_EXP=[6.1,3.5,1.8,0,0]                                                  # stock pay already counted through the unvested units (11.4 in all)
C={
'Bad':dict(odds=.35,core=[.08,.08,.07,.07,.07],hd=[0]*5,other=[0]*5,gm=[.59,.59,.60,.60,.60],opex=[43,41,41,42,43],sbc=[7.5,6.5,6,6,6],g6=.06,minsh=1.5,bearx=.5),
'Middle':dict(odds=.34,core=[.12,.12,.11,.11,.10],hd=[22,112,225,338,450],other=[0]*5,gm=[.60,.61,.62,.63,.63],opex=[46,48,50.5,53,56],sbc=[8,8.5,9,9.5,10],g6=.11,minsh=1.3,bearx=1),
'Good':dict(odds=.13,core=[.15,.16,.16,.15,.14],hd=[37,220,513,807,1100],other=[0,0,0,200,1500],gm=[.61,.63,.65,.66,.67],opex=[47,51,57,64,73],sbc=[8,9,10,11,12],g6=.28,minsh=1.2,bearx=1)}
# Huntington patients, all countries, changed 26 December 2026 after uniQure's own model and its outside review (companies/QURE/data/skeptic_raw.md): 2031 was 600 middle and 1,500 good, now 450 and 1,100.
# Earlier years are scaled by the same factor. 'Few' is the bad case plus 80 patients in 2031, on the middle case's ramp. After an approval: 18 of 60 points few, 29 middle, 13 good, as in that review.
C={'Bad':C['Bad'],'Few':dict(C['Bad'],odds=.18,hd=[4,20,40,60,80]),'Middle':C['Middle'],'Good':C['Good']}
SALES26,HD_FEE,OTHER_FEE,CAPEX,DA=48.8,.020,.015,[3,1.5,1.5,1.5,2],2.5
def run(n,mult=1.0,fee=HD_FEE,cash_worse=1.0):
    c=C[n]; core=SALES26; rows=[]; sales=[]
    for i in range(5):
        core*=1+c['core'][i]; sales.append(core+c['hd'][i]*fee+c['other'][i]*OTHER_FEE)
    g5=sales[4]/sales[3]-1; om=(sales[4]*c['gm'][4]-c['opex'][4]-c['sbc'][4]-DA)/sales[4]
    L=look(g5,c['g6'],c['gm'][4],om,IND)['middle']*c['bearx']*mult
    p5=PRICE
    for _ in range(200):                                                   # new shares sell on an even path from today's price to the case's own year-five price, less 10%
        sh,cash,raised,rows,prev=S0,CASH0-5.5,0,[],SALES26
        for i in range(5):
            px=PRICE+(p5-PRICE)*(i+.5)/5
            flow=sales[i]*c['gm'][i]-c['opex'][i]-CAPEX[i]-.15*(sales[i]-prev)-4.3-.26+.03*cash; flow=flow*cash_worse if flow<0 else flow
            cash+=flow; new=max(0,MINCASH-cash); cash+=new; raised+=new
            sh+=new/(px*.9)+max(0,c['sbc'][i]-RSU_EXP[i])/px; prev=sales[i]
            rows.append((YEARS[i],sales[i],flow,new,cash,sh,px))
        extra=max(0,c['minsh']*S0-sh); cash+=extra*(PRICE+(p5-PRICE)*.5)*.9; sh+=extra      # at least as many new shares as past companies issued, sold in the middle of the path
        q=max(.05,(L*sales[4]+cash-DEBT)/sh)
        if abs(q-p5)<1e-7: break
        p5=(p5+q)/2
    return dict(n=n,g5=g5,om=om,x=L,p5=p5,v=p5/(1+R)**Y5,sales=sales,sh=sh,cash=cash,raised=raised,rows=rows,ev=L*sales[4])
IDEA=dict(odds=.03,sales=500.,om=.25,x=look(.15,.12,.70,.25,IND)['middle'],sh=62.)   # management's own goal: 200 from today's lines and 300 from 20,000 cell and gene cases, reached in 2036
IDEA['p10']=(IDEA['x']*IDEA['sales'])/IDEA['sh']; IDEA['v']=IDEA['p10']/(1+R)**10
def total(mult=1.0,odds=None,io=None,**k):
    o=odds or {n:C[n]['odds'] for n in C}; io=IDEA['odds'] if io is None else io; r={n:run(n,mult,**k) for n in C}
    iv=IDEA['v']*mult; ip5=iv*(1+R)**5
    return (1-io)*sum(o[n]*r[n]['v'] for n in C)+io*iv,(1-io)*sum(o[n]*r[n]['p5'] for n in C)+io*ip5,sum(o[n]*r[n]['v'] for n in C)
def zone(**k):
    v,p5,_=total(**k); lo=total(.75,**k)[0]; hi=total(1.5,**k)[0]; cap=p5/1.07**5; return lo,v,min(hi,cap),hi,cap
if __name__=='__main__':
    print(f'debt due 2031 with top-up {DEBT:.1f} (principal {d1+d2:.1f}); start shares {S0:.2f}; industry ratio {IND:.2f}')
    out=[]
    for n in C:
        r=run(n); print(f"\n{n}: odds {C[n]['odds']:.0%} growth y5 {r['g5']:.1%} margin {r['om']:.1%} multiple {r['x']:.2f} company value {r['ev']:.0f} cash {r['cash']:.1f} shares {r['sh']:.1f} ({r['sh']/S0:.2f}x) raised {r['raised']:.0f} price 2031 {r['p5']:.2f} ({r['p5']/PRICE:.2f}x) today {r['v']:.2f}")
        for a in r['rows']: print('   ',a[0],*('%.1f'%b for b in a[1:5]),'%.1f'%a[5],'%.2f'%a[6]); out.append([n]+[round(b,2) for b in a])
    csv.writer(open(Path(__file__).with_name('rough_sum.csv'),'w')).writerows([['case','year','sales','cash_flow','raised','cash_end','shares','price_path']]+out)
    print('\nidea',{k:round(v,2) for k,v in IDEA.items()})
    print('weighted three cases %.2f; with idea %.2f'%(total()[2],total()[0]))
    f=lambda t,z:print(t,'low %.2f mid %.2f top %.2f (high multiples %.2f, 7%% test %.2f)'%z)
    f('RANGE',zone())
    win=dict(Bad=0,Few=.18/.60,Middle=.29/.60,Good=.13/.60); f('approved',zone(odds=win,io=.05)); lose=dict(Bad=.35/.40,Few=0,Middle=.05/.40,Good=0); f('refused',zone(odds=lose,io=0))
    f('fee 25k',zone(fee=.025)); f('fee 40k',zone(fee=.040)); f('cash use +30%',zone(cash_worse=1.3)); f('ten points from bad to good',zone(odds=dict(Bad=.25,Few=.18,Middle=.34,Good=.23)))
    q3=dict(Bad=.30*.35/.53,Few=.30*.18/.53,Middle=.47,Good=.23); f('odds of the quick sum (30/47/23)',zone(odds=q3)); f('no big idea',zone(io=0)); f('double the big idea odds',zone(io=.06))
    for r in(.10,.11): R=r; IDEA['v']=IDEA['p10']/(1+R)**10; f(f'rate {r}',zone())
    R=.10; IDEA['v']=IDEA['p10']/(1+R)**10; f('quick-sum odds and 10% rate',zone(odds=q3))
    # further tests, back at the 12% rate
    R=.12; IDEA['v']=IDEA['p10']/(1+R)**10; up=(1+R)**(126/365); print('money of 1 May 2027: times %.3f'%up)
    f('approved, event-day money',tuple(a*up for a in zone(odds=win,io=.05))); f('refused, event-day money',tuple(a*up for a in zone(odds=lose,io=0)))
    for d in(-.07,.05):
        for n in C: C[n]['core'][0]+=d
        f(f'2027 core growth {d:+.0%} in every case',zone())
        for n in C: C[n]['core'][0]-=d
    print('bad and few cases lifted to 0.26 of the price: fair value +%.2f'%(.97*sum(C[n]['odds']*(.26*PRICE-run(n)['p5']) for n in('Bad','Few'))/(1+R)**5))
    import half
    x={n:half.lost(run(n)['p5']/PRICE,'loser') for n in C}; own=sum(C[n]['odds']*x[n] for n in C); print('lost half: own %.2f record .52 middle %.2f'%(own,(own+.52)/2))
    for m,t in((2.5,'IRRAS'),(4.7,'Paragon 28'),(5.9,'Silk Road'),(10,'Nalu')): print('sale at %.1f times 2026 sales, notes repaid at 125%%: %.2f a share (%s)'%(m,(m*SALES26+CASH0-62.5)/S0,t))
    for a in(.4,.6,.8):
        k=zone(odds=win,io=.05); l=zone(odds=lose,io=0); print('chance of approval %.0f%%: fair value %.2f'%(a*100,a*k[1]+(1-a)*l[1]))
    print('cash gone, years from 30 Sep 2026: last-12-month use 33.2 -> %.2f; Q3 use 5.11 plus lab and equipment 0.26 a quarter -> %.2f'%(CASH0/33.2,CASH0/(4*5.37)))
    h=C['Middle']['hd']; o5=C['Middle']['odds']; m=run('Middle')['v']; C['Middle']['hd']=[0]*5; z=run('Middle')['v']; C['Middle']['hd']=h
    print('middle case with no Huntington patients %.2f instead of %.2f; used for the 5 points after a refusal: today %.2f, refused %.2f lower'%(z,m,.97*.05*(m-z),.05/.40*(m-z)))
    for n in C: C[n]['hd']=[a*.75 for a in C[n]['hd']]
    f('Huntington patients 25% lower',zone())
