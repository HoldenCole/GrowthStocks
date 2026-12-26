#!/usr/bin/env python3
"""MoonLake rough sum. Money in USD million unless noted. Run: python3 -I rough_sum.py
J marks a judgment; the others have a source in ../research.md.
Inputs were fixed before the first run on 26 December 2026. Later changes are listed in ../rough_sum.md."""
import csv, copy
YEARS = list(range(2027, 2043)); N = len(YEARS)
PRICE = 14.45
CASH = 498.5 - 65 - 17       # 30 Sep 2026, less a quarter like Q3's operating use, less the milestone booked but unpaid (J: unpaid)
DEBT = 100 * 1.0695          # Hercules loan plus 6.95% end charge
OPT, K, RSU, BASIC = 2.607, 14.75, 0.498 + 1.0, 85.107   # RSU line: unvested shares plus pre-funded warrants
SHARES = BASIC + RSU + OPT * max(0, 1 - K / PRICE)
LOSSES = 403.5 + 211.1 + 65  # tax losses end 2025 plus the 2026 loss (Q4 is J)
TAX = 0.14                   # J: Swiss rate in the 10-K is 8.5%; US selling profit is taxed higher
RATE = 0.12                  # J, same as QURE and CLPT
FLOOR = 100                  # J, least cash before new shares are sold
RAISE = 250                  # J, one share sale after approval; June 2026 raised 218 net after the one-year data
def ext(a, n=N, last=None):
    a = list(a); return (a + [a[-1] if last is None else last] * n)[:n]
# Sales are net, worldwide, in the money of each year. US launch in the last quarter of 2027. Cover ends September 2039.
S_D = [5,110,320,560,780,960,1100,1200,1270,1320,1350,1360,1300,850,500,350]
CASES = {
 'A refused, never approved': dict(p=.12, s=[0]*N, cogs=0, mile=[0]*N,
    sga=ext([90,45,35,30,0]), rd=ext([200,120,70,35,0])),
 'B refused, approved in 2030': dict(p=.10, s=[0,0,0]+[round(.65*x) for x in S_D[:13]], cogs=.24, mile=ext([0,0,0,20,20,30,30,0]),
    sga=ext([90,50,90,200,240,260,270,280,280,280,280,280,280,280,250,200]), rd=ext([200,150,130,110,100,90,80,70,60,50])),
 'C approved, weak use': dict(p=.28, s=[4,60,140,220,280,320,340,350,350,340,330,320,300,180,100,0], cogs=.26, mile=ext([25,0,15,0]), sale=1,
    sga=[130,220,210,180,160,150,140,130,125,120,115,110,100,60,40,0], rd=ext([210,150,100,60,40,30,20])),
 'D approved, middle': dict(p=.33, s=S_D, cogs=.24, mile=ext([25,0,25,30,30,0,40,0]), sale=1,
    sga=[130,260,320,360,400,420,430,430,430,430,430,420,390,260,160,110], rd=ext([220,200,180,170,160,150,140,130,120,110,100,90,80,60])),
 'E approved, good': dict(p=.17, s=[8,190,600,1150,1700,2150,2500,2800,3000,3100,3200,3250,3100,2100,1300,900], cogs=.23, mile=ext([25,30,60,60,60,40,0]), sale=1,
    sga=[140,320,450,560,660,740,800,840,870,890,900,900,850,580,380,270], rd=ext([230,230,230,230,230,220,210,200,190,180,170,160,150,100])),
}
def flows(c):
    out=[]; nol=LOSSES; prev=0
    for i,y in enumerate(YEARS):
        s=c['s'][i]; e=s*(1-c['cogs'])-c['sga'][i]-c['rd'][i]-c['mile'][i]
        if e<0: nol-=e; t=0
        else:
            u=min(nol,.5*e); nol-=u; t=(e-u)*TAX       # J: losses cover at most half of a year's profit
        out.append((y,s,e,t,e-t-.12*(s-prev))); prev=s
    return out
def value(c, r, detail=False):
    """per share today; new shares sold at an even path from today's price to the case's own year-5 price, less 10%"""
    f=flows(c); pv=sum(x[4]/(1+r)**(i+.5) for i,x in enumerate(f)); pv5=sum(x[4]/(1+r)**(i-5+.5) for i,x in enumerate(f) if i>=5)
    px5=PRICE
    for _ in range(400):
        c5=CASH; new=0; pvr=0; path=[]
        for i,x in enumerate(f):
            c5+=x[4]+.03*max(c5,0)-8.45*(i<3); raised=0
            pp=max(PRICE+(px5-PRICE)*min(i+1,5)/5,.25)
            if c5<FLOOR and any(z[4]!=0 for z in f[i:]):
                raised=FLOOR-c5; new+=raised/(.9*pp); pvr+=raised/(1+r)**(i+.5); c5=FLOOR
            if i==0 and c.get('sale'):
                raised+=RAISE; new+=RAISE/(.9*pp); pvr+=RAISE/(1+r)**.5; c5+=RAISE
            path.append((x[0],raised,c5,SHARES+new,pp))
            if i==4: cash5,n5=c5,SHARES+new
        v=max((CASH-DEBT+pv+pvr)/(SHARES+new),0); w=max((cash5-DEBT+pv5)/n5,0.05)
        if abs(w-px5)<1e-6: break
        px5=.5*px5+.5*w
    return (v,px5,f,path,pv) if detail else v
# Big idea, 2036: J. The drug becomes a leading drug in five diseases.
FR=dict(odds=.02, sales=7000, margin=.40, mult=14, shares=110, year=10)
def frontier(r): return FR['sales']*FR['margin']*(1-.15)*FR['mult']/FR['shares']/(1+r)**FR['year']
def rng(cs, r=RATE, fo=None):
    fo=FR['odds'] if fo is None else fo; w=sum(c['p'] for c in cs.values())
    tot=lambda q:(1-fo)*sum(c['p']*value(c,q) for c in cs.values())/w+fo*frontier(q)
    p5=(1-fo)*sum(c['p']*value(c,r,True)[1] for c in cs.values())/w+fo*frontier(r)*(1+r)**5
    a,m,b=tot(r+.02),tot(r),tot(r-.02); lo,hi=min(a,b),max(a,b)
    return lo,m,min(hi,p5/1.07**5),hi,p5
def mod(**ch):
    cs=copy.deepcopy(CASES)
    for k,v in ch.items():
        for n,c in cs.items():
            if k=='sales': c['s']=[x*v for x in c['s']]
            if k=='cost': c['sga']=[x*v for x in c['sga']]; c['rd']=[x*v for x in c['rd']]
            if k=='late': c['s']=[0]+c['s'][:-1]
            if k=='nosale': c['sale']=0
            if k=='odds': c['p']=v[n[0]]
    return cs
def appr(q): return {n:(.12/.22*(1-q) if n=='A' else .10/.22*(1-q) if n=='B' else dict(C=.28,D=.33,E=.17)[n]/.78*q) for n in 'ABCDE'}
def sub(letters): return {k:v for k,v in CASES.items() if k[0] in letters}
def buyer(c, r):
    d=copy.deepcopy(c); d['sga']=[x*.6 for x in d['sga']]; d['rd']=[x*.75 for x in d['rd']]; return value(d,r)
if __name__=='__main__':
    print('shares %.2f cash %.1f debt %.2f losses %.1f'%(SHARES,CASH,DEBT,LOSSES)); rows=[]
    for n,c in CASES.items():
        v,p5,f,path,pv=value(c,RATE,True)
        print('%-28s p%.2f value %.2f (10%% %.2f, 14%% %.2f) px5 %.2f pvflows %.0f'%(n,c['p'],v,value(c,.10),value(c,.14),p5,pv))
        print('   ebit',[round(x[2]) for x in f]); print('   fcf ',[round(x[4]) for x in f])
        print('   raised',[round(x[1]) for x in path],'cash',[round(x[2]) for x in path][:6],'shares5 %.1f end %.1f'%(path[4][3],path[-1][3]))
        for x,q in zip(f,path): rows.append([n,x[0],round(x[1]),round(x[2],1),round(x[3],1),round(x[4],1),round(q[1],1),round(q[2],1),round(q[3],2),round(q[4],2)])
    with open('rough_sum.csv','w',newline='') as h:
        w=csv.writer(h); w.writerow('case,year,sales,operating_profit,tax,free_cash_flow,raised,cash_end,shares,price_path'.split(',')); w.writerows(rows)
    print('weighted no idea %.2f, big idea today %.2f'%(sum(c['p']*value(c,RATE) for c in CASES.values()),frontier(RATE)))
    def show(t,x,m=1): print('%-30s lo %.2f mid %.2f top %.2f (hi %.2f px5 %.2f)'%(t,x[0]*m,x[1]*m,x[2]*m,x[3]*m,x[4]))
    base=rng(CASES); show('today',base); print('more: %.2f %.2f'%(base[0]*.75,base[2]*.75))
    g=1.12**(280/365); ap,rf=rng(sub('CDE'),fo=.02/.78),rng(sub('AB'),fo=0)
    show('approved',ap); show('approved, day money',ap,g); show('refused',rf); show('refused, day money',rf,g)
    for q in (.5,.65,.7,.9,.94): show('approval odds %d%%'%(q*100),rng(mod(odds=appr(q))))
    show('good to middle, all',rng(mod(odds=dict(A=.12,B=.10,C=.28,D=.50,E=0)))); show('weak 38, mid 28, good 12',rng(mod(odds=dict(A=.12,B=.10,C=.38,D=.28,E=.12))))
    for t,k in [('sales +25%',dict(sales=1.25)),('sales -25%',dict(sales=.75)),('costs +15%',dict(cost=1.15)),('one year late',dict(late=1)),('no share sale',dict(nosale=1))]: show(t,rng(mod(**k)))
    # Tests added after the first run; no input changed
    for t,k in [('costs -20%',dict(cost=.8)),('sales +20%',dict(sales=1.2)),('sales +20%, costs -20%',dict(sales=1.2,cost=.8))]: show(t,rng(mod(**k)))
    show('joint trial works',rng(mod(odds=dict(A=.12,B=.10,C=.22,D=.34,E=.22)))); show('joint trial fails',rng(mod(odds=dict(A=.12,B=.10,C=.45,D=.29,E=.04))))
    gu=mod()
    for n in gu:
        if n[0] in 'CDE': gu[n]['sga'][0]-=75; gu[n]['sga'][1]-=130
    show('2027-28 spend at company runway',rng(gu)); show('idea 5%',rng(CASES,fo=.05))
    print('worth to a buyer, weighted: approved only %.2f, today %.2f'%(sum(c['p']*buyer(c,RATE) for n,c in CASES.items() if n[0] in 'CDE')/.78, sum(c['p']*buyer(c,RATE) for n,c in CASES.items())))
    cd=CASH-.75*290; print('net cash on 30 Sep 2027 after three quarters of 290 a year: %.0f, a share %.2f'%(cd-DEBT,(cd-DEBT)/SHARES))
    show('11% rate',rng(CASES,.11)); show('14% rate',rng(CASES,.14)); show('no idea',rng(CASES,fo=0))
    print('buyer line %.2f'%sum(.22*c['p']*max(buyer(c,RATE)-value(c,RATE),0) for n,c in CASES.items() if n[0] in 'CDE'),{n[0]:round(buyer(c,RATE),1) for n,c in CASES.items()})
    ok=sum(c['p']*value(c,RATE) for n,c in CASES.items() if n[0] in 'CDE')/.78; no=sum(c['p']*value(c,RATE) for n,c in CASES.items() if n[0] in 'AB')/.22
    print('odds of approval that match the price, no idea: %.2f (yes %.2f no %.2f)'%((PRICE-no)/(ok-no),ok,no))
