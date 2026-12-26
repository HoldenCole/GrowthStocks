"""Every assumption for Keros Therapeutics (KROS), used by model.py (the workbook) and independent_check.py (the second calculation).
US$ millions unless stated. Three values = bear, base, bull. Reasons and sources: data/spot_check.md. Parts 4 and 5 there hold the values set after the two reviews, each written before its rerun.
After a change: run independent_check.py, then shared/scripts/build.py KROS."""
CASES = ('Bear', 'Base', 'Bull')
Y0, YN = 2026, 2045                                             # 2026 = fourth quarter only
VAL = '2026-12-24'; PRICE = 11.19; QGONE = 85/92                # part of the fourth quarter already spent
# ---- the three cases differ only in elritercept: its share, trial odds, price and dates
SCAL = dict(
    prob=[.47, .34, .19], wacc=[.11]*3,
    share=[.05, .15, .33],                                      # share of the class at its best, in each use where it is approved
    ren=[.78, .85, .92], p1w=[.55, .68, .80], p1l=[.30, .35, .40], pmw=[.30, .42, .55], pml=[.15, .20, .25],   # trial odds
    pa=[.93]*3, tkw=[.95]*3, tkl=[.50]*3,                       # approval; Takeda goes on after a RENEW win, after a loss
    L2=[2031, 2030, 2030], L1=[2032, 2031, 2031], LM=[2032, 2032, 2031], lag=[1]*3, ramp=[6, 5, 5],
    usp=[190, 200, 215], exp_=[50, 60, 70], infl=[.015]*3, u2=[.35]*3, mfus=[1.5]*3, mfex=[1.3]*3,
    keep=[.40, .55, .75], cy=[2033]*3, cn=[4]*3, exy=[2042]*3, ero=[.30]*3,
    tax_rate=[.24]*3, nol0=[400]*3, lim=[.8]*3)
FTAX = .02                                                      # foreign tax on Takeda income while US losses cover it
# ---- the class (Reblozyl and its followers), thousand patient-years in MDS and other present uses, 2026 ... 2035, then growth
CLUS = [11.0, 12.5, 13.8, 14.9, 15.7, 16.3, 16.8, 17.2, 17.5, 17.8]; CLEX = [9.3, 10.6, 11.9, 13.1, 14.2, 15.2, 16.1, 16.9, 17.5, 18.0]; CLG = .015
PILLP, PILLS, PILLY, PILLR = .34, .14, 2034, 5                 # Halia's pill, bought by Bristol: chance of approval, share of MDS patients it takes, first US sales, years to that share
# ---- the Takeda contract
TIERS = [(500, .11), (500, .13), (1000, .15), (1e9, .18)]       # width of each band of yearly sales, royalty
SM = [(500, 40), (1000, 80), (1500, 120), (2000, 150), (3000, 350)]   # first year sales pass this level, one-off payment; sums to 740
APP = 280.0; REG = (.5, .5)                                     # approval and launch money: a third to each use, half US, half Europe and Japan a year later
TRW, TRL = .60, .30; TRY = {2029: 20.0, 2030: 20.0}             # trial money left: 40, share I expect after a RENEW win, after a loss
MG_P, MG_N, MG_R = .02, .12, .02                                # Massachusetts General Hospital: chance it is owed, its share of one-off money, its royalty on sales
CHINA = {2031: 3.0, **{y: 1.0 for y in range(2033, 2041)}}      # Hansoh, after the odds
# ---- cash and spending, the same in every case. Rule: middle of what all three runway statements allow, times what Keros has used against past statements
OCTB = 2.335; CASH0 = 278.578; RESTR = 1.449; YLD = .038                      # 260.913 with restricted, plus 20.0 from Takeda in November, less 2.335 of shares bought in October
RND = {2026: 19.5, 2027: 88.0, 2028: 99.5}; GNA = {2026: 4.5, 2027: 20.0, 2028: 21.0}; SBC = {2026: 4.2, 2027: 15.0, 2028: 14.0}
BUYB = {0: 3.6, 1: 2.5}; BUYPX = 11.19                          # last of the two $5m programs, by quarter
# ---- the muscle drug
PM1, PM2, PM3, PMA = .60, .35, .28, .85                         # first data good; one-year data good; controlled trial works; approved
ML, MPK, MRAMP = 2033, 550.0, 5; MPINF = .02; MMAR = .45; MFIX = 45.0; MEXY = 2045   # launch, peak sales in 2026 money, years to peak, margin before fixed cost
MCOST = {2029: 85.0, 2030: 90.0, 2031: 80.0, 2032: 60.0}        # controlled trial, overhead and share pay; 2032 only after a win
STOPA = .50                                                     # two good results, no buyer: chance the board closes it or finds a partner, not goes on alone. A guess
SALEP, SALEV = .25, 450.0                                       # chance a buyer comes after good one-year data, and what it pays up front
# ---- the board
QR = .31; KR = .90; KK = .40; WD27, WD28 = 52.0, 48.0           # closing cost, with the months of spending before the board acts
LEAK = .50; SHELL, SHELLN = 5.0, 5
QS = .05                                                        # one harm that ends both drugs; it sits inside the trial odds, not on top
# ---- new shares
RAISE, JUMP, DISC, DISC3 = 45.0, 1.18, .06, .15; NEED3 = 150.0; STAFF = .025
BASIC = 19.624374; RSU = .572263; OPT = [(.325795, .50), (.964123, 14.83), (3.089581, 43.36)]
YP = .07                                                        # what money already paid out earns until 2031 and 2036
ZONE = [0, .02, -.02]                                           # every rate as used, two points higher, two points lower
