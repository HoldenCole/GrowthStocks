"""Second calculation of the WVE value in plain Python, separate from the workbook formulas. Also runs the what-if tests and writes data/processed/reruns.json.
Tree: 30 June 2027 (fat-drug result; a failure saves some 2027 cost) -> 31 December 2027 (fat deal or not, trial of WVE-006 started or not) -> 30 June 2028 (Beam known) -> 30 June 2029 (one-year look) -> a buyer, a licence, or alone.
Nobody knows the case before sales start, so every choice and every price of new shares rests on the average of the cases."""
import copy, itertools, json, math, sys, datetime as dt
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import inputs as I
CASES, ST = I.CASES, I.STATES; YR = range(I.Y0, I.Y1+1); T = lambda a, b: (a-b).days/365
t1, t12, t23 = T(I.T1, I.VAL), T(I.T2, I.T1), T(I.T3, I.T2); T5, T10 = T(dt.date(2031, 12, 31), I.VAL), T(dt.date(2036, 12, 31), I.VAL)
tau = {y: T(dt.date(y, 10, 1) if y == I.Y0 else dt.date(y, 7, 1), I.T3) for y in YR}; half = {y: .5 if y == I.Y0 else 1 for y in YR}
def opt(v, N): return v*N/(N+I.OPT[0]*max(0, 1-I.OPT[1]/v)) if v > 0 else 0
def drug(S, i):
    """Yearly lines of WVE-006 for one case, for each Beam state, with early (e) or late (l) approval."""
    s = {k: v[i] for k, v in S.items()}; o = {}
    for st in ST:
        left, z = s['pool']+s['new']*(I.Y0-1-2026), {}      # diagnosed and not yet fixed; the same stock as in the Beam model
        L0, f = (2029, 1) if st == 'A' else (2032, s['rB'] if st == 'B' else s['rC'])
        for y in YR: left = (left+s['new'])*(1-f*s['r1']*min(1, max(0, (y+.5-L0)/s['n1']))); z[y] = left
        for rt in 'el':
            L = s['L']+(s['dF'] if rt == 'l' else 0); prev = 0; nol = s['nol']; q = {k: {} for k in ('pat', 'us', 'sale', 'b', 'a')}
            for y in YR:
                p = z[y]*s['treat']*s['s'+st]*min(1, max(0, (y+.5-L)/s['ramp'])); loe = (1-s['ero'])**max(0, y-s['X'])
                us = p*s['px']/1000*(1+s['pg'])**(y-2026)*s['comp']*loe*(s['keep'] if rt == 'e' and y >= L+3 else 1); sale = us*(1+s['exus']); inf = (1+s['infl'])**(y-2026)
                team = s['fix']*inf*min(1, max(0, y+1-(L-.5))); post = s['post']*half[y] if y <= 2033 else 0; wc = s['wc']*(sale-prev); prev = sale
                b = sale*(1-s['cg'])-s['fb']*team-post; b = max(0, b) if y > s['X'] else b; b = b*(1-s['tax'])-wc
                e = sale*(1-s['cg'])-team-post-s['corp']*inf*half[y]; e = max(0, e) if y > s['X'] else e; use = min(nol, s['nll']*max(0, e)); nol += max(0, -e)-use; a = e-s['tax']*(max(0, e)-use)-wc
                for k, v in (('pat', p), ('us', us), ('sale', sale), ('b', b), ('a', a)): q[k][y] = v
            o[st+rt] = q
    return o
def run(S=None, dr=0, free=False, given=None, cash=0):
    """All three cases together. given: dict(start=, ob=, look=, beam=) sets an event for certain."""
    S = S or I.SCAL; g = given or {}; w = S['wacc'][0]+dr; P = S['prob']; NC = len(P); av = lambda f: sum(p*f(i) for i, p in enumerate(P)); s0 = {k: v[0] for k, v in S.items()}; c = lambda k, i: S[k][i]
    pi = {'A': s0['pA'], 'B': s0['pB'], 'C': 1-s0['pA']-s0['pB']}
    if 'beam' in g: pi = {k: float(k == g['beam']) for k in ST}
    pP = g.get('look', s0['pP']); pS = g.get('start', s0['pS']); oA, oC = g.get('ob', (s0['oA'], s0['oC'])); disc = 0 if free else s0['disc']
    D = [drug(S, i) for i in range(NC)]; pv = lambda f: sum(v/(1+w)**tau[y] for y, v in f.items()); early = {'A': s0['eA'], 'B': s0['eB'], 'C': s0['eC']}; o = dict(D=D, W=[], w=w)
    BW, AW = [{} for _ in P], [{} for _ in P]
    for i in range(NC):
        for st in ST:
            e, l = early[st], (1-early[st])*s0['pF']; BW[i][st] = max(0, e*max(0, pv(D[i][st+'e']['b']))+l*max(0, pv(D[i][st+'l']['b']))-s0['fil'])
            x = 0
            for wt, rt in ((e, 'e'), (l, 'l')):
                f = D[i][st+rt]['a']; v = pv(f)-disc/(1-disc)*sum(-v/(1+w)**tau[y] for y, v in f.items() if v < 0); x += wt*max(v, .5*pv(D[i][st+rt]['b'])-2.5*s0['corp'])
            AW[i][st] = x-s0['fil']-(1-e-l)*s0['corp']*1.5
    bw = {st: av(lambda i: BW[i][st]) for st in ST}; aw = {st: av(lambda i: AW[i][st]) for st in ST}; pay = {st: max(s0['fl']*bw[st], aw[st]+s0['shl']) for st in ST}      # a partner must pay at least what selling it alone is worth to the board
    split = lambda tot, own, avg: tot*((1-s0['own'])+s0['own']*(own/avg if avg > 0 else 1))
    WIN = [{st: s0['qto']*max(s0['bp']*bw[st], pay[st]-s0['shl'])+(1-s0['qto'])*(split(pay[st], BW[i][st], bw[st])-s0['shl']) for st in ST} for i in range(NC)]
    d1, d2 = (1+w)**-t12, (1+w)**-t23; CL = s0['cl']; c12, c23 = s0['tr12']+s0['lean']*.5, s0['tr23']+s0['lean']
    G = [{st: -c23+d2*(pP*WIN[i][st]-(1-pP)*CL) for st in ST} for i in range(NC)]; on = {st: av(lambda i: G[i][st]) > -CL for st in ST}; H = [{st: G[i][st] if on[st] else -CL for st in ST} for i in range(NC)]
    V = [-c12+d1*sum(pi[st]*H[i][st] for st in ST) for i in range(NC)]
    X = [{st: -s0['tr23']+d2*pP*BW[i][st] for st in ST} for i in range(NC)]; onx = {st: av(lambda i: X[i][st]) > 0 for st in ST}; XX = [max(0, -s0['tr12']+d1*sum(pi[st]*X[i][st]*onx[st] for st in ST)) for i in range(NC)]; xb = av(lambda i: XX[i])
    C1 = I.C0+I.AR0-s0['cQ']-s0['c27']+s0['yc']*((I.C0-33)*T(dt.date(2026, 12, 31), dt.date(2026, 9, 30))+(I.C0+I.AR0-s0['cQ']-s0['c27']/2))+cash
    ob = [(c('up', i)+s0['ms']*s0['msf']+s0['ry']*c('op', i)*s0['os']*s0['oy'])*s0['od'] for i in range(NC)]; gsk = [s0['gn']*c('gk', i)*(s0['gd']*s0['gf']+s0['gr']*s0['gs']*c('gp3', i)*s0['gy']) for i in range(NC)]
    fixd = [C1-s0['rs']-s0['sb']+gsk[i]+c('pl', i) for i in range(NC)]; need = c12+c23+CL+s0['buf']; val, det = [0]*NC, {}
    for O, qO, mult in (('alone', oA, s0['ox']), ('addon', oC, 1), ('none', 1-oA-oC, 0)):
        for run_, qs, zz in (('lic', pS*s0['qL'], 1), ('go', pS*(1-s0['qL']), 2), ('no', 1-pS, 0)):
            sv = s0['fq']*(O == 'none'); Rn = max(0, need-(C1-s0['rs']+sv)-mult*av(lambda i: ob[i])); fr = Rn*disc/(1-disc)
            pay1 = max(s0['f1']*xb, av(lambda i: V[i])-fr+CL, 0); LI = [split(pay1, XX[i], xb)-CL for i in range(NC)]      # the same rule at the end of 2027
            route = 'stop'; best = -CL; vals = [-CL]*NC
            for nm, z in ((), (('licence', LI),), (('go', V),))[zz]:
                x = av(lambda i: z[i])-(fr if nm == 'go' else 0)
                if nm == 'licence' or x > best+1e-12: route, best, vals = nm, x, z
            E = [max(0, fixd[i]+sv+mult*ob[i]+vals[i]) for i in range(NC)]; E_ = av(lambda i: E[i]); R = Rn if route == 'go' else 0
            px = (E_+R-R/(1-disc))/I.N0; n = R/((1-disc)*px) if px > 0 and R else 0
            for i in range(NC): v = opt((E[i]+R)/(I.N0+n), I.N0+n); val[i] += qO*qs*v/(1+w)**t1; det[(O, run_, i)] = v
            det[(O, run_)] = dict(route=route, q=qO*qs, E=E_, R=R, px=px, n=n, E3=E, fr=fr, best=best, pay1=pay1, LI=LI)
    t3 = T(I.T3, I.VAL); p5 = [v*(1+w)**t3*1.07**(T5-t3) for v in val]; p10 = [v*(1+w)**t3*1.07**(T10-t3) for v in val]; pap = {st: early[st]+(1-early[st])*s0['pF'] for st in ST}
    o.update(val=val, W=av(lambda i: val[i]), p5=p5, p10=p10, C1=C1, BW=BW, AW=AW, bw=bw, aw=aw, pay=pay, WIN=WIN, G=G, on=on, V=V, XX=XX, xb=xb, ob=ob, gsk=gsk, fixd=fixd, need=need, det=det, pi=pi, pap=pap, papp=pS*pP*sum(pi[k]*pap[k] for k in ST), w5=av(lambda i: p5[i]))
    return o
def rev_ok(o, S, i, own=False):
    """WVE-006 income of Wave, 2028 to 2036, if the drug is approved. own: with no partner at the end of 2027, Wave sells it itself."""
    s = {k: v[i] for k, v in S.items()}; q = {'A': s['pA'], 'B': s['pB'], 'C': 1-s['pA']-s['pB']}; e = {'A': s['eA'], 'B': s['eB'], 'C': s['eC']}; ap = {k: e[k]+(1-e[k])*s['pF'] for k in ST}; tot = sum(q[k]*ap[k] for k in ST); post = {k: q[k]*ap[k]/tot for k in ST}
    p1 = sum(w*o['det'][(O, 'lic')]['pay1'] for O, w in (('alone', s['oA']), ('addon', s['oC']), ('none', 1-s['oA']-s['oC']))); out = {2028: s['qL']*(1-s['own'])*p1, 2029: 0 if own else (1-s['qL'])*(1-s['own'])*sum(post[k]*o['pay'][k] for k in ST)}
    for y in range(2030, 2037):
        m = lambda k, a: (e[k]*max(0, o['D'][i][k+'e'][a][y])+(1-e[k])*s['pF']*max(0, o['D'][i][k+'l'][a][y]))/ap[k]
        out[y] = sum(post[k]*(s['qL']*s['own']*p1/o['xb']*m(k, 'b')+(1-s['qL'])*(m(k, 'sale') if own else s['own']*o['pay'][k]/o['bw'][k]*m(k, 'b'))) for k in ST)
    return out
def rng(f):
    """f(dr) -> (weighted value, weighted year-5 price). My range for starting and for buying more, the same rule as the BuyZone tab."""
    lo, (mid, p5), hi = f(.02)[0], f(0), f(-.02)[0]; top = min(hi, p5/1.07**T5); mid = min(mid, top); v = lo; lo = min(lo, .75*top); return dict(start=[lo, mid, top], more=[.75*v if .75*v < lo else .75*lo, min(.75*mid, lo), lo], w=f(0)[0])
def setv(**kw): return lambda S: [S.__setitem__(k, list(v) if isinstance(v, (list, tuple)) else [v]*3) for k, v in kw.items()]
def mul(keys, x, cap=None): return lambda S: [S.__setitem__(k, [min(cap, a*x) if cap else a*x for a in S[k]]) for k in keys]
def add(k, d): return lambda S: S.__setitem__(k, [a+d for a in S[k]])
def both(*f): return lambda S: [x(S) for x in f]
def go(change=None, **a):
    S = copy.deepcopy(I.SCAL)
    if change: change(S)
    return run(S, **a)
# ---------------------------------------------------------------- the strict test: inputs that nothing ties together are drawn apart
TIES = [('px', 'pg', 'comp'), ('pool', 'new', 'treat'), ('r1', 'n1', 'sA', 'sB', 'sC'), ('L', 'ramp', 'exus', 'X', 'cg', 'fix', 'post'), ('up', 'op', 'gk', 'gp3', 'pl')]
def apart(S):
    ix = list(itertools.product(range(3), repeat=len(TIES))); grp = {k: j for j, g in enumerate(TIES) for k in g}; Z = {k: [v[x[grp[k]]] if k in grp else v[0] for x in ix] for k, v in S.items()}
    Z['prob'] = [math.prod(S['prob'][j] for j in x) for x in ix]; return Z
def today(change=None, strict=False, **a):
    S = copy.deepcopy(I.SCAL)
    if change: change(S)
    S = apart(S) if strict else S
    return rng(lambda d: (lambda z: (z['W'], z['w5']))(run(S, dr=d, **a)))
def after(good, strict=False):
    """My range on 30 June 2027, just after the fat-drug result."""
    S = apart(I.SCAL) if strict else I.SCAL; q = (I.SCAL['oA'][0], I.SCAL['oC'][0]); t = sum(q); g = dict(ob=(q[0]/t, q[1]/t) if good else (0, 0)); r = {d: run(S, dr=d, given=g) for d in (.02, 0, -.02)}; tf = T(I.TF, I.VAL); f = lambda d: r[d]['W']*(1+r[d]['w'])**tf
    lo, mid, hi = f(.02), f(0), f(-.02); top = min(hi, r[0]['w5']/1.07**(T5-tf)); mid = min(mid, top); v = lo; lo = min(lo, .75*top); return dict(start=[lo, mid, top], more=[.75*v if .75*v < lo else .75*lo, min(.75*mid, lo), lo], w=f(0), now=r[0]['W'])
word = lambda r: 'Too dear' if I.PRICE > 1.25*r['start'][2] else 'Watch' if I.PRICE > r['start'][2] else 'Start buying' if I.PRICE > r['start'][0] else 'Buy more'
def bullodds(x): b = I.SCAL['prob']; return setv(prob=[b[0]*(1-x)/(1-b[2]), b[1]*(1-x)/(1-b[2]), x])
def odds():
    """Case odds from the launch list: each product is shared between the two cases its sales lie between, by ratio."""
    s = {k: v[0] for k, v in I.SCAL.items()}; pi = {'A': s['pA'], 'B': s['pB'], 'C': 1-s['pA']-s['pB']}; y5 = [sum(pi[k]*drug(I.SCAL, i)[k+'e']['sale'][(2036, 2035, 2035)[i]] for k in ST)/(1+I.SCAL['exus'][i]) for i in range(3)]; a, b, c = map(math.log, y5)
    def one(v, hard=False):
        x = math.log(v) if v > 0 else -99; lo, hi = min(1, max(0, (b-x)/(b-a))), min(1, max(0, (x-b)/(c-b))); lo, hi = (float(lo > .5), float(hi > .5)) if hard else (lo, hi); return [lo, 1-lo-hi, hi]
    mean = lambda X: [sum(z)/len(X) for z in zip(*X)]; mix = lambda P, Q: [(p+q)/2 for p, q in zip(P, Q)]; L = [(n, v, f == 'No') for n, _, v, f, *_ in I.LAUNCH]; A = lambda M, **k: mean([one(v, **k) for _, v, _ in M]); Z = lambda M, **k: mean([one(v, **k) for _, v, late in M if late])
    less, more = [x for x in L if x[0][:4] != 'Amvu'], L+[('one more', 0, True)]
    return dict(y5=y5, all=A(L), late=Z(L), rule=mix(A(L), Z(L)), less=mix(A(less), Z(less)), more=mix(A(more), Z(more)), hard=mix(A(L, hard=True), Z(L, hard=True)))
ODD = odds(); assert max(abs(x-y) for x, y in zip(ODD['rule'], I.SCAL['prob'])) < .01, ODD
SH = ('sA', 'sB', 'sC'); shares = lambda x: mul(SH, x, .8); QA = I.SCAL['oA'][0]/(I.SCAL['oA'][0]+I.SCAL['oC'][0]); fat = lambda x: setv(oC=x, oA=x*I.SCAL['oA'][0]/I.SCAL['oC'][0])
RUNS = [('base', 'As modelled', None, {}), ('fatw', 'The fat drug works in 2027, for certain (alone or on top, by my odds)', None, dict(given=dict(ob=(QA, 1-QA)))), ('fatl', 'The fat drug fails in 2027, for certain', None, dict(given=dict(ob=(0, 0)))), ('fatc', 'The fat drug adds clearly to tirzepatide, for certain', None, dict(given=dict(ob=(0, 1)))), ('fata', 'The fat drug works alone, for certain', None, dict(given=dict(ob=(1, 0)))),
 ('look', 'WVE-006: the trial starts and the one-year look is good, for certain', None, dict(given=dict(start=1, look=1))), ('nolook', 'WVE-006: the look fails, for certain', None, dict(given=dict(look=0))), ('sure', 'WVE-006 is approved, for certain', setv(pF=1), dict(given=dict(start=1, look=1))), ('both', 'Both: WVE-006 approved and the fat drug works, for certain', setv(pF=1), dict(given=dict(start=1, look=1, ob=(QA, 1-QA)))),
 ('bA', "Beam's drug is approved, for certain", None, dict(given=dict(beam='A'))), ('bB', "Beam's drug fails on safety, for certain", None, dict(given=dict(beam='B'))), ('bC', 'The FDA refuses the marker to Beam, for certain', None, dict(given=dict(beam='C'))),
 ('start', 'The pivotal trial starts on time, for certain', None, dict(given=dict(start=1))), ('ret', 'Overall odds of WVE-006 14%, the record of returned drugs', setv(pS=.75*.14/.3235), {}), ('p3', 'Overall odds of WVE-006 57%, the record of rare drugs in the last stage', setv(pS=1, pP=.566/.743), {}), ('dose', 'The look passes 40% of the time, not 58%: the flat dose response matters more', setv(pP=.40), {}), ('dose2', 'The look passes 75% of the time', setv(pP=.75), {}),
 ('dn', 'One quarter fewer patients', mul(('pool',), .75), {}), ('up_', 'One quarter more patients', mul(('pool',), 1.25), {}), ('grow', 'No new patients at all: my draft', setv(new=0), {}), ('rec', 'New patients 500, 800 and 1,500 a year, as before I checked the sources', setv(new=[500, 800, 1500]), {}), ('shl_', 'Wave share one quarter lower', shares(.75), {}), ('shh', 'Wave share one quarter higher', shares(1.25), {}), ('pxl', 'Net price 20% lower', mul(('px',), .8), {}), ('pxh', 'Net price 20% higher', mul(('px',), 1.2), {}), ('noed', 'Nobody ever takes a one-time gene fix', setv(r1=0), {}), ('late', 'First sale a year later', add('L', 1), {}), ('ex0', 'Copies three years earlier', add('X', -3), {}),
 ('fat0', 'No chance at all for the fat drug', fat(0), {}), ('fat2', 'Fat drug odds doubled', fat(.40), {}), ('fat15', 'Fat drug odds of my draft: 15% on top, 3% alone', setv(oC=.15), {}), ('fatd', 'A good fat result brings half as much money', mul(('up', 'ms', 'op'), .5), {}), ('fatx', 'A good fat result brings twice as much money', mul(('up', 'ms', 'op'), 2), {}), ('gsk0', 'GSK stops everything', setv(gk=0), {}), ('gsk1', 'GSK goes on for certain', setv(gk=1), {}), ('pl0', 'WVE-008 and the technology bring nothing', setv(pl=0), {}), ('pl2', 'WVE-008 and the technology bring 100 in every case', setv(pl=100), {}),
 ('nolic', 'No partner can be found for WVE-006', setv(qL=0), {}), ('lic', 'A partner is always found: my first run', setv(qL=1), {}), ('flh', 'A licence brings half as much again', mul(('fl', 'f1'), 1.5), {}), ('buy', 'A buyer always takes the company after a good look', setv(qto=1), {}), ('nob', 'No buyer ever', setv(qto=0), {}), ('cost', 'Costs in 2027 a quarter lower', mul(('c27',), .75), {}), ('costh', 'Costs in 2027 a tenth higher', mul(('c27',), 1.1), {}), ('tr', 'The pivotal trial costs twice as much', mul(('tr12', 'tr23'), 2), {}), ('free', 'Selling new shares costs nothing', None, dict(free=True)), ('d30', 'New shares sold 15% below their worth: my draft', setv(disc=.15), {}), ('d40', 'New shares sold 40% below their worth', setv(disc=.40), {}),
 ('bor', 'Case odds with the biggest later seller, Amvuttra, taken off the list', setv(prob=ODD['less']), {}), ('one', 'Case odds with one more later drug that sold nothing (Rivfloza, say)', setv(prob=ODD['more']), {}), ('hard', 'Case odds with each product put whole into its nearest case', setv(prob=ODD['hard']), {}), ('old', 'Case odds from all 17 products', setv(prob=ODD['all']), {}), ('lat', 'Case odds from the eight later entrants', setv(prob=ODD['late']), {}), ('dod', 'Case odds of my draft: 33, 47.5, 19.5', setv(prob=[.33, .475, .195]), {}), ('r9', 'Discount rate 9%', setv(wacc=.09), {}), ('r13', 'Discount rate 13%', setv(wacc=.13), {})]
def solve(f, target, lo, hi):
    if f(hi) < target or f(lo) > target: return None
    for _ in range(40): m = (lo+hi)/2; lo, hi = (m, hi) if f(m) < target else (lo, m)
    return (lo+hi)/2
def show(o):
    print('value', [round(x, 3) for x in o['val']], 'weighted', round(o['W'], 3), 'C1', round(o['C1'], 1), 'need', o['need'])
    for k in ('bw', 'aw', 'pay', 'on', 'pi', 'pap', 'papp', 'ob', 'gsk', 'fixd', 'V', 'XX'): print(k, o[k])
if __name__ == '__main__':
    o = go(); show(o); out = dict(price=I.PRICE, runs=[]); base = today()
    for k, lab, c, x in RUNS: z = go(c, **x); r = today(c, **x); out['runs'].append([k, lab, z['val']+[z['W']], r['start'][0], r['start'][2], word(r)])
    out['head'], out['good'], out['bad'] = base, after(True), after(False); out['strict'], out['sgood'], out['sbad'] = today(strict=True), after(True, True), after(False, True); q = I.SCAL['oA'][0]+I.SCAL['oC'][0]; out['pfat'] = q
    assert abs(q*out['good']['now']+(1-q)*out['bad']['now']-o['W']) < 1e-9; lk = {k: v for k, _, v, *_ in out['runs']}; pl = I.SCAL['pP'][0]; out['tie6'] = pl*go(given=dict(look=1))['W']+(1-pl)*go(given=dict(look=0))['W']
    out['need_fat'] = (I.PRICE-out['bad']['now'])/(out['good']['now']-out['bad']['now'])
    # what if: stop today; sell $100M of shares at the market price
    s = {k: v[0] for k, v in I.SCAL.items()}; left = I.C0+I.AR0-s['cQ']+3.5-s['rs']-s['cl']-s['c27']/4; out['stop_cash'] = left/I.N0/(1+s['wacc'])**.5; out['stop'] = out['stop_cash']+sum(p*x for p, x in zip(I.SCAL['prob'], o['gsk']))/I.N0/(1+s['wacc'])**t1; out['stop_left'] = left; out['odds'] = ODD
    out['rev_ok'] = [[rev_ok(o, I.SCAL, i, w) for i in range(3)] for w in (False, True)]
    N = I.N0; add_ = 100/(I.PRICE*(1-s['disc'])); I.N0 = N+add_; out['atm'] = go(cash=100)['W']; out['atm_n'] = add_; I.N0 = N
    fl = {}
    for k, lab, f, lo, hi, now in (('fat', 'Odds that the fat drug adds clearly', fat, 0, .83, s['oC']), ('fatv', 'Money from a good fat result, times mine', lambda x: mul(('up', 'ms', 'op'), x), 0, 20, 1), ('look', 'Odds of a good one-year look', lambda x: setv(pP=x, pS=1), .05, 1, s['pP']), ('pool', 'Diagnosed patients, times mine', lambda x: mul(('pool',), x), .1, 10, 1), ('sh', 'Wave share, times mine (never above 80%)', shares, .1, 4, 1), ('px', 'Net price, times mine', lambda x: mul(('px',), x), .3, 6, 1), ('bull', 'Odds of the bull case', bullodds, 0, 1, I.SCAL['prob'][2]), ('cash', 'Costs in 2027, times mine', lambda x: mul(('c27',), -x), -2, 0, -1)):
        z = [solve(lambda x: today(f(x))[a_][2], b_, lo, hi) for a_, b_ in (('start', I.PRICE/1.25), ('start', I.PRICE), ('more', I.PRICE))]; sg = -1 if k == 'cash' else 1; fl[k] = dict(label=lab, now=now*sg, z=[x*sg if x is not None else None for x in z])
    def win(c): keep_ = copy.deepcopy(I.SCAL); c(I.SCAL); x = after(True)['start'][2]; I.SCAL.clear(); I.SCAL.update(keep_); return x
    out['event'] = dict(money=solve(lambda x: win(mul(('up', 'ms', 'op'), x)), I.PRICE, .1, 2), noalone=win(setv(oA=0.0)), all18=win(setv(prob=ODD['all'])), later=win(setv(prob=ODD['late'])), hard=win(setv(prob=ODD['hard'])), draftpay=win(setv(up=[50, 125, 300])))      # does the event still reach the price?
    out['flips'] = fl; h = lambda *f: today(both(*f)); T_ = [('dn', 'Every sales input a quarter worse: patients, share, price', h(mul(('pool', 'px'), .75), shares(.75))), ('up', 'Every sales input a quarter better', h(mul(('pool', 'px'), 1.25), shares(1.25))), ('up2', 'The same, and fat odds and money doubled', h(mul(('pool', 'px'), 1.25), shares(1.25), fat(.40), mul(('up', 'ms', 'op'), 2)))]; out['together'] = [[a_, b_, r['w'], r['start'][0], r['start'][2], word(r)] for a_, b_, r in T_]
    # better odds or a higher price must never lower a case
    for k, d in (('px', 5), ('pool', 500), ('new', 50), ('pS', .05), ('pP', .05), ('eA', .05), ('pF', .05), ('sA', .02), ('oC', .02), ('gk', .05), ('qto', .05), ('fl', .05), ('f1', .05), ('qL', .05)):
        z = go(add(k, d)); print('up', k, [round(x-y, 4) for x, y in zip(z['val'], o['val'])], round(z['W']-o['W'], 4))
    n = run(apart(I.SCAL)); out['strict_n'] = len(n['val'])
    out['nodes'] = [[a_, b_, d['route'], d['q'], d['px'], d['R'], d['n'], o['det'][(a_, b_, 0)], o['det'][(a_, b_, 1)], o['det'][(a_, b_, 2)]] for (a_, b_), d in ((k, v) for k, v in o['det'].items() if len(k) == 2)]
    Path(__file__).parent.joinpath('data/processed/reruns.json').write_text(json.dumps(out, indent=1))
    for r in out['runs']: print(f'{r[0]:7}{r[1][:78]:80}', *[f'{x:7.3f}' for x in r[2]], f'{r[3]:7.2f}{r[4]:6.2f}', r[5])
    for k in out:
        if k != 'runs': print(k, out[k])
