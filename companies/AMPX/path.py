"""Solves the share price path of each case, so that new shares are sold at prices the case itself supports. Writes data/processed/px_path.json. Then rebuild.
Rule, written before the run (data/spot_check.md part 2): in 2027 the middle between today's price and the case's own value that day; after that the case's own value.
The own value runs in equal yearly steps from its value today to its year-5 and year-10 prices."""
import json, sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict')]
from evaluator import *
def solve(s, sc, sr, tol=1e-5):
    """Changes sr in place until the path agrees with the values it produces."""
    px = np.array(sr['px_index'], float); sc.update({k: np.array(v, float) for k, v in sc.items()}); sr.update({k: np.array(v, float) for k, v in sr.items()})
    for z in range(400):
        sr['px_index'] = px
        with np.errstate(**QUIET): s.run(sc, sr, 3); v, p5, p10 = (np.maximum(np.array(s.value(k), float), .02) for k in ('val', 'p5', 'p10'))
        own = np.array([v*(p5/v)**(y/5) if y <= 5 else p5*(p10/p5)**((y-5)/5) for y in range(11)])/s.price; new = own.copy(); new[0] = 1; new[1] = (1+own[1])/2
        g = np.abs(new/px-1).max(); px = (px+new)/2
        if g < tol: break
    return z, g
def multiples(s, x=19.2, low=.6):
    """Sales multiple in 2031 that equals x times EBITDA after stock pay, never below the middle of the makers in trouble."""
    m = (s.row('ebitda_adj', 5)-s.row('sbc', 5))/s.row('rev', 5); return [round(max(low, float(x*i)), 2) for i in m]
def main():
    s = Workbook('AMPX'); sc, sr = s.pick({}, np.arange(3)); sc.update({k: np.array(v, float) for k, v in sc.items()}); sr.update({k: np.array(v, float) for k, v in sr.items()})
    with np.errstate(**QUIET): s.run(sc, sr, 3); x5 = multiples(s)
    sc['exit_s5'] = np.array(x5); (R/'companies/AMPX/data/processed/exit.json').write_text(json.dumps(x5)); print('sales multiples 2031', x5); z, g = solve(s, sc, sr)
    print('rounds', z, 'gap', round(float(g), 7), 'values', np.round(s.value('val'), 3), '2031', np.round(s.value('p5'), 2), '2036', np.round(s.value('p10'), 2))
    (R/'companies/AMPX/data/processed/px_path.json').write_text(json.dumps({n: [round(float(i), 4) for i in sr['px_index'][:, j]] for j, n in enumerate(CASES)}))
if __name__ == '__main__': big_stack(main)
