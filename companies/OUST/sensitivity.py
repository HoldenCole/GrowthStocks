"""Reruns every formula of the OUST model with one change at a time, the price of new shares solved again each time. Writes data/processed/reruns.json (WhatIf tab; also the odds and ranges typed by hand into event.json, there in the money of the event day). Uses shared/strict/evaluator.py; nothing in shared/ is changed. Run after path.py and a build, then rebuild."""
import sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict')]
from evaluator import *
import importlib.util; _s = importlib.util.spec_from_file_location('oust_path', Path(__file__).resolve().parent/'path.py'); PATH = importlib.util.module_from_spec(_s); _s.loader.exec_module(PATH)
C3 = np.arange(3)
GOOD, POOR = np.array([.08, .33, .80]), np.array([.60, .20, .03])  # odds of a good and of a poor first 2027 guide, by case, set before the run. Good: a first-quarter middle of $61M or more without royalties, 9,000 lasers or more in the fourth quarter and the growth goal kept. Poor: a middle under $56M, or under 8,000 lasers, or the goal dropped. Middle: all the rest
def recut(s):
    """the odds if the cut points are moved to halfway between the growth of the cases as they stand"""
    import csv; y0 = 225.9; g = (s.sales5/y0)**.2-1; a, b = (g[0]+g[1])/2, (g[1]+g[2])/2; R = [x for x in csv.DictReader(open(PATH.P/'similar_companies.csv')) if x['counted'] == 'yes']; o = np.zeros(3)
    for l in '12': v = [-1 if x['fate'] == 'bankrupt' else float(x['growth_a_year_after']) for x in R if x['list'] == l]; o += np.array([sum(z < a for z in v), sum(a <= z < b for z in v), sum(z >= b for z in v)])/len(v)/2
    print('growth of the cases', g.round(3), 'cut points', round(a, 3), round(b, 3), 'odds', o.round(3)); return o
def main():
    s = Workbook('OUST'); s.cases(); G = {k: s.m.wb['Inputs'][v.split('!')[1].replace('$', '')].value for k, v in s.meta['G'].items() if k in ('zl', 'zh', 'zr', 'mos')}; fr = s.pub['frontier']; IDEA = fr['me']; raw = np.array([.40, .35, .25])
    def case(ch=None, odds=None, me=None, fpx=None, **kw):
        """odds: raw odds before the big idea is taken out of the bull"""
        sc, sr = s.pick({}, C3); sc = {k: v.copy() for k, v in sc.items()}; sr = {k: np.array(v, float) for k, v in sr.items()}
        for k, f in (ch or {}).items(): d = sc if k in sc else sr; d[k] = np.asarray(f(d[k].copy()) if callable(f) else np.broadcast_to(np.asarray(f, float), d[k].shape), float)
        PATH.solve(s, sc, sr, tol=1e-4, **kw)
        with np.errstate(**QUIET):
            v = s.value('val'); net = s.row('cash', 5)-s.row('debt', 5)+sc['other_claims']; pv5 = s.value('pvexit'); p5 = s.value('p5'); y = float(s.value('y5')[0]); at = lambda x: np.maximum(.01, (x*s.value('e5')+net)/s.row('sh', 5))/(1+sc['wacc'])**y; V = [v+sc['w_exit']*(at(x)-pv5) for x in (G['zl'], 1, G['zh'])]
        me = IDEA if me is None else me; o = np.array(raw if odds is None else odds, float); q = np.maximum(0, o-np.array([0, 0, me])); q = q/q.sum(); w = sc['wacc'][1]; pv = (fpx or fr['px'])/(1+w)**fr['yr']
        fair = [me*pv+(1-me)*float(x@q) for x in V]; px5 = me*pv*(1+w)**y+(1-me)*float(p5@q); top = min(fair[2], px5/(1+G['zr'])**y); low = min(fair[0], top*(1-G['mos']))
        return dict(rev31=[round(float(x), 0) for x in s.row('rev', 5)], p5=[round(float(x), 1) for x in p5], cases=[round(float(x), 2) for x in v], weighted=round(float(v@q), 2), fair=round(fair[1], 2), start=[round(low, 2), round(top, 2)], cap=bool(top < fair[2]))
    def col(js, f, a=1):
        def g(v):
            for j in np.atleast_1d(js): v[a:, j] = f(v[a:, j])
            return v
        return g
    al = lambda f, a=1: col([0, 1, 2], f, a); lab = lambda r: 'Start buying or better' if s.price <= r['start'][1]+.005 else 'Watch' if s.price <= 1.25*r['start'][1] else 'Avoid'
    S5 = np.array([s.scalars['exit_s5'][i] for i in C3], float); fixed = lambda a, b, c: (dict(exit_s5=np.array([a, b, c])), dict(mult=False))
    P0, C0, U0 = 5.32, 2.87, 33.1
    def step(cut):
        """laser prices change by other yearly rates, and the cost to make one keeps the same share of the price"""
        sr = s.pick({}, C3)[1]; d = np.array(sr['d_ld'], float); old = np.cumprod(1+d, 0); d2 = d.copy(); d2[1:] += cut; new = np.cumprod(1+d2, 0); return dict(d_ld=d2, c_ld=np.array(sr['c_ld'], float)*new/old)
    def cam(p):
        """another price for a camera in 2026, with 2026 laser sales and the cost to make a laser lowered or raised so that total sales and total cost stay as reported"""
        x = 54.3*(p-.43); q = 22*(p-.43)*.42/.43; return dict(b_pc=p, b_pl=P0-x/U0, c_ld=lambda v: v*(C0-.42*x/U0)/C0, q_cm=lambda v: v+q, q_ld=lambda v: v-q)
    own = json.loads((PATH.P/'multiple_inputs.json').read_text())['cases']; OWN = [own[n]['own_peers_and_deals_for_the_test'] for n in CASES]
    s.sales5 = np.array(case()['rev31'], float); RECUT = recut(s)
    T = [('now', 'Model as it stands', {}, {}), ('bear1', 'Bear case certain', {}, dict(odds=(1, 0, 0), me=0)), ('base1', 'Base case certain', {}, dict(odds=(0, 1, 0), me=0)), ('bull1', 'Bull case certain', {}, dict(odds=(0, 0, 1), me=0)),
        ('list1', 'Odds from hardware makers alone (list 1): 54%, 31%, 15%', {}, dict(odds=(.538, .308, .154))), ('list2', 'Odds from companies priced like Ouster alone (list 2): 26%, 39%, 35%', {}, dict(odds=(.261, .391, .348))),
        ('recut', 'The same companies, cut halfway between the cases as they now grow: 54%, 26%, 21%', {}, dict(odds=RECUT)), ('old3', 'Odds of the first version, short records in: 35%, 34%, 31%', {}, dict(odds=(.35, .34, .31))),
        ('idea0', 'No big idea at all', {}, dict(me=0)), ('idea6', 'Big idea twice as likely, 6%', {}, dict(me=.06)),
        ('own', f'Multiples of my own named peers and deals: {OWN[0]}, {OWN[1]} and {OWN[2]} times sales', *fixed(*OWN)), ('own6', 'Middle of the six listed peers, 4.6 times sales, in base and bull', *fixed(S5[0], 4.575, 4.575)), ('rs', 'RealSense multiple (5.9 times sales) in base and bull', *fixed(S5[0], 5.88, 5.88)), ('x_lo', 'Buyers in 2031 pay a quarter less', *fixed(*S5*.75)), ('x_hi', 'Buyers in 2031 pay half more', *fixed(*S5*1.5)),
        ('u_hi', 'Base lasers grow as fast as in the bull to 2031', dict(g_ld=lambda v: np.concatenate([np.stack([v[:6, 0], v[:6, 2], v[:6, 2]], 1), v[6:]])), {}), ('u_lo', 'Base lasers grow 15% in 2027, not 30%', dict(g_ld=lambda v: (v.__setitem__((1, 1), .15), v)[1]), {}), ('ban', 'A US ban on Chinese lasers for all buyers: units a third higher by 2029, every case', dict(g_ld=lambda v: (v.__setitem__((slice(2, 4), slice(None)), (1+v[2:4])*1.155-1), v)[1]), {}),
        ('p4', 'Laser prices fall two points faster in every case (4% a year in the base, the old reading), cost in step', step(-.02), {}), ('p10', 'Laser prices fall 10% a year in every case, costs as they are', dict(d_ld=al(lambda x: x*0-.10)), {}), ('gm50', 'Bull gross margin about 50%, as in the first version', dict(mf=lambda v: (v.__setitem__((slice(1, None), 2), np.array([19, 24, 29, 34, 40, 45, 50, 54, 58, 62.])), v)[1], c_ld=lambda v: (v.__setitem__((slice(1, None), 2), v[1:, 2]*np.array([.99, .97, .95, .935, .92, .905, .895, .885, .875, .865])), v)[1]), {}), ('c_dn', 'Lasers cost 15% less to make from 2028, every case', dict(c_ld=al(lambda x: x*.85, 2)), {}), ('c_up', 'Lasers cost 15% more to make from 2028, every case', dict(c_ld=al(lambda x: x*1.15, 2)), {}),
        ('cam6', 'A camera brings in $600, not $430 (laser sales lower to match)', cam(.60), {}), ('cam2', 'A camera brings in $260, not $430 (laser sales higher to match)', cam(.26), {}), ('cam0', 'Cameras stay at the Q3 2026 pace of 80,000 a year in base and bull', dict(g_cm=lambda v: (v.__setitem__((1, slice(1, 3)), 80/54.3-1), v.__setitem__((slice(2, None), slice(1, 3)), 0), v)[2]), {}), ('sof0', 'Software stays at 5 a year in every case', dict(y_sof=al(lambda x: x*0+5)), {}), ('opex', 'Research, selling and overhead 10% lower from 2028, every case', dict(rd=al(lambda x: x*.9, 2), sg=al(lambda x: x*.9, 2)), {}), ('opex_hi', 'The same 10% higher', dict(rd=al(lambda x: x*1.1, 2), sg=al(lambda x: x*1.1, 2)), {}),
        ('atm', 'Ouster sells $150M of shares in 2027 near today\'s price, every case', {}, dict(plan={1: np.array([150., 150., 150.])})), ('sh', 'Ten points fewer shares in 2031 in base and bull (1.2 and 1.1 times)', {}, dict(want=np.array([1.2, 1.2, 1.1]))), ('sale0', 'No odds that the company is sold', dict(w_dcf=np.array([0, .5, .5]), w_exit=np.array([1, .5, .5]), w_cust=0.), {}), ('exit', 'Value from the 2031 price alone, no cash flow value and no sale', dict(w_dcf=0., w_exit=1., w_cust=0.), {}),
        ('r10', 'Discount rate 10%', dict(wacc=.10), {}), ('r14', 'Discount rate 14%', dict(wacc=.14), {}), ('tm', 'Terminal margin five points higher in base and bull', dict(tm=np.array([.03, .16, .23])), {}),
        ('kind', 'Kind mix: list 2 odds, buyers pay half more, 10% discount rate', dict(wacc=.10, exit_s5=S5*1.5), dict(mult=False, odds=(.261, .391, .348)))]
    out = []
    DAY = 1.12**(81/365)  # 24 December 2026 to about 15 March 2027
    def after(ch, kw):
        """top of the start range after a good guide, in the money of that day, with the same change made"""
        q = dict(kw); o = np.array(q.pop('odds', raw), float); o = o/o.sum(); m = q.pop('me', IDEA); m = IDEA if m is None else m; g = float(o@GOOD); return float(case(ch, odds=o*GOOD/g, me=min(m*GOOD[2]/g, .9*o[2]*GOOD[2]/g), **q)['start'][1])*DAY
    # The big idea must not decide the word (MODELER_BRIEF.md). So the signal is taken without it, and the top after a good guide is shown both ways.
    for k, l, ch, kw in T:
        r = case(ch, **kw); k0 = dict(kw, me=0); r0 = case(ch, **k0); a, a0 = after(ch, kw), after(ch, k0); w = lab(r0); w = 'Watch, on the March 2027 guide' if w == 'Avoid' and round(a0, 2) >= s.price else w
        r.update(signal=w, after=round(a, 2), after_no_idea=round(a0, 2), top_no_idea=r0['start'][1]); out.append(dict(key=k, label=l, **r)); print(f"{k:7s} {r['cases']} w {r['weighted']} fair {r['fair']} start {r['start']} no idea {r0['start'][1]} | after good {a:.2f}, no idea {a0:.2f} | {w}", flush=True)
    now = out[0]; z = s.pub['zone']['start']; assert abs(now['start'][1]-z[2]) < .03 and abs(now['start'][0]-z[0]) < .03, f'published range not reproduced {now} {z}'
    EV = {}
    for me, tag in ((IDEA, 'with_idea'), (0, 'without_idea')):
        E = EV[tag] = {}
        for k, l in {'good': GOOD, 'middle': 1-GOOD-POOR, 'poor': POOR}.items():
            c = float(raw@l); a = case(odds=raw*l/c, me=me*l[2]/c); E[k] = dict(chance=round(c, 3), by_case=np.round(l, 2).tolist(), start=[round(float(x)*DAY, 2) for x in a['start']], fair=round(float(a['fair'])*DAY, 2), odds=np.round(raw*l/c, 3).tolist())
        m, p = E['middle'], E['poor']; E['lose'] = [round((m['chance']*a+p['chance']*b)/(m['chance']+p['chance']), 2) for a, b in zip(m['start'], p['start'])]; print(tag, E)
    (PATH.P/'reruns.json').write_text(json.dumps(dict(rows=out, event=EV), indent=1)+'\n')
big_stack(main)
