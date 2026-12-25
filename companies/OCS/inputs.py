"""Inputs of the OCS model in one place, read by model.py (workbook) and independent_check.py (second calculation).
Money in US$ millions, prices in US$. Swiss franc figures are translated at one rate, FX. Year columns: Q4 2026, 2027 ... 2036. The Val tabs carry the years to 2050."""
CASES = ['Bear', 'Base', 'Bull']
FX = 1.1563412260784949           # US dollars per Swiss franc, ECB 24 Dec 2026 (model.py checks it against the raw file)
def B(a, b, c): return {'Bear': a, 'Base': b, 'Bull': c}
SERIES = {
 # privosegtor in optic neuritis, if approved: share of peak use reached each year
 'ramp': B([0, 0, 0, 0, 0, .10, .30, .55, .75, .90, 1.0], [0, 0, 0, 0, .06, .25, .48, .70, .85, .95, 1.0], [0, 0, 0, 0, .15, .40, .65, .85, .95, 1.0, 1.0]),
 # wider use (MS relapse, NAION) if it works there too: share of peak
 'ramx': B([0]*8+[.10, .30, .50], [0]*7+[.10, .30, .55, .75], [0]*7+[.15, .40, .65, .85]),
 # yearly cash costs, stock pay left out, while the drug is alive
 'rd_w': B([14.5, 62, 72, 60, 50, 38, 28, 20, 15, 12, 12], [14.5, 60, 70, 60, 40, 35, 30, 25, 22, 20, 20], [14.5, 60, 78, 75, 60, 55, 50, 45, 42, 40, 40]),
 'ga_w': B([6.2, 26, 30, 31, 32, 32, 32, 32, 32, 32, 32], [6.2, 26, 30, 33, 36, 38, 39, 40, 41, 42, 43], [6.2, 26, 32, 38, 44, 48, 50, 52, 54, 56, 58]),
 'se_w': B([0, 0, 2, 5, 12, 40, 45, 45, 45, 45, 45], [0, 0, 3, 12, 45, 68, 72, 75, 77, 79, 80], [0, 0, 5, 25, 75, 100, 110, 115, 120, 122, 125]),
 'gr_d': [.1, .6, .6, .5]+[0]*7,
 'one_d': [6.8, 15]+[0]*9,        # Accure purchase, cash part 3.8, and the loan's lapse fee, CHF 2.6m. 2027: four and a half more months of costs before PIONEER-1 reports
 'plan': B([48.5, 0, 100]+[0]*8, [48.5, 0, 150]+[0]*8, [48.5, 0, 250]+[0]*8),   # new shares, money received. Q4 2026 is the TCGX sale, already done
 'capex': [.1, .3, .5]+[1.0]*8,
}
SCAL = {
 'prob': [.55, .30, .15], 'wacc': [.11]*3,
 # odds, one chain, each step once. prior: share of eye and nerve drugs entering phase 2 that truly work (CHAIN gives back the published rates). cls: cut because no nerve-saving eye drug has been confirmed. bf: the drug's own trial, by the default Bayes t test (independent_check.jzs), not the ceiling
 'prior': [.38]*3, 'cls': [.5]*3, 'bf': [1.3, 3.7, 10.3], 'pow': [.75]*3, 'fp': [.025]*3,
 'q1': [.05, .10, .15], 'p3': [.89]*3, 'q_x': [.08, .20, .30],
 # patients and price
 'cases': [11200, 13300, 17300], 'reach': [.25, .45, .60], 'take': [.40, .55, .65], 'px0': [60, 80, 100], 'pg': [0, .02, .02],
 'xus': [3, 9, 28], 'extp': [150, 400, 1000], 'cg': [.16, .13, .11], 'xcg': [.35]*3,
 'y1': [2037, 2037, 2036], 'y2': [2040]*3, 'q_pat': [.35, .50, .70], 'e1': [.5]*3, 'e2': [.25]*3, 'e3': [.12]*3, 'infl': [.02]*3,
 # buyers, market, closing
 'q_to': [.10, .25, .40], 'bp': [450, 1035, 2200], 'q_wk': [.5]*3, 'wk': [60, 300, 450], 'x_m': [1.8, 4.0, 5.3],
 'q_cl': [.5]*3, 'wait': [45]*3, 'clo': [30]*3,
 # money
 'disc': [.14, .11, .09], 'staff': [.03]*3, 'staff2': [.015]*3, 'minc': [40]*3, 'y_c': [.012]*3, 'tax': [.15]*3, 'nol0': [205]*3,
 'ar': [.18]*3, 'inv': [.30]*3, 'ap': [.20]*3,
 # licaminlimab
 'p_l': [.35]*3, 'l_pk': [60, 150, 400], 'l_p2': [.30, .40, .50], 'l_cm': [.40]*3, 'l_cost': [50]*3, 'l_sp': [.5]*3,
}
L_RAMP = [0, 0, 0, 0, .10, .30, .55, .80, 1, 1, 1, 1, 1, 1, 1, 1, 1]     # 2027 ... 2043: sale from 2031, twelve years of US protection for a biologic
N0_BASIC, N0_DEAL = 61.919609+1.435901+.198673, 5.405405+2.05
C0, AR0, INV0, AP0 = 210.291*FX, 1.613*FX, 0, (1.445+13.734)*FX
OPTS = [(5.891937, round((10.29*(5.891937+.198673)-.01*.198673)/5.891937*FX, 2)), (1.858667, 11.50), (.059310, 12.17)]
SBC = [6.5, 20]     # stock pay booked for Q4 2026 and 2027: old grants still being expensed. From 2028 it is the staff rate times the value of the company that year
CHAIN = {'eye': (.43, .355, .512, .911), 'nerve': (.34, .268, .531, .867)}; F2 = .05   # share that truly works, then published pass rates: phase 2, phase 3, filing. F2: a useless drug passes phase 2 this often
DEP = [.2, .8, .8]+[.9]*8
FRONT = dict(rev=2000, margin=.45, mult=12, shares=100, odds=0)   # the old big idea, 2038. Left out: it is the bull case with wider use working, which the bull already counts. Odds of zero take it out of every sum
RES, END1, END2 = (2028, 5, 15), (2029, 2, 14), (2029, 11, 14)   # PIONEER-1 reports; the cash is paid out if the board closes at once; if it waits a year. All later years move with the first date
