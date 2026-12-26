"""All my inputs for uniQure. US$ millions; prices in US$ millions per patient; people as counts. Money of 2027 unless noted. Reasons and times: data/spot_check.md."""
import datetime as dt
CASES = ['Bear', 'Base', 'Bull']; PRICE = 19.09; VAL = dt.date(2026, 12, 24); DEC = dt.date(2027, 5, 1)
Y0, YN = 2027, 2045; NY = YN-Y0+1
# five futures. Bear = A and C, Base = D and B, Bull = E
OUT = {'A': 'Refused, never approved', 'B': 'Refused, approved in 2030', 'C': 'Approved, few patients', 'D': 'Approved, middling use', 'E': 'Approved, wide use'}
MAP = {'Bear': ['A', 'C'], 'Base': ['D', 'B'], 'Bull': ['E']}
PAPP = .60                                       # approved by 1 May 2027
LATE = .125                                      # share of refusals that turn into an approval in 2030 (5 of 40)
SPLIT = {'C': .30, 'D': .48, 'E': .22}           # after an approval; recounted after the review
WACC = .11; DW = .02
def ext(a, last=None, n=NY): a = list(a); return (a+[a[-1] if last is None else last]*n)[:n]
SICK, NEW, LEAVE, TAKE = 40000, 2000, .15, .60   # US people with symptoms; new cases a year; share of the waiting who leave the early stage each year; most of the waiting list that can be treated in one year
PAT = {   # early enough, fit for surgery, say yes
 'C': (.25, .31, .10), 'D': (.33, .45, .25), 'E': (.40, .55, .40)}
CEN = {'C': ext([5, 12, 15, 15, 15, 12]), 'D': ext([8, 15, 22, 27, 30]), 'E': ext([10, 22, 30, 35, 38, 40])}          # hospitals
OPS = {'C': ext([1, 3, 5, 6, 6]), 'D': ext([1.5, 5, 9, 12, 14, 15]), 'E': ext([3, 8, 15, 22, 26, 28])}               # operations a hospital a year
PILL = {'C': ext([1, 1, .95, .85, .75, .65, .58, .50]), 'D': ext([1, 1, .98, .93, .87, .78, .70, .62]), 'E': ext([1, 1, 1, .98, .95, .90, .85, .80])}   # patients left after pills
XUS = {'C': ext([0]), 'D': ext([0, 0, 10, 25, 40, 50, 55]), 'E': ext([0, 10, 40, 90, 150, 200, 220])}
NET = {'C': 1.50, 'D': 1.85, 'E': 2.00}; XNET = {'C': 1.0, 'D': 1.1, 'E': 1.3}
TRIAL = {'C': (.45, .35), 'D': (.65, .20), 'E': (.80, .10)}   # confirming trial: chance it wins, chance the approval is lost
TF = (1.15, .10, .85)                            # sales from 2033 after a win, after a lost approval, after a muddle
TCOST = ext([8, 20, 28, 28, 22, 14, 10, 0])
COGS = {'C': .28, 'D': .18, 'E': .18}
SGA = {'C': ext([125, 145, 125, 95, 75, 60, 50, 45, 40, 35, 30]),
       'D': ext([135, 190, 215, 235, 250, 255, 245, 225, 205, 190, 180, 170, 160, 150, 140, 130, 120, 110, 100]),
       'E': ext([150, 240, 320, 390, 440, 470, 460, 440, 420, 400, 390, 380, 370, 360, 340, 310, 280, 250, 220])}
RD = {'C': ext([125, 100, 80, 65, 55, 45, 35, 30, 25, 20]),
      'D': ext([130, 120, 115, 110, 105, 100, 95, 85, 75, 65, 60, 55, 50, 45, 40, 35, 30]),
      'E': ext([140, 150, 165, 180, 190, 200, 200, 190, 180, 170, 160, 150, 140, 130, 120, 110, 100, 90, 80])}
SHIFT = 3                                        # B copies D's hospitals three years later, against the same pills
SGA['B'] = [70, 40, 45, 90]+SGA['D'][1:16]; RD['B'] = [110, 90, 90, 90, 90, 85, 80, 75, 70, 65, 60, 55, 50, 45, 40, 35, 30, 30, 30]
SGA['A'] = ext([75, 30, 22, 20, 18, 16, 14, 12, 10]); RD['A'] = ext([105, 45, 35, 30, 28, 24, 20, 16, 12])            # for the statements only
INF = .02; PROT = 2039; TAIL = .15               # price and cost growth; last protected year; sales lost a year after it
TAX, NOLSH, NOL0 = .258, .5, 630.0               # Dutch rate; losses cover half of a year's profit; losses at the end of 2025
WC, CAPEX = .12, 2.0
CASH0 = 768.4-48.0; YLD = .035                   # cash at the end of 2026; interest on cash
DEBT = 50*1.055; LOANR = .0945                   # Hercules loan and its end charge, repaid 2030
GEN = 15.0                                       # note and preferred shares of Genezen: 31.5 on the books, counted at about half
PIPE = {'A': 0, 'B': 40, 'C': 40, 'D': 80, 'E': 120}
PRE = 70.0                                       # spent from January to April 2027
FAILR = .80                                      # after a final no: market value / cash less debt
RAISE, DISC = 250.0, .06                         # share sale after approval; discount to the market price that day (own record: 5.5%)
NOLOSS = 2033                                    # from this year no operating loss; matters only where sales never reach Krystal's
KS, KSG, KRD = 389.1, 146.7/389.1, 58.0/389.1   # Krystal 2025: sales, selling and office share, research share
SS, SSG = 2198.2, 491.7/2198.2                   # Sarepta 2025: sales, selling and office share
KCUM = 50.7+290.5+389.1                          # Krystal: all sales since launch to the end of 2025 (2023, 2024, 2025)
MATY, LAG = 2032, 3                              # a mature seller's shares apply from 2032 at the earliest, and three years after the first year in which sales AND total sales since launch are at Krystal's 2025 level
RAISEB, DISCB = 150.0, .10
STOPC = 2029                                     # few patients: the board gives up at the end of this year
PB, SAVE_S, SAVE_R = .22, .25, .40               # a buyer within two years of approval; costs it saves
BIDP, BIDX = .03, 1.65                           # a buyer before the decision, a year, and its price against my worth
BASIC, RSU = 70.139, 2.535+.029; OPTN, OPTK = 4.899, 16.14
SBC = {'A': 12.0, 'B': 15.0, 'C': 17.0, 'D': 24.0, 'E': 32.0}     # stock pay a year, inside the costs above
FR = dict(hd=2900, hdp=1.9, ep=1500, epp=.9, margin=.40, mult=12, shares=100, years=11)
FRONT = dict(rev=FR['hd']*FR['hdp']+FR['ep']*FR['epp'], odds=.015)
