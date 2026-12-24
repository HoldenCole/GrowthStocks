"""Reruns the whole CRSP model with one input changed at a time and writes data/processed/reruns.json, which the rNPV tab shows (section H).
Works in a temporary copy, so the real workbook is never touched. Usage: python3 companies/CRSP/sensitivity.py, then rebuild CRSP."""
import json, os, shutil, subprocess, sys, tempfile
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; OUT = Path(__file__).parent/'data/processed/reruns.json'; C3 = ('Bear', 'Base', 'Bull')
sys.path.insert(0, str(Path(__file__).parent)); import model
one = [1.0]*11
def allc(v): return {c: v for c in C3}
def base_rate_odds():
    st = {k: v for k, _, _, _, v, *_ in model.prog_scalars()}; o = {}; near2 = {'c310', 'fxi', 'zon'}      # Phase 2 rate where the drug is in or near Phase 2
    f = lambda v: v if isinstance(v, list) else [v]*3
    for k, (r1, r2, _) in model.BR.items(): o[k+'_p1'] = [min(1, (r2 if k in near2 else r1)/(a*b)) for a, b in zip(f(st[k+'_p2']), f(st[k+'_p3']))]
    return o
flat_px = [1, 1]+[1.02**-i for i in range(1, 10)]; b0 = [455, 540, 640, 740, 830, 900, 950, 980, 990, 980, 950]
TESTS = [('now', 'Model as it stands', {}), ('vol_up', 'Casgevy: 50% more patients from 2028, same fixed cost, all cases', {'cg_init': allc([1, 1]+[1.5]*9)}),
    ('vol_flat', 'Casgevy: base patient starts stay at 450 a year', {'cg_init': {'Bear': one, 'Bull': one, 'Base': [450/x for x in b0]}}), ('px_flat', 'Casgevy: price never rises (base and bull)', {'cg_px': {'Bear': one, 'Base': flat_px, 'Bull': flat_px}}),
    ('var55', 'Casgevy: 55% variable cost in every case (the raw fit), fixed cost 8% lower', {'cg_var': .55, 'cg_fix': allc([.92]*11)}), ('var32', 'Casgevy: 32% variable cost in base and bear', {'cg_var': [.32, .32, .33]}),
    ('odds', 'Every drug at the industry success rate nearest its stage', base_rate_odds()), ('swap', 'Casgevy: royalty instead of 40% share from 2029, every case', {'cg_oy': 2029}),
    ('plat0', 'Nothing for the early platform', {'plat': 0}), ('plat600', 'Early platform worth 600 in base', {'plat': [50, 600, 900]}), ('c310', 'CTX310: old design (one-year endpoint, 240 of cost, 2032)', {'c310_p3c': [220, 240, 300], 'c310_launch': [2033, 2032, 2031]}),
    ('rd', 'Research not tied to a programme never cut below 150 in base', {'urd_d': {'Bear': one, 'Bull': one, 'Base': [max(1, 150/x) for x in [150, 150, 148, 138, 122, 105, 90, 78, 70, 64, 60]]}})]
if __name__ == '__main__':
    res = []
    with tempfile.TemporaryDirectory() as t:
        t = Path(t); shutil.copytree(ROOT/'shared', t/'shared'); shutil.copytree(ROOT/'companies/CRSP', t/'companies/CRSP')
        for k, lab, ch in TESTS:
            r = subprocess.run([sys.executable, 'shared/scripts/build.py', 'CRSP', '--no-memo'], cwd=t, env={**os.environ, 'CRSP_TEST': json.dumps(ch)}, capture_output=True, text=True)
            try: V = json.loads((t/'companies/CRSP/data/processed/results.json').read_text())
            except Exception: sys.exit(r.stdout[-2000:]+r.stderr[-2000:])
            if r.returncode: print('exit', r.returncode, r.stdout[-600:], r.stderr[-600:])
            v = [V['V']['val'][c] for c in C3]; res.append([k, lab, v]); print(f'{k:9s}', [round(x, 2) for x in v], round(.35*v[0]+.45*v[1]+.2*v[2], 2))
    OUT.write_text(json.dumps(res, indent=1))
