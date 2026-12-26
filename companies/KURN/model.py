"""Kuros Biosciences (SIX: KURN) model configuration. The share trades in Swiss francs, the accounts are in US dollars.
All sales and costs are entered in US$ and turned into francs once, at FX (US$ per franc, ECB). Reasons for every input: data/spot_check.md."""
import csv, json, os, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'shared/scripts'))
from modelkit import Row, CASES, L
import market
HERE = Path(__file__).parent; P = HERE/'data/processed'; RAWC = HERE/'data/raw'
FX = round(market.usd('CHF'), 6)*float(os.environ.get('KURN_FX', 1))      # the one and only conversion rate; the variable is for a test run only
FACT = {r['id']: r for r in csv.DictReader(open(P/'facts.csv'))}
JUDG = 'Judgment'
FR = 'https://cdn.financialreports.eu/financialreports/media/filings/916/'
H126, AR25, Q3R, AUG, JUN, TAUG, TJUN = ('Kuros H1 2026 report', 'Kuros annual report 2025', 'Kuros Q3 2026 release, 15 Oct 2026', 'Kuros H1 2026 slides, Aug 2026', 'Kuros investor day slides, June 2026 (market data: iData, quoted by Kuros)', 'Kuros call, Aug 2026 (machine transcript)', 'Kuros investor day, June 2026 (machine transcript)')
SIXN = 'SIX reference data, NumberInIssue: https://www.six-group.com/fqs/ref.json?select=ShortName,ISIN,NumberInIssue&where=ValorSymbol=KURN'
COMPS = 'StockAnalysis, 25 Dec 2026, data/raw/comps_stockanalysis_2026-12-25.csv'
HFMA = 'HFMA summary of the FY2027 hospital payment rule'
CAHILL = 'Cahill and others, JAMA 2009;302(1):58-66 (abstract): 24.89% of US fusions in 2006'
# half-year facts read from the company's chart (accounts, within 2%) or its accounts
ACC = {'2024-06-30': 246, '2024-12-31': 315, '2025-06-30': 430, '2025-12-31': 583, '2026-06-30': 692}
USE = {'2024-06-30': .06, '2024-12-31': .08, '2025-06-30': .11, '2025-12-31': .14, '2026-06-30': .16}
COM = {'2024-06-30': .399, '2024-12-31': .409, '2025-06-30': .398, '2025-12-31': .415, '2026-06-30': .424}
FA = {'2024-06-30': .02, '2024-12-31': .03, '2025-06-30': .045, '2025-12-31': .06, '2026-06-30': .07}   # foot, ankle and trauma share of US sales: MY ESTIMATE
MDT = .15                                                                  # Medtronic share of US spine: MY ESTIMATE

USD = {r['period'] for r in csv.DictReader(open(P/'accounts.csv')) if r['value_usd']}
def accounts():
    D = {}
    for r in csv.DictReader(open(P/'accounts.csv')):
        v = r['value_usd'] or r['value_chf']
        if v in (None, '') or (r['period'] in USD and not r['value_usd']): continue      # periods later restated in US$: leave the franc version out
        k = (r['period'], r['line']); rank = 1 if 'restated' in r['basis'] else 0
        if k not in D or rank > D[k][1]: D[k] = (float(v)/1e6, rank, r['source_url'], r['page'], 'US$' if r['value_usd'] else 'CHF', r['period_end'])
    return D
DATA = accounts()

HALF = {'2024-06-30': ('H1 2024', None), '2024-12-31': ('FY2024', 'H1 2024'), '2025-06-30': ('H1 2025', None), '2025-12-31': ('FY2025', 'H1 2025'), '2026-06-30': ('H1 2026', None)}
YEAR = {'2023-12-31': 'FY2023', '2024-12-31': 'FY2024', '2025-12-31': 'FY2025'}
SHW = {'FY2023': 36.4, 'FY2024': 37.4, 'FY2025': 41.387256, 'H1 2024': 37.2, 'H1 2025': 38.7, 'H1 2026': 41.6}   # diluted average; only FY2025 is as reported, the others are my estimates from share counts and serve display only
SBC = {'FY2023': .917, 'H1 2024': 3.282, 'FY2024': 5.779, 'H1 2025': 2.114, 'FY2025': 4.204, 'H1 2026': 2.055}
DA = {'FY2023': 2.752, 'H1 2024': 1.432, 'FY2024': 2.971, 'H1 2025': 1.547, 'FY2025': 3.372, 'H1 2026': 2.237}
def raw(p):
    """one reported period in the money it was reported in"""
    def g(sec, *starts):
        for st in starts:
            for (q, l), x in DATA.items():
                if q == p and l.lower().startswith(sec+': '+st): return x[0]
        return 0.0
    I = lambda *n: g('income', *n); B = lambda *n: g('balance', *n); C = lambda *n: g('cash', *n); S = lambda *n: g('sales by place', *n)
    o = dict(rev=I('revenue'), cogs=-I('cost of goods'), rnd=-I('research'), sga=-I('general')-I('sales and marketing'), other_opex=-I('other'), int_exp=-I('finance expense'), tax=-I('income taxes'), da=DA[p], sbc=SBC[p], ebit_rep=I('operating'), ni_rep=I('net profit/ (loss) for', 'net loss for', 'net loss'))
    o['int_inc'] = I('finance income')+I('profit/ (loss) from discontinued', 'profit from discontinued', 'loss from discontinued'); o['disc'] = I('profit/ (loss) from discontinued', 'profit from discontinued', 'loss from discontinued')
    o.update(cfo=C('net cash (used in)/ from operating', 'net cash from/ (used in) operating', 'net cash used in operating'), capex=-C('purchase of plant')-C('purchase of intangible'), acq=0.0, cfi_oth=0.0, equity_iss=C('proceeds from exercise')+C('proceeds from treasury'), fx=C('net effect'), dcash_rep=C('net change')+C('net effect'))
    o['cff_oth'] = C('net cash from financing', 'net cash from/ (used in) financing')-o['equity_iss']
    us, eu, ot = S('united states'), S('european'), S('other')
    if not us:
        for (q, l), x in DATA.items():
            if q == p and l.startswith('sales by place') and l.endswith('United States of America'): us = x[0]
            if q == p and l.startswith('sales by place') and l.endswith('European Union'): eu = x[0]
            if q == p and l.startswith('sales by place') and l.endswith('Other'): ot = x[0]
    if not us: us = o['rev']*82.098/85.159; eu = o['rev']-us; ot = 0.0      # H1 2024 was never split by place in US$: the share of the full year is used
    o['us'], o['intl'] = us, eu+ot
    if B('total assets'):
        o.update(cash=B('cash'), ar=B('trade receivables')+B('other receivables'), inv=B('inventories'), oca=B('prepayments'), ppe=B('property')+B('right-of-use'), intang=B('intangible'), goodwill=B('goodwill'), onca=B('deferred tax assets')+B('defined benefit'),
                 assets_rep=B('total assets'), ap=B('trade and other payables')+B('accrued'), cl=0.0, debt=B('non-current lease')+B('current lease'), equity=B('total shareholders\u2019 equity', "total shareholders' equity"), oncl=B('pension')+B('deferred tax liabilities')+B('financial liabilities from coll'))
        o['ocl'] = B('total current liabilities')-o['ap']-B('current lease')
    return o
FLOWS = ['rev', 'cogs', 'rnd', 'sga', 'other_opex', 'int_exp', 'int_inc', 'disc', 'tax', 'da', 'sbc', 'ebit_rep', 'ni_rep', 'cfo', 'capex', 'acq', 'cfi_oth', 'equity_iss', 'cff_oth', 'fx', 'dcash_rep', 'us', 'intl']
def segs(o, fa):
    f = o['us']*fa; sp = o['us']-f; o['seg_fat'] = f; o['seg_mdt'] = sp*MDT; o['seg_own'] = sp*(1-MDT); o['seg_cem'] = 0.0; o['seg_int'] = o['rev']-o['us']; return o
def history():
    """returns the half years and years in US$ (2023 in francs, as reported) and the same turned into francs"""
    U = {'A': {}, 'Q': {}}
    for e, (p, less) in HALF.items():
        o = raw(p); o['shares_wtd'] = SHW[p]
        if less:
            b = raw(less)
            for k in FLOWS: o[k] -= b[k]
            o['shares_wtd'] = 2*SHW[p]-SHW[less]
        U['Q'][e] = segs(o, FA[e]); prev = {'2024-06-30': None, '2024-12-31': '2024-06-30', '2025-06-30': '2024-12-31', '2025-12-31': '2025-06-30', '2026-06-30': '2025-12-31'}[e]
        o['k_acc'] = ACC[e]; o['k_use'] = USE[e]; o['k_com'] = COM[e]; o['k_us'] = o['us']; o['k_spa'] = o['us']/((ACC[e]+ACC[prev])/2)*1000 if prev else None
    for e, p in YEAR.items():
        o = raw(p); o['shares_wtd'] = SHW[p]; o['k_us'] = o['us']
        if p == 'FY2023': U['A'][e] = segs(o, .01)
        else:
            h = [U['Q'][e[:4]+'-06-30'], U['Q'][e]]; f = sum(x['seg_fat'] for x in h)/o['us']; U['A'][e] = segs(o, f); o['k_acc'] = ACC[e]
    KEEP = {'shares_wtd', 'k_acc', 'k_use', 'k_com', 'k_us', 'k_spa'}
    H = {fr: {e: {k: (v if k in KEEP or v is None or (fr == 'A' and e == '2023-12-31') else v/FX) for k, v in o.items()} for e, o in X.items()} for fr, X in U.items()}
    src = [(l.split(': ', 1)[-1], l.split(':')[0], p, x[0], f'page {x[3]}, {x[4]} millions', 'accounts.csv', x[2], x[5]) for (p, l), x in DATA.items() if p in list(HALF[e][0] for e in HALF)+['FY2023']]
    src += [(r['description'], '', r['period_or_asof'], r['value']+' '+r['unit'], r['id'], r['type'], r['source_url'], '2026-12-25') for r in FACT.values()]
    return U, H, src

# ------------------------------------------------------------------ helpers for extra tabs
def sc(m, n, k): return f'{n}!$D${m.sr[k]}'
def widths(ws, a, rest, last=None):
    ws.column_dimensions['A'].width = a
    for j in range(2, 16): ws.column_dimensions[L(j)].width = rest
    if last: ws.column_dimensions[last[0]].width = last[1]
def notes(m, ws, r, ts):
    for i, t in enumerate(ts): m.put(ws, r+i, 1, t, italic=True)
LATE = []
def late(f): return lambda m, ws: LATE.append((f, ws))      # tabs that need Valuation or BuyZone first
def first(f):
    def g(m, ws):
        m.X = {}; LATE.clear(); zone = m.buyzone
        def after():
            zone()
            if not os.environ.get('KURN_ONE'): by_strike(m)
            for fn, w in LATE: fn(m, w)
            for n in CASES:
                for k in m.c['xkeys']:
                    if k in m.X: m.put(m.sheets[n], m.pos['z_'+k], m.col['fy', 0], '='+m.X[k], 'n2')
        m.buyzone = after; f(m, ws)
    return g
WK = 'now q4 y27 acc spa mdt mdt28 fade32 noadd fa0 fa2 com tar cog lev int cem ntap recall recall10 trial trial15 prem_ px bridge r11 r9 m_lo m_hi own bear5 prev shold nocash dcfo nosale o_raw o_one o_all o_mid o_rev o_cons d_com d_own d_bear d_mdt u_com u_hosp idea gd_hi gd_lo snow s_hi s_lo wide norat'.split()
XKEYS = ['own5_bear', 'own5_base', 'own5_bull', 'x5_bear', 'x5_base', 'x5_bull', 'eb5_base', 'eb5_bull', 'kind', 'fac', 'p29_bear', 'p29_base', 'p29_bull', 'g5_bear', 'g5_base', 'g5_bull', 'add_base', 'add_bull', 'or_abe', 'or_aba', 'or_abu', 'or_obe', 'or_oba', 'or_obu', 'or_vbe', 'or_vba', 'or_vbu', 'sh31_bear', 'sh31_base', 'sh31_bull', 'sh36_bear', 'sh36_base', 'sh36_bull', 'ppt', 'expo', 'exposh', 'claims', 'idea_px', 'idea_pv', 'idea_x', 'idea_rev', 'dealmed', 'deal_hi', 'deal_mid', 'evs_now', 'mkt', 'mm', 'mm31', 'mm31u', 'mm36u', 'adjm_h1', 'truem_h1']+[f'w_{k}_{a}' for k in WK for a in ('be', 'ba', 'bu', 'w', 'lo', 'hi')]

def drivers_tab(m, ws):
    U = m.c['usd_hist']; m.title('SalesDrivers', 'How sales were built, half by half, in US$', 'Accounts are read from a company chart, within about 2%. Rows marked "estimate" are mine: Kuros does not publish them.')
    es = list(HALF); m.head(ws, 4, ['US$ millions unless shown', *[HALF[e][0].replace('FY', 'H2 ') for e in es], 'Source'])
    rows = [('US hospital accounts, end of period', lambda e: ACC[e], 'n0', AUG+', p5'), ('Accounts added', None, 'n0', 'Follows'), ('US sales', lambda e: U['Q'][e]['us'], 'm', H126+' and earlier reports. 2024 was split by place only for the full year; I use the same share for both halves'), ('US sales per average account, US$000 a half', None, 'm', 'Follows'), ('Change on a year earlier', None, 'p', 'Follows'),
            ('Spine surgeons who use it, % of 7,498', lambda e: USE[e], 'p', AUG+', p5'), ('Commissions, % of sales', lambda e: COM[e], 'p1', 'data/research.md, from cost notes and '+AUG), ('Foot, ankle and trauma, % of US sales (estimate)', lambda e: FA[e], 'p', 'My estimate: 291 active surgeons in June 2026 at about US$44,000 a year'), ('Outside the US', lambda e: U['Q'][e]['intl'], 'm', 'Sales by place')]
    for i, (lab, f, fmt, src) in enumerate(rows):
        r = 5+i; m.put(ws, r, 1, lab); m.put(ws, r, 7, src)
        for j, e in enumerate(es):
            if f: m.put(ws, r, 2+j, f(e), fmt, '0000FF')
            elif i == 1 and j: m.put(ws, r, 2+j, f'={L(2+j)}5-{L(1+j)}5', fmt)
            elif i == 3 and j: m.put(ws, r, 2+j, f'={L(2+j)}7/AVERAGE({L(1+j)}5,{L(2+j)}5)*1000', fmt, bold=True)
            elif i == 4 and j > 2: m.put(ws, r, 2+j, f'={L(2+j)}8/{L(j)}8-1', fmt)
    m.put(ws, 14, 1, 'US sales per account open at the start of the half, US$000'); m.put(ws, 14, 7, 'Follows. The fall in H1 2026 came with fewer new accounts, so older accounts probably buy less too'); [m.put(ws, 14, 2+j, f'={L(2+j)}7/{L(1+j)}5*1000', 'm') for j in range(1, 5)]
    m.head(ws, 16, ['Quarterly sales, US$ millions', 'Q1', 'Q2', 'Q3', 'Q4', 'Q3 on Q2', 'Q4 on Q3'])
    for i, (y, v) in enumerate((('2024', (15.8, 19.9, 21.5, 28.0)), ('2025', (28.8, 34.7, 37.6, 44.9)), ('2026', (43.4, 48.95, 49.4, None)))):
        r = 17+i; m.put(ws, r, 1, y); [m.put(ws, r, 2+j, x, 'm', '0000FF') for j, x in enumerate(v) if x]; m.put(ws, r, 6, f'=D{r}/C{r}-1', 'p'); m.put(ws, r, 7, f'=E{r}/D{r}-1' if v[3] else None, 'p')
    m.head(ws, 21, ['Fourth quarter 2026 in my cases, US$ millions', *CASES, 'Guidance low', 'Guidance high'])
    m.put(ws, 22, 1, 'Q4 sales'); m.put(ws, 23, 1, 'Q4 on Q3'); m.put(ws, 24, 1, 'Year 2026'); m.put(ws, 25, 1, 'Year on 2025')
    for j, n in enumerate(CASES): c = L(2+j); m.put(ws, 22, 2+j, f"={m.ref(n,'rev','fq',0)}*{sc(m,n,'usd')}-49.4", 'm', bold=True); m.put(ws, 24, 2+j, f'=92.354+49.4+{c}22', 'm'); m.put(ws, 23, 2+j, f'={c}22/49.4-1', 'p'); m.put(ws, 25, 2+j, f'={c}24/146.058-1', 'p')
    for c, v in (('E', .36), ('F', .40)): m.put(ws, 25, 'ABCDEF'.index(c)+1, v, 'p', '0000FF'); m.put(ws, 24, 'ABCDEF'.index(c)+1, f'=146.058*(1+{c}25)', 'm'); m.put(ws, 22, 'ABCDEF'.index(c)+1, f'={c}24-92.354-49.4', 'm'); m.put(ws, 23, 'ABCDEF'.index(c)+1, f'={c}22/49.4-1', 'p')
    notes(m, ws, 27, ['Q3 2026 is nine-month sales (141.8) less the first half (92.354), so it carries rounding of about 0.05.', 'Sales fell short of the usual summer step: Q3 rose 8% on Q2 in both earlier years and 1% in 2026.']); widths(ws, 54, 13, ('G', 60))

def ceiling(m, ws):
    m.title('Ceiling', 'How far can one bone graft go? Procedures x price x share', 'Rule set before the first run: no case may need more than 25% of US spine fusions. Infuse, the best-selling graft ever, was used in 24.89% of US fusions in 2006 (Cahill, JAMA 2009).'); X = m.X
    m.head(ws, 4, ['Step 1: what a patient is worth', 'Value', 'Source'])
    D = [('MagnetOs sales from 2020 to June 2026, US$m', 383.8, 'm', '2020 to 2022: CHF 25.65m at about 1.07; then 36.7, 84.3, 143.9 and 91.4. Company reports'), ('Patients treated to date', 150000, 'n0', AUG+': "more than 150,000 patients"'), ('Sales per patient, at most, US$', '=B5/B6*1000000', 'n0', 'More than 150,000, so the true figure is a little lower'),
         ('US spine fusions a year', 968949, 'n0', JUN+', p13. iData figure quoted by Kuros'), ('Growth a year', .025, 'p', 'My assumption, near the 2.2% iData gives for trauma'), ('US foot and ankle fusions a year', 598805, 'n0', JUN+', p14. iData and Treace, quoted by Kuros'), ('US trauma cases that could use graft', 636407, 'n0', JUN+', p15. iData, quoted by Kuros'), ('Price per foot or trauma case, share of the spine price', .5, 'p', 'My assumption. The CEO says less material is used, at a lower price per case')]
    for i, (a, v, f, w) in enumerate(D): m.put(ws, 5+i, 1, a); m.put(ws, 5+i, 2, v, f, None if isinstance(v, str) else '0000FF'); m.put(ws, 5+i, 3, w)
    X['ppt'] = 'Ceiling!$B$7'; r = 14; ok = []
    for n in CASES:
        m.head(ws, r, [f'{n} case', *m.fyl[1:]]); R = lambda k, y: m.ref(n, k, 'fy', y); q = r
        rows = [('US spine sales, US$m', lambda y, c: R('spu', y), 'm0'), ('Patients', lambda y, c: f'{c}{q+1}*1000000/$B$7', 'n0'), ('Share of all US spine fusions', lambda y, c: f'{c}{q+2}/($B$8*(1+$B$9)^{y+.5})', 'p1'), ('Foot, ankle and trauma sales, US$m', lambda y, c: R('fau', y), 'm0'), ('Share of those cases', lambda y, c: f'{c}{q+4}*1000000/($B$7*$B$12)/(($B$10+$B$11)*(1+$B$9)^{y+.5})', 'p1')]
        for i, (lab, f, fmt) in enumerate(rows):
            m.put(ws, q+1+i, 1, lab, bold='Share' in lab); [m.put(ws, q+1+i, 1+y, '='+f(y, L(1+y)), fmt, bold='Share' in lab) for y in range(1, 11)]
        ok += [f'MAX(Ceiling!B{q+3}:K{q+3})<=0.25', f'MAX(Ceiling!B{q+5}:K{q+5})<=0.25']; X[f'sh31_{n.lower()}'] = f'Ceiling!$F${q+3}'; X[f'sh36_{n.lower()}'] = f'Ceiling!$K${q+3}'; r = q+7
    m.checks.append(('Ceiling: no case needs more than 25% of US spine fusions or of foot, ankle and trauma cases', '=AND('+','.join(ok)+')'))
    m.head(ws, r, ['Step 2: what single grafts reached', 'US$m', 'Note'])
    for i, (a, v, w) in enumerate((('Infuse, US sales in 2025', 887, 'Growth factor. Fell 31% in two years after its trials were questioned (760 in fiscal 2011, 528 in 2013)'), ('Stimulan', 191, 'Antibiotic beads'), ('MagnetOs', 141, 'US, 2025'), ('OsteoAmp', 141, ''), ('Grafton', 133, 'About 76 for its maker in 1999'), ('Cerament', 132, 'Bonesupport'), ('i-Factor', 130, 'Cerapedics; PearlMatrix is the next version'), ('Trinity', 115, ''), ('Vitoss', 70, 'Synthetic, like MagnetOs. Stalled near 95 in 2010'))): m.put(ws, r+1+i, 1, a); m.put(ws, r+1+i, 2, v, 'm0', '0000FF'); m.put(ws, r+1+i, 3, w)
    q = r+12; m.head(ws, q, ['Step 3: the same test in money', 'US$m', 'Note'])
    for i, (a, v, f, w) in enumerate((('MagnetOs share of its target market, 2025', .06, 'p', JUN+', p9'), ('Target market today', f'=B{r+3}/B{q+1}', 'm0', 'Follows. Growth proteins, donor bone, man-made grafts and peptide; not cement'), ('Man-made grafts, share of it, MagnetOs included', .24, 'p', 'Same page: 18% and 6%'), ('Man-made grafts today', f'=B{q+2}*B{q+3}', 'm0', 'Follows'), ('My US spine sales in 2031, base', '='+m.ref('Base', 'spu', 'fy', 5), 'm0', 'Against today\'s market, not the market of 2031'), ('   as a share of all man-made grafts today', f'=B{q+5}/B{q+4}', 'p', ''), ('My US spine sales in 2031, bull', '='+m.ref('Bull', 'spu', 'fy', 5), 'm0', ''), ('   as a share of all man-made grafts today', f'=B{q+7}/B{q+4}', 'p', ''), ('My US spine sales in 2036, bull', '='+m.ref('Bull', 'spu', 'fy', 10), 'm0', 'Only Infuse has sold more'), ('   as a share of all man-made grafts today', f'=B{q+9}/B{q+4}', 'p', ''))): m.put(ws, q+1+i, 1, a); m.put(ws, q+1+i, 2, v, f, None if isinstance(v, str) else '0000FF'); m.put(ws, q+1+i, 3, w)
    X.update(mkt=f'Ceiling!$B${q+2}', mm=f'Ceiling!$B${q+4}', mm31=f'Ceiling!$B${q+6}', mm31u=f'Ceiling!$B${q+8}', mm36u=f'Ceiling!$B${q+10}'); r = q
    notes(m, ws, r+12, ['Brand sales: '+JUN+', p9. These are iData figures as quoted by Kuros. I have not seen the iData report.', 'All market sizes on this tab come from the seller of the product. Fusions counted by surgeons and by levels differ, so treat shares as rough.']); widths(ws, 56, 12)

def addon(m, ws):
    m.title('AddOn', 'What rivals\' extra Medicare pay can cost Kuros', 'From 1 October 2026 a hospital gets up to US$4,396.60 more for a lower-back fusion with Infuse and up to US$3,380 more with PearlMatrix. MagnetOs gets nothing.'); m.head(ws, 4, ['Exposure', 'Value', 'Source'])
    D = [('US lower and middle back fusions from behind', 369553, 'n0', JUN+', p13 (iData, quoted by Kuros). TLIF, the kind that gets the extra pay, is only part of these'), ('Paid by Medicare', .303, 'p1', '2008, the last national figure found (Bae, Spine 2012, as reported by Becker\'s). It was 21.3% in 1998 and is probably higher now'), ('Done with MagnetOs', .06, 'p', JUN+', p9: 6% of its target categories by sales'), ('Sales per patient, US$', '=Ceiling!B7', 'n0', 'Ceiling tab'), ('Sales at risk, US$m a year', '=B5*B6*B7*B8/1000000', 'm', 'Follows'), ('Share of US spine sales in 2026', f"=B9/((83.7)+{m.ref('Base','spu','fy',0)})", 'p1', 'First half (my split) plus my second half')]
    for i, (a, v, f, w) in enumerate(D): m.put(ws, 5+i, 1, a, bold=i > 3); m.put(ws, 5+i, 2, v, f, None if isinstance(v, str) else '0000FF', bold=i > 3); m.put(ws, 5+i, 3, w)
    m.X.update(expo='AddOn!$B$9', exposh='AddOn!$B$10'); m.head(ws, 13, ['Sales lost, US$m', *m.fyl[1:6]])
    for i, n in enumerate(CASES): m.put(ws, 14+i, 1, n); [m.put(ws, 14+i, 1+y, f"={m.ref(n,'spu','fy',y)}/(1-{m.ref(n,'ntap','fy',y)})*{m.ref(n,'ntap','fy',y)}", 'm') for y in range(1, 6)]
    notes(m, ws, 18, ['Rates: '+HFMA+'. The extra pay covers 65% of the product cost up to the cap and usually lasts two to three years.', 'The bear loses more than the Medicare part alone: a hospital that stocks a rival for Medicare may use it for everyone.', 'General Medicare cuts: hospitals get one fee per operation and pay the graft out of it. The CEO calls the risk "de minimis". I assume no price rise in any case.']); widths(ws, 54, 14)

def bridge(m, ws):
    U = m.c['usd_hist']['Q']; m.title('TrueProfit', 'What "adjusted" profit leaves out, US$ millions', 'Kuros leaves tariffs, share pay and social charges on share pay out of its adjusted EBITDA. The model counts all of them.')
    m.head(ws, 4, ['', 'FY2024', 'H1 2025', 'FY2025', 'H1 2026', 'Source'])
    A = {'adj': (10.127, 7.779, 19.604, 12.536), 'tar': (0, 0, 1.954, 3.262), 'e': (2.444, 5.073, 12.41, 7.414), 's': (85.159, 63.48, 146.058, 92.354)}
    for r, lab, k in ((5, 'Adjusted EBITDA, as published', 'adj'), (6, 'US tariffs', 'tar'), (8, 'EBITDA, as published', 'e'), (9, 'Sales', 's')): m.put(ws, r, 1, lab); [m.put(ws, r, 2+j, v, 'm', '0000FF') for j, v in enumerate(A[k])]
    m.put(ws, 7, 1, 'Share pay, social charges on it and the stopped drug trial'); m.put(ws, 10, 1, 'Adjusted margin', bold=True); m.put(ws, 11, 1, 'Margin after tariffs and share pay', bold=True)
    for j in range(4): c = L(2+j); m.put(ws, 7, 2+j, f'={c}5-{c}6-{c}8', 'm'); m.put(ws, 10, 2+j, f'={c}5/{c}9', 'p1', bold=True); m.put(ws, 11, 2+j, f'={c}8/{c}9', 'p1', bold=True)
    m.put(ws, 5, 6, H126+'; '+AR25); m.X.update(adjm_h1='TrueProfit!$E$10', truem_h1='TrueProfit!$E$11')
    m.head(ws, 13, ['Forecast margins, % of sales', *m.fyl]); r = 13
    for n in CASES:
        for lab, f in ((f'{n}: as Kuros would show it (before tariffs and share pay)', lambda y: f"{m.ref(n,'ebitda_adj','fy',y)}/{m.ref(n,'rev','fy',y)}+{m.ref(n,'tar','fy',y)}+{m.ref(n,'c_one','fy',y)}/{m.ref(n,'rev','fy',y)}"), (f'{n}: after both, as I count it', lambda y: f"{m.ref(n,'ebitda','fy',y)}/{m.ref(n,'rev','fy',y)}")):
            r += 1; m.put(ws, r, 1, lab); [m.put(ws, r, 2+y, '='+f(y), 'p1') for y in range(0, 11)]
    notes(m, ws, r+1, ['The first forecast column is the full year 2026: the reported first half plus my second half. In the third quarter alone Kuros earned 6.1 of EBITDA on 49.4 of sales, 12.3% after both. "As Kuros would show it" also leaves out my one-off costs.']); widths(ws, 58, 12)

def claims(m, ws):
    m.title('CashAndShares', 'Cash, borrowing and everything that can become a share', 'US$ millions unless shown.'); m.head(ws, 4, ['Cash', 'Value', 'Source']); H = m.c['usd_hist']['Q']['2026-06-30']
    D = [('Cash, 30 June 2026', H['cash'], 'm', H126), ('Cash, 30 September 2026', 19.6, 'm', Q3R), ('Rise in one quarter', '=B6-B5', 'm', 'October gave no cause. The August slides (p14) planned to free working capital in the second half, but the finance chief still expected Q3 to be the low point'), ('Third-quarter EBITDA', 6.1, 'm', 'Nine months 13.5 less first half 7.4'), ('Rise that EBITDA does not cover, before capital spending', '=B7-B8', 'm', 'Stock, receivables, a tariff refund or the bridge loan could fill it'), ('Bridge loan, not drawn on 30 June', 12.4, 'm', AUG+', p14'), ('Leases owed', H['debt'], 'm', H126), ('On the balance sheet for XOMA, owed only if milestones arrive: not counted', 3.58, 'm', AR25+', note 26'), ('Other receivables: end 2024, 3.0; end 2025, 10.0; June 2026', 16.935, 'm', H126+'. It holds sales not yet invoiced: 3.98 at the end of 2025, 0.94 a year earlier')]
    for i, (a, v, f, w) in enumerate(D): m.put(ws, 5+i, 1, a); m.put(ws, 5+i, 2, v, f, None if isinstance(v, str) else '0000FF'); m.put(ws, 5+i, 3, w)
    m.head(ws, 16, ['Shares, millions', 'Value', 'In my count?', 'Source'])
    D = [('Shares issued, 26 December 2026', 39.83217, 'Yes', SIXN), ('Options, 15 different strikes, CHF %.2f on average' % (sum(k*n for k, n in STRIKES)/sum(n for k, n in STRIKES)), round(sum(n for k, n in STRIKES), 6), 'Yes, less what the strike money buys back, line by line at each case\'s own share price', AR25+', less those used in 2026'), ('Share units', .378034, 'Yes', AR25+', less those used in H1 2026'), ('Performance units for the CEO', .1, 'Yes', 'AGM minutes 2026'), ('Conditional capital for staff not yet promised', '=3.634416-0.677242-B18-B19-B20', 'No: future share pay is a cost in the cash flows and adds shares over time', AR25), ('Conditional capital for bonds', 1.8, 'No: nothing is planned', AR25), ('Most that exists or could be issued', '=SUM(B17:B22)', '', 'Before the capital band, which runs to 16 May 2028'), ('Above my count today', f"=B23/{m.named['sh_fd']}-1", '', '')]
    for i, (a, v, k, w) in enumerate(D): m.put(ws, 17+i, 1, a); m.put(ws, 17+i, 2, v, 'p1' if i == 7 else 'n3', None if isinstance(v, str) else '0000FF'); m.put(ws, 17+i, 3, k); m.put(ws, 17+i, 4, w)
    m.X['claims'] = 'CashAndShares!$B$24'; m.head(ws, 26, ['Cash in my cases, US$m', *m.fyl])
    for i, n in enumerate(CASES): m.put(ws, 27+i, 1, n); [m.put(ws, 27+i, 2+y, f"={m.ref(n,'cash','fy',y)}*{sc(m,n,'usd')}", 'm') for y in range(11)]
    m.head(ws, 32, ['Money', 'Value', 'Source']); m.put(ws, 33, 1, 'US$ per Swiss franc, used everywhere'); m.put(ws, 33, 2, '='+sc(m, 'Base', 'usd'), '0.000000'); m.put(ws, 33, 3, 'European Central Bank file of 24 December 2026, through shared/scripts/market.py'); m.put(ws, 34, 1, 'Market value, CHF m'); m.put(ws, 34, 2, '='+m.named['mktcap'], 'm0'); m.put(ws, 35, 1, 'Market value, US$ m'); m.put(ws, 35, 2, '=B34*B33', 'm0')
    notes(m, ws, 37, ['Sales and costs are almost all in dollars. If the dollar falls 10% against the franc, every value in francs here falls about 9%, and the price in francs would probably fall too.']); widths(ws, 58, 14, ('C', 40))

def peer_rows():
    out = []
    n = lambda s: float(s[:-1])*{'B': 1000, 'M': 1}[s[-1]] if s else None
    for r in csv.DictReader(open(RAWC/'comps_stockanalysis_2026-12-25.csv')):
        if r['company'] == 'Kuros': continue
        ev, rev = n(r['enterprise_value']), n(r['ltm_revenue']); x = float(r['ev_to_ebitda_ltm']) if r['ev_to_ebitda_ltm'] else None
        out.append((r['company'], r['statistics_url'].split('/')[-3], ev, rev, round(rev*float(r['gross_margin_pct'])/100, 1), round(ev/x, 1) if x else None, None, r['statistics_url']+' (EBITDA worked back from the multiple; own currency)'))
    return out
SLOW = ['Treace Medical', 'Bioventus', 'Integra', 'Enovis', 'Orthofix', 'Xtant Medical']
THREE = [('now', 'The formula with the industry ratio, as used'), ('wide', 'Ratio of 31 device and tissue companies, 0.76: the second reader\'s list'), ('norat', 'The formula without a ratio'), ('own', 'My own multiples from peers: 1.49x, 2.22x and 3.86x sales in 2031'), ('bear5', 'Bear at the slow peers, 1.49x'), ('prev', 'Multiples before 26 December 2026: 1.16x, 2.22x and 3.89x')]
FORM = 'MIN(12,1.55*EXP(2.4*(MIN(.6,MAX(-.2,{c}{a}))+2*MIN(.6,MAX(-.2,{c}{b})))/3+1.5*(MIN(.7,MAX(.2,{c}{g}))-.2)+1.75*MIN(.3,MAX(0,{c}{o}))))'      # shared/scripts/fair_multiple.py, without the industry ratio
RAT = '*MAX(.5,MIN(2,$H$%d))^(1/3)'                                      # the industry ratio, to the power one third
KIND = [(x[0], *map(float, x[1:6])) for x in csv.reader(open(P/'industry_peers.csv')) if x[0] != 'name']      # the twelve named here before the ratio existed
KR = 71                                                                   # row of the industry ratio on the ExitCheck tab
def exit_tab(m, ws):
    m.exit_ws = ws
    m.title('ExitCheck', 'Where the 2031 and 2036 multiples come from', 'Rule of 26 December 2026 (shared/MODEL_GUIDE.md): one formula, fitted on 1,864 past prices, from growth of that year and the next, gross margin and operating margin, times the industry ratio to the power one third. The bear takes 0.8 of it. None of my own cash flows is in it. My own multiples from peers are shown as a test. Peers trade on EBITDA after share pay; the engine uses EBITDA before it, so I convert.')
    PR = sorted(m.c['peers'], key=lambda x: x[0] in SLOW); m.head(ws, 4, ['Peer', 'EV / sales', 'EV / EBITDA', 'EBITDA margin', 'Slow group'])
    for i, x in enumerate(PR): r = 5+i; m.put(ws, r, 1, x[0]); m.put(ws, r, 2, x[2]/x[3], 'x', '0000FF'); m.put(ws, r, 3, x[2]/x[5] if x[5] else 'loss', 'x', '0000FF'); m.put(ws, r, 4, x[5]/x[3] if x[5] else 'loss', 'p', '0000FF'); m.put(ws, r, 5, 'yes' if x[0] in SLOW else '')
    z = 4+len(PR); s0 = z-len(SLOW)+1; a = z+2
    for i, (lab, f) in enumerate((('Middle, all', 'MEDIAN({c}5:{c}%d)' % z), ('Upper quarter, all', 'QUARTILE({c}5:{c}%d,3)' % z), ('Middle, slow group (sales growing under 5% or shrinking)', 'MEDIAN({c}%d:{c}%d)' % (s0, z)))):
        m.put(ws, a+i, 1, lab, bold=True); [m.put(ws, a+i, 2+j, '='+f.replace('{c}', c), 'x', bold=True) for j, c in enumerate('BC')]
    m.put(ws, a, 5, COMPS); V = m.val
    PEERF = {5: {'Bear': f'B{a+2}', 'Base': f'AVERAGE(C{a},B{a}/{{c}}{{q}})', 'Bull': f'AVERAGE(C{a+1},B{a+1}/{{c}}{{q}})'}, 10: {'Bear': f'B{a+2}', 'Base': f'AVERAGE(C{a},B{a}/{{c}}{{q}})', 'Bull': f'AVERAGE(C{a},B{a}/{{c}}{{q}},C{a+1},B{a+1}/{{c}}{{q}})'}}
    for y0, q in ((5, a+5), (10, a+18)):
        R = lambda n, k: m.ref(n, k, 'fy', y0); m.head(ws, q, [f'Year {y0} (FY{26+y0})', *CASES, 'How'])
        P1 = [('EBITDA margin after share pay', lambda n, c: f"{R(n,'ebitda')}/{R(n,'rev')}", 'p1', 'Model'), ('Peers, before converting', lambda n, c: PEERF[y0][n].replace('{c}', c).replace('{q}', str(q+1)), 'x', 'Bear: middle EV/sales of the slow group. Base: average of middle EV/EBITDA and middle EV/sales over the margin. Bull: upper quarter in 2031, halfway back to the middle in 2036'),
              ('My own multiple: peers, on the engine\'s basis', lambda n, c: f"{c}{q+2}" if n == 'Bear' else f"{c}{q+2}*{R(n,'ebitda')}/{R(n,'ebitda_adj')}", 'x', 'Bear: times sales. Base and bull: times EBITDA before share pay')]
        conv = lambda n, c, r: f'{c}{r}' if n == 'Bear' else f"{c}{r}*{R(n,'ebitda_adj')}/{R(n,'rev')}"
        used = ('Used', lambda n, c: sc(m, n, f"exit_{'s' if n=='Bear' else 'eb'}{y0}"), 'x', 'Input, rounded'); ts = ('Used, times sales', lambda n, c: f"{V(n,'e%d' % y0)}/{R(n,'rev')}", 'x', '')
        nx = (lambda n: f"{m.ref(n, 'rev', 'fy', y0+1)}/{R(n, 'rev')}-1") if y0 == 5 else (lambda n: f"{R(n, 'rev')}/{m.ref(n, 'rev', 'fy', y0-1)}-1")
        rows = P1+[('My own multiple, times sales (a test, not used)', lambda n, c: conv(n, c, q+3), 'x', ''), ('Sales growth of the year', lambda n, c: f"{R(n, 'rev')}/{m.ref(n, 'rev', 'fy', y0-1)}-1", 'p1', 'Model'), ('Sales growth of the next year', lambda n, c: nx(n), 'p1', 'Model' if y0 == 5 else 'The model stops here, so the same growth again'), ('Gross margin', lambda n, c: f"{R(n, 'gp')}/{R(n, 'rev')}", 'p1', 'Model. The formula counts it only up to 70%'), ('Operating margin after share pay', lambda n, c: f"{R(n, 'ebit')}/{R(n, 'rev')}", 'p1', 'Model. The pay of the sales agents is in it'),
                   ('The formula, times sales', lambda n, c: ('.8*' if n == 'Bear' else '')+'MIN(12,'+FORM.format(c=c, a=q+5, b=q+6, g=q+7, o=q+8)+RAT % KR+')', 'x', 'shared/scripts/fair_multiple.py, industry ratio included. Base and bull: the middle. Bear: 0.8 of it, since Kuros earns money today'), used, ts]
        for i, (lab, f, fmt, w) in enumerate(rows): b = lab.startswith(('The formula', 'Used')); m.put(ws, q+1+i, 1, lab, bold=b); [m.put(ws, q+1+i, 2+j, '='+f(n, L(2+j)), fmt, bold=b) for j, n in enumerate(CASES)]; m.put(ws, q+1+i, 5, w)
        m.checks.append((f'ExitCheck: the {2026+y0} multiples are those of the formula in every case', '=AND('+','.join(f'ABS(ExitCheck!{c}{q+9}-ExitCheck!{c}{q+11})<0.03' for c in 'BCD')+')'))
        if y0 == 5: m.X.update({f'{k}_{n.lower()}': f'ExitCheck!${c}${q+i}' for k, i in (('own5', 4), ('x5', 11)) for n, c in zip(CASES, 'BCD')}); m.X.update({'eb5_base': f'ExitCheck!$C${q+10}', 'eb5_bull': f'ExitCheck!$D${q+10}'})
    r = KR-13; m.head(ws, r, ['The industry ratio: twelve makers of bone implants and grafts', 'EV / sales', 'Growth this year', 'Growth next year', 'Gross margin', 'Operating margin', 'The formula', 'Its multiple over the formula'])
    for i, (n, *v) in enumerate(KIND): k = r+1+i; m.put(ws, k, 1, n); m.put(ws, k, 2, v[0], 'x', '0000FF'); [m.put(ws, k, 3+j, x, 'p', '0000FF') for j, x in enumerate(v[1:])]; m.put(ws, k, 7, '='+FORM.format(c='', a=f'C{k}', b=f'D{k}', g=f'E{k}', o=f'F{k}'), 'x'); m.put(ws, k, 8, f'=B{k}/G{k}', 'n2')
    k = r+1+len(KIND); m.put(ws, k, 1, 'Middle of the twelve', bold=True); m.put(ws, k, 8, f'=MEDIAN(H{r+1}:H{k-1})', 'n2', bold=True); m.X['kind'] = f'ExitCheck!$H${k}'
    m.X['fac'] = f'ExitCheck!$H${k+1}'; m.put(ws, k+1, 1, 'What the formula is multiplied by: the ratio to the power one third', bold=True); m.put(ws, k+1, 8, f'=MAX(.5,MIN(2,H{k}))^(1/3)', 'n2', bold=True); assert k == KR
    notes(m, ws, k+2, ['Only one third, because past industries kept only part of their gap after five years. The evidence is thin: seven industry groups. Fast growers in this trade sell at about the formula, slow ones at half. The middle of 31 device and tissue companies is 0.76 (second reader, data/skeptic2_raw.md).', 'Statistics and forecast pages of stockanalysis.com, read 26 December 2026: data/processed/industry_peers.csv. Bonesupport: 0.2% of sales taken off its margin for development put on the balance sheet. Kuros puts none there.'])
    z = k+5; m.head(ws, z, ['New shares: what they fetch', *CASES])
    for y in (2, 3, 4):
        for i, (lab, f) in enumerate((('share price path', lambda n: f"{m.ref(n,'px_index','fy',y)}*{m.G['price']}"), ('what the case says a share is worth', lambda n: f"{m.val(n,'val')}*(1+{sc(m,n,'wacc')})^(({n}!{L(m.col['fy',y])}$5-{m.G['valdate']})/365.25)"), ('price used', lambda n: f"{m.ref(n,'px_new','fy',y)}*{m.G['price']}"))): m.put(ws, z+1+3*(y-2)+i, 1, f'{2026+y}, CHF: {lab}'); [m.put(ws, z+1+3*(y-2)+i, 2+j, '='+f(n), 'px') for j, n in enumerate(CASES)]
    m.checks.append(('ExitCheck: new shares fetch the lower of the market path and the worth in the case', '=AND('+','.join(f'ABS(ExitCheck!{c}{z+3+3*i}/MIN(ExitCheck!{c}{z+1+3*i},ExitCheck!{c}{z+2+3*i})-1)<0.01' for c in 'BCD' for i in range(3))+')')); widths(ws, 60, 13)

E_ = 'Links in data/research.md, part E'; SEC_ = 'https://www.sec.gov/Archives/edgar/data/'
DEALS = [('LifeCell (AlloDerm, skin tissue)', 'KCI', 2008, '1,700 less 98 of cash', 8.4, SEC_+'0000849448/000119312508076377/dex991.htm ; sales 191.1 in 2007: '+SEC_+'0000849448/000114036108005134/form10k.htm'), ('Kyphon (spine fractures)', 'Medtronic', 2007, '4,203 with debt', 7.3, SEC_+'0000064670/000089710108000126/medtronic080165_ex99-4.htm (289 of sales in the last six months, doubled)'),
         ('Wright Medical (foot, shoulder)', 'Stryker', 2019, 'EV 5,400', 5.9, 'https://investors.stryker.com/press-releases/news-details/2019/Stryker-announces-definitive-agreement-to-acquire-Wright-Medical/default.aspx ; sales 910.4 in four quarters to September 2019: data.sec.gov, company 1492658'), ('Paragon 28 (foot and ankle)', 'Zimmer Biomet', 2025, 'EV 1,200', 4.7, E_), ('Osiris (bone and skin tissue)', 'Smith and Nephew', 2019, 'about 660 equity', 4.6, SEC_+'845982/000165495419004505/a5231w.htm (sales 142.8 in 2018)'),
         ('ApaTech (Actifuse), up front', 'Baxter', 2010, '240', 4.0, E_), ('Orthovita (Vitoss)', 'Stryker', 2011, '316', 3.3, E_), ('NuVasive', 'Globus', 2023, 'about 3,100 equity', 2.6, E_), ('SeaSpine (loser: the merged group is worth less)', 'Orthofix', 2023, '374', 1.6, E_), ('Osteotech (Grafton) (loser: sales were shrinking)', 'Medtronic', 2010, '123', 1.3, E_)]
def deals(m, ws):
    m.title('Deals', 'What buyers paid for bone and tissue companies, losers in', 'Multiples are enterprise value over the last year of sales before the deal.'); m.head(ws, 4, ['Company', 'Buyer', 'Year', 'Price, US$m', 'EV / sales', 'Per KURN share today at that multiple, CHF', 'Source'])
    for i, x in enumerate(DEALS): r = 5+i; [m.put(ws, r, 1+j, v, 'x' if j == 4 else 'i' if j == 2 else None, '0000FF' if j in (2, 4) else None) for j, v in enumerate(x[:5])]; m.put(ws, r, 6, f"=(E{r}*$E$18+{m.val('Base','cash0')}+{m.val('Base','debt0')})/{m.named['sh_fd']}", 'px'); m.put(ws, r, 7, x[5])
    m.put(ws, 15, 1, 'Middle of the ten', bold=True); m.put(ws, 15, 5, '=MEDIAN(E5:E14)', 'x', bold=True); m.put(ws, 15, 6, '=MEDIAN(F5:F14)', 'px', bold=True); m.X.update(dealmed='Deals!$E$15', deal_hi='Deals!$F$5', deal_mid='Deals!$F$15')
    m.put(ws, 17, 1, 'Kuros sales, four quarters to September 2026, US$m: 146.058 less 101.1 plus 141.8'); m.put(ws, 17, 5, '=146.058-101.1+141.8', 'm'); m.put(ws, 18, 1, 'The same in CHF m'); m.put(ws, 18, 5, '=E17/'+sc(m, 'Base', 'usd'), 'm'); m.put(ws, 19, 1, 'Kuros today, enterprise value / those sales', bold=True); m.put(ws, 19, 5, f"=({m.named['mktcap']}-{m.val('Base','cash0')}-{m.val('Base','debt0')})/E18", 'x', bold=True); m.X['evs_now'] = 'Deals!$E$19'
    notes(m, ws, 21, ['Also a loser: Stryker sold its bone protein OP-1 for US$60m in 2010 and booked a loss of US$75 to 80m. Its sales are not published. An adviser to Orthovita found a middle of 2.95 times sales in 16 deals.', 'Isto bought NovaBone, a synthetic graft, in 2026. The price is not public.'])
    m.head(ws, 25, ['Sale of Kuros in my cases', *CASES]); P3 = lambda n: f"{m.G['price']}*{m.ref(n,'px_index','fy',3)}"
    for i, (lab, f, fmt) in enumerate((('Chance within five years', lambda n: sc(m, n, 'w_cust'), 'p'), ('Share price in the case, end of 2029, CHF', P3, 'px'), ('Premium', lambda n: sc(m, n, 'prem'), 'p'), ('Worth today, CHF', lambda n: m.val(n, 'cust'), 'px'), ('Price paid / sales of that year', lambda n: f"({P3(n)}*(1+{sc(m,n,'prem')})*{m.ref(n,'sh','fy',3)}-{m.ref(n,'cash','fy',3)}+{m.ref(n,'debt','fy',3)})/{m.ref(n,'rev','fy',3)}", 'x'))): m.put(ws, 26+i, 1, lab); [m.put(ws, 26+i, 2+j, '='+f(n), fmt) for j, n in enumerate(CASES)]
    m.X.update({f'p29_{n.lower()}': f'Deals!${c}$30' for n, c in zip(CASES, 'BCD')})
    notes(m, ws, 32, ['Seven of the 19 companies in the odds list were bought or merged within five years of the start year: 37%. I use 20%. Medtronic would face a review as owner of Infuse and Grafton, and one holder with 24.8% has a say.']); widths(ws, 52, 18, ('G', 40))

def growth(m, ws):
    m.title('GrowthTest', 'Does it grow at least 15% a year for five years in the bull case?', 'Also on dollars added: a company can grow fast in percent from a small base and still add little.'); m.head(ws, 4, ['US$ millions', *CASES, 'Test']); u = lambda n, y: f"{m.ref(n,'rev','fy',y)}*{sc(m,n,'usd')}"
    rows = [('Sales 2026 (first half reported)', lambda n, c: u(n, 0), 'm0'), ('Sales FY31', lambda n, c: u(n, 5), 'm0'), ('Yearly growth, five years', lambda n, c: f'({c}6/{c}5)^(1/5)-1', 'p1'), ('Sales FY36', lambda n, c: u(n, 10), 'm0'), ('Yearly growth, ten years', lambda n, c: f'({c}8/{c}5)^(1/10)-1', 'p1'), ('Sales added a year, 2026 to 2031', lambda n, c: f'({c}6-{c}5)/5', 'm0'), ('Sales added in 2025', lambda n, c: '146.058-85.159', 'm0'), ('Sales added in 2026', lambda n, c: f'{c}5-146.058', 'm0')]
    for i, (lab, f, fmt) in enumerate(rows): m.put(ws, 5+i, 1, lab, bold='Yearly' in lab); [m.put(ws, 5+i, 2+j, '='+f(n, L(2+j)), fmt, bold='Yearly' in lab) for j, n in enumerate(CASES)]
    m.put(ws, 7, 5, '=IF(D7>=0.15,"Passes in the bull case","Fails in the bull case")', bold=True); m.put(ws, 10, 5, 'In the base case Kuros adds fewer dollars a year than in 2025 and 2026'); m.X.update(g5_bear='GrowthTest!$B$7', g5_base='GrowthTest!$C$7', g5_bull='GrowthTest!$D$7', add_base='GrowthTest!$C$10', add_bull='GrowthTest!$D$10'); widths(ws, 40, 14, ('E', 60))

def odds_rule(m, ws):
    m.title('OddsRule', 'Case odds from 19 makers of bone and tissue repair products', 'Rule written before the count, one-year records treated alike since the review (data/spot_check.md, parts 3 and 12). A year of 20% or more growth that ended with sales of 100 to 300 in 2024 dollars. Then five years on: under 10% a year is bear, 20% or more is bull.')
    D = [r for r in csv.DictReader(l for l in open(P/'odds_rule.csv') if not l.startswith('#'))]; m.head(ws, 20, ['Company', 'Start year', 'Sales, US$m', 'Year before', 'Growth that year', 'Sales in 2024 dollars', 'End year', 'Sales then', 'Growth a year', 'Vote', 'Group', 'One main product', 'What became of it', 'Source'])
    for i, d in enumerate(D):
        r = 21+i; [m.put(ws, r, c, v, f, '0000FF' if c > 1 else None) for c, v, f in ((1, d['company'], None), (2, int(d['start_year']), 'i'), (3, float(d['sales_start']), 'm'), (4, float(d['prior_sales']), 'm'), (7, int(d['end_year']), 'i'), (8, float(d['sales_end']), 'm'), (12, int(d['single_product']), 'i'))]
        m.put(ws, r, 5, f'=C{r}/D{r}-1', 'p'); m.put(ws, r, 6, f"=C{r}*143.86/{d['cpi']}", 'm0'); m.put(ws, r, 9, f'=(H{r}/C{r})^(1/(G{r}-B{r}))-1', 'p1', bold=True); m.put(ws, r, 10, f'=MIN(5,G{r}-B{r})/5', 'n1'); m.put(ws, r, 11, f'=IF(I{r}<0.1,"bear",IF(I{r}<0.2,"base","bull"))'); m.put(ws, r, 13, d['fate']); m.put(ws, r, 14, d['source'])
    z = 20+len(D); rg = lambda c: f'${c}$21:${c}${z}'; m.head(ws, 4, ['Share of votes, weighted by years known', *CASES, 'The line between base and bull'])
    r = 4; one = f',{rg("L")},1'; avg = []
    for ln in (.19, .20, .21):
        cut = (f',{rg("I")},"<0.1"', f',{rg("I")},">=0.1",{rg("I")},"<{ln}"', f',{rg("I")},">={ln}"')
        for lab, x in (('all makers', ''), ('one main product', one)):
            r += 1; m.put(ws, r, 1, f'Line at {ln:.0%}: {lab}'); [m.put(ws, r, 2+j, f'=SUMIFS({rg("J")}{c}{x})/SUMIFS({rg("J")},{rg("J")},">0"{x})', 'p1') for j, c in enumerate(cut)]
        r += 1; m.put(ws, r, 1, f'Line at {ln:.0%}: average of the two', bold=True); [m.put(ws, r, 2+j, f'=({c}{r-2}+{c}{r-1})/2', 'p1', bold=True) for j, c in enumerate('BCD')]; avg.append(r)
    m.put(ws, 5, 5, 'SI-BONE (20.3%) and MiMedx (20.4%) change group between 20% and 21%. So the count rests on all three lines')
    m.put(ws, 14, 1, 'Middle of the three lines', bold=True); [m.put(ws, 14, 2+j, '=('+'+'.join(f'{c}{x}' for x in avg)+')/3', 'p1', bold=True) for j, c in enumerate('BCD')]
    m.put(ws, 15, 1, 'Rounded to 5 points'); [m.put(ws, 15, 2+j, v, 'p', '0000FF') for j, v in enumerate((.20, .40, .40))]; m.put(ws, 15, 5, '37% goes up to 40, the cheapest step that makes them add to 100')
    m.put(ws, 16, 1, 'Shift for reasons special to Kuros'); [m.put(ws, 16, 2+j, v, 'p', '0000FF') for j, v in enumerate((.10, 0, -.10))]; m.put(ws, 16, 5, 'All three makers that sold mainly bone grafts ended in the bear group. The bear pays for a recall, FDA action, a weak trial, Medtronic and a plain stall. The bull needs one brand to reach half of Infuse')
    m.put(ws, 17, 1, 'My odds', bold=True); [m.put(ws, 17, 2+j, '='+sc(m, n, 'prob'), 'p', bold=True) for j, n in enumerate(CASES)]
    m.checks.append(('OddsRule: my odds are the rounded count plus one shift of at most 10 points', '=AND('+','.join(f'ABS(OddsRule!{c}15+OddsRule!{c}16-OddsRule!{c}17)<0.001,ABS(OddsRule!{c}15-OddsRule!{c}14)<0.03,ABS(OddsRule!{c}16)<0.101' for c in 'BCD')+')'))
    m.X.update({f'or_{a}{n}': f'OddsRule!${c}${r}' for a, r in (('a', 10), ('o', 13), ('v', 14)) for n, c in zip(('be', 'ba', 'bu'), 'BCD')})
    m.put(ws, 18, 1, 'Middle growth in each group / my cases, 2026 to 2031'); [m.put(ws, 18, 2+j, v, 'p1', '0000FF') for j, v in enumerate(MIDS)]; [m.put(ws, 18, 5+j, f'=GrowthTest!{c}7', 'p1') for j, c in enumerate('BCD')]
    notes(m, ws, 19, ['Votes: five years known counts 1, one year 0.2, for every maker. Prices: World Bank US consumer price index.'])
    m.head(ws, z+2, ['Best operating margin in the period', 'Margin', 'Note']); K = [('Globus Medical', .304, '2010; 29% to 30% each year to 2012'), ('LifeCell', .235, '2006; 22.7% in 2007'), ('Kyphon', .161, '2004; 15.0% in 2006'), ('Organogenesis', .155, '2021; 4.9% in 2022'), ('MiMedx', .144, '2017; -7.1% in 2019'), ('Osteotech', .112, '2000. 19% in 2003 with a lawsuit gain; -7.5% in 2004'), ('Osiris', .069, '2018'), ('Vericel', .040, '2025'), ('The other eleven with figures', None, 'Losses in every year read. NuVasive: no early accounts in the SEC data file'), ('Bonesupport, not in the list', .197, '2025: 231.7 on 1,174.7 (kronor). Commissions and fees 28.0% of all sales, 33.6% of US sales. Kuros in H1 2026: 42.4% of all sales, 43.5% of US sales')]
    for i, (a, v, w) in enumerate(K): m.put(ws, z+3+i, 1, a); m.put(ws, z+3+i, 2, v, 'p1', '0000FF'); m.put(ws, z+3+i, 3, w)
    widths(ws, 40, 13, ('N', 60))
def mids():
    import statistics as st
    G = {0: [], 1: [], 2: []}
    for d in csv.DictReader(l for l in open(P/'odds_rule.csv') if not l.startswith('#')):
        g = (float(d['sales_end'])/float(d['sales_start']))**(1/(int(d['end_year'])-int(d['start_year'])))-1; G[0 if g < .1 else 1 if g < .2 else 2].append(g)
    return [round(st.median(G[i]), 4) for i in range(3)]
MIDS = mids()

def big_idea(m, ws):
    m.title('BigIdea', 'Is there a much bigger company here? The test, and the answer', 'The idea: a material that steers the immune system to regrow bone everywhere, in place of the patient\'s own bone. Rule set before the first run: it can only go in if, once it works, it is worth at least 1.5 times the bull case today.')
    m.head(ws, 4, ['2036, if MagnetOs becomes the standard graft', 'Market today, US$m', 'Growth a year', 'Share', 'Sales, US$m', 'Why'])
    D = [('US spine grafts', 3900, .04, .20, JUN+', p11: $4B, iData quoted by Kuros. Infuse has about 23% of it today'), ('US foot and ankle grafts', 406, .08, .30, 'Same, p18'), ('US trauma grafts', 834, .05, .20, 'Same, p18'), ('US cements', 489, .08, .20, 'Same, p66. It grew 21% a year from 2023 to 2025'), ('Outside the US', 1300, .06, .06, 'World 5.5bn less US 4.2bn or so; rough')]
    for i, (a, b, g, s, w) in enumerate(D): r = 5+i; m.put(ws, r, 1, a); m.put(ws, r, 2, b, 'n0', '0000FF'); m.put(ws, r, 3, g, 'p', '0000FF'); m.put(ws, r, 4, s, 'p', '0000FF'); m.put(ws, r, 5, f'=B{r}*(1+C{r})^11*D{r}', 'm0'); m.put(ws, r, 6, w)
    B = lambda k, y=10: m.ref('Bull', k, 'fy', y)
    Z = [('Sales, US$m', '=SUM(E5:E9)', 'm0', ''), ('EBITDA margin before share pay', .33, 'p', 'Above the bull\'s: plants and trials are spread over more sales. Globus earns about 33% (Comps)'), ('Times EBITDA', '=B10*0+Frontier!B7*Frontier!B6/E11', 'x', 'Same value as on the Frontier tab'), ('Cash less debt, US$m', f"=({B('cash')}-{B('debt')})*{sc(m,'Bull','usd')}", 'm0', 'As in the bull case'), ('Shares, m', '='+B('sh'), 'm', 'As in the bull case'), ('Share price in 2036, CHF', f"=(E10*E11*E12+E13)/E14/{sc(m,'Bull','usd')}", 'px', ''), ('Worth today, CHF', f"=E15/(1+{sc(m,'Bull','wacc')})^{m.val('Bull','y10')}", 'px', 'Discounted at the same rate'), ('Bull case today, CHF', '='+m.val('Bull', 'val'), 'px', ''), ('Big idea against bull', '=E16/E17', 'x', ''), ('Growth needed for ten years', f"=(E10/({m.ref('Bull','rev','fy',0)}*{sc(m,'Bull','usd')}))^(1/10)-1", 'p1', '')]
    for i, (a, v, f, w) in enumerate(Z): r = 10+i; m.put(ws, r, 1, a, bold=i in (0, 6, 8)); m.put(ws, r, 5, v, f, None if isinstance(v, str) else '0000FF', bold=i in (0, 6, 8)); m.put(ws, r, 6, w)
    m.put(ws, 21, 1, '=IF(E18>=1.5,"Big enough to count. But no similar company got there, so its odds have no source, and I leave it out of my value","Not clearly more than the bull case: leave it out")', bold=True); m.X.update(idea_px='BigIdea!$E$15', idea_pv='BigIdea!$E$16', idea_x='BigIdea!$E$18', idea_rev='BigIdea!$E$10')
    notes(m, ws, 23, ['What the evidence says: the immune effect is shown in cells and sheep. In people there is one trial of 91 patients, paid for by Kuros. The FDA has not cleared MagnetOs as a graft that starts bone growth by itself.', 'It would also need trauma and foot trials that beat the patient\'s own bone; the first (ASTRA) reads out in October 2028.']); widths(ws, 50, 15, ('F', 70))

def whatif(m, ws):
    f = P/'reruns.json'; T = json.loads(f.read_text())['rows'] if f.exists() else []
    m.title('WhatIf', 'One change at a time: value, buying range and signal, CHF a share', 'Every formula of the model rerun with one change (companies/KURN/sensitivity.py). Static results: rerun after any change to inputs. The first row must match the live model.')
    m.head(ws, 4, ['Change', *CASES, 'Weighted', 'Start buying from', 'to', 'Signal'])
    for i, x in enumerate(T):
        r = 5+i; m.put(ws, r, 1, x['label']); [m.put(ws, r, 2+j, v, 'px', '0000FF') for j, v in enumerate([*x['cases'], x['weighted'], *x['start']])]; m.put(ws, r, 8, x['signal'])
        for a, c in (('be', 'B'), ('ba', 'C'), ('bu', 'D'), ('w', 'E'), ('lo', 'F'), ('hi', 'G')): m.X[f"w_{x['key']}_{a}"] = f'WhatIf!${c}${r}'
    if T: m.checks.append(('WhatIf: the typed rerun matches the live model', f"=ABS(WhatIf!$E$5-Valuation!E{m.V['val']})<0.06"))
    r = 49; m.head(m.exit_ws, r, ['The same model with other exit multiples', *CASES, 'Weighted', 'Start from', 'to', 'Word'])
    for k, lab in THREE:
        r += 1; m.put(m.exit_ws, r, 1, lab); i = next((i for i, x in enumerate(T) if x['key'] == k), None)
        if i is not None: [m.put(m.exit_ws, r, 2+j, f'=WhatIf!{L(2+j)}{5+i}', 'px') for j in range(7)]
    widths(ws, 90, 13)

# ------------------------------------------------------------------ share price path: a rule, not a choice
PXR = {'Bear': (0.664, 0.833), 'Base': (2.044, 2.814), 'Bull': (3.511, 5.535)}           # each case's own 2031 and 2036 price over today's; set by iteration
def path(n):
    a, b = PXR[n]; line = [a/1.1**(5-i) for i in range(1, 6)]                  # the case's own 2031 price brought back at 10% a year
    return [1.0]+[round(x, 3) for x in (line[0]**.5, *line[1:])]+[round(a*(b/a)**(i/5), 3) for i in range(1, 6)]

# 17 strikes on page 46 of the 2025 report, less the 141,694 options used in H1 2026 at about CHF 2.05 each: 9,500 from the CHF 6.50 line, the rest in proportion from the lines under CHF 4
OPT25 = [(25.56, 143550), (21.63, 7370), (18.45, 17790), (6.50, 468998), (3.88, 35592), (2.45, 3033), (2.30, 3210), (2.18, 374494), (2.10, 15248), (2.02, 2494), (1.93, 15214), (1.73, 31623+355196), (1.63, 4698), (1.47, 2055), (1.40, 53340+713395)]
LOW = sum(n for k, n in OPT25 if k < 4)
USED = {6.50: 9500+37650, 0: 132194+373383-37650}      # H1 2026, then the 373,383 since June: 76,024 at CHF 1.52 and 59,496 at CHF 4.75 (37,650 of these at 6.50) by insiders, SIX notices; the rest from the cheap lines
STRIKES = [(k, round((n-USED[6.50] if k == 6.50 else n*(1-USED[0]/LOW) if k < 4 else n)/1e6, 6)) for k, n in OPT25]
if os.environ.get('KURN_ONE'): STRIKES = [(4.61, 2.105606)]      # test run only: one average strike at today's price, as before
XS = {'Bear': 1.386, 'Base': 1.643, 'Bull': 1.732}                # extra shares sold in each of 2028, 2029 and 2030, millions: brings the 2031 count to 1.20 times the shares issued today, as the five-year record (1.19) and the best fifth of past companies (1.2)
PXN = {'Bear': (0.412, 0.453, 0.499), 'Base': (1.376, 1.513, 1.665), 'Bull': (2.574, 2.832, 3.115)}      # price of the new shares in 2028, 2029 and 2030 over today's: the lower of the market path and the case's value today grown at 10% a year; set by iteration
def pxn(n): return [1., 1., *PXN[n], *[1.]*6]
def raise_(n, price): return [round(XS[n]*price*p, 2) if y in (2, 3, 4) else 0 for y, p in enumerate(pxn(n))]
def by_strike(m):
    """options count at each case's own price path: the engine takes them at today's price, so each later year adds the change since the year before"""
    N, K = m.named['opt_n'], m.named['opt_k']; net = lambda p: f'SUMPRODUCT(({p}>{K})*{N}*(1-{K}/{p}))'
    for n in CASES:
        ws = m.sheets[n]; r, q = m.R['sh'], m.R['px']
        for y in range(1, 11): c, b = L(m.col['fy', y]), L(m.col['fy', y-1]); x = ws[f'{c}{r}']; x.value = f"{x.value}+{net(f'{c}{q}')}-{net(f'{b}{q}')}"+(f"+{c}{m.pos['eq_raise']}*(1/({m.G['price']}*{c}{m.pos['px_new']})-1/{c}{q})" if y in (2, 3, 4) else '')      # new shares fetch px_new, not the market path

def config():
    U, H, src = history(); date, price = market.close('KURN'); q = H['Q']['2026-06-30']; ser = []; B = lambda a, b, c: {'Bear': a, 'Base': b, 'Bull': c}
    def s(k, lab, u, f, v, why, source=JUDG, *seed): ser.append((k, lab, u, f, v, why, source, *seed))
    def fr(v): return [round(x/FX, 4) for x in v] if isinstance(v, list) else {k: fr(x) for k, x in v.items()}      # US$ to francs
    same = lambda v: B(v, v, v)
    # ---- sales
    s('acc', 'US hospital accounts, end of year', '#', 'n0', B([760, 830, 870, 895, 912, 925, 937, 948, 958, 968, 977], [787, 941, 1071, 1181, 1274, 1351, 1417, 1472, 1522, 1566, 1604], [800, 987, 1163, 1322, 1460, 1581, 1686, 1779, 1862, 1933, 1999]),
      ['Hospitals slow new products after a recall or FDA action and rivals get paid more', '692 in June. Added per half: 69, 115, 153, 109. New hospitals take six to eight months. About 204 in 2026, then 154, a fall of 24% as in 2026, down to 38 a year', 'Big hospital groups signed at the end of 2025 open their doors'], AUG+'; '+TAUG, 692)
    s('spa', 'US spine sales per average account, a year', 'US$000', 'n1', B([252, 240, 228, 224, 222, 222, 224, 226, 228, 230, 232], [260, 249, 242, 237, 233, 231, 232, 232, 234, 235, 237], [265, 260, 262, 263, 263, 263, 268, 273, 277, 281, 286]),
      ['New accounts stay small and prices slip', '263 in H1 2026 at a yearly rate, 16% lower than a year before. Rule until 2031: 0.18% lower for each 1% more hospitals, as in the second half of 2025; in the first half of 2026 it was 0.32%. No price rise assumed: the finance chief says growth "is not price-driven"', 'Holds at today\'s 263 until 2031: more surgeons in each hospital make up for small new ones'], AUG+'; my split of spine from foot and ankle', 262.6)
    s('ntap', 'US spine sales lost to rivals with Medicare add-on pay', '%', 'p1', B([0, .04, .07, .07, .05, .05, .05, .05, .05, .05, .05], [0, .02, .03, .02, .01, 0, 0, 0, 0, 0, 0], [0, .01, .01, .01, 0, 0, 0, 0, 0, 0, 0]),
      ['Hospitals that stock a rival for Medicare use it for all patients, and keep it', 'About 9% of US spine sales is exposed; a third of that is lost at the worst point. The extra pay ends after two to three years', 'A tenth of the exposed part'], HFMA+'; AddOn tab')
    s('mdt_s', 'Share of US spine sold through Medtronic', '%', 'p', B([.15]*11, [.15, .15, .15, .145, .14, .14, .135, .135, .13, .13, .13], [.15, .15, .145, .14, .135, .13, .13, .125, .125, .12, .12]), 'My estimate. Under 15% of sales in H1 2023. The CEO says it is "continuously a minority" and grows no faster than the rest', TAUG, MDT)
    s('mdt_k', 'Medtronic sales kept (the five-year contract ends about January 2030)', '%', 'p', B([1, 1]+[.5]*9, [1]*11, [1]*11), ['Half lost from 2028. The conflict exists now: the same sales force also sells Infuse, which won approval for the common lower-back fusion in February 2026 and extra Medicare pay in October', 'Kept and renewed. WhatIf tests a loss from 2028 and from 2030', 'Kept and renewed'], 'Kuros release, 7 Jan 2025')
    s('exs', 'US foot, ankle and trauma surgeons who use it, end of year', '#', 'n0', B([325, 400, 440, 475, 505, 530, 555, 580, 600, 620, 640], [345, 470, 640, 810, 960, 1085, 1190, 1280, 1360, 1430, 1490], [365, 550, 800, 1060, 1300, 1510, 1700, 1870, 2020, 2150, 2260]),
      ['No good trial, few new agents', '291 in June. 1,818 US surgeons do more than 20 foot fusions a year and 3,922 do 60 or more trauma cases. The foot and ankle trial (ASTRA) reads out in October 2028', 'The trial wins and trauma opens'], AUG+', p4; '+JUN, 291)
    s('exk', 'Sales per foot, ankle and trauma surgeon, a year', 'US$000', 'n1', B([45, 46, 45, 45, 45.5, 46, 47, 48, 49, 50, 50], [48, 54, 57, 58, 58, 58, 58.5, 59, 59.5, 60, 60], [50, 56, 62, 64, 67, 70, 73, 76, 79, 82, 85]), 'My estimate: about 44 today against 140 for a spine surgeon. Kuros gives no figure. The CEO says less material goes into a foot, at a lower price', TJUN, 44)
    s('intl', 'Sales outside the US', 'US$m', 'm', B([2.3, 5, 5.4, 5.8, 6.2, 6.6, 7, 7.4, 7.8, 8.2, 8.5], [2.6, 6.3, 9, 11.5, 14, 16.5, 19, 21, 23, 25, 27], [2.7, 6.8, 10.5, 15, 20, 26, 31, 36, 41, 46, 50]), ['Stays small', '2.4 in H1 2026. European approval came in 2026. Management wants 5% to 10% of sales; I stop near 4% to 5%', 'Reaches 5% of sales'], H126+'; '+TJUN, 5.1)
    s('cem_n', 'New settable cement: sales if it is cleared', 'US$m', 'm', B([0, 0, 2, 5, 8, 11, 13, 15, 17, 18, 19], [0, 0, 4, 14, 24, 33, 41, 48, 54, 59, 64], [0, 0, 7, 20, 35, 46, 60, 72, 84, 95, 104]), 'Kuros plans a US launch within two years and an antibiotic version later. US market 489, up 21% a year (iData, quoted by Kuros). Bonesupport sells 132 in the US after ten years', JUN+', p66; '+TJUN)
    # ---- costs
    s('com', 'Agents\' commissions and variable sales pay, % of sales', '%', 'p1', B([.427, .430, .432, .434, .435, .435, .435, .435, .435, .435, .435], [.424, .423, .419, .415, .413, .411, .409, .408, .407, .406, .405], [.424, .422, .418, .414, .410, .407, .405, .403, .401, .400, .399]),
      ['Agents ask for more as rivals pay up', '39.9, 40.9, 39.8, 41.5, 42.4% in the last five halves. The chief executive says "stable, if not slightly downward". Rule: 42.4% today, five points less on foot, trauma and cement sales, none on sales abroad. No other fall. Bonesupport pays 33.6% of its US sales, Kuros about 43.5%', 'The same rule as base. More foot, trauma, cement and sales abroad. No better terms: management gives no source for them'], 'Cost notes; '+TAUG)
    s('cog', 'Making and shipping before tariffs and wear, % of sales', '%', 'p1', B([.090, .096, .096, .095, .094, .094, .094, .094, .094, .094, .094], [.088, .092, .090, .088, .087, .087, .0865, .086, .0855, .085, .085], [.086, .088, .085, .083, .082, .081, .080, .0795, .079, .0785, .078]), 'About 10.0% in 2025 and 8.6% in H1 2026. The second plant in Georgia adds staff in 2027. The company says variable cost is 8% to 10%', H126+'; '+TAUG)
    s('tar', 'US tariffs, % of sales', '%', 'p1', B([.040, .036, .032, .030, .029, .028, .028, .028, .028, .028, .028], [.037, .030, .020, .017, .016, .015, .014, .013, .013, .012, .012], [.034, .022, .013, .010, .009, .009, .008, .008, .008, .008, .008]),
      ['New tariffs stay and raw material pays too', '3.5% in H1 2026; the company says 6 to 8 for the year. The Dutch plant still supplies most of 2027; the US plant takes over from 2028', 'The US plant takes over faster'], H126+'; '+TJUN)
    s('sm', 'Other selling cost, before share pay', 'US$m', 'm', B([14.2, 30, 28, 29, 29.5, 30.5, 31.5, 32.5, 33.5, 34, 35], [14.6, 34.5, 40.5, 47, 52, 57, 61, 64.5, 67, 69.5, 72], [15, 36.5, 46.5, 55.5, 65, 72.5, 79.5, 86, 92, 98.5, 103.5]), ['The board cuts 10% from 2028', 'About 13.4 in H1 2026: own staff, courses, meetings. Rule for the three cost lines: own costs grow 0.77% for each 1% of sales. The record since 2024 is 0.73', 'The record itself: 0.73% for each 1% of sales'], H126)
    s('rd', 'Research and trials, before share pay', 'US$m', 'm', B([7.2, 15.5, 14, 13.5, 13, 13, 13, 13, 13.5, 13.5, 13.5], [7.2, 16.5, 18.5, 20.5, 22, 23.5, 25, 26, 27, 28, 28.5], [7.3, 17.5, 21.5, 24.5, 27, 29.5, 32.5, 35, 36.5, 38, 40]), 'Same rule. 7.2 in H1 2026 with three large trials running, plus the cement', H126)
    s('ga', 'General cost, before share pay and wear', 'US$m', 'm', B([12, 23.5, 21, 21.5, 22, 22.5, 23, 23.5, 24, 24.5, 25], [12, 25, 27, 29, 31.5, 33, 35, 36, 38, 39, 40.5], [12.2, 26, 29.5, 34, 37.5, 41, 44.5, 47, 49.5, 52, 54.5]), 'Same rule. About 12.2 in H1 2026, of which 2.0 for one-off systems work. Social charges on share pay are in here', H126+'; '+TAUG)
    s('one', 'One-off costs (a gain is negative)', 'US$m', 'm', B([1, 10, 3]+[0]*8, [0, -1]+[0]*9, [0, -3.5]+[0]*9), ['A recall or FDA repair work after the late complaint reports', 'Half of a possible tariff refund of about 4, less 1 of quality work. Kuros has booked nothing', 'Most of the refund'], H126+', p21; FDA complaint file')
    s('sbc_pct', 'Share pay, % of sales', '%', 'p1', B([.024, .025, .025, .024, .024, .023, .023, .022, .022, .022, .022], [.024, .024, .023, .022, .021, .020, .020, .020, .020, .020, .020], [.025, .023, .021, .019, .018, .017, .016, .016, .016, .016, .016]), '2.9% in 2025 and 2.2% in H1 2026. Kuros leaves it out of adjusted profit; I count it as a cost', H126)
    # ---- plant, leases, working capital
    s('cx_core', 'Capital spending on plant', 'US$m', 'm', B([8.7, 3, 2.5, 2.5, 2.5, 2.5, 3, 3, 3, 3, 3], [8.7, 3, 3.5, 4.5, 5.5, 6, 6.5, 7, 7.5, 8, 8.5], [9, 4, 7, 8, 9, 10, 11, 12, 13, 14, 14]), 'The company: 15 to 16 in 2026 (6.7 spent by June), then 2 to 3 a year. I add more as sales grow, about 1.6% of sales', TAUG)
    s('dep_core_r', 'Wear of plant, a year', 'CHFm', 'm', fr(B([1.0, 2.6, 2.9, 2.9, 2.8, 2.7, 2.7, 2.8, 2.9, 3, 3], [1.0, 2.7, 3.1, 3.5, 4.0, 4.5, 5.0, 5.5, 6.0, 6.5, 7.0], [1.0, 2.8, 3.5, 4.3, 5.2, 6.2, 7.2, 8.2, 9.2, 10.2, 11.2])), 'Plant of about 18 at the end of 2026 over six to eight years', H126)
    s('cx_rou', 'Lease renewals, counted as spending', 'US$m', 'm', same([0.3, 1.6, 1.7, 1.8, 1.9, 2, 2, 2.1, 2.1, 2.2, 2.2]), 'Keeps the leased space going. Matched by new lease debt', H126)
    s('dep_rou_r', 'Wear of leased space, a year', 'CHFm', 'm', fr(same([.95, 1.8, 1.8, 1.8, 1.9, 1.9, 2, 2, 2.1, 2.1, 2.2])), 'Leased space of 9.6 over about six years', H126)
    s('draw_ls', 'New leases', 'CHFm', 'm', fr(same([0.3, 1.6, 1.7, 1.8, 1.9, 2, 2, 2.1, 2.1, 2.2, 2.2])), 'Same as the renewals', H126); s('repay_ls', 'Lease payments, principal', 'CHFm', 'm', fr(same([.95, 1.7, 1.7, 1.8, 1.9, 2, 2, 2.1, 2.1, 2.2, 2.2])), '0.72 in H1 2026, higher with the new site', H126); s('rate_ls', 'Interest on leases', '%', 'p', [.06]*11, 'My assumption', JUDG)
    s('amort_d', 'Wear of bought intangibles, a year', 'CHFm', 'm', fr(same([1.05, 2.1, 2.0, 1.9, 1.8, 1.6, 1.4, 1.2, 1.0, .7, .4])), '15.2 on the balance sheet; about 1 a half', H126)
    s('ar_pct', 'Receivables, % of sales', '%', 'p1', same([.235, .23, .225, .22, .22, .22, .22, .22, .22, .22, .22]), '25.4% of the last twelve months in June, VAT and accrued income included. The company plans to release some', AUG+', p14')
    s('inv_pct', 'Stock, % of sales', '%', 'p1', same([.13, .128, .125, .12, .12, .12, .12, .12, .12, .12, .12]), '15.1% in June. Two plants need less stock in transit', H126); s('oca_pct', 'Prepaid items, % of sales', '%', 'p1', same([.014]*11), '1.5% in June', H126)
    s('ap_pct', 'Payables and accrued costs, % of sales', '%', 'p1', same([.26, .25, .245, .24, .235, .23, .23, .23, .23, .23, .23]), '24.2% in June and 28.1% in December 2025: commissions of the strong fourth quarter are paid later. With the three lines above, cash ends 2026 near the 19.6 of September', H126)
    s('cl_pct', 'Customer advances', '%', 'p1', [0]*11, 'None', H126); s('ocl_pct', 'Other current liabilities', '%', 'p1', [0]*11, 'None in June', H126); s('cash_yield', 'Interest on cash', '%', 'p1', [.015]*11, 'Cash is split between dollars, euros and francs, which pay little', JUDG)
    s('eq_raise', 'New shares sold, in francs', '$m', 'm', B(*[raise_(n, price) for n in CASES]), ['The board cuts costs instead, but past companies in trouble still grew their count 1.2 times. The same steps as in base', 'No case needs the money. But the share count grew 1.19 times in the five years to 2025 (32.8 to 39.2 million), and 1.2 times is the best fifth of past companies. So about 1.6 million shares a year in 2028 to 2030, at what the case says a share is worth then, or the market price if lower. The cash stays in the company', 'The same record'], 'Kuros annual reports 2021, 2022 and 2025; data/processed/multiple_inputs.json')
    s('px_new', 'Price of the new shares (multiple of today)', 'x', 'n2', {n: pxn(n) for n in CASES}, 'Used in 2028 to 2030 only. The lower of the share price path and what the case says a share is worth then: its value today grown at 10% a year. So a sale of shares creates no value. Checked on the ExitCheck tab', 'shared/MODEL_GUIDE.md, 26 December 2026')
    s('px_index', 'Share price path used when shares are issued (multiple of today)', 'x', 'n2', B(path('Bear'), path('Base'), path('Bull')), 'Rule: half way to the case\'s own line in 2027, on it from 2028. The line is the 2031 price brought back at 10% a year, then on to the 2036 price', JUDG)
    scal = []
    def c(k, lab, u, f, v, why, source=JUDG): scal.append((k, lab, u, f, v, why, source))
    c('prob', 'Chance of this case', '%', 'p', [.30, .40, .30], 'Count of 19 makers of bone and tissue repair products, middle of three cut lines (21 / 37 / 42), then one shift of 10 points from bull to bear. OddsRule tab', 'data/processed/odds_rule.csv'); c('usd', 'US$ per Swiss franc', 'US$', '0.000000', FX, 'The only conversion rate. Sales and costs are entered in US$ and divided by this', 'European Central Bank, 24 Dec 2026, shared/data/raw/ecb_fx.xml')
    c('p_cem', 'Chance the new cement is cleared and sells', '%', 'p', [.35, .65, .85], 'A light 510(k) filing, and the company has 14 of those. Launch dates slip and the first version has no antibiotic', JUN)
    c('wacc', 'Discount rate', '%', 'p', .10, 'US 10-year bond 5.03% plus about 5 points. The cash is in dollars, so this is a dollar rate, and the returns shown are dollar returns. Same in every case: risk sits in the cases', 'US Treasury, 23 Dec 2026'); c('tg', 'Growth after 2036 has faded', '%', 'p', [.015, .025, .03], 'US fusions grow about 2% to 3% a year', JUDG)
    c('tm', 'Operating margin in the long run (after share pay)', '%', 'p', TM, 'Rule: each case\'s own 2036 margin, rounded down', 'Case sheets'); c('ronic', 'Return on new capital after year 10', '%', 'p', [.10, .20, .25], 'Plants are cheap, but receivables and stock take cash', JUDG); c('tax_rate', 'Tax rate', '%', 'p', .23, '25% in H1 2026. Swiss 19.3%, Dutch 25.8%, US 21% plus states', AR25+', p112')
    c('nol0', 'Old tax losses I expect to use', '$m', 'm', [round(x/FX, 3) for x in (10, 25, 45)], '66.1 in all, but 42.1 of it lapses in 2030 and sits in Switzerland', AR25+', p113'); c('nol_lim', 'Share of profit that old losses can offset', '%', 'p', .30, 'My guess at the share of profit taxed in Switzerland and the Netherlands', JUDG)
    c('dep_cogs', 'Share of plant wear in cost of sales', '%', 'p', .5, '2.1 of 3.4 of all wear sat in cost of sales in 2025', AR25); c('am_cogs', 'Share of intangible wear in cost of sales', '%', 'p', .62, 'Same', AR25); c('sbc_cogs', 'Share of share pay in cost of sales', '%', 'p', 0, 'Not disclosed; small', JUDG); c('sbc_rnd', 'Share of share pay in research', '%', 'p', .15, 'Not disclosed; my guess', JUDG)
    c('min_cash', 'Least cash before the model issues shares', '$m', 'm', round(8/FX, 3), 'Under two weeks of sales. The bridge loan of 12.4 stands behind it', AUG+', p14'); c('other_claims', 'Other claims', '$m', 'm', 0, 'None. The US$3.58m on the balance sheet for XOMA is only paid if Kuros first receives milestones on a sold drug', AR25+', note 26')
    c('exit_metric', 'Exit multiple basis (1 = EBITDA before share pay, 2 = sales)', '#', 'i', [2, 1, 1], 'Bear earns too little for an EBITDA multiple to mean much'); r5 = 'Rule of 26 December 2026 (ExitCheck tab): one formula from past prices, lowered by a fifth because listed bone companies sell at 0.53 of it. Base 4.38 and bull 5.34 times sales, turned into EBITDA before share pay with the margin of the case. Peers alone would give 2.2 and 3.9. Bear is priced on sales'; r5s = 'Rule of 26 December 2026: 0.8 of the formula at the growth and margins of the bear, lowered by the same fifth. The slow peers sell at 1.49. Base and bull are priced on EBITDA'; r10 = 'The same formula with growth and margins of 2036. It moves only the ten-year return'; XT = 'ExitCheck tab; data/processed/multiple_inputs.json; '+COMPS
    c('exit_eb5', 'Year-5 EV / EBITDA', 'x', 'x', EXIT['eb5'], r5, XT); c('exit_s5', 'Year-5 EV / sales (bear only)', 'x', 'x', EXIT['s5'], r5s, XT); c('exit_eb10', 'Year-10 EV / EBITDA', 'x', 'x', EXIT['eb10'], r10, XT); c('exit_s10', 'Year-10 EV / sales (bear only)', 'x', 'x', EXIT['s10'], r10, XT); c('div_ps', 'Dividends per share', 'CHF', 'n2', 0, 'None')
    c('prem', 'Premium a buyer pays', '%', 'p', .30, 'Stryker paid 41% for Orthovita in 2011. I use less because one known case is thin evidence', 'Stryker release, 16 May 2011'); c('w_dcf', 'Weight: cash flows', '%', 'p', .40, 'Equal weight with the year-5 price'); c('w_exit', 'Weight: year-5 price', '%', 'p', .40, 'As above'); c('w_cust', 'Weight: sale of the company', '%', 'p', .20, 'Seven of 19 similar companies were bought or merged within five years (37%), one of them without a premium. Medtronic would face a review and a 24.8% holder has a say', 'Deals tab')
    D = lambda k, lab, f, u='US$m', fmt='m', **kw: Row(k, lab, u, fmt, d=f, **kw)
    rows = ['US hospitals and surgeons (US$)', D('acc_avg', 'Average US accounts', '=({acc<}+{acc})/2', '#', 'n0'), D('spu', 'US spine sales', '={acc_avg}*{spa}*(1-{ntap})/1000', d0='={acc_avg}*{spa}*(1-{ntap})/1000/2'), D('mdu', 'of which through Medtronic', '={spu}*{mdt_s}*{mdt_k}'), D('owu', 'of which through other agents', '={spu}*(1-{mdt_s})'),
            D('fau', 'US foot, ankle and trauma sales', '=({exs<}+{exs})/2*{exk}/1000', d0='=({exs<}+{exs})/2*{exk}/1000/2'), D('ceu', 'New cement, after its odds', '={cem_n}*{s.p_cem}'), D('allu', 'All sales, US$', '={mdu}+{owu}+{fau}+{ceu}+{intl}', bold=True),
            'The same in Swiss francs', D('rev_own_d', 'US spine through independent agents', '={owu}/{s.usd}', '$m'), D('rev_mdt_d', 'US spine through Medtronic', '={mdu}/{s.usd}', '$m'), D('rev_fat_d', 'US foot, ankle and trauma', '={fau}/{s.usd}', '$m'), D('rev_cem_d', 'New cement', '={ceu}/{s.usd}', '$m'), D('rev_int_d', 'Outside the US', '={intl}/{s.usd}', '$m'),
            *[D(k+'_c', lab+', in francs', '={%s}/{s.usd}' % k, '$m') for k, lab in (('sm', 'Other selling cost'), ('rd', 'Research and trials'), ('ga', 'General cost'), ('one', 'One-off costs'))], D('capex_core_d', 'Plant spending, in francs', '={cx_core}/{s.usd}', '$m'), D('capex_rou_d', 'Lease renewals, in francs', '={cx_rou}/{s.usd}', '$m'),
            'Numbers for the memo (first column only)', *[Row('z_'+k, k, 'x', 'n2', d='=0', d0='=0', agg=None) for k in XKEYS]]
    costs = [('cog', 'Making and shipping', 'cogs', None, 'cog', None), ('tar', 'US tariffs', 'cogs', None, 'tar', None), ('com', 'Commissions', 'sga', None, 'com', None), ('smo', 'Other selling cost', 'sga', None, None, 'sm_c'), ('gen', 'General cost', 'sga', None, None, 'ga_c'), ('res', 'Research and trials', 'rnd', None, None, 'rd_c'), ('one', 'One-off costs', 'other', None, None, 'one_c')]
    y25, h1, h25 = H['A']['2025-12-31'], H['Q']['2026-06-30'], H['Q']['2025-06-30']; tt = lambda k: y25[k]+h1[k]-h25[k]; ebit4 = tt('rev')-tt('cogs')-tt('rnd')-tt('sga')-tt('other_opex'); f = lambda x: x/FX
    Q = lambda k, y: '{%s@fy%d}' % (k, y)
    return dict(ticker='KURN', name='Kuros Biosciences', cur='CHF', gaap='IFRS', ppy=2, stub=1, last_actual='2026-06-30', price=price, price_date=date, price_src='SIX close, shared/data/raw/px_KURN.json', fy_label=lambda d: f'FY{d:%y}', xkeys=XKEYS, usd_hist=U,
        segments=[('own', 'US spine, independent agents'), ('mdt', 'US spine, Medtronic'), ('fat', 'US foot, ankle and trauma'), ('cem', 'New cement, after odds'), ('int', 'Outside the US')], hist=H, sources=src,
        inputs_note=f'MONEY. Sales and costs are entered in US$ (the money of the accounts) and turned into Swiss francs once, at {FX:.6f} US$ per franc (European Central Bank, 24 December 2026). Values, prices and statements are in francs. The FY26 column holds only the second half; accounts and surgeons are year-end counts, and sales per account and per surgeon are yearly rates.',
        ppe_classes=[('core', 'Plant and equipment', 'straight'), ('rou', 'Leased space', 'straight')], debt=[('ls', 'Leases')],
        globals=[('open_ppe_core', 'Opening plant', '$m', round(f(raw('H1 2026')['ppe']-9.595), 4), 'm', 'Balance sheet 30 June 2026: US$9.819m', H126), ('open_ppe_rou', 'Opening leased space', '$m', round(f(9.595), 4), 'm', 'Balance sheet 30 June 2026: US$9.595m', H126), ('open_debt_ls', 'Opening leases owed', '$m', round(q['debt'], 4), 'm', 'Balance sheet 30 June 2026: US$10.067m', H126)],
        scalars=scal, series=ser, qinputs=[], driver_rows=rows, costs=costs,
        shares=dict(basic=[('Shares issued, SIX Swiss Exchange, read 26 December 2026', 39.83217, '2026-12-26', SIXN)], options=[*[(f'Options at CHF {k:.2f}', n, k, AR25+', p46'+(', less those used in 2026' if k < 7 else '')) for k, n in STRIKES], ('Share units', .378034, 0, AR25+', less those used in H1 2026'), ('CEO performance units', .1, 0, 'AGM minutes, 15 April 2026')],
            notes=['Strikes: 2025 report, page 46 (two pairs of lines share a strike). This tab takes them at today\'s price. The case sheets take them at each case\'s own share price in each later year.', 'Options and units are the counts at the end of 2025 (2,247,300 and 540,199) less the 677,242 turned into shares in 2026, which the exchange\'s count already holds: 303,859 in the first half (about 162,165 units and 141,694 options) and 373,383 since June, all taken off the options. SIX notices show 135,520 of these. The rest is my estimate. New grants in 2026 are not published.', 'Room for 5.43m more shares exists on paper. The CashAndShares tab lists all of it.', 'StockAnalysis shows 39.83m shares. I use the company\'s June figure plus everything above.']),
        case_story=STORY, val_note='Cash flows and a year-5 price weigh 40% each. A 20% weight goes to a sale of the company at a premium to the case\'s own price. Share pay is treated as a cash cost. All values in Swiss francs at one fixed rate.', verdict=VERDICT, custom_note='A buyer pays the case\'s own share price at the end of 2029 plus a premium, discounted to today',
        custom_value=lambda m, si: f"={m.G['price']}*{L(m.col['fy', 3])}${m.pos['px_index']}*(1+$D${m.sr['prem']})/(1+$D${m.sr['wacc']})^((${L(m.col['fy', 3])}$5-{m.G['valdate']})/365.25)",
        extra_tabs={'SalesDrivers': first(drivers_tab), 'Ceiling': ceiling, 'AddOn': addon, 'TrueProfit': bridge, 'CashAndShares': claims, 'ExitCheck': exit_tab, 'Deals': deals, 'GrowthTest': growth, 'OddsRule': odds_rule, 'BigIdea': late(big_idea), 'WhatIf': late(whatif)},
        frontier=dict(title='MagnetOs becomes the standard bone graft everywhere', story='A material that steers the immune system to regrow bone takes the place of the patient\'s own bone in the spine, the foot, broken bones and, as a cement, in bone holes. Sales build on the BigIdea tab.', rev=f'=BigIdea!E10/{FX:.6f}', rev_why='In francs. 20% of US spine grafts (Infuse has about 23% today), 30% of foot and ankle, 20% of trauma and cement in 2036. Market sizes are iData figures quoted by Kuros', margin=.29, margin_why='Above the bull: plants and trials are spread over more sales', mult=12.5, mult_why='About 11 times EBITDA, as in the bull case in 2036', net_cash=f'=BigIdea!E13/{FX:.6f}', net_cash_why='As in the bull case', shares='=BigIdea!E14', shares_why='As in the bull case', notes=['It passes the size rule (at least 1.5 times the bull), but it is NOT counted in my value or in either buying range. None of the 19 makers in the odds list grew 27% a year for ten years from this size (NuVasive came closest, 21% a year from 154 in 2007 to 1,027 in 2017), so its odds have no source. The effect of counting it at 3% is on the WhatIf tab and in the memo.']),
        reverse=dict(m0=round(ebit4/tt('rev'), 3), m0_why='Operating profit of the last four quarters over sales', s2c=2.5, s2c_why='Sales added per franc of new plant and working capital, close to what the base case needs from 2026 to 2036', margins=[.12, .16, .20, .24, .28], verdict=REVERSE),
        peers=peer_rows(), comp_gp=round(tt('rev')-tt('cogs'), 1), comp_ebitda=round(ebit4+tt('da'), 1), comp_src='Last four quarters, after share pay and tariffs',
        comps_note='StockAnalysis, 25 December 2026, each in its own money (Bonesupport in kronor). Multiples do not depend on the money. EBITDA is after share pay.',
        guidance=[('Sales, US$m', 'FY26', 198.6, 204.5, None, '92.354+{allu@fy0}', 'm', 'Raised on 15 October 2026 to growth of 36% to 40%. The published forecast of 218.1 dates from 14 August, is above the top of the guidance, and is stale. I do not use it', Q3R), ('Sales, US$m', 'Q4 26', 56.8, 62.7, None, '{allu@fy0}-49.4', 'm', 'Guidance less the nine months. Needs 15% to 27% more than Q3; the step was 30% in 2024 and 19% in 2025', Q3R), ('Adjusted EBITDA margin, as Kuros counts it', 'FY26', .145, None, None, '(12.536+({ebitda_adj@fq0}+{tar@fy0}*{rev@fq0})*FXX)/(92.354+{allu@fy0})'.replace('FXX', f'{FX:.6f}'), 'p1', 'Before tariffs and share pay. "More than 14.5%"', Q3R),
                  ('Sales, US$m', 'FY27', None, None, None, '{allu@fy1}', 'm', 'No guidance yet; due 3 March 2027. The August forecast of 282 is stale: it starts from a 2026 figure that guidance rules out', 'StockAnalysis, 14 Aug 2026'), ('Sales, US$m', 'FY28', 300, 330, None, '{allu@fy2}', 'm', 'Goal of March 2026, cement included. It needs 21% to 29% growth a year from 2026. Sales per account are falling and Q3 was flat, so my base ends below it', JUN), ('Adjusted EBITDA margin, as Kuros counts it', 'FY28', .20, None, None, '{ebitda_adj@fy2}/{rev@fy2}+{tar@fy2}', 'p1', 'Goal: 20% or more, before tariffs and share pay', JUN), ('Tariffs, US$m', 'FY26', 6, 8, None, '3.262+{tar@fy0}*{allu@fy0}', 'm', 'Company range for the year', TAUG), ('Capital spending on plant, US$m', 'FY26', 15, 16, None, '6.723+{cx_core@fy0}', 'm', 'Company range for the year', TAUG)],
        unit_econ=[('US hospital accounts, end of year', 'n0', '{acc}'), ('US spine sales per average account, US$000', 'n0', '{spa}'), ('All sales, US$m', 'm', '{allu}'), ('Foot, ankle and trauma, % of sales', 'p', '{fau}/{allu}'), ('Commissions, % of sales', 'p1', '{com}'), ('Tariffs, % of sales', 'p1', '{tar}'), ('EBITDA margin after share pay', 'p1', '{ebitda}/{rev}')],
        hist_kpis=[('k_us', 'US sales, US$ millions (2023 in francs)', 'm'), ('k_acc', 'US hospital accounts (read from a chart, within 2%)', 'n0'), ('k_spa', 'US sales per average account, US$000 in the half', 'n0'), ('k_use', 'US spine surgeons who use it', 'p'), ('k_com', 'Commissions, % of sales', 'p1')],
        summary_notes=[f'All francs here are US$ divided by {FX:.6f}. The accounts for 2023 were published in francs and are shown as published, so growth from 2023 to 2024 is distorted: it was 132% in dollars.', 'The split of US sales into spine, Medtronic, and foot and ankle is my estimate. Kuros gives only sales by place.', 'Debt is leases. Plant includes leased space. Interest income includes currency results and the small result of a stopped drug project.', 'Cost of sales in 2024 includes a write-down of 5.75 (US$).', 'Diluted share averages other than 2025 are my estimates.'])
TM = [.09, .19, .26]
EXIT = dict(eb5=[8, 21.51, 21.44], s5=[2.65, 3, 5], eb10=[8, 17.83, 16.96], s10=[2.67, 3, 4])
STORY = {'Bear': 'One thing goes wrong in 2027: a recall, FDA action after the late complaint reports, or a weak trial. Hospitals hold back, rivals with extra Medicare pay move in, and agents ask for more. Growth stops as it did for Vitoss. Half of the Medtronic sales go from 2028, because the same people also sell Infuse. The board cuts costs by a tenth.',
         'Base': 'The second half of 2026 lands at the low end of guidance. New hospitals keep coming, but each brings less. Rivals\' extra pay costs a few points for three years. Foot and ankle and a new cement add a fifth of sales by 2031. Sales pass US$400 million in 2031, two years after the company\'s hopes. Commissions come down slowly and the US plant cuts tariffs.',
         'Bull': 'The next trial repeats the first. Large hospital groups open up, each hospital holds what it buys, and foot, ankle and trauma become a second business. MagnetOs becomes the second-best-selling graft in the US, at more than half of what Infuse sells today.'}
VERDICT = 'Buy more'
REVERSE = ['With an operating margin of 20% in year ten, the price needs sales to grow about 16% a year for ten years. With 24% it needs about 14%.', 'My base case grows about 12% a year and ends with a margin of 20%. So the price asks for more than my base and less than my bull.', 'Of the similar makers with a ten-year record, only NuVasive (21% a year, 2007 to 2017) and Globus (18%) grew that fast from this size. Both sell whole spine systems. The three that sold mainly bone grafts (Orthovita, Osteotech, Xtant) stalled or shrank.']
