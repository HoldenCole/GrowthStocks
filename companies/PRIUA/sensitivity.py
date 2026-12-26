"""Reruns every formula of the PRIUA model with one change at a time and writes data/processed/reruns.json, which the WhatIf tab shows.
Uses the shared formula evaluator (shared/strict/evaluator.py); nothing in shared/ is changed. Run it, then rebuild PRIUA."""
import sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict')]
from evaluator import *
N = 11; INDF = .965**(1/3)
def main():
    s = Workbook('PRIUA'); s.cases(); G = {k: s.m.wb['Inputs'][v.split('!')[1].replace('$', '')].value for k, v in s.meta['G'].items() if k in ('zl', 'zh', 'zr', 'mos')}; fr = s.pub['frontier']; c3 = np.arange(3)
    def case(ch, odds=None, me=None, half=False, kw_path=.561):
        sc, sr = s.pick({}, c3); sc = {k: v.copy() for k, v in sc.items()}; sr = {k: v.astype(float).copy() for k, v in sr.items()}
        for k, f in ch.items(): d = sc if k in sc else sr; d[k] = np.asarray(f(d[k]) if callable(f) else np.broadcast_to(f, d[k].shape), float)
        for _ in range(8 if ch else 0):                 # the bear's new shares (2028) sell at the lower of the price path and the case's own worth
            with np.errstate(**QUIET): s.run(sc, sr, 3)
            sr['px_index'][2, 0] = min(kw_path, max(1., s.value('val')[0])*(1+sc['wacc'][0])**(s.value('y5')[0]-3)/s.price)
        with np.errstate(**QUIET): s.run(sc, sr, 3); v = s.value('val'); net = s.row('cash', 5)-s.row('debt', 5)-s.row('cl', 5)+sc['other_claims']; cut = net/2 if half else 0*net; v = v-sc['w_exit']*cut/s.row('sh', 5)/(1+sc['wacc'])**s.value('y5'); pv5 = s.value('pvexit'); p5 = s.value('p5')-cut/s.row('sh', 5); at = lambda x: np.maximum(.01, (x*s.value('e5')+net)/s.row('sh', 5))/(1+sc['wacc'])**s.value('y5'); V = [v+sc['w_exit']*(at(x)-pv5) for x in (G['zl'], 1, G['zh'])]
        q = s.odds if odds is None else np.array(odds); me = fr['me'] if me is None else me; w = sc['wacc'][1]; pv = fr['px']/(1+w)**fr['yr']; y = float(s.value('y5')[0]); fair = [me*pv+(1-me)*float(x@q) for x in V]; px5 = me*pv*(1+w)**y+(1-me)*float(p5@q); top = min(fair[2], px5/(1+G['zr'])**y)
        return dict(cases=[round(float(x), 1) for x in v], weighted=round(float(v@q), 1), fair=round(fair[1], 1), start=[round(min(fair[0], top*(1-G['mos'])), 1), round(top, 1)], cap=bool(top < fair[2]))
    def yrs(f, a=1):                                    # change years a onward
        def g(v): v = v.copy(); v[a:] = f(v[a:]); return v
        return g
    def col(j, f, a=1):                                 # one case only
        def g(v): v = v.copy(); v[a:, j] = f(v[a:, j]); return v
        return g
    zero = yrs(lambda x: x*0); arr = lambda *a: np.r_[np.array(a, float), np.zeros(N-len(a))]
    def base(x):                                        # replace the base case column of a yearly input
        def g(v): v = v.copy(); v[:, 1] = x; return v
        return g
    full = dict(capex_plant_d=base(arr(5, 370, 375)), draw_plant=base(arr(0, 0, 300)), repay_plant=base(arr(0, 0, 0, 0, 0, 100, 100, 100)), opex_plant=base(np.r_[0, 0, 8, [15]*8])); none = dict(capex_plant_d=base(arr(5, 25)), draw_plant=base(0), repay_plant=base(0), opex_plant=base(0))
    def as_base(v): v = v.copy(); v[:, 2] = v[:, 1]; return v
    nodeal = dict(pA=0., pB=0., u_fo=zero, capex_plant_d=as_base, draw_plant=as_base, repay_plant=as_base, opex_plant=as_base, opex=as_base)
    aid14 = lambda v: np.where((np.arange(N)[:, None] > 0) & (np.arange(3) > 0), 14., v); old_oth = [0, 11, 14, 16, 18, 19, 21, 22, 24, 25, 26]
    T = [('now', 'Model as it stands', {}, {}),
      ('signed', 'Deal A is signed: certain in base and bull, odds 10/50/40, plant built in full', dict(pA=np.array([0, 1., 1.]), **full), dict(odds=(.10, .50, .40))), ('silence', 'No order above 20 aircraft by the end of 2027: odds 60/35/5', {}, dict(odds=(.60, .35, .05))), ('nolarge', 'No large deal in any case', nodeal, {}),
      ('odds1', 'Bull odds 25%, bear 30%', {}, dict(odds=(.30, .45, .25))), ('odds2', 'Bull odds 15%, bear 40%', {}, dict(odds=(.40, .45, .15))),
      ('rate_lo', 'Large deals at 12% of the claim, the low end of the record: odds 40/48/12, deals 10% and 3% in the base case', dict(pA=np.array([0, .10, 1.]), pB=np.array([0, .03, .5])), dict(odds=(.40, .48, .12))), ('rate_hi', 'Large deals at 31% of the claim, the high end: odds 28/42/30, deals 30% and 10% in the base case', dict(pA=np.array([0, .30, 1.]), pB=np.array([0, .10, .5])), dict(odds=(.28, .42, .30))),
      ('aid0', 'Aid ends and nothing replaces it, all cases', dict(u_aid=zero), {}), ('aid14', 'Aid returns to its 2022 to 2024 pace of 14 a year in base and bull', dict(u_aid=aid14), {}),
      ('oth10', 'Non-aid orders stay at 10 a year in the base case', dict(u_oth=base(np.r_[0, [10.]*10])), {}), ('oth26', 'Non-aid orders rise to 26 a year in the base case, my first version', dict(u_oth=base(np.array(old_oth, float))), {}),
      ('ord+5', 'Five more ordinary aircraft a year in the base case', dict(u_oth=col(1, lambda x: x+5)), {}), ('ord-5', 'Five fewer ordinary aircraft a year in the base case', dict(u_oth=col(1, lambda x: x-5)), {}),
      ('plant', 'Management builds the whole plant with no large order, base case', full, {}), ('noplant', 'The plant is not built without a large order, base case', none, {}), ('slip', 'The four December aircraft slip into 2027 in the base case', dict(u_bk=base(arr(14, 4))), {}),
      ('price-10', 'Price of every new aircraft 10% lower, same parts cost', dict(p_ord=yrs(lambda x: x*.9), p_big=yrs(lambda x: x*.9), m_air=yrs(lambda x: x/.9), m_big=yrs(lambda x: x/.9)), {}), ('mat46', 'Materials 46% of ordinary sales in the base case, the average of the clean batches', dict(m_air=col(1, lambda x: x*0+.46)), {}), ('mat51', 'Materials 51% of ordinary sales in base and bull, the latest batch', dict(m_air=lambda v: np.column_stack([v[:, 0], np.r_[v[0, 1], [.51]*10], np.r_[v[0, 2], [.51]*10]])), {}),
      ('opex+15', 'Fixed cost 15% higher from 2027', dict(opex=yrs(lambda x: x*1.15)), {}), ('opex-15', 'Fixed cost 15% lower from 2027', dict(opex=yrs(lambda x: x*.85)), {}), ('r10', 'Discount rate 10%', dict(wacc=.10), {}), ('r14', 'Discount rate 14%', dict(wacc=.14), {}),
      ('own10', 'Test with my own peers: buyers pay 10x EBITDA (base 2.5x, bull 3.3x sales) in place of the shared formula', dict(exit_eb5=np.array([5, 10, 10.])), {}), ('noind', 'Without the industry ratio', dict(exit_eb5=lambda v: v/INDF, exit_s5=lambda v: v/INDF, exit_eb10=lambda v: v/INDF, exit_s10=lambda v: v/INDF), {}), ('gmrep', 'Shared formula with gross margin as reported, materials only: bear 2.5x, base 3.0x, bull 3.8x sales', dict(exit_eb5=np.array([5, 12.179, 11.521]), exit_s5=np.array([2.467, 2, 3.])), {}), ('oldbear', 'Buyers pay 0.5x sales in the bear case, my first figure', dict(exit_s5=np.array([.5, 2, 3.])), {}), ('bearwas', 'The bear before its review of 26 December 2026: 7 aircraft in 2031, flat price, stock written down', dict(u_bk=col(0, lambda x: np.array([14, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0], float), 0), u_oth=col(0, lambda x: np.array([0, 5, 6, 6, 7, 7, 7, 8, 8, 8, 8], float), 0), p_ord=col(0, lambda x: np.array([28.6, 26.0, 26.0, 26.0, 26.0, 26.0, 26.0, 26.0, 26.0, 26.0, 26.0], float), 0), m_air=col(0, lambda x: np.array([0.56, 0.53, 0.53, 0.53, 0.53, 0.53, 0.53, 0.53, 0.53, 0.53, 0.53], float), 0), svc_r=col(0, lambda x: np.array([0.04, 0.2, 0.2, 0.2, 0.2, 0.2, 0.2, 0.2, 0.2, 0.2, 0.2], float), 0), oneoff=col(0, lambda x: np.array([0, 0, 50, 0, 0, 0, 0, 0, 0, 0, 0], float), 0), inv_pct=col(0, lambda x: np.array([0.25, 0.6, 0.55, 0.45, 0.45, 0.45, 0.45, 0.45, 0.45, 0.45, 0.45], float), 0), opex=col(0, lambda x: np.array([46, 140, 116, 92, 84, 80, 80, 82, 84, 86, 88], float), 0), eq_raise=col(0, lambda x: np.array([0, 0, 45.55, 0, 0, 0, 0, 0, 0, 0, 0], float), 0), tm=np.array([.04, .17, .2]), exit_s5=np.array([1.2165, 2, 3.]), exit_s10=np.array([1.270, 1.8, 2.5])), dict(kw_path=.371)),
      ('bear7', 'Bear stays at 7 aircraft a year in 2031, all else as now', dict(u_oth=col(0, lambda x: np.array([0.0, 5.0, 5.5, 6.0, 6.5, 7.0, 7.0, 8.0, 8.0, 8.0, 8.0], float), 0), opex=col(0, lambda x: np.array([46.0, 140.0, 113.75, 92.0, 81.75, 80.0, 80.0, 82.0, 84.0, 86.0, 88.0], float), 0), eq_raise=col(0, lambda x: np.array([0, 0, 74.34, 0, 0, 0, 0, 0, 0, 0, 0], float), 0), tm=np.array([0.0575, .17, .2]), exit_s5=np.array([1.46, 2, 3.]), exit_s10=np.array([1.65, 1.8, 2.5])), dict(kw_path=.469)), ('bearrec', 'Bear at the record of past earners at this price level (0.64 to 0.72): 18 aircraft in 2031', dict(u_oth=col(0, lambda x: np.array([0.0, 5.0, 8.25, 11.5, 14.75, 18.0, 18.0, 20.57, 20.57, 20.57, 20.57], float), 0), opex=col(0, lambda x: np.array([46.0, 140.0, 126.12, 116.75, 118.88, 129.5, 129.5, 138.57, 140.57, 142.57, 144.57], float), 0), eq_raise=col(0, lambda x: np.array([0, 0, 180.29, 0, 0, 0, 0, 0, 0, 0, 0], float), 0), tm=np.array([0.1951, .17, .2]), exit_s5=np.array([2.608, 2, 3.]), exit_s10=np.array([2.455, 1.8, 2.5])), dict(kw_path=.807)), ('noraise', 'No new shares in the bear case', dict(eq_raise=0.), {}), ('csg', 'Buyers pay 6.6x EBITDA in 2031, as for CSG, in base and bull', dict(exit_eb5=np.array([5, 6.6, 6.6])), {}), ('czech', 'Buyers pay 8x and 9x, my first version', dict(exit_eb5=np.array([5, 8, 9.])), {}), ('ctrl', 'Buyers pay 13.5x, the middle of the controlled peers, no cuts', dict(exit_eb5=np.array([5, 13.5, 13.5])), {}), ('all13', 'Buyers pay 22.7x, the middle of all 13 European peers, no cuts', dict(exit_eb5=np.array([5, 22.7, 22.7])), {}),
      ('halfcash', 'Buyers in 2031 count only half of the cash that has piled up', None, {}), ('me0', 'No odds on the big idea', {}, dict(me=0.)), ('me15', 'Big idea at 15%, as on the first-look page', {}, dict(me=.15))]
    out = []
    for k, lab, ch, kw in T:
        r = case({}, half=True) if k == 'halfcash' else case(ch, **kw)
        out.append(dict(key=k, label=lab, **r)); print(f"{k:10s} {r['cases']} w {r['weighted']} fair {r['fair']} start {r['start']} {'cap' if r['cap'] else ''}")
    now = out[0]; assert abs(now['start'][1]-s.pub['zone']['start'][2]) < .2 and abs(now['start'][0]-s.pub['zone']['start'][0]) < .2, 'published range not reproduced'
    lab = lambda r: 'Start buying or better' if s.price <= r['start'][1] else 'Watch' if s.price <= 1.25*r['start'][1] else 'Avoid'
    for x in out: x['signal'] = lab(x)
    print({n: [x['key'] for x in out if x['signal'] == n] for n in ('Start buying or better', 'Watch', 'Avoid')}); f = lambda b: case({}, odds=(.55-b, .45, b))
    print('bull odds for Watch, Start buying:', [next((round(b, 3) for b in np.arange(.15, .55, .005) if lab(f(b)) in w), None) for w in (('Watch', 'Start buying or better'), ('Start buying or better',))])
    print('exit multiple (base and bull alike, x EBITDA) for Watch, Start buying:', [next((round(b, 1) for b in np.arange(9, 30, .1) if lab(case(dict(exit_eb5=np.array([5, 12.24*b/10, b])))) in w), None) for w in (('Watch', 'Start buying or better'), ('Start buying or better',))])
    if '--dry' not in sys.argv: (R/'companies/PRIUA/data/processed/reruns.json').write_text(json.dumps(dict(rows=out), indent=1))
big_stack(main)
