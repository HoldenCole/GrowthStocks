"""Every number the NioCorp model starts from. Reasons are in data/spot_check.md. A case is a market: (Bear, Base, Bull) or one number for all.
How the building goes is drawn inside each case: RES = as planned, average, bad. US$ millions unless the name says otherwise."""
CASES = ('Bear', 'Base', 'Bull'); ST = .90718474      # tonnes in a short ton
S = dict(
    prob=(.375, .375, .25), wacc=.12, infl=.02, price=2.47,
    qA=(.15, .35, .60), qB=(.35, .35, .30), qL=(.15, .30, .50), fund=.60,
    capex=1849.0, loan=.65, rate=.0643, fee=.08, nrep=9, buf=.10, minb=30.0,
    q_nb=5262*ST, p_nb=(40.0, 46.0, 52.0), com_nb=.0375, com=.035,
    q_sc=118*ST, sc1=(.25, .50, .80), sc2=(.40, .75, 1.0), p_sc=(1000.0, 1966.0, 2900.0),
    q_ti=59890*ST, s_ti=(.40, .75, 1.0), p_ti=(1.10, 1.60, 1.86),
    q_nd=672*ST, p_nd=(75.0, 115.0, 138.0), q_dy=67*ST, p_dy=(280.0, 410.0, 805.0), q_tb=17*ST, p_tb=(1130.0, 1845.0, 3047.5), dy0=1200.0, tb0=4250.0, fade=(4, 6, 9),      # end price; today's US price; years from FY2027 to the end price
    ore=1.1099, unit=256.44, fix=.40, roy=.02, sus=2074.0, clo=96.0, life=39, ovh=20.0, wc=.12,
    t_fed=.21, t_st=.0399, itc=144.1, nol=11.0,
    n0=151.26, staff=.015, disc=.08,
    cash0=403.364, cy=.035, w_ret=.375, w_kept=.25, rb=.0504, slimq=10.0, leanq=3.5, planq=6.25, retc=10.0, nret=6, f_plan=(0.0, .50, 1.0))
RES = ('As planned', 'Average', 'Bad'); PR = (.25, .58, .17)
R_ = dict(over=(0.0, .25, .62), opx=(0.0, .10, .15), grace=(3, 4, 5))
BUILD = ((0, .15, .40, .45), (0, .20, .30, .30, .20), (0, .15, .25, .25, .20, .15))          # share of the budget by year; the first is the year of closing
PROD = ((0, 0, 0, .10, 1.0), (0, 0, 0, 0, .25, .80, .95), (0, 0, 0, 0, 0, .35, .60, .75, .80))      # output against plan; the last holds
C, QC, PART = 1, 7, 0.0          # closing: fiscal column (1 = FY2028), quarter number (0 = Sept 2026), part of that year left. Two years later if the decision slips
SPEND = [20, 22, 23, 25, 20, 15, 15]+[12.5]*10      # company spending by quarter from Dec 2026
SITE = [5.6]+[max(0, s-7.5) for s in SPEND]          # of which on site, counts towards the budget
import datetime as _d
VAL = _d.date(2026, 12, 24)
def tq(i):
    y, m = 2026+(8+3*i)//12, (8+3*i) % 12+1; return (_d.date(y, m, 30 if m in (6, 9) else 31)-VAL).days/365
def case(i, **over):
    p = {k: (v[i] if isinstance(v, tuple) else v) for k, v in S.items()}
    p.update(R_, pr=PR, build=BUILD, prod=PROD, c=C, q_close=QC, part=PART, spend=SPEND, site=SITE, tq=tq); p.update(over); return p
