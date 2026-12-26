"""Quantinuum (QNT) model configuration. US$ millions. Sources: data/research.md, data/processed/facts.csv, SEC XBRL.
The driver that matters: the market for machines that correct their own errors (size and start year) x Quantinuum's share, turned into machines sold and machines rented."""
import csv, json, sys, os
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'shared/scripts'))
from modelkit import Row, CASES, L, F
import market
D = Path(__file__).parent/'data'; P = D/'processed'
FACT = {r['id']: r for r in csv.DictReader(open(P/'facts.csv'))}
fv = lambda k: float(FACT[k]['value'])
SEC = 'https://www.sec.gov/Archives/edgar/data/2110105/'
Q3 = SEC+'000162828026072454/qnt-20260930.htm'; PR3 = SEC+'000162828026071000/q32026earningspressrelease.htm'; P424 = SEC+'000162828026078680/quantinuum-424b3.htm'; IPO = SEC+'000162828026041003/quantinuum-424b4.htm'
R120 = SEC+'000162828026077513/R120.htm'; R118 = SEC+'000162828026077513/R118.htm'; R36 = SEC+'000162828026077513/R36.htm'
XB = 'https://data.sec.gov/api/xbrl/companyfacts/CIK0002110105.json'
CALL2 = 'https://stockanalysis.com/stocks/qnt/transcripts/717325-q2-2026/'; CALL3 = 'https://stockanalysis.com/stocks/qnt/transcripts/730312-q3-2026/'; BERN = 'https://stockanalysis.com/stocks/qnt/transcripts/834990-investor-update/'; UBS = 'https://stockanalysis.com/stocks/qnt/transcripts/821824-30th-annual-ubs-global-technology-and-ai-conference/'
TQI = 'https://thequantuminsider.com/how-big-is-the-quantum-computing-market/'; BCG = 'https://www.bcg.com/publications/2024/long-term-forecast-for-quantum-computing-still-looks-bright'; MCK = 'https://postquantum.com/industry-news/mckinsey-quantum-monitor-2026/'
IBMQ = 'https://newsroom.ibm.com/2026-12-10-ibm-showcases-scale-of-its-quantum-business-projects-annual-revenue-potential-of-30-billion-within-a-decade'
JUDG = 'Judgment'
BRB = 'The Base Rate Book, Credit Suisse, 2016, Exhibit 4 (decile with sales up to $325M): https://josephnoko.com/wp-content/uploads/2024/04/The-Base-Rate-Book-Michael-Mauboussin.pdf'

def history():
    """No 10-K exists yet, so std.standard() cannot build this. Same line definitions, taken from the same XBRL file (latest filing wins)."""
    G = json.load(open(market.RAW/'facts_QNT.json'))['facts']['us-gaap']; src = []
    def x(tag, end, start=None, lab=None, fr='Q'):
        c = [r for u in G.get(tag, {}).get('units', {}).values() for r in u if r['end'] == end and r.get('start') == start]
        if not c: return None
        r = max(c, key=lambda r: r['filed']); src.append((lab or tag, fr, end, r['val'], tag+(f' from {start}' if start else ''), r['form'], r['accn'], r['filed'])); return r['val']/1e6
    fl = dict(rev='Revenues', rnd='ResearchAndDevelopmentExpense', sm='SellingAndMarketingExpense', ga='GeneralAndAdministrativeExpense', costs='CostsAndExpenses', ebit='OperatingIncomeLoss', pbt='IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest', tax='IncomeTaxExpenseBenefit', ni='ProfitLoss', da='DepreciationDepletionAndAmortization', am='AmortizationOfIntangibleAssets', sbc='ShareBasedCompensation',
              cfo='NetCashProvidedByUsedInOperatingActivities', cfi='NetCashProvidedByUsedInInvestingActivities', cff='NetCashProvidedByUsedInFinancingActivities', fx='EffectOfExchangeRateOnCashCashEquivalentsRestrictedCashAndRestrictedCashEquivalentsIncludingDisposalGroupAndDiscontinuedOperations', capex='PaymentsToAcquireProductiveAssets', hw='SalesTypeLeaseLeaseIncome',
              dcash='CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalentsPeriodIncreaseDecreaseIncludingExchangeRateEffect')
    def cum(s, e, fr='Q'): return {k: x(t, e, s, k, fr) or 0.0 for k, t in fl.items()}
    # IPO proceeds and preferred stock are the only share sales
    iss = {('2024-01-01', '2024-12-31'): 140.549, ('2025-01-01', '2025-09-30'): 601.1, ('2025-01-01', '2025-12-31'): 824.834, ('2026-01-01', '2026-06-30'): 1628.77, ('2026-01-01', '2026-09-30'): 1628.77}
    Y = {k: dict(cum(*k, fr), iss=iss.get(k, 0.0)) for k, fr in [(('2024-01-01', '2024-12-31'), 'A'), (('2025-01-01', '2025-12-31'), 'A'), (('2025-01-01', '2025-06-30'), 'Q'), (('2025-01-01', '2025-09-30'), 'Q'), (('2026-01-01', '2026-06-30'), 'Q'), (('2026-01-01', '2026-09-30'), 'Q')]}
    # First quarters: income statement = half year less second quarter (dossier); cash flow from the June prospectus summary table
    def q1(y, cfo, cfi, dc, capex):
        o = {k: fv(f'{f}_Q1_{y}')/1e6 for k, f in dict(rev='rev', rnd='rd', sm='sm', ga='ga', ebit='oploss', ni='netloss', hw='rev_hw').items()}
        half = Y['2025-01-01', '2025-06-30'] if y == '25' else Y['2026-01-01', '2026-06-30']; q2s = '2025-04-01' if y == '25' else '2026-04-01'; q2e = '2025-06-30' if y == '25' else '2026-06-30'
        for k in ('pbt', 'tax'): o[k] = half[k]-(x(fl[k], q2e, q2s, k) or 0)
        o['am'] = half['am']-x(fl['am'], q2e, q2s, 'am'); dep2 = x('Depreciation', q2e, q2s, 'dep'); dep = x('Depreciation', q2e, half and ('2025-01-01' if y == '25' else '2026-01-01'), 'dep')-dep2
        o['da'] = o['am']+dep+(half['da']-half['am']-dep-dep2)/2; o['sbc'] = 0.0; o['iss'] = 0.0; o['cfo'], o['cfi'], o['cff'], o['dcash'], o['capex'] = cfo, cfi, 0.0, dc, capex; o['fx'] = dc-cfo-cfi; o['costs'] = o['rev']-o['ebit']
        for k, v in (('cfo', cfo), ('cfi', cfi), ('dcash', dc)): src.append((k, 'Q', q2e[:4]+'-03-31', v*1e6, 'Summary cash flow table', '424B4', IPO, '2026-06-04'))
        return o
    a25, a26 = q1('25', -32.733, -15.423, -47.401, 15.423), q1('26', -62.899, -22.657, -85.631, 22.657)
    sub = lambda a, b: {k: a[k]-b[k] for k in a if k in b}
    h25, n25, y25, h26, n26 = (Y[k] for k in [('2025-01-01', '2025-06-30'), ('2025-01-01', '2025-09-30'), ('2025-01-01', '2025-12-31'), ('2026-01-01', '2026-06-30'), ('2026-01-01', '2026-09-30')])
    Qd = {'2025-03-31': a25, '2025-06-30': sub(h25, a25), '2025-09-30': sub(n25, h25), '2025-12-31': sub(y25, n25), '2026-03-31': a26, '2026-06-30': sub(h26, a26), '2026-09-30': sub(n26, h26)}
    Ad = {'2024-12-31': Y['2024-01-01', '2024-12-31'], '2025-12-31': y25}
    def line(o, months):
        lic = max(0, o['am']-2.839*months/3)  # amortization of the 2025 licence: the company leaves it out of gross profit
        cor = o['costs']-o['am']-o['rnd']-o['sm']-o['ga']; z = dict(rev=o['rev'], cogs=cor+o['am']-lic, rnd=o['rnd'], sga=o['sm']+o['ga']+lic, ebit_rep=o['ebit'], int_exp=0.0, int_inc=o['pbt']-o['ebit'], tax=o['tax'], ni_rep=o['ni'], da=o['da'], sbc=o['sbc'], shares_wtd=None,
                 cfo=o['cfo'], capex=o['capex'], acq=0.0, cfi_oth=o['cfi']+o['capex'], equity_iss=o['iss'], cff_oth=o['cff']-o['iss'], fx=o['fx'], dcash_rep=o['dcash'], seg_hel=o['hw'], seg_apo=0.0, seg_cld=o['rev']-o['hw'], seg_ftc=0.0)
        z['other_opex'] = z['rev']-z['cogs']-z['rnd']-z['sga']-o['ebit']; return z
    H = {'A': {e: line(o, 12) for e, o in Ad.items()}, 'Q': {e: line(o, 3) for e, o in Qd.items()}}
    # balance sheets. Licence obligation is shown as debt: fixed payments of 10 a year
    def bs(e, lic, ar, inv, op_lease_cur, fr):
        g = lambda t: x(t, e, None, t, fr) or 0.0; A = g('Assets'); ca = g('AssetsCurrent'); o = dict(cash=g('CashAndCashEquivalentsAtCarryingValue'), ar=ar, inv=inv, ppe=g('PropertyPlantAndEquipmentNet'), intang=g('FiniteLivedIntangibleAssetsNet'), goodwill=g('Goodwill'), assets_rep=A)
        o['oca'] = ca-o['cash']-ar-inv; o['onca'] = A-ca-o['ppe']-o['intang']-o['goodwill']; cl = g('ContractWithCustomerLiability'); lc = min(lic, 4.607) if e == '2026-09-30' else 0.0
        o['cl'] = cl; o['debt'] = lic; o['ocl'] = op_lease_cur; o['ap'] = g('LiabilitiesCurrent')-cl-op_lease_cur-lc
        o['equity'] = g('StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest')+g('TemporaryEquityCarryingAmountAttributableToParent'); o['oncl'] = A-o['equity']-g('LiabilitiesCurrent')-(lic-lc); return o
    B = {'2024-12-31': (0.0, 5.22, 0.0, 2.56), '2025-12-31': (55.345, 5.672, 0.0, 3.31), '2026-06-30': (55.345, 3.35, 0.0, 2.79), '2026-09-30': (59.952, 3.590, 8.057, 2.858)}
    for e, v in B.items():
        if e in H['A']: H['A'][e].update(bs(e, *v, 'A'))
        if e in H['Q']: H['Q'][e].update(bs(e, *v, 'Q'))
    bk = {'2025-12-31': 80.7, '2026-03-31': 76.8, '2026-06-30': 74.2, '2026-09-30': 149.4}; bo = {'2025-03-31': 1.9, '2025-12-31': 67.1, '2026-03-31': 1.3, '2026-06-30': 4.3, '2026-09-30': 84.0}; cs = {'2025-03-31': 124.942, '2025-06-30': 68.865, '2025-09-30': 617.15, '2025-12-31': 762.642, '2026-03-31': 677.011, '2026-06-30': 2106.686, '2026-09-30': 1936.114}
    for e, o in H['Q'].items():
        o['k_c'] = cs[e]
        if e in bk: o['k_b'] = bk[e]
        if e in bo: o['k_o'] = bo[e]
    H['A']['2025-12-31'].update(k_b=80.7, k_o=79.3, k_c=762.642); H['A']['2024-12-31'].update(k_c=172.343)
    for k, r in FACT.items(): src.append((r['description'], '', r['period_or_asof'], r['value']+' '+r['unit'], k, r['type'], r['source_url'], '2026-12-24'))
    return H, src

def backlog(m, ws):
    m.title('Backlog', 'Firm backlog: when it turns into revenue, and the $104M against $89.6M', 'Company percentages from the December filing. Splits by calendar year are my arithmetic: even within each 12-month window.')
    m.head(ws, 4, ['US$ millions', 'To Sep 2027', 'Oct 2027 to Sep 2028', 'Oct 2028 to Sep 2029', 'Oct 2029 to Sep 2030', 'Later', 'Total'])
    m.put(ws, 5, 1, 'Share of firm backlog expected (cumulative)')
    for j, v in enumerate((.469, .826, .941, .992, 1)): m.put(ws, 5, 2+j, v, 'p', '0000FF')
    m.put(ws, 6, 1, 'Firm backlog converting in the window'); m.put(ws, 6, 7, 149.4, 'm', '0000FF', bold=True)
    for j in range(5): m.put(ws, 6, 2+j, f'=$G$6*({L(2+j)}5'+(f'-{L(1+j)}5)' if j else ')'), 'm')
    m.head(ws, 8, ['By calendar year', 'Q4 2026', 2027, 2028, 2029, 'After 2029', 'Total']); m.put(ws, 9, 1, 'If everything arrives on time')
    c0 = L(m.col['fy', 0]); m.put(ws, 9, 2, 8.5, 'm', '0000FF'); m.put(ws, 9, 3, '=B6-B9+C6/4', 'm'); m.put(ws, 9, 4, '=C6*3/4+D6/4', 'm'); m.put(ws, 9, 5, '=D6*3/4+E6/4', 'm'); m.put(ws, 9, 6, '=E6*3/4+F6', 'm'); m.put(ws, 9, 7, '=SUM(B9:F9)', 'm')
    m.put(ws, 9, 8, 'Q4 2026 is my estimate: guidance implies 8.7 to 11.7 of revenue, most of it from signed work')
    for i, n in enumerate(CASES):
        r = 10+i; m.put(ws, r, 1, f'{n} case: revenue taken from this backlog (Oracle machine plus cloud, Singapore and research)')
        for y in range(4): m.put(ws, r, 2+y, f"={m.ref(n,'bk_s','fy',y)}+{m.ref(n,'bk_m','fy',y)}", 'm')
        m.put(ws, r, 6, '='+'+'.join(f"{m.ref(n,'bk_s','fy',y)}+{m.ref(n,'bk_m','fy',y)}" for y in range(4, 11)), 'm'); m.put(ws, r, 7, f'=SUM(B{r}:F{r})', 'm')
        m.checks.append((f'{n}: revenue taken from firm backlog does not exceed the 149.4 reported', f'=Backlog!G{r}<=149.5'))
    m.sec(ws, 15, 'Which bookings figure is firm?', 7)
    for i, (a, v, f) in enumerate([('Firm backlog, 30 June 2026', 74.2, 'm'), ('Less revenue in the third quarter', -9.05, 'm'), ('Firm backlog, 30 September 2026', 149.4, 'm'), ('New firm orders in the quarter (derived)', '=B18-B16-B17', 'm'), ('Prospectus: nine-month bookings less first half (89.6 less 5.6)', '=89.6-5.6', 'm'), ('Bookings stated on the call for the quarter', 98, 'm'), ('Not in firm backlog', '=B21-B19', 'm')]): m.put(ws, 16+i, 1, a); m.put(ws, 16+i, 2, v, f, '0000FF' if not isinstance(v, str) else None)
    m.put(ws, 24, 1, 'I model from firm backlog. The company has not explained the gap; the unpriced part of the second hyperscaler deal is one candidate (my inference).')
    ws.column_dimensions['A'].width = 84
    for c in 'BCDEFG': ws.column_dimensions[c].width = 16

def mkt(m, ws):
    m.title('Market', 'How big is the market, and what share do my cases need?', 'Vendor sales only: what machine makers and software firms collect. Value to users is a different, much larger number and is not a market for Quantinuum.')
    m.head(ws, 4, ['Forecast of vendor sales, US$ billions', 'Year', 'Low', 'Middle', 'High', 'Source'])
    rows = [('Quantum Insider', 2025, None, 1.79, None, TQI), ('Quantum Insider', 2030, 3.2, 5.41, 9.5, TQI), ('Quantum Insider', 2035, None, 15.2, None, TQI), ('BCG, vendors only', 2030, 1, 1.5, 2, BCG), ('BCG, vendors only', 2040, 90, 130, 170, BCG), ('McKinsey, computing (second hand)', 2035, 43, 57, 71, MCK), ('IBM alone, "potential" within a decade', 2036, None, 30, None, IBMQ), ('BCG, value to USERS (not a market for vendors)', 2040, 450, 650, 850, BCG)]
    for i, x in enumerate(rows):
        for j, v in enumerate(x): m.put(ws, 5+i, 1+j, v if v is not None else 'n/a', 'n2' if j in (2, 3, 4) else None, '0000FF' if j in (2, 3, 4) else None)
    m.put(ws, 13, 1, 'Quantum Insider 2030 to 2035 growth a year'); m.put(ws, 13, 4, '=(D7/D6)^(1/5)-1', 'p'); m.put(ws, 14, 1, 'Quantum Insider carried to 2036 at that growth'); m.put(ws, 14, 2, 2036); m.put(ws, 14, 4, '=D7*(1+D13)', 'n2')
    r = 16; m.head(ws, r, ['My cases', '']+[m.fyl[y] for y in range(11)])
    for n in CASES:
        for lab, k, f in [('total vendor market, $B', 'mk_t', 'n2'), ('of which error-corrected machines, $B', 'fm_d', 'n2'), ('Quantinuum revenue, $M', 'rev', 'm0'), ('share of the whole market', 'mk_s', 'p'), ('error-corrected machines sold in the year', 'ap_u', 'n2'), ('error-corrected machines it runs for rent', 'fl_n', 'n2')]:
            r += 1; m.put(ws, r, 1, f'{n}: {lab}')
            for y in range(11):
                c = m.ref(n, k, 'fy', y); m.put(ws, r, 3+y, f'={c}/1000' if k == 'mk_t' else f'={c}/1000' if k == 'fm_d' else '='+c, f)
        r += 1
    m.put(ws, r+1, 1, 'FY26 shares use full-year revenue. Market curve = size it grows toward / (1 + e^(-speed x (year - arrival year - delay))), and nothing before the arrival year.', italic=True)
    ws.column_dimensions['A'].width = 58
    for c in 'BCDEFGHIJKLM': ws.column_dimensions[c].width = 12

def needs(m, ws):
    m.title('PriceNeeds', 'What must 2036 look like for today\'s price to be fair?', 'Replaces the ReverseDCF table for this company: that table stops at 70% growth a year, and today\'s price needs more from a $29M start.')
    s = lambda k: f"Base!$D${m.sr[k]}"; p = m.G['price']; yrs = m.val('Base', 'y10')
    for i, (a, f, fm, why) in enumerate([('Share price today', '='+p, 'px', ''), ('Return a year wanted (base discount rate)', '='+s('wacc'), 'p', 'Inputs'), ('Years to the end of 2036', '='+yrs, 'n2', ''), ('Share price needed at the end of 2036', '=B4*(1+B5)^B6', 'px', ''), ('Diluted shares then (bull case)', '='+m.ref('Bull', 'sh', 'fy', 10), 'm', 'If the price holds up, new shares are sold at good prices, so the bull count fits. The base count is much higher because it assumes raises near $20, and would overstate the need'), ('Market value needed, $M', '=B7*B8', 'm0', ''), ('Trailing revenue today, $M', f"={m.ref('Base','ttm','aq',3)}", 'm', '')]):
        m.put(ws, 4+i, 1, a, bold=i == 5); m.put(ws, 4+i, 2, f, fm, bold=i == 5); m.put(ws, 4+i, 3, why, italic=True)
    m.head(ws, 12, ['If buyers in 2036 pay this many times sales', 6, 9, 12, 15]); lab = [('Revenue needed in 2036, $M', lambda c: f'=$B$9/{c}12', 'm0'), ('Growth a year for ten years', lambda c: f'=({c}13/$B$10)^(1/10)-1', 'p'), ('Share of the Quantum Insider market in 2036', lambda c: f'={c}13/1000/Market!$D$14', 'p'), ('Share of the middle McKinsey market (2035)', lambda c: f'={c}13/1000/Market!$D$10', 'p'), ('Share of IBM\'s own $30B ambition', lambda c: f'={c}13/1000/Market!$D$11', 'p'), ('Multiple of my base revenue in 2036', lambda c: f"={c}13/{m.ref('Base','rev','fy',10)}", 'x')]
    for j in range(4): ws.cell(12, 2+j).number_format = '0"x"'
    for i, (a, f, fm) in enumerate(lab):
        m.put(ws, 13+i, 1, a, bold=i < 2)
        for c in 'BCDE': m.put(ws, 13+i, 'ABCDE'.index(c)+1, f(c), fm, bold=i < 2)
    m.put(ws, 20, 1, 'For comparison, trailing EV / sales on 24 December 2026: Nvidia 9.4x, ASML 11.1x, IBM 4.7x, IonQ 35.8x (StockAnalysis). A company with $5B or more of sales is normally priced nearer the first three.', italic=True)
    m.sec(ws, 22, 'Cash life by case, US$ millions', 13); m.head(ws, 23, ['', '']+[m.fyl[y] for y in range(11)]); r = 23
    for n in CASES:
        for a, k in (('free cash flow', 'fcf'), ('new shares sold', 'raise_t'), ('cash at year end', 'cash')):
            r += 1; m.put(ws, r, 1, f'{n}: {a}')
            for y in range(11): m.put(ws, r, 3+y, ('='+m.ref(n, 'raise_s', 'fy', y)+'+'+m.ref(n, 'raise_x', 'fy', y)) if k == 'raise_t' else '='+m.ref(n, k, 'fy', y), 'm0')
    m.checks.append(('PriceNeeds: market value needed matches price path', "=ABS(PriceNeeds!B9-PriceNeeds!B7*PriceNeeds!B8)<1"))
    ws.column_dimensions['A'].width = 58
    for c in 'BCDEFGHIJKLM': ws.column_dimensions[c].width = 12

def longcurve(m, ws):
    """Cash flows after 2036 on the case's own market curve. The engine's fade starts at 20% growth at most, too low for a market that has just opened."""
    m.title('LongCurve', 'Cash flow value on the full market curve to 2051', 'Forecast cash flows to 2036 come from the case sheets. After that, revenue follows the same market curve and share; profit = part kept from each extra dollar less fixed costs, capped at the mature margin.')
    for i, n in enumerate(CASES):
        r = 4+i*LC; s = lambda k: f'{n}!$D${m.sr[k]}'; y36 = lambda k: m.ref(n, k, 'fy', 10); C = [L(3+j) for j in range(15)]
        m.head(ws, r, [f'{n} case, US$ millions', 'FY36']+list(range(2037, 2052)))
        lab = ['Vendor market for error-corrected machines', 'Quantinuum revenue', 'Operating profit after stock pay', '   as % of revenue', 'Tax losses used', 'Tax losses left', 'Tax', 'New plant and working capital', 'Free cash flow', 'Years from today (mid-year)', 'Present value']
        for j, a in enumerate(lab): m.put(ws, r+1+j, 1, a, bold=j in (1, 8))
        m.put(ws, r+1, 2, '='+y36('fm_d'), 'm0'); m.put(ws, r+2, 2, '='+y36('rev'), 'm0'); m.put(ws, r+3, 2, '='+y36('ebit'), 'm0'); m.put(ws, r+4, 2, f'=B{r+3}/B{r+2}', 'p'); m.put(ws, r+6, 2, '='+y36('nol_u'), 'm0'); T = f"(({n}!{L(m.lastcol)}$5-{m.G['valdate']})/365)"
        for j, c in enumerate(C):
            pc = L(2+j); y = f'{c}${r}'; p = lambda k, f, fm='m0': m.put(ws, r+k, 3+j, f, fm)
            p(1, f"=IF({y}<{s('arr')},0,{s('fm_cap')}*1000/(1+EXP(-{s('fm_k')}*({y}-{s('arr')}-{s('fm_h')}))))*(1+{s('tg')})^MAX(0,{y}-2041)")
            p(2, f"={c}{r+1}*{s('ft_sh')}+(B{r+2}-{y36('ft_rev')})*(1+{s('tg')})^({y}-2036)".replace('(B', '($B'))
            p(3, f"=MIN({s('tm')}*{c}{r+2},{s('cm')}*{c}{r+2}-({s('cm')}*$B{r+2}-$B{r+3})*(1+{s('tg')})^({y}-2036))"); p(4, f'={c}{r+3}/{c}{r+2}', 'p')
            p(5, f"=MIN({pc}{r+6},{s('nol_lim')}*MAX(0,{c}{r+3}))"); p(6, f"={pc}{r+6}+MAX(0,-{c}{r+3})-{c}{r+5}"); p(7, f"={s('tax_rate')}*(MAX(0,{c}{r+3})-{c}{r+5})")
            p(8, f"=MAX(0,{c}{r+2}-{pc}{r+2})/{s('s2c')}"); p(9, f'={c}{r+3}-{c}{r+7}-{c}{r+8}'); p(10, f'={T}+{y}-2037+0.5', '0.00'); p(11, f"={c}{r+9}/(1+{s('wacc')})^{c}{r+10}")
        z = C[-1]; q = r+12; g = s('tg'); w = s('wacc'); A = lambda k: m.val(n, k)
        res = [('Present value to 2036 (case sheet)', '='+A('pvf'), 'm0'), ('Present value, 2037 to 2051', f'=SUM(C{r+11}:{z}{r+11})', 'm0'), ('Present value after 2051', f"={z}{r+3}*(1-{s('tax_rate')})*(1+{g})*(1-{g}/{s('ronic')})/({w}-{g})/(1+{w})^{z}{r+10}", 'm0'), ('Net cash and other claims today', f"={A('eq0')}-{A('ev')}", 'm0'), ('Value of the equity', f'=SUM(B{q}:B{q+3})', 'm0'), ('Diluted shares today (m)', '='+m.named['sh_fd'], 'm'), ('VALUE PER SHARE', f'=MAX(0.01,B{q+4}/B{q+5})', 'px')]
        for j, (a, f, fm) in enumerate(res): m.put(ws, q+j, 1, a, bold=j == 6); m.put(ws, q+j, 2, f, fm, bold=j == 6)
        m.put(ws, q, 4, 'Check: value at the end of FY31 on these cash flows, as a multiple of FY31 sales'); D5 = L(m.col['fy', 5]); w5 = f"(({n}!{D5}$5-{m.G['valdate']})/365)"
        m.put(ws, q+1, 4, f"=(SUMPRODUCT({n}!{L(m.col['fy', 6])}{m.pos['pv']}:{L(m.lastcol)}{m.pos['pv']})+B{q+1}+B{q+2})*(1+{w})^{w5}/{m.ref(n, 'rev', 'fy', 5)}", 'x')
        m.checks.append((f'{n}: long curve meets the case sheet in 2036', f"=ABS({s('fm_cap')}*1000/(1+EXP(-{s('fm_k')}*(2036-{s('arr')}-{s('fm_h')})))*(2036>={s('arr')})-{y36('fm_d')})<0.5"))
    ws.column_dimensions['A'].width = 48
    for j in range(2, 18): ws.column_dimensions[L(j)].width = 11
LC = 21
def cash_value(m, si):
    if si == 0: return '=Sale!$B$16'
    lc = f"LongCurve!$B${4+si*LC+18}"; p = f"$D${m.sr['sale_p']}"
    return f"=({p}*Sale!$C$16+(1-{p})/2*{lc})/((1+{p})/2)" if si == 1 else '='+lc

def grid(m, ws):
    m.title('ArrivalGrid', 'How the base value moves with the year useful machines arrive, the market size and the share', 'Fixed results: full model runs made by companies/QNT/grid.py on the date shown. They do not update when Inputs change; run grid.py again.')
    p = P/'grid.json'
    if not p.exists(): m.put(ws, 4, 1, 'Not run yet'); return
    G = json.loads(p.read_text()); m.put(ws, 3, 1, 'Run on '+G['date']); r = 5
    for t in G['tables']:
        m.sec(ws, r, t['title'], 8); r += 1; m.head(ws, r, [t['corner']]+t['cols'])
        for lab, v in zip(t['rows'], t['v']):
            r += 1; m.put(ws, r, 1, lab)
            for j, z in enumerate(v): m.put(ws, r, 2+j, z, 'px', '0000FF')
        r += 2
    m.sec(ws, r, 'One change at a time, base case', 8); r += 1; m.head(ws, r, ['Change', 'Value per share', 'Cash flow value', 'Year-5 exit value'])
    for lab, a, b, c in G['one']:
        r += 1; m.put(ws, r, 1, lab); [m.put(ws, r, 2+j, z, 'px', '0000FF') for j, z in enumerate((a, b, c))]
    ws.column_dimensions['A'].width = 70
    for c in 'BCDEFGH': ws.column_dimensions[c].width = 16

SALE_Y = {'Bear': 3, 'Base': 2}  # bear: end of 2029; base: end of 2028
def sale(m, ws):
    m.title('Sale', 'What a sale of the whole company would pay', 'Bear: sold at the end of 2029 with half the weight. Base: a chance of a sale at the end of 2028. The buyer pays for the technology plus the cash that is left on the day.')
    m.head(ws, 4, ['US$ millions', 'Bear', 'Base', 'Why']); s = lambda n, k: f"{n}!$D${m.sr[k]}"
    rows = [('Year end of the sale', lambda n, y, c: f"={n}!{L(m.col['fy', y])}$5", 'd', ''), ('Price for technology, contracts and staff', lambda n, y, c: '='+s(n, 'bu_t'), 'm0', 'Inputs'), ('Cash left on the day', lambda n, y, c: '='+m.ref(n, 'cash', 'fy', y), 'm0', 'Not today\'s cash'), ('Less licence debt', lambda n, y, c: '=-'+m.ref(n, 'debt', 'fy', y), 'm0', ''), ('Other claims and assets', lambda n, y, c: '='+s(n, 'other_claims'), 'm0', 'Inputs'), ('Less closing and severance costs', lambda n, y, c: '=-'+s(n, 'bu_c'), 'm0', 'Inputs'),
            ('Paid for the equity', lambda n, y, c: f'=SUM({c}6:{c}10)', 'm0', ''), ('Less tax agreement: cash due at once to the old owners', lambda n, y, c: f"=-{s(n, 'tra_p')}*{c}11", 'm0', 'Prospectus: a change of control brings "an immediate cash payment". The size is my estimate, see Inputs'), ('Left for all holders', lambda n, y, c: f'={c}11+{c}12', 'm0', ''), ('Diluted shares then (m)', lambda n, y, c: '='+m.ref(n, 'sh', 'fy', y), 'm', ''), ('Per share on the day', lambda n, y, c: f'={c}13/{c}14', 'px', ''),
            ('PER SHARE TODAY', lambda n, y, c: f"=MAX(0.01,{c}15)/(1+{s(n, 'wacc')})^(({c}5-{m.G['valdate']})/365)", 'px', 'Discounted'), ('Weight in the case value', lambda n, y, c: '='+(s(n, 'w_cust') if n == 'Bear' else s(n, 'sale_p')), 'p', '')]
    for i, (a, f, fm, why) in enumerate(rows):
        m.put(ws, 5+i, 1, a, bold=i in (6, 11)); m.put(ws, 5+i, 4, why, italic=True)
        for c, n in (('B', 'Bear'), ('C', 'Base')): m.put(ws, 5+i, ord(c)-64, f(n, SALE_Y[n], c), 'yyyy-mm-dd' if fm == 'd' else fm, bold=i in (6, 11))
    m.checks.append(('Base: sale chance and method weights agree', f"=ABS({s('Base', 'w_cust')}-(1+{s('Base', 'sale_p')})/2)+ABS({s('Base', 'w_exit')}-(1-{s('Base', 'sale_p')})/2)<0.0001"))
    m.put(ws, 19, 1, 'Base value by method', bold=True); lc = f"LongCurve!$B${4+LC+18}"
    for i, (a, f, w) in enumerate([('Sale of the company, today', '=C16', '=C17'), ('Cash flows on the full market curve', '='+lc, '=(1-C17)/2'), ('Year-five sale of shares at a multiple', '='+m.val('Base', 'pvexit'), '=(1-C17)/2')]): m.put(ws, 20+i, 1, a); m.put(ws, 20+i, 2, f, 'px'); m.put(ws, 20+i, 3, w, 'p')
    m.put(ws, 23, 1, 'Base value per share', bold=True); m.put(ws, 23, 2, '=SUMPRODUCT(B20:B22,C20:C22)', 'px', bold=True); m.checks.append(('Base: Sale tab adds up to the case value', f"=ABS(Sale!B23-{m.val('Base', 'val')})<0.001"))
    ws.column_dimensions['A'].width = 58; ws.column_dimensions['D'].width = 90
    for c in 'BC': ws.column_dimensions[c].width = 16

def config():
    H, src = history(); q = H['Q']['2026-09-30']; date, price = market.close('QNT')
    B = lambda be, ba, bu: {'Bear': be, 'Base': ba, 'Bull': bu}; ser = []
    def s(k, lab, u, f, v, why, source=JUDG, *seed): ser.append((k, lab, u, f, v, why, source, *seed))
    s('yr', 'Calendar year', '#', 'i', list(range(2026, 2037)), 'Used to place the arrival year', 'Calendar')
    # ---- signed work
    s('bk_s', 'Firm backlog turned into cloud, Singapore, research and support revenue', '$m', 'm', B([8.5, 28, 26, 13, 8, 2, 0, 0, 0, 0, 0], [8.5, 36, 34, 15, 8, 2, 0, 0, 0, 0, 0], [9, 39, 35, 14, 6, 1, 0, 0, 0, 0, 0]),
      ['Singapore slips again and about a fifth of the signed service work is delayed or cancelled', 'The filing gives 46.9% / 82.6% / 94.1% / 99.2% within 1, 2, 3 and 4 years. That is about 74 in calendar 2027 for machine and services together if nothing slips; I take 68', 'Everything on time'], R120)
    s('bk_m', 'Firm backlog turned into machine revenue (Oracle)', '$m', 'm', B([0, 12, 24, 0, 0, 0, 0, 0, 0, 0, 0], [0, 32, 13, 0, 0, 0, 0, 0, 0, 0, 0], [0, 40, 5, 0, 0, 0, 0, 0, 0, 0, 0]),
      ['Delivery slips into 2028', 'The company expects full deployment "later next year", most revenue on delivery. Price is not disclosed: Oracle and other deals signed by 11 August totalled about 75 at most, so I use 45 for the machine. Part may fall into 2028', 'Delivered by the third quarter'], CALL3)
    # ---- new machines of today's kind and Sol
    s('pre_n', 'New orders delivered: Helios and Sol class machines', '#', 'n2', B([0, 0, .5, .8, .8, .8, .8, .8, .8, .8, .8], [0, 0, 1, 1.6, 2, 2.4, 2.4, 2.2, 2, 1.5, 1], [0, .3, 2, 3, 4, 4, 4, 3, 2, 1, 1]),
      ['Governments buy a machine every year or two', 'The company has booked two machines in five quarters (Singapore, Oracle). Fractions are averages. Sol starts as a cloud system, so few are sold at first. Fades once better machines arrive', 'Second hyperscaler and more governments buy'], CALL3)
    s('pre_p', 'Price per machine', '$m', 'm', B([0, 42, 42, 45, 45, 45, 45, 45, 45, 45, 45], [0, 45, 50, 58, 66, 72, 75, 75, 75, 75, 75], [0, 50, 60, 75, 88, 95, 95, 95, 95, 95, 95]),
      ['Rivals sell near 33 to 41 (IonQ to South Korea, QuEra to Japan)', 'The finance chief puts the "system value" of a Helios in the "high tens of millions" and Sol a step above. That is value over its life by cloud or sale, not a price. I start lower because rival sales cluster at 33 to 41 and the 75 ceiling on the Oracle quarter includes other deals', 'Company language taken at face value'], BERN)
    s('pre_c', 'Cash cost to build, % of machine price', '%', 'p', B([.55]*11, [.5, .5, .5, .48, .47, .46, .46, .46, .46, .46, .46], [.45]*11), 'No finished-machine cost is disclosed. At least 8.1 has been spent on one unfinished Helios, and RIKEN\'s older machine carried about 5 against a 21.6 lease, but early build costs went through R&D. The company aims for a gross margin above 50% over time', 'Judgment; '+Q3)
    # ---- cloud on today's machines
    s('cl_n', 'Own machines rented out by the cloud (Helios and Sol)', '#', 'n1', B([3, 3, 4, 4, 4, 4, 4, 4, 4, 4, 4], [3, 4, 5, 6, 7, 7, 7, 7, 6, 5, 4], [3, 4, 6, 8, 9, 9, 8, 7, 6, 5, 4]), 'Three machines run in Colorado today. Sol assembly starts in early 2027 and it is "positioned to be a cloud system"', P424)
    s('cl_r', 'New cloud and research revenue per own machine a year (on top of signed work)', '$m', 'm', B([0, 1, 2.5, 5, 6.5, 8, 8.5, 9, 9, 9, 9], [.5, 1.2, 3.5, 7.5, 10, 11.5, 12, 12, 12, 12, 12], [.7, 1.8, 6, 11, 14, 15, 15, 15, 15, 15, 15]),
      ['Free access elsewhere and small budgets', 'All cloud, research and support revenue in Q3 26 was 35 a year, or about 12 for each of the three machines. New contracts must replace the signed ones as those run out, so this climbs back to about 12', 'More hours sold and a place in the last stage of the US defence programme (DARPA Stage C, up to 300 in total)'], R118)
    s('su_p', 'Support income, % of machine sales to date', '%', 'p', [.05]+[.07]*10, 'Typical for complex systems; not disclosed for Quantinuum', JUDG)
    s('cld_c', 'Cash cost of cloud, research and support, % of its revenue', '%', 'p', B([.27, .30, .32, .33, .33, .33, .33, .33, .33, .33, .33], [.27, .28, .28, .28, .28, .28, .28, .28, .28, .28, .28], [.26, .26, .25, .25, .25, .25, .25, .25, .25, .25, .25]), 'Adjusted gross margin was 74.6% in Q3 26 and 61.7% to 73.6% in earlier periods', PR3)
    # ---- market outside error-corrected machines (for share only)
    s('mk_pre', 'Vendor market before and outside error-corrected machines', '$b', 'n1', B([2.2, 2.4, 2.6, 2.8, 3.0, 3.2, 3.4, 3.6, 3.8, 4, 4.2], [2.3, 2.9, 3.6, 4.4, 5.4, 6.2, 6.4, 6.2, 5.8, 5.2, 4.6], [2.4, 3.4, 4.8, 6.6, 7, 7, 7, 6.5, 6, 5.5, 5]), ['BCG sees only 1 to 2 for vendors in 2030', 'Quantum Insider middle path: 1.79 in 2025 to 5.4 in 2030; then buyers move to error-corrected machines', 'Quantum Insider high path to 9.5 in 2030 together with error-corrected machines'], TQI+' ; '+BCG, 1.79)
    # ---- operating costs
    s('rd', 'R&D before the part that grows with success (cash, net of outside funding)', '$m', 'm', B([71, 285, 270, 215, 150, 105, 90, 85, 85, 85, 85], [71, 298, 318, 330, 290, 280, 280, 280, 280, 280, 280], [71, 315, 370, 420, 460, 490, 510, 530, 550, 570, 590]),
      ['Two more full years, then the board cuts after Apollo slips and money gets scarce', 'Q3 26 was 70.5 without stock pay, about 68 without depreciation. Management expects more spending on Sol and Apollo. IBM has a 10B plan. When Apollo misses 2029 the board narrows the programme: 15% less from 2031. Infleqtion\'s base has the same kind of review. I do not cut deeper, because the base still delivers in 2032 and keeps its share', 'Success attracts more programmes'], Q3)
    s('sg', 'Selling and administration before the part that grows with success (cash)', '$m', 'm', B([27.5, 108, 104, 92, 75, 62, 56, 54, 54, 54, 54], [27.5, 112, 118, 122, 114, 114, 117, 121, 125, 129, 133], [27.5, 118, 132, 146, 160, 172, 184, 196, 208, 220, 232]), 'Q3 26 was 37.0, less 9.5 of stock pay: 27.5 in the quarter. Base: about 10% lower after the 2029 review', Q3)
    s('sbc_d', 'Stock compensation', '$m', 'm', B([37, 135, 120, 95, 70, 50, 40, 36, 34, 34, 34], [37, 145, 142, 142, 130, 131, 138, 149, 162, 180, 202], [37, 155, 170, 195, 225, 265, 310, 360, 420, 490, 570]), 'Q3 26 was the first clean quarter at 37.2. 205.9 of awards already granted is still to be expensed over up to 2.4 years. The 5.8m unvested units are also in the share count, so there is a small double count. Base: about 12% lower after the 2029 review, with the smaller staff', R36)
    s('buyback', 'Cash paid for tax when staff shares vest (the company keeps those shares)', '$m', 'm', B([15, 40, 35, 28, 20, 15, 12, 11, 10, 10, 10], [15, 45, 43, 43, 39, 39, 41, 45, 49, 54, 61], [15, 50, 55, 60, 70, 80, 95, 110, 125, 145, 170]), 'It paid 38.8 in Q3 26 and 130.8 in nine months, mostly from the IPO. About 0.6m shares vest on 31 December. I use 30% of stock pay. This is a real use of cash that free cash flow leaves out', Q3)
    # ---- capital
    s('capex_core_d', 'Capex: labs, factory and own Helios and Sol machines', '$m', 'm', B([26, 90, 75, 50, 35, 28, 25, 25, 25, 25, 25], [28, 115, 120, 110, 100, 90, 90, 90, 90, 95, 100], [30, 135, 170, 180, 175, 170, 175, 185, 200, 215, 230]), 'Q3 26 was 25.5; nine months 64.7. Two or three new machines a year for the cloud plus a line for Apollo. No company plan is published', Q3)
    s('dep_core_r', 'Depreciation rate: labs and machines', '%', 'p', [.13, .14, .15, .16, .17, .17, .17, .17, .17, .17, .17], 'Q3 26: 5.2 in the quarter on 151 of opening assets is 14% a year. 75 of the assets are not finished yet. Rises as they enter service', Q3)
    s('dep_fleet_r', 'Depreciation rate: error-corrected machines run for rent', '%', 'p', [.22]*11, 'About a five-to-seven-year life in a field that changes quickly', JUDG)
    s('amort_d', 'Amortization of intangibles', '$m a year', 'm', [4.2, 15.7, 15.7, 15.1, 5.7, 5.4, 5.4, 5.4, 5.4, 5.4, 5.4], 'Schedule in the accounts: 16.7 in 2026, 15.7, 15.7, 15.1, 5.7, then 43.0', P424)
    s('cash_yield', 'Interest earned on cash', '%', 'p', [.032, .033, .034, .034, .034, .034, .034, .034, .034, .034, .034], 'Q3 26 income of 14.3 plus about 1.4 of licence interest is 3.1% a year on opening cash of 2,107. Treasury bills pay more', Q3)
    s('px_index', 'Share price path used when shares are issued (multiple of today)', 'x', 'n2', B([1, .388, .149, .064, .028, .0144, .017, .019, .022, .026, .03], [1, .501, .278, .0912, .131, .105, .144, .195, .265, .357, .480], [1, .852, .4436, .641, .607, .563, .852, 1.295, 1.931, 2.835, 4.113]), 'Only affects how many shares stock pay and share sales cost. Follows each case\'s own year-5 and year-10 share price. Moved on 26 December 2026 with the year-5 multiples: old path x k^(year/5) to year 5, then moving to the year-10 price. In a year with a planned share sale it is the lower of that path and the case\'s own worth per share, so that new shares do not create value', JUDG)
    s('eq_raise', 'Planned share sales', '$m', 'm', B([0]*5+[29.1]+[0]*5, [0, 0, 0, 900, 0, 0, 0, 0, 0, 0, 0], [0, 0, 2000, 0, 0, 0, 0, 0, 0, 0, 0]), ['A small sale at the year-5 price. It brings the count to 1.5 times today\'s shares outstanding, the least the project\'s record supports for a bear case of a company this small. After that the model sells shares only if cash falls below the minimum', 'Management says cash lasts to break-even at the end of the decade. My spending does not: cash would be nearly gone in 2030. I assume the sale comes a year earlier', 'Raises from strength to build machines faster'], UBS)
    s('ar_pct', 'Receivables as % of revenue', '%', 'p', [.13, .15, .16, .17, .17, .17, .17, .17, .17, .17, .17], '12% now; machine buyers and governments pay in stages', Q3)
    s('inv_pct', 'Inventory as % of revenue', '%', 'p', [.5, .28, .24, .22, .2, .18, .17, .16, .15, .15, .15], 'First unfinished machine moved into inventory in Q3 26. Builds take most of a year', Q3)
    s('cl_pct', 'Customer advances as % of revenue', '%', 'p', [.2, .18, .16, .15, .14, .13, .12, .12, .12, .12, .12], '5.3 now, 18% of revenue. Machine orders usually bring deposits', Q3)
    s('repay_lic', 'Repayment: licence obligation', '$m', 'm', [0, 4.6, 5, 5.5, 6, 6.5, 7.1, 7.8, 8.5, 8.952, 0], 'Payments of 10 a year for ten years, part interest', Q3)
    s('rate_lic', 'Interest rate: licence obligation', '%', 'p', [.09]*11, '10 due within a year, of which 4.6 is principal: about 9% on 60', Q3)
    c = lambda k, lab, u, f, v, why, so=JUDG: (k, lab, u, f, v, why, so)
    scal = [
        c('prob', 'Probability', '%', 'p', [.50, .40, .10], 'Start from one market view, shared with Infleqtion: about one chance in four that the vendor market passes $57B by 2036. Times about 60% that Quantinuum is then one of the two or three leaders makes 15%. Five of those points are the big idea on Frontier, which is added separately, so the bull keeps 10%. Bear 50%: no one has shown the step that full error correction needs (magic states that improve with code size), ordinary computers keep solving the showcase problems, and only about 2% of companies this small grew faster than 45% a year for ten years. Base 40% is still far above that record: 1.9B of cash and 149 of signed work argue for it', BRB+' ; '+JUDG),
        c('wacc', 'Discount rate', '%', 'p', .12, '10-year Treasury 5.03% plus about 7 points, the same as Infleqtion, the other quantum company in this project. One point above most of the small loss-making names, because nearly all the value sits after 2032. IonQ\'s measured beta of 3.42 would give far more; net cash argues against going higher. Same in every case: the risk that the machines come late or never is in the scenarios', 'US Treasury 2026-12-23; StockAnalysis for beta'),
        c('arr', 'Arrival: first full year customers pay for work on error-corrected machines', 'year', 'i', [2037, 2032, 2030], 'Company: Apollo launched in 2029, so 2030 is on time and is my bull. Base is two years late: Sol is already "100 logical qubits" at a softer target, Singapore has slipped from late 2026 to spring 2027, and the company\'s own paper with SoftBank puts chemical accuracy after 2030. Bear: not inside my forecast', BERN),
        c('fm_cap', 'Error-corrected machines: vendor market it grows toward', '$b', 'n0', [70, 70, 115], 'Base: gives a total vendor market of about 19 in 2036, equal to Quantum Insider carried forward one year, and about 51 in 2040, against 90 to 170 from BCG. Bull: about 36 in 2035 and 104 in 2040, near McKinsey\'s low end and inside BCG\'s range', TQI+' ; '+BCG+' ; '+MCK),
        c('fm_k', 'Speed of the market curve', 'x', 'n2', .6, 'Early growth of about 80% a year, a doubling every 14 months. IonQ is growing faster now, from a small base'),
        c('fm_h', 'Years from arrival to half the final size', 'yrs', 'n1', 6.3, 'Places the first year at about 2% of the final size'),
        c('ft_sh', 'Quantinuum\'s share of that market', '%', 'p', [.04, .10, .14], 'It had 1.7% of 2025 vendor sales. It has the lowest published error rates but slow gates. IBM, Google, IonQ, PsiQuantum, QuEra, Atom with Microsoft, IQM and others are funded: ten equal suppliers would have 10% each. IBM alone wants 30B', IBMQ),
        c('ft_cl', 'Part of that revenue earned from renting machines (rest is machines sold)', '%', 'p', [.4, .4, .4], 'The company plans to sell systems to a few large buyers and rent to the rest. No split is given'),
        c('ap_p', 'Price of one error-corrected machine', '$m', 'm0', [120, 200, 300], 'Finance chief on system value, not price: "well north of hundreds of millions". No order exists. Changes the number of machines, not revenue', BERN),
        c('ap_c', 'Cash cost to build one', '$m', 'm0', [72, 96, 126], 'Not disclosed. Base margin of 52% and bull 58% against the company\'s "above 50%" over time', CALL2),
        c('fl_r', 'Rent earned per error-corrected machine a year', '$m', 'm0', [40, 75, 110], 'A buyer who pays 200 for a machine with a six-year life bears about 33 a year plus running costs. Rent must be about double that to pay for idle time'),
        c('fl_c', 'Running cost of rented machines, % of rent', '%', 'p', [.35, .28, .25], 'Close to today\'s cloud cost ratio before depreciation', PR3),
        c('rd_v', 'Extra R&D, % of error-corrected revenue', '%', 'p', [.12, .12, .13], 'Success must be defended. IBM and ASML spend steadily; makes total R&D about a fifth to a third of revenue in 2036'),
        c('sg_v', 'Extra selling cost, % of error-corrected revenue', '%', 'p', [.08, .07, .08], 'Sales, installation and support teams'),
        c('tg', 'Terminal growth', '%', 'p', [.025, .035, .035], 'Nominal economy-like growth'),
        c('tm', 'Terminal operating margin (after stock comp)', '%', 'p', [.05, .22, .30], 'IBM earns 18%, ASML 39% and Nvidia 66%. A crowded hardware market points nearer IBM. Base margin is still climbing in 2036, so the average after that must be higher', 'StockAnalysis statistics pages, 2026-12-24'),
        c('cm', 'Kept from each extra dollar of revenue after 2036, before fixed costs', '%', 'p', [.2, .33, .36], 'Built from the inputs above. Base: 60% of sales at a 52% margin and 40% at 72%, less 12% R&D, 7% selling cost and about 8% depreciation of rented machines. Bull: the same sum on its own inputs. Stock pay after 2036 grows only at the terminal rate, which leaves it near 4% of sales by 2051, as at large technology companies'),
        c('s2c', 'Revenue per dollar of new plant and working capital after 2036', 'x', 'n2', [1.5, 1.6, 1.75], 'Base and bull: revenue added from FY31 to FY36 divided by capex less depreciation plus working capital over the same years. Bear is not used'),
        c('ronic', 'Return on new capital after year 10', '%', 'p', [.10, .25, .32], 'Machines for rent and constant R&D need money; rivals compete away more over time'),
        c('tax_rate', 'Tax rate', '%', 'p', .24, 'Federal 21% plus state, UK 25%'), c('min_tax', 'Minimum annual cash tax (state, foreign)', '$m', 'm', 1, '0.4 to 0.6 paid in 2024 and 2025', XB),
        c('nol_lim', 'Share of taxable income that losses can offset', '%', 'p', .4, 'US losses are shared with the unit holders, who own over 80% of the operating company today, and past US losses went to the old owners. I let the listed company use about half of the normal 80%', P424),
        c('nol0', 'Tax losses available at start', '$m', 'm', 218, 'UK losses worth 54.5 of tax at 25%. US losses before the IPO passed to the old owners', XB),
        c('dep_cogs', 'Share of depreciation in cost of revenue', '%', 'p', .35, 'Rented machines; not disclosed'), c('dep_rnd', 'Share of depreciation in R&D', '%', 'p', .5, 'Test machines and labs; not disclosed'), c('am_cogs', 'Share of amortization in cost of revenue', '%', 'p', .68, '2.8 of 4.2 in Q3 26', PR3),
        c('sbc_cogs', 'Share of stock comp in cost of revenue', '%', 'p', .02, 'Q3 26: 0.7 of 37.2', Q3), c('sbc_rnd', 'Share of stock comp in R&D', '%', 'p', .725, 'Q3 26: 27.0 of 37.2', Q3),
        c('min_cash', 'Minimum cash before the model issues shares', '$m', 'm', [150, 300, 500], 'About nine months of spending in the base case; a year less in the bear after cuts'),
        c('other_claims', 'Other claims and assets', '$m', 'm', [42, 79, 96], 'Commerce Department money not yet received for shares it already holds: 56 at signing plus 60% of 44 on milestones (base). Plus 5.8 of long-dated RIKEN payments. Less half the 40 paid in December for a supplier\'s note in the bear, a quarter in the base. The tax agreement (85% of savings to the old owners) is left out on both sides: I count neither the savings nor the payments', Q3+' ; '+P424),
        c('exit_metric', 'Exit multiple basis (1 = EBITDA before stock comp, 2 = sales)', '#', 'i', 2, 'No case except the bull earns much EBITDA by 2031'), c('exit_eb5', 'Year-5 EV / EBITDA (not used)', 'x', 'x', 15, 'Not used'),
        c('exit_s5', 'Year-5 EV / sales', 'x', 'x', [1.24, 9.54, 9.54], 'The project formula (shared/scripts/fair_multiple.py), fitted on 1,864 past prices. Inputs are growth in 2031 and 2032, gross margin, and operating margin after stock pay. Base: 24%, 64% (counted as 60%), 49%, a loss. Bull: 41%, 43%, 58%, a loss. Both give 7.6. Then times 1.26, because five quantum companies sell at 4.6 times what the formula gives for them (industry_peers.csv); the ratio counts as 2 at most and to the power one third. Half of past companies like these sold between 5.8 and 15.6 times sales, so the band is wide. Before 26 December 2026: 2, 18 (half of IonQ at 35.8x) and 24. No exception: IonQ, IQM and Infleqtion sell at 36x to 60x for hoped-for growth, which the formula already counts. Bear: 0.5 times the middle', 'screen/frontier/multiples.md, section 8; data/processed/multiple_inputs.json; StockAnalysis, see Comps'),
        c('exit_eb10', 'Year-10 EV / EBITDA (not used)', 'x', 'x', 15, 'Not used'), c('exit_s10', 'Year-10 EV / sales', 'x', 'x', [1.44, 10.69, 11.97], 'Same formula with 2036 growth and margins and the next year on the LongCurve tab (bear: 2036 growth twice). Before: 1.5, 6 and 7.5. My own cash flows after 2036 support less, about 4x. Only used for the 10-year return', 'data/processed/multiple_inputs.json'),
        c('div_ps', 'Dividends per share', '$', 'n2', 0, 'None'), c('w_dcf', 'Weight: standard DCF', '%', 'p', 0, 'Not used. The standard DCF starts its fade at 20% growth at most, but the base market still grows about 65% in 2036. The LongCurve tab replaces it. Shown for reference'), c('w_exit', 'Weight: year-5 exit value', '%', 'p', [.5, .375, .5], 'Base: half of what is left after the 25% chance of a sale'), c('w_cust', 'Weight: long-curve cash flow value (bear: sale of the company)', '%', 'p', [.5, .625, .5], 'Equal weight with the year-5 exit, as for every company. Bear: half the weight is a sale to a larger group at the end of 2029, half is carrying on. Base: 25% sale plus 37.5% cash flows'),
        c('sale_p', 'Base: chance the company is sold by the end of 2028', '%', 'p', [0, .25, 0], 'About 5% of listed US companies are bought in a typical year, 23% over five years; Infleqtion\'s base uses 25% too. Honeywell wants cash for its 47%, which argues for more. The tax payment and the size of the cheque argue for less', 'https://ecgi.global/node/117 ; '+JUDG),
        c('bu_t', 'Sale: price for technology, contracts and staff', '$m', 'm0', [900, 2100, 0], 'Bear: a third of what the market pays for IQM (2.75B) today, when hopes are falling. Base: my own year-five value for the business is about 2.7B in 2031, or 1.9B three years earlier; a buyer pays a premium of 12%, as before. It was 4.0B while buyers in 2031 paid 18x sales. PsiQuantum was valued at about 7B and IonQ paid 1.6B for Oxford Ionics. Cash left on the day is added', 'https://stockanalysis.com/stocks/iqmx/statistics/ ; companies/INFQ/review.md ; '+JUDG), c('bu_c', 'Sale: closing and severance costs', '$m', 'm0', [100, 100, 0], 'Judgment: leases of 32, severance, open orders'),
        c('tra_p', 'Sale: tax agreement payment, % of the equity price', '%', 'p', [.15, .15, 0], 'The prospectus says a change of control brings "an immediate cash payment equal to the present value of the anticipated future tax benefits", which "could amount to billions of dollars". An early filing put the total at 3.0B on a full swap at 54 a share (second hand): about 25% of the 12B those units were worth, before discounting. About 0.6 of that is left in present value, for the 82% of shares still held as units: 12%. I add 3 points for units already swapped at higher prices. If Honeywell swaps its stake at a high price first, the bill could be larger than this', P424+' ; '+JUDG)]
    rows = ['Error-corrected machines: market x share, split into machines sold and machines rented',
        Row('fm_d', 'Vendor market for error-corrected machines', d='=IF({yr}<{s.arr},0,{s.fm_cap}*1000/(1+EXP(-{s.fm_k}*({yr}-{s.arr}-{s.fm_h}))))', agg=None), Row('ft_rev', 'Quantinuum revenue from error-corrected machines', d='={fm_d}*{s.ft_sh}', agg=None),
        Row('rev_apo_d', 'Machines sold: Apollo class', d='={ft_rev}*(1-{s.ft_cl})', agg=None), Row('ap_u', 'Machines sold in the year', '#', 'n2', d='={rev_apo_d}/{s.ap_p}', agg=None), Row('apo_cp', 'Cash cost % of price', '%', 'p', d='={s.ap_c}/{s.ap_p}', agg=None),
        Row('rev_ftc_d', 'Machines rented: Apollo class', d='={ft_rev}*{s.ft_cl}', agg=None), Row('fl_n', 'Machines needed to earn that rent', '#', 'n2', d='={rev_ftc_d}/{s.fl_r}', agg=None), Row('ftc_cp', 'Running cost % of rent', '%', 'p', d='={s.fl_c}', agg=None),
        Row('capex_fleet_d', 'Capex: building and replacing rented machines', d='=(MAX(0,{fl_n}-{fl_n<})+{fl_n<}/6)*{s.ap_c}', d0='=0', agg=None),
        'Today\'s machines: signed work plus new orders', Row('rev_hel_d', 'Machines sold: Helios and Sol', d='={bk_m}+{pre_n}*{pre_p}', ab='seg_hel', agg=None), Row('inst', 'Machine sales to date (base for support)', d='={inst<}+{rev_hel_d<}+{rev_apo_d<}', d0='=16.5', agg=None),
        Row('sup', 'Support income', d='={inst}*{su_p}', d0='={inst}*{su_p}/4', agg=None), Row('nw', 'New cloud and research contracts', d='={cl_n}*{cl_r}', agg=None), Row('rev_cld_d', 'Cloud, research and support', d='={bk_s}+{nw}+{sup}', ab='seg_cld', agg=None),
        'Costs and working capital that follow spending', Row('rd_d', 'Cash R&D', d='={rd}+{s.rd_v}*{ft_rev}', agg=None), Row('sg_d', 'Cash selling and administration', d='={sg}+{s.sg_v}*{ft_rev}', agg=None),
        Row('cc_d', 'All cash costs', d='={rd_d}+{sg_d}+{rev_hel_d}*{pre_c}+{rev_apo_d}*{apo_cp}+{rev_cld_d}*{cld_c}+{rev_ftc_d}*{ftc_cp}', agg=None), Row('rv_a', 'Revenue, full year', d='={rev_hel_d}+{rev_apo_d}+{rev_cld_d}+{rev_ftc_d}', d0='=22.285+{rev_hel_d}+{rev_cld_d}', agg=None),
        Row('sbc_pct', 'Stock comp as % of revenue', '%', 'p', d='={sbc_d}/({rev_hel_d}+{rev_apo_d}+{rev_cld_d}+{rev_ftc_d})', agg=None),
        Row('ap_pct', 'Payables and accrued as % of revenue (55 days of cash costs)', '%', 'p', d='=0.15*{cc_d}/{rv_a}', d0='=0.16*4*{cc_d}/{rv_a}', agg=None), Row('oca_pct', 'Prepaid and other as % of revenue', '%', 'p', d='=0.09*{cc_d}/{rv_a}', d0='=0.11*4*{cc_d}/{rv_a}', agg=None), Row('ocl_pct', 'Current lease liabilities as % of revenue', '%', 'p', d='=2.858/{rv_a}', agg=None),
        'Market share check', Row('mk_t', 'Whole vendor market', d='={mk_pre}*1000+{fm_d}', agg=None), Row('mk_s', 'Quantinuum share of it', '%', 'p', d='={rv_a}/{mk_t}', agg=None)]
    costs = [('hel', 'Helios and Sol machines', 'cogs', 'hel', 'pre_c', None), ('apo', 'Error-corrected machines sold', 'cogs', 'apo', 'apo_cp', None), ('cld', 'Cloud, research and support', 'cogs', 'cld', 'cld_c', None), ('ftc', 'Running rented machines', 'cogs', 'ftc', 'ftc_cp', None), ('rd', 'R&D', 'rnd', None, None, 'rd_d'), ('sg', 'Selling and administration', 'sga', None, None, 'sg_d')]
    ph = lambda k, lab, a, b, why, so=JUDG: ('ph_'+k, 'Share of annual revenue: '+lab, '%', 'p', [1]+a+b, why, so)
    qin = [ph('hel', 'Helios and Sol sold', [0, 0, .35, .65], [.25, .25, .25, .25], 'Oracle\'s machine arrives in the second half of 2027', CALL3), ph('apo', 'Apollo sold', [0, 0, 0, 1], [0, 0, 0, 1], 'No revenue in these years'), ph('cld', 'Cloud, research, support', [.225, .245, .26, .27], [.23, .245, .257, .268], 'Singapore is commissioned in spring 2027'), ph('ftc', 'Apollo rented', [0, 0, 0, 1], [0, 0, 0, 1], 'No revenue in these years')]
    ST = lambda t: f'StockAnalysis statistics page, fetched 2026-12-24: https://stockanalysis.com/stocks/{t}/statistics/'
    peers = [('IonQ', 'IONQ', 13610, 380.44, 96.21, -914.55, 3.765, ST('ionq')), ('IQM', 'IQMX', 2520, 42.19, 20.45, -123.16, 1.26, ST('iqmx')), ('D-Wave', 'QBTS', 3040, 13.2, 7.69, -182.36, -.453, ST('qbts')), ('Rigetti', 'RGTI', 3300, 12.82, 5.08, -98.19, .71, ST('rgti')), *market.peers(['INFQ']), ('IBM', 'IBM', 325740, 69870, 40500, 16630, .068, ST('ibm')), ('ASML', 'ASML', 500310, 44980, 24440, 18440, .225, ST('asml')), ('Nvidia', 'NVDA', 3400000, 361810, 271070, 243280, .933, ST('nvda'))]
    SA = 'https://stockanalysis.com/stocks/qnt/forecast/'
    return dict(ticker='QNT', name='Quantinuum', cur='USD', gaap='US GAAP', ppy=4, stub=1, last_actual='2026-09-30', price=round(price, 2), price_date=date, price_src='StockAnalysis daily history, shared/data/raw/px_QNT.json',
        inputs_note='The two dials that matter most are the arrival year (arr) and the size of the error-corrected market (fm_cap).', fy_label=lambda d: f'FY{d:%y}',
        segments=[('hel', 'Machines sold: H-series, Helios, Sol'), ('apo', 'Machines sold: error-corrected (Apollo class)'), ('cld', 'Cloud, research and support'), ('ftc', 'Machines rented: error-corrected (Apollo class)')], hist=H, sources=src,
        ppe_classes=[('core', 'labs and own machines', 'declining'), ('fleet', 'error-corrected machines for rent', 'declining')], debt=[('lic', 'Licence obligation (10 a year)')],
        globals=[('open_ppe_core', 'Opening PP&E: labs and own machines', '$m', q['ppe'], 'm', 'Balance sheet 30 Sep 2026', Q3), ('open_ppe_fleet', 'Opening PP&E: error-corrected machines', '$m', 0, 'm', 'None exist', Q3), ('open_debt_lic', 'Opening licence obligation', '$m', q['debt'], 'm', '55.3 long-term plus 4.6 current. Not a bank loan, but fixed payments, so I treat it as debt', Q3)],
        scalars=scal, series=ser, qinputs=qin, driver_rows=rows, costs=costs,
        shares=dict(basic=[('Class A shares, 30 Sep 2026 (includes 2,369,528 issued to the Commerce Department)', 43.313266, '2026-09-30', Q3), ('Class B shares with paired units, swap one for one into Class A (Honeywell 124.6m, Cambridge Quantum Holdings and others)', 222.338654, '2026-09-30', Q3)], deal=0, deal_src='None',
            options=[('Stock units, 2026 plan (unvested)', 5.584728, 0, R36), ('Stock units, 2023 plan (unvested)', .189452, 0, R36), ('Chief executive\'s options', .122791, 60, R36)], converts=[],
            notes=['Sites that show only Class A count 43m to 46m shares and miss 222m paired units. Counting the Commerce shares again gives 273.9m, which is wrong.', '939,755 restricted shares are unvested; I treat them as already inside Class A. A further 32.7m shares may be granted under the 2026 plan; those enter through stock comp.']),
        case_story={'Bear': 'Apollo slips past 2032 and ordinary computers keep taking the best problems. No error-corrected work is paid for inside the forecast. Governments keep buying a machine every year or two. The board halves spending in 2029 and 2030. Half the weight is a sale for cash and patents at the end of 2029. The other half is carrying on as a small government supplier.',
            'Base': 'Useful error-corrected machines arrive two years late: 2032 is the first full paid year. The vendor market reaches about 19B in 2036, in line with the independent forecast. Quantinuum takes 10% of the error-corrected part, sells about four large machines a year and rents out seven or eight. The board trims research after Apollo misses 2029. There is a 25% chance that a larger group buys the company first.',
            'Bull': 'Apollo ships in 2029 as promised and 2030 is the first full paid year. The market runs near McKinsey\'s low end and Quantinuum takes 14%: about 15 machines sold in 2036 and 27 rented out.'},
        val_note='Cash flows on the full market curve (LongCurve tab) and year-5 exit weighted equally. Base also has a 25% chance of a sale at the end of 2028. Bear: half a sale at the end of 2029, half carrying on to a year-5 exit. Both sales pay the tax agreement first. The standard DCF is shown but not used, because it caps growth after 2036 at 20%.', verdict='Avoid at this price', custom_note='Bear: sale of the company at the end of FY29. Base: 40% sale at the end of FY28 (its 25% chance within this method) and 60% cash flows on the full market curve. Bull: cash flows on the full market curve. See Sale and LongCurve', custom_value=cash_value,
        extra_tabs={'LongCurve': longcurve, 'Sale': sale, 'Backlog': backlog, 'Market': mkt, 'PriceNeeds': needs, 'ArrivalGrid': grid},
        frontier=dict(title='the main supplier of useful quantum computers', story='Error-corrected machines arrive on time, in the same market as the bull case: about $57B a year in 2036, the middle of McKinsey\'s range and the size Infleqtion\'s memo uses. Quantinuum takes a quarter of it, not a seventh. The value is my own model run on bull costs, not a separate multiple.',
            rev=14316, rev_why='25% of a $57.3B vendor market in 2036, the bull case\'s own market. McKinsey: 43B to 71B in 2035 (second hand: '+MCK+'). The article does not say what the figure counts. BCG puts the 90B to 170B provider market at 2040. Run it again with: grid.py <scratch dir> idea', margin=.282, margin_why='From the same run: operating profit of 4,032 after stock pay, on bull costs. At the bull\'s long-run margins the business still pays for fast growth in 2036',
            mult=13.25, mult_why='Set so that this tab gives the 53 a share that the full model run gives: 66 from cash flows and 39 from a year-5 exit at 12 times sales (the same formula at this case\'s own growth and margins; 12 is its cap), half each. It was 73 while the exit was at 24 times. At 25 times, the usual shortcut, it would show about 99. ASML trades at about 27 times EBITDA', my_odds=.05, my_odds_why='One chance in four that the market is this big by 2036, the same odds as in Infleqtion\'s memo, times one in five that Quantinuum holds a quarter of it against IBM, Google, IonQ, PsiQuantum and others. These five points come out of the bull case, so nothing is counted twice. Infleqtion gets one in twelve for its share; Quantinuum has better machines and more cash. History: 2.1% of companies this small grew faster than 45% a year for ten years, and this needs about 85%', shares=325, shares_why='From the same run: 272 today, 2B of stock sold in 2028 at about 56 a share, then stock pay. A higher share price means fewer new shares than in the bull case'),
        reverse=dict(m0=-1.5, m0_why='Not today\'s margin (about -1,360% before the IPO stock charge). Set so that the losses on the way add up to about what my base case burns', s2c=1.6, s2c_why='Revenue per dollar of new plant and working capital, about what the base case shows from FY31 to FY36', margins=[.15, .20, .25, .30, .35], verdict=[
            'The table stops at 70% growth a year and shows "above 70%". The PriceNeeds tab solves it directly: about 73% a year for ten years if buyers in 2036 pay 9x sales, and nearer 80% at 6x, which fits the margins of a machine maker better.',
            'Has anyone done it? Of US companies starting with sales up to $325M, 2.1% grew faster than 45% a year for ten years. That counts only companies that lasted ten years, and it includes growth that was bought. No band above 45% is published. Source: Credit Suisse, The Base Rate Book, 2016, Exhibit 4.', 'Even my base case needs about 50% a year, so the base is already in that top 2%. Starting from only $29M makes a fast rate easier than from $300M, and signed work covers the first two years. That is a reason to keep the base, and also the reason it gets only 40%.',
            'At 9x sales it would need more than a third of the whole vendor market that the independent forecaster points to in 2036, or about an eighth of McKinsey\'s middle figure. Quantinuum has under 2% today.']),
        peers=peers, comp_gp=13.7, comp_ebitda=round(sum(H['Q'][e]['rev']-H['Q'][e]['cogs']-H['Q'][e]['rnd']-H['Q'][e]['sga']-H['Q'][e]['other_opex']+H['Q'][e]['da'] for e in sorted(H['Q'])[-4:]), 0), comp_src='Trailing 12 months from filings; gross profit before amortization; EBITDA includes the one-time IPO stock charge of 431.7',
        guidance=[('Revenue', 'Q4 FY26', 8.7, 11.7, 32.87-22.285, '{rev@fq0}', 'm', 'Middle of the range left by full-year guidance', PR3), ('Revenue', 'FY26', 31, 34, 32.87, '{rev@fy0}', 'm', 'In line', PR3), ('Revenue', 'FY27', 65, None, 66.89, '{rev@fy1}', 'm', 'Guidance is "above 100%" growth. Signed backlog alone would give about 74 if nothing slips, so I sit a little above consensus', CALL3),
            ('EBITDA, company definition', 'FY26', None, None, -303, '-207.8+{ebitda_adj@fq0}', 'm', 'Nine months as reported plus my fourth quarter. The comparison is one broker (Morgan Stanley), second hand', 'Second hand, see data/research.md'), ('EBITDA before stock comp', 'FY27', None, None, -364, '{ebitda_adj@fy1}', 'm', 'Close', 'Second hand, see data/research.md'), ('Free cash flow', 'FY26', None, None, -417.14, '{fcf@fy0}', 'm', 'Close', SA), ('Long-term gross margin, after depreciation', 'FY36', .5, None, None, '{gp@fy10}/{rev@fy10}', 'p', 'Company says above 50% over time', CALL2)],
        unit_econ=[('Machines sold: Helios and Sol (new orders)', 'n2', '{pre_n}'), ('Price per Helios or Sol, $m', 'm', '{pre_p}'), ('Error-corrected machines sold', 'n2', '{ap_u}'), ('Error-corrected machines rented out', 'n2', '{fl_n}'), ('Error-corrected share of revenue', 'p', '({rev_apo}+{rev_ftc})/{rev}'), ('Share of the whole vendor market', 'p', '{mk_s}'), ('Cash R&D, $m', 'm0', '{rd_d}')],
        hist_kpis=[('k_c', 'Cash (all quarters; full balance sheets are not published for 2025 interim dates and Q1 26)', 'm'), ('k_b', 'Firm backlog (remaining performance obligations)', 'm'), ('k_o', 'Bookings (prospectus basis)', 'm')],
        summary_notes=['First accounts are for 2024, so only two full years and seven quarters exist.', 'Most of the value sits after 2032. See ArrivalGrid for how it moves with the arrival year and the size of the market.'])
