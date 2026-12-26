"""Reruns every formula of the IPX model with one change at a time, the share price path solved again each time, and writes data/processed/reruns.json for the WhatIf tab.
Uses shared/strict/evaluator.py through path.py; nothing in shared/ is changed. Run it, then rebuild."""
import sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict')]
from evaluator import *
sys.path.insert(0, str(Path(__file__).resolve().parent)); import path as PATH
def main():
    s = PATH.Book('IPX'); c3 = np.arange(3); s.run(*s.pick({}, c3), 3); gap = np.abs(s.value('val')-s.published).max(); print('gap to published', gap); assert gap < .02
    G = {k: s.m.wb['Inputs'][v.split('!')[1].replace('$', '')].value for k, v in s.meta['G'].items() if k in ('zl', 'zh', 'zr', 'mos')}; fr = s.pub['frontier']; me, pv = fr['me'], fr['pv']
    HOLD = ('exit_s5', 'exit_s10')      # a line that sets a multiple keeps it; in all others the multiples follow the project formula
    def case(ch, odds=None, big=None):
        sc, sr = s.pick({}, c3); sc = {k: v.copy() for k, v in sc.items()}; sr = {k: np.array(v, float) for k, v in sr.items()}; b = me if big is None else big
        for k, f in ch.items(): d = sc if k in sc else sr; d[k] = np.asarray(f(d[k].copy()) if callable(f) else np.broadcast_to(np.asarray(f, float), d[k].shape), float)
        z, g = PATH.solve(s, sc, sr, 1e-4, any(k in ch for k in HOLD))
        with np.errstate(**QUIET):
            v = np.array(s.value('val')); net = s.row('cash', 5)-s.row('debt', 5)+s.row('v_ti', 1); at = lambda x: np.maximum(.01, (x*s.value('e5')+net)/s.row('sh', 5)); y = float(s.value('y5')[0]); w = sc['wacc']; V = [v+sc['w_exit']*(at(x)-at(1))/(1+w)**y for x in (G['zl'], 1, G['zh'])]
        q = s.odds if odds is None else np.array(odds, float); w1 = s.scalars['wacc'][1]; fair = [b*pv+(1-b)*float(x@q) for x in V]; cap = (b*pv*(1+w1)**y+(1-b)*float(at(1)@q))/(1+G['zr'])**y; top = min(fair[2], cap); low = min(fair[0], top*(1-G['mos']))
        lab = 'Start buying or better' if s.price <= top+.005 else 'Watch' if s.price <= 1.25*top else 'Avoid'
        return dict(cases=[round(float(x), 2) for x in v], weighted=round(float(v@q), 2), start=[round(low, 2), round(top, 2)], signal=lab, rev31=[round(float(x)) for x in s.row('rev', 5)], raised=[round(float(x)) for x in s.row('v_rai', 1)], p5=[round(float(x), 2) for x in s.value('p5')], gap=round(float(g), 6))
    Y = lambda *a: np.array([[np.nan]*3]+[[x]*3 for x in a]); al = lambda f: (lambda v: np.where(np.isnan(v), v, f(v))); mul = lambda k: al(lambda v: v*k); mulf = lambda k: (lambda v: v*k); T0 = ('p_pow', 'p_mill', 'p_part')
    FULL = float(813*s.scalars['ti_pct'][1]/s.row('v_ti', 1)[1])                       # the study's whole value, as a share of the value without the yttrium spike
    plan = dict(t_sold=Y(10, 200, 1100, 2500, 6000, 10000, 11000, 12000, 13000, 14000), add=Y(400, 1600, 3000, 4000, 2000, 1000, 1000, 1000, 1000, 0), cf=Y(*[1.]*10), over=1., grant=Y(12, 14, 7.7, *[0]*7), army=Y(1.2, 2.3, 2.7, 2.6, 2.3, 1.9, 1.4, .9, 0, 0), paid=Y(4.4, 4.3, *[0]*8), ti_pct=FULL, w_exit=.5, w_cust=.5, tg=.03, ronic=.15)
    brok = dict(t_sold=lambda v: v*(np.array([[np.nan]*3]+[[x]*3 for x in (23.1, 84, 125.5, 207, 543, 650, 760, 870, 970, 1070)])/BASE), add=Y(800, 600, 600, 2200, 900, 900, 900, 900, 900, 900)) ; s.run(*s.pick({}, c3), 3); BASE = np.array([[np.nan]*3]+[s.row('rev', y) for y in range(1, 11)]); one = (0, 0, 1)
    TT = [('now', 'Model as it stands', {}), ('nobig', 'The same without the big idea', {}, None, 0.), ('bear1', 'Bear case certain', {}, (1, 0, 0), 0.), ('base1', 'Base case certain', {}, (0, 1, 0), 0.), ('bull1', 'Bull case certain', {}, one, 0.), ('bullx', 'Bull case certain and buyers pay half more in FY31', dict(exit_s5=mul(1.5)), one, 0.),
      ('o1', 'Odds from makers of metal and parts only: 55%, 40% and 5%', {}, (.55, .40, .05)), ('o2', 'Odds with all printer makers: 52%, 31% and 17%', {}, (.52, .31, .17)), ('o4', 'Odds of my first draft: 50%, 37% and 13%', {}, (.50, .37, .13)), ('o3', 'Kinder odds: 30%, 40% and 30%', {}, (.3, .4, .3)),
      ('t2', 'Twice the tonnes sold, every case, same plants', dict(t_sold=mul(2))), ('t2c', 'Twice the tonnes sold and twice the plants, every case', dict(t_sold=mul(2), add=mul(2))), ('pp', 'Part prices half more, every case', dict(p_part=mul(1.5))), ('p0', 'All prices a fifth lower, every case', {k: mul(.8) for k in T0}), ('p1', 'All prices a fifth higher, every case', {k: mul(1.2) for k in T0}),
      ('cf', 'Plant costs what the company forecasts, every case', dict(cf=al(lambda v: v*0+1), over=1.)), ('oh', 'Head office and research a quarter lower from FY28', dict(sga_f=lambda v: np.vstack([v[:2], v[2:]*.75]), rnd_f=lambda v: np.vstack([v[:2], v[2:]*.75]))), ('gr', 'No more refunds', dict(grant=al(lambda v: v*0))), ('idiq', 'The Army spends the whole 99M ceiling by FY31 and 30% of it is income', dict(army=Y(2.4, 6, 6.6, 6.6, 6, *[0]*5))),
      ('ti0', 'Titan is worth nothing', dict(ti_pct=0.)), ('tia', 'Titan sells at the best share of my list, 22%, every case', dict(ti_pct=.22)), ('tiy', "Titan at my shares, but of the study's full value, yttrium included", dict(ti_pct=mulf(FULL))), ('tiq', "Titan fetches 60% of the study's full value, certain, every case", dict(ti_pct=.6*FULL)), ('tiz', "Titan fetches the study's full value, certain, every case", dict(ti_pct=FULL)),
      ('w0', 'No share sale in 2027: the window is shut', dict(eq_raise=al(lambda v: v*0))), ('w1', 'The 2027 share sale is certain, US$35.6M', dict(eq_raise=mul(1/.7))), ('s1', 'A stop always comes at the end of 2027', dict(p_early=1.)), ('s0', 'A stop always comes in June 2029', dict(p_early=0.)), ('am', 'The Army order brings no income', dict(army=al(lambda v: v*0))),
      ('r10', 'Discount rate 10%', dict(wacc=.10)), ('r14', 'Discount rate 14%', dict(wacc=.14)), ('xl', 'Buyers in FY31 pay a quarter less', dict(exit_s5=mul(.75))), ('xh', 'Buyers in FY31 pay half more', dict(exit_s5=mul(1.5))), ('x10', 'Buyers in FY31 pay ten times sales, base and bull', dict(exit_s5=np.array([1., 10, 10]))), ('peers', 'My own peers in place of the formula: 5.0 and 6.0 times sales', dict(exit_s5=np.array([1., 5., 6.]), exit_s10=np.array([.8, 2., 3.3]))), ('noind', 'The formula without the industry ratio', dict(exit_s5=lambda v: v/PATH.RATIO**(1/3), exit_s10=lambda v: v/PATH.RATIO**(1/3))), ('q_lo', 'Lower quarter of past buyers: 0.61 times the multiples', dict(exit_s5=mul(.61), exit_s10=mul(.61))), ('q_hi', 'Upper quarter of past buyers: 1.63 times', dict(exit_s5=mul(1.63), exit_s10=mul(1.63))), ('px1', 'New shares are always sold at 85% of today\'s price, every case', 'px'),
      ('brok', 'Broker sales come true (US$84M in FY28, US$543M in FY31), bull costs, certain', brok, one, 0.), ('plan', 'The company\'s aims come true, certain: 1,400 t in 2028, 10,000 t of parts and Titan at the study\'s value', plan, one, 0.)]
    out = []
    for k, l, ch, *o in TT:
        od = o[0] if o else None; big = o[1] if len(o) > 1 else None
        if ch == 'px':
            keep = PATH.solve; PATH.solve = lambda s_, sc, sr, *_: (sr.update(px_index=np.vstack([np.ones((1, 3)), .85*np.ones((10, 3))])), sc.update({a: np.array(b, float) for a, b in sc.items()}), s_.run(sc, sr, 3), (0, 0.))[-1]; r = case({}, od, big); PATH.solve = keep
        else: r = case(ch, od, big)
        out.append(dict(key=k, label=l, **r)); print(f"{k:6s} {r['cases']} w {r['weighted']} start {r['start']} {r['signal'][:5]} rev31 {r['rev31']} raised {r['raised']} p5 {r['p5']} gap {r['gap']}")
    now = out[0]; z = s.pub['zone']['start']; print('published', z[:3]); assert abs(now['start'][1]-z[2]) < .03 and abs(now['start'][0]-z[0]) < .03
    rest = s.odds[:2]/s.odds[:2].sum(); f = lambda ch, b: case(ch, (*(rest*(1-b)), b))['signal']; OK = ('Watch', 'Start buying or better')
    bw = next((round(float(b), 2) for b in np.arange(.11, 1.001, .01) if f({}, b) in OK), None); bs = next((round(float(b), 2) for b in np.arange(.11, 1.001, .01) if f({}, b) == OK[1]), None); print('bull odds: Watch', bw, 'Start', bs)
    ms = lambda ok: next((round(float(x), 1) for x in np.arange(1, 25, .5) if case(dict(exit_s5=lambda v: np.array([v[0], v[1]*x, v[2]*x])))['signal'] in ok), None); mw, m2 = ms(OK), ms(OK[1:]); print('multiples x: Watch', mw, 'Start', m2)
    l = np.array((.01, .08, .40)); o = s.odds*l; c = float(o.sum()); w, x = o/c, (s.odds-o)/(1-c); a, b = case({}, w), case({}, x); EV = dict(chance=round(c, 3), win_odds=[round(float(i), 3) for i in w], lose_odds=[round(float(i), 3) for i in x], win=a['start'], lose=b['start'], win_w=a['weighted'], lose_w=b['weighted'], win_signal=a['signal'], lose_signal=b['signal']); print('bulk Army order', EV)
    (R/'companies/IPX/data/processed/reruns.json').write_text(json.dumps(dict(rows=out, bull_watch=bw, bull_start=bs, mult_watch=mw, mult_start=m2, bulk=EV), indent=1))
if __name__ == '__main__': big_stack(main)
