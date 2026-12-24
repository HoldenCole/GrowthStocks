"""AST SpaceMobile (ASTS) model configuration. All money in US$ millions, calendar years.
Sources: data/research.md, data/processed/facts.csv, XBRL in shared/data/raw/facts_ASTS.json, 10-Q note pages opened 24 December 2026."""
import csv, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'shared/scripts'))
from modelkit import Row, CASES, L
import history as hx, market
P = Path(__file__).parent/'data/processed'
FACT = {r['id']: r for r in csv.DictReader(open(P/'facts.csv'))}
fv = lambda k: float(FACT['asts_'+k]['value'])
SEC = 'https://www.sec.gov/Archives/edgar/data/1780312/'
Q3 = SEC+'000119312526453759/'; Q2 = SEC+'000119312526342550/'; K25 = SEC+'000178031226000006/asts-20251231.htm'; PRO = SEC+'000149315226052716/form424b5.htm'
REL = 'https://www.sec.gov/Archives/edgar/data/0001780312/000119312526453758/asts-ex99_1.htm'
CALL = 'Q3 2026 call, https://www.webull.com/news/15896365051724800 (secondary transcript)'
FARRAR = 'https://satnews.com/2026/12/08/spacex-is-buying-its-way-into-wireless-carriers-say-few-will-pay-for-satellite-service/'
OMDIA = 'https://omdia.tech.informa.com/pr/2026/mar/smartphone-satellite-direct-to-device-service-revenue-to-approach12-billion-dollars-by-2030'
WHOLE = 'ResearchAndMarkets, October 2026, seen only as a search extract of https://www.foreignpolicyjournal.com/?p=56487 (the page would not open)'
JUNIPER = 'https://techblog.comsoc.org/2026/05/11/analyst-firms-wide-forecasts-for-the-leo-satellite-direct-to-device-d2d-market/'
FCC = 'https://docs.fcc.gov/public/attachments/DA-26-391A1.pdf'
SPX = 'https://www.nextgcomm.com/market-insight-spacex-starlink-q3-2026-results-connectivity-briefing/'
F9 = 'https://keeptrack.space/deep-dive/how-much-does-a-falcon-9-launch-cost'
JUDG = 'Judgment'
QS = {'2024-09-30': 'Q32024', '2024-12-31': 'Q42024', '2025-03-31': 'Q12025', '2025-06-30': 'Q22025', '2025-09-30': 'Q32025', '2025-12-31': 'Q42025', '2026-03-31': 'Q12026', '2026-06-30': 'Q22026', '2026-09-30': 'Q32026'}

def history():
    """Built by hand because the shared mapping misreads three AST tags: revenue (a contract disclosure), short-term investments (a rounded note figure that is
    already inside cash) and operating loss (not tagged). Every total is asserted against XBRL."""
    F = hx.load('ASTS'); H = {'A': {}, 'Q': {}}; src = []
    def stock(tags, e, need=False):
        for t in tags:
            c = [r for r in F.get(t, []) if r['end'] == e and 'start' not in r]
            if c: r = max(c, key=lambda r: r['filed']); src.append((t, 'S', e, r['val'], t, r['form'], r['accn'], r['filed'])); return r['val']/1e6
        assert not need, (tags, e); return 0.0
    def ytd(tag, s, e):
        c = [r for r in F.get(tag, []) if r.get('start') == s and r['end'] == e]
        if not c: return None
        r = max(c, key=lambda r: r['filed']); src.append((tag, 'YTD', e, r['val'], tag, r['form'], r['accn'], r['filed'])); return r['val']/1e6
    def flow(tag, e, fr):
        y = e[:4]; s = f'{y}-01-01'
        if fr == 'A': return ytd(tag, s, e) or 0.0
        prev = {'03': None, '06': f'{y}-03-31', '09': f'{y}-06-30', '12': f'{y}-09-30'}[e[5:7]]
        return (ytd(tag, s, e) or 0.0)-((ytd(tag, s, prev) or 0.0) if prev else 0.0)
    for fr, ends in (('A', {'2023-12-31': 'FY2023', '2024-12-31': 'FY2024', '2025-12-31': 'FY2025'}), ('Q', QS)):
        for e, q in ends.items():
            g = lambda k: fv(f'{k}_{q}')/1e3
            o = {}; f = lambda t: flow(t, e, fr)
            rev = f('RevenueFromContractWithCustomerExcludingAssessedTax')
            try: pr, sv = g('rev_products'), g('rev_services'); rev = pr+sv; o.update(seg_phone=0.0, seg_gov=sv, seg_gate=pr)
            except (KeyError, ValueError): rev = {'Q32024': 1.1, 'Q42024': 1.918}[q]
            o['rev'] = rev; da, sbc = g('da'), g('sbc'); ga, rd = g('ga'), g('rd')
            tot = g('opex'); eng = None
            try: eng = g('eng')
            except KeyError: pass
            if eng is None: eng = fv('eng_FY2024')/1e3-sum(fv(f'eng_Q{i}2024')/1e3 for i in (1, 2, 3))
            loss = {'Q22026': 125.958}.get(q, 0.0); cor = tot-eng-ga-rd-da-loss
            o.update(cogs=cor+da, rnd=eng+rd, sga=ga, other_opex=loss, ebit_rep=rev-tot, da=da, sbc=sbc)
            ni = f('ProfitLoss'); tax = f('IncomeTaxExpenseBenefit'); ie = f('InterestExpenseOther') or f('InterestExpenseNonoperating') or f('InterestExpense') or f('InterestExpenseDebt')
            o.update(int_exp=ie, tax=tax, ni_rep=ni, int_inc=ni+tax-(rev-tot)+ie)
            w = [r for t in ('WeightedAverageNumberOfDilutedSharesOutstanding', 'WeightedAverageNumberOfShareOutstandingBasicAndDiluted') for r in F.get(t, []) if r['end'] == e and r.get('start') == (f'{e[:4]}-01-01' if fr == 'A' else {'03': f'{e[:4]}-01-01', '06': f'{e[:4]}-04-01', '09': f'{e[:4]}-07-01', '12': 'x'}[e[5:7]])]
            o['shares_wtd'] = max(w, key=lambda r: r['filed'])['val']/1e6 if w else None
            cfo, cfi, cff = (f('NetCashProvidedByUsedIn'+k+'Activities') for k in ('Operating', 'Investing', 'Financing')); cx = f('PaymentsToAcquirePropertyPlantAndEquipment'); iss = f('ProceedsFromIssuanceOfCommonStock')
            dc = f('CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalentsPeriodIncreaseDecreaseIncludingExchangeRateEffect')
            o.update(cfo=cfo, capex=cx, acq=0.0, cfi_oth=cfi+cx, equity_iss=iss, cff_oth=cff-iss, fx=dc-cfo-cfi-cff, dcash_rep=dc)
            c0 = stock(['CashAndCashEquivalentsAtCarryingValue'], e, True); tc = stock(['CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalentsIncludingDisposalGroupAndDiscontinuedOperations'], e) or c0+stock(['RestrictedCash'], e)
            ca, ta = stock(['AssetsCurrent'], e, True), stock(['Assets'], e, True); ar, inv, ppe = stock(['AccountsReceivableNetCurrent'], e), stock(['InventoryNet'], e), stock(['PropertyPlantAndEquipmentNet'], e, True)
            ig = stock(['IntangibleAssetsNetIncludingGoodwill'], e); rcn = stock(['RestrictedCashNoncurrent'], e)
            cl_, li = stock(['LiabilitiesCurrent'], e, True), stock(['Liabilities'], e, True); ap = stock(['AccountsPayableCurrent'], e)+stock(['AccruedLiabilitiesCurrent'], e)
            dcur, dnc = stock(['LongTermDebtCurrent'], e), stock(['LongTermDebtNoncurrent'], e); cc, cn = stock(['ContractWithCustomerLiabilityCurrent'], e), stock(['ContractWithCustomerLiabilityNoncurrent'], e)
            o.update(cash=tc, ar=ar, inv=inv, oca=ca-(tc-rcn)-ar-inv, ppe=ppe, intang=ig, goodwill=0.0, onca=ta-ca-ppe-ig-rcn, assets_rep=ta, ap=ap, cl=cc+cn, debt=dcur+dnc, ocl=cl_-ap-cc-dcur, oncl=li-cl_-dnc-cn, equity=ta-li)
            if fr == 'Q' and e >= '2025-12-31': o['k_rpo'] = {'2025-12-31': 1200, '2026-06-30': 1200, '2026-09-30': 1300}.get(e)
            H[fr][e] = {k: v for k, v in o.items()}
    KS = {'2024-09-30': 5, '2024-12-31': 5, '2025-03-31': 5, '2025-06-30': 5, '2025-09-30': 5, '2025-12-31': 6, '2026-03-31': 6, '2026-06-30': 9, '2026-09-30': 12}
    for e, n in KS.items(): H['Q'][e]['k_sat'] = n
    for e, n in (('2023-12-31', 0), ('2024-12-31', 5), ('2025-12-31', 6)): H['A'][e]['k_sat'] = n
    seen = set(); src = [s for s in src if not ((s[0], s[1], s[2]) in seen or seen.add((s[0], s[1], s[2])))]
    src += [('Cost of revenue in this workbook = reported cost of revenue + depreciation. Engineering is added to R&D. The BlueBird 7 loss (126.0) is in other operating items', 'A/Q', 'all', 'see text', 'Reclassification', '10-Q/10-K', Q3+'R4.htm', '2026-11-09'),
            ('Satellites in orbit at cost: 235.387 (30 Jun 2026), 506.587 (30 Sep 2026)', 'S', '2026-09-30', '271,200,000 added', 'Property and equipment note', '10-Q', Q3+'R16.htm ; '+Q2+'R16.htm', '2026-12-24'),
            ('Four BlueBirds began depreciating on 1 September; Tim Farrar puts BB8 to 10 near $50M each; $21M to $23M covers direct materials and launch', '', '2026-11', '', 'Press report of the 10-Q and of an analyst estimate', 'secondary', 'https://stocktwits.com/news-articles/markets/equity/asts-stock-analyst-50m-each-3-early-bluebirds-retail-bulls-defend-spending/cNGDXiPR9Js', '2026-12-24'),
            ('New Glenn price estimates $68M to $110M; Vulcan about $110M', '', '2026', '', 'Press and Wikipedia mirrors, no official list price', 'secondary', 'https://wikiwand.com/en/New_Glenn ; https://m.investing.com/news/world-news/vulcan-rockets-debut-brings-longawaited-challenge-to-spacex-dominance-3284537', '2026-12-24'),
            ('Deutsche Bank, 17 November 2026: 4,500 of revenue in 2030, EBITDA margin near 80%, free cash flow positive in 2029, about 4,600 of cash burn before then, target $93. Berenberg, September 2026: 4,500 in 2030. Seen as search extracts; pages would not open', '', '2026-11-17', '', 'Press', 'secondary', 'https://www.advanced-television.com/2026/11/17/bank-ast-spacemobile-revenue-at-4-5bn-by-2030/ ; https://www.advanced-television.com/2026/09/17/berenberg-likes-ast-spacemobile/', '2026-12-24'),
            ('Globalstar takeover by Amazon: about $11.57B, $90 a share', '', '2026-04-14', '', 'Press', 'secondary', 'https://www.fierce-network.com/wireless/amazon-acquire-globalstar-1157-billion', '2026-12-24')]
    src += [(r['description'], '', r['period_or_asof'], r['value']+' '+r['unit'], r['id'], r['type'], r['source_url'], '2026-12-24') for r in FACT.values() if not r['id'].startswith(('asts_px', 'asts_ga_Q', 'asts_rd_Q', 'asts_da_Q', 'asts_sbc_Q', 'asts_cfo_Q'))]
    return H, src

CONV = [('c32', 'Convertible notes 2032 (two issues)', 328.514, 72.07), ('c34', 'Convertible notes February 2034', 1150.0, 79.57), ('c36j', 'Convertible notes January 2036', 1150.0, 96.30), ('c36a', 'Convertible notes April 2036', 1075.0, 116.30)]
PRIN = sum(c[2] for c in CONV); ENG = 4092.497; CARRY = (ENG-420-37.455)/PRIN     # reported debt less UBS and Trinity loans, over principal

# ---------------------------------------------------------------- extra tabs
def freecash(m, ws):
    m.title('FreeCash', 'Which cash is truly free?', 'Reported cash less money already promised. The Japan line and the satellite orders overlap with the fleet AST would build anyway, so the last line is a low-end view, not a forecast.')
    m.head(ws, 4, ['US$m', 'Amount', 'Running total', 'How firm is it?', 'Source']); r = 4
    def row(lab, v, why, src, first=False):
        nonlocal r; r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 2, v, 'm0', '0000FF'); m.put(ws, r, 3, f'=B{r}' if first else f'=C{r-1}+B{r}', 'm0', bold=True); m.put(ws, r, 4, why); m.put(ws, r, 5, src); return r
    row('Cash and restricted cash, 30 September 2026', 3233.48, 'Reported', Q3+'asts-20260930.htm', True)
    row('Locked: backs the UBS loan and other items', -434.569, 'Locked until the 420 loan is repaid (due October 2028)', Q3+'asts-20260930.htm')
    row('Firefly engine licence, cash', -400, 'Contract; closing expected in Q4 2026. I could not confirm payment', Q3+'R27.htm'); a = r
    row('Q4 2026 spending: capex guide midpoint', -450, 'Guidance 400 to 500', CALL); row('Q4 2026 operating cost guide midpoint, before receipts', -135, 'Guidance 130 to 140', CALL); b = r
    row('Firefly services and first engines', -500, 'Contract, three years', Q3+'R27.htm'); row('Ligado and EllioSat closing payments', -65, 'Due if regulators approve; annual fee of at least 80 comes on top', Q3+'R25.htm'); c = r
    row('Satellite parts, gateways, other orders', -850, '840 to 860; can be ended for a fee', Q3+'R20.htm')
    row('Japan: preferred shares in the Rakuten venture', -1400, 'First estimate, three years. Buys satellites from AST itself, and brings a grant of up to 938 with it', PRO); d = r
    r += 2; m.put(ws, r, 1, 'Free after Firefly licence', bold=True); m.put(ws, r, 2, f'=C{a}', 'm0', bold=True); r += 1; m.put(ws, r, 1, 'Free at the end of 2026, before receipts', bold=True); m.put(ws, r, 2, f'=C{b}', 'm0', bold=True)
    r += 1; m.put(ws, r, 1, 'After firm contracts', bold=True); m.put(ws, r, 2, f'=C{c}', 'm0', bold=True); r += 1; m.put(ws, r, 1, 'After every stated plan', bold=True); m.put(ws, r, 2, f'=C{d}', 'm0', bold=True)
    r += 2; m.sec(ws, r, 'What my three cases need from outside, 2026 to 2031', 5); r += 1; m.head(ws, r, ['US$m', *CASES, ''])
    S = lambda n, k: f"SUM({n}!{L(m.col['fy',0])}{m.R[k]}:{L(m.col['fy',5])}{m.R[k]})"
    for lab, f in (('Satellites and launches, before the grant', lambda n: S(n, 'sat_gross')), ('Blacklift, factories and ground', lambda n: S(n, 'capex_oth_d')), ('Japan grant received', lambda n: '-'+S(n, 'grant')), ('Cash used in operations', lambda n: '-'+S(n, 'cfo')), ('New government-backed loans', lambda n: S(n, 'draw_qg')), ('New shares sold', lambda n: S(n, 'raise_x')+'+'+S(n, 'raise_s'))):
        r += 1; m.put(ws, r, 1, lab, bold=lab == 'New shares sold'); [m.put(ws, r, 2+i, '='+f(n), 'm0') for i, n in enumerate(CASES)]
    r += 1; m.put(ws, r, 1, 'Share count, end 2031 (m)', bold=True); [m.put(ws, r, 2+i, '='+m.ref(n, 'sh', 'fy', 5), 'm0') for i, n in enumerate(CASES)]
    r += 1; m.put(ws, r, 1, 'Growth in share count from today'); [m.put(ws, r, 2+i, f"={m.ref(n,'sh','fy',5)}/{m.named['sh_fd']}-1", 'p') for i, n in enumerate(CASES)]
    ws.column_dimensions['A'].width = 58; ws.column_dimensions['B'].width = ws.column_dimensions['C'].width = 16; ws.column_dimensions['D'].width = 80; ws.column_dimensions['E'].width = 70

def satcost(m, ws):
    m.title('SatelliteCost', 'What does one BlueBird cost, launch included?', 'The company says $21M to $23M on average over more than 90 satellites, for direct materials and launch. The accounts show much more so far.')
    m.head(ws, 4, ['Evidence', 'US$m', 'Satellites', 'US$m each', 'Comment', 'Source']); r = 4
    for lab, v, n, why, s in (('Added to "satellites in orbit" in Q3 2026, if it covers BB8 to BB13', 271.2, 6, 'Lowest reading', Q3+'R16.htm ; '+Q2+'R16.htm'), ('Same amount, if it covers only the four that began depreciating (BB6, BB8 to BB10)', 271.2, 4, 'A press report says four satellites began depreciating on 1 September', 'See Sources tab'),
        ('BB8 to BB10, estimate by analyst Tim Farrar', 150, 3, 'Works back from an assumed BB6 value', 'See Sources tab'), ('BB7, flew alone on New Glenn and was lost', 158.4, 1, 'Loss of 126.0 plus 32.4 of insurance', Q3+'R16.htm'), ('Company target, average of more than 90', 1980, 90, 'Middle of 21 to 23', CALL)):
        r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 2, v, 'm', '0000FF'); m.put(ws, r, 3, n, 'i', '0000FF'); m.put(ws, r, 4, f'=B{r}/C{r}', 'm', bold=True); m.put(ws, r, 5, why); m.put(ws, r, 6, s)
    r += 2; m.sec(ws, r, 'Launch price alone', 6)
    for lab, v, n, why, s in (('Falcon 9 list price, three satellites', 74, 3, 'Already above the whole company target', F9), ('Vulcan, five satellites', 110, 5, 'Press estimate of price. A ULA rocket failed on 15 November 2026 with 40 Amazon satellites on board (press extract)', 'See Sources tab'), ('New Glenn, three satellites (next flight)', 110, 3, 'High press estimate', 'See Sources tab'), ('New Glenn, eight satellites', 110, 8, 'Needs a full rocket. Low press estimate of 68 gives 8.5', 'See Sources tab')):
        r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 2, v, 'm', '0000FF'); m.put(ws, r, 3, n, 'i', '0000FF'); m.put(ws, r, 4, f'=B{r}/C{r}', 'm', bold=True); m.put(ws, r, 5, why); m.put(ws, r, 6, s)
    r += 2; m.sec(ws, r, 'Fleet and cost by case', 14); r += 1; m.head(ws, r, ['']+m.fyl)
    for k, lab, f in (('nl', 'Satellites launched', 'i'), ('fl', 'BlueBirds in orbit, year end', 'i'), ('uc', 'Full cost each, launch included', 'm')):
        for n in CASES:
            r += 1; m.put(ws, r, 1, f'{lab}: {n}')
            for y in range(m.Y): m.put(ws, r, 2+y, '='+m.ref(n, k, 'fy', y), f)
    r += 2; m.put(ws, r, 1, 'Average full cost of satellites launched, 2027 to 2036', bold=True)
    for i, n in enumerate(CASES): a, b = L(m.col['fy', 1]), L(m.col['fy', 10]); m.put(ws, r, 2+i, f"=SUMPRODUCT({n}!{a}{m.R['nl']}:{b}{m.R['nl']},{n}!{a}{m.R['uc']}:{b}{m.R['uc']})/SUM({n}!{a}{m.R['nl']}:{b}{m.R['nl']})", 'm', bold=True)
    m.put(ws, r+1, 1, 'Columns: Bear, Base, Bull', italic=True)
    ws.column_dimensions['A'].width = 74; ws.column_dimensions['E'].width = 44; ws.column_dimensions['F'].width = 60

def marketcheck(m, ws):
    m.title('MarketCheck', 'Users, revenue per satellite, capacity and market share', 'Market size: Omdia (retail) and ResearchAndMarkets (what carriers pay suppliers, search extract), both for 2030. Users: Omdia 411M by 2030, Juniper just over 150M by 2031. SpaceX had over 22M monthly phone users in Q3 2026.')
    m.head(ws, 4, ['', *CASES, 'Note']); r = 4
    def row(lab, f, fmt, note='', bold=False):
        nonlocal r; r += 1; m.put(ws, r, 1, lab, bold=bold); [m.put(ws, r, 2+i, f(n), fmt, bold=bold) for i, n in enumerate(CASES)]; m.put(ws, r, 5, note); return r
    R_ = lambda n, k, y: m.ref(n, k, 'fy', y)
    row('Active users a month, 2030 (m)', lambda n: '='+R_(n, 'users', 4), 'm'); row('Share of Omdia\'s 411M users in 2030', lambda n: f"={R_(n,'users',4)}/411", 'p', OMDIA)
    row('Active users a month, 2031 (m)', lambda n: '='+R_(n, 'users', 5), 'm'); row('Share of Juniper\'s 150M users in 2031', lambda n: f"={R_(n,'users',5)}/150", 'p', JUNIPER)
    row('Phone revenue to AST, 2030', lambda n: '='+R_(n, 'rev_phone', 4), 'm0'); row('Share of wholesale market forecast, 2030 (3,790)', lambda n: f"={R_(n,'rev_phone',4)}/3790", 'p', WHOLE); row('Share of retail market forecast, 2030 (12,000)', lambda n: f"={R_(n,'rev_phone',4)}/12000", 'p', OMDIA)
    row('Consensus revenue 2030 as share of the wholesale forecast', lambda n: '=3286.363/3790', 'p', 'Two analysts only. Includes gateways and government work'); row('Net to AST per active user a month, 2030 ($)', lambda n: f"={R_(n,'rev_phone',4)}/{R_(n,'users',4)}/12", 'n2', 'Omdia implies 2.43 at retail')
    row('Active users a month, 2036 (m)', lambda n: '='+R_(n, 'users', 10), 'm'); row('Phone revenue, 2036', lambda n: '='+R_(n, 'rev_phone', 10), 'm0'); row('Wholesale market in 2036 if it grows 15% a year after 2030', lambda n: '=3790*1.15^6', 'm0', JUDG); row('Implied share, 2036', lambda n: f"={R_(n,'rev_phone',10)}/(3790*1.15^6)", 'p')
    for y, lab in ((2, '2028'), (5, '2031'), (10, '2036')):
        row(f'Active users per satellite, {lab} (thousands)', lambda n: f"={R_(n,'users',y)}/{R_(n,'flavg',y)}*1000", 'n0'); row(f'Phone revenue per satellite, {lab} ($m)', lambda n: f"={R_(n,'rev_phone',y)}/{R_(n,'flavg',y)}", 'm')
    row('Most data per US user the fleet can supply, 2036 (GB a month)', lambda n: '='+R_(n, 'gbmax', 10), 'n2', 'A home broadband line uses hundreds. This network can carry messages, calls and light data, not video for everyone')
    u = row('Busiest year: share of US capacity used', lambda n: f"=MAX({n}!{L(m.col['fy',1])}{m.R['util']}:{L(m.lastcol)}{m.R['util']})", 'p', 'Capacity: the company\'s 1M GB a month per satellite with its own chip, a tenth of that for the first 33, a fifth of it over the US (my assumption). A 53-degree orbit has the lower 48 states in view 7% to 8% of the time (my geometry, 20 to 30 degrees above the horizon). A fifth fits if the 1M is earned in the 35% to 40% of each orbit spent over useful land, which is how the company worded it')
    for y, lab in ((4, '2030'), (8, '2034')): row(f'BlueBirds in orbit, end {lab}', lambda n: '='+R_(n, 'fl', y), 'i', 'The FCC wants 124 working by 2 August 2030 and 248 by 2 August 2033 ('+FCC+'). If not, it may cut the licence to the satellites in use, and the bond is lost. Base and bear miss the first date, so both assume an extension or a new licence' if y == 4 else '')
    for i, n in enumerate(CASES): m.checks.append((f'{n}: US phone use fits inside the fleet\'s capacity', f'=MarketCheck!{L(2+i)}{u}<1'))
    r += 2; m.sec(ws, r, 'Convertible notes: which ones become shares?', 5); r += 1; m.head(ws, r, ['Assumed share price at end 2031', *CASES, 'Note']); r += 1; a = r
    m.put(ws, r, 1, 'px_index path x today\'s price'); [m.put(ws, r, 2+i, '='+m.ref(n, 'px', 'fy', 5), 'px') for i, n in enumerate(CASES)]; m.put(ws, r, 5, 'Should be near each case\'s own year-5 price')
    row('Year-5 price in the model', lambda n: '='+m.val(n, 'p5'), 'px')
    for k, lab, p, cp in CONV:
        row(f'{lab}: converts at {cp}', lambda n: f"=IF({m.ref(n,'conv_'+k,'fy',5)}>0,\"Shares\",\"Debt\")", None)
        for i, n in enumerate(CASES): m.checks.append((f'{n}: {lab} treated as shares only above {cp}', f"=(MarketCheck!{L(2+i)}{a}>{cp})=({m.ref(n,'conv_'+k,'fy',5)}>0)"))
    ws.column_dimensions['A'].width = 66; ws.column_dimensions['E'].width = 110
    for x in 'BCD': ws.column_dimensions[x].width = 14

def takeover(m, si):
    """Bear: the notes are worth more than the company. Shareholders are left with a chance that a rich buyer wants the airwaves and pays enough to clear the debt."""
    c = L(m.col['fy', 3]); x = lambda k: f"{c}{m.pos[k]}"; sc = lambda k: f'$D${m.sr[k]}'
    return f"={sc('to_p')}*MAX(0,{sc('to_ev')}+{x('cash')}-{x('debt')})/{x('sh')}/(1+{sc('wacc')})^(({c}$5-{m.G['valdate']})/365)"

WHATIF = json.loads((P/'whatif.json').read_text()) if (P/'whatif.json').exists() else {'one': [], 'pay': []}
def whatif(m, ws):
    m.title('WhatIf', 'What one change does to the value per share', 'STATIC: each line is a full rebuild run on 24 December 2026 at a price of 28.56 (data/processed/whatif.json). A refresh does not update it. To repeat a line, change the input on Inputs.')
    m.head(ws, 4, ['One change at a time. New shares are sold at each run\'s own prices', 'Bear', 'Base', 'Bull', 'Weighted']); r = 4
    for x in WHATIF['one']:
        r += 1; [m.put(ws, r, 1+j, v, 'px' if j else None) for j, v in enumerate(x)]
    r += 2; m.sec(ws, r, 'Base case only: dollars AST earns per user, against my number. This is the change that matters', 9); r += 1; m.head(ws, r, ['Multiple of my base pay per user', 'Base value today', 'Base price in 2031', 'Base price in 2036', 'Weighted value', 'Start range, top', 'Base revenue 2030 ($m)', 'Paid per US user a month, 2030 ($)'])
    for x in WHATIF['pay']:
        r += 1; [m.put(ws, r, 1+j, v, f) for j, (v, f) in enumerate(zip(x[:5]+[x[7], x[8], x[10]], ['n2', 'px', 'px', 'px', 'px', 'px', 'm0', 'n2']))]
    m.put(ws, r+2, 1, 'The start range reaches 28.56 at about 2.9 times my pay per user: about $6 a month per US user, 2030 revenue of about 3,200, close to consensus.', italic=True)
    m.put(ws, r+3, 1, 'The value bends: shareholders cannot lose more than everything, but keep the gains. The average of the runs from 0.6 to 1.5 is above the base value itself.', italic=True)
    ws.column_dimensions['A'].width = 90
    for x in 'BCDEFGH': ws.column_dimensions[x].width = 18

RNG = json.loads((P/'range.json').read_text()) if (P/'range.json').exists() else None
def rangecheck(m, ws):
    m.title('RangeCheck', 'Does the buying range hold when the price gets there?', 'STATIC runs of 24 December 2026 (data/processed/range.json). AST sells new shares in every case. The cheaper the stock, the more shares it must sell. So fair value falls with the price, and the engine\'s range, which assumes sales near today\'s price, is a little too high.')
    m.head(ws, 4, ['If the stock is at this price when I buy, and AST sells new shares from there', 'Price', 'Fair value, low multiples', 'Fair value, my multiples', 'Top of range', 'Weighted value (three cases)']); r = 4
    for x in RNG['runs']:
        r += 1; m.put(ws, r, 1, x[0]); [m.put(ws, r, 2+i, v, 'px') for i, v in enumerate(x[1:])]
    r += 2; m.sec(ws, r, 'Prices at which the range agrees with itself', 6)
    for k, lab, why in (('lo', 'Bottom of the start range', 'At this price, with sales from this price, fair value at low multiples equals the price'), ('mid', 'Middle', 'Same test at my multiples'), ('hi', 'Top of the start range', 'Same test at high multiples, or the price that still returns 7% a year if that is lower')):
        r += 1; m.put(ws, r, 1, lab, bold=True); m.put(ws, r, 2, RNG[k], 'px', '0000FF'); m.put(ws, r, 3, why); m.rc = {**getattr(m, 'rc', {}), k: r}
    r += 2; m.sec(ws, r, 'Fed to the BuyZone tab: the three-case value that gives those prices once my odds of the big idea are added', 6); m.rc['w'] = r+1
    ws.column_dimensions['A'].width = 74
    for x in 'BCDEF': ws.column_dimensions[x].width = 22
def zone(m):
    ws = m.sheets['RangeCheck']; r = m.rc['w']; me, pv = f"Frontier!$B${m.fr['me']}", f"Frontier!$B${m.fr['pv']}"
    for i, k in enumerate(('lo', 'hi')): m.put(ws, r+i, 1, 'Low' if k == 'lo' else 'High'); m.put(ws, r+i, 2, f"=(B{m.rc[k]}-{me}*{pv})/(1-{me})", 'px')
    return f'RangeCheck!B{r}', f'RangeCheck!B{r+1}'

def config(tweak=None):
    H, src = history(); q = H['Q']['2026-09-30']; date, price = market.close('ASTS')
    B = lambda be, ba, bu: {'Bear': be, 'Base': ba, 'Bull': bu}; ser = []
    def s(k, lab, u, f, v, why, source=JUDG, *seed): ser.append((k, lab, u, f, v, why, source, *seed))
    s('px_index', 'Share price path used when shares are issued (multiple of today)', 'x', 'n3', B([1, .55, .25, .12, .07, .035, .035, .035, .035, .035, .035], [1, .66, .435, .287, .19, .125, .175, .225, .275, .325, .37], [1, 1.24, 1.48, 1.72, 1.955, 2.195, 2.545, 2.9, 3.25, 3.6, 3.95]),
      ['Falls until note holders take over', 'Follows this case\'s own year-5 and year-10 prices', 'Reaches the first conversion price in 2032 and two more by 2035. The $116.30 notes are repaid in cash'], 'Set to this model\'s own year-5 and year-10 prices')
    # ---- fleet
    s('nl', 'BlueBird satellites launched', '#', 'i', B([0, 14, 16, 6, 2]+[0, 2, 4, 4, 4, 4], [0, 23, 26, 30, 18, 14, 14, 20, 27, 28, 32], [3, 40, 46, 40, 28, 24, 24, 32, 46, 48, 44]),
      ['Rocket delays and one more lost launch. Money runs short in 2029 and the fleet stalls short of 50', 'AST put up six in 2026 and lost one. Four times that in 2027 is already a big step. Fleet passes 45 around the middle of 2028, a year after the target; the last three targets moved by a year or more. Replacements start in 2033', '45 in orbit in the autumn of 2027, about a quarter late, then the pace the launch contracts allow (more than 100 over 2027 and 2028 is the company claim)'], REL+' ; launch record in data/research.md section C')
    s('lp', 'Launch cost per satellite', '$m', 'm', B([26, 22, 26, 25, 25]+[25]*6, [25, 23, 24, 21, 19, 18, 17, 16.5, 16, 16, 16], [25, 21.2, 17, 13.5, 12, 11, 10.5, 10, 10, 10, 10]),
      ['Three to a rocket at list price. 2027 is 5 lower for the free replacement launch', 'Falcon 9 at 74 for three is 24.7. New Glenn at 68 to 110 for three to eight is 8.5 to 37. I move from three to about five per rocket by 2031, with a little help from Blacklift after that. Slower than my first version, because launches are getting scarcer: SpaceX is reported to be winding down Falcon 9 and Neutron\'s list price rose from 50-55 to 70 (companies/RKLB). 2027 would be 26: I take off 70 in all, the low estimate for one New Glenn, because the 10-Q expects a replacement launch for BlueBird 7', 'Full New Glenn flights from 2028 and a working Blacklift from 2030'], F9+' ; SatelliteCost tab ; '+Q3+'R16.htm')
    s('bp', 'Build cost per satellite (parts, test, integration)', '$m', 'm', B([20, 20, 19, 18, 18]+[18]*6, [20, 19, 16, 14, 13, 12.5, 12, 12, 12, 12, 12], [20, 17, 13, 11, 10.5, 10]+[10]*5),
      ['Little learning at low volume', 'So far 45 to 68 each with launch (SatelliteCost tab), so about 20 or more to build. Falls with volume and with the company\'s own chip', 'Company target of 21 to 23 with launch is reached in 2030'], Q3+'R16.htm')
    s('wip', 'Satellites being built and launches paid in advance, year end', '$m', 'm0', B([2060, 1950, 1450, 1250, 1180, 1180, 1094, 922, 750, 578, 406], [2100, 1900, 1500, 1050, 800, 700, 700, 750, 850, 900, 950], [2030, 1950, 1600, 1250, 1000, 900, 900, 1000, 1100, 1150, 1200]),
      ['Launches stop, so over 1,000 of parts and prepaid launches sits idle. It feeds a few replacements after 2032', '1,711 at September: about 38 satellites\' worth at my cost. Q4 capex guidance of 400 to 500 adds to it. It then unwinds towards a year of launches', 'Same, at higher volume'], Q3+'R16.htm', 1711.474)
    s('grant', 'Japan grant passed through the Rakuten venture', '$m', 'm0', B([0, 100, 200, 0]+[0]*7, [0, 250, 350, 280]+[0]*7, [0, 450, 300, 188]+[0]*7),
      ['Paid against milestones; stops when launches stop', 'Up to 938 over about three years. The finance chief expects most of it in 2027; I spread it with launches and assume 880. The satellites it buys are counted in the fleet because AST keeps the spare capacity', 'Paid in full, close to plan'], Q3+'R27.htm ; '+CALL)
    s('cx_o', 'Capex: factories, test gear, ground network', '$m', 'm', B([50, 150, 80, 40]+[25]*7, [55, 180, 150, 130, 120, 115, 115, 120, 125, 130, 135], [60, 220, 200, 190, 180, 180, 185, 190, 200, 210, 220]), 'Buildings, lab gear and other construction grew by about 160 in nine months of 2026, or 210 a year', Q3+'R16.htm')
    s('bl', 'Capex: Blacklift rocket', '$m', 'm', B([0, 215, 185, 85]+[0]*7, [0, 300, 300, 250, 100, 50]+[40]*5, [0, 350, 350, 250, 150]+[80]*6),
      ['AST stops the rocket at the end of 2028 and takes no engines. It still pays Firefly for all 250 of services over three years (2029 is the last part of that). Same story as the bear in companies/FLY', '"Several hundred million dollars" in 2027. Firefly alone is 500 over three years for services and three sets of engines. No total is disclosed. New rockets usually take about five years; I assume a first flight in 2030, not late 2028', 'Flies in 2029'], CALL+' ; https://lightreading.com/satellite/ast-spacemobile-s-blacklift-rocket-gambit-draws-skepticism')
    # ---- phone service
    s('us_ph', 'US phones at AT&T, Verizon and T-Mobile', 'm', 'm0', B([310]*11, [310, 311, 313, 314, 316, 317, 319, 320, 322, 323, 325], [310, 311, 313, 314, 316, 317, 319, 320, 322, 323, 325]), 'Verizon reports 113.9 phones (94.5 postpaid, 19.3 prepaid). Scaled up by its 36% share of the three carriers\' customers', 'https://telecomlead.com/5g/verizon-q3-2026-results-revenue-hits-34-3-billion-fiber-subscribers-jump-44-capex-at-16-16-5-billion-128387 ; estimate')
    s('us_ac', 'US phones that use AST at least once a month, once service is constant', '%', 'p', B([0, .005, .01, .015, .02, .02, .02, .02, .02, .02, .02], [0, .015, .045, .075, .10, .125, .15, .17, .185, .20, .21], [0, .03, .08, .14, .19, .23, .26, .29, .31, .33, .35]),
      ['SpaceX sells the same service to the same carriers and aims to open its own US mobile service in 2028. AST is the second source', 'SpaceX has 22M monthly users worldwide after two years; Tim Farrar puts that under 10% of people with access. I let AST reach that level in the US by 2030 and double it by 2036 as speeds improve. The carrier venture is not exclusive', 'Works indoors near windows and in cars, sits in most plans, and becomes a habit'], SPX+' ; '+FARRAR+' ; https://www.lightreading.com/satellite/spacex-shoots-for-mobile-service-in-2028-wavers-on-wireless-network')
    s('us_net', 'Net to AST per active US user a month', '$', 'n2', B([1.0, 1.0, .9, .8, .8, .8, .8, .8, .8, .8, .8], [2.0, 2.0, 2.0, 2.05, 2.1, 2.15, 2.2, 2.25, 2.3, 2.35, 2.4], [2.5, 2.5, 2.6, 2.7, 2.75, 2.8, 2.85, 2.9, 2.95, 3.0, 3.05]),
      ['Carriers buy together and SpaceX cuts price', 'Retail anchor is $10 or free. Analyst Tim Farrar puts what T-Mobile pays SpaceX at $1 to $2 per monthly active user (June 2026, seen as a search extract; the page would not open). Deutsche Bank had $2.10 for AST in 2030, but that note is from June 2024. A 50/50 share of $10 would be $5, but most users pay nothing extra', 'More people buy a paid tier; AST keeps about 30% of $10'], 'https://www.orbitalintel.org/satellites/starlink-cell-phone-plans/ ; https://www.advanced-television.com/2026/06/28/analyst-spacex-and-its-cellular-plans/ ; https://www.advanced-television.com/2024/06/25/bank-forecasts-56m-subs-for-ast-spacemobile')
    s('in_sub', 'Subscribers abroad at carriers that have launched AST', 'm', 'm0', B([0, 20, 60, 100, 120]+[120]*6, [0, 30, 150, 350, 600, 800, 950, 1050, 1150, 1230, 1300], [0, 60, 300, 650, 950, 1200, 1400, 1550, 1650, 1750, 1800]),
      ['Only stc and part of Vodafone', 'Partners have 3 billion, but about 50 of 60 deals are early-stage. Definitive abroad: Vodafone and stc. Country approvals come one at a time', 'Over half of the partner base goes live'], K25)
    s('in_ac', 'Share of those who use AST each month, once coverage is full', '%', 'p', B([0]+[.01]*10, [0, .015, .02, .025, .03, .035, .04, .045, .05, .055, .06], [0, .02, .03, .04, .045, .05, .055, .065, .07, .075, .08]), 'Lower than the US: cheaper phones and plans, and most people live inside coverage', JUDG)
    s('in_net', 'Net to AST per active user abroad a month', '$', 'n2', B([.6]*11, [.9]*5+[.92, .94, .96, .98, 1.0, 1.02], [1.05]*5+[1.08, 1.1, 1.13, 1.16, 1.18, 1.2]), 'Omdia\'s worldwide figure is about 2.43 at retail; half of that is 1.2, and poorer countries pay less', OMDIA)
    s('mc', 'Minimum payments under signed carrier contracts, once service is constant', '$m', 'm', B([0, 40, 100, 110, 110]+[100]*6, [0, 60, 110, 130, 140]+[140]*6, [0, 80, 150, 180, 200]+[200]*6), 'Contracted revenue is 1,300 in total, but only 131 falls due within 12 months. Take off government and gateways and about 1,000 is left, spread over up to ten years. Works as a floor under usage revenue', Q3+'R14.htm')
    s('gbu', 'Data per active US user a month', 'GB', 'n3', B([.02]*11, [.02, .03, .05, .08, .11, .14, .17, .19, .21, .23, .25], [.02, .05, .1, .14, .18, .21, .24, .26, .28, .29, .30]), 'Today under 0.01 to about 0.06 on SpaceX\'s first system. Used only to test capacity. Carriers would have to cap use near these levels: MarketCheck shows the most the fleet can supply', 'https://www.gsmaintelligence.com/blogs/what-does-the-early-data-on-d2d-usage-tell-us ; '+FARRAR)
    # ---- government, gateways
    s('gv_aw', 'US government: new awards', '$m', 'm0', B([10, 80, 90, 100, 110, 115, 120, 125, 130, 135, 140], [20, 190, 260, 320, 370, 410, 450, 490, 530, 570, 610], [40, 330, 480, 620, 760, 880, 980, 1080, 1180, 1280, 1380]),
      ['Tests end without a production order', '16 awards worth over 225 so far, of which about 100 is one Space Force sensing contract. Growth needs one more award of that size each year', 'A production role in missile-tracking satellites'], REL)
    s('gv_cv', 'US government: share of opening backlog earned', '%', 'p', B([.17]+[.45]*10, [.17]+[.52]*10, [.2]+[.55]*10), 'Management says more than 100 is already contracted for 2027, against about 165 of work left (my estimate)', CALL)
    s('gw_n', 'Gateways delivered', '#', 'i', B([6, 14, 10, 6, 4]+[3]*6, [7, 20, 22, 22, 18, 14, 12, 10, 10, 10, 10], [8, 24, 28, 28, 24, 20, 18, 16, 16, 16, 16]), 'Over 60 deployed, installed or planned. Guidance is 100 plus of sales in 2027', REL+' ; '+CALL)
    s('gw_p', 'Price per gateway', '$m', 'm', [5]*11, 'Not disclosed. Fitted so that 20 units give the 100 the company points to. Weak evidence', JUDG)
    s('jp_l', 'Software licence paid by the Rakuten venture', '$m', 'm', B([0, 25, 25, 0]+[0]*7, [0, 40, 35, 0]+[0]*7, [0, 75, 0, 0]+[0]*7), '75 once. Shown inside gateways and software. The venture keeps its own service revenue and expects to reinvest it, so I count no dividends', Q3+'R27.htm')
    # ---- costs
    s('eq_raise', 'Planned share sales', '$m', 'm0', B([0, 500]+[0]*9, [0, 1200, 600]+[0]*8, [0, 1200]+[0]*9),
      ['Window closes early', 'Management has always raised well before it was needed: 1,296 of shares in 2025 and 2,225 of convertible notes in 2026. My fleet costs more than the cash and loans in hand', 'One large sale after good launches in 2027'], K25)
    s('xc_var', 'Cost that moves with phone revenue (% of it)', '%', 'p', B([.15]*11, [.13]*11, [.12]*11), 'Billing, support, the Ligado revenue share (not disclosed) and a low-single-digit share to the Rakuten venture', JUDG)
    s('xc_net', 'Fixed network cost: satellite operations, ground links', '$m', 'm', B([8, 50, 65, 70, 65, 60, 45]+[35]*4, [8, 60, 100, 140, 170, 195, 215, 235, 255, 275, 295], [8, 70, 130, 185, 235, 280, 320, 360, 395, 430, 460]), 'Not split out today. Built up as service starts', JUDG)
    s('xc_sp', 'Fixed airwave fees: Ligado, Crown Castle', '$m', 'm', B([0, 40]+[100]*3+[0]*6, [0, 40]+[100]*9, [0, 50]+[100]*9), 'At least 80 a year to Ligado after approval, plus a Crown Castle fee (not disclosed, 20 assumed). AT&T and Verizon lease costs are not disclosed and are left out. Bear: dropped in the 2030 restructuring', Q3+'R25.htm')
    s('xc_gv', 'Delivery cost of government work (% of revenue)', '%', 'p', [.30]*11, 'Reported cost was 13% in Q3, but most of the work sits in engineering. That engineering is in the fixed line below', Q3+'R4.htm')
    s('xc_gw', 'Cost of gateways and software (% of revenue)', '%', 'p', B([1.0]+[.95]*10, [.98, .85]+[.82]*9, [.95, .75]+[.75]*9), 'Products cost 109% of sales in Q3 and 96% over nine months', Q3+'R4.htm')
    s('eng', 'Engineering and R&D (cash)', '$m', 'm', B([96, 390, 320, 230, 160, 120, 80, 60, 60, 60, 60], [97, 420, 440, 450, 455, 465, 480, 500, 520, 545, 570], [98, 440, 490, 540, 590, 650, 710, 780, 850, 920, 990]),
      ['Cut hard from 2029; a small government contractor after the 2030 restructuring', '77 in Q3 and rising: headcount doubled to 2,250 in 2026. Q4 guidance is 130 to 140 with administration', 'Grows with success: a second generation and more government work'], CALL)
    s('ga', 'General and administrative (cash)', '$m', 'm', B([38, 150, 125, 95, 75, 60, 45]+[35]*4, [38, 160, 170, 180, 190, 200, 212, 224, 236, 248, 260], [38, 170, 195, 225, 255, 290, 325, 360, 395, 430, 465]), '32 in Q3 without stock pay', CALL)
    s('sbc_d', 'Stock pay', '$m', 'm', B([52, 180, 130, 80, 50, 35]+[15]*5, [54, 215, 210, 210, 215, 225, 235, 245, 255, 265, 275], [56, 230, 250, 275, 300, 330, 360, 390, 420, 450, 480]), '52 to 63 a quarter in 2026. 410 of awards already granted is still to be booked over 2.3 years', Q3+'R22.htm')
    s('dep_oth_r', 'Depreciation rate: factories, ground, rocket', '%', 'p', [.12]+[.13]*10, 'Satellites carry most of today\'s 25 a quarter; the rest implies about 12% a year', JUDG)
    s('amort_d', 'Amortization of licences and airwaves', '$m a year', 'm', [4, 40]+[60]*9, 'Firefly licence of about 765 over 15 years, plus existing rights', JUDG)
    s('cash_yield', 'Interest earned on cash', '%', 'p', [.038, .037, .036]+[.035]*8, '30.1 in Q3 on about 3,000', Q3+'R4.htm')
    for k, lab, v, why in [('ar', 'Receivables', [.55, .40, .30, .25, .22, .20, .19, .18, .18, .18, .18], '73% of the last twelve months at September, because sales are rising fast'), ('inv', 'Inventory', [.45, .30, .15, .10, .08, .06, .05, .05, .05, .05, .05], 'Gateways in progress'), ('oca', 'Prepaid and other current assets', [.50, .30, .16, .11, .09, .08, .07, .07, .07, .07, .07], ''),
                       ('ap', 'Payables and accrued', [.60, .42, .26, .20, .17, .15, .14, .14, .14, .14, .14], ''), ('ocl', 'Other current liabilities', [.15, .10, .07, .05, .05, .04, .04, .04, .04, .04, .04], '')]:
        s(k+'_pct', lab+' as % of revenue', '%', 'p', v, why or 'Falls towards normal as revenue grows', Q3+'asts-20260930.htm')
    s('cl_d', 'Customer money held in advance, year end', '$m', 'm0', B([265, 260, 235, 205, 175, 145, 115, 85, 55, 25, 0], [280, 310, 300, 275, 245, 215, 190, 165, 145, 130, 120], [300, 380, 400, 390, 370, 340, 310, 290, 270, 260, 250]), '263 at September, including 175 from stc. Worked off as service is delivered', Q3+'R14.htm')
    # ---- debt
    car = {k: round(p*CARRY, 3) for k, _, p, _ in CONV}; z = [0.0]*11; at = lambda i, v: [v if j == i else 0.0 for j in range(11)]
    bconv = {'c32': 6, 'c34': 7, 'c36j': 9}   # Bull: year index in which the price path is above the conversion price before maturity
    for (k, lab, p, cp), yr, cpn in zip(CONV, (6, 8, 10, 10), (.0240, .01625, .0200, .0225)):
        s('conv_'+k, f'Turned into shares: {lab}', '$m', 'm', B(at(4, car[k]), z, at(bconv[k], car[k]) if k in bconv else z), ['Restructured in 2030, when no one will fund the losses any longer: holders swap debt for most of the company', 'Below the conversion price: stays debt', 'Counted as shares once the price passes conversion'], Q3+'R18.htm')
        s('repay_'+k, f'Repaid in cash: {lab}', '$m', 'm', B(z, at(yr, car[k]), z if k in bconv else at(yr, car[k])), 'Paid at maturity unless converted. Holders cannot ask for cash earlier except after a takeover', Q3+'R18.htm')
        s('rate_'+k, f'Interest: {lab}', '%', 'p', [round(cpn+.0025, 5)]*11, 'Coupon plus issue cost. Paid in cash in the model, which covers the gap between book and face value', Q3+'R18.htm')
    s('repay_ubs', 'Repayment: UBS loan', '$m', 'm', at(2, 420.0), 'Due October 2028; paid from the 428 of locked cash', Q3+'R18.htm'); s('rate_ubs', 'Interest: UBS loan', '%', 'p', [.063, .063, .062]+[0]*8, 'SOFR plus 2.0%', Q3+'R18.htm')
    s('repay_tri', 'Repayment: Trinity equipment loan', '$m', 'm', [1.5, 9, 9, 9, 8.955]+[0]*6, 'Instalments, assumed', JUDG); s('rate_tri', 'Interest: Trinity loan', '%', 'p', [.11]*5+[0]*6, 'Assumed', JUDG)
    s('draw_qg', 'New government-backed loans', '$m', 'm0', B([0, 200]+[0]*9, [0, 400, 400]+[0]*8, [0, 800, 400]+[0]*8), ['Lenders step back after the first loan', 'About 1,200 is "in discussion", none is signed. I assume two thirds', 'All of it, on time'], CALL)
    s('repay_qg', 'Repayment: government-backed loans', '$m', 'm0', B([0]*6+[200]+[0]*4, [0]*5+[100, 100, 150, 150, 150, 150], [0]*5+[300, 300, 300, 300, 0, 0]), 'First-lien loans, assumed to run ten years', JUDG); s('rate_qg', 'Interest: government-backed loans', '%', 'p', [.07]*11, 'About 2 points over the 10-year Treasury', JUDG)
    s('draw_ref', 'New borrowing to refinance the notes', '$m', 'm0', B([0]*11, [0]*8+[600, 0, 1700], [0]*11), 'Base refinances part of what falls due in 2034 and 2036', JUDG); s('rate_ref', 'Interest: refinancing', '%', 'p', [.085]*11, 'High-yield borrower', JUDG)
    c = lambda k, lab, u, f, v, why, so=JUDG: (k, lab, u, f, v, why, so)
    scal = [
        c('prob', 'Probability', '%', 'p', [.40, .40, .20], 'Bear 40%: before Starlink, five ventures tried to build low-orbit phone or internet fleets (Iridium, Globalstar, ICO, Teledesic, OneWeb). Four went through bankruptcy and one never launched service. AST is better placed than they were: about 2.4bn of free cash, no large debt due before October 2032 and three carriers behind it. Bull 20%: needs a sevenfold jump in launches, falling costs and paying users while SpaceX launches a better system. Base 40%: the network works a year late and is one of two suppliers', 'https://www.satellitetoday.com/uncategorized/2000/07/27/insiders-insight-by-roger-rusch/ ; https://scanalyst.fourmilab.ch/t/communications-satellites-part-7-iridium-and-globalstar-false-dawn-of-global-satellite-constellations/4140 ; https://www.advanced-television.com/2023/09/20/are-leo-operators-risking-too-much'),
        c('wacc', 'Discount rate', '%', 'p', .12, '10-year Treasury 5.03% plus about 7 points. One to one and a half points above Planet and Rocket Lab in this project, because there is no service revenue yet, net debt, and a fleet still to finance. Beta of 2.9 would give over 17%. Same in every case', 'US Treasury 2026-12-23; StockAnalysis beta 2.94'),
        c('tg', 'Terminal growth', '%', 'p', [.02, .03, .035], 'Nominal economy-like growth'),
        c('tm', 'Terminal operating margin (after stock pay)', '%', 'p', [.05, .28, .36], 'Satellites last about seven years, so depreciation is a true cost. Starlink\'s connectivity segment earns 67% before depreciation; AST sells through carriers and buys launches', SPX),
        c('ronic', 'Return on new capital after year 10', '%', 'p', [.09, .22, .30], 'Growth needs few extra satellites if capacity is spare, but replacement never stops'),
        c('tax_rate', 'Tax rate', '%', 'p', .23, 'Federal 21% plus state'), c('min_tax', 'Minimum annual cash tax', '$m', 'm', 4, 'Foreign and state', Q3+'R4.htm'),
        c('dep_cogs', 'Share of depreciation in cost of revenue', '%', 'p', 1, 'My layout: all depreciation sits in cost of revenue. The company shows it on its own line'), c('am_cogs', 'Share of amortization in cost of revenue', '%', 'p', 1, 'As above'), c('sbc_cogs', 'Share of stock pay in cost of revenue', '%', 'p', .02, 'Q3: 1.1 of 52.3', Q3+'R22.htm'), c('sbc_rnd', 'Share of stock pay in engineering', '%', 'p', .53, 'Q3: 27.6 of 52.3', Q3+'R22.htm'),
        c('min_cash', 'Minimum cash before the model sells shares', '$m', 'm0', [350, 750, 750], 'About a year of fixed cost, and until 2028 it includes 430 of locked cash'),
        c('nol0', 'Tax losses available at start', '$m', 'm0', 900, 'Federal losses 503 at end 2025 plus most of the 2026 loss. A yearly limit after ownership changes was not found. 85% of some future tax savings goes to former holders of the operating company. AST books no liability and gives no figure, so it is not modelled. It would matter mainly in the bull', K25),
        c('other_claims', 'Other claims and assets', '$m', 'm', [-70, 30, 230], 'Less 30 still due to Ligado and up to 38.5 for EllioSat. Plus my guess for the 49% stake in the Rakuten venture: 0, 100 and 300', PRO),
        c('exit_metric', 'Exit multiple basis (1 = EBITDA before stock pay, 2 = sales)', '#', 'i', [2, 1, 1], 'The bear earns almost no EBITDA'),
        c('exit_eb5', 'Year-5 EV / EBITDA before stock pay', 'x', 'x', [8, 15, 16], 'Viasat is on 10x and hardly grows. Two ways to test the number. (1) What a buyer could pay in 2031 and still earn 12% a year by selling at my 2036 multiple: 18x in the base, 17x in the bull. (2) What my own cash flows after 2031 support: 12x in the base, 10x in the bull. In the base I use the middle, 15x, because that company still sells shares and loses money after depreciation in 2031, so a buyer would not pay the full market figure. In the bull I use 16x, close to the market figure, because it pays its own way from 2030. At 15x the base is about 30x after stock pay and 4x sales; the bull is about 19x and 8x sales. SpaceX (over 170x) and Globalstar (bought by Amazon at about 40 times sales) are prices for scarce assets, not a guide', 'StockAnalysis, see Comps'), c('exit_s5', 'Year-5 EV / sales', 'x', 'x', [2.5, 5, 8], 'Bear only: a shade under Viasat at 3.0x'),
        c('exit_eb10', 'Year-10 EV / EBITDA before stock pay', 'x', 'x', [7, 8.5, 11.5], 'Viasat is on 10x and hardly grows, but that is EBITDA after stock pay. Before stock pay that is about 8.5x here in the base. The bull gets 13x after stock pay, or 11.5x before. The cash flow model implies less, 5.4x in the base and 6.4x in the bull, because replacement satellites eat about half of the base EBITDA'), c('exit_s10', 'Year-10 EV / sales', 'x', 'x', [2, 3, 5], 'Bear only'), c('div_ps', 'Dividends per share', '$', 'n2', 0, 'None'),
        c('w_dcf', 'Weight: DCF', '%', 'p', [0, .5, .5], 'Equal weight with the year-5 exit in base and bull'), c('w_exit', 'Weight: year-5 exit value', '%', 'p', [0, .5, .5], 'As above. In the bear both methods give nothing for shareholders'), c('w_cust', 'Weight: takeover chance', '%', 'p', [1, 0, 0], 'Bear only'),
        c('to_p', 'Bear: chance that a buyer pays enough to clear the debt', '%', 'p', .25, 'Amazon paid about 11.6bn for Globalstar, mainly for airwaves and an Apple contract. AST rents most of its US airwaves, so a rescue is possible, not likely', 'https://www.fierce-network.com/wireless/amazon-acquire-globalstar-1157-billion'), c('to_ev', 'Bear: what that buyer pays for the business, end 2029', '$m', 'm0', 7000, 'About 60% of the Globalstar price'),
        c('gvb0', 'Government backlog at 30 September 2026', '$m', 'm', 165, 'MY ESTIMATE, not a company figure: over 125 of awards at Q2 plus about 100 from the Space Force, less about 60 already earned. At 100 or 250 the weighted value moves by about 3 cents (WhatIf tab)', REL), c('gv_turn', 'Share of new government awards earned in the same year', '%', 'p', .2, 'Milestone contracts of two to three years'),
        c('life', 'Satellite life', 'yrs', 'n2', 7, 'Company range is 2 to 7 years, so this is the long end', SEC+'000178031226000006/R31.htm'), c('us_lo', 'Average fleet at which US service starts to earn', '#', 'i', 20, 'Company: 25 for part-time service', K25), c('us_hi', 'Average fleet for constant US service', '#', 'i', 50, 'Company: 45 to 60', K25), c('in_lo', 'Average fleet at which service abroad starts to earn', '#', 'i', 35, 'US comes first'), c('in_hi', 'Average fleet for full service abroad', '#', 'i', 90, 'Company: about 90', K25)]
    for k, _, p, cp in CONV: scal.append(c('cp_'+k, f'Price per share used when {k} becomes shares', '$', 'n2', [1.0, round(cp*CARRY, 3), round(cp*CARRY, 3)], 'Contract price, scaled to book value. Bear: swap at $1, which hands note holders about 85% of the company', Q3+'R18.htm'))
    qd = lambda v: [v]+[0]*8; dsh = 10+.780052+2.0; dv = round(dsh*28.56, 1)
    qin = [('ph_phone', 'Share of annual revenue: phone service', '%', 'p', [1, 0, .10, .30, .60, .14, .21, .29, .36], 'Starts in 2027 and builds with the fleet', JUDG), ('ph_gov', 'Share of annual revenue: government', '%', 'p', [1, .22, .24, .26, .28, .22, .24, .26, .28], 'Milestones', JUDG), ('ph_gate', 'Share of annual revenue: gateways', '%', 'p', [1, .21, .24, .27, .28, .24, .25, .25, .26], 'Lumpy; timing is a guess', JUDG),
        ('acq_cash', 'Firefly licence: cash', '$m', 'm', qd(400), 'Perpetual right to build two engines. Closing expected in Q4 2026', Q3+'R27.htm'), ('adj_intang', 'Firefly licence and Ligado shares: asset', '$m', 'm', qd(400+dv), 'Cash plus shares at 28.56', PRO), ('adj_equity', 'Value of shares issued', '$m', 'm', qd(dv), '12.78m shares at 28.56', PRO),
        ('adj_shares', 'Shares issued after 30 September', 'm', 'n2', qd(dsh), '10.0m issued to Firefly on 17 November 2026, 0.78m to Ligado and One Dot Six, and 2.0m that is MY MIDPOINT, not a disclosed count: the prospectus says an estimated 10m to 14m in all, set by a forward average price over a period it does not give', PRO+' ; '+SEC+'000149315226053004/form424b5.htm')]
    lag = [Row('nly', 'Launches in the calendar year', '#', 'i', d='={nl}', d0='={nl}+6', agg=None)]+[Row(f'l{i}', f'Launched {i} year{"s" if i > 1 else ""} earlier', '#', 'i', d='={nly<}' if i == 1 else '={l%d<}' % (i-1), d0='=1' if i == 1 else '=0', agg=None) for i in range(1, 8)]
    f01 = lambda a, b: '=MAX(0,MIN(1,({flavg}-{s.%s})/({s.%s}-{s.%s})))' % (a, b, a)
    rows = ['Fleet: launches less satellites that reach the end of their life', *lag, Row('rt', 'Satellites retired (Block 1 in 2029, others after seven years)', '#', 'i', d='={l7}+{b1}', agg=None),
        Row('fl', 'BlueBirds in orbit, year end', '#', 'i', d='={fl<}+{nl}-{rt}', d0='=12+{nl}', agg=None), Row('flavg', 'Average fleet in the year', '#', 'm', d='=({fl}+{fl<})/2', d0='=12+{nl}/2', agg=None),
        Row('uc', 'Full cost per satellite, launch included', d='={lp}+{bp}', agg=None), Row('sat_gross', 'Satellite and launch spending before the grant', d='={nl}*{uc}+{wip}-{wip<}', agg=None), Row('capex_sat_d', 'Satellite and launch spending, net of the grant', d='={sat_gross}-{grant}', agg=None),
        Row('gis', 'Cost of satellites in service (net of grant)', d='={gis<}*(1-{rt}/{fl<})+{nl}*{uc}-{grant}', d0='=506.587+{nl}*{uc}', agg=None), Row('dep_sat_r', 'Satellite depreciation', d='=({gis}+{gis<})/2/{s.life}', d0='=506.587/{s.life}/4', agg=None), Row('capex_oth_d', 'Factories, ground and Blacklift', d='={cx_o}+{bl}', agg=None),
        'Phone service: users x price x coverage', Row('us_f', 'US service level (0 = none, 100% = constant)', '%', 'p', d=f01('us_lo', 'us_hi'), agg=None), Row('in_f', 'Service level abroad', '%', 'p', d=f01('in_lo', 'in_hi'), agg=None),
        Row('us_us', 'Active US users a month', 'm', 'm', d='={us_ph}*{us_ac}*{us_f}', agg=None), Row('in_us', 'Active users abroad a month', 'm', 'm', d='={in_sub}*{in_ac}*{in_f}', agg=None), Row('users', 'Active users a month', 'm', 'm', d='={us_us}+{in_us}', agg=None),
        Row('ph_us', 'Usage revenue, US', d='={us_us}*{us_net}*12', d0='={us_us}*{us_net}*3', agg=None), Row('ph_in', 'Usage revenue, abroad', d='={in_us}*{in_net}*12', d0='={in_us}*{in_net}*3', agg=None), Row('ph_min', 'Contract minimums that apply', d='={mc}*{us_f}', agg=None), Row('rev_phone_d', 'Phone service revenue (higher of the two)', d='=MAX({ph_us}+{ph_in},{ph_min})', ab='seg_phone', agg=None),
        Row('rcum', 'Satellites retired so far', '#', 'i', d='={rcum<}+{rt}', d0='={rt}', agg=None), Row('fpga', 'Satellites in orbit without the company\'s own chip (first 33)', '#', 'i', d='=MAX(0,MIN(33,{fl}+{rcum})-{rcum})', agg=None), Row('cap_us', 'Capacity over the US (million GB a month)', 'mGB', 'n2', d='=0.2*({fpga}*0.1+({fl}-{fpga}))', agg=None), Row('gbmax', 'Most data per active US user the fleet can supply', 'GB', 'n2', d='=IF({us_us}>0.5,{cap_us}/{us_us},0)', agg=None), Row('util', 'Share of US capacity used', '%', 'p', d='={us_us}*{gbu}/{cap_us}', agg=None),
        'US government: backlog x conversion', Row('gb_o', 'Opening backlog', d='={gb_c<}', d0='={s.gvb0}', agg=None), Row('rev_gov_d', 'US government revenue', d='={gb_o}*{gv_cv}+{gv_aw}*{s.gv_turn}', ab='seg_gov', agg=None), Row('gb_c', 'Closing backlog', d='={gb_o}+{gv_aw}-{rev_gov_d}', agg=None),
        'Gateways and software', Row('rev_gate_d', 'Gateways and software revenue', d='={gw_n}*{gw_p}+{jp_l}', ab='seg_gate', agg=None),
        'Ratios fed by dollar assumptions', Row('sbc_pct', 'Stock pay % of revenue', '%', 'p', d='={sbc_d}/({rev_phone_d}+{rev_gov_d}+{rev_gate_d})', agg=None), Row('cl_pct', 'Customer advances % of revenue', '%', 'p', d='={cl_d}/({rev_phone_d}+{rev_gov_d}+{rev_gate_d})', d0='={cl_d}/(88.576+{rev_phone_d}+{rev_gov_d}+{rev_gate_d})', agg=None)]
    s('b1', 'First-generation satellites retired', '#', 'i', [0, 0, 0, 5]+[0]*7, 'Launched September 2024 with a book life of about five years', SEC+'000178031226000006/R31.htm')
    costs = [('var', 'phone service, variable', 'cogs', 'phone', 'xc_var', None), ('net', 'network operations', 'cogs', None, None, 'xc_net'), ('sp', 'airwave fees', 'cogs', None, None, 'xc_sp'), ('gv', 'government delivery', 'cogs', 'gov', 'xc_gv', None), ('gw', 'gateways and software', 'cogs', 'gate', 'xc_gw', None), ('eng', 'engineering and R&D', 'rnd', None, None, 'eng'), ('ga', 'general and administrative', 'sga', None, None, 'ga')]
    H4 = [H['Q'][x] for x in sorted(H['Q'])[-4:]]; con = lambda y: fv(f'cons_rev_avg_FY{y}'); ce = lambda y: fv(f'cons_ebitda_FY{y}'); FM = 'FMP consensus, 2026-12-24 (10, 10, 5, 2 and 2 analysts), data/raw/fmp_estimates.json'
    cfg = dict(ticker='ASTS', name='AST SpaceMobile', cur='USD', gaap='US GAAP', ppy=4, stub=1, last_actual='2026-09-30', price=round(price, 2), price_date=date, price_src='StockAnalysis daily history, shared/data/raw/px_ASTS.json',
        fy_label=lambda d: f'FY{d:%y}', inputs_note='FY26 column = fourth quarter only.', segments=[('phone', 'Phone service'), ('gov', 'US government'), ('gate', 'Gateways and software')], hist=H, sources=src,
        ppe_classes=[('sat', 'Satellites and launches', 'straight'), ('oth', 'Factories, ground, rocket', 'declining')], debt=[(k, l) for k, l, *_ in CONV]+[('ubs', 'UBS loan (backed by cash)'), ('tri', 'Trinity equipment loan'), ('qg', 'Government-backed loans'), ('ref', 'Refinancing')],
        globals=[('open_ppe_sat', 'Opening satellites and launch payments, net', '$m', 2064.879, 'm0', '2,218 at cost less about 153 of depreciation. Split of depreciation is my estimate', Q3+'R16.htm'), ('open_ppe_oth', 'Opening factories, ground, other', '$m', 290.0, 'm0', '374 at cost less about 84', Q3+'R16.htm')]
            +[(f'open_debt_{k}', f'Opening debt: {l}', '$m', car[k], 'm', f'Book value. {p:,.1f} is owed', Q3+'R18.htm') for k, l, p, _ in CONV[:-1]]+[('open_debt_c36a', 'Opening debt: Convertible notes April 2036', '$m', round(q['debt']-420-37.455-sum(car[k] for k in ('c32', 'c34', 'c36j')), 3), 'm', 'Book value. 1,075.0 is owed', Q3+'R18.htm'), ('open_debt_ubs', 'Opening debt: UBS loan', '$m', 420.0, 'm', 'Backed by locked cash', Q3+'R18.htm'), ('open_debt_tri', 'Opening debt: Trinity', '$m', 37.455, 'm', '', Q3+'R18.htm'), ('open_debt_qg', 'Opening debt: government-backed loans', '$m', 0, 'm', 'None yet', CALL), ('open_debt_ref', 'Opening debt: refinancing', '$m', 0, 'm', 'None yet', JUDG),
              ('cv_carry', 'Book value of the notes over face value', '#', round(CARRY, 7), 'n3', f'{ENG-457.455:,.1f} of {PRIN:,.1f}', Q3+'R18.htm')],
        scalars=scal, series=ser, qinputs=qin, driver_rows=rows, costs=costs,
        shares=dict(basic=[('Class A common, 5 November 2026', 300.731460, '2026-11-05', Q3+'asts-20260930.htm'), ('Class B (Vodafone, American Tower; swaps one for one into A)', 11.215111, '2026-11-05', Q3+'asts-20260930.htm'), ('Class C (Abel Avellan; swaps one for one into A, ten votes each)', 78.163078, '2026-11-05', Q3+'asts-20260930.htm')], deal=dsh, deal_src='Firefly 10.0m issued (17 Nov), Ligado and One Dot Six 0.78m (18 Nov), plus 2.0m, my midpoint for a Firefly top-up of 0 to 4m',
            options=[('Options, 2019 plan', 3.980924, .81, Q3+'R22.htm'), ('Options, 2020 plan', 1.713606, 9.13, Q3+'R22.htm'), ('Options, 2024 plan', .055718, 25.0, Q3+'R22.htm'), ('Unvested share units (strike = 409.6 of cost not yet booked / 11.45m units)', 11.4464, 35.78, Q3+'R22.htm')],
            converts=[('4.25% notes, March 2032', 3.514, 26.99, Q3+'R18.htm'), ('2.375% notes, October 2032', 325.0, 72.07, Q3+'R18.htm'), ('1.625% notes, February 2034', 1150.0, 79.57, Q3+'R18.htm'), ('2.00% notes, January 2036', 1150.0, 96.30, Q3+'R18.htm'), ('2.25% notes, April 2036', 1075.0, 116.30, Q3+'R18.htm')],
            notes=['All three classes have the same economic claim. Sites that show about 311M shares leave out the 89M Class B and C shares.', 'Share units: 409.6 of future cost already runs through the forecast as stock pay, so counting every unit in full would charge twice. All 11.4m units in full would add 2.8%.', 'Capped calls bought with the 2032 and 2034 notes would hand back some shares above conversion. How much survives is not disclosed, so they are left out.']),
        case_story={'Bear': 'Rockets stay scarce and one more launch fails. The fleet stalls below 50 satellites in 2029. SpaceX launches its second-generation phone satellites in 2027 and 2028 and sells the same service to the same carriers, so few people use AST and carriers pay under $1 for each of them. Lenders step back. Management stops the rocket at the end of 2028, after paying Firefly for the licence and three years of services but taking no engines, and cuts costs. In 2030 the note holders swap their debt for most of the company.',
            'Base': 'Satellites cost $42M each in 2027 and fall to about $28M. The fleet reaches 45 around mid-2028 and about 90 by the end of 2029. The carrier venture uses AST beside SpaceX. One US phone in ten uses it each month by 2030, and AST gets about $2 for each. The company sells new shares in most years to 2034.',
            'Bull': 'The fleet reaches 45 in the autumn of 2027 and 100 a year later. Costs hit the company\'s $21M to $23M in 2030. Carriers put AST in most plans and almost a quarter of US phones use it by 2031. Government work passes $500M. Revenue in 2030 matches today\'s consensus.'},
        val_note='DCF and year-5 exit weighted equally in base and bull. In the bear the debt is worth more than the business, so only a rescue bid has value.', verdict='Avoid at this price', custom_note='A one-in-four chance of a rescue bid at end 2029, discounted (bear only)', custom_value=takeover,
        extra_tabs={'FreeCash': freecash, 'SatelliteCost': satcost, 'MarketCheck': marketcheck, 'WhatIf': whatif, **({'RangeCheck': rangecheck} if RNG else {})},
        **({'zone_alt': (['Low multiples', 'My multiples', 'High multiples'], zone, RNG['note'])} if RNG else {}),
        frontier=dict(title='every phone on Earth, always connected', story='Ordinary phones never lose signal. Carriers everywhere sell space coverage as standard, and AST is one of two networks that can supply it. Governments use the same large antennas for sensing and secure links.',
            rev=15000, rev_why='Phones: Omdia sees 411M monthly users of satellite phone service in 2030. I let that reach 1 billion by 2036 and give AST 40% (400M users, 13% of its partners\' 3 billion subscribers) at $2.70 a month: 13,000. Government and sensing: 2,000. For scale, Starlink\'s connectivity business runs at 21,000 a year today',
            margin=.485, margin_why='From a full run of my own model with these users, about 360 satellites, 60% to 80% more engineering, administration and network cost than the bull, and tax. That run ends 2036 with 15,053 of revenue and 7,307 of operating profit', mult=12.5, mult_why='Was 20x. The same run is worth 57 a share today on its cash flows, and 80 if a buyer in 2036 pays the bull\'s 11.5x EBITDA before stock pay. I take the middle, 68, the same half-and-half method as the other cases. 12.5x operating profit gives that', net_cash=22000, net_cash_why='Cash that run has piled up by 2036, after repaying loans. Was set to zero', shares=530, shares_why='Same run: planned and forced share sales, stock pay and all four note issues turned into shares. Was a guess of 600',
            my_odds=.05, my_odds_why='Kept apart from the bull: the bull stops at 258M users and 7,600 of revenue. The three cases share the other 95%, so the bull counts for 19% and the odds add up to 100%. Growth of about 59% a year for ten years. In a study of listed companies of this size from 1950 to 2015, 7.7% grew faster than 30% a year after inflation for ten years; this needs almost twice that pace. In its favour, the anchor market exists, the hardware works and three large carriers want a second supplier. Against it, SpaceX has 650 satellites up, its own rockets and its own airwaves'),
        reverse=dict(m0=-1.0, m0_why='Set at -100%. The last twelve months were near -390% before the lost satellite, but costs are mostly fixed and will not grow with revenue, so starting there would overstate the losses', s2c=.9, s2c_why='What the base case needs: about 3.5bn of revenue added for about 4bn of satellites, factories and working capital', margins=[.20, .25, .30, .35, .40], verdict=[
            'At a 35% final operating margin the price needs revenue growth of nearly 60% a year for ten years. That means more than $14B in 2036. One forecast (a search extract) puts what all satellite operators earn from this service at $3.8B in 2030. Growing that by 15% a year gives about $8.8B in 2036, for the whole industry.',
            'Has anyone done it? Almost nobody. Of listed companies starting with under $325M of sales in 2015 dollars, 7.7% grew faster than 30% a year after inflation for ten years. This needs nearly twice that pace. AST starts from almost nothing, which makes high growth rates easier to reach, so the revenue figure is the better test. Source: Credit Suisse, The Base Rate Book, 2016, Exhibit 4.',
            'My base case reaches about $3.5B of revenue in 2036 and my bull case about $7.6B. This tab uses cash flow only. The bull case comes close to the price only with the multiple a hopeful market might pay in 2031.']),
        peers=market.peers(['GSAT', 'VSAT', 'SPCX', 'RKLB', 'PL', 'BKSY', 'FLY', 'LHX']), comp_gp=round(sum(h['rev']-(h['cogs']-h['da']) for h in H4), 1), comp_ebitda=round(sum(h['ebit_rep']+h['da']+h['other_opex'] for h in H4), 1), comp_src='Hist_Q, last four quarters; gross profit before depreciation, EBITDA after stock pay and before the BlueBird 7 loss',
        guidance=[('Revenue', 'Q4 FY26', 61.4, 111.4, con(2026)-88.576, '{rev@fq0}', 'm', 'Lower half. The company missed consensus in all three quarters of 2026', REL), ('Capex', 'Q4 FY26', 400, 500, None, '{capex@fq0}', 'm', 'Middle. Actual capex was below or near the low end in Q1 and Q3', CALL), ('Operating cost before cost of revenue (cash)', 'Q4 FY26', 130, 140, None, '{c_eng@fq0}+{c_ga@fq0}', 'm', 'Middle', CALL),
            ('Revenue', 'FY26', 150, 200, con(2026), '{rev@fy0}', 'm', 'Low half', REL), ('Gateway sales', 'FY27', 100, 100, None, '{rev_gate@fy1}-{jp_l@fy1}', 'm', '"100 million plus"', CALL), ('Government revenue', 'FY27', 100, 100, None, '{rev_gov@fy1}', 'm', '"100 million plus" already contracted', CALL),
            ('Revenue', 'FY27', None, None, con(2027), '{rev@fy1}', 'm', 'I have almost no phone revenue in 2027 because the average fleet is under 25. Consensus appears to assume part-time service pays from the middle of the year', FM), ('Revenue', 'FY28', None, None, con(2028), '{rev@fy2}', 'm', 'Consensus needs the fleet close to plan and carriers paying at once. My fleet reaches 45 a year late', FM), ('Revenue', 'FY29', None, None, con(2029), '{rev@fy3}', 'm', 'Two analysts. As above', FM), ('Revenue', 'FY30', None, None, con(2030), '{rev@fy4}', 'm', 'Two analysts. Their figure is 87% of one forecast of what all satellite operators earn from this service in 2030 (search extract). Deutsche Bank and Berenberg are higher still at 4,500 (press extracts)', FM),
            ('EBITDA (consensus basis unclear)', 'FY27', None, None, ce(2027), '{ebitda@fy1}', 'm', 'After stock pay', FM), ('EBITDA (consensus basis unclear)', 'FY28', None, None, ce(2028), '{ebitda@fy2}', 'm', 'The profit gap is wider than the revenue gap because my costs are nearly all fixed', FM), ('EBITDA (consensus basis unclear)', 'FY30', None, None, ce(2030), '{ebitda@fy4}', 'm', 'Consensus has a 64% margin in 2030, which leaves about 1,200 of cash cost. My cash cost is also about 1,200. The whole gap is revenue', FM)],
        unit_econ=[('BlueBirds in orbit', 'i', '{fl}'), ('Satellites launched', 'i', '{nl}'), ('Full cost per satellite ($m)', 'm', '{uc}'), ('Active users a month (m)', 'm', '{users}'), ('Active users per satellite (thousands)', 'n0', '{users}/{flavg}*1000'), ('Net to AST per active user a month ($)', 'n2', 'IF({users}>0,{rev_phone_d}/{users}/12,0)'), ('Phone revenue per satellite ($m)', 'm', '{rev_phone_d}/{flavg}'), ('Share of US capacity used', 'p', '{util}'), ('Government backlog', 'm0', '{gb_c}')],
        hist_kpis=[('k_sat', 'BlueBirds in orbit', 'i'), ('k_rpo', 'Contracted revenue not yet earned', 'm0')],
        summary_notes=['Cost of revenue includes depreciation, which the company shows separately. Engineering is grouped with R&D.', 'The Rakuten venture is modelled as part of the fleet: AST pays for the satellites net of the Japanese grant. How AST will account for it is not disclosed.'])
    if tweak: tweak(cfg)
    return cfg
