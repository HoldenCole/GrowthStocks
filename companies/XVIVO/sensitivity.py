"""Reruns every formula of the XVIVO model with one change at a time and writes data/processed/reruns.json, which the WhatIf tab shows.
Uses the shared formula evaluator (shared/strict/evaluator.py); nothing in shared/ is changed. In each rerun the share price path is redrawn through that rerun's own year-5 and year-10 prices, as in model.py. Run it, then rebuild XVIVO.
The FDA decision is an event, so it moves only the odds of the heart group (strict_test.py). Lungs, livers with kidneys, and overhead keep their own odds. An earlier version moved the whole cases, which was wrong."""
import sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict')]
import strict as S; from evaluator import *
import strict_test                                       # registers XVIVO's groups with strict.py
N = 11; LAUNCH = .8230                                   # weighted odds of US heart approval: .401x.66 + .359x.90 + .240x.98
def path(j, a, b): return np.array(([.95, .66, max(a*1.12, .42) if a < .5 else .6, a*1.06, a*1.02, a] if j == 0 else [1.]+[a**(y/5) for y in range(1, 6)])+[a*(b/a)**(y/5) for y in range(1, 6)])
def main():
    s = Workbook('XVIVO'); s.cases(); G = {k: s.m.wb['Inputs'][v.split('!')[1].replace('$', '')].value for k, v in s.meta['G'].items() if k in ('zl', 'zh', 'zr', 'mos')}; fr = s.pub['frontier']; c3 = np.arange(3)
    def case(ch, odds=None, me=None):
        sc, sr = s.pick({}, c3); sc = {k: v.copy() for k, v in sc.items()}; sr = {k: v.astype(float).copy() for k, v in sr.items()}
        for k, f in ch.items(): d = sc if k in sc else sr; d[k] = np.asarray(f(d[k]) if callable(f) else np.broadcast_to(f, d[k].shape), float)
        for _ in range(5 if ch else 1):
            with np.errstate(**QUIET): s.run(sc, sr, 3); v = s.value('val'); p5 = s.value('p5'); p10 = s.value('p10')
            if ch: sr['px_index'] = np.column_stack([path(j, max(.02, p5[j]/s.price), max(.02, p10[j]/s.price)) for j in range(3)])
        net = s.row('cash', 5)-s.row('debt', 5)+sc['other_claims']; pv5 = s.value('pvexit'); at = lambda x: np.maximum(.01, (x*s.value('e5')+net)/s.row('sh', 5))/(1+sc['wacc'])**s.value('y5'); V = [v+sc['w_exit']*(at(x)-pv5) for x in (G['zl'], 1, G['zh'])]
        q = s.odds if odds is None else np.array(odds); me = fr['me'] if me is None else me; w = sc['wacc'][1]; pv = fr['px']/(1+w)**fr['yr']; y = float(s.value('y5')[0]); fair = [me*pv+(1-me)*float(x@q) for x in V]; px5 = me*pv*(1+w)**y+(1-me)*float(p5@q); top = min(fair[2], px5/(1+G['zr'])**y)
        return dict(cases=[round(float(x), 1) for x in v], weighted=round(float(v@q), 1), fair=round(fair[1], 1), start=[round(min(fair[0], top*(1-G['mos'])), 1), round(top, 1)], cap=bool(top < fair[2]))
    yrs = lambda f, a=1: (lambda v: np.vstack([v[:a], f(v[a:])])); zero = yrs(lambda x: x*0)
    def base(x):
        def g(v): v = v.copy(); v[:, 1] = x; return v
        return g
    def row(first, *rest):                                # same path in every case, first column kept
        return lambda v: np.vstack([v[:1], np.repeat(np.array(rest, float)[:, None], 3, 1)])
    def later(v): v = v.copy(); v[2:, 1:] = v[1:-1, 1:]; v[1, 1:] = 0; return v
    OLDX = np.array([[300, 290, 280, 270, 262, 255, 250, 245, 240, 236, 232], [300]*4+[297, 294, 291, 288, 285, 282, 280], [300]+[303*1.01**i for i in range(10)]], float).T; OLDU = np.array([[32, 30, 27, 25, 24, 23, 22, 22, 22, 22, 22], [32, 32, 32, 31, 30, 29.5]+[29]*5, [32, 33, 34, 34.5, 35, 35.5, 36, 36.5, 37, 37.5, 38]], float).T   # price paths of the first version
    g3 = lambda a, g: [a*(1+g)**i for i in range(10)]; at_px = lambda r: r
    sale = lambda q: dict(w_cust=np.array(q), w_dcf=(1-np.array(q))/2, w_exit=(1-np.array(q))/2)
    P = np.array(s.odds); pa = np.array(s.scalars['p_hu'], float); assert abs(float(P@pa)-LAUNCH) < .001
    T = [('now', 'Model as it stands', {}, {}),
      ('hlose0', 'No US heart ever, case odds unchanged', dict(p_hu=0.), {}),
      ('cgone', 'The largest customer buys nothing after 2027, all cases', dict(cu_r=row(0, 85, *[0]*9)), {}), ('cstay', 'The largest customer never leaves and grows 3% a year, all cases', dict(cu_r=row(0, *g3(147, .03))), {}),
      ('lt_lo', 'Lung testing outside that customer stays at 6.5% of lungs, base case', dict(lt_s=base([.065]*11)), {}), ('lt_hi', 'Lung testing outside that customer as before the second review (8.8% in 2027, 10.7% by 2031), base case', dict(lt_s=base([.070, .088, .098, .103, .105, .107, .111, .115, .119, .123, .128])), {}), ('lt_all', 'The same in all three cases', dict(lt_s=np.array([[.066, .071, .07, .068, .066, .065, .066, .068, .069, .071, .072], [.070, .088, .098, .103, .105, .107, .111, .115, .119, .123, .128], [.072, .096, .118, .138, .158, .176, .187, .198, .208, .217, .225]]).T), {}), ('lt_px', 'Prices for lung testing 20% lower from 2027, all cases', dict(lt_p=yrs(lambda x: x*.8)), {}),
      ('lt_dn', 'Price per tested lung falls 2% a year from 2027, base case', dict(lt_p=base([300]+[306*.98**i for i in range(1, 11)])), {}),
      ('hx_lo', 'Heart outside the US reaches half my share, all cases', dict(hx_s=yrs(lambda x: x*.5)), {}), ('hx25', 'Heart outside the US 25% under my share, all cases', dict(hx_s=yrs(lambda x: x*.75)), {}), ('hp25', 'Heart prices 25% lower everywhere from 2027', dict(hx_p=yrs(lambda x: x*.75), hu_p=yrs(lambda x: x*.75)), {}), ('hp25u', 'Heart prices 25% higher everywhere from 2027', dict(hx_p=yrs(lambda x: x*1.25), hu_p=yrs(lambda x: x*1.25)), {}), ('hfee', 'Hearts sell at the US trial fee everywhere: US$32,000, SEK 306,000', dict(hx_p=yrs(lambda x: np.minimum(x, 306)), hu_p=yrs(lambda x: np.minimum(x, 32))), {}),
      ('hpold', 'Both heart prices as they were before the first review: abroad 300, US 32 falling to 29 in base', dict(hx_p=OLDX, hu_p=OLDU), {}), ('hpoldx', 'Only the heart price abroad as before the first review', dict(hx_p=OLDX), {}), ('hpoldu', 'Only the US heart price as before the first review', dict(hu_p=OLDU), {}),
      ('hp500', 'Heart price abroad SEK 500,000 in base and 550,000 in bull', dict(hx_p=lambda v: np.column_stack([v[:, 0], np.r_[400, v[1:, 1]*1.25], np.r_[400, v[1:, 2]*1.1]])), {}), ('hp500s', 'The same, with 20% fewer hearts in base and bull', dict(hx_p=lambda v: np.column_stack([v[:, 0], np.r_[400, v[1:, 1]*1.25], np.r_[400, v[1:, 2]*1.1]]), hx_s=lambda v: np.column_stack([v[:, 0], np.r_[v[:1, 1], v[1:, 1]*.8], np.r_[v[:1, 2], v[1:, 2]*.8]])), {}),
      ('late', 'US heart launch a year later in base and bull', dict(hu_s=later, hc_b=later), {}), ('early', 'US heart launch a year earlier in base', dict(hu_s=base([.0025, .045, .080, .110, .130, .145, .158, .168, .177, .185, .185]), hc_b=base([0, 50, 58, 64, 70, 75, 80, 85, 90, 95, 95])), {}), ('hush', 'US heart share half as high once approved', dict(hu_s=yrs(lambda x: x*.5)), {}),
      ('noliv', 'No US liver launch', dict(p_lu=0.), {}), ('usd', 'Dollar and euro at their 2026 averages, 9.57 and 10.96 kronor', dict(usd=yrs(lambda x: x*0+9.566), eur=yrs(lambda x: x*0+10.962)), {}), ('usd8', 'Dollar 10% weaker than today from 2027', dict(usd=yrs(lambda x: x*.9)), {}),
      ('sga', 'Selling and administration 10% higher from 2027', dict(sg_f=yrs(lambda x: x*1.1), sg_v=yrs(lambda x: x*1.1)), {}), ('capd', 'Development on the balance sheet 25% higher from 2027', dict(capex_dev_d=yrs(lambda x: x*1.25), dep_dev_r=yrs(lambda x: x*1.1)), {}), ('launch', 'Launch team twice as large', dict(hc_a=yrs(lambda x: x*2), hc_b=yrs(lambda x: x*2)), {}),
      ('r9', 'Discount rate 9%', dict(wacc=.09), {}), ('r11', 'Discount rate 11%', dict(wacc=.11), {}), ('r12', 'Discount rate 12%', dict(wacc=.12), {}), ('r13', 'Discount rate 13%', dict(wacc=.13), {}),
      ('p67', 'Heart approval odds back at 76%, the first-decision rate', dict(p_hu=np.array([.55, .86, .97])), {}), ('cu5', 'The largest customer cuts only 5% of group sales, as the broker SB1 expects, base case', dict(cu_r=base([32, 120, 98]+[95]*8)), {}), ('dcfo', 'Cash flow alone: no sale price in 2031, no buyer', dict(w_cust=0., w_exit=0., w_dcf=1.), {}), ('bsale', 'Bear sells at 2.2 times sales, as LifePort\'s maker did', dict(exit_s5=lambda v: np.where(np.arange(3) == 0, 2.2, v)), {}),
      ('m_lo', 'Exit multiples 25% lower, both years', dict(exit_eb5=lambda v: v*.75, exit_s5=lambda v: v*.75, exit_eb10=lambda v: v*.75, exit_s10=lambda v: v*.75), {}), ('m_hi', 'Exit multiples 25% higher, both years', dict(exit_eb5=lambda v: v*1.25, exit_s5=lambda v: v*1.25, exit_eb10=lambda v: v*1.25, exit_s10=lambda v: v*1.25), {}),
      ('nosale', 'No buyer in any case', sale([0., 0, 0]), {}), ('sale33', 'A sale at the pace of the record, 33% in every case', sale([.333, .333, .333]), {}), ('sale1', 'A sale is certain in every case', sale([1., 1, 1]), {}),
      ('odds1', 'Case odds 30/50/20, as in my first version', {}, dict(odds=(.30, .50, .20))), ('odds2', 'Case odds 39.6/40.6/19.8, as before the second review: dropouts left out', {}, dict(odds=(.396, .406, .198))), ('odds3', 'Case odds 39/39/22: dropouts left out, at the new cuts', {}, dict(odds=(77/197, 76/197, 44/197))), ('odds4', 'Case odds 45/33/22: the 22 companies that never reported again count as slow growers', {}, dict(odds=(129/289, 96/289, 64/289))), ('odds5', 'Case odds 36/44/21: medical and drug companies only (39), cuts of 6.4% and 20.3%, the second reader\'s count', {}, dict(odds=(14/39, 17/39, 8/39))), ('me0', 'No odds on the big idea', {}, dict(me=0.)), ('me13', 'Big idea at 1.3%: my rule as first written, sales instead of sales per share', {}, dict(me=.013)), ('me2', 'Big idea at 2%, the odds before the second review', {}, dict(me=.02)), ('me5', 'Big idea at 5%', {}, dict(me=.05))]
    out = []
    for k, lab, ch, kw in T: r = case(ch, **kw); out.append(dict(key=k, label=lab, **r)); print(f"{k:8s} {r['cases']} w {r['weighted']} fair {r['fair']} start {r['start']} {'cap' if r['cap'] else ''}")
    # ---- the FDA decision: heart group alone, everything else at its own odds
    mx = S.Mixer('XVIVO'); ix, q = mx.grid(); h = ix['heart']; pub = mx.scalars['p_hu']; P3 = np.array(mx.odds)
    def mix(p, keep=None, me=None):
        mx.scalars['p_hu'] = [p]*3 if p is not None else pub; V, p5 = mx.value_mixes(ix); mx.scalars['p_hu'] = pub; w = np.ones(3) if keep is None else keep; qq = q*w[h]; qq = qq/qq.sum(); f0 = mx.pub['frontier']['me']
        if me is not None: mx.pub['frontier']['me'] = me
        z = mx.zone(V, p5, qq); mx.pub['frontier']['me'] = f0; hc = [float((V[1]*qq*(h == j)).sum()/(qq*(h == j)).sum()) for j in range(3)]; return dict(cases=[round(x, 1) for x in hc], weighted=round(z['weighted'], 1), fair=round(z['fair'], 1) if 'fair' in z else None, start=[round(x, 1) for x in z['start']], cap=bool(z['limited']))
    now3 = mix(None); W = mix(1., pa); X = mix(0., 1-pa); tie = float(P3@pa)*W['weighted']+(1-float(P3@pa))*X['weighted']; print('strict', now3, '\nyes', W, '\nno', X, '\ntie', round(tie, 1), 'heart odds if yes', (P3*pa/(P3@pa)).round(3), 'if no', (P3*(1-pa)/(P3@(1-pa))).round(3)); assert abs(tie-now3['weighted']) < 1.5
    fairx = lambda r: r['weighted'] if r['fair'] is None else r['fair']
    for k, l, r in (('snow', 'Stricter test: each product group at its own odds. Case columns are by heart case', now3), ('snoi', 'Stricter test, no odds on the big idea', mix(None, me=0.)), ('snme13', 'Stricter test, big idea at 1.3%', mix(None, me=.013)), ('hwin', 'Stricter test, US heart approved: only heart odds move', W), ('hlose', 'Stricter test, US heart refused: only heart odds move', X)): r['fair'] = fairx(r); out.append(dict(key=k, label=l, **r))
    now = out[0]; assert abs(now['start'][1]-s.pub['zone']['start'][2]) < .2 and abs(now['start'][0]-s.pub['zone']['start'][0]) < .2, 'published range not reproduced'
    lab = lambda r: 'Start buying or better' if s.price <= r['start'][1] else 'Watch' if s.price <= 1.25*r['start'][1] else 'Avoid'
    for x in out: x['signal'] = 'Buy more' if s.price <= x['start'][0] else lab(x)
    print({n: [x['key'] for x in out if x['signal'] == n] for n in ('Buy more', 'Start buying or better', 'Watch', 'Avoid')})
    ok = lambda r: s.price <= r['start'][1]; first = lambda xs, f: next((round(float(x), 4) for x in xs if ok(f(x))), None)
    print('Start buying would need, one at a time: bear odds (bull 24%)', first(np.arange(.401, 0, -.005), lambda b: case({}, odds=(b, 1-.24-b, .24))), '| exit multiples times', first(np.arange(1, 1.6, .01), lambda x: case({k: (lambda v, x=x: v*x) for k in ('exit_eb5', 'exit_s5', 'exit_eb10', 'exit_s10')})), '| odds of the idea', first(np.arange(0, .1, .0005), lambda x: case({}, me=x)), '| idea odds, strict', first(np.arange(0, .1, .0005), lambda x: mix(None, me=x)))
    if '--dry' not in sys.argv: (R/'companies/XVIVO/data/processed/reruns.json').write_text(json.dumps(dict(rows=out), indent=1, default=float))
big_stack(main)
