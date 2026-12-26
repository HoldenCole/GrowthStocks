"""Solves the inputs that a rule sets and that depend on the results: the price of new shares and the 2031 and 2036 sale multiples.
Writes data/processed/solved.json; then run build.py. Rules: shared/MODEL_GUIDE.md. Share sales pay for a cash need, so they go at the market path (even yearly steps from today's price to the case's own price in 2031, then in 2036) less 10%.
Stock pay goes at the lower of that path and the case's own worth. The model has one price a year, so px_index is the average that gives the right number of new shares. Multiple = formula x industry ratio; 0.8 times in the bear."""
import json, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict'), str(R/'shared/scripts')]
from evaluator import *
from fair_multiple import look, peers
RATIO = peers(R/'companies/PARRO/data/processed/industry_peers.csv')[0]; FAC, DISC = np.array([.8, 1, 1]), .9
def multiples(s, ratio=RATIO):
    r = lambda k, y: np.asarray(s.row(k, y)*1.); g = lambda y: r('rev', y)/r('rev', y-1)-1
    f = lambda y, z: np.array([look(*x, ratio)['middle'] for x in zip(g(y), g(z), r('gp', y)/r('rev', y), r('ebit', y)/r('rev', y))])*FAC
    return f(5, 6), f(10, 10)
def solve(s, sc, sr, mult=True, ratio=RATIO, tol=1e-6):
    sc.update({k: np.array(v, float) for k, v in sc.items()}); sr.update({k: np.array(v, float) for k, v in sr.items()}); px = sr['px_index'].copy()
    for z in range(300):
        sr['px_index'] = px
        with np.errstate(**QUIET): s.run(sc, sr, 3)
        v, p5, p10 = (np.maximum(np.array(s.value(k), float), .02) for k in ('val', 'p5', 'p10')); d = 0
        if mult: a, b = multiples(s, ratio); d = max(np.abs(a-sc['exit_s5']).max(), np.abs(b-sc['exit_s10']).max()); sc['exit_s5'], sc['exit_s10'] = np.asarray(a, float), np.asarray(b, float)
        mk = np.array([(p5/s.price)**(y/5) if y <= 5 else p5/s.price*(p10/p5)**((y-5)/5) for y in range(11)]); own = np.array([v*(p5/v)**(y/5) if y <= 5 else p5*(p10/p5)**((y-5)/5) for y in range(11)])/s.price; own[0] = np.minimum(own[0], 1)
        Q = lambda k: np.array([np.asarray(s.row(k, y)*1.)*np.ones(3) for y in range(11)]); cash, sbc = Q('raise_s')+Q('raise_x'), Q('sbc'); new = (cash+sbc)/(cash/(DISC*mk)+sbc/np.minimum(mk, own)); g = max(np.abs(new/px-1).max(), d); px = (px+new)/2
        if g < tol: break
    return z, g
KEEP = .67                                               # bear price in 2031 over today: middle of 0.54 and 0.80, the two readings for loss-makers with sales over US$100M, under 4 times sales
def main():
    s = Workbook('PARRO'); old = getattr(sys.modules.get('model_PARRO'), 'BEAR_K', None) or json.loads((Path(__file__).parent/'data/processed/solved.json').read_text()).get('bear_k', 1.); lo, hi, k = .8, 1.8, old
    for _ in range(18):                                  # bear new orders from 2028 on, one factor for all regions
        k = (lo+hi)/2; sc, sr = s.pick({}, np.arange(3)); sr = {a: np.array(b, float) for a, b in sr.items()}
        for a in ('n_eu', 'n_us', 'n_rw'): sr[a][2:, 0] *= k/old
        z, g = solve(s, sc, sr); lo, hi = (k, hi) if s.value('p5')[0]/s.price < KEEP else (lo, k)
    print('bear factor', round(k, 4), 'price kept', round(float(s.value('p5')[0]/s.price), 4), 'bear sales 2031 over 2026', round(float(s.row('rev', 5)[0]/s.row('rev', 0)[0]), 3)); f = lambda x: [round(float(i), 4) for i in x]
    print('rounds', z, 'gap', round(g, 7), 'values', np.round(s.value('val'), 3), 'p5', np.round(s.value('p5'), 2), 'mult', np.round(sc['exit_s5'], 3), np.round(sc['exit_s10'], 3))
    (Path(__file__).parent/'data/processed/solved.json').write_text(json.dumps({'bear_k': round(k, 4), 'px': {n: f(sr['px_index'][:, i]) for i, n in enumerate(CASES)}, 's5': f(sc['exit_s5']), 's10': f(sc['exit_s10'])}))
if __name__ == '__main__': big_stack(main)
