"""Reruns every formula of the 475040 model with one change at a time and writes data/processed/reruns.json, which the WhatIf tab shows.
In every rerun new shares are sold on the market path of the changed case, and stock pay is given at no more than its own worth. Uses the shared formula evaluator (shared/strict/evaluator.py); nothing in shared/ is changed.
--path prints the price path that the model file should hold. Run it, then rebuild 475040."""
import sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict'), str(R/'shared/scripts')]
from evaluator import *
from fair_multiple import look, peers
RATIO = peers(R/'companies/475040/data/processed/industry_peers.csv')[0]
N = 11; DISC = .20
def main():
    s = Workbook('475040'); s.cases(); G = {k: s.m.wb['Inputs'][v.split('!')[1].replace('$', '')].value for k, v in s.meta['G'].items() if k in ('zl', 'zh', 'zr', 'mos')}; fr = s.pub['frontier']; c3 = np.arange(3); odds0 = np.array(s.odds, float)
    def settle(sc, sr, loops=80, own=False):
        """Shares that fund a need sell on the market path, less 20%: from today's price to the case's own 2031 price if it carries on, in even yearly percentage steps, then up with the discount rate. Stock pay is given at the lower of that and the case's own worth (sbc_dil). The bear sells nothing and stays at its worth. own=True: base case at its own worth less 20%, as before."""
        for i in range(loops):
            with np.errstate(**QUIET): s.run(sc, sr, 3); worth = (s.value('dcf')+s.value('pvexit'))/2; worth[0] = s.value('val')[0]; y5 = s.value('y5')[0]; t = y5-5+np.arange(N); p5 = s.value('pvexit')*(1+sc['wacc'])**y5
            w = worth[None, :]*(1+sc['wacc'])**t[:, None]/s.price; k = np.arange(N)[:, None]; path = np.maximum(p5/s.price, .001)**(np.minimum(k, 5)/5)*(1+sc['wacc'])**np.maximum(k-5, 0); w0 = w.copy(); w[:, 2] = path[:, 2]
            if not own: w[:, 1] = path[:, 1]
            new = np.maximum(w*(1-DISC), .0005); new[0] = 1; gap = np.abs(new/sr['px_index']-1).max(); sr['px_index'] = np.sqrt(new*sr['px_index']); sc['cp_cb'] = np.full(3, sr['px_index'][1, 2]/(1-DISC)*s.price)
            d = np.maximum(1, (w/np.maximum(w0, 1e-4))[1:6].mean(0)); d[0] = 1; sc['sbc_dil'] = np.minimum(d, 20.)
            if gap < .002: break
        return w
    def multiples(sc, sr):
        """Sale multiples of 2031 and 2036 for base and bull at the changed case's own growth and margins, as on the PastPrices tab."""
        with np.errstate(**QUIET): s.run(sc, sr, 3)
        r = lambda k, y: s.row(k, y); gr = lambda y: r('rev', y)/r('rev', y-1)-1
        for key, y in (('exit_s5', 5), ('exit_s10', 10)):
            job = r('fixc', y)-sc['plat']*r('fix', y); gm = (r('gp', y)-job*(1+(r('rent', y)+r('dep', y)+r('amort', y))/r('fixc', y)))/r('rev', y); om = r('ebit', y)/r('rev', y); g1 = gr(y); a = np.clip(gr(10), sc['tg'], .2); g2 = gr(6) if y == 5 else a-(a-sc['tg'])/10
            for j in (1, 2): sc[key][j] = look(g1[j], g2[j], gm[j], om[j], RATIO)['middle']
    def case(ch, odds=None, me=None, add=0., path=True, own=False):
        sc, sr = s.pick({}, c3); sc = {k: v.copy() for k, v in sc.items()}; sr = {k: v.astype(float).copy() for k, v in sr.items()}
        for k, f in ch.items(): d = sc if k in sc else sr; assert k in d, k; d[k] = np.asarray(f(d[k]) if callable(f) else np.broadcast_to(f, d[k].shape), float)
        st = sc['early']+sc['late']; sc['w_cust'] = st; sc['w_dcf'] = sc['w_exit'] = (1-st)/2; sr['noncash'][2, 0] = (sc['q0']*sc['ip0']+sc['q1']*sc['ip1']+sc['q2']*sc['ip2'])[0]
        if ch and not {'exit_s5', 'exit_metric'} & set(ch): multiples(sc, sr)
        if path and ch: settle(sc, sr, own=own)
        with np.errstate(**QUIET): s.run(sc, sr, 3); v = s.value('val'); net = s.row('cash', 5)-s.row('debt', 5)+sc['other_claims']; pv5 = s.value('pvexit'); p5 = s.value('p5'); at = lambda x: np.maximum(.01, (x*s.value('e5')+net)/s.row('sh', 5))/(1+sc['wacc'])**s.value('y5'); V = [v+sc['w_exit']*(at(x)-pv5) for x in (G['zl'], 1, G['zh'])]
        q = odds0 if odds is None else np.array(odds); me = fr['me'] if me is None else me; w = sc['wacc'][1]; pv = fr['px']/(1+w)**fr['yr']; y = float(s.value('y5')[0]); fair = [me*pv+(1-me)*float(x@q)+add for x in V]; px5 = me*pv*(1+w)**y+(1-me)*float(p5@q)+add*(1+w)**y; top = min(fair[2], px5/(1+G['zr'])**y)
        return dict(cases=[round(float(x), 1) for x in v], carry=[round(float(x), 1) for x in (s.value('dcf')+pv5)/2], stop=[round(float(x), 1) for x in s.value('cust')], weighted=round(float(v@q), 1), fair=round(float(fair[1]), 1), start=[round(float(min(fair[0], top*(1-G['mos']))), 1), round(float(top), 1)])
    if '--path' in sys.argv:
        sc, sr = s.pick({}, c3); sr = {k: v.astype(float).copy() for k, v in sr.items()}; sc = {k: v.astype(float).copy() for k, v in sc.items()}; w = settle(sc, sr); p = sr['px_index']/(1-DISC); p[0] = 1
        print('CPB =', int(round(sc['cp_cb'][2], -1))); print('SBD =', [round(float(x), 2) for x in sc['sbc_dil']]); print('PATH = {'+', '.join(f"'{n}': {[1]+[round(float(x), 4) for x in p[1:, j]]}" for j, n in enumerate(('Bear', 'Base', 'Bull')))+'}'); return
    def yrs(f, a=1):                                    # change years a onward, all cases
        def g(v): v = v.copy(); v[a:] = f(v[a:]); return v
        return g
    def put(j, x):                                      # replace one case's column
        def g(v): v = v.copy(); v[:, j] = np.r_[np.array(x, float), [x[-1]]*(N-len(x))] if np.ndim(x) else x; return v
        return g
    def col(j, f, a=1):
        def g(v): v = v.copy(); v[a:, j] = f(v[a:, j]); return v
        return g
    bb = lambda f: (lambda v: np.column_stack([v[:, 0], np.r_[v[:1, 1], f(v[1:, 1])], np.r_[v[:1, 2], f(v[1:, 2])]]))    # base and bull
    ap = [20, 1365, 2330, 2967, 3000, 3000, 3000, 2900, 2500, 1900, 1300]; ot = [0, 241, 803, 1000, 1000, 1000, 1000, 900, 760, 560, 380]
    roy = [1200, 26704, 92320, 130424]+[round(130424*1.03**i) for i in range(1, 8)]; work = [6000, 23087, 17258, 17488]+[17488]*7; z = put(2, 0); W = lambda n: bb(lambda x: x*0+n)
    plan = dict(c_ap=z, c_ot=z, c_lg=z, wins=z, sg_d=z, jobs_x=z, tie=z, e2e_d=put(2, work), lic=put(2, roy)); v3 = lambda *x: np.array(x, float); L_ = lambda a: dict(early=v3(.25, a[0], .05), late=v3(.75, a[1], 0))
    px = lambda f: dict(p_ap=bb(f), p_ot=bb(f), p_new=bb(f))
    T = [('now', 'Model as it stands', {}, {}),
      ('plan', 'The prospectus comes true to 2029, then royalties grow 3% a year (shown in place of the bull case)', plan, {}),
      ('roy3', 'A quarter with royalties above 3,000 by the end of 2027: odds 15/50/35', {}, dict(odds=(.15, .50, .35))), ('walk', 'Aptiv drops the E2E project or its new camera: odds 75/20/5', {}, dict(odds=(.75, .20, .05))),
      ('odds1', 'Bull odds 25%, bear 31%', {}, dict(odds=(.31, .44, .25))), ('odds2', 'Bull odds 10%, bear 46%', {}, dict(odds=(.46, .44, .10))),
      ('w6', 'Six new contracts a year, base and bull', dict(wins=W(6)), {}), ('w4', 'Four new contracts a year, base and bull', dict(wins=W(4)), {}), ('w3', 'Three new contracts a year, base and bull', dict(wins=W(3)), {}), ('w2', 'Two new contracts a year, base and bull', dict(wins=W(2)), {}), ('w0', 'Nothing more is won, base and bull', dict(wins=W(0)), {}),
      ('sg_plan', 'Signed contracts run on the prospectus plan in the base case: no delay, all the cars', dict(c_ap=put(1, ap), c_ot=put(1, ot)), {}), ('sg60', 'Signed cars at 60% of plan instead of 75%, base case', dict(c_ap=col(1, lambda x: x*.8), c_ot=col(1, lambda x: x*.8)), {}),
      ('p+20', 'Royalty per car 20% higher, base and bull', px(lambda x: x*1.2), {}), ('p-20', 'Royalty per car 20% lower, base and bull', px(lambda x: x*.8), {}), ('p69', 'Every car earns 6,900 won, as Cerence does on voice software, base and bull', px(lambda x: x*0+6900), {}), ('p103', 'Every car earns 10,300 won, as Seeing Machines does, base and bull', px(lambda x: x*0+10300), {}),
      ('jobs4', 'Development jobs do not follow contracts: 6 a year in the base case, staff cost unchanged', dict(jobs_x=lambda v: np.column_stack([v[:, 0], np.r_[v[:2, 1], np.full(9, 1.8)], v[:, 2]]), fix=col(1, lambda x: x*.80/.929, 2)), {}),
      ('fix+10', 'Fixed cost 10% higher, base and bull', dict(fix=bb(lambda x: x*1.1)), {}), ('fix-10', 'Fixed cost 10% lower, base and bull', dict(fix=bb(lambda x: x*.9)), {}), ('plat', 'A third of the staff, not half, is needed however few jobs there are', dict(plat=1/3), {}), ('notie', 'Staff cost does not follow the number of jobs', dict(tie=0.), {}), ('rent0', 'The new leases are sublet: rent 3,000 a year from 2028, base case', dict(rent=col(1, lambda x: x*0+3000, 2)), {}),
      ('ip0', 'Nobody ever buys the software, bear and base', dict(ip1=0., ip2=0.), {}), ('ip1', 'The software always fetches 27,160, bear and base', dict(q0=0., q1=1., q2=0.), {}), ('ip2', 'The software always fetches 54,320, bear and base', dict(q0=0., q1=0., q2=1.), {}),
      ('rush', 'The board always stops at the end of 2026, bear and base', dict(early=v3(1, 1, .05), late=v3(0, 0, 0)), {}), ('wait1', 'The board never stops in 2026: bear and base wait to the end of 2027', dict(early=v3(0, 0, .05), late=v3(1, .4, 0)), {}), ('on', 'The base case always carries on', L_((0, 0)), {}),
      ('worth', 'The base case sells new shares at its own worth less 20%, not on the market path (as before)', dict(wacc=lambda x: x), dict(own=True)), ('late55', 'Base case: 55% odds of a stop at the end of 2027, not 25%', L_((.15, .55)), {}),
      ('nobid', 'Aptiv never buys the rest in the bull case', dict(early=v3(.25, .15, 0)), {}), ('old12', 'Sale at 12 times EBITDA in 2031 and 10 times in 2036, as before 26 December 2026', dict(exit_metric=v3(2, 1, 1)), {}), ('own', 'Sale at my own six named peers: 3.2 times sales in base, 7.6 in bull', dict(exit_s5=v3(.8, 3.2, 7.55)), {}), ('noind', 'Without the industry ratio', dict(exit_s5=v3(.8, 3.97, 5.38), exit_s10=v3(.8, 3.65, 5.27)), {}),
      ('r10', 'Discount rate 10%', dict(wacc=.10), {}), ('r14', 'Discount rate 14%', dict(wacc=.14), {}), ('bid', 'Aptiv offers 30% above today\'s price within a year: 20% chance', {}, dict(bid=.2)),
      ('me0', 'No odds on the big idea', {}, dict(me=0.)), ('me10', 'Big idea at 10%', {}, dict(me=.10))]
    out = []
    for k, lab, ch, kw in T:
        kw = dict(kw); b = kw.pop('bid', 0); r = case(ch, **kw)
        if b: r = case(ch, add=b*(1.3*s.price/1.12-r['fair']))
        out.append(dict(key=k, label=lab, **r)); print(f"{k:8s} {r['cases']} carry {r['carry']} stop {r['stop']} w {r['weighted']} fair {r['fair']} start {r['start']}")
    now = out[0]; assert abs(now['start'][1]-s.pub['zone']['start'][2]) < 1 and abs(now['start'][0]-s.pub['zone']['start'][0]) < 1, 'published range not reproduced'
    lab = lambda r: 'Start buying or better' if s.price <= r['start'][1] else 'Watch' if s.price <= 1.25*r['start'][1] else 'Avoid'
    for x in out: x['signal'] = lab(x)
    print({n: [x['key'] for x in out if x['signal'] == n] for n in ('Start buying or better', 'Watch', 'Avoid')})
    f = lambda b: case({}, odds=(odds0[0]*(1-b)/(1-odds0[2]), odds0[1]*(1-b)/(1-odds0[2]), b)); g = np.arange(odds0[2], 1.0001, .005)
    lim = dict(watch=next((round(float(b), 3) for b in g if lab(f(b)) != 'Avoid'), None), start=next((round(float(b), 3) for b in g if lab(f(b)) == 'Start buying or better'), None), fair=next((round(float(b), 3) for b in g if f(b)['fair'] >= s.price), None))
    print({round(b, 3): (f(b)['weighted'], f(b)['fair'], f(b)['start'][1]) for b in (.3, .4, .5, *[x for x in lim.values() if x])}); print('bull odds for Watch, Start buying, fair value = price:', lim)
    if '--dry' not in sys.argv: (R/'companies/475040/data/processed/reruns.json').write_text(json.dumps(dict(rows=out, bull_odds=lim), indent=1))
big_stack(main)
