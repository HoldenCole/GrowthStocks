"""The stricter test for CU6 (see shared/strict/README.md). Inputs that nothing ties together are drawn apart, each with the odds of the three cases.
Run after independent_check.py and build.py. Stops if it cannot first reproduce the published values and ranges. Writes data/processed/strict_check.json for the workbook. Writes strict.json and event.json only if the signal is Watch or closer, and removes them if it is not."""
import datetime as dt, importlib.util, itertools, json, sys
from pathlib import Path
sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent; _s = importlib.util.spec_from_file_location('cu6_twin', HERE/'independent_check.py'); T = importlib.util.module_from_spec(_s); _s.loader.exec_module(T); I = T.I
TIES = {'trial': (['p_amp', 'p_cla', 'a_bo', 'a_am', 'a_cl', 'a_ne', 'L', 'YA', 'ex'], ['tr']), 'share': (['shr', 'ramp', 'xus', 'fix'], ['scan', 'ga']), 'price': (['px1', 'px2', 'pxd'], []), 'cost': (['cog', 'roy', 'leak'], []),
        'deal': (['q', 'lic', 'upf', 'disc'], []), 'treat': (['tr_q', 'tr_u', 'tr_a', 'tr_s', 'tr_L', 'tr_x', 'tr_r'], ['pl']), 'fail': (['q_ret', 'cl', 'wd'], ['od'])}
PR = I.SCAL['prob']; MIX = list(itertools.product(range(3), repeat=len(TIES)))
def inputs(mix):
    sc, se = {}, {}
    for j, (ks, ss) in zip(mix, TIES.values()): sc.update({k: I.SCAL[k][j] for k in ks}); se.update({k: I.SERIES[k][I.CASES[j]] for k in ss})
    return sc, se
def strict(day, force=None, odds=None):
    od = T.od(force) if odds is None else odds; q = [PR[j]*T.like(j, force) for j in range(3)]; q = [x/sum(q) for x in q]; g = 1.11**T.days(day); yrs = T.days(dt.date(2031, 6, 30))-T.days(day); v = [0, 0, 0]; p5 = tot = 0
    for mix in MIX:
        w = q[mix[0]]
        for j in mix[1:]: w *= PR[j]
        sc, se = inputs(mix); tot += w
        for i, z in enumerate(I.ZONE):
            o = T.run('Base', sc, se, z=z, force=force); v[i] += w*o['val']*g
            if i == 0: p5 += w*o['p5']
    assert abs(tot-1) < 1e-9; v = [od*T.IDEA_PV*g+(1-od)*x for x in v]; p5 = od*T.IDEA_PV*g*1.11**yrs+(1-od)*p5; top = min(v[2], p5/1.07**yrs); low = min(v[1], top*.75)
    return dict(weighted=round(v[0], 3), start=[round(low, 3), round(top, 3)], more=[round(min(v[1]*.75, low), 3), round(low, 3)])
if __name__ == '__main__':
    assert set(sum([k for k, _ in TIES.values()], [])) | {k for k, v in I.SCAL.items() if len(set(v)) == 1} | {'prob'} >= set(I.SCAL), 'an input is not drawn'
    if '-p' not in sys.argv:
        r = json.loads((HERE/'data/processed/results.json').read_text()); now = T.zone(PR, I.T0)
        for a, b, k in [(T.run(c)['val'], r['V']['val'][c], c) for c in I.CASES]+[(now['low'], r['zone']['start'][0], 'start low'), (now['top'], r['zone']['start'][2], 'start top'), (now['more_lo'], r['zone']['more'][0], 'more low')]:
            if abs(a-b) > .005: sys.exit(f'STOP: {k} is {a:.4f} here and {b:.4f} in the workbook')
    o = strict(I.T0); af = {k: strict(I.T1, k) for k in ('bo', 'win', 'ne')}; n = lambda x: f'A${x:.2f}'
    o.update(why=f"I draw seven things apart: launch dates with filing costs, share with launch size, price, cost with royalties, deal terms, the treatment, and what the board does after a failure. If both trials pass, the top of the strict range moves to {n(af['bo']['start'][1])}. If at least one passes, it moves to {n(af['win']['start'][1])}.", **{'after_'+k: v for k, v in af.items()})
    o['after_bo_x'] = strict(I.T1, 'bo', odds=0); o['now_x'] = strict(I.T0, odds=0)
    (HERE/'data/processed/strict_check.json').write_text(json.dumps(o, indent=1)); print(json.dumps(o, indent=1))
    a = T.after(); r2 = lambda k: [round(a[k][x], 2) for x in ('low', 'top')]; top = T.zone(PR, I.T0)['top']; watch = T.PRICE <= 1.25*top or T.PRICE <= r2('bo')[1]
    print('top today', round(top, 3), 'top after both', r2('bo')[1], 'price', T.PRICE, 'Watch or closer' if watch else 'Avoid: no strict.json and no event.json')
    if watch:
        (HERE/'strict.json').write_text(json.dumps({k: o[k] for k in ('weighted', 'start', 'more', 'why')}, indent=1))
        (HERE/'event.json').write_text(json.dumps({'what': 'Both Phase 3 trials of the prostate scan (AMPLIFY and CLARIFY) pass. The chance and the first range are for both. If only one passes, or neither, the second range holds on average', 'when': 'both results due in the first half of 2027, by the company', 'by': '2027-09-30', 'chance': round(a['bo']['chance'], 2), 'win': r2('bo'), 'lose': r2('nb')}, indent=1))
    else: [(HERE/f).unlink(missing_ok=True) for f in ('strict.json', 'event.json')]
