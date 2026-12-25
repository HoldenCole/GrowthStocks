"""Works out the two inputs that follow a rule instead of a number, and writes data/processed/rules.json, which model.py reads.
1. Case odds: each of the 31 companies on the LaunchPaths tab is placed by its year-five sales, as a multiple of year-zero sales, against my three cases. Beyond an end it counts there in full. Between two cases it is shared by distance.
2. Price of new shares: each case's own worth, in even yearly steps from value today to its 2031 share price, then to its 2036 share price. New shares change the worth, so the script repeats until nothing moves.
Run: python3 companies/MOBI/rules.py, then the build."""
import csv, json, sys, tempfile
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT/'shared/scripts')); sys.path.insert(0, str(Path(__file__).parent))
P = Path(__file__).parent/'data/processed'; N = ('Bear', 'Base', 'Bull')
def odds(mult):
    n = [0, 0, 0]; rows = [r for r in csv.DictReader(l for l in open(P/'base_rates.csv') if not l.startswith('#'))]; a, b, c = mult
    for r in rows:
        x = (1+float(r['growth_a_year_after']))**5 if r['growth_a_year_after'] else 0
        if x <= a: n[0] += 1
        elif x <= b: f = (x-a)/(b-a); n[0] += 1-f; n[1] += f
        elif x <= c: f = (x-b)/(c-b); n[1] += 1-f; n[2] += f
        else: n[2] += 1
    return [x/len(rows) for x in n]
def path(v, p5, p10): return [v*(p5/v)**(y/5) if y <= 5 else p5*(p10/p5)**((y-5)/5) for y in range(11)]
def solve(change=lambda c: None, verbose=True):
    from modelkit import Model; from recalc import recalc; from openpyxl import load_workbook; import sensitivity as S
    px = None; o = None; t = tempfile.mkdtemp()+'/r.xlsx'
    for i in range(12):
        c = S.cfg(); change(c); price = c['price']
        if px: S.se('px_index', lambda a, j: a)(c); [c['series'].__setitem__(k, (*s[:4], {n: px[n] for n in N}, *s[5:])) for k, s in enumerate(c['series']) if s[0] == 'px_index']
        m = Model(c); meta = m.build(t); recalc(t); b = load_workbook(t, data_only=True); w = b['Valuation']; V = meta['V']
        g = lambda k: [w.cell(V[k], j).value for j in (2, 3, 4)]
        v, p5, p10 = g('val'), g('p5'), g('p10'); o = odds([b[n].cell(m.R['rev'], m.col['fy', 5]).value/b[n].cell(m.R['rev'], m.col['fy', 0]).value for n in N])
        new = {n: [round(x/price, 4) for x in path(v[k], p5[k], p10[k])] for k, n in enumerate(N)}; d = max(abs(new[n][y]-px[n][y]) for n in N for y in range(11)) if px else 9
        if verbose: print(i, 'value', [round(x, 2) for x in v], 'p5', [round(x, 2) for x in p5], 'odds', [round(x, 3) for x in o], 'largest move', round(d, 4), flush=True)
        px = new
        if d < .002: break
    return dict(px={n: [round(x, 3) for x in px[n]] for n in N}, prob=[round(o[0], 2), round(1-round(o[0], 2)-round(o[2], 2), 2), round(o[2], 2)], odds_raw=o, price=price)
if __name__ == '__main__':
    r = solve(); (P/'rules.json').write_text(json.dumps(r, indent=1)); print(r)
