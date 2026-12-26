"""IperionX (Nasdaq: IPX) model configuration. US$ millions. Every per share figure is per depositary share (ADS). One ADS = 10 ordinary shares.
Metal plant in Virginia: tonnes sold x price for powder, mill products and finished parts. Titan mine in Tennessee: its own tab with its own odds.
Government refunds for building lower the capital cost after the company has spent. They are never sales.
Sources: data/research.md, data/processed/accounts.csv and facts.csv, data/spot_check.md."""
import csv, json, sys, datetime as dt
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'shared/scripts'))
from modelkit import Row, CASES, L, F
import market
P = Path(__file__).parent/'data/processed'; RAWC = Path(__file__).parent/'data/raw'; BLUE = '0000FF'
FACT = {r['id']: r for r in csv.DictReader(open(P/'facts.csv'))}; fv = lambda k: float(FACT[k]['value']); so = lambda *k: ' ; '.join(dict.fromkeys(FACT[x]['source_url'] for x in k))
load = lambda n, d=None: json.loads((P/n).read_text()) if (P/n).exists() else d
RERUN = load('reruns.json'); XM = load('exit.json'); PATHJ = load('px_path.json'); FX = round(market.usd('AUD'), 4); JUDG = 'Judgment, reason in data/spot_check.md part 2'; COUNT = 'data/processed/similar_companies.csv, rule in data/spot_check.md part 1'
AR26 = so('ti_camden') and FACT['fy6_2026_balance_deferred_income']['source_url']; Q1 = so('ibas_left'); DECK = so('px_pow_lo'); PLAN = so('cost_200'); DFS = so('ti_npv'); SHR = so('opt_total')
P5 = 'Reason in data/spot_check.md part 5'; DEALS = list(csv.DictReader(open(P/'titan_deals.csv')))
OX = list(csv.DictReader(open(P/'titan_oxides.csv')))
B = lambda be, ba, bu: {'Bear': be, 'Base': ba, 'Bull': bu}

# ---------------------------------------------------------------- history
def raw():
    D = {}
    for r in csv.DictReader(open(P/'accounts.csv')):
        if r['value_usd']: D.setdefault(r['period'], {})[r['line']] = float(r['value_usd'])/1e6
    return D
def mapped(d, h=False):
    def g(*names, tot=0.):
        for n in names:
            for k, v in d.items():
                if k.startswith(n): return v
        return tot
    sbc = -g('income: Share-based payment expense'); rec = g('cash: Receipts from')
    o = dict(seg_part=rec, rev=rec, cogs=0., rnd=-g('income: Research and development'), sga=-(g('income: Exploration and evaluation exp')+g('income: Corporate and administrative')+g('income: Business development'))+sbc, other_opex=rec-g('income: Other income and expenses')-g('income: Cost of listing'),
        int_exp=-g('income: Finance costs'), int_inc=g('income: Finance income'), tax=0., ni_rep=g('income: Loss before income tax'), sbc=sbc, k_expl=-g('income: Exploration and evaluation exp'),
        cfo=g('cash: Net cash flows used in operating'), capex=-g('cash: Purchase of property')-g('cash: Proceeds from sale of property'), acq=0., equity_iss=g('cash: Proceeds from issue of shares')+g('cash: Share issue costs'))
    o['cff_oth'] = g('cash: Net cash flows from financing')-o['equity_iss']; o['cfi_oth'] = g('cash: Net cash flows used in investing', 'cash: Net cash flows from investing')+o['capex']; o['fx'] = g('cash: Net foreign exchange')
    b = dict(cash=g('balance: Cash and cash'), ar=g('balance: Trade and other receivables'), inv=g('balance: Inventories'), oca=g('balance: Prepayments and other assets', 'balance: Prepayments'), ppe=g('balance: Property'), intang=g('balance: Intangible'), goodwill=0., ap=g('balance: Trade and other payables'), cl=g('balance: Deferred income'), ocl=g('balance: Provisions'))
    pc = 'balance: Prepayments (non-current)'; b['onca'] = g('balance: Exploration and evaluation assets')+g(pc, 'balance: Prepayments and other assets (non-current)')+g('balance: Other financial assets')+g('balance: Security deposits')
    if b['oca'] and 'balance: Prepayments' in d: b['oca'] = d['balance: Prepayments']
    b['debt'] = sum(v for k, v in d.items() if k.startswith(('balance: Loans and borrowings', 'balance: Lease liabilities'))); b['oncl'] = next((v for k, v in d.items() if k.startswith('balance: Other long')), 0.)
    b['equity'] = g('balance: TOTAL EQUITY', 'balance: Total Equity'); b['assets_rep'] = g('balance: TOTAL ASSETS', 'balance: Total Assets')
    return o, b
DA = {'FY6/2022': .153434, 'FY6/2023': .426534, 'FY6/2024': .645851, 'FY6/2025': 1.510128+.768128, 'FY6/2026': 3.049150+1.300546, 'H1 FY6/2024': .292388, 'H1 FY6/2025': .654041+.122039, 'H1 FY6/2026': 1.301856+.648932}
SHW = {'FY6/2022': 13.4609413, 'FY6/2023': 16.8029357, 'FY6/2024': 21.7842947, 'FY6/2025': 29.6887872, 'FY6/2026': 33.5741001}
def history():
    D = raw(); H = {'A': {}, 'Q': {}}; flow = None
    for y in range(2022, 2027):
        o, b = mapped(D[f'FY6/{y}']); o.update(da=DA[f'FY6/{y}'], shares_wtd=SHW[f'FY6/{y}']); o['dcash_rep'] = o['cfo']-o['capex']+o['cfi_oth']+o['equity_iss']+o['cff_oth']+o['fx']; H['A'][f'{y}-06-30'] = {**o, **b}
        if y < 2024: continue
        o1, b1 = mapped(D[f'H1 FY6/{y}'], True); o1['da'] = DA[f'H1 FY6/{y}']; H['Q'][f'{y-1}-12-31'] = {**o1, **b1}; flow = [k for k in o1]
        H['Q'][f'{y}-06-30'] = {**{k: o[k]-o1[k] for k in flow}, **b}
    for e, o in H['A'].items():                                   # reported change in cash = closing less opening balance
        p = f'{int(e[:4])-1}-06-30'
        if p in H['A']: o['dcash_rep'] = o['cash']-H['A'][p]['cash']
    hs = sorted(H['Q'])
    for a, b in zip(hs, hs[1:]): H['Q'][b]['dcash_rep'] = H['Q'][b]['cash']-H['Q'][a]['cash']
    H['Q'][hs[0]]['dcash_rep'] = H['Q'][hs[0]]['cash']-H['A']['2023-06-30']['cash']
    src = [(r['line'], 'A' if r['period'].startswith('FY') else 'H/Q', r['period_end'], r['value_usd'], 'page '+r['page'], 'ASX', r['source_url'], '2026-12-25') for r in csv.DictReader(open(P/'accounts.csv')) if r['value_usd']]
    src += [(r['description'], '', r['period_or_asof'], f"{r['value']} {r['unit']}", r['id'], r['type'], r['source_url'], '2026-12-25') for r in FACT.values() if not r['id'].startswith(('fy6_', 'h1_', 'q1_fy', 'q2_fy', 'q3_fy', 'q4_fy'))]
    return H, src

# ---------------------------------------------------------------- helpers for tabs
S = lambda m, n, k: f'{n}!$D${m.sr[k]}'; ROUTE = 420                      # ROUTE: free rows below each case sheet's own block
W = lambda m, c, r: '='+'+'.join(f"{S(m,n,'prob')}*{x}{r}" for n, x in zip(CASES, c))
def titan(m, ws):
    """Rebuild of the June 2026 study, year by year, in 2026 dollars, at four sets of prices. Then what buyers pay for such projects, as a share of study value."""
    m.title('Titan', 'The Titan mine: the June 2026 study rebuilt, and what buyers pay for such projects', 'US$ m in 2026 money. Tonnes, running cost and capital come from the study. My value is a share of the study value with yttrium at its past average. The share comes from the list of eight projects below.')
    m.head(ws, 4, ['Rare-earth oxide', '% of concentrate', 'Average price 2021-2025, $/kg', 'Study price, $/kg', 'Study / average', 'Halfway price (geometric), $/kg', 'Study price, yttrium at its past average', 'Share of study value'])
    for i, r in enumerate(OX):
        x = 5+i
        m.put(ws, x, 1, r['oxide']); m.put(ws, x, 2, float(r['percent_of_concentrate'])/100, '0.00%', BLUE); m.put(ws, x, 3, float(r['average_2021_2025_usd_kg']), 'n1', BLUE); m.put(ws, x, 4, float(r['study_price_usd_kg']), 'n1', BLUE)
        m.put(ws, x, 5, f'=D{x}/C{x}', 'x'); m.put(ws, x, 6, f'=(C{x}*D{x})^0.5', 'n1'); m.put(ws, x, 7, f'=C{x}' if r['oxide'] == 'Y' else f'=D{x}', 'n1'); m.put(ws, x, 8, f'=B{x}*D{x}/SUMPRODUCT(B5:B{4+len(OX)},D5:D{4+len(OX)})', 'p')
    n = 4+len(OX); m.put(ws, n+1, 1, 'Concentrate price at 50% paid, US$ a tonne', bold=True)
    for c in 'CDFG': m.put(ws, n+1, ord(c)-64, f'=1000*SUMPRODUCT($B$5:$B${n},{c}5:{c}{n})*0.5', 'n0', bold=True)
    m.put(ws, n+2, 1, 'The study uses 41,759 a tonne. Its ore reserve test uses 10,678, and the study says the mine still pays at that price.', italic=True); px = n+1; m.ti = {}
    r0 = n+4; BL = [('Study', 'The study\'s own prices', '41759', (353, 1471, 829), .08), ('NoY', 'Study prices, yttrium at its past average (the base for my value)', f'=G{px}', (353, 1471, 829), .08), ('Half', 'Halfway prices, 10% a year', f'=F{px}', (318, 1335, 790), .10), ('Past', 'Average prices of 2021 to 2025, 10% a year', f'=C{px}', (318, 1335, 790), .10)]
    for name, lab0, h_, (pi, pu, pz), w_ in BL:
        m.sec(ws, r0, lab0, 20); r = r0+1; R = {}
        def one(key, lab, v, f): nonlocal r; m.put(ws, r, 1, lab); m.put(ws, r, 2, v, f, BLUE if not isinstance(v, str) else None); R[key] = f'$B${r}'; r += 1
        one('h', 'Rare-earth concentrate, US$ a tonne', float(h_) if h_[0] != '=' else h_, 'n0'); one('i', 'Ilmenite, US$ a tonne', pi, 'n0'); one('u', 'Rutile, US$ a tonne', pu, 'n0'); one('z', 'Zircon concentrate, US$ a tonne', pz, 'n0')
        one('ov', 'Capital cost against the study', 1, 'x'); one('ox', 'Running cost against the study', 1, 'x'); one('w', 'Discount rate after inflation', w_, 'p')
        m.head(ws, r, ['Year', *range(1, 18)]); h = r
        rows = [('q1', 'Share of a full first-stage year', [0, .2, 1, 1, 1, .8]+[0]*11), ('q2', 'Share of a full second-stage year', [0]*5+[.2]+[1]*9+[.8, 0])]
        for key, lab, vals in rows:
            r += 1; R[key] = r; m.put(ws, r, 1, lab); [m.put(ws, r, 2+j, v, 'n2', BLUE) for j, v in enumerate(vals)]
        F_ = {'rev': ('Sales', lambda c: f"=({c}{R['q1']}*(1981*{R['h']}+46228*{R['i']}+9772*{R['u']}+27622*{R['z']})+{c}{R['q2']}*(5287*{R['h']}+118658*{R['i']}+24656*{R['u']}+65668*{R['z']}))/1000000"),
              'op': ('Running cost and royalties', lambda c: f"=({c}{R['q1']}*45.333+{c}{R['q2']}*109.255)*{R['ox']}"), 'eb': ('EBITDA', lambda c: f"={c}{R['rev']}-{c}{R['op']}"), 'cx': ('Capital cost', None),
              'dp': ('Depletion allowance, 14% of sales, at most half of taxable income', lambda c: f"=MIN(0.14*{c}{R['rev']},MAX(0,0.5*({c}{R['eb']}-{c}{R['cx']})))"), 'ti': ('Taxable income, capital written off at once', lambda c: f"={c}{R['eb']}-{c}{R['cx']}-{c}{R['dp']}"),
              'nl': ('Tax losses left', None), 'tx': ('Tax, 21% federal and 6.5% Tennessee', None), 'cf': ('Cash flow after tax', lambda c: f"={c}{R['eb']}-{c}{R['cx']}-{c}{R['tx']}"), 'pv': ('Present value', None), 'pp': ('Present value before tax', None)}
        for key, (lab, _) in F_.items(): r += 1; R[key] = r; m.put(ws, r, 1, lab, bold=key in ('eb', 'cf'))
        for j in range(17):
            C = L(2+j); q = L(1+j); cap = {0: '228.126*0.65', 1: '228.126*0.35', 4: '153.198*0.5', 5: '153.198*0.5'}.get(j)
            for key, (_, f) in F_.items():
                if f: v = f(C)
                elif key == 'cx': v = f"={cap}*{R['ov']}" if cap else '=0'
                elif key == 'nl': v = (f"={q}{R['nl']}" if j else '=0')+f"+MAX(0,-{C}{R['ti']})"+(f"-MIN({q}{R['nl']},0.8*MAX(0,{C}{R['ti']}))" if j else '')
                elif key == 'tx': v = f"=0.26135*(MAX(0,{C}{R['ti']})"+(f"-MIN({q}{R['nl']},0.8*MAX(0,{C}{R['ti']})))" if j else ')')
                else: v = f"=({C}{R['cf']}"+(f"+{C}{R['tx']}" if key == 'pp' else '')+f")/(1+{R['w']})^({C}{h}-0.5)"
                m.put(ws, r and R[key], 2+j, v, 'm')
        r += 1
        def res(key, lab, f, fmt): nonlocal r; r += 1; m.put(ws, r, 1, lab, bold=True); m.put(ws, r, 2, f, fmt, bold=True); R[key] = f'Titan!$B${r}'
        res('npv', 'Net present value after tax, at the start of building, 100% of the mine', f"=SUM(B{R['pv']}:R{R['pv']})", 'm'); res('npp', 'The same before tax', f"=SUM(B{R['pp']}:R{R['pp']})", 'm'); res('eb2', 'EBITDA in a full second-stage year', f"=H{R['eb']}", 'm'); res('life', 'EBITDA over the life', f"=SUM(B{R['eb']}:R{R['eb']})", 'm0'); res('cap', 'Capital cost, both stages', f"=SUM(B{R['cx']}:R{R['cx']})", 'm')
        if name == 'Study': m.checks += [('Titan: rebuild of the study is within 4% of its value of 813 after tax', f"=ABS({R['npv']}/813-1)<0.04"), ('Titan: rebuild is within 4% of its value of 1,016 before tax', f"=ABS({R['npp']}/1016-1)<0.04"), ('Titan: life EBITDA ties to 2,804', f"=ABS({R['life']}/2804-1)<0.01")]
        m.ti[name] = R; r0 = r+2
    r = r0; m.sec(ws, r, 'What buyers paid, or the market pays now, for eight mineral projects, losers in', 20); r += 1; m.head(ws, r, ['Project', 'Paid or priced, m', 'Study value, m', 'Share of study value', 'Currency', 'What happened', 'How I count it', 'Source']); d0 = r+1
    for x in DEALS:
        r += 1; m.put(ws, r, 1, x['project']); m.put(ws, r, 2, float(x['paid_m']), 'm', BLUE); m.put(ws, r, 3, float(x['study_m']) if x['study_m'] else 'none found', 'm', BLUE); m.put(ws, r, 4, float(x['share']), 'p', BLUE)
        for j, k in enumerate(('currency', 'event', 'basis', 'source')): m.put(ws, r, 5+j, x[k])
    m.put(ws, r+1, 1, 'Average', bold=True); m.put(ws, r+1, 4, f'=AVERAGE(D{d0}:D{r})', 'p', bold=True); m.put(ws, r+2, 1, 'Middle', bold=True); m.put(ws, r+2, 4, f'=MEDIAN(D{d0}:D{r})', 'p', bold=True); m.ti['avg'] = f'Titan!$D${r+1}'
    r += 4; m.head(ws, r, ['Titan in my cases', *CASES]); r += 3
    m.put(ws, r-2, 1, 'Share of study value a buyer pays'); m.put(ws, r-1, 1, 'Titan in my value, US$ m', bold=True); m.put(ws, r, 1, 'The same per ADS')
    for j, n_ in enumerate(CASES):
        C = L(2+j); m.put(ws, r-2, 2+j, '='+S(m, n_, 'ti_pct'), 'p'); m.put(ws, r-1, 2+j, f"={S(m, n_, 'ti_pct')}*{m.ti['NoY']['npv']}", 'm', bold=True); m.put(ws, r, 2+j, f"=Titan!${C}${r-1}/{m.named['sh_fd0']}", 'px')
        m.ti[n_] = dict(val=f'Titan!${C}${r-1}', ps=f'Titan!${C}${r}'); m.sheets[n_].cell(m.sr['other_claims'], 4).value = f'=Titan!${C}${r-1}'
    ws.column_dimensions['A'].width = 66
    for j in range(2, 20): ws.column_dimensions[L(j)].width = 12.5

RT = [('v_run', 'Carry on: cash flows, after the new shares each case must sell', 'px'), ('v_early', 'Stop at the end of 2027: sell the process and Titan, keep what cash is left', 'px'), ('v_late', 'Stop in June 2029, when the money has run down', 'px'), ('v_sale', 'Stop: one chance in four early, three in four late', 'px'), ('v_cust', 'Figure that enters the case value (never lets the case fall below a stop)', 'px'), ('v_new', 'New shares sold by FY36, m ADS', 'm'), ('v_rai', 'Money raised from new shares by FY36, US$ m', 'm'), ('v_ti', 'Titan in this case, US$ m', 'm'), ('v_tips', 'Titan in this case, per ADS', 'px')]
def hook(m, ws):
    titan(m, m.sheets['Titan']); pos, col = m.pos, m.col
    for si, n in enumerate(CASES):
        s = m.sheets[n]; k = lambda q: f'$D${m.sr[q]}'; c1, c2, c3, cT = L(col['fy', 1]), L(col['fq', 2]), L(col['fy', 3]), L(m.lastcol); f0 = L(col['fq', 0])
        per = [('fq', i, L(col['fy', m.qfy[i]])) for i in range(m.nq)]+[('fy', y, L(col['fy', y])) for y in range(3, m.Y)]
        m.sec(s, ROUTE, '14. What new shares cost (feeds the company-specific value)', m.lastcol); m.put(s, ROUTE+1, 1, 'New shares sold for cash, m ADS'); m.put(s, ROUTE+2, 1, 'Money raised, present value')
        for kd, i, Y in per:
            C = L(col[kd, i]); m.put(s, pos['sbc'], col[kd, i], f"={Y}{pos['sbc_pct']}"+(f'/{C}7' if kd == 'fq' else ''), 'm')          # stock pay is an amount, not a share of tiny sales
            for a in ('ar', 'inv', 'oca', 'ap', 'cl', 'ocl'):                                                                          # working capital = a floor in US$ m plus a share of sales
                m.put(s, pos[a], col[kd, i], f"={Y}{pos[a+'_fl']}+{Y}{pos[a+'_pct']}*{C}{pos['ttm']}", 'm'); m.put(s, pos[a+'_p'], col[kd, i], f"=IF({C}{pos['ttm']}>0,{C}{pos[a]}/{C}{pos['ttm']},0)", 'p')
            m.put(s, ROUTE+1, col[kd, i], f"=({C}{pos['raise_s']}+{C}{pos['raise_x']})/{C}{pos['px']}", 'n2'); m.put(s, ROUTE+2, col[kd, i], f"=({C}{pos['raise_s']}+{C}{pos['raise_x']})*{C}{pos['df']}", 'm')
        A = {x: v for x, v in m.A[n].items()}; rg = lambda r: f'SUM({f0}{r}:{L(col["fq", m.nq-1])}{r})+SUM({L(col["fy", 3])}{r}:{cT}{r})'; T = m.ti[n]; y2, y3 = (f"(({c}$5-{m.G['valdate']})/365)" for c in (c2, c3))
        s.cell(m.sr['tm'], 4).value = f"=MAX(0,{cT}{pos['ebit']}/{cT}{pos['rev']})"                                                     # margin after 2036 = margin of FY36
        m.put(s, pos['raise_s'], col['fq', 0], '=0', 'm'); m.put(s, pos['raise_s'], col['fq', 1], f"={c1}{pos['eq_raise']}", 'm')      # the planned sale falls in the first half of 2027
        put = lambda key, f, ft: m.put(s, pos[key], col['fy', 1], f, ft)
        put('v_run', f"=MAX(0.01,({A['ev']}+{A['cash0']}+{A['dealc']}+{A['debt0']}+{A['oth']}+{rg(ROUTE+2)})/({m.named['sh_fd0']}+{rg(ROUTE+1)}))", 'px')
        pay = lambda c: f"MAX(0,{k('proc_px')}+{c}{pos['cash']}-{c}{pos['debt']}+{T['val']}-{k('close_c')})/{c}{pos['sh']}"
        put('v_early', f"=MAX(0.01,{pay(c2)}/(1+{k('wacc')})^{y2})", 'px'); put('v_late', f"=MAX(0.01,{pay(c3)}/(1+{k('wacc')})^{y3})", 'px'); put('v_sale', f"={k('p_early')}*{c1}{pos['v_early']}+(1-{k('p_early')})*{c1}{pos['v_late']}", 'px')
        for z in ('p5', 'p10'):                                          # a case with no exit multiple has stopped: holders got their money at the stop
            cell = s[A[z].replace('$', '')]; cell.value = f"=IF({k('w_exit')}=0,{k('p_early')}*{pay(c2)}+(1-{k('p_early')})*{pay(c3)},{cell.value[1:]})"
        put('v_cust', f"=MAX({c1}{pos['v_run']},({c1}{pos['v_sale']}-{k('w_exit')}*{A['pvexit']})/{k('w_cust')})", 'px'); put('v_new', '='+rg(ROUTE+1), 'm'); put('v_rai', f"={rg(pos['raise_s'])}+{rg(pos['raise_x'])}", 'm')
        for a, b, ft in (('v_ti', 'val', 'm'), ('v_tips', 'ps', 'px')): put(a, '='+T[b], ft)
        for key, lab in LABELS.items(): s.cell(pos[key], 1).value = lab
    routes(m, ws); fin = m.finish
    def finish():
        for t in ('IS', 'BS', 'CF', 'Hist_A', 'Hist_Q', 'Metrics'):
            for r in m.sheets[t].iter_rows(min_row=4, max_col=1):
                if r[0].value in RELABEL: r[0].value = RELABEL[r[0].value]
        fin()
    m.finish = finish
LABELS = {'sbc': 'Stock-based compensation (amount set on Inputs)', 'capex_plant': 'Capex: plants, after government refunds', 'acq': 'Money from the July 2026 share sale (shown as a negative payment)', 'other_opex': 'Other operating items: Army work, net of its cost (income) and one-off costs'}
RELABEL = {'Acquisitions, net of cash': 'July 2026 share sale, after the balance sheet (negative = cash in)', 'Less: acquisitions, net of cash': 'Less: July 2026 share sale (negative = cash in)', 'Other operating items': 'Other operating items: government money (income), one-off costs', 'Capital expenditure': 'Capital expenditure after refunds', 'Less: capital expenditure': 'Less: capital expenditure after refunds',
           'Selling, general and administrative': 'Head office, business development, exploration, stock pay', 'Revenue: Finished parts': 'Revenue: Finished parts (history: all receipts from customers)'}
def routes(m, ws):
    m.title('Routes', 'What the board can do, and what each route is worth today', 'US$ per ADS. The board takes the better route. "Carry on" counts every new share the case has to sell.')
    m.head(ws, 4, ['', *CASES, 'Weighted']); r = 4; m.rt = {}
    for k, lab, f in RT:
        r += 1; m.rt[k] = r; m.put(ws, r, 1, lab, bold=k == 'v_cust')
        for j, n in enumerate(CASES): m.put(ws, r, 2+j, '='+m.ref(n, k, 'fy', 1), f)
        m.put(ws, r, 5, W(m, 'BCD', r), f)
    r += 2; m.head(ws, r, ['What a buyer has paid for similar processes', 'US$ m', 'Year', 'Outcome for owners', 'Source'])
    for x in SALES: r += 1; m.put(ws, r, 1, x[0]); m.put(ws, r, 2, x[1], 'm', BLUE); m.put(ws, r, 3, x[2], 'i'); m.put(ws, r, 4, x[3]); m.put(ws, r, 5, x[4])
    m.put(ws, r+1, 1, 'Median of the five', bold=True); m.put(ws, r+1, 2, f'=MEDIAN(B{r-4}:B{r})', 'm', bold=True); m.put(ws, r+2, 1, 'International Titanium Powder was bought in 2008 for a price I could not find. It is left out of the median.', italic=True)
    ws.column_dimensions['A'].width = 70
    for c in 'BCD': ws.column_dimensions[c].width = 18
SALES = [('Metalysis, titanium powder by electrolysis (reported)', 2.5, 2019, 'Insolvent; owners lost everything', 'https://www.tctmagazine.com/metalysis-administration-power-resources-group/ ; Yorkshire Post'), ('Dynamet Technology, pressed titanium powder parts', 19.0, 2014, 'Sold to RTI', 'https://www.sec.gov/Archives/edgar/data/0001068717/000119312514298246/d744375d10q.htm'),
         ('AP&C, plasma titanium powder (C$35M)', 31.5, 2014, 'C$35M for C$6.5M of 2013 sales, 5.4 times', 'https://www.globenewswire.com/news-release/2013/12/13/596630/0/en/Arcam-to-make-strategic-acquisition-of-metal-powder-manufacturer-to-secure-supply-of-strategic-raw-materials.html ; https://3dprintingindustry.com/news/arcam-ab-acquires-materials-division-raymor-21503/'), ('Puris, titanium powder', 35.0, 2017, 'Sold after the first owner failed', 'https://www.globenewswire.com/news-release/2017/02/02/913321/0/en/Carpenter-Technology-to-Acquire-Assets-of-Puris-LLC.html'),
         ('MesoCoat, metal coating', 0.0, 2016, 'Creditors took 77.5%; nothing for old owners', 'https://seidenlaw.com/blog/2016/01/abakan-inc-and-mesocoat-inc-receivership-is-resolved-by-court-approved-transaction_-receiver-worked-with-parties-to-resolve-disputes-resulting-in-satisfaction-and-assignment-agreement-and-new-meso/')]

AWARDS = [('Options, A$5, to April 2029', 1.374746, 5), ('Options, A$8, to June 2027', 1.305, 8), ('Options, A$10, to April 2027', .235, 10), ('Options, A$11, to 2030', 1.459034, 11), ('Options, A$18, to April 2031', 1.56669, 18), ('Options, A$22, to April 2031', 1.773209, 22)]
RIGHTS = [('Performance rights, paid out at A$4', 2.885, 4), ('Performance rights at A$6 (a third)', 3.473409/3, 6), ('Performance rights at A$7 (a third)', 3.473409/3, 7), ('Performance rights at A$8 (a third)', 3.473409/3, 8), ('Performance rights at A$18', .660077, 18), ('Restricted units and service rights', 4.524508, 0)]
def awards(m, ws):
    m.title('Awards', 'Options, rights and units: each counted once, at its own price test', 'Millions of ADS. A$ per ordinary share x 10 x the exchange rate gives the test per ADS.')
    P_ = [12.33, 20, 30, 40, 60]; m.head(ws, 4, ['Award', 'Ordinary shares, m', 'A$ test or strike', 'US$ per ADS', *[f'At ${p:g}' for p in P_], 'Where it is counted']); m.put(ws, 3, 4, FX, '0.0000', BLUE); m.put(ws, 3, 1, 'US dollars per A$1, 24 December 2026')
    [m.put(ws, 2, 5+j, p, 'px', BLUE) for j, p in enumerate(P_)]; r = 4
    for lab, n, k in AWARDS+RIGHTS:
        r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 2, n, '0.000', BLUE); m.put(ws, r, 3, k, 'n1', BLUE); m.put(ws, r, 4, f'=C{r}*10*$D$3', 'px')
        for j in range(5): p = f'{L(5+j)}$2'; m.put(ws, r, 5+j, f'=IF({p}>D{r},B{r}/10*'+(f'(1-D{r}/{p})' if lab.startswith('Opt') else '1')+',0)', '0.000')
        m.put(ws, r, 10, 'Count of shares, always' if k in (0, 4) and lab.startswith(('Perf', 'Rest')) else 'Count of shares, once the price passes the test')
    m.put(ws, r+1, 1, 'Extra ADS', bold=True); [m.put(ws, r+1, 5+j, f'=SUM({L(5+j)}5:{L(5+j)}{r})', '0.000', bold=True) for j in range(5)]
    m.put(ws, r+2, 1, 'As a share of today\'s 36.230'); [m.put(ws, r+2, 5+j, f'={L(5+j)}{r+1}/36.2303540', 'p') for j in range(5)]
    m.put(ws, r+4, 1, 'The rights at A$4 are counted in full in every case, although the test is twice today\'s price. The rights at A$6 to A$18 are treated like options in the share count.'); m.put(ws, r+5, 1, 'New awards from now on are in future stock pay. The units above are not, so nothing is counted twice.')
    ws.column_dimensions['A'].width = 44; ws.column_dimensions['J'].width = 44

AX = 'https://www.asx.com.au/asx/v2/statistics/displayAnnouncement.do?display=pdf&idsId='
GOALS = [('Plant of 125 t a year', 'end 2022', 'Running in 2024, about two years late', 'missed', '02514484'), ('Titan ready to build', '2023', 'Full study only in June 2026; share awards tied to it lapsed', 'missed', '02536681'), ('1,125 t a year at US$42 a kg, US$100M of EBITDA', 'end 2025', 'Output is about 3% of that; loss of US$66.8M in FY26', 'missed', '02690802'),
         ('2,000 t a year', '2026', 'Cut to 1,400 t in 2027', 'missed', '02772843'), ('Ford supply, about US$11M', 'from 2025', 'No sales seen', 'missed', '02856676'), ('EBITDA turns positive', 'end 2026', 'Not yet due, but US$12.6M of running cash went out in the September quarter', 'will miss', '02989876'),
         ('Year-end cash of US$36M to US$40M', 'June 2026', 'US$35.2M, just short', 'just short', '03086452'), ('Titan full study', 'June 2026', 'Published 4 June 2026', 'met', '03101000'), ('New continuous furnace working', '2026', 'Worked in tests', 'met', '03140008'), ('Every step rated at 200 t a year', 'end 2026', 'One step left at the last report', 'open', '03159107')]
def record(m, ws):
    m.title('Record', 'The company\'s dated goals, and what happened to similar companies', 'Goals: data/research.md. Companies: a fixed rule written before the count, losers in.'); m.head(ws, 4, ['Goal', 'Due', 'What happened', 'Result', 'Source']); r = 4
    for a, b, c, d, e in GOALS: r += 1; [m.put(ws, r, 1+j, x) for j, x in enumerate((a, b, c, d, AX+e))]
    r += 2; m.head(ws, r, ['Company', 'Process', 'What happened', 'Result', 'Source']); CS = list(csv.DictReader(open(P/'similar_companies.csv'))); a = r+1
    for x in CS: r += 1; [m.put(ws, r, 1+j, v) for j, v in enumerate((x['company'], x['what'], x['outcome'], x['class'], x['source'], x['list']))]
    r += 2; m.head(ws, r, ['Count', 'Failed', 'Lasted, small', 'Won', 'Companies'])
    cl = lambda x, t: x['class'] if t == 50 else ('WIN' if (x['class'] == 'WIN' and (float(x['sales_usd_m'] or t) >= t)) or (x['class'] == 'PARTIAL' and float(x['sales_usd_m'] or 0) >= t) else 'PARTIAL' if x['class'] == 'WIN' else x['class'])
    for lab, f, t in (('Makers of metal, powder and parts', lambda x: x['list'] != 'C', 50), ('With makers of metal printers', lambda x: True, 50), ('Titanium only', lambda x: x['metal'] == 'ti', 50), ('Listed only, with printers', lambda x: x['listed'] == 'yes', 50), ('Old US energy study only', lambda x: x['list'] == 'A', 50), ('With printers, a win is US$25M of sales', lambda x: True, 25), ('With printers, a win is US$100M of sales', lambda x: True, 100)):
        q = [cl(x, t) for x in CS if f(x)]; r += 1; m.put(ws, r, 1, lab); [m.put(ws, r, 2+j, q.count(c)/len(q), 'p') for j, c in enumerate(('FAIL', 'PARTIAL', 'WIN'))]; m.put(ws, r, 5, len(q), 'i')
    r += 1; m.put(ws, r, 1, 'My odds', bold=True); [m.put(ws, r, 2+j, '='+S(m, n, 'prob'), 'p', bold=True) for j, n in enumerate(CASES)]
    ws.column_dimensions['A'].width = 48; ws.column_dimensions['B'].width = 44; ws.column_dimensions['C'].width = 70; ws.column_dimensions['D'].width = 14; ws.column_dimensions['E'].width = 80
def needs(m, ws):
    m.title('OddsNeeded', 'What today\'s price needs', 'IperionX had US$63,480 of customer receipts in FY26, so growth from sales says nothing. This tab asks for odds instead.')
    v = lambda n: m.val(n, 'val'); pr = m.G['price']; r = 4; m.head(ws, r, ['', 'Value', 'How'])
    def line(lab, f, ft, why='', bold=False): nonlocal r; r += 1; m.put(ws, r, 1, lab, bold=bold); m.put(ws, r, 2, f, ft, bold=bold); m.put(ws, r, 3, why); return r
    a = line('Share price', f'={pr}', 'px'); b = line('Bull case value', '='+v('Bull'), 'px'); c = line('Bear and base together', f"=({S(m,'Bear','prob')}*{v('Bear')}+{S(m,'Base','prob')}*{v('Base')})/({S(m,'Bear','prob')}+{S(m,'Base','prob')})", 'px', 'At my odds against each other')
    m.nd = {'odds': line('Chance of the bull case the price needs', f'=IF(B{b}<=B{a},1,(B{a}-B{c})/(B{b}-B{c}))', 'p', '100% means that even the bull case, certain, does not reach the price', True)}; line('My chance of the bull case', '='+S(m, 'Bull', 'prob'), 'p')
    m.nd['x'] = line('Bull value as a share of the price', f'=B{b}/B{a}', 'p'); m.nd['ti'] = line('Titan at the study\'s own prices, certain, 100% owned, per ADS', f"={m.ti['Study']['npv']}/{m.named['sh_fd0']}", 'px', 'Before permits, before finding US$381M, and at the study\'s 8% rate')
    m.nd['tipct'] = line('The same as a share of the price', f"=B{r}/B{a}", 'p')
    if RERUN:
        T = {x['key']: x for x in RERUN['rows']}; low = f"={S(m,'Bear','prob')}*{v('Bear')}+{S(m,'Base','prob')}*{v('Base')}+{S(m,'Bull','prob')}*{v('Bull')}"
        r += 1; w = line('My weighted value, big idea left out', low, 'px')
        for k, lab, why in (('brok', 'Value today if broker sales come true, certain', 'US$84M in FY28 and US$543M in FY31, bull costs. From WhatIf'), ('plan', 'Value today if every aim of the company comes true, certain', '1,400 t in 2028, 10,000 t of parts, Titan built on plan and all of it kept. From WhatIf')):
            x = line(lab, T[k]['weighted'], 'px', why); m.nd[k] = line('   Chance of it that the price needs', f'=(B{a}-B{w})/(B{x}-B{w})', 'p', 'The rest of the odds are my three cases', True)
    r += 1; g0 = r+1; rows = {x['page']: x for x in csv.DictReader(open(RAWC/'comps_stockanalysis_2026-12-25.csv'))}
    for pg, nm, cur in (('quote/asx/6KA', '6K Additive', 'AUD'), ('quote/asx/3DA', 'Amaero', 'AUD'), ('quote/asx/TTT', 'Titomic', 'AUD'), ('quote/osl/TEKNA', 'Tekna', 'NOK')): line(f'Market value today: {nm}, US$ m', f"={fnum(rows[pg]['market_cap'])}*{market.usd(cur):.5f}", 'm', f"https://stockanalysis.com/{pg}/statistics/")
    q = line('Average of these four small metal powder and parts makers', f'=AVERAGE(B{g0}:B{r})', 'm', 'The lasting group of my count, as the market prices them today', True); y = line('That, per ADS of IperionX today, before any new shares', f"=B{q}/{m.named['sh_fd0']}", 'px'); m.nd['grp'] = y
    m.nd['grpw'] = line('My weighted value if the base case were worth that', f"={S(m,'Bear','prob')}*{v('Bear')}+{S(m,'Base','prob')}*B{y}+{S(m,'Bull','prob')}*{v('Bull')}", 'px', 'A kinder outside view: no cost of new shares, today\'s mood for such stocks lasts', True); m.nd['grpq'] = q
    ws.column_dimensions['A'].width = 62; ws.column_dimensions['C'].width = 70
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
    m.title('Multiples', 'What a buyer pays for a year of sales', 'The project formula at each case\'s own growth, gross margin and operating margin after stock pay, times the industry ratio below. It judges the metal plant only. Titan is not in sales and has its own tab. The bear is a stop and uses no multiple.')
    ind = industry(m, ws, 14); m.head(ws, 4, ['EV / sales', 'FY31, formula', 'FY31, used', 'FY36, formula', 'FY36, used', 'My own peers, FY31 (test only)'])
    for i, (n, own) in enumerate((('Base', 5.0), ('Bull', 6.0))):
        q = 5+i; m.put(ws, q, 1, n+': the middle'); [m.put(ws, q, c, rule_x(m, n, y, 1, ind), 'n2') for c, y in ((2, 5), (4, 10))]; [m.put(ws, q, c, '='+S(m, n, k), 'n2', bold=True) for c, k in ((3, 'exit_s5'), (5, 'exit_s10'))]; m.put(ws, q, 6, own, 'n2', BLUE)
    m.put(ws, 8, 1, 'Fitted on 1,864 past prices, 2013 to 2025. It explains about a third of the spread. The base loses money in FY31 and the bull earns under 5% of sales, and there half of the past companies sold between 0.61 and 1.63 times the middle. So the band is at its widest here.')
    m.put(ws, 9, 1, 'May the formula judge a metal maker? I put twelve through it. Their prices spread 1.8 times around their middle by the formula and 2.8 times by value over plant. The list is in data/processed/multiple_inputs.json.')
    m.put(ws, 10, 1, 'Kind: the bull keeps 38.9% of sales after all plant cost in FY31. Howmet keeps 36.6%, Carpenter 31.2% and ATI 24.9%.')
    m.checks.append(('Multiples: the formula gives the multiples used', '=MAX('+','.join(f'ABS(Multiples!{a}{q}-Multiples!{b}{q})' for q in (5, 6) for a, b in (('B', 'C'), ('D', 'E')))+')<0.011'))
    ws.column_dimensions['A'].width = 88
    for c in 'BCDEFGH': ws.column_dimensions[c].width = 15
def whatif(m, ws):
    m.title('WhatIf', 'One change at a time, whole model rerun', 'US$ per ADS. Pasted by sensitivity.py, which reruns every formula and solves the share price path again. The sales multiple follows the formula at the new growth and margins, unless the line sets it.')
    if not RERUN: return
    m.head(ws, 4, ['Change', *CASES, 'Weighted', 'Start buying, low', 'Start buying, high', 'Signal']); r = 4
    for x in RERUN['rows']: r += 1; m.put(ws, r, 1, x['label']); [m.put(ws, r, 2+j, v, 'px', BLUE) for j, v in enumerate([*x['cases'], x['weighted'], *x['start']])]; m.put(ws, r, 8, x['signal'])
    m.checks.append(('The pasted reruns match the live model (if not, run sensitivity.py again)', '=ABS(WhatIf!E5-('+'+'.join(f"{S(m,n,'prob')}*{m.val(n,'val')}" for n in CASES)+'))<0.02'))
    ws.column_dimensions['A'].width = 84; [setattr(ws.column_dimensions[c], 'width', 14) for c in 'BCDEFGH']
def custom(m, si): return f"={L(m.col['fy', 1])}{m.pos['v_cust']}"

# ---------------------------------------------------------------- charts of our own
def extra_charts():
    ch = sys.modules.get('charts')
    if ch is None or getattr(ch, '_ipx', False): return
    base = ch.run; ch._ipx = True
    def run(t):
        base(t)
        if t == 'IPX': draw(ch)
    ch.run = run
def draw(ch):
    plt = ch.plt; r = load('results.json'); out = P.parents[1]/'charts'; Bw = r['rows']; fys = r['fyl'][1:]; rr = load('reruns.json')
    f, (a, b) = plt.subplots(1, 2, figsize=(8.6, 3.1), gridspec_kw=dict(width_ratios=[1, 1.5]))
    q = ['Dec 25\nto Mar 26', 'Jun 26', 'Sep 26', 'Full at\n200 t rate']; v = [None, 1.4, 8.7, 50]; a.bar(range(3), v[1:], color=['#5b7db1', '#1F3864', '#c9ced6'], width=.6); a.set_xticks(range(3)); a.set_xticklabels(q[1:], fontsize=8.5)
    for i, x in enumerate(v[1:]): a.text(i, x+.8, f'{x:g} t', ha='center', fontsize=9)
    a.set_title('Finished powder made per quarter', fontsize=10); a.set_ylim(0, 58); a.grid(axis='x', visible=False)
    for c in CASES: b.plot(fys, [Bw[c]['t_sold'][y] for y in fys], color=ch.CASE[c], label=f'{c}: tonnes sold')
    b.plot(fys[:4], [200, 1400, None, 10000][:2]+[None, None], 'o', color='#555', ms=5, label='Company aim: rated size'); b.legend(fontsize=8, loc='upper left'); b.set_title('My forecast of tonnes sold, by June year', fontsize=10); f.tight_layout(); plt.savefig(out/'tonnes.png'); plt.close()
    if rr:
        R = {x['key']: x for x in rr['rows']}; bars = [('My weighted value', 'now', '#1F3864'), ('Bull case, certain', 'bull1', '#5b7db1'), ('The same, buyers pay half more', 'bullx', '#5b7db1'), ('Broker sales come true, certain', 'brok', '#9aa5b1'), ('Every company aim met, certain', 'plan', '#9aa5b1')]; vals = [R[k]['weighted'] for _, k, _ in bars]
        f, a = plt.subplots(figsize=(7.4, 2.9)); a.barh(range(len(bars)), vals, color=[c for *_, c in bars], height=.6); a.set_yticks(range(len(bars))); a.set_yticklabels([b_[0] for b_ in bars], fontsize=9); a.invert_yaxis(); a.grid(axis='y', visible=False)
        for i, x in enumerate(vals): a.text(x+(3.6 if abs(x-r['price']) < 4 else 1), i, f'\\${x:.2f}', va='center', fontsize=9)
        a.axvline(r['price'], color='#c8553d', lw=1.4, ls='--'); a.text(r['price']+.8, -.62, f"Price \\${r['price']:.2f}", color='#c8553d', fontsize=8.5, va='center'); a.set_ylim(len(bars)-.4, -1.0); a.set_xlim(0, max(vals)*1.15); a.set_title('What today\'s price needs, US$ per ADS', fontsize=10); f.tight_layout(); plt.savefig(out/'needs.png'); plt.close()

# ---------------------------------------------------------------- inputs
def config():
    extra_charts(); H, src = history(); q = H['Q']['2026-06-30']; date, price = market.close('IPX'); ser = []; Z = '=0'
    def s(k, lab, u, f, v, why, source=JUDG, *seed): ser.append((k, lab, u, f, v, why, source, *seed))
    s('t_sold', 'Titanium sold, tonnes', 't', 'n0', B([3, 8, 15, 20, 25, 30, 35, 40, 45, 50], [5, 25, 80, 180, 300, 420, 530, 630, 720, 800], [10, 75, 260, 600, 1050, 1400, 1800, 2250, 2700, 3200]),
      ['Army test orders repeat but never turn into bulk buying. Fifty tonnes is a small specialist', 'Sales reach the size of the small group that lasted: 6K Additive about US$27M, Tekna about US$26M and Amaero about US$12M, some seven years after their lines started. I put IperionX at nearly twice that in FY31, its seventh year, because the US pays back part of the next plant and the Army already tests its parts. That is kind to it. FY27: orders in hand are under US$1M', 'An order signed by the end of 2027 ships from early 2028. The 1,400 t plant opens in June 2028, runs at 19%, 43% and 75% of its size, and is full in FY32. FY28 and FY31 sales sit near the low end of the broker figures (14M to 150M, and 161M to 909M)'], so('out_q1fy27', 'po_rhein', 'est_rev28', 'fmp_rev_2031')+' ; '+COUNT)
    s('mx_part', 'Share of tonnes sold as finished parts', '%', 'p', B([.6]*10, [.6, .5]+[.45]*8, [.6, .5, .5]+[.45]*7), ['The Army buys bolts, pins and small parts', 'Bolts and pins first, then powder and plate as volume comes', 'More parts than powder, as the company plans'], DECK)
    s('mx_mill', 'Share of tonnes sold as mill products (plate, bar, sheet)', '%', 'p', B([.1]*10, [0, .1, .15]+[.2]*7, [0, .1, .15, .2]+[.25]*6), 'The Navy plate award is still at its first US$0.2M', so('swib_p1'))
    s('p_pow', 'Powder price, US$ a kg', 'US$', 'n0', B([70, 66, 62, 60, 60, 60, 61, 62, 63, 64], [80, 76, 73, 71, 70, 71, 73, 74, 76, 77], [95, 92, 90, 88, 86, 85, 85, 85, 85, 85]), ['The low end of the company\'s own range, and then rivals\' new plants', 'The company now shows 60 to 120. It showed 250 in 2022 and 200 in 2023. 6K Additive is building 1,000 t and Amaero has 480 t, so I go below the middle of 90', 'The middle of the range holds'], so('px_pow_lo', 'px_pow_2022', 'r_6k_cap', 'r_3da_cap'))
    s('p_mill', 'Mill product price, US$ a kg', 'US$', 'n0', B([55, 54, 53, 52, 52, 52, 53, 54, 55, 56], [62, 61, 60, 60, 60, 61, 62, 63, 64, 65], [72, 72, 71, 70, 70, 70, 70, 70, 70, 70]), 'The company shows 50 to 80. Timet, the big sponge-based maker, got 51.95 in 2011', so('px_mill_lo', 'timet_mill_px'))
    s('p_part', 'Finished part price, US$ a kg', 'US$', 'n0', B([300, 270]+[250]*8, [350, 320, 300, 290, 280, 285, 290, 295, 300, 305], [380, 350, 320, 290, 270, 255, 240, 230, 220, 210]), ['The company shows 200 to 1,000 or more. A buyer with a steel part to fall back on pays near the low end', 'Small lots for the Army and industry, 100 to 400 t a year, so above the low end. Then prices rise about 2% a year, less than cost', 'Large volumes. Here the rival is a steel bolt that costs a few dollars a kg, so the price falls towards the low end'], so('px_eng_lo'))
    s('add', 'Tonnes of new yearly capacity paid for in the year', 't', 'n0', B([50]+[0]*9, [100, 100, 0, 0, 150, 150, 150, 100, 100, 50], [400, 800, 0, 0, 400, 500, 500, 500, 400, 300]), ['Building stops when orders do not come', 'A board that has to sell shares at low prices builds for the orders it has. The plant doubles to 400 t by mid 2028, because the US refunds half, and then grows with sales. Five of ten dated goals were missed', 'The whole step to 1,400 t is ready by June 2028, six months to a year after the company\'s date, then more'], so('goal_1400', 'capex_1400')+' ; data/research.md, list of goals')
    s('finish', 'Money to finish the first 200 t, US$ m', '$m', 'm', [12]+[0]*9, 'The September quarter alone took 5.7 of building money and 18.3 of cash in all', Q1)
    s('paid', 'Equipment for the 1,400 t step that is already paid for', '$m', 'm', B([0]*10, [2.2, 2.2]+[0]*8, [4.4, 4.3]+[0]*8), ['Not built', 'Half of it is of use in a smaller step', 'The US had refunded 13.4 on this program by September 2026, of which about 4.7 for the Titan study. The other 8.7 bought equipment that is part of the 75.1'], Q1+' ; '+AR26)
    s('grant', 'Government refunds for building, received', '$m', 'm', B([5, 3]+[0]*8, [8, 8, 6, 3]+[0]*6, [12, 14, 7.7]+[0]*7), ['Refunds follow spending. When spending stops they stop', 'Refunds come only after the company has spent, and its own share of the program rose from 23.6 to 49.2. With less building, less is claimed: see the line on refunds used', 'All 33.7'], so('ibas_left', 'ibas_match_new'))
    s('army', 'Army work, income after its own cost', '$m', 'm', B([.9, .9, .5, .1, .1]+[0]*5, [1.0, 1.5, 1.3, .9, .5]+[0]*5, [1.2, 2.3, 2.7, 2.6, 2.3, 1.9, 1.4, .9, 0, 0]), ['A fifth of the 12.5 already funded. That money buys furnaces and machines, which belong to the US and are not income. The fifth pays staff who are already in my costs', 'A fifth of the whole equipment order (18.5, taken at four fifths, and 1.0 left of the first order), and half of 60% of the 6.9 of options, which is work', 'A fifth of 19.5 of equipment, half of the 6.9 of options, and 30% of a third of the 79.2 left under the ceiling. The ceiling is not an order'], so('to2_fund', 'idiq_left')+' ; '+AR26)
    s('eq_raise', 'Planned share sale in the first half of 2027, net', '$m', 'm', [24.9]+[0]*9, '3.4M ADS (9.4% of the shares, the average of eight sales since 2021) at 10.48, times 70% odds that buyers are there. The same in every case, because nobody knows the case yet. '+P5, so('raise_2026-07_net', 'raise_2026-07_amt'))
    s('cf', 'Plant cost against the company\'s own forecast', 'x', 'n2', B([1.6]*10, [1.3, 1.3, 1.25, 1.25, 1.2, 1.2, 1.15, 1.15, 1.1, 1.1], [1.15, 1.1, 1.1, 1.05]+[1.0]*6), ['First plants of a new kind cost more', 'The forecast is for a full plant and holds no actual figure. In the RAND sample used for SLX and NB in this project, early estimates averaged 62% to 78% of the final cost, or 1.3 to 1.6 times', 'The company is right from FY31'], PLAN)
    s('minrun', 'Least tonnes made in the year', 't', 'n0', B([25, 10]+[0]*8, [30, 40]+[0]*8, [40, 70]+[0]*8), 'The September quarter made 8.7 t of finished powder. The company says output follows demand. It had 19 t in stock, against 5 t I expect it to sell this year', so('out_q1fy27', 'stock_powder'))
    s('fixf', 'Share of the plant\'s fixed cost that is kept', '%', 'p', B([1, .8]+[.35]*8, [1]*10, [1]*10), ['If the board shrinks to the Army work it shuts most furnaces. The whole research line, pilot plant included, was 8.7 in FY24', 'The plant stays open', 'The plant stays open'], AR26)
    s('part_c', 'Cost of making parts from powder, share of the part price', '%', 'p', B([.58]*10, [.55, .52]+[.50]*8, [.50, .48]+[.45]*8), 'The company gives 7 to 30 a kg for pressing only. Parts also need heat, machining and testing. Howmet, the best in this trade, keeps about 31% of sales as EBITDA. These shares give at most that in the bull case', so('press_cost_lo')+' ; companies/IPX/data/raw/comps_stockanalysis_2026-12-25.csv')
    s('mill_c', 'Cost of rolling, US$ a kg', 'US$', 'n0', B([22]*10, [15]*10, [10]*10), 'Inside the company\'s 7 to 30 for pressing. It gives no figure for rolling', so('press_cost_lo'))
    s('rnd_f', 'Research and trial parts, cash', '$m', 'm', B([14, 7, 2, 1, 1, 1, 1, 1, 1, 1], [14, 9, 7, 6, 6, 6, 6, 6, 6.5, 7], [14, 15, 16, 17, 18, 20, 21, 22, 23, 24]), ['Cut to what the Army pays for', 'FY26 was 21.5 before depreciation and included the running of the plant, which now has its own line. The plant line takes about 10 this year. It falls as money gets scarce', 'Rises with success'], AR26)
    s('sga_f', 'Head office and business development, cash', '$m', 'm', B([21, 12, 4, 2.5, 2.5, 2.5, 2.5, 2.5, 2.5, 2.5], [22, 16, 12, 11, 11, 11, 11.5, 12, 12.5, 13], [23, 23, 24, 25, 27, 29, 31, 33, 35, 37]), ['Staff went from 75 to 145 in a year. A small Army supplier needs far less', 'FY26 was about 22: 25.9 of head office costs less the 5.2 settled in shares, 0.7 of depreciation and 1.4 of legal costs, plus 4.05 of business development', 'Rises with success'], AR26)
    s('oneoff', 'Titan study work and one-off costs', '$m', 'm', B([5, 1.5, .5]+[.3]*7, [5.5, 2.5, 2, 1.5, 1.5, 1, 1, 1, 1, 1], [5.5, 4, 3, 2, 2, 2, 2, 2, 2, 2]), 'The move to a US parent costs 2.47. Exploration cost 5.4 in FY26, of which the US refunded 4.6', so('scheme_cost')+' ; '+AR26)
    s('sbc_pct', 'New stock awards, US$ m a year (an amount, not a share of sales)', '$m', 'm', B([4, 2.5, 1.5]+[1]*7, [5, 6, 6, 6, 6, 6, 6, 6.5, 6.5, 7], [6, 9, 10, 11, 12, 13, 14, 15, 16, 17]), 'FY26 was 9.17 and FY25 9.57. FY27 is lower because the 4.5 million units already granted are in the share count, and nothing may be counted twice', AR26)
    s('dep_plant_r', 'Depreciation rate, plant and equipment', '%', 'p', [.09]*10, '3.05 on an average of 33 in FY26', AR26); s('amort_d', 'Amortization of patents', '$m', 'm', [1.3]*10, '1.30 in FY26. Main patents have 10.7 years left', so('pat_life'))
    s('cash_yield', 'Interest earned on cash', '%', 'p', [.04, .037]+[.035]*8, '1.87 on average cash near 45 in FY26 is 4.2%', AR26)
    fall = B([.85, .5, .2, .1, .1, .1, .1, .1, .1, .1], [.85, .4, .4, .4, .4, .5, .6, .6, .7, .7], [.85, .9, 1.1, 1.3, 1.5, 1.8, 2.1, 2.4, 2.7, 3.0])
    s('px_index', 'Price at which new shares are sold, against today\'s price', 'x', 'n2', {n: PATHJ[n][1:] for n in CASES} if PATHJ else fall, 'This year 85% of today\'s price in every case: 8% price cut, the average of eight sales, and 8% fees. After that what buyers of shares pay in that case: the FY31 price at my sales multiple, brought back at the discount rate, then on to the FY36 price. Bear: what a stop in June 2027 would pay. Always less 10%. Solved by path.py. '+P5, so('raise_2026-07_net', 'raise_2026-07_amt'))
    for k, lab, fl, pc, w in (('ar', 'Receivables', [2.5, 1.5]+[1]*8, [.15]*10, '3.28 at June 2026, mostly refunds due. Then about two months of sales'), ('inv', 'Inventory', B([4, 3, 1.5]+[1]*7, [5, 5, 5]+[5]*7, [6, 8, 8]+[8]*7), [.20]*10, '3.91 at June 2026, of which 2.76 is free scrap. Then about ten weeks of sales'), ('oca', 'Prepayments', [1.5]*10, [.01]*10, '1.53 at June 2026'),
                              ('ap', 'Payables', B([8, 4, 2]+[1.5]*7, [9, 8, 7]+[6]*7, [10, 10, 9]+[9]*7), [.12]*10, '10.45 at June 2026, part of it for equipment. Falls as building slows'), ('cl', 'Deferred income (free scrap not yet used)', [1.5, 1, .5]+[0]*7, [0]*10, '1.77 at June 2026'), ('ocl', 'Leave owed to staff', [.7]*10, [.01]*10, '0.74 at June 2026')):
        s(k+'_fl', lab+': floor, US$ m', '$m', 'm', fl, w, AR26); s(k+'_pct', lab+': plus this share of sales', '%', 'p', pc, w, AR26)
    s('draw_new', 'New loans', '$m', 'm', B([0]*10, [0, 5.5]+[0]*8, [0, 11, 0, 0, 25]+[0]*5), ['Lenders stay away', 'Half of the US$11M equipment loan that the US export bank approved in April 2025. It is still not drawn, so I give it even odds', 'The whole of it, and a sixth of the US$150M of tax-free bonds the company may sell. None is sold'], so('exim', 'pab')); s('repay_new', 'Repayment of new loans', '$m', 'm', B([0]*10, [0, 0]+[.7]*7+[.6], [0, 0]+[2]*8), 'Over eight years or more'); s('rate_new', 'Interest rate, new loans', '%', 'p', [.08]*10, 'Ten-year Treasury 5.0% plus three points')
    s('repay_loan', 'Repayment of leases and equipment loans', '$m', 'm', [.6, .6, .5, .5, .5, .4, .3, .2, .2, .2], '0.63 is due within a year', AR26); s('rate_loan', 'Interest rate, leases and equipment loans', '%', 'p', [.08]*10, '0.33 paid on about 4.0 in FY26', AR26)
    c = lambda k, lab, u, f, v, why, so_=JUDG: (k, lab, u, f, v, why, so_)
    scal = [c('prob', 'Probability', '%', 'p', [.50, .39, .11], 'A count. 22 makers of new metals, powders and parts: 55% failed, 41% lasted but stayed small, 5% won. With 7 makers of metal printers: 52%, 31% and 17%. Halfway is 53%, 36% and 11%. Three points go from bear to base, because two of the failures, Boston Metal and Coogee, still exist', COUNT),
        c('wacc', 'Discount rate', '%', 'p', .12, 'Ten-year Treasury 5.0% plus 7 points for a small company without sales that must sell shares every year. Plant and order risk is in the odds and the cases', 'shared/MODEL_GUIDE.md starts at 10% for a profitable company'), c('tg', 'Growth forever', '%', 'p', [.02, .03, .03], 'About the growth of prices. The bear is a small niche'), c('tm', 'Operating margin after year ten, after stock pay', '%', 'p', 0, 'Formula: the margin of the year to June 2036 in the same case. About 7% in base and 18% in bull. Timet made 16.7% in 2011, a good year, as the largest US maker', so('timet_op')), c('ronic', 'Return on new capital after year ten', '%', 'p', [.10, .12, .15], 'About the discount rate; higher in bull'),
        c('tax_rate', 'Tax rate', '%', 'p', .25, 'Federal 21% plus Virginia 6%, which is deductible'), c('dep_cogs', 'Share of depreciation in cost of sales', '%', 'p', .8, 'Plant'), c('am_cogs', 'Share of patent amortization in cost of sales', '%', 'p', 0, 'The company books it in research'), c('sbc_cogs', 'Share of stock pay in cost of sales', '%', 'p', 0, 'One line in the accounts', AR26), c('sbc_rnd', 'Share of stock pay in research', '%', 'p', 0, 'One line in the accounts', AR26),
        c('min_cash', 'Least cash the board holds', '$m', 'm', [8, 20, 30], 'Four to six months of spending. In the bear case only enough to close. It sold shares in July 2026 with 35 in hand', so('raise_2026-07_amt')), c('nol0', 'Tax losses and write-offs already earned', '$m', 'm', 149, '37.2 of unused tax assets at about 25%', so('dta_un')), c('other_claims', 'Titan, value in this case (formula: Titan tab)', '$m', 'm', 0, 'Set by the Titan tab'),
        c('infl', 'Yearly rise in plant and building cost', '%', 'p', .025, 'About the ten-year Treasury less its real yield; the company\'s figures are 2025 money'), c('k_unit', 'Building cost, US$ thousands per yearly tonne', '$k', 'm', 62.6, '75.1M for 1,200 t, contingency in', so('capex_kg')), c('over', 'Building cost against that budget', 'x', 'n2', [1.6, 1.25, 1.0], '63 mines and plants ran over by 25% on average, and large projects that ran over did so by 62%', 'companies/NB/data/spot_check.md, sources there'), c('maint', 'Yearly upkeep, share of building cost', '%', 'p', .03, 'The company\'s 1.4 a kg for repairs is about 2.2%; the rest is replacement', so('cost_1400_rep')),
        c('fx0', 'Plant fixed cost at zero tonnes of capacity, 2025 money', '$m', 'm', 6.07, 'Solved from the company\'s two points: 55 a kg at 200 t and 29 a kg at 1,400 t, both full, with 19.1 a kg variable', so('cost_200', 'cost_1400')), c('fx1', 'Plant fixed cost per 1,000 t of capacity', '$m', 'm', 5.67, 'As above', so('cost_200', 'cost_1400')), c('varc', 'Powder variable cost, US$ a kg', 'US$', 'm', 19.1, 'Materials 14.7, power 3.0, contingency 1.4', so('cost_1400_mat', 'cost_1400_pow')),
        c('ti_pct', 'Titan: share of study value that a buyer pays (study value with yttrium at its past average)', '%', 'p', [.03, .10, .22], 'Eight projects: the average is 8%, the middle 6%. Bear is about the worst third, base a little above the average because the site is in the US, bull the best price paid', 'data/processed/titan_deals.csv ; Titan tab'), c('p_early', 'Chance that a stop comes at the end of 2027 and not in June 2029', '%', 'p', .25, 'Two of eleven failed companies in my list stopped with money left (Liquidmetal, Markforged). '+P5, COUNT),
        c('proc_px', 'Price for the process and plant if the board stops', '$m', 'm', [20, 30, 45], 'Five similar processes sold for 0 to 35, middle 19. More in the better cases, because the US would want the plant kept open. The US keeps title to equipment it paid for', 'Routes tab ; '+so('ibas')), c('close_c', 'Cost of stopping: staff, leases, clean-up', '$m', 'm', 8, 'About four months of pay for 145 people, and leases of 4.2', AR26),
        c('exit_metric', 'Exit basis (2 = sales)', '#', 'i', 2, 'EBITDA is too thin in FY31'), c('exit_eb5', 'EV / EBITDA, FY31', 'x', 'x', 0, 'Not used'), c('exit_s5', 'EV / sales, FY31', 'x', 'x', XM['five'], 'The project formula at each case\'s own growth and margins, times 1.25 because metal makers sell at about twice the formula today. See the Multiples tab. Not used in the bear, which is a stop. My own peers: 5.0 in base, a little over 6K Additive at 4.5, and 6.0 in bull. Tekna trades at 6.1 and Carpenter at 5.3. Buyers paid 5.4 for AP&C, 2.8 for Timet and 1.9 for RTI', 'shared/scripts/fair_multiple.py ; screen/frontier/multiples.md, section 8 ; '+so('timet_mult', 'rti_mult')),
        c('exit_eb10', 'EV / EBITDA, FY36', 'x', 'x', 0, 'Not used'), c('exit_s10', 'EV / sales, FY36', 'x', 'x', XM['ten'], 'Same formula with that year\'s growth and margins. No use in the bear. Deals for scale: RTI 1.9 and Timet 2.8. My own peers: 2.0 and 3.3', 'shared/scripts/fair_multiple.py ; '+so('timet_mult', 'rti_mult')), c('div_ps', 'Dividends per share', '$', 'n2', 0, 'None'),
        c('w_dcf', 'Weight: engine DCF', '%', 'p', 0, 'It leaves out the cost of selling new shares, which is the main cost here. The next line but one replaces it'), c('w_exit', 'Weight: sales multiple in FY31', '%', 'p', [0, .5, .5], 'Half. A bear case has no buyer at a multiple'), c('w_cust', 'Weight: cash flows after new shares; a case is never worth less than a stop', '%', 'p', [1, .5, .5], 'Half; all of the bear case')]
    rows = ['Tonnes', Row('cap', 'Rated capacity, tonnes', 't', 'n0', d='={cap<}+{add<}', d0='=200'), Row('made', 'Tonnes made', 't', 'n0', d='=MAX({t_sold},{minrun})'), Row('use', 'Tonnes sold against rated capacity', '%', 'p', d='={t_sold}/{cap}'), Row('t_part', 'Finished parts, tonnes', 't', 'n0', d='={t_sold}*{mx_part}'), Row('t_mill', 'Mill products, tonnes', 't', 'n0', d='={t_sold}*{mx_mill}'), Row('t_pow', 'Powder, tonnes', 't', 'n0', d='={t_sold}-{t_part}-{t_mill}'),
        'Sales', Row('rev_part_d', 'Finished parts', d='={t_part}*{p_part}/1000'), Row('rev_mill_d', 'Mill products', d='={t_mill}*{p_mill}/1000'), Row('rev_pow_d', 'Powder', d='={t_pow}*{p_pow}/1000'), Row('avgp', 'Average price, US$ a kg', 'US$', 'n0', d='=({rev_part_d}+{rev_mill_d}+{rev_pow_d})/{t_sold}*1000'),
        'Costs', Row('infl_i', 'Cost index, 2025 money = 1', 'x', 'n2', d='={infl_i<}*(1+{s.infl})', d0='=(1+{s.infl})^1.5'), Row('plant_c', 'Powder plant running cost', d='={cf}*{infl_i}*({fixf}*({s.fx0}+{s.fx1}*{cap}/1000)+{s.varc}*{made}/1000)'), Row('unit_c', 'Powder cost per kg sold, US$', 'US$', 'n0', d='={plant_c}/{t_sold}*1000'), Row('make_c', 'Making parts and rolling', d='={rev_part_d}*{part_c}+{t_mill}*{mill_c}/1000'), Row('army_n', 'Army work after its cost, as a negative cost', d='=-{army}'),
        'Building', Row('gross', 'Spending on plants before refunds', d='=({add}*{s.k_unit}/1000*{s.over}+{finish}+{s.maint}*{cap}*{s.k_unit}/1000)*{infl_i}-{paid}'), Row('capex_plant_d', 'Spending on plants after refunds', d='={gross}-MIN({grant},{gross}*0.5)'), Row('gr_used', 'Refunds used (never more than half of spending)', d='={gross}-{capex_plant_d}'),
        'Results of the Routes and Titan tabs (first column only)', *[Row(k, lab, '', f, d=Z) for k, lab, f in RT]]
    for x in rows:
        if not isinstance(x, str): x.agg = None
    costs = [('plant', 'Powder plant', 'cogs', None, None, 'plant_c'), ('make', 'Making parts and rolling', 'cogs', None, None, 'make_c'), ('rnd', 'Research and trial parts', 'rnd', None, None, 'rnd_f'), ('sga', 'Head office and business development', 'sga', None, None, 'sga_f'), ('one', 'Titan study work and one-off costs', 'other', None, None, 'oneoff'), ('army', 'Army work after its cost (income)', 'other', None, None, 'army_n')]
    return dict(ticker='IPX', name='IperionX', cur='USD', gaap='IFRS, per ADS of 10 ordinary shares', ppy=2, stub=0, last_actual='2026-06-30', price=round(price, 2), price_date=date, price_src='Nasdaq close, StockAnalysis daily history, shared/data/raw/px_IPX.json', fy_label=lambda d: f'FY{d:%y}',
        segments=[('part', 'Finished parts'), ('mill', 'Mill products'), ('pow', 'Powder')], hist=H, sources=src, ppe_classes=[('plant', 'Plant and equipment', 'declining')], debt=[('loan', 'Leases and equipment loans'), ('new', 'New loans')],
        globals=[('open_ppe_plant', 'Opening plant and equipment', '$m', q['ppe'], 'm', 'Balance sheet 30 June 2026', AR26), ('open_debt_loan', 'Opening leases and equipment loans', '$m', q['debt'], 'm', 'Balance sheet 30 June 2026', AR26), ('open_debt_new', 'Opening new loans', '$m', 0, 'm', 'None', AR26)],
        scalars=scal, series=ser, qinputs=[*[(f'ph_{k}', f'Share of annual revenue: {n}', '%', 'p', [.3, .7, .35, .65], 'Sales start from almost nothing, so they fall in the second half', JUDG) for k, n in (('part', 'Finished parts'), ('mill', 'Mill products'), ('pow', 'Powder'))],
            ('acq_cash', 'July 2026 share sale, net cash (negative = cash in)', '$m', 'm', [-46.1, 0, 0, 0], '2.275 million ADS at US$21.98, 50.0 before costs. The money came after the June balance sheet; the shares are in the count', so('raise_2026-07_net')), ('adj_equity', 'The same money in equity', '$m', 'm', [46.1, 0, 0, 0], 'As above', so('raise_2026-07_net'))], driver_rows=rows, costs=costs,
        shares=dict(basic=[('ADS, 11 December 2026: 362,303,540 ordinary shares / 10', 36.230354, '2026-12-11', SHR), ('Restricted units and service rights, 4,524,508 / 10', .4524508, '2026-12-11', SHR), ('Performance rights that pay out at A$4, 2,885,000 / 10', .2885, '2026-12-11', SHR)],
            options=[(f'{lab}: x10 x {FX}', round(n/10, 7), round(k*10*FX, 3), SHR) for lab, n, k in AWARDS+[x for x in RIGHTS if x[2] > 4]], converts=[], notes=['All counts are in ADS. One ADS is 10 ordinary shares. The planned US parent swaps one new share for each 10 ordinary shares, so nothing changes per share.', 'New shares sold later are in the forecast share count, not here.']),
        case_story=STORY, val_note='Base and bull: half a sales multiple in FY31, half cash flows after the cost of new shares. Bear: the better of carrying on small and a stop, one chance in four at the end of 2027 and three in four in June 2029. The engine DCF has no weight, because it leaves out the cost of new shares.', verdict='AVOID', custom_note='From the Routes tab: cash flows after new shares. Raised where needed so that no case is worth less than stopping', custom_value=custom,
        extra_tabs={'Routes': hook, 'Titan': lambda m, ws: None, 'Awards': awards, 'Record': record, 'OddsNeeded': needs, 'Multiples': multiples, 'WhatIf': whatif},
        inputs_note='June year end, half-yearly reports. Fiscal year 2027 runs from 1 July 2026 to 30 June 2027. All per share figures are per ADS.', comps_note='Enterprise value and trailing results as published by StockAnalysis on 25 December 2026, in each company\'s own currency. IperionX has no sales to speak of, so its own row means nothing.',
        reverse=dict(m0=0, m0_why='Set to zero. The true figure is far below zero and breaks this method', s2c=2, s2c_why='The plan: 75M of plant for 1,200 t, about 160M of sales', margins=[.10, .15, .20, .25, .30], verdict=['This tab starts from sales of US$63,480. No growth rate means anything from there.', 'Read OddsNeeded instead: it asks what chance of the bull case today\'s price needs.']),
        peers=peers(), comp_gp=None, comp_ebitda=-55.0, comp_src='FY26 operating loss 65.2 after 9.2 of stock pay, before 4.3 of depreciation and 5.2 of costs paid in shares: about -55',
        guidance=[('Sales', 'FY27', None, None, fv('est_rev27'), '{rev@fy1}', 'm', 'One broker says 5.8, another set of figures says 23.1. Customers paid 0.046 in the September quarter and orders in hand are under 1', so('est_rev27')), ('Sales', 'FY28', None, None, fv('est_rev28'), '{rev@fy2}', 'm', 'Needs about 400 t at my prices in the year to June 2028, against 8.7 t made in the September quarter', so('est_rev28')), ('Sales', 'FY29', None, None, 125.5, '{rev@fy3}', 'm', 'One or two brokers', so('fmp_rev_2029')), ('Sales', 'FY31', None, None, 543, '{rev@fy5}', 'm', 'One broker. The low figure in the same set is 161', so('fmp_rev_2031')),
            ('Operating income', 'FY27', None, None, fv('est_op27'), '{ebit@fy1}', 'm', 'Mine includes stock pay and almost no sales', so('est_op27')), ('Free cash flow', 'FY27', None, None, fv('est_fcf27'), '{fcf@fy1}', 'm', 'Brokers expect faster building than I do', so('est_fcf27')), ('Rated capacity, tonnes', 'FY27', 200, 200, None, '{cap@fy1}', 'n0', 'I accept the rating. It is not output', so('goal_200')), ('Rated capacity, tonnes', 'FY28', 1400, 1400, None, '{cap@fy2}', 'n0', 'The date moved from mid 2027 to "2027". Five of ten goals were missed, and orders do not need it yet', so('goal_1400'))],
        unit_econ=[('Tonnes sold', 'n0', '{t_sold}'), ('Rated capacity, tonnes', 'n0', '{cap}'), ('Average price, US$ a kg', 'n0', '{avgp}'), ('Powder cost per kg sold, US$', 'n0', '{unit_c}')], hist_kpis=[('k_expl', 'Exploration cost inside head office line', 'm')],
        summary_notes=['Every per share figure is per ADS of 10 ordinary shares.', 'Government refunds lower building cost and are never sales. Army development money is other income.'], frontier=FRONT)
def fnum(x): return market.num(x.split(' ')[-2]+x.split(' ')[-1][0].upper())
def peers():
    N = {'quote/asx/6KA': ('6K Additive (A$)', '6KA', .73), 'quote/osl/TEKNA': ('Tekna (NOK)', 'TEKNA', .61), 'quote/asx/3DA': ('Amaero (A$)', '3DA', 3.76), 'quote/asx/TTT': ('Titomic (A$)', 'TTT', None), 'stocks/hwm': ('Howmet', 'HWM', None), 'stocks/ati': ('ATI', 'ATI', None), 'stocks/crs': ('Carpenter Technology', 'CRS', None), 'quote/tyo/5727': ('Toho Titanium (JPY)', '5727', None), 'quote/tyo/5726': ('Osaka Titanium (JPY)', '5726', None), 'quote/sha/600456': ('Baoti (CNY)', '600456', None), 'quote/swx/OERL': ('Oerlikon (CHF)', 'OERL', None)}
    out = []; num = lambda x: None if x in ('n/a', '') else market.num(x.split(' ')[-2]+x.split(' ')[-1][0].upper() if 'illion' in x else x)
    for r in csv.DictReader(open(RAWC/'comps_stockanalysis_2026-12-25.csv')):
        if r['page'] in N: n, t, g = N[r['page']]; out.append((n, t, num(r['Enterprise Value']), num(r['Revenue']), (num(r['Gross Profit'])/1e6 if r['page'] == 'quote/asx/6KA' else num(r['Gross Profit'])), num(r['EBITDA']), g, f"https://stockanalysis.com/{r['page']}/statistics/ (25 December 2026)"))
    return sorted(out, key=lambda x: list(v[1] for v in N.values()).index(x[1]))
STORY = {'Bear': 'Army tests end in small repeat orders. Powder prices keep falling as rivals add plants. The board cuts costs, waits, and sells the process, the plant and Titan. One time in four it does so at the end of 2027, otherwise when the money has run down in 2029.',
    'Base': 'IperionX becomes a small specialist like Tekna or 6K Additive. It sells 300 tonnes in the year to June 2031 and 800 five years later, mostly Army and industrial parts. It has to sell many new shares on the way. Titan is sold for a tenth of its study value.',
    'Bull': 'The 1,400 tonne plant is ready by mid 2028 and the company sells that much in the year to June 2032. The Army buys parts in bulk. By 2036 the company sells 3,200 tonnes at the margins of the best titanium parts makers. A buyer pays a good price for Titan.'}
FRONT = dict(title='titanium parts by the ten thousand tonnes', years=10, years_why='To December 2036. The company speaks of more than 10,000 tonnes of parts by 2030. Its dated goals have run one to five years late, so I give it about six more',
    story='The company reaches its own long-term goal, about six years late. Parts pressed from scrap-based powder replace steel and aluminum in army vehicles, trucks, tools and pumps. IperionX sells 10,000 tonnes of parts a year.',
    rev=1500, rev_why='10,000 t at US$150 a kg. Anchors: Timet got 52 a kg for plate and bar in 2011, which is about 96 in 2036 money at 2.5% a year, and a pressed part saves cutting. The company shows 200 and more for parts today, in small lots. My bull case has 210 in FY36 for 1,440 t of parts. For scale, the whole world used 108,080 t of titanium mill products in 2011 (Timet 10-K); a 2002 US energy study saw 5,000 to 10,000 t a year of new military use if the cost fell (https://info.ornl.gov/sites/publications/Files/Pub57770.pdf)',
    margin=.20, margin_why='After depreciation and stock pay. My bull case reaches 18% at 3,200 t. Timet made 16.7% in 2011', mult=15, mult_why='About 20 times after-tax profit, for a company still growing', net_cash=-200, net_cash_why='6,800 t more than the bull case costs about 675M with stocks. About 150M comes from the bull case\'s cash, 325M from new ADS and 200M from loans',
    shares=67, shares_why='Bull case count in FY36 (about 53 million) and 14 million new ADS to pay for plants', my_odds=.03, my_odds_why='None of the 29 similar companies made a metal cheap enough to change what everyday things are made of. One more try makes one in thirty. These odds come out of the bull case\'s odds, so the weighted value uses them once', notes=['The bull case already sells 3,200 tonnes, of which 1,440 are parts. This is about seven times as many parts.', 'The size was changed after the review, see data/spot_check.md part 5.', 'With my odds set to zero the signal is the same; see WhatIf.'])
