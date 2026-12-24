"""MP Materials (MP) model configuration. All money in US$ millions. Sources: data/research.md, data/processed/facts.csv, shared/data/raw/facts_MP.json"""
import csv, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'shared/scripts'))
from modelkit import Row, CASES, L
from std import standard
import market
P = Path(__file__).parent/'data/processed'
FACT = {r['id']: r for r in csv.DictReader(open(P/'facts.csv'))}
fv = lambda k: float(FACT[k]['value'])
SEC = 'https://www.sec.gov/Archives/edgar/data/1801368/'
S10Q = SEC+'000180136826000057/mp-20260930.htm'; R27 = SEC+'000180136826000057/R27.htm'; R10 = SEC+'000180136826000057/R10.htm'; R24 = SEC+'000180136826000057/R24.htm'; R25 = SEC+'000180136826000057/R25.htm'; R19 = SEC+'000180136826000057/R19.htm'; R22 = SEC+'000180136826000057/R22.htm'
K10 = SEC+'000180136826000008/mp-20251231.htm'; ER = SEC+'000180136826000056/mpmcq32026er.htm'
PPA = SEC+'000119312525157310/d43796dex106.htm'; OFF = SEC+'000119312525157310/d43796dex105.htm'; TA = SEC+'000119312525157310/d43796dex101.htm'; DECK = SEC+'000119312525157310/d43796dex992.htm'
CALL = 'Q3 2026 call, 6 Nov 2026 (secondary transcript): https://www.fool.com/earnings/call-transcripts/2026/11/06/mp-materials-mp-q3-2026-earnings-call-transcript/'
CONF = 'D.A. Davidson conference, 9 Nov 2026 (secondary): https://in.investing.com/news/stock-market-news/mp-materials-at-da-davidson-scaling-rare-earths-magnets-and-costs-93CH-5691576'
JUDG = 'Judgment'

def history():
    q = {'2024-09-30': 'Q324', '2024-12-31': 'Q424', '2025-03-31': 'Q125', '2025-06-30': 'Q225', '2025-09-30': 'Q325', '2025-12-31': 'Q425', '2026-03-31': 'Q126', '2026-06-30': 'Q226', '2026-09-30': 'Q326'}
    a = {'2023-12-31': 'FY2023', '2024-12-31': 'FY2024', '2025-12-31': 'FY2025'}
    g = lambda k: float(FACT[k]['value']) if k in FACT else 0.0
    H, src = standard('MP', {'cogs': ['CostOfGoodsAndServiceExcludingDepreciationDepletionAndAmortization']})
    H['A'] = {e: v for e, v in H['A'].items() if e in a}; H['Q'] = {e: v for e, v in H['Q'].items() if e in q}
    # FY2023 and FY2024: NdPr revenue = tonnes sold x realized price from the releases (10 t x 70; 1,142 t x 51); the rest falls in other
    for fr, d in (('Q', q), ('A', a)):
        for e, t in d.items():
            o = H[fr][e]; mag = (g(f'rev_magnetics_{t}')+g(f'rev_elim_{t}'))/1e3
            if fr == 'Q': nd = g(f'rev_ndpr_{t}')/1e3
            else: nd = {'FY2023': g('ndpr_sales_FY2023')*g('ndpr_price_FY2023')/1e3, 'FY2024': None, 'FY2025': sum(g(f'rev_ndpr_{x}') for x in ('Q125', 'Q225', 'Q325', 'Q425'))/1e3}[t]
            if nd is None: nd = g('ndpr_sales_FY2024')*g('ndpr_price_FY2024')/1e3
            o['seg_ndpr'] = nd; o['seg_mag'] = mag; o['seg_tenx'] = 0.0; o['seg_other'] = o['rev']-nd-mag
            # DD&A sits on its own line in the filing; it is moved into cost of revenue so history and forecast use the same definition
            o['cogs'] += o['da']; o['other_opex'] -= o['da']
            o['k_ppa'] = g(f'ppa_income_{t}')/1e3; o['k_t'] = g(f'ndpr_sales_{t}'); o['k_p'] = g(f'ndpr_prod_{t}'); o['k_eb'] = g(f'ebitda_adj_{t}')/1e3
    # price protection upfront asset is a contract right that amortizes: shown with intangibles. The September 2025 balance was not found, so that quarter leaves it in other non-current assets
    for fr, e, v in (('Q', '2025-12-31', 209.668), ('A', '2025-12-31', 209.668), ('Q', '2026-03-31', 198.503), ('Q', '2026-06-30', 187.544), ('Q', '2026-09-30', 176.759)):
        H[fr][e]['intang'] += v; H[fr][e]['onca'] -= v
        src.append(('Price protection upfront asset (moved to intangibles)', fr, e, v*1e6, 'Balance sheet line', '10-Q / 8-K / 10-K', R10, '2026-11'))
    src = [s for s in src if (s[1] == 'A' and s[2] in a) or (s[1] == 'Q' and s[2] in q)]
    for r in FACT.values(): src.append((r['description'], '', r['period_or_asof'], r['value']+' '+r['unit'], r['id'], r['type'], r['source_url'], '2026-12-24'))
    return H, src

YR = lambda m, n, k, y0, y1: f"{n}!{L(m.col['fy', y0])}{m.R[k]}:{L(m.col['fy', y1])}{m.R[k]}"
def floor_tab(m, ws):
    """Value with and without the price floor, and with the benchmark including or excluding China's 13% VAT. All live."""
    m.title('Floor', 'What is the government price floor worth, and does the VAT question matter?', 'Live. Adjusts each scenario value for the change in NdPr money received (after tax), in the DCF, in the year-5 exit and in cash. Share count is held at the scenario level. The bear loses the floor by event in 2029-30, so "no floor" there removes only the first years.')
    m.head(ws, 4, ['Value per share', *CASES, 'Weighted', 'What it means'])
    cfg = [('As modelled: floor paid; benchmark at today\'s ratio to the China quote', None, 1, 'Ratio 0.92: guided 100 against a quote near 108.7 (one-quarter lag)'), ('No floor at all, same market prices', None, 0, 'Removes floor payments and the 30% upside share'),
           ('VAT stays in the price: benchmark = full China quote, floor paid', 'in', 1, 'MP receives the full quoted price; floor pays less, but MP keeps more'), ('VAT stays in the price, no floor', 'in', 0, ''),
           ('VAT stripped out: benchmark = quote / 1.13, floor paid', 'ou', 1, 'MP receives less from customers; the floor pays more'), ('VAT stripped out, no floor', 'ou', 0, 'Worst mix: low realised price and no protection'),
           ('China NdPr price 10 dollars higher from 2027', 'hi', 1, 'Below 110 the floor takes back most of the gain until 2035'), ('China NdPr price 10 dollars lower from 2027', 'lo', 1, 'The floor cushions this until 2035, not after'),
           ('Mine cost 5 dollars a kg lower from 2028', 'cl', 1, 'All of it goes to profit'), ('Mine cost 5 dollars a kg higher from 2028', 'ch', 1, '')]
    base = 19
    for j, (lab, *_ , why) in enumerate(cfg): m.put(ws, 5+j, 1, lab, bold=j < 2); m.put(ws, 5+j, 6, why, italic=True)
    for i, n in enumerate(CASES):
        C = L(2+i); s = lambda k: f'{n}!$D${m.sr[k]}'; at = lambda k, y: m.ref(n, k, 'fy', y); V = lambda k: m.val(n, k)
        r = base; m.head(ws, base-1, ['Workings', *CASES]) if i == 0 else None
        def line(lab, f, fmt='m', color=None):
            nonlocal r; r += 1
            if i == 0: m.put(ws, r, 1, lab)
            m.put(ws, r, 2+i, f, fmt, color); return f'{C}{r}'
        tx = f"(1-{s('tax_rate')})"; disc = f"1/(1+{s('wacc')})^{YR(m, n, 'dty', 0, 10)}"
        tx5 = line('10X EBITDA (guarantee plus upside) in FY31', f"={at('tx_eb', 5)}")
        core = line('EBITDA in FY31 excluding floor payments and 10X', f"=MAX(0,{at('ebitda_adj', 5)}-{at('ppa_d', 5)}-{at('tx_eb', 5)})")
        cap = line('Value of all cash after year 10 per dollar of year-10 after-tax profit', f"={V('pvtv')}/{V('tnopat')}", 'x')
        rem = lambda k: f"SUMPRODUCT({YR(m, n, k, 6, 10)},1/(1+{s('wacc')})^({YR(m, n, 'dty', 6, 10)}-{at('dty', 5)}-0.5))*{tx}"
        ev5 = lambda pp, dp: f"({s('mx_core')}*MAX(0,{at('ebitda_adj', 5)}-{at('ppa_d', 5)}-{at('tx_eb', 5)}+{dp})+{s('mx_tx')}*{tx5}+{pp})"
        r0 = line('Floor payments left after FY31, present value at FY31', '='+rem('ppa_d'))
        b5 = line('Year-5 enterprise value, sum of three parts', '='+ev5(r0, '0'), 'm0')
        bl = line('Blended year-5 multiple of total EBITDA (feeds Inputs)', f"=IF({at('ebitda_adj', 5)}>1,{b5}/{at('ebitda_adj', 5)},0)", 'x')
        inp = m.sheets['Inputs'].cell(m.S['exit_eb5'], 5+i); m.put('Inputs', m.S['exit_eb5'], 5+i, f'=Floor!{bl}', 'x')
        m.put(ws, 5, 2+i, '='+V('val'), 'px', bold=True)
        for j, (lab, k, on, _) in enumerate(cfg[1:]):
            pp = 'ppa_'+k if k else 'ppa_d'; dp = 'dp_'+k if k else None
            tot = lambda k_, y0, y1, w: f"SUMPRODUCT({YR(m, n, k_, y0, y1)},{w})" if w else f"SUM({YR(m, n, k_, y0, y1)})"
            D = lambda y0, y1, w='': '('+(tot(dp, y0, y1, w) if dp else '0')+f"+{on}*{tot(pp, y0, y1, w)}-{tot('ppa_d', y0, y1, w)})*{tx}"
            pv = line(f'Run {j+1}: change in present value of cash. {lab}', f"={D(0, 10, disc)}" + (f"+{at(dp, 10)}*{tx}*{cap}" if dp else ''))
            c5 = line(f'Run {j+1}: change in cash by FY31', f'={D(0, 5)}')
            e5 = line(f'Run {j+1}: change in year-5 enterprise value', '='+ev5(f"{on}*{rem(pp)}", at(dp, 5) if dp else '0')+f'-{b5}')
            x5 = f"MAX(0.01,{V('p5')}+({c5}+{e5})/{at('sh', 5)})/(1+{s('wacc')})^{V('y5')}"
            bk = f"MAX(0,BreakUp!{C}11+{D(0, 3)})/{at('sh', 3)}/(1+{s('wacc')})^BreakUp!{C}13"
            m.put(ws, 6+j, 2+i, f"=MAX(0,{s('w_cust')}*{bk}+{s('w_dcf')}*MAX(0,{V('dcf')}+{pv}/{V('dsh')})+{s('w_exit')}*{x5})", 'px', bold=j == 0)
    pw = [f"{n}!$D${m.sr['prob']}" for n in CASES]
    for j in range(10): m.put(ws, 5+j, 5, f"={pw[0]}*B{5+j}+{pw[1]}*C{5+j}+{pw[2]}*D{5+j}", 'px', bold=j < 2)
    m.put(ws, 16, 1, 'Reading it: the VAT question changes who pays MP, and matters for value mainly when the floor is not there or when the quoted price goes well above 110.', italic=True)
    ws.column_dimensions['A'].width = 92; ws.column_dimensions['F'].width = 80
    for c in 'BCDE': ws.column_dimensions[c].width = 13

def brk_tab(m, ws):
    m.title('BreakUp', 'What is left for shareholders if the plants are sold at the end of FY29?', 'Live. This is the bear valuation. Shown for the other cases for information. Claims are taken at face value and rank ahead of the shares.')
    m.head(ws, 4, ['US$ millions', *CASES, 'Note'])
    labs = ['Book value of plant at end FY29', 'Share of book a buyer pays', 'Cash at end FY29', 'Debt and preferred at end FY29', 'Samarium loan: face value above carrying value', 'Other claims', 'Left for shareholders', 'Shares (m)', 'Years from today', 'Value per share today', 'If plant fetches 50% of book', 'If plant fetches 100% of book']
    notes = ['', 'Judgment', 'Bear: after an emergency share sale to stay at minimum cash', 'Notes at face in bear and base, preferred with its unpaid dividend, samarium loan, plant borrowing. Bull converts in 2030', '150 owed against 88 carried', 'Equipment notes and clean-up (bull: capped call)', '', '', '', '', '', '']
    for j, (a, b) in enumerate(zip(labs, notes)): m.put(ws, 5+j, 1, a, bold=j in (6, 9)); m.put(ws, 5+j, 5, b, italic=True)
    for i, n in enumerate(CASES):
        C = L(2+i); s = lambda k: f'{n}!$D${m.sr[k]}'; at = lambda k: m.ref(n, k, 'fy', 3)
        fs = [f"={at('ppe')}", f"={s('bk_rec')}", f"={at('cash')}", f"=-{at('debt')}", '=-(150-87.99)', f"={s('other_claims')}", f'={C}5*{C}6+SUM({C}7:{C}10)', f"={at('sh')}", f"={at('dty')}+0.5", f"=MAX(0,{C}11)/{C}12/(1+{s('wacc')})^{C}13"]
        for j, f in enumerate(fs): m.put(ws, 5+j, 2+i, f, ['m0', 'p', 'm0', 'm0', 'm0', 'm0', 'm0', 'm', 'n1', 'px'][j], bold=j in (6, 9))
        for j, x in ((10, .5), (11, 1)): m.put(ws, 5+j, 2+i, f"=MAX(0,{C}5*{x}+SUM({C}7:{C}10))/{C}12/(1+{s('wacc')})^{C}13", 'px')
    ws.column_dimensions['A'].width = 50; ws.column_dimensions['E'].width = 90
    for c in 'BCD': ws.column_dimensions[c].width = 13

def tenx_tab(m, ws):
    m.title('TenX', 'The 10X magnet plant on its own: does the guarantee pay for the plant?', 'After-tax present value at the valuation date, using my capex and ramp. Terminal value: 5x final-year EBITDA after the ten-year contract (judgment). NdPr margin is not counted here because the tonnes would earn the floor or market price anyway.')
    m.head(ws, 4, ['US$ millions', *CASES, 'Note'])
    labs = ['Present value of 10X EBITDA after tax, to FY36', 'Present value of tax saved by depreciation', 'Present value of capex still to spend', 'Present value of 10X after FY36', 'Net present value of finishing 10X', 'Per diluted share', 'EBITDA in FY33 / total cost of plant']
    notes = ['Guarantee is 140 in 2025 dollars, up 2% a year, prorated while the plant ramps', 'Straight line over 20 years from FY29, a simplification', 'About 200 already spent (land 80 plus my estimate of early works) is left out: it is gone either way', 'Contract runs ten years from first commercial output', 'Positive means finishing adds value; it is small against the market value', '', 'Return before tax on the guaranteed minimum']
    for j, (a, b) in enumerate(zip(labs, notes)): m.put(ws, 5+j, 1, a, bold=j in (4, 5)); m.put(ws, 5+j, 5, b, italic=True)
    for i, n in enumerate(CASES):
        C = L(2+i); s = lambda k: f'{n}!$D${m.sr[k]}'; d = f"1/(1+{s('wacc')})^{YR(m, n, 'dty', 0, 10)}"; tx = f"(1-{s('tax_rate')})"
        m.put(ws, 5, 2+i, f"=SUMPRODUCT({YR(m, n, 'tx_eb', 0, 10)},{d})*{tx}", 'm0'); m.put(ws, 6, 2+i, f"=(200+SUM({YR(m, n, 'capex_tenx_d', 0, 4)}))/20*{s('tax_rate')}*SUMPRODUCT(1/(1+{s('wacc')})^{YR(m, n, 'dty', 3, 10)})", 'm0')
        m.put(ws, 7, 2+i, f"=-SUMPRODUCT({YR(m, n, 'capex_tenx_d', 0, 10)},{d})", 'm0'); m.put(ws, 8, 2+i, f"=5*{m.ref(n, 'tx_eb', 'fy', 10)}*{tx}/(1+{s('wacc')})^{m.ref(n, 'dty', 'fy', 10)}", 'm0')
        m.put(ws, 9, 2+i, f'=SUM({C}5:{C}8)', 'm0', bold=True); m.put(ws, 10, 2+i, f"={C}9/{m.named['sh_fd']}", 'px', bold=True); m.put(ws, 11, 2+i, f"={m.ref(n, 'tx_eb', 'fy', 7)}/(200+SUM({YR(m, n, 'capex_tenx_d', 0, 4)}))", 'p')
    ws.column_dimensions['A'].width = 56; ws.column_dimensions['E'].width = 90
    for c in 'BCD': ws.column_dimensions[c].width = 13

def dil_tab(m, ws):
    m.title('Dilution', 'Every claim on the shares, with the cash or debt that goes with it', 'Two ways to count. "If converted" is the headline 37%: warrant holders pay cash. The model uses the treasury stock method for the warrant, so the cash is netted into fewer shares.')
    m.head(ws, 4, ['Security', 'Shares if converted (m)', 'Price that matters', 'Counted at current price (m)', 'Matching money ($m)', 'What happens to the money'])
    px = m.G['price']
    rows = [('Common shares, 30 Oct 2026', 178.267976, None, '=B5', None, 'Cover page of the 10-Q'), ('Unvested stock units (RSU and PSU)', 2.152845, None, '=B6', None, 'No cash'),
            ('2030 convertible notes', 39.683215, 21.74, f'=IF({px}>C7,B7,0)', 862.793, 'Debt of this amount disappears on conversion. Below 21.74 it must be repaid on 1 March 2030'),
            ('Government preferred', 13.320013, 435.58/13.320013, f'=IF({px}>C8,B8,0)', 435.58, 'Contract conversion price is 30.03 on 400. With the 7% paid-in-kind dividend the claim is now 435.6, so converting only beats holding above this price'),
            ('Government warrant', 11.201659, 30.03, f'=IF({px}>C9,B9*(1-C9/{px}),0)', '=B9*C9', 'Cash received if exercised for cash (it can also be net settled)')]
    for j, x in enumerate(rows):
        for k, v in enumerate(x):
            if v is not None: m.put(ws, 5+j, 1+k, v, [None, '#,##0.000', 'px', '#,##0.000', 'm', None][k], '0000FF' if isinstance(v, float) else None)
    m.put(ws, 10, 1, 'Total', bold=True); m.put(ws, 10, 2, '=SUM(B5:B9)', '#,##0.000', bold=True); m.put(ws, 10, 4, '=SUM(D5:D9)', '#,##0.000', bold=True); m.put(ws, 11, 1, 'Increase over common shares'); m.put(ws, 11, 2, '=B10/B5-1', 'p'); m.put(ws, 11, 4, '=D10/D5-1', 'p')
    m.put(ws, 12, 1, 'Difference to model share count (must be zero)'); m.put(ws, 12, 4, f"=ROUND(D10-{m.named['sh_fd']},3)", 'n3'); m.checks.append(('Dilution tab ties to the share count used in valuation', f"=ABS(Dilution!D12)<0.01")); m.checks.append(('If-converted total ties to filing (244,625,708)', '=ABS(Dilution!B10-244.625708)<0.001'))
    m.put(ws, 14, 1, 'Offset not in the count: the capped call. It covers 34.4m shares from 21.74 to 31.06 and pays the company up to 320.6 in March 2030. The model carries a part of that as an asset (other claims).', italic=True)
    ws.column_dimensions['A'].width = 46; ws.column_dimensions['F'].width = 100
    for c in 'BCDE': ws.column_dimensions[c].width = 17

def config():
    H, src = history(); q = H['Q']['2026-09-30']; date, price = market.close('MP')
    B = lambda be, ba, bu: {'Bear': be, 'Base': ba, 'Bull': bu}
    gr = lambda x0, g, n=10: [round(x0*(1+g)**i, 2) for i in range(n)]
    ser = []
    def s(k, lab, u, f, v, why, source=JUDG, *seed): ser.append((k, lab, u, f, v, why, source, *seed))
    # ---- NdPr
    s('np_t', 'NdPr tonnes made and sold (oxide equivalent, incl. tonnes used in own magnets)', 't', 'n0', B([950, 4250, 4400, 4600, 4700, 4700, 4700, 4700, 4700, 4700, 4700], [1000, 4950, 5600, 5950, 6100, 6250, 6400, 6550, 6700, 6800, 6800], [1000, 5300, 6050, 6400, 6900, 7400, 7900, 8300, 8500, 8500, 8500]),
      ['Ramp stalls near today\'s rate. The plant has peaked at 450 t a month and the end-2026 target of about 6,000 t a year was missed', 'Guidance is "above 5,000 t" for 2027 with 500 t a month only in the second half. I sit a little under, because the last volume target was missed. Design capacity is 6,075 t; slow creep after that, because the mine already digs more than the refinery can treat', 'Design rate in 2028, then an expansion on 60,000 t of ore concentrate a year. Needs the extra capex shown below'], CALL+' ; '+K10, 1994)
    s('np_q', 'NdPr oxide price quoted in China, including 13% VAT', '$/kg', 'n1', B([105, 88, 74, 66, 64, 68, 74, 80, 84, 87, 89], [108.7, 108, 104, 101, 100, 102, 105, 108, 111, 114, 117], [110, 124, 140, 153, 160, 163, 166, 169, 172, 175, 178]),
      ['Chinese supply grows 8% in 2027 (SMM), the truce holds, and prices fall back below the 2025 average of 73. They recover from 2031 because low prices shut mines. 2024 averaged 56', 'About 110 today. SMM sees the market loosening in 2027; Goldman and Canaccord see deficits to 2028-30. I let it drift down to 100, then rise about 2.7% a year. Realised, that is close to the 90 long-run price Jefferies uses', 'Deficits through 2030 as Goldman expects, plus export curbs. The 10-K reserve test uses 134 and the July 2025 deck shows profit at 200'], 'See data/research.md section I', 73)
    s('fl_on', 'Share of floor payments the government actually makes', '%', 'p', B([1, 1, 1, .5]+[0]*7, [1]*10+[0], [1]*10+[0]), ['A new administration or Congress stops funding in 2029, when low prices make the floor cost over 200 a year. The contract says money beyond FY2025 is "not presently available"', 'Contract honoured to its end on 31 December 2035. MP reports every payment received so far', 'As base'], TA+' ; '+PPA)
    s('up_on', '30% upside share to the government in force (1 = yes)', '#', 'i', B([0]*11, [0]*6+[1]*4+[0], [0]*5+[1]*5+[0]), 'Starts only once 10X can make 7,000 t in a year', PPA)
    s('np_f', 'Mountain Pass fixed cash cost', '$m', 'm', B([47, 198, 195, 180, 168]+gr(165, .025, 6), [47, 195, 200, 205, 210]+gr(216, .025, 6), [47, 195, 203, 212, 224]+gr(236, .03, 6)),
      ['Costs are cut once losses mount', 'Split of fixed and variable is not disclosed. Cash cost per kg sold was about 67 in 2025 Q4 and in every 2026 quarter, so operating leverage has not shown up yet. I put about 70% as fixed', 'Larger site'], 'Fitted to segment cost of sales: '+R27)
    s('np_v', 'Mountain Pass variable cash cost', '$/kg', 'n1', B([22, 23, 23.5, 24, 24.6]+gr(25.2, .025, 6), [20, 21, 19.5, 19.5, 20]+gr(20.5, .025, 6), [20, 20, 17, 16.5, 16.8]+gr(17.2, .025, 6)),
      ['Own reagent plant (chlor-alkali) disappoints', 'Reagents, power, packaging, metal making. First train of the chlor-alkali plant is due about Q1 2027 and should lower reagent cost from 2028', 'Reagent plant and recycling work as hoped. Unit cost gets near the level the July 2025 deck needs'], JUDG+'; timing from '+CALL)
    s('np_s', 'Materials overhead (cash)', '$m', 'm', B([12.5, 50, 48, 40, 35]+gr(35, .025, 6), [12.5, 50, 52, 54, 55]+gr(56.5, .025, 6), [12.5, 51, 55, 59, 63]+gr(66, .03, 6)), 'Q3 26 was 12.1 plus 1.5 of other items', R27)
    s('tc_lost', 'Share of 45X production credit that has gone', '%', 'p', [0]*5+[.25, .5, .75, 1, 1, 1], 'Credit for critical minerals steps down to 75% in 2031, 50% in 2032, 25% in 2033, nothing from 2034 (secondary source)', 'Congressional Research Service via data/research.md')
    # ---- Magnets
    s('mg_pre', 'Precursor revenue from GM, net of own NdPr', '$m', 'm', B([12, 18, 4]+[0]*8, [12, 20, 5]+[0]*8, [12, 20, 5]+[0]*8), 'Q3 26 was 18.6 less 4.5 of own NdPr. Mostly a draw-down of cash GM paid in advance: 27.6 is left. Falls away as finished magnets start', S10Q)
    s('mg_t', 'Magnets sold from Independence', 't', 'n0', B([5, 120, 400, 700, 900]+[1000]*6, [10, 280, 950, 1650, 2250, 2650, 2850, 3000, 3000, 3000, 3000], [15, 450, 1400, 2300, 2900, 3000, 3300, 3600, 3900, 4000, 4000]), ['Yields stay low and expansion beyond phase one is dropped', 'Phase one is 1,000 t, target 3,000 t. First GM magnets ship in Q4 26, Apple from mid 2027. MP has never made magnets at volume', 'Faster ramp and a further line'], CALL)
    s('mg_c', 'Magnet conversion cost, excluding own NdPr (cash)', '$/kg', 'n1', B([70, 75, 70, 66]+gr(65, .025, 7), [70, 68, 60, 57]+gr(56, .02, 7), [70, 64, 56, 53]+gr(52, .02, 7)), 'No disclosure. Other metals, heavies, labour, power, yield loss. Weak evidence; most of it is passed through to customers', JUDG)
    s('mg_m', 'Magnet profit per kg over conversion cost, before overhead', '$/kg', 'n1', B([0, -10, 5]+[12]*8, [0, 8, 24, 32, 36]+gr(37, .02, 6), [0, 18, 40, 50, 55]+gr(57, .02, 6)), ['Western oversupply of magnet capacity', 'The government guarantee at 10X is worth 20 a kg and the company\'s own illustration for 10X is 57. I use about the middle of that range. Management says 2027 is modest and 2028 is the first full year', 'Close to the company illustration'], OFF+' ; '+DECK)
    s('mg_s', 'Magnetics overhead (cash)', '$m', 'm', B([4.8, 20, 18, 14]+gr(12, .025, 7), [4.8, 20, 23, 26, 28]+gr(29, .025, 6), [4.8, 21, 26, 31, 35]+gr(37, .025, 6)), 'Q3 26 was 4.5 plus 1.0 of other items', R27)
    # ---- 10X
    s('tx_t', '10X magnets made', 't', 'n0', B([0]*5+[800, 2000]+[2500]*4, [0]*3+[1200, 3800, 6000]+[7000]*5, [0]*3+[2000, 5500]+[7000]*6), ['Work stops in 2029 when funding stops. One smaller line is finished later with private customers', 'Commissioning is guided for late 2028; I use 2029 for the first sales and three years to full output. MP has not built a plant this size', 'On time, two and a half years to full output'], CALL)
    s('tx_c', '10X production cost paid by the government, excluding NdPr', '$/kg', 'n1', gr(56, .02, 11), 'Passed through at cost, so it lifts revenue but not profit. Schedule 1.02 (cost definition) is not in the public text I could read', OFF)
    s('tx_g', 'Share of the 10X guarantee that is paid', '%', 'p', B([1]*3+[0]*8, [1]*11, [1]*11), ['Not funded. MP can sue for limited lost profits; no recovery is assumed', 'At least 140 a year in 2025 dollars, up 2% a year, prorated by capacity while ramping', 'As base'], OFF)
    s('tx_u', '10X profit above the guarantee kept by MP', '$m', 'm', B([0]*5+[4, 16]+[22]*4, [0]*6+[15, 25, 35, 35, 35], [0]*4+[20, 60, 90]+[115]*4), ['About 9 a kg on commercial sales', 'The company illustration has MP keeping 115 above the guarantee, but only if magnets are resold to others at high prices. I give it about a third of that', 'Company illustration (MP share 255 of 400) reached in 2033'], DECK)
    # ---- Heavies and other
    s('hv_t', 'Dysprosium and terbium sold to outsiders', 't', 'n0', B([0, 3, 8, 12]+[15]*7, [0, 5, 20, 40, 55, 70, 80, 90, 100, 100, 100], [0, 10, 40, 80, 120]+[150]*6), 'Circuit is built for 200 t a year. Output starts Q4 26 and goes first into own magnets. Feed is limited: Mountain Pass ore holds little of these, so third-party feed is needed', CALL)
    s('hv_p', 'Average price of dysprosium and terbium', '$/kg', 'n0', B([500, 450, 400]+[350]*8, [1000, 900, 800, 700]+[650]*7, [1500, 1500, 1400, 1300]+[1200]*7), 'China is near 220 for dysprosium; Europe averaged 3,500 in September 2026. US floors given to USA Rare Earth: 575 dysprosium, 2,050 terbium. The European premium will not last once new plants run', 'Benchmark and Canaccord via data/research.md')
    s('sg_r', 'Samarium, gadolinium and other products', '$m', 'm', B([1.5, 5, 10, 14]+[15]*7, [1.5, 8, 28, 44, 50]+gr(52, .02, 6), [1.5, 12, 45, 70, 80]+gr(85, .02, 6)), 'Samarium and gadolinium start in the first half of 2028; one gadolinium buyer has signed a multi-year deal called "nine-figure". The 31.6 heavy concentrate sale in Q3 26 is a one-off and is NOT carried forward; ordinary other revenue was about 1 a quarter', CALL)
    s('hv_c', 'Cash cost of heavies and other, % of revenue', '%', 'p', B([.6]*11, [.5]*11, [.45]*11), 'Not disclosed. The company said only that the Q3 sale had "attractive economics"', JUDG)
    # ---- shared costs
    s('co', 'Corporate overhead (cash)', '$m', 'm', B([12, 50, 46, 38]+gr(35, .025, 7), [12, 50, 53, 56, 58]+gr(60, .025, 6), [12, 51, 57, 62, 66]+gr(70, .03, 6)), 'Q3 26 was 11.3 plus 0.8 of eliminations, up from 7.5 a year earlier', R27)
    s('su', 'Start-up costs, after government refunds', '$m', 'm', B([13.5, 55, 52, 28, 8]+[0]*6, [13.5, 48, 45, 26, 10, 4]+[0]*5, [13.5, 42, 36, 18, 5]+[0]*6), 'Q3 26 was 12.6 before stock comp. The company leaves this out of its adjusted EBITDA; I count it. Management expects it to run through at least mid 2027, and then 10X starts up. The government refunds up to 30 a year for 10X', ER)
    s('ot', 'Advanced projects, disposals and other', '$m', 'm', [3.5, 12, 12, 12, 12]+gr(12, .02, 6), 'Nine-month 2026 total 15.9, including one-off items', S10Q)
    s('sbc_pct', 'Stock compensation as % of revenue', '%', 'p', B([.10, .085, .085, .075, .06]+[.055]*6, [.10, .085, .070, .055, .048, .042, .040, .038, .037, .036, .036], [.10, .080, .060, .050, .043, .039, .037, .035, .034, .033, .033]), 'Nine-month 2026 was 35.7, more than all of 2025', SEC+'000180136826000057/R81.htm')
    # ---- capital
    s('capex_core_d', 'Capex: Mountain Pass and Independence', '$m', 'm', B([75, 240, 130, 70, 50]+gr(48, .02, 6), [75, 260, 190, 125, 95]+gr(88, .025, 6), [75, 270, 240, 210, 190, 170, 150, 130, 115, 115, 118]), ['Cut after the ramp stalls', '2026 is guided at 500-600 in total with 420 spent by September. 2027 is NOT disclosed. Covers heavies, reagent plant and the step to 3,000 t of magnets, then upkeep', 'Adds separation capacity to go past 6,075 t'], CALL)
    s('capex_tenx_d', 'Capex: 10X', '$m', 'm', B([60, 430, 330, 60, 5]+[12]*6, [60, 480, 430, 180, 60]+gr(28, .025, 6), [60, 480, 400, 130, 40]+gr(28, .025, 6)), ['About 1.1bn is spent before work stops', 'Company says "over 1.25bn". With about 200 already spent (land 80, plus my estimate) this totals about 1.4bn, a 13% overrun. No credit is taken for state and local incentives of over 200, because the cash part is not disclosed', 'About 5% over budget, before incentives'], K10)
    s('dep_core_r', 'Depreciation rate: Mountain Pass and Independence', '%', 'p', [.064, .068, .072, .075, .077, .078, .078, .078, .078, .078, .078], 'Q3 26 depreciation and depletion of 25.1 is 6.4% a year of my opening balance. Rises as 509 of assets under construction enter service', S10Q)
    s('dep_tenx_r', 'Depreciation rate: 10X', '%', 'p', [0, 0, 0, .04, .06, .065, .065, .065, .065, .065, .065], 'About 15 to 20 years, from first output', JUDG)
    s('amort_d', 'Amortization of the price protection asset (non-cash)', '$m a year', 'm', [10.6, 41.1, 38.2, 32.9, 21.5, 6.6, 6.5, 6.5, 6.4, 6.4, 0], 'Company schedule: 43.5 in 2026, 41.1, 38.2, 32.9, 21.5, then 32.3 after 2030, spread evenly', SEC+'000180136826000008/R11.htm')
    s('cash_yield', 'Interest earned on cash', '%', 'p', [.040, .040, .037, .035, .035, .035, .035, .035, .035, .035, .035], 'Q3 26 earned 13.1 on about 1,400. Three-month Treasury near 4.4%', 'US Treasury curve, shared/data/raw/ust_curve.csv')
    s('px_index', 'Share price path used when shares are issued (multiple of today)', 'x', 'n2', B([1, .6, .3, .1]+[.05]*7, [1, .8, .65, .5, .42, .37, .41, .45, .49, .53, .57], [1, 1.1, 1.25, 1.4, 1.55, 1.7, 1.82, 1.94, 2.06, 2.18, 2.3]), 'Only affects how many shares stock comp and any raise cost. Follows each scenario\'s own year-5 and year-10 share price', JUDG)
    for k, lab, v, why in [('ar', 'Trade receivables', [.16, .15, .14, .13, .12]+[.12]*6, 'Q3 26 is 16% of trailing revenue'), ('inv', 'Inventory (current)', [.39, .34, .29, .245, .215, .19, .185, .18, .18, .18, .18], '44% now after the build of stock for the ramp; falls with pass-through revenue. A further 117 sits in non-current assets'), ('oca', 'Government receivable and other current assets', [.165, .14, .12, .10, .09]+[.08]*6, '19% now, including 8.1 owed under the floor and tax credits'),
                       ('ap', 'Payables and accrued', [.42, .33, .27, .20, .15, .125]+[.12]*5, '48% now because of construction bills; unwinds when building ends'), ('ocl', 'Other current liabilities', [.05, .042, .035, .03]+[.025]*7, '6% now')]:
        s(k+'_pct', lab+' as % of revenue', '%', 'p', v, why, S10Q)
    s('cl_pct', 'Customer money paid in advance (GM, Apple) as % of revenue', '%', 'p', B([.27, .27, .24, .21, .16, .12, .08, .06, .04, .04, .04], [.27, .28, .255, .18, .12, .085, .06, .045, .035, .03, .03], [.27, .28, .22, .15, .10, .07, .05, .04, .03, .03, .03]), 'Balance 120.4. GM\'s last 27.6 runs off; Apple still owes about 120 of its 200 over one to two years. Then worked off as magnets ship, which means sales that bring no new cash', S10Q)
    # ---- debt
    s('conv_cv30', 'Conversion: 3.00% notes', '$m', 'm', B([-14.53]+[0]*10, [-14.53]+[0]*10, [0]*4+[848.263]+[0]*6), ['As base', 'The base share price is below 21.74 in March 2030, so notes are repaid in cash. The small entry lifts the balance to face value and takes the 39.7m conversion shares out of the count', 'Stock above 21.74 at maturity (1 March 2030): holders take shares. Those shares are in the count from today'], R24)
    s('repay_cv30', 'Repayment: 3.00% notes', '$m', 'm', B([0]*4+[862.793]+[0]*6, [0]*4+[862.793]+[0]*6, [0]*11), 'Due 1 March 2030 if not converted', R24)
    s('rate_cv30', 'Interest rate: 3.00% notes', '%', 'p', [.0305]*11, '3.00% on 862.8 face against 848.3 carrying value', R24)
    s('rate_sam', 'Interest rate: samarium loan', '%', 'p', [.0917]*11, '5.38% on 150 face against 88.0 carrying value; due August 2037, after the forecast', R24)
    s('conv_pref', 'Government preferred moved from equity to debt when it does not convert', '$m', 'm', B([-435.58]+[0]*10, [-435.58]+[0]*10, [0]*11), ['As base', 'The base share price stays below 32.70, so the holder keeps the preferred and its 435.6 claim. It sits with debt here, and its 13.3m shares and the warrant\'s 2.8m net shares leave the count', 'Converts: counted as shares'], R19)
    s('draw_pref', 'Government preferred: dividend added to the claim', '$m', 'm', B([7.6]+gr(31, .07), [7.6]+gr(31, .07), [0]*11), '7% a year, paid in kind', R19)
    s('rate_pref', 'Government preferred: dividend rate', '%', 'p', B([.07]*11, [.07]*11, [0]*11), 'Charged like interest and added back to the claim, so no cash leaves', R19)
    s('draw_proj', 'New plant borrowing', '$m', 'm', B([0, 0, 200]+[0]*8, [0, 0, 400, 0, 800]+[0]*6, [0, 0, 150]+[0]*8), 'My cash forecast runs low in 2028. The 1bn bank commitment for 10X expired unused in August 2025; the 275 revolver is undrawn. I assume secured borrowing, and in base a further 800 in 2030 to help repay the 863 of notes', JUDG+'; '+K10)
    s('repay_proj', 'Repayment: plant borrowing', '$m', 'm', B([0]*4+[40]*5+[0, 0], [0]*5+[100, 150, 200, 200, 250, 250], [0]*5+[150]+[0]*5), 'Paid from cash once 10X runs', JUDG)
    s('rate_proj', 'Interest rate: plant borrowing', '%', 'p', B([.11]*11, [.08]*11, [.075]*11), 'Revolver costs SOFR plus 1.75-2.50%; a term loan on a plant under construction would cost more', JUDG)
    c = lambda k, lab, u, f, v, why, so=JUDG: (k, lab, u, f, v, why, so)
    scal = [
        c('prob', 'Probability', '%', 'p', [.25, .50, .25], 'Bear 25%: a price fall, a funding stop and a weak ramp feed each other, since a low price is what makes the floor costly. NdPr traded near today\'s bear price in 2024 and 2025. Bull 25%: needs a high price, a good ramp and 10X on time; the government as shareholder and buyer makes that more likely than for most projects'),
        c('wacc', 'Discount rate', '%', 'p', .10, '10-year Treasury 5.03% plus about 5 points. One mine, one commodity and heavy building argue for more; a government floor and guarantee argue for less. Same in every case: risk sits in the scenarios', 'US Treasury 2026-12-23'),
        c('tg', 'Terminal growth', '%', 'p', [.02, .025, .03], 'Close to inflation. The ore body has about 28 years of reserves, so growth forever is already generous'),
        c('tm', 'Terminal operating margin (after stock comp)', '%', 'p', [.05, .16, .33], 'Final-year margin once depreciation falls to the level of capex, after the floor and the 45X credit are gone (base: 23% EBITDA after stock comp less 7% upkeep). The 10X contract also ends around 2039'),
        c('ronic', 'Return on new capital after year 10', '%', 'p', [.08, .12, .16], 'Mines and magnet plants need a lot of capital. The guaranteed minimum at 10X earns about 12% before tax on its cost'),
        c('tax_rate', 'Tax rate', '%', 'p', .24, 'Federal 21% plus state. Reported rate was 24% in Q3 26 and 30% for nine months', S10Q),
        c('dep_cogs', 'Share of depreciation in cost of revenue', '%', 'p', 1, 'Shown in cost of revenue in history and forecast'), c('am_cogs', 'Share of amortization in cost of revenue', '%', 'p', 1, 'As above'),
        c('sbc_cogs', 'Share of stock comp in cost of revenue', '%', 'p', .14, 'Q3 26: 1.6 of 11.4', SEC+'000180136826000057/R81.htm'), c('sbc_rnd', 'Share of stock comp in R&D', '%', 'p', 0, 'No R&D line'),
        c('am_ded', 'Share of amortization that is tax deductible', '%', 'p', 0, 'The floor asset was booked against the preferred and warrant, not bought for cash, so I assume no tax deduction', JUDG),
        c('min_cash', 'Minimum cash before the model issues shares', '$m', 'm', 200, 'The revolver demands 500 until mid 2027 and leverage tests after that. 200 is about four months of cash costs'),
        c('nol0', 'Tax losses available at start', '$m', 'm', 460, 'Federal losses 390.7 at end 2025 plus about 70 of 2026 pretax loss. Faster tax write-offs on new plant are not modelled: small upside', SEC+'000180136826000008/R20.htm'),
        c('other_claims', 'Other claims and assets', '$m', 'm', [-57, -57, 173], 'Equipment notes 30 and site clean-up about 27 are owed. Capped call: pays up to 320.6 in March 2030 if the stock is above 31.06. That is 230 today in bull and nothing in bear and base, where the stock is below 21.74', S10Q),
        c('exit_metric', 'Exit multiple basis (1 = EBITDA before stock comp, 2 = sales)', '#', 'i', 1, 'EBITDA'),
        c('mx_core', 'Year-5 multiple on mine and Independence EBITDA, floor money excluded', 'x', 'x', [6, 13, 16], 'Freeport trades at 8x and Albemarle at 6x trailing EBITDA; Lynas trades far higher on depressed earnings. Base pays a premium for the only large US mine', 'StockAnalysis, see Comps'),
        c('mx_tx', 'Year-5 multiple on 10X EBITDA', 'x', 'x', [5, 8, 9], 'About eight contracted years left with one buyer that needs yearly funding'),
        c('exit_eb5', 'Year-5 EV / EBITDA, blended (calculated on the Floor tab)', 'x', 'x', [6, 10, 13], 'Sum of three parts: mine and Independence, 10X, and what is left of the floor to 2035. Not an input', 'Floor tab'),
        c('exit_s5', 'Year-5 EV / sales (not used)', 'x', 'x', [1, 2, 3], 'Not used'), c('exit_eb10', 'Year-10 EV / EBITDA', 'x', 'x', [6, 10, 12.5], 'Floor has ended, 10X contract has two to three years left', 'StockAnalysis, see Comps'), c('exit_s10', 'Year-10 EV / sales (not used)', 'x', 'x', [1, 2, 3], 'Not used'),
        c('div_ps', 'Dividends per share', '$', 'n2', 0, 'None'), c('bk_rec', 'Break-up: price a buyer pays for plant, share of book value', '%', 'p', .75, 'Generous for a mine that has lost its price support, because it is the only large one in the US. The BreakUp tab shows 50% to 100%'), c('w_dcf', 'Weight: DCF', '%', 'p', [0, .5, .5], 'Bear uses break-up value: a company that burns cash is sold or restructured, not run for ten years. Base and bull: equal weight with the year-5 exit: DCF handles the end of the floor and the contract, the exit limits reliance on far years'), c('w_exit', 'Weight: year-5 exit value', '%', 'p', [0, .5, .5], 'As above'), c('w_cust', 'Weight: break-up at end FY29', '%', 'p', [1, 0, 0], 'Bear only'),
        c('floor', 'Government price floor', '$/kg', 'n1', 110, 'Fixed in dollars to 31 December 2035: no inflation adjustment, so it loses about a fifth of its real value by then', PPA),
        c('fl_cap', 'Share of the gap to 110 that floor payments cover', '%', 'p', .9, 'Q4 26 guide is 8 against a gap of 10; Q1 and Q2 26 were above 100% because stockpiled tonnes also earned it', CALL),
        c('rz', 'Price MP receives (and benchmark) as share of the quoted China price', 'x', 'n3', .92, 'Q4 26 guide of about 100 against a September average quote of 108.7. Lies between full VAT removal (0.885) and none (1.00). The contract names an "EXW China" index and does not mention VAT. Both extremes are on the Floor tab', PPA+' ; '+CALL),
        c('up_sh', 'Government share of price above 110', '%', 'p', .3, 'After 10X reaches full capacity', PPA), c('tx_g0', '10X guaranteed EBITDA, 2025 dollars', '$m', 'm', 140, 'Up 2% a year after 2025', OFF),
        c('tc_r', '45X credit as % of Mountain Pass cash cost', '%', 'p', .12, 'Nine-month 2026 credits of 27.9 against 216 of Materials cost of sales (some of the credit sits in other lines)', R22), c('mg_pc', 'Cost of precursor revenue', '%', 'p', .3, 'Q3 26: 7.7 of cost less about 3.8 of own NdPr, on 14.1 of net revenue', R27),
        c('np_kg', 'NdPr oxide needed per kg of magnet', 'kg', 'n2', .36, 'About 30% metal content, oxide conversion of 1.25 and some loss. Only used to check that the mine can feed the plants'),
        c('cp_cv30', 'Share count device: notes', '$', 'n3', [round(14.53/39.683215, 5), round(14.53/39.683215, 5), 160], 'Bear and base: removes the 39.7m shares. Bull: shares are already counted, so conversion adds only the 5.3m extra net warrant shares that appear as the price rises', 'See Dilution tab'),
        c('cp_pref', 'Share count device: preferred and warrant', '$', 'n3', round(435.58/(13.320013+2.8088), 4), 'Bear and base: removes 13.3m preferred shares and 2.8m net warrant shares', 'See Dilution tab')]
    nq = 9
    qin = [('ph_ndpr', 'Share of annual revenue: NdPr', '%', 'p', [1, .225, .235, .26, .28, .24, .25, .255, .255], 'Company expects the higher rate in the second half of 2027', CALL), ('ph_mag', 'Share of annual revenue: Magnetics', '%', 'p', [1, .19, .20, .28, .33, .20, .23, .27, .30], 'GM starts slowly, Apple from the second half of 2027', CALL),
           ('ph_tenx', 'Share of annual revenue: 10X', '%', 'p', [1, .25, .25, .25, .25, .25, .25, .25, .25], 'No revenue before 2029', JUDG), ('ph_other', 'Share of annual revenue: Heavies and other', '%', 'p', [1, .2, .2, .3, .3, .15, .25, .3, .3], 'Ramp through the year', JUDG)]
    pq = lambda a: '={np_t}/1000*({fl_on}*{s.fl_cap}*MAX(0,{s.floor}-({np_q}%s)*{s.rz})-{up_on}*{s.up_sh}*MAX(0,({np_q}%s)*{s.rz}-{s.floor}))' % (a, a)
    pp = lambda r: '={np_t}/1000*({fl_on}*{s.fl_cap}*MAX(0,{s.floor}-{np_q}*%s)-{up_on}*{s.up_sh}*MAX(0,{np_q}*%s-{s.floor}))' % (r, r)
    pull = lambda row: f'=INDEX(Floor!$B${row}:$D${row},1,$D$3)'
    rows = [
        'NdPr: tonnes x price, plus the government floor', Row('np_r', 'NdPr price MP receives', '$/kg', 'n1', d='={np_q}*{s.rz}', agg=None), Row('rev_ndpr_d', 'NdPr revenue, all tonnes', d='={np_t}/1000*{np_r}', ab='seg_ndpr', agg=None),
        Row('ppa_d', 'Floor payments from the government (less upside share)', d=pp('{s.rz}'), ab='k_ppa', agg=None), Row('ppa_kg', 'Floor payments per kg', '$/kg', 'n1', d='={ppa_d}/{np_t}*1000', agg=None), Row('take', 'Total received per kg', '$/kg', 'n1', d='={np_r}+{ppa_kg}', agg=None), Row('ppa_n', 'Floor payments, shown as a negative cost', d='=-{ppa_d}', agg=None),
        Row('np_cc', 'Mountain Pass cash cost', d='={np_f}+{np_v}*{np_t}/1000', agg=None), Row('tc_d', '45X credit lost to the phase-out', d='={np_cc}*{s.tc_r}*{tc_lost}', agg=None), Row('np_cost', 'Mountain Pass cash cost after credit loss', d='={np_cc}+{tc_d}', agg=None), Row('np_uc', 'Cash cost per kg', '$/kg', 'n1', d='={np_cost}/{np_t}*1000', agg=None), Row('mat_eb', 'Materials EBITDA excluding heavies', d='={rev_ndpr_d}+{ppa_d}-{np_cost}-{np_s}', agg=None),
        'Magnetics: tonnes x (conversion cost + profit per kg); own NdPr is already counted above', Row('rev_mag_d', 'Magnetics revenue, net of own NdPr', d='={mg_pre}+{mg_t}/1000*({mg_c}+{mg_m})', ab='seg_mag', agg=None), Row('mag_cost', 'Magnetics cash cost', d='={mg_pre}*{s.mg_pc}+{mg_t}/1000*{mg_c}', agg=None), Row('mag_eb', 'Magnetics EBITDA excluding 10X', d='={rev_mag_d}-{mag_cost}-{mg_s}', agg=None),
        '10X: cost pass-through plus guaranteed EBITDA', Row('tx_gy', 'Guarantee at full capacity, this year\'s dollars', d='={tx_gy<}*1.02', d0='={s.tx_g0}*1.02', agg=None), Row('tx_eb', '10X EBITDA', d='={tx_gy}*{tx_t}/7000*{tx_g}+{tx_u}', agg=None), Row('tx_cost', '10X production cost, excl. NdPr', d='={tx_t}/1000*{tx_c}', agg=None), Row('rev_tenx_d', '10X revenue, net of own NdPr', d='={tx_cost}+{tx_eb}', agg=None),
        'Heavies and other', Row('rev_other_d', 'Heavies and other revenue', d='={hv_t}*{hv_p}/1000+{sg_r}', ab='seg_other', agg=None), Row('oth_cost', 'Heavies and other cash cost', d='={rev_other_d}*{hv_c}', agg=None),
        Row('np_need', 'NdPr needed for own magnets as share of output', '%', 'p', d='=({mg_t}+{tx_t})*{s.np_kg}/{np_t}', agg=None),
        'Floor and VAT runs (used on the Floor tab)', Row('dty', 'Years from valuation date, mid-year', 'yrs', '0.00', d='={dty<}+1-({dty<}=0)*0.48', d0='=0', agg=None),
        Row('dp_in', 'Change in market revenue if MP receives the full quote', d='={np_t}/1000*{np_q}*(1-{s.rz})', agg=None), Row('ppa_in', 'Floor payments if benchmark includes VAT', d=pp('1'), agg=None), Row('dp_ou', 'Change in market revenue if VAT is stripped out in full', d='={np_t}/1000*{np_q}*(1/1.13-{s.rz})', agg=None), Row('ppa_ou', 'Floor payments if benchmark excludes VAT', d=pp('(1/1.13)'), agg=None),
        Row('dp_hi', 'Price up 10: change in market revenue', d='={np_t}/1000*10*{s.rz}', d0='=0', agg=None), Row('ppa_hi', 'Price up 10: floor payments', d=pq('+10'), d0='={ppa_d}', agg=None), Row('dp_lo', 'Price down 10: change in market revenue', d='=-{dp_hi}', agg=None), Row('ppa_lo', 'Price down 10: floor payments', d=pq('-10'), d0='={ppa_d}', agg=None),
        Row('dp_cl', 'Cost down 5: change in profit', d='=({dty}>1.5)*{np_t}/1000*5', d0='=0', agg=None), Row('ppa_cl', 'Cost down 5: floor payments', d='={ppa_d}', agg=None), Row('dp_ch', 'Cost up 5: change in profit', d='=-{dp_cl}', agg=None), Row('ppa_ch', 'Cost up 5: floor payments', d='={ppa_d}', agg=None),
        *[Row(k, lab, '$', 'px', d=f'=Floor!${col}${row}' if col else pull(row), agg=None) for k, lab, row, col in [('v_nf', 'Value per share: no floor', 6, None), ('v_in', 'Value per share: VAT in, floor', 7, None), ('v_inn', 'Value per share: VAT in, no floor', 8, None), ('v_ou', 'Value per share: VAT out, floor', 9, None), ('v_oun', 'Value per share: VAT out, no floor', 10, None), *[(f'{a}_{k}', f'{"Value" if a == "v" else "Weighted value"} per share: {lab}', 11+j, None if a == 'v' else 'E') for a in 'vw' for j, (k, lab) in enumerate([('hi', 'price up 10'), ('lo', 'price down 10'), ('cl', 'cost down 5'), ('ch', 'cost up 5')])], ('w_nf', 'Weighted value: no floor', 6, 'E'), ('w_in', 'Weighted value: VAT in, floor', 7, 'E'), ('w_inn', 'Weighted value: VAT in, no floor', 8, 'E'), ('w_ou', 'Weighted value: VAT out, floor', 9, 'E'), ('w_oun', 'Weighted value: VAT out, no floor', 10, 'E')]],
        Row('bk50', 'Break-up value per share, plant at 50% of book', '$', 'px', d='=INDEX(BreakUp!$B$15:$D$15,1,$D$3)', agg=None), Row('bk100', 'Break-up value per share, plant at 100% of book', '$', 'px', d='=INDEX(BreakUp!$B$16:$D$16,1,$D$3)', agg=None), Row('txn', 'Net present value of finishing 10X, per share', '$', 'px', d='=INDEX(TenX!$B$10:$D$10,1,$D$3)', agg=None), Row('txr', '10X EBITDA in FY33 over plant cost', '%', 'p', d='=INDEX(TenX!$B$11:$D$11,1,$D$3)', agg=None)]
    costs = [('mine', 'Mountain Pass', 'cogs', None, None, 'np_cost'), ('mag', 'Magnetics', 'cogs', None, None, 'mag_cost'), ('tenx', '10X production', 'cogs', None, None, 'tx_cost'), ('hv', 'Heavies and other', 'cogs', None, None, 'oth_cost'),
             ('nps', 'Materials overhead', 'sga', None, None, 'np_s'), ('mgs', 'Magnetics overhead', 'sga', None, None, 'mg_s'), ('co', 'Corporate', 'sga', None, None, 'co'), ('su', 'Start-up costs', 'other', None, None, 'su'), ('ot', 'Advanced projects and other', 'other', None, None, 'ot'), ('ppa', 'Less: government floor payments', 'other', None, None, 'ppa_n')]
    est = {int(r['year']): r for r in csv.DictReader(l for l in open(P.parent/'raw/fmp_estimates.csv') if not l.startswith('#'))}; e = lambda y: float(est[y]['rev_avg'])
    FM = 'FMP analyst estimates, 2026-12-24, data/raw/fmp_estimates.json'
    T4 = [H['Q'][x] for x in sorted(H['Q'])[-4:]]; ttm = sum(x['rev'] for x in T4); ttm_gp = sum(x['rev']-x['cogs']+x['k_ppa'] for x in T4)
    op = sum(x['rev']-x['cogs']-x['sga']-x['other_opex'] for x in T4); eb = op+sum(x['da'] for x in T4)
    lyn = ('Lynas (A$ millions)', 'LYC', 15340, 977.95, 392.45, 278.58, None, 'StockAnalysis statistics page for ASX:LYC, opened 2026-12-24')
    return dict(ticker='MP', name='MP Materials', cur='USD', gaap='US GAAP', ppy=4, stub=1, last_actual='2026-09-30', price=round(price, 2), price_date=date, price_src='StockAnalysis daily history, shared/data/raw/px_MP.json',
        fy_label=lambda d: f'FY{d:%y}', segments=[('ndpr', 'NdPr oxide and metal'), ('mag', 'Magnetics (net of own NdPr)'), ('tenx', '10X magnet plant'), ('other', 'Heavies, concentrate, other')], hist=H, sources=src,
        ppe_classes=[('core', 'Mountain Pass and Independence', 'declining'), ('tenx', '10X', 'declining')], debt=[('cv30', '3.00% convertible notes (2030)'), ('sam', 'Samarium loan (2037)'), ('pref', 'Government preferred, when not converted'), ('proj', 'New plant borrowing')],
        globals=[('open_ppe_core', 'Opening PP&E: Mountain Pass and Independence', '$m', q['ppe']-200, 'm', 'Reported total less 10X', S10Q), ('open_ppe_tenx', 'Opening PP&E: 10X', '$m', 200, 'm', 'Land 80 (disclosed) plus my estimate of 120 for early works; the split is not disclosed', S10Q),
            ('open_debt_cv30', 'Opening debt: convertible notes, carrying value', '$m', q['debt']-87.99, 'm', 'Face 862.8', S10Q), ('open_debt_sam', 'Opening debt: samarium loan, carrying value', '$m', 87.99, 'm', 'Face 150; carried below face because the rate is below market', R24), ('open_debt_pref', 'Opening debt: preferred', '$m', 0, 'm', 'Reported outside debt; included in equity in history', R19), ('open_debt_proj', 'Opening debt: plant borrowing', '$m', 0, 'm', 'None', S10Q),
            ('cv_carry', 'Part of notes-plus-preferred claims that sits in reported debt', '#', round((q['debt']-87.99)/(862.793+435.58), 6), 'n3', 'The preferred (435.6) is not in reported debt and the notes are carried at 848.3, so only this share is taken out before the dilution loop adds the right claim back', S10Q)],
        scalars=scal, series=ser, qinputs=qin, driver_rows=rows, costs=costs,
        shares=dict(basic=[('Common shares, 30 Oct 2026 (cover page)', 178.267976, '2026-10-30', S10Q), ('Unvested stock units (RSU 1,668,607 and PSU 484,238)', 2.152845, '2026-09-30', R25)],
            options=[('Government warrant', 11.201659, 30.03, SEC+'000119312525157310/d43796d8k.htm')], converts=[('3.00% notes due 1 March 2030', 862.793, 862.793/39.683215, R24), ('Government preferred: claim 435.6, converts into 13.32m shares', 435.58, 435.58/13.320013, R19)],
            notes=['The preferred converts at 30.03 on its original 400, but its claim has grown to 435.6 with the paid-in-kind dividend. Converting beats holding only above 32.70, so that is the test used.', 'Data sites show about 6.8bn of market value on 178m shares. That misses 58m shares: 2.2m stock units, 39.7m from notes, 13.3m preferred and 2.8m net from the warrant.', 'If every security converts and the warrant is paid in cash the count is 244.6m (+37%), with 862.8 of notes gone and 336.4 of cash received. See Dilution tab.']),
        case_story={'Bear': 'NdPr falls to the mid 60s in China. The ramp stalls near 4,700 tonnes. In 2029 a new government stops paying the floor and the 10X guarantee with the plant part built. MP cannot repay 863 of notes due in March 2030, so the plants are sold and claims ahead of shareholders take most of the money. After 2029 the sheet only shows the size of the hole.',
            'Base': 'NdPr drifts to about 100 in China (92 received). Output reaches the 6,075 tonne design rate around 2030, a slow version of the plan. The floor is paid to 2035. 10X starts in 2029, reaches full output in 2032 and earns a little over the guarantee.',
            'Bull': 'NdPr climbs to 160 in China by 2030 on deficits and export curbs. Output passes 7,000 tonnes by 2031. Magnets earn close to the company illustration and 10X resells magnets above the guarantee. Heavies keep part of their scarcity price.'},
        val_note='DCF and year-5 exit weighted equally. The year-5 exit values three parts separately (Floor tab): mine and Independence, 10X, and the floor payments left to 2035. The bear is valued on break-up at the end of FY29, because by then it cannot fund itself.', verdict='Avoid at this price',
        custom_note='Break-up: plant sold at the end of FY29 at a share of book, all claims paid at face, discounted. See BreakUp tab. Counted in the bear only', custom_value=lambda m, si: f'=BreakUp!${"BCD"[si]}$14', extra_tabs={'BreakUp': brk_tab, 'Floor': floor_tab, 'TenX': tenx_tab, 'Dilution': dil_tab},
        reverse=dict(m0=round(op/ttm, 3), m0_why='Trailing twelve-month operating margin, counting floor payments as income', s2c=.50, s2c_why='Revenue per dollar of new plant and working capital. The base case needs about 0.47 from FY26 to FY36, bull about 0.77', margins=[.20, .25, .30, .35, .40], verdict=[
            'At a 25% margin, ten years at 60% growth would turn 0.4 billion of revenue into about 45 billion. That is some 65 times what Lynas sells today, and Lynas makes about twice as much NdPr as MP. It is not plausible.',
            'New plant is the brake. Each dollar of new plant and working capital brings only about 50 cents of revenue in the base case, so growth uses up cash instead of creating it.',
            'The price is easier to explain as a bet on much higher rare earth prices and more government deals than as a bet on growth. My bull case already has NdPr at 160 dollars in China by 2030 and 8,500 tonnes a year by 2034, and it is worth less than the price.']),
        peers=market.peers(['USAR', 'UUUU', 'CRML', 'ALB', 'FCX', 'CCJ'])+[lyn], comp_gp=round(ttm_gp, 0), comp_ebitda=round(eb, 0), comp_src='Trailing twelve months incl. floor payments, after stock comp, start-up costs and all depreciation in gross profit',
        guidance=[('NdPr tonnes sold', 'Q4 FY26', 1000, 1000, None, '{np_t@fy0}', 'n0', '"About 1,000 t" despite an outage', CALL), ('NdPr price received, $/kg', 'Q4 FY26', 100, 100, None, '{np_r@fy0}', 'n1', 'In line', CALL), ('Floor payment, $/kg', 'Q4 FY26', 8, 8, None, '{ppa_kg@fy0}', 'n1', 'Guide covers 80% of the gap to 110; I use 90% for all years', CALL), ('Capex', 'FY26', 500, 600, None, '{capex@fy0}', 'm', '420 spent in nine months', CALL), ('NdPr tonnes made', 'FY27', 5000, None, None, '{np_t@fy1}', 'n0', 'Guidance is "above 5,000". I sit just below: the last volume target was missed and 500 t a month is only expected in the second half', CALL),
            ('Revenue', 'FY26', None, None, e(2026), '{rev@fy0}', 'm', 'In line', FM), ('Revenue', 'FY27', None, None, e(2027), '{rev@fy1}', 'm', 'I use fewer magnets and no repeat of the heavy concentrate sale', FM), ('Revenue', 'FY28', None, None, e(2028), '{rev@fy2}', 'm', 'Consensus seems to have 10X selling in 2028; commissioning is guided for late 2028', FM), ('Revenue', 'FY29', None, None, e(2029), '{rev@fy3}', 'm', 'Five analysts', FM), ('Revenue', 'FY30', None, None, e(2030), '{rev@fy4}', 'm', 'I have 10X at a bit over half output; consensus looks close to full. My revenue counts NdPr in magnets once', FM),
            ('EBITDA before stock comp and start-up', 'FY27', None, None, 235.2, '{ebitda_adj@fy1}+{su@fy1}', 'm', 'Consensus source is unreliable: its 2025 figure was 49.6 against 11.4 reported', FM), ('EBITDA before stock comp and start-up', 'FY30', None, None, 1062.7, '{ebitda_adj@fy4}+{su@fy4}', 'm', 'Do not lean on this consensus. It is well above the company\'s own full-run-rate illustration of "over 650"', FM), ('Earnings per share, $', 'FY27', None, None, .17, '{eps@fy1}', 'n2', 'I include start-up costs, 41 of non-cash floor amortization and full diluted shares', FM)],
        unit_econ=[('NdPr tonnes', 'n0', '{np_t}'), ('Price received, $/kg', 'n1', '{np_r}'), ('Floor payment, $/kg', 'n1', '{ppa_kg}'), ('Total received, $/kg', 'n1', '{take}'), ('Mountain Pass cash cost, $/kg', 'n1', '{np_uc}'), ('Materials EBITDA excl. heavies', 'm', '{mat_eb}'), ('Magnetics EBITDA excl. 10X', 'm', '{mag_eb}'), ('10X EBITDA', 'm', '{tx_eb}'), ('Own magnets\' need as share of NdPr output', 'p', '{np_need}')],
        hist_kpis=[('k_ppa', 'Government floor payments (in other operating items)', 'm'), ('k_t', 'NdPr tonnes sold', 'n0'), ('k_p', 'NdPr tonnes made', 'n0'), ('k_eb', 'Company adjusted EBITDA (before start-up costs and stock comp)', 'm')],
        summary_notes=['Revenue excludes government floor payments, as in the filings. They are in other operating items and in EBITDA.', 'Q3 2026 revenue includes a one-off 31.6 sale of heavy concentrate that is not carried forward.'])
