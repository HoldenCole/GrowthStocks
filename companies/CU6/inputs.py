"""Inputs of the CU6 model in one place, read by model.py (workbook) and independent_check.py (second calculation).
Money in A$ millions unless a name says US$. Year columns: FY27 ... FY36 (June years). Reasons: data/spot_check.md."""
import datetime as dt
CASES = ['Bear', 'Base', 'Bull']
FX = .6519                        # US$ per A$1, 24 Dec 2026
T0, T1 = dt.date(2026, 12, 24), dt.date(2027, 5, 31)     # today; day both trial results are known
Y0, YN = 2027, 2048
def B(a, b, c): return {'Bear': a, 'Base': b, 'Bull': c}
SERIES = {
 'scan': B([595, 625, 648, 665, 680, 690, 700, 708, 715, 722], [600, 645, 685, 718, 745, 768, 788, 805, 820, 833], [610, 680, 750, 815, 870, 920, 960, 995, 1025, 1050]),   # US PSMA scans a year, thousands
 'tr': B([54, 44, 32, 16, 12, 10, 10, 10, 10, 10], [54, 42, 20, 12, 10, 10, 10, 10, 10, 10], [54, 42, 20, 14, 12, 12, 12, 12, 12, 12]),      # scan: trials, filing, supply
 'pl': B([20, 24, 20, 12, 8, 6, 6, 6, 6, 6], [20, 24, 20, 12, 8, 6, 6, 6, 6, 6], [20, 26, 24, 16, 12, 12, 12, 12, 12, 12]),                  # treatment and laboratory work, after the odds
 'ga': B([30, 30, 28, 26, 26, 26, 27, 27, 28, 28], [30, 34, 36, 36, 37, 38, 39, 40, 40, 41], [30, 36, 46, 58, 68, 76, 82, 86, 90, 94]),      # head office
 'od': B([0, 20, 14, 12, 11, 10, 9, 8, 7, 6], [0, 18, 12, 10, 9, 8, 7, 6, 5, 5], [0, 16, 11, 10, 9, 8, 7, 6, 5, 5]),                       # head office kept after the scan has failed or is licensed
 'sbc': [10, 12, 12, 12, 13, 13, 14, 14, 15, 15],
 'elig': [.25, .25, .20, .20, .20, .20, .20, .20, .20, .20],
 'yld': [.042, .040, .038, .036, .035, .035, .035, .035, .035, .035],
}
AP = dict(p_amp=.52, p_cla=.42, a_bo=.87, a_am=.79, a_cl=.70, a_ne=.25)      # the same in every case: the record of scans shows no link between passing and share
DRUG = .108/6                     # odds that the copper-67 drug works and passes US$2b of sales: 10.8% from Phase 2 to approval, one in six such drugs that big
IDEA = DRUG*(AP['p_amp']*AP['p_cla']*AP['a_bo']+AP['p_amp']*(1-AP['p_cla'])*AP['a_am']+(1-AP['p_amp'])*AP['p_cla']*AP['a_cl']+(1-AP['p_amp'])*(1-AP['p_cla'])*AP['a_ne'])     # and the scan is approved too
SCAL = {
 'prob': [.40/(1-IDEA), .42/(1-IDEA), (.18-IDEA)/(1-IDEA)], 'wacc': [.11]*3, 'tax': [.30]*3, 'infl': [.02]*3,
 # trials: chance that both main measures pass; then the chance of US approval after each outcome
 **{k: [v]*3 for k, v in AP.items()},
 'u_am': [.77]*3, 'u_cl': [.48]*3, 'u_ne': [.50]*3,          # share of full sales kept after each outcome
 'L': [2030.0, 2029.0, 2028.75], 'YA': [2030, 2029, 2029],    # launch (calendar year and part), June year of the FDA decision
 'shr': [.05, .14, .29], 'ramp': [5, 5, 4], 'px1': [3200, 3600, 4300], 'px2': [2000, 2700, 3300], 'pxd': [-.04, -.02, -.02], 'xus': [0, .03, .06],
 'ex': [2038.4, 2042.7, 2042.5], 'ero': [.40]*3, 'cog': [1300, 1050, 850], 'roy': [.10, .07, .05], 'selv': [.05]*3, 'fix': [28, 35, 85], 'kwc': [.15]*3,
 # routes
 'q': [.25, .44, .60], 'b_sh': [.51]*3, 'syn': [.70]*3, 'lic': [.12, .18, .22], 'upf': [.02, .03, .04], 'leak': [.55, .45, .35],
 'q_ret': [.40]*3, 'plc': [.25]*3, 'cl': [22, 18, 15], 'wd': [14, 12, 10],
 # treatment for prostate cancer
 'tr_q': [.15, .246, .35], 'tr_u': [40, 100, 250], 'tr_a': [.27, .37, .40], 'tr_s': [250, 500, 900], 'tr_L': [2034, 2033, 2032], 'tr_x': [2040, 2042, 2042], 'tr_r': [.12, .15, .18], 'tr_m': [.40]*3, 'tr_c': [100]*3,
 # money
 'rr': [.435]*3, 'cap': [20]*3, 'q_ref': [.5]*3, 'disc': [.15, .10, .08], 'staff': [.03]*3, 'minc': [40]*3, 'nol0': [209.0]*3,
}
C0 = 152.898; Q1SP = 25.510; Q1INT = 2.337; REF26 = 10.153388; CJUN = 178.254; ARX = 2.665   # cash 30 Sep 2026; spending and interest of the September quarter; refund due for FY26; cash 30 June 2026; other receivables
N0 = 373.081230
OPTS = [(3.915654, .508), (1.001946, .721), (3.998361, .791), (.865559, 1.144), (2.628866, 2.031), (2.262087, 2.30), (9.332994, 2.40), (5.242721, 2.53), (.336654, 4.13), (.668741, 5.005), (1.698285, 5.505), (.214789, 8.005)]
ZONE = [(1, 0), (.75, .02), (1.5, -.02)]                        # buyers' prices and licence fees times mine, discount rate added: as modelled, low, high
FRONT = dict(rev=4600, margin=.35, mult=10, shares=560, years=12)     # the drug. The approved scan is added at the bull's own worth (independent_check.py)
