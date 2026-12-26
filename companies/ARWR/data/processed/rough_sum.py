#!/usr/bin/env python3
"""Arrowhead rough sum. USD million unless noted. Run: python3 -I rough_sum.py
Inputs marked J are judgments; the others have a source in ../research.md.
Valued at 1 January 2027. Calendar years (the company moves to a December year end)."""
import csv, copy
YEARS=list(range(2027,2043)); N=len(YEARS)
PRICE=44.27
CASH=1193.0+392.0-404.4+210.0-185.0   # 30 Sep 2026, new loan net of 2% fee, old loan repaid, voucher sold, one more quarter of spending (J 185)
LOAN=400.0                            # Sixth Street, at par: its interest rate is about its market rate
CONV=700.0; CONV_PV=700/1.08**5       # 0% notes due January 2032, worth at 8% (J)
CONV_SH=8.04; CONV_K=87.07; CAP=119.33
BASIC,PREF,RSU,OPT,K=141.368,2.468,5.757,0.755,33.94
SHARES=BASIC+PREF+RSU+OPT*max(0,1-K/PRICE)
LOSSES=635.4+110.2/.23                # federal losses plus credits turned into losses
TAX=.23; RATE=.12; FLOOR=150; LOANCOST=36   # J (loan covenant is 125 of cash; loan interest at 9%)
SALE=500                              # J, one share sale after an approval, the size of its open share program
def ext(a,n=N):
    a=list(a); return (a+[a[-1]]*n)[:n]
# US patients on drug, thousands, yearly average. ex = sales outside the US. net = US price after rebates, $ thousand a year
CASES={
 'A1 refused, later approval':dict(p=.07,us=[.7,1.2,1.8,3,6,10,14,18,21,23,24,24,24,18,11,7],ex=[5,8,12,18,30,45,60,75,85,90,90,90,90,65,40,25],net=22,cogs=.15,
   sga=[210,170,190,240,280,300,300,300,300,300,295,290,280,220,150,100],rd=[600,430,320,300,270,240,220,200,190,180,170,160,150,120,90,60],part=ext([160,130,130,130,80,80,60,60,40,40,0]),pipe=1100,breakup=1),
 'A2 approved, slow':dict(p=.35,us=[1.2,3,5.5,8,10,11.5,12.7,13.5,14,14,14,14,14,10,6,4],ex=[5,10,18,28,40,50,60,65,70,70,70,70,70,50,30,20],net=20,cogs=.15,sale=1,
   sga=[320,320,250,220,210,205,200,200,200,195,190,185,180,130,90,60],rd=[640,480,340,280,250,230,200,180,160,150,140,130,120,90,60,40],part=ext([160,130,130,130,80,80,60,60,40,40,0]),pipe=1100,breakup=1),
 'B middle':dict(p=.37,us=[2,7,14,22,30,37,43,48,51,53,54,54,54,40,25,15],ex=[5,15,30,60,110,150,190,220,240,250,250,250,250,180,110,70],net=25,cogs=.12,sale=1,
   sga=[330,380,410,430,450,470,480,480,480,480,475,470,460,340,230,160],rd=[680,640,580,520,380,300,250,220,200,80,60,60,60,50,30,20],part=ext([250,250,250,250,200,200,150,150,100,100,0]),pipe=1850),
 'C good':dict(p=.21,us=[3,14,30,50,70,88,102,112,120,125,125,125,125,95,60,38],ex=[8,30,80,180,350,480,580,650,700,700,700,700,700,500,320,200],net=27,cogs=.10,sale=1,
   sga=[350,470,580,680,760,820,860,880,900,900,890,880,860,650,430,300],rd=[720,750,780,800,700,600,500,420,350,120,100,90,80,60,40,30],part=ext([350,350,350,350,300,300,250,250,200,200,0]),pipe=3000),
}
FR=dict(odds=.03,sales=15000,margin=.40,mult=14,shares=210,year=10)      # J, the big idea in 2036
def flows(c):
    out=[];nol=LOSSES;prev=26
    for i,y in enumerate(YEARS):
        s=c['us'][i]*c['net']+c['ex'][i]; e=s*(1-c['cogs'])+c['part'][i]-c['sga'][i]-c['rd'][i]
        if e<0: nol-=e;t=0
        else: u=min(nol,.8*e);nol-=u;t=(e-u)*TAX
        out.append((y,c['us'][i],s,e,t,e-t-.12*(s-prev)));prev=s
    return out
def conv5(px):  # what the notes cost at the end of 2031, net of the capped call
    return max(CONV,CONV_SH*px-CONV_SH*min(max(px-CONV_K,0),CAP-CONV_K))
BU_YEAR,BU_MULT=3,3.0   # J: in both bad cases the company is sold or broken up at the end of 2029, the drug at 3 times 2031 sales
def breakup(c,r):
    f=flows(c);px=PRICE
    for _ in range(400):
        c5=CASH;new=0;path=[]
        for i,x in enumerate(f[:BU_YEAR]):
            c5+=x[5]+.03*max(c5,0)-LOANCOST;raised=0;pp=max(PRICE+(px-PRICE)*min(i+1,5)/5,.25)
            if i==0 and c.get('sale'): raised=SALE;new+=SALE/(.9*pp);c5+=SALE
            if c5<FLOOR: q=FLOOR-c5;raised+=q;new+=q/(.9*pp);c5=FLOOR
            path.append((x[0],raised,c5,SHARES+new,pp))
        worth=max(c5+BU_MULT*f[4][2]+c['pipe']*1.12**BU_YEAR*(1.12/(1+r))**6-LOAN-CONV,0)/(SHARES+new)
        if abs(worth-px)<1e-6: break
        px=.5*px+.5*worth
    path+=[(f[k][0],0,0,SHARES+new,worth) for k in range(BU_YEAR,N)]
    return worth/(1+r)**BU_YEAR,worth,f,path,0
def value(c,r,detail=False,cash=CASH):
    if c.get('breakup'):
        b=breakup(c,r);return b if detail else b[0]
    f=flows(c);pipe=c['pipe'];pv=sum(x[5]/(1+r)**(i+.5) for i,x in enumerate(f))
    pv5=sum(x[5]/(1+r)**(i-5+.5) for i,x in enumerate(f) if i>=5);px5=PRICE
    pv_=pipe*(1.12/(1+r))**9                                                # pipeline moves with the rate, about nine years out
    for _ in range(400):
        c5=cash;new=0;pvr=0;path=[]
        for i,x in enumerate(f):
            due=(LOANCOST if i<5 else 0)+(LOAN if i==4 else 0)+(CONV if i==5 and px5<CONV_K else 0)
            c5+=x[5]+.03*max(c5,0)-due;raised=0
            pp=max(PRICE+(px5-PRICE)*min(i+1,5)/5,.25)
            if i==0 and c.get('sale'):
                raised=SALE;new+=SALE/(.9*pp);pvr+=SALE/(1+r)**.5;c5+=SALE
            if c5<FLOOR:
                q=FLOOR-c5;raised+=q;new+=q/(.9*pp);pvr+=q/(1+r)**(i+.5);c5=FLOOR
            path.append((x[0],raised,c5,SHARES+new,pp))
            if i==4: cash5,n5,new5=c5,SHARES+new,new
        cp=max(CONV_PV,(conv5(px5))/(1+r)**5) if px5>CONV_K else CONV_PV
        v=max((cash-LOAN-cp+pv_+pv+pvr)/(SHARES+new),0)
        late=sum(p[1]/(1+r)**(k-5+.5) for k,p in enumerate(path) if k>=5)
        w=max((cash5-conv5(px5)+pv_*(1+r)**5+pv5+late)/(SHARES+new),.05)
        if abs(w-px5)<1e-6: break
        px5=.7*px5+.3*w
    return (v,px5,f,path,pv) if detail else v
def frontier(r): return FR['sales']*FR['margin']*.8*FR['mult']/FR['shares']/(1+r)**FR['year']
def total(cs,r,fo=None):
    fo=FR['odds'] if fo is None else fo;w=sum(c['p'] for c in cs.values())
    return (1-fo)*sum(c['p']*value(c,r) for c in cs.values())/w+fo*frontier(r)
def rng(cs,r=RATE,fo=None):
    f=FR['odds'] if fo is None else fo;w=sum(c['p'] for c in cs.values())
    p5=(1-f)*sum(c['p']*value(c,r,True)[1] for c in cs.values())/w+f*frontier(r)*(1+r)**5
    lo,mid,hi=total(cs,r+.02,fo),total(cs,r,fo),total(cs,r-.02,fo);lo,hi=min(lo,hi),max(lo,hi)
    return lo,mid,min(hi,p5/1.07**5),hi,p5
def mod(**ch):
    cs=copy.deepcopy(CASES)
    for k,v in ch.items():
        for n,c in cs.items():
            if k=='sales': c['us']=[x*v for x in c['us']];c['ex']=[x*v for x in c['ex']]
            if k=='sales_only_approved' and n[:2]!='A1': c['us']=[x*v for x in c['us']];c['ex']=[x*v for x in c['ex']]
            if k=='rd': c['rd']=[x*v for x in c['rd']]
            if k=='sga': c['sga']=[x*v for x in c['sga']]
            if k=='pipe': c['pipe']*=v
            if k=='part': c['part']=[x*v for x in c['part']]
            if k=='nosale': c['sale']=0
            if k=='odds': c['p']=v[n[:2].strip()]
    return cs
def sub(pre): return {k:v for k,v in CASES.items() if k[:2].strip() in pre}
def buyer(c,r):
    d=copy.deepcopy(c);d['sga']=[x*.75 for x in d['sga']];d['rd']=[x*.75 for x in d['rd']];return value(d,r)
if __name__=='__main__':
    print('shares %.2f cash %.1f conv pv %.0f losses %.0f'%(SHARES,CASH,CONV_PV,LOSSES));rows=[]
    for n,c in CASES.items():
        v,p5,f,path,pv=value(c,RATE,True)
        print('%-28s p%.2f value %.2f (10%% %.2f, 14%% %.2f) px5 %.2f pvflows %.0f'%(n,c['p'],v,value(c,.10),value(c,.14),p5,pv))
        for t,j in (('sales',2),('ebit',3),('fcf',5)): print('  ',t,[round(x[j]) for x in f])
        print('   raised',[round(x[1]) for x in path],'cash',[round(x[2]) for x in path][:7],'shares5 %.1f end %.1f'%(path[4][3],path[-1][3]))
        for x,q in zip(f,path): rows.append([n,x[0],x[1],round(x[2],1),round(c['part'][x[0]-2027],1),round(x[3],1),round(x[4],1),round(x[5],1),round(q[1],1),round(q[2],1),round(q[3],2),round(q[4],2)])
    with open('rough_sum.csv','w',newline='') as h:
        w=csv.writer(h);w.writerow('case,year,us_patients_thousand,product_sales,partner_cash,operating_profit,tax,free_cash_flow,raised,cash_end,shares,price_path'.split(','));w.writerows(rows)
    print('weighted no idea %.2f, big idea today %.2f'%(sum(c['p']*value(c,RATE) for c in CASES.values()),frontier(RATE)))
    def show(t,x,m=1): print('%-30s lo %.2f mid %.2f top %.2f (hi %.2f px5 %.2f)'%(t,x[0]*m,x[1]*m,x[2]*m,x[3]*m,x[4]))
    t=rng(CASES);show('today',t);print('buy more %.2f %.2f'%(t[0]*.75,t[2]*.75))
    g=1.12**(128/365);ap,rf=rng(sub(['A2','B','C'])),rng(sub(['A1']),fo=.01)
    show('approved',ap);show('approved, day money',ap,g);show('refused',rf);show('refused, day money',rf,g)
    T=[('odds slow20 mid38 good35',dict(odds={'A1':.07,'A2':.20,'B':.38,'C':.35})),('odds slow48 mid34 good11',dict(odds={'A1':.07,'A2':.48,'B':.34,'C':.11})),
       ('refusal 15%',dict(odds={'A1':.15,'A2':.32,'B':.338,'C':.192})),('refusal 3%',dict(odds={'A1':.03,'A2':.365,'B':.386,'C':.219})),
       ('sales +25%',dict(sales=1.25)),('sales -25%',dict(sales=.75)),('research -20%',dict(rd=.8)),('research +20%',dict(rd=1.2)),('selling cost +20%',dict(sga=1.2)),
       ('pipeline x2',dict(pipe=2)),('pipeline x0.5',dict(pipe=.5)),('partner cash x2',dict(part=2)),('partner cash 0',dict(part=0)),('no share sale',dict(nosale=1))]
    for a,k in T: show(a,rng(mod(**k)))
    show('10% rate',rng(CASES,.10));show('14% rate',rng(CASES,.14));show('no idea',rng(CASES,fo=0));show('idea 6%',rng(CASES,fo=.06))
    show('good case certain',rng(sub(['C']),fo=0));show('middle certain',rng(sub(['B']),fo=0))
    b=.22*sum(c['p']*(buyer(c,RATE)-value(c,RATE)) for n,c in CASES.items() if n[:2]!='A1');print('buyer line %.2f'%b,{n[:2]:round(buyer(c,RATE),1) for n,c in CASES.items()})
    lo,hi=.3,6
    for _ in range(50):
        m=(lo+hi)/2
        if total(mod(sales=m),RATE)<PRICE: lo=m
        else: hi=m
    cs=mod(sales=lo);print('sales factor that matches the price %.2f; weighted 2031 sales %.0f, 2035 %.0f'%(lo,sum(c['p']*flows(c)[4][2] for c in cs.values()),sum(c['p']*flows(c)[8][2] for c in cs.values())))
    print('my weighted sales 2028 %.0f 2030 %.0f 2031 %.0f 2035 %.0f; with partner cash 2028 %.0f 2030 %.0f 2031 %.0f'%tuple([sum(c['p']*flows(c)[i][2] for c in CASES.values()) for i in (1,3,4,8)]+[sum(c['p']*(flows(c)[i][2]+c['part'][i]) for c in CASES.values()) for i in (1,3,4)]))
