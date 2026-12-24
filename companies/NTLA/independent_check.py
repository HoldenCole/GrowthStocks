"""Second calculation of the NTLA rNPV in plain Python. It reads the inputs from model.py and repeats none of the workbook formulas.
Working capital to FY36 is taken from the built workbook. Also tests that better odds or prices never lower value, and finds what flips the signal.
Usage: python3 companies/NTLA/independent_check.py, then rebuild NTLA. Writes data/processed/flips.json, which the rNPV tab shows."""
import sys, datetime as dt
sys.path.insert(0,'/home/user/GrowthStocks/companies/NTLA'); sys.path.insert(0,'/home/user/GrowthStocks/shared/scripts')
import model, json
FIX=1
c=model.config(); Cs=('Bear','Base','Bull'); D0=dt.date.fromisoformat(c['price_date'])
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
        lz[y]=dict(op=op,us=rev,rev=rev,pts=pts,cum=cum)
        if y>=2027:
            k=1 if FIX else P
            LO=LO-lt*k+new*lo; OO=OO-ot*k+new*oo
    if sum(f0(lz[y]['op'])*df[y] for y in Y if y>=2029)<=0:
        for y in Y:
            if y>=2029: lz[y]['op']=0; lz[y]['rev']=0
    for d in('cm','pn'):
        s=lambda x:S[f'{d}_{x}']; L=s('launch'); r={}
        for y in Y:
            er=(1-ero)**max(0,y-L-s('ex')+1); f=min(1,max(0,(y-L+.5)/s('ramp')))*er
            n_=1000*s('pop')*(1-S['nx_hla'])*s('pen')*f; full=s('p1')*s('p2')*s('p3')
            rev=n_*S['nx_price']/1000*px[y]*(1+S['nx_exus'])*(full if y>=L else 0)
            comm=S['sellv']*rev+s('fix')*px[y]*(full*er if y>=L else .5*s('p1')*s('p2') if y==L-1 else 0)
            pf=1 if y<=2027 else full if y>=L else s('p1')*s('p2') if y==L-1 else s('p1')
            dv=A[d+'_dev'][min(y,2036)-2026]*pf*(1 if y<=2036 else er)
            op=(1-S['nx_regn'])*(rev*(1-S['nx_cog']-S['roy1']-S['roy2'])-comm-dv); r[y]=dict(op=op,rev=rev,gross=op/(1-S['nx_regn']))
        if sum(f0(r[y]['op'])*df[y] for y in Y if y>=2028)<=0 and not(d=='cm' and S['cm_force']==1):
            for y in Y:
                if y>=2028: r[y]=dict(op=0,rev=0,gross=0)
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
    # working capital: receivables+inventory follow revenue, payables less other assets flat (workbook glide in 2026-28 is quarterly, so take those from the workbook)
    R_=json.load(open('/home/user/GrowthStocks/companies/NTLA/data/processed/results.json'))['rows'][n]; k=.20
    wc=[R_['dnwc'][f'FY{y-2000}'] if y<=2036 else k*(revs[y-2026]-revs[y-2027]) for y in Y]; wc[-1]+=-k*revs[-1]+59.3-24.7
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
    return dict(parts=parts,ops=ops_,eq=eq,v=max(.01,v),pts=lz,revs=revs)
fr=c['frontier']; pv=(fr['rev']*fr['margin']*fr['mult']+fr['net_cash'])/fr['shares']/1.11**fr['years']; o=fr['my_odds']; P=c['price']
def sc(k,n):
    x=[q for q in c['scalars'] if q[0]==k][0][4]; return x[Cs.index(n)] if isinstance(x,list) else x
def zone(mod=None,p=(.35,.45,.2),smod=None,dw=0):
    out=[]
    for w in(.13,.11,.09):
        t=0
        for q,n in zip(p,Cs):
            OV.clear(); OV.update(mod(n) if mod else {}); sv={}
            if smod:
                for x in c['series']:
                    if x[0] in smod: sv[x[0]]=x[4][n]; x[4][n]=[v if j<2 else v*smod[x[0]] for j,v in enumerate(x[4][n])]
            t+=q*run(n,w+dw)['v']
            for x in c['series']:
                if x[0] in sv: x[4][n]=sv[x[0]]
        out.append(t*(1-o)+o*pv)
    OV.clear(); return out
def solve(f,lo,hi,idx):
    g=lambda x:f(x)[idx]-P; a,b=g(lo),g(hi)
    if a*b>0: return None
    for _ in range(40):
        m=(lo+hi)/2; v=g(m)
        if v*a>0: lo=m
        else: hi=m
    return (lo+hi)/2
F={'bull odds':(lambda x:zone(p=(.35*(1-x)/.8,.45*(1-x)/.8,x)),.05,.5),
'lonvo price x':(lambda x:zone(lambda n:{'lz_price':sc('lz_price',n)*x}),.3,2.5),
'lonvo uptake x':(lambda x:zone(smod={'lz_win':x,'lz_od':x}),.2,3),
'nex heart trial odds x':(lambda x:zone(lambda n:{'cm_p2':sc('cm_p2',n)*x}),.01,2.5),
'nex price x':(lambda x:zone(lambda n:{'nx_price':sc('nx_price',n)*x}),.3,3),
'lonvo approval x':(lambda x:zone(lambda n:{'lz_p':sc('lz_p',n)*x}),.1,1.1)}
if __name__=='__main__':
    W={}
    for w in(.11,.09,.13):
        r=[run(n,w) for n in Cs]; W[w]=sum(p*x['v'] for p,x in zip((.35,.45,.2),r)); print(w,[round(x['v'],3) for x in r],round(W[w],3))
        if w==.11:
            for n,x in zip(Cs,r): print(n,{k:round(v,1) for k,v in x['parts'].items()},'ops',round(x['ops'],1),'eq',round(x['eq'],1),'peak pts',round(max(q['pts'] for q in x['pts'].values()),1),'cum30',round(x['pts'][2030]['cum'],1))
    fr=c['frontier']; pv=(fr['rev']*fr['margin']*fr['mult']+fr['net_cash'])/fr['shares']/1.11**fr['years']; o=fr['my_odds']; f=lambda x:x*(1-o)+o*pv
    print('frontier pv',round(pv,3),'fair',[round(f(W[w]),3) for w in(.13,.11,.09)],'more',[round(.75*f(W[w]),3) for w in(.13,.11,.09)])
    print('monotonic test: equity before the floor, value')
    import itertools
    bad=0
    for n in Cs:
        i=Cs.index(n); S={x[0]:(x[4][i] if isinstance(x[4],list) else x[4]) for x in c['scalars']}
        for k,mx in(('lz_p',1),('lz_price',9),('cm_p1',1),('cm_p2',1),('cm_p3',1),('pn_p1',1),('pn_p2',1),('pn_p3',1),('nx_price',5000)):
            prev=None; tr=[]
            for s_ in range(0,21):
                OV.clear(); v0=S[k]*(.3+.1*s_)
                if v0>mx: break
                OV[k]=v0; r=run(n); tr.append((r['eq'],r['v']))
            OV.clear(); de=min((b[0]-a[0] for a,b in zip(tr,tr[1:])),default=0); dv=min((b[1]-a[1] for a,b in zip(tr,tr[1:])),default=0); bad+=dv<-1e-6
            if de<-.01: print(' ',n,k,'worst step in equity',round(de,2),'in value per share',round(dv,4))
    print('value falls in',bad,'of 27 tests')
    F0=F
    out={'w':W[.11]}
    for (k,(f_,lo,hi)),key in zip(F0.items(),('bull','lzpx','lzup','nxod','nxpx','lzok')):
        out[key]=[solve(f_,lo,hi,2),solve(f_,lo,hi,0)]; print(k,'price leaves the range at',out[key][0],'| falls into buy more at',out[key][1])
    # a sale of the company in base: 15% odds, at the value with half of company-level cost removed
    def hv(w): r=run('Base',w); x=r['eq']-.5*sum(r['parts'][k] for k in('urd','gna','sbc')); return x/(140.358512+6.298156)
    print('range if a 15% chance of a sale in base is counted',[round(f(W[w]+.45*.15*(hv(w)-run('Base',w)['v'])),2) for w in(.13,.11,.09)])
    json.dump(out,open('/home/user/GrowthStocks/companies/NTLA/data/processed/flips.json','w'),indent=1)
