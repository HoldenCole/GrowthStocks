"""Inputs of the BIOA model in one place, read by model.py (workbook) and independent_check.py (second calculation).
US$ millions; prices in US$. Fixed on 25 December 2026, before any value was worked out (data/spot_check.md says what was and was not known then). Changed after the first run, for reasons given there: to_sec added, rev trimmed to the Novartis cap. After the review (review.md): buyer price and date, Novartis cash, a win with no buyer. On 26 December 2026: buyer at worth, 22%.
The three cases are outcomes of one tree, not moods. Bear: the drug fails twice and the money is spent. Base: the eye trial fails and the board hands the rest back. Bull: something works in patients."""
CASES = ['Bear', 'Base', 'Bull']
T0 = (2026, 12, 24)
# dates: heart rival's result; eye result; second-use result; payouts; end of the final-stage trials
D = dict(art=(2027, 6, 30), eye=(2028, 1, 31), sec=(2029, 6, 30), pay_base=(2028, 9, 30), pay_bear=(2030, 3, 31))
I = dict(
 wacc=.11, zr=.07,
 # ---- odds, each used once
 p_art=.15,      # ARTEMIS wins
 q_part=.50,     # if so and nobody buys BioAge: a partner takes the heart use
 p_eye=.22,      # the eye trial wins on sight
 q_stop=.25,     # after an eye failure the board stops and hands the money back
 p_sec=.25,      # the second use wins its phase 2
 q_to=.22,       # after something works: a buyer, once
 p3_eye=.40, pf_eye=.911, p3_sec=.653, pf_sec=.941,
 # ---- money
 cash0=352.341, y_c=.039, rev=[1.1, 4.0, 1.4]+[0]*8,   # Novartis money booked as sales
 cashin=[.3, 1.0, .6]+[0]*8,                              # of which still to come in as cash: 4.6 is already in the bank
 cost=[34, 130, 100, 100, 0, 0, 0, 0, 0, 0, 0],   # all cash costs if nothing works; from 2030 closed
 core=44, infl=.02,
 pay=.71, rights=15, pay_bear=.45, plat=11,
 to=512, to_sec=462/512, gap=8/12, lic=130, q_lic=.50, roy=.11, abroad=.50,   # price: what the company is worth to a large buyer (to_buyer in independent_check.py), no premium
 fee=.10, staff=.03, minc=40,
 tax=.24, nol0=310, nol_lim=.80, wc=.12,
 # ---- drug on sale: three sizes by the record of seven eye launches (Uplizna, not an eye drug, taken out after the review)
 size=[3/7, 3/7, 1/7], ramp=[.08, .25, .45, .65, .85, 1.0], pg=.02, vc=.24, xus=.10,
 eye=dict(pat=1000e3, trt=.50, bad=.45, sh=[.05, .22, .40], px=8.0, fix=[80, 130, 160], y0=2033, p3=[(2028, 30), (2029, 90), (2030, 80), (2031, 30)], p3end=2031.5, pre=40, cut=.25, ycut=2042),
 sec=dict(pat=14000, trt=1.0, bad=1.0, sh=[.05, .12, .20], px=150.0, fix=[45, 60, 75], y0=2034, p3=[(2029, 10), (2030, 40), (2031, 30)], p3end=2032.0, pre=30, cut=0, ycut=2042),
 last=2045, tail=.50,          # full sales to the end of 2045, half in 2046, nothing after
)
SHARES = 45.958509
OPTS = [('Options granted in 2025', 2.964646, 4.38), ('Options granted in nine months of 2026', 1.928345, 18.91), ('All other options', 4.165139, 10.29), ('Warrants', .006722, 3.22), ('Warrants to May 2032', .024968, 10.27)]
def odds(i=I):
    """Chance of each end of the tree."""
    a = i['p_art']*(i['q_to']+(1-i['q_to'])*i['q_part']); r = 1-a; f = r*(1-i['p_eye']); g = f*(1-i['q_stop'])
    return dict(A=a, B=r*i['p_eye'], C=g*i['p_sec'], Base=f*i['q_stop'], Bear=g*(1-i['p_sec']))
_o = odds(); PROB = [_o['Bear'], _o['Base'], _o['A']+_o['B']+_o['C']]
