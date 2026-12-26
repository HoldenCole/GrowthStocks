"""Reruns every formula of the BSL model with one change at a time and writes data/processed/reruns.json, which the WhatIf tab shows.
Uses the shared formula evaluator (shared/strict/evaluator.py); nothing in shared/ is changed. In each rerun the exit multiples follow shared/scripts/fair_multiple.py, with the industry ratio, at that rerun's own growth and margins (development expensed),
unless the row sets the multiples itself. New shares sell at the lower of the path and the case's own worth, as in model.py. Run it, then rebuild BSL.   --dry prints and writes nothing. --need also searches for what the price needs."""
import sys, math, json, datetime as dt; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict'), str(R/'shared/scripts')]
from evaluator import *
from fair_multiple import look, peers
RATIO = peers(R/'companies/BSL/data/processed/industry_peers.csv')[0]; OWN = .492          # Basler's own EV / sales today against the formula, same pages and same day as the peers
OLD5, OLD10 = [.75, 2.05, 3.10], [.75, 2.05, 3.0]
c3 = np.arange(3); PEER = 23.3; Y = 11; DAY = '2027-08-04'          # the half-year report: the next test
def main():
    s = Workbook('BSL'); s.pub.setdefault('frontier', dict(me=0., pv=0.)); s.cases();     # no big idea in this model
    zl, zh = (s.m.wb['Inputs'][s.meta['G'][k].split('!')[1].replace('$', '')].value for k in ('zl', 'zh'))
    def rule(mf):
        r, g = [np.array([s.row(q, i) for i in range(11)]) for q in ('rev', 'gp')]; e = np.array([s.row('ebit', i)-s.row('capex_dev', i)+s.row('dep_dev', i) for i in range(11)]); out = []
        for y in (5, 10): n = min(y+1, 10); out.append(np.array([round(look(r[y, j]/r[y-1, j]-1, r[n, j]/r[n-1, j]-1, g[y, j]/r[y, j], e[y, j]/r[y, j], RATIO)['middle']*(.8 if j == 0 else 1)*np.broadcast_to(mf, 3)[j], 2) for j in range(3)]))
        return out
    T0 = (dt.date.fromisoformat(DAY)-dt.date.fromisoformat(s.pub['date'])).days/365.25
    def case(ch, odds=None, fixed=False, mf=1., sell=True, t=0.):          # t: years to an event. Value then grows at the discount rate and the 7% limit on the top at 7%, so the range is in the money of that day (shared/MODEL_GUIDE.md)
        sc, sr = s.pick({}, c3); sc = {k: v.astype(float).copy() for k, v in sc.items()}; sr = {k: v.astype(float).copy() for k, v in sr.items()}; go = bool(ch) or bool(np.any(np.array(mf) != 1)) or not sell
        XS = np.array([sr['eq_raise'][4, j]/(s.price*sr['px_index'][4, j]) for j in range(3)])*(1 if sell else 0)
        for k, f in ch.items(): d = sc if k in sc else sr; assert k in d, k; d[k] = np.asarray(f(d[k]) if callable(f) else np.broadcast_to(f, d[k].shape), float).copy()
        with np.errstate(**QUIET):
            s.run(sc, sr, 3)
            for _ in range(12 if go else 0):
                if not fixed: sc['exit_s5'], sc['exit_s10'] = rule(mf)
                if 'bu_x' not in ch: sc['bu_x'] = np.array(sc['exit_s5'], float)*np.ones(3)          # a buyer pays each case's own 2031 multiple
                worth = np.maximum(.02, s.value('val')/s.price); mk = np.maximum(.02, s.value('p5')/s.price)
                for y in (4, 5): sr['px_index'][y] = np.minimum(mk**(y/5), worth*(1+sc['wacc'])**y); sr['eq_raise'][y] = XS*s.price*sr['px_index'][y]
                s.run(sc, sr, 3)
            v = s.value('val'); p5 = s.value('p5'); q = s.odds if odds is None else np.array(odds, float); net = s.row('cash', 5)-s.row('debt', 5)+sc['other_claims']; y = float(s.value('y5')[0])
            at = lambda x: np.maximum(.01, (x*s.value('e5')+net)/s.row('sh', 5))/(1+sc['wacc'])**s.value('y5'); V = np.array([v+sc['w_exit']*(at(x)-s.value('pvexit')) for x in (zl, 1, zh)])
        z = s.ranges(V@q, p5@q)
        if t: w = float(np.ravel(sc['wacc'])[0]); g7 = float(s.m.wb['Inputs'][s.meta['G']['zr'].split('!')[1].replace('$', '')].value); mos = float(s.m.wb['Inputs'][s.meta['G']['mos'].split('!')[1].replace('$', '')].value); fair = (V@q)*(1+w)**t; v = v*(1+w)**t; cap = z['cap']*(1+g7)**t; top = min(fair[2], cap); low = min(fair[0], top*(1-mos)); z = dict(start=[low, top], more=[low*(1-mos), low], limited=bool(cap < fair[2]))
        return dict(cases=[round(float(x), 2) for x in v], weighted=round(float(v@q), 2), start=[round(float(x), 2) for x in z['start']], more=[round(float(x), 2) for x in z['more']], p5=[round(float(x), 1) for x in p5], limited=z['limited'])
    def one(i, f):                                       # change one case only
        def g(v): v = v.copy(); v[..., i] = f(v[..., i]); return v
        return g
    fwd = lambda f, a=1: (lambda v: np.vstack([v[:a], f(v[a:])])); base = lambda f, a=1: (lambda v: np.column_stack([v[:, 0], np.r_[v[:a, 1], f(v[a:, 1])], v[:, 2]]))
    ordk = [f'{a}{q}' for a in ('ot', 'or') for q in (1, 2, 3, 4)]
    def orders(i, f27, f28): return {k: (lambda v: (lambda w: (w.__setitem__((1, i), w[1, i]*f27), w.__setitem__((2, i), w[2, i]*f28), w)[2])(v.copy())) for k in ordk}
    def copy_orders(i, j): return {k: (lambda v: (lambda w: (w.__setitem__((slice(None), i), v[:, j]), w)[1])(v.copy())) for k in ordk+['cx']}
    def mixcost(j, sh):                                  # base costs become those of case j to 2028, then move part of the way to them
        w = np.r_[1., 1, 1, np.full(Y-3, sh)]; return {k: (lambda v: np.column_stack([v[:, 0], v[:, 1]+w*(v[:, j]-v[:, 1]), v[:, 2]])) for k in ('mf', 'sm', 'ga', 'rd')}
    sale = lambda q: dict(w_cust=q, w_dcf=(1-q)/2, w_exit=(1-q)/2); opex = lambda f, a=1: {k: fwd(lambda x: x*f, a) for k in ('sm', 'ga', 'rd')}
    def add_margin(d): return dict(tm=lambda v: v+d, **{k: (lambda v, w=w: v) for k, w in ()})
    vc = lambda d, a=1: {k: fwd(lambda x: x+d, a) for k in ('vc_cn', 'vc_ot')}
    T = [('now', 'Model as it stands', {}, {}),
      ('o_all', 'Odds 21/28/51: sales bought with deals left in, my first count', {}, dict(odds=(18/86, 24/86, 44/86))), ('o_first', 'Odds 21/50/29: only the first boom of each company, few deals', {}, dict(odds=(.21, .50, .29))), ('o_few', 'Odds 33/33/35: only booms with few deals', {}, dict(odds=(17/52, 17/52, 18/52))),
      ('mild', 'Base case never has a down year: orders and costs of the bull to 2028, then growth of 4% a year', {**copy_orders(1, 2), **mixcost(2, .47), 'oneoff': one(1, lambda x: x*0), 'vg_ot': base(lambda x: np.minimum(x, .055), 3)}, {}), ('deep', 'Base case falls like 2023: orders, costs and job cuts of the bear to 2028, then its own rebound', {**copy_orders(1, 0), **mixcost(0, .64), 'oneoff': (lambda v: np.column_stack([v[:, 0], v[:, 0], v[:, 2]]))}, {}), ('o10', 'Orders of 2027 and 2028 10% lower in every case', {k: (lambda v: np.vstack([v[:1], v[1:3]*.9, v[3:]])) for k in ordk}, {}), ('o11', 'Orders of 2027 and 2028 10% higher in every case', {k: (lambda v: np.vstack([v[:1], v[1:3]*1.1, v[3:]])) for k in ordk}, {}),
      ('gup', 'Growth from 2029 two points a year higher in every case', {k: fwd(lambda x: x+.02, 3) for k in ('vg_cn', 'vg_ot')}, {}), ('gdn', 'Growth from 2029 two points a year lower in every case', {k: fwd(lambda x: x-.02, 3) for k in ('vg_cn', 'vg_ot')}, {}),
      ('cn0', 'China sales halve from the 2028 level, in every case', dict(vg_cn=lambda v: np.vstack([v[:3], np.full((1, 3), -.5), v[4:]])), {}), ('pcut', 'Prices fall twice as fast from 2029, costs unchanged, in every case', dict(pg_cn=lambda v: v*2, pg_ot=lambda v: v*2, vc_cn=lambda v: v/np.cumprod(1+PG['pg_cn'], 0), vc_ot=lambda v: v/np.cumprod(1+PG['pg_ot'], 0), tm=lambda v: v-np.array([.04, .03, .015])), {}),
      ('mup', 'Margin two points higher for good in every case', dict(tm=lambda v: v+.02, **vc(-.02)), {}), ('mdn', 'Margin two points lower for good in every case', dict(tm=lambda v: v-.02, **vc(.02)), {}), ('m18', 'Base case keeps the margin of 2026, 18%, for good', dict(tm=one(1, lambda x: x*0+.18), vc_cn=base(lambda x: x-.05), vc_ot=base(lambda x: x-.05)), {}), ('m094', 'Base case long-run margin at the ten-year average, 9.4%', dict(tm=one(1, lambda x: x*0+.094), vc_cn=base(lambda x: x+.031), vc_ot=base(lambda x: x+.031)), {}),
      ('usd', 'Margin 1.6 points lower: my guess for a dollar and yuan 10% weaker (47% of sales, two thirds of it met by cheaper parts)', dict(tm=lambda v: v-.016, **vc(.016)), {}),
      ('r9', 'Discount rate 9%', dict(wacc=.09), {}), ('r11', 'Discount rate 11%', dict(wacc=.11), {}), ('m_lo', 'Exit multiples 25% lower, both years', {}, dict(mf=.75)), ('m_hi', 'Exit multiples 25% higher, both years', {}, dict(mf=1.25)), ('xpeer', 'Exit at my own peers: 23.3 times operating profit, or 1.17, 2.91 and 3.73 times sales', dict(exit_s5=lambda v: PEER*TM, exit_s10=lambda v: PEER*TM), dict(fixed=True)), ('xold', 'Exit multiples as they were before 26 December 2026: 0.75, 2.05 and 3.10', dict(exit_s5=OLD5, exit_s10=OLD10), dict(fixed=True)), ('noind', 'Exit multiples without the industry ratio', {}, dict(mf=RATIO**(-1/3))), ('own', 'Basler keeps its own gap to the formula, 0.49, not the 0.93 of its peers', {}, dict(mf=(OWN/RATIO)**(1/3))), ('today', 'Base sold at today\'s 2.6 times sales, bear and bull as they stand', dict(exit_s5=lambda v: np.array([v[0], 2.59, v[2]]), exit_s10=lambda v: np.array([v[0], 2.59, v[2]])), dict(fixed=True)), ('half', 'Half of today\'s gap to the formula lasts in base and bull', {}, dict(mf=np.array([1., OWN**.5/RATIO**(1/3), OWN**.5/RATIO**(1/3)]))), ('dealx', 'A buyer pays 2.5 and 4.5 times sales in base and bull, as before', dict(bu_x=lambda v: np.array([v[0], 2.5, 4.5])), {}), ('o_mine', 'Odds 31/34/35, the bare count', {}, dict(odds=(.31, .34, .35))), ('b16', 'Bull margin of 18% for good, as before', dict(tm=one(2, lambda x: x*0+.18), vc_cn=one(2, lambda x: np.r_[x[:3], x[3:]-.025]), vc_ot=one(2, lambda x: np.r_[x[:3], x[3:]-.025])), {}), ('nosell', 'No new shares sold', {}, dict(sell=False)), ('xhis', 'Exit at Basler\'s own middle since 2017, 3.3 times sales, in base and bull', dict(exit_s5=lambda v: np.array([v[0], 3.3, 3.3]), exit_s10=lambda v: np.array([v[0], 3.3, 3.3])), dict(fixed=True)),
      ('dcfo', 'Cash flow alone: no exit price, no buyer', dict(w_cust=0., w_exit=0., w_dcf=1.), {}), ('sale0', 'No sale of the company', sale(0.), {}), ('sale25', 'Odds of a sale 25% in every case', sale(.25), {}),
      ('capd', 'Development on the balance sheet 25% higher from 2027', dict(capex_dev_d=fwd(lambda x: x*1.25)), {}), ('opex', 'Operating costs 5% higher from 2027, long-run margin 1.8 points lower', dict(tm=lambda v: v-.018, **opex(1.05)), {})]
    out = []
    for k, lab, ch, kw in T: r = case(ch, **kw); out.append(dict(key=k, label=lab, **r)); print(f"{k:7s} {r['cases']} w {r['weighted']} start {r['start']} p5 {r['p5']} {'cap' if r['limited'] else ''}")
    # ---- the next test: orders of Q2 2027. Line halfway between base and bull. Noise: 45 past quarters against the average of their neighbours, spread 20%
    q2 = np.array([s.series['ot2'][j][1]+s.series['or2'][j][1] for j in c3], float); line = (q2[1]+q2[2])/2; P0 = np.array(s.odds); pw = np.array([.5*(1-math.erf((line-m)/(NOISE*m)/2**.5)) for m in q2]); ch = float(P0@pw); win, lose = P0*pw/ch, P0*(1-pw)/(1-ch)
    print('Q2 2027 orders by case', q2, 'line', line, 'chance to beat it by case', pw.round(3), 'all', round(ch, 3), 'odds after', win.round(3), lose.round(3))
    for k, lab, od in (('win', f'After Q2 2027 orders above {line:.1f} ({ch:.0%} chance)', win), ('lose', f'After Q2 2027 orders below {line:.1f}', lose)): r = case({}, odds=od); out.append(dict(key=k, label=lab, **r)); print(k, r)
    ev = {}
    for k, lab, od in (('win', 'above', win), ('lose', 'below', lose)): r = ev[k] = case({}, odds=od, t=T0); out.append(dict(key='ev_'+k, label=f'The same, orders {lab} {line:.1f}, in the money of {dt.date.fromisoformat(DAY):%-d %B %Y}', **r)); print('ev_'+k, r)
    now = out[0]; P = np.array(s.odds); v = np.array(now['cases'])
    for od, k in ((.02, 'big2'), (.056, 'big6')): 
        q = P-np.array([0, 0, od]); hi = now['start'][1]+od*(BIG-v[2]); w = float(q@v)+od*BIG; f = w/now['weighted']; out.append(dict(key=k, label=f'With the robot idea at {od:.0%}, taken from the bull (range scaled)', cases=now['cases'], weighted=round(w, 2), start=[round(now['start'][0]*f, 2), round(now['start'][1]*f, 2)], more=[], p5=[], limited=False)); print(out[-1])
    assert abs(now['start'][1]-s.pub['zone']['start'][2]) < .03 and abs(now['start'][0]-s.pub['zone']['start'][0]) < .03 and abs(now['weighted']-s.pub['zone']['w'][1]) < .02, 'published range not reproduced'
    lab = lambda r: 'Buy more' if s.price <= r['start'][0] else 'Start buying' if s.price <= r['start'][1] else 'Watch' if s.price <= 1.25*r['start'][1] else 'Avoid'
    for x in out: x['signal'] = lab(x)
    if '--dry' not in sys.argv:
        f = R/'companies/BSL/event.json'; e = json.loads(f.read_text()); w = {x['key']: x['signal'] for x in out}; e.update(by=DAY, chance=round(ch, 2), win=ev['win']['start'], lose=ev['lose']['start'])
        e['note'] = f"Both ranges are in the money of {dt.date.fromisoformat(DAY):%-d %B %Y}. At today's price the word would be {w['ev_win']} after good orders and {w['ev_lose']} after weak ones."; f.write_text(json.dumps(e, indent=1, ensure_ascii=False))
    print({n: [x['key'] for x in out if x['signal'] == n] for n in ('Buy more', 'Start buying', 'Watch', 'Avoid')})
    if '--need' in sys.argv:
        def cross(lo, hi, f, target):                    # value of x where top of start range equals target
            a, b = f(lo)-target, f(hi)-target
            if a*b > 0: return None
            for _ in range(28):
                m = (lo+hi)/2; c = f(m)-target
                if a*c <= 0: hi = m
                else: lo, a = m, c
            return round((lo+hi)/2, 4)
        at = [1]; top = lambda **k: case(k.pop('ch', {}), **k)['start'][at[0]]; bb = P[0]/(P[0]+P[1])
        N = {'bull odds, rest split as now': (.0, .95, lambda x: top(odds=((1-x)*bb, (1-x)*(1-bb), x))), 'discount rate': (.06, .16, lambda x: top(ch=dict(wacc=x))), 'exit multiple factor': (.3, 3, lambda x: top(mf=x)), 'margin points, all cases': (-.04, .12, lambda x: top(ch=dict(tm=lambda v: v+x, **vc(-x)))), 'base margin only': (-.1, .15, lambda x: top(ch=dict(tm=one(1, lambda t: t+x), vc_cn=base(lambda t: t-x), vc_ot=base(lambda t: t-x)))),
             'orders 2027-28 factor': (.6, 2., lambda x: top(ch={k: (lambda v: np.vstack([v[:1], v[1:3]*x, v[3:]])) for k in ordk})), 'growth from 2029, points': (-.06, .15, lambda x: top(ch={k: fwd(lambda t: t+x, 3) for k in ('vg_cn', 'vg_ot')})), 'odds of a sale': (0., 1., lambda x: top(ch=sale(x)))}
        for n, (lo, hi, f) in N.items(): at[0] = 0; a = cross(lo, hi, f, s.price); at[0] = 1; print(f'{n:32s} Buy more at {a} | Watch at {cross(lo, hi, f, s.price)} | Avoid at {cross(lo, hi, f, s.price/1.25)}')
        W = lambda x: case({}, odds=((1-x)*bb, (1-x)*(1-bb), x))['weighted']; print('bull odds at which weighted value = price', cross(0, .99, W, s.price), '| at which 5-year return = 10%', cross(0, .99, lambda x: float(np.array(now['p5'])@np.array([(1-x)*bb, (1-x)*(1-bb), x])), s.price*1.1**5.021))
    if '--dry' not in sys.argv: (R/'companies/BSL/data/processed/reruns.json').write_text(json.dumps(dict(rows=out), indent=1, default=float))
import openpyxl
NOISE = .20; TM = np.array([.05, .125, .16]); BIG = float(openpyxl.load_workbook(R/'companies/BSL/model.xlsx', data_only=True)['BigIdea']['B15'].value)     # the idea's worth today
PG = dict(pg_cn=np.array([[0]*3]*3+[[-.04, -.025, -.015]]*8), pg_ot=np.array([[0]*3]*3+[[-.02, -.01, -.005]]*8))
if __name__ == '__main__': big_stack(main)
