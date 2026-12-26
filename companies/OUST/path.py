"""Solves, for each case, the inputs a rule sets and that depend on results: the price of new shares, the extra shares that match the record, the 2031 and 2036 multiples and the least a buyer pays in 2028. Writes solved.json and multiple_inputs.json. Then rebuild.
Rules, written before the run (data/spot_check.md part 2):
- Stock pay is divided by the market price path: even yearly steps from today to the case's 2031 and 2036 price (guide, point 6c). No case needs money (cash never falls below $60M), so shares sold only to match the record of share growth go at the lower of that path and the case's own worth (6b). The engine takes one price a year, so px_index is the blend that gives exactly both share counts.
- Count of shares in 2031 against 72.997M issued today: base 1.3, bull 1.2, bear at least 1.2. Extra sales fall evenly in 2028, 2029 and 2030.
- Multiples from the shared formula with the case's growth and margins and the industry ratio; 0.8 of it in the bear.
- Buyer at the end of 2028: 3.4 (base), 5.9 (bull), the bear multiple plus 25% (bear), never less than the case's own worth at that date."""
import json, sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict')]
from evaluator import *
sys.path.insert(0, str(R/'shared/scripts')); from fair_multiple import look, peers
P = R/'companies/OUST/data/processed'; RATIO = peers(P/'industry_peers.csv')[0]; ISSUED = 72.997169; WANT = np.array([1.2, 1.3, 1.2]); FAC = np.array([.8, 1, 1]); DEAL = np.array([0, 3.45, 5.88])
def facts(s, y, z):
    r = lambda k, t: s.row(k, t)*1.; g = lambda t: r('rev', t)/r('rev', t-1)-1; return g(y), g(z), r('gp', y)/r('rev', y), r('ebit', y)/r('rev', y)
def solve(s, sc, sr, mult=True, tol=1e-5, want=WANT, plan=None, floor=True):
    """Changes sc and sr in place. plan: fixed share sales {year: array} at the market path, for the test of early money."""
    sc.update({k: np.array(v, float) for k, v in sc.items()}); sr.update({k: np.array(v, float) for k, v in sr.items()}); px = np.array(sr['px_index'], float); eq = np.array(sr['eq_raise'], float); n = px.shape[1]
    for z in range(500):
        sr['px_index'], sr['eq_raise'] = px, eq
        with np.errstate(**QUIET):
            s.run(sc, sr, n); v, p5, p10 = (np.maximum(np.array(s.value(k), float), .02) for k in ('val', 'p5', 'p10')); gap = 0
            if mult:
                a, b = (np.array([look(*x, RATIO)['middle'] for x in zip(*facts(s, *y))])*FAC for y in ((5, 6), (10, 10))); gap = np.abs(a-sc['exit_s5']).max(); sc['exit_s5'], sc['exit_s10'] = a, b
            own = np.array([v*(p5/v)**(y/5) if y <= 5 else p5*(p10/p5)**((y-5)/5) for y in range(11)])
            if floor:
                y2 = float(s.value('y5')[0])-3; w = v*(p5/v)**(y2/(y2+3)); least = (w*s.row('sh', 2)-s.row('cash', 2))/s.row('rev', 2); d = np.where(np.arange(n) == 0, 1.25*sc['exit_s5'], DEAL); b2 = np.maximum(d, least); gap = max(gap, np.abs(b2-sc['bu_x']).max()); sc['bu_x'] = (sc['bu_x']+b2)/2
            mk = np.array([s.price*(p5/s.price)**(y/5) if y <= 5 else p5*(p10/p5)**((y-5)/5) for y in range(11)]); low = np.minimum(mk, own)/s.price; mk = mk/s.price; new = mk.copy(); new[0] = low[0] = 1
            for y in range(1, 11): sb = s.row('sbc', y); new[y] = (sb+eq[y])/(sb/mk[y]+eq[y]/low[y])
            if plan:
                for y, x in plan.items(): cash = np.asarray(x, float); sb = s.row('sbc', y); new[y] = (cash+sb)/(cash/(.9*mk[y])+sb/mk[y])
            sh = s.row('sh', 5); miss = want*ISSUED-sh; add = np.zeros_like(eq)
            for y in (2, 3, 4): add[y] = np.maximum(0, eq[y]+miss/3*low[y]*s.price*.8)
            if plan:
                for y, x in plan.items(): add[y] = x
        g = max(gap, np.abs(new/px-1).max(), np.abs(add-eq).max()/10); px = (px+new)/2; eq = add
        if g < tol: break
    return z, g
def main():
    s = Workbook('OUST'); sc, sr = s.pick({}, np.arange(3)); z, g = solve(s, sc, sr); f = lambda x: [round(float(i), 4) for i in x]
    print('rounds', z, 'gap', round(float(g), 7), 'values', np.round(s.value('val'), 2), 'p5', np.round(s.value('p5'), 2), 's5', np.round(sc['exit_s5'], 3), 'sale', np.round(sc['bu_x'], 2), 'shares', np.round(s.row('sh', 5)/ISSUED, 3), 'cash', np.round([s.row('cash', y).min() for y in range(1, 6)], 0))
    (P/'solved.json').write_text(json.dumps(dict(px={n: f(sr['px_index'][:, i]) for i, n in enumerate(CASES)}, eq={n: [round(float(x), 2) for x in sr['eq_raise'][:, i]] for i, n in enumerate(CASES)}, s5=f(sc['exit_s5']), s10=f(sc['exit_s10']), sale=f(sc['bu_x']))))
    K = ('growth_this_year', 'growth_next_year', 'gross_margin_full_cost', 'operating_margin_after_stock_pay'); F = {y: facts(s, *y) for y in ((5, 6), (10, 10))}
    c = {n: {t: dict(zip(K, [round(float(x[i]), 4) for x in F[y]]), industry_ratio=round(RATIO, 3), formula_middle_without_industry=round(look(*[float(x[i]) for x in F[y]])['middle'], 3), used_times_sales=round(float(sc[k][i]), 3)) for t, y, k in (('y2031', (5, 6), 'exit_s5'), ('y2036', (10, 10), 'exit_s10'))} for i, n in enumerate(CASES)}
    for n in CASES: c[n]['y2036']['note'] = 'No year eleven in the model, so 2036 growth stands for the next year too'
    c['Base']['six_listed_peers_middle'] = c['Bull']['six_listed_peers_middle'] = 4.575; own = {'Bear': (.8, [1.78, 3.52, .23]), 'Base': (1, [2.71, 3.45, 5.88]), 'Bull': (1, [5.63, 5.88, 6.74])}
    for n, (k, v) in own.items(): c[n]['own_peers_and_deals_for_the_test'] = round(k*float(np.median(v)), 2)
    (P/'multiple_inputs.json').write_text(json.dumps(dict(written='2026-12-26, after the review. The growth and margins of each case were set in model.py before the run. The multiples follow from them by rule and were not moved', rule='shared/MODEL_GUIDE.md, Year-five sale multiples (second version); shared/scripts/fair_multiple.py', unit='enterprise value over sales', circle='None. Growth and margins do not depend on the multiple', company='OUST', bear_factor='0.8. Ouster loses money, but its sales are over $100M (224.7 in twelve months, 198.0 without royalties)', own_test='Bear: 0.8 of the middle of Hesai, RoboSense and Innoviz. Base: middle of the FARO, Stereolabs and RealSense deals. Bull: middle of Novanta, Cognex and the RealSense deal. Second test, from the reviewer: the middle of all six listed peers, 4.6, in base and bull', cases=c), indent=1)+'\n')
if __name__ == '__main__': big_stack(main)
