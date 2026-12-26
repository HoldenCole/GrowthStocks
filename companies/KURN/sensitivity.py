"""Reruns every formula of the KURN model with one change at a time and writes data/processed/reruns.json, which the WhatIf tab shows.
Uses the shared formula evaluator (shared/strict/evaluator.py); nothing in shared/ is changed. In each rerun the sale multiples are worked out again from the formula with that rerun's own growth and margins, the share price path is redrawn through its own 2031 and 2036 prices, and new shares fetch no more than the case says they are worth. Run it, then rebuild KURN."""
import sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict')]
import strict as S; from evaluator import *
sys.path[:0] = [str(R/'shared/scripts')]; from fair_multiple import look, peers
RATIO = peers(R/'companies/KURN/data/processed/industry_peers.csv')[0]
import strict_test                                       # registers KURN's groups with strict.py
GUIDE = np.array([.15, .60, .95])                     # chance of the good result in March 2027 in the bear, base and bull case: reasons in data/spot_check.md, part 14
IDEA = .03
DRAFT = dict(sm=([14.6, 33, 39, 45, 50, 55, 59, 62, 65, 68, 71], [15, 35, 44, 53, 62, 71, 79, 86, 93, 100, 106], [14.2, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39]),      # first draft: base, bull, bear
             rd=([7.2, 16, 18, 19.5, 21, 22.5, 24, 25, 26, 27, 28], [7.3, 17, 20, 23, 26, 29, 32, 35, 37, 39, 41], [7.2, 15.5, 15.5, 15, 14.5, 14.5, 14.5, 14.5, 15, 15, 15]),
             ga=([12, 24, 26, 28, 30, 32, 33.5, 35, 36.5, 38, 39.5], [12.2, 25, 28, 32, 36, 40, 44, 47, 50, 53, 56], [12, 23.5, 23.5, 24, 24.5, 25, 25.5, 26, 26.5, 27, 27.5]))
def path(j, a, b): l = [a/1.1**(5-i) for i in range(1, 6)]; return np.array([1., l[0]**.5, *l[1:]]+[a*(b/a)**(i/5) for i in range(1, 6)])
def main():
    s = Workbook('KURN'); s.cases(); G = {k: s.m.wb['Inputs'][v.split('!')[1].replace('$', '')].value for k, v in s.meta['G'].items() if k in ('zl', 'zh', 'zr', 'mos')}; c3 = np.arange(3); fx = float(np.ravel(s.scalars['usd'])[0])
    pv = float(s.pub['frontier']['pv'])
    base_m = []
    XS = np.array(s.series['eq_raise'], float).T/(s.price*np.array(s.series['px_new'], float).T)      # new shares sold, millions a year
    def multiples(sc, ratio, mf, ov):                   # the shared formula at this rerun's own growth and margins; ov: fixed multiples of a test
        for y, eb, es in ((5, 'exit_eb5', 'exit_s5'), (10, 'exit_eb10', 'exit_s10')):
            rv = lambda i: np.array(s.row('rev', i)); g = rv(y)/rv(y-1)-1; g2 = rv(6)/rv(5)-1 if y == 5 else g; gm, om, ea = (np.array(s.row(k, y))/rv(y) for k in ('gp', 'ebit', 'ebitda_adj')); m = [mf*look(g[j], g2[j], gm[j], om[j], ratio)['middle'] for j in range(3)]
            sc[es][0] = .8*m[0]
            for j in (1, 2): sc[eb][j] = min(200., m[j]/max(ea[j], .005))
        for k, v in ov.items(): sc[k] = np.array([a if b is None else b for a, b in zip(sc[k], v)], float)
    def case(ch, odds=None, idea=0., sell=1., paid=True, ratio=RATIO, mf=1., ov={}):
        sc, sr = s.pick({}, c3); sc = {k: v.astype(float).copy() for k, v in sc.items()}; sr = {k: v.astype(float).copy() for k, v in sr.items()}
        for k, f in ch.items(): d = sc if k in sc else sr; d[k] = np.array(np.asarray(f(d[k]) if callable(f) else np.broadcast_to(f, d[k].shape), float))
        tm0 = sc['tm'].copy(); live = bool(ch or ov) or sell != 1 or not paid or ratio != RATIO or mf != 1; sr['eq_raise'] = sell*XS*s.price*sr['px_new']
        for _ in range(14 if live else 1):
            with np.errstate(**QUIET): s.run(sc, sr, 3); v = s.value('val'); p5 = s.value('p5'); p10 = s.value('p10')
            if not paid: gift = sr['eq_raise'].sum(0)/s.row('sh', 5); p5 = np.maximum(.01, p5-gift); v = v-sc['w_exit']*gift/(1+sc['wacc'])**s.value('y5'); p10 = p10-sr['eq_raise'].sum(0)/s.row('sh', 10)      # the same shares, nothing received
            m = np.array(s.row('ebit', 10)/s.row('rev', 10))
            if live: multiples(sc, ratio, mf, ov)
            if not ch: base_m or base_m.append(m)
            else: sc['tm'] = np.maximum(.02, tm0+m-base_m[0])          # the long-run margin moves with the case's own 2036 margin
            if live:
                sr['px_index'] = np.column_stack([path(j, max(.02, p5[j]/s.price), max(.02, p10[j]/s.price)) for j in range(3)]); t = float(np.ravel(s.value('y5'))[0])
                sr['px_new'] = np.array([np.minimum(sr['px_index'][y], np.maximum(.02, v/s.price)*(1+sc['wacc'])**(t-5+y)) if y in (2, 3, 4) else np.ones(3) for y in range(11)]); sr['eq_raise'] = sell*XS*s.price*sr['px_new']
        net = s.row('cash', 5)-s.row('debt', 5)+sc['other_claims']-(0 if paid else sr['eq_raise'].sum(0)); pv5 = s.value('pvexit')-(0 if paid else gift/(1+sc['wacc'])**s.value('y5')); at = lambda x: np.maximum(.01, (x*s.value('e5')+net)/s.row('sh', 5))/(1+sc['wacc'])**s.value('y5'); V = [v+sc['w_exit']*(at(x)-pv5) for x in (G['zl'], 1, G['zh'])]
        q = s.odds if odds is None else np.array(odds)/sum(odds); y = float(np.ravel(s.value('y5'))[0]); mix = lambda x, b: (1-idea)*x+idea*b
        fair = [mix(float(x@q), pv) for x in V]; top = min(fair[2], mix(float(p5@q), pv*1.1**y)/(1+G['zr'])**y); us = [float(np.ravel(s.row('allu', i))[1]) for i in range(11)]; om = float(np.ravel(s.row('ebit', 5)/s.row('rev', 5))[1])
        return dict(cases=[round(float(x), 2) for x in v], weighted=round(mix(float(v@q), pv), 2), start=[round(min(fair[0], top*(1-G['mos'])), 2), round(top, 2)], cap=bool(top < fair[2]), y27=round(us[1], 1), y31=round(us[5], 1), om31=round(om, 3))
    def rows(f, js=(0, 1, 2)):                          # f acts on one case's eleven years
        def g(v): v = v.copy(); v[:, list(js)] = np.column_stack([f(v[:, j]) for j in js]); return v
        return g
    bb = (1, 2); fac = lambda x: (lambda v: v*np.array(x+[x[-1]]*(11-len(x)))); add = lambda i, d: (lambda v: v+np.eye(11)[i]*d)
    def slow(k, a0): return lambda v: a0+np.concatenate([[v[0]-a0], v[0]-a0+k*(v[1:]-v[0])])
    sale = lambda x: dict(w_cust=x, w_dcf=(1-x)/2, w_exit=(1-x)/2)
    miss = [.949]; od = lambda o: '/'.join(f'{100*x:.0f}' for x in o/o.sum()); O = np.array(s.odds)
    M5 = lambda eb=None, es=None: dict(ov={**(dict(exit_eb5=[None, *eb]) if eb else {}), **(dict(exit_s5=[es, None, None]) if es else {})})      # 2031 multiples only
    T = [('now', 'Model as it stands', {}, {}),
      ('q4', 'Fourth quarter of 2026 at US$52m, not 57, in base and bull; later years as before', dict(spa=rows(fac([.949, 1.]), bb)), {}), ('y27', 'The same miss, and it never comes back: spine sales per account 5% lower in every later year in base and bull', dict(spa=rows(fac(miss), bb)), {}),
      ('acc', 'New US accounts come 25% slower from 2027 in base and bull', dict(acc=rows(lambda v: v[0]+.75*(v-v[0]), bb)), {}), ('spa', 'Spine sales per account stay at the 2026 rate of US$260,000 in base', dict(spa=rows(lambda v: v*0+260., (1,))), {}), ('mdt', 'Medtronic contract ends in 2030 and half its sales go, in base and bull too', dict(mdt_k=rows(lambda v: np.r_[v[:4], v[4:]*.5], bb)), {}), ('mdt28', 'Half the Medtronic sales go from 2028, in base and bull too', dict(mdt_k=rows(lambda v: np.r_[v[:2], v[2:]*.5], bb)), {}),
      ('fade32', 'Spine sales per account fall as fast as in the first half of 2026: 0.32% for each 1% more hospitals until 2031, in base', dict(spa=rows(lambda v: np.r_[v[0], v[1:]*np.array([.957, .938, .924, .914]+[.902]*6)], (1,))), {}), ('noadd', 'Without my 10% more new hospitals, in base and bull', dict(acc=lambda v: np.column_stack([v[:, 0], v[0, 1]+(v[:, 1]-v[0, 1])/1.1, v[0, 2]+(v[:, 2]-v[0, 2])/1.1])), {}),
      ('fa0', 'Foot, ankle and trauma stop growing after 2027 in base and bull', dict(exs=rows(lambda v: np.minimum(v, v[1]), bb), exk=rows(lambda v: np.minimum(v, v[1]), bb)), {}), ('fa2', 'Foot, ankle and trauma as in the bull, in base too', dict(exs=lambda v: v[:, [0, 2, 2]], exk=lambda v: v[:, [0, 2, 2]]), {}),
      ('com', 'Commissions stay at 42.4% of sales in base and bull', dict(com=rows(lambda v: v*0+.424, bb)), {}), ('tar', 'Tariffs stay at 3.5% of sales in base and bull', dict(tar=rows(lambda v: v*0+.035, bb)), {}), ('cog', 'Making and shipping costs 2 points more of sales in every case', dict(cog=lambda v: v+.02), {}),
      ('lev', 'Selling, research and general costs 20% higher from 2028 in base and bull: base operating margin about 5 points lower in 2031', {k: rows(fac([1., 1., 1.2]), bb) for k in ('sm', 'rd', 'ga')}, {}),
      ('int', 'Sales abroad stay at 2027 level in every case', dict(intl=rows(lambda v: np.minimum(v, v[1]))), {}), ('cem', 'The new cement never sells', dict(p_cem=0.), {}), ('ntap', 'Rivals\' extra Medicare pay costs base and bull as much as the bear', dict(ntap=lambda v: v[:, [0, 0, 0]]), {}),
      ('recall', 'Recall in 2027 in base and bull: a quarter of that year\'s US sales lost, half won back, US$10m of cost', dict(spa=rows(fac([1., .75, .875]), bb), exk=rows(fac([1., .75, .875]), bb), one=rows(add(1, 10.), bb)), {}), ('trial', 'The next spine trial fails or stays unpublished in base and bull: US spine sales fall 31% in two years, as Infuse\'s did, and do not come back', dict(spa=rows(fac([1., 1., .845, .69]), bb)), {}),
      ('prem_', 'A buyer pays no premium', dict(prem=0.), {}), ('px', 'Price per case 5% lower from 2027 in every case', dict(spa=rows(fac([1., .95])), exk=rows(fac([1., .95])), cog=rows(fac([1., 1/.95])), tar=rows(fac([1., 1/.95]))), {}), ('bridge', 'The US$9.9m rise in cash in the third quarter was borrowed', dict(other_claims=lambda v: v*0-9.9/fx), {}),
      ('r11', 'Discount rate 11%', dict(wacc=.11), {}), ('r9', 'Discount rate 9%', dict(wacc=.09), {}), ('m_lo', 'Exit multiples 25% lower, both years', {}, dict(mf=.75)), ('m_hi', 'Exit multiples 25% higher, both years', {}, dict(mf=1.25)),
      ('own', 'My own multiples from peers in place of the formula: 1.49x, 2.22x and 3.86x sales in 2031', {}, M5([10.9, 15.5], 1.49)), ('wide', 'Industry ratio of 31 device and tissue companies, 0.76, not 0.53', {}, dict(ratio=.76)), ('norat', 'The formula without an industry ratio', {}, dict(ratio=1.)), ('bear5', 'Bear at the slow peers in 2031, 1.49x sales', {}, M5(None, 1.49)), ('prev', 'Multiples before 26 December 2026: 1.16x, 2.22x and 3.89x sales', {}, M5([10.9, 15.6], 1.16)),
      ('shold', 'No new shares sold: about 1.07 to 1.10 times today\'s count in 2031, not 1.20', {}, dict(sell=0.)), ('nocash', 'The same new shares, but nothing received for them', {}, dict(paid=False)), ('dcfo', 'Cash flow alone: no sale price in 2031, no buyer', dict(w_cust=0., w_exit=0., w_dcf=1.), {}), ('nosale', 'No buyer', sale(0.), {}),
      ('o_raw', 'Case odds 20/40/40: the count without my shift', {}, dict(odds=(.20, .40, .40))), ('o_one', 'Case odds 23/38/39: makers with one main product only, middle of the three lines', {}, dict(odds=(.23, .38, .39))), ('o_all', 'Case odds 19/36/45: all makers, middle of the three lines', {}, dict(odds=(.19, .36, .45))), ('o_mid', 'Case odds 30/45/25: 5 points from bull to base', {}, dict(odds=(.30, .45, .25))), ('o_rev', 'Case odds 32/42/26: the first reviewer', {}, dict(odds=(.32, .42, .26))), ('o_cons', 'Case odds 35/40/25: 5 points from bull to bear', {}, dict(odds=(.35, .40, .25))),
      ('d_com', 'As in the first draft: base commissions fall to 40.5% in 2031 and 40.0% in 2036', dict(com=lambda v: np.column_stack([v[:, 0], [.422, .420, .415, .412, .408, .405, .404, .403, .402, .401, .400], v[:, 2]])), {}), ('d_own', 'As in the first draft: own costs of base and bull 2% to 5% lower', {k: (lambda v, a=a: np.column_stack([v[:, 0], a[0], a[1]])) for k, a in DRAFT.items()}, {}), ('d_bear', 'As in the first draft: no cost cuts in the bear', {k: (lambda v, a=a: np.column_stack([a[2], v[:, 1], v[:, 2]])) for k, a in DRAFT.items()}, {}), ('d_mdt', 'As in the first draft: the bear loses Medtronic sales from 2030, not 2028', dict(mdt_k=lambda v: np.column_stack([np.r_[[1.]*4, [.5]*7], v[:, 1], v[:, 2]])), {}),
      ('u_com', 'As before the second review: bull commissions 1.2 points lower for better terms', dict(com=lambda v: np.column_stack([v[:, 0], v[:, 1], [.420, .414, .407, .402, .398, .395, .392, .390, .388, .386, .385]])), {}), ('u_hosp', 'As before the second review: fewer hospitals and more sales in each, in base and bull', dict(acc=lambda v: np.column_stack([v[:, 0], [787, 927, 1045, 1145, 1230, 1300, 1360, 1410, 1455, 1495, 1530], [800, 970, 1130, 1275, 1400, 1510, 1605, 1690, 1765, 1830, 1890]]), spa=lambda v: np.column_stack([v[:, 0], [260, 252, 247, 244, 243, 243, 244, 245, 247, 248, 250], [265, 260, 262, 266, 271, 276, 281, 286, 291, 295, 300]])), {}),
      ('idea', 'The big idea counted at 3%, taken out of the bull', {}, dict(odds=(.30, .40, .27), idea=IDEA)),
      ('gd_hi', f'March 2027 good: case odds move to {od(O*GUIDE)}', {}, dict(odds=tuple(O*GUIDE))), ('gd_lo', f'March 2027 weak: case odds move to {od(O*(1-GUIDE))}', {}, dict(odds=tuple(O*(1-GUIDE))))]
    if '--flip' in sys.argv:
        for f in np.arange(1, .4, -.02): r = case({}, mf=float(f)); print(f'multiples x {f:.2f}: {r["weighted"]} {r["start"]}')
        for a, m in (('reader 2.0/4.1/6.0 times sales', [2.0, 4.1, 6.0]),):
            e = np.array(s.row('ebitda_adj', 5)/s.row('rev', 5)); print(a, case({}, ov=dict(exit_s5=[m[0], None, None], exit_eb5=[None, m[1]/e[1], m[2]/e[2]])))
        return
    out = []
    for k, lab, ch, kw in T: r = case(ch, **kw); out.append(dict(key=k, label=lab, **r)); print(f"{k:8s} {r['cases']} w {r['weighted']} start {r['start']} {'cap' if r['cap'] else ''} 27: {r['y27']} 31: {r['y31']} om {r['om31']}")
    by = {x['key']: x for x in out}
    for k, src, w, lab in (('recall10', 'recall', .10, 'A 10% chance of that recall inside base and bull'), ('trial15', 'trial', .15, 'A 15% chance of that failed trial inside base and bull')):      # straight mix of two rows
        a, b = by['now'], by[src]; m2 = lambda x, y: round((1-w)*x+w*y, 2); r = dict(key=k, label=lab, cases=[m2(x, y) for x, y in zip(a['cases'], b['cases'])], weighted=m2(a['weighted'], b['weighted']), start=[m2(x, y) for x, y in zip(a['start'], b['start'])], cap=a['cap'], y27=a['y27'], y31=a['y31'], om31=a['om31'])
        out.insert(1+[x['key'] for x in out].index(src), r); print(k, r['weighted'], r['start'])
    mx = S.Mixer('KURN')
    ix, q0 = mx.grid(); V, p5 = mx.value_mixes(ix); h = ix['spine']
    def mix(w=None):                                    # the result says something about US spine sales only, so only that group's odds move
        q = q0 if w is None else q0*w[h]; q = q/q.sum(); z = mx.zone(V, p5, q)
        return dict(cases=[round(float((V[1]*q*(h == j)).sum()/(q*(h == j)).sum()), 2) for j in range(3)], weighted=round(float(z['weighted']), 2), start=[round(float(x), 2) for x in z['start']], cap=bool(z['limited']))
    for k, l, o in (('snow', 'Stricter test: each group at its own odds. Case columns are by spine case', None), ('s_hi', 'Stricter test after a good March 2027', GUIDE), ('s_lo', 'Stricter test after a weak March 2027', 1-GUIDE)): r = mix(o); out.append(dict(key=k, label=l, **r)); print(k, r)
    now = out[0]; assert abs(now['start'][1]-s.pub['zone']['start'][2]) < .03 and abs(now['start'][0]-s.pub['zone']['start'][0]) < .03, 'published range not reproduced'
    lab = lambda r: 'Buy more' if s.price <= r['start'][0] else 'Start buying' if s.price <= r['start'][1] else 'Watch' if s.price <= 1.25*r['start'][1] else 'Avoid'
    for x in out: x['signal'] = lab(x)
    print({n: [x['key'] for x in out if x['signal'] == n] for n in ('Buy more', 'Start buying', 'Watch', 'Avoid')})
    if '--dry' not in sys.argv: (R/'companies/KURN/data/processed/reruns.json').write_text(json.dumps(dict(rows=out), indent=1, default=float))
if __name__ == "__main__": big_stack(main)
