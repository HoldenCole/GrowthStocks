"""Reruns the whole NTLA model with one input changed at a time and writes data/processed/reruns.json, which the rNPV tab shows (section F).
Works in a temporary copy, so the real workbook is never touched. Usage: python3 companies/NTLA/sensitivity.py, then rebuild NTLA."""
import json, os, shutil, subprocess, sys, tempfile
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; OUT = Path(__file__).parent/'data/processed/reruns.json'; C3 = ('Bear', 'Base', 'Bull')
allc = lambda v: {c: v for c in C3}
W = {'Bear': [0, .004, .025, .05, .07]+[.08]*6, 'Base': [0, .012, .07, .145, .205]+[.24]*6, 'Bull': [0, .025, .13, .27, .36]+[.40]*6}; O = {'Bear': [0, .0004, .0015, .003, .004]+[.005]*6, 'Base': [0, .001, .005, .011, .015]+[.018]*6, 'Bull': [0, .002, .010, .022, .030]+[.035]*6}
late = lambda S: {c: [1, 0]+[v[i-1]/v[i] for i in range(2, 11)] for c, v in S.items()}
U = {'Bear': [36, 135, 100, 60, 38, 26, 20, 16, 14, 12, 10], 'Base': [36, 140, 130, 112, 95, 80, 68, 60, 54, 50, 48], 'Bull': [36, 148, 155, 158, 155, 148, 138, 128, 120, 114, 110]}
up = lambda f: allc([1, 1]+[f]*9)
TESTS = [('now', 'Model as it stands', {}), ('win_up', 'Lonvo-z: 50% more patients from 2028, same sales team, all cases', {'lz_win': up(1.5), 'lz_od': up(1.5)}), ('win_dn', 'Lonvo-z: half the patients from 2028, all cases', {'lz_win': up(.5), 'lz_od': up(.5)}), ('late', 'Lonvo-z: launch one year late, costs unchanged', {'lz_win': late(W), 'lz_od': late(O)}),
    ('bhem', 'Lonvo-z: bear case sells at the Hemgenix pace (about four times my bear), other cases unchanged', {'lz_win': {'Bear': [1, 1]+[4]*9, 'Base': [1]*11, 'Bull': [1]*11}, 'lz_od': {'Bear': [1, 1]+[4]*9, 'Base': [1]*11, 'Bull': [1]*11}}), ('p_lo', 'Lonvo-z: net price 1.4m in every case', {'lz_price': 1.4}), ('p_hi', 'Lonvo-z: net price 2.8m in every case', {'lz_price': 2.8}), ('ok', 'Lonvo-z: approved for certain', {'lz_p': 1}), ('crl', 'Lonvo-z: turned down for good', {'lz_p': .0001}),
    ('nx0', 'Nex-z: heart trial fails for certain', {'cm_p2': .0001, 'cm_force': [0, 1, 1]}), ('nx1', 'Nex-z: heart trial wins and is approved for certain', {'cm_p1': 1, 'cm_p2': 1, 'cm_p3': 1}), ('pn1', 'Nex-z: nerve trial wins and is approved for certain', {'pn_p1': 1, 'pn_p2': 1, 'pn_p3': 1}), ('nxb', 'Nex-z: heart trial at the 55% industry success rate', {'cm_p2': .552}), ('nx_px', 'Nex-z: net price 40% higher in every case (0.63m, 0.91m, 1.26m)', {'nx_price': [630, 910, 1260]}), ('lic', 'Second patent licence costs 8% of sales in every case', {'roy2': .08}),
    ('rd', 'Research not tied to a drug never below 110 a year in base', {'urd_d': {'Bear': [1]*11, 'Bull': [1]*11, 'Base': [max(1, 110/x) if i else 1 for i, x in enumerate(U['Base'])]}}), ('cut', 'Research, overhead and stock comp 25% lower from 2028, all cases', {k: up(.75) for k in ('urd_d', 'gna_d', 'sbc_pct')}), ('nol', 'Tax losses can offset 80% of profit, the legal limit (I use 60%)', {'nol_lim': .8}), ('plat0', 'Nothing for the early platform', {'plat': 0})]
if __name__ == '__main__':
    res = []
    with tempfile.TemporaryDirectory() as t:
        t = Path(t); shutil.copytree(ROOT/'shared', t/'shared'); shutil.copytree(ROOT/'companies/NTLA', t/'companies/NTLA')
        for k, lab, ch in TESTS:
            r = subprocess.run([sys.executable, 'shared/scripts/build.py', 'NTLA', '--no-memo'], cwd=t, env={**os.environ, 'NTLA_TEST': json.dumps(ch)}, capture_output=True, text=True)
            try: V = json.loads((t/'companies/NTLA/data/processed/results.json').read_text())
            except Exception: sys.exit(r.stdout[-2000:]+r.stderr[-2000:])
            v = [V['V']['val'][c] for c in C3]; res.append([k, lab, v]); print(f'{k:7s}', [round(x, 2) for x in v], round(.35*v[0]+.45*v[1]+.2*v[2], 2), '' if 'errors 0' in r.stdout and 'FAILED' not in r.stdout else r.stdout[:600], flush=True)
    OUT.write_text(json.dumps(res, indent=1))
