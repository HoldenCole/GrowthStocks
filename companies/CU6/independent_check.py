"""Second calculation of the CU6 values in plain Python, without the workbook. Also makes the what-if table (data/processed/reruns.json).
Run: python3 companies/CU6/independent_check.py      then build.py CU6."""
import datetime as dt, importlib.util, json, sys
from pathlib import Path
sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location('cu6_inputs', HERE/'inputs.py'); I = importlib.util.module_from_spec(_s); _s.loader.exec_module(I)
YR = range(I.Y0, I.YN+1); T0 = I.T0; days = lambda d: (d-T0).days/365; t1 = days(I.T1); OUT = ('bo', 'am', 'cl', 'ne')
def tau(y): return days(dt.date(y-1, 12, 31)) if y > 2027 else days(dt.date(2027, 2, 14))
def U(x, r): return 0 if x <= 0 else x*x/(2*r) if x <= r else x-r/2          # patients won so far, in peak-years, x years after launch
def odds4(g): a, c = g['p_amp'], g['p_cla']; return dict(bo=a*c, am=a*(1-c), cl=(1-a)*c, ne=(1-a)*(1-c))
WIN = {'bo': ('bo',), 'am': ('am',), 'cl': ('cl',), 'ne': ('ne',), 'win': ('bo', 'am', 'cl'), 'nb': ('am', 'cl', 'ne'), 'sure': ('bo',), None: OUT}

def run(case, sc=None, se=None, z=(1, 0), force=None):
    """Value of one case. sc, se: changed scalars and series. force: 'bo' both trials pass, 'am' only AMPLIFY, 'cl' only CLARIFY, 'ne' neither, 'win' at least one, 'sure' both pass and approval certain."""
    j = I.CASES.index(case); g = {k: v[j] for k, v in I.SCAL.items()}; g.update(sc or {}); X = {k: list(v[case] if isinstance(v, dict) else v) for k, v in I.SERIES.items()}; X.update(se or {})
    w = g['wacc']+z[1]; mu = z[0]; df = {y: (1+w)**-tau(y) for y in YR}; idx = lambda y: (1+g['infl'])**(y-2026); tx = g['tax']; L, YA = g['L'], g['YA']; fx = g.get('fx', I.FX)
    prot = lambda y: (1-g['ero'])**max(0, y-g['ex']); s = lambda k, y: X[k][y-2027] if y <= 2036 else 0; ext = lambda k, y: X[k][y-2027] if y <= 2036 else X[k][9]*idx(y)/idx(2036)*prot(y)/prot(2036)
    pv = lambda f, a=2027, b=I.YN: sum(f(y)*df[y] for y in YR if a <= y <= b); ov = lambda y, a, b: max(0, min(y+.5, b)-max(y-.5, a))
    P = odds4(g); P = {o: (P[o] if o in WIN[force] else 0) for o in OUT}; tp = sum(P.values()); P = {o: v/tp for o, v in P.items()}
    a = dict(bo=1 if force == 'sure' else g['a_bo'], am=g['a_am'], cl=g['a_cl'], ne=g['a_ne']); u = dict(bo=1, am=g['u_am'], cl=g['u_cl'], ne=g['u_ne']); sf = {o: .5+.5*u[o] for o in OUT}
    # ---- the scan at full sales (both uses)
    scan = lambda y: X['scan'][y-2027] if y <= 2036 else X['scan'][9]*1.01**(y-2036)
    dose = {y: scan(y)*g['shr']*(U(y+.5-L, g['ramp'])-U(y-.5-L, g['ramp']))*prot(y) for y in YR}
    ex3 = lambda y: ov(y, L, L+3)/(ov(y, L, 9999)) if y+.5 > L else 0
    px = {y: ex3(y)*g['px1']+(1-ex3(y))*g['px2']*(1+g['pxd'])**max(0, y-L-3) for y in YR}; usd = {y: dose[y]*px[y]/1000 for y in YR}; rev = {y: usd[y]/fx*(1+g['xus']) for y in YR}
    con = {y: (usd[y]*(1-g['roy']-g['selv']+g['xus'])-dose[y]*g['cog']/1000)/fx for y in YR}
    pre = {y: g['fix']/fx*idx(y)*.5*ov(y, L-1, L) for y in YR}; post = {y: g['fix']/fx*idx(y)*prot(y)*ov(y, L, 9999) for y in YR}
    # ---- treatment, after its odds; the board stops it on the day of the results if it is worth less than it costs
    rl = lambda y: g['rr']*X['elig'][min(y, 2036)-2027]
    trs = {y: (g['tr_q']*g['tr_a']*g['tr_s']*idx(y)*min(1, max(0, (y-g['tr_L']+.5)/5))*.6**max(0, y-g['tr_x']) if y >= g['tr_L'] else 0) for y in YR}     # partner's sales, US$ m, after odds
    kp = (1-g['leak'])/fx; tri = {y: kp*g['tr_r']*trs[y]*(1-tx) for y in YR}; trf_ = {y: kp*g['tr_q']*g['tr_u'] if y == 2029 else 0 for y in YR}; trc = {y: s('pl', y)*(1-g['rr']*X['elig'][min(y, 2036)-2027]*g['q_ref']) if y >= 2029 else 0 for y in YR}
    d0 = {y: (1+g['wacc'])**-tau(y) for y in YR}; go = 1 if sum((tri[y]+trf_[y]-trc[y])*d0[y] for y in YR)-(1-g['plc'])*s('pl', 2028)*(d0[2028]-rl(2028)*d0[2029]) > 0 else 0          # decided once, on the day of the results, at my own view
    pls = lambda y: s('pl', y)*(1 if y == 2027 else (1 if go else g['plc']) if y == 2028 else go)          # what is spent: a drug that does not pay its way is stopped
    trv = {y: go*(tri[y]+mu*trf_[y]-trc[y]) for y in YR}; trm = {y: go*(tri[y]+trf_[y]-trc[y]) for y in YR}; TRV = pv(lambda y: trv[y], 2029)     # trv for value, trm for the cash path
    trb = max(0, pv(lambda y: g['tr_m']*(1-tx)*trs[y]/fx)-g['tr_q']*g['tr_c']/3/fx*sum(df[y] for y in (2029, 2030, 2031))-(s('pl', 2029)*df[2029]+(s('pl', 2028)-pls(2028))*df[2028]))     # worth to a buyer of the whole company: all the profit, no licence share to pass on, but the buyer pays for Phase 3
    # ---- money common to all futures
    ref = {y: 0 for y in YR}; ref[2027] = I.REF26
    for y in range(2028, YA+2): ref[y] = rl(y-1)*(s('tr', y-1)+(pls(y-1) if y <= 2029 else 0))*(1 if y <= 2029 else g['q_ref'])*(rev[y-1] < g['cap'])
    A27 = I.C0+(I.Q1SP+ref[2027]-s('tr', 2027)-s('pl', 2027)-s('ga', 2027))*df[2027]
    keep = lambda y, k=.4: s('od', y)+(k*s('sbc', y) if y <= 2036 else 0)
    def dead(Y):
        """From year Y on, after the scan has failed: hand the cash back, or live on with the treatment."""
        c = -g['cl']*df[Y]; l = max(-g['minc']*df[Y], pv(lambda y: trv[y], Y)-pv(keep, Y)); return l if l >= c else g['q_ret']*c+(1-g['q_ret'])*l     # holders cannot lose more than the cash that is left
    # ---- a. stop
    live = -(pls(2028)+keep(2028))*df[2028]+rl(2028)*pls(2028)*df[2029]+dead(2029); cc = -g['cl']*df[2028]
    hd = A27+(ref[2028]-g['wd'])*df[2028]; live = max(-hd, live); st = hd+(live if live >= cc else g['q_ret']*cc+(1-g['q_ret'])*live)
    E, own, buy, V, route, D, fee, BWo = {}, {}, {}, {}, {}, {}, {}, {}; N1 = I.N0*(1+g['staff'])**t1; gr = (1+w)**t1
    def ps(e): v = max(0, e)/N1*gr; return v*N1/(N1+sum(n*(1-k/v) for n, k in I.OPTS if v > k))/gr if v > 0 else 0
    run_ = {y: s('tr', y)+s('ga', y) for y in YR if y <= 2036}; NL = g['nol0']+sum(s('tr', y)+s('ga', y)+pls(y)+pre[y] for y in range(2027, YA+1)); com = A27-pls(2028)*df[2028]
    path = {}
    for o in OUT:
        # ---- b. alone
        eb, tax, kf, cum = {}, {}, {}, 0
        for y in YR:
            if y < YA: continue
            e = u[o]*con[y]-post[y]*sf[o]-((ext('tr', y)+ext('ga', y)+ext('sbc', y)) if y > YA else 0); e = max(0, e) if y > g['ex'] else e
            cum += e; eb[y] = e; tax[y] = tx*max(0, min(e, cum-NL)); kf[y] = e-tax[y]-g['kwc']*u[o]*(rev[y]-rev[y-1])
        cash, r = {}, {}; pc = I.C0
        for y in YR:
            if y == 2027: fl = I.Q1SP+ref[y]-s('tr', y)-s('pl', y)-s('ga', y)+.75*X['yld'][0]*I.C0
            else:
                fl = X['yld'][min(y, 2036)-2027]*pc+ref[y]+trm[y]
                if y <= YA: fl -= s('tr', y)+s('ga', y)+pre[y]*sf[o]+(pls(y) if y == 2028 else 0)
                if y >= YA: fl += kf[y]+(ext('sbc', y) if y > YA and eb[y] != 0 else 0)
            r[y] = max(0, g['minc']-pc-fl) if y > 2027 else 0; pc = cash[y] = pc+fl+r[y]
        k_ = g['disc']/(1-g['disc']); fee[o] = k_*(pv(lambda y: r[y], 2028, YA)+a[o]*pv(lambda y: r[y], YA+1)); S = pv(lambda y: kf[y], YA)
        al = com+pv(lambda y: ref[y], 2028)-pv(lambda y: s('tr', y)+s('ga', y)+s('sbc', y)+pre[y]*sf[o], 2028, YA)+pv(lambda y: trv[y], 2029, YA)+a[o]*(S+pv(lambda y: trv[y], YA+1))+(1-a[o])*(-g['wd']*df[YA+1]+dead(YA+1))-fee[o]
        # ---- c. licence
        cum = 0; PR = 0
        for y in YR:
            i_ = (1-g['leak'])*g['lic']*u[o]*usd[y]/fx; cum += i_; PR += (i_-tx*max(0, min(i_, cum-NL)))*df[y]
        PS = pv(lambda y: usd[y]/fx)*u[o]; li = com+pv(lambda y: ref[y], 2028)-pv(lambda y: s('tr', y), 2028, YA)-pv(lambda y: keep(y, .6), 2028)+TRV+a[o]*PR+(1-g['leak'])*g['upf']*mu*a[o]*PS
        # ---- d. buyer
        bf = lambda y: (lambda e: (max(0, e) if y > g['ex'] else e)*(1-tx))(u[o]*con[y]-(1-g['syn'])*post[y]*sf[o]-(ext('tr', y) if y > YA else 0)) if y >= YA else 0
        BW = com+pv(lambda y: ref[y], 2028)-pv(lambda y: s('tr', y)+(1-g['syn'])*pre[y]*sf[o], 2028, YA)+max(0, TRV, trb)+a[o]*pv(bf)
        E[o] = (al, li, st); own[o] = max(E[o]); route[o] = 1 if al == own[o] else 2 if li == own[o] else 3; BWo[o] = BW; buy[o] = own[o]+min(1, g['b_sh']*mu)*max(0, BW-own[o]); q = 0 if o == 'ne' else g['q']; D[o] = (ps(own[o]), ps(buy[o])); V[o] = q*D[o][1]+(1-q)*D[o][0]
        if o == 'bo':     # cash along the route the case takes: both pass, FDA approves, no buyer
            pc = I.C0; cum_ = 0; pth, sh_ = {}, {}; rt = route[o]; N = I.N0
            for y in range(2027, 2037):
                op = pc; in_ = X['yld'][y-2027]*pc*(.75 if y == 2027 else 1)
                if y == 2027 or rt == 1: pc = cash[y]; rr_ = r[y]
                else:
                    i_ = (1-g['leak'])*g['lic']*usd[y]/fx; t_ = max(0, cum_+i_-NL)-max(0, cum_-NL); cum_ += i_
                    fl = op+in_+trm[y]-(pls(y) if y == 2028 else 0)
                    fl += (i_-t_+((1-g['leak'])*g['upf']*a[o]*PS/df[2028] if y == 2028 else 0)-(s('tr', y) if y <= YA else 0)+ref[y]) if rt == 2 else (ref[y] if y == 2028 else rl(2028)*pls(2028) if y == 2029 else 0)-(g['wd'] if y == 2028 else 0)
                    ga_ = s('od', y) if rt == 2 else min(s('od', y), max(0, fl)); fl -= ga_; rr_ = max(0, -fl) if rt == 2 else 0; pc = fl+rr_
                pth[y] = pc; sh_[y] = rr_
            stm = dict(cash=pth, r=sh_)
        path[o] = dict(cash=cash, r=r, eb=eb, S=S, PS=PS, PR=PR)
    val = sum(P[o]*V[o] for o in OUT); raw = sum(P[o]*a[o] for o in OUT); reach = sum(P[o]*a[o]*(route[o] < 3) for o in OUT)
    y4 = lambda Y: days(dt.date(Y, 6, 30)); yc = X['yld'][4]
    def later(Y): return sum(P[o]*((0 if o == 'ne' else g['q'])*D[o][1]*gr*1.07**(y4(Y)-t1)+(1-(0 if o == 'ne' else g['q']))*D[o][0]*((1+w) if route[o] < 3 else (1+yc))**y4(Y)) for o in OUT)
    return dict(val=val, V=V, P=P, D=D, E=E, own=own, buy=buy, BW=BWo, route=route, reach=reach, raw=raw, p5=later(2031), p10=later(2036), fee=fee, go=go, TRV=TRV, A27=A27, st=st, dose=dose, usd=usd, rev=rev, con=con, pre=pre, post=post, path=path, px=px, trs=trs, ref=ref, N1=N1, bo=V['bo'], am=V['am'], cl=V['cl'], ne=V['ne'], NL=NL, trb=trb, stm=stm)
S0, X0, PR0 = I.SCAL, I.SERIES, I.SCAL['prob']
def like(j, force, chg=None):
    g = {k: v[j] for k, v in S0.items()}; g.update(chg or {}); return sum(odds4(g)[o] for o in WIN[force])
def post(force=None, chg=None): q = [PR0[j]*like(j, force, chg(j)[0] if chg else None) for j in range(3)]; return [x/sum(q) for x in q]
def allc(chg=None, **a):
    """Bear, base, bull and weighted. With a forced result each case counts by its own odds of that result."""
    v = [run(c, *(chg(j) if chg else (None, None)), **a)['val'] for j, c in enumerate(I.CASES)]; return v+[sum(p*x for p, x in zip(post(a.get('force'), chg), v))]
def sset(**k): return lambda j: ({a: (b[j] if isinstance(b, (list, tuple)) else b) for a, b in k.items()}, None)
def mul(f, *ks): return lambda j: ({k: S0[k][j]*f for k in ks}, None)
def smul(f, ks, y0=0): return lambda j: (None, {k: [x*(f if i >= y0 else 1) for i, x in enumerate(X0[k][I.CASES[j]] if isinstance(X0[k], dict) else X0[k])] for k in ks})
def both(*fs):
    def h(j):
        a, b = {}, {}
        for f in fs: x, y = f(j); a.update(x or {}); b.update(y or {})
        return a, b
    return h
def cap1(f, *ks): return lambda j: ({k: min(.98, S0[k][j]*f) for k in ks}, None)
def late(j):
    c = I.CASES[j]; t = X0['tr'][c]; return {'L': S0['L'][j]+1, 'YA': S0['YA'][j]+1}, {'tr': t[:2]+[t[2]]+t[2:9]}
F = I.FRONT; PRICE = 2.10
_b = run('Bull', force='sure'); SCAN38 = (_b['E']['bo'][0]-(_b['TRV'] if _b['go'] else 0))*1.11**F['years']      # the approved scan as in the bull, carried to December 2038
PX10 = (F['rev']*F['margin']*F['mult']+SCAN38)/F['shares']; IDEA_PV = PX10/1.11**F['years']
def od(force=None):
    """Odds of the big idea after a result: the drug's own odds times the chance that the scan is approved."""
    if force == 'sure': return I.DRUG
    P = odds4(I.AP); ks = WIN[force]; return I.DRUG*sum(P[o]*I.AP['a_'+o] for o in ks)/sum(P[o] for o in ks)
def weighted(k): return sum(p*run(c)[k] for p, c in zip(PR0, I.CASES))
FULL = dict(p_amp=[.40, .55, .70], p_cla=[.30, .45, .60], a_bo=[.82, .90, .94], a_am=[.72, .82, .90], a_cl=[.62, .74, .85], a_ne=[.15, .28, .40]); HALF = {k: [(x+I.AP[k])/2 for x in v] for k, v in FULL.items()}      # the first version's link between results and share
OLDGA = [30, 36, 42, 46, 48, 50, 52, 54, 56, 58]; oldcost = lambda j: ({'fix': [28, 35, 70][j]}, {'ga': OLDGA} if j == 2 else {})
CNT = (11/19+11/18)/2
RUNS = [('base', 'As modelled', None, {}), ('win', 'At least one trial passes', None, dict(force='win')), ('bo', 'Both trials pass', None, dict(force='bo')), ('am', 'Only AMPLIFY (returned cancer) passes', None, dict(force='am')), ('cl', 'Only CLARIFY (before surgery) passes', None, dict(force='cl')), ('ne', 'Neither passes', None, dict(force='ne')), ('nb', 'Not both (at most one passes)', None, dict(force='nb')), ('sure', 'Both pass, and approval is certain', None, dict(force='sure')),
 ('link5', 'Good trial results also raise the odds of high sales: half the link of my first version', sset(**HALF), {}), ('link1', 'The same: the full link of my first version', sset(**FULL), {}),
 ('shr2', "Clarity's peak share twice mine", mul(2, 'shr'), {}), ('shr5', 'Peak share half of mine', mul(.5, 'shr'), {}), ('shr26', "The reviewer's bull share, 26%", sset(shr=[.05, .14, .26]), {}), ('shr40', "Every case wins 40% of scans, Telix's share today", sset(shr=.40), {}), ('next', 'A tenth of share lost because the scan needs a second visit', mul(.9, 'shr'), {}), ('px1', 'Net prices 25% higher', mul(1.25, 'px1', 'px2'), {}), ('px0', 'Net prices 25% lower', mul(.75, 'px1', 'px2'), {}), ('flat', 'The bull price stays flat at US$3,300, as in my first version', sset(pxd=[-.04, -.02, 0]), {}), ('pxf', 'Prices fall two points a year faster in every case', lambda j: ({'pxd': S0['pxd'][j]-.02}, None), {}), ('fx1', 'Australian dollar 10% higher (US$0.717)', sset(fx=I.FX*1.1), {}), ('fx0', 'Australian dollar 10% lower (US$0.587)', sset(fx=I.FX*.9), {}), ('scan', "Every case has the bull's count of scans (Clarity's US$3B market)", lambda j: (None, {'scan': X0['scan']['Bull']}), {}),
 ('cog0', 'A dose costs US$500 less', lambda j: ({'cog': S0['cog'][j]-500}, None), {}), ('cog1', 'A dose costs US$500 more', lambda j: ({'cog': S0['cog'][j]+500}, None), {}), ('roy0', 'Royalties owed 4.5% of sales', sset(roy=.045), {}), ('roy1', 'Royalties owed 10% of sales', sset(roy=.10), {}), ('fix1', 'US sales force costs twice as much', mul(2, 'fix'), {}), ('oldc', "The bull's sales force and head office as in my first version", oldcost, {}), ('late', 'Launch one year later', late, {}), ('pte', 'No patent extension: copies from mid-2038', sset(ex=2038.4), {}),
 ('cur', 'Curium launches first with the same isotope: share 30% lower, prices 10% lower', both(mul(.7, 'shr'), mul(.9, 'px1', 'px2')), {}), ('cur0', "Curium's scan fails or is delayed: share 30% higher", mul(1.3, 'shr'), {}), ('po1', 'Trial pass odds one quarter better', cap1(1.25, 'p_amp', 'p_cla'), {}), ('po0', 'Trial pass odds one quarter worse', cap1(.75, 'p_amp', 'p_cla'), {}), ('ap1', 'Approval certain if either trial passes', sset(a_bo=1, a_am=1, a_cl=1), {}), ('typ', 'Approval odds cut so that all ways together give 59.5%, the middle of my count', cap1(CNT/(I.IDEA/I.DRUG), 'a_bo', 'a_am', 'a_cl', 'a_ne'), {}), ('ne0', 'A miss in both trials means no approval', sset(a_ne=0), {}),
 ('q1', 'A buyer always comes after a pass', sset(q=1), {}), ('q0', 'No buyer ever comes', sset(q=0), {}), ('b70', 'Buyers hand over 70% of their gain', sset(b_sh=.70), {}), ('b31', 'Buyers hand over 31% of their gain', sset(b_sh=.31), {}), ('nolic', 'No licence partner: own launch, buyer or close', sset(lic=0, upf=0), {}), ('leak', 'Licence income: 35% passed on in every case', sset(leak=.35), {}),
 ('ref1', 'Tax refund goes on after June 2028', sset(q_ref=1), {}), ('ref0', 'Tax refund ends in June 2028', sset(q_ref=0), {}), ('disc', 'New shares sold 30% below worth', sset(disc=.30), {}), ('ret1', 'After a failure the board always hands the cash back', sset(q_ret=1), {}), ('ret0', 'It never does', sset(q_ret=0), {}), ('oldf', 'After a failure as in my first version: a full year of spending on the drug, cash handed back less often', sset(q_ret=[.15, .30, .45], plc=1), {}),
 ('tr2', 'Treatment: twice the odds', mul(2, 'tr_q'), {}), ('tr3', 'Treatment: three times the peak sales', mul(3, 'tr_s'), {}), ('tr0', 'No treatment at all: no odds, and it stops on the day of the results', lambda j: ({'tr_q': 0}, None), {}), ('nl', 'No past tax losses', sset(nol0=0), {}), ('r9', 'Discount rate 9%', None, dict(z=(1, -.02))), ('r13', 'Discount rate 13%', None, dict(z=(1, .02))),
 ('olds', 'My first version of the shares: 4%, 11% and 22%', sset(shr=[.04, .11, .22]), {}), ('three', "Three at once: both trials pass, Illuccix's place in every case (29%), prices as in the bull", lambda j: ({'shr': .29, 'px1': 4300, 'px2': 3300, 'pxd': -.02}, None), dict(force='bo'))]
def solve(f, target, lo, hi):
    if f(hi) < target: return None
    for _ in range(45):
        m = (lo+hi)/2; lo, hi = (m, hi) if f(m) < target else (lo, m)
    return (lo+hi)/2
def zone(p_, day, chg=None, z0=(1, 0), odds=None, **a):
    """My two buying ranges on a given day, by the rule of the BuyZone tab: cases weighted by p_."""
    odds = od(a.get('force')) if odds is None else odds; g = 1.11**days(day); rr = {}; yrs = days(dt.date(2031, 6, 30))-days(day); pv = IDEA_PV*g
    for i, z in enumerate(I.ZONE):
        o = [run(c, *(chg(j) if chg else (None, None)), z=(z[0]*z0[0], z[1]+z0[1]), **a) for j, c in enumerate(I.CASES)]; rr[i] = (1-odds)*sum(p*x['val'] for p, x in zip(p_, o))*g+odds*pv
        if i == 0: p5 = (1-odds)*sum(p*x['p5'] for p, x in zip(p_, o))+odds*pv*1.11**yrs; rch = sum(p*x['reach'] for p, x in zip(p_, o)); rw = sum(p*x['raw'] for p, x in zip(p_, o))
    top = min(rr[2], p5/1.07**yrs); low = min(rr[1], top*.75)
    return dict(value=rr[0], low=low, mid=min(rr[0], top), top=top, more_lo=min(rr[1]*.75, low), more_hi=low, w=p_, reach=rch, raw=rw)
def after():
    out = {}
    for k in ('win', 'bo', 'am', 'cl', 'ne', 'nb'): x_ = zone(post(k), I.T1, odds=0, force=k); out[k] = dict(zone(post(k), I.T1, force=k), x_low=x_['low'], x_top=x_['top'], odds=od(k), chance=sum(PR0[j]*like(j, k) for j in range(3)), by=[like(j, k) for j in range(3)])
    return out
UPS = ('p_amp', 'p_cla', 'a_bo', 'a_am', 'a_cl', 'a_ne', 'u_am', 'u_cl', 'u_ne', 'shr', 'px1', 'px2', 'xus', 'q', 'b_sh', 'syn', 'lic', 'upf', 'tr_q', 'tr_u', 'tr_a', 'tr_s', 'tr_r', 'tr_m', 'q_ref', 'q_ret', 'nol0'); DNS = ('cog', 'roy', 'selv', 'fix', 'leak', 'disc', 'wd', 'cl', 'tr_c', 'kwc', 'ramp', 'plc')
def monotone():
    bad, dead_ = [], []
    for k in UPS+DNS:
        mv = False
        for j, c in enumerate(I.CASES):
            v = [run(c, {k: min(S0[k][j]*f, 1) if S0[k][j] <= 1 else S0[k][j]*f})['val'] for f in (.5, .8, 1, 1.2, 1.5)]; v = v[::-1] if k in DNS else v; mv |= max(v)-min(v) > 1e-6
            if any(b < a-1e-9 for a, b in zip(v, v[1:])): bad.append((k, c, [round(x, 4) for x in v]))
        if not mv: dead_.append(k)
    return bad, dead_
if __name__ == '__main__':
    R = {c: run(c) for c in I.CASES}; out = {'runs': [(k, lab, [round(x, 5) for x in allc(f, **a)]) for k, lab, f, a in RUNS]}; T = {k: v for k, _, v in out['runs']}; wt = lambda f=None, **a: (lambda o: o*IDEA_PV+(1-o)*allc(f, **a)[3])(od(a.get('force')))
    pw = sum(PR0[j]*like(j, 'win') for j in range(3)); out['split'] = dict(pwin=pw, tie=pw*T['win'][3]+(1-pw)*T['ne'][3]-T['base'][3], tie4=sum(sum(PR0[j]*like(j, k) for j in range(3))*T[k][3] for k in OUT)-T['base'][3])
    out['need'] = dict(shr=solve(lambda x: wt(mul(x, 'shr')), PRICE, .2, 9), px=solve(lambda x: wt(mul(x, 'px1', 'px2')), PRICE, .2, 9), share_all=solve(lambda x: wt(sset(shr=x)), PRICE, .01, .9), share_win=solve(lambda x: wt(sset(shr=x), force='win'), PRICE, .01, .9),
        bull=(lambda b, a, v: (PRICE-(v['Bear']*.4+v['Base']*.42)/.82)/(v['Bull']-(v['Bear']*.4+v['Base']*.42)/.82))(0, 0, {c: R[c]['val'] for c in I.CASES}))
    out['tops'], out['tops_bo'], out['tops_x'] = {}, {}, {}
    for k, lab, f, a in RUNS:
        a = dict(a); z0 = a.pop('z', (1, 0)); o = zone(post(a.get('force'), f), T0, chg=f, z0=z0, **a); out['tops'][k] = (o['top'], o['low'])
        if 'force' not in a: out['tops_bo'][k] = zone(post('bo', f), I.T1, chg=f, z0=z0, force='bo')['top']; out['tops_x'][k] = zone(post('bo', f), I.T1, chg=f, z0=z0, odds=0, force='bo')['top']
    out['path'] = {c: [R[c]['stm']['cash'][2031], R[c]['stm']['cash'][2036]] for c in I.CASES}; out['route'] = {c: R[c]['route'] for c in I.CASES}; out['after'] = after(); out['now'] = zone(PR0, T0); out['now_x'] = zone(PR0, T0, odds=0); out['idea'] = dict(px=PX10, pv=IDEA_PV, bull=T['sure'][2], ratio=IDEA_PV/T['sure'][2], scan38=SCAN38, odds=od(), sh_bar=F['shares']*IDEA_PV/(1.5*T['sure'][2])); out['grow'] = 1.11**t1
    out['typical'] = {'mine': weighted('raw')}
    out['monotone'], out['idle'] = monotone(); out['moved'] = len(UPS+DNS)
    (HERE/'data/processed/reruns.json').write_text(json.dumps(out, indent=1))
    for k in ('val', 'bo', 'am', 'cl', 'ne', 'raw', 'reach', 'go', 'TRV', 'trb', 'A27', 'st', 'p5', 'p10'): print(k.ljust(6), *[f'{R[c][k]:9.3f}' for c in I.CASES], f'{weighted(k):9.3f}')
    for o in OUT:
        for c in I.CASES: r = R[c]; print(o, c.ljust(4), 'P %.2f alone %5.0f lic %5.0f stop %5.0f' % (r['P'][o], *r['E'][o]), 'route', r['route'][o], 'buyer worth %5.0f pays %5.0f fee %4.0f' % (r['BW'][o], r['buy'][o], r['fee'][o]), 'per share own %.2f bought %.2f' % r['D'][o], 'S %5.0f sales %5.0f' % (r['path'][o]['S'], r['path'][o]['PS']))
    for c in I.CASES: print(c, 'statement path', [round(x) for x in R[c]['stm']['cash'].values()], [round(x) for x in R[c]['stm']['r'].values()])
    for k, lab, v in out['runs']: print(f'{lab[:80]:82}', *[f'{x:7.3f}' for x in v], '%7.3f %7.3f' % out['tops'][k], '%7.3f' % out['tops_bo'].get(k, 0))
    print('need', out['need']); print('split', out['split']); print('idea', out['idea']); print('now', out['now']); print('without the idea', out['now_x']); [print(k, {a: ([round(x, 3) for x in b] if isinstance(b, list) else round(b, 3)) for a, b in v.items()}) for k, v in out['after'].items()]; print('wrong way', out['monotone'], 'idle', out['idle'])
    if '-v' in sys.argv:
        for c in I.CASES:
            for k in ('dose', 'px', 'usd', 'con', 'post', 'ref'): print(c, k.ljust(5), *[f'{R[c][k][y]:6.0f}' for y in range(2028, 2046)])
            for k in ('cash', 'r', 'eb'): print(c, k.ljust(5), *[f"{R[c]['path']['bo'][k].get(y, 0):6.0f}" for y in range(2028, 2046)])
