"""Second calculation of the IMTX value in plain Python, separate from the workbook formulas. Also runs the what-if tests and writes data/processed/reruns.json.
model.py types those results into the WhatIf tab and checks that the unchanged run equals the workbook.
New shares after a win are priced at the case's own value, so they cost holders only the discount and fees: no share price is typed in."""
import copy, datetime as dt, itertools, json, math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import inputs as I
CASES = I.CASES; VAL = dt.date(2026, 12, 24); PRICE = 6.44; Y = range(11)
T = lambda y, m=12, d=31: (dt.date(y, m, d)-VAL).days/365
MID = lambda y: .5*(T(2026+y)+(0 if y == 0 else T(2025+y)))
def fade(np_, w, g, ro, d, n=10):
    s = 0
    for k in range(1, n+1): s += np_*math.exp(k*math.log(1+g)+d*(k-k*(k+1)/(2*(n+1))))*(1-(math.exp(math.log(1+g)+d*(1-k/(n+1)))-1)/ro)/(1+w)**(k-.5)
    return s+np_*math.exp(n*math.log(1+g)+d*n/2)*(1+g)*(1-g/ro)/(w-g)/(1+w)**(n-.5)
def opt(v, N): return v*N/(N+sum(a*(1-c/v) for a, c in I.OPTS if v > c)) if v > 0 else 0
# mix (strict test): input name -> which case it comes from
def case(n, ser=I.SERIES, sca=I.SCAL, P=None, mult=1, free=False, fx=1, c0=None, mix=None):
    i = CASES.index(n); mix = mix or {}; s = {k: v[mix.get(k, i)] for k, v in sca.items()}; S = {k: v[CASES[mix.get(k, i)]] if isinstance(v, dict) else v for k, v in ser.items()}; w = s['wacc']; N0 = I.N0; c0 = I.C0*fx if c0 is None else c0
    left = (1-s['teb_p']*s['teb_c'])*(1-s['rp_c']); us = [S['pool_us'][y]*S['pen_us'][y]*S['sh_an'][y]*left for y in Y]; eu = [S['pool_eu'][y]*S['pen_eu'][y]*S['sh_an'][y]*left for y in Y]; lag = [0]+S['sh_an'][:-1]; ey = [S['pool_ey_us'][y]*S['pen_us'][y]*lag[y]*s['p_ey'] for y in Y]; ee = [S['pool_ey_eu'][y]*S['pen_eu'][y]*lag[y]*s['p_ey'] for y in Y]
    az = [(us[y]+ey[y])*S['px_us'][y]+(eu[y]+ee[y])*S['px_eu'][y]*fx for y in Y]; mk = [(us[y]+eu[y]+ey[y]+ee[y])*S['vc'][y]+S['fixc'][y] for y in Y]; R, TV = {}, {}
    for b in 'sf':
        C, ar, iv, ap, nol, q = c0, I.AR0*fx, I.INV0, I.AP0*fx, s['nol0'], []
        for y in Y:
            fr = .25 if y == 0 else 1; cd = s['p_cd']*(1 if b == 's' else s['cd_f'])*S['cd_s'][y]; tc = s['p_tc']*S['tc_s'][y]*s['lic']; a = az[y] if b == 's' else 0; sale = a+cd+tc
            cost = (mk[y] if b == 's' else 0)+cd*(s['cg_n']+s['vs_n'])+fx*(S['rd_'+b][y]+S['ga_'+b][y]+S['sl_'+b][y]); eb = sale+S['pt_c'][y]*fx-cost; sb = I.SBC[n][y]
            ii = C*s['y_c']*fr; pbt = eb+S['pt_n'][y]*fx-sb-I.DEP[n][y]+ii; use = min(nol, s['nol_l']*max(0, pbt)); nol += max(0, -pbt)-use; tax = s['tax']*(max(0, pbt)-use)
            x = (s['ar']*(sale+S['pt_c'][y]*fx)/fr, s['inv']*(a+cd)/fr, s['ap']*cost/fr); dn = x[0]+x[1]-x[2]-(ar+iv-ap); ar, iv, ap = x
            op = eb-tax-dn-S['capex'][y]*fx; fcf = op+ii; r = max(0, S['plan'][y] if b == 's' else 0, s['minc']-(C+fcf)); C += fcf+r; q.append(dict(sale=sale, cd=cd, tc=tc, cost=cost, eb=eb, tax=tax, op=op, fcf=fcf, r=r, C=C, wc=ar+.5*iv-ap, pbt=pbt, sb=sb))
        z, z9 = q[10]['sale'], q[9]['sale']; g0 = z/z9-1 if z9 > 0 else 0; d = math.log(1+min(.2, max(s['tg'], g0)))-math.log(1+s['tg']); TV[b] = (fade(z*s['tm_'+b]*(1-s['tax']), w, s['tg'], s['ronic'], d), s['ms_'+b]*mult*z); R[b] = q
    fee = 0 if free else s['disc']/(1-s['disc']); D27, D28 = T(2027), T(2028, 3, 31)
    def alone(b):    # worth today: cash, plus free cash flow with stock pay as a cost, less what selling shares costs, plus the business at end 2036
        q = R[b]; v = c0+sum((q[y]['op']-I.SBCV[y]*q[y]['sb'])/(1+w)**MID(y) for y in Y)-sum(fee*q[y]['r']/(1+w)**T(2026+y) for y in Y)+.5*sum(TV[b])/(1+w)**T(2036)
        g = (1+w)**T(2030); return opt(max(0, v)/N0*g, N0)/g, v
    al, alv = alone('s'); cont, contv = alone('f'); qs, qf = R['s'], R['f']; cw, cf = qs[1]['C']-qs[1]['r'], qf[1]['C']-qf[1]['r']   # cash at end 2027 without new shares
    # what anzu-cel alone is worth to a buyer at end 2027: no early drugs, a fifth of the overhead, tax on every dollar, no old losses
    wcb = [(s['ar']+s['inv'])*az[y]-s['ap']*(mk[y]+fx*(S['sl_s'][y]+S['rd_b'][y]+s['b_ga']*S['ga_s'][y])) if y > 1 else 0 for y in Y]; dv = 0
    for y in Y[2:]: e = az[y]-mk[y]-fx*(S['sl_s'][y]+S['rd_b'][y]+s['b_ga']*S['ga_s'][y]); dv += (e-s['tax']*(e-I.DEP[n][y])-(wcb[y]-wcb[y-1])-S['capex'][y]*fx)/(1+w)**(MID(y)-D27)
    g0 = az[10]/az[9]-1; d = math.log(1+min(.2, max(s['tg'], g0)))-math.log(1+s['tg']); dv += .5*(fade(az[10]*s['tm_b']*(1-s['tax']), w, s['tg'], s['ronic'], d)+s['ms_s']*az[10])/(1+w)**(T(2036)-D27)
    bid = lambda k, fix: (s.get(fix) or min(s['b_hi'], max(s['b_lo'], s[k]*dv)))*mult; bp, wkp = bid('b_e', 'bp_fix'), bid('b_w', 'wk_fix')
    buy = max(opt(max(0, bp+cw)/N0, N0), al*(1+w)**D27); wk = max(0, wkp+cw)/N0
    shut = lambda c, k: max(0, c+k['wc']-s['wu_c']*fx+s['wu_a']*mult)/N0
    c1 = shut(cf, qf[1]); c2 = shut(cf+qf[2]['fcf'], qf[2]); cwn = shut(cw, qs[1]); poor = max(cwn/(1+w)**(D28-D27), s['q_wk']*wk+(1-s['q_wk'])*cwn/(1+w)**(D28-D27))   # per share at end 2027
    go = max(al*(1+w)**D27, poor); w27 = s['q_to']*buy+(1-s['q_to'])*go; wu = s['q_wu']*c1/(1+w)**D28+(1-s['q_wu'])*c2/(1+w)**T(2029, 3, 31); lose = max(wu, cont); win = max(w27/(1+w)**D27, lose)
    P = s['p1']*s['p2'] if P is None else P; val = P*win+(1-P)*lose
    k_ = lambda y: al*(1+w)**T(y) if al*(1+w)**D27 >= poor else poor*1.07**(T(y)-D27)
    f_ = lambda y: s['q_wu']*c1*1.07**(T(y)-D28)+(1-s['q_wu'])*c2*1.07**(T(y)-T(2029, 3, 31)) if wu >= cont else cont*(1+w)**T(y)
    p5, p10 = (P*(s['q_to']*buy*1.07**(T(y)-D27)+(1-s['q_to'])*k_(y))+(1-P)*f_(y) for y in (2031, 2036))
    return dict(P=P, val=val, win=win, lose=lose, al=al, alv=alv, contv=contv, cont=cont, buy=buy, wk=wk, poor=poor, cwn=cwn, c1=c1, c2=c2, wu=wu, w27=w27, p5=p5, p10=p10, tv1=TV['s'][0], tv2=TV['s'][1], left=left, cw=cw, cf=cf, R=R, us=us, eu=eu, ey=ey, ee=ee, az=az, mk=mk, dv=dv, bp=bp, wkp=wkp)
def allc(change=None, key='val', **k):
    se, sc = copy.deepcopy(I.SERIES), copy.deepcopy(I.SCAL)
    if change: change(se, sc)
    o = [case(n, se, sc, **k)[key] for n in CASES]; return o+[sum(p*v for p, v in zip(sc['prob'], o))]
def sset(k, v): return lambda S, C: C.__setitem__(k, list(v) if isinstance(v, (list, tuple)) else [v]*3)
def mul(keys, f, frm=0):
    def g(S, C):
        for k in keys:
            for n in CASES: S[k][n] = [a*(f if y >= frm else 1) for y, a in enumerate(S[k][n])]
    return g
def add(k, x):
    def g(S, C): C[k] = [max(0, min(.99, a+x)) for a in C[k]]
    return g
def late(S, C):
    for k in ('sh_an', 'fixc', 'sl_s'):
        for n in CASES: S[k][n] = S[k][n][:2]+[S[k][n][1] if k == 'sl_s' else 0]+S[k][n][2:-1]
    for n in CASES: S['rd_s'][n] = S['rd_s'][n][:2]+[S['rd_s'][n][1]*.8]+S['rd_s'][n][2:-1]
def both(*f): return lambda S, C: [x(S, C) for x in f]
def sure(ev): return both(sset('q_to', 1), sset('bp_fix', ev))
COST = ('rd_s', 'ga_s', 'sl_s', 'rd_f', 'ga_f', 'sl_f'); NEW = both(sset('p_cd', 0), sset('p_tc', 0))
FIRST = {'rd_s': ([67, 225, 170, 120, 85, 70, 65, 60, 60, 60, 60], [66, 200, 150, 115, 100, 92, 88, 86, 86, 88, 90], [66, 200, 170, 150, 145, 145, 150, 155, 160, 165, 170]), 'rd_f': ([67, 218, 60, 45, 40, 35, 30, 30, 30, 30, 30], [66, 165, 65, 55, 50, 45, 40, 40, 40, 40, 40], [66, 150, 80, 75, 75, 70, 70, 70, 70, 70, 70]),
 'ga_s': ([14.5, 58, 55, 50, 46, 44, 44, 44, 44, 44, 44], [14.5, 57, 56, 54, 53, 53, 54, 55, 56, 57, 58], [14.5, 57, 58, 60, 62, 65, 68, 70, 72, 74, 76]), 'sl_s': ([1, 6, 20, 50, 58, 60, 60, 60, 60, 60, 60], [1, 14, 45, 78, 86, 90, 92, 94, 96, 98, 100], [1, 18, 62, 92, 108, 122, 134, 144, 152, 158, 164])}
def first(S, C):    # my first inputs, before I saw a result. Kept so that a reader can see what the later changes did
    for k, v in FIRST.items():
        for n, x in zip(CASES, v): S[k][n] = list(x)
def noeye(S, C):
    C['p_ey'] = [0]*3
    for k in ('pool_us', 'pool_eu'):
        for n in CASES: S[k][n] = [x-I.MUC for x in S[k][n]]
# each revision undone alone, from the final model
UNDO = [('o_p1', 'Trial odds back to 45/62/75%', sset('p1', [.45, .62, .75])), ('o_px', 'Typed buyer prices back: 286/1,500/3,250 early, 85/286/415 weak', both(sset('bp_fix', [286, 1500, 3250]), sset('wk_fix', [85, 286, 415]))), ('o_qw', 'Chance of a weak sale back to 80%', sset('q_wk', .8)), ('o_wa', 'Price of the leftovers after a failure back to 20/55/102', sset('wu_a', [20, 55, 102])), ('o_ey', 'Eye and mucosal melanoma left out again', noeye), ('o_co', 'My very first, higher costs', first)]
RUNS = [('base', 'As modelled', None, {}),
 ('win', 'SUPRAME wins and anzu-cel is approved, for certain', None, dict(P=1)), ('lose', 'SUPRAME fails, for certain', None, dict(P=0)),
 ('phi', 'Chance the trial wins 10 points higher', add('p1', .10), {}), ('plo', 'Chance the trial wins 10 points lower', add('p1', -.10), {}), ('p44', 'Chance of approval at the rate for all cancer drugs in Phase 3, 43.9%, in every case', None, dict(P=.439)), ('p65', 'Chance of approval at the rate for drugs with a patient test, 65.5%, in every case', None, dict(P=.655)),
 ('pt2', 'Twice the share of patients who get a cell therapy', mul(('pen_us', 'pen_eu'), 2), {}), ('pth', 'Half the share of patients who get a cell therapy', mul(('pen_us', 'pen_eu'), .5), {}), ('pt3', 'One third more patients', mul(('pen_us', 'pen_eu'), 4/3), {}), ('pt7', 'One quarter fewer patients', mul(('pen_us', 'pen_eu'), .75), {}),
 ('px', 'Net price 10% higher', mul(('px_us', 'px_eu'), 1.1), {}), ('pxl', 'Net price 10% lower', mul(('px_us', 'px_eu'), .9), {}), ('px450', 'US net price held at $450,000, the RP1 list price', lambda S, C: S.__setitem__('px_us', {n: [.45]*11 for n in CASES}), {}),
 ('teb1', 'Kimmtrak wins in the same patients, for certain', sset('teb_p', 1), {}), ('teb0', 'Kimmtrak fails in the same patients, for certain', sset('teb_p', 0), {}),
 ('vc', 'Cost per patient 20% higher', mul(('vc', 'fixc'), 1.2), {}), ('vcl', 'Cost per patient 20% lower', mul(('vc', 'fixc'), .8), {}),
 ('late', 'Result and launch one year later', late, {}), ('cst', 'Research, selling and overhead 20% lower from 2028', mul(COST, .8, 2), {}), ('csth', 'Research, selling and overhead 20% higher from 2028', mul(COST, 1.2, 2), {}),
 ('buy', 'A buyer always comes after a win, at the price in each case', sset('q_to', 1), {}), ('nob', 'No buyer comes after a win, ever', sset('q_to', 0), {}), ('repl', 'A buyer always comes after a win and pays what the market pays for Replimune, $2,050M', sure(2050), {}),
 ('new0', 'Next products (IMA203CD8 and the TCER drugs) never sell', NEW, {}), ('new2', 'Twice the odds for the next products', both(sset('p_cd', [2*x for x in I.SCAL['p_cd']]), sset('p_tc', [2*x for x in I.SCAL['p_tc']])), {}),
 ('free', 'Selling new shares costs nothing', None, dict(free=True)), ('fxu', 'Euro 10% stronger: euro cash, costs and European sales up 10%', None, dict(fx=1.1)), ('fxd', 'Euro 10% weaker', None, dict(fx=.9)), ('usd', 'Cash at the company\'s own dollar figure, $536.3M', None, dict(c0=536.3)),
 ('cl', 'After a failure the company closes at once, always', sset('q_wu', 1), {}), ('dr', 'After a failure it always waits a year before it closes', sset('q_wu', 0), {}),
 ('iova', 'A buyer always comes after a win and pays what the market pays for Iovance, $2,560M', sure(2560), {}), ('imcr', 'A buyer always comes after a win and pays what the market pays for Immunocore, $1,040M', sure(1040), {}), ('noeye', 'Eye and mucosal melanoma never sell', noeye, {}), ('bw1', 'Buyers pay a quarter more of what the drug is worth', both(sset('b_e', 1.25), sset('b_w', .625)), {}), ('bw0', 'Buyers pay a quarter less', both(sset('b_e', .75), sset('b_w', .375)), {}),
 ('r9', 'Discount rate 9%', sset('wacc', .09), {}), ('r13', 'Discount rate 13%', sset('wacc', .13), {}), ('ml', 'Deal prices and market multiples 25% lower', None, dict(mult=I.ZL)), ('mh', 'Deal prices and market multiples 50% higher', None, dict(mult=I.ZH))]
FP = I.FRONT['rev']*I.FRONT['margin']*I.FRONT['mult']/I.FRONT['shares']; FPV = FP/1.11**12; Y5 = T(2031)      # the big idea, in 2038 and today
TIES = [('p1', 'p2', 'p_ey'), ('px_us', 'px_eu'), ('teb_p', 'teb_c', 'rp_c'), ('q_to', 'wu_a')]     # strict test: four groups drawn apart from sales, costs and launch date. Nothing I found ties them to those or to each other
def strict(key='val', **k):
    pr = I.SCAL['prob']; tot = 0
    for i, n in enumerate(CASES):
        for ix in itertools.product(range(3), repeat=4):
            w = pr[i]*math.prod(pr[j] for j in ix)
            if w: tot += w*case(n, mix={x: j for g, j in zip(TIES, ix) for x in g}, **k)[key]
    return tot
def ranges(f, me=None):
    """BuyZone rule. f(key, mult) = weighted value or weighted year-5 price"""
    me = I.FRONT['odds'] if me is None else me; v = [me*FPV+(1-me)*f('val', m) for m in (I.ZL, 1, I.ZH)]; top = min(v[2], (me*FPV*1.11**Y5+(1-me)*f('p5', 1))/1.07**Y5); mid = min(v[1], top); lo = min(v[0], .75*top)
    more = [v[0]*.75, v[1]*.75, lo]; return dict(start=[lo, mid, top], more=more)
def top(change=None, me=None, **a): return ranges(lambda k, m: allc(change, key=k, mult=m, **a)[3], me)['start'][2]
def solve(f, target, lo, hi):
    if f(hi) < target: return None
    for _ in range(60):
        m = (lo+hi)/2
        if f(m) < target: lo = m
        else: hi = m
    return (lo+hi)/2
def after(win, change=None, strict=False, me0=None):
    """My buying range on 1 July 2027, right after the result: the cases and the big idea get new odds."""
    F = I.FRONT; S, C = copy.deepcopy(I.SERIES), copy.deepcopy(I.SCAL)
    if change: change(S, C)
    tt = T(2027, 7, 1); g = (1+C['wacc'][0])**tt; p1 = C['p1'] if win else [1-x for x in C['p1']]; pr = C['prob']; IX = list(itertools.product(range(3), repeat=4)) if strict else [None]
    pw = sum(p*x*y for p, x, y in zip(I.SCAL['prob'], I.SCAL['p1'], I.SCAL['p2'])); rr, tot, ok = {}, 0, 0
    for m in (I.ZL, 1, I.ZH):
        v = v5 = tot = ok = 0; post = [0]*3
        for i, n in enumerate(CASES):
            for ix in IX:
                j = ix[0] if ix else i; q = pr[i]*(math.prod(pr[x] for x in ix) if ix else 1)*p1[j]
                if not q: continue
                o = case(n, S, C, P=C['p2'][j] if win else 0, mult=m, mix={k: x for grp, x in zip(TIES, ix) for k in grp} if ix else None); v += q*o['val']; v5 += q*o['p5']; tot += q; ok += q*C['p2'][j]; post[i] += q
        me = (F['odds'] if me0 is None else me0)*ok/tot/pw if win else 0; fp = FP; rr[m] = ((1-me)*v/tot*g+me*fp/1.11**(T(2038)-tt), (1-me)*v5/tot+me*fp/1.11**(T(2038)-T(2031)))
    hi = min(rr[I.ZH][0], rr[1][1]/1.07**(T(2031)-tt)); return dict(low=min(rr[I.ZL][0], .75*hi), mid=min(rr[1][0], hi), top=hi, post=[x/tot for x in post], odds=me)
def cond(ok, change=None, P=None, **a):
    """Today, if approval were certain (or certain not to come): each case weighted by its own chance of that, and the big idea too. Returns value, value with the idea, top of the start range"""
    S, C = copy.deepcopy(I.SERIES), copy.deepcopy(I.SCAL)
    if change: change(S, C)
    q = [p*(x*y if ok else 1-x*y) for p, x, y in zip(C['prob'], C['p1'], C['p2'])]; tot = sum(q); me = min(1, I.FRONT['odds']/tot) if ok else 0
    f = lambda k, m: sum(x*case(n, S, C, P=1 if ok else 0, mult=m, **a)[k] for x, n in zip(q, CASES))/tot
    v = f('val', 1); return dict(p=tot, v=v, vme=me*FPV+(1-me)*v, me=me, f=f, top=ranges(f, me)['start'][2])
def topP(x):     # top of the range today if the overall chance of approval were x: the two futures keep their own case weights
    a, b = cond(True), cond(False); return ranges(lambda k, m: x*a['f'](k, m)+(1-x)*b['f'](k, m), min(1, I.FRONT['odds']*x/a['p']))['start'][2]
if __name__ == '__main__':
    out = {'runs': [[k, lab, [round(x, 4) for x in allc(c, **a)]] for k, lab, c, a in RUNS]}; wt = lambda c=None, **a: allc(c, **a)[3]
    out['need'] = {'p': None, 'pen': solve(lambda x: wt(mul(('pen_us', 'pen_eu'), x)), PRICE, 1, 8), 'pen_win': solve(lambda x: wt(mul(('pen_us', 'pen_eu'), x), P=1), PRICE, .2, 8), 'bp': solve(lambda x: wt(sure(x)), PRICE, 10, 9000), 'bp_win': solve(lambda x: wt(sure(x), P=1), PRICE, 10, 9000)}
    out['after_win'], out['after_fail'], out['after_win_strict'] = after(True), after(False), after(True, strict=True)
    def bull(x):     # bull odds x, the rest shared between bear and base as now
        def g(S, C): b = I.SCAL['prob']; C['prob'] = [b[0]*(1-x)/(1-b[2]), b[1]*(1-x)/(1-b[2]), x]
        return g
    F_ = [('bull', 'Odds of the bull case', lambda x: top(bull(x)), 0, 1), ('pen', 'Share of patients who get a cell therapy, times mine', lambda x: top(mul(('pen_us', 'pen_eu'), x)), 1, 6), ('px', 'Net price, times mine', lambda x: top(mul(('px_us', 'px_eu'), x)), 1, 6), ('bp', 'Price of a buyer who is certain to come after a win ($m)', lambda x: top(sure(x)), 10, 9000), ('P', 'Overall chance of approval', topP, 0, 1)]
    out['flips'] = {k: dict(label=lab, watch=solve(f, PRICE/1.25, lo, hi), start=solve(f, PRICE, lo, hi)) for k, lab, f, lo, hi in F_}
    out['watch_ends'] = {'bull': solve(lambda x: after(True, bull(x))['top'], PRICE, 0, 1), 'pen': solve(lambda x: after(True, mul(('pen_us', 'pen_eu'), x))['top'], PRICE, .3, 2), 'px': solve(lambda x: after(True, mul(('px_us', 'px_eu'), x))['top'], PRICE, .3, 2), 'bp': solve(lambda x: after(True, sure(x))['top'], PRICE, 10, 9000)}   # below these the range after a win no longer reaches today's price
    h = ranges(lambda k, m: allc(key=k, mult=m)[3]); out['headline'] = h; ok, no = cond(True), cond(False); out['given'] = {'ok': {k: v for k, v in ok.items() if k != 'f'}, 'no': {k: v for k, v in no.items() if k != 'f'}}; out['top_sure'] = ok['top']; assert abs(ok['p']*ok['v']+no['p']*no['v']-wt()) < 1e-9, 'win and failure do not add up'
    for r in out['runs']:
        if r[0] in ('win', 'lose'): r[2][3] = round((ok if r[0] == 'win' else no)['v'], 4)
    out['undo'] = {k: dict(label=lab, w=wt(f), aw=after(True, f)['top']) for k, lab, f in UNDO}; out['undo_all'] = dict(w=wt(both(*[f for k, _, f in UNDO if k != 'o_co'])), aw=after(True, both(*[f for k, _, f in UNDO if k != 'o_co']))['top'])
    out['rate'] = {str(r): dict(today=wt(sset('wacc', r)), win=after(True, sset('wacc', r))['mid']) for r in (.09, .13)}; out['noidea_win'] = after(True, me0=0)['top']
    sv = {(k, m): strict(k, mult=m) for k, m in (('val', I.ZL), ('val', 1), ('val', I.ZH), ('p5', 1))}; sr = ranges(lambda k, m: sv[k, m]); out['strict'] = dict(w=sv['val', 1], **sr)
    # strict.json is only written for a Watch or closer. The verdict is Avoid, so the strict result stays in reruns.json
    print('watch ends', out['watch_ends'], 'strict after win', out['after_win_strict']); print('flips', out['flips'], 'sure top', out['top_sure']); print('headline', h, 'strict', out['strict'])
    Path(__file__).parent.joinpath('data/processed/reruns.json').write_text(json.dumps(out, indent=1))
    for k, lab, v in out['runs']: print(f'{lab[:88]:90}', *[f'{x:7.3f}' for x in v])
    print('given', out['given'], '\nundo', out['undo'], out['undo_all'], '\nrate', out['rate'], 'win without idea', out['noidea_win']); print(out['need']); print('win', out['after_win']); print('fail', out['after_fail']); print('p5', allc(key='p5'), 'p10', allc(key='p10'))
    if len(sys.argv) > 1:
        for n in CASES:
            o = case(n); print('\n', n, {k: round(v, 3) for k, v in o.items() if isinstance(v, float)}); [print('  ', k, [round(x) for x in o[k]]) for k in ('us', 'eu', 'az', 'mk')]
            for b in 'sf':
                for k in ('sale', 'eb', 'op', 'r', 'C'): print('  ', b, k.ljust(4), [round(x[k]) for x in o['R'][b]])
