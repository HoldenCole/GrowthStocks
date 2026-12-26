"""Planet Labs (PL) model configuration. All money in US$ millions. Fiscal year ends 31 January (FY27 = year to 31 Jan 2027).
Sources: data/research.md, data/processed/facts.csv, XBRL in shared/data/raw/facts_PL.json, October 2025 Investor Day deck."""
import csv, sys, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'shared/scripts'))
from modelkit import Row, Model, CASES, L
from std import standard
import history as hx, market
P = Path(__file__).parent/'data/processed'
FACT = list(csv.DictReader(open(P/'facts.csv')))
def fv(per, desc): return next(float(r['value']) for r in FACT if r['period_or_asof'] == per and r['description'].startswith(desc))
SEC = 'https://www.sec.gov/Archives/edgar/data/1836833/'
Q3 = SEC+'000119312526493236/'; K26 = SEC+'000119312526119957/'; REL = SEC+'000119312526493171/pl-ex99_1.htm'
CALL = 'Q3 FY27 call, https://stockanalysis.com/stocks/pl/transcripts/744136-q3-2027/ (secondary transcript)'
IDAY = 'Investor Day deck, Oct 2025, https://s29.q4cdn.com/903184914/files/doc_events/2025/Oct/16/PL-Investor-Day_2025-Vers-A-120.pdf'
JUDG = 'Judgment'
EUR = 1.0676     # FMP EURUSD close 2026-12-23
QE = {'2024-10-31': 'Q3FY25', '2025-01-31': 'Q4FY25', '2025-04-30': 'Q1FY26', '2025-07-31': 'Q2FY26', '2025-10-31': 'Q3FY26', '2026-01-31': 'Q4FY26', '2026-04-30': 'Q1FY27', '2026-07-31': 'Q2FY27', '2026-10-31': 'Q3FY27'}
PIT = {'Q1FY26': 1.423, 'Q2FY26': .830, 'Q3FY26': 1.677, 'Q1FY27': 1.841, 'Q2FY27': 14.075, 'Q3FY27': .523}   # reported, Q1s derived; other quarters not disclosed
BASE_G = .10     # assumed yearly growth of ordinary data revenue in Asia and EMEA when separating sovereign revenue

def split():
    """Sovereign programme revenue is not disclosed. Estimate: Asia-Pacific revenue above its Q4 FY25 level (before the JSAT contract) plus EMEA over-time revenue
    above its Q3 FY26 level (before the German contract started), both base levels growing BASE_G a year."""
    qs = list(QE.values()); o = {}
    for i, q in enumerate(qs):
        r = lambda d: fv(q, 'Revenue - '+d)/1e3; tot = r('North America')+r('Asia Pacific')+r('EMEA')+r('Latin America')
        jp = max(0, r('Asia Pacific')-10.628*(1+BASE_G)**((i-1)/4)) if i > 1 else 0
        eu = max(0, r('EMEA')-PIT.get(q, 0)-25.936*(1+BASE_G)**((i-4)/4)) if i > 4 else 0
        h = PIT.get(q, 0); o[q] = dict(data=tot-jp-eu-h, sov=jp+eu, hand=h, nam=r('North America'), jp=jp, eu=eu)
    return o
SPL = split()

def history():
    F = hx.load('PL')
    def flow(tag, s, e):
        c = [r for r in F.get(tag, []) if r.get('start') == s and r['end'] == e]; return max(c, key=lambda r: r['filed'])['val']/1e6 if c else 0.0
    def stock(tag, e):
        c = [r for r in F.get(tag, []) if r['end'] == e and 'start' not in r]; return max(c, key=lambda r: r['filed'])['val']/1e6 if c else 0.0
    seg = {'A': {}, 'Q': {}}; kp = {'A': {}, 'Q': {}}
    for e, q in QE.items():
        x = SPL[q]; seg['Q'][e] = {'seg_data': x['data'], 'seg_sov': x['sov'], 'seg_hand': x['hand']}; k = {'k_nam': x['nam']}
        for a, b, m in (('k_bk', 'Backlog (RPO', 1), ('k_rpo', 'RPO', 1), ('k_ndr', 'Net dollar', .01), ('k_gm', 'Non-GAAP', .01), ('k_ae', 'Adjusted EBITDA', 1)):
            try: k[a] = round(fv(q, b)*m, 4)
            except StopIteration: pass
        kp['Q'][e] = k
    for fy, e in (('FY24', '2024-01-31'), ('FY25', '2025-01-31'), ('FY26', '2026-01-31')):
        t = sum(fv(fy, 'Revenue - '+d) for d in ('North America', 'Asia Pacific', 'EMEA', 'Latin America'))/1e3
        s, h = (sum(SPL[q][j] for q in ('Q1FY26', 'Q2FY26', 'Q3FY26', 'Q4FY26')) for j in ('sov', 'hand')) if fy == 'FY26' else (0, 0)
        seg['A'][e] = {'seg_data': t-s-h, 'seg_sov': s, 'seg_hand': h}; kp['A'][e] = {'k_nam': fv(fy, 'Revenue - North America')/1e3}
    # the convertible: use the shared mapping if it has the tag, otherwise supply it here (never both)
    ov = None if 'ConvertibleNotesPayable' in hx.STOCK['debt_nc']+hx.STOCK['debt_cur'] else {'debt_nc': ['ConvertibleNotesPayable']}
    H, src = standard('PL', override=ov, seg=seg, kpis=kp)
    H['A'] = {e: v for e, v in H['A'].items() if e >= '2024'}; H['Q'] = {e: v for e, v in H['Q'].items() if e in QE}
    src = [s for s in src if (s[1] == 'A' and s[2] >= '2024') or (s[1] == 'Q' and s[2] in QE)]
    for fr in 'AQ':
        for e, o in H[fr].items(): assert abs(o['debt']-stock('ConvertibleNotesPayable', e)) < .01, f'convert not carried once as debt: {fr} {e} {o["debt"]}'
    ISS = ('ProceedsFromIssuanceInitialPublicOffering', 'ProceedsFromWarrantExercises', 'ProceedsFromStockOptionsExercised', 'ProceedsFromStockPlans')
    ends = sorted(set(QE) | {'2024-01-31', '2024-04-30', '2024-07-31'})
    for fr in 'AQ':
        for e, o in H[fr].items():
            fs = f"{int(e[:4])-1}-02-01" if e[5:7] == '01' else f'{e[:4]}-02-01'; pe = [x for x in ends if fs < x < e]
            def fl(tag): return flow(tag, fs, e) - (flow(tag, fs, pe[-1]) if fr == 'Q' and pe else 0)
            sw = stock('CapitalizedComputerSoftwareNet', e); rc = stock('RestrictedCashCurrent', e); cs = fl('PaymentsForSoftware'); iss = sum(fl(t) for t in ISS)
            o['ppe'] += sw; o['onca'] += rc-sw; o['oca'] -= rc            # software into fixed assets; current restricted cash is already in cash
            o['capex'] += cs; o['cfi_oth'] += cs; o['equity_iss'] = iss; o['cff_oth'] -= iss   # company definition of capex includes capitalised software
    src += [('Capitalized software moved into fixed assets and capex; restricted cash (current) removed from other current assets because it is already in cash', 'A/Q', 'all', 'see XBRL', 'CapitalizedComputerSoftwareNet, PaymentsForSoftware, RestrictedCashCurrent', '10-Q/10-K', Q3+'R2.htm ; R7.htm', '2026-12-10'),
            ('Common stock issued = ATM + warrant exercises + options + employee plan', 'A/Q', 'all', 'see XBRL', ', '.join(ISS), '10-Q/10-K', Q3+'R7.htm', '2026-12-10'),
            ('ESTIMATE: sovereign programme revenue by quarter', 'Q', 'all', 'see Contracts tab', 'Asia-Pacific and EMEA revenue above pre-contract base levels growing 10% a year', 'estimate', Q3+'R13.htm', '2026-12-24'),
            ('US 123.9, Japan 38.0, Ukraine 35.9 revenue', 'A', '2026-01-31', '35,900,000 (Ukraine)', 'Disaggregation of revenue, footnotes 1 to 3', '10-K', K26+'R51.htm', '2026-12-24'),
            ('Long-term targets: growth 20%+, gross margin 60%+, EBITDA margin 25%+, maintenance capex 5-8% of revenue; average programme $170m', '', '2025-10-16', '', 'Long-Term Financial Targets page; Satellite Services page', 'deck', IDAY, '2026-12-24'),
            ('Base rates, companies starting under $325M of sales (2015 dollars), real growth over ten years: 7.7% above 30%, 11.9% above 25%, 18.1% above 20%, 21.6% below 5%; median 9.8%', '', '1950-2015', '', 'The Base Rate Book, Credit Suisse, 26 Sep 2016, Exhibit 4', 'study', 'https://josephnoko.com/wp-content/uploads/2024/04/The-Base-Rate-Book-Michael-Mauboussin.pdf', '2026-12-24'),
            ('Consumer price index (US, all urban, not seasonally adjusted): 237.017 average 2015, 336.040 November 2026', '', '2026-11', '', 'CPI-U', 'secondary', 'https://www.usinflationcalculator.com/inflation/consumer-price-index-and-annual-percent-changes-from-1913-to-2008/', '2026-12-24'),
            ('Dedicated capacity: "customers are not taking ownership of the hardware"; satellite services: "sovereign satellite ownership, direct access services, and managed operations"', '', 'Q3 FY27', '', 'Finance chief on the Q3 call', 'transcript', 'https://stockanalysis.com/stocks/pl/transcripts/744136-q3-2027/', '2026-12-24'),
            ('First Suncatcher satellite launched September 2026; first test of Google chips in orbit; customer AI model run on a Pelican, answer on the ground in under eight minutes; Planet AI opened in November', '', 'Q3 FY27', '', 'Q3 release', 'release', REL, '2026-12-24'),
            ('EUR/USD', 'D', '2026-12-23', EUR, 'close', 'market', 'FMP forex endpoint, EURUSD', '2026-12-24')]
    src += [(r['description'], '', r['period_or_asof'], r['value']+' '+r['unit'], r['id'], r['type'], r['source_url'], '2026-12-24') for r in FACT if not r['description'].startswith(('Closing price', 'Peer:'))]
    return H, src

CV = 448.944; CVN = 38.48889; CK = 11.95; CAP = 18.04

def contracts(m, ws):
    m.title('Contracts', 'Sovereign contracts: what is signed, what is left, and how it turns into revenue', 'Contract values are reported. Revenue recognised to date is MY ESTIMATE because the company does not disclose it. Base-case run-off shown lower down.')
    m.head(ws, 4, ['Contract', 'Signed', 'Value (local m)', 'Currency rate', 'Value US$m', 'Recognised to 31 Oct 2026 (est.)', 'Left to recognise (est.)', 'Structure', 'Source'])
    jp, eu = (round(sum(v[k] for v in SPL.values()), 1) for k in ('jp', 'eu')); fx = f'=Base!$D${m.sr["fx"]}'
    rows = [('SKY Perfect JSAT (Japan)', 'Jan 2025', 230, 1, jp, 'Ten Pelicans, build then operate for about 7 years; outside ACV. Who owns the satellites is not disclosed', SEC+'000183683325000039/exhibit991q42025.htm'),
            ('German-government-funded', 'Jul 2025', 240, fx, eu, 'Dedicated capacity and direct downlink, service from January 2026, partly on satellites from the Japanese programme', SEC+'000183683325000075/exhibit991projectchronospr.htm'),
            ('Swedish Armed Forces ("low nine figures", 120 assumed)', 'Dec 2025', 120, 1, 16.4, 'Sweden owns the satellites; handovers booked on acceptance. About two thirds assumed hardware; the rest sits inside data licences', SEC+'000119312526009922/pl-ex99_1.htm'),
            ('German civil tender (up to 25 incl. options, 15 assumed)', 'Aug 2026', 15, fx, 0, 'Dedicated capacity, five years', SEC+'000119312526381874/pl-ex99_1.htm'),
            ('European defence expansion (after quarter end)', 'Nov 2026', 450.8, fx, 0, 'Dedicated capacity, data and analytics; term mapped to satellite life', REL)]
    r = 4
    for a, b, v, x, rec, s, u in rows:
        r += 1; m.put(ws, r, 1, a); m.put(ws, r, 2, b); m.put(ws, r, 3, v, 'm', '0000FF'); m.put(ws, r, 4, x, '0.0000'); m.put(ws, r, 5, f'=C{r}*D{r}', 'm'); m.put(ws, r, 6, rec, 'm', '0000FF'); m.put(ws, r, 7, f'=E{r}-F{r}', 'm'); m.put(ws, r, 8, s); m.put(ws, r, 9, u)
    r += 1; m.put(ws, r, 1, 'Total', bold=True)
    for c in 'EFG': m.put(ws, r, 'ABCDEFG'.index(c)+1, f'=SUM({c}5:{c}{r-1})', 'm', bold=True)
    r += 2; m.put(ws, r, 1, 'Reported backlog at 31 October 2026 (includes cancellable contracts)'); m.put(ws, r, 5, 778.1, 'm', '0000FF'); m.put(ws, r, 9, REL); b0 = r
    r += 1; m.put(ws, r, 1, 'Less sovereign contracts signed before that date, still to recognise (est.)'); m.put(ws, r, 5, '=-SUM(G5:G8)', 'm')
    r += 1; m.put(ws, r, 1, 'Implied data licence backlog', bold=True); m.put(ws, r, 5, f'=E{r-2}+E{r-1}', 'm', bold=True); db = r
    r += 1; m.put(ws, r, 1, '   as a share of the next year of base-case data revenue'); m.put(ws, r, 5, f"=E{db}/{m.ref('Base','rev_data','fy',1)}", 'p'); m.put(ws, r, 8, 'Under a year of cover fits a book that is mostly annual contracts')
    r += 1; m.put(ws, r, 1, 'Backlog including the November contract', bold=True); m.put(ws, r, 5, f'=E{b0}+E9', 'm', bold=True); m.put(ws, r, 8, 'Management expects year-end backlog "well north of $1 billion"')
    r += 2; m.sec(ws, r, 'Is my FY28 revenue covered? Next-year revenue divided by 12-month backlog at the prior year end', 9); r += 1; m.head(ws, r, ['Year', '', '12-month backlog at year start', 'Revenue that year', 'Revenue / backlog'])
    for y, b, v in (('FY25', 242.4*.67, 244.352), ('FY26', 503.7*.38, 307.727), ('FY27', 900.4*.37, None)):
        r += 1; m.put(ws, r, 1, y); m.put(ws, r, 3, round(b, 1), 'm', '0000FF'); m.put(ws, r, 4, v if v else '='+m.ref('Base', 'rev', 'fy', 0), 'm', '0000FF' if v else None); m.put(ws, r, 5, f'=D{r}/C{r}', 'x')
    r += 1; m.put(ws, r, 1, 'FY28 (49% of October backlog plus first-year November contract revenue)'); m.put(ws, r, 3, f"=0.49*E{b0}+{m.ref('Base','eu_rv','fy',1)}", 'm'); m.put(ws, r, 4, '='+m.ref('Base', 'rev', 'fy', 1), 'm'); m.put(ws, r, 5, f'=D{r}/C{r}', 'x', bold=True); m.put(ws, r, 8, 'Compare with the three rows above: a lower figure means the forecast leans less on business not yet signed')
    r += 2; m.sec(ws, r, 'Base-case sovereign revenue by source', 13); r += 1; m.head(ws, r, ['US$m']+m.fyl); c = {}
    for k, lab in (('ex_cap', 'JSAT, Germany and civil tender (signed before November)'), ('eu_rv', 'November European contract'), ('hw_ex', 'Swedish handovers still to come'), ('ren_rev', 'Renewals of expiring capacity contracts'), ('nc_rev', 'Capacity programmes not yet signed, incl. their renewals'), ('hb_rev', 'Handovers not yet signed')):
        r += 1; m.put(ws, r, 1, lab); c[k] = r
        for y in range(m.Y): m.put(ws, r, 2+y, '='+m.ref('Base', k, 'fy', y), 'm')
    r += 1; m.put(ws, r, 1, 'Share of sovereign revenue already signed', bold=True)
    for y in range(m.Y): C = L(2+y); m.put(ws, r, 2+y, f"=SUM({C}{c['ex_cap']}:{C}{c['hw_ex']})/SUM({C}{c['ex_cap']}:{C}{c['hb_rev']})", 'p', bold=True)
    for n in CASES:
        for k, f in (('ex_cap', 'Contracts!G5+Contracts!G6+Contracts!G8+0.5'), ('eu_rec', '1.0001'), ('hw_ex', 'Contracts!G7')):
            m.checks.append((f'{n}: signed contracts recognise no more than is left ({k})', f"=SUM({m.ref(n,k,'fy',0)}:{L(m.col['fy',10])}{m.R[k]})<={f}"))
    r += 2; m.sec(ws, r, 'How the history split was estimated (US$m)', 13); r += 1; m.head(ws, r, ['Quarter']+list(QE.values()))
    for j, lab in (('data', 'Data licences (estimate)'), ('sov', 'Sovereign programmes over time (estimate)'), ('hand', 'Satellite handovers (reported point-in-time revenue; blank = not disclosed)'), ('nam', 'North America revenue (reported)')):
        r += 1; m.put(ws, r, 1, lab)
        for i, q in enumerate(QE.values()):
            if not (j == 'hand' and q not in PIT): m.put(ws, r, 2+i, round(SPL[q][j], 1), 'm', '0000FF')
    r += 1; m.put(ws, r, 1, 'Rule: Asia-Pacific revenue above its Q4 FY25 level (before JSAT) plus EMEA over-time revenue above its Q3 FY26 level (before the German service began), with both base levels growing 10% a year.', italic=True)
    r += 1; m.put(ws, r, 1, 'If the base levels grew 0% or 19% instead, Q3 FY27 sovereign revenue would be 27 or 19 rather than 23, and data growth over the year 4% or 13% rather than 9%.', italic=True)
    ws.column_dimensions['A'].width = 74
    for i in range(2, 14): ws.column_dimensions[L(i)].width = 14

def convert(m, ws):
    m.title('Convert', 'The $460M convertible and the unused share-sale programme', 'Conversion price 11.95, matures 15 October 2030 (FY31), capped call to 18.04. Treatment switches by itself: every line is a formula driven by the scenario share-price path on Inputs.')
    m.head(ws, 4, ['', *CASES, 'Note']); r = 4
    def row(lab, f, fmt, note='', bold=False):
        nonlocal r; r += 1; m.put(ws, r, 1, lab, bold=bold)
        for i, n in enumerate(CASES): m.put(ws, r, 2+i, f(n, L(2+i)), fmt, bold=bold)
        m.put(ws, r, 5, note); return r
    a = row('Assumed share price at maturity (FY31)', lambda n, C: '='+m.ref(n, 'px', 'fy', 4), 'px', 'Inputs, px_index')
    row('Treatment at maturity', lambda n, C: f'=IF({C}{a}>{CK},"Shares","Repaid in cash")', None, 'Above 11.95 holders take shares; below it the company owes 460 in cash', True)
    row('Cash repaid', lambda n, C: '='+m.ref(n, 'repay_cv', 'fy', 4), 'm', 'Carrying value 448.9. The other 11.1 is paid through the 1.13% effective rate, so total cash out equals 460')
    row('New shares, net of the capped call (m)', lambda n, C: f"={m.ref(n,'conv_cv','fy',4)}/{n}!$D${m.sr['cp_cv']}", '#,##0.0', '38.5m gross. The capped call hands back shares worth the gain between 11.95 and 18.04')
    row('Emergency share sales over ten years ($m)', lambda n, C: f"=SUM({n}!{L(m.col['fy',0])}{m.R['raise_x']}:{L(m.lastcol)}{m.R['raise_x']})", 'm', 'Triggered when cash would fall under the minimum')
    row('DCF: is the convert counted as shares?', lambda n, C: f'=IF({m.val(n,"dcf")}>{CK},"Shares","Debt of 460")', None, 'Decided inside the dilution loop by the value per share it finds, not by the market price')
    y5 = row('Year-5 model price', lambda n, C: '='+m.val(n, 'p5'), 'px', 'Should sit on the same side of 11.95 as the path above (tested on Checks)')
    for i, n in enumerate(CASES): m.checks.append((f'{n}: convert treatment agrees with the model price', f"=(Convert!{L(2+i)}{a}>{CK})=(Convert!{L(2+i)}{y5}>{CK})"))
    m.checks.append(('Convertible is debt once: reported debt equals the convertible carrying value', f"=ABS({m.h('Q','debt','2026-10-31')}-{CV})<0.01"))
    r += 2; m.sec(ws, r, 'What full use of the at-the-market programme would do (1,377.6 left of 1,500)', 5); r += 1; m.head(ws, r, ['Sale price', 'New shares (m)', 'Growth in basic shares', 'Weighted value per share after the sale', 'Note'])
    for k in (8, 12.57, 20, 32):
        r += 1; m.put(ws, r, 1, k, 'px', '0000FF'); m.put(ws, r, 2, f'=1377.6/A{r}', '#,##0.0'); m.put(ws, r, 3, f"=B{r}/{m.named['sh_basic']}", 'p')
        W = '('+'+'.join(f"{n}!$D${m.sr['prob']}*{m.val(n,'val')}" for n in CASES)+')'; m.put(ws, r, 4, f"=({W}*{m.named['sh_basic']}+1377.6)/({m.named['sh_basic']}+B{r})", 'px'); m.put(ws, r, 5, 'Selling above value helps existing holders; below it, it hurts them. Q2 FY27 sales averaged 32.36' if k == 32 else '')
    for c, w in zip('ABCDE', (56, 18, 22, 26, 110)): ws.column_dimensions[c].width = w

EXIT_OLD = {'Bear': 1.5, 'Base': 2.83, 'Bull': 5.52}       # EV/sales in year five before 26 December 2026
XM = dict(s5=(5, 7, 9), s10=(6, 8, 10))                     # fixed rows on the ExitMultiple tab that Inputs points to
NOTES_X = ['The bear uses 0.8 times the middle: Planet loses money today on sales over $100M. Year ten uses its own growth for the year after.', 'Peers are the ten named on the Comps tab before 26 December 2026. Written down before the run: data/processed/multiple_inputs.json.']
def exitmult(m, ws):
    """Year-five and year-ten sale multiples by the shared formula (shared/scripts/fair_multiple.py), worked out live from each case's own growth and margins, times the industry ratio to the power one third."""
    F = lambda a, b, c, d: f'MIN(12,1.55*EXP(2.4*(MIN(0.6,MAX(-0.2,{a}))+2*MIN(0.6,MAX(-0.2,{b})))/3+1.5*(MIN(0.7,MAX(0.2,{c}))-0.2)+1.75*MIN(0.3,MAX(0,{d}))))'
    m.title('ExitMultiple', 'How the sale multiples are set', 'Shared rule of 26 December 2026: what past companies with the same growth and margins sold for (screen/frontier/multiples.md, section 8). It explains about a third of the spread, so one multiple can be far off.')
    m.head(ws, 4, ['Case and year', 'Growth that year', 'Growth the year after', 'Gross margin, full cost', 'Operating margin after stock pay', 'Formula, middle', 'Part of the middle used', 'EV / sales used (feeds Inputs)', 'Before 26 December 2026', 'Lower quartile', 'Upper quartile'])
    for i, n in enumerate(CASES):
        for y, k in ((5, 's5'), (10, 's10')):
            r = XM[k][i]; R = lambda x, z: m.ref(n, x, 'fy', z)
            vals = [(f'{n}, {m.fyl[y]}', None), (f"={R('rev',y)}/{R('rev',y-1)}-1", 'p1'), (f"={R('rev',y+1)}/{R('rev',y)}-1" if y < 10 else f'=B{r}', 'p1'), (f"={R('gp',y)}/{R('rev',y)}", 'p1'), (f"=({R('ebit',y)})/{R('rev',y)}", 'p1'),
                (f'=MIN(12,'+F(f'B{r}', f'C{r}', f'D{r}', f'E{r}')+'*$B$13)', 'n2'), (.8 if n == 'Bear' else 1, 'n2'), (f'=F{r}*G{r}', 'n2'), (EXIT_OLD[n] if y == 5 else None, 'n2'), (f'=F{r}*IF(E{r}<0.05,0.61,0.73)', 'n2'), (f'=F{r}*IF(E{r}<0.05,1.63,1.40)', 'n2')]
            for j, (v, f) in enumerate(vals): m.put(ws, r, 1+j, v, f)
            m.checks.append((f'{n}: sale multiple in {m.fyl[y]} follows the shared formula', f"=ABS(ExitMultiple!H{r}-{n}!$D${m.sr['exit_'+k]})<0.001"))
    pe = list(csv.reader(open(P/'industry_peers.csv')))[1:]; a = 18+len(NOTES_X)
    m.put(ws, 12, 1, 'Industry ratio: middle of the peers below', bold=True); m.put(ws, 12, 2, f'=MEDIAN(H{a}:H{a+len(pe)-1})', 'n2', bold=True); m.put(ws, 13, 1, 'It counts to the power one third', bold=True); m.put(ws, 13, 2, '=MIN(2,MAX(0.5,B12))^(1/3)', 'n2', bold=True)
    r = 14
    for t in NOTES_X: r += 1; m.put(ws, r, 1, t, italic=True)
    m.sec(ws, a-2, 'Industry peers: do they sell above or below what growth and margins say?', 9); m.head(ws, a-1, ['Company', 'EV / sales', 'Growth this year', 'Growth next year', 'Gross margin', 'Operating margin', 'Formula, middle', 'EV / sales over formula', 'Source'])
    for i, x in enumerate(pe):
        r = a+i; m.put(ws, r, 1, x[0]); [m.put(ws, r, 2+j, float(v), 'n2' if j == 0 else 'p1', '0000FF') for j, v in enumerate(x[1:6])]; m.put(ws, r, 7, '='+F(f'C{r}', f'D{r}', f'E{r}', f'F{r}'), 'n2'); m.put(ws, r, 8, f'=MIN(40,MAX(0.2,B{r}))/G{r}', 'n2'); m.put(ws, r, 9, x[6]+' (read '+x[7]+')')
    ws.column_dimensions['A'].width = 42
    for c in 'BCDEFGHIJK': ws.column_dimensions[c].width = 15
SALE_YEARS = {2: {'Base': 0.712, 'Bull': 1.198}, 3: {'Base': 0.664}, 4: {'Base': 0.646}}    # share price path before the limit, as a multiple of today's price, in the years with share sales
def newshares(m, ws):
    """New shares must not create value: they are sold at the lower of the price path and what the case itself is worth that year."""
    m.title('NewShares', 'At what price are new shares sold?', 'Shared rule of 26 December 2026: at the lower of the share price path and what the case itself is worth, so a sale adds no value.'); r = 3; ok = []
    for y, mk in SALE_YEARS.items():
        r += 1; ns = [n for n in CASES if mk.get(n) is not None]; m.head(ws, r, [m.fyl[y], *ns, *['']*(3-len(ns)), 'Note']); S = lambda n, k: f"{n}!$D${m.sr[k]}"; R = lambda n, k: m.ref(n, k, 'fy', y); a = r+1; cs = 'BCD'[:len(ns)]
        rows = [('Share price path', [f"={mk[n]}*{m.G['price']}" for n in ns], 'px', "Drawn through the case's own year-5 and year-10 prices"), ('What the case is worth then', [f"={m.val(n,'val')}*(1+{S(n,'wacc')})^(({n}!{L(m.col['fy',y])}$5-{m.G['valdate']})/365.25)" for n in ns], 'px', 'Value per share today, grown at the discount rate'), ('Price the new shares get', [f'=MIN({c}{a},{c}{a+1})' for c in cs], 'px', 'The lower of the two'),
            ('Money raised', [f"={R(n,'raise_s')}+{R(n,'raise_x')}" for n in ns], 'm', ''), ('Shares sold (m)', [f'={c}{a+3}/{c}{a+2}' for c in cs], 'n2', ''), ('Shares given to staff (m)', [f"={R(n,'sbc')}*{S(n,'sbc_dil')}/{c}{a}" for c, n in zip(cs, ns)], 'n2', 'At the share price path: they are not sold'), ('Average price of all new shares', [f"=({c}{a+3}+{c}{a+5}*{c}{a})/MAX(0.000001,{c}{a+4}+{c}{a+5})" for c in cs], 'px', ''), ('Price the model uses', [f"={R(n,'px')}" for n in ns], 'px', "Typed in Inputs as a multiple of today's price")]
        for i, (lab, vs, f, w) in enumerate(rows):
            m.put(ws, a+i, 1, lab, bold=i in (2, 7)); m.put(ws, a+i, 5, w)
            for j, v in enumerate(vs): m.put(ws, a+i, 2+j, v, f, bold=i in (2, 7))
        ok += [f'ABS(NewShares!{c}{a+7}/NewShares!{c}{a+6}-1)<0.02' for c in cs]; r = a+len(rows)
    m.checks.append(('NewShares: new shares are sold no higher than the case is worth', f"=AND({','.join(ok)})")); ws.column_dimensions['A'].width = 40; ws.column_dimensions['E'].width = 60
    for c in 'BCD': ws.column_dimensions[c].width = 13

def sotp(m, ws):
    m.title('SumOfParts', 'My own peers by segment (a test since 26 December 2026), and a simple sum of the parts today', 'Until that day these peer multiples set the year-five price. Now the shared formula does (ExitMultiple tab). Weights are each segment\'s cash gross margin in FY32 before fixed costs.')
    m.head(ws, 4, ['Year-5 multiple from my own peers (test)', *CASES, 'Note']); r = 4; seg = (('data', 'Data licences', 'c_d'), ('sov', 'Sovereign capacity', 'c_s'), ('hand', 'Satellites sold', 'c_h')); mu = {'data': (1.8, 22, 28), 'sov': (1.0, 12, 15), 'hand': (.4, 8, 10)}
    nt = {'data': 'Bear on sales: near Planet\'s own 2024 average. Base and bull on EBITDA after stock comp, above large defence contractors because that profit is still growing over 20% a year', 'sov': 'Fixed-term contracts that need new satellites: between Viasat 10x and L3Harris 14x', 'hand': 'One-off hardware sales: below defence contractors'}
    for k, lab, cc in seg:
        r += 1; m.put(ws, r, 1, lab+': multiple (bear = EV/sales, others = EV/EBITDA after stock comp)'); m.put(ws, r, 5, nt[k])
        for i in range(3): m.put(ws, r, 2+i, mu[k][i], 'x', '0000FF')
    for k, lab, cc in seg:
        r += 1; m.put(ws, r, 1, lab+': weight (bear = share of sales, others = share of margin)')
        for i, n in enumerate(CASES):
            v = lambda a, b: m.ref(n, 'rev_'+a, 'fy', 5) if i == 0 else f"{m.ref(n,'rev_'+a,'fy',5)}*(1-{m.ref(n,b,'fy',5)})"
            m.put(ws, r, 2+i, f"={v(k,cc)}/("+'+'.join(v(a, b) for a, _, b in seg)+')', 'p')
    r += 1; m.put(ws, r, 1, 'Blended multiple'); b = r
    for i in range(3): C = L(2+i); m.put(ws, r, 2+i, f'=SUMPRODUCT({C}5:{C}7,{C}8:{C}10)', 'x')
    r += 1; m.put(ws, r, 1, 'EBITDA after stock comp as share of EBITDA before it, FY32'); m.put(ws, r, 5, 'Peer figures are after stock comp; the engine applies its multiple before it')
    for i, n in enumerate(CASES): m.put(ws, r, 2+i, 1 if i == 0 else f"={m.ref(n,'ebitda','fy',5)}/{m.ref(n,'ebitda_adj','fy',5)}", 'p')
    r += 1; m.put(ws, r, 1, 'Multiple this supports on the engine basis', bold=True); e = r
    for i in range(3): C = L(2+i); m.put(ws, r, 2+i, f'={C}{b}*{C}{r-1}', 'x', bold=True)
    r += 1; m.put(ws, r, 1, 'As EV / sales in FY32'); m.put(ws, r, 5, 'The word with these is in the memo')
    for i, n in enumerate(CASES): C = L(2+i); m.put(ws, r, 2+i, f'={C}{e}' if i == 0 else f"={C}{e}*{m.ref(n,'ebitda_adj','fy',5)}/{m.ref(n,'rev','fy',5)}", 'x')
    r += 1; m.put(ws, r, 1, 'EV / sales the model uses (shared formula)')
    for i, n in enumerate(CASES): m.put(ws, r, 2+i, f"={n}!$D${m.sr['exit_s5']}", 'x')
    r += 2; m.sec(ws, r, 'What the pieces are worth today (US$m)', 5); r += 1; m.head(ws, r, ['Piece', 'Low', 'Middle', 'High', 'Basis'])
    td = round(sum(SPL[q]['data'] for q in ('Q4FY26', 'Q1FY27', 'Q2FY27', 'Q3FY27')), 1)
    def row(lab, vals, fmt, why='', bold=False):
        nonlocal r; r += 1; m.put(ws, r, 1, lab, bold=bold); m.put(ws, r, 5, why); [m.put(ws, r, 2+i, v, fmt, '0000FF' if not isinstance(v, str) else None, bold=bold) for i, v in enumerate(vals)]; return r
    a = row('Data licences: EV / trailing sales', (1.5, 3.6, 5.6), 'x', 'Planet in 2024 1.5x; Spire 3.6x; BlackSky 5.6x (which grows about 30%, three times faster)')
    s0 = row(f'Data licences: value on {td} of trailing revenue (estimate)', [f'={C}{a}*{td}' for C in 'BCD'], 'm')
    row('Signed sovereign contracts: cash margin after capex, discounted', [f'=Contracts!$G$10*{v}' for v in (.20, .33, .45)], 'm', 'Left to recognise x share kept: about 48% after 30% running cost and 22% capex, cut by about 30% for timing, before any overhead')
    row('Programmes not yet signed', (0, 400, 1000), 'm', 'Middle: about 400 a year signed at a 10% margin after overhead, worth 10 years of it. High: 2.5 times that')
    s1 = row('Cash', (796.24,)*3, 'm', 'Includes 269 that customers paid in advance'); tot = row('Total before the convertible', [f'=SUM({C}{s0}:{C}{s1})' for C in 'BCD'], 'm', bold=True)
    N = m.named; o = lambda P: f"SUMPRODUCT(({P}>{N['opt_k']})*{N['opt_n']}*(1-{N['opt_k']}/{P}))"
    p0 = row('First pass: per basic share, notes as debt', [f"=({C}{tot}-460)/{N['sh_basic']}" for C in 'BCD'], 'px')
    pp = row('Per diluted share', [f"=IF({C}{p0}>{CK},{C}{tot}/({N['sh_basic']}+{o(C+str(p0))}+{CVN}),({C}{tot}-460)/({N['sh_basic']}+{o(C+str(p0))}))" for C in 'BCD'], 'px', 'The notes are debt when the result is under 11.95 and shares when it is above, never both. No charge for central costs, so this flatters the total', True)
    m.checks.append(('Sum of the parts: convertible counted once', f"=ABS((SumOfParts!C{tot}-460)/SumOfParts!C{pp}-{N['sh_basic']})<10"))
    row('Peer cross-check: median EV/sales on trailing revenue, notes as debt', [f"=(Comps!G{m_comp(m)}*{m.ref('Base','ttm','aq',m.ppy-1)}+796.24-460)/{N['sh_basic']}"], 'px', 'The engine\'s own figure on the Comps tab adds the conversion shares and also leaves the notes in, so I use this one')
    ws.column_dimensions['A'].width = 74; ws.column_dimensions['E'].width = 110
    for c in 'BCD': ws.column_dimensions[c].width = 13
def m_comp(m): return 5+len(m.c['peers'])

def market_tab(m, ws):
    m.title('MarketCheck', 'Does the forecast fit the market?', 'Market size from Novaspace (secondary). Awards compared with what Planet has signed since January 2025.')
    m.head(ws, 4, ['US$m', *CASES, 'Note']); r = 4
    def row(lab, f, fmt, note=''):
        nonlocal r; r += 1; m.put(ws, r, 1, lab)
        for i, n in enumerate(CASES): m.put(ws, r, 2+i, f(n, L(2+i)), fmt)
        m.put(ws, r, 5, note)
    row('Data revenue FY34', lambda n, C: '='+m.ref(n, 'rev_data', 'fy', 7), 'm0', 'Calendar 2033')
    row('Commercial Earth-observation data and services market in 2033', lambda n, C: 8000, 'm0', 'Over $8B in 2033, about 5% yearly growth: https://satellitemarkets.com/market-trends/commercial-earth-observation-market-reach-us-8-billion-2033')
    row('Implied share', lambda n, C: f'={C}5/{C}6', 'p', 'Management puts today\'s share under 5% excluding satellite services')
    row('Sovereign awards a year, average FY28 to FY37', lambda n, C: f"=AVERAGE({m.ref(n,'aw','fy',1)}:{L(m.lastcol)}{m.R['aw']})", 'm0', 'Signed in the 24 months to December 2026: about 1,100, or 550 a year, of which 480 is one contract')
    row('Yearly Earth-observation satellite manufacturing market', lambda n, C: 15210, 'm0', '152.1B over 2024-2034, mostly closed national programmes: https://philab.esa.int/wp-content/uploads/sites/3/2026/06/01_novaspace.pdf')
    row('Awards as share of that market', lambda n, C: f'={C}8/{C}9', 'p')
    row('Ten-year revenue growth per year from the last twelve months', lambda n, C: f"=({m.ref(n,'rev','fy',10)}/{m.ref(n,'ttm','aq',m.ppy-1)})^(1/10)-1", 'p')
    for c, w in zip('ABCDE', (62, 14, 14, 14, 120)): ws.column_dimensions[c].width = w

WHATIF = [('As modelled', 3.53, 10.06, 4.26), ('My own peers\' sale multiples, as before 26 December 2026 (bear 1.5, base 2.83, bull 5.52 times sales)', 3.25, 10.64, 4.19),
    ('Sale multiples 1.75 times higher: buyers keep all of today\'s premium for Planet', 5.01, 13.49, 5.81), ('Sale multiples doubled', 5.50, 14.63, 6.33), ('Sale multiples three times higher', 7.47, 19.19, 8.40),
    ('Sovereign capex 13% of contract value in the base case (model 22%)', 4.16, 10.06, 4.57), ('Sovereign capex 30%', 2.98, 10.06, 3.98),
    ('Data growth 5 points lower in the base case', 1.84, 10.06, 3.41), ('Data growth 4 points higher', 5.42, 10.06, 5.20), ('Awards of 550 a year in FY28 instead of 442', 4.07, 10.06, 4.53),
    ('Margin stays at the FY37 level for good', 3.33, 10.03, 4.15), ('New programmes never renewed (before the review)', 3.41, 9.49, 4.08),
    ('All US sales 10% lower from FY28 in every case (at most what 10% off US government sales can cost; US revenue was 123.9 in FY26)', 3.16, 9.43, 3.90), ('US sales 38 a year lower from FY28 (the whole fall in public US orders, 60.0 to 21.8, taken as lost sales)', 2.48, 8.14, 3.23),
    ('No value for tax losses left after FY37', 3.44, 10.06, 4.21), ('Odds before the review (35/45/20)', 3.53, 10.06, 4.16)]
def whatif(m, ws):
    m.title('WhatIf', 'What one change does to the value per share', 'STATIC: each line is a full rebuild run on 26 December 2026 at a price of 12.57. A refresh does not update it. To repeat a line, change the input on Inputs.')
    m.head(ws, 4, ['One change at a time', 'Base', 'Bull', 'Weighted'])
    for i, x in enumerate(WHATIF):
        for j, v in enumerate(x): m.put(ws, 5+i, 1+j, v, 'px' if j else None)
    ws.column_dimensions['A'].width = 84

MP = dict(eq=(6, 21, 36), nol=(14, 29, 44))      # fixed rows on the MarginPath tab that Inputs points to
def margin_path(m, ws):
    m.title('MarginPath', 'Years 11 to 20: the margin climbs in steps, and leftover tax losses are used', 'The engine applies one terminal margin from year 11. A jump from the FY37 margin to the 20-year margin overnight would overstate value, so this tab finds the constant margin worth the same as a gradual climb.')
    for i, n in enumerate(CASES):
        r = MP['eq'][i]; s = lambda k: f'{n}!$D${m.sr[k]}'; m.head(ws, r-2, [n, 'Value', 'Year after FY37', *range(1, 11)]); hd = r-2; w, g, ro, d = s('wacc'), s('tg'), s('ronic'), m.val(n, 'd'); T = f"(({n}!{L(m.lastcol)}$5-{m.G['valdate']})/365)"
        m.put(ws, r-1, 1, 'Operating margin in FY37'); m.put(ws, r-1, 2, f"={m.ref(n,'ebit','fy',10)}/{m.ref(n,'rev','fy',10)}", 'p')
        m.put(ws, r, 1, 'Constant margin with the same value (feeds Inputs)', bold=True); m.put(ws, r, 2, f"=(SUMPRODUCT(D{r+3}:M{r+3},D{r+4}:M{r+4})+B{r+1}*{s('tm_end')})/(SUM(D{r+4}:M{r+4})+B{r+1})", 'p', bold=True)
        m.put(ws, r+1, 1, 'Weight of the years after year 20'); m.put(ws, r+1, 2, '='+m.fade_tv(1, w, g, ro, d, 10), '0.00')
        labs = ('Revenue relative to FY37', 'Operating margin', 'Weight: cash flow per point of margin, discounted to FY37', 'Tax losses at start of year', 'Tax losses used'); m.put(ws, r+7, 1, 'Tax losses left after ten more years are ignored', italic=True)
        for j, lab in enumerate(labs): m.put(ws, r+2+j, 3, lab)
        for k in range(1, 11):
            C = L(3+k); K = f'{C}${hd}'; m.put(ws, r+2, 3+k, f'=EXP({K}*LN(1+{g})+{d}*({K}-{K}*({K}+1)/22))', '0.00'); m.put(ws, r+3, 3+k, f"=$B${r-1}+({s('tm_end')}-$B${r-1})*{K}/10", 'p')
            m.put(ws, r+4, 3+k, f'={C}{r+2}*(1-(EXP(LN(1+{g})+{d}*(1-{K}/11))-1)/{ro})/(1+{w})^({K}-0.5)', '0.00')
            m.put(ws, r+5, 3+k, f"={m.ref(n,'nol_u','fy',10)}" if k == 1 else f'={L(2+k)}{r+5}-{L(2+k)}{r+6}', 'm'); m.put(ws, r+6, 3+k, f"=MIN({C}{r+5},{s('nol_lim')}*MAX(0,{m.ref(n,'rev','fy',10)}*{C}{r+2}*{C}{r+3}))", 'm')
        z = MP['nol'][i]; m.put(ws, z, 1, 'Value today of tax losses used after FY37 (feeds Inputs)', bold=True); m.put(ws, z, 2, f"=SUMPRODUCT(D{r+6}:M{r+6},1/(1+{w})^(D{hd}:M{hd}-0.5))*{s('tax_rate')}/(1+{w})^{T}", 'm', bold=True)
    ws.column_dimensions['A'].width = 56; ws.column_dimensions['B'].width = 12; ws.column_dimensions['C'].width = 52

def takeout(m, si):
    """Bear floor: a buyer pays a sales multiple for the archive, contracts and fleet at the end of FY30."""
    c = L(m.col['fy', 3]); x = lambda k: f"{c}{m.pos[k]}"; sc = lambda k: f'$D${m.sr[k]}'
    return f"=MAX(0.01,({sc('to_s')}*{x('rev')}+{x('cash')}-460)/{x('sh')})/(1+{sc('wacc')})^(({c}$5-{m.G['valdate']})/365)"

def config():
    H, src = history(); q = H['Q']['2026-10-31']; date, price = market.close('PL')
    est = {int(e['date'][:4]): e for e in json.load(open(P.parent/'raw/fmp_estimates.json'))['financial-estimates']}
    B = lambda be, ba, bu: {'Bear': be, 'Base': ba, 'Bull': bu}; ser = []
    def s(k, lab, u, f, v, why, source=JUDG, *seed): ser.append((k, lab, u, f, v, why, source, *seed))
    s('px_index', 'Share price path (multiple of today)', 'x', 'n2', B([1, 0.526, 0.332, 0.245, 0.208, 0.194, 0.19, 0.185, 0.179, 0.174, 0.182], [1, 0.819, 0.49, 0.502, 0.523, 0.65, 0.727, 0.821, 0.912, 1.009, 1.113], [1, 1.081, 1.042, 1.311, 1.419, 1.514, 1.771, 2.068, 2.406, 2.795, 3.207]),
      ['Falls with revenue; stays under 11.95, so the convert must be repaid in cash', 'Follows this case\'s own year-5 and year-10 values. The side of 11.95 it lands on at maturity decides the convert', 'Follows this case\'s own values. Near 18 at maturity, so the capped call still covers almost all of the gain above 11.95'], 'Set to this model\'s own year-5 and year-10 prices (solved again on 26 December 2026). New shares sell at the lower of this path and the case\'s own worth, so a year with a share sale holds the average price of all new shares (NewShares tab)')
    # ---- data licences
    s('d_ndr', 'Data licences: revenue kept and expanded from existing customers (excl. Ukraine)', '%', 'p', B([1.0, .97, .98, .99, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0], [1.0, 1.06, 1.06, 1.055, 1.055, 1.05, 1.05, 1.045, 1.045, 1.04, 1.04], [1.0, 1.11, 1.11, 1.105, 1.10, 1.095, 1.09, 1.085, 1.08, 1.075, 1.07]),
      ['US agencies keep trimming and commercial customers do not grow. Three years under 100%, then flat', 'Reported retention is 109-116%, but it counts dedicated capacity contracts. My estimate of plain data growth is about 9% over the last year, so I use 106% plus new customers', 'Artificial intelligence products and the Owl daily one-metre fleet lift spending; near the reported 110%'], REL)
    s('d_new', 'Data licences: revenue from new customers, % of prior year', '%', 'p', B([.01]+[.02]*10, [.02, .05, .05, .05, .045, .045, .04, .04, .035, .035, .03], [.025, .07, .075, .075, .07, .065, .06, .055, .05, .045, .04]), 'Customer count fell from 1,018 to 897 in two years and is no longer published, so new customers are few and large. First column is Q4 growth over Q3', K26)
    s('ukr', 'Ukraine revenue (shown inside data licences)', '$m', 'm', B([9, 24, 8, 0, 0, 0, 0, 0, 0, 0, 0], [9, 36, 32, 26, 22, 20, 20, 20, 20, 20, 20], [9, 38, 40, 42, 44, 46, 48, 50, 52, 54, 56]),
      ['A ceasefire or a donor pulls funding in 2027', '35.9 in FY26, 12% of revenue. War-related demand should fade even if it does not stop', 'Becomes a permanent monitoring customer'], K26+'R51.htm')
    # ---- sovereign programmes
    s('ex_cap', 'Signed capacity contracts before November (JSAT, Germany, civil tender): revenue', '$m', 'm', B([24, 82, 72, 62, 52, 40, 30, 16, 6, 0, 0], [26, 98, 88, 74, 58, 40, 20, 8, 0, 0, 0], [26, 102, 92, 76, 58, 38, 18, 4, 0, 0, 0]), ['Milestones slip by about a year and one option is dropped', 'Estimated run-off of what is left (Contracts tab). Q3 FY27 ran at about 23 a quarter on my estimate', 'On time'], Q3+'R13.htm; my estimate')
    s('eu_rec', 'November European contract: share recognised', '%', 'p', B([0, .04, .08, .10, .11, .11, .11, .11, .09, 0, 0], [.004, .09, .145, .15, .15, .15, .15, .11, .046, 0, 0], [.006, .11, .16, .16, .16, .16, .15, .094, 0, 0, 0]), ['Starts late and a quarter of it is never delivered', 'Management: immaterial in FY27, grows in FY28 and again in FY29. Term mapped to satellite life, about seven years like JSAT', 'Faster start on satellites already in orbit'], CALL)
    s('aw_n', 'New sovereign programmes signed (average number per year)', '#', 'n2', B([0]+[.8]*10, [.2]+[2.6, 2.7, 2.8, 2.9, 3.0, 3.1, 3.2, 3.3, 3.4, 3.5], [.4, 3.4, 4.0, 4.5, 4.9, 5.2, 5.5, 5.8, 6.0, 6.2, 6.4]),
      ['Europe buys from ICEYE, Airbus or its own industry; about four deals every five years', 'The pace of the last two years: five programmes in the 23 months to November 2026, or 2.6 a year, with slow growth after that', 'Converts most of the $1B near-term pipeline in two years, then keeps winning'], REL+'; '+CALL)
    s('aw_v', 'Average value per programme', '$m', 'm', B([110]*11, [170]+[round(170*1.02**i, 1) for i in range(10)], [170]+[round(185*1.03**i, 1) for i in range(10)]), ['Smaller deals only', 'The company says its 20-plus opportunities average $170M. The five signed deals average about 220, but 481 of that is one contract; without it they average about 155', 'A little above the company\'s own average'], IDAY)
    s('ren_r', 'Share of expiring sovereign capacity revenue that is renewed', '%', 'p', B([.3]*11, [.6]*11, [.85]*11), ['Customers move to national systems', 'Applies to signed contracts as they run off and to new programmes six years after signing. No sovereign contract has reached its end yet, so there is no record. Data retention is above 100%, but governments also build their own fleets. Weak evidence', 'Customers stay'], JUDG)
    s('nc_conv', 'Unsigned capacity programmes: share of opening backlog earned per year', '%', 'p', B([.1]+[.16]*10, [.1, .18, .19, .19, .19, .19, .19, .19, .19, .19, .19], [.1]+[.20]*10), 'Build then operate over five to seven years: about a fifth of what is left each year', CALL)
    s('hw_ex', 'Swedish satellites still to hand over', '$m', 'm', B([1, 18, 18, 8, 0, 0, 0, 0, 0, 0, 0], [2.5, 32, 22, 6, 0, 0, 0, 0, 0, 0, 0], [5, 40, 20, 0, 0, 0, 0, 0, 0, 0, 0]), ['Slips', 'First handover booked about 14 in Q2 FY27. Contract is worth a "low nine-figure" sum; I assume 120, about two thirds of it hardware. Weak evidence', 'Earlier'], SEC+'000119312526009922/pl-ex99_1.htm; '+JUDG)
    # ---- costs
    s('c_d', 'Cash cost of data revenue: partner fees, support, delivery (% of data revenue)', '%', 'p', B([.125]+[.135]*10, [.125]*11, [.125, .12, .115, .115, .11, .11, .11, .11, .11, .11, .11]), 'Cost split is not disclosed. Fitted with the three lines below to Q1, Q2 and Q3 FY27 cash cost of revenue (33.0, 39.9 and 34.1)', Q3+'R35.htm; '+JUDG)
    s('c_s', 'Cash cost of sovereign capacity and operations (% of revenue)', '%', 'p', B([.33, .36, .38, .38, .38, .38, .38, .38, .38, .38, .38], [.32, .32, .31, .31, .30, .30, .30, .30, .30, .30, .30], [.31, .30, .29, .28, .27, .27, .27, .27, .27, .27, .27]), ['Fixed-price contracts overrun', 'Company says these contracts dilute margin at first. Planet-owned satellites also carry depreciation, charged separately', 'Repeat builds'], CALL)
    s('c_h', 'Cash cost of satellites handed over (% of revenue)', '%', 'p', B([.75]+[.78]*10, [.65]+[.66]*10, [.62]+[.60]*10), 'Hardware sold: Q2 FY27 cash cost rose about 7 when 14 of handover revenue was booked. Weak evidence', Q3+'R13.htm; '+JUDG)
    s('c_f', 'Fixed cost of revenue: hosting, ground stations, satellite operations', '$m', 'm', B([15, 62, 59, 57, 57, 58, 59, 60, 61, 62, 63], [15.8, 66, 71, 76, 81, 86, 91, 96, 101, 106, 111], [15, 68, 76, 85, 94, 103, 112, 121, 130, 139, 148]), 'Google hosting alone is 33.4 of minimum commitment in FY28; the contract ends in January 2028 and resets', Q3+'R31.htm; '+JUDG)
    s('rd', 'R&D (cash, net of partner funding)', '$m', 'm', B([31, 126, 106, 88, 80, 79, 80, 82, 84, 86, 88], [31, 136, 148, 160, 171, 181, 191, 200, 209, 218, 226], [32, 146, 170, 198, 228, 258, 288, 318, 348, 378, 408]),
      ['Cut by more than a third over three years once growth stalls, and Owl is delayed', '29.1 in Q3 after 4.9 of Google funding for the Suncatcher project. Nine-month spending grew 44% on the year, so I keep it rising', 'Funds Owl and more payloads'], Q3+'R35.htm')
    s('sm', 'Sales and marketing (cash)', '$m', 'm', B([20, 80, 68, 58, 54, 54, 55, 56, 57, 58, 59], [20.5, 88, 97, 106, 114, 122, 129, 136, 143, 149, 155], [21, 94, 112, 131, 150, 169, 188, 207, 225, 243, 260]), ['Cut by a third', 'Q3 18.6. Management says it is expanding the global sales team', 'Grows with awards'], Q3+'R35.htm; '+CALL)
    s('ga', 'General and administrative (cash, excl. litigation)', '$m', 'm', B([17, 68, 60, 53, 50, 50, 51, 52, 53, 54, 55], [17.8, 73, 78, 83, 88, 92, 96, 100, 104, 108, 112], [18, 76, 86, 96, 107, 118, 129, 140, 150, 160, 170]), ['Cut by a quarter', 'Q3 16.0, up 26% on the year', 'Grows, but slower than revenue'], Q3+'R35.htm')
    s('lit', 'Litigation and other one-off costs', '$m', 'm', [3, 2]+[0]*9, '4.5 in Q3 and 10.3 in nine months. Accrual was nil at 31 October; the Delaware settlement pays out in January 2027', Q3+'R18.htm')
    s('sbc_pct', 'Stock compensation as % of revenue', '%', 'p', B([.142, .13, .12, .11, .105, .10, .095, .09, .09, .09, .09], [.142, .125, .115, .107, .10, .093, .087, .081, .076, .072, .068], [.142, .118, .103, .092, .083, .075, .069, .064, .06, .057, .055]), 'Q3 FY27 14.9%, FY26 17.9%', Q3+'R25.htm')
    # ---- capital
    s('cx_f', 'Capex: own fleet, ground, software', '$m', 'm', B([18, 60, 50, 45, 45, 46, 47, 48, 49, 50, 51], [18, 76, 80, 82, 84, 86, 88, 91, 94, 97, 100], [20, 88, 102, 112, 120, 128, 136, 143, 150, 157, 164]),
      ['Cut to the minimum that keeps the daily scan running; it cannot go to zero because satellites wear out', 'Total was 50 in FY25 before sovereign work. Adds the Owl fleet. The company targets 5-8% of revenue for maintenance; it averaged 17% over FY21-25, so I stay above target', 'Bigger Owl fleet'], IDAY)
    s('cx_eu', 'Capex: satellites for the November contract', '$m', 'm', B([6, 30, 32, 20, 6, 0, 0, 0, 0, 0, 0], [10, 38, 34, 18, 6, 0, 0, 0, 0, 0, 0], [10, 38, 34, 18, 6, 0, 0, 0, 0, 0, 0]), 'About 22% of contract value, same ratio as below. No figure is disclosed. Management says customers on these contracts do not take ownership, so the satellites are Planet\'s capex', JUDG)
    s('cx_s', 'Capex: other sovereign capacity (% of programme value signed, averaged over two years)', '%', 'p', B([.27]*11, [.22]*11, [.20]*11), 'FY26 and FY27 capex together is about 190. Take off about 100 for the own fleet (50 a year in FY25) and about 90 remains, or 17% of the roughly 520 of capacity contracts signed before November. (Swedish satellites are built for sale and go through inventory, so they are not in the 520.) The Japanese satellites are unfinished, so I use 22%. The finance chief says customers of dedicated capacity do not take ownership of the hardware; who owns the Japanese satellites is not disclosed. Weak evidence; tested at 13% and 30%', K26+'R8.htm; '+JUDG)
    s('dep_core_r', 'Depreciation rate on fixed assets', '%', 'p', [.165, .175, .185, .195, .20, .205, .21, .21, .21, .21, .21], 'Q3 FY27: 9.2 of depreciation on 218 of assets is 17% a year; 99 of satellites are still being built. Lives are 2.5 to 9 years', K26+'R14.htm')
    s('amort_d', 'Amortization of acquired intangibles', '$m a year', 'm', [1.7, 6.2, 5.6, 5.2, 4.4, 3.0, .6, 0, 0, 0, 0], 'Schedule in the 10-K plus licensed imagery; 5.2 in nine months', K26)
    s('cash_yield', 'Interest earned on cash', '%', 'p', [.037, .036, .034]+[.033]*8, '19.3 in nine months on about 750 of average cash is 3.4% a year; Q3 ran higher', Q3)
    for k, lab, v, why in [('ar', 'Receivables', [.18, .18, .175, .17, .17, .165, .165, .16, .16, .16, .16], '14.9% at October; year ends run higher (27% in January 2026, 23% in January 2025)'), ('inv', 'Inventory (satellites built for sale)', [.045, .05, .045, .04, .04, .04, .04, .04, .04, .04, .04], '3.9% at October and rising; management points to more inventory purchases'),
                       ('oca', 'Prepaid and other current assets', [.155, .14, .13, .12, .115, .11, .105, .10, .10, .10, .10], '16% at October, mostly launch and hardware prepayments'), ('ap', 'Accounts payable', [.012, .015, .017, .018, .02, .02, .02, .02, .02, .02, .02], '0.7% at October, 3.4% at January 2026'), ('ocl', 'Accrued and other current liabilities', [.125, .11, .105, .10, .10, .10, .10, .10, .10, .10, .10], '12.3% at October')]:
        s(k+'_pct', lab+' as % of revenue', '%', 'p', v, why, Q3+'R2.htm')
    s('cl_pct', 'Customer money received in advance, as % of revenue', '%', 'p', B([.72, .55, .46, .42, .39, .36, .34, .32, .30, .29, .28], [.92, .74, .62, .54, .48, .44, .41, .38, .36, .34, .32], [1.0, .84, .72, .63, .56, .51, .47, .44, .42, .40, .38]),
      ['Early payments come in smaller and the balance is worked off', '66.6% at October. Management says FY27 free cash flow could reach nine figures on contract milestones, which needs about 135 in Q4. I allow about two thirds of that. The balance then stays near 400 in dollars', 'The milestone lands in full'], Q3+'R2.htm; '+CALL)
    # ---- convert (formulas filled in below)
    s('conv_cv', 'Convertible turned into shares', '$m', 'm', [0]*11, 'FORMULA in FY31: converts if the price path is above 11.95 at the October 2030 maturity', Q3+'R20.htm')
    s('repay_cv', 'Convertible repaid in cash', '$m', 'm', [0]*11, 'FORMULA in FY31: repaid if the price path is at or below 11.95', Q3+'R20.htm')
    s('rate_cv', 'Interest rate on the convertible (effective)', '%', 'p', [.0113]*11, '0.50% coupon plus issue costs. The model pays the full 1.13% in cash, which adds up to the 11.1 gap between 448.9 carried and 460 owed', Q3+'R20.htm')
    s('eq_raise', 'Planned share sale (at-the-market programme)', '$m', 'm', B([0]*11, [0, 0, 63.7, 70.7, 78.4, 0, 0, 0, 0, 0, 0], [0, 0, 250, 0, 0, 0, 0, 0, 0, 0, 0]), ['None planned: any raise is forced and happens at a low price. Stock pay alone takes the count to 1.25 times', '15.0m shares a year in FY29 to FY31 at this case\'s own price, so that the count grows 1.3 times in five years, as at past companies. Planet\'s own record is 1.41 times (260.1m on 7 December 2021, 367.1m on 7 December 2026). Cash covers this case, so the money mostly stays in the bank', 'Management sold 122 at an average 32.36 in June-July 2026 and would likely sell again into strength'], Q3+'R20.htm')

    c = lambda k, lab, u, f, v, why, so=JUDG: (k, lab, u, f, v, why, so); d9 = sum(SPL[x]['data'] for x in ('Q1FY27', 'Q2FY27', 'Q3FY27'))
    scal = [
        c('prob', 'Probability', '%', 'p', [.30, .50, .20], 'Set against the record of companies this size (sales under 325 in 2015 dollars) over ten years, 1950-2015: about 22% grew less than 5% a year after inflation, 18% grew more than 20%. Bear 30%: above the 22% because Planet loses money, 83% of sales are to governments and one country at war was 12% of FY26. Bull 20%: 20% growth before inflation for ten years, and margins the company has never earned. Base 50%: near-term growth is mostly signed'),
        c('wacc', 'Discount rate', '%', 'p', .11, '10-year Treasury 5.03% plus about 6 points. Higher than a profitable defence company because there is no GAAP profit and much of the value sits beyond year 10; lower than a beta of 2.3 implies because there is net cash and signed work. Same in every case', 'US Treasury 2026-12-23; StockAnalysis beta 2.29'),
        c('tg', 'Terminal growth', '%', 'p', [.02, .0325, .035], 'Data market itself grows about 5% a year to 2033; nominal economy after that'),
        c('tm_end', 'Operating margin reached after 20 years (after stock comp)', '%', 'p', [.05, .16, .23], 'Company targets 25%+ EBITDA before stock comp. Take off stock comp near 6% and depreciation near 9% and that is about 10%. Base assumes it beats its own target; bull assumes a scaled data business', IDAY),
        c('tm', 'Terminal operating margin used in the DCF', '%', 'p', [f'=MarginPath!$B${r}' for r in MP['eq']], 'FORMULA: the margin moves in even steps from the FY37 level to the 20-year level. This is the one constant margin with the same value (MarginPath tab)', 'MarginPath tab'),
        c('ronic', 'Return on new capital after year 10', '%', 'p', [.09, .20, .25], 'Satellites must be replaced every few years, but customers fund part of them'),
        c('tax_rate', 'Tax rate', '%', 'p', .24, 'Federal 21% plus state'), c('min_tax', 'Minimum annual cash tax (foreign)', '$m', 'm', 4, 'FY26 tax charge 4.7, nine months FY27 2.6', K26+'R28.htm'),
        c('dep_cogs', 'Share of depreciation in cost of revenue', '%', 'p', .80, 'Q3: cost of revenue 44.5 less cash cost 34.1 less stock comp 1.9 leaves 8.5 of 10.9 total', Q3+'R4.htm'), c('dep_rnd', 'Share of depreciation in R&D', '%', 'p', .08, 'Q3: 36.7 less 29.1 less 6.7 leaves 0.9', Q3+'R4.htm'), c('am_cogs', 'Share of amortization in cost of revenue', '%', 'p', .7, 'Mostly acquired technology'),
        c('sbc_cogs', 'Share of stock comp in cost of revenue', '%', 'p', .11, 'Q3: 1.9 of 17.0', Q3+'R25.htm'), c('sbc_rnd', 'Share of stock comp in R&D', '%', 'p', .39, 'Q3: 6.7 of 17.0', Q3+'R25.htm'),
        c('am_ded', 'Share of acquired-intangible amortization that is tax deductible', '%', 'p', 0, 'Assumed bought as shares; the book amortization is about 6 a year, so the effect is under 1 cent a share'),
        c('min_cash', 'Minimum cash before the model issues shares', '$m', 'm', 150, 'About a third of a year of cash costs, plus customer advances it may have to refund'),
        c('nol0', 'Tax losses available at start', '$m', 'm', 1000, 'Federal losses 967 at January 2026 plus part of the FY27 loss (warrant charges are not deductible). 42 of federal research credits are left out: worth about 10 cents a share', K26+'R28.htm'),
        c('other_claims', 'Other claims and assets', '$m', 'm', [f'=MarginPath!$B${r}' for r in MP['nol']], 'FORMULA: today\'s value of tax losses still unused after FY37. Leases of 48 left out because rent is in costs. No earn-outs remain', 'MarginPath tab; '+Q3+'R2.htm'),
        c('exit_metric', 'Exit multiple basis (1 = EBITDA before stock comp, 2 = sales)', '#', 'i', 2, 'Sales in every case since 26 December 2026: the shared formula gives a multiple of sales'), c('exit_eb5', 'Year-5 EV / EBITDA before stock comp (not used)', 'x', 'x', [6, 11, 17], 'Not used since 26 December 2026. My own peers, kept for the test on SumOfParts', 'SumOfParts and Comps tabs'), c('exit_s5', 'Year-5 EV / sales', 'x', 'n2', [f'=ExitMultiple!$H${r}' for r in XM['s5']], 'FORMULA: what past companies with this case\'s growth and margins sold for. Bear: 0.8 times the middle. Planet itself averaged about 1.5x trailing sales from April to October 2024 and is near 11x today', 'ExitMultiple tab; screen/frontier/multiples.md, section 8'),
        c('exit_eb10', 'Year-10 EV / EBITDA before stock comp (not used)', 'x', 'x', [5, 11, 14.5], 'Not used since 26 December 2026', 'StockAnalysis, see Comps'), c('exit_s10', 'Year-10 EV / sales', 'x', 'n2', [f'=ExitMultiple!$H${r}' for r in XM['s10']], 'FORMULA: same rule with FY37 growth and margins. It moves only the ten-year return', 'ExitMultiple tab'), c('div_ps', 'Dividends per share', '$', 'n2', 0, 'None'),
        c('w_dcf', 'Weight: DCF', '%', 'p', [0, .5, .5], 'Equal weight with the year-5 exit in base and bull. Not used in the bear case: a buyer would step in before ten years of thin margins'), c('w_exit', 'Weight: year-5 exit value', '%', 'p', .5, 'As above'), c('w_cust', 'Weight: takeover value', '%', 'p', [.5, 0, 0], 'Bear only'),
        c('to_s', 'Takeover: EV / sales at end FY30', 'x', 'x', 2.0, 'A buyer pays for the archive and the sovereign contracts. Above the 1.5x of 2024 because the contracts are there; below Redwire at 2.7x. The shared formula at the bear\'s FY30 numbers gives 1.92, so this stays', 'StockAnalysis, see Comps'),
        c('fx', 'US dollars per euro', '$', '0.0000', EUR, 'Close on 23 December 2026. It was near 1.10 when the November contract was signed', 'FMP forex endpoint'), c('eu_v', 'November contract value', 'EURm', 'm', 450.8, 'Signed after quarter end; not in reported backlog', REL), c('q3core', 'Data revenue excl. Ukraine, Q3 FY27 (estimate)', '$m', 'm', round(SPL['Q3FY27']['data']-9, 1), 'Estimated split (Contracts tab) less Ukraine at its FY26 rate of 9 a quarter', Q3+'R13.htm; my estimate'), c('d9m', 'Data revenue excl. Ukraine, first nine months FY27 (estimate)', '$m', 'm', round(d9-27, 1), 'As above', Q3+'R13.htm; my estimate'),
        c('hw_sh', 'Share of programme value that is satellites sold to the customer', '%', 'p', [.25, .22, .20], 'One of the five programmes signed so far (Sweden) is known to transfer ownership', SEC+'000119312526009922/pl-ex99_1.htm'), c('hw_conv', 'Share of unsigned satellite-sale backlog handed over per year', '%', 'p', .45, 'Sweden took about six months from signing to first handover; follow-ons over two to three years'), c('turn', 'Share of new capacity programmes earned in the signing year', '%', 'p', .04, 'Mid-year signing and little early revenue, as with the November contract', CALL),
        c('cp_cv', 'Carrying value per net share issued on conversion', '$', 'n2', [0, 0, 0], 'FORMULA: 448.9 divided by 38.49m shares less those handed back by the capped call (strike 11.95, cap 18.04) at the FY31 price', Q3+'R20.htm')]
    qin = [('ph_data', 'Share of annual revenue: data licences', '%', 'p', [1, .238, .246, .254, .262, .24, .247, .253, .26], 'Steady growth through the year', Q3+'R13.htm'), ('ph_sov', 'Share of annual revenue: sovereign capacity', '%', 'p', [1, .205, .235, .265, .295, .225, .243, .259, .273], 'November contract builds through FY28', CALL),
        ('ph_hand', 'Share of annual revenue: satellite handovers', '%', 'p', [1, .15, .35, .15, .35, .15, .35, .15, .35], 'Lumpy: booked on customer acceptance. Quarter timing is a guess', Q3+'R26.htm'), ('adj_shares', 'Remove convert and capped-call shares from the opening count (they re-enter in FY31 if converted)', 'm', 'n2', [0]*9, 'Stops the convert being counted as debt and as shares at the same time in the year-5 price', 'Shares tab')]
    rows = ['Data licences: last year x retention, plus new customers, plus Ukraine', Row('core_rv', 'Data revenue excl. Ukraine', d='={core_fy<}*({d_ndr}+{d_new})', d0='={s.q3core}*({d_ndr}+{d_new})', agg=None), Row('core_fy', 'Same, full fiscal year (base for next year)', d='={core_rv}', d0='={s.d9m}+{core_rv}', agg=None), Row('core_g', 'Growth excl. Ukraine (first column: Q4 over Q3)', '%', 'p', d='={d_ndr}+{d_new}-1', agg=None), Row('rev_data_d', 'Data licences', d='={core_rv}+{ukr}', ab='seg_data', agg=None),
        'Sovereign capacity: signed contracts run off, new programmes build then operate', Row('eu_rv', 'November European contract', d='={s.eu_v}*{s.fx}*{eu_rec}', agg=None), Row('aw', 'New programmes signed', d='={aw_n}*{aw_v}', agg=None), Row('aw_c', 'of which capacity on Planet satellites', d='={aw}*(1-{s.hw_sh})', agg=None), *[Row(f'aw_l{i}', f'Capacity programmes signed {i} year{"s" if i > 1 else ""} earlier', d='={aw_c<}' if i == 1 else '={aw_l%d<}' % (i-1), d0='=0', agg=None) for i in range(1, 7)], Row('nc_ren', 'New programmes renewed after six years', d='={ren_r}*{aw_l6}', agg=None), Row('nc_o', 'Opening backlog, new capacity programmes', d='={nc_b<}', d0='=0', agg=None), Row('nc_rev', 'Revenue from new capacity programmes', d='={nc_o}*{nc_conv}+({aw_c}+{nc_ren})*{s.turn}', agg=None), Row('nc_b', 'Closing backlog, new capacity programmes', d='={nc_o}+{aw_c}+{nc_ren}-{nc_rev}', agg=None), Row('ren_rev', 'Revenue renewed when signed contracts run off', d='={ren_rev<}+{ren_r}*MAX(0,{ex_cap<}+{eu_rv<}-{ex_cap}-{eu_rv})', d0='=0', agg=None), Row('rev_sov_d', 'Sovereign capacity and operations', d='={ex_cap}+{eu_rv}+{ren_rev}+{nc_rev}', ab='seg_sov', agg=None),
        'Satellites sold and handed over', Row('hb_o', 'Opening backlog, new satellite sales', d='={hb_c<}', d0='=0', agg=None), Row('hb_rev', 'Revenue from new satellite sales', d='={hb_o}*{s.hw_conv}+{aw}*{s.hw_sh}*0.1', agg=None), Row('hb_c', 'Closing backlog, new satellite sales', d='={hb_o}+{aw}*{s.hw_sh}-{hb_rev}', agg=None), Row('rev_hand_d', 'Satellite handovers', d='={hw_ex}+{hb_rev}', ab='seg_hand', agg=None),
        'Capex', Row('cx_sov', 'Capex for other sovereign capacity', d='={cx_s}*(({aw_c}+{aw_c<})/2+{ren_rev}+{nc_ren})', d0='={cx_s}*{aw_c}/2', agg=None), Row('capex_core_d', 'Total capex', d='={cx_f}+{cx_eu}+{cx_sov}', agg=None)]
    costs = [('data', 'data licences', 'cogs', 'data', 'c_d', None), ('sov', 'sovereign capacity', 'cogs', 'sov', 'c_s', None), ('hand', 'satellites handed over', 'cogs', 'hand', 'c_h', None), ('fix', 'fixed hosting, ground and operations', 'cogs', None, None, 'c_f'), ('rd', 'R&D', 'rnd', None, None, 'rd'), ('sm', 'sales and marketing', 'sga', None, None, 'sm'), ('ga', 'general and administrative', 'sga', None, None, 'ga'), ('lit', 'litigation', 'sga', None, None, 'lit')]
    H4 = [H['Q'][x] for x in sorted(H['Q'])[-4:]]; e = lambda y: est[y+1]['revenueAvg']/1e6; FM = 'FMP revenue consensus, 2026-12-24 (8, 10, 9 and 4 analysts)'
    cfg = dict(ticker='PL', name='Planet Labs', cur='USD', gaap='US GAAP', ppy=4, stub=1, last_actual='2026-10-31', price=round(price, 2), price_date=date, price_src='StockAnalysis daily history, shared/data/raw/px_PL.json',
        fy_label=lambda d: f'FY{d:%y}', inputs_note='Cells marked FORMULA switch the convertible between debt and shares.', segments=[('data', 'Data licences and analytics'), ('sov', 'Sovereign capacity programmes'), ('hand', 'Satellite handovers')], hist=H, sources=src,
        ppe_classes=[('core', 'Satellites, ground, software', 'declining')], debt=[('cv', 'Convertible notes (October 2030)')],
        globals=[('open_ppe_core', 'Opening fixed assets incl. software', '$m', q['ppe'], 'm', '193.3 of property and equipment plus 24.5 of software', Q3+'R2.htm'), ('open_debt_cv', 'Opening debt: convertible notes', '$m', q['debt'], 'm', 'Carrying value; 460.0 is owed', Q3+'R20.htm'), ('cv_carry', 'Share of convert principal sitting in reported debt', '#', round(CV/460, 7), 'n3', '448.9 of 460.0', Q3+'R20.htm')],
        scalars=scal, series=ser, qinputs=qin, driver_rows=rows, costs=costs,
        shares=dict(basic=[('Class A common, 7 Dec 2026, excluding merger earnout shares', round(343.610113-20.590688, 6), '2026-12-07', Q3+'R1.htm'), ('Class A issued January-February 2026 as merger earnout', 20.590688, '2026-02-03', SEC+'000119312526038075/pl-20260203.htm'), ('Class B common (20 votes, same economics), excluding earnout shares', round(23.493796-2.336210, 6), '2026-12-07', Q3+'R1.htm'), ('Class B issued January-February 2026 as merger earnout', 2.336210, '2026-02-03', SEC+'000119312526038075/pl-20260203.htm')],
            options=[('Employee options', 13.204299, 5.84, Q3+'R33.htm'), ('Unvested stock units (strike = 135.3 of cost not yet booked / 20.64m units)', 20.642587, 6.56, Q3+'R22.htm'), ('Other warrants', 1.065594, 9.38, Q3+'R19.htm'), ('Capped call bought: shares handed back above 11.95', -CVN, CK, Q3+'R20.htm'), ('Capped call limit: protection stops at 18.04', CVN, CAP, Q3+'R20.htm')], converts=[('2030 convertible notes', 460.0, CK, Q3+'R20.htm')],
            notes=['The 22.9m merger earnout shares are already inside the 367.1m reported count (issued January-February 2026). They are shown separately so nobody adds them twice.', 'Stock units use the accounting treasury method: 135.3 of future cost already runs through the forecast, so counting every unit in full would charge for it twice. All units in full would add 10.6m shares (2.4%).', 'The at-the-market programme has 1,377.6 left. The base sells 43.5m shares in FY29 to FY31, the bull 250 of stock in FY29, the bear nothing; see the Convert tab.']),
        case_story={'Bear': 'Ukraine funding ends in 2027 and US agencies trim, so data revenue stalls. Europe gives most new programmes to ICEYE, Airbus and national suppliers. The November contract starts late and a quarter is never delivered. Management cuts spending. The convertible falls due in October 2030 with the stock far below 11.95 and must be repaid in cash.',
            'Base': 'Data grows about 11% a year and slows. The November contract ramps as management describes. Planet signs about three sovereign programmes a year. EBITDA margin passes the 25% target around FY32. The stock is under 11.95 at the October 2030 maturity, so the convertible is repaid in cash.',
            'Bull': 'Management delivers its targets on time: growth near 20% for ten years and the Q4 milestone paid in full. Planet converts most of its near-term pipeline and signs three to six programmes a year. The Owl daily one-metre fleet lifts data growth to 17-18%. EBITDA margin passes 35%. The stock is near 18 at the maturity, so the notes become shares.'},
        val_note='DCF and year-5 exit weighted equally (bear: year-5 exit and takeover value). Chosen because revenue is contracted but profit is not there yet.', verdict='Avoid at this price', custom_note='Takeover value at end FY30, discounted to today (used in Bear only)', custom_value=takeout, extra_tabs={'Contracts': contracts, 'MarginPath': margin_path, 'WhatIf': whatif, 'Convert': convert, 'ExitMultiple': exitmult, 'NewShares': newshares, 'SumOfParts': sotp, 'MarketCheck': market_tab},
        frontier=dict(title='the operating system for watching the Earth', story='Artificial intelligence turns a daily picture of the planet into answers anyone can ask for, and spending on Earth data doubles against today\'s forecasts. Planet takes a fifth of it. Dozens of countries rent or buy their own fleets from its factory. Computing in orbit (Project Suncatcher) would come on top; I put no number on it because no market size or price is disclosed.',
            rev=6000, rev_why='Data: Novaspace puts the market over 8,000 in 2033, growing about 5%, so about 9,300 in 2036. I double that for artificial intelligence and give Planet 20%: 3,700. Sovereign fleets: 15% of the 15,200 a year Novaspace expects to be spent building Earth observation satellites: 2,300. Total 6,000, about 15 times today', margin=.28, margin_why='Judgment. Data at 40% and sovereign fleets at 10%, weighted. Planet has never earned an operating profit',
            mult=25, mult_why='Judgment: about 33x after-tax profit, for a business still growing in the mid teens', shares=520, shares_why='Bull case has about 480M in FY37 with the convertible as shares. Growing this fast needs more satellites and more money, so I add about 8%',
            my_odds=.07, my_odds_why='About 9% of companies this size grew this fast for ten years (31% a year, or about 28% after inflation; Base Rate Book, Exhibit 4, between the 7.7% above 30% and the 11.9% above 25%). I take a little off because it also needs a 28% margin. No revenue from computing in orbit is assumed'),
        reverse=dict(m0=-.24, m0_why='Last twelve months operating margin before part of litigation: about -106.5 / 404, plus litigation added back', s2c=1.3, s2c_why='What the base case needs: about 1,040 of revenue added from FY27 to FY37 for about 830 of net new fixed assets and working capital', margins=[.10, .15, .20, .25, .30], verdict=[
            'At a 20% final operating margin, the price needs revenue growth of about a third every year for ten years. Planet grew 26% in FY26 and about 40% in FY27, but the FY27 figure leans on contracts that will not repeat every year.',
            'Has anyone done it? Rarely. Of large listed companies starting with under $325M of sales in 2015 dollars, 7.7% grew faster than 30% a year after inflation for ten years, 11.9% faster than 25% and 18.1% faster than 20%. Planet belongs in that group: 404 of trailing revenue is about 285 in 2015 dollars (consumer prices 336.0 now, 237.0 in 2015). Source: Credit Suisse, The Base Rate Book, 2016, Exhibit 4.',
            'My base case grows about 14% a year from today\'s trailing revenue and my bull case about 21%, close to the company\'s own long-term target held for a decade. Neither supports today\'s price. The grid caps growth at 20% from year 11, so read the figures as "about". Planet has also never earned an operating profit, so the 20% margin is itself a hope.']),
        peers=market.peers(['BKSY', 'SPIR', 'RKLB', 'RDW', 'VOYG', 'YSS', 'KTOS', 'VSAT', 'LHX', 'LMT']), comp_gp=round(sum(h['rev']-h['cogs'] for h in H4), 1), comp_ebitda=round(sum(h['ebit_rep']+h['da'] for h in H4), 1), comp_src='Hist_Q, last four quarters; EBITDA after stock comp',
        guidance=[('Revenue', 'Q4 FY27', 113, 118, 117.0, '{rev@fq0}', 'm', 'Near the top and in line with consensus (full-year figure less nine months). The company has beaten the top of its range in seven straight quarters', REL), ('Adjusted EBITDA', 'Q4 FY27', 1, 6, None, '{ebitda_adj@fq0}+{c_lit@fq0}', 'm', 'Above the top. The last seven quarters beat the top of the range every time, by 2 to 10 and 6.5 on average; I give credit for about 4', REL), ('Non-GAAP gross margin', 'Q4 FY27', .59, .61, None, '({gp@fq0}+0.11*{sbc@fq0}+0.7*{amort@fq0})/{rev@fq0}', 'p', 'Just above the top, in line with 61% in Q3. Adds back stock comp and acquired amortization, as the company does', REL), ('Capex', 'Q4 FY27', 23, 38, None, '{capex@fq0}', 'm', 'Middle of the range', REL),
            ('Revenue', 'FY27', 430, 435, e(2026), '{rev@fy0}', 'm', 'In line', REL), ('Revenue', 'FY28', None, None, e(2027), '{rev@fy1}', 'm', 'Close. Most of FY28 is already signed (Contracts tab)', FM), ('Revenue', 'FY29', None, None, e(2028), '{rev@fy2}', 'm', 'Consensus needs another 28%. Data adds about 32 and the November contract about 26, so the rest must come from programmes not yet signed', FM), ('Revenue', 'FY30', None, None, e(2029), '{rev@fy3}', 'm', 'My growth slows to about 13% because the November contract is fully ramped and the Swedish handovers end. Only four analysts go this far', FM), ('EBITDA before stock comp', 'FY28', None, None, None, '{ebitda_adj@fy1}', 'm', 'FMP shows 72 for FY28 and 179 for FY30 (I have about 175), but its FY27 figure of 48 is twice the guidance of 23-28, so I do not lean on it', FM), ('Growth plus EBITDA margin ("Rule of 40")', 'FY28', .40, .40, None, '{rev@fy1}/{rev@fy0}-1+{ebitda_adj@fy1}/{rev@fy1}', 'p', 'Management target of 40% "next year and beyond"', CALL)],
        unit_econ=[('Data revenue growth excl. Ukraine', 'p', '{core_g}'), ('Cash gross margin: data, before fixed cost', 'p', '1-{c_d}'), ('Cash gross margin: sovereign capacity', 'p', '1-{c_s}'), ('Cash gross margin: satellites sold', 'p', '1-{c_h}'), ('Fixed cost of revenue, % of revenue', 'p', '{c_f}/{rev_d}'), ('New sovereign programmes signed', 'n2', '{aw_n}'), ('Sovereign value signed', 'm0', '{aw}'), ('Backlog of programmes signed after today', 'm0', '{nc_b}+{hb_c}')],
        hist_kpis=[('k_nam', 'North America revenue', 'm'), ('k_bk', 'Backlog', 'm'), ('k_rpo', 'Remaining performance obligations', 'm'), ('k_ndr', 'Net dollar retention (excludes satellite services)', 'p'), ('k_gm', 'Non-GAAP gross margin', 'p'), ('k_ae', 'Adjusted EBITDA as reported (excludes litigation)', 'm')],
        summary_notes=['Sovereign revenue in the history is an estimate: the company does not disclose it. The reported total is not affected.', 'Capitalised software is included in fixed assets and capex, matching the company\'s own capex definition.'])
    # ---- the convertible switch needs cell addresses, so lay the inputs out once to find them
    pr = Model({**cfg, 'series': list(cfg['series']), 'scalars': list(cfg['scalars']), 'qinputs': list(cfg['qinputs'])}); pr.standard_series(); pr.inputs(); pr.shares()
    row_ = lambda k: pr.G[k].split('$')[-1]
    I = lambda n: f"$E${row_('price')}*$I${pr.I['px_index']+CASES.index(n)}"; bal = f"$E${row_('open_debt_cv')}"
    new = {'conv_cv': {n: [0]*4+[f'=IF({I(n)}>{CK},{bal},0)']+[0]*6 for n in CASES}, 'repay_cv': {n: [0]*4+[f'=IF({I(n)}>{CK},0,{bal})']+[0]*6 for n in CASES}}
    cfg['series'] = [(*x[:4], new[x[0]], *x[5:]) if x[0] in new else x for x in cfg['series']]
    cp = [f'={bal}/({CVN}*(1-MAX(0,MIN({I(n)},{CAP})-{CK})/({I(n)})))' for n in CASES]; cfg['scalars'] = [(*x[:4], cp, *x[5:]) if x[0] == 'cp_cv' else x for x in cfg['scalars']]
    r0 = int(pr.named['opt_n'].split('$')[2].rstrip(':')); f = f"=-SUMPRODUCT(({pr.G['price'].split('!')[1]}>{pr.named['cv_k']})*{pr.named['cv_n']})-Shares!$D${r0+3}-Shares!$D${r0+4}"
    cfg['qinputs'] = [(*x[:4], [f]+[0]*8, *x[5:]) if x[0] == 'adj_shares' else x for x in cfg['qinputs']]
    return cfg
