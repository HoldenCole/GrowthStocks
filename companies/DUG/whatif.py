"""One change at a time, on the workbook's own formulas. Each case's share price path is reset to fit its new year-five and year-ten prices, and planned sales are made at the lower of that path less 13% and the case's own worth. Planned sales keep their size in A$. Writes data/processed/whatif.json. Run after a build."""
import json, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'companies/DUG'), str(R/'shared/strict')]
import strict_test; from evaluator import *
FX0 = .6519; SALE = [[0, 1], [1, 3, 8], [1, 3]]; ODDS = np.array([.35, .45, .20])

COUNT = 135.505172*135.505172/99.473544   # shares in June 2031 if the last five years repeat, millions

def go(w, ch=None, odds=ODDS, fx=FX0, me=0., rounds=60, own=(0, 1, 2), solve=0, full=False, first=True):
    """ch: {key: number, list of three, or function(old value, case number)}"""
    cell = w.m.wb['Inputs']['E15']
    if cell.value != fx: cell.value = fx; w.code = {}
    sc, sr = w.pick({}, np.arange(3)); sc = {k: v.copy() for k, v in sc.items()}; sr = {k: v.copy() for k, v in sr.items()}; f = FX0/fx
    for k in ('min_tax', 'min_cash', 'nol0', 'other_claims'): sc[k] = sc[k]*f
    for k in ('dep_hall_r', 'dep_prop_r', 'amort_d'): sr[k] = sr[k]*f
    for k, v in (ch or {}).items():
        t = sc if k in sc else sr
        for i in range(3):
            old = t[k][i] if k in sc else t[k][:, i].copy(); new = v(old, i) if callable(v) else v[i] if isinstance(v, (list, tuple)) else v
            if k in sc: sc[k][i] = new
            else: sr[k][:, i] = new
    old = None; solve = np.array(solve if isinstance(solve, list) else [0, solve, solve], float); on = solve.any()
    for z in range(rounds):
        w.run(sc, sr, 3); worth = np.array(w.value('val'))/w.price; p5, p10 = np.maximum(w.value('p5'), .05)/w.price, np.maximum(w.value('p10'), .05)/w.price; px = np.ones((11, 3))
        for i in range(3):
            a, b = p5[i], p10[i]; v = [a**(j/5) for j in range(1, 6)]+[a*(b/a)**(j/5) for j in range(1, 6)]
            if i == 0: v[:5] = [.85, .55, min(.55, (.55*a)**.5), a, a]
            for j in SALE[i]: v[j] = v[j]*.87 if i not in own or (first and (i, j) == (0, 0)) else min(v[j]*.87, worth[i]*(1+sc['wacc'][i])**j)   # own worth, grown to the middle of that year. The next sale, months away, follows the market
            px[1:, i] = v
        if on:                                  # the FY30 sale is sized so that base and bull reach the count
            for i in (1, 2): sr['eq_raise'][4, i] = max(0, sr['eq_raise'][4, i]+(solve[i]-w.row('sh', 5)[i])*px[4, i]*w.price)
        if old is not None and np.abs(px-old).max() < 1e-5 and (not on or np.abs(w.row('sh', 5)[1:]-solve[1:]).max() < .005): sr['px_index'] = px; break
        old = px if old is None else (px+old)/2; px = sr['px_index'] = old
    w.run(sc, sr, 3); val, p5 = np.array(w.value('val')), np.array(w.value('p5')); net = w.row('cash', 5)-w.row('debt', 5)+sc['other_claims']
    at = lambda x: np.maximum(.01, (x*w.value('e5')+net)/w.row('sh', 5))/(1+sc['wacc'])**w.value('y5'); W = [float((val+sc['w_exit']*(at(x)-w.value('pvexit'))) @ odds) for x in (.75, 1, 1.5)]
    pv = 5.2017; y = float(w.value('y5')[0]); wc = float(sc['wacc'][1]); fair = [me*pv+(1-me)*x for x in W]; cap = (me*pv*(1+wc)**y+(1-me)*float(p5 @ odds))/1.07**y; top = min(fair[2], cap); low = min(fair[0], .75*top); P = w.price
    word = 'Buy more' if P <= low else 'Start buying' if P <= top else 'Watch' if P <= 1.25*top else 'Avoid'
    if full: return px, sr['eq_raise'], w.row('sh', 5), w.row('sh', 5)/135.505172
    return dict(cases=[round(float(x), 2) for x in val], p5=[round(float(x), 2) for x in p5], weighted=round(fair[1], 2), start=[round(low, 2), round(top, 2)], word=word)

after = lambda f, a=2: (lambda v, i: np.r_[v[:a], [f(x) for x in v[a:]]]); only = lambda c, f: (lambda v, i: f(v) if i in c else v)
M = lambda b, m, u: dict(exit_s5=[b, m, u], sale_x=b)   # year-five multiples, and the buyer's price in the bear
T = [('now', 'Model as it stands', {}, {}), ('idea', 'Big idea counted at 2%', {}, dict(me=.02)),
 ('own', 'Year-five multiples: my own first ones from peers (2.3x and 2.85x, Cegal out)', M(1.72, 2.244, 2.792), {}), ('form', 'Formula without the industry ratio', M(1.92, 3.00, 4.37), {}), ('all13', 'Industry ratio from all 13 names alike (0.74)', M(1.76, 2.72, 3.96), {}), ('gap', 'The whole industry gap lasts (ratio in full, not to the power one third)', M(1.39, 2.09, 3.00), {}),
 ('ebit', 'Base and bull at the peers\' 14.07 times operating profit', dict(exit_s5=[1.72, 1.577, 2.858]), {}), ('peer', 'Middle of the eight oil-service names only (2.14x)', dict(exit_s5=[1.72, 2.135, 2.135]), {}),
 ('r_ratio', 'BACK OUT: the old rule, square root with the oil peers', M(1.92, 2.50, 3.02), {}), ('r_look', 'BACK OUT: the old lookup', M(1.72, 2.53, 3.71), {}), ('r_claim', 'BACK OUT: outside owners as before (US$8.0M in base)', dict(other_claims=[-1/FX0, -5.5/FX0, -9.5/FX0]), {}), ('r_count', 'BACK OUT: FY30 sales as before', dict(eq_raise=lambda v, i: np.r_[v[:4], [v[4], 11.55, 17.3][i], v[5:]]), {}),
 ('r_price', 'BACK OUT: sales at the market path in all cases', {}, dict(own=())), ('r_pbear', 'BACK OUT: sales at the market path in the bear only', {}, dict(own=(1, 2))), ('r_pbase', 'BACK OUT: sales at the market path in base and bull', {}, dict(own=(0,))), ('first', 'The bear\'s first sale at its own worth too', {}, dict(first=False)),
 ('guide', 'Shares grow 1.3 times in base and 1.2 in bull, the guide\'s figures', {}, dict(solve=[0, 1.3*135.505172, 1.2*135.505172])), ('bull12', 'Bull shares grow 1.2 times, base as mine', {}, dict(solve=[0, COUNT, 1.2*135.505172])), ('sale1', 'The first sale is certain, same share count in 2031', dict(eq_raise=only([1, 2], lambda v: np.r_[v[:2], v[2]/.385, v[3:]])), dict(solve=COUNT)),
 ('up0', 'Shared surveys cost nothing up front', dict(mc_up=0.), {}), ('up30', 'Shared surveys: 30% up front', dict(mc_up=.30), {}), ('up50', 'Shared surveys: half of their sales, as at TGS', dict(mc_up=.5), {}),
 ('claim2', 'Claim of the outside owners in Malaysia twice as large', dict(other_claims=[-6.3/FX0, -17.9/FX0, -27.3/FX0]), {}), ('mbear', 'Bear multiple 0.5 times the formula (loss-maker), 1.18x', M(1.18, 2.65, 3.85), {}), ('dcf', 'All weight on cash flows, base and bull', dict(w_dcf=only([1, 2], lambda v: 1.), w_exit=only([1, 2], lambda v: 0.)), {}), ('exit', 'All weight on the 2031 sale price, base and bull', dict(w_dcf=only([1, 2], lambda v: 0.), w_exit=only([1, 2], lambda v: 1.)), {}),
 ('odds_b', 'Bear 45%, base 40%, bull 15%', {}, dict(odds=np.array([.45, .40, .15]))), ('odds_u', 'Bear 25%, base 50%, bull 25%', {}, dict(odds=np.array([.25, .50, .25]))),
 ('img-', 'Imaging share of awards stays at the FY26 low of 5.2% in base', dict(mk_s=only([1], lambda v: v*0+.052)), {}), ('img+', 'Imaging share of awards back to the FY25 level of 8.4% in base', dict(mk_s=only([1], lambda v: v*0+.084)), {}),
 ('price', 'TGS and SLB push prices down 4% a year in base and bull for five years', dict(mk_p=only([1, 2], lambda v: np.r_[0, 0, [-.04]*5, 0, 0, 0, 0])), {}),
 ('pet0', 'PETRONAS leaves in September 2028 in base too', dict(rn_p=[.333, 0, .9]), {}), ('pet1', 'PETRONAS renews in full in base and bull', dict(rn_p=[.333, 1, 1]), {}),
 ('new-', 'New hosted contracts: half as much in base and bull from FY28', dict(nw=only([1, 2], lambda v: np.r_[v[:2], v[2:]*.5])), {}), ('new+', 'New hosted contracts: half as much again', dict(nw=only([1, 2], lambda v: np.r_[v[:2], v[2:]*1.5])), {}),
 ('rep+', 'Replacing machines costs as much as before (1.0, not 0.75) in every case', dict(m_rep=lambda v, i: v/.75), {}), ('rep-', 'Replacing machines costs half of past buying in base and bull', dict(m_rep=only([1, 2], lambda v: v*0+.5)), {}),
 ('own0', 'Data owners take nothing', dict(own=0.), {}), ('own50', 'Data owners take half', dict(own=.5), {}), ('mc0', 'Shared surveys fall back to half of my sales', dict(mc_n=lambda v, i: np.r_[v[:2], v[2:]*.5]), {}),
 ('cloud', 'Rented cloud computing stays at 5 a year', dict(cloud=lambda v, i: np.r_[v[:2], v[2:]*0+5]), {}), ('cost+', 'Selling and overhead 10% higher in every case', dict(sga_f=lambda v, i: v*1.1), {}), ('cost-', 'Selling and overhead 10% lower in every case', dict(sga_f=lambda v, i: v*.9), {}),
 ('noraise', 'No planned share sales in base and bull', dict(eq_raise=only([1, 2], lambda v: v*0)), {}), ('w10', 'Discount rate 10%', dict(wacc=.10), {}), ('w12', 'Discount rate 12%', dict(wacc=.12), {}), ('nol80', 'Tax losses limited to 80% of income, the US rule', dict(nol_lim=.8), {}), ('nol0', 'No tax losses can be used', dict(nol0=0.), {}), ('nol1', 'All tax losses can be used (US$140M)', dict(nol0=140/FX0), {}),
 ('fx+', 'A$ 10% stronger (US$0.717)', {}, dict(fx=FX0*1.1)), ('fx-', 'A$ 10% weaker (US$0.587)', {}, dict(fx=FX0*.9)),
 ('win', 'After a good February 2027 (odds 27 / 48 / 25)', {}, dict(odds=np.array([.27, .48, .25]))), ('lose', 'After a poor February 2027 (odds 42 / 42 / 16)', {}, dict(odds=np.array([.42, .42, .16])))]
def main():
    with np.errstate(**QUIET):
        w = Workbook('DUG').cases(); out = {}
        for k, lab, ch, kw in T: out[k] = dict(label=lab, **go(w, ch, **kw)); print(k.ljust(8), lab[:74].ljust(74), out[k]['cases'], out[k]['weighted'], out[k]['start'], out[k]['word'])
        if abs(out['now']['weighted']-w.pub['V']['val']['W']) > .01: fail('the published value is not reproduced')
        (R/'companies/DUG/data/processed/whatif.json').write_text(json.dumps(out, indent=1)+'\n')
if __name__ == '__main__': big_stack(main)
