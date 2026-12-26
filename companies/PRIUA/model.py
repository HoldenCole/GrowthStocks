"""Primoco UAV SE (Prague: PRIUA) model configuration. All money in CZK millions. Periods are quarters; the last balance sheet is 30 September 2026.
Revenue = aircraft delivered x price: signed backlog, ordinary orders, two unsigned large deals (each with its own odds and timing), repeat orders, services.
Sources: data/research.md, data/processed/accounts.csv and facts.csv, company PDFs in data/raw/pdf."""
import csv, json, re, sys
from collections import defaultdict
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'shared/scripts'))
from modelkit import Row, CASES, L, F
import market
P = Path(__file__).parent/'data/processed'
FACT = {r['id']: r for r in csv.DictReader(open(P/'facts.csv'))}; FV = lambda k: float(FACT[k]['value'])
M = 'https://media.uavonline.cz/primoco-cms/'
Q3 = M+'Presentation%20Primoco%20UAV%20Q3%202026%20EN.pdf'; OCT = M+'Report%20for%20investors%203Q_2026_EN.pdf'
H26 = M+'Primoco_financni_zprava_H1_2026_EN_825f08c749.pdf'; AR25 = M+'anglicka_verze_kompletovana_signed_49d78340e3.pdf'
WD = M+'WOOD_Primoco_Czech_Republic_Aerospace_Defence_Initiation_of_Coverage_1_db9357297f.pdf'; WD2 = M+'Primoco_UAV_2_Q26_flash_f5db97b2b7.pdf'
AGM26 = M+'zapis_z_VH_2026_oprava_93_0f1929b13c.pdf'; QA = M+'PRIMOCO_odpovedi_ke_zverejneni_060625_final_bf98d4a3ea.pdf'
SA = 'https://stockanalysis.com/quote/'; JUDG = 'Judgment'

# ---------------------------------------------------------------- history
def raw():
    D = defaultdict(dict); S = []
    for r in csv.DictReader(open(P/'accounts.csv')):
        if r['value_czk'] != '': D[r['period']][r['line']] = float(r['value_czk'])/1e6; S.append(r)
    return D, S
I, B, C = 'income: ', 'balance: ', 'cashflow: '

def income(d):
    """The company reports costs by type. Cost of revenue = materials net of the change in stock. Every other cost sits in overhead."""
    z = lambda k: d.get(I+k, 0.0)
    da = z('Depreciation and amortisation'); rev = z('Revenue from contracts with customers')
    o = {'rev': rev, 'seg_air': rev, 'seg_big': 0.0, 'seg_svc': 0.0, 'cogs': z('Consumption of materials and energy')+z('Change in inventories of finished goods and work in progress'), 'rnd': 0.0,
         'sga': z('Personnel expenses')+z('Services, repairs and maintenance expenses')+z('Other operating expenses')+da, 'other_opex': -z('Other operating income'),
         'int_exp': z('Finance cost'), 'int_inc': z('Finance income'), 'tax': z('Income tax'), 'ni_rep': z('Profit for the period'), 'da': da, 'sbc': 0.0}
    o['ebit_rep'] = z('Profit/loss before tax')+z('Finance cost')-z('Finance income'); return o
def balance(d):
    z = lambda k: d.get(B+k, 0.0)
    return {'cash': z('Cash and cash equivalents'), 'ar': z('Trade and other receivables'), 'inv': z('Inventories'), 'oca': z('Tax receivables')+z('Other current receivables and financial assets'), 'ppe': z('Property, plant and equipment'),
            'intang': z('Intangible assets'), 'goodwill': 0.0, 'onca': z('Right-of-use assets')+z('Deferred tax assets'), 'assets_rep': z('TOTAL ASSETS'), 'ap': z('Trade and other payables'), 'cl': z('Contract liabilities'),
            'ocl': z('Lease liabilities - current')+z('Government grants')+z('Income tax liabilities')+z('Provisions'), 'debt': 0.0, 'oncl': z('Lease liabilities - non-current')+z('Deferred tax liabilities'), 'equity': z('Total equity'),
            'k_adv': z('Cash and cash equivalents')-z('Contract liabilities')}
def flows(d):
    z = lambda k: d.get(C+k, 0.0); capex = -(z('Purchase of property, plant and equipment')+z('Purchase of intangible assets'))
    return {'cfo': z('Net cash flows from operating activities'), 'capex': capex, 'acq': 0.0, 'cfi_oth': z('Net cash flows from investing activities')+capex, 'equity_iss': 0.0, 'cff_oth': z('Net cash flows from financing activities'),
            'fx': z('Effect of exchange rate changes'), 'dcash_rep': z('Cash at end of period')-z('Cash at beginning of period')}
sub = lambda a, b: {k: a[k]-b.get(k, 0.0) for k in a}
def derived(cur, prv, inc):
    """Quarters with no published cash flow (Q4 2024, Q1 and Q2 split): change in cash is from the balance sheets, capex = change in fixed assets + depreciation, lease payment = fall in lease debt, operating cash flow = the rest."""
    ls = lambda d: d.get(B+'Lease liabilities - current', 0)+d.get(B+'Lease liabilities - non-current', 0); a, b = balance(cur), balance(prv); dc = a['cash']-b['cash']
    capex = a['ppe']+a['intang']-b['ppe']-b['intang']+inc['da']; lease = -max(0, ls(prv)-ls(cur)); return {'cfo': dc+capex-lease, 'capex': capex, 'acq': 0.0, 'cfi_oth': 0.0, 'equity_iss': 0.0, 'cff_oth': lease, 'fx': 0.0, 'dcash_rep': dc}

SVC = {'2023-12-31': 6.5, '2024-12-31': 1.2, '2025-12-31': 21.0}; UNITS = {'2023-12-31': (33, 33), '2024-12-31': (26, 24), '2025-12-31': (42, 16)}
def history():
    D, S = raw(); sh = FV('shares')/1e6; p = lambda n: D[n+' IFRS']; H = {'A': {}, 'Q': {}}
    for y in (2023, 2024, 2025):
        d, e = p(f'FY{y}'), f'{y}-12-31'; o = {**income(d), **balance(d), **flows(d), 'shares_wtd': sh}; o['seg_svc'] = SVC[e]; o['seg_air'] = o['rev']-SVC[e]; o['k_sold'], o['k_del'] = UNITS[e]; H['A'][e] = o
    cum = {('2024', 3): '9M 2024', ('2024', 4): 'FY2024', **{(y, q): f'{n} {y}' if q < 4 else f'FY{y}' for y in ('2025', '2026') for q, n in ((1, 'Q1'), (2, 'H1'), (3, '9M'), (4, 'FY'))}}
    ends = {1: '03-31', 2: '06-30', 3: '09-30', 4: '12-31'}; seq = [('2024', 4)]+[('2025', q) for q in (1, 2, 3, 4)]+[('2026', q) for q in (1, 2, 3)]; prev = '9M 2024'
    for y, q in seq:
        d = p(cum[y, q]); inc = income(d) if q == 1 else sub(income(d), income(p(cum[y, q-1])))
        if (y, q) in (('2024', 4), ('2025', 1), ('2026', 1)): fl = derived(d, p(prev), inc)
        elif q == 2: fl = sub(flows(d), H['Q'][f'{y}-03-31'])          # half-year as published, less my first quarter
        else: fl = sub(flows(d), flows(p(cum[y, q-1])))
        H['Q'][f'{y}-{ends[q]}'] = {**inc, **balance(d), **fl, 'shares_wtd': sh}; prev = cum[y, q]
    for e, n in (('2025-12-31', 2), ('2026-03-31', 2), ('2026-06-30', 0), ('2026-09-30', 12)): H['Q'][e]['k_del'] = n
    src = [(r['line'], 'A' if r['period'].startswith('FY') else 'cumulative', r['period_end'], float(r['value_czk']), 'page '+r['page'], r['period'], r['source_url'], '2026-12-24') for r in S if 'first-reported' not in r['period']]
    src += [(r['description'], '', r['period_or_asof'], f"{r['value']} {r['unit']}", k, r['type'], r['source_url'], '2026-12-24') for k, r in FACT.items()]
    return H, src

# ---------------------------------------------------------------- extra tabs
def ties(m, ws):
    """Every published period, cumulative, as the company printed it."""
    D, _ = raw(); m.title('HistTies', 'Does the history tie? Every published period, as printed', 'CZK m. Rebuilt totals less reported totals; all should be zero. Annual figures are audited, the rest are not. The quarterly tab is the difference of these.')
    per = ['FY2023', 'FY2024', 'FY2025', 'H1 2025', '9M 2025', 'H1 2026', '9M 2026', 'Q1 2025', 'Q1 2026', '9M 2024']; m.head(ws, 4, ['Line', *per])
    rows = [('Revenue', lambda i, b, f: i['rev']), ('Materials, net of stock change', lambda i, b, f: -i['cogs']), ('Staff, services, other, depreciation', lambda i, b, f: -i['sga']), ('Other operating income', lambda i, b, f: -i['other_opex']), ('Finance income less cost', lambda i, b, f: i['int_inc']-i['int_exp']), ('Tax', lambda i, b, f: -i['tax']), ('Profit, rebuilt', '=SUM({c}5:{c}10)'), ('Profit, reported', lambda i, b, f: i['ni_rep']), ('Difference', '={c}11-{c}12'),
            ('Operating cash flow', lambda i, b, f: f and f['cfo']), ('Investing', lambda i, b, f: f and f['cfi_oth']-f['capex']), ('Leases', lambda i, b, f: f and f['cff_oth']), ('Currency', lambda i, b, f: f and f['fx']), ('Change in cash, rebuilt', '=SUM({c}14:{c}17)'), ('Change in cash, balance sheets', lambda i, b, f: f and f['dcash_rep']), ('Difference', '={c}18-{c}19'),
            ('Sum of asset lines', lambda i, b, f: sum(b[k] for k in ('cash', 'ar', 'inv', 'oca', 'ppe', 'intang', 'onca'))), ('Total assets, reported', lambda i, b, f: b['assets_rep']), ('Sum of liabilities and equity', lambda i, b, f: sum(b[k] for k in ('ap', 'cl', 'ocl', 'oncl', 'equity'))), ('Difference, assets', '={c}21-{c}22'), ('Difference, liabilities', '={c}23-{c}22')]
    for j, n in enumerate(per):
        d = D[n+' IFRS']; i, b, f = income(d), balance(d), flows(d) if C+'Net cash flows from operating activities' in d else None; c = L(2+j)
        for r, (lab, fn) in enumerate(rows, 5):
            m.put(ws, r, 1, lab, bold=isinstance(fn, str)); v = fn.format(c=c) if isinstance(fn, str) else fn(i, b, f)
            if v is None or (isinstance(fn, str) and r in (18, 20) and not f): m.put(ws, r, 2+j, 'n/a', color='999999'); continue
            m.put(ws, r, 2+j, v, 'n2', None if isinstance(v, str) else '0000FF', bold=isinstance(fn, str))
            if lab.startswith('Difference'): m.checks.append((f'HistTies {n}: {lab.lower()} row {r} is zero', f'=ABS(HistTies!{c}{r})<0.06'))
    for i, t in enumerate(['No cash flow was published for first quarters or for nine months 2024. On Hist_Q the cash flow of Q4 2024, Q1 2025, Q1 2026 and so the split of each first half are mine: change in cash from the balance sheets, capex from fixed assets plus depreciation, operating cash flow as the rest. Half-year, nine-month and full-year totals are as published.', 'Lease repayments for 2025 are published as 11.4 for six months, 14.9 for nine months and 5.0 for the year. A running total cannot fall, so the fourth quarter on Hist_Q shows money coming in. That is a fault in the source.',
                           'The half-year 2024 cash flow is not used. As printed it covers twelve months, not six. The first version of half-year 2025 had the same fault; the restated one is used.', 'Capex for nine months of 2026 (62.4) is below the half-year figure (70.7). A running total cannot fall, and the company gives no reason, so Q3 2026 capex shows as negative here.',
                           'Years before 2023 follow Czech rules and do not join this series: revenue 27.8 (2020), 13.3 (2021), 102.8 (2022).', 'Services are split out only once a year (6.5, 1.2, 21.0). Quarterly columns put all revenue in aircraft.']): m.put(ws, 31+i, 1, t)
    ws.column_dimensions['A'].width = 44
    for j in range(len(per)): ws.column_dimensions[L(2+j)].width = 11

def orders(m, ws):
    zone = m.buyzone; m.buyzone = lambda: (zone(), net_advances(m))      # runs once BuyZone exists
    m.title('Orders', 'From claims to orders: the base rate, and what each case assumes', 'Aircraft. Claims and results are from company and broker papers in data/research.md, section C.')
    m.head(ws, 4, ['What management said', 'Aircraft claimed', 'Aircraft signed after', 'Share', 'Counted until'])
    T = [('April 2021: advanced talks (the same rolling list as the 150 of May 2020)', 233, 55, 'all signed in 2022 and 2023'), ('October 2023: advanced deals', 78, 42, 'all signed in 2024 and the first half of 2025'), ('June 2025: tenders, plus over 100 outside tenders', 300, 28, 'September 2026. Still open')]
    for i, (a, b, c, d) in enumerate(T): r = 5+i; m.put(ws, r, 1, a); m.put(ws, r, 2, b, 'i', '0000FF'); m.put(ws, r, 3, c, 'i', '0000FF'); m.put(ws, r, 4, f'=C{r}/B{r}', 'p'); m.put(ws, r, 5, d)
    for r, lab, b, c, d in ((8, 'Low: count only the first calendar year after each claim', '=SUM(B5:B7)', '=22+26+28', 'Short window'), (9, 'Middle: every aircraft signed since 2021, counted once', '=SUM(B5:B7)', '=SUM(C5:C7)', 'Used. Equals total sold, 2022 to September 2026'), (10, 'High: leave out the list that is still open', '=B5+B6', '=C5+C6', 'Closed lists only')):
        m.put(ws, r, 1, lab, bold=r == 9); m.put(ws, r, 2, b, 'i'); m.put(ws, r, 3, c, 'i'); m.put(ws, r, 4, f'=C{r}/B{r}', 'p', bold=r == 9); m.put(ws, r, 5, d)
    m.put(ws, 11, 1, 'For comparison, August 2025: near-term claim for the second half'); m.put(ws, 11, 2, 36, 'i', '0000FF'); m.put(ws, 11, 3, 26, 'i', '0000FF'); m.put(ws, 11, 4, '=C11/B11', 'p'); m.put(ws, 11, 5, 'December 2025. Part of an order that was close. A weak guide throughout: some signed aircraft were never on a list')
    m.put(ws, 12, 1, 'The two large deals', bold=True); m.head(ws, 13, ['', *CASES, 'Overall', 'Meaning']); s = lambda n, k: f'{n}!$D${m.sr[k]}'
    for r, lab, k in ((14, 'Chance deal A is signed', 'pA'), (15, 'Chance deal B is signed', 'pB')):
        m.put(ws, r, 1, lab)
        for j, n in enumerate(CASES): m.put(ws, r, 2+j, '='+s(n, k), 'p')
        m.put(ws, r, 5, '='+'+'.join(f"{s(n,'prob')}*{s(n,k)}" for n in CASES), 'p', bold=True); m.put(ws, r, 6, 'Odds across all three cases')
    m.put(ws, 16, 1, 'Aircraft expected from both, of up to 200')
    for j, n in enumerate(CASES): m.put(ws, 16, 2+j, f"={s(n,'pA')}*{s(n,'nA')}+{s(n,'pB')}*{s(n,'nB')}", 'n0')
    m.put(ws, 16, 5, '='+'+'.join(f"{s(n,'prob')}*{L(2+j)}16" for j, n in enumerate(CASES)), 'n0', bold=True); m.put(ws, 16, 6, '=TEXT(E16/200,"0%")&" of the claim, against "&TEXT(D8,"0%")&" to "&TEXT(D10,"0%")&" in the past"')
    r = 18; m.sec(ws, r, 'How many aircraft a year went to buyers other than Ukraine aid?', 13); m.head(ws, 19, ['Delivered', '2022', '2023', '2024', '2025', '2026 plan', 'Average a year'])
    for r, lab, v in ((20, 'All aircraft', (12, 33, 24, 16, 32)), (21, 'Known aid for Ukraine: 39 to 45 over 2022 to 2024 together, no yearly split published', None), (22, 'Other buyers, low: 2022 to 2024 less 45, then only aircraft with a named civil or border user', ('=(SUM(B20:D20)-45)/3',)*3+(4, 8)), (23, 'Other buyers, high: 2022 to 2024 less 39, then all aircraft with an unnamed buyer', ('=(SUM(B20:D20)-39)/3',)*3+('=E20', '=F20')), (24, 'Middle', tuple(f'=({c}22+{c}23)/2' for c in 'BCDEF'))):
        m.put(ws, r, 1, lab, bold=r == 24)
        for q, x in enumerate(v or ()): m.put(ws, r, 2+q, x, 'm', '0000FF' if not isinstance(x, str) else None)
        if v: m.put(ws, r, 7, f'=AVERAGE(B{r}:F{r})', 'm', bold=True)
    for q, x in enumerate(['Named users: Greece fire service 4 in 2025 (press); Spain 2 and airport checks 6 in 2026. The 2025 and 2026 buyers of the other 36 aircraft are only called European, so nobody outside knows if they were aid.', 'My base starts at 10 in 2027, reaches 15 in 2031 and 19 in 2036.']): m.put(ws, 25+q, 1, x)
    r = 28; m.sec(ws, r, 'Aircraft delivered', 13); r += 1; m.head(ws, r, ['']+m.fyl)
    for n in CASES:
        for lab, k in (('signed backlog', 'u_bk'), ('government aid for Ukraine and similar', 'u_aid'), ('border, coast, airport, other military', 'u_oth'), ('large deals and repeats', 'u_big'), ('total', 'u_all')):
            r += 1; m.put(ws, r, 1, f'{n}: {lab}', bold=k == 'u_all')
            for y in range(m.Y): m.put(ws, r, 2+y, '='+m.ref(n, k, 'fy', y)+('+14' if k == 'u_all' and y == 0 else ''), 'm', bold=k == 'u_all')
    r += 2; m.put(ws, r, 1, 'FY26 totals include the 14 aircraft already delivered. Record deliveries: 33 in 2023. Record orders: 42 in 2025. Average deliveries 2022 to 2026: about 23 a year.'); r += 2
    m.sec(ws, r, 'Growth test for the list: can sales grow 15% a year for five years in the bull case?', 13); r += 1; m.head(ws, r, ['', 'Start', 'FY31', 'Growth a year', 'Passes 15%?']); rv = lambda k, y: m.ref('Bull', k, 'fy', y)
    for lab, a, b, yrs in (('From 2026, a record year', '='+rv('rev', 0), '='+rv('rev', 5), 5), ('From the last twelve months', f"={m.ref('Bull','ttm','aq',m.ppy-1)}", '='+rv('rev', 5), 5.25), ('From 2026, deal A only', '='+rv('rev', 0), f"={rv('rev',5)}-{rv('uB',5)}*{rv('p_big',5)}", 5), ('From 2026, neither large deal', '='+rv('rev', 0), f"={rv('rev',5)}-{rv('rev_big',5)}", 5)):
        r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 2, a, 'm0'); m.put(ws, r, 3, b, 'm0'); m.put(ws, r, 4, f'=(C{r}/B{r})^(1/{yrs})-1', 'p1', bold=True); m.put(ws, r, 5, f'=IF(D{r}>=0.15,"yes","no")')
    ws.column_dimensions['A'].width = 58; ws.column_dimensions['F'].width = 13
    for c in 'BCDE'+'GHIJKL': ws.column_dimensions[c].width = 13

def lumps(m, ws):
    m.title('OneBigQuarter', '2026 is a peak, not a run rate', 'CZK m, base case. The 2027 column has no large deal in it.')
    m.head(ws, 4, ['', 'FY26', 'FY27, no large deal', 'FY28', 'FY28, large deals taken out']); x = lambda k, y: m.ref('Base', k, 'fy', y); ev = f"ReverseDCF!{m.P2['ev']}" if hasattr(m, 'P2') else None
    row = lambda r, lab, v, f, b=False: (m.put(ws, r, 1, lab, bold=b), [m.put(ws, r, 2+i, z, f, bold=b) for i, z in enumerate(v) if z])
    row(5, 'Aircraft delivered', ['='+x('u_all', 0)+'+14', '='+x('u_all', 1), '='+x('u_all', 2), f"={x('u_all',2)}-{x('u_big',2)}"], 'm'); row(6, 'Revenue', ['='+x('rev', y) for y in range(3)]+[f"={x('rev',2)}-{x('rev_big',2)}"], 'm0', True)
    row(7, 'EBITDA', ['='+x('ebitda_adj', y) for y in range(3)]+[f"={x('ebitda_adj',2)}-{x('rev_big',2)}*(1-{x('m_big',2)}-{x('v_sell',2)})"], 'm0', True); row(8, 'EBITDA margin', [f'={c}7/{c}6' for c in 'BCDE'], 'p'); row(9, 'Net profit', ['='+x('ni', y) for y in range(3)], 'm0')
    E = f"({m.named['mktcap']}-{m.h('Q','k_adv','2026-09-30')})"; row(10, 'Enterprise value today (after customer advances) / EBITDA', [f'=IF({c}7>0,{E}/{c}7,0)' for c in 'BCDE'], 'x', True); row(11, 'Price / earnings', [f"={m.G['price']}/({c}9/{m.named['sh_fd']})" for c in 'BCD'], 'x')
    m.put(ws, 13, 1, 'Share of 2026 revenue booked in the fourth quarter'); m.put(ws, 13, 2, f"={m.ref('Base','rev','fq',0)}/B6", 'p'); m.put(ws, 14, 1, 'Two aircraft a year, as signed in nine months of 2026: revenue'); m.put(ws, 14, 2, f"=2*{x('p_ord',1)}+{x('rev_svc',1)}", 'm0')
    m.put(ws, 15, 1, 'Aircraft a year needed to cover fixed costs in 2027'); m.put(ws, 15, 2, f"=({x('opex',1)}-{x('rev_svc',1)}*(1-{x('m_svc',1)}-{x('v_sell',1)}))/({x('p_ord',1)}*(1-{x('m_air',1)}-{x('v_sell',1)}))", 'm')
    ws.column_dimensions['A'].width = 62
    for c in 'BCDE': ws.column_dimensions[c].width = 22

def cashbridge(m, ws):
    m.title('CashAndAdvances', 'How I treat net cash and customer advances', 'CZK m. Advances are aircraft still owed. On 28 August the company reported about 275 of cash; on 30 September it had 205, with no deliveries in September. Building the fourth-quarter aircraft may explain it. The model starts with all reported cash, then lets the fourth quarter use up the advances: those aircraft ship without new money for the part already paid.')
    q = '2026-09-30'; h = lambda k: '='+m.h('Q', k, q); T = [('Cash, 30 September 2026', h('cash')), ('Customer advances owed as aircraft', '=-'+m.h('Q', 'cl', q)), ('Cash after advances', '=B4+B5'), ('Money customers still owe', h('ar')), ('Stock and aircraft being built', h('inv')), ('Cash plus receivables plus stock, less advances', '=B6+B7+B8'), ('Lease debt (not deducted: rent is in overhead)', FV('cash_3q26')-FV('net_cash'))]
    for i, (a, b) in enumerate(T): m.put(ws, 4+i, 1, a, bold=i in (2, 5)); m.put(ws, 4+i, 2, b, 'm', '0000FF' if not isinstance(b, str) else None, bold=i in (2, 5))
    m.put(ws, 11, 1, 'Per share: headline net cash / cash after advances'); m.put(ws, 11, 2, f"=(B4-B10)/{m.named['sh_fd']}", 'px'); m.put(ws, 11, 3, f"=B6/{m.named['sh_fd']}", 'px')
    r = 13; m.head(ws, r, ['Fourth quarter 2026, how cash moves', *CASES]); x = lambda n, k: m.ref(n, k, 'fq', 0); p = lambda n, k: m.ref(n, k, 'aq', m.ppy-1)
    for lab, f in (('Opening cash', lambda n: p(n, 'cash')), ('Net profit plus depreciation', lambda n: x(n, 'ni')+'+'+x(n, 'da')), ('Receivables collected', lambda n: p(n, 'ar')+'-'+x(n, 'ar')), ('Stock turned into deliveries', lambda n: p(n, 'inv')+'-'+x(n, 'inv')), ('Advances used up', lambda n: x(n, 'cl')+'-'+p(n, 'cl')), ('Other working capital', lambda n: f"{x(n,'ap')}-{p(n,'ap')}+{x(n,'ocl')}-{p(n,'ocl')}-{x(n,'oca')}+{p(n,'oca')}"), ('Capital spending', lambda n: '-'+x(n, 'capex')), ('Closing cash', None), ('Check against the model', 'c')):
        r += 1; m.put(ws, r, 1, lab, bold=f is None)
        for j, n in enumerate(CASES):
            c = L(2+j); m.put(ws, r, 2+j, f'=SUM({c}{r-7}:{c}{r-1})' if f is None else f"={c}{r-1}-{x(n,'cash')}" if f == 'c' else '='+f(n), 'm', bold=f is None)
            if f == 'c': m.checks.append((f'CashAndAdvances {n}: closing cash ties to the model', f'=ABS(CashAndAdvances!{c}{r})<0.01'))
    r += 2; m.head(ws, r, ['Sale value in 2031: advances taken off here too', *CASES]); y5 = lambda n, k: m.ref(n, k, 'fy', 5)
    for lab, f in (('Cash', lambda n: y5(n, 'cash')), ('Less customer advances', lambda n: '-'+y5(n, 'cl')), ('Less loans', lambda n: '-'+y5(n, 'debt')), ('Counted in the 2031 share price', lambda n: y5(n, 'cash_free')), ('Advances, per share', lambda n: y5(n, 'cl')+'/'+y5(n, 'sh'))):
        r += 1; m.put(ws, r, 1, lab); [m.put(ws, r, 2+j, '='+f(n), 'm') for j, n in enumerate(CASES)]
    r += 2; m.head(ws, r, ['Cash after advances and loans, year end', *m.fyl])
    for n in CASES:
        r += 1; m.put(ws, r, 1, n)
        for y in range(m.Y): m.put(ws, r, 2+y, '='+m.ref(n, 'cash_free', 'fy', y), 'm0')
    ws.column_dimensions['A'].width = 58
    for c in 'BCDEFGHIJKL': ws.column_dimensions[c].width = 12

def plant(m, ws):
    m.title('Plant', 'The new plant: what it costs, who pays, and how many aircraft it needs', 'CZK m. Building about 600 without machines, no builder named, not committed. Building it without orders is a loss; building it for a signed large deal is not optional.')
    m.head(ws, 4, ['']+m.fyl+['Total']); r = 4
    for n in CASES:
        for lab, k in (('spending on the plant', 'capex_plant_d'), ('aircraft delivered', 'u_all'), ('cash after advances and loans', 'cash_free'), ('new loan drawn less repaid', None), ('shares sold', 'raise_x')):
            r += 1; m.put(ws, r, 1, f'{n}: {lab}')
            for y in range(m.Y): m.put(ws, r, 2+y, '='+(m.ref(n, k, 'fy', y) if k else m.ref(n, 'draw_plant', 'fy', y)+'-'+m.ref(n, 'repay_plant', 'fy', y)), 'm')
            if k in ('capex_plant_d', 'raise_x'): m.put(ws, r, 2+m.Y, f'=SUM(B{r}:{L(1+m.Y)}{r})', 'm', bold=True)
    r += 2; m.sec(ws, r, 'If it is built with no large order: the full cost, before the 50% chance', 8); b = r; w = f"Base!$D${m.sr['wacc']}"; t = f"Base!$D${m.sr['tax_rate']}"
    for i, (lab, v, f, why) in enumerate([('Building', FV('plant_build'), 'm0', OCT), ('Machines (August 2026 figure; the October report says it is still to be set)', FV('plant_tech'), 'm0', H26+' ; '+WD2), ('Spent evenly over 2027 and 2028: present value of cost', f'=(B{b+1}+B{b+2})/2*(1/(1+{w})^0.5+1/(1+{w})^1.5)', 'm0', ''), ('Present value of tax relief, 30-year life', f'=(B{b+1}+B{b+2})/30*{t}*(1-(1+{w})^-30)/{w}/(1+{w})^1.5', 'm0', JUDG), ('Loss per share if the extra space is never used', f"=(B{b+3}-B{b+4})/{m.named['sh_fd']}", 'px', ''),
            ('Extra aircraft a year, for 20 years from 2029, to earn it back', f"=(B{b+3}-B{b+4})/({m.ref('Base','p_big','fy',3)}*(1-{m.ref('Base','m_big','fy',3)}-{m.ref('Base','v_sell','fy',3)})*(1-{t})*(1-(1+{w})^-20)/{w}/(1+{w})^2)", 'm', 'After materials, selling costs and tax, before any extra staff')]):
        m.put(ws, b+1+i, 1, lab, bold=i > 3); m.put(ws, b+1+i, 2, v, f, None if isinstance(v, str) else '0000FF', bold=i > 3); m.put(ws, b+1+i, 3, why)
    r = b+8
    for x in ['Capacity today is put at 50 to 70 aircraft a year. The most ever delivered is 33. So the base case never needs the plant. It still counts an even chance that management builds all of it, with half of a 300 loan and half of 15 a year in running cost.', 'The bear case has management start on its own timetable in January 2027 without an order, then stop. That money is lost.',
              'The bull case starts after deal A is signed in 2027. The loan keeps customer advances out of the building bill.']: r += 1; m.put(ws, r, 1, x)
    ws.column_dimensions['A'].width = 68
    for i in range(2, 14): ws.column_dimensions[L(i)].width = 11

CTRL = [('CSG, Czech defence group', 'EUR', 11900, 1.70, 6.56, .15), ('Colt CZ, Czech firearms and ammunition', 'CZK', 75840, 2.45, 11.07, .24), ('Dassault Aviation, French aircraft', 'EUR', 18710, 2.11, 13.51, .22), ('Theon, Greek night vision', 'EUR', 3700, 6.77, 25.60, .30), ('Kongsberg, Norwegian missiles and systems', 'NOK', 354520, 9.03, 39.66, .46)]
OTHER = [('Avon Technologies, UK protection gear', 'GBP', 796, 2.99, 17.73, .82), ('RENK, German gearboxes', 'EUR', 4290, 3.02, 18.41, .77), ('Chemring, UK flares and explosives', 'GBP', 1820, 3.45, 20.02, .81), ('Invisio, Swedish headsets', 'SEK', 9490, 4.66, 22.66, .99), ('MilDef, Swedish field computers', 'SEK', 14590, 4.95, 24.30, .89), ('Exail, French sea drones', 'EUR', 2100, 3.94, 31.71, .58), ('Exosens, French sensors', 'EUR', 3690, 7.31, 33.63, .64), ('Bittium, Finnish radios', 'EUR', 1330, 9.83, 43.36, .52)]
def peersets(m, ws):
    m.title('PeerSets', 'Which peers set the exit multiple, and what other sets would give', 'Trailing multiples, StockAnalysis, 24 December 2026. European makers of defence hardware with an EBITDA margin above 10%, and either most shares not trading freely or a value under EUR 5bn.')
    m.head(ws, 4, ['Company', 'EV / sales', 'EV / EBITDA', 'Shares that trade freely']); r = 4
    def grp(t, rows):
        nonlocal r; r += 1; m.sec(ws, r, t, 4); a = r+1
        for n, cu, ev, s, e, fl in rows: r += 1; m.put(ws, r, 1, n); [m.put(ws, r, 2+j, z, 'p' if j == 2 else 'x', '0000FF') for j, z in enumerate((s, e, fl))]
        r += 1; m.put(ws, r, 1, 'Middle of the set', bold=True); [m.put(ws, r, 2+j, f'=MEDIAN({L(2+j)}{a}:{L(2+j)}{r-1})', 'p' if j == 2 else 'x', bold=True) for j in range(3)]; return r
    c = grp('Most shares held by one owner or not trading (used)', CTRL); o = grp('Smaller companies with shares that trade freely (cross-check)', OTHER)
    r += 1; al = r; m.put(ws, r, 1, 'Middle of all 13', bold=True); m.put(ws, r, 3, f'=MEDIAN(C{c-5}:C{c-1},C{o-8}:C{o-1})', 'x', bold=True)
    r += 2; m.sec(ws, r, 'From the peers to my exit multiple', 4); b = r
    for i, (lab, v, f, why) in enumerate([('Middle of the controlled group', f'=C{c}', 'x', 'Primoco has a 50.5% holder. Control is already in this group, so it is not cut again'), ('Cut for size', .15, 'p', 'Wood, page 31, for size and thin trading together'), ('Cut for one product and no orders beyond the year', .15, 'p', 'Judgment. The peers have several products and order books that cover years'), ('Result', f'=B{b+1}*(1-B{b+2})*(1-B{b+3})', 'x', 'My own multiple: 10x in 2031. Used only as a test: the shared formula sets what I use, see MultipleCheck')]):
        m.put(ws, b+1+i, 1, lab, bold=i == 3); m.put(ws, b+1+i, 2, v, f, None if isinstance(v, str) else '0000FF', bold=i == 3); m.put(ws, b+1+i, 3, why)
    r = b+6
    m.head(ws, r, ['What each set would make the shares worth', *CASES, 'Weighted']); x = lambda n, k: m.ref(n, k, 'fy', 5); s = lambda n, k: f'{n}!$D${m.sr[k]}'
    for lab, mu in (('Mine', None), ('Middle of the controlled group, no cuts', f'$C${c}'), ('Middle of all 13, no cuts', f'$C${al}')):
        r += 1; m.put(ws, r, 1, lab)
        for j, n in enumerate(CASES):
            v = m.val(n, 'val')
            if mu and n != 'Bear': v = f"{m.val(n,'val')}+{s(n,'w_exit')}*(MAX(0.01,({mu}*MAX(0,{x(n,'ebitda_adj')})+{x(n,'cash_free')})/{x(n,'sh')})/(1+{s(n,'wacc')})^{m.val(n,'y5')}-{m.val(n,'pvexit')})"
            m.put(ws, r, 2+j, '='+v, 'px')
        m.put(ws, r, 5, '='+'+'.join(f"{s(n,'prob')}*{L(2+j)}{r}" for j, n in enumerate(CASES)), 'px', bold=True)
    r += 1
    for q in ['The first version used only CSG and Colt CZ. Two companies are too few, and both sit at the low end of European defence.', 'Left out: Steyr Motors and W5 Solutions (EBITDA margin under 5%, so the multiple means little), Hensoldt, Saab, Leonardo and Babcock (large, shares trade freely), Norbit (mostly sea sensors), Drone Volt (loss-making), US companies.', 'All of these multiples come from a year of high defence prices. If they fall by 2031, my multiples are too high.']: r += 1; m.put(ws, r, 1, q)
    ws.column_dimensions['A'].width = 62
    for c in 'BCDE': ws.column_dimensions[c].width = 14

def industry(m, ws):
    """The industry ratio: what named peers sell for today against the shared formula. From data/processed/industry_peers.csv."""
    import csv
    m.title('IndustryPeers', 'Industry ratio: what peers sell for today, against the shared formula', 'Peers are every one this file named before 26 December 2026, written down before any ratio was computed. Those that report only materials as cost of sales are cut to full cost the way I cut Primoco.')
    m.head(ws, 4, ['Peer', 'EV / sales', 'Growth this year', 'Growth next year', 'Gross margin', 'Operating margin', 'Formula', 'Ratio', 'Source and note']); q = lambda x, a, b: f'MAX({a},MIN({b},{x}))'
    rows = list(csv.reader(open(P/'industry_peers.csv')))[1:]; n = len(rows)
    for i, x in enumerate(rows):
        r = 5+i; m.put(ws, r, 1, x[0]); [m.put(ws, r, 2+j, float(v), 'x' if j == 0 else 'p1', '0000FF') for j, v in enumerate(x[1:6])]
        m.put(ws, r, 7, f"=MIN(12,1.55*EXP(2.4*({q(f'C{r}',-.2,.6)}+2*{q(f'D{r}',-.2,.6)})/3+1.5*({q(f'E{r}',.2,.7)}-0.2)+1.75*{q(f'F{r}',0,.3)}))", 'x'); m.put(ws, r, 8, f"={q(f'B{r}',.2,40)}/G{r}", 'n2'); m.put(ws, r, 9, x[6]+', opened '+x[7]+('. '+x[8] if x[8] else ''))
    r = 6+n; m.put(ws, r, 1, 'Middle ratio', bold=True); m.put(ws, r, 8, f'=MEDIAN(H5:H{4+n})', 'n2', bold=True); m.put(ws, r+1, 1, 'Times this, for every sale multiple (power one third)', bold=True); m.put(ws, r+1, 8, f'=MAX(0.5,MIN(2,H{r}))^(1/3)', 'n2', bold=True); m.X = getattr(m, 'X', {}); m.X.update(ind_q=f'IndustryPeers!$H${r}', ind_f=f'IndustryPeers!$H${r+1}')
    m.put(ws, r+3, 1, 'Only part of a gap lasts five years, so the ratio counts to the power one third. The evidence is thin: seven industry groups, and about 1% better accuracy (screen/frontier/multiples.md, section 8).')
    ws.column_dimensions['A'].width = 48; ws.column_dimensions['I'].width = 110
    for c in 'BCDEFGH': ws.column_dimensions[c].width = 14

def multcheck(m, ws):
    """Sale multiples from the shared formula, rebuilt here from the live numbers of each case."""
    m.title('MultipleCheck', 'Sale multiples: enterprise value / sales, from the shared formula', 'Middle = 1.55 x e^(2.4 x growth + 1.5 x (gross margin - 20%) + 1.75 x operating margin), fitted on 1,864 past prices of 336 US companies outside drugs (screen/frontier/multiples.md, section 8; shared/scripts/fair_multiple.py). It explains about a third of the spread.')
    r = 4; F = lambda x, a, b: f'MAX({a},MIN({b},{x}))'; ok = []
    for y, z in ((5, 6), (10, 10)):
        m.head(ws, r, [f'{m.fyl[y]}', *CASES, 'Note']); R = lambda n, k, q=y: m.ref(n, k, 'fy', q); a = r+1
        rows = [('Sales growth, that year', [f"={R(n,'rev')}/{R(n,'rev',y-1)}-1" for n in CASES], 'p1', 'Counts one third'), ('Sales growth, the year after', [f"={R(n,'rev',z)}/{R(n,'rev',z-1)}-1" for n in CASES], 'p1', 'Counts two thirds' if y == 5 else 'The model ends here, so the same year again'),
            ('Gross margin, reported basis', [f"={R(n,'gp')}/{R(n,'rev')}" for n in CASES], 'p1', 'Revenue less materials: the only cost of sales Primoco reports'), ('Gross margin, full cost of making the product', [f"={c}{a+2}-(B31*B34/B35/B32*m_opex+{R(n,'dep_core')}+{R(n,'dep_plant')}+m_pl)/{R(n,'rev')}".replace('B31*B34/B35/B32', '$B$34*$B$36/$B$35/$B$37').replace('m_opex', R(n,'opex')).replace('m_pl', R(n,'opex_plant')) for c, n in zip('BCD', CASES)], 'p1', 'Less factory staff, depreciation of works and plant, and running cost of the plant. Lines below'), ('Operating margin, after stock pay and depreciation', [f"={R(n,'ebit')}/{R(n,'rev')}" for n in CASES], 'p1', 'A loss counts as zero'),
            ('Lower quartile', [f'=IF({c}{a+4}>=0.05,0.73,0.61)*{c}{a+6}' for c in 'BCD'], 'x', ''), ('Middle', [f"=MIN(12,MIN(12,1.55*EXP(2.4*({F(f'{c}{a}',-.2,.6)}+2*{F(f'{c}{a+1}',-.2,.6)})/3+1.5*({F(f'{c}{a+3}',.2,.7)}-0.2)+1.75*{F(f'{c}{a+4}',0,.3)}))*{m.X['ind_f']})" for c in 'BCD'], 'x', 'Times the industry ratio to the power one third (IndustryPeers tab)'), ('Upper quartile', [f'=IF({c}{a+4}>=0.05,1.4,1.63)*{c}{a+6}' for c in 'BCD'], 'x', ''),
            ('Share of the middle I use', [.8, 1, 1], 'n2', 'Bear 0.8: Primoco earns money today'), ('What the rule gives', [f'={c}{a+6}*{c}{a+8}' for c in 'BCD'], 'x', ''), ('What the model uses', [f"={m.val(n,'e%d' % y)}/{R(n,'rev')}" for n in CASES], 'x', 'Typed in Inputs as a multiple of EBITDA (base, bull) or of sales (bear)')]
        if y == 5: rows += [('My own multiple from named peers', [None, f"=10*{R('Base','ebitda_adj')}/{R('Base','rev')}", f"=10*{R('Bull','ebitda_adj')}/{R('Bull','rev')}"], 'x', '10 times EBITDA, from five European defence makers (PeerSets tab). Used only as a test'), ('What I used before 26 December 2026', [.5, f"=10*{R('Base','ebitda_adj')}/{R('Base','rev')}", f"=10*{R('Bull','ebitda_adj')}/{R('Bull','rev')}"], 'x', '')]
        for i, (lab, vs, f, w) in enumerate(rows):
            m.put(ws, a+i, 1, lab, bold=i in (6, 10))
            for j, v in enumerate(vs):
                if v is not None: m.put(ws, a+i, 2+j, v, f, '0000FF' if isinstance(v, (int, float)) else None, bold=i in (6, 10))
            m.put(ws, a+i, 5, w)
        ok += [f'ABS(MultipleCheck!{c}{a+9}-MultipleCheck!{c}{a+10})<0.01' for c in 'BCD']; r = a+len(rows)+1
    m.sec(ws, 33, 'Factory staff as a share of fixed cost', 5)
    for i, (lab, v, w) in enumerate([('Production workers and aircraft mechanics', 25, 'Company answers to shareholders, June 2025: "more than 25"; '+QA), ('People employed on average, 2025', 41, 'Annual report 2025, note 27; '+AR25), ('Staff cost, last 12 months', 78.5, 'accounts.csv'), ('Fixed cost, last 12 months', 117, 'See the reason for Fixed cost on Inputs')]): m.put(ws, 34+i, 1, lab); m.put(ws, 34+i, 2, v, 'm', '0000FF'); m.put(ws, 34+i, 5, w)
    m.put(ws, 38, 1, 'Share of fixed cost', bold=True); m.put(ws, 38, 2, '=B34/B35*B36/B37', 'p', bold=True); m.put(ws, 38, 5, 'By head count, so a little high if factory pay is under the average')
    r = 41; ok2 = []; m.sec(ws, r, 'New shares: sold at the lower of the share price path and what the case itself is worth, so a sale adds no value', 5)
    for y, mk in zip((2,), ((0.561, 0.959, 1.919),)):               # price path before the limit, as a multiple of today's price
        r += 1; m.head(ws, r, [f'{m.fyl[y]}', *CASES, 'Note']); S = lambda n, k: f"{n}!$D${m.sr[k]}"; R = lambda n, k: m.ref(n, k, 'fy', y); a = r+1
        rows = [('Share price path', [f"={x}*{m.G['price']}" for x in mk], 'px', 'Drawn through the case\'s own year-5 and year-10 prices'), ('What the case is worth then', [f"={m.val(n,'val')}*(1+{S(n,'wacc')})^(({n}!{L(m.col['fy',y])}$5-{m.G['valdate']})/365.25)" for n in CASES], 'px', 'Value per share today, grown at the discount rate'), ('Price the new shares get', [f'=MIN({c}{a},{c}{a+1})' for c in 'BCD'], 'px', 'The lower of the two'),
            ('Money raised', [f"={R(n,'raise_s')}" for n in CASES], 'm', ''), ('Shares sold (m)', [f'={c}{a+3}/{c}{a+2}' for c in 'BCD'], 'n2', ''), ('Shares given to staff (m)', [f"={R(n,'sbc')}*{S(n,'sbc_dil')}/{c}{a}" for c, n in zip('BCD', CASES)], 'n2', 'At the share price path: they are not sold'), ('Average price of all new shares', [f"=IF({c}{a+3}=0,{c}{a},({c}{a+3}+{c}{a+5}*{c}{a})/({c}{a+4}+{c}{a+5}))" for c in 'BCD'], 'px', ''), ('Price the model uses', [f"={R(n,'px')}" for n in CASES], 'px', 'Typed in Inputs as a multiple of today\'s price')]
        for i, (lab, vs, f, w) in enumerate(rows):
            m.put(ws, a+i, 1, lab, bold=i in (2, 7)); m.put(ws, a+i, 5, w)
            for j, v in enumerate(vs): m.put(ws, a+i, 2+j, v, f, bold=i in (2, 7))
        ok2 += [f'ABS(MultipleCheck!{c}{a+7}/MultipleCheck!{c}{a+6}-1)<0.02' for c in 'BCD']; r = a+len(rows)
    m.checks.append(('MultipleCheck: new shares are sold no higher than the case is worth', f"=AND({','.join(ok2)})"))
    m.checks.append(('MultipleCheck: every sale multiple equals the shared formula', f"=AND({','.join(ok)})"))
    ws.column_dimensions['A'].width = 52; ws.column_dimensions['E'].width = 100
    for c in 'BCD': ws.column_dimensions[c].width = 14

def whatif(m, ws):
    m.title('WhatIf', 'One change at a time, whole model rerun', 'CZK per share. Written by sensitivity.py, which reruns every formula with the change. Rebuild after running it again.')
    p = P/'reruns.json'; m.head(ws, 4, ['Change', *CASES, 'Weighted', 'Fair value with the big idea', 'Start buying, top', 'Start buying, bottom', 'Signal at today\'s price'])
    if p.exists():
        for i, x in enumerate(json.loads(p.read_text())['rows']):
            m.put(ws, 5+i, 1, x['label'], bold=i == 0); [m.put(ws, 5+i, 2+j, z, 'px') for j, z in enumerate(x['cases']+[x['weighted'], x['fair'], x['start'][1], x['start'][0]])]; m.put(ws, 5+i, 9, x.get('signal', ''))
    ws.column_dimensions['A'].width = 84
    for c in 'BCDEFGH': ws.column_dimensions[c].width = 15

def liquidity(m, ws):
    m.title('Trading', 'How much can you own, and what thin trading should cost', 'The project-wide buying rule is not changed. This tab only shows what the rule leaves out.')
    m.head(ws, 4, ['', 'Value', 'Source']); usd = FV('usdczk'); r = 4; X = {}
    for k, lab, v, f, why in (('a20', 'Traded value a day, 20 days (CZK m)', FV('adv_20d'), 'n2', 'facts.csv'), ('a63', 'Traded value a day, 63 days (CZK m)', FV('adv_63d'), 'n2', 'facts.csv'), ('fx', 'CZK per US dollar', usd, 'n2', FACT['usdczk']['source_url']), ('sh', 'Share of trading you can be without moving the price', .20, 'p', JUDG+'. A common limit'), ('days', 'Trading days you accept to get out', 20, 'i', JUDG+'. One month')):
        r += 1; X[k] = f'$B${r}'; m.put(ws, r, 1, lab); m.put(ws, r, 2, v, f, '0000FF'); m.put(ws, r, 3, why)
    r += 2; m.head(ws, r, ['Largest position you can leave in that time', 'At the 20-day pace', 'At the 63-day pace'])
    r += 1; m.put(ws, r, 1, 'CZK m', bold=True); m.put(ws, r, 2, f"={X['a20']}*{X['sh']}*{X['days']}", 'm'); m.put(ws, r, 3, f"={X['a63']}*{X['sh']}*{X['days']}", 'm'); r += 1; m.put(ws, r, 1, 'US$ thousands', bold=True); m.put(ws, r, 2, f"=B{r-1}/{X['fx']}*1000", 'm0'); m.put(ws, r, 3, f"=C{r-1}/{X['fx']}*1000", 'm0')
    r += 1; m.put(ws, r, 1, 'Days to sell US$1 million at that pace'); m.put(ws, r, 2, f"={X['fx']}/({X['a20']}*{X['sh']})", 'n0'); m.put(ws, r, 3, f"={X['fx']}/({X['a63']}*{X['sh']})", 'n0')
    r += 2; m.head(ws, r, ['Price to pay after a cut for thin trading', 'Fair value', 'Top of the start range'])
    for c in (0, .10, .15, .20): r += 1; m.put(ws, r, 1, c, 'p', '0000FF'); [m.put(ws, r, 2+j, f'=INDEX(BuyZone!{C}$1:{C}$60,MATCH("{k}",BuyZone!$A$1:$A$60,0))*(1-$A{r})', 'px') for j, (C, k) in enumerate((('C', 'Fair value, counting my odds of the big idea'), ('D', 'START BUYING')))]
    m.put(ws, r+2, 1, 'Wood takes 15% off its target for small size and thin trading (initiation note, page 31). That is my middle case. The published ranges do not include it.')
    ws.column_dimensions['A'].width = 62; ws.column_dimensions['B'].width = 20; ws.column_dimensions['C'].width = 26

def net_advances(m):
    """The engine counts all cash in the year-5 and year-10 sale value. Customer advances are aircraft still owed, so take them off there too, on the case sheets and on BuyZone."""
    d, a = m.R['debt'], m.R['cl']; n = 0
    for s, cells in [(m.sheets[x], [m.A[x][k].replace('$', '') for k in ('p5', 'p10')]) for x in CASES]+[(m.sheets['BuyZone'], None)]:
        for c in ([s[x] for x in cells] if cells else [c for row in s.iter_rows() for c in row]):
            if isinstance(c.value, str) and c.value.startswith('='):
                new = re.sub(rf"-((?:\w+!)?)([A-Z]+){d}(?!\d)", lambda z: f'{z[0]}-{z[1]}{z[2]}{a}', c.value); n += new != c.value; c.value = new
    assert n == 6+9+1, f'net_advances changed {n} cells'

def breakup(m, si):
    c = L(m.col['fy', 2]); x = lambda k: f'{c}{m.pos[k]}'; sc = lambda k: f'$D${m.sr[k]}'
    return f"=MAX(0.01,({x('cash')}-{x('cl')}-{x('debt')}+{sc('bu_ar')}*{x('ar')}+{sc('bu_inv')}*{x('inv')}+{sc('bu_ppe')}*{x('ppe')}-{x('ap')}-{x('ocl')})/{x('sh')})/(1+{sc('wacc')})^(({c}$5-{m.G['valdate']})/365)"

# ---------------------------------------------------------------- assumptions
def config():
    H, src = history(); q = H['Q']['2026-09-30']; date, price = market.close('PRIUA')
    B3 = lambda be, ba, bu: {'Bear': be, 'Base': ba, 'Bull': bu}; gr = lambda x0, g, n=10: [round(x0*(1+g)**i, 2) for i in range(n)]
    ser = []
    def s(k, lab, u, f, v, why, source=JUDG, *seed): ser.append((k, lab, u, f, v, why, source, *seed))
    # ---- aircraft
    s('u_bk', 'Signed backlog: aircraft delivered', '#', 'm', B3([18]+[0]*10, [18]+[0]*10, [18]+[0]*10), ['As base. No source says that the December aircraft will be late', '2 in October, 12 in November, 4 in December. Management has missed order targets every year, but once aircraft were signed and built they shipped: the 12 due in August did', 'As base'], OCT)
    s('u_aid', 'Ordinary orders: government aid for Ukraine and similar', '#', 'm', B3([0, 2]+[0]*9, [0, 5, 7, 6, 5, 5, 4, 4, 3, 3, 3], [0, 6]+[8]*9),
      ['The war stops, or it goes on and donors buy interceptors and cheap drones instead. Either way this line ends in 2027. A sourced fact stands behind it: 57% to 65% of past deliveries were aid, and no batch dated 2026 was found', '39 to 45 of the 69 aircraft delivered in 2022 to 2024 were aid, about 14 a year. No aid batch dated 2026 was found. I allow about a third to half of the old pace, fading as cheap interceptors make slow drones easier to shoot down', 'Aid stays at about half its 2022 to 2024 pace, or European armies buy the same number for themselves'], 'data/research.md sections G and I')
    s('u_oth', 'Ordinary orders: border, coast, airport, other military', '#', 'm', B3([0, 5, 6.15, 7.3, 8.45, 9.6, 9.6]+[10.97]*4, [0, 10, 12, 13, 14, 15, 16, 17, 17, 18, 19], [0, 16, 20, 24, 27, 30, 32, 34, 36, 38, 40]),
      ['5 in 2027, because two aircraft were signed in nine months of 2026 and none since. Then even steps to 9.6 in 2031. That is what the worst third of past earners did (sales 1.4 times the start) without the aid share: 566 x 1.4 x (1 - 61%) = 309 of sales. Review of the bear, 26 December 2026', 'Past pace, 2022 to 2026: 7 to 16 aircraft a year, middle 11 (Orders tab). It starts at 10 because nothing is signed for 2027. It then adds about one a year, from two sources: new users since the NATO certificate of March 2025 (Spain, airport checks, fire service), and from about 2033 replacement of the 7 to 16 a year sold since 2022', 'With aid this reaches 38 in 2031, against a record 33 delivered (2023) and 42 signed (2025). A signed 100-aircraft deal is the reference other states wait for'], WD+' p6 and p26 ; '+OCT)
    s('p_ord', 'Price per aircraft, ordinary orders (with sensors, ground station, training)', '$m', 'm', B3([28.6]+gr(27.5, .02), [28.6]+gr(27.5, .02), [28.6]+gr(28.5, .03)), ['As base. I found no price cut', 'The 12 delivered in August brought 27.5 each. The late 2025 order was about EUR 1.1M (27). Then 2% a year', 'More civil work such as airport checks, at EUR 1.25M to 2.0M each'], Q3)
    s('shA', 'Large deal A: share of aircraft delivered in the year, if signed', '%', 'p', B3([0]*11, [0, 0, .15, .30, .30, .25, 0, 0, 0, 0, 0], [0, .04, .22, .28, .28, .18, 0, 0, 0, 0, 0]), ['Not signed', 'If signed, then late in 2027. Management calls 2027 and 2028 the window and gives no date', 'Signed around the middle of 2027. First aircraft come from stock, the rest from the present works until the plant opens'], Q3+' p6')
    s('shB', 'Large deal B: share of aircraft delivered in the year, if signed', '%', 'p', B3([0]*11, [0, 0, 0, .10, .30, .30, .30, 0, 0, 0, 0], [0, 0, 0, .10, .25, .35, .30, 0, 0, 0, 0]), ['Not signed', 'If signed, then in 2028', 'Signed in 2028, at half the odds or half the size'], Q3+' p6')
    s('u_fo', 'Repeat orders from large customers', '#', 'm', B3([0]*11, [0]*6+[1, 2, 2, 3, 3], [0]*6+[8, 15, 18, 20, 22]), ['None', 'Replacement of about a tenth of the expected large fleet each year', 'Replacement of 10% to 15% of 150 aircraft a year'], JUDG)
    s('p_big', 'Price per aircraft, large deals', '$m', 'm', B3([24.5]*11, [24.5, 24.5]+gr(24.5, .01, 9), [24.5, 25.0]+gr(25.0, .015, 9)), ['Not used', 'Two deals "exceeding EUR 100 million" each for up to 200 aircraft together: about EUR 1.0M each, at 24.47 CZK per euro. Large orders have been cheaper: EUR 0.75M for 24 in 2024', 'A little above'], OCT)
    s('svc_r', 'Service revenue per aircraft in use', '$m', 'n2', B3([.05]+[.26]*10, [.05, .25, .28, .31, .34, .37, .40, .43, .46, .48, .50], [.06, .28, .34, .42, .50, .58, .65, .72, .78, .84, .90]), ['Stays at the 2025 level of 0.26', 'About 0.26 in 2025: 21.0 over about 80 aircraft in use. A broker was told spares run at 15% of price a year (about 4 each). Reported sales show nothing like it, so I stay near the accounts. First column is one quarter', 'The new training centre and more civil users'], AR25+' p48')
    # ---- costs
    s('m_air', 'Materials, % of ordinary aircraft revenue', '%', 'p', B3([.54]+[.51]*10, [.54]+[.49]*10, [.51]+[.46]*10), ['Stays at the 51% of the latest batch (third quarter of 2026). Fourth quarter as base', '41% in 2023, 44% in 2024, 36% in 2025, 41% in nine months of 2026, but 51% in the third quarter, when 12 aircraft of the big contract shipped. The fourth quarter ships 12 more of the same and 6 with costly airport equipment, so 54%. From 2027 I use 49%. All deliveries since January 2025, without two odd quarters (Q4 2025 and Q1 2026: four aircraft, 235 of sales, 20% materials), average 46%. The latest batch cost 51%. Parts per aircraft have risen every year, so I go to the middle of the two. A better price per aircraft, a simpler sensor package or parts bought for 100 aircraft at once would lower it', 'The 46% average of the clean batches. Volume buying stops the rise'], 'accounts.csv')
    s('m_big', 'Materials, % of large-deal revenue', '%', 'p', B3([.55]*11, [.52]*11, [.50]*11), 'The same aircraft (about 12.7 of parts) at a lower price', JUDG)
    s('m_svc', 'Materials, % of service revenue', '%', 'p', [.45]*11, 'Not disclosed. Mostly parts and labour; labour sits in overhead', JUDG)
    s('v_sell', 'Sales commissions and other selling cost, % of revenue', '%', 'p', [.05]*11, 'Commissions were 8% of revenue in 2024 and 3% in 2025. Taken out of overhead so it is not counted twice', AR25)
    s('opex', 'Fixed cost: staff, premises, development, rent and the leased plane', '$m', 'm', B3([46, 140, 116.675, 97.85, 90.525, 91.7, 91.7, 95.365, 97.365, 99.365, 101.365], [45, 142, 148, 154, 160, 166, 173, 180, 187, 194, 202], [45, 152, 200, 255, 300, 330, 335, 342, 356, 373, 392]),
      ['Management waits until 2028, then cuts to about 91 by 2030. In 2023 the whole overhead was 72. Each aircraft above 6 to 8 a year adds 4.5, the slope between this case and base in 2031', 'Last twelve months: staff 78.5, services 68.0, other 5.1, together 152. Less commissions (about 28) and what looks like a one-off provision (15), plus lease rent (I use 8 a year. The lease table in the 2025 report shows 5.6 due in 2026, note 27; the published lease payments cannot be used because the 2025 running total falls from 14.9 at nine months to 5.0 at year end), gives about 117. The team was built up during 2026: nine managers, new offices, a training centre. 26.3 of staff cost in the third quarter alone. I take 142 for 2027 and 4% growth a year, about Czech wage growth, because deliveries stay under 35 a year. First column is one quarter', 'Overhead more than doubles by 2031. A firm that delivers 70 aircraft a year needs a second shift, more engineers and field support'], 'accounts.csv')
    s('opex_plant', 'Running cost of the new plant, net of rent saved', '$m', 'm', B3([0]*11, [0, 0, 4]+[7.5]*8, [0]*11), ['Never opens', 'A 50% chance of 15 a year: energy, upkeep, insurance and guards at about 3% of the building, less rent saved in Prague', 'Inside fixed cost above'], JUDG)
    s('oneoff', 'One-off costs', '$m', 'm', B3([0, 0, 10]+[0]*8, [0]*11, [0]*11), ['Staff leaving. No source points to a write-down of stock', 'None', 'None'], JUDG)
    s('sbc_pct', 'Stock compensation as % of revenue', '%', 'p', [0]*11, 'None. The company issues no share awards', H26)
    # ---- capital
    s('capex_core_d', 'Upkeep, tools, software and airfield', '$m', 'm', B3([15, 25, 15]+[12]*8, [18, 35, 36, 38, 40, 42, 44, 46, 48, 50, 52], [18, 42, 52, 62, 70, 76, 70, 70, 74, 78, 82]), ['Cut to the minimum', 'Wood puts upkeep at 10 to 20 in the past and about 40 a year ahead. Nine months of 2026 had 65, mostly the training centre, now open', 'About 3.5% of sales'], WD+' p29')
    s('capex_plant_d', 'New plant', '$m', 'm', B3([5, 120]+[0]*9, [5, 198, 188]+[0]*8, [5, 130, 380, 285]+[0]*7), ['Ground works start in January 2027 as management plans, with no order. They stop within the year and the money is lost', 'A 50% chance that management builds all of it with no large deal (370 in 2027, 375 in 2028), and 50% that it stops at site work (25). For: work is scheduled for January 2027, the June letter calls it an absolute strategic priority, the permit is granted, 7 bids are in, one person controls the vote. Against: the builder was due in August and none is named, a plant near Tashkent was announced and suspended, the site has moved once, and cash does not cover it', 'Starts after deal A is signed and opens in 2029, about a year later than the plan. 800 in all: 600 building, 150 machines (100 was the August figure), 50 overrun'], OCT)
    s('dep_core_r', 'Depreciation rate, existing assets', '%', 'p', [.060]+[.065]*10, 'About 14 a year on 242, of which about 91 is land. Third quarter 2026 charge was 2.5', Q3)
    s('dep_plant_r', 'Depreciation rate, new plant', '%', 'p', [0, 0, 0]+[.05]*8, 'Starts when the plant opens', JUDG)
    s('amort_d', 'Amortisation of software and design rights', '$m a year', 'm', [.7]+[3]*6+[2]*4, '20.5 on the balance sheet. First column is one quarter', Q3)
    s('cash_yield', 'Interest earned on cash', '%', 'p', [.030]+[.025]*10, '7.9 earned in nine months of 2026 on about 290 of average cash. Wood has a Czech ten-year yield of 4.5%', Q3)
    s('eq_raise', 'New shares sold', '$m', 'm', B3([0, 0, 98.99]+[0]*8, [0]*11, [0]*11), ['Takes the count to 1.2 times by 2031, the least the shared rule allows a bear. Sold in 2028, after the plant fails, at what the case is worth, about CZK 105. The chair told the June 2026 meeting that new shares are possible. The money stays as cash', 'None. The count has been 4,708,910 since May 2021: the own record over five years', 'As base'], AGM26)
    s('px_index', 'Share price path used when shares are issued (multiple of today)', 'x', 'n2', B3([1.0, 0.717, 0.188, 0.462, 0.361, 0.297, 0.321, 0.347, 0.374, 0.404, 0.436], [1.0, 0.979, 0.959, 0.939, 0.92, 0.901, 0.991, 1.09, 1.199, 1.319, 1.451], [1.0, 1.407, 1.919, 2.433, 2.949, 3.465, 3.958, 4.521, 5.164, 5.899, 6.738]), 'Only the bear sells shares. Set to follow each case\'s own year-5 and year-10 price. The bear sells at what it is worth, if that is lower (MultipleCheck tab)', JUDG)
    for k, lab, v, why in [
        ('ar', 'Receivables', B3([.03]+[.05]*10, [.03, .05]+[.06]*9, [.03, .09, .10, .10, .10]+[.08]*6), 'Customers pay before delivery, so year ends with nothing on order show almost none: 0.4 in 2023 and in 2024. December 2025 had 162 because a new order had just been billed. December 2026 has no such order'),
        ('inv', 'Stock and aircraft being built', B3([.18, .60, .55]+[.30]*8, [.18, .36, .32, .29, .28, .27]+[.26]*5, [.18, .34, .28, .24, .23, .22]+[.22]*5), 'Year ends: 10% in 2023, 22% in 2024, 30% in 2025. September 2026: 287, before 18 aircraft leave. The company builds before it sells, so stock stays high when sales fall. In the bear it is back at 30% from 2029, the highest year end so far'),
        ('oca', 'Other current assets', B3([.015]*11, [.015]*11, [.015]*11), '8 in September 2026'),
        ('ap', 'Payables', B3([.03]*11, [.03]*11, [.03]*11), '30 in September 2026, 10 in December 2025'),
        ('cl', 'Customer advances', B3([.02]+[.03]*10, [.03]+[.10]*10, [.03, .35, .32, .28, .22, .15]+[.12]*5), '160 in September 2026. The aircraft behind it ship in the fourth quarter, so it falls to almost nothing unless new orders are signed: 0 in 2023, 15 in 2024. Customers pay half at signing and half before delivery. In the bull case the large deals bring money in early, and it goes out again as they finish'),
        ('ocl', 'Provisions, tax, leases', B3([.035]*11, [.035]*11, [.035]*11), '35 in September 2026, of which 15 is a new provision the company does not explain')]:
        s(k+'_pct', lab+' as % of revenue', '%', 'p', v, why, Q3)
    s('draw_plant', 'New borrowing: plant loan', '$m', 'm', B3([0]*11, [0, 0, 150]+[0]*8, [0, 0, 350]+[0]*8), ['No bank lends to a firm with no orders', 'A 50% chance of a 300 loan against land and building. The chair told the June meeting that a loan or new shares are possible', 'Covers a little under half of the plant, so customer advances are not spent on a building'], AGM26)
    s('repay_plant', 'Repayment: plant loan', '$m', 'm', B3([0]*11, [0]*5+[50, 50, 50, 0, 0, 0], [0]*5+[100, 125, 125, 0, 0, 0]), ['', 'Over three years', 'From delivery cash'], JUDG)
    s('rate_plant', 'Interest rate: plant loan', '%', 'p', [.065]*11, 'Wood puts the cost of new debt at 5.5%. I add a point for one product and one owner', WD+' p32')
    ph = lambda a, b: [1]+a+b
    qin = [('ph_air', 'Share of annual revenue: aircraft', '%', 'p', ph([.08, .22, .20, .50], [.12, .26, .20, .42]), 'Nothing is signed for 2027 and delivery takes 3 to 6 months, so the first half is thin. The fourth quarter was the largest or near it in 2023, 2025 and 2026', WD+' p6'),
           ('ph_big', 'Share of annual revenue: large deals', '%', 'p', ph([0, 0, 0, 1], [.15, .25, .25, .35]), 'Only the bull case has any in 2027', JUDG), ('ph_svc', 'Share of annual revenue: services', '%', 'p', ph([.25]*4, [.25]*4), 'Even', JUDG)]
    c = lambda k, lab, u, f, v, why, so=JUDG: (k, lab, u, f, v, why, so)
    scal = [c('prob', 'Probability', '%', 'p', [.35, .45, .20], 'Bear 35%: two aircraft signed in nine months, nothing known for 2027, the aid buyers have gone quiet, and management says it will start the plant anyway. Against it: in each year from 2022 to 2025 at least 22 were signed in the end. Bull 20%: needs a deal of 100 aircraft signed and delivered in full, twice the largest order book it has ever had. About one claimed aircraft in five has been signed since 2021. The June 2026 letter expected several large contracts this year and none came, which is a reason not to go higher', 'Orders tab'),
        c('wacc', 'Discount rate', '%', 'p', .12, 'Two points above the usual 10% start for a profitable company: one product, a market value of about US$115M and sales that can be zero in a quarter. Wood uses 11.2% and then takes 15% off for size and thin trading. I do not take that off here; the Trading tab shows it', WD+' p31'),
        c('tg', 'Terminal growth', '%', 'p', .025, 'As Wood. Czech ten-year yield 4.5%', WD+' p31'), c('tm', 'Terminal operating margin', '%', 'p', [.1178, .17, .20], 'Bear: its own 2036 margin (12.8%) times 0.92, the step down that base has. Last twelve months 35%, helped by two aircraft sold to Spain at EUR 2M each. CSG and Colt CZ make 22% to 26% before depreciation, about 17% to 20% after. I take the low end for base and the high end for bull', SA+'pra/COLT/statistics/'),
        c('ronic', 'Return on new capital', '%', 'p', [.12, .18, .20], 'Needs little plant until 60 aircraft a year, but a lot of stock'), c('tax_rate', 'Tax rate', '%', 'p', .21, 'Czech company rate. 21.5% was paid on 2025 profit', AR25), c('nol_lim', 'Share of taxable income that losses can offset', '%', 'p', 1, 'Losses carry forward for five years; the bear case uses its own quickly'),
        c('dep_cogs', 'Share of depreciation in cost of revenue', '%', 'p', 0, 'Costs are reported by type; cost of revenue is materials only'), c('am_cogs', 'Share of amortisation in cost of revenue', '%', 'p', 0, 'As above'), c('sbc_cogs', 'Share of stock comp in cost of revenue', '%', 'p', 0, 'None'), c('sbc_rnd', 'Share of stock comp in R&D', '%', 'p', 0, 'None'),
        c('min_cash', 'Minimum cash', '$m', 'm', 50, 'About four months of fixed cost. If cash falls lower the model sells shares'), c('nol0', 'Opening tax losses', '$m', 'm', 0, 'None. Tax is paid in full', AR25),
        c('other_claims', 'Other claims and assets', '$m', 'm', 0, 'Leases (11.7) are left out because rent is in fixed cost. The court case is about a vote, not money. Customer advances are not listed here because the fourth-quarter cash flow already uses them up. In 2031 and 2036 the sale value takes them off: see the CashAndAdvances tab', Q3),
        c('exit_metric', 'Exit multiple basis (1 = EBITDA, 2 = revenue)', '#', 'i', [2, 1, 1], 'Bear EBITDA is too small for a multiple'),
        c('exit_eb5', 'Exit EV / EBITDA, year 5', 'x', 'x', [5, 9.861, 10.134], 'Base 2.43 and bull 3.38 times sales, written as a multiple of EBITDA. That is the middle of past companies with the same growth in 2031 and 2032, gross margin (full cost) and operating margin, by the shared formula, times the industry ratio. My own figure was 10x for both, or 2.5 and 3.3 times sales. It is now only a test. How I got 10x: five European defence makers where most shares do not trade freely, as here: CSG 6.6x, Colt CZ 11.1x, Dassault 13.5x, Theon 25.6x, Kongsberg 39.7x. Middle 13.5x. Less 15% for size (Wood\'s own figure) and 15% for one product with no orders beyond the year: 9.8x, so 10x. The holder is already in the choice of peers, so no further cut for control. The bull gets no more, because 2031 is a peak year for the large deals. Today Primoco trades at 11.3x', 'PeerSets and MultipleCheck tabs; screen/frontier/multiples.md'),
        c('exit_s5', 'Exit EV / revenue, year 5', 'x', 'x', [1.8446, 2, 3], 'Bear only. 0.8 times the formula\'s middle at the bear\'s own growth and margins, as for every company that earns money today. Before 26 December 2026 I used 0.5. Drone Volt, a small loss-making maker, is at 1.2x', 'MultipleCheck tab; screen/frontier/multiples.md; '+SA+'epa/ALDRV/statistics/'), c('exit_eb10', 'Exit EV / EBITDA, year 10', 'x', 'x', [5, 13.677, 13.757], 'Same formula with 2036 growth and margins: 3.2 and 4.7 times sales. Growth is back by then', 'MultipleCheck tab; screen/frontier/multiples.md, section 8'), c('exit_s10', 'Exit EV / revenue, year 10', 'x', 'x', [1.9637, 1.8, 2.5], 'Bear only. Same formula with 2036 numbers, times 0.8'),
        c('div_ps', 'Dividends per share', '$', 'n2', 0, 'None ever paid. The June 2026 meeting voted down CZK 13 a share', AGM26),
        c('bu_ar', 'Break-up: share of receivables collected', '%', 'p', .9, 'Bear only'), c('bu_inv', 'Break-up: share of stock value recovered', '%', 'p', .25, 'Bear only. Finished drones with an export licence problem and few buyers'), c('bu_ppe', 'Break-up: share of land and buildings recovered', '%', 'p', .45, 'Bear only. Land cost 91, an airfield and a half-dug site', QA),
        c('w_dcf', 'Weight: DCF', '%', 'p', [.34, .5, .5], 'Bear leans on what could be recovered'), c('w_exit', 'Weight: year-5 exit', '%', 'p', [.33, .5, .5], 'As above'), c('w_cust', 'Weight: break-up value', '%', 'p', [.33, 0, 0], 'Bear only'),
        c('p_bk', 'Price per aircraft in the signed backlog', '$m', 'm', FV('rpu_backlog'), 'About 515 for 18 aircraft. Six of them carry airport-check equipment', OCT),
        c('pA', 'Chance large deal A is signed, inside this case', '%', 'p', [0, .20, 1], 'Across the cases this makes 29%. With deal B that is 41 of 200 aircraft, 21%. Aircraft signed out of aircraft claimed since 2021: 12% to 31%, middle 20%. It is a weak guide: a share of aircraft is not the chance of one contract', 'Orders tab'), c('nA', 'Aircraft in deal A', '#', 'i', 100, 'Half of "up to 200"', OCT),
        c('pB', 'Chance large deal B is signed, inside this case', '%', 'p', [0, .05, .5], 'Across the cases about 12%. Less likely than A, because both must be won by the same small firm', 'Orders tab'), c('nB', 'Aircraft in deal B', '#', 'i', 100, 'Half of "up to 200"', OCT),
        c('fleet0', 'Aircraft in use, 30 September 2026', '#', 'i', 88, '104 delivered since 2021, less about 15% lost or parked. At least 5 were lost in Ukraine by May 2025; the count is incomplete', 'data/research.md sections B and I'), c('lost', 'Share of the fleet lost or retired each year', '%', 'p', [.12, .08, .08], 'Ukraine losses are higher; civil use is gentler')]
    rows = ['Aircraft delivered', Row('uA', 'Large deal A: chance x size x timing', '#', 'm', d='={s.pA}*{s.nA}*{shA}'), Row('uB', 'Large deal B: chance x size x timing', '#', 'm', d='={s.pB}*{s.nB}*{shB}'), Row('u_big', 'Large deals and repeats', '#', 'm', d='={uA}+{uB}+{u_fo}'), Row('u_ord', 'Ordinary orders', '#', 'm', d='={u_aid}+{u_oth}'),
        Row('u_all', 'All aircraft delivered (first year: fourth quarter only)', '#', 'm', d='={u_bk}+{u_ord}+{u_big}', bold=True), Row('fleet', 'Aircraft in use, year end', '#', 'm', d='={fleet<}*(1-{s.lost})+{u_all}', d0='={s.fleet0}+{u_all}'),
        'Revenue', Row('rev_air_d', 'Ordinary aircraft and backlog', d='={u_bk}*{s.p_bk}+{u_ord}*{p_ord}', ab='seg_air', bold=True), Row('rev_big_d', 'Large deals and repeats', d='={u_big}*{p_big}', ab='seg_big', bold=True), Row('rev_svc_d', 'Services', d='={fleet}*{svc_r}', ab='seg_svc', bold=True),
        'Cross-checks', Row('cash_free', 'Cash after customer advances and loans', d='={cash}-{cl}-{debt}'), Row('eb_pu', 'EBITDA per aircraft delivered', d='={ebitda_adj}/{u_all}'), Row('be_u', 'Aircraft needed to cover fixed cost', '#', 'm', d='=({opex}-{rev_svc_d}*(1-{m_svc}-{v_sell}))/({p_ord}*(1-{m_air}-{v_sell}))')]
    for x in rows:
        if not isinstance(x, str): x.agg = None
    costs = [('air', 'Materials, ordinary aircraft', 'cogs', 'air', 'm_air', None), ('big', 'Materials, large deals', 'cogs', 'big', 'm_big', None), ('svcm', 'Materials, services', 'cogs', 'svc', 'm_svc', None),
             ('sell', 'Commissions and selling cost', 'sga', None, 'v_sell', None), ('fix', 'Fixed cost', 'sga', None, None, 'opex'), ('plantrun', 'Running cost of the new plant', 'sga', None, None, 'opex_plant'), ('one', 'One-off costs', 'other', None, None, 'oneoff')]
    ttm = {k: sum(H['Q'][e][k] for e in ('2025-12-31', '2026-03-31', '2026-06-30', '2026-09-30')) for k in ('rev', 'cogs', 'sga', 'other_opex', 'da')}; t_ebit = ttm['rev']-ttm['cogs']-ttm['sga']-ttm['other_opex']
    link = {'CSG': 'ams/CSG', 'Colt': 'pra/COLT', 'Dassault': 'epa/AM', 'Theon': 'ams/THEON', 'Kongsberg': 'osl/KOG'}
    peers = [(f'{n} ({cu})', n.split()[0].strip(','), ev, round(ev/s), None, round(ev/e), None, SA+link[n.split()[0].strip(',')]+'/statistics/') for n, cu, ev, s, e, fl in CTRL]
    return dict(ticker='PRIUA', name='Primoco UAV', cur='CZK', gaap='IFRS', ppy=4, stub=1, last_actual='2026-09-30', price=round(price, 2), price_date=date, price_src='Prague close, StockAnalysis daily history, shared/data/raw/px_PRIUA.json', fy_label=lambda d: f'FY{d:%y}',
        segments=[('air', 'Aircraft, ordinary orders'), ('big', 'Aircraft, two large deals'), ('svc', 'Services')], hist=H, sources=src, ppe_classes=[('core', 'Existing works, airfield, land', 'declining'), ('plant', 'New plant', 'declining')], debt=[('plant', 'Plant loan')],
        globals=[('open_ppe_core', 'Opening plant and equipment', '$m', q['ppe'], 'm', 'Balance sheet 30 Sep 2026', Q3), ('open_ppe_plant', 'Opening new plant', '$m', 0, 'm', 'The 26 spent on planning so far sits in existing assets', H26), ('open_debt_plant', 'Opening debt', '$m', 0, 'm', 'No bank loans', Q3)],
        scalars=scal, series=ser, qinputs=qin, driver_rows=rows, costs=costs,
        shares=dict(basic=[('Shares on issue', FV('shares')/1e6, '2026-11-15', FACT['shares']['source_url'])], options=[], converts=[], notes=['One class. No options, warrants, convertibles or share pay. No new shares since May 2021.', 'The June 2026 meeting heard that new shares or a loan are possible if cash falls short for the plant.']),
        case_story={'Bear': 'Neither large deal is signed. Aid buying ends. Ordinary deliveries fall to 7 in 2027 and climb back to about 10 a year by 2031. Management starts the plant in January 2027 as planned, stops within the year and loses about CZK 125M. Overhead is cut only in 2028.',
            'Base': 'The 18 signed aircraft ship on time and make 2026 a record. Then sales halve: 15 aircraft in 2027 with no large deal. Border, coast and airport buyers add about one aircraft a year. The large deals count at a 20% and a 5% chance, about 25 aircraft spread over five years. There is an even chance that management builds the whole plant without them.',
            'Bull': 'Deal A (100 aircraft) is signed in mid-2027 and delivered in full by 2031. Deal B counts at half. The plant opens in 2029, paid for with cash and a CZK 350M loan. Ordinary orders return to record levels and stay there.'},
        val_note='DCF and year-5 exit weighted equally (bear: about one third each for DCF, year-5 exit and break-up value). Most value rests on aircraft that nobody has ordered yet.', verdict='Watch', custom_note='Break-up value at end FY28, after customer advances, discounted to today (used in Bear only)', custom_value=breakup,
        extra_tabs={'Orders': orders, 'OneBigQuarter': lumps, 'CashAndAdvances': cashbridge, 'Plant': plant, 'PeerSets': peersets, 'IndustryPeers': industry, 'MultipleCheck': multcheck, 'Trading': liquidity, 'WhatIf': whatif, 'HistTies': ties},
        inputs_note='The FY26 column covers only the fourth quarter. Costs are reported by type, so cost of revenue is materials only and gross margin looks high. EBITDA here is after lease rent, which the company leaves out (about 8 a year).',
        comps_note='The five European defence makers where most shares do not trade freely. They set my exit multiples. Eight more are on the PeerSets tab. Trailing figures from StockAnalysis, in each company\'s own currency. Gross profit was not collected.',
        frontier=dict(title='Europe\'s standard patrol aircraft', story='Every European border force, coast guard and army flies uncrewed patrol aircraft instead of helicopters, and buys a certified one built in Europe. Primoco fills its new plant: 300 aircraft a year.',
            rev=8100, rev_why='300 aircraft (management\'s own capacity for the new plant from 2029) at CZK 25M, the price implied by the two large deals, plus CZK 600M of services on a fleet of about 1,000. That is about US$350M, a sixth of what AeroVironment sells today ('+SA.replace('quote/', 'stocks/')+'avav/statistics/)', margin=.20, margin_why='Judgment. Below today\'s 35%, near what CSG and Colt CZ earn after depreciation',
            mult=13, mult_why='Judgment: about 11x EBITDA, between Colt CZ and Dassault today, and 16x after-tax profit', my_odds=.05, my_odds_why='Judgment. The first-look page used 15%. The record in the dossier is worse than that page knew: a target missed every year from 2020 to 2025, and about one in five claimed aircraft signed. This needs nine times the most it has ever delivered in a year, against rivals with far more money',
            shares=5.2, shares_why='4.7M today. Half a million more at a few times today\'s price would raise about CZK 1B for a second production line. Customer advances pay for most of the rest'),
        reverse=dict(m0=round(t_ebit/ttm['rev'], 3), m0_why='Last twelve months, operating profit over revenue', s2c=2.0, s2c_why='Revenue per crown of new plant and stock. Stock alone runs at about 30% of sales', margins=[.12, .16, .20, .25, .30], verdict=['Is the growth the price needs plausible? At a 20% final margin, sales must grow about 15% a year for ten years, to about CZK 2.3B. That is roughly 80 aircraft a year with services, every year, against a record of 33.',
            'My base case grows about 5% a year from the last twelve months and does not get there. My bull case grows about 17% a year and does, but only with one large deal in full and half of a second.',
            'If the margin stays at 25%, 12% a year is enough. Today it is 35%, on 14 to 16 deliveries at good prices. The last time Primoco sold a large batch cheaply (24 aircraft at EUR 0.75M in 2024) EBITDA was 33% of sales.',
            'Has the company done it? Sales rose from CZK 28M in 2020 to 598M in 2023, then fell for two years to 389M. The rise came from war aid. Nothing signed today repeats it.']),
        peers=peers, comp_gp=round(ttm['rev']-ttm['cogs']), comp_ebitda=round(t_ebit+ttm['da'], 1), comp_src='Last twelve months from Hist_Q. Gross profit is after materials only',
        guidance=[('Revenue', 'FY26', FV('g26_rev_lo'), FV('g26_rev_hi'), FV('wood_rev_2026'), '{rev@fy0}', 'm', 'Nine months of 431 plus 18 signed aircraft at 28.6', FACT['g26_rev_lo']['source_url']), ('Revenue', 'Q4 FY26', 469, 569, None, '{rev@fq0}', 'm', 'Guided year less nine months. The company\'s own figure for the 18 aircraft is about 515', OCT),
            ('EBITDA', 'FY26', FV('g26_ebitda_lo'), FV('g26_ebitda_hi'), FV('wood_ebitda_2026'), '{ebitda_adj@fy0}', 'm', 'Guidance implies 81 to 156 for the fourth quarter on about 515 of revenue, a 16% to 30% margin, when the third quarter made 31%. Management gives no reason. I use a higher material share than in the third quarter and still end near the top', FACT['g26_ebitda_lo']['source_url']),
            ('Revenue', 'FY27', None, None, FV('wood_rev_2027'), '{rev@fy1}', 'm', 'Wood has 50 aircraft in 2027 and wrote on 1 September that none was contracted. I have 15', WD), ('EBITDA', 'FY27', None, None, FV('wood_ebitda_2027'), '{ebitda_adj@fy1}', 'm', 'Same reason. Fixed costs do not fall with sales', WD), ('Net profit', 'FY27', None, None, 360, '{ni@fy1}', 'm', 'As above', WD+' p28'),
            ('EPS (CZK)', 'FY27', None, None, FV('wood_eps_2027'), '{eps@fy1}', 'm', 'As above', WD), ('Capital spending', 'FY27', None, None, 311, '{capex@fy1}', 'm', 'I count the plant at an even chance. Mine costs more: the building has gone from 500 to 600 since', WD+' p29'), ('Revenue', 'FY31', None, None, 2326, '{rev@fy5}', 'm', 'Wood has about 85 aircraft a year from 2029', WD+' p31')],
        unit_econ=[('Aircraft delivered', 'm', '{u_all}'), ('Revenue per ordinary aircraft', 'm', '{p_ord}'), ('EBITDA per aircraft delivered', 'm', '{eb_pu}'), ('Aircraft needed to cover fixed cost', 'm', '{be_u}'), ('Aircraft in use', 'm0', '{fleet}'), ('Share of revenue from large deals', 'p', '{rev_big}/{rev}'), ('Cash after advances and loans', 'm0', '{cash_free}')],
        hist_kpis=[('k_del', 'Aircraft delivered', 'i'), ('k_sold', 'Aircraft sold (contracts signed)', 'i'), ('k_adv', 'Cash less customer advances', 'm')],
        summary_notes=['Published ranges do not include a cut for thin trading. See the Trading tab.', 'Annual accounts are audited. Quarterly figures are not.'])
