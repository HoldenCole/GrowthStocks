"""Basler AG (Xetra: BSL) model configuration. All money in EUR millions, IFRS, calendar years. Last balance sheet 30 September 2026.
Orders, order book and sales run by quarter to the end of 2028 in each case, then a trend by region. Development put on the balance sheet is carried as a class of fixed asset:
spending sits in capex, the yearly write-off in depreciation. Leases are debt, and new leases are capex.
Sources: data/research.md, data/processed/accounts.csv and facts.csv, data/sample.csv, plus the pages linked below."""
import csv, json, sys
from collections import defaultdict
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'shared/scripts'))
import modelkit
from modelkit import Row, CASES, L
import market, fair_multiple
D0 = Path(__file__).parent/'data'; P = D0/'processed'
FACT = {r['id']: r for r in csv.DictReader(open(P/'facts.csv'))}
EQ = 'https://irpages2.eqs.com/Download/Companies/basler/'
Q3 = EQ+'Quarterly%20Reports/DE0005102008-Q3-2026-EQ-E-00.pdf'; Q2 = EQ+'Quarterly%20Reports/DE0005102008-Q2-2026-EQ-E-00.pdf'; Q1 = EQ+'Quarterly%20Reports/DE0005102008-Q1-2026-EQ-E-00.pdf'
AR = lambda y: EQ+f'Annual%20Reports/DE0005102008-JA-{y}-EQ-E-00.pdf'
C3 = 'https://stockanalysis.com/quote/etr/BSL/transcripts/664384-q3-2026/ (secondary transcript)'; C2 = 'https://stockanalysis.com/quote/etr/BSL/transcripts/553294-q2-2026/ (secondary transcript)'; C4 = 'https://stockanalysis.com/quote/etr/BSL/transcripts/415576-q4-2025/ (secondary transcript)'
IA = 'https://www.wileyindustrynews.com/en/news/global-machine-vision-market-set-to-grow-to-8-3-billion-dollars-by-2030 (Interact Analysis)'; YO = 'https://www.edge-ai-vision.com/2024/02/adapting-strategies-industrial-machine-visions-response-to-short-term-challenges/ (Yole)'
HIK = 'https://pdf.dfcfw.com/pdf/H2_AN202309281600192025_1.pdf (Hikrobot prospectus)'; FN = 'https://www.finanzen.net/schaetzungen/basler (secondary)'; FC = 'https://stockanalysis.com/quote/etr/BSL/forecast/ (secondary)'
JUDG = 'Judgment'; DOS = 'data/research.md section A'; COMPS = 'StockAnalysis statistics pages, 24 and 25 December 2026 (secondary)'; SAMP = 'data/sample.csv (SEC yearly tables, data.sec.gov)'
FX = 1.0695   # US dollars per euro, ECB 24 December 2026
REG = [('cn', 'China'), ('oa', 'Other Asia'), ('am', 'Americas'), ('em', 'Europe etc.')]

# ---------------------------------------------------------------- quarterly sales by case. The shared engine splits a year into quarters with shares that are the same in every case.
# Basler's cycle differs by case, so each region's quarter follows the case's own quarterly sales (row qs). Only this company is touched.
if not getattr(modelkit.Model, '_bsl_patch', False):
    _core = modelkit.Model.core_rows
    def core_rows(m):
        R = _core(m)
        if m.c['ticker'] == 'BSL':
            for x in R:
                if not isinstance(x, str) and x.key in {'rev_'+k for k, _ in REG}: x.q = '={%s_d^}*{qs}/{qs^}' % x.key
        return R
    modelkit.Model.core_rows = core_rows; modelkit.Model._bsl_patch = True

# ---------------------------------------------------------------- history
def raw():
    D = defaultdict(lambda: defaultdict(float)); S = []; seen = set()
    for r in csv.DictReader(open(P/'accounts.csv')):
        try: v = float(r['value_eur'])/1e6
        except ValueError: continue
        k = r['line']
        if (r['period'], k) in seen and k.startswith('balance: Current liabilities: Other financial'): k += ' (2)'
        elif (r['period'], k) in seen: continue
        seen.add((r['period'], r['line'])); D[r['period']][k] = v; S.append(r)
    return D, S
def grab(d, sec, *ws):
    """Sum of the lines of one section whose name contains one of the words."""
    return sum(v for k, v in d.items() if k.startswith(sec) and any(w.lower() in k[len(sec):].lower() for w in ws))
def one(d, *names):
    for n in names:
        if n in d: return d[n]
    raise KeyError((names, list(d)[:20]))
I = 'income: '; B_ = 'balance: '
def bs(d):
    na, ca, nl, cl = (B_+x+': ' for x in ('Non-current assets', 'Current assets', 'Non-current liabilities', 'Current liabilities')); A = d[B_+'TOTAL ASSETS']
    cash, ar, inv = grab(d, ca, 'cash in bank'), grab(d, ca, 'receivables from'), grab(d, ca, 'inventor'); tca = one(d, B_+'Total current assets')
    it, gw, fa, ru = grab(d, na, 'intangible assets'), grab(d, na, 'goodwill'), grab(d, na, 'fixed assets'), grab(d, na, 'rights of use', 'finance lease'); tna = one(d, B_+'Total non-current assets')
    lease = grab(d, nl, 'leas')+grab(d, cl, 'leas'); st = one(d, cl+'Current liabilities to banks', cl+'Other financial liabilities'); bank = grab(d, nl, 'to banks')+st; ap = grab(d, cl, 'trade payables', 'deliveries and services')
    eq = one(d, B_+'Total equity'); tcl = one(d, B_+'Total current liabilities'); tnl = one(d, B_+'Total non-current liabilities'); oth = OTH_INT.get(round(A, 3), 0)
    return {'cash': cash, 'ar': ar, 'inv': inv, 'oca': tca-cash-ar-inv, 'ppe': it-oth+fa+ru, 'intang': oth, 'goodwill': gw, 'onca': tna-it-gw-fa-ru, 'assets_rep': A, 'ap': ap, 'cl': 0.0, 'ocl': tcl-ap-st-grab(d, cl, 'leas'), 'debt': bank+lease,
            'oncl': A-eq-tcl-grab(d, nl, 'to banks')-grab(d, nl, 'leas'), 'equity': eq, 'k_net': cash-bank}
OTH_INT = {281.232: 8.0}      # other intangibles (software, patents, customers) carried apart at the opening only, see globals
def inc(d):
    s = one(d, I+'Sales revenues', I+'Sales revenue'); fxe = d.get(I+'Currency earnings', 0.0); cs = -d[I+'Cost of sales']; sm = -one(d, I+'Sales and marketing costs', I+'Revenues and marketing costs'); ga = -d[I+'General administration costs']
    rd = -one(d, I+'Research and development', I+'Research and development expense'); oi = one(d, I+'Other income', I+'Other operating income'); oe = d[I+'Other expenses']; e = d[I+'Operating result']
    pbt = one(d, I+'Earnings before tax', I+'Income before income taxes'); tax = -one(d, I+'Income tax', I+'Income taxes')
    return {'rev': s, 'cogs': cs-fxe, 'rnd': rd, 'sga': sm+ga, 'other_opex': -oi-oe, 'ebit_rep': e, 'int_exp': 0.0, 'int_inc': pbt-e, 'tax': tax, 'sbc': 0.0, 'k_gm': 1-(cs-fxe)/s, 'k_em': e/s, 'k_ox': (sm+ga+rd)/s}
CAPD = {2021: (28.1, 8.0, 9.7), 2022: (33.5, 9.2, 7.1), 2023: (33.0, 8.2, 12.4), 2024: (29.8, 8.7, 8.3), 2025: (28.7, 8.2, 8.1)}     # full development cost, put on the balance sheet, written off
ORD = {2015: (21.0, 20.6, 20.4, 21.0), 2016: (23.5, 26.7, 26.3, 28.9), 2017: (60.4, 40.0, 26.0, 27.2), 2018: (46.1, 33.7, 32.4, 41.8), 2019: (42.0, 42.2, 38.5, 43.8), 2020: (52.9, 39.4, 36.0, 53.3), 2021: (67.3, 85.1, 85.2, 84.9), 2022: (84.2, 63.7, 61.8, 38.7),
       2023: (54.1, 39.9, 34.3, 38.6), 2024: (44.0, 48.5, 41.0, 58.9), 2025: (52.1, 61.2, 58.5, 65.3), 2026: (85.6, 94.4, 98.6)}
SAL = {2015: (22.3, 21.9, 22.1, 19.1), 2016: (22.4, 26.1, 23.7, 25.3), 2017: (36.3, 42.2, 42.6, 29.1), 2018: (44.9, 38.4, 33.0, 33.7), 2019: (39.3, 42.4, 41.4, 38.9), 2020: (43.7, 45.2, 40.3, 41.3), 2021: (54.6, 60.6, 49.3, 50.2), 2022: (66.3, 64.5, 74.4, 67.0),
       2023: (56.3, 59.8, 41.4, 45.6), 2024: (43.5, 49.5, 43.7, 47.0), 2025: (59.5, 52.2, 56.3, 56.5), 2026: (77.3, 75.0, 75.0)}
RQ = {'2026-03-31': (26.3, 13.1, 21.6), '2026-06-30': (17.9, 15.9, 21.1), '2026-09-30': (19.5, 14.2, 21.0)}      # China, Americas, EMEA from rounded percentages; other Asia is the rest
_cq = [23.931, 21.323, 16.107, 18.894, 24.776, 28.994, 28.102, 30.184, 43.791]      # cash at quarter ends from 30 Sep 2024, balance sheets
CASHQ = {e: (_cq[i], _cq[i+1]) for i, e in enumerate(('2024-12-31', '2025-03-31', '2025-06-30', '2025-09-30', '2025-12-31', '2026-03-31', '2026-06-30', '2026-09-30'))}
def history():
    D, S = raw(); H = {'A': {}, 'Q': {}}
    for y, p in ((2021, 'FY2021 restated'), (2022, 'FY2022'), (2023, 'FY2023'), (2024, 'FY2024 restated'), (2025, 'FY2025')):
        d = D[p]; o = inc(d if I+'Cost of sales' in d else D['FY2021']); c = lambda *w: grab(d, 'cash: ', *w)
        full, cap, off = CAPD[y]; o.update(k_ord=sum(ORD[y]), k_dev=full, k_cap=cap, k_off=off, k_exp=o['ebit_rep']-cap+off, k_expm=(o['ebit_rep']-cap+off)/o['rev'], shares_wtd=None)
        if y == 2021: d = D['FY2021']      # income as restated in the 2022 report; cash flow and balance sheet as first printed
        if True:
            o['da'] = grab(d, 'cash: Operating: ', 'depreciation'); o['cfo'] = one(d, 'cash: Operating: Net cash provided by operating activities', 'cash: Operating: Net cash flow from operating activities')
            o['capex'] = -grab(d, 'cash: Investing: ', 'investments in fixed assets'); aq = -grab(d, 'cash: Investing: ', 'acquisition'); o['acq'] = aq; inv = one(d, 'cash: Investing: Net cash provided by investing activities', 'cash: Investing: Cash outflow from investing activities')
            o['cfi_oth'] = inv+o['capex']+aq; iss = grab(d, 'cash: Financing: ', 'sale of own shares'); o['equity_iss'] = iss; o['cff_oth'] = one(d, 'cash: Financing: Net cash provided by financing activities', 'cash: Financing: Cash outflow from financing activities')-iss
            b = {k: one(d, *v) for k, v in {'o': ('cash: Financing: Funds at the beginning of the year', 'cash: Financing: Funds at the beginning of the period', 'cash: Financing: Cash and cash equivalents at the beginning of the period'), 'c': ('cash: Financing: Funds at the end of the year', 'cash: Financing: Funds at the end of the period', 'cash: Financing: Cash and cash equivalents at the end of the period')}.items()}
            o['fx'] = d.get('cash: Financing: Impact of exchange rate changes on cash balances in foreign currencies', 0.0); o['dcash_rep'] = b['c']-b['o']; o.update(bs(d)); o['k_wc'] = (o['ar']+o['inv']-o['ap'])/o['rev']
        H['A'][f'{y}-12-31'] = o
    for e, p, b, y, q in (('2024-12-31', 'Q4 2024 (derived)', 'FY2024 restated', 2024, 3), ('2025-03-31', 'Q1 2025 restated', None, 2025, 0), ('2025-06-30', 'Q2 2025 restated (derived)', None, 2025, 1), ('2025-09-30', 'Q3 2025 restated (derived)', None, 2025, 2), ('2025-12-31', 'Q4 2025 restated (derived)', 'FY2025', 2025, 3),
                          ('2026-03-31', 'Q1 2026', 'Q1 2026', 2026, 0), ('2026-06-30', 'Q2 2026 (derived)', 'H1 2026', 2026, 1), ('2026-09-30', 'Q3 2026 (derived)', '9M 2026', 2026, 2)):
        d = D[p]; o = inc(d); o['k_ord'] = ORD[y][q]; o['da'] = one(d, 'cash: Depreciation and amortisation', 'cash: Operating: Depreciation, amortization, and write-backs'); o['shares_wtd'] = None
        o['cfo'] = one(d, 'cash: Net cash from operating activities', 'cash: Operating: Net cash flow from operating activities'); o['capex'] = abs(one(d, 'cash: Payments for tangible assets', 'cash: Investing: Payments for investments in fixed assets - tangible assets'))+abs(one(d, 'cash: Payments for intangible assets', 'cash: Investing: Payments for investments in fixed assets - intangible assets'))
        o['acq'] = 0.0; o['cfi_oth'] = one(d, 'cash: Net cash from investing activities', 'cash: Investing: Cash outflow from investing activities')+o['capex']; o['equity_iss'] = 0.0; o['cff_oth'] = one(d, 'cash: Net cash from financing activities', 'cash: Financing: Cash outflow from financing activities'); o['fx'] = CASHQ[e][1]-CASHQ[e][0]-o['cfo']+o['capex']-o['cfi_oth']-o['cff_oth']; o['dcash_rep'] = CASHQ[e][1]-CASHQ[e][0]
        if b: o.update(bs(D[b])); o['k_wc'] = None
        if e in RQ: cn, am, em = RQ[e]; o.update(seg_cn=cn, seg_am=am, seg_em=em, seg_oa=o['rev']-cn-am-em)
        H['Q'][e] = o
    H['A']['2024-12-31'].update(seg_cn=42.7, seg_oa=82.7-42.7, seg_am=32.2, seg_em=183.715-82.7-32.2); H['A']['2025-12-31'].update(seg_cn=58.8, seg_oa=105.0-58.8, seg_am=48.1, seg_em=224.537-105.0-48.1)
    src = [(r['line'], 'A' if r['period'].startswith('FY') else 'Q or cumulative', r['period_end'], float(r['value_eur']), 'page '+r['page'], r['period'], r['source_url'], '2026-12-25') for r in S if r['period'][:4] not in ('H1 2', '9M 2') and r['period'][-4:] != '2015']
    src += [(r['description'], '', r['period_or_asof'], f"{r['value']} {r['unit']}", k, r['type'], r['source_url'], '2026-12-25') for k, r in FACT.items()]
    return H, src

# ---------------------------------------------------------------- extra tabs
BL = '0000FF'
def wid(ws, a, rest, n=16):
    ws.column_dimensions['A'].width = a
    for j in range(2, n): ws.column_dimensions[L(j)].width = rest
def true_profit(m, ws):
    m.title('TrueProfit', 'What does Basler earn if all development is expensed, and what is the true level now?', 'EUR m. IFRS puts part of development on the balance sheet. The last lines take that out.')
    m.head(ws, 4, ['Year', 2021, 2022, 2023, 2024, 2025]); lab = ['Sales', 'Operating profit as reported', 'Development put on the balance sheet', 'Written off through profit', 'Operating profit with development expensed', 'Margin as reported', 'Margin with development expensed']
    for i, x in enumerate(lab): m.put(ws, 5+i, 1, x, bold=i in (4, 6))
    for j, y in enumerate((2021, 2022, 2023, 2024, 2025)):
        o = m.c['hist']['A'][f'{y}-12-31']; C = L(2+j)
        for i, v in enumerate((o['rev'], o['ebit_rep'], CAPD[y][1], CAPD[y][2])): m.put(ws, 5+i, 2+j, round(v, 3), 'm', BL)
        m.put(ws, 9, 2+j, f'={C}6-{C}7+{C}8', 'm', bold=True); m.put(ws, 10, 2+j, f'={C}6/{C}5', 'p1'); m.put(ws, 11, 2+j, f'={C}9/{C}5', 'p1', bold=True)
    m.put(ws, 12, 1, 'Over five years the two add up to nearly the same. 2023 carries 5.4 of write-downs, so expensing makes that year look better. '+AR(2025)+' p37', italic=True)
    r = 14; m.sec(ws, r, 'The level now: 2026 by quarter', 8); m.head(ws, r+1, ['', 'Q1 26', 'Q2 26', 'Q3 26', 'Nine months', 'Q4 26 base', 'FY26 base']); q = [m.c['hist']['Q'][e] for e in ('2026-03-31', '2026-06-30', '2026-09-30')]
    F = [('Sales', [round(x['rev'], 3) for x in q]), ('Operating profit as reported', [round(x['ebit_rep'], 3) for x in q]), ('One-off help (US duty refund, software now on the balance sheet)', [0, 0, 2.4])]
    for i, (a, v) in enumerate(F):
        rr = r+2+i; m.put(ws, rr, 1, a); [m.put(ws, rr, 2+j, x, 'm', BL) for j, x in enumerate(v)]; m.put(ws, rr, 5, f'=SUM(B{rr}:D{rr})', 'm'); m.put(ws, rr, 6, 0 if i == 2 else '='+m.ref('Base', 'rev' if i == 0 else 'ebit', 'fq', 0), 'm'); m.put(ws, rr, 7, f'=E{rr}+F{rr}', 'm')
    a = r+2
    for i, (lb, f, fm) in enumerate([('Operating profit without one-offs', '={C}%d-{C}%d' % (a+1, a+2), 'm'), ('Margin without one-offs', '={C}%d/{C}%d' % (a+3, a), 'p1')]):
        m.put(ws, a+3+i, 1, lb, bold=True); [m.put(ws, a+3+i, 2+j, f.replace('{C}', L(2+j)), fm, bold=True) for j in range(6)]
    r = a+6; m.sec(ws, r, 'Reading the gap between Q3 (20.0) and Q4 (0.5 to 7.4 implied)', 8)
    for lb, f, fm, w in [('Q3 without one-offs', f'=D{a+3}', 'm', 'Flattered: the staff bonus for the year is booked mostly in Q4'), ('Q4 in the middle of guidance', f'=AVERAGE(295*0.175,300*0.195)-E{a+1}', 'm', 'Punished: it carries that bonus for all four quarters'), ('Half of both together, a quarter', f'=(B{r+1}+B{r+2})/2', 'm', 'About 11 a quarter, or 44 a year'),
                          ('Full year in the base case without one-offs', f'=G{a+3}', 'm', 'The fair measure of 2026: every cost of the year is in it'), ('Its margin', f'=G{a+4}', 'p1', 'A good year at the top of the cycle, not a normal one'), ('Average operating margin, 2017 to 2025', '=AVERAGE(20.3%,16.5%,10.5%,11.8%,13.2%,10.6%,-10.8%,-5.5%,7.9%)', 'p1', 'Operating profit over sales, annual reports'), ('Goal of the company', .13, 'p1', 'At least 13% by 2028. '+AR(2025)+' p5'), ('Base case in the down year FY28', '='+m.ref('Base', 'ebit', 'fy', 2)+'/'+m.ref('Base', 'rev', 'fy', 2), 'p1', ''), ('Base case in FY31', '='+m.ref('Base', 'ebit', 'fy', 5)+'/'+m.ref('Base', 'rev', 'fy', 5), 'p1', ''), ('Base case in FY31 with development expensed', f"=({m.ref('Base','ebit','fy',5)}-{m.ref('Base','capex_dev','fy',5)}+{m.ref('Base','dep_dev','fy',5)})/{m.ref('Base','rev','fy',5)}", 'p1', 'The basis for exit multiples')]:
        r += 1; m.put(ws, r, 1, lb); m.put(ws, r, 2, f, fm, None if isinstance(f, str) else BL); m.put(ws, r, 3, w)
    r += 2; m.head(ws, r, ['Operating profit with development expensed']+list(m.fyl)); m.put(ws, r+7, 1, 'The first column covers Q4 2026 only for development, so it is left out.', italic=True)
    for i, n in enumerate(CASES):
        m.put(ws, r+1+2*i, 1, n); m.put(ws, r+2+2*i, 1, '   margin')
        for y in range(1, m.Y): x = '('+m.ref(n, 'ebit', 'fy', y)+'-'+m.ref(n, 'capex_dev', 'fy', y)+'+'+m.ref(n, 'dep_dev', 'fy', y)+')'; m.put(ws, r+1+2*i, 2+y, '='+x, 'm'); m.put(ws, r+2+2*i, 2+y, f"={x}/{m.ref(n,'rev','fy',y)}", 'p1')
    wid(ws, 66, 12)
def cycle(m, ws):
    m.title('Cycle', 'Orders, order book and sales by quarter: the past, and each case to the end of 2028', 'EUR m. Past figures from quarterly reports (data/research.md section A). Orders of 2022 and 2023 are net of 32.8 cancelled.')
    m.head(ws, 4, ['Orders', 'Q1', 'Q2', 'Q3', 'Q4', 'Year', '', 'Sales Q1', 'Q2', 'Q3', 'Q4', 'Year', 'Orders / sales']); r = 4; row = {}
    for y in ORD:
        r += 1; row[y] = r; m.put(ws, r, 1, y); [m.put(ws, r, 2+j, v, 'm', BL) for j, v in enumerate(ORD[y])]; [m.put(ws, r, 8+j, v, 'm', BL) for j, v in enumerate(SAL[y])]; m.put(ws, r, 6, f'=SUM(B{r}:E{r})', 'm'); m.put(ws, r, 12, f'=SUM(H{r}:K{r})', 'm'); m.put(ws, r, 13, f'=F{r}/L{r}', 'n2')
    r += 2; m.sec(ws, r, 'How deep and how long were the past falls?', 13); r += 1; m.head(ws, r, ['', '2017', '2021 to 2023', '', 'Bear', 'Base', 'Bull', 'Note'])
    Rw = lambda n, k: f"{n}!{L(m.col['fq',0])}{m.R[k]}:{L(m.col['fq',m.nq-1])}{m.R[k]}"; o, s = lambda y, c: f'{c}{row[y]}', None
    pk = f"D{row[2026]}"; fy = lambda n, y: m.ref(n, 'rev', 'fy', y)
    for lb, a, b, f, w in [('Orders: top quarter', f'=B{row[2017]}', f'=D{row[2021]}', lambda n: f'=MAX({pk},MAX({Rw(n,"od")}))', 'Q1 2017, Q3 2021, Q3 2026'), ('Orders: low quarter after it', f'=D{row[2017]}', f'=D{row[2023]}', lambda n: f'=MIN({Rw(n,"od")})', 'Two quarters later in 2017, eight later after 2021'),
                           ('Fall', None, None, None, ''), ('Yearly sales: top', f'=L{row[2017]}', f'=L{row[2022]}', lambda n: '='+fy(n, 0) if n == 'Bear' else f'=MAX({fy(n,0)},{fy(n,1)})', ''), ('Yearly sales: low', f'=L{row[2018]}', f'=L{row[2024]}', lambda n: f'=MIN({fy(n,1)},{fy(n,2)})', 'One year later in 2018, two years later in 2024'), ('Fall', None, None, None, 'Base: halfway between the two')]:
        r += 1; m.put(ws, r, 1, lb, bold=lb == 'Fall'); m.put(ws, r, 8, w)
        for c, v in zip('BCEFG', (a, b, *[f and f(n) for n in CASES])): m.put(ws, r, ' ABCDEFG'.index(c), v or f'={c}{r-1}/{c}{r-2}-1', 'p' if not v else 'm', bold=not v)
    r += 2
    for n in CASES:
        m.head(ws, r, [f'{n} case', *[m.ql(d) for d in m.fq]])
        for k, lb in (('ot', 'Orders: chips, electronics, data centres, warehouses (split is my estimate)'), ('or', 'Orders: all others'), ('od', 'All orders'), ('can', 'Cancelled'), ('qs', 'Sales'), ('bk', 'Order book at the end')):
            r += 1; m.put(ws, r, 1, lb, bold=k in ('od', 'qs')); [m.put(ws, r, 2+i, '='+m.ref(n, k, 'fq', i), 'm') for i in range(m.nq)]
        r += 1; m.put(ws, r, 1, 'Order book in quarters of sales'); [m.put(ws, r, 2+i, f'={L(2+i)}{r-1}/{L(2+i)}{r-2}', 'n2') for i in range(m.nq)]
        r += 1; m.put(ws, r, 1, 'Operating profit'); [m.put(ws, r, 2+i, '='+m.ref(n, 'ebit', 'fq', i), 'm') for i in range(m.nq)]; r += 2
    m.put(ws, r, 1, 'The book was 2.8 quarters of sales at the end of 2021 and about 0.7 to 0.8 in normal times. It is 1.3 now. The chief executive puts about 50 of the 100.5 above normal. '+C3, italic=True); wid(ws, 70, 11)
def units(m, ws):
    m.title('UnitsAndPrice', 'Cameras, price, and share of the world market', 'Basler stopped giving camera counts after 2023. Everything after that is my estimate: sales divided by sales per camera, with the price changes of each case.')
    m.head(ws, 4, ['History', 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023]); Y = (2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023); U = (259, 431, 399, 360, 400, 550, 553, 412); X = (97.5, 150.2, 150.0, 162.0, 170.5, 214.7, 272.2, 203.1)
    m.put(ws, 5, 1, 'Cameras, thousand (made, from 2020)'); m.put(ws, 6, 1, 'Sales, EUR m'); m.put(ws, 7, 1, 'Sales per camera, EUR (all sales, not only cameras)', bold=True)
    for j in range(8): m.put(ws, 5, 2+j, U[j], 'i', BL); m.put(ws, 6, 2+j, X[j], 'm', BL); m.put(ws, 7, 2+j, f'={L(2+j)}6/{L(2+j)}5*1000', 'i', bold=True)
    m.put(ws, 8, 1, 'Pure camera price fell from 578 in 2012 to 353 in 2018, or 8% a year. Later figures include dearer models and goods of other makers, so the rise is not a price rise. '+AR(2023)+' p42', italic=True); r = 10
    for n in CASES:
        m.head(ws, r, [f'{n} case', *m.fyl]); a = r
        for i, lb in enumerate(('Price index, China (2023 = 1)', 'Price index, other regions', 'Cameras, thousand (estimate)', 'Growth in cameras', 'Sales, US$ bn at 1.0695', 'World market, US$ bn', 'Share of the world market')): m.put(ws, a+1+i, 1, lb, bold=i in (2, 6))
        g = {'Bear': .022, 'Base': .06, 'Bull': .072}[n]
        for y in range(m.Y):
            C, B = L(2+y), L(1+y); p = lambda k: m.ref(n, k, 'fy', y); m.put(ws, a+1, 2+y, f"={B}{a+1}*(1+{p('pg_cn')})" if y else 1, 'n2', None if y else BL); m.put(ws, a+2, 2+y, f"={B}{a+2}*(1+{p('pg_ot')})" if y else 1, 'n2', None if y else BL)
            m.put(ws, a+3, 2+y, f"=({p('rev_cn')}/{C}{a+1}+({p('rev')}-{p('rev_cn')})/{C}{a+2})/493*1000", 'i', bold=True); 
            if y: m.put(ws, a+4, 2+y, f'={C}{a+3}/{B}{a+3}-1', 'p')
            m.put(ws, a+5, 2+y, f"={p('rev')}*{FX}/1000", 'n2'); m.put(ws, a+6, 2+y, f'=5.9*(1+{g})^{y+1}', 'n1'); m.put(ws, a+7, 2+y, f'={C}{a+5}/{C}{a+6}', 'p1', bold=True)
        r = a+9
    m.put(ws, r, 1, 'World market: 5.9 in 2025. Bear 2.2% a year (Yole), bull 7.2% (Interact, May 2026), base 6%: more weight on the newer source. Basler: 3.4% in 2024 (Interact), about 4.3% in 2025. Hikrobot 6.2%, Cognex 11.4%, Keyence 14.2% in 2024.', italic=True); r += 2
    m.sec(ws, r, 'Is there a price war? The evidence, both ways', 9)
    for a, b in [('Hikrobot, average price per vision product, RMB', '1,452 in 2020, 1,441 in 2021, 1,490 in 2022, 1,459 in the first half of 2023. Gross margin 41% to 48%. '+HIK), ('OPT (China), core vision parts', '2025: units up 35%, sales up 21%, so sales per unit fell about 10%. Gross margin rose 0.5 points to 65.5%. A bought company changes the mix. https://pdf.dfcfw.com/pdf/H2_AN202604021820990786_1.pdf p47'), ('iRAYPLE (Dahua)', 'Vision sales fell 34% in 2024 and the company lost RMB 152m. Its prospectus with later prices could not be opened (file gone)'), ('Basler on China', '"It\'s kind of a red ocean situation." Matching local prices is "not sustainable" (calls for Q4 2024 and Q2 2024)'), ('Basler on Europe', '"Pricing is rational" (call for Q2 2024)'), ('Basler\'s own gross margin', '42.2% in 2023, 47.4% in 2025, 52.9% in nine months of 2026: no sign of falling prices now'), ('My reading', 'No collapse, but a slow slide. China falls 2.5% a year in the base, 4% in the bear, 1.5% in the bull. Elsewhere 1%, 2% and 0.5%')]: r += 1; m.put(ws, r, 1, a); m.put(ws, r, 2, b)
    wid(ws, 60, 11)
def base_rates(m, ws):
    m.title('BaseRates', 'What happened to 43 makers of test, measuring, optical and chip equipment after an order boom?', 'US$ m. Rule and list: data/spot_check.md and data/sample.csv. Boom = sales of 75 to 1,000, up 25% or more in the year. 2010 to 2021. Source: yearly tables on data.sec.gov.')
    R_ = list(csv.DictReader(open(D0/'sample.csv'))); t = 14; n0, n1 = t+1, t+len(R_); g = f'$I${n0}:$I${n1}'
    m.head(ws, t, ['Company', 'Code', 'Boom year', 'Sales that year', 'Last year used', 'Sales then', 'Spent on deals', 'Growth a year, as reported', 'Growth a year, deals taken out', 'Lowest in 3 years'])
    for i, x in enumerate(R_):
        r = n0+i; m.put(ws, r, 1, x['company'].title()); 
        for j, (k, f) in enumerate((('sic', 'i'), ('boom_year', 'i'), ('sales_boom_usdm', 'm'), ('last_year_used', 'i'), ('sales_last_usdm', 'm'), ('spent_on_deals_usdm', 'm'))): m.put(ws, r, 2+j, float(x[k]), '0' if f == 'i' else f, BL)
        m.put(ws, r, 8, f'=(F{r}/D{r})^(1/(E{r}-C{r}))-1', 'p'); m.put(ws, r, 9, f'=(MAX(F{r}-G{r}/2,1)/D{r})^(1/(E{r}-C{r}))-1', 'p'); m.put(ws, r, 10, float(x['lowest_in_3_years_vs_boom'] or 0), 'p', BL)
    m.head(ws, 4, ['', 'Bear', 'Base', 'Bull', 'All'])
    m.put(ws, 5, 1, 'Growth a year FY26 to FY31 in my cases'); [m.put(ws, 5, 2+j, f"=({m.ref(n,'rev','fy',5)}/{m.ref(n,'rev','fy',0)})^0.2-1", 'p1') for j, n in enumerate(CASES)]
    m.put(ws, 6, 1, 'Cut points (fixed before the count)'); m.put(ws, 6, 2, -.03, 'p', BL); m.put(ws, 6, 4, .05, 'p', BL)
    m.put(ws, 7, 1, 'Booms in each group, deals taken out', bold=True); m.put(ws, 7, 2, f'=COUNTIF({g},"<-0.03")', 'i'); m.put(ws, 7, 4, f'=COUNTIF({g},">0.05")', 'i'); m.put(ws, 7, 5, len(R_), 'i', BL); m.put(ws, 7, 3, '=E7-B7-D7', 'i')
    m.put(ws, 8, 1, 'Share', bold=True); [m.put(ws, 8, 2+j, f'={c}7/$E$7', 'p') for j, c in enumerate('BCD')]; m.put(ws, 9, 1, 'Odds used'); [m.put(ws, 9, 2+j, f'={n}!$D${m.sr["prob"]}', 'p') for j, n in enumerate(CASES)]
    h = g.replace('I', 'H'); m.put(ws, 10, 1, 'Share if bought-in sales stay in'); m.put(ws, 10, 2, f'=COUNTIF({h},"<-0.03")/E7', 'p'); m.put(ws, 10, 4, f'=COUNTIF({h},">0.05")/E7', 'p'); m.put(ws, 10, 3, '=1-B10-D10', 'p')
    m.put(ws, 11, 1, 'Weak points: 2010 booms follow the crash of 2009, chip equipment had a strong decade, and companies that never filed are missing. Deals are taken out at two euros paid per euro of sales.', italic=True)
    m.checks.append(('BaseRates: odds used match the count to one point', '=MAX(ABS(B8-B9),ABS(C8-C9),ABS(D8-D9))<0.011')); wid(ws, 60, 13)
DEALS = [('Atlas Copco / Perceptron', 2020, 'US$', 62.7, 62.3, 'Sold after weak years', 'https://www.atlascopcogroup.com/en/media/press-releases/2020/20200928-peceptron'), ('MiddleGround / Stemmer Imaging', 2024, 'EUR', 312, 146.3, 'Holder of 69% sold. About 50% above the last price. Share value, not company value', 'https://photonics.com/Articles/STEMMER_IMAGING_Receives_Takeover_Bid/a70159'),
         ('AMETEK / FARO', 2025, 'US$', 920, 340, '40% above the last price', 'https://www.ametek.com/newsroom/news/investor/2025/may/ametek-to-acquire-faro-technologies'), ('Teledyne / FLIR', 2021, 'US$', 8000, 1920, 'Sales figure from a search result', 'https://www.teledyne.com/en-us/news/Pages/teledyne-to-acquire-flir-systems.aspx'), ('Cognex / Moritex', 2023, 'US$', 275, 58, 'Sales worked out from "6% to 8%" of Cognex', 'https://finance.yahoo.com/news/1-cognex-buy-japan-optics-074225336.html'),
         ('Cognex / RealSense', 2026, 'US$', 500, 85, 'Forecast sales, up over 50%', 'https://www.prnewswire.com/news-releases/cognex-to-acquire-realsense-expanding-machine-vision-leadership-into-high-growth-robotic-perception-market-302885738.html'), ('Atlas Copco / ISRA Vision', 2020, 'EUR', 1094, 154, 'Founder and allies sold 29%. 43% above the last price', 'https://www.atlascopcogroup.com/en/media/press-releases/2020/20200210-isra'), ('Zebra / Matrox Imaging', 2022, 'US$', 875, 100, '', 'https://www.abiresearch.com/market-research/product/7780532-zebra-advances-machine-vision-posture-with/')]
def deals(m, ws):
    m.title('Deals', 'What have buyers paid for vision and measuring companies, and can Basler be sold?', 'Millions, in the currency shown.'); m.head(ws, 4, ['Buyer / company', 'Year', 'Currency', 'Value', 'Sales', 'Value / sales', 'Note', 'Source'])
    for i, x in enumerate(DEALS): r = 5+i; [m.put(ws, r, 1+j, v, 'm0' if j in (3, 4) else '0' if j == 1 else None, BL if j in (3, 4) else None) for j, v in enumerate(x[:5])]; m.put(ws, r, 6, f'=D{r}/E{r}', 'n1'); m.put(ws, r, 7, x[5]); m.put(ws, r, 8, x[6])
    r = 14
    for lb, f, n in (('Lowest. The bear takes its own 2031 multiple instead', '=MIN(F5:F12)', 'Bear'), ('Average of the lower half', '=AVERAGE(F5:F8)', 'Base'), ('Middle', '=MEDIAN(F5:F12)', 'Bull')): m.put(ws, r, 1, lb); m.put(ws, r, 6, f, 'n1'); m.put(ws, r, 7, f'Used in the {n.lower()} case:'); m.put(ws, r, 8, f"={n}!$D${m.sr['bu_x']}", 'n1'); r += 1
    r += 1; m.sec(ws, r, 'One holder decides', 8)
    for a, b in [('Basler', 'Norbert Basler\'s holding has 53%. No sale without it. No sign of one. He was born in 1963 and has sat on the supervisory board since 2002. '+AR(2025)+' p14, p22'), ('Sold: ISRA Vision 2020', 'The founder used the sale to settle who follows him'), ('Sold: Stemmer Imaging 2024', 'A finance group with 69% sold'), ('Not sold: Renishaw 2021', 'The founders put their 53% up for sale. Four months later no offer was good enough. https://optics.org/news/renishaw-backtracks-on-planned-sale-as-offers-do-not-meet-objectives'),
                 ('Never bought and worth nothing', 'Roboception: Basler\'s own 25% stake was written to zero in 18 months'), ('Odds used', '10% over the forecast, in every case. That is my judgment')]: r += 1; m.put(ws, r, 1, a); m.put(ws, r, 2, b)
    wid(ws, 44, 12); ws.column_dimensions['G'].width = 50
PEV = [('Omron', 13.71), ('Hikvision', 14.75), ('Jenoptik', 15.0), ('TKH (owns Allied Vision)', 17.35), ('Zebra', 17.68), ('Hexagon', 19.39), ('Mycronic', 20.93), ('Renishaw', 23.34), ('Keyence', 23.38), ('Teledyne', 24.48), ('Cognex', 26.96), ('Datalogic', 27.26), ('Novanta', 47.9), ('OPT', 65.84), ('Luster', 159.45)]
OWNX = [(2017, 4.0), (2018, 2.6), (2019, 3.3), (2020, 4.1), (2021, 7.3), (2022, 3.3), (2023, 1.9), (2024, 1.2), (2025, 2.2)]
def sc(m, n, k): return f'{n}!$D${m.sr[k]}'
# ------------------------------------------------------------------ the shared rule for sale multiples (shared/MODEL_GUIDE.md, 26 December 2026)
def industry(m, ws):
    """The industry ratio: what named peers sell for today against the shared formula. From data/processed/industry_peers.csv."""
    m.X = getattr(m, 'X', {}); m.title('IndustryPeers', 'Industry ratio: what peers sell for today, against the shared formula', 'The 16 vision and measuring companies this file named on 25 December 2026. All were listed before any ratio was seen. Leases count as debt on both sides. Development put on the balance sheet is taken off every margin, and the write-off of it is added back, as US accounts would show it.')
    m.head(ws, 4, ['Peer', 'EV / sales', 'Growth this year', 'Growth next year', 'Gross margin', 'Operating margin', 'Formula', 'Ratio', 'Source and note']); q = lambda x, a, b: f'MAX({a},MIN({b},{x}))'
    rows = list(csv.reader(open(P/'industry_peers.csv')))[1:]; n = len(rows)
    for i, x in enumerate(rows):
        r = 5+i; m.put(ws, r, 1, x[0]); [m.put(ws, r, 2+j, float(v), 'n2' if j == 0 else 'p1', '0000FF') for j, v in enumerate(x[1:6])]
        m.put(ws, r, 7, f"=MIN(12,1.55*EXP(2.4*({q(f'C{r}',-.2,.6)}+2*{q(f'D{r}',-.2,.6)})/3+1.5*({q(f'E{r}',.2,.7)}-0.2)+1.75*{q(f'F{r}',0,.3)}))", 'n2'); m.put(ws, r, 8, f"={q(f'B{r}',.2,40)}/G{r}", 'n2'); m.put(ws, r, 9, x[6]+', opened '+x[7]+('. '+x[8] if x[8] else ''))
    r = 6+n; m.put(ws, r, 1, 'Middle ratio', bold=True); m.put(ws, r, 8, f'=MEDIAN(H5:H{4+n})', 'n2', bold=True); m.put(ws, r+1, 1, 'Times this, for every sale multiple (power one third)', bold=True); m.put(ws, r+1, 8, f'=MAX(0.5,MIN(2,H{r}))^(1/3)', 'n3', bold=True); m.X.update(ratio=f'IndustryPeers!$H${r}', ratio_x=f'IndustryPeers!$H${r+1}')
    m.checks.append(('IndustryPeers: the ratio is the one from fair_multiple.py', f'=ABS(IndustryPeers!H{r}-{fair_multiple.peers(P/"industry_peers.csv")[0]:.6f})<0.005'))
    m.put(ws, r+3, 1, 'Only part of a gap lasts five years, so the ratio counts to the power one third. The evidence is thin: seven industry groups, and about 1% better accuracy (screen/frontier/multiples.md, section 8).')
    ws.column_dimensions['A'].width = 48; ws.column_dimensions['I'].width = 110
    for c in 'BCDEFGH': ws.column_dimensions[c].width = 14
RULE = 'Rule since 26 December 2026: 1.55 x e^(2.4 x growth + 1.5 x (gross margin - 20%) + 1.75 x operating margin), times sales. Growth is a third of that year and two thirds of the next. It was fitted on 1,864 past prices of 336 US companies outside drugs and explains about a third of the spread (screen/frontier/multiples.md, section 8). The result is multiplied by the industry ratio to the power one third (IndustryPeers tab). The bear takes 0.8 of it. '
def rule_rows(m, ws, r, y, om, om_why, gm_why, peer, peer_why, old, own):
    """The formula worked out live for year y, next to what the model uses, my own peers, the old multiple and my own later cash flows."""
    R = lambda n, k, q=y: m.ref(n, k, 'fy', q); V = m.val; z = min(y+1, 10); F = lambda v, a, b: f'MIN({b},MAX({a},{v}))'; q = r; m.head(ws, r, [f'{2026+y}, times sales', *CASES, 'How'])
    rows = [('Sales growth that year', lambda n, c: f"{R(n,'rev')}/{R(n,'rev',y-1)}-1", 'p1', 'Counts one third'), ('Sales growth the year after', lambda n, c: f"{R(n,'rev',z)}/{R(n,'rev',z-1)}-1", 'p1', 'Counts two thirds' if y < 10 else 'No year eleven in the forecast, so the same year again'), ('Gross margin, full cost', lambda n, c: f"{R(n,'gp')}/{R(n,'rev')}", 'p1', gm_why+'. Counts up to 70%'), ('Operating margin after stock pay', lambda n, c: om(n, y), 'p1', om_why),
        ('Middle of past companies like it', lambda n, c: f"MIN(12,1.55*EXP(2.4*({F(f'{c}{q+1}',-.2,.6)}+2*{F(f'{c}{q+2}',-.2,.6)})/3+1.5*({F(f'{c}{q+3}',.2,.7)}-0.2)+1.75*{F(f'{c}{q+4}',0,.3)}))", 'n2', 'shared/scripts/fair_multiple.py'), ('Industry ratio to the power one third', lambda n, c: m.X['ratio_x'], 'n3', 'IndustryPeers tab'), ('Share of it used', lambda n, c: '0.8' if n == 'Bear' else '1', 'n2', 'Bear 0.8: sales are above $100m'),
        ('The rule', lambda n, c: f'{c}{q+5}*{c}{q+6}*{c}{q+7}', 'n2', ''), ('Used', lambda n, c: sc(m, n, f'exit_s{y}'), 'n2', 'Input, two decimals'), ('Same, times EBITDA after stock pay', lambda n, c: f"IF({R(n,'ebitda')}>0,{V(n,'e%d' % y)}/{R(n,'ebitda')},0)", 'x', '0 = no profit'),
        ('Test: my own peers', lambda n, c: peer(n, c), 'n2', peer_why), ('Used before 26 December 2026', lambda n, c: str(old[CASES.index(n)]), 'n2', 'Typed'), ('What the case\'s own later cash flows are worth', lambda n, c: f"{own(n,y)}/{R(n,'rev')}", 'n2', 'For information only: cash flow already has its own weight')]
    for i, (lb, f, fmt, w) in enumerate(rows): m.put(ws, q+1+i, 1, lb, bold=lb in ('Used', 'The rule')); [m.put(ws, q+1+i, 2+j, '='+f(n, L(2+j)), fmt, bold=lb == 'Used') for j, n in enumerate(CASES)]; m.put(ws, q+1+i, 5, w)
    m.checks.append((f'ExitTest: the {2026+y} multiple used is the rule in every case', '=AND('+','.join(f'ABS({ws.title}!{c}{q+8}-{ws.title}!{c}{q+9})<0.011' for c in 'BCD')+')'))
    if y == 5:
        for k, o in (('own5', 13), ('peer5', 11), ('eb5', 10), ('old5', 12)): m.X.update({f'{k}_{n.lower()}': f'{ws.title}!${c}${q+o}' for n, c in zip(CASES, 'BCD')})
    return q+len(rows)+2
def share_rows(m, ws, r, record):
    m.head(ws, r, ['Shares: diluted count at the end of 2031 over today', *CASES, 'How']); [m.put(ws, r+1, 2+j, f"={m.ref(n,'sh','fy',5)}/{m.named['sh_fd']}", 'n2', bold=True) for j, n in enumerate(CASES)]; m.put(ws, r+1, 1, 'Growth in the share count, times'); m.put(ws, r+1, 5, record+' Past companies: 1.3 in the middle, 1.2 for the best fifth')
    [m.put(ws, r+2, 2+j, f"={m.val(n,'p5')}/{m.G['price']}", 'n2') for j, n in enumerate(CASES)]; m.put(ws, r+2, 1, 'Share price at the end of 2031 over today\'s price')
    t = r+3; m.put(ws, t, 1, 'New shares sold in 2030, m'); m.put(ws, t+1, 1, 'New shares sold in 2031, m'); m.put(ws, t+2, 1, 'Price they get in 2031, $'); m.put(ws, t+3, 1, 'What the case itself is worth in 2031, $'); m.put(ws, t+3, 5, 'Value today, grown at the discount rate. New shares never sell above it, so they add no value')
    for j, n in enumerate(CASES):
        c = 'BCD'[j]; m.put(ws, t, 2+j, f"={m.ref(n,'raise_s','fy',4)}/{m.ref(n,'px','fy',4)}", 'n2'); m.put(ws, t+1, 2+j, f"={m.ref(n,'raise_s','fy',5)}/{m.ref(n,'px','fy',5)}", 'n2'); m.put(ws, t+2, 2+j, f"={m.ref(n,'px','fy',5)}", 'px'); m.put(ws, t+3, 2+j, f"={m.val(n,'val')}*(1+{sc(m,n,'wacc')})^5", 'px')
    m.checks.append(('ExitTest: new shares are not sold above what the case is worth', '=AND('+','.join(f'OR({ws.title}!{c}{t+1}<0.005,{ws.title}!{c}{t+2}<{ws.title}!{c}{t+3}*1.015)' for c in 'BCD')+')'))
    m.X.update({f'shx_{n.lower()}': f'{ws.title}!${c}${r+1}' for n, c in zip(CASES, 'BCD')}); m.X.update({f'p5x_{n.lower()}': f'{ws.title}!${c}${r+2}' for n, c in zip(CASES, 'BCD')}); return t+5
def exittest(m, ws):
    m.title('ExitTest', 'Does each exit multiple fit the cash flows that follow it?', RULE+'It stands at the foot of this tab. The figures above it, own later cash flows and the middle listed peer, set the multiples until then. Now they are only a test.')
    m.head(ws, 4, ['', *CASES]); lab = ['Sales FY31', 'Value at end FY31 of cash flows FY32 to FY36', 'Value at end FY31 of everything after FY36', '(a) Own cash flows, times FY31 sales', 'Mid-cycle margin, development expensed', '(b) Middle peer x that margin, times sales', 'Halfway: the rule until 26 December 2026', 'Used in the model', 'Own cash flows at end FY36, times FY36 sales', 'Halfway: the rule until 26 December 2026', 'Used in the model', 'Year-5 multiple as EV / operating profit of FY31, development expensed', 'DCF value per share', 'Year-5 exit value per share, today\'s money', 'Exit over DCF']
    for i, x in enumerate(lab): m.put(ws, 5+i, 1, x, bold=x.startswith('Used'))
    for j, n in enumerate(CASES):
        C = L(2+j); f = lambda k, y: m.ref(n, k, 'fy', y); s = lambda k: f'{n}!$D${m.sr[k]}'; w = s('wacc'); V = lambda k: m.val(n, k)
        F = ['='+f('rev', 5), '='+'+'.join(f'{f("ufcf", 5+k)}/(1+{w})^{k-.5}' for k in range(1, 6)), f'=({V("fade0")}+{V("tv")})/(1+{w})^5', f'=({C}6+{C}7)/{C}5', '='+s('tm'), f'=$B$38*{C}9', f'=({C}8+{C}10)/2', '='+s('exit_s5'), f'=({V("fade0")}+{V("tv")})/{f("rev", 10)}', f'=({C}13+{C}10)/2', '='+s('exit_s10'), f'={C}12*{C}5/({f("ebit",5)}-{f("capex_dev",5)}+{f("dep_dev",5)})', '='+V('dcf'), '='+V('pvexit'), f'={C}18/{C}17']
        for i, x in enumerate(F): m.put(ws, 5+i, 2+j, x, 'm0' if i < 3 else 'p1' if i == 4 else 'px' if i in (12, 13) else 'n2', bold=i in (7, 10))
    m.sec(ws, 21, 'Listed peers: EV / operating profit, last twelve months', 8)
    for i, (a, v) in enumerate(PEV): m.put(ws, 22+i, 1, a); m.put(ws, 22+i, 2, v, 'n1', BL)
    m.put(ws, 38, 1, 'Middle of fifteen', bold=True); m.put(ws, 38, 2, '=MEDIAN(B22:B36)', 'n1', bold=True); m.put(ws, 38, 3, COMPS+'. Viscom is left out: it makes a loss')
    m.put(ws, 40, 1, 'Basler\'s own EV / sales at year end'); [(m.put(ws, 40, 2+i, y, '0'), m.put(ws, 41, 2+i, v, 'n1', BL)) for i, (y, v) in enumerate(OWNX)]; m.put(ws, 42, 1, 'Middle'); m.put(ws, 42, 2, '=MEDIAN(B41:J41)', 'n1'); m.put(ws, 42, 3, 'data/research.md section I. Market values from the annual reports')
    r = 45; own = lambda n, y: f"ExitTest!{'BCD'[CASES.index(n)]}{8 if y == 5 else 13}*{m.ref(n,'rev','fy',y)}"
    for y in (5, 10): r = rule_rows(m, ws, r, y, lambda n, y: f"({m.ref(n,'ebit','fy',y)}-{m.ref(n,'capex_dev','fy',y)}+{m.ref(n,'dep_dev','fy',y)})/{m.ref(n,'rev','fy',y)}", 'IFRS puts development on the balance sheet. That spending is taken off and its write-off added back. No stock pay', 'On cost of sales as reported, full cost', lambda n, c: f'{c}10', 'Middle listed peer, 23.3 times operating profit, on the mid-cycle margin: row 10', OLDX[0 if y == 5 else 1], own)
    share_rows(m, ws, r, 'Own record: 29.91m on average in 2021, after the 3 for 1 split, to 30.76m in June 2026, 1.03 times (annual report 2021 p60, half-year report 2026 p15).')
    wid(ws, 70, 12)
def bigidea(m, ws):
    m.title('BigIdea', 'Cameras as the eyes of robots and automatic factories: in or out?', 'OUT of the value. This tab shows what it would add. Rule written before the count: it needs a sourced size clearly above the bull case, and odds from the list of similar companies.')
    r = 4; m.head(ws, r, ['Item', 'Value', 'Why / source']); B = {}
    for k, lb, v, f, w in [('m30', 'Depth cameras for robots, world, 2030, US$ m', 1600, 'm0', 'Cognex, on buying RealSense in September 2026. 600 today'), ('g', 'Growth a year from 2030 to 2036', .15, 'p', 'Mine. It is over 25% a year until 2030'), ('sh', 'Share Basler wins', .15, 'p', 'RealSense, the leader, has about 14% now (85 of 600). Basler shows no sales in this field'),
                          ('rob', 'Robot sales in 2036, EUR m', '=B5*(1+B6)^6*B7/%s' % FX, 'm0', ''), ('bull', 'Bull case sales in 2036, EUR m', '='+m.ref('Bull', 'rev', 'fy', 10), 'm0', ''), ('tot', 'Together', '=B8+B9', 'm0', ''), ('mul', 'Times sales of 2026', '=B10/'+m.ref('Bull', 'rev', 'fy', 0), 'n1', ''), ('mg', 'Operating margin', .2, 'p', 'Teledyne today'), ('x', 'EV / operating profit', 20, 'n1', 'A little under the middle peer'),
                          ('px', 'Share price in 2036, EUR', "=(B10*B12*B13+%s-%s)/%s" % (m.ref('Bull', 'cash', 'fy', 10), m.ref('Bull', 'debt', 'fy', 10), m.ref('Bull', 'sh', 'fy', 10)), 'px', 'With the cash of the bull case'), ('pv', 'Worth today at 10%', '=B14/1.1^10.02', 'px', ''), ('rat', 'Against the bull case', '=B15/'+m.val('Bull', 'val'), 'n1', 'Clearly more, as the rule asks'),
                          ('n', 'Companies in the list that grew this much in ten years', 1, 'i', 'Of 18 with ten years of data: Coherent, about six times, after paying US$1.7bn in cash for other companies on the way. None did it alone'), ('od', 'Highest odds the list supports', '=B17/18', 'p', 'And that is for any reason, not for robots'), ('my', 'Odds I could defend', .02, 'p', 'Basler has no signed robot customer, no robot or 3D sales figure, and its robot stake was written to zero'),
                          ('add', 'What it would add to the weighted value, EUR', '=B19*(B15-%s)' % m.val('Bull', 'val'), 'px', 'Odds taken out of the bull')]:
        r += 1; B[k] = r; m.put(ws, r, 1, lb, bold=k in ('pv', 'add')); m.put(ws, r, 2, v, f, None if isinstance(v, str) else BL); m.put(ws, r, 3, w)
    m.put(ws, r+2, 1, 'Decision: no. The size is there, the evidence is not. With it at 2% or at 6% the signal is the same (WhatIf tab).', bold=True); wid(ws, 60, 14)
def whatif(m, ws):
    f = P/'reruns.json'; T = json.loads(f.read_text())['rows'] if f.exists() else []
    m.title('WhatIf', 'One change at a time: value, buying range and signal', 'Every formula of the model rerun with one change (companies/BSL/sensitivity.py). Static results: rerun after any change to inputs. The first row must match the live model.')
    m.head(ws, 4, ['Change', 'Bear', 'Base', 'Bull', 'Weighted', 'Start buying from', 'to', 'Signal'])
    for i, x in enumerate(T): r = 5+i; m.put(ws, r, 1, x['label']); [m.put(ws, r, 2+j, v, 'px', BL) for j, v in enumerate([*x['cases'], x['weighted'], *x['start']])]; m.put(ws, r, 8, x['signal'])
    if T: m.checks.append(('WhatIf: the typed rerun matches the live model', f"=ABS(WhatIf!$E$5-({'+'.join(f'{n}!$D${m.sr[chr(112)+chr(114)+chr(111)+chr(98)]}*{m.val(n,chr(118)+chr(97)+chr(108))}' for n in CASES)}))<0.02"))
    wid(ws, 92, 13)
def sale(m, si):
    c = L(m.col['fy', 2]); x = lambda k: f'{c}{m.pos[k]}'; sc = lambda k: f'$D${m.sr[k]}'
    return f"=MAX(0.01,({sc('bu_x')}*{x('rev')}+{x('cash')}-{x('debt')}+{sc('other_claims')})/{x('sh')})/(1+{sc('wacc')})^(({c}$5-{m.G['valdate']})/365)"
SA = COMPS+', see ExitTest'
PEER = [(n, t, ev, rv, gp, eb, None, SA) for n, t, ev, rv, gp, eb in [('Cognex', 'CGNX', 7590, 1130, 784.4, 309.8), ('Teledyne', 'TDY', 32180, 6520, 2840, 1660), ('Zebra', 'ZBRA', 17940, 6140, 3000, 1240), ('Novanta', 'NOVT', 6120, 1090, 483.4, 201.2), ('Keyence (JPY)', '6861', 17270000, 1360000, 1150000, 749750), ('Omron (JPY)', '6645', 1080000, 799170, 381500, 123560),
    ('TKH (EUR)', 'TWEKA', 2510, 1860, 932.6, 217.0), ('Jenoptik (EUR)', 'JEN', 2370, 1100, 394.6, 216.5), ('Datalogic (EUR)', 'DAL', 325, 508.9, 218.4, 27.9), ('Viscom (EUR)', 'V6C', 91.6, 84.6, 52.9, 3.2), ('Renishaw (GBP)', 'RSW', 3720, 815.8, 389.2, 179.1), ('Hexagon (SEK)', 'HEXA', 296350, 62810, 41340, 17420), ('Mycronic (SEK)', 'MYCR', 57260, 9300, 5100, 2960), ('Hikvision (CNY)', '002415', 314470, 100790, 48950, 23150), ('OPT (CNY)', '688686', 15390, 1640, 927.7, 268.5), ('Luster (CNY)', '688400', 14720, 3060, 1160, 153.8)]]
REV = ['Sales of about 1.4bn in ten years. My bull case has 0.63bn', 'Close to Basler\'s goal for the margin. Needs about a tenth of a market twice today\'s size, against 4% now', '11% a year for ten years, starting from a boom year. About four of the 18 companies in my list with ten years of data did that', 'The margin of 2026 for good, and growth a little above my bull case', 'Above Teledyne\'s margin, and the growth of the industry forecast (7.2%) for ten years']
def EXTRA():
    ny = '-{rev@fq0}'
    return dict(extra_tabs={'TrueProfit': true_profit, 'Cycle': cycle, 'UnitsAndPrice': units, 'BaseRates': base_rates, 'Deals': deals, 'IndustryPeers': industry, 'ExitTest': exittest, 'BigIdea': bigidea, 'WhatIf': whatif},
        reverse=dict(m0=.19, m0_why='Operating profit of the last four quarters, 54.2 on sales of 283.9, close to the same with development expensed', s2c=1.8, s2c_why='Sales of 250 in a normal year on about 135 of plant, development, leases and working capital', margins=[.10, .125, .15, .18, .21], verdict=REV),
        guidance=[('Sales', 'FY26', 295, 300, 299.7, '{rev@fy0}', 'm', 'Inside the guidance. Q4 is held to 71 by parts', Q3+' p8 ; '+FC), ('Operating margin', 'FY26', .175, .195, .195, '{ebit@fy0}/{rev@fy0}', 'p', 'Upper half: guidance was raised three times in 2026', Q3+' p8 ; '+FN),
            ('Operating profit', 'Q4 FY26', .5, 7.4, 7.3, '{ebit@fq0}', 'm', 'Guidance and consensus less the nine months of 51.1. The staff bonus sits here', Q3), ('Sales', 'FY27', None, None, 326.8, '{rev@fy1}', 'm', 'Below. The order book covers the first half, then orders fall under sales', FC),
            ('Operating profit', 'FY27', None, None, 55.2, '{ebit@fy1}', 'm', 'Close, on fewer sales, because the bonus shrinks', FN), ('Operating profit', 'FY28', None, None, 57.8, '{ebit@fy2}', 'm', 'Far below. Brokers have no down year. The company says one will come', FN), ('EBITDA', 'FY27', None, None, 73.5, '{ebitda@fy1}', 'm', 'As above', FN), ('Earnings per share', 'FY27', None, None, 1.28, '{ni@fy1}/{sh@fy1}', 'n2', '', FN), ('Earnings per share', 'FY28', None, None, 1.34, '{ni@fy2}/{sh@fy2}', 'n2', 'Down year', FN),
            ('Sales', 'FY28', 275, None, None, '{rev@fy2}', 'm', 'Goal for 2028 set in early 2025. 2026 is already above it, my down year is below', AR(2025)+' p5')],
        unit_econ=[('Orders (FY26 is Q4 only, none after FY28)', 'm', '{od}'), ('Gross margin', 'p', '{gp}/{rev}'), ('Operating costs as % of sales', 'p', '({rnd}+{sga})/{rev}'), ('China share of sales', 'p', '{rev_cn}/{rev}'), ('Operating margin', 'p', '{ebit}/{rev}')],
        hist_kpis=[('k_ord', 'Orders', 'm'), ('k_gm', 'Gross margin', 'p'), ('k_em', 'Operating margin', 'p'), ('k_ox', 'Operating costs as % of sales', 'p'), ('k_dev', 'Full development cost', 'm'), ('k_cap', 'Development put on the balance sheet', 'm'), ('k_off', 'Development written off', 'm'), ('k_exp', 'Operating profit with development expensed', 'm'), ('k_expm', 'Margin with development expensed', 'p'), ('k_net', 'Cash less bank debt', 'm')],
        summary_notes=['Sales by region for 2026 are worked back from rounded percentages in the quarterly reports. Each can be off by 1 to 2.', 'Cost of revenue is shown after currency earnings, as in Basler\'s gross profit. 2024 and the first quarters of 2025 are the restated figures.', 'The engine splits a year into quarters with one pattern for all cases. This model replaces that with the case\'s own order book (see the Cycle tab).'])


# ---------------------------------------------------------------- inputs
PROB = [.33, .37, .30]
X5, X10 = [2.05, 3.41, 3.99], [1.97, 3.26, 3.54]      # the shared rule: see the foot of ExitTest
OLDX = [.75, 2.05, 3.10], [.75, 2.05, 3.0]      # before 26 December 2026
PXR = {'Bear': (0.66, 0.71), 'Base': (1.7, 2.15), 'Bull': (2.87, 3.73)}      # each case's own year-5 and year-10 price over today's; set by iteration
WR = {'Bear': 0.289, 'Base': 0.791, 'Bull': 1.386}      # what the case is worth today over today's price; set by iteration
XS = {'Bear': 3.08, 'Base': 0.43, 'Bull': 0.43}      # shares sold in each of 2030 and 2031, millions; set by iteration
WACC = .10
def path(n):
    a, b = PXR[n]; p = [round(a**(y/5), 3) for y in range(6)]+[round(a*(b/a)**(y/5), 3) for y in range(1, 6)]
    return [1.0]+[min(p[y], round(WR[n]*(1+WACC)**y, 3)) for y in range(1, 11)]      # new shares sell at the lower of the path and what the case itself is worth by then
PEERX = 23.3
def ramp(v, g, n=11): 
    v = list(v)
    while len(v) < n: v.append(round(v[-1]*(1+g), 4))
    return v
def config():
    H, src = history(); date, price = market.close('BSL'); ser = []
    pad = lambda v: list(v)+[v[-1]]*(11-len(v)); T = lambda be, ba, bu: {'Bear': pad(be), 'Base': pad(ba), 'Bull': pad(bu)}
    def s(k, lab, u, f, v, why, source=JUDG): ser.append((k, lab, u, f, v if isinstance(v, dict) else pad(v), why, source))
    # ---- orders by quarter: columns are years, rows are quarters
    UPB = [1, 1, 1, 1.0260, 1.0520]+[1.0780]*6; UPR = [1, 1, 1, 1.0457, 1.0913]+[1.1370]*6      # costs grow with the extra sales of 2029 to 2031
    O = {'Bear': ([46, 40], [34, 27, 23, 21, 21, 23, 25, 27], [33, 27, 23, 21, 21, 22, 23, 24]), 'Base': ([51, 42], [39, 32, 29, 27, 27, 29, 31, 33], [36, 31, 28, 27, 27, 28, 29, 30]), 'Bull': ([53, 43], [44, 39, 36, 35, 37, 39, 41, 43], [38, 35, 33, 33, 34, 35, 37, 39])}
    wt = ['A repeat of 2021 to 2023. Orders fall 57% from the top quarter. Customers used up stock then', 'Orders fall 45% from the top quarter. The two past falls were 57% and 60%. I use less, because about half of the 2026 rise is timing and the order book is 1.3 quarters of sales, against 2.8 in 2021', 'Like 2017 to 2019: orders fall for two or three quarters, but yearly sales do not']
    wr = ['Same pattern in the rest of industry', 'The rest rose less in 2026, so it falls less', 'Broad factory demand picks up while chips cool']
    for j, (st, lab, w) in enumerate((('ot', 'Orders from chip and electronics plants, data centres and warehouses', wt), ('or', 'Orders from all other customers', wr))):
        for q in range(4):
            s(f'{st}{q+1}', f'{lab}: quarter {q+1}', '$m', 'm', {n: [O[n][0][j] if q == 3 else 0, O[n][1+j][q], O[n][1+j][4+q]]+[0]*8 for n in CASES}, w if q == 0 else 'See quarter 1', C3+' ; '+DOS if q == 0 else JUDG)
    s('cx', 'Cancelled orders, share of the opening book in each quarter', '%', 'p', T([.01, .05, .02], [0, .02, .01], [0, .01, .005]), ['Cancellations of 2021 orders came to 32.8, or 10% of that year', 'A third to a half of that rate', 'Little'], DOS)
    s('isq', 'Order book drives sales (1) or trend (0)', '#', 'i', [1, 1, 1, 0], 'Quarters to the end of 2028, then a trend by region', JUDG)
    # ---- regions
    for k, lab, v, w, so in [('cn', 'China', T([.27, .255, .21], [.27, .265, .235], [.27, .28, .27]), ['In 2023 Asia fell 34% while Europe held. China fell from almost 80 to 42.7 between the last peak and 2024', 'China was 34% of sales in Q1 2026 and 26% in Q3. It falls most in a down year', 'China keeps its nine-month share of 28%'], Q3),
                             ('am', 'Americas', T([.19, .205, .22], [.19, .20, .215], [.19, .195, .20]), '19% in the nine months of 2026. Warehouses and chip plants in the US', Q3), ('em', 'Europe, Middle East, Africa ("Europe etc.")', T([.28, .295, .345], [.28, .285, .315], [.28, .275, .28]), '28% in nine months of 2026, 32% in 2025. Falls least in a downturn', Q3)]:
        s('mx_'+k, f'{lab}: share of sales', '%', 'p', v, w, so)
    z = [0, 0, 0]
    s('vg_cn', 'China: growth in cameras sold', '%', 'p', T(z+[0.045]*3+[0], z+[0.0745, 0.0645, 0.0545]+[.03, .03, .03, .025, .025], z+[.10, .09, .08, .07, .065, .055, .045, .04]), ['Local makers take the growth', 'China\'s market grows faster, but Hikrobot\'s share there went from 10.1% to 13.6% in two years, and Basler calls it a "red ocean"', 'Plants for AI hardware keep buying foreign cameras'], HIK)
    s('pg_cn', 'China: price change a year, same mix', '%', 'p', T(z+[-.04], z+[-.025], z+[-.015]), ['Fall of half the pace of 2012 to 2018', 'Mixed evidence. Hikrobot\'s average price held at RMB 1,452 to 1,459 from 2020 to mid 2023. Basler\'s own fell 8% a year from 2012 to 2018 and then stopped. I use a third of that old pace', 'Close to flat'], HIK+' ; '+DOS)
    s('vg_ot', 'Other regions: growth in cameras sold', '%', 'p', T(z+[0.095, 0.09, 0.085]+[.035, .035, .035, .03, .03], z+[0.1395, 0.1245, 0.1095]+[.066, .062, .058, .053, .048], z+[.14, .135, .125, .088, .082, .072, .062, .052]),
      ['A slow recovery after the slump, to about 230 in FY31, level with 2025. Before the review of 26 December 2026 it was 202, and the bear then ended below its record', 'Recovery after a down year. FY31 sales of about 330 are 4.2% of an 8.4bn dollar market, about the share held in 2025. The size is between Interact (May 2026, 7.2% a year) and Yole (2024, about 2%), with more weight on the newer one. After FY31 growth eases to about 3.5%', 'FY31 sales are 5.6% of an 8.9bn dollar market (Interact). Chip and data centre plants outside China keep growing'], IA+' ; '+YO)
    s('pg_ot', 'Other regions: price change a year, same mix', '%', 'p', T(z+[-.02], z+[-.01], z+[-.005]), ['Chinese brands go abroad. Only 9% to 11% of Hikrobot\'s sales were outside China in 2022', 'Basler says pricing in Europe is rational. New models are cheaper for the same pixels', 'Holds'], HIK)
    # ---- costs
    s('vc_cn', 'Variable cost of sales, China', '% of sales', 'p', T([.445, .455, .475, .485, .495, .50], [.44, .443, .45, .452, .455], [.44, .435, .432, .455]), 'All cost of sales: 2025 115.3 on 224.5, nine months 2026 108.2 on 227.4. A fixed part of about 28 a year leaves 39% of sales. I put China six points higher because prices are lowest there. No split is published', Q3+' ; '+AR(2025))
    s('vc_ot', 'Variable cost of sales, other regions', '% of sales', 'p', T([.375, .378, .385, .39, .395, .40], [.37, .374, .38, .382, .385], [.37, .368, .366, .39]), ['Prices fall, costs do not', 'Parts get dearer in 2027. Gross margin lands near 50% in FY31. The company says a normal level is 49% to 50%, or even 48%', 'From FY29 rivals and mix take 2.5 points: high growth and a peak margin for good is too much to ask at once'], C2+' ; '+C4)
    s('mf', 'Fixed cost inside cost of sales (cash)', '$m', 'm', {'Bear': [round(x*y, 2) for x, y in zip(ramp([6.5, 27, 24.5, 23.5, 23.5, 23.5], .005), UPR)], 'Base': [round(x*y, 2) for x, y in zip(ramp([6.5, 27, 26.5, 27.3, 28.2, 29], .03), UPB)], 'Bull': [6.5, 28, 29.5, 32, 35, 38, 40, 42, 44, 46, 48]}, 'Fit on 2024, 2025 and nine months of 2026, less 1.8 of depreciation', AR(2025))
    s('sm', 'Sales and marketing (cash)', '$m', 'm', {'Bear': [round(x*y, 2) for x, y in zip(ramp([13.2, 43, 39, 37, 36.5, 36.5], .005), UPR)], 'Base': [round(x*y, 2) for x, y in zip([13.2, 45, 43.5, 45.5, 48.5, 51.5, 54, 56.5, 59, 61.5, 63.5], UPB)], 'Bull': [13.2, 46, 48.5, 56, 63.5, 71.5, 78.5, 85.5, 92, 97.5, 102]},
      ['Cuts as in 2023 and 2024. All operating cost went from 110 in 2023 to 89 in 2025', 'Three lines together: about 80 a year at the nine-month pace, 87 with the staff bonus. FY27 has 50 more staff, wages up 3% and a smaller bonus. FY28 has no bonus and a hiring stop. Then cost grows with sales. It was 39% to 41% of sales in 2020, 2021, 2022 and 2025', 'Cost grows almost as fast as sales, as in every past upturn'], Q3+' ; '+AR(2025))
    s('ga', 'General administration (cash)', '$m', 'm', {'Bear': [round(x*y, 2) for x, y in zip(ramp([6.2, 17.5, 15.5, 14.5, 14.5, 14.5], .005), UPR)], 'Base': [round(x*y, 2) for x, y in zip([6.2, 18, 17, 17.7, 18.7, 19.7, 20.5, 21.3, 22.2, 23, 23.8], UPB)], 'Bull': [6.2, 18.5, 19, 21.5, 24, 26.5, 29, 31.5, 33.5, 35.5, 37]}, 'As above. Q4 26 holds the staff bonus for all lines, so that operating profit fits the guidance', Q3)
    s('rd', 'Development in the income statement (cash)', '$m', 'm', {'Bear': [round(x*y, 2) for x, y in zip(ramp([8, 24.5, 21.5, 20.5, 20.5, 20.5], .005), UPR)], 'Base': [round(x*y, 2) for x, y in zip([8, 24, 23.5, 24.8, 26.3, 27.8, 29, 30.2, 31.3, 32.5, 33.7], UPB)], 'Bull': [8, 24.5, 25.5, 29.5, 34.5, 39, 43, 46.5, 50, 53, 55.5]}, 'Full development cost less the part put on the balance sheet, before write-offs: 20.5 in 2025', AR(2025))
    s('oneoff', 'Restructuring', '$m', 'm', T([0, 3, 10, 0], [0, 0, 3, 0], [0]), ['12.2 in 2023', 'Some severance, 0.5 in 2025', 'None'], AR(2023))
    s('sbc_pct', 'Stock compensation as % of sales', '%', 'p', [0], 'Tiny: 4,632 shares for 2024', AR(2025))
    # ---- capital
    s('capex_dev_d', 'Development and software put on the balance sheet', '$m', 'm', {'Bear': ramp([2.4, 9.5, 8, 7.5, 7.5, 7.6], .02), 'Base': [2.4, 10, 9.5, 9.8, 10.2, 10.6, 11, 11.4, 11.8, 12.2, 12.6], 'Bull': [2.4, 10.5, 11.5, 13, 14.5, 16, 17.5, 19, 20, 21, 22]}, '8.7 in 2025, 5.8 in nine months of 2026. Software is new on the balance sheet since Q3 2026 and adds about 0.7 a quarter', Q3)
    s('capex_tan_d', 'Plant and equipment', '$m', 'm', {'Bear': ramp([.8, 2.2, 1.6, 1.6, 1.8, 2], .03), 'Base': [.8, 2.6, 2.2, 2.6, 3, 3.3, 3.5, 3.7, 3.9, 4.1, 4.3], 'Bull': [.8, 3, 3.5, 4.5, 5, 5.5, 6, 6.4, 6.8, 7.2, 7.5]}, '1.5 in 2025 and 1.3 in nine months of 2026, below the write-off of 2.9. That cannot last', AR(2025))
    s('capex_rou_d', 'New leases', '$m', 'm', {'Bear': ramp([1, 3, 3, 3], .02), 'Base': ramp([1, 4.2, 4.2, 4.3], .03), 'Bull': [1, 4.5, 4.8, 5.2, 5.6, 6, 6.3, 6.6, 6.9, 7.2, 7.5]}, '5.5 in 2025 and 1.8 in 2024. No cash leaves on the day, so an equal lease debt is drawn', AR(2025))
    s('dep_dev_r', 'Write-off rate, development', '%', 'p', [.16, .18, .19, .20, .21, .21], 'About 8.1 of 31 in 2025 with 1.1 of write-downs. All write-offs together ran at 14.0 a year in nine months of 2026, so the rate is lower now. It must rise until it meets spending', AR(2025))
    s('dep_tan_r', 'Write-off rate, plant and equipment', '%', 'p', [.27], '2.9 on about 11.5 in 2025', AR(2025)); s('dep_rou_r', 'Write-off rate, leases', '%', 'p', [.165], '3.8 on about 23 in 2025', AR(2025))
    s('amort_d', 'Write-off of other intangibles', '$m', 'm', [.6, 2.2, 1.8, 1.2, .8, .5, .4, .3, .2, 0, 0], '2.4 in 2025. The balance of about 8.0 runs down', AR(2025))
    s('repay_bank', 'Bank loans repaid', '$m', 'm', [2.4, 9.5, 8.5, 7, 5, 3, 1.826, 0, 0, 0, 0], 'Printed schedule: 9.5 within a year, about 5.9 after 2030', AR(2025)+' p113'); s('rate_bank', 'Interest on bank loans', '%', 'p', [.0195], 'State bank loans at 0.75% to 2.19%', AR(2025)+' p38')
    dr = {n: next(x for x in ser if x[0] == 'capex_rou_d')[4][n] for n in CASES}
    s('draw_lease', 'New lease debt', '$m', 'm', dr, 'Equal to new leases', JUDG); s('repay_lease', 'Lease debt repaid', '$m', 'm', {'Bear': ramp([.8, 3.3, 3.3, 3.2, 3.1, 3.1], .02), 'Base': [.8, 3.4, 3.6, 3.8, 3.9, 4, 4.2, 4.3, 4.5, 4.6, 4.8], 'Bull': [.8, 3.4, 3.8, 4.2, 4.6, 5, 5.4, 5.8, 6.1, 6.4, 6.7]}, '3.2 in 2025, 2.8 due within a year', AR(2025)); s('rate_lease', 'Interest on leases', '%', 'p', [.045], '0.8 on about 18.5 in 2025', AR(2025))
    s('cash_yield', 'Interest earned on cash', '%', 'p', [.012], '0.46 on about 36 of cash in nine months is 1.7% with currency effects; cash received was 0.26', Q3)
    s('px_index', 'Share price path (multiple of today)', 'x', 'n2', {n: path(n) for n in CASES}, 'Used only for the shares sold in 2030 and 2031. The path to each case\'s own year-5 and year-10 price, never above what the case itself is worth that year', JUDG)
    s('eq_raise', 'New shares sold', '$m', 'm', {n: [round(XS[n]*price*path(n)[y], 1) if y in (4, 5) else 0 for y in range(11)] for n in CASES}, 'No bill needs the money. Bear: past companies that did badly sold shares or paid with them, so the project rule asks for a count at least 1.20 times today\'s in five years. Base and bull: 1.03 times, its own record (29.91m on average in 2021 after the 3 for 1 split, 30.76m in June 2026). The cash stays in', AR(2021)+' p60 ; '+Q2+' p15 ; screen/frontier/multiples.md, section 8')
    for k, lab, v, w in [('ar', 'Receivables', T([.20, .165, .155], [.205, .18, .165], [.21, .20, .19, .18, .175]), 'Q3 2026 21.5% of trailing sales, 17.4% at end 2025, 15.5% in 2024. Collection takes 73 days'), ('inv', 'Inventory', T([.14, .185, .21, .19, .18, .175], [.135, .15, .175, .165, .16, .155], [.13, .135, .14, .14]), 'Q3 2026 13.0%, 14.6% at end 2025. It rose to 21% in 2023 and 2024 as sales fell'),
                         ('oca', 'Other current assets', [.040], 'Q3 2026 4.0%'), ('ap', 'Payables', T([.065, .06], [.07, .068, .065, .07], [.07, .072]), 'Q3 2026 6.5%, 8.7% at end 2025, 7.5% in 2024'), ('cl', 'Contract liabilities', [0], 'None'), ('ocl', 'Provisions, taxes and other current liabilities', T([.105, .085, .09, .085, .08], [.105, .088, .08], [.105, .095, .09, .085]), 'Q3 2026 9.6%, 7.7% at end 2025. The bonus is owed at year end and paid in spring')]:
        s(k+'_pct', lab+' as % of sales', '%', 'p', v, w, Q3)
    c = lambda k, lab, u, f, v, why, so=JUDG: (k, lab, u, f, v, why, so)
    scal = [c('prob', 'Probability', '%', 'p', PROB, 'Rule in data/spot_check.md. 86 order booms at 43 makers of test, measuring, optical and chip equipment. Bought-in sales are taken out at two euros paid per euro of sales. 31% fall in the bear, 34% in the base and 35% in the bull by growth alone. The bull here also needs a high margin, so I use 33 / 37 / 30, as the second reader advised', SAMP),
        c('wacc', 'Discount rate', '%', 'p', .10, 'Project start point for a profitable company of moderate risk. More bank cash than bank debt argues for less; a deep cycle and one 53% holder argue for more', 'US Treasury 5.03% on 2026-12-23 plus five points'),
        c('tg', 'Terminal growth', '%', 'p', [.02, .03, .03], 'Close to long-run money growth'),
        c('tm', 'Terminal operating margin, development expensed', '%', 'p', [.05, .125, .16], 'A mid-cycle level, not a peak. Operating margin averaged 9.4% from 2017 to 2026 with two down cycles inside. The company aims for 13% or more. 2026 is about 18% without one-offs. The base sits just under the goal. The bull stays two points under 2026 for good: 11% of past companies with such sales reached 19.7%. It is below Teledyne (20%) and Cognex (25%). Bear: break-even near 185 of sales', AR(2025)+' ; '+Q3),
        c('ronic', 'Return on new capital after year 10', '%', 'p', [.10, .18, .25], 'After-tax profit at 12.5% on 250 of sales is 22, on about 135 of capital without goodwill: 17%', Q3),
        c('tax_rate', 'Tax rate', '%', 'p', .2927, 'German group rate. 2025 was 28.3%', AR(2025)+' p99'), c('dep_cogs', 'Share of depreciation in cost of sales', '%', 'p', .11, '1.8 of 17.6 in 2025', AR(2025)), c('dep_rnd', 'Share of depreciation in development', '%', 'p', .47, '8.1 of 17.6 in 2025', AR(2025)), c('am_cogs', 'Share of amortization in cost of sales', '%', 'p', 0, 'None'), c('am_ded', 'Share of amortization that saves tax', '%', 'p', 1, 'Mostly software'),
        c('sbc_cogs', 'Not used', '%', 'p', 0, 'No stock compensation'), c('sbc_rnd', 'Not used', '%', 'p', 0, 'No stock compensation'), c('sbc_dil', 'Not used', 'x', 'n2', 0, 'No stock compensation'),
        c('min_cash', 'Minimum cash before the model issues shares', '$m', 'm', 10, 'Unused lines of 12.9 come on top', AR(2025)+' p38'), c('nol0', 'Tax losses available at start', '$m', 'm', 0, 'German losses were 18.6 (corporate) and 27.7 (trade) at end 2025. Profit in 2026 has probably used them. If none were used they are worth about 6.7, or 0.2 a share', AR(2025)), c('nol_lim', 'Share of taxable income that losses can offset', '%', 'p', .7, 'German rule above EUR 1M: 70% to 2027. No losses are carried, so it matters only in the bear', JUDG),
        c('other_claims', 'Other claims and assets', '$m', 'm', -.3, 'Minority holders in India, at book value', Q3), c('book0', 'Order book, 30 September 2026', '$m', 'm', 100.5, 'As printed', Q3+' p4'),
        c('exit_metric', 'Exit multiple basis (1 = EBITDA, 2 = sales)', '#', 'i', 2, 'The rule is fitted on sales. EBITDA would count development put on the balance sheet as profit'), c('exit_eb5', 'Year-5 EV / EBITDA (not used)', 'x', 'x', 10, 'Basis is sales'), c('exit_eb10', 'Year-10 EV / EBITDA (not used)', 'x', 'x', 10, 'Basis is sales'),
        c('exit_s5', 'Year-5 EV / sales', 'x', 'n2', X5, 'What past companies with the same growth and margins sold for (shared/scripts/fair_multiple.py), development expensed, times 0.975 because vision companies sell for a little less than that today. The bear takes 0.8 of it. Basler\'s own year-end figures since 2017 ran from 1.2 to 7.3, middle 3.3 (ExitTest tab)', COMPS), c('exit_s10', 'Year-10 EV / sales', 'x', 'n2', X10, 'Same rule with FY36 growth and margins', COMPS),
        c('div_ps', 'Dividends per share (return only)', '$', 'n2', 0, 'The model keeps all cash in the company, because the engine leaves paid dividends out of the exit value. The policy is 30% of profit'), c('w_dcf', 'Weight: cash flow value', '%', 'p', .45, 'Equal weight with the exit, after the odds of a sale'), c('w_exit', 'Weight: year-5 exit value', '%', 'p', .45, 'As above'),
        c('w_cust', 'Odds that the company is sold', '%', 'p', .10, 'Judgment. 20 of the 43 companies in the sample left the list within five years. Basler cannot: the founder holds 53%. Among companies with one large holder, ISRA (2020) and Stemmer (2024) were sold and Renishaw (2021) was not. No sign of a sale here', SAMP),
        c('bu_x', 'Sale price at end FY28, EV / sales of that year', 'x', 'x', X5, 'Bear: the multiple of that case in 2031. Eight sales of vision and measuring companies: 1.0 (Perceptron), 2.1, 2.7, 4.2, 4.8, 5.9, 7.1 and 8.8. One deal at 1.0 is no reason for less. Base and bull: the same rule, the case\'s own 2031 multiple, with no premium. Before: 2.5 and 4.5', 'data/research.md section I ; https://www.ametek.com/newsroom/news/investor/2025/may/ametek-to-acquire-faro-technologies')]
    qin = [('cap', 'Most that can be shipped in the quarter', '$m', 'm', [71, 75, 77, 79, 82, 85, 90, 95, 100], 'Management: about 75 a quarter now, set by parts. A Sony plant stop limits October and November 2026. Parts are ordered about 50 weeks ahead, so relief is slow. Same in every case', C3+' ; '+Q3+' p8'),
           ('cv', 'Share of the open book and new orders that ships in the quarter', '%', 'p', [.45, .43, .46, .49, .52, .55, .57, .58, .58], '58% on average from 2024 to Q1 2026, 43% to 51% in Q2 and Q3 2026. Moves back as lead times fall from four months to two', DOS)]
    qin += [('ph_'+k, f'Not used: {lab} follows the quarterly sales row', '%', 'p', [1]+[.25]*8, 'The engine needs this line. This model replaces it', JUDG) for k, lab in REG]
    pick = lambda p: f'IF({{nrem}}=4,{{{p}1^}},IF({{nrem}}=3,{{{p}2^}},IF({{nrem}}=2,{{{p}3^}},{{{p}4^}})))'
    EV = {x['key']: x['start'] for x in json.loads((P/'reruns.json').read_text())['rows'] if x['key'].startswith('ev_')} if (P/'reruns.json').exists() else {}
    memo = ['Numbers for the memo (first column only), written by sensitivity.py', *[Row(f'z_{k}_{a}', f'Start range after the August 2027 orders, {w}, {b}, money of that day', '€', 'px', d='=0', d0=f'={v}', agg=None) for k, w in (('ev_win', 'good'), ('ev_lose', 'weak')) for a, b, v in zip(('lo', 'hi'), ('bottom', 'top'), EV.get(k, [0, 0]))]]
    rows = ['Orders, order book and sales by quarter, to the end of 2028', Row('ot', 'Orders: chip and electronics plants, data centres, warehouses (split is my estimate)', q='='+pick('ot'), agg='fsum'), Row('or', 'Orders: all other customers', q='='+pick('or'), agg='fsum'), Row('od', 'All orders (FY26 is Q4 only)', q='={ot}+{or}', agg='fsum', bold=True),
            Row('can', 'Cancelled orders', q='={bk<}*{cx^}', agg='fsum'), Row('qs', 'Sales: open book and new orders x share shipped, up to the cap', q='=MIN({q.cap},{q.cv}*({bk<}-{can}+{od}))', agg='fsum', bold=True), Row('bk', 'Order book at the end', q='={bk<}-{can}+{od}-{qs}', agg='last', aq=('SCALAR', 'book0')),
            'Sales by region. To 2028: quarterly sales x share. After: cameras x price']
    for k, lab in REG:
        mix = '(1-{mx_cn}-{mx_am}-{mx_em})' if k == 'oa' else '{mx_%s}' % k; g = 'cn' if k == 'cn' else 'ot'
        rows.append(Row(f'rev_{k}_d', f'{lab} (first column: Q4 26 only)', d=f'=IF({{isq}}=1,{{qs}}*{mix},{{rev_{k}_d<}}*(1+{{vg_{g}}})*(1+{{pg_{g}}}))', d0=f'={{qs}}*{mix}', ab='seg_'+k, agg=None))
    costs = [('vcn', 'Variable, China', 'cogs', 'cn', 'vc_cn', None), ('voa', 'Variable, other Asia', 'cogs', 'oa', 'vc_ot', None), ('vam', 'Variable, Americas', 'cogs', 'am', 'vc_ot', None), ('vem', 'Variable, Europe', 'cogs', 'em', 'vc_ot', None), ('mfc', 'Fixed cost of sales', 'cogs', None, None, 'mf'),
             ('smc', 'Sales and marketing', 'sga', None, None, 'sm'), ('gac', 'General administration', 'sga', None, None, 'ga'), ('rdc', 'Development', 'rnd', None, None, 'rd'), ('one', 'Restructuring', 'other', None, None, 'oneoff')]
    qs = sorted(H['Q'])[-4:]; TT = lambda k: sum(H['Q'][x][k] for x in qs)
    kw = EXTRA()
    return dict(ticker='BSL', name='Basler AG', cur='EUR', gaap='IFRS', ppy=4, stub=1, last_actual='2026-09-30', price=round(price, 2), price_date=date, price_src='StockAnalysis daily history (Xetra), shared/data/raw/px_BSL.json',
        inputs_note='The split of orders by customer type, the sales by region in 2026 and everything on cameras and prices after 2023 are my estimates.', fy_label=lambda d: f'FY{d:%y}', segments=REG, hist=H, sources=src,
        ppe_classes=[('dev', 'Capitalised development and software', 'declining'), ('tan', 'Plant and equipment', 'declining'), ('rou', 'Leased assets', 'declining')], debt=[('bank', 'Bank loans'), ('lease', 'Leases')],
        globals=[('open_ppe_dev', 'Opening capitalised development and software', '$m', 31.581, 'm', 'All intangibles of 39.581 less 8.0 of others. End 2025: 30.9 of development and 8.4 of others', Q3), ('open_ppe_tan', 'Opening plant and equipment', '$m', 10.032, 'm', 'Balance sheet 30 Sep 2026', Q3), ('open_ppe_rou', 'Opening leased assets', '$m', 22.083, 'm', 'Balance sheet 30 Sep 2026', Q3),
                 ('open_debt_bank', 'Opening bank loans', '$m', 37.226, 'm', '27.686 plus 9.540', Q3), ('open_debt_lease', 'Opening lease debt', '$m', 17.626, 'm', '14.804 plus 2.822', Q3)],
        scalars=scal, series=ser, qinputs=qin, driver_rows=rows+memo, costs=costs,
        shares=dict(basic=[('Shares issued', 31.5, '2026-09-30', Q2+' p15'), ('Less own shares', -.74247, '2026-06-30', Q2+' p15')], options=[], notes=['No options, warrants or convertible bonds found. Board pay in shares is tiny.', 'The board may issue up to 3.15m new shares and buy back up to 10%.']),
        case_story={'Bear': 'A repeat of 2021 to 2024. Orders fall 57% from the top quarter, customers use up stock, and sales fall by a third to 2028. Chinese makers cut prices and win abroad. Basler cuts staff again and pays 13 for it. Sales recover slowly to about 230 and the margin stays thin.',
            'Base': 'The order book carries 2027. Then orders fall below sales and 2028 is a down year: sales 16% lower, halfway between the last two cycles. After that Basler grows a little faster than the market until FY31 and holds the world share of 2025, at a margin close to its own goal.',
            'Bull': 'Like 2017: orders cool for a few quarters, but yearly sales never fall. Plants for chips and AI hardware keep adding cameras, Basler takes share outside China and reaches 5.6% of the world market in FY31. The margin settles near 17%, under that of 2026.'},
        val_note='Cash flow value and year-5 exit at 45% each, a sale of the company at 10%.', verdict='Start buying', custom_note='Sale of the company at end FY28: multiple of that year\'s sales plus cash less debt, discounted to today', custom_value=sale,
        peers=PEER, comp_gp=round(TT('rev')-TT('cogs'), 1), comp_ebitda=round(TT('ebit_rep')+TT('da'), 1), comp_src='Reported last four quarters', **kw)
