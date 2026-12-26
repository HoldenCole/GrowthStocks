"""Rough sum for Centrus. Every $ in millions, shares in millions. Reads rough_sum_inputs.csv for the record;
the same values are typed below so that tests can change one at a time."""
import copy, csv, json, os, sys
HERE=os.path.dirname(os.path.abspath(__file__))
C=0.036458  # million SWU a year per cascade group
Y0,Y5,END=2027,2031,2061
CASES={
'Bear':dict(odds=.22,sched={2032:8,2033:16,2034:26},capex=2700,p=140,c=85,out=.90,grant=540,gshift=1,credit=0,
  bgp=[80,10,10,0,0],bsales=[380,60,50,0,0],corp=45,growth=40,west=[14,15,16,17,18],sp=20,mincash=150,refi=0,hall2=False,prof=[.18,.20,.20,.18,.14,.10]),
'Base':dict(odds=.45,sched={2030:8,2031:20,2032:36,2033:50,2034:60},capex=1600,p=190,c=65,out=.95,grant=900,gshift=1,credit=62.4,
  bgp=[90,35,30,30,15],bsales=[420,200,180,180,80],corp=45,growth=45,west=[17,20,23,27,28],sp=20,mincash=250,refi=.5,hall2=False),
'Bull':dict(odds=.15,sched={2029:8,2030:26,2031:50,2032:74,2033:96},capex=1200,p=240,c=55,out=.97,grant=900,gshift=0,credit=62.4,
  bgp=[100,60,50,50,40],bsales=[450,280,250,250,200],corp=55,growth=45,west=[18,21,25,29,31],sp=25,mincash=300,refi=1.0,hall2=True)}
G=dict(price=79.67,r=.12,cash=2141.1,q4=230,sh=22.90,debtlike=71,c30=402.5,c32=805,infl=.02,tax=.23,nol=505.2,ic=.04,upkeep=.015,extra=0,disc=.10)
WSALES=[215,235,255,275,285]
# share of the grant by year on the company's plan (2027..2031): 60 2026-7,120,180; then 90 a year; plus 54 a year of milestones
GR=[(120+54)/900,(240+54)/900,(90+54)/900,(90+54)/900,(90+54)/900]
WARR=[(2.203978,226.8625,2028),(1.836648,272.235,2029),(1.574270,317.6075,2030),(1.377486,362.98,2031)]

def run(k,g=G,cases=CASES,r=None):
    a=cases[k]; r=g['r'] if r is None else r
    yrs=list(range(Y0,END+1)); last=max(a['sched'])
    cum={}; n=0
    for y in range(2026,END+1):
        n=a['sched'].get(y,n); cum[y]=n
    total=cum[END]*C*a['capex']
    # spending from 2027: total less 516.6 paid or owed by end 2026. Bear has its own profile (spends on plan, finishes late).
    # Others: each stage paid 15/25/30/20/10% from four years before to its own year; the part due before 2027 is spread by the same weights
    done=226.4+60.2+g['q4']; left=max(0,total-done); wt={}; prev=0
    if a.get('prof'): wt=dict(zip(range(2027,2033),a['prof']))
    else:
        for y,v in sorted(a['sched'].items()):
            for d,w in ((4,.15),(3,.25),(2,.30),(1,.20),(0,.10)):
                if y-d>=Y0: wt[y-d]=wt.get(y-d,0)+(v-prev)*w
            prev=v
    spend={y:left*w/sum(wt.values()) for y,w in wt.items()}
    cap2={}; n2={}
    if a['hall2']:
        for i,y in enumerate(range(2036,2041)):
            cap2[y]=.7*(i+1)
            for d,w in ((3,.15),(2,.30),(1,.40),(0,.15)): n2[y-d]=n2.get(y-d,0)+.7*a['capex']*.8*w*(1+g['infl'])**9
    nol=g['nol']; rows=[]; base_dep=0; hist=[]
    for i,y in enumerate(yrs):
        f=(1+g['infl'])**(y-2026)
        swu=(cum[y-1]+(cum[y]-cum[y-1])*.5)*C*a['out']
        if a['hall2']:
            c1=cap2.get(y,3.5 if y>2040 else 0); c0=cap2.get(y-1,3.5 if y>2041 else 0) if y>2036 else 0
            swu+=(c0+(c1-c0)*.5)*a['out']
        sales_p=swu*a['p']*f; cost_p=swu*a['c']*f
        j=min(i,4)
        bg=a['bgp'][i] if i<5 else (a['bgp'][4]*.5 if i==5 else 0); bs=a['bsales'][i] if i<5 else (a['bsales'][4]*.5 if i==5 else 0)
        w=a['west'][j]*(1.03**max(0,i-4)); ws=WSALES[j]*(1.03**max(0,i-4))*(.85 if k=='Bear' else 1)
        corp=a['corp']*f; gro=a['growth'] if y<=2030 else 0
        ebitda=sales_p-cost_p+bg+w-corp-gro
        cx=spend.get(y,0)+n2.get(y,0)
        up=g['upkeep']*a['capex']*C*cum[max(2026,y-3)]*f*(1 if y>2030 else 0)
        gi=y-Y0-a['gshift']; gr=a['grant']*(GR[gi] if 0<=gi<5 else 0)
        cr=a['credit'] if y==2029 else 0
        dep=(total+sum(v for q,v in n2.items() if q<=y)-min(a['grant'],total))/15 if cum[y]>0 and y<max(last,2040 if a['hall2'] else 0)+15 else 0
        dep=dep*min(1,cum[y]/cum[END]); bookdep=dep*15/25
        ti=ebitda-w-dep-up; used=0
        if ti<0: nol-=ti; tx=0
        else: used=min(nol,.8*ti); nol-=used; tx=g['tax']*(ti-used)
        rows.append(dict(y=y,swu=swu,plant=sales_p,sales=sales_p+bs+ws,ebitda=ebitda,capex=cx+up,grant=gr+cr,tax=tx,
            fcf=ebitda-.35*w-tx-cx-up+gr+cr,ebit=ebitda-bookdep-a['sp'],plant_cash=sales_p-cost_p))
    # value at end 2031 of what comes after, then net cash and shares
    pv5=sum(x['fcf']/(1+r)**(x['y']-Y5) for x in rows if x['y']>Y5)
    P=g['price']
    for _ in range(400):
        cash=g['cash']-g['q4']+g['extra']*0; sh=g['sh']; debt=0; raised=[]; out=[]
        path=lambda y:g['price']+(P-g['price'])*(y-2026)/5
        for x in rows[:5]:
            y=x['y']; cash+=x['fcf']+g['ic']*max(cash,0)-.0225*(g['c30'] if y<=2030 else 0)-.08*debt+(g['extra'] if y==2028 else 0)
            debt*=.9 if debt else 1
            if y==2030: cash-=g['c30']*(1-a['refi']); debt+=g['c30']*a['refi']
            pp=max(path(y),1.); new=0
            if cash<a['mincash']:
                need=a['mincash']-cash; new=need/(pp*(1-g['disc'])); cash+=need; raised.append((y,round(need),round(new,2),round(pp,2)))
            sh+=new+a['sp']/pp
            for q,K,e in WARR:
                if e==y and pp>K: sh+=q*(1-K/pp)
            if y==2030 and pp>97.5: sh+=g['c30']/97.5*(1-97.5/pp)
            out.append(dict(y=y,cash=cash,sh=sh,debt=debt,path=pp,new=new))
        eq=pv5+cash-debt-g['c32']-g['debtlike']
        val=max(eq,0)/sh
        if val>229.62: val=max(eq,0)/(sh+3.506*(1-229.62/val))
        if abs(val-P)<.001: break
        P=.6*P+.4*val
    return dict(case=k,px5=P,now=P/(1+r)**5,eq=eq,pv5=pv5,rows=rows,fin=out,raised=raised,total=total,late=sum(min(0,x['fcf']) for x in rows if 2031<x['y']<=2035))

STOP=dict(odds=.18,spend27=350,cancel=150,broker=[80,10,10,0,0],corp=[45,25,20,15,15],west=116)
def stop(g=G,r=None,a=STOP):
    """Second bear road (added after the first run): managers stop at the end of 2027. The old notes stay until due. Nothing sold later."""
    r=g['r'] if r is None else r
    cash=g['cash']-g['q4']; sh=g['sh']; out=[]
    for i,y in enumerate(range(2027,2032)):
        cash+=a['broker'][i]-a['corp'][i]-(a['spend27']+45 if y==2027 else 0)-(a['cancel'] if y==2028 else 0)+g['ic']*max(cash,0)-(9 if y<=2030 else 0)
        if y==2030: cash-=g['c30']
        sh+=(20 if y==2027 else 5)/40; out.append((y,round(cash),round(sh,2)))
    px5=max(0,cash-g['c32']-g['debtlike']+a['west'])/sh
    return dict(px5=px5,now=px5/(1+r)**5,path=out)
ODDS=dict(Stop=.18,Bear=.22,Base=.45,Bull=.15)
def val(k,g,cases,r):
    z=stop(g,r) if k=='Stop' else run(k,g,cases,r)
    return z['now'],z['px5']
def weighted(g=G,cases=CASES,odds=ODDS,t=0):
    """t = years from today at which the range is stated (event days)"""
    o={d:sum(odds[k]*val(k,g,cases,g['r']+d)[0]*(1+g['r']+d)**t for k in odds) for d in (-.02,0,.02)}
    p5=sum(odds[k]*val(k,g,cases,g['r'])[1] for k in odds)
    sev=p5/1.07**(5-t)
    return dict(fair=o[0],low=o[.02],hi=o[-.02],seven=sev,top=min(o[-.02],sev),p5=p5)
def ch(over,g=G,odds=ODDS,**kw):
    """over: {case:{key:value}}; '*' for all three"""
    c=copy.deepcopy(CASES)
    for k in c: c[k].update(over.get('*',{})); c[k].update(over.get(k,{}))
    return weighted(dict(g,**kw),c,odds)
def irr(p,c,capex,infl=.02,life=25,tax=.0,grant=0):
    """whole-life return per SWU of capacity; spend spread over the 3 years before, sold from year 1"""
    fl=[-(capex-grant)*.4,-(capex-grant)*.4,-(capex-grant)*.2]+[(p-c)*(1+infl)**(i+3)-.015*capex*(1+infl)**(i+3) for i in range(life)]
    lo,hi=-.5,1.
    for _ in range(80):
        m=(lo+hi)/2
        v=sum(x/(1+m)**i for i,x in enumerate(fl)); lo,hi=(m,hi) if v>0 else (lo,m)
    return m
def fmt(w): return '%6.2f  (%.2f to %.2f)'%(w['fair'],w['low'],w['top'])
if __name__=='__main__':
    rec=[]
    z=stop(); print('Stop',{q:z[q] for q in ('px5','now','path')})
    for k in CASES:
        z=run(k); print('\n%s: 2031 price %.2f, today %.2f | value after 2031 %.0f, equity 2031 %.0f, plant total %.0f'%(k,z['px5'],z['now'],z['pv5'],z['eq'],z['total']),'sold',z['raised'])
        for x in z['rows'][:10]: print('  ',{q:round(v,2) if q=='swu' else round(v) for q,v in x.items()})
        for x in z['fin']: print('    ',{q:round(v,2) for q,v in x.items()})
        for x in z['rows'][:10]:
            f=next((q for q in z['fin'] if q['y']==x['y']),{})
            rec.append(dict(case=k,year=x['y'],**{q:round(x[q],3) for q in ('swu','plant','sales','plant_cash','ebitda','ebit','capex','grant','tax','fcf')},cash_end=round(f['cash'],1) if f else '',shares=round(f['sh'],2) if f else '',new_shares=round(f['new'],2) if f else '',price_path=round(f['path'],2) if f else ''))
    with open(os.path.join(HERE,'rough_sum_years.csv'),'w',newline='') as fh:
        w=csv.DictWriter(fh,rec[0].keys(),lineterminator='\n'); w.writeheader(); w.writerows(rec)
    print('\nMAIN',fmt(weighted()),weighted())
    T=[]
    def t(n,w): T.append((n,w)); print('%-62s %s'%(n,fmt(w)))
    t('As above',weighted())
    t('Discount 10%',weighted(dict(G,r=.10))); t('Discount 15%',weighted(dict(G,r=.15)))
    for d in (-30,30): t('SWU price %+d in all cases'%d,ch({k:{'p':CASES[k]['p']+d} for k in CASES}))
    for m in (.8,1.25): t('Plant cost x%.2f'%m,ch({k:{'capex':CASES[k]['capex']*m} for k in CASES}))
    for d in (-15,15): t('Cash cost %+d'%d,ch({k:{'c':CASES[k]['c']+d} for k in CASES}))
    t('Broker keeps $50M more a year 2028-31 (new supply found)',ch({k:{'bgp':[CASES[k]['bgp'][0]]+[x+50 for x in CASES[k]['bgp'][1:]]} for k in CASES}))
    t('No federal award',ch({'*':{'grant':0}}))
    t('Bull builds no second hall',ch({'Bull':{'hall2':False}}))
    t('Bull odds 5%',weighted(odds=dict(Stop=.20,Bear=.25,Base=.50,Bull=.05)))
    t('Bull odds 30%',weighted(odds=dict(Stop=.14,Bear=.18,Base=.38,Bull=.30)))
    t('Bull odds 50%',weighted(odds=dict(Stop=.10,Bear=.13,Base=.27,Bull=.50)))
    t('First version: no early stop, bear 40%',weighted(odds=dict(Stop=0,Bear=.40,Base=.45,Bull=.15)))
    print('\nEVENTS')
    ev=[('Lease signed, plain terms (by Feb 2027)',ch({},odds=dict(Stop=.12,Bear=.22,Base=.49,Bull=.17),),.15),
        ]
    def e(n,odds,over,t):
        c=copy.deepcopy(CASES)
        for k in over: c[k].update(over[k])
        w=weighted(G,c,odds,t); print('%-62s %s'%(n,fmt(w))); return w
    late={'Base':{'sched':{2031:8,2032:20,2033:36,2034:50,2035:60},'gshift':2},'Bull':{'sched':{2030:8,2031:26,2032:50,2033:74,2034:96},'gshift':1}}
    e('No news, March 2027',ODDS,{},.2)
    e('Lease signed (Stop 12 Bear 22 Base 49 Bull 17)',dict(Stop=.12,Bear=.22,Base=.49,Bull=.17),{},.05)
    e('Lease slips past June (28/24/37/11), base and bull a year later',dict(Stop=.28,Bear=.24,Base=.37,Bull=.11),late,.5)
    e('Cost good: 1200/SWU full plant (8/15/50/27), base 1400',dict(Stop=.08,Bear=.15,Base=.50,Bull=.27),{'Base':{'capex':1400}},.25)
    e('Cost very good: 900/SWU (5/12/48/35), base 1100, bull 900',dict(Stop=.05,Bear=.12,Base=.48,Bull=.35),{'Base':{'capex':1100},'Bull':{'capex':900}},.25)
    e('Cost weak: 2000/SWU (30/28/35/7), base 2000, bull 1500',dict(Stop=.30,Bear=.28,Base=.35,Bull=.07),{'Base':{'capex':2000},'Bull':{'capex':1500}},.25)
    e('Both good: lease + 1200 (4/14/52/30), base 1400',dict(Stop=.04,Bear=.14,Base=.52,Bull=.30),{'Base':{'capex':1400}},.25)
    e('Report good (15/21/47/17)',dict(Stop=.15,Bear=.21,Base=.47,Bull=.17),{},.12)
    e('Report weak (20/24/43/13)',dict(Stop=.20,Bear=.24,Base=.43,Bull=.13),{},.12)
    print('\nPRICED LIKE URENCO: 15 x 2036 EBITDA instead of cash flows after 2036')
    tot=0; p5=0
    for k in CASES:
        z=run(k); nc=z['fin'][-1]['cash']-z['fin'][-1]['debt']-G['c32']-G['debtlike']
        pv=sum(x['fcf']/1.12**(x['y']-2031) for x in z['rows'] if 2031<x['y']<=2036)
        for m in (10,15):
            v=(nc+pv+m*z['rows'][9]['ebitda']/1.12**5)/z['fin'][-1]['sh']; print('  ',k,m,'x: 2031 %.2f today %.2f'%(max(v,0),max(v,0)/1.12**5))
            if m==15: tot+=ODDS[k]*max(v,0)/1.12**5
    print('   weighted at 15x',round(tot+ODDS['Stop']*stop()['now'],2))
    print('\nRETURNS on plant money, before tax, 25 years, 2% inflation; with share of award per SWU')
    out=[]
    for cap in (700,900,1200,1600,2000,2700):
        row=[cap]
        for p in (110,150,180,200,250): row.append(round(100*irr(p,65,cap),1))
        out.append(row); print('  ',row, 'with award (257/SWU) at 200:',round(100*irr(200,65,cap,grant=257),1))
    with open(os.path.join(HERE,'plant_returns.csv'),'w',newline='') as fh:
        w=csv.writer(fh,lineterminator='\n'); w.writerow(['plant_cost_usd_per_swu','price_110_return_pct','price_150','price_180','price_200','price_250']); w.writerows(out)
    with open(os.path.join(HERE,'rough_sum_tests.csv'),'w',newline='') as fh:
        w=csv.writer(fh,lineterminator='\n'); w.writerow(['test','fair','low','top']); w.writerows([(n,round(x['fair'],2),round(x['low'],2),round(x['top'],2)) for n,x in T])
