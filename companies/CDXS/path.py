"""Solves, for each case: shares sold each year, their price, and the sale multiples. Writes data/processed/solve.json. Then rebuild. Rules were written before the first run: data/processed/inputs_log.md, parts 3 and 5.
Shares sold: 30 in 2027 in every case. Later years to 2031: what brings year-end cash to the target. Target: 1.06 x loan + 1.6 while market value is under 400, 20 when it is above; without a loan 8, 12 and 20. In the bear a sale in 2031 brings the count to at least 1.5 times.
Price: even yearly steps from today to the case's 2031 price, times 0.85. After 2031 in even growth to the 2036 price.
The 2027 sale comes in the first half, before anyone knows the case, so it goes at one price in all three: today's times 0.80, the company's own record (inputs_log.md parts 6 and 7)."""
import json, sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict'), str(R/'shared/scripts')]
from evaluator import *
from fair_multiple import look, peers
P = R/'companies/CDXS/data/processed'; RATIO = peers(P/'industry_peers.csv')[0]; ISSUED = 109.597529; FREE = np.array([8., 12., 20.]); GROW = np.array([1.5, 1.3, 1.2])
def multiples(s, y, half=None):
    r = lambda k, i: s.row(k, i); g = lambda i: r('rev', i)/r('rev', i-1)-1; a = (g(y), g(min(y+1, 10)), r('gp', y)/r('rev', y), r('ebit', y)/r('rev', y))
    n = len(a[0]); half = np.array([.5, 1, 1]) if half is None else half
    return [round(look(*[float(v[j]) for v in a], RATIO)['middle']*half[j], 3) for j in range(n)]
def solve(s, sc, sr, first=30., rule=True, cut=None, cut1=None, held=False, tol=2e-5, free=FREE, grow=GROW, half=None, scale=1., most=600):
    sc.update({k: np.array(v, float) for k, v in sc.items()}); sr.update({k: np.array(v, float) for k, v in sr.items()}); p0 = s.price; N = len(free)
    if cut is None: cut = np.asarray(sc['cut'], float)
    cut1 = np.asarray(sc['cut1'], float) if cut1 is None else cut1
    px = np.array(sr['px_index'], float); e = np.array(sr['eq_raise'], float); e[:] = np.where(np.arange(11)[:, None] > 5, 0, e); e[0] = 0; e[1] = first; sc['min_cash'] = np.full(N, -500.)
    for z in range(most):
        sr['px_index'], sr['eq_raise'] = px, e
        with np.errstate(**QUIET):
            s.run(sc, sr, N)
            if not held: sc['exit_s5'], sc['exit_s10'] = scale*np.array(multiples(s, 5, half)), scale*np.array(multiples(s, 10, half)); s.run(sc, sr, N)
        p5, p10 = (np.maximum(np.array(s.value(k), float), .05) for k in ('p5', 'p10')); mk = np.array([p0+(p5-p0)*y/5 if y <= 5 else p5*(p10/p5)**((y-5)/5) for y in range(11)]); new = mk/p0*cut; new[0] = 1; new[1] = cut1; ne = e.copy(); gap = 0
        for y in range(2, 11):
            loan = np.asarray(s.row('debt', y), float); cap = mk[y]*np.asarray(s.row('sh', y), float); t = np.where(loan < .5, free, np.where((cap > 400) | (not rule), 20., 1.06*loan+1.6)); d = t-np.asarray(s.row('cash', y), float)
            u = np.maximum(0, e[y]+d); gap = max(gap, np.abs(u-e[y]).max()); ne[y] = e[y]+(.6 if z < 80 else .15)*(u-e[y]); break_ = np.abs(u-e[y]).max() > 30
        sh = np.asarray(s.row('sh', 5), float); need = np.maximum(0, grow*ISSUED-sh)*new[5]*p0
        if z > 60: ne[5] = np.maximum(ne[5], e[5]+need*.6)
        g = max(np.abs(new/px-1).max(), gap/100 if not (need > .02).any() else 1e-3); px = (px+new)/2; e = ne
        if g < tol: break
    sc['min_cash'] = np.full(N, 5.); sr['px_index'], sr['eq_raise'] = px, e
    with np.errstate(**QUIET): s.run(sc, sr, N)
    return z, g
def main():
    s = Workbook('CDXS'); sc, sr = s.pick({}, np.arange(3)); z, g = solve(s, sc, sr); C = ('Bear', 'Base', 'Bull')
    print('rounds', z, 'gap', round(float(g), 6), 'values', np.round(s.value('val'), 3), '2031', np.round(s.value('p5'), 2), '2036', np.round(s.value('p10'), 2)); print('shares 2031 over today', np.round(s.row('sh', 5)/ISSUED, 2))
    x = dict(five=[float(v) for v in sc['exit_s5']], ten=[float(v) for v in sc['exit_s10']], raises={n: [round(float(i), 3) for i in sr['eq_raise'][:, j]] for j, n in enumerate(C)}, px={n: [round(float(i), 4) for i in sr['px_index'][:, j]] for j, n in enumerate(C)}); print(json.dumps(x)); (P/'solve.json').write_text(json.dumps(x))
if __name__ == '__main__': big_stack(main)
