"""Inputs of the PRTA model in one place. Read by model.py (workbook) and independent_check.py (second calculation).
US$ millions; prices in US$. Fixed on 25 December 2026, before any value was worked out. Three things changed after the first run: the middle size of the Parkinson's launch (13% to 16% of patients), a route in which the board sells the whole company, and what the shares fetch after both trials fail (the record of failed companies instead of waiting for the last payout). data/spot_check.md gives the reasons and the effects. After an outside review the inputs marked 'review' were settled together, written down with their evidence in data/spot_check.md, and run once.
The three cases are what happens in the world, not moods.
Bear: neither drug is approved. Base: the heart drug is approved, the Parkinson's drug is not. Bull: the Parkinson's drug is approved."""
import datetime as dt
CASES = ['Bear', 'Base', 'Bull']
T0 = (2026, 12, 24)
# early: the board decides to stop own research and pay out; early_pay: money reaches holders. res: both final trials have reported.
# stop: payout if the board stops after a double failure. late: middle of the fourth and fifth month after a double failure, when holders can sell at the market price
D = dict(early=(2027, 12, 31), early_pay=(2028, 6, 30), res=(2029, 9, 30), stop=(2030, 5, 31), late=(2030, 2, 14))
I = dict(
 wacc=.11, zr=.07,
 # ---- odds, each used once
 p_pra=.32, f_pra=.867,      # PARAISO wins (review: from 27%); filing approved after a win
 p_cor=.38, f_cor=.825,      # CLEOPATTRA wins; filing approved after a win
 p_tau=.061,                 # Bristol's tau drug is approved, from today
 q_early=.20,                # board gives up the go-it-alone plan at the end of 2027, before the 2029 results
 cvr=.85,                    #    if so: holders get the payout below and keep this share of the claims as a paper right (review: the sale of the whole company is cut)
 q_stop=.20,                 # if it did not, and both drugs fail: it stops then
 q_won=.10,                  # if it did not, and a drug wins: the whole company is bought within three years (4 of 41, Record tab)
 p_own=.20,                  # one of its own drugs finds a partner by the end of 2029
 # ---- money
 cash0=272.228, y_c=.033,
 cost=[14.6, 44, 48, 50, 50],   # all cash costs, Q4 2026 then 2027 to 2030, while the company goes on
 core=48, infl=.02,             # yearly cost from 2031 after a win (22 companies, Record tab)
 pay=.71, fm=.77, pay_late=.45, mv=.044,   # share of the last cash that holders get; market value over net cash after a failure; share of what is left if the money is spent first (Paths tab only); tax and cost of moving US cash
 own=100, fund=.125, fund_won=.10,   # own-drug licence; yearly return a buyer asks before the results, and for an approved drug (review: from 8%)
 staff=.03,
 tax=.125, nol_pra=800, nol_cor=250,
 # ---- royalty steps. The contract says "high single-digit to high double-digit royalties in the teens". The numbers are my reading
 band=[0, 500, 1000, 2000], rate=[.08, .12, .15, .18],
 pra=dict(pat=200e3, sh=[.04, .16, .33], px=30.0, xr=.30, pg=.02, y0=2031, last=2042, ramp=[.05, .15, .30, .50, .70, .85, 1.0], size=[5/12, 4/12, 3/12],
          appr=[(2031, 120), (2032, 105)], us=[(500, 30), (1000, 50), (2000, 75)], xus=[(500, 35), (1000, 60), (2000, 80)]),
 cor=dict(pat=80e3, sh=[.04, .13, .26], px=130.0, xr=.50, pg=.02, y0=2031, last=2042, ramp=[.10, .30, .50, .70, .85, 1.0, 1.0], size=[3/6, 2/6, 1/6],
          ww=[(500, 80), (1000, 150), (2000, 250), (3000, 300), (5000, 300)]),
 tau=dict(pat=1000e3, sh=[.01, .035, .09], px=28.0, xr=.40, pg=.02, y0=2034, last=2045, ramp=[.05, .15, .30, .50, .70, .85, 1.0], size=[1/3, 1/3, 1/3],
          appr=[(2034, 120)], ww=[(1000, 75), (2000, 125), (3000, 175)]),
 last_cor=2037,              # if only the heart drug wins, the company closes after this year
)
SHARES = 51.349796
IDEA = dict(odds=.01, rev=1225, margin=.95, mult=3.5, net_cash=3600, shares=67, years=11)   # the big idea, outside the three cases. Reasons on the Frontier tab
OPTS = [('Unvested share units', .944047, 0.0), ('Options granted in 2026', 2.20, 9.46), ('All other options', 8.707212, 23.89)]
def odds(i=I):
    """Chance of each world."""
    a, b = i['p_pra']*i['f_pra'], i['p_cor']*i['f_cor']
    return dict(P=a, C=b, Bear=(1-a)*(1-b), Base=(1-a)*b, Bull=a)
_o = odds(); PROB = [_o[c] for c in CASES]
