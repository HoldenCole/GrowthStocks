"""Amprius Technologies (NYSE: AMPX) model configuration. All money in US$ millions.
Revenue = MWh x price per kWh, by where the customer sits: Ukraine, rest of Europe with the Middle East and Africa, North America, Asia Pacific.
Neither volume nor price is published. Volume in 2026 = known sales / my starting price, so sales do not move when the price guess does.
A lasting ceasefire is an event with yearly odds that moves two things at once: volume sold to Ukraine and volume sold to European makers who supply it. The price stays on one path.
Sources: data/research.md, data/processed/accounts.csv and facts.csv, data/spot_check.md."""
import csv, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'shared/scripts'))
from modelkit import Row, CASES, L, F
import market, std
P = Path(__file__).parent/'data/processed'
FACT = {r['id']: r for r in csv.DictReader(open(P/'facts.csv'))}; fv = lambda k: float(FACT[k]['value'])
SEC = 'https://www.sec.gov/Archives/edgar/data/1899287/'
Q3 = SEC+'000189928726000071/ampx-20260930.htm'; REL = SEC+'000189928726000069/ampx-2026x11x03x8kex991.htm'; K10 = SEC+'000189928726000015/ampx-20251231.htm'; K24 = SEC+'000189928725000012/ampx-20241231.htm'; Q325 = SEC+'000162828025050308/ampx-20250930.htm'
PROXY = SEC+'000189928726000026/ampx-20260428.htm'; OTA = SEC+'000189928726000065/attachment0001redacted2026.htm'; SHELF = SEC+'000110465926115105/tm2626736d1_exfilingfee.htm'
CALL = 'https://stockanalysis.com/stocks/ampx/transcripts/725039-q3-2026/'; ROTH = 'https://stockanalysis.com/stocks/ampx/transcripts/582706-the-38th-annual-roth-conference/'
SES = 'https://www.sec.gov/Archives/edgar/data/0001819142/000181914226000066/ses-ex99d1.htm'; ENVX = 'https://www.sec.gov/Archives/edgar/data/0001828318/000182831826000069/enovixq32026financialres.htm'; ENS = 'https://www.sec.gov/Archives/edgar/data/0001289308/000119312526434415/d143472dex991.htm'
BNEF = 'https://about.bnef.com/insights/clean-transport/battery-pack-prices-rise-5-to-117-per-kilowatt-hour-as-storage-demand-and-policy-changes-push-up-costs-bloombergnef/'
AVAV = 'https://www.sec.gov/Archives/edgar/data/1368622/000155837025008838/avav-20250430x10k.htm'; USC = 'https://www.law.cornell.edu/uscode/text/10/4865'; S154 = 'https://www.govinfo.gov/content/pkg/PLAW-118publ31/html/PLAW-118publ31.htm'; BM = 'https://source.benchmarkminerals.com/article/china-extends-pause-on-rare-earth-and-battery-export-controls-until-2027'
STAN = 'https://web.stanford.edu/~kuangxu/papers/BatterySuppChain24/'; POLY = 'https://www.riotimesonline.com/ukraine-ceasefire-odds-fall-polymarket-2026/'; JUDG = 'Judgment, data/spot_check.md part 2'
BLUE = '0000FF'; REG = [('na', 'North America'), ('eu', 'Rest of Europe, Middle East, Africa'), ('ua', 'Ukraine-based customers'), ('ap', 'Asia Pacific')]

# ---------------------------------------------------------------- history
def history():
    seg = {'A': {}, 'Q': {}}; kp = {'A': {}, 'Q': {}}
    for y in (2024, 2025):
        n = f'fy{y-2000}'; u = fv(f'rev_ukr_{n}'); seg['A'][f'{y}-12-31'] = {'seg_na': fv(f'rev_na_{n}'), 'seg_ua': u, 'seg_eu': fv(f'rev_emea_{n}')-u, 'seg_ap': fv(f'rev_apac_{n}')}
    seg['A']['2023-12-31'] = {'seg_na': 6.219, 'seg_ua': 0.0, 'seg_eu': 2.834, 'seg_ap': 0.0}      # 2023: the filing gives only the United States and the rest of the world
    for q, e in (('q1_25', '2025-03-31'), ('q2_25', '2025-06-30'), ('q3_25', '2025-09-30'), ('q4_25', '2025-12-31'), ('q1_26', '2026-03-31'), ('q2_26', '2026-06-30'), ('q3_26', '2026-09-30')):
        u = fv(f'rev_ukr_{q}'); seg['Q'][e] = {'seg_na': fv(f'rev_na_{q}'), 'seg_ua': u, 'seg_eu': fv(f'rev_emea_{q}')-u, 'seg_ap': fv(f'rev_apac_{q}')}
    na = 8.216-5.766; ro = 10.631-na; seg['Q']['2024-12-31'] = {'seg_na': na, 'seg_ua': ro*6.4/16, 'seg_eu': ro*4.3/16, 'seg_ap': ro*5.3/16}      # Q4 2024: US is the year less nine months, the rest is split like the year
    for e, v in {'2024-12-31': 15.9, '2025-03-31': 36.8, '2025-06-30': 29.1, '2025-09-30': 53.3, '2025-12-31': 44.5, '2026-03-31': 46.1, '2026-06-30': 36.5, '2026-09-30': 46.0}.items(): kp['Q'][e] = {'k_rpo': v}
    for e, v in {'2024-12-31': 15.9, '2025-12-31': 44.5}.items(): kp['A'][e] = {'k_rpo': v}
    H, src = std.standard('AMPX', override={'revenue': ['Revenues']}, seg=seg, kpis=kp)
    for fr in ('A', 'Q'):                                                                         # regions are published rounded: put the rounding difference in the largest one
        for e, o in H[fr].items():
            if 'seg_na' in o: d = o['rev']-sum(o[f'seg_{k}'] for k, _ in REG); assert abs(d) < .25, (e, d); o['seg_eu'] += d
    for y in ('2024', '2025'):                                                                    # the fourth quarter's weighted shares are not filed: four times the year less three quarters
        q = H['Q'][f'{y}-12-31']
        if q.get('shares_wtd') is None: q['shares_wtd'] = 4*H['A'][f'{y}-12-31']['shares_wtd']-sum(H['Q'][f'{y}-{m}']['shares_wtd'] for m in ('03-31', '06-30', '09-30'))
    for fr, k in (('A', 'k_gm'), ('Q', 'k_gm')):
        for o in H[fr].values(): o[k] = 1-o['cogs']/o['rev']
    src = [(k, fr, e, v, tag, form, acc, fd) for k, fr, e, v, tag, form, acc, fd in src]+[(r['description'], '', r['period_or_asof'], f"{r['value']} {r['unit']}", k, r['type'], r['source_url'], '2026-12-25') for k, r in FACT.items()]
    src.append(('Revenue by region 2023 and nine months of 2024: US and rest of world', '', '2023, 9M 2024', '6.219 and 2.834; 5.766 and 7.770', 'revenue note', '10-K, 10-Q', K24+' ; '+Q325, '2026-12-25'))
    return H, src

# ---------------------------------------------------------------- extra tabs
S = lambda m, n, k: f'{n}!$D${m.sr[k]}'
W = lambda m, f: '='+'+'.join(f"{S(m,n,'prob')}*({f(n)})" for n in CASES)
def lines(m, ws, r, items, head=''):
    """items: (label, row key, format) for each case, all years"""
    m.head(ws, r, [head]+m.fyl)
    for n in CASES:
        for lab, k, f in items: r += 1; m.put(ws, r, 1, f'{n}: {lab}'); [m.put(ws, r, 2+y, '='+m.ref(n, k, 'fy', y), f) for y in range(m.Y)]
    return r
def orders(m, ws):
    m.title('Orders', 'Orders in hand, new orders and sales', 'US$ m. Orders in hand are signed orders not yet delivered, as the company reports them. New orders = change in orders in hand + sales.')
    e = sorted(x for x in m.H['Q']['cols'])[-8:]; m.head(ws, 4, ['']+[m.ql(__import__('datetime').date.fromisoformat(x)) for x in e]+['Last 4', '4 before'])
    for r, lab in ((5, 'Sales'), (6, 'Orders in hand at the end'), (7, 'New orders'), (8, 'New orders / sales'), (9, 'Orders in hand, in months of sales')): m.put(ws, r, 1, lab, bold=r > 6)
    for i, x in enumerate(e):
        c = L(2+i); m.put(ws, 5, 2+i, '='+m.h('Q', 'rev', x), 'm'); m.put(ws, 6, 2+i, '='+m.h('Q', 'k_rpo', x), 'm'); m.put(ws, 7, 2+i, f'={c}6-{L(1+i)}6+{c}5' if i else 12.1, 'm', None if i else BLUE); m.put(ws, 8, 2+i, f'={c}7/{c}5', 'n2'); m.put(ws, 9, 2+i, f'={c}6/{c}5*3', 'n1')
    for c, a in (('J', 'F{0}:I{0}'), ('K', 'B{0}:E{0}')):
        for r in (5, 7): m.put(ws, r, ord(c)-64, '=SUM('+a.format(r)+')', 'm')
        m.put(ws, 8, ord(c)-64, f'={c}7/{c}5', 'n2', bold=True)
    m.head(ws, 11, ['What this supports in 2027', 'US$ m', 'How'])
    for r, (a, b, f, w) in enumerate((('Sales at the pace of the last four quarters of new orders', '=J7', 'm', 'New orders have trailed sales, so this alone means no growth from here'), ('Sales at the pace of Q3 2026 orders, times four', '=I7*4', 'm', 'The best quarter so far. A year earlier Q3 also jumped, and the next quarter fell by two thirds'), ('My base case for 2027', '='+m.ref('Base', 'rev', 'fy', 1), 'm', ''), ('Same, needs new orders a quarter of about', '='+m.ref('Base', 'rev', 'fy', 1)+'/4', 'm', 'Slightly above the best quarter so far, Q3 2026 at 48.6'), ('Consensus for 2027', fv('cons_rev2027_avg'), 'm', 'Nine analysts')), 12):
        m.put(ws, r, 1, a); m.put(ws, r, 2, b, f, None if isinstance(b, str) else BLUE); m.put(ws, r, 3, w)
    m.put(ws, 18, 1, 'Orders come in and ship fast, so orders in hand say little about 2028. They do say this: growth of 60% or more in 2027 is not yet in signed orders.'); ws.column_dimensions['A'].width = 58
def volume(m, ws):
    m.title('VolumePrice', 'Volume and price: what is known, and my split', 'The company publishes neither. Sales are known. I choose a price per region and work the volume back, so the known sales stay fixed.')
    m.head(ws, 4, ['2026, base case', 'Sales, US$ m', 'My price, $ per kWh', 'Volume, MWh', 'Volume at half the way to $350', 'Volume at $700'])
    for i, (k, lab) in enumerate(REG): r = 5+i; m.put(ws, r, 1, lab); m.put(ws, r, 2, f"={m.G['ytd_'+k]}+{m.ref('Base','q4_'+k,'fy',0)}", 'm'); m.put(ws, r, 3, '='+S(m, 'Base', 'p0_'+k), 'n0'); m.put(ws, r, 4, f'=B{r}/C{r}*1000', 'n0'); m.put(ws, r, 5, f'=B{r}/((C{r}+350)/2)*1000', 'n0'); m.put(ws, r, 6, f'=B{r}/700*1000', 'n0')
    m.put(ws, 9, 1, 'Total', bold=True); [m.put(ws, 9, ord(c)-64, f'=SUM({c}5:{c}8)', f, bold=True) for c, f in (('B', 'm'), ('D', 'n0'), ('E', 'n0'), ('F', 'n0'))]; m.put(ws, 9, 3, '=B9/D9*1000', 'n0', bold=True)
    for i, t in enumerate(['What bounds it: $350 per kWh is the company\'s "very long-term floor" for cells, 70% of them round cells. Packs sell at $600 to $1,300. The US line is planned at about $700 (270 to 300 MWh for about $200M). An ordinary pack costs $117 and an ordinary car cell $78.', 'So 2026 volume is between 207 MWh (at $700) and 414 MWh (at $350). That is 10% to 21% of the 2 GWh a year the makers are said to have ready.', 'The WhatIf tab moves the whole starting price to $350 and to $700 with sales and margin held fixed.']): m.put(ws, 11+i, 1, t)
    r = lines(m, ws, 16, (('MWh sold', 'vol', 'n0'), ('average price, $ per kWh', 'avgp', 'n0')), 'Where it goes')
    m.put(ws, r+2, 1, 'Past pace: sales grew 2.7 times in 2024, 3.0 times in 2025 and about 2.0 times in 2026. My base case has volume up 40% in 2027 and 30% in 2028.'); ws.column_dimensions['A'].width = 52
PEACE = [.03, .30, .45, .55, .62, .67, .71, .74, .76, .78]
def peace(m, ws):
    m.title('Peace', 'If the war stops: when, with what odds, and what it does', 'One event moves two things: volume sold to Ukraine and volume sold to European makers who supply it. The price of cells follows one path, set by rivals. Odds are for a ceasefire that holds before the year starts.')
    m.head(ws, 4, ['Chance it holds before the year starts', *m.fyl[1:]]); r = 4
    for n in CASES: r += 1; m.put(ws, r, 1, n); [m.put(ws, r, 2+i, '='+m.ref(n, 'pc', 'fy', i+1), 'p') for i in range(10)]
    r += 1; m.put(ws, r, 1, 'All cases, at their odds', bold=True); [m.put(ws, r, 2+i, '='+'+'.join(f"{S(m,n,'prob')}*{L(2+i)}{5+j}" for j, n in enumerate(CASES)), 'p', bold=True) for i in range(10)]
    r += 1; m.put(ws, r, 1, 'My overall odds, set first'); [m.put(ws, r, 2+i, v, 'p', BLUE) for i, v in enumerate(PEACE)]
    m.checks.append(('Peace: odds by case average to my overall odds', '=MAX('+','.join(f'ABS(Peace!{L(2+i)}8-Peace!{L(2+i)}9)' for i in range(10))+')<0.01'))
    for i, t in enumerate(['Outside view: on 5 November 2026 Polymarket put a ceasefire at 44% by the end of 2027, on thin trading ('+POLY+'). I use 30%, because I need one that holds. These are the same odds as in the AIRO model of this project.', 'On 10 December 2026 the US secretary of state said the war "is not on the verge of a resolution".', 'The other side: the chief executive says one-way drones "would decrease" and scouting drones "probably increase". Europe also rearms after a truce. So I cut other European sales by a fifth, not more.']): m.put(ws, 11+i, 1, t)
    m.head(ws, 15, ['What a ceasefire takes in 2028, base case', 'If the war goes on', 'If it has stopped', 'Lost']); y = 2; r = 15; x = lambda k: m.ref('Base', k, 'fy', y)
    for k, lab in REG:
        r += 1; keep = S(m, 'Base', 'ku') if k == 'ua' else f"(1-{S(m,'Base','ec')})" if k == 'eu' else '1'; m.put(ws, r, 1, lab); m.put(ws, r, 2, f"={x('w_'+k)}*{x('pw_'+k)}/1000", 'm'); m.put(ws, r, 3, f"=B{r}*{keep}*(1-{S(m,'Base','pp')})", 'm'); m.put(ws, r, 4, f'=C{r}-B{r}', 'm')
    r += 1; m.put(ws, r, 1, 'Total', bold=True); [m.put(ws, r, c, f'=SUM({L(c)}16:{L(c)}19)', 'm', bold=True) for c in (2, 3, 4)]; m.put(ws, r, 5, f'=D{r}/B{r}', 'p', bold=True); m.put(ws, r+1, 1, 'Used in the model (both, at their odds)'); m.put(ws, r+1, 2, '='+x('rev'), 'm'); ws.column_dimensions['A'].width = 52
def marketshare(m, ws):
    m.title('MarketShare', 'Does the forecast fit in the market?', 'US$ m. The company puts allied defence drone cells at $445M in 2026, priced at $350 per kWh, growing 28% a year. It claims about 30%. About a quarter of its sales are not drones.')
    m.head(ws, 4, ['']+m.fyl); m.put(ws, 5, 1, 'Allied defence drone cells, at $350 per kWh, growing 28% to 2031 then slower'); g = [None, .28, .28, .28, .28, .28, .22, .18, .14, .12, .10]; m.put(ws, 5, 2, 445, 'm0', BLUE)
    for y in range(1, 11): m.put(ws, 6, 2+y, g[y], 'p', BLUE); m.put(ws, 5, 2+y, f'={L(1+y)}5*(1+{L(2+y)}6)', 'm0')
    m.put(ws, 6, 1, 'growth'); m.put(ws, 7, 1, 'Same, in MWh'); [m.put(ws, 7, 2+y, f'={L(2+y)}5/0.35', 'n0') for y in range(11)]; r = 8
    for n in CASES: r += 1; m.put(ws, r, 1, f'{n}: share of that volume if 75% of cells go into drones', bold=True); [m.put(ws, r, 2+y, f"=0.75*{m.ref(n,'vol','fy',y)}/{L(2+y)}7", 'p', bold=True) for y in range(m.Y)]
    m.put(ws, 13, 1, 'Share in the base case holds near 17%. In the bull it doubles to about a third, against makers that are adding plants now. In the bear it falls to a twentieth.')
    m.put(ws, 14, 1, 'The 28% is the company\'s own figure from a call. Nobody independent confirms it.'); ws.column_dimensions['A'].width = 74
def rules(m, ws):
    m.title('Rules', 'US rules on Chinese-linked batteries: both sides', 'The rules close a door on Chinese cells. They open it for every non-Chinese maker, and part of Amprius\'s own supply is Chinese.')
    T = [('1 Oct 2027', 'No Pentagon money for batteries from CATL, BYD, Envision, EVE, Gotion or Hithium', 'Small. These six do not lead in drone cells', S154), ('1 Jan 2028', 'New Pentagon programmes: no Chinese-linked parts or technology', 'The main date for new US drones', USC), ('1 Jan 2029', 'Same for standard batteries', '', USC), ('30 Jan 2031', 'Same for programmes that already run', 'Old programmes can wait', USC)]
    m.head(ws, 4, ['From', 'Rule', 'Read', 'Source'])
    for i, t in enumerate(T): [m.put(ws, 5+i, 1+j, x) for j, x in enumerate(t)]
    m.head(ws, 10, ['', 'Helps Amprius', 'Helps the others, or hurts Amprius'])
    B = [('Supply', 'Four Korean makers, two signed US makers, a US grant line for 2028', 'Four Chinese makers still fill much of the volume. Their share is not published. They cannot serve these programmes'), ('Material', 'A US supplier (Group14) signed in December 2026', 'Berzelius of Nanjing was 36% of cost of sales in 2025 and about 46% in Q1 2026. More than 95% of part cost must be clean'), ('Rivals', '', 'SES AI makes a clean cell with the same energy in Korea. Enovix has a military-approved Korean plant. Both add lines by mid-2027. EnerSys buys Ultralife'), ('Price', 'Clean cells earn a premium. North American packs sell for $145 per kWh against $117. I add no price rise for it', 'They also cost more to make: 8% more in Korea and 17% more in the US than in China'), ('China\'s side', '', 'China ends its export tax refund in January 2027. Its pause on export rules for strong cells ends on 10 January 2027')]
    for i, t in enumerate(B): [m.put(ws, 11+i, 1+j, x, wrap=j > 0) for j, x in enumerate(t)]
    lines(m, ws, 18, (('North American volume, MWh', 'v_na', 'n0'), ('North American price, $ per kWh', 'pw_na', 'n0'), ('extra cost of clean cells', 'na_f', 'n2')), 'How it enters the model'); ws.column_dimensions['A'].width = 44; ws.column_dimensions['B'].width = 60; ws.column_dimensions['C'].width = 70
def margin(m, ws):
    m.title('Margin', 'Where gross margin comes from and where it can go', 'Reported by quarter, then my cases as cash gross margin (before depreciation and stock pay).')
    e = sorted(m.H['Q']['cols'])[-8:]; m.head(ws, 4, ['']+[m.ql(__import__('datetime').date.fromisoformat(x)) for x in e]); m.put(ws, 5, 1, 'Gross margin, reported'); [m.put(ws, 5, 2+i, '='+m.h('Q', 'k_gm', x), 'p') for i, x in enumerate(e)]
    m.put(ws, 6, 1, 'What the company needs in Q4 2026 for its 28% year'); m.put(ws, 6, 9, .35, 'p', BLUE)
    r = lines(m, ws, 8, (('cell cost, share of sales', 'cg_cell', 'p'), ('freight, share of sales', 'fr', 'p'), ('cash gross margin', 'gm', 'p')), 'My cases')
    m.head(ws, r+2, ['Peers, last 12 months', 'Gross margin']); r += 2
    for a, b in (('Energizer', .38), ('EnerSys', .30), ('Ultralife', .26), ('Microvast', .26), ('AeroVironment', .28), ('Unusual Machines', .35), ('CATL, nine months of 2026', .227), ('Enovix', .22), ('SES AI', .14), ('Red Cat', .09), ('CBAK Energy', .05), ('Eos', -.72)): r += 1; m.put(ws, r, 1, a); m.put(ws, r, 2, b, 'p', BLUE)
    m.put(ws, r+2, 1, 'Of the battery makers here only Energizer, a shop brand, earns more than 30%. My bull ends near 34%, for flat US cells, sea freight and scale; the company says its products range up to the high 30s. My base ends at 30%, the level of EnerSys: 27% today plus about 4 points of freight, less 1 for price and clean supply. Enovix reported 30.1% in Q3 2026 and 22.3% for nine months.')
    m.put(ws, r+3, 1, 'Government money is not in any of these margins. It counts once, as cash still to come.'); ws.column_dimensions['A'].width = 56
def funding(m, ws):
    m.title('Funding', 'What growth ties up, and who pays for it', 'US$ m. Receivables, stock and advances to makers were 64% of last-12-month sales in September 2026, and 37% after supplier credit.')
    m.head(ws, 4, ['']+m.fyl); r = 4; x = lambda k, n, y: m.ref(n, k, 'fy', y)
    for n in CASES:
        for lab, k, f in (('EBITDA before stock pay', 'ebitda_adj', 'm'), ('money tied up by growth (minus = used)', 'dnwc', 'm'), ('capital spending', 'capex', 'm'), ('planned share sale', 'raise_s', 'm'), ('further share sale to keep minimum cash', 'raise_x', 'm'), ('cash at year end', 'cash', 'm'), ('price of new shares', 'px', 'px'), ('shares (m)', 'sh', 'm')):
            r += 1; m.put(ws, r, 1, f'{n}: {lab}', bold=k == 'cash'); [m.put(ws, r, 2+y, ('=-' if k in ('dnwc', 'capex') else '=')+x(k, n, y), f, bold=k == 'cash') for y in range(m.Y)]
        r += 1; m.put(ws, r, 1, f'{n}: growth in shares'); [m.put(ws, r, 2+y, f'={L(2+y)}{r-1}/{L(1+y)}{r-1}-1', 'p') for y in range(1, m.Y)]
    m.put(ws, r+2, 1, 'Shares grew about 16% a year from 2022 to 2026. That paid for a Colorado plant that was dropped, early losses of $46M a year, and the end of the old warrants. The plant is gone, partners own the factories, and the loss before stock pay is now near zero. So the base case needs less.')
    m.put(ws, r+3, 1, 'Warrants: 10.47M at $11.50 and $12.50, all ending on 14 September 2027. No case has a price above $11.50 by then, so none is used. If all were used, $121.5M would come in.')
    m.put(ws, r+4, 1, 'Rule for the price: 2027 at the middle between today\'s price and the case\'s own value; later at the case\'s own value that day.'); ws.column_dimensions['A'].width = 58
def similar(m, ws):
    R_ = list(csv.DictReader(open(P/'similar_companies.csv'))); m.title('Similar', 'What became of companies like this one, five years on', 'US$ m. Makers of electrical and aircraft hardware with SEC accounts, sales of $50M to $300M and growth of 40% or more in one year from 2010 to 2020. Rule written before the count: data/spot_check.md part 1.')
    m.head(ws, 4, ['Group', 'Companies', *CASES, *[n+', share' for n in CASES]]); e = 13+len(R_); rng = lambda c: f'${c}$14:${c}${e}'
    for i, (a, f) in enumerate((('Main list, counted by the rule', f'*({rng("J")}="main")'), ('Main list and near misses (sales from $30M to $500M, growth from 25%)', f'*(({rng("J")}="main")+({rng("J")}="near"))'), ('Wide list: all hardware makers, codes 3400 to 3899, no medical', f'*({rng("J")}="broad")'))):
        r = 5+i; m.put(ws, r, 1, a, bold=i == 0); m.put(ws, r, 2, f'=SUM(C{r}:E{r})', 'i')
        for j, n in enumerate(CASES): m.put(ws, r, 3+j, f'=SUMPRODUCT(({rng("I")}="{n}")*1{f})', 'i'); m.put(ws, r, 6+j, f'={L(3+j)}{r}/B{r}', 'p')
    m.put(ws, 8, 1, 'My odds: the main list as it stands, rounded', bold=True); [m.put(ws, 8, 6+j, '='+S(m, n, 'prob'), 'p', bold=True) for j, n in enumerate(CASES)]
    m.put(ws, 9, 1, 'Growth sets the case: sales in year five of 3.8 times or more = bull, 1.5 to 3.8 = base, less = bear. Bankrupt, or gone without accounts = bear. EBITDA below zero moves a company down one case. Taken over early: judged on yearly growth (8% and 31%).')
    m.put(ws, 10, 1, 'Small moves of the rule, wide list: the bull gets 5% to 12%. The table is in data/spot_check.md part 5. The rule was changed once, after the review.')
    m.checks.append(('Similar: the case odds are the counted shares, rounded', '=MAX('+','.join(f"ABS(Similar!{L(6+j)}5-{S(m,n,'prob')})" for j, n in enumerate(CASES))+')<0.0055'))
    m.head(ws, 13, ['Company', 'Start', 'Sales at start', 'Growth then', 'Sales in year 5, or last', 'Times', 'EBITDA margin then', 'How it ended', 'Case', 'List'])
    for i, x in enumerate(R_):
        for c, (v, f) in enumerate(((x['company'], None), (int(x['start']), 'i'), (float(x['sales_start']), 'm'), (float(x['growth_start']), 'p'), (float(x['sales_last']), 'm'), (float(x['times']), 'n2'), (float(x['margin_last']), 'p'), (x['how'], None), (x['case'], None), (x['list'], None))): m.put(ws, 14+i, 1+c, v, f)
    ws.column_dimensions['A'].width = 62; ws.column_dimensions['H'].width = 34
    for c in 'BCDEFGIJ': ws.column_dimensions[c].width = 14
MULT = [('SES AI', .07, 'trouble'), ('Flux Power', .33, 'trouble'), ('CBAK Energy', .55, 'trouble'), ('KULR', .60, 'trouble'), ('Dragonfly Energy', .72, 'trouble'), ('Microvast', .84, 'trouble'), ('EnerSys', 1.40, ''), ('Ultralife', 1.61, ''), ('Energizer', 1.70, ''), ('Red Cat', 1.97, ''), ('American Superconductor', 2.99, 'growth'), ('American Battery Technology', 3.31, ''), ('AeroVironment', 3.47, 'growth'), ('Eos', 3.92, ''), ('Ondas', 7.04, ''), ('Unusual Machines', 8.65, ''), ('Enovix', 11.10, ''), ('Kratos', 3.14, 'growth, defence'), ('Leonardo DRS', 2.59, 'growth, defence')]
def rule_x(m, n, y, fac=1, ind='1'):
    """The project's formula (shared/scripts/fair_multiple.py) as a live cell: what past companies with this growth and these margins sold for, over sales. ind = cell with the industry factor"""
    x = lambda k, i: m.ref(n, k, 'fy', i); g = lambda i: f"MIN(0.6,MAX(-0.2,{x('rev',i)}/{x('rev',i-1)}-1))"; y2 = min(y+1, m.Y-1)
    return f"={fac}*MIN(12,{ind}*MIN(12,1.55*EXP(2.4*({g(y)}+2*{g(y2)})/3+1.5*(MIN(0.7,MAX(0.2,{x('gp',y)}/{x('rev',y)}))-0.2)+1.75*MIN(0.3,MAX(0,{x('ebit',y)}/{x('rev',y)})))))"
def industry(m, ws, r):
    """The industry ratio: every company of the same business that this model named before 26 December 2026, none left out. Returns the cell with the factor"""
    X = list(csv.reader((P/'industry_peers.csv').open()))[1:]; a, b = r+1, r+len(X); c = lambda v, lo, hi: f'MIN({hi},MAX({lo},{v}))'
    m.head(ws, r, ['Industry ratio: all companies of the same business that I had named before', 'EV / sales', 'Growth, last 12 months', 'Growth, forecast', 'Gross margin', 'Operating margin', 'Formula', 'Price over formula'])
    for q, x in enumerate(X, a):
        m.put(ws, q, 1, x[0]); [m.put(ws, q, 2+i, float(v), 'n2' if i == 0 else 'p', BLUE) for i, v in enumerate(x[1:6])]
        m.put(ws, q, 7, f"=MIN(12,1.55*EXP(2.4*({c(f'C{q}',-.2,.6)}+2*{c(f'D{q}',-.2,.6)})/3+1.5*({c(f'E{q}',.2,.7)}-0.2)+1.75*{c(f'F{q}',0,.3)}))", 'n2'); m.put(ws, q, 8, f'={c(f"B{q}",.2,40)}/G{q}', 'n2')
    m.put(ws, b+1, 1, 'Middle ratio'); m.put(ws, b+1, 8, f'=MEDIAN(H{a}:H{b})', 'n2', bold=True); m.put(ws, b+2, 1, 'Factor: the ratio, held to 0.5 to 2, to the power one third'); m.put(ws, b+2, 8, f'={c(f"H{b+1}",.5,2)}^(1/3)', 'n2', bold=True)
    m.put(ws, b+3, 1, 'StockAnalysis, 24 to 26 December 2026, links and dates in data/processed/industry_peers.csv. On the past record a third of such a gap lasted five years. The evidence is thin: seven industry groups, and a gain in accuracy of about 1%.'); return f'$H${b+2}'
def multiples(m, ws):
    m.title('Multiples', 'What a buyer pays in 2031 and 2036', 'Enterprise value / sales of listed battery and drone-parts names, winners and losers, 24 December 2026 (StockAnalysis pages in data/raw/stats and shared/data/raw).')
    m.head(ws, 4, ['Company', 'EV / sales', 'Group'])
    for i, (a, b, g) in enumerate(MULT): m.put(ws, 5+i, 1, a); m.put(ws, 5+i, 2, b, 'n2', BLUE); m.put(ws, 5+i, 3, g)
    ind = industry(m, ws, 48); r = 24; m.head(ws, r, ['EV / sales by the project formula: growth, gross margin, operating margin after stock pay, and the industry ratio below', '2031, formula', '2031, used', '2036, formula', '2036, used', 'My own peers, 2031 (test only)'])
    for i, (n, fac, own) in enumerate((('Bear', .8, '=MEDIAN(B5:B10)'), ('Base', 1, None), ('Bull', 1, None))):
        q = r+1+i; m.put(ws, q, 1, n+(': 0.8 times the middle, because it loses money today on sales over $100M' if i == 0 else ': the middle')); [m.put(ws, q, c, rule_x(m, n, y, fac, ind), 'n2') for c, y in ((2, 5), (4, 10))]; [m.put(ws, q, c, '='+S(m, n, k), 'n2', bold=True) for c, k in ((3, 'exit_s5'), (5, 'exit_s10'))]
        m.put(ws, q, 6, own or f"=MEDIAN(B36:B42)*({m.ref(n,'ebitda_adj','fy',5)}-{m.ref(n,'sbc','fy',5)})/{m.ref(n,'rev','fy',5)}", 'n2')
    m.put(ws, 28, 1, 'Fitted on 1,864 past prices of US companies, 2013 to 2025. It explains about a third of the spread. Half of them sold between 0.73 and 1.40 times the middle, or 0.61 and 1.63 with thin or no profit.'); m.put(ws, 29, 1, 'The last column is what I used until 26 December 2026: 19 times EBITDA after stock pay, and the middle of the six makers in trouble for the bear.')
    m.checks.append(('Multiples: the formula gives the multiples used', '=MAX('+','.join(f'ABS(Multiples!{a}{q}-Multiples!{b}{q})' for q in (25, 26, 27) for a, b in (('B', 'C'), ('D', 'E')))+')<0.011'))
    m.head(ws, 31, ['Same, as a multiple of EBITDA after stock pay (what the pages report)']+[f'{n} {m.fyl[y]}' for y in (5, 10) for n in ('Base', 'Bull')]); x = lambda k, n, y: m.ref(n, k, 'fy', y); C = [(n, y) for y in (5, 10) for n in ('Base', 'Bull')]
    m.put(ws, 32, 1, 'EBITDA after stock pay'); m.put(ws, 33, 1, 'Implied EV / EBITDA'); [(m.put(ws, 32, 2+i, f"={x('ebitda_adj',n,y)}-{x('sbc',n,y)}", 'm'), m.put(ws, 33, 2+i, f"={S(m,n,'exit_s5' if y==5 else 'exit_s10')}*{x('rev',n,y)}/{L(2+i)}32", 'x')) for i, (n, y) in enumerate(C)]
    m.head(ws, 35, ['EV / EBITDA after stock pay, profitable names', 'Multiple'])
    for i, (a, b) in enumerate((('EnerSys', 8.3), ('Energizer', 10.2), ('Ultralife', 18.8), ('Leonardo DRS', 19.2), ('AeroVironment', 31.4), ('American Superconductor', 40.8), ('Kratos', 57.5))): m.put(ws, 36+i, 1, a); m.put(ws, 36+i, 2, b, 'x', BLUE)
    m.put(ws, 43, 1, 'Middle'); m.put(ws, 43, 2, '=MEDIAN(B36:B42)', 'x', bold=True); m.put(ws, 44, 1, 'Cross-check in sales: the middle of all 17 battery and drone-parts names'); m.put(ws, 44, 2, '=MEDIAN(B5:B21)', 'n2'); m.put(ws, 45, 1, 'Cross-check in sales: the middle of AeroVironment, Kratos, Leonardo DRS and American Superconductor'); m.put(ws, 45, 2, '=MEDIAN(B15,B17,B22,B23)', 'n2'); ws.column_dimensions['A'].width = 72
def deals(m, ws):
    m.title('Sale', 'If the company is sold at the end of 2028', 'EnerSys pays $320M for Ultralife, 1.7 times its 2025 sales of $191M. Two of the 14 similar companies were bought within five years, and 34 of 157 on the wide list.')
    m.head(ws, 4, ['', *CASES])
    for r, lab, f, fm in ((5, 'Chance I give it', lambda n: S(m, n, 'w_cust'), 'p'), (6, 'Lowest price / sales of 2028', lambda n: S(m, n, 'sale_s'), 'x'), (7, 'Price a share then: that with cash, or the share price of the case if higher', lambda n: f"MAX(({S(m,n,'sale_s')}*{m.ref(n,'rev','fy',2)}+{m.ref(n,'cash','fy',2)}+{S(m,n,'other_claims')}-{S(m,n,'sale_cost')})/{m.ref(n,'sh','fy',2)},{m.ref(n,'px','fy',2)})", 'px'), (8, 'Worth today', lambda n: m.val(n, 'cust'), 'px'), (9, 'Case value without a sale', lambda n: f"({S(m,n,'w_dcf')}*{m.val(n,'dcf')}+{S(m,n,'w_exit')}*{m.val(n,'pvexit')})/({S(m,n,'w_dcf')}+{S(m,n,'w_exit')})", 'px')): m.put(ws, r, 1, lab); [m.put(ws, r, 2+j, '='+f(n), fm) for j, n in enumerate(CASES)]
    m.put(ws, 11, 1, 'The Pentagon grant needs government consent for a foreign buyer. The board is staggered. No board sells below the market, so the buyer pays at least the share price of the case.'); ws.column_dimensions['A'].width = 40
def sale(m, si):
    c = L(m.col['fy', 2]); x = lambda k: f'{c}{m.pos[k]}'; s = lambda k: f'$D${m.sr[k]}'
    return f"=MAX(({s('sale_s')}*{x('rev')}+{x('cash')}-{x('debt')}+{s('other_claims')}-{s('sale_cost')})/{x('sh')},{x('px')},0.01)/(1+{s('wacc')})^(({c}$5-{m.G['valdate']})/365)"
def whatif(m, ws):
    m.title('WhatIf', 'One change at a time, whole model rerun', 'US$ a share. Written by sensitivity.py, which reruns every formula, solves the share price path again and lets the sales multiple follow the new growth and margins, unless the line says it is held.')
    p = P/'reruns.json'; m.head(ws, 4, ['Change', *CASES, 'Weighted', 'Start buying, bottom', 'Start buying, top', 'Signal at today\'s price'])
    if p.exists():
        for i, x in enumerate(json.loads(p.read_text())['rows']): m.put(ws, 5+i, 1, x['label'], bold=i == 0); [m.put(ws, 5+i, 2+j, z, 'px') for j, z in enumerate(x['cases']+[x['weighted'], *x['start']])]; m.put(ws, 5+i, 8, x['signal'])
    ws.column_dimensions['A'].width = 92
    for c in 'BCDEFGH': ws.column_dimensions[c].width = 15

# ---------------------------------------------------------------- share price path, set by path.py so that it agrees with the values it produces
PXI = json.loads((P/'px_path.json').read_text()) if (P/'px_path.json').exists() else {'Bear': [1]+[.1]*10, 'Base': [1]+[.4]*10, 'Bull': [1]+[1.2]*10}
OD = dict(zip(CASES, (.64, .29, .07)))

XM = json.loads((P/'exit.json').read_text()); RS = json.loads((P/'raise.json').read_text())      # sales multiples by the formula, and the yearly share sales. Both set by path.py

def config():
    H, src = history(); q = H['Q']['2026-09-30']; date, price = market.close('AMPX'); est = {int(r['year']): r for r in csv.DictReader(l for l in open(P.parent/'raw/fmp_estimates.csv') if not l.startswith('#'))}
    B = lambda be, ba, bu: {'Bear': be, 'Base': ba, 'Bull': bu}; ser = []; fl = lambda *a: list(a)+[a[-1]]*(11-len(a)); y0 = lambda *a: [0]+fl(*a)[:10]
    def s(k, lab, u, f, v, why, source=JUDG, *seed): ser.append((k, lab, u, f, v, why, source, *seed))
    z4 = lambda a, b, c: B(*[[x]+[0]*10 for x in (a, b, c)])
    # ---- Q4 2026 sales by region, then volume growth
    s('q4_na', 'North America: sales in Q4 2026', '$m', 'm', z4(12, 13, 13.6), 'Q3 was 12.2, after 5.6 in Q2', Q3); s('q4_eu', 'Rest of Europe, Middle East, Africa: sales in Q4 2026', '$m', 'm', z4(15.5, 17.1, 17.7), 'Q3 was 14.6. The $24M order ships from Q2 2026 to Q1 2027', REL)
    s('q4_ua', 'Ukraine-based customers: sales in Q4 2026', '$m', 'm', z4(8, 8.5, 9.3), 'Q3 was 8.7, after 10.4 and 10.0', Q3); s('q4_ap', 'Asia Pacific: sales in Q4 2026', '$m', 'm', z4(4.5, 5, 5), 'Q3 was 3.7, after 5.1 and 6.0. With this the base case gives 43.6 in Q4, just above the guide of 43.3', Q3)
    s('g_na', 'North America: growth in MWh', '%', 'p', B(y0(.40, .05, .10, .12, .10, .09), y0(.90, .60, .45, .33, .25, .19, .15, .13, .11, .10), y0(1.25, 1.05, .62, .44, .32, .21, .17, .14, .12, .10)),
      ['New US programmes pick SES AI, Enovix or Molicel. The grant line stays half empty', 'Sales here more than doubled in Q3. The finance chief hopes to double the US in 2027. Rules shut Chinese cells out of new programmes from 2028. The US line fills by about 2030, not 2028', 'The grant line fills in 2028 and 2029 as planned, and clean cells stay scarce'], CALL)
    s('g_eu', 'Rest of Europe, Middle East, Africa: growth in MWh, if the war goes on', '%', 'p', B(y0(.25, .02, .06, .10, .10, .09), y0(.48, .38, .30, .25, .21, .17, .14, .12, .10, .09), y0(.68, .60, .48, .38, .30, .21, .17, .14, .12, .10)),
      ['European makers buy Chinese and Taiwanese cells, which no European rule forbids', 'Sales here were 8.9 to 14.6 a quarter in 2026, against 1.7 to 9.2 in 2025. Drone makers rearm Europe', 'Amprius becomes the usual cell of European scouting drones'], Q3)
    s('g_ua', 'Ukraine-based customers: growth in MWh, if the war goes on', '%', 'p', B(y0(0), y0(.05, .03), y0(.10, .08, .06, .05, .05, .04)), 'Sales here rose from 6.4 in 2024 to 33.0 in 2025, and were flat to down in 2026. Taiwan sells Ukraine 5M to 7M drone cells a month', K10)
    s('g_ap', 'Asia Pacific: growth in MWh', '%', 'p', B(y0(-.10, .02, .06, .08), y0(.20, .20, .16, .13, .11, .10, .09, .08, .07, .06), y0(.45, .42, .35, .28, .22, .16, .14, .12, .11, .10)), ['The Chinese light-vehicle order ends and is not repeated', 'A $21M order for light vehicles runs through 2026. A short seller doubts it', 'Light vehicles repeat'], CALL)
    # ---- price
    s('ord_p', 'Ordinary cell, sold in small lots for drones', '$/kWh', 'n0', [round(150*.98**i, 1) for i in range(11)], 'An ordinary North American pack is $145 and the world average $117. A little more for small lots. Falls 2% a year', BNEF)
    s('ero', 'Share of the silicon premium lost in the year', '%', 'p', B(y0(.08, .15, .14, .13, .12, .10, .09, .08, .07, .06), y0(.05, .08, .08, .08, .07, .06, .06, .05, .05, .05), y0(.02, .05, .05, .05, .04, .04, .04, .03)),
      ['SES AI already lists a cell with the same energy. It triples and Enovix doubles its line by mid-2027, and Molicel presses in round cells', 'Prices of flat cells rose in 2026 but round cells are "challenging". The base average passes the company\'s own long-run floor of $350 in 2033', 'The 500 Wh/kg cell keeps Amprius a step ahead'], SES)
    peb = [.02, .20, .33, .43, .50, .56, .61, .65, .68, .70]; peu = [.01, .12, .20, .28, .35, .40, .44, .48, .51, .54]
    s('pc', 'Chance that a lasting ceasefire holds before the year starts', '%', '0.0%', B([0]+[round((p-OD['Base']*b-OD['Bull']*u)/OD['Bear'], 3) for p, b, u in zip(PEACE, peb, peu)], [0]+peb, [0]+peu), ['Peace comes sooner', 'Weighted over the cases this gives 3%, 30%, 45%, 55%, 62% and 78% in the end. See the Peace tab', 'The war drags on'], POLY)
    # ---- cost
    s('eff', 'Cell cost level apart from price (1.00 = September 2026)', 'x', 'n2', B([1.03, 1.05, 1.04, 1.03, 1.02, 1.01, .99, .97, .96, .95, .94], [.99, 1.02, 1.01, 1, .99, .98, .97, .96, .95, .94, .93], [.94, .99, 1, 1, .99, .98, .98, .97, .97, .97, .96]),
      ['China ends its export tax refund in January 2027, and export licences slow supply', '3% more in 2027 as China ends its export tax refund, on the part made there. Then larger runs help by about 1% a year', 'The company needs a 35% margin in Q4 2026 for its guide. The bull comes close, partly on a mix that does not last'], BNEF)
    s('na_f', 'Rule-clean cells for North America: cost against the average cell', 'x', 'n2', [1, 1.04, 1.08, 1.11]+[1.12]*7, 'A cost gap, not a price gap: the same cell costs $101 per kWh to make in China, $109 in Korea (8% more) and $118 in the US (17% more). Half Korean and half American supply gives 12%. No price rise is added for it', STAN)
    s('fr', 'Freight, share of sales', '%', '0.0%', B([.11, .10, .09, .09, .09, .092, .093, .094, .095, .095, .095], [.105, .085, .07, .072, .074, .076, .078, .079, .08, .08, .08], [.095, .075, .055, .052, .054, .055, .057, .058, .059, .06, .06]), '11% in Q3 2026. The company says ships instead of planes could save about 5 points, mostly in 2027. After that the share creeps up, because freight is paid by weight and the price per kWh falls', CALL)
    s('fix_c', 'Fixed cost: Fremont line, quality team, overhead (cash)', '$m', 'm', B(fl(1.3, 5, 4, 3, 2.5), [1.2, 5, 5.5, 6, 6.5, 7, 7.3, 7.6, 7.9, 8.2, 8.5], [1.2, 5.5, 7, 9, 11, 13, 14.5, 16, 17.5, 19, 20.5]), 'About 2% of sales in Q3 after the old cell was dropped. The 10 MWh Fremont line opened on 16 December 2026')
    s('opx', 'Research, selling and administration (cash, before stock pay and depreciation)', '$m', 'm', B([13.4, 52, 41, 30, 24, 20, 19.5, 19.5, 20, 20.5, 21], [13.2, 55, 59, 62, 65, 68, 71, 74, 77, 80, 83], [13.4, 57, 71, 87, 105, 124, 140, 154, 168, 181, 193]),
      ['Sales miss in 2028, and the board cuts by a fifth, a quarter and a fifth to stop the bleeding', 'Q3 2026: 15.2 less 2.4 of stock pay and about 0.2 of depreciation = 12.6. It has grown about $1M a quarter. Q4 at 13.2, then growth slows to 5% a year. 18% of sales in 2031; EnerSys spends about 17% with less research', 'Success costs money: opex more than doubles to 2031 and settles at 13% to 14% of sales'], REL)
    # ---- engine lines
    s('capex_core_d', 'Capital spending', '$m', 'm', B([1.9, 5, 3, 2, 2, 2, 2, 2, 2, 2, 2], [1.9, 8, 8, 9, 10, 11, 12, 12.5, 13, 13.5, 14], [1.9, 9, 13, 17, 21, 26, 29, 32, 35, 38, 40]), 'Guide for 2026: under 10, and 8.0 was spent by September. Partners own the factories. About 3% of sales, for test gear, tools at partners and Fremont', REL)
    s('dep_core_r', 'Depreciation, share of plant', '%', 'p', fl(.18), 'About 0.75 a quarter on plant of 16', Q3); s('amort_d', 'Amortization of bought intangibles', '$m', 'm', fl(0), 'None', Q3)
    s('sbc_pct', 'Stock pay', '%', 'p', B(fl(.063, .06, .055, .05, .045, .04), fl(.057, .055, .05, .045, .04, .035, .032, .03), fl(.055, .048, .042, .036, .032, .028, .026, .025)), '2.5 in Q3 2026, or 6.3% of sales; 9.0 in the last 12 months. The 4.3M unvested awards are counted here and not in the shares', REL)
    s('cash_yield', 'Interest earned on cash', '%', 'p', fl(.035), 'Q3 2026: interest was most of the 1.2 of other income less a 0.5 grant, on about 65', Q3)
    s('ar_pct', 'Receivables', '%', 'p', B([.35, .305, .28, .285, .29, .295]+[.295]*5, [.35, .33, .32, .315, .31, .31, .305, .305, .30, .30, .30], [.35, .35, .345, .335, .325, .32, .31, .31, .305, .305, .305]), 'Held at about 108 days of current sales: 112, 109 and 107 days in the last three quarters, and 84 to 93 before. The share of the year\'s sales falls only because growth slows', Q3)
    s('inv_pct', 'Inventory', '%', 'p', B(fl(.13, .15, .15, .14), fl(.125, .13, .135), fl(.125, .13, .13)), '12.5% now. Ships instead of planes mean more stock at sea', Q3); s('oca_pct', 'Advances to makers and other current assets', '%', 'p', B(fl(.15, .13, .12, .10, .09), fl(.145, .12, .10, .09, .08, .07), fl(.145, .12, .10, .09, .08, .07)), '15% now. The company paid makers $14M in advance to hold supply', CALL)
    s('ap_pct', 'Payables and accrued', '%', 'p', B(fl(.22, .20, .19, .18), fl(.23, .21, .20, .19), fl(.23, .21, .20, .19)), '23% now, swollen by growth', Q3); s('cl_pct', 'Customer advances', '%', 'p', fl(.001), 'Close to none', Q3); s('ocl_pct', 'Other current liabilities', '%', 'p', fl(.031, .03), '3.1% now', Q3)
    s('eq_raise', 'Planned share sale', '$m', 'm', B(*[[a+b for a, b in zip([0, 50]+[0]*9, RS[n])] for n in CASES]), '2027: the company used up a $100M programme in 2025 and filed a new open shelf in October 2026. The same in every case, because the board does not know yet which case it is in. 2028 to 2031, base and bull: equal numbers of shares at the price of the case, so that the count grows 1.3 and 1.2 times in five years, as at past companies. Its own count grew 1.74 times in four years. The money stays as cash. Set by path.py', SHELF)
    s('px_index', 'Share price path used when shares are sold (multiple of today)', 'x', 'n2', PXI, 'In 2027 the middle between today\'s price and the case\'s own value; after that the case\'s own value that day. Set by path.py')
    c = lambda k, lab, u, f, v, why, so=JUDG: (k, lab, u, f, v, why if isinstance(why, str) else '. '.join(f'{n}: {w}' for n, w in zip(CASES, why)), so); AF = 'data/raw/stats, StockAnalysis, 2026-12-25'
    scal = [c('prob', 'Probability', '%', 'p', [OD[n] for n in CASES], 'Counted, nothing added. 14 makers of electrical and aircraft hardware this size and growing this fast, 2010 to 2020: 9 ended nearest my bear, 4 nearest my base, 1 nearest my bull. A wide list of 157 gives 66%, 26% and 8%. See the Similar tab', 'data.sec.gov, company facts, 25 December 2026'),
        c('wacc', 'Discount rate', '%', 'p', .12, '10-year Treasury 5.0% plus 7 points: still losing money, one product, supply from China. No debt and no doubt from the auditor, so a point below AIRO'), c('tg', 'Terminal growth', '%', 'p', .03, 'About inflation plus a little'),
        c('tm', 'Operating margin after year 10', '%', 'p', [.02, .10, .15], ['A survivor in other hands', 'The last year of the case, and the middle between Ultralife (6%) and EnerSys (14%)', 'About the level of the last year of the case'], AF), c('ronic', 'Return on new capital after year 10', '%', 'p', [.12, .15, .20], 'Little plant, but a third of each new sale is tied up in unpaid bills and stock'),
        c('tax_rate', 'Tax rate', '%', 'p', .24, '21% federal plus state'), c('nol0', 'Tax losses at 30 September 2026', '$m', 'm0', 145, '131.0 federal at the end of 2025 plus about 14 lost in 2026. Limits after ownership changes may apply and would cost a little', K10),
        c('dep_cogs', 'Share of depreciation in cost of sales', '%', 'p', .6, 'Not disclosed'), c('am_cogs', 'Share of amortization in cost of sales', '%', 'p', 0, 'None'), c('dep_rnd', 'Share of depreciation in research', '%', 'p', .2, 'Not disclosed'), c('sbc_cogs', 'Share of stock pay in cost of sales', '%', 'p', .04, 'Small team in Fremont'), c('sbc_rnd', 'Share of stock pay in research', '%', 'p', .28, 'Close to the split of the last year'),
        c('min_cash', 'Minimum cash', '$m', 'm', [10, 25, 40], 'Working capital swings by $10M to $20M a quarter. A larger company needs more. In the bear the company is small and frugal'), c('other_claims', 'Grant cash still to come, after 30 September 2026', '$m', 'm', 13, 'Defense Innovation Unit contract of 18.1. About 2.4 was booked by September and 2.7 is held in advance, less 0.5 still owed. The work it pays for is in my costs. The 74.8 industrial-base grant is left out: 22.3 is committed, but it passes through to the Korean partner for tools, and 52.5 has no budget yet', OTA),
        c('exit_metric', 'Exit method (2 = sales)', '#', 'i', 2, 'The sales multiple follows from the growth and margins of the case. See the Multiples tab'), c('exit_eb5', 'EV / EBITDA in year 5 (not used)', 'x', 'n1', 12, 'Not used'), c('exit_s5', 'EV / sales in 2031', 'x', 'n2', XM['five'], ['The project formula at this case\'s growth and margins, times 0.8 for a bear', 'The project formula: what 336 past companies with this growth, gross margin and operating margin sold for (1,864 prices), times 0.79 because battery makers sell at half of it today. My own peers would give 1.77', 'Same. My own peers would give 3.17'], 'shared/scripts/fair_multiple.py ; screen/frontier/multiples.md, section 8'),
        c('exit_eb10', 'EV / EBITDA in year 10 (not used)', 'x', 'n1', 10, 'Not used'), c('exit_s10', 'EV / sales in 2036', 'x', 'n2', XM['ten'], 'Same formula and industry factor, with that year\'s growth and margins. EnerSys trades at 1.4x', 'shared/scripts/fair_multiple.py'), c('div_ps', 'Dividend per share', '$', 'px', 0, 'None'),
        c('w_dcf', 'Weight: cash flows', '%', 'p', [.39, .425, .475], 'Half of what is left after the odds of a sale'), c('w_exit', 'Weight: exit in 2031', '%', 'p', [.39, .425, .475], 'Same'), c('w_cust', 'Weight: company sold at the end of 2028', '%', 'p', [.22, .15, .05], ['34 of 157 similar companies on the wide list were bought within five years', '2 of 14 on the main list were bought', 'A company that delivers is dear to buy'], ENS),
        c('sale_s', 'Price of the whole company / sales of 2028', 'x', 'n2', [.8, 1.7, 3.5], ['Where Microvast trades', 'EnerSys pays 1.7 times for Ultralife', 'Where AeroVironment trades. In each case the buyer pays the share price of the case at that date if that is higher'], ENS), c('sale_cost', 'Cost of a sale', '$m', 'm', [4, 8, 20], 'Bankers, lawyers, leaving pay'),
        c('p0_na', 'Starting price: North America', '$/kWh', 'n0', 600, 'The US line is planned at about $700. Many US buyers take packs or flat cells', CALL), c('p0_eu', 'Starting price: rest of Europe', '$/kWh', 'n0', 520, 'Between the $350 floor and pack prices of $600 and up', CALL), c('p0_ua', 'Starting price: Ukraine', '$/kWh', 'n0', 480, 'More round cells', CALL), c('p0_ap', 'Starting price: Asia Pacific', '$/kWh', 'n0', 380, 'Mostly light vehicles', CALL),
        c('c0', 'Cell cost at the start', '$/kWh', 'n0', 294, 'Q3 gross margin of 27%, less 11 points of freight and 2 of fixed cost, leaves 60% of an average price of about $490', REL), c('pas', 'Share of a price cut that makers and material suppliers absorb', '%', 'p', .77, 'Contract makers live on the volume, but earn thin margins themselves (CATL 22.7%). Amprius bears the rest. The same in every case: nothing shows that a larger Amprius gets better terms'),
        c('ku', 'Sales to Ukraine kept after a ceasefire', '%', 'p', [.25, .35, .45], 'AeroVironment lost 45% of its Ukraine sales in one year with no ceasefire', AVAV), c('ec', 'Other European sales lost after a ceasefire', '%', 'p', [.20, .20, .12], 'My guess: two fifths of these cells fly in Ukraine, and half of that goes. The company does not disclose it'), c('pp', 'Fall in the price of every cell after a ceasefire', '%', 'p', 0, 'Zero. Rivals with spare lines are already in the yearly loss of the premium, and I could not show that a ceasefire adds to it')]
    ph = [('ph_'+k, f'Share of the year\'s sales: {lab}', '%', 'p', [1, .225, .24, .26, .275, .225, .24, .26, .275], 'Rises through the year with growth. 2026 rose from 28.5 to about 43.6') + (REL,) for k, lab in REG]
    R_ = lambda k, lab, d, u='$m', f='m', **kw: Row(k, lab, u, f, d=d, agg=None, **kw); rows = ['Volume if the war goes on (MWh)']
    for k, lab in REG: rows.append(R_('w_'+k, lab, '={w_%s<}*(1+{g_%s})' % (k, k), 'MWh', 'n0', d0='=({g.ytd_%s}+{q4_%s})/{s.p0_%s}*1000' % (k, k, k)))
    rows.append('Price if the war goes on ($ per kWh)')
    for k, lab in REG: rows += [R_('pr_'+k, f'Premium: {lab}', '={pr_%s<}*(1-{ero})' % k, '$/kWh', 'n0', d0='={s.p0_%s}-{ord_p}' % k), R_('pw_'+k, f'Price: {lab}', '={ord_p}+{pr_%s}' % k, '$/kWh', 'n0')]
    rows.append('After the odds of a ceasefire')
    for k, lab in REG:
        keep = '(1-{pc}*(1-{s.ku}))' if k == 'ua' else '(1-{pc}*{s.ec})' if k == 'eu' else '1'
        rows += [R_('v_'+k, f'Volume: {lab}', '={w_%s}*%s' % (k, keep), 'MWh', 'n0'), R_(f'rev_{k}_d', f'Sales: {lab}', '={v_%s}*{pw_%s}*(1-{pc}*{s.pp})/1000' % (k, k), ab='seg_'+k, d0='={q4_%s}' % k)]
    rows += [R_('vol', 'Volume, all regions (full year 2026)', '='+'+'.join('{v_%s}' % k for k, _ in REG), 'MWh', 'n0'), R_('full', 'Sales of the full year', '='+'+'.join('{rev_%s_d}' % k for k, _ in REG), d0='='+'+'.join('{g.ytd_%s}+{q4_%s}' % (k, k) for k, _ in REG)), R_('avgp', 'Average price', '={full}/{vol}*1000', '$/kWh', 'n0'),
        'Cost', R_('pidx', 'Price level, same mix as 2026 (2026 = 1)', '=('+'+'.join('{g.ytd_%s}*{pw_%s}/{s.p0_%s}' % (k, k, k) for k, _ in REG)+')/('+'+'.join('{g.ytd_%s}' % k for k, _ in REG)+')*(1-{pc}*{s.pp})', 'x', 'n2'), R_('ccost', 'Cell cost, average cell', '={s.c0}*{pidx}^{s.pas}*{eff}', '$/kWh', 'n0'),
        R_('cg_cell', 'Cell cost, share of sales', '=({vol}+{v_na}*({na_f}-1))*{ccost}/1000/{full}', '%', 'p'), R_('cg_all', 'Cells and freight, share of sales', '={cg_cell}+{fr}', '%', 'p'),
        R_('sum_d', 'Sales in the period', '='+'+'.join('{rev_%s_d}' % k for k, _ in REG)), R_('gm', 'Cash gross margin', '=1-{cg_all}-{fix_c}/{sum_d}', '%', 'p'), R_('cg_var', 'Cells and freight', '={cg_all}*{sum_d}'), R_('rd_d', 'Research', '=0.42*{opx}'), R_('sg_d', 'Selling and administration', '=0.58*{opx}')]
    costs = [(f'c_{k}', f'Cells and freight: {lab}', 'cogs', k, 'cg_all', None) for k, lab in REG]+[('fixc', 'Fixed cost of sales', 'cogs', None, None, 'fix_c'), ('rd', 'Research and development', 'rnd', None, None, 'rd_d'), ('sg', 'Selling and administration', 'sga', None, None, 'sg_d')]
    e = lambda y, k='rev_avg': float(est[y][k]); FM = 'FMP estimates, retrieved 2026-12-25'
    st = lambda t, n: (lambda d: (n, t, d['ev'], d['rev'], d['gp'], d['ebitda'], None, AF))(market.stats(t, Path(__file__).parent/f'data/raw/stats/stats_{t}.html'))
    peers = [st(*x) for x in (('ENS', 'EnerSys'), ('ULBI', 'Ultralife (being bought)'), ('ENVX', 'Enovix'), ('SES', 'SES AI'), ('MVST', 'Microvast'), ('CBAT', 'CBAK Energy'), ('ENR', 'Energizer'), ('FLUX', 'Flux Power'), ('DFLI', 'Dragonfly Energy'), ('KULR', 'KULR'), ('EOSE', 'Eos'), ('AMSC', 'American Superconductor'), ('UMAC', 'Unusual Machines'), ('RCAT', 'Red Cat'), ('ONDS', 'Ondas'), ('AVAV', 'AeroVironment'))]
    q4 = sorted(H['Q'])[-4:]; LTM = lambda f: round(sum(f(H['Q'][x]) for x in q4), 1)
    return dict(ticker='AMPX', name='Amprius Technologies', cur='USD', gaap='US GAAP', ppy=4, stub=1, last_actual='2026-09-30', price=round(price, 2), price_date=date, price_src='StockAnalysis daily history, shared/data/raw/px_AMPX.json', fy_label=lambda d: f'FY{d:%y}',
        segments=REG, hist=H, sources=src, ppe_classes=[('core', 'Plant and equipment', 'declining')], debt=[('non', 'Debt (none)')],
        globals=[('open_ppe_core', 'Opening plant and equipment', '$m', q['ppe'], 'm', 'Balance sheet 30 Sep 2026', Q3), ('open_debt_non', 'Opening debt', '$m', 0, 'm', 'None', Q3)]+[(f'ytd_{k}', f'Sales in nine months of 2026: {lab}', '$m', round(sum(H['Q'][x][f'seg_{k}'] for x in q4[1:]), 3), 'm', 'Quarterly reports', Q3) for k, lab in REG],
        scalars=scal, series=ser, qinputs=ph, driver_rows=rows, costs=costs,
        shares=dict(basic=[('Common shares, 6 Nov 2026', 146.643613, '2026-11-06', Q3)], options=[('Options', 6.499889, 2.4, Q3), ('Public and private warrants, to 14 Sep 2027', 9.470959, 11.5, Q3), ('PIPE warrants, to 14 Sep 2027', 1.0036, 12.5, Q3)], converts=[], notes=['4.35M unvested share awards are left out here, because their cost is in future stock pay. Adding them would cut each value by about 3%.', 'Options count only above their $2.40 average price, warrants only above $11.50 and $12.50.']),
        case_story={'Bear': 'Rivals match the cell and the price premium halves by 2030. A ceasefire cuts war orders. US programmes choose SES AI, Enovix or Molicel, and the grant line stays half empty. Sales peak at about $154M in 2027 and fall to about $105M. The board cuts costs by more than half, sells shares at low prices, or finds a buyer who pays less than a year of sales.',
            'Base': 'Amprius holds its share of a market that grows fast while prices slide. North America becomes the largest region, Ukraine fades. Sea freight lifts the margin to 30%, the level of EnerSys. Sales reach about $390M in 2031 with an EBITDA margin of 12%.',
            'Bull': 'The company delivers its plan about a year late. The US line fills in 2028 and 2029, clean cells stay scarce, and the new 500 Wh/kg cell keeps prices up. Sales reach about $830M in 2031, the $800M capacity planned for 2030 a year late, at a gross margin just above EnerSys.'},
        val_note='Cash flows and a 2031 exit carry equal weight, after the odds that the company is sold at the end of 2028.', verdict='Avoid', custom_note='Company sold at the end of 2028 at a multiple of that year\'s sales, plus cash, less costs, discounted to today', custom_value=sale,
        extra_tabs={'Orders': orders, 'VolumePrice': volume, 'Peace': peace, 'MarketShare': marketshare, 'Rules': rules, 'Margin': margin, 'Funding': funding, 'Sale': deals, 'Similar': similar, 'Multiples': multiples, 'WhatIf': whatif}, inputs_note='The FY26 column covers only the fourth quarter.',
        comps_note='Battery makers and drone-parts makers, winners and losers. EBITDA is after stock pay.',
        frontier=dict(title='the battery of everything that flies', story='Drones that stay up twice as long, electric aircraft and walking robots all need the lightest battery there is, and Amprius supplies a tenth of it.', rev=3500, rev_why='A tenth of the $35B that a firm hired by the company sees in five markets in 2035 (Q1 2026 call). Not checked by anyone independent. 24 times 2026 sales', margin=.15, margin_why='Judgment. About the same as the bull after stock pay. EnerSys earns 14%', mult=14, mult_why='Judgment: about 18 times after-tax profit', shares=230, shares_why='The bull case, plus about 40M shares sold to carry $900M of unpaid bills and stock', my_odds=0, my_odds_why='None of the 14 similar companies grew 24 times in ten years. On the wide list one of 121 did, Tesla. Robots bring "no meaningful revenue" today, and Archer uses a rival\'s cells. So it stays out of the value'),
        reverse=dict(m0=round((LTM(lambda o: o['ebit_rep']) + 22.5)/LTM(lambda o: o['rev']), 3), m0_why='Last 12 months: operating loss without the 22.5 Colorado charge', s2c=2.6, s2c_why='Working capital of about 28% of sales plus plant of about 10%', margins=[.05, .08, .11, .14, .17], verdict=['Is the growth the price needs plausible? At an 11% operating margin in year ten, above every listed battery maker but EnerSys and Energizer, sales must grow about 47% a year for ten years. That is about 47 times today, or $6B. At 14%, my bull margin, it is about 41% a year, to about $3.9B.',
            'My base case grows about 15% a year from the last twelve months and ends near a 10% margin. My bull grows about 27% a year and ends near 15%. Neither gets there on cash flows alone.',
            'Has anyone done it? Of 121 hardware makers on my wide list with ten later years, one grew more than 24 times: Tesla. None of the 14 on the main list came near.',
            'The company did grow 14-fold from 2023 to today, from $9M. The next steps are from a base of $127M, in a market the company itself puts at $445M.']),
        peers=peers, comp_gp=LTM(lambda o: o['rev']-o['cogs']), comp_ebitda=round(LTM(lambda o: o['ebit_rep']+o['da'])+22.5, 1), comp_src='Last four quarters, Hist_Q, without the 22.5 Colorado charge. EBITDA after stock pay',
        guidance=[('Revenue', 'Q4 FY26', 43.3, 43.3, None, '{rev@fq0}', 'm', 'Guide of at least 145 for the year, less nine months. No reason to miss a floor set in November', REL), ('Revenue', 'FY26', 145, 145, e(2026), '{rev@fy0}', 'm', 'Same', REL),
            ('Gross margin, cash', 'Q4 FY26', .35, .35, None, '{gm@fy0}', 'p', 'The guide of 28% for the year needs about 35% in Q4. Q3 was 27%. I do not believe the jump', REL), ('EBITDA before stock pay, without grants', 'FY26', -5.3, -5.3, None, '{ebitda_adj@fy0}', 'm', 'The guide of 2.5 or more holds 8.0 of grants. Mine leaves them out of profit and misses on margin', REL)]
            +[('Revenue', f'FY{y-2000}', None, None, e(y), '{rev@fy%d}' % (y-2026), 'm', w, FM) for y, w in ((2027, 'New orders of the last four quarters were 0.94 of sales. I let volume grow 40% and price slip'), (2028, 'Brokers have sales up two thirds in one year. That needs the US line to fill on time, and orders to more than double'), (2029, 'Same'), (2030, 'Brokers are near the company\'s $800M capacity plan. My bull is there, my base is half'))]
            +[('EBITDA before stock pay', f'FY{y-2000}', None, None, e(y, 'ebitda_avg'), '{ebitda_adj@fy%d}' % (y-2026), 'm', w, FM) for y, w in ((2027, 'Lower sales, flat margin'), (2028, 'Same'), (2030, 'Brokers have a 24% margin, above every listed battery maker. EnerSys has 17%'))],
        unit_econ=[('MWh sold', 'n0', '{vol}'), ('Average price ($ per kWh)', 'n0', '{avgp}'), ('Average cell cost ($ per kWh)', 'n0', '{ccost}'), ('Cells, share of sales', 'p', '{cg_cell}'), ('Freight, share of sales', 'p', '{fr}'), ('Cash gross margin', 'p', '{gm}')],
        hist_kpis=[('k_gm', 'Gross margin', 'p'), ('k_rpo', 'Orders in hand', 'm')],
        summary_notes=['Government grants are in no margin. Cash still due under one signed contract counts once, as 13.', 'Quarterly accounts are not audited.'])
