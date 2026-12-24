"""Second calculation of the NTLA rNPV in plain Python. It reads the inputs from model.py and repeats none of the workbook formulas.
Headline: three whole cases, as in every other company model. Strict test: the lonvo-z price, the heart-trial odds and the nex-z price are drawn apart inside each case
(27 combinations, each with a floor at zero). It also works out the year-5 share price, the spread of real outcomes, the reruns, the items left out, and what flips the signal.
Usage: build NTLA, run python3 companies/NTLA/independent_check.py, then build again. Writes strict.json, and data/processed/flips.json and reruns.json, which the rNPV tab shows."""
import pathlib, sys, datetime as dt
sys.path.insert(0,'/home/user/GrowthStocks/companies/NTLA'); sys.path.insert(0,'/home/user/GrowthStocks/shared/scripts')
import model, json
FIX=1
c=model.config(); Q9=[c['hist']['Q'][e] for e in ('2026-03-31','2026-06-30','2026-09-30')]; REV9=sum(x['rev'] for x in Q9); NWC0=Q9[2]['ar']+Q9[2]['inv']+Q9[2]['oca']-Q9[2]['ap']; Cs=('Bear','Base','Bull'); D0=dt.date.fromisoformat(c['price_date'])
OV={}
P5=False; PATH=None      # work out the year-5 price; use another share price path
def year5(S,A,lz,EB,revs,cost,ev):
    """share price at the end of 2031: cash, loan and share count built quarter by quarter to 2028, then by year"""
    h=lambda k:[x[k] for x in Q9]; r4=c['hist']['Q']['2025-12-31']['rev']; ttm=[r4]+h('rev'); z=Q9[2]; cash=z['cash']; debt=z['debt']; ppe=z['ppe']; sh=140.358512+6.298156; nol=S['nol0']
    b=dict(ar=z['ar']/sum(ttm),inv=z['inv']/sum(ttm),oca=z['oca'],ap=z['ap'],ocl=z['ocl'],cl=z['cl']); last=(z['ar']+z['inv']+z['oca']-z['ap']-z['ocl']-z['cl']); ph=[1]+[x for x in c['qinputs'] if x[0]=='ph_lz'][0][4][1:]
    pxi=PATH or A['px_index']
    per=[(2026,1,0)]+[(y,4,q) for y in(2027,2028) for q in range(4)]+[(y,1,0) for y in(2029,2030,2031)]
    for i,(y,n,q) in enumerate(per):
        j=y-2026; an=y>=2029; fr=1 if an else .25; lr=lz[y]['rev']; f=1/n; s_=ph[i] if not an else 1
        rq=(revs[j]-lr)*f+lr*s_; eb=EB[y]*f+lr*(s_-f)
        if an: base=rq; b['ar'],b['inv']=A['ar_pct'][j],A['inv_pct'][j]
        else: ttm=ttm[1:]+[rq]; base=sum(ttm); nr=n-q; b['ar']+=(A['ar_pct'][j]-b['ar'])/nr; b['inv']+=(A['inv_pct'][j]-b['inv'])/nr
        nr=1 if an else n-q; ap=A['ap_pct'][0]*(1 if j==0 else cost[j]/(cost[0]*4))
        b['ap']+=(ap-b['ap'])/nr; b['oca']+=(A['oca_pct'][j]-b['oca'])/nr; b['ocl']+=(A['ocl_pct'][j]-b['ocl'])/nr; b['cl']+=(0-b['cl'])/nr
        wc=(b['ar']+b['inv'])*base+b['oca']-b['ap']-b['ocl']-b['cl']; d=wc-last; last=wc
        cx=A['capex_core_d'][j]*f; dep=(ppe+cx/2)*A['dep_core_r'][j]*fr; ppe+=cx-dep
        pbt=eb-dep-debt*A['rate_tl'][j]*fr+cash*A['cash_yield'][j]*fr; use=min(nol,S['nol_lim']*max(0,pbt)); nol+=max(0,-pbt)-use; tax=S['tax_rate']*(max(0,pbt)-use)+S['min_tax']*fr
        sb=A['sbc_pct'][j]*f; db=(A['draw_tl'][j]-A['repay_tl'][j])*f; rs_=A['eq_raise'][j]*f; k=cash+pbt-tax+dep+sb-d-cx+db+rs_; rx=max(0,S['min_cash']-k); cash=k+rx; debt+=db
        sh+=(sb-A['sbc_rsu'][j]*f+rs_+rx)/(P*pxi[j])
    return max(.01,(ev+cash-debt+S['other_claims'])/sh)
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
    revs=[]; flow={}; EB={}
    for j,y in enumerate(Y):
        o={'lz':lz[y]['op'],'cm':pr['cm'][y]['op'],'pn':pr['pn'][y]['op']}; t={k:tx*max(0,v) for k,v in o.items()}
        ebt=sum(o.values())+lic[j]-urd[j]-gna[j]-sbc[j]
        used=0 if j==0 else min(pool,S['nol_lim']*sum(max(0,v) for v in o.values())); pool=pool-used+max(0,-ebt)
        cred=tx*used; capd=max(0,sum(t.values())-cred-tx*max(0,ebt))
        tr=lz[y]['rev']+pr['cm'][y]['rev']+pr['pn'][y]['rev']+lic[j]+sum(max(0,-S['nx_regn']*pr[d][y]['gross']) for d in pr); revs.append(tr)
        mt=S['min_tax']/(4 if j==0 else 1)
        cap=A['capex_core_d'][min(j,10)]
        EB[y]=ebt; flow[y]=sum(o.values())-sum(t.values())+cred+capd-mt-cap+lic[j]-urd[j]-gna[j]-sbc[j]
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
    c_=False; shutf={}
    for y in range(2037,2051):
        c_=c_ or shut[y]; shutf[y]=c_
        if c_: parts['stop']-=flow[y]*df[y]
    tot_={y:flow[y]*(0 if y>=2037 and shutf[y] else 1)+(rs[y-2026] if y<2030 else 0)-wc[y-2026] for y in Y}; nv={2050:S['plat']*(1+w)**24}
    for y in range(2049,2030,-1): nv[y]=(nv[y+1]-S['plat']*(1+w)**(y+1-2026)+tot_[y+1]*(1+w)**.5)/(1+w)+S['plat']*(1+w)**(y-2026)
    p5=year5(S,A,lz,EB,revs,cost,nv[2031]) if P5 else None
    parts['plat']=S['plat']; ops_=sum(parts.values()); eq=ops_+614.807-73.731+S['other_claims']; N=140.358512+6.298156
    v=eq/N
    if v>36.57: v=(eq+5.70049*36.57)/(N+5.70049)
    return dict(lzon=any(lz[y]['rev'] for y in Y if y>=2029),cmon=any(pr['cm'][y]['gross'] for y in Y if y>=2028),pnon=any(pr['pn'][y]['gross'] for y in Y if y>=2028),parts=parts,ops=ops_,eq=eq,v=max(.01,v),pts=lz,revs=revs,flow=flow,p5=p5)

P=c['price']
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
STRICT_PATH=dict(zip(Cs,model.STRICT_PXI)); Y5=((dt.date(2031,12,31)-D0).days)/365.25
def case(n,w=.11,extra={},sc={},strict=False,key='v'):
    """one case: value per share, or the year-5 price (key 'p5'). Headline: everything moves with the case. Strict: 27 combinations"""
    global P5,PATH
    i=Cs.index(n); v=0; P5=key=='p5'; PATH=STRICT_PATH[n] if strict else None
    for q,ix in (COMB if strict else [(1,(i,i,i))]):
        OV.clear(); put(ix,sc); OV.update(extra(i) if callable(extra) else extra); v+=q*run(n,w)[key]
    OV.clear(); P5=False; PATH=None; return v
def wtd(p=P3,w=.11,**k): return sum(q*case(n,w,**k) for q,n in zip(p,Cs))
fr=c['frontier']; pv=(fr['rev']*fr['margin']*fr['mult']+fr['net_cash'])/fr['shares']/1.11**fr['years']; ODDS=[0,0]      # odds of the big idea: headline, strict
def zone(p=P3,lam=0,**k):
    """value with the big idea at 13%, 11%, 9%, and the price that still earns 7% a year on the year-5 forecast. lam = 1 is the strict test"""
    def mix(w,key='v',up5=1):
        a=0
        for s,x in((False,1-lam),(True,lam)):
            if x: o=ODDS[s]; a+=x*(o*pv*up5+(1-o)*wtd(p,w,strict=s,key=key,**k))
        return a
    return [mix(.13),mix(.11),mix(.09),mix(.11,'p5',1.11**Y5)/1.07**Y5]
def top(p=P3,lam=0,**k): z=zone(p,lam,**k); return min(z[2],z[3])
def ranges(lam=0):
    a,b,h,s=zone(lam=lam); T=min(h,s); return dict(start=[min(a,T*.75),min(b,T),T],more=[a*.75,b*.75,min(a,T*.75)],seven=s)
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
def outcomes(n,w=.11,strict=False):
    """every real outcome of a case after approval and both trials: (chance, equity, equity if a buyer halves company costs, lonvo-z approved, heart trial won, price index)"""
    i=Cs.index(n); S={x[0]:(x[4][i] if isinstance(x[4],list) else x[4]) for x in c['scalars']}; out=[]
    for q,ix in (COMB if strict else [(1,(i,i,i))]):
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
def spread(strict):
    O={n:outcomes(n,strict=strict) for n in Cs}; al=[(P3[i]*x[0],ps(x[1]),x[4]) for i,n in enumerate(Cs) for x in O[n]]; al.sort(key=lambda z:z[1]); q=lambda f:sum(x[0] for x in al if f(x)); a=0
    for x in al:
        a+=x[0]
        if a>=.5: med=x[1]; break
    assert abs(q(lambda x:True)-1)<1e-9
    return O,dict(lt1=q(lambda x:x[1]<1),gtp=q(lambda x:x[1]>P),gt2=q(lambda x:x[1]>2*P),gt5=q(lambda x:x[1]>5*P),med=med,mean=sum(x[0]*x[1] for x in al),nwin=q(lambda x:x[2]==1),gtp_nwin=q(lambda x:x[2]==1 and x[1]>P),
        case_lt1=[sum(x[0]*(ps(x[1])<1) for x in O[n]) for n in Cs],case_gtp=[sum(x[0]*(ps(x[1])>P) for x in O[n]) for n in Cs],win=[sum(x[0]*ps(x[1]) for x in O[n] if x[4]==1)/max(1e-9,sum(x[0] for x in O[n] if x[4]==1)) for n in Cs])
def staying(strict):
    st=[]
    for i,n in enumerate(Cs):
        s=[0,0,0]; S={x[0]:(x[4][i] if isinstance(x[4],list) else x[4]) for x in c['scalars']}
        for q,ix in (COMB if strict else [(1,(i,i,i))]):
            OV.clear(); put(ix); p2=OV['cm_p2']; r=run(n); s[0]+=q*S['lz_p']*r['lzon']; s[1]+=q*S['cm_p1']*p2*S['cm_p3']*r['cmon']; s[2]+=q*S['pn_p1']*S['pn_p2']*S['pn_p3']*r['pnon']
        OV.clear(); st.append(s)
    return st
if __name__=='__main__':
    D=pathlib.Path(__file__).parent/'data/processed'; J={'val':{str(w):[case(n,w) for n in Cs] for w in RATES},'sval':{str(w):[case(n,w,strict=True) for n in Cs] for w in RATES}}
    dot=lambda v:sum(a*b for a,b in zip(P3,v)); J['w']=dot(J['val']['0.11']); J['sw']=dot(J['sval']['0.11'])
    J['p5']=[case(n,key='p5') for n in Cs]; J['sp5']=[case(n,key='p5',strict=True) for n in Cs]
    J['stay']=staying(False); J['sstay']=staying(True); O,J['dist']=spread(False); _,J['sdist']=spread(True)
    for s,st,d,w_ in((0,J['stay'],J['dist'],J['w']),(1,J['sstay'],J['sdist'],J['sw'])): ODDS[s]=dot([x[1] for x in st])*.10*.50*(pv-d['win'][2])/(pv-w_)
    J['odds']=ODDS[:]; J['cut']=1-(pv-J['dist']['win'][2])/(pv-J['w']); J['rng']=ranges(); J['srng']=ranges(1); J['hrng']=ranges(.5)
    for k in J:
        if k not in('val','sval'): print(k,J[k])
    print('value',J['val']['0.11'],J['w'],'strict',J['sval']['0.11'],J['sw'],'big idea worth today',pv)
    m_=lambda f:sum(pp*sum(x[0]*f(n,x) for x in O[n]) for pp,n in zip(P3,Cs)); sl={'Bear':.10,'Base':.15,'Bull':0}; half=lambda x:ps(max(x[1],x[2]))
    J['left']=dict(floor=m_(lambda n,x:ps(x[1])),raise_=dot([ps(run(n)['eq'],368.5) for n in Cs]),sale=sum(pp*((1-sl[n])*case(n)+sl[n]*max(case(n),sum(x[0]*half(x) for x in O[n]))) for pp,n in zip(P3,Cs)),all=m_(lambda n,x:(1-sl[n])*ps(x[1],368.5)+sl[n]*half(x)),half=m_(lambda n,x:half(x)))
    print('left out',J['left'])
    sure=lambda x,lam=0:top(lam=lam,extra={'lz_p':1,'lz_price':x,'lz_cog':.06}); px=lambda j:{'lz_p':1,**L3['px'][j]}
    J['event']=dict(ok=top(extra={'lz_p':1}),lo=top(extra=px(0)),mid=top(extra=px(1)),hi=top(extra=px(2)),sok=top(lam=1,extra={'lz_p':1}),slo=top(lam=1,extra=px(0)),smid=top(lam=1,extra=px(1)),shi=top(lam=1,extra=px(2))); print('top after approval',J['event'])
    J['need']=[solve(sure,.8,4,P/1.25),solve(sure,.8,4,P)]; J['sneed']=[solve(lambda x:sure(x,1),.8,4,P/1.25),solve(lambda x:sure(x,1),.8,4,P)]; print('net price once approved: Watch, Start buying',J['need'],'strict',J['sneed'])
    RR=[]
    for k,lab,mul,ex,sc in TESTS:
        setser(hem_mul() if mul is None else mul); v=[case(n,extra=ex) for n in Cs]; RR.append([k,lab,v,dot([case(n,extra=ex,strict=True) for n in Cs])]); print(f'{k:7s}',[round(x,2) for x in v],round(dot(v),2),'strict',round(RR[-1][3],2))
    setser({}); (D/'reruns.json').write_text(json.dumps(RR,indent=1))
    F={'bull':(lambda x:top(p=(.35*(1-x)/.8,.45*(1-x)/.8,x)),.02,.95),'lzpx':(lambda x:top(sc={'lz_price':x}),.2,3.5),'lzup':(lambda x:(setser({k:up(x) for k in('lz_win','lz_od')}),top())[1],.2,4),'nxod':(lambda x:top(sc={'cm_p2':x}),.01,3.4),'nxpx':(lambda x:top(sc={'nx_price':x}),.1,4),'link':(lambda x:top(lam=1-x),0,1)}
    J['flip']={}
    for k,(g,lo,hi) in F.items(): setser({}); J['flip'][k]=[solve(g,lo,hi,P/1.25),solve(g,lo,hi,P)]
    setser({}); print('Watch from / Start buying from',J['flip'])
    bad=0
    for n in Cs:
        i=Cs.index(n); S={x[0]:(x[4][i] if isinstance(x[4],list) else x[4]) for x in c['scalars']}
        for k,mx in(('lz_p',1),('lz_price',9),('cm_p1',1),('cm_p2',1),('cm_p3',1),('pn_p1',1),('pn_p2',1),('pn_p3',1),('nx_price',5000)):
            for s in(False,True):
                tr=[case(n,extra={k:S[k]*(.3+.1*s_)},strict=s) for s_ in range(21) if S[k]*(.3+.1*s_)<=mx]; bad+=min((b-a for a,b in zip(tr,tr[1:])),default=0)<-1e-6
    J['mono']=bad; print('better odds or price lowers value in',bad,'of 54 tests')
    (D/'flips.json').write_text(json.dumps(J,indent=1)); r2=lambda v:round(v,2)
    (pathlib.Path(__file__).parent/'strict.json').write_text(json.dumps({'weighted':r2(J['sw']),'start':[r2(J['srng']['start'][0]),r2(J['srng']['start'][2])],'more':[r2(J['srng']['more'][0]),r2(J['srng']['more'][2])],
        'why':'The price of lonvo-z, the odds of the nex-z heart trial and the price of nex-z were drawn apart from lonvo-z uptake inside each case, because nothing I found says they move together.'},indent=1)+'\n')
