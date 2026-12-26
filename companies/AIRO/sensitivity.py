"""Reruns every formula of the AIRO model with one change at a time, the share price path solved again each time, and writes data/processed/reruns.json for the WhatIf tab.
Uses shared/strict/evaluator.py; nothing in shared/ is changed. Run it, then rebuild."""
import sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict')]
from evaluator import *
sys.path.insert(0, str(Path(__file__).resolve().parent)); import path as PATH
N = 11; UP = 1.14
def main():
    s = Workbook('AIRO'); s.cases(); G = {k: s.m.wb['Inputs'][v.split('!')[1].replace('$', '')].value for k, v in s.meta['G'].items() if k in ('zl', 'zh', 'zr', 'mos')}; fr = s.pub['frontier']; c3 = np.arange(3)
    base_rev = None
    def case(ch, odds=None, me=None, fpx=None, flex=False, mult=True, plan=None, floor=True):
        nonlocal base_rev
        sc, sr = s.pick({}, c3); sc = {k: v.copy() for k, v in sc.items()}; sr = {k: np.array(v, float) for k, v in sr.items()}
        for k, f in ch.items(): d = sc if k in sc else sr; d[k] = np.asarray(f(d[k].copy()) if callable(f) else np.broadcast_to(np.asarray(f, float), d[k].shape), float)
        px = sr['px_index']
        with np.errstate(**QUIET): s.run(sc, sr, 3); rev = np.array([s.row('rev_dr', y) for y in range(N)])
        if base_rev is None: base_rev = rev
        if flex: sr['op_dr'] = np.maximum(sr['op_dr']*.4, sr['op_dr']+.25*(rev-base_rev)*(np.arange(N)[:, None] > 0))      # a quarter of the sales lost or gained comes off or goes onto drone overhead
        PATH.solve(s, sc, sr, mult, 1e-4, plan, floor)
        with np.errstate(**QUIET):
            v = s.value('val'); net = s.row('cash', 5)-s.row('debt', 5)+sc['other_claims']; pv5 = s.value('pvexit'); p5 = s.value('p5'); at = lambda x: np.maximum(.01, (x*s.value('e5')+net)/s.row('sh', 5))/(1+sc['wacc'])**s.value('y5'); V = [v+sc['w_exit']*(at(x)-pv5) for x in (G['zl'], 1, G['zh'])]
        q = s.odds if odds is None else np.array(odds); me = fr['me'] if me is None else me; w = sc['wacc'][1]; pv = (fpx or fr['px'])/(1+w)**fr['yr']; y = float(s.value('y5')[0]); fair = [me*pv+(1-me)*float(x@q) for x in V]; px5 = me*pv*(1+w)**y+(1-me)*float(p5@q); top = min(fair[2], px5/(1+G['zr'])**y); low = min(fair[0], top*(1-G['mos']))
        return dict(rev31=round(float(s.row('rev', 5)[1]), 1), cases=[round(float(x), 2) for x in v], weighted=round(float(v@q), 2), fair=round(fair[1], 2), start=[round(low, 2), round(top, 2)], cap=bool(top < fair[2]), cash=[[round(float(x), 1) for x in s.row('cash', y)] for y in (1, 2, 3, 4)])
    def col(js, f, a=1):
        def g(v):
            for j in np.atleast_1d(js): v[a:, j] = f(v[a:, j])
            return v
        return g
    al = lambda f, a=1: col([0, 1, 2], f, a); put = lambda j, x: (lambda v: np.where(np.arange(3) == j, x, v))
    def yr(js, y, x):
        def g(v): v[y, js] = x; return v
        return g
    ones = al(lambda x: x*0+1, 2); stop = al(lambda x: x*0)
    T = [('now', 'Model as it stands', {}, {}),
      ('bear1', 'Bear case certain', {}, dict(odds=(1, 0, 0), me=0.)), ('base1', 'Base case certain', {}, dict(odds=(0, 1, 0), me=0.)), ('bull1', 'Bull case certain', {}, dict(odds=(0, 0, 1), me=0.)),
      ('oldodds', 'My old odds: 45%, 40% and 15%', {}, dict(odds=(.45, .40, .15))), ('revodds', 'The reviewer\'s odds: 45%, 43% and 12%', {}, dict(odds=(.45, .43, .12))), ('all86', 'All 86 similar companies: 28%, 65% and 7%', {}, dict(odds=(.279, .651, .07))), ('growth', 'Bull for growth alone, whatever the margin: 29%, 55% and 16%', {}, dict(odds=(.29, .55, .16))),
      ('peace', 'A lasting ceasefire by mid-2027, every case*', dict(pc=lambda v: ones(yr([0, 1, 2], 1, .5)(v))), dict(flex=True)), ('war', 'No ceasefire before 2037, every case*', dict(pc=0.), dict(flex=True)),
      ('bk_lo', 'Order book: 55% and 10% arrive in every case', dict(cv_int=.55, cv_us=.10), {}), ('bk_hi', 'Order book: 95% and 80% arrive in every case', dict(cv_int=.95, cv_us=.80), {}), ('us0', 'US: no orders beyond the book, 10% of the book, every case*', dict(us_u=stop, cv_us=.10), dict(flex=True)), ('bk_peace', 'A ceasefire also cancels a third of the 2027 book outside the US', dict(cv_int=lambda v: v*(1-.3*.572/1)), {}), ('eu_half', 'European armies buy half as many*', dict(eu_u=al(lambda x: x/2)), dict(flex=True)), ('eu_15', 'European armies buy 50% more*', dict(eu_u=al(lambda x: x*1.5)), dict(flex=True)), ('r70', 'RQ-70 never sells*', dict(r7_u=stop), dict(flex=True)), ('r70h', 'RQ-70 sells half as many*', dict(r7_u=al(lambda x: x/2)), dict(flex=True)),
      ('p-10', 'RQ-35 price 10% lower from 2027', dict(rq_p=al(lambda x: x*.9)), {}), ('p+', 'RQ-35 price stays at 100 in every case', dict(rq_p=100.), {}), ('c+10', 'RQ-35 cost 10% higher from 2027', dict(rq_c=al(lambda x: x*1.1)), {}),
      ('dan_on', 'The 20% claim is renewed for good', dict(cl_on=1.), {}), ('dan_off', 'No 20% claim from 2027', dict(cl_on=stop), {}), ('leak0', 'No extra Danish tax from 2027', dict(leak=stop), {}),
      ('ho+', 'Head office stays at 19.6 a year in the base case', dict(corp=col(1, lambda x: x*0+19.6)), {}), ('ho-', 'Head office cut to 10 a year from 2028 in the base case', dict(corp=col(1, lambda x: x*0+10, 2)), {}), ('el', 'Electric aircraft runs on at 7.6 a year to the end of 2029, base case', dict(el_c=lambda v: yr(1, 1, 7.6)(yr(1, 2, 7.6)(yr(1, 3, 7.6)(v)))), {}), ('el0', 'Electric aircraft stops at once, every case', dict(el_c=stop), {}),
      ('atm0', 'No planned share sales in any case, only rescue sales', {}, dict(plan={1: np.zeros(3), 2: np.zeros(3)})), ('x_lo', 'Buyers in 2031 pay a quarter less', dict(exit_s5=lambda v: v*.75), dict(mult=False)), ('x_hi', 'Buyers in 2031 pay half more', dict(exit_s5=lambda v: v*1.5), dict(mult=False)),
      ('x_r12', 'Industry ratio 0.95, without the four named peers with sales under $20M', dict(exit_s5=lambda v: v*(.947/.793)**(1/3), exit_s10=lambda v: v*(.947/.793)**(1/3)), dict(mult=False)), ('x_25', 'Buyers in 2031 pay 2.5 times sales in the base case, the second reader\'s number', dict(exit_s5=lambda v: np.array([v[0], 2.5, v[2]])), dict(mult=False)), ('x_25b', 'The same, and 4.47 in the bull', dict(exit_s5=lambda v: np.array([v[0], 2.5, 4.47])), dict(mult=False)),
      ('x_peer', 'My own named peers: 0.8 and 2.3 times sales, bear by the rule', dict(exit_s5=lambda v: np.array([v[0], .764, 2.261])), dict(mult=False)), ('x_peerb', 'The same, and the old 0.5 in the bear', dict(exit_s5=np.array([.5, .764, 2.261])), dict(mult=False)), ('x_bear', 'Bear at 0.8 of the formula, not 0.5', dict(exit_s5=lambda v: np.array([v[0]*1.6, v[1], v[2]])), dict(mult=False)),
      ('sale_old', 'The buyer in 2028 pays the old 1.1 and 2.7 times drone sales', dict(sale_s=np.array([.5, 1.1, 2.7])), dict(floor=False)),
      ('b_sales', 'Base sales grow 1.5 times in five years, as the middle of the list*', dict(eu_u=col(1, lambda x: x*UP), us_u=col(1, lambda x: x*UP), r7_u=col(1, lambda x: x*UP)), dict(flex=True)),
      ('odds_40', 'Odds of 40%, 52% and 8%', {}, dict(odds=(.40, .52, .08))), ('odds_2nd', 'The second reader\'s odds: 40%, 43% and 17%', {}, dict(odds=(.40, .43, .17))), ('r11', 'Discount rate 11%', dict(wacc=.11), {}), ('r15', 'Discount rate 15%', dict(wacc=.15), {}),
      ('sale0', 'No odds of a sale of the company in any case', dict(w_dcf=np.array([.2, .5, .5]), w_exit=np.array([.8, .5, .5]), w_cust=0.), {}), ('sale35', 'Odds of a sale 35% in the base case', dict(w_dcf=put(1, .325), w_exit=put(1, .325), w_cust=put(1, .35)), {}),
      ('idea', 'Big idea at 2%, taken out of the bull', {}, dict(odds=(.30/.98, .64/.98, .04/.98), me=.02))]
    out = []; lab = lambda r: 'Start buying or better' if s.price <= r['start'][1]+.005 else 'Watch' if s.price <= 1.25*r['start'][1] else 'Avoid'
    for k, l, ch, kw in T: r = case(ch, **kw); r['signal'] = lab(r); out.append(dict(key=k, label=l, **r)); print(f"{k:8s} {r['cases']} w {r['weighted']} fair {r['fair']} start {r['start']} {r['signal'][:5]} {'cap' if r['cap'] else ''} cash27-30 base {[x[1] for x in r['cash']]}")
    now = out[0]; assert abs(now['start'][1]-s.pub['zone']['start'][2]) < .03 and abs(now['start'][0]-s.pub['zone']['start'][0]) < .03, 'published range not reproduced'
    f = lambda b: case({}, odds=(.30, .70-b, b)); W = [(round(b, 3), lab(f(b))) for b in np.arange(.02, .60, .005)]
    first = lambda *n: next((b for b, l in W if l in n), None); print('bull odds: Watch from', first('Watch', 'Start buying or better'), 'Start from', first('Start buying or better'))
    m = lambda x: lab(case(dict(exit_s5=lambda v: np.array([v[0], v[1]*x, v[2]*x])), mult=False)); X = [(round(x, 2), m(x)) for x in np.arange(.2, 6, .05)]; print('multiples: Watch from', next((x for x, l in X if l != 'Avoid'), None), 'Start from', next((x for x, l in X if l[:5] == 'Start'), None))
    NG = {'guide': (.10, .48, .95), 'order': (.03, .12, .60)}; EV = {}
    for k, l in NG.items():
        o = s.odds*np.array(l); c = float(o.sum()); w, x = o/c, (s.odds-o)/(1-c); a, b = case({}, odds=w, me=0.), case({}, odds=x, me=0.); EV[k] = dict(chance=round(c, 3), win=a['start'], lose=b['start'], win_w=a['weighted'], lose_w=b['weighted'], win_odds=[round(float(i), 3) for i in w], lose_odds=[round(float(i), 3) for i in x], win_signal=lab(a), lose_signal=lab(b)); print(k, EV[k])
    (R/'companies/AIRO/data/processed/reruns.json').write_text(json.dumps(dict(rows=out, bull_watch=first('Watch', 'Start buying or better'), bull_start=first('Start buying or better'), events=EV, mult_watch=next((float(x) for x, l in X if l != 'Avoid'), None), mult_start=next((float(x) for x, l in X if l[:5] == 'Start'), None)), indent=1))
big_stack(main)
