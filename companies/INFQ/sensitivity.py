"""Reruns the model with one input changed at a time and prints value per share. Source of the WhatIf tab. Writes nothing in the project.
Run: python3 companies/INFQ/sensitivity.py"""
import sys, tempfile, importlib.util
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT/'shared/scripts')); sys.dont_write_bytecode = True
from modelkit import Model; from recalc import recalc; from openpyxl import load_workbook
D = tempfile.mkdtemp()+'/'; N = ('Bear', 'Base', 'Bull'); OUT = []
def cfg():
    sp = importlib.util.spec_from_file_location('m', ROOT/'companies/INFQ/model.py'); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m.config()
def run(name, *fs):
    c = cfg(); [f(c) for f in fs]; m = Model(c); p = D+'t.xlsx'; meta = m.build(p); recalc(p); b = load_workbook(p, data_only=True); w = b['Valuation']; V = meta['V']; z = b['BuyZone']; Z = meta['zone']
    v = [round(w.cell(V['val'], k).value, 2) for k in (2, 3, 4, 5)]; s = [round(z[f'{c}{Z["start"]}'].value, 2) for c in 'BD']; OUT.append((name, *v, s[1])); print(OUT[-1], ',', sep='', flush=True)
def sc(k, v):
    def f(c):
        for i, x in enumerate(c['scalars']):
            if x[0] == k: y = list(x); y[4] = v; c['scalars'][i] = tuple(y)
    return f
def se(k, fn, cases=N, y0=1):
    def f(c):
        hit = 0
        for i, x in enumerate(c['series']):
            if x[0] == k:
                y = list(x); v = x[4] if isinstance(x[4], dict) else {n: x[4] for n in N}; y[4] = {n: [fn(a, j) if n in cases and j >= y0 else a for j, a in enumerate(q)] for n, q in v.items()}; c['series'][i] = tuple(y); hit = 1
        assert hit, k
    return f
def q0(k, v):
    def f(c): c['qinputs'] = [(*x[:4], [v]+list(x[4][1:]), *x[5:]) if x[0] == k else x for x in c['qinputs']]
    return f
two = ('Base', 'Bull'); costs = lambda p: [se(k, lambda a, j: a*(1-p*min(1, j/3)), two) for k in ('rd_s', 'rd_c', 'sg')]
run('As modelled')
run('R&D and administration 20% lower by FY29 (base and bull)', *costs(.20))
run('R&D and administration 20% higher by FY29 (base and bull)', *costs(-.20))
run('Twice as many further computers sold (base and bull)', se('qc_n', lambda a, j: a*2, two))
run('No further computers sold, research spending unchanged (base)', se('qc_n', lambda a, j: 0, ('Base',)))
run('Twice as many clocks sold (base and bull)', se('tk_n', lambda a, j: a*2, two))
run('NASA never ends: 14 a year for good (base)', se('nasa_c', lambda a, j: a if j < 2 else 14, ('Base',)))
run('Direct cost 8 points of revenue lower in all three businesses (base and bull)', *[se(k, lambda a, j: a-.08*min(1, j/3), two) for k in ('v_se', 'v_go', 'v_co')])
run('Year-5 multiples of sales 10x base, 15x bull', sc('exit_s5', [1.2, 10, 15]))
run('Discount rate 10%', sc('wacc', .10)); run('Discount rate 14%', sc('wacc', .14))
run('No Commerce share sale (base and bull)', se('eq_raise', lambda a, j: 0))
run('Rydberg costs 60, not 30', q0('acq_cash', 30), q0('adj_goodwill', 60), q0('adj_equity', 30), q0('adj_shares', 3.29))
run('Odds 25 / 45 / 30', sc('prob', [.25, .45, .30])); run('Odds 50 / 40 / 10, nearer the historical record', sc('prob', [.5, .4, .1]))
run('Kind to Infleqtion: costs 20% lower, twice the computers, 10x and 15x sales, 10% rate, odds 25/45/30', *costs(.20), se('qc_n', lambda a, j: a*2, two), sc('exit_s5', [1.2, 10, 15]), sc('wacc', .10), sc('prob', [.25, .45, .30]))
