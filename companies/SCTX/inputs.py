"""All my inputs for Scribe. US$ millions; net price in US$ thousands per patient; people in millions. Reasons: data/spot_check.md."""
import datetime as dt
CASES = ['Bear', 'Base', 'Bull']; PRICE = 12.86; VAL = dt.date(2026, 12, 24)
Y0, YN = 2030, 2060
SCAL = {
 'prob': [.434, .366, .20], 'wacc': [.11]*3,
 'pg': [.50]*3, 'pm': [.20]*3, 'pl': [.35]*3, 'p2': [.67]*3, 'p3': [.70]*3, 'pa': [.85]*3, 'pb': [.22]*3,
 'yl': [2037, 2035, 2034],                        # first full year of sales
 'pool': [18.5]*3, 'starts': [.04, .06, .08], 'ot': [.04, .075, .12], 'sh': [.12, .25, .40],
 'px': [18, 26, 32], 'inf': [.02]*3, 'xus': [.30, .40, .45],
 'cogs': [.18, .15, .12], 'roy': [.065]*3, 'sv': [.08]*3, 'fix': [120, 220, 400],
 'p3c': [300]*3, 'cvb': [500, 0, 0], 'cva': [0, 400, 450], 'tax': [.21]*3, 'wc': [.10]*3, 'yend': [2047]*3, 'tail': [.25]*3,
 'plat': [8, 25, 60], 'ps': [4/15, 4/15, 0],
}
RAMP = [.08, .22, .42, .62, .80, .92, 1.]        # share of the best year reached, years 1 to 7 on the market
P3W = [.20, .35, .30, .15]                       # final trial cost over the four years before the first full year of sales
CVN = 6                                          # years over which a heart outcome trial after approval is paid
CASH0, LIAB = 162.7, 21.1                        # cash at the end of 2026; liabilities other than deferred revenue (38.4) and grant money received ahead of the work (3.3)
SPA, SPG, SPM, INT = 27.0, [36.0, 81.6, 96.0, 42.0], 50.0, 14.0    # spending: 1H27; after good data 2H27, 2028, 2029, 1H30; the extra year after mixed data; interest over the three years
P2C = 75.0                                       # second trial, inside SPG
R1, R1K, FEE = 100.0, 1.25, .06; R2, MKW = 80.0, .5
STAFF = .04; FAILR = .80; DEAL = .85                          # FAILR: of cash less debt, as in the record. There is no debt
BIDP, BIDX, TD = .03, 1.65, .515                 # first data 30 June 2027
T2 = 3.0                                         # years from the first good data to the end of the second trial
BASIC = 18.937519; OPTS = [(.940766, 6.59), (2.066997, 15.00)]
DW = .02
FRONT = dict(rev=12000, margin=.40, mult=15, shares=60, years=15, odds=0)      # not counted in the ranges or the word
FRONT_ODDS = .01      # my real estimate, shown beside the word in the memo
