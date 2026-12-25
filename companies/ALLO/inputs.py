"""Inputs of the ALLO model in one place, read by model.py (workbook) and independent_check.py (second calculation).
US$ millions. Year columns: Q4 26 (one quarter), 2027 ... 2036. Reasons are in data/spot_check.md and on the Inputs tab."""
import datetime as dt
CASES = ['Bear', 'Base', 'Bull']
def B(a, b, c): return {'Bear': a, 'Base': b, 'Bull': c}
VAL = dt.date(2026, 12, 24); PRICE = .747
SERIES = {   # yearly cash costs before the main result (Q4 26 is one quarter); share pay; depreciation; capital spending
 'rd0': B([39.5, 130, 97, 86]+[86]*7, [39.5, 132, 113, 107]+[107]*7, [39.5, 138, 128, 128]+[128]*7),
 'ga0': B([8.5, 35, 30, 28]+[28]*7, [8.5, 36, 33, 33]+[33]*7, [8.5, 37, 37, 37]+[37]*7),
 'sbc': B([7, 22, 20]+[20]*8, [7, 22, 20]+[24]*8, [7, 22, 26]+[32]*8),
 'dep': [2.5, 10, 9, 8, 7, 6, 6, 5, 5, 4, 3],
 'lease': [74.9, 65.7, 55.5, 43.2, 29.4, 25.1, 20.5, 15.7, 10.5, 5.0, 0],     # lease debt at the end of each year: filed payments at 6.52%
}
LIST_SHARE = 3/8                                                               # of eight approved drugs, three sold what the bull needs
def weight(share, idea=0):
    """Bull weight that gives the bull this share of my chance of approval, less the big idea if it is counted. Bear stays at 38%. Bear can win only at the early look: it has no money for the main result."""
    a = lambda i, early: (1-SCAL['qs'][i])*SCAL['p1'][i]*(SCAL['e1'][i] if early else 1)*SCAL['p2'][i]; be, ba, bu = a(0, True), a(1, False), a(2, False)
    w = (share*(.38*be+.62*ba)-idea)/(bu*(1-share)+share*ba); return [.38, .62-w, w]
SCAL = {
 'prob': [.38, .447, .173], 'wacc': [.11]*3, 'tg': [.015, .02, .02], 'ronic': [.11, .11, .14], 'tax': [.25]*3, 'nol0': [600]*3, 'nol_l': [.8]*3, 'yc': [.038]*3,
 # dates, counted in quarters: 0 = Q4 2026
 'ti': [5, 3, 2], 'tf': [12, 9, 6], 'lag': [7, 6, 5],
 # odds
 'p1': [.30, .47, .65], 'e1': [.08, .18, .28], 'qs': [.20, .08, .03], 'p2': [.75, .82, .90],
 # patients at full use, US
 'inc': [24000, 28000, 31000], 'fin': [.53, .57, .62], 'tst': [.45, .65, .80], 'pos': [.213]*3, 'cut': [.35, .20, .08], 'fit': [.85, .90, .90], 'trt': [.45, .68, .78], 'shr': [.35, .58, .75],
 'ry': [6, 5, 4], 'rya': [6, 5, 6], 'eur': [.20, .45, .60], 'eul': [1.5, 1.0, .75],
 # price and cost of a dose
 'px': [.42, .50, .55], 'pg': [0, .015, .02], 'pxe': [.27, .33, .38], 'roy': [.22, .19, .17], 'eun': [.12, .18, .22], 'roye': [.13]*3, 'vc': [.07, .045, .03], 'fixc': [28, 25, 30], 'm1': [98, 68, 68], 'm2': [26]*3,
 # yearly cash costs: _p between a win and first sale, _c once on sale
 'rd_p': [80, 95, 112], 'ga_p': [42, 45, 50], 'sl_p': [28, 40, 58], 'rd_c': [30, 45, 80], 'ga_c': [35, 42, 55], 'sl_c': [55, 85, 125], 'inf': [.025]*3, 'cx': [6, 8, 10],
 'brd': [70, 75, 85], 'brc': [22, 30, 45], 'bsl': [.75]*3, 'bga': [.2]*3,      # what a buyer still spends
 'wc': [.18]*3,
 # closing
 'wu_s': [45, 40, 35], 'wu_l': [1.0, .85, .60], 'bills': [29.6]*3, 'qnow': [.4]*3, 'drift': [50]*3, 'wu_a': [0, 8, 20],
 # new shares
 'r1': [30]*3, 'r1d': [.25]*3, 't1': [2]*3, 't2': [8, 7, 5], 'disc': [.20, .15, .10], 'minc': [50]*3, 'staff': [.04]*3,
 # buyers
 'qto': [.08, .25, .42], 'be': [1.0]*3, 'bw': [.5]*3, 'qwk': [.6]*3, 'blo': [55]*3, 'bhi': [7800]*3, 'a329': [0, 20, 70],
 # after 2036
 'g36': [.015, .035, .05], 'tm': [.08, .24, .35], 'tmb': [.22, .40, .46], 'ms': [1.7, 3.4, 5.0],
}
DW = .02                          # the buying range: discount rate two points higher and lower
ZL, ZH = .75, 1.5                 # low and high prices of buyers and markets, shown as a test
SH = [('Common shares, 3 November 2026', 346.467307), ('Share awards not yet vested', 16.707459), ('Shares sold to insiders, 21 December 2026', 2.318982)]
N0 = sum(x for _, x in SH); OPTS = [(37.872299, 5.43)]
C0 = 399.165                      # cash and investments 388.873 plus restricted cash 10.292, 30 September 2026
FRONT = dict(rev=3500, margin=.38, mult=15, shares=560, odds=0, years=12)
IDEA = dict(odds=.012, prob=[.38, .471, .149])                                  # the big idea is a test only: its odds, and the weights when it takes its place in the same list
LIST = [('Kymriah', 9, '587 in 2021', 0, 1, 1), ('Yescarta', 9, '1,498 in full year 6', 1, 1, 1), ('Tecartus', 6, '403 in 2024', 0, 1, 1), ('Breyanzi', 5, '1,358 in 2025, 1,422 in nine months of 2026', 1, 1, 1), ('Abecma', 5, '472 in 2023', 0, 1, 1), ('Carvykti', 4, 'about 2,519 in the last four quarters', 1, 1, 1), ('Aucatzyl', 2, 'about 160 guided for 2026', 0, 1, 1), ('Omisirge, donor cells', 3, 'no figure found. The owner went to its lender', 0, 0, 1)]   # name, full years on sale, best year $m, passed 1,200, CAR-T, in my list
PACE = [(3, 4, 12), (3, 6, 12), (3, 11, 12)]                                # patients a month: from, to, months to get there
EV = 87                                                                       # events for the main result
SALES_ODDS = [2/8, 3/8, 3/8]                                                   # strict test: sales of approved drugs at the bear, base and bull level, by the list
MEDIAN, CURED = 6, .30                                                        # months until half of ALL watched patients relapse; share that never does
