#!/usr/bin/env python3
"""uniQure rough sum. Money in USD million unless noted. Run: python3 -I rough_sum.py
Every input marked J is a judgment; the others have a source in ../research.md."""
import csv, copy, sys
YEARS = list(range(2027, 2043)); N = len(YEARS)
PRICE = 19.09
CASH = 768.4 - 47.8          # 30 Sep 2026 less one more quarter like Q3 2026
DEBT = 50 * 1.055            # Hercules loan plus 5.5% end charge
OPT, K, RSU, BASIC = 4.899, 16.14, 2.535 + 0.029, 70.139
SHARES = BASIC + RSU + OPT * max(0, 1 - K / PRICE)   # treasury method
LOSSES = 539.2 + 20.1 + 59.8 * 539.2 / 458.9         # tax losses, end 2025
TAX = 0.258
RATE = 0.12                  # J, same as the CLPT rough sum
INFL = 0.02                  # J, yearly price rise
FLOOR = 100                  # J, least cash before new shares are sold
PIPE = 0.10 * 800 * 3 / 1.12**9 + 0.10 * 300 * 3 / 1.12**9  # J: AMT-260, AMT-191 (10% odds, 3x sales, 2035)
def ext(a, n=N, last=None):
    a = list(a); return (a + [a[-1] if last is None else last] * n)[:n]
D_PAT = [20,120,280,450,600,680,700,650,580,500,430,370,320,270,230,190]
RAISE = 250                  # J, one share sale after approval, as after each good result since January 2025
CASES = {
 'A refused, no later approval': dict(p=.35, us=[0]*N, ex=[0]*N, net=0, exnet=0, cogs=0, pill=[1]*N,
    sga=ext([65,40,35,30,27,24,0]), rd=ext([115,75,65,60,53,46,0])),
 'B refused, approved in 2030': dict(p=.05, us=[0,0,0]+[round(.7*x) for x in D_PAT[:13]], ex=[0]*4+ext([10,30,50,60],12), net=1.85, exnet=1.2, cogs=.18,
    pill=ext([1,1,1,1,.95,.85,.75,.65]),
    sga=[65,45,80,150,210,240,255,265,265,255,240,220,200,185,170,155], rd=ext([115,90,85,85,85,80,75,70,65,60,55,50])),
 'C approved, weak use': dict(p=.18, us=ext([10,50,90,110,120,100,50,0]), ex=ext([0,0,5,5,5,0]), net=1.5, exnet=1.0, cogs=.25, pill=[1]*N, sale=1,
    sga=ext([130,160,140,110,95,80,40,0]), rd=ext([140,120,100,85,75,60,30,0])),
 'D approved, middle': dict(p=.29, us=D_PAT, ex=ext([0,10,30,50,70,90,100]), net=1.85, exnet=1.2, cogs=.18,
    pill=ext([1,1,1,1,.95,.85,.75,.65]), trial=.75, sale=1,
    sga=[150,210,250,285,320,330,280,250,235,220,200,185,170,155,140,125], rd=ext([150,150,145,140,135,125,110,100,90,80,70,60,50])),
 'E approved, good': dict(p=.13, us=[40,250,650,1100,1500,1650,1700,1300,1100,950,800,700,650,600,600,600], ex=ext([0,30,80,150,250,300]), net=2.0, exnet=1.4, cogs=.18,
    pill=ext([1,1,1,1,1,.95,.9,.85]), trial=.90, sale=1,
    sga=[160,260,430,650,800,850,800,650,590,540,500,470,450,430,430,430], rd=ext([160,180,200,230,250,250,230,190,170,150,140,130,120])),
}
def flows(c):
    out=[]; nol=LOSSES; prev=0
    for i,y in enumerate(YEARS):
        s=(c['us'][i]*c['net']+c['ex'][i]*c['exnet'])*c['pill'][i]*(c.get('trial',1) if y>=2033 else 1)*(1+INFL)**i
        e=s*(1-c['cogs'])-c['sga'][i]-c['rd'][i]
        if e<0: nol-=e; t=0
        else:
            u=min(nol,.5*e); nol-=u; t=(e-u)*TAX       # J: losses cover at most half of a year's profit
        out.append((y,c['us'][i]*c['pill'][i]*(c.get('trial',1) if y>=2033 else 1),s,e,t,e-t-.12*(s-prev))); prev=s
    return out
def value(c, r, cash=CASH, detail=False, start=0, shares=SHARES):
    """per share today; new shares sold at an even path from today's price to the case's own year-5 price less 10%"""
    f=flows(c)[start:]; pv=sum(x[5]/(1+r)**(i+.5) for i,x in enumerate(f))
    pv5=sum(x[5]/(1+r)**(i-5+.5) for i,x in enumerate(f) if i>=5)
    px5=PRICE; 
    for _ in range(300):
        c5=cash; new=0; pvr=0; path=[]
        for i,x in enumerate(f):
            c5+=x[5]+.03*max(c5,0)-4.7*(i<4); raised=0
            pp=max(PRICE+(px5-PRICE)*min(i+1,5)/5,.25)
            if c5<FLOOR and any(z[5]!=0 for z in f[i:]):
                raised=FLOOR-c5; new+=raised/(.9*pp); pvr+=raised/(1+r)**(i+.5); c5=FLOOR
            if i==0 and c.get('sale'):
                raised+=RAISE; new+=RAISE/(.9*pp); pvr+=RAISE/(1+r)**.5; c5+=RAISE
            path.append((x[0],raised,c5,shares+new,pp))
            if i==4: cash5,n5=c5,shares+new
        n5=max(n5,shares)
        v=max((cash-DEBT+PIPE+pv+pvr)/(shares+new),0)
        w=max((cash5-DEBT+PIPE*(1+r)**5+pv5)/n5,0.05)
        if abs(w-px5)<1e-6: break
        px5=.5*px5+.5*w
    return (v,px5,f,path,pv) if detail else v
# Big idea, 2036: J
FR=dict(odds=.02, sales=8000, margin=.35, mult=13, shares=105, year=10)
def frontier(r):
    return FR['sales']*FR['margin']*(1-.20)*FR['mult']/FR['shares']/(1+r)**FR['year']
def total(cs, r, fo=None):
    fo=FR['odds'] if fo is None else fo
    w=sum(c['p'] for c in cs.values()); b=sum(c['p']*value(c,r) for c in cs.values())/w
    return (1-fo)*b+fo*frontier(r)
def rng(cs, r=RATE, fo=None):
    fo2=FR['odds'] if fo is None else fo
    w=sum(c['p'] for c in cs.values()); p5=sum(c['p']*value(c,r,detail=True)[1] for c in cs.values())/w
    fp=frontier(r)*(1+r)**5; p5=(1-fo2)*p5+fo2*fp
    lo,mid,hi=total(cs,r+.02,fo),total(cs,r,fo),total(cs,r-.02,fo); lo,hi=min(lo,hi),max(lo,hi)
    return lo,mid,min(hi,p5/1.07**5),hi,p5
def mod(**ch):
    cs=copy.deepcopy(CASES)
    for k,v in ch.items():
        for n,c in cs.items():
            if k=='price' and n[0] in 'BCDE': c['net']*=v; c['exnet']*=v
            if k=='pat' and n[0] in 'BCDE': c['us']=[x*v for x in c['us']]; c['ex']=[x*v for x in c['ex']]
            if k=='cost': c['sga']=[x*v for x in c['sga']]; c['rd']=[x*v for x in c['rd']]
            if k=='nopill': c['pill']=[1]*N
            if k=='trialok': c['trial']=1
            if k=='nosale': c['sale']=0
            if k=='odds': c['p']=v[n[0]]
    return cs
def sub(letters): return {k:v for k,v in CASES.items() if k[0] in letters}
def buyer(c, r):       # a buyer in the same case: 25% less selling and research cost, same rate
    d=copy.deepcopy(c); d['sga']=[x*.75 for x in d['sga']]; d['rd']=[x*.75 for x in d['rd']]; return value(d,r)
if __name__=='__main__':
    print('shares %.2f cash %.1f debt %.2f pipe %.1f losses %.1f'%(SHARES,CASH,DEBT,PIPE,LOSSES))
    rows=[]
    for n,c in CASES.items():
        v,p5,f,path,pv=value(c,RATE,detail=True)
        print('%-30s p%.2f value %.2f (10%% %.2f, 14%% %.2f) px5 %.2f pvflows %.0f'%(n,c['p'],v,value(c,.10),value(c,.14),p5,pv))
        print('   sales',[round(x[2]) for x in f]); print('   ebit ',[round(x[3]) for x in f]); print('   fcf  ',[round(x[5]) for x in f])
        print('   raised',[round(x[1]) for x in path],'cash',[round(x[2]) for x in path][:6],'shares5 %.1f end %.1f'%(path[4][3],path[-1][3]))
        for x,q in zip(f,path): rows.append([n,x[0],round(x[1]),round(x[2],1),round(x[3],1),round(x[4],1),round(x[5],1),round(q[1],1),round(q[2],1),round(q[3],2),round(q[4],2)])
    with open('rough_sum.csv','w',newline='') as h:
        w=csv.writer(h); w.writerow('case,year,us_patients_after_pill,sales,operating_profit,tax,free_cash_flow,raised,cash_end,shares,price_path'.split(',')); w.writerows(rows)
    base=sum(c['p']*value(c,RATE) for c in CASES.values()); print('weighted no idea %.2f, frontier today %.2f'%(base,frontier(RATE)))
    def show(t,x,m=1): print('%-34s lo %.2f mid %.2f top %.2f (hi %.2f px5 %.2f)'%(t,x[0]*m,x[1]*m,x[2]*m,x[3]*m,x[4])) 
    show('today',rng(CASES)); print('more: %.2f %.2f'%(rng(CASES)[0]*.75,rng(CASES)[2]*.75))
    g=1.12**(128/365)
    ap,rf=rng(sub('CDE'),fo=.033),rng(sub('AB'),fo=0)
    show('approved',ap); show('approved, day money',ap,g); show('refused',rf); show('refused, day money',rf,g)
    for t,cs in [('odds 50%',dict(A=.4375,B=.0625,C=.15,D=.2417,E=.1083)),('odds 75%',dict(A=.21875,B=.03125,C=.225,D=.3625,E=.1625)),
                 ('odds 90%',dict(A=.0875,B=.0125,C=.27,D=.435,E=.195)),('CLPT split 5/37/18',dict(A=.35,B=.05,C=.05,D=.37,E=.18)),('weak use 30/20/10',dict(A=.35,B=.05,C=.30,D=.20,E=.10)),('odds 40%',dict(A=.525,B=.075,C=.12,D=.1933,E=.0867))]:
        show(t,rng(mod(odds=cs)))
    for t,k in [('net price +20%',dict(price=1.2)),('net price -20%',dict(price=.8)),('patients +25%',dict(pat=1.25)),('patients -25%',dict(pat=.75)),('costs +15%',dict(cost=1.15)),('no pill',dict(nopill=1)),('trial certain',dict(trialok=1)),('no share sale',dict(nosale=1)),('patients -40%',dict(pat=.6))]:
        show(t,rng(mod(**k)))
    show('10% rate',rng(CASES,.10)); show('14% rate',rng(CASES,.14)); show('no idea',rng(CASES,fo=0)); show('idea 5%',rng(CASES,fo=.05))
    b=sum(.22*c['p']*(buyer(c,RATE)-value(c,RATE)) for n,c in CASES.items() if n[0] in 'CDE'); print('buyer line %.2f'%b, {n[0]:round(buyer(c,RATE),1) for n,c in CASES.items()})
    lo,hi=0,1
    ok=sum(c['p']*value(c,RATE) for n,c in CASES.items() if n[0] in 'CDE')/.6; no=sum(c['p']*value(c,RATE) for n,c in CASES.items() if n[0] in 'AB')/.4
    print('odds of approval that match price, no idea: %.2f (yes %.2f no %.2f)'%((PRICE-no)/(ok-no),ok,no))
