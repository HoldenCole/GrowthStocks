"""Second calculation of the ONWD value in plain Python, separate from the workbook formulas. Also runs the what-if tests and writes data/processed/reruns.json.
model.py types those results into the WhatIf tab and checks that the unchanged run equals the workbook.
Shares sold after today are priced at the case's own value, so their cost to holders is simply the money raised plus the discount. Only the 2027 sale is different: it gets the market path (own()), which is typed in inputs.py as px27."""
import copy, datetime as dt, json, math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import inputs as I
CASES = I.CASES; VAL = dt.date(2026, 12, 24)
T = lambda y, m=12, d=31: (dt.date(y, m, d)-VAL).days/365
def fade(np_, w, g, ro, d, n=10):
    s = 0
    for k in range(1, n+1): s += np_*math.exp(k*math.log(1+g)+d*(k-k*(k+1)/(2*(n+1))))*(1-(math.exp(math.log(1+g)+d*(1-k/(n+1)))-1)/ro)/(1+w)**(k-.5)
    return s+np_*math.exp(n*math.log(1+g)+d*n/2)*(1+g)*(1-g/ro)/(w-g)/(1+w)**(n-.5)
def opt(v, N):
    return v*N/(N+sum(a*(1-c/v) for a, c in I.OPTS if v > c)) if v > 0 else 0
def case(n, ser=I.SERIES, sca=I.SCAL, P=None, mult=1, free=False, n0=I.N0):
    i = CASES.index(n); s = {k: v[i] for k, v in sca.items()}; S = {k: v[n] if isinstance(v, dict) else v for k, v in ser.items()}; Y = range(11); w, mp = s['wacc'], s['mc_p']
    im_px = I.IM_LO+s['q_pay']*(I.IM_HI-I.IM_LO); sites, inst = I.SITE0, I.INST0; ex, exc, un = [], [], []; by = {k: [] for k in ('clinic', 'va', 'private', 'medicare', 'europe')}
    for y in Y:
        cu = S['cl_new'][y]+S['cl_rep'][y]*sites; sites += S['cl_new'][y]; hit = (1-mp) if y else 0
        vp = S['hm_px'][y]*(1-s['sp_va']*hit); pu = S['pr_u'][y]*(1-s['sp_pr']*hit); mu = mp*S['mc_u'][y]; va, eu = S['va_u'][y], S['eu_u'][y]; u = cu+va+pu+mu+eu; rp = s['rep_k']*inst*(.5 if y == 0 else 1)/1000
        for k, v in zip(by, (cu*S['cl_px'][y], va*vp, pu*vp, mu*s['mc_px'], eu*S['eu_px'][y])): by[k].append(v/1000)
        ex.append(sum(by[k][y] for k in by)+rp); exc.append(u*S['ex_cu'][y]/1000+.4*rp); un.append(u); inst += u
    im = [(S['im_us'][y]*im_px+S['im_eu'][y]*s['im_pxe'])/1000 for y in Y]; R = {}; TV = {}
    for b in 'sf':
        C, ar, iv, ap, nol, a1, a2, q = I.C0, I.AR0, I.INV0, I.AP0, s['nol0'], 0, 0, []
        for y in Y:
            fr = .5 if y == 0 else 1; ke = 1 if b == 's' or y < 2 else s['ex_f']; m_ = im[y] if b == 's' else 0; sale = ex[y]*ke+m_
            cost = exc[y]*ke+m_*(s['im_cg']+s['im_vs'])+S['rd_'+b][y]+S['ga_'+b][y]+S['mk_'+b][y]+(S['im_fx'][y] if b == 's' else 0); eb = sale+S['gr_d'][y]-cost; one = s['fin26'] if y == 0 else 0
            pr = (1+I.PIK/12)**12-1; pik = a1*pr if y else 10*pr*I.LFR; ci = a2*I.CPN if y else 10*I.CPN*I.LFR; ii = C*s['y_c']*fr; pbt = eb-I.SBC[n][y]-I.DEP[y]-pik-ci-one+ii
            use = min(nol, min(max(0, pbt), 1)+.5*max(0, pbt-1)); nol += max(0, -pbt)-use; tax = s['tax']*(max(0, pbt)-use)
            x = (s['ar']*sale/fr, s['inv']*sale/fr, s['ap']*cost/fr); dn = x[0]+x[1]-x[2]-(ar+iv-ap); ar, iv, ap = x; fcf = eb-tax+ii-ci-one-dn-S['capex'][y]
            new = 10 if y == 0 else 0; due = a1+new+pik; a1 = 0 if y == 5 else due; a2 += new-I.A2REP[y]; dd = 2*new-I.A2REP[y]-(I.OLD if y == 0 else 0)-(due if y == 5 else 0)
            r = max(0, S['plan'][y], s['minc']-(C+fcf+dd)); C += fcf+dd+r; q.append(dict(sale=sale, eb=eb, fcf=fcf, r=r, C=C, a1=a1, a2=a2, due=due, wc=ar+.5*iv-ap))
        g0 = q[10]['sale']/q[9]['sale']-1; d = math.log(1+min(.2, max(s['tg'], g0)))-math.log(1+s['tg']); z = q[10]
        TV[b] = (fade(z['sale']*s['tm_'+b]*(1-s['tax']), w, s['tg'], s['ronic'], d), s['ms_'+b]*mult*z['sale']); R[b] = q
    qs, qf = R['s'], R['f']; st = 0 if free else s['staff']; fee = 0 if free else 1/(1-s['disc'])
    back = lambda E, q, a, b_: E if a == b_ else back((E-q[a]['r']*fee)/(1+st)/(1+w)**(T(2026+a)-T(2025+a)), q, a-1, b_)   # value to holders at end of year a -> end of year b_
    N27 = n0 if free else n0*(1+st/2)*(1+st)+qs[1]['r']*fee/(2.0*s['px27']); N28 = N27*(1+st); z = qs[2]; r28 = z['r']*fee
    # ---- after a win: goes on alone, new shares sold at the case's own value
    # in 2031 a buyer pays x_b times sales (chance q31), or the shares are worth the average of a market multiple and what the business earns after that
    E36 = .5*sum(TV['s'])+qs[10]['C']-qs[10]['a2']; ev31 = back(E36, qs, 10, 5)-qs[5]['C']+qs[5]['a2']; S31 = qs[5]['sale']; ev = s['q31']*s['x_b']*mult*S31+(1-s['q31'])*max(0, .5*(s['x_m']*mult*S31+ev31))
    v31 = ev+qs[5]['C']-qs[5]['a2']; al = (back(v31, qs, 5, 2)-r28)/N28; g31, g36 = (1+w)**(T(2031)-T(2028)), (1+w)**(T(2036)-T(2028))
    if al*g31 > s['cp']: al = (al*N28+qs[5]['due']/g31)/(N28+qs[5]['due']/s['cp']/(1+st)**3)
    al = opt(max(0, al)*g31, N28)/g31
    # ---- buyer, sale from weakness, closing at approval
    eb = lambda ev: ev*mult+z['C']-z['a2']-r28; s1 = (eb(s['bp'])-z['a1'])/N28; buy = max(opt(max(0, eb(s['bp'])-z['a1']*max(1, s1/s['cp']))/N28, N28), al); wk = max(0, eb(s['wk'])-z['a1'])/N28
    shut = lambda k, e, extra: max(0, k['C']-extra+k['wc']-k['a1']-k['a2']-s['wu_c']+s['wu_x']*mult*e); c28 = shut(z, ex[2], r28)/N28; poor = max(c28, s['q_wk']*wk+(1-s['q_wk'])*c28); go = max(al, poor); w28 = s['q_to']*buy+(1-s['q_to'])*go; win = w28/(1+w)**T(2028)
    # ---- after a failure: closed at once, closed a year later, or lives on if that is worth more. No shares are sold to stay open unless living on is worth more
    f1, f2 = qf[1], qf[2]; c1 = shut(f1, ex[1], 0)/N27; c2 = shut(f2, ex[2]*s['ex_f'], f2['r'])/N28; cont = max(0, back(.5*sum(TV['f'])+qf[10]['C']-qf[10]['a2'], qf, 10, 1))/N27/(1+w)**T(2027)
    wu = s['q_wu']*c1/(1+w)**T(2028, 9, 30)+(1-s['q_wu'])*c2/(1+w)**T(2029, 6, 30); lose = max(cont, wu)
    P = s['p1']*s['p2'] if P is None else P; win = max(win, lose); val = P*win+(1-P)*lose
    # price in 2031 and 2036: money already paid out is carried forward at 7% a year, the return the buying range tests for
    f_ = lambda y: s['q_wu']*c1*1.07**(T(y)-T(2028, 9, 30))+(1-s['q_wu'])*c2*1.07**(T(y)-T(2029, 6, 30)) if wu >= cont else cont*(1+w)**T(y)
    k_ = lambda g, y: al*g if al >= poor else poor*1.07**(T(y)-T(2028)); p5, p10 = (P*(s['q_to']*buy*1.07**(T(y)-T(2028))+(1-s['q_to'])*k_(g, y))+(1-P)*f_(y) for g, y in ((g31, 2031), (g36, 2036)))
    return dict(P=P, val=val, win=win, lose=lose, buy28=buy, al28=al, wk28=wk, c28=c28, poor28=poor, w28=w28, ev31=ev31, ev=ev, v31=v31, c1=c1, c2=c2, cont=cont, p5=p5, p10=p10, N27=N27, tv1=TV['s'][0], tv2=TV['s'][1], im_px=im_px, R=R, ex=ex, im=im, units=un, by=by)
def allc(change=None, key='val', **k):
    se, sc = copy.deepcopy(I.SERIES), copy.deepcopy(I.SCAL)
    if change: change(se, sc)
    if sc['px27'] == I.SCAL['px27'] and (change or k): sc['px27'] = [own(n, se, sc, **{a: b for a, b in k.items() if a != 'free'}) for n in CASES]   # the sale price follows each run
    o = [case(n, se, sc, **k)[key] for n in CASES]; return o+[sum(p*v for p, v in zip(sc['prob'], o))]
def own(n, ser, sca, P=None, mult=1, n0=I.N0):
    """Price of the 2027 share sale over today's, before the discount: the first of five even yearly steps from today's price to the case's 2031 price (at least EUR 0.01). Solved by repeating."""
    i = CASES.index(n); sca = copy.deepcopy(sca); w = sca['wacc'][i]; x = 1.25; P = None if P in (0, 1) else P
    for _ in range(300):
        sca['px27'][i] = x; o = case(n, ser, sca, P=P, mult=mult, n0=n0); t = (max(o['p5'], .01)/2)**.2
        if abs(t-x) < 1e-6: break
        x = (x+t)/2
    return x
def sset(k, v): return lambda S, C: C.__setitem__(k, list(v) if isinstance(v, (list, tuple)) else [v]*3)
def mul(keys, f, frm=0):
    def g(S, C):
        for k in keys:
            for n in CASES: S[k][n] = [a*(f if y >= frm else 1) for y, a in enumerate(S[k][n])]
    return g
def late(S, C):
    for k in ('im_us', 'im_eu'):
        for n in CASES: S[k][n] = [0]+S[k][n][:-1]
def p27(px): return lambda S, C: C.__setitem__('px27', [px/2/(1-d) for d in C['disc']])
def ipx(v): return sset('q_pay', [(x-I.IM_LO)/(I.IM_HI-I.IM_LO) for x in v])
COST = ('rd_s', 'ga_s', 'mk_s', 'rd_f', 'ga_f', 'mk_f', 'im_fx'); IM = ('im_us', 'im_eu')
def both(*f): return lambda S, C: [x(S, C) for x in f]
def sure(ev): return both(sset('q_to', 1), sset('bp', ev))
RUNS = [('base', 'As modelled', None, {}),
 ('mc0', 'Medicare final price stays at $543: no Medicare units, private insurers and VA pay less', sset('mc_p', 0), {}), ('mc1', 'Medicare pays a workable price for certain', sset('mc_p', 1), {}),
 ('win', 'ARC-IM wins its trial and is approved, for certain', None, dict(P=1)), ('lose', 'ARC-IM fails, for certain', None, dict(P=0)), ('br', 'Chance of approval at the industry rate, 61%, in every case', None, dict(P=.609)),
 ('buy', 'A buyer always comes at approval, at the price in each case', sset('q_to', 1), {}), ('nob', 'No buyer comes at approval, ever', sset('q_to', 0), {}), ('b400', 'A buyer always comes at approval and pays EUR 400m in every case', sure(400), {}), ('endo', 'A buyer always comes at approval and pays what Edwards paid for Endotronix', sure(I.EVB[2]), {}), ('up', 'Buyers pay only the up-front part of past deals', sset('bp', [I.EVB[0], (173/.81+344/.81)/2/I.FX, I.EVB[2]]), {}),
 ('free', 'No new shares at all: new money arrives as a gift', None, dict(free=True)), ('p1', '2027 share sale at EUR 1.00 net in every case', p27(1), {}), ('p3', '2027 share sale at EUR 3.00 net in every case', p27(3), {}),
 ('mkt', "2027 share sale near the market's price, as before 26 December 2026 (0.50, 0.90 and 1.25 times today)", sset('px27', [.5, .9, 1.25]), {}),
 ('ownp', 'Sale multiples before 26 December 2026, from my own peers (2.0, 2.8 and 5.0 in 2031, and 9 from a buyer)', both(sset('x_m', [2, 2.8, 5]), sset('x_b', 9), sset('ms_s', [1.5, 2.8, 3.5]), sset('ms_f', [.4, .6, 1.0])), {}),
 ('b9', 'A buyer in 2031 pays 9 times sales, as for Axonics and Nalu', sset('x_b', 9), {}),
 ('cp2', 'Loan converts at EUR 2.00', sset('cp', 2), {}), ('cp3', 'Loan converts at EUR 3.00', sset('cp', 3), {}), ('war', 'Lender also has 0.3m warrants at no cost to it', None, dict(n0=I.N0+.3)),
 ('imx', 'Twice the implants a year', mul(IM, 2), {}), ('imh', 'Half the implants a year', mul(IM, .5), {}), ('late', 'ARC-IM launch one year later', late, {}), ('im15', 'ARC-IM launch team costs 50% more', mul(('im_fx',), 1.5), {}),
 ('nopay', 'No extra Medicare payment for the implant in any case', sset('q_pay', 0), {}), ('pay', 'Extra Medicare payment for the implant, for certain', sset('q_pay', 1), {}), ('oldpx', 'Implant prices of EUR 33,000, 40,000 and 47,000, as in my first version', ipx([33, 40, 47]), {}),
 ('ex2', 'Twice the ARC-EX units from 2027', mul(('cl_new', 'va_u', 'pr_u', 'mc_u', 'eu_u'), 2, 1), {}), ('rep', 'Repeat income of EUR 1,000 a year for every ARC-EX in use', sset('rep_k', 1), {}),
 ('cst', 'Running costs one fifth lower from 2028', mul(COST, .8, 2), {}), ('cl', 'After a failure the company closes at once, always', sset('q_wu', 1), {}), ('dr', 'After a failure the company always waits a year before it closes', sset('q_wu', 0), {}),
 ('r10', 'Discount rate 10%', sset('wacc', .10), {}), ('r14', 'Discount rate 14%', sset('wacc', .14), {}), ('ml', 'Deal prices and market multiples 25% lower', None, dict(mult=I.ZL)), ('mh', 'Deal prices and market multiples 50% higher', None, dict(mult=I.ZH)),
 ('all', 'All at once: approval certain, twice the implants, 50% higher deal prices and multiples', mul(IM, 2), dict(P=1, mult=I.ZH))]
def solve(f, target, lo, hi):
    if f(hi) < target: return None
    for _ in range(50):
        m = (lo+hi)/2
        if f(m) < target: lo = m
        else: hi = m
    return (lo+hi)/2
def after_win():
    """My buying range on 2 January 2028 if the trial has just met its goals: the cases and the big idea get new odds."""
    S, F = I.SCAL, I.FRONT; post = [p*q for p, q in zip(S['prob'], S['p1'])]; post = [x/sum(post) for x in post]; g = 1.12**T(2028, 1, 2); pw = sum(p*a*b for p, a, b in zip(S['prob'], S['p1'], S['p2'])); me = F['odds']*sum(p*b for p, b in zip(post, S['p2']))/pw; fp = F['rev']*F['margin']*F['mult']/F['shares']
    rr = {}
    for m in (I.ZL, 1, I.ZH):
        c = [case(n, P=S['p2'][i], mult=m) for i, n in enumerate(CASES)]; rr[m] = ((1-me)*sum(a*o['val'] for a, o in zip(post, c))*g+me*fp/1.12**(T(2038)-T(2028, 1, 2)), (1-me)*sum(a*o['p5'] for a, o in zip(post, c))+me*fp/1.12**7)
    return dict(low=rr[I.ZL][0], mid=rr[1][0], top=min(rr[I.ZH][0], rr[1][1]/1.07**(T(2031)-T(2028, 1, 2))), odds=me)
if __name__ == '__main__':
    out = {'runs': [(k, lab, [round(x, 4) for x in allc(c, **a)]) for k, lab, c, a in RUNS]}
    wt = lambda c=None, **a: allc(c, **a)[3]
    out['need'] = {'im': solve(lambda x: wt(mul(IM, x)), 2.0, 1, 40), 'im_win': solve(lambda x: wt(mul(IM, x), P=1), 2.0, .5, 40), 'bp': solve(lambda x: wt(sure(x)), 2.0, 10, 5000), 'bp61': solve(lambda x: wt(sure(x), P=.609), 2.0, 10, 5000), 'bp_win': solve(lambda x: wt(sure(x), P=1), 2.0, 10, 5000), 'bp_mine': solve(lambda x: wt(sset('bp', x)), 2.0, 10, 9000)}
    out['after'] = after_win()
    Path(__file__).parent.joinpath('data/processed/reruns.json').write_text(json.dumps(out, indent=1))
    for k, lab, v in out['runs']: print(f'{lab[:88]:90}', *[f'{x:7.3f}' for x in v])
    print(out['need'], out['after']); print('p5', allc(key='p5'), 'p10', allc(key='p10'))
    for n in CASES:
        o = case(n); print('\n', n, {k: round(v, 3) for k, v in o.items() if isinstance(v, float)}); print('  units', [round(x) for x in o['units']], '\n  ex', [round(x, 1) for x in o['ex']], '\n  im', [round(x, 1) for x in o['im']])
        for b in 'sf':
            for k in ('eb', 'fcf', 'r', 'C'): print('  ', b, k.ljust(4), [round(x[k], 1) for x in o['R'][b]])
