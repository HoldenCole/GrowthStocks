"""Second calculation of the S.Biomedics value in plain Python, separate from the workbook formulas. Also runs the what-if tests and writes data/processed/reruns.json.
model.py types those results into the WhatIf tab and checks that the unchanged run equals the workbook."""
import copy, datetime as dt, json, math
from pathlib import Path
import importlib.util
_s = importlib.util.spec_from_file_location('i304360', Path(__file__).parent/'inputs.py'); I = importlib.util.module_from_spec(_s); _s.loader.exec_module(I)
CASES = I.CASES; VAL = dt.date(2026, 12, 23); T = lambda y: (dt.date(y, 12, 31)-VAL).days/365; Y = range(11)
def opt(v, N): return v*N/(N+sum(a*(1-c/v) for a, c in I.OPTS if v > c)) if v > 0 else 0
def case(n, ser=I.SERIES, sca=I.SCAL, P={}, mult=1, free=False, bpx=None, oldb=None, adj=True):
    """bpx: a fixed price a buyer pays in early 2029 instead of the drug's worth. oldb: the fixed prices of the first version, for the bridge in review.md only."""
    k_ = CASES.index(n); s = {k: v[k_] for k, v in sca.items()}; s.update(P); S = {k: v[n] if isinstance(v, dict) else v for k, v in ser.items()}
    ya, yr = I.YA[k_]-2026, I.YR[k_]-2026; w, st = s['wacc'], 0 if free else s['staff']; dsc = 0 if free else s['disc']; W = (1+w)*(1+st); df = lambda i: W**-(i-2-.5) if i > 2 else 0
    # ---- filler company
    aes = []; cs, ln = I.CS0, I.SUBLOAN; nw = I.WC0[0]+I.WC0[1]-I.WC0[2]; wk = I.WC[0]+I.WC[1]-I.WC[2]
    for i in Y:
        f = .25 if i == 0 else 1; rev = S['syr'][i]*S['syr_px'][i]*1000+S['oth'][i]; op = rev*(1-S['a_cg'][i])-S['a_sga'][i]; da = I.DA_A[i]; it = ln*I.SUBRATE*f; ii = cs*s['y_c']*f
        pb = op-da-it+ii; tx = s['a_tax']*max(0, pb); np_ = pb-tx; a_w = wk*rev/f; d0 = a_w-nw; nw = a_w; cs += np_+da-S['a_cx'][i]-I.SUBREP[i]-d0; ln -= I.SUBREP[i]; aes.append(dict(rev=rev, op=op, np=np_, C=cs))
    stake0 = I.STK*s['pe']*mult*aes[1]['np']; stk = lambda i: stake0*(1+w)**T(2026+i)
    # ---- TED-A9 sales if approved
    pt = {r: [0]*11 for r in ('us', 'eu', 'jp', 'kr')}; sal = [0]*11
    for i in Y:
        for r, c in (('us', S['c_us'][i]), ('eu', S['c_us'][i]*s['eu_r']), ('jp', S['c_jp'][i]), ('kr', S['c_kr'][i])): pt[r][i] = c*s['s_'+('us' if r == 'eu' else r)]*S['ramp'][i]; sal[i] += pt[r][i]*s['px_'+r]
    early = [s['p_ear']*S['ear'][i]*s['px_kr'] if i <= ya else 0 for i in Y]; e_in = [x*(1-s['cg']-s['up']-.10) for x in early]
    g = [s['g37']+(.02-s['g37'])*min(k, 10)/10 if k <= 10 else -.10 for k in range(1, 21)]; idx = []; z = 1
    for x in g: z *= 1+x; idx.append(z)
    SI = sum(x/(1+w)**(k+.5) for k, x in enumerate(idx)); SF = sum(1.02**(k+1)/(1+w)**(k+.5) for k in range(20))
    cbd = lambda i: I.CB7 if i == (2 if s['px27']*I.PRICE < I.CBX else 3) else 0
    def path(kind):
        """One future. kind: N no trial, M stopped after BlueRock's result, Aw Ar alone, Pw Pr with a partner."""
        C, nol, q = I.CP0, s['nol0'], []; L = None; stop = {'N': 1, 'M': 2, 'Ar': yr, 'Pr': yr}.get(kind, 99)
        for i in Y:
            f = .25 if i == 0 else 1; ted = up = tri = ein = 0
            if i <= stop:
                run = S['run'][i]; ein = e_in[i] if kind != 'N' else 0; tri = S['trial'][i]*(.3 if kind == 'N' else 1); cx = S['p_cx'][i]
                if kind[0] == 'P' and i > 2: run, tri = (s['run_p'] if i <= ya else s['run_l']), 0; up = s['p_up'] if i == 3 else s['p_ms'] if i == ya and kind == 'Pw' else 0
                if kind == 'Pw' and i > ya-1: ted = sal[i]*(s['roy']-s['roy_up'])
                if kind == 'Aw' and i >= ya:
                    if route == 'own': ted = sal[i]*(1-s['cg']-s['sell']-s['up'])-(s['fix'] if i > ya else .5*s['fix'])
                    else: ted = sal[i]*(s['l_roy']-s['roy_up']); up = s['l_up'] if i == ya else 0; run = run if i <= ya else s['run_l']
                shut = 0
            else:
                if L is None: L = C-sum(cbd(j) for j in range(i, 11))-s['shut']
                shut = s['shut'] if i == stop+1 else 0; run = (1-s['keep'])*max(0, L)/3 if i <= stop+3 else 0; cx = 0
            ii = max(0, C)*s['y_c']*f; eb = ted+up+ein-run-tri-shut; pb = eb+ii-I.DA_P[i]-I.SBC[i]
            use = min(nol, s['nol_lim']*max(0, pb)); nol += max(0, -pb)-use; tx = s['tax']*(max(0, pb)-use); fcf = eb+ii-tx-cx; dbt = cbd(i)+(I.CB5 if i == 1 else 0)
            pre = C+fcf-dbt; r = 0
            if i <= stop and kind != 'N':
                if i == 1: need = S['run'][2]+S['trial'][2]+S['p_cx'][2]-e_in[2]+cbd(2)+cbd(3); r = max(0, s['minc']+need-pre)
                elif i > 2: r = max(0, s['minc']-pre)
            elif i > 0: r = max(0, 500-pre)
            C = pre+r; q.append(dict(ted=ted, up=up, ein=ein, run=run, tri=tri, shut=shut, ii=ii, pb=pb, tx=tx, fcf=fcf, dbt=dbt, r=r, C=C, nol=nol))
        return q
    def tv(share, cost): return mult*max(0, (1-s['tax'])*(share*sal[10]*SI-cost*SF))
    # what the drug is worth to a buyer, end-2028 money: no launch team, no company costs, no new shares
    d0 = lambda i: (1+w)**-(i-2.5); net = (1-s['tax'])*(1-s['cg']-s['sell']-s['up']); sold = lambda a: net*(sum(sal[i]*d0(i) for i in range(a, 11))+(1+w)**-8*sal[10]*SI)
    fee = dsc/(1-dsc); npv = lambda q, a, b: sum((q[i]['fcf']-q[i]['ii']-fee*q[i]['r'])*df(i) for i in range(a, b+1)); dE = lambda i: W**-(i-2)   # interest left out: cash counts at face
    left = lambda q, i: (lambda L: max(0, (s['keep']*L if L > 0 else L)+stk(i)))(q[i]['C']-sum(cbd(j) for j in range(i+1, 11))-s['shut'])
    px27 = s['px27']*I.PRICE; pref = I.PREF/min(I.PHI, max(I.PLO, px27)); N0 = I.NC+pref; N0n = I.NC+I.PREF/I.PLO
    # routes after approval if it finished alone: sell itself, or license
    qs = {}
    for route in ('own', 'lic'): q = path('Aw'); qs[route] = (npv(q, 3, 10)+dE(10)*(tv(1-s['cg']-s['sell']-s['up'], s['fix']+S['run'][10]) if route == 'own' else tv(s['l_roy']-s['roy_up'], s['run_l'])), q)
    route = 'own' if qs['own'][0] > qs['lic'][0] else 'lic'; R = {'Aw': qs[route][1]}
    for k in ('N', 'M', 'Ar', 'Pw', 'Pr'): R[k] = path(k)
    M = R['M']; r27 = M[1]['r']; new = 0 if free else r27/(px27*(1-dsc)); a_ = (N0+new*(1-dsc))/(N0+new) if adj else 1; N27 = N0*(1+st)+new+pref*(1/a_-1); cbx = I.CBX*a_; N28 = N27*(1+st); p = s['p_ted']*s['p_ap']; c28 = M[2]['C']; cb = cbd(3)
    wb = mult*max(0, p*sold(3)-(1-s['tax'])*sum(S['trial'][i]*d0(i) for i in range(3, 11))); wy = mult*max(0, sold(ya+1)); sp = s['split']
    aw = c28+qs[route][0]+stk(2); byr = c28+npv(R['Aw'], 3, ya)+(oldb[k_]*mult*dE(ya) if oldb else wy)+stk(2); awb = aw+s['q_to']*(1 if oldb else sp)*max(0, byr-aw)
    lose = lambda k: c28+npv(R[k], 3, yr)+(left(R[k], yr)-R[k][yr]['C'])*dE(yr)
    eA = p*awb+(1-p)*lose('Ar'); eP = p*(c28+npv(R['Pw'], 3, 10)+dE(10)*tv(s['roy']-s['roy_up'], s['run_l'])+stk(2))+(1-p)*lose('Pr')
    eB = c28-cb+(oldb[k_]*mult if oldb else bpx*mult if bpx else wb)+stk(2)
    def ps(E):
        x = E/N28
        if cb and x > cbx: x = (E+cb)/(N28+cb/cbx)
        return opt(max(0, x), N28)
    vM = left(M, 2)/N28; vA, vP, vB = ps(eA), ps(eP), ps(eB); alone = vA > vM; best = max(vA, vM); fP, fB = vP > best, vB > best and (wb > 0 or bool(bpx) or bool(oldb)); vB = vB if fB else 0; vP = max(vP, best); vB = best+(1 if oldb or bpx else sp)*max(0, vB-best)
    W28 = s['q_b']*vB+s['q_pt']*vP+(1-s['q_b']-s['q_pt'])*best; vN = left(R['N'], 1)/N0n
    d28, d27 = (1+w)**T(2028), (1+w)**T(2027); go, br = s['p_go'], s['p_br']; val = (1-go)*vN/d27+go*((1-br)*vM+br*W28)/d28
    def later(y):
        m = 1.07**(y-2028); u = (1+w)**(T(y)-T(2028)); return (1-go)*vN*1.07**(y-2027)+go*((1-br)*vM*m+br*(s['q_b']*vB*m+s['q_pt']*vP*u+(1-s['q_b']-s['q_pt'])*best*(u if vA > vM else m)))
    mB, mP = s['q_b']*fB, s['q_pt']*fP; mA = alone*(1-mB-mP); wP = go*br*(mB+mP); wA = go*br*mA; pm = (wP+wA)*p; vAl, vPl = max(0, lose('Ar'))/N28, max(0, lose('Pr'))/N28; gA, gP = (vA-(1-p)*vAl)/p, (vP-(1-p)*vPl)/p; pk = mA+mB+mP
    win = (mA*gA+mP*gP+mB*vB)/pk/d28 if pk else 0; los = (val-pm*win)/(1-pm) if pm < 1 else 0; u5, m5 = (1+w)**(T(2031)-T(2028)), 1.07**3; win5 = (mA*gA*u5+mP*gP*u5+mB*vB*m5)/pk if pk else 0; o27 = ((1-br)*vM+br*W28)/(1+w)
    return dict(val=val, vN=vN, vM=vM, vA=vA, vP=vP, vB=vB, W28=W28, W0=W28/d28, best=best, gA=gA, gP=gP, vAl=vAl, vPl=vPl, eA=eA, eP=eP, own=qs['own'][0], lic=qs['lic'][0], tvo=tv(1-s['cg']-s['sell']-s['up'], s['fix']+S['run'][10]), tvl=tv(s['l_roy']-s['roy_up'], s['run_l']), N27=N27, N28=N28, r27=r27, stake=stake0, p_all=go*br*p, p_mkt=pm, win=win, lose=los, win5=win5, o27=o27, wb=wb, wy=wy, adj=a_, fB=float(fB), eB=eB, eAb=awb, cbx=cbx, p5=later(2031), p10=later(2036), sal36=sal[10], peak=max(idx)*sal[10], pt36=sum(pt[r][10] for r in pt), ptpk=sum(pt[r][10] for r in pt)*max(idx), route=float(route == 'own'), alone=float(alone), fP=float(fP), wP=wP, wA=wA, wN=1-go, wM=go-wP-wA, R=R, aes=aes, pt=pt, sal=sal, idx=idx, early=early)
def allc(change=None, key='val', **k):
    se, sc = copy.deepcopy(I.SERIES), copy.deepcopy(I.SCAL)
    if change: change(se, sc)
    o = [case(n, se, sc, **k)[key] for n in CASES]; return o+[sum(p*v for p, v in zip(sc['prob'], o))]
def sset(k, v): return lambda S, C: C.__setitem__(k, list(v) if isinstance(v, (list, tuple)) else [v]*3)
def mul(keys, f, frm=0):
    def g(S, C):
        for k in keys:
            if isinstance(S[k], dict):
                for n in CASES: S[k][n] = [a*(f if y >= frm else 1) for y, a in enumerate(S[k][n])]
            else: S[k] = [a*(f if y >= frm else 1) for y, a in enumerate(S[k])]
    return g
def both(*f): return lambda S, C: [x(S, C) for x in f]
def late(S, C):
    for n in CASES: S['ramp'][n] = [0]+S['ramp'][n][:-1]
def own27(S, C):
    """Each case sells its 2027 shares at its own worth that day. Where no such price exists (the sale destroys more than it brings in), the board does not start the trial."""
    px = []; go = []
    for i, n in enumerate(CASES):
        f = lambda x: case(n, S, C, P=dict(px27=x, p_go=1))['o27']/I.PRICE-x; hi = next((x/200 for x in range(400, 0, -1) if f(x/200) > 0), None)
        if hi is None: px.append(C['px27'][i]); go.append(0); continue
        lo, h = hi, hi+.005
        for _ in range(50): m = (lo+h)/2; lo, h = (m, h) if f(m) > 0 else (lo, m)
        px.append(lo); go.append(C['p_go'][i])
    C['px27'] = px; C['p_go'] = go
def sure(c=None, P={}, **a):
    """If approval were certain: each case's worth in the futures where TED-A9 reaches the market, averaged by each case's own chance of that. A case that never gets there drops out. Returns bear, base, bull, weighted, top of the start range."""
    se, sc = copy.deepcopy(I.SERIES), copy.deepcopy(I.SCAL); m = a.pop('mult', 1)
    if c: c(se, sc)
    o = [case(n, se, sc, mult=m, P=P, **a) for n in CASES]; q = [p*x['p_mkt'] for p, x in zip(sc['prob'], o)]; t = sum(q); q = [x/t for x in q]; W = lambda k, y: sum(a_*x[k] for a_, x in zip(q, y))
    h = [case(n, se, sc, mult=m*I.ZH, P=P, **a) for n in CASES]; mid = W('win', o); return [x['win'] for x in o]+[mid, rng(q, 0, mid, W('win', h), W('win5', o), 1, 15)['top']]
def given(step, c=None, today=True, **a):
    """Bear, base, bull, weighted value today and top, with one event certain and the cases reweighted by the odds they gave it."""
    keys = ('p_go',) if step == 'ind' else ('p_go', 'p_br'); se, sc = copy.deepcopy(I.SERIES), copy.deepcopy(I.SCAL)
    if c: c(se, sc)
    q = [p*math.prod(sc[k][i] for k in keys) for i, p in enumerate(sc['prob'])]; q = [x/sum(q) for x in q]; P = {k: 1 for k in keys}; f = lambda key, m=1: [case(n, se, sc, P=P, mult=m, **a)[key] for n in CASES]; W = lambda v: sum(x*y for x, y in zip(q, v))
    v = f('val'); return v+[W(v), rng(q, 0, W(v), W(f('val', I.ZH)), W(f('p5')), W(f('p_mkt')), 15)['top']]
PTS = ('c_us', 'c_jp', 'c_kr'); DS43 = 1182400+199400+173900   # DS Investment & Securities, sales in 2043 in the US, Japan and Korea
def ds(S, C):
    for i, n in enumerate(CASES):
        o = case(n, S, C); f = DS43/(o['sal36']*o['idx'][6])
        for k in PTS: S[k][n] = [x*f for x in S[k][n]]
SURE = 'sure'
def draft(S, C): C.update(g37=[.15, .22, .30], sell=[.15, .15, .12], fix=[30000, 40000, 70000])   # growth and selling cost of my first draft
RUNS = [('base', 'As modelled', None, {}),
 ('win', 'Approval certain: only the futures where TED-A9 reaches the market, each case by its own chance', None, SURE), ('br1', 'The US trial starts and BlueRock wins, for certain. TED-A9 keeps my odds', None, 'br'), ('lose', 'BlueRock misses, for certain', None, dict(P=dict(p_br=0))), ('nogo', 'The US trial never starts', None, dict(P=dict(p_go=0))),
 ('ind', 'The US trial starts for certain', None, 'ind'), ('typ', 'The odds of a typical nerve drug before money, 16.2%, in every case', lambda S, C: C.__setitem__('p_br', [TYPS/(a*b*c) for a, b, c in zip(C['p_go'], C['p_ted'], C['p_ap'])]), {}), ('gene', 'BlueRock wins as often as gene therapy odds imply: 19.3% approval before money, in every case', lambda S, C: C.__setitem__('p_br', [.193/(a*b*c) for a, b, c in zip(C['p_go'], C['p_ted'], C['p_ap'])]), {}),
 ('sham', 'BlueRock and TED-A9 each get the odds of past cell, gene and protein trials, 1 in 8', both(sset('p_br', 1/8), sset('p_ted', 1/8)), {}), ('br25', "BlueRock's chance 25% in every case", sset('p_br', .25), {}), ('br50', "BlueRock's chance 50% in every case", sset('p_br', .5), {}),
 ('w40', 'Case weights 40/42/18, as in my first version', sset('prob', [.40, .42, .18]), {}), ('pat2', 'Twice the patients, every maker and every region', mul(PTS, 2), {}), ('path', 'Half the patients', mul(PTS, .5), {}), ('ds', "DS Securities' patients and prices: sales of 1,556 billion won in 2043", ds, {}), ('dswin', "Same, and approval certain", ds, SURE), ('draft', 'Growth and selling cost of my first draft', draft, {}),
 ('cash0', 'Somebody else pays the whole trial and asks for nothing', mul(('trial',), 0), {}), ('tr70', 'The trial costs 30% less', mul(('trial',), .7), {}), ('tr130', 'The trial costs 30% more', mul(('trial',), 1.3), {}), ('pt1', 'A partner always comes if BlueRock wins', lambda S, C: C.update(q_pt=[1-b for b in C['q_b']]), {}), ('pt0', 'No partner ever comes', sset('q_pt', 0), {}),
 ('qb1', "A buyer always comes if BlueRock wins, and pays by the drug's worth", both(sset('q_b', 1), sset('q_pt', 0)), {}), ('qb0', 'No buyer ever comes', both(sset('q_b', 0), sset('q_to', 0)), {}), ('full', "A buyer pays all of the drug's worth, not half of the gain", sset('split', 1), {}), ('via', 'Every buyer after a BlueRock win pays what ViaCyte fetched, US$320M', None, dict(bpx=320*I.USD)), ('semma', 'A buyer always comes if BlueRock wins and pays what Vertex paid for Semma, US$950M', both(sset('q_b', 1), sset('q_pt', 0)), dict(bpx=950*I.USD)),
 ('free', 'No new shares: the money arrives as a gift', None, dict(free=True)), ('p1', "2027 share sale at today's price before the discount, in every case", sset('px27', 1), {}), ('phalf', '2027 share sale at half of today\'s price in every case', sset('px27', .5), {}), ('own', "2027 share sale at each case's own worth. Where that cannot pay for the trial, it does not start", own27, {}),
 ('late', 'Launch one year later', late, {}), ('pe2', 'The filler company is worth twice as much', sset('pe', [2*x for x in I.SCAL['pe']]), {}), ('keep1', 'After a failure holders get all the cash back', sset('keep', 1), {}), ('noear', 'No early treatment in Korea', sset('p_ear', 0), {}),
 ('r10', 'Discount rate 10%', sset('wacc', .10), {}), ('r14', 'Discount rate 14%', sset('wacc', .14), {}), ('ml', 'Deal prices and end values 25% lower', None, dict(mult=I.ZL)), ('mh', 'Deal prices and end values 50% higher', None, dict(mult=I.ZH)),
 ('all', 'All at once: approval certain, twice the patients, 50% higher deal prices and end values', mul(PTS, 2), 'sureh')]
def run(c, a):
    if a == SURE: return sure(c)
    if a == 'sureh': return sure(c, mult=I.ZH)
    if a in ('br', 'ind'): return given(a, c)
    return allc(c, **a)+[top(c, **a)]
K_ = I.TYP; TYPS = K_['p2']/(1-(1-K_['p2'])*K_['com'])*K_['p3']/(1-(1-K_['p3'])*K_['com'])*K_['ap']
# what moves the range on the day after a BlueRock win
AFTER = [('base', 'As modelled', None, {}), ('full', "A buyer pays all of the drug's worth", sset('split', 1), {}), ('via', 'A buyer pays US$320M, as for ViaCyte', None, dict(bpx=320*I.USD)), ('qb0', 'No buyer at all', both(sset('q_b', 0), sset('q_to', 0)), {}), ('w40', 'Case weights 40/42/18, as in my first version', sset('prob', [.40, .42, .18]), {}), ('own', "2027 shares sold at each case's own worth", own27, {}), ('px145', 'Bull sells its 2027 shares at 1.45 times today, as in my first version', sset('px27', [.5, .85, 1.45]), {}),
 ('g13', 'Growth of my first version: 20/13/13%', sset('g37', [.20, .13, .13]), {}), ('draft', 'Growth and selling cost of my first draft', draft, {}), ('ted13', "TED-A9's own trial odds 1.3 times mine", lambda S, C: C.__setitem__('p_ted', [min(.95, 1.3*x) for x in C['p_ted']]), {}), ('ted07', "TED-A9's own trial odds 0.7 times mine", lambda S, C: C.__setitem__('p_ted', [.7*x for x in C['p_ted']]), {}), ('pat2', 'Twice the patients', mul(PTS, 2), {}), ('path', 'Half the patients', mul(PTS, .5), {})]
def solve(f, target, lo, hi):
    if f(hi) < target: return None
    for _ in range(50):
        m = (lo+hi)/2
        if f(m) < target: lo = m
        else: hi = m
    return (lo+hi)/2
FF = I.FRONT; FV = FF['rev']*FF['margin']*FF['mult']/FF['shares']; ZR = .07   # big idea: price per share in 15 years; lowest yearly return at the top of the range
def rng(q, lo, mid, hi, p5, appr, left):
    """Start-buying range as the BuyZone tab works it out, big idea counted. appr = weighted chance of approval, left = years until the big idea."""
    od = FF['odds']*appr/P0; pv = FV/1.12**left; f5 = FV/1.12**(left-5.02); add = lambda x: x+od*(pv-x)
    return dict(low=add(lo), mid=add(mid), top=min(add(hi), ((1-od)*p5+od*f5)/(1+ZR)**5.02), odds=od, probs=q)
def after(step, c=None, **a):
    """My range on the day after news, in won of that day, with new odds for the three cases. step: 'ind' = US trial cleared, 'br' = BlueRock wins, 'miss' = BlueRock misses (both early 2029)."""
    se, S = copy.deepcopy(I.SERIES), copy.deepcopy(I.SCAL)
    if c: c(se, S)
    no = [g == 0 for g in S['p_go']]; S['p_go'] = [a_ or b_ for a_, b_ in zip(S['p_go'], I.SCAL['p_go'])]      # a case that chose not to start still counts, at what is left of it
    k = {'ind': lambda g, b: g, 'br': lambda g, b: g*b, 'miss': lambda g, b: g*(1-b)}[step]; q = [p*k(g, b) for p, g, b in zip(S['prob'], S['p_go'], S['p_br'])]; q = [x/sum(q) for x in q]; v = {}; key = {'ind': 'val', 'br': 'W28', 'miss': 'vM'}[step]
    P = dict(p_go=1) if step == 'ind' else dict(p_go=1, p_br=1)
    for m in (I.ZL, 1, I.ZH): v[m] = sum(x*(case(n, se, S, P=P, mult=m, **a)[key] if not z else case(n, se, S, mult=m, **a)['vN']*1.07) for x, n, z in zip(q, CASES, no))
    if step == 'miss': return dict(low=v[I.ZL], mid=v[1], top=min(v[I.ZH], v[1]), odds=0, probs=q)      # what is left grows at 7% a year at best, so the 7% limit binds at my value
    p5 = ap = 0
    for i, (x, n) in enumerate(zip(q, CASES)):
        r = case(n, se, S, P=P, **a); g, h = 1.07**5, (1+S['wacc'][i])**5
        if no[i]: p5 += x*r['vN']*1.07*g; continue
        ap += x*r['p_mkt']
        p5 += x*(r['p5'] if step == 'ind' else S['q_b'][i]*r['vB']*g+S['q_pt'][i]*r['vP']*h+(1-S['q_b'][i]-S['q_pt'][i])*r['best']*(h if r['vA'] > r['vM'] else g))
    return rng(q, v[I.ZL], v[1], v[I.ZH], p5, ap, 15-(T(2028) if step == 'br' else 0))
P0 = allc(key='p_mkt')[3]
def top(c=None, **a):
    """Top of the start-buying range after one change."""
    m = a.pop('mult', 1); mid = allc(c, mult=m, **a)[3]; return rng(None, 0, mid, allc(c, mult=m*I.ZH, **a)[3], allc(c, mult=m, key='p5', **a)[3], allc(c, mult=m, key='p_mkt', **a)[3], 15)['top']
if __name__ == '__main__':
    X = I.PRICE; wt = lambda c=None, **a: allc(c, **a)[3]; one = both(sset('q_b', 1), sset('q_pt', 0))
    out = {'runs': [(k, lab, [round(x, 3) for x in run(c, a)]) for k, lab, c, a in RUNS]}
    S = I.SCAL; prod = lambda C: sum(p*a*b*c*d for p, a, b, c, d in zip(*[C[k] for k in ('prob', 'p_go', 'p_br', 'p_ted', 'p_ap')])); up = lambda x: lambda S_, C: C.update({k: [a+(1-a)*x for a in C[k]] for k in ('p_go', 'p_br', 'p_ted', 'p_ap')})
    out['need'] = {'pat': solve(lambda x: wt(mul(PTS, x)), X, 1, 60), 'pat_win': solve(lambda x: sure(mul(PTS, x))[3], X, .05, 60), 'bp': solve(lambda x: wt(one, bpx=x), X, 1e4, 2e7), 'bp_br': solve(lambda x: given('br', one, bpx=x)[3], X, 1e4, 2e7), 'bp_top': solve(lambda x: after('br', one, bpx=x)['top'], X, 1e4, 2e7), 'br': solve(lambda x: wt(up(x)), X, 0, 1)}
    if out['need']['br'] is not None: C = copy.deepcopy(S); up(out['need']['br'])(None, C); out['need']['br_p'] = prod(C)
    out['after_ind'], out['after_br'], out['after_miss'] = after('ind'), after('br'), after('miss'); out['after'] = [(k, lab, *[round(after('br', c, **a)[z], 1) for z in ('low', 'mid', 'top')]) for k, lab, c, a in AFTER]
    own = copy.deepcopy(S); own27(copy.deepcopy(I.SERIES), own); out['own'] = dict(px=[x*X if g else None for x, g in zip(own['px27'], own['p_go'])]); out['typ'] = TYPS
    Path(__file__).parent.joinpath('data/processed/reruns.json').write_text(json.dumps(out, indent=1))
    for k, lab, v in out['runs']: print(f'{k:6}{lab[:86]:88}', *[f'{x:9.0f}' for x in v])
    for x in out['after']: print('after', x)
    print(out['need'], out['after_ind'], out['after_br'], out['after_miss'], out['own'], TYPS)
    for n in CASES:
        o = case(n); print('\n', n, {k: round(v, 3) for k, v in o.items() if isinstance(v, float)}); print(' aes', [(round(x['rev']), round(x['np'])) for x in o['aes']]); print(' sal', [round(x) for x in o['sal']]); print(' pts', {k: [round(x) for x in v[6:]] for k, v in o['pt'].items()})
        for b in o['R']:
            for k in ('fcf', 'r', 'C'): print('  ', b, k.ljust(4), [round(x[k]) for x in o['R'][b]])
    print([round(x) for x in allc()]); print('p5', allc(key='p5'), allc(key='p10')); print('p', allc(key='p_all'))
