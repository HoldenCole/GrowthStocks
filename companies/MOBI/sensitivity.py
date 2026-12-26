"""Reruns the model with one input changed at a time and prints value per share [bear, base, bull, weighted].
Source of the hand-entered tables in memo.md. Writes data/sensitivity.csv. Run: python3 companies/MOBI/sensitivity.py"""
import sys, tempfile, importlib.util, csv
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT/'shared/scripts'))
from modelkit import Model; from recalc import recalc; from openpyxl import load_workbook; from fair_multiple import look, peers
D = tempfile.mkdtemp()+'/'; N = ('Bear', 'Base', 'Bull'); OUT = []
def cfg():
    sp = importlib.util.spec_from_file_location('m', ROOT/'companies/MOBI/model.py'); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m.config()
def rule(c):
    """Sets the sale multiples again by the shared formula, at the growth and margins of this what-if."""
    q = peers(ROOT/'companies/MOBI/data/processed/industry_peers.csv')[0]
    m = Model(c); p = D+'r.xlsx'; m.build(p); recalc(p); b = load_workbook(p, data_only=True); g = lambda n, k, y: b[n].cell(m.R[k], m.col['fy', y]).value
    f = lambda n, y: round(look(g(n, 'rev', y)/g(n, 'rev', y-1)-1, g(n, 'rev', y+1)/g(n, 'rev', y)-1, g(n, 'gp', y)/g(n, 'rev', y), g(n, 'ebit', y)/g(n, 'rev', y), q)['middle']*(.5 if n == 'Bear' else 1), 2)
    sc('exit_s5', [f(n, 5) for n in N])(c); sc('sale_x', f('Bear', 1))(c)
def run(name, *fs, fixed=False):
    """The multiples follow the shared formula in every row, unless the row sets them itself (fixed)."""
    c = cfg(); [f(c) for f in fs]; fixed or rule(c); m = Model(c); p = D+'t.xlsx'; meta = m.build(p); recalc(p); b = load_workbook(p, data_only=True); w = b['Valuation']; V = meta['V']; zs = b['BuyZone']; Z = meta['zone']; price = c['price']
    v = [round(w.cell(V['val'], k).value, 2) for k in (2, 3, 4, 5)]; s = [round(zs[f'{x}{Z["start"]}'].value, 2) for x in 'BCD']; mo = [round(zs[f'{x}{Z["more"]}'].value, 2) for x in 'BCD']
    sig = 'Buy more' if price <= mo[2] else 'Start buying' if price <= s[2] else 'Watch' if price <= 1.25*s[2] else 'Avoid'
    r31 = [round(b[n].cell(m.R['rev'], m.col['fy', 5]).value) for n in N]
    OUT.append([name, *v, *s, *mo, sig, *r31]); print(f'{name:66}', v, 'start', s, 'more', mo, sig, 'FY31 sales', r31, flush=True)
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
def fr(o):
    def f(c): c['frontier']['my_odds'] = o
    return f
B = ('Base',); G = ('Base', 'Bull'); Z = 18.66; O = 17.73/Z
def fk(k, v): return lambda c: c['frontier'].__setitem__(k, v)
def late(c):
    """The first draft's bear case: the board sells a year later."""
    old = c['custom_value']
    def f(m, si):
        keep = dict(m.col); m.col['fy', 1] = m.col['fy', 2]; x = old(m, si); m.col.clear(); m.col.update(keep); return x
    c['custom_value'] = f
OLDPX = {'Bear': [.9, .40, .11, .11, .12, .11, .11, .11, .11, .11, .11], 'Base': [1, .92, .85, .80, .78, .76, .76, .76, .76, .76, .76], 'Bull': [1, 1.25, 1.6, 2.0, 2.4, 2.9, 3.0, 3.15, 3.3, 3.45, 3.6]}
def setser(k, d):
    def f(c):
        for i, x in enumerate(c['series']):
            if x[0] == k: c['series'][i] = (*x[:4], d, *x[5:])
    return f
def oldmed(c):
    setser('drop', {'Bear': [0, 0]+[1]*9, 'Base': [0, 0, 0]+[1]*8, 'Bull': [0]*11})(c); u = [45000, 45000, 45000]+[45000*1.02**i for i in range(1, 9)]; setser('pay', {n: u for n in N})(c)
def runs():
    run('As built')
    # what the first draft had, one at a time
    run('First draft: odds 35, 42, 23', sc('prob', [.35, .42, .23])); run('First draft: new shares sold near the market price', setser('px_index', {n: [x*O for x in v] for n, v in OLDPX.items()})); run('First draft: Medicare cut certain in 2029 (2028 in the bear)', oldmed)
    run('First draft: sale multiples 1.0, 3.8, 6.5', sc('exit_s5', [1.0, 3.8, 6.5]), sc('sale_x', 1.0), fixed=True); run('First draft: bear sells at the end of 2028', late); run('First draft: bull end margin 22%', sc('tm', [.03, .12, .22])); run('First draft: big idea 2,200 of sales at 28%', fk('rev', 2200), fk('margin', .28))
    run('Big idea: margin 28%, not 20%', fk('margin', .28)); run('Big idea: margin 24%, not 20%', fk('margin', .24))
    # Medicare
    run('Medicare keeps the rate for good, every case', se('drop', lambda a, j: 0)); run('Medicare cuts the rate in 2028, every case', se('drop', lambda a, j: 1 if j > 1 else 0)); run('Medicare keeps the rate in 2028, same yearly chance after', se('drop', lambda a, j: 0 if j < 3 else a)); run('Yearly chance of a cut 30%, not 15% (base)', se('drop', lambda a, j: 0 if j < 2 else 1-.7**(j-1), B))
    run('Lower rate is 32,000, not 35,072, every case', se('pay2', lambda a, j: a*32000/35072)); run('Hospital cost without the device 10,000, not 7,500, every case', se('need', lambda a, j: a+2500))
    # insurers and territories
    run('Private Medicare approvals fall to 30% (base)', se('ap_m', lambda a, j: .30 if j > 1 else .40, B)); run('Private Medicare approvals rise to 80% by 2031 (base)', se('ap_m', lambda a, j: min(.80, .55+.05*j), B))
    run('All private plans approve 80% from 2028 (base)', se('ap_o', lambda a, j: .80 if j > 1 else a, B), se('ap_m', lambda a, j: .80 if j > 1 else a, B)); run('All private plans approve 80% from 2028, base and bull', se('ap_o', lambda a, j: .80 if j > 1 else a, G), se('ap_m', lambda a, j: .80 if j > 1 else a, G))
    run('Cigna alone covers it from 2028: commercial approvals up 8 points, base and bull', se('ap_o', lambda a, j: a+.08 if j > 1 else a, G))
    run('Busier territories: 3 points a year more to 2031 (base)', se('cand', lambda a, j: a*1.03**min(j, 5), B)); run('Territories no busier than today, at one age (base)', se('cand', lambda a, j: 66.5, B)); run('Six more territories a year to 2031 (base)', se('add', lambda a, j: a+6 if j < 6 else a, B))
    run('Hospitals cut stock to five weeks in 2027 (base)', se('stk', lambda a, j: .10, B)); run('Copies cut the price 20% by 2036 (base, bull)', se('pl', lambda a, j: a*(1-.05*max(0, j-6)), G)); run('Overhead 20% lower (base)', se('ov', lambda a, j: a*.8, B)); run('Overhead 20% higher (base)', se('ov', lambda a, j: a*1.2, B))
    X = [x[4] for x in cfg()['scalars'] if x[0] == 'exit_s5'][0]; m5 = lambda a, b: sc('exit_s5', [X[0], a, b])
    run('My own peer multiples instead of the formula: 0.6, 3.4, 6.5', sc('exit_s5', [.6, 3.4, 6.5]), sc('sale_x', .6), fixed=True); run('Only the bear sale kept at 0.6x, as Nevro', sc('sale_x', .6), fixed=True); run('Bear sold at 0.2x, like CVRx', sc('sale_x', .2), fixed=True)
    run('2031 sales multiple one turn higher (base)', m5(X[1]+1, X[2]), fixed=True); run('2031 sales multiple one turn lower (base)', m5(X[1]-1, X[2]), fixed=True); run('2031 sales multiple 1.4x, like Inspire (base)', m5(1.4, X[2]), fixed=True); run('Bull multiple one turn higher', m5(X[1], X[2]+1), fixed=True); run('Bull multiple one turn lower', m5(X[1], X[2]-1), fixed=True)
    run('Equal weight on cash flows', sc('w_dcf', [0, .5, .5]), sc('w_exit', [0, .5, .5])); run('Exit value only', sc('w_dcf', [0, 0, 0]), sc('w_exit', [0, 1, 1])); run('Discount rate 10%', sc('wacc', .10)); run('Discount rate 14%', sc('wacc', .14))
    q = [x[4] for x in cfg()['scalars'] if x[0] == 'prob'][0]; run('Odds: bull 5 points higher, bear 5 lower', sc('prob', [q[0]-.05, q[1], q[2]+.05])); run('Odds: bull 5 points lower, bear 5 higher', sc('prob', [q[0]+.05, q[1], q[2]-.05]))
    run('Odds: bull certain', sc('prob', [0, 0, 1]), fr(0)); run('Odds: base certain', sc('prob', [0, 1, 0]), fr(0)); run('Odds: bear certain', sc('prob', [1, 0, 0]), fr(0)); run('Big idea: odds 0%', fr(0)); run('Big idea: odds 6%', fr(.06)); run('Big idea: odds 10%', fr(.10))
    run('Analyst sales to 2030, 30% growth in 2031 (base)', se('cand', lambda a, j: a*[1, .955, 1.045, 1.31, 1.47, 1.59, 1.59, 1.59, 1.59, 1.59, 1.59][j], B))
    with open(ROOT/'companies/MOBI/data/sensitivity.csv', 'w', newline='') as f: w = csv.writer(f); w.writerow(['change', 'bear', 'base', 'bull', 'weighted', 'start_from', 'start_middle', 'start_to', 'more_from', 'more_middle', 'more_to', 'signal', 'fy31_sales_bear', 'fy31_sales_base', 'fy31_sales_bull']); w.writerows(OUT)
if __name__ == '__main__': runs()
