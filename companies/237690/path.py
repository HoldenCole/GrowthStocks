"""Solves, on the workbook's own formulas: each case's share price path, the size of its share sales, its multiples (project formula) and its long-run margin. Also runs one-change tests.
python3 path.py solve   writes data/processed/final_inputs.json, then build again until nothing moves.     python3 path.py whatif   writes data/processed/whatif.json"""
import json, math, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'companies/237690'), str(R/'shared/strict')]
from evaluator import *
from fair_multiple import look
ODDS = np.array([.25, .45, .30]); TARGET = np.array([1.20, 1.11, 1.11])*20.876638; SALE = [[2, 3], [2, 3], [2, 3]]; IND = 1.173; OUT = R/'companies/237690/data/processed'; T5 = 5.02
NEED = ()      # no case runs short of cash: shares are sold only to match past share growth, at the lower of the path less 10% and the case's own worth
def go(w, ch=None, odds=ODDS, g=None, target=TARGET, x5=None, ind=IND, full=False, tm_fix=True, rounds=80):
    cells = {k: w.m.wb['Inputs'][v] for k, v in (g_cells(w)).items()}; g = {**G0, **(g or {})}
    if any(cells[k].value != g[k] for k in cells):
        for k in cells: cells[k].value = g[k]
        w.code = {}
    sc, sr = w.pick({}, np.arange(3)); sc = {k: v.copy() for k, v in sc.items()}; sr = {k: v.copy() for k, v in sr.items()}
    for k, v in (ch or {}).items():
        t = sc if k in sc else sr
        for i in range(3):
            old = t[k][i] if k in sc else t[k][:, i].copy(); new = v(old, i) if callable(v) else v[i] if isinstance(v, (list, tuple)) else v
            if k in sc: sc[k][i] = new
            else: sr[k][:, i] = new
    old = None; P = w.price; sr['eq_raise'] = sr['eq_raise']*0
    for z in range(rounds):
        w.run(sc, sr, 3); rv = np.array([w.row('rev', y) for y in range(11)]); q = lambda k, y: w.row(k, y)/rv[y]
        if x5 is None: sc['exit_s5'] = np.array([look(rv[5][i]/rv[4][i]-1, rv[6][i]/rv[5][i]-1, q('gp', 5)[i], q('ebit', 5)[i], ind)['bear' if i == 0 else 'middle'] for i in range(3)])
        else: sc['exit_s5'] = np.array(x5, float)
        sc['exit_s10'] = np.array([look(rv[10][i]/rv[9][i]-1, rv[10][i]/rv[9][i]-1, q('gp', 10)[i], q('ebit', 10)[i], ind)['bear' if i == 0 else 'middle'] for i in range(3)])
        if tm_fix: sc['tm'] = np.round(np.maximum(.02, np.minimum(.28, q('ebit', 10)))*100)/100
        worth, p5, p10 = np.array(w.value('val')), np.maximum(w.value('p5'), 100), np.maximum(w.value('p10'), 100); px = np.ones((11, 3)); path = np.ones((11, 3))
        for i in range(3):
            for y in range(11):
                t = .01 if y == 0 else y-.48; mk = P*(p5[i]/P)**(t/T5) if t <= T5 else p5[i]*(p10[i]/p5[i])**((t-T5)/5); own = worth[i]*(1+sc['wacc'][i])**t; S, Gt = sr['eq_raise'][y, i]+w.row('raise_x', y)[i], w.row('sbc', y)[i]
                sell = mk*.9 if i in NEED else min(mk*.9, own); pay = min(mk, own); path[y, i] = mk; px[y, i] = (S+Gt)/(S/sell+Gt/pay)/P if S+Gt > 0 else pay/P
            gap = target[i]-w.row('sh', 5)[i]
            for y in SALE[i]: sr['eq_raise'][y, i] = max(0, sr['eq_raise'][y, i]+gap/len(SALE[i])*px[y, i]*P)
        if old is not None and np.abs(px-old).max() < 1e-5 and np.abs(w.row('sh', 5)-target).max() < .01: break
        old = px if old is None else (px+old)/2; sr['px_index'] = old
    w.run(sc, sr, 3); val, p5 = np.array(w.value('val')), np.array(w.value('p5')); net = w.row('cash', 5)-w.row('debt', 5)+sc['other_claims']
    at = lambda x: np.maximum(.01, (x*w.value('e5')+net)/w.row('sh', 5))/(1+sc['wacc'])**w.value('y5'); W = [float((val+sc['w_exit']*(at(x)-w.value('pvexit'))) @ odds) for x in (.75, 1, 1.5)]
    y = float(w.value('y5')[0]); wc = float(sc['wacc'][1]); top = min(W[2], float(p5 @ odds)/1.07**y); low = min(W[0], .75*top)
    word = 'Buy more' if P <= low else 'Start buying' if P <= top else 'Watch' if P <= 1.25*top else 'Avoid'
    if full: return dict(px={c: [round(float(v), 4) for v in sr['px_index'][:, i]] for i, c in enumerate(CASES)}, eq=[[round(float(v), 1) for v in sr['eq_raise'][:, i]] for i in range(3)], x5=[round(float(v), 2) for v in sc['exit_s5']], x10=[round(float(v), 2) for v in sc['exit_s10']], tm=[round(float(v), 3) for v in sc['tm']]), val, p5, W, [low, top], word
    return dict(cases=[round(float(x)) for x in val], p5=[round(float(x)) for x in p5], x5=[round(float(v), 2) for v in sc['exit_s5']], weighted=round(W[1]), start=[round(low), round(top)], word=word)
G0 = {}
def g_cells(w):
    ws = w.m.wb['Inputs']; o = {}
    for r in range(1, 60):
        for k, lab in (('usd', 'Won for one US dollar'),):
            if any(str(ws.cell(r, c).value or '').startswith(lab) for c in range(1, 5)): o[k] = f'E{r}'
    for k, v in o.items(): G0.setdefault(k, ws[v].value)
    return o
def solve():
    w = Workbook('237690').cases(); f, val, p5, W, z, word = go(w, full=True); (OUT/'final_inputs.json').write_text(json.dumps(f, indent=1)+'\n'); print(f); print('value', val.round(1), 'p5', p5.round(1), 'weighted', [round(x, 1) for x in W], 'start', [round(x) for x in z], word, 'odds-price', float(p5@ODDS))
if __name__ == '__main__':
    def main():
        with np.errstate(**QUIET):
            if sys.argv[1] == 'solve': solve()
            else: import whatif; whatif.main()
    big_stack(main)
