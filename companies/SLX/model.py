"""Silex Systems (ASX: SLX) model configuration. Statements in A$ millions; the plant is modelled in US$ millions and converted at one stated rate.
Main value = plant projects one by one, each cash flow multiplied by the chance of getting that far (rNPV), FY27 to FY66.
Flow: Inputs -> case sheets (constants) -> Plant_Bear / Plant_Base / Plant_Bull -> back into the case sheets (statements to FY36) -> Valuation.
GLE is never consolidated: Silex books one line (equity method), so the stake sits inside property, plant and equipment here and its result inside other operating items.
Sources: data/research.md, data/processed/accounts.csv and facts.csv."""
import csv, json, os, sys
from collections import defaultdict
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'shared/scripts'))
from modelkit import Row, CASES, L, F
import market
P = Path(__file__).parent/'data/processed'
A = lambda i: f'https://www.asx.com.au/asx/v2/statistics/displayAnnouncement.do?display=pdf&idsId={i}'
AR26, OFF, AGMD, SHR, QSI, KY = A('03131000'), A('03138941'), A('03153222'), A('03176972'), A('03178375'), A('03076524')
TALK = 'https://stockanalysis.com/quote/asx/SLX/transcripts/751884-mining-forum-americas-2026/ (machine transcript, Sept 2026)'
AGM = 'https://stockanalysis.com/quote/asx/SLX/transcripts/752162-agm-2026/ (machine transcript, Oct 2026)'
AGM24 = 'https://stockanalysis.com/quote/asx/SLX/transcripts/248170-agm-2024/ (machine transcript, Nov 2024)'
EIS, LIC = 'https://www.nrc.gov/docs/ML2628/ML26286A042.pdf', 'https://www.nrc.gov/docs/ML2624/ML26244A185.pdf'
CCO = 'https://www.cameco.com/sites/default/files/documents/2026%20Q3%20MD%26A%2C%20FS%20%26%20Notes.pdf'
CCO25 = 'https://www.cameco.com/sites/default/files/documents/CCO-2025-Q4-MDA-FS-Notes.pdf'
UPX, RBA = 'https://www.cameco.com/invest/markets/uranium-price', 'RBA F11.1, 24 Dec 2026, shared/data/raw/rba_fx.csv'
RAND = 'https://www.osti.gov/servlets/purl/6207657 (RAND R-2569-DOE, 1981, table 4.1)'
NRCGC = 'https://www.nrc.gov/facilities-safety/fuel-cycle-facilities/new-fuel-cycle-facility-licensing/gas-centrifuge-enrichment-facility-licensing'
CONS = 'https://stockanalysis.com/quote/asx/SLX/forecast/ (one analyst, 8 Dec 2026)'
LOAN = 'https://www.energy.gov/documents/doe-edf-title-17-energy-financing-program-guidance-2026-05-13'
LOAN20 = 'https://www.energy.gov/sites/prod/files/2020/01/f70/DOE-LPO_Advanced_Nuclear_Loan_Guarantee_Solicitation_16Jan20.pdf'
BRK21 = 'https://www2.asx.com.au/content/dam/asx/documents/unlinked-docs/broker-reports/2021/slx-initiation-july-21.pdf'
JUDG = 'Judgment'; FX = .6519
Y0, YN = 2027, 2066; NY = YN-Y0+1; C0 = 5; yc = lambda y: L(C0+y-Y0)
TEST = json.loads(os.environ.get('SLX_TEST', '{}'))                       # used by sensitivity.py only
RERUN = json.loads((P/'reruns.json').read_text()) if (P/'reruns.json').exists() else {}
RT_ = RERUN.get('tests', {})
SEGS = [('gle', 'Work for GLE and milestones'), ('roy', 'SILEX royalty from GLE'), ('qsi', 'Quantum silicon'), ('iqe', 'IQE royalty')]

# ---------------------------------------------------------------- history
def raw():
    D = defaultdict(dict); U = {}
    for r in csv.DictReader(open(P/'accounts.csv')):
        if r['value_aud']: D[r['period']][r['line']] = float(r['value_aud'])/1e6; U[r['period'], r['line']] = r['source_url']
    for y, s1, sh in ((2022, .409136, 196.045799), (2023, .809571, 214.689478), (2024, 1.165558, 236.105418), (2025, 1.765658, 237.492255), (2026, 2.018278, 272.544201)):   # share awards by half: 4D equity statements. Weighted shares: annual EPS notes
        t = D[f'FY{y}']['share_based_payment_expense']; D[f'1H{y}']['share_based_payment_expense'] = s1; D[f'2H{y}']['share_based_payment_expense'] = t-s1; D[f'FY{y}']['sh'] = D[f'2H{y}']['sh'] = D[f'1H{y}']['sh'] = sh
        i = D[f'FY{y}'].get('royalty_IQE_cREO', 0); D[f'1H{y}']['iqe'] = i/2; D[f'2H{y}']['iqe'] = i/2; D[f'FY{y}']['iqe'] = i
    return D, U
def mapped(d, b):
    z = lambda k, s=d: s.get(k, 0.0); g = z('share_of_GLE_loss_51pct')
    o = {'seg_gle': d['revenue_contracts']-d['iqe'], 'seg_roy': 0.0, 'seg_qsi': 0.0, 'seg_iqe': d['iqe'], 'rev': d['revenue_contracts'], 'cogs': 0.0, 'rnd': -z('rnd_materials'),
         'sga': -(z('employee_benefits')+z('consultants_professional')+z('printing_postage_etc')+z('property_outgoings')+z('other_expenses')+z('depreciation_amortisation')), 'other_opex': -(z('other_income')+z('net_fx')+z('net_impairment')+g),
         'int_exp': -z('finance_costs'), 'int_inc': z('interest_revenue'), 'tax': -z('income_tax'), 'da': -z('depreciation_amortisation')-g, 'sbc': z('share_based_payment_expense'), 'shares_wtd': d['sh'], 'ni_rep': d['net_loss'],
         'cfo': d['net_operating_cash'], 'capex': -(z('capex_ppe')+z('proceeds_sale_ppe')+z('contributions_to_GLE')), 'acq': 0.0, 'cfi_oth': z('payments_term_deposits')+z('proceeds_term_deposits')+z('payments_dual_currency_deposits')+z('proceeds_dual_currency_deposits')+z('proceeds_sale_IQE_shares'),
         'equity_iss': z('share_issues_net'), 'cff_oth': z('lease_principal'), 'fx': z('fx_on_cash'), 'dcash_rep': d['net_change_cash']+z('fx_on_cash'), 'k_gle': -z('contributions_to_GLE'), 'k_loss': -g, 'k_mile': z('milestone_revenue_GLE')}
    o.update({'cash': b['cash']+b['term_deposits']+b['dual_currency_term_deposits'], 'ar': b['trade_other_receivables'], 'inv': 0.0, 'oca': b['other_current_assets']+b['IQE_shares_fvoci']+b['derivatives'], 'ppe': b['ppe']+b['equity_method_investment_GLE'], 'intang': 0.0, 'goodwill': 0.0,
              'onca': b['right_of_use_assets'], 'ap': b['trade_other_payables'], 'cl': 0.0, 'ocl': b['provisions_current']+b['lease_liabilities_current'], 'debt': 0.0, 'oncl': b['provisions_non_current']+b['lease_liabilities_non_current'], 'equity': b['net_assets'], 'assets_rep': b['total_assets'], 'k_carry': b['equity_method_investment_GLE']})
    return o
def halves():
    D, U = raw(); out = []
    for y in range(2022, 2027): out += [(f'1H{y}', f'{y-1}-12-31', y), (f'2H{y}', f'{y}-06-30', y)]
    return D, U, [(p, e) for p, e, y in out if e in D]
def history():
    D, U, hs = halves(); H = {'A': {f'{y}-06-30': mapped(D[f'FY{y}'], D[f'{y}-06-30']) for y in range(2022, 2027)}, 'Q': {}}
    for p, e in hs: H['Q'][e] = mapped(D[p], D[e])
    src = [(ln, 'A' if p[0] == 'F' else 'H' if p[1] == 'H' else 'Date', p, round(D[p][ln], 6), 'accounts.csv', '', u, '2026-12-24') for (p, ln), u in U.items() if not p.startswith('2H')]
    for r in csv.DictReader(open(P/'facts.csv')): src.append((r['description'], '', r['period_or_asof'], f"{r['value']} {r['unit']}", 'facts.csv '+r['id'], r['type'], r['source_url'], '2026-12-24'))
    return H, src

# ---------------------------------------------------------------- plant sheets
BL = ['on', 'px', 'rev', 'cost', 'ebitda', 'capex', 'dopen', 'int', 'draw', 'rep', 'da', 'tb', 'pool', 'tax', 'wc', 'eq', 'dist', 'np', 'proj', 'roy']      # rows of one project
R0 = 42; RT, RDF, RIX, RIP = R0+1, R0+2, R0+3, R0+4
BK = {}; _r = RIP+2
for k in (1, 2, 3): BK[k] = {'h': _r, **{b: _r+1+i for i, b in enumerate(BL)}}; _r += len(BL)+2
SI = ['alive', 'contrib', 'stk', 'eqs', 'dists', 'eqm', 'distm', 'roy1', 'roym', 'mile', 'geh', 'exit', 'glel', 'corp', 'sbc', 'rec', 'oi', 'qrev', 'qcost', 'iqe', 'ebt', 'nolp', 'tax', 'wc', 'tot', 'nv']
RS = {'h': _r, **{b: _r+1+i for i, b in enumerate(SI)}}; _r += len(SI)+2
FU = ['cf', 'rcf', 'rnv', 'copen', 'raise', 'cclose', 'ipx', 'new', 'sh', 'w']
RF = {'h': _r, **{b: _r+1+i for i, b in enumerate(FU)}}
VR = ['cash', 'pre', 'p1', 'p2', 'r1', 'r2', 'mil', 'exit', 'qsi', 'iso', 'corp', 'tax', 'wc', 'disc', 'opt']; SV = {k: 6+i for i, k in enumerate(VR)}
VL = {'cash': 'Cash and term deposits, June 2026', 'pre': 'Less: payments into GLE before the decision', 'p1': 'First plant: 51% of profits less equity paid in', 'p2': 'Enrichment buildings: 51% of profits less equity paid in', 'r1': 'Royalty on the first plant', 'r2': 'Royalty on enrichment buildings', 'mil': 'Milestones due, less the bill to GE-Hitachi',
      'exit': 'Sale of the stake if there is no plant or it would lose money, less closure cost', 'qsi': 'Quantum silicon', 'iso': 'Allowance for medical isotopes', 'corp': 'Head office and stock pay, net of refunds and work for GLE', 'tax': 'Australian tax', 'wc': 'Working capital and small capital spending', 'disc': 'Cost of selling new shares at a discount', 'opt': 'Cost of the Cameco option'}
R_TOT, R_SH, R_PS, R_LO, R_HI = 6+len(VR), 7+len(VR), 8+len(VR), 9+len(VR), 10+len(VR); KX = R_HI+2    # KX.. = key facts block

TB = lambda u: f'IF({u}<=80,63+({u}-60)*(76-63)/20,IF({u}<=100,76+({u}-80)*(88-76)/20,IF({u}<=120,88+({u}-100)*(94-88)/20,94+({u}-120)*(99-94)/20)))'   # Cameco 2030 price table, Q3 2026 report
def case_sheet(si):
    n = CASES[si]
    def f(m, ws):
        t = f'Plant_{n}'; m.title(t, f'Plant projects, {n} case', f'US$ millions for GLE (100%, as if built), then A$ millions for Silex after chances. June years. US${FX} per A$1 (24 December 2026). Constants come from Inputs through the {n} sheet.')
        S = lambda k: f'{n}!$D${m.sr[k]}'; sc = lambda k, y: f"{n}!{L(m.col['fy', y-2026])}${m.pos[k]}"; w, fx = S('wacc'), S('fx'); a, z = yc(Y0), yc(YN); H = f'${R0}'
        rng = lambda r: f'${a}${r}:${z}${r}'
        def row(r, lab, unit, fmt, fn, tot=None, bold=False):
            m.put(ws, r, 1, lab, bold=bold); m.put(ws, r, 2, unit)
            for y in range(Y0, YN+1):
                v = fn(y, yc(y), yc(y-1) if y > Y0 else None, yc(y+1) if y < YN else None)
                if v is not None: m.put(ws, r, C0+y-Y0, v, fmt, bold=bold)
            if tot == 'pv': m.put(ws, r, 3, f'=SUMPRODUCT({rng(r)},{rng(RDF)})', 'm', bold=True)
            if tot == 'sum': m.put(ws, r, 3, f'=SUM({rng(r)})', 'm', bold=True)
        m.head(ws, R0, ['Line', 'Unit', 'Value today', '']+list(range(Y0, YN+1)))
        row(RT, 'Years from today (mid-year)', 'yrs', '0.00', lambda y, c, p, q: f'=MAX(0,(DATE({c}{H}-1,12,31)-{m.G["valdate"]})/365)'); row(RDF, 'Discount factor', 'x', '0.000', lambda y, c, p, q: f'=1/(1+{w})^{c}{RT}')
        row(RIX, 'Cost index, 2026 = 1', 'x', '0.000', lambda y, c, p, q: f'=(1+{S("infl")})^({c}{H}-2026)'); row(RIP, 'Price index, 2030 = 1', 'x', '0.000', lambda y, c, p, q: f'=(1+{S("infl")})^({c}{H}-2030)')
        # --- key facts of the case
        V = lambda x: f'(2*{x}-1)*LN({x}/(1-{x}))'; fa, ta = S('fa'), S('ta'); K = {}
        facts = [('fr', 'Tonnes of tails fed per tonne of natural-grade uranium', f'=(0.00711-{ta})/({fa}-{ta})', 'n2'), ('swu', 'Enrichment work in the first plant at full rate (M SWU a year)', None, 'n2'), ('life', 'Years the tails last (company says up to 30)', None, 'i'),
                 ('arp', 'Price received, US$ a pound, 2030 money', f'=({TB(S("u_spot"))}+{S("u_leg")}*({S("u_spot")}-{TB(S("u_spot"))}))*(1-{S("sellc")})', 'px'),
                 ('cap', 'First plant capital cost net of grants, US$ m, 2026 money', f'={S("cap1")}-{S("gov")}', 'm0'), ('irr1', 'First plant: yearly return on the owners\' equity', None, 'p'), ('irrp', 'First plant: yearly return on all capital, after tax', None, 'p'), ('go2', 'Build the 2M SWU building? (1 = clears the hurdle)', None, 'i'), ('go3', 'Build the next 4M SWU?', None, 'i'), ('keep', 'Owners keep the first plant after start-up? (0 = lenders take it)', None, 'i'), ('go1', 'Silex pays its half? (1 = yes; 0 = its half would lose money or a sale is worth more, so it sells)', None, 'i'), ('pre', 'Value per share before the loss limit, A$', f'=C{R_TOT}/C{R_SH}', 'px'),
                 ('pfund', 'Chance the first plant is funded', f'={S("pt")}*{S("pf")}', 'p'), ('pwork', 'Chance the first plant is funded and works', f'={S("pt")}*{S("pf")}*{S("pw")}', 'p')]
        for i, (k, lab, fm, ft) in enumerate(facts): K[k] = f'$C${KX+1+i}'; m.put(ws, KX+1+i, 1, lab)
        fm = {k: v for k, _, v, _ in facts}; fm['swu'] = f'={S("tpy")}*({V("0.00711")}+({K["fr"]}-1)*{V(ta)}-{K["fr"]}*{V(fa)})/1000'; fm['life'] = f'=MIN(30,INT({S("tails")}*{S("avail")}/({K["fr"]}*{S("tpy")}*{S("cf")})))'
        fm['irr1'] = f'=IFERROR(IRR({rng(BK[1]["eq"]+0).replace(str(BK[1]["eq"]), str(BK[1]["np"]+100))},0.1),0)'
        m.sec(ws, KX, 'Key facts of this case', 6)
        # --- project blocks
        P_ = {1: dict(name='Project 1: tails to natural-grade uranium (up to 5M pounds a year)', yc=S('yc1'), nc=S('nc1'), yo=S('yo1'), nr=S('nr1'), cap=K['cap'], life=K['life'], vol=S('lbs'), swu=K['swu'], px=K['arp'], cost=f'{S("lbs")}*{S("cost_lb")}')}
        for k, sz, step in ((2, 2, 0), (3, 4, S('gap3'))): y1 = f'({S("yo1")}+{S("gap2")}+{step})'; P_[k] = dict(name=f'Project {k}: reactor-grade enrichment, {sz}M SWU a year', yc=y1, nc='3', yo=f'({y1}+3)', nr='3', cap=f'{sz}*{S("cap_swu")}'+('' if k == 2 else f'*{S("learn")}'), life='30', vol=str(sz), swu=str(sz), px=S('p_swu'), cost=f'{sz}*{S("c_swu")}')
        for k, q in P_.items():
            b = BK[k]; m.sec(ws, b['h'], q['name']+'. 100% of GLE, as if it is built and works', C0+NY-1)
            on = lambda c: f'AND({c}{H}>={q["yo"]},{c}{H}<{q["yo"]}+{q["life"]})'; con = lambda c: f'{c}{H}<{q["yo"]}'; ds, rd = S('dshare'), S('drate'); el = S('early'); ramp = f'({q["nr"]}-1)'; inst = lambda c: f'({el}+(1-{el})*MIN(1,({c}{H}-{q["yo"]})/{ramp}))'
            row(b['on'], 'Output as share of design', '%', 'p', lambda y, c, p, _: f'=IF({on(c)},MIN(1,({c}{H}-{q["yo"]}+0.5)/{q["nr"]})*{S("cf")},0)')
            row(b['px'], 'Price received, US$ a '+('pound' if k == 1 else 'SWU'), 'US$', 'm', lambda y, c, p, _: f'={q["px"]}*{c}{RIP}')
            row(b['rev'], 'Revenue', 'US$m', 'm', lambda y, c, p, _: f'={q["vol"]}*{c}{b["on"]}*{c}{b["px"]}', bold=True)
            row(b['cost'], 'Running cost, incl. royalty to Silex'+(' and tails bought, net of conversion value; before output, GLE costs outside the building budget' if k == 1 else ''), 'US$m', 'm', lambda y, c, p, _: f'=IF({on(c)},{q["cost"]}*{c}{RIX}*({S("fixs")}*{inst(c)}+(1-{S("fixs")})*{c}{b["on"]}),'+(f'IF(AND({c}{H}>={q["yc"]},{con(c)}),{S("owner")}*{c}{RIX},0)' if k == 1 else '0')+')')
            row(b['ebitda'], 'EBITDA', 'US$m', 'm', lambda y, c, p, _: f'={c}{b["rev"]}-{c}{b["cost"]}', bold=True)
            row(b['capex'], 'Construction cost (most before first output, the rest while output climbs)', 'US$m', 'm', lambda y, c, p, _: f'=IF(AND({c}{H}>={q["yc"]},{c}{H}<{q["yc"]}+{q["nc"]}),{el}*{q["cap"]}/{q["nc"]},IF(AND({c}{H}>={q["yo"]},{c}{H}<{q["yo"]}+{ramp}),(1-{el})*{q["cap"]}/{ramp},0))*{c}{RIX}', 'sum')
            row(b['dopen'], 'Project debt, start of year', 'US$m', 'm', lambda y, c, p, _: '=0' if p is None else f'={p}{b["dopen"]}+{p}{b["draw"]}-{p}{b["rep"]}')
            row(b['int'], 'Interest', 'US$m', 'm', lambda y, c, p, _: f'={c}{b["dopen"]}*{rd}')
            row(b['draw'], 'Debt drawn (its share of building cost, and of interest until start-up)', 'US$m', 'm', lambda y, c, p, _: f'={ds}*({c}{b["capex"]}+IF({con(c)},{c}{b["int"]},0))', 'sum')
            row(b['rep'], 'Debt repaid, equal instalments from the year after full rate', 'US$m', 'm', lambda y, c, p, _: f'=IF({c}{H}>{q["yo"]}+{q["nr"]},MIN({c}{b["dopen"]},$C{b["draw"]}/{S("dten")}),0)')
            row(b['da'], 'Depreciation (straight line, books and tax)', 'US$m', 'm', lambda y, c, p, _: f'=IF(AND({c}{H}>={q["yo"]},{c}{H}<{q["yo"]}+{S("dlife")}),SUMPRODUCT(({rng(R0)}<{q["yo"]})*({rng(b["int"])}+{rng(b["capex"])}))/{S("dlife")},0)+IF(AND({c}{H}>={q["yo"]}+{ramp},{c}{H}<{q["yo"]}+{ramp}+{S("dlife")}),SUMPRODUCT(({rng(R0)}>={q["yo"]})*{rng(b["capex"])})/{S("dlife")},0)')
            row(b['tb'], 'Profit before tax', 'US$m', 'm', lambda y, c, p, _: f'={c}{b["ebitda"]}-{c}{b["da"]}-IF({con(c)},0,{c}{b["int"]})')
            row(b['pool'], 'Tax losses at year end', 'US$m', 'm', lambda y, c, p, _: (f'=MAX(0,'+(S("nolus") if k == 1 else '0')+f'-{c}{b["tb"]})' if p is None else f'=MAX(0,{p}{b["pool"]}-{c}{b["tb"]})'))
            row(b['tax'], 'US tax', 'US$m', 'm', lambda y, c, p, _: f'={S("ustax")}*MAX(0,{c}{b["tb"]}-'+('0' if p is None else f'{p}{b["pool"]}')+')')
            row(b['wc'], 'Rise in working capital', 'US$m', 'm', lambda y, c, p, _: f'={S("wcp")}*({c}{b["rev"]}-'+('0' if p is None else f'{p}{b["rev"]}')+')')
            row(b['eq'], 'Equity paid in by both owners during building', 'US$m', 'm', lambda y, c, p, _: f'=IF({con(c)},{c}{b["capex"]}+{c}{b["int"]}-{c}{b["draw"]}-{c}{b["ebitda"]},0)', 'sum')
            row(b['dist'], 'Cash to the owners after debt service, tax and later building (negative = extra call)', 'US$m', 'm', lambda y, c, p, _: f'=IF({con(c)},0,{c}{b["ebitda"]}-{c}{b["tax"]}-{c}{b["wc"]}-{c}{b["int"]}-{c}{b["rep"]}-{c}{b["capex"]}+{c}{b["draw"]})', 'pv', True)
            row(b['np'], 'Net profit', 'US$m', 'm', lambda y, c, p, _: f'={c}{b["tb"]}-{c}{b["tax"]}')
            row(b['proj'], 'Cash flow before any debt', 'US$m', 'm', lambda y, c, p, _: f'={c}{b["ebitda"]}-{c}{b["tax"]}-{c}{b["wc"]}-{c}{b["capex"]}')
            row(b['roy'], 'Royalty owed to Silex (rate x SWU x price)', 'US$m', 'm', lambda y, c, p, _: f'={S("roy")}*{q["swu"]}*{c}{b["on"]}*{S("p_swu")}*{c}{RIP}', 'pv')
        hur = lambda k: f'SUMPRODUCT(({rng(BK[k]["dist"])}-{rng(BK[k]["eq"])})/(1+{w})^{rng(RT)})'
        # equity flow helper row, used by IRR
        rh = RF['w']+2; row(rh, 'First plant: cash to and from the owners', 'US$m', 'm', lambda y, c, p, _: f'={c}{BK[1]["dist"]}-{c}{BK[1]["eq"]}')
        fm['irr1'] = f'=IFERROR(IRR({rng(rh)},0.1),"loss")'; fm['irrp'] = f'=IFERROR(IRR({rng(BK[1]["proj"])},0.1),"loss")'; fm['go2'] = f'=IF({hur(2)}>0,1,0)'; fm['go3'] = f'=IF({hur(3)}>0,1,0)'; fm['keep'] = f'=IF($C{BK[1]["dist"]}>0,1,0)'; roypv = f'($C{RS["roy1"]}+$C{RS["roym"]})'; salep = f'{K["pfund"]}*{S("resid")}/{fx}'; dtc = f'SUMPRODUCT(({rng(R0)}={S("yc1")})*{rng(RDF)})'
        fm['go1'] = f'=IF(OR({S("force")}=1,$C{RS["stk"]}+{roypv}>=MAX({roypv},{salep}*{dtc})),1,0)'; topup = f'MAX(0,{salep}-{roypv}/{dtc})'
        for i, (k, lab, _, ft) in enumerate(facts): m.put(ws, KX+1+i, 3, fm[k], '0.0%;"below "0%' if k in ('irr1', 'irrp') else ft, bold=True)
        # --- Silex share
        s = RS; m.sec(ws, s['h'], 'Silex: its share, multiplied by the chance of getting there. A$ millions', C0+NY-1); pt, pf, pw = S('pt'), S('pf'), S('pw'); fund, work = K['pfund'], K['pwork']; st = S('stake'); lk = f'(1-{S("leak")})'
        p2, p3 = f'({work}*{S("pe2")}*{K["go2"]})', f'({work}*{S("pe2")}*{S("pe3")}*{K["go2"]}*{K["go3"]})'; T1, TC, TO = S('yt'), S('yc1'), S('yo1'); B = BK; go = K['go1']; lkd = lambda c, k: f'{c}{B[k]["dist"]}*IF({c}{B[k]["dist"]}>0,{lk},1)'
        row(s['alive'], 'Chance the uranium programme is alive', '%', 'p', lambda y, c, p, _: f'=IF({c}{H}<={T1},1,IF({c}{H}<{TC},{pt},IF({c}{H}<{TO},{fund},IF({c}{H}<{TO}+{K["life"]},{work},0))))')
        row(s['contrib'], 'Paid into GLE before the investment decision', 'A$m', 'm', lambda y, c, p, _: (f'=IF({c}{H}<{TC},{sc("gle_pay", y)}*{c}{s["alive"]},0)' if y <= 2036 else '=0'), 'pv')
        row(s['stk'], 'Test: cash to and from all plants if Silex pays its half, less the discount on new shares sold to pay for the first', 'A$m', 'm', lambda y, c, p, _: f'={st}/{fx}*(-{S("disc")}/(1-{S("disc")})*{fund}*({c}{B[1]["eq"]}+MAX(0,-{c}{B[1]["dist"]}))+{work}*{K["keep"]}*{lkd(c,1)}-{fund}*{c}{B[1]["eq"]}+{p2}*({lkd(c,2)}-{c}{B[2]["eq"]})+{p3}*({lkd(c,3)}-{c}{B[3]["eq"]}))', 'pv')
        row(s['eqs'], 'Equity paid into the first plant', 'A$m', 'm', lambda y, c, p, _: f'={go}*{st}*{fund}*{c}{B[1]["eq"]}/{fx}', 'pv')
        row(s['dists'], 'Cash received from the first plant', 'A$m', 'm', lambda y, c, p, _: f'={go}*{st}*{work}*{K["keep"]}*{lkd(c,1)}/{fx}', 'pv')
        row(s['eqm'], 'Equity paid into enrichment buildings', 'A$m', 'm', lambda y, c, p, _: f'={go}*{st}*({p2}*{c}{B[2]["eq"]}+{p3}*{c}{B[3]["eq"]})/{fx}', 'pv')
        row(s['distm'], 'Cash received from enrichment buildings', 'A$m', 'm', lambda y, c, p, _: f'={go}*{st}*({p2}*{lkd(c,2)}+{p3}*{lkd(c,3)})/{fx}', 'pv')
        row(s['roy1'], 'Royalty, first plant', 'A$m', 'm', lambda y, c, p, _: f'={work}*{c}{B[1]["roy"]}/{fx}', 'pv'); row(s['roym'], 'Royalty, enrichment buildings', 'A$m', 'm', lambda y, c, p, _: f'=({p2}*{c}{B[2]["roy"]}+{p3}*{c}{B[3]["roy"]})/{fx}', 'pv')
        row(s['mile'], 'Milestones from GLE (half at the decision, half at first output)', 'A$m', 'm', lambda y, c, p, _: f'={S("mil")}/2/{fx}*(({c}{H}={TC})*{fund}+({c}{H}={TO})*{work})', 'pv')
        row(s['geh'], 'Deferred price owed to GE-Hitachi, four yearly payments', 'A$m', 'm', lambda y, c, p, _: f'=IF(AND({c}{H}>={TO}+2,{c}{H}<{TO}+6),{S("geh")}/4/{fx}*{work},0)', 'pv')
        row(s['exit'], 'Sale of the stake if no plant is funded, or if Silex does not pay its half; less closure cost if the test fails', 'A$m', 'm', lambda y, c, p, _: f'=({c}{H}={TC})*{pt}*(1-{pf})*{S("resid")}/{fx}+({c}{H}={TC})*(1-{go})*{topup}-({c}{H}={T1}+1)*(1-{pt})*{S("close")}', 'pv')
        row(s['glel'], 'Silex share of GLE loss (profit if negative), incl. write-off if the plant fails', 'A$m', 'm', lambda y, c, p, _: f'={S("lossr")}*{c}{s["contrib"]}-{go}*{st}*({work}*{K["keep"]}*{c}{B[1]["np"]}+{p2}*{c}{B[2]["np"]}+{p3}*{c}{B[3]["np"]})/{fx}*({c}{H}>={TO})+({c}{H}={TO})*{go}*({fund}-{work}*{K["keep"]})*{st}*$C{B[1]["eq"]}/{fx}')
        tail = lambda r, k: (lambda y, c, p, _: f'={sc(k, y)}' if y <= 2036 else f'={p}{r}*(1+{S("infl")})*IF({p}{s["alive"]}=0,0,{c}{s["alive"]}/{p}{s["alive"]})')
        row(s['corp'], 'Head office and own research, cash', 'A$m', 'm', tail(s['corp'], 'corp_c'), 'pv'); row(s['sbc'], 'Stock pay', 'A$m', 'm', tail(s['sbc'], 'sbc_pct'), 'pv'); row(s['rec'], 'Work billed to GLE', 'A$m', 'm', tail(s['rec'], 'rec_d'), 'pv'); row(s['oi'], 'Research tax refund and grants', 'A$m', 'm', tail(s['oi'], 'oi_c'), 'pv')
        row(s['qrev'], 'Quantum silicon sales', 'A$m', 'm', lambda y, c, p, _: f'={sc("rev_qsi_d", y)}' if y <= 2036 else f'={p}{s["qrev"]}*(1+{S("infl")})*({c}{H}<=2046)', 'pv'); row(s['qcost'], 'Quantum silicon running cost', 'A$m', 'm', lambda y, c, p, _: f'={sc("qs_cost", y)}' if y <= 2036 else f'={p}{s["qcost"]}*(1+{S("infl")})*({c}{H}<=2046)', 'pv')
        row(s['iqe'], 'IQE royalty', 'A$m', 'm', lambda y, c, p, _: f'={sc("rev_iqe_d", y)}' if y <= 2036 else '=0', 'pv')
        row(s['ebt'], 'Silex own profit before tax (GLE profit is taxed in the US)', 'A$m', 'm', lambda y, c, p, _: f'={c}{s["roy1"]}+{c}{s["roym"]}+{c}{s["mile"]}+{c}{s["rec"]}+{c}{s["oi"]}+{c}{s["qrev"]}+{c}{s["iqe"]}-{c}{s["qcost"]}-{c}{s["corp"]}-{c}{s["sbc"]}')
        row(s['nolp'], 'Tax losses at year end', 'A$m', 'm', lambda y, c, p, _: f'={sc("nol_u", y)}' if y <= 2036 else f'=MAX(0,{p}{s["nolp"]}-{c}{s["ebt"]})'); row(s['tax'], 'Australian tax', 'A$m', 'm', lambda y, c, p, _: f'={sc("tax_u", y)}' if y <= 2036 else f'={S("tax_rate")}*MAX(0,{c}{s["ebt"]}-{p}{s["nolp"]})', 'pv')
        row(s['wc'], 'Working capital and small capital spending', 'A$m', 'm', lambda y, c, p, _: f'={sc("dnwc", y)}+{sc("capex_core", y)}' if y <= 2036 else '=0', 'pv')
        row(s['tot'], 'Total cash flow to Silex. To FY36 this is the unlevered free cash flow of the statements', 'A$m', 'm', lambda y, c, p, _: f'={sc("ufcf", y)}' if y <= 2036 else f'={c}{s["ebt"]}-{c}{s["tax"]}+{c}{s["dists"]}+{c}{s["distm"]}-{c}{s["eqs"]}-{c}{s["eqm"]}-{c}{s["geh"]}', 'pv', True)
        row(s['nv'], 'Value at year end of all later cash flows', 'A$m', 'm', lambda y, c, p, q_: '=0' if q_ is None else f'={q_}{s["nv"]}/(1+{w})+{q_}{s["tot"]}/(1+{w})^0.5')
        # --- funding path if the plant is funded
        g = RF; m.sec(ws, g['h'], 'If the first plant is funded: how much must Silex raise, at what price? A$ millions', C0+NY-1); r_ = lambda c, k: f'{c}{s[k]}'
        own = lambda c: f'IF({c}{s["alive"]}=0,0,({r_(c,"rec")}+{r_(c,"oi")}-{r_(c,"corp")})/{c}{s["alive"]})+{r_(c,"qrev")}-{r_(c,"qcost")}'; pre = lambda c, y: (f'IF({c}{H}<{TC},{sc("gle_pay", y)},0)' if y <= 2036 else '0')
        row(g['cf'], 'Cash flow to Silex if funded and working (first plant only)', 'A$m', 'm', lambda y, c, p, _: f'=-{pre(c,y)}+({c}{H}={TC})*(1-{go})*{topup}/MAX({fund},0.000001)+({go}*{st}*({c}{B[1]["dist"]}*{lk}-{c}{B[1]["eq"]})+{c}{B[1]["roy"]}+{S("mil")}/2*(({c}{H}={TC})+({c}{H}={TO})))/{fx}+{own(c)}')
        row(g['rcf'], 'Same, with receipts cut by the chance that a funded plant works, plus enrichment buildings', 'A$m', 'm', lambda y, c, p, _: f'=({c}{s["distm"]}-{c}{s["eqm"]}+{c}{s["roym"]})/MAX({fund},0.000001)-{pre(c,y)}+({c}{H}={TC})*(1-{go})*{topup}/MAX({fund},0.000001)+({go}*{st}*({pw}*{K["keep"]}*{c}{B[1]["dist"]}*{lk}-{c}{B[1]["eq"]})+{pw}*{c}{B[1]["roy"]}+{S("mil")}/2*(({c}{H}={TC})+{pw}*({c}{H}={TO})))/{fx}+{own(c)}')
        row(g['rnv'], 'Value at year start of those cash flows', 'A$m', 'm', lambda y, c, p, q_: f'={c}{g["rcf"]}/(1+{w})^0.5'+('' if q_ is None else f'+{q_}{g["rnv"]}/(1+{w})')); cash0 = f"{n}!{L(m.col['aq', m.ppy-1])}${m.pos['cash']}"
        row(g['copen'], 'Cash, start of year', 'A$m', 'm', lambda y, c, p, _: f'={cash0}' if p is None else f'={p}{g["cclose"]}'); row(g['raise'], 'New shares sold to stay above minimum cash', 'A$m', 'm', lambda y, c, p, _: f'=MAX(0,{S("min_cash")}-{c}{g["copen"]}*(1+{sc("cash_yield", y) if y<=2036 else .035})-{c}{g["cf"]})', 'sum', True)
        row(g['cclose'], 'Cash, end of year', 'A$m', 'm', lambda y, c, p, _: f'={c}{g["copen"]}*(1+{sc("cash_yield", y) if y<=2036 else .035})+{c}{g["cf"]}+{c}{g["raise"]}')
        row(g['ipx'], 'Fair value a share on this path less the usual discount, never below a quarter of today\'s price (no deal gets done there)', 'A$', 'px', lambda y, c, p, _: f'=(1-{S("disc")})*MAX(0.25*{m.G["price"]},IF({c}{H}<{TC},{m.G["price"]},({c}{g["copen"]}+{c}{g["rnv"]})/'+(m.named['sh_fd0'] if p is None else f'{p}{g["sh"]}')+'))')
        row(g['new'], 'New shares (millions)', 'm', 'm', lambda y, c, p, _: f'={c}{g["raise"]}/{c}{g["ipx"]}', 'sum'); row(g['sh'], 'Shares on this path (millions)', 'm', 'm', lambda y, c, p, _: (f'={m.named["sh_fd0"]}' if p is None else f'={p}{g["sh"]}')+f'+{c}{g["new"]}')
        row(g['w'], 'Chance-weighted cost of the discount', 'A$m', 'm', lambda y, c, p, _: f'={c}{g["raise"]}*{S("disc")}/(1-{S("disc")})*{c}{s["alive"]}', 'pv')
        # --- value today
        m.sec(ws, 4, 'Value today', 6); m.head(ws, 5, ['Item', '', 'A$ m', 'Per share, A$', '', '']); C = lambda k: f'C{s[k]}'
        npv100 = f'({"+".join([f"{work}*{K['keep']}*$C{B[1]['dist']}"])}-{fund}*SUMPRODUCT({rng(B[1]["eq"])},{rng(RDF)}))'
        v = {'cash': f'={cash0}', 'pre': f'=-{C("contrib")}', 'p1': f'={C("dists")}-{C("eqs")}', 'p2': f'={C("distm")}-{C("eqm")}', 'r1': f'={C("roy1")}', 'r2': f'={C("roym")}', 'mil': f'={C("mile")}-{C("geh")}', 'exit': f'={C("exit")}', 'qsi': f'={C("qrev")}-{C("qcost")}', 'iso': f'={S("iso")}',
             'corp': f'={C("rec")}+{C("oi")}+{C("iqe")}-{C("corp")}-{C("sbc")}', 'tax': f'=-{C("tax")}', 'wc': f'=-{C("wc")}', 'disc': f'=-C{g["w"]}', 'opt': f'=-{go}*{S("q_opt")}*{S("opt_cut")}*0.26*MAX(0,{npv100})/{fx}'}
        sh = m.named['sh_fd0']
        for k in VR: m.put(ws, SV[k], 1, VL[k]); m.put(ws, SV[k], 3, v[k], 'm'); m.put(ws, SV[k], 4, f'=C{SV[k]}/{sh}', 'px')
        r1, r2 = SV['cash'], SV['opt']; m.put(ws, R_TOT, 1, 'Value of Silex', bold=True); m.put(ws, R_TOT, 3, f'=SUM(C{r1}:C{r2})', 'm', bold=True); m.put(ws, R_SH, 1, 'Diluted shares today (m)'); m.put(ws, R_SH, 3, f'={sh}', 'm')
        m.put(ws, R_PS, 1, 'VALUE PER SHARE', bold=True); m.put(ws, R_PS, 3, f'=MAX(0.01,C{R_TOT}/C{R_SH})', 'px', bold=True); m.put(ws, R_PS, 4, 'Never below one cent: shareholders cannot lose more than they own. The sum before that limit is in the key facts', italic=True)
        fixd = f'C{SV["cash"]}+C{SV["iso"]}+C{SV["disc"]}+C{SV["opt"]}'
        for r, d in ((R_LO, .02), (R_HI, -.02)): m.put(ws, r, 1, f'Value per share at a discount rate {abs(d):.0%} '+('higher' if d > 0 else 'lower')); m.put(ws, r, 3, f'=MAX(0.01,({fixd}+SUMPRODUCT({rng(s["tot"])}/(1+{w}+({d}))^{rng(RT)}))/C{R_SH})', 'px')
        m.checks.append((f'{t}: parts sum to the total cash flow', f'=ABS({t}!C{s["tot"]}-SUM({t}!C{SV["pre"]}:C{SV["wc"]})+{t}!C{SV["iso"]})<0.5'))
        m.checks.append((f'{t}: chance of a working plant is no higher than chance of funding', f'={t}!{K["pwork"]}<={t}!{K["pfund"]}'))
        for k in (1, 2, 3): m.checks.append((f'{t}: project {k} debt is repaid', f'=ABS({t}!{z}{B[k]["dopen"]}-{t}!{z}{B[k]["rep"]})<0.5'))
        ws.column_dimensions['A'].width = 78; ws.column_dimensions['C'].width = 13; ws.column_dimensions['D'].width = 13; ws.freeze_panes = ws.cell(R0+1, C0) if False else 'B4'
        for c in range(C0, C0+NY): ws.column_dimensions[L(c)].width = 9.5
    return f
KF = {k: KX+1+i for i, k in enumerate(['fr', 'swu', 'life', 'arp', 'cap', 'irr1', 'irrp', 'go2', 'go3', 'keep', 'go1', 'pre', 'pfund', 'pwork'])}

def hook(m, ws):
    """Runs after the case sheets are laid out. Links them to the plant sheets, fixes the lines the shared engine cannot do, writes the summary tab."""
    pos, col = m.pos, m.col; fy = lambda y: L(col['fy', y]); fq = lambda i: L(col['fq', i]); lastA = L(col['aq', m.ppy-1])
    for n in CASES:
        t = f'Plant_{n}'; s = m.sheets[n]; X = lambda k, y: f"{t}!{yc(2026+y)}{RS[k]}"
        for y in range(1, m.Y):
            for k, f in {'x_alive': f'={X("alive",y)}', 'x_gle': f'={X("contrib",y)}+{X("eqs",y)}+{X("eqm",y)}-{X("dists",y)}-{X("distm",y)}+{X("geh",y)}-{X("exit",y)}', 'x_loss': f'={X("glel",y)}', 'x_mile': f'={X("mile",y)}', 'x_roy': f'={X("roy1",y)}+{X("roym",y)}', 'x_nv': f'={X("nv",y)}',
                         'x_out': f'={t}!{yc(2026+y)}{BK[1]["on"]}*{n}!$D${m.sr["lbs"]}', 'x_rev': f'={t}!{yc(2026+y)}{BK[1]["rev"]}', 'x_eb': f'={t}!{yc(2026+y)}{BK[1]["ebitda"]}'}.items(): m.put(s, pos[k], col['fy', y], f, 'p' if k == 'x_alive' else 'm')
        one = {**{'v_'+k: f'={t}!D{SV[k]}' for k in VR}, **{'f_'+k: f'={t}!C{r}' for k, r in KF.items()}, 'f_raise': f'={t}!C{RF["raise"]}', 'f_new': f'={t}!C{RF["new"]}', 'f_eq': f'={t}!C{BK[1]["eq"]}', 'f_capn': f'={t}!C{BK[1]["capex"]}', 'f_debt': f'={t}!C{BK[1]["draw"]}', **{'t_'+k: v[CASES.index(n)] for k, (_, v) in RT_.items()}, **{'tw_'+k: v[3] for k, (_, v) in RT_.items()}}
        for k, f in one.items():
            for y in range(m.Y): s.cell(pos[k], col['fy', y]).value = None
            m.put(s, pos[k], col['fy', 0], f, {'v': 'px', 't': 'px'}.get(k[0], 'p' if k in ('f_irr1', 'f_irrp', 'f_pfund', 'f_pwork') else 'px' if k == 'f_pre' else 'm'))
        for i in range(m.nq): m.put(s, pos['sbc'], col['fq', i], f"={fy(m.qfy[i])}${pos['sbc_pct']}/{fq(i)}7", 'm')
        for y in range(3, m.Y): m.put(s, pos['sbc'], col['fy', y], f"={fy(y)}{pos['sbc_pct']}", 'm')
        for y in range(1, m.Y): m.put(s, pos['sbc_pct'], col['fy', y], f"={fy(y)}{pos['x_alive']}*{fy(y)}{pos['sbc_full']}+(1-{fy(y)}{pos['x_alive']})*$D${m.sr['sbc_lean']}", 'm')
        cols = [L(col['fq', i]) for i in range(m.nq)]+[fy(y) for y in range(3, m.Y)]
        def sub(k, a, b):
            for c in cols:
                x = s[f'{c}{pos[k]}']; assert a(c) in x.value, (k, x.value, a(c)); x.value = x.value.replace(a(c), b(c))
        sub('sga', lambda c: f"*{c}{pos['dep']}", lambda c: f"*{c}{pos['dep_core']}")                                             # own depreciation stays in overhead
        for c in cols: s[f'{c}{pos["other_opex"]}'].value += f"+{c}{pos['dep_gle']}"                                              # share of GLE result goes to other operating items
        for k in ('tax', 'nol_use', 'nol'): sub(k, lambda c: f"{c}{pos['pbt']}", lambda c: f"{c}{pos['pbt']}+{c}{pos['dep_gle']}")   # GLE pays its own US tax
        for k in ('tax_u', 'nol_use_u', 'nol_u'): sub(k, lambda c: f"{c}{pos['ebit']}", lambda c: f"{c}{pos['ebit']}+{c}{pos['dep_gle']}")
        AA = m.A[n]
        for q, y in (('e5', 5), ('e10', 10)):
            r = int(AA[q].split('$')[-1]); m.put(s, r, 1, f'Value at end {m.fyl[y]} of all later cash flows, from {t}'); m.put(s, r, 4, f'={fy(y)}{pos["x_nv"]}', 'm'); m.put(s, r, 5, 'Replaces the exit multiple, which means nothing before the plant runs', italic=True)
        for k, lab in LABELS.items(): s.cell(pos[k], 1).value = lab
        s.row_dimensions.group(9, 8+len(m.c['scalars']), outline_level=1, hidden=True); s.sheet_properties.outlinePr.summaryBelow = False
        m.put(s, 2, 1, m.c['case_story'][n]+f'  [Rows 9 to {8+len(m.c["scalars"])} hold the constants and are folded: click + at the left edge to open.]')
    summary_tab(m, ws)
    fin = m.finish
    def finish():   # labels on tabs the engine writes later
        for t in ('IS', 'BS', 'CF', 'Hist_A', 'Hist_Q', 'Metrics'):
            for r in m.sheets[t].iter_rows(min_row=4, max_col=1):
                if r[0].value in RELABEL: r[0].value = RELABEL[r[0].value]
        fin()
    m.finish = finish
LABELS = {'other_opex': 'Other operating items: grants (income), share of GLE result', 'da': 'Total D&A and share of GLE loss (non-cash)', 'dep': 'Total depreciation and share of GLE loss', 'dep_gle': 'Share of GLE loss (profit if negative)', 'capex_gle': 'Net cash paid into GLE (received if negative)', 'ppe_gle': 'Stake in GLE, equity method', 'capex': 'Capex and net cash paid into GLE', 'ppe': 'Plant and equipment, and stake in GLE', 'ebitda': 'EBITDA after stock comp, before share of GLE', 'ebitda_adj': 'EBITDA before stock comp and share of GLE'}
RELABEL = {'Property, plant and equipment': 'Plant and equipment, and stake in GLE', 'D&A': 'D&A and share of GLE loss (non-cash)', 'Depreciation and amortization': 'D&A and share of GLE loss (non-cash)', 'Capital expenditure': 'Capex and cash paid into GLE', 'Less: capital expenditure': 'Less: capex and net cash paid into GLE', 'Other operating items': 'Other operating items: grants, FX, share of GLE result', 'Free cash flow (CFO less capex)': 'Free cash flow after payments to GLE', 'EBITDA (after stock comp)': 'EBITDA after stock comp, before share of GLE', 'EBITDA before stock comp': 'EBITDA before stock comp and share of GLE', 'EBITDA after stock comp': 'EBITDA after stock comp, before share of GLE'}

def summary_tab(m, ws):
    m.title('PlantValue', 'Where the value comes from, A$ per share', 'Links to the three plant tabs. Each case is a different state of the world; the chances inside a case are the chances given that state.')
    m.head(ws, 4, ['Part', *CASES, 'Weighted']); r = 4; pr = [f'{n}!$D${m.sr["prob"]}' for n in CASES]; W = lambda r: '='+'+'.join(f'{p}*{c}{r}' for p, c in zip(pr, 'BCD'))
    for k in VR:
        r += 1; m.put(ws, r, 1, VL[k])
        for j, n in enumerate(CASES): m.put(ws, r, 2+j, f'=Plant_{n}!D{SV[k]}', 'px')
        m.put(ws, r, 5, W(r), 'px')
    r += 1; m.put(ws, r, 1, 'VALUE PER SHARE', bold=True)
    for j, n in enumerate(CASES): m.put(ws, r, 2+j, f'=Plant_{n}!C{R_PS}', 'px', bold=True)
    m.put(ws, r, 5, W(r), 'px', bold=True)
    m.dr = {}
    for lab, k, q in (('At a discount rate two points higher', .13, R_LO), ('At a discount rate two points lower', .09, R_HI)):
        r += 1; m.put(ws, r, 1, lab); m.dr[k] = r
        for j, n in enumerate(CASES): m.put(ws, r, 2+j, f'=Plant_{n}!C{q}', 'px')
        m.put(ws, r, 5, W(r), 'px')
    r += 2; m.head(ws, r, ['Key facts', *CASES, 'Weighted'])
    for k, lab, ft in (('pfund', 'Chance the first plant is funded', 'p'), ('pwork', 'Chance it is funded and works', 'p'), ('irr1', 'Yearly return on owners\' equity if it works', 'p'), ('irrp', 'Yearly return on all capital if it works, after tax', 'p'), ('arp', 'Uranium price received, US$ a pound, 2030 money', 'px'), ('cap', 'Capital cost net of grants, US$ m, 2026 money', 'm0'), ('fr', 'Tonnes of tails per tonne of product', 'n2'), ('swu', 'Enrichment work a year, M SWU', 'n2'), ('life', 'Years of feed', 'i'), ('go2', '2M SWU building clears the hurdle (1 = yes)', 'i'), ('go3', 'Next 4M SWU clears the hurdle', 'i'), ('keep', 'Owners keep the plant after start-up', 'i'), ('go1', 'Silex pays its half (0 = it sells the stake and keeps the royalty)', 'i'), ('pre', 'Value per share before the loss limit, A$', 'px')):
        r += 1; m.put(ws, r, 1, lab)
        for j, n in enumerate(CASES): m.put(ws, r, 2+j, f'=Plant_{n}!C{KF[k]}', ft)
        if k in ('pfund', 'pwork', 'pre'): m.put(ws, r, 5, W(r), ft)
    for t in ['US track record: the nuclear regulator has licensed four commercial enrichment plants since 2006 besides Paducah. One was built at commercial scale (Urenco, New Mexico). Eagle Rock and the first GLE plant were never started and their licences ended. American Centrifuge runs only a small demonstration.', NRCGC]: r += 1; m.put(ws, r+1, 1, t, italic=True)
    if RERUN:
        r += 4; m.sec(ws, r, 'Whole model rerun with one change at a time (values are pasted by sensitivity.py; rerun it after changing inputs)', 5); r += 1; m.head(ws, r, ['Change', *CASES, 'Weighted'])
        for k, (lab, v) in RERUN['tests'].items():
            r += 1; m.put(ws, r, 1, lab)
            for j in range(4): m.put(ws, r, 2+j, v[j], 'px', '0000FF')
    ws.column_dimensions['A'].width = 84
    for c in 'BCDE': ws.column_dimensions[c].width = 15

def reverse_tab(m, ws):
    m.title('ReversePlant', 'What today\'s price needs from the plant', 'The usual reverse cash flow test starts from revenue, which says nothing here. This one asks for odds.')
    if not RERUN: return
    if not TEST: m.checks.append(('The pasted reruns match the live model (if not, run sensitivity.py again)', '=ABS('+'+'.join(f'{n}!$D${m.sr["prob"]}*Plant_{n}!$C${R_PS}' for n in CASES)+f'-{RERUN["tests"]["now"][1][3]})<0.02'))
    T = RERUN['tests']; p = m.G['price']; RTS = [('r9', .09), ('r10', .10), ('', None), ('r12', .12)]
    if 'mg3r12' not in T: return
    m.head(ws, 4, ['A$ per share', *[f'Rate {q:.0%}' if q else 'My rate, 11%' for _, q in RTS]])
    for r, lab, k in ((5, 'Bull inputs, but the test fails for certain', 'fail'), (6, 'Management\'s plan works for certain, first plant only', 'mg1'), (7, 'The same, and all 6M SWU follow for certain', 'mg3')):
        m.put(ws, r, 1, lab)
        for j, (x, _) in enumerate(RTS): m.put(ws, r, 2+j, T[k+x][1][2], 'px', '0000FF')
    m.put(ws, 8, 1, 'Share price'); m.put(ws, 9, 1, 'Chance of the full site that the price needs', bold=True); m.put(ws, 10, 1, 'Chance of the first plant alone that the price needs', bold=True)
    for j in range(4):
        c = L(2+j); m.put(ws, 8, 2+j, f'={p}', 'px'); m.put(ws, 9, 2+j, f'=({c}8-{c}5)/({c}7-{c}5)', 'p', bold=True); m.put(ws, 10, 2+j, f'=({c}8-{c}5)/({c}6-{c}5)', 'p', bold=True)
    m.put(ws, 11, 1, 'My chance that the first plant is funded and works, all cases'); m.put(ws, 11, 2, '='+'+'.join(f'{n}!$D${m.sr["prob"]}*Plant_{n}!C{KF["pwork"]}' for n in CASES), 'p')
    for i, t in enumerate(['Management\'s plan here means: US$1.3B, US$30 a pound including the cost of building (so US$21 to run), US$95 a pound of uranium (2026 money, with inflation), full output, first output in late 2030, 70% debt at 6%, US$98.9M of Kentucky incentives, no failure at any step.',
                           'A figure above 100% means that even that plan, with no risk, does not reach the price at that discount rate.', 'The enrichment figures inside "all 6M SWU" are mine: US$650M per million SWU a year, US$50 to run and US$195 received. Management has published none.']): m.put(ws, 13+i, 1, t, italic=True)
    ws.column_dimensions['A'].width = 80
    for c in 'BCDE': ws.column_dimensions[c].width = 14

def hist10(m, ws):
    D, _, hs = halves(); per = [(p, e) for p, e in hs]+[(f'FY{y}', f'{y}-06-30') for y in range(2022, 2027)]
    m.title('Hist10', 'Nine half-years and five years: does the history tie?', 'A$m. Rebuilt totals less reported totals. Second halves are the full year less the first half.'); m.head(ws, 4, ['Line']+[p for p, _ in per])
    rows = [('Contract revenue', lambda d, b: d['revenue_contracts'], None), ('Interest', lambda d, b: d['interest_revenue'], None), ('Grants, tax refund, FX', lambda d, b: d['other_income']+d['net_fx']+d.get('net_impairment', 0), None), ('Own costs', lambda d, b: sum(d[k] for k in ('rnd_materials', 'finance_costs', 'depreciation_amortisation', 'employee_benefits', 'consultants_professional', 'printing_postage_etc', 'property_outgoings', 'other_expenses')), None), ('Share of GLE loss', lambda d, b: d['share_of_GLE_loss_51pct'], None),
            ('Net loss, rebuilt', None, '=SUM({c}5:{c}9)'), ('Net loss, reported', lambda d, b: d['net_loss'], None), ('Difference', None, '={c}10-{c}11'), ('Operating cash flow', lambda d, b: d['net_operating_cash'], None), ('Paid into GLE', lambda d, b: d['contributions_to_GLE'], None), ('Other investing (mostly term deposits)', lambda d, b: d['net_investing_cash']-d['contributions_to_GLE'], None), ('Financing', lambda d, b: d['net_financing_cash'], None), ('Change in cash, rebuilt', None, '=SUM({c}13:{c}16)'), ('Change in cash, reported', lambda d, b: d['net_change_cash'], None), ('Difference', None, '={c}17-{c}18'),
            ('Total assets', lambda d, b: b['total_assets'], None), ('Liabilities plus equity', lambda d, b: b['total_liabilities']+b['net_assets'], None), ('Difference', None, '={c}20-{c}21'), ('GLE net assets x 51%', lambda d, b: b['gle_net_assets']*.51, None), ('Stake in the accounts', lambda d, b: b['equity_method_investment_GLE'], None), ('Difference', None, '={c}23-{c}24')]
    for i, (lab, f, x) in enumerate(rows):
        m.put(ws, 5+i, 1, lab, bold=x is not None)
        for j, (p, e) in enumerate(per):
            c = L(2+j); m.put(ws, 5+i, 2+j, round(f(D[p], D[e]), 6) if f else x.format(c=c), 'm' if f else 'px', '0000FF' if f else None, bold=f is None)
            if lab == 'Difference': m.checks.append((f'Hist10 {p}: row {5+i} ties', f'=ABS(Hist10!{c}{5+i})<0.02'))
    ws.column_dimensions['A'].width = 44
def custom(m, si): return f'=Plant_{CASES[si]}!$C${R_PS}'

def extra_charts():
    ch = sys.modules.get('charts')
    if ch is None or getattr(ch, '_slx', False): return
    base = ch.run; ch._slx = True
    def run(t):
        base(t)
        if t == 'SLX': draw(ch)
    ch.run = run
def draw(ch):
    plt = ch.plt; r = json.loads((P/'results.json').read_text()); out = P.parents[1]/'charts'; B = r['rows']; f0 = r['fyl'][0]; pb = r['V']['prob']
    sh = {'cash': 'Cash today', 'pre': 'Paid to GLE', 'p1': 'Stake, first plant', 'r1': 'Royalty, first plant', 'p2': 'Stake, enrichment', 'r2': 'Royalty, enrichment', 'corp': 'Head office', 'qsi': 'Quantum silicon', 'rest': 'Everything else', 'floor': 'Loss limit in bear'}
    v = {k: sum(pb[c]*B[c]['v_'+k][f0] for c in CASES) for k in VR}; v['rest'] = sum(v[k] for k in VR if k not in sh); v['floor'] = r['V']['val']['W']-sum(v[k] for k in sh if k != 'floor'); run_ = 0; f, a = plt.subplots(figsize=(8.4, 3.7)); labs = []
    for i, (k, lab) in enumerate(sh.items()):
        a.bar(i, v[k], bottom=run_, color='#0f9d7a' if v[k] >= 0 else '#c8553d', width=.62); a.text(i, max(run_, run_+v[k])+.012, f'{v[k]:+.2f}', ha='center', fontsize=8.5); run_ += v[k]; labs.append(lab)
    a.bar(len(sh), run_, color='#1F3864', width=.62); a.text(len(sh), run_+.012, f'A\\${run_:.2f}', ha='center', fontsize=9, weight='bold'); a.set_xticks(range(len(sh)+1)); a.set_xticklabels([x.replace(' ', '\n', 1) for x in labs+['Weighted value']], fontsize=7.2); a.axhline(0, color='#999', lw=.8); a.set_ylim(min(0, run_)-.02, 1.75); a.grid(axis='x', visible=False); a.set_title('Weighted value per share, part by part (A$)'); f.tight_layout(); plt.savefig(out/'parts.png'); plt.close()
    fys = r['fyl'][1:]; f, a = plt.subplots(figsize=(7, 2.9))
    for c in CASES: a.plot(fys, [B[c]['x_out'][y] for y in fys], color=ch.CASE[c], label=c)
    a.plot(fys, [0, 0, 0, 0, .6, 2.0, 3.6, 5, 5, 5], '--', color='#555', lw=1.3, label='Management target (my reading)'); a.legend(fontsize=8, loc='upper left'); a.set_title('Uranium output of the first plant, if it is built (million pounds a year)'); f.tight_layout(); plt.savefig(out/'output.png'); plt.close()
    if not RT_: return
    if 'mg3r12' not in RT_: return
    bars = [('My weighted value, 11% rate', 'now', 3), ('My bull case, 11%', 'now', 2), ('First plant, certain, 11%', 'mg1', 2), ('Whole site, certain, 12%', 'mg3r12', 2), ('Whole site, certain, 11%', 'mg3', 2), ('Whole site, certain, 10%', 'mg3r10', 2)]
    f, a = plt.subplots(figsize=(7.4, 3.3)); vals = [RT_[k][1][i] for _, k, i in bars]; a.barh(range(len(bars)), vals, color=['#1F3864', '#5b7db1']+['#9aa5b1']*4, height=.62); a.set_yticks(range(len(bars))); a.set_yticklabels([b[0] for b in bars], fontsize=8.5); a.invert_yaxis(); a.grid(axis='y', visible=False)
    for i, v in enumerate(vals): a.text(v-.1 if v > 4.6 else v+.1, i, f'A\\${v:.2f}', va='center', ha='right' if v > 4.6 else 'left', color='white' if v > 4.6 else '#111', fontsize=8.5)
    a.axvline(r['price'], color='#c8553d', lw=1.4, ls='--'); a.text(r['price']+.06, -.62, f"Price A\\${r['price']:.2f}", color='#c8553d', fontsize=8.5, va='bottom'); a.axvline(9.25, color='#555', lw=1.2, ls=':'); a.text(9.31, -.62, 'Average target A\\$9.25', color='#555', fontsize=8.5, va='bottom'); a.set_xlim(0, max(vals)*1.14); a.set_ylim(len(bars)-.4, -1.05); a.set_title('My value (blue), management\'s plan with no risk (grey)', fontsize=10); f.tight_layout(); plt.savefig(out/'plan.png'); plt.close()

# ---------------------------------------------------------------- config
def config():
    extra_charts(); H, src = history(); q = H['Q']['2026-06-30']; date, price = market.close('SLX'); B = lambda be, ba, bu: {'Bear': be, 'Base': ba, 'Bull': bu}; ser = []
    def s(k, lab, u, f, v, why, source=JUDG, *seed): ser.append((k, lab, u, f, v, why, source, *seed))
    s('gle_pay', 'Paid into GLE while the programme is alive and undecided (Silex 51%)', '$m', 'm', B([50, 50, 48, 30, 25, 0, 0, 0, 0, 0], [50, 50, 50]+[0]*7, [50, 50]+[0]*8), ['The test slips to the middle of 2029, then both owners slow down', 'Management guides to about 50 a year of cash use this year and next. Payments were 55.1 in FY26. One more year because I put the decision in mid-2029. The US$28.4M federal award was signed on 25 June 2026, before management gave the 50 in September, so I take it as already counted there and do not deduct it. Silex\'s 51% would be about A$22M', 'Both guided years are paid in full. The decision comes in early 2028 and building starts after it, in July 2028'], TALK, 55.089)
    s('corp_full', 'Head office and own research if the programme is alive (cash)', '$m', 'm', B([14.5, 14.5, 14, 13, 13, 13, 13, 13, 13, 13], [14.5, 15, 15.5, 16, 16.5, 17, 18, 19, 20, 20.5], [14.5, 15.5, 17, 18, 19, 20, 21, 22, 23, 24]), 'FY26 costs without depreciation and stock pay were 14.2: staff 9.2, materials 2.2, advisers 1.6, other 1.2. Rises with a running plant', AR26)
    s('corp_lean', 'The same if there is no uranium programme (cash)', '$m', 'm', [9, 9, 9, 7, 6, 5, 4, 4, 4, 4], 'A small isotope company. Cuts take two to three years')
    s('sbc_full', 'Stock pay if the programme is alive', '$m', 'm', B([3.4, 3, 2.5, 2.5, 2.5, 2.5, 2.5, 2.5, 2.5, 2.5], [3.6, 3.7, 3.8, 3.9, 4, 4.1, 4.3, 4.5, 4.7, 4.9], [3.7, 4, 4.3, 4.6, 5, 5.3, 5.6, 6, 6.3, 6.6]), 'FY26 3.49, FY25 2.70', AR26)
    s('rec_full', 'Work billed to GLE if alive', '$m', 'm', [5.7, 5.8, 5.9, 6.0, 6.1, 6.2, 6.3, 6.5, 6.6, 6.7], '5.71 in FY26, 6.79 in FY25', AR26, 5.706)
    s('oi_full', 'Research tax refund and grants if alive', '$m', 'm', [4.5, 3.8, 3.2]+[3.0]*7, '5.16 in FY26: research refund 3.13, grants 1.23, subsidies 0.80. Silicon grants end as that project ends', AR26, 5.157)
    s('q_kg', 'Quantum silicon sold, kilograms (chance-weighted)', 'kg', 'n2', B([0, .3, .5, .8, 1, 1, 1, 1, 1, 1], [0, 1, 2, 3, 4, 5, 6, 7, 8, 8], [.2, 3, 6, 10, 15, 20, 25, 30, 35, 40]), ['Buyers stay with cheaper sources', 'The plant can make up to 20 kg a year. World demand is about 50 kg. ASP Isotopes made its first commercial batch this month', 'The first plant fills and a second is built'], QSI)
    s('q_px', 'Quantum silicon price, US$ thousands a kilogram', '$k', 'm', B([250, 200, 150]+[120]*7, [400, 350, 300, 280, 260, 250, 250, 250, 250, 250], [500, 480, 460, 440, 420]+[400]*5), 'Management quotes about US$500 a gram for past sales. A second supplier should bring it down', AGM24)
    s('q_c', 'Quantum silicon running cost', '$m', 'm', B([.3, .5, .5, .4]+[.3]*6, [.3, 1.0, 1.2, 1.4, 1.6, 1.7, 1.8, 1.9, 2.0, 2.0], [.4, 1.5, 2.5, 3.5, 4.8, 6, 7, 8, 9, 10]), 'Not disclosed')
    s('iqe_r', 'IQE royalty', '$m', 'm', [.4, .4, .3, .3, .2, .2, .2, .1, .1, .1], '0.43 in FY26, falling', AR26, .425)
    s('sbc_pct', 'Stock pay used in the statements (A$ m, set on the case sheets)', '$m', 'm', [0]*10, 'Formula on the case sheets: alive and lean figures weighted by the chance the programme is alive')
    s('capex_core_d', 'Own capital spending', '$m', 'm', [.3]*10, '0.11 in FY26; silicon plant cost is expensed or grant funded', AR26); s('dep_core_r', 'Depreciation rate, own equipment', '%', 'p', [.35]*10, 'About 0.12 on 0.4 of equipment a year, plus leased space', AR26); s('amort_d', 'Amortization', '$m', 'm', [0]*10, 'None', AR26)
    s('cash_yield', 'Interest earned on cash', '%', 'p', [.043, .040, .037]+[.035]*7, '7.88 on average cash near 190 in FY26 is 4.1%', AR26)
    s('px_index', 'Share price path used when shares are issued (multiple of today)', 'x', 'n2', B([.7, .4, .15, .1, .07, .06, .05, .05, .05, .05], [.8, .5, .3, .22, .21, .25, .25, .28, .34, .38], [1.2, 1.6, 2.1, 2.35, 2.6, 2.85, 3.2, 3.6, 4.0, 4.5]), 'Follows the case\'s own later share price. In the base case shares are sold only on the path where the plant is funded, so it uses the price on that path (Plant_Base tab), between a fifth and a quarter of today\'s while the plant is built')
    for k, lab, v, why in [('ar', 'Receivables', [.9, .85]+[.5]*8, '8.6 at June 2026, 63% of a year with a one-off milestone; includes the tax refund and interest due'), ('inv', 'Inventory', [0]*10, 'None'), ('oca', 'Other current assets', [.10]*10, '0.9 at June 2026'), ('ap', 'Payables', [.6, .55]+[.35]*8, '5.2 at June 2026'), ('cl', 'Customer advances', [0]*10, 'None'), ('ocl', 'Leave provisions and current leases', [.18, .16]+[.12]*8, '1.3 at June 2026')]: s(k+'_pct', lab+' as % of revenue', '%', 'p', v, why, AR26)
    c = lambda k, lab, u, f, v, why, so=JUDG: (k, lab, u, f, v, why, so)
    scal = [c('prob', 'Probability', '%', 'p', [.35, .45, .20], 'Bear 35%: thirty years of backers and no plant, US$900M refused in January, and one in four licensed US enrichment plants since 2006 was built. Bull 20%: needs the test, the money and the start date all as management says. Dates here have slipped by one to two years each time; the licence is the only early result', 'data/research.md section C; '+NRCGC),
        c('wacc', 'Discount rate', '%', 'p', .11, 'Building and technical risk is already in the chances, the higher building cost, the later dates and the lower output. So the rate covers uranium prices, project debt and the need for new money only. One point above the 10% start for a profitable company, and the same as CRSP and Beam in this project, which also put technical risk in the chances. Ten-year Treasury 5.0%, Australian ten-year 4.7%. It was 12% before the review; that counted building risk twice'),
        c('sbc_lean', 'Stock pay a year if there is no uranium programme', '$m', 'm', .5, 'A small company'), c('fx', 'US dollars per A$1', 'US$', '0.0000', FX, 'Rate of 24 December 2026, held flat for all years. A lower A$ helps, because the plant earns US dollars', RBA), c('infl', 'Yearly rise in costs and prices', '%', 'p', .02, 'The escalation Cameco uses in its price table', CCO),
        c('pt', 'Step 1: chance the full-size equipment test succeeds', '%', 'p', [.50, .75, .95], 'Level 6 of 9 was confirmed in October 2025, but no output or efficiency figures were published. The reviewer is not named', A('03014101')), c('yt', 'Year the test result is known (June year)', 'year', 'i', [2029, 2028, 2028], 'Guided for the end of 2027. Base allows six months of slip', AGM),
        c('pf', 'Step 2: chance a plant is then funded', '%', 'p', [.10, .50, .85], 'Needs a feasibility study, a lender and both owners. For: licence, buyer, a US lending programme. Against: Cameco has "no plans" to use its option and lists "substantial government support" as a condition, and Washington refused US$900M in January 2026', CCO25+' ; '+LIC+' ; '+LOAN), c('pw', 'Step 3: chance the funded plant works', '%', 'p', [.50, .75, .90], 'In RAND\'s sample of first-of-a-kind process plants, 23% made less than half of design output in the second six months, and most of those lost money. About half missed 85% of design. Failure here means the equity is lost. Milder shortfalls are in the output line', RAND),
        c('yc1', 'First year of building (June year)', 'year', 'i', [2032, 2030, 2029], 'Decision guided for late 2027 to early 2028: bull takes that, and starts building in July 2028. Base decides in mid-2029, about 18 months later. The licence bans building before the money is committed', AGM+' ; '+LIC), c('nc1', 'Years of building before first output', 'yrs', 'i', [4, 3, 2], 'From the start of building to first output. The regulator expects building in phases from 2027 to 2036, with start-up from 2029', EIS), c('early', 'Share of building cost spent before first output', '%', 'p', .65, 'The AGM deck: "lead production cascade, followed by parallel cascade expansion to full capacity". The regulator describes two modules for this plant, built in phases. No split is published. I put 30% on shared works and 35% on each module, so 65% comes first and the rest while output climbs. Used for the enrichment buildings too', AGMD+' ; https://www.nrc.gov/docs/ML2624/ML26244A186.pdf'), c('owner', 'GLE costs outside the building budget until first output, US$ m a year, 100%, 2026 money', 'US$m', 'm', 35, 'GLE spent about US$70M in FY26 (Silex paid A$55.1M for 51%) and has about 120 people. I assume half goes on beside the building work. The company says US$1.3B is for the plant "standalone" and gives no figure for this', AR26+' ; '+AGMD), c('yo1', 'First year of output (June year)', 'year', 'i', [2036, 2033, 2031], 'Bull: before the end of 2030, as guided. Base: second half of 2032, two years later. Past dates slipped by about that much', AGM), c('nr1', 'Years from first output to full rate', 'yrs', 'i', [5, 4, 4], 'Management says three or four years. The regulator expects a four-year start-up', TALK+' ; '+EIS),
        c('cap1', 'First plant capital cost, US$ m, 2026 money', 'US$m', 'm0', [2100, 1650, 1300], 'Bull: the CEO\'s spoken "around $1.3 billion plus or minus", which I read as US dollars. No feasibility study exists. In RAND\'s sample of first-of-a-kind plants, preliminary estimates averaged 78% of the final cost and earlier ones 62%. 1,300 / 0.78 = 1,667 and 1,300 / 0.62 = 2,097. The US$1.76B in the press is not an overrun: it includes works for later expansion', AGM+' ; '+RAND), c('gov', 'Government money that lowers that cost, US$ m', 'US$m', 'm', [0, 50, 98.9], 'Up to 98.9 from Kentucky, tied to jobs and spending. Base half. The US$28.5M federal award pays for development work before the decision, not for the plant, so it is not here', KY),
        c('dshare', 'Share of building cost paid with project debt', '%', 'p', [.50, .65, .70], 'The CEO hopes for 70%, "maybe". The US energy department\'s guidance of May 2026 describes an open loan programme, lists the front end of the nuclear fuel cycle and allows up to 80% of eligible cost. A 2020 notice set aside US$2B for that front end and named laser isotope separation; its last application date was 16 March 2022 and I found no newer version with that sum. Base stays below 70% because there is no study yet', TALK+' ; '+LOAN+' ; '+LOAN20), c('drate', 'Interest rate on project debt', '%', 'p', [.085, .07, .06], 'Ten-year Treasury at 5.0% plus one point for a government loan, plus two for a guaranteed one, plus three and a half for a bank loan'), c('dten', 'Years to repay the debt', 'yrs', 'i', [12, 18, 18], 'Shorter than the feed life. Repayment starts the year after full rate; interest is due from the first year'),
        c('lbs', 'First plant design output, million pounds a year', 'Mlb', 'm', 5, '"Up to 5 million pounds". The licence allows 2,000 tonnes, or 5.2 million', AGMD+' ; '+EIS), c('cf', 'Share of design output reached in a normal year', '%', 'p', [.80, .92, 1.0], 'Bull is the company figure'), c('tpy', 'Tonnes of uranium at design output', 't', 'n0', 2000, 'Licence', EIS), c('fa', 'Quality of the tails fed in (uranium-235)', '%', '0.00%', [.0025, .0030, .0035], 'The regulator\'s report says about 0.25%. The CEO says 0.30% to 0.35%', EIS+' ; '+TALK), c('ta', 'Quality of what is thrown away', '%', '0.00%', .0015, 'My choice. In 2024 the CEO said about a quarter of the feed becomes product, which fits this level at 0.30% feed', AGM24), c('tails', 'Tails under contract, tonnes', 't', 'n0', 200000, '"Over 200,000 tonnes". The price GLE pays is secret', AGMD), c('avail', 'Share of those tails GLE can use', '%', 'p', [.70, 1, 1], 'The US audit office calls the sale authority "doubtful", and General Matter\'s lease gives it at least 7,600 cylinders at the same site', 'https://www.gao.gov/products/gao-22-105471'),
        c('u_spot', 'Uranium spot price, US$ a pound, 2030 money', 'US$', 'm', [75, 100, 130], 'Base keeps today\'s price level after inflation: spot 89.78 and long-term 98.50 in November average 94, and four years at 2% make 102. Bull is a shortage. Bear is a little above what US buyers paid on average in 2025 (58.46) after inflation', UPX+' ; https://www.eia.gov/uranium/marketing/'), c('u_leg', 'How far Cameco\'s price moves from its 2030 table to the spot price', '%', 'p', .60, 'The table gives 76 at spot 80, 88 at 100, 94 at 120. It is built only from contracts already signed. This plant sells from the 2030s into the 2060s, when most of those contracts are gone, and the AGM deck says older contracts are excluded. New contracts still carry ceilings and lag the market, so I close 60% of the gap, not all. No figure is given', AGMD+' ; '+CCO), c('sellc', 'Selling cost taken by Cameco', '%', 'p', .02, '"Net of appropriate selling costs". No figure is given', OFF),
        c('cost_lb', 'First plant running cost, US$ a pound at design output, 2026 money, net of conversion value', 'US$', 'm', [34, 27, 21], 'The company says under US$30 "all-in". In November 2024 and again in October 2026 the CEO said that includes capital cost, running cost, the feed and the royalty. In between, in September 2026, they said "all in sustaining", which normally leaves building out. Two of three statements, the latest one and the slide say building is in. US$1.3B over 30 years of 5M pounds is US$8.70 a pound, so 21 is left to run the plant. That is the bull. Base and bear divide by the same 0.78 and 0.62 as the building cost, my choice, since no study exists. The value of conversion is netted off already, so it is NOT added to sales. The other reading is a test: 30, 38 and 48', AGMD+' ; '+AGM+' ; '+AGM24+' ; '+TALK), c('fixs', 'Share of running cost that is fixed', '%', 'p', .60, 'About 350 staff for the whole site and little power (25 kWh per SWU)', EIS),
        c('ustax', 'US tax on GLE', '%', 'p', .25, 'Federal 21% plus Kentucky. Not checked with a tax adviser'), c('dlife', 'Years of depreciation', 'yrs', 'i', 15, 'Books and tax use the same life here. Faster tax write-offs would help a little'), c('wcp', 'Working capital, % of revenue', '%', 'p', .12, 'Tails and product in stock, plus payment terms'), c('leak', 'US withholding on cash sent to Silex', '%', 'p', .05, 'Assumed treaty rate, not checked'),
        c('stake', 'Silex share of GLE', '%', 'p', .51, 'Both owners must agree on decisions, so Silex books one line and consolidates nothing', AR26), c('roy', 'Royalty rate', '%', 'p', .07, 'At least 7%, at most 12%, moving with plant cost. The CEO expects about 7% for the first plant', AGMD+' ; '+AGM24),
        c('p_swu', 'Enrichment price received, US$ a SWU, 2030 money', 'US$', 'm', [130, 165, 195], 'Long-term price about 180 today, 195 after inflation. US utilities paid 108.70 on average in 2025. Cameco passes on its average price here too. It also sets the royalty', A('03130981')+' ; https://www.eia.gov/uranium/marketing/'), c('cap_swu', 'Enrichment building cost, US$ m per million SWU a year, 2026 money', 'US$m', 'm0', [900, 720, 600], 'The CEO says the 2M SWU building costs about the same as the first plant, or 650. Orano\'s plan works out at about 680', AGM), c('learn', 'Cost of the next 4M SWU against the first 2M', 'x', 'n2', .85, 'Shared works and repeat building'), c('c_swu', 'Enrichment running cost, US$ a SWU, incl. royalty, 2026 money', 'US$', 'm', [80, 60, 50], 'Not disclosed. Weak evidence. Urenco keeps about 38% of sales as EBITDA; base keeps about 60%, so this is generous', 'https://www.urenco.com/news/global/2026/full-year-2025-audited-results'),
        c('gap2', 'Years from first output to building the 2M SWU plant', 'yrs', 'i', [4, 2, 1], 'Management gives no date'), c('gap3', 'Further years to the next 4M SWU', 'yrs', 'i', [4, 3, 2], 'Licence covers 6M SWU'), c('pe2', 'Chance the 2M SWU building follows a working first plant', '%', 'p', [.10, .35, .65], 'Needs new money and customers. Urenco and Orano plan about 10M SWU in the US against US purchases of 13M in 2025'), c('pe3', 'Chance the next 4M SWU follows that', '%', 'p', [0, .30, .50], 'As above'),
        c('lossr', 'Share of GLE payments booked as a loss', '%', 'p', .95, 'GLE expenses almost all its work. Loss share was 83% of payments in FY26 and 116% in FY25', AR26), c('mil', 'Milestones GLE still owes Silex, US$ m', 'US$m', 'm', 15, 'Triggers are "commercial steps": I use half at the decision and half at first output', AR26), c('geh', 'Silex share of the deferred price to GE-Hitachi, US$ m', 'US$m', 'm', 13.4, 'Starts the year after GLE first earns US$50M', A('02185735')), c('resid', 'Price for the stake if the test works but nobody funds a plant, US$ m', 'US$m', 'm', [30, 100, 150], 'Two real deals frame it. Cameco paid US$123.8M for 24% in 2008, or US$263M for 51%. GE-Hitachi left in January 2021 for a deferred US$20M for 76%, or US$13M for 51%, with uranium near US$30. The middle is US$138M as a plain average and US$59M as a ratio, so base takes 100, halfway. Bear is the 2021 price times the rise in uranium in that case. Bull is a little above the plain average. By then the site has a licence and a passed test, but also a study that nobody would fund. A 2021 broker note assumed A$160M for 26%, but took it from the 2008 deal', A('00853136')+' ; '+A('02185735')), c('close', 'Closure cost if the test fails', '$m', 'm', 10, 'Lease guarantee 3.5 plus staff'),
        c('force', 'Test switch: 1 makes Silex pay its half even when that loses money', '0/1', 'i', 0, 'Off. By the model\'s rule Silex pays its half only if that is worth more than selling. If it sells, it keeps the royalty and gets a price only where the no-plant price is higher than the royalty is worth, since it can block the plant'), c('q_opt', 'Chance Cameco uses its option before April 2028', '%', 'p', [.02, .10, .35], 'It says it has no plans to', CCO25), c('opt_cut', 'How far the arbitrated price falls short of my value', '%', 'p', [0, .10, .20], 'At a fair price the option costs Silex nothing in value, only the later upside'), c('disc', 'Discount when shares are sold', '%', 'p', .15, 'The August 2025 sale was at a 15.8% discount', A('02977880')), c('iso', 'Allowance for medical isotopes', '$m', 'm', [0, 10, 30], 'Proof of concept in 2023, no revenue. Not a calculation', A('02756889')),
        c('tg', 'Terminal growth (engine cross-check only)', '%', 'p', .02, 'The feed runs out, so growth forever does not fit'), c('tm', 'Terminal operating margin (engine cross-check only)', '%', 'p', [.05, .40, .55], 'On royalty and service revenue only'), c('ronic', 'Return on new capital after year 10 (cross-check only)', '%', 'p', .11, 'Equal to the discount rate'), c('tax_rate', 'Australian tax rate', '%', 'p', .30, 'Applies to the royalty and own income. GLE\'s profit is taxed in the US', AR26), c('nol_lim', 'Share of taxable income that losses can offset', '%', 'p', 1, 'No yearly cap; ownership tests apply', AR26),
        c('dep_cogs', 'Share of depreciation in cost of revenue', '%', 'p', 0, 'None'), c('am_cogs', 'Share of amortization in cost of revenue', '%', 'p', 0, 'None'), c('sbc_cogs', 'Share of stock pay in cost of revenue', '%', 'p', 0, 'None'), c('sbc_rnd', 'Share of stock pay in R&D', '%', 'p', 0, 'Staff costs are one line'), c('min_cash', 'Minimum cash', '$m', 'm', 20, 'About five months of spending'), c('nol0', 'Opening Australian tax losses', '$m', 'm', 64.5, 'The Annual Report gives 235.6 of losses worth 55.3 of tax, a blend of 23.5%. At 30% in Australia and 21% in the US that splits into 64.5 and 171.0. My split', AR26), c('nolus', 'US tax losses carried into the plant, US$ m, 100% basis', 'US$m', 'm', 218.6, 'The other A$171.0M is US$111.5M held by the US arm that owns 51%. Divided by 51% to fit the plant sheet, which works at 100%. Ownership limits not checked', AR26), c('other_claims', 'Other claims', '$m', 'm', 0, 'Leases of 0.6 ignored; rent is in costs'),
        c('exit_metric', 'Exit basis (not used)', '#', 'i', 2, 'Exit value is the plant value rolled forward'), *[c(k, lab, 'x', 'x', 0, 'Not used') for k, lab in (('exit_eb5', 'Year-5 EV / EBITDA'), ('exit_s5', 'Year-5 EV / sales'), ('exit_eb10', 'Year-10 EV / EBITDA'), ('exit_s10', 'Year-10 EV / sales'))], c('div_ps', 'Dividends per share', '$', 'n2', 0, 'None assumed; the cash builds up'),
        c('w_dcf', 'Weight: engine DCF', '%', 'p', 0, 'Stops at FY36, before the plant pays'), c('w_exit', 'Weight: year-5 exit', '%', 'p', 0, 'The same plant value seen from 2031'), c('w_cust', 'Weight: plant value', '%', 'p', 1, 'Main method')]
    if TEST:
        got = set()
        for i, x in enumerate(scal):
            if x[0] in TEST: scal[i] = (*x[:4], TEST[x[0]], *x[5:]); got.add(x[0])
        assert got == set(TEST), set(TEST)-got
    Z = '=0'; mix = lambda a, b: '={x_alive}*{%s}+(1-{x_alive})*%s' % (a, b)
    rows = ['Links from the plant tab', Row('x_alive', 'Chance the uranium programme is alive', '%', 'p', d=Z), Row('x_out', 'First plant output if built, million pounds', 'Mlb', 'm', d=Z), Row('x_rev', 'First plant revenue if built, US$ m, 100%', 'US$m', 'm', d=Z), Row('x_eb', 'First plant EBITDA if built, US$ m, 100%', 'US$m', 'm', d=Z), Row('x_gle', 'Net cash paid into GLE after chances', d=Z), Row('x_loss', 'Share of GLE loss after chances', d=Z), Row('x_mile', 'Milestones after chances', d=Z), Row('x_roy', 'Royalty after chances', d=Z), Row('x_nv', 'Value at year end of later cash flows', d=Z),
        'Revenue lines', Row('rec_d', 'Work billed to GLE', d='={x_alive}*{rec_full}'), Row('rev_gle_d', 'Work for GLE and milestones', d='={rec_d}+{x_mile}', ab='seg_gle'), Row('rev_roy_d', 'SILEX royalty from GLE', d='={x_roy}'), Row('rev_qsi_d', 'Quantum silicon sales', d='={q_kg}*{q_px}/1000/{s.fx}'), Row('rev_iqe_d', 'IQE royalty', d='={iqe_r}', ab='seg_iqe'),
        'Costs', Row('corp_c', 'Head office and own research', d=mix('corp_full', '{corp_lean}')), Row('oi_c', 'Research refund and grants', d='={x_alive}*{oi_full}'), Row('oi_n', 'The same, as a negative cost', d='=-{oi_c}'), Row('qs_cost', 'Quantum silicon running cost', d='={q_c}'), Row('capex_gle_d', 'Net cash paid into GLE', d='={x_gle}'), Row('dep_gle_r', 'Share of GLE loss', d='={x_loss}'),
        'Results of the plant tab (first column only)', *[Row('v_'+k, VL[k], d=Z) for k in VR], *[Row('f_'+k, k, d=Z) for k in (*KF, 'raise', 'new', 'eq', 'capn', 'debt')],
        *(['Whole model reruns, this case then weighted (pasted by sensitivity.py)'] if RT_ else []), *[Row(a+k, b+lab, d=Z) for k, (lab, _) in RT_.items() for a, b in (('t_', ''), ('tw_', 'Weighted: '))]]
    for x in rows:
        if not isinstance(x, str): x.agg = None
    lab = dict(fr='Tails per tonne of product', swu='SWU a year, first plant', life='Years of feed', arp='Uranium price received, 2030 money', cap='Capital cost net of grants, US$ m', irr1='Return on equity if it works', irrp='Return on all capital if it works', go2='Build 2M SWU?', go3='Build next 4M SWU?', keep='Owners keep the plant?', go1='Silex pays its half?', pre='Value per share before the loss limit', pfund='Chance of funding', pwork='Chance of a working plant', new='New shares if funded, m', eq='Equity both owners pay in, US$ m', capn='Building cost with inflation, US$ m', debt='Project debt drawn, US$ m'); lab['raise'] = 'Shares Silex sells if funded, A$ m'
    for x in rows:
        if not isinstance(x, str) and x.key.startswith('f_'): x.label = lab[x.key[2:]]
    costs = [('corp', 'Head office and own research', 'sga', None, None, 'corp_c'), ('qs', 'Quantum silicon running cost', 'cogs', None, None, 'qs_cost'), ('oi', 'Research refund and grants (income)', 'other', None, None, 'oi_n')]
    return dict(ticker='SLX', name='Silex Systems', cur='AUD', gaap='IFRS (AASB)', ppy=2, stub=0, last_actual='2026-06-30', price=round(price, 2), price_date=date, price_src='ASX, 24 Dec 2026, 2:10pm Sydney (delayed), StockAnalysis daily history, shared/data/raw/px_SLX.json', fy_label=lambda d: f'FY{d:%y}',
        segments=SEGS, hist=H, sources=src, ppe_classes=[('core', 'Own equipment', 'declining'), ('gle', 'Stake in GLE', 'straight')], debt=[], globals=[('open_ppe_core', 'Opening own equipment', '$m', round(q['ppe']-q['k_carry'], 6), 'm', 'Balance sheet 30 Jun 2026', AR26), ('open_ppe_gle', 'Opening stake in GLE', '$m', round(q['k_carry'], 6), 'm', 'Equity method, 51% of GLE net assets of 33.3', AR26)],
        scalars=scal, series=ser, qinputs=[(f'ph_{k}', f'Share of annual revenue: {n}', '%', 'p', [.5]*4, 'Even', JUDG) for k, n in SEGS], driver_rows=rows, costs=costs,
        shares=dict(basic=[('Ordinary shares, 9 December 2026', 278.809702, '2026-12-09', SHR), ('Performance rights', .925, '2026-12-09', SHR)], options=[(f'Options at {k}', n, k, SHR) for n, k in ((.4, .94), (.0785, 1.19), (.05, 3.47), (.5308, 3.77), (.12, 4.06), (.075, 4.50), (.65, 5.00), (.075, 5.37), (.135, 5.63))], converts=[], notes=['The 50,000 options at 3.47 were due to expire on 18 December 2026. They are above the price, so they do not count either way.', 'New shares sold to pay for the plant are not here. They are on the plant tabs and in the forecast share count.']),
        case_story={'Bear': 'The full-size test slips to 2029 and is half likely to fail. Uranium drifts to US$75. Cost estimates grow to US$2.1B and lenders stay away. Silex spends most of its cash first, sells its stake for little or nothing and ends as a small isotope company.',
            'Base': 'The test works with three chances in four. The feasibility study puts the plant at about US$1.65B. Half the time the money is found, in mid-2029. First output comes in the second half of 2032. Uranium holds today\'s price after inflation.',
            'Bull': 'Everything happens when management says: test passed in 2027, decision in early 2028, first output before the end of 2030, US$1.3B. Uranium rises to US$130. The enrichment buildings often follow.'},
        val_note='The case value is the plant value, project by project (weight 100%). The DCF and the Sensitivity tab are a mechanical cross-check with zero weight: they stop at FY36 and see only royalty and service revenue. Use PlantValue instead.', verdict='AVOID', custom_note='From the plant tabs', custom_value=custom,
        zone_alt=(['Rate 13%', 'My rate, 11%', 'Rate 9%'], lambda m: (f"PlantValue!$E${m.dr[.13]}", f"PlantValue!$E${m.dr[.09]}"), 'Silex has no meaningful sales or profit, so a multiple says nothing. The range comes from the discount rate instead: 13% at the low end, 9% at the high end.'),
        extra_tabs={'PlantValue': hook, **{f'Plant_{n}': case_sheet(i) for i, n in enumerate(CASES)}, 'ReversePlant': reverse_tab, 'Hist10': hist10},
        inputs_note='Half-yearly reports, June year end. All chances and plant inputs are in section B. GLE is a joint venture and is never consolidated.', comps_note='Enterprise value and trailing results as published by StockAnalysis. No listed peer matches: Centrus is the nearest in business, Oklo and NuScale in stage.',
        reverse=dict(m0=0, m0_why='Set to zero: the true figure is negative and breaks this method. It flatters the price', s2c=1, s2c_why='Placeholder: the capital sits in GLE, not in Silex', margins=[.30, .40, .50, .60, .70], verdict=['This tab suits a company with sales. Silex sells its own time to GLE and got one milestone last year.', 'Taken at face value, the price needs sales to grow by more than half every year for ten years. I know of no comparable case to cite, and none in the dossier.', 'Read ReversePlant instead. It shows the chance of success that today\'s price needs.']),
        peers=market.peers(['LEU', 'CCJ', 'UUUU', 'OKLO', 'SMR', 'MP', 'USAR']), comp_gp=11.5, comp_ebitda=None, comp_src='Contract revenue 13.7 less materials 2.2, FY26. Includes a one-off 7.6 milestone',
        guidance=[('Cash use', 'FY27', 50, 50, 54.0, '-{fcf@fy1}', 'm', 'Management says "about 50 million". Mine is payments to GLE of 50 plus head office, less interest and refunds', TALK+' ; '+CONS), ('Revenue', 'FY27', None, None, 1.0, '{rev@fy1}', 'm', 'The one analyst seems to leave out work billed to GLE, which has been 4 to 7 every year', CONS), ('Net loss', 'FY27', None, None, -41.7, '{ni@fy1}', 'm', 'GLE loss share near payments; interest falls as cash is spent', CONS), ('Loss per share', 'FY27', None, None, -.20, '{eps@fy1}', 'px', 'The analyst figures do not agree: 41.7 over 279 million shares is 0.15', CONS)],
        unit_econ=[('First plant output if built, million pounds', 'n2', '{x_out}'), ('First plant revenue if built, US$ m', 'm0', '{x_rev}'), ('First plant EBITDA if built, US$ m', 'm0', '{x_eb}'), ('Chance the programme is alive', 'p', '{x_alive}')],
        hist_kpis=[('k_gle', 'Cash paid into GLE', 'm'), ('k_loss', 'Share of GLE loss', 'm'), ('k_mile', 'One-off milestone inside revenue (annual only)', 'm'), ('k_carry', 'Stake in GLE on the balance sheet', 'm')],
        summary_notes=['Forecasts are chance-weighted averages. No real year will look like them. The plant tabs show the plant as if built.', 'CEO figures come from machine transcripts.'],
        frontier=dict(title='lasers become the way the West enriches uranium', years=14, years_why='Fourteen years, to December 2040. The regulator expects the licensed site to reach full size only in 2036, and this needs twice that',
            story='The laser method proves cheaper than centrifuges. Paducah is filled and doubled, or a second site is built. GLE sells 12M SWU a year plus 5M pounds of uranium, as reactor numbers grow. Silex keeps 51% and its royalty.',
            rev=2680, rev_why='Silex\'s look-through share, A$ m. GLE: 12M SWU at US$220 plus 5M pounds at US$115 is US$3.2B. Times 51%, plus a 7% royalty on US$2.64B of enrichment not already in that share (49% of it), is US$1.75B, or A$2.68B. Anchor: US utilities alone bought 13M SWU in 2025 (https://www.eia.gov/uranium/marketing/); Urenco sold EUR 2.1B in 2025 (https://www.urenco.com/news/global/2026/full-year-2025-audited-results)',
            margin=.55, margin_why='After depreciation, and built from the same unit costs as management\'s plan in this model: US$50 a SWU and US$21 a pound to run, with inflation, plus depreciation, plus a royalty that is almost all profit. That works out near 57%. Urenco keeps about 38% of sales before depreciation, so this needs the laser to be clearly cheaper. It was 45% before the review, which gave this story worse costs than the plan it builds on', mult=14, mult_why='About 19 times after-tax profit for a long-contract business', net_cash=-2300, net_cash_why='Half of 12M SWU x US$500M per million (US$6B) still owed as project debt, times 51%, in A$',
            shares=390, shares_why='280m today plus about 110m: about 50m near A$5 after the test for the first plant, and about 60m near A$10 for the enrichment buildings, with the rest of the equity paid from plant cash. It was 480m before the review, which priced every new share near today\'s level in a world where the plan works', my_odds=.03, my_odds_why='Judgment. 28% that one plant works, times one in three that the laser beats centrifuges on cost, times one in two that Silex still owns 51% and can pay its share, times two in three that buyers take this volume. That is 3%. The capital cost quoted so far is no lower than for centrifuges',
            notes=['The GLE capital cost quoted for enrichment, about US$650 per yearly SWU, is close to Orano\'s US$680. The cost advantage is a claim, not yet a number.', 'Cameco can end this story for Silex by taking its stake to 75% before April 2028.']))
