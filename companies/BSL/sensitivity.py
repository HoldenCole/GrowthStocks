"""Reruns every formula of the BSL model with one change at a time and writes data/processed/reruns.json, which the WhatIf tab shows.
Uses the shared formula evaluator (shared/strict/evaluator.py); nothing in shared/ is changed. In each rerun the exit multiples move by the ExitTest rule (half own later cash flows, half peer multiple on the case's margin),
unless the row changes the multiples itself. Run it, then rebuild BSL.   --dry prints and writes nothing. --need also searches for what the price needs."""
import sys, math; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict')]
from evaluator import *
c3 = np.arange(3); PEER = 23.3; Y = 11
def main():
    s = Workbook('BSL'); s.pub.setdefault('frontier', dict(me=0., pv=0.)); s.cases();     # no big idea in this model
    zl, zh = (s.m.wb['Inputs'][s.meta['G'][k].split('!')[1].replace('$', '')].value for k in ('zl', 'zh')); rule0 = None
    def rule(sc):
        w = sc['wacc']; tail = s.value('fade0')+s.value('tv'); own5 = (sum(s.row('ufcf', 5+k)/(1+w)**(k-.5) for k in range(1, 6))+tail/(1+w)**5)/s.row('rev', 5); own10 = tail/s.row('rev', 10); p = peer[0]*sc['tm']
        return (own5+p)/2, (own10+p)/2
    peer = [PEER]
    def case(ch, odds=None, fixed=False, px=PEER):
        nonlocal rule0
        peer[0] = px; sc, sr = s.pick({}, c3); sc = {k: v.astype(float).copy() for k, v in sc.items()}; sr = {k: v.astype(float).copy() for k, v in sr.items()}
        for k, f in ch.items(): d = sc if k in sc else sr; assert k in d, k; d[k] = np.asarray(f(d[k]) if callable(f) else np.broadcast_to(f, d[k].shape), float).copy()
        with np.errstate(**QUIET):
            s.run(sc, sr, 3)
            if rule0 is None: rule0 = rule(sc)
            if not fixed and (ch or px != PEER): a = rule(sc); sc['exit_s5'] = np.maximum(.1, sc['exit_s5']*a[0]/rule0[0]); sc['exit_s10'] = np.maximum(.1, sc['exit_s10']*a[1]/rule0[1]); s.run(sc, sr, 3)
            v = s.value('val'); p5 = s.value('p5'); q = s.odds if odds is None else np.array(odds, float); net = s.row('cash', 5)-s.row('debt', 5)+sc['other_claims']; y = float(s.value('y5')[0])
            at = lambda x: np.maximum(.01, (x*s.value('e5')+net)/s.row('sh', 5))/(1+sc['wacc'])**s.value('y5'); V = np.array([v+sc['w_exit']*(at(x)-s.value('pvexit')) for x in (zl, 1, zh)])
        z = s.ranges(V@q, p5@q); return dict(cases=[round(float(x), 2) for x in v], weighted=round(float(v@q), 2), start=[round(float(x), 2) for x in z['start']], more=[round(float(x), 2) for x in z['more']], p5=[round(float(x), 1) for x in p5], limited=z['limited'])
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
      ('r9', 'Discount rate 9%', dict(wacc=.09), {}), ('r11', 'Discount rate 11%', dict(wacc=.11), {}), ('p18', 'Peer multiple 18 times operating profit, not 23.3', {}, dict(px=18.)), ('p27', 'Peer multiple 27 times', {}, dict(px=27.)), ('xpeer', 'Exit at the peer multiple alone, 23.3 times', dict(exit_s5=lambda v: PEER*TM, exit_s10=lambda v: PEER*TM), dict(fixed=True)), ('xown', 'Exit at own later cash flows alone', dict(exit_s5=lambda v: 2*rule0[0]-PEER*TM, exit_s10=lambda v: 2*rule0[1]-PEER*TM), dict(fixed=True)), ('xhis', 'Exit at Basler\'s own middle since 2017, 3.3 times sales, in base and bull', dict(exit_s5=lambda v: np.array([v[0], 3.3, 3.3]), exit_s10=lambda v: np.array([v[0], 3.3, 3.3])), dict(fixed=True)),
      ('dcfo', 'Cash flow alone: no exit price, no buyer', dict(w_cust=0., w_exit=0., w_dcf=1.), {}), ('sale0', 'No sale of the company', sale(0.), {}), ('sale25', 'Odds of a sale 25% in every case', sale(.25), {}),
      ('capd', 'Development on the balance sheet 25% higher from 2027', dict(capex_dev_d=fwd(lambda x: x*1.25)), {}), ('opex', 'Operating costs 5% higher from 2027, long-run margin 1.8 points lower', dict(tm=lambda v: v-.018, **opex(1.05)), {}), ('first', 'Inputs of my first run', FIRST, dict(fixed=True))]
    out = []
    for k, lab, ch, kw in T: r = case(ch, **kw); out.append(dict(key=k, label=lab, **r)); print(f"{k:7s} {r['cases']} w {r['weighted']} start {r['start']} p5 {r['p5']} {'cap' if r['limited'] else ''}")
    # ---- the next test: orders of Q2 2027. Line halfway between base and bull. Noise: 45 past quarters against the average of their neighbours, spread 20%
    q2 = np.array([s.series['ot2'][j][1]+s.series['or2'][j][1] for j in c3], float); line = (q2[1]+q2[2])/2; P0 = np.array(s.odds); pw = np.array([.5*(1-math.erf((line-m)/(NOISE*m)/2**.5)) for m in q2]); ch = float(P0@pw); win, lose = P0*pw/ch, P0*(1-pw)/(1-ch)
    print('Q2 2027 orders by case', q2, 'line', line, 'chance to beat it by case', pw.round(3), 'all', round(ch, 3), 'odds after', win.round(3), lose.round(3))
    for k, lab, od in (('win', f'After Q2 2027 orders above {line:.1f} ({ch:.0%} chance)', win), ('lose', f'After Q2 2027 orders below {line:.1f}', lose)): r = case({}, odds=od); out.append(dict(key=k, label=lab, **r)); print(k, r)
    now = out[0]; P = np.array(s.odds); v = np.array(now['cases'])
    for od, k in ((.02, 'big2'), (.056, 'big6')): 
        q = P-np.array([0, 0, od]); hi = now['start'][1]+od*(BIG-v[2]); w = float(q@v)+od*BIG; f = w/now['weighted']; out.append(dict(key=k, label=f'With the robot idea at {od:.0%}, taken from the bull (range scaled)', cases=now['cases'], weighted=round(w, 2), start=[round(now['start'][0]*f, 2), round(now['start'][1]*f, 2)], more=[], p5=[], limited=False)); print(out[-1])
    assert abs(now['start'][1]-s.pub['zone']['start'][2]) < .03 and abs(now['start'][0]-s.pub['zone']['start'][0]) < .03 and abs(now['weighted']-s.pub['zone']['w'][1]) < .02, 'published range not reproduced'
    lab = lambda r: 'Buy more' if s.price <= r['start'][0] else 'Start buying' if s.price <= r['start'][1] else 'Watch' if s.price <= 1.25*r['start'][1] else 'Avoid'
    for x in out: x['signal'] = lab(x)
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
        top = lambda **k: case(k.pop('ch', {}), **k)['start'][1]; bb = P[0]/(P[0]+P[1])
        N = {'bull odds, rest split as now': (.0, .95, lambda x: top(odds=((1-x)*bb, (1-x)*(1-bb), x))), 'discount rate': (.06, .16, lambda x: top(ch=dict(wacc=x))), 'peer multiple': (5, 60, lambda x: top(px=x)), 'margin points, all cases': (-.04, .12, lambda x: top(ch=dict(tm=lambda v: v+x, **vc(-x)))), 'base margin only': (-.1, .15, lambda x: top(ch=dict(tm=one(1, lambda t: t+x), vc_cn=base(lambda t: t-x), vc_ot=base(lambda t: t-x)))),
             'orders 2027-28 factor': (.6, 2., lambda x: top(ch={k: (lambda v: np.vstack([v[:1], v[1:3]*x, v[3:]])) for k in ordk})), 'growth from 2029, points': (-.06, .15, lambda x: top(ch={k: fwd(lambda t: t+x, 3) for k in ('vg_cn', 'vg_ot')})), 'exit multiple factor': (.3, 3, lambda x: top(ch=dict(exit_s5=lambda v: v*x, exit_s10=lambda v: v*x), fixed=True)), 'odds of a sale': (0., 1., lambda x: top(ch=sale(x)))}
        for n, (lo, hi, f) in N.items(): print(f'{n:32s} Start buying at {cross(lo, hi, f, s.price)} | Avoid at {cross(lo, hi, f, s.price/1.25)}')
        W = lambda x: case({}, odds=((1-x)*bb, (1-x)*(1-bb), x))['weighted']; print('bull odds at which weighted value = price', cross(0, .99, W, s.price), '| at which 5-year return = 10%', cross(0, .99, lambda x: float(np.array(now['p5'])@np.array([(1-x)*bb, (1-x)*(1-bb), x])), s.price*1.1**5.021))
    if '--dry' not in sys.argv: (R/'companies/BSL/data/processed/reruns.json').write_text(json.dumps(dict(rows=out), indent=1, default=float))
import openpyxl
NOISE = .20; TM = np.array([.05, .125, .18]); BIG = float(openpyxl.load_workbook(R/'companies/BSL/model.xlsx', data_only=True)['BigIdea']['B15'].value)     # the idea's worth today
PG = dict(pg_cn=np.array([[0]*3]*3+[[-.04, -.025, -.015]]*8), pg_ot=np.array([[0]*3]*3+[[-.02, -.01, -.005]]*8))
r_ = lambda v, g: v+[round(v[-1]*(1+g)**i, 3) for i in range(1, 12-len(v))]
def bearset(x): return lambda v: np.column_stack([x, v[:, 1], v[:, 2]])
def bullset(x): return lambda v: np.column_stack([v[:, 0], v[:, 1], x])
FIRST = dict(exit_s5=np.array([1., 2, 3]), exit_s10=np.array([1., 2, 3]), mf=bearset(r_([6.5, 27, 24.5, 23.5, 24, 24.5], .02)), sm=lambda v: np.column_stack([r_([13.2, 43, 39, 37, 37, 37.5], .02), v[:, 1], [13.2, 46, 48.5, 56, 63.5, 71.5, 77.5, 83, 88, 92, 95.5]]),
    ga=lambda v: np.column_stack([r_([6.2, 17.5, 15.5, 14.5, 14.5, 15], .02), v[:, 1], [6.2, 18.5, 19, 21.5, 24, 26.5, 28.5, 30.5, 32, 33.5, 34.5]]), rd=lambda v: np.column_stack([r_([8, 24.5, 21.5, 20.5, 21, 21.5], .02), v[:, 1], [8, 24.5, 25.5, 29.5, 34.5, 39, 42, 44.5, 47, 49.5, 52]]),
    vg_ot=lambda v: np.column_stack([v[:, 0], v[:, 1], [0, 0, 0, .15, .14, .13, .088, .082, .072, .062, .052]]))
if __name__ == '__main__': big_stack(main)
