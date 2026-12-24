"""Reruns the whole SLX model with one change at a time and writes data/processed/reruns.json, which PlantValue and ReversePlant show.
Works in a temporary copy, so the real workbook is never touched. Usage: python3 companies/SLX/sensitivity.py, then rebuild SLX."""
import json, os, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; OUT = Path(__file__).parent/'data/processed/reruns.json'; C3 = ('Bear', 'Base', 'Bull'); PB = (.35, .45, .20)
MG = dict(pt=1, pf=1, pw=1, yt=2028, yc1=2028, nc1=3, yo1=2031, nr1=4, cap1=1300, gov=127.4, dshare=.7, drate=.06, dten=18, cf=1, fa=.003, avail=1, u_spot=100, u_leg=14.8, sellc=0, cost_lb=30, q_opt=0, pe2=0, pe3=0)   # 88 + 14.8 = 102.8 in 2030 money = 95 today
SW = dict(pe2=1, pe3=1, p_swu=195, cap_swu=650, learn=1, c_swu=50, gap2=1, gap3=2)
TESTS = [('now', 'Model as it stands', {}), ('fail', 'The test fails for certain', dict(pt=0)), ('mg1', 'Management\'s plan works for certain, first plant only', MG), ('mg3', 'Management\'s plan works for certain, plus all 6M SWU', {**MG, **SW}),
    ('works', 'My inputs, but the first plant is certain to be funded and work', dict(pt=1, pf=1, pw=1)), ('fund', 'Funding chance 20 points higher in every case', dict(pf=[.30, .70, 1.0])),
    ('u60', 'Uranium spot US$60 in every case', dict(u_spot=60)), ('u80', 'Uranium spot US$80', dict(u_spot=80)), ('u100', 'Uranium spot US$100', dict(u_spot=100)), ('u120', 'Uranium spot US$120', dict(u_spot=120)), ('mkt', 'Cameco pays full market: US$20 a pound more than my figure', dict(u_leg=[21, 24, 30])),
    ('c30', 'Running cost US$30 a pound', dict(cost_lb=30)), ('c40', 'Running cost US$40', dict(cost_lb=40)), ('c50', 'Running cost US$50', dict(cost_lb=50)), ('k13', 'Capital cost US$1.3B', dict(cap1=1300)), ('k18', 'Capital cost US$1.76B', dict(cap1=1760)), ('k23', 'Capital cost US$2.3B', dict(cap1=2300)),
    ('late', 'Everything two years later', dict(yc1=[2034, 2032, 2030], yo1=[2038, 2035, 2033])), ('noswu', 'No enrichment buildings', dict(pe2=0, pe3=0)), ('swu2', 'Enrichment price 20% higher', dict(p_swu=[156, 198, 234])), ('debt50', 'Project debt pays half the cost, not 65% to 70%', dict(dshare=.5)), ('fx60', 'A$1 = US$0.60', dict(fx=.60)), ('fx72', 'A$1 = US$0.72', dict(fx=.72)), ('opt', 'Cameco takes its option for certain', dict(q_opt=1))]
def one(x):
    k, lab, ch = x
    with tempfile.TemporaryDirectory() as t:
        t = Path(t); shutil.copytree(ROOT/'shared', t/'shared'); shutil.copytree(ROOT/'companies/SLX', t/'companies/SLX', ignore=shutil.ignore_patterns('raw', 'charts', '*.docx'))
        r = subprocess.run([sys.executable, 'shared/scripts/build.py', 'SLX', '--no-memo'], cwd=t, env={**os.environ, 'SLX_TEST': json.dumps(ch), 'HOME': str(t)}, capture_output=True, text=True)
        if 'pass' not in r.stdout: sys.exit(k+r.stdout[-1500:]+r.stderr[-1500:])
        v = [json.loads((t/'companies/SLX/data/processed/results.json').read_text())['V']['val'][c] for c in C3]
    return k, [lab, [round(z, 4) for z in v]+[round(sum(p*z for p, z in zip(PB, v)), 4)]]
if __name__ == '__main__':
    res = [one(x) for x in TESTS] if '--serial' in sys.argv else list(ThreadPoolExecutor(4).map(one, TESTS))
    for k, (lab, v) in res: print(f'{k:7s}', v, lab)
    OUT.write_text(json.dumps({'tests': dict(res)}, indent=1))
