"""nLIGHT (LASR) model configuration. All money in US$ millions. Sources: data/research.md, data/processed/facts.csv, SEC XBRL."""
import csv, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'shared/scripts'))
from modelkit import Row, CASES, L
from std import standard
from history import build as xbuild
import market
P = Path(__file__).parent/'data/processed'
FACT = {r['id']: r for r in csv.DictReader(open(P/'facts.csv'))}
fv = lambda k: float(FACT[k]['value'])
SEC = 'https://www.sec.gov/Archives/edgar/data/1124796/'
S10Q = SEC+'000112479626000043/lasr-20260930.htm'
S10K = SEC+'000112479626000012/lasr-20251231.htm'
PR3 = SEC+'000112479626000041/exhibit991-q32026.htm'
PROXY = SEC+'000112479626000018/lasr-20260424.htm'
CALL2 = 'https://www.fool.com/earnings/call-transcripts/2026/08/13/nlight-lasr-q2-2026-earnings-call-transcript/ (secondary transcript)'
CALL3 = 'https://www.fool.com/earnings/call-transcripts/2026/11/06/nlight-lasr-q3-2026-earnings-call-transcript/ (secondary transcript)'
CALL4 = 'https://www.fool.com/earnings/call-transcripts/2026/02/26/nlight-lasr-q4-2025-earnings-call-transcript (secondary transcript)'
JLWS = 'https://breakingdefense.com/2026/07/pentagon-picks-lockheed-nlight-for-laser-defense-project/'
JBUD = 'https://www.defensenews.com/industry/techwatch/2026/04/28/what-we-know-about-the-us-militarys-new-joint-laser-weapon-system/'
HG = 'HigherGov copies of DoD budget lines 0603924D8Z, 0604924D8Z, 0602890D8Z (data/research.md section I)'
EHEL = 'https://breakingdefense.com/2026/09/army-awards-first-ever-laser-production-contract-to-av-with-465m-value/'
IFPC = 'https://breakingdefense.com/2023/07/lockheed-secures-221m-army-deal-for-high-powered-air-defense-laser-prototype/'
JUDG = 'Judgment'

def history():
    ends = {'Q': {'2024-09-30': 'Q3_24', '2024-12-31': 'Q4_24', '2025-03-31': 'Q1_25', '2025-06-30': 'Q2_25', '2025-09-30': 'Q3_25', '2025-12-31': 'Q4_25', '2026-03-31': 'Q1_26', '2026-06-30': 'Q2_26', '2026-09-30': 'Q3_26'},
            'A': {'2023-12-31': 'FY2023', '2024-12-31': 'FY2024', '2025-12-31': 'FY2025'}}
    seg, kp = {'Q': {}, 'A': {}}, {'Q': {}, 'A': {}}
    for fr, d in ends.items():
        for e, q in d.items():
            tot, lp, dev, de = (fv(f'{k}_{q}')/1e6 for k in ('total_revenue', 'laser_products_revenue', 'advanced_development_revenue', 'aerospace_defense_revenue'))
            seg[fr][e] = {'seg_defp': de-dev, 'seg_dev': dev, 'seg_comm': tot-de}
            o = {'k_pgm': fv(f'laser_products_segment_gp_{q}')/1e6/lp, 'k_dgm': fv(f'advanced_development_segment_gp_{q}')/1e6/dev, 'k_def': de/tot}
            if fr == 'A':
                y = q[2:]; o['k_bk'] = fv(f'funded_backlog_YE{y}')/1e6; o['k_unf'] = fv(f'unfunded_contract_value_YE{y}')/1e6; o['k_btb'] = (o['k_bk']-fv(f'funded_backlog_YE{int(y)-1}')/1e6+tot)/tot
            if f'usg_direct_pct_{q}' in FACT: o['k_gov'] = fv(f'usg_direct_pct_{q}')/100
            if fr == 'Q' and f'usg_direct_pct_{q[:2]}_20{q[3:]}' in FACT: o['k_gov'] = fv(f'usg_direct_pct_{q[:2]}_20{q[3:]}')/100
            kp[fr][e] = o
    ov = {'contract_assets': ['ContractWithCustomerAssetNet'], 'debt_nc': ['LongTermLineOfCredit'], 'debt_cur': ['LinesOfCreditCurrent'], 'contract_liab_nc': ['ContractWithCustomerLiability'], 'da': ['Depreciation']}
    H, src = standard('LASR', ov, seg=seg, kpis=kp)
    A2, Q2 = xbuild('LASR', {'da': ['AdjustmentForAmortization']})
    for fr, X in (('A', A2), ('Q', Q2)):
        for e, o in H[fr].items():
            r = X[e]['da']
            if r: o['da'] += r['val']/1e6; src.append(('da (amortization part, added to depreciation)', fr, e, r['val'], r['tag'], r['form'], r['accn'], r['filed']))
            # the filing gives TOTAL contract liabilities; the long-term part sits in other long-term liabilities, so remove the double count of the current part
            cur = (X[e].get('contract_liab_cur') or {}).get('val', 0)/1e6; o['cl'] -= cur; o['oncl'] += cur
    H['A'] = {e: v for e, v in H['A'].items() if e >= '2023'}; H['Q'] = {e: v for e, v in H['Q'].items() if e >= '2024-09-30'}
    src = [s for s in src if (s[1] == 'A' and s[2] >= '2023') or (s[1] == 'Q' and s[2] >= '2024-09-30')]
    for k, r in FACT.items(): src.append((r['description'], '', r['period_or_asof'], r['value']+' '+r['unit'], k, r['type'], r['source_url'], '2026-12-24'))
    for a, b, c_ in [('IFPC-HEL prototype contract value and count (up to four 300 kW systems)', '220.8 $m', IFPC), ('2025 annual PRSU measure: total return against Russell 2000, 200% at 75th percentile', 'n/a', PROXY), ('Purchase commitments at end 2025, all due in 2026', '55.692 $m', S10K)]: src.append((a, '', '', b, '', 'reported', c_, '2026-12-24'))
    return H, src

def programmes(m, ws):
    m.title('Programmes', 'Defence revenue by programme: value x probability x timing', 'Live links to the three case sheets. The ceiling of a contract is not backlog: only the funded part is.')
    R = [('Defence products', None), ('Missile laser sensing (one named US missile family)', 'ms_rev'), ('Lasers and amplifiers for other integrators, allied buyers, classified sensing', 'od_rev'), ('HELSI-2 amplifiers (programme ending)', 'he_a'), ('New production awards: market x win probability', 'aw_rev'), ('JLWS options delivered as hardware', 'jl_hw'), ('Production after JLWS prototypes: units x price x share x probability', 'por_rev'),
         ('Advanced development', None), ('JLWS: funded part ($44m)', 'jl_fr'), ('JLWS: unfunded options x probability x timing', 'jl_dv'), ('Other Pentagon laser development: budget x share', 'core_rev'), ('Golden Dome laser money x probability x share', 'gd_rev')]
    r = 3
    for n in CASES:
        r += 1; m.head(ws, r, [f'{n} case, $m']+[f'{y}' for y in m.fyl]); 
        for lab, k in R:
            r += 1; m.put(ws, r, 1, lab, bold=k is None)
            if k:
                for y in range(m.Y): m.put(ws, r, 2+y, '='+m.ref(n, k, 'fy', y), 'm')
        r += 1; m.put(ws, r, 1, 'Total JLWS revenue booked from 1 October 2026', bold=True); m.put(ws, r, 2, '=SUM('+','.join(f"{n}!{L(m.col['fy',0])}{m.R[k]}:{L(m.col['fy',10])}{m.R[k]}" for k in ('jl_fr', 'jl_dv', 'jl_hw'))+')', 'm0', bold=True); m.put(ws, r, 3, 'of a 627 ceiling. 44 is funded; about 4 of it was probably booked in Q3 26 (my estimate)', italic=True)
        r += 1
    r += 1; m.sec(ws, r, 'Cross-check: does the money exist? (US$ millions, FY27 request and out-year plan)', 12); r += 1
    m.head(ws, r, ['Item', 'Amount', 'Note']); r0 = r
    rows = [('JLWS money in the published plan, FY27 to FY31 (Navy + Army)', 676, 'Overstated: the Navy part equals its whole directed energy line, which also pays for other lasers. '+JBUD, 'm0', 0),
            ('nLIGHT share of initial JLWS money', '=44/86', '44 of 86; Lockheed has the rest. '+JLWS, 'p', 1),
            ('Most that nLIGHT could book through FY31 if the split holds and every dollar is JLWS', f'=B{r+1}*B{r+2}', 'Compare with the 627 ceiling', 'm0', 1)]
    for lab, v, why, f, blk in rows: r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 2, v, f, None if blk else '0000FF'); m.put(ws, r, 3, why)
    cap = r
    for n in CASES:
        r += 1; m.put(ws, r, 1, f'{n}: JLWS revenue through FY31 as share of that'); m.put(ws, r, 2, '=SUM('+','.join(f"{n}!{L(m.col['fy',0])}{m.R[k]}:{L(m.col['fy',5])}{m.R[k]}" for k in ('jl_fr', 'jl_dv', 'jl_hw'))+f')/B{cap}', 'p')
    m.put(ws, r, 3, 'Above 100% needs money that is not in the published plan, for example Golden Dome')
    r += 2; m.sec(ws, r, 'Core Pentagon laser lines', 12); r += 1; m.head(ws, r, ['US$ millions', 'FY26 enacted', 'FY27 request', 'Change']); r1 = r
    for lab, a, b in [('High Energy Laser Advanced Technology 0603924D8Z (paid for HELSI)', 251.34, 201.125), ('Laser prototype development 0604924D8Z', 33.117, 44.485), ('Navy directed energy 0603925N', 75.48, 94.825), ('High Energy Laser Research 0602890D8Z', 95.8, 50.4)]:
        r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 2, a, 'm', '0000FF'); m.put(ws, r, 3, b, 'm', '0000FF'); m.put(ws, r, 4, f'=C{r}/B{r}-1', 'p')
    r += 1; m.put(ws, r, 1, 'Four lines together', bold=True)
    for C in 'BC': m.put(ws, r, 'ABC'.index(C)+1, f'=SUM({C}{r1+1}:{C}{r-1})', 'm', bold=True)
    m.put(ws, r, 4, f'=C{r}/B{r}-1', 'p', bold=True); m.put(ws, r, 5, 'Two lines rise and two fall. The total falls.', italic=True)
    r += 2; m.sec(ws, r, 'Cross-check: share of the laser weapon market', 12); r += 1; m.head(ws, r, ['US$ millions']+list(m.fyl)); mk = r+1
    m.put(ws, mk, 1, 'High energy laser weapon market (2,170 in 2026, +8.6% a year, MarketsandMarkets; secondary, estimates vary widely)')
    for y in range(m.Y): m.put(ws, mk, 2+y, 2170 if y == 0 else f'={L(1+y)}{mk}*1.086', 'm0', '0000FF' if y == 0 else None)
    r = mk
    for n in CASES:
        r += 1; m.put(ws, r, 1, f'{n}: nLIGHT directed energy revenue / market (all development plus defence products excluding missile sensing)')
        for y in range(1, m.Y): m.put(ws, r, 2+y, f"=({m.ref(n,'rev_dev','fy',y)}+{m.ref(n,'rev_defp','fy',y)}-{m.ref(n,'ms_rev','fy',y)})/{L(2+y)}{mk}", 'p')
    ws.column_dimensions['A'].width = 88
    for c in range(2, 13): ws.column_dimensions[L(c)].width = 11

def sotp(m, ws):
    m.title('SumOfParts', 'What would the pieces fetch today?', 'Cross-check only: zero weight in value. Base-case FY27 revenue at sales multiples listed peers trade on now, plus cash.')
    m.head(ws, 4, ['Business', 'Revenue FY27', 'EV / sales low', 'EV / sales middle', 'EV / sales high', 'Value low', 'Value middle', 'Value high', 'Why these multiples'])
    r = 4
    for lab, k, a, b, c_, why in [('Defence products', 'rev_defp', 3.5, 5.5, 9, 'AeroVironment 3.5x, Mercury 5.6x, Karman 9.0x trailing sales'), ('Defence development', 'rev_dev', .8, 1, 1.3, 'Cost-plus work at about 8% gross margin. Defence primes trade near 2x sales but earn 10 to 13% after overhead'), ('Commercial', 'rev_comm', 1.3, 1.7, 2.3, 'IPG Photonics 1.7x trailing sales')]:
        r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 2, '='+m.ref('Base', k, 'fy', 1), 'm')
        for j, v in enumerate((a, b, c_)): m.put(ws, r, 3+j, v, 'x', '0000FF'); m.put(ws, r, 6+j, f'={L(3+j)}{r}*$B{r}', 'm0')
        m.put(ws, r, 9, why)
    r += 1; m.put(ws, r, 1, 'Net cash and other claims'); 
    for j in range(3): m.put(ws, r, 6+j, f"={m.val('Base','cash0')}+{m.val('Base','debt0')}+{m.val('Base','oth')}", 'm0')
    r += 1; m.put(ws, r, 1, 'Equity value', bold=True)
    for j in range(3): m.put(ws, r, 6+j, f'=SUM({L(6+j)}5:{L(6+j)}{r-1})', 'm0', bold=True)
    r += 1; m.put(ws, r, 1, 'Per share', bold=True)
    for j in range(3): m.put(ws, r, 6+j, f"={L(6+j)}{r-1}/{m.named['sh_fd']}", 'px', bold=True)
    r += 1; m.put(ws, r, 1, 'EV / sales the market pays for defence products alone, after taking the rest at the middle value'); m.put(ws, r, 7, f"=({m.named['mktcap']}-G6-G7-G8)/B5", 'x', bold=True)
    ws.column_dimensions['A'].width = 80; ws.column_dimensions['I'].width = 90
    for c in 'BCDEFGH': ws.column_dimensions[c].width = 15

def config():
    H, src = history(); q = H['Q']['2026-09-30']; date, price = market.close('LASR')
    est = {int(r['year']): r for r in csv.DictReader(l for l in open(P.parent/'raw/fmp_estimates.csv') if not l.startswith('#'))}
    B = lambda be, ba, bu: {'Bear': be, 'Base': ba, 'Bull': bu}
    gr = lambda x0, g, n=10: [round(x0*(1+g)**i, 2) for i in range(n)]
    ser = []
    def s(k, lab, u, f, v, why, source=JUDG, *seed): ser.append((k, lab, u, f, v, why, source, *seed))
    # ---- defence products
    s('ms_g', 'Missile laser sensing: growth', '%', 'p', B([0, .12, .05, .02, 0, 0, .02, .02, .02, .02, .02], [0, .30, .22, .17, .13, .10, .08, .06, .05, .04, .04], [0, .40, .30, .22, .18, .14, .11, .09, .07, .06, .05]),
      ['Missile restocking peaks early and a second source is qualified', 'Second award was twice the first ($50M against $25M) for about the same period of performance; management expects units and content per missile to keep growing. Fades as restocking ends', 'Restocking lasts longer and a second missile family is won'], CALL2)
    s('od_g', 'Lasers for other integrators, allied buyers and classified sensing: growth', '%', 'p', B([0, .04, -.05, -.05, 0, .02, .02, .02, .02, .02, .02], [0, .16, .14, .12, .10, .08, .07, .06, .05, .05, .04], [0, .22, .21, .18, .15, .12, .10, .08, .07, .06, .05]),
      ['Integrators (KORD, RTX and others) lose their programmes: two US laser weapons have already stopped at prototype', 'Fourth-quarter guidance implies a sharp step up from Q3. Classified sensing is only in low-rate production. No order names or values are disclosed, so this is weak evidence', 'Classified sensing moves to full rate, allied orders repeat'], 'No disclosure; residual of '+S10Q)
    s('he_a', 'HELSI-2 amplifiers', '$m', 'm', [2, 1]+[0]*9, 'CFO: "largely finished with shipping amplifier power". Work has moved to assembling the 1 MW laser', CALL3)
    s('aw_m', 'New laser production orders open to nLIGHT, laser content per year', '$m', 'm0', B([0, 40, 60, 80, 100, 120, 140, 160, 180, 200, 220], [0, 60, 100, 150, 200, 250, 300, 350, 400, 440, 480], [0, 60, 130, 210, 280, 350, 420, 490, 550, 610, 660]),
      'Known orders in 16 months: E-HEL 465 over five years, EOS EUR 71 plus a conditional 80. That is about 160 a year of whole systems; I take roughly 40% as laser content, then grow it', EHEL+' ; data/research.md section I')
    s('aw_p', 'Probability nLIGHT wins those orders', '%', 'p', B([0, .05]+[.06]*9, [0]+[.25]*10, [0, .30, .40]+[.45]*8),
      ['Attalon (ex-Coherent) and IPG hold the lower-power market', 'nLIGHT did not win E-HEL, was not in the December Dugway trials, and has named no HADES order. Four credible laser suppliers (nLIGHT, Attalon, IPG, Lockheed) make 25% an even split', 'HADES at 70 kW and up becomes the default laser for Western integrators'], EHEL+' ; https://dronexl.co/2026/12/16/pentagon-laser-gauntlet-dugway-four-1-million-contracts/')
    # ---- JLWS
    s('jl_f', 'JLWS funded part: share of $44M booked in the period', '%', 'p', [.18, .59, .14]+[0]*8, 'Revenue began in Q3 26 (I assume about 9% then) and ramps in 2027', CALL2)
    s('jl_t', 'JLWS unfunded options: timing of the part that is exercised', '%', 'p', B([0, .30, .45, .25]+[0]*7, [0, .11, .18, .20, .19, .16, .10, .06]+[0]*3, [0, .08, .15, .19, .20, .18, .12, .08]+[0]*3),
      ['Two prototypes are paid for, then the money stops', 'Navy plans about 30 of contracts by March 2027; Army money starts in FY28; system demonstrations from 2028', 'Same start, bigger later years'], JBUD)
    s('jl_h', 'Share of exercised JLWS options delivered as hardware (booked as product)', '%', 'p', B([0]*11, [0, 0, 0, .20, .40, .50]+[.6]*5, [0, 0, .10, .30, .50, .60]+[.7]*5), 'The award covers development, integration and production options. No split is disclosed. Early years are cost-plus development', JLWS)
    s('por_u', 'Laser weapon systems a year bought after the prototypes (both vendors)', '#', 'i', B([0]*11, [0, 0, 0, 0, 0, 4, 6, 8, 10, 12, 14], [0, 0, 0, 0, 2, 6, 12, 18, 24, 28, 32]),
      ['No programme of record', 'Management expects prototypes for a couple of years, then low-rate production, and no programme of record within a year. The 30 kW E-HEL buy is 26 systems over five years', 'A joint programme of record in FY30 for cruise missile and drone defence of bases'], CALL2+' ; '+EHEL)
    s('por_p', 'Price per system', '$m', 'm', [0, 0, 0]+gr(35, .02, 8), 'Between E-HEL at about 18 for a 30 kW system with support and IFPC-HEL prototypes at about 55 each (221 for up to four 300 kW systems)', EHEL+' ; '+IFPC)
    # ---- development
    s('bud', 'Three core Pentagon laser development lines (Navy line excluded: it pays for JLWS)', '$m', 'm', B([95, 281, 265, 240, 220, 210, 210, 212, 214, 216, 218], [95, 296, 294, 279, 265, 260, 268, 276, 284, 293, 302], [95, 310, 320, 320, 320, 325, 335, 345, 355, 366, 377]),
      ['Congress trims the plan 5 to 20%', 'FY26 enacted 380 (one quarter of it in the first column). FY27 request 296, FY28 294, falling to 260 in FY31. The research line has no published figure after FY27: I hold it at 50. Then 3% growth', 'Congress adds to the request, as it did in FY26'], HG, 380.3)
    s('bud_s', 'nLIGHT share of those lines', '%', 'p', B([.168, .17]+[.16]*9, [.168, .19, .18, .18, .18, .18, .20, .22, .22, .22, .22], [.168, .20, .22, .23, .24, .24, .25, .25, .25, .25, .25]),
      ['No successor to HELSI-2', 'FY26 development revenue without JLWS is about 83, or 22% of the enacted lines. HELSI-2 ends around year end, so share dips, then a successor returns it to 22%', 'nLIGHT leads the next scaling step'], S10Q+' ; '+HG)
    s('gd', 'Golden Dome laser money requested', '$m', 'm0', [0, 452, 452, 452, 452, 452, 452, 452, 460, 470, 480], 'FY27 request, held flat. Not appropriated: the stopgap to 19 March 2027 has no extra Golden Dome money', 'https://www.thedefensenews.com/news-details/Pentagon-Requests-Over-2-Billion-for-Directed-Energy-Research-in-FY2027-Budget/')
    s('gd_p', 'Probability that it is funded and open to nLIGHT', '%', 'p', B([0, 0, .05]+[.05]*8, [0, .10, .30, .35, .40, .40, .40, .40, .40, .40, .40], [0, .15, .50]+[.70]*8), 'Policy bill allowed just under 400, but the money still has to pass', 'https://www.defensenews.com/pentagon/2026/12/14/government-funding-bill-includes-27b-boost-for-military/')
    s('gd_s', 'nLIGHT share of it', '%', 'p', B([0]+[.10]*10, [0]+[.12]*10, [0]+[.20]*10), 'Below its share of the core lines, because prime contractors and optics take more of a demonstration', JUDG)
    # ---- commercial
    s('cm_mf', 'Microfabrication lasers', '$m', 'm', B([12.5, 44, 37, 36, 40, 41, 42, 43, 44, 45, 46], [13.8, 52, 50, 51, 53, 54.5, 56, 58, 60, 61.5, 63], [14, 55, 57, 60, 63, 66, 69, 72, 75, 78, 81]),
      ['A normal down-cycle to the bottom half of the 32 to 48 a year range', 'CFO gives 8 to 12 a quarter through the cycle; Q2 26 was 13.3. Stays a little above the range on consumer electronics and chip packaging demand', 'Demand stays at the top'], CALL2)
    s('cm_in', 'Other industrial lasers (after leaving cutting and welding)', '$m', 'm', B([8.5, 30, 28, 27, 27, 27, 27, 27, 27, 27, 27], [10.2, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46], [10.5, 40, 43, 46, 49, 52, 55, 58, 61, 64, 67]),
      ['Price erosion and Chinese rivals', 'Q3 26 commercial revenue of 21.3 less about 12 to 13 of microfabrication, with supply held back. Company expects Q4 to grow', 'Additive manufacturing grows'], S10Q)
    s('cm_cu', 'Catch-up of products held back by Chinese optics', '$m', 'm', B([0, 4]+[0]*9, [0, 12]+[0]*9, [0, 15]+[0]*9), ['China keeps blocking and customers buy elsewhere', 'About 15 is delayed, mostly commercial, now expected in the first half of 2027. It has slipped twice, so I count 12', 'All of it ships'], CALL3)
    # ---- costs
    s('vc_dp', 'Defence products: variable cost', '%', 'p', B([.405, .42, .43, .44, .44, .44, .44, .44, .44, .44, .44], [.395, .39, .385, .385, .385, .385, .385, .385, .385, .385, .385], [.39, .38, .375, .37, .365, .365, .365, .365, .365, .365, .365]),
      ['Lower volumes and price pressure', 'Fitted: 42% of product revenue plus 9.4 a quarter of fixed cost including depreciation reproduces product margin within about 4 points in the four quarters to Q2 26. Q3 26 beat the fit by 10 points, helped by items the CFO said will not repeat. The defence and commercial split is not disclosed; I assume defence is richer', 'Yield and scale'], S10Q+' ; segment table in facts.csv')
    s('vc_cm', 'Commercial products: variable cost', '%', 'p', B([.46, .48, .50, .51, .51, .51, .51, .51, .51, .51, .51], [.455, .455, .46, .46, .46, .46, .46, .46, .46, .46, .46], [.45, .45, .45, .445, .44, .44, .44, .44, .44, .44, .44]), 'As above. The 10-K describes steady price erosion in commercial lasers', S10K)
    s('vc_hw', 'Laser weapon systems (JLWS hardware, later production): variable cost', '%', 'p', B([.80]*11, [.75, .75, .75, .75, .75, .74, .73, .72, .71, .70, .70], [.72, .72, .72, .72, .71, .70, .69, .68, .67, .66, .65]), 'Whole systems include bought-in containers, optics, power and cooling, so margin sits near defence hardware norms (Kratos 23%, Leonardo DRS 25%, AeroVironment 28% gross margin), not near component margin', 'StockAnalysis statistics pages, see Comps')
    s('vc_dv', 'Advanced development: cash cost', '%', 'p', B([.92]+[.93]*10, [.915]*11, [.91]*11), 'Mostly cost-plus-fixed-fee. Segment margin was 7.2%, 7.5% and 8.3% in the last three quarters; guided to about 8%. The 12.4% of FY25 came from fixed-price work that has ended', PR3)
    s('mf', 'Fixed manufacturing cost (cash)', '$m', 'm', B([7.5, 31, 29, 27.5, 27, 27, 27.5, 28, 28.5, 29, 29.5], [7.4, 31.5, 33, 34.5, 36.5, 38.5, 40.5, 42.5, 44.5, 46.5, 48.5], [7.4, 32.5, 36, 40.5, 46, 52, 59, 66, 73, 80, 86]),
      ['Footprint is cut after revenue falls', 'About 7.1 a quarter fits the last two years. Longmont adds 50,000 sq ft in 2027', 'A second expansion'], 'Fitted to segment margins, '+S10Q)
    s('rd', 'R&D (cash, before stock comp and depreciation)', '$m', 'm', B([10.3, 42, 37, 33, 32, 32, 32.5, 33, 34, 35, 36], [10.2, 43, 45.5, 48.5, 51.5, 55, 58.5, 62, 65.5, 69, 72.5], [10.2, 45, 52, 61, 71, 82, 93, 104, 114, 123, 131]), ['Cut after JLWS stops', 'Q3 26 was 12.5 including 2.4 of stock comp. Grows a little slower than revenue', 'More programmes and more rivals to stay ahead of'], S10Q)
    s('sg', 'SG&A (cash, before stock comp and depreciation)', '$m', 'm', B([7.3, 30, 28, 26, 25, 25, 25.5, 26, 26.5, 27, 27.5], [7.2, 31, 32.5, 34.5, 36.5, 39, 41.5, 44, 46.5, 49, 51.5], [7.2, 32, 37, 43, 50, 58, 66, 74, 82, 89, 95]), 'Q3 26 was 13.7 including 6.4 of stock comp. Guidance is 17 to 19 a quarter for R&D and SG&A together, before stock comp', PR3)
    s('oneoff', 'Restructuring and other one-off cost', '$m', 'm', B([1, 2, 6, 4]+[0]*7, [1]+[0]*10, [1]+[0]*10), 'China operations closed in Q3 26 (7.5). Bear includes a second round', S10Q)
    s('sbc_pct', 'Stock compensation as % of revenue', '%', 'p', B([.115, .115, .11, .10, .095, .09, .085, .08, .08, .08, .08], [.115, .105, .092, .083, .076, .070, .065, .060, .057, .054, .052], [.115, .10, .085, .073, .064, .057, .051, .047, .044, .042, .040]), 'Q3 26 13.4% of revenue, FY25 12.8%. 61.4 is still to be expensed over 1.9 years. Falls because the special 2025 award does not repeat', S10Q)
    # ---- capital
    s('capex_core_p', 'Capex as % of revenue', '%', 'p', B([.055, .05, .03, .025, .025, .025, .025, .025, .025, .025, .025], [.055, .050, .043, .038, .036, .035, .034, .033, .032, .031, .030], [.055, .058, .055, .05, .047, .045, .042, .04, .038, .036, .034]), 'Nine-month 2026 capex was 4.8% of revenue. Longmont fit-out in 2027. Company gave no figure for its cost', S10Q)
    s('dep_core_r', 'Depreciation rate on opening net PP&E', '%', 'p', [.27, .26, .25, .24, .23, .22, .21, .21, .21, .21, .21], 'Q3 26 depreciation of 2.9 is 27% a year of opening net PP&E; falls as the asset base gets younger', S10Q)
    s('amort_d', 'Amortization of intangibles', '$m', 'm', [0]*11, 'Intangibles are fully written off', S10Q)
    s('cash_yield', 'Interest earned on cash', '%', 'p', [.035, .036, .035, .035, .035, .035, .035, .035, .035, .035, .035], 'Q3 26 interest of 2.5 on 331 of cash and securities is 3.0% a year; three-month Treasury is higher', S10Q)
    s('px_index', 'Share price path used when shares are issued (multiple of today)', 'x', 'n2', B([1, .5, .35, .27, .23, .21, .215, .22, .23, .235, .24], [1, .97, .94, .91, .88, .86, .92, .99, 1.06, 1.13, 1.2], [1, 1.13, 1.29, 1.48, 1.69, 1.92, 2.12, 2.35, 2.6, 2.85, 3.15]), 'Only affects how many shares stock comp costs. Follows each case\'s own year-5 and year-10 share price', JUDG)
    for k, lab, v, why in [('ar', 'Receivables and contract assets', B([.215, .21, .21, .21, .21, .21, .21, .21, .21, .21, .21], [.215]+[.21]*10, [.215]+[.21]*10), 'Q3 26 21.8% (45.3 receivables plus 24.0 contract assets). Contract assets grow with cost-plus work'), ('inv', 'Inventory', B([.18, .18, .17, .16, .16, .16, .16, .16, .16, .16, .16], [.183, .172, .165, .16, .157, .155, .152, .15, .15, .15, .15], [.183, .172, .165, .16, .157, .155, .152, .15, .15, .15, .15]), 'Q3 26 18.8% after building stock ahead of supply problems; 17.4% at end 2025'),
                       ('oca', 'Other current assets', [.035]*11, 'Q3 26 3.5%'), ('ap', 'Payables and accrued', [.142, .137, .135, .135, .135, .135, .135, .135, .135, .135, .135], 'Q3 26 14.7%, 15.3% at end 2025'), ('cl', 'Contract liabilities (customer money in advance)', [.045, .042, .04, .04, .04, .04, .04, .04, .04, .04, .04], 'Q3 26 4.6%'), ('ocl', 'Other current liabilities', [.0075]*11, 'Current part of leases')]:
        s(k+'_pct', lab+' as % of revenue', '%', 'p', v, why, S10Q)
    s('rate_rev', 'Interest rate: revolver', '%', 'p', [.06]*11, 'Undrawn; quoted at 6.00% on 30 September 2026', S10Q)

    c = lambda k, lab, u, f, v, why, so=JUDG: (k, lab, u, f, v, why, so)
    scal = [
        c('prob', 'Probability', '%', 'p', [.35, .45, .20], 'Bear 35%: both earlier US Army laser weapons in nLIGHT\'s field (DE M-SHORAD, IFPC-HEL) stopped at prototype and the first production award went to a rival supplier. Bull 20%: needs a programme of record by FY30, Golden Dome money and a sensing ramp together. No US laser weapon above 50 kW has reached production'),
        c('wacc', 'Discount rate', '%', 'p', .11, '10-year Treasury 5.03% plus 6 points. One point above a steady business: small company, GAAP losses, budget-driven sales. Net cash and no debt argue against going higher. Measured beta is 2.4', 'US Treasury 2026-12-23; StockAnalysis beta'),
        c('tg', 'Terminal growth', '%', 'p', [.02, .03, .035], 'Nominal economy-like growth or a little less'),
        c('tm', 'Terminal operating margin (after stock comp)', '%', 'p', [.03, .165, .205], 'Base sits between large defence contractors (10 to 13%) and Teledyne (about 20%), and matches what the base case reaches in FY36. nLIGHT has not earned a full-year operating profit in its last four years, so even the base case is a claim about the future', 'Case sheets; StockAnalysis'),
        c('ronic', 'Return on new capital after year 10', '%', 'p', [.09, .30, .35], 'How much must be reinvested to grow. By FY36 the base case earns about 40% after tax on plant and working capital; I assume competition takes some of that away'),
        c('tax_rate', 'Tax rate', '%', 'p', .23, 'Federal 21% plus state'), c('min_tax', 'Minimum annual cash tax (state, foreign)', '$m', 'm', .7, 'Tax expense was 0.7 in FY25', S10K),
        c('dep_cogs', 'Share of depreciation in cost of revenue', '%', 'p', .80, 'Mostly factory equipment; split not disclosed'), c('dep_rnd', 'Share of depreciation in R&D', '%', 'p', .12, 'Not disclosed'), c('am_cogs', 'Share of amortization in cost of revenue', '%', 'p', .5, 'No amortization left'),
        c('sbc_cogs', 'Share of stock comp in cost of revenue', '%', 'p', .11, 'Nine months 2026: 3.4 of 31.8', S10Q), c('sbc_rnd', 'Share of stock comp in R&D', '%', 'p', .235, 'Nine months 2026: 7.4 of 31.8', S10Q),
        c('sbc_dil', 'Shares issued per dollar of future stock comp', 'x', 'n2', .85, '61.4 of the coming expense belongs to awards already in the share count, about 15% of ten years of stock comp in the base case', S10Q),
        c('min_cash', 'Minimum cash before the model issues shares', '$m', 'm', 60, 'About two months of cost'), c('nol0', 'Tax losses available at start', '$m', 'm', 205, 'Federal losses at end 2025. 2026 taxable result not known; a change-of-control limit is possible after the 2026 share sale', S10K),
        c('other_claims', 'Other claims and assets', '$m', 'm', [-6, -6, -6], 'Long-term tax accrual of 6.0. Leases of 19.3 left out because rent is in costs', S10Q),
        c('exit_metric', 'Exit multiple basis (1 = EBITDA before stock comp, 2 = sales)', '#', 'i', [2, 1, 1], 'Bear EBITDA is close to zero, so sales are the only usable base'),
        c('exit_eb5', 'Year-5 EV / EBITDA', 'x', 'x', [9, 16, 22], 'Blended by gross profit before fixed cost in FY31. Base: defence products 17x (76%), commercial 12x (21%), development 10x (3%) = 16x. Bull: 24x (80%), 13x (16%), 10x (4%) = 22x. Peers: L3Harris 14x, Lockheed 16x, IPG 17x, Leonardo DRS 19x, Teledyne 19x, AeroVironment 32x, Karman 35x trailing. Those figures count stock comp as a cost and mine does not. 16x here equals about 23x after stock comp in the base case, near today\'s peer median', 'StockAnalysis, see Comps'),
        c('exit_s5', 'Year-5 EV / sales (bear only)', 'x', 'x', [1.0, 3, 5], 'IPG Photonics trades at 1.7x while earning a 10% EBITDA margin after stock comp; the bear business earns less. In April 2025, before the rally, the market paid roughly 1.2x sales for nLIGHT', 'StockAnalysis, see Comps'),
        c('exit_eb10', 'Year-10 EV / EBITDA', 'x', 'x', [8, 14, 17], 'Slower growth by then; close to large defence names today', 'StockAnalysis, see Comps'), c('exit_s10', 'Year-10 EV / sales (bear only)', 'x', 'x', [1.0, 2.5, 4], 'As year 5'),
        c('div_ps', 'Dividends per share', '$', 'n2', 0, 'None'), c('w_dcf', 'Weight: DCF', '%', 'p', .5, 'Equal weight with the year-5 exit: the DCF carries the long view, the exit limits reliance on production that no one has ordered'), c('w_exit', 'Weight: year-5 exit value', '%', 'p', .5, 'As above'), c('w_cust', 'Weight: company-specific', '%', 'p', 0, 'Not used'),
        c('ms0', 'Missile laser sensing, FY26 revenue', '$m', 'm', 36, 'RTX was 11% of revenue in Q3 and in nine months 2026 (26.0). Used as a stand-in for the missile programme. RTX also buys lasers for weapons, so this may be too high', S10Q), c('ms_q4', 'Missile laser sensing, Q4 26', '$m', 'm', 10, 'Newer sensing programmes "started to really ramp"', CALL3),
        c('od0', 'Other defence hardware, FY26 revenue', '$m', 'm', 77, 'Residual: defence products of 94.0 in nine months, less RTX 26.0, less about 17 of HELSI-2 amplifiers (US government direct sales less development revenue), plus Q4', S10Q), c('od_q4', 'Other defence hardware, Q4 26', '$m', 'm', [25, 27, 28], 'Guided products of 63 less about 24 commercial, 10 sensing and 2 amplifiers', PR3),
        c('jl_un', 'JLWS: unfunded part of the ceiling', '$m', 'm0', 583, '627 ceiling less 44 funded', JLWS), c('jl_fn', 'JLWS: funded part', '$m', 'm', 44, 'Initial award, 9 July 2026', JLWS),
        c('jl_ex', 'JLWS: probability-weighted share of unfunded options exercised', '%', 'p', [.15, .50, .90], 'In the base case nLIGHT books more than 80% of what the published plan could pay it through FY31 if every dollar went to JLWS (Programmes tab), so 50% is already generous. Bear matches a programme that ends at prototypes. Bull needs Golden Dome money', JBUD),
        c('por_pr', 'Probability of production after JLWS prototypes', '%', 'p', [0, .35, .80], 'Of three recent US laser weapon efforts (DE M-SHORAD, IFPC-HEL, E-HEL) one reached production', EHEL), c('por_sh', 'nLIGHT revenue share of those systems', '%', 'p', [0, .5, .6], 'Two vendors; nLIGHT had 51% of initial JLWS money', JLWS)]
    qin = [('ph_defp', 'Share of annual revenue: Defence products', '%', 'p', [1, .225, .245, .260, .270, .235, .245, .255, .265], 'HELSI-2 gap in early 2027, then sensing ramps', 'Compare Hist_Q'), ('ph_dev', 'Share of annual revenue: Advanced development', '%', 'p', [1, .215, .24, .265, .28, .24, .25, .25, .26], 'JLWS ramps through 2027', CALL2),
           ('ph_comm', 'Share of annual revenue: Commercial', '%', 'p', [1, .25, .27, .24, .24, .24, .25, .255, .255], 'Delayed products ship in the first half of 2027', CALL3)]
    rows = ['Defence products: programme value x probability x timing',
        Row('ms_b', 'Missile laser sensing, full-year base', d='={ms_b<}*(1+{ms_g})', d0='={s.ms0}', agg=None), Row('ms_rev', 'Missile laser sensing (first column: Q4 26 only)', d='={ms_b}', d0='={s.ms_q4}', agg=None),
        Row('od_b', 'Other defence hardware, full-year base', d='={od_b<}*(1+{od_g})', d0='={s.od0}', agg=None), Row('od_rev', 'Other defence hardware (first column: Q4 26 only)', d='={od_b}', d0='={s.od_q4}', agg=None),
        Row('aw_rev', 'New production awards: market x win probability', d='={aw_m}*{aw_p}', agg=None),
        Row('jl_opt', 'JLWS options exercised: unfunded ceiling x probability x timing', d='={s.jl_un}*{s.jl_ex}*{jl_t}', agg=None), Row('jl_hw', 'JLWS options delivered as hardware', d='={jl_opt}*{jl_h}', agg=None),
        Row('por_rev', 'Production after prototypes: units x price x share x probability', d='={por_u}*{por_p}*{s.por_sh}*{s.por_pr}', agg=None),
        Row('rev_defp_d', 'Defence products revenue', d='={ms_rev}+{od_rev}+{he_a}+{aw_rev}+{jl_hw}+{por_rev}', ab='seg_defp', agg=None), Row('vc_defp', 'Defence products variable cost % (component and system mix)', '%', 'p', d='=(({ms_rev}+{od_rev}+{he_a}+{aw_rev})*{vc_dp}+({jl_hw}+{por_rev})*{vc_hw})/{rev_defp_d}', agg=None),
        'Advanced development: funded work, options, budget x share', Row('jl_fr', 'JLWS funded part', d='={s.jl_fn}*{jl_f}', agg=None), Row('jl_dv', 'JLWS options booked as development', d='={jl_opt}-{jl_hw}', agg=None), Row('core_rev', 'Other Pentagon laser development: budget x share', d='={bud}*{bud_s}', agg=None), Row('gd_rev', 'Golden Dome: money x probability x share', d='={gd}*{gd_p}*{gd_s}', agg=None),
        Row('rev_dev_d', 'Advanced development revenue', d='={jl_fr}+{jl_dv}+{core_rev}+{gd_rev}', ab='seg_dev', agg=None),
        'Commercial', Row('rev_comm_d', 'Commercial revenue', d='={cm_mf}+{cm_in}+{cm_cu}', ab='seg_comm', agg=None), Row('jl_tot', 'Memo: JLWS revenue', d='={jl_fr}+{jl_opt}', agg=None),
        Row('pgm', 'Memo: product gross margin after depreciation, before stock comp', '%', 'p', d='=1-({rev_defp_d}*{vc_defp}+{rev_comm_d}*{vc_cm}+{mf}+{s.dep_cogs}*{dep})/({rev_defp_d}+{rev_comm_d})', agg=None)]
    costs = [('defp', 'Defence products, variable', 'cogs', 'defp', 'vc_defp', None), ('comm', 'Commercial products, variable', 'cogs', 'comm', 'vc_cm', None), ('dev', 'Advanced development', 'cogs', 'dev', 'vc_dv', None), ('mf', 'Fixed manufacturing', 'cogs', None, None, 'mf'), ('rd', 'R&D', 'rnd', None, None, 'rd'), ('sg', 'SG&A', 'sga', None, None, 'sg'), ('one', 'Restructuring', 'other', None, None, 'oneoff')]
    e = lambda y, k='rev_avg': float(est[y][k]); FM = 'FMP financial-estimates, 2026-12-24'
    qs = sorted(H['Q'])[-4:]; T = lambda k: sum(H['Q'][x][k] for x in qs); ttm_eb = T('rev')-T('cogs')-T('rnd')-T('sga')+T('da')
    return dict(ticker='LASR', name='nLIGHT', cur='USD', gaap='US GAAP', ppy=4, stub=1, last_actual='2026-09-30', price=round(price, 2), price_date=date, price_src='StockAnalysis daily history, shared/data/raw/px_LASR.json',
        fy_label=lambda d: f'FY{d:%y}', segments=[('defp', 'Defence products'), ('dev', 'Defence development'), ('comm', 'Commercial (microfabrication, industrial)')], hist=H, sources=src,
        ppe_classes=[('core', 'All plant and equipment', 'declining')], debt=[('rev', 'Revolver (undrawn, 2027)')],
        globals=[('open_ppe_core', 'Opening PP&E', '$m', q['ppe'], 'm', 'Balance sheet 30 Sep 2026', S10Q), ('open_debt_rev', 'Opening debt: revolver', '$m', 0, 'm', '20.0 repaid in Q2 26; 40.0 available', S10Q)],
        scalars=scal, series=ser, qinputs=qin, driver_rows=rows, costs=costs,
        shares=dict(basic=[('Common shares, 4 Nov 2026 (cover page)', 58.234103, '2026-11-04', S10Q)],
            options=[('Options', .036, 2.75, S10Q), ('Unvested stock units', 1.009, 0, S10Q), ('Special 2025 performance units: all price goals met, vest Jan 2028 and Jan 2029', 2.157, 0, PROXY), ('2025 performance units at 200%', 1.002, 0, S10Q+' (0.501 at target)'), ('2024 performance units at 200%', 1.008, 0, S10Q+' (0.504 at target)')],
            notes=['Annual performance units pay on total return against the Russell 2000, 200% at or above the 75th percentile. LASR closed at 12.78 on 2024-04-01 and 11.67 on 2025-05-09, so both grants are far ahead at today\'s price. The 2022 and 2023 grants paid 200%.', 'Data sites that use 58.2m basic shares understate market value by about 8%.']),
        case_story={'Bear': 'JLWS builds two prototypes and stops, as DE M-SHORAD and IFPC-HEL did. Rival lasers win the lower-power production orders. Missile restocking peaks in 2028 and microfabrication turns down. Management cuts cost, but the company earns almost nothing.',
            'Base': 'JLWS options are exercised about as far as the published budget allows. Missile sensing keeps growing. nLIGHT wins a quarter of new laser production orders, and there is a 35% chance of real production after the prototypes, starting in FY31.',
            'Bull': 'JLWS becomes a joint programme of record in FY30, Golden Dome pays for high-power lasers, HADES wins nearly half of allied and US production orders, and sensing goes to full rate.'},
        val_note='DCF and year-5 exit weighted equally in every case. Production revenue inside each case is already multiplied by a probability, so the base case is an expected path, not a single event.', verdict='Avoid at this price', extra_tabs={'Programmes': programmes, 'SumOfParts': sotp},
        reverse=dict(m0=-.033, m0_why='Trailing operating loss of 18.9 less 8.4 of restructuring, on revenue of 317.7', s2c=3.5, s2c_why='Matches the base case: 3.6 of added revenue per unit of new plant and working capital between FY26 and FY36. Trailing revenue is 2.8 times plant plus working capital', margins=[.10, .14, .18, .22, .26], verdict=[
            'READING THIS TABLE. At an 18% operating margin, already better than most defence contractors, revenue must grow about 22% a year for ten years and reach about 2.3 billion.',
            'Is that plausible? That is about half of the whole high energy laser weapon market one forecaster expects in 2035 (4.5 billion). It would need several production programmes. nLIGHT has none today.',
            'Has anyone done it? nLIGHT has not: revenue was 270 in 2021 and is 318 now, about 3.5% a year, with a fall from 2022 to 2024 in between. The last two years were much faster (FY25 +32%, FY26 about +24%).',
            'My bull case grows about 18% a year and reaches a 20% margin. It is worth slightly less than the price. So the price needs my bull case to happen for certain.']),
        peers=market.peers(['AVAV', 'KTOS', 'KRMN', 'MRCY', 'DRS', 'IPGP', 'COHR', 'TDY', 'LHX', 'LMT', 'EOS']), comp_gp=round(T('rev')-T('cogs'), 0), comp_ebitda=round(ttm_eb, 1), comp_src='Reported last four quarters; EBITDA after stock comp, before restructuring',
        guidance=[('Revenue', 'Q4 FY26', 84, 90, None, '{rev@fq0}', 'm', 'At the midpoint. Company beat the top of its range in six of the last seven quarters, so upside of 2 to 4 is likely', PR3),
            ('Product revenue', 'Q4 FY26', 63, 63, None, '{rev_defp@fq0}+{rev_comm@fq0}', 'm', 'Company gave one figure, "approximately $63 million"', PR3), ('Development revenue', 'Q4 FY26', 24, 24, None, '{rev_dev@fq0}', 'm', 'As above', PR3),
            ('Gross margin', 'Q4 FY26', .30, .36, None, '{gp@fq0}/{rev@fq0}', 'p', 'Near the middle', PR3), ('Adjusted EBITDA (before restructuring)', 'Q4 FY26', 12, 18, None, '{ebitda_adj@fq0}+{other_opex@fq0}', 'm', 'Near the middle', PR3),
            ('Revenue', 'FY26', 320.5, 326.5, e(2026), '{rev@fy0}', 'm', 'Guidance is nine months reported plus the Q4 range', FM), ('Revenue', 'FY27', None, None, e(2027), '{rev@fy1}', 'm', 'Close. I have defence products growing about 14% even though HELSI-2 amplifiers end, and count 12 of the 15 delayed', FM), ('Revenue', 'FY28', None, None, e(2028), '{rev@fy2}', 'm', 'Gap opens. JLWS is capped by the published budget in my model', FM), ('Revenue', 'FY29', None, None, e(2029), '{rev@fy3}', 'm', 'As above', FM), ('Revenue', 'FY30', None, None, e(2030), '{rev@fy4}', 'm', 'Consensus needs production orders by 2030 that no one has placed; I weight them by probability', FM),
            ('Adjusted EBITDA', 'FY26', 47.6, 53.6, e(2026, 'ebitda_avg'), '{ebitda_adj@fy0}+{other_opex@fy0}', 'm', 'Do not use the FMP series. It sits above the top of the guided range with one week left in the year. FMP net income also divides by a stale 50.9m shares', PR3+' ; '+FM), ('Adjusted EBITDA', 'FY27', None, None, e(2027, 'ebitda_avg'), '{ebitda_adj@fy1}+{other_opex@fy1}', 'm', 'FMP figure less its FY26 overshoot of about 12 is near 60. The rest is mix (development at 8% margin replaces amplifiers) and the new Longmont space', FM), ('Adjusted EBITDA', 'FY30', None, None, e(2030, 'ebitda_avg'), '{ebitda_adj@fy4}', 'm', 'Same unreliable series, one EPS estimate', FM),
            *[('Earnings per share before stock comp', f'FY{y-2000}', None, None, float(est[y]['eps_avg']), '({ni@fy%d}+{sbc@fy%d}+{other_opex@fy%d})/{sh@fy%d}' % ((y-2026,)*4), 'n2', w, FM) for y, w in ((2026, 'Close. The EPS consensus fits company guidance; the EBITDA consensus does not. Use this row'), (2027, 'Mix: more development revenue at about 8% margin'), (2028, 'Lower revenue, see above. Four analysts'))]],
        unit_econ=[('Product segment gross margin (before stock comp; compare 45.1% in nine months 2026)', 'p', '{pgm}'), ('Development cash margin', 'p', '1-{vc_dv}'), ('Development share of revenue', 'p', '{rev_dev}/{rev}'), ('Defence share of revenue', 'p', '({rev_dev}+{rev_defp})/{rev}'), ('JLWS revenue ($m; first column Q4 only)', 'm', '{jl_tot}'), ('Fixed manufacturing, R&D and SG&A cash cost ($m; first column Q4 only)', 'm', '{mf}+{rd}+{sg}')],
        hist_kpis=[('k_pgm', 'Products segment gross margin (defence and commercial together, before stock comp)', 'p'), ('k_dgm', 'Development segment gross margin (before stock comp)', 'p'), ('k_def', 'Defence share of revenue', 'p'), ('k_gov', 'US government direct share of revenue', 'p'), ('k_bk', 'Funded backlog', 'm'), ('k_unf', 'Unfunded government contract value (not backlog)', 'm'), ('k_btb', 'Funded book-to-bill', 'n2')],
        summary_notes=['The JLWS contract is a $627M ceiling with $44M funded. The Programmes tab shows what each case books and what the budget could pay.', 'nLIGHT does not disclose defence product margin on its own: the 47% of Q3 2026 covers defence and commercial products together and included items that will not repeat.'])
