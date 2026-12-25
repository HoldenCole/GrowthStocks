"""Inputs of the PYC model in one place, read by model.py (workbook) and independent_check.py (second calculation).
Money in A$ millions unless a name says US$. Year columns: FY27 ... FY36 (June years)."""
import datetime as dt
CASES = ['Bear', 'Base', 'Bull']
FX = .6519                        # US$ per A$1, RBA, 24 Dec 2026
T0, T1, T2 = dt.date(2026, 12, 24), dt.date(2027, 3, 31), dt.date(2027, 12, 31)
Y0, YN = 2027, 2052
def B(a, b, c): return {'Bear': a, 'Base': b, 'Bull': c}
SERIES = {
 # ---- cash costs while the kidney drug goes on (A$ m, stock pay and depreciation left out)
 'kd': B([50, 78, 145, 165, 165, 130, 90, 50, 35, 30], [50, 75, 130, 135, 105, 75, 50, 38, 32, 30], [50, 75, 130, 120, 85, 65, 50, 40, 40, 40]),
 'rs': B([20, 22, 24, 25, 25, 25, 25, 25, 25, 25], [20, 22, 24, 25, 25, 25, 26, 27, 28, 28], [20, 24, 28, 30, 32, 34, 36, 38, 40, 42]),
 'ga': B([12, 16, 18, 19, 20, 21, 22, 23, 24, 25], [12, 16, 18, 19, 21, 24, 26, 28, 30, 31], [12, 16, 19, 22, 26, 30, 33, 36, 38, 40]),
 'rp': B([12, 20, 19, 18, 17, 10, 0, 0, 0, 0], [12, 18, 18, 16, 15, 9, 6, 4, 4, 4], [12, 18, 18, 16, 15, 9, 6, 4, 4, 4]),
 'ad': B([11, 13, 14, 16, 16, 14, 10, 5, 5, 5], [11, 13, 13, 15, 15, 13, 9, 5, 4, 4], [11, 13, 13, 15, 15, 13, 9, 5, 4, 4]),
 'pm': B([16, 26, 28, 28, 30, 32, 28, 16, 8, 6], [16, 26, 28, 28, 30, 32, 28, 16, 8, 6], [16, 26, 28, 28, 30, 32, 28, 16, 8, 6]),
 # ---- head office and research kept after the kidney drug has failed (FY28 on)
 'od': B([0, 32, 28, 24, 22, 20, 16, 12, 8, 6], [0, 28, 23, 18, 15, 13, 10, 8, 6, 5], [0, 26, 20, 16, 13, 11, 9, 7, 6, 5]),
 'elig': [.78, .70, .50, .45, .40, .35, .35, .35, .35, .35],
 'yld': [.044, .042, .040, .038, .036, .035, .035, .035, .035, .035],
}
IDEA = .01     # odds of the big idea, taken out of the bull's 20%
SCAL = {
 'prob': [.35/(1-IDEA), .45/(1-IDEA), (.20-IDEA)/(1-IDEA)], 'wacc': [.11]*3, 'tax': [.30]*3, 'infl': [.02]*3,
 # result of the repeat-dose protein data, then 12-month kidney size, then Phase 2/3, then approval
 'pg': [.22, .35, .50], 'pm1': [.36, .35, .30], 'g2g': [.42, .55, .65], 'g2m': [.14, .23, .33], 'g2b': [.05, .08, .10], 'g3': [.45, .55, .65], 'g4': [.85, .90, .93], 'conf': [.70, .82, .90],
 'RY': [2032, 2031, 2030], 'L': [2034, 2032, 2031],
 # market
 'pool': [42000, 54900, 67800], 'poolx': [47300, 61800, 76300], 'pgr': [.005]*3, 'pen': [.16, .25, .34], 'shr': [.15, .24, .40], 'ramp': [7, 6, 5], 'pus': [110, 150, 190],
 'penx': [.5]*3, 'px_x': [35, 45, 60], 'rx': [.18, .20, .22], 'peu': [.3, .5, .7],
 'ex': [2045, 2046, 2045], 'ero': [.6]*3, 'cog': [.18, .15, .12], 'selv': [.12]*3, 'fix': [100, 115, 150], 'roy': [.02, 0, 0], 'kwc': [.15]*3, 'lic': [.18, .20, .22], 'licf': [.45, .60, .68],
 # buyers and licences. pay: price paid at the end of 2027 as a share of the present value of US sales if approved (Novartis paid 22% for Regulus up front, 43% with the later payment, if its forecast had no cut for risk; x0.7 because it may have had one). st3: how much larger that share is after a good Phase 2/3. wk: up-front licence fee, mil: payment at approval, US$ m
 'q2': [.10, .25, .40], 'pay': [.12, .15, .23], 'q3': [.10, .25, .35], 'st3': [2.2, 1.8, 1.5], 'wk': [75, 112.5, 280], 'mil': [50, 130, 165], 'xm': [2.4, 4.9, 5.2],
 # failure
 'q_ret': [.15, .30, .45], 'cl': [40, 35, 30], 'wd': [15, 12, 10],
 # refund and money
 'rr': [.435]*3, 'cap': [20]*3, 'q_int': [.85]*3, 'disc': [.16, .13, .12], 'staff': [.005]*3, 'minc': [90]*3, 'nol0': [103]*3,
 # small drugs: chance at the first gate, chance after it, launch year, peak sales in US$ m (2026 money), margin before tax
 'rp_p': [.02, .06, .12], 'rp_g': [2032]*3, 'rp_L': [2033]*3, 'rp_s': [60, 130, 250],
 'ad_a': [.25, .35, .50], 'ad_b': [.20, .30, .35], 'ad_g': [2028]*3, 'ad_L': [2035, 2034, 2033], 'ad_s': [90, 200, 400],
 'pm_a': [.15, .25, .35], 'pm_b': [.15, .22, .30], 'pm_g': [2030]*3, 'pm_L': [2036, 2035, 2035], 'pm_s': [150, 350, 900],
 'sm_c': [.45, .55, .60], 'nci': [.029]*3,
}
C0 = 655.0; Q1SP = 22.913; Q1INT = 8.054; REF26 = 25.994414; CJUN = 668.760954; ARX = 8.132132     # cash at 30 Sep 2026; spending and interest of the September quarter; refund due for FY26; cash at 30 June 2026; other receivables
N0, RIGHTS = 984.750447, 2.916875
OPTS = [(7.706503, 1.68), (15.076627, 1.68), (3.0, 1.80), (1.5, 2.52), (1.8, 2.52), (1.266666, 1.70), (.2, 1.70), (.8, 3.00), (.465624, 2.02)]
ZONE = [(1, 0), (.75, .02), (1.5, -.02)]                        # deal prices times mine, discount rate added: as modelled, low, high
FRONT = dict(rev=11400, margin=.40, mult=14, shares=1200, years=12, odds=IDEA)
