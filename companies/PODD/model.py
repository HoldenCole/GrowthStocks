"""Insulet Corporation (PODD) model configuration. US$ millions; users in thousands; revenue per user in US$ a month.
Sources: data/research.md, data/processed/facts.csv and accounts.csv (SEC XBRL). Reasons for every input: data/spot_check.md"""
import csv, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'shared/scripts'))
from modelkit import Row, CASES, L
from std import standard
import market, fair_multiple
GOOD = .102          # a good first guide for 2027: a middle of 5% or more in the US, which is about 10.2% in total if the rest grows as in my base. At 11.6%, where the brokers sit, the count is the same
P = Path(__file__).parent/'data/processed'; RAWC = Path(__file__).parent/'data/raw'
FACT = {r['id']: r for r in csv.DictReader(open(P/'facts.csv'))}
E10 = 'https://www.sec.gov/Archives/edgar/data/0001145197/'
Q10 = 'Form 10-Q, 30 Sep 2026 (facts.csv)'; K10 = 'Form 10-K, FY25 (facts.csv)'
Q3R = E10+'000114519726000190/podd2026-09x30ex991.htm'
C3 = 'https://stockanalysis.com/stocks/podd/transcripts/724970-q3-2026/ (secondary transcript)'
WF = 'Wells Fargo conference, Sept to Dec 2026 (secondary transcript, research.md)'
MM = 'Seagrove figures quoted in MiniMed\'s 10-K (research.md)'
LC = 'LeaderCases tab'; OR = 'OddsRule tab; https://data.sec.gov/api/xbrl/frames/'
COMPS = 'StockAnalysis statistics pages, 25 Dec 2026, data/raw/peers_stockanalysis_2026-12-25.csv'
JUDG = 'Judgment'; FM = 'FMP analyst averages, 24 Dec 2026, data/raw/fmp_estimates.json'

def accounts():
    A = {(r['period'], r['line']): float(r['value_usd'])/1e6 for r in csv.DictReader(open(P/'accounts.csv')) if r['value_usd'] not in ('', None)}
    return lambda p, l, d=0.0: A.get((p, l), d)

def history():
    a = accounts(); seg = {'A': {}, 'Q': {}}; kp = {'A': {}, 'Q': {}}; per = {}
    for y in (2022, 2023, 2024, 2025): per['A', f'{y}-12-31'] = f'FY {y}'
    for y, q in ((2024, 4), (2025, 1), (2025, 2), (2025, 3), (2025, 4), (2026, 1), (2026, 2), (2026, 3)): per['Q', f"{y}-{['03-31', '06-30', '09-30', '12-31'][q-1]}"] = f'Q{q} {y}'
    U = {'2022-12-31': 360, '2023-12-31': 425, '2024-12-31': 500, '2025-12-31': 605}
    for (fr, e), p in per.items():
        seg[fr][e] = {'seg_us': a(p, 'Revenue: US Omnipod'), 'seg_intl': a(p, 'Revenue: International Omnipod'), 'seg_dd': a(p, 'Revenue: Drug Delivery')}
        kp[fr][e] = {'k_u': U[e]} if fr == 'A' else {}
    kp['A']['2025-12-31'].update({'k_ru': 2674.1/((500+605)/2)/12*1000}); kp['A']['2024-12-31'].update({'k_ru': 2032.7/((425+500)/2)/12*1000}); kp['A']['2023-12-31'].update({'k_ru': 1661.1/((360+425)/2)/12*1000})
    H, src = standard('PODD', seg=seg, kpis=kp)
    for fr in H:
        H[fr] = {e: v for e, v in H[fr].items() if (fr, e) in per}
        for e, o in H[fr].items():
            p = per[fr, e]; b = f"FY {e[:4]}" if e.endswith('12-31') else p
            rev = a(p, 'Revenues'); o['other_opex'] += rev-o['rev']; o['rev'] = rev           # 2022: the tag std picks leaves out sales to a related party
            cur, liab = a(b, 'AssetsCurrent'), a(b, 'LiabilitiesCurrent'); cash = a(b, 'CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents')
            pre = a(b, 'PrepaidExpenseAndOtherAssetsCurrent') or a(b, 'PrepaidExpenseCurrent')+a(b, 'OtherAssetsCurrent'); con = a(b, 'CapitalizedContractCostNetNoncurrent')
            o['cash'] = cash; o['inv'] = a(b, 'InventoryNet'); o['ar'] = cur-cash-o['inv']-pre; o['oca'] = pre+con
            o['onca'] = o['assets_rep']-cur-o['ppe']-o['intang']-o['goodwill']-con
            debt, dcur = a(b, 'LongTermDebtAndCapitalLeaseObligationsIncludingCurrentMaturities'), a(b, 'LongTermDebtAndCapitalLeaseObligationsCurrent')
            o['ap'] = a(b, 'AccountsPayableCurrent'); o['cl'] = a(b, 'ContractWithCustomerLiability'); o['debt'] = debt
            o['ocl'] = liab-o['ap']-a(b, 'ContractWithCustomerLiabilityCurrent')-dcur; o['oncl'] = o['assets_rep']-o['equity']-o['ap']-o['cl']-o['ocl']-debt
            sw = a(p, 'PaymentsForSoftware'); o['capex'] += sw; o['cfi_oth'] += sw                # software sits on its own line in the accounts
    for y in ('2024', '2025'):
        q = H['Q'][y+'-12-31']
        if not q.get('shares_wtd'): q['shares_wtd'] = {'2024': 74.0, '2025': 70.6}[y]
    src = [s for s in src if (s[1], s[2]) in per]
    for k, r in FACT.items(): src.append((r['description'], '', r['period_or_asof'], r['value']+' '+r['unit'], r['id'], r['type'], r['source_url'], '2026-12-25'))
    return H, src

# ------------------------------------------------------------------ helpers
def sc(m, n, k): return f'{n}!$D${m.sr[k]}'
def widths(ws, a, rest, last=None):
    ws.column_dimensions['A'].width = a
    for j in range(2, 16): ws.column_dimensions[L(j)].width = rest
    if last: ws.column_dimensions[last[0]].width = last[1]
def notes(m, ws, r, ts):
    for i, t in enumerate(ts): m.put(ws, r+i, 1, t, italic=True)
LATE = []
def late(f): return lambda m, ws: LATE.append((f, ws))
def first(f):
    def g(m, ws):
        m.X = {}; LATE.clear(); zone = m.buyzone
        def after():
            zone()
            for fn, w in LATE: fn(m, w)
            for n in CASES:
                for k in m.c['xkeys']:
                    if k in m.X: m.put(m.sheets[n], m.pos['z_'+k], m.col['fy', 0], '='+m.X[k], 'n2')
        m.buyzone = after; f(m, ws)
    return g
WK = 'xold noind today nosell t2_20 t2_40 t2_5 t2_5l t2win t2lose px_1 sg1 lead every both gd_hi gd_lo t2_split px_up px_dn px_hcv st_dn st_up cost intl_dn intl_up noin glp stop recall nosale sale25 r9 r11 m_lo m_hi peer dcfo org next bear45 cut10 thr0 cash fx beat hi_raw lo_raw less_ab less_al less_dx less_mi less_pe lessbear bm_up half gapall prem px_2 o_rd bm_old'.split()
XKEYS = ['ratio', 'ratio_x']+[f'{a}_{n}' for a in ('own5', 'peer5', 'eb5', 'old5', 'shx', 'p5x') for n in ('bear', 'base', 'bull')]+['g5_bear', 'g5_base', 'g5_bull', 'idea_px', 'idea_pv', 'idea_x', 'idea_rev', 'usr31_bear', 'usr31_base', 'usr31_bull', 'gap_all', 'sh_t1', 'sh_t2', 'win_h', 'win_l']+[f'w_{k}_{a}' for k in WK for a in ('w', 'be', 'ba', 'bu', 'lo', 'hi')]

# ------------------------------------------------------------------ extra tabs
def user_build(m, ws):
    m.title('UserBuild', 'Do the users and prices tie to what Insulet reports?', 'Insulet gives floors for users and no split by type of diabetes. Blue figures are my split. Black figures follow. Users in thousands.')
    m.head(ws, 4, ['', '2025', '2026', 'Basis']); f = lambda k, y=0: m.ref('Base', k, 'fy', y); I = lambda k: m.G[k]
    r = 4; rows = []; pos = {}
    def ln(k, lab, a, b, fmt, why='', bold=False):
        nonlocal r; r += 1; pos[k] = r; m.put(ws, r, 1, lab, bold=bold)
        for c, v in ((2, a), (3, b)):
            if v is not None: m.put(ws, r, c, v, fmt, None if isinstance(v, str) else '0000FF', bold=bold)
        m.put(ws, r, 4, why)
    p = lambda k, c: f'{c}{pos[k]}'
    for t, lab, o, e, los, ref, why in (('t1', 'US type 1', 292, 332, .10, 't1_u', 'Loss: "about 10%", company. A published dataset had 92% type 1 in early 2025'), ('t2', 'US type 2', 28, 55, .275, 't2_u', 'Loss: middle of Baird\'s 25% to 30%. The company says more than double type 1 and under 40%'), ('in', 'Abroad', 180, 220, .10, 'in_u', 'All-user retention about 90%')):
        ln(t+'o', lab+': users at start', o, f'=B{r+4}', 'n0', why); ln(t+'l', '   lost in the year', los, los, 'p1'); ln(t+'s', '   new users needed', f'=(B{r+2}-B{r-1}*(1-B{r}))/(1-B{r}/2)', f'=(C{r+2}-C{r-1}*(1-C{r}))/(1-C{r}/2)', 'n0', 'Follows from start, end and loss; new users stay half a year on average'); ln(t+'e', '   users at end', e, '='+f(ref), 'n0', '2026 from the Base sheet', True)
    ln('us', 'US users at end', f"=B{pos['t1e']}+B{pos['t2e']}", f"=C{pos['t1e']}+C{pos['t2e']}", 'n0', 'Reported: over 385 at end 2025. "High teens" growth in Q3 2026', True)
    ln('al', 'All users at end', f"=B{pos['us']}+B{pos['ine']}", f"=C{pos['us']}+C{pos['ine']}", 'n0', 'Reported: about 500 (Feb 2025), over 600 (end 2025)', True)
    ln('add', 'Users added in the year', f"=B{pos['al']}-500", f"=C{pos['al']}-B{pos['al']}", 'n0', 'Reported: over 100 in 2025, and over 100 expected in 2026')
    ln('mix', 'Type 2 share of US starts', *[f"={c}{pos['t2s']}/({c}{pos['t1s']}+{c}{pos['t2s']})" for c in 'BC'], 'p', 'Reported: over 35% in Q3 2025, over 40% since Q4 2025')
    ln('tot', 'All new users', *[f"={c}{pos['t1s']}+{c}{pos['t2s']}+{c}{pos['ins']}" for c in 'BC'], 'n0', 'research.md works out 165 to 180 for 2025')
    ln('usr', 'US Omnipod sales, $m', 1919.8, '='+m.ref('Base', 'rev_us', 'fy', 0), 'm', 'Reported for 2025')
    ln('inr', 'Omnipod sales abroad, $m', 754.3, '='+m.ref('Base', 'rev_intl', 'fy', 0), 'm', 'Reported for 2025')
    av = lambda t, c: f"({c}{pos[t+'o']}+{c}{pos[t+'e']})/2"
    ln('p1', 'Net revenue per type 1 user a month, $', *[f"={c}{pos['usr']}*1000/12/({av('t1',c)}+{sc(m,'Base','t2_rel')}*{av('t2',c)})" for c in 'BC'], 'n0', 'What the sales need. Near flat, as the company says for the year to date', True)
    ln('p2', 'Net revenue per type 2 user a month, $', *[f"={c}{pos['p1']}*{sc(m,'Base','t2_rel')}" for c in 'BC'], 'n0', 'I set type 2 at 90% of type 1: 60% of it is Medicare or Medicaid, against about 40% for type 1')
    ln('pi', 'Net revenue per user abroad a month, $', *[f"={c}{pos['inr']}*1000/12/({av('in',c)})" for c in 'BC'], 'n0', '')
    m.checks += [('UserBuild: 2025 split fits reported users (US over 385, all over 600, more than 100 added)', f"=AND(B{pos['us']}>=385,B{pos['al']}>=600,B{pos['add']}>100)".replace('B', 'UserBuild!B')), ('UserBuild: type 2 share of starts fits (35% to 40% in 2025, over 40% in 2026)', f"=AND(UserBuild!B{pos['mix']}>0.33,UserBuild!B{pos['mix']}<0.40,UserBuild!C{pos['mix']}>0.40)"), ('UserBuild: more than 100,000 users added in 2026', f"=UserBuild!C{pos['add']}>100")]
    r += 2; m.sec(ws, r, 'The reported numbers cannot pin down the type 2 loss rate', 5); r += 1; m.head(ws, r, ['If type 2 users leave at this rate a year', 'New type 2 users needed in 2026', 'Type 2 share of US starts', 'Average stay, years'])
    for x in (.20, .275, .35, .40): r += 1; m.put(ws, r, 1, x, 'p1', '0000FF'); m.put(ws, r, 2, f"=(C{pos['t2e']}-B{pos['t2e']}*(1-A{r}))/(1-A{r}/2)", 'n0'); m.put(ws, r, 3, f"=B{r}/(B{r}+C{pos['t1s']})", 'p'); m.put(ws, r, 4, f'=1/A{r}', 'm')
    notes(m, ws, r+2, ['Every rate from 20% to 40% gives a type 2 share of starts of 40% to 50%, which fits "over 40%". So the split ties at any of them. WhatIf shows what each is worth.', 'The company\'s user counts are floors. True counts may be a few thousand higher and revenue per user a little lower.']); widths(ws, 50, 16, ('D', 92))
    m.X.update(sh_t2=f"UserBuild!$C${pos['mix']}")

def price_gap(m, ws):
    m.title('PriceGap', 'Q3 2026: users up "high teens", US sales up 14.7%. Where did the rest go?', 'Each cause is tested alone: how big must it be to explain the whole gap, and what would it mean for revenue per user from here?')
    D = [('US sales, Q3 2026, $m', 570.4, 'm', 'Reported'), ('US sales, Q3 2025, $m', 497.1, 'm', 'Reported'), ('Growth in US users', .18, 'p', 'My reading of "high teens"'), ('Change in sales per user', '=(B5/B6)/(1+B7)-1', 'p1', 'The gap'), ('Same with users at +16%', '=(B5/B6)/1.16-1', 'p1', ''), ('Same with users at +19%', '=(B5/B6)/1.19-1', 'p1', '')]
    m.head(ws, 4, ['', 'Value', 'Source'])
    for i, (a, v, f, w) in enumerate(D): m.put(ws, 5+i, 1, a, bold=i == 3); m.put(ws, 5+i, 2, v, f, None if isinstance(v, str) else '0000FF', bold=i == 3); m.put(ws, 5+i, 3, w)
    m.head(ws, 13, ['Cause', 'Size it needs to explain everything', 'Most I can support', 'Points of the gap at that size', 'Does it fit?', 'If true, revenue per user from here'])
    R = [('More type 2 users who pay less', '=-B8/0.07', 'p', .10, '=-0.07*C14', 'Only in part. Type 2 went from about 12% to 19% of US users in a year. They would have to pay about 40% less than type 1. And the mix moves slowly, while sales per user went from slightly up in the first quarter to 3% down in the third', 'Falls about half a point a year as type 2 grows. In the model through the type 2 price'),
        ('Higher rebates', '=(1-0.254)*-B8', 'p1', .02, '=-C15/(1-0.254)', 'Perhaps nearly all. Rebates would need to go from 25.4% to 27.5% of gross US sales. Rebates owed rose 50% in a year, see the table below. The company says net price was slightly down in Q3 and flat for the year', 'It stays, and rises with each new contract. In the model: all cases start 2027 lower'),
        ('Users on a break still counted as active', '=-B8*435', 'n0', 6.5, '=-C16/435', 'Yes, in part. About 12,000 idle users would do it, one in seven of all type 2 users. Most type 2 users who leave do so in the first 90 days, so some of them sit in the count', 'Price is fine, but the user count is too high. Growth in users slows later'),
        ('Stock at wholesalers', '=-B8*B5', 'm', 5, '=-C17/B5', 'Possible, not shown. It takes about $16m less stock. Past swings were 10 to 40. The company named none in the US for Q3', 'Comes back within a quarter or two')]
    for i, x in enumerate(R):
        r = 14+i; m.put(ws, r, 1, x[0]); m.put(ws, r, 2, x[1], x[2]); m.put(ws, r, 3, x[3], x[2], '0000FF'); m.put(ws, r, 4, x[4], 'p1'); m.put(ws, r, 5, x[5], wrap=True); m.put(ws, r, 6, x[6], wrap=True)
    m.put(ws, 18, 1, 'All four at the size I can support', bold=True); m.put(ws, 18, 4, '=SUM(D14:D17)', 'p1', bold=True); m.put(ws, 18, 5, 'Higher rebates alone come close. The four together are more than enough')
    notes(m, ws, 20, ['What I do with it: sales per user ran about 3% below last year in Q3, and the Q4 guide implies the same again. I carry that into 2027: base -4%, bull -2.5%, bear -7%. About half is the lower level already reached; the rest is new contracts.', 'I do not assume the gap closes. If it is only stock or breaks, the base case is about two points too low on 2027 US sales.']); rebates_owed(m, ws, 24); widths(ws, 44, 20, ('E', 70)); ws.column_dimensions['F'].width = 60
    m.X['gap_all'] = 'PriceGap!$B$8'

def rebates_owed(m, ws, r):
    D = list(csv.DictReader(open(P/'rebates_owed.csv'))); m.sec(ws, r, 'Rebates owed to pharmacy managers: slower payment or a higher rate?', 6); r += 1; m.head(ws, r, ['Date', 'Rebates owed, $m', 'US sales in the quarter, $m', 'Rebate share of gross used', 'Days owed at that share', 'Source'])
    for i, d in enumerate(D):
        q = r+1+i; m.put(ws, q, 1, d['date'])
        for j, (k, f) in enumerate((('rebates_owed_m', 'm'), ('us_sales_quarter_m', 'm'), ('rebate_share_of_gross', 'p1'))): m.put(ws, q, 2+j, float(d[k]), f, '0000FF')
        m.put(ws, q, 5, f"=B{q}/(C{q}*D{q}/(1-D{q}))*{d['days']}", 'n0'); m.put(ws, q, 6, d['source'])
    a, z = r+1+[d['date'] for d in D].index('2025-09-30'), r+len(D); k = z+2; m.head(ws, k, ['Where the rise in a year came from, $m', 'Rate up as much as the gap allows', 'Rate up 1 point']); L_ = [('Rebate share now', '=0.254+B15', '=0.254+0.01', 'p1'), ('Sales growth, same rate and days', f'=B{a}*(C{z}/C{a}-1)', f'=B{a}*(C{z}/C{a}-1)', 'm')]
    for c, sh in (('B', f'B{k+1}'), ('C', f'C{k+1}')): pass
    for i, (lab, x, y, f) in enumerate(L_): m.put(ws, k+1+i, 1, lab); m.put(ws, k+1+i, 2, x, f); m.put(ws, k+1+i, 3, y, f)
    m.put(ws, k+3, 1, 'Higher rebate rate, stays'); m.put(ws, k+4, 1, 'Slower payment, comes and goes'); m.put(ws, k+5, 1, 'All', bold=True)
    for c in 'BC': j = 2 if c == 'B' else 3; m.put(ws, k+3, j, f'=B{a}*C{z}/C{a}*(({c}{k+1}/(1-{c}{k+1}))/(0.254/(1-0.254))-1)', 'm'); m.put(ws, k+4, j, f'=B{z}-B{a}-{c}{k+2}-{c}{k+3}', 'm'); m.put(ws, k+5, j, f'=B{z}-B{a}', 'm', bold=True)
    notes(m, ws, k+7, ['The rebate share by quarter is not published; I use the share of the full year 2025 for every quarter since. If the whole jump were rate, rebates would be 30.8% of gross and sales per user would have fallen about 7%. They fell 3%.', 'Slower payment fits the other side: receivables rose from 306.5 to 689.0 in the same year. The 10-K says rebates are paid 30 to 90 days after the sale, and in some cases up to a year later.', 'The lasting part is already in the price that my cases start from.'])

def leaders(m, ws):
    m.title('LeaderCases', 'What happened when a leader met its first real rival', 'Eleven leaders in devices, drugs and tests, losers in. They set my price and share. The odds come from OddsRule, a separate count.')
    m.head(ws, 4, ['Leader', 'First real rival', 'Growth a year over about five years', 'Price a year', 'Result', 'What happened', 'Price evidence']); D = list(csv.DictReader(open(P/'leader_cases.csv'))); n = len(D)
    for i, d in enumerate(D):
        r = 5+i; m.put(ws, r, 1, d['leader']); m.put(ws, r, 2, d['first_real_rival'])
        for j, k in ((3, 'growth_a_year_about_five_years'), (4, 'price_change_a_year')):
            if d[k]: m.put(ws, r, j, float(d[k]), 'p', '0000FF')
        m.put(ws, r, 5, d['result']); m.put(ws, r, 6, d['what_happened_sales_m'], wrap=True); m.put(ws, r, 7, d['price_note'], wrap=True)
    z = 4+n; r = z+2
    for lab, f, fmt in ((f'Sales shrank', f'=COUNTIF(E5:E{z},"shrank")/COUNTA(E5:E{z})', 'p'), ('Sales slowed to under 10% a year', f'=COUNTIF(E5:E{z},"slowed")/COUNTA(E5:E{z})', 'p'), ('Sales kept growing fast', f'=COUNTIF(E5:E{z},"grew")/COUNTA(E5:E{z})', 'p'), ('Price a year: middle', f'=MEDIAN(D5:D{z})', 'p1'), ('Price a year: average', f'=AVERAGE(D5:D{z})', 'p1'), ('Price a year: average of the five devices with a figure', '=AVERAGE(-0.13,-0.01,-0.08,0,0)', 'p1')): m.put(ws, r, 1, lab, bold=True); m.put(ws, r, 3, f, fmt, bold=True); r += 1
    r += 1; m.head(ws, r, ['What I use for Omnipod in the US', '', *CASES]); R = lambda n_, k, y: m.ref(n_, k, 'fy', y)
    for lab, f, fmt in (('Price a year, 2026 to 2031', lambda q: f"=({R(q,'t1_p',5)}/{sc(m,q,'p1_26')})^(1/5)-1", 'p1'), ('Price in 2031 against 2026', lambda q: f"={R(q,'t1_p',5)}/{sc(m,q,'p1_26')}-1", 'p'), ('Rebates that means, % of gross US sales at a flat list price (25.4% in 2025)', lambda q: f"=1-(1-0.254)*{R(q,'t1_p',5)}/{sc(m,q,'p1_26')}", 'p')):
        r += 1; m.put(ws, r, 1, lab, bold=True); [m.put(ws, r, 3+j, f(q), fmt, bold=True) for j, q in enumerate(CASES)]
    notes(m, ws, r+2, ['The five that shrank had met a rival with a better product in a market already well served. The four that kept growing were in markets where most people still had nothing: braces, sensors, valves, heart plugs. Insulin pumps look like the second group: about 40% to 45% of US type 1 and under 15% of type 2 users have one.', 'But two of the three rivals hold as much or more insulin and last longer. So base price falls about 3% a year, near the device average of 4%, and the bull falls 1%, as Align did. Bear lands near where hepatitis C drugs stood after one year: rebates above 40% of gross.', 'Growth for Watchman, Eylea and Cypher rests on press reports, not filings. Dexcom\'s price figure mixes price, country and type of user.']); widths(ws, 40, 16, ('F', 62)); ws.column_dimensions['B'].width = 40; ws.column_dimensions['G'].width = 50

def market_tab(m, ws):
    m.title('Market', 'How much of the market does each case need?', 'People who could use a pump, share on any pump, and Insulet\'s part. Pump use by 2031 is my assumption. Users in thousands.')
    m.head(ws, 4, ['', 'People (000)', 'On a pump now', 'Insulet users, end 2026', 'Insulet share of pump users now', '', 'Source'])
    G = [('US type 1', 2150, .45, 't1_u', '2.1m (CDC) and 2.2m (Seagrove). On a pump: 40% company, 45% Seagrove'), ('US type 2 on several injections a day', 2200, .08, 't2_u', 'Middle of 2.5m (company) and 1.9m (Seagrove). On a pump: "under 5%" is the company\'s count of automated pumps; "less than 15%" is Seagrove\'s of all pumps. I use 8%'), ('Type 1, other rich countries', 4000, .25, 'in_u', '4m, 25% on pumps (company); 3.2m and over 25% (Seagrove)')]
    for i, (a, n, u, k, w) in enumerate(G): r = 5+i; m.put(ws, r, 1, a); m.put(ws, r, 2, n, 'n0', '0000FF'); m.put(ws, r, 3, u, 'p', '0000FF'); m.put(ws, r, 4, '='+m.ref('Base', k, 'fy', 0), 'n0'); m.put(ws, r, 5, f'=D{r}/(B{r}*C{r})', 'p'); m.put(ws, r, 7, w)
    r = 9; ok = []; pen = {'Bear': (.50, .14, .32), 'Base': (.56, .20, .36), 'Bull': (.61, .32, .42)}
    for n in CASES:
        r += 1; m.head(ws, r, [f'{n}, end of 2031', 'On a pump', 'Insulet users', 'Insulet share of pump users', 'Insulet users, % of all people', 'Same in 2036'])
        for i, (a, _, _, k, _) in enumerate(G):
            r += 1; m.put(ws, r, 1, a); m.put(ws, r, 2, pen[n][i], 'p', '0000FF'); m.put(ws, r, 3, '='+m.ref(n, k, 'fy', 5), 'n0'); m.put(ws, r, 4, f'=C{r}/(B{5+i}*B{r})', 'p'); m.put(ws, r, 5, f'=C{r}/B{5+i}', 'p'); m.put(ws, r, 6, f"={m.ref(n,k,'fy',10)}/B{5+i}", 'p'); ok += [f'Market!D{r}<0.6', f'Market!F{r}<0.4']
            if n == 'Base' and i < 2: m.X['sh_t1' if i == 0 else 'sh_t2x'] = f'Market!$D${r}'
        r += 1
    m.checks.append(('Market: no case needs more than 60% of pump users in 2031 or 40% of all people in 2036', '=AND('+','.join(ok)+')'))
    notes(m, ws, r+1, ['The definition matters. If Seagrove is right (1.9m people, 270,000 already on some pump), there are about 1.6m left to win. On the company\'s count it is 2.4m. My base needs 9% of all 2.2m people in 2031, which either count allows. The bull needs 17%.', 'The company expects pump use in 2028 of 50% to 55% (US type 1), 10% to 15% (US type 2) and 30% to 35% (type 1 abroad).']); widths(ws, 42, 18, ('G', 90))

THR = [('GLP-1 drugs keep many people off mealtime insulin', .30, .25, 'Type 2', 'Management says they delay insulin by about a year and sees no effect on starts. No independent test was found. Doctors\' guidance puts them before mealtime insulin, and a trial of a weekly GLP-1 replaced mealtime insulin'), ('Weekly insulin plus other new drugs cut the need for several shots', .10, .15, 'Type 2', 'Two weekly insulins are approved in the US, for basal use only. Uptake is very slow'), ('Cell therapy frees some type 1 patients from insulin', .15, .15, 'Type 1', 'Vertex: 10 of 12 patients off insulin, but with drugs that suppress the immune system. Its Q3 2026 release gives no status; its follow-up is wanted in pivotal trials in 2027. Sana starts a 12-person trial')]
def threats(m, ws):
    m.title('Threats', 'Drugs and cells that could shrink the need for pumps', 'My odds that each matters by 2036, and how many new users it would take away. The product goes into the base case as lost starts.')
    m.head(ws, 4, ['Threat', 'Odds by 2036', 'New users lost if it happens', 'Expected loss', 'Hits', 'Evidence'])
    for i, (a, p, e, h, w) in enumerate(THR): r = 5+i; m.put(ws, r, 1, a); m.put(ws, r, 2, p, 'p', '0000FF'); m.put(ws, r, 3, e, 'p', '0000FF'); m.put(ws, r, 4, f'=B{r}*C{r}', 'p1'); m.put(ws, r, 5, h); m.put(ws, r, 6, w, wrap=True)
    m.head(ws, 10, ['In the model, 2036', *CASES]); [m.put(ws, 11, 2+j, '='+m.ref(n, 'thr2', 'fy', 10), 'p') for j, n in enumerate(CASES)]; m.put(ws, 11, 1, 'Type 2 starts lost'); m.put(ws, 12, 1, 'Type 1 starts lost'); [m.put(ws, 12, 2+j, '='+m.ref(n, 'thr1', 'fy', 10), 'p1') for j, n in enumerate(CASES)]
    m.checks.append(('Threats: base uses the odds-weighted loss, within one point', '=AND(ABS(Threats!C11-Threats!D5-Threats!D6)<0.01,ABS(Threats!C12-Threats!D7)<0.01)'))
    m.sec(ws, 14, 'Who gets the pump that needs no meal input first?', 6); m.head(ws, 15, ['', 'Launch', 'For', 'Evidence'])
    for i, x in enumerate((('MiniMed Vivera', 'H2 2027 (company plan)', 'Type 1 and type 2', '389 people in the main trial. Filing planned for H1 2027'), ('Insulet type 2 system', '2028 (company plan)', 'Type 2 only', 'Small trials: 68% of time in range, up 24 points. EVOLVE, 350 people, main data 5 March 2027'), ('Tandem, Beta Bionics', 'later', 'both', 'Trials planned'))): [m.put(ws, 16+i, 1+j, v) for j, v in enumerate(x)]
    notes(m, ws, 20, ['How it is in the cases. Base: MiniMed launches first, on a tubed pump, and takes a few points of starts; Insulet follows in late 2028 and type 2 starts then grow about 10% a year. Bear: Insulet is late or its trial disappoints, and type 2 starts fall. Bull: it works at family doctors and type 2 starts more than double by 2031.', 'The trial odds are not split out. WhatIf shows the base case if the type 2 system never launches.']); widths(ws, 54, 16, ('F', 110)); ws.column_dimensions['D'].width = 26

def safety(m, ws):
    m.title('Safety', 'Recalls, death reports and a sales stop: how big could it be?', 'Reports to the FDA are unverified, can repeat and do not show cause. They are counted here because the number moved, not because a fault was shown.')
    m.head(ws, 4, ['Reports naming the company', '2023', '2024', '2025', '2026 to 9 Dec', '2026 per 1,000 users'])
    for i, (a, v, u) in enumerate((('Insulet: deaths', (26, 17, 30, 122), 665), ('Insulet: injuries', (3992, 4679, 5867, 10250), 665), ('Tandem: deaths', (30, 30, 34, 37), None), ('Tandem: injuries', (14260, 24032, 28259, 23855), None))):
        r = 5+i; m.put(ws, r, 1, a); [m.put(ws, r, 2+j, x, 'n0', '0000FF') for j, x in enumerate(v)]
        if u: m.put(ws, r, 6, f'=E{r}/{u}', 'n2')
    m.head(ws, 11, ['Event', 'Cost', 'Odds a year', 'Expected a year, $m', 'Basis'])
    E = [('A correction like March or May 2026, $m', 25, .40, 'Two in 2026 cost about 50 together. One warning letter in 2015. I allow two in five years'), ('US sales stop of three months, profit lost, $m', '=570*0.75', .01, 'Q3 US sales of 570 at a 75% margin. Record: one US import ban among five pump makers in about 25 years (Disetronic, 2003 to 2006), so near 1% a year each'), ('   users who switch and do not return, $m', '=440*0.12*450*12/1000*0.75*3', .01, '12% of US users, three years of margin each. Philips lost far more in sleep machines after 2021 and is still barred from new US sales')]
    for i, (a, c, p, w) in enumerate(E): r = 12+i; m.put(ws, r, 1, a); m.put(ws, r, 2, c, 'm0', None if isinstance(c, str) else '0000FF'); m.put(ws, r, 3, p, 'p', '0000FF'); m.put(ws, r, 4, f'=B{r}*C{r}', 'm'); m.put(ws, r, 5, w)
    m.put(ws, 15, 1, 'Expected cost a year, $m', bold=True); m.put(ws, 15, 4, '=SUM(D12:D14)', 'm', bold=True); m.put(ws, 16, 1, 'In the base case, 2028', bold=True); m.put(ws, 16, 4, '='+m.ref('Base', 'rec', 'fy', 2), 'm', bold=True)
    m.checks.append(('Safety: base carries at least the expected cost of recalls and a sales stop', '=Safety!D16>=Safety!D15-1'))
    notes(m, ws, 18, ['Both 2026 corrections were tubing faults at the Acton plant. The company says it found no safety problem behind the death reports and that none is tied to the corrections. By date of the event there were 53 in 2025 and 90 in 2026, against 30 and 122 by date received: 31 of the 122 describe deaths of 2024 and 2025. Reports peaked at 30 in July and fell to 5 in October and 4 in November, though late ones can still come in. Older type 2 users and recall publicity both raise reports.', 'An FDA warning letter would matter more than its cost: it can hold up Omnipod 6 and the type 2 system. Medtronic waited 16 months for its 780G pump after its letter of December 2021. WhatIf shows a three-month stop with lost users.', 'Law: the EOFlow award (59.4) was reversed on 28 May 2026, so it counts for nothing. The shareholder suit (Hu v. Insulet) has no figure; insurance normally pays most of such claims.']); widths(ws, 52, 15, ('E', 110))

def peer_rows():
    return [(r['name'], r['ticker'], float(r['ev_m']), float(r['sales_m']), float(r['gross_profit_m']), float(r['ebitda_m']), float(r['sales_growth']), r['statistics_url']) for r in csv.DictReader(open(RAWC/'peers_stockanalysis_2026-12-25.csv'))]
# ------------------------------------------------------------------ the shared rule for sale multiples (shared/MODEL_GUIDE.md, 26 December 2026)
def industry(m, ws):
    """The industry ratio: what named peers sell for today against the shared formula. From data/processed/industry_peers.csv."""
    m.title('IndustryPeers', 'Industry ratio: what peers sell for today, against the shared formula', 'The 23 device makers this file named on 24 December 2026, all of them, listed before any ratio was seen. Four stay out, as before: Hologic, Masimo and Penumbra (prices set by takeover bids) and Teleflex (growth from a merger). Leases are left out of value, as in this model.')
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
        ('Middle of past companies like it', lambda n, c: f"MIN(12,1.55*EXP(2.4*({F(f'{c}{q+1}',-.2,.6)}+2*{F(f'{c}{q+2}',-.2,.6)})/3+1.5*({F(f'{c}{q+3}',.2,.7)}-0.2)+1.75*{F(f'{c}{q+4}',0,.3)}))", 'n2', 'shared/scripts/fair_multiple.py'), ('Industry ratio to the power one third', lambda n, c: m.X['ratio_x'], 'n3', 'IndustryPeers tab'), ('Share of it used', lambda n, c: f'0.8*{BEARK}' if n == 'Bear' else '1', 'n2', 'Bear: 0.8, then '+str(BEARK)+' times that, so that the bear ends 2031 on the record of past companies that did badly (0.80 of the price for the worst half of earners; screen/frontier/multiples.md, section 8)'),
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
    m.title('ExitCheck', 'Where the 2031 and 2036 multiples come from', RULE+'The peers on this tab are now only a test. They trade on EBITDA after stock pay, and one that loses money ranks lowest.')
    m.head(ws, 4, ['Peer (device makers with sales above $1bn, plus Beta Bionics)', 'EV / sales', 'EV / EBITDA', 'Sales growth', 'EBITDA margin', 'Rank value (loss = 0)', 'Growth band']); PR = m.c['peers']
    for i, x in enumerate(PR):
        r = 5+i; m.put(ws, r, 1, x[0]); m.put(ws, r, 2, x[2]/x[3], 'x', '0000FF'); m.put(ws, r, 3, x[2]/x[5] if x[5] > 0 else 'loss', 'x', '0000FF'); m.put(ws, r, 4, x[6], 'p', '0000FF'); m.put(ws, r, 5, x[5]/x[3], 'p', '0000FF'); m.put(ws, r, 6, f'=IF(ISNUMBER(C{r}),C{r},0)', 'x'); m.put(ws, r, 7, 'under 1%' if x[6] < .01 else '1% to 10%' if x[6] < .10 else 'over 10%')
    z = 4+len(PR); band = {b: [5+i for i, x in enumerate(PR) if (b == 0 and x[6] < .01) or (b == 1 and .01 <= x[6] < .10) or (b == 2 and x[6] >= .10)] for b in (0, 1, 2)}
    a = z+2
    for b, lab in enumerate(('Under 1% growth: bear in 2031 and 2036', '1% to 10%: base in 2031 and 2036, bull in 2036', 'Over 10%: bull in 2031')):
        m.put(ws, a+b, 1, 'Middle, '+lab, bold=True); m.put(ws, a+b, 3, '=MEDIAN('+','.join(f'F{i}' for i in band[b])+')', 'x', bold=True); m.put(ws, a+b, 5, '=MEDIAN('+','.join(f'E{i}' for i in band[b])+')', 'p'); m.put(ws, a+b, 2, '=MEDIAN('+','.join(f'B{i}' for i in band[b])+')', 'x')
    r = a+4; q = r; R = lambda n, k, y=5: m.ref(n, k, 'fy', y); V = m.val; BD5 = {'Bear': a, 'Base': a+1, 'Bull': a+2}; BD10 = {'Bear': a, 'Base': a+1, 'Bull': a+1}
    def own(n, y0):
        w = sc(m, n, 'wacc'); cf = '+'.join(f"{R(n,'ufcf',y)}/(1+{w})^{y-y0-.5}" for y in range(y0+1, 11)); return (f'({cf}+' if cf else '(')+f"({V(n,'fade0')}+{V(n,'tv')})/(1+{w})^{10-y0})"
    for y, bd, old in ((5, BD5, OLDX[0]), (10, BD10, OLDX[1])):
        r = rule_rows(m, ws, r, y, lambda n, y: f"{R(n,'ebit',y)}/{R(n,'rev',y)}", 'Model: stock pay and depreciation are costs', 'As reported: plants, freight, recalls and depreciation are in the cost', lambda n, c: f"C{bd[n]}*{R(n,'ebitda',y)}/{R(n,'rev',y)}", 'Middle EV / EBITDA of the growth band above, times the margin of the case', old, own)
    r = share_rows(m, ws, r, 'Own record: 68.97m on 28 October 2021 to 69.37m on 27 October 2026, 1.01 times (10-Q cover pages).')
    notes(m, ws, r+1, ['Insulet today: 15.1 times EBITDA after stock pay and 3.3 times sales (StockAnalysis).', 'Left out: Hologic, Masimo and Penumbra, whose prices were set by takeover bids (see Deals); Teleflex, whose growth comes from a merger; and the wide groups Abbott, Medtronic, Stryker and Johnson & Johnson.']); widths(ws, 60, 14, ('E', 60))

DEALS = [('Hologic', 'Blackstone and TPG', '2025 to 2026', 18300, 4100, 1350, 'https://www.businesswire.com/news/home/20251021765122/en/'), ('Masimo', 'Danaher', '2026', 9780, 1560, 367.7, 'StockAnalysis, last price before delisting'), ('Penumbra', 'Boston Scientific', 'pending', 12430, 1560, 209.2, 'StockAnalysis'), ('MiniMed (share listing)', 'public', 'March 2026', 5600, 3100, 370, 'https://www.renaissancecapital.com, in research.md'), ('EOFlow (patch pump)', 'Medtronic, cancelled', '2023', 738, None, None, 'STAT, in research.md'), ('AMF Medical (patch pump)', 'Tandem', '2023', 210, 0, None, 'CHF 62.4m plus up to 129.6m; nothing on sale so far')]
def deals(m, ws):
    m.title('Deals', 'Could Insulet be bought?', 'What buyers paid for device makers, failures in, and how often a company like this is sold.'); m.head(ws, 4, ['Deal', 'Buyer', 'Year', 'Value, $m', 'Value / sales', 'Value / EBITDA', 'Source'])
    for i, x in enumerate(DEALS):
        r = 5+i; [m.put(ws, r, 1+j, v) for j, v in enumerate(x[:3])]; m.put(ws, r, 4, x[3], 'm0', '0000FF'); m.put(ws, r, 7, x[6])
        if x[4]: m.put(ws, r, 5, x[3]/x[4], 'x', '0000FF')
        if x[5]: m.put(ws, r, 6, x[3]/x[5], 'x', '0000FF')
    m.put(ws, 13, 1, 'Also: J&J closed Animas (90,000 users) in 2017 and embecta closed its patch pump in 2024. Neither found a buyer.')
    m.put(ws, 15, 1, 'Sold within five years, of the 18 companies in OddsRule'); m.put(ws, 15, 2, '=5/18', 'p'); m.put(ws, 15, 3, 'Abiomed, Hologic, Masimo, Mindray, Wright Medical'); m.put(ws, 16, 1, 'What I use', bold=True); m.put(ws, 16, 2, '='+sc(m, 'Base', 'w_cust'), 'p', bold=True); m.put(ws, 16, 3, 'About half the record: Insulet is larger than most of them, and Abbott, Medtronic and Dexcom would face questions as sensor or pump makers')
    m.head(ws, 18, ['', *CASES])
    for i, (lab, f, fmt) in enumerate((('Share price in the case, end of 2029', lambda n: f"{m.val(n,'p5')}/(1+{sc(m,n,'wacc')})^2", 'px'), ('Premium', lambda n: sc(m, n, 'prem'), 'p'), ('Price paid, worth today', lambda n: m.val(n, 'cust'), 'px'))): m.put(ws, 19+i, 1, lab); [m.put(ws, 19+i, 2+j, '='+f(n), fmt) for j, n in enumerate(CASES)]
    widths(ws, 54, 20, ('G', 70))

def growth(m, ws):
    m.title('GrowthTest', 'Does it grow at least 15% a year for five years in the bull case?', 'The list asks for 15%. Start: 2026 sales, three quarters reported.'); m.head(ws, 4, ['', *CASES, 'Test'])
    for i, (lab, f, fmt) in enumerate((('Sales FY26', lambda n, c: m.ref(n, 'rev', 'fy', 0), 'm0'), ('Sales FY31', lambda n, c: m.ref(n, 'rev', 'fy', 5), 'm0'), ('Yearly growth, five years', lambda n, c: f'({c}6/{c}5)^(1/5)-1', 'p1'), ('Sales FY36', lambda n, c: m.ref(n, 'rev', 'fy', 10), 'm0'), ('Yearly growth, ten years', lambda n, c: f'({c}8/{c}5)^(1/10)-1', 'p1'), ('All users FY31 (000)', lambda n, c: m.ref(n, 'all_u', 'fy', 5), 'n0'))): m.put(ws, 5+i, 1, lab, bold='Yearly' in lab); [m.put(ws, 5+i, 2+j, '='+f(n, L(2+j)), fmt, bold='Yearly' in lab) for j, n in enumerate(CASES)]
    m.put(ws, 7, 5, '=IF(D7>=0.15,"Passes in the bull case","Fails in the bull case")', bold=True); m.put(ws, 10, 5, 'Company plan of November 2025: over 1,000 in 2028. Under review')
    m.X.update({f'g5_{n.lower()}': f'GrowthTest!${c}$7' for n, c in zip(CASES, 'BCD')}); m.X.update({f'usr31_{n.lower()}': f'GrowthTest!${c}$10' for n, c in zip(CASES, 'BCD')}); widths(ws, 40, 14, ('E', 60))

def odds_rule(m, ws):
    m.title('OddsRule', 'Case odds: one rule, written first, failures in', 'US device makers. Start: first year with sales of $500m to $7bn after growth of at least 15% a year for three years. End: five years later, or the last report. The $1bn floor gave only 10 companies, so the rule lowered it. Growth sets the case; a company that still loses money cannot be bull.')
    D = list(csv.DictReader(open(P/'odds_rule.csv'))); m.head(ws, 4, ['Company', 'Start', 'Sales at start, $m', 'Growth before', 'End', 'Sales at end, $m', 'Spent on deals, $m', 'Growth a year, a third of deal spending taken off', 'Operating margin at end', 'Case'])
    for i, d in enumerate(D):
        r = 5+i; m.put(ws, r, 1, d['company'])
        for j, (k, f) in enumerate((('start', 'i'), ('sales_start', 'm0'), ('growth_before', 'p'), ('end', 'i'), ('sales_end', 'm0'), ('bought', 'm0'), (None, 'p1'), ('margin_end', 'p'))):
            if k is None: m.put(ws, r, 9-1, f'=(MAX(1,F{r}-G{r}/3)/C{r})^(1/(E{r}-B{r}))-1', 'p1')
            elif d[k]: m.put(ws, r, 2+j, float(d[k]), f, '0000FF')
        m.put(ws, r, 10, f'=IF(H{r}<$B${8+len(D)},"Bear",IF(H{r}<$C${8+len(D)},"Base",IF(AND(ISNUMBER(I{r}),I{r}<0),"Base","Bull")))')
    z = 4+len(D); q = z+3; m.head(ws, q, ['Lines between the cases', 'Bear to base', 'Base to bull']); m.put(ws, q+1, 1, 'Growth a year'); m.put(ws, q+1, 2, .055, 'p1', '0000FF'); m.put(ws, q+1, 3, .12, 'p1', '0000FF')
    assert q+1 == 8+len(D)
    r = q+3; m.head(ws, r, ['Result', *CASES]); m.put(ws, r+1, 1, 'Share of companies', bold=True); m.put(ws, r+2, 1, 'My odds', bold=True); m.put(ws, r+3, 1, 'Eleven leaders with a first rival (LeaderCases), by the same lines'); m.put(ws, r+4, 1, 'Middle growth of each group'); m.put(ws, r+5, 1, 'Growth in my case')
    for j, n in enumerate(CASES):
        m.put(ws, r+1, 2+j, f'=COUNTIF($J$5:$J${z},"{n}")/COUNTA($J$5:$J${z})', 'p', bold=True); m.put(ws, r+2, 2+j, '='+sc(m, n, 'prob'), 'p', bold=True); m.put(ws, r+3, 2+j, [6/11, 1/11, 4/11][j], 'p', '0000FF'); g = sorted(float(d['growth']) for d in D if d['case'] == n); m.put(ws, r+4, 2+j, g[len(g)//2] if len(g) % 2 else (g[len(g)//2-1]+g[len(g)//2])/2, 'p1', '0000FF'); m.put(ws, r+5, 2+j, f'=GrowthTest!{L(2+j)}7', 'p1')
    m.checks.append(('OddsRule: my odds are the count, within one point', '=AND('+','.join(f'ABS(OddsRule!{c}{r+1}-OddsRule!{c}{r+2})<0.01' for c in 'BCD')+')'))
    r += 7; m.head(ws, r, ['If a line of the rule moves', 'Companies or cases', *CASES])
    for d in csv.DictReader(open(P/'odds_moves.csv')): r += 1; m.put(ws, r, 1, d['move']); m.put(ws, r, 2, int(d['cases']), 'i', '0000FF'); [m.put(ws, r, 3+j, float(d[k]), 'p', '0000FF') for j, k in enumerate(('bear', 'base', 'bull'))]
    r = bull_margin(m, ws, r+2)
    notes(m, ws, r+2, ['The count is small, and it moves. Two facts pull in opposite ways. Five companies had grown by merging before the start, which Insulet has not: without them the count is 31 / 31 / 38. But few companies whose next year grew under 15%, as I expect for Insulet in 2027, became bull: 53 / 35 / 12 on 17 companies. With both corrections, 12 companies are left: 33 / 50 / 17. Leave out any one of the five bull names and the count is 53 / 24 / 24. I kept the rule as written before the first run. WhatIf shows what each would do.', 'Left out: Insulet itself, and Enovis (then Colfax), which made pumps and welding gear at its start year. Bankrupt: SmileDirect. The SEC\'s industry code decides what is a device maker, so Warby Parker is in.', 'Made by companies/PODD/odds.py from data/processed/odds_all.csv. Hologic and West started at a Covid peak.']); widths(ws, 62, 14)

def bull_margin(m, ws, r):
    m.sec(ws, r, 'The bull margin: what the five fast growers did with theirs', 10); r += 1; m.head(ws, r, ['Company', 'Start', 'End', 'Margin at start, reported', 'Margin at end, reported', 'Start, without one-time items', 'End, without one-time items', 'Change', 'One-time items left out']); a = r+1
    for d in csv.DictReader(open(P/'bull_margin.csv')):
        r += 1; f = lambda k: float(d[k]); m.put(ws, r, 1, d['company']); m.put(ws, r, 2, d['start']); m.put(ws, r, 3, d['end']); m.put(ws, r, 4, f('margin_start_reported'), 'p1', '0000FF'); m.put(ws, r, 5, f('margin_end_reported'), 'p1', '0000FF')
        m.put(ws, r, 6, f"=({d['op_income_start_m']}+{d['one_time_start_m']})/{d['sales_start_m']}", 'p1'); m.put(ws, r, 7, f"=({d['op_income_end_m']}+{d['one_time_end_m']})/{d['sales_end_m']}", 'p1'); m.put(ws, r, 8, f'=G{r}-F{r}', 'p1'); m.put(ws, r, 9, d['one_time_items'])
    z = r
    for lab, f in (('Average change', f'=AVERAGE(H{a}:H{z})'), ('Middle change', f'=MEDIAN(H{a}:H{z})'), ('Average without Dexcom', f'=(SUM(H{a}:H{z})-H{a+2})/4'), ('Insulet, last four quarters', '=0.1843'), ('Bull margin in 2031 by the rule', f'=H{z+4}+H{z+1}'), ('Bull margin in 2031 in the model', f"={m.ref('Bull','ebit','fy',5)}/{m.ref('Bull','rev','fy',5)}"), ('Bull margin in 2036: the above plus 1.1 (Align -6.5 to 2022, Dexcom +8.7 to 2025)', f'=H{z+5}+0.011'), ('Bull margin in 2036 in the model', f"={m.ref('Bull','ebit','fy',10)}/{m.ref('Bull','rev','fy',10)}")): r += 1; m.put(ws, r, 1, lab, bold=True); m.put(ws, r, 8, f, 'p1', bold=True)
    m.checks.append(('OddsRule: the bull margin follows the five fast growers in 2031 and 2036, within half a point', f'=AND(ABS(OddsRule!H{z+6}-OddsRule!H{z+5})<0.005,ABS(OddsRule!H{z+8}-OddsRule!H{z+7})<0.005)')); return r

def guide_tab(m, ws):
    m.title('GuideRecord', 'How often did Insulet\'s first guide of the year meet the brokers?', 'Every year with a broker figure I could find, misses in. Good = the middle of the guide at or above the brokers. Then the odds after a good and a weak guide, by the count in OddsRule.')
    D = list(csv.DictReader(open(P/'guide_record.csv'))); m.head(ws, 4, ['Year', 'Guide, low, $m', 'Guide, high, $m', 'Brokers before it, $m', 'Middle against brokers', 'Verdict', 'Sales in the end, $m', 'Note', 'Source'])
    for i, d in enumerate(D):
        r = 5+i; m.put(ws, r, 1, int(d['year']), 'i'); [m.put(ws, r, 2+j, float(d[k]), 'm0', '0000FF') for j, k in ((0, 'guide_low_m'), (1, 'guide_high_m'), (2, 'brokers_m'), (5, 'sales_that_year_m')) if d[k]]; m.put(ws, r, 8, d['note']); m.put(ws, r, 9, d['source'])
        if d['brokers_m']: m.put(ws, r, 5, f'=(B{r}+C{r})/2/D{r}-1', 'p1'); m.put(ws, r, 6, f'=IF(E{r}>=0,"At or above","Below")')
        else: m.put(ws, r, 6, 'No broker figure found')
    z = 4+len(D); r = z+2
    m.put(ws, r, 1, 'Good guides', bold=True); m.put(ws, r, 2, f'=COUNTIF(F5:F{z},"At or above")', 'i', bold=True); m.put(ws, r+1, 1, 'Years counted', bold=True); m.put(ws, r+1, 2, f'=COUNT(E5:E{z})', 'i', bold=True); m.put(ws, r+2, 1, 'Chance I use', bold=True); m.put(ws, r+2, 2, f'=B{r}/B{r+1}', 'p', bold=True); m.put(ws, r+3, 1, 'Years in which sales beat the brokers\' earlier figure'); m.put(ws, r+3, 2, f'=SUMPRODUCT((D5:D{z}>0)*(G5:G{z}>D5:D{z}))', 'i'); C = r+2
    N = [x for x in csv.DictReader(open(P/'odds_rule.csv')) if x['next_year']]; hi = [sum(x['case'] == c and float(x['next_year']) >= GOOD for x in N) for c in CASES]; lo = [sum(x['case'] == c and float(x['next_year']) < GOOD for x in N) for c in CASES]
    r += 5; m.head(ws, r, [f'The 18 companies by growth in their next year', *CASES, 'All']); q = r
    for lab, v in ((f'Next year at {GOOD:.1%} or more', hi), ('Next year below', lo)): r += 1; m.put(ws, r, 1, lab); [m.put(ws, r, 2+j, x, 'i', '0000FF') for j, x in enumerate(v)]; m.put(ws, r, 5, f'=SUM(B{r}:D{r})', 'i')
    for lab, k in (('Odds after a good guide, one added to each', q+1), ('Odds after a weak guide, one added to each', q+2)): r += 1; m.put(ws, r, 1, lab, bold=True); [m.put(ws, r, 2+j, f'=({c}{k}+1)/(E{k}+3)', 'p', bold=True) for j, c in enumerate('BCD')]
    r += 1; m.put(ws, r, 1, 'The two averaged at my chance'); [m.put(ws, r, 2+j, f'=$B${C}*{c}{r-2}+(1-$B${C})*{c}{r-1}', 'p') for j, c in enumerate('BCD')]; r += 1; m.put(ws, r, 1, 'My odds today'); [m.put(ws, r, 2+j, '='+sc(m, n, 'prob'), 'p') for j, n in enumerate(CASES)]
    notes(m, ws, r+2, ['No case is ever impossible, so I add one company to each count before I turn it into odds.', 'A guide is not a year of sales. In every finished year on this list Insulet\'s sales beat the brokers\' earlier figure, after good guides and weak ones. So the true swing should be smaller than this count says.', 'The line is 5% US growth, about 10.2% in total. It sits 1.3 points under the brokers. The five years that beat the brokers clear it too. 2022 and 2024 just miss it. So the chance stays 50%.', 'The 2016 broker figure may still hold a unit sold that month. 2025 is the closest call: as a miss it would make the chance 40%.']); widths(ws, 58, 15, ('H', 60))

BIG = [('Type 1 in the US', '={t1}', 'As in the bull case in 2036'), ('US type 2 on several shots a day', '=2300*0.62*0.50', '2.3m people, 62% on a pump, half on Omnipod: a little above the bull'), ('US type 2 on one shot a day', '=3000*0.25*0.50', '3m people (company), a quarter on a pump'), ('Type 2 outside the US', '=4000*0.15*0.45', '4m people (company)'), ('Type 1 abroad, with Asia', '={in}+2000*0.15*0.45', 'Bull case plus 2m people in Asia (company)')]
def big_idea(m, ws):
    m.title('BigIdea', 'Is there a much bigger company here? The test, and the answer', 'Rule set before the first run: a big idea counts in the buying range only if it is worth at least 1.5 times the bull case today, has a source, and is not already in the bull.')
    m.head(ws, 4, ['2036: a pump that needs no input becomes normal care', 'Users (000)', 'Net $ a month', 'Sales, $m', 'Basis']); t1, inn = m.ref('Bull', 't1_u', 'fy', 10), m.ref('Bull', 'in_u', 'fy', 10); P1, P2, PI = [m.ref('Bull', k, 'fy', 10) for k in ('t1_p', 't2_p', 'in_p')]
    for i, (a, f, w) in enumerate(BIG): r = 5+i; m.put(ws, r, 1, a); m.put(ws, r, 2, f.replace('{t1}', t1).replace('{in}', inn), 'n0'); m.put(ws, r, 3, '='+[P1, P2, P2+'*0.7', PI+'*0.8', PI][i], 'n0'); m.put(ws, r, 4, f'=B{r}*C{r}*12/1000', 'm0'); m.put(ws, r, 5, w)
    m.put(ws, 10, 1, 'All', bold=True); m.put(ws, 10, 2, '=SUM(B5:B9)', 'n0', bold=True); m.put(ws, 10, 4, '=SUM(D5:D9)', 'm0', bold=True)
    m.put(ws, 11, 1, 'Cash less debt in 2036, bull case, $m'); m.put(ws, 11, 4, '='+m.ref('Bull', 'cash', 'fy', 10)+'-'+m.ref('Bull', 'debt', 'fy', 10), 'm0'); m.put(ws, 12, 1, 'Shares in 2036, bull case, m'); m.put(ws, 12, 4, '='+m.ref('Bull', 'sh', 'fy', 10), 'm')
    m.put(ws, 13, 1, 'Worth today (Frontier tab)'); m.put(ws, 13, 4, f"=Frontier!B{m.fr['pv']}", 'px'); m.put(ws, 14, 1, 'Bull case today'); m.put(ws, 14, 4, '='+m.val('Bull', 'val'), 'px'); m.put(ws, 15, 1, 'Times the bull case', bold=True); m.put(ws, 15, 4, '=D13/D14', 'x', bold=True)
    m.put(ws, 16, 1, 'Sales in the bull case in 2036, $m'); m.put(ws, 16, 4, '='+m.ref('Bull', 'rev', 'fy', 10), 'm0')
    m.put(ws, 17, 1, '=IF(D15>=1.5,"Passes the size test. Not counted all the same: see the notes","Not clearly larger than the bull case: left out of the range and given no odds")', bold=True)
    notes(m, ws, 19, ['The people are in the company\'s own long-term plan (Investor Day, November 2025): 17 million in all. But the bull case already has the no-input pump at family doctors and 680,000 US type 2 users in 2036. What is left over is people on one shot a day and type 2 abroad, where Insulet has no product, no trial and no payer.', 'The pod as a carrier for other drugs was looked at too. The research chief spoke of "adjunctive therapies" and named no product. Drug Delivery sales fell from 57.5 to about 20 in four years. I found nothing to size, so it is worth nothing here.']); widths(ws, 54, 14, ('E', 60))
    m.X.update(idea_px=f"Frontier!$B${m.fr['px']}", idea_pv=f"Frontier!$B${m.fr['pv']}", idea_x='BigIdea!$D$15', idea_rev='BigIdea!$D$10')

def whatif(m, ws):
    f = P/'reruns.json'; T = json.loads(f.read_text())['rows'] if f.exists() else []
    m.title('WhatIf', 'One change at a time: value, buying range and signal', 'Every formula of the model rerun with one change (companies/PODD/sensitivity.py). Static results: rerun after any change to inputs. The first row must match the live model.')
    m.head(ws, 4, ['Change', *CASES, 'Weighted', 'Start buying from', 'to', 'Signal'])
    for i, x in enumerate(T):
        r = 5+i; m.put(ws, r, 1, x['label']); [m.put(ws, r, 2+j, v, 'px', '0000FF') for j, v in enumerate([*x['cases'], x['weighted'], *x['start']])]; m.put(ws, r, 8, x['signal'])
        for a, c in (('be', 'B'), ('ba', 'C'), ('bu', 'D'), ('w', 'E'), ('lo', 'F'), ('hi', 'G')): m.X[f"w_{x['key']}_{a}"] = f'WhatIf!${c}${r}'
    if T: m.checks.append(('WhatIf: the typed rerun matches the live model', f"=ABS(WhatIf!$E$5-Valuation!E{m.V['val']})<0.2"))
    widths(ws, 92, 13)

# ------------------------------------------------------------------ share price path: a rule, not a choice
BEARK = 0.969           # the bear multiple over 0.8 of the formula: set so that the bear ends 2031 at 0.80 of the price, its row in the record (data/processed/multiple_inputs.json, bear_second)
PXR = {'Bear': (0.8, 0.84), 'Base': (2.59, 3.34), 'Bull': (4.31, 6.61)}           # each case's own 2031 and 2036 share price over today's price; set by iteration
WR = {'Bear': 0.364, 'Base': 1.27, 'Bull': 2.196}           # what the case is worth today over today's price; set by iteration
XS = {'Bear': 4.96, 'Base': 0, 'Bull': 0}           # shares sold in each of 2030 and 2031, millions; set by iteration
def path(n):
    a, b = PXR[n]; line = [a/1.1**(5-i) for i in range(1, 6)]
    p = [1.0]+[round(x, 3) for x in (line[0]**.5, *line[1:])]+[round(a*(b/a)**(i/5), 3) for i in range(1, 6)]
    for y in range(1, 6): p[y] = min(p[y], round(WR[n]*1.1**y, 3))                  # stock pay and new shares count at the lower of the path and what the case itself is worth by then
    return p
EXIT = dict(s5=[2.42, 4.95, 6.05], s10=[2.3, 4.66, 5.29]); OLDX = [1.44, 2.48, 3.65], [1.34, 2.48, 3.01]          # times sales, from the shared rule; and before 26 December 2026
TM = [0.064, 0.22, 0.235]
def chain(x0, steps):
    out = []; v = x0
    for s in steps: v *= s; out.append(round(v, 3))
    return out

def config():
    H, src = history(); q = H['Q']['2026-09-30']; date, price = market.close('PODD'); est = {int(r.get('calendarYear') or str(r.get('date'))[:4]): r for r in EST()}
    T4 = [H['Q'][x] for x in sorted(H['Q'])[-4:]]; tt = lambda f: sum(f(o) for o in T4); B = lambda be, ba, bu: {'Bear': be, 'Base': ba, 'Bull': bu}; ser = []
    def s(k, lab, u, f, v, why, source=JUDG, *seed): ser.append((k, lab, u, f, v, why, source, *seed))
    # ---- users
    s('mo', 'Months in the column', '#', 'i', [3]+[12]*10, 'The FY26 column holds only the fourth quarter', 'n/a')
    s('t1_s', 'New US type 1 users (000)', '000', 'm', B([16.3, 54, 47, 42, 40, 39, 38, 38, 38, 38, 38], [16.3, 60, 57, 57, 58, 59, 60, 61, 62, 63, 64], [16.3, 68, 70, 73, 76, 79, 81, 83, 84, 85, 86]),
      ['Three rivals and falling reviews: starts drop by 40% in four years, as Medtronic\'s and Tandem\'s did when a better pump came', 'About 67 in 2026, and type 1 starts were "flattish to down" before rivals came. Management\'s low view for 2027 has starts flat to down and a mid-single-digit share loss. I take 10% off in 2027 and 5% in 2028. After that more people moving to pumps offsets lost share', 'Omnipod 6 holds share near today\'s, and pump use rises to 60%'], 'UserBuild and LeaderCases tabs; '+C3+'; '+WF)
    s('t1_l', 'US type 1 users lost a year', '%', 'p1', B([.10, .115, .125, .125, .12]+[.115]*6, [.10]+[.105]*10, [.10, .10, .10, .095, .095]+[.09]*6), ['Users now have somewhere else to go without a tube', '"About 10%", very steady, with no tubeless rival on sale. I add half a point', 'Omnipod 6 keeps people'], C3)
    s('t2_s', 'New US type 2 users (000)', '000', 'm', B([12, 45, 41, 39, 39]+[40]*6, [12, 53, 60, 67, 74, 80, 84, 87, 90, 92, 94], [12, 62, 80, 101, 122, 140, 152, 160, 165, 168, 170]),
      ['MiniMed sells the first pump that needs no meal input, holding 300 units. Insulet\'s own is late or disappoints', 'About 52 in 2026. Flat in 2027 while rivals arrive and only better patients are signed up. The no-input system launches late in 2028. Starts then grow 10% a year, slowing. In 2031 Insulet has 9% of all 2.2m people', 'The no-input pump works at family doctors. Starts more than double by 2031'], 'UserBuild and Market tabs; '+C3)
    s('t2_l', 'US type 2 users lost a year', '%', 'p1', B([.275, .32, .33, .33]+[.32]*7, [.275, .275, .27, .265, .26, .255]+[.25]*5, [.275, .25, .22, .20, .19, .18, .175]+[.17]*4), ['The rate moves toward the top of the 20% to 40% range', 'Never disclosed. Baird says 25% to 30%; the company says more than double type 1 but not as high as 40%. It improves slowly, since most leave in the first 90 days and sales staff are now paid to keep them', 'A pump without meal input is easier to live with'], WF)
    s('in_s', 'New users abroad (000)', '000', 'm', B([20, 68, 59, 53, 51]+[50]*6, [20, 81, 82, 83, 85, 87, 88, 89, 90, 91, 92], [20.5, 92, 104, 115, 124, 132, 138, 142, 145, 147, 148]),
      ['The move to Omnipod 5 is done and tenders favour cheaper pumps', 'About 85 in 2026 (follows from users up about a quarter). The switch to Omnipod 5 is 80% done and new countries are smaller, so starts hold near 80 to 90 while pump use goes from 25% to about 36%', 'Middle East, Canada, Australia and type 2 approval in Europe'], 'UserBuild and Market tabs; '+C3)
    s('in_l', 'Users abroad lost a year', '%', 'p1', B([.10, .11, .12, .12]+[.115]*7, [.10]*11, [.10]+[.095]*3+[.09]*7), 'All-user retention is about 90%', 'Q1 2026 call (secondary transcript)')
    s('thr1', 'Type 1 starts lost to cell therapy', '%', 'p1', B([0]*4+[.005, .01, .015, .02, .03, .035, .04], [0]*6+[.005, .01, .015, .02, .0225], [0]*11), 'Threats tab: odds times effect in 2036, reached in even steps', 'Threats tab')
    s('thr2', 'Type 2 starts lost to GLP-1 and other drugs', '%', 'p1', B([0, .01, .03, .05, .07, .09, .11, .12, .13, .14, .15], [0, 0, .01, .02, .03, .04, .05, .06, .07, .08, .09], [0]*11), 'Threats tab: odds times effect in 2036, reached in even steps', 'Threats tab')
    # ---- price
    up = B([.93, .94, .95, .97, .98]+[.99]*5, [.96, .97, .97, .98, .98, .985]+[.99]*4, [.975, .99, .99, .995, .995]+[1.0]*5); ip = B([.99, .98, .98, .985, .985]+[.99]*5, [1.0]+[.99]*9, [1.02]+[1.0]*9)
    s('t1_p', 'US net revenue per type 1 user a month', '$', 'm', {n: [dict(Bear=484, Base=490, Bull=495)[n]]+chain(460, up[n]) for n in CASES},
      ['Pharmacy managers play four makers against each other. Down 7%, 6% and 5%, then less: 21% by 2031', '460 for 2026 as a whole (UserBuild); the fourth quarter is always higher, and the three cases span the guide for it. Down 4% in 2027: half is the lower level reached in Q3 and Q4, half new contracts. Then 3%, 3%, 2%, 2%. That is 13% by 2031, with rebates near 35% of gross. Rebates already rose from 23.1% to 25.4% in 2025, before rivals', 'Down 2.5% in 2027, then 1% or less, as Align'], LC+'; PriceGap tab; '+K10)
    s('in_p', 'Net revenue per user abroad a month', '$', 'm', {n: [326]+chain(344, ip[n]) for n in CASES}, ['Tenders push 2% a year off', '344 for 2026, up from 314 as users moved to Omnipod 5 and the dollar fell. That move is 80% done. Flat in 2027, then down 1% a year. Currency held', 'The last move to Omnipod 5 adds 2%, then flat'], 'UserBuild tab')
    s('dd', 'Drug Delivery sales', '$m', 'm', [5.9, 20, 18]+[0]*8, 'Guide for 2026: down 40%. The Amgen contract ends in December 2028', K10+'; '+Q3R)
    # ---- costs
    s('cpu', 'Cash cost of pods per user a month', '$', 'm', B([101, 100, 101.5, 102.5, 103]+[103]*6, [101, 98, 97.5, 96.5, 95.5, 94.5, 93.5, 92.5, 91.5, 90.5, 89.5], [101, 98, 97.5, 96.5, 95.5, 94.5, 93.5, 92.5, 91.5, 90.5, 89.5]),
      ['Lines run below capacity', '583 of cash cost in nine months of 2026 without the recalls, on 652,000 users, is about 99. More machines take it down 1% a year. Type 2 users need more insulin and more pods, which works the other way', 'As in base. The bull margin follows the record of fast growers (OddsRule), who did not keep the gains of scale'], 'accounts.csv: cost of sales 681.7 less recalls 38.5, depreciation about 57 and stock pay 3; '+Q10)
    s('cp_dd', 'Cash cost of Drug Delivery', '%', 'p', [.60]*11, 'Not disclosed. Contract work, so a lower margin', JUDG)
    s('rd', 'Research and development (cash)', '$m', 'm', B([88, 370, 370, 350, 335, 325, 320, 320, 320, 320, 320], [88, 375, 395, 412, 428, 443, 457, 470, 483, 495, 507], [88, 410, 465, 520, 590, 660, 745, 825, 905, 975, 1040]), ['Programmes are cut from 2029', '91.6 in Q3 2026, about 86 without stock pay and depreciation. The company plans at least 1,000 over 2026 to 2028, and is above that pace. Up 5% in 2028, then 3% to 4%', 'About a tenth of sales, as now: more systems and more countries'], Q10+'; Investor Day, Nov 2025')
    s('sg', 'Selling, general and administrative (cash)', '%', 'p1', B([.411, .405, .417, .425, .430, .4335]+[.4315]*5, [.411, .386, .376, .365, .360, .355, .357, .358, .359, .360, .361], [.411, .393, .387, .382, .379, .377, .379, .380, .381, .383, .383]),
      ['Three rivals mean more spending per user, and price cuts I do not see. Set so that the margin falls to about 8% in 2031: MiniMed earns 6.3% and Tandem loses 2.4%. The bad half of past earners ended between -1% and 8%', '39.4% in nine months of 2026 (1,012.8 less stock pay 49 and depreciation 16); about 40% for the year with the usual heavy fourth quarter. It was 44% of sales in 2024 and 43% in 2025 as reported. The gain slows, because falling prices take sales but not work', 'Set so that the margin follows the five fast growers in OddsRule: 22.4% in 2031 and 23.5% in 2036. They spent most of the gain on growth'], Q10+'; OddsRule tab')
    s('rec', 'Recalls and a possible sales stop', '$m', 'm', B([11.5, 70, 40, 25]+[21]*7, [11.5]+[21]*10, [11.5]+[12]*10), ['A third correction and an FDA warning letter in 2027', '38.5 booked of about 50 for the two corrections of 2026. Then the expected yearly cost on the Safety tab', 'Fewer faults'], 'Safety tab; '+Q10)
    s('sbc_pct', 'Stock compensation as % of revenue', '%', 'p1', B([.026]*3+[.028]*8, [.026, .026, .025, .025, .024, .024]+[.023]*5, [.026, .025, .024, .023, .022, .021]+[.02]*5), '81.8 in the last four quarters is 2.6% of sales', Q10)
    # ---- capital
    s('capex_core_d', 'Capex, with software', '$m', 'm', B([123, 250, 200, 160, 140]+[130]*6, [123, 265, 265, 255, 250, 258, 265, 270, 275, 280, 285], [123, 290, 320, 335, 350, 370, 390, 405, 420, 430, 440]),
      ['Costa Rica is built, then little growth to serve', '127 in nine months, and the company says the year will be higher than 2025 (211 with software); its free cash flow guide of 275 needs about 250. Costa Rica opens in 2029. Then about 5.5% of sales. Each year holds 10 for cloud software, which the accounts book as other assets', 'More lines for a million and a half users'], Q10+'; '+C3)
    s('dep_core_r', 'Depreciation rate', '%', 'p1', [.108, .110, .112]+[.115]*8, '25 a quarter on 919 of plant is 10.9% a year. It rises a little when Costa Rica starts', Q10)
    s('amort_d', 'Amortization of intangibles', '$m a year', 'm', [3.2]+[13]*7+[10, 5, 0], '114.8 of intangibles, about 3 a quarter', Q10)
    s('cash_yield', 'Interest earned on cash', '%', 'p1', [.029]+[.027]*10, '4.1 in Q3 2026 on 560 of average cash is 2.9% a year', Q10)
    s('px_index', 'Share price path used for the buyback (multiple of today)', 'x', 'n2', B(path('Bear'), path('Base'), path('Bull')), 'Rule: half way to the case\'s own line in 2027, on it from 2028. The line is the 2031 price brought back at 10% a year, then on to the 2036 price. Never above what the case itself is worth that year, so stock pay and new shares add no value', JUDG)
    for k, lab, v, why in [('ar', 'Receivables', B([.216, .21]+[.205]*9, [.216, .21]+[.205]*9, [.216, .21]+[.205]*9), '21.6% of the last four quarters at Q3 2026, 19.1% at end 2025. It rose as three wholesalers pay later'), ('inv', 'Inventory', B([.175, .18, .18]+[.175]*8, [.172, .168]+[.165]*9, [.172, .165]+[.16]*9), '17.3% at Q3 2026, 16.7% at end 2025. About eight months of cost'), ('oca', 'Other current assets and contract costs', [.085]*11, '8.5% at Q3 2026: prepaid 216 and sales commissions 56'), ('ap', 'Payables', [.045]*11, '5.1% at Q3 2026, 2.8% at end 2025'), ('cl', 'Contract liabilities', [.005]*11, '0.5%'), ('ocl', 'Accrued and other current liabilities', [.20]*11, '19.4% at Q3 2026, 21.1% at end 2025. A third is rebates owed')]:
        s(k+'_pct', lab+' as % of revenue', '%', 'p1', v, why, Q10)
    # ---- debt and shares
    s('repay_tl', 'Term loan repaid', '$m', 'm', [1.2]+[4.7]*4+[448.0]+[0]*5, '1% a year, the rest due 2031, paid from cash', Q10); s('rate_tl', 'Interest rate: term loan', '%', 'p1', [.0525]*11, 'SOFR plus 1.75%; 460 swapped to 3.47% plus 1.75%', Q10)
    s('repay_sn', 'Senior notes repaid', '$m', 'm', [0]*7+[441.4]+[0]*3, 'Due April 2033, paid from cash', Q10); s('rate_sn', 'Interest rate: senior notes', '%', 'p1', [.068]*11, '6.5% coupon plus costs', Q10)
    s('repay_ot', 'Equipment and plant loans repaid', '$m', 'm', [1, 20, 29]+[0]*8, 'Both due 2028', Q10); s('rate_ot', 'Interest rate: equipment and plant loans', '%', 'p1', [.06]*11, 'My estimate', JUDG)
    s('buyback', 'Buybacks', '$m', 'm', B([400]+[0]*7+[100, 150, 150], [400]+[0]*5+[450, 250, 650, 700, 700], [400]+[0]*5+[850, 650, 1200, 1300, 1400]), ['Stops after 2026: the count must grow, see new shares', 'About 400 planned for Q4 2026. 1,115 is approved to the end of 2028. But the count has not fallen in five years (68.97m in October 2021, 69.37m in October 2026), so I count no fall after this quarter and leave the cash in the company until 2031', 'As in base'], C3+'; '+Q3R+'; SEC XBRL, 10-Q cover pages: https://data.sec.gov/api/xbrl/companyfacts/CIK0001145197.json')
    s('eq_raise', 'New shares sold, in dollars', '$m', 'm', {n: [round(XS[n]*price*path(n)[y], 1) if y in (4, 5) else 0 for y in range(11)] for n in CASES}, ['No bill needs the money. Past companies that did badly sold shares or paid with them, so the project rule asks for a count at least 1.20 times today\'s in five years. Stock pay gives part of it. The rest is sold in 2030 and 2031, and the cash stays in', 'None: the count keeps to its own record', 'None'], 'shared/MODEL_GUIDE.md; screen/frontier/multiples.md, section 8')
    c = lambda k, lab, u, f, v, why, so=JUDG: (k, lab, u, f, v, why, so)
    scal = [c('prob', 'Probability', '%', 'p', [.50, .22, .28], 'Count of 18 device makers from a rule written first, failures in: 50% ended under 5.5% growth a year, 22% between, 28% at 12% or more. Eleven leaders who met a first rival split 55 / 9 / 36 by the same lines', OR),
        c('t2_rel', 'Type 2 revenue per user against type 1', '%', 'p', [.90]*3, 'Not disclosed. 60% of type 2 is Medicare or Medicaid, against about 40% for type 1. In 2027 rivals\' prices are the same for both', 'UserBuild tab'), c('p1_26', 'US net revenue per type 1 user a month, all of 2026', '$', 'n0', 460, 'What 2026 sales need: see UserBuild', 'UserBuild tab'),
        c('wacc', 'Discount rate', '%', 'p1', .10, '10-year Treasury 5.03% plus about 5 points. The same in every case and for every company on the list: risk sits in the cases. Beta is 1.06', 'US Treasury 2026-12-23'), c('tg', 'Terminal growth', '%', 'p1', [.01, .025, .03], 'People with diabetes grow 1% to 2% a year; price falls a little'),
        c('tm', 'Terminal operating margin (after stock comp)', '%', 'p1', TM, 'Rule: each case\'s own 2036 margin, rounded'), c('ronic', 'Return on new capital after year 10', '%', 'p', [.10, .15, .20], 'Base sales need about $1 of capital for each $2.5 of sales'),
        c('tax_rate', 'Tax rate', '%', 'p1', .21, '20.0% in nine months of 2026; the company guides to 20% to 20.5%. I add half a point for less Malaysian relief later', Q10), c('min_tax', 'Minimum annual cash tax (state, foreign)', '$m', 'm', 0, 'Inside the rate'),
        c('nol0', 'Tax losses and credits left, as losses', '$m', 'm', 210, 'Deferred tax asset of 82 at end 2025 less about 38 used in 2026 is 44 of tax, or 210 of income at 21%. The company pays nearly full cash tax after 2027', K10), c('dep_cogs', 'Share of depreciation in cost of revenue', '%', 'p', .70, 'My estimate: mostly plants and lines'), c('dep_rnd', 'Share of depreciation in R&D', '%', 'p', .10, 'My estimate'), c('am_cogs', 'Share of amortization in cost of revenue', '%', 'p', .30, 'My estimate'),
        c('sbc_cogs', 'Share of stock comp in cost of revenue', '%', 'p', .05, 'My estimate'), c('sbc_rnd', 'Share of stock comp in R&D', '%', 'p', .15, 'My estimate'), c('min_cash', 'Minimum cash before the model issues shares', '$m', 'm', 100, 'A 750 credit line is unused', Q10),
        c('other_claims', 'Other claims and assets', '$m', 'm', -11.6, 'Debt is carried at 962.2 after 11.6 of costs not yet written off, so 973.8 is owed. Operating leases (51.9) are left out because rent is in costs. EOFlow: nothing', Q10),
        c('exit_metric', 'Exit multiple basis (1 = EBITDA before stock comp, 2 = sales)', '#', 'i', 2, 'The rule is fitted on sales'), c('exit_eb5', 'Year-5 EV / EBITDA (not used)', 'x', 'x', [13.6, 18.5, 21.7], 'Not used. The sales multiple in other words, as it stood on 26 December 2026', 'ExitCheck tab'), c('exit_s5', 'Year-5 EV / sales', 'x', 'n2', EXIT['s5'], 'What past companies with the same growth and margins sold for (shared/scripts/fair_multiple.py), times 0.91 because device makers sell for less than that today. The bear takes 0.8 of it, and less again so that it ends on the record of past companies that did badly', 'ExitCheck tab; screen/frontier/multiples.md, section 8'),
        c('exit_eb10', 'Year-10 EV / EBITDA (not used)', 'x', 'x', [14.3, 17.1, 18.6], 'Not used, as above', 'ExitCheck tab'), c('exit_s10', 'Year-10 EV / sales', 'x', 'n2', EXIT['s10'], 'Same rule with 2036 growth and margins', 'ExitCheck tab; screen/frontier/multiples.md, section 8'), c('div_ps', 'Dividends per share', '$', 'n2', 0, 'None'),
        c('prem', 'Premium a buyer pays on top of the case\'s own price', '%', 'p', 0., 'None. The formula price already sits above what the market pays, so a premium found on market prices would count twice. The sale counts only times its odds', 'MODEL_GUIDE.md, drug companies, point 1; Deals tab'), c('w_dcf', 'Weight: DCF', '%', 'p', .43, 'Equal weight with the year-5 exit'), c('w_exit', 'Weight: year-5 exit value', '%', 'p', .43, 'As above'), c('w_cust', 'Weight: company-specific (sale of the company)', '%', 'p', .14, 'Chance of a sale within five years: about half the record of 28%', 'Deals tab')]
    ph = lambda k, lab, v, why, so=JUDG: ('ph_'+k, 'Share of annual revenue: '+lab, '%', 'p', [1]+v, why, so); wu = 'A small first quarter and a large fourth, as in 2025 and 2026, less steep as growth slows'
    qin = [ph('us', 'US Omnipod', [.231, .245, .252, .272, .236, .246, .252, .266], wu, 'Compare Hist_Q'), ph('intl', 'Abroad', [.233, .245, .253, .269, .236, .247, .253, .264], wu), ph('dd', 'Drug Delivery', [.25]*8, 'Even')]
    D0 = lambda k, lab, f, fmt='n0', u='000', d0=None, ab=None, **kw: Row(k, lab, u, fmt, d=f, d0=d0, ab=ab, agg=None, **kw)
    def roll(k, lab):
        t = {'t1': '*(1-{thr1})', 't2': '*(1-{thr2})', 'in': ''}[k]; st = '({%s_s}%s)' % (k, t)
        return [D0(k+'_u', lab+': users at end', '={%s_u<}+%s-{%s_l}*({%s_u<}+%s/2)' % (k, st, k, k, st), d0='={g.open_%s}+%s-{%s_l}/4*({g.open_%s}+%s/2)' % (k, st, k, k, st), bold=True), D0(k+'_a', '   average users', '=({%s_u<}+{%s_u})/2' % (k, k), d0='=({g.open_%s}+{%s_u})/2' % (k, k))]
    rows = ['Users', *roll('t1', 'US type 1'), *roll('t2', 'US type 2'), D0('us_u', 'US users', '={t1_u}+{t2_u}'), *roll('in', 'Abroad'), D0('all_u', 'All users', '={us_u}+{in_u}', ab='k_u', bold=True), D0('t2_p', 'US net revenue per type 2 user a month', '={t1_p}*{s.t2_rel}', 'm', '$'),
        'Sales', D0('r_t1', 'US type 1 (my split)', '={t1_a}*{t1_p}*{mo}/1000', 'm', '$m'), D0('r_t2', 'US type 2 (my split)', '={t2_a}*{t2_p}*{mo}/1000', 'm', '$m'), Row('rev_us_d', 'US Omnipod', d='={r_t1}+{r_t2}', ab='seg_us', agg=None), Row('rev_intl_d', 'Omnipod abroad', d='={in_a}*{in_p}*{mo}/1000', ab='seg_intl', agg=None), Row('rev_dd_d', 'Drug Delivery', d='={dd}', ab='seg_dd', agg=None), D0('cg_d', 'Cash cost of pods', '=({t1_a}+{t2_a}+{in_a})*{cpu}*{mo}/1000', 'm', '$m'),
        'Numbers for the memo (first column only)', *[Row('z_'+k, k, 'x', 'n2', d='=0', d0='=0', agg=None) for k in XKEYS]]
    costs = [('pod', 'Pods', 'cogs', None, None, 'cg_d'), ('dd', 'Drug Delivery', 'cogs', 'dd', 'cp_dd', None), ('rd', 'R&D', 'rnd', None, None, 'rd'), ('sg', 'SG&A', 'sga', None, 'sg', None), ('rec', 'Recalls and a possible sales stop', 'cogs', None, None, 'rec')]
    e = lambda y, k='revenueAvg': float(est[y][k])/(1e6 if 'eps' not in k else 1); ebit4 = tt(lambda o: o['rev']-o['cogs']-o['rnd']-o['sga']-o['other_opex']); gp4 = tt(lambda o: o['rev']-o['cogs'])
    return dict(ticker='PODD', name='Insulet Corporation', cur='USD', gaap='US GAAP', ppy=4, stub=1, last_actual='2026-09-30', price=round(price, 2), price_date=date, price_src='StockAnalysis daily history, shared/data/raw/px_PODD.json', fy_label=lambda d: f'FY{d:%y}', xkeys=XKEYS,
        segments=[('us', 'US Omnipod'), ('intl', 'Omnipod abroad'), ('dd', 'Drug Delivery')], hist=H, sources=src,
        inputs_note='Users in thousands, revenue per user in dollars a month. The FY26 column holds only the fourth quarter.', ppe_classes=[('core', 'Plant, lines and software', 'declining')], debt=[('tl', 'Term loan (2031)'), ('sn', 'Senior notes 6.5% (April 2033)'), ('ot', 'Equipment and Costa Rica loans (2028)')],
        globals=[('open_ppe_core', 'Opening plant', '$m', round(q['ppe'], 3), 'm', 'Balance sheet 30 Sep 2026', Q10), ('open_debt_tl', 'Opening debt: term loan (after costs)', '$m', 470.8, 'm', 'Principal 473.8', Q10), ('open_debt_sn', 'Opening debt: senior notes (after costs)', '$m', 441.4, 'm', 'Principal 450.0', Q10), ('open_debt_ot', 'Opening debt: equipment and Costa Rica loans', '$m', round(q['debt']-470.8-441.4, 3), 'm', '24.9 and 25.1', Q10),
            ('open_t1', 'US type 1 users, 30 Sep 2026 (000, my split)', '#', 355, 'm', 'UserBuild: US users up about 18% in a year to about 433', 'UserBuild tab'), ('open_t2', 'US type 2 users, 30 Sep 2026 (000, my split)', '#', 78, 'm', 'Same', 'UserBuild tab'), ('open_in', 'Users abroad, 30 Sep 2026 (000)', '#', 265, 'm', 'All users up just over 20%, US in the high teens, so abroad up about a quarter', 'UserBuild tab')],
        scalars=scal, series=ser, qinputs=qin, driver_rows=rows, costs=costs,
        shares=dict(basic=[('Common shares, 27 Oct 2026 (cover page)', 69.371043, '2026-10-27', Q10)], options=[('Vested options', .108507, 153.21, K10), ('Unvested options', .183914, 239.78, K10), ('Share units', .392874, 0, K10), ('Performance units, at 100%', .206850, 0, K10)], converts=[],
            notes=['Awards are those of end 2025, the last full table. The 2023 performance units paid 200%; paying 200% again would add 0.3%. Later awards are in the yearly stock pay.', 'Stock pay costs twice only in the usual sense: old awards are in the share count, new ones are a cash cost in the cash flows and add shares in the exit.', 'No convertible notes are left. The last were retired in 2025.', 'Check: reported diluted shares in Q3 were 69.49m.']),
        case_story=STORY, val_note='Cash flows and a year-5 exit weigh 43% each. A 14% weight goes to a sale of the company at the case\'s own price. The DCF treats stock comp as a cash cost.', verdict=VERDICT, custom_note='A buyer pays the case\'s own share price at the end of 2029, with no premium, discounted to today',
        custom_value=lambda m, si: "=MAX(0.01,($D${x5}*{c}{rev}+{c}{cash}-{c}{debt}+$D${oth})/{c}{sh})/(1+$D${w})^(({c}$5-{vd})/365.25)*(1+$D${pr})".format(x5=m.sr['exit_s5'], oth=m.sr['other_claims'], w=m.sr['wacc'], pr=m.sr['prem'], c='$'+L(m.col['fy', 5]), rev=m.pos['rev'], cash=m.pos['cash'], debt=m.pos['debt'], sh=m.pos['sh'], vd=m.G['valdate']),
        extra_tabs={'UserBuild': first(user_build), 'PriceGap': price_gap, 'LeaderCases': leaders, 'Market': market_tab, 'Threats': threats, 'Safety': safety, 'IndustryPeers': industry, 'ExitCheck': exit_tab, 'Deals': deals, 'GrowthTest': growth, 'OddsRule': odds_rule, 'GuideRecord': guide_tab, 'BigIdea': late(big_idea), 'WhatIf': late(whatif)},
        frontier=dict(title='A pump that needs no input becomes normal care for insulin users', story='The type 2 system works so well that family doctors prescribe it, first for people on several shots a day, then for people on one, here and abroad. Sales build on the BigIdea tab.', rev='=BigIdea!D10', rev_why='17 million people in the company\'s long-term plan. The BigIdea tab takes a share of each group', margin=.245, margin_why='A point above the bull in 2036: research and overheads are spread over more sales', mult=22.5, mult_why='5.29 times sales over a 23.5% margin, as for the bull in 2036', net_cash='=BigIdea!D11', net_cash_why='As in the bull case', shares='=BigIdea!D12', shares_why='As in the bull case', notes=['I do not count this case, give it no odds and leave it out of my value. The bull already holds most of it: the no-input pump and 680,000 US type 2 users in 2036. The rest has no product, no trial and no payer yet.', 'Source: Insulet Investor Day, 20 November 2025. People: 8 million reachable now, 9 million later.']),
        reverse=dict(m0=round(ebit4/tt(lambda o: o['rev']), 3), m0_why='Operating profit of the last four quarters over sales', s2c=2.5, s2c_why='Sales added per dollar of new plant and working capital, about what the base case needs', margins=[.16, .18, .20, .22, .25], verdict=REVERSE),
        peers=peer_rows(), comp_gp=round(gp4, 1), comp_ebitda=round(ebit4+tt(lambda o: o['da']), 1), comp_src='Last four quarters from 10-Q and 10-K, after stock comp',
        guidance=GUIDE(e), unit_econ=[('US type 1 users (000)', 'n0', '{t1_u}'), ('US type 2 users (000)', 'n0', '{t2_u}'), ('Users abroad (000)', 'n0', '{in_u}'), ('All users (000)', 'n0', '{all_u}'), ('US net revenue per type 1 user a month, $', 'n0', '{t1_p}'), ('Net revenue per user abroad a month, $', 'n0', '{in_p}'), ('EBITDA margin after stock comp', 'p', '{ebitda}/{rev}')],
        hist_kpis=[('k_u', 'Users, year end (000; floors given by the company, in February up to 2024)', 'n0'), ('k_ru', 'Omnipod sales per average user a month ($)', 'n0')],
        summary_notes=['US type 1 and type 2 are my split; the company gives only US and abroad.', 'Capex includes software, which the company shows on its own line.', '2024 net income holds a one-time tax gain; 2025 holds a loss of 123.9 on retiring convertible notes.', 'Receivables for 2023 and 2024 are current assets less cash, stock and prepaid items. Fourth-quarter diluted shares are my estimate.'])

def EST():
    d = json.loads((RAWC/'fmp_estimates.json').read_text()); return d if isinstance(d, list) else d.get('data') or d.get('annual') or next(v for v in d.values() if isinstance(v, list))
def GUIDE(e):
    n = 2405.4
    return [('Total revenue', 'FY26', 2708.1*1.22, 2708.1*1.23, e(2026), '{rev@fy0}', 'm', 'Three quarters are reported. The guide is 22% to 23% as reported', Q3R), ('US Omnipod', 'FY26', 1919.8*1.175, 1919.8*1.185, None, '{rev_us@fy0}', 'm', 'Guide 17.5% to 18.5%', Q3R), ('Operating margin', 'FY26', .191, .191, None, '{ebit@fy0}/{rev@fy0}', 'p1', 'Guide: up about 1.5 points from 17.6%, before recall costs. Mine is as reported, with 50 of recalls', Q3R), ('Free cash flow', 'FY26', 275, 275, None, '211.7-13.1+{cfo@fq0}-{capex@fq0}', 'm', 'Guide "about 275", before software of about 18. Nine months: 211.7', C3),
        ('Total revenue', 'FY27', None, None, e(2027), '{rev@fy1}', 'm', 'Company view: total growth "modestly below the mid-teens". Formal guide in February', C3+'; '+FM), ('US Omnipod', 'FY27', 2265*1.09, 2265*1.14, None, '{rev_us@fy1}', 'm', 'Company range of 9% to 14%, pointing to the low end. I am at about 7%: its low end holds price steady, and I do not', WF), ('Total revenue', 'FY28', None, None, e(2028), '{rev@fy2}', 'm', 'Lower: I take 3% off price and let starts of type 1 users fall', FM), ('Total revenue', 'FY29', None, None, e(2029), '{rev@fy3}', 'm', 'Lower: abroad slows once Omnipod 5 is everywhere', FM), ('Total revenue', 'FY30', None, None, e(2030), '{rev@fy4}', 'm', '', FM),
        ('Operating profit', 'FY27', None, None, e(2027, 'ebitAvg'), '{ebit@fy1}', 'm', 'Consensus is adjusted', FM), ('Operating profit', 'FY28', None, None, e(2028, 'ebitAvg'), '{ebit@fy2}', 'm', 'Lower price falls nearly whole to profit', FM), ('Operating profit', 'FY30', None, None, e(2030, 'ebitAvg'), '{ebit@fy4}', 'm', 'Brokers see a 23% margin. I hold it near 20%', FM), ('Earnings per share', 'FY27', None, None, e(2027, 'epsAvg'), '{pbt@fy1}*0.79/{sh@fy1}', 'n2', 'Taxed at 21%, before the last tax credits', FM), ('Earnings per share', 'FY28', None, None, e(2028, 'epsAvg'), '{pbt@fy2}*0.79/{sh@fy2}', 'n2', '', FM), ('All users (000)', 'FY28', 1000, 1000, None, '{all_u@fy2}', 'n0', 'Plan of November 2025, under review', 'Investor Day')]
STORY = {'Bear': 'Three tubeless rivals arrive in one year, one with 300 units and a week of wear. Pharmacy managers play four makers against each other, and US price falls 21% by 2031. New type 1 users drop by 40%. MiniMed owns the pump that needs no meal input, and a third of type 2 users keep leaving every year. A third correction and an FDA warning letter hold up new products. Abroad stops growing once Omnipod 5 is everywhere. Sales stand still near 3.3 billion and the margin halves.',
    'Base': 'Growth fades but does not stop. Rivals take a tenth of new type 1 users in 2027. US price falls 13% by 2031, about 3% a year. The no-input system launches late in 2028 and type 2 users more than double by 2031, though a quarter still leave each year. Abroad grows from a third to 40% of sales. Lower prices eat the gains of scale, so the margin stays near 20%.',
    'Bull': 'Omnipod 6 keeps Insulet\'s share near today\'s, and new sellers bring more people to pumps. Price slips 1% a year. The no-input pump works at family doctors, type 2 starts more than double and fewer leave. Users reach 1.5 million in 2031. The margin rises to about 22%, as at the fast growers in my count.'}
VERDICT = 'Start buying'
REVERSE = ['At a 20% operating margin, which my base case has in 2036, sales must grow about 9.6% a year for ten years. That is about 8.0 billion of sales, 2.5 times today. My base case grows 5.4% a year.',
    'At a 25% margin the price needs about 7% a year. My bull case has 12% a year at 23%. So the price sits between base and bull, nearer to base.',
    'Has anyone done it? Of the 18 device makers in OddsRule, 8 grew at least 9.6% a year over the five years that followed. I have no count for ten years.',
    'A sales pool check: 8.0 billion at today\'s revenue per user is about 1.6 million users, against about 725,000 at the end of 2026. My bull case has 1.5 million by 2031, my base 1.1 million.']
