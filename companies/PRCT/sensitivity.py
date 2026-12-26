"""Reruns every formula of the PRCT model with one change at a time and writes data/processed/reruns.json, which the WhatIf tab shows.
Uses the shared formula evaluator (shared/strict/evaluator.py); nothing in shared/ is changed. In each rerun the share price path is redrawn through that rerun's own 2031 and 2036 prices, and the 2031 and 2036 multiples follow shared/scripts/fair_multiple.py, with the industry ratio, at that rerun's own growth and margins, unless the test is about the multiples. New shares and stock pay count at the lower of the path and the case's own worth, as in model.py. Run it, then rebuild PRCT."""
import sys, json; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict'), str(R/'shared/scripts'), str(Path(__file__).parent)]
from evaluator import *
from fair_multiple import look, peers
RATIO = peers(R/'companies/PRCT/data/processed/industry_peers.csv')[0]; OWN = .892          # Procept's own EV / sales today against the formula, same pages and same day as the peers
import model as M
GUIDE = np.array([.10, .50, .90])                       # chance that the first 2027 sales guide has a middle of 470 or more in the bear, base and bull case (judgment)
W = 1+M.WACC
def path(j, a, b, w): l = [a/(1+w)**(5-i) for i in range(1, 6)]; return np.array([1., l[0]**.5, *l[1:]]+[a*(b/a)**(i/5) for i in range(1, 6)])
def main():
    s = Workbook('PRCT'); s.cases(); G = {k: s.m.wb['Inputs'][v.split('!')[1].replace('$', '')].value for k, v in s.meta['G'].items() if k in ('zl', 'zh', 'zr', 'mos')}; c3 = np.arange(3); K = M.FIT[0]
    def rule(sr, k=1.):
        r, g = [np.array([s.row(q, i) for i in range(11)]) for q in ('rev', 'gp')]; e = np.array([s.row('ebit', i)+s.row('sbc', i)-sr['sn'][i]-sr['lu'][i] for i in range(11)]); out = []      # all planned stock pay as a cost: see ExitCheck
        for y in (5, 10): n = min(y+1, 10); out.append(np.array([round(look(r[y, j]/r[y-1, j]-1, r[n, j]/r[n-1, j]-1, g[y, j]/r[y, j], e[y, j]/r[y, j], RATIO)['middle']*(.8 if j == 0 else 1)*np.broadcast_to(k, 3)[j], 2) for j in range(3)]))
        return out
    def case(ch, odds=None, free=True, mf=1., sell=True):
        sc, sr = s.pick({}, c3); sc = {k: v.astype(float).copy() for k, v in sc.items()}; sr = {k: v.astype(float).copy() for k, v in sr.items()}
        for k, f in ch.items(): d = sc if k in sc else sr; d[k] = np.array(np.asarray(f(d[k]) if callable(f) else np.broadcast_to(f, d[k].shape), float))
        go = bool(ch) or bool(np.any(np.array(mf) != 1)) or not sell; XS = np.array([sr['eq_raise'][4, j]/(s.price*sr['px_index'][4, j]) for j in range(3)])*(1 if sell else 0)
        for _ in range(16 if go else 1):
            with np.errstate(**QUIET): s.run(sc, sr, 3); v = s.value('val'); p5 = s.value('p5'); p10 = s.value('p10')
            if go:
                if free: sc['exit_s5'], sc['exit_s10'] = rule(sr, mf)
                if 'sale_x' not in ch: sc['sale_x'] = np.array([float(sc['exit_s5'][0]), 0., 0.])          # the bear is sold at its own 2031 multiple
                pp = np.column_stack([path(j, max(.02, p5[j]/s.price), max(.02, p10[j]/s.price), sc['wacc'][j]) for j in range(3)])
                for y in range(1, 11): pp[y] = np.minimum(pp[y], np.maximum(.02, v/s.price)*(1+sc['wacc'])**y)
                for y in (4, 5): sr['eq_raise'][y] = XS*s.price*pp[y]
                sr['px_index'] = pp
        net = s.row('cash', 5)-s.row('debt', 5)+sc['other_claims']; pv5 = s.value('pvexit'); at = lambda x: np.maximum(.01, (x*s.value('e5')+net)/s.row('sh', 5))/(1+sc['wacc'])**s.value('y5'); V = [v+sc['w_exit']*(at(x)-pv5) for x in (G['zl'], 1, G['zh'])]
        q = s.odds if odds is None else np.array(odds)/sum(odds); y = float(s.value('y5')[0]); fair = [float(x@q) for x in V]; top = min(fair[2], float(p5@q)/(1+G['zr'])**y)
        main.last = dict(rev30=s.row('rev', 4).copy(), rev31=s.row('rev', 5).copy(), m31=(s.row('ebit', 5)/s.row('rev', 5)).copy())
        return dict(cases=[round(float(x), 1) for x in v], weighted=round(float(v@q), 1), start=[round(min(fair[0], top*(1-G['mos'])), 1), round(top, 1)], cap=bool(top < fair[2]))
    def one(j):
        def make(x):
            def g(v): v = v.copy(); v[:, j] = x(v[:, j]) if callable(x) else x; return v
            return g
        return make
    bear, base, bull = one(0), one(1), one(2); yrs = lambda f, a=1: (lambda v: np.vstack([v[:a], f(v[a:])])); all_ = lambda f, a=1: yrs(f, a)
    sale = lambda x, be=.30: (lambda a: dict(w_cust=a, w_dcf=(1-a)/2, w_exit=(1-a)/2))(np.array([be, x, x])); od = lambda o: '/'.join(f'{100*x:.0f}' for x in o/o.sum()); O = np.array(s.odds); ser = {x[0]: x[4] for x in M.config()['series']}; bu = lambda k: ser[k]['Bull']
    ph = np.array([.20, .42, .70])
    F = lambda *v: np.array([*v]+[v[-1]]*(11-len(v)))
    T = [('now', 'Model as it stands', {}, {}),
      ('use60', 'Use rises to 6.0 a month by 2029 in base', dict(use=base(F(5.34, 5.5, 5.75, 6.0))), {}), ('use70', 'Use rises to 7.0 a month by 2031 in base', dict(use=base(F(5.34, 5.6, 5.95, 6.3, 6.7, 7.0))), {}), ('use50', 'Use slips to 5.0 a month by 2028 in base', dict(use=base(F(5.34, 5.2, 5.0))), {}),
      ('new200', 'New accounts as in the bull case, in base', dict(new=base(bu('new'))), {}), ('new_lo', 'New accounts 25% lower from 2027 in base', dict(new=base(lambda v: np.r_[v[:1], v[1:]*.75])), {}),
      ('px2', 'Handpiece price up 2% a year in base', dict(hp_p=base([3590, 3650]+[3705*1.02**i for i in range(9)])), {}), ('px3', 'Handpiece price up 3% a year in base', dict(hp_p=base([3590]+[3680*1.03**i for i in range(10)])), {}), ('px0', 'Handpiece price flat at 3,600 in base', dict(hp_p=base([3590]+[3600]*10)), {}), ('px_dn', 'Handpiece price 10% lower from 2028 in every case', dict(hp_p=yrs(lambda x: x*.9, 2)), {}),
      ('stk6', 'Hospitals cut handpiece stock to 6 a robot by 2028 in base', dict(stk=base([11.4, 7.5]+[6.0]*9)), {}),
      ('gm', 'Cost per robot and per handpiece 10% lower from 2027 in every case', dict(u_rob=yrs(lambda x: x*.9), u_hp=yrs(lambda x: x*.9)), {}), ('sg_dn', 'Selling and administration 15% lower from 2029 in base, same sales, margin of 17% at the end', dict(sg=base(lambda v: np.r_[v[:3], v[3:]*.85]), tm=lambda v: np.array([v[0], .17, v[2]])), {}), ('sg_up', 'Selling and administration 10% higher from 2027 in every case', dict(sg=yrs(lambda x: x*1.1), tm=lambda v: v-.04), {}),
      ('bu_8x', 'In bull the buyer of 2029 pays about 8 times sales, as for Inari and Axonics', dict(prem=lambda v: np.array([v[0], v[1], .75])), {}),
      ('ca0', 'Cancer programme fails for sure', dict(p_ca=0.), {}), ('ca1', 'Cancer programme works for sure', dict(p_ca=1.), {}), ('cawin', 'WATER IV wins its first test in May 2027 (odds of approval divided by 75%)', dict(p_ca=lambda v: np.minimum(.95, v/.75)), {}),
      ('cons', 'Base comes close to the brokers\' average for 2030 (706): bull accounts, and use of 5.75 from 2028', dict(new=base(bu('new')), use=base(F(5.34, 5.60, 5.75))), {}), ('use_cons', 'Base reaches about 706 in 2030 through use alone: 7.2 a month', dict(use=base(F(5.34, 5.8, 6.3, 6.8, 7.2))), {}), ('rival', 'Rivals win in base: use falls to 5.0 by 2029 and handpiece price falls 10% from 2028', dict(use=base(F(5.34, 5.25, 5.15, 5.0)), hp_p=base(lambda v: np.r_[v[:2], v[2:]*.9])), {}),
      ('cap0', 'No limit on new shares for staff', dict(aw_cap=1.), {}), ('cap3', 'Limit of 3% a year on new shares for staff', dict(aw_cap=.03), {}), ('aw_cash', 'Half of the pay that the limit cuts is paid in cash instead, in base', dict(sg=base(lambda v: v+np.array([0, 3, 8, 13, 17, 16, 13, 10, 6, 1, 0]))), {}),
      ('be_half', 'Bear is sold early in half of all futures', sale(.20, .50), {}), ('be_none', 'Bear is never sold early', sale(.20, 0.), {}), ('be_lo', 'Bear buyer pays 0.6 times sales, as for Nevro', dict(sale_x=lambda v: np.array([.6, 0, 0])), {}), ('be_hi', 'Bear buyer pays 3 times sales, as for Volcano', dict(sale_x=lambda v: np.array([3., 0, 0])), {}),
      ('good', 'Base with bull accounts, use of 7.0 and price up 2.5% a year', dict(new=base(bu('new')), rep=base(bu('rep')), use=base(bu('use')), hp_p=base(bu('hp_p'))), {}),
      ('r10', 'Discount rate 10%', dict(wacc=.10), {}), ('r9', 'Discount rate 9%', dict(wacc=.09), {}), ('r12', 'Discount rate 12%', dict(wacc=.12), {}),
      ('m_lo', 'Exit multiples 25% lower, both years', {}, dict(mf=.75)), ('m_hi', 'Exit multiples 25% higher, both years', {}, dict(mf=1.25)), ('m_rev', 'The reviewer\'s multiples for 2031: 1.1, 2.0 and 4.1 times sales', dict(exit_s5=lambda v: np.array([1.1, 2.0, 4.1])), dict(free=False)), ('m47', 'Every case sells for today\'s 4.7 times sales in 2031', dict(exit_s5=4.7), dict(free=False)),
      ('dcfo', 'Cash flow alone: no sale price in 2031, no buyer', dict(w_cust=0., w_exit=0., w_dcf=1.), {}), ('nosale', 'No buyer in any case', sale(0., 0.), {}),
      ('o_raw', 'Case odds 23/35/42: sales growth alone, losses ignored', {}, dict(odds=(10, 15, 18))), ('o_any', 'Case odds 30/44/26: any operating loss moves a company down, my rule before the review', {}, dict(odds=(13, 19, 11))), ('o_slow', 'Case odds 30/43/26: only companies that grew 15% to 35% at the start', {}, dict(odds=(7, 10, 6))), ('o_fast', 'Case odds 30/15/55: only companies that grew 35% or more', {}, dict(odds=(6, 3, 11))), ('o_rev', 'Case odds 32/42/26, the reviewer\'s', {}, dict(odds=(.32, .42, .26))), ('o_old', 'Case odds 35/42/23, mine before the review', {}, dict(odds=(.35, .42, .23))), ('o_bull', 'Case odds 0/0/100: the bull case for sure', {}, dict(odds=(0., 0., 1.))),
      ('peer', 'Exit at my own peers, the line through 36 device makers, as before 26 December 2026: 0.87, 1.65 and 3.52 times sales in 2031', dict(exit_s5=M.OLDX[0], exit_s10=M.OLDX[1]), dict(free=False)), ('noind', 'Exit multiples without the industry ratio', {}, dict(mf=RATIO**(-1/3))), ('half', 'Half of today\'s gap to the formula lasts in base and bull', {}, dict(mf=np.array([1., 1., 1.])*np.array([1., OWN**.5/RATIO**(1/3), OWN**.5/RATIO**(1/3)]))), ('own', 'Procept keeps its own gap to the formula, 0.89, not the 0.61 of its peers', {}, dict(mf=(OWN/RATIO)**(1/3))), ('thin', 'Base sold at 0.7 times the rule, as past companies with thin margins and slow growth were', dict(exit_s5=lambda v: np.array([v[0], round(.7*v[1], 2), v[2]]), exit_s10=lambda v: v), dict(free=False)), ('nosell', 'No new shares sold in 2030 and 2031', {}, dict(sell=False)), ('u_bear', 'Undo one change: bear has a 20% sale at its own price', dict(sale_x=0., **sale(.20, .20)), {}), ('u_use', 'Undo one change: base use of 5.5 a month and bear from 5.4', dict(use=lambda v: np.vstack([np.r_[5.40, 5.10, v[2:, 0]] if j == 0 else F(5.55, 5.45, 5.50) if j == 1 else v[:, j] for j in range(3)]).T), {}), ('u_prem', 'Undo one change: a premium of 40% in base and bull', dict(prem=lambda v: np.array([v[0], .40, .40])), {}),
      ('u_ca', 'Undo one change: cancer odds of 20/42/70 by case, 46% weighted', dict(p_ca=np.array([.20, .42, .70])), {}), ('u_cost', 'Undo one change: no limit on staff shares', dict(aw_cap=1.), {}),
      ('kind', 'All kind at once: brokers\' sales in base, case odds 23/35/42, discount rate 10%, handpiece price up 2%', dict(new=base(bu('new')), use=base(F(5.34, 5.60, 5.75)), hp_p=base([3590, 3650]+[3705*1.02**i for i in range(9)]), wacc=.10), dict(odds=(10, 15, 18))),
      ('harsh', 'All harsh at once: use of 5.0 in base, case odds 35/42/23, discount rate 12%, no limit on staff shares', dict(use=base(F(5.34, 5.2, 5.0)), wacc=.12, aw_cap=1.), dict(odds=(.35, .42, .23))),
      ('gd_hi', f'First 2027 guide with a middle of 470 or more: case odds move to {od(O*GUIDE)}', {}, dict(odds=tuple(O*GUIDE))), ('gd_lo', f'First 2027 guide below that: case odds move to {od(O*(1-GUIDE))}', {}, dict(odds=tuple(O*(1-GUIDE)))), ('gd_ca', 'Both good events: a guide of 470 or more, then a win in WATER IV', dict(p_ca=lambda v: np.minimum(.95, v/.75)), dict(odds=tuple(O*GUIDE)))]
    out = []
    for k, lab, ch, kw in T: r = case(ch, **kw); out.append(dict(key=k, label=lab, **r)); print(f"{k:8s} {r['cases']} w {r['weighted']} start {r['start']} {'cap' if r['cap'] else ''} base rev30 {main.last['rev30'][1]:.0f} rev31 {main.last['rev31'][1]:.0f} margin31 {main.last['m31'][1]:.3f}")
    now = out[0]; assert abs(now['start'][1]-s.pub['zone']['start'][2]) < .2 and abs(now['start'][0]-s.pub['zone']['start'][0]) < .2, 'published range not reproduced'
    lab = lambda r: 'Buy more' if s.price <= r['start'][0]*1 else 'Start buying' if s.price <= r['start'][1] else 'Watch' if s.price <= 1.25*r['start'][1] else 'Avoid'
    for x in out: x['signal'] = lab(x)
    print('chance of a guide of 470 or more', round(float(O@GUIDE), 3), {n: [x['key'] for x in out if x['signal'] == n] for n in ('Buy more', 'Start buying', 'Watch', 'Avoid')})
    if '--dry' not in sys.argv: (R/'companies/PRCT/data/processed/reruns.json').write_text(json.dumps(dict(rows=out), indent=1, default=float))
if __name__ == "__main__": big_stack(main)
