"""Second calculation of the RNAC value in plain Python, separate from the workbook formulas. Also runs the what-if tests and writes data/processed/reruns.json.
Quarter by quarter from Q4 26 (quarter 0) to Q4 36 (quarter 40). Until a year of sales shows which case it is, every case spends the same budget and sells shares at one price."""
import copy, datetime as dt, itertools, json, math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import inputs as I
CASES = I.CASES; VAL = dt.date(2026, 12, 24); NQ = 41; Q = range(NQ)
T = lambda y, m=12, d=31: (dt.date(y, m, d)-VAL).days/365
yr = lambda q: 0 if q == 0 else 1+(q-1)//4
def endq(q):
    if q == 0: return T(2026)
    y, k = 2026+yr(q), (q-1) % 4; return T(y, (3, 6, 9, 12)[k], (31, 30, 30, 31)[k])
MID = lambda q: .5*(endq(q)+(endq(q-1) if q else 0))
def fade(np_, w, g, ro, d, n=10):
    s = 0
    for k in range(1, n+1): s += np_*math.exp(k*math.log(1+g)+d*(k-k*(k+1)/(2*(n+1))))*(1-(math.exp(math.log(1+g)+d*(1-k/(n+1)))-1)/ro)/(1+w)**(k-.5)
    return s+np_*math.exp(n*math.log(1+g)+d*n/2)*(1+g)*(1-g/ro)/(w-g)/(1+w)**(n-.5)
def opt(v, N): return v*N/(N+sum(a*(1-c/v) for a, c in I.OPTS if v > c)) if v > 0 else 0
def case(n, ser=I.SERIES, sca=I.SCAL, P1=None, P2=None, dr=0, free=False, mix=None, refi=False, world=None):
    """One case. world: what all cases together decide while nobody knows the case (price of new shares, an early buyer's price). None: worked out here from the three cases."""
    i = CASES.index(n); mix = mix or {}; s = {k: v[mix.get(k, i)] for k, v in sca.items()}; S = {k: v[CASES[mix.get(k, i)]] for k, v in ser.items()}; B = ser; w = s['wacc']+dr; N0 = I.N0
    p1 = s['work']*s['passw']*s['both']+(1-s['work'])*.025 if P1 is None else P1; p2 = s['p2'] if P2 is None else P2; L = s['L']; K = min(NQ-2, L-1+s['know']); D = T(2027, 6, 30)
    def fl(k, q):       # spending: the base budget for everyone until quarter K, then the case's own, cut where sales disappoint
        z = B[k]['Base'] if q <= K else S[k]; c = 1-s['cut'] if q > K and k in ('rd_s', 'rd_b', 'ga_s', 'sl_s') else 1
        return c*(z[0] if q == 0 else ({'rd_s': I.RQ, 'ga_s': I.GQ, 'sl_s': 0, 'capex': I.XQ, 'rd_b': 0}[k] if q == 1 else z[1]/3 if q < 5 else z[yr(q)]/4))
    yb = lambda k, q: (B[k]['Base'] if q <= K else S[k])[yr(q)]/(4 if q else 1)
    # ---- courses and sales
    new, st, comp, a, mk = [], [], [], [], []
    for q in Q:
        y = yr(q); rm = min(1, max(0, (q-L+1)/s['ramp'])); new.append(S['starts'][y]/4*s['peak']*rm*S['riv'][y]); comp.append(new[q]*(1-s['fail_c'])+(s['rep']*comp[q-I.LAG] if q >= I.LAG else 0)); st.append(comp[q]/(1-s['fail_c']))
        a.append(comp[q]*S['px'][y]*(1+s['lic'])); mk.append(st[q]*S['vc'][y]+(S['fixc'][y]/4 if q >= L else 0)+s['roy']*a[q])
    # ---- after a win, alone, drug approved
    C, ar, iv, ap, nol, bal, W = I.C0, I.AR0, 0, I.AP0, s['nol0'], I.LN['p'], []
    for q in Q:
        y = yr(q); np_ = s['p_np']*S['np_s'][y]/(4 if q else 1); sale = a[q]+np_; cost = mk[q]+np_*(s['cg_n']+s['vs_n'])+fl('rd_s', q)+fl('ga_s', q)+fl('sl_s', q); eb = sale-cost; sb = yb('sbc', q); dep = yb('dep', q); ii = C*s['y_c']/4
        ki = bal*I.LN['rate']/4; kp = 0
        if bal > 0 and q >= 9:
            if sale < I.LN['floor'] and not refi: kp, ki = bal, ki+I.LN['fee']+s['prep']*bal
            elif q in I.SCHED: x = I.SCHED[q]*I.LN['p']/(I.LN['p']+I.LN['fee']); kp, ki = min(bal, x), ki+I.SCHED[q]-x
        pbt = eb-sb-dep+ii-ki; use = min(nol, s['nol_l']*max(0, pbt)); nol += max(0, -pbt)-use; tax = s['tax']*(max(0, pbt)-use); x = (s['ar']*sale*4, s['inv']*sale*4, s['ap']*cost*4); dn = x[0]+x[1]-x[2]-(ar+iv-ap); ar, iv, ap = x
        op = eb-tax-dn-fl('capex', q); pl = s['plan'] if q == 2 else s['plan2'] if q == 5 else 0; fc = op+ii-ki-kp; ex = 0 if q < 2 else max(0, s['minc']-(C+fc+pl)); C += fc+pl+ex; bal -= kp
        W.append(dict(sale=sale, np=np_, cost=cost, eb=eb, sb=sb, ii=ii, ki=ki, kp=kp, pbt=pbt, tax=tax, op=op, r=pl+ex, ex=ex, C=C, bal=bal, wc=ar+.5*iv-ap, use=use))
    pv = [(W[q]['op']-I.SBCV[yr(q)]*W[q]['sb']-W[q]['ki']-W[q]['kp'])/(1+w)**MID(q) for q in Q]; f1, f2 = (0, 0) if free else (s['disc'], s['disc2']); fx = [f2/(1-f2)*W[q]['ex']/(1+w)**endq(q) for q in Q]
    an = lambda v, y: sum(v[q] for q in Q if yr(q) == y); z, z9 = an([x['sale'] for x in W], 10), an([x['sale'] for x in W], 9); lg = lambda z, z9: math.log(1+min(.2, max(s['tg'], z/z9-1 if z9 > 0 else 0)))-math.log(1+s['tg'])
    tv1, tv2 = fade(z*s['tm_s']*(1-s['tax']), w, s['tg'], s['ronic'], lg(z, z9)), s['ms_s']*z; owe = lambda q: W[q]['bal']*(1+s['prep'])+(I.LN['fee'] if W[q]['bal'] else 0); dk = (1+w)**endq(K)
    # ---- what the drug is worth to a buyer, at quarter K (the case is known) and on 30 June 2027 (nobody knows it). A buyer too stops at K if it does not pay
    ef = lambda q: a[q]-mk[q]-fl('sl_s', q)-fl('rd_b', q)-s['b_ga']*fl('ga_s', q); wb = [(s['ar']+s['inv'])*a[q]*4-s['ap']*4*(a[q]-ef(q)) if q > 2 else 0 for q in Q]
    bf = [0 if q < 3 else (ef(q)-s['tax']*(ef(q)-yb('dep', q))-(wb[q]-wb[q-1])-fl('capex', q))/(1+w)**MID(q) for q in Q]; az10, az9 = an(a, 10), an(a, 9); tb = .5*(fade(az10*s['tm_b']*(1-s['tax']), w, s['tg'], s['ronic'], lg(az10, az9))+s['ms_s']*az10)/(1+w)**T(2036)
    dvk = (sum(bf[K+1:])+tb)*dk; dv = (sum(bf[:K+1])+max(0, dvk)/dk)*(1+w)**D; wkp = s.get('wk_fix') or min(s['b_hi'], max(s['b_lo'], s['b_w']*dvk))
    # ---- alone: what all the shares together get, worth today, new money included
    G1, G2 = s['plan']/(1+w)**endq(2), s['plan2']/(1+w)**endq(5); G = G1+G2; pre = I.C0+sum(pv[:K+1])-sum(fx[:K+1])+G
    go = pre+sum(pv[K+1:])-sum(fx[K+1:])+.5*(tv1+tv2)/(1+w)**T(2036); wk = max(0, pre+(wkp-owe(K))/dk); cw = max(0, pre+(W[K]['wc']-owe(K)-s['wu_c']+s['wu_a'])/dk); poor = s['q_wk']*wk+(1-s['q_wk'])*cw; best = max(go, poor)
    k = L-1; ref = max(0, I.C0+sum(pv[:L])-sum(fx[:L])+G+(W[k]['wc']-owe(k)-s['wu_c']+s['wu_a'])/(1+w)**endq(k)); pay = p2*best+(1-p2)*ref
    # ---- after a failure: the loan is paid back, the company closes or sells its shell by the end of 2027
    F, C = [], I.C0
    for q in Q:
        if q < 2: F.append(dict(W[q], short=0)); C = W[q]['C']; continue
        cl = s['wu_c']*{2: .5, 3: .25, 4: .25}.get(q, 0); got = s['wu_a'] if q == 4 else 0; dn = s['ap']*W[1]['cost']*4 if q == 4 else 0; ii = C*s['y_c']/4 if q < 5 else 0; kp = I.LN['p'] if q == 2 else 0; ki = I.LN['p']*I.LN['rate']/4+I.LN['fee']+s['prep']*I.LN['p'] if q == 2 else 0
        f = got-cl-dn+ii-kp-ki; r = max(0, -(C+f)); C += f+r; F.append(dict(cl=cl, got=got, dn=dn, ii=ii, kp=kp, ki=ki, r=r, C=C))
    # what small companies were worth 3 to 6 months after a failed final trial, against cash less loan on the day. fmx 0: the closing instead
    fx_, FT = s.get('fail_fix'), T(2027, 8, 14); clo = not s['fmx'] and not fx_
    if clo: FT = T(2027)
    left = (F[4]['C'] if clo else fx_ or s['fmx']*max(0, W[1]['C']-owe(2)))/N0; lose = left/(1+w)**FT; c2 = W[2]['C']-W[2]['r']
    o = dict(c3=W[3]['C']-W[2]['r']-W[3]['r'], wc3=W[3]['wc'], owe3=owe(3), T3=endq(3), f4=F[4]['C'], pay=pay, y7=an(a, 7), p1=p1, p2=p2, dv=dv, G1=G1, G2=G2, f1=f1, f2=f2, c2=c2, owe=owe(2), wc2=W[2]['wc'], s=s, w=w, D=D)
    if world == 'part': return o
    if world is None: world = common([(q, case(m, ser, sca, P1, P2, dr, free, None, refi, 'part')) for q, m in zip(sca['prob'], CASES)])
    N, X, buy, stop, halt = (world[k] for k in ('N', 'X', 'buy', 'stop', 'halt')); g = (1+w)**T(2030); ps = lambda v, n_: opt(max(0, v)/n_*g, n_)/g; NS, nq, sq = world['NS'], s['near_q'], world['sq']; T3 = endq(3)
    alx = stop/(1+w)**D if halt else p2*ps(best, N)+(1-p2)*ref/N                                   # no quick sale: a board without money stops if that pays more
    als = sq*world['stop3']/(1+w)**T3+(1-sq)*(p2*ps(best, NS)+(1-p2)*ref/NS)                        # quick sale near the market: the board goes on, except as often as on the list
    al = nq*als+(1-nq)*alx; v27 = s['q_to']*buy+(1-s['q_to'])*al*(1+w)**D; win = v27/(1+w)**D; val = p1*win+(1-p1)*lose
    def ptw(y):
        t = T(y); on = lambda n_: p2*(ps(go, n_)*(1+w)**t if go >= poor else poor/n_*dk*1.07**(t-endq(K)))+(1-p2)*ref/n_*(1+w)**endq(k)*1.07**(t-endq(k))
        return s['q_to']*buy*1.07**(t-D)+(1-s['q_to'])*(nq*(sq*world['stop3']*1.07**(t-T3)+(1-sq)*on(NS))+(1-nq)*(stop*1.07**(t-D) if halt else on(N)))
    ptl = lambda y: left*1.07**(T(y)-FT); pt = lambda y: p1*ptw(y)+(1-p1)*ptl(y)
    return dict(o, p5w=ptw(2031), p5l=ptl(2031), val=val, win=win, lose=lose, al=al, go=go, wk=wk, cw=cw, poor=poor, best=best, ref=ref, dvk=dvk, wkp=wkp, buy=buy, bp=world['bp'], X=X, N=N, NS=NS, als=als, alx=alx, FT=FT, stop3=world['stop3'], XS=world['XS'], M=world['M'], stop=stop, halt=halt, v27=v27, left=left, short=sum(x['r'] for x in F[2:]), c1=W[1]['C'], tv1=tv1, tv2=tv2, p5=pt(2031), p10=pt(2036), W=W, F=F, a=a, mk=mk, comp=comp, st=st, new=new, an=an, r=sum(x['r'] for x in W), K=K, pre=pre)
def common(parts):
    """The day after a win. The board, the buyers of new shares and an early buyer know the odds of the cases, not the case."""
    N0 = I.N0; tot = sum(q for q, _ in parts); pi = [q/tot for q, _ in parts]; av = lambda k: sum(p*o[k] for p, (_, o) in zip(pi, parts)); o = parts[0][1]; s, D, w = o['s'], o['D'], o['w']; g = (1+w)**D
    X = (av('pay')-o['G1']/(1-o['f1'])-o['G2']/(1-o['f2']))/N0; bw = sum(p*o['p2']*o['dv'] for p, (_, o) in zip(pi, parts)); inr = lambda f, fix: s.get(fix) or min(s['b_hi'], max(s['b_lo'], f*bw))
    bp, wp = inr(s['b_e'], 'bp_fix'), inr(s['b_w'], 'bp_fix'); wa = sum(p*x['s']['wu_a'] for p, (_, x) in zip(pi, parts)); poor = (s['q_wk']*max(0, wp+o['c2']-o['owe'])+(1-s['q_wk'])*max(0, o['c2']+o['wc2']-o['owe']-s['wu_c']+wa))/N0
    if s.get('carry'): poor += (1-s['q_wk'])*max(0, X*g-max(0, o['c2']+o['wc2']-o['owe']-s['wu_c']+wa)/N0)      # what-if: with no buyer the board goes on instead of closing
    halt = X*g <= poor and not s.get('nohalt'); stop = poor if halt else 0; N = N0 if halt else N0+(o['G1']/(1-o['f1'])+o['G2']/(1-o['f2']))/X; buy = opt(max(0, bp+o['c2']-o['owe'])/N0, N0)
    # a quick sale near the market price, sized as on the list; what is left of the plan goes at the pooled worth
    A = min(s['plan'], s['near_s']*I.PRICE*N0); M = A/(s['near_r']*I.PRICE*(1-(s['near_f'] if o['f1'] else 0))); a_ = A/(1+w)**D; R1, R2 = (o['G1']-a_)/(1-o['f1']), o['G2']/(1-o['f2']); XS = (av('pay')-R1-R2)/(N0+M); NS = N0+M+(R1+R2)/XS if XS > 0 else 1e9; n3 = o['c3']+A-o['owe3']; sq = s['stop_q'] if XS > 0 else 1      # with no worth left for new holders it cannot sell the rest, so it stops
    stop3 = (s['q_wk']*max(0, wp+n3)+(1-s['q_wk'])*max(0, n3+o['wc3']-s['wu_c']+wa))/(N0+M)
    return dict(XS=XS, NS=NS, M=M, A=A, stop3=stop3, sq=sq, X=X, N=N, bp=bp, wp=wp, poor=poor, stop=stop, buy=max(buy, poor if halt else X*g), halt=halt, bw=bw, pi=pi)
def allc(change=None, key='val', **k):
    se, sc = copy.deepcopy(I.SERIES), copy.deepcopy(I.SCAL)
    if change: change(se, sc)
    o = [case(n, se, sc, **k)[key] for n in CASES]; return o+[sum(p*v for p, v in zip(sc['prob'], o))]

# ---------------------------------------------------------------- odds of the trial
def power(p1, p0, n):
    pb = (p1+p0)/2; return .5*(1+math.erf((p1-p0-1.959964*math.sqrt(2*pb*(1-pb)/n))/math.sqrt((p1*(1-p1)+p0*(1-p0))/n)/math.sqrt(2)))
odd = lambda p0, l: p0*math.exp(l)/(1-p0+p0*math.exp(l))
GRID = [(-2.4+.6*k, math.exp(-(-2.4+.6*k)**2/2)) for k in range(9)]
def passes(pm, ps, dm, ds, n):      # average over 9 placebo rates by 9 drug rates that do not move together, the same grid as the Odds tab
    return sum(a*b*power(dm+y*ds, pm+x*ps, n) for x, a in GRID for y, b in GRID)/sum(a for _, a in GRID)**2
def linked(pm, ps, lm, ls, n):      # the other way: the gap on the log-odds scale is fixed, so the drug group moves with placebo
    return sum(a*b*power(odd(pm+x*ps, lm+y*ls), pm+x*ps, n) for x, a in GRID for y, b in GRID)/sum(a for _, a in GRID)**2
sc0 = lambda k: I.SCAL[k][1]
def shows(pm=None, dm=None, n=None):        # chance the trial shows a drug that works: halfway between the two ways. The six rival trials cannot tell which is right
    pm, dm = sc0('pbo') if pm is None else pm, sc0('drg') if dm is None else dm; f = lambda N: .5*passes(pm, sc0('pbo_sd'), dm, sc0('drg_sd'), N)+.5*linked(pm, sc0('pbo_sd'), sc0('eff'), sc0('eff_sd'), N); return f(n) if n else f(51)*2/3+f(64)/3
two = lambda f, *a: f(*a, 51)*2/3+f(*a, 64)/3
def exact(p1, p0, n):               # chance of a p-value under 5% in a chi-squared test without correction, counted patient by patient
    B = lambda p: [math.comb(n, k)*p**k*(1-p)**(n-k) for k in range(n+1)]; a, b = B(p1), B(p0); t = 0
    for i in range(n+1):
        for j in range(i): pb = (i+j)/2/n; t += a[i]*b[j]*((i-j)/n/math.sqrt(2*pb*(1-pb)/n) > 1.959964)
    return t
# ---------------------------------------------------------------- ranges: my discount rate, two points more, two points less
F_ = I.FRONT; FP = F_['rev']*F_['margin']*F_['mult']/F_['shares']; W0 = I.SCAL['wacc'][1]; FPV = FP/(1+W0)**12; Y5 = T(2031); PRICE = I.PRICE; TD = T(2027, 3, 31); RT = (I.ZL, 0, I.ZH)
TIES = [('px',), ('rep',), ('fail_c',), ('p_np',)]      # strict test: drawn apart from patients, launch date and costs, and from each other
def rng(f, me, t0=0):
    v = [me*FPV*(1+W0)**t0+(1-me)*f('val', m) for m in RT]; top = min(v[2], (me*FPV*(1+W0)**Y5+(1-me)*f('p5', 0))/1.07**(Y5-t0)); mid = min(v[1], top); lo = min(v[0], .75*top); return dict(start=[lo, mid, top], more=[v[0]*.75, v[1]*.75, lo], w=v[1])
def allw(change=None, me=None, **a): return rng(lambda k, m: allc(change, key=k, dr=m, **a)[3], F_['odds'] if me is None else me)
def weighted(change=None, strict=False, match=True, **a):
    """List of (weight, result at each rate, case) for whole cases or, in the strict test, for every mix. match: the odds of the patient cases are moved so that sales in the fifth full year split between the list borders as the case odds do."""
    S, C = copy.deepcopy(I.SERIES), copy.deepcopy(I.SCAL)
    if change: change(S, C)
    if not strict: return [(C['prob'][i], {m: case(n, S, C, dr=m, **a) for m in RT}, i) for i, n in enumerate(CASES)]
    mx = [(i, ix, {k: j for g, j in zip(TIES, ix) for k in g}) for i in range(3) for ix in itertools.product(range(3), repeat=len(TIES))]; w = {ix: math.prod(C['prob'][j] for j in ix) for _, ix, _ in mx}; P = list(C['prob'])
    parts = {m: [case(CASES[i], S, C, dr=m, mix=x, world='part', **a) for i, _, x in mx] for m in RT}
    if match:
        y7 = [case(n, S, C)['an'](case(n, S, C)['a'], 7) for n in CASES]; b1, b2 = math.sqrt(y7[0]*y7[1]), math.sqrt(y7[1]*y7[2]); M = [[0]*3 for _ in range(3)]
        for (i, ix, x) in mx: v = sales7(CASES[i], S, C, x); M[i][0 if v < b1 else 1 if v < b2 else 2] += w[ix]
        # sum over cases of p x M = the case odds: three equations, solved by elimination
        A = [[M[i][j] for i in range(3)]+[C['prob'][j]] for j in range(3)]
        for c in range(3):
            pr = max(range(c, 3), key=lambda r: abs(A[r][c])); A[c], A[pr] = A[pr], A[c]
            for r in range(3):
                if r != c: f = A[r][c]/A[c][c]; A[r] = [u-f*v for u, v in zip(A[r], A[c])]
        P = [A[k][3]/A[k][k] for k in range(3)]; P = [max(0, p) for p in P]; P = [p/sum(P) for p in P]; weighted.P = P; weighted.split = [sum(P[i]*M[i][j] for i in range(3)) for j in range(3)]
    q = [P[i]*w[ix] for i, ix, _ in mx]; wd = {m: common(list(zip(q, parts[m]))) for m in RT}
    return [(q[k], {m: case(CASES[i], S, C, dr=m, mix=x, world=wd[m], **a) for m in RT}, i) for k, (i, _, x) in enumerate(mx)]
def sales7(n, S, C, mix):
    o = case(n, S, C, mix=mix, world='part'); return o['y7']
def today(cs, me=None): return rng(lambda k, m: sum(q*o[m][k] for q, o, _ in cs), F_['odds'] if me is None else me)
def after(win, cs, me=None):
    """My range on 31 March 2027, just after the result. The big idea gets new odds; the cases keep theirs, because one trial decides for all of them."""
    me = F_['odds'] if me is None else me; ww = [q*(o[0]['p1'] if win else 1-o[0]['p1']) for q, o, _ in cs]; tot = sum(ww); me = me/(me+(1-me)*tot) if win else 0
    def f(k, m): return sum(w*(o[m]['win' if win else 'lose']*(1+W0+m)**TD if k == 'val' else o[m]['p5w' if win else 'p5l']) for w, (q, o, _) in zip(ww, cs))/tot
    r = rng(f, me, TD); r.update(odds=me, tot=tot, wm=f('val', 0)); return r
def setv(**kw):
    def g(S, C):
        for k, v in kw.items(): C[k] = list(v) if isinstance(v, (list, tuple)) else [v]*3
    return g
def mul(keys, x, cap=None):
    def g(S, C):
        for k in keys:
            if k in C: C[k] = [min(cap, a*x) if cap else a*x for a in C[k]]
            else: S[k] = {n: [a*x for a in v] for n, v in S[k].items()}
    return g
def both(*f): return lambda S, C: [x(S, C) for x in f]
def bull(x): b = I.SCAL['prob']; return setv(prob=[b[0]*(1-x)/(1-b[2]), b[1]*(1-x)/(1-b[2]), x])
def shift(k, d): return lambda S, C: C.__setitem__(k, [a+d for a in C[k]])
def lst(a, b, c): return setv(prob=[a/.994, b/.994, (c-.006)/.994])      # a list split, with the big idea taken out of the bull
winp = lambda x: setv(work=1, passw=x, both=1)
def grid(**k): return setv(passw=shows(**k))
def plant(S, C): S['capex']['Bull'] = I.OLD['capex']; S['dep']['Bull'] = I.OLD['dep']
_f = case('Base', world='part'); STRICT = 1.17*max(0, _f['f4']-_f['s']['wu_a'])
COST = ('rd_s', 'ga_s', 'sl_s'); O_ = I.OLD
RUNS = [('base', 'As modelled', None, {}), ('win', 'AURORA wins, for certain', None, dict(P1=1)), ('sure', 'AURORA wins and the drug is approved, for certain', None, dict(P1=1, P2=1)), ('lose', 'AURORA fails, for certain', None, dict(P1=0)),
 ('w45', 'Chance of a win 45%', winp(.45), {}), ('w60', 'Chance of a win 60%', winp(.60), {}), ('imm', 'Chance of a win 65.3%, the rate for immune diseases', winp(.653), {}), ('p37', 'Placebo rate 37%, as in the older rival trials', grid(pm=.37), {}), ('p52', 'Placebo rate 52%, as in the worst rival trial', grid(pm=.52), {}), ('p52n', 'Placebo rate 52% and the drug group stays at 68%', setv(passw=two(passes, .52, .07, .68, .07)), {}), ('d64', 'Placebo rate 45%, drug group fixed at the 64% of the mid-stage trial', setv(passw=2/3*exact(.636, .45, 51)+1/3*exact(.636, .45, 64)), {}), ('two', 'The trial must win on both scores in the May 2026 deck', setv(both=.85), {}), ('n51', 'Only 51 patients a side count', grid(n=51), {}), ('n64', 'All 128 patients count', grid(n=64), {}),
 ('k0', 'Sales are known on the day of approval', setv(know=0), {}), ('k2', 'Sales are known half a year after the first sale', setv(know=2), {}), ('k6', 'Sales are known a year and a half after the first sale', setv(know=6), {}), ('k8', 'Sales are known two years after the first sale', setv(know=8), {}),
 ('lr', "Case odds from the reviewer's list: 36, 45, 18", lst(.36, .455, .185), {}), ('ld', 'Case odds from immune, nerve and muscle drugs only: 19, 48, 33', lst(4/21, 10/21, 7/21), {}), ('lc', 'Case odds from cell and gene therapies only: 50, 45, 5', lst(.5, .444, .056), {}), ('lp', 'Case odds from all products made for each patient, large owners too: 25, 56, 19', lst(4/16, 9/16, 3/16), {}), ('ln', 'Case odds from the six of those outside cancer: 50, 50, 0', setv(prob=[.5, .5, 0]), {}),
 ('rep0', 'Nobody comes back for another course', setv(rep=0), {}), ('repl', 'Repeats 15 points lower', shift('rep', -.15), {}), ('reph', 'Repeats 15 points higher', shift('rep', .15), {}), ('dn', 'One quarter fewer patients', mul(('peak',), .75), {}), ('up', 'One quarter more patients', mul(('peak',), 1.25), {}), ('dh', 'Half the patients', mul(('peak',), .5), {}), ('pxl', 'Net price 20% lower', mul(('px',), .8), {}), ('pxh', 'Net price 20% higher', mul(('px',), 1.2), {}), ('f20', 'One in five without a full course for ever, in every case', setv(fail_c=.2), {}), ('vch', 'Cost to make 25% higher', mul(('vc', 'fixc'), 1.25), {}), ('riv', 'No later rivals', lambda S, C: S.__setitem__('riv', {n: [1]*11 for n in CASES}), {}), ('riv2', 'Later rivals take half of what is left in 2036', lambda S, C: S.__setitem__('riv', {n: [a*(1-.5*max(0, y-3)/7) for y, a in enumerate(v)] for n, v in S['riv'].items()}), {}),
 ('late', 'Launch two quarters later', lambda S, C: C.__setitem__('L', [a+2 for a in C['L']]), {}), ('cst', 'Research, overhead and selling 20% lower after a win', mul(COST, .8), {}), ('csth', 'Research, overhead and selling 20% higher after a win', mul(COST, 1.2), {}), ('cut0', 'No cost cuts in base after the first year of sales', setv(cut=0), {}), ('plant', 'The bull needs no second plant', plant, {}), ('refi', 'The lender gives up the $40M sales floor', None, dict(refi=True)), ('free', 'Selling new shares costs nothing', None, dict(free=True)), ('d35', 'New shares after the win go 35% below their worth', setv(disc=.35), {}),
 ('go', 'The board goes on after a win in every future', setv(nohalt=1, stop_q=0), {}), ('carry', 'With no cheap buyer the board goes on instead of closing', setv(carry=1), {}), ('nob', 'No early buyer', setv(q_to=0), {}), ('q20', 'An early buyer in one win of five, as before', setv(q_to=.2), {}), ('near0', 'Nobody sells new shares near the market price', setv(near_q=0), {}), ('near1', 'It always sells new shares near the market price after a win', setv(near_q=1), {}), ('n95', 'Quick sale as at companies worth $100M to $400M: 10 of 22, at 0.95 of the price, 44% of market value', setv(near_q=10/22, near_r=.95, near_s=.44), {}), ('n150', 'If it sells near the market price, it sells all $150M there', setv(near_s=9), {}), ('sq0', 'A board with new money never stops', setv(stop_q=0), {}), ('sq1', 'A board stops and sells even after raising money', setv(stop_q=1), {}), ('fap', 'After a failure $35.3M, the average of the 13 with much debt or little cash', setv(fail_fix=35.3), {}), ('fst', 'After a failure 1.17 times what is left after the loan, all bills and all closing costs', setv(fail_fix=STRICT), {}), ('fcl', 'After a failure the company closes and pays out what is left, as before', setv(fmx=0), {}), ('buy', 'A buyer always comes after a win and pays the average worth', setv(q_to=1), {}), ('b20', 'A buyer always comes after a win and pays $2,000M, as UCB paid for Candid', setv(q_to=1, bp_fix=2000), {}), ('b02', 'A buyer always comes after a win and pays $196M, what the market pays for Kyverna', setv(q_to=1, bp_fix=196), {}), ('np0', 'Next uses never sell', setv(p_np=0), {}), ('wu0', 'Closing costs nothing', setv(wu_c=0), {}), ('r9', 'Discount rate 9%', setv(wacc=.09), {}), ('r13', 'Discount rate 13%', setv(wacc=.13), {})]
def solve(f, target, lo, hi):
    if f(hi) < target or f(lo) > target: return None
    for _ in range(40):
        m = (lo+hi)/2
        if f(m) < target: lo = m
        else: hi = m
    return (lo+hi)/2
if __name__ == '__main__':
    out = {'price': PRICE, 'runs': [[k, lab, [round(x, 4) for x in allc(c, **a)]] for k, lab, c, a in RUNS]}; cs = weighted(); h = today(cs); out['headline'] = h; out['w'] = h['w']
    aw, af = after(True, cs), after(False, cs); out['after_win'], out['after_fail'] = aw, af; out['pwin'] = aw['tot']; me = F_['odds']; out['pwin_all'] = me+(1-me)*aw['tot']; o_ = cs[0][1][0]; out['papp'] = o_['p1']*o_['p2']
    w_, l_ = (aw['wm']/(1+W0)**TD, af['wm']/(1+W0)**TD); assert abs(aw['tot']*w_+(1-aw['tot'])*l_-allc()[3]) < 1e-9; out['need_p'] = (PRICE-l_)/(w_-l_); wi = (me*FPV+(1-me)*aw['tot']*w_)/out['pwin_all']; out['need_p_idea'] = (PRICE-l_)/(wi-l_); out['win_now_idea'], out['win_now'], out['lose_now'] = wi, w_, l_
    out['noidea'] = today(cs, me=0); st = weighted(strict=True); out['strict_P'], out['strict_split'] = weighted.P, weighted.split; out['strict'] = today(st); out['strict_win'], out['strict_fail'] = after(True, st), after(False, st); out['noidea_strict'] = today(st, me=0)
    s2 = weighted(strict=True, match=False); out['loose'], out['noidea_loose'] = today(s2), today(s2, me=0)
    out['after_win_ni'], out['strict_win_ni'] = after(True, cs, me=0), after(True, st, me=0); out['known'] = {n: case(n, world=common([(1, case(n, world='part'))]))['win'] for n in CASES}
    # the worth of each case after a win on 31 March 2027, for the spread after a failure and a win
    dn_ = (1+W0)**(cs[0][1][0]['FT']-TD); out['lose_span'] = [STRICT/I.N0/dn_, cs[0][1][0]['left']/dn_, 35.3/I.N0/dn_]; out['win_span'] = [o[0]['win']*(1+W0)**TD for _, o, _ in cs]
    fl = {}
    for k, lab, f, lo, hi, now in (('bull', 'Odds of the bull case', bull, .0, .8, I.SCAL['prob'][2]), ('P', 'Chance that AURORA wins', winp, .05, .98, aw['tot']), ('rep', 'Repeat courses, times mine', lambda x: mul(('rep',), x, .85), .0, 3, 1), ('peak', 'Patients, times mine', lambda x: mul(('peak',), x), .1, 4, 1), ('px', 'Net price of a course, times mine', lambda x: mul(('px',), x), .3, 4, 1), ('q', 'Research, overhead and selling after a win, times mine', lambda x: mul(COST, 1/x), .3, 4, 1)):
        z = [solve(lambda x: allw(f(x))[a][2], b, lo, hi) for a, b in (('start', PRICE/1.25), ('start', PRICE), ('more', PRICE))]; fl[k] = dict(label=lab, now=now, z=[1/x if k == 'q' and x else x for x in z])
    fl['idea'] = dict(label='Odds of the big idea', now=me, z=[solve(lambda x: today(cs, me=x)[a][2], b, 0, .3) for a, b in (('start', PRICE/1.25), ('start', PRICE), ('more', PRICE))]); out['flips'] = fl
    R2 = I.R2; new = [('fail', 'After a failure: what the 48 failed companies were worth, not a closing', dict(fmx=0)), ('near', 'A quick sale near the market price in 25 wins of 51, after which the board goes on', dict(near_q=0)), ('q_to', 'An early buyer in 3 wins of 59, not one of five', dict(q_to=R2['q_to']))]
    row = lambda lab, f: dict(label=lab, w=(r := allw(f))['w'], top=r['start'][2], low=r['start'][0], w0=allc(f)[3], win=allc(f, 'win')[3], lose=allc(f, 'lose')[3])
    out['undo'] = {'r2': row('Before the third round', setv(**R2)), **{k: row('Only this: '+lab, setv(**{a: v for a, v in R2.items() if a not in d})) for k, lab, d in new}, 'now': row('All three together, as modelled', None)}
    sg = lambda r: 'Too dear' if PRICE > 1.25*r['start'][2] else 'Watch' if PRICE > r['start'][2] else 'Start buying' if PRICE > r['start'][0] else 'Buy more'
    out['tops'] = {k: (lambda r, z: [r['start'][0], r['start'][2], sg(r), sg(z)])(allw(c, **x), allw(c, me=0, **x)) for k, _, c, x in RUNS if 'P1' not in x}
    out['pw'] = [[p0, exact(.636, p0, 51), exact(.636, p0, 64), exact(.68, p0, 51), exact(.68, p0, 64), exact(odd(p0, 1.08), p0, 51)] for p0 in (.25, .31, .37, .44, .48, .52, .60)]; out['gridp'] = two(passes, sc0('pbo'), sc0('pbo_sd'), sc0('drg'), sc0('drg_sd')); out['gridl'] = two(linked, sc0('pbo'), sc0('pbo_sd'), sc0('eff'), sc0('eff_sd')); out['grid'] = shows()
    # every ending, worth today
    ends = [(me, FPV, 'big idea')]; d = (1+W0)**T(2027, 6, 30); wd = common([(q, case(n, world='part')) for q, n in zip(I.SCAL['prob'], CASES)]); g = (1+W0)**T(2030)
    for i, n in enumerate(CASES):
        o = case(n); s = o['s']; q = (1-me)*s['prob']; r = q*o['p1']*(1-s['q_to']); ends.append((q*(1-o['p1']), o['lose'], n+' fails'))
        if not o['halt']: ends.append((q*o['p1']*s['q_to'], o['buy']/d, n+' buyer'))
        for N, x, how in ([(o['NS'], r*s['near_q']*(1-wd['sq']), 'quick sale')] if s['near_q'] else [])+([] if o['halt'] else [(o['N'], r*(1-s['near_q']), 'no quick sale')]):
            ends.append((x*(1-o['p2']), o['ref']/N, f'{n}, {how}: refused'))
            ends += [(x*o['p2'], opt(max(0, o['go'])/N*g, N)/g, f'{n}, {how}: alone')] if o['go'] >= o['poor'] else [(x*o['p2']*s['q_wk'], o['wk']/N*(z := opt(o['poor']/N*g, N)/(o['poor']/N*g) if o['poor'] else 1), f'{n}, {how}: weak sale'), (x*o['p2']*(1-s['q_wk']), o['cw']/N*z, f'{n}, {how}: closes')]
    o = case('Base'); s = o['s']; r = (1-me)*o['p1']; k_ = s['q_wk']; wa = sum(p*v for p, v in zip(I.SCAL['prob'], I.SCAL['wu_a'])); r1 = r*(1-s['q_to']); n3 = o['c3']+wd['A']-o['owe3']; d3 = (1+W0)**o['T3']; x = r1*s['near_q']*wd['sq']; NM = I.N0+o['M']
    ends += [(x*k_, max(0, wd['wp']+n3)/NM/d3, 'wins, quick sale, then a cheap sale'), (x*(1-k_), max(0, n3+o['wc3']-s['wu_c']+wa)/NM/d3, 'wins, quick sale, then closes')]
    if o['halt']: net = o['c2']-o['owe']; x = r1*(1-s['near_q']); ends += [(r*s['q_to'], o['buy']/d, 'wins, early buyer'), (x*k_, max(0, wd['wp']+net)/I.N0/d, 'wins, no quick sale, cheap sale'), (x*(1-k_), max(0, net+o['wc2']-s['wu_c']+wa)/I.N0/d, 'wins, no quick sale, no buyer, closes')]
    assert abs(sum(a for a, _, _ in ends)-1) < 1e-9 and abs(sum(a*v for a, v, _ in ends)-h['w']) < 1e-9, 'endings do not add up to the value'
    ends.sort(key=lambda x: x[1]); out['ends'] = ends; pr = lambda f: sum(a for a, v, _ in ends if f(v)); out['dist'] = dict(gtp=pr(lambda v: v > PRICE), lt1=pr(lambda v: v < 1), gt2=pr(lambda v: v > 2*PRICE), sumw=sum(a*v for a, v, _ in ends)); c = 0
    for a, v, _ in ends:
        c += a
        if c >= .5: out['dist']['med'] = v; break
    # the bet on the day, at prices the market pays for others and at the first-day moves of others
    o = case('Base'); net = o['c2']-o['owe']; up = (1+W0)**TD; bet = lambda x: (out['pwin']*x+(1-out['pwin'])*l_*up)/up; out['bet'] = [[nm, ev, opt((ev+net)/I.N0, I.N0), bet(opt((ev+net)/I.N0, I.N0))] for nm, ev in (('Kyverna', 196), ('Autolus', 462), ('Iovance', 2560), ('Replimune', 2050))]; out['bet_need'] = (PRICE*up-(1-out['pwin'])*l_*up)/out['pwin']; out['move'] = [[nm, m, PRICE*(1+m), bet(PRICE*(1+m))] for nm, m in I.MOVES]; ms = sorted(m for _, m in I.MOVES); out['move_mid'] = ms[len(ms)//2]
    # Kelly: the share of money that makes it grow fastest over all endings, and the loss in one day
    kel = lambda f: sum(a*math.log(1+f*(v/PRICE-1)) for a, v, _ in ends); out['kelly'] = max((k/1000 for k in range(0, 500)), key=kel); out['day_loss'] = 1-af['w']/PRICE
    Path(__file__).parent.joinpath('data/processed/reruns.json').write_text(json.dumps(out, indent=1))
    for k, lab, v in out['runs']: print(f'{k:5}{lab[:84]:86}', *[f'{x:8.3f}' for x in v], out['tops'].get(k, ['', ''])[2:])
    for k in out:
        if k not in ('runs', 'tops', 'ends', 'pw', 'flips', 'undo'): print(k, out[k])
    for k, v in list(fl.items())+list(out['undo'].items()): print(k, v)
    for x in out['pw']: print([round(a, 3) for a in x])
    for x in ends: print(round(x[0], 3), round(x[1], 2), x[2])
