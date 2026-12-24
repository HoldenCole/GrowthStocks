"""Rocket Lab (RKLB) model configuration. All money in US$ millions. Sources: data/research.md, data/research_iridium.md, data/processed/*.csv"""
import csv, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'shared/scripts'))
from modelkit import Row, CASES, L, F
from std import standard
import market
P = Path(__file__).parent/'data/processed'
FACT = {r['id']: r for r in csv.DictReader(open(P/'facts.csv'))}
fv = lambda k: float(FACT[k]['value'])
S10Q = 'https://www.sec.gov/Archives/edgar/data/1819994/000181999426000074/rklb-20260930.htm'
CLOSE = 'https://www.sec.gov/Archives/edgar/data/1819994/000175392626002444/g086077_8k.htm'
IQ = 'https://www.sec.gov/Archives/edgar/data/1418819/000141881926000052/irdm-20260930.htm'
PROXY = 'https://www.sec.gov/Archives/edgar/data/1418819/000175392626001637/0001753926-26-001637.txt'
CALL = 'Q3 2026 earnings call (secondary transcript), see data/research.md'
JUDG = 'Judgment'

def history():
    ends = {'Q': {'2024-09-30': 'Q3_2024', '2024-12-31': 'Q4_2024', '2025-03-31': 'Q1_2025', '2025-06-30': 'Q2_2025', '2025-09-30': 'Q3_2025', '2025-12-31': 'Q4_2025', '2026-03-31': 'Q1_2026', '2026-06-30': 'Q2_2026', '2026-09-30': 'Q3_2026'},
            'A': {'2023-12-31': 'FY2023', '2024-12-31': 'FY2024', '2025-12-31': 'FY2025'}}
    seg = {fr: {e: {'seg_launch': fv(f'rklb_launch_rev_{q}')/1e3, 'seg_neutron': 0.0, 'seg_space': fv(f'rklb_space_rev_{q}')/1e3, 'seg_iridium': 0.0} for e, q in d.items()} for fr, d in ends.items()}
    kp = {'Q': {}, 'A': {}}
    for fr, d in ends.items():
        for e, q in d.items():
            o = {'k_l': fv(f'rklb_launches_{q}'), 'k_lgm': fv(f'rklb_launch_gm_{q}')/100, 'k_sgm': fv(f'rklb_space_gm_{q}')/100}
            b = 'rklb_backlog_'+e.replace('-', '_')
            if b in FACT: o['k_bk'] = fv(b)
            kp[fr][e] = o
    H, src = standard('RKLB', seg=seg, kpis=kp)
    # XBRL reports the convertible notes (LongTermDebt) apart from equipment loans (LongTermDebtNoncurrent + Current): add them
    raw = {r['end']: r['val']/1e6 for r in json.load(open(market.RAW/"facts_RKLB.json"))['facts']['us-gaap']['LongTermDebt']['units']['USD']}
    for fr in H:
        for e, o in H[fr].items():
            if e in raw and e < '2026-09-30' and e >= '2023': o['debt'] += raw[e]; o['oncl'] -= raw[e]
    H['A'] = {e: v for e, v in H['A'].items() if e >= '2023'}; H['Q'] = {e: v for e, v in H['Q'].items() if e >= '2024-09-30'}
    src = [s for s in src if (s[1] == 'A' and s[2] >= '2023') or (s[1] == 'Q' and s[2] >= '2024-09-30')]
    for k, r in FACT.items():
        if k.startswith(('rklb_launch_', 'rklb_space_', 'rklb_launches_', 'rklb_backlog_', 'rklb_cap_', 'rklb_g_Q4')): src.append((r['description'], '', r['period_or_asof'], r['value']+' '+r['unit'], r['id'], r['type'], r['source_url'], r.get('accessed') or r.get('accessed_date') or '2026-12-24'))
    for r in csv.DictReader(open(P/'facts_iridium.csv')): src.append(tuple(r.get(c, '') for c in ('description',))+('',)+tuple(r.get(c, '') for c in ('period_or_asof', 'value', 'id', 'type', 'source_url', 'accessed')))
    return H, src

def sotp(m, ws):
    m.title('SumOfParts', 'What are you paying for Neutron?', 'Takes today\'s enterprise value, removes the businesses that already earn revenue at stated multiples, and shows what is left. Cross-check only: weight in value is zero.')
    m.head(ws, 4, ['Business', 'Base-case revenue FY27', 'EV / sales low', 'EV / sales middle', 'EV / sales high', 'Value low', 'Value middle', 'Value high', 'Why this multiple'])
    rows = [('Electron and HASTE', 'rev_launch', 6, 10, 14, 'Firefly trades near 8x trailing sales on lower quality; Electron has 104 flights and a 35-45% gross margin'),
            ('Space Systems', 'rev_space', 3, 6, 9, 'Peers: York 1.1x, Redwire 2.7x, Kratos 3.1x, Voyager 7.9x, Karman 9.1x trailing sales')]
    r = 4
    for lab, k, a, b, c, why in rows:
        r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 2, '='+m.ref('Base', k, 'fy', 1), 'm0')
        for j, v in enumerate((a, b, c)): m.put(ws, r, 3+j, v, 'x', '0000FF'); m.put(ws, r, 6+j, f'={L(3+j)}{r}*$B{r}', 'm0')
        m.put(ws, r, 9, why)
    r += 1; m.put(ws, r, 1, 'Iridium (price actually paid, incl. debt)'); m.put(ws, r, 2, '='+m.ref('Base', 'rev_iridium', 'fy', 1), 'm0')
    paid = f"(Inputs!$E${m.QI['acq_cash']}+Inputs!$E${m.QI['adj_equity']}"+''.join(f"+Inputs!$E${m.QI[k]}" for k in m.QI if k.startswith('adj_debt_'))+')'
    for j, f in enumerate((.75, 1, 1.15)): m.put(ws, r, 3+j, f, '0%', '0000FF'); m.put(ws, r, 6+j, f'={L(3+j)}{r}*{paid}', 'm0')
    m.put(ws, r, 9, 'Percent of price paid. Iridium\'s adviser valued it below the deal price on every method, so 75% is a fair low end')
    r += 1; m.put(ws, r, 1, 'Businesses with revenue today', bold=True)
    for j in range(3): m.put(ws, r, 6+j, f'=SUM({L(6+j)}5:{L(6+j)}{r-1})', 'm0', bold=True)
    t = r; r += 1; m.put(ws, r, 1, 'Enterprise value at today\'s price', bold=True)
    ev = f"({m.named['mktcap']}-({m.val('Base','cash0')}+{m.val('Base','dealc')}+{m.val('Base','debt0')}+{m.val('Base','oth')}))"
    for j in range(3): m.put(ws, r, 6+j, '='+ev, 'm0', bold=True)
    r += 1; m.put(ws, r, 1, 'Left over: value the market puts on Neutron and new services', bold=True)
    for j in range(3): m.put(ws, r, 6+j, f'={L(6+j)}{r-1}-{L(6+j)}{t}', 'm0', bold=True)
    lo = r; r += 1; m.put(ws, r, 1, 'Same, per share')
    for j in range(3): m.put(ws, r, 6+j, f"={L(6+j)}{lo}/{m.named['sh_fd']}", 'px')
    r += 2; m.put(ws, r, 1, 'Neutron gross profit in FY31 (base)'); m.put(ws, r, 2, f"={m.ref('Base','rev_neutron','fy',5)}-{m.ref('Base','cogs_neutron_d','fy',5)}", 'm0'); g = r
    r += 1; m.put(ws, r, 1, 'Left-over value as multiple of that gross profit')
    for j in range(3): m.put(ws, r, 6+j, f'={L(6+j)}{lo}/$B{g}', 'x')
    ws.column_dimensions['A'].width = 58
    for c in 'BCDEFGH': ws.column_dimensions[c].width = 15
    ws.column_dimensions['I'].width = 90

def breakup(m, si):
    c = L(m.col['fy', 4]); x = lambda k: f"{c}{m.pos[k]}"; sc = lambda k: f'$D${m.sr[k]}'
    return f"=MAX(0.01,({sc('bu_ir')}*{x('ir_eb')}+{sc('bu_rl')}*({x('rev_launch')}+{x('rev_space')})+{x('cash')}-{x('debt')}+{sc('other_claims')})/{x('sh')})/(1+{sc('wacc')})^(({c}$5-{m.G['valdate']})/365)"

def config():
    H, src = history(); q = H['Q']['2026-09-30']; date, price = market.close('RKLB'); est = {int(r['year']): r for r in csv.DictReader(l for l in open(P.parent/'raw/fmp_estimates.csv') if not l.startswith('#'))}
    B = lambda be, ba, bu: {'Bear': be, 'Base': ba, 'Bull': bu}
    gr = lambda x0, g, n=10: [round(x0*(1+g)**i, 2) for i in range(n)]
    ser = []
    def s(k, lab, u, f, v, why, source=JUDG, *seed): ser.append((k, lab, u, f, v, why, source, *seed))
    # ---- Electron / HASTE
    s('el_n', 'Electron and HASTE launches', '#', 'i', B([8, 28, 30, 32, 33, 34, 35, 36, 36, 37, 38], [8, 32, 38, 44, 49, 53, 56, 58, 60, 62, 63], [8, 35, 43, 52, 60, 68, 75, 80, 85, 88, 90]),
      ['Rideshare and Neutron itself take small-satellite customers; hypersonic test budgets slip. Growth stalls near 35 a year', 'CFO points to about 20% growth; 117 small launches in backlog; growth fades as the small-launch market fills. First nine months of 2026: 18 flights, 7 more to 23 Dec, 1 listed for 26 Dec', 'Hypersonic (HASTE) demand and sovereign customers keep growth near 20% to 2030; needs more than today\'s stated factory capacity of 52 a year'], 'Flight list and '+CALL, 21)
    s('el_p', 'Launch segment revenue per flight', '$m', 'n2', B([8.9, 8.8, 8.8, 8.9, 9.0, 9.1, 9.2, 9.3, 9.4, 9.5, 9.6], [8.9, 9.1, 9.3, 9.5, 9.7, 9.9, 10.1, 10.3, 10.5, 10.7, 10.9], [8.9, 9.4, 9.8, 10.2, 10.5, 10.8, 11.1, 11.4, 11.7, 12.0, 12.3]),
      ['Discounting against rideshare', 'Nine-month 2026 average is 8.96 (161.3 / 18). CFO gives 8.5 for the Electron backlog, HASTE higher. About 2% a year after that', 'Mix shifts to HASTE at 9.5 or more'], S10Q, 9.48)
    s('el_v', 'Variable cost per Electron flight (cash)', '$m', 'n2', B([3.3, 3.4, 3.5, 3.55, 3.6, 3.65, 3.7, 3.75, 3.8, 3.85, 3.9], [3.3, 3.3, 3.3, 3.3, 3.3, 3.35, 3.4, 3.45, 3.5, 3.55, 3.6], [3.3, 3.2, 3.1, 3.1, 3.1, 3.1, 3.15, 3.2, 3.25, 3.3, 3.35]), 'Company cost per launch was 4.8 in FY25 and 5.4 in Q1 26. The split between variable and fixed is not disclosed; I put about two thirds as variable', S10Q)
    s('el_f', 'Fixed launch operations cost (cash)', '$m', 'm', B([11.5]+gr(47, .035), [11.5]+gr(47, .04), [11.5]+gr(48, .05)), 'Ranges, launch crews and factory overhead. Sized so FY27 segment gross margin lands near 40%, against 40.8% in FY25 and 35.3% in Q3 26', 'Judgment, fitted to segment margins in '+S10Q)
    # ---- Neutron
    s('nt_n', 'Neutron flights that recognise value', '#', 'i', B([0]*11, [0, 0, 1, 3, 5, 8, 11, 14, 17, 20, 23], [0, 1, 4, 9, 16, 24, 32, 39, 45, 50, 54]),
      ['First flight slips to 2028 and fails, a second attempt fails or flies without reuse in 2029, and the programme is stopped in 2030 with nothing to show for it', 'Company plan is 1, 3 and 5 flights in the first three years. First (test) flight now expected in 2027; I run about one year behind company cadence', 'Clean first flight in mid 2027, reuse working by 2029. 54 flights in year 10 compares with about 10 years for Falcon 9 to pass 25 a year'], CALL)
    s('nt_p', 'Price per Neutron flight', '$m', 'm', B([0]+[55, 55, 55, 55, 56, 57, 58, 59, 60, 61], [0]+gr(64, .015), [0]+gr(68, .02)), ['Falcon 9 or Starship price cuts pull prices back to the 50-55 first quoted', 'Eight launches booked in Q3 26 average 64.4; base list price 70, raised from 50-55. SpaceX is reported to be winding down Falcon 9, which supports price until Starship is freely available', 'List price of 70 holds; Falcon 9 lists at 74'], CALL)
    s('nt_own', 'Share of Neutron flights used for own satellites (no outside revenue)', '%', 'p', B([0]*6+[.2, .2, .2, .2, .1], [0]*5+[.1, .2, .25, .25, .2, .1], [0]*4+[.1, .2, .25, .25, .25, .2, .15]), 'Company says up to half of Neutron could serve its own needs. Flights carrying the next Iridium network earn no outside revenue: their saving shows up as lower Iridium capex', CALL)
    s('nt_v', 'Variable cost per Neutron flight (cash)', '$m', 'm', B([0]+[45, 45, 45, 42, 40, 38, 37, 36, 36, 36], [0]+[45, 42, 36, 31, 28, 26, 25, 24.5, 24.5, 25], [0]+[42, 36, 30, 26, 23, 21, 20, 20, 20, 20]), 'New upper stage each flight, booster reuse spread over more flights as reuse matures. No disclosure exists: company target of 50% gross margin is the only anchor. Weak evidence', JUDG+'; target margin from '+CALL)
    s('nt_f', 'Fixed Neutron operating cost once flying (cash)', '$m', 'm', B([0]*11, [0, 20, 110, 150, 175, 200, 220, 240, 255, 270, 285], [0, 40, 130, 175, 215, 250, 285, 315, 340, 360, 380]), 'Pad, recovery fleet and production overhead move out of R&D once the vehicle is in service. Company has mentioned about 80 of fixed cost; I use more because Falcon-class operations need larger teams', 'Secondary report, see data/research.md; '+JUDG)
    # ---- Space Systems backlog
    s('sp_book', 'Space Systems bookings', '$m', 'm', B([150, 650, 700, 750, 800, 850, 900, 950, 1000, 1050, 1100], [250, 1400, 1600, 1800, 2000, 2200, 2400, 2600, 2800, 2950, 3100], [350, 1700, 2200, 2800, 3500, 4200, 4900, 5500, 6000, 6400, 6700]),
      ['Space Development Agency trims or re-competes later tranches; about 77% of backlog sits with five customers', 'Q3 26 bookings were 470 and nine-month bookings 688. Assumes one large government prime award every one to two years plus component sales', 'Wins a prime role on national missile-defence satellites as well as Tranche follow-ons'], CALL)
    s('sp_conv', 'Share of opening backlog turned into revenue in the period', '%', 'p', B([.10, .40, .38, .38, .38, .38, .38, .38, .38, .38, .38], [.107, .42, .43, .43, .43, .43, .43, .43, .43, .43, .43], [.115, .48, .46, .46, .46, .46, .46, .46, .46, .46, .46]), 'FY25 revenue was 59% of opening backlog, but newer awards are longer: CFO describes satellite contracts as earning about 10% / 40% / 40% / 10% over four years. 33% of total backlog is expected within 12 months', S10Q)
    s('sp_turn', 'Share of new bookings turned into revenue in the same period', '%', 'p', B([.10]+[.20]*10, [.12]+[.25]*10, [.14]+[.27]*10), 'Components (reaction wheels, solar, radios, laser terminals) ship within the year', JUDG)
    s('sp_c', 'Cash cost of Space Systems revenue', '%', 'p', B([.61, .625, .63, .63, .63, .63, .63, .63, .63, .63, .63], [.60, .595, .59, .585, .58, .575, .57, .57, .57, .57, .57], [.595, .58, .57, .56, .55, .545, .54, .54, .54, .54, .54]), ['Fixed-price satellite contracts overrun', 'Segment gross margin 33.2% in Q3 26 after depreciation and amortization; cash margin a few points higher. Company says mid-30s on platforms, more on components', 'Laser terminals and own components lift margin'], S10Q)
    # ---- Iridium
    s('ir_yf', 'Fraction of the year Iridium is owned', '%', 'p', [round(15/365, 4)]+[1]*10, 'Closed 17 December 2026: 15 days in the first year', CLOSE)
    s('ir_vs', 'Iridium voice subscribers, average (thousands)', 'k', 'm0', B([395]+gr(385, -.05), [395]+gr(392, -.015), [395]+gr(396, 0)), ['Phones that connect directly to Starlink and Amazon replace satellite handsets', 'Down 3.6% over the last year to 396', 'Safety and government users hold'], IQ)
    s('ir_va', 'Voice revenue per subscriber per month', '$', 'n2', B([48]+gr(47.5, -.01), [48]+gr(48.5, .012), [48]+gr(49.5, .02)), '48 in Q3 26, flat on the year after a price rise', IQ)
    s('ir_is', 'Iridium IoT subscribers, average (thousands)', 'k', 'm0', B([2180]+gr(2230, .02), [2180]+[2290, 2425, 2560, 2690, 2815, 2930, 3035, 3130, 3215, 3290], [2180]+gr(2350, .08)), ['Standard phones with satellite messaging replace personal trackers', 'Growing 9% a year now, mostly low-priced personal devices; fades to 2-3%', 'New standards-based service (NTN Direct) opens new devices'], IQ)
    s('ir_ia', 'IoT revenue per subscriber per month', '$', 'n2', B([7.6]+gr(7.4, -.02), [7.6]+[7.6]*10, [7.6]+gr(7.7, .01)), '7.63 in Q3 26, down 4% on the year', IQ)
    s('ir_bb', 'Broadband revenue', '$m', 'm', B([47]+gr(43, -.10), [47]+gr(45, -.05), [47]+gr(47, -.02)), 'Ships now use Starlink first and Iridium as backup; revenue down 9% on the year in Q3 26', IQ)
    s('ir_em', 'US government airtime contract (EMSS)', '$m', 'm', B([110.5, 105, 85]+gr(80, 0, 8), [110.5]+gr(110.5, .01), [110.5]+gr(118, .025)), ['Renewed at a quarter less as the Space Force shifts to other networks', 'Contract is only extended to March 2027; I assume renewal at about today\'s price. No signed successor: this is an assumption', 'Renewed with a price rise'], IQ)
    s('ir_ho', 'Aircraft tracking (Aireon), timing and hosted services', '$m', 'm', B([166]+gr(166, .02), [166]+gr(172, .055), [166]+gr(180, .09)), 'Q3 26 run rate is 41.4 a quarter with Aireon fully included', IQ)
    s('ir_eq', 'Iridium equipment sales', '$m', 'm', B([78]+gr(72, -.02), [78]+gr(79, .01), [78]+gr(82, .03)), 'Iridium guided to a normal level of 80-90; Q3 26 run rate 76', IQ)
    s('ir_en', 'Iridium engineering and support', '$m', 'm', B([158]+gr(150, -.03), [158]+gr(162, .03), [158]+gr(168, .06)), 'Mostly one Space Development Agency ground programme (five years from 2024). Q3 26 run rate 157', IQ)
    s('ir_new', 'New services on the next network', '$m', 'm', B([0]*11, [0]*7+[40, 110, 200, 320], [0]*5+[50, 150, 320, 550, 800, 1100]), ['None: network arrives late into a crowded market', 'Next network is not in service until about 2033; modest start', 'Direct-to-device and government services on a cheaper, faster-built network'], JUDG+': nothing disclosed. Weak evidence')
    s('ir_c', 'Iridium network, ground and Aireon operating cost (cash)', '$m', 'm', B([106]+gr(108, .03), [106]+gr(106, .025), [106]+gr(104, .025)), 'Backed out so that FY27 Iridium EBITDA is close to the Q3 26 run rate (135.6 a quarter) rather than the 577 in the merger-proxy plan', PROXY)
    s('ir_s', 'Iridium R&D and overhead (cash)', '$m', 'm', B([160]+gr(155, .03), [160]+gr(148, .025), [160]+gr(138, .025)), 'FY25 R&D 19.7 and SG&A 157.7 less stock comp, plus Aireon, less modest savings. The company calls synergies significant but gives no figure', IQ)
    # ---- shared operating costs
    s('rd', 'R&D excluding Iridium (cash, net of customer funding)', '$m', 'm', B([97, 420, 430, 390, 220, 150, 150, 155, 160, 165, 170], [96, 395, 340, 310, 330, 365, 405, 445, 485, 525, 560], [95, 385, 345, 380, 470, 600, 760, 920, 1080, 1230, 1370]),
      ['Two more years of full Neutron spending after a failure, then the programme is cut', 'Q3 26 was 98.4 including 5.6 of stock comp. Stays high through first flight, then falls as Neutron spending moves into production cost (charged separately as Neutron fixed cost), then grows with new vehicles and payloads', 'More programmes, funded by growth'], S10Q)
    s('sg', 'SG&A excluding Iridium (cash)', '$m', 'm', B([43]+gr(185, .025), [43]+[190, 215, 240, 265, 290, 315, 340, 362, 384, 405], [43]+[195, 235, 285, 345, 410, 480, 550, 620, 690, 750]), 'Q3 26 was 70.9, including 21.3 of deal costs and 7.9 of stock comp, so about 40 a quarter underlying', S10Q)
    s('oneoff', 'One-off deal costs', '$m', 'm', [160]+[0]*10, 'Pro forma statements show 229 of cash deal costs; about 68 had been booked by both companies by 30 September. Remainder is my estimate', PROXY)
    s('sbc_pct', 'Stock compensation as % of revenue', '%', 'p', B([.062, .068, .066, .064, .062, .06, .058, .056, .055, .055, .055], [.062, .065, .06, .055, .051, .048, .046, .044, .042, .041, .04], [.062, .062, .055, .049, .044, .041, .038, .036, .035, .034, .033]), 'Q3 26 6.8%, FY25 11.8%. Q4 guide 17-19 plus Iridium awards (pro forma 66 in FY25)', S10Q)
    # ---- capital
    s('cx_p', 'Capex excluding Iridium and Neutron, % of non-Iridium revenue', '%', 'p', B([.07]+[.075]*10, [.07, .07, .065, .06, .055, .055, .05, .05, .05, .05, .05], [.07, .07, .065, .06, .055, .05, .05, .05, .045, .045, .045]), 'Total capex was 26% of revenue in FY25 and 12% in the first nine months of 2026, both including Neutron', S10Q)
    s('cx_n', 'Neutron capex: pads, factory, recovery ships, boosters', '$m', 'm', B([15, 110, 120, 60]+[0]*7, [15, 110, 130, 140, 140, 130, 120, 115, 110, 110, 110], [15, 120, 160, 190, 200, 200, 190, 180, 170, 160, 160]), 'Second pad, extra boosters and ships are needed for more than about 10 flights a year. No company figure exists', JUDG)
    s('capex_sat_d', 'Iridium capex: upkeep plus next network', '$m', 'm', B([4, 100, 105, 130, 280, 420, 480, 480, 420, 300, 170], [4, 95, 98, 150, 300, 480, 560, 540, 430, 270, 160], [4, 95, 150, 300, 480, 560, 520, 400, 280, 200, 180]),
      ['About 1.9bn above upkeep for a smaller replacement network: with no Neutron it flies on rivals\' rockets, and falling revenue does not support the 3.0bn implied by Iridium\'s own plan', 'About 2.2bn above upkeep, a quarter less than Iridium\'s own plan implies, because Rocket Lab builds and launches in-house', 'Same spend, started two years earlier'], 'Merger proxy plan implies about 3.0bn over 2031-35 (my inference, see research_iridium.md)')
    s('dep_core_r', 'Depreciation rate, Rocket Lab assets', '%', 'p', [.10]+[.115, .12, .125, .13, .13, .13, .13, .13, .13, .13], 'Q3 26 D&A of 21.7 less amortization of about 11.8 is 10% a year of opening net PP&E; rises as Neutron assets enter service', S10Q)
    s('dep_sat_r', 'Depreciation, Iridium network', '$m a year', 'm', B([8]+[215, 215, 216, 218, 220, 226, 240, 260, 280, 290], [8]+[215, 215, 217, 220, 224, 232, 250, 280, 305, 315], [8]+[215, 215, 218, 224, 240, 265, 290, 305, 315, 320]), 'Q3 26 D&A of 62.1 less about 8 of amortization. Steps up when new satellites enter service', IQ)
    s('amort_d', 'Amortization of intangibles', '$m a year', 'm', [14.5]+[131, 128, 126, 122, 115, 110, 105, 103, 92, 92], 'Rocket Lab schedule (39.7 in FY27 falling to 30.5 in FY30) plus 67.6 on Iridium and about 24 on Aireon. Spectrum is not amortized', S10Q+' ; '+PROXY)
    s('cash_yield', 'Interest earned on cash', '%', 'p', [.040, .040, .037, .035, .035, .035, .035, .035, .035, .035, .035], 'Three-month Treasury 4.46% on 23 Dec 2026, less some idle cash; company guided to about 45 of net interest income in Q4', 'US Treasury curve, shared/data/raw/ust_curve.csv')
    s('px_index', 'Share price path used when shares are issued (multiple of today)', 'x', 'n2', B([1, .6, .4, .25, .2, .15, .15, .15, .15, .15, .15], [1, .92, .84, .76, .70, .66, .70, .76, .84, .92, 1.0], [1, 1.1, 1.2, 1.35, 1.5, 1.7, 1.9, 2.15, 2.4, 2.65, 2.9]), 'Only affects how many shares stock comp and any raise cost. Follows the scenario\'s own year-5 and year-10 share prices', JUDG)
    for k, lab, v, why in [('ar', 'Receivables and contract assets', [.23, .235, .23, .22, .21, .21, .20, .20, .20, .20, .20], 'Q3 26 pro forma for Iridium 20%; contract assets grow with satellite programmes'), ('inv', 'Inventory', [.185, .18, .175, .17, .165, .16, .155, .15, .15, .15, .15], 'Pro forma 19%; rises with Neutron parts, falls with scale'), ('oca', 'Other current assets', [.08, .075, .07, .065, .06, .06, .06, .06, .06, .06, .06], 'Pro forma 8%'),
                       ('ap', 'Payables and accrued', [.11, .11, .11, .11, .11, .11, .11, .11, .11, .11, .11], 'Pro forma 11%'), ('ocl', 'Other current liabilities', [.046, .045, .045, .045, .045, .045, .045, .045, .045, .045, .045], 'Pro forma 5%')]:
        s(k+'_pct', lab+' as % of revenue', '%', 'p', v, why, S10Q)
    s('cl_pct', 'Contract liabilities (customer money in advance) as % of revenue', '%', 'p', B([.24, .20, .18, .16, .15, .14, .13, .13, .13, .13, .13], [.25, .24, .23, .22, .21, .20, .19, .18, .17, .17, .17], [.25, .26, .26, .25, .24, .23, .22, .21, .20, .20, .20]), 'Pro forma 25%. A real source of funding: Neutron deposits and satellite milestones. Unwinds if bookings slow', S10Q)
    # ---- debt
    s('repay_tl', 'Repayment: Iridium term loan', '$m', 'm', B([4.4, 17.7, 17.7, 17.7, 317] + [0]*6, [4.4, 17.7, 17.7, 17.7, 717, 200, 200, 200, 200, 200, 0], [4.4, 17.7, 17.7, 317, 1417]+[0]*6), ['1% a year, then only 300 repaid at maturity and the rest refinanced', '1% a year, 700 repaid from cash at the September 2030 maturity, the rest refinanced and paid down over five years', 'Repaid by maturity'], IQ)
    s('rate_tl', 'Interest rate: Iridium term loan', '%', 'p', B([.071, .072, .072, .073, .085, .09, .09, .09, .09, .09, .09], [.071, .071, .068, .067, .067, .067, .067, .067, .067, .067, .067], [.071, .071, .068, .065, .065]+[.065]*6), 'One-month rate about 4.35% plus 2.50-3.00%. The rate cap lapsed in November 2026', CLOSE)
    s('repay_air', 'Repayment: Aireon term loan', '$m', 'm', [0, 0, 151.4]+[0]*8, 'Due October 2028; repaid from cash', IQ)
    s('rate_air', 'Interest rate: Aireon term loan', '%', 'p', [.106]*11, 'One-month rate plus 6.25%', IQ)
    s('repay_sell', 'Repayment: Aireon seller loan', '$m', 'm', [0, 183.4]+[0]*9, 'No interest; due about 2 July 2027', IQ)
    s('repay_rev', 'Repayment: revolver', '$m', 'm', [0, 50]+[0]*9, 'Assumed repaid from cash', JUDG)
    s('rate_rev', 'Interest rate: revolver', '%', 'p', [.071]*11, 'Same margin as term loan', CLOSE)
    s('repay_old', 'Repayment: small legacy debt', '$m', 'm', [0]*11, 'Left outstanding; 1.3 of it is a convert far in the money', S10Q)

    c = lambda k, lab, u, f, v, why, so=JUDG: (k, lab, u, f, v, why, so)
    scal = [
        c('prob', 'Probability', '%', 'p', [.35, .45, .20], 'Bear 35%: Neutron has already slipped more than once and had two tank problems in 2026, and new medium rockets usually fail or slip early. Bull 20%: needs Neutron, reuse, satellite prime wins and a cheap Iridium replacement all to work'),
        c('wacc', 'Discount rate', '%', 'p', .105, '10-year Treasury 5.03% plus about 5.5 points. Measured beta of 3.2 would give over 20%, which says more about trading than business risk; Iridium cash flow and net cash argue for less. Same in every case: risk sits in the scenarios', 'US Treasury 2026-12-23; StockAnalysis beta'),
        c('tg', 'Terminal growth', '%', 'p', [.025, .035, .035], 'Nominal economy-like growth'),
        c('tm', 'Terminal operating margin (after stock comp)', '%', 'p', [.08, .22, .28], 'Company long-term target is mid-to-upper 20s before some costs. Mature space and defence primes earn 8-14%; SpaceX-like launch plus services earns more. Base sits below target, bull at target', CALL),
        c('am_ded', 'Share of acquired-intangible amortization that is tax deductible', '%', 'p', .1, 'Iridium and Geost were share purchases, so their written-up intangibles bring no tax deduction', JUDG),
        c('ronic', 'Return on new capital after year 10', '%', 'p', [.11, .28, .32], 'How much must be reinvested to grow. By FY36 the base case earns about this much after tax on plant and working capital (goodwill and spectrum excluded)'),
        c('tax_rate', 'Tax rate', '%', 'p', .23, 'Federal 21% plus state; pro forma statements use 23.24%', PROXY),
        c('min_tax', 'Minimum annual cash tax (state, foreign)', '$m', 'm', 8, 'Iridium paid 7.0 in FY25 while using losses', IQ),
        c('dep_cogs', 'Share of depreciation in cost of revenue', '%', 'p', .75, 'Most assets are satellites, factory and pads; not disclosed'), c('dep_rnd', 'Share of depreciation in R&D', '%', 'p', .15, 'Neutron development assets; not disclosed'),
        c('am_cogs', 'Share of amortization in cost of revenue', '%', 'p', .7, 'Mostly acquired technology'), c('sbc_cogs', 'Share of stock comp in cost of revenue', '%', 'p', .26, 'Q3 26: 4.8 of 18.3', S10Q), c('sbc_rnd', 'Share of stock comp in R&D', '%', 'p', .31, 'Q3 26: 5.6 of 18.3', S10Q),
        c('min_cash', 'Minimum cash before the model issues shares', '$m', 'm', 500, 'A launch company needs a cushion for a failure; about three quarters of operating costs'),
        c('nol0', 'Tax losses available at start', '$m', 'm', 1500, 'Rocket Lab federal losses 841 at end 2025, plus about 170 in 2026, plus about 500 usable from Iridium (its losses and interest carryforwards may be limited by the change of control)', '10-K 2025; '+PROXY),
        c('other_claims', 'Other claims and assets', '$m', 'm', [65, 65, 65], 'Less earn-outs on past deals (50 for Geost) and about 40 of other long-term items; plus about 155 for capped calls bought with old converts (up to 201.9 by 2029, discounted). Leases of 151 left out because rent is in costs', S10Q),
        c('exit_metric', 'Exit multiple basis (1 = EBITDA before stock comp, 2 = sales)', '#', 'i', 1, 'All cases earn EBITDA by year 5'),
        c('exit_eb5', 'Year-5 EV / EBITDA', 'x', 'x', [8, 15, 22], 'Blend by business. Iridium at 8x (bear, base) and 11x (bull): satellite operators trade at 5.9x to 10.1x and a network replacement is due. The rest at 22x (base) and 28x (bull): Lockheed Martin 16x, Teledyne 19x, Howmet 33x, Karman 35x. Iridium is about half of base year-5 EBITDA and a third in bull', 'StockAnalysis, see Comps'),
        c('exit_s5', 'Year-5 EV / sales (not used)', 'x', 'x', [2, 5, 8], 'Not used'), c('exit_eb10', 'Year-10 EV / EBITDA', 'x', 'x', [8, 13, 17], 'Blend again: Iridium 8x to 10x, the rest 16x (base) and 20x (bull). Growth near 10% by then', 'StockAnalysis, see Comps'), c('exit_s10', 'Year-10 EV / sales (not used)', 'x', 'x', [1.5, 4, 6], 'Not used'),
        c('div_ps', 'Dividends per share', '$', 'n2', 0, 'None'), c('w_dcf', 'Weight: DCF', '%', 'p', [0, .5, .5], 'Equal weight with the year-5 exit in base and bull: DCF carries the long view, the exit limits reliance on year 10 and beyond. Not used in the bear case, where the company would be broken up rather than run as modelled'), c('w_exit', 'Weight: year-5 exit value', '%', 'p', .5, 'As above'), c('w_cust', 'Weight: break-up value', '%', 'p', [.5, 0, 0], 'Bear only: after Neutron is stopped, Iridium and the satellite business are worth something to a buyer'), c('bu_ir', 'Break-up: Iridium EV / EBITDA', 'x', 'x', 8, 'Listed satellite operators trade at 5.9x to 10.1x, per Iridium\'s adviser', PROXY), c('bu_rl', 'Break-up: launch and satellites, EV / sales', 'x', 'x', 1.5, 'York 1.1x, Redwire 2.7x trailing sales', 'StockAnalysis, see Comps'),
        c('bk0', 'Space Systems backlog at 30 September 2026', '$m', 'm', 1715, '48% of 3,573 total backlog; the split comes from the call, the total from the 10-Q', S10Q), c('cp_old', 'Conversion price of small legacy convert', '$', 'n2', 5.13, '195.1 shares per 1,000', S10Q)]
    nq = 9; z = lambda v: [v]+[0]*8
    qi = lambda k, lab, v, why, so=IQ: (k, lab, '$m', 'm', z(v), why, so)
    pf = 'Iridium balance at 30 Sep 2026, used as a stand-in for the closing date'
    qin = [('ph_launch', 'Share of annual revenue: Launch', '%', 'p', [1, .22, .24, .26, .28, .22, .24, .26, .28], 'Flight rate rises through the year', 'Compare Hist_Q'), ('ph_neutron', 'Share of annual revenue: Neutron', '%', 'p', [1, 0, 0, 0, 1, 0, .2, .3, .5], 'Later quarters carry the flights', JUDG), ('ph_space', 'Share of annual revenue: Space Systems', '%', 'p', [1, .22, .24, .26, .28, .225, .243, .259, .273], 'Growth through the year', 'Compare Hist_Q'), ('ph_iridium', 'Share of annual revenue: Iridium', '%', 'p', [1, .243, .248, .254, .255, .243, .248, .254, .255], 'Third quarter is seasonally high', IQ),
        qi('acq_cash', 'Iridium: cash paid less cash acquired', round(27*106.158479+13.1-97.9, 1), '27.00 x 106.158m shares, plus 13.1 for options and rights, less 97.9 of Iridium cash', CLOSE),
        qi('pf_rev', 'Iridium revenue in the quarter before closing (for working-capital ratios only)', 209, '77 of 92 days at about 250 a quarter'),
        qi('adj_ar', 'Iridium: receivables', 118.8, pf), qi('adj_inv', 'Iridium: inventory', 62.5, pf), qi('adj_oca', 'Iridium: other current assets', 27.5, pf), qi('adj_ppe_sat', 'Iridium: network and equipment', 2061.7, 'Book value; the pro forma statements made no step-up'),
        qi('adj_intang', 'Iridium: spectrum, technology, customers', 3315.5+566.5+447.4+279, 'Preliminary values from the pro forma statements, plus Aireon intangibles', PROXY), qi('adj_onca', 'Iridium: other long-term assets', 85.6, pf),
        ('adj_goodwill', 'Iridium: goodwill (balancing figure)', '$m', 'm', ['={q.acq_cash}+{q.adj_equity}+{q.adj_ap}+{q.adj_cl}+{q.adj_ocl}+{q.adj_oncl}+{q.adj_debt_tl}+{q.adj_debt_air}+{q.adj_debt_sell}+{q.adj_debt_rev}-{q.adj_ar}-{q.adj_inv}-{q.adj_oca}-{q.adj_ppe_sat}-{q.adj_intang}-{q.adj_onca}']+[0]*8, 'Price paid less net assets. The company had 2,202 before Aireon', PROXY),
        qi('adj_ap', 'Iridium: payables and accrued', 91.9, pf), qi('adj_cl', 'Iridium: deferred revenue', 31.0, pf), qi('adj_ocl', 'Iridium: other current liabilities', 0, 'All other current liabilities at 30 Sep were debt'),
        qi('adj_debt_tl', 'Iridium: term loan', 1774.7, 'Stays in place after closing', CLOSE), qi('adj_debt_air', 'Iridium: Aireon term loan', 151.4, 'Taken on with Aireon'), qi('adj_debt_sell', 'Iridium: Aireon seller loan', 183.4, 'Not mentioned in the closing filing, assumed still owed'), qi('adj_debt_rev', 'Iridium: revolver', 50, 'Drawn at 30 Sep'),
        qi('adj_oncl', 'Iridium: deferred tax and other long-term liabilities', 1125.4+60+60, 'Pro forma deferred tax 1,125 plus about 60 on Aireon and about 60 of other items (estimates)', PROXY),
        qi('adj_equity', 'Value of Rocket Lab shares issued', round(42.463392*56.75, 1), '42.46m shares x 56.75 (17 December close)', CLOSE), ('adj_shares', 'Shares issued for Iridium', 'm', 'n2', z(42.463), '0.4000 x 106.158m; actual count not yet disclosed', CLOSE)]
    rows = [
        'Launch: flights x revenue per flight', Row('rev_launch_d', 'Launch revenue (Electron, HASTE)', d='={el_n}*{el_p}', ab='seg_launch', agg=None), Row('cogs_launch_d', 'Launch cash cost', d='={el_n}*{el_v}+{el_f}', agg=None), Row('lc_p', 'Launch cash cost % of revenue', '%', 'p', d='={cogs_launch_d}/{rev_launch_d}', agg=None),
        'Neutron: flights x price, less own use', Row('rev_neutron_d', 'Neutron revenue', d='={nt_n}*(1-{nt_own})*{nt_p}', agg=None), Row('cogs_neutron_d', 'Neutron cash cost (own-use flights are charged to Iridium capex)', d='={nt_n}*(1-{nt_own})*{nt_v}+{nt_f}', agg=None),
        'Space Systems: backlog conversion', Row('bk_o', 'Opening backlog', d='={bk_c<}', d0='={s.bk0}', agg=None), Row('rev_space_d', 'Space Systems revenue', d='={bk_o}*{sp_conv}+{sp_book}*{sp_turn}', ab='seg_space', agg=None), Row('bk_c', 'Closing backlog', d='={bk_o}+{sp_book}-{rev_space_d}', agg=None), Row('btb', 'Book-to-bill', 'x', 'n2', d='={sp_book}/{rev_space_d}', agg=None),
        'Iridium: subscribers x price, plus contracts', Row('ir_v', 'Voice and data', d='={ir_vs}*{ir_va}*12/1000', agg=None), Row('ir_i', 'IoT', d='={ir_is}*{ir_ia}*12/1000', agg=None), Row('ir_full', 'Iridium revenue, full-year rate', d='={ir_v}+{ir_i}+{ir_bb}+{ir_em}+{ir_ho}+{ir_eq}+{ir_en}+{ir_new}', agg=None), Row('rev_iridium_d', 'Iridium revenue while owned', d='={ir_full}*{ir_yf}', agg=None),
        Row('cogs_ir_d', 'Iridium cash cost of revenue', d='=({ir_c}+{s.ir_eqc}*{ir_eq}+{s.ir_enc}*{ir_en}+{s.ir_nwc}*{ir_new})*{ir_yf}', agg=None), Row('ci_p', 'Iridium cash cost % of revenue', '%', 'p', d='={cogs_ir_d}/{rev_iridium_d}', agg=None), Row('ir_s_d', 'Iridium R&D and overhead while owned', d='={ir_s}*{ir_yf}', agg=None), Row('ir_eb', 'Iridium EBITDA before stock comp', d='={rev_iridium_d}-{cogs_ir_d}-{ir_s_d}', agg=None),
        'Capex', Row('capex_core_d', 'Capex: Rocket Lab', d='={cx_p}*({rev_launch_d}+{rev_neutron_d}+{rev_space_d})+{cx_n}', agg=None)]
    scal += [c('ir_eqc', 'Cost of Iridium equipment as % of equipment sales', '%', 'p', .6, 'About 40% gross margin; not split out in filings'), c('ir_enc', 'Cost of Iridium engineering as % of its revenue', '%', 'p', .9, 'Cost-plus government work'), c('ir_nwc', 'Cost of new services as % of revenue', '%', 'p', .4, 'Network cost already counted; this is ground, devices and support'), c('deal_frac', 'Share of closing quarter that Iridium debt is outstanding', '%', 'p', round(15/92, 3), 'Closed 17 December', CLOSE)]
    costs = [('launch', 'Launch', 'cogs', 'launch', 'lc_p', None), ('neutron', 'Neutron', 'cogs', None, None, 'cogs_neutron_d'), ('space', 'Space Systems', 'cogs', 'space', 'sp_c', None), ('iridium', 'Iridium', 'cogs', 'iridium', 'ci_p', None), ('rd', 'R&D', 'rnd', None, None, 'rd'), ('sg', 'SG&A', 'sga', None, None, 'sg'), ('irs', 'Iridium R&D and overhead', 'sga', None, None, 'ir_s_d'), ('one', 'One-off deal costs', 'other', None, None, 'oneoff')]
    e = lambda y: float(est[y]['rev_avg']); xi = lambda y: f'{{rev_launch@fy{y}}}+{{rev_neutron@fy{y}}}+{{rev_space@fy{y}}}'
    FM = 'FMP financial-estimates, 2026-12-24 (analyst averages; appear to exclude Iridium)'
    ttm_gp = sum(H['Q'][x]['rev']-H['Q'][x]['cogs'] for x in sorted(H['Q'])[-4:])
    return dict(ticker='RKLB', name='Rocket Lab', cur='USD', gaap='US GAAP', ppy=4, stub=1, last_actual='2026-09-30', price=round(price, 2), price_date=date, price_src='StockAnalysis daily history, shared/data/raw/px_RKLB.json',
        fy_label=lambda d: f'FY{d:%y}', segments=[('launch', 'Electron and HASTE launches'), ('neutron', 'Neutron launches'), ('space', 'Space Systems'), ('iridium', 'Iridium')], hist=H, sources=src,
        ppe_classes=[('core', 'Rocket Lab assets', 'declining'), ('sat', 'Iridium network', 'straight')], debt=[('tl', 'Iridium term loan (2030)'), ('air', 'Aireon term loan (2028)'), ('sell', 'Aireon seller loan (2027)'), ('rev', 'Revolver'), ('old', 'Legacy debt and small convert')],
        globals=[('open_ppe_core', 'Opening PP&E: Rocket Lab', '$m', q['ppe'], 'm', 'Balance sheet 30 Sep 2026', S10Q), ('open_ppe_sat', 'Opening PP&E: Iridium', '$m', 0, 'm', 'Enters on closing', S10Q), *[(f'open_debt_{k}', f'Opening debt: {n}', '$m', v, 'm', w, S10Q) for k, n, v, w in [('tl', 'term loan', 0, 'Enters on closing'), ('air', 'Aireon loan', 0, 'Enters on closing'), ('sell', 'seller loan', 0, 'Enters on closing'), ('rev', 'revolver', 0, 'Enters on closing'), ('old', 'legacy', q['debt'], 'Balance sheet 30 Sep 2026')]],
            *[(f'pf_q{i+1}', f'Iridium revenue before ownership, {n}', '$m', v, 'm', 'Pro forma base for ratios and EV / sales', 'Iridium releases, see facts_iridium.csv') for i, (n, v) in enumerate([('Q4 25', 212.941), ('Q1 26', 219.057), ('Q2 26', 225.237), ('Q3 26', 245.733)])], ('cv_carry', 'Converts carried in reported debt (1 = yes)', '#', 1, 'i', 'The 1.3 convert sits in reported debt', S10Q)],
        scalars=scal, series=ser, qinputs=qin, driver_rows=rows, costs=costs,
        shares=dict(basic=[('Common shares, 4 Nov 2026 (cover page)', 632.020915, '2026-11-04', S10Q), ('Shares pledged under prepaid forward sale (outstanding under GAAP)', 7.4512, '2026-09-30', S10Q), ('Series A preferred held by the chief executive\'s trust, converts 1 for 1', 40.95125, '2026-09-30', S10Q)], deal=42.463392, deal_src='0.4000 x 106,158,479 Iridium shares; '+CLOSE,
            options=[('Rocket Lab options (estimate at 30 Sep)', 3.079, 1.10, S10Q+' (year-end count less exercises)'), ('Rocket Lab unvested stock units (estimate at 30 Sep)', 8.091, 0, S10Q), ('Iridium stock units assumed (maximum registered)', 2.857, 0, 'Form S-8, see data/research.md')], converts=[('Remaining 2029 convertible notes', 1.31, 5.13, S10Q)],
            notes=['Many data sites show only the 632m common shares and miss the 41m preferred, the pledged shares and the 42m Iridium shares: they understate market value by about 14%.', 'Up to 168 more cash may come from the prepaid forward if the price is above its 63.61 floor; not counted.']),
        case_story={'Bear': 'Neutron first flies in 2028, fails, and is stopped in 2030. Satellite awards slow. Iridium loses voice users and a quarter of its government contract while a smaller replacement network still has to be paid for.',
            'Base': 'Neutron reaches orbit in 2027-28, about a year behind plan, and flies 13 times in 2031. Satellite backlog keeps growing. Iridium grows about 3% a year and its network is replaced for a quarter less than its own plan implied.',
            'Bull': 'Neutron works first time in 2027 with reuse by 2029 and 24 flights in 2031. Rocket Lab wins a large military satellite prime role and turns Iridium spectrum into new phone and government services.'},
        val_note='DCF and year-5 exit weighted equally (bear: year-5 exit and break-up value). Chosen because the company now has a profitable half (Iridium) but most value rests on years 5 to 15. Sum-of-parts tab is a cross-check.', verdict='Avoid at this price', custom_note='Break-up value at end FY30, discounted to today (used in Bear only)', custom_value=breakup, extra_tabs={'SumOfParts': sotp},
        reverse=dict(m0=-.08, m0_why='Pro forma trailing operating margin before one-off deal costs: Rocket Lab about -213, Iridium about +212 less 68 of new amortization', s2c=2.0, s2c_why='Revenue per dollar of new plant and working capital, in line with what the base case needs from FY26 to FY36 (about 2.1)', margins=[.15, .20, .25, .30, .35], verdict=[
            'Growth this fast for ten years is rare. SpaceX is the only launch company that has done something like it, helped by its own satellite internet network, which Rocket Lab does not have.',
            'The base case grows about 15% a year from FY27 to FY31 and about 12% a year to FY36, including Iridium, which hardly grows.',
            'Plausible only if Neutron flies often, at list price, AND Rocket Lab builds a large network business of its own. The first is uncertain, the second is not announced.']),
        peers=market.peers(['FLY', 'RDW', 'YSS', 'VOYG', 'KRMN', 'KTOS', 'BKSY', 'VSAT', 'GSAT', 'LMT', 'SPCX']), comp_gp=round(ttm_gp+616, 0), comp_ebitda=round(-172+507-20, 0), comp_src='Pro forma: Rocket Lab gross profit 319 plus Iridium about 616 (rebuilt); EBITDA after stock comp about -172 plus Iridium 506.7 less stock comp',
        guidance=[('Revenue excluding Iridium', 'Q4 FY26', 270, 290, None, '{rev_launch@fq0}+{rev_space@fq0}', 'm', 'Eight flights plus Space Systems a little below Q3. Company has beaten its midpoint in seven of the last seven quarters', FACT['rklb_g_Q4_2026_rev_low']['source_url']),
            ('Revenue excluding Iridium', 'FY26', None, None, e(2026), xi(0), 'm', 'In line', FM), ('Revenue excluding Iridium', 'FY27', None, None, e(2027), xi(1), 'm', 'Contracted backlog due within 12 months is 1,176, so most of this is already booked', FM), ('Revenue excluding Iridium', 'FY28', None, None, e(2028), xi(2), 'm', 'I have Neutron flying twice for revenue; consensus appears to assume a faster start', FM), ('Revenue excluding Iridium', 'FY29', None, None, e(2029), xi(3), 'm', 'As above, one-year-later Neutron', FM), ('Revenue excluding Iridium', 'FY30', None, None, e(2030), xi(4), 'm', 'Only four analysts go this far', FM),
            ('EBITDA before stock comp, excluding Iridium', 'FY27', None, None, float(est[2027]['ebitda_avg']), '{ebitda_adj@fy1}-{ir_eb@fy1}', 'm', 'I assume Neutron development spending continues through 2027; consensus source is a modelled series, treat with caution', FM), ('EBITDA before stock comp, excluding Iridium', 'FY30', None, None, float(est[2030]['ebitda_avg']), '{ebitda_adj@fy4}-{ir_eb@fy4}', 'm', 'Biggest gap with the market. Consensus needs margins near the company long-term target by 2030; I have Neutron one year later, still at a low flight rate, with fixed costs already in place', FM),
            ('Iridium revenue', 'FY27', None, None, 1039, '{rev_iridium@fy1}', 'm', 'Comparison is the merger-proxy plan, not consensus. Its growth is double what Iridium has delivered', PROXY), ('Iridium EBITDA before stock comp', 'FY27', None, None, 577, '{ir_eb@fy1}', 'm', 'Closer to the Q3 26 run rate of 542 a year', PROXY)],
        unit_econ=[('Launch cash gross margin', 'p', '1-{lc_p}'), ('Launch cash cost per flight ($m)', 'n2', '{cogs_launch_d}/{el_n}'), ('Neutron cash gross margin', 'p', 'IF({rev_neutron_d}>0,1-{cogs_neutron_d}/{rev_neutron_d},0)'), ('Space Systems cash gross margin', 'p', '1-{sp_c}'), ('Space Systems backlog, year end', 'm0', '{bk_c}'), ('Space Systems book-to-bill', 'n2', '{btb}'), ('Iridium EBITDA margin', 'p', '{ir_eb}/{rev_iridium_d}')],
        hist_kpis=[('k_l', 'Electron and HASTE launches', 'i'), ('k_lgm', 'Launch segment gross margin (GAAP)', 'p'), ('k_sgm', 'Space Systems segment gross margin (GAAP)', 'p'), ('k_bk', 'Total backlog (remaining performance obligations)', 'm')],
        summary_notes=['Iridium closed on 17 December 2026. No combined accounts exist yet: closing balances use Iridium\'s 30 September figures and preliminary purchase accounting.'])
