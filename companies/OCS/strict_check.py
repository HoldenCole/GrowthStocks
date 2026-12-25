"""Strict value for OCS: inputs that nothing ties together are drawn apart, each with the same case odds (55/30/15). Same rule as shared/strict/README.md. Writes strict.json.
Usage: python3 strict_check.py [--tests]"""
import copy, itertools, json, sys
from pathlib import Path
import independent_check as C, inputs as I
GROUPS = {'evidence': (['bf', 'q1'], []), 'patients, launch and costs': (['cases', 'reach', 'take', 'xus', 'y1', 'cg', 'disc'], ['ramp', 'rd_w', 'ga_w', 'se_w', 'plan']), 'price': (['px0', 'pg'], []), 'wider use': (['q_x', 'extp'], ['ramx']), 'patents': (['q_pat'], []), 'buyers': (['q_to', 'bp', 'wk', 'x_m'], []), 'dry eye': (['l_pk', 'l_p2'], [])}
PR = I.SCAL['prob']; N = C.CASES
def run(groups):
    used = {k for g in groups.values() for k in g[0]+g[1]}; miss = [k for k, v in I.SCAL.items() if len(set(v)) > 1 and k not in used and k != 'prob']+[k for k, v in I.SERIES.items() if isinstance(v, dict) and k not in used and len({tuple(x) for x in v.values()}) > 1]; assert not miss, miss
    out = dict(val=0, lo=0, hi=0, p5=0, P=0, pv=[]); base = {k: [v[1]]*3 for k, v in I.SCAL.items()}
    for mix in itertools.product(range(3), repeat=len(groups)):
        w = 1; sc = dict(base); se = {k: (v['Base'] if isinstance(v, dict) else v) for k, v in I.SERIES.items()}
        for j, (ks, ss) in zip(mix, groups.values()):
            w *= PR[j]
            for k in ks: sc[k] = [I.SCAL[k][j]]*3
            for k in ss: se[k] = I.SERIES[k][N[j]]
        o = C.case('Base', se, sc); out['val'] += w*o['val']; out['p5'] += w*o['p5']; out['P'] += w*o['P']; out['lo'] += w*C.case('Base', se, sc, w2=.02)['val']; out['hi'] += w*C.case('Base', se, sc, w2=-.02)['val']; out['pv'].append((o['val'], w))
    F = I.FRONT; pf = F['rev']*F['margin']*F['mult']/F['shares']; me = F['odds']; f = lambda v: me*pf/1.11**12+(1-me)*v; top = min(f(out['hi']), (me*pf/1.11**7+(1-me)*out['p5'])/1.07**((C.dt.date(2031, 12, 31)-C.VAL).days/365.25)); mid = min(f(out['val']), top)
    return dict(weighted=round(out['val'], 2), start=[round(min(f(out['lo']), .75*top), 2), round(top, 2)], more=[round(.75*f(out['lo']), 2), round(min(f(out['lo']), .75*top), 2)]), out, mid
def after_win():
    """The strict range on the day after PIONEER-1 wins. Each mix of inputs is reweighted by how likely it made the win."""
    day = C.DAY; T = C.T; base = {k: [v[1]]*3 for k, v in I.SCAL.items()}; F = I.FRONT; pf = F['rev']*F['margin']*F['mult']/F['shares']; A = {0: 0, .02: 0, -.02: 0}; W = P5 = 0
    for mix in itertools.product(range(3), repeat=len(GROUPS)):
        w = 1; sc = dict(base); se = {k: (v['Base'] if isinstance(v, dict) else v) for k, v in I.SERIES.items()}
        for j, (ks, ss) in zip(mix, GROUPS.values()):
            w *= PR[j]
            for k in ks: sc[k] = [I.SCAL[k][j]]*3
            for k in ss: se[k] = I.SERIES[k][N[j]]
        w *= C.case('Base', se, sc)['p1']; W += w; P5 += w*C.case('Base', se, sc, P1=1)['p5']
        for d in A: A[d] += w*C.case('Base', se, sc, w2=d, P1=1)['val']
    me = C.after('Pw')['odds']; f = lambda d: (1-me)*A[d]/W*(1.11+d)**T(*day)+me*pf/1.11**(T(2038)-T(*day)); top = min(f(-.02), ((1-me)*P5/W+me*pf/1.11**7)/1.07**(T(2031)-T(*day))); return dict(low=min(f(.02), .75*top), mid=min(f(0), top), top=top)
if __name__ == '__main__':
    for n, v in zip(N, C.allc()): print(n, round(v, 3))
    one = {'all': ([k for g in GROUPS.values() for k in g[0]], [k for g in GROUPS.values() for k in g[1]])}; chk = run(one)[0]; assert abs(chk['weighted']-round(C.allc()[3], 2)) < .011, chk
    r, o, mid = run(GROUPS); print('tied', chk, '\nstrict', r, 'approval', round(o['P'], 3), 'middle', round(mid, 2))
    if '--tests' in sys.argv:
        g = copy.deepcopy(GROUPS)
        for a, b in (('patients, launch and costs', 'price'), ('evidence', 'buyers'), ('patients, launch and costs', 'buyers'), ('evidence', 'patients, launch and costs')): h = {k: v for k, v in g.items() if k not in (a, b)}; h[a+' + '+b] = (g[a][0]+g[b][0], g[a][1]+g[b][1]); print('tie', a, '+', b, run(h)[0])
        raise SystemExit
    a = after_win(); print('strict, after a win', a); Path(__file__).parent.joinpath('data/processed/strict_after.json').write_text(json.dumps(a))
    r['why'] = 'Trial odds, patients reached, price, wider use, patents, buyers and the dry eye drug are drawn apart. Patients and running costs stay tied, because a bigger launch costs more.'
    Path(__file__).parent.joinpath('strict.json').write_text(json.dumps(r, indent=1))
