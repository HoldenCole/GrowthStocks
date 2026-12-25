"""Solves the share price path of each case, so that new shares are sold at prices the case itself supports. Writes data/processed/px_path.json. Then rebuild.
Rule, written before the run (data/spot_check.md part 2): one path per case. The case's 2031 price, discounted at its own rate, is the price in every year before; 2027 is halfway from today's price.
After 2031 the price runs in equal yearly steps to the case's 2036 price. New shares bring in 3% less, the fee of the open program."""
import json, sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict')]
from evaluator import *
def solve(s, sc, sr, tol=1e-5):
    """Changes sr in place until the path agrees with the values it produces."""
    px = np.array(sr['px_index'], float); sc.update({k: np.array(v, float) for k, v in sc.items()}); sr.update({k: np.array(v, float) for k, v in sr.items()})
    W = np.asarray(sc['wacc'], float)
    for z in range(400):
        sr['px_index'] = px
        with np.errstate(**QUIET): s.run(sc, sr, 3); v, p5, p10 = (np.maximum(np.array(s.value(k), float), .02) for k in ('val', 'p5', 'p10'))
        own = np.array([p5/(1+W)**(5-y) if y <= 5 else p5*(p10/p5)**((y-5)/5) for y in range(11)])/s.price; new = own.copy(); new[1] = (1+own[1])/2; new *= .97; new[0] = 1
        g = np.abs(new/px-1).max(); px = (px+new)/2
        if g < tol: break
    return z, g
def main():
    s = Workbook('HYLN'); sc, sr = s.pick({}, np.arange(3)); z, g = solve(s, sc, sr)
    print('rounds', z, 'gap', round(float(g), 7), 'values', np.round(s.value('val'), 3), '2031', np.round(s.value('p5'), 2), '2036', np.round(s.value('p10'), 2))
    (R/'companies/HYLN/data/processed/px_path.json').write_text(json.dumps({n: [round(float(i), 4) for i in sr['px_index'][:, j]] for j, n in enumerate(CASES)}))
if __name__ == '__main__': big_stack(main)
