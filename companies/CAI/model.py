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
# Blood cases (thousands) and underlying price. Q3 26 cases: my estimate. The call says both tests sped up (tissue was +13% and blood +50% in Q2), so blood is between 11.3 and 12.6; mix 'in line with the past two quarters' (17.4%, 18.1%) points to the low end. Q2 and Q3 26 prices are my estimates between 2,421 (Q1) and the 2,400-2,500 the CFO gave for 2026
BLOOD = {'Q2_2025': (7.146, 1900), 'Q3_2025': (7.537, 2377), 'Q4_2025': (8.55, 2500), 'Q1_2026': (9.2, 2421), 'Q2_2026': (10.7, 2430), 'Q3_2026': (11.5, 2450)}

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
    for t in ['I read the true rise over the last year as about 4%, the middle of the 0% to 7% range, not 19%. The forecast starts at the price in the Q4 2026 guide, 4,077 a case. From there tissue gains 1.8% in 2027 and 1.5% in 2028, then stays flat.',
              'Blood gets a separate step for the 5,250 Medicare rate. In the base case Medicare pays it from January 2027 and contracts worth 20% of sales follow by 2029. That is 57% of the full rise.',
              'Payments for older tests keep their own line and fade out by 2031. They never enter the price or the growth rate.']: r += 1; m.put(ws, r, 1, t)
    r += 2; m.sec(ws, r, 'What the 5,250 blood rate could be worth a year at the Q3 2026 test volume', 5); r += 1
    m.put(ws, r, 1, 'Blood cases a year at the Q3 rate (thousands)'); m.put(ws, r, 2, 11.5*4, 'm', '0000FF'); a = r; r += 1; m.put(ws, r, 1, 'Price now'); m.put(ws, r, 2, 2450, 'n0', '0000FF'); r += 1; m.put(ws, r, 1, 'Rate change, 5,250 against 3,649.48'); m.put(ws, r, 2, '=5250/3649.48-1', 'p'); r += 1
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

# ------ sale multiples and share count: rule of 26 December 2026, second version (shared/MODEL_GUIDE.md). Inputs: data/processed/multiple_inputs.json
OWN = {'Bear': 1.0, 'Base': 13, 'Bull': 18}      # my own multiples from named peers, a test only: bear times sales, base and bull times EBITDA before stock comp
FORM = 'MIN(12,1.55*EXP(2.4*(MIN(.6,MAX(-.2,{a}))+2*MIN(.6,MAX(-.2,{b})))/3+1.5*(MIN(.7,MAX(.2,{g}))-.2)+1.75*MIN(.3,MAX(0,{o}))))'; KR = 38; RAT = '*MAX(.5,MIN(2,$H$%d))^(1/3)' % (KR-1)      # shared/scripts/fair_multiple.py
LABS = [(x['name'], *[float(x[k]) for k in ('EV/sales', 'growth this year', 'growth next year', 'gross margin', 'operating margin')]) for x in csv.DictReader(open(P/'industry_peers.csv'))]      # twelve test makers, chosen before their ratios were looked up in this pass
PXR = {'Bear': (0.505, 0.529), 'Base': (1.741, 2.219), 'Bull': (3.698, 5.563)}                                # each case's own 2031 and 2036 price over today's; set by iteration
XS = {'Bear': 6.515, 'Base': 10.378, 'Bull': 12.0}                                                       # new shares sold in each of 2029, 2030 and 2031, millions; set by iteration to reach 1.20 times the shares issued today
STEP = {'Bear': (.26, .625, .826, .92, 1), 'Base': (.2, .39, .58, .76, 1), 'Bull': (.2, .43, .63, .83, 1)}      # how much of the move to the 2031 price is done by 2027 to 2031: the shape of the first model
def path(n): a, b = PXR[n]; return [1]+[round(a**f, 3) for f in STEP[n]]+[round(a*(b/a)**(i/5), 3) for i in range(1, 6)]
PXN = {'Bear': (0.283, 0.313, 0.346), 'Base': (0.914, 1.01, 1.116), 'Bull': (2.257, 2.494, 2.755)}      # price of the new shares in 2029, 2030 and 2031 over today's: the lower of the market path and the case's value today grown at 10.5% a year; set by iteration
def pxn(n): return [1., 1., 1., *PXN[n], *[1.]*5]
def buy(n, first, price): return [f-round(XS[n]*price*x, 1) if y in (3, 4, 5) else f for y, (f, x) in enumerate(zip(first, pxn(n)))]
def issue(m):
    """new shares fetch px_new, not the market path the engine uses for stock comp"""
    for n in CASES:
        ws = m.sheets[n]; r, q = m.R['sh'], m.R['px']
        for y in (3, 4, 5): c = L(m.col['fy', y]); x = ws[f'{c}{r}']; x.value = f"{x.value}-{c}{m.pos['buyback']}*(1/({m.G['price']}*{c}{m.pos['px_new']})-1/{c}{q})"
def mult_tab(m, ws):
    issue(m); sc = lambda n, k: f'{n}!$D${m.sr[k]}'
    m.title('MultipleCheck', 'Where the 2031 and 2036 sale multiples come from', 'Rule of 26 December 2026: one formula, fitted on 1,864 past prices, from growth of that year and the next, gross margin and operating margin, then adjusted by a third for what test makers sell at. The bear takes 0.8 of it. No cash flow of this model is in it.')
    R = lambda n, k, y: m.ref(n, k, 'fy', y); r = 4
    for y in (5, 10):
        m.head(ws, r, [f'Times sales, {2026+y}', *CASES, 'How']); g = lambda n, a: f"{R(n,'rev',a)}/{R(n,'rev',a-1)}-1"
        rows = [('Sales growth of the year', lambda n, c: g(n, y), 'p1', 'Model'), ('Sales growth of the next year', lambda n, c: g(n, min(10, y+1)), 'p1', 'Model' if y == 5 else 'The model stops here, so the same growth again'), ('Gross margin', lambda n, c: f"{R(n,'gp',y)}/{R(n,'rev',y)}", 'p1', 'Model. Labor and laboratory costs are in it'), ('Operating margin after stock comp', lambda n, c: f"{R(n,'ebit',y)}/{R(n,'rev',y)}", 'p1', 'Model'),
            ('The formula', lambda n, c: ('.8*' if n == 'Bear' else '')+FORM.format(a=f'{c}{r+1}', b=f'{c}{r+2}', g=f'{c}{r+3}', o=f'{c}{r+4}')+RAT, 'x', 'shared/scripts/fair_multiple.py, industry ratio included. Base and bull: the middle. Bear: 0.8 of it, since sales are above $100M a year'), ('Used', lambda n, c: f"{m.val(n, f'e{y}')}/{R(n,'rev',y)}", 'x', 'From the inputs')]
        if y == 5: rows += [('My own multiple, from peers (a test, not used)', lambda n, c: str(OWN[n]) if n == 'Bear' else f"{OWN[n]}*{R(n,'ebitda_adj',5)}/{R(n,'rev',5)}", 'x', 'Set before 26 December 2026. Bear: Myriad 0.8x, Castle 2.2x. Base: 13x EBITDA before stock comp, after Quest, Labcorp and NeoGenomics only, which are slow growers (2.43 times sales at the margin I had then). Bull: 18x, as Veracyte (4.71 then). Comps tab'), ('Shares in 2031 over shares issued today', lambda n, c: f"{R(n,'sh',5)}/286.784504", 'n2', 'Past companies 1.3, best fifth 1.2')]
        for i, (lab, f, fmt, w) in enumerate(rows): b = lab in ('The formula', 'Used'); m.put(ws, r+1+i, 1, lab, bold=b); [m.put(ws, r+1+i, 2+j, '='+f(n, 'BCD'[j]), fmt, bold=b) for j, n in enumerate(CASES)]; m.put(ws, r+1+i, 5, w)
        m.checks.append((f'MultipleCheck: the {2026+y} multiples are those of the formula in every case', '=AND('+','.join(f'ABS(MultipleCheck!{c}{r+5}-MultipleCheck!{c}{r+6})<0.03' for c in 'BCD')+')'))
        if y == 5: m.checks.append(('MultipleCheck: shares reach 1.20 times today in every case', '=AND('+','.join(f'ABS(MultipleCheck!{c}{r+8}-1.2)<0.005' for c in 'BCD')+')'))
        r += 3+len(rows)
    m.head(ws, r, ['The industry ratio: twelve test makers', 'EV / sales', 'Growth this year', 'Growth next year', 'Gross margin', 'Operating margin', 'The formula', 'Its multiple over the formula'])
    for i, (n, *v) in enumerate(LABS): k = r+1+i; m.put(ws, k, 1, n); m.put(ws, k, 2, v[0], 'x', '0000FF'); [m.put(ws, k, 3+j, a, 'p', '0000FF') for j, a in enumerate(v[1:])]; m.put(ws, k, 7, '='+FORM.format(a=f'C{k}', b=f'D{k}', g=f'E{k}', o=f'F{k}'), 'x'); m.put(ws, k, 8, f'=B{k}/G{k}', 'n2')
    k = r+1+len(LABS); m.put(ws, k, 1, 'Middle of the twelve', bold=True); m.put(ws, k, 8, f'=MEDIAN(H{r+1}:H{k-1})', 'n2', bold=True); assert k+1 == KR
    m.put(ws, KR, 1, 'What the formula is multiplied by: the ratio to the power one third', bold=True); m.put(ws, KR, 8, f'=MAX(.5,MIN(2,H{k}))^(1/3)', 'n2', bold=True)
    m.put(ws, KR+1, 1, 'This input is unsure. The ten the model named before give 1.12, the twelve 1.36, and medical laboratories of the past gave 0.76 (second reader). Statistics and forecast pages of stockanalysis.com, read 26 December 2026.')
    z = KR+3; m.head(ws, z, ['New shares: what they fetch', *CASES])
    for y in (3, 4, 5):
        for i, (lab, f) in enumerate((('share price path', lambda n: f"{m.ref(n,'px_index','fy',y)}*{m.G['price']}"), ('what the case says a share is worth', lambda n: f"{m.val(n,'val')}*(1+{sc(n,'wacc')})^(({n}!{L(m.col['fy',y])}$5-{m.G['valdate']})/365.25)"), ('price used', lambda n: f"{m.ref(n,'px_new','fy',y)}*{m.G['price']}"))): m.put(ws, z+1+3*(y-3)+i, 1, f'{2026+y}: {lab}'); [m.put(ws, z+1+3*(y-3)+i, 2+j, '='+f(n), 'px') for j, n in enumerate(CASES)]
    m.checks.append(('MultipleCheck: new shares fetch the lower of the market path and the worth in the case', '=AND('+','.join(f'ABS(MultipleCheck!{c}{z+3+3*i}/MIN(MultipleCheck!{c}{z+1+3*i},MultipleCheck!{c}{z+2+3*i})-1)<0.01' for c in 'BCD' for i in range(3))+')'))
    ws.column_dimensions['A'].width = 56; ws.column_dimensions['E'].width = 60
    for c in 'BCDFGH': ws.column_dimensions[c].width = 16

def config():
    H, src = history(); q = H['Q']['2026-09-30']; date, price = market.close('CAI'); est = {int(r['year']): r for r in csv.DictReader(l for l in open(RAWC/'fmp_estimates.csv') if not l.startswith('#'))}
    B = lambda be, ba, bu: {'Bear': be, 'Base': ba, 'Bull': bu}; ser = []
    def s(k, lab, u, f, v, why, source=JUDG, *seed): ser.append((k, lab, u, f, v, why, source, *seed))
    # ---- tests that choose treatment
    s('ts_n', 'Tissue cases (MI Profile)', 'k', 'm', B([51.4, 208, 213, 216, 217, 217, 217, 217, 217, 217, 217], [52.6, 227.5, 249, 268, 285, 301, 315, 328, 340, 350, 360], [53.8, 234, 263, 290.5, 316, 339.5, 361, 380, 397, 413, 428]),
      ['The data theft claim proves true and some hospitals leave. Tempus and Foundation take new accounts. Growth stops near 217', 'All cases together grow 21% in 2027: the finance chief called growth above the 20% of 2026 a fair assumption, Q4 is guided to 23%, and 55 sales staff joined since March. By my split tissue grew about 16% in Q3 26. After 2027 growth fades from 9% to 3% as the market fills: management says about 35% of it is served today', 'Total cases grow 25% in 2027. New sales staff pay off and Caris stops losing share'], CALL+'; '+S10Q, 170.3)
    s('ts_p', 'Tissue price per case, without older payments', '$', 'n0', B([4400, 4400, 4380, 4300, 3940, 3550, 3240, 3150, 3150, 3150, 3150], [4451, 4530, 4600, 4610, 4610, 4610, 4610, 4610, 4610, 4610, 4610], [4480, 4630, 4770, 4870, 4940, 5000, 5050, 5090, 5130, 5170, 5200]),
      ['Commercial payers push back, so the next Medicare reset (rates from 2030) brings 8,455 towards 5,000, still above the 4,500 paid for the next tissue test. Law caps cuts at 15% a year, so it takes four years. Medicare is 37% of sales and I let half the rest follow: 28% off the average by 2033. No cut before: the 2027 file shows private payers paid a median of 8,455', 'Q4 26 is set so that both tests give the 4,077 a case in the company guide (265 of revenue, 65,000 cases, no older payments). I add 1.8% and 1.5%, then hold it flat: some extra payment coverage, offset by rate pressure', 'Coverage widens to 264m people and more claims get paid'], 'PriceCheck tab; '+CALL+'; '+EXTEND, 3879)
    s('ts_c', 'Tissue cash cost per case', '$', 'n0', B([1150]*11, [1135]*11, [1135, 1126, 1108, 1090, 1071, 1053, 1035, 1022, 1008, 994, 981]),
      ['As base', 'Flat in dollars, which already needs savings that offset wage rises. The reported cost was 1,450 in Q3 26, up 10% in a year: about 4 points from more blood tests, 6 points like for like, most of it the deeper blood test that began in September. From Q3 24 to Q2 26 the like-for-like cost was flat. The guide for a 66% gross margin in Q4 means about 1,364 of cash cost a case for both tests. The split is mine: the laboratory figures of seven quarters fit tissue best at about half the cost of blood', 'Management expects cheaper sequencing from 2027 but gives no number. The bull gets the savings my base case had before: 7% by 2031'], 'data/processed/cost_and_peers.json; '+S10Q)
    s('bl_n', 'Blood cases for treatment choice (Caris Assure)', 'k', 'm', B([12.2, 54, 65, 73, 79, 84, 88, 91, 93, 95, 96], [12.4, 61, 81, 101, 120, 138, 155, 171, 185, 199, 211], [12.7, 64, 90.7, 120, 149.4, 177.9, 205.4, 230.3, 253.4, 274, 291.7]),
      ['Guardant and Tempus win the blood market. Guardant already runs about ten times the volume', 'Up about 50% in Q3 26 by my estimate; the company no longer says. Growth fades from 39% in 2027 to 6%. Year ten is under half of what Guardant does today', 'Broad genome test wins share after FDA approval; year ten is still below Guardant today'], CALL+'; '+FACT['peer_gh_tests']['source_url'], 29.0)
    s('bl_p', 'Blood price per case, without older payments', '$', 'n0', B([2450, 2750, 2780, 2700, 2600, 2500, 2450, 2450, 2450, 2450, 2450], [2490, 2900, 3050, 3110, 3110, 3110, 3110, 3110, 3110, 3110, 3110], [2510, 3050, 3350, 3500, 3600, 3650, 3680, 3700, 3700, 3700, 3700]),
      ['Medicare pays the new rate but commercial payers do not follow, and rivals cut prices', 'The 5,250 is the middle of what private payers already paid in early 2025, so it is a catch-up for Medicare (3,649 now) and not proof that they will pay 44% more. Medicare alone adds about 16%. Contracts priced as a share of the Medicare rate follow: I count 20% of sales, so 25% in all by 2029, then flat', 'Every payer follows (3,610 a case) and FDA approval helps a little more get paid'], RATE, 2500)
    s('bl_c', 'Blood cash cost per case', '$', 'n0', B([2370]*11, [2345]*11, [2345, 2244, 2142, 2053, 1965, 1889, 1813, 1749, 1699, 1648, 1610]),
      ['As base', 'Raised from 1,850. In the first half of 2026 the blood laboratory cost 19.0 more on about 7,000 more tests, or 2,700 for each; materials alone were 2,400. Flat: there are no savings in the record, and the finance chief chose more depth over lower cost', 'Cheaper sequencing: 19% off by 2031, as my base case had before'], 'data/processed/cost_and_peers.json; https://www.sec.gov/Archives/edgar/data/2019410/000201941026000055/0002019410-26-000055.txt; '+S10Q)
    s('older', 'Payments received for older tests', '$m', 'm', B([0, 10, 5]+[0]*8, [0, 30, 20, 12, 6]+[0]*6, [10, 45, 35, 25, 15, 8]+[0]*5),
      ['Accruals have caught up. An error in the other direction is possible: 2023 was negative', '141 in the last four quarters, 51 in the first nine months of 2026. Company guides to none in Q4 and I follow it. Natera still books 32 a quarter, so some should continue. Fades to zero by FY31', 'Collections keep beating accruals'], S10Q, 33.6)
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
    s('sm', 'Selling and marketing (cash)', '$m', 'm', B([58, 240, 235, 225, 205, 182, 166, 160, 159, 160, 162], [58, 255, 291, 323, 350, 374, 396, 418, 439, 459, 478], [59, 267, 323, 380, 442, 506, 570, 633, 698, 762, 825]),
      ['Management stops hiring in FY27 when accounts leave, cuts from FY28 and fits costs to the lower price by FY33', '59.9 in Q3 26 with 4.5 of stock comp. Field staff went from 270 to 325 this year', 'Success costs money: more staff and advertising'], S10Q)
    s('ga', 'General and administrative (cash)', '$m', 'm', B([58, 238, 232, 222, 207, 190, 175, 169, 168, 169, 171], [58, 252, 280, 307, 331, 353, 374, 394, 413, 431, 448], [58, 257, 292, 326, 362, 398, 434, 470, 506, 541, 575]), ['Legal and security costs keep it high, then cuts', '69.3 in Q3 26 with 9.7 of stock comp and an estimated 2.5 of depreciation. Billing staff grow with cases', 'Grows with a larger company'], S10Q)
    s('rd', 'Research and development (cash)', '$m', 'm', B([30, 130, 123, 113, 103, 93, 84, 79, 77, 77, 78], [30, 140, 170, 202, 234, 262, 288, 312, 334, 354, 372], [30, 148, 190, 242, 302, 367, 433, 498, 562, 624, 685]), ['Early detection work is stopped', '33.8 in Q3 26 with 3.6 of stock comp. Relapse and screening trials need more', 'Large screening trial paid from own cash'], S10Q)
    s('oneoff', 'Legal settlement and data breach costs', '$m', 'm', B([4, 45, 60]+[0]*8, [2, 12, 18]+[0]*8, [1, 5, 4]+[0]*8),
      ['105 in all: 60 to the Justice Department, twice the largest similar case I found, and 45 for the data theft. 23andMe settled for about 47 over 6.9m people. No reserve is booked, and treble damages could make it far larger', '30 in all: about 15 for each. Placeholder: neither can be estimated from public facts', 'Claims fall away'], DOJ+'; https://qz.com/23andme-data-breach-settlement-approved-070826 (search excerpt)')
    s('sbc_pct', 'Stock compensation as % of revenue', '%', 'p', B([0.068, 0.066, 0.062, 0.057, 0.052, 0.048, 0.045, 0.043, 0.042, 0.042, 0.042], [0.067, 0.067, 0.065, 0.063, 0.061, 0.06, 0.059, 0.058, 0.057, 0.056, 0.055], [0.066, 0.065, 0.063, 0.061, 0.059, 0.057, 0.056, 0.055, 0.054, 0.053, 0.052]), ['Shares are worth less and staff leave. Myriad, which stopped growing, pays 4% to 6%', '6.7% in Q3 26, 7.5% in the first nine months, 8.6% in FY25 with the listing. It falls slowly with size, as at Exact Sciences: 9.9% at 2.1B of sales in 2022, 7.8% at 2.8B, 6.7% at 3.2B in 2025. Illumina has paid about 6% at 3B to 4B. No fast-growing test maker I checked is below 5.5%', 'Larger than Exact, so a little lower by year ten'], S10Q+'; SEC XBRL, 10-K filings of Exact Sciences, Illumina and Myriad')
    # ---- capital
    s('capex_core_p', 'Capex as % of revenue', '%', 'p', B([.036, .035, .028, .022, .020, .020, .020, .020, .020, .020, .020], [.036, .045, .042, .038, .036, .034, .033, .032, .032, .031, .031], [.036, .050, .048, .044, .042, .040, .038, .037, .036, .035, .035]), 'About 60 planned for 2026 after 49.9 in nine months. A growing test maker needs more labs and sequencers', CALL)
    s('dep_core_r', 'Depreciation rate', '%', 'p', [.25]*11, '6.6 in Q3 26 on about 102 of net plant is 26% a year', S10Q)
    s('amort_d', 'Amortization of intangibles', '$m a year', 'm', [0]*11, 'No intangibles on the balance sheet', S10Q)
    s('cash_yield', 'Interest earned on cash', '%', 'p', [.035, .036, .035, .034, .033, .033, .033, .033, .033, .033, .033], '6.3 in Q3 26 on about 780 is 3.2% a year; three-month Treasury 4.46%', S10Q+'; shared/data/raw/ust_curve.csv')
    s('px_index', 'Share price path used when shares are issued (multiple of today)', 'x', 'n2', B(path('Bear'), path('Base'), path('Bull')), 'Sets how many shares stock comp costs Ends at each case\'s own year-5 and year-10 prices', JUDG)
    for k, lab, v, why in [('ar', 'Receivables', [.13, .135, .135, .135, .135, .135, .135, .135, .135, .135, .135], '12.7% at Q3 26 with older payments in revenue; 13.8% at end 2025'), ('oca', 'Other current assets', [.027]*11, '2.7% at Q3 26'),
                           ('ap', 'Payables and accrued', [.130, .125, .125, .125, .125, .125, .125, .125, .125, .125, .125], '13.4% at Q3 26, 12.6% at end 2025'), ('cl', 'Contract liabilities', [.017, .015, .014, .013, .012, .012, .012, .012, .012, .012, .012], '1.8% at Q3 26'), ('ocl', 'Other current liabilities', [0]*11, 'None: all accrued items are in payables')]:
        s(k+'_pct', lab+' as % of revenue', '%', 'p', v, why, S10Q)
    s('inv_pct', 'Supplies as % of revenue', '%', 'p', B([.132, .125, .115, .105, .10, .10, .10, .10, .10, .10, .10], [.130, .115, .100, .092, .088, .085, .085, .085, .085, .085, .085], [.130, .115, .100, .090, .085, .080, .080, .080, .080, .080, .080]), 'Supplies more than doubled this year, from 64 to 138 (13% of revenue against 8%). Company says no build at year end; I let the ratio fall back slowly', CALL)
    s('repay_tl', 'Repayment: term loan', '$m', 'm', [0]*5+[393.267]+[0]*5, 'Repaid from cash when due, 1 April 2031, in every case. Interest only until then', S10Q)
    s('rate_tl', 'Interest rate: term loan', '%', 'p', B([.093, .092, .092, .092, .092, .092]+[.092]*5, [.093, .092, .090, .088, .088, .088]+[.088]*5, [.093, .092, .090, .088, .088, .088]+[.088]*5), 'Term rate plus 5.00%, now 8.7%; 9.2% to 9.4% on book value including fee amortization', S10Q)
    s('px_new', 'Price of the new shares (multiple of today)', 'x', 'n2', {n: pxn(n) for n in CASES}, 'Used in 2029 to 2031 only. The lower of the share price path and what the case says a share is worth then: its value today grown at 10.5% a year. So a sale of shares creates no value. Checked on the MultipleCheck tab', 'shared/MODEL_GUIDE.md, 26 December 2026')
    s('buyback', 'Buybacks (minus = new shares sold)', '$m', 'm', B(buy('Bear', [10]+[0]*10, price), buy('Base', [10, 30, 30]+[0]*8, price), buy('Bull', [10, 30, 30]+[0]*8, price)), 'About 10 in Q3 26; 72 left on the 100 programme. In 2029 to 2031 every case sells new shares at the lower of the market price and what the case says they are worth, enough for 1.20 times today\'s shares in 2031. No case needs the money. But past companies grew their count 1.3 times in five years, the best fifth 1.2, and Caris itself about 1.23 times from 2022 to 2026 with preferred shares converted. The cash stays in the company', S10Q+'; data/processed/multiple_inputs.json')

    c = lambda k, lab, u, f, v, why, so=JUDG: (k, lab, u, f, v, why, so)
    scal = [c('prob', 'Probability', '%', 'p', [.30, .50, .20], 'My rough odds by 2032: tissue price cut hard 20% (private payers paid a median of 8,455 in early 2025, so the Medicare rate holds until rates reset in 2030), blood price rise fails 10% (a formula sets it, so failure is unlikely), confirmed theft that costs customers 20%, large settlement 15%, and plain failure with no shock 15%. I put each shock, alone and together, through the base case (odds.py). All states together are worth 12.55 a share. The three cases give the same value with a bear weight of 29%, rounded to 30%. This method set the odds before 26 December 2026 too, with the same result. Bull 20%: it needs about 16% growth a year for ten years. Of 119 US companies this size that had just grown 25% or more a year, 9 did that (16% of those still filing). That is close to generous'),
        c('wacc', 'Discount rate', '%', 'p', .105, '10-year Treasury 5.03% plus about 5.5 points: one main product line, payer risk, a founder with pledged shares. Same in every case: risk sits in the scenarios', 'US Treasury 2026-12-23'),
        c('tg', 'Terminal growth', '%', 'p', [.02, .03, .035], 'Nominal economy-like growth'),
        c('tm', 'Terminal operating margin (after stock comp)', '%', 'p', [0.04, 0.066, 0.171], 'Bear and bull keep their own final-year margin (bear: no less than 4%, or management would close tests that lose money); base adds one point, because trials and hiring shrink when growth does. Quest and Labcorp earn 16% to 20% before depreciation. Exact Sciences still lost money at 3.2B of sales. Base needs Caris to beat every cancer test maker so far; bull needs much more', 'StockAnalysis, see Comps; SEC XBRL for Exact Sciences'),
        c('ronic', 'Return on new capital after year 10', '%', 'p', [.105, .25, .30], 'Little plant is needed, but new tests need trials and those are in costs'),
        c('tax_rate', 'Tax rate', '%', 'p', .25, 'Federal 21% plus about 4 points of state tax'), c('min_tax', 'Minimum annual cash tax (state)', '$m', 'm', 3, '1.6 in Q3 26', S10Q),
        c('nol0', 'Tax losses available at start', '$m', 'm', [600, 1300, 1300], 'Federal losses 1.3B at end 2025 (state 1.0B). Losses after 2017 can offset only 80% of income. The company checked for ownership changes only up to end 2024, before the June 2025 listing. A forced sale of the founder\'s shares could cap their use, so the bear case has less', S10K),
        c('dep_cogs', 'Share of depreciation in cost of revenue', '%', 'p', .55, 'Not disclosed'), c('dep_rnd', 'Share of depreciation in R&D', '%', 'p', .08, 'Not disclosed'), c('am_cogs', 'Share of amortization in cost of revenue', '%', 'p', 1, 'No amortization'),
        c('sbc_cogs', 'Share of stock comp in cost of revenue', '%', 'p', .036, 'Q3 26: 0.7 of 18.5', S10Q), c('sbc_rnd', 'Share of stock comp in R&D', '%', 'p', .195, 'Q3 26: 3.6 of 18.5', S10Q),
        c('min_cash', 'Minimum cash before the model issues shares', '$m', 'm', 150, 'Loan requires 50; I keep about a quarter of cash costs', S10Q),
        c('other_claims', 'Other claims and assets', '$m', 'm', -6.7, 'Loan principal is 400 against 393.3 in the books. Leases left out because rent is in costs. Legal and breach costs are in the forecast', S10Q),
        c('exit_metric', 'Exit multiple basis (1 = EBITDA before stock comp, 2 = sales)', '#', 'i', [2, 1, 1], 'Bear earns too little for an EBITDA multiple to mean much'),
        c('exit_eb5', 'Year-5 EV / EBITDA', 'x', 'x', [6, 31.3, 26.45], 'Rule of 26 December 2026 (MultipleCheck tab): one formula from past prices, adjusted by a third for the prices of twelve test makers, gives 4.16 (base) and 6.17 times sales (bull). I turn that into EBITDA before stock comp with the margin of the case. It is a high multiple of a thin profit: past buyers paid for growth and gross margin. My own multiples from peers were 13x and 18x, or 2.4x and 4.7x sales: base after Quest and Labcorp (15x to 16x after stock comp, 2.6x to 3.0x sales) and NeoGenomics (3.4x sales), bull after Veracyte (23x, 4.3x sales). They are now only a test', 'data/processed/multiple_inputs.json; shared/scripts/fair_multiple.py'),
        c('exit_s5', 'Year-5 EV / sales (bear only)', 'x', 'x', [1.98, 3, 6], 'Rule of 26 December 2026: 0.8 of the formula, industry ratio included, at the falling sales and thin margin of the bear. Myriad, whose sales stalled, trades at 0.8x, Castle at 2.2x', 'data/processed/multiple_inputs.json'), c('exit_eb10', 'Year-10 EV / EBITDA', 'x', 'x', [6, 27.55, 22.46], 'The same formula with growth and margins of 2036. It moves only the ten-year return', 'data/processed/multiple_inputs.json'), c('exit_s10', 'Year-10 EV / sales (bear only)', 'x', 'x', [2.07, 2.5, 4], '0.8 of the formula with growth and margins of 2036', 'data/processed/multiple_inputs.json'),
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
    why_eb = 'Analyst EBITDA appears to be after stock comp, so I compare on that basis. I let costs grow with the sales staff added this year, stock pay falls slowly and cost per test does not fall. '
    return dict(ticker='CAI', name='Caris Life Sciences', cur='USD', gaap='US GAAP', ppy=4, stub=1, last_actual='2026-09-30', price=round(price, 2), price_date=date, price_src='StockAnalysis daily history, shared/data/raw/px_CAI.json', fy_label=lambda d: f'FY{d:%y}',
        segments=[('tissue', 'Tissue tests'), ('blood', 'Blood tests for treatment choice'), ('older', 'Payments for older tests'), ('pharma', 'Pharma services and data'), ('new', 'New blood tests (relapse, screening)')], hist=H, sources=src,
        inputs_note='Cases and tests in thousands. The FY26 column holds only the fourth quarter.', ppe_classes=[('core', 'Labs, equipment and software', 'declining')], debt=[('tl', 'Term loan (April 2031)')],
        globals=[('open_ppe_core', 'Opening PP&E', '$m', q['ppe'], 'm', 'Balance sheet 30 Sep 2026', S10Q), ('open_debt_tl', 'Opening debt: term loan and small leases', '$m', q['debt'], 'm', 'Balance sheet 30 Sep 2026 (principal 400)', S10Q)],
        scalars=scal, series=ser, qinputs=qin, driver_rows=rows, costs=costs,
        shares=dict(basic=[('Common shares, 2 Nov 2026 (cover page)', 286.784504, '2026-11-02', S10Q)], options=[('Vested options', 13.042687, 9.72, S10Q), ('Unvested options: strike 17.86 plus 8.52 of cost not yet booked', round(16.257198-13.042687, 6), round((16.257198*11.33-13.042687*9.72+27.4)/(16.257198-13.042687), 2), S10Q), ('Stock units (RSU, PSU): 124.8 of cost not yet booked', 8.072913, round(124.8/8.072913, 2), S10Q)],
            notes=['Stock comp still to be booked on existing awards (152.2) is already in the forecast as a cost. Counting those awards in full as well would charge owners twice, so it is treated like an exercise price. This is the accounting (GAAP) method.',
                   'Counting every award in full gives 300.4m shares and a market value about 3% higher. GAAP diluted shares were 295.1m in Q3 at a higher share price.', 'The founder controls 43.9% (125.0m shares by the proxy count) and has pledged 25.0m of them for personal loans.']),
        case_story={'Bear': 'The November data theft claim proves true and some hospitals leave. Payers cut the 8,455 tissue rate towards 5,000 at the next Medicare reset in 2030, and the Justice Department case costs 60. Lenders sell the founder\'s pledged shares into a falling price, which limits the use of tax losses. Management cuts costs from 2028, drops early detection and stays just profitable.',
            'Base': 'Management delivers on time in its core business: the Q4 guide is met, Medicare pays 5,250 for blood from January, cases grow 21% in 2027 and fade to 4% by 2036, and price holds at the guided level. Relapse and screening tests reach the market but stay small. Cost per test does not fall, and dearer blood tests hold the margin down.',
            'Bull': 'Cases grow about 25% in 2027. All payers follow the higher blood rate. The relapse test wins customers, screening is paid for from about 2030, and drug firms buy the data. Sales reach about 4.7B in 2036.'},
        val_note='DCF and year-5 exit weighted equally. The DCF treats stock comp as a cash cost. The exit multiple applies to EBITDA before stock comp. The multiples come from one formula fitted on past prices (MultipleCheck tab).', verdict='Start buying', extra_tabs={'Bridge': bridge, 'PriceCheck': pricecheck, 'SumOfParts': sotp, 'MultipleCheck': mult_tab},
        frontier=dict(title='one blood draw that finds cancer early', story='By 2036 one yearly blood draw finds cancer early for tens of millions of people. Caris runs 10 million of those tests, chooses and tracks treatment for the people who have cancer, and sells the data behind new cancer drugs.',
            rev=11600, rev_why='Screening 5.1B: 10m tests at 509, the Medicare rate the law points to. The US has 110m people aged 50 to 79 (Census 2024); if 30% are tested each year that is 33m, and Caris would need 30% of them. Treatment choice 3.9B: 500,000 tissue cases at 4,600 and 450,000 blood cases at 3,500. Relapse tracking 1.3B: 1.2m tests at 1,090. Drug data 1.3B: three times what Tempus sells today. '+CENSUS,
            margin=.24, margin_why='Judgment. A few points above my bull case, because sales are more than twice as large. Exact Sciences, the largest cancer screening company, sold 3.2B in 2025 and still had an operating loss', mult=22, mult_why='Judgment: about 29x after-tax profit for a business still growing 15% or more. Illumina trades at 32x EBITDA', shares=405, shares_why='Base case has about 365m in FY36. A large screening trial and sales force need more money, so I add about 11%',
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
            ('Total revenue', 'FY27', None, None, e(2027), '{rev@fy1}', 'm', 'A little above, because analysts leave out most older payments. I have 288,500 cases (+21%) and 30 of payments for older tests', FM), ('Total revenue', 'FY28', None, None, e(2028), '{rev@fy2}', 'm', 'A little above on more cases', FM), ('Total revenue', 'FY29', None, None, e(2029), '{rev@fy3}', 'm', 'In line', FM), ('Total revenue', 'FY30', None, None, e(2030), '{rev@fy4}', 'm', 'Relapse and screening tests stay small in my base case. Six analysts go this far', FM),
            ('EBITDA after stock comp', 'FY27', None, None, e(2027, 'ebitda_avg'), '{ebitda@fy1}', 'm', why_eb, FM), ('EBITDA after stock comp', 'FY28', None, None, e(2028, 'ebitda_avg'), '{ebitda@fy2}', 'm', why_eb, FM), ('EBITDA after stock comp', 'FY30', None, None, e(2030, 'ebitda_avg'), '{ebitda@fy4}', 'm', why_eb+'Analyst EBITDA hardly grows from 2029 to 2030; the series is thin', FM), ('Earnings per share', 'FY27', None, None, e(2027, 'eps_avg'), '{eps@fy1}', 'n2', 'Above, on slightly lower EBITDA: I charge almost no tax while past losses last, and count 30 of older payments', FM)],
        unit_econ=[('Average price per case ($)', 'n0', '{p_all}'), ('Tissue cash gross margin', 'p', '1-{ts_cp}'), ('Blood cash gross margin', 'p', '1-{bl_cp}'), ('Blood share of cases', 'p', '{bl_sh}'), ('New blood tests: revenue less cost', 'm', '{rev_new_d}-{new_c}'), ('EBITDA margin after stock comp', 'p', '{ebitda}/{rev}')],
        hist_kpis=[('k_n', 'Cases, tissue and blood (thousands)', 'm'), ('k_b', 'Blood cases (thousands)', 'm'), ('k_old', 'Payments for older tests (quarters: before the quarter; years: before the year)', 'm'), ('k_p', 'Price per case without older payments ($)', 'n0'), ('k_pr', 'Price per case as reported ($)', 'n0'), ('k_c', 'Cost of test revenue per case ($)', 'n0'), ('k_ae', 'Adjusted EBITDA as reported', 'm')],
        summary_notes=['Older payments: quarters count money for tests done before that quarter; years count money for tests done before that year. The two do not add up (FY25: about 144 by quarter, 33.6 by year).', 'The tissue and blood split of history uses price per case given on calls; Q2 and Q3 2026 blood prices are my estimates. No full balance sheet was filed for September 2024 and March 2025, before the listing.'])
