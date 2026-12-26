#!/usr/bin/env python3
"""Ultragenyx rough sum. Money in USD million unless noted.
Run: python3 -I rough_sum.py [INPUTS.json] [--write]   Reasons for every input are in ../rough_sum.md."""
import json, sys, os, csv, copy
H=os.path.dirname(os.path.abspath(__file__))
Y=list(range(2027,2043)); N=16
def ext(a): return (list(a)+[a[-1]]*N)[:N]
def royalties(us, I, buyback=False):
    """who gets each year's US and Canada royalty: Ultragenyx, OMERS 2022 deal, OMERS 2025 deal"""
    a=I['omers22_paid']+.30*I['uscan_q4_26']; b=0; out=[]
    for i,r in enumerate(us):
        x=min(.30*r, max(I['omers22_cap']-a,0)); a+=x; free=.30*r-x      # free = part of the 30% after the 2022 cap
        y=0
        if not buyback:
            y=((.25*r if Y[i]>=2028 else 0)+free); y=min(y,max(I['omers25_cap']-b,0)); b+=y
        out.append((r-x-y,x,y,a,b))
    return out
def build(c,I,buyback=False):
    b=I['base2026']; k=I['cost']; P=I['net_price']; L={}
    for n in ('uscan','latam','doj','evk','mep'):
        v=b[n]; L[n]=[]
        for g in ext(c['g_'+n]): v*=1+g; L[n].append(v)
    L['eur']=[]; v=b['eur']
    for g in ext(c['g_uscan']): v*=1+g; L['eur'].append(v)
    q=[(1+I['infl'])**i for i in range(N)]
    L['geng']=[(u*P['geng_us']+x*P['geng_ex'])*z for u,x,z in zip(ext(c['geng_us']),ext(c['geng_ex']),q)]
    L['fay']=[(u*P['fay_us']+x*P['fay_ex'])*z for u,x,z in zip(ext(c['fay_us']),ext(c['fay_ex']),q)]
    L['otc']=[c['otc_peak']*c['otc_odds']*z for z in I['otc_ramp']]
    R=royalties(L['uscan'],I,buyback)
    F=[]; nol=I['nol']; cr=I['credits']; prev=sum(v for n,v in b.items() if n!='eur')-.30*b['uscan']
    for i in range(N):
        kept=R[i][0]
        cont=dict(crys_us=kept, latam=L['latam'][i]*(1-k['latam']), doj=L['doj'][i]*(1-k['doj']), evk=L['evk'][i]*(1-k['evk']),
                  mep=L['mep'][i]*(1-k['mep']), gt=(L['geng'][i]+L['fay'][i])*(1-k['gt']), otc=L['otc'][i]*(1-k['otc']))
        e=sum(cont.values())-c['rd'][i]-c['sga'][i]
        if e<0: nol-=e; t=0
        else:
            u=min(nol,I['nol_cap']*e); nol-=u; t=(e-u)*I['tax']; w=min(cr,I['credit_cap']*t); cr-=w; t=max(t-w,I['min_tax']*e)
        cs=kept+sum(L[n][i] for n in ('latam','doj','evk','mep','geng','fay','otc'))
        gaap=L['uscan'][i]+L['eur'][i]+cs-kept
        F.append(dict(y=Y[i],gaap=gaap,cashsales=cs,uscan=L['uscan'][i],o22=R[i][1],o25=R[i][2],kept=kept,eur=L['eur'][i],
             latam=L['latam'][i],doj=L['doj'][i],evk=L['evk'][i],mep=L['mep'][i],geng=L['geng'][i],fay=L['fay'][i],otc=L['otc'][i],
             gross=sum(cont.values()),rd=c['rd'][i],sga=c['sga'][i],ebit=e,tax=t,fcf=e-t-I['wc']*(cs-prev)-I['capex'],cont=cont)); prev=cs
    return F
def value(c,I,r=None,buyback=False,full=False):
    r=I['rate'] if r is None else r
    F=build(c,I,buyback); S0=I['shares_basic']+I['units']; P0=I['price']
    cash=I['cash_30sep26']+I['vouchers_net']-I['q4_use']-I['one_time_owed']-(540 if buyback else 0)
    last=max(F[-1]['fcf'],0); tv=last*(1+c['tail'])/(r-c['tail'])
    pv=sum(f['fcf']/(1+r)**(i+.5) for i,f in enumerate(F))+tv/(1+r)**N
    pv5=sum(f['fcf']/(1+r)**(i-4.5) for i,f in enumerate(F) if i>=5)+tv/(1+r)**(N-5)
    px5=P0
    for _ in range(400):
        c5=cash; new=0; pvr=0; path=[]
        for i,f in enumerate(F):
            c5+=f['fcf']+.03*max(c5,0); raised=0; pp=max(P0+(px5-P0)*min(i+1,5)/5,.5)
            if i==0 and c['sale']: raised+=c['sale']; c5+=c['sale']
            if c5<I['floor'] and i<10: raised+=I['floor']-c5; c5=I['floor']
            if raised: new+=raised/(.9*pp); pvr+=raised/(1+r)**(i+.5)
            path.append((raised,c5,S0+new,pp))
            if i==4: k5,n5=c5,S0+new
        v=max((cash+pv+pvr)/(S0+new),0); w=max((k5+pv5)/n5,.05)
        if abs(w-px5)<1e-7: break
        px5=.5*px5+.5*w
    return (v,px5,F,path,cash,pv,tv/(1+r)**N) if full else v
def idea(I,r):
    d=I['idea']; return d['sales']*d['margin']*(1-d['tax'])*d['mult']/d['shares']/(1+r)**d['year']
def total(I,r=None,fo=None,w=None):
    r=I['rate'] if r is None else r; fo=I['idea']['odds'] if fo is None else fo
    C=I['cases']; w=w or {n:c['p'] for n,c in C.items()}
    return (1-fo)*sum(w[n]*value(c,I,r) for n,c in C.items())+fo*idea(I,r)
def rng(I,w=None,fo=None,r=None):
    r=I['rate'] if r is None else r; fo2=I['idea']['odds'] if fo is None else fo; w=w or {n:c['p'] for n,c in I['cases'].items()}
    p5=(1-fo2)*sum(w[n]*value(c,I,r,full=True)[1] for n,c in I['cases'].items())+fo2*idea(I,r)*(1+r)**5
    lo,mid,hi=(total(I,x,fo,w) for x in (r+.02,r,r-.02))
    return min(lo,hi),mid,min(max(lo,hi),p5/1.07**5),p5
def ch(I,f):
    J=copy.deepcopy(I); f(J); return J
if __name__=='__main__':
    I=json.load(open(next((a for a in sys.argv[1:] if a.endswith('.json')),os.path.join(H,'rough_sum_inputs_v1.json'))))
    rows=[]
    for n,c in I['cases'].items():
        v,p5,F,path,cash,pv,tv=value(c,I,full=True)
        print('%s p%.2f value %.2f (14%% %.2f, 10%% %.2f) px5 %.2f start cash %.0f pv flows %.0f of which tail %.0f'%(n,c['p'],v,value(c,I,.14),value(c,I,.10),p5,cash,pv,tv))
        for k in ('gaap','uscan','o22','o25','kept','latam','doj','evk','mep','geng','fay','otc','ebit','fcf'): print('  %-6s'%k,[round(f[k]) for f in F])
        print('  raised',[round(x[0]) for x in path],'cash',[round(x[1]) for x in path][:8],'shares5 %.1f end %.1f'%(path[4][2],path[-1][2]))
        for f,x in zip(F,path): rows.append([n,f['y']]+[round(f[k],1) for k in ('uscan','o22','o25','kept','eur','latam','doj','evk','mep','geng','fay','otc','gaap','cashsales','gross','rd','sga','ebit','tax','fcf')]+[round(x[0],1),round(x[1],1),round(x[2],2),round(x[3],2)])
    if '--write' in sys.argv:
        with open(os.path.join(H,'rough_sum.csv'),'w',newline='') as h:
            w=csv.writer(h); w.writerow('case,year,crysvita_us_canada_royalty_gross,to_omers_2022,to_omers_2025,kept,europe_royalty_to_royalty_pharma,crysvita_latam,dojolvi,evkeeza,mepsevii,genglycos,fayuvi,otc_drug_after_odds,reported_sales,sales_after_royalty_buyers,after_cost_of_goods,research,selling_office,operating_profit_cash,tax,free_cash_flow,raised,cash_end,shares,price_path'.split(',')); w.writerows(rows)
    def show(t,x): print('%-40s lo %.2f mid %.2f top %.2f px5 %.2f'%((t,)+x))
    base=sum(c['p']*value(c,I) for c in I['cases'].values()); print('weighted without idea %.2f; idea today %.2f'%(base,idea(I,I['rate'])))
    x=rng(I); show('today',x); print('buy more %.2f to %.2f'%(x[0]*.75,x[2]*.75))
    A,B,C=list(I['cases'])
    for t,w in [('launch good (odds 25/47/28)',(.25,.47,.28)),('launch weak (55/36/9)',(.55,.36,.09)),('odds 30/45/25',(.30,.45,.25)),('odds 45/40/15',(.45,.40,.15)),('no good case (38/62/0)',(.38,.62,0))]: show(t,rng(I,dict(zip((A,B,C),w))))
    def scale(keys,m):
        def f(J):
            for c in J['cases'].values():
                for k in keys: c[k]=[z*m for z in c[k]]
        return f
    def grow(d):
        def f(J):
            for c in J['cases'].values(): c['g_uscan']=[g+(d if i<5 else 0) for i,g in enumerate(c['g_uscan'])]
        return f
    T=[('gene therapy patients -50%',scale(['geng_us','geng_ex','fay_us','fay_ex'],.5)),('no gene therapy sales, same costs',scale(['geng_us','geng_ex','fay_us','fay_ex'],0)),('gene therapy patients +50%',scale(['geng_us','geng_ex','fay_us','fay_ex'],1.5)),
       ('Crysvita US growth +3 pts to 2031',grow(.03)),('Crysvita US growth -3 pts',grow(-.03)),
       ('costs +10%',scale(['rd','sga'],1.1)),('costs -10%',scale(['rd','sga'],.9)),
       ('no OTC drug',lambda J:[c.update(otc_odds=0) for c in J['cases'].values()]),
       ('no royalty buyers (what was sold)',lambda J:J.update(omers22_cap=0,omers25_cap=0)),
       ('no tax losses',lambda J:J.update(nol=0,credits=0)),
       ('second share sale of 250',lambda J:[c.update(sale=c['sale']+250) for c in J['cases'].values()]),
       ('research cut to 200 by 2030, 150 by 2033',lambda J:[c.update(rd=[min(x,m) for x,m in zip(c['rd'],[350,290,240,200,180,165,150,135,120,110,100,90,80,75,70,65])]) for c in J['cases'].values()]),
       ('US patents hold to 2035 (flat 2032-35)',lambda J:[c.update(g_uscan=[max(g,0) if 5<=i<=8 else g for i,g in enumerate(c['g_uscan'])]) for c in J['cases'].values()]),
       ('US Crysvita falls 30% a year from 2032',lambda J:[c.update(g_uscan=[-.3 if 5<=i<=9 else g for i,g in enumerate(c['g_uscan'])]) for c in J['cases'].values()]),
       ('no idea',lambda J:J['idea'].update(odds=0)),('idea 5%',lambda J:J['idea'].update(odds=.05))]
    for t,f in T: show(t,rng(ch(I,f)))
    show('10% rate',rng(I,r=.10)); show('14% rate',rng(I,r=.14))
    bb=sum(c['p']*value(c,I,buyback=True) for c in I['cases'].values()); print('use the $540M option at the start of 2027: %.2f against %.2f'%(bb,base))
    K=ch(I,scale(['rd','sga'],1-I['buyer']['saves'])); bv={n:value(c,K) for n,c in K['cases'].items()}
    print('buyer value',{n[0]:round(v,2) for n,v in bv.items()},'line %.2f'%sum(I['buyer']['odds']*c['p']*(bv[n]-value(c,I)) for n,c in I['cases'].items()))
    print('GAAP profit, rough (cash result + sold royalties - 80 non-cash interest - 35 amortization + 25 interest income):',{n[0]:[round(f['ebit']+f['o22']+f['o25']+f['eur']-80-35+25) for f in build(c,I)[:4]] for n,c in I['cases'].items()})
    tab=[.99,.92,.84,.73,.62,.5,.44,.38,.33,.28,.21,.16,.12,.08,.06,.03]; X=[.1,.17,.25,.33,.42,.5,.56,.62,.71,.83,1,1.25,1.67,2.5,4,7]   # loss-maker row of shared/scripts/half.py
    import math
    def lost(x):
        i=next(i for i in range(1,len(X)) if x<=X[i]); w=math.log(x/X[i-1])/math.log(X[i]/X[i-1]); return tab[i-1]*(1-w)+tab[i]*w
    own=sum(c['p']*lost(value(c,I,full=True)[1]/I['price']) for c in I['cases'].values()); print('chance of losing half, own cases %.2f'%own)
    lo,hi=.5,2.5
    for _ in range(40):
        m=(lo+hi)/2; lo,hi=(m,hi) if total(ch(I,scale(['geng_us','geng_ex','fay_us','fay_ex'],m)))<I['price'] else (lo,m)
    print('gene therapy patients times %.2f give a fair value equal to the price'%lo)
    lo,hi=.5,2.5
    for _ in range(40):
        m=(lo+hi)/2; lo,hi=(m,hi) if rng(ch(I,scale(['geng_us','geng_ex','fay_us','fay_ex'],m)))[2]<I['price'] else (lo,m)
    print('gene therapy patients times %.2f put the price at the top of the range'%lo)
