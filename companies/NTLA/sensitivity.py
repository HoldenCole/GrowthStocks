"""Checks the reruns: rebuilds the whole NTLA workbook with one input changed and compares it with independent_check.py, case by case.
Both use average prices and trial odds here. Works in a temporary copy and writes nothing. Usage: python3 companies/NTLA/sensitivity.py (about two minutes)."""
import json, os, shutil, subprocess, sys, tempfile
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(Path(__file__).parent))
import independent_check as ic
up = lambda f: {c: [1, 1]+[f]*9 for c in ic.Cs}
TESTS = [('unchanged', {'min_tax': .5}, {}), ('50% more lonvo-z patients', {}, {'lz_win': up(1.5), 'lz_od': up(1.5)}), ('one year late', {}, {'lz_win': ic.late('lz_win'), 'lz_od': ic.late('lz_od')}), ('net price 1.4m', {'lz_price': 1.4, 'lz_cog': .12}, {}), ('lonvo-z turned down', {'lz_p': .0001}, {}),
         ('heart trial wins', {'cm_p1': 1, 'cm_p2': 1, 'cm_p3': 1}, {}), ('second licence 6%', {'roy2': .06}, {}), ('tax losses 60%', {'nol_lim': .6}, {}), ('company costs 25% lower', {}, {k: up(.75) for k in ('urd_d', 'gna_d', 'sbc_pct')})]
if __name__ == '__main__':
    bad = 0
    with tempfile.TemporaryDirectory() as t:
        t = Path(t); shutil.copytree(ROOT/'shared', t/'shared'); shutil.copytree(ROOT/'companies/NTLA', t/'companies/NTLA')
        for lab, sc, mul in TESTS:
            r = subprocess.run([sys.executable, 'shared/scripts/build.py', 'NTLA', '--no-memo'], cwd=t, env={**os.environ, 'NTLA_TEST': json.dumps({**sc, **mul})}, capture_output=True, text=True)
            if 'formula errors 0' not in r.stdout: sys.exit(r.stdout[-2000:]+r.stderr[-2000:])
            V = json.loads((t/'companies/NTLA/data/processed/results.json').read_text())['V']['val']; ic.setser(mul); ic.OV.clear(); ic.OV.update(sc); I = [ic.run(n)['v'] for n in ic.Cs]; ic.OV.clear(); ic.setser({})
            d = max(abs(V[n]-i) for n, i in zip(ic.Cs, I)); bad += d > .01; print(f'{lab:28s} workbook', [round(V[n], 3) for n in ic.Cs], 'second calculation', [round(x, 3) for x in I], 'ok' if d <= .01 else 'DIFFERENT', flush=True)
    print('differences:', bad)
