"""Electro Optic Systems (ASX: EOS) model configuration. All money in A$ millions. Sources: data/research.md, data/processed/*.csv, ASX filings in data/raw"""
import csv, json, re, sys
from collections import defaultdict
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'shared/scripts'))
from modelkit import Row, CASES, L, F
import market
from fair_multiple import peers
P = Path(__file__).parent/'data/processed'
FACT = {r['id']: r for r in csv.DictReader(open(P/'facts.csv'))}
A = lambda i: f'https://www.asx.com.au/asx/v2/statistics/displayAnnouncement.do?display=pdf&idsId={i}'
HY, DECK, Q3 = A('03129388'), A('03129404'), A('03156903')           # 1H26 report, 1H26 deck, September quarter report
KW, KW2, BU, OUT = A('03150442'), A('03173311'), A('03177925'), A('03180196')  # Kuwait contract, Kuwait amendment, 11 Dec update, 2027 outlook and ATS
AR25, QUOTE, KITS, HEL = A('03063175'), A('03182834'), A('03180303'), A('03180906')
RBA = 'RBA F11.1 daily exchange rates, shared/data/raw/rba_fx.csv'
CONS = 'https://stockanalysis.com/quote/asx/EOS/forecast/ (S&P Global, 21 Dec 2026)'
JUDG = 'Judgment'
GBP, EUR, USD = .5105, .6102, .6519   # foreign currency per A$1, 24 Dec 2026
KW_VAL, BOND = 370/GBP, 37.1/GBP      # Kuwait contract value and performance bond at today's rate

def raw():
    D = defaultdict(dict); S = {}
    for r in csv.DictReader(open(P/'history.csv')):
        if r['value'] != '': D[(r['freq'], r['period_end'])][r['line']] = float(r['value']); S[(r['freq'], r['period_end'], r['line'])] = r
    return D, S

def mapped(d):
    """One period of company lines -> the engine's lines. Company costs are by nature, so cost of revenue = materials only and every other cost sits in overhead."""
    z = lambda k: d.get(k, 0.0)
    o = {'seg_def': d['rev_defence'], 'seg_marss': 0.0, 'seg_kuwait': 0.0, 'seg_ats': 0.0, 'seg_space': d['rev_space'], 'rev': d['rev'], 'cogs': -(d['raw_materials']+z('wip_change')), 'rnd': 0.0,
         'sga': -(d['employee']+d['occupancy']+d['admin']+z('other_exp')+d['da']), 'other_opex': -(d['other_income_ex_interest']+d['fx']+z('impairment')+z('fv_contingent')),
         'int_exp': -d['fin_cost'], 'int_inc': d['int_inc'], 'tax': -d['tax'], 'da': -d['da'], 'sbc': d['sbc'], 'shares_wtd': d['shares_wtd'], 'ebit_rep': d['ebit'], 'ni_rep': d['ni_cont'],
         'cfo': d['cfo'], 'capex': -d['capex'], 'acq': -(z('acq')+z('acq_costs')+z('disposal_net')+z('disposal_costs')), 'cfi_oth': z('security_deposits_net')+z('term_deposits_net')+z('other_investing'),
         'equity_iss': z('equity_iss'), 'cff_oth': z('equity_iss_costs')+d['lease_repay']+z('debt_proceeds')+z('debt_repay')+z('debt_costs'), 'fx': d['fx_on_cash'], 'dcash_rep': d['dcash']}
    if 'total_assets' in d:
        o.update({'cash': d['cash']+z('term_deposits'), 'ar': d['receivables']+d['contract_assets'], 'inv': d['inventory'], 'oca': d['prepayments_cur']+z('tax_receivable')+z('held_for_sale_assets'), 'ppe': d['ppe'], 'intang': d['intangibles'],
                  'goodwill': d['goodwill'], 'onca': d['restricted_deposits']+d['dta']+d['other_nca']+d['rou'], 'ap': d['payables'], 'cl': d['contract_liab'], 'ocl': d['provisions_cur']+d['tax_payable']+z('held_for_sale_liab'),
                  'debt': d['borrowings'], 'oncl': d['provisions_nc']+d['dtl']+d['lease_liab']+d['contingent_consideration'], 'equity': d['equity'], 'assets_rep': d['total_assets'], 'k_dep': d['restricted_deposits'],
                  'k_nta': d['equity']-d['goodwill']-d['intangibles']})
    o['k_fv'] = -z('fv_contingent'); o['k_nig'] = d.get('ni', d['ni_cont'])
    return o

BOOK = {'2021-12-31': 304, '2022-12-31': 242, '2023-12-31': 209, '2024-12-31': 136, '2025-06-30': 170, '2025-12-31': 459, '2026-06-30': 846}
UEB = {('A', '2021-12-31'): 22.8, ('A', '2022-12-31'): -42.9, ('A', '2023-12-31'): -13.0, ('A', '2024-12-31'): -11.6, ('A', '2025-12-31'): -24.4, ('Q', '2025-06-30'): -14.9, ('Q', '2025-12-31'): -9.5, ('Q', '2026-06-30'): 21.6}

def history():
    D, S = raw(); H = {'A': {}, 'Q': {}}
    for (fr, e), d in D.items():
        f = 'A' if fr == 'A' else 'Q'
        if fr == 'A' and e < '2022' or fr == 'H' and e < '2022-12': continue
        o = mapped(d)
        if e in BOOK: o['k_bk'] = BOOK[e]
        if (f, e) in UEB: o['k_ue'] = UEB[(f, e)]
        H[f][e] = o
    src = []
    for (fr, e, ln), r in S.items():
        if e < '2022-12': continue
        i = re.findall(r'\d{8}_(\d{8})_', r['source_file'])
        src.append((ln, 'A' if fr == 'A' else 'H', e, float(r['value']), 'page '+r['page'] if r['page'] else 'derived', r['source_file'][:90], A(i[0]) if i else '', '2026-12-24'))
    for k, r in FACT.items(): src.append((r['description'], '', r['period_or_asof'], f"{r['value']} {r['unit']}", k, r['type'], r['source_url'], '2026-12-24'))
    return H, src

def hist8(m, ws):
    """Eight halves of tie-outs; the engine shows six."""
    D, _ = raw(); m.title('Hist8', 'Last eight halves and four years: does the history tie?', 'A$m. Rebuilt totals less reported totals. All should be zero. 2H22 to 2H23 profit lines include EM Solutions because no split was published; cash flow always covers the whole group.')
    per = [('H', e) for e in ['2022-12-31', '2023-06-30', '2023-12-31', '2024-06-30', '2024-12-31', '2025-06-30', '2025-12-31', '2026-06-30']]+[('A', e) for e in ['2022-12-31', '2023-12-31', '2024-12-31', '2025-12-31']]
    m.head(ws, 4, ['Line']+[('FY to ' if f == 'A' else 'Half to ')+e for f, e in per])
    rows = [('Revenue', lambda o: o['rev']), ('Materials', lambda o: -o['cogs']), ('Other operating costs, D&A', lambda o: -o['sga']), ('Other items (FX, revaluation, impairment)', lambda o: -o['other_opex']), ('Operating result, rebuilt', None), ('Operating result, reported', lambda o: o['ebit_rep']), ('Difference', 'd1'),
            ('Net finance cost and tax', lambda o: o['int_inc']-o['int_exp']-o['tax']), ('Result after tax, continuing, rebuilt', None), ('Result after tax, continuing, reported', lambda o: o['ni_rep']), ('Difference', 'd2'),
            ('Operating cash flow', lambda o: o['cfo']), ('Capex incl. capitalised development', lambda o: -o['capex']), ('Deals, net', lambda o: -o['acq']), ('Security deposits, term deposits, other', lambda o: o['cfi_oth']), ('Shares issued', lambda o: o['equity_iss']), ('Debt, leases, issue costs', lambda o: o['cff_oth']), ('FX on cash', lambda o: o['fx']), ('Change in cash, rebuilt', None), ('Change in cash, reported', lambda o: o['dcash_rep']), ('Difference', 'd3'),
            ('Total assets, reported', lambda o: o['assets_rep']), ('Sum of asset lines', lambda o: sum(o[k] for k in ('cash', 'ar', 'inv', 'oca', 'ppe', 'intang', 'goodwill', 'onca'))), ('Sum of liability and equity lines', lambda o: sum(o[k] for k in ('ap', 'cl', 'ocl', 'debt', 'oncl', 'equity'))), ('Difference, assets', 'd4'), ('Difference, liabilities', 'd5')]
    R = {lab if not isinstance(f, str) else f: 5+i for i, (lab, f) in enumerate(rows)}; z = lambda c, k: f'{c}{R[k]}'
    for i, (lab, f) in enumerate(rows):
        r = 5+i; m.put(ws, r, 1, lab, bold=f is None or isinstance(f, str))
        for j, (fr, e) in enumerate(per):
            c = L(2+j); o = mapped(D[(fr, e)])
            if callable(f): m.put(ws, r, 2+j, round(f(o), 3), 'm', '0000FF'); continue
            key = f or lab
            fm = {'Operating result, rebuilt': f"=SUM({z(c,'Revenue')}:{z(c,'Other items (FX, revaluation, impairment)')})", 'd1': f"={z(c,'Operating result, rebuilt')}-{z(c,'Operating result, reported')}",
                  'Result after tax, continuing, rebuilt': f"={z(c,'Operating result, rebuilt')}+{z(c,'Net finance cost and tax')}", 'd2': f"={z(c,'Result after tax, continuing, rebuilt')}-{z(c,'Result after tax, continuing, reported')}",
                  'Change in cash, rebuilt': f"=SUM({z(c,'Operating cash flow')}:{z(c,'FX on cash')})", 'd3': f"={z(c,'Change in cash, rebuilt')}-{z(c,'Change in cash, reported')}", 'd4': f"={z(c,'Sum of asset lines')}-{z(c,'Total assets, reported')}", 'd5': f"={z(c,'Sum of liability and equity lines')}-{z(c,'Total assets, reported')}"}[key]
            m.put(ws, r, 2+j, fm, 'px', bold=True)
            if isinstance(f, str): m.checks.append((f'Hist8 {fr} {e}: {f} is zero', f'=ABS(Hist8!{c}{r})<0.01'))
    ws.column_dimensions['A'].width = 46
    for j in range(len(per)): ws.column_dimensions[L(2+j)].width = 13

def orderbook(m, ws):
    m.title('OrderBook', 'Order book bridge and Kuwait', 'A$m. Company figures at 30 June and 1 December 2026; orders in between from ASX announcements.')
    m.head(ws, 4, ['', 'Weapon stations', 'Lasers', 'MARSS excl. Kuwait', 'Kuwait', 'Space', 'Total', 'Source'])
    def k(r, lab, v, src, b=False):
        m.put(ws, r, 1, lab, bold=b); m.put(ws, r, 8, src); m.put(ws, r, 7, f'=SUM(B{r}:F{r})', 'm', bold=b)
        for i, x in enumerate(v): m.put(ws, r, 2+i, x, 'm', '0000FF', bold=b)
    k(5, 'Order book, 30 June 2026', [507, 98, 225, 0, 16], DECK, True)
    k(6, 'Orders announced 1 July to 1 December', [45, 0, 46, 700, 9.5], 'US and naval weapon stations 22 + 23; MARSS 15 + 8 + 23; Kuwait about 700; Space 9.5. See data/research.md')
    k(7, 'Order book, 1 December 2026', [471, 88, 140, 700, 21], BU+' (MARSS 840 split using the company\'s "about A$700m" for Kuwait)', True)
    m.put(ws, 8, 1, 'Implied revenue, five months (before currency moves and unlisted orders)', bold=True)
    for c in 'BCDEFG': m.put(ws, 8, 'ABCDEFG'.index(c)+1, f'={c}5+{c}6-{c}7', 'm', bold=True)
    m.put(ws, 9, 1, 'My revenue for the whole half (base)')
    for i, kk in ((2, 'rws_rev'), (3, 'hel_rev'), (4, 'rev_marss_d'), (5, 'rev_kuwait_d'), (6, 'rev_space_d')): m.put(ws, 9, i, '='+m.ref('Base', kk, 'fy', 0), 'm')
    m.put(ws, 9, 7, '=SUM(B9:F9)', 'm')
    k(10, 'Orders announced after 1 December', [57, 73, 0, 0, 0], f'{KITS} ; {HEL}')
    m.put(ws, 11, 1, 'Order book today, before December deliveries', bold=True); m.put(ws, 12, 1, 'Share of today\'s order book', italic=True)
    for i in range(2, 8): m.put(ws, 11, i, f'={L(i)}7+{L(i)}10', 'm', bold=True); m.put(ws, 12, i, f'={L(i)}11/$G11', 'p')
    m.put(ws, 14, 1, 'Reading it', bold=True)
    for i, t in enumerate(['The bridge implies the company had already earned about the top of its implied second-half range (191 to 231) by 1 December. That is why I sit near the top of 2026 guidance.',
                           'It is not proof: the book is partly in US dollars, euros and pounds, small orders are not announced, and support orders can be resized.']): m.put(ws, 15+i, 1, t)
    r = 19; m.sec(ws, r, 'Kuwait: what each case assumes (A$m)', 14); m.head(ws, r+1, ['']+m.fyl+['Total']); r += 1
    for n in CASES:
        for lab, f in (('revenue', '={rev_kuwait_d}'), ('contribution after bought-in cost and damages', '={rev_kuwait_d}*(1-{kw_c})-{kw_dmg}')):
            r += 1; m.put(ws, r, 1, f'{n}: {lab}')
            for y in range(m.Y): m.put(ws, r, 2+y, re.sub(r'\{(\w+)\}', lambda z: m.ref(n, z[1], 'fy', y), f), 'm')
            m.put(ws, r, 2+m.Y, f'=SUM(B{r}:{L(1+m.Y)}{r})', 'm', bold=True)
    ws.column_dimensions['A'].width = 66; ws.column_dimensions['H'].width = 16
    for i in range(2, 15):
        if i != 8: ws.column_dimensions[L(i)].width = 14

def covenant(m, ws):
    m.title('Covenant', 'Bond facility covenant test (Export Finance Australia)', 'A$m. Last published levels, November 2025: tangible net worth above 220 and unrestricted cash of at least 35. The definition is not published. Goodwill-only is the one that fits the company\'s record of compliance.')
    m.put(ws, 4, 1, 'Tangible net worth floor'); m.put(ws, 4, 2, 220, 'm', '0000FF'); m.put(ws, 4, 3, AR25); m.put(ws, 5, 1, 'Unrestricted cash floor'); m.put(ws, 5, 2, 35, 'm', '0000FF'); m.put(ws, 5, 3, AR25)
    cols = [('fq', i) for i in range(m.nq)]+[('fy', y) for y in range(3, 6)]; hdr = [m.ql(d)+' E' for d in m.fq]+[m.fyl[y]+' E' for y in range(3, 6)]
    m.head(ws, 7, ['', '31 Dec 2025 A', '30 Jun 2026 A']+hdr)
    for i, e in enumerate(['2025-12-31', '2026-06-30']):
        m.put(ws, 8, 2+i, f"={m.h('Q','equity',e)}-{m.h('Q','goodwill',e)}-{m.h('Q','intang',e)}", 'm'); m.put(ws, 9, 2+i, f"={m.h('Q','equity',e)}-{m.h('Q','goodwill',e)}", 'm'); m.put(ws, 10, 2+i, f"={m.h('Q','cash',e)}", 'm')
    m.put(ws, 8, 1, 'Reported: equity less goodwill and all intangibles'); m.put(ws, 9, 1, 'Reported: equity less goodwill only'); m.put(ws, 10, 1, 'Reported: unrestricted cash'); r = 10
    for n in CASES:
        r += 2; m.sec(ws, r, n, 3+len(cols)); x = lambda k, c, n=n: m.ref(n, k, *c)
        for lab, f, fl in (('Equity less goodwill and all intangibles (ruled out)', lambda c: f"={x('equity',c)}-{x('goodwill',c)}-{x('intang',c)}-{x('ppe_dev',c)}", 0), ('Headroom to 220, all intangibles out', None, 4), ('Equity less goodwill only (fits the record)', lambda c: f"={x('equity',c)}-{x('goodwill',c)}", 0), ('Headroom to 220, goodwill only', None, 4),
                       ('Unrestricted cash', lambda c: f"={x('cash',c)}", 0), ('Headroom to 35', None, 5), ('New shares the model had to sell in the period', lambda c: f"={x('raise_x',c)}+{x('raise_s',c)}", 0), ('Equity less goodwill only, without those share sales', 'cum', 0)):
            r += 1; m.put(ws, r, 1, lab, bold=f is None)
            for i, c in enumerate(cols): m.put(ws, r, 4+i, f"={L(4+i)}{r-5}-SUM($D{r-1}:{L(4+i)}{r-1})" if f == 'cum' else f(c) if f else f"={L(4+i)}{r-1}-$B${fl}", 'm', bold=f is None)
    r += 1
    for t in ['Equity less goodwill and all intangibles was below 220 in December 2025 (212.7) and June 2026 (148.1), and the company said it complied both times. So that version cannot be the test. Equity less goodwill only was 235.5 and 244.1, which fits both dates. Neither is confirmed.',
              'The 35 cash test applies to certain group companies named as guarantors. I can only test group cash, so real headroom may be smaller. The funding terms were amended again on 11 December 2026 and any new levels are not published.',
              'Turning MARSS earn-out tranches 1 and 2 into shares adds about 135 to equity in 2H26 and tranche 3 about 25 in 1H27. That is accounting, not new cash.',
              'The first five forecast columns are half-years; FY29 to FY31 are year ends.']: r += 1; m.put(ws, r, 1, t)
    ws.column_dimensions['A'].width = 58
    for i in range(2, 14): ws.column_dimensions[L(i)].width = 14

def sotp(m, ws):
    m.title('SumOfParts', 'What the pieces might fetch', 'A$m. Cross-check only: weight in value is zero. Sales multiples assume a normal profit margin. EOS last had a profitable year (underlying EBITDA) in 2021, when it still owned EM Solutions.')
    m.head(ws, 4, ['Business', 'Base-case figure', 'Low', 'Middle', 'High', 'Value low', 'Value middle', 'Value high', 'Why'])
    kw = '+'.join(m.ref('Base', 'rev_kuwait_d', 'fy', y)+'*(1-'+m.ref('Base', 'kw_c', 'fy', y)+')-'+m.ref('Base', 'kw_dmg', 'fy', y) for y in range(1, 8))
    rows = [('Weapon stations and lasers, FY27 revenue', '='+m.ref('Base', 'rev_def', 'fy', 1), 1.2, 2.2, 3.2, 'x', 'Huntington Ingalls 1.1x, Leonardo DRS 2.6x, Kratos 3.1x, AeroVironment 3.5x trailing sales'), ('MARSS excluding Kuwait, FY27 revenue', '='+m.ref('Base', 'rev_marss', 'fy', 1), .8, 1.5, 2.5, 'x', 'About 60% of its sales is bought-in equipment, so a lower multiple'),
            ('Kuwait, total margin after bought-in cost and damages', '='+kw, .2, .5, .8, '0%', 'Share kept after delivery staff, time value and the risk of failure'), ('ATS, price agreed (A$m)', f"=Inputs!$E${m.QI['adj_intang']}+Inputs!$E${m.QI['adj_goodwill']}", .4, .8, 1.1, '0%', 'EOS pays about 3.6x its 2026 revenue. The cash and shares are already counted'), ('Space, FY27 revenue', '='+m.ref('Base', 'rev_space', 'fy', 1), .8, 1.5, 2.5, 'x', 'Small and loss-making')]
    r = 4
    for lab, f, a, b, c, fm, why in rows:
        r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 2, f, 'm0'); m.put(ws, r, 9, why)
        for j, v in enumerate((a, b, c)): m.put(ws, r, 3+j, v, fm, '0000FF'); m.put(ws, r, 6+j, f'={L(3+j)}{r}*$B{r}', 'm0')
    r += 1; m.put(ws, r, 1, 'Net cash after deals, locked deposits at a haircut')
    for j in range(3): m.put(ws, r, 6+j, f"={m.val('Base','cash0')}+{m.val('Base','dealc')}+{m.val('Base','debt0')}+{m.val('Base','oth')}", 'm0')
    r += 1; m.put(ws, r, 1, 'Equity value', bold=True)
    for j in range(3): m.put(ws, r, 6+j, f'=SUM({L(6+j)}5:{L(6+j)}{r-1})', 'm0', bold=True)
    r += 1; m.put(ws, r, 1, 'Per share', bold=True)
    for j in range(3): m.put(ws, r, 6+j, f"={L(6+j)}{r-1}/{m.named['sh_fd']}", 'px', bold=True)
    r += 1; m.put(ws, r, 1, 'Share price'); [m.put(ws, r, 6+j, f"={m.G['price']}", 'px') for j in range(3)]
    ws.column_dimensions['A'].width = 58; ws.column_dimensions['I'].width = 80
    for c in 'BCDEFGH': ws.column_dimensions[c].width = 14

def whatif(m, ws):
    m.title('WhatIf', 'How the answer changes after the Kuwait licence date, and two other ways to read the price', 'A$ per share. Uses the live value of each case with other odds.')
    m.head(ws, 4, ['Situation', 'Bear', 'Base', 'Bull', 'Weighted value', 'Buy-more price without the big idea', 'Against price', 'Why'])
    m.WI = []
    for i, (lab, o, why) in enumerate([('Today', None, 'Odds used in the model'), ('Licences arrive by about 9 April 2027', (.12, .58, .30), 'Removes the most likely cause of failure. Delivery, warranty and damages risk remain'), ('Licences refused, or contract taken back', (.75, .25, 0), 'The bond is at risk and follow-on orders in the Gulf are doubtful')]):
        r = 5+i; m.put(ws, r, 1, lab)
        for j, n in enumerate(CASES): m.put(ws, r, 2+j, f'={n}!$D${m.sr["prob"]}' if o is None else o[j], 'p', None if o is None else '0000FF')
        m.put(ws, r, 6, f"=E{r}*(1-{m.G['mos']})", 'px'); m.put(ws, r, 7, f"=E{r}/{m.G['price']}-1", 'p'); m.put(ws, r, 8, why); m.WI.append(r)
    m.put(ws, 9, 1, 'Growth a year needed for ten years at today\'s price', bold=True); m.head(ws, 10, ['Final operating margin', *('' for _ in range(5))])
    for j in range(5):
        C = L(2+j); look = lambda lab, C=C: f'INDEX(ReverseDCF!{C}$1:{C}$90,MATCH("{lab}",ReverseDCF!$A$1:$A$90,0))'
        m.put(ws, 10, 2+j, '='+look('Constant revenue growth'), 'p1'); m.put(ws, 11, 2+j, '='+look('Implied revenue growth per year for 10 years'), 'p'); m.put(ws, 12, 2+j, f"=({look('Implied revenue in year 10')}/{m.ref('Base', 'rev', 'fy', 0)})^(1/10)-1", 'p')
    m.put(ws, 11, 1, 'From sales of the last twelve months (no MARSS)'); m.put(ws, 12, 1, 'From my 2026 sales, same end point')
    x5 = lambda k: m.ref('Base', k, 'fy', 5); s5 = lambda k: f'Base!$D${m.sr[k]}'
    m.put(ws, 14, 1, 'Base case at the peer median multiple in 2031 (exit method only)', bold=True); m.put(ws, 15, 1, 'Peer median EV / EBITDA, after stock pay'); m.put(ws, 15, 2, '=INDEX(Comps!I$1:I$60,MATCH("Peer median",Comps!$A$1:$A$60,0))', 'x')
    m.put(ws, 16, 1, 'Share price in 2031'); m.put(ws, 16, 2, f"=(B15*{x5('ebitda')}+{x5('cash')}-{x5('debt')}+{s5('other_claims')})/{x5('sh')}", 'px'); m.put(ws, 17, 1, 'Yearly return from today'); m.put(ws, 17, 2, f"=(B16/{m.G['price']})^(1/{m.val('Base','y5')})-1", 'p1'); m.put(ws, 18, 1, 'Worth today'); m.put(ws, 18, 2, f"=B16/(1+{s5('wacc')})^{m.val('Base','y5')}", 'px')
    ws.column_dimensions['A'].width = 72; ws.column_dimensions['H'].width = 80
    for c in 'BCDEFG': ws.column_dimensions[c].width = 15
    # case values are computed the same way as on the Valuation tab
    for r in m.WI:
        f = '='+'+'.join(f"{L(2+j)}{r}*({n}!$D${m.sr['w_dcf']}*{m.val(n,'dcf')}+{n}!$D${m.sr['w_exit']}*{m.val(n,'pvexit')}+{n}!$D${m.sr['w_cust']}*{m.val(n,'cust')})" for j, n in enumerate(CASES)); m.put(ws, r, 5, f, 'px', bold=True)

def breakup(m, si):
    c = L(m.col['fy', 2]); x = lambda k: f'{c}{m.pos[k]}'; sc = lambda k: f'$D${m.sr[k]}'
    return f"=MAX(0.01,({sc('bu_x')}*({x('rev')}-{x('rev_kuwait')})+{x('cash')}-{x('debt')}+{sc('other_claims')})/{x('sh')})/(1+{sc('wacc')})^(({c}$5-{m.G['valdate']})/365)"

def multiples(m, ws):
    m.title('Multiples', 'What a buyer pays in 2031 and 2036', 'One formula for every company, fitted on 1,864 past prices: 1.55 x e^(2.4 x growth + 1.5 x (gross margin - 20%) + 1.75 x operating margin). Growth is one third this year and two thirds next year. It explains about a third of the spread, so one multiple can be far off.')
    MJ = json.loads((P/'multiple_inputs.json').read_text()); MI = MJ['cases']; RATIO = peers(P/'industry_peers.csv')[0]; FRAC = .56; FAC = {'Bear': .8, 'Base': 1, 'Bull': 1}; C = [(n, y) for y in (5, 10) for n in CASES]; m.head(ws, 4, ['']+[f'{n} {m.fyl[y]}' for n, y in C]); x = lambda k, n, y: m.ref(n, k, 'fy', y)
    row = lambda r, lab, f, fm, b=False: (m.put(ws, r, 1, lab, bold=b), [m.put(ws, r, 2+i, f(n, y, L(2+i)), fm, bold=b) for i, (n, y) in enumerate(C)])
    row(5, 'Sales growth, this year', lambda n, y, c: f"={x('rev', n, y)}/{x('rev', n, y-1)}-1", 'p'); row(6, 'Sales growth, next year (for 2036 the same year again)', lambda n, y, c: f"={x('rev', n, y+1)}/{x('rev', n, y)}-1" if y == 5 else f'={c}5', 'p')
    row(7, 'Margin after materials, as EOS reports it', lambda n, y, c: f"={x('gp', n, y)}/{x('rev', n, y)}", 'p'); m.put(ws, 8, 1, 'Share of the other costs that is production: staff and half of depreciation (see multiple_inputs.json)'); [m.put(ws, 8, 2+i, FRAC, 'p', '0000FF') for i in range(6)]
    row(9, 'Gross margin on full cost', lambda n, y, c: f"={c}7-{c}8*({x('sga', n, y)}+{x('rnd', n, y)})/{x('rev', n, y)}", 'p', True); row(10, 'Operating margin after stock pay and depreciation, less development put on the balance sheet, plus its write-off', lambda n, y, c: f"=({x('ebit', n, y)}-{x('capex_dev', n, y)}+{x('dep_dev', n, y)})/{x('rev', n, y)}", 'p')
    cl = lambda v, a, b: f'MIN({b},MAX({a},{v}))'
    row(11, 'Middle the formula gives, value over sales', lambda n, y, c: f"=MIN(12,1.55*EXP(2.4*({cl(c+'5', -.2, .6)}+2*{cl(c+'6', -.2, .6)})/3+1.5*({cl(c+'9', .2, .7)}-0.2)+1.75*{cl(c+'10', 0, .3)}))", 'n2', True)
    row(12, 'Share of it used: 0.8 in the bear (a loss-maker with sales above US$100M)', lambda n, y, c: FAC[n], 'n2'); row(13, 'What the rule gives, with the industry ratio to the power one third', lambda n, y, c: f'=MIN(12,{c}11*{c}17^(1/3))*{c}12', 'n2', True); row(17, 'Industry ratio: 17 weapon makers, price over formula, middle', lambda n, y, c: RATIO, 'n2'); row(14, 'Multiple used', lambda n, y, c: '='+(lambda m, n, k: f"{n}!$D${m.sr[k]}")(m, n, 'exit_s5' if y == 5 else 'exit_s10'), 'n2', True)
    row(15, 'Same, on EBITDA before stock pay', lambda n, y, c: f"=IF({x('ebitda_adj', n, y)}>0,{c}14*{x('rev', n, y)}/{x('ebitda_adj', n, y)},0)", 'x'); m.put(ws, 16, 1, 'My own named peers, for the test'); [m.put(ws, 16, 2+i, MI[n]['own_peer_multiple_for_the_test'], 'n2', '0000FF') for i, n in enumerate(CASES)]
    m.checks.append(('Multiples: the rule gives the multiples used', '=MAX('+','.join(f'ABS(Multiples!{c}13-Multiples!{c}14)' for c in 'BCDEFG')+')<0.01')); ws.column_dimensions['A'].width = 74
    for c in 'BCDEFG': ws.column_dimensions[c].width = 14

MI = json.loads((P/'multiple_inputs.json').read_text())['cases']
def config():
    H, src = history(); q = H['Q']['2026-06-30']; date, price = market.close('EOS')
    B = lambda be, ba, bu: {'Bear': be, 'Base': ba, 'Bull': bu}
    gr = lambda x0, g, n=10: [round(x0*(1+g)**i, 2) for i in range(n)]
    ser = []
    def s(k, lab, u, f, v, why, source=JUDG, *seed): ser.append((k, lab, u, f, v, why, source, *seed))
    # ---- weapon stations
    s('rw_book', 'Weapon stations: new orders', '$m', 'm', B([102]+[170, 170, 180, 185, 190, 195, 200, 205, 210, 215], [110]+[290, 320, 350, 380, 410, 440, 470, 495, 520, 545], [115]+[430, 520, 600, 670, 730, 790, 840, 890, 930, 970]),
      ['Gulf rearmament orders pause and Germany picks another supplier for its vehicle programme', 'Orders already announced for 2H26 are 102 (22 + 23 + 57). The last twelve months brought about 370 of weapon station orders, helped by one 190 order from the UAE. I assume 290 in 2027, then growth that slows from 10% to 5%', 'Wins a share of the German vehicle programme (about 700 in total, 2,900 units) and repeat Slinger orders'], 'ASX order announcements listed in data/research.md')
    s('rw_conv', 'Weapon stations: share of opening order book earned in the period', '%', 'p', B([.165, .32]+[.36]*9, [.168, .36, .38]+[.40]*8, [.172, .39, .41]+[.42]*8), 'The order book bridge implies about 81 was earned from July to November. The company aimed to earn 40 to 50% of its December 2025 book in 2026. The 190 Gen5 order is for 2027 and 2028, and the 108 Australian vehicle order runs for several years', BU+' ; '+A('03063231'))
    s('rw_turn', 'Weapon stations: share of new orders earned in the same period', '%', 'p', B([.08]+[.12]*10, [.10, .17]+[.15]*9, [.10, .20]+[.18]*9), 'Upgrade kits (57) are to be mostly delivered within twelve months of December 2026; new weapon stations take longer', KITS)
    # ---- lasers
    s('hl_book', 'Lasers: new orders', '$m', 'm', B([73]+[0, 30, 30, 35, 35, 40, 40, 40, 45, 45], [73]+[40, 110, 130, 150, 170, 185, 200, 215, 225, 235], [73]+[180, 280, 340, 400, 460, 510, 560, 600, 640, 670]),
      ['No second customer. Demonstration and study work only', 'The 73 Dutch scope increase is signed. I assume a small Dutch follow-on in 2027 to 2028 (letter of intent only), then about two systems a year. No order from Korea or the UAE venture is counted', 'The UAE venture and the Dutch follow-on both become firm. The Singapore plant is built for 20 systems a year; this needs about 8 a year by 2036'], HEL)
    s('hl_conv', 'Lasers: share of opening order book earned in the period', '%', 'p', B([.13, .38]+[.45]*9, [.13, .42]+[.48]*9, [.14, .45]+[.50]*9), 'The book fell from 98 to 88 between June and December. Work on the larger scope runs over 2027 and 2028', BU+' ; '+HEL)
    # ---- MARSS excluding Kuwait
    s('ma_book', 'MARSS (excluding Kuwait): new orders', '$m', 'm', B([48]+[70, 80, 90, 95, 100, 105, 110, 115, 120, 125], [50]+[130, 210, 250, 290, 320, 350, 375, 400, 420, 440], [55]+[260, 480, 560, 640, 710, 770, 820, 870, 910, 950]),
      ['A failed Kuwait contract ends its chance of other country-wide work', 'Signed since June: 15 + 8 + 23. MARSS won about 188 in the June quarter, most of it one contract. I assume roughly one country-wide system every two to three years, plus small sites', 'Kuwait works and two neighbours buy the same system'], 'ASX order announcements; '+A('03118338'))
    s('ma_conv', 'MARSS: share of opening order book earned in the period', '%', 'p', B([.42, .42]+[.45]*9, [.47, .45]+[.48]*9, [.50, .50]+[.52]*9), 'The order book bridge implies about 130 was earned from July to November. The £85m contract earns about 70% of its value in 2026 and 2027. Guidance implies 60 to 120 of MARSS revenue in 2H26', DECK+' ; '+BU)
    s('ma_turn', 'MARSS: share of new orders earned in the same period', '%', 'p', B([.08]+[.25]*10, [.10]+[.32]*10, [.12]+[.36]*10), 'Bought-in equipment ships quickly once ordered', JUDG)
    # ---- Kuwait
    s('kw_pct', 'Kuwait: share of contract value earned in the year', '%', 'p', B([0, .06, .05]+[0]*8, [0, .20, .40, .20, .05, .05, .05, .05, 0, 0, 0], [0, .33, .42, .09, .04, .04, .04, .04, 0, 0, 0]),
      ['Export licences for some parts come late or not at all. The customer takes the work back in 2028 and calls the bond', 'The company expects over 80% within 12 to 24 months of 1 December 2026. I have 60% by the end of 2028 and 80% by the end of 2029, about a year slower. Reasons: licences are due by about 9 April 2027, and MARSS had 8 of sales in the first half of 2026. The first contract gave two months from receipt of customer documents, with no fixed date. Since 1 December it is six months from signing and a term of a live contract, so a miss is a breach, not a delay in starting. The company expects cash from the contract to turn positive in mid-2027, but said so on 9 October, before the £74m advance was removed, and has not repeated it', 'On the company\'s own timetable'], KW+' ; '+OUT)
    s('kw_c', 'Kuwait: bought-in equipment and subcontractors, % of revenue', '%', 'p', B([.86]*11, [.76]*11, [.70]*11), ['Rush buying and rework', 'Not disclosed. The company says only "profitable and cash flow positive over its term". The contract includes third-party radars, cameras, interceptors and jammers, so I use less than half the margin of its own products. Weak evidence. One pointer the other way: the MARSS sellers earn 20 cents per euro of orders, up to about €88m on Kuwait (about 145), close to the 164 that I have the whole contract earning. Either the margin is better than 24% or most of its value went to the sellers', 'More of the value is own software'], KW)
    s('kw_dmg', 'Kuwait: damages, bond call and rework', '$m', 'm', B([0, 35, round(BOND+40, 1), 10]+[0]*7, [0, 0, 5, 5]+[0]*7, [0]*11), [f'The £37.1m bond (A${BOND:.0f}m) is called in 2028, plus 85 of rework, late damages and completion cost. Some damages under the contract are uncapped, so this is not the worst case', 'A small allowance for late delivery', 'None'], KW)
    # ---- ATS and Space
    s('at_rev', 'ATS revenue while owned', '$m', 'm', B([0, 11]+gr(24, .04, 9), [0, 13, 38, 48, 58, 68, 78, 87, 95, 102, 108], [0, 15, 50, 75, 105, 140, 175, 205, 230, 250, 265]), ['Stays near today\'s size', 'About €14m (A$23m) in 2026 with €35m of orders taken to date. I assume it is owned for the second half of 2027 only', 'Its software goes onto EOS weapon stations'], OUT)
    s('sp_rev', 'Space revenue', '$m', 'm', B([7]+gr(15, .02), [7.5]+[20, 23, 26, 29, 32, 35, 38, 41, 43, 45], [8]+[24, 32, 40, 48, 56, 64, 72, 78, 84, 90]), 'FY25 was 12.7, 1H26 was 5.1; the order book rose from 16 to 21 with a 9.5 order in October', HY, 12.661)
    # ---- margins on materials
    s('df_c', 'Weapon stations and lasers: materials, % of revenue', '%', 'p', B([.44, .46, .48]+[.49]*8, [.435, .445, .45, .455, .46, .46, .465, .465, .47, .47, .47], [.43, .43, .43, .43, .435, .435, .44, .44, .44, .44, .44]),
      ['Price pressure from Kongsberg and others on a smaller volume', 'Was 55% in FY23, 52% in FY24, 37% in FY25 (helped by a one-off) and 42.5% in 1H26. I let it drift up as customers buy more units and competitors respond', 'More counter-drone systems and kits, which carry software'], HY)
    s('ma_c', 'MARSS: bought-in equipment, % of revenue', '%', 'p', B([.66]*11, [.62, .60, .59, .58]+[.57]*7, [.60, .56, .54]+[.53]*8), 'Not disclosed. Supplier payments jumped to 157 in the September quarter, partly for one large MARSS delivery, against 159 received. That points to a large bought-in share. Weak evidence', Q3)
    s('at_c', 'ATS: materials, % of revenue', '%', 'p', [.40]*11, 'Not disclosed. Mostly software, sold with drones and sensors', JUDG)
    s('sp_c', 'Space: materials, % of revenue', '%', 'p', [.50]*11, 'Not disclosed by segment', JUDG)
    # ---- overhead
    s('opex', 'Overhead: staff, administration, premises (cash, including rent)', '$m', 'm', B([102, 212, 195, 165, 150, 150, 153, 156, 160, 164, 168], [102, 224, 254, 272, 287, 305, 334, 362, 386, 413, 440], [104, 240, 343, 428, 522, 617, 700, 777, 845, 906, 963]),
      ['Management cuts almost a third of overhead from the 2027 peak after Kuwait fails', '1H26 was 84.8 before stock pay, or about 75 without one-offs, with MARSS in for six weeks. The September quarter paid 57.7 for staff, administration, R&D and marketing, a rate of 115 a half; I treat about 5 of that as one-off or capitalised each quarter. 2027 is that rate plus pay rises, half a year of ATS (80 people) and a Kuwait delivery team. About 11 of 2027 and 15 of 2028 is the Kuwait team, which shrinks to 8 in 2029 and 3 after that. The rest grows about half as fast as sales outside Kuwait until 2031. From 2027 to 2031 about 35 cents of each extra dollar of revenue reaches EBITDA. That matches 1H25 to 1H26 once a 12.0 reversal of late-delivery penalties is taken out of 1H25 (29 cents as reported). After 2031 overhead grows about as fast as sales, because the margin is by then at the top of the range for large defence electronics firms', 'Set so that EBITDA before stock pay stops at 18% of sales, about 17% after it. Leonardo DRS earns 13%, L3Harris 18%. A large share of these sales is bought-in equipment, so I do not go higher'], Q3+' ; '+HY)
    s('oneoff', 'One-off costs (deals, integration, regulator, interceptor milestones)', '$m', 'm', B([8, 14, 16, 8]+[0]*7, [8, 10, 5, 3]+[0]*7, [8, 8, 4, 3]+[0]*7), ['Includes a second penalty and legal costs from the disclosure investigation', '1H26 had 10.2 of one-offs. Interceptor milestones are up to 10 over three years. The last regulator penalty was 4', 'No penalty'], HY)
    s('sbc_pct', 'Stock compensation as % of revenue', '%', 'p', [.010]+[.012]*10, 'FY25 1.5%, FY24 1.8%, 1H26 0.6%. Rising with a wider staff base in Europe', HY)
    # ---- capital
    s('capex_core_p', 'Plant and equipment, % of revenue', '%', 'p', B([.085, .035, .03]+[.028]*8, [.085, .045, .035, .033, .032]+[.03]*6, [.085, .050, .042, .038, .035]+[.032]*6), '12.6 in the September quarter alone. Falls once the Singapore, Huntsville and Space plants are fitted out', Q3)
    s('capex_dev_d', 'Capitalised development', '$m', 'm', B([3, 8, 6]+[5]*8, [3, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20], [3, 14, 18, 22, 26, 30, 33, 36, 38, 40, 42]), 'A real cost that IFRS moves off the profit line, so it is charged here as capex. 6.0 in FY25, 11.2 of intangibles in 1H26, 0.7 in the September quarter', HY+' ; '+Q3)
    s('dep_core_r', 'Depreciation rate, plant', '%', 'p', [.26, .24, .22]+[.20]*8, '1H26 charge of 5.6 on a base that doubled in the half', HY)
    s('dep_dev_r', 'Amortisation rate, new capitalised development', '%', 'p', [.10, .15]+[.20]*9, 'Five-year life after launch', AR25)
    s('amort_d', 'Amortisation of intangibles bought or capitalised to date', '$m a year', 'm', [7]+[18, 20, 18, 16, 14, 12, 10, 8, 5, 3], '96 at 30 June 2026 (MARSS technology 52, customer contracts 19, own development 25) plus an assumed 35 for ATS', HY)
    s('cash_yield', 'Interest earned on cash', '%', 'p', [.043, .042, .040, .038, .036]+[.035]*6, 'One-month bank bills 4.82% and a 4.85% overnight rate on 23 December 2026, less money that sits idle in the business. Falls to 3.5% later', 'https://www.rba.gov.au/statistics/tables/csv/f1-data.csv')
    s('px_index', 'Share price path used when shares are issued (multiple of today)', 'x', 'n2', B([1, .782, .349, .223, .187, .191, .197, .202, .208, .214, .221], [1, 1.032, 1.011, 1.043, 1.133, 1.251, 1.33, 1.414, 1.504, 1.599, 1.7], [1, 1.251, 1.603, 2.106, 2.56, 3.015, 3.208, 3.414, 3.633, 3.866, 4.114]), 'Only affects how many shares stock pay and any raise cost. Follows each case\'s own year-5 and year-10 price. Solved again on 26 December 2026', JUDG)
    s('eq_raise', 'Planned share sales', '$m', 'm', B([0]*11, [0, 0, 373.0]+[0]*8, [0, 0, 303.6]+[0]*8), ['None planned. The case is forced to sell at the bottom', 'Past companies had about 1.3 times as many shares after five years. EOS itself went from 139 million in 2021 to 245 million now, 1.76 times. My old count grew only 1.11 times, so it goes to 1.3 (318.5 million). Sold in 2028, when cash is lowest, at the case\'s own price. The money is counted as cash', 'The fastest growers had about 1.2 times. The old count grew 1.10 times. Raised to 1.2 (294.0 million) in the same way'], 'data/processed/multiple_inputs.json ; '+QUOTE)
    for k, lab, v, why in [
        ('ar', 'Receivables and contract assets', B([.36, .38, .35]+[.32]*8, [.32, .33, .30]+[.29]*8, [.32, .30, .27]+[.26]*8), 'June 2026 64% of trailing revenue after a large MARSS billing. Year ends: 43% in 2024, 32% in 2025. December 2026 is set at last year\'s level because MARSS customers had paid by 23 October (free cash went from 133.1 to 204.0) and the company expects another large receipt this quarter. It rises again in 2027 as Kuwait work is done before it is paid for'),
        ('inv', 'Inventory', B([.21, .22, .22]+[.21]*8, [.20, .18, .17]+[.165]*8, [.20, .17, .16]+[.155]*8), 'June 2026 27%; 63% at December 2025 on low sales. Falls with scale and bought-in systems'),
        ('oca', 'Prepayments and extra cash locked behind new bonds', B([.09]+[.10]*10, [.085]*11, [.085]+[.08]*10), 'June 2026 10%. Holds about 5 points for supplier prepayments and 3.5 for the extra cash that new performance bonds lock up. Locked deposits have run at 28 to 32% of revenue, so this assumes government guarantees replace most of it'),
        ('ap', 'Payables', B([.15]+[.14]*10, [.15, .145]+[.14]*9, [.15]+[.145]*10), 'June 2026 20%; 32% at December 2025, 16% at December 2024'),
        ('cl', 'Customer money received in advance', B([.32, .18, .12]+[.11]*8, [.32, .20, .165]+[.15]*8, [.33, .22, .19]+[.17]*8), 'June 2026 65%, boosted by contracts bought with MARSS. The Kuwait advance (£74m) was dropped on 1 December, so this unwinds as those contracts deliver'),
        ('ocl', 'Current provisions and tax', B([.065]+[.055]*10, [.065, .055]+[.05]*9, [.065, .055]+[.05]*9), 'June 2026 10%, mostly leave and warranty')]:
        s(k+'_pct', lab+' as % of revenue', '%', 'p', v, why, HY)
    s('repay_wh', 'Repayment: Soul Patts term loan', '$m', 'm', [0, 0, q['debt']]+[0]*8, 'Matures 28 February 2028. No replacement loan is assumed; if cash is short the model sells shares', HY)
    s('rate_wh', 'Interest rate: Soul Patts term loan', '%', 'p', [.1475]*11, '14.75% average all-in cost', HY)
    s('mkt', 'World counter-drone market', '$m', 'm0', [round(9170/USD/2)]+[round(9170*(29700/9170)**(i/5)/USD) for i in range(1, 6)]+[round(29700*1.08**i/USD) for i in range(1, 6)], 'US$9.17bn in 2026 to US$29.7bn in 2031, then 8% a year (my extension). A paid-report estimate: use for direction only. First column is half a year', 'https://www.marketsandmarkets.com/Market-Reports/counter-cuas-systems-market-4197284.html')

    ph = lambda a, b: [1, a, 1-a, b, 1-b]
    ats_cash, ats_sh = 13/EUR, 8.836648*7.01; plc, dep_net, eo_cash, eo_cost, eo_liab, t3 = 30.0-.8, 147.104-70.195-75, .323, .606, 160.0, 25.0
    acq = ats_cash+dep_net+eo_cash+eo_cost-plc
    qi = lambda k, lab, v, why, so: (k, lab, '$m', 'm', [round(v, 4), 0, 0, 0, 0], why, so)
    qin = [('ph_def', 'Share of annual revenue: weapon stations and lasers', '%', 'p', ph(.45, .48), 'Second half heavier; upgrade kits and Gen5 deliveries build through 2027', JUDG), ('ph_marss', 'Share of annual revenue: MARSS', '%', 'p', ph(.48, .47), 'Even', JUDG),
           ('ph_kuwait', 'Share of annual revenue: Kuwait', '%', 'p', ph(.15, .48), 'Licences are due only in April 2027, so little is earned before mid-year', KW2), ('ph_ats', 'Share of annual revenue: ATS', '%', 'p', ph(0, .47), 'Completes in the first half of 2027', OUT), ('ph_space', 'Share of annual revenue: Space', '%', 'p', ph(.45, .47), 'Second half heavier in FY24 and FY25', HY),
           qi('acq_cash', 'Net cash paid for deals, deposits and earn-out, less placement cash received', acq, f'ATS {ats_cash:.1f} + extra deposits {dep_net:.1f} (76.9 placed in the September quarter less 75 due back) + earn-out cash {eo_cash:.1f} and costs {eo_cost:.1f} - placement {plc:.1f}. ATS closes in 1H27 but is put here so its cash is not counted as free', Q3+' ; '+OUT+' ; '+BU),
           qi('adj_onca', 'Other non-current assets: extra security deposits', dep_net, 'Assumes the 75 release announced on 11 December arrives', Q3+' ; '+BU), qi('adj_intang', 'Intangibles bought with ATS', 35, 'No purchase accounting published; my split', OUT), qi('adj_goodwill', 'Goodwill bought with ATS', ats_cash+ats_sh-35, 'Remainder of the price. ATS\'s own balance sheet is not published', OUT),
           ('adj_oncl', 'MARSS earn-out liability turned into shares', '$m', 'm', [-(eo_liab-t3), -t3, 0, 0, 0], 'Liability of 164.1 at June less 4.1 of tax undertakings. Tranches 1 and 2 were settled in shares in December. My estimate of what tranche 3 has already earned (about €15m, or 25) stays a liability until the test in about May 2027', HY),
           ('adj_equity', 'Equity: earn-out shares, ATS shares, placement, less costs', '$m', 'm', [round(eo_liab-t3-eo_cash-eo_cost+ats_sh+plc, 4), t3, 0, 0, 0], 'Book value of the liability moves to equity. The December shares were worth about 175, so I expect a further paper loss of about 40 in 2H26. It nets to zero in equity and is not in my earnings', HY+' ; '+QUOTE),
           ('adj_shares', 'Shares still to be issued: ATS and MARSS tranche 3', 'm', 'm', [8.836648+5.413403, 0, 0, 0, 0], 'Maximum for both. Counted now so no case hides them', A('03180490')+' ; '+A('03094323'))]
    c = lambda k, lab, u, f, v, why, so=JUDG: (k, lab, u, f, v, why, so)
    dep_left = 147.104-75; oth = lambda h: round(dep_left*h-4.1-7.5, 1)
    scal = [c('prob', 'Probability', '%', 'p', [.30, .48, .22], 'Bear 30%: about 20 points for Kuwait failing and 10 for a cash squeeze or order drought without it. Kuwait: licences for third-party parts are outstanding against a fixed date, missing it would breach a live contract, the customer can take the work back at EOS cost, and MARSS had 8 of sales in 1H26 and has never delivered a job this size. In its favour: the UK government announced the contract itself, the Australian export agency amended its funding ten days after it came into force, and the Dutch and UAE orders cleared their conditions. Bull 22%: needs Kuwait on time and further large wins'),
        c('wacc', 'Discount rate', '%', 'p', .11, 'One point above the usual 10% start for a profitable company: underlying EBITDA was negative in every year from 2022 to 2025, and its own lender charges 14.75%. The Kuwait risk is not counted here, it sits in the bear case. Australian 10-year government yield is 4.67%', 'https://www.rba.gov.au/statistics/tables/csv/f2-data.csv'),
        c('tg', 'Terminal growth', '%', 'p', .03, 'Near long-run inflation in Australia'), c('tm', 'Terminal operating margin', '%', 'p', [.06, .115, .14], 'EBITDA after stock pay: Elbit 12%, Lockheed 12%, Leonardo DRS 13%, L3Harris 18%. A base operating margin of 11.5% is already near the top of that group. Bull 14% is about 17% before depreciation, just under L3Harris', 'Peer pages in shared/data/raw'),
        c('ronic', 'Return on new capital', '%', 'p', [.12, .18, .22], 'Working capital is heavy, plant is light'), c('tax_rate', 'Tax rate', '%', 'p', .30, 'Australian company rate', AR25), c('nol_lim', 'Share of taxable income that losses can offset', '%', 'p', 1, 'No yearly cap in Australia, but a continuity test applies', AR25), c('min_tax', 'Minimum annual cash tax (overseas)', '$m', 'm', 4, '1H26 carried 4.8 of tax despite a loss; 5.9 was paid in FY25', HY),
        c('am_ded', 'Share of amortisation that is tax deductible', '%', 'p', .4, 'Own development (25 of 96) is deductible. A deferred tax liability of 5.8 was booked on MARSS intangibles of 71, and ATS is a share purchase, so most of the bought part is not', HY),
        c('dep_cogs', 'Share of depreciation in cost of revenue', '%', 'p', 0, 'Company reports costs by type; cost of revenue is materials only'), c('am_cogs', 'Share of amortisation in cost of revenue', '%', 'p', 0, 'As above'), c('sbc_cogs', 'Share of stock comp in cost of revenue', '%', 'p', 0, 'As above'), c('sbc_rnd', 'Share of stock comp in R&D', '%', 'p', 0, 'R&D is not disclosed as a line'),
        c('min_cash', 'Minimum cash', '$m', 'm', 60, 'Covenant floor of 35 plus a cushion for cash outside the guarantor group', AR25), c('nol0', 'Opening tax losses', '$m', 'm', 224, 'Unrecognised tax asset on losses of 67.1 divided by 30%, December 2025', AR25),
        c('other_claims', 'Other claims and assets', '$m', 'm', [oth(.45), oth(.80), oth(.95)], f'Deposits still locked after the 75 release ({dep_left:.1f}) at 45% / 80% / 95% of face, less 4.1 of earn-out tax undertakings and 7.5 owed to a UAE venture. In the bear case the US$17.5m offset bond is lost. Leases (15.7) are not deducted because rent is in overhead', Q3+' ; '+HY),
        c('exit_metric', 'Exit multiple basis (1 = EBITDA, 2 = revenue)', '#', 'i', 2, 'The formula for past companies is in sales'), c('exit_eb5', 'Exit EV / EBITDA, year 5', 'x', 'x', [9, 14, 17], 'Not used'), c('exit_eb10', 'Exit EV / EBITDA, year 10', 'x', 'x', [8, 12, 14], 'Not used'),
        c('exit_s5', 'Exit EV / revenue, year 5', 'x', 'x', [MI[n]['y2031']['used_times_sales'] for n in CASES], 'The middle of what past companies with this growth and these margins sold for, from one formula. See the Multiples tab. EOS counts only materials in cost of sales, so 56% of its other costs are added first. Bear: 0.8 of the middle, because EOS loses money on sales above US$100M. Development that EOS puts on its balance sheet, less the write-off of earlier development, comes off the margin. Industry ratio 0.99, from 17 weapon makers', 'screen/frontier/multiples.md section 8 ; shared/scripts/fair_multiple.py'),
        c('exit_s10', 'Exit EV / revenue, year 10', 'x', 'x', [MI[n]['y2036']['used_times_sales'] for n in CASES], 'Same formula with the growth and margins of 2036. It sets only the ten-year price', 'screen/frontier/multiples.md section 8 ; shared/scripts/fair_multiple.py'), c('div_ps', 'Dividends per share', '$', 'n2', 0, 'None assumed'),
        c('bu_x', 'Break-up value, EV / revenue excluding Kuwait (bear, end 2028)', 'x', 'x', .8, 'EM Solutions was sold for 160, about 2x its 2024 revenue, while profitable. A loss-making weapon station maker under lender pressure would get much less', AR25),
        c('w_dcf', 'Weight: DCF', '%', 'p', [.34, .5, .5], 'Bear leans on what could be recovered'), c('w_exit', 'Weight: year-5 exit', '%', 'p', [.33, .5, .5], 'As above'), c('w_cust', 'Weight: break-up value', '%', 'p', [.33, 0, 0], 'Bear only'),
        c('rw_bk0', 'Weapon stations order book, 30 June 2026', '$m', 'm', 507, 'Company', DECK), c('hl_bk0', 'Laser order book, 30 June 2026', '$m', 'm', 98, 'Company', DECK), c('ma_bk0', 'MARSS order book, 30 June 2026', '$m', 'm', 225, 'Company', DECK),
        c('kw_val', 'Kuwait contract value', '$m', 'm', round(KW_VAL, 1), 'GBP 370m at 0.5105. The company rounds to about 700', KW+' ; '+RBA), c('cd_def', 'Share of weapon station and laser revenue that is counter-drone', '%', 'p', .6, 'Not disclosed. Only used for the market share check')]
    rows = ['Weapon stations: order book', Row('rws_o', 'Opening order book', d='={rws_e<}', d0='={s.rw_bk0}'), Row('rws_rev', 'Weapon station revenue', d='={rws_o}*{rw_conv}+{rw_book}*{rw_turn}'), Row('rws_e', 'Closing order book', d='={rws_o}+{rw_book}-{rws_rev}'),
        'Lasers: order book', Row('hel_o', 'Opening order book', d='={hel_e<}', d0='={s.hl_bk0}'), Row('hel_rev', 'Laser revenue', d='={hel_o}*{hl_conv}'), Row('hel_e', 'Closing order book', d='={hel_o}+{hl_book}-{hel_rev}'),
        Row('rev_def_d', 'Weapon stations and lasers revenue', d='={rws_rev}+{hel_rev}', ab='seg_def', bold=True),
        'MARSS excluding Kuwait: order book', Row('mar_o', 'Opening order book', d='={mar_e<}', d0='={s.ma_bk0}'), Row('rev_marss_d', 'MARSS revenue excluding Kuwait', d='={mar_o}*{ma_conv}+{ma_book}*{ma_turn}', bold=True), Row('mar_e', 'Closing order book', d='={mar_o}+{ma_book}-{rev_marss_d}'),
        'Kuwait', Row('rev_kuwait_d', 'Kuwait revenue', d='={s.kw_val}*{kw_pct}', bold=True), Row('kw_cum', 'Share of contract earned to date', '%', 'p', d='={kw_cum<}+{kw_pct}', d0='={kw_pct}'), Row('kw_e', 'Kuwait order book left', d='={s.kw_val}*(1-{kw_cum})'),
        'ATS and Space', Row('rev_ats_d', 'ATS revenue', d='={at_rev}'), Row('rev_space_d', 'Space revenue', d='={sp_rev}', ab='seg_space'),
        'Cross-checks', Row('book_all', 'Order book, all but ATS and Space', d='={rws_e}+{hel_e}+{mar_e}+{kw_e}'), Row('btb', 'New orders over revenue (excluding Kuwait, ATS, Space)', 'x', 'n2', d='=({rw_book}+{hl_book}+{ma_book})/({rev_def_d}+{rev_marss_d})'), Row('cd_rev', 'Counter-drone revenue', d='={s.cd_def}*{rev_def_d}+{rev_marss_d}+{rev_kuwait_d}+{rev_ats_d}'), Row('cd_sh', 'Share of the world counter-drone market', '%', 'p', d='={cd_rev}/{mkt}')]
    for x in rows:
        if not isinstance(x, str): x.agg = None
    costs = [('def', 'Materials, weapon stations and lasers', 'cogs', 'def', 'df_c', None), ('marss', 'Bought-in equipment, MARSS', 'cogs', 'marss', 'ma_c', None), ('kuwait', 'Bought-in equipment, Kuwait', 'cogs', 'kuwait', 'kw_c', None), ('ats', 'Materials, ATS', 'cogs', 'ats', 'at_c', None), ('space', 'Materials, Space', 'cogs', 'space', 'sp_c', None),
             ('ovh', 'Overhead', 'sga', None, None, 'opex'), ('kwd', 'Kuwait damages and rework', 'other', None, None, 'kw_dmg'), ('one', 'One-off costs', 'other', None, None, 'oneoff')]
    return dict(ticker='EOS', name='Electro Optic Systems', cur='AUD', gaap='IFRS (AASB)', ppy=2, stub=1, last_actual='2026-06-30', price=round(price, 2), price_date=date, price_src='ASX close, StockAnalysis daily history, shared/data/raw/px_EOS.json', fy_label=lambda d: f'FY{d:%y}',
        segments=[('def', 'Weapon stations and lasers'), ('marss', 'MARSS, excluding Kuwait'), ('kuwait', 'Kuwait contract'), ('ats', 'ATS'), ('space', 'Space')], hist=H, sources=src,
        ppe_classes=[('core', 'Plant and equipment', 'declining'), ('dev', 'Development capitalised from now on', 'declining')], debt=[('wh', 'Soul Patts term loan (Feb 2028)')],
        globals=[('open_ppe_core', 'Opening plant and equipment', '$m', q['ppe'], 'm', 'Balance sheet 30 Jun 2026', HY), ('open_ppe_dev', 'Opening new development', '$m', 0, 'm', 'Past development sits in intangibles', HY), ('open_debt_wh', 'Opening debt: term loan', '$m', q['debt'], 'm', '70.0 drawn, less costs. The other 30.0 was available only to 28 Nov 2026 and no draw was announced', HY)],
        scalars=scal, series=ser, qinputs=qin, driver_rows=rows, costs=costs,
        shares=dict(basic=[('Shares on issue, 30 June 2026', 216.702162, '2026-06-30', HY), ('Strategic placement, 3 July 2026', 5.0, '2026-07-03', HY), ('MARSS earn-out tranche 1', 5.438759, '2026-12-22', A('03181811')), ('MARSS earn-out tranche 2', 17.850647, '2026-12-24', QUOTE)],
            deal=14.250051, deal_src='ATS up to 8.836648 (closes 1H27) + MARSS tranche 3 up to 5.413403 (tested about 31 May 2027)', options=[('Options at 1.13', 2.754626, 1.13, QUOTE), ('Options at 0.50', .334203, .50, QUOTE), ('Options at 9.01', .257928, 9.01, QUOTE), ('Options at 1.70', .140625, 1.70, QUOTE), ('Options at 4.16', .017429, 4.16, QUOTE), ('Share rights', 1.427751, 0, QUOTE)], converts=[],
            notes=['Shares on issue after today\'s notice: 244,991,568. Many data sites still show about 222 million, which understates market value by about 10%.', 'An employee trust holds about 5.5 million shares that are already in the count and has been used to meet exercises. I do not net it off, so the count is slightly cautious.', 'If ATS lapses the count falls by 8.8 million and cash rises by about 21.']),
        case_story={'Bear': f'Kuwait export licences come late or not at all. In 2028 the customer takes the work back, calls the A${BOND:.0f}m bond and claims damages. Other Gulf buyers wait. EOS cuts almost a third of its overhead and has to sell shares at a low price to repay its lender in February 2028.',
            'Base': 'Kuwait goes ahead about a year slower than the company expects and at a thin margin. Weapon stations grow steadily. The Dutch laser is delivered and leads to about two systems a year. Overhead grows about half as fast as sales outside Kuwait until 2031.',
            'Bull': 'Kuwait is delivered on time and neighbours buy the same system. EOS wins a share of the German vehicle programme, and lasers reach serial production in Singapore.'},
        val_note='DCF and year-5 exit weighted equally (bear: about one third each for DCF, year-5 exit and break-up value). Most value rests on contracts not yet signed.', verdict='Watch', custom_note='Break-up value at end FY28, discounted to today (used in Bear only)', custom_value=breakup, extra_tabs={'OrderBook': orderbook, 'Covenant': covenant, 'SumOfParts': sotp, 'WhatIf': whatif, 'Multiples': multiples, 'Hist8': hist8},
        inputs_note='Periods are half-years. History shows continuing operations; 2H23 still includes EM Solutions because the company never split that half. R&D is not disclosed as a line and sits inside overhead. Cost of revenue is materials only, which is why gross margin looks high against peers.',
        comps_note='Enterprise value and trailing results as published by StockAnalysis. EOS gross margin is margin on materials only, so compare EBITDA and sales multiples, not gross margin.',
        frontier=dict(title='lasers become standard kit', story='Every air base, port and brigade needs a laser against drones, as they once needed radar. EOS becomes one of three or four suppliers in the world and sells its guns and MARSS software around each laser.',
            rev=5900, rev_why='Lasers: 10% of a US$31bn market is US$3.1bn, or A$4.8bn. One research firm puts directed-energy weapons for counter-drone use at US$24.5bn to 29.9bn in 2035 (https://www.marketsandmarketsblog.com/?p=74290); I take the middle and add one year of growth. The same firm puts laser weapons alone at only US$4.5bn (https://www.marketsandmarkets.com/Market-Reports/high-energy-laser-weapons-market-148933520.html). This case needs the big number. Plus A$1.1bn from the rest of the base case',
            margin=.18, margin_why='Judgment, after stock pay. Above Leonardo DRS and Elbit today, helped by volume and software. Karman, a parts maker, earns 26% before depreciation', mult=22, mult_why='Judgment: about 31x after-tax profit for a business still growing. Elbit trades on 37x EBITDA today, which I do not assume lasts',
            my_odds=.05, my_odds_why='Judgment. EOS sold the first 100kW export laser and the Dutch have enlarged the order. Against that: one laser customer in sixteen months, a failed Korean contract, and a rival with about US$920m of laser orders since September, two of them abroad. Success here also needs a market six times larger than the narrow forecast',
            shares=365, shares_why='Base case has about 325m in 2036, with A$373m already raised in 2028. Growing to this size needs roughly A$2bn of plant and working capital; I assume A$1bn is raised in all, so another A$627m from 40m shares at about A$15',
            notes=['AeroVironment is ahead: a US$464.8m US Army production contract in September 2026 (https://www.defensenews.com/industry/2026/09/03/us-army-launches-laser-production-with-465m-contract-award/) and a US$405m Middle East order in November (https://asdnews.com/news/defense/2026/11/11/av-awarded-landmark-405m-international-order-locust-x3-laser-defense-systems; seen in search summaries only, the page refused to open).', 'EOS has one laser customer, the Netherlands, at 100kW, which is more power than the 30kW system the US Army bought.']),
        reverse=dict(m0=-.03, m0_why='Trailing twelve months: underlying EBITDA of 12.1 less 20.1 of depreciation and amortisation, on revenue of 253', s2c=2.5, s2c_why='Revenue per dollar of new plant, development and working capital', margins=[.08, .10, .125, .15, .18], verdict=[
            'At a 12.5% operating margin, about what Lockheed Martin and Elbit earn even before depreciation, sales must grow about a third every year for ten years from the last twelve months, which had no MARSS sales. From my 2026 figure it is about 27% a year (see the WhatIf tab). Either way sales must pass 4 billion.',
            'My bull case, with Kuwait on time, a German win and serial lasers, grows about 27% a year on this measure and ends at a 13% margin. It is worth more than this test suggests because its growth and its margin both come early.',
            'The order book makes the first two years believable. The other eight need contracts that do not exist yet. The price is not absurd for a winner. It sits a little under half way from my base value to my bull value.']),
        peers=market.peers(['KTOS', 'AVAV', 'DRS', 'ESLT', 'MRCY', 'KRMN', 'ONDS', 'RCAT', 'LHX', 'LMT', 'GD', 'HII']), comp_gp=145.2, comp_ebitda=12.1, comp_src='Trailing twelve months to 30 June 2026: revenue 253.2 less materials 108.0; company underlying EBITDA -9.5 + 21.6. MARSS was in for six weeks and booked no revenue',
        guidance=[('Revenue', 'H2 FY26', 191.2, 231.2, 212.0, '{rev@fq0}', 'm', 'Full-year guidance less 168.8 reported. The order book bridge implies the company was already near the top by 1 December', DECK),
            ('Revenue', 'FY26', 360, 400, 380.8, '{rev@fy0}', 'm', 'Near the top for the reason above', DECK+' ; '+CONS), ('Revenue', 'FY27', 500, 700, 651.3, '{rev@fy1}', 'm', 'Consensus needs Kuwait to run close to the company timetable. I assume 20% of it is earned in 2027', OUT+' ; '+CONS),
            ('Earnings per share before earn-out loss', 'FY26', None, None, .05, '({ni@fy0}+34.038)/{sh@fy0}', 'px', 'MARSS second-half margin and higher overhead. I add back the 34.0 first-half earn-out loss', CONS), ('Earnings per share', 'FY27', None, None, .17, '{eps@fy1}', 'px', 'Similar sales, but I charge the overhead rate seen in the September quarter and a lower margin on bought-in systems', CONS),
            ('EBITDA, company definition', 'H2 FY26', None, None, None, '{ebitda@fq0}+3.25+{c_one@fq0}', 'm', 'The February test. First half was 21.6. My figure is low because overhead steps up to the September quarter rate and MARSS equipment carries a thin margin. Above about 20 my overhead is too high', Q3),
            ('EBITDA, company definition', 'FY27', None, None, None, '{ebitda@fy1}+6.5+{c_one@fy1}', 'm', 'Adds back rent and one-offs so it can be compared with reports. The company gives no EBITDA range and calls it highly sensitive to revenue', OUT)],
        unit_econ=[('Margin after materials: weapon stations and lasers', 'p', '1-{df_c}'), ('Margin after bought-in equipment: MARSS', 'p', '1-{ma_c}'), ('Margin after bought-in equipment: Kuwait', 'p', '1-{kw_c}'), ('Overhead as % of revenue', 'p', '{opex}/{rev_d}'), ('Order book, year end', 'm0', '{book_all}'), ('New orders over revenue', 'n2', '{btb}'), ('Share of world counter-drone market', 'p', '{cd_sh}')],
        hist_kpis=[('k_bk', 'Order book, unconditional, excluding EM Solutions', 'm'), ('k_ue', 'Underlying EBITDA, company definition', 'm'), ('k_dep', 'Security deposits (locked cash, inside other non-current assets)', 'm'), ('k_nta', 'Equity less goodwill and intangibles', 'm'), ('k_fv', 'Earn-out revaluation loss (inside other operating items)', 'm'), ('k_nig', 'Net result including discontinued operations', 'm')],
        summary_notes=['One contract (Kuwait) is about half the order book. Its export licences are due about 9 April 2027.', 'ATS and the last MARSS shares are counted as if already issued.'])
