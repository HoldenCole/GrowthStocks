"""Works out what follows from the inputs by rule, and reruns the INTEG model with one change at a time.
  python3 companies/INTEG/sensitivity.py --solve    writes data/processed/solved.json: sale multiples (shared formula at each case's own growth and margins), share price path (even steps to the case's own FY31 and FY36 prices), extra shares and their price, long-run margin.
  python3 companies/INTEG/sensitivity.py            writes data/processed/reruns.json for the WhatIf tab. In each rerun everything above is worked out again.
Uses the shared formula evaluator (shared/strict/evaluator.py). Nothing in shared/ is changed. Order: --solve, build, this, build."""
import sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict'), str(R/'shared/scripts')]
import evaluator as E; from evaluator import *
from fair_multiple import look, peers
P = R/'companies/INTEG/data/processed'
RATIO = peers(P/'industry_peers.csv')[0]; TARGET = np.array([1.5, 1.3, 1.2]); FLOOR = .03; ADDS = (3, 4, 5)
def even(a, b): return np.array([1.]+[1+(a-1)*i/5 for i in range(1, 6)]+[a+(b-a)*i/5 for i in range(1, 6)])
_init = Workbook.__init__
def init(s, t):
    """The last report closes a model year, so the series start one year later than the shared evaluator expects. A first column (the seed) is added, as companies/DUG/strict_test.py does."""
    c0 = Workbook.cases; Workbook.cases = lambda q: q; _init(s, t); Workbook.cases = c0; seed = {x[0]: x[7] for x in s.c['series'] if len(x) > 7}
    for k, v in s.series.items(): s.series[k] = [[seed.get(k, z[0])]+z for z in v]
    s.ny = 11; s.fy = [s.meta['col'][f'fy{i}'] for i in range(11)]
Workbook.__init__ = init
class Runs:
    def __init__(z):
        if not (P/'results.json').exists(): E.published = lambda t: dict(V=dict(val=dict.fromkeys(CASES, 0)), frontier={})
        z.s = s = Workbook('INTEG'); z.c3 = np.arange(3); z.G = {k: s.m.wb['Inputs'][v.split('!')[1].replace('$', '')].value for k, v in s.meta['G'].items() if k in ('zl', 'zh', 'zr', 'mos')}
        z.sh0 = s.m.c['shares']['basic'][0][1]; z.y = lambda k, i: np.array(s.row(k, i), float)
    def solve(z, ch={}, ratio=RATIO, mult=None, mf=1., rounds=60, sell=True):
        """ch: {input: value or function}. mult: function(formula multiples, year) for a test. Returns the inputs with everything that follows from them."""
        s = z.s; sc, sr = s.pick({}, z.c3); sc = {k: v.astype(float).copy() for k, v in sc.items()}; sr = {k: v.astype(float).copy() for k, v in sr.items()}
        for k, f in ch.items(): d = sc if k in sc else sr; d[k] = np.array(np.asarray(f(d[k]) if callable(f) else np.broadcast_to(f, d[k].shape), float))
        x = sr['xsh'][3].copy(); w = 1+sc['wacc']; last = None
        for it in range(rounds):
            with np.errstate(**QUIET): s.run(sc, sr, 3); v = np.array(s.value('val')); p5 = np.array(s.value('p5')); p10 = np.array(s.value('p10'))
            now = np.concatenate([v, p5, p10, x]); done = last is not None and np.abs(now-last).max() < 5e-4; last = now
            if done: break
            for yr, k in ((5, 'exit_s5'), (10, 'exit_s10')):
                g = z.y('rev', yr)/z.y('rev', yr-1)-1; g2 = z.y('rev', 6)/z.y('rev', 5)-1 if yr == 5 else g; gm, om = z.y('gp', yr)/z.y('rev', yr), (z.y('ebit', yr)+z.y('amort', yr))/z.y('rev', yr)
                m = np.array([look(g[j], g2[j], gm[j], om[j], ratio)['middle']*(.5 if j == 0 else 1) for j in range(3)])*mf; sc[k] = mult(m, yr) if mult else m
            if 'tm' not in ch: sc['tm'] = np.maximum(FLOOR, (z.y('ebit', 10)+z.y('amort', 10))/z.y('rev', 10))
            path = np.column_stack([even(max(.01, p5[j]/s.price), max(.01, p10[j]/s.price)) for j in range(3)]); sr['px_index'] = .5*path+.5*np.nan_to_num(sr['px_index'], nan=1.); t5 = float(np.ravel(s.value('y5'))[0])
            sr['px_new'] = np.array([np.minimum(sr['px_index'][y], np.maximum(.01, v/s.price)*w**(t5-5+y)) if y in ADDS else np.ones(3) for y in range(11)])
            if sell: x = np.maximum(0, x+(TARGET*z.sh0-z.y('sh', 5))/3)
            else: x = x*0
            for y in ADDS: sr['xsh'][y] = x
        z.sc, z.sr, z.v, z.p5, z.p10, z.x = sc, sr, v, p5, p10, x; z.t5 = float(np.ravel(s.value('y5'))[0]); return z
    def zone(z, odds=None, idea=0., pv=None):
        s, sc, G = z.s, z.sc, z.G; F = dict(rev=None); q = s.odds if odds is None else np.array(odds, float)/sum(odds); w = 1+sc['wacc']; e5 = np.array(s.value('e5')); net = z.y('cash', 5)-z.y('debt', 5)+sc['other_claims']; at = lambda k: np.maximum(.01, (k*e5+net)/z.y('sh', 5))
        pv = z.idea() if pv is None else pv; V = [z.v+sc['w_exit']*(at(k)-at(1))/w**z.t5 for k in (G['zl'], 1, G['zh'])]; mix = lambda a, b: (1-idea)*float(a@q)+idea*b
        fair = [mix(a, pv) for a in V]; top = min(fair[2], mix(z.p5, pv*float(w[1])**z.t5)/(1+G['zr'])**z.t5); return dict(cases=[round(float(a), 2) for a in z.v], weighted=round(fair[1], 2), start=[round(min(fair[0], top*(1-G['mos'])), 2), round(top, 2)])
    def idea(z):                                    # the BigIdea and Frontier tabs in one line: they use the bull's prices
        f = z.s.m.c['frontier']; b = lambda k: float(z.y(k, 10)[2]); rev = (2000*b('px_us')+9000*b('pt_us'))/1000*float(np.ravel(z.sc['usd'])[0]); return (rev*f['margin']*f['mult']+f['net_cash'])/f['shares']/float(1+z.sc['wacc'][1])**10
def solve():
    z = Runs().solve(rounds=200); r = lambda a, n: [round(float(x), n) for x in a]
    o = dict(s5=r(z.sc['exit_s5'], 2), s10=r(z.sc['exit_s10'], 2), tm=r(z.sc['tm'], 3), px={n: r(z.sr['px_index'][1:, j], 4) for j, n in enumerate(CASES)}, new={n: r(z.sr['px_new'][1:, j], 4) for j, n in enumerate(CASES)}, xsh=r(z.x, 3)); (P/'solved.json').write_text(json.dumps(o, indent=1)+'\n'); print(json.dumps(o)); print('value', r(z.v, 2), 'FY31 price', r(z.p5, 2), 'FY36 price', r(z.p10, 2))
GUIDE = np.array([.25, .53, .70])                    # chance of 32 or more first operations in November and December 2026 in the bear, base and bull: data/spot_check.md, part 3
def tests():
    z = Runs(); s = z.s; O = np.array(s.odds); pr = s.price; out = []; fxr = float(np.ravel(s.scalars['usd'])[0]); od = lambda o: ' / '.join(f'{100*x:.0f}' for x in o/o.sum())
    yrs = np.arange(11)[:, None]; pace = lambda f: (lambda v: v*f**yrs); part = lambda f, js, y0=1: (lambda v: np.where((yrs >= y0) & np.isin(np.arange(3), js), v*f, v)); usd = lambda k: dict(usd=fxr*k, fix=lambda v: v*(1+.4*(k-1)))
    def press(v): w = v.copy(); w[3:, 1:] = v[2, 1:]+.5*(v[3:, 1:]-v[2, 1:]); return w
    flat = lambda x: (lambda v: np.column_stack([v[:, 0], np.full(11, x), v[:, 2]])); buyer = lambda w: dict(w_cust=w, w_dcf=(1-w)/2, w_exit=(1-w)/2); fixed = lambda *m: dict(mult=lambda f, y: np.array(m, float))
    lab = lambda st: 'Buy more' if pr <= st[0] else 'Start buying' if pr <= st[1] else 'Watch' if pr <= 1.25*st[1] else 'Avoid'
    D = sorted(float(r['price_to_sales']) for r in __import__('csv').DictReader(open(P/'deals.csv')) if r['target'] != 'Integrum'); DM = float(np.median(D)); T10 = [r for r in __import__('csv').DictReader(open(P/'tiny_peers.csv'))]; tv = [float(r['ev_m'])/float(r['sales_12m_m']) for r in T10]; TM, NM = float(np.median(tv)), float(np.median(tv[:3]))
    OWN = float(np.median([float(r['EV/sales']) for r in __import__('csv').DictReader(open(P/'industry_peers.csv'))]))
    T = [('now', 'Model as it stands', {}, {}, {}), ('idea3', 'The big idea counted at 3%', {}, {}, dict(idea=.03)), ('idea1', 'The big idea counted at 1%', {}, {}, dict(idea=.01)),
      ('g_lo', 'First operations grow about 5 points a year slower, everywhere and in every case', dict(reach=pace(.955), ops_ot=pace(.955)), {}, {}), ('g_hi', 'First operations grow about 5 points a year faster', dict(reach=pace(1.045), ops_ot=pace(1.045)), {}, {}),
      ('blip', 'Base: first operations stay at 127 and 68 for ever, running costs stay at 90', dict(reach=flat(127/6500), pay=flat(1.), ops_ot=flat(68.), fix=flat(90.)), {}, {}),
      ('half', 'The waiting pool is 3,250, not 6,500: the same start, then it runs down', dict(pool0=3250., reach=lambda v: 2*v), {}, {}),
      ('med', 'No case gets better payer access than the bear', dict(pay=lambda v: v[:, [0, 0, 0]]), {}, {}), ('code', 'The base case gets the payer access of the bull: most insurers pay, with a billing code', dict(pay=lambda v: v[:, [0, 2, 2]]), {}, {}), ('code29', 'The base case gets the payer access of the bull, but only from FY29: a billing code cannot come much sooner', dict(pay=lambda v: np.where((yrs >= 3) & (np.arange(3) == 1), v[:, [2, 2, 2]], v)), {}, {}),
      ('press', 'A press-fit rival is approved in 2028: it takes half of US growth from then, and prices fall 10%, in base and bull', dict(reach=press, px_us=part(.9, [1, 2], 3)), {}, {}), ('ukr', 'Twenty first operations a year fewer outside the US in base and bull (no Ukraine)', dict(ops_ot=lambda v: v-np.where(yrs >= 1, [0, 20, 20], 0)), {}, {}),
      ('price', 'US income per patient 10% lower from FY28 in every case', dict(px_us=part(.9, [0, 1, 2], 2)), {}, {}), ('parts', 'Parts for earlier patients bring half of what I assume', dict(pt_us=part(.5, [0, 1, 2])), {}, {}), ('study', 'Study income stops now', dict(study=part(0., [0, 1, 2])), {}, {}),
      ('cost', 'Running costs 10% higher from FY28 in base and bull', dict(fix=part(1.1, [1, 2], 2)), {}, {}), ('cost5h', 'Running costs 5% higher from FY28 in base and bull', dict(fix=part(1.05, [1, 2], 2)), {}, {}), ('cost5l', 'Running costs 5% lower from FY28 in base and bull', dict(fix=part(.95, [1, 2], 2)), {}, {}), ('cogs', 'Product cost 3 points more of sales', dict(cog=lambda v: v+.03), {}, {}), ('fxd', f'The dollar falls 10%, to {fxr*.9:.2f} kronor', usd(.9), {}, {}), ('fxu', f'The dollar rises 10%, to {fxr*1.1:.2f} kronor', usd(1.1), {}, {}),
      ('fxold', 'The dollar goes back to its average of the last twelve months, 9.46 kronor', usd(9.464/fxr), {}, {}), ('peers', f'Base and bull sell at the middle of the 14 limb and bone companies today, {OWN:.2f} times sales, the bear at half', {}, fixed(OWN/2, OWN, OWN), {}), ('tinyall', f'Every case sells at the middle of ten tiny device companies, {TM:.2f} times sales', {}, fixed(TM, TM, TM), {}), ('nordic', f'Base and bull sell at the middle of the three Nordic ones, {NM:.2f} times, the bear at half', {}, fixed(NM/2, NM, NM), {}), ('norat', 'The formula without the industry ratio', {}, dict(ratio=1.), {}),
      ('dealmid', f'Base and bull sell at the middle of six device deals, {DM:.1f} times sales, the bear at half', {}, fixed(DM/2, DM, DM), {}), ('nobuy', 'No buyer', buyer(0.), {}, {}), ('buy25', 'A buyer within five years at 25%, the odds the reviewer would use', buyer(.25), {}, {}), ('buy2', 'A buyer within five years is twice as likely: 36%', buyer(.36), {}, {}),
      ('odd0', 'Odds of the count without my shift: 50 / 30 / 20', {}, {}, dict(odds=(.5, .3, .2))), ('oddr', 'Odds of the rough sum: 43 / 40 / 17', {}, {}, dict(odds=(.43, .40, .17))), ('r10', 'Discount rate 10%', dict(wacc=.10), {}, {}), ('r14', 'Discount rate 14%', dict(wacc=.14), {}, {}),
      ('raise', 'No extra shares beyond the cash plan', {}, dict(sell=False), {}), ('dcf', 'Cash flows alone', dict(w_dcf=1., w_exit=0., w_cust=0.), {}, {}),
      ('good', f'After a good report on 11 February 2027: odds {od(O*GUIDE)}', {}, {}, dict(odds=O*GUIDE)), ('weak', f'After a weak report: odds {od(O*(1-GUIDE))}', {}, {}, dict(odds=O*(1-GUIDE)))]
    for k, l, ch, sv, zo in T:
        try: z.solve(ch, **sv, rounds=200)
        except Exception as e: print(k, 'failed', repr(e)); raise
        r = z.zone(**zo); r.update(key=k, label=l, signal=lab(r['start']), sales31=round(float(z.y('rev', 5)[1]), 1), mult=[round(float(x), 2) for x in z.sc['exit_s5']]); out.append(r); print(f"{k:8s} {r['cases']} fair {r['weighted']} start {r['start']} {r['signal']:12s} base sales FY31 {r['sales31']} x{r['mult']}")
    d = 1.12**(50/365.25)                            # from 23 December 2026 to 11 February 2027
    for k, src, l in (('goodx', 'good', 'The same good report, in money of 11 February 2027'), ('weakx', 'weak', 'The same weak report, in money of 11 February 2027')):
        a = next(x for x in out if x['key'] == src); out.append({**a, 'key': k, 'label': l, 'cases': [round(x*d, 2) for x in a['cases']], 'weighted': round(a['weighted']*d, 2), 'start': [round(x*d, 2) for x in a['start']], 'signal': lab([x*d for x in a['start']])}); print(k, out[-1]['start'], out[-1]['signal'])
    n = out[0]; pub = s.pub['zone']['start']; print('chance of a good report', round(float(O@GUIDE), 3), '| published range', pub[0], pub[2]); assert abs(n['start'][0]-pub[0]) < .04 and abs(n['start'][1]-pub[2]) < .04, 'published range not reproduced: run --solve and build first'
    (P/'reruns.json').write_text(json.dumps(dict(rows=out), indent=1, default=float)+'\n')
if __name__ == '__main__': big_stack(solve if '--solve' in sys.argv else tests)
