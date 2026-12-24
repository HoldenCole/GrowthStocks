"""Caris Life Sciences (CAI) model configuration. All money in US$ millions, cases and tests in thousands. Sources: data/research.md, data/processed/facts.csv, SEC XBRL"""
import csv, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'shared/scripts'))
from modelkit import Row, CASES, L, F
from std import standard
import market
P = Path(__file__).parent/'data/processed'; RAWC = Path(__file__).parent/'data/raw'
FACT = {r['id']: r for r in csv.DictReader(open(P/'facts.csv'))}
fv = lambda k: float(FACT[k]['value'])
SEC = 'https://www.sec.gov/Archives/edgar/data/2019410/'
S10Q = SEC+'000201941026000069/0002019410-26-000069.txt'
S10K = SEC+'000201941026000016/cai-20251231.htm'
PROS = SEC+'000110465925060762/tm2415719-25_424b4.htm'
CALL = 'Q3 2026 call (secondary transcript) https://stockanalysis.com/stocks/cai/transcripts/725315-q3-2026/'
RATE = 'Preliminary 2027 rates (secondary) https://www.discoveriesinhealthpolicy.com/2026/09/cms-posts-pama-lab-fee-schedule-for.html'
EXTEND = 'https://www.discoveriesinhealthpolicy.com/2026/12/congressional-health-extendeers-maybe.html (secondary)'
DOJ = 'Precedents in data/research.md: Caris 2022 2.9, Genomic Health 32.5, LabCorp 0.39'
GRAIL = 'https://medcitynews.com/2026/12/grail-galleri-multi-cancer-detection-screening-fda-approval-liquid-biopsy-gral/'
MCED = 'https://www.fightcancer.org/sites/default/files/mced_factsheet_119th_congress_final.pdf (bill summary; enacted text not checked)'
CENSUS = 'https://www2.census.gov/programs-surveys/popest/datasets/2020-2024/national/asrh/nc-est2024-agesex-res.csv'
JUDG = 'Judgment'
QS = {'2024-09-30': 'Q3_2024', '2024-12-31': 'Q4_2024', '2025-03-31': 'Q1_2025', '2025-06-30': 'Q2_2025', '2025-09-30': 'Q3_2025', '2025-12-31': 'Q4_2025', '2026-03-31': 'Q1_2026', '2026-06-30': 'Q2_2026', '2026-09-30': 'Q3_2026'}
YS = {'2023-12-31': 'FY2023', '2024-12-31': 'FY2024', '2025-12-31': 'FY2025'}
# Blood cases (thousands) and underlying price. Q3 26 cases: 20.5% of 61,500. Q2 and Q3 26 prices are my estimates between 2,421 (Q1) and the 2,400-2,500 the CFO gave for 2026
BLOOD = {'Q2_2025': (7.146, 1900), 'Q3_2025': (7.537, 2377), 'Q4_2025': (8.55, 2500), 'Q1_2026': (9.2, 2421), 'Q2_2026': (10.7, 2430), 'Q3_2026': (12.6, 2450)}

def history():
    seg = {'A': {}, 'Q': {}}; kp = {'A': {}, 'Q': {}}
    for e, q in QS.items():
        mps, ph = fv('mps_'+q), fv('ph_'+q); old = fv('prior_period_'+q) if 'prior_period_'+q in FACT else None; n = fv('cases_total_'+q)/1e3
        o = {'seg_pharma': ph, 'seg_new': 0.0, 'seg_older': old}
        if q in BLOOD: b = BLOOD[q][0]*BLOOD[q][1]/1e3; o.update(seg_blood=b, seg_tissue=mps-old-b)
        seg['Q'][e] = o
        kp['Q'][e] = {'k_n': n, 'k_b': BLOOD[q][0] if q in BLOOD else fv('cases_blood_'+q)/1e3 if 'cases_blood_'+q in FACT else None, 'k_old': old, 'k_p': (mps-old)/n*1e3 if old is not None else None, 'k_pr': mps/n*1e3, 'k_c': fv('cm_'+q)/n*1e3, 'k_ae': fv('adj_ebitda_'+q)}
    for e, y in YS.items():
        o = {'seg_pharma': fv('ph_'+y), 'seg_new': 0.0, 'seg_older': fv('prior_year_adj_'+y)}
        if y == 'FY2025': b = 29.0*2.5; o.update(seg_blood=b, seg_tissue=fv('mps_'+y)-o['seg_older']-b)
        seg['A'][e] = o; kp['A'][e] = {'k_old': o['seg_older'], 'k_ae': fv('adj_ebitda_'+y)}
        if y == 'FY2025': kp['A'][e].update(k_n=199.3, k_b=29.0, k_p=(fv('mps_'+y)-o['seg_older'])/199.3*1e3, k_pr=fv('mps_'+y)/199.3*1e3)
    H, src = standard('CAI', seg=seg, kpis=kp)
    G = json.load(open(market.RAW/'facts_CAI.json'))['facts']['us-gaap']
    def pt(tag, e): return next((r['val']/1e6 for u in G.get(tag, {}).get('units', {}).values() for r in u if r['end'] == e and 'start' not in r), None)
    TOT = 'CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalentsIncludingDisposalGroupAndDiscontinuedOperations'
    for fr in H:
        for e, o in H[fr].items():
            if e < '2023-12-31': continue
            # XBRL has no single cost-of-revenue tag: the two reported cost lines land in 'other'. Move them
            o['cogs'] = o['other_opex']; o['other_opex'] = 0.0
            if o.get('assets_rep') is None: continue
            tot, sec, sup, pre, nc = pt(TOT, e), pt('MarketableSecuritiesCurrent', e), pt('Supplies', e), pt('PrepaidExpenseAndOtherAssetsCurrent', e), pt('OtherAssetsNoncurrent', e)
            cur = pt('AssetsCurrent', e); o['cash'] = tot+sec; o['inv'] = sup; o['oca'] = pre
            o['onca'] = nc-(tot+sec+o['ar']+sup+pre-cur)     # non-current restricted cash is shown inside cash
            clc = pt('ContractWithCustomerLiabilityCurrent', e); o['ap'] = o['ap']-clc; o['ocl'] = 0.0  # accrued liabilities as reported include contract liabilities
    # IPO money and staff exercises out of 'other financing'
    for fr, e, v in (('A', '2025-12-31', 528.46+7.64), ('Q', '2025-06-30', 528.46+2.62-1.43), ('Q', '2025-03-31', 1.43), ('Q', '2025-09-30', 1.15), ('Q', '2025-12-31', 3.87), ('Q', '2026-03-31', .92), ('Q', '2026-06-30', .74+2.94), ('Q', '2026-09-30', 24.39), ('A', '2024-12-31', 1.53)):
        o = H[fr][e]; o['equity_iss'] = v; o['cff_oth'] -= v
    H['A'] = {e: v for e, v in H['A'].items() if e in YS}; H['Q'] = {e: v for e, v in H['Q'].items() if e in QS}
    src = [s for s in src if (s[1] == 'A' and s[2] in YS) or (s[1] == 'Q' and s[2] in QS)]
    for k, r in FACT.items(): src.append((r['description'], '', r['period_or_asof'], r['value']+' '+r['unit'], r['id'], r['type'], r['source_url'], '2026-12-24'))
    return H, src

# ------------------------------------------------------------------ extra tabs
def bridge(m, ws):
    m.title('Bridge', 'From headline EBITDA to what the business earns today', 'Adjusted EBITDA as the company reports it, less payments for tests done in earlier quarters, less stock compensation, less capital spending. Older payments use the company\'s quarterly figures (Q4 2025 is "about 90" from the call).')
    es = sorted(m.H['Q']['cols'])[-4:]; m.head(ws, 4, ['US$ millions', *[m.ql(__import__('datetime').date.fromisoformat(e)) for e in es], 'Last four quarters', 'What it means']); r = 4; R = {}
    def row(k, lab, f, why='', fmt='m', bold=False, tot='sum'):
        nonlocal r; r += 1; R[k] = r; m.put(ws, r, 1, lab, bold=bold)
        for j, e in enumerate(es): m.put(ws, r, 2+j, '='+f(e, L(2+j)), fmt, bold=bold)
        m.put(ws, r, 6, f'=SUM(B{r}:E{r})' if tot == 'sum' else '='+f(None, 'F'), fmt, bold=bold); m.put(ws, r, 7, why)
    h = lambda k: (lambda e, c: m.h('Q', k, e))
    row('ae', 'Adjusted EBITDA, as reported', h('k_ae'), 'The headline figure. It leaves out stock compensation', bold=True)
    row('old', 'Less: payments for tests done in earlier quarters', lambda e, c: '-'+m.h('Q', 'k_old', e), 'Real cash, but it does not repeat once accruals catch up')
    row('e1', 'EBITDA on this quarter\'s own tests', lambda e, c: f"{c}{R['ae']}+{c}{R['old']}", bold=True)
    row('sbc', 'Less: stock compensation', lambda e, c: '-'+m.h('Q', 'sbc', e), 'Paid in shares, so owners pay it through dilution')
    row('e2', 'EBITDA after stock compensation', lambda e, c: f"{c}{R['e1']}+{c}{R['sbc']}", 'Close to zero over the year, but better in each of the last two quarters', bold=True)
    row('cx', 'Less: capital spending', lambda e, c: '-'+m.h('Q', 'capex', e)); row('e3', 'Left after capital spending', lambda e, c: f"{c}{R['e2']}+{c}{R['cx']}", 'Before interest of about 9 a quarter on the loan', bold=True)
    r += 1; m.sec(ws, r+1, 'The same for the forecast (base case)', 7); r += 2; m.head(ws, r, ['US$ millions', *m.fyl[1:6], '']); f0 = r
    for lab, g, b in [('EBITDA before stock comp', lambda y: m.ref('Base', 'ebitda_adj', 'fy', y), True), ('Less: payments for older tests', lambda y: '-'+m.ref('Base', 'rev_older', 'fy', y), False), ('Less: stock compensation', lambda y: '-'+m.ref('Base', 'sbc', 'fy', y), False)]:
        r += 1; m.put(ws, r, 1, lab, bold=b)
        for y in range(1, 6): m.put(ws, r, 1+y, '='+g(y), 'm', bold=b)
    r += 1; m.put(ws, r, 1, 'EBITDA on own tests, after stock comp', bold=True)
    for y in range(1, 6): m.put(ws, r, 1+y, f'=SUM({L(1+y)}{f0+1}:{L(1+y)}{r-1})', 'm', bold=True)
    m.brR = R; ws.column_dimensions['A'].width = 52; ws.column_dimensions['G'].width = 90
    for c in 'BCDEF': ws.column_dimensions[c].width = 15

def pricecheck(m, ws):
    m.title('PriceCheck', 'How fast is the price per test really rising?', 'The company says 19% in a year. That compares two accrual estimates. Following the same tests over time gives a much smaller number.')
    h = lambda k, e: m.h('Q', k, e); r = 4; m.head(ws, r, ['Way of measuring', 'Earlier', 'Later', 'Change', 'Comment'])
    def ln(lab, a, b, why, src=''): 
        nonlocal r; r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 2, a, 'n0', None if isinstance(a, str) else '0000FF'); m.put(ws, r, 3, b, 'n0', None if isinstance(b, str) else '0000FF'); m.put(ws, r, 4, f'=C{r}/B{r}-1', 'p', bold=True); m.put(ws, r, 5, why+(' '+src if src else ''))
    ln('Company method: Q3 2025 to Q3 2026, older payments removed', '='+h('k_p', '2025-09-30'), '='+h('k_p', '2026-09-30'), 'Q3 2025 was booked too low. Payments that came in later for those tests sit in the older-payments line, not in the 2025 price'); 
    ln('Tests done in 2025, as first booked, against tests done in 9M 2026', '=(766.719-33.6)/199.3*1000', '=(725.761-46.1)/173.5*1000', 'Top of the honest range: gives 2025 tests no credit for later payments', S10K+' R39; '+S10Q)
    ln('Tests done in 2025, with all later payments added, against 9M 2026', '=(766.719-33.6+46.1)/199.3*1000', '=(725.761-46.1)/173.5*1000', 'Bottom of the range: assumes all 46.1 collected in 2026 was for 2025 tests, and gives 2026 tests no later payments')
    ln('Since accruals were raised: Q4 2025 to Q3 2026 (three quarters)', '='+h('k_p', '2025-12-31'), '='+h('k_p', '2026-09-30'), 'Accrual rates were raised in Q4 2025, so this step is cleaner. Part is mix: more tissue tests now run as MI Cancer Seek, paid at 8,455 by Medicare, and that share is already about 75%')
    r += 2; m.sec(ws, r, 'My decision', 5)
    for t in ['I read the true rise over the last year as about 4%, the middle of the 0% to 7% range, not 19%. Looking forward I use about 2% on tissue over the Q4 2026 level in 2027, 1.5% in 2028, then flat.',
              'Blood gets a separate step for the 5,250 Medicare rate. In the base case about 40% of the full rise is realised in 2027 and about 60% in 2028.',
              'Payments for older tests keep their own line and fade out by 2031. They never enter the price or the growth rate.']: r += 1; m.put(ws, r, 1, t)
    r += 2; m.sec(ws, r, 'What the 5,250 blood rate could be worth a year at the Q3 2026 test volume', 5); r += 1
    m.put(ws, r, 1, 'Blood cases a year at the Q3 rate (thousands)'); m.put(ws, r, 2, 12.6*4, 'm', '0000FF'); a = r; r += 1; m.put(ws, r, 1, 'Price now'); m.put(ws, r, 2, 2450, 'n0', '0000FF'); r += 1; m.put(ws, r, 1, 'Rate change, 5,250 against 3,649.48'); m.put(ws, r, 2, '=5250/3649.48-1', 'p'); r += 1
    m.put(ws, r, 1, 'If every payer follows ($m a year)', bold=True); m.put(ws, r, 2, f'=B{a}*B{a+1}/1000*B{a+2}', 'm', bold=True); r += 1; m.put(ws, r, 1, 'If only Medicare pays it ($m a year)', bold=True); m.put(ws, r, 2, f'=B{r-1}*0.369', 'm', bold=True); m.put(ws, r, 5, 'Medicare was 36.9% of test revenue in Q3 2026. The share for blood alone is not disclosed. The rate is preliminary: I could not find a final 2027 list')
    r += 2; m.head(ws, r, ['Price per case in the model', *m.fyl[1:5]]); 
    for n in CASES:
        for lab, k in (('tissue', 'ts_p'), ('blood', 'bl_p')):
            r += 1; m.put(ws, r, 1, f'{n}: {lab}')
            for y in range(1, 5): m.put(ws, r, 1+y, '='+m.ref(n, k, 'fy', y), 'n0')
    ws.column_dimensions['A'].width = 74; ws.column_dimensions['E'].width = 100
    for c in 'BCD': ws.column_dimensions[c].width = 14

def sotp(m, ws):
    m.title('SumOfParts', 'What would the pieces fetch at peer multiples?', 'Base-case FY27 revenue times sales multiples, plus net cash. Cross-check only: weight in value is zero.')
    m.head(ws, 4, ['Business', 'Base-case revenue FY27', 'EV / sales low', 'EV / sales middle', 'EV / sales high', 'Value low', 'Value middle', 'Value high', 'Why this multiple'])
    rows = [('Tissue tests', ('tissue',), 1.5, 3, 5, 'Myriad 0.8x, Castle 2.2x, Quest 3.0x, NeoGenomics 3.4x, Veracyte 4.3x trailing sales'), ('Blood tests for treatment choice', ('blood',), 3, 6, 10, 'Growing 50% or more. Tempus 8.5x, Guardant 19x; Abbott paid about 7.1x sales for Exact Sciences'),
            ('Pharma services and data', ('pharma',), 2, 5, 8.5, 'Tempus 8.5x with eight times the data revenue'), ('New blood tests', ('new',), 0, 5, 15, 'Natera 15x, GRAIL 19x, but Caris has almost no sales here'), ('Payments for older tests', ('older',), 0, .5, 1, 'Fades away: worth at most what is collected')]
    r = 4
    for lab, ks, a, b, c, why in rows:
        r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 2, '='+'+'.join(m.ref('Base', 'rev_'+k, 'fy', 1) for k in ks), 'm0')
        for j, v in enumerate((a, b, c)): m.put(ws, r, 3+j, v, 'x', '0000FF'); m.put(ws, r, 6+j, f'={L(3+j)}{r}*$B{r}', 'm0')
        m.put(ws, r, 9, why)
    r += 1; m.put(ws, r, 1, 'Net cash and other claims')
    for j in range(3): m.put(ws, r, 6+j, f"={m.val('Base','cash0')}+{m.val('Base','debt0')}+{m.val('Base','oth')}", 'm0')
    r += 1; m.put(ws, r, 1, 'Total', bold=True)
    for j in range(3): m.put(ws, r, 6+j, f'=SUM({L(6+j)}5:{L(6+j)}{r-1})', 'm0', bold=True)
    r += 1; m.put(ws, r, 1, 'Per share', bold=True)
    for j in range(3): m.put(ws, r, 6+j, f"={L(6+j)}{r-1}/{m.named['sh_fd']}", 'px', bold=True)
    r += 1; m.put(ws, r, 1, 'Against price')
    for j in range(3): m.put(ws, r, 6+j, f"={L(6+j)}{r-1}/{m.G['price']}-1", 'p')
    ws.column_dimensions['A'].width = 40; ws.column_dimensions['I'].width = 90
    for c in 'BCDEFGH': ws.column_dimensions[c].width = 15

def peer_rows(ts):
    nm = {'DGX': 'Quest Diagnostics', 'LH': 'Labcorp', 'GRAL': 'GRAIL', 'MYGN': 'Myriad Genetics', 'NEO': 'NeoGenomics', 'VCYT': 'Veracyte', 'CSTL': 'Castle Biosciences'}; out = []
    for t in ts:
        f = RAWC/f'stats_{t}.html'; s = market.stats(t, f); g = re.search(r'Revenue \(ttm\) [\d.,]+[BMT] ([+-][\d.,]+)%', market.text(RAWC/f'overview_{t}.html'))
        out.append((nm[t], t, s['ev'], s['rev'], s['gp'], s['ebitda'], float(g[1])/100 if g else None, f'StockAnalysis statistics page, companies/CAI/data/raw/stats_{t}.html'))
    return out

def config():
    H, src = history(); q = H['Q']['2026-09-30']; date, price = market.close('CAI'); est = {int(r['year']): r for r in csv.DictReader(l for l in open(RAWC/'fmp_estimates.csv') if not l.startswith('#'))}
    B = lambda be, ba, bu: {'Bear': be, 'Base': ba, 'Bull': bu}; ser = []
    def s(k, lab, u, f, v, why, source=JUDG, *seed): ser.append((k, lab, u, f, v, why, source, *seed))
    # ---- tests that choose treatment
    s('ts_n', 'Tissue cases (MI Profile)', 'k', 'm', B([50.3, 202, 208, 212, 213, 213, 213, 213, 213, 213, 213], [51.2, 214, 234, 252, 268, 283, 296, 308, 319, 329, 338], [51.5, 220, 247, 273, 297, 319, 339, 357, 373, 388, 402]),
      ['The data theft claim proves true and some hospitals leave. Tempus and Foundation take new accounts. Growth stops near 213', 'Tissue grew 13% in Q3 26 on 25% more sales staff since Q1. Growth fades from 11% to 3% as the market fills: management says about 35% of it is served today', 'New sales staff pay off and Caris stops losing share'], CALL+'; '+S10Q, 170.3)
    s('ts_p', 'Tissue price per case, without older payments', '$', 'n0', B([4400, 4400, 4380, 4100, 3650, 3350, 3200, 3100, 3050, 3050, 3050], [4440, 4520, 4590, 4600, 4600, 4600, 4600, 4600, 4600, 4600, 4600], [4460, 4630, 4770, 4870, 4940, 5000, 5050, 5090, 5130, 5170, 5200]),
      ['Medicare or commercial payers bring the 8,455 rate towards the 5,000 paid for the next best tests. A 41% cut on the Medicare share alone takes about 15% off the average; if others follow it is about 30%. Price ends 31% lower', 'Q3 26 was about 4,390 by my split and rose with mix. I add 2% and 1.5%, then hold it flat: some extra payment coverage, offset by rate pressure from 2028 on', 'Coverage widens to 264m people and more claims get paid'], 'PriceCheck tab; '+CALL+'; '+EXTEND, 3879)
    s('ts_c', 'Tissue cash cost per case', '$', 'n0', B([1270, 1275, 1280, 1280, 1280, 1280, 1280, 1280, 1280, 1280, 1280], [1250, 1240, 1220, 1200, 1180, 1160, 1140, 1125, 1110, 1095, 1080], [1250, 1225, 1190, 1155, 1120, 1085, 1055, 1030, 1005, 980, 960]),
      ['No savings without volume', 'Company cost per case was 1,450 in Q3 26, or about 1,380 before depreciation and stock comp. The split between tissue and blood is my estimate. The guide for a 66% gross margin in Q4 without older payments points to a little less, so I start at 1,250. Cheaper sequencing gives about 1.5% a year. So far cost has gone up, not down', 'Faster fall in sequencing cost'], S10Q)
    s('bl_n', 'Blood cases for treatment choice (Caris Assure)', 'k', 'm', B([13.4, 58, 69, 77, 83, 88, 92, 95, 97, 99, 100], [13.8, 67, 89, 111, 132, 152, 171, 188, 204, 219, 232], [14.0, 72, 102, 135, 168, 200, 231, 259, 285, 308, 328]),
      ['Guardant and Tempus win the blood market. Guardant already runs about ten times the volume', 'Up 67% in Q3 26 from a small base. Growth fades from 45% to 6%. Year ten is about half of what Guardant does today', 'Broad genome test wins share after FDA approval; year ten is still below Guardant today'], CALL+'; '+FACT['peer_gh_tests']['source_url'], 29.0)
    s('bl_p', 'Blood price per case, without older payments', '$', 'n0', B([2450, 2600, 2650, 2550, 2400, 2300, 2250, 2200, 2200, 2200, 2200], [2490, 2920, 3130, 3230, 3270, 3300, 3300, 3300, 3300, 3300, 3300], [2510, 3100, 3420, 3600, 3720, 3800, 3850, 3900, 3940, 3980, 4020]),
      ['The 5,250 rate is not made final, or commercial payers do not follow. Then rivals cut prices', 'Medicare pays 5,250 from January 2027 (3,649 now). Full pass-through would give about 3,580; I reach 59% of that step in 2028 because commercial contracts reset slowly', 'All payers follow and FDA approval opens a higher price class'], RATE, 2500)
    s('bl_c', 'Blood cash cost per case', '$', 'n0', B([1810, 1790, 1760, 1730, 1700, 1680, 1660, 1640, 1620, 1600, 1600], [1810, 1760, 1690, 1620, 1550, 1490, 1430, 1380, 1340, 1300, 1270], [1810, 1730, 1630, 1530, 1440, 1360, 1290, 1230, 1180, 1140, 1100]),
      'Not disclosed. Blood is read more deeply than tissue, and company cost per case rose as blood grew. 1,810 is what makes the two tests add up to the reported average if tissue is 1,270', S10Q)
    s('older', 'Payments received for older tests', '$m', 'm', B([5, 15, 5]+[0]*8, [6, 30, 20, 12, 6]+[0]*6, [10, 45, 35, 25, 15, 8]+[0]*5),
      ['Accruals have caught up. An error in the other direction is possible: 2023 was negative', '141 in the last four quarters, 51 in the first nine months of 2026. Company guides to none in Q4. Natera still books 32 a quarter, so some should continue. Fades to zero by FY31', 'Collections keep beating accruals'], S10Q, 33.6)
    # ---- pharma and data
    s('pharma', 'Pharma services and data', '$m', 'm', B([18, 42, 44, 46, 48, 50, 50, 50, 50, 50, 50], [24, 58, 70, 84, 99, 115, 131, 147, 163, 178, 192], [24, 72, 100, 135, 173, 213, 255, 297, 340, 380, 418]),
      ['Drug firms prefer Tempus; signed work left to recognise is only 10.8', 'Lumpy: 5 to 35 a quarter. Q4 guide is 20 to 30. A lab of this data size should sell more, but nine-month revenue fell. I take the middle of the guide, near 58 for 2027, and grow it to 8% a year by year ten', 'One or two large data deals like the Tempus ones'], CALL+'; '+S10Q, 45.3)
    s('pharma_c', 'Cash cost of pharma work', '%', 'p', B([.30]*11, [.30, .29, .28, .27, .26, .25, .25, .25, .25, .25, .25], [.29, .27, .25, .23, .21, .20, .20, .20, .20, .20, .20]), '31% in Q3 26, 26% in Q4 25. Data sales cost little', S10Q)
    # ---- new blood tests
    s('cf_n', 'Relapse tests (Caris Confirm)', 'k', 'm', B([0, 1, 4, 8, 10, 10, 10, 10, 10, 10, 10], [0, 3, 12, 28, 50, 75, 100, 125, 150, 172, 190], [0, 5, 23, 57, 104, 160, 220, 280, 340, 396, 448]),
      ['Launches late into a market Natera owns', 'Launch planned for December 2026; I found no launch notice. Year ten is about 15% of what Natera runs today (about 316,000 clinical tests a quarter)', 'Whole-genome method proves more sensitive and treatment-choice customers add it to their order'], CALL+'; Natera Q3 26 call (secondary)')
    s('cf_p', 'Price realised per relapse test', '$', 'n0', B([0, 100, 300, 500, 600, 700, 700, 700, 700, 700, 700], [0, 200, 550, 800, 900, 950, 1000, 1030, 1050, 1070, 1090], [0, 300, 800, 1000, 1100, 1150, 1180, 1200, 1220, 1230, 1240]), 'Unpaid until Medicare covers it, 2027 at the earliest. Natera realises about 1,290', FACT['peer_nt_asp']['source_url'])
    s('cf_c', 'Cash cost per relapse test', '$', 'n0', B([1000, 1000, 950, 900, 850, 800, 800, 800, 800, 800, 800], [1000, 950, 850, 750, 680, 620, 580, 550, 520, 500, 480], [1000, 900, 780, 680, 600, 540, 500, 470, 440, 420, 400]), 'No disclosure. Weak evidence')
    s('dt_n', 'Cancer screening tests (Caris Detect, including the AFFECTai study)', 'k', 'm', B([.3, 2, 4, 5, 5, 5, 5, 5, 5, 5, 5], [.5, 6, 15, 26, 38, 50, 62, 74, 86, 98, 110], [1, 13, 38, 78, 132, 200, 280, 368, 460, 552, 640]),
      ['Trial in early 2027 disappoints; people do not pay 999 a year', 'GRAIL sells about 56,000 a quarter, now has FDA approval and cut its price to 799. Caris wants 1m study members; I assume about 6% of that by year six', 'Good trial results, FDA filing, and Medicare payment from about 2030'], GRAIL+'; '+FACT['aff_price']['source_url'])
    s('dt_p', 'Price realised per screening test', '$', 'n0', B([2500, 1200, 1000, 900, 800, 700, 700, 700, 700, 700, 700], [2500, 1300, 1050, 950, 880, 820, 770, 730, 700, 680, 660], [2500, 1300, 1050, 950, 850, 780, 720, 680, 650, 620, 600]), 'List price 3,500, study price 999. Medicare would pay what it pays for the stool DNA test, about 509, from 2028 and only for FDA-approved tests', MCED+'; '+FACT['detect_price']['source_url'])
    s('dt_c', 'Cash cost per screening test', '$', 'n0', B([2600, 1900, 1600, 1500, 1400, 1300, 1300, 1300, 1300, 1300, 1300], [2600, 1800, 1350, 1120, 970, 860, 770, 700, 650, 610, 580], [2600, 1700, 1200, 950, 790, 680, 590, 520, 470, 430, 400]), 'The CFO said margin is low at 3,500, so cost was near 3,000. The study is called cost neutral at 999, which needs a two-thirds cut', 'J.P. Morgan conference (secondary) https://stockanalysis.com/stocks/cai/transcripts/537486-44th-annual-j-p-morgan-healthcare-conference/')
    # ---- running costs
    s('sm', 'Selling and marketing (cash)', '$m', 'm', B([58, 240, 238, 225, 200, 182, 172, 168, 165, 165, 166], [58, 250, 286, 318, 346, 371, 394, 416, 437, 457, 476], [59, 262, 318, 376, 438, 503, 568, 633, 698, 762, 825]),
      ['Management starts cutting field staff in FY29, when prices fall, and keeps cutting for four years', '59.9 in Q3 26 with 4.5 of stock comp. Field staff went from 270 to 325 this year', 'Success costs money: more staff and advertising'], S10Q)
    s('ga', 'General and administrative (cash)', '$m', 'm', B([58, 238, 235, 222, 205, 190, 182, 178, 175, 175, 176], [58, 248, 276, 303, 328, 351, 372, 392, 411, 429, 446], [58, 253, 288, 323, 359, 396, 433, 470, 506, 541, 575]), ['Legal and security costs keep it high, then cuts', '69.3 in Q3 26 with 9.7 of stock comp and an estimated 2.5 of depreciation. Billing staff grow with cases', 'Grows with a larger company'], S10Q)
    s('rd', 'Research and development (cash)', '$m', 'm', B([30, 130, 122, 108, 92, 82, 75, 72, 70, 70, 70], [30, 140, 170, 202, 234, 262, 288, 312, 334, 354, 372], [30, 148, 190, 242, 302, 367, 433, 498, 562, 624, 685]), ['Early detection work is stopped', '33.8 in Q3 26 with 3.6 of stock comp. Relapse and screening trials need more', 'Large screening trial paid from own cash'], S10Q)
    s('oneoff', 'Legal settlement and data breach costs', '$m', 'm', B([4, 45, 60]+[0]*8, [2, 12, 18]+[0]*8, [1, 5, 4]+[0]*8),
      ['105 in all: 60 to the Justice Department, twice the largest similar case I found, and 45 for the data theft. 23andMe settled for about 47 over 6.9m people. No reserve is booked, and treble damages could make it far larger', '30 in all: about 15 for each. Placeholder: neither can be estimated from public facts', 'Claims fall away'], DOJ+'; https://qz.com/23andme-data-breach-settlement-approved-070826 (search excerpt)')
    s('sbc_pct', 'Stock compensation as % of revenue', '%', 'p', B([.068, .064, .060, .055, .053, .052, .050, .050, .050, .050, .050], [.067, .063, .059, .055, .052, .049, .047, .045, .043, .042, .041], [.066, .060, .053, .047, .043, .040, .037, .035, .034, .033, .032]), '6.7% in Q3 26, 8.6% in FY25 with the listing', S10Q)
    # ---- capital
    s('capex_core_p', 'Capex as % of revenue', '%', 'p', B([.036, .035, .028, .022, .020, .020, .020, .020, .020, .020, .020], [.036, .045, .042, .038, .036, .034, .033, .032, .032, .031, .031], [.036, .050, .048, .044, .042, .040, .038, .037, .036, .035, .035]), 'About 60 planned for 2026 after 49.9 in nine months. A growing test maker needs more labs and sequencers', CALL)
    s('dep_core_r', 'Depreciation rate', '%', 'p', [.25]*11, '6.6 in Q3 26 on about 102 of net plant is 26% a year', S10Q)
    s('amort_d', 'Amortization of intangibles', '$m a year', 'm', [0]*11, 'No intangibles on the balance sheet', S10Q)
    s('cash_yield', 'Interest earned on cash', '%', 'p', [.035, .036, .035, .034, .033, .033, .033, .033, .033, .033, .033], '6.3 in Q3 26 on about 780 is 3.2% a year; three-month Treasury 4.46%', S10Q+'; shared/data/raw/ust_curve.csv')
    s('px_index', 'Share price path used when shares are issued (multiple of today)', 'x', 'n2', B([1, .75, .5, .38, .33, .30, .29, .28, .27, .26, .25], [1, 1.03, 1.07, 1.11, 1.16, 1.2, 1.34, 1.49, 1.66, 1.85, 2.05], [1, 1.3, 1.7, 2.2, 2.8, 3.4, 3.8, 4.2, 4.6, 5.0, 5.4]), 'Only sets how many shares stock comp costs. Follows each case\'s own year-5 and year-10 prices', JUDG)
    for k, lab, v, why in [('ar', 'Receivables', [.13, .135, .135, .135, .135, .135, .135, .135, .135, .135, .135], '12.7% at Q3 26 with older payments in revenue; 13.8% at end 2025'), ('oca', 'Other current assets', [.027]*11, '2.7% at Q3 26'),
                           ('ap', 'Payables and accrued', [.130, .125, .125, .125, .125, .125, .125, .125, .125, .125, .125], '13.4% at Q3 26, 12.6% at end 2025'), ('cl', 'Contract liabilities', [.017, .015, .014, .013, .012, .012, .012, .012, .012, .012, .012], '1.8% at Q3 26'), ('ocl', 'Other current liabilities', [0]*11, 'None: all accrued items are in payables')]:
        s(k+'_pct', lab+' as % of revenue', '%', 'p', v, why, S10Q)
    s('inv_pct', 'Supplies as % of revenue', '%', 'p', B([.132, .125, .115, .105, .10, .10, .10, .10, .10, .10, .10], [.130, .115, .100, .092, .088, .085, .085, .085, .085, .085, .085], [.130, .115, .100, .090, .085, .080, .080, .080, .080, .080, .080]), 'Supplies more than doubled this year, from 64 to 138 (13% of revenue against 8%). Company says no build at year end; I let the ratio fall back slowly', CALL)
    s('repay_tl', 'Repayment: term loan', '$m', 'm', B([0]*11, [0]*5+[393.267]+[0]*5, [0]*5+[393.267]+[0]*5), ['Rolled over in April 2031 at a higher rate', 'Repaid from cash when due, 1 April 2031. Interest only until then', 'As base'], S10Q)
    s('rate_tl', 'Interest rate: term loan', '%', 'p', B([.093, .092, .092, .092, .092, .11, .11, .11, .11, .11, .11], [.093, .092, .090, .088, .088, .088]+[.088]*5, [.093, .092, .090, .088, .088, .088]+[.088]*5), 'Term rate plus 5.00%, now 8.7%; 9.2% to 9.4% on book value including fee amortization', S10Q)
    s('buyback', 'Buybacks', '$m', 'm', B([10]+[0]*10, [10, 30, 30]+[0]*8, [10, 30, 30]+[0]*8), 'About 10 in Q3 26; 72 left on the 100 programme', S10Q)

    c = lambda k, lab, u, f, v, why, so=JUDG: (k, lab, u, f, v, why, so)
    scal = [c('prob', 'Probability', '%', 'p', [.35, .45, .20], 'Bear 35%: needs price cuts plus lost customers. My rough odds by 2031: tissue rate cut hard 25%, blood rate not final or not followed 25%, confirmed theft that costs customers 20%, large settlement 15%. At least one happens about 60% of the time and two or more about 20%. I add 15 points for plain failure without a shock: slower growth while costs keep rising. Bull 20%: it needs about 16% growth a year for ten years. Of 119 US companies this size that had just grown 25% or more a year, 9 did that (16% of those still filing). That is close to generous'),
        c('wacc', 'Discount rate', '%', 'p', .105, '10-year Treasury 5.03% plus about 5.5 points: one main product line, payer risk, a founder with pledged shares. Same in every case: risk sits in the scenarios', 'US Treasury 2026-12-23'),
        c('tg', 'Terminal growth', '%', 'p', [.02, .03, .035], 'Nominal economy-like growth'),
        c('tm', 'Terminal operating margin (after stock comp)', '%', 'p', [.04, .17, .24], 'Quest and Labcorp earn 16% to 20% before depreciation. Exact Sciences still lost money at 3.2B of sales. Base needs Caris to beat every cancer test maker so far; bull needs much more', 'StockAnalysis, see Comps; SEC XBRL for Exact Sciences'),
        c('ronic', 'Return on new capital after year 10', '%', 'p', [.105, .25, .30], 'Little plant is needed, but new tests need trials and those are in costs'),
        c('tax_rate', 'Tax rate', '%', 'p', .25, 'Federal 21% plus about 4 points of state tax'), c('min_tax', 'Minimum annual cash tax (state)', '$m', 'm', 3, '1.6 in Q3 26', S10Q),
        c('nol0', 'Tax losses available at start', '$m', 'm', [600, 1300, 1300], 'Federal losses 1.3B at end 2025 (state 1.0B). Losses after 2017 can offset only 80% of income. The company checked for ownership changes only up to end 2024, before the June 2025 listing. A forced sale of the founder\'s shares could cap their use, so the bear case has less', S10K),
        c('dep_cogs', 'Share of depreciation in cost of revenue', '%', 'p', .55, 'Not disclosed'), c('dep_rnd', 'Share of depreciation in R&D', '%', 'p', .08, 'Not disclosed'), c('am_cogs', 'Share of amortization in cost of revenue', '%', 'p', 1, 'No amortization'),
        c('sbc_cogs', 'Share of stock comp in cost of revenue', '%', 'p', .036, 'Q3 26: 0.7 of 18.5', S10Q), c('sbc_rnd', 'Share of stock comp in R&D', '%', 'p', .195, 'Q3 26: 3.6 of 18.5', S10Q),
        c('min_cash', 'Minimum cash before the model issues shares', '$m', 'm', 150, 'Loan requires 50; I keep about a quarter of cash costs', S10Q),
        c('other_claims', 'Other claims and assets', '$m', 'm', -6.7, 'Loan principal is 400 against 393.3 in the books. Leases left out because rent is in costs. Legal and breach costs are in the forecast', S10Q),
        c('exit_metric', 'Exit multiple basis (1 = EBITDA before stock comp, 2 = sales)', '#', 'i', [2, 1, 1], 'Bear earns too little for an EBITDA multiple to mean much'),
        c('exit_eb5', 'Year-5 EV / EBITDA', 'x', 'x', [6, 14, 21], 'On EBITDA before stock comp. After stock comp it is about 19x (base) and 25x (bull), or 2.6x and 5.5x sales. Base in FY31 grows 10% with a 13% EBITDA margin: Quest and Labcorp (6% to 9%, 16% to 20%) trade at 15x to 16x and 2.6x to 3.0x sales, NeoGenomics (11%, 3%) at 3.4x sales, Castle (10%, none) at 2.2x. Bull grows 16% with a 22% margin: Veracyte (18%, 19%) trades at 23x and 4.3x sales, Agilent (9%, 30%) at 24x and 7.1x. Guardant, Natera and Tempus fetch 8x to 19x sales, but they grow about 40% and Caris will not in FY31', 'StockAnalysis, see Comps'),
        c('exit_s5', 'Year-5 EV / sales (bear only)', 'x', 'x', [1.0, 3, 6], 'Myriad, whose sales stalled, trades at 0.8x; Castle 2.2x', 'StockAnalysis, see Comps'), c('exit_eb10', 'Year-10 EV / EBITDA', 'x', 'x', [6, 13, 16], 'About 16x (base) and 18x (bull) after stock comp, near Quest and Labcorp today', 'StockAnalysis, see Comps'), c('exit_s10', 'Year-10 EV / sales (bear only)', 'x', 'x', [1.0, 2.5, 4], 'As year 5', 'StockAnalysis, see Comps'),
        c('div_ps', 'Dividends per share', '$', 'n2', 0, 'None'), c('w_dcf', 'Weight: DCF', '%', 'p', .5, 'Equal weight with the year-5 exit: the DCF carries the long view, the exit limits reliance on the years after 2036'), c('w_exit', 'Weight: year-5 exit value', '%', 'p', .5, 'As above'), c('w_cust', 'Weight: company-specific', '%', 'p', 0, 'Not used')]
    ph = lambda k, lab, v, why, so=JUDG: ('ph_'+k, 'Share of annual revenue: '+lab, '%', 'p', [1]+v, why, so)
    qin = [ph('tissue', 'Tissue tests', [.237, .247, .254, .262, .238, .247, .254, .261], 'First quarter is seasonally flat on the fourth', 'Compare Hist_Q'), ph('blood', 'Blood tests', [.205, .238, .267, .290, .225, .243, .259, .273], 'Volume growth, and the new Medicare rate comes in over the first half', CALL),
           ph('older', 'Payments for older tests', [.35, .25, .20, .20, .35, .25, .20, .20], 'Lumpy; no pattern'), ph('pharma', 'Pharma services and data', [.17, .23, .25, .35, .17, .23, .25, .35], 'First quarter is the low point and the fourth the high in most years', 'Compare Hist_Q'), ph('new', 'New blood tests', [.13, .21, .29, .37, .19, .23, .27, .31], 'Starts near zero')]
    rows = ['Tissue: cases x price', Row('rev_tissue_d', 'Tissue revenue', d='={ts_n}*{ts_p}/1000', ab='seg_tissue', agg=None), Row('ts_cp', 'Tissue cash cost % of revenue', '%', 'p', d='={ts_c}/{ts_p}', agg=None),
        'Blood: cases x price', Row('rev_blood_d', 'Blood revenue', d='={bl_n}*{bl_p}/1000', ab='seg_blood', agg=None), Row('bl_cp', 'Blood cash cost % of revenue', '%', 'p', d='={bl_c}/{bl_p}', agg=None),
        'Both together', Row('n_all', 'Cases, tissue and blood', 'k', 'm', d='={ts_n}+{bl_n}', ab='k_n', agg=None), Row('p_all', 'Average price per case', '$', 'n0', d='=({rev_tissue_d}+{rev_blood_d})/{n_all}*1000', ab='k_p', agg=None), Row('bl_sh', 'Blood share of cases', '%', 'p', d='={bl_n}/{n_all}', agg=None),
        'Older payments, pharma, new tests', Row('rev_older_d', 'Payments for older tests', d='={older}', agg=None), Row('rev_pharma_d', 'Pharma services and data', d='={pharma}', agg=None), Row('cf_r', 'Relapse tests revenue', d='={cf_n}*{cf_p}/1000', agg=None), Row('dt_r', 'Screening tests revenue', d='={dt_n}*{dt_p}/1000', agg=None), Row('rev_new_d', 'New blood tests revenue', d='={cf_r}+{dt_r}', agg=None), Row('new_c', 'New blood tests cash cost', d='=({cf_n}*{cf_c}+{dt_n}*{dt_c})/1000', agg=None)]
    costs = [('tissue', 'Tissue tests', 'cogs', 'tissue', 'ts_cp', None), ('blood', 'Blood tests', 'cogs', 'blood', 'bl_cp', None), ('pharma', 'Pharma work', 'cogs', 'pharma', 'pharma_c', None), ('newt', 'New blood tests', 'cogs', None, None, 'new_c'), ('rd', 'R&D', 'rnd', None, None, 'rd'), ('sm', 'Selling and marketing', 'sga', None, None, 'sm'), ('ga', 'General and administrative', 'sga', None, None, 'ga'), ('one', 'Legal settlement and breach costs', 'other', None, None, 'oneoff')]
    FM = 'FMP financial-estimates, 2026-12-24 (analyst averages), companies/CAI/data/raw/fmp_estimates.csv'; e = lambda y, k='rev_avg': float(est[y][k]); last4 = sorted(H['Q'])[-4:]
    ttm = lambda f: sum(f(H['Q'][x]) for x in last4); ebit4 = ttm(lambda o: o['rev']-o['cogs']-o['rnd']-o['sga']); gp4 = ttm(lambda o: o['rev']-o['cogs'])
    why_eb = 'Analyst EBITDA appears to be after stock comp, so I compare on that basis. I let costs grow with the sales staff added this year. '
    return dict(ticker='CAI', name='Caris Life Sciences', cur='USD', gaap='US GAAP', ppy=4, stub=1, last_actual='2026-09-30', price=round(price, 2), price_date=date, price_src='StockAnalysis daily history, shared/data/raw/px_CAI.json', fy_label=lambda d: f'FY{d:%y}',
        segments=[('tissue', 'Tissue tests'), ('blood', 'Blood tests for treatment choice'), ('older', 'Payments for older tests'), ('pharma', 'Pharma services and data'), ('new', 'New blood tests (relapse, screening)')], hist=H, sources=src,
        inputs_note='Cases and tests in thousands. The FY26 column holds only the fourth quarter.', ppe_classes=[('core', 'Labs, equipment and software', 'declining')], debt=[('tl', 'Term loan (April 2031)')],
        globals=[('open_ppe_core', 'Opening PP&E', '$m', q['ppe'], 'm', 'Balance sheet 30 Sep 2026', S10Q), ('open_debt_tl', 'Opening debt: term loan and small leases', '$m', q['debt'], 'm', 'Balance sheet 30 Sep 2026 (principal 400)', S10Q)],
        scalars=scal, series=ser, qinputs=qin, driver_rows=rows, costs=costs,
        shares=dict(basic=[('Common shares, 2 Nov 2026 (cover page)', 286.784504, '2026-11-02', S10Q)], options=[('Options: strike 11.33 plus 1.69 of cost not yet booked', 16.257198, round(11.33+27.4/16.257198, 2), S10Q), ('Stock units (RSU, PSU): 124.8 of cost not yet booked', 8.072913, round(124.8/8.072913, 2), S10Q)],
            notes=['Stock comp still to be booked on existing awards (152.2) is already in the forecast as a cost. Counting those awards in full as well would charge owners twice, so it is treated like an exercise price. This is the accounting (GAAP) method.',
                   'Counting every award in full gives 300.4m shares and a market value about 3% higher. GAAP diluted shares were 295.1m in Q3 at a higher share price.', 'The founder controls 43.9% (125.0m shares by the proxy count) and has pledged 25.0m of them for personal loans.']),
        case_story={'Bear': 'The November data theft claim proves true and some hospitals leave. Payers cut the 8,455 tissue rate towards 5,000 from 2029, the new blood rate does not stick, and the Justice Department case costs 60. Lenders sell the founder\'s pledged shares into a falling price. Management cuts costs and drops early detection.',
            'Base': 'Management delivers on time in its core business: the Q4 guide is met, Medicare pays 5,250 for blood from January, cases grow 18% in 2027 and fade to 4% by 2036, and price holds. Relapse and screening tests reach the market but stay small. Margins end near those of the big laboratories.',
            'Bull': 'Cases grow about 22% in 2027. All payers follow the higher blood rate. The relapse test wins customers, screening is paid for from about 2030, and drug firms buy the data. Sales reach about 4.7B in 2036.'},
        val_note='DCF and year-5 exit weighted equally. The DCF treats stock comp as a cash cost. The exit multiple applies to EBITDA before stock comp and is set lower to allow for that.', verdict='Watch', extra_tabs={'Bridge': bridge, 'PriceCheck': pricecheck, 'SumOfParts': sotp},
        frontier=dict(title='one blood draw that finds cancer early', story='By 2036 one yearly blood draw finds cancer early for tens of millions of people. Caris runs 10 million of those tests, chooses and tracks treatment for the people who have cancer, and sells the data behind new cancer drugs.',
            rev=11600, rev_why='Screening 5.1B: 10m tests at 509, the Medicare rate the law points to. The US has 110m people aged 50 to 79 (Census 2024); if 30% are tested each year that is 33m, and Caris would need 30% of them. Treatment choice 3.9B: 500,000 tissue cases at 4,600 and 450,000 blood cases at 3,500. Relapse tracking 1.3B: 1.2m tests at 1,090. Drug data 1.3B: three times what Tempus sells today. '+CENSUS,
            margin=.24, margin_why='Judgment. Same as the bull terminal margin. Exact Sciences, the largest cancer screening company, sold 3.2B in 2025 and still had an operating loss', mult=22, mult_why='Judgment: about 29x after-tax profit for a business still growing 15% or more. Illumina trades at 32x EBITDA', shares=365, shares_why='Base case has about 325m in FY36. A large screening trial and sales force need more money, so I add about 12%',
            my_odds=.02, my_odds_why='Judgment. This needs 27% growth a year for ten years. Of 119 US companies this size that had just grown 25% or more a year, one then grew 25% a year for ten years and none grew 27% (SEC data, data/processed/base_rates.csv). Against it here: GRAIL has FDA approval first, the Caris early-stage result rests on 141 healthy people for false alarms, no FDA filing is planned, and Medicare covers only people up to 68 in 2028',
            notes=['What would raise my odds: ACHIEVE-2 results in Q1 2027 that match the first study in thousands of healthy people; an FDA filing; a cost per test under 500; data sales near those of Tempus.']),
        reverse=dict(m0=round((ebit4-141.1)/(gp4 and ttm(lambda o: o['rev'])), 3), m0_why='Operating profit of the last four quarters without the 141 of older payments', s2c=5.4, s2c_why='Revenue per dollar of new plant and working capital, about what the base case needs from FY26 to FY36', margins=[.09, .13, .17, .21, .25], verdict=[
            'The growth is not far from what analysts expect to 2030 (about 16% a year), but the price needs it to last five years longer, at a margin no cancer test maker of size has shown.',
            'Of 119 US companies this size that had just grown 25% or more a year, 9 went on to grow 16% a year for ten years (data/processed/base_rates.csv).',
            'The starting sales figure includes 141 of payments for older tests. Without it the growth needed is about 18% a year.',
            'Verdict: possible, but not the most likely outcome. It is close to my bull case.']),
        peers=market.peers(['TEM', 'GH', 'NTRA', 'ILMN', 'A'])+peer_rows(['GRAL', 'VCYT', 'NEO', 'CSTL', 'MYGN', 'DGX', 'LH']), comp_gp=round(gp4, 0), comp_ebitda=round(ebit4+ttm(lambda o: o['da']), 0), comp_src='Last four quarters from 10-Q and 10-K, after stock comp. Includes 141 of payments for older tests; without them EBITDA is about 21',
        guidance=[('Total revenue', 'Q4 FY26', 285, 295, None, '{rev@fq0}', 'm', 'Guide has 65,000 cases, about 265 of test revenue and 20 to 30 of pharma work', CALL), ('Total revenue', 'FY26', 1040, 1050, e(2026), '{rev@fy0}', 'm', 'Three quarters are reported', CALL+'; '+FM),
            ('Operating expenses', 'FY26', 620, 620, None, '{rnd@fy0}+{sga@fy0}+{other_opex@fy0}', 'm', 'Company figure is about 620', CALL), ('Gross margin', 'Q4 FY26', .66, .66, None, '{gp@fq0}/{rev@fq0}', 'p', 'Guide is similar to the 66% of Q3, but Q3 had 17 of older payments with no cost. Without them it was 63.9%', CALL), ('Capex', 'FY26', 60, 60, None, '{capex@fy0}', 'm', 'Plan', CALL),
            ('Total revenue', 'FY27', None, None, e(2027), '{rev@fy1}', 'm', 'In line. I have 281,000 cases (+18%) and 30 of payments for older tests', FM), ('Total revenue', 'FY28', None, None, e(2028), '{rev@fy2}', 'm', 'In line', FM), ('Total revenue', 'FY29', None, None, e(2029), '{rev@fy3}', 'm', 'In line', FM), ('Total revenue', 'FY30', None, None, e(2030), '{rev@fy4}', 'm', 'Relapse and screening tests stay small in my base case. Six analysts go this far', FM),
            ('EBITDA after stock comp', 'FY27', None, None, e(2027, 'ebitda_avg'), '{ebitda@fy1}', 'm', why_eb, FM), ('EBITDA after stock comp', 'FY28', None, None, e(2028, 'ebitda_avg'), '{ebitda@fy2}', 'm', why_eb, FM), ('EBITDA after stock comp', 'FY30', None, None, e(2030, 'ebitda_avg'), '{ebitda@fy4}', 'm', why_eb+'Analyst EBITDA hardly grows from 2029 to 2030; the series is thin', FM), ('Earnings per share', 'FY27', None, None, e(2027, 'eps_avg'), '{eps@fy1}', 'n2', '', FM)],
        unit_econ=[('Average price per case ($)', 'n0', '{p_all}'), ('Tissue cash gross margin', 'p', '1-{ts_cp}'), ('Blood cash gross margin', 'p', '1-{bl_cp}'), ('Blood share of cases', 'p', '{bl_sh}'), ('New blood tests: revenue less cost', 'm', '{rev_new_d}-{new_c}'), ('EBITDA margin after stock comp', 'p', '{ebitda}/{rev}')],
        hist_kpis=[('k_n', 'Cases, tissue and blood (thousands)', 'm'), ('k_b', 'Blood cases (thousands)', 'm'), ('k_old', 'Payments for older tests (quarters: before the quarter; years: before the year)', 'm'), ('k_p', 'Price per case without older payments ($)', 'n0'), ('k_pr', 'Price per case as reported ($)', 'n0'), ('k_c', 'Cost of test revenue per case ($)', 'n0'), ('k_ae', 'Adjusted EBITDA as reported', 'm')],
        summary_notes=['Older payments: quarters count money for tests done before that quarter; years count money for tests done before that year. The two do not add up (FY25: about 144 by quarter, 33.6 by year).', 'The tissue and blood split of history uses price per case given on calls; Q2 and Q3 2026 blood prices are my estimates. No full balance sheet was filed for September 2024 and March 2025, before the listing.'])
