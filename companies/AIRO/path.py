"""Solves, for each case, the inputs that a rule sets and that depend on the results: the share price path, the share sales that fit the limits, the 2031 and 2036 multiples, and the cost of rescue money in 2027.
Writes data/processed/px_path.json and solved.json. Then rebuild. Rules written before the run: data/spot_check.md part 5.
Price of new shares: the case's own value that day, which runs in equal yearly steps from its value today to its year-5 and year-10 prices. In 2027 never above today's price; in 2028 never above the middle between today's price and that value.
Multiple: the middle between 9.8x EBITDA after stock pay and before the extra Danish tax, and what the case's own later cash flows are worth."""
import json, sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict')]
from evaluator import *
PLAN = {1: np.array([18, 20, 20.]), 2: np.array([0, 12, 0.])}; ADV, PART, FLOAT, PEER, SWING, OVERDRAFT, BOOKED, DISCOUNT = 1.74, .15, 24.67, 9.8, 33.8/47.5, 9.1, 3.7, .25
def limit(px, today):
    """Most a year of sales can bring at this price: 15% of volume, and a third of the float when it is worth under $75M."""
    f = FLOAT*px; return .97*np.minimum(ADV*PART*252*px/today, np.where(f < 75, f/3, 1e9))
def quarter(s, k, i): s.A['_q'] = f"{s.meta['col'][f'fq{i}']}{s.R[k]}"; return s.value('_q')
def multiples(s, sc):
    w = sc['wacc']; e = lambda y: s.row('ebitda_adj', y)+s.row('xtax', y)-s.row('sbc', y); far = s.value('fade0')+s.value('tv'); own5 = far/(1+w)**5+sum(s.row('ufcf', y)/(1+w)**(y-5.5) for y in range(6, 11))
    return (PEER*e(5)+own5)/2/s.row('ebitda_adj', 5), (PEER*e(10)+far)/2/s.row('ebitda_adj', 10)
def shortfall(s):
    q = lambda k, i: quarter(s, k, i); H = lambda k: q(k, 1)+q(k, 2)
    june = q('cash', 0)+(q('cash', 2)-q('cash', 0)-H('raise_s')-H('raise_x'))-np.maximum(0, SWING*H('rev_dr')-H('dnwc'))-np.maximum(0, BOOKED+q('claim', 0)-H('claim'))+s.row('raise_s', 1); return june, np.maximum(0, -june-OVERDRAFT)
def solve(s, sc, sr, mult=False, tol=1e-5, plan=None):
    """Changes sc and sr in place until prices, share sales and shortfall agree with the values they produce."""
    plan = plan or PLAN; px = np.array(sr['px_index'], float); sc.update({k: np.array(v, float) for k, v in sc.items()}); sr.update({k: np.array(v, float) for k, v in sr.items()}); live = np.ones(3)
    for z in range(400):
        sr['px_index'] = px
        for y in PLAN: sr['eq_raise'][y] = np.minimum(plan[y], limit(px[y]*s.price, s.price))
        with np.errstate(**QUIET):
            s.run(sc, sr, 3); v, p5, p10 = (np.maximum(np.array(s.value(k), float), .02) for k in ('val', 'p5', 'p10')); june, gap = shortfall(s); cost = DISCOUNT*gap
            if mult: a, b = multiples(s, sc); a, b = (np.where(np.arange(3) == 0, sc[k], x) for k, x in (('exit_eb5', a), ('exit_eb10', b))); d = max(np.abs(a-sc['exit_eb5']).max(), np.abs(b-sc['exit_eb10']).max()); sc['exit_eb5'], sc['exit_eb10'] = a, b
            else: d = 0
        own = np.array([v*(p5/v)**(y/5) if y <= 5 else p5*(p10/p5)**((y-5)/5) for y in range(11)])/s.price; new = own.copy(); new[0] = 1; new[1] = np.minimum(own[1], 1); new[2] = np.minimum(own[2], (1+own[2])/2)
        g = max(np.abs(new/px-1).max(), d, np.abs(cost-sr['short_c'][1]).max()); sr['short_c'][1] = (sr['short_c'][1]+cost)/2; px = (px+new)/2
        if g < tol: break
    return z, g, june, gap
def main():
    s = Workbook('AIRO'); sc, sr = s.pick({}, np.arange(3)); z, g, june, gap = solve(s, sc, sr, True)
    print('rounds', z, 'gap', round(g, 7), 'values', np.round(s.value('val'), 3), 'p5', np.round(s.value('p5'), 2), 'mult', np.round(sc['exit_eb5'], 2), np.round(sc['exit_eb10'], 2), 'raise', np.round(sr['eq_raise'][1:3], 1).tolist(), 'june', np.round(june, 1), 'missing', np.round(gap, 1))
    P = R/'companies/AIRO/data/processed'; f = lambda x: [round(float(i), 4) for i in x]
    (P/'px_path.json').write_text(json.dumps({n: f(sr['px_index'][:, i]) for i, n in enumerate(CASES)}))
    (P/'solved.json').write_text(json.dumps({'raise': {n: f(sr['eq_raise'][:, i]) for i, n in enumerate(CASES)}, 'short_c': {n: round(float(sr['short_c'][1, i]), 4) for i, n in enumerate(CASES)}, 'eb5': f(sc['exit_eb5'][1:]), 'eb10': f(sc['exit_eb10'][1:])}))
if __name__ == '__main__': big_stack(main)
