"""Reruns every formula of the TMDX model with one change at a time and writes data/processed/reruns.json, which the WhatIf tab shows.
Uses the shared formula evaluator (shared/strict/evaluator.py); nothing in shared/ is changed. In each rerun the share price path is redrawn through that rerun's own 2031 and 2036 prices, and the notes follow the same rule as in model.py: shares if the case's price in mid-2028 is above 94, else cash. Run it, then rebuild TMDX."""
import sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict')]
import strict as S; from evaluator import *
import strict_test                                       # registers TMDX's groups with strict.py
GUIDE = np.array([.40, .70, .95])                     # chance of a 2027 guide with a middle of 924 or more in the bear, base and bull case: reasons in data/spot_check.md, part 7.3
def path(j, a, b): l = [a/1.1**(5-i) for i in range(1, 6)]; return np.array([1., l[0]**.5, *l[1:]]+[a*(b/a)**(i/5) for i in range(1, 6)])
def main():
    s = Workbook('TMDX'); s.cases(); G = {k: s.m.wb['Inputs'][v.split('!')[1].replace('$', '')].value for k, v in s.meta['G'].items() if k in ('zl', 'zh', 'zr', 'mos')}; c3 = np.arange(3)
    def notes(sc, sr):
        for j in (1, 2):
            p = s.price*sr['px_index'][5, j]/1.1**3.58; cash = p <= 94
            sr['conv_cv'][2, j] = 0 if cash else 460.004; sr['repay_cv'][2, j] = 460.004 if cash else 0; sc['cp_cv'][j] = 100 if cash else p if p <= 141.88 else 460/(4.893805-4.893805*(141.88-94)/p)
    def case(ch, odds=None, auto=True):
        sc, sr = s.pick({}, c3); sc = {k: v.astype(float).copy() for k, v in sc.items()}; sr = {k: v.astype(float).copy() for k, v in sr.items()}
        for k, f in ch.items(): d = sc if k in sc else sr; d[k] = np.array(np.asarray(f(d[k]) if callable(f) else np.broadcast_to(f, d[k].shape), float))
        for _ in range(8 if ch else 1):
            with np.errstate(**QUIET): s.run(sc, sr, 3); v = s.value('val'); p5 = s.value('p5'); p10 = s.value('p10')
            if ch:
                sr['px_index'] = np.column_stack([path(j, max(.02, p5[j]/s.price), max(.02, p10[j]/s.price)) for j in range(3)])
                if auto: notes(sc, sr)
        net = s.row('cash', 5)-s.row('debt', 5)+sc['other_claims']; pv5 = s.value('pvexit'); at = lambda x: np.maximum(.01, (x*s.value('e5')+net)/s.row('sh', 5))/(1+sc['wacc'])**s.value('y5'); V = [v+sc['w_exit']*(at(x)-pv5) for x in (G['zl'], 1, G['zh'])]
        q = s.odds if odds is None else np.array(odds)/sum(odds); y = float(s.value('y5')[0]); fair = [float(x@q) for x in V]; top = min(fair[2], float(p5@q)/(1+G['zr'])**y)
        return dict(cases=[round(float(x), 1) for x in v], weighted=round(float(v@q), 1), start=[round(min(fair[0], top*(1-G['mos'])), 1), round(top, 1)], cap=bool(top < fair[2]))
    yrs = lambda f, a=1: (lambda v: np.vstack([v[:a], f(v[a:])]))
    def base(x):
        def g(v): v = v.copy(); v[:, 1] = x; return v
        return g
    def bear(x):
        def g(v): v = v.copy(); v[:, 0] = x; return v
        return g
    def grow(r, last=10): return lambda v: v*np.array([(1+r)**max(0, min(i, last)) for i in range(11)])[:, None]
    def later(v): v = v.copy(); v[2:] = v[1:-1]; return v
    def at(i, d):
        def g(v): v = v.copy(); v[i] += d; return v
        return g
    sale = lambda x: dict(w_cust=x, w_dcf=(1-x)/2, w_exit=(1-x)/2); mult = lambda f: {k: (lambda v: v*f) for k in ('exit_eb5', 'exit_s5', 'exit_eb10', 'exit_s10')}; g3 = s.series
    b = lambda k: np.array(g3[k]['Base'] if isinstance(g3[k], dict) else g3[k][1], float); bl = b('lv_s'); don = [3950, 15750]
    od = lambda o: '/'.join(f'{100*x:.0f}' for x in o/o.sum())
    def bund(v): v = v.copy(); v[2:, 1:] *= .7; v[2:, 0] = np.minimum(v[2:, 0], v[1, 0]*.7); return v
    T = [('now', 'Model as it stands', {}, {}),
      ('lv50', 'Liver share stops at 50% in base', dict(lv_s=base(np.minimum(bl, .50))), {}), ('lv65', 'Liver share reaches 65%, the middle of the company\'s range, by 2033 in base', dict(lv_s=base([.455, .50, .54, .575, .60, .62, .64, .65, .65, .65, .65])), {}),
      ('don_dn', 'Donors fall 3% a year until 2031 in base', dict(don=base(don+[15750*.97**i for i in range(1, 5)]+[15750*.97**4]*5)), {}), ('don_up', 'Donors grow 3% a year from 2028 in base, as before 2025', dict(don=base(don+[15750*1.03**i for i in range(1, 10)])), {}),
      ('px_dn', 'Product price 10% lower from 2028 in every case', dict(p_pr=yrs(lambda x: x*.9, 2)), {}), ('px_up', 'Product price up 2% a year from 2027 in base', dict(p_pr=base([69.2]+[69.2*1.02**i for i in range(1, 11)])), {}), ('fl_dn', 'Flights bring in 20% less per case from 2027 in every case', dict(p_fl=yrs(lambda x: x*.8)), {}),
      ('fl_c', 'Flights cost 5 points more of their sales in every case', dict(cp_fl=yrs(lambda x: x+.05)), {}), ('sg_up', 'Selling and administration 10% higher from 2027', dict(sg=yrs(lambda x: x*1.1)), {}), ('m30', 'Selling and administration cut so that base reaches a 30% margin in 2031', dict(sg=base([47.5, 200, 203, 201, 187, 157, 170, 183, 196, 208, 220]), tm=lambda v: np.array([v[0], .30, v[2]])), {}),
      ('ht0', 'Heart trial brings nothing', dict(p_ht=0.), {}), ('ht1', 'Heart trial is sure to win', dict(p_ht=1.), {}), ('lg0', 'Lung trial brings nothing', dict(p_lg=0.), {}), ('lg1', 'Lung trial is sure to win', dict(p_lg=1.), {}), ('kd0', 'No kidney approval', dict(p_kd=0.), {}), ('kd1', 'Kidney is sure to be approved', dict(p_kd=1.), {}), ('win3', 'All three are sure to win', dict(p_ht=1., p_lg=1., p_kd=1.), {}), ('htlate', 'Heart and lung approvals two years later', dict(ht_u=lambda v: later(later(v)), lg_u=lambda v: later(later(v))), {}),
      ('eu0', 'Europe stays at 2026 volume in every case', dict(eu_n=yrs(lambda x: x*0+400)), {}), ('eu2', 'Twice as many cases in Europe from 2028 in base', dict(eu_n=lambda v: np.vstack([v[:2], np.column_stack([v[2:, 0], v[2:, 1]*2, v[2:, 2]])])), {}),
      ('cash', 'Notes repaid in cash in every case', dict(conv_cv=0., repay_cv=lambda v: np.vstack([v[:2], v[2:3]*0+460.004, v[3:]])), dict(auto=False)), ('fit', 'Fitting out the building costs 50 more', dict(capex_core_d=at(1, 50.)), {}), ('suit', 'Lawsuit costs 100 more in 2028', dict(leg=at(2, 100.)), {}),
      ('r9', 'Discount rate 9%', dict(wacc=.09), {}), ('r11', 'Discount rate 11%', dict(wacc=.11), {}), ('r12', 'Discount rate 12%', dict(wacc=.12), {}),
      ('m_lo', 'Exit multiples 25% lower, both years', mult(.75), {}), ('m_hi', 'Exit multiples 25% higher, both years', mult(1.25), {}), ('peer', 'Exit at peer multiples in full, no weight on own cash flows', dict(exit_eb5=lambda v: np.array([v[0], 16., 22.]), exit_s5=lambda v: np.array([1.59, v[1], v[2]]), exit_eb10=lambda v: np.array([v[0], 15.2, 17.5]), exit_s10=lambda v: np.array([1.59, v[1], v[2]])), {}), ('dcfo', 'Cash flow alone: no sale price in 2031, no buyer', dict(w_cust=0., w_exit=0., w_dcf=1.), {}),
      ('nosale', 'No buyer', sale(0.), {}), ('sale33', 'A sale at the pace of the industry record, 33%', sale(.333), {}),
      ('sale10', 'A sale in 10% of futures, as in the first draft', sale(.10), {}), ('conv', 'Notes turn into shares in base too, at 94', dict(conv_cv=base([0, 0, 460.004]+[0]*8), repay_cv=base([0]*11), cp_cv=lambda v: np.array([v[0], 94., v[2]]), draw_nl=base([0, 150]+[0]*9), repay_nl=base([0, 0, 0, 50, 50, 50]+[0]*5)), dict(auto=False)),
      ('bund', 'Centres stop buying the bundle: 30% of flight and surgeon sales per case go from 2028, in every case', dict(p_fl=bund, p_su=bund), {}), ('svc10', 'Flights and surgeons bring in 10% less per case from 2028 in every case', dict(p_fl=yrs(lambda x: x*.9, 2), p_su=yrs(lambda x: x*.9, 2)), {}),
      ('o_rev', 'Case odds 32/40/28: the reviewer\'s', {}, dict(odds=(.32, .40, .28))), ('o_old', 'Case odds 35/40/25: my first draft', {}, dict(odds=(.35, .40, .25))), ('o_raw', 'Case odds 29/41/30: the first draft\'s rule without its guess', {}, dict(odds=(.29, .41, .30))), ('o_gm', 'Case odds 40/30/30: my rule on companies with a gross margin of 40% or more', {}, dict(odds=(.40, .30, .30))), ('o_a', 'Case odds 26/34/40: sales growth alone, profit ignored', {}, dict(odds=(.26, .34, .40))),
      ('gd_hi', f'First 2027 guide with a middle of at least 924 (20% growth): case odds move to {od(np.array(s.odds)*GUIDE)}', {}, dict(odds=tuple(np.array(s.odds)*GUIDE))), ('gd_lo', f'First 2027 guide below that: case odds move to {od(np.array(s.odds)*(1-GUIDE))}', {}, dict(odds=tuple(np.array(s.odds)*(1-GUIDE)))),
      ('bear2', 'Bear is milder: liver share holds at 46%, prices hold and the bundle stays', dict(p_fl=bear([26.0]*11), p_su=bear([24.2]*11), lv_s=bear([.45]+[.46]*10), p_pr=bear([69.2]*11), cp_us=bear([.197]*11)), {})]
    out = []
    for k, lab, ch, kw in T: r = case(ch, **kw); out.append(dict(key=k, label=lab, **r)); print(f"{k:8s} {r['cases']} w {r['weighted']} start {r['start']} {'cap' if r['cap'] else ''}")
    # ---- trial results: only the odds of the trial group move; everything else keeps its own
    mx = S.Mixer('TMDX'); P3 = np.array(mx.odds); ix, q = mx.grid(); h = ix['trials']
    def mix(w=None, **p):
        old = {k: mx.scalars[k] for k in p}; mx.scalars.update({k: [v]*3 for k, v in p.items()}); V, p5 = mx.value_mixes(ix); mx.scalars.update(old); qq = q if w is None else q*w[h]; qq = qq/qq.sum(); z = mx.zone(V, p5, qq)
        return dict(cases=[round(float((V[1]*qq*(h == j)).sum()/(qq*(h == j)).sum()), 1) for j in range(3)], weighted=round(float(z['weighted']), 1), start=[round(float(x), 1) for x in z['start']], cap=bool(z['limited']))
    SO = []
    for k2, o2 in (('s_rev', (.32, .40, .28)), ('s_old', (.35, .40, .25)), ('s_raw', (.29, .41, .30)), ('s_gm', (.40, .30, .30))):
        keep = mx.odds; mx.odds = np.array(o2); ix2, q2 = mx.grid(); V2, p52 = mx.value_mixes(ix2); z2 = mx.zone(V2, p52, q2); mx.odds = keep; h2 = ix2['core']
        SO.append((k2, '/'.join(f'{100*x:.0f}' for x in o2), dict(cases=[round(float((V2[1]*q2*(h2 == j)).sum()/(q2*(h2 == j)).sum()), 1) for j in range(3)], weighted=round(float(z2['weighted']), 1), start=[round(float(x), 1) for x in z2['start']], cap=bool(z2['limited'])))); print(k2, SO[-1][2])
    ph = np.array(mx.scalars['p_ht'], float); W = mix(ph, p_ht=1.); X = mix(1-ph, p_ht=0.); N = mix(); e = float(P3@ph); print('strict', N, '\nheart yes', W, '\nheart no', X, '\ntie', round(e*W['weighted']+(1-e)*X['weighted'], 1))
    for k, l, r in (*[(k2, f'Stricter test at case odds {l2}', x2) for k2, l2, x2 in SO], ('snow', 'Stricter test: each group at its own odds. Case columns are by trial case', N), ('hwin', 'Stricter test, heart trial wins and is approved', W), ('hlose', 'Stricter test, heart trial or approval fails', X)): out.append(dict(key=k, label=l, **r))
    now = out[0]; assert abs(now['start'][1]-s.pub['zone']['start'][2]) < .2 and abs(now['start'][0]-s.pub['zone']['start'][0]) < .2, 'published range not reproduced'
    lab = lambda r: 'Buy more' if s.price <= r['start'][0]*1 else 'Start buying' if s.price <= r['start'][1] else 'Watch' if s.price <= 1.25*r['start'][1] else 'Avoid'
    for x in out: x['signal'] = lab(x)
    print({n: [x['key'] for x in out if x['signal'] == n] for n in ('Buy more', 'Start buying', 'Watch', 'Avoid')})
    if '--dry' not in sys.argv: (R/'companies/TMDX/data/processed/reruns.json').write_text(json.dumps(dict(rows=out), indent=1, default=float))
if __name__ == "__main__": big_stack(main)
