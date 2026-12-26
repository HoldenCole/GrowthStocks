#!/usr/bin/env python3
"""Pharvaris rough sum. Money in USD million unless noted. Run: python3 -I rough_sum.py
J marks a judgment; the others have a source in ../research.md.
Inputs were fixed before the first run on 26 December 2026. Later changes are listed in ../rough_sum.md."""
import csv, copy, os
YEARS = list(range(2027, 2045)); N = len(YEARS)
PRICE = 31.04; FX = 1.0695             # dollars per euro, ECB, 24 December 2026
CASH_SEP = 282.7 * (.8 * 1.1356 + .2 * FX)  # J: 80% held in dollars, read from the currency gain on cash in 2026
Q4 = 42 * FX                            # J: Q1 used 45, Q3 used 35 (euros)
CASH = CASH_SEP - Q4
BASIC, RSU, OPT, K = 70.792, 1.545, 4.455, 15.2 * FX   # shares 30 Sep 2026; awards 30 Jun 2026; strike is my own average
SHARES = BASIC + RSU + OPT * max(0, 1 - K / PRICE)
LOSSES = (643 + 180) * FX               # end of 2025 plus a year of losses (J)
TAX = .18                               # J: low Swiss and Dutch rates, but US selling profit is taxed higher
RATE = .12                              # J, same as MLTX, QURE and CLPT
REFUSED = 12.0                          # J: share price from which money is raised after a refusal (added after the first run)
FLOOR, RAISE, DISC = 75, 200, .10       # J: least cash; one sale after approval (like the 201 of July 2025); discount
TCOS = .11                              # making the drug plus royalties; KalVista's own forecast has 11% to 12%
def ext(a, last=None): a=list(a); return (a+[a[-1] if last is None else last]*N)[:N]
# US patients on the daily pill, average of the year. First sales mid-2028. Patents to about April 2041.
def daily(pts, net28, g=.02): return [p*net28*(1+g)**(y-2028)/1e3 for p,y in zip(pts,YEARS)]   # net28 in thousands a year per patient
P_C=[0,60,250,420,520,580,620,640,650,650,640,630,620,600,420,190,90,40]
P_D=[0,120,480,820,1100,1290,1430,1540,1620,1680,1710,1730,1740,1740,1220,560,270,120]
P_E=[0,200,850,1450,1900,2200,2400,2540,2640,2700,2740,2770,2790,2800,1960,900,430,200]
OD_C=[8,40,65,80,85,90,90,90,90,90,90,90,90,90,60,30,15,5]
OD_D=[12,80,125,155,170,180,185,190,195,200,200,200,200,200,140,65,30,15]
OD_E=[18,120,200,245,270,285,295,305,312,320,325,330,335,340,240,110,50,25]
XU_C=[0,0,5,8,12,16,20,24,27,30,32,34,35,35,28,15,8,4]
XU_D=[0,3,10,20,30,42,54,66,78,90,96,102,106,110,85,45,25,12]
XU_E=[0,8,25,45,70,105,140,175,210,240,260,275,285,295,230,120,65,30]
def add(*l): return [sum(x) for x in zip(*l)]
S_C=add(daily(P_C,350),OD_C,XU_C); S_D=add(daily(P_D,390),OD_D,XU_D); S_E=add(daily(P_E,400),OD_E,XU_E)
# Cost lines include stock pay and are treated as cash (J)
CASES = {
 'A1 never approved': dict(p=.04, start=REFUSED, s=[0]*N, sga=ext([70,25,8,0]), rd=ext([80,25,7,0])),
 'A2 refused, both approved 2029': dict(p=.08, start=REFUSED, s=[0,0]+[.8*x for x in S_D[:14]]+[.1*S_D[13],0], sga=ext([90,90,150,190,210,220,225,230,230,230,230,230,230,220,180,120,40,0]), rd=ext([130,100,80,75,70,65,60,55,50,45,40,40,35,30,20,10,5,0])),
 'B attacks only, daily use fails': dict(p=.10, s=add(OD_D,XU_D and [.4*x for x in XU_D]), sale=1, sga=ext([115,125,95,85,80,75,75,75,75,75,75,75,75,70,50,30,15,5]), rd=ext([125,75,35,25,20,15,15,12,10,10,10,10,8,6,4,2,0])),
 'C both, weak use': dict(p=.24, s=S_C, sale=1, sga=ext([120,175,180,165,155,150,145,140,140,135,135,130,130,125,95,55,30,10]), rd=ext([125,100,75,60,50,45,40,35,30,25,20,20,15,10,5,2,0])),
 'D both, middle': dict(p=.34, s=S_D, sale=1, sga=ext([125,190,215,225,230,235,240,240,245,245,245,245,245,240,170,90,50,20]), rd=ext([125,110,95,85,80,75,70,65,60,60,55,50,45,40,25,10,5,0])),
 'E both, good': dict(p=.20, s=S_E, sale=1, sga=ext([130,220,265,285,300,315,325,335,340,345,350,350,350,340,240,130,70,30]), rd=ext([130,130,125,125,125,125,125,120,120,120,110,100,90,80,50,20,10,0])),
}
def flows(c):
    out=[]; nol=LOSSES; prev=0
    for i,y in enumerate(YEARS):
        s=c['s'][i]; e=s*(1-TCOS)-c['sga'][i]-c['rd'][i]
        if e<0: nol-=e; t=0
        else: u=min(nol,.5*e); nol-=u; t=(e-u)*TAX   # J: losses cover at most half of a year's profit
        out.append((y,s,e,t,e-t-.12*(s-prev))); prev=s
    return out
def value(c, r, detail=False):
    """per share today; new shares sold on an even path from today's price to the case's own 2031 price, less 10%"""
    f=flows(c); pv=sum(x[4]/(1+r)**(i+.5) for i,x in enumerate(f)); pv5=sum(x[4]/(1+r)**(i-4.5) for i,x in enumerate(f) if i>=5)
    P0_=c.get('start',PRICE); px5=P0_
    for _ in range(600):
        cash=CASH; new=0; pvr=0; path=[]
        for i,x in enumerate(f):
            cash+=x[4]+(.03*max(cash,0) if i<5 else 0); raised=0; pp=max(P0_+(px5-P0_)*min(i+1,5)/5,.25)
            if i==0 and c.get('sale'): raised=RAISE; cash+=RAISE
            if cash<FLOOR and any(z[4]!=0 for z in f[i:]): raised+=FLOOR-cash; cash=FLOOR
            new+=raised/((1-DISC)*pp); pvr+=raised/(1+r)**(i+.5); path.append((x[0],raised,cash,SHARES+new,pp))
            if i==4: cash5,n5=cash,SHARES+new
        v=max((CASH+pv+pvr)/(SHARES+new),0); w=max((cash5+pv5)/n5,.05)
        if abs(w-px5)<1e-6: break
        px5=.5*px5+.5*w
    return (v,px5,f,path,pv,pvr) if detail else v
# Big idea, 2036 (J): the main drug of the disease in both uses, plus other swelling diseases.
FR=dict(odds=.03, sales=3500, margin=.55, mult=14, shares=95, year=10)
def frontier(r): return FR['sales']*FR['margin']*(1-TAX)*FR['mult']/FR['shares']/(1+r)**FR['year']
def rng(cs, r=RATE, fo=None):
    fo=FR['odds'] if fo is None else fo; w=sum(c['p'] for c in cs.values())
    tot=lambda q:(1-fo)*sum(c['p']*value(c,q) for c in cs.values())/w+fo*frontier(q)
    p5=(1-fo)*sum(c['p']*value(c,r,True)[1] for c in cs.values())/w+fo*frontier(r)*(1+r)**5
    a,m,b=tot(r+.02),tot(r),tot(r-.02); lo,hi=min(a,b),max(a,b)
    return lo,m,min(hi,p5/1.07**5),hi,p5
def key(n): return n.split()[0]
def mod(**ch):
    cs=copy.deepcopy(CASES)
    for k,v in ch.items():
        for n,c in cs.items():
            if k=='sales': c['s']=[x*v for x in c['s']]
            if k=='cost': c['sga']=[x*v for x in c['sga']]; c['rd']=[x*v for x in c['rd']]
            if k=='late': c['s']=[c['s'][0]*.5]+c['s'][:-1]
            if k=='odds': c['p']=v[key(n)]
            if k=='pat':   # sales loss starts v years earlier (or later if negative)
                s=c['s']; j=14-v
                if v>0 and any(s): c['s']=s[:j]+[s[j-1]*q for q in (.7,.33,.15,.07)]+[0]*(N-j-4) if N-j-4>=0 else s
                if v<0 and any(s): c['s']=s[:14]+[s[13]]*(-v)+[s[13]*q for q in (.7,.33,.15,.07)][:N-14+v]
    return cs
def sub(letters): return {k:v for k,v in CASES.items() if k[0] in letters}
def buyer(c, r):
    d=copy.deepcopy(c); d['sga']=[x*.6 for x in d['sga']]; d['rd']=[x*.75 for x in d['rd']]; return value(d,r)
P0={key(n):c['p'] for n,c in CASES.items()}
def appr(q): no=P0['A1']+P0['A2']; return {k:(p/no*(1-q) if k[0]=='A' else p/(1-no)*q) for k,p in P0.items()}
if __name__=='__main__':
    print('shares %.2f cash end 2026 %.1f losses %.0f'%(SHARES,CASH,LOSSES)); rows=[]
    for n,c in CASES.items():
        v,p5,f,path,pv,pvr=value(c,RATE,True)
        print('%-32s p%.2f value %.2f (10%% %.2f, 14%% %.2f) px5 %.2f pvflows %.0f pvraised %.0f'%(n,c['p'],v,value(c,.10),value(c,.14),p5,pv,pvr))
        print('   sales',[round(x[1]) for x in f]); print('   ebit ',[round(x[2]) for x in f]); print('   fcf  ',[round(x[4]) for x in f])
        print('   raised',[round(x[1]) for x in path][:8],'cash',[round(x[2]) for x in path][:6],'shares5 %.1f end %.1f'%(path[4][3],path[-1][3]))
        for x,q in zip(f,path): rows.append([n,x[0],round(x[1]),round(x[2],1),round(x[3],1),round(x[4],1),round(q[1],1),round(q[2],1),round(q[3],2),round(q[4],2)])
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'rough_sum.csv'),'w',newline='') as h:
        w=csv.writer(h); w.writerow('case,year,sales,operating_profit,tax,free_cash_flow,raised,cash_end,shares,price_path'.split(',')); w.writerows(rows)
    base=sum(c['p']*value(c,RATE) for c in CASES.values()); print('weighted no idea %.2f, big idea today %.2f, in 2036 %.0f'%(base,frontier(RATE),frontier(0)))
    print('weighted sales 2030, 2031, 2036:',[round(sum(c['p']*c['s'][i] for c in CASES.values())) for i in (3,4,9)])
    def show(t,x,m=1): print('%-42s lo %.2f mid %.2f top %.2f (hi %.2f px5 %.2f)'%(t,x[0]*m,x[1]*m,x[2]*m,x[3]*m,x[4]))
    b=rng(CASES); show('today',b); print('more: %.2f %.2f'%(b[0]*.75,b[2]*.75))
    g=(1+RATE)**(120/365); ap,rf=rng(sub('BCDE'),fo=.03/.88),rng(sub('A'),fo=0)
    show('approved',ap); show('approved, day money',ap,g); show('refused',rf); show('refused, day money',rf,g)
    both=rng(sub('CDE'),fo=.03/.78); show('daily use also approved, today money',both)
    for q in (.7,.8,.95,1.): show('odds of first approval %d%%'%(q*100),rng(mod(odds=appr(q))))
    show('good halved, to middle and weak',rng(mod(odds=dict(P0,E=.10,D=.39,C=.29)))); show('good 30, middle 34, weak 14',rng(mod(odds=dict(P0,E=.30,C=.14))))
    show('daily use fails 20%',rng(mod(odds=dict(P0,B=.20,C=.205,D=.29,E=.185))))
    for t,k in [('sales -25%',dict(sales=.75)),('sales +20%',dict(sales=1.2)),('costs +15%',dict(cost=1.15)),('costs -20%',dict(cost=.8)),('sales +20%, costs -20%',dict(sales=1.2,cost=.8)),('one year late',dict(late=1)),('no patent extension (end 2038)',dict(pat=2)),('tablet patents hold to 2043',dict(pat=-2))]: show(t,rng(mod(**k)))
    ok30=sum(c['p']*c['s'][3] for n,c in CASES.items() if n[0]!='A')/.88; m=902*FX/ok30
    print('consensus 2030 $%.0fm against my approved mix $%.0fm: %.2f times'%(902*FX,ok30,m)); show('sales at the 2030 consensus',rng(mod(sales=m)))
    for q in (8,20):
        d=copy.deepcopy(CASES)
        for n in d:
            if n[0]=='A': d[n]['start']=q
        show('shares sold from $%d after refusal'%q,rng(d)); show('   refused range',rng({k:v for k,v in d.items() if k[0]=='A'},fo=0))
    show('11% rate',rng(CASES,.11)); show('10% rate',rng(CASES,.10)); show('no idea',rng(CASES,fo=0)); show('idea 6%',rng(CASES,fo=.06))
    print('buyer line %.2f'%sum(.22*c['p']*max(buyer(c,RATE)-value(c,RATE),0) for n,c in CASES.items() if n[0]!='A'),{key(n):round(buyer(c,RATE),1) for n,c in CASES.items()})
    print('to a buyer, weighted: today %.2f'%sum(c['p']*buyer(c,RATE) for c in CASES.values()))
    ok=sum(c['p']*value(c,RATE) for n,c in CASES.items() if n[0]!='A')/.88
    E=value(CASES['E both, good'],RATE); rest=(base-.2*E)/.8
    print('approved mix without idea %.2f; good-case odds the price needs, others in proportion %.2f'%(ok,(PRICE-rest)/(E-rest)))
    lo,hi=1,3
    for _ in range(40):
        m=(lo+hi)/2
        if rng(mod(sales=m))[1]<PRICE: lo=m
        else: hi=m
    print('sales multiple for fair value = price %.2f'%lo)
