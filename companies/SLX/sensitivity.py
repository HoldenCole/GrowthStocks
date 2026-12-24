"""Reruns the whole SLX model with one change at a time and writes data/processed/reruns.json, which PlantValue and ReversePlant show.
Works in a temporary copy, so the real workbook is never touched. Usage: python3 companies/SLX/sensitivity.py, then rebuild SLX."""
import json, os, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; OUT = Path(__file__).parent/'data/processed/reruns.json'; C3 = ('Bear', 'Base', 'Bull'); PB = (.35, .45, .20)
MG = dict(pt=1, pf=1, pw=1, yt=2028, yc1=2029, nc1=2, yo1=2031, nr1=4, cap1=1300, gov=98.9, dshare=.7, drate=.06, dten=18, cf=1, fa=.003, avail=1, u_spot=102.8, u_leg=1, sellc=0, cost_lb=21, owner=0, q_opt=0, pe2=0, pe3=0)   # 102.8 in 2030 money = 95 today, paid in full; 21 = US$30 less US$1.3B over 150M pounds
SW = dict(pe2=1, pe3=1, p_swu=195, cap_swu=650, learn=1, c_swu=50, gap2=1, gap3=2)
U = lambda k: dict(u_spot=[75*k, 100*k, 130*k])
RATES = [('r9', .09), ('r10', .10), ('r12', .12)]
TESTS = [('now', 'Model as it stands', {}), ('fail', 'The test fails for certain', dict(pt=0)), ('mg1', 'Management\'s plan works for certain, first plant only', MG), ('mg3', 'Management\'s plan works for certain, plus all 6M SWU', {**MG, **SW}),
    *[(k, f'Discount rate {w:.0%}', dict(wacc=w)) for k, w in RATES], *[(b+k, f'{l}, rate {w:.0%}', {**d, 'wacc': w}) for b, l, d in (('mg1', 'Management\'s plan, first plant only', MG), ('mg3', 'Management\'s plan plus all 6M SWU', {**MG, **SW}), ('fail', 'The test fails for certain', dict(pt=0))) for k, w in RATES],
    ('mg1u', 'Management\'s first plant, with uranium at US$130 (2026 money), paid in full', {**MG, 'u_spot': 140.7}), ('mg1c', 'Management\'s first plant, if the US$30 leaves out building', {**MG, 'cost_lb': 30}), ('mg3c', 'Management\'s full site, if the US$30 leaves out building', {**MG, **SW, 'cost_lb': 30}),
    ('works', 'My inputs, but the first plant is certain to be funded and work', dict(pt=1, pf=1, pw=1)), ('nofund', 'The test works but nobody funds a plant', dict(pt=1, pf=0)), ('flop', 'A plant is funded, Silex pays its half, and it does not work', dict(pt=1, pf=1, pw=0, force=1)), ('fund', 'Funding chance 20 points higher in every case', dict(pf=[.30, .70, 1.0])), ('force', 'Silex always pays its half', dict(force=1)),
    ('up20', 'Uranium 20% higher in every case', U(1.2)), ('dn20', 'Uranium 20% lower in every case', U(.8)), ('u60', 'Uranium spot US$60 in every case', dict(u_spot=60)), ('mkt', 'Cameco pays the full spot price', dict(u_leg=1)), ('leg0', 'Cameco pays only what its 2030 table shows', dict(u_leg=0)),
    ('aisc', 'The US$30 leaves out building the plant: running cost 48, 38 and 30', dict(cost_lb=[48, 38, 30])), ('c21', 'Running cost US$21 a pound in every case, as management says', dict(cost_lb=21)), ('k13', 'Capital cost US$1.3B', dict(cap1=1300)), ('k18', 'Capital cost US$1.76B', dict(cap1=1760)), ('k23', 'Capital cost US$2.3B', dict(cap1=2300)),
    ('front', 'All building cost is paid before first output', dict(early=1)), ('own0', 'The building budget covers all GLE costs', dict(owner=0)), ('late', 'Everything two years later', dict(yc1=[2034, 2032, 2031], yo1=[2038, 2035, 2033])), ('noswu', 'No enrichment buildings', dict(pe2=0, pe3=0)), ('swu2', 'Enrichment price 20% higher', dict(p_swu=[156, 198, 234])), ('debt50', 'Project debt pays half the cost', dict(dshare=.5)), ('loan', 'A federal loan: 80% of cost at 6%', dict(dshare=.8, drate=.06)), ('tax5', 'US tax write-off over 5 years, not 15', dict(dlife=5)),
    ('roy', 'Silex gives away its 51% before building and keeps the royalty', dict(stake=.0001, resid=0)), ('slow', 'Stake sells for the 2021 price if no plant is funded (US$13M)', dict(resid=13)), ('s263', 'Stake sells for the 2008 price if no plant is funded (US$263M)', dict(resid=263)), ('fx60', 'A$1 = US$0.60', dict(fx=.60)), ('fx72', 'A$1 = US$0.72', dict(fx=.72)), ('nogo', 'Paducah is dropped now: no more payments, small company', dict(pt=0, yt=2027, close=0)), ('opt', 'Cameco takes its option for certain', dict(q_opt=1))]
def one(x):
    k, lab, ch = x
    with tempfile.TemporaryDirectory() as t:
        t = Path(t); shutil.copytree(ROOT/'shared', t/'shared'); shutil.copytree(ROOT/'companies/SLX', t/'companies/SLX', ignore=shutil.ignore_patterns('raw', 'charts', '*.docx'))
        r = subprocess.run([sys.executable, 'shared/scripts/build.py', 'SLX', '--no-memo'], cwd=t, env={**os.environ, 'SLX_TEST': json.dumps(ch), 'HOME': str(t)}, capture_output=True, text=True)
        if 'pass' not in r.stdout: sys.exit(k+r.stdout[-1500:]+r.stderr[-1500:])
        v = [json.loads((t/'companies/SLX/data/processed/results.json').read_text())['V']['val'][c] for c in C3]
        if any(isinstance(z, str) for z in v): raise SystemExit(f'{k}: {v} {r.stdout[-600:]}')
        print(f'{k:7s}', v, flush=True)
    return k, [lab, [round(z, 4) for z in v]+[round(sum(p*z for p, z in zip(PB, v)), 4)]]
if __name__ == '__main__':
    only = next((a.split('=')[1].split(',') for a in sys.argv if a.startswith('--only=')), None); T = [x for x in TESTS if not only or x[0] in only]     # --only=now,c30 reruns some lines and keeps the rest
    res = list(ThreadPoolExecutor(1 if '--serial' in sys.argv else 4).map(one, T))
    if only: new = dict(res); old = json.loads(OUT.read_text())['tests']; res = [(k, new.get(k, old.get(k))) for k, *_ in TESTS if k in new or k in old]
    for k, (lab, v) in res: print(f'{k:7s}', v, lab)
    OUT.write_text(json.dumps({'tests': dict(res)}, indent=1))
