"""Reruns every formula of the SEYE model with one change at a time and writes data/processed/reruns.json, which the WhatIf tab shows.
Uses the shared formula evaluator (shared/strict/evaluator.py); nothing in shared/ is changed.
--path prints the price path that the model file should hold. Run it, then rebuild SEYE. --dry writes nothing."""
import sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict')]
from evaluator import *
N = 11; DISC = .10; CS = ('Bear', 'Base', 'Bull')
def main():
    s = Workbook('SEYE'); s.cases(); G = {k: s.m.wb['Inputs'][v.split('!')[1].replace('$', '')].value for k, v in s.meta['G'].items() if k in ('zl', 'zh', 'zr', 'mos')}; c3 = np.arange(3); odds0 = np.array(s.odds, float)
    carry = lambda: (s.value('dcf')+s.value('pvexit'))/2
    def settle(sc, sr, loops=60, cut=None):
        for i in range(loops):
            with np.errstate(**QUIET): s.run(sc, sr, 3); worth = carry(); worth[0] = s.value('val')[0]; t = s.value('y5')[0]-5+np.arange(N)
            w = np.maximum(worth[None, :]*(1+sc['wacc'])**t[:, None]/s.price, .001); w[1] = (1+w[1])/2; new = w*(1-DISC); new[0] = 1
            if cut: new[2, cut[0]] = w[2, cut[0]]*(1-cut[1])
            gap = np.abs(new/sr['px_index']-1).max(); sr['px_index'] = np.sqrt(new*sr['px_index'])
            if gap < .002: break
        return w
    def case(ch, odds=None, add=0., cut=None):
        sc, sr = s.pick({}, c3); sc = {k: v.astype(float).copy() for k, v in sc.items()}; sr = {k: v.astype(float).copy() for k, v in sr.items()}
        for k, f in ch.items(): d = sc if k in sc else sr; assert k in d, k; d[k] = np.asarray(f(d[k]) if callable(f) else np.broadcast_to(f, d[k].shape), float).copy()
        g = 1-sc['w_cust']; live = np.array([0, 1, 1]); sc['w_dcf'] = sc['w_exit'] = g/2*live
        if ch: settle(sc, sr, cut=cut)
        def ends(z):                                                            # value with every multiple moved by z
            a = {**sc, **{k: sc[k]*z for k in ('k0', 'k1', 'k2', 'exit_eb5', 'exit_s5')}}
            with np.errstate(**QUIET): s.run(a, sr, 3); v = s.value('val').copy(); return np.maximum(v, v[0])              # a losing company is sold: never worth less than the forced sale
        V = [ends(G['zl']), None, ends(G['zh'])]
        with np.errstate(**QUIET): s.run(sc, sr, 3); V[1] = np.maximum(s.value('val'), s.value('val')[0]); p5 = np.maximum(s.value('p5'), s.value('p5')[0]); cv = carry().copy(); y = float(s.value('y5')[0])
        q = odds0 if odds is None else np.array(odds, float); w = sc['wacc'][1]; fair = [float(x@q)+add for x in V]; px5 = float(p5@q)+add*(1+w)**y; top = min(fair[2], px5/(1+G['zr'])**y)
        return dict(cases=[round(float(x), 1) for x in V[1]], carry=[round(float(x), 1) for x in cv], weighted=round(fair[1], 1), fair=round(fair[1], 1), start=[round(float(min(fair[0], top*(1-G['mos']))), 1), round(float(top), 1)], sales26=[round(float(x), 1) for x in s.row('rev', 0)], sales31=[round(float(x)) for x in s.row('rev', 5)], cash28=[round(float(x)) for x in s.row('cash', 2)])
    if '--path' in sys.argv:
        sc, sr = s.pick({}, c3); sr = {k: v.astype(float).copy() for k, v in sr.items()}; sc = {k: v.astype(float).copy() for k, v in sc.items()}; w = settle(sc, sr)
        print('PATH = {'+', '.join(f"'{n}': {[1]+[round(float(x), 4) for x in w[1:, j]]}" for j, n in enumerate(CS))+'}'); return
    def cols(js, f, a=1):                                                       # change the years from a onward in the named cases
        def g(v):
            v = v.copy()
            for j in js: v[a:, j] = f(v[a:, j])
            return v
        return g
    bb = lambda f, a=1: cols((1, 2), f, a); ba = lambda f, a=1: cols((1,), f, a); bu = lambda f, a=1: cols((2,), f, a)
    row = lambda x: (lambda v: np.r_[np.array(x, float), [x[-1]]*(len(v)-len(x))][:len(v)]); shr = lambda f, a=1: dict(shr_eu=f(a), shr_na=f(a), shr_jk=f(a)); up = lambda z: (lambda a: bb(lambda x: x*z, a)); v3 = lambda *x: np.array(x, float); dec = lambda r0, g: (lambda x: r0*(1+g)**np.arange(1, len(x)+1))
    hold = lambda k: (lambda v: np.column_stack([v[:, 0], np.r_[v[:5, 1], np.maximum(v[5:, 1], v[4, 1])], v[:, 2]]))
    split = lambda L: dict(fee=lambda v: v*(50.14-L)/44.14, lic=lambda v: v*L/6)      # Q3 2026 software stays 50.1 in every case; only the split moves
    fxr = lambda z: dict(fxs=cols((0, 1, 2), lambda x: x*(1+.97*z)), fxc=cols((0, 1, 2), lambda x: x*(1+.35*z)))
    REVB = np.array([698, 858, 984, 1125, 1269, 1369, 1462, 1528, 1584, 1638.]); marg = lambda d: dict(fix=lambda v: np.column_stack([v[:, 0], v[:, 1], v[:, 2]-np.r_[0, REVB*d*np.r_[.25, .5, .75, 1, 1, 1, 1, 1, 1, 1]/1.018]]), tm=v3(.05, .12, .225+d))
    oldv = dict(shr_eu=bu(row([.225, .245, .26, .265, .27, .26, .255, .25, .245, .24])), shr_na=bu(row([.26, .33, .40, .43, .44, .43, .42, .41, .40, .39])), shr_jk=bu(row([.26, .28, .30, .31, .31, .30, .30, .29, .28, .28])))
    oldv['fix'] = lambda v: np.column_stack([v[:, 0], v[:, 1], v[:, 2]-np.r_[0, np.array([14, 41, 63, 93, 123, 154, 177, 185, 195, 200])*.745/1.018]])          # costs follow, so the margin stays
    both = lambda *ds: (lambda ks: {k: (lambda v, fs=[d[k] for d in ds if k in d]: __import__('functools').reduce(lambda x, f: f(x), fs, v)) for k in ks})({k for d in ds for k in d})
    T = [('now', 'Model as it stands', {}, {}),
      ('list', 'Odds exactly as the list of thirteen: 54/46/0', {}, dict(odds=(7/13, 6/13, 0))), ('old', 'The odds before the review: 40/45/15', {}, dict(odds=(.40, .45, .15))), ('hits', 'The good signs come (see catalysts): odds 20/50/30', {}, dict(odds=(.20, .50, .30))), ('slip', 'The bad signs come: odds 55/37/8', {}, dict(odds=(.55, .37, .08))),
      ('L0', 'None of the 50.1 of Q3 car software was one-off (fee 50)', split(0), {}), ('L12', '12 of it was one-off (fee 38), as in the first version', split(12), {}), ('L24', '24 of it was one-off (fee 26)', split(24), {}),
      ('fee44', 'The fee stays at SEK 44, base case', dict(fee=ba(lambda x: x*0+44)), {}), ('fee-11', 'The fee falls 11% a year like the rival\'s, base case', dict(fee=ba(dec(44, -.11))), {}), ('fee53', 'The fee is SEK 53, the low end of the order book, base and bull', dict(fee=bb(lambda x: x*0+53)), {}), ('fee76', 'The fee is SEK 76, the high end of the order book, base and bull', dict(fee=bb(lambda x: x*0+76)), {}),
      ('shr+', 'A fifth more cars in Europe, North America, Japan and Korea, base and bull', shr(up(1.2)), {}), ('shr-', 'A fifth fewer cars there, base and bull', shr(up(.8)), {}), ('bullold', 'Bull car volumes as before the review: 31% of cars in 2031, not 38%; costs follow', oldv, {}), ('gtlow', 'The same, and 24 of the 50.1 was one-off', both(oldv, split(24)), {}), ('hitsL0', 'The good signs come and none of the 50.1 was one-off', split(0), dict(odds=(.20, .50, .30))),
      ('na0', 'The 46-model North American order never comes, base case: share there stays at 22%, 46 starts fewer', dict(shr_na=ba(lambda x: np.minimum(x, .22)), starts=ba(row([36, 33, 38, 40, 34, 32, 30]))), {}), ('nalate', 'It slips one more year, base case', dict(shr_na=ba(row([.23, .24, .27, .31, .325, .33, .315, .305, .285, .275]))), {}),
      ('w50', '50 wins a year and no loss of share, base case', dict(wins=ba(lambda x: x*0+50), shr_eu=hold(0), shr_na=hold(0), shr_jk=hold(0)), {}), ('eng', 'Engineering fees shrink with waiting models as before the review (about 110, 97, 81, 71, 64), base case', dict(wfee=ba(lambda x: x*np.r_[1.03, .77, .67, .62, .62, np.full(5, .60)])), {}),
      ('fx+', 'Dollar and euro 10% dearer in kronor, all cases', fxr(.1), {}), ('fx-', 'Dollar and euro 10% cheaper, all cases', fxr(-.1), {}), ('fxq3', 'Exchange rates of the third quarter of 2026, all cases', dict(fxs=lambda v: v*0+1, fxc=lambda v: v*0+1), {}),
      ('fix+', 'Fixed cost 10% higher, base and bull', dict(fix=bb(lambda x: x*1.1)), {}), ('fix-', 'Fixed cost 10% lower, base and bull', dict(fix=bb(lambda x: x*.9)), {}), ('flat', 'Fixed cost held at 397 from 2028, base case: margin 26% in 2031, above every peer', dict(fix=ba(row([389]+[397]*9)), tm=v3(.05, .21, .225)), {}), ('nosave', 'None of the savings comes, base case', dict(fix=ba(lambda x: x+35)), {}),
      ('bm30', 'Bull margin 30% in 2031, as before the review', marg(.045), {}), ('bm20', 'Bull margin 20% in 2031', marg(-.055), {}),
      ('good', 'Three good things at once: fee stays at 44, a fifth more cars, fixed cost 10% lower, base case', dict(fee=ba(lambda x: x*0+44), **shr(lambda a: ba(lambda x: x*1.2, a)), fix=ba(lambda x: x*.9)), {}), ('bad', 'Three bad things at once: fee falls 11%, a fifth fewer cars, no savings, base case', dict(fee=ba(dec(44, -.11)), **shr(lambda a: ba(lambda x: x*.8, a)), fix=ba(lambda x: x+35)), {}),
      ('tm', 'Terminal margin 5 points higher in base and bull', dict(tm=v3(.05, .17, .275)), {}), ('eb7', 'Business sold at 7 times EBITDA in 2031, base and bull', dict(exit_eb5=7.), {}), ('eb10', 'Base sold at 10 times EBITDA in 2031, as before the review', dict(exit_eb5=v3(10, 10, 13)), {}), ('eb15', 'Business sold at 15 times EBITDA in 2031, base and bull', dict(exit_eb5=15.), {}),
      ('nolend', 'No lender in 2028: base sells shares at 30% under its worth', dict(draw_nb=ba(lambda x: x*0)), dict(cut=(1, .30))), ('nb14', 'The new bond costs 14%, base case', dict(rate_nb=ba(lambda x: x*0+.14)), {}),
      ('sale0', 'Bear: sold at the low price for certain, nothing left', dict(q0=v3(1, .4, .4), q1=v3(0, .4, .4), q2=v3(0, .2, .2)), {}), ('sale2', 'Bear: sold at the high price for certain', dict(q0=v3(0, .4, .4), q1=v3(0, .4, .4), q2=v3(1, .2, .2)), {}), ('nobid', 'No bid in base and bull', dict(w_cust=v3(1, 0, 0)), {}),
      ('bid30', 'A bid 30% above today\'s price within a year: 20% chance', {}, dict(bid=.2)), ('prog', 'The board\'s own bar: sales of 800 in 2027 and 925 in 2028, then the bull pace, in place of the bull case', dict(lic=lambda v: np.column_stack([v[:, 0], v[:, 1], v[:, 2]+np.r_[0, 97.3, np.full(9, 63.9)]])), {}),
      ('r10', 'Discount rate 10%', dict(wacc=.10), {}), ('r14', 'Discount rate 14%', dict(wacc=.14), {})]
    out = []
    for k, lab, ch, kw in T:
        kw = dict(kw); b = kw.pop('bid', 0); r = case(ch, **kw)
        if b: r = case(ch, add=b*(1.3*s.price/1.12-r['fair']))
        out.append(dict(key=k, label=lab, **r)); print(f"{k:7s} {r['cases']} carry {r['carry']} w {r['weighted']} start {r['start']} s26 {r['sales26']} sales31 {r['sales31']} cash28 {r['cash28']}")
    now = out[0]; print('published', s.pub['zone']['start']); assert abs(now['start'][1]-s.pub['zone']['start'][2]) < .2 and abs(now['start'][0]-s.pub['zone']['start'][0]) < .2, 'published range not reproduced'
    lab = lambda r: 'Start buying or better' if s.price <= r['start'][1] else 'Watch' if s.price <= 1.25*r['start'][1] else 'Avoid'
    for x in out: x['signal'] = lab(x)
    print({n: [x['key'] for x in out if x['signal'] == n] for n in ('Start buying or better', 'Watch', 'Avoid')})
    f = lambda b: case({}, odds=(odds0[0]*(1-b)/(1-odds0[2]), odds0[1]*(1-b)/(1-odds0[2]), b)); g = np.arange(odds0[2], 1.0001, .01)
    lim = dict(watch=next((round(float(b), 3) for b in g if lab(f(b)) != 'Avoid'), None), start=next((round(float(b), 3) for b in g if lab(f(b)) == 'Start buying or better'), None), fair=next((round(float(b), 3) for b in g if f(b)['fair'] >= s.price), None))
    print('bull odds for Watch, Start buying, fair value = price:', lim)
    if '--dry' not in sys.argv: (R/'companies/SEYE/data/processed/reruns.json').write_text(json.dumps(dict(rows=out, bull_odds=lim), indent=1))
big_stack(main)
