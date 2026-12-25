"""The stricter test for PYC (see shared/strict/README.md). Inputs that nothing ties together are drawn apart, each with the odds of the three cases.
Run after independent_check.py. Stops if it cannot first reproduce the published values and ranges. Writes strict.json."""
import datetime as dt, importlib.util, itertools, json, sys
from pathlib import Path
sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent; _s = importlib.util.spec_from_file_location('pyc_twin', HERE/'independent_check.py'); T = importlib.util.module_from_spec(_s); _s.loader.exec_module(T); I = T.I
TIES = {'trial': (['pg', 'pm1', 'g2g', 'g2m', 'g2b', 'g3', 'g4', 'conf', 'RY', 'L', 'q2', 'q3'], ['kd', 'rs', 'ga']), 'pool': (['pool', 'poolx'], []), 'share': (['pen', 'shr', 'ramp', 'fix', 'cog', 'peu', 'rx'], []), 'price': (['pus', 'px_x', 'roy'], []),
        'deal': (['pay', 'st3', 'xm', 'lic', 'licf', 'wk', 'mil', 'disc'], []), 'fail': (['q_ret', 'cl', 'wd'], ['od']), 'small': ([k for k in I.SCAL if k[:3] in ('rp_', 'ad_', 'pm_')]+['sm_c'], ['rp', 'ad', 'pm'])}
PR = I.SCAL['prob']; MIX = list(itertools.product(range(3), repeat=len(TIES)))
def inputs(mix):
    sc, se = {'ex': 2046}, {}
    for j, (ks, ss) in zip(mix, TIES.values()): sc.update({k: I.SCAL[k][j] for k in ks}); se.update({k: I.SERIES[k][I.CASES[j]] for k in ss})
    return sc, se
def strict(day, odds, force=None, like=None):
    """Ranges with the inputs drawn apart. like: chance of the first result in each trial case, to update the odds of that one draw."""
    q = [a*b for a, b in zip(PR, like)] if like else PR; q = [x/sum(q) for x in q]; g = 1.11**T.days(day); yrs = T.days(dt.date(2031, 6, 30))-T.days(day); v = [0, 0, 0]; p5 = 0; tot = 0
    for mix in MIX:
        w = q[mix[0]]
        for j in mix[1:]: w *= PR[j]
        sc, se = inputs(mix); tot += w
        for i, z in enumerate(I.ZONE):
            o = T.run('Base', sc, se, z=z, force=force); v[i] += w*o['val']*g
            if i == 0: p5 += w*o['p5']
    pv = T.PX10/1.11**I.FRONT['years']*g; f = [(1-odds)*x+odds*pv for x in v]; p5raw = p5; p5 = (1-odds)*p5+odds*pv*1.11**yrs; top = min(f[2], p5/1.07**yrs); low = min(f[1], top*.75); assert abs(tot-1) < 1e-9
    p0 = p5raw/1.07**yrs; t0 = min(v[2], p0); l0 = min(v[1], t0*.75)     # the same without the big idea
    return dict(weighted=v[0], start=[low, top], more=[min(f[1]*.75, low), low], start_no_idea=[l0, t0])
if __name__ == '__main__':
    r = json.loads((HERE/'data/processed/results.json').read_text()); now = T.zone(PR, I.FRONT['odds'], I.T0)
    for a, b, k in [(T.run(c)['val'], r['V']['val'][c], c) for c in I.CASES]+[(now['low'], r['zone']['start'][0], 'start low'), (now['top'], r['zone']['start'][2], 'start top'), (now['more_lo'], r['zone']['more'][0], 'more low')]:
        if abs(a-b) > .005: sys.exit(f'STOP: {k} is {a:.4f} here and {b:.4f} in the workbook')
    A = json.loads((HERE/'data/processed/reruns.json').read_text())['after']; pr = I.SCAL['prob']; lk = lambda k: [T.case_w(j, k)/pr[j] for j in range(3)]; o = strict(I.T0, I.FRONT['odds']); g = strict(I.T1, A['good']['odds'], 'good', lk('good'))
    g2 = strict(I.T2, A['pass2']['odds'], 'pass2', lk('pass2')); n = lambda x: f"A${x:.2f}"
    o.update(why=f"I draw seven things apart: trial odds, patients, share, price, deal prices, what the board does after a failure, and the small drugs. The event I wait for, good 12-month data at the end of 2027, would lift the top of the strict range to {n(g2['start'][1])}, or {n(g2['start_no_idea'][1])} without the big idea. Good first data in early 2027 would lift it to {n(g['start'][1])}, or {n(g['start_no_idea'][1])} without it.", after_good=g, after_pass2=g2)
    p, f = A['pass2'], A['fail2']
    (HERE/'event.json').write_text(json.dumps(dict(what='The 12-month kidney-size data for PYC-003', when="expected in the fourth quarter of 2027, by the company's date", by='2027-12-31', chance=round(p['chance'], 2), win=[round(p['low'], 2), round(p['top'], 2)], lose=[round(f['low'], 2), round(f['top'], 2)])))
    (HERE/'strict.json').write_text(json.dumps(o, indent=1)); print(json.dumps(o, indent=1))
