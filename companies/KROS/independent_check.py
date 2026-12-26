"""The KROS value worked out again in plain Python. Same author, same inputs and same tree as the workbook, so it tests the sums, not the judgment. Also runs the what-if tests, flip points and the spread of outcomes.
Writes data/processed/reruns.json. model.py types those results into the workbook and checks that the unchanged run equals it."""
import copy, datetime as dt, itertools, json, sys, types
from pathlib import Path
HERE = Path(__file__).parent; sys.path.insert(0, str(HERE))
import inputs as I0
CASES = I0.CASES; VAL = dt.date.fromisoformat(I0.VAL); YS = range(I0.Y0, I0.YN+1)
def T(y, m=12, d=31): return (dt.date(y, m, d)-VAL).days/365
def tm(y): return (T(2026)+.0)/2 if y == 2026 else T(y, 7, 1)
def fresh():
    n = types.SimpleNamespace(**{k: copy.deepcopy(v) for k, v in vars(I0).items() if k.isupper()}); return n
def pps(E, N, I):
    """Value per share. Stock units always count. Each option group counts by the treasury method when the value ends above its strike."""
    E = max(0.0, E); N = N+I.RSU; ks = sorted(I.OPT, key=lambda x: x[1]); best = E/N
    for j in range(1, len(ks)+1):
        p = (E+sum(n*k for n, k in ks[:j]))/(N+sum(n for n, k in ks[:j]))
        if p > ks[j-1][1]: best = p
        else: break
    return best
def royalty(s, I):
    r = 0; left = s
    for w, t in I.TIERS: x = min(left, w); r += x*t; left -= x
    return r
def elri(i, I, dz=0.0):
    s = {k: v[i] for k, v in I.SCAL.items()}; w = s['wacc']+dz; out = {}
    def cls(tab, y): j = y-2026; return tab[j] if j < 10 else tab[9]*(1+I.CLG)**(j-9)
    def use(u, y):
        """Sales of one use in one year: US, other."""
        L = s['L'+u]; r = lambda l: min(1, max(0, (y-l+.5)/s['ramp'])); pi = (1+s['infl'])**(y-2026)
        kp = 1-(1-s['keep'])*min(1, max(0, (y-s['cy']+.5)/s['cn'])); ex = (1-s['ero'])**max(0, y-s['exy']); f = s['share']*pi*kp*ex/1000
        pl = lambda l: 1-I.PILLP*I.PILLS*min(1, max(0, (y-I.PILLY-l+.5)/I.PILLR)) if u != 'M' else 1     # what a rival pill leaves
        vu, vx = {'2': (cls(I.CLUS, y)*s['u2'], cls(I.CLEX, y)*s['u2']), '1': (cls(I.CLUS, y)*(1-s['u2']), cls(I.CLEX, y)*(1-s['u2'])), 'M': (s['mfus'], s['mfex'])}[u]
        return vu*pl(0)*r(L)*f*s['usp']*1000, vx*pl(s['lag'])*r(L+s['lag'])*f*s['exp_']*1000
    U = {u: {y: use(u, y) for y in YS} for u in '21M'}; U = {u: {y: (a/1000*1000, b/1000*1000) for y, (a, b) in d.items()} for u, d in U.items()}
    nm = 1-I.MG_P*I.MG_N
    for c in ('2', '1', 'M', '21', '2M', '1M', '21M'):
        nol = s['nol0']; peak = 0; hit = set(); rows = []
        for y in YS:
            sale = sum(sum(U[u][y]) for u in c); roy = royalty(sale, I)-I.MG_P*I.MG_R*sale
            app = sum(I.APP/3*(I.REG[0]*(y == s['L'+u])+I.REG[1]*(y == s['L'+u]+s['lag'])) for u in c)*nm; sm = 0
            for lv, a in I.SM:
                if sale >= lv and lv not in hit: hit.add(lv); sm += a
            sm *= nm; inc = roy+app+sm; uz = min(nol, s['lim']*inc); nol -= uz; tax = s['tax_rate']*(inc-uz)+I.FTAX*uz
            rows.append(dict(y=y, sale=sale, roy=roy, app=app, sm=sm, tax=tax, net=inc-tax))
        out[c] = dict(rows=rows, pv=sum(r['net']*(1+w)**-tm(r['y']) for r in rows))
    pr = {}
    for res, tk, a2, a1, am in (('W', s['tkw'], s['pa'], s['p1w']*s['pa'], s['pmw']*s['pa']), ('L', s['tkl'], 0, s['p1l']*s['pa'], s['pml']*s['pa'])):
        a = {'2': a2, '1': a1, 'M': am}
        for c in out:
            q = tk
            for u in '21M': q *= a[u] if u in c else 1-a[u]
            pr[res, c] = q
    trial = {'W': s['tkw']*I.TRW, 'L': s['tkl']*I.TRL}; pvt = sum(a*(1+w)**-tm(y) for y, a in I.TRY.items())*nm; pvc = sum(a*(1+w)**-tm(y) for y, a in I.CHINA.items())
    E = {r: sum(pr[r, c]*out[c]['pv'] for c in out)+trial[r]*pvt+pvc for r in 'WL'}; ren = s['ren']/(1-I.QS)
    ex = {}                                                    # average over all futures, for the statements
    for y in YS:
        z = {k: (1-I.QS)*sum((ren if r == 'W' else 1-ren)*pr[r, c]*out[c]['rows'][y-2026][k] for r in 'WL' for c in out) for k in ('sale', 'roy', 'app', 'sm', 'tax')}
        z['tr'] = (1-I.QS)*sum((ren if r == 'W' else 1-ren)*trial[r] for r in 'WL')*I.TRY.get(y, 0)*nm; z['cn'] = (1-I.QS)*I.CHINA.get(y, 0); ex[y] = z
    # the money received by 2031 / 2036 carried at 7%, and what is left then
    def at(r, Y):
        fl = lambda y: sum(pr[r, c]*out[c]['rows'][y-2026]['net'] for c in out)+trial[r]*I.TRY.get(y, 0)*nm+I.CHINA.get(y, 0)
        return sum(fl(y)*((1+I.YP)**(T(Y)-tm(y)) if y <= Y else (1+w)**(T(Y)-tm(y))) for y in YS)
    return dict(E=E, ren=ren, out=out, pr=pr, ex=ex, at=at, s=s, w=w)
def cash(I, dz=0.0):
    C = I.CASH0; path = []
    for q in range(9):
        y = 2026 if q == 0 else 2027+(q-1)//4; nq = 1 if q == 0 else 4
        C = C*(1+I.YLD/4)-(I.RND[y]+I.GNA[y])/nq-I.BUYB.get(q, 0); path.append(C)
    return dict(c27=path[2], c28=path[8], up=I.RAISE*(1+I.YLD)**1.25, path=path)
def muscle(I, dz=0.0):
    """Worth of the muscle drug at the end of 2028 once one-year data are good."""
    w = I.SCAL['wacc'][1]+dz; d = lambda y: (1+w)**-(T(y, 7, 1)-T(2028)); pre = sum(a*d(y) for y, a in I.MCOST.items() if y < 2032); v32 = I.MCOST[2032]*d(2032); win = 0; rows = []
    for y in YS:
        if y < I.ML: rows.append(dict(y=y, sale=0, op=0, tax=0)); continue
        sl = I.MPK*(1+I.MPINF)**(y-2026)*min(1, (y-I.ML+.5)/I.MRAMP); op = sl*I.MMAR-I.MFIX*(1+I.MPINF)**(y-2026); tx = max(0, op)*I.SCAL['tax_rate'][1]; win += (op-tx)*d(y); rows.append(dict(y=y, sale=sl, op=op, tax=tx))
    fee = I.NEED3*I.DISC3/(1-I.DISC3); alone = -pre+I.PM3*(-v32+I.PMA*win)-fee
    return dict(alone=alone, win=win, pre=pre, v32=v32, fee=fee, rows=rows, v=I.SALEP*I.SALEV+(1-I.SALEP)*(1-I.STOPA)*alone)
def case(i, I=I0, zone=0, mode=None):
    dz = I.ZONE[zone]; e = elri(i, I, dz+getattr(I, 'EDZ', 0)); K = cash(I); M = muscle(I, dz); y = getattr(I, 'YLD_D', I.YLD)+dz; w = I.SCAL['wacc'][i]+dz; q = I.QS
    d27 = (1+y)**-T(2027, 6, 30); d28 = (1+y)**-T(2028); nb = I.BASIC-sum(I.BUYB.values())/I.BUYPX; n27 = nb*(1+I.STAFF)**.5; rp = I.PRICE*I.JUMP*(1-I.DISC); ng = nb*(1+I.STAFF)**2+I.RAISE/rp
    sh27 = sum(I.SHELL*(1+w)**-(T(2027)+k+.5) for k in range(I.SHELLN)); sh28 = sum(I.SHELL*(1+w)**-(T(2028)+k+.5) for k in range(I.SHELLN))
    c28 = K['c28']+K['up']; kE = 1-I.LEAK+I.LEAK*I.KK; W = e['ren']; b, f, a = 1-I.PM1, I.PM1*(1-I.PM2), I.PM1*I.PM2
    dm = (1+w)**-T(2028); L = []
    em = getattr(I, 'EM', 1)                                    # only used by the tests: elritercept worth this many times mine
    for r, pr in (('W', (1-q)*W), ('L', (1-q)*(1-W)), ('S', q)):
        E = em*e['E'].get(r, 0); at = lambda Y, r=r: em*e['at'](r, Y) if r != 'S' else 0
        for m, pm in (('B', b), ('F', f if r != 'S' else f+a), ('A', a if r != 'S' else 0)):
            if m == 'A':
                if pm:
                    for kk, pk, mv in (('S', I.SALEP, I.SALEV), ('G', (1-I.SALEP)*(1-I.STOPA), M['alone'])): L.append(dict(k='A'+kk+'-'+r, p=pr*pm*pk, cash=c28*d28, elr=E, mus=mv*dm, sh=0, waste=0, close=0, N=ng, c=c28, tc=T(2028), at=at, kE=1, mv=mv))
                    L.append(dict(k='AC-'+r, p=pr*pm*(1-I.SALEP)*I.STOPA, cash=c28*d28, elr=E, mus=0, sh=-sh28, waste=-(1-I.KR)*(c28-I.WD28)*d28, close=-I.WD28*d28, N=ng, c=I.KR*(c28-I.WD28), tc=T(2028), at=at, kE=1, mv=0))
                continue
            C, dd, wd, N, ss, tc = (K['c27'], d27, I.WD27, n27, sh27, T(2027, 6, 30)) if m == 'B' else (c28, d28, I.WD28, ng, sh28, T(2028)); sx = ss if r != 'S' else ss*.3
            L.append(dict(k=m+'R-'+r, p=pr*pm*I.QR, cash=C*dd, elr=E, mus=0, sh=-sx, waste=-(1-I.KR)*(C-wd)*dd, close=-wd*dd, N=N, c=I.KR*(C-wd), tc=tc, at=at, kE=1, mv=0))
            L.append(dict(k=m+'K-'+r, p=pr*pm*(1-I.QR), cash=C*dd, elr=E, mus=0, sh=0, waste=-(1-I.KK)*C*dd-(1-kE)*E, close=0, N=N, c=I.KK*C, tc=tc, at=at, kE=kE, mv=0))
    for l in L:
        l['tot'] = l['cash']+l['elr']+l['mus']+l['sh']+l['waste']+l['close']; l['v'] = pps(l['tot'], l['N'], I)
        for Y in (2031, 2036): t = l['c']*(1+I.YP)**(T(Y)-l['tc'])+l['kE']*l['at'](Y)+l['mv']*(1+w)**(T(Y)-T(2028)); l['p%d' % Y] = pps(t+l['sh']*(1+w)**T(Y), l['N'], I)
    S = lambda k, c=lambda l: True: sum(l['p']*l[k] for l in L if c(l))/sum(l['p'] for l in L if c(l))
    return dict(val=S('v'), p5=S('p2031'), p10=S('p2036'), L=L, e=e, K=K, M=M, S=S, rp=rp, ng=ng, n27=n27)
def allc(ch=None, key='val', zone=0):
    I = fresh()
    if ch: ch(I)
    o = [case(i, I, zone)[key] for i in range(3)]; return o+[sum(p*v for p, v in zip(I.SCAL['prob'], o))]
def rng(ch=None):
    """The start-buying range, by the same rule as the BuyZone tab."""
    o0, o1, o2, p5 = allc(ch)[3], allc(ch, zone=1)[3], allc(ch, zone=2)[3], allc(ch, 'p5')[3]; top = min(o2, p5/1.07**T(2031)); mid = min(o0, top); return dict(low=min(o1, top*.75), mid=mid, top=top, mlow=o1*.75, mmid=o0*.75, v=o0, o1=o1, o2=o2, p5=p5)
def setv(**kw):
    def f(I):
        for k, v in kw.items():
            if k in I.SCAL: I.SCAL[k] = v if isinstance(v, list) else [v]*3
            else: assert hasattr(I, k) or k == 'EDZ', k; setattr(I, k, v)
    return f
def mul(k, x, cap=None):
    def f(I):
        g = lambda v: min(cap, v*x) if cap else v*x
        if k in I.SCAL: I.SCAL[k] = [g(v) for v in I.SCAL[k]]
        else:
            v = getattr(I, k); setattr(I, k, {a: b*x for a, b in v.items()} if isinstance(v, dict) else [b*x for b in v] if isinstance(v, list) else g(v))
    return f
def both(*fs):
    def f(I): [g(I) for g in fs]
    return f
def tiers(d):
    def f(I): I.TIERS = [(w, r+d) for w, r in I.TIERS]
    return f
def shift(n, ks=('L2', 'L1', 'LM')):
    def f(I):
        for k in ks: I.SCAL[k] = [v+n for v in I.SCAL[k]]
    return f
def bull(x):
    def f(I): p = I.SCAL['prob']; r = (1-x)/(p[0]+p[1]); I.SCAL['prob'] = [p[0]*r, p[1]*r, x]
    return f
def rate11(I): I.YLD_D = .11
def burn(q):
    """Research to 2028 set so that cash use, net of interest, averages q a quarter from today's plan."""
    def f(I):
        a, b = dict(I0.RND), dict(I0.RND); goal = I0.CASH0-sum(I0.BUYB.values())-9*q
        def left(x): I.RND = {2026: a[2026], 2027: a[2027]*x, 2028: a[2028]*x}; return cash(I)['c28']
        x = solve(left, goal, .3, 2.2); left(x)
    return f
def today(I):
    """Cash on the day of the price: the fourth quarter's spending so far, interest and buybacks taken out."""
    return I.CASH0*(1+I.YLD/4*I.QGONE)-(I.RND[2026]+I.GNA[2026])*I.QGONE-I.BUYB[0]*I.QGONE
def solve(fn, goal, lo, hi):
    """Where a rising or falling function meets the goal, or None."""
    a, b = fn(lo), fn(hi)
    if (a-goal)*(b-goal) > 0: return None
    up = b > a
    for _ in range(40):
        m = (lo+hi)/2; lo, hi = (m, hi) if (fn(m) < goal) == up else (lo, m)
    return (lo+hi)/2
TIES = dict(share=['share'], trials=['ren', 'p1w', 'p1l', 'pmw', 'pml'], price=['usp', 'exp_'], copies=['keep'], dates=['L2', 'L1', 'LM', 'ramp'])
MID = dict(drug=['share', 'ren', 'p1w', 'p1l', 'pmw', 'pml', 'keep'], price=['usp', 'exp_'], dates=['L2', 'L1', 'LM', 'ramp'])   # tied by how good the drug is; price and dates apart
def strict(TIES=TIES):
    """The stricter test (shared/strict/README.md): inputs that nothing ties together are drawn apart, each with the odds of the whole cases."""
    g = list(TIES.values()); used = set(sum(g, [])); assert not [k for k, v in I0.SCAL.items() if k != 'prob' and len(set(v)) > 1 and k not in used]
    if TIES is not MID: assert len(TIES) == 5
    o = [0]*4; same = [0]*3
    for mix in itertools.product(range(3), repeat=len(g)):
        pr = 1; I = fresh()
        for ks, c in zip(g, mix):
            pr *= I0.SCAL['prob'][c]
            for k in ks: I.SCAL[k] = [I0.SCAL[k][c]]*3
        rs = [case(1, I, z) for z in range(3)]
        for z in range(3): o[z] += pr*rs[z]['val']
        o[3] += pr*rs[0]['p5']
        if len(set(mix)) == 1: same[mix[0]] = rs[0]['val']
    assert all(abs(a-b) < 1e-9 for a, b in zip(same, allc()[:3])); top = min(o[2], o[3]/1.07**T(2031)); lo = min(o[1], .75*top); more = .75*o[1] if .75*o[1] < lo else .75*lo
    return dict(weighted=o[0], low=lo, top=top, mlow=more, p5=o[3])
def main():
    P = I0.PRICE; pr = I0.SCAL['prob']; rows = [('base', 'As modelled', allc())]
    CH = {}
    def run(k, lab, ch): rows.append((k, lab, allc(ch))); CH[k] = ch
    R = run
    R('qr0', 'After a failure the board never returns the cash', setv(QR=0)); R('qr1', 'After a failure the board always returns the cash', setv(QR=1)); R('kk0', 'Money kept and spent is worth nothing', setv(KK=0)); R('kk2', 'Money kept is worth 20 cents on the dollar', setv(KK=.2)); R('burn', 'Never returns the cash, and what it spends is worth nothing', setv(QR=0, KK=0, LEAK=1)); R('rec', "Holders get 48% of the cash whatever the board does, the average of the 12 companies", setv(QR=0, KK=.48))
    R('spend', 'Spending 20% higher to 2028', both(mul('RND', 1.2), mul('GNA', 1.2))); R('m0', 'First muscle data bad for certain', setv(PM1=0)); R('m1', 'First muscle data good for certain', setv(PM1=1)); R('m2', 'First and one-year muscle data good for certain', setv(PM1=1, PM2=1)); R('mx', 'Every muscle trial works for certain', setv(PM1=1, PM2=1, PM3=1, PMA=1)); R('nosale', 'No buyer after good one-year data', setv(SALEP=0)); R('msale', 'A buyer is certain after good one-year data', setv(SALEP=1))
    R('win', 'RENEW works for certain', setv(ren=1-I0.QS, )); R('lose', 'RENEW fails for certain', setv(ren=0)); R('allw', 'All three blood trials work and are approved for certain', setv(ren=1-I0.QS, p1w=1, pmw=1, pa=1, tkw=1)); R('bio', 'Published odds for RENEW and approval: 76.8% and 93.1%', setv(ren=.768, pa=.931)); R('mf0', 'The myelofibrosis trial fails for certain', setv(pmw=0, pml=0)); R('one0', 'The first-line trial fails for certain', setv(p1w=0, p1l=0))
    R('qs0', 'No shared harm', setv(QS=0)); R('qs15', 'A 15% chance of one harm that ends both drugs', both(setv(QS=.15), lambda I: I.SCAL.update(ren=[v*(.85/.95) for v in I.SCAL['ren']]))); R('tk', 'Takeda leaves for certain', setv(tkw=0, tkl=0)); R('tk7', 'Takeda goes on only 70% of the time after a win', setv(tkw=.70))
    R('sh5', 'Half the share of the market', mul('share', .5)); R('sh15', 'Half as much share again', mul('share', 1.5)); R('px', 'US and foreign prices 25% lower', both(mul('usp', .75), mul('exp_', .75))); R('late', 'Every launch a year later', shift(1)); R('cp31', 'Copies arrive in 2031', setv(cy=2031)); R('cpno', 'No copies of Reblozyl', setv(keep=1)); R('cp25', 'Only a quarter of sales survive copies', setv(keep=.25)); R('t-2', 'Royalty rates two points lower', tiers(-.02)); R('t+2', 'Royalty rates two points higher', tiers(.02)); R('nosm', 'No sales payments ever', lambda I: setattr(I, 'SM', [(1e9, 0)])); R('noapp', 'Half the approval and launch money', setv(APP=140.0))
    R('qr27', 'The board pays out as often as the record: 27%', setv(QR=.27)); R('qr40', 'The board pays out 40% of the time, as before the second review', setv(QR=.40)); R('qr55', 'The board pays out 55% of the time', setv(QR=.55)); R('sta0', 'After two good results Keros always goes on alone, if no buyer comes', setv(STOPA=0)); R('sta1', 'After two good results the board always stops or finds a partner, if no buyer comes', setv(STOPA=1)); R('co', "Spending at the middle of the company's three statements: $29.7m a quarter", burn(29.65)); R('q3', 'Spending at the pace of the third quarter of 2026: $20.8m a quarter', burn(20.8)); R('wd40', 'Closing costs $40m in 2027 and $30m in 2028', setv(WD27=40., WD28=30.)); R('wd65', 'Closing costs $65m in 2027 and $50m in 2028', setv(WD27=65., WD28=50.)); R('nol2', 'Only $200m of tax losses can be used', setv(nol0=200)); R('el9', 'Elritercept cut at 9%, all else as used', setv(EDZ=-.02)); R('lst', 'Odds straight from the list: 50%, 25%, 25%', setv(prob=[.50, .25, .25])); R('odr', 'Odds of the draft: 43%, 37%, 20%', setv(prob=[.43, .37, .20]))
    R('mg1', 'The hospital is owed its share for certain', setv(MG_P=1)); R('mg0', 'The hospital is owed nothing', setv(MG_P=0)); R('cn0', 'Nothing from China', setv(CHINA={}))
    R('j1', 'New shares sold at $10.52: no jump on good data', setv(JUMP=1.0)); R('pl0', 'The rival pill fails for certain', setv(PILLP=0)); R('pl1', 'The rival pill is approved for certain and takes 14%', setv(PILLP=1)); R('pl3', 'The rival pill is approved for certain and takes 33%', setv(PILLP=1, PILLS=.33)); R('ft0', 'No foreign tax', setv(FTAX=0)); R('ra2', 'Three times as many new shares: $135m', setv(RAISE=135.0)); R('ra0', 'No new shares in 2027', setv(RAISE=0.0)); R('st4', 'Staff get 4% a year', setv(STAFF=.04)); R('r11', 'Everything cut at 11%, cash too', rate11); R('nobull', 'No bull case', bull(0))
    R('hard', 'Hard test: board never returns cash, a kept dollar is worth 20 cents, half the share, no sales payments', both(setv(QR=0, KK=.2), mul('share', .5), lambda I: setattr(I, 'SM', [(1e9, 0)])))
    z = rng(); fl = {}
    # signal lines: buy more below the bottom of the start range, start buying to the top, watch to 1.25 times the top
    def edge(f, lo, hi): return [solve(lambda x: rng(f(x))['low'], P, lo, hi), solve(lambda x: rng(f(x))['top'], P, lo, hi), solve(lambda x: rng(f(x))['top'], P/1.25, lo, hi)]
    for k, lab, f, lo, hi, now, sure in (('bull', 'Odds of the bull case', bull, 0, 1, I0.SCAL['prob'][2], 1), ('ren', 'Odds that RENEW works, times mine', lambda x: mul('ren', x, 1-I0.QS), 0, 1.3, 1, 1.3), ('share', "Elritercept's share of the market, times mine", lambda x: mul('share', x), 0, 2.5, 1, None), ('qr', 'Chance the board returns the cash after a failure', lambda x: setv(QR=x), 0, 1, I0.QR, 1), ('kk', 'What a dollar kept is worth', lambda x: setv(KK=x), 0, 1, .40, 1), ('m1', 'Chance the first muscle data are good', lambda x: setv(PM1=x), 0, 1, .60, 1), ('m2', 'Chance the one-year muscle data are good', lambda x: setv(PM2=x), 0, 1, .35, 1), ('sale', 'Chance of a buyer after good one-year data', lambda x: setv(SALEP=x), 0, 1, .25, 1), ('sta', 'Chance the board stops after two good results, with no buyer', lambda x: setv(STOPA=x), 0, 1, I0.STOPA, 1), ('spend', 'Spending to 2028, times mine', lambda x: both(mul('RND', x), mul('GNA', x)), .3, 2.2, 1, None), ('nol', 'Tax losses that can be used, $m', lambda x: setv(nol0=x), 0, 800, 400, None), ('pil', 'Share of MDS patients a rival pill takes, its odds counted', lambda x: setv(PILLP=1, PILLS=x), 0, 1, I0.PILLP*I0.PILLS, None), ('mgp', 'Chance the Boston hospital is owed a share', lambda x: setv(MG_P=x), 0, 1, I0.MG_P, 1), ('tk', 'Chance Takeda goes on after a win', lambda x: setv(tkw=x), 0, 1, .95, 1)):
        fl[k] = [lab, now, *edge(f, lo, hi), rng(f(sure))['top'] if sure else None, rng(f(sure))['low'] if sure else None]
    need = {k: solve(lambda x: allc(f(x))[3], P, lo, hi) for k, f, lo, hi in (('em', lambda x: (lambda I: setattr(I, 'EM', x)), 0, 2), ('bull', bull, 0, 1), ('ren', lambda x: mul('ren', x, 1-I0.QS), 0, 1.2), ('share', lambda x: mul('share', x), 0, 2), ('kr', lambda x: both(setv(QR=0, KK=x)), 0, 1))}; need['renp'] = need['ren'] and need['ren']*sum(a*b for a, b in zip(pr, I0.SCAL['ren']))
    # ---- tables by result, with the case odds moved by what was learned
    cs = [case(i) for i in range(3)]; cz = [[case(i, I0, k) for i in range(3)] for k in range(3)]
    def cond(sel, key='v', cc=cs):
        a = sum(q*sum(l['p']*l[key] for l in c['L'] if sel(l)) for q, c in zip(pr, cc)); b = sum(q*sum(l['p'] for l in c['L'] if sel(l)) for q, c in zip(pr, cc)); return a/b, b
    def zz(sel, t):
        """My range on the day a result is out, t years from now: same rule as today."""
        up = lambda k: (1+.11+I0.ZONE[k])**t; v = [cond(sel, 'v', cz[k])[0]*up(k) for k in range(3)]; p5 = cond(sel, 'p2031')[0]; top = min(v[2], p5/1.07**(T(2031)-t)); return dict(low=min(v[1], .75*top), top=top, mid=min(v[0], top), p=cond(sel)[1])
    B, G = (lambda l: l['k'][0] == 'B'), (lambda l: l['k'][0] in 'FA'); W, X = (lambda l: l['k'][-1] == 'W'), (lambda l: l['k'][-1] != 'W'); t1, t2 = T(2027, 6, 30), T(2028)
    ev = dict(bad=zz(B, t1), badR=zz(lambda l: l['k'].startswith('BR'), t1), badK=zz(lambda l: l['k'].startswith('BK'), t1), good=zz(G, t1), win=zz(W, t2), lose=zz(X, t2))
    grid = {f'{m}{r}': cond(lambda l, m=m, r=r: l['k'].startswith(m) and (l['k'][-1] == 'W') == (r == 'W')) for m in ('BR', 'BK', 'FR', 'FK', 'AS', 'AC', 'AG') for r in 'WL'}
    out = sorted((q*l['p'], l['v'], l['k'], n) for q, c, n in zip(pr, cs, CASES) for l in c['L']); s_ = sorted(out, key=lambda x: x[1]); ch = lambda f: sum(a for a, v, *_ in out if f(v)); cum = 0
    for a, v, *_ in s_:
        cum += a
        if cum >= .5: med = v; break
    dist = dict(half=ch(lambda v: v < P/2), below=ch(lambda v: v < P), dbl=ch(lambda v: v > 2*P), med=med)
    dist['by'] = {n: sum(l['p'] for l in c['L'] if l['v'] < P/2) for n, c in zip(CASES, cs)}
    # ---- from cash today to value, dollars a share
    I = I0; n0 = I.BASIC+I.RSU; br = {k: sum(q*sum(l['p']*l[k]/(l['N']+I.RSU) for l in c['L']) for q, c in zip(pr, cs)) for k in ('cash', 'elr', 'mus', 'sh', 'waste', 'close')}; br['c0'] = I.CASH0/n0; br['spent'] = br['cash']-br['c0']; br['opt'] = rows[0][2][3]-sum(br[k] for k in ('cash', 'elr', 'mus', 'sh', 'waste', 'close'))
    # ---- what stopping the muscle drug today would be worth, same board, or a board that hands all of it back
    nb = I.BASIC-sum(I.BUYB.values())/I.BUYPX; stop = {}
    for tag, qr, kr in (('same', I.QR, I.KR), ('all', 1, I.KR)):
        t = 0
        for q, c in zip(pr, cs):
            e = c['e']; EE = (1-I.QS)*(e['ren']*e['E']['W']+(1-e['ren'])*e['E']['L']); cc = today(I)-(sum(I.BUYB.values())-I.BUYB[0]*I.QGONE); sh = sum(I.SHELL*1.11**-(k+.5) for k in range(I.SHELLN)); kE = 1-I.LEAK*(1-I.KK)
            t += q*(qr*pps(kr*(cc-I.WD27)+EE-sh, nb, I)+(1-qr)*pps(I.KK*cc+kE*EE, nb, I))
        stop[tag] = t
    J = dict(price=P, runs=rows, flip=fl, zone=z, ev=ev, grid=grid, dist=dist, br=br, stop=stop, need=need, strict=strict(), mid=strict(MID), rg={k: [(z_ := rng(CH[k]))['low'], z_['top']] for k in ('qr0', 'qr27', 'qr40', 'qr55', 'pl0', 'pl1', 'pl3', 'st4', 'q3', 'co', 'spend', 'el9', 'nol2', 'odr', 'lst', 'wd40', 'sta0', 'sta1', 'sh15', 'win', 'lose', 'mg1', 'nobull')}, today=dict(cash=today(I0), ps=(today(I0)/(I0.BASIC-I0.BUYB[0]*I0.QGONE/I0.BUYPX+I0.RSU))), out=[(a, v, k, n) for a, v, k, n in s_], pre=dict(rp=cs[1]['rp']),
        chk={k: [c[k] for c in cs] for k in ('val', 'p5', 'p10')}, EW=[c['e']['E']['W'] for c in cs], EL=[c['e']['E']['L'] for c in cs], mus={k: v for k, v in cs[1]['M'].items() if k != 'rows'}, c27=cs[1]['K']['c27'], c28=cs[1]['K']['c28'])
    (HERE/'data/processed/reruns.json').write_text(json.dumps(J, indent=1)); return J
if __name__ == '__main__':
    J = main()
    for k, l, v in J['runs']: print(k.ljust(7), [round(x, 2) for x in v], l)
    for k in ('zone', 'dist', 'need', 'br', 'stop', 'strict', 'mid', 'today', 'rg', 'mus', 'ev', 'grid', 'c27', 'c28', 'EW', 'EL', 'chk'): print(k, J[k])
    for k, v in J['flip'].items(): print(k, [x if isinstance(x, str) or x is None else round(x, 3) for x in v])
