"""Novocure (Nasdaq: NVCR) model configuration. US$ millions; patients and prescriptions in units; prices in US$ thousand per patient-month.
Reasons for every input, written before the first run: data/spot_check.md. Research: data/research.md, data/processed/facts.csv."""
import csv, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'shared/scripts'))
from modelkit import Row, CASES, L
from std import standard
import market, fair_multiple
HERE = Path(__file__).parent; P = HERE/'data/processed'; TM_RAW = HERE.parent/'TMDX/data/raw'
FACT = {r['id']: r for r in csv.DictReader(open(P/'facts.csv'))}
fv = lambda k: float(FACT[k]['value'])
JUDG = 'Judgment'; SPOT = 'data/spot_check.md'
Q3 = 'https://www.sec.gov/Archives/edgar/data/1645113/000164511326000081/nvcr-20260930xpr.htm'
Q10 = 'https://www.sec.gov/Archives/edgar/data/1645113/000164511326000080/'
K10 = 'https://www.sec.gov/Archives/edgar/data/1645113/000164511326000017/nvcr-20251231.htm'
R23 = 'https://www.sec.gov/Archives/edgar/data/1645113/000164511326000017/R23.htm'
MED = 'Medicare public file for code E0766, 2024'
JPM = 'https://www.mhlw.go.jp/content/10808000/001639438.pdf'
EF14 = 'https://pmc.ncbi.nlm.nih.gov/articles/PMC5820703/'
FRAMES = 'https://data.sec.gov/api/xbrl/frames/; data/processed/odds_rule.csv'
COMPS = 'StockAnalysis statistics pages, 24 Dec 2026, companies/TMDX/data/raw/stats_*.html'
QN = {'2024-12-31': 'q424', '2025-03-31': 'q125', '2025-06-30': 'q225', '2025-09-30': 'q325', '2025-12-31': 'q425', '2026-03-31': 'q126', '2026-06-30': 'q226', '2026-09-30': 'q326'}
MON = {'2024-12-31': 'dec24', '2025-03-31': 'mar25', '2025-06-30': 'jun25', '2025-09-30': 'sep25', '2025-12-31': 'dec25', '2026-03-31': 'mar26', '2026-06-30': 'jun26', '2026-09-30': 'sep26'}
# My split, for display and for the fit only: share of earlier-period money that is US brain, and share of lung sales in the US
LATE_US, LUA_US = .75, .45
PRIOR = {'q424': 13.2, 'q125': 10.576, 'q225': 7.851, 'q325': 9.695, 'q425': 3.6, 'q126': 9.62, 'q226': 8.771, 'q326': 14.011}      # Q4 24 and Q4 25 are my estimates (year less nine months, with true-ups)
LUA = {'q424': 0.0, 'q125': 1.5, 'q225': 2.4, 'q325': 3.1, 'q425': 3.5, 'q126': 3.1, 'q226': 5.4, 'q326': 8.2}
LUA_USQ = {'q226': 1.9, 'q326': 2.3}
PAX = {'q226': 1.6, 'q326': 3.7}
USR = {'q424': 107.2}; CNR = {'q424': 2.0}
OV = {'st_inv': ['HeldToMaturitySecuritiesCurrent', 'ShortTermInvestments'], 'cash_restricted_total': ['NoSuchTag'], 'debt_nc': ['LongTermLineOfCredit', 'ConvertibleLongTermNotesPayable', 'ConvertibleDebtNoncurrent', 'LongTermDebtNoncurrent', 'ConvertibleNotesPayable', 'LongTermNotesPayable', 'LongTermDebt'],
      'debt_cur': ['LongTermDebtCurrent', 'ConvertibleNotesPayableCurrent', 'ConvertibleDebtCurrent', 'DebtCurrent'], 'ap': ['AccountsPayableTradeCurrent', 'AccountsPayableCurrent']}

def history():
    seg = {'A': {}, 'Q': {}}; kp = {'A': {}, 'Q': {}}; REV = {'q424': 161.27, 'q125': 154.99, 'q225': 158.81, 'q325': 167.20, 'q425': 174.35, 'q126': 174.06, 'q226': 183.58, 'q326': 193.40}
    prev = None
    for e, q in QN.items():
        us, cn = USR.get(q) or fv('rev_us_'+q), CNR.get(q) or fv('rev_cn_'+q); la, lu, px = PRIOR[q], LUA[q], PAX.get(q, 0.0); lus = LUA_USQ.get(q, lu*LUA_US)
        g = us-la*LATE_US-lus-px; seg['Q'][e] = {'seg_gus': g, 'seg_gex': None, 'seg_late': la, 'seg_cn': cn, 'seg_lua': lu, 'seg_pax': px, 'seg_l2': 0.0, 'seg_d58': 0.0}
        a = {c: fv(f'act_gio_{c}_{MON[e]}') for c in ('us', 'de', 'fr', 'jp', 'oth')}; k = {'k_act': fv('act_gio_'+MON[e]), 'k_us': a['us'], 'k_lua': fv('act_lua_'+MON[e]), 'k_pax': fv('act_pax_'+MON[e]) if 'act_pax_'+MON[e] in FACT else 0}
        k['k_rx'] = fv('rx_gio_us_'+q) if 'rx_gio_us_'+q in FACT else None
        if prev: k['k_npm'] = g/3/((a['us']+prev)/2)*1000
        prev = a['us']; kp['Q'][e] = k
    for y, la, lu in (('23', 17.249, 0.0), ('24', 36.401, 0.0), ('25', 22.995, 10.5)):
        us, cn = fv('rev_us_fy'+y), fv('rev_cn_fy'+y); seg['A'][f'20{y}-12-31'] = {'seg_gus': us-la*LATE_US-lu*LUA_US, 'seg_gex': None, 'seg_late': la, 'seg_cn': cn, 'seg_lua': lu, 'seg_pax': 0.0, 'seg_l2': 0.0, 'seg_d58': 0.0}
    kp['A'] = {'2024-12-31': {'k_act': 4077, 'k_us': 2161, 'k_rx': 3778, 'k_lua': 49, 'k_pax': 0}, '2025-12-31': {'k_act': 4464, 'k_us': 2251, 'k_rx': 3775, 'k_lua': 156, 'k_pax': 0}}
    H, src = standard('NVCR', override=OV, seg=seg, kpis=kp)
    H['A'] = {e: v for e, v in H['A'].items() if e >= '2023-12-31'}; H['Q'] = {e: v for e, v in H['Q'].items() if e in QN}
    for fr in H:
        for o in H[fr].values(): o['seg_gex'] = o['rev']-sum(o[k] for k in ('seg_gus', 'seg_late', 'seg_cn', 'seg_lua', 'seg_pax'))
    for y in ('2024', '2025'): H['Q'][y+'-12-31']['shares_wtd'] = 4*H['A'][y+'-12-31']['shares_wtd']-(sum(H['Q'][f'{y}-{x}']['shares_wtd'] for x in ('03-31', '06-30', '09-30')) if y == '2025' else 3*107.6)
    src = [s for s in src if (s[1] == 'A' and s[2] in H['A']) or (s[1] == 'Q' and s[2] in QN)]
    src += [(r['description'], '', r['period_or_asof'], r['value']+' '+r['unit'], r['id'], r['type'], r['source_url'], '2026-12-25') for r in FACT.values()]
    return H, src

# ------------------------------------------------------------------ helpers for extra tabs
def sc(m, n, k): return f'{n}!$D${m.sr[k]}'
def widths(ws, a, rest, last=None):
    ws.column_dimensions['A'].width = a
    for j in range(2, 16): ws.column_dimensions[L(j)].width = rest
    if last: ws.column_dimensions[last[0]].width = last[1]
def notes(m, ws, r, ts):
    for i, t in enumerate(ts): m.put(ws, r+i, 1, t, italic=True)
def table(m, ws, r, rows, blue=True):
    """label, value, format, note"""
    for i, (a, v, f, w) in enumerate(rows): m.put(ws, r+i, 1, a); m.put(ws, r+i, 2, v, f, '0000FF' if blue and not isinstance(v, str) else None); m.put(ws, r+i, 3, w)
LATE = []
def late(f): return lambda m, ws: LATE.append((f, ws))      # tabs that need Valuation or BuyZone first
def first(f):
    def g(m, ws):
        m.X = {}; LATE.clear(); zone = m.buyzone
        def after():
            zone(); by_strike(m)
            for fn, w in LATE: fn(m, w)
            for n in CASES:
                for k in m.c['xkeys']:
                    if k in m.X: m.put(m.sheets[n], m.pos['z_'+k], m.col['fy', 0], '='+m.X[k], 'n2')
        m.buyzone = after; f(m, ws)
    return g
WK = 'now mo_hi mo_lo flat rx0 px5 px10 fee norival rival rival28 late0 pax0 pax2 pax15 lua0 l2_0 l2_1 d58_0 d58_1 mya cn0 fr25 rd_hi lev tax nol cost cost_ sbc sbc_ bm13 bm19 bear339 cut units r10 r105 r12 m_lo m_hi peer xold noind oldind half gapall thin bear8 today dcfo nosale prem rd9 m9 o_rd o_lo o_hi o_worse tm0 cons gd_hi gd_lo snow s_hi s_lo'.split()
XKEYS = ['ratio', 'ratio_x']+[f'{a}_{n}' for a in ('own5', 'peer5', 'eb5', 'old5', 'shx', 'p5x') for n in ('bear', 'base', 'bull')]+['g5_bear', 'g5_base', 'g5_bull', 'or_be', 'or_ba', 'or_bu', 'pw_l2', 'pw_d58', 'us_pace', 'us_yr', 'npm25', 'npm26', 'pen31_bear', 'pen31_base', 'pen31_bull', 'bo_bear', 'bo_base', 'bo_bull', 'bo_w', 'bo_m_bear', 'bo_m_base', 'bo_m_bull', 'nu_base', 'nu_bull', 'brain26', 'brain31_bear', 'brain31_base', 'brain31_bull', 'gb_bear', 'gb_base', 'gb_bull', 'idea_px', 'idea_pv', 'idea_x', 'idea_rev', 'evs_now', 'claims', 'fdadd', 'mcr_net']+[f'w_{k}_{a}' for k in WK for a in ('be', 'ba', 'bu', 'w', 'lo', 'hi')]

CTRY = [('us', 'United States'), ('de', 'Germany'), ('fr', 'France'), ('jp', 'Japan'), ('ot', 'Other countries')]
def drivers_tab(m, ws):
    m.title('BrainDrivers', 'What moved brain sales: patients, starts, months and price', 'Patients are published. Starts by country stopped after 2025. Months and price are my sums. Late money is taken out.')
    es = list(QN); m.head(ws, 4, ['', *[m.ql(__import__('datetime').date.fromisoformat(e)) for e in es], 'Source']); r = 4
    for k, lab in (('us', 'United States'), ('de', 'Germany'), ('fr', 'France'), ('jp', 'Japan'), ('oth', 'Other countries')):
        r += 1; m.put(ws, r, 1, 'Patients: '+lab); [m.put(ws, r, 2+j, fv(f'act_gio_{k}_{MON[e]}'), 'n0', '0000FF') for j, e in enumerate(es)]; m.put(ws, r, 10, 'Quarterly releases')
    r += 1; m.put(ws, r, 1, 'Patients: all', bold=True); [m.put(ws, r, 2+j, f'=SUM({L(2+j)}5:{L(2+j)}9)', 'n0', bold=True) for j in range(8)]
    r += 1; m.put(ws, r, 1, 'US starts in the quarter'); [m.put(ws, r, 2+j, fv('rx_gio_us_'+q), 'n0', '0000FF') for j, q in enumerate(QN.values()) if 'rx_gio_us_'+q in FACT]; m.put(ws, r, 10, 'Not published since Q1 2026')
    r += 1; m.put(ws, r, 1, 'US months per start (patients over starts a month)'); [m.put(ws, r, 2+j, f'=AVERAGE({L(1+j)}5,{L(2+j)}5)/({L(2+j)}11/3)', 'n1') for j in range(1, 5)]; [m.put(ws, r, 2+j, f'=AVERAGE({L(1+j)}5,{L(2+j)}5)/(3775/12)', 'n1') for j in range(5, 8)]; m.put(ws, r, 10, '2026 on 3,775 starts, as in 2025. That gives 7.4, above every year on record. So I think starts rose')
    r += 1; m.put(ws, r, 1, 'US brain sales without late money, $m'); [m.put(ws, r, 2+j, '='+m.h('Q', 'seg_gus', e), 'm') for j, e in enumerate(es)]; m.put(ws, r, 10, 'My split: 75% of late money and 45% of lung sales are US (lung: reported for Q2 and Q3 2026)')
    r += 1; m.put(ws, r, 1, 'US net price per patient-month, $', bold=True); [m.put(ws, r, 2+j, f'={L(2+j)}13/3/AVERAGE({L(1+j)}5,{L(2+j)}5)*1000000', 'n0', bold=True) for j in range(1, 8)]
    r += 1; m.put(ws, r, 1, 'Brain sales outside US and China, without late money, $m'); [m.put(ws, r, 2+j, '='+m.h('Q', 'seg_gex', e), 'm') for j, e in enumerate(es)]
    r += 1; m.put(ws, r, 1, 'Same, net price per patient-month, $'); [m.put(ws, r, 2+j, f'={L(2+j)}15/3/AVERAGE({L(1+j)}10-{L(1+j)}5,{L(2+j)}10-{L(2+j)}5)*1000000', 'n0') for j in range(1, 8)]
    r += 2; m.head(ws, r, ['The six-year record, US', '2020', '2021', '2022', '2023', '2024', '2025', 'Sep 2026', 'Source']); h = r
    HIST = [('Brain patients at the end (2021, 2022 with Canada; 2020, 2023 with a few chest-lining patients)', (2193, 2272, 2191, 2162, 2161, 2251, 2324), 'n0', 'Yearly releases'), ('New prescriptions in the year', (3871, 3781, 3823, None, 3778, 3775, None), 'n0', '10-K 2022; releases'), ('Prescriptions in the last quarter', (962, 966, 956, 960, 897, 950, None), 'n0', 'Yearly releases')]
    for i, (lab, v, f, w) in enumerate(HIST): m.put(ws, h+1+i, 1, lab); [m.put(ws, h+1+i, 2+j, x, f, '0000FF') for j, x in enumerate(v) if x]; m.put(ws, h+1+i, 9, w)
    m.put(ws, h+4, 1, 'Months: patients over the last quarter\'s starts a month', bold=True); [m.put(ws, h+4, 2+j, f'={L(2+j)}{h+1}/({L(2+j)}{h+3}/3)', 'n1', bold=True) for j in range(6)]
    q = h+6; m.head(ws, q, ['Pace of US patients a year, and my rule', 'Pace', 'Used for'])
    for i, (lab, f, w) in enumerate((('2020 to 2024', f'=(F{h+1}/B{h+1})^(1/4)-1', 'Bear'), ('2020 to September 2026', f'=(H{h+1}/B{h+1})^(1/5.75)-1', 'Base, half'), ('2023 to September 2026 (2,145 without the chest-lining use)', f'=(H{h+1}/2145)^(1/2.75)-1', 'Base, half; bull, half'), ('Last twelve months', '=I5/E5-1', 'Bull, half'), ('Base: halfway', f'=(B{q+2}+B{q+3})/2', 'To 2031, then 1.0%'), ('Bull: halfway', f'=(B{q+3}+B{q+4})/2', 'To 2031, then 3.5% fading to 1.5%'))): m.put(ws, q+1+i, 1, lab, bold=i > 3); m.put(ws, q+1+i, 2, f, 'p1', bold=i > 3); m.put(ws, q+1+i, 3, w)
    m.X['us_pace'] = f'BrainDrivers!$B${q+2}'; m.X['us_yr'] = f'BrainDrivers!$B${q+4}'
    m.put(ws, q+8, 1, 'US patients who suit the device'); m.put(ws, q+8, 2, 8200, 'n0', '0000FF'); m.put(ws, q+8, 3, K10)
    m.head(ws, q+10, ['US net price on a yearly basis, $ a month', '2025', '9M 2026', 'How']); z = q+11
    m.put(ws, z, 1, 'Sales without late money, quarter by quarter, $m'); m.put(ws, z, 2, '=SUM(C13:F13)', 'm'); m.put(ws, z, 3, '=SUM(G13:I13)', 'm')
    m.put(ws, z+1, 1, 'Late money: sum of the quarters'); m.put(ws, z+1, 2, sum(PRIOR[k] for k in ('q125', 'q225', 'q325', 'q425')), 'm', '0000FF'); m.put(ws, z+1, 3, PRIOR['q126']+PRIOR['q226']+PRIOR['q326'], 'm', '0000FF')
    m.put(ws, z+2, 1, 'Late money: as filed for the whole period'); m.put(ws, z+2, 2, 22.995, 'm', '0000FF'); m.put(ws, z+2, 3, 19.606, 'm', '0000FF'); m.put(ws, z+2, 4, 'The gap is money for earlier quarters of the same year. It belongs in the price')
    m.put(ws, z+3, 1, 'US net price per patient-month, $', bold=True); m.put(ws, z+3, 2, f'=(B{z}+{LATE_US}*(B{z+1}-B{z+2}))/3/(AVERAGE(B5,C5)+AVERAGE(C5,D5)+AVERAGE(D5,E5)+AVERAGE(E5,F5))*1000000', 'n0', bold=True); m.put(ws, z+3, 3, f'=(C{z}+{LATE_US}*(C{z+1}-C{z+2}))/3/(AVERAGE(F5,G5)+AVERAGE(G5,H5)+AVERAGE(H5,I5))*1000000', 'n0', bold=True); m.X['npm26'] = f'BrainDrivers!$C${z+3}'; m.X['npm25'] = f'BrainDrivers!$B${z+3}'
    pool = q+8
    r = z+5; m.head(ws, r, ['US brain in my cases', *m.fyl]); ok = []
    for n in CASES:
        for lab, f, fmt in ((f'{n}: months per start', lambda y: m.ref(n, 'mo_us', 'fy', y), 'n1'), (f'{n}: patients', lambda y: m.ref(n, 'act_us', 'fy', y), 'n0'), (f'{n}: starts over the suited pool (pool grows 1% a year)', lambda y: f"{m.ref(n,'rx_us','fy',y)}/($B${pool}*1.01^{y})", 'p')):
            r += 1; m.put(ws, r, 1, lab); [m.put(ws, r, 2+y, '='+f(y), fmt) for y in range(11)]
        ok.append(f'MAX(BrainDrivers!B{r}:L{r})<=0.6'); m.X[f'pen31_{n.lower()}'] = f'BrainDrivers!$G${r}'
    m.checks.append(('BrainDrivers: no case treats more than 60% of suited US patients', '=AND('+','.join(ok)+')')); widths(ws, 58, 11, ('C', 14))

def payers(m, ws):
    m.title('Payers', 'Who pays, how much, and how the price can fall', 'The list price means little. What arrives after refusals and discounts is far lower.'); m.head(ws, 4, ['Medicare, brain device', '2020', '2021', '2022', '2023', '2024'])
    for i, (lab, k, f) in enumerate((('Patients', 'ben', 'n0'), ('Months paid', 'clm', 'n0'), ('Allowed per month, $', 'rate', 'n0'))): m.put(ws, 5+i, 1, lab); [m.put(ws, 5+i, 2+j, fv(f'mcr_{k}_{y}'), f, '0000FF') for j, y in enumerate(range(2020, 2025))]
    m.put(ws, 8, 1, 'Months per patient in the year'); [m.put(ws, 8, 2+j, f'={L(2+j)}6/{L(2+j)}5', 'n1') for j in range(5)]; m.put(ws, 9, 1, 'Total allowed, $m'); [m.put(ws, 9, 2+j, f'={L(2+j)}6*{L(2+j)}7/1000000', 'm') for j in range(5)]
    m.head(ws, 11, ['Price ladder, US$ a month', 'Value', 'Source'])
    table(m, ws, 12, [('US list price, lung device', 24700, 'n0', JPM), ('Average amount billed to Medicare, 2024', 20930, 'n0', MED), ('Allowed by Medicare, 2024', 15659, 'n0', MED), ('My US net price, all payers, nine months of 2026', '='+m.X['npm26'], 'n0', 'BrainDrivers tab'), ('Net over Medicare fee', '=B15/B14', 'p', 'Refused and unpaid claims, and payers below the Medicare fee, take the rest'), ('Net over list', '=B15/B12', 'p', ''), ('All federal payers, $m a month', 13, 'm', 'Company filing, 30 January 2026, about 40% of US sales'), ('Traditional Medicare share of US sales, 2024', '=F9/391.8', 'p', 'Medicare Advantage is not in the file')]); m.X['mcr_net'] = 'Payers!$B$16'
    m.head(ws, 21, ['Ways the price can fall', 'Reach', 'What I found and what I do'])
    for i, (a, b, c) in enumerate((('Medicare competitive bidding', 'About 40% of US sales', 'The next round (from 1 January 2028) lists pumps, sensors, braces and supplies. The device code E0766 is not on it. I count no cut in base. WhatIf row "Medicare fee" shows a 20% cut on 40% of US sales'), ('A second maker in the US', 'All US sales', 'None approved. A maker needs its own full FDA filing. Base and bull carry a 20% chance of one from 2032. WhatIf shows it for certain'), ('France', 'About 10% of sales', 'Listing ends 15 March 2028. Cuts of 25%, 9% and 3% in my cases'), ('Japan', 'About 6%', 'Prices are reset every two years. Slow fall in all cases'), ('Value studies', 'New uses', 'France: EUR 232,739 a good year of life in brain. US pancreas study: $1.0M. Both far above usual limits, so new uses start with a weak hand'))): [m.put(ws, 22+i, 1+j, v) for j, v in enumerate((a, b, c))]
    m.head(ws, 28, ['Net price in my cases, US$ a month', *m.fyl]); r = 28
    for n in CASES:
        for k, lab in CTRY[:3]: r += 1; m.put(ws, r, 1, f'{n}: {lab}'); [m.put(ws, r, 2+y, f"={m.ref(n,'npm_'+k,'fy',y)}*1000", 'n0') for y in range(11)]
    widths(ws, 54, 13)

def new_uses(m, ws):
    X = m.X; m.title('NewUses', 'Each new use on its own line, with its own odds', 'Sales below are after odds. Weighted by the case odds, the odds of a trial win come back to my starting estimate.')
    m.head(ws, 4, ['Trial', 'Trial works', 'Approval after that', 'My haircut', 'Together', *CASES, 'Weighted', 'Why'])
    for i, (lab, a, b, c, k, x, w) in enumerate((('First-line lung (LUNAR-2, October 2028)', .477, .80, .90, 'p_l2', 'pw_l2', 'Late-stage cancer trials win 47.7% of the time (BIO, 495 trials); Novocure 4 of 7. FDA approved 4 of its 5 full filings. Haircut: open label, and one combination trial with the same drug class was stopped at 15 patients'), ('New brain cancer with an immune drug (D58, first half 2029)', .477, .90, .58, 'p_d58', 'pw_d58', 'The drug is what is tested. Three large trials of this class in brain cancer failed (CheckMate 143, 498 and 548)'))):
        r = 5+i; m.put(ws, r, 1, lab); [m.put(ws, r, 2+j, v, 'p', '0000FF') for j, v in enumerate((a, b, c))]; m.put(ws, r, 5, f'=B{r}*C{r}*D{r}', 'p', bold=True); [m.put(ws, r, 6+j, '='+sc(m, n, k), 'p') for j, n in enumerate(CASES)]; m.put(ws, r, 9, '='+'+'.join(f"{L(6+j)}{r}*{sc(m,n,'prob')}" for j, n in enumerate(CASES)), 'p', bold=True); m.put(ws, r, 10, w); X[x] = f'NewUses!$I${r}'
    m.checks.append(('NewUses: weighted trial odds sit within 2 points of the starting estimate', '=AND(ABS(NewUses!I5-NewUses!E5)<0.02,ABS(NewUses!I6-NewUses!E6)<0.02)'))
    m.head(ws, 8, ['Gets nothing in any case', 'Evidence', 'Why'])
    for i, (a, b, c) in enumerate((('Cancer spread to the brain (Mya)', 'Main goal met, hazard ratio 0.72', 'Refused by the FDA on 9 November 2026 for uncertain benefit. The company wants a route without a new trial. No date. WhatIf shows a 25% chance'), ('Ovary', 'Hazard ratio 1.01 in 558 patients', 'Failed'), ('Earlier start in brain (TRIDENT)', 'Hazard ratio 0.953 in 981 patients', 'Failed'), ('Pancreas that has spread (PANOVA-4)', '78 patients', 'No control group'), ('LUNAR-4, KEYNOTE B36', '31 and 15 patients', 'Stopped early'))): [m.put(ws, 9+i, 1+j, v) for j, v in enumerate((a, b, c))]
    m.head(ws, 15, ['Sales after odds, $m', *m.fyl]); r = 15
    for n in CASES:
        q = r+1
        for k, lab in (('lua', 'lung and mesothelioma, today\'s use'), ('pax', 'pancreas'), ('l2', 'first-line lung'), ('d58', 'brain with immune drug')): r += 1; m.put(ws, r, 1, f'{n}: {lab}'); [m.put(ws, r, 2+y, '='+m.ref(n, 'rev_'+k, 'fy', y), 'm') for y in range(11)]
        r += 1; m.put(ws, r, 1, f'{n}: all new uses, share of sales', bold=True); [m.put(ws, r, 2+y, f"=SUM({L(2+y)}{q}:{L(2+y)}{q+3})/{m.ref(n,'rev','fy',y)}", 'p', bold=True) for y in range(11)]
        if n != 'Bear': X['nu_'+n.lower()] = f'NewUses!$G${r}'
    r += 2; m.head(ws, r, ['How far do the uses reach?', *CASES, 'Pool', 'Source']); q = r
    for i, (lab, f, pool, fmt, w) in enumerate((('Lung patients treated a year, 2031 (4 months each)', lambda n: f"{m.ref(n,'act_lua','fy',5)}*3", 30000, 'n0', 'US second-line pool, company estimate. Mine is a world figure'), ('Pancreas starts, 2031', lambda n: m.ref(n, 'rx_pax', 'fy', 5), 15000, 'n0', 'US pool, company estimate'), ('First-line lung if the trial wins, 2036, $m', lambda n: m.ref(n, 'l2_n', 'fy', 10), None, 'm0', 'No sourced count of suited first-line patients. The second-line pool of 30,000 is a floor'))): m.put(ws, q+1+i, 1, lab); [m.put(ws, q+1+i, 2+j, '='+f(n), fmt) for j, n in enumerate(CASES)]; m.put(ws, q+1+i, 5, pool, 'n0', '0000FF'); m.put(ws, q+1+i, 6, w)
    notes(m, ws, q+5, ['Pancreas launch: 169, 418, 238 new prescriptions; 83, 285, 276 patients. In the trial 13.0% of device patients withdrew consent against 4.9%, and 7.0% became operable against 10.1%. US FDA summary P250034.', 'US lung patients through 2026: 106, 99, 97.']); widths(ws, 56, 12, ('J', 60))

def brain_only(m, ws):
    X = m.X; m.title('BrainOnly', 'What the brain business is worth alone, if every trial stops', 'A buyer or a hard board stops all trials and both launches at the end of 2027 and runs the brain device for cash. Patients, price and unit cost are those of each case. Years with a loss count as zero after 2027: the owner would stop.')
    m.head(ws, 4, ['Yearly cost to run it, $m in 2028', 'Value', 'Source'])
    table(m, ws, 5, [('Research: product care, safety and small studies', 60, 'm', 'Novocure spent 26 on product design and 20 on early science in 2025. In 2018, before the big trials, all research cost 51'), ('Selling', 160, 'm', '174 in 2022, share pay included, the last year before the lung launch'), ('General', 95, 'm', '133 in 2022, share pay included. About 128 in 2026 without it'), ('Share pay', 45, 'm', 'My estimate: 40 in 2018 with 750 fewer staff'), ('Growth of these costs a year', .025, 'p', 'My assumption'), ('One-time cost to stop, 2027', 60, 'm', 'My estimate: about three months of trial and launch spending'), ('Growth after 2036', .01, 'p', 'Same in every case; patents have ended by then')])
    r = 13; ok = []
    for n in CASES:
        R = lambda k, y: m.ref(n, k, 'fy', y); q = r; m.head(ws, r, [f'{n} case, $m', *m.fyl[1:]]); W = sc(m, n, 'wacc')
        rows = [('Brain sales, late money and China in', lambda y, c: f"{R('rev_gus',y)}+{R('rev_gex',y)}+{R('rev_late',y)}+{R('rev_cn',y)}", 'm'), ('Making and serving, wear included', lambda y, c: f"{R('act_all',y)}*{R('cpm',y)}*12/1000+0.66*{R('rev_cn',y)}+0.8*{R('dep',y)}", 'm'),
                ('Research, selling, general, share pay', lambda y, c: '=0' if y == 1 else f'SUM($B$5:$B$8)*(1+$B$9)^{y-2}', 'm'), ('Operating profit', lambda y, c: f"{R('ebit',1)}-$B$10" if y == 1 else f'{c}{q+1}-{c}{q+2}-{c}{q+3}', 'm'), ('   margin', lambda y, c: f'{c}{q+4}/{c}{q+1}', 'p'), ('After tax', lambda y, c: f"{c}{q+4}-MAX(0,{c}{q+4})*{sc(m,n,'tax_rate')}-{sc(m,n,'min_tax')}", 'm'), ('Worth today', lambda y, c: f"{c}{q+6}/(1+{W})^{R('t',y)}", 'm')]
        for i, (lab, f, fmt) in enumerate(rows):
            m.put(ws, q+1+i, 1, lab, bold=i == 3)
            for y in range(1, 11): v = f(y, L(1+y)); m.put(ws, q+1+i, 1+y, v if v[0] == '=' else '='+v, fmt, bold=i == 3)
        V = m.val; m.put(ws, q+8, 1, 'Value per share: brain business alone', bold=True)
        m.put(ws, q+8, 2, f"=(B{q+7}+SUMIF(C{q+7}:K{q+7},\">0\")+MAX(0,K{q+7})*(1+$B$11)/({W}-$B$11)+{V(n,'cash0')}+{V(n,'debt0')})/{m.named['sh_fd']}", 'px', bold=True); m.put(ws, q+8, 3, 'Whole company in this case, on cash flow too'); m.put(ws, q+8, 6, '='+V(n, 'dcf'), 'px')
        X['bo_'+n.lower()] = f'BrainOnly!$B${q+8}'; X['bo_m_'+n.lower()] = f'BrainOnly!$C${q+5}'; r = q+10
    m.put(ws, r, 1, 'Weighted by the case odds', bold=True); m.put(ws, r, 2, '='+'+'.join(f"{sc(m,n,'prob')}*{X['bo_'+n.lower()].split('!')[1]}" for n in CASES), 'px', bold=True); X['bo_w'] = f'BrainOnly!$B${r}'
    notes(m, ws, r+2, ['The board is not likely to do this by choice. It just enlarged the share plan, and its 2027 pay goals reward sales of $865M, not profit. The new chief executive moves money from LUNAR-2 (about $90M saved) to pancreas, not to owners.', 'I expect the board to keep both big trials to their results in 2028 and 2029 and to cut only after a failure. That is the bear case. It ends with own costs of 390 in 2031, above the sum here, because no stalled maker on record cut as deep.', 'The $200M loan is due on a takeover. It is taken off in full here.'])
    r += 6; m.head(ws, r, ['Brain sales outside China, late money out, $m', '2026', *m.fyl[2:7], '2026 to 2031, a year'])
    a26 = '+'.join(m.h('Q', k, e) for k in ('seg_gus', 'seg_gex') for e in ('2026-03-31', '2026-06-30', '2026-09-30'))
    for n in CASES:
        r += 1; m.put(ws, r, 1, n); m.put(ws, r, 2, f"={a26}+{m.ref(n,'rev_gus','fq',0)}+{m.ref(n,'rev_gex','fq',0)}", 'm0'); [m.put(ws, r, 1+y, f"={m.ref(n,'rev_gus','fy',y)}+{m.ref(n,'rev_gex','fy',y)}", 'm0') for y in range(2, 6)]; m.put(ws, r, 8, f'=(F{r}/B{r})^(1/5)-1', 'p1', bold=True)
        X['gb_'+n.lower()] = f'BrainOnly!$H${r}'; X['brain31_'+n.lower()] = f'BrainOnly!$F${r}'
        if n == 'Base': X['brain26'] = f'BrainOnly!$B${r}'
    ws.cell(r-3, 3).value = m.fyl[2]; ws.cell(r-3, 7).value = ''; widths(ws, 54, 12)

def rivals(m, ws):
    m.title('RivalsPatents', 'Which markets can a Chinese maker reach, and when?', 'The filings give one range for US patents: 2025 to 2041. They do not say which date covers what. So I use a range and show the effect.'); m.head(ws, 4, ['Market', 'Share of Q3 2026 sales', 'Can a Chinese maker sell there now?', 'What it still needs', 'My date: early', 'My date: base', 'My date: late'])
    q = '2026-09-30'; T = m.h('Q', 'rev', q); D = [('China', f"={m.h('Q','seg_cn',q)}/{T}", 'Yes. Two are approved: Antai Kangcheng (December 2025) and Healthy Life (December 2026). Healthy Life reports its own trial: 27.6 against 19.9 months', 'Nothing. Zai Lab already blames rivals for lower sales', 2026, 2026, 2026), ('Other countries that accept Chinese data', None, 'Not found', 'Local approval; the first patents have ended', 2028, 2030, 2034), ('Europe', '=(24.948+18.722)/193.396', 'No approval found', 'A European certificate and a place on each payer\'s list. France and Germany judge on own evidence', 2028, 2031, 2036), ('Japan', '=14.519/193.396', 'No', 'Approval, usually with local data, and a price', 2029, 2032, 2037), ('United States', '=111.901/193.396', 'No', 'A full FDA filing. The agency wants data that fit US patients. Newer US patents run to 2041', 2029, 2032, 2041)]
    for i, x in enumerate(D):
        for j, v in enumerate(x): m.put(ws, 5+i, 1+j, v, 'p' if j == 1 else 'i' if j > 3 else None, '0000FF' if j > 3 else None)
    m.head(ws, 12, ['What it does to value, $ a share', 'Weighted value', 'Change', 'Rule'])
    m.rv = ws; notes(m, ws, 17, ['The barrier today is not the old patents. It is the approvals, the payer contracts, the service staff and years of data. The 10-K itself says rivals may use expired methods for "less sophisticated" devices.', 'Novocure sued FieldCure in Florida in 2022 over US patent 8,715,203. I found no outcome.', 'The dates and the 20% are my judgment. No source gives them. I found no US or European filing and no trial site outside China.']); widths(ws, 40, 16, ('C', 60)); ws.column_dimensions['D'].width = 60

def claims(m, ws):
    X = m.X; m.title('CashAndShares', 'Cash, the loan, and everything that can become a share', '$ millions unless shown.'); m.head(ws, 4, ['Cash and loan', 'Value', 'Source'])
    table(m, ws, 5, [('Cash and short investments, 30 September 2026', 463.479, 'm', Q10), ('Restricted cash, not counted', 10.106, 'm', Q10), ('Loan, face value', 200, 'm', Q10+'. Eight payments of 25 from Q3 2027 to Q2 2029. Due on a takeover'), ('Loan, book value', 196.337, 'm', 'The gap to face value is booked as interest over time'), ('Loan, true yearly cost', .117, 'p1', Q10), ('Convertible notes', 0, 'm', 'The $575M zero-coupon note was repaid in full by November 2025')])
    m.head(ws, 13, ['Shares, millions', 'Count', 'Strike or cost not yet booked, $', 'How it is counted'])
    D = [('Shares issued, 23 October 2026', 116.915959, None, 'In full')]+[(a, n, k, 'Only above the strike, at each case\'s own price in each year') for a, n, k in OPTS]+[('Stock units judged likely', 9.022370, RSU_K, 'Unbooked cost is in my future share pay, so it works like a strike'), ('Stock units tied to goals not judged likely', 1.800308, 15.44, 'Nothing is booked yet. They count once the price is above their full cost')]
    for i, (a, n, k, w) in enumerate(D): m.put(ws, 14+i, 1, a); m.put(ws, 14+i, 2, n, 'n3', '0000FF'); m.put(ws, 14+i, 3, k, 'px', '0000FF'); m.put(ws, 14+i, 4, w)
    z = 13+len(D); m.put(ws, z+1, 1, 'Every share that exists or is promised', bold=True); m.put(ws, z+1, 2, f'=SUM(B14:B{z})', 'n3', bold=True); m.put(ws, z+2, 1, 'Above the shares issued', bold=True); m.put(ws, z+2, 2, f'=B{z+1}/B14-1', 'p1', bold=True); m.put(ws, z+3, 1, 'My count at today\'s price'); m.put(ws, z+3, 2, '='+m.named['sh_fd'], 'n3'); m.put(ws, z+4, 1, 'Free to grant in both plans, not counted'); m.put(ws, z+4, 2, 19.977043, 'n3', '0000FF'); m.put(ws, z+4, 4, 'Future share pay is a cost in the cash flows and adds shares each year')
    X['claims'] = f'CashAndShares!$B${z+2}'; r = z+6; m.head(ws, r, ['Shares in my cases, millions', *m.fyl])
    for n in CASES: r += 1; m.put(ws, r, 1, n); [m.put(ws, r, 2+y, '='+m.ref(n, 'sh', 'fy', y), 'm') for y in range(11)]
    r += 2; m.head(ws, r, ['Cash in my cases', *m.fyl])
    for n in CASES: r += 1; m.put(ws, r, 1, n); [m.put(ws, r, 2+y, '='+m.ref(n, 'cash', 'fy', y), 'm0') for y in range(11)]
    m.checks.append(('CashAndShares: option bands add up to the reported count and average strike', f'=AND(ABS(SUM(CashAndShares!B15:B{14+len(OPTS)})-9.594161)<0.001,ABS(SUMPRODUCT(CashAndShares!B15:B{14+len(OPTS)},CashAndShares!C15:C{14+len(OPTS)})/9.594161-28.06)<0.05)')); widths(ws, 52, 13)

STALL = ['Inspire Medical', 'Tandem Diabetes', 'Treace Medical']
PEER = [('MMSI', 'Merit Medical'), ('HAE', 'Haemonetics'), ('LIVN', 'LivaNova'), ('LMAT', 'LeMaitre'), ('ITGR', 'Integer'), ('GMED', 'Globus Medical'), ('EW', 'Edwards'), ('INSP', 'Inspire Medical'), ('TNDM', 'Tandem Diabetes'), ('TMCI', 'Treace Medical'), ('AORT', 'Artivion'), ('SIBN', 'SI-BONE'), ('PRCT', 'Procept'), ('PEN', 'Penumbra'), ('IRTC', 'iRhythm')]
def peer_rows():
    out = []
    for t, n in PEER:
        s = market.stats(t, TM_RAW/f'stats_{t}.html'); g = re.search(r'Revenue \(ttm\) [\d.,]+[BMT] ([+-][\d.,]+)%', market.text(TM_RAW/f'overview_{t}.html'))
        out.append((n, t, s['ev'], s['rev'], s['gp'], s['ebitda'], float(g.group(1))/100 if g else None, f'https://stockanalysis.com/stocks/{t.lower()}/statistics/'))
    return out
# ------------------------------------------------------------------ the shared rule for sale multiples (shared/MODEL_GUIDE.md, 26 December 2026)
def industry(m, ws):
    """The industry ratio: what named peers sell for today against the shared formula. From data/processed/industry_peers.csv."""
    m.title('IndustryPeers', 'Industry ratio: what peers sell for today, against the shared formula', '14 of the 15 device makers this file named on 25 December 2026, and six makers of cancer-treatment devices that the second reader named before he saw this list. Penumbra is out: Boston Scientific is buying it, so a bid sets its price. Leases are left out of value, as in this model.')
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
        ('Middle of past companies like it', lambda n, c: f"MIN(12,1.55*EXP(2.4*({F(f'{c}{q+1}',-.2,.6)}+2*{F(f'{c}{q+2}',-.2,.6)})/3+1.5*({F(f'{c}{q+3}',.2,.7)}-0.2)+1.75*{F(f'{c}{q+4}',0,.3)}))", 'n2', 'shared/scripts/fair_multiple.py'), ('Industry ratio to the power one third', lambda n, c: m.X['ratio_x'], 'n3', 'IndustryPeers tab'), ('Share of it used', lambda n, c: f'0.8*{BEARK}' if n == 'Bear' else '1', 'n2', 'Bear: 0.8, then '+str(BEARK)+' times that, so that the bear ends 2031 on the record of past companies that did badly (0.77 of the price for the worst 45% of larger loss makers; screen/frontier/multiples.md, section 8)'),
        ('The rule', lambda n, c: f'{c}{q+5}*{c}{q+6}*{c}{q+7}', 'n2', ''), ('Used', lambda n, c: sc(m, n, f'exit_s{y}'), 'n2', 'Input, two decimals'), ('Same, times EBITDA after stock pay', lambda n, c: f"IF({R(n,'ebitda')}>0,{V(n,'e%d' % y)}/{R(n,'ebitda')},0)", 'x', '0 = no profit'),
        ('Test: my own peers', lambda n, c: peer(n, c), 'n2', peer_why), ('Used before 26 December 2026', lambda n, c: str(old[CASES.index(n)]), 'n2', 'Typed'), ('What the case\'s own later cash flows are worth', lambda n, c: f"{own(n,y)}/{R(n,'rev')}", 'n2', 'For information only: cash flow already has its own weight')]
    for i, (lb, f, fmt, w) in enumerate(rows): m.put(ws, q+1+i, 1, lb, bold=lb in ('Used', 'The rule')); [m.put(ws, q+1+i, 2+j, '='+f(n, L(2+j)), fmt, bold=lb == 'Used') for j, n in enumerate(CASES)]; m.put(ws, q+1+i, 5, w)
    m.checks.append((f'ExitCheck: the {2026+y} multiple used is the rule in every case', '=AND('+','.join(f'ABS({ws.title}!{c}{q+8}-{ws.title}!{c}{q+9})<0.011' for c in 'BCD')+')'))
    if y == 5:
        for k, o in (('own5', 13), ('peer5', 11), ('eb5', 10), ('old5', 12)): m.X.update({f'{k}_{n.lower()}': f'{ws.title}!${c}${q+o}' for n, c in zip(CASES, 'BCD')})
    return q+len(rows)+2
def share_rows(m, ws, r, record):
    m.head(ws, r, ['Shares: diluted count at the end of 2031 over today', *CASES, 'How']); [m.put(ws, r+1, 2+j, f"={m.ref(n,'sh','fy',5)}/{m.named['sh_fd']}", 'n2', bold=True) for j, n in enumerate(CASES)]; m.put(ws, r+1, 1, 'Growth in the share count, times'); m.put(ws, r+1, 5, record+' Past companies: 1.3 in the middle, 1.2 for the best fifth')
    [m.put(ws, r+2, 2+j, f"={m.val(n,'p5')}/{m.G['price']}", 'n2') for j, n in enumerate(CASES)]; m.put(ws, r+2, 1, 'Share price at the end of 2031 over today\'s price')
    t = r+3; m.put(ws, t, 1, 'New shares sold in 2030, m'); m.put(ws, t+1, 1, 'New shares sold in 2031, m'); m.put(ws, t+2, 1, 'Price they get in 2031, $'); m.put(ws, t+3, 1, 'What the case itself is worth in 2031, $'); m.put(ws, t+3, 5, 'Value today, grown at the discount rate. New shares never sell above it, so they add no value')
    for j, n in enumerate(CASES):
        c = 'BCD'[j]; m.put(ws, t, 2+j, f"={m.ref(n,'raise_s','fy',4)}/{m.ref(n,'px','fy',4)}", 'n2'); m.put(ws, t+1, 2+j, f"={m.ref(n,'raise_s','fy',5)}/{m.ref(n,'px','fy',5)}", 'n2'); m.put(ws, t+2, 2+j, f"={m.ref(n,'px','fy',5)}", 'px'); m.put(ws, t+3, 2+j, f"={m.val(n,'val')}*(1+{sc(m,n,'wacc')})^5", 'px')
    m.checks.append(('ExitCheck: new shares are not sold above what the case is worth', '=AND('+','.join(f'OR({ws.title}!{c}{t+1}<0.005,{ws.title}!{c}{t+2}<{ws.title}!{c}{t+3}*1.015)' for c in 'BCD')+')'))
    m.X.update({f'shx_{n.lower()}': f'{ws.title}!${c}${r+1}' for n, c in zip(CASES, 'BCD')}); m.X.update({f'p5x_{n.lower()}': f'{ws.title}!${c}${r+2}' for n, c in zip(CASES, 'BCD')}); return t+5
def exit_tab(m, ws):
    m.exit_ws = ws; m.title('ExitCheck', 'Where the 2031 and 2036 multiples come from', RULE+'It stands at the foot of this tab. The peers and the rule used until then (halfway between the case\'s own later cash flows and peers, losers included) come first, now only as a test.')
    PR = m.c['peers']; m.head(ws, 4, ['Peer', 'EV / sales', 'EV / EBITDA', 'Sales growth', 'EBITDA margin', 'In base and bull group', 'Multiple used', 'Stalled group'])
    for i, x in enumerate(PR):
        r = 5+i; m.put(ws, r, 1, x[0]); m.put(ws, r, 2, x[2]/x[3], 'x', '0000FF'); m.put(ws, r, 3, x[2]/x[5] if x[5] > 0 else 'loss', 'x', '0000FF'); m.put(ws, r, 4, x[6], 'p', '0000FF'); m.put(ws, r, 5, x[5]/x[3], 'p', '0000FF')
        m.put(ws, r, 6, f'=IF(D{r}<0.14,"yes","no")'); m.put(ws, r, 7, f'=IF(F{r}="yes",IF(E{r}>0,C{r},B{r}/0.1),"")', 'x'); m.put(ws, r, 8, f'=B{r}' if x[0] in STALL else '', 'x')
    z = 4+len(PR); m.put(ws, z+1, 1, 'Sale of Nevro, 2025: 250 over sales of 409'); m.put(ws, z+1, 8, '=250/408.5', 'x', '0000FF'); m.put(ws, z+2, 1, 'Sale of Avanos, 2026: 1,272 over sales of 701'); m.put(ws, z+2, 8, '=1272/701.2', 'x', '0000FF'); a = z+3
    m.put(ws, a, 1, 'Middle', bold=True); m.put(ws, a, 7, f'=MEDIAN(G5:G{z})', 'x', bold=True); m.put(ws, a, 8, f'=MEDIAN(H5:H{z+2})', 'x', bold=True); m.put(ws, a, 9, 'A maker without profit counts at its value over 10% of its sales'); V = m.val
    def own(n, y0):
        R = lambda k, y: m.ref(n, k, 'fy', y); w = sc(m, n, 'wacc'); cf = '+'.join(f"{R('ufcf',y)}/(1+{w})^{y-y0-.5}" for y in range(y0+1, 11)); return (f'({cf}+' if cf else '(')+f"({V(n,'fade0')}+{V(n,'tv')})/(1+{w})^{10-y0})"
    for y0, r in ((5, a+3), (10, a+13)):
        R = lambda n, k: m.ref(n, k, 'fy', y0); m.head(ws, r, [f'Year {y0} (FY{26+y0})', *CASES, 'How']); q = r
        rows = [('EBITDA margin after share pay', lambda n, c: f"{R(n,'ebitda')}/{R(n,'rev')}", 'p1', 'Model'), ('Own later cash flows, as a multiple', lambda n, c: f"{own(n,y0)}/{R(n,'rev') if n=='Bear' else R(n,'ebitda_adj')}", 'x', 'Bear: times sales. Base and bull: times EBITDA before share pay'),
                ('Peers, before converting', lambda n, c: f'$H${a}' if n == 'Bear' else f'$G${a}', 'x', 'Middle of the group'), ('Peers, on the engine\'s basis', lambda n, c: f"{c}{q+3}" if n == 'Bear' else f"{c}{q+3}*{R(n,'ebitda')}/{R(n,'ebitda_adj')}", 'x', ''),
                ('Halfway: the rule until 26 December 2026', lambda n, c: f'({c}{q+2}+{c}{q+4})/2', 'x', 'Bear: times sales. Base and bull: times EBITDA before share pay'), ('Halfway, times sales', lambda n, c: f"{c}{q+5}"+('' if n == 'Bear' else f"*{R(n,'ebitda_adj')}/{R(n,'rev')}"), 'n2', ''), ('Peers in full, times sales: the test', lambda n, c: f"{c}{q+4}"+('' if n == 'Bear' else f"*{R(n,'ebitda_adj')}/{R(n,'rev')}"), 'n2', '')]
        for i, (lab, f, fmt, w) in enumerate(rows): m.put(ws, q+1+i, 1, lab, bold=i in (4, 5)); [m.put(ws, q+1+i, 2+j, '='+f(n, L(2+j)), fmt, bold=i in (4, 5)) for j, n in enumerate(CASES)]; m.put(ws, q+1+i, 5, w)
        m.peer_at = getattr(m, 'peer_at', {}); m.peer_at[y0] = q+7
    r = a+24
    for y in (5, 10): r = rule_rows(m, ws, r, y, lambda n, y: f"{m.ref(n,'ebit','fy',y)}/{m.ref(n,'rev','fy',y)}", 'As reported, share pay in it', 'As reported, wear and arrays in it', lambda n, c, y=y: f'{c}{m.peer_at[y]}', 'Peers in full, times sales, above', OLDX[0 if y == 5 else 1], own)
    share_rows(m, ws, r, 'Own record: 103.82m on 22 October 2021 to 116.92m on 23 October 2026, 1.13 times (10-Q cover pages).'); widths(ws, 60, 13)

DEALS = [('Varian (radiation machines, the one big cancer-device winner)', 'Siemens Healthineers', 2020, 16400, 3168, None, 'Fortune, 3 August 2020; sales of fiscal 2020 from SEC data'), ('Cynosure', 'Hologic', 2017, 1650, 433.5, .28, 'https://www.massdevice.com/hologic-buy-cynosure-1-65b-deal/'), ('Volcano', 'Philips', 2015, 1200, 393.7, .57, 'https://www.mddionline.com/business/philips-acquire-volcano-12-billion'), ('Natus Medical', 'ArchiMed', 2022, 1200, 473.4, .29, 'https://www.sec.gov/Archives/edgar/data/878526/000095010322006478/dp171128_ex9901.htm'), ('Avanos Medical', 'American Industrial Partners', 2026, 1272, 701.2, .721, 'https://www.sec.gov/Archives/edgar/data/1606498/000160649826000046/avnsform8k_04132026xex991.htm'), ('Nevro (loser: 0.6 times sales)', 'Globus', 2025, 250, 408.5, .17, 'https://www.sec.gov/Archives/edgar/data/1237831/000119312525021848/d849414dex991.htm'), ('ViewRay (loser: radiation machine, bankrupt July 2023, no buyer)', 'none', 2023, 0, 102.2, None, 'https://elevenflo.com/cases/viewray-inc-1388/analysis; sales of 2022 from SEC data')]
def deals(m, ws):
    X = m.X; m.title('Deals', 'What buyers paid for device makers, losers in', 'Price over the last full year of sales. Natus and Volcano are equity prices, the others company value.'); m.head(ws, 4, ['Company', 'Buyer', 'Year', 'Price, $m', 'Sales, $m', 'Price / sales', 'Premium', 'Source'])
    for i, x in enumerate(DEALS): r = 5+i; [m.put(ws, r, c, v, f, '0000FF' if c > 2 else None) for c, v, f in ((1, x[0], None), (2, x[1], None), (3, x[2], 'i'), (4, x[3], 'm0'), (5, x[4], 'm0'), (7, x[5], 'p'))]; m.put(ws, r, 6, f'=D{r}/E{r}', 'x'); m.put(ws, r, 8, x[6])
    z = 4+len(DEALS); m.put(ws, z+1, 1, 'Middle', bold=True); m.put(ws, z+1, 6, f'=MEDIAN(F5:F{z})', 'x', bold=True); m.put(ws, z+1, 7, f'=MEDIAN(G5:G{z})', 'p', bold=True)
    m.put(ws, z+2, 1, 'Novocure today: company value over sales of the last year', bold=True); m.put(ws, z+2, 6, f"=({m.named['mktcap']}-{m.val('Base','cash0')}-{m.val('Base','debt0')})/{m.ref('Base','ttm','aq',3)}", 'x', bold=True); X['evs_now'] = f'Deals!$F${z+2}'
    notes(m, ws, z+4, ['Accuray, a radiation machine maker with sales of $459M, is still listed. In November 2026 it merged 40 shares into one and swapped $40M of its loan for preferred stock. Company filings.', 'So of four makers of cancer-treatment machines, one was bought dear, one went bankrupt and one had to be rescued by its lender. Novocure is the fourth.'])
    r = z+8; m.head(ws, r, ['Sale of Novocure in my cases', *CASES]); P3 = lambda n: f"{m.val(n,'p5')}/(1+{sc(m,n,'wacc')})^2"
    for i, (lab, f, fmt) in enumerate((('Chance within five years', lambda n: sc(m, n, 'w_cust'), 'p'), ('Share price in the case, end of 2029, $', P3, 'px'), ('Premium', lambda n: sc(m, n, 'prem'), 'p'), ('Worth today, $', lambda n: m.val(n, 'cust'), 'px'), ('Company value paid / sales of that year', lambda n: f"({P3(n)}*(1+{sc(m,n,'prem')})*{m.ref(n,'sh','fy',3)}-{m.ref(n,'cash','fy',3)}+{m.ref(n,'debt','fy',3)})/{m.ref(n,'rev','fy',3)}", 'x'), ('Company value paid / operating profit of the brain business alone', lambda n: f"({P3(n)}*(1+{sc(m,n,'prem')})*{m.ref(n,'sh','fy',3)}-{m.ref(n,'cash','fy',3)}+{m.ref(n,'debt','fy',3)})/BrainOnly!{L(4)}{13+4+10*CASES.index(n)}", 'x'))): m.put(ws, r+1+i, 1, lab); [m.put(ws, r+1+i, 2+j, '='+f(n), fmt) for j, n in enumerate(CASES)]
    notes(m, ws, r+8, ['Five of the 16 companies in the odds list were bought within five years of the start year (31%). I use 20%: the loan falls due, and a buyer must believe one method.']); widths(ws, 60, 14, ('H', 70))

def growth(m, ws):
    X = m.X; m.title('GrowthTest', 'Does it grow at least 15% a year for five years in the bull case?', 'The list rule asks for this. I did not bend the bull to meet it.'); m.head(ws, 4, ['$ millions', *CASES, 'Test']); u = lambda n, y: m.ref(n, 'rev', 'fy', y)
    rows = [('Sales 2026 (nine months reported)', lambda n, c: u(n, 0), 'm0'), ('Sales FY31', lambda n, c: u(n, 5), 'm0'), ('Yearly growth, five years', lambda n, c: f'({c}6/{c}5)^(1/5)-1', 'p1'), ('Sales FY36', lambda n, c: u(n, 10), 'm0'), ('Yearly growth, ten years', lambda n, c: f'({c}8/{c}5)^(1/10)-1', 'p1'), ('Middle growth of the matching group in the odds list', lambda n, c: str(MIDS[CASES.index(n)]), 'p1')]
    for i, (lab, f, fmt) in enumerate(rows): m.put(ws, 5+i, 1, lab, bold='Yearly' in lab); [m.put(ws, 5+i, 2+j, '='+f(n, L(2+j)), fmt, bold='Yearly' in lab) for j, n in enumerate(CASES)]
    m.put(ws, 7, 5, '=IF(D7>=0.15,"Passes in the bull case","Fails in the bull case")', bold=True); X.update(g5_bear='GrowthTest!$B$7', g5_base='GrowthTest!$C$7', g5_bull='GrowthTest!$D$7')
    m.head(ws, 13, ['The board\'s goal and the brokers, $m', '2026', '2027', '2028']); [[m.put(ws, 14+i, 1+j, v, 'm0' if j else None, '0000FF' if j else None) for j, v in enumerate(x)] for i, x in enumerate((('Board goal for full payout, set March 2025', None, 865, None), ('   lowest payout', None, 692, None), ('Brokers', 741, 805, 897)))]
    for i, n in enumerate(CASES): m.put(ws, 17+i, 1, n); [m.put(ws, 17+i, 2+y, '='+u(n, y), 'm0') for y in range(3)]
    notes(m, ws, 21, ['Broker figures for 2029 (1,407) and 2030 (1,740) jump 57% in one year. They come from three or four people and look older than the setbacks of 2026. I do not use them.']); widths(ws, 52, 14, ('E', 40))

def odds_rows(): return [r for r in csv.DictReader(open(P/'odds_rule.csv'))]
def odds_rule(m, ws):
    X = m.X; D = odds_rows(); m.title('OddsRule', 'Case odds from 16 medical device makers that once looked like Novocure', 'Rule written before the count (data/spot_check.md, part 1). First year from 2009 to 2021 with sales of 400 to 1,200 in 2024 dollars, growth of 5% to 25%, gross margin of 55% or more and operating margin under 10%.')
    m.head(ws, 14, ['Company', 'Start', 'Sales, $m', 'Year before', 'Growth that year', 'Gross margin', 'Operating margin', 'End', 'Sales then', 'Growth a year', 'Vote', 'Group', 'Operating margin at the end', 'What became of it', 'Source'])
    for i, d in enumerate(D):
        r = 15+i; [m.put(ws, r, c, v, f, '0000FF' if c > 1 else None) for c, v, f in ((1, d['company'], None), (2, int(d['start_year']), 'i'), (3, float(d['sales_start']), 'm'), (4, float(d['prior_sales']), 'm'), (6, float(d['gross_margin']), 'p'), (7, float(d['op_margin']), 'p'), (8, int(d['end_year']), 'i'), (9, float(d['sales_end']), 'm'), (13, float(d['op_margin_end']), 'p'))]
        m.put(ws, r, 5, f'=C{r}/D{r}-1', 'p'); m.put(ws, r, 10, f'=IF(H{r}>B{r},(I{r}/C{r})^(1/(H{r}-B{r}))-1,0)', 'p1', bold=True); m.put(ws, r, 11, f'=MIN(5,H{r}-B{r})/5', 'n1'); m.put(ws, r, 12, f'=IF(K{r}=0,"no vote",IF(OR(J{r}<0.05,AND(J{r}<0.12,M{r}<-0.1)),"bear",IF(OR(J{r}<0.12,M{r}<-0.1),"base","bull")))'); m.put(ws, r, 14, d['fate']+('. '+d['note'] if d['note'] else '')); m.put(ws, r, 15, d['source'])
    z = 14+len(D); g = lambda c: f'${c}$15:${c}${z}'; m.head(ws, 4, ['Share of votes', *CASES, 'Note'])
    for i, (lo, hi, lab) in enumerate(((.04, .11, 'Lines at 4% and 11%'), (.05, .12, 'Lines at 5% and 12%: the rule'), (.06, .13, 'Lines at 6% and 13%'))):
        r = 5+i; m.put(ws, r, 1, lab, bold=i == 1)
        for j, cr in enumerate((f'{g("J")},"<{lo}"', f'{g("J")},">={lo}",{g("J")},"<{hi}"', f'{g("J")},">={hi}"')): m.put(ws, r, 2+j, f'=SUMIFS({g("K")},{cr})/SUM({g("K")})', 'p', bold=i == 1)
    m.put(ws, 8, 1, 'Middle of the three', bold=True); [m.put(ws, 8, 2+j, f'=AVERAGE({c}5:{c}7)', 'p1', bold=True) for j, c in enumerate('BCD')]; m.put(ws, 9, 1, 'My odds: the same, rounded to 5 points. No shift', bold=True); [m.put(ws, 9, 2+j, '='+sc(m, n, 'prob'), 'p', bold=True) for j, n in enumerate(CASES)]
    m.put(ws, 10, 1, 'A looser list of 24 companies'); [m.put(ws, 10, 2+j, v, 'p', '0000FF') for j, v in enumerate((.46, .32, .22))]; m.put(ws, 10, 5, 'Sales 350 to 1,300, growth 3% to 30%, gross margin 50%, operating margin under 13%')
    m.put(ws, 11, 1, 'Middle operating margin at the end, all with a vote'); m.put(ws, 11, 2, '=MEDIAN('+','.join(f'M{15+i}' for i, d in enumerate(D) if int(d['end_year']) > int(d['start_year']))+')', 'p1'); m.put(ws, 11, 5, 'Novocure itself, left out: 535 in 2021 to 655 in 2025, 5.2% a year')
    m.checks.append(('OddsRule: my odds sit within 3 points of the count', '=AND('+','.join(f'ABS(OddsRule!{c}8-OddsRule!{c}9)<0.03' for c in 'BCD')+')')); X.update(or_be='OddsRule!$B$6', or_ba='OddsRule!$C$6', or_bu='OddsRule!$D$6'); widths(ws, 50, 12, ('N', 60))
def mids():
    import statistics as st
    G = [[], [], []]
    for d in odds_rows():
        n = int(d['end_year'])-int(d['start_year'])
        if n: g = (float(d['sales_end'])/float(d['sales_start']))**(1/n)-1; G[0 if g < .05 else 1 if g < .12 else 2].append(g)
    return [round(st.median(x), 4) for x in G]
MIDS = mids()

def big_idea(m, ws):
    X = m.X; m.title('BigIdea', 'Electric fields as a fourth standard cancer treatment: how big?', 'After surgery, radiation and drugs. Rule set before the first run: it can only count if it is worth at least 1.5 times the bull, is sourced, and is not already in the bull.')
    m.head(ws, 4, ['2036, if fields become standard care in four cancers', 'US patients a year', 'Share treated', 'Months', 'Price a month, $', 'US sales, $m', 'Source'])
    for i, (a, p, s, mo, px, w) in enumerate((('New and returned brain cancer', 9000, .60, 9.5, 14500, 'Company pool of 8,200, grown'), ('Lung, second line', 30000, .20, 5, 10500, 'Company pool'), ('Lung, first line', 30000, .25, 6, 10500, 'No sourced count. The second-line pool is a floor'), ('Pancreas, local', 15000, .40, 6, 11500, 'Company pool'), ('Lung cancer spread to the brain', 16000, .30, 5, 12000, 'Company pool. The FDA refused this use in 2026'))):
        r = 5+i; m.put(ws, r, 1, a); [m.put(ws, r, 2+j, v, f, '0000FF') for j, (v, f) in enumerate(((p, 'n0'), (s, 'p'), (mo, 'n1'), (px, 'n0')))]; m.put(ws, r, 6, f'=B{r}*C{r}*D{r}*E{r}/1000000', 'm0'); m.put(ws, r, 7, w)
    B = lambda k, y=10: m.ref('Bull', k, 'fy', y)
    Z = [('Sales outside the US, share of US sales', .70, 'p', 'About the same as today: 42% of sales come from abroad'), ('Sales, $m', '=SUM(F5:F9)*(1+F10)', 'm0', ''), ('EBITDA margin before share pay', .36, 'p', 'Well above my bull. Shown only: the price is set on sales'), ('Times sales', '='+sc(m, 'Bull', 'exit_s10'), 'x', 'As in the bull in 2036'), ('Cash less debt, $m', f"={B('cash')}-{B('debt')}", 'm0', 'As in the bull'), ('Shares, m', '='+B('sh'), 'm', 'As in the bull'), ('Share price in 2036, $', '=(F11*F13+F14)/F15', 'px', ''), ('Worth today, $', f"=F16/(1+{sc(m,'Bull','wacc')})^{m.val('Bull','y10')}", 'px', ''), ('Bull case today, $', '='+m.val('Bull', 'val'), 'px', ''), ('Big idea against bull', '=F17/F18', 'x', ''), ('Growth a year from 2026', f"=(F11/{m.ref('Bull','rev','fy',0)})^(1/10)-1", 'p1', '')]
    for i, (a, v, f, w) in enumerate(Z): r = 10+i; m.put(ws, r, 1, a, bold=i in (1, 7, 9)); m.put(ws, r, 6, v, f, None if isinstance(v, str) else '0000FF', bold=i in (1, 7, 9)); m.put(ws, r, 7, w)
    m.put(ws, 22, 1, '=IF(F19>=1.5,"Large enough. But no record gives its odds, so it stays out of my value","Not 1.5 times the bull: it stays out of my value")', bold=True); X.update(idea_px='BigIdea!$F$16', idea_pv='BigIdea!$F$17', idea_x='BigIdea!$F$19', idea_rev='BigIdea!$F$11')
    notes(m, ws, 24, ['Why no odds: after the brain trial of 2014 no Novocure trial reached the effect it was sized to find. Lung 0.76, pancreas 0.82, ovary 1.01.', 'What would give it odds: a clear win of LUNAR-2 in October 2028, or a trial with a dummy device.']); widths(ws, 56, 13, ('G', 60))

def whatif(m, ws):
    f = P/'reruns.json'; T = json.loads(f.read_text())['rows'] if f.exists() else []
    m.title('WhatIf', 'One change at a time: value, buying range and signal, $ a share', 'Every formula of the model rerun with one change (companies/NVCR/sensitivity.py). Static results: rerun after any change to inputs. The first row must match the live model.')
    m.head(ws, 4, ['Change', *CASES, 'Weighted', 'Start buying from', 'to', 'Signal']); at = {}
    for i, x in enumerate(T):
        r = 5+i; at[x['key']] = r; m.put(ws, r, 1, x['label']); [m.put(ws, r, 2+j, v, 'px', '0000FF') for j, v in enumerate([*x['cases'], x['weighted'], *x['start']])]; m.put(ws, r, 8, x['signal'])
        for a, c in (('be', 'B'), ('ba', 'C'), ('bu', 'D'), ('w', 'E'), ('lo', 'F'), ('hi', 'G')): m.X[f"w_{x['key']}_{a}"] = f'WhatIf!${c}${r}'
    if T: m.checks.append(('WhatIf: the typed rerun matches the live model', f"=ABS(WhatIf!$E$5-Valuation!E{m.V['val']})<0.06"))
    for i, (k, lab) in enumerate((('now', 'Model as it stands'), ('rival', 'A second maker comes for certain, from 2032'), ('rival28', 'It comes for certain, from 2029'))):
        if k in at: m.put(m.rv, 13+i, 1, lab); m.put(m.rv, 13+i, 2, f'=WhatIf!E{at[k]}', 'px'); m.put(m.rv, 13+i, 3, f'=B{13+i}/B13-1', 'p'); m.put(m.rv, 13+i, 4, 'A 20% chance from 2032, in base and bull' if k == 'now' else 'For certain: price 20% lower and starts 15% lower within three years, in base and bull')
    widths(ws, 90, 13)

# ------------------------------------------------------------------ share price path: a rule, not a choice
WACC = .11
BEARK = 0.727           # the bear multiple over 0.8 of the formula: set so that the bear ends 2031 at 0.77 of the price, its row in the record (data/processed/multiple_inputs.json, bear_second)
PXR = {'Bear': (0.77, 0.82), 'Base': (1.9, 2.1), 'Bull': (4.24, 5.71)}           # each case's own 2031 and 2036 price over today's; set by iteration
WR = {'Bear': 0.35, 'Base': 0.794, 'Bull': 2.067}           # what the case is worth today over today's price; set by iteration
XS = {'Bear': 0, 'Base': 0, 'Bull': 0}           # shares sold in each of 2030 and 2031, millions; set by iteration
def path(n):
    a, b = PXR[n]; line = [a/(1+WACC)**(5-i) for i in range(1, 6)]; p = [1.0]+[round(x, 3) for x in (line[0]**.5, *line[1:])]+[round(a*(b/a)**(i/5), 3) for i in range(1, 6)]
    for y in range(1, 11): p[y] = min(p[y], round(WR[n]*(1+WACC)**y, 3))                  # stock pay and new shares count at the lower of the path and what the case itself is worth by then
    return p
# bands of December 2025, less options used and lapsed, plus grants in nine months of 2026; average strikes inside the bands are set so that the total comes to the reported 28.06
OPTS = [('Options, strike under $10', .2385, 8.0), ('Options, $10 to 20', 5.751, 13.9), ('Options, $20 to 30', 1.3475, 24.0), ('Options, $30 to 40', .239, 35.0), ('Options, $40 to 60', .7023, 48.6), ('Options, $60 to 100', 1.1, 77.0), ('Options, $100 to 160', .2074, 128.0), ('Options, $160 to 220', .008461, 180.0)]
RSU_K = 8.4
def by_strike(m):
    """options count at each case's own price path: the engine takes them at today's price, so each later year adds the change since the year before"""
    N, K = m.named['opt_n'], m.named['opt_k']; net = lambda p: f'SUMPRODUCT(({p}>{K})*{N}*(1-{K}/{p}))'
    for n in CASES:
        ws = m.sheets[n]; r, q = m.R['sh'], m.R['px']
        for y in range(1, 11): c, b = L(m.col['fy', y]), L(m.col['fy', y-1]); x = ws[f'{c}{r}']; x.value = f"{x.value}+{net(f'{c}{q}')}-{net(f'{b}{q}')}"

def config():
    H, src = history(); date, price = market.close('NVCR'); q = H['Q']['2026-09-30']; ser = []; B = lambda a, b, c: {'Bear': a, 'Base': b, 'Bull': c}
    def s(k, lab, u, f, v, why, source=JUDG, *seed): ser.append((k, lab, u, f, v, why, source, *seed))
    same = lambda v: B(v, v, v); ext = lambda v: v+[v[-1]]*(11-len(v))
    # ---- brain, by country: starts a year, months per start, net price
    RX = dict(us=([3925, 3915, 3905, 3890, 3875, 3860, 3845, 3830, 3820, 3805, 3790], [3940, 3960, 4010, 4060, 4115, 4195, 4235, 4280, 4320, 4365, 4410], [3950, 4015, 4150, 4295, 4445, 4600, 4760, 4905, 5030, 5130, 5205]),
              de=([825, 820, 815, 810, 805, 800], [830, 850, 865, 880, 890, 900, 909, 918, 927, 936, 945], [835, 870, 905, 935, 960, 985, 1005, 1025, 1040, 1055, 1070]),
              fr=([770, 760, 750, 745, 740, 735], [774, 775, 778, 781, 784, 787, 790, 793, 796, 799, 802], [780, 795, 810, 825, 840, 850, 860, 870, 880, 890, 900]),
              jp=([545, 550, 555, 560, 565, 570], [550, 580, 605, 625, 640, 655, 665, 675, 685, 695, 705], [555, 600, 645, 685, 720, 750, 775, 800, 820, 840, 860]),
              ot=([775, 820, 860, 890, 910, 930, 945, 960, 970, 980, 990], [780, 880, 970, 1050, 1120, 1180, 1225, 1265, 1300, 1330, 1355], [785, 930, 1080, 1220, 1350, 1460, 1550, 1625, 1690, 1745, 1790]))
    MO = dict(us=([7.1], [7.1, 7.15, 7.2, 7.25, 7.3], [7.1, 7.2, 7.3, 7.4, 7.5, 7.6]), de=([9.6], [9.6, 9.75, 9.85, 9.9, 9.95, 10.0], [9.6, 9.9, 10.2, 10.5, 10.75, 11.0]), fr=([7.6, 7.5], [7.6, 7.7, 7.8, 7.9, 7.95, 8.0], [7.6, 7.85, 8.1, 8.3, 8.5, 8.6]),
              jp=([13.1], [13.2, 13.4, 13.5], [13.2, 13.6, 14.0, 14.2, 14.4, 14.5]), ot=([10.4, 10.3], [10.5, 10.4, 10.3], [10.5, 10.5, 10.6, 10.7, 10.8]))
    NP = dict(us=([13.75, 13.65, 13.5, 13.35, 13.2, 13.05, 12.9, 12.75, 12.6, 12.45, 12.3], [13.85], [13.9, 13.95, 14.0, 14.05, 14.15, 14.2, 14.25, 14.3, 14.4, 14.45, 14.5]),
              de=([10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 9.9], [11.0], [11.0, 11.05, 11.1, 11.15, 11.2, 11.25, 11.3, 11.35, 11.4, 11.45, 11.5]),
              fr=([12.7, 12.6, 10.4, 9.7, 9.6, 9.5, 9.4, 9.3, 9.2, 9.1, 9.0], [12.7, 12.7, 11.8, 11.55, 11.5, 11.5, 11.4, 11.3, 11.2, 11.1, 11.0], [12.8, 12.8, 12.5, 12.4]),
              jp=([6.0, 5.9, 5.8, 5.8, 5.7, 5.7, 5.6, 5.6, 5.5, 5.5, 5.4], [6.1, 6.05, 6.0, 6.0, 5.95, 5.95, 5.9, 5.9, 5.85, 5.85, 5.8], [6.1, 6.1, 6.1, 6.15, 6.15, 6.2]),
              ot=([9.3, 9.0, 8.8, 8.6, 8.5, 8.5, 8.4, 8.3, 8.2, 8.1, 8.0], [9.4, 9.2, 9.0, 8.9, 8.9, 8.9, 8.8, 8.7, 8.6, 8.5, 8.4], [9.4, 9.3, 9.25, 9.2]))
    WRX = dict(us=['Patients fall 0.4% a year, as from 2020 to 2024', 'Flat near 3,800 from 2020 to 2025. My 3,940 now is today\'s 2,324 patients over 7.1 months. Patients then grow 2.0% a year: halfway between the record since 2020 (1.0%) and since 2023 (3.0%). 1% after 2031', 'Patients grow 4.9% a year: halfway between the time since 2023 and the last year (6.8%)'], de='802 in 2025', fr='774 in 2025. Patients fell 1% in a year', jp='488 in 2025, 139 in the last quarter published', ot='651 in 2025. Spain grew in 2026, Italy comes in steps from 2027')
    WMO = dict(us=['The top of the record', '6.8 to 7.1 at every year-end since 2020. A small step above it', 'Half way from the record to the 8.2 of the EF-14 trial, whose patients had already come through radiation'], de='8.8 in 2025; my fit for 2026 is 9.6', fr='7.3 in 2025', jp='11.4 in 2025; my fit for 2026 is 13', ot='9.7 in 2025, my sum')
    WNP = dict(us=['Payers trim about 1% a year, rivals included', '13.9 in 2025 and 13.8 in nine months of 2026, without money for care of earlier years. Flat. The second maker has its own line', 'Small rises, as Medicare\'s fee has had'], de='About 11 in 2026 by my split, on the same yearly basis', fr='Listing ends 15 March 2028. Cut of about 25%, 9% and 3%', jp='6.07 in Q3 2026. Prices are reset every two years', ot='9.4 in Q3 2026. New countries pay less')
    AC = dict(us=2324, de=656, fr=493, jp=592, ot=664)
    for k, lab in CTRY:
        s('rx_'+k, f'New brain prescriptions a year: {lab}', '#', 'n0', B(*map(ext, RX[k])), WRX[k], Q3+'; '+K10); s('mo_'+k, f'Months on the device per prescription: {lab}', 'months', 'n1', B(*map(ext, MO[k])), WMO[k], 'BrainDrivers tab; '+EF14); s('npm_'+k, f'Net price per patient-month: {lab}', '$000', '0.00', B(*map(ext, NP[k])), WNP[k], 'BrainDrivers and Payers tabs')
    s('late_n', 'Money for care given in earlier periods', '$m', 'm', B(ext([4, 14, 12]), ext([4.5, 20, 17]), ext([5, 26])), ['Payers are tougher', '32, 17, 36 and 23 in 2022 to 2025, 19.6 in nine months of 2026. Some old claims are paid every year: the lowest year is my floor. FY26 holds one quarter', 'The middle of the five years'], Q10+'R34.htm')
    s('cn_n', 'China: royalty and supply through Zai Lab', '$m', 'm', B([4.0, 13, 9, 6, 4.5, 4, 3.5, 3, 3, 3, 3], [4.3, 17, 15, 13.5, 12, 11, 10, 9, 8, 7, 6], [4.5, 18.5, 19, 19.5]+[20]*7), 'Two Chinese makers are approved. Zai Lab says its sales fell in Q3 2026. FY26 holds one quarter', Q10+'R34.htm')
    s('rv_p', 'Second maker in the US and Europe: price cut if it comes', '%', 'p', same([0]*6+[.07, .13]+[.20]*3), 'My judgment. Within three years of 2032', JUDG); s('rv_n', 'Second maker: starts lost if it comes', '%', 'p', same([0]*6+[.05, .10]+[.15]*3), 'As above', JUDG)
    # ---- new uses
    s('act_lua', 'Lung patients on the device, average', '#', 'n0', B([255, 262, 265, 265, 262, 260, 257, 254, 251, 248, 245], [262, 305, 335, 355, 370, 380, 388, 396, 404, 412, 420], [268, 360, 450, 540, 625, 700, 770, 835, 895, 950, 1000]), ['US shrinks, Japan stays near today', '255 in September. In 2031: US flat at 97 (106, 99, 97 in 2026), Japan at its official peak of 142, Germany 80, others 60', 'US cover arrives and Europe opens'], Q3+'; '+JPM, 255)
    s('npm_lua', 'Net price per lung patient-month', '$000', '0.00', B([9.4, 9.2, 9.0, 8.9, 8.8, 8.8, 8.7, 8.6, 8.5, 8.4, 8.3], [9.6, 10.3, 10.3, 10.2, 10.2, 10.2, 10.1, 10.0, 10.0, 9.9, 9.9], ext([9.8, 10.6])), '11.8 in Q3 2026 with late claims in it, 9.7 in Q2', Q3)
    s('rx_pax', 'Pancreas: new prescriptions a year', '#', 'n0', B([900, 850, 800, 780, 770, 760, 755, 750, 750, 750, 750], [960, 1080, 1230, 1370, 1490, 1600, 1650, 1700, 1735, 1770, 1800], [1000, 1400, 1850, 2300, 2720, 3100, 3350, 3570, 3750, 3900, 4000]), ['The launch has peaked, and the drug daraxonrasib moves into earlier disease', '169, 418, 238 a quarter; the US alone fell from 418 to 209. The US holds its average of 265 a quarter, as Novocure\'s lung launch held its own. Abroad is a third of the total by 2031', 'The US regains its peak of 418 a quarter; abroad is 46%, as in brain'], Q3, 952)
    s('mo_pax', 'Pancreas: months per prescription', 'months', 'n1', B(ext([3.5]), [3.55, 3.6, 3.8, 4.0, 4.1, 4.2, 4.3, 4.35, 4.4, 4.45, 4.5], ext([3.55, 3.8, 4.1, 4.4, 4.6, 4.8, 4.9, 5.0])), '276 patients on about 950 starts a year. Trial: 6.3 months for those who began. Many starts never happen', 'https://www.accessdata.fda.gov/cdrh_docs/pdf25/P250034B.pdf')
    s('npm_pax', 'Pancreas: net price per patient-month', '$000', '0.00', B([4.3, 5, 5.5, 6, 6.5, 7, 7, 7, 7, 7, 7], [4.4, 6.5, 8.5, 9.5, 9.9, 10.0, 10.1, 10.2, 10.2, 10.2, 10.2], [4.5, 7.0, 9.2, 10.2, 10.8, 11.0, 11.2, 11.4, 11.5, 11.5, 11.5]), ['Many insurers and Medicare keep refusing', '4.4 in Q3 2026: claims are booked when paid. Lung brought 6.4 in its first full quarter, 7.9 after a year and 9.7 after six quarters. I stay below the brain price', 'Cover close to the brain device'], Q3)
    s('l2_n', 'First-line lung: added sales if LUNAR-2 wins', '$m', 'm', B([0]*4+[5, 15, 30, 45, 60, 70, 80], [0]*4+[10, 40, 90, 140, 185, 220, 250], [0]*4+[20, 80, 190, 300, 390, 450, 500]), 'Results October 2028, first sales 2030. In second-line lung the US reached about 1% of its pool in two years. 250 is about 3,200 patients a year in the world', 'https://clinicaltrials.gov/study/NCT06216301')
    s('d58_u', 'Lift to all brain sales if D58 wins', '%', 'p', B([0]*3+[.01, .04, .06, .08, .09, .1, .1, .1], [0]*3+[.02, .06, .10, .13, .16, .18, .2, .2], [0]*3+[.02, .08, .13, .17, .20, .23, .25, .25]), 'The device is in both arms. A win would bring more starts and longer use. My estimate', 'https://www.sec.gov/Archives/edgar/data/1645113/000164511326000088/d58lpipr.htm')
    # ---- costs
    s('cpm', 'Cash cost to make and serve, per patient-month', '$000', '0.00', B([2.5, 2.52, 2.55, 2.55, 2.57, 2.6, 2.62, 2.64, 2.66, 2.68, 2.7], [2.48, 2.47, 2.46, 2.45, 2.43, 2.42, 2.42, 2.43, 2.44, 2.45, 2.46], [2.47, 2.43, 2.39, 2.35, 2.32, 2.29, 2.28, 2.27, 2.26, 2.25, 2.24]), 'About 2.46 in Q3 2026: cost of 44.5 less wear, share pay and China supply, over 15,600 patient-months. 2.95 in 2025 with wear, share pay and stock losses in it', K10)
    s('rd_f', 'Research, before share pay and wear (used to 2031)', '$m', 'm', B(*map(ext, ([55, 200, 180, 145, 110, 100], [54, 206, 199, 190, 183, 180], [53.5, 210, 214, 214, 217, 222]))), ['Trials and their staff (89 a year) end. The rest is cut by 16%, as the other two lines, after LUNAR-2 in October 2028', 'About 208 in 2026. Management: flat or slightly lower in 2027. The old trials end by 2029; new ones replace half', 'New uses pay for new trials'], Q3+'; '+K10)
    s('sm_f', 'Selling, before share pay and wear (used to 2031)', '$m', 'm', B(*map(ext, ([57, 212, 202, 190, 184, 182], [57, 226, 231, 236, 242, 249], [57, 235, 250, 267, 287, 308]))), ['Cut by 16% from 2026: halfway between Novocure\'s own plan of 2023 (13% of staff) and stalled makers (19%)', 'About 217 in 2026. Grows 0.6% for each 1% of sales, the middle of the list\'s growing makers (0.56%). The fourth quarter is the dearest', 'Same rule as the base'], Q3)
    s('ga_f', 'General cost, before share pay and wear (used to 2031)', '$m', 'm', B(*map(ext, ([33, 128, 122, 114, 109, 108], [33, 133, 136, 139, 143, 147], [33, 139, 148, 157, 169, 182]))), 'About 128 in 2026. Same rules as selling', Q3)
    s('rule_on', 'Cost rule in use (1 = yes, from 2032)', '#', 'i', same([0]*6+[1]*5), 'From 2032 the three cost lines follow sales. Selling leaves out first-line lung, which pays its own selling cost of 35% of its sales', JUDG)
    s('one', 'One-off costs', '$m', 'm', B([0, 0, 5, 15]+[0]*7, [0]*11, [0]*11), 'Bear: the cost of stopping trials and launches. The plan of 2023 cost 7', JUDG)
    s('sbc_pct', 'Share pay, % of sales', '%', 'p1', B([.094, .095, .091, .086, .080, .075, .072, .070, .068, .066, .065], [.092, .090, .086, .081, .075, .070, .067, .064, .061, .059, .057], [.092, .086, .077, .069, .062, .056, .052, .049, .046, .044, .042]), '9.0% in Q3 2026, 16% in 2025, 26% in 2024. 5M units a year. I count it as a cash cost', Q10+'R41.htm')
    s('capex_core_d', 'Capital spending', '$m', 'm', B([7, 24, 20, 18, 17]+[16]*6, [7, 28, 28, 29, 30, 31, 32, 33, 34, 35, 36], [7, 30, 33, 36, 39, 42, 45, 48, 50, 52, 54]), '26.6 in 2025 and 19.0 in nine months of 2026. Devices lent to patients and arrays plants', Q10)
    s('dep_core_r', 'Wear, a year', '$m', 'm', B([4.5, 18.5, 19, 19, 18.5, 18, 17.5, 17, 16.5, 16.5, 16], [4.5, 18.5, 20, 21.5, 23, 24.5, 26, 27, 28.5, 30, 31], [4.5, 19, 21, 23.5, 26.5, 29.5, 32.5, 35.5, 38.5, 41.5, 44]), '4.4 in Q3 2026. FY26 holds one quarter', Q10)
    s('amort_d', 'Wear of bought intangibles', '$m', 'm', [0]*11, 'None on the balance sheet', Q10)
    s('ar_pct', 'Receivables, % of sales', '%', 'p1', same(ext([.150, .150, .148, .146, .145])), '14.9% of the last year in September. They grew faster than sales in 2026', Q10); s('inv_pct', 'Stock, % of sales', '%', 'p1', same(ext([.055])), '5.6% in September', Q10); s('oca_pct', 'Other current assets, % of sales', '%', 'p1', same(ext([.083, .081, .080])), '8.4% in September, restricted cash included', Q10)
    s('ap_pct', 'Trade payables, % of sales', '%', 'p1', same(ext([.198, .192, .187, .183, .180])), '20.1% in September, 18.6% in December 2025. Part of the good cash flow of 2026 came from paying later, and I let it go back', Q10); s('cl_pct', 'Customer advances, % of sales', '%', 'p1', same(ext([.024, .023, .022])), '2.4% in September', Q10); s('ocl_pct', 'Other current liabilities, % of sales', '%', 'p1', same(ext([.112, .108, .105, .102, .100])), '11.3% in September', Q10)
    s('cash_yield', 'Interest on cash', '%', 'p1', same(ext([.036, .034, .032, .031, .030])), 'Loan rate less its margin gives a short rate near 3.8%', Q10)
    s('draw_ln', 'Loan: discount added back over time', '$m', 'm', same([.42, 1.65, 1.15, .443]+[0]*7), 'The loan is carried at 196.3 and repaid at 200', Q10); s('repay_ln', 'Loan: repayments', '$m', 'm', same([0, 50, 100, 50]+[0]*7), 'Eight payments of 25 from Q3 2027 to Q2 2029', Q10); s('rate_ln', 'Loan: yearly cost', '%', 'p1', same(ext([.117])), '11.7% true cost; SOFR plus 6.25% in cash', Q10)
    s('eq_raise', 'New shares sold, in dollars', '$m', 'm', {n: [round(XS[n]*price*path(n)[y], 1) if y in (4, 5) else 0 for y in range(11)] for n in CASES}, ['None. No bill needs the money, and share pay alone takes the count to 1.30 times today\'s, above the 1.20 that the project rule asks of a bear', 'None. Share pay takes the count to 1.22 times, above its own record of 1.13 (103.82m on 22 October 2021 to 116.92m on 23 October 2026)', 'None. Share pay takes the count to 1.14 times, its own record'], 'SEC XBRL, 10-Q cover pages: https://data.sec.gov/api/xbrl/companyfacts/CIK0001645113.json; screen/frontier/multiples.md, section 8')
    s('px_index', 'Share price path used when shares are issued (multiple of today)', 'x', 'n2', B(path('Bear'), path('Base'), path('Bull')), 'Rule: half way to the case\'s own line in 2027, on it from 2028. The line is the 2031 price brought back at the discount rate, then on to the 2036 price. Never above what the case itself is worth that year, so stock pay and new shares add no value', JUDG)
    scal = []
    def c(k, lab, u, f, v, why, source=JUDG): scal.append((k, lab, u, f, v, why, source))
    c('prob', 'Chance of this case', '%', 'p', [.45, .30, .25], 'Count of 16 similar device makers, middle of three cut lines (44 / 29 / 27), rounded. No shift. OddsRule tab', FRAMES)
    c('p_l2', 'Chance that first-line lung wins and is approved', '%', 'p', [.15, .35, .65], 'Together 34%. NewUses tab', 'BIO success rates 2011-2020; '+K10); c('p_d58', 'Chance that D58 wins and is approved', '%', 'p', [.10, .25, .50], 'Together 25%. NewUses tab', 'BIO success rates 2011-2020')
    c('p_rv', 'Chance of a second maker in the US and Europe from 2032', '%', 'p', [0, .20, .20], 'Two makers are approved in China, one with its own randomised trial. I found no US or European filing and no trial site outside China. The bear holds this risk in its falling price', 'RivalsPatents tab; '+JUDG)
    c('wacc', 'Discount rate', '%', 'p', WACC, 'US 10-year bond 5.03% plus about 6 points. Still loss-making, one method, payer risk: the same as PROCEPT in this project. Caris and BillionToOne make a profit and carry 10.5%. Same in every case', 'US Treasury, 23 Dec 2026'); c('tg', 'Growth after 2036 has faded', '%', 'p', [.01, .02, .03], 'Brain cancer cases grow about 1% a year. Patents have ended by then', JUDG)
    c('tm', 'Operating margin in the long run (after share pay)', '%', 'p', TM, 'Rule: each case\'s own 2036 margin, rounded down, and never under 2%: an owner would cut cost or sell before running at zero for ever', 'Case sheets'); c('ronic', 'Return on new capital after year 10', '%', 'p', [.10, .18, .22], 'Little plant, but trials must be paid for to find new uses', JUDG); c('tax_rate', 'Tax rate', '%', 'p', .17, 'Swiss rate 13.4%, but a 15% world minimum applies above EUR 750M of sales, and some profit is taxed in the US', R23); c('min_tax', 'Tax paid each year whatever the profit', '$m', 'm', 8, '30.7 paid in 2025; 7.7 booked in nine months of 2026, mostly on service companies in the US, Israel and Luxembourg', R23)
    c('nol0', 'Old tax losses I expect to use', '$m', 'm', [60, 300, 600], '1,237 in Switzerland. They lapse from 2026 to 2032, and the minimum tax limits their use', R23); c('nol_lim', 'Share of profit that old losses can offset', '%', 'p', .70, 'My guess at the share of profit taxed in Switzerland', JUDG)
    c('dep_cogs', 'Share of wear in cost of sales', '%', 'p', .60, 'Not disclosed. Lent devices and array plants', JUDG); c('dep_rnd', 'Share of wear in research', '%', 'p', .10, 'Not disclosed', JUDG); c('am_cogs', 'Share of intangible wear in cost of sales', '%', 'p', 0, 'No intangibles'); c('sbc_cogs', 'Share of share pay in cost of sales', '%', 'p', .032, 'Q3 2026: 0.6 of 17.5', Q10+'R41.htm'); c('sbc_rnd', 'Share of share pay in research', '%', 'p', .235, 'Q3 2026: 4.1 of 17.5', Q10+'R41.htm')
    c('opx', 'Cost growth for each 1% of sales growth, from 2032', 'x', 'n2', .75, 'A little above the 0.6 used to 2031: the record covers only five years. Costs also fall when sales fall, as they did at stalled makers', JUDG)
    c('min_cash', 'Least cash before the model issues shares', '$m', 'm', 100, 'About six weeks of sales and the next loan payments', JUDG); c('other_claims', 'Other claims', '$m', 'm', 0, 'None. Restricted cash of 10.1 is not counted either', Q10)
    c('exit_metric', 'Exit multiple basis (1 = EBITDA before share pay, 2 = sales)', '#', 'i', 2, 'The rule is fitted on sales'); r5 = 'What past companies with the same growth and margins sold for (shared/scripts/fair_multiple.py), times 0.867 because device makers sell for less than that today. The bear takes 0.8 of it, and less again so that it ends on the row its kind has in the record'; XT = 'ExitCheck and IndustryPeers tabs; '+COMPS
    c('exit_eb5', 'Year-5 EV / EBITDA (not used)', 'x', 'x', EXIT['eb5'], 'The input until 26 December 2026', XT); c('exit_s5', 'Year-5 EV / sales', 'x', 'n2', EXIT['s5'], r5, XT); c('exit_eb10', 'Year-10 EV / EBITDA (not used)', 'x', 'x', EXIT['eb10'], 'The input until 26 December 2026', XT); c('exit_s10', 'Year-10 EV / sales', 'x', 'n2', EXIT['s10'], r5, XT); c('div_ps', 'Dividends per share', '$', 'n2', 0, 'None')
    c('prem', 'Premium a buyer pays on top of the case\'s own price', '%', 'p', 0., 'None. The formula price already sits above what the market pays, so a premium found on market prices would count twice. The sale counts only times its odds', 'MODEL_GUIDE.md, drug companies, point 1; Deals tab'); c('w_dcf', 'Weight: cash flows', '%', 'p', .40, 'Equal weight with the year-5 price'); c('w_exit', 'Weight: year-5 price', '%', 'p', .40, 'As above'); c('w_cust', 'Weight: sale of the company', '%', 'p', .20, 'Five of 16 similar companies were bought within five years (31%). I use less: a buyer must believe one method', 'Deals tab')
    D = lambda k, lab, f, u='$m', fmt='m', **kw: Row(k, lab, u, fmt, d=f, **kw); acts = '+'.join('{act_%s}' % k for k, _ in CTRY); gex = lambda t: '=('+'+'.join('{act_%s}*{npm_%s}%s' % (k, k, '' if k == 'jp' else '*{rv_s}') for k, _ in CTRY[1:])+f')*{t}/1000'
    pm = '({act_all}+{act_lua}+{act_pax})'
    rows = ['Brain patients (average in the year) = starts x months / 12', D('rv_a', 'Second maker, after odds: patients kept', '=1-{s.p_rv}*{rv_n}', '%', 'p1', d0='=1'), D('rv_s', 'Second maker, after odds: price kept on those patients', '=(1-{s.p_rv}*(1-(1-{rv_p})*(1-{rv_n})))/{rv_a}', '%', 'p1', d0='=1'), *[D('act_'+k, f'Brain patients: {lab}', '={rx_%s}*{mo_%s}/12%s' % (k, k, '' if k == 'jp' else '*{rv_a}'), '#', 'n0') for k, lab in CTRY], D('act_all', 'Brain patients: all, without China', '='+acts, '#', 'n0', bold=True), D('act_pax', 'Pancreas patients', '={rx_pax}*{mo_pax}/12', '#', 'n0'),
            'Sales', D('rev_gus_d', 'Brain device, US', '={act_us}*{npm_us}*{rv_s}*12/1000', d0='={act_us}*{npm_us}*3/1000'), D('rev_gex_d', 'Brain device, other countries', gex(12), d0=gex(3)), D('rev_late_d', 'Money for earlier periods', '={late_n}'), D('rev_cn_d', 'China, royalty and supply', '={cn_n}'), D('rev_lua_d', 'Lung, today\'s use', '={act_lua}*{npm_lua}*12/1000', d0='={act_lua}*{npm_lua}*3/1000'), D('rev_pax_d', 'Pancreas', '={act_pax}*{npm_pax}*12/1000', d0='={act_pax}*{npm_pax}*3/1000'),
            D('rev_l2_d', 'First-line lung, after odds', '={l2_n}*{s.p_l2}'), D('rev_d58_d', 'Brain trial with immune drug, after odds', '=({rev_gus_d}+{rev_gex_d})*{d58_u}*{s.p_d58}'),
            'Costs built from patients', D('cog_c', 'Making and serving', '='+pm+'*{cpm}*12/1000+0.24*({rev_l2_d}+{rev_d58_d})+0.66*{rev_cn_d}', d0='='+pm+'*{cpm}*3/1000+0.66*{rev_cn_d}'), *[D(k+'_o', lab+', own line', '=IF({rule_on}=1,{%s_o<}*(1+{s.opx}*(%s-1)),{%s_f})' % (k, b, k), d0='={%s_f}' % k) for k, lab, b in (('rd', 'Research', '{rev_d}/{rev_d<}'), ('sm', 'Selling', '({rev_d}-{rev_l2_d})/({rev_d<}-{rev_l2_d<})'), ('ga', 'General cost', '{rev_d}/{rev_d<}'))], D('sm_c', 'Selling, launch of first-line lung included', '={sm_o}+0.35*{rev_l2_d}'),
            'Numbers for the memo (first column only)', *[Row('z_'+k, k, 'x', 'n2', d='=0', d0='=0', agg=None) for k in XKEYS]]
    costs = [('cog', 'Making and serving', 'cogs', None, None, 'cog_c'), ('sel', 'Selling', 'sga', None, None, 'sm_c'), ('gen', 'General', 'sga', None, None, 'ga_o'), ('res', 'Research', 'rnd', None, None, 'rd_o'), ('one', 'One-off costs', 'other', None, None, 'one')]
    y25, tt = H['A']['2025-12-31'], lambda k: sum(H['Q'][e][k] for e in list(QN)[-4:]); ebit4 = tt('rev')-tt('cogs')-tt('rnd')-tt('sga')-tt('other_opex')+43.4      # without the cancelled award of Q1 2026
    return dict(ticker='NVCR', name='Novocure', cur='USD', gaap='US GAAP', ppy=4, stub=1, last_actual='2026-09-30', price=price, price_date=date, price_src='Nasdaq close, shared/data/raw/px_NVCR.json', fy_label=lambda d: f'FY{d:%y}', xkeys=XKEYS,
        segments=[('gus', 'Brain device, US'), ('gex', 'Brain device, other countries'), ('late', 'Money for earlier periods'), ('cn', 'China, through a partner'), ('lua', 'Lung, today\'s use'), ('pax', 'Pancreas'), ('l2', 'First-line lung, after odds'), ('d58', 'Brain with immune drug, after odds')], hist=H, sources=src,
        inputs_note='The FY26 column of Inputs holds only the fourth quarter of 2026. Starts, months, patients and prices are yearly rates there; dollar lines are for the quarter.',
        ppe_classes=[('core', 'Lent devices, plants and offices', 'straight')], debt=[('ln', 'Term loan')],
        globals=[('open_ppe_core', 'Opening plant', '$m', round(q['ppe'], 4), 'm', 'Balance sheet 30 September 2026', Q10), ('open_debt_ln', 'Opening loan', '$m', round(q['debt'], 4), 'm', 'Balance sheet 30 September 2026: 25.0 current and 171.3 later', Q10)],
        scalars=scal, series=ser, qinputs=[], driver_rows=rows, costs=costs,
        shares=dict(basic=[('Ordinary shares, 23 October 2026 (cover page)', 116.915959, '2026-10-23', Q10)], options=[*[(a, n, k, K10+' (bands), rolled to September; strike inside the band is my estimate') for a, n, k in OPTS], ('Stock units judged likely: cost not yet booked', 9.022370, RSU_K, Q10+'R39.htm; my roll-forward of $73.8M'), ('Stock units on goals not judged likely: full cost', 1.800308, 15.44, Q10+'R39.htm')],
            notes=['The 10-K gives the number of options in each strike band, not the average strike. I set the averages so that the whole comes to the reported 9,594,161 options at $28.06.', 'Cost not yet booked on stock units is in my future share pay. Counting the units in full as well would charge owners twice, so it works like a strike.', 'This tab counts at today\'s price. The case sheets count at each case\'s own share price in each later year.', 'No convertible notes or warrants are left. 20.0M more shares are free to grant in two plans.']),
        case_story=STORY, val_note='Cash flows and a year-5 price weigh 40% each. A 20% weight goes to a sale of the company at the case\'s own price. Share pay is treated as a cash cost.', verdict=VERDICT, custom_note='A buyer pays the case\'s own share price at the end of 2029, with no premium, discounted to today',
        custom_value=lambda m, si: "=MAX(0.01,($D${x5}*{c}{rev}+{c}{cash}-{c}{debt}+$D${oth})/{c}{sh})/(1+$D${w})^(({c}$5-{vd})/365.25)*(1+$D${pr})".format(x5=m.sr['exit_s5'], oth=m.sr['other_claims'], w=m.sr['wacc'], pr=m.sr['prem'], c='$'+L(m.col['fy', 5]), rev=m.pos['rev'], cash=m.pos['cash'], debt=m.pos['debt'], sh=m.pos['sh'], vd=m.G['valdate']),
        extra_tabs={'BrainDrivers': first(drivers_tab), 'Payers': payers, 'NewUses': new_uses, 'BrainOnly': brain_only, 'RivalsPatents': rivals, 'CashAndShares': claims, 'IndustryPeers': industry, 'ExitCheck': exit_tab, 'Deals': deals, 'GrowthTest': growth, 'OddsRule': odds_rule, 'BigIdea': late(big_idea), 'WhatIf': late(whatif)},
        frontier=dict(title='Electric fields become a fourth standard cancer treatment', story='After surgery, radiation and drugs. Fields are standard care in brain, lung and pancreas cancer and for spread to the brain. Sales build on the BigIdea tab.', rev='=BigIdea!F11', rev_why='Patient pools from the 10-K; shares, months and prices are mine', margin=.31, margin_why='After share pay. Well above my bull', mult=15.4, mult_why='The bull multiple in 2036, 4.78 times sales, over this margin', net_cash='=BigIdea!F14', net_cash_why='As in the bull case', shares='=BigIdea!F15', shares_why='As in the bull case', notes=['NOT counted in my value or in either buying range. No record gives its odds: since 2014 no Novocure trial reached the effect it was sized to find.', 'A clear win of LUNAR-2 in October 2028 would be the first reason to give it odds.']),
        reverse=dict(m0=round(ebit4/tt('rev'), 3), m0_why='Operating result of the last four quarters over sales, without the $43.4M charge for a cancelled award', s2c=4.0, s2c_why='Sales added per dollar of new plant and working capital, as in the base case', margins=[.06, .10, .14, .18, .22], verdict=REVERSE),
        peers=peer_rows(), comp_gp=round(tt('rev')-tt('cogs'), 1), comp_ebitda=round(ebit4+tt('da'), 1), comp_src='Last four quarters, after share pay, without the $43.4M charge for a cancelled award',
        comps_note='StockAnalysis, 24 December 2026. EBITDA is after share pay.',
        guidance=[('Sales', 'FY26', 736, 743, 741.0, '{rev@fy0}', 'm0', 'Raised on 29 October 2026', Q3), ('Sales', 'Q4 26', 185.0, 192.0, 190.0, '{rev@fq0}', 'm', 'Guidance less nine months of 551.0', Q3), ('Adjusted EBITDA, before share pay', 'FY26', 24, 34, None, '26.198+{ebitda_adj@fq0}', 'm', 'Company measure', Q3), ('Lung plus pancreas sales', 'FY26', 30, 34, None, '22.0+{rev_lua@fq0}+{rev_pax@fq0}', 'm', 'Nine months of 22.0', Q3),
                  ('Sales', 'FY27', None, None, 804.8, '{rev@fy1}', 'm0', 'No guidance yet; due late February 2027. Board pay goal: 865 (lowest 692, highest 951.5)', 'data/raw/fmp_estimates.json; proxy 2026'), ('Earnings per share, $', 'FY27', None, None, -.68, '{eps@fy1}', 'n2', 'Brokers carry more cost than I do', 'data/raw/fmp_estimates.json'), ('Sales', 'FY28', None, None, 896.7, '{rev@fy2}', 'm0', 'Brokers. Their 2029 and 2030 figures (1,407 and 1,740) look stale and are not used', 'data/raw/fmp_estimates.json'), ('Earnings per share, $', 'FY28', None, None, -.26, '{eps@fy2}', 'n2', '', 'data/raw/fmp_estimates.json')],
        unit_econ=[('Brain patients, without China', 'n0', '{act_all}'), ('US months per start', 'n1', '{mo_us}'), ('US net price a month, $000', '0.00', '{npm_us}'), ('Pancreas patients', 'n0', '{act_pax}'), ('New uses, % of sales', 'p', '({rev_lua}+{rev_pax}+{rev_l2}+{rev_d58})/{rev}'), ('Gross margin', 'p', '{gp}/{rev}'), ('EBITDA margin after share pay', 'p1', '{ebitda}/{rev}')],
        hist_kpis=[('k_act', 'Brain patients at the end, without China', 'n0'), ('k_us', 'US brain patients at the end', 'n0'), ('k_rx', 'US brain prescriptions in the period', 'n0'), ('k_npm', 'US net price per patient-month, late money out, $000', 'n1'), ('k_lua', 'Lung patients at the end', 'n0'), ('k_pax', 'Pancreas patients at the end', 'n0')],
        summary_notes=['Brain sales by region are my split: the company gives country totals with all products and late money inside. Late money in Q4 2024 and Q4 2025 is my estimate, because yearly and quarterly figures do not add up. Lung sales before 2025 are inside brain.', 'Sales, costs and cash tie to the filings. Restricted cash sits in other current assets.', 'Interest cost is published once a year. In the quarters it is netted in "interest income and other".', 'General cost in Q1 2026 includes a $43.4M charge for a 2020 award that was then cancelled.'])
TM = [0.05, 0.06, 0.19]
EXIT = dict(eb5=[8, 6.9, 11.9], s5=[1.87, 3.39, 4.95], eb10=[8, 7.6, 11.6], s10=[1.79, 3.31, 4.34])                              # sales: the shared rule, see the foot of ExitCheck
OLDX = [0.94, 1.08, 2.91], [0.92, 1.21, 3.03]                              # before 26 December 2026, as times sales
STORY = {'Bear': 'US patients slip by 0.4% a year, as they did from 2020 to 2024. Payers trim the price each year and France cuts by a quarter in 2028. The pancreas launch has peaked. The big trials most likely fail. After LUNAR-2 the board ends the trials and cuts the rest of its costs by 16%. Sales end 2031 about 7% below 2026.',
         'Base': 'US patients grow 2% a year, a little faster than since 2020. Germany, Japan, Spain and Italy add patients. The pancreas launch holds its first pace in the US and opens abroad. Some old claims are paid every year. Costs grow slower than sales, so the company earns a thin margin.',
         'Bull': 'US patients grow about 5% a year. The pancreas launch gets back to its best quarter and insurers pay. Lung cover opens in the US and Europe. The two big trials have better odds. The margin passes what any similar fast grower reached.'}
VERDICT = 'Start buying'
REVERSE = ['With an operating margin of 14% in year ten, the price needs sales to grow about 13% a year for ten years. With 22% it needs about 7%.', 'My base case grows 3% to 4% a year and ends at a 6% margin, so it does not support the price. My bull case grows 10% a year and ends at 19%, more than the price needs.', 'Has anyone done it? Of the 14 similar device makers with a later record, none had both 13% growth a year and a 14% operating margin after five years. Penumbra and Insulet had the growth. LivaNova had the margin.']
