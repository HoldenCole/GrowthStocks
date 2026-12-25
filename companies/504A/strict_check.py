"""Strict value for 504A: inputs that nothing ties together are drawn apart, each with the same case odds (35/45/20). Same rule as shared/strict/README.md. Writes strict.json and data/processed/strict_after.json.
Usage: python3 strict_check.py [--tests]"""
import itertools, json, sys
from pathlib import Path
import independent_check as C, inputs as I
GROUPS = {'evidence': ['p_t', 'a_jp', 'a_eu', 'a_us'],
 'patients, launch and costs': ['pt_jp', 'pt_eu', 'pt_us', 'late', 'rd', 'ga', 'plant', 'us_fx', 'eu_fx', 'capex_core_d', 'grant', 'staff_d', 'fixg', 'f28', 'wu_c', 'minc', 'd2', 'pre', 'cg_v', 'yld', 'inf'],
 'price': ['px_jp', 'px_eu', 'px_us', 'pt_jp_g', 'pt_eu_g', 'pt_us_g', 'dec'], 'partners': ['k_jp', 'k_eu', 'k_us', 'up_jp', 'm_jp', 'm_eu', 'm_us'], 'buyers': ['q_to'], 'ICES13': ['s13_p', 's13_v']}
S, K = C.base(); PR = K['prob']
def rows(groups):
    used = {k for g in groups.values() for k in g}; miss = [k for k, v in K.items() if len(set(v)) > 1 and k not in used and k != 'prob']+[k for k, v in S.items() if k not in used and len({tuple(x) for x in v.values()}) > 1]; assert not miss, miss
    out = []
    for m in itertools.product(range(3), repeat=len(groups)):
        w = 1; mix = {}
        for j, ks in zip(m, groups.values()): w *= PR[j]; mix.update({k: j for k in ks})
        out.append((w, mix))
    return out
def strict(groups):
    L = rows(groups); f = lambda key, d: sum(w*C.case(1, S, K, w=.12+d, mix=mx)[key] for w, mx in L); v = {d: f('val', d) for d in (.02, 0, -.02)}; p5 = f('p5', 0)
    pv = I.BIG/1.12**12; me = I.ODDS; y5 = C.yrs(C.dt.date(2031, 12, 31))*365/365.25; fv = {d: me*pv+(1-me)*x for d, x in v.items()}; top = min(fv[-.02], (me*pv*1.12**y5+(1-me)*p5)/(1+C.ZR)**y5); low = min(fv[.02], top*(1-C.MOS))
    runs = lambda d: [(w, K['p_t'][mx['p_t']], C.case(1, S, K, w=.12+d, mix=mx)) for w, mx in L]
    r5 = lambda a: [round(x, 1) for x in a['start']]
    return dict(weighted=round(v[0], 1), start=[round(low, 1), round(top, 1)], more=[round(fv[.02]*(1-C.MOS), 1), round(low, 1)]), dict(win=r5(C.after(True, runs=runs)), fail=r5(C.after(False, runs=runs)))
if __name__ == '__main__':
    one = {'all': [k for g in GROUPS.values() for k in g]}; chk, a1 = strict(one); R = C.ranges(); assert abs(chk['weighted']-R['w']) < .1 and abs(chk['start'][1]-R['start'][2]) < .1, (chk, R); assert abs(a1['win'][2]-C.after(True)['start'][2]) < .1
    print('tied', chk, a1)
    if '--tests' in sys.argv:
        for a, b in (('patients, launch and costs', 'price'), ('evidence', 'patients, launch and costs'), ('patients, launch and costs', 'partners'), ('patients, launch and costs', 'buyers')): h = {k: v for k, v in GROUPS.items() if k not in (a, b)}; h[a+' + '+b] = GROUPS[a]+GROUPS[b]; print('tie', a, '+', b, *strict(h))
        raise SystemExit
    r, a = strict(GROUPS); print('strict', r, a); Path(__file__).parent.joinpath('data/processed/strict_after.json').write_text(json.dumps(a))
    r['why'] = 'Trial and approval odds, patients with running costs, price, partner terms, the chance of a buyer and ICES13 are drawn apart. Patients and running costs stay tied, because a bigger launch costs more.'
    Path(__file__).parent.joinpath('strict.json').write_text(json.dumps(r, indent=1))
