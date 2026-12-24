"""Reruns the model with one input changed at a time and prints value per share [bear, base, bull, weighted].
Source of the hand-entered sensitivity table in memo.md. Writes data/sensitivity.csv. Run: python3 companies/CAI/sensitivity.py"""
import sys, tempfile, importlib.util
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT/'shared/scripts'))
from modelkit import Model; from recalc import recalc; from openpyxl import load_workbook
D = tempfile.mkdtemp()+'/'; N = ('Bear', 'Base', 'Bull')
OUT = []
def cfg():
    sp = importlib.util.spec_from_file_location('m', ROOT/'companies/CAI/model.py'); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m.config()
def run(name, *fs):
    c = cfg(); [f(c) for f in fs]; m = Model(c); p = D+'t.xlsx'; meta = m.build(p); recalc(p); b = load_workbook(p, data_only=True); w = b['Valuation']; V = meta['V']; zs = b['BuyZone']; Z = meta['zone']; price = c['price']
    v = [round(w.cell(V['val'], k).value, 2) for k in (2, 3, 4, 5)]; s = [round(zs[f'{x}{Z["start"]}'].value, 2) for x in 'BCD']; mo = [round(zs[f'{x}{Z["more"]}'].value, 2) for x in 'BCD']
    sig = 'Buy more' if price <= mo[2] else 'Start buying' if price <= s[2] else 'Too dear'; OUT.append([name, *v, *s, *mo, sig]); print(f'{name:70}', v, 'start', s, 'more', mo, sig, 'irr5', round(w.cell(V['irr5'], 5).value, 3), flush=True)
def sc(k, v):
    def f(c):
        for i, x in enumerate(c['scalars']):
            if x[0] == k: y = list(x); y[4] = v; c['scalars'][i] = tuple(y)
    return f
def se(k, fn, cases=N, y0=1):
    def f(c):
        for i, x in enumerate(c['series']):
            if x[0] == k:
                y = list(x); v = x[4] if isinstance(x[4], dict) else {n: x[4] for n in N}; y[4] = {n: [fn(a, j) if n in cases and j >= y0 else a for j, a in enumerate(q)] for n, q in v.items()}; c['series'][i] = tuple(y)
    return f
def ramp(total, years):  # reaches the full change after some years
    return lambda a, j: a*(1+total*min(1, j/years))
def fr(o):
    def f(c): c['frontier']['my_odds'] = o
    return f
def runs():
    run('As built')
    run('Odds: bear 5 points lower, bull 5 higher', sc('prob', [PB-.05, .8-PB, .25])); run('Odds: bear 5 points lower, base 5 higher', sc('prob', [PB-.05, .85-PB, .20]))
    run('Odds: bear 5 points higher, base 5 lower', sc('prob', [PB+.05, .75-PB, .20])); run('Odds: bear 5 points higher, bull 5 lower', sc('prob', [PB+.05, .8-PB, .15]))
    run('Odds: 20% bear, 50% base, 30% bull', sc('prob', [.2, .5, .3])); run('Big idea: odds 0%', fr(0)); run('Big idea: odds 5%', fr(.05)); run('Big idea: odds 6%', fr(.06))
    run('Cases grow 3.5 points a year faster to FY31 (base)', se('ts_n', lambda a, j: a*1.0315**min(j, 5), ('Base',)), se('bl_n', lambda a, j: a*1.0315**min(j, 5), ('Base',)))
    run('2027 cases +18%, not +21% (base)', se('ts_n', lambda a, j: a*281/288.5, ('Base',)), se('bl_n', lambda a, j: a*281/288.5, ('Base',)))
    run('Cases grow 2.5 points a year faster to FY31 (base)', se('ts_n', lambda a, j: a*1.0225**min(j, 5), ('Base',)), se('bl_n', lambda a, j: a*1.0225**min(j, 5), ('Base',)))
    run('Cases grow 2.5 points a year slower to FY31 (base)', se('ts_n', lambda a, j: a/1.0225**min(j, 5), ('Base',)), se('bl_n', lambda a, j: a/1.0225**min(j, 5), ('Base',)))
    run('Tissue price up 2 points a year more (base)', se('ts_p', lambda a, j: a*1.02**j, ('Base',))); run('Tissue price 2 points a year less (base)', se('ts_p', lambda a, j: a*.98**j, ('Base',)))
    run('Prices 10% higher from 2027 (base)', se('ts_p', lambda a, j: a*1.10, ('Base',)), se('bl_p', lambda a, j: a*1.10, ('Base',)))
    run('Blood price stays at 2,500 (base)', se('bl_p', lambda a, j: 2500, ('Base',))); run('Every payer follows the blood rate, 3,580 (base)', se('bl_p', lambda a, j: 3580 if j > 1 else 3200, ('Base',)))
    run('Running costs 5% lower by FY30 (base)', *[se(k, ramp(-.05, 4), ('Base',)) for k in ('sm', 'ga', 'rd')]); run('Running costs 5% higher by FY30 (base)', *[se(k, ramp(.05, 4), ('Base',)) for k in ('sm', 'ga', 'rd')])
    run('Stock pay stays at 6.7% of sales (all)', se('sbc_pct', lambda a, j: .067)); run('Stock pay falls to 4.1% by FY36, as first modelled (base)', se('sbc_pct', lambda a, j: [.067, .063, .059, .055, .052, .049, .047, .045, .043, .042, .041][j], ('Base',)))
    run('2031 multiples 10% higher (base, bull)', sc('exit_eb5', [6, 13*1.1, 18*1.1])); run('2031 multiples 10% lower (base, bull)', sc('exit_eb5', [6, 13*.9, 18*.9]))
    run('Exit value only, no cash flow model', sc('w_dcf', 0), sc('w_exit', 1)); run('Cash flow model only', sc('w_dcf', 1), sc('w_exit', 0))
    run('Discount rate 9%', sc('wacc', .09)); run('Discount rate 12%', sc('wacc', .12))
    run('No tax losses usable (all)', sc('nol0', [0, 0, 0])); run('Justice Department settlement of 300 (base)', se('oneoff', lambda a, j: a+(300 if j == 2 else 0), ('Base',)))
    run('No relapse or screening tests at all (base)', se('cf_n', lambda a, j: 0, ('Base',)), se('dt_n', lambda a, j: 0, ('Base',)))
    import csv
    with open(ROOT/'companies/CAI/data/sensitivity.csv', 'w', newline='') as f: w = csv.writer(f); w.writerow(['change', 'bear', 'base', 'bull', 'weighted', 'start_from', 'start_middle', 'start_to', 'more_from', 'more_middle', 'more_to', 'signal']); w.writerows(OUT)
PB = next(x for x in cfg()['scalars'] if x[0] == 'prob')[4][0]
if __name__ == '__main__': runs()
