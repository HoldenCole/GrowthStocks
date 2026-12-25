"""Inputs of the S.Biomedics model in one place, read by model.py (workbook) and independent_check.py (second calculation).
Money in won, millions. Shares in millions. Year columns: Q4 2026, 2027 ... 2036."""
CASES = ['Bear', 'Base', 'Bull']
USD, JPY = 1334.76, 161.95            # won per US dollar and yen per US dollar, ECB 24 Dec 2026
def B(a, b, c): return {'Bear': a, 'Base': b, 'Bull': c}
YA = [2033, 2032, 2032]               # year the US decision arrives if the trial wins
YR = [2032, 2031, 2031]               # year of the trial result
SERIES = {
 # ---- AestePharm, the filler company (all of it; the listed company owns 42.43%)
 'syr':   B([.44, 1.90, 1.90, 1.90, 1.90, 1.90, 1.90, 1.90, 1.90, 1.90, 1.90], [.48, 2.15, 2.30, 2.42, 2.52, 2.60, 2.67, 2.73, 2.78, 2.82, 2.85], [.52, 2.45, 2.75, 2.95, 3.05, 3.10, 3.10, 3.10, 3.10, 3.10, 3.10]),
 'syr_px': B([7.3, 6.8, 6.4, 6.1, 5.9, 5.8, 5.7, 5.6, 5.6, 5.6, 5.6], [7.5, 7.3, 7.15, 7.05, 7.0, 7.0, 7.0, 7.0, 7.0, 7.0, 7.0], [7.6, 7.6, 7.6, 7.6, 7.65, 7.7, 7.8, 7.9, 8.0, 8.1, 8.2]),
 'oth':   B([430, 1700, 1650, 1600, 1550, 1500, 1500, 1500, 1500, 1500, 1500], [480, 1950, 2000, 2050, 2100, 2150, 2200, 2250, 2300, 2350, 2400], [500, 2150, 2400, 2650, 2850, 3000, 3100, 3200, 3300, 3400, 3500]),
 'a_cg':  B([.46]+[.48]*10, [.44]+[.445]*10, [.43]+[.43]*10),
 'a_sga': B([1320, 5150, 5100, 5050, 5000, 5000, 5000, 5000, 5000, 5000, 5000], [1350, 5500, 5700, 5850, 6000, 6150, 6300, 6450, 6600, 6750, 6900], [1400, 6000, 6600, 7000, 7350, 7650, 7900, 8100, 8300, 8500, 8700]),
 'a_cx':  B([100]+[600]*10, [100]+[800]*10, [100]+[1000]*10),
 # ---- the listed company alone: cash running cost without the US trial
 'run':   [3400, 12500]+[9500]*9,
 'p_cx':  [300, 1200]+[800]*9,
 'trial': B([0, 8000, 30000, 55000, 50000, 32000, 12500, 15000, 0, 0, 0], [0, 15000, 45000, 45000, 30000, 15000, 15000, 0, 0, 0, 0], [0, 20000, 45000, 40000, 20000, 10000, 15000, 0, 0, 0, 0]),
 # ---- early treatment in Korea or Japan before full approval: patients a year if allowed
 'ear':   B([0]*11, [0, 0, 5, 15, 25, 30, 30, 30, 30, 30, 30], [0, 0, 20, 40, 60, 70, 80, 80, 80, 80, 80]),
 # ---- patients a year who get any dopamine cell or gene surgery, all makers, if BlueRock's trial wins
 'c_us':  B([0, 0, 0, 0, 15, 76, 168, 260, 352, 444, 520], [0, 0, 0, 0, 48, 191, 367, 542, 717, 877, 1020], [0, 0, 0, 0, 83, 333, 708, 1083, 1417, 1733, 2000]),
 'c_jp':  B([2, 10, 20, 35, 50, 65, 80, 95, 110, 122, 133], [3, 21, 42, 63, 92, 120, 155, 190, 226, 254, 282], [3, 30, 68, 120, 188, 262, 338, 412, 480, 540, 600]),
 'c_kr':  B([0, 0, 0, 0, 0, 6, 17, 29, 41, 52, 62], [0, 0, 0, 0, 0, 18, 45, 73, 97, 118, 136], [0, 0, 0, 0, 20, 60, 110, 160, 210, 260, 300]),
 'ramp':  B([0]*8+[.15, .40, .70], [0]*7+[.15, .40, .70, 1.0], [0]*6+[.05, .30, .60, .85, 1.0]),
}
SCAL = {
 'prob': [.30, .50, .20], 'wacc': [.12]*3, 'tax': [.22]*3, 'staff': [.005]*3,
 # ---- odds, one step at a time
 'p_go': [.60, .75, .92], 'p_br': [.25, .36, .50], 'p_ted': [.45, .59, .70], 'p_ap': [.80, .85, .90], 'p_ear': [0, .20, .50],
 # ---- TED-A9 if approved
 'eu_r': [.40, .60, .70], 's_us': [.12, .18, .30], 's_jp': [.10, .15, .25], 's_kr': [.50, .60, .70],
 'px_us': [240, 334, 455], 'px_eu': [120, 200, 270], 'px_jp': [300, 365, 456], 'px_kr': [76, 100, 180],
 'cg': [.60, .40, .25], 'sell': [.25, .22, .20], 'up': [.075]*3, 'fix': [40000, 60000, 100000],
 'g37': [.12, .17, .25],
 # ---- partner after BlueRock wins, or a licence at approval
 'q_pt': [.15, .35, .55], 'p_up': [0, 40000, 133000], 'p_ms': [0, 67000, 200000], 'roy': [.08, .11, .15], 'roy_up': [.075, .045, .026],
 'l_up': [13000, 67000, 200000], 'l_roy': [.12, .18, .25], 'run_p': [8000]*3, 'run_l': [4500]*3,
 # ---- buyer of the whole company
 'q_b': [.10, .20, .30], 'q_to': [.15, .30, .50], 'split': [.5]*3,
 # ---- money
 'px27': [.50, .85, 1.00], 'disc': [.25, .20, .15], 'minc': [10000]*3, 'keep': [.5, .6, .7], 'shut': [5000]*3, 'y_c': [.025]*3, 'nol0': [72000]*3, 'nol_lim': [.8]*3,
 # ---- filler company
 'pe': [7, 12, 17], 'a_tax': [.15]*3,
}
PRICE = 20100; NC = 12.493128; PREF, PLO, PHI = 17799.778584, 19790, 28266; CB7, CBX = 22200, 28266; CB5 = 945; OPTS = [(.002, 8750), (.05, 23940)]
CBY = 2028                             # the holders ask for cash in April 2028 unless the 2027 share price is above 28,266
CP0, CS0 = 38399.0, 5517.7             # cash and deposits, 30 Sep 2026: listed company alone (without the 2,201 call option) and the filler company
STK = .4243; ZL, ZH = .75, 1.5
DA_A, DA_P, SBC = [210]+[850]*10, [400, 1500, 1500]+[900]*8, [120]+[500]*10   # depreciation: filler company, listed company; stock pay
WC = (.125, .17, .005); WC0 = (2072.9, 2931.3, 64.1)                                # receivables, inventory, payables: share of yearly filler company sales, and 30 Sep 2026
ACC = [820, 3262, 975.9]+[0]*8                                                      # convertible bonds: book value 18,087.1 grows to the 23,145 owed
SUBLOAN = 6935; SUBREP = [0, 875]+[1000]*6+[60, 0, 0]; SUBRATE = .035
FRONT = dict(rev=2640000, margin=.25, mult=14, shares=26, odds=.011)
TYP = dict(p2=.123/.460, p3=.460/.867, ap=.867, com=74/344)                         # typical nerve drug (BIO 2011-2020) and the share of late failures that are commercial (JAMA Intern Med 2016, 344 failures)
DBS = 7600*.67                                                                      # US brain stimulators for Parkinson's a year, 2019
