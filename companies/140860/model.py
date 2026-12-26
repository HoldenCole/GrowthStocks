"""Park Systems (KOSDAQ: 140860) model configuration. All money in KRW millions, K-IFRS, calendar years. Last balance sheet 30 September 2026.
Orders, order book and sales run by quarter to the end of 2028 in each case, then a trend by type of tool. The June 2026 bond with warrants is shown as equity in the accounts and as debt here.
Inputs were written down in data/spot_check.md before the first run. Sources: data/research.md, data/processed/*.csv, plus the pages linked below."""
import csv, json, sys
from collections import defaultdict
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'shared/scripts'))
import modelkit
from modelkit import Row, CASES, L
import market, fair_multiple
D0 = Path(__file__).parent/'data'; P = D0/'processed'
FACT = {r['id']: r for r in csv.DictReader(open(P/'facts.csv'))}
DART = 'https://dart.fss.or.kr/dsaf001/main.do?rcpNo='
Q3, H1, AR25, AR24, AR23, BOND, UIW = (DART+x for x in ('20261113001327', '20260814004158', '20260319000022', '20250319001027', '20240320001581', '20260521000500', '20250623000372'))
KIRS = 'https://stock.pstatic.net/stock-research/company/74/20260413_company_700307000.pdf (KIRS, April 2026)'; DAI = 'https://stock.pstatic.net/stock-research/company/15/20260518_company_3269000.pdf (Daishin, May 2026)'
QY = 'https://iconnect007.com/article/151902/park-systems-leads-global-afm-market-for- (QY Research figures)'; SA = 'https://stockanalysis.com/quote/kosdaq/140860/forecast/ (secondary)'
ACT = 'https://www.govinfo.gov/content/pkg/BILLS-119s6088enr/html/BILLS-119s6088enr.htm'; MT = 'https://www.mt.co.kr/stock/2026/06/02/2026060213449659384'
JUDG = 'Judgment'; DOS = 'data/research.md'; SPOT = 'data/spot_check.md'; ORDB = 'data/processed/orders_backlog.csv (DART quarterly reports)'; COMPS = 'StockAnalysis statistics pages, 26 December 2026 (secondary)'; CAL = 'screen/frontier/calibration.csv'
FX = round(1427.52/1.0695)      # won per dollar, ECB 24 December 2026
SEG = [('ind', 'Industrial tools (chip and display plants)'), ('res', 'Research tools (labs)'), ('oth', 'Parts and service')]
K = 1000.

# The shared engine splits a year into quarters with the same shares in every case. Here each quarter follows the case's own order book (row qs). Only this company is touched.
if not getattr(modelkit.Model, '_park_patch', False):
    _core = modelkit.Model.core_rows
    def core_rows(m):
        R = _core(m)
        if m.c['ticker'] == '140860':
            for x in R:
                if not isinstance(x, str) and x.key in {'rev_'+k for k, _ in SEG}: x.q = '={%s_d^}*{qs}/{qs^}' % x.key
        return R
    modelkit.Model.core_rows = core_rows; modelkit.Model._park_patch = True

# ---------------------------------------------------------------- history
QE = {1: '03-31', 2: '06-30', 3: '09-30', 4: '12-31'}
DA = {'FY2022': 3750, 'FY2023': 4674.6, 'FY2024': 6408.0, 'FY2025': 7844.9, 'Q4 2024': 1769.4, 'Q1 2025': 1736.4, 'Q2 2025': 1902.1, 'Q3 2025': 1949.6, 'Q4 2025': 2256.9, 'Q1 2026': 2479.0, 'Q2 2026': 3036.5, 'Q3 2026': 2455.1}      # expense notes; 2022 from KIRS (EBITDA less operating profit)
SB = {'FY2022': 1623, 'FY2023': 820.0, 'FY2024': 1116.2, 'FY2025': 2336.4, 'Q4 2024': 504.0, 'Q1 2025': 380.3, 'Q2 2025': 511.6, 'Q3 2025': 725.3, 'Q4 2025': 719.3, 'Q1 2026': 516.0, 'Q2 2026': 696.2, 'Q3 2026': 642.4}      # cash flow notes; quarters inside a half year split by the operating-cost line
RD = {'FY2023': 12864.6, 'FY2024': 14868.4, 'Q4 2024': 4080.4, 'Q1 2025': 4395.3, 'Q2 2025': 4650.1, 'Q3 2025': 5112.2, 'Q1 2026': 5146.6, 'Q2 2026': 6739.2, 'Q3 2026': 6104.5}      # development line inside operating cost
ORDQ = [r for r in csv.DictReader(open(P/'orders_backlog.csv'))]
def use(p):      # sales by use from the order tables, scaled to reported sales
    if p.startswith('FY') and p != 'FY 2023': y = p[-4:]; R = [r for r in ORDQ if r['period'] in {f'Q{q} {y}' for q in (1, 2, 3, 4)}]
    else: R = [r for r in ORDQ if r['period'] == p]
    o = defaultdict(float)
    for r in R: o[r['use']] += float(r['sales_KRWm'])
    n = defaultdict(float)
    for r in R: n[r['use']] += float(r['new_orders_KRWm'])
    return o, n
def history():
    D = defaultdict(dict); S = []
    for r in csv.DictReader(open(P/'accounts.csv')):
        try: v = float(r['value_KRW'])
        except ValueError: continue
        D[r['period']].setdefault(r['line'], v if 'EPS' in r['line'] else v/1e6); S.append(r)
    H = {'A': {}, 'Q': {}}; g = lambda d, *k: sum(d.get('BS | '+x, 0.0) for x in k)
    def make(p, e):
        d = D[p]; i = lambda k: d.get('IS | '+k, 0.0); c = lambda k: d.get('CF | '+k, 0.0); rev = i('Revenue'); sga = i('Selling, general and administrative expenses'); rd = RD.get(p, 0.0)
        o = {'rev': rev, 'cogs': i('Cost of sales'), 'rnd': rd, 'sga': sga-rd, 'other_opex': 0.0, 'ebit_rep': i('Operating profit'), 'int_exp': 0.0, 'int_inc': i('Profit before tax')-i('Operating profit'), 'tax': i('Income tax expense'), 'ni_rep': i('Net income'), 'da': DA[p], 'sbc': SB[p], 'shares_wtd': None,
             'k_gm': 1-i('Cost of sales')/rev, 'k_em': i('Operating profit')/rev, 'k_ox': sga/rev}
        cfi, cff = c('Cash flow from investing'), c('Cash flow from financing'); cap = -c('Purchase of property, plant and equipment')-c('Purchase of intangible assets'); aq = -c('Purchase of businesses')-c('Purchase of associates')
        eq = c('Cash from share options')+c('Hybrid security issued')*0; dep = c('Purchase of short-term financial products')+c('Sale of short-term financial products')
        o.update(cfo=c('Cash flow from operations'), capex=cap, acq=aq, cfi_oth=cfi+cap+aq, equity_iss=eq, cff_oth=cff-eq, fx=c('Net change in cash')-c('Cash flow from operations')-cfi-cff, dcash_rep=c('Net change in cash'))
        # balance sheet. Bank deposits of 36.0bn sit in 'other current financial assets' at September 2026. The bond (100.0 face, 106.6 in equity, less the 6.6 value of Park's own call right) is moved to debt.
        bondq = {'Q2 2026': 1, 'Q3 2026': 1}.get(p, 0); dp = {'Q3 2026': 36000.0, 'Q2 2026': 22000.0}.get(p, 0.0)
        cash = g(d, 'Cash and cash equivalents', 'Short-term financial products')+dp; ar, inv = g(d, 'Trade and other current receivables'), g(d, 'Inventories'); ca, ta = g(d, 'Current assets'), g(d, 'Total assets')
        ppe, it = g(d, 'Property, plant and equipment'), g(d, 'Intangible assets (goodwill included in filing line)'); gw = GWILL.get(p, 0.0); dv = 6601.0*bondq
        ap = g(d, 'Trade payables') or {'Q1 2025': 9000.0}.get(p, 0.0) or g(d, 'Trade and other current payables'); sd = g(d, 'Current borrowings', 'Current part of long-term borrowings') or g(d, '유동성금융기관차입금(사채제외)'); ld = g(d, 'Long-term borrowings') or g(d, '비유동성금융기관차입금(사채제외)'); lc, ln = g(d, 'Current lease liabilities'), g(d, 'Non-current lease liabilities')
        cl = g(d, 'Current liabilities'); tl = g(d, 'Total liabilities'); eqy = g(d, 'Total equity')
        o.update(cash=cash, ar=ar, inv=inv, oca=ca-cash-ar-inv, ppe=ppe, intang=it-gw, goodwill=gw, onca=ta-ca-ppe-it-dv, ap=ap, cl=0.0, ocl=cl-ap-sd-lc, debt=sd+ld+lc+ln+100000.0*bondq, oncl=tl-cl-ld-ln, equity=eqy-(100000.0+6601.0)*bondq, assets_rep=ta-dv, k_net=cash-sd-ld-lc-ln-100000.0*bondq)
        s, n = use('FY 2023' if p == 'FY2023' else p) if p != 'FY2022' else ({}, {}); t = s.get('total', 0)
        if t: o.update(seg_ind=s['industrial']*rev/t, seg_res=s['research']*rev/t); o['seg_oth'] = rev-o['seg_ind']-o['seg_res']; o['k_ord'] = n['total']
        else: o['k_ord'] = 147249.0
        o['k_bk'] = {'FY2022': 43673.0, 'FY2023': 51921.0}.get(p) or next(float(r['closing_backlog_KRWm']) for r in ORDQ if r['use'] == 'total' and r['period'] == p.replace('FY', 'Q4 ')); o['k_wc'] = (o['ar']+o['inv'])/o['rev'] if p.startswith('FY') else None
        return o
    for y in (2022, 2023, 2024, 2025): H['A'][f'{y}-12-31'] = make(f'FY{y}', f'{y}-12-31')
    for y, q in ((2024, 4), (2025, 1), (2025, 2), (2025, 3), (2025, 4), (2026, 1), (2026, 2), (2026, 3)): H['Q'][f'{y}-{QE[q]}'] = make(f'Q{q} {y}', '')
    src = [(r['line'].split(' | ')[-1], r['line'][:2], r['period_end'], round(float(r['value_KRW'])/1e6, 1), r['page'], r['period'], r['source_url'], '2026-12-26') for r in S if r['period_end'] >= '2025' and r['line'].isascii()]
    src += [(r['description'], '', r['period_or_asof'], f"{r['value']} {r['unit']}", k, r['type'], r['source_url'], '2026-12-26') for k, r in FACT.items()]
    return H, src
GWILL = {'Q3 2026': 22083.6, 'FY2025': 23028.8, 'Q4 2025': 23028.8}      # goodwill is named apart only in these notes; it sits inside intangibles in the others

# ---------------------------------------------------------------- extra tabs
BL = '0000FF'
def wid(ws, a, rest, n=16):
    ws.column_dimensions['A'].width = a
    for j in range(2, n): ws.column_dimensions[L(j)].width = rest
def sc(m, n, k): return f'{n}!$D${m.sr[k]}'
def industry(m, ws):
    m.X = getattr(m, 'X', {}); m.title('IndustryPeers', 'Industry ratio: what rivals sell for today, against the shared formula', 'Seven makers of tools that measure chips or surfaces, named in the research before any ratio was seen. Growth is what analysts expect.')
    m.head(ws, 4, ['Peer', 'EV / sales', 'Growth this year', 'Growth next year', 'Gross margin', 'Operating margin', 'Formula', 'Ratio', 'Source and note']); q = lambda x, a, b: f'MAX({a},MIN({b},{x}))'
    rows = list(csv.reader(open(P/'industry_peers.csv')))[1:]; n = len(rows)
    for i, x in enumerate(rows):
        r = 5+i; m.put(ws, r, 1, x[0]); [m.put(ws, r, 2+j, float(v), 'n2' if j == 0 else 'p1', BL) for j, v in enumerate(x[1:6])]
        m.put(ws, r, 7, f"=MIN(12,1.55*EXP(2.4*({q(f'C{r}',-.2,.6)}+2*{q(f'D{r}',-.2,.6)})/3+1.5*({q(f'E{r}',.2,.7)}-0.2)+1.75*{q(f'F{r}',0,.3)}))", 'n2'); m.put(ws, r, 8, f"={q(f'B{r}',.2,40)}/G{r}", 'n2'); m.put(ws, r, 9, x[6]+', opened '+x[7]+'. '+x[8])
    r = 6+n; m.put(ws, r, 1, 'Middle ratio', bold=True); m.put(ws, r, 8, f'=MEDIAN(H5:H{4+n})', 'n2', bold=True); m.put(ws, r+1, 1, 'Times this, for every sale multiple (power one third)', bold=True); m.put(ws, r+1, 8, f'=MAX(0.5,MIN(2,H{r}))^(1/3)', 'n3', bold=True); m.X['ratio_x'] = f'IndustryPeers!$H${r+1}'
    m.checks.append(('IndustryPeers: the ratio is the one from fair_multiple.py', f'=ABS(IndustryPeers!H{r}-{fair_multiple.peers(P/"industry_peers.csv")[0]:.6f})<0.005'))
    r += 3; m.sec(ws, r, 'Did the formula fit in the past? 40 year-ends, with the growth that really followed', 9); r += 1; m.head(ws, r, ['Company and year', 'EV / sales', 'Growth that year', 'Growth next year', 'Gross margin', 'Operating margin', 'Formula', 'Ratio', 'Forward price / earnings']); a = r+1
    H_ = list(csv.DictReader(open(P/'multiple_history.csv')))
    for i, x in enumerate(H_):
        r = a+i; m.put(ws, r, 1, f"{x['name']}, {x['fiscal year']}"+(' (next year unknown)' if x['note'] else ''))
        for j, k in enumerate(('EV/sales', 'growth that year', 'growth next year', 'gross margin', 'operating margin')): m.put(ws, r, 2+j, float(x[k]), 'n2' if j == 0 else 'p1', BL)
        m.put(ws, r, 7, f"=MIN(12,1.55*EXP(2.4*({q(f'C{r}',-.2,.6)}+2*{q(f'D{r}',-.2,.6)})/3+1.5*({q(f'E{r}',.2,.7)}-0.2)+1.75*{q(f'F{r}',0,.3)}))", 'n2'); m.put(ws, r, 8, f'=B{r}/G{r}', 'n2'); m.put(ws, r, 9, float(x['forward PE']) if x['forward PE'] not in ('', 'None') else 'n/a', 'n1', BL)
    z = a+len(H_)-1; pk = [i for i, x in enumerate(H_) if x['name'] == 'Park Systems']; p0, p1 = a+pk[0], a+pk[-1]; r = z+2
    for lb, f, i, fm in [('Middle ratio, seven rivals', f'=MEDIAN(H{a}:H{p0-1})', f'=MEDIAN(I{a}:I{p0-1})', 'n2'), ('Middle ratio, Park itself', f'=MEDIAN(H{p0}:H{p1})', f'=MEDIAN(I{p0}:I{p1})', 'n2')]: m.put(ws, r, 1, lb, bold=True); m.put(ws, r, 8, f, fm, bold=True); m.put(ws, r, 9, i, 'n1', bold=True); m.X['hist_'+('p' if 'Park' in lb else 'r')] = f'IndustryPeers!$H${r}'; m.X['pe_'+('p' if 'Park' in lb else 'r')] = f'IndustryPeers!$I${r}'; r += 1
    m.put(ws, r, 1, 'Middle EV / sales, Park itself'); m.put(ws, r, 2, f'=MEDIAN(B{p0}:B{p1})', 'n2'); m.X['own_ev'] = f'IndustryPeers!$B${r}'; ws.column_dimensions['A'].width = 48; ws.column_dimensions['I'].width = 24
    for c in 'BCDEFGH': ws.column_dimensions[c].width = 14
def exittest(m, ws):
    m.title('ExitTest', 'Which multiple does Park get in 2031, and does the answer change with it?', 'The rule (shared/MODEL_GUIDE.md): 1.55 x e^(2.4 x growth + 1.5 x (gross margin - 20%) + 1.75 x operating margin), times the industry ratio to the power one third. The bear takes 0.8 of it. It explains about a third of the spread in past prices.')
    R = lambda n, k, y: m.ref(n, k, 'fy', y); F = lambda v, a, b: f'MIN({b},MAX({a},{v}))'; r = 4
    for y in (5, 10):
        q = r; z = min(y+1, 10); m.head(ws, r, [f'{2026+y}, times sales', *CASES, 'How'])
        rows = [('Sales growth that year', lambda n, c: f"{R(n,'rev',y)}/{R(n,'rev',y-1)}-1", 'p1', 'Counts one third'), ('Sales growth the year after', lambda n, c: f"{R(n,'rev',z)}/{R(n,'rev',z-1)}-1", 'p1', 'Counts two thirds' if y < 10 else 'No year eleven, so the same year again'), ('Gross margin', lambda n, c: f"{R(n,'gp',y)}/{R(n,'rev',y)}", 'p1', 'Full cost, as reported'), ('Operating margin after stock pay', lambda n, c: f"{R(n,'ebit',y)}/{R(n,'rev',y)}", 'p1', 'All development is expensed by Park, so no change is needed'),
            ('Middle of past companies like it', lambda n, c: f"MIN(12,1.55*EXP(2.4*({F(f'{c}{q+1}',-.2,.6)}+2*{F(f'{c}{q+2}',-.2,.6)})/3+1.5*({F(f'{c}{q+3}',.2,.7)}-0.2)+1.75*{F(f'{c}{q+4}',0,.3)}))", 'n2', 'shared/scripts/fair_multiple.py'), ('Industry ratio to the power one third', lambda n, c: m.X['ratio_x'], 'n3', 'IndustryPeers tab'), ('Share of it used', lambda n, c: '0.8' if n == 'Bear' else '1', 'n2', 'Bear 0.8'),
            ('The rule', lambda n, c: f'{c}{q+5}*{c}{q+6}*{c}{q+7}', 'n2', ''), ('Used', lambda n, c: sc(m, n, f'exit_s{y}'), 'n2', 'Input, two decimals'), ('Same, times next year\'s operating profit after tax', lambda n, c: f"{c}{q+9}*{R(n,'rev',y)}/({R(n,'ebit',z)}*(1-{sc(m,n,'tax_rate')}))", 'x', 'Rivals today 22.3 times next year\'s profit. Middle of their last five year-ends: 27')]
        for i, (lb, f, fmt, w) in enumerate(rows): m.put(ws, q+1+i, 1, lb, bold=lb in ('Used', 'The rule')); [m.put(ws, q+1+i, 2+j, '='+f(n, L(2+j)), fmt, bold=lb == 'Used') for j, n in enumerate(CASES)]; m.put(ws, q+1+i, 5, w)
        m.checks.append((f'ExitTest: the {2026+y} multiple used is the rule in every case', '=AND('+','.join(f'ABS(ExitTest!{c}{q+8}-ExitTest!{c}{q+9})<0.011' for c in 'BCD')+')'))
        if y == 5: m.X.update({f'use_{n}': f'ExitTest!${c}${q+9}' for n, c in zip(CASES, 'BCD')}); m.X.update({f'pe_{n}': f'ExitTest!${c}${q+10}' for n, c in zip(CASES, 'BCD')})
        r = q+len(rows)+2
    # candidates, live
    m.sec(ws, r, 'The word at each candidate multiple. Only the 2031 price changes here. The WhatIf tab reruns the whole model, so its figures differ a little', 14); r += 1
    m.head(ws, r, ['Multiple in 2031', 'Bear x sales', 'Base x sales', 'Bull x sales', 'Bear value', 'Base value', 'Bull value', 'Weighted value', 'Start buying from', 'to', 'Price over the top', 'Word']); a = r+1
    nop = lambda n: f"{R(n,'ebit',6)}*(1-{sc(m,n,'tax_rate')})/{R(n,'rev',5)}"; G = m.G
    C = [('A. The rule (used)', [f"={sc(m,n,'exit_s5')}" for n in CASES]), ('B. Rivals today: 22.3 times next year\'s operating profit after tax', [f'=22.3*{nop(n)}' for n in CASES]), ('C. Park\'s own middle of five years: 27.5 times', [f'=27.5*{nop(n)}' for n in CASES]), ('D. Slow growing rivals: Bruker and Oxford, 3.2 times sales', ['=3.16']*3), ('E. Park today, 5.2 times sales, bear 0.8 of it', ['=5.23*0.8', '=5.23', '=5.23']), ('F. Park\'s own middle of five year-ends, 8.1 times sales, bear 0.8 of it', [f"={m.X['own_ev']}*0.8", f"={m.X['own_ev']}", f"={m.X['own_ev']}"]), ('H. Second reader: five rivals, 2015 to 2025, profit and sales averaged', ['=2.5', '=4.4', '=7.7']), ('G. The rule without the industry ratio', [f"={sc(m,n,'exit_s5')}/{m.X['ratio_x']}" for n in CASES])]
    for i, (lb, x) in enumerate(C):
        r = a+i; m.put(ws, r, 1, lb, bold=i == 0); [m.put(ws, r, 2+j, v, 'n2', None if '!' in v else BL) for j, v in enumerate(x)]
        p5 = lambda n, c, k: f"MAX(0.01,({k}*{c}{r}*{R(n,'rev',5)}+{R(n,'cash',5)}-{R(n,'debt',5)}+{sc(m,n,'other_claims')})/{R(n,'sh',5)})"
        val = lambda n, c, k: f"({sc(m,n,'w_dcf')}*{m.val(n,'dcf')}+{sc(m,n,'w_exit')}*{p5(n,c,k)}/(1+{sc(m,n,'wacc')})^{m.val(n,'y5')})"
        for j, n in enumerate(CASES): m.put(ws, r, 5+j, '='+val(n, 'BCD'[j], 1), 'px')
        W = lambda f, k: '+'.join(f"{sc(m,n,'prob')}*{f(n,'BCD'[j],k)}" for j, n in enumerate(CASES))
        m.put(ws, r, 8, '='+W(val, 1), 'px', bold=True); m.put(ws, r, 9, f"=MIN({W(val, G['zl'])},J{r}*(1-{G['mos']}))", 'px'); m.put(ws, r, 10, f"=MIN({W(val, G['zh'])},({W(p5, 1)})/(1+{G['zr']})^{m.val('Base','y5')})", 'px'); m.put(ws, r, 11, f"={G['price']}/J{r}-1", 'p')
        m.put(ws, r, 12, f"=IF({G['price']}<=I{r},\"Buy more\",IF({G['price']}<=J{r},\"Start buying\",IF({G['price']}<=1.25*J{r},\"Watch\",\"Avoid\")))", bold=True); m.X[f'cand{i}'] = r
    m.checks.append(('ExitTest: candidate A gives the model\'s own weighted value', f"=ABS(ExitTest!H{a}-({'+'.join(sc(m,n,'prob')+'*'+m.val(n,'val') for n in CASES)}))<1"))
    r = a+len(C)+1; m.head(ws, r, ['Shares at the end of 2031 over today', *CASES, 'How']); [m.put(ws, r+1, 2+j, f"={R(n,'sh',5)}/{m.named['sh_fd']}", 'n2', bold=True) for j, n in enumerate(CASES)]; m.put(ws, r+1, 1, 'Growth in the share count, times'); m.put(ws, r+1, 5, 'Own record: 6.95M in 2021, 6.96M now. Past companies: 1.3 in the middle, 1.2 for the best fifth')
    [m.put(ws, r+2, 2+j, f"={m.val(n,'p5')}/{G['price']}", 'n2') for j, n in enumerate(CASES)]; m.put(ws, r+2, 1, 'Share price at the end of 2031 over today'); m.put(ws, r+2, 5, 'Bear: the worst 40% of past earning companies were worth 0.68 to 0.77 of the start')
    m.put(ws, r+3, 1, 'Price the 2031 shares are sold at'); m.put(ws, r+4, 1, 'What the case itself is worth in 2031'); [(m.put(ws, r+3, 2+j, f"={R(n,'px',5)}", 'px'), m.put(ws, r+4, 2+j, f"={m.val(n,'val')}*(1+{sc(m,n,'wacc')})^5", 'px')) for j, n in enumerate(CASES)]
    m.put(ws, r+5, 1, 'Year-five price over cash flow value, both in today\'s money'); [m.put(ws, r+5, 2+j, f"={m.val(n,'pvexit')}/{m.val(n,'dcf')}", 'n2') for j, n in enumerate(CASES)]
    m.checks.append(('ExitTest: bear shares are not sold above what the case is worth', f'=ExitTest!B{r+3}<ExitTest!B{r+4}*1.015')); wid(ws, 66, 14)
def backlog(m, ws):
    m.title('Backlog', 'Is the order book real demand, or late shipments?', 'KRW billion. Year-end figures from ten annual reports on DART (data/processed/backlog_history.csv). Orders = sales plus the change in the book.')
    R_ = list(csv.DictReader(open(P/'backlog_history.csv'))); m.head(ws, 4, ['Year', *[int(x['year']) for x in R_]])
    lab = ['Sales', 'Order book at year end', 'Orders', 'Change in the book', 'Growth in sales that year', 'Growth in sales the year after', 'Book / next year\'s sales', 'Book on the report date in March']
    for i, x in enumerate(lab): m.put(ws, 5+i, 1, x, bold=i in (1, 5))
    n = len(R_)
    for j, x in enumerate(R_):
        c, b, d = L(2+j), L(1+j), L(3+j); m.put(ws, 5, 2+j, float(x['sales_KRWbn']), 'n1', BL); m.put(ws, 6, 2+j, float(x['year_end_backlog_KRWbn']), 'n1', BL, bold=True)
        if j: m.put(ws, 7, 2+j, f'={c}5+{c}6-{b}6', 'n1'); m.put(ws, 8, 2+j, f'={c}6/{b}6-1', 'p'); m.put(ws, 9, 2+j, f'={c}5/{b}5-1', 'p')
        if j < n-1: m.put(ws, 10, 2+j, f'={d}5/{c}5-1', 'p', bold=True); m.put(ws, 11, 2+j, f'={c}6/{d}5', 'n2')
        if x['backlog_on_report_date_in_March_KRWbn']: m.put(ws, 12, 2+j, float(x['backlog_on_report_date_in_March_KRWbn']), 'n1', BL)
    r = 14
    for t in ('The book doubled twice, in 2018 and 2022. Sales the next year rose 24% and 16%. So the orders were real, but growth was never near the build.', 'The book was worth 0.13 to 0.25 of the next year\'s sales until 2021 and 0.30 since. Tools take longer to ship. That part of the build is not growth.'): m.put(ws, r, 1, t, italic=True); r += 1
    r += 1; m.sec(ws, r, 'By quarter: how much of the book and new orders was shipped', 14); r += 1; T = [x for x in ORDQ if x['use'] == 'total' and x['period'].startswith('Q')]; m.head(ws, r, ['', *[x['period'] for x in T]]); a = r
    for i, lb in enumerate(('Opening book', 'New orders', 'Sales', 'Closing book', 'Share shipped')): m.put(ws, a+1+i, 1, lb, bold=i == 4)
    for j, x in enumerate(T):
        c = L(2+j)
        for i, k in enumerate(('opening_backlog_KRWm', 'new_orders_KRWm', 'sales_KRWm', 'closing_backlog_KRWm')): m.put(ws, a+1+i, 2+j, float(x[k])/1000, 'n1', BL)
        m.put(ws, a+5, 2+j, f'={c}{a+3}/({c}{a+1}+{c}{a+2})', 'p', bold=True)
    m.put(ws, a+6, 1, 'Each quarter of 2026 shipped less of the book than the same quarter of 2025. The book is stated at the closing rate, so Q3 orders look about 8 to 13bn too low and Q1 and Q2 about 4bn too high.', italic=True); r = a+8
    for n_ in CASES:
        m.head(ws, r, [f'{n_} case, KRW million', *[m.ql(d) for d in m.fq], '', 'FY26 (orders: Q4 only)', *m.fyl[1:3]])
        for k, lb in (('oc', 'Orders from China, yearly (my estimate of the split)'), ('ow', 'Orders from everywhere else, yearly'), ('od', 'All orders'), ('qs', 'Sales'), ('bk', 'Order book at the end'), ('ebit', 'Operating profit')):
            r += 1; m.put(ws, r, 1, lb, bold=k in ('qs', 'bk')); [m.put(ws, r, 2+i, '='+m.ref(n_, k, 'fq', i), 'm0') for i in range(m.nq) if k not in ('oc', 'ow')]; [m.put(ws, r, 12+y, '='+m.ref(n_, k, 'fy', y), 'm0') for y in range(3)]
        r += 1; m.put(ws, r, 1, 'Share shipped'); [m.put(ws, r, 2+i, f"={L(2+i)}{r-3}/({L(2+i)}{r-3}+{L(2+i)}{r-2})", 'p') for i in range(m.nq)]
        m.put(ws, r+1, 1, 'Year-end book / next year\'s sales'); m.put(ws, r+1, 12, f"={m.ref(n_,'bk','fq',0)}/{m.ref(n_,'rev','fy',1)}", 'n2'); m.put(ws, r+1, 13, f"={m.ref(n_,'bk','fq',4)}/{m.ref(n_,'rev','fy',2)}", 'n2'); r += 3
    wid(ws, 52, 11, 18)
PASTC = [('Chip equipment sales, world', -.07, -.013, DOS+' (SEMI)'), ('Nova', -.104, -.0925, 'https://stockanalysis.com/stocks/nvmi/financials/ ; FMP income statements'), ('Onto', None, -.188, 'https://stockanalysis.com/stocks/onto/financials/'), ('Camtek', None, -.0172, 'https://stockanalysis.com/stocks/camt/financials/'), ('Park Systems', .243, .163, AR23)]
def cyclechina(m, ws):
    m.title('CycleChina', 'How deep is the downturn, and what does China cost?', 'The bear holds both. Every case has one weak year before 2031.')
    m.head(ws, 4, ['Sales in the last two slow years', '2019', '2023', 'Source'])
    for i, (a, b, c, s) in enumerate(PASTC): m.put(ws, 5+i, 1, a); m.put(ws, 5+i, 2, b if b is not None else 'n/a', 'p', BL); m.put(ws, 5+i, 3, c, 'p', BL); m.put(ws, 5+i, 4, s)
    m.put(ws, 10, 1, 'Average of the three rivals in 2023', bold=True); m.put(ws, 10, 3, '=AVERAGE(C6:C8)', 'p', bold=True)
    m.head(ws, 12, ['Sales growth by case', *m.fyl])
    for i, n in enumerate(CASES):
        m.put(ws, 13+i, 1, n); m.put(ws, 13+i, 2, f"={m.ref(n,'rev','fy',0)}/205613-1", 'p'); m.put(ws, 13+i, 3, f"={m.ref(n,'rev','fy',1)}/{m.ref(n,'rev','fy',0)}-1", 'p'); [m.put(ws, 13+i, 2+y, f"={m.ref(n,'rev','fy',y)}/{m.ref(n,'rev','fy',y-1)}-1", 'p') for y in range(2, m.Y)]
    m.sec(ws, 18, 'The bear in 2028, taken apart', 8); r = 19
    for lb, f, fm, w in [('Mainland China, share of sales now', .26, 'p', 'KIRS says 30%, next to 47.2% for Greater China. That is of overseas sales. Of all sales it is 41.0% and 26%'), ('China orders in 2028 over the twelve months to September 2026', f"={m.ref('Bear','oc','fy',2)}/(0.26*255931)", 'p', 'Bear input: down by more than half'), ('Orders lost in China, share of all orders', '=B19*(1-B20)', 'p', ''), ('Orders elsewhere in 2028 over the same twelve months', f"={m.ref('Bear','ow','fy',2)}/(0.74*255931)", 'p', 'The downturn: -14%, more than rivals lost on average in 2023'), ('Bear sales in 2028 over sales of the last twelve months', f"={m.ref('Bear','rev','fy',2)}/211127", 'p', 'Park\'s own sales never fell in a slow year, so this is harsher than its record')]: m.put(ws, r, 1, lb); m.put(ws, r, 2, f, fm, None if isinstance(f, str) else BL); m.put(ws, r, 3, w); r += 1
    r += 1; m.sec(ws, r, 'The export law: what is known on 26 December 2026', 8)
    for a, b in [('Status', 'S. 6088 passed Congress on 21 December and went to the President. I found no signing. Enrolled text: '+ACT), ('Rule 1', 'Listed key tools, for all of China. Needle microscopes are not named. The list comes 90 days after signing'), ('Rule 2, which matters here', 'Every item with any US content, or with chips made with US technology, is refused at covered plants, listed or not. Servicing needs a license. Section 3(b)(1)(B), 3(c)(1)(C), 3(c)(2), definitions in 3(k)'), ('Covered plants', 'Chinese-owned plants for advanced chips, Chinese-owned plants under US limits on 1 October 2026, and restricted Chinese makers of chip tools'), ('Clock', '150 days after signing, and one delay of up to 90 days. It binds countries that make key tools. Asia Economy names South Korea'), ('My odds (judgment)', '60% that Park is stopped at such plants. They hold one third of its Chinese orders. Together 20% of Chinese orders, from 2028, in base and bull. The bear loses 61%'), ('Not known', 'Which Chinese plants buy from Park, and how much US content is in its tools'), ('Other sizes', 'See the WhatIf tab')]: r += 1; m.put(ws, r, 1, a); m.put(ws, r, 2, b)
    wid(ws, 62, 12)
COSTS = [('Staff pay, pensions, benefits', 38603, 30183, 12550, 10428, 'Pay alone: +28% in nine months, +6.5% in Q3. But benefits more than doubled in Q3. Staff 611 at the end of 2025, 659 now'), ('Development', 17990, 14158, 6105, 5112, 'Still rising. New tools for packaging and masks'), ('Depreciation', 5157, 3515, 1470, 1230, 'New head office, in use since March. Q3 is the full rate'), ('Fees', 4450, 2623, 1241, 753, 'Held purchase and bond work (my reading)'), ('Sales commissions', 3202, 3891, 1311, 429, 'Paid to agents in China and India. They follow sales'), ('Travel, freight, supplies, adverts, bad debts, stock pay, other', 16895, 12367, 6553, 4503, 'Mostly follow activity')]
def costs(m, ws):
    m.title('Costs', 'Which costs stop growing?', 'KRW million. Q3 2026 report, note on selling and administrative costs. '+Q3); m.head(ws, 4, ['', '9M 2026', '9M 2025', 'More', 'Growth', 'Q3 2026', 'Q3 2025', 'Growth in Q3', 'Reading'])
    for i, (a, b, c, d, e, w) in enumerate(COSTS): r = 5+i; m.put(ws, r, 1, a); [m.put(ws, r, k, v, 'm0', BL) for k, v in ((2, b), (3, c), (6, d), (7, e))]; m.put(ws, r, 4, f'=B{r}-C{r}', 'm0'); m.put(ws, r, 5, f'=B{r}/C{r}-1', 'p'); m.put(ws, r, 8, f'=F{r}/G{r}-1', 'p'); m.put(ws, r, 9, w)
    r = 11; m.put(ws, r, 1, 'All running costs', bold=True)
    for c in 'BCDFG': m.put(ws, r, ' ABCDEFG'.index(c), f'=SUM({c}5:{c}10)', 'm0', bold=True)
    m.put(ws, r, 5, '=B11/C11-1', 'p', bold=True); m.put(ws, r, 8, '=F11/G11-1', 'p', bold=True); m.put(ws, 12, 1, 'Gross profit'); [m.put(ws, 12, k, v, 'm0', BL) for k, v in ((2, 104670), (3, 100488), (6, 41288), (7, 31089))]; m.put(ws, 12, 4, '=B12-C12', 'm0'); m.put(ws, 12, 5, '=B12/C12-1', 'p'); m.put(ws, 12, 8, '=F12/G12-1', 'p')
    m.checks.append(('Costs: the lines add up to the printed total', '=ABS(Costs!B11-86297)<2'))
    m.head(ws, 14, ['Running costs, % of sales', 2021, 2022, 2023, 2024, 2025, '9M 2026']); m.put(ws, 15, 1, 'Sales growth'); [m.put(ws, 15, 2+j, v, 'p', BL) for j, v in enumerate((.197, .461, .163, .209, .174, .037))]; m.put(ws, 16, 1, 'Running costs / sales'); [m.put(ws, 16, 2+j, v, 'p', BL) for j, v in enumerate((.436, .392, .448, .432, .459, .559))]; m.put(ws, 17, 1, 'Operating margin', bold=True); [m.put(ws, 17, 2+j, v, 'p1', BL) for j, v in enumerate((.206, .262, .190, .220, .205, .119))]
    m.put(ws, 18, 1, 'The best year, 2022: sales rose 46% and running costs fell to 39% of them. In 2023 the hiring came and the margin fell back to 19%. It was a peak, not a level.', italic=True); r = 20
    m.head(ws, r, ['Running costs, % of sales', *m.fyl])
    for n in CASES:
        r += 1; m.put(ws, r, 1, n); [m.put(ws, r, 2+y, f"=({m.ref(n,'rnd','fy',y)}+{m.ref(n,'sga','fy',y)})/{m.ref(n,'rev','fy',y)}", 'p') for y in range(m.Y)]
        r += 1; m.put(ws, r, 1, '   operating margin', bold=True); [m.put(ws, r, 2+y, f"={m.ref(n,'ebit','fy',y)}/{m.ref(n,'rev','fy',y)}", 'p1', bold=True) for y in range(m.Y)]
    wid(ws, 58, 12)
def bond(m, ws):
    m.title('Bond', 'The ₩100B bond with warrants of 8 June 2026', 'KRW million. '+BOND); r = 3
    for a, b in [('Holders', 'Kiwoom Securities 50,000 and a private equity fund 50,000'), ('Price for new shares', '₩267,747. 373,486 shares, 5.4% of those outstanding. From June 2027 to May 2056. The price does not fall with the market. It can fall if Park sells shares below it'), ('How holders pay', 'With the bond itself. It cannot be split from the right to new shares. So the debt goes, shares come, and Park gets no new cash'), ('Interest', 'None for three years. From 9 June 2029 the promised return becomes 3% a year, compounded back to the first day. It goes up one point every year after'), ('Who can end it', 'Holders cannot ask for the money back. Park may repay from 8 June 2029, every three months'), ('Park\'s call right', 'It may buy back up to 20% of the bond at face value until June 2029. A small help in the bull, not counted'), ('Use', '40,000 for plant, 40,000 for buying companies, 20,000 for running costs'), ('In the accounts', 'Equity of 106,601, and an asset of 6,601 for the call right. Here: debt of 100,000')]: r += 1; m.put(ws, r, 1, a); m.put(ws, r, 2, b)
    r += 2; m.head(ws, r, ['What it costs to repay', 'June 2029', 'June 2030', 'June 2031', 'June 2032']); m.put(ws, r+1, 1, 'Promised return a year'); [m.put(ws, r+1, 2+j, v, 'p', BL) for j, v in enumerate((0, .03, .04, .05))]; m.put(ws, r+2, 1, 'Amount to repay', bold=True); [m.put(ws, r+2, 2+j, f'=100000*(1+{L(2+j)}{r+1})^{3+j}', 'm0', bold=True) for j in range(4)]; m.put(ws, r+3, 1, 'First day is free. One year late costs about 12,600. So Park has a strong reason to repay on time. Read from the terms; the company has not said what it will do.', italic=True)
    r += 5; m.head(ws, r, ['By case', *CASES])
    for lb, f, fm in [('Share price path, middle of 2029', lambda n: f"=({m.ref(n,'px','fy',2)}*{m.ref(n,'px','fy',3)})^0.5", 'px'), ('Repaid in cash in 2029', lambda n: '='+m.ref(n, 'repay_bond', 'fy', 3), 'm0'), ('Turned into shares in 2029', lambda n: '='+m.ref(n, 'conv_bond', 'fy', 3), 'm0'), ('New shares, thousand', lambda n: f"={m.ref(n,'conv_bond','fy',3)}/{sc(m,n,'cp_bond')}*1000", 'n1'), ('Cash at the end of 2029', lambda n: '='+m.ref(n, 'cash', 'fy', 3), 'm0'), ('All debt at the end of 2029', lambda n: '='+m.ref(n, 'debt', 'fy', 3), 'm0'), ('Lowest cash in any year to 2031', lambda n: f"=MIN({','.join(m.ref(n,'cash','fy',y) for y in range(6))})", 'm0')]: r += 1; m.put(ws, r, 1, lb); [m.put(ws, r, 2+j, f(n), fm) for j, n in enumerate(CASES)]
    m.checks.append(('Bond: holders pay with the bond. Debt falls, shares rise, no cash comes in', '=AND('+','.join(f"ABS({m.ref(n,'cash','fy',3)}-{m.ref(n,'cash','fy',2)}-{m.ref(n,'fcf','fy',3)}-({m.ref(n,'debt','fy',3)}-{m.ref(n,'debt','fy',2)}+{m.ref(n,'conv_bond','fy',3)}-{m.ref(n,'draw_lease','fy',3)}+{m.ref(n,'repay_lease','fy',3)}))<1" for n in CASES)+')'))
    m.checks.append(('Bond: new shares only where the price path stands above 267,747', '=AND('+','.join(f"OR({m.ref(n,'conv_bond','fy',3)}=0,({m.ref(n,'px','fy',2)}*{m.ref(n,'px','fy',3)})^0.5>267747)" for n in CASES)+')'))
    r += 2; m.sec(ws, r, 'Land and buildings still to pay', 6)
    for a, b in [('Uiwang land', '39,104 in all. About 23,500 is left, to 18 July 2028. '+UIW), ('Uiwang or Yongin building', 'No cost or date published. Gwacheon head office: 78,137 for 27,000 square meters. The bond sets aside 40,000 for plant. Base takes 60,000, halfway'), ('If it is not built', 'Base sales of 2031 are 1.8 times today\'s. The company said in May 2026 that the new space falls short of demand. '+MT)]: r += 1; m.put(ws, r, 1, a); m.put(ws, r, 2, b)
    wid(ws, 44, 14)
def marketsize(m, ws):
    m.title('Market', 'How large can it get?', 'US$ million at 1,335 won. AFM = atomic force microscopes.'); m.head(ws, 4, ['', 2025, 2026, 2027, 2028, 2029, 2030, 2031, 2032]); m.put(ws, 5, 1, 'QY Research, whole AFM market, 11.23% a year'); m.put(ws, 6, 1, 'MarketsandMarkets, 7.1% a year'); m.put(ws, 5, 2, 508.69, 'n1', BL); m.put(ws, 6, 2, 541.8, 'n1', BL)
    for j in range(3, 10): m.put(ws, 5, j, f'={L(j-1)}5*1.1123', 'n1'); m.put(ws, 6, j, f'={L(j-1)}6*1.071', 'n1')
    for i, n in enumerate(CASES):
        a = 8+3*i; m.put(ws, a, 1, f'{n}: Park sales'); m.put(ws, a+1, 1, f'{n}: share of the QY market', bold=True); m.put(ws, a, 2, f'=205613/{FX}', 'n1')
        for y in range(7): m.put(ws, a, 3+y, f"={m.ref(n,'rev','fy',y)}/{FX}", 'n1')
        for j in range(2, 10): m.put(ws, a+1, j, f'={L(j)}{a}/{L(j)}5', 'p', bold=True)
    r = 18; m.put(ws, 17, 1, 'All Park sales are set against the AFM market. About 9% come from bought companies that make other tools, so the true share is lower: QY puts it at 23.8% for 2025.', italic=True)
    m.sec(ws, r, 'Ten times today\'s price by 2036: what would it take?', 8)
    for lb, f, fm in [('Company value needed, KRW billion', f"=10*{m.named['mktcap']}/1000", 'n1'), ('At 8 times sales, sales needed, US$ million', f'=B{r+1}/8/{FX}*1000', 'n1'), ('QY market in 2036 at the same growth, US$ million', '=I5*1.1123^4', 'n1'), ('Share needed', f'=B{r+2}/B{r+3}', 'p')]: r += 1; m.put(ws, r, 1, lb); m.put(ws, r, 2, f, fm)
    m.put(ws, r+1, 1, 'So it is a good supplier in a small market, not a ten-times company. No source gives AFM a market clearly larger than the bull case needs, and none counts tools per plant. Big idea: none.', bold=True); wid(ws, 60, 12)
def currency(m, ws):
    f = P/'reruns.json'; T = {x['key']: x for x in json.loads(f.read_text())['rows']} if f.exists() else {}
    m.title('Currency', 'What does the won do?', 'Dollar 1,335 won on 24 December 2026 (European Central Bank), against about 1,450 a year before.')
    for i, (a, b) in enumerate([('Sales abroad, parent company, nine months of 2026', '90% (118.3 of 131.1bn). Mostly priced in dollars, euros and yen. '+Q3), ('Costs', 'Mostly in won: staff, development, the plants. Parts and foreign offices help a little; their share is not published'), ('Balances: dollar 10% down', '5.5bn less pretax profit on the day. Euro 10% down: 3.3bn. '+Q3), ('Q3 2026', 'Unrealized currency loss of 7.1bn. It took net income to 4.1bn on operating profit of 12.1bn'), ('Protection', 'All currency options had ended by September 2026'), ('Order book', 'It is stated at the closing rate. The dollar fell 12.6% in Q3 2026, so 67 to 72bn of true orders shows as 58.8bn'), ('In today\'s won', 'The dollar averaged about 1,461 in nine months. At 1,335 the last twelve months of orders are about 245bn, not 256bn')]): m.put(ws, 4+i, 1, a); m.put(ws, 4+i, 2, b)
    r = 12; m.head(ws, r, ['Full effect on value', 'Weighted', 'Start from', 'to', 'Word'])
    for k, lb in (('now', 'As modeled'), ('fxd', 'Dollar, euro and yen 10% lower for good'), ('fxu', 'Dollar, euro and yen 10% higher for good')):
        if k in T: r += 1; x = T[k]; m.put(ws, r, 1, lb); [m.put(ws, r, 2+j, v, 'px', BL) for j, v in enumerate([x['weighted'], *x['start']])]; m.put(ws, r, 5, x['signal'])
    m.put(ws, r+1, 1, 'My sum: 85% of sales and a quarter of all costs move with the currencies (parts bought abroad, staff in Germany, Switzerland and other sales offices). No price rises and no cuts, so this is the harsh end. The engine reruns with those changes.', italic=True); wid(ws, 56, 14)
def oddslist(m, ws):
    m.title('OddsList', 'Where the odds come from', 'Five-year results of past companies, dead and bought ones included ('+CAL+'). Cut points were fixed before the run: under 1.15 times the start is a bear, from 2.8 times a bull.')
    T_ = {'CYMI','ASYS','IVAC','RBCN','VECO','AEIS','BRKS','CGNX','COHR','NVMI','TER','ACMR','AXTI','CAMT','COHU','FORM','IPGP','ONTO'}; R_ = [x for x in csv.DictReader(open(D0.parents[2]/'screen/frontier/calibration.csv')) if x['return_5y'] not in ('NOT YET', '') and x['type'] == 'earning']
    al = [1+float(x['return_5y']) for x in R_]; m.head(ws, 4, ['Group', 'Starts', 'Under 1.15', '1.15 to 2.8', '2.8 and more']); m.put(ws, 5, 1, 'All companies that were earning'); m.put(ws, 5, 2, len(al), 'i', BL)
    for j, v in enumerate((sum(x < 1.15 for x in al), sum(1.15 <= x < 2.8 for x in al), sum(x >= 2.8 for x in al))): m.put(ws, 5, 3+j, v, 'i', BL)
    G_ = [x for x in R_ if x['ticker_then'] in T_]; a = 14; z = a+len(G_)-1; m.put(ws, 6, 1, 'Makers of chip and measuring tools that were earning'); m.put(ws, 6, 2, f'=COUNT(C{a}:C{z})', 'i'); m.put(ws, 6, 3, f'=COUNTIF(C{a}:C{z},"<1.15")', 'i'); m.put(ws, 6, 5, f'=COUNTIF(C{a}:C{z},">=2.8")', 'i'); m.put(ws, 6, 4, '=B6-C6-E6', 'i')
    m.put(ws, 7, 1, 'Two thirds of the first and one third of the second'); [m.put(ws, 7, 3+j, f'=({c}5/$B$5)*2/3+({c}6/$B$6)/3', 'p') for j, c in enumerate('CDE')]; m.put(ws, 8, 1, 'Used', bold=True); [m.put(ws, 8, 3+j, '='+sc(m, n, 'prob'), 'p', bold=True) for j, n in enumerate(CASES)]
    m.put(ws, 9, 1, 'The second group counts for a third only: 9 of its 14 starts are March 2021 and rode one boom. Two points go from bear to base because Park grew through 2019 and 2023.', italic=True); m.checks.append(('OddsList: odds used are within three points of the count', '=MAX(ABS(OddsList!C7-OddsList!C8),ABS(OddsList!D7-OddsList!D8),ABS(OddsList!E7-OddsList!E8))<0.03'))
    m.head(ws, a-1, ['Company', 'Start', 'Worth after five years, times the start']); [(m.put(ws, a+i, 1, x['company'].title()), m.put(ws, a+i, 2, x['start_date']), m.put(ws, a+i, 3, 1+float(x['return_5y']), 'n2', BL)) for i, x in enumerate(G_)]; wid(ws, 60, 14)
def whatif(m, ws):
    f = P/'reruns.json'; T = json.loads(f.read_text())['rows'] if f.exists() else []
    m.title('WhatIf', 'One change at a time: value, buying range and word', 'Every formula of the model rerun with one change (companies/140860/sensitivity.py). Static results: rerun after any change to inputs. The first row must match the live model.')
    m.head(ws, 4, ['Change', 'Bear', 'Base', 'Bull', 'Weighted', 'Start buying from', 'to', 'Word'])
    for i, x in enumerate(T): r = 5+i; m.put(ws, r, 1, x['label']); [m.put(ws, r, 2+j, v, 'px', BL) for j, v in enumerate([*x['cases'], x['weighted'], *x['start']])]; m.put(ws, r, 8, x['signal'])
    if T: m.checks.append(('WhatIf: the typed rerun matches the live model', f"=ABS(WhatIf!$E$5-({'+'.join(sc(m,n,'prob')+'*'+m.val(n,'val') for n in CASES)}))<60"))
    wid(ws, 96, 13)

# ---------------------------------------------------------------- inputs
PROB = [.40, .38, .22]
X5, X10 = [3.2, 5.6, 7.5], [3.2, 5.0, 6.4]      # the shared rule, see ExitTest; set by iteration to the rule at each case's own growth and margins
PXR = {'Bear': (.7, .8), 'Base': (1.9, 3.), 'Bull': (4., 7.)}      # each case's own year-5 and year-10 price over today's; set by iteration
WR = {'Bear': .45}      # what the bear is worth today over today's price; set by iteration
XS = {'Bear': .69, 'Base': 0, 'Bull': 0}      # shares sold in each of 2030 and 2031, millions
WACC = .10
J_ = P/'path.json'
if J_.exists():
    _j = json.loads(J_.read_text()); X5, X10, PXR, WR, XS = _j['X5'], _j['X10'], {k: tuple(v) for k, v in _j['PXR'].items()}, _j['WR'], _j['XS']
def path(n):
    a, b = PXR[n]; p = [round(a**(y/5), 3) for y in range(6)]+[round(a*(b/a)**(y/5), 3) for y in range(1, 6)]
    if XS[n]: p[4], p[5] = (min(p[y], round(WR[n]*(1+WACC)**y, 3)) for y in (4, 5))      # shares sold only to match the record sell at the lower of the path and the case's own worth
    return p
def grow(v, g=0., n=11):
    v = list(v)
    while len(v) < n: v.append(round(v[-1]*(1+g), 4))
    return v
PEER = [(n, t, ev, rv, gp, eb, None, COMPS) for n, t, ev, rv, gp, eb in []]
REV = ['It needs the pace of 2016 to 2025, 27% a year, almost held for ten more years from sales eight times larger. No', 'The margin of 2023 at a pace a little over the last three full years. Hard', 'The average margin of five years, and the pace of the last three full years (18%) held for ten. By 2036 that is close to half of the AFM market QY Research sees. This is what the price asks for', 'The record margin of 2022, held for good', 'KLA earns more than this, on far larger sales. Park never did']
def config():
    H, src = history(); date, price = market.close('140860'); ser = []
    pad = lambda v: list(v)+[v[-1]]*(11-len(v)); T = lambda be, ba, bu: {'Bear': pad(be), 'Base': pad(ba), 'Bull': pad(bu)}; M = lambda v: [round(x*K, 1) for x in v]
    def s(k, lab, u, f, v, why, source=JUDG): ser.append((k, lab, u, f, v if isinstance(v, dict) else pad(v), why, source))
    OW = {'Bear': (40, 184, 163), 'Base': (48, 217, 241), 'Bull': (56, 248, 298)}; OC = {'Bear': (12, 43, 26), 'Base': (14, 59, 46), 'Bull': (16, 68, 61)}
    s('ow', 'Orders from outside China (first column: Q4 only)', '₩m', 'm', {n: M(list(OW[n])+[0]*8) for n in CASES}, ['A chip downturn from late 2027. Rivals lost 10% on average in 2023', 'In today\'s won the last twelve months are about 245 in all, 181 of it outside China. The strong won hid about 11 of orders in Q3. All orders of 2027 are 8% above 2026', 'Checks of bonding, masks and packages become routine'], ORDB+' ; '+DOS)
    s('oc', 'Orders from mainland China (split is my estimate, about 26%)', '₩m', 'm', {n: M(list(OC[n])+[0]*8) for n in CASES}, ['Down 61% by 2028: US rules, or local tools. Greater China sales fell 45% in Q1 2026, so swings are large', '20% lower from 2028 for the export act: 60% odds that Park is stopped at one third of its Chinese customers. Both figures are judgment', 'The same 20%. Without the act it would be 76'], KIRS+' ; '+ACT)
    s('isq', 'Order book drives sales (1) or trend (0)', '#', 'i', [1, 1, 1, 0], 'Quarters to the end of 2028, then a trend by type of tool')
    s('cvm', 'Speed of shipping against the common pattern', 'x', 'n2', T([.95, .96, .96, 1], [1.], [1.06, 1.04, 1.04, 1]), ['Customers put off delivery', 'As in the table of quarters below', 'The Gwacheon plant catches up'], ORDB)
    s('mx_ind', 'Industrial tools: share of sales', '%', 'p', T([.68, .68, .67], [.69, .70, .71], [.70, .72, .73]), '66% in nine months of 2026, 71% in 2025, 70% in 2024. Industrial tools are 80% of the order book', ORDB)
    s('mx_res', 'Research tools: share of sales', '%', 'p', T([.26, .26, .27], [.25, .24, .235], [.245, .23, .22]), '27% in nine months of 2026, 22% in 2025', ORDB)
    G = {'Bear': ([.05, .09, .08, .05, .045, .04, .04, .035], .0), 'Base': ([.03, .11, .12, .10, .09, .08, .07, .06], .02), 'Bull': ([.08, .20, .20, .16, .13, .11, .09, .08], .03)}
    MI = {'Bear': .67, 'Base': .71, 'Bull': .73}
    s('vg_ind', 'Industrial tools: growth a year', '%', 'p1', {n: [0]*3+[round(x+d*(1-MI[n]), 4) for x in g] for n, (g, d) in G.items()}, ['A slow recovery', 'One weak year in 2029, then growth back to the trend. Sales of 2031 are 11% a year above 2025, the pace QY Research sees for the whole market', '18% a year from 2025 to 2031, the pace of Park\'s last three full years, with one slower year'], QY)
    s('vg_res', 'Research tools, parts and service: growth a year', '%', 'p1', {n: [0]*3+[round(x-d*MI[n], 4) for x in g] for n, (g, d) in G.items()}, 'A little slower than industrial tools. QY sees 15.7% a year for industrial AFM and less for research', QY)
    cut = lambda v: [round(x*(.98 if i >= 2 else 1), 1) for i, x in enumerate(v)]      # half of the sales lost to the export act is made up by lower fixed costs
    # ---- costs. Cash costs only: depreciation and stock pay come from their own schedules
    s('vc', 'Cost of sales, cash', '% of sales', 'p1', T([.325, .335, .35, .35, .348, .345], [.315, .318, .322, .325, .322, .32], [.312, .31, .308, .306, .304, .302]), ['Prices are cut in the slump and plants run half empty', '32.2% in nine months of 2026 with depreciation, 33.6% in 2025. A stronger won takes back part of the gain', 'Dearer tools for packages and masks'], Q3)
    s('rd', 'Development (cash)', '₩m', 'm', {'Bear': grow(M([6.6, 26.5, 25, 25.5, 26.3, 27.3]), .03), 'Base': cut(M([6.9, 27.5, 29.5, 31, 33.5, 36, 39.5, 43, 46, 49, 52])), 'Bull': cut(M([7, 29.5, 34, 37.5, 43.5, 51, 58, 64, 70, 76, 81]))}, ['A freeze', '18.0 in nine months of 2026, up 27%. About 10% of sales', 'Grows more slowly than sales, as in 2022'], Q3)
    s('pp', 'Staff pay, pensions and benefits (cash)', '₩m', 'm', {'Bear': grow(M([14.2, 53.5, 52, 52.5, 54.5, 57]), .03), 'Base': cut(M([14.6, 56, 60, 62.5, 67, 71, 77, 83, 88.5, 94, 99.5])), 'Bull': cut(M([15, 59.5, 68, 74, 84, 96, 109, 121, 132, 142, 151]))}, ['Hiring stops, few job cuts', '38.6 in nine months of 2026. Pay grew 28% in nine months but 6.5% in Q3, a sign that hiring has slowed. It is not proof: with benefits, staff cost still rose 20% in Q3. Q4 holds year-end pay', 'Staff grows with sales, but later, as in 2022'], Q3)
    s('gx', 'Fees, supplies, adverts and other (cash)', '₩m', 'm', {'Bear': grow(M([5.6, 19, 18, 18.3, 18.8, 19.4]), .03), 'Base': cut(M([5.8, 20, 21.5, 22.3, 23.5, 25, 26.7, 28.4, 30, 31.7, 33.2])), 'Bull': cut(M([6, 21.5, 24, 26, 29, 33, 37, 40.5, 44, 47, 50]))}, '13.7 in nine months of 2026, 9.7 the year before. 2026 held purchase and bond work', Q3)
    s('vs', 'Commissions, travel, freight and bad debts', '% of sales', 'p1', T([.066], [.064], [.062]), '6.2% in nine months of 2026, 5.6% the year before. Agents in China and India are paid on sales', Q3)
    s('sbc_pct', 'Stock pay as % of sales', '%', 'p1', [.012], '1.85 in nine months of 2026, or 1.2% of sales, in the cash flow note', Q3)
    # ---- capital
    s('capex_land_d', 'Land: Uiwang payments still due', '₩m', 'm', M([3.4, 13.4, 6.7, 0]), 'About 23.5 left, to 18 July 2028', UIW)
    s('capex_bld_d', 'New plant', '₩m', 'm', T(M([0, 0, 5, 5, 0]), M([0, 0, 20, 25, 15, 0]), M([0, 10, 30, 25, 13, 0])), ['A board in a slump waits. Only plans and repairs', 'No cost is published. Halfway between the 40 set aside from the bond and the 78 the Gwacheon building cost', 'As much as Gwacheon'], BOND+' ; '+DOS)
    s('capex_eqp_p', 'Machines, demo tools, software', '% of sales', 'p1', T([.04], [.045], [.045]), '9.7 in nine months of 2026, or 6% of sales, in the year of the move. Demo tools and lab gear must grow with sales', Q3)
    s('capex_rou_d', 'New leases', '₩m', 'm', {'Bear': grow([1050, 4200], .0), 'Base': grow([1050, 4200], .03), 'Bull': grow([1050, 4400], .06)}, '4.1 in nine months of 2026. The new head office is owned, so I expect less from here. No cash leaves on the day, so an equal lease debt is drawn', Q3)
    s('dep_land_r', 'Land is not written down', '%', 'p', [0], 'Land and plants under construction', Q3); s('dep_bld_r', 'Write-off rate, buildings', '%', 'p1', [.025], '0.6 a quarter on 92', Q3); s('dep_eqp_r', 'Write-off rate, machines', '%', 'p', [.28], '2.7 in nine months on about 12', Q3); s('dep_rou_r', 'Write-off rate, leases', '%', 'p', [.45], '3.2 in nine months on about 7', Q3)
    s('amort_d', 'Write-off of software and customer lists', '₩m', 'm', [230, 920, 920, 920, 800, 700, 500, 300, 95.6, 0, 0], '0.66 in nine months of 2026. The balance of 5.4 runs down', Q3)
    s('repay_bond', 'June 2026 bond: repaid in cash', '₩m', 'm', T([0, 0, 0, 100000, 0], [0, 0, 0, 100000, 0], [0]), ['On 8 June 2029, the last day at face value', 'The price path is near ₩230,000 by then, under the ₩267,747 of the warrants. So Park repays at face value', 'Holders take shares'], BOND)
    s('conv_bond', 'June 2026 bond: turned into shares', '₩m', 'm', T([0], [0], [0, 0, 0, 100000, 0]), ['', '', 'The price path passes ₩267,747 before June 2029, so holders use the warrants when Park calls the bond'], BOND); s('rate_bond', 'Interest on the bond', '%', 'p', [0], 'None if repaid or turned into shares by 8 June 2029. See the Bond tab for the cost of being late', BOND)
    s('draw_bank', 'Bank loans drawn', '₩m', 'm', T([0, 0, 0, 60000, 0], [0, 0, 0, 40000, 0], [0]), ['To repay the bond', 'To repay the bond. Net debt stays small', 'Not needed'], JUDG); s('repay_bank', 'Bank loans repaid', '₩m', 'm', T([0, 5000, 5000, 5000, 10000, 10000, 10000, 10000, 10000, 10000, 10000], [0, 5000, 5000, 5000, 15000, 20000, 20000, 20000, 20000, 10000, 0], [0, 5000, 10000, 10000, 20000, 20000, 17000, 0]), '31.6 falls due within a year and is usually renewed', Q3)
    s('rate_bank', 'Interest on bank loans', '%', 'p1', [.033], '0.42 in Q3 on 82 is 2.0%, after part was added to building cost. 2.4 was paid in cash in nine months, or about 3.9% a year', Q3)
    lr = {n: next(x for x in ser if x[0] == 'capex_rou_d')[4][n] for n in CASES}; s('draw_lease', 'New lease debt', '₩m', 'm', lr, 'Equal to new leases'); s('repay_lease', 'Lease debt repaid', '₩m', 'm', lr, 'Steady balance: 2.6 paid in nine months', Q3); s('rate_lease', 'Interest on leases', '%', 'p', [.05], '0.27 in nine months on about 7', Q3)
    s('cash_yield', 'Interest earned on cash', '%', 'p1', [.022], '0.78 in Q3 on about 125: 2.5%. Yields are lower on foreign balances', Q3)
    s('px_index', 'Share price path (multiple of today)', 'x', 'n2', {n: path(n) for n in CASES}, 'Even yearly steps from today to the case\'s own 2031 and 2036 prices. In the bear, 2030 and 2031 are held to what the case is worth, because shares are sold then')
    s('eq_raise', 'New shares sold', '₩m', 'm', {n: [round(XS[n]*price*path(n)[y], 1) if y in (4, 5) else 0 for y in range(11)] for n in CASES}, 'Bear: past companies that did badly sold shares, so the project rule asks for 1.2 times today\'s count in five years. No bill needs the money. Base and bull: Park\'s own record, 6.95M shares in 2021 and 6.96M now', AR23+' ; '+Q3+' ; screen/frontier/multiples.md, section 8')
    for k, lab, v, w in [('ar', 'Receivables', T([.297, .31, .32, .30, .29], [.297, .285, .28, .275], [.297, .28, .275, .27]), '62.6 on 211.1 of sales: 29.7%. 27.8% at the end of 2025. 16.9bn was up to three months late in September, against 6.9bn in December'), ('inv', 'Inventory', T([.315, .33, .34, .32, .31, .30], [.31, .295, .285, .28, .275, .27], [.31, .285, .275, .265, .26]), '67.3 on 211.1: 31.9%. 26.7% at the end of 2025, 26% to 31% in the years before'),
                         ('oca', 'Other current assets', [.09, .08, .075], '9.3% with 12bn of financial claims'), ('ap', 'Trade payables', T([.05, .045], [.054, .05], [.055, .052]), '11.9: 5.6%. 3.7% at the end of 2025'), ('cl', 'Customer advances', [0], 'Inside other liabilities'), ('ocl', 'Other current liabilities', T([.14, .125, .12], [.14, .135, .13], [.14, .135, .13]), '30.7: 14.6%. Unpaid pay, taxes, customer advances')]:
        s(k+'_pct', lab+' as % of sales', '%', 'p1', v, w, Q3)
    c = lambda k, lab, u, f, v, why, so=JUDG: (k, lab, u, f, v, why, so)
    scal = [c('prob', 'Probability', '%', 'p', PROB, 'Two lists of past companies, losers in: 519 that were earning, and 14 makers of chip and measuring tools (OddsList tab). Cut points fixed before the run', CAL), c('wacc', 'Discount rate', '%', 'p', WACC, 'Project start point for a profitable company of moderate risk', 'US Treasury 5.03% on 2026-12-23 plus five points'),
        c('tg', 'Terminal growth', '%', 'p1', [.025, .03, .03], 'Close to long-run money growth'), c('tm', 'Terminal operating margin', '%', 'p1', [.115, .215, .275], 'Base: the average of 2021 to 2025 was 21.7%, the company\'s goal is 20% or more. Bull: a little over the best year, 26.2% in 2022. Bear: this year\'s nine months, 11.9%', AR25+' ; '+DOS), c('ronic', 'Return on new capital after year 10', '%', 'p', [.10, .16, .22], 'After-tax profit of 60 on about 330 of plant and working capital: 18%. New capital earns a little less', Q3),
        c('tax_rate', 'Tax rate', '%', 'p', .21, 'Law: 22% to 24% with local tax. Paid 9% in 2024 and 16% in 2025, with research credits', AR25), c('dep_cogs', 'Share of depreciation in cost of sales', '%', 'p', .30, 'Total 7.3 in nine months, of which 5.2 in operating cost', Q3), c('dep_rnd', 'Share of depreciation in development', '%', 'p', 0, 'Not split'), c('am_cogs', 'Share of amortization in cost of sales', '%', 'p', 0, 'None'), c('am_ded', 'Share of amortization that saves tax', '%', 'p', 1, 'Mostly software'),
        c('sbc_cogs', 'Share of stock pay in cost of sales', '%', 'p', .29, '1.31 of 1.85 is in operating cost', Q3), c('sbc_rnd', 'Share of stock pay in development', '%', 'p', 0, 'Not split'), c('sbc_dil', 'Shares issued per won of stock pay, at the market price path', 'x', 'n2', 1, 'No discount: staff get shares at the market price of the day', 'shared/MODEL_GUIDE.md, point 6c'), c('min_cash', 'Minimum cash before the model issues shares', '₩m', 'm', 20000, 'About a month and a half of costs'), c('nol0', 'Tax losses available at start', '₩m', 'm', 0, 'Park pays tax'), c('cp_bond', 'Price at which the bond turns into shares', '₩', 'px', 267747, 'No reset in the notice', BOND),
        c('other_claims', 'Other claims and assets', '₩m', 'm', -1797, 'Unpaid part of past purchases', Q3), c('book0', 'Order book, 30 September 2026', '₩m', 'm', 109336, 'As printed', Q3), c('exit_metric', 'Exit multiple basis (1 = EBITDA, 2 = sales)', '#', 'i', 2, 'The rule is fitted on sales'), c('exit_eb5', 'Year-5 EV / EBITDA (not used)', 'x', 'x', 10, 'Basis is sales'), c('exit_eb10', 'Year-10 EV / EBITDA (not used)', 'x', 'x', 10, 'Basis is sales'),
        c('exit_s5', 'Year-5 EV / sales', 'x', 'n2', X5, 'What past companies with the same growth and margins sold for (shared/scripts/fair_multiple.py), times 0.98 for the industry. The bear takes 0.8 of it. Park sold at 6.1 to 12.3 times at its last five year-ends. Reasons were written before the run', SPOT), c('exit_s10', 'Year-10 EV / sales', 'x', 'n2', X10, 'Same rule with 2036 growth and margins', SPOT),
        c('div_ps', 'Dividends per share (return only)', '₩', 'px', 0, 'The model keeps all cash in the company, because the engine leaves paid dividends out of the exit value. Park pays about ₩500 a share a year, or 0.3%'), c('w_dcf', 'Weight: cash flow value', '%', 'p', .5, 'Equal weight'), c('w_exit', 'Weight: year-5 exit value', '%', 'p', .5, 'Equal weight'), c('w_cust', 'Odds that the company is sold', '%', 'p', 0, 'The founder holds 32.3% and no sale works without them. A buyer who pays what the case is worth would change nothing, so I count none', Q3)]
    qin = [('cv', 'Share of the open book and new orders that ships in the quarter', '%', 'p1', [.44, .31, .36, .375, .47, .32, .37, .385, .48], 'Past quarters by season: Q1 23%, 36%, 31%. Q2 35%, 43%, 32%. Q3 36%, 41%, 36%. Q4 51%, 47%. 2026 ran slower, so Q4 2026 is cut to 44%', ORDB), ('sq', 'Share of the year\'s orders that comes in the quarter', '%', 'p', [1]+[.32, .22, .20, .26]*2, '2024: 32%, 23%, 18%, 27%. 2025: 38%, 16%, 20%, 27%', ORDB)]
    qin += [('ph_'+k, f'Not used: {lab} follows the quarterly sales row', '%', 'p', [1]+[.25]*8, 'The engine needs this line. This model replaces it', JUDG) for k, lab in SEG]
    RR = {x['key']: x for x in json.loads((P/'reruns.json').read_text())['rows']} if (P/'reruns.json').exists() else {}; EV = {k: RR[k]['start'] for k in ('ev_win', 'ev_mid', 'ev_lose') if k in RR}
    memo = ['Numbers for the memo (first column only), written by sensitivity.py', *[Row(f'z_{k}_{a}', f'Start range after the Q4 2026 report, {w}, {b}, money of that day', '₩', 'px', d='=0', d0=f'={v}', agg=None) for k, w in (('ev_win', 'strong'), ('ev_mid', 'in between'), ('ev_lose', 'weak')) for a, b, v in zip(('lo', 'hi'), ('bottom', 'top'), EV.get(k, [0, 0]))]]
    rows = ['Orders, order book and sales by quarter, to the end of 2028', Row('od', 'All orders (FY26 is Q4 only)', q='=({ow^}+{oc^})*{q.sq}', agg='fsum', bold=True), Row('qs', 'Sales: open book and new orders x share shipped', q='={q.cv}*{cvm^}*({bk<}+{od})', agg='fsum', bold=True), Row('bk', 'Order book at the end', q='={bk<}+{od}-{qs}', agg='last', aq=('SCALAR', 'book0')), 'Sales by type of tool. To 2028: quarterly sales x share. After: growth']
    for k, lab in SEG:
        mix = '(1-{mx_ind}-{mx_res})' if k == 'oth' else '{mx_%s}' % k; g = 'ind' if k == 'ind' else 'res'
        rows.append(Row(f'rev_{k}_d', f'{lab} (first column: Q4 26 only)', d=f'=IF({{isq}}=1,{{qs}}*{mix},{{rev_{k}_d<}}*(1+{{vg_{g}}}))', d0=f'={{qs}}*{mix}', ab='seg_'+k, agg=None))
    costs_ = [('vind', 'Cost of industrial tools', 'cogs', 'ind', 'vc', None), ('vres', 'Cost of research tools', 'cogs', 'res', 'vc', None), ('voth', 'Cost of parts and service', 'cogs', 'oth', 'vc', None), ('rdc', 'Development', 'rnd', None, None, 'rd'), ('ppc', 'Staff', 'sga', None, None, 'pp'), ('gxc', 'Fees, supplies, adverts, other', 'sga', None, None, 'gx'), ('vsc', 'Commissions, travel, freight', 'sga', None, 'vs', None)]
    qs = sorted(H['Q'])[-4:]; TT = lambda k: sum(H['Q'][x][k] for x in qs); by = lambda t: (float(next(r for r in csv.DictReader(open(P/'industry_peers.csv')) if r['name'] == t)[k]) for k in ('EV/sales', 'gross margin', 'operating margin'))
    peers = []
    for n, t in (('Bruker', 'BRKR'), ('Onto Innovation', 'ONTO'), ('Camtek', 'CAMT'), ('Nova', 'NVMI'), ('Lasertec', '6920'), ('KLA', 'KLAC'), ('Oxford Instruments', 'OXIG')): e, gm, om = by(n); peers.append((n, t, round(e*1000, 1), 1000, round(gm*1000, 1), round(EBM[t]*1000, 1), None, COMPS+'. Shown per 1,000 of sales'))
    return dict(ticker='140860', name='Park Systems', cur='KRW', gaap='K-IFRS', ppy=4, stub=1, last_actual='2026-09-30', price=price, price_date=date, price_src='StockAnalysis daily history (KOSDAQ), shared/data/raw/px_140860.json',
        inputs_note='The split of orders between China and the rest is my estimate. The June 2026 bond is debt here and equity in the accounts.', fy_label=lambda d: f'FY{d:%y}', segments=SEG, hist=H, sources=src,
        ppe_classes=[('land', 'Land and plants under construction', 'declining'), ('bld', 'Buildings', 'declining'), ('eqp', 'Machines and other', 'declining'), ('rou', 'Leased assets', 'declining')], debt=[('bank', 'Bank loans'), ('bond', 'June 2026 bond with warrants'), ('lease', 'Leases')],
        globals=[('open_ppe_land', 'Opening land and plants under construction', '₩m', 47950.388, 'm', '13,423 of land and 34,528 under construction', Q3), ('open_ppe_bld', 'Opening buildings', '₩m', 92241.752, 'm', 'Mostly the Gwacheon head office', Q3), ('open_ppe_rou', 'Opening leased assets', '₩m', 6878.4, 'm', 'Balance sheet note', Q3), ('open_ppe_eqp', 'Opening machines and other', '₩m', round(H['Q']['2026-09-30']['ppe']-47950.388-92241.752-6878.4, 3), 'm', 'The rest', Q3),
                 ('open_debt_bank', 'Opening bank loans', '₩m', 82327.0, 'm', '31.6 due within a year and 50.7 later', Q3), ('open_debt_bond', 'Opening bond', '₩m', 100000.0, 'm', 'Face value', BOND), ('open_debt_lease', 'Opening lease debt', '₩m', round(H['Q']['2026-09-30']['debt']-182327.0, 3), 'm', '2.6 plus 4.2', Q3), ('cv_carry', 'Bond counted in debt at its face value', 'x', 1, 'n2', 'Shares above ₩267,747, debt below', BOND)],
        scalars=scal, series=ser, qinputs=qin, driver_rows=rows+memo, costs=costs_,
        shares=dict(basic=[('Shares issued', 7.002469, '2026-09-30', Q3), ('Less own shares', -.042595, '2026-09-30', Q3)], options=OPT, converts=[('Bond with warrants, June 2026', 100000, 267747, BOND)], notes=['About 12,000 share awards are not vested. They are not in the count, because their cost is in stock pay.', 'An own-share trust of ₩5.0B runs to 16 June 2027. It is not counted: at today\'s price it takes back about 31,000 shares, 0.4%.', 'Park may buy back up to a fifth of the warrants\' bond at face value until June 2029.']),
        case_story={'Bear': 'The US export act bites hard or Chinese makers catch up, and Chinese orders fall by about 60% by 2028. The chip cycle turns at the same time. Park has hired ahead, so the margin drops to about 3% and climbs back to 10%.',
            'Base': 'The order book ships late but it ships. Park keeps its share of a market growing about 11% a year. One weak year in 2029. The margin returns to 20%, the company\'s own goal.',
            'Bull': 'Chip makers use the tools for regular checks of bonding, masks and packages. Sales grow 18% a year from 2025, as in the last three full years, and the margin gets back to the record of 2022.'},
        val_note='Cash flow value and year-five price at half each. The year-five price is about twice the cash flow value in the base case and almost four times in the bear: the sale formula pays for a high gross margin.', verdict='START BUYING by the rule, small first position only. Watch at rivals\' profit multiple, at today\'s own multiple and in the stricter test. The price is above the weighted value', peers=peers, comp_gp=round(TT('rev')-TT('cogs'), 1), comp_ebitda=round(TT('ebit_rep')+TT('da'), 1), comp_src='Reported last four quarters', **EXTRA())
EBM = {'BRKR': .157, 'ONTO': .3004, 'CAMT': .2653, 'NVMI': .3253, '6920': .4548, 'KLAC': .4537, 'OXIG': .2148}      # EV/sales over EV/EBITDA, StockAnalysis ratio pages, 26 December 2026
OPT = [(f'Options, grant of {y}', n/1e6, k, Q3) for y, n, k in (('May 2018', 4400, 44010), ('May 2019', 1840, 38970), ('May 2021', 13720, 142530), ('May 2022', 14530, 112853), ('March 2023', 5000, 135740), ('May 2023', 5000, 146240), ('March 2024', 4000, 163040), ('May 2024', 6000, 156840), ('March 2025', 10000, 208370), ('May 2025', 12000, 214830), ('March 2026', 10000, 273720))]
def EXTRA():
    return dict(extra_tabs={'Backlog': backlog, 'CycleChina': cyclechina, 'Costs': costs, 'Bond': bond, 'Market': marketsize, 'Currency': currency, 'OddsList': oddslist, 'IndustryPeers': industry, 'ExitTest': exittest, 'WhatIf': whatif},
        reverse=dict(m0=.127, m0_why='Operating profit of the last four quarters, 26.8 on sales of 211.1', s2c=1.25, s2c_why='Base case: about 170 more sales by 2031 on about 135 more plant and working capital', margins=[.14, .18, .215, .26, .32], verdict=REV),
        guidance=[('Sales', 'FY26', 250000, None, 239670, '{rev@fy0}', 'm', 'Below both. In May the chief executive saw no trouble in passing 250. Q3 then missed. The yearly average holds old forecasts. For Q4 alone consensus is 79.7 (first reader, from Investing.com)', MT+' ; '+SA), ('Operating profit', 'FY26', None, None, 44750, '{ebit@fy0}', 'm', 'Below: fewer sales, and year-end pay in Q4', SA), ('Net income', 'FY26', None, None, 32900, '{ni@fy0}', 'm', 'Below. Nine months carry a 7.1bn currency loss from Q3', SA),
            ('Sales', 'FY27', None, None, 288280, '{rev@fy1}', 'm', 'Below: the book has never turned into growth of that size', SA), ('Earnings per share', 'FY27', None, None, 8630, '{ni@fy1}/{sh@fy1}', 'px', 'Far below. Brokers see running costs stop; I do not', SA), ('Operating margin', 'FY28', .20, None, None, '{ebit@fy2}/{rev@fy2}', 'p1', 'Goal of 20% or more in the May 2026 plan, no year given', DOS+', Value-Up Plan')],
        unit_econ=[('Orders (FY26 is Q4 only, none after FY28)', 'm', '{od}'), ('Gross margin', 'p1', '{gp}/{rev}'), ('Running costs as % of sales', 'p1', '({rnd}+{sga})/{rev}'), ('Operating margin', 'p1', '{ebit}/{rev}'), ('Free cash flow margin', 'p1', '{fcf}/{rev}')],
        hist_kpis=[('k_ord', 'Orders', 'm'), ('k_bk', 'Order book at the end', 'm'), ('k_gm', 'Gross margin', 'p1'), ('k_em', 'Operating margin', 'p1'), ('k_ox', 'Running costs as % of sales', 'p1'), ('k_net', 'Cash less all debt, bond included', 'm'), ('k_wc', 'Receivables and inventory, % of sales', 'p')],
        summary_notes=['The bond of June 2026 (₩100B) is equity in the accounts and debt here.', 'Sales by type of tool come from the order tables and are scaled to reported sales.', 'Development is the line inside operating cost. For FY2022 and FY2025 it sits in selling and administrative costs, because the annual files do not name it in the same way.'])
