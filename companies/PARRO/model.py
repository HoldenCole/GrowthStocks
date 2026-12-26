"""Parrot SA (Euronext Paris: PARRO) model configuration. Money in EUR millions, IFRS, half-year accounts. Last balance sheet 30 June 2026.
Drone sales = units x price in three regions; units = new tenders + follow-on orders. Pix4D and the autopilot apart. Research is a mostly fixed bill.
Sources: data/research.md, data/processed/accounts.csv, segments.csv, facts.csv, inputs_log.md. Rule-set inputs (price path, sale multiples) come from path.py."""
import csv, json, sys
from collections import defaultdict
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'shared/scripts'))
from modelkit import Row, CASES, L
import market
P = Path(__file__).parent/'data/processed'; BLUE_ = '0000FF'; JUDG = 'Judgment, data/processed/inputs_log.md'
U = 'https://www.parrot.com/assets/s3fs-public/media-public/'
H26, UP, Q3, U25, DECK, FY25 = U+'2026/PARROT_RF_S1-2026_20260731.pdf', U+'2026/PARROT_CP_Relevement-CA_20261210_EN_DEF.pdf', U+'2026/PARROT_CP_T3-2026_20261028_EN_DEF.pdf', U+'2026/PARROT_URD_2025.pdf', U+'2026/Parrot_Euronext-Tech-Leaders_Presentation_EN.pdf', U+'2026/PARROT_CP_FY-2025_20250327_EN_DEF.pdf'
FR = 'https://public-inspection.federalregister.gov/2026-16979.pdf'; FCC = 'https://docs.fcc.gov/public/attachments/DA-26-761A1.txt'; EASY = 'https://www.easybourse.com/action-consensus/parrot/FR0004038263-25'; PWC = 'https://taxsummaries.pwc.com/france/corporate/deductions'; PWT = 'https://taxsummaries.pwc.com/france/corporate/taxes-on-corporate-income'
SH = 'https://www.parrot.com/en/corporate/number-shares-and-voting-rights'; DGA = 'https://www.marchesonline.com/appels-offres/avis/fourniture-de-nano-micro-et-mini-drones-ainsi-que-la/ao-9580612-1'; BR = 'data/processed/base_rates_after_jump.csv'; SA = 'https://stockanalysis.com/'
SOLVED = json.loads((P/'solved.json').read_text()) if (P/'solved.json').exists() else {'px': {n: [1]*11 for n in CASES}, 's5': [2, 3.2, 4.8], 's10': [2, 3, 4.2]}
BEAR_K, MULT_F = SOLVED.get('bear_k', 1.), round(SOLVED['s10'][2]/.20, 1)     # bear new orders from 2028, raised by one factor (path.py); big idea at the bull's own multiple of sales
lift = lambda v: [x if i < 2 else round(x*BEAR_K) for i, x in enumerate(v)]
VERDICT = (P/'verdict.txt').read_text().strip() if (P/'verdict.txt').exists() else 'Watch'

# ---------------------------------------------------------------- history
def raw():
    D, S, G = defaultdict(dict), [], defaultdict(dict)
    for r in csv.DictReader(open(P/'accounts.csv')):
        if r['value_eur'] not in ('', None): D[r['period']][r['line']] = float(r['value_eur'])/1e6; S.append(r)
    for r in csv.DictReader(open(P/'segments.csv')):
        if r['value'] not in ('', None): G[r['period']][r['item']] = float(r['value'])/1e3; S.append(r)
    return D, S, G
def flow(d):
    z = lambda k: d.get(k, 0.) or 0.; i = lambda k: z('income: '+k); c = lambda k: z('cash: '+k); f = i('Financial result')+i('Share of associates'); cap = -c('Capital spending')
    return {'rev': i('Revenue'), 'cogs': -i('Cost of sales')-i('Production and quality'), 'rnd': -i('Research and development'), 'sga': -i('Sales and marketing')-i('General and administrative'), 'other_opex': -i('Other operating income and expenses'), 'ebit_rep': i('Operating profit (EBIT)'),
            'int_exp': max(0, -f), 'int_inc': max(0, f), 'tax': -i('Income tax'), 'ni_rep': i('Net income'), 'da': c('Depreciation, amortization and impairment'), 'sbc': c('Share-based payments'), 'cfo': c('Operating cash flow'), 'capex': cap, 'acq': 0., 'cfi_oth': c('Investing cash flow')+cap,
            'equity_iss': 0., 'cff_oth': c('Financing cash flow'), 'fx': c('Exchange effect'), 'dcash_rep': c('Closing cash')-c('Opening cash'), 'k_prod': -i('Production and quality'), 'k_lease': -c('Repayments incl. leases')}
def bal(d):
    z = lambda *k: sum(d.get('balance: '+x, 0.) or 0. for x in k); nca = ('Other intangible assets', 'Property, plant and equipment', 'Right-of-use assets', 'Associates', 'Financial assets', 'Lease receivables non-current', 'Deferred tax assets', 'Other non-current assets')
    return {'cash': z('Cash and equivalents'), 'ar': z('Trade receivables'), 'inv': z('Inventories'), 'oca': z('Tax receivables', 'Other receivables', 'Lease receivables current', 'Assets held for sale'), 'ppe': z(nca[1]), 'intang': z(nca[0]), 'goodwill': z('Non-current assets')-z(*nca), 'onca': z(*nca[2:]), 'assets_rep': z('Total assets'),
            'ap': z('Trade payables'), 'cl': 0., 'ocl': z('Provisions current', 'Tax payable', 'Other debts current'), 'debt': z('Financial debt non-current', 'Financial debt current', 'Other debts non-current (includes shareholder loan)'), 'oncl': z('Lease debt non-current', 'Lease debt current', 'Pension provisions', 'Deferred tax liabilities', 'Other provisions non-current'), 'equity': z('Total equity')}
def seg(G, p, rev):
    g = G.get(p, {}); d = g.get('rev_drones'); return {'seg_drn': d, 'seg_pix': g.get('rev_photogrammetry'), 'seg_oth': rev-d-g['rev_photogrammetry']} if d and g.get('rev_photogrammetry') else {}
def history():
    D, S, G = raw(); H = {'A': {}, 'Q': {}}; wt = {2021: 30.218839, 2022: 30.448409, 2023: 30.588159, 2024: 30.703409, 2025: 30.940345}
    for y in range(2021, 2026):
        d = D[f'FY{y}']; f = flow(d); H['A'][f'{y}-12-31'] = {**f, **bal(d), **seg(G, f'FY{y}', f['rev']), 'shares_wtd': wt[y]}
    for y in range(2022, 2027):
        d = D[f'H1 {y}']; f = flow(d); s1 = seg(G, f'H1 {y}', f['rev']); H['Q'][f'{y}-06-30'] = {**f, **bal(d), **s1, 'shares_wtd': 30.940345 if y == 2026 else wt[y]}
        if y < 2026:
            a = H['A'][f'{y}-12-31']; g = {k: a[k]-f[k] for k in f}; g['int_exp'], g['int_inc'] = max(0, g['int_exp']-g['int_inc']), max(0, g['int_inc']-g['int_exp']); H['Q'][f'{y}-12-31'] = {**g, **bal(D[f'FY{y}']), **({k: a[k]-s1[k] for k in s1} if s1 and 'seg_drn' in a else {}), 'shares_wtd': wt[y]}
    src = []
    for r in S:
        if 'line' in r: src.append((r['line'], 'half year' if r['period'][:2] == 'H1' else 'year', r['period_end'], float(r['value_eur'])/1e6, 'page '+str(r['page']), r['period'], r['source_url'], '2026-12-24'))
        else: src.append((r['item'], r['basis'], r['period'], float(r['value'])/1e3, r['unit'], 'segment', r['source_url'], '2026-12-24'))
    src += [(r['description'], '', r['period_or_asof'], f"{r['value']} {r['unit']}", r['id'], r['type'], r['source_url'], '2026-12-24') for r in csv.DictReader(open(P/'facts.csv'))]
    src += [('One analyst: 2027 sales 115.2, operating loss 5; 2026 sales 109.7, loss 7; target 12.40', '', '2026-12-19', '115.2 EUR m', '', 'estimate', EASY, '2026-12-26'), ('French losses: first 1M plus 50% of the rest, no end date', '', '2026-04-24', '50%', '', 'reported', PWC, '2026-12-26'), ('French company tax rate', '', '2026-04-24', '25%', '', 'reported', PWT, '2026-12-26'), ('French framework for nano, micro and mini drones: ceiling, 24 months, several holders', '', '2026-03-27', '250 EUR m', '', 'reported', DGA, '2026-12-26')]
    return H, src
# ---------------------------------------------------------------- extra tabs
def T_(m, ws, r, cells, fmt='m', bold=False):
    for j, v in enumerate(cells):
        if v is None: continue
        m.put(ws, r, 1+j, v, None if j == 0 else fmt, BLUE_ if j and isinstance(v, (int, float)) else None, bold=bold)
def wide(ws, a=58, rest=13, cols='BCDEFGHIJKLMN'):
    ws.column_dimensions['A'].width = a
    for c in cols: ws.column_dimensions[c].width = rest
def orders(m, ws):
    m.title('Orders', 'What 2027 looks like without a public order book', '€ millions and drones. The company publishes single orders. It gave the total in hand once, in March 2026: close to the 47.9 of drone sales in 2025. Drones then sold about 87 in 2026, or 1.8 times.'); X = lambda n, k, y: m.ref(n, k, 'fy', y)
    r = 4; m.sec(ws, r, 'What happens after a big first order: group sales in a country', 9); m.head(ws, 5, ['', 'Year of the peak', 'One year later', 'Two years later', 'Three years later', '', 'Later years as a share of the peak'])
    T_(m, ws, 6, ['Britain, peak 2022', 12.323, 5.685, 2.908, 4.183, None, '=C6/B6', '=D6/B6', '=E6/B6'], 'n2'); T_(m, ws, 7, ['Sweden, peak 2024 (back among the leaders in Q3 2026)', 7.558, 4.286, None, None, None, '=C7/B7'], 'n2')
    for c in 'GHI': 
        for q in (6, 7):
            if ws[f'{c}{q}'].value: ws[f'{c}{q}'].number_format = '0%'
    m.put(ws, 8, 1, 'The whole group is shown because drones by country are not published. The figures hold some software. These are the two worst cases. The wider sample is on the right.')
    for i, x in enumerate([('Other countries, group sales', 2021, 2022, 2023, 2024, 2025), ('United States', 21.745, 26.297, 23.478, 22.821, 22.243), ('Japan', 2.545, 3.480, 3.848, 3.459, 5.000), ('Canada', 1.005, 1.637, 2.020, 1.833, 7.757), ('Netherlands', None, None, None, .301, 4.874)]):
        for j, v in enumerate(x):
            if v is not None: m.put(ws, 4+i, 11+j, v, 'n2' if i and j else None, BLUE_ if i and j else None, bold=i == 0)
    r = 10; m.sec(ws, r, 'Five ways to guess 2027 drone sales', 9); m.head(ws, 11, ['', 'Low', 'High', 'How'])
    rows = [('Parts on firm order in June 2026 (€28.5M), turned into drones at a 35% parts cost, spread over 12 to 18 months', '=28.5/0.35/1.5', '=28.5/0.35', 'Orders placed since June are not in it, so this is a floor'), ('Pace of the second half of 2026, times two', f"=2*{X('Bear','drn_h2',0)}", f"=2*{X('Bull','drn_h2',0)}", 'Q3 16.6 plus more than 27 in Q4'), ('Q3 2026, times four', '=4*16.6', '=4*16.6', 'What a slow quarter looks like'), ('One analyst, 19 December 2026: growth of 5% on my 2026 sales, less my Pix4D and autopilot', f"=115.2/109.7*{X('Base','rev',0)}-{X('Base','pix_fy',1)}-{X('Base','oth_s',1)}-1", f"=115.2/109.7*{X('Base','rev',0)}-{X('Base','pix_fy',1)}-{X('Base','oth_s',1)}+1", 'They have 109.7 for 2026, set before the raise to more than 115, and 115.2 for 2027. So I read the growth, not the level'), ('Middle of 84 hardware makers after such a jump: +26%', f"=1.05*{X('Base','drn_fy',0)}", f"=1.46*{X('Base','drn_fy',0)}", 'Second and third quarter of the list. Buyouts and mergers are inside')]
    for i, (a, b, c, d) in enumerate(rows): m.put(ws, 12+i, 1, a); m.put(ws, 12+i, 2, b, 'm'); m.put(ws, 12+i, 3, c, 'm'); m.put(ws, 12+i, 4, d)
    m.put(ws, 17, 1, 'My cases: bear, base, bull', bold=True); [m.put(ws, 17, 2+j, '='+X(n, 'drn_fy', 1), 'm', bold=True) for j, n in enumerate(CASES)]
    r = 19; m.sec(ws, r, 'Orders with a price since November 2025', 9)
    for i, (a, b) in enumerate([('Finland, February 2026, without VAT', 12.), ('European forces, November 2026, for delivery in Q4 2026: more than. The 425 drones for army vehicles have no price', 10.), ('US Army market place, about US$2M', 1.9)]): m.put(ws, 20+i, 1, a); m.put(ws, 20+i, 2, b, 'm', BLUE_)
    m.put(ws, 23, 1, 'Sum', bold=True); m.put(ws, 23, 2, '=SUM(B20:B22)', 'm', bold=True); m.put(ws, 24, 1, 'Share of my 2027 base sales, even if none were delivered in 2026'); m.put(ws, 24, 2, f"=B23/{X('Base','drn_fy',1)}", 'p')
    r = 26; m.sec(ws, r, 'Drones sold, by case', 13); r += 1; m.head(ws, r, ['']+m.fyl)
    for n in CASES:
        for lab, k in (('Europe', 'eu_u'), ('United States', 'us_u'), ('rest of the world', 'rw_u'), ('all', 'u_all'), ('of which new tenders', 'u_new'), ('of which follow-on', None)):
            r += 1; m.put(ws, r, 1, f'{n}: {lab}', bold=k == 'u_all')
            for y in range(m.Y):
                if k in ('u_new',) and y == 0 or k is None and y == 0: m.put(ws, r, 2, 'n/a', color='999999'); continue
                m.put(ws, r, 2+y, '='+X(n, k, y) if k else f"={X(n,'u_all',y)}-{X(n,'u_new',y)}", 'i', bold=k == 'u_all')
    r += 1; m.put(ws, r, 1, 'The company wants a line rate of 10,000 drones a year in 2027. Base stays under it until 2033. At the same follow-on rate, 2026 needed about 4,700 new tender units.')
    r += 2; m.head(ws, r, ['Growth a year from 2026 to 2031', *CASES]); r += 1; m.put(ws, r, 1, 'All sales'); [m.put(ws, r, 2+j, f"=({X(n,'rev',5)}/{X(n,'rev',0)})^(1/5)-1", 'p1') for j, n in enumerate(CASES)]; m.put(ws, r+1, 1, 'Sales in 2031 over 2026'); [m.put(ws, r+1, 2+j, f"={X(n,'rev',5)}/{X(n,'rev',0)}", 'n2') for j, n in enumerate(CASES)]
    wide(ws, 80)
def research(m, ws):
    m.title('ResearchBill', 'The research bill: how much margin is left after it', '€ millions. All research is expensed, none is put on the balance sheet. Gross margin is after production and quality staff.'); r = 3; X = lambda n, k, y: m.ref(n, k, 'fy', y); m.rb = {}
    for n in CASES:
        r += 1; m.head(ws, r, [n]+m.fyl); a = r+1
        rows = [('Sales', '{rev}', 'm'), ('Gross margin', '{gp}/{rev}', 'p'), ('Research', '{rnd}', 'm'), ('Research, % of sales', '{rnd}/{rev}', 'p'), ('Operating margin before research', '({ebit}+{rnd})/{rev}', 'p'), ('Operating margin after research and stock pay', '{ebit}/{rev}', 'p'), ('Stock pay, % of sales', '{sbc}/{rev}', 'p1'),
                ('Drones needed to break even', '1000*({c_rd}+{c_sm}+{c_ga}+{c_prod}+{c_duty}+{dep}+{amort}+{sbc}-0.03*{rev_drn}-{rev_pix}*(1-{v_pix})-{rev_oth}*(1-{v_oth}))/({price}*(1-{v_drn}-0.03))', 'i'), ('Drones sold', '{u_all}', 'i')]
        import re
        for i, (lab, f, fm) in enumerate(rows):
            r += 1; m.put(ws, r, 1, lab, bold=i == 5); m.rb[n, i] = r
            for y in range(m.Y): 
                if i == 7 and y == 0: m.put(ws, r, 2, 'n/a', color='999999'); continue
                m.put(ws, r, 2+y, '='+re.sub(r'\{(\w+)\}', lambda z: X(n, z[1], y), f), fm, bold=i == 5)
        r += 1
    m.put(ws, r+1, 1, 'Research was 56% of sales in 2025 and 41% in the first half of 2026. It fell 13% in 2024, so it can be cut, but the products age.'); wide(ws, 50)
def cashtab(m, ws):
    m.title('CashFounder', 'Cash, the founder\'s credit line, new shares and the other holders', '€ millions unless stated.'); X = lambda n, k, y: m.ref(n, k, 'fy', y); Z = lambda n, k: m.ref(n, k, 'fq', 0); O = lambda n, k: m.ref(n, k, 'aq', m.ppy-1)
    r = 4; m.head(ws, r, ['Second half of 2026', *CASES]); rows = [('Cash, June 2026', lambda n: O(n, 'cash')), ('Profit plus depreciation and stock pay', lambda n: f"{Z(n,'ni')}+{Z(n,'da')}+{Z(n,'sbc')}"), ('Stock, customer credit and other working capital', lambda n: '-'+Z(n, 'dnwc')), ('Tools and equipment', lambda n: '-'+Z(n, 'capex')), ('Drawn on the founder line', lambda n: Z(n, 'ddebt')), ('Shares sold', lambda n: Z(n, 'raise_s')+'+'+Z(n, 'raise_x')), ('Cash, December 2026', None), ('Check', 'c')]
    for lab, f in rows:
        r += 1; m.put(ws, r, 1, lab, bold=f is None)
        for j, n in enumerate(CASES):
            c = L(2+j); m.put(ws, r, 2+j, '=SUM(%s5:%s10)' % (c, c) if f is None else f"={c}11-{Z(n,'cash')}" if f == 'c' else '='+f(n), 'm', bold=f is None)
            if f == 'c': m.checks.append((f'CashFounder {n}: closing cash 2026 ties to the model', f'=ABS(CashFounder!{c}{r})<0.01'))
    r += 2; m.sec(ws, r, 'Cash and shares by case', 13)
    for n in CASES:
        r += 1; m.head(ws, r, [n]+m.fyl); a = r
        for i, (lab, f, fm) in enumerate([('Free cash flow (after stock pay is added back)', '{fcf}', 'm'), ('Cash at year-end', '{cash}', 'm'), ('Founder line and small loans', '{debt}', 'm'), ('Still free on the €20M line', None, 'm'), ('Shares sold', '{raise_s}+{raise_x}', 'm'), ('Price of the new shares, €', '{px}', 'px'), ('Shares, millions', '{sh}', 'm'), ('Horizon stake if it buys none', None, 'p')]):
            import re
            r += 1; m.put(ws, r, 1, lab)
            for y in range(m.Y):
                c = L(2+y); g = {3: f'=MAX(0,20.455-{c}{a+3})', 7: f'=19.155082/{c}{a+7}'}.get(i) or '='+re.sub(r'\{(\w+)\}', lambda z: X(n, z[1], y), f); m.put(ws, r, 2+y, g, fm)
        r += 1
    r += 1; m.sec(ws, r, 'What a share sale does to the other holders', 9); m.head(ws, r+1, ['A sale of €20M today, base value per share', 'At today\'s price', '10% below', '30% below']); b = r+2; V = m.val('Base', 'val'); S = m.named['sh_fd']
    for i, (lab, f) in enumerate([('Price of new shares', lambda q: f"={m.G['price']}*{q}"), ('New shares, millions', lambda q: f'=20/{{c}}{b}'), ('More shares', lambda q: f'={{c}}{b+1}/{S}'), ('Base value per share after the sale', lambda q: f'=({V}*{S}+20)/({S}+{{c}}{b+1})'), ('Change for a holder who does not buy', lambda q: f'={{c}}{b+3}/{V}-1')]):
        m.put(ws, b+i, 1, lab)
        for j, q in enumerate((1, .9, .7)): m.put(ws, b+i, 2+j, f(q).format(c=L(2+j)), ['px', 'm', 'p1', 'px', 'p1'][i])
    r = b+6; m.sec(ws, r, 'If the founder bids for the rest', 9)
    for i, (lab, v, fm) in enumerate([('Horizon shares today, millions', 19.155082, 'n2'), ('Stake today, on issued shares', f'=B{r+1}/31.157845', 'p1'), ('Shares it needs for 90%, the level that lets an owner force out the rest', f'=0.9*31.157845-B{r+1}', 'n2'), ('That is this share of all other holders', f'=B{r+3}/(31.157845-B{r+1})', 'p'), ('2018 bid: price, €', 3.20, 'px'), ('2018 bid: above the last price', .942, 'p1'), ('Today\'s price over the 2018 bid', f"={m.G['price']}/B{r+5}", 'x'), ('Bear value plus 94% (the 2018 pattern)', f"={m.val('Bear','val')}*1.942", 'px')]): m.put(ws, r+1+i, 1, lab); m.put(ws, r+1+i, 2, v, fm, BLUE_ if not isinstance(v, str) else None)
    m.put(ws, r+10, 1, 'Nobody else can buy control without Horizon. A bid after a price fall would cap the gain, so I add nothing for a buyout. In a sale with rights, holders who do not take part can sell their rights.'); wide(ws, 70)
def duty(m, ws):
    m.title('USDuty', 'The new US duty from February 2027', '€ millions. The duty is charged on the import value, not on the final price. Software pays none.'); X = lambda n, k, y: m.ref(n, k, 'fy', y); r = 4
    for n in CASES:
        m.head(ws, r, [n]+m.fyl)
        for lab, k, fm in (('US drone sales', 'us_s', 'm'), ('Average rate', 'd_rate', 'p'), ('Duty Parrot bears', 'x_duty', 'n2')):
            r += 1; m.put(ws, r, 1, lab); [m.put(ws, r, 2+y, '='+X(n, k, y), fm) for y in range(m.Y)]
        r += 2
    m.head(ws, r, ['One full year at 2027 base sales', '15%', '25%', '100%']); b = r+1; s27, imp = X('Base', 'us_s', 1), f"Base!$D${m.sr['imp']}"
    for i, (lab, f) in enumerate([('Rate', None), ('Duty in all', f'={s27}*{imp}*{{c}}{b}'), ('Parrot bears 70%', f'=0.7*{{c}}{b+1}'), ('As a share of base research cost', f"={{c}}{b+2}/{X('Base','rnd',1)}"), ('Per share, one year, €', f"={{c}}{b+2}/{m.named['sh_fd']}")]):
        m.put(ws, b+i, 1, lab)
        for j, q in enumerate((.15, .25, 1.)): m.put(ws, b+i, 2+j, q if f is None else f.format(c=L(2+j)), ['p', 'n2', 'n2', 'p1', 'px'][i], BLUE_ if f is None else None)
    for i, t in enumerate(['Rule: 100% on drones with a heat camera, 25% on other small drones. At most 15% for Korea, the EU and Japan if nearly all critical parts are certified as US or allied. An approved plan to build in the US removes it.', 'ANAFI UKR has a US-made heat camera and is put together in South Korea. The company has not said which rate applies.', 'The bigger US risk is the ban on foreign drones: Parrot is free of it only until 1 January 2028.']): m.put(ws, b+6+i, 1, t)
    wide(ws, 44)
def industry(m, ws):
    """The industry ratio: what named peers sell for today against the shared formula. From data/processed/industry_peers.csv."""
    m.title('IndustryPeers', 'Industry ratio: what peers sell for today, against the shared formula', 'The nine names were written down with a time stamp before any ratio was opened (data/raw/peer_list_before_ratios.txt).')
    m.head(ws, 4, ['Peer', 'EV / sales', 'Growth this year', 'Growth next year', 'Gross margin', 'Operating margin', 'Formula', 'Ratio', 'Source and note']); q = lambda x, a, b: f'MAX({a},MIN({b},{x}))'
    rows = list(csv.reader(open(P/'industry_peers.csv')))[1:]; n = len(rows)
    for i, x in enumerate(rows):
        r = 5+i; m.put(ws, r, 1, x[0]); [m.put(ws, r, 2+j, float(v), 'x' if j == 0 else 'p1', BLUE_) for j, v in enumerate(x[1:6])]
        m.put(ws, r, 7, f"=MIN(12,1.55*EXP(2.4*({q(f'C{r}',-.2,.6)}+2*{q(f'D{r}',-.2,.6)})/3+1.5*({q(f'E{r}',.2,.7)}-0.2)+1.75*{q(f'F{r}',0,.3)}))", 'x'); m.put(ws, r, 8, f"={q(f'B{r}',.2,40)}/G{r}", 'n2'); m.put(ws, r, 9, x[6]+', opened '+x[7]+'. '+x[8])
    r = 6+n; e = 4+n; m.put(ws, r, 1, 'Middle ratio', bold=True); m.put(ws, r, 8, f'=MEDIAN(H5:H{e})', 'n2', bold=True); m.put(ws, r+1, 1, 'Times this, for every sale multiple (power one third)', bold=True); m.put(ws, r+1, 8, f'=MAX(0.5,MIN(2,H{r}))^(1/3)', 'n2', bold=True); m.X = getattr(m, 'X', {}); m.X.update(ind_f=f'IndustryPeers!$H${r+1}')
    row = {x[0]: 5+i for i, x in enumerate(rows)}; pick = lambda *out: 'MEDIAN('+','.join(f'H{v}' for k, v in row.items() if k not in out)+')'
    m.sec(ws, r+3, 'Is the list sound? The middle of other lists', 9)
    for i, (lab, f) in enumerate([('Without Trimble, the one name that is not a drone maker', pick('Trimble')), ('Without Trimble and Exail (sea drones and navigation)', pick('Trimble', 'Exail')), ('Without Draganfly and Drone Volt (sales under €10M)', pick('Draganfly', 'Drone Volt')), ('Weighted by my 2031 sales: drone makers 75%, Trimble 25%', f"0.75*{pick('Trimble')}+0.25*H{row['Trimble']}")]):
        m.put(ws, r+4+i, 1, lab); m.put(ws, r+4+i, 8, '='+f, 'n2'); m.put(ws, r+4+i, 9, f'="so times "&TEXT(MAX(0.5,H{r+4+i})^(1/3),"0.00")')
    m.put(ws, r+9, 1, 'The middle name happens to be Trimble. Other lists move the factor between about 0.79 and 0.94. Three of the four keep the word at Watch. Leaving out the two smallest names gives Start buying by a few cents (WhatIf tab). Private rivals sell for far more, but the rule uses listed names.')
    ws.column_dimensions['A'].width = 58; ws.column_dimensions['I'].width = 110
    for c in 'BCDEFGH': ws.column_dimensions[c].width = 14
TLR, TLY = 10, 60                                         # TaxLosses: row of the first year after 2036, and how many years are counted
def taxvalue(m, si):
    """Own method: cash flow value per share, plus the tax the losses left at the end of 2036 still save."""
    return f'=TaxLosses!${L(6+7*si)}${TLR-2}'
def taxlosses(m, ws):
    m.title('TaxLosses', 'French tax losses left after 2036: what they still save', '€ millions. The cash flow value taxes every euro of profit from 2037 in full. French losses have no end date and can cover half of each year\'s profit, so this adds the saving. Profit follows the same path as the value after 2036. The first €1M of profit that is covered in full is ignored.')
    m.sec(ws, 3, 'Each case: years after 2036 down the page', 21); fd = m.G['fade']; T = L(m.lastcol)
    for i, n in enumerate(CASES):
        c0 = 1+7*i; c = [L(c0+j) for j in range(6)]; S = lambda k: f"{n}!$D${m.sr[k]}"; v = lambda k: m.val(n, k); rev = f"{n}!{T}{m.R['rev']}"; left0 = f"{n}!{T}{m.R['nol_u']}"
        for j, (lab, f, fm) in enumerate([(f'{n}: losses left at the end of 2036', '='+left0, 'm'), ('Worth in 2036', f'=SUM({c[5]}{TLR}:{c[5]}{TLR+TLY-1})', 'm'), ('Worth today', f"={c[5]}{TLR-5}/(1+{S('wacc')})^(({n}!{T}$5-{m.G['valdate']})/365)", 'm'), ('Worth today per share, €', f"={c[5]}{TLR-4}/{v('dsh')}", 'n2'), ('Cash flow value per share with this saving, €', f"=MAX(0.01,({v('eq0')}-{v('cvd')}+{c[5]}{TLR-4})/{v('dsh')})", 'px')]):
            m.put(ws, TLR-6+j, c0, lab, bold=j == 4); m.put(ws, TLR-6+j, c0+5, f, fm, bold=j == 4)
        for j, h in enumerate(['Year', 'Sales, 2036 = 1', 'Profit', 'Losses used', 'Losses left', 'Tax saved, 2036 money']): m.put(ws, TLR-1, c0+j, h, bold=True)
        for k in range(TLY):
            q = TLR+k; K = f'{c[0]}{q}'; w = f"(1+{S('wacc')})"
            m.put(ws, q, c0, k+1, 'i', '808080'); m.put(ws, q, c0+1, f"=EXP({K}*LN(1+{S('tg')})+{v('d')}*IF({K}<={fd},{K}-{K}*({K}+1)/(2*({fd}+1)),{fd}/2))", 'n2')
            m.put(ws, q, c0+2, f"={rev}*{S('tm')}*{c[1]}{q}", 'm'); prev = left0 if k == 0 else f'{c[4]}{q-1}'
            m.put(ws, q, c0+3, f"=MIN({prev},{S('nol_lim')}*MAX(0,{c[2]}{q}))", 'm'); m.put(ws, q, c0+4, f'={prev}-{c[3]}{q}', 'm'); m.put(ws, q, c0+5, f"={S('tax_rate')}*{c[3]}{q}/{w}^({K}-0.5)", 'm')
        m.checks.append((f'TaxLosses {n}: losses used and left add up', f'=ABS({left0}-SUM(TaxLosses!{c[3]}{TLR}:{c[3]}{TLR+TLY-1})-TaxLosses!{c[4]}{TLR+TLY-1})<0.01'))
        for j in range(6): ws.column_dimensions[c[j]].width = 34 if j == 0 else 14
def multcheck(m, ws):
    """Sale multiples from the shared formula, rebuilt from the live numbers of each case."""
    m.title('MultipleCheck', 'Sale multiples: enterprise value / sales, from the shared formula', 'Middle = 1.55 x e^(2.4 x growth + 1.5 x (gross margin - 20%) + 1.75 x operating margin), fitted on 1,864 past prices of 336 US companies outside drugs (screen/frontier/multiples.md, section 8). It explains about a third of the spread.')
    r = 4; F = lambda x, a, b: f'MAX({a},MIN({b},{x}))'; ok = []
    for y, z in ((5, 6), (10, 10)):
        m.head(ws, r, [f'{m.fyl[y]}', *CASES, 'Note']); R = lambda n, k, q=y: m.ref(n, k, 'fy', q); a = r+1
        rows = [('Sales growth, that year', [f"={R(n,'rev')}/{R(n,'rev',y-1)}-1" for n in CASES], 'p1', 'Counts one third'), ('Sales growth, the year after', [f"={R(n,'rev',z)}/{R(n,'rev',z-1)}-1" for n in CASES], 'p1', 'Counts two thirds' if y == 5 else 'The model ends here, so the same year again'), ('Gross margin, full cost', [f"={R(n,'gp')}/{R(n,'rev')}" for n in CASES], 'p1', 'After production and quality staff and US duty'), ('Operating margin, after stock pay and depreciation', [f"={R(n,'ebit')}/{R(n,'rev')}" for n in CASES], 'p1', 'A loss counts as zero'),
            ('Lower quartile', [f'=IF({c}{a+3}>=0.05,0.73,0.61)*{c}{a+5}' for c in 'BCD'], 'x', ''), ('Middle', [f"=MIN(12,MIN(12,1.55*EXP(2.4*({F(f'{c}{a}',-.2,.6)}+2*{F(f'{c}{a+1}',-.2,.6)})/3+1.5*({F(f'{c}{a+2}',.2,.7)}-0.2)+1.75*{F(f'{c}{a+3}',0,.3)}))*{m.X['ind_f']})" for c in 'BCD'], 'x', 'Times the industry ratio to the power one third'), ('Upper quartile', [f'=IF({c}{a+3}>=0.05,1.4,1.63)*{c}{a+5}' for c in 'BCD'], 'x', ''),
            ('Share of the middle I use', [.8, 1, 1], 'n2', 'Bear 0.8: sales of the last 12 months are about US$111M, above the US$100M line'), ('What the rule gives', [f'={c}{a+5}*{c}{a+7}' for c in 'BCD'], 'x', ''), ('What the model uses', [f"={m.val(n,'e%d' % y)}/{R(n,'rev')}" for n in CASES], 'x', 'Typed in Inputs by path.py')]
        if y == 5: rows += [('Test: my own reading of named peers', [1.2, 2.5, 3.9], 'x', 'Drone Volt 1.2, Parrot itself today 2.5, Exail 3.9 and Trimble 3.8')]
        for i, (lab, vs, f, w) in enumerate(rows):
            m.put(ws, a+i, 1, lab, bold=i in (5, 9))
            for j, v in enumerate(vs): m.put(ws, a+i, 2+j, v, f, BLUE_ if isinstance(v, (int, float)) else None, bold=i in (5, 9))
            m.put(ws, a+i, 5, w)
        m.checks += [(f'MultipleCheck {n} {m.fyl[y]}: the multiple in the model is within 1% of the rule', f'=ABS(MultipleCheck!{c}{a+9}/MultipleCheck!{c}{a+8}-1)<0.01') for c, n in zip('BCD', CASES)]; r = a+len(rows)+1
    wide(ws, 56, 14); ws.column_dimensions['E'].width = 80
def bearcheck(m, ws):
    m.title('BearCheck', 'Is the bear too kind or too dark? Against the record', 'Record: US companies that lose money with sales of US$100M or more, price after five years over the start price, all start years pooled (screen/frontier). My bear has 35% odds, so it stands for the worst 35%.')
    m.head(ws, 4, ['The worst', 'Price kept after five years, average', 'In € from today\'s price', 'Price kept, middle company', 'In € from today\'s price']); G = m.G['price']
    for i, (a, b, d) in enumerate([(.25, .46, .49), (.30, .53, .59), (.35, .59, .65), (.40, .67, .73)]): m.put(ws, 5+i, 1, a, 'p', BLUE_); m.put(ws, 5+i, 2, b, 'n2', BLUE_); m.put(ws, 5+i, 3, f'=B{5+i}*{G}', 'px'); m.put(ws, 5+i, 4, d, 'n2', BLUE_); m.put(ws, 5+i, 5, f'=D{5+i}*{G}', 'px')
    m.put(ws, 9, 1, 'Worst 35% of those priced under 4 times sales: all years pooled'); m.put(ws, 9, 2, .54, 'n2', BLUE_); m.put(ws, 9, 3, f'=B9*{G}', 'px'); m.put(ws, 10, 1, 'Same, average of the start years'); m.put(ws, 10, 2, .80, 'n2', BLUE_); m.put(ws, 10, 3, f'=B10*{G}', 'px'); m.put(ws, 11, 1, 'Middle of these two readings: where I set the bear', bold=True); m.put(ws, 11, 2, '=AVERAGE(B9:B10)', 'n2', bold=True); m.put(ws, 11, 3, f'=B11*{G}', 'px', bold=True)
    p5 = m.val('Bear', 'p5'); X = lambda k, y: m.ref('Bear', k, 'fy', y); m.put(ws, 12, 1, 'My bear: price in five years', bold=True); m.put(ws, 12, 2, f'={p5}/{G}', 'n2', bold=True); m.put(ws, 12, 3, '='+p5, 'px', bold=True)
    m.put(ws, 13, 1, 'My bear: sales in 2031 over 2026'); m.put(ws, 13, 2, f"={X('rev',5)}/{X('rev',0)}", 'n2'); m.put(ws, 14, 1, 'Middle of the 19 bears with accounts in my list of sales jumps'); m.put(ws, 14, 2, .72, 'n2', BLUE_); m.put(ws, 15, 1, 'My bear: shares in 2031 over today'); m.put(ws, 15, 2, f"={X('sh',5)}/{m.named['sh_fd']}", 'n2'); m.checks.append(('BearCheck: the bear price in 2031 is within 0.02 of the middle of the two readings', '=ABS(BearCheck!B12-BearCheck!B11)<0.02')); wide(ws, 66, 22)
def whatif(m, ws):
    m.title('WhatIf', 'One change at a time: what moves the value and the word', '€ per share. Every line reruns the whole model, with the price of new shares and the sale multiples solved again (sensitivity.py). Typed results, not live formulas.')
    m.head(ws, 4, ['Change', *CASES, 'Weighted', 'Start buying from', 'Up to', 'Word at today\'s price', 'Base sales 2031, €M']); r = 4; f = P/'reruns.json'
    for x in (json.loads(f.read_text()) if f.exists() else []):
        r += 1; m.put(ws, r, 1, x[0], bold=len(x) == 1)
        if len(x) > 1: z = x[1]; [m.put(ws, r, 2+j, v, 'px', BLUE_) for j, v in enumerate(z['cases']+[z['weighted']]+z['start'])]; m.put(ws, r, 8, z['word']); m.put(ws, r, 9, z['rev31'][1], 'i', BLUE_)
    wide(ws, 92, 16)
def histties(m, ws):
    """Every published period rebuilt from its lines, then the last eight half years."""
    D, S, G = raw(); m.title('HistTies', 'Does the history tie? Five years and five first halves, as printed', '€ millions. Annual figures are audited, half years reviewed. Differences should be zero. The first half of 2022 was corrected later and misses net income by 0.09 as printed.')
    per = [f'FY{y}' for y in range(2021, 2026)]+[f'H1 {y}' for y in range(2022, 2027)]; m.head(ws, 4, ['Line', *per]); I = lambda d, k: d.get('income: '+k, 0.); C = lambda d, k: d.get('cash: '+k, 0.); r0 = 4
    rows = [('Sales', lambda d, f, b: f['rev']), ('Cost of sales with production staff', lambda d, f, b: -f['cogs']), ('Research', lambda d, f, b: -f['rnd']), ('Selling and overhead', lambda d, f, b: -f['sga']), ('Other operating items', lambda d, f, b: -f['other_opex']), ('Financial result and associates', lambda d, f, b: f['int_inc']-f['int_exp']), ('Tax', lambda d, f, b: -f['tax']), ('Net income, rebuilt', '=SUM({c}5:{c}11)'), ('Net income, printed', lambda d, f, b: f['ni_rep']), ('Difference', '={c}12-{c}13'),
            ('Operating cash flow', lambda d, f, b: f['cfo']), ('Investing', lambda d, f, b: f['cfi_oth']-f['capex']), ('Financing', lambda d, f, b: f['cff_oth']), ('Currency', lambda d, f, b: f['fx']), ('Change in cash, rebuilt', '=SUM({c}15:{c}18)'), ('Change in cash, printed', lambda d, f, b: f['dcash_rep']), ('Difference', '={c}19-{c}20'),
            ('Assets, rebuilt', lambda d, f, b: sum(b[k] for k in ('cash', 'ar', 'inv', 'oca', 'ppe', 'intang', 'goodwill', 'onca'))), ('Assets, printed', lambda d, f, b: b['assets_rep']), ('Liabilities and equity, rebuilt', lambda d, f, b: sum(b[k] for k in ('ap', 'cl', 'ocl', 'debt', 'oncl', 'equity'))), ('Difference, assets', '={c}22-{c}23'), ('Difference, liabilities', '={c}24-{c}23')]
    for j, n in enumerate(per):
        d = D[n]; f, b = flow(d), bal(d); c = L(2+j)
        for r, (lab, fn) in enumerate(rows, 5):
            m.put(ws, r, 1, lab, bold=isinstance(fn, str)); m.put(ws, r, 2+j, fn.format(c=c) if isinstance(fn, str) else fn(d, f, b), 'n2', None if isinstance(fn, str) else BLUE_, bold=isinstance(fn, str))
            if lab.startswith('Difference'): m.checks.append((f'HistTies {n}: {lab.lower()} row {r} is zero', f'=ABS(HistTies!{c}{r})<{0.1 if n == "H1 2022" else 0.02}'))
    r = 29; m.sec(ws, r, 'The last eight half years. Second halves are the year less the first half', 11); H = history()[0]; q = sorted(H['Q'])[-8:]; r += 1; m.head(ws, r, ['']+[('H1 ' if e[5:7] == '06' else 'H2 ')+e[:4] for e in q])
    for lab, k in (('Drones', 'seg_drn'), ('Pix4D', 'seg_pix'), ('Sales', 'rev'), ('Gross profit after production staff', 'gp'), ('Research', 'rnd'), ('Selling and overhead', 'sga'), ('Operating profit', 'ebit_rep'), ('Net income', 'ni_rep'), ('Operating cash flow', 'cfo'), ('Equipment bought', 'capex'), ('Cash at the end', 'cash')):
        r += 1; m.put(ws, r, 1, lab, bold=k in ('rev', 'ebit_rep'))
        for j, e in enumerate(q):
            z = H['Q'][e]; v = z['rev']-z['cogs'] if k == 'gp' else z.get(k); m.put(ws, r, 2+j, v if v is not None else 'n/a', 'n2', BLUE_ if v is not None else '999999', bold=k in ('rev', 'ebit_rep'))
    m.put(ws, r+2, 1, 'Net income here includes outside owners. Segment figures by half year start in 2023.'); wide(ws, 46, 11)


def config():
    date, price = market.close('PARRO'); H, src = history(); ser, B = [], lambda b, m, u: {'Bear': b, 'Base': m, 'Bull': u}; N = 11
    def s(k, lab, u, f, v, why, so=JUDG, seed=None):
        ext = lambda x: (list(x)+[x[-1]]*N)[:N]; v = {c: ext(x) for c, x in v.items()} if isinstance(v, dict) else ext(v if isinstance(v, (list, tuple)) else [v])
        ser.append((k, lab, u, f, v, why, so)+((seed,) if seed is not None else ()))
    grow = lambda a, g: [a]+[round(a*(1+g)**i, 2) for i in range(10)]
    # ---- drones
    s('drn_h2', 'Drone sales, second half of 2026', '€m', 'm', B([43.8, 0], [44.6, 0], [45.6, 0]), 'Q3 was 16.6. The company expects more than 27 in Q4. I use 27.2, 28.0 and 29.0', UP+' ; '+Q3, 0)
    s('price', 'Sales per drone, with parts and service', '€k', 'n2', B([13, 12.8, 12.5, 12.2, 12.0, 12.0, 12.0], [13], [13, 13.3, 13.5, 13.7, 13.9, 14.1, 14.3, 14.5, 14.6, 14.7, 14.8]),
      ['Bigger rivals with fresh money cut prices', 'Flat. The new model lists from 15, larger orders get less. No source for a rise or a fall', 'Richer mix, more service. Skydio gets about 19 from the US Army'], U25+' (2025: 47.9 over more than 4,000 drones, so at most 12.0) ; '+DECK, 12.0)
    s('fr', 'Follow-on orders: share of the average units of the last two years', '%', 'p', B([.40], [.50], [.55]), 'After a big first order, country sales fell to 46%, 24% and 34% of the peak in Britain (2023 to 2025) and to 57% in Sweden (2025). See the Orders tab', U25+' ; data/processed/segments.csv')
    s('n_eu', 'New tender units: Europe', '#', 'i', B(lift([0, 1750, 1500, 1650, 2000, 2350, 2450, 2500, 2550, 2600, 2650]), [0, 2540, 2300, 2500, 2700, 2900, 3050, 3200, 3350, 3500, 3650], [0, 3200, 3700, 4300, 4900, 5400, 6000, 6500, 7000, 7450, 7900]),
      ['The first wave ends and richer rivals win the next one. From 2028 one common factor sets the 2031 price at the middle of the two record readings (BearCheck tab)', '2026 needed about 2,900. The French framework of up to €250M is still open and the winners are unknown', 'Parrot is one of the winners in France and keeps winning elsewhere'], DGA+' ; '+U25)
    s('n_us', 'New tender units: United States', '#', 'i', B(lift([0, 450, 60, 60, 80, 100, 100, 100, 100, 110, 110]), [0, 700, 600, 650, 700, 750, 800, 850, 880, 910, 940], [0, 900, 1000, 1100, 1300, 1500, 1700, 1850, 2000, 2100, 2200]),
      ['The exemption from the foreign drone ban ends on 1 January 2028 and is not renewed', 'Small orders from the Army market place (about US$2M so far) and police. No program win', 'A part of an Army program, built in the US'], FCC+' ; '+U+'2026/Parrot_PR_US-GOV-marketplaceorders_20261012_EN_DEF.pdf')
    s('n_rw', 'New tender units: Canada, Australia, Japan, others', '#', 'i', B(lift([0, 800, 440, 420, 570, 670, 700, 720, 740, 760, 780]), [0, 1150, 1050, 1100, 1150, 1200, 1260, 1320, 1380, 1440, 1500], [0, 1300, 1300, 1500, 1700, 1900, 2100, 2300, 2450, 2600, 2750]), ['Canada and Australia are served', 'Steady', 'More allied armies'], U25+' ; '+H26)
    s('us_on', 'Share of follow-on orders the US still allows', '%', 'p', B([1, 1, .25], [1], [1]), 'Bear: three quarters lost when the exemption lapses. Drones already approved may still be sold', FCC)
    # ---- software
    s('pix_h2', 'Pix4D sales, second half of 2026', '€m', 'm', B([15.8, 0], [16.0, 0], [16.3, 0]), 'Q3 was 7.0. Q4 was 9.2 in 2025. The company expects a stable year', Q3, 0)
    s('pix_g', 'Pix4D: growth', '%', 'p', B([0, -.02, -.03, -.02, -.01, 0, 0], [0, .02, .02, .03, .03, .03, .03], [0, .04, .06, .08, .08, .08, .07, .07, .06, .06, .05]), ['DJI and others sell cheaper tools', 'Flat for four years. Subscriptions build slowly', 'The market is said to grow 10% a year'], U25)
    s('oth_s', 'Autopilot sold to other makers, and other', '€m', 'n2', B([.1, .2, .3, .4, .5], [.1, .5, 1, 1.7, 2.4, 3, 3.5, 4, 4.5, 5, 5.5], [.1, 1, 3, 6, 9, 12, 15, 18, 21, 24, 27]), 'CHUCK 3.0 has first integrations planned for 2027. No order found', UP, 0)
    # ---- costs
    s('v_drn', 'Parts and assembly, % of drone sales', '%', 'p', B([.38, .385, .395, .40, .40], [.375, .365, .36, .36, .36], [.37, .355, .35, .345, .345]), ['Price cuts and dear memory chips', 'About 35% in the first half of 2026 if Pix4D costs 12%. The new model earns less than the old one so far, and parts rose 35% to 100% in price', 'Volume helps'], H26+' ; '+U25)
    s('v_pix', 'Hosting and support, % of Pix4D sales', '%', 'p', [.12], 'Not disclosed. My guess for a software company', JUDG)
    s('v_oth', 'Cost of the autopilot, % of its sales', '%', 'p', [.40], 'My guess', JUDG)
    s('prod', 'Production and quality staff', '€m', 'n2', B([2.7, 5.2, 4.7, 4.3, 4.2, 4.2, 4.3, 4.3, 4.4, 4.5, 4.6], [2.8, 5.6, 6.0, 6.4, 6.8, 7.1, 7.4, 7.7, 8.0, 8.3, 8.6], [2.9, 6.2, 7.4, 8.6, 9.8, 11, 12, 13, 14, 15, 16]), '4.7 in 2025 and 2.3 in the first half of 2026. The company shows it apart; I count it in cost of sales', H26)
    s('rd_f', 'Research, net of the French credit, all expensed', '€m', 'n2', B([26, 49, 43, 37, 33, 32, 32.3, 32.6, 32.9, 33.2, 33.5], [26]+grow(51.5, .03)[1:], [26.3, 54, 62, 71, 80, 88, 95, 102, 108, 114, 120]),
      ['Cut by about a third over four years, because the cash is gone. It fell 13% in 2024 alone', '43.9 in 2025 without depreciation and stock pay. The first half of 2026 ran at about 25 before insurance money, and Q3 lost money. Then wages, +3% a year', 'Two model lines and the autopilot. Research falls from 43% of sales to about 31%'], H26+' ; '+U25)
    s('sm_f', 'Selling: fixed part', '€m', 'n2', B([4.4, 7.2, 6.6, 6.1, 5.7, 5.6, 5.7, 5.8, 5.9, 6.0, 6.1], [4.5]+[round(7.6*1.03**i, 2) for i in range(10)], [4.6, 8.2, 8.8, 9.4, 10, 10.6, 11.2, 11.8, 12.4, 13, 13.6]), '11.7 in 2025 and 10.3 in the 12 months to June 2026, all selling cost', U25+' ; '+H26)
    s('sm_v', 'Selling: part that follows sales', '%', 'p', [.03], 'With the fixed part this gives 11.3 for 2027 in base', JUDG)
    s('ga_f', 'Overhead', '€m', 'n2', B([7.4, 13.4, 14.3, 13.0, 10.6, 10.4, 10.6, 10.8, 11, 11.2, 11.4], [7.4]+grow(13.8, .03)[1:], [7.5, 14.8, 16.2, 17.6, 18.9, 20, 21, 22, 23, 24, 25]), '11.5 in 2025. 7.1 in the first half of 2026, with one-off rent and less insurance money. Bear holds 4 of leaving pay in 2028 and 2029', H26)
    s('d_rate', 'US duty: average rate on import value', '%', 'p', B([0, .60, .50, .40, .30, .25], [0, .24, .20, .18, .15], [0, .15, .15, 0]), ['A real chance of the full 100% on drones with a heat camera', '90% chance of 15% (nearly all critical parts certified as allied), 10% chance of 100%, then 15%', '15% until production moves to the US in 2029'], FR)
    s('d_part', 'US duty: part of the year it applies', '%', 'p', [0, .89, 1], 'From about 9 February 2027, 180 days after 13 August 2026', FR)
    s('d_own', 'US duty: share Parrot bears', '%', 'p', B([0, .85], [0, .70], [0, .50]), 'The rest goes into prices. US rivals pay no duty, so most stays with Parrot', JUDG)
    s('sbc_pct', 'Stock pay as % of revenue', '%', 'p', B([.015, .012, .010, .009], [.015, .015, .016], [.016, .017, .018]), '1.4 with payroll tax in the first half of 2026. A new plan allows up to 1.5% of capital', H26)
    s('capex_eq_d', 'Tools, molds and equipment', '€m', 'n2', B([1.2, 2.2, 1.7, 1.4, 1.4, 1.4, 1.5], [1.4, 3.0, 3.0, 3.1, 3.2, 3.4, 3.5, 3.6, 3.8, 3.9, 4.0], [1.6, 4.5, 5.5, 6, 6.5, 7, 7.5, 8, 8.5, 9, 9.5]), '2.1 in 2025, 1.5 in the first half of 2026', H26)
    s('dep_eq_r', 'Depreciation of own equipment', '€m', 'n2', B([.75, 1.8, 1.9, 1.8, 1.6, 1.5, 1.45], [.75, 1.9, 2.3, 2.6, 2.9, 3.1, 3.3, 3.4, 3.6, 3.7, 3.9], [.8, 2.2, 3.2, 4.1, 5, 5.7, 6.4, 7, 7.6, 8.1, 8.7]), '0.66 in the first half of 2026 without leased offices. Rent of about 2.8 a year stays inside the cost lines', H26)
    s('amort_d', 'Amortization of bought software', '€m', 'n2', [.10, .15, .15, .12, 0], 'Small', H26)
    # ---- cash
    for k, lab, v, why in [('ar', 'Receivables', B([.10, .09, .085], [.09, .085, .085], [.095, .095, .095]), '7.0% in June 2026. More at year-end after a heavy fourth quarter'), ('inv', 'Inventory', B([.13, .14, .13, .12], [.11, .11, .105, .105], [.11, .115, .11]), '9.2% in June 2026, 9.1% in December 2025, 13% to 30% in 2022 to 2024. Parts of €28.5M are on firm order'),
                           ('oca', 'Money owed by the assembler, tax credits, other', B([.27, .28, .27, .25, .24], [.265, .25, .24, .23, .225, .22], [.265, .25, .235, .22, .21, .20]), '28% in June 2026: the Korean assembler owes 18.1 for parts. 20% in December 2025. The bank paid 3.4 of credits early after June'),
                           ('ap', 'Payables', B([.13, .115, .11, .105], [.14, .135, .13], [.145, .14, .135]), '14.9% in June 2026, 9.5% in December 2025'), ('cl', 'Customer money in advance (inside other liabilities)', [0], '0.8 in June 2026, counted below'), ('ocl', 'Staff, tax, deferred income and other', B([.147, .16, .17, .17], [.147, .145, .14], [.147, .14, .13, .125]), '16.6% in June 2026, less 1.3 paid for Pix4D shares in July')]:
        s(k+'_pct', lab+' as % of revenue', '%', 'p', v, why, H26)
    s('draw_hor', 'Founder credit line: drawn', '€m', 'm', B([6, 8, 1, 0], [5, 0], [5, 5, 0]), 'Limit 20, of which 5 drawn in June 2026. Due end of February 2028. The limit went from 5 to 10 to 20 in about a year, so I assume it is extended', H26, 0); s('repay_hor', 'Founder credit line: repaid', '€m', 'm', B([0], [0, 0, 5, 0, 5.4, 0], [0, 0, 5, 5, 5.4, 0]), 'Base: half in 2028 from the share sale. Bear: the founder keeps extending it', JUDG, 0)
    s('rate_hor', 'Founder credit line: interest', '%', 'p', [.03], 'Twelve-month Euribor plus 0.40 points. 0.1 was paid in 2025', U25)
    s('eq_raise', 'Share sales', '€m', 'm', B([0, 0, 15, 12, 0], [0, 10, 10, 0], [0, 25, 0]), ['The line is nearly used and losses go on, so the board sells shares at a low price', 'The authority to sell ends on 4 August 2027 and the line falls due in February 2028. I spread the sale over two years', 'To pay for stock and customer credit while drone sales double'], U25+' (authority) ; '+H26, 0)
    s('cash_yield', 'Interest on cash', '%', 'p', [.01], 'Little cash, part of it in the US', H26)
    s('px_index', 'Price of new shares against today', 'x', 'n2', B(*[SOLVED['px'][n] for n in CASES]), 'Set by rule in path.py: even yearly steps from today to the case\'s own year-five and year-ten price. Share sales pay for a cash need, so they go at that path less 10%. Stock pay goes at the lower of the path and the case\'s own worth', 'This model')
    # ---------- constants
    c = lambda k, lab, u, f, v, why, so=JUDG: (k, lab, u, f, v, why, so)
    scal = [c('prob', 'Probability', '%', 'p', [.35, .50, .15], 'Fixed before the first run. 84 US hardware makers after a sales jump of 50% to 150%: five years later 37% sold less than at the start, 44% were between, 19% had doubled. Without chips, chip tools, solar and Tesla, 52 are left: 35%, 50% and 15%. Those are my odds. The error on them is about 5 points', BR),
        c('wacc', 'Discount rate', '%', 'p', .11, 'Ten-year US Treasury 5.03% plus about 6 points. Small, lumpy orders, one controlling owner, 41% of sales in dollars without a hedge. Same in every case'), c('tg', 'Terminal growth', '%', 'p', [.02, .025, .03], 'About inflation'), c('tm', 'Terminal operating margin', '%', 'p', [.03, .11, .18], 'Bear and base sit close to the last forecast year. Trimble earns 17.7%, Exail 7.4%, AeroVironment about 0%, Primoco 34.6%', 'data/processed/industry_peers.csv'),
        c('ronic', 'Return on new capital', '%', 'p', [.11, .18, .20], 'Growth needs stock and credit more than plant'), c('tax_rate', 'Tax rate', '%', 'p', .25, 'French rate', PWT), c('nol_lim', 'Share of taxable income that losses can offset', '%', 'p', .5, 'France: the first €1M plus 50% of the rest, with no end date', PWC), c('min_tax', 'Minimum annual cash tax', '€m', 'm', [.8, 1.0, 1.4], 'Tax was 0.7 in the first half of 2026 and 0.4 in 2025, mostly abroad', H26),
        c('dep_cogs', 'Share of depreciation in cost of revenue', '%', 'p', .5, 'Molds and tools'), c('dep_rnd', 'Share of depreciation in research', '%', 'p', .3, 'Test gear'), c('am_cogs', 'Share of amortization in cost of revenue', '%', 'p', 0, 'Immaterial'), c('sbc_cogs', 'Share of stock comp in cost of revenue', '%', 'p', 0, 'Immaterial'), c('sbc_rnd', 'Share of stock comp in R&D', '%', 'p', .5, 'As staff'),
        c('min_cash', 'Minimum cash', '€m', 'm', 8, 'Less than a month of costs. The founder line gives cover on top'), c('nol0', 'Opening tax losses I count as usable', '€m', 'm', 413, 'French groups only: 374.6 plus 38.8. US and Swiss losses left out', U25+' p122'),
        c('other_claims', 'Other claims and assets', '€m', 'm', -3.1, 'Outside owners of Pix4D 1.94 at book, pensions 1.15. Leases are not here, because rent stays in costs', H26), c('exit_metric', 'Exit multiple basis (1 = EBITDA, 2 = revenue)', '#', 'i', 2, 'Sales, by the project rule'), c('exit_eb5', 'Exit EV / EBITDA, year 5', 'x', 'x', 0, 'Not used'),
        c('exit_s5', 'Exit EV / revenue, year 5', 'x', 'n2', SOLVED['s5'], 'Project formula with the growth and margins of each case in 2031, times the industry ratio (0.72 across nine peers, so 0.89). Bear 0.8 times. Set by path.py, checked on the MultipleCheck tab', 'screen/frontier/multiples.md ; data/processed/industry_peers.csv'), c('exit_eb10', 'Exit EV / EBITDA, year 10', 'x', 'x', 0, 'Not used'), c('exit_s10', 'Exit EV / revenue, year 10', 'x', 'n2', SOLVED['s10'], 'Same formula with 2036 numbers. Sets only the ten-year price', 'screen/frontier/multiples.md'),
        c('div_ps', 'Dividends per share', '€', 'n2', 0, 'None paid'), c('w_dcf', 'Weight: DCF', '%', 'p', 0, 'Counted inside the own method, which adds the tax losses left after 2036'), c('w_exit', 'Weight: year-5 exit', '%', 'p', .5, 'Equal'), c('w_cust', 'Weight: own method (cash flows plus tax losses left after 2036)', '%', 'p', .5, 'Equal'),
        c('u25', 'Drones sold in 2025', '#', 'i', 4000, 'Company: more than 4,000 in 2025', U25+' p47'), c('eu25', 'Europe: share of 2025 drone sales', '%', 'p', .466, 'My split. Group sales by region less 40% of Pix4D', U25+' p36'), c('us25', 'US: share of 2025 drone sales', '%', 'p', .198, 'Group sales in the US of about 22, less 40% of Pix4D', U25+' p36'), c('eu26', 'Europe: share of 2026 drone sales', '%', 'p', .553, 'My guess. Finland, Sweden, Denmark, the Netherlands and Switzerland led', H26+' ; '+Q3), c('us26', 'US: share of 2026 drone sales', '%', 'p', .162, 'My guess: about 14', H26),
        c('imp', 'Import value as a share of the US sale', '%', 'p', .60, 'The duty is charged on the price between group companies. Not disclosed')]
    d = lambda k, lab, f, un='#', fm='i', **kw: Row(k, lab, un, fm, d=f, **kw); half = lambda r: f'={{{r}_u<}}'
    rows = ['Drones: units (year columns; 2026 is the whole year)', d('u26', 'Drones sold in 2026: sales over price', '=0', d0='=1000*({g.h1_drn}+{drn_h2})/{price}')]
    for r, lab, a25, a26 in (('eu', 'Europe', '{s.eu25}', '{s.eu26}'), ('us', 'United States', '{s.us25}', '{s.us26}'), ('rw', 'Rest of the world', '(1-{s.eu25}-{s.us25})', '(1-{s.eu26}-{s.us26})')):
        on = '{us_on}*' if r == 'us' else ''
        rows += [d(r+'_l', f'{lab}: units the year before', half(r), d0=f'={{s.u25}}*{a25}'), d(r+'_f', f'{lab}: follow-on units', f'={on}{{fr}}*({{{r}_u<}}+{{{r}_l<}})/2', d0='=0'), d(r+'_u', f'{lab}: units', f'={{n_{r}}}+{{{r}_f}}', d0=f'={{u26}}*{a26}', bold=True)]
    rows += [d('u_all', 'All drones', '={eu_u}+{us_u}+{rw_u}', ab='=4000', bold=True), d('u_new', 'of which new tenders', '={n_eu}+{n_us}+{n_rw}', d0='=0'), d('u_fs', 'Follow-on share of units', '=1-{u_new}/{u_all}', 'none', 'p', d0='=0'), 'Sales', *[d(r+'_s', f'Drone sales: {lab}', f'={{{r}_u}}*{{price}}/1000', '€m', 'm') for r, lab in (('eu', 'Europe'), ('us', 'United States'), ('rw', 'rest of the world'))],
        d('drn_fy', 'Drone sales, whole year', '={eu_s}+{us_s}+{rw_s}', '€m', 'm', ab='seg_drn', bold=True), Row('rev_drn_d', 'Drones (2026: second half only)', d='={drn_fy}', d0='={drn_h2}', ab='seg_drn'), d('pix_fy', 'Pix4D sales, whole year', '={pix_fy<}*(1+{pix_g})', '€m', 'm', d0='={g.h1_pix}+{pix_h2}', ab='seg_pix'), Row('rev_pix_d', 'Pix4D (2026: second half only)', d='={pix_fy}', d0='={pix_h2}', ab='seg_pix'), Row('rev_oth_d', 'Autopilot and other', d='={oth_s}', ab='seg_oth'),
        'US duty', Row('x_duty', 'US duty paid by Parrot', '$m', 'n2', d='={us_s}*{s.imp}*{d_rate}*{d_part}*{d_own}', d0='=0')]
    for x in rows:
        if not isinstance(x, str): x.agg = None
    costs = [('drn', 'Drone parts and assembly', 'cogs', 'drn', 'v_drn', None), ('pix', 'Pix4D hosting and support', 'cogs', 'pix', 'v_pix', None), ('oth', 'Autopilot cost', 'cogs', 'oth', 'v_oth', None), ('duty', 'US duty', 'cogs', None, None, 'x_duty'), ('prod', 'Production and quality staff', 'cogs', None, None, 'prod'), ('rd', 'Research', 'rnd', None, None, 'rd_f'), ('sm', 'Selling', 'sga', None, 'sm_v', 'sm_f'), ('ga', 'Overhead', 'sga', None, None, 'ga_f')]
    G = lambda k, lab, v, f, why, so, un='€m': (k, lab, un, v, f, why, so)
    qi = lambda k, lab, v, w: ('ph_'+k, f'Share of annual revenue: {lab}', '%', 'p', v, w, 'data/processed/segments.csv')
    return dict(ticker='PARRO', name='Parrot', cur='EUR', gaap='IFRS, audited full years, reviewed half years', ppy=2, stub=1, last_actual='2026-06-30', price=round(price, 2), price_date=date, price_src='Euronext Paris close, StockAnalysis daily history, shared/data/raw/px_PARRO.json', fy_label=lambda x: f'FY{x:%y}',
        segments=[('drn', 'Drones'), ('pix', 'Pix4D software'), ('oth', 'Autopilot and other')], hist=H, sources=src, ppe_classes=[('eq', 'Tools and equipment', 'straight')], debt=[('hor', 'Founder loan and small state loans')],
        globals=[G('h1_drn', 'Drone sales, first half of 2026', 42.10, 'n2', 'Reported', H26), G('h1_pix', 'Pix4D sales, first half of 2026', 15.08, 'n2', 'Reported', H26), G('open_ppe_eq', 'Opening tools and equipment', 3.432, 'n2', 'Reported', H26), G('open_debt_hor', 'Opening founder loan and small loans', 5.488, 'n2', 'Founder company loan 5.033, other 0.455. Leases of 6.4 are left out, because rent stays in costs', H26)],
        scalars=scal, series=ser, driver_rows=rows, costs=costs, custom_value=taxvalue, custom_note='Cash flows plus the tax losses left after 2036 (TaxLosses tab)', qinputs=[qi('drn', 'drones', [1, .47, .53, .47, .53], 'Second half heavier in 2023 to 2025'), qi('pix', 'Pix4D', [1, .48, .52, .48, .52], 'First half 49% in 2025'), qi('oth', 'autopilot and other', [1, .5, .5, .5, .5], 'Even')],
        shares=dict(basic=[('Shares on issue', 31.157845, '2026-11-30', SH), ('Free shares not yet delivered, due 15 September 2027', .4225, '2026-06-30', H26)], options=[], converts=[], notes=['Half of the free shares depend on 2026 sales. No options or warrants are left.', 'The founder\'s company Horizon owns 19,155,082 shares.']),
        case_story={'Bear': 'The first wave of tenders passes, as in Britain after 2022. Richer rivals win the next one and cut prices. The US exemption ends in January 2028. Parrot cuts research, uses up the founder\'s credit line and sells shares cheaply.', 'Base': 'Drone sales in 2027 end a little above the pace of late 2026, then grow about 6% a year as follow-on orders build. Pix4D grows slowly. The research bill rises with wages, so margins come only with volume. A small share sale pays for stock.', 'Bull': 'Parrot is one of the winners of the French framework, sells part of an Army program from a US line, and armies come back for more. Drone sales reach 2.6 times the 2026 level in 2031.'},
        val_note='Cash flows and a price in 2031 count half each. Rent stays in costs, so lease debt is not taken off.', verdict=VERDICT, extra_tabs={'Orders': orders, 'ResearchBill': research, 'CashFounder': cashtab, 'USDuty': duty, 'TaxLosses': taxlosses, 'IndustryPeers': industry, 'MultipleCheck': multcheck, 'BearCheck': bearcheck, 'HistTies': histties, 'WhatIf': whatif},
        inputs_note='Odds and drivers were written in data/processed/inputs_log.md before the first run.', comps_note='Enterprise value and trailing results as published by StockAnalysis, in each company\'s own currency, opened 24 to 26 December 2026.',
        frontier=dict(title='a scout drone for every platoon and police car', story='Every allied platoon, vehicle and police unit gets a small scout drone that works without GPS or radio, and Parrot sells its autopilot to other makers. No sourced plan, order or program gets Parrot there. This is a picture, not a forecast.',
            rev=1000, rev_why='A round number, about nine times 2026 sales. It is about a tenth of the whole small drone market forecast for 2030 (US$11.25B, MarketsandMarkets, in the 2025 report p36). Parrot has under 2% of it today', margin=.20, margin_why='Judgment. Above Trimble today', mult=MULT_F, mult_why='The same price per euro of sales as my own bull case in 2036, so the two are measured alike', shares=42, shares_why='A third more, to pay for stock and plants at that size',
            my_odds=0, my_odds_why='Counted at zero in the value and the ranges. I found no source for sales near this size: no program, no order, no company goal beyond 10,000 drones a year. The odds are zero for that reason, not because the idea would be small', notes=['No big idea with a source was found, so Parrot stays off the ranked list. The next test is an award in the US or France.']),
        reverse=dict(m0=.003, m0_why='Operating profit of the last twelve months without the insurance money of €2.5M', s2c=3.5, s2c_why='Little plant. Each added euro of sales needs about 0.25 to 0.3 of stock, credit and tools', margins=[.08, .13, .16, .18, .22], verdict=json.loads((P/'reverse_text.json').read_text()) if (P/'reverse_text.json').exists() else ['', '', '']),
        peers=[(n, t, ev, r_, g, e, x, SA+u_) for n, t, ev, r_, g, e, x, u_ in [('AeroVironment', 'AVAV', 7210, 2080, 576.34, 229.91, -.4816, 'stocks/avav/statistics/'), ('Red Cat', 'RCAT', 145, 73.66, 6.40, -128.33, None, 'stocks/rcat/statistics/'), ('Ondas', 'ONDS', 2330, 331.49, 120.55, -290.92, None, 'stocks/onds/statistics/'), ('Draganfly', 'DPRO', -5.25, 6.30, .954, -31.14, -.7173, 'stocks/dpro/statistics/'), ('Unusual Machines', 'UMAC', 377, 43.62, 15.15, -32.72, None, 'stocks/umac/statistics/'), ('Primoco UAV', 'PRIUA', 2430, 565.54, 284.62, 202.23, -.4833, 'quote/pra/PRIUA/statistics/ (CZK)'), ('Drone Volt', 'ALDRV', 11.03, 9.38, 3.59, -4.79, -.7923, 'quote/epa/ALDRV/statistics/'), ('Exail', 'EXA', 2100, 532.99, 266.18, 57.13, .5458, 'quote/epa/EXA/statistics/'), ('Trimble', 'TRMB', 14680, 3850, 2750, 883.6, None, 'stocks/trmb/statistics/')]],
        comp_gp=70.6, comp_ebitda=3.7, comp_src='Gross profit after production staff. EBITDA as published by StockAnalysis',
        guidance=[('Group sales', 'FY26', 115, None, 109.7, '{rev@fy0}', 'm', 'The company says above 115. The estimate is below that floor, so it was not updated after 10 December. I use 28.0 for drones in Q4 against more than 27', UP+' ; '+EASY), ('Drone sales', 'FY26', 85.7, None, None, '{drn_fy@fy0}', 'm', 'Above 27 in Q4 on top of 58.7', UP), ('Operating result', 'FY26', None, None, -7, '{ebit@fy0}', 'm', 'The company said drones would break even in 2026 when it guided to 110. The extra 7 of sales in Q4 should add 4 or so', Q3+' ; '+EASY),
                  ('Group sales', 'FY27', None, None, 115.2, '{rev@fy1}', 'm', 'One analyst. Their 2026 figure is stale at 109.7, so their growth of 5% is the message. On my 2026 sales that is about 124, close to mine', EASY), ('Operating result', 'FY27', None, None, -5, '{ebit@fy1}', 'm', 'Same analyst. My sales are higher', EASY)],
        unit_econ=[('Drones sold', 'i', '{u_all}'), ('Follow-on share of units', 'p', '{u_fs}'), ('Sales per drone, €k', 'n2', '{price}'), ('Research, % of sales', 'p', '{rnd}/{rev}'), ('US share of drone sales', 'p', '{us_s}/{drn_fy}')],
        hist_kpis=[('k_prod', 'Production and quality staff (inside cost of revenue)', 'm'), ('k_lease', 'Lease and loan repayments', 'm')],
        summary_notes=['Cost of revenue includes production and quality staff, which the company shows apart.', 'No big idea with a source was found, so none is counted.', 'Rule-set inputs (price of new shares, sale multiples) are solved by path.py.'])
