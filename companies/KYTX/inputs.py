"""Inputs of the KYTX model in one place, read by model.py (workbook) and independent_check.py (second calculation). US$ millions.
Written on 25 December 2026 before any value was calculated. Revised after an independent review: data/spot_check.md, Parts 5 and 7, and review.md.
Yearly series run Q4 26 (one quarter), 2027 ... 2036. Dates are counted in quarters: 0 = Q4 2026, 2 = the quarter of the FDA decision."""
import datetime as dt
CASES = ['Bear', 'Base', 'Bull']
def B(a, b, c): return {'Bear': a, 'Base': b, 'Bull': c}
VAL = dt.date(2026, 12, 24); PRICE = 5.29
SERIES = {
 # myasthenia gravis: the same market facts as companies/RNAC (patients who start a branded drug each year, share left after later rivals)
 'starts': B([13300, 13300, 13300, 13300, 13300, 13300, 13200, 13200, 13100, 13000, 13000], [13300, 13800, 14300, 14800, 15300, 15800, 16200, 16600, 17000, 17300, 17600], [13300, 14000, 14800, 15600, 16400, 17100, 17800, 18400, 19000, 19500, 20000]),
 'riv': B([1, 1, 1, .95, .90, .83, .76, .70, .64, .58, .53], [1, 1, 1, 1, 1, .97, .93, .89, .85, .82, .80], [1, 1, 1, 1, 1, 1, .98, .96, .94, .92, .90]),
 'sbc': B([3.6, 13, 11, 11, 11, 11, 11, 11, 11, 11, 11], [3.6, 14, 14, 15, 15, 16, 16, 17, 17, 18, 18], [3.6, 15, 17, 19, 21, 23, 25, 27, 28, 29, 30]),
 'dep': [.2, .8, .8, .8, .8, .8, .8, .8, .8, .8, .8],
 'loan': [15, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],                                  # drawn
}
SBCV = [0, 0, 0, .5, .5]                                                       # part of share pay charged in the value: awards already granted sit in the share count
SCAL = {
 'prob': [.45, .30, .25], 'wacc': [.11]*3, 'tg': [0, .01, .015], 'ronic': [.11, .11, .14], 'tax': [.25]*3, 'nol0': [340]*3, 'nol_l': [.8]*3, 'yc': [.038]*3,
 # the safety event, a common cause
 'ps': [.27, .29, .37], 'ps_mg': [.55]*3, 'ps_pt': [.65]*3, 'ps_q': [3]*3, 'ps_to': [.5]*3,
 # FDA, stiff person: on time, sent back over the factory, sent back over the data. Second set if the safety event happens
 'pf': [.17]*3, 'pd': [.16]*3, 'pfs': [.20]*3, 'pds': [.25]*3, 'fixf': [.85]*3, 'fixd': [.25]*3, 'dl': [7, 5, 4],
 # myasthenia gravis: trial and approval
 'pw': [.69]*3, 'pa': [.85]*3, 'tm': [7]*3, 'lagm': [8, 6, 4],
 # stiff person: patients
 'diag': [1800, 2800, 4500], 'fail': [.35, .37, .42], 'fit': [.65, .70, .80], 'reach': [.55, .70, .85], 'newd': [200, 370, 750], 'mort': [.048]*3, 'pace': [.15, .22, .25], 'ry': [4.5, 3.5, 3.0], 'med': [.25, .175, .075],
 # myasthenia gravis: share of new starts at full pace
 'sh': [.008, .022, .040], 'rym': [4.5, 4.0, 3.5], 'eu': [0, .03, .06],
 # price and cost of a dose
 'px': [.50, .64, .76], 'pg': [.01, .02, .025], 'vc': [.19, .15, .12], 'fixc': [21, 24, 27], 'fixl': [.5]*3, 'roy': [.045, .04, .035], 'm1': [5]*3,
 # cash costs a year
 # until the case is known every case spends the base budget
 'rd_o': [90]*3, 'sg_o': [85]*3, 'rd_l': [86]*3, 'sg_l': [55]*3, 'rd_n': [60]*3, 'sg_n': [32]*3,
 'rd_1': [35, 42, 75], 'sg_p': [65, 80, 110], 'sg_1': [75, 100, 160], 'rd_x': [15, 20, 30], 'sg_x': [42, 52, 75], 'cut': [.20, .20, 0], 'inf': [.025]*3, 'cx': [1, 2, 4], 'wc': [.20]*3,
 'brd': [.6]*3, 'bsg': [.45]*3, 'bfx': [.7]*3,
 # money
 # second round: a sale before the FDA day (chance times size), a refused company at the record, and the window after a yes. data/spot_check.md, Part 7
 'r0': [60]*3, 'r0d': [.15]*3, 'refv': [1]*3, 'rmp': [2.95]*3, 'rmd': [2.11]*3, 'rt': [4.5/12]*3, 'rz': [.5]*3, 'mkw': [6/11]*3, 'mkr': [1.02]*3,
 'r1': [150]*3, 'd1': [.25]*3, 'dn': [.35]*3, 'rem': [15]*3, 'd2': [.20, .15, .10], 'minc': [40]*3, 'kite': [3.8]*3, 'lr': [.108]*3,
 # closing and buyers
 'wu_s': [32, 28, 24], 'bills': [20.3]*3, 'wu_a': [0, 8, 15], 'qto': [4/17]*3, 'be': [1.0]*3, 'bw': [.5]*3, 'qwk': [.6]*3, 'blo': [55]*3, 'bhi': [7800]*3, 'oth': [0, 0, 25],
 # after 2036
 'g36': [0, .02, .04], 'g36x': [0, 0, 0], 'ms': [1.5, 3.0, 4.5], 'msx': [.9, 1.8, 2.7],
}
KNOW = 4                                                                       # quarters of sales after which everybody knows the case
UNTIL = ('rd_1', 'sg_p', 'sg_1', 'rd_x', 'sg_x', 'fixc')                       # the base budget is spent until then
RD0, GA0 = [25.5, 25, 25], [13.5, 16, 16]                                      # research and overhead, cash, each quarter before the decision
LN0, LK0, LKN = 24.958, 8, 9                                                   # loan on the books; first quarter of repayment (Q4 2028); number of quarters
DW = .02; ZL, ZH = .75, 1.5
SH = [('Common shares, 6 November 2026', 63.221970), ('Stock units', 1.919385), ('Performance units', .150486)]
N0 = sum(x for _, x in SH)
OPTS = [(2.579259, 6.89), (3.250218, 8.46), (.757500, 2.75), (3.352082, 3.90)]  # options outstanding by strike; the last line is what makes the total 9.939 at $6.08
C0 = 170.572                                                                    # cash and securities, 30 September 2026

# The list behind the case odds: small companies' cell and gene drugs approved in the US since 2010 (group 2 of companies/RNAC, Launches tab). US$ m a year in the fifth year on sale, or the latest quarter times four if younger. None = no figure found or withdrawn, counted as zero
FIFTH = [('Yescarta (Kite)', 747), ('Zolgensma (AveXis)', 435), ('Amtagvi (Iovance)', 408), ('Vyjuvek (Krystal)', 389), ('Provenge (Dendreon)', 304), ('Papzimeos (Precigen)', 292), ('Lyfgenia (bluebird)', 250), ('Zynteglo (bluebird)', 250), ('Aucatzyl (Autolus)', 165), ('Ryoncil (Mesoblast)', 144), ('Hemgenix (uniQure, sold by CSL)', 65), ('Zevaskyn (Abeona)', 54), ('Luxturna (Spark)', 48), ('Tecelra (Adaptimmune)', 44), ('Lenmeldy (Orchard)', 21), ('Skysona (bluebird)', None), ('Omisirge (Gamida)', None), ('Lantidra (CellTrans)', None), ('Rethymic (Enzyvant)', None), ('Encelto (Neurotech)', None)]
OWNLIST = [('Carvykti', 1492), ('Breyanzi', 994), ('Yescarta', 747), ('Amtagvi', 408), ('Casgevy', 397), ('Tecartus', 344), ('Provenge', 304), ('Lyfgenia', 250), ('Zynteglo', 250), ('Abecma', 208), ('Kymriah', 196), ('Aucatzyl', 165), ('Zevaskyn', 54), ('Tecelra', 44), ('Lenmeldy', 21), ('Skysona', None)]
LINES = (60, 296)                                                              # bear to base and base to bull, US$ m a year, set in the first version from its sales in 2032 and not moved since
CANCER = {'Yescarta (Kite)', 'Amtagvi (Iovance)', 'Provenge (Dendreon)', 'Aucatzyl (Autolus)', 'Tecelra (Adaptimmune)', 'Omisirge (Gamida)', 'Carvykti', 'Breyanzi', 'Yescarta', 'Amtagvi', 'Tecartus', 'Provenge', 'Abecma', 'Kymriah', 'Aucatzyl', 'Tecelra'}
def split(lst, lo, hi): v = [x or 0 for _, x in lst]; a, c = sum(x < lo for x in v), sum(x >= hi for x in v); return [a/len(v), 1-(a+c)/len(v), c/len(v)]
FRONT = dict(rev=4200, margin=.35, mult=17, shares=130, years=12)              # the big idea, 2038. Not counted in the value
