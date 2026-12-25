"""Second calculation of the PYC values in plain Python, without the workbook. Also makes the what-if table (data/processed/reruns.json).
Run: python3 companies/PYC/independent_check.py      then build.py PYC."""
import copy, datetime as dt, importlib.util, json, sys
from pathlib import Path
sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location('pyc_inputs', HERE/'inputs.py'); I = importlib.util.module_from_spec(_s); _s.loader.exec_module(I)
YR = range(I.Y0, I.YN+1); T0 = I.T0; days = lambda d: (d-T0).days/365
def tau(y): return days(dt.date(y-1, 12, 31)) if y > 2027 else days(dt.date(2027, 2, 14))

def run(case, sc=None, se=None, z=(1, 0), force=None, full=False):
    """Value of one case. sc, se: changed scalars and series. force: 'good', 'mixed', 'bad' (first result known), 'pass2', 'fail2' (12-month data good or bad), 'win3' (Phase 2/3 good), 'win' (approval sure, and known today)."""
    j = I.CASES.index(case); g = {k: v[j] for k, v in I.SCAL.items()}; g.update(sc or {}); X = {k: list(v[case] if isinstance(v, dict) else v) for k, v in I.SERIES.items()}
    for k, v in (se or {}).items(): X[k] = v
    w = g['wacc']+z[1]; mu = z[0]; df = {y: (1+w)**-tau(y) for y in YR}; dd = lambda d: (1+w)**-days(d); idx = lambda y: (1+g['infl'])**(y-2026)
    if force in ('good', 'mixed', 'bad'): g['pg'], g['pm1'] = {'good': (1, 0), 'mixed': (0, 1), 'bad': (0, 0)}[force]
    if force in ('pass2', 'win3', 'win'): g['pg'], g['pm1'], g['g2g'] = 1, 0, 1
    if force in ('win3', 'win'): g['g3'] = 1
    if force == 'fail2': g['pg'], g['pm1'], g['g2g'] = 1, 0, 0
    if force == 'win': g['g4'] = 1
    ext = lambda k, y: X[k][y-2027] if y <= 2036 else X[k][9]*idx(y)/idx(2036)*ero(y, g['ex'])/ero(2036, g['ex'])
    ero = lambda y, e: (1-g['ero'])**max(0, y-e)
    # ---- small drugs, after their odds
    def small(d):
        L, gt = g[d+'_L'], g[d+'_g']; a, b = (1, g['rp_p']) if d == 'rp' else (g[d+'_a'], g[d+'_b'])
        rev = {y: g[d+'_s']/I.FX*idx(y)*min(1, (y-L+.5)/5)*ero(y, 2043) if y >= L else 0 for y in YR}; cost = {y: X[d][y-2027] if y <= 2036 else 0 for y in YR}
        if d == 'rp':     # stops at June 2027 if the sales after odds are worth less than the cost from then on; winding down takes a quarter of the FY28 budget
            net = sum(b*rev[y]*g['sm_c']*(1-g['tax'])*df[y]-cost[y]*(b if y >= L else 1)*df[y] for y in YR if y >= 2028); n = 1-g['nci']
            if g.get('rpgo') or net > 0: pr = {y: b if y >= L else 1 for y in YR}; return {y: pr[y]*rev[y]*n for y in YR}, {y: pr[y]*cost[y]*n for y in YR}, 1
            pr = {y: 1 if y == 2027 else .25 if y == 2028 else 0 for y in YR}; return {y: 0 for y in YR}, {y: pr[y]*cost[y]*n for y in YR}, 0
        go = 1 if b*sum(rev[y]*g['sm_c']*(1-g['tax'])*df[y] for y in YR if y > gt) > sum(cost[y]*(b if y >= L else 1)*df[y] for y in YR if y > gt) else 0
        pr = {y: (1 if y <= gt else a*go*(b if y >= L else 1)) for y in YR}
        return {y: pr[y]*rev[y] for y in YR}, {y: pr[y]*cost[y] for y in YR}, go
    sm = {d: small(d) for d in ('rp', 'ad', 'pm')}; smr = {y: sum(sm[d][0][y] for d in sm) for y in YR}; smk = {y: sum(sm[d][1][y] for d in sm) for y in YR}; smf = {y: smr[y]*g['sm_c']*(1-g['tax'])-smk[y] for y in YR}
    # ---- the kidney drug if it is approved
    L, RY = g['L'], g['RY']; up = {y: min(1, (y-L+.5)/g['ramp'])*ero(y, g['ex']) if y >= L else 0 for y in YR}; cf = lambda y: g['conf'] if y >= L+2 else 1
    pat = {y: g['pool']*(1+g['pgr'])**(y-2026)*g['pen']*g['shr']*up[y] for y in YR}; usd = {y: pat[y]*g['pus']/1000*idx(y) for y in YR}
    xs = {y: g['poolx']*(1+g['pgr'])**(y-2026)*g['pen']*g['penx']*g['shr']*up[y]*g['px_x']/1000*idx(y)*g['peu'] for y in YR}
    rev = {y: (usd[y]+g['rx']*xs[y])/I.FX*cf(y) for y in YR}; us = {y: usd[y]/I.FX*cf(y) for y in YR}
    # ---- spending and cash while it goes on alone
    burn = {y: ext('kd', y)+ext('rs', y)+ext('ga', y) for y in YR}; rd = {y: ext('kd', y)+ext('rs', y)+smk[y] for y in YR}
    fixc = {y: g['fix']/I.FX*idx(y)*ero(y, g['ex'])*(1 if y >= L else .5 if y == L-1 and y > RY else 0) for y in YR}
    ebit = {y: rev[y]-us[y]*(g['cog']+g['selv']+g['roy'])-fixc[y]-burn[y] if y >= L else -burn[y]-fixc[y] for y in YR}
    cash, inte, ref, r, tax = {}, {}, {}, {}, {}; nol = g['nol0']; pc = I.C0
    for y in YR:
        s = .75 if y == 2027 else 1; inte[y] = pc*(X['yld'][min(y, 2036)-2027])*s+(I.Q1INT if y == 2027 else 0)
        ref[y] = I.REF26 if y == 2027 else g['rr']*X['elig'][min(y-1, 2036)-2027]*rd[y-1]*(1-g['q_int']*(inte[y-1] >= g['cap']))*(rev[y-1] < g['cap'])
        pb = ebit[y]+smr[y]*g['sm_c']-smk[y]; use = min(nol, max(0, pb)); tax[y] = g['tax']*(max(0, pb)-use); nol = nol+max(0, -pb)-use
        wc = g['kwc']*(rev[y]-rev.get(y-1, 0)); fl = ebit[y]+smr[y]*g['sm_c']-smk[y]-tax[y]-wc+(I.Q1SP if y == 2027 else 0)+ref[y]+inte[y]-(I.Q1INT if y == 2027 else 0)
        r[y] = max(0, g['minc']-pc-fl) if y > 2028 else 0; cash[y] = pc+fl+r[y]; pc = cash[y]
    ktax = {}; nol = g['nol0']+sum(burn[y] for y in YR if y < L)
    kf = {}
    for y in YR:
        if y < L: kf[y] = -burn[y]-fixc[y]; continue
        use = min(nol, max(0, ebit[y])); ktax[y] = g['tax']*(max(0, ebit[y])-use); nol += max(0, -ebit[y])-use; kf[y] = ebit[y]-ktax[y]-g['kwc']*(rev[y]-rev.get(y-1, 0))
    pv = lambda f, a, b=I.YN: sum(f[y]*df[y] for y in YR if a <= y <= b)
    od = {y: X['od'][y-2027] if y <= 2036 else 0 for y in YR}
    def dead(Y):
        """From year Y+1 on, after the kidney drug has failed: hand the cash back, or live on with the small drugs."""
        c = -g['cl']*df[Y+1]; l = pv(smf, Y+1)-pv(od, Y+1); return l if l >= c else g['q_ret']*c+(1-g['q_ret'])*l
    base0 = I.C0+(smf[2027]-burn[2027]+I.Q1SP+ref[2027])*df[2027]; F1 = base0+(ref[2028]-g['wd'])*df[2028]+dead(2027)
    A28 = base0+(smf[2028]-burn[2028]+ref[2028])*df[2028]+ref[2029]*df[2029]; F2 = A28-g['wd']*df[2029]+dead(2028)
    PVL = .5*pv(kf, L)+.5*(pv(kf, L, 2036)+g['xm']*mu*rev[2036]*dd(dt.date(2036, 6, 30))); pre = pv(kf, RY+1, L-1); smf_ = pv(smf, RY+1); T3 = dt.date(RY-1, 12, 31)
    fail3 = -g['wd']*df[RY+1]+dead(RY); alone3 = g['g4']*max(0, PVL)+pre-(1-g['g4'])*g['cl']*df[L]+smf_ if PVL > 0 else -1e9
    lic3 = g['g4']*g['lic']*(1-g['tax'])*pv(rev, L)+smf_-pv(od, RY+1); PVus = pv(us, L); buy3p = g['pay']*g['st3']*mu*PVus; buy3 = buy3p+max(0, smf_)
    best3 = max(alone3, lic3, fail3); win3 = max(fail3, g['q3']*max(buy3, best3)+(1-g['q3'])*best3)
    fee = g['disc']/(1-g['disc'])*(pv(r, 2029, RY)+g['g3']*pv(r, RY+1, L-1)+g['g3']*g['g4']*pv(r, L)) if alone3 >= lic3 else g['disc']/(1-g['disc'])*pv(r, 2029, RY)
    E2 = A28+pv(smf, 2029, RY)-pv(burn, 2029, RY)+pv(ref, 2030, RY+1)+g['g3']*win3+(1-g['g3'])*fail3-fee
    p2_ = g['b2f']/I.FX*dd(I.T2) if 'b2f' in g else g['pay']*mu*PVus; buy2 = A28+p2_+max(0, pv(smf, 2029))
    # ---- a licence before Phase 2/3: fee now, payment and royalty after approval. The company stays open. The fee counts as revenue, so that year's refund is lost
    up_ = min(g['wk']*mu/I.FX*dd(I.T2), .5*g['pay']*mu*PVus); mil = min(g['mil']*mu/I.FX*df[L], .5*buy3p)*(1-g['tax']); roy = g['licf']*g['lic']*(1-g['tax'])*pv(rev, L)
    licb = A28-ref[2029]*df[2029]+up_+pv(smf, 2029)-pv(od, 2029); g34 = g['g3']*g['g4']; lic2 = licb+g34*(roy+mil)
    nob = max(E2, lic2, F2); route = 1 if E2 >= max(lic2, F2) else 2 if lic2 >= F2 else 3
    N1, N2 = (I.N0+I.RIGHTS)*(1+g['staff'])**days(I.T1), (I.N0+I.RIGHTS)*(1+g['staff'])**days(I.T2)
    def ps(E, N):
        v = max(0, E)/N*(1+w)**days(I.T2); return v*N/(N+sum(n*(1-k/v) for n, k in I.OPTS if v > k))/(1+w)**days(I.T2) if v > 0 else 0
    f1, f2, wbuy, wnob = F1/N1, F2/N2, ps(max(buy2, nob), N2), ps(nob, N2); w2 = g['q2']*wbuy+(1-g['q2'])*wnob
    good, mixed, bad = [x*w2+(1-x)*f2 for x in (g['g2g'], g['g2m'], g['g2b'])]     # the enrolled patients run on to the end of 2027 in every case
    p2 = g['pg']*g['g2g']+g['pm1']*g['g2m']+(1-g['pg']-g['pm1'])*g['g2b']; val = p2*w2+(1-p2)*f2; reach = p2*g34
    # ---- split by the end result, with the same choices as in the tree, so that win and failure tie to the value
    k_ = g['disc']/(1-g['disc']); al = alone3 >= lic3; f0, f1_, f2_ = k_*pv(r, 2029, RY), k_*pv(r, RY+1, L-1)*al, k_*pv(r, L)*al; head = A28+pv(smf, 2029, RY)-pv(burn, 2029, RY)+pv(ref, 2030, RY+1)-f0
    bs, br = (PVL+pre+smf_, pre-g['cl']*df[L]+smf_) if alone3 >= max(lic3, fail3) else (g['lic']*(1-g['tax'])*pv(rev, L)+smf_-pv(od, RY+1), smf_-pv(od, RY+1)) if lic3 >= fail3 else (fail3, fail3); mix3 = lambda x: g['q3']*(buy3 if buy3 > best3 else x)+(1-g['q3'])*x
    ES, ER, EX = {1: (head+mix3(bs)-f1_-f2_, head+mix3(br)-f1_, head+fail3), 2: (licb+roy+mil, licb, licb), 3: (F2, F2, F2)}[route]; sh = lambda E: g['q2']*(wbuy if buy2 > nob else ps(E, N2))+(1-g['q2'])*ps(E, N2)
    vwin = sh(ES); vlose = (val-reach*vwin)/(1-reach) if reach < 1 else 0; vlose2 = ((1-p2)*f2+p2*(g['g3']*(1-g['g4'])*sh(ER)+(1-g['g3'])*sh(EX)))/(1-reach) if reach < 1 else 0
    y4 = lambda Y: (dt.date(Y, 6, 30)-T0).days/365; yc = I.SERIES['yld'][4]
    px = lambda Y: (1-p2)*f2*(1+yc)**y4(Y)+p2*(g['q2']*(wbuy*(1+w)**days(I.T2)*1.07**(y4(Y)-days(I.T2)) if buy2 > nob else wnob*(1+w)**y4(Y))+(1-g['q2'])*wnob*(1+w)**y4(Y))
    o = dict(val=val, f1=f1, f2=f2, w2=w2, wbuy=wbuy, wnob=wnob, good=good, mixed=mixed, bad=bad, p2=p2, reach=reach, vwin=vwin, vlose=vlose, vlose2=vlose2, route=route, p5=px(2031), p10=px(2036), E2=E2, buy2=buy2, lic2=lic2, up=up_*I.FX/dd(I.T2), mil=mil/(1-g['tax'])/df[L]*I.FX, F1=F1, F2=F2, PVL=PVL, alone3=alone3, lic3=lic3, buy3=buy3, fail3=fail3, win3=win3, fee=fee, base0=base0, PVus=PVus, b2u=p2_*I.FX/dd(I.T2), b3u=buy3p*I.FX/dd(T3))
    if full:     # cash along the route the case takes, if PYC-003 passes every test and no buyer comes
        fee28 = up_/dd(I.T2) if route == 2 else 0; milY = mil/(1-g['tax'])/df[L] if route == 2 else 0; pc = I.C0; nol = g['nol0']; path = {}; pi = pr_ = 0
        if route == 1: path = cash
        else:
            for y in YR:
                if y > 2036: break
                late_ = y >= 2029; pr_ = fee28 if y == 2028 else (g['licf']*g['lic']*rev[y]+(milY if y == L else 0))*(route == 2); i_ = pc*X['yld'][y-2027]*(.75 if y == 2027 else 1)+(I.Q1INT if y == 2027 else 0); rf = ref[y] if y < 2029 or (y == 2029 and route == 3) else 0
                pb = pr_-(od[y] if late_ else burn[y])-(g['wd'] if route == 3 and y == 2029 else 0)+smr[y]*g['sm_c']-smk[y]; use = min(nol, max(0, pb)); tx = g['tax']*(max(0, pb)-use); nol += max(0, -pb)-use
                pc += pb-tx+rf+i_+(I.Q1SP-I.Q1INT if y == 2027 else 0); path[y] = pc
        o.update(path=path)
    if full: o.update(cash=cash, inte=inte, ref=ref, r=r, rev=rev, usd=usd, pat=pat, ebit=ebit, burn=burn, smf=smf, smr=smr, smk=smk, go={d: sm[d][2] for d in sm}, rd=rd, g=g, kf=kf)
    return o
def weighted(f): return sum(p*v for p, v in zip(I.SCAL['prob'], f))
S0, X0 = I.SCAL, I.SERIES
def case_w(j, force=None, sc=None):
    """How much each case counts once a result is known: my odds times the chance the case gives that result."""
    g = {k: v[j] for k, v in I.SCAL.items()}; g.update({k: v for k, v in (sc or {}).items() if k in I.SCAL}); b = 1-g['pg']-g['pm1']; p2 = g['pg']*g['g2g']+g['pm1']*g['g2m']+b*g['g2b']
    return I.SCAL['prob'][j]*{None: 1, 'good': g['pg'], 'mixed': g['pm1'], 'bad': b, 'pass2': p2, 'fail2': 1-p2, 'win3': p2*g['g3'], 'win': p2*g['g3']*g['g4']}[force]
def post(force=None, chg=None): q = [case_w(j, force, chg(j)[0] if chg else None) for j in range(3)]; return [x/sum(q) for x in q]
def allc(chg=None, **a):
    """Bear, base, bull and weighted. chg(case number) gives (changed scalars, changed series). With a forced result each case counts by its own odds of that result."""
    v = [run(c, *(chg(j) if chg else (None, None)), **a)['val'] for j, c in enumerate(I.CASES)]; return v+[sum(p*x for p, x in zip(post(a.get('force'), chg), v))]
def sset(**k): return lambda j: ({a: (b[j] if isinstance(b, (list, tuple)) else b) for a, b in k.items()}, None)
def mul(f, *ks): return lambda j: ({k: S0[k][j]*f for k in ks}, None)
def smul(f, ks, y0=0): return lambda j: (None, {k: [x*(f if i >= y0 else 1) for i, x in enumerate(X0[k][I.CASES[j]] if isinstance(X0[k], dict) else X0[k])] for k in ks})
def late(j):
    c = I.CASES[j]; z = X0['kd'][c]; return {'RY': S0['RY'][j]+1, 'L': S0['L'][j]+1}, {'kd': z[:3]+[z[3]]+z[3:9]}
up = lambda k, f: (lambda j: ({a: min(.95, S0[a][j]*f) for a in k}, None))
def ups(j): return ({'pg': min(.8, S0['pg'][j]*1.25), 'pm1': S0['pm1'][j], 'g2g': S0['g2g'][j]*1.25, 'g2m': S0['g2m'][j]*1.25, 'g2b': S0['g2b'][j]*1.25, 'g3': S0['g3'][j]*1.25}, None)
RUNS = [('base', 'As modelled', None, {}),
 ('good', 'First repeat-dose result is good (Q1 2027)', None, dict(force='good')), ('mixed', 'First repeat-dose result is mixed', None, dict(force='mixed')), ('bad', 'First repeat-dose result is bad', None, dict(force='bad')),
 ('pass2', 'The 12-month result is good too (end of 2027)', None, dict(force='pass2')), ('win3', 'The Phase 2/3 result is good too', None, dict(force='win3')), ('win', 'Approval certain, and known today, so PYC need not sell or license early', None, dict(force='win')),
 ('odds', 'All odds before approval one quarter better', ups, {}), ('ref5', 'Even odds on the tax refund, as in my first version', sset(q_int=.5), {}), ('ref1', 'Tax refund never at risk from interest', sset(q_int=0), {}), ('ref0', 'Tax refund lost in each year when interest passes A$20m', sset(q_int=1), {}),
 ('px2', 'US net price US$100,000 in every case', sset(pus=100), {}), ('px3', 'US net price US$200,000 in every case', sset(pus=200), {}), ('pool', "Twice the US patients ", mul(2, 'pool'), {}), ('poolc', 'Every case at the claims count of 42,000', sset(pool=42000, poolx=47300), {}), ('poolm', 'Every case at the Mayo Clinic share, 67,800', sset(pool=67800, poolx=76300), {}), ('shr', 'PYC takes half of the class in every case', sset(shr=.5), {}), ('shr2', 'PYC takes one tenth of the class in every case', sset(shr=.1), {}), ('shr0', 'My first shares of the class: 20%, 32% and 50%', sset(shr=[.20, .32, .50]), {}),
 ('buy', 'A buyer always comes at the end of 2027, if the data are good, at the price in each case', sset(q2=1), {}), ('nob', 'No buyer ever comes', sset(q2=0, q3=0), {}), ('reg', 'A buyer always comes at the end of 2027 and pays US$1.6b, Regulus with its later payment', sset(q2=1, b2f=1600), {}),
 ('pay', 'Buyers pay half of my share of worth', mul(.5, 'pay'), {}), ('pay0', "Regulus's forecast had no cut for risk: buyers pay 17%, 22% and 33%", mul(1/.7, 'pay'), {}), ('mil0', 'A licence brings no payment at approval', sset(mil=0), {}), ('wk2', 'Twice the up-front licence fee', mul(2, 'wk'), {}), ('nolic', 'No licence before Phase 2/3', sset(wk=0, mil=0, licf=0), {}), ('late', 'Phase 2/3 and launch one year later', late, {}), ('kd', 'Kidney trials cost 30% more from FY28', smul(1.3, ['kd'], 1), {}), ('ret', 'After a failure the board always hands the cash back', sset(q_ret=1), {}), ('rep0', 'After a failure the board never hands the cash back', sset(q_ret=0), {}),
 ('eye1', 'Eye drug RP11 runs to the end even at a loss', sset(rpgo=1), {}), ('eye3', 'Eye drug RP11 has three times my odds', mul(3, 'rp_p'), {}), ('sm2', 'The other two drugs have twice my odds at the first gate', mul(2, 'ad_a', 'pm_a'), {}), ('nos', 'No small drugs at all: no odds and no cost', lambda j: ({'rp_p': 0, 'ad_a': 0, 'pm_a': 0}, {k: [0]*10 for k in ('rp', 'ad', 'pm')}), {}),
 ('roy', 'Licence duties of 5% of US sales', sset(roy=.05), {}), ('pte', 'No patent extension: rivals copy it from mid-2044', sset(ex=2044), {}), ('conf', 'No loss of value after early approval', sset(conf=1), {}), ('ml', 'Deal prices and market multiples 25% lower', None, dict(z=(.75, 0))), ('mh', 'Deal prices and market multiples 50% higher', None, dict(z=(1.5, 0))), ('r9', 'Discount rate 9%', None, dict(z=(1, -.02))), ('r13', 'Discount rate 13%', None, dict(z=(1, .02))),
 ('free', 'New shares sold at no discount', sset(disc=0), {}), ('all', 'All at once: approval certain, twice the patients, half of the class', lambda j: ({'pool': 84000, 'shr': .5}, None), dict(force='win'))]
def oddsup(f):
    '''Every chance on the way to approval times f, in every case (none above 97%).'''
    return lambda j: ((lambda pg, pm: {'pg': pg, 'pm1': pm, **{k: min(.97, S0[k][j]*f) for k in ('g2g', 'g2m', 'g2b', 'g3', 'g4')}})(min(.97, S0['pg'][j]*f), min(S0['pm1'][j], 1-min(.97, S0['pg'][j]*f))), None)
def solve(f, target, lo, hi):
    if f(hi) < target: return None
    for _ in range(50):
        m = (lo+hi)/2; lo, hi = (m, hi) if f(m) < target else (lo, m)
    return (lo+hi)/2
F = I.FRONT; PX10 = F['rev']*F['margin']*F['mult']/F['shares']; PR = 1.525
def zone(post, odds, day, chg=None, z0=(1, 0), **a):
    """My two buying ranges on a later day, by the rule of the BuyZone tab: cases weighted by post, big idea at odds."""
    g = 1.11**days(day); rr = {}; pv = PX10/1.11**F['years']*g
    for i, z in enumerate(I.ZONE):
        o = [run(c, *(chg(j) if chg else (None, None)), z=(z[0]*z0[0], z[1]+z0[1]), **a) for j, c in enumerate(I.CASES)]; rr[i] = (1-odds)*sum(p*x['val'] for p, x in zip(post, o))*g+odds*pv
        if i == 0: p5 = (1-odds)*sum(p*x['p5'] for p, x in zip(post, o))+odds*pv*1.11**(days(dt.date(2031, 6, 30))-days(day)); w = sum(p*x['val'] for p, x in zip(post, o))*g
    top = min(rr[2], p5/1.07**(days(dt.date(2031, 6, 30))-days(day))); mid = min(rr[0], top); low = min(rr[1], top*.75)
    return dict(value=w, fair=rr[0], low=low, mid=mid, top=top, more_lo=min(rr[1]*.75, low), more_hi=low, odds=odds, w=post, reach=sum(p*x['reach'] for p, x in zip(post, o)))
def after():
    pr = S0['prob']; R0 = weighted([run(c)['reach'] for c in I.CASES]); out = {}
    for k in ('good', 'mixed', 'bad', 'pass2', 'fail2'):
        t = sum(case_w(j, k) for j in range(3)); q = post(k); rch = sum(p*run(c, force=k)['reach'] for p, c in zip(q, I.CASES)); day = I.T1 if k in ('good', 'mixed', 'bad') else I.T2
        out[k] = dict(zone(q, min(.25, F['odds']*rch/R0), day, force=k), chance=t); z = zone(q, 0, day, force=k); out[k].update(top0=z['top'], low0=z['low'])
    return out
def monotone():
    bad = []
    for k in ('pg', 'g2g', 'g2m', 'g2b', 'g3', 'g4', 'conf', 'pen', 'shr', 'pool', 'pus', 'peu', 'q2', 'pay', 'q3', 'st3', 'wk', 'mil', 'licf', 'xm', 'q_ret', 'rp_p', 'ad_a', 'ad_b', 'pm_a', 'pm_b', 'rp_s', 'ad_s', 'pm_s'):
        for j, c in enumerate(I.CASES):
            v = [run(c, {k: min(S0[k][j]*f, 1-S0['pm1'][j] if k == 'pg' else 1) if S0[k][j] <= 1 else S0[k][j]*f})['val'] for f in (.5, .8, 1, 1.2, 1.5, 2)]
            if any(b < a-1e-9 for a, b in zip(v, v[1:])): bad.append((k, c, [round(x, 4) for x in v]))
    return bad
if __name__ == '__main__':
    R = {c: run(c, full=True) for c in I.CASES}; out = {'runs': [(k, lab, [round(x, 5) for x in allc(f, **a)]) for k, lab, f, a in RUNS]}; T = {k: v for k, _, v in out['runs']}
    wt = lambda f=None, **a: allc(f, **a)[3]
    qw = post('win'); ql = [p*(1-R[c]['reach']) for p, c in zip(S0['prob'], I.CASES)]; ql = [x/sum(ql) for x in ql]; VW, VL = sum(p*R[c]['vwin'] for p, c in zip(qw, I.CASES)), sum(p*R[c]['vlose'] for p, c in zip(ql, I.CASES)); RW = weighted([R[c]['reach'] for c in I.CASES])
    out['split'] = dict(win=VW, lose=VL, reach=RW, tie=RW*VW+(1-RW)*VL-T['base'][3], wq=qw, lq=ql, lose2=sum(p*R[c]['vlose2'] for p, c in zip(ql, I.CASES)))
    out['need'] = {'win': (PR-VL)/(VW-VL), 'pool': solve(lambda x: wt(mul(x, 'pool', 'poolx')), PR, .5, 60), 'b2c': solve(lambda x: wt(sset(q2=1, b2f=x)), PR, 100, 30000), 'b2p': solve(lambda x: wt(sset(q2=1, b2f=x), force='pass2'), PR, 100, 30000)}
    fx = solve(lambda x: wt(oddsup(x)), PR, 1, 4); out['need'].update(allodds=fx, allodds_reach=weighted([run(c, *oddsup(fx)(j))['reach'] for j, c in enumerate(I.CASES)]) if fx else None, px=solve(lambda x: wt(mul(x, 'pus')), PR, .2, 30))
    R0 = RW; out['tops'] = {}
    for k, lab, f, a in RUNS:     # top of the start range after each change; the big idea's odds move with the chance of approval
        a = dict(a); z0 = a.pop('z', (1, 0)); pq = post(a.get('force'), f); q = sum(p*run(c, *(f(j) if f else (None, None)), z=z0, **a)['reach'] for j, (p, c) in enumerate(zip(pq, I.CASES)))/R0; o = zone(pq, min(.25, F['odds']*q), T0, chg=f, z0=z0, **a); out['tops'][k] = (o['top'], o['low'])
    out['vl2'] = {c: R[c]['vlose2'] for c in I.CASES}; out['path'] = {c: [R[c]['path'][2031], R[c]['path'][2036]] for c in I.CASES}; out['route'] = {c: R[c]['route'] for c in I.CASES}; out['now0'] = zone(S0['prob'], 0, I.T0); out['idea'] = [PX10, PX10/1.11**F['years'], T['win'][2]]
    out['after'] = after(); out['now'] = zone(S0['prob'], F['odds'], I.T0); out['monotone'] = monotone()
    (HERE/'data/processed/reruns.json').write_text(json.dumps(out, indent=1))
    for k in ('val', 'f1', 'f2', 'w2', 'wbuy', 'wnob', 'good', 'mixed', 'bad', 'p2', 'reach', 'vwin', 'vlose', 'vlose2', 'route', 'up', 'mil', 'p5', 'p10', 'E2', 'buy2', 'lic2', 'F1', 'F2', 'PVL', 'alone3', 'lic3', 'buy3', 'fail3', 'win3', 'fee', 'PVus', 'b2u', 'b3u'): print(k.ljust(8), *[f'{R[c][k]:10.3f}' for c in I.CASES], f"{weighted([R[c][k] for c in I.CASES]):10.3f}")
    for k, lab, v in out['runs']: print(f'{lab[:88]:90}', *[f'{x:7.3f}' for x in v])
    print(out['need']); print('split', out['split']); print('idea', out['idea'], 'path', out['path'], 'route', out['route'], 'eye', {c: R[c]['go'] for c in I.CASES}); print('now', out['now']); print('no idea', out['now0']); [print(k, {a: ([round(x, 3) for x in b] if isinstance(b, list) else round(b, 3)) for a, b in v.items()}) for k, v in out['after'].items()]; print('goes the wrong way:', out['monotone'])
    if '-v' in sys.argv:
        for c in I.CASES:
            for k in ('cash', 'inte', 'ref', 'r', 'usd', 'rev', 'ebit', 'burn', 'smf', 'smr'): print(c[:4], k.ljust(5), *[f'{R[c][k][y]:6.0f}' for y in range(2027, 2047)])
