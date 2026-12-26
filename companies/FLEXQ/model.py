"""FlexQube AB (Stockholm First North: FLEXQ) model configuration. Swedish kronor, Swedish K3 accounts. Calendar years; the last report is Q3 2026. See data/spot_check.md for every input and the time it was set.
The large customer is built in sites, in US$, and turned into kronor once, at FX (European Central Bank). data/processed/solved.json holds what follows from the inputs by rule (sale multiples, price path, extra shares, long-run margin): sensitivity.py --solve writes it, and checks in the workbook test it."""
import csv, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'shared/scripts'))
from modelkit import Row, CASES, L
import market
from fair_multiple import peers as peer_ratio
HERE = Path(__file__).parent; P = HERE/'data/processed'
FX = round(1/market.usd('SEK'), 6)      # kronor for one US dollar
JUDG = 'Judgment'
rd = lambda f: list(csv.DictReader(open(P/f)))
M_ = 'https://storage.mfn.se/'
Q3 = M_+'8a5e1204-7a3c-4f1e-9c72-ee140aba77ba/q3-2026-report-eng.pdf'
Q2 = M_+'446ab9f5-8198-402e-8f4a-b0fc23d76d4a/q2-2026-report-eng.pdf'
AR = M_+'a/flexqube/65c7e7ce-fcc1-49ba-b7f7-ef4a47309775/arsredovisning_2025.pdf'
APR = M_+'420f4bec-e594-43f0-8da9-4e4a43bb02de/flexqube-receives-additional-orders-worth-approximately-usd-2-5-million.pdf'
DEC = M_+'e6b999ac-b353-49b0-be45-072ce512d9da/flexqube-receives-orders-worth-4-musd-ahead-of-next-project-phase-with-a-potential-value-of-approximately-30-musd.pdf'
JUL = M_+'2dddfa45-56a1-45d1-b614-e8b18f2d0ebe/flexqube-receives-follow-up-order-worth-approximately-usd-1-1-million-in-the-united-states.pdf'
PROS = 'https://mb.cision.com/Public/14828/3831924/9f06600207d389b1.pdf'
SC_ = 'data/spot_check.md'
C3 = ('B', 'C', 'D')
NQ = ['Q4 2023', 'Q1 2024', 'Q2 2024', 'Q3 2024', 'Q4 2024', 'Q1 2025', 'Q2 2025', 'Q3 2025', 'Q4 2025', 'Q1 2026', 'Q2 2026', 'Q3 2026']
END = {'1': '03-31', '2': '06-30', '3': '09-30', '4': '12-31'}
qe = lambda q: f'{q[3:]}-{END[q[1]]}'
NE = [qe(q) for q in NQ]
# customer advances are printed on their own line only in the quarterly tables of the 2026 reports; before that they sat inside accounts payable (SEK thousand, Q2 2026 report, balance sheet by quarter)
ADV = {'Q1 2024': 4.621, 'Q2 2024': 5.289, 'Q3 2024': 10.589, 'Q4 2024': 5.050, 'Q1 2025': 2.483, 'Q2 2025': 6.568, 'Q3 2025': 7.128, 'Q4 2025': 14.887}
# my split of sales: large customer, equipment and service. Not reported.
LARGE = {'Q3 2025': (1., 0), 'Q4 2025': (12., 0), 'Q1 2026': (30., 0), 'Q2 2026': (22., 0), 'Q3 2026': (158., 6.)}
WTD = {'Q4 2023': 13.4, 'Q1 2024': 13.404, 'Q2 2024': 13.404, 'Q3 2024': 13.404, 'Q4 2024': 13.404, 'Q1 2025': 13.404, 'Q2 2025': 13.404, 'Q3 2025': 13.404, 'Q4 2025': 16.8, 'Q1 2026': 17.22, 'Q2 2026': 17.22, 'Q3 2026': 17.22}      # my estimate from issue dates
WTDA = {2021: 7.5, 2022: 8.233, 2023: 9.6, 2024: 13.404, 2025: 14.25}
SH0 = 17.220360
TARGET = {'Bear': 1.5, 'Base': 1.3, 'Bull': 1.2}
SOLVED = dict(s5=[.8, 2.2, 2.9], s10=[.8, 2.1, 2.7], tm=[.03, .09, .14], px={n: [1.0]*11 for n in CASES}, new={n: [1.0]*11 for n in CASES}, xsh=[1., 1., 1.])
if (P/'solved.json').exists(): SOLVED = json.loads((P/'solved.json').read_text())

# ------------------------------------------------------------------ history
def accounts():
    D = {}
    for r in rd('accounts.csv'): D.setdefault(r['period'], {})[r['line'].replace('. ', ', ')] = float(r['value_sek'])/(1 if 'per share' in r['line'] else 1e6)
    return D
def one(d, adv, large):
    """One period of reported lines to the model's lines. Totals are the reported ones; a line the source file lacks falls into the residual named next to it."""
    i = lambda k: d.get('income: '+k, 0.); c = lambda *k: sum(d.get('cash flow: '+x, 0.) for x in k); b = lambda k: d.get('balance: '+k, 0.); da = -i('Depreciation of fixed assets')-i('Write-downs of fixed assets')
    h = dict(rev=i('Net sales'), cogs=-i('Goods for resale'), rnd=0., sga=-i('Other external costs')-i('Personnel costs')+da, other_opex=-i('Other operating expenses')-i('Other operating income')-i('Capitalised work on own account'), ebit_rep=i('Operating income (EBIT)'),
             int_exp=-i('Interest expenses and similar charges'), int_inc=i('Interest income and similar credits'), tax=-i('Income taxes'), ni_rep=i('Income for the period'), da=da, sbc=0.)
    h['other_opex'] = round(h['rev']-h['cogs']-h['sga']-h['ebit_rep'], 6)       # equals the three lines above to 0.002; rounding sits here
    cap = -c('Acquisition of intangible fixed assets', 'Acquisition of tangible fixed assets'); inv, fin = c('Cash flow from investing activities'), c('Cash flow from financing activities')
    iss = c('New share issue', 'New issues of shares', 'Issuing expenses', 'Warrant program', 'Warrants'); s, z = c('Cash at start of period'), c('Cash at end of period')
    h.update(cfo=c('Cash flow from operating activities'), capex=cap, acq=0., cfi_oth=round(inv+cap, 6), equity_iss=iss, cff_oth=round(fin-iss, 6), dcash_rep=z-s); h['fx'] = round(z-s-h['cfo']-inv-fin, 6)
    debt = b('Liabilities to credit institutions')+b('Other non-current liabilities')+b('Overdraft facility')+b('Liabilities to credit institutions (short-term)'); assets = b('TOTAL ASSETS') or b('Total assets')
    h.update(cash=b('Cash and cash equivalents'), ar=b('Accounts receivable')+b('Other receivables'), inv=b('Inventories'), oca=b('Prepaid expenses and accrued income')+b('Subscribed but not paid-up capital'), ppe=b('Total tangible fixed assets'), intang=b('Total intangible fixed assets'), goodwill=0., assets_rep=assets, debt=debt, oncl=0., equity=b('Total equity'))
    h['onca'] = round(assets-sum(h[k] for k in 'cash ar inv oca ppe intang'.split()), 6)          # the 10.0 pledged at the bank since Q4 2025
    own = 'Advances from customers' in ' '.join(d); cl = b('Advances from customers') if own else adv; h.update(cl=cl, ap=b('Accounts payable')+b('Accrued expenses and deferred income')-(0 if own else adv))
    h['ocl'] = round(assets-h['ap']-h['cl']-debt-h['equity'], 6); h.update(seg_lh=large[0], seg_lv=large[1], seg_oc=round(h['rev']-sum(large), 6), k_mat=h['cogs']/h['rev']); return h
def history():
    D = accounts(); H = {'A': {}, 'Q': {}}; O = {r['quarter']: r for r in rd('quarterly.csv')}
    for q in NQ[3:]:
        h = one(D[q], ADV.get(q, 0.), LARGE.get(q, (0., 0.))); h['shares_wtd'] = WTD[q]; h['k_ord'] = float(O[q]['orders_tsek'])/1000; h['k_big'] = float(O[q]['orders_large_customer_tsek_inference'] or 0)/1000; H['Q'][qe(q)] = h
    for y in range(2021, 2026):
        h = one(D[f'FY {y}'], ADV.get(f'Q4 {y}', 0.), (13., 0.) if y == 2025 else (0., 0.)); h['shares_wtd'] = WTDA[y]
        if y == 2025: iss = sum(H['Q'][qe(f'Q{k} 2025')]['equity_iss'] for k in (1, 2, 3, 4)); h['cff_oth'] = round(h['cff_oth']+h['equity_iss']-iss, 6); h['equity_iss'] = iss      # the yearly table in accounts.csv lacks the share premium line; the four quarters have it
        if y >= 2024: h['k_ord'] = sum(float(O[f'Q{k} {y}']['orders_tsek'])/1000 for k in (1, 2, 3, 4)); h['k_big'] = sum(float(O[f'Q{k} {y}']['orders_large_customer_tsek_inference'] or 0)/1000 for k in (1, 2, 3, 4))
        H['A'][f'{y}-12-31'] = h
    src = [(r['line'], r['period'], r['period_end'], round(float(r['value_sek']), 2), 'page '+r['page'], 'data/processed/accounts.csv', r['source_url'], '2026-12-26') for r in rd('accounts.csv')]
    F_ = rd('facts.csv'); k = list(F_[0]); src += [(r[k[1]], 'fact', r[k[4]], f'{r[k[2]]} {r[k[3]]}', r[k[7]] if len(k) > 7 else '', r[k[0]], r[k[6]], '2026-12-26') for r in F_]
    return H, src, D

# ------------------------------------------------------------------ helpers for extra tabs
def sc(m, n, k): return f'{n}!$D${m.sr[k]}'
def widths(ws, a, rest, *last):
    ws.column_dimensions['A'].width = a
    for j in range(2, 16): ws.column_dimensions[L(j)].width = rest
    for c, w in last: ws.column_dimensions[c].width = w
def notes(m, ws, r, ts):
    for i, t in enumerate(ts): m.put(ws, r+i, 1, t, italic=True)
    return r+len(ts)
def table(m, ws, r, rows, c0=1):
    """rows: (label, value, format, note). Blue = typed input."""
    for i, (a, v, f, w) in enumerate(rows): m.put(ws, r+i, c0, a); m.put(ws, r+i, c0+1, v, f, None if isinstance(v, str) else '0000FF'); m.put(ws, r+i, c0+2, w)
    return r+len(rows)
LATE = []
def late(f): return lambda m, ws: LATE.append((f, ws))      # tabs that need Valuation or BuyZone first
def by_quarter(m):
    """The large customer's deliveries by quarter, and bills, stock, payables and advances by quarter, on their own rules in each case. The engine alone would use one yearly pattern for all cases and let every balance glide with twelve-month sales."""
    for n in CASES:
        ws = m.sheets[n]; p = m.pos; S = lambda k: f'$D${m.sr[k]}'; C = lambda i: L(m.col['fq', i] if i >= 0 else m.col['aq', m.ppy+i]); Y = lambda i: L(m.col['fy', m.qfy[i]])
        lh = lambda i: f"{C(i)}{p['rev_lh']}" if i < m.nq else f"{L(m.col['fy',3])}{p['rev_lh_d']}/4"
        for i in range(m.nq):
            c = C(i); f = Y(i); w = lambda k, v: setattr(ws[f'{c}{p[k]}'], 'value', v)
            if m.qfy[i]: w('rev_lh', f"={f}{p['rev_lh_d']}*{f}{p['lq%d' % ((i-m.stub)%4+1)]}")
            oth = f"SUM({C(i-3)}{p['rev_oc']}:{c}{p['rev_oc']})"
            w('ar', f"={S('w_ao')}*{c}{p['rev_oc']}+{S('w_al')}*({c}{p['rev_lh']}+{c}{p['rev_lv']})")
            w('inv', f"={S('w_io')}*{oth}+{S('w_il')}*({lh(i+1)}+{lh(i+2)})")
            w('ap', f"={S('w_po')}*{oth}+{S('w_pl')}*({lh(i)}+{lh(i+1)})")
            w('cl', f"={S('w_ad')}*({lh(i+1)}+{lh(i+2)})")
            for k in ('ar', 'inv', 'ap', 'cl'): w(k+'_p', f"={c}{p[k]}/{c}{p['ttm']}")
def fund(m):
    """New money. Shares sold because cash falls under the least amount (raise_x, engine) fetch the price path. Shares added only to match the record (xsh) fetch px_new, the lower of the path and the worth in the case."""
    for n in CASES:
        ws = m.sheets[n]; p = m.pos; G = m.G['price']
        for y in range(3, 11):
            c = L(m.col['fy', y]); r = lambda x: f'{c}{p[x]}'
            ws[r('eq_raise')].value = f"={r('xsh')}*{G}*{r('px_new')}"
            ws[r('sh')].value += f"+{r('xsh')}*(1-{G}*{r('px_new')}/{r('px')})"
def first(f):
    def g(m, ws):
        m.X = {}; LATE.clear(); zone = m.buyzone; by_quarter(m); fund(m)
        def after():
            zone()
            for fn, w in LATE: fn(m, w)
            for n in CASES:
                for k in m.c['xkeys']:
                    if k in m.X: m.put(m.sheets[n], m.pos['z_'+k], m.col['fy', 0], '='+m.X[k], 'n2')
        m.buyzone = after; f(m, ws)
    return g
low = str.lower

def sites(m, ws):
    X = m.X; m.title('Sites', 'The large customer, site by site', 'The company sells one site in two halves. Prices come from what it has said about the first two sites and the next phase. How many sites follow is my judgment.')
    m.head(ws, 4, ['What a site is worth', 'Value', 'Where it comes from'])
    table(m, ws, 5, [('First phase at two sites, all orders, US$ m', 19.5, 'n1', 'Reported 14 April 2026: '+APR), ('That is this share of what is planned at the two sites', .5, 'p', 'Reported, "approximately 50 percent of the planned implementation at the two facilities": second-quarter report of 2026, page 7: '+Q2), ('First half of one site, US$ m', '=B5/2', 'n2', 'Follows'), ('Next phase, US$ m: second half at two sites and first phase at a new one', 30, 'n1', 'Reported 12 December 2026, "approximately": '+DEC), ('Second half of one site, US$ m', '=(B8-B7)/2', 'n2', 'Follows, if the new site starts at the size of the first two'), ('A full site, US$ m', '=B7+B9', 'n1', 'Follows'), ('Signed of the next phase, US$ m', 4, 'n1', 'Reported 12 December 2026: parts with long lead times'), ('Not signed, US$ m', '=B8-B11', 'n1', '"Could be confirmed" in the first quarter of 2027, "subject to the outcome of commercial negotiations"')])
    m.checks.append(('Sites: prices of a first and a second half in the inputs match the releases', '=AND('+','.join(f"ABS({m.ref(n,'p_first','fy',1)}-Sites!$B$7)<0.06,ABS({m.ref(n,'p_second','fy',1)}-Sites!$B$9)<0.06" for n in CASES)+')'))
    r = 14
    for n in CASES:
        m.head(ws, r, [f'{n} case', 'Q4 2026', *m.fyl[1:]]); R = lambda k, y: m.ref(n, k, 'fy', y); q = r
        T = [('First halves delivered', lambda y, c: R('first', y), 'n2'), ('Second halves delivered', lambda y, c: R('second', y), 'n2'), ('Halves in use at the end of the year', lambda y, c: R('halves', y), 'n1'), ('Sites with at least a first half (2 today)', lambda y, c: f'2+SUM($C{q+1}:{c}{q+1})' if y else '2+0', 'n1'),
             ('Halves delivered, their extra parts and other projects, US$ m', lambda y, c: R('lh_usd', y), 'n1'), ('Service, US$ m', lambda y, c: R('lv_usd', y), 'n1'), ('Large customer, SEK m', lambda y, c: f"{R('rev_lh_d',y)}+{R('rev_lv_d',y)}", 'm'), ('Everyone else, SEK m', lambda y, c: R('rev_oc_d', y), 'm'), ('Large customer, share of sales', lambda y, c: f'{c}{q+7}/({c}{q+7}+{c}{q+8})', 'p')]
        for i, (lab, f, fmt) in enumerate(T): m.put(ws, q+1+i, 1, lab); [m.put(ws, q+1+i, 2+y, '='+f(y, L(2+y)), fmt) for y in range(11)]
        k = low(n); X.update({f'site_{k}': f'Sites!$G${q+4}', f'lg27_{k}': f'Sites!$C${q+7}', f'lg31_{k}': f'Sites!$G${q+7}', f'lg5_{k}': f'SUM(Sites!$C${q+7}:$G${q+7})', f'eq5_{k}': f'SUM(Sites!$C${q+5}:$G${q+5})*'+sc(m, n, 'usd'), f'hv5_{k}': '('+'+'.join(f"{R('first',y)}*{R('p_first',y)}+{R('second',y)}*{R('p_second',y)}" for y in range(1, 6))+')*'+sc(m, n, 'usd'), f'ot31_{k}': f'Sites!$G${q+8}', f'sv27_{k}': m.ref(n, 'rev_lv_d', 'fy', 1), f'shl31_{k}': f'Sites!$G${q+9}'})
        m.checks.append((f'Sites: {n} never delivers more second halves than first halves', '=AND('+','.join(f'2+SUM(Sites!$C{q+1}:{L(2+y)}{q+1})>=SUM(Sites!$C{q+2}:{L(2+y)}{q+2})-0.001' for y in range(1, 11))+')')); r = q+11
    m.head(ws, r, ['Signed orders against my deliveries, SEK m', *CASES, 'Note']); q = r
    T = [('Order book at 30 September 2026', lambda n: '109', 'My sum: orders less sales since 2023. The company said over 210 at the end of April 2026'), ('Orders announced since, all customers', lambda n: '54', 'My sum of four releases: 41 from this customer, about 13 from two others'), ('Signed work in all', lambda n: '{c}%d+{c}%d' % (q+1, q+2), 'Follows'), ('My sales, Q4 2026 and all of 2027', lambda n: f"{m.ref(n,'rev','fq',0)}+{m.ref(n,'rev','fy',1)}", 'Model'), ('Share of it that is signed', lambda n: '{c}%d/{c}%d' % (q+3, q+4), 'Follows. The rest must still be won')]
    for i, (lab, f, w) in enumerate(T): m.put(ws, q+1+i, 1, lab); [m.put(ws, q+1+i, 2+j, '='+f(n).format(c=L(2+j)), 'p' if i == 4 else 'm') for j, n in enumerate(CASES)]; m.put(ws, q+1+i, 5, w)
    X.update({f'sgn_{low(n)}': f'Sites!${c}${q+5}' for n, c in zip(CASES, C3)}); r = q+8
    m.head(ws, r, ['Against the company\'s own size for this customer, SEK m, 2027 to 2031', *CASES, 'Note'])
    for i, (lab, k, w) in enumerate((('Halves of sites only', 'hv5', 'Tugger trains, the solution "verified to date"'), ('All equipment', 'eq5', 'With extra parts and other projects'), ('With service', 'lg5', 'Second-quarter report, page 8: "If the solutions verified to date are implemented further ... several hundred million Swedish kronor. With a broader rollout ... the potential is higher." The next phase alone is about 315'))): m.put(ws, r+1+i, 1, lab); [m.put(ws, r+1+i, 2+j, '='+X[f'{k}_{low(n)}'], 'm') for j, n in enumerate(CASES)]; m.put(ws, r+1+i, 5, w)
    m.checks.append(('Sites: base sells this customer no more than 900 of equipment in 2027 to 2031, the top of "several hundred million"', f"={X['eq5_base']}<=900")); r += 5
    m.head(ws, r, ['Large-customer orders', 'US$ m', 'What', 'Source']); D = [d for d in rd('orders.csv') if d['customer'] == 'large']
    for i, d in enumerate(D): m.put(ws, r+1+i, 1, d['date']); m.put(ws, r+1+i, 2, float(d['usd_million']) if d['usd_million'] else None, 'n2', '0000FF'); m.put(ws, r+1+i, 3, d['what']+(f" (SEK {d['sek_million_as_stated']}M)" if d['sek_million_as_stated'] else '')); m.put(ws, r+1+i, 4, d['source_url'])
    r += 2+len(D); m.head(ws, r, ['My split of sales, SEK m (the company does not give it)', *[q_[:2]+q_[-2:] for q_ in LARGE]])
    for i, (lab, k) in enumerate((('Large customer: equipment', 'seg_lh'), ('Large customer: service and parts', 'seg_lv'), ('Everyone else', 'seg_oc'))): m.put(ws, r+1+i, 1, lab); [m.put(ws, r+1+i, 2+j, '='+m.h('Q', k, qe(q_)), 'm') for j, q_ in enumerate(LARGE)]
    X.update(lgltm=f'SUM(Sites!$C${r+1}:$F${r+2})', otltm=f'SUM(Sites!$C${r+3}:$F${r+3})'); m.put(ws, r+4, 1, 'Third quarter by product, reported: robots 127.0, carts and tugger trains 62.2, service 7.9, and 8.7 that the report does not explain. No earlier quarter has such a split.', italic=True); widths(ws, 66, 11)

def cash_q(m, ws):
    X = m.X; m.title('CashByQuarter', 'Cash by quarter, SEK m', 'The company said on 6 August that cash would be tight in the third quarter and early in the fourth, and that this should turn during the fourth. Bills, stock, payables and advances follow each quarter\'s work. New shares are sold when cash would fall under the least amount.')
    r = 3; aq = m.ppy-1
    for n in CASES:
        r += 1; m.head(ws, r, [f'{n} case', 'Q3 26 A', *[m.ql(d) for d in m.fq]]); R = lambda k, i: m.ref(n, k, 'fq', i) if i >= 0 else m.ref(n, k, 'aq', aq); q = r; S = lambda k: sc(m, n, k)
        T = [('Sales', lambda i: R('rev', i), 0), ('   of which the large customer', lambda i: f"{R('rev_lh',i)}+{R('rev_lv',i)}", 0), ('Operating result', lambda i: R('ebit', i), 0), ('Bills owed to FlexQube', lambda i: R('ar', i), 0), ('Stock', lambda i: R('inv', i), 0), ('Payables and accrued costs', lambda i: R('ap', i), 0), ('Advances from customers', lambda i: R('cl', i), 0), ('Overdraft in use (limit 30 today)', lambda i: R('debt_od', i), 0), ('Cost of early payment of bills', lambda i: R('c_epd', i), 1), ('Cash from operations', lambda i: R('cfo', i), 0), ('Cash at the end of the quarter', lambda i: R('cash', i), 0), ('New shares sold to keep the least cash, SEK m', lambda i: R('raise_x', i), 1), ('   price of those shares, SEK', lambda i: R('px', i), 1), ('   shares, million', lambda i: f"{R('raise_x',i)}/{R('px',i)}", 1), ('Cash if a third of the large customer\'s bills of the quarter before were still unpaid', lambda i: f"{R('cash',i)}-{S('w_al')}*({R('rev_lh',i-1) if i else m.ref(n,'rev_lh','aq',aq)}+{R('rev_lv',i-1) if i else m.ref(n,'rev_lv','aq',aq)})/3", 1), ('Cash if the bank ended the overdraft', lambda i: f"{R('cash',i)}-{R('debt_od',i)}+10*{R('debt_od',i)}/30", 0)]
        for j, (lab, f, fo) in enumerate(T): m.put(ws, q+1+j, 1, lab, bold=j in (0, 10)); [m.put(ws, q+1+j, 3+i, '='+f(i), 'px' if j in (12, 13) else 'm', bold=j in (0, 10)) for i in range(-1, m.nq) if i >= 0 or not fo]
        r = q+len(T)+1; k = low(n); a, b = 'C', L(2+m.nq); X.update({f'cmin_{k}': f'MIN(CashByQuarter!${a}${q+11}:${b}${q+11})', f'cnod_{k}': f'MIN(CashByQuarter!${a}${q+16}:${b}${q+16})', f'clate_{k}': f'CashByQuarter!$C${q+15}', f'rq_{k}': f'SUM(CashByQuarter!${a}${q+12}:${b}${q+12})', f'c4_{k}': f'CashByQuarter!$C${q+11}', f'q4_{k}': f'CashByQuarter!$C${q+1}', f'ep_{k}': f'SUM(CashByQuarter!$D${q+9}:$G${q+9})', f'cpk_{k}': f"MIN(CashByQuarter!$D${q+11}:$G${q+11})"})
        m.checks.append((f'CashByQuarter: {n}, the quarters of FY27 add up to the large customer\'s year', f"=ABS(SUM(CashByQuarter!$D${q+2}:$G${q+2})-{m.ref(n,'rev_lh_d','fy',1)}-{m.ref(n,'rev_lv_d','fy',1)})<0.01"))
    r += 1; m.head(ws, r, ['How the balances were set', 'Q4 25', 'Q1 26', 'Q2 26', 'Q3 26', 'Reading']); q = r; E4 = ['2025-12-31', '2026-03-31', '2026-06-30', '2026-09-30']; H = lambda k, e: m.h('Q', k, e)
    T = [('Bills and other claims', lambda e: H('ar', e), 'm', ''), ('Advances', lambda e: H('cl', e), 'm', 'In June bills rose "primarily from customer advances invoiced but not recognized as revenue" (second-quarter report, page 12). My guess is about 60 billed and not yet paid. How much: MISSING'), ('Bills less advances', lambda e: f"{H('ar',e)}-{H('cl',e)}", 'm', 'What customers really owed, net'), ('Stock', lambda e: H('inv', e), 'm', '36 to 42 before the project, about 30% of other customers\' yearly sales'), ('Payables and accrued costs', lambda e: H('ap', e), 'm', '26 before the project'), ('All of it, net, share of twelve-month sales', lambda e: f"({H('ar',e)}+{H('inv',e)}+{H('oca',e)}-{H('ap',e)}-{H('cl',e)}-{H('ocl',e)})/{m.ref('Base','ttm','aq',aq)}" if e == E4[-1] else None, 'p', 'I use 18% to 25% of sales from 2029')]
    for i, (lab, f, fmt, w) in enumerate(T): m.put(ws, q+1+i, 1, lab); [m.put(ws, q+1+i, 2+j, '='+f(e), fmt) for j, e in enumerate(E4) if f(e)]; m.put(ws, q+1+i, 6, w)
    X['wcnow'] = f'CashByQuarter!$E${q+6}'
    notes(m, ws, q+9, ['The overdraft of 30 is fully used, and 10.0 of cash is pledged for it. The limit was 40.0 at the end of 2024, with 32.7 used (annual report 2025, note 20). A loan of 10 was added in the second quarter of 2026. The last line in each case takes the overdraft away and frees the pledged cash.', 'Interest cost was 4.0 in the third quarter against about 1.0 before, "primarily attributable to financing arrangements that enable earlier settlement". I read about 3.0 as the price of selling 164 of bills early: 1.8%. It is booked here as an operating cost.']); widths(ws, 54, 10.5)

def fx_tab(m, ws):
    X = m.X; m.title('FXandTariffs', 'The dollar and the tariffs', 'Most sales are in dollars and the accounts are in kronor. The kronor weakened all through 2026.'); m.head(ws, 4, ['Quarter', 'SEK for a US$, average', 'Sales, SEK m', 'Sales, US$ m at that rate', 'Source'])
    D = rd('fx_quarters.csv')
    for i, d in enumerate(D): r = 5+i; m.put(ws, r, 1, d['quarter']); m.put(ws, r, 2, float(d['sek_per_usd_average']), 'n2', '0000FF'); m.put(ws, r, 3, '='+m.h('Q', 'rev', qe(d['quarter'])), 'm') if d['quarter'] in NQ[3:] else None; m.put(ws, r, 4, f'=C{r}/B{r}', 'n1') if d['quarter'] in NQ[3:] else None; m.put(ws, r, 5, d['source'])
    z = 4+len(D); r = z+2; m.put(ws, r, 1, 'Rate used in the model, 24 December 2026'); m.put(ws, r, 2, '='+sc(m, 'Base', 'usd'), 'n3'); m.put(ws, r+1, 1, 'Average of the last four reported quarters, weighted by sales', bold=True); m.put(ws, r+1, 2, f'=SUM(C{z-4}:C{z-1})/SUM(D{z-4}:D{z-1})', 'n2', bold=True); m.put(ws, r+2, 1, 'Lift to dollar sales from today\'s rate'); m.put(ws, r+2, 2, f'=B{r}/B{r+1}-1', 'p'); X.update(fxavg=f'FXandTariffs!$B${r+1}', fxlift=f'FXandTariffs!$B${r+2}')
    m.fx_ws = ws; m.fx_r = r+5
    r = r+12; m.head(ws, r, ['Tariffs: what is known', 'Date', '', '', 'Source'])
    for i, (a, b, c) in enumerate((('Emergency tariffs ended by the Supreme Court. FlexQube booked refunds of 2.4 in the third quarter and 2.9 in nine months', 'February 2026', Q3), ('A 10% stopgap ended. Duties of 10% to 12.5% under another law largely replaced it (search extract, not opened)', 'July 2026', 'data/research.md, part G'), ('Metal tariffs: EU goods pay at least 15% in total on listed items. The lower rates end', '31 December 2027', 'https://taxnews.ey.com/news/2026-1175-us-issues-proclamation-further-adjusting-section-232-tariff-regimes-for-aluminum-steel-and-copper-expanded-reduced-rates-for-certain-equipment'), ('Whether carts and robots are on that list: MISSING. I found no text that names them', '', 'data/research.md'), ('Carts for North America are put together in South Carolina. Tugger trains and robot parts come from Europe', '', 'data/research.md, part G'))): m.put(ws, r+1+i, 1, a); m.put(ws, r+1+i, 2, b); m.put(ws, r+1+i, 5, c)
    notes(m, ws, r+7, ['Test: another 10% on the parts that come from Europe. I take those as about 40% of materials (my guess), so it costs about 2 points of sales in every case if FlexQube cannot pass it on.']); widths(ws, 72, 14, ('E', 90))

FORM = 'MIN(12,1.55*EXP(2.4*(MIN(.6,MAX(-.2,{c}{a}))+2*MIN(.6,MAX(-.2,{c}{b})))/3+1.5*(MIN(.7,MAX(.2,{c}{g}))-.2)+1.75*MIN(.3,MAX(0,{c}{o}))))'      # shared/scripts/fair_multiple.py, without the industry ratio
KIND = [(r['name'], *[float(r[k]) for k in ('EV/sales', 'growth this year', 'growth next year', 'gross margin', 'operating margin')], r['source'], r['note']) for r in rd('industry_peers.csv')]
KR = 34+len(KIND)
RATIO = peer_ratio(str(P/'industry_peers.csv'))[0]
def exit_tab(m, ws):
    X = m.X; m.exit_ws = ws; m.title('ExitCheck', 'What the company sells for in FY31 and FY36, and why', 'One formula for every company in this project (shared/scripts/fair_multiple.py), fitted on 1,864 past prices of US companies with sales over $20M. FlexQube reports materials only, so freight, installation and factory staff are added to its product cost first.')
    for y0, q in ((5, 4), (10, 16)):
        R = lambda n, k, y=y0: m.ref(n, k, 'fy', y); m.head(ws, q, [f'FY{26+y0}', *CASES, 'How'])
        nx = (lambda n: f"{R(n,'rev',6)}/{R(n,'rev',5)}-1") if y0 == 5 else (lambda n: f"{R(n,'rev',10)}/{R(n,'rev',9)}-1")
        rows = [('Sales growth of the year', lambda n, c: f"{R(n,'rev')}/{R(n,'rev',y0-1)}-1", 'p1', 'Model'), ('Sales growth of the next year', lambda n, c: nx(n), 'p1', 'Model' if y0 == 5 else 'The model stops here, so the same growth again'), ('Gross margin, full cost', lambda n, c: f"{R(n,'gp')}/{R(n,'rev')}", 'p1', 'Model: after materials, freight, installation, factory and site staff'), ('Operating margin, all development as cost', lambda n, c: f"({R(n,'ebit')}+{R(n,'amort')})/{R(n,'rev')}", 'p1', 'Model. The write-off of old development is added back, as US rules would show neither'),
                ('The formula with the industry ratio, times sales', lambda n, c: ('.5*' if n == 'Bear' else '')+'MIN(12,'+FORM.format(c=c, a=q+1, b=q+2, g=q+3, o=q+4)+f'*$H${KR+1})', 'x', 'Base and bull: the middle. Bear: half of it, the rule for a small company that lost money in its last full year'), ('Used', lambda n, c: sc(m, n, f'exit_s{y0}'), 'x', 'solved.json, rounded')]
        for i, (lab, f, fmt, w) in enumerate(rows): m.put(ws, q+1+i, 1, lab, bold=i > 3); [m.put(ws, q+1+i, 2+j, '='+f(n, L(2+j)), fmt, bold=i > 3) for j, n in enumerate(CASES)]; m.put(ws, q+1+i, 5, w)
        m.checks.append((f'ExitCheck: the FY{26+y0} multiples are those of the formula in every case', '=AND('+','.join(f'ABS(ExitCheck!{c}{q+5}-ExitCheck!{c}{q+6})<0.02' for c in C3)+')'))
        if y0 == 5: X.update({f'{k}_{low(n)}': f'ExitCheck!${c}${q+i}' for k, i in (('gr5', 1), ('gr6', 2), ('gm', 3), ('om', 4), ('x5', 6)) for n, c in zip(CASES, C3)})
    m.head(ws, 26, ['Price path and new shares', *CASES, 'Rule'])
    for i, (lab, f, fmt, w) in enumerate((('Price path in FY31, SEK', lambda n: f"{m.G['price']}*{m.ref(n,'px_index','fy',5)}", 'px', 'Must equal the case\'s own FY31 price'), ('The case\'s own FY31 price, SEK', lambda n: m.val(n, 'p5'), 'px', 'Engine'), ('Extra shares in FY30 fetch, SEK', lambda n: f"{m.G['price']}*{m.ref(n,'px_new','fy',4)}", 'px', 'The lower of the two lines below'), ('   the path that year', lambda n: f"{m.G['price']}*{m.ref(n,'px_index','fy',4)}", 'px', ''), ('   what the case says a share is worth that year', lambda n: f"{m.val(n,'val')}*(1+{sc(m,n,'wacc')})^(({n}!{L(m.col['fy',4])}$5-{m.G['valdate']})/365.25)", 'px', ''))): m.put(ws, 27+i, 1, lab); [m.put(ws, 27+i, 2+j, '='+f(n), fmt) for j, n in enumerate(CASES)]; m.put(ws, 27+i, 5, w)
    m.checks += [('ExitCheck: the price path ends at each case\'s own FY31 price', '=AND('+','.join(f'ABS(ExitCheck!{c}27/ExitCheck!{c}28-1)<0.01' for c in C3)+')'), ('ExitCheck: extra shares fetch the lower of the path and the worth in the case', '=AND('+','.join(f'ABS(ExitCheck!{c}29/MIN(ExitCheck!{c}30,ExitCheck!{c}31)-1)<0.01' for c in C3)+')')]
    r = 33; m.head(ws, r, ['Industry ratio: robots and machines for warehouses', 'EV / sales', 'Growth this year', 'Growth next year', 'Gross margin', 'Operating margin', 'The formula', 'Its multiple over the formula', 'Note', 'Source, 26 December 2026'])
    for i, (n, *v, s, nt) in enumerate(KIND): k = r+1+i; m.put(ws, k, 1, n); m.put(ws, k, 2, v[0], 'x', '0000FF'); [m.put(ws, k, 3+j, x, 'p', '0000FF') for j, x in enumerate(v[1:])]; m.put(ws, k, 7, '='+FORM.format(c='', a=f'C{k}', b=f'D{k}', g=f'E{k}', o=f'F{k}'), 'x'); m.put(ws, k, 8, f'=B{k}/G{k}', 'n2'); m.put(ws, k, 9, nt); m.put(ws, k, 10, s)
    m.put(ws, KR, 1, 'Middle', bold=True); m.put(ws, KR, 2, f'=MEDIAN(B{r+1}:B{KR-1})', 'x', bold=True); m.put(ws, KR, 8, f'=MEDIAN(H{r+1}:H{KR-1})', 'n2', bold=True); m.put(ws, KR+1, 1, 'What the formula is multiplied by: the ratio to the power one third', bold=True); m.put(ws, KR+1, 8, f'=MAX(.5,MIN(2,H{KR}))^(1/3)', 'n2', bold=True); X.update(ratio=f'ExitCheck!$H${KR}', rfac=f'ExitCheck!$H${KR+1}', peerx=f'ExitCheck!$B${KR}')
    m.put(ws, KR+2, 1, 'FlexQube today', bold=True); m.put(ws, KR+2, 2, f"=({m.named['mktcap']}-{m.val('Base','cash0')}-{m.val('Base','debt0')}-10)/{m.ref('Base','ttm','aq',m.ppy-1)}", 'x', bold=True); X['evs'] = f'ExitCheck!$B${KR+2}'
    notes(m, ws, KR+3, ['Interroll was dropped because it reports materials only. With it the ratio would be 0.56. Geekplus is Chinese and listed in Hong Kong: here it is evidence on price only. Without it the ratio is 0.66 and the factor 0.87.', 'The formula runs high when a margin under 5% meets growth under 5%. No case here is in that corner except the bear, which takes half anyway.'])
    m.eq = KR+7; widths(ws, 62, 13, ('I', 40), ('J', 60))

def odds_tab(m, ws):
    D = [d for d in rd('sales_jump_count.csv') if int(d['jump_year']) <= 2020]; m.title('OddsRule', 'Case odds from 57 US makers whose sales jumped', 'All SEC filers that make equipment, with sales of US$5M to 50M that rose 2 to 6 times in one year, jump years 2010 to 2020. What had become of their sales five years later?')
    r0 = 24; m.head(ws, r0, ['Company', 'Jump year', 'Sales that year, US$ m', 'Five years later', 'Times', 'Last figure on file, times (if none after five years)', 'Report names one dominant customer', 'All 57: bear', 'base', 'bull', 'One customer: bear', 'base', 'bull'])
    for i, d in enumerate(D):
        r = r0+1+i; v = d['sales_plus5']; last = next((d[f'sales_plus{k}'] for k in (4, 3, 2, 1) if d[f'sales_plus{k}']), None)
        m.put(ws, r, 1, d['company']); m.put(ws, r, 2, int(d['jump_year']), 'i'); m.put(ws, r, 3, float(d['sales_jump_year_usd_m']), 'n1', '0000FF'); m.put(ws, r, 4, float(v) if v else None, 'n1', '0000FF'); m.put(ws, r, 5, f'=D{r}/C{r}' if v else None, 'n2'); m.put(ws, r, 6, None if v else (f'={last}/C{r}' if last else 0), 'n2'); m.put(ws, r, 7, d['report_mentions_one_customer'])
        t = f'IF(ISNUMBER(E{r}),{{a}},{{b}})'; m.put(ws, r, 8, '='+t.format(a=f'IF(E{r}<.8,1,0)', b=f'IF(F{r}<1,1,.5)'), 'n1'); m.put(ws, r, 9, '='+t.format(a=f'IF(AND(E{r}>=.8,E{r}<2),1,0)', b=f'IF(F{r}<1,0,.5)'), 'n1'); m.put(ws, r, 10, '='+t.format(a=f'IF(E{r}>=2,1,0)', b='0'), 'n1')
        for j in range(3): m.put(ws, r, 11+j, f'=IF($G{r}="yes",{L(8+j)}{r},0)', 'n1')
    z = r0+len(D); m.head(ws, 4, ['Reading', *CASES, 'Companies'])
    m.put(ws, 5, 1, 'All 57'); m.put(ws, 5, 5, f'=COUNT(B{r0+1}:B{z})', 'i'); m.put(ws, 6, 1, 'Those whose report names one dominant customer'); m.put(ws, 6, 5, f'=COUNTIF(G{r0+1}:G{z},"yes")', 'i')
    for r, cs in ((5, 'HIJ'), (6, 'KLM')): [m.put(ws, r, 2+j, f'=SUM({c}{r0+1}:{c}{z})/E{r}', 'p1') for j, c in enumerate(cs)]
    m.put(ws, 7, 1, 'Middle of the two', bold=True); [m.put(ws, 7, 2+j, f'=({c}5+{c}6)/2', 'p1', bold=True) for j, c in enumerate(C3)]; m.put(ws, 8, 1, 'Shift for a reason special to FlexQube'); [m.put(ws, 8, 2+j, v, 'p', '0000FF') for j, v in enumerate((-.05, .05, 0))]; m.put(ws, 8, 5, 'The customer came back on 12 December 2026 with a signed first part of the next phase'); m.put(ws, 9, 1, 'My odds', bold=True); [m.put(ws, 9, 2+j, '='+sc(m, n, 'prob'), 'p', bold=True) for j, n in enumerate(CASES)]
    m.checks.append(('OddsRule: my odds are the count plus one shift of at most 10 points', '=AND('+','.join(f'ABS(OddsRule!{c}7+OddsRule!{c}8-OddsRule!{c}9)<0.011,ABS(OddsRule!{c}8)<0.101' for c in C3)+')'))
    m.put(ws, 11, 1, 'My sales in FY31, times those of 2026'); [m.put(ws, 11, 2+j, f"={m.ref(n,'rev','fy',5)}/{m.ref(n,'rev','fy',0)}", 'n2') for j, n in enumerate(CASES)]; m.put(ws, 12, 1, 'Middle of that group in the count'); [m.put(ws, 12, 2+j, v, 'n2', '0000FF') for j, v in enumerate((.44, 1.25, 4.96))]; m.put(ws, 12, 5, 'Companies with a figure after five years only. Those that vanished are worse')
    m.X.update(od_be='OddsRule!$B$7', od_ba='OddsRule!$C$7', od_bu='OddsRule!$D$7', o1_be='OddsRule!$B$5', o1_ba='OddsRule!$C$5', o1_bu='OddsRule!$D$5', o2_be='OddsRule!$B$6', o2_ba='OddsRule!$C$6', o2_bu='OddsRule!$D$6'); m.X.update({f'n_{low(n)}': f'OddsRule!${c}$11' for n, c in zip(CASES, C3)})
    notes(m, ws, 14, ['Under 0.8 times is bear, 0.8 to 2 times is base, 2 times or more is bull. No figure after five years: bear if the last one was lower than in the jump year or missing, else half bear and half base, because some were bought and some failed.', 'A second record, on prices: of 222 small US loss-makers worth under $300M, the middle share lost 56% in five years, 54% lost over half, and 8% made more than four times (screen/frontier/calibration.csv). My bull must make more than four times to be worth its odds, so I add nothing to it.', 'Of eight suppliers with a very large customer, four fell sharply afterward, the large orders of a fifth never came, and three grew (data/processed/one_customer_cases.csv). That list was found by search. It is not in the rule, so it does not move the odds.', 'These are US companies that file with the SEC. FlexQube is Swedish. The count was made for the dossier, so I knew it before I wrote this rule. The cut-offs are mine.']); widths(ws, 58, 12)

def cash_tab(m, ws):
    X = m.X; m.title('CashAndShares', 'Who paid for new shares before, how each case is funded, and trading', 'SEK m unless shown.'); m.head(ws, 4, ['Date', 'Kind', 'New shares, m', 'Price, SEK', 'Close before', 'Discount', 'Raised', 'Source']); D = rd('share_issues.csv')
    def num(x):
        try: return float(x)
        except ValueError: return None
    for i, d in enumerate(D): r = 5+i; n_ = num(d['new_shares']); m.put(ws, r, 1, d['date']); m.put(ws, r, 2, d['kind']); m.put(ws, r, 3, n_/1e6 if n_ else 'missing', 'n2', '0000FF'); m.put(ws, r, 4, num(d['price_sek']) or 'missing', 'n2', '0000FF'); m.put(ws, r, 5, num(d['close_before_sek']), 'n2', '0000FF'); m.put(ws, r, 6, num(d['discount_pct'])/100 if num(d['discount_pct']) else None, 'p1', '0000FF'); m.put(ws, r, 7, num(d['gross_sek_million']), 'm', '0000FF'); m.put(ws, r, 8, d['source_url'])
    r = 6+len(D); m.put(ws, r, 1, 'Shares, times those of five years ago'); m.put(ws, r, 3, f"={m.named['sh_basic']}/8.233333", 'n2'); X['own5'] = f'CashAndShares!$C${r}'; r += 1
    r = notes(m, ws, r, ['The last sale to funds, in October 2025, was 0.7% under the close of the day before. So I take no discount to the path. Costs of the 2023 rights issue were about 8.4 of 84.3; I do not add them.']); r += 1
    m.head(ws, r, ['How each case is funded', *m.fyl]); B = lambda n, k, y: m.ref(n, k, 'fy', y)
    for n in CASES:
        for lab, f, fmt in ((f'{n}: cash at year end', lambda y: B(n, 'cash', y), 'm'), (f'{n}: free cash flow', lambda y: B(n, 'fcf', y), 'm'), (f'{n}: raised because cash runs low', lambda y: B(n, 'raise_x', y), 'm'), (f'{n}: raised to match the record of share growth', lambda y: B(n, 'raise_s', y), 'm'), (f'{n}: shares, m', lambda y: B(n, 'sh', y), 'm')):
            r += 1; m.put(ws, r, 1, lab); [m.put(ws, r, 2+y, '='+f(y), fmt) for y in range(11)]
        X[f'need_{low(n)}'] = f'SUM(CashAndShares!$B${r-2}:$G${r-2})'; X[f'rec_{low(n)}'] = f'SUM(CashAndShares!$B${r-1}:$G${r-1})'; X[f'sh_{low(n)}'] = f"{B(n,'sh',5)}/{m.named['sh_basic']}"
    m.checks.append(('CashAndShares: shares grow at least 1.5, 1.3 and 1.2 times by FY31', '=AND('+','.join(f"{X[f'sh_{low(n)}']}>={TARGET[n]-.005}" for n in CASES)+')'))
    r += 2; m.head(ws, r, ['Trading (stockanalysis.com prices, read 26 December 2026)', 'Middle day, SEK', 'Average day, SEK', 'Days for SEK 100,000', 'Days for SEK 500,000', 'At a tenth of a middle day']); T = rd('trading.csv')
    for i, d in enumerate(T): k = r+1+i; m.put(ws, k, 1, f"Last {d['trading_days']} trading days"); m.put(ws, k, 2, float(d['middle_sek_a_day']), 'n0', '0000FF'); m.put(ws, k, 3, float(d['average_sek_a_day']), 'n0', '0000FF'); m.put(ws, k, 4, f'=100000/(B{k}*.1)', 'n1'); m.put(ws, k, 5, f'=500000/(B{k}*.1)', 'n1')
    X.update(d100=f'CashAndShares!$D${r+1}', d500=f'CashAndShares!$E${r+1}', d100y=f'CashAndShares!$D${r+4}', d500y=f'CashAndShares!$E${r+4}'); widths(ws, 56, 12, ('B', 16))

def audit(m, ws):
    D = m.c['raw']; m.title('AuditedYears', 'Do the figures tie? Audited years against the quarters, SEK m', 'Quarters are not audited or reviewed. Full years are.'); r = 3; ok = []; X = m.X
    for y in (2024, 2025):
        r += 1; m.head(ws, r, [f'Year {y}', 'Year-end report and audit', 'Four quarters', 'Gap', 'Note'])
        for lab, k in (('Sales', 'income: Net sales'), ('Goods', 'income: Goods for resale'), ('Staff', 'income: Personnel costs'), ('Other outside costs', 'income: Other external costs'), ('Operating result', 'income: Operating income (EBIT)'), ('Result', 'income: Income for the period'), ('Cash from operations', 'cash flow: Cash flow from operating activities')):
            r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 2, D[f'FY {y}'][k], 'n2', '0000FF'); m.put(ws, r, 3, sum(D[f'Q{q} {y}'][k] for q in (1, 2, 3, 4)), 'n2', '0000FF'); m.put(ws, r, 4, f'=B{r}-C{r}', 'n2'); ok.append(f'ABS(AuditedYears!D{r})<0.3')
        r += 1
    m.checks.append(('AuditedYears: four quarters come within 0.3 of the year in every line', '=AND('+','.join(ok)+')'))
    r += 1; m.head(ws, r, ['What the third quarter of 2026 really was', 'SEK m', 'Note']); q = r; H = lambda k: m.h('Q', k, '2026-09-30')
    table(m, ws, r+1, [('Operating result, reported', '='+H('ebit'), 'm', 'Not audited'), ('less customs refund', -2.4, 'm', 'Reported, one-time'), ('less the cost of selling bills early', -3.0, 'm', 'My reading of the 4.0 of interest cost'), ('Without them', f'=SUM(B{q+1}:B{q+3})', 'm', ''), ('Share of sales', f"=B{q+4}/{H('rev')}", 'p1', 'On 206 of sales in one quarter. At my FY27 pace the fixed costs are spread over far less')]); X['q3om'] = f'AuditedYears!$B${q+5}'; X['q3adj'] = f'AuditedYears!$B${q+4}'
    r = q+8; m.head(ws, r, ['Sums that did not tie (3 of 127)', 'Left', 'Right', 'Gap', 'Why, and what the model does'])
    for d in rd('accounts_checks.csv'):
        if d['result'] == 'DIFFERENCE': r += 1; m.put(ws, r, 1, f"{d['period']}: {d['test']}"); [m.put(ws, r, 2+j, float(d[k]), 'n1', '0000FF') for j, k in enumerate(('left_sek', 'right_sek', 'difference_sek'))]; m.put(ws, r, 5, d['why']+' Model: uses the printed totals.')
    notes(m, ws, r+2, ['Customer advances were inside accounts payable until the 2025 year-end report. The reports of 2026 show them on their own line back to 2024, and I use that.', 'The yearly table for 2025 in accounts.csv lacks the share premium of October 2025 and the 10.0 pledged at the bank. The quarters have them. Reported totals are used throughout.']); widths(ws, 66, 14, ('E', 90))

def big_idea(m, ws):
    X = m.X; m.title('BigIdea', 'What if the Navigator became a standard?', 'One robot that docks with any cart, sold to many large buyers instead of one. Written down before the first run.'); m.head(ws, 4, ['Step', 'Value', 'Why'])
    table(m, ws, 5, [('Sales in 2036, SEK m', 6000, 'm0', 'A little more than Geekplus sold in 2025: RMB 3.2B, about SEK 5,300M. That is the largest listed maker of such robots I know of'), ('Times sales of the last twelve months', f"=B5/{m.ref('Base','ttm','aq',m.ppy-1)}", 'x', ''), ('Times 2025 sales', f"=B5/{m.h('A','rev','2025-12-31')}", 'x', ''), ('Bull case today, SEK', '='+m.val('Bull', 'val'), 'px', ''), ('Big idea today, SEK', '=Frontier!B%d' % m.fr['pv'], 'px', 'Frontier tab'), ('Big idea against bull', '=B9/B8', 'x', ''), ('My odds', .04, 'p', 'Judgment. In the count, 3 of 57 makers passed nine times their jump-year sales within five years. This asks for 15 times in ten years, from a company with one large buyer and bought-in navigation'), ('Fair value with it, SEK', f"=B11*B9+(1-B11)*Valuation!E{m.V['val']}", 'px', 'Shown, not used in the range')]); X.update(idea_x='BigIdea!$B$10', idea_t='BigIdea!$B$6', idea_v='BigIdea!$B$12')
    notes(m, ws, 14, ['Is FlexQube a frontier company? No, not today. It makes carts and a robot that moves them in buildings, on navigation it buys from BlueBotics, for one large buyer. A second buyer at volume would change that answer.', 'The big idea is left out of the value and of both price ranges. WhatIf shows the word with it.']); widths(ws, 50, 16, ('C', 110))

WK = 'now idea4 stop own stay bearrec more less nosecond slow slip oth0 othhi gmlo gmhi epd prepay svc fix fxd fxav tar r10 r14 sh nosell half8 oddc oddr odd1 geek peers peer6 norat bear8 exit dcf good weak goodx weakx yes no snow s_good s_weak s_yes s_no flipb flipc flipfx profit second svclo svchi sale30 sale50 yesx nox yes0 no0'.split()
XKEYS = [f'{a}_{b}' for a in 'site lg27 lg31 lg5 eq5 hv5 ot31 sv27 shl31 sgn cmin cnod clate rq c4 q4 ep cpk gr5 gr6 gm om x5 n need rec sh'.split() for b in ('bear', 'base', 'bull')]+'lgltm otltm wcnow fxavg fxlift ratio rfac peerx evs od_be od_ba od_bu o1_be o1_ba o1_bu o2_be o2_ba o2_bu own5 d100 d500 d100y d500y q3om q3adj idea_x idea_t idea_v'.split()+[f'w_{k}_{a}' for k in WK for a in ('be', 'ba', 'bu', 'w', 'lo', 'hi')]
def whatif(m, ws):
    f = P/'reruns.json'; T = json.loads(f.read_text())['rows'] if f.exists() else []
    m.title('WhatIf', 'One change at a time: SEK a share', 'Every formula of the model rerun with one change (sensitivity.py), with sale multiples, price path and new shares worked out again. Static: rerun after any change. The first row must match the live model.'); m.head(ws, 4, ['Change', *CASES, 'Fair value', 'Start buying from', 'to', 'Word at SEK 31.70'])
    for i, x in enumerate(T):
        r = 5+i; m.put(ws, r, 1, x['label']); [m.put(ws, r, 2+j, v, 'px', '0000FF') for j, v in enumerate([*x['cases'], x['weighted'], *x['start']])]; m.put(ws, r, 8, x['signal'])
        for a, c in (('be', 'B'), ('ba', 'C'), ('bu', 'D'), ('w', 'E'), ('lo', 'F'), ('hi', 'G')): m.X[f"w_{x['key']}_{a}"] = f'WhatIf!${c}${r}'
    if T:
        m.checks.append(('WhatIf: the rerun matches the live model', f"=ABS(WhatIf!$E$5-Valuation!E{m.V['val']})<0.06")); at = {x['key']: 5+i for i, x in enumerate(T)}
        def copy(w, r, ttl, ks):
            m.head(w, r, [ttl, *CASES, 'Fair value', 'Start from', 'to', 'Word'])
            for k in ks:
                if k in at: r += 1; m.put(w, r, 1, f'=WhatIf!A{at[k]}'); [m.put(w, r, 2+j, f'=WhatIf!{L(2+j)}{at[k]}', 'px') for j in range(7)]
        copy(m.exit_ws, m.eq, 'The same model with other sale multiples', ('now', 'norat', 'peer6', 'peers', 'profit', 'second', 'geek', 'bear8')); copy(m.fx_ws, m.fx_r, 'What it does to the value, SEK a share', ('now', 'fxd', 'fxav', 'tar'))
    widths(ws, 100, 13)

# ------------------------------------------------------------------ inputs
def config():
    H, src, raw = history(); date, price = market.close('FLEXQ'); ser = []; scal = []; B = lambda a, b, c: {'Bear': a, 'Base': b, 'Bull': c}; same = lambda v: B(v, v, v)
    def s(k, lab, u, f, v, why, source=JUDG, *seed): ser.append((k, lab, u, f, v, why, source, *seed))
    def c(k, lab, u, f, v, why, source=JUDG): scal.append((k, lab, u, f, v, why, source))
    flat = lambda v, n=10: [v]*n; Z = [0]*11
    # first value: the fourth quarter of 2026 only
    s('first', 'First halves of a site delivered', '#', 'n2', B([.05, .50]+flat(0, 9), [.10, .80, .40]+flat(.50, 8), [.15, 1.0, 1.3, 1.6, 1.9, 2.1, 2.2, 2.3, 2.4, 2.4, 2.4]), ['The average of two roads: half of bear worlds see the whole next phase signed, half only the parts of 12 December', 'The new site of the next phase, a little of it in 2028. Then half a site a year: no contract or company number supports more', 'The new site in 2027, then 1.3 to 2.1 new sites a year: the "broader rollout" for which the company says the potential "is higher"'], f'{DEC} ; {Q2}')
    s('second', 'Second halves of a site delivered', '#', 'n2', B([0, 1.20]+flat(0, 9), [0, 1.70, .70]+flat(.50, 8), [0, 2.0, 1.2, 1.5, 1.8, 2.1, 2.2, 2.3, 2.4, 2.4, 2.4]), ['The same average: two in the worlds where the order is signed, 0.4 where only the parts come. Then nothing', 'Both second halves of the next phase, 0.3 of them in 2028. Then half a site a year', 'Both, on time'], f'{DEC} ; {Q2}')
    s('p_first', 'Price of a first half', 'US$m', 'n2', B(flat(9.75, 11), [9.75, 9.75, 9.65, 9.55, 9.45, 9.35]+flat(9.35, 5), flat(9.75, 11)), 'US$19.5M for the first half of two sites. Base: 1% a year lower from 2028, as a large buyer asks', APR)
    s('p_second', 'Price of a second half', 'US$m', 'n2', B(flat(10.1, 11), [10.1, 10.1, 10.0, 9.9, 9.8, 9.7]+flat(9.7, 5), flat(10.1, 11)), 'US$30M for the next phase less one first half, over two', DEC)
    s('proj', 'Its other projects: the custom carrier and the other site type', 'US$m', 'n1', B([1.5, 1.0, .3]+flat(0, 8), [2.0, 2.0, 2.5]+flat(3.0, 8), [2.5, 4, 8, 11, 13, 14, 15, 16, 17, 18, 19]), ['The pilots end', '5.5 was talked of for one of them in autumn 2026 and 1.1 came. Pilots stay small', 'One of the two goes to volume in 2028'], 'data/processed/orders.csv')
    s('addp', 'Additional parts ordered for each half delivered', 'US$m', 'n2', B(flat(0, 11), [0]+flat(.50, 10), [0]+flat(1.0, 10)), ['None', 'Two orders of 1.1 each in July 2026, one for each site. The releases call them "additional components", the third-quarter report spare parts and service. I count them as one-time and take half as much for new halves', 'As in July'], f'{JUL} ; {Q3}')
    s('svc', 'Service, support and software for each half in use', 'US$m', 'n2', B([.22, 1.0, .55, .25, .10]+flat(0, 6), [.23, 1.10, .80]+flat(.65, 8), [.25, 1.30, 1.0]+flat(.85, 8)), ['The first year is served, then its own robot replaces the fleet', 'The company: 2027 service from the 2026 projects "could exceed the revenue generated in any single quarter of 2025". Read plainly that is over 36.1 for the two halves of 2026. It is a hope, so I take a bit under two thirds of it, 23, and more from new halves. Then less for each half, as start-up help ends', 'Closer to the company\'s hope'], f'{Q2} page 5 ; {Q3}')
    s('lost', 'Halves taken out of use in the year', '#', 'n2', B([0, 0, .7, 1.3, 1.1, .6]+flat(0, 5), flat(0, 11), flat(0, 11)), ['Its own robot takes over', 'None within ten years. Robots wear out, but I count no replacement sales either', 'Same'])
    for i, (a, b, u) in enumerate((((.15, .25), (.10, .22), (.12, .22)), ((.20, .25), (.17, .24), (.23, .24)), ((.35, .25), (.38, .27), (.35, .27)), ((.30, .25), (.35, .27), (.30, .27))), 1): s(f'lq{i}', f'Large customer: share of the year\'s deliveries in quarter {i} (2027 and 2028)', '%', 'p', B([0, *a]+flat(.25, 8), [0, *b]+flat(.25, 8), [0, *u]+flat(.25, 8)), ['The parts early, the rest in the second half', 'Order in the first quarter, deliveries mostly in the second half. In 2026 the order came on 19 March and most went out from July to September', 'The same, a little faster'], 'data/processed/orders.csv')
    s('oc_car', 'Other customers: carts, SEK m', '$m', 'm', B([20, 72, 72, 73, 74, 75, 76, 77, 78, 80, 82], [22, 84, 87, 90, 93, 96, 99, 102, 105, 108, 111], [24, 92, 100, 108, 117, 126, 135, 144, 153, 161, 169]), ['As in 2025', 'About 80 of the last twelve months by my split. Then 3% a year', 'Data-center suppliers and truck makers keep ordering'], 'Sites tab; my split')
    s('oc_rob', 'Other customers: robots and tugger trains, SEK m', '$m', 'm', B([7, 21, 21, 22, 23, 24, 25, 26, 27, 28, 29], [9, 34, 40, 46, 53, 60, 67, 74, 81, 88, 95], [11, 45, 65, 95, 130, 165, 200, 232, 262, 288, 310]), ['Pilots stay pilots', 'Orders of about US$2.6M and SEK 2.5M in the last fifteen months. Then about 15% a year', 'A second large buyer from 2028'], 'data/processed/orders.csv; my split')
    s('oc_srv', 'Other customers: service and design, SEK m', '$m', 'm', B([3, 12, 12, 12, 13, 13, 13, 14, 14, 14, 15], [3.5, 16, 17, 19, 20, 22, 24, 26, 28, 30, 32], [4, 18, 22, 28, 36, 45, 54, 62, 69, 75, 80]), 'Service was 7.9 for all customers in the third quarter. My split', Q3)
    s('m_lh', 'Materials, large customer\'s equipment, % of its sales', '%', 'p1', B(flat(.55, 11), flat(.55, 11), [.54, .54]+flat(.53, 9)), ['No scale', 'Materials were 52.5% of all sales in the third quarter, with 77% from this customer', 'Volume helps a little'], Q3)
    s('m_lv', 'Materials and people on site, large customer\'s service, % of its sales', '%', 'p1', flat(.55, 11), 'Parts at about 30%, and staff on site at about 25%: "more than 15" service people. No margin is published', Q2)
    s('m_car', 'Materials, carts, % of their sales', '%', 'p1', flat(.46, 11), '43% to 54% of sales in 2021 to 2025, when carts were nearly everything', AR)
    s('m_rob', 'Materials, robots and trains for others, % of their sales', '%', 'p1', flat(.53, 11), 'The trains are bought from a German maker', Q3)
    s('m_srv', 'Direct cost of service for others, % of its sales', '%', 'p1', flat(.45, 11), 'Not published')
    s('varx', 'Freight, installation and other outside cost that moves with sales, %', '%', 'p1', flat(.11, 11), 'Other outside costs run at 7.3 a quarter plus 11% of sales over 14 quarters', 'data/research.md, part F')
    s('lab', 'Factory staff that moves with sales, %', '%', 'p1', flat(.04, 11), 'Staff cost rose from 10.4 to 16.5 a quarter while sales went from 56 to 206', Q3)
    s('fix', 'Fixed running costs, SEK m', '$m', 'm', B([21.5, 78, 60, 52, 48, 46, 46, 47, 48, 49, 50], [21.5, 88, 90, 93, 96, 100, 104, 108, 112, 116, 120], [21.5, 95, 115, 138, 165, 192, 214, 233, 250, 264, 276]), ['The board cuts, as it did in 2024 and 2025. Fixed cost was about 65 in 2025', 'Third quarter: staff 16.5 less 4% of sales, 7.3 of outside cost and about 1 of other cost, at normal sales about 21.5 a quarter. Then 3% to 4% a year, as fewer sites need fewer people', 'Many more people: engineers, sales and service'], Q3)
    s('dev', 'Development, all booked as cost, SEK m', '$m', 'm', B([.5, 1.5]+flat(1, 9), [.5, 2.0, 2.2, 2.4, 2.6, 2.8, 3.0, 3.2, 3.4, 3.6, 3.8], [.5, 3, 5, 7, 9, 11, 12, 13, 14, 15, 16]), '1.5 went on the balance sheet in 2025 and 0.4 in the third quarter of 2026. Most development is already in running costs', AR)
    s('epc', 'Cost of selling its bills early, % of its equipment sales', '%', 'p1', B(flat(.018, 11), [.018, .018, .018]+flat(.012, 8), [.018, .018, .015]+flat(.01, 8)), 'About 3.0 on 164 in the third quarter: 1.8%. Less once cash is ample', Q3)
    s('one', 'One-time cost: stock written down, severance, SEK m', '$m', 'm', B([0, 0, 12]+flat(0, 8), Z, Z), ['Parts bought for sites that do not come. Judgment', 'None', 'None'])
    s('sbc_pct', 'Share pay, % of sales', '%', 'p1', flat(.005, 11), 'None is reported: staff buy warrants at market value. I count a little as a cost', AR)
    s('capex_eq_d', 'Tools and machines bought, SEK m', '$m', 'm', B([.7, 1.5]+flat(1.2, 9), [.9, 4, 4, 4, 4.5, 4.5, 5, 5, 5.5, 5.5, 6], [1, 8, 12, 14, 16, 18, 18, 18, 18, 18, 18]), ['Little', '2.1 in the third quarter, 1.8 in all of 2025. Suppliers build much of the product', 'Sales pass today\'s capacity of about 700 in 2028'], Q3); s('dep_eq_r', 'Wear of tools, % of balance', '%', 'p', flat(.30, 11), 'About 0.6 in the third quarter on about 4', Q3)
    s('amort_d', 'Write-off of old development and patents, a year', '$m', 'm', [1.45, 5.5, 4.0, 1.5, .8, .5]+flat(.2, 5), '14.1 on the balance sheet; about 1.5 a quarter now', Q3)
    s('ar_pct', 'Bills owed, % of sales (from 2029; quarters before that have their own rule)', '%', 'p1', B(flat(.23, 11), flat(.21, 11), flat(.20, 11)), 'December 2024: 25%. December 2025: 32%. Bills to the large customer partly sold early', Q3); s('inv_pct', 'Stock, % of sales (from 2029)', '%', 'p1', B(flat(.29, 11), flat(.18, 11), flat(.165, 11)), '39% in 2025, 19% in September 2026 on much higher sales', Q3); s('oca_pct', 'Prepaid items, % of sales', '%', 'p1', flat(.015, 11), '0.5% in September 2026, 9% in December 2025', Q3)
    s('ap_pct', 'Payables and accrued costs, % of sales (from 2029)', '%', 'p1', B(flat(.20, 11), flat(.155, 11), flat(.15, 11)), '22% in September 2026', Q3); s('cl_pct', 'Customer advances, % of sales (from 2029)', '%', 'p1', B(flat(.02, 11), flat(.035, 11), flat(.035, 11)), '8% in September 2026, 4% at the end of 2024', Q2); s('ocl_pct', 'Other short debts, % of sales', '%', 'p1', B([.055, .05]+flat(.045, 9), [.055, .045]+flat(.04, 9), [.055, .045]+flat(.035, 9)), '6% in September 2026', Q3)
    s('cash_yield', 'Interest on cash', '%', 'p1', flat(.01, 11), 'Almost none in the last year', Q3)
    s('draw_od', 'Overdraft: more used', '$m', 'm', Z, 'It is at its limit of 30', Q3); s('repay_od', 'Overdraft: paid back', '$m', 'm', B([0, 0, 10, 10, 10]+flat(0, 6), [0, 0, 0, 10, 10, 10]+flat(0, 5), [0, 0, 10, 10, 10]+flat(0, 6)), ['The bank cuts the limit after a loss, as it did from 40 to 30 in 2025', 'Paid back slowly', 'Paid back once cash is there'], AR); s('rate_od', 'Interest on the overdraft', '%', 'p', flat(.08, 11), 'In 2023 the terms were three points over the market rate plus 0.9% on the limit. Interest ran at about 1.0 a quarter on 45 of debt in the first half of 2026', PROS)
    s('repay_ln', 'Loans paid back', '$m', 'm', [1.1, 4.0, 2.5, 2.5, 2.5]+flat(0, 6), '4.6 is due within a year, 8.0 later', Q3); s('rate_ln', 'Interest on loans', '%', 'p', flat(.08, 11), 'As above', Q3); s('rate_le', 'Interest on leases', '%', 'p', flat(.06, 11), 'My assumption')
    s('xsh', 'Extra shares sold to match the record, millions', 'm', 'n2', {n: [0, 0, 0]+[SOLVED['xsh'][i]]*3+[0]*5 for i, n in enumerate(CASES)}, 'Past companies grew their share count 1.3 times in five years, small loss-makers 1.5, the best fifth 1.2. FlexQube grew its own 2.1 times. This fills the gap in 2029 to 2031. The cash stays in the company', 'shared/MODEL_GUIDE.md, shares, 6b')
    s('eq_raise', 'New shares to match the record, SEK m (the case sheets work it out)', '$m', 'm', Z, 'Extra shares at their price. The formula sits on the case sheets', 'Case sheets')
    s('px_index', 'Share price path (multiple of today)', 'x', 'n3', {n: SOLVED['px'][n] for n in CASES}, 'Even yearly steps from today\'s price to the case\'s own FY31 price, then to its FY36 price', 'shared/MODEL_GUIDE.md, shares, 6a; sensitivity.py --solve')
    s('px_new', 'Price of the extra shares (multiple of today)', 'x', 'n3', {n: SOLVED['new'][n] for n in CASES}, 'The lower of the path and what the case says a share is worth that year. So these shares create no value', 'shared/MODEL_GUIDE.md, shares, 6b; sensitivity.py --solve')
    c('prob', 'Chance of this case', '%', 'p', [.48, .34, .18], 'Two readings of the count of 57 makers whose sales jumped give 53 / 29 / 18. One shift of 5 points from bear to base for the order of 12 December. OddsRule tab', 'data/processed/sales_jump_count.csv'); c('usd', 'SEK for a US$', 'SEK', '0.000000', FX, 'The only conversion rate. The large customer is built in dollars', 'European Central Bank, 24 Dec 2026, shared/data/raw/ecb_fx.xml')
    c('usd0', 'Rate at which the other lines were written', 'SEK', '0.000000', FX, 'Other customers\' sales are typed in kronor at this rate', 'European Central Bank, 24 Dec 2026'); c('ds', 'Share of other customers\' sales in dollars', '%', 'p', .75, 'The US was 66% and Mexico 14% of sales in 2025. I take three quarters', AR); c('h0', 'Halves in use at 30 September 2026', '#', 'n2', 1.95, 'Two sites, first half, nearly all delivered', Q3)
    c('w_ao', 'Other customers: bills owed, share of the quarter\'s sales', '%', 'p', .85, '0.72 to 1.1 since 2024', Q3); c('w_al', 'Large customer: bills owed, share of the quarter\'s sales', '%', 'p', [.60, .55, .50], '0.53 in September 2026, after the early-payment deals. "Relatively long payment terms"', Q2); c('w_io', 'Stock for other customers, share of their yearly sales', '%', 'p', .30, '35 to 42 of stock on 105 to 131 of sales in 2024 and 2025', AR); c('w_il', 'Stock for the large customer, share of the next two quarters\' deliveries', '%', 'p', [.35, .30, .27], 'June 2026: 46 on about 190. September: 28 on about 60', Q3)
    c('w_po', 'Payables for the other business, share of their yearly sales', '%', 'p', .22, '26 on 120 before the project', AR); c('w_pl', 'Payables for the large customer, share of this and the next quarter\'s deliveries', '%', 'p', .24, 'June: 0.19. September: 0.26', Q3); c('w_ad', 'Advances paid, share of the next two quarters\' deliveries', '%', 'p', [.20, .25, .30], 'June 2026: about 0.30 once 60 of unpaid advance bills are taken out. September: 0.5', Q3)
    c('wacc', 'Discount rate', '%', 'p', .12, '10% for a steady company, two points more for a small one with one customer that lost money in every full year since 2021', 'shared/MODEL_GUIDE.md'); c('tg', 'Growth after 2036 has faded', '%', 'p', [.015, .02, .025], 'Below the growth of the economy'); c('tm', 'Operating margin in the long run', '%', 'p', SOLVED['tm'], 'Rule: each case\'s own FY36 margin with old write-offs added back, at least 3%', 'sensitivity.py --solve'); c('ronic', 'Return on new capital after year 10', '%', 'p', [.10, .15, .20], 'Stock and bills take cash'); c('tax_rate', 'Tax rate', '%', 'p', .21, 'The annual report counts 6.6 of tax on a loss of 32.0: 20.6%', AR+' note on tax')
    c('nol0', 'Old tax losses I expect to use', 'SEK m', 'm', [60, 125, 150], '166.6 in the Swedish companies at the end of 2025. Part of the profit falls in the US company', AR); c('nol_lim', 'Share of profit that old losses can offset', '%', 'p', .7, 'My guess: the rest of the profit is taxed in the US')
    c('dep_cogs', 'Share of wear in product cost', '%', 'p', 0, 'Shown on its own line'); c('am_cogs', 'Share of old write-offs in product cost', '%', 'p', 0, 'Same'); c('sbc_cogs', 'Share of share pay in product cost', '%', 'p', 0, 'Same'); c('sbc_rnd', 'Share of share pay in development', '%', 'p', 0, 'Same')
    c('min_cash', 'Least cash before the model sells shares', 'SEK m', 'm', 20, 'About nine weeks of fixed cost. It sold shares in October 2025 with 12.9 left', Q3); c('other_claims', 'Other claims (+ = an asset)', 'SEK m', 'm', 10.0, 'Cash pledged at the bank for the overdraft. It comes back when the overdraft ends', AR)
    c('exit_metric', 'Sale multiple basis (1 = EBITDA, 2 = sales)', '#', 'i', 2, 'Profit is too thin'); XT = 'ExitCheck tab'; c('exit_s5', 'FY31 EV / sales', 'x', 'x', SOLVED['s5'], 'The project\'s formula at each case\'s own growth and margins, with the ratio of seven warehouse-machine makers. Bear takes half', XT); c('exit_s10', 'FY36 EV / sales', 'x', 'x', SOLVED['s10'], 'Same, FY36', XT); c('exit_eb5', 'FY31 EV / EBITDA', 'x', 'x', 0, 'Not used'); c('exit_eb10', 'FY36 EV / EBITDA', 'x', 'x', 0, 'Not used'); c('div_ps', 'Dividends per share', 'SEK', 'n2', 0, 'None')
    c('w_dcf', 'Weight: cash flows', '%', 'p', .5, 'Equal weight with the FY31 price'); c('w_exit', 'Weight: FY31 price', '%', 'p', .5, 'As above'); c('w_cust', 'Weight: a buyer', '%', 'p', 0, 'No deal since 2023 shows a price over sales, so none is counted', 'data/processed/deals.csv')
    D = lambda k, lab, f, u='$m', fmt='m', **kw: Row(k, lab, u, fmt, d=f, agg=None, **kw)
    rows = ['The large customer, in sites', D('halves', 'Halves in use at the end of the year', '={halves<}+{first}+{second}-{lost}', '#', 'n2', ab='={s.h0}'), D('lh_usd', 'Equipment, US$ m', '={first}*{p_first}+{second}*{p_second}+{proj}+({first}+{second})*{addp}', 'US$m', 'n1'), D('lv_usd', 'Service and parts, US$ m', '=({halves<}+{halves})/2*{svc}', 'US$m', 'n1'),
            D('rev_lh_d', 'Large customer: robots, trains and carts', '={lh_usd}*{s.usd}', bold=True), D('rev_lv_d', 'Large customer: service', '={lv_usd}*{s.usd}', bold=True),
            'Everyone else', D('fxo', 'Currency factor on these lines', '=1+{s.ds}*({s.usd}/{s.usd0}-1)', 'x', 'n3'), D('rev_oc_d', 'All other customers', '=({oc_car}+{oc_rob}+{oc_srv})*{fxo}', bold=True), D('m_oc', 'Materials and direct cost, all other customers, % of their sales', '=({m_car}*{oc_car}+{m_rob}*{oc_rob}+{m_srv}*{oc_srv})/({oc_car}+{oc_rob}+{oc_srv})', '%', 'p1'),
            'Numbers for the memo (first column only)', *[Row('z_'+k, k, 'x', 'n2', d='=0', d0='=0', agg=None) for k in XKEYS]]
    q = H['Q']['2026-09-30']; oc = [1.0, .24, .24, .25, .27, .24, .24, .25, .27]; ev = [1.0]+[.25]*8
    return dict(ticker='FLEXQ', name='FlexQube', cur='SEK', gaap='Swedish K3 rules', ppy=4, stub=1, last_actual='2026-09-30', price=price, price_date=date, price_src='Nasdaq First North Stockholm close, shared/data/raw/px_FLEXQ.json', fy_label=lambda d: f'FY{d:%y}', xkeys=XKEYS, raw=raw,
        segments=[('lh', 'Large customer: equipment'), ('lv', 'Large customer: service'), ('oc', 'All other customers')], hist=H, sources=src, inputs_note='Calendar years. The first forecast column is the fourth quarter of 2026 only.',
        ppe_classes=[('eq', 'Tools, machines and leased space', 'declining')], debt=[('od', 'Overdraft'), ('ln', 'Bank loans'), ('le', 'Leases')],
        globals=[('open_ppe_eq', 'Opening tools and machines', '$m', q['ppe'], 'm', 'Balance sheet 30 September 2026', Q3), ('open_debt_od', 'Opening overdraft', '$m', 30.0, 'm', 'Balance sheet 30 September 2026', Q3), ('open_debt_ln', 'Opening bank loans', '$m', 12.607, 'm', '8.000 long and 4.607 short', Q3), ('open_debt_le', 'Opening leases owed', '$m', 2.056, 'm', 'Other long-term debts, all leases by the annual report', Q3)],
        scalars=scal, series=ser, qinputs=[('ph_lh', 'Large customer equipment: replaced by the lq rows of each case', '%', 'p1', ev, 'The case sheets use the yearly rows lq1 to lq4', 'Case sheets'), ('ph_lv', 'Service: share of the year in each quarter', '%', 'p1', [1.0, .21, .23, .27, .29, .23, .25, .26, .26], 'Rises as halves are delivered', JUDG), ('ph_oc', 'Other customers: share of the year in each quarter', '%', 'p1', oc, 'The fourth quarter was the best or second best in 2023 to 2025', Q3)], driver_rows=rows,
        costs=[('mlh', 'Materials, large customer', 'cogs', 'lh', 'm_lh', None), ('mlv', 'Direct cost, large customer service', 'cogs', 'lv', 'm_lv', None), ('moc', 'Materials and direct cost, others', 'cogs', 'oc', 'm_oc', None), ('var', 'Freight, installation, outside help', 'cogs', None, 'varx', None), ('lab', 'Factory staff', 'cogs', None, 'lab', None), ('dev', 'Development', 'rnd', None, None, 'dev'), ('fix', 'Fixed running costs', 'sga', None, None, 'fix'), ('epd', 'Early payment of bills', 'other', 'lh', 'epc', None), ('one', 'One-time costs', 'other', None, None, 'one')],
        shares=dict(basic=[('Shares, 30 September 2026', SH0, '2026-09-30', Q3)], options=[(r['program'], float(r['number'])/1e6, float(r['strike_sek']), r['source_url']) for r in rd('warrants.csv')], notes=['The warrants are 1.7% of all shares. The case sheets take them at today\'s price.', 'The board may issue up to 10% more shares without asking the owners, until the yearly meeting of 2027.']),
        case_story=STORY, val_note='Cash flows and an FY31 price weigh one half each. No buyer is counted.', verdict=VERDICT,
        extra_tabs={'Sites': first(sites), 'CashByQuarter': cash_q, 'OddsRule': odds_tab, 'ExitCheck': exit_tab, 'FXandTariffs': fx_tab, 'CashAndShares': cash_tab, 'AuditedYears': audit, 'BigIdea': late(big_idea), 'WhatIf': late(whatif)},
        frontier=dict(title='one robot for every cart', story='The Navigator becomes a standard way to move carts in factories and warehouses, bought by many large companies. Sums on the BigIdea tab.', rev=6000, rev_why='A little more than Geekplus sold in 2025 (RMB 3.2B, about SEK 5,300M): https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0330/2026033004236.pdf', margin=.15, margin_why='Daifuku earns 15% and Symbotic 4%. FlexQube buys its navigation', mult=21.7, mult_why='3.26 times sales, which the formula gives for growth of about 17% at this margin', net_cash=0, net_cash_why='New money is spent on the way', shares=30, shares_why='1.74 times today. It was 2.1 times over the last five years', notes=['My odds are 4%. It is NOT counted in my value or in either price range, whatever it does to the word. The BigIdea and WhatIf tabs show both.']),
        reverse=dict(m0=.04, m0_why='About what the company earns on 350 a year at today\'s fixed costs. The last twelve months showed 11%, helped by one very large quarter', s2c=4.0, s2c_why='Bills and stock take about 18 of every 100 of new sales, tools a little more', margins=[.05, .08, .10, .13, .16], verdict=REVERSE),
        peers=[(k[0], '', round(k[1]*100, 1), 100., round(k[4]*100, 2), round(k[5]*100, 2), k[2], k[6]) for k in KIND], comp_gp=164.5, comp_ebitda=48.3, comp_src='FlexQube reports, last twelve months: sales less materials, and operating result before depreciation',
        comps_note='Per 100 of sales, StockAnalysis, 26 December 2026. The EBITDA column holds the operating result, because that is what I collected. FlexQube\'s gross profit is after materials only, so it is not comparable.',
        guidance=[('Sales', 'Q4 FY26', None, None, None, '{rev@fq0}', 'm', 'The company gives no forecast, and I found no broker who does. The third quarter was 206; much of the large order went out then', Q3), ('Sales', 'FY27', None, None, None, '{rev@fy1}', 'm', 'About 163 is signed. The rest needs the full order and the usual flow of small ones', DEC), ('Service, large customer', 'FY27', 36.1, None, None, '{rev_lv_d@fy1}', 'm', 'The company: service from the 2026 projects "could exceed" any single quarter of 2025. The best was 36.1. Mine includes new halves', Q2), ('Yearly sales it can make', 'FY27', None, 700, None, '{rev@fy1}', 'm', 'Capacity with the right mix. "Not a forecast"', Q2)],
        unit_econ=[('Halves of a site delivered', 'n2', '{first}+{second}'), ('Halves in use', 'n1', '{halves}'), ('Large customer, share of sales', 'p', '({rev_lh_d}+{rev_lv_d})/{rev_d}'), ('Other robots and trains, SEK m', 'm', '{oc_rob}'), ('Fixed costs, % of sales', 'p', '{fix}/{rev_d}')], hist_kpis=[('k_ord', 'Orders', 'm'), ('k_big', 'Orders from the large customer (my sum of its releases)', 'm'), ('k_mat', 'Materials, % of sales', 'p1')],
        summary_notes=['The split between the large customer and everyone else is mine, from order releases. The company gives none. Its small orders before August 2025 sit with everyone else.', 'The company has not named the customer. This model does not either.', 'FlexQube books materials as its only product cost. In the forecast, freight, installation and factory staff are added to product cost, so forecast gross margins look lower than past ones.', 'Average share counts are my estimates from the dates of the share sales.'])
STORY = {'Bear': 'Two roads in one: in half of these worlds the full order is signed and is the last, in half only the parts of 12 December come. The model holds the average, 1.7 of the 3 halves, in 2027. Then the customer uses its own robot, or another one. Service fades as the fleet is taken out by 2031. The rest of the business stays where it was in 2025. The board cuts costs and sells shares at falling prices.',
         'Base': 'The full order of about US$30M comes in 2027. After that the customer adds half a site a year. Other customers grow 6% a year. Costs grow more slowly than sales.',
         'Bull': 'The customer rolls it out to about eight more sites in five years, one of its other projects goes to volume, and a second large buyer arrives in 2028.'}
VERDICT = 'Watch'
REVERSE = ['With an operating margin of 10% in year ten, today\'s price needs sales to grow about 16% a year for ten years. With 8% it needs about 20%, with 13% about 12%.', 'My base case grows about 3% a year from the last twelve months and ends with a margin under 5%. My bull case grows about 17% and ends at 13%. So on cash flows alone the price asks for something close to the bull.', 'Of 57 US makers whose sales jumped like this, 13 had more than doubled again five years later. Growth of 16% a year is 2.1 times in five years.']
