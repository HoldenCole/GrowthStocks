"""Reruns the model with one input changed at a time and prints value per share [bear, base, bull, weighted].
Source of the hand-entered sensitivity table in memo.md. Writes nothing in the project. Run: python3 companies/CAI/sensitivity.py"""
import sys, tempfile, importlib.util
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT/'shared/scripts'))
from modelkit import Model; from recalc import recalc; from openpyxl import load_workbook
D = tempfile.mkdtemp()+'/'; N = ('Bear', 'Base', 'Bull')
def cfg():
    sp = importlib.util.spec_from_file_location('m', ROOT/'companies/CAI/model.py'); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m.config()
def run(name, *fs):
    c = cfg(); [f(c) for f in fs]; m = Model(c); p = D+'t.xlsx'; meta = m.build(p); recalc(p); w = load_workbook(p, data_only=True)['Valuation']; V = meta['V']; zs = load_workbook(p, data_only=True)['BuyZone']; Z = meta['zone']
    print(f'{name:62}', [round(w.cell(V['val'], k).value, 2) for k in (2, 3, 4, 5)], 'start', [round(zs[f'{c}{Z["start"]}'].value, 2) for c in 'BCD'], 'more', [round(zs[f'{c}{Z["more"]}'].value, 2) for c in 'BCD'], 'irr5', round(w.cell(V['irr5'], 5).value, 3), flush=True)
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
run('As built')
run('Tissue price up 2 points a year more (base)', se('ts_p', lambda a, j: a*1.02**j, ('Base',)))
run('Tissue price down 2 points a year (base)', se('ts_p', lambda a, j: a*.98**j, ('Base',)))
run('Take the 19% as real: test prices 10% higher from 2027 (base)', se('ts_p', lambda a, j: a*1.10, ('Base',)), se('bl_p', lambda a, j: a*1.10, ('Base',)))
run('Blood rate not final: price held at 2,500 (base)', se('bl_p', lambda a, j: 2500, ('Base',)))
run('Blood rate followed by every payer: 3,580 from 2028 (base)', se('bl_p', lambda a, j: 3580 if j > 1 else 3200, ('Base',)))
run('Cases grow 5 points a year faster to FY31 (base)', se('ts_n', lambda a, j: a*1.045**min(j, 5), ('Base',)), se('bl_n', lambda a, j: a*1.045**min(j, 5), ('Base',)))
run('Selling, admin and R&D 10% lower by FY30 (base)', *[se(k, ramp(-.10, 4), ('Base',)) for k in ('sm', 'ga', 'rd')])
run('EBITDA at consensus: running costs 26 to 48 lower (base)', se('sm', lambda a, j: a-(24 if j == 1 else 48), ('Base',)))
run('Older payments stay at 60 a year (base)', se('older', lambda a, j: 60, ('Base',)))
run('Exit multiples 18x base, 25x bull', sc('exit_eb5', [6, 18, 25]))
run('Exit multiples 11x base, 16x bull', sc('exit_eb5', [6, 11, 16]))
run('Discount rate 9%', sc('wacc', .09)); run('Discount rate 12%', sc('wacc', .12))
run('No tax losses usable after ownership change (all)', sc('nol0', [0, 0, 0]))
run('Odds 25 / 50 / 25', sc('prob', [.25, .5, .25])); run('Odds 45 / 40 / 15', sc('prob', [.45, .4, .15]))
run('Justice Department settlement of 300 (base)', se('oneoff', lambda a, j: a+(300 if j == 2 else 0), ('Base',)))
run('No relapse or screening tests at all (base)', se('cf_n', lambda a, j: 0, ('Base',)), se('dt_n', lambda a, j: 0, ('Base',)))
run('High end of guidance: faster cases, 26-48 lower costs (base)', se('ts_n', lambda a, j: a*1.045**min(j, 5), ('Base',)), se('bl_n', lambda a, j: a*1.045**min(j, 5), ('Base',)), se('sm', lambda a, j: a-(24 if j == 1 else 48), ('Base',)))
run('Kind to Caris: consensus costs, 18x and 25x, 9.5%, odds 25/50/25', se('sm', lambda a, j: a-(24 if j == 1 else 48), ('Base',)), sc('exit_eb5', [6, 18, 25]), sc('wacc', .095), sc('prob', [.25, .5, .25]))
