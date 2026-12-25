"""Strict value for FDMT: inputs that nothing ties together are drawn apart, each with the same case odds. Same rule as shared/strict/README.md. Writes strict.json.
Usage: python3 strict_check.py [--tests]"""
import copy, itertools, json, sys
from pathlib import Path
import independent_check as C, inputs as I
GROUPS = {'trial and approval': (['mu', 'saf', 'q1'], []), 'patients, launch and costs': (['new', 'open', 'cls', 'shr', 'eye', 'conv', 'minc', 'disc', 'r1'], ['ramp', 'rd_w', 'ga_w', 'se_w']), 'price': (['px0', 'pg', 'cg'], []), 'diabetic eyes': (['q_d', 'dpk'], ['ramd']), 'partners': (['xu', 'oty'], ['ms']), 'buyers and market': (['q_to', 'x_m', 'pw'], []), 'lung': (['lu'], [])}
PR = I.SCAL['prob']; APPR = [sum((a/sum(I.LISTN['Retina'])+b/sum(I.LISTN['Gene']))/2 for a, b in [z]) for z in zip(I.LISTN['Retina'], I.LISTN['Gene'])]; N = C.CASES; LOW = 3.0   # no board sells shares after a win below this price; it stays without the money
SALES = 'all sales inputs as one draw'   # the reviewer's version: one draw for what the launch record measures, at the record's own shares, because approval is drawn apart
def mixes(groups):
    base = {k: [v[1]]*3 for k, v in I.SCAL.items()}
    for mix in itertools.product(range(3), repeat=len(groups)):
        w = 1; sc = dict(base); se = {k: (v['Base'] if isinstance(v, dict) else v) for k, v in I.SERIES.items()}
        for j, (nm, (ks, ss)) in zip(mix, groups.items()):
            w *= (APPR if nm == SALES else PR)[j]
            for k in ks: sc[k] = [I.SCAL[k][j]]*3
            for k in ss: se[k] = I.SERIES[k][N[j]]
        if sc['r1'][0] and C.case('Base', se, sc)['PR1'] < LOW: sc['r1'] = [0]*3
        yield w, se, sc
def run(groups):
    used = {k for g in groups.values() for k in g[0]+g[1]}; miss = [k for k, v in I.SCAL.items() if len(set(v)) > 1 and k not in used and k != 'prob']+[k for k, v in I.SERIES.items() if isinstance(v, dict) and k not in used and len({tuple(x) for x in v.values()}) > 1]; assert not miss, miss
    A = dict(val=0, lo=0, hi=0, p5=0, P=0, p1=0, w1=0, w1lo=0, w1hi=0, w1p5=0)
    for w, se, sc in mixes(groups):
        o = C.case('Base', se, sc); lo, hi = C.case('Base', se, sc, w2=.02), C.case('Base', se, sc, w2=-.02); q = w*o['o_p1']
        for k, v, z in (('val', o['val'], w), ('lo', lo['val'], w), ('hi', hi['val'], w), ('p5', o['p5'], w), ('P', o['P'], w), ('p1', 1, q), ('w1', o['win'], q), ('w1lo', lo['win'], q), ('w1hi', hi['win'], q), ('w1p5', C.case('Base', se, sc, O='w1')['p5'], q)): A[k] += z*v
    top = min(A['hi'], A['p5']/1.07**C.Y5); T = C.T(2027, 6, 16); f = lambda k, d: A[k]/A['p1']*(1.11+d)**T; t2 = min(f('w1hi', -.02), A['w1p5']/A['p1']/1.07**(C.Y5-T))
    r = dict(weighted=round(A['val'], 2), start=[round(min(A['lo'], .75*top), 2), round(top, 2)], more=[round(.75*A['lo'] if .75*A['lo'] < min(A['lo'], .75*top) else .5625*top, 2), round(min(A['lo'], .75*top), 2)])
    return r, A, dict(low=min(f('w1lo', .02), .75*t2), mid=min(f('w1', 0), t2), top=t2)
if __name__ == '__main__':
    one = {'all': ([k for g in GROUPS.values() for k in g[0]], [k for g in GROUPS.values() for k in g[1]])}; chk = run(one)[0]; assert abs(chk['weighted']-round(C.allc()[3], 2)) < .011, chk
    r, A, aft = run(GROUPS); print('tied', chk, '\nstrict', r, 'approval', round(A['P'], 3), '\nstrict, after a first win', aft)
    if '--tests' in sys.argv:
        g = copy.deepcopy(GROUPS)
        for a, b in (('patients, launch and costs', 'price'), ('trial and approval', 'patients, launch and costs'), ('patients, launch and costs', 'buyers and market')): h = {k: v for k, v in g.items() if k not in (a, b)}; h[a+' + '+b] = (g[a][0]+g[b][0], g[a][1]+g[b][1]); print('tie', a, '+', b, run(h)[0])
        raise SystemExit
    s4 = [k for k in GROUPS if k in ('patients, launch and costs', 'price', 'diabetic eyes', 'partners')]; h = {k: v for k, v in GROUPS.items() if k not in s4}; h[SALES] = ([x for k in s4 for x in GROUPS[k][0]], [x for k in s4 for x in GROUPS[k][1]]); t = run(h)[0]; aft['tied'] = t; print('reviewer version', t)
    H = Path(__file__).parent; (H/'data/processed/strict_after.json').write_text(json.dumps(aft))
    r['why'] = 'The trial result, patients reached, price, diabetic eyes, partners, buyers and the lung drug are drawn apart. Patients and running costs stay tied, because a bigger launch costs more.'
    (H/'strict.json').write_text(json.dumps(r, indent=1))
