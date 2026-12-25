"""Reruns every formula of the AMPX model with one change at a time, the share price path solved again each time, and writes data/processed/reruns.json for the WhatIf tab.
Uses shared/strict/evaluator.py; nothing in shared/ is changed. Run it, then rebuild."""
import sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict')]
from evaluator import *
sys.path.insert(0, str(Path(__file__).resolve().parent)); import path as PATH
def main():
    s = Workbook('AMPX'); s.cases(); G = {k: s.m.wb['Inputs'][v.split('!')[1].replace('$', '')].value for k, v in s.meta['G'].items() if k in ('zl', 'zh', 'zr', 'mos')}; c3 = np.arange(3)
    def case(ch, odds=None, link=False):
        sc, sr = s.pick({}, c3); sc = {k: v.copy() for k, v in sc.items()}; sr = {k: np.array(v, float) for k, v in sr.items()}
        for k, f in ch.items(): d = sc if k in sc else sr; d[k] = np.asarray(f(d[k].copy()) if callable(f) else np.broadcast_to(np.asarray(f, float), d[k].shape), float)
        if link:                                       # the EBITDA test: 19.2 times EBITDA after stock pay, whatever the margin turns out to be
            with np.errstate(**QUIET): s.run(sc, sr, 3)
            sc['exit_s5'] = np.array(PATH.multiples(s))
        PATH.solve(s, sc, sr, 1e-4)
        with np.errstate(**QUIET):
            v = s.value('val'); net = s.row('cash', 5)-s.row('debt', 5)+sc['other_claims']; pv5 = s.value('pvexit'); p5 = s.value('p5'); at = lambda x: np.maximum(.01, (x*s.value('e5')+net)/s.row('sh', 5))/(1+sc['wacc'])**s.value('y5'); V = [v+sc['w_exit']*(at(x)-pv5) for x in (G['zl'], 1, G['zh'])]
        q = s.odds if odds is None else np.array(odds); y = float(s.value('y5')[0]); fair = [float(x@q) for x in V]; top = min(fair[2], float(p5@q)/(1+G['zr'])**y); low = min(fair[0], top*(1-G['mos']))
        return dict(cases=[round(float(x), 2) for x in v], weighted=round(float(v@q), 2), start=[round(low, 2), round(top, 2)], cash=[round(float(x)) for x in s.row('cash', 2)], rev31=[round(float(x)) for x in s.row('rev', 5)], ebm=[round(float(x), 3) for x in s.row('ebitda_adj', 5)/s.row('rev', 5)])
    def al(f, a=1):
        def g(v): v[a:] = f(v[a:]); return v
        return g
    P0 = ('p0_na', 'p0_eu', 'p0_ua', 'p0_ap'); scale = lambda x: {**{k: (lambda v, x=x: v*x) for k in P0}, 'c0': lambda v: v*x}; ones = lambda v: np.vstack([v[:1], np.full((1, 3), .5), np.ones((9, 3))])
    adv = {**scale(1), 'exit_s5': lambda v: v}
    OLD = [('Extra cost of clean US cells back to 20% to 30%', dict(na_f=np.array([[1, 1, 1], [1.08, 1.06, 1.05], [1.20, 1.15, 1.12], [1.28, 1.22, 1.18]]+[[1.30, 1.25, 1.20]]*7))), ('Price cut at a ceasefire back', dict(pp=np.array([.10, .08, .05]))), ('Makers absorb a different share by case', dict(pas=np.array([.77, .76, .85]))),
      ('Freight share flat at the end', dict(fr=np.array([[.11, .105, .095], [.10, .085, .075], [.09, .07, .055], [.085, .065, .05]]+[[.08, .065, .05]]*7))), ('Receivables fall as before', dict(ar_pct=np.array([[.35, .35, .35], [.33, .32, .33], [.30, .30, .31], [.29, .29, .29], [.28, .28, .28], [.28, .27, .26]]+[[.28, .26, .25]]*5))), ('Operating margin after year 10 of the base back to 7%', dict(tm=np.array([.02, .07, .15]))),
      ('Sales multiples back to 0.6, 1.7 and 3.0', dict(exit_s5=np.array([.6, 1.7, 3.0]))), ('Bear sold at even odds', dict(w_cust=np.array([.5, .15, .05]), w_dcf=np.array([.25, .425, .475]), w_exit=np.array([.25, .425, .475]))), ('Odds back to 65, 29 and 6', 'odds')]
    T = [('now', 'Model as it stands', {}, None), ('bear1', 'Bear case certain', {}, (1, 0, 0)), ('base1', 'Base case certain', {}, (0, 1, 0)), ('bull1', 'Bull case certain', {}, (0, 0, 1)),
      ('oldod', 'Odds of the first draft: 65%, 29% and 6%', {}, (.65, .29, .06)), ('wide', 'Odds of the wide list of 157: 66%, 26% and 8%', {}, (.66, .26, .08)), ('grow', 'Wide list, sales growth alone, profit ignored: 59%, 29% and 12%', {}, (.59, .29, .12)), ('rev', 'The reviewer\'s odds: 55%, 35% and 10%', {}, (.55, .35, .10)), ('kind', 'Kinder odds: 30%, 40% and 30%', {}, (.3, .4, .3)),
      ('peace', 'A lasting ceasefire by mid-2027, every case', dict(pc=ones), None), ('war', 'No ceasefire before 2037, every case', dict(pc=0.), None),
      ('p350', 'Starting price $350 per kWh, volume higher, same sales and margin', scale(350/501), None), ('p700', 'Starting price $700 per kWh, volume lower, same sales and margin', scale(700/501), None),
      ('ero0', 'Price premium never erodes, every case', dict(ero=0.), None), ('ero2', 'Price premium erodes 5 points a year faster, every case', dict(ero=al(lambda x: x+.05)), None),
      ('us0', 'US volume grows half as fast, every case', dict(g_na=lambda v: v*.5), None), ('us+', 'US volume grows half as fast again, every case', dict(g_na=lambda v: np.where(v > 0, v*1.5, v)), None), ('eu+', 'Other European volume grows half as fast again, every case', dict(g_eu=lambda v: np.where(v > 0, v*1.5, v)), None),
      ('gm+', 'Gross margin 5 points higher from 2027, sales multiple held', dict(fr=al(lambda x: x-.05)), None), ('gm-', 'Gross margin 5 points lower from 2027, sales multiple held', dict(fr=al(lambda x: x+.05)), None), ('gme+', 'Gross margin 5 points higher from 2027, 19 times EBITDA held', dict(fr=al(lambda x: x-.05)), None, True), ('gme-', 'Gross margin 5 points lower from 2027, 19 times EBITDA held', dict(fr=al(lambda x: x+.05)), None, True), ('china', 'Cells cost 10% more from 2027: Chinese supply is cut off', dict(eff=al(lambda x: x*1.1)), None),
      ('nwc', 'Receivables stay at 36% of sales, every case', dict(ar_pct=.36), None), ('naf', 'Clean US cells cost 25% more, not 12%', dict(na_f=lambda v: 1+(v-1)*25/12), None), ('pp', 'A ceasefire also cuts every price by 8%', dict(pp=.08), None), ('sale50', 'The bear is sold at even odds, as in the first draft', dict(w_cust=np.array([.5, .15, .05]), w_dcf=np.array([.25, .425, .475]), w_exit=np.array([.25, .425, .475])), None), ('raise0', 'No planned share sale, only when cash runs short', dict(eq_raise=0.), None), ('raise2', 'Planned share sale of $100M in 2027', dict(eq_raise=lambda v: v*2), None), ('grant', 'All of the $74.8M grant arrives as money to keep', dict(other_claims=87.8), None),
      ('x_lo', 'Buyers in 2031 pay a quarter less', dict(exit_s5=lambda v: v*.75), None), ('x_hi', 'Buyers in 2031 pay half more', dict(exit_s5=lambda v: v*1.5), None), ('x_dr', 'Buyers in 2031 pay 3.5 times sales in base and bull, as for AeroVironment', dict(exit_s5=np.array([.6, 3.5, 3.5])), None), ('x_hot', 'Buyers in 2031 pay 7 times sales in base and bull, as for Ondas today', dict(exit_s5=np.array([.6, 7, 7.])), None),
      ('r10', 'Discount rate 10%', dict(wacc=.10), None), ('r14', 'Discount rate 14%', dict(wacc=.14), None), ('nosale', 'No odds of a sale of the company', dict(w_dcf=.5, w_exit=.5, w_cust=0.), None),
      ('broker', 'Bull certain, and buyers in 2031 pay half more', dict(exit_s5=lambda v: v*1.5), (0, 0, 1))]
    out = []; lab = lambda r: 'Start buying or better' if s.price <= r['start'][1]+.005 else 'Watch' if s.price <= 1.25*r['start'][1] else 'Avoid'
    for k, l, ch, od, *ln in T: r = case(ch, od, bool(ln)); r['signal'] = lab(r); out.append(dict(key=k, label=l, **r)); print(f"{k:8s} {r['cases']} w {r['weighted']} start {r['start']} {r['signal'][:5]} rev31 {r['rev31']} m {r['ebm']}")
    now = out[0]; z = s.pub['zone']['start']; print('published', z); assert abs(now['start'][1]-z[2]) < .03 and abs(now['start'][0]-z[0]) < .03, 'published range not reproduced'
    first = lambda f, n: next((round(float(x), 3) for x, l in f if l in n), None); OK = ('Watch', 'Start buying or better')
    W = [(b, lab(case({}, (.64*(1-b)/.93, .29*(1-b)/.93, b)))) for b in np.arange(.07, 1.001, .01)]; bw, bs = first(W, OK), first(W, OK[1:]); print('bull odds: Watch from', bw, 'Start from', bs)
    X = [(x, lab(case(dict(exit_s5=lambda v: np.array([v[0], v[1]*x, v[2]*x]))))) for x in np.arange(1, 14, .5)]; mw, ms = first(X, OK), first(X, OK[1:]); print('multiples x: Watch from', mw, 'Start from', ms)
    walk = []; ch = {}; od = None                       # from the new model back to the first draft, one step at a time
    prev = now['weighted']
    for lab_, c_ in OLD:
        if c_ == 'odds': od = (.65, .29, .06)
        else: ch.update(c_)
        r = case(ch, od); walk.append(dict(step=lab_, cases=r['cases'], weighted=r['weighted'], start=r['start'], effect=round(prev-r['weighted'], 2))); prev = r['weighted']; print('walk', walk[-1])
    f = lambda od: case({}, od); l = np.array((.01, .15, .60)); o = s.odds*l; c = float(o.sum()); w, x = o/c, (s.odds-o)/(1-c); a, b = f(w), f(x); EV = dict(chance=round(c, 3), win_odds=[round(float(i), 3) for i in w], lose_odds=[round(float(i), 3) for i in x], win=a['start'], lose=b['start'], win_w=a['weighted'], lose_w=b['weighted'], win_signal=lab(a), lose_signal=lab(b)); print('guide', EV)
    (R/'companies/AMPX/data/processed/reruns.json').write_text(json.dumps(dict(rows=out, walk=walk, bull_watch=bw, bull_start=bs, mult_watch=mw, mult_start=ms, guide=EV), indent=1))
big_stack(main)
