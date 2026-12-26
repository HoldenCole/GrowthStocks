"""BWX Technologies (BWXT) model configuration. US$ millions. Sources: data/research.md, data/processed/facts.csv, data/raw/*.csv and the URLs below."""
import csv, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'shared/scripts'))
from modelkit import Row, CASES, L, F
from std import standard
import market
D = Path(__file__).parent/'data'
FACT = {r['id']: r for r in csv.DictReader(open(D/'processed/facts.csv'))}
fv = lambda k: float(FACT[k]['value'])
A_ = 'https://www.sec.gov/Archives/edgar/data/1486957/'
S10Q = A_+'000148695726000051/R5.htm'; SDIS = A_+'000148695726000051/R47.htm'; SDEAL = A_+'000148695726000051/R11.htm'; REL = A_+'000148695726000053/bwxt_93026xerexhibit991.htm'
NOTES = A_+'000110465926127049/tm2629729d1_8k.htm'; TEND = A_+'000110465926127049/tm2629729d1_ex99-1.htm'; BUYB = A_+'000110465926140084/tm2632523d1_ex99-1.htm'; CONV = A_+'000110465925109152/tm2530675d1_8k.htm'
IDAY = 'https://stockanalysis.com/stocks/bwxt/transcripts/742527-investor-day-2026/ (Investor Day transcript, 29 Sep 2026, secondary)'
Q3C = 'https://www.webull.com/news/15857967509183488 (Q3 2026 call transcript, secondary)'; Q2C = 'https://www.webull.com/news/15381645396173824 (Q2 2026 call transcript, secondary)'
OPG = 'https://www.world-nuclear-news.org/articles/opg-to-revise-timeline-and-cost-of-first-smr-unit'
JUDG = 'Judgment'
CV_PV = round(1250/1.06**3.86, 1)      # no coupon, due 1 Nov 2030, at 6.0%: a little under the 6.5% paid on eight-year notes
MED_Q = {'2024-12-31': 23.0, '2025-03-31': 23.0, '2025-06-30': 25.5, '2025-09-30': 27.5, '2025-12-31': 29.0, '2026-03-31': 30.0, '2026-06-30': 32.0, '2026-09-30': 33.5}
MED_A = {'2023-12-31': 69.0, '2024-12-31': 85.0, '2025-12-31': 105.0}

def history():
    Q = {'2024-12-31': '2024Q4', '2025-03-31': '2025Q1', '2025-06-30': '2025Q2', '2025-09-30': '2025Q3', '2025-12-31': '2025Q4', '2026-03-31': '2026Q1', '2026-06-30': '2026Q2', '2026-09-30': '2026Q3'}
    A = {'2023-12-31': 'FY2023', '2024-12-31': 'FY2024', '2025-12-31': 'FY2025'}
    base, _ = standard('BWXT'); seg = {'Q': {}, 'A': {}}; kp = {'Q': {}, 'A': {}}; fix = {}
    for fr, dd, med in (('Q', Q, MED_Q), ('A', A, MED_A)):
        for e, p in dd.items():
            l = {k: fv(f'line_{k}_{p}') for k in ('ncf', 'upns', 'arde', 'nm', 'nse')}; m = med[e]
            s = {'seg_naval': l['ncf'], 'seg_special': l['upns'], 'seg_micro': l['arde'], 'seg_comp': l['nm']-m, 'seg_new': 0.0, 'seg_serv': 0.0, 'seg_med': m}
            s['seg_serv'] = base[fr][e]['rev']-sum(s.values())      # reported service line less intersegment eliminations (0.3 to 2.2 a quarter)
            seg[fr][e] = s
            kp[fr][e] = {'k_bkg': fv('gov_bl_'+p), 'k_bkc': fv('com_bl_'+p), 'k_ord': fv('gov_book_'+p)+fv('com_book_'+p), 'k_ae': fv('tot_ebitda_'+p), 'k_gm': fv('gov_ebitda_'+p)/fv('gov_rev_'+p), 'k_cm': fv('com_ebitda_'+p)/fv('com_rev_'+p), 'k_cont': base[fr][e]['rev']-m}
    jv = {'Q': {'2024-12-31': 15.6, '2025-03-31': 16.6, '2025-06-30': 18.5, '2025-09-30': 21.2, '2025-12-31': 18.6, '2026-03-31': 21.6, '2026-06-30': 24.4, '2026-09-30': 26.0}, 'A': {'2023-12-31': 50.8, '2024-12-31': 55.9, '2025-12-31': 74.9}}
    for fr in jv:
        for e, v in jv[fr].items(): kp[fr][e]['k_jv'] = v
    CA = {r['period_end']: r for r in csv.DictReader(l for l in open(D/'raw/contract_assets.csv') if not l.startswith('#'))}
    for fr in 'AQ':
        for e, r in CA.items():
            if e in base[fr] and e >= '2023':
                x = float(r['contracts_in_progress'])+float(r['retainages'])
                fix[fr, e, 'ar'] = base[fr][e]['ar']+x; fix[fr, e, 'oca'] = base[fr][e]['oca']-x
    H, src = standard('BWXT', fix=fix, seg=seg, kpis=kp)
    H['A'] = {e: v for e, v in H['A'].items() if e >= '2023'}; H['Q'] = {e: v for e, v in H['Q'].items() if e >= '2024-10'}
    src = [s for s in src if (s[1] == 'A' and s[2] >= '2023') or (s[1] == 'Q' and s[2] >= '2024-10')]
    for r in CA.values():
        for k in ('contracts_in_progress', 'retainages'): src.append((k.replace('_', ' '), 'point', r['period_end'], r[k]+' USD m', 'balance sheet line', '', r['source'], '2026-12-24'))
    for fr, dd in (('A', MED_A), ('Q', MED_Q)):
        for e, v in dd.items(): src.append(('Medical revenue, ESTIMATE', fr, e, f'{v} USD m', 'Not in filings. Management: slightly above 100 in 2025, up about 20%; up 23% in 2024; about 130 in 2026. Quarterly split is mine', 'estimate', 'Q4 2025, Q4 2024 and Q2 2026 call transcripts', '2026-12-24'))
    for k, r in FACT.items():
        if k.split('_')[0] not in ('c', 'px', 'trk'): src.append((r['description'], '', r['period_or_asof'], r['value']+' '+r['unit'], k, r['type'], r['source_url'], '2026-12-24'))
    return H, src

# ------------------------------------------------------------------ extra tabs
def bridge(m, ws):
    m.title('PostQuarter', 'From the 30 September balance sheet to today', 'Everything that happened after the quarter, line by line. These figures feed the first forecast quarter through the entries in Inputs section D.')
    g = lambda k: '='+m.G[k]; rows = [
        ('Cash and restricted cash, 30 Sep 2026', f"={m.val('Base','cash0')}", 'Reported'),
        ('+ Medical sale: cash for just over 80%', g('ms_cash'), 'ESTIMATE. The company says 750 of consideration in total and a 20% stake kept; it has not said how much was cash'),
        ('- Tax and costs on the sale', f"=-{m.G['ms_cost']}", 'ESTIMATE'),
        ('- Shares bought back, November and December', f"=-{m.G['bb_usd']}", 'Reported'),
        ('+ 6.500% notes due 2034', g('n34'), 'Reported'),
        ('- Old 4.125% notes: tendered', f"=-{m.G['tend']}", 'Principal 370.6 and 371.3 at 98.315 and 97.444'),
        ('- Old 4.125% notes: untendered, paid off with government securities', f"=-{m.G['defe']}", 'Principal used as the cost; the amount deposited is not disclosed'),
        ('- Fees on the new notes', f"=-{m.G['n_fee']}", 'ESTIMATE')]
    m.head(ws, 4, ['US$ millions', 'Amount', 'Basis']); r = 4
    for a, f, w in rows: r += 1; m.put(ws, r, 1, a); m.put(ws, r, 2, f, 'm'); m.put(ws, r, 3, w)
    r += 1; m.put(ws, r, 1, 'Cash today, before fourth-quarter operating cash flow and the December dividend', bold=True); m.put(ws, r, 2, f'=SUM(B5:B{r-1})', 'm', bold=True); c = r
    r += 1; m.put(ws, r, 1, 'Debt today: 0% convertible notes'); m.put(ws, r, 2, g('open_debt_cv'), 'm'); m.put(ws, r, 3, 'Due 1 Nov 2030. Worth 1,092 at market on 30 Sep, so counting face value is slightly harsh')
    r += 1; m.put(ws, r, 1, 'Debt today: 6.500% notes and small items'); m.put(ws, r, 2, f"={m.G['n34']}+{m.G['open_debt_old']}-{m.G['old_out']}", 'm')
    r += 1; m.put(ws, r, 1, 'Net debt today', bold=True); m.put(ws, r, 2, f'=B{r-2}+B{r-1}-B{c}', 'm', bold=True)
    r += 1; m.put(ws, r, 1, 'Net debt reported at 30 Sep 2026'); m.put(ws, r, 2, f"={m.G['open_debt_cv']}+{m.G['open_debt_old']}-B5", 'm')
    r += 2; m.put(ws, r, 1, 'What if the 750 was all cash and the 20% stake came on top?', bold=True)
    r += 1; m.put(ws, r, 1, 'Extra cash, after 3% tax and costs'); m.put(ws, r, 2, f"=(750-{m.G['ms_cash']})*0.97", 'm')
    r += 1; m.put(ws, r, 1, 'Extra value per share'); m.put(ws, r, 2, f"=B{r-1}/{m.named['sh_fd']}", 'px'); m.put(ws, r, 3, 'I do not assume this: it would mean a large gain on sale, and the 10-Q says no significant gain is expected')
    r += 2; m.put(ws, r, 1, 'Shares outstanding on the 10-Q cover (30 Oct 2026)'); m.put(ws, r, 2, 91.625197, '#,##0.000', '0000FF')
    r += 1; m.put(ws, r, 1, 'Less shares bought (dollars / average price)'); m.put(ws, r, 2, f"=-{m.G['bb_usd']}/{m.G['bb_px']}", '#,##0.000'); m.put(ws, r, 3, 'ESTIMATE: the company gives dollars only. Average price is volume-weighted, 4 Nov to 21 Dec')
    r += 1; m.put(ws, r, 1, 'Shares outstanding today', bold=True); m.put(ws, r, 2, f'=B{r-2}+B{r-1}', '#,##0.000', bold=True)
    ws.column_dimensions['A'].width = 74; ws.column_dimensions['B'].width = 14; ws.column_dimensions['C'].width = 110

def newbuild(m, ws):
    m.title('NewReactors', 'New reactor work: what has to be ordered', 'Orders are industry orders that BWXT could supply. Revenue is content x probability, spread over four years after the order. Compare with the pipeline before believing it.')
    r = 3
    for n in CASES:
        r += 1; m.head(ws, r, [n]+m.fyl)
        for lab, k, f in (('Small reactors ordered in the year', 'sm_o', 'n0'), ('AP1000 ordered', 'ap_o', 'n0'), ('CANDU ordered', 'cu_o', 'n2'), ('Expected revenue ($m)', 'rev_new', 'm0'), ('Share of company revenue', None, 'p')):
            r += 1; m.put(ws, r, 1, lab)
            for y in range(m.Y): m.put(ws, r, 2+y, '='+(m.ref(n, k, 'fy', y) if k else f"{m.ref(n,'rev_new','fy',y)}/{m.ref(n,'rev','fy',y)}"), f)
        r += 1; m.put(ws, r, 1, 'Capacity ordered, cumulative GW (0.3 small, 1.1 AP1000, 0.8 CANDU)')
        for y in range(m.Y): m.put(ws, r, 2+y, f"={L(1+y)+str(r)+'+' if y else ''}0.3*{L(2+y)}{r-5}+1.1*{L(2+y)}{r-4}+0.8*{L(2+y)}{r-3}", 'n0')
        r += 1
    for t in ['Pipeline check: 1.0 GW of small reactors under construction and 20.7 GW in permitting worldwide, over 95% still preliminary (GlobalData via NEI, 2026).',
              'Content per reactor given by management: small reactor $50M to $100M, AP1000 "low hundreds of millions", CANDU $350M to $700M (Investor Day, 29 Sep 2026).',
              'Orders in hand: one BWRX-300 vessel (Darlington 1), Rolls-Royce design work, AP1000 qualification work. Nothing else is contracted. The operator said in November 2026 that Darlington 1 will miss its October 2030 date and its budget.',
              'Reactor sizes are nominal ratings for the GW check only; they do not feed value.']: r += 1; m.put(ws, r, 1, t)
    ws.column_dimensions['A'].width = 66

def cover(m, ws):
    m.title('Backlog', 'Does the backlog cover the forecast?', 'Backlog is orders signed but not yet done. The company publishes one conversion figure for the whole group.')
    m.head(ws, 4, ['', 'US$ millions', 'Note']); r = 4; f = lambda i: m.ref('Base', 'rev', 'fq', i)
    for a, v, fm, w in [('Backlog at 30 Sep 2026', fv('rpo_2026Q3'), 'm0', 'Reported'), ('Share due by end of 2027', .46, 'p', '10-Q, remaining performance obligations note'), ('Backlog due by end of 2027', '=B5*B6', 'm0', ''),
                       ('My revenue, Q4 2026 to end of 2027 (base)', '='+'+'.join(f(i) for i in range(5)), 'm0', ''), ('Covered by backlog', '=B7/B8', 'p', 'The rest must come from new orders, short-cycle services and options'),
                       ('Backlog bought with Precision Components Group', 500, 'm0', 'About; third-quarter call'), ('Backlog change in Q3 2026 as reported', 8556.2-8398.1, 'm0', 'Reported'), ('Backlog change without the purchase', '=B11-B10', 'm0', 'Organic backlog fell'),
                       ('Orders booked in Q3 2026', 538.2, 'm0', 'Reported'), ('Orders divided by revenue, Q3 2026', '=B13/953', 'x', ''), ('Orders divided by revenue, last 12 months', fv('ttm_b2b'), 'n2', 'Large naval awards land unevenly: judge this over a year')]:
        r += 1; m.put(ws, r, 1, a); m.put(ws, r, 2, v, fm, '0000FF' if not isinstance(v, str) else None); m.put(ws, r, 3, w)
    ws.column_dimensions['A'].width = 56; ws.column_dimensions['B'].width = 14; ws.column_dimensions['C'].width = 80

def sotp(m, ws):
    m.title('SumOfParts', 'Cross-check: what are the pieces worth today?', 'Not used in the value per share. 2026 EBITDA on the company definition, using guided margins, at peer-style multiples.')
    m.head(ws, 4, ['US$ millions', '2026 EBITDA', 'Low multiple', 'Middle', 'High', 'Why'])
    rows = [('Government without joint ventures', '=2570*0.205-97', 12.5, 15.5, 18, 'Huntington Ingalls 12x, General Dynamics and Lockheed about 16x trailing, all after stock comp'),
            ('Joint venture profit', 97, 8, 9.5, 11, 'Amentum, which runs government sites, 9.4x. Contracts are re-bid'),
            ('Commercial without medical, with a full year of PCG', '=1237*0.13-25+12', 12, 17, 22, 'Medical EBITDA (25) and PCG EBITDA (12) are estimates. Curtiss-Wright 22x'),
            ('Corporate cost', '=667-2570*0.205-1237*0.13', 12.5, 15.5, 18, 'Guided total less the two segments')]
    r = 4
    for a, e, lo, mi, hi, w in rows:
        r += 1; m.put(ws, r, 1, a); m.put(ws, r, 2, e, 'm'); m.put(ws, r, 3, lo, 'x', '0000FF'); m.put(ws, r, 4, mi, 'x', '0000FF'); m.put(ws, r, 5, hi, 'x', '0000FF'); m.put(ws, r, 6, w)
    m.put(ws, 9, 1, 'Enterprise value', bold=True); m.put(ws, 10, 1, 'Net debt and other claims'); m.put(ws, 11, 1, 'Value per share', bold=True)
    for c_ in 'CDE':
        j = 'ABCDE'.index(c_)+1; m.put(ws, 9, j, f'=SUMPRODUCT($B$5:$B$8,{c_}5:{c_}8)', 'm', bold=True); m.put(ws, 10, j, f"={m.val('Base','eq0')}-{m.val('Base','ev')}-{m.val('Base','cvd')}", 'm'); m.put(ws, 11, j, f"=({c_}9+{c_}10)/{m.named['sh_fd']}", 'px', bold=True)
    m.put(ws, 10, 6, 'Same bridge as the base case'); m.put(ws, 13, 1, "This sum counts today's profit only. Growth beyond peers is not in it, and nor is any overrun.")
    ws.column_dimensions['A'].width = 54; ws.column_dimensions['F'].width = 90

def pricetest(m, ws):
    m.title('PriceTest', 'What does today\'s price ask for?', 'Several readings, because one growth number depends heavily on the method.')
    V = lambda c, k: m.val(c, k); g = lambda c, k, y: m.ref(c, k, 'fy', y); S = lambda c, k: f"{c}!$D${m.sr[k]}"
    ce = lambda c: f"({g(c,'ebitda',4)}+{g(c,'c_one',4)})"
    rows = [('A. What you earn if you buy today and my base case happens', None, None, None),
        ('   Yearly return over 5 years', f"={V('Base','irr5')}", 'p1', 'Exit at the year-5 multiple, dividends included'), ('   Yearly return over 10 years', f"={V('Base','irr10')}", 'p1', 'Exit at the year-10 multiple, dividends included'),
        ('B. Revenue growth needed for the discount rate, 10 years, base final margin', None, None, None),
        ('   Valued by cash flows after year 10', '=ReverseDCF!D61', 'p1', 'At a 16% margin. See ReverseDCF'), 
        ('   Valued by the year-10 exit multiple: revenue needed', f"=(({m.G['price']}*(1+{S('Base','wacc')})^{V('Base','y10')}-{V('Base','y10')}*{S('Base','div_ps')})*{g('Base','sh',10)}-{g('Base','cash',10)}+{g('Base','debt',10)}-{S('Base','other_claims')})/{S('Base','exit_s10')}", 'm0', 'Base margin, share count and net cash held'),
        ('   ...growth a year from 2026', f"=(B10/{g('Base','rev',0)})^(1/10)-1", 'p1', ''), ('   My base case', f"=({g('Base','rev',10)}/{g('Base','rev',0)})^(1/10)-1", 'p1', ''),
        ('C. What if management simply meets its 2030 plan?', None, None, None),
        ('   Plan EBITDA, middle of 1,100 to 1,200', 1150, 'm0', 'Company definition'), ('   Base case', '='+ce('Base'), 'm0', ''), ('   Bull case', '='+ce('Bull'), 'm0', ''), ('   How far from base to bull', '=(B14-B15)/(B16-B15)', 'p', ''),
        ('   Value per share, read between base and bull', f"={V('Base','val')}+B17*({V('Bull','val')}-{V('Base','val')})", 'px', 'Too high as a plan value: it also brings in part of the bull case\'s growth after 2030, margin and multiple'),
        ('   Value per share, full model run: plan met, then base case growth and multiples', 129.4, 'px', 'Typed from a separate run of this model on 26 Dec 2026, with the sale multiple read from the run by the shared rule (base and bull drivers blended 45% to 2030). Gives 2030 revenue 5,633 and EBITDA 1,139. Rerun after a refresh'),
        ('   Value per share, full model run: plan met, then growth and multiples between base and bull', 139.9, 'px', 'As above')]
    m.head(ws, 4, ['', 'Value', 'Note']); r = 4
    for a, f, fm, w in rows:
        r += 1; m.put(ws, r, 1, a, bold=f is None)
        if f is not None: m.put(ws, r, 2, f, fm, '0000FF' if not isinstance(f, str) else None); m.put(ws, r, 3, w)
    ws.column_dimensions['A'].width = 72; ws.column_dimensions['B'].width = 14; ws.column_dimensions['C'].width = 90

EXIT_ROWS = [('Bear, FY31', 'Bear', 5, .8, 'exit_s5', 1.49, 'BWXT earns money today: 0.8 times the middle. Before: 9.9 times EBITDA before stock pay'), ('Base, FY31', 'Base', 5, 1, 'exit_s5', 3.00, 'Before: 14.4 times EBITDA before stock pay'), ('Bull, FY31', 'Bull', 5, 1, 'exit_s5', 3.99, 'Before: 17.4 times EBITDA before stock pay'),
    ('Bear, FY36', 'Bear', 10, .8, 'exit_s10', 1.38, 'Moves only the ten-year return'), ('Base, FY36', 'Base', 10, 1, 'exit_s10', 2.60, 'Before: 12.3 times EBITDA'), ('Bull, FY36', 'Bull', 10, 1, 'exit_s10', 3.36, 'Before: 14.6 times EBITDA')]
EXIT_NOTES = ['Industry ratio: the ten defense and nuclear peers this model already used sell a little above their own formula value today. The rule takes the ratio to the power one third, because only part of such a gap lasts five years.', 'Growth in the year after FY36 is the first step of the fade to long-run growth.', 'Operating margin includes the profit share from joint ventures, as in the published accounts. Without it the base multiple would be about 4% lower.']
def exitmult(m, ws):
    """Year-five and year-ten sale multiples by the shared formula (shared/scripts/fair_multiple.py), worked out live from each case's own growth and margins."""
    m.title('ExitMultiple', 'How the sale multiples are set', 'Shared rule of 26 December 2026: what past companies sold for with the same growth and margins (screen/frontier/multiples.md, section 8). It explains about a third of the spread, so one multiple can be far off.')
    m.head(ws, 4, ['Case and year', 'Growth that year', 'Growth the year after', 'Gross margin', 'Operating margin after stock pay', 'Formula, middle', 'Times the industry ratio, to the power one third', 'Part of it used', 'Result', 'Used in the model', 'Before 26 December 2026', 'Note']); r = 4; bad = []; pe = list(csv.reader(open(Path(__file__).parent/'data/processed/industry_peers.csv')))[1:]; Q = 4+len(EXIT_ROWS)+2+len(EXIT_NOTES)+3+len(pe)
    for lab, n, y, fac, key, old, why in EXIT_ROWS:
        r += 1; R = lambda k, z: m.ref(n, k, 'fy', z); tg = f"{n}!$D${m.sr['tg']}"; g = f"{R('rev', y)}/{R('rev', y-1)}-1"
        g2 = f"={R('rev', y+1)}/{R('rev', y)}-1" if y < 10 else f'=EXP(LN(1+{tg})+(LN(1+MIN(0.2,MAX({tg},B{r})))-LN(1+{tg}))*10/11)-1'
        for j, v, f in ((1, lab, None), (2, '='+g, 'p1'), (3, g2, 'p1'), (4, f"={R('gp', y)}/{R('rev', y)}", 'p1'), (5, f"={R('ebit', y)}/{R('rev', y)}", 'p1'), (6, f'=MIN(12,1.55*EXP(2.4*(MIN(0.6,MAX(-0.2,B{r}))+2*MIN(0.6,MAX(-0.2,C{r})))/3+1.5*(MIN(0.7,MAX(0.2,D{r}))-0.2)+1.75*MIN(0.3,MAX(0,E{r}))))', 'n2'), (7, f'=MIN(12,F{r}*MIN(2,MAX(0.5,$H${Q}))^(1/3))', 'n2'), (8, fac, 'n2'), (9, f'=G{r}*H{r}', 'n2'), (10, f"={n}!$D${m.sr[key]}", 'n2'), (11, old, 'n2'), (12, why, None)): m.put(ws, r, j, v, f)
        bad.append(f'ABS(I{r}-J{r})')
    r += 2; m.put(ws, r, 1, 'Largest gap between the rule and the model input'); m.put(ws, r, 9, f"=MAX({','.join(bad)})", 'n2'); m.checks.append(('Sale multiples follow the shared formula (within 0.05)', f'=ExitMultiple!I{r}<0.05'))
    for x in EXIT_NOTES: r += 1; m.put(ws, r, 1, x)
    r += 2; m.head(ws, r, ['Listed peers, December 2026', 'Growth this year', 'Growth next year', 'Gross margin', 'Operating margin after stock pay', 'Formula, middle', 'EV / sales today', 'Ratio of the two', '', '', '', 'Source']); a = r+1
    for x in pe:
        r += 1; v = [float(z) for z in x[1:6]]
        for j, z, f in ((1, x[0], None), (2, v[1], 'p1'), (3, v[2], 'p1'), (4, v[3], 'p1'), (5, v[4], 'p1'), (6, f'=MIN(12,1.55*EXP(2.4*(MIN(0.6,MAX(-0.2,B{r}))+2*MIN(0.6,MAX(-0.2,C{r})))/3+1.5*(MIN(0.7,MAX(0.2,D{r}))-0.2)+1.75*MIN(0.3,MAX(0,E{r}))))', 'n2'), (7, v[0], 'n2'), (8, f'=MIN(40,MAX(0.2,G{r}))/F{r}', 'n2'), (12, x[6]+', '+x[7], None)): m.put(ws, r, j, z, f, '0000FF' if j in (2, 3, 4, 5, 7) else None)
    r += 1; assert r == Q; m.put(ws, r, 1, 'Industry ratio: the middle one', bold=True); m.put(ws, r, 8, f'=MEDIAN(H{a}:H{r-1})', 'n2', bold=True)
    ws.column_dimensions['A'].width = 52; ws.column_dimensions['L'].width = 90
    for c in 'BCDEFGHIJK': ws.column_dimensions[c].width = 15

def config():
    H, src = history(); q = H['Q']['2026-09-30']; date, price = market.close('BWXT')
    est = {int(r['year']): r for r in csv.DictReader(l for l in open(D/'raw/fmp_estimates.csv') if not l.startswith('#'))}; e = lambda y: float(est[y]['rev_avg']); ep = lambda y: float(est[y]['eps_avg'])
    B = lambda be, ba, bu: {'Bear': be, 'Base': ba, 'Bull': bu}
    gr = lambda x0, g, n=10: [round(x0*(1+g)**i, 3) for i in range(n)]
    ser = []
    def s(k, lab, u, f, v, why, source=JUDG, *seed): ser.append((k, lab, u, f, v, why, source, *seed))
    # ---- Naval reactors
    s('nv_n', 'Naval reactor sets worked on (full-set equivalents)', '#', 'n2', B([.82, 2.95, 2.78, 2.60, 2.55, 2.57, 2.60, 2.64, 2.68, 2.70, 2.72], [.84, 3.04, 3.08, 3.12, 3.16, 3.20, 3.24, 3.28, 3.30, 3.30, 3.30], [.85, 3.10, 3.20, 3.35, 3.50, 3.65, 3.75, 3.85, 3.90, 3.90, 3.90]),
      ['Shipyards deliver about 1.2 Virginia boats a year against 2 bought. The Navy slows new reactor orders in 2028 to let the yards catch up', 'Buying plan is two Virginia and one Columbia a year, plus a carrier every few years (two reactors). BWXT is paid as it builds, so it follows orders, not deliveries. Slow growth from the carrier step-up around 2030. With price, the line grows 4.2% a year to 2030, the low end of management\'s 4% to 6%, because the yards finish barely half of what is bought. One point more a year adds about 5 dollars a share', 'Carrier orders move closer together, and allied submarine or new surface-ship work is added. Management leaves both out of its plan'], IDAY+'; build rates: USNI News and Defense News, see research.md')
    s('nv_p', 'Revenue per naval reactor set', '$m', 'm', B([581]+gr(590, .022), [581]+gr(598, .03), [581]+gr(603, .036)), ['Next pricing agreement does not cover wage inflation', 'DERIVED, not disclosed: 2026 naval line less the fuel contract, divided by 3.0 sets. 3% a year is wage and material inflation; old fixed prices agreed before 2020 run off by end 2026', 'New agreement resets prices above inflation'], 'Derived from '+SDIS+'; company declines to give content per ship ('+IDAY+')')
    s('nv_f', 'Naval fuel contract', '$m', 'm', B([47]+gr(190, .02), [47]+gr(195, .03), [47]+gr(196, .035)), 'Annual fuel contract of 189 booked in Q3 2026, one supplier', Q3C)
    # ---- Special materials
    s('sp_b', 'Uranium downblending, recovery and site services', '$m', 'm', B([74]+gr(310, .02), [79]+gr(330, .05), [80]+gr(340, .065)), ['Budget squeeze', 'The line earned 277 to 287 a year in 2023-24. Downblending added 68 and the A.O.T. purchase 52 in 2025. 5% growth is my guess', 'More recovery and cleanup work'], A_+'000148695726000007/bwxt-20251231.htm')
    s('hp_t', 'High-purity depleted uranium: tonnes of contract work done', 't', 'm0', B([40, 150, 170, 190, 190, 190, 190, 190, 190, 190, 190], [50, 185, 215, 235, 245, 250, 250, 250, 245, 245, 245], [48, 200, 250, 290, 300, 300, 300, 300, 300, 300, 300]), ['New plant is late', 'Contract: 2,000 tonnes over ten years, plant sized for 300 a year. Revenue is booked as work is done, including the plant build', 'Plant fills up and foreign or commercial buyers add volume'], 'Investor Day; https://www.bwxt.com/bwxt-awarded-contract-to-produce-high-purity-depleted-uranium-for-national-defense-purposes/')
    s('hp_p', 'Price per tonne', '$m', 'n3', [.815]+gr(.815, .01), '$1.63B / 2,000 tonnes', IDAY)
    s('en_c', 'Enrichment: revenue from the signed $1.5B contract', '$m', 'm', B([12, 60, 90, 120, 130, 130, 120, 100, 80, 60, 40], [20, 110, 170, 230, 270, 280, 230, 130, 60, 0, 0], [25, 140, 230, 320, 360, 300, 125, 0, 0, 0, 0]), ['Money is released slowly; only part of the ceiling is ever ordered', 'The ceiling is 1.5B, paid by task order. Only the first order is in hand and it does not pay for production. Base spends the full ceiling by 2034', 'Faster build'], 'https://www.bwxt.com/bwxt-awarded-contract-for-nnsa-defense-fuels-program/')
    s('en_f', 'Enrichment: production work after that, if awarded', '$m', 'm', [0, 0, 0, 0, 50, 150, 280, 420, 540, 620, 680], 'The government has not awarded this. GAO is quoted at $37B for rebuilding the whole defence fuel chain over decades', IDAY)
    s('en_pr', 'Chance BWXT wins and builds it', '%', 'p', B([.1]*11, [.5]*11, [.85]*11), ['Government turns to another enricher or keeps using its stockpile, which lasts into the 2040s', 'Even odds: BWXT holds the pilot contract, but no production award exists and stockpiles last into the 2040s', 'Pilot works and production follows'], IDAY)
    # ---- Micro reactors
    s('ad_b', 'Funded reactor design, space work and TRISO fuel', '$m', 'm', B([45]+gr(130, .02), [51, 165, 174, 184, 194, 205, 216, 227, 238, 250, 262], [50]+gr(180, .09)), ['Pele ships in 2027 and nothing of size replaces it', 'Line earned 147 to 204 a year in 2023-25. Pele ships in 2027. TRISO capacity is being nearly quadrupled at Lynchburg', 'TRISO demand from several reactor makers'], SDIS)
    s('mr_n', 'Micro-reactors built (full-unit equivalents a year)', '#', 'n2', B([0, .2, .3, .4, .5, .5, .7, .8, 1, 1, 1], [0, .3, .8, 1.2, 1.6, 2, 2.5, 3, 3.5, 4, 4.5], [0, .5, 1.2, 2, 3, 4, 5, 6, 7, 8, 9]), 'Army plan: more than 20 reactors of various sizes at five bases, shared by five companies. BWXT has Fort Campbell', Q3C)
    s('mr_p', 'Price per micro-reactor', '$m', 'm', [120]+gr(120, .025), 'GUESS. Army programme is up to 2.2B for five companies; 440 each over three to four units. No price is published', 'https://cardinalnews.org/2026/08/26/bwxt-to-build-nuclear-reactor-for-army-base/ (secondary)')
    s('mr_pr', 'Chance the work goes ahead', '%', 'p', B([.15]*11, [.45]*11, [.75]*11), 'No reactor of this type has run yet. Weak evidence', JUDG)
    # ---- Commercial components
    s('sg_n', 'CANDU steam generators built', '#', 'n1', B([3, 12, 13, 12, 10, 8, 4, 2, 2, 2, 2], [3, 13, 14, 13, 11, 9, 7, 5, 4, 4, 4], [3, 14, 16, 15, 13, 11, 10, 9, 9, 9, 9]), ['Pickering slips, then nothing follows', '60 in the order book. Capacity went from 1 to 1.5 a month. Pickering (48) and Bruce are done by about 2032: this work then FALLS and must be replaced', 'Refurbishments outside Canada fill the gap'], IDAY)
    s('sg_p', 'Price per steam generator', '$m', 'n1', [14.0, 14.0, 14.0, 14.2, 14.4, 14.7, 15.0, 15.3, 15.6, 15.9, 16.2], 'CAD960M / 48 = CAD20M, at US$0.70 (rate implied by the Cambridge plant release)', 'https://world-nuclear-news.org/articles/major-contracts-awarded-for-opg-smr-and-life-extension-projects')
    s('pc_r', 'Precision Components Group', '$m', 'm', B([30]+gr(122, .015), [32]+gr(128, .045), [33]+gr(134, .08)), ['No fill of the empty half of the plant', 'About 125 in 2025, 75-80% naval. Plants are about half empty; management expects its government work to grow at a low single-digit rate, commercial work fills the rest', 'Empty half fills'], Q3C)
    s('cc_o', 'CANDU fuel and other components', '$m', 'm', B([58]+gr(203, .03), [64]+gr(215, .05), [65]+gr(220, .06)), 'What is left of the manufacturing line after medical, PCG and steam generators. Fuel for running reactors is steady', 'Derived from '+SDIS)
    # ---- New reactors
    s('nb_d', 'New reactors: signed work (Darlington 1 vessel, qualification)', '$m', 'm', B([6, 18, 15, 12, 10, 8, 4, 0, 0, 0, 0], [8, 25, 22, 16, 10, 5, 0, 0, 0, 0, 0], [8, 28, 25, 15, 8, 0, 0, 0, 0, 0, 0]), 'ESTIMATE: size of the Darlington vessel order is not split out; the pair of awards was over CAD1B with 960 for steam generators', 'https://world-nuclear-news.org/articles/major-contracts-awarded-for-opg-smr-and-life-extension-projects')
    s('sm_o', 'Small reactors ordered (industry, open to BWXT)', '#', 'i', B([0, 0, 0, 1, 1, 2, 2, 3, 3, 3, 3], [0, 1, 3, 4, 6, 8, 9, 10, 11, 12, 12], [0, 2, 4, 7, 10, 13, 16, 18, 20, 21, 22]),
      ['Darlington 1 costs far more than planned; units 2-4 and TVA wait', 'Three more at Darlington, then TVA and Rolls-Royce in Britain. Operator now says unit 1 misses October 2030 and its budget and will report by mid-2027, so I start slowly', 'Fleet orders by 2029'], OPG)
    s('sm_c', 'BWXT content per small reactor', '$m', 'm', [75]+gr(76, .025), 'Management: 50 to 100', IDAY)
    s('sm_pr', 'Chance the order happens on time and BWXT wins it', '%', 'p', B([.35]*11, [.5]*11, [.6]*11), 'Only one order in hand. Strong in Canada, open competition elsewhere', JUDG)
    s('ap_o', 'AP1000 reactors ordered (industry)', '#', 'i', B([0, 0, 0, 0, 1, 1, 2, 2, 2, 2, 2], [0, 0, 2, 3, 4, 4, 5, 5, 5, 5, 5], [0, 0, 2, 4, 6, 7, 8, 8, 8, 8, 8]), ['US utilities keep waiting', 'Westinghouse and the US government want ten under way by 2030. Management sees the commercial turning point in 2028-29', 'Eight a year by 2032'], IDAY)
    s('ap_c', 'BWXT content per AP1000', '$m', 'm', [200]+gr(205, .025), 'Management: "low hundreds of millions", with some guesswork', IDAY)
    s('ap_pr', 'Chance BWXT wins it', '%', 'p', B([.12]*11, [.3]*11, [.45]*11), 'Must beat Doosan and IHI, which have built these parts before. BWXT holds qualification contracts only', Q3C)
    s('cu_o', 'New CANDU reactors ordered', '#', 'n2', B([0]*7+[.25]*4, [0, 0, 0, 0, .5, .5, .67, .67, .67, .67, .67], [0, 0, 0, .25, .5, .75, .75, 1, 1, 1, 1]), 'Bruce C (four or more) and Wesleyville (up to eight), one about every 18 months', IDAY)
    s('cu_c', 'BWXT content per CANDU', '$m', 'm', [525]+gr(538, .025), 'Management: 350 to 700, including Kinectrics', IDAY)
    s('cu_pr', 'Chance it goes ahead on time with BWXT', '%', 'p', B([.5]*11, [.6]*11, [.75]*11), 'BWXT is the natural supplier; the risk is timing and politics', JUDG)
    # ---- Services
    s('rf_n', 'CANDU units being rebuilt (average in the year)', '#', 'n1', B([1.3, 5, 5, 5, 5, 5, 4, 3, 2, 1, 0], [1.4, 6, 6, 6, 6, 6, 5, 4, 3, 2, 1], [1.5, 6, 6, 6, 6, 6, 5, 5, 4, 4, 4]), 'Four at Pickering from January 2027 to the mid-2030s, plus Bruce units to 2033. This work also ENDS. First value covers one quarter', 'https://www.ans.org/news/2026-09-24/article-8434/ ; schedule from OPG and Bruce Power')
    s('rf_p', 'Services revenue per unit being rebuilt', '$m', 'm', [25]+gr(25, .03), 'GUESS: not disclosed. Splits a known total, so an error here moves money between this line and the next', JUDG)
    s('sv_o', 'Plant services, engineering, testing and field work', '$m', 'm', B([133]+gr(545, .04), [136, 562, 602, 642, 684, 727, 770, 814, 858, 903, 948], [138]+gr(575, .085)), ['Growth falls to 4%', 'Kinectrics and field services. Line ran at 163 to 173 a quarter in 2026, flat for four quarters. Growth fades from 7% to 5%', 'Restarts and life extensions in the US'], SDIS)
    s('md_r', 'Medical business until sold on 1 December 2026', '$m', 'm', [23]+[0]*10, 'Two months of about 34.5 a quarter. Zero afterwards', Q2C)
    # ---- Costs
    s('cv_nv', 'Variable cost: naval', '%', 'p', B([.595, .585, .592, .597, .597, .595, .593, .592, .592, .592, .592], [.590, .573, .570, .568, .566, .565, .565, .565, .565, .565, .565], [.585, .570, .565, .562, .560, .558, .556, .555, .555, .555, .555]), ['Overruns on fixed-price work, as before 2026', 'Old low-price work is finished by end 2026. That helps, but new programmes carry normal margins and management guides to flat to slightly better', 'New prices and better yields'], 'Fitted to Government adjusted EBITDA margin of 20.5% guided for 2026: '+REL)
    s('cv_sp', 'Variable cost: special materials', '%', 'p', B([.61, .62, .625, .625, .622, .62, .62, .62, .62, .62, .62], [.60, .60, .60, .60, .598, .595, .59, .59, .59, .59, .59], [.595, .59, .585, .58, .575, .57, .57, .57, .57, .57, .57]), 'Management: margins similar to other government work', IDAY)
    s('cv_ad', 'Variable cost: micro-reactors and design', '%', 'p', B([.82]*11, [.80, .80, .80, .79, .79, .78, .78, .78, .78, .78, .78], [.80, .79, .78, .77, .76, .75, .75, .75, .75, .75, .75]), 'Mostly cost-plus work', JUDG)
    s('cv_co', 'Variable cost: commercial components', '%', 'p', B([.63]*11, [.62, .62, .618, .615, .612, .61, .61, .61, .61, .61, .61], [.62, .615, .61, .605, .60, .60, .60, .60, .60, .60, .60]), 'Fitted to Commercial adjusted EBITDA margin near 13% in 2026 and up 0.5 to 1 point in 2027', Q3C)
    s('cv_nb', 'Variable cost: new reactors', '%', 'p', B([.72]*11, [.68, .68, .68, .67, .66, .66, .66, .66, .66, .66, .66], [.67, .66, .65, .64, .63, .63, .63, .63, .63, .63, .63]), 'First units of a kind carry lower margins', JUDG)
    s('cv_sv', 'Variable cost: services', '%', 'p', B([.735]*11, [.72, .72, .718, .715, .713, .71, .71, .71, .71, .71, .71], [.72, .715, .71, .705, .70, .70, .70, .70, .70, .70, .70]), 'People business; Kinectrics earned just under 40 on about 300 of revenue in 2024', 'https://quartr.com/events/bwx-technologies-inc-bwxt-m-a-announcement_3PPS22rP (secondary)')
    s('fx_g', 'Fixed plant cost: Government', '$m', 'm', B([99]+gr(372, .02), [99]+gr(371, .038), [99]+gr(376, .065)), 'Licensed plants cost much the same whether busy or not; management says large fixed costs are why it gives no price per ship. The size is my estimate', IDAY)
    s('fx_c', 'Fixed plant cost: Commercial', '$m', 'm', B([24, 96, 97, 97, 98, 99, 99, 99, 100, 101, 102], [24, 97, 104, 120, 140, 152, 163, 175, 187, 199, 211], [24, 100, 118, 142, 168, 195, 222, 248, 272, 293, 312]), ['US plant is postponed', 'Management says it goes ahead with a US heavy-component plant whatever happens. I add running cost from 2029', 'More plants'], Q3C)
    s('rd', 'Research and development (cash)', '$m', 'm', B([4.3]+gr(17, .03), [4.3]+gr(18, .07), [4.3]+gr(19, .12)), '12.1 in nine months of 2026', S10Q)
    s('sg', 'Selling, general and corporate cost (cash)', '$m', 'm', B([102, 377, 370, 366, 370, 377, 385, 393, 401, 409, 417], [102, 386, 407, 428, 450, 473, 496, 520, 545, 571, 597], [102, 394, 430, 470, 514, 560, 605, 650, 694, 736, 776]), 'Q3 2026 was 117.2 with about 9.8 of stock comp, 14 of one-off costs and 6 of depreciation and amortization. Grows a little slower than revenue. In the bear case management cuts overhead for three years after orders fall', REL)
    s('oneoff', 'Restructuring and deal costs the company leaves out of adjusted figures', '$m', 'm', B([12, 25, 90, 40, 15, 10, 10, 10, 10, 10, 10], [12, 20, 15, 12, 10, 10, 10, 10, 10, 10, 10], [10, 15, 10, 10, 10, 10, 10, 10, 10, 10, 10]), ['Includes 105 for a plant stopped by the regulator in 2028-29', 'These were 60.6 in 2025 and 14.1 in Q3 2026. They keep coming back, so I keep charging some', 'As base'], REL)
    s('jv', 'Profit share from site-management joint ventures', '$m', 'm', B([23, 88, 84, 80, 80, 82, 84, 86, 88, 90, 92], [24, 101, 105, 109, 113, 118, 123, 128, 133, 138, 143], [25, 105, 112, 120, 128, 136, 145, 154, 163, 172, 180]), ['Loses one contract at re-bid in 2028', '72.0 in nine months of 2026, up 28%. Sits inside operating income with no revenue against it. Contracts run five years with options', 'One more site won'], A_+'000148695726000007/R102.htm')
    s('sbc_pct', 'Stock compensation as % of revenue', '%', 'p', [.0095, .0112, .0112, .011, .011, .011, .011, .011, .011, .011, .011], '29.9 in nine months of 2026 (1.1%), up from 0.8% in 2025', A_+'000148695726000051/R44.htm')
    # ---- Capital
    s('cx_m', 'Capex to keep plants running, % of revenue', '%', 'p', [.039, .038, .038, .038, .037, .036, .036, .036, .035, .035, .035], 'Management: 3.5% to 4%', IDAY)
    s('cx_g', 'Growth capex', '$m', 'm', B([42, 80, 70, 45, 30, 25, 20, 20, 20, 20, 20], [47, 91, 92, 92, 92, 88, 85, 82, 80, 78, 76], [48, 100, 125, 140, 150, 150, 150, 150, 145, 140, 135]), ['Projects stopped after 2028', 'Uranium plant, US component plant, fuel. Total stays near 6% of revenue in 2026-27 as guided, then 5% to 6%', 'More growth needs more plant'], Q3C)
    s('dep_plant_r', 'Depreciation, % of opening net plant', '%', 'p', [.084, .084, .087, .090, .093, .096, .098, .10, .10, .10, .10], 'Q3 2026 D&A of 33.5 less about 6 of amortization. Low today because 715 of plant is still being built and is not depreciated yet; rises as it opens', A_+'000148695726000051/R30.htm')
    s('amort_d', 'Amortization of intangibles', '$m a year', 'm', [4.7, 18.5, 18, 17.5, 17, 16.5, 16, 15.5, 15, 14.5, 14], 'Schedule of 18.7 for 2027, less medical, plus about 3.5 for PCG', A_+'000148695726000007/R51.htm ; '+SDEAL)
    s('cash_yield', 'Interest earned on cash', '%', 'p', [.030, .032, .032, .032, .032, .032, .032, .032, .032, .032, .032], 'Q3 2026: 4.1 on about 590 of cash, 2.8% a year', REL)
    s('px_index', 'Share price path used for stock awards and buybacks (multiple of today)', 'x', 'n2', B([1.0, 0.845, 0.715, 0.604, 0.511, 0.432, 0.458, 0.486, 0.516, 0.547, 0.58], [1.0, 1.046, 1.093, 1.143, 1.195, 1.25, 1.331, 1.418, 1.511, 1.61, 1.715], [1.0, 1.141, 1.303, 1.487, 1.697, 1.936, 2.122, 2.325, 2.547, 2.79, 3.057]), 'Follows the year-5 and year-10 share prices each case produces (Valuation sheet)', 'Fitted to this model')
    for k, lab, v, why in [('ar', 'Receivables, contracts in progress and retainages', [.276, .271, .270, .270, .270, .270, .270, .270, .270, .270, .270], '28% at 30 Sep 2026, 27% at end 2025. I go back to 27%. Long contracts are billed after the work'), ('inv', 'Inventory', [.0098]+[.0105]*10, '1.0%'), ('oca', 'Other current assets', [.041]+[.040]*10, '4.0% without assets held for sale'),
                           ('ap', 'Payables', [.071, .068, .064, .060, .057, .055, .055, .055, .055, .055, .055], '7.9% at 30 Sep, double the 4.4% at end 2025. I let it fall back over four years: this costs cash'), ('ocl', 'Accrued pay and other current liabilities', [.064]+[.064]*10, '6.2% at 30 Sep, 7.0% at end 2025')]:
        s(k+'_pct', lab+' as % of revenue', '%', 'p', v, why, S10Q)
    s('cl_pct', 'Customer advances as % of revenue', '%', 'p', B([.115, .10, .085, .08, .08, .08, .08, .08, .08, .08, .08], [.119, .117, .113, .108, .104, .10, .10, .10, .10, .10, .10], [.12, .118, .115, .112, .11, .11, .11, .11, .11, .11, .11]), 'Jumped to 428 (12%) from 305 (9.5%) in nine months. Helped 2026 cash flow and drains as the work is done', S10Q)
    # ---- Debt and capital return
    s('rate_old', 'Interest rate: old 4.125% notes', '%', 'p', [.026]+[0]*10, 'Coupon less the part added to plant cost (capitalized)', REL)
    s('rate_n34', 'Interest rate charged to profit: 6.500% notes', '%', 'p', [.045, .042, .045, .048, .052, .055, .058, .06, .062, .063, .063], 'Coupon is 6.5% (32.5 a year). 25.7 of interest was added to plant cost in 2025 and is already inside capex, so only the rest is charged here. The gap closes as plants open', NOTES)
    s('repay_cv', 'Repayment: 0% convertible notes', '$m', 'm', [0]*4+[1250]+[0]*6, 'Due 1 November 2030, principal in cash', CONV)
    s('draw_new', 'New borrowing to refinance them', '$m', 'm', B([0]*4+[1150]+[0]*6, [0]*4+[750]+[0]*6, [0]*4+[700]+[0]*6), 'Free money ends in 2030. The part not paid from cash is refinanced', JUDG)
    s('repay_new', 'Repayment: refinancing debt', '$m', 'm', B([0]*6+[50]*5, [0]*11, [0]*11), 'Kept outstanding; bear pays some down', JUDG)
    s('rate_new', 'Interest rate: refinancing debt', '%', 'p', B([.0]*5+[.08]*6, [0]*5+[.0625]*6, [0]*5+[.06]*6), 'The 2034 notes cost 6.5% in November 2026', NOTES)
    s('dividend', 'Dividends', '$m', 'm', B([24.2, 97, 97, 97, 97, 97, 97, 97, 97, 97, 97], [24.2, 98, 101, 105, 109, 113, 118, 124, 130, 137, 144], [24.2, 98, 104, 111, 119, 128, 138, 150, 162, 175, 190]), '$0.27 a quarter, raised a little each year in the forecast', REL)
    s('buyback', 'Buybacks after December 2026', '$m', 'm', B([0, 60]+[20]*9, [0, 100, 100, 100, 60, 150, 220, 260, 300, 340, 380], [0, 100, 100, 100, 60, 200, 300, 380, 450, 520, 600]), 'New 375 authorization. Management plans modest purchases to offset stock awards; I add more once cash builds up. The 347.6 already spent is in the opening entries', BUYB)

    c = lambda k, lab, u, f, v, why, so=JUDG: (k, lab, u, f, v, why, so)
    scal = [
        c('prob', 'Probability', '%', 'p', [.25, .55, .20], 'Bear 25%: needs two or three of a naval slowdown, a plant stopped by the regulator (it happened at the Tennessee fuel plant in 2010) and stalled new reactors. Bull 20%: needs management\'s 2030 plan beaten and reactor fleets ordered. Base 55%: government demand is contracted and the supplier is hard to replace'),
        c('wacc', 'Discount rate', '%', 'p', .085, 'Beta 0.85, equity premium 4.62%, 10-year Treasury 5.03%: cost of equity 9.0%. Debt is 12% of value at 5.1% after tax. Blend 8.5%. The beta is my own 5-year weekly figure against the S&P 500 (0.78, plus or minus 0.11) pulled one third of the way to 1. The last three years alone give 1.06, which would mean 9.3%. Below the 9% line because the customer cannot switch supplier (by management\'s account) and debt is rated BBB by Fitch', 'shared/data/raw/px_BWXT.json and px_SPY.json; premium: Damodaran, 1 Dec 2026, https://pages.stern.nyu.edu/~adamodar/New_Home_Page/home.htm'),
        c('tg', 'Terminal growth', '%', 'p', [.025, .03, .035], 'Navy budgets and wages grow about with the economy'),
        c('tm', 'Terminal operating margin (after stock comp)', '%', 'p', [.105, .157, .185], 'Close to each case\'s own final year. Adjusted operating margin was about 14% in the last 12 months. Curtiss-Wright, the best comparable, earns more but sells parts, not one-off heavy equipment'),
        c('ronic', 'Return on new capital after year 10', '%', 'p', [.11, .16, .19], 'Today about 17%: 390 after tax on 2,210 of capital (equity plus debt less cash and assets held for sale)'),
        c('tax_rate', 'Tax rate', '%', 'p', .22, 'Adjusted rate 21.8% in Q2 and 22.2% in Q3 2026', REL), c('am_ded', 'Share of amortization that is tax deductible', '%', 'p', .3, 'ESTIMATE. PCG was bought as an LLC (deductible); Kinectrics, the larger one, was bought as shares (not deductible)', SDEAL),
        c('dep_cogs', 'Share of depreciation in cost of revenue', '%', 'p', .9, 'Mostly plants'), c('am_cogs', 'Share of amortization in cost of revenue', '%', 'p', .0, 'Assumed in overhead; not disclosed'), c('sbc_cogs', 'Share of stock comp in cost of revenue', '%', 'p', .15, 'Not disclosed'), c('sbc_rnd', 'Share of stock comp in R&D', '%', 'p', 0, 'Not disclosed'),
        c('min_cash', 'Minimum cash before the model issues shares', '$m', 'm', 100, 'Has run on 40 to 80 of cash; undrawn 1,250 credit line', A_+'000110465926121983/tm2628825d1_8k.htm'), c('nol0', 'Tax losses available at start', '$m', 'm', 0, 'Immaterial and fully reserved', A_+'000148695726000007/R70.htm'),
        c('other_claims', 'Other claims and assets', '$m', 'm', [-90, -40, 10], 'Plus about 150 for the kept 20% of the medical business (bear 100, bull 200). Less pension and retiree health shortfall 138 and site cleanup 106, both after 22% tax (190). Leases left out because rent is in costs', S10Q),
        c('exit_metric', 'Exit multiple basis (1 = EBITDA before stock comp, 2 = sales)', '#', 'i', 2, 'Sales, by the shared rule of 26 December 2026'),
        c('exit_eb5', 'Year-5 EV / EBITDA, on EBITDA before stock comp (not used)', 'x', 'x', [9.9, 14.4, 17.4], 'Used before 26 December 2026, and now only as a test. Peer multiples are quoted after stock comp, so I set the multiple there and convert (about 5% to 7% lower). After stock comp, base 15.2 = government 66.5% x 15.5 (General Dynamics and Lockheed about 16) + commercial 23% x 17 + joint ventures 10.5% x 9.5 (Amentum 9.4). That is about 18.5x operating profit, where the big primes trade. Bear 10.7 = 73% x 11.5 + 12% x 9 + 15% x 8, still over 20x bear earnings. Bull 18.3 = 58% x 18 + 33% x 21 + 9% x 10', 'StockAnalysis, see Comps; https://stockanalysis.com/stocks/amtm/statistics/'),
        c('exit_s5', 'Year-5 EV / sales', 'x', 'n2', [1.61, 2.77, 3.31], 'Shared formula at each case\'s own growth and margins, times the industry ratio. Bear: 0.8 times the middle', 'ExitMultiple tab'), c('exit_eb10', 'Year-10 EV / EBITDA, on EBITDA before stock comp (not used)', 'x', 'x', [9.1, 12.3, 14.6], 'Used before 26 December 2026. Same method, growth near 5% by then. After stock comp: base 13.0 = 60% x 13.5 + 30% x 13.5 + 10% x 9; bear 9.8; bull 15.3', 'As above'), c('exit_s10', 'Year-10 EV / sales', 'x', 'n2', [1.67, 2.54, 2.93], 'Same formula at that year\'s growth and margins', 'ExitMultiple tab'),
        c('div_ps', 'Dividends per share, average a year', '$', 'n2', [1.08, 1.18, 1.25], '$1.08 a year now', REL), c('w_dcf', 'Weight: DCF', '%', 'p', .5, 'Equal weight. The business is steady enough for a cash flow model, and the exit value ties it to what buyers pay'), c('w_exit', 'Weight: year-5 exit value', '%', 'p', .5, 'As above'), c('w_cust', 'Weight: company-specific', '%', 'p', 0, 'Not used'),
        c('deal_frac', 'Share of the quarter the note swap was in place', '%', 'p', round(48/92, 3), 'Closed 13 November', NOTES),
        c('r0', 'New reactor revenue: share booked in the order year', '%', 'p', .15, 'Heavy parts take three to four years to make'), c('r1', '...one year later', '%', 'p', .30, 'As above'), c('r2', '...two years later', '%', 'p', .30, 'As above'), c('r3', '...three years later', '%', 'p', .25, 'As above')]
    G = lambda k, lab, v, f, why, so: (k, lab, '$m', v, f, why, so)
    glob = [('open_ppe_plant', 'Opening net plant', '$m', q['ppe'], 'm', 'Balance sheet 30 Sep 2026; medical plant (482) already moved out', S10Q),
        ('open_debt_cv', 'Opening debt: 0% convertible notes (face value)', '$m', 1250, 'm', 'Face value', CONV), ('open_debt_old', 'Opening debt: 4.125% notes and small items, net of 30 of unamortized costs', '$m', round(q['debt']-1250, 3), 'm', 'Reported total less face value of the convertibles', S10Q), ('open_debt_n34', 'Opening debt: 6.500% notes', '$m', 0, 'm', 'Issued 13 Nov 2026', NOTES), ('open_debt_new', 'Opening debt: 2030 refinancing', '$m', 0, 'm', 'None yet', NOTES),
        ('cv_carry', 'Face value of the convertible / present value used in the cash flow model', 'x', round(1250/CV_PV, 6), 'n2', 'Takes the full face value out of reported debt, then the present value goes back in. The year-5 price repays the full 1,250 in 2030', S10Q),
        G('ms_cash', 'Medical sale: cash received', 600, 'm', 'ESTIMATE: 80% of the 750. A press summary of Fitch\'s September report cites about 600 of proceeds (securities.io, secondary). Management says "750 of consideration" plus up to 50 later, and a 20% stake kept. The 10-Q also calls it a transaction valued at up to 800. If all 750 were cash on top of the stake, the gain would be about 280, yet the 10-Q expects no significant gain', Q2C+' ; '+SDEAL),
        G('ms_cost', 'Medical sale: tax and costs', 20, 'm', 'ESTIMATE, nothing disclosed', JUDG), G('ms_keep', 'Medical sale: book value of the stake kept', 150, 'm', '20% of 750', Q2C),
        G('ms_net', 'Medical net assets removed', round(40.822+659.531-29.032-16.700, 3), 'm', 'Held-for-sale assets 700.4 less liabilities 45.7', S10Q),
        G('bb_usd', 'Shares bought back, November and December 2026', 347.6, 'm', 'Reported', BUYB), ('bb_px', 'Average price paid', 'USD', 123.63, 'px', 'ESTIMATE: volume-weighted close, 4 Nov to 21 Dec 2026. Range of plausible answers 2.7 to 2.9 million shares', 'shared/data/raw/px_BWXT.json'),
        G('n34', 'New 6.500% notes', 500, 'm', 'Reported', NOTES), G('tend', 'Cash paid for tendered notes', 726.2, 'm', '370.591 x 0.98315 + 371.309 x 0.97444', TEND), G('defe', 'Cash set aside for untendered notes', 58.1, 'm', '29.409 + 28.691', TEND), G('n_fee', 'Fees on the new notes', 8, 'm', 'ESTIMATE: 1.5%', JUDG), G('old_out', 'Old notes removed, carrying value', 769.916, 'm', 'All but 1.967 of other debt', S10Q)]
    med26 = [('Q4 25', 29.0, 31.0), ('Q1 26', 30.0, 31.0), ('Q2 26', 32.0, 31.0), ('Q3 26', 33.5, 0)]
    glob += [(f'pf_q{i+1}', f'Adjustment to continuing business, {n}: less medical, plus PCG before purchase', '$m', round(p-md, 1), 'm', f'Less {md} of medical (estimate), plus {p} of PCG (125 a year)', 'research.md section E') for i, (n, md, p) in enumerate(med26)]
    z = lambda v: [v]+[0]*8; qi = lambda k, lab, v, why, so=S10Q: (k, lab, '$m', 'm', z(v), why, so)
    qin = [('ph_'+k, 'Share of annual revenue: '+lab, '%', 'p', [1]+p*2, why, 'Compare Hist_Q') for k, lab, p, why in [('naval', 'Naval', [.24, .245, .25, .265], 'Fourth quarter is seasonally strong'), ('special', 'Special materials', [.23, .245, .255, .27], 'New programmes ramp'), ('micro', 'Micro-reactors', [.24, .25, .25, .26], 'Even'), ('comp', 'Commercial components', [.235, .245, .25, .27], 'Fourth quarter is seasonally strong'), ('new', 'New reactors', [.2, .23, .27, .3], 'Ramp'), ('serv', 'Services', [.24, .25, .25, .26], 'Even'), ('med', 'Medical', [.25]*4, 'None')]]
    qin += [qi('acq_cash', 'Net cash out: medical sale, buyback and note swap together', '=0-{g.ms_cash}+{g.ms_cost}+{g.bb_usd}+{g.tend}+{g.defe}+{g.n_fee}-{g.n34}', 'The engine has one slot for post-quarter deals, so three events share it. See PostQuarter tab for each piece', 'PostQuarter tab'),
        qi('pf_rev', 'Remove medical revenue from the working-capital base', -23, 'October and November medical revenue has no working capital left behind', JUDG),
        qi('adj_oca', 'Medical: current assets out', -40.822, 'Held for sale'), qi('adj_onca', 'Medical: long-term assets out, less stake kept', '=0-659.531+{g.ms_keep}', 'Held for sale 659.5; the stake comes back as an investment'),
        qi('adj_ocl', 'Medical: current liabilities out', -29.032, 'Held for sale'), qi('adj_oncl', 'Medical: long-term liabilities out', -16.700, 'Held for sale'),
        qi('adj_debt_old', 'Old notes removed', '=0-{g.old_out}', 'Tendered or paid off', TEND), qi('adj_debt_n34', 'New notes', '={g.n34}', '13 November 2026', NOTES),
        qi('adj_equity', 'Equity: gain on sale, less buyback, less loss on the swap', '={g.ms_cash}-{g.ms_cost}+{g.ms_keep}-{g.ms_net}-{g.bb_usd}-({g.tend}+{g.defe}+{g.n_fee}-{g.old_out})', 'Balancing entry. Implied gain on the medical sale is about 75 before currency losses held in equity', 'PostQuarter tab'),
        ('adj_shares', 'Shares retired', 'm', 'n2', z('=0-{g.bb_usd}/{g.bb_px}'), 'Dollars reported, price estimated', BUYB)]
    R = lambda k, lab, d, ab=None, u='$m', f='m', d0=None: Row(k, lab, u, f, d=d, ab=ab, agg=None, d0=d0)
    lag = lambda p, n: [R(f'{p}_l1', f'{n}: orders last year', f'={{{p}_o<}}', None, '#', 'n2', '=0'), R(f'{p}_l2', f'{n}: orders two years ago', f'={{{p}_l1<}}', None, '#', 'n2', '=0'), R(f'{p}_l3', f'{n}: orders three years ago', f'={{{p}_l2<}}', None, '#', 'n2', '=0'),
        R(f'{p}_w', f'{n}: reactors worked on (order-weighted)', f'={{s.r0}}*{{{p}_o}}+{{s.r1}}*{{{p}_l1}}+{{s.r2}}*{{{p}_l2}}+{{s.r3}}*{{{p}_l3}}', None, '#', 'n2'), R(f'{p}_r', f'{n}: expected revenue', f'={{{p}_w}}*{{{p}_c}}*{{{p}_pr}}')]
    rows = ['Naval: reactor sets x revenue per set, plus fuel', R('rev_naval_d', 'Naval reactors and fuel', '={nv_n}*{nv_p}+{nv_f}', 'seg_naval'),
        'Special materials: tonnes x price, enrichment contract, follow-on x probability', R('hp_r', 'High-purity depleted uranium', '={hp_t}*{hp_p}'), R('en_r', 'Enrichment', '={en_c}+{en_f}*{en_pr}'), R('rev_special_d', 'Special materials', '={sp_b}+{hp_r}+{en_r}', 'seg_special'),
        'Micro-reactors: units x price x probability', R('mr_r', 'Micro-reactor units', '={mr_n}*{mr_p}*{mr_pr}'), R('rev_micro_d', 'Micro-reactors and design', '={ad_b}+{mr_r}', 'seg_micro'),
        'Commercial components', R('sg_r', 'Steam generators for refurbishment', '={sg_n}*{sg_p}'), R('rev_comp_d', 'Commercial components', '={sg_r}+{pc_r}+{cc_o}', 'seg_comp'),
        'New reactors: orders x content x probability, spread over four years', *lag('sm', 'Small reactors'), *lag('ap', 'AP1000'), *lag('cu', 'CANDU'), R('rev_new_d', 'New reactors', '={nb_d}+{sm_r}+{ap_r}+{cu_r}'),
        'Services: refurbishment units x revenue per unit, plus other', R('rf_r', 'Refurbishment services', '={rf_n}*{rf_p}'), R('rev_serv_d', 'Nuclear services', '={rf_r}+{sv_o}', 'seg_serv'), R('rev_med_d', 'Medical (sold)', '={md_r}', 'seg_med'),
        'Other', R('jv_c', 'Joint venture profit, shown as negative cost', '=0-{jv}'), R('capex_plant_d', 'Capex', '={cx_m}*{rev_d}+{cx_g}'), R('cx_t', 'Capex % of revenue', '={capex_plant_d}/{rev_d}', None, '%', 'p'), R('c_med_v', 'Medical cash cost', '=0.60*{md_r}')]
    costs = [('naval', 'Naval', 'cogs', 'naval', 'cv_nv', None), ('special', 'Special materials', 'cogs', 'special', 'cv_sp', None), ('micro', 'Micro-reactors', 'cogs', 'micro', 'cv_ad', None), ('gfix', 'Government plants, fixed', 'cogs', None, None, 'fx_g'), ('comp', 'Commercial components', 'cogs', 'comp', 'cv_co', None), ('newr', 'New reactors', 'cogs', 'new', 'cv_nb', None), ('serv', 'Services', 'cogs', 'serv', 'cv_sv', None), ('cfix', 'Commercial plants, fixed', 'cogs', None, None, 'fx_c'), ('med', 'Medical', 'cogs', None, None, 'c_med_v'),
             ('rd', 'R&D', 'rnd', None, None, 'rd'), ('sg', 'Overhead', 'sga', None, None, 'sg'), ('jv', 'Joint venture profit (income)', 'other', None, None, 'jv_c'), ('one', 'One-off costs', 'other', None, None, 'oneoff')]
    gov = lambda y: f'({{rev_naval@{y}}}+{{rev_special@{y}}}+{{rev_micro@{y}}})'; com = lambda y: f'({{rev_comp@{y}}}+{{rev_new@{y}}}+{{rev_serv@{y}}}+{{rev_med@{y}}})'
    ae = lambda y: f'{{ebitda@{y}}}+{{c_one@{y}}}'
    aeps = lambda y, pen: f'({{ni@{y}}}+0.78*({{c_one@{y}}}+0.65*{{amort@{y}}}+{pen}))/{{sh@{y}}}'
    q26 = ['2026-03-31', '2026-06-30', '2026-09-30']; H9 = [H['Q'][x] for x in q26]
    ebitda9 = sum(h['rev']-h['cogs']-h['rnd']-h['sga']-h['other_opex']+h['da'] for h in H9); one9 = round(sum(h['k_ae'] for h in H9)-ebitda9, 1); rev9 = sum(h['rev'] for h in H9)
    FM = 'FMP financial-estimates, 2026-12-24 (analyst averages)'; rep_ebitda = sum(H['Q'][x]['rev']-H['Q'][x]['cogs']-H['Q'][x]['rnd']-H['Q'][x]['sga']-H['Q'][x]['other_opex']+H['Q'][x]['da'] for x in sorted(H['Q'])[-4:]); ttm_gp = sum(H['Q'][x]['rev']-H['Q'][x]['cogs'] for x in sorted(H['Q'])[-4:])
    TG = 'Q3 2026 release and call; 2030 targets from the Investor Day (secondary)'
    guid = [('Revenue', 'Q4 FY26', 3800-rev9, 3800-rev9, e(2026)-rev9, '{rev@fq0}', 'm', 'Guidance is about 3,800 for the year. It needs a fourth quarter 14% above the third. I sit slightly below both', REL),
        ('Revenue', 'FY26', 3800, 3800, e(2026), '{rev@fy0}', 'm', 'As above', REL), ('EBITDA, company definition (after stock comp, before one-offs)', 'FY26', 667, 667, None, '{ebitda@fy0}+{c_one@fq0}+'+str(one9), 'm', f'Adds back {one9} of one-off cost already charged in nine months, and my fourth-quarter figure. FMP EBITDA estimates are not used', REL),
        ('Free cash flow', 'FY26', 350, 360, None, '{fcf@fy0}', 'm', 'Company defines it the same way', REL),
        ('Revenue', 'FY27', e(2026)*1.07, e(2026)*1.09, e(2027), '{rev@fy1}', 'm', 'Guidance is "high single digit" growth: I show 7% to 9%', Q3C), ('EBITDA, company definition', 'FY27', 667*1.07, 667*1.12, None, ae('fy1'), 'm', '"High single to low double digit"', Q3C), ('Earnings per share, company definition', 'FY27', 4.745*1.07, 4.745*1.12, ep(2027), aeps('fy1', 16), 'n2', 'Adds back one-offs, purchase amortization and about 16 of pension income, which the engine leaves out. The result is just above the guided range while EBITDA is a little below its middle: the November-December buyback came after the guidance and lowered my share count', Q3C), ('Free cash flow', 'FY27', 355, 375, None, '{fcf@fy1}', 'm', '"Flat to slightly higher"', Q3C),
        ('Government revenue', 'FY27', 2570*1.08, 2570*1.11, None, gov('fy1'), 'm', 'High single to low double digit growth', Q3C), ('Commercial revenue', 'FY27', 1237*1.01, 1237*1.04, None, com('fy1'), 'm', 'Low single digit in total because medical leaves', Q3C),
        ('Revenue', 'FY28', None, None, e(2028), '{rev@fy2}', 'm', 'I start new reactor orders later after the Darlington news', FM), ('Revenue', 'FY29', None, None, e(2029), '{rev@fy3}', 'm', 'Same', FM),
        ('Revenue', 'FY30', 5500, 6000, e(2030), '{rev@fy4}', 'm', 'Below both. Three reasons: enrichment money comes slower than 24% growth a year in special materials, new reactors start a year or two later, and naval sets grow slowly', TG), ('EBITDA, company definition', 'FY30', 1100, 1200, None, ae('fy4'), 'm', 'Lower revenue and a slightly lower margin', TG), ('Free cash flow', 'FY30', 525, 575, None, '{fcf@fy4}', 'm', 'Follows from lower profit', TG), ('Earnings per share, company definition', 'FY30', None, None, ep(2030), aeps('fy4', 16), 'n2', 'Three analysts only. The 0% convertible is still free money in 2030; refinancing it costs from 2031', FM)]
    return dict(ticker='BWXT', name='BWX Technologies', cur='USD', gaap='US GAAP', ppy=4, stub=1, last_actual='2026-09-30', price=round(price, 2), price_date=date, price_src='StockAnalysis daily history, shared/data/raw/px_BWXT.json',
        fy_label=lambda d: f'FY{d:%y}', segments=[('naval', 'Naval reactors'), ('special', 'Special materials'), ('micro', 'Micro-reactors'), ('comp', 'Components'), ('new', 'New reactors'), ('serv', 'Nuclear services'), ('med', 'Medical (sold)')], hist=H, sources=src,
        ppe_classes=[('plant', 'Plants', 'declining')], debt=[('cv', '0% convertible notes (2030)'), ('old', '4.125% notes and other'), ('n34', '6.500% notes (2034)'), ('new', 'Refinancing debt (from 2030)')],
        globals=glob, scalars=scal, series=ser, qinputs=qin, driver_rows=rows, costs=costs,
        shares=dict(basic=[('Common shares, 30 Oct 2026 (10-Q cover)', 91.625197, '2026-10-30', A_+'000148695726000051/R1.htm')], deal='=-347.6/123.63', deal_src='Shares bought in Nov-Dec 2026: 347.6 at an estimated 123.63 average. Dollars from '+BUYB,
            options=[('Options', .427, 94.40, A_+'000148695726000007/R94.htm (year-end 2025)'), ('Restricted stock units', .128, 0, A_+'000148695726000007/R95.htm (year-end 2025)'), ('Performance shares at expected vesting', .616, 0, A_+'000148695726000007/R95.htm (year-end 2025)')],
            converts=[('0% notes due 2030: 1,250 due Nov 2030, at present value; capped-call price', CV_PV, 396.24, CONV)],
            notes=['The notes convert at $262.51 (4.76m shares). BWXT paid 131.9 for a capped call that offsets the dilution up to $396.24, so I treat them as plain debt below that price.', 'The cover count of 91.63m predates the November-December buyback. Data sites that use it overstate the share count by about 3%.', 'No coupon is paid, so 1,250 due in 3.9 years is worth about 998 today at 6%. The fair value of 1,092 in the 10-Q includes the right to convert, which the capped call offsets.', 'Award counts are from year-end 2025; the September figures are not disclosed. Counting 0.74m unvested awards and also charging future stock comp overlaps slightly: about 0.8% of value, on the harsh side.']),
        case_story={'Bear': 'The Navy slows reactor orders in 2028 so shipyards can catch up. The regulator stops a fuel plant for months. Enrichment stays a pilot. Darlington overruns freeze small-reactor orders, the refurbishment work ends in the early 2030s with little to replace it, and the multiple falls below that of shipbuilders.',
            'Base': 'Naval work grows about 4% a year. The uranium plant ramps and the enrichment contract is spent in full, with even odds of a production award. New reactor orders start in 2028, about a year or two later than hoped. Revenue in 2030 ends below the company target.',
            'Bull': 'Management beats its 2030 plan. Small-reactor and AP1000 fleets are ordered by 2029, enrichment moves to production, and carrier orders speed up.'},
        val_note='DCF and year-5 exit weighted equally. Operating income includes joint venture profit. Post-quarter sale, buyback and note swap are in opening net debt (PostQuarter tab).', verdict='Watch', extra_tabs={'ExitMultiple': exitmult, 'PriceTest': pricetest, 'SumOfParts': sotp, 'PostQuarter': bridge, 'Backlog': cover, 'NewReactors': newbuild},
        reverse=dict(m0=.141, m0_why='Adjusted EBITDA for the last 12 months 630.7 less D&A 123.5, over revenue of 3,601. Stock comp is already deducted', s2c=2.3, s2c_why='What the base case needs: about 3,440 of revenue added over ten years for 1,500 of new plant (after depreciation) and working capital', margins=[.12, .14, .16, .18, .20], verdict=['There is no single growth number. To earn 8.5% a year at today\'s price, revenue must grow about 11% a year for ten years at a 16% margin if value after year 10 comes from cash flows, or about 10% if the shares then trade on my year-10 multiple. At a 9% rate it is 12%. My base case has 7%, and a buyer of that case earns about 5% to 6% a year.',
            'BWXT itself grew 8.5% a year from 2015 to 2025 (1,416 to 3,198), and part of that was bought. Over the same ten years Curtiss-Wright grew 4.7%, General Dynamics 5.2% and Huntington Ingalls 5.9%. Teledyne (10%), TransDigm (12.5%) and HEICO (14%) reached this range, but by buying many companies. (SEC XBRL company facts, annual revenue.)',
            'The company\'s 2030 target is 10% to 12% growth a year from 2026, so the price needs that pace to last ten years, not four. If the plan is met and growth then falls back to my base pace, the shares are worth about 129 dollars. See the PriceTest tab.']),
        peers=market.peers(['CW', 'HII', 'GD', 'LMT', 'LHX', 'TDY', 'HWM', 'GEV', 'CCJ']), comp_gp=round(ttm_gp-47+22, 0), comp_ebitda=round(rep_ebitda-25+9, 0), comp_src=f'Same basis as peers: reported operating profit plus D&A for 12 months to Sept 2026 ({rep_ebitda:,.0f}), after stock comp and one-off costs, less medical (estimate 25) plus nine months of PCG (estimate 9). On the company definition (630.7, one-offs left out) it is 615. Gross profit less medical 47 plus PCG 22, both estimates',
        guidance=guid,
        unit_econ=[('Government revenue ($m)', 'm0', '{rev_naval}+{rev_special}+{rev_micro}'), ('Commercial revenue ($m)', 'm0', '{rev_comp}+{rev_new}+{rev_serv}+{rev_med}'), ('Naval reactor sets worked on', 'n2', '{nv_n}'), ('Revenue per set ($m)', 'm0', '{nv_p}'), ('Uranium tonnes (HPDU)', 'm0', '{hp_t}'), ('Enrichment revenue ($m)', 'm0', '{en_r}'), ('Steam generators built', 'n1', '{sg_n}'), ('Small reactors ordered (industry)', 'n0', '{sm_o}'), ('New reactors, share of revenue', 'p', '{rev_new}/{rev}'), ('Company-definition EBITDA margin', 'p', '({ebitda}+{c_one})/{rev}'), ('Capex % of revenue', 'p', '{cx_t}')],
        hist_kpis=[('k_cont', 'Revenue without medical (medical is my estimate)', 'm'), ('k_ae', 'Adjusted EBITDA, company definition', 'm'), ('k_gm', 'Government adjusted EBITDA margin', 'p'), ('k_cm', 'Commercial adjusted EBITDA margin', 'p'), ('k_jv', 'Joint venture profit inside operating income', 'm'), ('k_ord', 'Orders booked', 'm'), ('k_bkg', 'Government backlog', 'm'), ('k_bkc', 'Commercial backlog', 'm')],
        summary_notes=['COMPARISON POINT, not a frontier idea: a mature $12B to $13B company, kept as a yardstick. No Frontier tab for that reason.', 'Medical revenue in history is an estimate: filings do not split it out. It is taken out of the Nuclear Manufacturing line, which is also my assumption.', 'Medical sale cash (600) and the number of shares bought (2.81m) are estimates. See PostQuarter tab.'])
