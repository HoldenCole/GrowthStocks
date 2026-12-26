"""Solves the inputs that a rule sets and that depend on the results: the average price of new shares and the 2031 and 2036 multiples. Writes data/processed/px_path.json and solved.json; then rebuild.
Rules, written before the run: data/spot_check.md part 1. Cash sales go at the market path less 10%, Toyota at $5.03, stock pay at the market path itself (project rule 6c, fifth run; runs one to four used the case's own worth when lower).
In the bear the 2031 price on the path is not below what failed makers of new hardware were worth on average (br_fl)."""
import json, sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict')]
from evaluator import *
sys.path.insert(0, str(R/'shared/scripts')); from fair_multiple import look, peers
P = R/'companies/JOBY/data/processed'; RATIO = peers(P/'industry_peers.csv')[0]; FAC = np.array([.8, 1, 1]); CUT, TOY = .9, 5.03
def multiples(s, fac=FAC, ratio=RATIO):
    r = lambda k, y: s.row(k, y)*1.; g = lambda y: r('rev', y)/r('rev', y-1)-1; f = lambda y, z: np.array([look(*map(float, x), ratio)['middle'] for x in zip(g(y), g(z), r('gp', y)/r('rev', y), r('ebit', y)/r('rev', y))])
    return f(5, 6)*fac, f(10, 10)*fac
def solve(s, sc, sr, mult=True, tol=1e-5, fac=FAC, ratio=RATIO, cut=CUT, flat=False, scale=1., staff=1.):
    """Changes sc and sr in place until the share price and the multiples agree with the values they give. scale moves the multiples up or down"""
    n = len(sc['prob']); sc.update({k: np.array(v, float) for k, v in sc.items()}); sr.update({k: np.array(v, float) for k, v in sr.items()}); px = np.array(sr['px_index'], float)
    for z in range(500):
        sr['px_index'] = px
        with np.errstate(**QUIET):
            s.run(sc, sr, n); p5, p10 = (np.maximum(np.array(s.value(k), float), .02) for k in ('p5', 'p10')); d = 0
            if mult: a, b = multiples(s, fac, ratio); a = np.minimum(12, a*scale); d = max(np.abs(a-sc['exit_s5']).max(), np.abs(b-sc['exit_s10']).max()); sc['exit_s5'], sc['exit_s10'] = (sc['exit_s5']+a)/2, (sc['exit_s10']+b)/2
        q = s.price; yr = range(11); fl = np.array([sc['br_fl'][i] if sc['never'][i] > 0 else .02 for i in range(n)]); p5, p10 = np.maximum(p5, fl), np.maximum(p10, fl)
        mk = np.array([q*(p5/q)**(y/5) if y <= 5 else p5*(p10/p5)**((y-5)/5) for y in yr])
        if flat: mk = np.full_like(mk, q)
        R_ = lambda k: np.array([s.row(k, y)*1. for y in yr]); toy = sr['toy']; cash = np.maximum(0, R_('raise_s')+R_('raise_x')-toy); sbc = R_('sbc')
        new = (cash+toy+sbc)/(cash/(cut*mk)+toy/TOY+sbc/(staff*mk))/q; new[0] = 1; g = max(np.abs(new/px-1).max(), d); px = np.maximum((px+new)/2, 1e-4)
        if g < tol: break
    sr['px_index'] = px; return z, g
def main():
    s = Workbook('JOBY'); sc, sr = s.pick({}, np.arange(3)); z, g = solve(s, sc, sr)
    print('rounds', z, 'gap', round(float(g), 7), 'values', np.round(s.value('val'), 3), 'p5', np.round(s.value('p5'), 2), 'mult', np.round(sc['exit_s5'], 3), np.round(sc['exit_s10'], 3), 'shares31', np.round(s.row('sh', 5)))
    f = lambda x: [round(float(i), 5) for i in x]
    (P/'px_path.json').write_text(json.dumps({n: f(sr['px_index'][:, i]) for i, n in enumerate(CASES)})); (P/'solved.json').write_text(json.dumps({'s5': f(sc['exit_s5']), 's10': f(sc['exit_s10'])}))
if __name__ == '__main__': big_stack(main)
