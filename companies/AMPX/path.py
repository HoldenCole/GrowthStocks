"""Solves the share price path of each case, so that new shares are sold at prices the case itself supports. Writes data/processed/px_path.json. Then rebuild.
Rule, written before the run (data/spot_check.md part 2): in 2027 the middle between today's price and the case's own value that day; after that the case's own value.
The own value runs in equal yearly steps from its value today to its year-5 and year-10 prices.
Since 26 December 2026 it also sets the sales multiples by the project formula and the industry ratio (exit.json) and, in base and bull, new shares in 2028 to 2031 so that the count grows 1.3 and 1.2 times in five years (raise.json)."""
import json, sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict'), str(R/'shared/scripts')]
from fair_multiple import look, peers as industry
RATIO = industry(R/'companies/AMPX/data/processed/industry_peers.csv')[0]      # what battery makers sell for today over the formula. It counts to the power one third
from evaluator import *
ISSUED = 146.643613; GROW = {1: 1.3, 2: 1.2}; YR = (2, 3, 4, 5)       # shares on 6 November 2026; base and bull
def solve(s, sc, sr, tol=1e-5, grow=True):
    """Changes sr in place until the path agrees with the values it produces."""
    px = np.array(sr['px_index'], float); sc.update({k: np.array(v, float) for k, v in sc.items()}); sr.update({k: np.array(v, float) for k, v in sr.items()})
    n0 = np.zeros(3)
    for z in range(400):
        for y in YR if grow else (): sr['eq_raise'][y] = n0*px[y]*s.price
        sr['px_index'] = px
        with np.errstate(**QUIET): s.run(sc, sr, 3); v, p5, p10 = (np.maximum(np.array(s.value(k), float), .02) for k in ('val', 'p5', 'p10'))
        own = np.array([v*(p5/v)**(y/5) if y <= 5 else p5*(p10/p5)**((y-5)/5) for y in range(11)])/s.price; new = own.copy(); new[0] = 1; new[1] = (1+own[1])/2
        g = np.abs(new/px-1).max(); px = (px+new)/2
        if grow:
            for j, k in GROW.items(): e = k*ISSUED-float(s.row('sh', 5)[j]); n0[j] = max(0, n0[j]+e/len(YR)); g = max(g, abs(e)/ISSUED if n0[j] else 0)
        if g < tol: break
    return z, g
def peers(s, x=19.2, low=.6):
    """My own peers, for the test: x times EBITDA after stock pay, never below the middle of the makers in trouble."""
    m = (s.row('ebitda_adj', 5)-s.row('sbc', 5))/s.row('rev', 5); return [round(max(low, float(x*i)), 2) for i in m]
def multiples(s, y=5):
    """The project formula at each case's own growth and margins. Bear: 0.8 of it."""
    r = lambda k, i: s.row(k, i); g = lambda i: r('rev', i)/r('rev', i-1)-1; y2 = min(y+1, 10); a = (g(y), g(y2), r('gp', y)/r('rev', y), r('ebit', y)/r('rev', y))
    return [round(look(*[float(v[j]) for v in a], RATIO)['middle']*(.8 if j == 0 else 1), 2) for j in range(3)]
def main():
    s = Workbook('AMPX'); sc, sr = s.pick({}, np.arange(3)); sc.update({k: np.array(v, float) for k, v in sc.items()}); sr.update({k: np.array(v, float) for k, v in sr.items()})
    with np.errstate(**QUIET): s.run(sc, sr, 3); x = dict(five=multiples(s), ten=multiples(s, 10))
    sc['exit_s5'], sc['exit_s10'] = np.array(x['five']), np.array(x['ten']); (R/'companies/AMPX/data/processed/exit.json').write_text(json.dumps(x)); print('sales multiples', x); z, g = solve(s, sc, sr)
    print('rounds', z, 'gap', round(float(g), 7), 'values', np.round(s.value('val'), 3), '2031', np.round(s.value('p5'), 2), '2036', np.round(s.value('p10'), 2))
    print('shares 2031 over today', np.round(s.row('sh', 5)/ISSUED, 3), 'share sales', np.round(sr['eq_raise'][:6].T, 1)); (R/'companies/AMPX/data/processed/raise.json').write_text(json.dumps({n: [0, 0]+[round(float(v), 2) for v in sr['eq_raise'][2:, j]] for j, n in enumerate(CASES)}))
    (R/'companies/AMPX/data/processed/px_path.json').write_text(json.dumps({n: [round(float(i), 4) for i in sr['px_index'][:, j]] for j, n in enumerate(CASES)}))
if __name__ == '__main__': big_stack(main)
