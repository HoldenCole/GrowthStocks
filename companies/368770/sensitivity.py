"""Reruns every formula of the Fiberpro model with one change at a time and writes data/processed/reruns.json, which the WhatIf tab shows.
Uses the shared formula evaluator (shared/strict/evaluator.py); nothing in shared/ is changed. In each rerun
 - the long-run margin moves by as much as the margin of FY36 moves, when the change is to prices, costs or the won;
 - the exit multiples move by the ExitTest rule (half own later cash flows, half peer multiple on the case's margin; the bear takes the peer multiple alone), unless the row changes the multiples itself.
Run it, then rebuild. --dry prints and writes nothing. --need also searches for what the price needs."""
import sys, json; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict')]
from evaluator import *
c3 = np.arange(3); PV_ = [7.4, 8.3, 11.18, 12.26, 13.70, 14.06, 15.0, 18.12, 22.58, 22.92, 24.48, 25.97, 26.99, 28.92, 30.55, 31.42, 33.41, 36.24, 39.5, 40.41, 47.9, 53.55, 69.69, 89.9, 197.06]
Q1, MED = float(np.quantile(PV_, .25)), float(np.median(PV_)); PEER = np.array([Q1, (Q1+MED)/2, MED])
def main():
    s = Workbook('368770'); s.cases(); FR = s.pub['frontier']; PVF, ME = float(FR['pv']), float(FR['me']); fx0 = s.series['fxr'][0][0]
    zl, zh = (s.m.wb['Inputs'][s.meta['G'][k].split('!')[1].replace('$', '')].value for k in ('zl', 'zh')); base0 = {}
    def rule(sc, peer, old=False):
        w = sc['wacc']; tail = s.value('fade0')+s.value('tv'); own5 = (sum(s.row('ufcf', 5+k)/(1+w)**(k-.5) for k in range(1, 6))+tail/(1+w)**5)/s.row('rev', 5); own10 = tail/s.row('rev', 10); p = peer*sc['tm']
        b = (c3 == 0) & (not old); return np.where(b, p, (own5+p)/2), np.where(b, p, (own10+p)/2), own5, own10
    def case(ch, odds=None, fixed=False, peer=PEER, follow=False, me=None, pvf=None, old=False):
        me = ME if me is None else me; pv_ = PVF if pvf is None else pvf; sc, sr = s.pick({}, c3); sc = {k: v.astype(float).copy() for k, v in sc.items()}; sr = {k: v.astype(float).copy() for k, v in sr.items()}
        for k, f in ch.items(): d = sc if k in sc else sr; assert k in d, k; d[k] = np.asarray(f(d[k]) if callable(f) else np.broadcast_to(f, d[k].shape), float).copy()
        with np.errstate(**QUIET):
            s.run(sc, sr, 3); om = s.row('ebit', 10)/s.row('rev', 10)
            if not base0: base0.update(om=om, rule=rule(sc, PEER), rev=np.array([float(s.row('rev', y)[1]) for y in range(11)]), omb=np.array([float(s.row('ebit', y)[1]/s.row('rev', y)[1]) for y in range(11)]))
            if follow: sc['tm'] = sc['tm']+om-base0['om']; s.run(sc, sr, 3)
            if not fixed and (ch or peer is not PEER or old): a = rule(sc, peer, old); sc['exit_s5'] = np.maximum(.1, sc['exit_s5']*a[0]/base0['rule'][0]); sc['exit_s10'] = np.maximum(.1, sc['exit_s10']*a[1]/base0['rule'][1]); s.run(sc, sr, 3)
            v = s.value('val'); p5 = s.value('p5'); q = s.odds if odds is None else np.array(odds, float); net = s.row('cash', 5)-s.row('debt', 5)+sc['other_claims']; y = float(s.value('y5')[0])
            at = lambda x: np.maximum(.01, (x*s.value('e5')+net)/s.row('sh', 5))/(1+sc['wacc'])**s.value('y5'); V = np.array([v+sc['w_exit']*(at(x)-s.value('pvexit')) for x in (zl, 1, zh)])
        w = float(v@q); hi = (1-me)*(V@q)+me*pv_; p5w = (1-me)*float(p5@q)+me*pv_*(1+sc['wacc'][1])**y; top = min(hi[2], p5w/1.07**y)
        return dict(cases=[round(float(x)) for x in v], weighted=round(w), start=[round(min(float(hi[0]), .75*float(top))), round(float(top))], p5=[round(float(x)) for x in p5], rev5=[round(float(x)/1000) for x in s.row('rev', 5)], om36=[round(float(x), 3) for x in om])
    fwd = lambda f, a=1: (lambda v: np.vstack([v[:a], f(v[a:])]))
    def only(i, f, a=1):                                 # change one case only, from year a
        def g(v): v = v.copy(); v[a:, i] = f(v[a:, i]); return v
        return g
    def one(i, f):
        def g(v): v = v.copy(); v[i] = f(v[i]); return v
        return g
    def put(i, vals, a=1):                               # type a path into one case, then keep its old growth
        def g(v):
            v = v.copy(); o = v[:, i].copy(); n = a+len(vals); v[a:n, i] = vals
            if n < len(v): v[n:, i] = vals[-1]*(o[n:]/o[n-1] if o[n-1] else 1)
            return v
        return g
    cost = ('f_cs', 'sg', 'rd'); half = lambda f, i=None: {k: (fwd(lambda x: x*(1+(f-1)/2)) if i is None else only(i, lambda x: x*(1+(f-1)/2))) for k in cost}
    sale = lambda q: dict(w_cust=q, w_dcf=(1-q)/2, w_exit=(1-q)/2)
    def won(d):                                          # won per dollar up by d: 40% of the parts of dollar goods are bought abroad
        r = (.6/(1+d)+.4); return dict(fxr=lambda v: v*(1+d), **{k: (lambda v: v*r) for k in ('v_nx', 'v_tg', 'v_ph')}, v_nh=lambda v: v*(1+.2*d))
    u = ('u_gu', 'u_us', 'u_nw'); margin = lambda d: dict(tm=lambda v: v+d, **{k: fwd(lambda x: x-d) for k in ('v_nh', 'v_nx', 'v_tg', 'v_ph', 'v_ot')})
    T = [('now', 'Model as it stands', {}, {}),
      ('o_in', 'Odds 21/43/36: bought-in sales left in', {}, dict(odds=(6/28, 12/28, 10/28))), ('o_first', 'Odds 25/55/20: first strong year of each company only', {}, dict(odds=(5/20, 11/20, 4/20))), ('o_27', 'Odds 29/36/36: lines at -2% and +7%', {}, dict(odds=(8/28, 10/28, 10/28))), ('o_nav', 'Odds 33/33/33: aircraft, missile and arms codes only (six cases)', {}, dict(odds=(1/3, 1/3, 1/3))), ('o_lin', 'Odds 29/50/21: without those codes', {}, dict(odds=(7/24, 12/24, 5/24))), ('o_rkt', 'Odds 24/48/28: Rocket Lab counted here too', {}, dict(odds=(7/29, 14/29, 8/29))), ('o_mar', 'Odds 55/36/9: only the 11 cases with an operating margin of 10% or more', {}, dict(odds=(6/11, 4/11, 1/11))),
      ('idea0', 'Without the big idea', {}, dict(me=0.)), ('idea8', 'Big idea at 8%, well above what the list supports', {}, dict(me=.08)),
      ('t_exfo', 'Test gear falls like EXFO and does not come back: base takes the bear path', dict(t_c=lambda v: np.column_stack([v[:, 0], np.r_[v[:1, 1], v[1:, 0]], v[:, 2]]), t_o=lambda v: np.column_stack([v[:, 0], np.r_[v[:1, 1], v[1:, 0]], v[:, 2]]), **half(.90, 1)), {}),
      ('t_nofall', 'Test gear never falls in the base: level of 2026 kept, then its old growth', dict(t_c=put(1, [8.6, 8.6, 8.6, 8.8, 9.0]), t_o=put(1, [4.9, 4.9, 4.9, 4.9, 5.0]), **half(1.08, 1)), {}),
      ('c_wrong', 'Customer C is not Santec: its orders are not tied to that boom. Fall of a quarter, not half, in the base', dict(t_c=put(1, [7.4, 6.2, 7.2, 8.2, 8.8]), t_o=put(1, [3.85, 3.9, 4.3, 4.6, 4.9])), {}),
      ('a_makes', 'The buyer that fits Hanwha makes the sensor itself in the base too: new home orders as in the bear', dict(nw_h=lambda v: np.column_stack([v[:, 0], np.r_[v[:1, 1], v[1:, 0]], v[:, 2]]), **half(.94, 1)), {}),
      ('a_wrong', 'Customer A is not Hanwha, so no in-house rival: home sales grow 8% a year in the base, and stay near 16B in the bear', dict(nw_h=lambda v: np.column_stack([np.r_[v[:1, 0], [8500, 7500, 8000, 10800, 14000], [16000]*5], np.r_[v[:1, 1], [8000, 9800, 13700, 18200, 24200, 25200, 26100, 26900, 27700, 28500]], v[:, 2]])), {}),
      ('b_wrong', 'Customer B is not Inertial Labs or VIAVI, and buys on: 400 units a year from 2027 in base and bull', dict(u_us=lambda v: np.column_stack([v[:, 0], np.r_[v[:1, 1], np.full(10, 400.)], np.maximum(v[:, 2], np.r_[0, np.full(10, 400.)])])), {}),
      ('g_no3', 'No third Gulf order in any case', dict(u_gu=lambda v: np.vstack([v[:1], np.minimum(v[1:2], 208), v[2:]*0])), {}), ('g_two', 'The Gulf buyer orders twice a year for good in the base', dict(u_gu=put(1, [416]*5)), {}), ('g_four', 'The Gulf buyer orders four times a year from 2028 in the base', dict(u_gu=put(1, [416, 830, 830, 830, 830])), {}),
      ('x_u', 'Export units a quarter higher in every case', {k: fwd(lambda x: x*1.25) for k in u}, {}), ('x_d', 'Export units a quarter lower in every case', {k: fwd(lambda x: x*.75) for k in u}, {}), ('p_dn', 'Export price 15% lower from 2027 (chip-type units), costs unchanged', dict(p_x=fwd(lambda x: x*.85), v_nx=fwd(lambda x: x/.85)), dict(follow=True)),
      ('g5', 'Base sales grow 5% a year from 2026 (all lines scaled, half of the fixed cost follows)', 'G5', {}),
      ('w_dn', 'Dollar 10% weaker (1,201 won)', won(-.1), dict(follow=True)), ('w_up', 'Dollar 10% stronger (1,468 won, near the rate of spring 2026)', won(.1), dict(follow=True)),
      ('m_dn', 'Margin two points lower for good in every case', margin(-.02), {}), ('m_up', 'Margin two points higher for good in every case', margin(.02), {}), ('m_28', 'Base keeps the margin of 2026, 28%, for good', dict(tm=one(1, lambda x: x*0+.28), M28=1), {}),
      ('stk', 'Stock (inventory) five points of sales higher in every case', dict(inv_pct=fwd(lambda x: x+.05)), {}), ('capx', 'Spending on plant 50% higher from 2027', dict(capex_pp_d=fwd(lambda x: x*1.5)), dict(follow=True)),
      ('r9', 'Discount rate 9%', dict(wacc=.09), {}), ('r11', 'Discount rate 11%', dict(wacc=.11), {}), ('r12', 'Discount rate 12%, as for the two other Korean companies in this project', dict(wacc=.12), {}),
      ('pmed', 'Middle peer multiple (27) in every case', {}, dict(peer=np.array([MED]*3))), ('plow', 'Lower-quarter peer multiple (15) in every case', {}, dict(peer=np.array([Q1]*3))), ('xpeer', 'Exit at the peer multiple alone', dict(exit_s5=lambda v: PEER*TM, exit_s10=lambda v: PEER*TM), dict(fixed=True)), ('xown', 'Exit at own later cash flows alone', dict(exit_s5=lambda v: base0['rule'][2], exit_s10=lambda v: base0['rule'][3]), dict(fixed=True)),
      ('dcfo', 'Cash flow alone: no exit price, no buyer', dict(w_cust=0., w_exit=0., w_dcf=1.), {}), ('sale0', 'No sale of the company', sale(0.), {}), ('sale25', 'Odds of a sale 25% in every case', sale(.25), {}), ('exl', 'A buyer pays the Exail multiple, 8.1 times sales, in base and bull', dict(bu_x=lambda v: np.array([v[0], 8.1, 8.1])), {}),
      ('first', 'All inputs of my very first run', FIRST('first'), dict(fixed=True, odds=(.25, .47, .28), pvf=32536)), ('d1', 'All inputs of the first draft, before the review', FIRST('draft1'), dict(fixed=True, odds=(.25, .47, .28), pvf=32536))]
    out = []
    for k, lab, ch, kw in T:
        if ch == 'G5': ch = g5(base0['rev'])
        if 'M28' in ch: ch = {**{k_: v_ for k_, v_ in ch.items() if k_ != 'M28'}, **{k_: only(1, lambda x: x-(.28-base0['omb'][1:])) for k_ in ('v_nh', 'v_nx', 'v_tg', 'v_ph', 'v_ot')}}
        r = case(ch, **kw); out.append(dict(key=k, label=lab, **r)); print(f"{k:8s} {r['cases']} w {r['weighted']} start {r['start']} rev31 {r['rev5']} om36 {r['om36']}")
    now = out[0]; z = s.pub['zone']; assert abs(now['start'][1]-z['start'][2]) < 15 and abs(now['start'][0]-z['start'][0]) < 15 and abs(now['weighted']-z['w'][1]) < 15, ('published range not reproduced', now, z)
    lab = lambda r: 'Buy more' if s.price <= .75*r['start'][1] else 'Start buying' if s.price <= r['start'][1] else 'Watch' if s.price <= 1.25*r['start'][1] else 'Avoid'
    P = np.array(s.odds)
    if '--need' in sys.argv:
        def cross(lo, hi, f, t):
            a, b = f(lo)-t, f(hi)-t
            if a*b > 0: return None
            for _ in range(26):
                m = (lo+hi)/2; c = f(m)-t
                if a*c <= 0: hi = m
                else: lo, a = m, c
            return round((lo+hi)/2, 4)
        bb = P[0]/(P[0]+P[1]); od = lambda x: ((1-x)*bb, (1-x)*(1-bb), x); top = lambda ch={}, **k: case(ch, **k)['start'][1]
        N = {'bull odds': (.0, .99, lambda x: top(odds=od(x))), 'discount rate': (.055, .16, lambda x: top(dict(wacc=x))), 'peer multiple factor': (.3, 5, lambda x: top(peer=PEER*x)), 'margin points all cases': (-.1, .3, lambda x: top(margin(x))), 'big idea odds': (0, .6, lambda x: top(me=x)), 'export units factor': (.5, 6, lambda x: top({k: fwd(lambda v: v*x) for k in u})), 'won per dollar change': (-.3, 1.2, lambda x: top(won(x), follow=True)), 'exit multiple factor': (.3, 5, lambda x: top(dict(exit_s5=lambda v: v*x, exit_s10=lambda v: v*x), fixed=True))}
        for n, (lo, hi, f) in N.items(): print(f'{n:28s} Start buying at {cross(lo, hi, f, s.price)} | Watch at {cross(lo, hi, f, s.price/1.25)}')
        print('bull odds at which weighted value = price', cross(0, .999, lambda x: case({}, odds=od(x))['weighted'], s.price))
    # ---- a third Gulf order by the end of 2027: chance by case from units assumed, then odds after
    pw = np.array([.35, .80, .97]); ch = float(P@pw); win, lose = P*pw/ch, P*(1-pw)/(1-ch)
    for k, l, od_ in (('win3', f'After a third Gulf order of the same size by end 2027 ({ch:.0%} chance)', win), ('lose3', 'After no third Gulf order by end 2027', lose)): r = case({}, odds=od_); out.append(dict(key=k, label=l, **r)); print(k, od_.round(3), r)
    pb = np.array([.02, .10, .60]); cb = float(P@pb); wb = P*pb/cb; r = case({}, odds=wb); out.append(dict(key='winbig', label=f'If orders from the Gulf and new weapons makers over all of 2027 add up to $12M or more. A sum over a year, not one event ({cb:.0%} chance)', **r)); print('winbig', wb.round(3), r)
    lo_ = P*(1-pb)/(1-cb); r = case({}, odds=lo_); print('no big', lo_.round(3), r)
    # ---- the dated report: navigation exports of the first half of 2027, printed by mid-August 2027.
    #      Main reading, from the record: what the ten cases of data/sample.csv with the best second year became (2 bears, 6 bases, 2 bulls of 28).
    #      The review counted 2, 5 and 3 on the uncorrected list; shown as the kinder reading.
    for k, l, od_ in (('h1rec', 'After a good first half of 2027: odds 20/60/20, as the ten best second years in my list ended', (.2, .6, .2)), ('h1rev', 'The same with the kinder count of the review, 20/50/30', (.2, .5, .3)), ('h1dn', 'After a weak first half: odds 28/44/28, as the other 18 ended', (5/18, 8/18, 5/18))): r = case({}, odds=od_); out.append(dict(key=k, label=l, **r)); print(k, r['weighted'], r['start'])
    #      Second reading, the method of the first draft: line halfway between base and bull, noise = distance of past half-years from what the two halves before them would give.
    from math import erf, sqrt
    F = {r_[0]: float(r_[2]) for r_ in __import__('csv').reader(open(R/'companies/368770/data/processed/facts.csv')) if r_ and r_[0].startswith('seg_20') and r_[0].endswith('_nav_exp') and 'q' in r_[0]}
    hv = [F[f'seg_{y}q{a}_nav_exp']+F[f'seg_{y}q{a+1}_nav_exp'] for y in range(2022, 2027) for a in (1, 3) if f'seg_{y}q{a+1}_nav_exp' in F]; dv = np.log(np.array(hv[1:])/np.array(hv[:-1])); print('halves', [round(x) for x in hv], 'log change', dv.round(2), 'spread, last six', round(float(dv[-6:].std(ddof=1)), 2))
    h1 = {n: sum(s.pub['rows'][n]['rev_nx']['Q%d FY27' % q] for q in (1, 2)) for n in CASES}; line = (h1['Base']+h1['Bull'])/2; print('H1 2027', {n: round(v) for n, v in h1.items()}, 'line', round(line))
    for sd in (.38, .45, .5, .6):
        pe = np.array([.5*(1+erf((h1[n]/line-1)/(sd*h1[n]/line)/sqrt(2))) for n in CASES]); ce = float(P@pe); a, b = P*pe/ce, P*(1-pe)/(1-ce)
        print('noise', sd, 'chance', round(ce, 3), 'odds after', a.round(3), 'start', case({}, odds=a)['start'], 'without idea', case({}, odds=a, me=0.)['start'], 'weak', case({}, odds=b)['start'])
    for key, sd, w in (('h1n50', .5, 'noise of 50%, from the change between half-years'), ('h1n38', .38, 'noise of 38%, measured with the half that came after')):
        pe = np.array([.5*(1+erf((h1[n]/line-1)/(sd*h1[n]/line)/sqrt(2))) for n in CASES]); a = P*pe/float(P@pe); out.append(dict(key=key, label=f'After {line/1000:.1f}B or more, first-draft method, {w} (odds {a[0]:.0%}/{a[1]:.0%}/{a[2]:.0%}), big idea left out', **case({}, odds=a, me=0.)))
    if '--walk' in sys.argv:                             # from the first draft to now, one group at a time
        d = FIRST('draft1'); q0 = (.25, .47, .28); keep = dict(d); g = [('staff cost and margins', ['v_nh', 'v_nx', 'v_tg', 'v_ph', 'f_cs', 'tm']), ('home sales', ['nw_h']), ('test gear', ['t_c', 't_o'])]; pk = dict(peer=np.array([16.56, 21.775, 26.99]), old=True, pvf=32536, odds=q0)
        for k in ('exit_s5', 'exit_s10'): keep.pop(k)
        show = lambda n, r: print(f"{n:28s} {r['cases']} w {r['weighted']} start {r['start']}")
        show('draft', case(d, fixed=True, odds=q0, pvf=32536)); show('draft, multiples by rule', case(keep, **pk))
        for n, ks in g:
            for k in ks: keep.pop(k)
            show(n, case(keep, **pk))
        pk['peer'] = PEER; show('peers', case(keep, **pk)); pk['old'] = False; keep.pop('bu_x'); show('bear exit and buyer', case(keep, **pk)); print('left', list(keep)); pk['odds'] = None; show('odds', case(keep, **pk)); pk['pvf'] = None; show('idea', case(keep, **pk))
    for x in out: x['signal'] = lab(x)
    print({n: [x['key'] for x in out if x['signal'] == n] for n in ('Buy more', 'Start buying', 'Watch', 'Avoid')})
    if '--dry' not in sys.argv: (R/'companies/368770/data/processed/reruns.json').write_text(json.dumps(dict(rows=out), indent=1, default=float))
TM = np.array([.12, .22, .27])
def g5(rev):                                             # base case at 5% a year from 2026: factor on every line, half of it on fixed cost. rev = base sales by year
    t = rev[0]*1.05**np.arange(6)/rev[:6]; f0 = np.r_[1, t[1:], np.full(5, t[5])]
    def one(k):
        f = 1+(f0-1)/2 if k in ('f_cs', 'sg', 'rd') else f0
        def g(v): v = v.copy(); v[:, 1] = v[:, 1]*f; return v
        return g
    return {k: one(k) for k in ('nw_h', 'bk_h', 'u_gu', 'u_us', 'u_nw', 't_c', 't_o', 'ch_k', 'ot_k', 'f_cs', 'sg', 'rd')}
def FIRST(n):
    """Older inputs, read from the copies kept in data/processed"""
    J = json.loads((R/f'companies/368770/data/processed/{n}_inputs.json').read_text()); return {k: np.array(v, float) for k, v in J.items()}
if __name__ == '__main__': big_stack(main)
