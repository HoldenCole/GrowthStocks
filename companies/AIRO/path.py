"""Solves, for each case, the inputs that a rule sets and that depend on the results: the share price path, the share sales that fit the limits, the 2031 and 2036 multiples, and the cost of rescue money in 2027.
Writes data/processed/px_path.json and solved.json. Then rebuild. Rules written before the run: data/spot_check.md part 5.
Price of new shares, changed on 26 December 2026 (MODEL_GUIDE.md, year-five sale multiples, point 6). All share sales fund a cash need, so they go at the market path: even yearly steps, in per cent, from today's price to the case's year-5 price, then to its year-10 price. The sales are already net of the 3% fee of the at-the-market plan, which is the discount.
Stock pay goes at the lower of that path and the case's own worth that year. The model has one price a year, so px_index is the average that gives the right number of new shares.
Multiple, changed on 26 December 2026: value over sales from the project's formula (shared/scripts/fair_multiple.py), with the growth and margins of the case. Half of it in the bear. The case's own cash flows are no longer used.
Buyer in 2028: never less than the market path at the end of 2028, unless the drone unit is sold for parts (bear)."""
import json, sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict')]
from evaluator import *
PLAN = {1: np.array([18, 20, 20.]), 2: np.array([0, 12, 0.])}; ADV, PART, FLOAT, PEER, SWING, OVERDRAFT, BOOKED, DISCOUNT = 1.74, .15, 24.67, 9.8, 33.8/47.5, 9.1, 3.7, .25
sys.path.insert(0, str(R/'shared/scripts')); from fair_multiple import look, peers
RATIO = peers(R/'companies/AIRO/data/processed/industry_peers.csv')[0]
FAC = np.array([.5, 1, 1]); DEAL = np.array([.5, 1.1, 2.7])      # share of the formula used; what past deals say a buyer pays, times drone sales
def limit(px, today):
    """Most a year of sales can bring at this price: 15% of volume, and a third of the float when it is worth under $75M."""
    f = FLOAT*px; return .97*np.minimum(ADV*PART*252*px/today, np.where(f < 75, f/3, 1e9))
def quarter(s, k, i): s.A['_q'] = f"{s.meta['col'][f'fq{i}']}{s.R[k]}"; return s.value('_q')
def multiples(s, sc):
    r = lambda k, y: s.row(k, y)*1.; g = lambda y: r('rev', y)/r('rev', y-1)-1; f = lambda y, z: np.array([look(*x, RATIO)['middle'] for x in zip(g(y), g(z), r('gp', y)/r('rev', y), r('ebit', y)/r('rev', y))])*FAC
    return f(5, 6), f(10, 10)
def buyer(s, sc, px2):
    """Times drone sales a buyer pays at the end of 2028"""
    m = (px2*s.price*s.row('sh', 2)-s.row('cash', 2)+s.row('debt', 2)+sc['sale_cost'])/s.row('rev_dr', 2); return np.where(np.arange(3) == 0, sc['sale_s'], np.maximum(DEAL, m))
def shortfall(s):
    q = lambda k, i: quarter(s, k, i); H = lambda k: q(k, 1)+q(k, 2)
    june = q('cash', 0)+(q('cash', 2)-q('cash', 0)-H('raise_s')-H('raise_x'))-np.maximum(0, SWING*H('rev_dr')-H('dnwc'))-np.maximum(0, BOOKED+q('claim', 0)-H('claim'))+s.row('raise_s', 1); return june, np.maximum(0, -june-OVERDRAFT)
def solve(s, sc, sr, mult=False, tol=1e-5, plan=None, floor=True, need=True, pay=True):
    """Changes sc and sr in place until prices, share sales and shortfall agree with the values they produce."""
    plan = plan or PLAN; px = np.array(sr['px_index'], float); mk = px.copy(); sc.update({k: np.array(v, float) for k, v in sc.items()}); sr.update({k: np.array(v, float) for k, v in sr.items()}); live = np.ones(3)
    for z in range(400):
        sr['px_index'] = px
        for y in PLAN: sr['eq_raise'][y] = np.minimum(plan[y], limit(mk[y]*s.price, s.price))
        with np.errstate(**QUIET):
            s.run(sc, sr, 3); v, p5, p10 = (np.maximum(np.array(s.value(k), float), .02) for k in ('val', 'p5', 'p10')); june, gap = shortfall(s); cost = DISCOUNT*gap
            if mult: a, b = multiples(s, sc); a, b = (np.asarray(x, float) for k, x in (('exit_s5', a), ('exit_s10', b))); d = max(np.abs(a-sc['exit_s5']).max(), np.abs(b-sc['exit_s10']).max()); sc['exit_s5'], sc['exit_s10'] = a, b
            else: d = 0
            if floor: b2 = buyer(s, sc, mk[2]); d = max(d, np.abs(b2-sc['sale_s']).max()); sc['sale_s'] = (sc['sale_s']+b2)/2
        own = np.array([v*(p5/v)**(y/5) if y <= 5 else p5*(p10/p5)**((y-5)/5) for y in range(11)])/s.price; held = own.copy(); held[1] = np.minimum(own[1], 1); held[2] = np.minimum(own[2], (1+own[2])/2)      # held: the rule until today, for the comparison only
        m2 = np.array([(p5/s.price)**(y/5) if y <= 5 else p5/s.price*(p10/p5)**((y-5)/5) for y in range(11)]) if need else held; low = np.minimum(m2, own) if pay else held; R_ = lambda k: np.array([s.row(k, y)*1. for y in range(11)]); cash, sbc = R_('raise_s')+R_('raise_x'), R_('sbc')
        new = (cash+sbc)/(cash/m2+sbc/low); new[0] = 1; m2 = np.maximum(m2, 1e-6); d = max(d, np.abs(m2/mk-1)[1:].max()); mk = (mk+m2)/2; mk[0] = 1
        g = max(np.abs(new/px-1).max(), d, np.abs(cost-sr['short_c'][1]).max()); sr['short_c'][1] = (sr['short_c'][1]+cost)/2; px = (px+new)/2
        if g < tol: break
    return z, g, june, gap
def main():
    s = Workbook('AIRO'); sc, sr = s.pick({}, np.arange(3)); z, g, june, gap = solve(s, sc, sr, True)
    print('rounds', z, 'gap', round(g, 7), 'values', np.round(s.value('val'), 3), 'p5', np.round(s.value('p5'), 2), 'mult', np.round(sc['exit_s5'], 3), 'sale', np.round(sc['sale_s'], 3), np.round(sc['exit_s10'], 2), 'raise', np.round(sr['eq_raise'][1:3], 1).tolist(), 'june', np.round(june, 1), 'missing', np.round(gap, 1))
    P = R/'companies/AIRO/data/processed'; f = lambda x: [round(float(i), 4) for i in x]
    (P/'px_path.json').write_text(json.dumps({n: f(sr['px_index'][:, i]) for i, n in enumerate(CASES)}))
    (P/'solved.json').write_text(json.dumps({'raise': {n: f(sr['eq_raise'][:, i]) for i, n in enumerate(CASES)}, 'short_c': {n: round(float(sr['short_c'][1, i]), 4) for i, n in enumerate(CASES)}, 's5': f(sc['exit_s5'][1:]), 's10': f(sc['exit_s10'][1:]), 'sale': f(sc['sale_s'][1:])}))
if __name__ == '__main__': big_stack(main)
