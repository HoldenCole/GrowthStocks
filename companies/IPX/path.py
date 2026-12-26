"""Solves the share price path of each case, so that new shares are sold at prices the case itself supports. Writes data/processed/px_path.json. Then rebuild.
Rule (data/spot_check.md part 5): the planned sale in the first half of 2027 follows today's price in every case, because nobody knows the case yet: 85% of it after the price cut and fees. After that the case's own price less 10%.
Own price in base and bull: what buyers pay in June 2031 at my sales multiple, brought back at the discount rate, then in equal steps to June 2036. New shares are sold in the middle of each June year.
Own price in bear: what a holder would get if the company stopped in June 2027, before any later sale. It does not depend on later sales, so it cannot feed on itself.
Since 26 December 2026 it also sets the sales multiples of base and bull by the project formula with the industry ratio (exit.json). The bear is a stop and keeps its own."""
import json, sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict'), str(R/'shared/scripts')]
from evaluator import *
from fair_multiple import look, peers
RATIO = peers(R/'companies/IPX/data/processed/industry_peers.csv')[0]
CUT, NOW = .90, .85
class Book(Workbook):
    """The shared evaluator assumes a part year in the first column and one input column for it. IperionX has whole years, so an empty first year is added. Titan's value and the margin after 2036 come from formulas, not from Inputs."""
    def __init__(s, t):
        super().__init__(t); s.series = {k: [[np.nan]+x for x in v] for k, v in s.series.items()}; s.ny += 1; s.fy = [s.meta['col'][f'fy{i}'] for i in range(s.ny)]
    def run(s, sc, sr, n): return super().run({k: v for k, v in sc.items() if k not in ('other_claims', 'tm')}, sr, n)
def multiples(s, sc, k, y):
    """The project formula at each case's own growth and margins. A case that stops has no buyer at a multiple, so it keeps its own."""
    r = s.row; g = lambda i: r('rev', i)/r('rev', i-1)-1; a = (g(y), g(min(y+1, 10)), r('gp', y)/r('rev', y), r('ebit', y)/r('rev', y)); w = np.broadcast_to(np.asarray(sc['w_exit'], float), 3)
    return np.array([round(look(*[float(v[j]) for v in a], RATIO)['middle'], 2) if w[j] > 0 else float(np.broadcast_to(sc[k], 3)[j]) for j in range(3)])
def solve(s, sc, sr, tol=1e-5, held=False):
    px = np.array(sr['px_index'], float); sc.update({k: np.array(v, float) for k, v in sc.items()}); sr.update({k: np.array(v, float) for k, v in sr.items()}); 
    if not held:
        with np.errstate(**QUIET): s.run(sc, sr, 3)
        sc['exit_s5'], sc['exit_s10'] = multiples(s, sc, 'exit_s5', 5), multiples(s, sc, 'exit_s10', 10)
    for z in range(600):
        sr['px_index'] = px
        with np.errstate(**QUIET): s.run(sc, sr, 3); p5, p10 = (np.maximum(np.array(s.value(k), float), .05) for k in ('p5', 'p10')); stop = np.maximum(.05, (sc['proc_px']+s.row('cash', 1)-s.row('debt', 1)+s.row('v_ti', 1)-sc['close_c'])/s.row('sh', 1))
        w = sc['wacc']; T = lambda y: y-1                     # FY27 = now, June 2031 = 4.5 years on
        new = np.array([np.where(sc['w_exit'] > 0, p5/(1+w)**(4.5-T(y)) if T(y) <= 4.5 else p5*(p10/p5)**((T(y)-4.5)/5), stop) for y in range(1, 11)])/s.price*CUT; new[0] = NOW
        new = np.vstack([np.ones((1, 3)), new]); px = np.nan_to_num(px, nan=1.)
        g = np.nanmax(np.abs(new/px-1)); px = .6*px+.4*new
        if g < tol: break
    return z, g
def main():
    s = Book('IPX'); sc, sr = s.pick({}, np.arange(3)); z, g = solve(s, sc, sr)
    print('rounds', z, 'gap', round(float(g), 7), 'values', np.round(s.value('val'), 3), 'FY31', np.round(s.value('p5'), 2), 'FY36', np.round(s.value('p10'), 2), 'shape', sr['px_index'].shape)
    P = sr['px_index']; x = dict(five=[float(v) for v in sc['exit_s5']], ten=[float(v) for v in sc['exit_s10']]); print(x); (R/'companies/IPX/data/processed/exit.json').write_text(json.dumps(x))
    (R/'companies/IPX/data/processed/px_path.json').write_text(json.dumps({n: [round(float(i), 5) for i in P[:, j]] for j, n in enumerate(CASES)}))
if __name__ == '__main__': big_stack(main)
