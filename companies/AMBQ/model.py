"""Ambiq Micro (AMBQ) model configuration. All money in US$ millions. Sources: data/research.md, data/processed/facts.csv, SEC XBRL."""
import csv, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'shared/scripts'))
from modelkit import Row, CASES, L
from std import standard
import market, fair_multiple
P = Path(__file__).parent/'data/processed'
FACT = {r['id']: r for r in csv.DictReader(open(P/'facts.csv'))}
fv = lambda k: float(FACT[k]['value'])
SEC = 'https://www.sec.gov/Archives/edgar/data/1500412/'
S10Q = SEC+'000119312526455152/ambq-20260930.htm'
R9 = SEC+'000119312526455152/R9.htm (customer and country note)'
S10K = SEC+'000119312526094004/ambq-20251231.htm'
PR3 = SEC+'000119312526454445/ambq-ex99_1.htm'
PJUN = SEC+'000119312526281376/d152097d424b4.htm'
PJAN = SEC+'000119312526021460/d62272d424b4.htm'
DRAFT = SEC+'000095012325001897/filename1.htm'
Q = 'https://s206.q4cdn.com/849744944/files/doc_financials/'
CALL1 = Q+'2026/q1/Ambiq-1Q26-Earnings-Call-Transcript.pdf'
CALL2 = Q+'2026/q2/Transcript-Ambiq-Micro-s-Second-Quarter-2026-Financial-Results.pdf'
CALL3 = 'https://www.earningswhispers.com/transcript/AMBQ/Q32026 (secondary transcript)'
BOM = 'https://electronics360.globalspec.com/article/23159/techinsights-teardown-whoop-5-0 (TechInsights; search summary only, page refused access)'
OMDIA = 'https://gadgetsandwearables.com/2026/12/03/fitbit-air-screenless-fitness-tracker-shipments-q3-2026/ (Omdia, secondary)'
IDC = 'https://sahha.ai/blog/wearable-market-splitting-in-two-2026/ (IDC July 2026, secondary)'
CPT = 'https://the5krunner.com/2026/09/09/smartwatch-shipments-q2-2026/ (Counterpoint, secondary; search extract)'
OMDB = 'https://magica.com/news/fitbit-air-outpaces-whoop-q3-2026-screenless-band-shipments (Omdia estimate, secondary)'
OMDS = 'https://www.nasdaq.com/press-release/omdia-wearable-shipments-fall-2-consumers-shift-screenless-trackers-and-advanced (Omdia, Q2 2026 shares)'
OMD3 = 'https://omdia.tech.informa.com/pr/2026/dec/global-wearable-band-shipments-rebound-in-3q26-as-asps-hit-record-highs'
Q2Q = 'https://www.boardroomalpha.com/sec/ambq-10-q-2026-08-11-0001193125-26-344145'
COW1 = 'https://www.sec.gov/Archives/edgar/data/1395848/000104746920001880/a2241169zdefm14a.htm (Cowen, Adesto proxy 2020)'
COW2 = 'https://www.sec.gov/Archives/edgar/data/0001001426/000119312515360289/d47601ddefm14a.htm (Cowen, Pericom proxy 2015)'
SAMP = 'data/sample.csv (41 chip companies from SEC XBRL yearly tables)'
GTEAR = 'https://www.garminnews.com/garmin-fenix-9-pro-teardown-reveals-new-ambiq-apollo510-chip-618mah-battery-and-more/ (secondary)'
XRING = 'https://www.notebookcheck.net/Xiaomi-refreshes-Watch-S4-smartwatch-with-new-Xring-T1-in-house-chipset-to-celebrate-15th-anniversary.1022392.0.html (secondary)'
ETH = 'https://arxiv.org/pdf/2306.00001'
IDCG = 'https://www.idc.com/resource-center/blog/smart-glasses-surge-the-xr-market-is-rewriting-its-own-rules/'
WM1 = 'https://www.whoop.com/ae/en/press-center/whoop-announces-series-g-funding/ (search extract)'
WM2 = 'https://www.fiercehealthcare.com/health-tech/hlth-2026-how-whoop-aims-play-bigger-role-healthcare (search extract)'
FMPS = 'FMP statements for AMBQ (secondary; the prospectus pages that hold them could not be read)'
SA = 'StockAnalysis statistics pages, read 2026-12-24 (secondary), see Comps'
JUDG = 'Judgment'

# ---- Whoop: bands shipped and chips bought, millions, FY26 to FY36. Stock at the end of a year = stock before + bought - bands
W_B = {'Bear': [2.8, 2.8, 2.8, 2.6, 2.5, 2.4, 2.4, 2.4, 2.4, 2.4, 2.4], 'Base': [2.8, 3.9, 4.9, 5.6, 6.2, 6.6, 6.9, 7.1, 7.3, 7.5, 7.6], 'Bull': [2.8, 5.0, 7.0, 8.7, 10.0, 11.0, 11.4, 11.7, 12.0, 12.2, 12.4]}
W_C = {'Bear': [11.61, 1.0, .6, .6, 1.1, 2.4, 2.4, 2.4, 2.4, 2.4, 2.4], 'Base': [11.61, 8.0, 2.3, 2.3, 2.3, 6.8, 7.0, 7.2, 7.4, 7.5, 7.6], 'Bull': [11.61, 9.5, 4.5, 4.5, 8.4, 11.5, 11.6, 11.8, 12.1, 12.3, 12.5]}
W_G = {n: [0]+[round(b/a-1, 4) for a, b in zip(v, v[1:])] for n, v in W_C.items()}

def history():
    H, src = standard('AMBQ', {'intangibles': ['IntangibleAssetsNetIncludingGoodwill']})
    A, Qr = H['A'], H['Q']
    # ---- cash flow: XBRL tags only licence purchases, so take plant and licences together as minus investing cash flow (the filings show nothing else in it)
    for X in (A, Qr):
        for o in X.values():
            if 'cfi_oth' in o: o['capex'], o['cfi_oth'] = -o['cfi_oth'], 0.0
            if o.get('ppe') is not None and 'intang' in o: o['ppe'] += o['intang']; o['intang'] = 0.0      # licences and software sit with plant
    # ---- the 102.672 of IPO money arrived in Q3 25; the year-end tag puts it in Q4
    Qr['2025-09-30']['equity_iss'] = 102.672; Qr['2025-09-30']['cff_oth'] -= 102.672; Qr['2025-12-31']['equity_iss'] = 0.0; Qr['2025-12-31']['cff_oth'] += 102.672
    # ---- Q1 25 balance sheet was never in a 10-Q
    Qr['2025-03-31'].update(cash=61.418, ar=4.056, inv=15.294, oca=2.502, ppe=5.093+10.883, intang=0.0, goodwill=0.0, onca=.049, assets_rep=99.295, ap=5.911+8.359, cl=0.0, debt=0.0, ocl=.579, oncl=.526+5.487, equity=78.433)
    # ---- FY2023 is not in XBRL
    A['2023-12-31'] = dict(rev=65.537, cogs=46.096, rnd=44.020, sga=26.743, other_opex=0.0, ebit_rep=-51.322, int_exp=0.0, int_inc=1.020, tax=.030, ni_rep=-50.332, da=7.716, sbc=2.623, shares_wtd=None,
        cfo=-26.958, capex=3.021, acq=0.0, cfi_oth=0.0, equity_iss=0.0, cff_oth=31.774, fx=-.254, dcash_rep=1.541,
        cash=27.321, ar=12.275, inv=21.477, oca=2.789, ppe=2.973+5.557, intang=0.0, goodwill=0.0, onca=.040, assets_rep=72.432, ap=2.410+8.149, cl=0.0, debt=0.0, ocl=.804+1.554, oncl=.219+.163, equity=59.133)
    for k in list(A):
        if k < '2023': del A[k]
    for k in list(Qr):
        if k < '2024-12-31': del Qr[k]
    # ---- sales by customer. Shares are reported; the filings name the customers for Q3 2025 and then follow 'these same' customers
    S = lambda g, o, w, c, t: dict(seg_gar=g, seg_goo=o, seg_who=w, seg_chn=c, seg_oth=t-g-o-w-c)
    seg = {'A': {'2023-12-31': S(0, .13*65.537, 0, 43.1, 65.537), '2024-12-31': S(.24*76.067, .21*76.067, 0, 38.02, 76.067)}, 'Q': {}}
    t = Qr['2024-12-31']['rev']; seg['Q']['2024-12-31'] = S(.24*t, .21*t, 0, .50*t, t)
    nine = [0.0]*4
    for e, q in (('2025-03-31', 'Q1_2025'), ('2025-06-30', 'Q2_2025'), ('2025-09-30', 'Q3_2025'), ('2026-03-31', 'Q1_2026'), ('2026-06-30', 'Q2_2026'), ('2026-09-30', 'Q3_2026')):
        t = Qr[e]['rev']; v = [fv(f'cq_{n}_{q}')/100*t for n in ('garmin', 'google', 'whoop')]+[fv(f'geo_cn_{q}')]
        seg['Q'][e] = S(*v, t)
        if e < '2026': nine = [a+b for a, b in zip(nine, v)]
    t = A['2025-12-31']['rev']; full = [.356*t, .29*t, .20*t, fv('geo_cn_FY2025')]; seg['A']['2025-12-31'] = S(*full, t)
    seg['Q']['2025-12-31'] = S(*[a-b for a, b in zip(full, nine)], Qr['2025-12-31']['rev'])
    for fr, X in (('A', A), ('Q', Qr)):
        for e, o in X.items():
            o.update(seg[fr][e]); o['k_cn'] = seg[fr][e]['seg_chn']/o['rev']
            if seg[fr][e]['seg_gar']: o['k_top'] = (o['seg_gar']+o['seg_goo']+o['seg_who'])/o['rev']
    for y, u, ai in (('2024', 42, .40), ('2025', 26, .80)): A[f'{y}-12-31'].update(k_un=u, k_asp=A[f'{y}-12-31']['rev']/u, k_ai=ai)
    src = [s for s in src if s[2] >= ('2023' if s[1] == 'A' else '2024-12-31')]
    src += [('FY2023 statements and the March 2025 balance sheet', '', '', '', '', 'secondary', FMPS, '2026-12-24'), ('Whoop members: over 2.5 million (March 2026), 3.5 million going to 4 million (autumn 2026)', '', '', '', '', 'secondary', WM1+' ; '+WM2, '2026-12-24'), ('Garmin 5.6% of smartwatch shipments, Q2 2026', '', '', '5.6%', '', 'secondary', CPT, '2026-12-24')]
    for k, r in FACT.items(): src.append((r['description'], '', r['period_or_asof'], r['value']+' '+r['unit'], k, r['type'], r['source_url'], '2026-12-24'))
    return H, src

CU = [('gar', 'Garmin'), ('goo', 'Google'), ('who', 'Whoop'), ('chn', 'Customers based in China'), ('ow', 'Other wearables (incl. the fourth customer)')]

def chips(m, ws):
    m.title('ChipsAndPrice', 'Chips, price per chip, and how long price can keep rising', 'Live links to the case sheets. The company reports no chips or prices by customer. Total chips are reported for 2024 and 2025 only. The split is my estimate, built from a price ladder.')
    r = 3; m.head(ws, r, ['History (company, chips are "over" figures)', '2024', '2025']); r += 1
    for lab, a, b, f in [('Chips shipped, millions', 42, 26, 'm'), ('Sales, $m', fv('rev_FY2024'), fv('rev_FY2025'), 'm')]: m.put(ws, r, 1, lab); m.put(ws, r, 2, a, f, '0000FF'); m.put(ws, r, 3, b, f, '0000FF'); m.put(ws, r, 4, f'=C{r}/B{r}-1', 'p'); r += 1
    m.put(ws, r, 1, 'Sales per chip, $'); m.put(ws, r, 2, f'=B{r-1}/B{r-2}', 'n2'); m.put(ws, r, 3, f'=C{r-1}/C{r-2}', 'n2'); m.put(ws, r, 4, f'=C{r}/B{r}-1', 'p'); r += 1
    m.put(ws, r, 1, 'Why 2025 jumped: cheap chips for Chinese brands left. China fell from 50% to 8.6% of sales. That can happen only once.', italic=True); r += 2; W = m.chipcells = {}
    for n in CASES:
        m.head(ws, r, [f'{n} case: chips, millions (FY26 is the full year)']+list(m.fyl)); r0 = r
        for k, lab in CU:
            r += 1; m.put(ws, r, 1, lab)
            for y in range(m.Y): m.put(ws, r, 2+y, '='+m.ref(n, 'u_'+k, 'fy', y), 'm')
        r += 1; tot = r; m.put(ws, r, 1, 'Total chips in wearables', bold=True)
        for y in range(m.Y): m.put(ws, r, 2+y, f'=SUM({L(2+y)}{r0+1}:{L(2+y)}{r-1})', 'm', bold=True)
        r += 1; m.put(ws, r, 1, 'As share of all watches, bands and rings (204.8 million in 2026, IDC, held flat)')
        for y in range(m.Y): m.put(ws, r, 2+y, f'={L(2+y)}{tot}/204.8', 'p')
        r += 1; m.head(ws, r, ['Average price per chip, $']+list(m.fyl)); r1 = r
        for k, lab in CU:
            r += 1; m.put(ws, r, 1, lab)
            for y in range(m.Y): m.put(ws, r, 2+y, '='+m.ref(n, 'p_'+k, 'fy', y), 'n2')
        r += 1; m.put(ws, r, 1, 'Average', bold=True); W[n] = (tot, r)
        for y in range(m.Y): C = L(2+y); m.put(ws, r, 2+y, f'=SUMPRODUCT({C}{r0+1}:{C}{r0+5},{C}{r1+1}:{C}{r1+5})/{C}{tot}', 'n2', bold=True)
        r += 2
    m.sec(ws, r, 'How much of this market is open to Ambiq?', 12)
    for lab, v, f, w in [('Huawei, Xiaomi, Apple and Samsung: share of all bands, Q2 2026', .57, 'p', '18% + 17% + 16% + 6%. Huawei, Xiaomi and Apple use their own chips in some or all models. Samsung did until July 2026, when its new watches moved to Qualcomm (https://koreatimes.co.kr/business/tech-science/20260723/samsung-drops-exynos-for-galaxy-watch-turns-to-qualcomm). '+OMDS), ('Open to Ambiq', f'=1-B{r+1}', 'p', 'Garmin 6%, all others 38% (rounded)'),
                         ('Ambiq share by chips, 2024', '=42/204.8', 'p', 'Company count against a flat market'), ('2025', '=26/204.8', 'p', ''), ('2026', f"=B{W['Base'][0]}/204.8", 'p', 'My estimate. The jump of about ten points in one year is the fastest I can find for a chip maker here. Part of it is Whoop buying ahead, and the rest wins back what left in 2025'),
                         ('2026 without Whoop\'s extra chips', f"=(B{W['Base'][0]}-{W_C['Base'][0]-W_B['Base'][0]:.2f})/204.8", 'p', 'Real use'), ('Bull FY31 as part of the open market', f"=G{W['Bull'][0]}/204.8/B{r+2}", 'p', ''), ('Bull FY36 as part of the open market', f"=L{W['Bull'][0]}/204.8/B{r+2}", 'p', 'Four fifths. I found no published chip share for a rival in this market, so this is a ceiling I set, not one I measured')]:
        r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 2, v, f, None if isinstance(v, str) else '0000FF'); m.put(ws, r, 3, w)
    r += 2; m.sec(ws, r, 'How long can price keep rising? Same chips as FY26, only the mix changes', 12); r += 1; t0, a0 = W['Base']; S = lambda k: f"Base!$D${m.sr[k]}"
    m.head(ws, r, ['Step', 'Average price, $', 'Against FY26', 'What it means'])
    for lab, f, w in [('FY26 mix', f'=B{a0}', 'About 31% of chips are Apollo5 by my estimate'),
                      ('Every wearable chip is Apollo5, at today\'s price', f"={S('p5')}", 'The end of the current upgrade. After this, price rises only with a new family'),
                      ('Half Apollo5, half Atomiq, at today\'s ladder', f"=.5*{S('p5')}+.5*{S('p6')}", 'Needs Atomiq to win half of all sockets. It sells from 2028'),
                      ('Same, after ten years of 3% a year price cuts', f"=(.5*{S('p5')}+.5*{S('p6')})*.97^10", 'Chip prices fall for the same part. Upgrades must outrun this'),
                      ('Base case, FY36', f'=L{a0}', ''), ('Bull case, FY36', f"=L{W['Bull'][1]}", '')]:
        r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 2, f, 'n2'); m.put(ws, r, 3, f'=B{r}/B{a0}-1', 'p'); m.put(ws, r, 4, w)
    r += 2; m.sec(ws, r, 'Cross-check: does each customer\'s chip count make sense? (FY26)', 12); r += 1; m.head(ws, r, ['Customer', 'Chips, m', 'Devices, m', 'Chips per device', 'Evidence'])
    for k, d, w in [('gar', '=.056*159.7', 'Counterpoint gave Garmin 5.6% of smartwatches in Q2 2026; IDC expects 159.7m in 2026. So nearly every Garmin watch already holds an Ambiq chip. Later growth must come mostly from price. '+CPT), ('goo', '=1.7*4', 'Q3 2026 band shipments of 1.7m, times four. Pixel Watches come on top and are not counted. '+OMDIA), ('who', '=.7*4', 'Q3 2026 estimate of 0.7m, times four. See StockCheck. '+OMDB)]:
        r += 1; m.put(ws, r, 1, dict(CU)[k]); m.put(ws, r, 2, '='+m.ref('Base', 'u_'+k, 'fy', 0), 'm'); m.put(ws, r, 3, d, 'm'); m.put(ws, r, 4, f'=B{r}/C{r}', 'n2'); m.put(ws, r, 5, w)
    r += 2; m.sec(ws, r, 'Cross-check: share of the wider market', 12); r += 1; m.head(ws, r, ['']+list(m.fyl))
    for n in CASES:
        r += 1; m.put(ws, r, 1, f'{n}: all sales as share of Gartner\'s edge AI processor market (27.2 billion in 2030; 8% a year growth after that is mine)')
        for y in range(1, m.Y): m.put(ws, r, 2+y, f"={m.ref(n,'rev','fy',y)}/({m.ref(n,'nw_m','fy',y)}*27.2/17.3)", 'p')
    ws.column_dimensions['A'].width = 74
    for c in range(2, 13): ws.column_dimensions[L(c)].width = 13

def stock(m, ws):
    m.title('StockCheck', 'Does Whoop buy more chips than it needs?', 'Known facts and outside estimates side by side. No motive is claimed.')
    m.head(ws, 4, ['Item', 'Value', 'Note'])
    R = [('Sales to this customer, nine months 2026, $m', f"={fv('cusd_whoop_9M_2026')}", 'm', 'Reported share of 23.7% times reported sales. The filing prints no name, but it follows the customer that the January 2026 prospectus names. '+R9),
         ('Price per chip in a teardown, $', 2.67, 'n2', BOM), ('Chips that buys, millions', '=B5/B6', 'm', ''),
         ('Bands shipped in Q3 2026, millions', .7, 'm', OMDB), ('Bands in nine months if every quarter matched Q3, millions', '=B8*3', 'm', 'Generous: Whoop has been growing'),
         ('Chips bought for each band shipped', '=B7/B9', 'n2', 'About four'),
         ('Whoop members added in nine months, millions', '=3.5-2.5', 'm', 'Over 2.5m in March 2026, 3.5m in the autumn. '+WM1+' ; '+WM2+'. Members are not bands, but this fits 0.7m bands a quarter, not 2.9m'),
         ('Chips beyond bands shipped, millions', '=B7-B9', 'm', 'If the teardown price and the band count are both right'), ('The same in $m', '=B12*B6', 'm', ''), ('Quarters of use at 0.7m bands a quarter', '=B12/B8', 'm', ''),
         ('Yearly sales if purchases fell to bands shipped, $m', '=B8*4*B6', 'm', 'Against about 31 in FY26'), ('Price per band if there is no stock, $', '=B5/B9', 'n2', 'What Whoop would have to pay for each band')]
    r = 4
    for lab, v, f, w in R: r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 2, v, f, None if isinstance(v, str) else '0000FF'); m.put(ws, r, 3, w)
    r += 2; m.sec(ws, r, 'What could explain it, and what I found', 3)
    for a, b in [('The customer is not Whoop', 'Close to ruled out. The January 2026 prospectus names Garmin, Google and Whoop as the customers above 10% in Q3 2025. The 2026 filings say "these same" end customers. In Q2 2026 they were 28.9%, 24.4% and 24.2%, against 32.7%, 11.5% and 38.1% a year before. That order fits only Google, Whoop, Garmin. '+PJAN+' ; '+Q2Q+' ; '+R9), ('Whoop pays far more than $2.67', 'The 2.67 is an outside estimate of value, seen only in a search summary. A price near 11 dollars would be about four times the average the company earned per chip in 2025'),
                 ('Shipment estimates are too low', 'Member growth supports the low figure'), ('Chips are bought ahead of sales', 'Management says stock is lean and demand reflects real use (Q2 and Q3 2026 calls). It speaks of all customers, not of this one'), ('More than one chip per band, or other products', 'No evidence found')]: r += 1; m.put(ws, r, 1, a); m.put(ws, r, 3, b)
    r += 2; m.sec(ws, r, 'Stock count in each case: every case works the extra chips off', 13)
    r += 1; m.put(ws, r, 1, 'Bands: Whoop had 0.7m of the screenless bands in Q3 2026 against 1.1m for Fitbit Air. Omdia expects the segment to pass 10m in 2027. Base: about 39% of 10m. Bull: half.'); m.put(ws, r, 3, OMDB+' ; '+OMD3)
    for n in CASES:
        r += 1; m.head(ws, r, [f'{n} case, millions']+list(m.fyl)); b0 = r
        for lab in ('Chips bought', 'Bands shipped', 'Extra chips at year end', 'In years of use', 'Sales to Whoop, $m (first column: Q4 2026 only)'):
            r += 1; m.put(ws, r, 1, lab)
        for y in range(m.Y):
            c = L(2+y); m.put(ws, b0+1, 2+y, '='+m.ref(n, 'u_who', 'fy', y), 'm'); m.put(ws, b0+2, 2+y, W_B[n][y], 'm', '0000FF')
            m.put(ws, b0+3, 2+y, (f'={L(1+y)}{b0+3}+' if y else '=')+f'{c}{b0+1}-{c}{b0+2}', 'm'); m.put(ws, b0+4, 2+y, f'={c}{b0+3}/{c}{b0+2}', 'm'); m.put(ws, b0+5, 2+y, '='+m.ref(n, 'rev_who_d', 'fy', y), 'm')
        r += 1
    ws.column_dimensions['A'].width = 60; ws.column_dimensions['B'].width = 12; ws.column_dimensions['C'].width = 14

IND = fair_multiple.peers(Path(__file__).parent/'data/processed/industry_peers.csv')[0]      # middle of nine chip firms: their price against the same formula
def exittest(m, ws):
    m.title('ExitTest', 'Does each exit multiple fit the cash flows that follow it?', 'Live. Top: what the later cash flows of each case support, for comparison only. Below: the formula that sets the multiple in the model (what past companies with this growth and these margins sold for).')
    m.head(ws, 4, ['', *CASES]); lab = ['Sales FY31, $m', 'Value at end FY31 of cash flows FY32 to FY36, $m', 'Value at end FY31 of everything after FY36, $m', 'Own cash flows, times FY31 sales', 'Sale multiple, trailing sales', 'Sales growth over the 2.5 years to a sale', 'Sale, discounted, times FY31 sales', 'Old rule, no longer used: 65% own + 35% sale', 'Used in the model (year 5)', 'Own cash flows at end FY36, times FY36 sales', 'Sale, discounted, times FY36 sales', 'Old rule, no longer used: 65% own + 35% sale', 'Used in the model (year 10)']
    for i, x in enumerate(lab): m.put(ws, 5+i, 1, x, bold=x.startswith('Used'))
    for j, n in enumerate(CASES):
        C = L(2+j); f = lambda k, y: m.ref(n, k, 'fy', y); s = lambda k: f'{n}!$D${m.sr[k]}'; w = s('wacc'); V = lambda k: m.val(n, k)
        F = ['='+f('rev', 5), '='+'+'.join(f'{f("ufcf", 5+k)}/(1+{w})^{k-.5}' for k in range(1, 6)), f'=({V("fade0")}+{V("tv")})/(1+{w})^5', f'=({C}6+{C}7)/{C}5', '='+s('bu_x'), f'=SQRT({f("rev", 7)}*{f("rev", 8)})/{C}5', f'={C}9*{C}10/(1+{w})^2.5', f'=.65*{C}8+.35*{C}11', '='+s('exit_s5'), f'=({V("fade0")}+{V("tv")})/{f("rev", 10)}', f'={C}9*(1+MAX({s("tg")},{V("g0")}))^2.5/(1+{w})^2.5', f'=.65*{C}14+.35*{C}15', '='+s('exit_s10')]
        for i, x in enumerate(F): m.put(ws, 5+i, 2+j, x, 'm0' if i < 3 else 'p' if False else 'n2', bold=i in (8, 12))
    r = 19; m.sec(ws, r, 'The formula: 1.55 x e^(2.4 x growth + 1.5 x (gross margin - 20%) + 1.75 x operating margin)', 8)
    for lab, F in [('Sales growth, FY31', lambda n: f"={m.ref(n,'rev','fy',5)}/{m.ref(n,'rev','fy',4)}-1"), ('Sales growth, FY32', lambda n: f"={m.ref(n,'rev','fy',6)}/{m.ref(n,'rev','fy',5)}-1"), ('Gross margin, all costs counted, FY31', lambda n: f"={m.ref(n,'gp','fy',5)}/{m.ref(n,'rev','fy',5)}"), ('Operating margin after stock pay and depreciation, FY31', lambda n: f"={m.ref(n,'ebit','fy',5)}/{m.ref(n,'rev','fy',5)}")]:
        r += 1; m.put(ws, r, 1, lab); [m.put(ws, r, 2+j, F(n), 'p') for j, n in enumerate(CASES)]
    r += 1; m.put(ws, r, 1, 'Middle of past companies, EV / sales'); cl = lambda x, a, b: f'MIN({b},MAX({a},{x}))'
    for j in range(3): C = L(2+j); m.put(ws, r, 2+j, f"=MIN(12,1.55*EXP(2.4*({cl(C+str(r-4),-.2,.6)}+2*{cl(C+str(r-3),-.2,.6)})/3+1.5*({cl(C+str(r-2),.2,.7)}-0.2)+1.75*{cl(C+str(r-1),0,.3)}))", 'n2')
    r += 1; m.put(ws, r, 1, f'Factor: nine chip firms sell at {IND:.2f} of the formula, to the power one third. Then 0.8 in the bear'); [m.put(ws, r, 2+j, v*IND**(1/3), 'n3', '0000FF') for j, v in enumerate((.8, 1, 1))]
    r += 1; m.put(ws, r, 1, 'Result. The model uses it, rounded', bold=True); [m.put(ws, r, 2+j, f'={L(2+j)}{r-2}*{L(2+j)}{r-1}', 'n2', bold=True) for j in range(3)]
    m.checks.append(('Year-5 sale multiples follow the shared formula, within 0.02', '=AND('+','.join(f"ABS(ExitTest!{L(2+j)}{r}-{n}!$D${m.sr['exit_s5']})<0.02" for j, n in enumerate(CASES))+')'))
    r += 2; m.sec(ws, r, 'What growth after FY31 would justify a higher multiple in the base case?', 8); r += 1; G = [.06, .10, .15, .20, .25, .30, .35]; m.head(ws, r, ['Sales growth a year for ten years after FY31']+[f'{g:.0%}' for g in G])
    n = 'Base'; s = lambda k: f'{n}!$D${m.sr[k]}'; w, tg, ro, tx, tm = [s(k) for k in ('wacc', 'tg', 'ronic', 'tax_rate', 'tm')]; o = f"({m.ref(n,'ebit','fy',5)}/{m.ref(n,'rev','fy',5)})"
    for lb, mg in (('Fair EV / sales in FY31, at my long-run margin (10%)', tm), ('The same at 20%, near Microchip today', '.2')):
        r += 1; m.put(ws, r, 1, lb)
        for i, g in enumerate(G):
            fl = '+'.join(f'(1+{g})^{k}*(({o}+({mg}-{o})*{k}/10)*(1-{tx}*({o}+({mg}-{o})*{k}/10>0))-{g}/(1+{g})/4)/(1+{w})^{k-.5}' for k in range(1, 11)); np_ = f'((1+{g})^10*{mg}*(1-{tx}))'
            m.put(ws, r, 2+i, f'={fl}+{np_}*(1+{tg})*(1-{tg}/{ro})/({w}-{tg})/(1+{w})^9.5', 'x')
    m.put(ws, r+1, 1, 'The case grows about 6% a year after FY31. The middle company in my sample grew 6.7% a year in the five years after passing 280 of sales, and the top quarter 13%.')
    ws.column_dimensions['A'].width = 66
    for c in 'BCDEFGH': ws.column_dimensions[c].width = 12

INS = [('CEO Esaka', 55500, 3.137, 16560, 1.153, 309821, 17.848), ('CTO Hanson', 35000, 1.823, 8680, .604, 75200, 4.299), ('President Chen', 83205, 4.581, 5802, .404, 55685, 3.947), ('CFO Winzeler', 0, 0, 5455, .380, 26000, 1.817), ('Director T. Chen', 0, 0, 0, 0, 70592, 5.633), ('Others', 0, 0, 0, 0, 26796, 1.217)]
def insiders(m, ws):
    m.title('Insiders', 'Insider sales in 2026: planned, tax, and the rest', 'I read 27 of the 32 Form 4s with sales. The five unread ones hold 19,796 shares ($0.6m) and sit under "no plan stated". "Plan" needs a footnote on that sale that names a 10b5-1 plan. The box at the top of the form is not enough: several forms mix both kinds.')
    m.head(ws, 4, ['Person', 'Plan: shares', 'Plan: $m', 'Tax on vesting: shares', 'Tax: $m', 'No plan stated: shares', 'No plan stated: $m', 'All shares', 'All $m']); r = 4
    for x in INS:
        r += 1; m.put(ws, r, 1, x[0])
        for j, v in enumerate(x[1:]): m.put(ws, r, 2+j, v, 'm0' if j % 2 == 0 else 'm', '0000FF')
        m.put(ws, r, 8, f'=B{r}+D{r}+F{r}', 'm0'); m.put(ws, r, 9, f'=C{r}+E{r}+G{r}', 'm')
    r += 1; m.put(ws, r, 1, 'Total', bold=True)
    for j in range(2, 10): m.put(ws, r, j, f'=SUM({L(j)}5:{L(j)}{r-1})', 'm0' if j % 2 == 0 else 'm', bold=True)
    r += 1; m.put(ws, r, 1, 'Share of dollars')
    for j in (3, 5, 7): m.put(ws, r, j, f'={L(j)}{r-1}/I{r-1}', 'p')
    for t in ['No open-market purchase by any insider in 2026.', 'CEO sales with no plan footnote: 60,000 on 14 May; 95,000 on 31 August to 2 September; 50,000 on 11 September; 104,821 on 12 and 13 November, two and three days after results. All the November shares came from options used at 12.60 dollars. Their direct holding was 443,900 shares before and after.', 'Plans still open: CEO 130,500 shares to September 2027, CTO 84,000 to August 2027, President 135,000 to May 2027 (Q2 2026 10-Q).']: r += 1; m.put(ws, r+1, 1, t)
    ws.column_dimensions['A'].width = 30
    for c in 'BCDEFGHI': ws.column_dimensions[c].width = 20

def sale(m, si):
    c = L(m.col['fy', 2]); x = lambda k: f'{c}{m.pos[k]}'; sc = lambda k: f'$D${m.sr[k]}'
    return f"=MAX(0.01,({sc('bu_x')}*{x('rev')}+{x('cash')}-{x('debt')}+{sc('other_claims')})/{x('sh')})/(1+{sc('wacc')})^(({c}$5-{m.G['valdate']})/365)"

PEER = [('Nordic Semiconductor (NOK)', 'NOD', 37220, 7830, 4160, 753.51, .2586), ('NXP', 'NXPI', 74460, 13800, 7790, 5390, None), ('Microchip', 'MCHP', 41720, 5600, 3510, 1870, .3302), ('STMicro', 'STM', 38230, 13670, 4860, 3010, None),
    ('Silicon Labs (under offer)', 'SLAB', 7060, 900.79, 552.33, 37.93, .2127), ('Synaptics (under offer)', 'SYNA', 5170, 1200, 551.2, 100, .0808), ('Ambarella', 'AMBA', 1200, 424.57, 246.46, -47.15, .1357), ('CEVA', 'CEVA', 519.2, 116.41, 101.05, -7.44, .0826),
    ('MaxLinear', 'MXL', 4400, 660.53, 383.17, 37.94, .5602), ('Himax', 'HIMX', 1700, 876.22, 281.88, 84.9, None), ('indie Semiconductor', 'INDI', 697.75, 247.71, -64.03, -102.63, .1395), ('Impinj', 'PI', 6340, 387.55, 207.18, 12.73, None), ('SiTime', 'SITM', 15360, 682.96, 387.12, 154.24, 1.4262), ('Lattice', 'LSCC', 27170, 808.8, 562.01, 158.48, .6343), ('QuickLogic', 'QUIK', 237.17, 19.4, 6.85, -3.34, None)]

def config():
    H, src = history(); q = H['Q']['2026-09-30']; date, price = market.close('AMBQ')
    est = {int(r['date'][:4]): r for r in json.load(open(P.parent/'raw/fmp_estimates.json'))['financial_estimates_annual']}
    B = lambda be, ba, bu: {'Bear': be, 'Base': ba, 'Bull': bu}
    pad = lambda v: v+[v[-1]]*(11-len(v))
    ser = []
    def s(k, lab, u, f, v, why, source=JUDG, *seed): ser.append((k, lab, u, f, {n: pad(x) for n, x in v.items()} if isinstance(v, dict) else pad(v), why, source, *seed))
    # ---- chips
    s('g_gar', 'Garmin: growth in chips', '%', 'p', B([0, -.05, -.10, -.10, -.10, -.05, 0], [0, .10, .07, .03, .03, .02, .02, .02, .01], [0, .12, .07, .05, .03, .03, .005]),
      ['Garmin goes back to NXP for new models: two 2026 watches show an NXP chip and no Ambiq chip', 'Q4 2026 annualises to 30. FY27 has the Fenix 9 for a full year and the next Forerunner. Garmin rose from 4% to 6% of all bands in a year (Omdia). My count is already about one chip per watch, so later growth is small', 'Garmin keeps taking share'], CPT)
    s('g_goo', 'Google: growth in chips', '%', 'p', B([0, .05, -.25, -.50, -.30, -.10, 0], [0, .35, .08, .04, .03, .03, .02, .02, .02, .01], [0, .40, .08, .05, .03, .03, .005]),
      ['Google moves to its own chip or to Qualcomm. A July 2025 research note expected an in-house watch chip in 2026. It has not come: the Pixel Watch 5 shipped on Qualcomm', 'Fitbit Air launched in May 2026, so 2027 has it for a full year. Q4 2026 at my estimate annualises 28% above FY26, and the company says some Q4 demand cannot be met. Then slow growth, because the open part of the market is only 43% of all bands', 'Fitbit Air becomes a yearly range'], OMDIA+' ; https://counterpointresearch.com/en/reports/global-hlos-smartwatch-shipment-forecast-by-chipsets-july-2025-update')
    s('g_who', 'Whoop: growth in chips bought (from the stock count, StockCheck tab)', '%', 'p', W_G,
      ['Whoop stops growing and works off stock from January 2027', 'Purchases are four times the bands shipped, and I found no evidence that four chips a band is real use. Orders are placed 16 to 36 weeks ahead, so purchases hold to mid-2027. Then stock falls to half a year of use by the end of 2030. After that Whoop buys what it ships', 'Whoop ships half of all screenless bands. Growth uses up the stock by the end of 2030'], 'StockCheck tab')
    s('g_chn', 'Customers based in China: growth in chips', '%', 'p', B([0, -.10, -.50, -.50, -.30, 0], [0, .32, 0, -.08, -.08, -.08, -.02], [0, .35, 0, -.03, -.03, -.03, .005]),
      ['The same thing happens again: Huawei and Xiaomi were 61% of 2023 sales and now make their own chips', 'Q4 2026 at my estimate annualises to 32 against 23 for FY26, and I hold that rate for two years. Then a slow decline, because brands there have switched to their own chips twice', 'New Chinese brands stay'], XRING+' ; '+R9)
    s('g_ow', 'Other wearables: growth in chips', '%', 'p', B([0, .15, -.05, -.05, 0], [0, 1.00, .15, .06, .05, .04, .03, .03, .02], [0, 1.10, .12, .06, .04, .03, .005]),
      ['New customers do not repeat', 'Mostly the fourth customer, which began in Q1 2026, and rings. Q4 2026 annualises to 28 against 16 for FY26. The ramp was still going in Q3, and new Apollo330 Plus and 510 Lite devices ship early in 2027. Rings grew 67% in Q3 2026', 'Fourth customer and Oura grow with new models'], R9+' ; '+IDC)
    # ---- mix and price
    s('er', 'Price change a year for the same chip', '%', 'p', B([0, -.05, -.06, -.06, -.05, -.05, -.04], [0, -.02, -.03], [0, 0, -.015, -.02]), ['Rivals with AI hardware force cuts', 'Chip prices for the same part drift down. Supply is tight in 2027, so less at first. The company gives no figure', 'Low-power lead holds price'])
    s('a5_gar', 'Garmin: share of chips that are Apollo5', '%', 'p', B([.45, .50, .50, .45, .40, .35], [.45, .58, .68, .72, .72, .68, .62, .58, .54, .52, .50], [.45, .65, .78, .75, .66, .56, .47, .40, .35, .32, .30]), ['Helper chip role returns', 'Apollo510 became the main processor in the Fenix 9 Pro in August 2026, replacing NXP. Before, most Garmin watches used a cheap Apollo3 as helper. The rest of the range follows over several years', 'Whole range moves by 2028'], GTEAR)
    s('a5_goo', 'Google: share of chips that are Apollo5', '%', 'p', B([.75, .90, .95], [.75, .90, .92, .90, .85, .80, .73, .68, .63, .60, .58], [.75, .92, .94, .84, .72, .61, .51, .44, .39, .36, .34]), 'Fitbit Air uses Apollo510B, Pixel Watch 4 an Apollo510. So most of the upgrade at this customer is already done', 'https://gadgetsandwearables.com/2026/12/13/fitbit-air-internal-hardware-teardown/ (secondary)')
    s('a5_who', 'Whoop: share of chips that are Apollo5', '%', 'p', B([0, .05, .20, .35, .45, .50], [0, .10, .35, .55, .70, .72, .70, .66, .62, .60, .58], [0, .25, .55, .72, .68, .58, .49, .42, .37, .34, .32]), 'Whoop 5.0 uses the older core. Its next band is the obvious upgrade. The company cites a next-generation line at one of its largest customers for 2027 without naming it', CALL1+' ; '+BOM)
    s('a5_chn', 'China: share of chips that are Apollo5', '%', 'p', B([.15], [.15, .22, .28, .32, .35], [.15, .28, .38, .45, .50]), 'The 10-Q credits China\'s growth to demand for "evolving edge AI capabilities". No split', S10Q)
    s('a5_ow', 'Other wearables: share of chips that are Apollo5', '%', 'p', B([.35], [.35, .42, .50, .55, .58, .58, .56, .54, .52, .50, .48], [.35, .50, .60, .62, .60, .53, .45, .39, .35, .32, .30]), 'Oura Ring 5 uses the old Apollo3 Blue; Suunto and Even Realities use Apollo510', 'data/research.md section G')
    s('a6', 'Atomiq (12nm, with AI accelerator): share of wearable chips outside China', '%', 'p', B([0, 0, 0, .02, .04, .05], [0, 0, .02, .06, .12, .18, .25, .30, .35, .38, .40], [0, 0, .05, .14, .25, .36, .46, .54, .60, .63, .65]),
      ['Alif, Nordic and Qualcomm shipped accelerators one to two years earlier and hold the sockets', 'Sales start in 2028 per the June 2026 prospectus. Apollo5 went from first devices in April 2025 to about 31% of chips in 2026 by my estimate. I use a much slower ramp: Alif, Nordic and Qualcomm already sell chips with accelerators, and an independent 2023 test found one used about 32 times less energy than Apollo4 on image work. Ambiq keeps 40% of its own sockets on Atomiq by FY36; the rest stay on older, cheaper chips', 'Atomiq samples prove the energy claim and it repeats the Apollo5 ramp'], PJUN+' ; '+ETH)
    # ---- outside wearables
    s('nw_m', 'Edge AI chip market outside application processors (Gartner)', '$m', 'm0', [7400, 9200, 11300, 14000, 17300, 18700, 20200, 21800, 23500, 25400, 27400], 'Gartner via the company: 6.1 billion in 2025 and 17.3 billion in 2030 (microcontrollers 11.6, connectivity 4.3, accelerators 1.4). 8% a year after that is mine. Wearables sit inside these figures, so they are too wide', PJUN)
    s('nw_s', 'Ambiq share of it, outside wearables', '%', '0.00%', B([.0003, .0008, .0010, .0010, .0010, .0009], [.0003, .00112, .0021, .0024, .0026, .0028, .0031, .0034, .0037, .0041, .0045], [.0004, .0014, .0034, .0044, .0050, .0060, .0072, .0082, .0090, .0096, .0100]),
      ['A few small sensors', 'The company guides to a mid-single-digit share of sales in 2027 and low double digits in 2028. After FY31 the share rises so that total sales grow about 6% a year. The middle company of my sample grew 6.7% a year in the five years after passing 280', 'Several security and factory customers in volume'], CALL1+' ; '+CALL3)
    s('gl_u', 'Smart glasses sold, all makers', 'm units', 'm', [16.6, 20.6, 25.6, 31.8, 39.5, 45.4, 50.9, 56.0, 60.4, 65.3, 69.2], 'IDC: 13.6 plus 3.0 with display in 2026, 27.3 plus 12.2 in 2030. Even growth between, then slowing. Omdia counted only 4.2m in the first half of 2026, so this may be high', IDCG)
    s('gl_s', 'Ambiq share of glasses', '%', 'p', B([.01], [.015, .02, .025, .03, .035, .04, .045, .05], [.02, .03, .05, .08, .11, .14, .17, .19, .20, .21, .22]), ['Qualcomm keeps it', 'Even Realities, which uses Apollo510, had 2.4% of the market in the first half of 2026. Meta had 81%, on Qualcomm', 'One large maker outside Meta chooses Atomiq120'], 'https://fashionunited.com/news/business/global-ai-glasses-shipments-reach-4-2-million-units-in-first-half-of-2026/2026092374786 (Omdia, secondary)')
    s('gl_p', 'Price per chip in glasses', '$', 'n2', B([4.6, 4.4, 4.2, 4.0], [4.6, 4.6, 5.0, 5.5, 5.8, 6.0], [4.6, 4.8, 5.8, 6.8, 7.4, 7.7, 7.7]), 'Apollo5 price at first, then part Atomiq')
    # ---- costs
    s('vc_w', 'Variable cost of a chip, customers outside China', '% of sales', 'p', B([.445, .465, .475, .485, .49, .49], [.445, .452, .450, .445, .440, .435, .430, .425, .420], [.443, .440, .432, .424, .415, .408, .402, .400]),
      ['Price cuts and TSMC rises meet', 'Fit over four quarters: cash cost of sales is about 47.5% of sales plus 1.4 a quarter. With China at 64%, the rest is 44.5%. TSMC may raise prices by up to 10% in 2027 (12, 16 and 28nm named, not 22nm), so I add 0.7 points. Then dearer chips help slowly', 'Atomiq earns more per wafer'], PR3+' ; '+S10Q)
    s('vc_c', 'Variable cost of a chip, customers in China', '% of sales', 'p', B([.65, .68, .70], [.64, .65], [.63, .62, .61, .60]), 'China earned 21.8% gross margin in 2023 against 44.6% elsewhere (including fixed cost). Newer chips do better. No current split is given', DRAFT)
    s('mf', 'Fixed cost inside cost of sales (cash)', '$m', 'm', B([1.45, 6, 5.5, 5, 4.6, 4.4], [1.45, 6.3, 7.0, 7.6, 8.2, 8.8, 9.4, 10, 10.6, 11.2, 11.8], [1.45, 6.6, 8, 9.6, 11.2, 12.8, 14.4, 16, 17.5, 19, 20.5]), 'See the fit above', PR3)
    s('rd', 'R&D (cash, before stock comp and depreciation)', '$m', 'm', B([16.2, 62, 50, 38, 32, 29, 28], [16.2, 64, 67, 70, 73, 76.5, 79.5, 82, 85, 88, 91], [16.4, 68, 81, 95, 112, 130, 134, 138, 142, 146, 150]),
      ['Cut in steps once two customers leave', 'Q3 2026 was about 13.5. FY27 holds the Q4 guide of 25.5 to 26.5 a quarter for R&D and SG&A. Then costs grow so that R&D and SG&A, with stock comp and depreciation, are about 53% of sales in FY31 and 47% in FY36. In 41 listed chip companies the middle was 47% at 300 to 400 of sales. Those that began at 55% or more were still at 60% five years later. FY31 is the middle of the two', 'Same rule: 45% at 400 to 600 of sales and 39% at 600 to 1,000. About 52% in FY31 and 39% in FY36'], PR3+' ; '+CALL3)
    s('sg', 'SG&A (cash, before stock comp and depreciation)', '$m', 'm', B([9.8, 40, 34, 28, 25, 23, 22], [9.8, 41, 43, 44.5, 46.5, 48.5, 50.5, 52, 54, 56, 58], [9.9, 43, 49, 58, 68, 80, 83, 86, 88, 91, 93]), 'Q3 2026 was about 9.3. Same rule as R&D', PR3+' ; '+SAMP)
    s('oneoff', 'Restructuring and stock write-offs', '$m', 'm', B([0, 6, 8, 4, 0], [0], [0]), ['Two rounds of cuts, and unsold chips written off. Inventory reserves were 24.2 at end 2023 after the last customer loss', 'None assumed', 'None'], S10K)
    s('sbc_pct', 'Stock compensation as % of sales', '%', 'p', B([.10, .13, .13, .12, .11, .10], [.097, .10, .09, .084, .08, .076, .073, .070, .068, .066, .064], [.095, .09, .078, .068, .06, .054, .05, .047, .045, .043, .041]), 'Q3 2026 10.5%, up from 9.4% in 2025. Unvested units alone carry 49.7 still to be charged over 3.3 years, or 15 a year', S10Q)
    # ---- capital
    s('capex_core_p', 'Plant spending as % of sales', '%', 'p', [.016, .018, .017, .016, .015, .015], 'Nine months 2026: 1.4, or 1.4% of sales. The company owns no factory', S10Q)
    s('capex_lic_p', 'Bought-in designs and design software as % of sales', '%', 'p', B([.05, .05, .045, .04, .035, .03], [.05, .048, .042, .038, .035, .032, .030, .028, .026, .025, .025], [.05, .046, .038, .033, .030, .027, .025, .024, .023, .022, .022]), 'Nine months 2026: 6.3, or 6.5% of sales. 8.4% in 2025. Each new chip needs new licences', S10Q)
    s('dep_core_r', 'Depreciation rate, plant', '%', 'p', [.36], 'Q3 2026 depreciation and amortization of 1.81 less about 1.35 on licences, on plant of 4.5', S10Q)
    s('dep_lic_r', 'Amortization rate, licences', '%', 'p', [.55], 'The 10-K schedule has 5.5 of the 11.6 at end 2025 charged in 2026', S10K)
    s('amort_d', 'Amortization of acquired intangibles', '$m', 'm', [0], 'None acquired. Licences are in the class above', S10Q)
    s('cash_yield', 'Interest earned on cash', '%', 'p', [.033], 'Q3 2026 income of 2.98 on 365 of cash is 3.3% a year', S10Q)
    s('px_index', 'Share price path used when shares are issued (multiple of today)', 'x', 'n2', PX, 'Only affects how many shares stock comp costs. Follows each case\'s own year-5 and year-10 share price. In base and bull it is never above what the case says a share is worth that year, so that new shares create no value', JUDG)
    s('eq_raise', 'New shares sold, in dollars', '$m', 'm', {n: [round(XS[n]*price*PX[n][y], 2) if y in (2, 3, 4) else 0 for y in range(11)] for n in CASES}, ['None: the board cuts instead', 'No case needs the money. But past companies grew their share count about 1.3 times in five years, and Ambiq listed in 2025, so it has no five-year record of its own. The count reaches 1.30 times the shares issued today, at the case\'s own price. The cash stays in the company', 'As in the base, up to 1.20 times, the figure for the best fifth of past companies'], 'screen/frontier/multiples.md, section 5')
    for k, lab, v, why in [('ar', 'Receivables', [.165, .155, .15, .145, .14], 'Q3 2026 16.1% of trailing sales; 10.0% at end 2025. Sales were rising fast'), ('inv', 'Inventory', B([.25, .30, .27, .24, .22, .20], [.25, .23, .21, .20, .19, .18], [.25, .23, .21, .20, .19, .18]), 'Q3 2026 25.5%, 23.4% at end 2025. Two thirds is unfinished chips'), ('oca', 'Other current assets', [.040, .038, .035], 'Q3 2026 4.1%'),
                       ('ap', 'Payables and accrued', [.20, .18, .165, .155, .15], 'Q3 2026 20.4%'), ('cl', 'Contract liabilities', [0], 'None'), ('ocl', 'Other current liabilities', [.0095, .008], 'Current part of leases')]:
        s(k+'_pct', lab+' as % of sales', '%', 'p', v, why, S10Q)

    c = lambda k, lab, u, f, v, why, so=JUDG: (k, lab, u, f, v, why, so)
    scal = [
        c('prob', 'Probability (if the big idea does not happen)', '%', 'p', PROB, 'One rule. Each of 41 chip companies goes to the case whose growth from FY26 to FY31 is nearest. Growth runs over five years, or to the last year before the company left. '+PROB_WHY, SAMP),
        c('wacc', 'Discount rate', '%', 'p', .115, '10-year Treasury 5.03% plus 6.5 points. Small, loss-making, four customers are 79% of sales. A large cash pile and no debt argue against going higher', 'US Treasury 2026-12-23'),
        c('tg', 'Terminal growth', '%', 'p', [.02, .03, .035], 'Nominal economy-like growth or a little less'),
        c('tm', 'Terminal operating margin (after stock comp)', '%', 'p', [.03, .10, .19], 'Middle company-years in my sample of 41: 6% at 300 to 400 of sales and 13% at 400 to 600. The base takes 10%. The bull takes the middle of the median (13%) and the top quarter (25%) at 600 to 1,000. The base is a claim about the future: Ambiq reports no operating profit in any year I could read (2020 to 2025). Impinj, from the same size, had an operating loss in every year from 2016 to 2025', SAMP),
        c('ronic', 'Return on new capital after year 10', '%', 'p', [.09, .30, .40], 'The company owns no factories, so growth needs little plant. Competition takes part of it away'),
        c('tax_rate', 'Tax rate', '%', 'p', .22, 'Federal 21% plus some state tax'), c('min_tax', 'Minimum annual cash tax', '$m', 'm', .05, 'Tax was 0.04 in 2025', S10K),
        c('dep_cogs', 'Share of depreciation in cost of sales', '%', 'p', .28, 'Q3 2026: gap between the two gross margins (0.76) less stock comp (about 0.23), over 1.81', PR3), c('dep_rnd', 'Share of depreciation in R&D', '%', 'p', .55, 'Mostly design software and licences; split not disclosed'), c('am_cogs', 'Share of amortization in cost of sales', '%', 'p', 0, 'None'),
        c('sbc_cogs', 'Share of stock comp in cost of sales', '%', 'p', .058, 'Nine months 2026: 0.64 of 10.94', S10Q), c('sbc_rnd', 'Share of stock comp in R&D', '%', 'p', .47, 'Nine months 2026: 5.14 of 10.94', S10Q),
        c('sbc_dil', 'Shares issued per dollar of future stock comp', 'x', 'n2', 1, 'The 49.7 still to be charged on existing units is netted in the share count (Shares tab), so all future stock comp issues shares', S10Q),
        c('min_cash', 'Minimum cash before the model issues shares', '$m', 'm', 40, 'About a quarter and a half of cost. Never reached: the company holds 363'), c('nol0', 'Tax losses available at start', '$m', 'm', 202.8, 'Federal losses at end 2025. 2026 adds some; share sales may limit use. 51.6 expires from 2032 to 2037', S10K),
        c('other_claims', 'Other claims and assets', '$m', 'm', -1, 'Long-term licence payables of 1.0. Leases of 4.4 left out because rent is in costs', S10Q),
        c('exit_metric', 'Exit multiple basis (1 = EBITDA before stock comp, 2 = sales)', '#', 'i', 2, 'EBITDA is small or negative for years, and most peers this size have none'),
        c('exit_eb5', 'Year-5 EV / EBITDA (not used)', 'x', 'x', 15, 'Basis is sales'), c('exit_eb10', 'Year-10 EV / EBITDA (not used)', 'x', 'x', 13, 'Basis is sales'),
        c('exit_s5', 'Year-5 EV / sales', 'x', 'x', X5, 'The middle of what past companies sold for with this growth, gross margin and operating margin: 1,864 past prices, one formula (shared/scripts/fair_multiple.py). Base 3.08 and bull 3.86 at the case\'s own FY31 and FY32 growth and FY31 margins. Bear: 0.8 x 2.10. All three count the industry ratio: nine chip firms sell at 0.99 of the formula (data/processed/industry_peers.csv), so it takes off 0.2%. The ExitTest tab works the formula live. Until 26 December 2026 I set these partly from the model\'s own later cash flows (0.8, 1.4 and 3.5), which counted those twice. Nine peers at 8.9x gross profit would give 4.5 and 5.1', 'screen/frontier/multiples.md, section 8'),
        c('exit_s10', 'Year-10 EV / sales', 'x', 'x', X10, 'Same formula with FY36 growth and margins and the first step of the fade. It moves only the ten-year return', 'screen/frontier/multiples.md, section 8'),
        c('div_ps', 'Dividends per share', '$', 'n2', 0, 'None'), c('w_dcf', 'Weight: cash flow value', '%', 'p', [0, .325, .325], 'Equal weight with the year-5 exit. Zero in the bear: a board would not run ten years of losses'), c('w_exit', 'Weight: year-5 exit value', '%', 'p', [.5, .325, .325], 'As above'),
        c('w_cust', 'Odds that the company is sold (priced at end FY28, stands for the next five years)', '%', 'p', [.5, .35, .35], '16 of the 41 chip companies were bought within about five years of reaching this size (39%). I had confirmed 15 when I set 35%. At 40% the top of the start range is about $0.15 higher. In the bear a sale pays more than going on, so a board would try. Buyers were found for most shrinking companies, but not for all: one in two. Fast growers were bought at least as often: 6 of the 12 in the bull group, 7 of the 17 in the base group, 3 of the 11 in the bear group. This covers the first five years. The exit multiple covers a sale after 2031, so the odds are not used twice', SAMP),
        c('bu_x', 'Sale price at end FY28, EV / sales of that year', 'x', 'x', [0.8, 2.9, 5.7], 'Low, median and high of 26 chip takeovers from 2014 to 2019, on trailing sales. An older list of 29 deals (2009 to 2015) has 0.4x, 1.8x and 4.3x. Two deals of 2026 were dearer: 4.8x for Synaptics and 9.6x for Silicon Labs', COW1+' ; '+COW2),
        # ladder
        c('p5', 'Apollo5 price per chip, FY26', '$', 'n2', 4.6, 'An older-core Ambiq chip in the Whoop 5.0 was valued at 2.67. That is an outside estimate of value, not a price anyone paid. On the Q1 2026 call an analyst suggested content of 1.5 to 2 times and a price premium in a similar range. The finance chief answered in general terms and gave no number. 1.75 x 2.67 = 4.7. The ladder gives 46m wearable chips at $2.90 for FY26, against 26m at $2.79 in 2025, which fits management: units are the main driver in 2026, price also up', BOM+' ; '+CALL1),
        c('p6', 'Atomiq price per chip, FY26 money', '$', 'n2', 8.0, 'One more step of 1.75. No price has been given', CALL1),
        c('po_gar', 'Older chip price: Garmin', '$', 'n2', 1.5, 'Apollo3 helper chip, one step below 2.67'), c('po_goo', 'Older chip price: Google', '$', 'n2', 2.67, 'Apollo4 class'), c('po_who', 'Older chip price: Whoop', '$', 'n2', 2.67, 'Teardown', BOM), c('po_chn', 'Older chip price: China', '$', 'n2', 1.7, 'Average for the whole company was 1.81 in 2024, when China was half of sales'), c('po_ow', 'Older chip price: other wearables', '$', 'n2', 2.0, 'Oura uses Apollo3 Blue; others use Apollo4'),
        # base year
        *[c('b_'+k, f'{lab}: FY26 sales', '$m', 'm', v, w, R9) for k, lab, v, w in [('gar', 'Garmin', 28.1, 'Nine months 20.5 plus Q4'), ('goo', 'Google', 36.5, 'Nine months 24.8 plus Q4'), ('who', 'Whoop', 31.0, 'Nine months 23.0 plus Q4'), ('chn', 'China', 22.7, 'Nine months 14.7 plus Q4'), ('ow', 'Other wearables', 15.9, 'All other customers 14.2 in nine months plus 9.5 in Q4, less 7.2 outside wearables and 0.6 of glasses. Management says sales outside personal devices are a mid-single-digit share in 2026. Some may sit in the China line')]],
        *[c('q_'+k, f'{lab}: Q4 26 sales', '$m', 'm', v, w, PR3) for k, lab, v, w in [('gar', 'Garmin', [7.3, 7.6, 7.9], 'Up from 6.2 in Q3 on the Fenix 9; seasonal'), ('goo', 'Google', [11.2, 11.7, 12.0], 'Up from 10.3'), ('who', 'Whoop', [7.7, 8.0, 8.2], 'Up from 7.6'), ('chn', 'China', [7.7, 8.0, 8.3], 'Up from 6.6'), ('ow', 'Other wearables', [6.6, 6.9, 7.2], 'Up from about 5.5')]]]
    qin = [('ph_'+k, 'Share of annual revenue: '+lab, '%', 'p', [1, *a, *b], w, 'Compare Hist_Q') for k, lab, a, b, w in [('gar', 'Garmin', [.23, .25, .25, .27], [.235, .245, .25, .27], 'Peaks before the holidays'), ('goo', 'Google', [.23, .24, .26, .27], [.24, .24, .255, .265], 'As above'), ('who', 'Whoop', [.27, .255, .24, .235], [.25, .25, .25, .25], 'Drifts down in 2027'), ('chn', 'China', [.25, .25, .25, .25], [.25, .25, .25, .25], 'Even'), ('oth', 'All other customers', [.215, .24, .265, .28], [.235, .245, .255, .265], 'New customers ramp')]]
    rows = ['Price ladder', Row('ix', 'Price index for the same chip (FY26 = 1)', 'x', 'n2', d='={ix<}*(1+{er})', d0='=1', agg=None)]
    for k, lab in CU:
        at = '0' if k == 'chn' else '{a6}'
        rows += [f'{lab}: chips x price per chip', Row('n_'+k, f'{lab}: Apollo5 share after Atomiq', '%', 'p', d=f'=MIN({{a5_{k}}},1-{at})', agg=None),
                 Row('p_'+k, f'{lab}: average price per chip', '$', 'n2', d=f'={{ix}}*({{n_{k}}}*{{s.p5}}+{at}*{{s.p6}}+(1-{{n_{k}}}-{at})*{{s.po_{k}}})', agg=None),
                 Row('u_'+k, f'{lab}: chips, millions (first column: full FY26)', 'm', 'm', d=f'={{u_{k}<}}*(1+{{g_{k}}})', d0=f'={{s.b_{k}}}/{{p_{k}}}', agg=None)]
        rows.append(Row('rev_%s_d' % k if k != 'ow' else 'sl_ow', f'{lab}: sales (first column: Q4 26 only)', d=f'={{u_{k}}}*{{p_{k}}}', d0=f'={{s.q_{k}}}', agg=None, **({'ab': 'seg_'+k} if k != 'ow' else {})))
    rows += ['Outside wearables, and glasses', Row('sl_nw', 'Sensors, security, industry, medical: market x share', d='={nw_m}*{nw_s}', agg=None), Row('sl_gl', 'Smart glasses: units x share x price', d='={gl_u}*{gl_s}*{gl_p}', d0='={gl_u}*{gl_s}*{gl_p}/4', agg=None), Row('rev_oth_d', 'All other customers: sales', d='={sl_ow}+{sl_nw}+{sl_gl}', ab='seg_oth', agg=None),
             Row('ut', 'Memo: chips in wearables, millions', 'm', 'm', d='='+'+'.join('{u_%s}' % k for k, _ in CU), agg=None), Row('pt', 'Memo: average price per wearable chip', '$', 'n2', d='=('+'+'.join('{u_%s}*{p_%s}' % (k, k) for k, _ in CU)+')/{ut}', agg=None),
             Row('ts', 'Memo: total sales (first column: Q4 26 only)', d='{rev_gar_d}+{rev_goo_d}+{rev_who_d}+{rev_chn_d}+{rev_oth_d}'.join(['=', '']), agg=None),
             Row('be', 'Memo: sales a quarter needed for zero operating profit (stock comp and depreciation counted)', d='=({mf}+{rd}+{sg}+{sbc}+{dep})/(1-(({rev_gar_d}+{rev_goo_d}+{rev_who_d}+{rev_oth_d})*{vc_w}+{rev_chn_d}*{vc_c})/({rev_gar_d}+{rev_goo_d}+{rev_who_d}+{rev_oth_d}+{rev_chn_d}))/4', d0='=({mf}+{rd}+{sg}+{sbc}+{dep})/(1-(({rev_gar_d}+{rev_goo_d}+{rev_who_d}+{rev_oth_d})*{vc_w}+{rev_chn_d}*{vc_c})/({rev_gar_d}+{rev_goo_d}+{rev_who_d}+{rev_oth_d}+{rev_chn_d}))', agg=None)]
    costs = [(k, lab+', variable', 'cogs', k, 'vc_c' if k == 'chn' else 'vc_w', None) for k, lab in (('gar', 'Garmin'), ('goo', 'Google'), ('who', 'Whoop'), ('chn', 'China'), ('oth', 'All other'))]+[('mf', 'Fixed cost of sales', 'cogs', None, None, 'mf'), ('rd', 'R&D', 'rnd', None, None, 'rd'), ('sg', 'SG&A', 'sga', None, None, 'sg'), ('one', 'Restructuring and write-offs', 'other', None, None, 'oneoff')]
    e = lambda y, k='revenueAvg': float(est[y][k])/(1 if k.startswith('eps') else 1e6); FM = 'FMP financial-estimates, 2026-12-24 (secondary)'
    qs = sorted(H['Q'])[-4:]; T = lambda k: sum(H['Q'][x][k] for x in qs); ttm_eb = T('ebit_rep')+T('da')
    eps = '({ni@fy%d}+{sbc@fy%d}+{dep@fy%d})/{sh@fy%d}'
    return dict(ticker='AMBQ', name='Ambiq Micro', cur='USD', gaap='US GAAP', ppy=4, stub=1, last_actual='2026-09-30', price=round(price, 2), price_date=date, price_src='StockAnalysis daily history, shared/data/raw/px_AMBQ.json',
        inputs_note='The filings name Garmin, Google and Whoop for Q3 2025 and then follow the same customers without names. Chip counts and prices by customer are my estimates.',
        fy_label=lambda d: f'FY{d:%y}', segments=[('gar', 'Garmin'), ('goo', 'Google'), ('who', 'Whoop'), ('chn', 'Customers based in China'), ('oth', 'All other customers')], hist=H, sources=src,
        ppe_classes=[('core', 'Plant and equipment', 'declining'), ('lic', 'Bought-in designs and design software', 'declining')], debt=[],
        globals=[('open_ppe_core', 'Opening plant and equipment', '$m', 4.497, 'm', 'Balance sheet 30 Sep 2026', S10Q), ('open_ppe_lic', 'Opening licences and software', '$m', 8.828, 'm', 'Balance sheet 30 Sep 2026', S10Q)],
        scalars=scal, series=ser, qinputs=qin, driver_rows=rows, costs=costs,
        shares=dict(basic=[('Common shares, 30 Sep 2026', 24.516643, '2026-09-30', S10Q)],
            options=[('Options (reserve less stock purchase plan pool)', 1.309734, 11.23, S10Q), ('Unvested stock units', 2.026681, 24.52, S10Q)],
            notes=['The cover page shows 24.881m shares on 6 November. The extra 0.364m came mostly from units that vested and options used after 30 September. I use the 30 September count with the 30 September awards, so nothing is counted twice. Shares plus all awards are the same either way.', 'The 24.52 "strike" on unvested units is not a price anyone pays. It is the 49.7 of stock comp still to be charged on them, divided by 2.027m units. Without it the model would count these units once as shares and again as cost.', 'The option count is an inference: the 10-Q gives 2.017m reserved for options and the stock purchase plan together. The plan pool is 0.707m. A roll-forward from December gives 1.320m.', 'The 2025 share plan can add up to 5% of shares each year.']),
        case_story={'Bear': 'Whoop works off stock in 2027. Google moves to its own chip or to Qualcomm from 2028. Chinese brands switch to their own chips, as Huawei and Xiaomi did. Rivals with AI hardware push prices down before Atomiq sells. Management cuts deep and the company is sold, or trades near its cash plus one times sales.',
            'Base': 'Garmin, Google and new customers move to Apollo5, so price per chip rises until about 2033. Whoop runs down its stock from mid-2027 to 2030. China stops growing after 2027. Atomiq takes share slowly from 2028. Sales outside wearables reach about a tenth of the total in 2028. Buyers have taken over a third of companies like this within five years.',
            'Bull': 'Atomiq proves its energy claim in 2027 and repeats the Apollo5 ramp. Garmin moves its whole range. Fitbit Air becomes a yearly family. Whoop ships half of all screenless bands and grows into its stock by 2030. Security and factory sensors reach volume, and one large maker of glasses picks Ambiq.'},
        val_note='Cash flow value and year-5 exit weighted equally, after stated odds of a sale of the company: 50% bear, 35% base and bull.', verdict='Avoid at this price', custom_note='Sale of the company at end FY28: multiple of that year\'s sales plus cash, discounted to today', custom_value=sale, extra_tabs={'ChipsAndPrice': chips, 'StockCheck': stock, 'ExitTest': exittest, 'Insiders': insiders},
        frontier=FRONT, reverse=dict(m0=round(T('ebit_rep')/T('rev'), 3), m0_why='Trailing twelve months operating loss of 42.4 on sales of 117.8, all costs counted', s2c=4.0, s2c_why='Added sales per dollar of plant, licences and working capital. Trailing sales are 3.1 times that capital; no factories, so new sales need a little less', margins=[.10, .14, .18, .22, .26], verdict=REV),
        peers=[(*p, SA) for p in PEER], comp_gp=round(T('rev')-T('cogs'), 1), comp_ebitda=round(ttm_eb, 1), comp_src='Reported last four quarters; EBITDA after stock comp',
        guidance=[('Sales', 'Q4 FY26', 43.5, 44.5, None, '{rev@fq0}', 'm', 'Slightly above. All four guides collected were beaten, by 9%, 17%, 8% and 4%. Supply is tight, so I add only 2%', PR3),
            ('Gross margin before stock comp and depreciation', 'Q4 FY26', .485, .489, None, '({gp@fq0}+.058*{sbc@fq0}+.28*{dep@fq0})/{rev@fq0}', 'p', 'In line. The company said about flat on 48.7%', PR3),
            ('R&D and SG&A before stock comp and depreciation', 'Q4 FY26', 25.5, 26.5, None, '{rd@fy0}+{sg@fy0}', 'm', 'At the midpoint', PR3),
            ('Earnings per share before stock comp and depreciation', 'Q4 FY26', -.09, -.03, None, '({ni@fq0}+{sbc@fq0}+{dep@fq0})/{sh@fq0}', 'n2', 'My share count includes unvested units', PR3),
            ('Sales', 'FY26', 140, 140, e(2026), '{rev@fy0}', 'm', 'Company said about 140', CALL3+' ; '+FM), ('Sales', 'FY27', None, None, e(2027), '{rev@fy1}', 'm', 'Below the lowest of five analysts (195.9). Whoop is the whole gap: at today\'s rate of purchases I would be at about 197', FM), ('Sales', 'FY28', None, None, e(2028), '{rev@fy2}', 'm', 'Below the lowest of three analysts (250). About half of the gap is Whoop. The rest: they need 28% growth, and my other customers grow about 20%', FM), ('Sales', 'FY29', None, None, e(2029), '{rev@fy3}', 'm', 'One stale estimate, lower than its own 2028. Ignore', FM),
            *[('Earnings per share before stock comp and depreciation', f'FY{y-2000}', None, None, e(y, 'epsAvg'), (eps % ((y-2026,)*4)).replace('{dep@fy0}', '{dep@fy0}+5.34'), 'n2', w, FM) for y, w in ((2026, 'A little better. First three quarters add up to -0.37. Includes 5.34 of depreciation already reported'), (2027, 'Lower: Whoop runs down stock in the second half'), (2028, 'Lower: less sales on the same cost'))]],
        unit_econ=[('Average price per wearable chip, $', 'n2', '{pt}'), ('Chips in wearables, millions (first column full FY26)', 'm', '{ut}'), ('Gross margin before stock comp and depreciation', 'p', '1-(({ts}-{rev_chn_d})*{vc_w}+{rev_chn_d}*{vc_c}+{mf})/{ts}'), ('R&D and SG&A in cash as % of sales', 'p', '({rd}+{sg})/{ts}'), ('Sales a quarter needed for zero operating profit, $m', 'm', '{be}'), ('Sales a quarter in the model, $m (first column is Q4 26)', 'm', '{ts}/IF({ts}<60,1,4)'), ('China share of sales', 'p', '{rev_chn}/{rev}'), ('Sales outside wearables, share', 'p', '({sl_nw}+{sl_gl})/{ts}')],
        hist_kpis=[('k_un', 'Chips shipped, millions (company says "over")', 'm'), ('k_asp', 'Sales per chip, $', 'n2'), ('k_ai', 'Share of chips that ran an AI task (company says "over")', 'p'), ('k_cn', 'China share of sales', 'p'), ('k_top', 'Garmin, Google and Whoop together, share of sales (names after Q3 25 from "these same" customers in the filings)', 'p')],
        summary_notes=['The January 2026 prospectus names Garmin, Google and Whoop as the customers above 10% in Q3 2025. Later filings follow "these same" customers without names, and the dollars tie. So the names are firm, though not printed after that.', 'FY2023 statements and the March 2025 balance sheet come from FMP, a secondary source. Everything else in the history comes from SEC filings.', 'Q4 2024 sales by customer use the full-year 2024 shares. Whoop is inside "all other" before 2025, and Garmin is inside it in 2023.', 'In 2025 the filing gives 35.6%, 29.0% and 20% to customers E, F and G. I read E as Garmin, because its dollars after nine months fit only that. The filing\'s 2024 letters point the other way.', 'Plant and licences are one line in the history because XBRL does not tag plant spending.', 'On 26 December 2026 the year-5 and year-10 sale multiples and the share count changed to one rule for all companies. See review.md.', 'The first version of this model changed costs, growth and margins after a first look at the result. The review of 25 December 2026 replaced those with values settled before the run, most of them from a sample of 41 chip companies. One was changed after it. See review.md and data/spot_check.md.'])

IDEA = .03   # odds of the big idea, taken from the bull's 30%
PROB, X5, X10 = [.275/(1-IDEA), .425/(1-IDEA), (.30-IDEA)/(1-IDEA)], [1.68, 3.08, 3.86], [1.75, 3.10, 3.97]
PROB_WHY = 'Cut points 0.6% and 21% a year: 11 companies fall in the bear, 17 in the base and 12 in the bull, so 27.5%, 42.5% and 30%. One (Vimicro) cannot be placed. The 3% for the big idea comes out of the bull, and all three are then divided by 97%, because the engine adds the big idea on top'
XS = {'Bear': 0, 'Base': 0.613, 'Bull': 0.322}   # extra shares sold in each of 2028, 2029 and 2030, millions: brings the 2031 count to 1.30 (base) and 1.20 (bull) times the 24.517m issued on 30 September 2026
PX = {'Bear': [1.0, 0.486, 0.237, 0.223, 0.21, 0.198, 0.178, 0.16, 0.144, 0.129, 0.116], 'Base': [1.0, 0.476, 0.531, 0.592, 0.66, 0.736, 0.82, 0.909, 0.96, 1.013, 1.069], 'Bull': [1.0, 1.0, 1.115, 1.244, 1.387, 1.546, 1.724, 1.922, 2.126, 2.344, 2.584]}
FRONT = dict(title='AI that is always on, in everything you wear', story='Glasses, rings, earbuds, clips and cheap sensors listen, look and measure all day without a phone or a cloud. Batteries barely improve, so the chip that does the most thinking per unit of energy wins. Ambiq\'s very low voltage design becomes the standard.',
    rev=2000, rev_why='Three parts in 2036. Glasses: 39.5m sold in 2030 (IDC) growing 20% a year to 118m, times 30% share, times 12 dollars = 0.4 billion. Wearables: watches, bands and rings of 205m today, growing 1% a year to 226m, times 40% share, times 9 dollars = 0.8 billion. That is 90m chips against 70m in the bull, so at least one of the four biggest brands has to switch to Ambiq. Sensors, security and industry: Gartner\'s 17.3 billion edge AI market in 2030 (without application processors) growing 8% to 27.4 billion, times 3% = 0.8 billion',
    margin=.28, margin_why='After stock comp. NXP earns 34% and Microchip 22% today. A chip designer with its own low-power method can sit between', mult=25, mult_why='About 32x after-tax profit for a business still growing. Lower than most chip designers trade at today',
    my_odds=IDEA, my_odds_why='Taken out of the bull case only. Two steps give 4%. About one in five that always-on AI devices reach this scale by 2036. About one in five that Ambiq is the standard: today independent tests show accelerator chips winning on heavy AI by a wide margin, and Apple, Huawei, Xiaomi, Samsung and Qualcomm do their own. History is harsher: none of 41 chip companies that started at 80 to 220 of sales reached 2,000 within ten years, which points to about 2%. I take 3%', shares=37, shares_why='Bull case count in FY36 plus shares for a larger staff', notes=['For scale: 2.0 billion is about 17 times sales of the last twelve months. MaxLinear, from a similar start, peaked at 1.1 billion after eleven years and then fell by two thirds.'])
REV = ['READING THIS TABLE. At an 18% operating margin, better than SiTime, Nordic and Lattice earn today, sales must grow about 27% a year for ten years, to about 1.3 billion. At 22%, the level of Microchip, 24% a year and about 1.0 billion.',
    'Is that plausible? 1.3 billion at today\'s price of about 2.90 a chip is 450 million chips a year, more than twice all watches, bands and rings sold in 2026. Even at 6 dollars a chip it is about 220 million. So the price needs a large business outside the wrist.',
    'Has anyone done it? Of 41 chip companies that started at 80 to 220 of sales, 12 have ten years of sales in the data. Two of the 12 grew 28% a year (Mellanox, and MaxLinear with help from acquisitions). The middle one grew about 8%. None reached 1.35 billion within ten years.',
    'Ambiq itself: sales fell from 91.0 in 2021 to 65.5 in 2023, reached 72.5 in 2025, and are about 142 in 2026 by my estimate. That is about 9% a year over five years.',
    'My bull case grows about 18% a year for ten years and heads for a 19% margin. That is worth less than the price. My base case grows about 11% a year.']
