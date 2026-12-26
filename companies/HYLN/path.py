"""Solves the share price path of each case, so that new shares are sold at prices the case itself supports. Writes data/processed/px_path.json. Then rebuild.
Rule, written before the run (data/spot_check.md part 2): one path per case. The case's 2031 price, discounted at its own rate, is the price in every year before; 2027 is halfway from today's price.
After 2031 the price runs in equal yearly steps to the case's 2036 price. New shares bring in 3% less, the fee of the open program.
Since 26 December 2026 it also sets the sales multiples by the project formula with the industry ratio (half of it in the bear), and a share sale in the bear in 2031 so that its count grows 1.5 times in five years (exit.json)."""
import json, sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict'), str(R/'shared/scripts')]
from evaluator import *
from fair_multiple import look, peers
RATIO = peers(R/'companies/HYLN/data/processed/industry_peers.csv')[0]
ISSUED = 178.923821      # shares on 6 November 2026, cover page
def multiples(s, y=5):
    """The project formula at each case's own growth and margins. Bear: half of it."""
    r = lambda k, i: s.row(k, i); g = lambda i: r('rev', i)/r('rev', i-1)-1; a = (g(y), g(min(y+1, 10)), r('gp', y)/r('rev', y), r('ebit', y)/r('rev', y))
    return [round(look(*[float(v[j]) for v in a], RATIO)['middle']*(.5 if j == 0 else 1), 2) for j in range(3)]
def solve(s, sc, sr, tol=1e-5, grow=True, held=False):
    """Changes sr in place until the path agrees with the values it produces."""
    px = np.array(sr['px_index'], float); sc.update({k: np.array(v, float) for k, v in sc.items()}); sr.update({k: np.array(v, float) for k, v in sr.items()})
    W = np.asarray(sc['wacc'], float); n0 = 0.
    if not held:
        with np.errstate(**QUIET): s.run(sc, sr, 3)
        sc['exit_s5'], sc['exit_s10'] = np.array(multiples(s)), np.array(multiples(s, 10))
    for z in range(400):
        sr['px_index'] = px
        if grow: sr['eq_raise'][5, 0] = n0*px[5, 0]*s.price
        with np.errstate(**QUIET): s.run(sc, sr, 3); v, p5, p10 = (np.maximum(np.array(s.value(k), float), .02) for k in ('val', 'p5', 'p10'))
        own = np.array([p5/(1+W)**(5-y) if y <= 5 else p5*(p10/p5)**((y-5)/5) for y in range(11)])/s.price; new = own.copy(); new[1] = (1+own[1])/2; new *= .97; new[0] = 1
        g = np.abs(new/px-1).max(); px = (px+new)/2
        if grow: e = 1.5*ISSUED-float(s.row('sh', 5)[0]); n0 = max(0., n0+e); g = max(g, abs(e)/ISSUED if n0 else 0)
        if g < tol: break
    return z, g
def main():
    s = Workbook('HYLN'); sc, sr = s.pick({}, np.arange(3)); z, g = solve(s, sc, sr)
    print('rounds', z, 'gap', round(float(g), 7), 'values', np.round(s.value('val'), 3), '2031', np.round(s.value('p5'), 2), '2036', np.round(s.value('p10'), 2))
    x = dict(five=[float(v) for v in sc['exit_s5']], ten=[float(v) for v in sc['exit_s10']], raise_bear_2031=round(float(sr['eq_raise'][5, 0]), 3)); print(x, 'shares 2031 over today', np.round(s.row('sh', 5)/ISSUED, 3)); (R/'companies/HYLN/data/processed/exit.json').write_text(json.dumps(x))
    (R/'companies/HYLN/data/processed/px_path.json').write_text(json.dumps({n: [round(float(i), 4) for i in sr['px_index'][:, j]] for j, n in enumerate(CASES)}))
if __name__ == '__main__': big_stack(main)
