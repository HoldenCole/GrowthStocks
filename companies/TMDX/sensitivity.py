"""Reruns every formula of the TMDX model with one change at a time and writes data/processed/reruns.json, which the WhatIf tab shows.
Uses the shared formula evaluator (shared/strict/evaluator.py); nothing in shared/ is changed. In each rerun the share price path is redrawn through that rerun's own 2031 and 2036 prices, and the notes follow the same rule as in model.py: shares if the case's price in mid-2028 is above 94, else cash. The sale multiples follow shared/scripts/fair_multiple.py, with the industry ratio, at that rerun's own growth and margins. Run it, then rebuild TMDX."""
import sys, json, datetime as dt; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict'), str(R/'shared/scripts')]
from fair_multiple import look, peers
import strict as S; from evaluator import *
RATIO = peers(R/'companies/TMDX/data/processed/industry_peers.csv')[0]
import strict_test                                       # registers TMDX's groups with strict.py
GUIDE = np.array([.50, .68, .85])                     # chance of a 2027 guide with a middle of 924 or more in the bear, base and bull case: reasons in data/spot_check.md, parts 7.3 and 9.2
DAY = '2027-02-28'                                    # fourth-quarter results with the first 2027 guide, my estimate of the day
def path(j, a, b): l = [a/1.1**(5-i) for i in range(1, 6)]; return np.array([1., l[0]**.5, *l[1:]]+[a*(b/a)**(i/5) for i in range(1, 6)])
def rule(s, y):
    """bear, base and bull multiple of sales in year y (5 or 10), from the rerun's own numbers"""
    r, g, e = [np.array([s.row(k, i) for i in range(11)]) for k in ('rev', 'gp', 'ebit')]; n = min(y+1, 10)
    return np.array([round(look(r[y, j]/r[y-1, j]-1, r[n, j]/r[n-1, j]-1, g[y, j]/r[y, j], e[y, j]/r[y, j], RATIO)['middle']*(.8 if j == 0 else 1), 2) for j in range(3)])
def main():
    s = Workbook('TMDX'); s.cases(); G = {k: s.m.wb['Inputs'][v.split('!')[1].replace('$', '')].value for k, v in s.meta['G'].items() if k in ('zl', 'zh', 'zr', 'mos')}; c3 = np.arange(3)
    def notes(sc, sr):
        for j in (1, 2):
            p = s.price*sr['px_index'][5, j]/1.1**3.58; cash = p <= 94
            sr['conv_cv'][2, j] = 0 if cash else 460.004; sr['repay_cv'][2, j] = 460.004 if cash else 0; sc['cp_cv'][j] = 100 if cash else p if p <= 141.88 else 460/(4.893805-4.893805*(141.88-94)/p)
            if j == 1: sr['draw_nl'][2, 1] = 200 if cash else 0; sr['repay_nl'][:, 1] = [0, 0, 0, 50, 100, 100, 100, 0, 0, 0, 0] if cash else [0, 0, 0, 50, 50, 50, 0, 0, 0, 0, 0]          # a second loan only if the notes take cash
    def case(ch, odds=None, auto=True, mf=1., follow=True, sell=True, t=0.):          # t: years to an event. Value then grows at the discount rate and the 7% limit on the top at 7%, so the range is in the money of that day (shared/MODEL_GUIDE.md)
        sc, sr = s.pick({}, c3); sc = {k: v.astype(float).copy() for k, v in sc.items()}; sr = {k: v.astype(float).copy() for k, v in sr.items()}
        for k, f in ch.items(): d = sc if k in sc else sr; d[k] = np.array(np.asarray(f(d[k]) if callable(f) else np.broadcast_to(f, d[k].shape), float))
        sold = sr['eq_raise'][3:6]/(s.price*sr['px_index'][3:6])*sell          # new shares stay the same number at every price
        for _ in range(8 if ch or not sell or mf != 1 else 1):
            with np.errstate(**QUIET): s.run(sc, sr, 3); v = s.value('val'); p5 = s.value('p5'); p10 = s.value('p10')
            if ch or not sell or mf != 1:
                if follow: sc['exit_s5'], sc['exit_s10'] = rule(s, 5)*mf, rule(s, 10)*mf
                sr['px_index'] = np.column_stack([path(j, max(.02, p5[j]/s.price), max(.02, p10[j]/s.price)) for j in range(3)])
                sr['eq_raise'][3:6] = sold*s.price*sr['px_index'][3:6]
                if auto: notes(sc, sr)
        net = s.row('cash', 5)-s.row('debt', 5)+sc['other_claims']; pv5 = s.value('pvexit'); at = lambda x: np.maximum(.01, (x*s.value('e5')+net)/s.row('sh', 5))/(1+sc['wacc'])**s.value('y5'); up = (1+float(np.ravel(sc['wacc'])[0]))**t; V = [(v+sc['w_exit']*(at(x)-pv5))*up for x in (G['zl'], 1, G['zh'])]; v = v*up
        q = s.odds if odds is None else np.array(odds)/sum(odds); y = float(s.value('y5')[0]); fair = [float(x@q) for x in V]; top = min(fair[2], float(p5@q)/(1+G['zr'])**(y-t))
        return dict(cases=[round(float(x), 1) for x in v], weighted=round(float(v@q), 1), start=[round(min(fair[0], top*(1-G['mos'])), 1), round(top, 1)], cap=bool(top < fair[2]), x5=[round(float(x), 2) for x in sc['exit_s5']], m5=[round(float(x), 3) for x in s.row('ebit', 5)/s.row('rev', 5)], p5=[round(float(x), 1) for x in p5])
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
    sale = lambda x: dict(w_cust=x, w_dcf=(1-x)/2, w_exit=(1-x)/2); g3 = s.series
    REV = {n: np.array([s.row('rev', i)[j] for i in range(11)]) for j, n in enumerate(('be', 'ba', 'bu'))}; EB = {n: np.array([s.row('ebit', i)[j] for i in range(11)]) for j, n in enumerate(('be', 'ba', 'bu'))}
    b = lambda k: np.array(g3[k]['Base'] if isinstance(g3[k], dict) else g3[k][1], float); bl = b('lv_s'); don = [3950, 15750]
    od = lambda o: '/'.join(f'{100*x:.0f}' for x in o/o.sum())
    def bund(v): v = v.copy(); v[2:, 1:] *= .7; v[2:, 0] = np.minimum(v[2:, 0], v[1, 0]*.7); return v
    gap = lambda n, m: (EB[n][5]/REV[n][5]-m)*np.minimum(1, np.maximum(0, np.arange(11)-1)/4)*REV[n]; sgv = np.array([s.series['sg'][n] for n in CASES] if isinstance(s.series['sg'], dict) else s.series['sg'], float); OM14 = sgv[1]+gap('ba', .142); OM15 = sgv[2]+gap('bu', .152); OMO1 = [47.5, 208, 226, 243, 259, 275, 291, 307, 323, 339, 355]; OMO2 = [48, 215, 248, 284, 323, 365, 410, 457, 505, 553, 600]
    T0 = (dt.date.fromisoformat(DAY)-dt.date.fromisoformat(s.pub['date'])).days/365.25; when = f'in the money of {dt.date.fromisoformat(DAY):%-d %B %Y}'
    T = [('now', 'Model as it stands', {}, {}),
      ('lv50', 'Liver share stops at 50% in base', dict(lv_s=base(np.minimum(bl, .50))), {}), ('lv65', 'Liver share reaches 65%, the middle of the company\'s range, by 2033 in base', dict(lv_s=base([.455, .50, .54, .575, .60, .62, .64, .65, .65, .65, .65])), {}),
      ('don_dn', 'Donors fall 3% a year until 2031 in base', dict(don=base(don+[15750*.97**i for i in range(1, 5)]+[15750*.97**4]*5)), {}), ('don_up', 'Donors grow 3% a year from 2028 in base, as before 2025', dict(don=base(don+[15750*1.03**i for i in range(1, 10)])), {}),
      ('px_dn', 'Product price 10% lower from 2028 in every case', dict(p_pr=yrs(lambda x: x*.9, 2)), {}), ('px_up', 'Product price up 2% a year from 2027 in base', dict(p_pr=base([69.2]+[69.2*1.02**i for i in range(1, 11)])), {}), ('fl_dn', 'Flights bring in 20% less per case from 2027 in every case', dict(p_fl=yrs(lambda x: x*.8)), {}),
      ('fl_c', 'Flights cost 5 points more of their sales in every case', dict(cp_fl=yrs(lambda x: x+.05)), {}), ('sg_up', 'Selling and administration 10% higher from 2027', dict(sg=yrs(lambda x: x*1.1)), {}), ('m30', 'Selling and administration cut so that base reaches a 30% margin in 2031', dict(sg=base([47.5, 200, 203, 201, 187, 157, 170, 183, 196, 208, 220]), tm=lambda v: np.array([v[0], .30, v[2]])), {}),
      ('ht0', 'Heart trial brings nothing', dict(p_ht=0.), {}), ('ht1', 'Heart trial is sure to win', dict(p_ht=1.), {}), ('lg0', 'Lung trial brings nothing', dict(p_lg=0.), {}), ('lg1', 'Lung trial is sure to win', dict(p_lg=1.), {}), ('kd0', 'No kidney approval', dict(p_kd=0.), {}), ('kd1', 'Kidney is sure to be approved', dict(p_kd=1.), {}), ('win3', 'All three are sure to win', dict(p_ht=1., p_lg=1., p_kd=1.), {}), ('htlate', 'Heart and lung approvals two years later', dict(ht_u=lambda v: later(later(v)), lg_u=lambda v: later(later(v))), {}),
      ('eu0', 'Europe stays at 2026 volume in every case', dict(eu_n=yrs(lambda x: x*0+400)), {}), ('eu2', 'Twice as many cases in Europe from 2028 in base', dict(eu_n=lambda v: np.vstack([v[:2], np.column_stack([v[2:, 0], v[2:, 1]*2, v[2:, 2]])])), {}),
      ('cash', 'Notes repaid in cash in every case', dict(conv_cv=0., repay_cv=lambda v: np.vstack([v[:2], v[2:3]*0+460.004, v[3:]])), dict(auto=False)), ('fit', 'Fitting out the building costs 50 more', dict(capex_core_d=at(1, 50.)), {}), ('suit', 'Lawsuit costs 100 more in 2028', dict(leg=at(2, 100.)), {}),
      ('r9', 'Discount rate 9%', dict(wacc=.09), {}), ('r11', 'Discount rate 11%', dict(wacc=.11), {}), ('r12', 'Discount rate 12%', dict(wacc=.12), {}),
      ('m_lo', 'Exit multiples 25% lower, both years', {}, dict(mf=.75)), ('m_hi', 'Exit multiples 25% higher, both years', {}, dict(mf=1.25)), ('peer', 'Exit at my own peers: 1.59, 4.50 and 6.17 times sales in 2031', dict(exit_s5=[1.59, 4.50, 6.17], exit_s10=[1.59, 4.23, 5.75]), dict(follow=False)), ('xold', 'Exit multiples as they were before 26 December 2026', dict(exit_s5=[1., 3.65, 6.04], exit_s10=[1., 3.21, 4.53]), dict(follow=False)), ('noind', 'Exit multiples without the industry ratio', dict(exit_s5=[2.72, 4.59, 6.39], exit_s10=[2.70, 4.45, 5.64]), dict(follow=False)), ('nosell', 'No new shares sold in 2029 to 2031', {}, dict(sell=False)),
      ('om14', 'Base operating margin 14.2% in 2031, the middle of similar companies, and as much lower later. The multiple follows it', dict(sg=base(OM14), tm=lambda v: np.array([v[0], .16, v[2]])), {}), ('om14b', 'The same, and 15.2% in bull', dict(sg=lambda v: np.column_stack([v[:, 0], OM14, OM15]), tm=lambda v: np.array([v[0], .16, .19])), {}), ('omold', 'Margins of 20% in base and 26% in bull in 2031, as before the second review', dict(sg=lambda v: np.column_stack([v[:, 0], OMO1, OMO2]), tm=lambda v: np.array([v[0], .22, .30])), {}), ('gm3', 'Gross margin 3 points lower in every case from 2028', dict(cp_us=yrs(lambda x: x+.03, 2), cp_fl=yrs(lambda x: x+.03, 2), cp_su=yrs(lambda x: x+.03, 2)), {}), ('bearold', 'The bear of the first two versions: share slips to 42%, price falls 10%, a fifth of flights and surgeons goes, costs are cut', dict(lv_s=bear([.45, .475, .47, .455, .44, .425, .41, .40, .39, .38, .37]), p_pr=bear([69.2, 68.5, 66.5, 64.5, 62.6, 62.0, 61.4, 60.8, 60.2, 59.6, 59.0]), p_fl=bear([26.0, 26.0, 23.4]+[20.8]*8), p_su=bear([24.2, 24.2, 21.8]+[19.4]*8), cp_us=bear([.197, .20, .205, .215, .225, .23, .235, .24, .245, .25, .25]), sg=bear([47, 205, 212, 208, 200, 190, 182, 176, 171, 166, 161]), tm=lambda v: np.array([.04, v[1], v[2]])), {}),
      ('dcfo', 'Cash flow alone: no sale price in 2031, no buyer', dict(w_cust=0., w_exit=0., w_dcf=1.), {}),
      ('nosale', 'No buyer', sale(0.), {}), ('sale33', 'A sale at the pace of the industry record, 33%', sale(.333), {}),
      ('sale10', 'A sale in 10% of futures, as in the first draft', sale(.10), {}), ('cashb', 'Notes repaid in cash in base too, with a second loan of 200', dict(conv_cv=base([0]*11), repay_cv=base([0, 0, 460.004]+[0]*8), draw_nl=base([0, 150, 200]+[0]*8), repay_nl=base([0]*3+[50, 100, 100, 100]+[0]*4)), dict(auto=False)),
      ('bund', 'Centres stop buying the bundle: 30% of flight and surgeon sales per case go from 2028, in every case', dict(p_fl=bund, p_su=bund), {}), ('svc10', 'Flights and surgeons bring in 10% less per case from 2028 in every case', dict(p_fl=yrs(lambda x: x*.9, 2), p_su=yrs(lambda x: x*.9, 2)), {}),
      ('o_2nd', 'Case odds 36/40/24: the second reader\'s', {}, dict(odds=(.36, .40, .24))), ('o_avg', 'Case odds 42/34/24: my second rule, the average of two counts', {}, dict(odds=(.42, .34, .24))), ('o_old', 'Case odds 35/40/25: my first rule', {}, dict(odds=(.35, .40, .25))), ('o_rev', 'Case odds 32/40/28: the first reviewer\'s', {}, dict(odds=(.32, .40, .28))),
      ('gd_hi', f'First 2027 guide with a middle of at least 924 (20% growth): case odds move to {od(np.array(s.odds)*GUIDE)}', {}, dict(odds=tuple(np.array(s.odds)*GUIDE))), ('gd_lo', f'First 2027 guide below that: case odds move to {od(np.array(s.odds)*(1-GUIDE))}', {}, dict(odds=tuple(np.array(s.odds)*(1-GUIDE)))),
      ('ev_hi', f'The guide of at least 924 again, {when}', {}, dict(odds=tuple(np.array(s.odds)*GUIDE), t=T0)), ('ev_lo', f'The guide below that again, {when}', {}, dict(odds=tuple(np.array(s.odds)*(1-GUIDE)), t=T0))]
    out = []
    for k, lab, ch, kw in T: r = case(ch, **kw); out.append(dict(key=k, label=lab, **r)); print(f"{k:8s} {r['cases']} w {r['weighted']} start {r['start']} {'cap' if r['cap'] else ''}")
    # ---- trial results: only the odds of the trial group move; everything else keeps its own
    mx = S.Mixer('TMDX'); P3 = np.array(mx.odds); ix, q = mx.grid(); h = ix['trials']
    def mix(w=None, **p):
        old = {k: mx.scalars[k] for k in p}; mx.scalars.update({k: [v]*3 for k, v in p.items()}); V, p5 = mx.value_mixes(ix); mx.scalars.update(old); qq = q if w is None else q*w[h]; qq = qq/qq.sum(); z = mx.zone(V, p5, qq)
        return dict(cases=[round(float((V[1]*qq*(h == j)).sum()/(qq*(h == j)).sum()), 1) for j in range(3)], weighted=round(float(z['weighted']), 1), start=[round(float(x), 1) for x in z['start']], cap=bool(z['limited']))
    SO = []
    for k2, o2 in (('s_2nd', (.36, .40, .24)), ('s_avg', (.42, .34, .24)), ('s_old', (.35, .40, .25)), ('s_rev', (.32, .40, .28))):
        keep = mx.odds; mx.odds = np.array(o2); ix2, q2 = mx.grid(); V2, p52 = mx.value_mixes(ix2); z2 = mx.zone(V2, p52, q2); mx.odds = keep; h2 = ix2['core']
        SO.append((k2, '/'.join(f'{100*x:.0f}' for x in o2), dict(cases=[round(float((V2[1]*q2*(h2 == j)).sum()/(q2*(h2 == j)).sum()), 1) for j in range(3)], weighted=round(float(z2['weighted']), 1), start=[round(float(x), 1) for x in z2['start']], cap=bool(z2['limited'])))); print(k2, SO[-1][2])
    ph = np.array(mx.scalars['p_ht'], float); W = mix(ph, p_ht=1.); X = mix(1-ph, p_ht=0.); N = mix(); e = float(P3@ph); print('strict', N, '\nheart yes', W, '\nheart no', X, '\ntie', round(e*W['weighted']+(1-e)*X['weighted'], 1))
    for k, l, r in (*[(k2, f'Stricter test at case odds {l2}', x2) for k2, l2, x2 in SO], ('snow', 'Stricter test: each group at its own odds. Case columns are by trial case', N), ('hwin', 'Stricter test, heart trial wins and is approved', W), ('hlose', 'Stricter test, heart trial or approval fails', X)): out.append(dict(key=k, label=l, **r))
    now = out[0]; assert abs(now['start'][1]-s.pub['zone']['start'][2]) < .2 and abs(now['start'][0]-s.pub['zone']['start'][0]) < .2, 'published range not reproduced'
    lab = lambda r: 'Buy more' if s.price <= r['start'][0]*1 else 'Start buying' if s.price <= r['start'][1] else 'Watch' if s.price <= 1.25*r['start'][1] else 'Avoid'
    for x in out: x['signal'] = lab(x)
    print({n: [x['key'] for x in out if x['signal'] == n] for n in ('Buy more', 'Start buying', 'Watch', 'Avoid')})
    if '--dry' not in sys.argv:
        f = R/'companies/TMDX/event.json'; e = json.loads(f.read_text()); w = {x['key']: x for x in out}; hi, lo = w['ev_hi'], w['ev_lo']; edge = 1.25*lo['start'][1]; e.update(chance=round(float(np.array(s.odds)@GUIDE), 2), win=hi['start'], lose=lo['start'])
        e['note'] = f"Both ranges are {when}. At today's price of ${s.price:.2f} the word would be {hi['signal']} after a good guide and {lo['signal']} after a weak one. The weak case is close: Avoid starts at about ${edge:.2f}."; f.write_text(json.dumps(e, ensure_ascii=False))
    if '--dry' not in sys.argv: (R/'companies/TMDX/data/processed/reruns.json').write_text(json.dumps(dict(rows=out), indent=1, default=float))
if __name__ == "__main__": big_stack(main)
