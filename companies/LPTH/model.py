"""LightPath Technologies (LPTH) model configuration. US$ millions. Fiscal year ends 30 June. Sources: data/research.md, data/processed/facts.csv, SEC XBRL."""
import csv, sys, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'shared/scripts'))
from modelkit import Row, CASES, L, F
from std import standard
import market
from universe import RAW
P = Path(__file__).parent/'data/processed'
FACT = {r['id']: r for r in csv.DictReader(open(P/'facts.csv'))}
fv = lambda k: float(FACT[k]['value'])
A_ = 'https://www.sec.gov/Archives/edgar/data/889971/'
S10Q = A_+'000143774926036178/lpth20260922_10q.htm'
S10K = A_+'000143774926030106/lpth20260630_10k.htm'
PR = A_+'000143774926036165/ex_1018621.htm'
DECK = 'August 2026 company deck, lightpath.com'
IDAY = 'February 2026 investor day deck, lightpath.com'
CALL = 'Q1 FY27 earnings call (secondary transcript, investing.com), see data/research.md'
NG24 = 'Company release 2024-07-31 (ACCESSWIRE, on financialcontent.com)'
ARMY = 'Army Recognition, November 2026 (secondary), see data/research.md'
BORD = 'https://finviz.com/news/435602/lightpath-technologies-receives-98-million-infrared-camera-order-for-border-surveillance-towers'
CUAS = 'https://finviz.com/news/433931/lightpath-technologies-receives-199-million-follow-on-optical-assembly-order-from-leading-c-uas-defense-systems-supplier'
JUDG = 'Judgment'

def history():
    q = {'2024-09-30': 'Q1FY25', '2024-12-31': 'Q2FY25', '2025-03-31': 'Q3FY25', '2025-06-30': 'Q4FY25', '2025-09-30': 'Q1FY26', '2025-12-31': 'Q2FY26', '2026-03-31': 'Q3FY26', '2026-06-30': 'Q4FY26', '2026-09-30': 'Q1FY27'}
    a = {'2024-06-30': 'FY2024', '2025-06-30': 'FY2025', '2026-06-30': 'FY2026'}
    g = lambda s, p: fv(f'rev_{s}_{p}_derived' if f'rev_{s}_{p}_derived' in FACT else f'rev_{s}_{p}')/1e6
    S = {'am': 'am', 'ir': 'ir', 'vis': 'vis', 'es': 'es'}
    seg = {fr: {e: {'seg_'+k: g(v, p) for k, v in S.items()} for e, p in d.items()} for fr, d in (('Q', q), ('A', a))}
    kp = {'Q': {e: {'k_bk': fv('backlog_'+p)/1e3, **({'k_ord': fv('orders_'+p)/1e3} if 'orders_'+p in FACT else {})} for e, p in q.items()},
          'A': {'2024-06-30': {'k_bk': fv('backlog_Q4FY24')/1e3}, '2025-06-30': {'k_bk': fv('backlog_Q4FY25')/1e3}, '2026-06-30': {'k_bk': fv('backlog_Q4FY26')/1e3}}}
    # the filer leaves the plain cash tag blank in some periods and once tagged a loss as a profit: point the shared reader at tags that are complete
    ov = {'cash': ['CashAndCashEquivalentsAtCarryingValue', 'CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents'], 'net_income': ['NetIncomeLoss']}
    H, src = standard('LPTH', override=ov, seg=seg, kpis=kp)
    H['A'] = {e: v for e, v in H['A'].items() if e >= '2023'}; H['Q'] = {e: v for e, v in H['Q'].items() if e >= '2024-09-30'}
    # Balance sheet lines the shared reader cannot see: loans, finance leases, deferred revenue and the fixed G5 earnout all sit under other tags
    U = json.loads((RAW/'facts_LPTH.json').read_text())['facts']['us-gaap']
    def st(tag, e):
        r = [x for u in U.get(tag, {}).get('units', {}).values() for x in u if x['end'] == e and 'start' not in x]
        return max(r, key=lambda x: x['filed'])['val']/1e6 if r else None
    z = lambda t, e: st(t, e) or 0.0
    EARN = {'2026-06-30': 8.803, '2026-09-30': 9.0}   # G5 final earnout: 9.0 fixed by side letter; June = 9.0 less the 0.197 first-quarter charge
    for fr in ('A', 'Q'):
        for e, o in H[fr].items():
            cl = st('ContractWithCustomerLiability', e) if e >= '2025-06-30' else None
            cl = cl if cl is not None else z('DeferredRevenue', e); ea = EARN.get(e, 0.0); lnc = st('LongTermLoansPayable', e)
            lc, fc, fn = z('LoansPayableCurrent', e), z('FinanceLeaseLiabilityCurrent', e), z('FinanceLeaseLiabilityNoncurrent', e); lnc = lnc or 0.0; cur = z('LiabilitiesCurrent', e)
            o['cl'] = cl; o['ap'] = z('AccountsPayableCurrent', e)+z('AccruedLiabilitiesCurrent', e)-cl-ea; o['debt'] = lc+fc+fn+lnc+ea
            o['ocl'] = cur-o['ap']-cl-lc-fc-ea; o['oncl'] = z('Liabilities', e)-cur-fn-lnc
    src = [s for s in src if (s[1] == 'A' and s[2] >= '2023') or (s[1] == 'Q' and s[2] >= '2024-09-30')]
    for k, r in FACT.items():
        src.append((r['description'], '', r['period_or_asof'], r['value']+' '+r['unit'], k, r['type'], r['source_url'], '2026-12-24'))
    src += [('NGSRI revenue per system, company estimate', '', '2024-07-31', '5,000 to 10,000 USD', 'release text', 'guidance', NG24, '2026-12-24'), ('NGSRI follow-on volume, company estimate', '', '2024-07-31', 'up to 10,000 systems a year', 'release text', 'guidance', NG24, '2026-12-24'),
            ('Counter-drone backlog mostly Air Force small-drone defence programmes; assemblies and cameras above 75m of backlog at 31 March 2026', '', '2026-05-08', 'text', 'Q3 FY26 call transcript', 'reported', 'https://www.fool.com/earnings/call-transcripts/2026/05/08/lightpath-lpth-q3-2026-earnings-transcript/', '2026-12-24'),
            ('G5 earnout moved from accrued liabilities to debt in Hist_Q and Hist_A for June and September 2026', '', '2026-09-30', '9.0', 'my reclassification', 'inference', A_+'000143774926036178/R45.htm', '2026-12-24')]
    return H, src

# ------------------------------------------------------------------ extra tabs
def industry(m, ws):
    """The industry ratio: what named peers sell for today against the shared formula. From data/processed/industry_peers.csv."""
    import csv
    m.title('IndustryPeers', 'Industry ratio: what peers sell for today, against the shared formula', "Peers are every one this file named before 26 December 2026, written down before any ratio was computed. StockAnalysis, last 12 months, and analysts' sales growth.")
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
            ('Gross margin, reported basis', [f"={R(n,'gp')}/{R(n,'rev')}" for n in CASES], 'p1', 'Cost of goods sold, as reported: full cost'), ('Gross margin, full cost of making the product', [f'={c}{a+2}' for c, n in zip('BCD', CASES)], 'p1', 'As reported'), ('Operating margin, after stock pay and depreciation', [f"={R(n,'ebit')}/{R(n,'rev')}" for n in CASES], 'p1', 'A loss counts as zero'),
            ('Lower quartile', [f'=IF({c}{a+4}>=0.05,0.73,0.61)*{c}{a+6}' for c in 'BCD'], 'x', ''), ('Middle', [f"=MIN(12,MIN(12,1.55*EXP(2.4*({F(f'{c}{a}',-.2,.6)}+2*{F(f'{c}{a+1}',-.2,.6)})/3+1.5*({F(f'{c}{a+3}',.2,.7)}-0.2)+1.75*{F(f'{c}{a+4}',0,.3)}))*{m.X['ind_f']})" for c in 'BCD'], 'x', 'Times the industry ratio to the power one third (IndustryPeers tab)'), ('Upper quartile', [f'=IF({c}{a+4}>=0.05,1.4,1.63)*{c}{a+6}' for c in 'BCD'], 'x', ''),
            ('Share of the middle I use', [.5, 1, 1], 'n2', 'Bear 0.5: LightPath loses money today on sales of $77M, under $100M'), ('What the rule gives', [f'={c}{a+6}*{c}{a+8}' for c in 'BCD'], 'x', ''), ('What the model uses', [f"={m.val(n,'e%d' % y)}/{R(n,'rev')}" for n in CASES], 'x', 'Typed in Inputs as a multiple of EBITDA (base, bull) or of sales (bear)')]
        if y == 5: rows += [('My own multiple from named peers', [None, f"=11.8*{R('Base','ebitda_adj')}/{R('Base','rev')}", f"=16.3*{R('Bull','ebitda_adj')}/{R('Bull','rev')}"], 'x', '15 and 18.5 times EBITDA after stock pay, by product line. Used only as a test'), ('What I used before 26 December 2026', [1.0, f"=11.8*{R('Base','ebitda_adj')}/{R('Base','rev')}", f"=16.3*{R('Bull','ebitda_adj')}/{R('Bull','rev')}"], 'x', '')]
        for i, (lab, vs, f, w) in enumerate(rows):
            m.put(ws, a+i, 1, lab, bold=i in (6, 10))
            for j, v in enumerate(vs):
                if v is not None: m.put(ws, a+i, 2+j, v, f, '0000FF' if isinstance(v, (int, float)) else None, bold=i in (6, 10))
            m.put(ws, a+i, 5, w)
        ok += [f'ABS(MultipleCheck!{c}{a+9}-MultipleCheck!{c}{a+10})<0.01' for c in 'BCD']; r = a+len(rows)+1
    r = 41; ok2 = []; m.sec(ws, r, 'New shares: sold at the lower of the share price path and what the case itself is worth, so a sale adds no value', 5)
    for y, mk in zip((1, 2, 3, 4), ((0.533, 1.054, 1.477), (0.381, 1.110, 1.901), (0.281, 1.170, 2.368), (0.242, 1.233, 2.878))):               # price path before the limit, as a multiple of today's price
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

def stress(m, ws):
    """Four tests a small company needs: the ramp consensus requires, another share sale, losing the biggest customer, and preferred stock terms."""
    m.title('Stress', 'Small-company stress tests (base case)', 'Blue cells are inputs you can change. These tests sit outside the scenario values. They show how fast the answer moves.')
    p = lambda r, c, v, f=None, **k: m.put(ws, r, c, v, f, **k); BL = '0000FF'; R = m.ref; sc = lambda k: f"Base!$D${m.sr[k]}"; out = {}
    r = 4; m.sec(ws, r, 'A. Does FY27 consensus need an unlikely ramp?', 8)
    q = [R('Base', 'rev', 'aq', 3)]
    rows = [('Consensus FY27 revenue', 104.7, 'm', 'StockAnalysis, 4 analysts'), ('Reported Q1 FY27 revenue', '='+q[0], 'm', 'Hist_Q'), ('Needed over the next three quarters', '=B5-B6', 'm', ''), ('Average per quarter needed', '=B7/3', 'm', ''),
            ('Rise needed every quarter if the climb is even', '=(B7-3*B6)/6', 'm', 'Q2 = Q1 + x, Q3 = Q1 + 2x, Q4 = Q1 + 3x'), ('Largest quarterly rise in the last eight quarters', '=MAX('+','.join(f"Hist_Q!{L(c+1)}{m.H['Q']['rows']['rev']}-Hist_Q!{L(c)}{m.H['Q']['rows']['rev']}" for c in range(2, 10))+')', 'm', 'Hist_Q; Q4 FY25, helped by a full quarter of G5'),
            ('Average quarterly rise in the last eight quarters', f"=(Hist_Q!{L(10)}{m.H['Q']['rows']['rev']}-Hist_Q!{L(2)}{m.H['Q']['rows']['rev']})/8", 'm', ''), ('FY27 revenue if every quarter matches the best rise ever', '=4*B6+6*B10', 'm', ''), ('FY27 revenue at the average rise', '=4*B6+6*B11', 'm', ''),
            ('My base case FY27', '='+R('Base', 'rev', 'fy', 0), 'm', ''), ('Fourth-quarter revenue consensus implies', '=B6+3*B9', 'm', 'On an even climb'), ('Backlog due within 12 months at 30 September, average per quarter', 110.8/4, 'm', PR)]
    for lab, v, f, why in rows: r += 1; p(r, 1, lab); p(r, 2, v, f, color=BL if not isinstance(v, str) else None); p(r, 3, why)
    r += 2; m.sec(ws, r, 'B. Another share sale', 8); r += 1; h = r
    m.head(ws, r, ['', '$25m raise', '$50m raise', '$50m, weak price', '$100m, weak price']); a = r+1
    lab = ['Money raised', 'Discount to the market price at sale', 'Share price at sale', 'Banker fees', 'New shares (m)', 'Dilution of current fully diluted holders', 'Base value per share before', 'Base value per share after, cash kept at face value', 'Change in base value per share']
    v = {0: [25, 50, 50, 100], 1: [.1, .1, .15, .15], 2: ['='+m.G['price']]*2+[4, 4], 3: [.055]*4}
    for i, x in enumerate(lab):
        rr = a+i; p(rr, 1, x)
        for j in range(4):
            C = L(2+j)
            f = {0: lambda: v[0][j], 1: lambda: v[1][j], 2: lambda: v[2][j], 3: lambda: v[3][j], 4: lambda: f'={C}{a}/({C}{a+2}*(1-{C}{a+1}))', 5: lambda: f"={C}{a+4}/({m.named['sh_fd']}+{C}{a+4})", 6: lambda: '='+m.val('Base', 'val'),
                 7: lambda: f"=({C}{a+6}*{m.named['sh_fd']}+{C}{a}*(1-{C}{a+3}))/({m.named['sh_fd']}+{C}{a+4})", 8: lambda: f'={C}{a+7}/{C}{a+6}-1'}[i]()
            p(rr, 2+j, f, ['m', 'p', 'px', 'p', 'm', 'p', 'px', 'px', 'p'][i], color=BL if not isinstance(f, str) else None)
    r = a+len(lab); p(r, 1, 'A sale above my value per share helps holders on paper. The harm comes when the money buys a deal at a full price, or when the stock is weak.', italic=True)
    r += 1; p(r, 1, 'Authorised shares left after all awards and plan reserves (m)'); p(r, 2, 12.1, 'm', color=BL); p(r, 3, 'My count from the 10-K and proxy. A sale above this needs a shareholder vote')
    r += 1; p(r, 1, 'Needs a shareholder vote?')
    for j in range(4): p(r, 2+j, f'=IF({L(2+j)}{a+4}>$B{r-1},"yes","no")')
    r += 2; m.sec(ws, r, 'C. Runway', 8); r += 1; m.head(ws, r, ['', *CASES]); s = r
    items = [('Cash at 30 September 2026', lambda n: '='+R(n, 'cash', 'aq', 3), 'm'), ('G5 cash due January 2027', lambda n: 6.3, 'm'), ('Free cash flow, Q2 FY27 to FY28', lambda n: f"=SUM({n}!{L(m.col['fq', 0])}{m.R['fcf']}:{L(m.col['fq', 6])}{m.R['fcf']})", 'm'), ('Lowest year-end cash, FY27 to FY32', lambda n: f"=MIN({n}!{L(m.col['fy', 0])}{m.R['cash']}:{L(m.col['fy', 5])}{m.R['cash']})", 'm'),
             ('Shares the model is forced to sell, FY27 to FY37 ($m)', lambda n: f"=SUM({n}!{L(m.col['fy', 0])}{m.R['raise_x']}:{L(m.lastcol)}{m.R['raise_x']})", 'm'), ('Quarters of cash at the Q1 FY27 burn (10.9 a quarter)', lambda n: f"=({n}!{L(m.col['aq', 3])}{m.R['cash']}-6.3)/10.85", '0.0')]
    for x, f, ft in items:
        r += 1; p(r, 1, x)
        for j, n in enumerate(CASES): p(r, 2+j, f(n), ft)
    r += 2; m.sec(ws, r, 'D. The largest camera customer stops ordering (FY29, base case otherwise unchanged)', 8); c0 = r
    T = lambda k, y=2: R('Base', k, 'fy', y)
    for x, v_, ft, why in [('Revenue from this customer in FY29', '='+T('tc_rev'), 'm', 'My estimate: company does not disclose revenue by customer'), ('Share of group revenue', '='+T('tc_rev')+'/'+T('rev'), 'p', ''), ('Cash margin lost on it', '=1-'+T('v_am'), 'p', 'Variable cost only; factory and overhead stay'),
                       ('EBITDA lost', f'=B{c0+1}*B{c0+3}', 'm', ''), ('Base EBITDA before stock comp in FY29', '='+T('ebitda_adj'), 'm', ''), ('What is left', f'=B{c0+5}-B{c0+4}', 'm', ''), ('Value lost per share at the base year-5 multiple, discounted to today', f"=B{c0+4}*{sc('exit_eb5')}/{T('sh')}/(1+{sc('wacc')})^2.5", 'px', 'If never replaced'), ('As share of base value', f"=B{c0+7}/{m.val('Base','val')}", 'p', '')]:
        r += 1; p(r, 1, x); p(r, 2, v_, ft); p(r, 3, why)
    r += 2; m.sec(ws, r, 'E. Series G preferred: more shares than the headline count', 8); g0 = r
    for x, v_, ft, why in [('Counted in my share total (m)', 3.020, 'n2', 'Proxy, October 2026'), ('If accrued dividends convert too, today (m)', 3.402, 'n2', 'Certificate wording; my arithmetic'), ('Extra shares now (m)', f'=B{g0+2}-B{g0+1}', 'n2', ''), ('Effect on every value per share', f"=-B{g0+3}/({m.named['sh_fd']}+B{g0+3})", '0.0%', ''),
                       ('Holder can demand after 18 February 2030, at least ($m)', 13.4, 'm', '150% of the accreted preference'), ('Share price below which that beats converting', f'=B{g0+5}/(B{g0+1}*(1+0.065/4)^20)', 'px', 'Assumes accrued dividends convert'), ('If accrued dividends convert, by February 2030 (m)', f'=B{g0+1}*(1+0.065/4)^20', 'n2', 'After that date accrual stops once the stock closes at or above 6.45 for 30 days in a row'), ('If accrued dividends convert and accrual never stops, by June 2032 (m)', f'=B{g0+1}*(1+0.065/4)^29.5', 'n2', 'Highest case. The proxy and past conversions used stated value only, so this stays open')]:
        r += 1; p(r, 1, x); p(r, 2, v_, ft, color=BL if not isinstance(v_, str) else None); p(r, 3, why)
    ws.column_dimensions['A'].width = 74
    for c in 'BCDEF': ws.column_dimensions[c].width = 18

def programmes(m, ws):
    """Named programmes: what they add, and how likely."""
    m.title('Programmes', 'Assemblies, cameras and modules by named programme', 'Revenue by case, US$ millions. Chance-weighted column uses the scenario probabilities. Customer names marked * are undisclosed.')
    ks = [('tc_rev', 'Global technology customer* infrared cameras'), ('cu', 'Counter-drone supplier* optical assemblies'), ('dr_rev', 'Drone camera assemblies'), ('sp_rev', 'Navy SPEIR (L3Harris)'), ('bo_rev', 'Border and perimeter tower cameras'), ('ng_rev', 'NGSRI missile seeker (Lockheed Martin)'), ('oth', 'Other cooled cameras, seekers and modules, not yet named')]
    r = 3
    for y in (1, 2, 5, 10):
        r += 1; m.sec(ws, r, m.fyl[y], 6); r += 1; m.head(ws, r, ['Programme', *CASES, 'Chance-weighted', '% of base group revenue']); r0 = r+1
        for k, lab in ks:
            r += 1; m.put(ws, r, 1, lab)
            for j, n in enumerate(CASES): m.put(ws, r, 2+j, '='+m.ref(n, k, 'fy', y), 'm')
            m.put(ws, r, 5, '='+'+'.join(f"{L(2+j)}{r}*{n}!$D${m.sr['prob']}" for j, n in enumerate(CASES)), 'm'); m.put(ws, r, 6, f"=C{r}/{m.ref('Base','rev','fy',y)}", 'p')
        r += 1; m.put(ws, r, 1, 'Total', bold=True)
        for j in range(4): m.put(ws, r, 2+j, f'=SUM({L(2+j)}{r0}:{L(2+j)}{r-1})', 'm', bold=True)
        r += 1
    r += 1; m.sec(ws, r, 'Why NGSRI is worth much less than the company says', 6)
    n0 = r
    for x, v, f, why in [('Company claim, revenue a year, low', 50, 'm', DECK), ('Company claim, revenue a year, high', 100, 'm', DECK), ('Company estimate of revenue per system, low ($)', 5000, 'n0', NG24), ('Company estimate of revenue per system, high ($)', 10000, 'n0', NG24), ('Systems a year needed for the claim to hold', f'=B{n0+1}*1000000/B{n0+3}', 'n0', 'Same at both ends: 10,000 a year'),
                         ('Missiles a year in the third-supplier solicitation', 1100, 'n0', ARMY+'. 11,000 over ten years; not stated whether per supplier or in total'), ('LightPath revenue a year at that rate, middle price', f'=B{n0+6}*(B{n0+3}+B{n0+4})/2/1000000', 'm', 'If Lockheed were to build 1,100 a year. Its own volume is not disclosed'), ('Units a year I use for FY37, base', '='+m.ref('Base', 'ng_u', 'fy', 10), 'n0', 'Includes foreign sales'), ('Chance I use in the base case that Lockheed wins volume', f"=Base!$D${m.sr['ng_p']}", 'p', ''),
                         ('Chance across all three cases', '='+'+'.join(f"{n}!$D${m.sr['ng_p']}*{n}!$D${m.sr['prob']}" for n in CASES), 'p', 'Company says 50%')]:
        r += 1; m.put(ws, r, 1, x); m.put(ws, r, 2, v, f, '0000FF' if not isinstance(v, str) else None); m.put(ws, r, 3, why)
    r += 2; m.sec(ws, r, 'Market share check', 6); r += 1; m.head(ws, r, ['', m.fyl[5]+' Bear', m.fyl[5]+' Base', m.fyl[5]+' Bull', 'Source']); t = r
    for x, f, ft, why in [('Company view of its market in 2026, middle of range ($m)', lambda n: 2000, 'm0', DECK+': 0.5-1.0bn optics and assemblies plus 1.0-1.5bn cameras'), ('Grown at 6.5% a year', lambda n: '=2000*1.065^6', 'm0', 'Growth rate of the thermal camera forecast the company cites'), ('LightPath revenue', lambda n: '='+m.ref(n, 'rev', 'fy', 5), 'm0', ''), ('Implied share', None, 'p', 'FY26: 72 of about 2,000, or 3.6%')]:
        r += 1; m.put(ws, r, 1, x); m.put(ws, r, 5, why)
        for j, n in enumerate(CASES): v = f(n) if f else f'={L(2+j)}{t+3}/{L(2+j)}{t+2}'; m.put(ws, r, 2+j, v, ft, '0000FF' if not isinstance(v, str) else None)
    ws.column_dimensions['A'].width = 62
    for c in 'BCDE': ws.column_dimensions[c].width = 16
    ws.column_dimensions['F'].width = 24

def sotp(m, ws):
    m.title('SumOfParts', 'Simple sum of the parts', 'FY27 base-case revenue by product group at sales multiples, plus net cash. Cross-check on the buying ranges: no weight in the value.')
    m.head(ws, 4, ['Product group', 'FY27 base revenue', 'EV / sales low', 'Middle', 'High', 'Value low', 'Value middle', 'Value high', 'Why']); r = 4
    for lab, k, a, b, c, why in [('Assemblies, cameras and modules', 'rev_am', 2.5, 4, 6, 'Leonardo DRS 2.6x, Kratos 3.1x, Mercury 5.6x, nLIGHT 6.8x'), ('Infrared components', 'rev_ir', 1.5, 2.5, 4, 'IPG Photonics 1.7x; own glass deserves more, Syntec Optics 9.2x looks speculative'), ('Visible components', 'rev_vis', .6, 1, 1.5, 'Mature. The China unit sold for 1.0x its outside revenue, paid over five years'), ('Engineering services', 'rev_es', .5, 1, 1.5, 'Contract engineering')]:
        r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 2, '='+m.ref('Base', k, 'fy', 0), 'm')
        for j, v in enumerate((a, b, c)): m.put(ws, r, 3+j, v, 'x', '0000FF'); m.put(ws, r, 6+j, f'={L(3+j)}{r}*$B{r}', 'm')
        m.put(ws, r, 9, why)
    r += 1; m.put(ws, r, 1, 'Net cash and other claims')
    for j in range(3): m.put(ws, r, 6+j, f"={m.val('Base','cash0')}+{m.val('Base','debt0')}+{m.val('Base','oth')}", 'm')
    r += 1; m.put(ws, r, 1, 'Equity value', bold=True)
    for j in range(3): m.put(ws, r, 6+j, f'=SUM({L(6+j)}5:{L(6+j)}{r-1})', 'm', bold=True)
    r += 1; m.put(ws, r, 1, 'Per share', bold=True)
    for j in range(3): m.put(ws, r, 6+j, f"={L(6+j)}{r-1}/{m.named['sh_fd']}", 'px', bold=True)
    ws.column_dimensions['A'].width = 40; ws.column_dimensions['I'].width = 80
    for x in 'BCDEFGH': ws.column_dimensions[x].width = 14

def config():
    H, src = history(); q = H['Q']['2026-09-30']; date, price = market.close('LPTH')
    B = lambda be, ba, bu: {'Bear': be, 'Base': ba, 'Bull': bu}
    gr = lambda x0, g, n=10: [round(x0*(1+g)**i, 3) for i in range(n)]
    ser = []
    def s(k, lab, u, f, v, why, source=JUDG, *seed): ser.append((k, lab, u, f, v, why, source, *seed))
    # ---- Assemblies, cameras and modules, by programme
    s('tc_book', 'Global technology customer: new camera orders', '$m', 'm', B([0, 5, 6, 6, 6, 6, 6, 6, 6, 6, 6], [15, 35, 35, 37, 39, 41, 44, 47, 50, 54, 58], [20, 50, 54, 58, 64, 70, 76, 83, 90, 97, 104]),
      ['Customer gives most new work to a second source. The rest of the backlog still ships, late, into FY29, then about 6 a year is left', 'Orders of about 69 from September 2025 to July 2026 (up to 58.0 in the FY26 backlog increase, plus 11.0 in July) ship over calendar 2026 and 2027, or about 35 a year. Base repeats 35 a year, a little more later', 'About one and a half times the recent pace by FY29, then growing, as counter-drone systems go into volume'], S10K)
    s('tc_conv', 'Global technology customer: share of opening backlog shipped', '%', 'p', B([.28]+[.62]+[.70]*9, [.32, .55, .60, .65]+[.70]*7, [.45, .80]+[.70]*9), ['Well behind schedule', 'All of the opening balance is due by December 2027. An even pace would ship 60% by June 2027, but management expects the second half and later to be heavier. Q1 missed on motors, detectors and outsourced optics, so I run behind the bull. From FY28 the rate reflects orders placed about a year ahead', 'On time, as management says it is confident of doing. The group then ships about 129 in the 12 months to September 2027 against 110.8 of backlog due, and FY27 ends near 109, just above the 106 the finance chief\'s comment implies'], PR)
    s('cu', 'Counter-drone supplier: optical assemblies', '$m', 'm', B([7, 17, 9, 8, 8, 8, 8, 8, 8, 8, 8], [8, 22, 24, 26, 28, 30, 33, 36, 39, 42, 45], [9, 28, 34, 41, 48, 54, 61, 68, 75, 82, 88]),
      ['Ships what is ordered, then demand normalises', 'Orders in hand: 19.3 due by end 2027 and 19.9 due in FY28. I slip about a fifth of it, then grow with the market', 'Management says this could be one of its largest customers'], CUAS)
    s('dr_u', 'Drone camera assemblies shipped (thousands)', 'k', 'm0', B([30, 50, 30, 30, 30, 30, 30, 30, 30, 30, 30], [40, 100, 160, 210, 260, 300, 350, 400, 450, 495, 540], [50, 180, 340, 510, 670, 800, 930, 1060, 1180, 1290, 1380]),
      ['One order of 50,000 and little after it', 'One order of just over 50,000. Capacity just under 10,000 a month, planned to reach several tens of thousands. Management expects repeat orders of 30,000-50,000 about every six months from this customer', 'Two thirds of the 100,000 a month management calls possible later by FY32'], CALL)
    s('dr_p', 'Drone assembly price', '$', 'm0', B([80, 72]+gr(66, -.02, 9), [90, 88]+gr(84, -.025, 9), [100, 98]+gr(96, -.02, 9)), 'Order value is undisclosed. Company range for assemblies is $50 to $500; simple high-volume lens sets should sit near the bottom. Weak evidence', DECK)
    s('sp_s', 'Navy SPEIR: share of full-rate revenue reached', '%', 'p', B([.05, .10, .20, .25, .30, .30, .30, .30, .30, .30, .30], [.07, .20, .35, .50, .60, .68, .74, .80, .85, .90, .90], [.10, .32, .60, .85, 1.05, 1.2, 1.3, 1.35, 1.4, 1.4, 1.4]), 'Sole source with L3Harris, but only one or two cameras had shipped by September 2026 and about five more were due. The company sees 10-20 a year at full rate', DECK)
    s('bo_n', 'Tower cameras delivered', '#', 'n0', B([10, 88, 30, 20, 20, 20, 20, 20, 20, 20, 20], [10, 88, 80, 90, 100, 100, 100, 100, 100, 95, 95], [12, 100, 170, 230, 270, 290, 300, 310, 320, 320, 320]),
      ['No follow-on to the December order', 'December order of 9.8 for summer 2027. The programme covers about 1,100 new towers and later about 1,200 more by 2034, shared among three prime contractors', 'Large share of new towers plus foreign sales'], BORD)
    s('bo_p', 'Price per tower camera', '$m', 'n3', [.10]*2+gr(.102, .015, 9), 'Company range for cooled cameras is $50,000 to $500,000. The order gives no camera count, so 0.10 is a guess', DECK)
    s('ng_u', 'NGSRI: seekers for Lockheed Martin missiles', '#', 'n0', B([0]*11, [0, 50, 300, 900, 1500, 2000, 2500, 3000, 3400, 3700, 3900], [0, 100, 600, 1600, 3000, 4200, 5200, 6200, 7000, 7600, 8000]), 'The November solicitation for a third supplier asks for capacity of about 1,100 missiles a year (11,000 over ten years). It does not say if that is per supplier, and no volume for Lockheed is published. Low-rate readiness is July to September 2028. Base builds to about three and a half times that rate, to include foreign buyers; bull approaches the 10,000 a year the company once named', ARMY)
    s('ng_c', 'NGSRI: LightPath revenue per missile', '$k', 'n2', B([7.5]*11, [7.5]*11, [9]*11), 'Company estimated $5,000 to $10,000 per system in July 2024. The 50-100 a year in its deck therefore needs about 10,000 missiles a year', NG24)
    s('oth', 'Other cooled cameras, seekers and modules, not yet named', '$m', 'm', B([6, 7, 7.5, 8, 9, 10, 11, 12, 13, 13.5, 14], [7.5, 11, 15.5, 20.5, 25.5, 30, 35.5, 41, 47, 53, 59], [8.5, 15, 24, 34, 45, 55, 66, 78, 90, 102, 114]),
      ['Slow growth from a small base', 'Public safety, Air Force counter-drone, industrial cameras, other missile seekers. Seven platforms under design or test. Unnamed work is a real part of growth here and the least supported line', 'Several of the seven platforms go into production'], DECK)
    # ---- Infrared components
    s('ir_c', 'Infrared components: existing business incl. Amorphous Materials', '$m', 'm', B([14.7]+[19, 18.5, 18.5, 19, 19.5, 20, 20.5, 21, 21.5, 22], [15.9]+gr(22.5, .03), [16.8]+gr(24, .045)), 'FY26 21.2; Q1 FY27 4.75, of which 1.1 from Amorphous Materials. Glass melting is the bottleneck', S10Q)
    s('ge_tam', 'Western infrared optics spend open to a germanium substitute', '$m', 'm0', [375]+gr(530, .06), 'Low end of the company range for optics and assemblies (500 in 2026), grown 6% a year', DECK)
    s('ge_sh', 'Share of it won by BlackDiamond glass (new work only)', '%', '0.0%', B([.0005, .002, .003, .004, .004, .005, .005, .005, .005, .005, .005], [.002, .006, .010, .013, .016, .018, .020, .0225, .025, .027, .029], [.004, .012, .020, .028, .035, .040, .046, .052, .057, .062, .066]),
      ['China lifts the ban for good, germanium falls back, buyers stay with what is qualified', 'US rule from December 2027 restricts Chinese germanium in defence purchases, but requalifying a system takes up to two years. Umicore and Schott also sell germanium-free glass', 'Rule is enforced and price stays above $5,000 a kilo'], S10K+'; Pillsbury (secondary)')
    # ---- Visible components
    s('vi_c', 'Visible components after the China sale', '$m', 'm', B([9.6]+gr(12.6, -.015), [10.0]+gr(13.6, .02), [10.3]+gr(14.2, .04)), 'Q1 FY27 was 4.58 including about 1.1 from the China unit. Telecom and industrial lenses; mature', S10Q)
    s('vi_cn', 'China unit sales to outsiders before the sale closed', '$m', 'm', [.37]+[0]*10, 'Closed 30 October 2026, so one month of about 4.5 a year', S10K)
    s('es', 'Engineering services', '$m', 'm', B([2.4]+gr(2.6, 0), [2.8]+gr(4.0, .045), [3.0]+gr(5.0, .08)), 'About 3.2 a year for two years. Navy-funded glass prototype (CLEAR) and seeker design work', S10Q)
    # ---- Costs
    s('v_am', 'Variable cost: assemblies and cameras', '%', 'p', B([.435, .45, .47, .48]+[.485]*7, [.43, .44, .445, .45, .455]+[.46]*6, [.42, .425, .43, .435, .44, .445]+[.45]*5),
      ['Price cuts to keep volume; inventory written down', 'Company gives no margin by group, only that this one is above average. Set so that Q1 FY27 total gross margin comes out at the reported 41.4%. Rises slowly: volume buyers push prices down', 'Own glass and scale offset price cuts'], 'Fitted to '+S10Q)
    s('v_ir', 'Variable cost: infrared components', '%', 'p', B([.44]+[.47]*10, [.42]*2+[.425]*9, [.41]+[.40]*10), 'As above. Weak evidence', 'Fitted to '+S10Q)
    s('v_vis', 'Variable cost: visible components', '%', 'p', B([.48]+[.55]*10, [.47, .49, .50]+[.51]*8, [.47, .48]+[.49]*9), 'The sold China unit now supplies at cost plus 10%, rising to cost plus 30% as the buyer pays', 'China sale agreement, see data/research.md')
    s('v_es', 'Variable cost: engineering', '%', 'p', [.45]*11, 'Mostly engineer time billed to customers', JUDG)
    s('f_mfg', 'Fixed factory cost (cash)', '$m', 'm', B([7.6, 10.6, 10, 8.3]+gr(7.8, .025, 7), [7.8, 12.4, 13.9, 15.4, 16.8, 18.1, 19.6, 21.1, 22.6, 24.1, 25.6], [8.0, 14, 18, 22, 26, 29.5, 33.5, 37.5, 41.5, 45.5, 49]), 'About 2.4 a quarter in Q1 FY27 on my split. New furnaces, larger Dallas building, extra shifts in all sites', JUDG)
    s('rd', 'New product development (cash)', '$m', 'm', B([6.4, 9, 7.5, 5.2]+gr(4.6, .025, 7), [6.6, 10.2, 11.6, 12.9, 14.2, 15.4, 16.9, 18.4, 19.9, 21.4, 22.9], [6.8, 11.5, 14.5, 18, 22, 26, 30.5, 35, 39.5, 44, 48]), 'Q1 FY27 2.04, more than double a year earlier', S10Q)
    s('sg', 'Selling and administration (cash)', '$m', 'm', B([19.2, 27.6, 24.5, 17]+gr(14.8, .025, 7), [19.4, 29, 32, 34.8, 37.3, 39.6, 42.6, 45.6, 48.7, 51.7, 54.6], [19.8, 32.5, 40, 48, 56, 63, 71, 79, 87, 95, 103]),
      ['Kept high through FY28, then cut hard, back towards the FY25 level in real terms', 'Q1 FY27 was 8.05 less 1.80 of stock comp and about 0.2 of depreciation, so 6.05. Management says spending will keep rising', 'Grows with success'], S10Q)
    s('writeoff', 'Inventory write-down and restructuring', '$m', 'm', B([0, 0, 9, 3]+[0]*7, [0]*11, [0]*11), ['Inventory jumped 13.5 in one quarter ahead of deliveries. If the main camera programme ends, part of it is worthless', 'None', 'None'], JUDG)
    s('sbc_pct', 'Stock compensation as % of revenue', '%', 'p', B([.085, .068, .078, .06, .045, .038, .035, .035, .035, .035, .035], [.075, .056, .050, .046, .043, .040, .038, .036, .035, .034, .033], [.070, .050, .042, .037, .034, .032, .030, .029, .028, .027, .027]), 'Q1 FY27 8.7%. Awards already granted cost 6.4 in FY27, 5.9 in FY28 and 4.7 in FY29 before any new grant', A_+'000143774926030106/R20.htm')
    # ---- Capital
    s('capex_core_p', 'Capex as % of revenue', '%', 'p', B([.135, .07, .035, .03]+[.03]*7, [.135, .085, .07, .06, .055, .05, .048, .046, .045, .045, .045], [.15, .10, .08, .07, .06, .055, .05, .048, .046, .045, .045]), 'FY26 6.3 (8.7%), Q1 FY27 2.5. Company says FY27 will exceed FY26. Glass, coating and assembly lines', S10K)
    s('dep_core_r', 'Depreciation rate', '%', 'p', [.195]+[.19]*10, 'Q1 FY27 depreciation of 1.02 on about 20 of net plant', S10Q)
    s('amort_d', 'Amortization of intangibles', '$m a year', 'm', [1.33]+[1.73]*10, 'Company schedule: 1.73 a year to FY31, 8.4 after', A_+'000143774926030106/R57.htm')
    s('cash_yield', 'Interest earned on cash', '%', 'p', [.031, .031, .031]+[.03]*8, 'Net interest income was 0.67 on about 88 of average cash in Q1 FY27: 3.0% a year', PR)
    s('px_index', 'Share price path used when shares are issued (multiple of today)', 'x', 'n2', B([0.791, 0.202, 0.196, 0.186, 0.19, 0.223, 0.232, 0.241, 0.251, 0.261, 0.272], [1.0, 0.743, 0.822, 0.91, 1.005, 1.3, 1.416, 1.542, 1.68, 1.83, 1.993], [1.144, 1.477, 1.901, 2.253, 2.564, 3.475, 3.748, 4.041, 4.358, 4.699, 5.068]), 'Only affects how many shares stock comp and any raise cost. Follows the case\'s own year-5 (FY32) and year-10 (FY37) share prices. New shares sell at the lower of this path and the case\'s own worth, so the sale year holds the average price of all new shares (MultipleCheck tab)')
    s('eq_raise', 'Planned equity raise', '$m', 'm', B([0]+[7.148]*4+[0]*6, [0]+[24.420]*4+[0]*6, [0]+[38.462]*4+[0]*6), ['Takes the count to 1.5 times by FY32, the least the shared rule allows a small loss-maker. Equal sales in FY28 to FY31, at what the case is worth, about $1 a share. The money stays as cash', 'Shares outstanding grew 2.6 times from September 2021 (27.0m) to November 2026 (70.1m). Past companies averaged 1.3 times in five years, so base now reaches 1.3 times by FY32. Equal sales in FY28 to FY31, at the lower of that case\'s share price and its worth. The money stays as cash', 'As base, but 1.2 times, the best fifth of past companies'], '10-K for FY21, cover (0001654954-21-010019), and 10-Q of 10 Nov 2026, cover; https://data.sec.gov/api/xbrl/companyfacts/CIK0000889971.json; screen/frontier/multiples.md')
    for k, lab, v, why in [('ar', 'Receivables', B([.21, .22, .20]+[.19]*8, [.20]*3+[.195]*8, [.20]*11), 'Q1 FY27 19.6%'), ('oca', 'Other current assets', [.035]*11, 'Q1 FY27 3.3%'), ('ap', 'Payables and accrued', B([.145, .13, .12]+[.12]*8, [.15, .14, .135]+[.13]*8, [.15, .145, .14]+[.135]*8), 'Q1 FY27 15% without the earnout and deferred revenue. Payables jumped with the inventory purchase'), ('cl', 'Customer deposits', [.025]*11, 'Q1 FY27 1.9, or 2.5%. No real customer funding here'), ('ocl', 'Other current liabilities', B([.055]*11, [.05, .048, .046]+[.045]*8, [.05, .046, .043]+[.04]*8), 'Payroll and current lease cost')]:
        s(k+'_pct', lab+' as % of revenue', '%', 'p', v, why, S10Q)
    s('inv_pct', 'Inventory as % of revenue', '%', 'p', B([.40, .37, .33, .30]+[.29]*7, [.37, .32, .30, .29]+[.28]*7, [.35, .30, .28]+[.27]*8), 'Q1 FY27 41% after a 13.5 build; 25% at FY26 year end, 35% at FY25. Detector lead times of ten months or more argue against a quick return to 25%', S10Q)
    s('repay_earn', 'Repayment: G5 final earnout, cash part', '$m', 'm', [6.3]+[0]*10, 'Due 1 to 15 January 2027. The engine spreads it over the three quarters', A_+'000143774926036178/R45.htm')
    s('conv_earn', 'Conversion to shares: G5 final earnout, stock part', '$m', 'm', [2.7]+[0]*10, 'Paid in shares, already in the diluted count', A_+'000143774926036178/R45.htm')
    s('rate_old', 'Interest rate: loans and finance leases', '%', 'p', [.055]*11, 'Equipment loan carries 5.20%', S10K)

    c = lambda k, lab, u, f, v, why, so=JUDG: (k, lab, u, f, v, why, so)
    scal = [
        c('prob', 'Probability', '%', 'p', [.35, .45, .20], 'Bear 35%: about half the backlog is one undisclosed customer with deliveries ending in December 2027, and the company has made an operating loss in each of the last six years (FY21 to FY26). Bull 20%: needs repeat camera orders, high drone volume, a Lockheed win and good cost control together'),
        c('wacc', 'Discount rate', '%', 'p', .115, '10-year Treasury 5.03% plus about 6.5 points: small, one-customer risk, no operating profit yet.  Net cash argues against going higher. Same in every case', 'US Treasury 2026-12-23'),
        c('tg', 'Terminal growth', '%', 'p', [.025, .03, .03], 'Nominal economy-like growth or a little less'),
        c('tm', 'Terminal operating margin (after stock comp)', '%', 'p', [.05, .15, .19], 'Teledyne targets about 23% in its imaging segment before some costs; Leonardo DRS earns about 12% EBITDA. A small supplier with a few large buyers should sit between. LightPath today is negative', 'Teledyne Q4 2025 call and Leonardo DRS Q4 2025 release (secondary)'),
        c('ronic', 'Return on new capital after year 10', '%', 'p', [.10, .17, .22], 'How much must be reinvested to grow. Inventory-heavy business: about 0.6 of capital per dollar of revenue'),
        c('tax_rate', 'Tax rate', '%', 'p', .255, 'US federal plus state rate in the tax note', S10Q),
        c('min_tax', 'Minimum annual cash tax (state, foreign)', '$m', 'm', .35, 'FY26 tax charge of 0.3 while making losses', S10K),
        c('dep_cogs', 'Share of depreciation in cost of revenue', '%', 'p', .8, 'Mostly glass, coating and assembly equipment; not disclosed'), c('dep_rnd', 'Share of depreciation in R&D', '%', 'p', .05, 'Not disclosed'),
        c('am_cogs', 'Share of amortization in cost of revenue', '%', 'p', 0, 'Company shows it as a separate operating expense; the model puts it in selling and administration', S10Q), c('sbc_cogs', 'Share of stock comp in cost of revenue', '%', 'p', 0, 'All in selling and administration', S10Q), c('sbc_rnd', 'Share of stock comp in R&D', '%', 'p', 0, 'All in selling and administration', S10Q),
        c('am_ded', 'Share of acquired-intangible amortization that is tax deductible', '%', 'p', 1, 'The tax note shows a deferred tax asset, not a liability, on intangible assets (1.5 at June 2026), so their tax basis is at least as large as book', A_+'000143774926030106/R19.htm'),
        c('min_cash', 'Minimum cash before the model issues shares', '$m', 'm', 20, 'About five months of today\'s cash operating expense'),
        c('nol0', 'Tax losses available at start', '$m', 'm', 42, 'Federal losses at 30 June 2026: 14.0 expire 2027 to 2034, 28.0 do not expire. Company study found no limit so far; a future change of ownership could create one', A_+'000143774926030106/R19.htm'),
        c('other_claims', 'Other claims and assets', '$m', 'm', [-7, 2.5, 2.5], 'Note from the China sale, 4.5 over five years at 4%, marked down for risk. Bear: note not paid and Series G holder demands its 13.4 floor in 2030 instead of converting shares worth about half that', 'China sale agreement; Series G certificate, see data/research.md'),
        c('exit_metric', 'Exit multiple basis (1 = EBITDA before stock comp, 2 = sales)', '#', 'i', [2, 1, 1], 'Bear earns too little for an EBITDA multiple'),
        c('exit_eb5', 'Year-5 EV / EBITDA', 'x', 'x', [8, 16.781, 16.873], 'Base 3.18 and bull 4.55 times sales, written as a multiple of EBITDA. That is the middle of past companies with the same growth, gross margin and operating margin, by the shared formula, times the industry ratio. My own figures were 11.8x and 16.3x, or 2.2 and 4.4 times sales. They are now only a test. How I got my own: peer multiples are on EBITDA after stock comp; this line applies to EBITDA before it, so I convert. After stock comp: base 15x (cameras and assemblies 16.5x on 73% of revenue, infrared components 13x on 18%, the rest 8x on 9%), bull 18.5x (20x on 81%, 15x on 13%, 9x on 6%). Times the share of FY32 EBITDA left after stock comp (79% base, 88% bull) gives 11.8x and 16.3x. Teledyne and Leonardo DRS trade near 19x, L3Harris 14x', 'MultipleCheck tab; screen/frontier/multiples.md; StockAnalysis, see Comps'), c('exit_s5', 'Year-5 EV / sales (bear only)', 'x', 'x', [1.027, 2.5, 4], 'Half of the formula\'s middle at the bear\'s own growth and margins, as for every company that loses money today on sales under $100M. Before 26 December 2026 I used 1.0, near IPG Photonics (1.7) with a cut', 'MultipleCheck tab; screen/frontier/multiples.md'),
        c('exit_eb10', 'Year-10 EV / EBITDA', 'x', 'x', [7, 16.056, 14.989], 'Same formula with FY37 growth and margins: 3.4 and 3.8 times sales', 'MultipleCheck tab; screen/frontier/multiples.md, section 8'), c('exit_s10', 'Year-10 EV / sales (bear only)', 'x', 'x', [1.087, 2, 3], 'Same formula with FY37 numbers, times 0.5'),
        c('div_ps', 'Dividends per share', '$', 'n2', 0, 'None'), c('w_dcf', 'Weight: DCF', '%', 'p', .5, 'Equal weight with the year-5 exit. The exit limits reliance on years 10 and beyond, the DCF limits reliance on a multiple'), c('w_exit', 'Weight: year-5 exit value', '%', 'p', .5, 'As above'), c('w_cust', 'Weight: company-specific method', '%', 'p', 0, 'Not used'),
        c('tc_bk0', 'Global technology customer backlog at 30 September 2026', '$m', 'm', 64, '58.0 at 30 June (stated as the main part of the FY26 increase) plus the 11.0 July order less about 5 shipped in Q1. The 5 is my estimate from UK shipments of 3.9', S10K),
        c('sp_full', 'Navy SPEIR revenue at full rate', '$m', 'm', 15, 'Middle of the company range of 10-20 a year', DECK),
        c('ng_p', 'NGSRI: chance Lockheed Martin wins production volume', '%', 'p', [0, .40, 1], 'Company says 50%, set before the Army opened a third slot in November 2026. Three-way competition with shared volume; Raytheon is the incumbent', DECK+'; '+ARMY)]
    qin = [('ph_am', 'Share of annual revenue: Assemblies and cameras', '%', 'p', [.29, .33, .38, .22, .24, .26, .28, .235, .245, .255, .265], 'Management expects deliveries weighted to the second half of FY27', CALL), ('ph_ir', 'Share of annual revenue: Infrared components', '%', 'p', [.315, .33, .355, .24, .247, .253, .26, .24, .247, .253, .26], 'New glass capacity comes in through the year', JUDG),
           ('ph_vis', 'Share of annual revenue: Visible components', '%', 'p', [.36, .32, .32]+[.25]*8, 'October still includes China', JUDG), ('ph_es', 'Share of annual revenue: Engineering', '%', 'p', [.33, .33, .34]+[.25]*8, 'Even', JUDG)]
    rows = [
        'Assemblies, cameras and modules: named programmes', Row('tc_o', 'Global technology customer: opening backlog', d='={tc_c<}', d0='={s.tc_bk0}', agg=None), Row('tc_rev', 'Global technology customer cameras', d='={tc_o}*{tc_conv}+0.1*{tc_book}', agg=None), Row('tc_c', 'Global technology customer: closing backlog', d='={tc_o}+{tc_book}-{tc_rev}', agg=None),
        Row('dr_rev', 'Drone camera assemblies: units x price', d='={dr_u}*{dr_p}/1000', agg=None), Row('sp_rev', 'Navy SPEIR', d='={sp_s}*{s.sp_full}', agg=None), Row('bo_rev', 'Border and perimeter tower cameras: units x price', d='={bo_n}*{bo_p}', agg=None), Row('ng_rev', 'NGSRI: missiles x content x chance of winning', d='={ng_u}*{ng_c}/1000*{s.ng_p}', agg=None),
        Row('rev_am_d', 'Assemblies, cameras and modules revenue', d='={tc_rev}+{cu}+{dr_rev}+{sp_rev}+{bo_rev}+{ng_rev}+{oth}', ab='seg_am', agg=None, bold=True), Row('tc_sh', 'Largest camera customer, share of group revenue', '%', 'p', d='={tc_rev}/({rev_am_d}+{ir_c}+{ge_tam}*{ge_sh}+{vi_c}+{vi_cn}+{es})', agg=None),
        'Infrared components', Row('ge_rev', 'New BlackDiamond substitution work', d='={ge_tam}*{ge_sh}', agg=None), Row('rev_ir_d', 'Infrared components revenue', d='={ir_c}+{ge_rev}', ab='seg_ir', agg=None, bold=True),
        'Visible components and engineering', Row('rev_vis_d', 'Visible components revenue', d='={vi_c}+{vi_cn}', ab='seg_vis', agg=None, bold=True), Row('rev_es_d', 'Engineering services revenue', d='={es}', ab='seg_es', agg=None, bold=True)]
    costs = [('am', 'Assemblies and cameras, variable', 'cogs', 'am', 'v_am', None), ('ir', 'Infrared components, variable', 'cogs', 'ir', 'v_ir', None), ('vis', 'Visible components, variable', 'cogs', 'vis', 'v_vis', None), ('es', 'Engineering, variable', 'cogs', 'es', 'v_es', None), ('mfg', 'Fixed factory cost', 'cogs', None, None, 'f_mfg'),
             ('rd', 'New product development', 'rnd', None, None, 'rd'), ('sg', 'Selling and administration', 'sga', None, None, 'sg'), ('wo', 'Inventory write-down and restructuring', 'other', None, None, 'writeoff')]
    qs = sorted(H['Q'])[-4:]; ttm_gp = sum(H['Q'][x]['rev']-H['Q'][x]['cogs'] for x in qs); fvq = 15.636+.197-1.283   # earnout charges in the last four quarters
    ttm_ebit = sum(H['Q'][x]['ebit_rep'] for x in qs)+fvq; ttm_da = sum(H['Q'][x]['da'] for x in qs); ttm = sum(H['Q'][x]['rev'] for x in qs)
    SA = 'https://stockanalysis.com/stocks/lpth/forecast/'; FM = 'FMP financial-estimates, 2026-12-24, 2-3 analysts'
    ps = 9.49*4.636910-2.10*.703655-10.53*2.975; no = 4.636910-.703655-2.975
    return dict(ticker='LPTH', name='LightPath Technologies', cur='USD', gaap='US GAAP, fiscal year to 30 June', ppy=4, stub=3, last_actual='2026-09-30', price=round(price, 2), price_date=date, price_src='StockAnalysis daily history, shared/data/raw/px_LPTH.json',
        fy_label=lambda d: f'FY{d:%y}', segments=[('am', 'Assemblies, cameras and modules'), ('ir', 'Infrared components'), ('vis', 'Visible components'), ('es', 'Engineering services')], hist=H, sources=src,
        ppe_classes=[('core', 'Plant and equipment', 'declining')], debt=[('old', 'Loans and finance leases'), ('earn', 'G5 final earnout (January 2027)')],
        globals=[('open_ppe_core', 'Opening PP&E', '$m', q['ppe'], 'm', 'Balance sheet 30 Sep 2026', S10Q), ('open_debt_old', 'Opening debt: loans and finance leases', '$m', q['debt']-9.0, 'm', '0.16 of loans and 1.17 of finance leases', S10Q), ('open_debt_earn', 'Opening debt: G5 earnout', '$m', 9.0, 'm', '6.3 cash and 2.7 stock, fixed by side letter. Reported inside accrued liabilities; moved here', A_+'000143774926036178/R45.htm'), ('cv_carry', 'Converts carried in reported debt (1 = yes)', '#', 1, 'i', 'The 2.7 stock part of the earnout is treated like a convert: shares now, a fixed claim if the price falls', JUDG)],
        scalars=scal, series=ser, qinputs=qin, driver_rows=rows, costs=costs,
        shares=dict(basic=[('Class A shares, 6 Nov 2026 (10-Q cover)', 70.088026, '2026-11-06', S10Q), ('Series G preferred, converts at 2.15 (stated value only)', 3.020037, '2026-10-15', FACT['prefG_asconv']['source_url']), ('Restricted stock units, vested or not', 1.568577, '2026-09-30', FACT['rsu_out']['source_url'])],
            options=[('Older options', .703655, 2.10, FACT['opt_out']['source_url']), ('CEO and CFO performance options', 2.975, 10.53, FACT['opt_perf_ceo']['source_url']), ('Other options (strike backed out of the 9.49 average)', round(no, 6), round(ps/no, 2), FACT['opt_out']['source_url'])], converts=[('G5 earnout, stock part (fixed dollar amount)', 2.7, 6.99, A_+'000143774926036178/R45.htm')],
            notes=['Counting every award with no strike proceeds gives 79.7m. The treasury method is used because most options are struck at 10.53, above the price.', 'Series G: if accrued dividends convert too, add 0.38m shares today, about 1.1m by 2030 and at most about 1.8m by mid 2032. The February 2026 company deck allowed for far more ("potential PIK preferred"). See Stress tab.', 'Many data sites show 70.1m shares and miss about 5.5m.', 'The 1.57m restricted units include about 0.79m not yet vested. Their remaining cost is also in the stock comp forecast, so about 1% of value is counted twice, on the cautious side.']),
        case_story={'Bear': 'The large camera customer gives most new work to a second supplier. The rest of its backlog ships late, into FY29. Drone and tower orders do not repeat. Lockheed loses NGSRI. Germanium gets cheap again. Revenue falls by about a quarter in FY29, inventory is written down and costs are cut a year late.',
            'Base': 'Backlog ships late but ships. The camera customer keeps ordering about 35 a year, the recent pace. Drone lens volume grows several-fold at a low price. NGSRI is counted at a 40% chance. Revenue passes 200 by FY32 and reaches the company target of 300 in FY37, about six years late.',
            'Bull': 'The backlog ships on time. Counter-drone cameras and lenses go into volume, tower orders repeat, Lockheed wins a large NGSRI share and the germanium rule bites. Revenue reaches the company target of 300 a year in FY31, on time.'},
        val_note='Half ten-year cash flow model, half year-5 exit value, in every case. Stock comp is a real cost. The company has almost no debt, so value turns on revenue growth and on how much margin survives volume pricing.', verdict='Watch', extra_tabs={'IndustryPeers': industry, 'MultipleCheck': multcheck, 'SumOfParts': sotp, 'Programmes': programmes, 'Stress': stress},
        frontier=dict(title='the eyes of every machine', story='Drones, robots, vehicles and border towers all need to see heat, and buyers want it made without Chinese germanium. LightPath becomes the main independent Western supplier, from glass to finished camera. In ten years it is as big as FLIR Systems was when Teledyne bought it.',
            rev=1924, rev_why='FLIR Systems revenue in 2020, its last full year on its own (10-K, XBRL). Also about 12% of the 15.7bn thermal camera market forecast for 2034 that LightPath cites (Precedence Research). LightPath had 77 in the last 12 months',
            margin=.20, margin_why='Judgment. FLIR earned 16.5% in 2020 and 17.9% in 2018. A supplier with its own glass and higher volume could do a little better. Bull case is about 19%',
            mult=22, mult_why='Teledyne paid about 8.0bn for FLIR in 2021, or about 25x its 2020 operating profit of 317. I use a little less because defence multiples are high today', my_odds=.05, my_odds_why='Judgment. LightPath makes glass, lenses and cameras but buys in the detectors, the part that does the seeing. The growth needed (about 38% a year for ten years) is faster than any base rate on the ReverseDCF tab, and Teledyne FLIR already holds the position', shares=120,
            shares_why='Base case has 86 in FY37 before share sales. This growth needs about 800 of plant and working capital at 2.3 of revenue per dollar. If half comes from new shares at about 12 to 15 on average, that adds about 30 to 35',
            notes=['Sources: data.sec.gov company facts for FLIR Systems (CIK 354908); Teledyne release of 4 January 2021 (businesswire.com). FLIR took from 2007 (779) to 2020 to add about 1,150 of revenue, so ten years is fast.']),
        reverse=dict(m0=round(ttm_ebit/ttm, 3), m0_why='Last four quarters, without earnout charges', s2c=2.3, s2c_why='Revenue added per dollar of new plant (net of depreciation) and working capital, in line with what the base case needs from FY27 to FY37 (about 2.3)', margins=[.08, .12, .15, .20, .24], verdict=[
            'At a 15% margin, my base-case margin, revenue must grow about 29% a year for ten years and reach about 1.0 billion. At 20% it must still grow about 24% a year.',
            'Base rates from filings: AeroVironment grew about 24% a year for ten years to FY26 (234 to 1,977) with a very large acquisition; nLIGHT about 11% a year from 2016 to 2025; FLIR about 3% a year from 2010 to 2020; LightPath about 3% a year from FY17 to FY25.',
            'The base case grows about 15% a year to FY37 and the bull case about 24%. Today\'s price therefore needs roughly the bull case. That is possible, since the backlog is real, but it is not the likely outcome.']),
        peers=market.peers(['TDY', 'DRS', 'LHX', 'KRMN', 'KTOS', 'MRCY', 'LASR', 'COHR', 'IPGP', 'OPTX', 'ONDS', 'RCAT']), comp_gp=round(ttm_gp, 1), comp_ebitda=round(ttm_ebit+ttm_da, 1), comp_src='Last four quarters. EBITDA after stock comp, without earnout charges',
        guidance=[('Revenue', 'Q2 FY27', None, None, None, '{rev@fq0}', 'm', 'No guidance and no consensus found. A step of about 2 from Q1, after losing two months of China sales', JUDG), ('Revenue', 'FY27', None, None, 104.7, '{rev@fy0}', 'm', 'Consensus needs a bigger rise every quarter than the company has ever managed. See Stress tab. The CFO spoke of growth similar to last year, which would be about 106 if read in dollars', SA), ('Revenue', 'FY28', None, None, 145.6, '{rev@fy1}', 'm', 'I assume part of the camera and lens backlog slips and that new lines fill slowly. FMP average of three analysts', FM),
            ('Gross profit', 'FY27', None, None, 42.5, '{gp@fy0}', 'm', 'Lower revenue; margin is about the same', SA), ('Net income', 'FY27', None, None, -1.1, '{ni@fy0}', 'm', 'Lower revenue on a cost base that is already in place', SA), ('Operating profit', 'FY28', None, None, 10.9, '{ebit@fy1}', 'm', 'The base is about a third below consensus: less revenue on a cost base that is already in place', FM), ('EBITDA after stock comp', 'FY28', None, None, 17.2, '{ebitda@fy1}', 'm', 'FMP EBITDA less FMP operating profit leaves 6.2, about depreciation and amortization alone, so its figure is after stock comp. Two or three analysts', FM), ('Net income', 'FY28', None, None, 8.3, '{ni@fy1}', 'm', 'In line only because of about 2.2 of interest income and almost no tax. Operating profit is the better comparison', FM),
            ('Revenue', 'FY31', 300, None, None, '{rev@fy4}', 'm', 'Company target of more than 300 within five years, given in February 2026. No plan or backlog supports it yet', DECK), ('Gross margin', 'FY28', .40, .45, None, '{gp@fy1}/{rev@fy1}', 'p', 'CFO: margin will start with a four while assemblies exceed half of revenue', CALL)],
        unit_econ=[('Assemblies and cameras cash margin before fixed cost', 'p', '1-{v_am}'), ('Largest camera customer, share of revenue', 'p', '{tc_sh}'), ('Camera customer backlog, year end', 'm', '{tc_c}'), ('Drone assemblies shipped (thousands)', 'm0', '{dr_u}'), ('Fixed cost (factory, development, administration) % of revenue', 'p', '({f_mfg}+{rd}+{sg})/{rev_d}')],
        hist_kpis=[('k_bk', 'Total backlog', 'm'), ('k_ord', 'Implied orders (revenue plus change in backlog)', 'm')],
        summary_notes=['The 29.7 of December 2026 orders is not in the 132.9 backlog. The model counts it in FY28 (counter-drone and tower lines).', 'China unit: assets left on 30 October 2026. No closing accounts exist, so its balances are still in the opening balance sheet. China and Latvia together held about 6% of cash (about 5.0), so the most that could be missing is about 0.07 a share; the sale note is in other claims.'])
