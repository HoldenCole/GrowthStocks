"""Sets the sales multiples and what follows from them, since 26 December 2026. Writes data/processed/exit.json, which model.py reads.
1. Sales multiples of year five and year ten: the project formula (shared/scripts/fair_multiple.py) at each case's own growth, gross margin and operating margin, times the industry factor. Bear: 0.5 of it, because the company loses money today on sales under $100M.
2. Share price path for new shares: the path typed in model.py up to 2031, bent so that it ends at the case's own 2031 price, then even steps to its 2036 price.
3. Bear: new shares in 2031 at the 2031 price, so that the count grows 1.5 times in five years. At that price they add no value.
Run: python3 companies/INFQ/path.py, then the build."""
import sys, json, tempfile, importlib.util
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT/'shared/scripts')); sys.dont_write_bytecode = True
from modelkit import Model; from recalc import recalc; from openpyxl import load_workbook; from fair_multiple import look, peers
N = ('Bear', 'Base', 'Bull'); P = ROOT/'companies/INFQ/data/processed'; ISSUED = 226.246945; RATIO = peers(P/'industry_peers.csv')[0]; T = tempfile.mkdtemp()+'/t.xlsx'
def cfg():
    sp = importlib.util.spec_from_file_location('m', ROOT/'companies/INFQ/model.py'); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m, m.config()
def calc(c):
    m = Model(c); meta = m.build(T); recalc(T); b = load_workbook(T, data_only=True)
    def cell(n, k, y): s, a = m.ref(n, k, 'fy', y).split('!'); return b[s.strip("'")][a.replace('$', '')].value
    return m, meta, b, cell
def multiples(cell, ratio=RATIO):
    def one(n, y):
        r = lambda k, i: cell(n, k, i); g = lambda i: r('rev', i)/r('rev', i-1)-1
        return round(look(g(y), g(min(y+1, 10)), r('gp', y)/r('rev', y), r('ebit', y)/r('rev', y), ratio)['middle']*(.5 if n == 'Bear' else 1), 2)
    return dict(five=[one(n, 5) for n in N], ten=[one(n, 10) for n in N])
if __name__ == '__main__':
    f = P/'exit.json'; d = json.loads(f.read_text())
    for z in range(12):
        mod, c = cfg(); m, meta, b, cell = calc(c); x = multiples(cell); w = b['Valuation']; V = meta['V']; p5, p10 = ([w.cell(V[k], j).value/c['price'] for j in (2, 3, 4)] for k in ('p5', 'p10'))
        px = {n: [round(q, 4) for q in ([t*(p5[j]/mod.PX0[n][5])**max(0, (y-1)/4) for y, t in enumerate(mod.PX0[n][:6])]+[p5[j]*(p10[j]/p5[j])**(k/5) for k in range(1, 6)])] for j, n in enumerate(N)}
        sh = cell('Bear', 'sh', 5); rs = max(0, d['raise_bear_2031']+(1.5*ISSUED-sh)*p5[0]*c['price']); gap = max([abs(px[n][5]/d['px'][n][5]-1) for n in N]+[abs(sh/ISSUED-1.5)*3]+[abs(a-b_) for k in x for a, b_ in zip(x[k], d[k])])
        print(z, x, 'price 2031', [round(q*c['price'], 3) for q in p5], 'bear shares', round(sh, 1), 'raise', round(rs, 2), 'gap', round(gap, 5), flush=True); d = dict(**x, px=px, raise_bear_2031=round(rs, 3)); f.write_text(json.dumps(d))
        if gap < 5e-4: break
