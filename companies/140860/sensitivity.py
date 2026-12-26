"""Reruns every formula of the Park Systems model with one change at a time and writes data/processed/reruns.json (WhatIf tab) and the two event ranges.
In each rerun the exit multiples follow shared/scripts/fair_multiple.py with the industry ratio at that rerun's own growth and margins, unless the row sets them. The price path follows each case's own 2031 and 2036 price.
--fix solves the price path, share sales and typed multiples of model.py and writes data/processed/path.json (run it twice with a build in between).   --dry prints only.   --need searches for flip points."""
import sys, math, json, csv, datetime as dt; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict'), str(R/'shared/scripts')]
from evaluator import *
from fair_multiple import look, peers
T_ = '140860'; P = R/f'companies/{T_}/data/processed'; RATIO = peers(P/'industry_peers.csv')[0]; c3 = np.arange(3); Y = 11; DAY = '2027-02-11'
def main():
    s = Workbook(T_); s.pub.setdefault('frontier', dict(me=0., pv=0.))
    if '--fix' not in sys.argv: s.cases()
    gi = lambda k: float(s.m.wb['Inputs'][s.meta['G'][k].split('!')[1].replace('$', '')].value); zl, zh, g7, mos = (gi(k) for k in ('zl', 'zh', 'zr', 'mos'))
    sh0 = float(s.pub['sh_fd']) if 'sh_fd' in s.pub else None
    def rule(mf=1.):
        r, g, e = [np.array([s.row(q, i) for i in range(11)]) for q in ('rev', 'gp', 'ebit')]; out = []
        for y in (5, 10): n = min(y+1, 10); out.append(np.array([round(look(r[y, j]/r[y-1, j]-1, r[n, j]/r[n-1, j]-1, g[y, j]/r[y, j], e[y, j]/r[y, j], RATIO)['middle']*(.8 if j == 0 else 1)*np.broadcast_to(mf, 3)[j], 2) for j in range(3)]))
        return out
    def setpath(sr, sc, XS):
        a, b = (np.maximum(.02, s.value(k)/s.price) for k in ('p5', 'p10')); w = np.maximum(.02, s.value('val')/s.price)
        for y in range(11): sr['px_index'][y] = a**(y/5) if y <= 5 else a*(b/a)**((y-5)/5)
        for y in (4, 5): sr['px_index'][y] = np.where(XS > 0, np.minimum(sr['px_index'][y], w*(1+sc['wacc'])**y), sr['px_index'][y]); sr['eq_raise'][y] = XS*s.price*sr['px_index'][y]
        return a, b, w
    T0 = (dt.date.fromisoformat(DAY)-dt.date.fromisoformat(s.pub['date'])).days/365.25
    if '--fix' in sys.argv:
        sc, sr = s.pick({}, c3); XS = np.array([sr['eq_raise'][4, j]/(s.price*sr['px_index'][4, j]) for j in range(3)])
        with np.errstate(**QUIET):
            s.run(sc, sr, 3)
            for _ in range(60):
                x5, x10 = rule(); sc['exit_s5'], sc['exit_s10'] = x5, x10; a, b, w = setpath(sr, sc, XS); s.run(sc, sr, 3)
                if XS[0]: XS[0] += (1.2*SH0-s.row('sh', 5)[0])/2
        j = dict(X5=[float(x) for x in x5], X10=[float(x) for x in x10], PXR={n: [round(float(a[i]), 4), round(float(b[i]), 4)] for i, n in enumerate(('Bear', 'Base', 'Bull'))}, WR={'Bear': round(float(w[0]), 4)}, XS={'Bear': round(float(XS[0]), 4), 'Base': 0, 'Bull': 0}); (P/'path.json').write_text(json.dumps(j, indent=1)); print(j, 'values', s.value('val').round(), 'p5', s.value('p5').round(), 'shares', s.row('sh', 5)); return
    def case(ch, odds=None, fixed=False, mf=1., sell=True, t=0.):          # t: years to an event. Value then grows at the discount rate and the limit on the top at 7%, so the range is in the money of that day
        sc, sr = s.pick({}, c3); sc = {k: v.astype(float).copy() for k, v in sc.items()}; sr = {k: v.astype(float).copy() for k, v in sr.items()}; go = bool(ch) or bool(np.any(np.array(mf) != 1)) or not sell or callable(fixed)
        XS = np.array([sr['eq_raise'][4, j]/(s.price*sr['px_index'][4, j]) for j in range(3)])*(1 if sell else 0)
        for k, f in ch.items(): d = sc if k in sc else sr; assert k in d, k; d[k] = np.asarray(f(d[k]) if callable(f) else np.broadcast_to(f, d[k].shape), float).copy()
        with np.errstate(**QUIET):
            s.run(sc, sr, 3)
            for _ in range(14 if go else 0):
                if not fixed: sc['exit_s5'], sc['exit_s10'] = rule(mf)
                elif callable(fixed): sc['exit_s5'], sc['exit_s10'] = fixed(sc)
                setpath(sr, sc, XS); s.run(sc, sr, 3)
            v = s.value('val'); p5 = s.value('p5'); q = s.odds if odds is None else np.array(odds, float); net = s.row('cash', 5)-s.row('debt', 5)+sc['other_claims']; y5 = s.value('y5')
            at = lambda x: np.maximum(.01, (x*s.value('e5')+net)/s.row('sh', 5))/(1+sc['wacc'])**y5; V = np.array([v+sc['w_exit']*(at(x)-s.value('pvexit')) for x in (zl, 1, zh)])
            nop = np.array([s.row('ebit', min(y+1, 10))*(1-sc['tax_rate'])/s.row('rev', y) for y in (5, 10)]); info = dict(x5=sc['exit_s5']*np.ones(3), sales=s.row('rev', 5), om=s.row('ebit', 5)/s.row('rev', 5), nop=nop, mincash=np.array([s.row('cash', y) for y in range(6)]).min(0), sh=s.row('sh', 5))
        z = s.ranges(V@q, p5@q)
        if t: w = float(np.ravel(sc['wacc'])[0]); fair = (V@q)*(1+w)**t; v = v*(1+w)**t; cap = z['cap']*(1+g7)**t; top = min(fair[2], cap); low = min(fair[0], top*(1-mos)); z = dict(start=[low, top], more=[low*(1-mos), low], limited=bool(cap < fair[2]))
        return dict(cases=[round(float(x)) for x in v], weighted=round(float(v@q)), start=[round(float(x)) for x in z['start']], more=[round(float(x)) for x in z['more']], p5=[round(float(x)) for x in p5], limited=z['limited']), info
    fwd = lambda f, a=1: (lambda v: np.vstack([v[:a], f(v[a:])]))
    def only(i, f, a=0): return lambda v: (lambda w: (w.__setitem__((slice(a, None), i) if w.ndim == 2 else (i,), f(w[a:, i] if w.ndim == 2 else w[i])), w)[1])(v.copy())
    FIX = ('rd', 'pp', 'gx'); vg = ('vg_ind', 'vg_res'); fx = lambda m, c: dict(ow=lambda v: v*m, oc=lambda v: v*m, book0=lambda v: v*m, vc=lambda v: v*c/m, vs=lambda v: v*c/m, tm=lambda v: 1-(1-v)*c/m, sbc_pct=lambda v: v/m, **{k: (lambda v: v*c) for k in FIX})
    marg = lambda d: dict(tm=lambda v: v+d, vc=fwd(lambda x: x-d)); PN = P/'x.json'
    pe = lambda k: (lambda sc: [np.array([s.row('ebit', min(y+1, 10))*(1-sc['tax_rate'])/s.row('rev', y) for y in (5, 10)][i])*k for i in (0, 1)])
    five = lambda x: dict(exit_s5=np.array(x), exit_s10=np.array(x)); lvl = lambda f: dict(ow=fwd(lambda v: v*f), oc=fwd(lambda v: v*f))
    def wt(f): return dict(exit_s5=f)
    T = [('now', 'Model as it stands', {}, {}),
      ('m_pe', 'Exit at rivals\' 22.3 times next year\'s operating profit after tax', {}, dict(fixed=pe(22.3))), ('m_pe27', 'Exit at 27.5 times, Park\'s own middle of five year-ends', {}, dict(fixed=pe(27.5))), ('m_slow', 'Exit at 3.16 times sales, as Bruker and Oxford Instruments', five([3.16]*3), dict(fixed=True)), ('m_today', 'Exit at today\'s 5.2 times sales, bear 0.8 of it', five([5.23*.8, 5.23, 5.23]), dict(fixed=True)), ('m_own', 'Exit at 8.1 times sales, Park\'s own middle, bear 0.8 of it', five([8.05*.8, 8.05, 8.05]), dict(fixed=True)), ('m_five', 'Exit at the second reader\'s average of five rivals, 2015 to 2025: 2.5, 4.4 and 7.7 times sales', five([2.5, 4.4, 7.7]), dict(fixed=True)), ('m_lo', 'Exit multiples 25% lower', {}, dict(mf=.75)), ('m_hi', 'Exit multiples 25% higher', {}, dict(mf=1.25)), ('m_noind', 'Exit multiples without the industry ratio', {}, dict(mf=RATIO**(-1/3))), ('dcf', 'Cash flow alone, no exit price', dict(w_dcf=1., w_exit=0.), {}),
      ('q_all', 'Odds 45/40/15: all past earning companies', {}, dict(odds=(.45, .40, .15))), ('q_eq', 'Odds 36/28/36: chip tool makers only', {}, dict(odds=(.36, .28, .36))), ('q_r1', 'Odds 35/43/22: the first reader\'s blind odds', {}, dict(odds=(.35, .43, .22))), ('q_r2', 'Odds 40/30/30: the second reader\'s odds', {}, dict(odds=(.40, .30, .30))), ('q_10', 'Ten points of the odds from bull to bear', {}, dict(odds=(.50, .38, .12))),
      ('o10', 'Orders of 2027 and 2028 10% lower in every case, costs unchanged', lvl(.9), {}), ('o11', 'Orders of 2027 and 2028 10% higher in every case, costs unchanged', lvl(1.1), {}), ('late', 'Base case ships 5% less of its book each quarter to 2028: the book stays long', dict(cvm=only(1, lambda x: np.r_[[.95]*3, x[3:]])), {}),
      ('gdn', 'Growth from 2029 two points a year lower, costs unchanged', {k: fwd(lambda x: x-.02, 3) for k in vg}, {}), ('gup', 'Growth from 2029 two points a year higher, costs unchanged', {k: fwd(lambda x: x+.02, 3) for k in vg}, {}), ('flat', 'Base case grows 7% a year from 2027, like the slow market forecast; fixed costs grow 5%', dict(ow=only(1, lambda x: x*np.r_[1, .90, .87, np.ones(8)]), oc=only(1, lambda x: x*np.r_[1, .90, .87, np.ones(8)]), **{k: only(1, lambda x: np.r_[x[:3], np.full(8, .07)]) for k in vg}, **{k: only(1, lambda x: np.r_[x[:2]*np.r_[1, .98], x[1]*.98*1.05**np.arange(1, 10)]) for k in FIX}, tm=only(1, lambda x: x*0+.19)), {}),
      ('cn0', 'China orders stop in 2028 in every case, half of the lost sales made up by lower fixed costs', dict(oc=lambda v: np.vstack([v[:2], v[2:3]*0, v[3:]]), **{k: (lambda v: np.vstack([v[:2], v[2:]*CUT])) for k in FIX}), {}), ('cnb', 'The same in the base case alone', dict(oc=only(1, lambda x: np.r_[x[:2], 0, x[3:]]), **{k: only(1, lambda x: np.r_[x[:2], x[2:]*CUT[1]]) for k in FIX}), {}), ('noact', 'No export act: Chinese orders of 2028 at 58 and 76 in base and bull, costs back up', dict(oc=lambda v: ACTF(v, 1/.8), **{k: (lambda v: ACTC(v, 1/.98)) for k in FIX}), {}), ('act33', 'Chinese orders one third lower instead of a fifth in base and bull', dict(oc=lambda v: ACTF(v, .6667/.8), **{k: (lambda v: ACTC(v, .967/.98)) for k in FIX}), {}), ('act60', 'Chinese orders 60% lower instead of a fifth in base and bull', dict(oc=lambda v: ACTF(v, .4/.8), **{k: (lambda v: ACTC(v, .94/.98)) for k in FIX}), {}), ('o27', 'All orders in Q4 2026 and 2027 5bn higher a quarter from the hidden Q3 orders', dict(ow=lambda v: v+np.r_[5000, 20000, 20000, np.zeros(8)][:, None]), {}),
      ('mdn', 'Margin two points lower for good in every case', marg(-.02), {}), ('mup', 'Margin two points higher for good in every case', marg(.02), {}), ('opex', 'Fixed costs 5% higher from 2027 in every case, long-run margin 1.7 points lower', dict(tm=lambda v: v-.017, **{k: fwd(lambda x: x*1.05) for k in FIX}), {}), ('opex10', 'Fixed costs 10% higher from 2027 in every case, long-run margin 3.4 points lower', dict(tm=lambda v: v-.034, **{k: fwd(lambda x: x*1.10) for k in FIX}), {}), ('m15', 'Base case margin stays near 15%', dict(tm=only(1, lambda x: x*0+.15), vc=only(1, lambda x: x+np.r_[0, .02, .03, .04, .05, .05, .055, .06, .065, .07, .07])), {}), ('m25', 'Base case margin reaches 25%', dict(tm=only(1, lambda x: x*0+.25), vc=only(1, lambda x: x-np.r_[0, 0, .01, .02, .035, .05, .045, .04, .035, .035, .035])), {}),
      ('fxd', 'Dollar, euro and yen 10% lower for good, no response', fx(.915, .975), {}), ('fxu', 'Dollar, euro and yen 10% higher for good, no response', fx(1.085, 1.025), {}),
      ('waste', 'The 40bn set aside for purchases is spent and lost', dict(other_claims=lambda v: v-40000), {}), ('bld', 'New plant costs twice as much', dict(capex_bld_d=lambda v: v*2), {}), ('late_b', 'Bond repaid a year late in bear and base: 12.6bn more', dict(other_claims=lambda v: v-np.array([12551, 12551, 0])/1.1**3.45), {}), ('conv', 'Bond turned into shares in the base case too', dict(repay_bond=only(1, lambda x: x*0), conv_bond=only(1, lambda x: np.r_[0, 0, 0, 100000, np.zeros(7)]), draw_bank=only(1, lambda x: x*0)), {}), ('wc', 'Receivables and inventory five points of sales higher', dict(ar_pct=fwd(lambda v: v+.025), inv_pct=fwd(lambda v: v+.025)), {}), ('nosell', 'Bear sells no shares', {}, dict(sell=False)),
      ('r9', 'Discount rate 9%', dict(wacc=.09), {}), ('r11', 'Discount rate 11%', dict(wacc=.11), {})]
    b0 = case({}); rv = lambda: 0; sc0, sr0 = s.pick({}, c3); global CUT; CUT = np.array([1-.5*sr0['oc'][2, j]/(sr0['ow'][2, j]+sr0['oc'][2, j]) for j in c3])
    out = []
    for k, lab, ch, kw in T: r, i = case(ch, **kw); out.append(dict(key=k, label=lab, **r)); print(f"{k:7s} {r['cases']} w {r['weighted']} start {r['start']} p5 {r['p5']} {'cap' if r['limited'] else ''} x5 {i['x5'].round(2)} sales {(i['sales']/1000).round()} om {i['om'].round(3)}", 'cash', (i['mincash']/1000).round(), 'sh', i['sh'].round(2))
    # ---- the next report: operating profit of Q4 2026. The line is halfway between base and bull. Noise: see NOISE below
    q = np.array([QOP[n] for n in ('Bear', 'Base', 'Bull')]) if QOP else None
    if q is not None:
        P0 = np.array(s.odds); mean = float(P0@q); mu = mean+PULL*(q-mean); F = lambda x: np.array([.5*(1+math.erf((x-m)/SPREAD/2**.5)) for m in mu]); lo, hi = F(WEAK), F(STRONG); bands = dict(win=1-hi, mid=hi-lo, lose=lo); EV = dict(q=q.tolist(), mu=mu.tolist()); print('Q4 sales by case', q, 'pulled to', mu.round())
        name = dict(win=f'{STRONG/1000:.0f}bn or more', mid=f'{WEAK/1000:.0f} to {STRONG/1000:.0f}bn', lose=f'under {WEAK/1000:.0f}bn')
        for k, b in bands.items():
            ch = float(P0@b); od = P0*b/ch; EV[k] = dict(chance=ch, odds=od.tolist(), by_case=b.tolist()); print(k, 'chance', round(ch, 3), 'by case', b.round(3), 'odds after', od.round(3))
            for t, kk, lab in ((0, k, 'today'), (T0, 'ev_'+k, f'{dt.date.fromisoformat(DAY):%-d %B %Y}')): r, _ = case({}, odds=od, t=t); out.append(dict(key=kk, label=f'After Q4 2026 sales of {name[k]} ({ch:.0%} chance), money of {lab}', **r)); print(kk, r['weighted'], r['start'])
        def at(x): l = np.exp(-((x-mu)/SPREAD)**2/2); return case({}, odds=P0*l/float(P0@l), t=T0)[0]['start']
        a, b = 40000., 110000.
        for _ in range(26):
            c = (a+b)/2; a, b = (c, b) if at(c)[1] < s.price else (a, c)
        EV['flip'] = a; print('word changes to Watch below', round(a), 'range at base case sales', at(q[1]))
    now = out[0]
    if '--dry' not in sys.argv: assert abs(now['start'][1]-s.pub['zone']['start'][2]) < 2 and abs(now['start'][0]-s.pub['zone']['start'][0]) < 2, 'published range not reproduced'
    lab = lambda r: 'Buy more' if s.price <= r['start'][0] else 'Start buying' if s.price <= r['start'][1] else 'Watch' if s.price <= 1.25*r['start'][1] else 'Avoid'
    for x in out: x['signal'] = lab(x)
    print({n: [x['key'] for x in out if x['signal'] == n] for n in ('Buy more', 'Start buying', 'Watch', 'Avoid')})
    if '--need' in sys.argv:
        def cross(lo, hi, f, target):
            a, b = f(lo)-target, f(hi)-target
            if a*b > 0: return None
            for _ in range(24):
                m = (lo+hi)/2; c = f(m)-target
                if a*c <= 0: hi = m
                else: lo, a = m, c
            return round((lo+hi)/2, 4)
        P1 = np.array(s.odds); bb = P1[0]/(P1[0]+P1[1]); top = lambda ch={}, **k: case(ch, **k)[0]['start'][at[0]]; at = [1]
        N = {'bull odds, rest split as now': (.0, .95, lambda x: top(odds=((1-x)*bb, (1-x)*(1-bb), x))), 'discount rate': (.06, .16, lambda x: top(dict(wacc=x))), 'exit multiple factor': (.3, 3, lambda x: top(mf=x)), 'margin points, all cases': (-.08, .12, lambda x: top(marg(x))), 'orders 2027-28 factor': (.7, 1.6, lambda x: top(lvl(x))), 'growth from 2029, points': (-.06, .12, lambda x: top({k: fwd(lambda t: t+x, 3) for k in vg})), 'foreign money factor': (.7, 1.3, lambda x: top(fx(1+(x-1)*.85, 1+(x-1)*.25)))}
        for n, (lo, hi, f) in N.items(): at[0] = 0; a = cross(lo, hi, f, s.price); at[0] = 1; print(f'{n:32s} Buy more at {a} | Watch at {cross(lo, hi, f, s.price)} | Avoid at {cross(lo, hi, f, s.price/1.25)}')
    if '--dry' not in sys.argv: (P/'reruns.json').write_text(json.dumps(dict(rows=out, event=EV if q is not None else None), indent=1, default=float))
def ACTF(v, f): v = v.copy(); v[2, 1:] *= f; return v
def ACTC(v, f): v = v.copy(); v[2:, 1:] *= f; return v
SH0 = 0.; QOP = None; STRONG, WEAK, SPREAD, PULL = 80000., 70000., 8000., .4      # won million. Strong = the consensus for the quarter. One quarter says little about five years, so each case counts for 40% of its distance from the average
def setup():
    global SH0, QOP
    j = json.loads((P/'results.json').read_text()); import openpyxl
    wb = openpyxl.load_workbook(R/f'companies/{T_}/model.xlsx', data_only=True); w = wb['Backlog']; QOP = {}
    for r in range(1, w.max_row+1):
        v = str(w.cell(r, 1).value)
        if v.endswith('case, KRW million'): n = v.split()[0]
        if v == 'Sales' and w.cell(r, 13).value and r > 25: QOP[n] = float(w.cell(r, 2).value)
    SH0 = j['shares']
if __name__ == '__main__':
    setup(); print('today shares', SH0, 'Q4 sales', QOP); big_stack(main)
