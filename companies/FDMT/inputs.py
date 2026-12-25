"""Inputs of the FDMT model in one place, read by model.py (workbook) and independent_check.py (second calculation).
Money in US$ millions, prices in US$ thousands a treated eye. Year columns: Q4 2026, 2027 ... 2036. The Val tabs carry the years to 2050. Reasons: data/spot_check.md."""
CASES = ['Bear', 'Base', 'Bull']
def B(a, b, c): return {'Bear': a, 'Base': b, 'Bull': c}
SERIES = {
 # share of peak use reached each year, if approved
 'ramp': B([0, 0, 0, .02, .14, .32, .52, .70, .84, .93, 1.0], [0, 0, 0, .06, .24, .45, .63, .77, .88, .95, 1.0], [0, 0, 0, .10, .32, .55, .73, .86, .94, 1.0, 1.0]),
 'ramd': B([0]*6+[.10, .30, .50, .70, .85], [0]*5+[.10, .30, .50, .70, .85, 1.0], [0]*4+[.10, .30, .50, .70, .85, 1.0, 1.0]),
 # yearly cash costs, stock pay left out, if approved
 'rd_w': B([62, 188, 140, 70, 40, 20, 12, 10, 10, 10, 10], [62, 188, 150, 110, 90, 75, 70, 70, 70, 70, 70], [62, 188, 170, 160, 170, 200, 240, 280, 310, 330, 340]),
 'ga_w': B([10, 43, 45, 42, 38, 32, 28, 25, 25, 25, 25], [10, 43, 52, 60, 66, 70, 72, 74, 76, 78, 80], [10, 43, 58, 75, 95, 115, 135, 150, 165, 175, 185]),
 'se_w': B([0, 6, 30, 60, 60, 55, 50, 45, 45, 45, 45], [0, 6, 40, 110, 130, 140, 145, 150, 155, 158, 160], [0, 6, 60, 160, 230, 290, 345, 390, 430, 455, 475]),
 'os': [3.5, 10, 6, 4, 2.5, 1.5, 1]+[0]*4,                 # Otsuka's share of trial costs still to be booked: 28.5 of 29.3
 'ms': B([0, 0, 0, 5, 10, 5, 5, 5, 5, 0, 0], [0, 0, 5, 10, 20, 15, 10, 5, 5, 5, 5], [0, 0, 5, 20, 35, 25, 20, 15, 15, 15, 10]),   # Otsuka milestones if approved
 'one_d': [0, 0, 0, 3.1, 0, 1.6]+[0]*5,                    # University of California milestones at approval; end charge on the loan in 2031
 'capex': [.1, .5, 1, 2]+[2]*7,
}
SCAL = {
 'prob': [.718, .199, .083], 'wacc': [.11]*3,
 # odds: true gap to Eylea in letters, drawn from a bell curve (mu, tau). A trial passes if the measured gap clears the margin
 'mu': [-2.2, -1.3, -.5], 'tau': [1.2]*3, 'sd': [12.2]*3, 'mg': [4.5]*3, 'mge': [4.0]*3, 'n1': [261.5]*3, 'n2': [265.5]*3,
 'pf': [.911]*3, 'saf': [.92, .95, .97], 'q1': [.20, .30, .40],
 # patients and price, US wet AMD
 'new': [130000, 150000, 160000], 'open': [.55, .62, .70], 'cls': [.12, .22, .35], 'shr': [.35, .45, .50], 'eye': [1.05, 1.15, 1.20], 'pool': [600000]*3, 'conv': [.004, .012, .020],
 'px0': [40, 60, 75], 'pg': [0, .01, .02], 'cg': [.08, .06, .05],
 # partners
 'xu': [.02, .05, .08], 'oty': [.015, .020, .025],
 # diabetic eye swelling
 'q_d': [.35, .42, .50], 'dpk': [.20, .30, .40],
 # protection
 'y1': [2041]*3, 'e1': [.60]*3, 'e2': [.35]*3, 'e3': [.20]*3, 'infl': [.02]*3,
 # buyers, market, closing
 'q_to': [.10, .25, .35], 'b_e': [1.0]*3, 'b_w': [.5]*3, 'b_lo': [75]*3, 'b_hi': [5900]*3, 'sv': [.60]*3, 'cfp': [18.9]*3, 'q_wk': [.5]*3, 'x_m': [1.8, 4.0, 5.3],
 'q_cl': [.3]*3, 'wsh': [.75]*3, 'clo': [30]*3, 'lu': [0, 10, 30],
 # money
 'atm': [30]*3, 'afee': [.03]*3, 'r1': [0, 250, 350], 'pw': [.95, 1.04, 1.52], 'cut': [25]*3, 'disc': [.12, .09, .08], 'staff': [.03]*3, 'staff2': [.015]*3, 'minc': [120, 150, 200], 'y_c': [.036]*3,
 'tax': [.23]*3, 'nol0': [500]*3, 'nol_lim': [.8]*3, 'ar': [.20]*3, 'inv': [.50]*3, 'ap': [.14]*3, 'lrt': [.0915]*3,
}
N0_BASIC = 56.374519+16.004945+1.799682+.24655
C0, AR0, INV0, AP0 = 39.104+267.885+68.044, 4.021, 0, 7.882+35.211
LOAN, LREP = 19.679, 21.3                          # carrying value; paid back with the end charge
OPTS = [(11.589618, 13.36), (.4374, 12.15), (.03, 18.0)]
SBC = [7.5, 24]
DEP = [.43, .40]+[.30]*9
FRONT = dict(rev=5000, margin=.45, mult=12, shares=125, odds=0)   # LEFT OUT of the value, odds of zero. independent_check.py shows value and word four ways. Reasons: data/spot_check.md, F4
LISTN = dict(Retina=(5, 3, 3), Gene=(12, 4, 0))    # launch record: how many drugs sit nearest to each case. Checked against the Market tab
R1, R2, END1, END2 = (2027, 6, 15), (2027, 12, 31), (2028, 6, 30), (2029, 6, 30)   # first result; both results known; cash paid out if it closes at once; if it waits a year
LIST = [('Vabysmo', [.7, 0.0]), ('Eylea HD', [-.97, -1.14]), ('Beovu', [-.2, -.7, .1]), ('Abicipar, 12 weeks', [-2.9, -1.0]), ('Susvimo', [-.3]), ('Tarcocimab', [-6.0, -.4]), ('Tabirafusp', [-1.3]), ('EyePoint', [-3.8, -3.7]), ('Outlook', [-2.26])]
TYP = (-2.11, 1.35)                                # a typical eye drug: the bell curve that gives back 51.2% from final trial to filing
RIVAL = {'rgx': dict(rho=.4, n=(224, 245), mu=-1.9, tau=1.35, win=(.90, 1.10), lose=(1.25, .80)), 'art': dict(rho=.6, n=(155,), mu=-1.9, tau=1.35, win=(.85, 1.15), lose=(1.20, .85))}   # share of the class, size of the class
SA_ = 'https://stockanalysis.com/api/symbol/s/{}/history'
WINS = [(n, d, a, b, SA_.format(k)) for n, d, a, b, k in (('Kodiak', '28 Sep 2026', 32.35, 94.45, 'kod'), ('Viridian', '10 Sep 2024', 14.19, 21.56, 'vrdn'), ('Belite', '1 Dec 2025', 137.44, 150.0, 'blte'), ('Aldeyra', '7 Jun 2022', 3.21, 3.34, 'aldx'), ('LENZ', '3 Apr 2024', 21.01, 20.51, 'lenz'), ('Ocular', '17 Feb 2026', 8.88, 8.41, 'ocul'), ('Oyster Point', '11 May 2020', 33.82, 29.5, 'oyst'), ('Tarsus', '2 May 2022', 18.31, 11.08, 'tars'))]+[('Iveric (index, close before = 100)', '6 Sep 2022', 100, 185.9, 'https://www.fool.com/investing/2022/09/08/why-iveric-bio-stock-is-skyrocketing-this-week')]   # last close before the news, close on the fifth trading day
