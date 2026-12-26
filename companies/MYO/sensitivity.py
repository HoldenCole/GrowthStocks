"""Works out what follows from the inputs by rule, and reruns the MYO model with one change at a time.
  python3 companies/MYO/sensitivity.py --solve    writes data/processed/solved.json: share price path (even steps to the case's own FY31 and FY36 prices), extra shares and their price, long-run margin, and whether the lender takes shares.
  python3 companies/MYO/sensitivity.py            writes data/processed/reruns.json for the WhatIf tab. In each rerun everything above is worked out again.
Uses the shared formula evaluator (shared/strict/evaluator.py). Nothing in shared/ is changed. Order: --solve, build, this, strict_test.py, build."""
import sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict'), str(R/'shared/scripts')]
import csv; import evaluator as E; from evaluator import *
from fair_multiple import look
P = R/'companies/MYO/data/processed'
TARGET = np.array([1.5, 1.3, 1.2]); FLOOR = .03; ADDS = (3, 4, 5); HALF = np.array([.5, 1, 1])
RULE = None      # the sale multiples of the Inputs tab, the same in 2031 and 2036
def even(a, b): return np.array([1.]+[1+(a-1)*i/5 for i in range(1, 6)]+[a+(b-a)*i/5 for i in range(1, 6)])
class Runs:
    def __init__(z):
        if not (P/'results.json').exists(): E.published = lambda t: dict(V=dict(val=dict.fromkeys(CASES, 0)), frontier={})
        z.s = s = Workbook('MYO'); z.c3 = np.arange(3); z.G = {k: s.m.wb['Inputs'][v.split('!')[1].replace('$', '')].value for k, v in s.meta['G'].items() if k in ('zl', 'zh', 'zr', 'mos')}
        sh = s.m.c['shares']; z.sh0 = sum(x[1] for x in sh['basic']); z.y = lambda k, i: np.array(s.row(k, i), float)
    def solve(z, ch={}, mult=RULE, rounds=80, sell=True):
        """ch: {input: value or function}. mult: function(formula multiples, year), or None for the multiples on the Inputs tab. Returns the inputs with everything that follows from them."""
        s = z.s; sc, sr = s.pick({}, z.c3); sc = {k: v.astype(float).copy() for k, v in sc.items()}; sr = {k: v.astype(float).copy() for k, v in sr.items()}
        for k, f in ch.items(): d = sc if k in sc else sr; d[k] = np.array(np.asarray(f(d[k]) if callable(f) else np.broadcast_to(f, d[k].shape), float))
        x = sr['xsh'][3].copy(); w = 1+sc['wacc']; last = None; conv = np.zeros(3)
        for it in range(rounds):
            with np.errstate(**QUIET): s.run(sc, sr, 3); v = np.array(s.value('val')); p5 = np.array(s.value('p5')); p10 = np.array(s.value('p10'))
            now = np.concatenate([v, p5, p10, x]); done = last is not None and np.abs(now-last).max() < 5e-4; last = now
            if done: break
            for yr, k in ((5, 'exit_s5'), (10, 'exit_s10')):
                g = z.y('rev', yr)/z.y('rev', yr-1)-1; g2 = z.y('rev', 6)/z.y('rev', 5)-1 if yr == 5 else g; gm, om = z.y('gp', yr)/z.y('rev', yr), z.y('ebit', yr)/z.y('rev', yr)
                z.form = np.array([look(g[j], g2[j], gm[j], om[j], 1.)['middle'] for j in range(3)]); sc[k] = sc[k] if mult is None else np.array(mult(z.form, yr), float)
            if 'tm' not in ch: sc['tm'] = np.maximum(FLOOR, z.y('ebit', 10)/z.y('rev', 10))
            path = np.column_stack([even(max(.01, p5[j]/s.price), max(.01, p10[j]/s.price)) for j in range(3)]); sr['px_index'] = .5*path+.5*np.nan_to_num(sr['px_index'], nan=1.); t5 = float(np.ravel(s.value('y5'))[0])
            sr['px_new'] = np.array([np.minimum(sr['px_index'][y], np.maximum(.01, v/s.price)*w**(t5-5+y)) if y in ADDS else np.ones(3) for y in range(11)])
            if it < 40: conv = (path[2]*s.price >= 1.15).astype(float)          # the lender takes shares in 2028 only if the path is then at $1.15 or more
            rep = np.zeros((11, 3)); rep[1:4] = np.outer([.875, 1.5, .625], 1-conv); sr['repay_cv'] = rep; cv = np.zeros((11, 3)); cv[2] = 3*conv; sr['conv_cv'] = cv
            x = np.maximum(0, x+(TARGET*z.sh0-z.y('sh', 5))/3) if sell else x*0
            for y in ADDS: sr['xsh'][y] = x
        else: print('   not settled', np.abs(now-last).max())
        z.sc, z.sr, z.v, z.p5, z.p10, z.x, z.conv = sc, sr, v, p5, p10, x, conv; z.t5 = float(np.ravel(s.value('y5'))[0]); return z
    def zone(z, odds=None, idea=0., pv=None):
        s, sc, G = z.s, z.sc, z.G; q = s.odds if odds is None else np.array(odds, float)/sum(odds); w = 1+sc['wacc']; e5 = np.array(s.value('e5')); net = z.y('cash', 5)-z.y('debt', 5)+sc['other_claims']; at = lambda k: np.maximum(.01, (k*e5+net)/z.y('sh', 5))
        pv = z.idea() if pv is None else pv; V = [z.v+sc['w_exit']*(at(k)-at(1))/w**z.t5 for k in (G['zl'], 1, G['zh'])]; mix = lambda a, b: (1-idea)*float(a@q)+idea*b
        fair = [mix(a, pv) for a in V]; top = min(fair[2], mix(z.p5, pv*float(w[1])**z.t5)/(1+G['zr'])**z.t5); return dict(cases=[round(float(a), 2) for a in z.v], weighted=round(fair[1], 2), start=[round(min(fair[0], top*(1-G['mos'])), 2), round(top, 2)])
    def idea(z): f = z.s.m.c['frontier']; return 400*f['margin']*f['mult']/f['shares']/float(1+z.sc['wacc'][1])**(z.t5+5)
def solve():
    z = Runs().solve(rounds=300); r = lambda a, n: [round(float(x), n) for x in a]
    o = dict(tm=r(z.sc['tm'], 3), px={n: r(z.sr['px_index'][:, j], 4) for j, n in enumerate(CASES)}, new={n: r(z.sr['px_new'][:, j], 4) for j, n in enumerate(CASES)}, xsh=r(z.x, 3), conv=[int(c) for c in z.conv]); (P/'solved.json').write_text(json.dumps(o, indent=1)+'\n'); print(json.dumps(o)); print('value', r(z.v, 2), 'FY31 price', r(z.p5, 2), 'FY36 price', r(z.p10, 2))
GUIDE = np.array([.10, .30, .55])                    # chance of a 2027 sales forecast of $50.0M or more in the bear, base and bull: data/spot_check.md, part 9
D = 1.12**(74/365.25)                                # from 24 December 2026 to about 8 March 2027
def lab(pr, st): return 'Buy more' if pr <= st[0] else 'Start buying' if pr <= st[1] else 'Watch' if pr <= 1.25*st[1] else 'Avoid'
def tests():
    z = Runs(); s = z.s; O = np.array(s.odds); pr = s.price; out = []; od = lambda o: ' / '.join(f'{100*x:.0f}' for x in o/o.sum()); yrs = np.arange(11)[:, None]; col = np.arange(3)
    part = lambda f, js=(0, 1, 2), y0=1: (lambda v: np.where((yrs >= y0) & np.isin(col, js), v*f, v)); put = lambda j, vals: (lambda v: np.column_stack([np.array(vals, float) if i == j else v[:, i] for i in range(3)])); base = lambda *a: put(1, a); pace = lambda f: (lambda v: v*f**yrs)
    flat = lambda *m: dict(mult=lambda f, y: np.array(m, float)); by = lambda g: dict(mult=lambda f, y: g(f)*HALF)
    def wts(buy=None, lend=None):
        b = np.array([.25]*3) if buy is None else np.full(3, buy); l = np.array([.25 if lend is None else lend, 0, 0]); return dict(w_buy=b, w_lend=l, w_cust=b+l, w_dcf=(1-b-l)/2, w_exit=(1-b-l)/2)
    z.solve(); r27, r28 = float(z.y('rev', 1)[1]), float(z.y('rev', 2)[1]); lo, hi = 1., 2.
    for _ in range(18):                              # how many more people the analysts' sales need
        k = (lo+hi)/2; z.solve(dict(a_ads=part(k, [1]), a_ref=part(k, [1])), rounds=30); lo, hi = (k, hi) if float(z.y('rev', 1)[1]) < 51.1 else (lo, k)
    kc = (lo+hi)/2; print('analysts need people added times', round(kc, 3), 'in 2027')
    F = 'In every case: '
    T = [('now', 'Model as it stands: sold at 0.6 / 1.7 / 2.5 times sales', {}, {}, {}),
      ('root', 'Sale multiple by the guide\'s root: square root of 1.63 times the formula', {}, by(lambda f: np.sqrt(1.63*f)), {}), ('usual', 'Sale multiple by the guide\'s industry ratio: 0.79 times the formula', {}, by(lambda f: f*.47**(1/3)), {}), ('form', 'Sale multiple by the formula alone', {}, by(lambda f: f), {}),
      ('m16', 'Base sells at 1.6 times sales: the second reader\'s list without iRhythm and Novocure', {}, flat(.6, 1.6, 2.5), {}), ('m143', 'Base and bull sell at 1.43 times sales: the middle of all 15', {}, flat(.6, 1.43, 1.43), {}), ('old33', 'My first rule, now dropped: 0.33 times the formula, the bear at half', {}, by(lambda f: .33*f), {}), ('tiny', 'Sale multiple of tiny device companies: 0.26 times the formula, the bear at half', {}, by(lambda f: .26*f), {}), ('today', 'Every case sells at today\'s 1.04 times sales, leases counted', {}, flat(1.04, 1.04, 1.04), {}),
      ('bullnp', 'Bull: private plans never pay more often than today', dict(pay=put(2, [1]*11)), {}, {}), ('late5', F+'late-paid claims bring only 0.5 a year', dict(old=lambda v: np.where(yrs >= 1, .5, v)), {}, {}), ('lease8', 'Leases taken off the 2031 price are 7.8, as today, not 4.0', dict(other_claims=-7.8), {}, {}),
      ('deal06', 'Every case sells at 0.6 times sales, the price of Nevro', {}, flat(.6, .6, .6), {}), ('deal11', 'Every case sells at 1.1 times sales, the price of Hanger', {}, flat(1.1, 1.1, 1.1), {}), ('deal25', 'Every case sells at 2.5 times sales, the price of IRRAS', {}, flat(2.5, 2.5, 2.5), {}),
      ('ref600', 'Base: 600 people added a quarter for ever, 108 of them referred, as in the third quarter', dict(a_ads=base(540, *[1968]*10), a_ref=base(140, *[432]*10)), {}, {}), ('flat', 'Base: clinics refer 140 a quarter for ever, the pace of October', dict(a_ref=base(140, *[560]*10)), {}, {}), ('reflo', 'Base: clinics refer 25% fewer people from 2027', dict(a_ref=part(.75, [1])), {}, {}), ('refhi', 'Base: clinics refer 25% more people from 2027', dict(a_ref=part(1.25, [1])), {}, {}),
      ('fun_lo', F+'people added grow about 5 points a year slower', dict(a_ads=pace(.955), a_ref=pace(.955)), {}, {}), ('fun_hi', F+'people added grow about 5 points a year faster', dict(a_ads=pace(1.045), a_ref=pace(1.045)), {}, {}), ('conv', F+'10% fewer orders for each person added', dict(cv_ads=part(.9), cv_ref=part(.9)), {}, {}),
      ('cons', f'Base: 2027 sales reach the analysts\' 51.1. This needs {100*(kc-1):.0f}% more people added each year than I assume', dict(a_ads=part(kc, [1]), a_ref=part(kc, [1])), {}, {}),
      ('fee', F+'the Medicare fee falls by a third in 2028, and private plans and clinics follow', dict(px_us=part(.667, y0=2), in_rev_op=part(.667, y0=2)), {}, {}), ('fee2', F+'the same cut, but only on Medicare\'s own payments (about 72% of direct sales)', dict(px_us=part(.76, y0=2)), {}, {}), ('cover', F+'a written Medicare policy in 2028 stops 40% of direct orders', dict(pay=part(.6, y0=2)), {}, {}), ('priv', F+'private Medicare plans stop paying in 2028 (about 23% of direct orders)', dict(pay=part(.77, y0=2)), {}, {}), ('both', F+'the fee cut and the narrower policy together', dict(px_us=part(.667, y0=2), in_rev_op=part(.667, y0=2), pay=part(.6, y0=2)), {}, {}),
      ('cost5h', F+'field, research and general costs 5% higher from 2027', dict(fld=part(1.05), rdc=part(1.05), gna=part(1.05)), {}, {}), ('cost5l', F+'the same costs 5% lower from 2027', dict(fld=part(.95), rdc=part(.95), gna=part(.95)), {}, {}),
      ('old', 'Bear with my first costs: the board hardly reacts', dict(fld=put(0, [3.1, 12.0, 10.5, 10.2, 10.3, 10.5, 10.7, 11, 11.3, 11.6, 11.9]), rdc=put(0, [1.7, 6.2, 4.8, 4.5, 4.5, 4.6, 4.7, 4.8, 4.9, 5.0, 5.1]), gna=put(0, [2.7, 11.2, 10.0, 9.6, 9.6, 9.7, 9.8, 10, 10.2, 10.4, 10.6])), {}, {}), ('bmar', 'Bull with my first costs after 2031: the margin reaches 28%', dict(fld=put(2, [3.2, 13.8, 16.2, 19, 22, 25, 28, 31, 34, 36.5, 39]), rdc=put(2, [1.7, 7.4, 8.4, 9.4, 10.5, 11.6, 12.7, 13.8, 14.9, 16, 17]), gna=put(2, [2.7, 12.4, 13.8, 15.3, 17, 18.7, 20.4, 22, 23.6, 25.2, 26.8])), {}, {}),
      ('brec', 'Bear worth what past small loss-makers were worth (0.31 of the price after five years)', {}, {}, dict(bear=True)),
      ('draw', F+'the second $5M of the loan is drawn in 2027, and $5M less is raised with shares', dict(draw_ln=lambda v: np.where(yrs == 1, 5., v), repay_ln=lambda v: v+np.where(yrs == 1, 1.46, np.where(yrs == 2, 2.5, np.where(yrs == 3, 1.04, 0))), eq_plan=lambda v: np.where(yrs == 1, v-5, v)), {}, {}), ('big15', 'Base: the 2027 share sale is $15M, not $9M', dict(eq_plan=base(0, 15, 6, *[0]*8)), {}, {}), ('d10', F+'shares are sold 10% under the market, not 25%', dict(disc=.10), {}, {}), ('d40', F+'shares are sold 40% under the market', dict(disc=.40), {}, {}),
      ('nolend', 'The lender never steps in', wts(lend=0.), {}, {}), ('lend50', 'The lender steps in half of the time in the bear', wts(lend=.5), {}, {}), ('zero', 'The lender steps in and shareholders get nothing', dict(lend_ps=0.), {}, {}), ('nobuy', 'No buyer', wts(buy=0.), {}, {}), ('buy40', 'A buyer within five years at 40%', wts(buy=.4), {}, {}),
      ('odd0', 'Odds of the count without my shift: 45 / 30 / 25', {}, {}, dict(odds=(.45, .30, .25))), ('odd2', 'Odds of the second outside reader: 40 / 45 / 15', {}, {}, dict(odds=(.40, .45, .15))), ('bull15', 'Bull at 15%, bear at 55%', {}, {}, dict(odds=(.55, .30, .15))), ('r10', 'Discount rate 10%', dict(wacc=.10), {}, {}), ('r14', 'Discount rate 14%', dict(wacc=.14), {}, {}), ('idea4', 'The big idea counted at 4%', {}, {}, dict(idea=.04)), ('dcf', 'Cash flows alone', dict(w_dcf=1., w_exit=0., w_cust=0.), {}, {}),
      ('good', f'After a good report: odds {od(O*GUIDE)}', {}, {}, dict(odds=O*GUIDE)), ('weak', f'After a weak report: odds {od(O*(1-GUIDE))}', {}, {}, dict(odds=O*(1-GUIDE)))]
    for k, l, ch, sv, zo in T:
        z.solve(ch, **sv, rounds=300); zo = dict(zo)
        if zo.pop('bear', 0): b5 = .31*pr; z.v = z.v.copy(); z.p5 = z.p5.copy(); z.v[0] = b5/1.12**z.t5; z.p5[0] = b5
        r = z.zone(**zo); r.update(key=k, label=l, signal=lab(pr, r['start']), sales27=round(float(z.y('rev', 1)[1]), 1), sales31=round(float(z.y('rev', 5)[1]), 1), mult=[round(float(x), 2) for x in z.sc['exit_s5']]); out.append(r); print(f"{k:8s} {r['cases']} fair {r['weighted']} start {r['start']} {r['signal']:12s} base sales {r['sales27']} {r['sales31']} x{r['mult']}")
    for k, src, l in (('goodx', 'good', 'The same good report, in money of 8 March 2027'), ('weakx', 'weak', 'The same weak report, in money of 8 March 2027')):
        a = next(x for x in out if x['key'] == src); st = [round(x*D, 2) for x in a['start']]; out.append({**a, 'key': k, 'label': l, 'cases': [round(x*D, 2) for x in a['cases']], 'weighted': round(a['weighted']*D, 2), 'start': st, 'signal': lab(pr, st)}); print(k, st, out[-1]['signal'])
    n = out[0]; pub = s.pub['zone']['start']; print('chance of a good report', round(float(O@GUIDE), 3), '| published range', pub[0], pub[2]); assert abs(n['start'][0]-pub[0]) < .02 and abs(n['start'][1]-pub[2]) < .02, 'published range not reproduced: run --solve and build first'
    (P/'reruns.json').write_text(json.dumps(dict(rows=out), indent=1, default=float)+'\n')
if __name__ == '__main__': big_stack(solve if '--solve' in sys.argv else tests)
