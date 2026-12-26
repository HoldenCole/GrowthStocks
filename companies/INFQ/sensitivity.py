"""Reruns the model with one input changed at a time and prints value per share. Writes data/processed/reruns.json, the source of the WhatIf tab.
The sales multiples follow the project formula at the new growth and margins, unless a line sets them. The share price path stays as modelled.
Run: python3 companies/INFQ/sensitivity.py"""
import sys, json, tempfile, importlib.util
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT/'shared/scripts')); sys.dont_write_bytecode = True
from modelkit import Model; from recalc import recalc; from openpyxl import load_workbook
_s = importlib.util.spec_from_file_location('infq_path', ROOT/'companies/INFQ/path.py'); PATH = importlib.util.module_from_spec(_s); _s.loader.exec_module(PATH); EX = json.loads((ROOT/'companies/INFQ/data/processed/exit.json').read_text())
D = tempfile.mkdtemp()+'/'; N = ('Bear', 'Base', 'Bull'); OUT = []
def cfg():
    sp = importlib.util.spec_from_file_location('m', ROOT/'companies/INFQ/model.py'); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m.config()
def run(name, *fs):
    c = cfg(); [f(c) for f in fs]; m, meta, b, cell = PATH.calc(c); x = PATH.multiples(cell)
    if (x['five'], x['ten']) != (EX['five'], EX['ten']) and not any(getattr(f, 'sets', '') == 'exit_s5' for f in fs): c = cfg(); [f(c) for f in (*fs, sc('exit_s5', x['five']), sc('exit_s10', x['ten']))]; m, meta, b, cell = PATH.calc(c)
    w = b['Valuation']; V = meta['V']; z = b['BuyZone']; Z = meta['zone']
    v = [round(w.cell(V['val'], k).value, 2) for k in (2, 3, 4, 5)]; fv = round(z[f'C{Z["fv"]}'].value, 2); OUT.append((name, *v, fv, round(z[f'D{Z["start"]}'].value, 2))); print(OUT[-1], ',', '| base dcf, exit', round(w.cell(V['dcf'], 3).value, 2), round(w.cell(V['pvexit'], 3).value, 2), flush=True)
def sc(k, v):
    def f(c):
        for i, x in enumerate(c['scalars']):
            if x[0] == k: y = list(x); y[4] = v; c['scalars'][i] = tuple(y)
    f.sets = k; return f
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
def odds(p):  # chance of a sale in base and bear; the rest is split as in the model
    return lambda c: [f(c) for f in (sc('sale_p', [p, p, 0]), sc('w_dcf', [0, (1-p)/2, .5]), sc('w_exit', [(1-p)/2, (1-p)/2, .5]), sc('w_cust', [p+(1-p)/2, p, 0]))]
def put(k, v): return se(k, lambda a, j: v[j], ('Base',), 0)
def idea(p):
    def f(c): c['frontier']['my_odds'] = p
    return f
q5 = lambda k: (sc('exit_s5', [v*k for v in EX['five']]), sc('exit_s10', [v*k for v in EX['ten']]))
two = ('Base', 'Bull'); costs = lambda p: [se(k, lambda a, j: a*(1-p*min(1, j/3)), two) for k in ('rd_s', 'rd_c', 'sg')]
OLD = dict(qc_n=[0, 0, .4, .9, 1.4, 2.0, 2.7, 3.4, 4.1, 4.7, 5.2], rd_c=[6.7, 29, 30, 30, 31, 32, 33, 34.5, 36, 37.5, 39], sg=[14.3, 57, 56, 56, 57, 58, 60, 62, 64, 66, 68], sbc_pct=[.85, .62, .56, .46, .36, .27, .22, .18, .155, .14, .13])
kind = [*costs(.20), se('qc_n', lambda a, j: a*2, two), sc('exit_s5', [EX['five'][0], 10, 15]), sc('wacc', .10), sc('prob', [.25, .45, .30]), odds(.5), sc('sale_v', [300, 600, 0])]
RUNS = [('As modelled',), ('R&D and administration 20% lower by FY29 (base and bull)', *costs(.20)), ('R&D and administration 20% higher by FY29 (base and bull)', *costs(-.20)),
    ('No cost review after 2028 (base)', *[put(k, OLD[k]) for k in ('qc_n', 'rd_c', 'sg')]), ('Stock pay 40% higher from 2028 (base)', se('sbc_pct', lambda a, j: a*1.4 if j > 1 else a, ('Base',))),
    ('Twice as many further computers sold (base and bull)', se('qc_n', lambda a, j: a*2, two)), ('Twice as many clocks sold (base and bull)', se('tk_n', lambda a, j: a*2, two)), ('NASA never ends: 14 a year for good (base)', se('nasa_c', lambda a, j: a if j < 2 else 14, ('Base',))),
    ('Direct cost 8 points of revenue lower in all three businesses (base and bull)', *[se(k, lambda a, j: a-.08*min(1, j/3), two) for k in ('v_se', 'v_go', 'v_co')]),
    ('No sale of the company', odds(0)), ('Chance of a sale 50%, not 25%', odds(.5)), ('Sale price for the business 600 in base and 300 in bear', sc('sale_v', [300, 600, 0])),
    ('My own peers in place of the formula: 1.2, 3.8 and 7.9 times sales', sc('exit_s5', [1.2, 3.8, 7.9]), sc('exit_s10', [1.0, 3.0, 4.5])), ('The formula without the industry ratio', *q5(1/1.26)), ('Lower quarter of past buyers: 0.61 times the multiples', *q5(.61)), ('Upper quarter of past buyers: 1.63 times', *q5(1.63)), ('Bear shares as before today, no sale in 2031', se('eq_raise', lambda a, j: 0, ('Bear',))), ('Year-5 multiples of sales 10x base, 15x bull', sc('exit_s5', [EX['five'][0], 10, 15])), ('Final operating margin in base 8%, not 15%', sc('tm', [.03, .08, .21])),
    ('Discount rate 10%', sc('wacc', .10)), ('Discount rate 14%', sc('wacc', .14)), ('No Commerce share sale (base and bull)', se('eq_raise', lambda a, j: 0, two)), ('Rydberg costs 60, not 30', q0('acq_cash', 30), q0('adj_goodwill', 60), q0('adj_equity', 30), q0('adj_shares', round(30/cfg()['price'], 2))),
    ('Odds 25 / 45 / 30', sc('prob', [.25, .45, .30])), ('Odds 50 / 40 / 10, nearer the historical record', sc('prob', [.5, .4, .1])), ('Odds 40 / 40 / 20, as before the review', sc('prob', [.4, .4, .2])), ('Big idea at 4%, as before the review (moves fair value only)', idea(.04)),
    ('Everything kind together: costs 20% lower, twice the computers, 10x and 15x sales, 10% rate, odds 25/45/30, sale at 50% and twice the price', *kind),
    ('UNDO stock pay', put('sbc_pct', OLD['sbc_pct'])), ('UNDO Commerce in tranches', se('eq_raise', lambda a, j: 100 if j == 1 else 0, two))]
if __name__ == '__main__':
    for x in RUNS: run(*x)
    (ROOT/'companies/INFQ/data/processed/reruns.json').write_text(json.dumps([x for x in OUT if not x[0].startswith('UNDO')]))
