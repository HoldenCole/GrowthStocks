"""Second calculation of the NTLA rNPV in plain Python. It reads the inputs from model.py and repeats none of the workbook formulas.
The workbook uses average prices and trial odds in each case. This script also weighs their low, middle and high values separately, with a floor at zero for each
combination, and gives the difference to the workbook. It also works out the spread of real outcomes, the reruns, the items left out, and what flips the signal.
Usage: build NTLA, run python3 companies/NTLA/independent_check.py, then build again. Writes data/processed/flips.json and reruns.json, which the rNPV tab shows."""
import pathlib, sys, datetime as dt
sys.path.insert(0,'/home/user/GrowthStocks/companies/NTLA'); sys.path.insert(0,'/home/user/GrowthStocks/shared/scripts')
import model, json
FIX=1
c=model.config(); Q9=[c['hist']['Q'][e] for e in ('2026-03-31','2026-06-30','2026-09-30')]; REV9=sum(x['rev'] for x in Q9); NWC0=Q9[2]['ar']+Q9[2]['inv']+Q9[2]['oca']-Q9[2]['ap']; Cs=('Bear','Base','Bull'); D0=dt.date.fromisoformat(c['price_date'])
OV={}
def run(n,w=None,ret=False):
    i=Cs.index(n); S={x[0]:(x[4][i] if isinstance(x[4],list) else x[4]) for x in c['scalars']}
    A={x[0]:(x[4][n] if isinstance(x[4],dict) else x[4]) for x in c['series']}
    S.update({k:v for k,v in OV.items()}); w=w or S['wacc']; f0=lambda x:x-S['tax_rate']*max(0,x); Y=range(2026,2051); inf=S['infl']; ero=S['ero']; tx=S['tax_rate']
    g=lambda k,y:A[k][min(y,2036)-2026]
    df={y:1 if y==2026 else (1+w)**-((dt.date(y,7,1)-D0).days/365) for y in Y}; px={y:(1+inf)**(y-2026) for y in Y}
    ex={y:(1-ero)**max(0,y-2027-S['lz_ex']+1) for y in Y}
    base=S['lz_us']*S['lz_elig']; lo=base*S['lz_ltp']; oo=base*(1-S['lz_ltp']); new=S['lz_new']; P=S['lz_p']
    ops=[];lz={};cum=0; pr={}
    LO,OO=lo,oo; sf=dev=None
    for y in Y:
        lt=LO*S['lz_sw']*g('lz_win',y)*ex[y]; ot=OO*g('lz_od',y)*ex[y]; pts=lt+ot; cum+=pts
        p=0 if y==2026 else P
        us=pts*S['lz_price']*px[y]; rev=us*(1+(S['lz_exus'] if y>=2029 else 0))*p
        pay=1 if y==2026 else .35+.65*P if y==2027 else P
        if y<=2036: sf=A['lz_fix'][y-2026]*pay; dev=A['lz_dev'][y-2026]*pay
        else: sf*=(1+inf)*ex[y]/ex[y-1]; dev*=ex[y]/ex[y-1]
        op=rev-us*p*(S['lz_cog']+S['roy1']+S['roy2']+S['lz_sellv'])-sf-dev
        lz[y]=dict(op=op,us=rev,rev=rev,pts=pts,cum=cum,cost=us*p*(S['lz_cog']+S['lz_sellv'])+sf+dev)
        if y>=2027:
            k=1 if FIX else P
            LO=LO-lt*k+new*lo; OO=OO-ot*k+new*oo
    if sum(f0(lz[y]['op'])*df[y] for y in Y if y>=2029)<=0:
        for y in Y:
            if y>=2029: lz[y]['op']=0; lz[y]['rev']=0; lz[y]['cost']=0
    for d in('cm','pn'):
        s=lambda x:S[f'{d}_{x}']; L=s('launch'); r={}
        for y in Y:
            er=(1-ero)**max(0,y-L-s('ex')+1); f=min(1,max(0,(y-L+.5)/s('ramp')))*er
            n_=1000*s('pop')*(1-S['nx_hla'])*s('pen')*f; full=s('p1')*s('p2')*s('p3')
            rev=n_*S['nx_price']/1000*px[y]*(1+S['nx_exus'])*(full if y>=L else 0)
            comm=S['sellv']*rev+s('fix')*px[y]*(full*er if y>=L else .5*s('p1')*s('p2') if y==L-1 else 0)
            pf=1 if y<=2027 else full if y>=L else s('p1')*s('p2') if y==L-1 else s('p1')
            dv=A[d+'_dev'][min(y,2036)-2026]*pf*(1 if y<=2036 else er)
            op=(1-S['nx_regn'])*(rev*(1-S['nx_cog']-S['roy1']-S['roy2'])-comm-dv); r[y]=dict(op=op,rev=rev,gross=op/(1-S['nx_regn']),cost=rev*S['nx_cog']+comm+dv)
        if sum(f0(r[y]['op'])*df[y] for y in Y if y>=2028)<=0 and not(d=='cm' and S['cm_force']==1):
            for y in Y:
                if y>=2028: r[y]=dict(op=0,rev=0,gross=0,cost=0)
        pr[d]=r
    pool=S['nol0']; tot={}; parts={k:0 for k in('lz','cm','pn','lic','urd','gna','sbc','taxo','capwc')}
    def tail(k,g_):
        v=list(A[k]); 
        while len(v)<25: v.append(v[-1]*(1+S[g_]))
        return v
    lic,urd,gna,sbc=tail('lic_d','t_lic'),tail('urd_d','t_rd'),tail('gna_d','t_oh'),tail('sbc_pct','t_oh')
    revs=[]; flow={}
    for j,y in enumerate(Y):
        o={'lz':lz[y]['op'],'cm':pr['cm'][y]['op'],'pn':pr['pn'][y]['op']}; t={k:tx*max(0,v) for k,v in o.items()}
        ebt=sum(o.values())+lic[j]-urd[j]-gna[j]-sbc[j]
        used=0 if j==0 else min(pool,S['nol_lim']*sum(max(0,v) for v in o.values())); pool=pool-used+max(0,-ebt)
        cred=tx*used; capd=max(0,sum(t.values())-cred-tx*max(0,ebt))
        tr=lz[y]['rev']+pr['cm'][y]['rev']+pr['pn'][y]['rev']+lic[j]+sum(max(0,-S['nx_regn']*pr[d][y]['gross']) for d in pr); revs.append(tr)
        mt=S['min_tax']/(4 if j==0 else 1)
        cap=A['capex_core_d'][min(j,10)]
        flow[y]=sum(o.values())-sum(t.values())+cred+capd-mt-cap+lic[j]-urd[j]-gna[j]-sbc[j]
        for k in o: parts[k]+=(o[k]-t[k])*df[y]
        for k,v in(('lic',lic[j]),('urd',-urd[j]),('gna',-gna[j]),('sbc',-sbc[j]),('taxo',cred+capd-mt),('capwc',-cap)): parts[k]+=v*df[y]
    rs=[7,23,14,6.6]; parts['sbc']+=sum(x*df[2026+j] for j,x in enumerate(rs)); parts['stop']=0
    # working capital: receivables and stock follow revenue, payables follow cash costs, other current assets flat; opening balances 30 Sep 2026
    cost=[lz[y]['cost']+pr['cm'][y]['cost']+pr['pn'][y]['cost']+urd[k_]+gna[k_] for k_,y in enumerate(Y)]
    def nwc(k_):
        rv=revs[k_]+(REV9 if k_==0 else 0); a=min(k_,10); return (A['ar_pct'][a]+A['inv_pct'][a])*rv+A['oca_pct'][a]-A['ap_pct'][0]*(1 if k_==0 else cost[k_]/(cost[0]*4))
    wc=[nwc(0)-NWC0]+[nwc(k_)-nwc(k_-1) for k_ in range(1,25)]; wc[-1]-=nwc(24)
    parts['capwc']-=sum(x*df[2026+j] for j,x in enumerate(wc))
    V=0; shut={}
    for y in reversed(Y):
        if y<2037: break
        V=max(0,flow[y]*df[y]+V); shut[y]=V<=0
    c_=False
    for y in range(2037,2051):
        c_=c_ or shut[y]
        if c_: parts['stop']-=flow[y]*df[y]
    parts['plat']=S['plat']; ops_=sum(parts.values()); eq=ops_+614.807-73.731+S['other_claims']; N=140.358512+6.298156
    v=eq/N
    if v>36.57: v=(eq+5.70049*36.57)/(N+5.70049)
    return dict(lzon=any(lz[y]['rev'] for y in Y if y>=2029),cmon=any(pr['cm'][y]['gross'] for y in Y if y>=2028),pnon=any(pr['pn'][y]['gross'] for y in Y if y>=2028),parts=parts,ops=ops_,eq=eq,v=max(.01,v),pts=lz,revs=revs,flow=flow)

P3=(.35,.45,.20); P=c['price']; N0=140.358512+6.298156; RATES=(.08,.09,.10,.11,.12,.13,.14)
L3=model.FREE     # low, middle and high of the inputs that do not move with lonvo-z uptake
MUL={}            # yearly multipliers on a series, for the reruns: {series: {case: [11 numbers]}}
SER={x[0]:x for x in c['series']}; KEEP={k:(dict(v[4]) if isinstance(v[4],dict) else {n:v[4] for n in Cs}) for k,v in SER.items()}
def setser(mul):
    for k in KEEP:
        new={n:[a*b for a,b in zip(KEEP[k][n],mul[k][n])] if k in mul else KEEP[k][n] for n in Cs}
        if isinstance(SER[k][4],dict): SER[k][4].update(new)
        else: SER[k][4][:]=new['Base'] if k in mul else KEEP[k]['Base']
COMB=[(P3[a]*P3[b]*P3[d],(a,b,d)) for a in range(3) for b in range(3) for d in range(3)]
def put(ix,sc={}):
    for (k,opts),j in zip(L3.items(),ix): OV.update(opts[j])
    for k,f in sc.items(): OV[k]=min(OV[k]*f,1) if k=='cm_p2' else OV[k]*f
def case(n,w=.11,extra={},sc={},link=False):
    """value per share of one case: 27 combinations, or one if everything moves with the case"""
    i=Cs.index(n); v=0
    for q,ix in (COMB if not link else [(1,(i,i,i))]):
        OV.clear(); put(ix,sc); OV.update(extra(i) if callable(extra) else extra); v+=q*run(n,w)['v']
    OV.clear(); return v
def wtd(p=P3,w=.11,**k): return sum(q*case(n,w,**k) for q,n in zip(p,Cs))
fr=c['frontier']; pv=(fr['rev']*fr['margin']*fr['mult']+fr['net_cash'])/fr['shares']/1.11**fr['years']; o=0; bi=lambda x:x*(1-o)+o*pv
def top(p=P3,lam=0,**k):
    """top of the start-buying range: the lower of value at 9% and the price that still earns 7% a year"""
    f=lambda w:bi((1-lam)*wtd(p,w,**k)+(lam*wtd(p,w,link=True) if lam else 0)); return min(f(.09),f(.11)*(1.11/1.07)**5)
def solve(g,lo,hi,target):
    a,b=g(lo)-target,g(hi)-target
    if a*b>0: return None
    for _ in range(22):
        m=(lo+hi)/2; v=g(m)-target
        if v*a>0: lo=m
        else: hi=m
    return (lo+hi)/2
def ps(eq,raise_=0,px=None):
    E=eq+.95*raise_; n=N0+raise_/(px or P); v=E/n
    if v>36.57: v=(E+5.70049*36.57)/(n+5.70049)
    return max(.01,v)
def outcomes(n,w=.11,extra={}):
    """every real outcome of a case after approval and both trials: (chance, equity, equity if a buyer halves company costs, lonvo-z approved, heart trial won, price index)"""
    i=Cs.index(n); S={x[0]:(x[4][i] if isinstance(x[4],list) else x[4]) for x in c['scalars']}; out=[]
    for q,ix in COMB:
        OV.clear(); put(ix); p2=OV['cm_p2']; r0=run(n,w); full=S['cm_p1']*p2*S['cm_p3']; pf=S['pn_p1']*S['pn_p2']*S['pn_p3']; OV.clear()
        for A_,pa in((1,S['lz_p']),(0,1-S['lz_p'])):
            for H,ph in((1,full),(0,1-full)) if r0['cmon'] else ((0,1),):
                for K,pk in((1,pf),(0,1-pf)) if r0['pnon'] else ((0,1),):
                    OV.clear(); put(ix); OV['lz_p']=A_ or 1e-6
                    if r0['cmon']: OV.update({'cm_p1':1,'cm_p2':1 if H else 1e-9,'cm_p3':1,'cm_force':1})   # a trial that runs and fails still costs its money
                    else: OV['cm_p2']=1e-9
                    OV.update({'pn_p1':1,'pn_p2':1,'pn_p3':1} if K else {'pn_p2':1e-9}); r=run(n,w); out.append((q*pa*ph*pk,r['eq'],r['eq']+.5*-sum(r['parts'][k] for k in('urd','gna','sbc')),A_,H,ix[0]))
    OV.clear(); return out
allc=lambda v:{n:v for n in Cs}; up=lambda f:allc([1,1]+[f]*9)
def late(k): return {n:[1,0]+[KEEP[k][n][j-1]/KEEP[k][n][j] for j in range(2,11)] for n in Cs}
flat=lambda k,v:(lambda i:{k:v})
TESTS=[('now','Model as it stands',{},{},{}),('win_up','Lonvo-z: 50% more patients from 2028, same sales team, all cases',{'lz_win':up(1.5),'lz_od':up(1.5)},{},{}),('win_dn','Lonvo-z: half the patients from 2028, all cases',{'lz_win':up(.5),'lz_od':up(.5)},{},{}),
 ('late','Lonvo-z: launch one year late, costs unchanged',{'lz_win':late('lz_win'),'lz_od':late('lz_od')},{},{}),('hem','Lonvo-z: base stays at the Hemgenix pace after 2030 (about 140 patients a year)',None,{},{}),('slide','Lonvo-z: share of switchers falls 7% a year after 2031, all cases',{k:allc([1]*6+[.93**j for j in range(1,6)]) for k in('lz_win','lz_od')},{},{}),
 ('p_lo','Lonvo-z: net price 1.4m, my low, for certain',{},{'lz_price':1.4,'lz_cog':.12},{}),('p_hi','Lonvo-z: net price 2.4m, my high, for certain',{},{'lz_price':2.4,'lz_cog':.06},{}),('ok','Lonvo-z: approved for certain',{},{'lz_p':1},{}),('crl','Lonvo-z: turned down for good',{},{'lz_p':.0001},{}),
 ('nx0','Nex-z: heart trial fails for certain, after its cost is spent',{},lambda i:{'cm_p2':1e-6,'cm_force':0 if i==0 else 1},{}),('nx1','Nex-z: heart trial wins and is approved for certain',{},{'cm_p1':1,'cm_p2':1,'cm_p3':1},{}),('nxb','Nex-z: heart trial at the 55% industry success rate',{},{'cm_p2':.552},{}),('nx_px','Nex-z: net price 0.9m, my high, for certain',{},{'nx_price':900,'nx_cog':.09},{}),
 ('pen35','Nex-z: bull treats 3.5% a year, as before the review',{},lambda i:{'cm_pen':.035} if i==2 else {},{}),('lic0','No second patent licence is needed',{},{'roy2':0},{}),('lic6','Second patent licence at 6% of sales, for certain',{},{'roy2':.06},{}),('nol60','Tax losses offset only 60% of profit, as before the review',{},{'nol_lim':.6},{}),
 ('rd','Research not tied to a drug never below 110 a year in base',{'urd_d':{**allc([1]*11),'Base':[max(1,110/x) if j else 1 for j,x in enumerate(KEEP['urd_d']['Base'])]}},{},{}),('cut','Research, overhead and stock comp 25% lower from 2028, all cases',{k:up(.75) for k in('urd_d','gna_d','sbc_pct')},{},{}),('plat0','Nothing for the early platform',{},{'plat':0},{})]
def hem_mul():
    """base uptake after 2030 scaled year by year so that about 140 people are treated"""
    f=[1]*11
    for j in range(5,11):
        lo,hi=0,1
        for _ in range(25):
            f[j]=(lo+hi)/2; setser({k:{**allc([1]*11),'Base':f} for k in('lz_win','lz_od')}); OV.clear(); x=run('Base')['pts'][2026+j]['pts']
            if x>140: hi=f[j]
            else: lo=f[j]
    setser({}); return {k:{**allc([1]*11),'Base':f} for k in('lz_win','lz_od')}
if __name__=='__main__':
    D=pathlib.Path(__file__).parent/'data/processed'; J={}
    J['avg']={str(w):[run(n,w)['v'] for n in Cs] for w in RATES}; J['val']={str(w):[case(n,w) for n in Cs] for w in RATES}; J['full']={str(w):[case(n,w,link=True) for n in Cs] for w in RATES}
    for k in('avg','val','full'): print(k,{w:[round(x,3) for x in v]+[round(sum(a*b for a,b in zip(P3,v)),3)] for w,v in J[k].items() if w in('0.13','0.11','0.09')})
    J['w']=sum(a*b for a,b in zip(P3,J['val']['0.11']))
    st=[]
    for n in Cs:
        s=[0,0,0]; i=Cs.index(n); S={x[0]:(x[4][i] if isinstance(x[4],list) else x[4]) for x in c['scalars']}
        for q,ix in COMB:
            OV.clear(); put(ix); p2=OV['cm_p2']; r=run(n); s[0]+=q*S['lz_p']*r['lzon']; s[1]+=q*S['cm_p1']*p2*S['cm_p3']*r['cmon']; s[2]+=q*S['pn_p1']*S['pn_p2']*S['pn_p3']*r['pnon']
        OV.clear(); st.append(s)
    J['stay']=st; print('chance on sale',[[round(x,3) for x in s] for s in st])
    O={n:outcomes(n) for n in Cs}; al=sorted((P3[i]*x[0],ps(x[1]),n,x[3],x[4],x[5]) for i,n in enumerate(Cs) for x in O[n]); al.sort(key=lambda z:z[1]); q=lambda f:sum(x[0] for x in al if f(x)); a=0
    for x in al:
        a+=x[0]
        if a>=.5: med=x[1]; break
    J['dist']=dict(lt1=q(lambda x:x[1]<1),gtp=q(lambda x:x[1]>P),gt5=q(lambda x:x[1]>5*P),gt2=q(lambda x:x[1]>2*P),med=med,mean=sum(x[0]*x[1] for x in al),nwin=q(lambda x:x[4]==1),gtp_nwin=q(lambda x:x[4]==1 and x[1]>P)); print(J['dist'],'sum',round(q(lambda x:True),6))
    J['bycase']={n:[sum(x[0]*(ps(x[1])<1) for x in O[n]),sum(x[0]*(ps(x[1])>P) for x in O[n])] for n in Cs}
    m_=lambda f:sum(pp*sum(x[0]*f(n,x) for x in O[n]) for pp,n in zip(P3,Cs)); sl={'Bear':.10,'Base':.15,'Bull':0}; half=lambda x:ps(max(x[1],x[2]))
    def eqs(n):
        l=[]
        for q_,ix in COMB: OV.clear(); put(ix); l.append((q_,run(n)['eq']))
        OV.clear(); return l
    J['left']=dict(floor=m_(lambda n,x:ps(x[1])),raise_=sum(pp*sum(q_*ps(e,368.5) for q_,e in eqs(n)) for pp,n in zip(P3,Cs)),
        sale=sum(pp*((1-sl[n])*case(n)+sl[n]*max(case(n),sum(x[0]*half(x) for x in O[n]))) for pp,n in zip(P3,Cs)),all=m_(lambda n,x:(1-sl[n])*ps(x[1],368.5)+sl[n]*half(x)),half=m_(lambda n,x:half(x)))
    OV.clear(); print('left out: value with floor per outcome, raise, sale, all three; half-cost buyer',{k:round(v,2) for k,v in J['left'].items()})
    J['win']=[sum(x[0]*ps(x[1]) for x in O[n] if x[4]==1)/max(1e-9,sum(x[0] for x in O[n] if x[4]==1)) for n in Cs]; print('value if nex-z wins, by case',J['win'])
    wcm=sum(p*s[1] for p,s in zip(P3,st)); o=wcm*.10*.50*(pv-J['win'][2])/(pv-J['w']); J['odds']=o; print('big idea: worth today',round(pv,1),'chance nex-z on sale',round(wcm,3),'odds',o)
    ev=lambda j:{'lz_p':1,**(L3['px'][j] if j is not None else {})}
    sure=lambda x:top(extra={'lz_p':1,'lz_price':x,'lz_cog':.06}); J['need']=[solve(sure,1.5,4,P/1.25),solve(sure,1.5,4,P)]; print('net price that is needed once approved: watch, start buying',J['need']); J['event']=dict(ok=top(extra=ev(None)),hi=top(extra=ev(2)),mid=top(extra=ev(1)),lo=top(extra=ev(0)),top=top()); print('top of start range now, and after approval at any / high / middle / low price',J['event'])
    RR=[]
    for k,lab,mul,ex,sc in TESTS:
        setser(hem_mul() if mul is None else mul); v=[case(n,extra=ex) for n in Cs]; RR.append([k,lab,v]); print(f'{k:7s}',[round(x,2) for x in v],round(sum(a*b for a,b in zip(P3,v)),2))
    setser({}); (D/'reruns.json').write_text(json.dumps(RR,indent=1))
    F={'bull':(lambda x:top(p=(.35*(1-x)/.8,.45*(1-x)/.8,x)),.05,.95),'lzpx':(lambda x:top(sc={'lz_price':x}),.3,3.5),'lzup':(lambda x:(setser({k:up(x) for k in('lz_win','lz_od')}),top())[1],.2,4),'nxod':(lambda x:top(sc={'cm_p2':x}),.01,3.4),'link':(lambda x:top(lam=x),0,1)}
    J['flip']={}
    for k,(g,lo,hi) in F.items(): setser({}); J['flip'][k]=[solve(g,lo,hi,P/1.25),solve(g,lo,hi,P)]
    setser({}); print('watch at / start buying at',J['flip'])
    J['price']=[top(),1.25*top()]; J['fullzone']=[top(lam=1),top(lam=.5)]
    bad=0
    for n in Cs:
        i=Cs.index(n); S={x[0]:(x[4][i] if isinstance(x[4],list) else x[4]) for x in c['scalars']}
        for k,mx in(('lz_p',1),('lz_price',9),('cm_p1',1),('cm_p2',1),('cm_p3',1),('pn_p1',1),('pn_p2',1),('pn_p3',1),('nx_price',5000)):
            tr=[case(n,extra={k:S[k]*(.3+.1*s_)}) for s_ in range(21) if S[k]*(.3+.1*s_)<=mx]; bad+=min((b-a for a,b in zip(tr,tr[1:])),default=0)<-1e-6
    J['mono']=bad; print('better odds or price lowers value in',bad,'of 27 tests')
    (D/'flips.json').write_text(json.dumps(J,indent=1))
