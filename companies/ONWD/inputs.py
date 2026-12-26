"""Inputs of the ONWD model in one place, read by model.py (workbook) and independent_check.py (second calculation).
Money in EUR millions, prices per unit in EUR thousands. Year columns: 2H26, 2027 ... 2036."""
import json
from pathlib import Path
_M = json.loads((Path(__file__).parent/'data/processed/multiple_inputs.json').read_text())['cases']   # sale multiples by the project rule of 26 December 2026 (shared/MODEL_GUIDE.md)
_u = lambda k: [_M[n][k]['multiple_used'] for n in ('Bear', 'Base', 'Bull')]
CASES = ['Bear', 'Base', 'Bull']
FX = 1.0695                       # US dollars per euro, ECB 24 Dec 2026
def B(a, b, c): return {'Bear': a, 'Base': b, 'Bull': c}
SERIES = {
 # ---- ARC-EX: units by payer
 'cl_new': B([32, 35, 20, 12, 10, 8, 8, 8, 8, 8, 8], [35, 60, 45, 35, 30, 28, 26, 25, 24, 23, 22], [37, 80, 75, 70, 60, 55, 50, 45, 40, 40, 40]),
 'cl_rep': B([.17, .16, .12, .10]+[.10]*7, [.19, .25, .20, .18]+[.17]*7, [.20, .30, .28, .26]+[.25]*7),
 'cl_px': B([32.5, 29, 25, 22, 20, 19, 18, 18, 18, 18, 18], [33, 32, 31, 30, 29, 28, 27.5, 27, 26.5, 26, 26], [33, 33, 33, 32.5, 32, 32, 31.5, 31.5, 31, 31, 31]),
 'va_u': B([85, 160, 150, 130, 110, 90, 80, 70, 60, 60, 60], [90, 220, 270, 290, 290, 280, 260, 240, 220, 200, 190], [95, 300, 420, 500, 520, 500, 460, 420, 380, 350, 330]),
 'hm_px': B([16.3, 16, 14, 12.5, 11.5, 11, 10.5, 10, 10, 10, 10], [16.5, 19, 19, 18, 17, 16.5, 16, 15.5, 15, 15, 15], [16.7, 20, 20.5, 20.5, 20, 19.5, 19, 19, 19, 19, 19]),
 'pr_u': B([18, 35]+[40]*9, [20, 60, 100, 140, 170, 200, 220, 235, 250, 260, 270], [22, 100, 220, 360, 480, 580, 660, 720, 770, 810, 840]),
 'mc_u': B([0, 0, 60, 250, 450, 600, 700, 750, 780, 800, 800], [0, 0, 60, 250, 450, 600, 700, 750, 780, 800, 800], [0, 0, 100, 450, 900, 1300, 1600, 1800, 1900, 2000, 2050]),
 'eu_u': B([18, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30], [19, 45, 55, 70, 90, 110, 125, 140, 150, 160, 170], [20, 60, 100, 150, 210, 270, 320, 360, 400, 430, 450]),
 'eu_px': B([30, 27, 24, 22, 20, 20, 19, 18, 18, 18, 18], [30, 29, 28, 26, 25, 24, 23, 22, 22, 21, 21], [30, 30, 29, 28, 27, 26, 25, 25, 25, 25, 25]),
 'ex_cu': B([8.0, 7.6, 7.2, 6.9, 6.6, 6.4, 6.2, 6, 6, 6, 6], [7.8, 7.2, 6.6, 6.0, 5.5, 5.2, 5.0, 4.8, 4.7, 4.6, 4.5], [7.8, 6.8, 6.0, 5.4, 5.0, 4.7, 4.5, 4.3, 4.2, 4.1, 4.0]),
 # ---- ARC-IM: implants a year if the trial wins and regulators approve
 'im_us': B([0, 0, 0, 0, 40, 110, 180, 240, 290, 320, 340], [0, 0, 0, 40, 180, 380, 560, 720, 850, 950, 1020], [0, 0, 0, 90, 400, 850, 1350, 1850, 2300, 2650, 2900]),
 'im_eu': B([0, 0, 0, 0, 0, 15, 30, 45, 60, 70, 80], [0, 0, 0, 0, 20, 60, 110, 160, 210, 250, 280], [0, 0, 0, 10, 80, 200, 350, 500, 650, 780, 900]),
 # ---- grants
 'gr_d': B([.8, 1.2, 1, .8, .5, .5, .5, .5, .5, .5, .5], [.95, 1.6, 1.4, 1.2, 1, 1, 1, 1, 1, 1, 1], [1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2]),
 # ---- cash costs (stock pay and depreciation left out); _s after a win, _f after a loss
 'rd_s': B([11.2, 23, 20, 17, 13, 11, 10, 10, 10, 10, 10], [11.2, 22, 21, 19, 16, 14, 13, 13, 13, 13, 13], [11.2, 22, 24, 26, 26, 25, 25, 26, 27, 28, 29]),
 'rd_f': B([11.2, 23, 9, 5, 3.5, 3, 2.5, 2.5, 2.5, 2.5, 2.5], [11.2, 22, 10, 6, 4.5, 4, 3.5, 3.5, 3.5, 3.5, 3.5], [11.2, 22, 12, 9, 8, 8, 8, 8, 8, 8, 8]),
 'ga_s': B([8.7, 18, 17, 15, 14, 13, 13, 13, 13, 13, 13], [8.7, 17.6, 17.5, 17, 17, 17, 17, 17.3, 17.6, 18, 18.4], [8.7, 17.6, 18.5, 20, 21.5, 23, 24, 25, 26, 27, 28]),
 'ga_f': B([8.7, 18, 10, 6, 4.5, 4, 4, 4, 4, 4, 4], [8.7, 17.6, 11.5, 8, 6.5, 6, 6, 6, 6, 6, 6], [8.7, 17.6, 13, 11, 10.5, 10.5, 10.5, 10.5, 10.7, 11, 11]),
 'mk_s': B([4.3, 8.8, 7, 5, 4, 3, 3, 3, 3, 3, 3], [4.3, 8.8, 8.8, 8.5, 8, 7.5, 7.3, 7.2, 7.1, 7, 7], [4.3, 10, 12, 13.5, 14.5, 15, 15.5, 16, 16.5, 17, 17]),
 'mk_f': B([4.3, 8.8, 4.5, 2.5, 1.5, 1.2, 1, 1, 1, 1, 1], [4.3, 8.8, 6.5, 5, 4.5, 4, 4, 4, 4, 4, 4], [4.3, 10, 11, 12, 12.5, 13, 13, 13, 13, 13, 13]),
 'im_fx': B([0, 0, 2, 5, 9, 11, 12, 12, 12, 12, 12], [0, 0, 5, 13, 17, 19, 20, 21, 22, 23, 24], [0, 0, 8, 22, 30, 36, 40, 44, 47, 50, 52]),
 'capex': [.3, .7, .8]+[1.0]*8,
 # ---- money
 # one share price path per case: today's price, then px27 for the 2027 sale (before the trial result), then the case's own value, computed
 'plan': B([0, 35]+[0]*9, [0, 40]+[0]*9, [0, 50]+[0]*9),
}
# ---- implant price: what US Medicare leaves for the device (CMS 2026 Addenda A and P, code 63685), and the most Barostim could bill as an extra payment (CVRx 10-K 2023)
IM_LO, IM_HI = 25551.87/FX/1000, 35000/FX/1000
# ---- deals around US approval, US$ m for 100%: (name, year, up front, with later payments at the buyer's own fair value). Sources on the Deals tab
DEALS = [('ImThera', 2018, 78.3/.86, 216.7), ('Spinal Modulation', 2015, 173/.81, (173+155)/.81), ('CardioMEMS', 2014, 344/.81, 344/.81), ('Endotronix', 2024, 798.8, 798.8)]
_t = sorted(d[3] for d in DEALS); EVB = [DEALS[0][2]/FX, (_t[1]+_t[2])/2/FX, DEALS[3][3]/FX]   # bear: lowest up front; base: middle, all payments; bull: highest
EVW = [48.933/FX, (48.933+43)/FX, (48.933+43)/FX]                                              # sale from weakness: Bioness 2021, cash only in the bear case
SCAL = {
 'prob': [.35, .45, .20], 'wacc': [.12]*3, 'tg': [.02]*3, 'tax': [.258]*3, 'ronic': [.12, .12, .15],
 'p1': [.38, .52, .68], 'p2': [.80, .85, .90],
 'mc_p': [0, .12, .45], 'mc_px': [13.3, 13.3, 18], 'sp_pr': [.5, .35, .2], 'sp_va': [0, .10, .05],
 'q_pay': [.35, .65, 1.0], 'im_pxe': [22, 26, 30], 'im_cg': [.28, .22, .18], 'im_vs': [.22, .18, .16],
 'ex_f': [.8, .85, .9],        # ARC-EX sales kept after a trial loss, when the sales team shrinks
 'tm_s': [.05, .10, .20], 'tm_f': [0, .05, .08], 'ms_s': _u('year_ten_if_the_implant_wins'), 'ms_f': _u('year_ten_if_the_implant_fails'),
 'q_to': [.15, .30, .50], 'bp': [round(EVB[0], 1), round(EVB[1], 1), round(EVB[2], 1)], 'q_wk': [.5]*3, 'wk': [round(x, 1) for x in EVW],
 'x_m': _u('year_five_if_the_implant_wins'), 'x_b': _u('year_five_if_the_implant_wins'), 'q31': [0, .15, .5],
 'px27': [0.6012, 0.8512, 1.1095], 'px27l': [0.5759, 0.8067, 1.036], 'px27h': [0.6424, 0.9182, 1.2174],   # 2027 share sale, before the discount: the first of five even yearly steps from today's price to the case's own 2031 price. Low and high: the same at 0.75 and 1.5 times the multiples. From own() in independent_check.py
 'rep_k': [0]*3, 'q_wu': [.75]*3, 'wu_c': [14]*3, 'wu_x': [.3, .6, 1.0],
 'cp': [3.9]*3, 'disc': [.28, .18, .12], 'staff': [.025]*3, 'minc': [12]*3, 'y_c': [.018]*3,
 'ar': [.30]*3, 'inv': [.25, .22, .20], 'ap': [.155]*3, 'fin26': [2.5]*3, 'nol0': [255]*3,
}
A2REP = [0, 0, 0, 3, 7]+[0]*6; PIK, CPN, LFR = .10, .0975, .41; SITE0, INST0 = 130, 276; OLD = 13.511
ZL, ZH = .75, 1.5                 # house rule: low and high market multiples against mine
N0 = 69.52878; C0 = 81.505; AR0, INV0, AP0 = 1.857, 1.234, 8.871
OPTS = [(3.558637, 5.20), (1.3025, 4.37), (.883293, 2.55), (.165631, 4.83)]
DEP = [.75]+[1.45]*2+[1.4]*8      # depreciation and amortisation, both branches
SBC = B([1.7, 3.2, 2.4, 1.8, 1.4, 1.2, 1.1, 1.1, 1.1, 1.1, 1.1], [1.7, 3.4]+[3.5]*9, [1.7, 3.6, 4.2, 4.8, 5.4, 6, 6.5, 7, 7.5, 8, 8.5])

FRONT = dict(rev=850, margin=.20, mult=16, shares=225, odds=.03)   # the big idea, 2038
