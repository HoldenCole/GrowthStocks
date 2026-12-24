"""Pacific Metals (Tokyo: 5541), yen millions, year to March. Sum of the parts: cash, two mine stakes, other stakes, a loss-making smelter that is shut or takes on nodule work.
Flow: Inputs -> case sheets (constants) -> Parts_Bear / Parts_Base / Parts_Bull (FY27 to FY50) -> back into the case sheets (statements to FY37) -> Valuation.
The shared engine has no line for affiliates' profit. hook() adds it to non-operating income, puts dividends received into cash flow and carries the stakes in other non-current assets.
Half-yearly model: the company publishes no cash flow for the first and third quarters. HistQ ties the last ten quarters of the income statement and balance sheet.
All assumptions are in inputs.py. calc.py is the second calculation, whatif.py the reruns."""
import csv, json, sys
from collections import defaultdict
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parents[1]/'shared/scripts')]
from modelkit import Row, CASES, L
import market
sys.modules.pop('inputs', None)
import inputs as I
sys.path.remove(str(HERE)); sys.modules.pop('inputs', None)
P = HERE/'data/processed'; J = I.J
RERUN = json.loads((P/'reruns.json').read_text()) if (P/'reruns.json').exists() else {}
WI = RERUN.get('rows', [])
SEGS = [('ni', 'Nickel: ferronickel, then matte feed'), ('nod', 'Nodule processing fee, after chances'), ('gas', 'Gas'), ('oth', 'Power, calcium, other')]

# ---------------------------------------------------------------- history
def raw():
    D = defaultdict(dict); U = {}
    for r in csv.DictReader(open(P/'accounts.csv')):
        if r['value_jpy'] not in ('', None): D[r['period']][r['line']] = float(r['value_jpy'])/1e6; U[r['period'], r['line']] = (r['source_url'], r['page'], r['period_end'])
    return D, U
# External sales by segment: nickel, other. Gas is what is left (it matches the reported figure within 1). Year-end filings and half-year reports, one per period.
SEG = {'FY3/2022': (56338, 324), 'FY3/2023': (34135, 38), 'FY3/2024': (14727, 61), 'FY3/2025': (12367, 109), 'FY3/2026': (8660, 42), 'H1 FY3/2022': (23736, 113), 'H1 FY3/2023': (17319, 28), 'H1 FY3/2024': (7696, 0), 'H1 FY3/2025': (7498, 7), 'H1 FY3/2026': (4083, 9), 'H1 FY3/2027': (4948, 137)}
ROUND = []
def mapped(d, p):
    B = lambda k: d.get('balance: '+k, 0.0); N = lambda k: d.get('income: '+k, 0.0); C = lambda k: d.get('cash: '+k, 0.0)
    sga = N('Total selling, general and administrative expenses'); non = N('Total non-operating income')-N('Total non-operating expenses')+N('Total extraordinary income')-N('Total extraordinary losses')
    capex = -(C('Purchase of property, plant and equipment')+C('Purchase of intangible assets')); div = -C('Dividends paid')
    o = dict(rev=N('Net sales'), cogs=N('Cost of sales'), rnd=0.0, sga=sga, other_opex=0.0, int_exp=N('Interest expenses'), int_inc=non+N('Interest expenses'), tax=N('Total income taxes'), da=C('Depreciation'), sbc=0.0,
             ebit_rep=N('Operating profit (loss)'), ni_rep=N('Profit (loss)'), cfo=C('Net cash from operating activities'), capex=capex, acq=0.0, cfi_oth=C('Net cash from investing activities')+capex, equity_iss=0.0, cff_oth=C('Net cash from financing activities'), fx=C('Effect of exchange rate change on cash'),
             dcash_rep=C('Net increase (decrease) in cash and cash equivalents'), k_eq=N('Share of profit of entities under equity method'), k_div=C('Interest and dividends received'), k_core=C('Subtotal'), k_paid=div)
    ppe = B('Property, plant and equipment') or B('Total property, plant and equipment') or B('Total non-current assets')-B('Intangible assets')-B('Total investments and other assets')
    ap = B('Notes and accounts payable - trade')+B('Accrued expenses')
    o.update(cash=B('Cash and deposits')+B('Securities (current)'), ar=B('Accounts receivable - trade')+B('Notes and accounts receivable - trade'), inv=B('Merchandise and finished goods')+B('Work in process')+B('Raw materials and supplies'), intang=B('Intangible assets'), goodwill=0.0, ppe=ppe,
             onca=B('Total investments and other assets'), ap=ap, cl=0.0, debt=0.0, ocl=B('Total current liabilities')-ap, oncl=B('Total non-current liabilities'), equity=B('Total net assets'), assets_rep=B('Total assets'))
    o['oca'] = B('Total current assets')-o['cash']-o['ar']-o['inv']
    # The company cuts every figure to whole millions, so sums miss by up to 3. Each gap goes into one named line, and none may exceed 3.
    gaps = [('cost of sales', 'cogs', o['rev']-o['cogs']-o['sga']-o['ebit_rep']), ('other current assets', 'oca', o['assets_rep']-o['cash']-o['ar']-o['inv']-o['oca']-o['ppe']-o['intang']-o['onca']), ('other non-current liabilities', 'oncl', o['assets_rep']-o['ap']-o['ocl']-o['oncl']-o['equity']), ('other financing', 'cff_oth', o['dcash_rep']-o['cfo']+o['capex']-o['cfi_oth']-o['cff_oth']-o['fx'])]
    for lab, k, g in gaps:
        o[k] += g
        if g: ROUND.append((p, lab, g))
    g = o['ni_rep']-(o['rev']-o['cogs']-o['sga']-o['int_exp']+o['int_inc']-o['tax']); o['int_inc'] += g
    if g: ROUND.append((p, 'non-operating income', g))
    assert all(abs(x[2]) <= 3 for x in ROUND), ROUND; return o
def history():
    D, U = raw(); H = {'A': {}, 'Q': {}}
    def segs(o, tag): n, x = SEG[tag]; o.update(seg_ni=n, seg_nod=0.0, seg_oth=x, seg_gas=o['rev']-n-x); return o
    for y in range(2022, 2027):
        a, h = D[f'FY3/{y}'], D[f'H1 FY3/{y}']; e = f'{y}-03-31'
        H['A'][e] = segs(mapped(a, f'FY3/{y}'), f'FY3/{y}'); one = mapped(h, f'H1 FY3/{y}'); h1 = segs(one, f'H1 FY3/{y}'); H['Q'][f'{y-1}-09-30'] = h1
        two = dict(H['A'][e]); flow = ['seg_ni', 'seg_gas', 'seg_oth', 'rev', 'cogs', 'rnd', 'sga', 'other_opex', 'int_exp', 'int_inc', 'tax', 'da', 'sbc', 'ebit_rep', 'ni_rep', 'cfo', 'capex', 'acq', 'cfi_oth', 'equity_iss', 'cff_oth', 'fx', 'dcash_rep', 'k_eq', 'k_div', 'k_core', 'k_paid']
        for k in flow: two[k] = two[k]-one[k]
        two['seg_nod'] = 0.0; H['Q'][e] = two
    H['Q']['2026-09-30'] = segs(mapped(D['H1 FY3/2027'], 'H1 FY3/2027'), 'H1 FY3/2027')
    for fr in 'AQ':
        for e, o in H[fr].items(): o['shares_wtd'] = 19.507 if e < '2025-06-30' else 18.278 if e == '2025-09-30' else 17.829 if (fr, e) == ('A', '2026-03-31') else 17.387
    src = [(ln.split(': ', 1)[-1], ln.split(':')[0], p, round(v, 3), f'page {U[p, ln][1]}', 'accounts.csv', U[p, ln][0], U[p, ln][2]) for p in D for ln, v in D[p].items() if p[0] != '9' and p[0] != 'Q' and (p, ln) in U and p >= 'FY3/2022']
    for r in csv.DictReader(open(P/'facts.csv')): src.append((r['description'], '', r['period_or_asof'], f"{r['value']} {r['unit']}", 'facts.csv '+r['id'], r['type'], r['source_url'], '2026-12-24'))
    return H, src

# ---------------------------------------------------------------- parts sheets
Y0, YN = I.Y0, I.YN; NY = YN-Y0+1; C0 = 5; yc = lambda y: L(C0+y-Y0); a_, z_ = yc(Y0), yc(YN)
R0 = 28
ROWS = ['T', 'df', 'dlo', 'dhi', 'ix', 'mix', 'h1',
 'lme', 'ratio', 'px', 'pl', 'rq', 'rleft', 'rl', 'rrev', 'rcost', 'rnp', 'h2', 'tq', 'tleft', 'tl', 'tlleft', 'trev', 'tcost', 'tnp', 'h3', 'share', 'div', 'wht',
 'h4', 'vol', 'usd', 'rvt', 'oret', 'othvt', 'con', 'fix', 'ga', 'go', 'sm', 'h5', 'closeA', 'leanA', 'capA', 'taxA', 'A', 'h6', 'feeB', 'opB', 'recB', 'refB', 'closeB', 'leanB', 'capB', 'taxB', 'B',
 'h7', 'wS', 'wN', 'gow', 'srev', 'nrev', 'c_ore', 'c_oth', 'c_fix', 'c_toll', 'c_hq', 'c_close', 'capex', 'refcap', 'taxw', 'F', 'sale', 'sowa', 'eqp', 'dvr', 'nv']
RW = {k: R0+1+i for i, k in enumerate(ROWS)}
HD = dict(h1='The mines, calendar year before the March year end, 100%. Prices in US$, profit in million pesos', h2='Taganito', h3='What reaches PAMCO, JPY m', h4='The smelter as it is, JPY m', h5='Path A: no nodule work. The smelter runs until the board shuts it', h6='Path B: nodule work goes ahead', h7='Average of the two paths by their odds. These lines feed the statements')
VR = ['cash', 'mines', 'oth', 'burn', 'close', 'lean', 'wc', 'nod']
VL = dict(cash='Cash and securities, less the dividend paid on 3 December and minorities', mines='Mine stakes: dividends after tax, less the minority discount', oth='Other stakes: Pacific Sowa, Amita, Nickel Asia shares, MiRESSO', burn='Smelter, head office and small lines until the plant shuts', close='Closing cost, less land sold', lean='Head office after the plant shuts, and small lines', wc='Stock and customer bills turned into cash (added if negative)', nod='Chance of nodule work: odds x gain over shutting')
SV = {k: 6+i for i, k in enumerate(VR)}; R_TOT, R_SH, R_PS, R_LO, R_HI = 14, 15, 16, 17, 18
KF = dict(va=19, vb=20, pe=21, pvm=22, pre=23, nodps=24, multi=25, burn3=26)
KL = dict(va='Smelter side, Path A: value today, JPY m', vb='Smelter side, Path B: value today, JPY m', pe='Odds used (zero if Path B is worth less, because a board can refuse)', pvm='Mine dividends after tax before the minority discount, JPY m', pre='Value per share before the zero limit', nodps='Value per share if nodule work were certain (a board refuses it where it is worth less than closing)', multi='Mine stakes as a multiple of next year\'s dividends', burn3='Average yearly cash burn, October 2026 to March 2029, JPY m')
def parts(si):
    n = CASES[si]; t = f'Parts_{n}'; O = I.OTH
    def fn(m, ws):
        m.title(t, f'Sum of the parts, {n} case', f'JPY millions unless stated. FY27 is only October 2026 to March 2027. Constants come from Inputs through the {n} sheet. Fixed balance sheet amounts are on PartsValue.')
        S = lambda k: f'{n}!$D${m.sr[k]}'; G = lambda k: m.G[k]; c1 = lambda r: f'${a_}${RW[r]}:${z_}${RW[r]}'; H = f'${R0}'
        m.head(ws, R0, ['Line', 'Unit', 'Value today', '']+[f'=DATE({y},3,31)' for y in range(Y0, YN+1)], fmt='yyyy')
        for y in range(Y0, YN+1): ws.cell(R0, C0+y-Y0).value = y; ws.cell(R0, C0+y-Y0).number_format = '0'
        def ser(k, y, c, p): return f"={n}!{L(m.col['fy', y-Y0])}${m.pos[k]}" if y <= 2037 else None
        def row(k, lab, unit, fmt, f, pv=False, bold=False):
            r = RW[k]; m.put(ws, r, 1, lab, bold=bold); m.put(ws, r, 2, unit)
            for y in range(Y0, YN+1): m.put(ws, r, C0+y-Y0, f(y, yc(y), yc(y-1) if y > Y0 else None), fmt, bold=bold)
            if pv: m.put(ws, r, 3, f'=SUMPRODUCT({c1(k)},{c1("df")})', 'm', bold=True)
        for k, x in HD.items(): m.sec(ws, RW[k], x, C0+NY-1)
        q = lambda c, k: f'{c}{RW[k]}'; hf = lambda y: '0.5*' if y == Y0 else ''; w = S('wacc')
        row('T', 'Years from today, mid-period', 'yrs', '0.00', lambda y, c, p: f'=MAX(0,(DATE(2026,12,30)-{G("valdate")})/365)' if p is None else f'=(DATE({c}{H}-1,9,29)-{G("valdate")})/365')
        row('df', 'Discount factor', 'x', '0.000', lambda y, c, p: f'=1/(1+{w})^{q(c,"T")}'); row('dlo', 'Discount factor, rate two points higher', 'x', '0.000', lambda y, c, p: f'=1/(1+{w}+0.02)^{q(c,"T")}'); row('dhi', 'Discount factor, rate two points lower', 'x', '0.000', lambda y, c, p: f'=1/(1+{w}-0.02)^{q(c,"T")}')
        row('ix', 'Yen cost index', 'x', '0.000', lambda y, c, p: '=1' if p is None else f'={q(p,"ix")}*(1+{S("infl")})'); row('mix', 'Mine cost index, 2025 = 1', 'x', '0.000', lambda y, c, p: f'=(1+{S("pinf")})^({c}{H}-1-2025)')
        row('lme', 'Nickel price', 'US$/t', 'n0', lambda y, c, p: ser('lme', y, c, p) or f'={q(p,"lme")}*(1+{S("infl")})', bold=True); row('ratio', 'Export ore price per US$ of nickel price', 'x', '0.00000', lambda y, c, p: ser('ratio', y, c, p) or f'={q(p,"ratio")}')
        row('px', 'Export ore price, average', 'US$/wmt', 'px', lambda y, c, p: f'={q(c,"lme")}*{q(c,"ratio")}'); row('pl', 'Low-grade ore price', 'US$/wmt', 'px', lambda y, c, p: f'={q(c,"lme")}*{S("lratio")}')
        O0 = lambda f: (lambda y, c, p: '=0' if p is None else f(y, c, p))
        row('rq', 'Rio Tuba: ore exported', 'M wmt', 'n2', O0(lambda y, c, p: f'=MIN({S("sap_rt")},{q(p,"rleft")})')); row('rleft', 'Rio Tuba: high-grade reserves left at year end (2.6 taken off for 2026)', 'M wmt', 'm', lambda y, c, p: f'={G("rt_res")}*{S("resx")}-2.6' if p is None else f'={q(p,"rleft")}-{q(c,"rq")}')
        row('rl', 'Rio Tuba: low-grade ore to Coral Bay (shuts April 2028)', 'M wmt', 'n2', O0(lambda y, c, p: f'={S("lim_rt")}*IF({c}{H}=2028,1,IF({c}{H}=2029,1/3,0))'))
        row('rrev', 'Rio Tuba: sales, with US$2M to 9M of services', 'US$m', 'm', O0(lambda y, c, p: f'={q(c,"rq")}*{q(c,"px")}+{q(c,"rl")}*{q(c,"pl")}+IF({q(c,"rq")}>0,2+7*{q(c,"rl")}/{S("lim_rt")},0)'))
        row('rcost', 'Rio Tuba: cost before royalties', 'PHPm', 'm', O0(lambda y, c, p: f'={q(c,"mix")}*({q(c,"rq")}*{S("cs_rt")}+{q(c,"rl")}*{S("cl")})')); row('rnp', 'Rio Tuba: net profit (mining stops rather than run at a loss)', 'PHPm', 'm', O0(lambda y, c, p: f'=MAX(0,(1-{S("mtax")})*({q(c,"rrev")}*{S("php")}*(1-{S("roy_rt")})-{q(c,"rcost")}))'), bold=True)
        row('tq', 'Taganito: ore exported', 'M wmt', 'n2', O0(lambda y, c, p: f'=MIN({S("sap_tg")},{q(p,"tleft")})')); row('tleft', 'Taganito: high-grade reserves left (4.6 taken off for 2026)', 'M wmt', 'm', lambda y, c, p: f'={G("tg_res")}*{S("resx")}-4.6' if p is None else f'={q(p,"tleft")}-{q(c,"tq")}')
        row('tl', 'Taganito: low-grade ore to the plant next door', 'M wmt', 'n2', O0(lambda y, c, p: f'=MIN({S("lim_tg")},{q(p,"tlleft")})')); row('tlleft', 'Taganito: low-grade reserves left (4.8 taken off for 2026)', 'M wmt', 'm', lambda y, c, p: f'={G("tg_lim")}-4.8' if p is None else f'={q(p,"tlleft")}-{q(c,"tl")}')
        row('trev', 'Taganito: sales, with US$8M of services', 'US$m', 'm', O0(lambda y, c, p: f'={q(c,"tq")}*{q(c,"px")}*{S("prem")}+{q(c,"tl")}*{q(c,"pl")}+IF({q(c,"tl")}>0,8,0)')); row('tcost', 'Taganito: cost before royalties', 'PHPm', 'm', O0(lambda y, c, p: f'={q(c,"mix")}*({q(c,"tq")}*{S("cs_tg")}+{q(c,"tl")}*{S("cl")})'))
        row('tnp', 'Taganito: net profit, times the chance of renewal after 2034', 'PHPm', 'm', O0(lambda y, c, p: f'=MAX(0,(1-{S("mtax")})*({q(c,"trev")}*{S("php")}*(1-{S("roy_tg")})-{q(c,"tcost")}))*IF({c}{H}>2035,{S("ren")},1)'), bold=True)
        row('share', 'PAMCO share of mine profit: 36.0% and 33.5%', 'JPYm', 'm', lambda y, c, p: ser('div0', y, c, p) if p is None else f'=({G("st_rt")}*{q(c,"rnp")}+{G("st_tg")}*{q(c,"tnp")})*{S("fx")}/{S("php")}', bold=True); row('div', 'Dividends from the mines', 'JPYm', 'm', lambda y, c, p: f'={q(c,"share")}' if p is None else f'={q(c,"share")}*{S("pay")}', pv=True, bold=True); row('wht', 'Tax on those dividends', 'JPYm', 'm', lambda y, c, p: f'={q(c,"div")}*{S("wht")}', pv=True)
        row('vol', 'Nickel sold', 't', 'n0', lambda y, c, p: ser('vol', y, c, p) or f'={q(p,"vol")}'); row('usd', 'Yen per US dollar', 'JPY', 'px', lambda y, c, p: '=157.94' if p is None else f'={S("fx")}')
        row('rvt', 'Sales per tonne', 'JPYm', 'n3', lambda y, c, p: f'={S("real")}*{q(c,"lme")}*{q(c,"usd")}/10^6'); row('oret', 'Ore, delivered, per tonne', 'JPYm', 'n3', lambda y, c, p: f'=({q(c,"px")}+{S("frt")}*{q(c,"ix")})*{S("wmt")}*{q(c,"usd")}/10^6')
        row('othvt', 'Power, coal and other variable cost per tonne, after the matte saving', 'JPYm', 'n3', lambda y, c, p: f"=({S('othv')}-{S('sav')}*"+(ser('w_sav', y, c, p)[1:] if y <= 2037 else '1')+f")*{q(c,'ix')}"); row('con', 'Left per tonne to pay fixed cost', 'JPYm', 'n3', lambda y, c, p: f'={q(c,"rvt")}-{q(c,"oret")}-{q(c,"othvt")}', bold=True)
        row('fix', 'Fixed plant cost', 'JPYm', 'm', lambda y, c, p: f'={hf(y)}{S("fixp")}*{q(c,"ix")}'); row('ga', 'Head office and research overhead', 'JPYm', 'm', lambda y, c, p: f'={hf(y)}{S("ga")}*{q(c,"ix")}'); row('go', 'Gas, power, calcium and other profit', 'JPYm', 'm', lambda y, c, p: ser('g_oth', y, c, p) or f'={q(p,"go")}')
        row('sm', 'Cash result of running it, before upkeep spending', 'JPYm', 'm', lambda y, c, p: f'={q(c,"con")}*{q(c,"vol")}-{q(c,"fix")}-{q(c,"ga")}', bold=True)
        tr = lambda c: f'{S("tax_rate")}*IF({c}{H}<=2041,1-{S("nol_lim")},1)'; ins = f'{G("inv0")}'; Yc = S('yc'); S0 = f'({S("yd")}+2)'; E = f'({S("yd")}+2+{S("nl")})'
        shut = lambda c, y0: f'({S("clo")}*{q(c,"ix")}*(0.5*({c}{H}={y0})+0.3*({c}{H}={y0}+1)+0.2*({c}{H}={y0}+2))+{S("wcl")}*{ins}*({c}{H}={y0})-{S("land")}*{G("land0")}*({c}{H}={y0}+2))'
        lnv = lambda c: f'IF({q(c,"div")}-{q(c,"wht")}>{S("lean")}*{q(c,"ix")},{S("lean")}*{q(c,"ix")},0)'   # once the mines no longer cover the head office, the board winds the company up
        row('closeA', 'Closing cost: half, then 30%, then 20%; loss on stock; land sold', 'JPYm', 'm', lambda y, c, p: f'={shut(c, Yc)}', pv=True); row('leanA', 'Head office after closing, until mine dividends no longer cover it', 'JPYm', 'm', lambda y, c, p: f'=IF({c}{H}>={Yc},{lnv(c)},0)', pv=True); row('capA', 'Upkeep spending', 'JPYm', 'm', lambda y, c, p: f'=IF({c}{H}<{Yc},{hf(y)}{S("capc")},0)')
        goA = lambda c: f'IF({c}{H}<{Yc},{q(c,"go")},MAX(0,{q(c,"go")}))'; goB = lambda c: f'IF({c}{H}<{E},{q(c,"go")},MAX(0,{q(c,"go")}))'   # loss-making side lines stop with the plant
        pa = lambda c: f'({goA(c)}+IF({c}{H}<{Yc},{q(c,"sm")},0)-{q(c,"leanA")}-{q(c,"closeA")})'
        row('taxA', 'Tax, half of it covered by old losses to FY41', 'JPYm', 'm', lambda y, c, p: f'={tr(c)}*MAX(0,{pa(c)})'); row('A', 'Cash flow, Path A', 'JPYm', 'm', lambda y, c, p: f'={pa(c)}-{q(c,"taxA")}-{q(c,"capA")}', pv=True, bold=True)
        on = lambda c: f'AND({c}{H}>={S0},{c}{H}<{E})'; own = f'({S("refit")}*(1-{S("share_r")}))'
        row('feeB', 'Processing fee', 'JPYm', 'm', lambda y, c, p: f'=IF({on(c)},{S("fee")}*{S("nv")}*{S("fx")},0)'); row('opB', 'Profit on the fee: cost plus margin', 'JPYm', 'm', lambda y, c, p: f'={q(c,"feeB")}*{S("mk")}/(1+{S("mk")})', pv=True)
        row('recB', 'Refit money returned through the fee, five years', 'JPYm', 'm', lambda y, c, p: f'=IF(AND({c}{H}>={S0},{c}{H}<{S0}+5),{own}*{S("rec")}/5,0)'); row('refB', 'Refit paid by PAMCO', 'JPYm', 'm', lambda y, c, p: f'=IF(OR({c}{H}={S("yd")},{c}{H}={S("yd")}+1),{own}/2*{q(c,"ix")},0)', pv=True)
        row('closeB', 'Closing cost when the work ends', 'JPYm', 'm', lambda y, c, p: f'={shut(c, E)}'); row('leanB', 'Head office: the part the fee does not cover, then the lean one', 'JPYm', 'm', lambda y, c, p: f'=IF({on(c)},{q(c,"ga")}*(1-{S("absb")}),IF({c}{H}>={E},{lnv(c)},0))')
        row('capB', 'Upkeep spending', 'JPYm', 'm', lambda y, c, p: f'=IF({c}{H}<{S0},{hf(y)}{S("capc")},IF({on(c)},500*{q(c,"ix")},0))'); pb = lambda c: f'({goB(c)}+IF({c}{H}<{S0},{q(c,"sm")},0)+{q(c,"opB")}-{q(c,"leanB")}-{q(c,"closeB")})'
        row('taxB', 'Tax', 'JPYm', 'm', lambda y, c, p: f'={tr(c)}*MAX(0,{pb(c)})'); row('B', 'Cash flow, Path B', 'JPYm', 'm', lambda y, c, p: f'={pb(c)}-{q(c,"taxB")}-{q(c,"capB")}-{q(c,"refB")}+{q(c,"recB")}', pv=True, bold=True)
        PE = f'$C${KF["pe"]}'; mixp = lambda x, z: f'={PE}*({z})+(1-{PE})*({x})'
        row('wS', 'Chance the smelter still makes nickel', '%', 'p', lambda y, c, p: mixp(f'IF({c}{H}<{Yc},1,0)', f'IF({c}{H}<{S0},1,0)')); row('wN', 'Chance nodules are being processed', '%', 'p', lambda y, c, p: f'={PE}*IF({on(c)},1,0)')
        row('gow', 'Profit of gas, power, calcium and other', 'JPYm', 'm', lambda y, c, p: mixp(goA(c), goB(c)))
        row('srev', 'Nickel sales', 'JPYm', 'm', lambda y, c, p: f'={q(c,"wS")}*{q(c,"vol")}*{q(c,"rvt")}', bold=True); row('nrev', 'Nodule fee and refit refund', 'JPYm', 'm', lambda y, c, p: f'={PE}*({q(c,"feeB")}+{q(c,"recB")})', bold=True)
        row('c_ore', 'Ore', 'JPYm', 'm', lambda y, c, p: f'={q(c,"wS")}*{q(c,"vol")}*{q(c,"oret")}'); row('c_oth', 'Power, coal and other variable cost', 'JPYm', 'm', lambda y, c, p: f'={q(c,"wS")}*{q(c,"vol")}*{q(c,"othvt")}'); row('c_fix', 'Fixed plant cost', 'JPYm', 'm', lambda y, c, p: f'={q(c,"wS")}*{q(c,"fix")}'); row('c_toll', 'Cost of nodule work', 'JPYm', 'm', lambda y, c, p: f'={PE}*({q(c,"feeB")}-{q(c,"opB")})')
        row('c_hq', 'Head office', 'JPYm', 'm', lambda y, c, p: f'={q(c,"wS")}*{q(c,"ga")}+(1-{PE})*{q(c,"leanA")}+{PE}*{q(c,"leanB")}'); row('c_close', 'Closing cost', 'JPYm', 'm', lambda y, c, p: mixp(q(c, 'closeA'), q(c, 'closeB'))); row('capex', 'Upkeep spending', 'JPYm', 'm', lambda y, c, p: mixp(q(c, 'capA'), q(c, 'capB'))); row('refcap', 'Refit', 'JPYm', 'm', lambda y, c, p: f'={PE}*{q(c,"refB")}'); row('taxw', 'Japanese tax', 'JPYm', 'm', lambda y, c, p: mixp(q(c, 'taxA'), q(c, 'taxB')))
        row('F', 'Cash flow of the smelter side, before working capital', 'JPYm', 'm', lambda y, c, p: mixp(q(c, 'A'), q(c, 'B')), pv=True, bold=True)
        ov = f"({'+'.join(['PartsValue!$B$%d*%s' % (r, S(k)) if k else 'PartsValue!$B$%d*%s' % (r, h) for r, k, h in OROWS])})"
        row('sale', 'Other stakes sold when the plant shuts', 'JPYm', 'm', lambda y, c, p: f'={S("sell")}*{ov}*({c}{H}={Yc})'); row('sowa', 'Pacific Sowa and small affiliates: profit share', 'JPYm', 'm', lambda y, c, p: (ser('sowa_p', y, c, p) or f'={q(p,"sowa")}')+(f'*(1-{S("sell")}*({c}{H}>={Yc}))' if y <= 2037 else ''))
        row('eqp', 'Share of affiliates\' profit in the accounts', 'JPYm', 'm', lambda y, c, p: f'={q(c,"share")}+{q(c,"sowa")}'); row('dvr', 'Dividends received from affiliates', 'JPYm', 'm', lambda y, c, p: f'={q(c,"div")}+0.5*{q(c,"sowa")}')
        flow = lambda c: f'({q(c,"F")}+({q(c,"div")}-{q(c,"wht")})*(1-{S("disc")}))'
        row('nv', 'Value at year end of everything after that year, stakes included, cash and working capital left out', 'JPYm', 'm', lambda y, c, p: f'={ov}*(1-{S("sell")}*({c}{H}>={Yc}))+SUMPRODUCT(({c1("F")}+({c1("div")}-{c1("wht")})*(1-{S("disc")}))*(${a_}{H}:${z_}{H}>{c}{H})/(1+{w})^(${a_}{H}:${z_}{H}-{c}{H}-0.5))')
        # value today
        m.sec(ws, 4, 'Value today', 6); m.head(ws, 5, ['Item', '', 'JPY m', 'Per share, yen', '', '']); sh = m.named['sh_fd0']; lc, fc = L(m.col['fy', 10]), L(m.col['fy', 0])
        wcv = f"-SUMPRODUCT({n}!{fc}{m.pos['dnwc']}:{lc}{m.pos['dnwc']},{yc(Y0)}{RW['df']}:{yc(2037)}{RW['df']})"
        v = dict(cash='=PartsValue!$B$30-PartsValue!$B$31-PartsValue!$B$32', mines=f'=(C{RW["div"]}-C{RW["wht"]})*(1-{S("disc")})', oth='='+ov, burn=f'=C{RW["A"]}+C{RW["closeA"]}+C{RW["leanA"]}', close=f'=-C{RW["closeA"]}', lean=f'=-C{RW["leanA"]}', wc='='+wcv, nod=f'=C{KF["pe"]}*(C{KF["vb"]}-C{KF["va"]})')
        for k in VR: m.put(ws, SV[k], 1, VL[k]); m.put(ws, SV[k], 3, v[k], 'm'); m.put(ws, SV[k], 4, f'=C{SV[k]}/{sh}', 'px')
        m.put(ws, R_TOT, 1, 'Value of the company', bold=True); m.put(ws, R_TOT, 3, f'=SUM(C6:C13)', 'm', bold=True); m.put(ws, R_SH, 1, 'Diluted shares today (m)'); m.put(ws, R_SH, 3, f'={sh}', '#,##0.000')
        m.put(ws, R_PS, 1, 'VALUE PER SHARE', bold=True); m.put(ws, R_PS, 3, f'=MAX(0.01,C{R_TOT}/C{R_SH})', 'px', bold=True); m.put(ws, R_PS, 4, 'Never below zero: shareholders cannot lose more than they own', italic=True)
        for r, dfk, dd, lab in ((R_LO, 'dlo', .10, 'Low end: rate two points higher and a minority discount 10 points larger'), (R_HI, 'dhi', -.10, 'High end: rate two points lower and a minority discount 10 points smaller')):
            m.put(ws, r, 1, lab); pvx = lambda k: f'SUMPRODUCT({c1(k)},{c1(dfk)})'; m.put(ws, r, 3, f'=MAX(0.01,(C6+C8+C{SV["wc"]}+({pvx("div")}-{pvx("wht")})*(1-{S("disc")}-({dd}))+{pvx("F")})/C{R_SH})', 'px')
        kf = dict(va=(f'=C{RW["A"]}', 'm'), vb=(f'=C{RW["B"]}', 'm'), pe=(f'=IF(C{KF["vb"]}>C{KF["va"]},{S("pn")},0)', 'p'), pvm=(f'=C{RW["div"]}-C{RW["wht"]}', 'm'), pre=(f'=C{R_TOT}/C{R_SH}', 'px'), nodps=(f'=MAX(0.01,(C{R_TOT}-C{SV["nod"]}+MAX(0,C{KF["vb"]}-C{KF["va"]}))/C{R_SH})', 'px'), multi=(f'=C{SV["mines"]}/{yc(2028)}{RW["div"]}', 'x'), burn3=(f'=-SUM({yc(2027)}{RW["F"]}:{yc(2029)}{RW["F"]})/2.5', 'm'))
        for k, r in KF.items(): m.put(ws, r, 1, KL[k]); m.put(ws, r, 3, kf[k][0], kf[k][1], bold=True)
        m.checks += [(f'{t}: the two paths, weighted, equal the parts above', f'=ABS({t}!C{RW["F"]}-{t}!C{SV["burn"]}-{t}!C{SV["close"]}-{t}!C{SV["lean"]}-{t}!C{SV["nod"]})<0.5'), (f'{t}: ore taken never exceeds reserves', f'=AND(MIN({t}!{a_}{RW["rleft"]}:{z_}{RW["rleft"]})>=-0.001,MIN({t}!{a_}{RW["tleft"]}:{z_}{RW["tleft"]})>=-0.001,MIN({t}!{a_}{RW["tlleft"]}:{z_}{RW["tlleft"]})>=-0.001)'),
                     (f'{t}: smelter side ties to the unlevered cash flow of the statements, before working capital, FY27 to FY37', f'=SUMPRODUCT(ABS({n}!{fc}{m.pos["ufcf"]}:{lc}{m.pos["ufcf"]}+{n}!{fc}{m.pos["dnwc"]}:{lc}{m.pos["dnwc"]}-{t}!{yc(Y0)}{RW["F"]}:{yc(2037)}{RW["F"]}))<1')]
        ws.column_dimensions['A'].width = 78; ws.column_dimensions['C'].width = 13; ws.column_dimensions['D'].width = 13; ws.freeze_panes = 'B4'
        for c in range(C0, C0+NY): ws.column_dimensions[L(c)].width = 9.5
    return fn
OROWS = [(33, 'sowa', None), (34, None, 1), (35, None, 1), (36, 'mir', None), (37, None, .5)]

def hook(m, ws):
    """Links the case sheets to the parts sheets, adds the lines the shared engine lacks, writes PartsValue."""
    pos, col, sr = m.pos, m.col, m.sr; fy = lambda y: L(col['fy', y]); fq = lambda i: L(col['fq', i])
    LINK = dict(rev_ni_d='srev', rev_nod_d='nrev', c_ore_d='c_ore', c_othv_d='c_oth', c_fix_d='c_fix', c_toll_d='c_toll', c_hq_d='c_hq', c_close_d='c_close', capex_core_d='capex', capex_nod_d='refcap', eqp_d='eqp', dvr_d='dvr', gow_d='gow', wht_d='wht', taxw_d='taxw', sale_d='sale', nv_d='nv', x_wS='wS', x_wN='wN', x_px='px', x_con='con', x_sm='sm', x_div='div', x_share='share')
    for n in CASES:
        t = f'Parts_{n}'; s = m.sheets[n]; D = lambda k: f'$D${sr[k]}'
        for y in range(m.Y):
            for k, r in LINK.items(): m.put(s, pos[k], col['fy', y], f'={t}!{yc(Y0+y)}{RW[r]}', {'x_wS': 'p', 'x_wN': 'p', 'x_px': 'px', 'x_con': 'n3'}.get(k, 'm'))
            m.put(s, pos['rev_gas_d'], col['fy', y], f'={fy(y)}{pos["r_gas"]}', 'm'); m.put(s, pos['rev_oth_d'], col['fy', y], f'={fy(y)}{pos["r_oth"]}', 'm'); m.put(s, pos['c_gas_d'], col['fy', y], f'={fy(y)}{pos["r_gas"]}+{fy(y)}{pos["r_oth"]}-{fy(y)}{pos["gow_d"]}', 'm')
            # stock and bills follow nickel sales; the fee business and the small lines need little
            for k, big, small in (('ar', .32, .12), ('inv', .68, .03), ('oca', .16, .05), ('ap', .095, .10), ('ocl', .045, .05)): m.put(s, pos[k+'_pct'], col['fy', y], f'=({big}*{fy(y)}{pos["rev_ni_d"]}+{small}*({fy(y)}{pos["rev_d"]}-{fy(y)}{pos["rev_ni_d"]}))/{fy(y)}{pos["rev_d"]}', 'p')
            if y:
                pv = fy(y-1); m.put(s, pos['dividend'], col['fy', y], f'=MIN({D("doe")}*{pv}{pos["equity"]},MAX(0,{pv}{pos["cash"]}-{D("floor")}))', 'm')
                wr = f'IF({Y0+y}={D("yc")},(1-{t}!$C${KF["pe"]})*{pv}{pos["ppe_core"]},0)'; m.put(s, pos['dep_core_r'], col['fy', y], f'=330*{fy(y)}{pos["x_wS"]}+{wr}', 'm')
                m.put(s, pos['dep_nod_r'], col['fy', y], f"=SUM({fy(max(0,y-5))}{pos['capex_nod_d']}:{fy(y-1)}{pos['capex_nod_d']})/5", 'm')
            else: m.put(s, pos['dividend'], col['fy', 0], '=PartsValue!$B$31', 'm'); m.put(s, pos['dep_core_r'], col['fy', 0], 156, 'm', '0000FF')
        one = {**{'v_'+k: f'={t}!D{SV[k]}' for k in VR}, **{'m_'+k: f'={t}!C{SV[k]}' for k in VR}, **{'f_'+k: f'={t}!C{r}' for k, r in KF.items()}, 'f_psale': f'={t}!C{R_TOT}', 'f_lo': f'={t}!C{R_LO}', 'f_hi': f'={t}!C{R_HI}', **{'t_'+x['key']: x['cases'][CASES.index(n)] for x in WI}, **{'tw_'+x['key']: x['weighted'] for x in WI}, **{'ts_'+x['key']: x['start'][1] for x in WI}, **{'tf_'+x['key']: x['fair'] for x in WI}}
        for k, f in one.items():
            for y in range(m.Y): s.cell(pos[k], col['fy', y]).value = None
            m.put(s, pos[k], col['fy', 0], f, 'px' if k[0] in 'vt' or k in ('f_pre', 'f_nodps', 'f_lo', 'f_hi') else 'p' if k == 'f_pe' else 'x' if k == 'f_multi' else 'm')
        cells = [(fq(i), fq(i-1) if i else L(col['aq', m.ppy-1]), fy(m.qfy[i]), f'/{fq(i)}7') for i in range(m.nq)]+[(fy(y), fy(y-1), fy(y), '') for y in range(3, m.Y)]
        for c, pc, fc, nn in cells:
            g = lambda k: f'{fc}{pos[k]}{nn}'; A = lambda k, x: s[f'{c}{pos[k]}'].__setattr__('value', s[f'{c}{pos[k]}'].value+x)
            A('int_inc', f'+{g("eqp_d")}'); A('cfo', f'-{g("eqp_d")}+{g("dvr_d")}'); A('onca', f'+{g("eqp_d")}-{g("dvr_d")}-{g("sale_d")}')
            for k in ('dcash', 'raise_x'):
                x = s[f'{c}{pos[k]}']; x.value = x.value+f'+{g("sale_d")}' if k == 'dcash' else x.value.replace(f'-{c}{pos["capex"]}', f'-{c}{pos["capex"]}+{g("sale_d")}', 1)
                if k == 'raise_x': assert g('sale_d') in x.value
            m.put(s, pos['tax_u'], s[f'{c}1'].column, f'={g("taxw_d")}', 'm'); m.put(s, pos['tax'], s[f'{c}1'].column, f'={g("taxw_d")}+{g("wht_d")}', 'm')
            for a, b in (('', 'pbt'), ('_u', 'ebit')):   # tax losses follow the parent's own result: affiliates' profit is not taxed in Japan
                for k in ('nol_use', 'nol'):
                    x = s[f'{c}{pos[k+a]}']
                    if b == 'pbt': x.value = x.value.replace(f'{c}{pos["pbt"]}', f'({c}{pos["pbt"]}-{g("eqp_d")})')
        AA = m.A[n]
        for e, y in (('e5', 5), ('e10', 10)):
            r = int(AA[e].split('$')[-1]); m.put(s, r, 1, f'Value at end {m.fyl[y]} of later cash flows and stakes, from {t}'); m.put(s, r, 4, f'={fy(y)}{pos["nv_d"]}', 'm'); m.put(s, r, 5, 'Replaces the exit multiple, which means nothing for a company with an operating loss', italic=True)
        for k, lab in LABELS.items(): s.cell(pos[k], 1).value = lab
        s.row_dimensions.group(9, 8+len(m.c['scalars']), outline_level=1, hidden=True); s.sheet_properties.outlinePr.summaryBelow = False
        m.put(s, 2, 1, m.c['case_story'][n]+f'  [Rows 9 to {8+len(m.c["scalars"])} hold the constants and are folded: click + at the left edge to open.]')
    value_tab(m, ws); fin = m.finish
    def finish():
        for t in ('IS', 'BS', 'CF', 'Hist_A', 'Hist_Q', 'Metrics'):
            for r in m.sheets[t].iter_rows(min_row=4, max_col=1):
                if r[0].value in RELABEL: r[0].value = RELABEL[r[0].value]
        # The project rule sets the top of the start range from the year-5 price alone, without dividends. It is left as it is. PAMCO pays about 5% a year, so a line below shows, for information only, what counting dividends would do.
        bz = m.sheets['BuyZone']; Z = m.zone; g_ = m.G; dv = '+'.join(f'{n}!$D${m.sr["prob"]}*{n}!$D${m.sr["div_ps"]}' for n in CASES); st, mo = Z['start'], Z['more']
        # Work around a fault: when the 7% test caps the start range, the shared formula puts the low end of "buy more" above its high end. 25% below the start range is the same rule and keeps the order.
        m.put(bz, mo, 2, f'=B{st}*(1-{g_["mos"]})', 'px', bold=True); m.put(bz, mo, 3, f'=C{st}*(1-{g_["mos"]})', 'px', bold=True)
        r = max(Z.values())+3; m.put(bz, r, 1, 'For information, not used: top of the start range if dividends counted towards the 7% a year'); m.put(bz, r, 4, f"=MIN(D{Z['fv']},(C{Z['px5']}+C{Z['yrs']}*({dv}))/(1+{g_['zr']})^C{Z['yrs']})", 'px')
        m.put(bz, r, 5, 'The shared rule leaves dividends out. It was written for companies that pay none', italic=True)
        for n in CASES: m.put(m.sheets[n], m.pos['f_topd'], m.col['fy', 0], f'=BuyZone!D{r}', 'px')
        fin()
    m.finish = finish
LABELS = dict(int_inc='Interest, rent and share of affiliates\' profit', onca='Stakes in other companies and other', cfo='Cash from operations, incl. dividends received', tax='Income tax and tax on dividends received', dcash='Net change in cash, incl. stakes sold', other_opex='Closing cost')
RELABEL = {'Interest income and other, net': 'Interest, rent, one-offs and share of affiliates\' profit', 'Interest income and other': 'Interest, rent and share of affiliates\' profit', 'Other non-current assets': 'Stakes in other companies and other', 'Other operating items': 'Closing cost', 'Net change in cash': 'Net change in cash, incl. stakes sold', 'Cash from operations': 'Cash from operations, incl. dividends received'}

def value_tab(m, ws):
    O = I.OTH; m.title('PartsValue', 'Where the value comes from, yen per share', 'Links to the three Parts tabs.')
    m.head(ws, 4, ['Part', *CASES, 'Weighted']); pr = [f'{n}!$D${m.sr["prob"]}' for n in CASES]; W = lambda r: '='+'+'.join(f'{p}*{c}{r}' for p, c in zip(pr, 'BCD'))
    def line(r, lab, f, ft='px', b=False, wt=True):
        m.put(ws, r, 1, lab, bold=b)
        for j, n in enumerate(CASES): m.put(ws, r, 2+j, f(n), ft, bold=b)
        if wt: m.put(ws, r, 5, W(r), ft, bold=b)
    for i, k in enumerate(VR): line(5+i, VL[k], lambda n: f'=Parts_{n}!D{SV[k]}')
    line(13, 'VALUE PER SHARE', lambda n: f'=Parts_{n}!C{R_PS}', b=True); line(14, 'Low end: rate +2 points, minority discount +10 points', lambda n: f'=Parts_{n}!C{R_LO}'); line(15, 'High end: rate -2 points, minority discount -10 points', lambda n: f'=Parts_{n}!C{R_HI}')
    for i, k in enumerate(KF): line(16+i, KL[k], lambda n: f'=Parts_{n}!C{KF[k]}', {'pe': 'p', 'pre': 'px', 'nodps': 'px', 'multi': 'x'}.get(k, 'm'))
    m.sec(ws, 26, 'Reading the price', 5); mc = m.named['mktcap']
    m.put(ws, 27, 1, 'Market value, JPY m'); m.put(ws, 27, 2, f'={mc}', 'm'); m.put(ws, 28, 1, 'Losses the price allows for: cash, mines and other stakes in the base case, less market value', bold=True); m.put(ws, 28, 2, f'=Parts_Base!C6+Parts_Base!C7+Parts_Base!C8-{mc}', 'm', bold=True)
    m.sec(ws, 29, 'Balance sheet amounts used, JPY m', 5)
    for r, lab, v, s in ((30, 'Cash and securities, 30 September 2026', O['cash'], I.H1), (31, 'Interim dividend paid on 3 December 2026: 65 yen x 17.395M shares', O['interim'], I.H1), (32, 'Minority interests', O['minor'], I.H1), (33, 'Pacific Sowa: 45.2% of net assets of 16,415', O['sowa'], I.FB), (34, 'Amita Holdings: 32.2% of market value of 6.39B, 24 December 2026', O['amita'], I.SA), (35, 'Nickel Asia: 146.1M shares at PHP 3.45 x 2.5264', O['nac'], 'https://stockanalysis.com/quote/pse/NIKL/statistics/'), (36, 'MiRESSO, at cost', O['mir'], I.YUHO), (37, 'Small affiliates at book, counted at half', O['small'], I.FB)):
        m.put(ws, r, 1, lab); m.put(ws, r, 2, v, 'm', '0000FF'); m.put(ws, r, 3, s, italic=True)
    r = 39
    if WI:
        m.sec(ws, r, 'What moves the answer: one change at a time (pasted by whatif.py from the second calculation; run it again after changing inputs)', 9); r += 1; m.head(ws, r, ['Change', *CASES, 'Weighted', 'Fair value with the big idea', 'Start from', 'Start up to', 'Signal'])
        for x in WI:
            r += 1; m.put(ws, r, 1, x['label'])
            for j, v in enumerate([*x['cases'], x['weighted'], x['fair'], *x['start']]): m.put(ws, r, 2+j, v, 'px', '0000FF')
            m.put(ws, r, 9, x['signal'])
        m.checks.append(('The pasted what-ifs match the live model (if not, run whatif.py again)', f'=ABS(PartsValue!E13-{WI[0]["weighted"]})<0.5'))
    ws.column_dimensions['A'].width = 84
    for c in 'BCDEFGHI': ws.column_dimensions[c].width = 15

def mine_check(m, ws):
    m.title('MineCheck', 'Does the mine model rebuild reported profit?', 'Volumes, prices and profits as reported by Nickel Asia, 100% of each mine. Costs, premium and services are my fit. 9M26 is nine months.')
    m.head(ws, 4, ['', '2022', '2023', '2024', '2025', '9M 2026', 'Source']); S = lambda k: f'Base!$D${m.sr[k]}'
    dat = [('Nickel price, US$ a tonne', [25834, 21521, 16814, 15162, 17344], 'n0', I.PINK+' ; '+I.PINK25), ('Average export ore price, US$ a wet tonne', [39.39, 30.59, 27.34, 36.14, 39.58], 'px', I.NAC+' ; '+I.NACQ), ('Low-grade ore price, US$ a wet tonne (2025 worked out from the averages)', [18.72, 14.66, 10.50, 10.63, 12.67], 'px', I.NAC), ('Pesos per US dollar', [None, 55.78, 57.36, 57.22, 61.34], 'px', I.NAC),
           ('Rio Tuba: ore exported, M wmt', [1.5, 1.6, 1.8, 2.8, 1.92], 'n2', I.NAC), ('Rio Tuba: low-grade ore, M wmt', [2.7, 2.6, 2.4, 2.5, 1.88], 'n2', I.NAC), ('Taganito: ore exported, M wmt', [3.2, 3.7, 4.1, 3.9, 3.65], 'n2', I.NAC), ('Taganito: low-grade ore, M wmt', [4.7, 4.5, 4.5, 4.9, 3.54], 'n2', I.NAC), ('Rio Tuba: excise and royalties, share of sales', [None, None, .050, .050, .08], 'p', I.NAC+' (2026: my estimate)'), ('Taganito: excise and royalties, share of sales', [None, None, .094, .096, .105], 'p', I.NAC+' (2026: my estimate)'), ('Part of a year', [1, 1, 1, 1, .75], 'n2', ''),
           ('Rio Tuba: net profit reported, PHP m', [None, None, 1605.032, 2433.874, 2329], 'm0', I.NAC+' ; '+I.NACQ), ('Taganito: net profit reported, PHP m', [None, None, 2556.502, 4893.802, 5817], 'm0', I.NAC+' ; '+I.NACQ)]
    for i, (lab, v, ft, s) in enumerate(dat):
        m.put(ws, 5+i, 1, lab); m.put(ws, 5+i, 7, s)
        for j, x in enumerate(v): m.put(ws, 5+i, 2+j, x if x is not None else 'n/a', ft, '0000FF')
    m.put(ws, 18, 1, 'Export ore price over nickel price', bold=True); m.put(ws, 19, 1, 'Low-grade ore price over nickel price', bold=True); lab = ['Rio Tuba: net profit, my model', 'Taganito: net profit, my model', 'PAMCO share, reported', 'PAMCO share, my model', 'Difference']
    for i, x in enumerate(lab): m.put(ws, 20+i, 1, x, bold=i == 4)
    for j in range(5):
        c = L(2+j); m.put(ws, 18, 2+j, f'={c}6/{c}5', '0.00000'); m.put(ws, 19, 2+j, f'={c}7/{c}5', '0.00000')
        if j < 2: continue
        ix = f'(1+{S("pinf")})^{j-3}'; m.put(ws, 20, 2+j, f'=(1-{S("mtax")})*(({c}9*{c}6+{c}10*{c}7+9*{c}15)*{c}8*(1-{c}13)-{ix}*({c}9*{S("cs_rt")}+{c}10*{S("cl")}))', 'm0'); m.put(ws, 21, 2+j, f'=(1-{S("mtax")})*(({c}11*{c}6*{S("prem")}+{c}12*{c}7+8*{c}15)*{c}8*(1-{c}14)-{ix}*({c}11*{S("cs_tg")}+{c}12*{S("cl")}))', 'm0')
        m.put(ws, 22, 2+j, f'={m.G["st_rt"]}*{c}16+{m.G["st_tg"]}*{c}17', 'm0'); m.put(ws, 23, 2+j, f'={m.G["st_rt"]}*{c}20+{m.G["st_tg"]}*{c}21', 'm0'); m.put(ws, 24, 2+j, f'={c}23/{c}22-1', 'p', bold=True)
    m.put(ws, 25, 1, 'Nickel price for 2026 is the average of the three quarters published by the World Bank: 17,339, 18,119 and 16,575.', italic=True)
    m.checks.append(('MineCheck: my mine model is within 5% of reported profit over the three periods together', '=ABS(SUM(MineCheck!D23:F23)/SUM(MineCheck!D22:F22)-1)<0.05'))
    r = 27; m.sec(ws, r, 'The same stakes on five measures, JPY m', 7); rows = [('PAMCO share of 2025 profit, PHP m x 2.5264', '=E22*2.5264'), ('At 6.64 times profit, as Nickel Asia trades', '=B28*6.64'), ('At 4 times profit', '=B28*4'), ('At 1.11 times book, as Nickel Asia trades: (0.36 x 5,180 + 0.335 x 7,709) x 2.5264 x 1.11', '=(0.36*5180+0.335*7709)*2.5264*1.11'), ('My base case, before the minority discount', f'=Parts_Base!C{KF["pvm"]}'), ('My base case, after it', f'=Parts_Base!C{SV["mines"]}'), ('   as a multiple of 2025 profit', '=B33/B28')]
    for i, (a, f) in enumerate(rows): m.put(ws, r+1+i, 1, a); m.put(ws, r+1+i, 2, f, 'x' if 'multiple' in a else 'm0')
    ws.column_dimensions['A'].width = 82; ws.column_dimensions['G'].width = 60
    for c in 'BCDEF': ws.column_dimensions[c].width = 12

def smelter_check(m, ws):
    m.title('SmelterCheck', 'Does the smelter model rebuild the losses already reported?', 'JPY m. Nickel price and yen are those the company says it applied. Cash result means before depreciation and before stock write-downs.')
    m.head(ws, 4, ['', 'FY26', 'First half FY27', 'Together', 'Source']); S = lambda k: f'Base!$D${m.sr[k]}'; o = lambda *v: v
    rows = [('Nickel price applied, US$ a tonne', 15234, 17835, 'n0', I.DECK), ('Yen per US dollar', 150.87, 159.51, 'px', I.DECK), ('Export ore price over nickel price', .00238, .00228, '0.00000', 'MineCheck: 2025 and nine months of 2026'), ('Nickel sold, tonnes', 3962, 1844, 'n0', I.DECK), ('Part of a year', 1, .5, 'n2', ''),
            ('Sales per tonne, JPY m', *[f'={S("real")}*{c}5*{c}6/10^6' for c in 'BC'], 'n3', ''), ('Ore, delivered', *[f'=({c}5*{c}7+{S("frt")})*{S("wmt")}*{c}6/10^6' for c in 'BC'], 'n3', ''), ('Power, coal and other', *[f'={S("othv")}' for c in 'BC'], 'n3', ''), ('Left per tonne to pay fixed cost', *[f'={c}10-{c}11-{c}12' for c in 'BC'], 'n3', ''),
            ('Smelter and head office, my model', *[f'={c}13*{c}8-({S("fixp")}+{S("ga")})*{c}9' for c in 'BC'], 'm0', ''), ('Gas and other, reported', -156, -212, 'm0', I.H1), ('Cash result, my model', *[f'={c}14+{c}15' for c in 'BC'], 'm0', ''),
            ('Operating result, reported', -4971, -4009, 'm0', I.H1), ('Depreciation', 352, 150, 'm0', I.H1), ('Stock write-downs in cost of sales (a minus is a gain)', -2275, 1308, 'm0', I.DECK), ('Cash result, reported', *[f'=SUM({c}17:{c}19)' for c in 'BC'], 'm0', ''), ('Difference', *[f'={c}16-{c}20' for c in 'BC'], 'm0', '')]
    for i, (lab, a, b, ft, src) in enumerate(rows):
        bold = i in (8, 11, 15, 16); m.put(ws, 5+i, 1, lab, bold=bold); m.put(ws, 5+i, 5, src)
        for j, v in ((2, a), (3, b)): m.put(ws, 5+i, j, v, ft, None if isinstance(v, str) else '0000FF', bold=bold)
        if i in (11, 15, 16): m.put(ws, 5+i, 4, f'=B{5+i}+C{5+i}', ft, bold=True)
    for i, x in enumerate(['The money left per tonne is close to zero. Nearly the whole loss is fixed cost, so a higher nickel price does not fix it: ore gets dearer too.', 'Earlier years fit worse. The same sums give about -6,000 for FY25 against about -9,600 reported. Fixed cost was higher then. The model uses the lower cost of the last 18 months.', 'The first half of FY27 includes a gain or loss on timing of ore purchases that the company does not split out.']): m.put(ws, 23+i, 1, x, italic=True)
    m.checks.append(('SmelterCheck: my cash result is within 5% of the reported one over 18 months', '=ABS(SmelterCheck!D16/SmelterCheck!D20-1)<0.05')); ws.column_dimensions['A'].width = 60; ws.column_dimensions['E'].width = 60
    for c in 'BCD': ws.column_dimensions[c].width = 16

def closure(m, ws):
    m.title('ClosureCost', 'What would it cost to shut Hachinohe?', 'The company gives no figure. This tab builds a range from published cases. JPY m.')
    m.head(ws, 4, ['Item', 'Low', 'High', 'How', 'Source'])
    rows = [('Leaving pay for staff, JPY m a person', 6.1, 9.7, 'Low: Japan Display expects about 9.5B for 1,566 leavers. High: Mozal, US$60M for about 1,000 staff, contracts ended included, at 161.95', I.JDI+' ; '+I.MOZ), ('Staff at the parent', 384, 384, 'March 2026. Average age 43.3, pay 5.61M', I.YUHO), ('Leaving pay', '=B5*B6', '=C5*C6', '', ''), ('Ore contracts: provision already booked', 1273, 1273, 'Contracts run to between 2028 and 2036. Could be more', I.YUHO),
            ('Clearing the site, US$ m a hectare', 0, .85, 'Mozal: US$119M for closure and rehabilitation of a 140 hectare site. Low case: plant left standing, as Toho Zinc did', I.MOZ+' ; '+I.MOZA), ('Site, hectares', 60, 60, 'About 600,000 square metres', I.YUHO), ('Clearing the site', '=B9*B10*161.95', '=C9*C10*161.95', '', ''), ('Total', '=B7+B8+B11', '=C7+C8+C11', 'I use 12,000 in the bear, 8,000 in the base and 6,000 in the bull case', '')]
    for i, x in enumerate(rows):
        for j, v in enumerate(x): m.put(ws, 5+i, 1+j, v, ('n2' if i in (0, 4) else 'm0') if j in (1, 2) else None, '0000FF' if j in (1, 2) and not str(v).startswith('=') else None, bold=i == 7)
    for i, x in enumerate(['Toho Zinc stopped zinc smelting at Annaka by March 2025. It wrote off 7,383 of plant and booked 419 of restructuring cost in that year. The cash cost was small because the site stayed in use for recycling. ('+I.TOHO+')', 'Mozal keeps a bill of about US$5M a year for care while it is mothballed.', 'A different metal and country. Treat the high figure as an order of size, not an estimate for this site. PAMCO books no provision for clearing the site beyond 14 for restoration.']): m.put(ws, 14+i, 1, x, italic=True)
    ws.column_dimensions['A'].width = 44; ws.column_dimensions['D'].width = 90; ws.column_dimensions['E'].width = 60

def histq(m, ws):
    D, _ = raw(); per = []
    for y in (2025, 2026): per += [(f'Q1 FY{y%100}', f'Q1 FY3/{y}', None), (f'Q2 FY{y%100}', f'H1 FY3/{y}', f'Q1 FY3/{y}'), (f'Q3 FY{y%100}', f'9M FY3/{y}', f'H1 FY3/{y}'), (f'Q4 FY{y%100}', f'FY3/{y}', f'9M FY3/{y}')]
    per += [('Q1 FY27', 'Q1 FY3/2027', None), ('Q2 FY27', 'H1 FY3/2027', 'Q1 FY3/2027')]
    m.title('HistQ', 'Ten quarters: does the history tie?', 'JPY m. Later quarters are the year to date less the period before. The company publishes no cash flow statement for the first and third quarters.'); m.head(ws, 4, ['Line']+[x[0] for x in per])
    N = lambda k: (lambda d: d.get('income: '+k, 0.0)); Bk = lambda k: (lambda d: d['balance: '+k])
    rows = [('Net sales', N('Net sales'), 0), ('Cost of sales', lambda d: -N('Cost of sales')(d), 0), ('Selling, general and administrative', lambda d: -N('Total selling, general and administrative expenses')(d), 0), ('Operating profit, rebuilt', '=SUM({c}5:{c}7)', 0), ('Operating profit, reported', N('Operating profit (loss)'), 0), ('Difference', '={c}8-{c}9', 0), ('Share of affiliates\' profit', N('Share of profit of entities under equity method'), 0), ('Other non-operating, net', lambda d: N('Total non-operating income')(d)-N('Total non-operating expenses')(d)-N('Share of profit of entities under equity method')(d), 0), ('Extraordinary, net', lambda d: N('Total extraordinary income')(d)-N('Total extraordinary losses')(d), 0), ('Income taxes', lambda d: -N('Total income taxes')(d), 0), ('Net profit, rebuilt', '={c}8+SUM({c}11:{c}14)', 0), ('Net profit incl. minorities, reported', N('Profit (loss)'), 0), ('Difference', '={c}15-{c}16', 0),
            ('Total assets', Bk('Total assets'), 1), ('Liabilities', Bk('Total liabilities'), 1), ('Net assets', Bk('Total net assets'), 1), ('Difference', '={c}18-{c}19-{c}20', 1)]
    for i, (lab, f, bal) in enumerate(rows):
        m.put(ws, 5+i, 1, lab, bold=isinstance(f, str))
        for j, (_, p, q) in enumerate(per):
            c = L(2+j); m.put(ws, 5+i, 2+j, f.format(c=c) if isinstance(f, str) else round(f(D[p])-(f(D[q]) if q and not bal else 0), 3), 'm', None if isinstance(f, str) else '0000FF', bold=isinstance(f, str))
            if lab == 'Difference': m.checks.append((f'HistQ {per[j][0]}: row {5+i} ties', f'=ABS(HistQ!{c}{5+i})<2.1'))
    m.put(ws, 24, 1, 'Reported figures are cut to whole millions, so sums can miss by up to 2.', italic=True); ws.column_dimensions['A'].width = 44
def custom(m, si): return f'=Parts_{CASES[si]}!$C${R_PS}'

def extra_charts():
    ch = sys.modules.get('charts')
    if ch is None or getattr(ch, '_pm', False): return
    base = ch.run; ch._pm = True
    def run(t):
        base(t)
        if t == '5541': draw(ch)
    ch.run = run
def draw(ch):
    plt = ch.plt; r = json.loads((P/'results.json').read_text()); out = HERE/'charts'; B = r['rows']; f0 = r['fyl'][0]; pb = r['V']['prob']; g, red, nv = '#0f9d7a', '#c8553d', '#1F3864'
    sh = dict(cash='Cash', mines='Mine\nstakes', oth='Other\nstakes', wc='Stock\nand bills', burn='Losses\nuntil shut', close='Closing\ncost', lean='Head office\nafterwards', nod='Nodule\nchance'); f, a = plt.subplots(figsize=(7.6, 3.5)); run_ = 0; top = 0
    for i, (k, lab) in enumerate(sh.items()):
        v = B['Base']['v_'+k][f0]; a.bar(i, v, bottom=run_, color=g if v >= 0 else red, width=.62); top = max(top, run_, run_+v); a.text(i, max(run_, run_+v)+40, f'{v:+,.0f}', ha='center', fontsize=8.5); run_ += v
    a.bar(8, run_, color=nv, width=.62); a.text(8, run_+40, f'¥{run_:,.0f}', ha='center', fontsize=9, weight='bold'); a.axhline(r['price'], color='#555', ls='--', lw=1); a.text(-.42, r['price']+50, f"price ¥{r['price']:,.0f}", fontsize=8.5); a.set_xticks(range(9)); a.set_xticklabels(list(sh.values())+['Base\nvalue'], fontsize=7.8); a.set_ylim(0, top*1.12); a.grid(axis='x', visible=False); a.set_title('Base case, yen per share, part by part'); f.tight_layout(); plt.savefig(out/'parts.png'); plt.close()
    fys = r['fyl'][1:]; f, ax = plt.subplots(1, 2, figsize=(7.6, 2.9))
    for c in CASES: ax[0].plot(fys, [B[c]['x_div'][y]/1000 for y in fys], color=ch.CASE[c], label=c); ax[1].plot(fys, [B[c]['ebit'][y]/1000 for y in fys], color=ch.CASE[c], label=c)
    ax[0].set_title('Dividends from the two mines, ¥B', fontsize=9.5); ax[1].set_title('Operating result after chances, ¥B', fontsize=9.5); ax[1].axhline(0, color='#999', lw=.8); ax[0].legend(fontsize=8); ax[0].set_ylim(bottom=0)
    for x in ax: x.tick_params(axis='x', rotation=45, labelsize=7)
    f.tight_layout(); plt.savefig(out/'engines.png'); plt.close()
    A = r['hist']['A']; ye = sorted(A['Operating income']); op = [A['Operating income'][e]/1000 for e in ye]; dv = [A["Interest and dividends received"][e]/1000 for e in ye]; f, a = plt.subplots(figsize=(7, 2.8)); xs = range(len(ye))
    a.bar([x-.19 for x in xs], dv, width=.36, color=g, label='Dividends and interest received'); a.bar([x+.19 for x in xs], op, width=.36, color=red, label='Operating profit'); a.set_xticks(list(xs)); a.set_xticklabels([f'FY{e[2:4]}' for e in ye]); a.axhline(0, color='#999', lw=.8); a.legend(fontsize=8, loc='upper center', ncol=2); a.grid(axis='x', visible=False)
    for x, (d, o) in enumerate(zip(dv, op)): a.text(x-.19, d+.25, f'{d:.1f}', ha='center', fontsize=8); a.text(x+.19, o+(.25 if o > 0 else -1.1), f'{o:.1f}', ha='center', fontsize=8)
    a.set_ylim(min(op)-2, max(dv)+5); a.set_title('The mines pay, the smelter spends (¥B, years to March)'); f.tight_layout(); plt.savefig(out/'history.png'); plt.close()
    # sales by line, redrawn: the shared chart puts its legend over the bars when sales fall
    f, a = plt.subplots(figsize=(7.6, 3)); ys = ye[-3:]; xs = [f'FY{e[2:4]} A' for e in ys]+[y+' E' for y in r['fyl'][:11]]; bot = [0]*len(xs)
    for (k, lab), c in zip(SEGS, ch.C):
        v = [A['Revenue: '+lab][e]/1000 for e in ys]+[B['Base']['rev_'+k][y]/1000 for y in r['fyl'][:11]]; a.bar(xs, v, bottom=bot, color=c, label=lab, width=.68, edgecolor='white', linewidth=.8); bot = [x+y for x, y in zip(bot, v)]
    for i, v in enumerate(bot): a.text(i, v+.25, f'{v:.1f}', ha='center', fontsize=7.5)
    a.legend(fontsize=8, loc='upper right'); a.grid(axis='x', visible=False); a.tick_params(axis='x', rotation=45, labelsize=7.5); a.set_ylim(0, max(bot)*1.12); a.set_title('Sales by line, base case (¥B)'); f.tight_layout(); plt.savefig(out/'revenue.png'); plt.close()

# ---------------------------------------------------------------- config
def config():
    extra_charts(); H, src = history(); q = H['Q']['2026-09-30']; date, price = market.close('5541'); O = I.OTH
    ren = {'share': 'share_r'}; scal = [(ren.get(k, k), lab, u, f, v, why, so) for k, (lab, u, f, v, why, so) in I.S.items()]
    c = lambda k, lab, u, f, v, why, so=J: scal.append((k, lab, u, f, v, why, so))
    c('tax_rate', 'Japanese tax rate', '%', '0.00%', .3136, 'Statutory rate', I.YUHO); c('nol_lim', 'Share of a year\'s profit that old losses can cover', '%', 'p', .5, 'Japanese limit for companies with capital above 100M yen; losses last ten years. PAMCO has capital of 13,922M. I let the relief run to FY41, which is generous: old losses expire before then', 'https://taxsummaries.pwc.com/japan/corporate/deductions'); c('nol0', 'Tax losses carried forward', '$m', 'm', 35230, '43,660 at March 2026, less the part whose tax value of 2,644 runs out within a year (8,430). Fully reserved in the accounts', I.YUHO)
    c('tg', 'Growth after FY47, mechanical DCF only', '%', 'p', .01, 'Not used in the value'); c('tm', 'Final operating margin, mechanical DCF only', '%', 'p', [.02, .03, .08], 'Not used in the value'); c('ronic', 'Return on new capital', '%', 'p', .10, 'Not used in the value')
    c('dep_cogs', 'Share of depreciation in cost of sales', '%', 'p', .95, 'Plant'); c('am_cogs', 'Share of amortization in cost of sales', '%', 'p', 0, 'Immaterial'); c('sbc_cogs', 'Share of stock pay in cost of sales', '%', 'p', 0, 'Immaterial'); c('sbc_rnd', 'Share of stock pay in research', '%', 'p', 0, 'Immaterial')
    c('min_cash', 'Lowest cash balance before new shares are sold', '$m', 'm', 1500, 'No case should reach it: the board sells stakes first'); c('other_claims', 'Minorities', '$m', 'm', -O['minor'], 'Balance sheet', I.H1); c('exit_metric', 'Exit metric', '#', 'i', 2, 'Replaced by the value of later cash flows')
    for k in ('exit_eb5', 'exit_s5', 'exit_eb10', 'exit_s10'): c(k, 'Exit multiple, not used', 'x', 'x', 0, 'Replaced by the value of later cash flows')
    c('div_ps', 'Dividends a year, average of the next five years', 'JPY', 'n0', DIVPS, 'Read from the forecast: dividends paid FY28 to FY32 over shares'); c('w_dcf', 'Weight: mechanical DCF', '%', 'p', 0, 'It misses the stakes'); c('w_exit', 'Weight: year-5 value', '%', 'p', 0, 'Used for returns only'); c('w_cust', 'Weight: sum of the parts', '%', 'p', 1, 'Four different things need four values')
    ser = []
    for k, (lab, u, f, be, ba, bu, why, so, seed) in I.Y.items(): ser.append((k, lab, u, f, {'Bear': be, 'Base': ba or be, 'Bull': bu or be}, why, so, seed))
    z = lambda k, lab, u, f, v, why, so=J: ser.append((k, lab, u, f, v if isinstance(v, list) else [v]*11, why, so))
    z('sbc_pct', 'Stock pay as share of sales', '%', 'p', 0, 'About 17 a year of restricted shares, inside head office cost', I.YUHO); z('amort_d', 'Amortization', '$m', 'm', 0, 'Intangibles are 9'); z('cash_yield', 'Interest and rent on cash', '%', '0.0%', .009, 'FY26: interest 73 and rent 109 on about 20,000. Left out of the value', I.YUHO); z('px_index', 'Share price path used if shares are issued', 'x', 'n2', 1.0, 'No shares are issued in any case')
    for k, lab, v, why in (('ar', 'Receivables', .32, '3,300 at September 2026 on 10,400 of sales'), ('inv', 'Inventory', .67, '6,952: about eight months of sales'), ('oca', 'Other current assets', .16, '1,721'), ('ap', 'Payables and accrued', .095, '999'), ('cl', 'Customer advances', 0, 'None'), ('ocl', 'Other current liabilities', .05, '513')): z(k+'_pct', lab+' as % of sales (set on the case sheets by type of sales)', '%', 'p', v, why, I.H1)
    z('dep_core_r', 'Depreciation, plant, and write-off when it shuts (set on the case sheets)', '$m', 'm', 330, 'Guidance 306 for FY27', I.DECK); z('dep_nod_r', 'Depreciation of the refit over five years (set on the case sheets)', '$m', 'm', 0, 'Matches the years over which the fee returns it')
    z('dividend', 'Dividends paid (set on the case sheets: share of equity, cut when cash is low)', '$m', 'm', 0, 'See the dividend constants')
    Z = '=0'; r_ = lambda k, lab, u='$m', f='m', ab=None: Row(k, lab, u, f, d=Z, ab=ab)
    rows = ['Links from the parts tab (after the odds of the two paths)', r_('rev_ni_d', 'Nickel sales', ab='seg_ni'), r_('rev_nod_d', 'Nodule fee and refit refund'), r_('rev_gas_d', 'Gas', ab='seg_gas'), r_('rev_oth_d', 'Power, calcium, other', ab='seg_oth'), r_('c_ore_d', 'Ore'), r_('c_othv_d', 'Power, coal, other variable cost'), r_('c_fix_d', 'Fixed plant cost'), r_('c_toll_d', 'Cost of nodule work'), r_('c_gas_d', 'Cost of gas, power, calcium'), r_('c_hq_d', 'Head office'), r_('c_close_d', 'Closing cost, less land'), r_('capex_core_d', 'Upkeep spending'), r_('capex_nod_d', 'Refit for nodules'),
            r_('eqp_d', 'Share of affiliates\' profit'), r_('dvr_d', 'Dividends received'), r_('gow_d', 'Profit of gas, power, calcium and other'), r_('wht_d', 'Tax on mine dividends'), r_('taxw_d', 'Japanese tax'), r_('sale_d', 'Stakes sold'), r_('nv_d', 'Value at year end of later cash flows and stakes'), r_('x_wS', 'Chance the smelter still makes nickel', '%', 'p'), r_('x_wN', 'Chance nodules are being processed', '%', 'p'), r_('x_px', 'Export ore price, US$ a wet tonne', 'US$', 'px'), r_('x_con', 'Left per tonne of nickel to pay fixed cost, JPY m', 'JPYm', 'n3'), r_('x_sm', 'Cash result of running the smelter, if it runs'), r_('x_div', 'Dividends from the mines'), r_('x_share', 'Profit share of the mines'),
            'Results of the parts tab (first column only)', *[r_('v_'+k, VL[k]) for k in VR], *[r_('m_'+k, 'JPY m: '+VL[k]) for k in VR], *[r_('f_'+k, KL[k]) for k in KF], r_('f_psale', 'Value of the company, JPY m'), r_('f_lo', 'Low end of the range'), r_('f_hi', 'High end of the range'), r_('f_topd', 'For information: top of the start range if dividends counted')]
    if WI: rows += ['What-ifs: this case, weighted, fair value, top of the start range (pasted by whatif.py)', *[r_(a+x['key'], b+x['label']) for x in WI for a, b in (('t_', ''), ('tw_', 'Weighted: '), ('tf_', 'Fair value: '), ('ts_', 'Start up to: '))]]
    costs = [('ore', 'Ore', 'cogs', None, None, 'c_ore_d'), ('othv', 'Power, coal and other variable cost', 'cogs', None, None, 'c_othv_d'), ('fixp', 'Fixed plant cost', 'cogs', None, None, 'c_fix_d'), ('toll', 'Nodule work', 'cogs', None, None, 'c_toll_d'), ('gas', 'Gas, power, calcium', 'cogs', None, None, 'c_gas_d'), ('hq', 'Head office', 'sga', None, None, 'c_hq_d'), ('close', 'Closing cost', 'other', None, None, 'c_close_d')]
    g = lambda k, lab, u, v, f, why, so: (k, lab, u, v, f, why, so)
    glob = [g('open_ppe_core', 'Opening plant and land', '$m', q['ppe'], 'm', 'Balance sheet 30 September 2026', I.H1), g('open_ppe_nod', 'Opening refit', '$m', 0, 'm', 'Not started', J), g('st_rt', 'Stake in Rio Tuba', '%', .36, '0.0%', 'Nickel Asia holds 60%, Sojitz the rest', I.YUHO), g('st_tg', 'Stake in Taganito', '%', .335, '0.0%', 'Nickel Asia holds 65%, Sojitz 1.5%', I.YUHO), g('rt_res', 'Rio Tuba high-grade reserves, M wet tonnes, December 2025', 'Mt', 37.0, 'm', '1.48% nickel', I.NAC), g('tg_res', 'Taganito high-grade reserves', 'Mt', 76.3, 'm', '1.44% nickel', I.NAC), g('tg_lim', 'Taganito low-grade reserves', 'Mt', 47.2, 'm', '1.02% nickel', I.NAC), g('inv0', 'Stock at book', '$m', O['inv'], 'm', '30 September 2026', I.H1), g('land0', 'Hachinohe land at book', '$m', O['land'], 'm', 'March 2026', I.YUHO)]
    PE = lambda nm, tk, ev, evs, gm, eb, why: (nm+' ('+why+')', tk, ev, round(ev/evs, 1), round(ev/evs*gm, 1), eb, None, 'StockAnalysis, 24 Dec 2026, own currency, billions')
    peers = [PE('Sumitomo Metal Mining', '5713', 2420, 1.20, .1576, 294.08, 'Japan nickel and copper, buys the same ore'), PE('Dowa Holdings', '5714', 540.91, .59, .1337, 96.72, 'Japan smelter that earns fees for treating feed'), PE('Mitsui Kinzoku', '5706', 787.66, .95, .2696, 177.27, 'Japan zinc and copper smelter'), PE('Nippon Yakin', '5480', 147.51, .92, .1822, 21.38, 'makes its own ferronickel for stainless'), PE('Aurubis', 'NDA', 5.47, .22, .1062, 1.70, 'largest fee-based smelter in Europe'), PE('Boliden', 'BOL', 145.32, 1.30, .1941, 28.75, 'mines and smelters'), PE('Eramet', 'ERA', 3.98, 1.32, .6464, .191, 'owns a loss-making ferronickel smelter'), PE('Vale Indonesia', 'INCO', 36710, 1.74, .2191, 5730, 'matte from its own ore'), PE('Trimegah Bangun', 'NCKL', 54030, 1.58, .2656, 9710, 'ore and ferronickel, Indonesia'), PE('Nickel Asia', 'NIKL', 49.68, 1.34, .5084, 19.10, 'controls the two mines')]
    return dict(ticker='5541', name='Pacific Metals', cur='JPY', gaap='Japanese GAAP', ppy=2, stub=1, last_actual='2026-09-30', price=price, price_date=date, price_src='Tokyo close, 24 Dec 2026, StockAnalysis daily history, shared/data/raw/px_5541.json', fy_label=lambda d: f'FY{d:%y}', segments=SEGS, hist=H, sources=src, ppe_classes=[('core', 'Plant and land', 'straight'), ('nod', 'Refit for nodules', 'straight')], debt=[], globals=glob, scalars=scal, series=ser,
        qinputs=[(f'ph_{k}', f'Share of annual revenue: {n}', '%', 'p', [1, .5, .5, .5, .5], 'Even halves', J) for k, n in SEGS], driver_rows=rows, costs=costs,
        shares=dict(basic=[('Shares issued 19,577,071 less treasury 2,181,720, 30 September 2026', I.PRICE_SH, '2026-09-30', I.H1)], options=[], converts=[], notes=['No options, warrants or convertibles. Restricted shares of 7,795 a year come out of treasury stock (0.04%).']),
        case_story=STORY, val_note='The case value is the sum of the parts (weight 100%). The DCF lines and the Sensitivity tab see only the smelter side, so they show no value. Use PartsValue.', verdict=VERDICT, custom_note='From the parts tabs', custom_value=custom,
        zone_alt=(['Rate 12%, discount 35%', 'My inputs: 10%, 25%', 'Rate 8%, discount 15%'], lambda m: ('PartsValue!$E$14', 'PartsValue!$E$15'), 'The company has an operating loss, so a multiple says nothing. The range comes from the discount rate (2 points either way) and the cut for minority stakes (10 points either way).'),
        extra_tabs={'PartsValue': hook, **{f'Parts_{n}': parts(i) for i, n in enumerate(CASES)}, 'MineCheck': mine_check, 'ClosureCost': closure, 'SmelterCheck': smelter_check, 'HistQ': histq}, inputs_note='Years end in March. FY27 columns cover only October 2026 to March 2027.', comps_note='Enterprise value and trailing results as published by StockAnalysis, each in its own currency, billions. Revenue is worked out from EV / sales. Eramet\'s EBITDA is near zero this year, so its multiple means little.',
        reverse=dict(m0=0, m0_why='Set to zero: the true figure is negative and breaks this method. It flatters the price', s2c=1, s2c_why='Placeholder', margins=[.03, .05, .08, .10, .15], verdict=['This tab suits a company valued on its sales. Here the price rests on cash and stakes, so read "Reading the price" on PartsValue instead.', 'For the record: the enterprise value here takes off only cash, not the stakes. Reaching it from the smelter alone would need sales to grow for ten years at the rates above with a margin the smelter earned in only one of the last five years.']),
        peers=peers, comp_gp=None, comp_ebitda=None, comp_src='Gross profit and EBITDA are negative',
        guidance=[('Sales', 'FY27', 11188, 11188, None, '{rev@fy0}', 'm', 'I use nickel at US$15,500 for the second half. The company used 16,601. The average since October is 15,541 and spot is 14,880', I.DECK), ('Operating profit', 'FY27', -6035, -6035, None, '{ebit@fy0}', 'm', 'Same reason, and I assume no reversal of stock write-downs', I.DECK), ('Pretax against ordinary profit', 'FY27', 1831, 1831, None, '{pbt@fy0}', 'm', 'Nickel Asia has already published the July to September quarter. PAMCO\'s share was about 2,900, as much as the company seems to expect for the whole half', I.DECK+' ; '+I.NACQ), ('Net profit', 'FY27', 1321, 1321, None, '{ni@fy0}', 'm', 'As above. Mine includes minorities', I.DECK), ('Plan: operating profit', 'FY28', 0, 0, None, '{ebit@fy1}', 'm', 'The company now calls break-even in FY28 harder to reach, because matte starts half a year late', I.PLAN+' ; '+I.QA), ('Plan: sales', 'FY32', 27400, 27400, None, '{rev@fy5}', 'm', 'The plan has nodule work at full scale. I give that low odds', I.PLAN), ('Plan: operating profit', 'FY32', 3200, 3200, None, '{ebit@fy5}', 'm', 'As above. In my base case the plant is most likely shut', I.PLAN)],
        unit_econ=[('Left per tonne of nickel to pay fixed cost, JPY m', 'n3', '{x_con}'), ('Export ore price, US$ a wet tonne', 'px', '{x_px}'), ('Chance the smelter still makes nickel', 'p', '{x_wS}'), ('Chance nodules are being processed', 'p', '{x_wN}')],
        hist_kpis=[('k_eq', 'Share of affiliates\' profit', 'm'), ('k_div', 'Interest and dividends received', 'm'), ('k_core', 'Cash flow before dividends received and tax', 'm'), ('k_paid', 'Dividends paid', 'm')],
        summary_notes=['Forecasts average the two paths by their odds. No real year will look like them. Parts tabs show each path.'], frontier=FRONT)
DIVPS = [99, 126, 157]
VERDICT = 'WATCH'
STORY = {'Bear': 'Nickel slips to US$13,800 and ore falls back to its old link to nickel. Matte saves little. Losses eat more than half of the cash in three years and the plant shuts in FY30, at a high cost. Other stakes are sold to pay for it. The mines still pay, but little.',
    'Base': 'Nickel recovers to US$17,000 and half of the extra ore price fades. Matte starts late in FY28 and saves about a tenth of cost, which is not enough. After a review the plant shuts in FY31, unless nodule work comes, at one chance in ten.',
    'Bull': 'Nickel climbs to US$20,300 and ore stays dear. Matte works as planned and the smelter breaks even in FY30. The US permit comes and nodule work has almost even odds from FY31, with the state or TMC paying half of the refit.'}
FRONT = dict(title='Hachinohe becomes the place where seabed metal is made', years=10.27, years_why='To March 2037, ten years after the last full year in this model starts',
    story='The first line works and the rules hold. TMC, the Japanese state and one more group send ore. All three furnaces run on nodules by FY35. PAMCO stays a paid processor, but the only one outside China and Indonesia at this size.',
    rev=94800, rev_why='Three lines of 1.3M wet tonnes at US$150 and 162 yen. TMC alone expects to collect 3.0M a year by its third year. The 80,000 kVA furnace is planned at 1.3M; the other two are 70,000 and 60,000, so this is the top of what the site could do ('+I.TMC+')',
    margin=.13, margin_why='15% on cost, the placeholder in the 2023 study, is 13% of sales. No better: the customer has other routes', mult=10, mult_why='About 15 times profit after tax, for a long fee contract. Japanese smelters trade at 4 to 11 times EBITDA today',
    net_cash=134000, net_cash_why='From the bull case in March 2037: cash 76,000, the stakes and later cash flows 51,000, and 34,000 of dividends paid out on the way. Less 27,000 for the owner\'s part of two more lines and work already counted in the bull case', shares=17.4, shares_why='No new shares: customers fund the lines through the fee',
    my_odds=.02, my_odds_why='Judgment. One line working has about 13% in this model. Then all three lines filled, by more than one customer: one in six. That is 2%. The bull case counts one line only, so nothing is counted twice',
    notes=['Even here the profit is a fee. If PAMCO owned part of the metal the prize would be larger, and so would the risk. Nothing in the filings points to that.'])
