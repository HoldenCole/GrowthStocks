"""Solves the inputs that a rule sets and that depend on the results: the average price of new shares and the 2031 and 2036 multiples. Writes px_path.json and solved.json; then rebuild.
Rule: the market price moves in even yearly steps (equal dollars) from today to the case's own 2031 price, then to its 2036 price. Shares for cash sell 10% under it, stock pay and shares held back for tax go at the path itself. In the bear the 2031 price on the path is not under br_fl."""
import json, sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict')]
from evaluator import *
sys.path.insert(0, str(R/'shared/scripts')); from fair_multiple import look, peers
P = R/'companies/AUR/data/processed'; RATIO = peers(P/'industry_peers.csv')[0]; FAC = np.array([.5, 1, 1]); CUT = .9
def multiples(s, fac=FAC, ratio=RATIO, r10=None):
    r = lambda k, y: s.row(k, y)*1.; g = lambda y: r('rev', y)/r('rev', y-1)-1; f = lambda y, z, ratio=ratio: np.array([look(*map(float, x), ratio)['middle'] for x in zip(g(y), z, r('gp', y)/r('rev', y), r('ebit', y)/r('rev', y))])
    return f(5, g(6))*fac, f(10, g(10)*.85, ratio if r10 is None else r10)*fac
def solve(s, sc, sr, mult=True, tol=1e-5, fac=FAC, ratio=RATIO, cut=CUT, flat=False, geo=False, scale=1., r10=None):
    n = len(sc['prob']); sc.update({k: np.array(v, float) for k, v in sc.items()}); sr.update({k: np.array(v, float) for k, v in sr.items()}); px = np.array(sr['px_index'], float); yr = range(11); q = s.price
    for z in range(800):
        sr['px_index'] = px
        with np.errstate(**QUIET):
            s.run(sc, sr, n); p5, p10 = (np.array(s.value(k), float) for k in ('p5', 'p10')); d = 0
            if mult: a, b = multiples(s, fac, ratio, r10); a, b = np.minimum(12, a*scale), np.minimum(12, b*scale); d = max(np.abs(a-sc['exit_s5']).max(), np.abs(b-sc['exit_s10']).max()); sc['exit_s5'], sc['exit_s10'] = (sc['exit_s5']+a)/2, (sc['exit_s10']+b)/2
        fl = np.maximum(.02, sc['br_fl']); p5, p10 = np.maximum(p5, fl), np.maximum(p10, fl)
        mk = np.array([(q*(p5/q)**(y/5) if geo else q+(p5-q)*y/5) if y <= 5 else p5+(p10-p5)*(y-5)/5 for y in yr])
        if flat: mk = np.full_like(mk, q)
        R_ = lambda k: np.array([s.row(k, y)*1. for y in yr]); cash = np.maximum(0, R_('raise_s')+R_('raise_x')); st = R_('sbc')-R_('bb')
        new = (cash+st)/(cash/(cut*mk)+st/mk)/q; new[0] = 1; g = max(np.abs(new/px-1).max(), d); px = np.maximum((px*2+new)/3, 1e-4)
        if g < tol: break
    sr['px_index'] = px; return z, g
def main():
    s = Workbook('AUR'); sc, sr = s.pick({}, np.arange(3)); z, g = solve(s, sc, sr)
    print('rounds', z, 'gap', round(float(g), 7), 'values', np.round(s.value('val'), 3), 'p5', np.round(s.value('p5'), 2), 'p10', np.round(s.value('p10'), 2), 'mult', np.round(sc['exit_s5'], 3), np.round(sc['exit_s10'], 3), 'shares31', np.round(s.row('sh', 5)), 'raised', np.round(sum(s.row('raise_s', y)+s.row('raise_x', y) for y in range(6))))
    f = lambda x: [round(float(i), 5) for i in x]; (P/'px_path.json').write_text(json.dumps({n: f(sr['px_index'][:, i]) for i, n in enumerate(CASES)})); (P/'solved.json').write_text(json.dumps({'s5': f(sc['exit_s5']), 's10': f(sc['exit_s10'])}))
if __name__ == '__main__': big_stack(main)
