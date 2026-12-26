"""All my inputs for Lyell. US$ millions, doses in units, price and cost per dose in US$ thousands. Reasons: data/spot_check.md."""
import datetime as dt
CASES = ['Bear', 'Base', 'Bull']; PRICE = 14.84; VAL = dt.date(2026, 12, 24)
Y0, YN = 2029, 2042
SCAL = {
 'prob': [.35, .40, .25], 'wacc': [.11]*3,
 'pd': [.92]*3, 'pok': [.68]*3, 'ppl': [.14]*3, 'prt': [.18]*3, 'ph': [.20, .38, .55], 'wd': [.15]*3, 'pb': [.22]*3,
 'yr': [2031, 2030, 2029],                      # year at whose end the head-to-head result comes
 'dose': [3000]*3, 'half': [.5]*3, 'g3': [-.05, -.02, 0], 'g2': [.08, .13, .17], 'yi': [2031, 2033, 2036], 'er': [.15, .08, .05],
 's3': [.10, .30, .40], 'sw': [.22, .38, .52], 'sl': [.7]*3,
 'px': [480, 510, 530], 'inf': [.02]*3, 'xus': [.02, .06, .11],
 'fix': [60, 55, 50], 'vc': [110, 90, 75], 'roy': [.09, .07, .05],
 'sg3': [115]*3, 'sgw': [160, 170, 190], 'sgl': [70]*3, 'rd0': [70]*3, 'rdw': [35, 40, 50], 'rdl': [15]*3,
 'wc': [.15]*3, 'tax': [.25]*3, 'nol0': [400]*3, 'nola': [20]*3, 'noll': [.8]*3,
 'l273': [0, 25, 60], 'bsg': [.5]*3, 'tail': [.2]*3,
}
RAMP3 = [.30, .60, .85, 1]; RAMPW = [.45, .75, .95, 1]
CASH0, LOAN0 = 255.0, 20.0; CLEASE = 44.3
SP27A, SP27B, SP28 = 80.0, 85.0, 195.0; LOAN1, LOAN2 = 55.0, 50.0; RLOAN, YCASH = .095, .04
R1, R1K, FEE = 150.0, 1.07, .06; R2 = 200.0; MKW, MKR = 6/11, 1.02; LATE = .10; MINC = 40.0
STAFF = .04; PRE28 = 155.0                       # a year without sales while the plant is repaired
RUN = 140.0                                      # a year while waiting for the head-to-head result with no approval
FAILEQ, EQ27 = .48, 170.0; MREF, MPLANT = 2.11, 2.95; SALEX, SALEP, CHEAP, R3 = .8, .8, 78.5, 300.0
BIDP, BIDX, TDATA = .03, 1.65, .5
BASIC, UNITS, ICT = 32.015715, .502755, .75
OPTS = [(.098868, 11.07), (1.382861, 20.96), (1.717958, 48.05)]; NSTILL = 0
DW = .02
RCAP = 1.0      # a refused company cannot sell more new shares than it is worth
LAG = 2         # first full year of second-line sales after the year of the result
FRONT = dict(rev=2500, margin=.35, mult=15, shares=75, years=10, odds=0)
