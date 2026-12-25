"""NioCorp Developments (NB) model configuration. US$ millions, fiscal years to 30 June. A case is a market; how the building goes is drawn inside each case.
Flow: inputs.py -> Inputs tab -> scenario sheets -> Mine_<case> (six mines, year by year to 2075: loan on time or two years late, each built as planned, average or bad)
      -> Tree_<case> (cash by quarter, the closing day, what a refusal leaves, twelve outcomes with odds) -> back into the scenario sheets as chance-weighted statements,
      and into Valuation as the company-specific value (weight 100%). calc.py does the same sum in plain Python; independent_check.py compares the two.
Sources: data/research.md, data/spot_check.md, data/processed/facts.csv and accounts.csv."""
import csv, json, sys
from collections import defaultdict
from pathlib import Path
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.resolve().parents[1]/'shared/scripts'))
from modelkit import Row, CASES, L
import importlib.util, market
def _load(n):
    s = importlib.util.spec_from_file_location('nb_'+n, HERE/f'{n}.py'); x = importlib.util.module_from_spec(s); s.loader.exec_module(x); return x
I = _load('inputs'); P = HERE/'data/processed'
SEC = 'https://www.sec.gov/Archives/edgar/data/1512228/'; TENQ, TENK = SEC+'000119312526449936/nb-20260930.htm', SEC+'000119312526402806/nb-20260630.htm'
TR = 'https://niocorp.com/wp-content/uploads/NioCorp-NI-43-101-Technical-Report-Feasibility-Study-Elk-Creek-Project_FINAL.pdf'
PPTA = 'https://perpetuaresources.com/export-import-bank-of-the-united-states-approves-2-9-billion-loan-for-developmen/'
EXL = 'https://exim.gov/node/5259'; MC = 'https://enthalpy.com.au/wp-content/uploads/2021/08/The-Use-and-Abuse-of-Feasibility-Studies-%E2%80%93-Has-Anything-Changed.pdf'
BD = 'https://onemine.org/documents/bias-and-error-in-mine-project-capital-cost-estimation'; MERL = 'https://www.merlintrader.com/niocorp-developments-nb-stock-hub/'
TRX = SEC+'000153949726002703/n2574_x324-8k.htm'; UGS = 'https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-scandium.pdf'; UNB = 'https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-niobium.pdf'; JU = 'Judgment'; SC_ = 'data/spot_check.md'
SEGS = [('nb', 'Niobium'), ('sc', 'Scandium'), ('ti', 'Titanium tetrachloride'), ('re', 'Magnet rare earths')]
RER = json.loads((P/'reruns.json').read_text()) if (P/'reruns.json').exists() else {}
XK = json.loads((P/'xkeys.json').read_text()) if (P/'xkeys.json').exists() else ['cash27']

# ---------------------------------------------------------------- history
def raw():
    D = defaultdict(dict)
    for r in csv.DictReader(open(P/'accounts.csv')):
        if r['value'] != '': D[r['period']][r['line']] = float(r['value'])/(1 if 'eps' in r['line'] else 1e6)
    return D
def flows(d):
    g = lambda k: d.get(k, 0.0); opex, ex = g('operating_expenses'), g('exploration_expense'); ni = g('net_income_incl_nci'); tax = g('income_tax'); fin = ni+tax+opex
    cfo, cfi, cff = g('operating_cash_flow'), g('investing_cash_flow'), g('financing_cash_flow'); eq = min(g('proceeds_common_stock'), cff) if cff > 0 else 0.0
    return dict(seg_nb=0.0, seg_sc=0.0, seg_ti=0.0, seg_re=0.0, rev=0.0, cogs=0.0, rnd=ex, sga=opex-ex, other_opex=0.0, int_exp=max(0, -fin), int_inc=max(0, fin), tax=tax, da=0.0, sbc=g('share_based_comp') if g('share_based_comp') < 900 else 0.0, shares_wtd=g('weighted_shares_basic'), ni_rep=ni,
        cfo=cfo, capex=-cfi, acq=0.0, cfi_oth=0.0, equity_iss=eq, cff_oth=cff-eq, dcash_rep=g('cash_change_total'), fx=g('cash_change_total')-cfo-cfi-cff, k_opex=opex, k_used=-(cfo+cfi))
def balance(d):
    g = lambda k: d.get(k, 0.0); cash = g('cash')+g('restricted_cash'); ppe, it, gw = g('ppe_net'), g('intangibles_net'), g('goodwill'); oca = max(0, g('current_assets')-g('cash')) if 'restricted_cash' not in d or g('restricted_cash') < .01 else g('prepaid_other_current') or g('current_assets')-g('cash')-g('restricted_cash')
    a = g('total_assets'); l = g('total_liabilities'); ap = g('payables_accrued'); cl = g('current_liabilities')
    return dict(cash=cash, ar=0.0, inv=0.0, oca=oca, ppe=ppe, intang=it, goodwill=gw, onca=a-cash-oca-ppe-it-gw, ap=ap, cl=0.0, ocl=cl-ap, debt=0.0, oncl=l-cl, equity=a-l, assets_rep=a, k_ps=cash/g('shares_outstanding') if g('shares_outstanding') else 0.0)
Q9 = [('2024-09-30', 'FY2025Q1'), ('2024-12-31', 'FY2025Q2'), ('2025-03-31', 'FY2025Q3'), ('2025-06-30', 'FY2025Q4'), ('2025-09-30', 'FY2026Q1'), ('2025-12-31', 'FY2026Q2'), ('2026-03-31', 'FY2026Q3'), ('2026-06-30', 'FY2026Q4'), ('2026-09-30', 'FY2027Q1')]
def history():
    D = raw(); H = {'A': {}, 'Q': {}}
    for y in range(2022, 2027): H['A'][f'{y}-06-30'] = {**flows(D[f'FY{y}']), **balance(D[f'{y}-06-30'])}
    for e, q in Q9: H['Q'][e] = {**flows(D[q]), **balance(D[e])}
    S = [(r['line'], r['statement'], r['period'], float(r['value']) if r['value'] else None, r['note'], r['status'], r['source_url'], '2026-12-25') for r in csv.DictReader(open(P/'accounts.csv'))]
    F = [k for k in csv.DictReader(open(P/'facts.csv'))]; ks = list(F[0])
    for r in F: S.append((r.get('description') or r[ks[0]], '', r.get('period_or_asof') or r.get('period') or '', f"{r.get('value')} {r.get('unit', '')}", 'facts.csv row '+r[ks[0]], r.get('type') or r.get('status') or '', r.get('source_url') or '', '2026-12-25'))
    return H, S
def hist8(m, ws):
    H = history()[0]; m.title('Hist8', 'Last nine quarters and five years: does the history tie?', 'US$ m. There are no sales in any period. Quarters from accounts.csv, which comes from the US filings.')
    per = [('Q', e) for e in sorted(H['Q'])]+[('A', e) for e in sorted(H['A'])]; m.head(ws, 4, ['Line']+[('Year to ' if a == 'A' else 'Quarter to ')+e for a, e in per])
    rows = [('Operating costs', lambda o: -(o['rnd']+o['sga'])), ('Interest and changes in the value of warrants and earnout shares (what is left over)', lambda o: o['int_inc']-o['int_exp']), ('Tax', lambda o: -o['tax']), ('Net result incl. minority, reported', lambda o: o['ni_rep']), ('Difference', '=SUM({0}5:{0}7)-{0}8'),
        ('Operating cash flow', lambda o: o['cfo']), ('Investing cash flow', lambda o: -o['capex']), ('Financing cash flow', lambda o: o['equity_iss']+o['cff_oth']), ('Change in cash, reported', lambda o: o['dcash_rep']), ('Difference (exchange rates and rounding)', '=SUM({0}10:{0}12)-{0}13'),
        ('Total assets, reported', lambda o: o['assets_rep']), ('Sum of asset lines', lambda o: sum(o[k] for k in ('cash', 'oca', 'ppe', 'intang', 'goodwill', 'onca'))), ('Sum of liability and equity lines', lambda o: sum(o[k] for k in ('ap', 'ocl', 'oncl', 'equity'))), ('Difference, assets', '={0}16-{0}15'), ('Difference, liabilities', '={0}17-{0}15')]
    for i, (lab, f) in enumerate(rows):
        r = 5+i; m.put(ws, r, 1, lab, bold=isinstance(f, str))
        for j, (a, e) in enumerate(per):
            c = L(2+j); m.put(ws, r, 2+j, f.format(c) if isinstance(f, str) else round(f(H[a][e]), 3), 'px' if isinstance(f, str) else 'm', None if isinstance(f, str) else '0000FF', bold=isinstance(f, str))
            if 'Difference' in lab: m.checks.append((f'Hist8 {a} {e}: {lab}', f'=ABS(Hist8!{c}{r})<{0.35 if "exchange" in lab else 0.01}'))
    r = 25; m.put(ws, r, 1, 'Notes', bold=True)
    for t in ('The accounts split interest and value changes only in some quarters. So the line "what is left over" is a balancing figure. It holds interest earned, interest paid on old notes, and paper gains or losses on warrants and earnout shares.',
              'The filings give exploration cost for only some quarters. Where it is missing the whole cost sits in overhead.', 'FY2022 to FY2024 carried small convertible notes. They sit in other liabilities because the data file has no separate line. There is no debt today.', 'Equity includes the minority unit in Nebraska, which swaps one for one into NioCorp shares.', 'In the September quarter of 2026 the company shows a profit. All of it is paper gains, because its shares fell.'): r += 1; m.put(ws, r, 1, t)
    ws.column_dimensions['A'].width = 62
    for j in range(len(per)): ws.column_dimensions[L(2+j)].width = 13

# ---------------------------------------------------------------- one mine, year by year
NY = 49; C0 = 4; yc = lambda y: L(C0+y); LC = yc(NY-1); Hd = dict(fy=4, end=5, mid=6, ix=7, no=8, mac=9)
def timeline(m, ws, infl):
    m.head(ws, 4, ['Fiscal year to June', 'Unit', 'Constant']+[f'FY{(2027+y) % 100:02d}' for y in range(NY)])
    for lab, r in (('Years from today to year end', 5), ('Years from today to mid-year (FY27: middle of what is left)', 6), ('Price and cost level', 7), ('Column number', 8), ('Tax write-off by year of use (7-year US table)', 9)): m.put(ws, r, 1, lab)
    for y in range(NY):
        c = yc(y); m.put(ws, 5, C0+y, f"=(DATE({2027+y},6,30)-{m.G['valdate']})/365", 'n2'); m.put(ws, 6, C0+y, f'={c}5/2' if y == 0 else f'={c}5-0.5', 'n2'); m.put(ws, 7, C0+y, f'=(1+{infl})^{c}8', '0.000'); m.put(ws, 8, C0+y, y, 'i')
        if y < 8: m.put(ws, 9, C0+y, [.1429, .2449, .1749, .1249, .0893, .0892, .0893, .0446][y], '0.0%', '0000FF')
    ws.column_dimensions['A'].width = 62; ws.column_dimensions['C'].width = 13; ws.freeze_panes = 'D5'
def block(m, ws, nm, r0, S, bld, prd, c, cash0, credit, tcl, title, study=False, plan=None, N1='1', dyf=None):
    """Writes one mine from row r0. S(key) = reference to an input. bld/prd(k) = share of budget / output k years after closing. Returns the row map and scalars."""
    R, K = {}, {}; r = r0; m.sec(ws, r, title, 12); wn = ws.title
    def sc(k, lab, f, fmt='m', note=''):
        nonlocal r; r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 3, f, fmt); m.put(ws, r, 5, note, italic=True); K[k] = f'$C${r}'
    names = ['k', 'bld', 'pl', 'prd0', 'q', 'nb', 'sc', 'ti', 're', 'rev', 'op', 'roy', 'eb', 'sus', 'ovh', 'wcb', 'wc', 'cap', 'copen', 'ii', 'dep', 'inta', 'tb', 'dpl', 'use', 'nol', 'cru', 'crd', 'tax', 'need', 'own', 'draw', 'rs', 'fee', 'idc', 'av', 'intp', 'miss', 'sht', 'pre', 'want', 'rep', 'arr', 'debt', 'keep', 'dist', 'cash', 'live', 'V', 'N', 'cum', 'px', 'capt', 'bdep', 'nbv', 'fc0']
    n_sc = 15; base = r0+n_sc+1; R = {k: base+i for i, k in enumerate(names)}; H = lambda k: f'${yc(0)}${R[k]}:${LC}${R[k]}'; HH = lambda k: f'${yc(0)}${Hd[k]}:${LC}${Hd[k]}'
    sc('c', 'Column of the closing year', c, 'i'); sc('cash0', 'Cash in the bank at closing', cash0); sc('credit', 'Already spent on site, counts towards the budget', credit); sc('tcl', 'Years from today to closing', tcl, 'n2')
    sc('first', 'Column of first output', f'=COUNTIF({H("prd0")},0)', 'i'); sc('lastp', 'Column of last output', f"=MIN({NY-1},{K['first']}+{S('life')}-1)", 'i'); sc('g', 'Last year in which interest is added to the loan (column)', f"={K['c']}+{S('grace')}", 'i')
    sc('L0', 'Loan for building', f"={S('loan')}*{S('capex')}"); sc('R1', 'First share sale, at closing', '=0' if study else f"=MAX(0,SUMPRODUCT({H('pl')},{HH('ix')})*{S('capex')}-{K['credit']}+SUMPRODUCT(--({H('pl')}>0),{H('ovh')})+{S('buf')}*{S('capex')}+{S('minb')}-{K['L0']}-{K['cash0']})", 'm', 'Study budget, head office, 10% reserve and minimum cash, less the loan and the cash')
    sc('tot', 'Building cost, all years', f"=SUM({H('cap')})"); sc('due', 'Yearly loan payment', f"=INDEX({H('debt')},1,{K['g']}+1)/{S('nrep')}")
    if not study:
        for j, (a, d) in enumerate((('', '0'), ('hi', '0.02'), ('lo', '-0.02'))):
            w = f"({S('wacc')}+{d})"; dsc = f"(({HH('mid')}>{K['tcl']})/(1+{w})^({HH('mid')}-{K['tcl']}))"
            sc('W'+a, 'Worth of all dividends at closing, less later share sales'+('' if not a else f', rate {d}'), f"=SUMPRODUCT({H('dist')},{dsc})-SUMPRODUCT({H('rs')},{dsc})/(1-{S('disc')})")
    assert r < base, (r, base)
    lab = dict(k='Years since closing', bld='Share of the budget spent', pl='The same, as planned: sizes the first share sale', prd0='Output against plan', q='Output while ore lasts', nb='Niobium sales', sc='Scandium sales', ti='Titanium tetrachloride sales', re='Rare earth sales', rev='Total sales', op='Running costs', roy='Royalty', eb='Profit before interest, tax and wear', sus='Upkeep spending and closure', ovh='Head office',
        wcb='Money tied up in stock and unpaid bills', wc='Increase in it', cap='Building cost', copen='Cash at the start', ii='Interest earned', dep='Tax write-offs', inta='Interest due after building', tb='Taxable result before depletion', dpl='Depletion allowance', use='Tax losses used', nol='Tax losses left', cru='Nebraska credit used', crd='Nebraska credit left', tax='Tax', need='Building: money needed', own='From own cash', draw='From the loan', rs='Later share sales', fee='Loan fee, added to the loan', idc='Interest while building, added to the loan',
        av='After start: cash before loan payments', intp='Interest paid', miss='Interest missed, added to the loan', sht='Shortfall, added to the loan', pre='Loan before payment', want='Payment due, with arrears', rep='Loan repaid', arr='Arrears', debt='Loan at year end', keep='Cash kept back', dist='Paid to shareholders', cash='Cash at year end', live='Plant still belongs to shareholders (1 = yes)', V='Worth of what follows, year end', N='Shares (m)', cum='Dividends a share received so far', px='Worth of a share incl. dividends received', capt='Spent on the plant so far (books)', bdep='Wear in the books', nbv='Plant value in the books', fc0='Cash of the mine before the loan')
    fm = dict(k='i', bld='p', pl='p', prd0='p', q='p', N='m', cum='px', px='px', live='i')
    for k in names: m.put(ws, R[k], 1, lab[k], bold=k in ('rev', 'eb', 'dist', 'debt', 'px')); m.put(ws, R[k], 2, '%' if fm.get(k) == 'p' else '$' if k in ('px', 'cum') else '$m')
    for y in range(NY):
        c = yc(y); p = yc(y-1) if y else None; X = lambda k: f'{c}{R[k]}'; Y = lambda k: f'{p}{R[k]}' if p else '0'; ix = f'{c}$7'; kk = X('k'); bf = f"AND({kk}>=0,{c}$8<={K['g']})"; of = f"{c}$8>{K['g']}"; aft = f"{kk}>=0"; pt = f"IF({kk}=0,{S('part')},1)"; opn = f"{X('q')}>0"
        F = dict(k=f"={c}$8-{K['c']}", bld=f"=IF({kk}<0,0,{bld(kk)})", pl=f"=IF({kk}<0,0,{(plan or bld)(kk)})", prd0=f"=IF({kk}<0,0,{prd(kk)})", q=f"=IF({c}$8<={K['lastp']},{X('prd0')},0)",
            nb=f"={X('q')}*{S('q_nb')}*{S('p_nb')}*{ix}/1000*(1-{S('com_nb')})", sc=f"={X('q')}*{S('q_sc')}*{S('sc1') if 2027+y < 2036 else S('sc2')}*{S('p_sc')}*{ix}/1000*(1-{S('com')})", ti=f"={X('q')}*{S('q_ti')}*{S('s_ti')}*{S('p_ti')}*{ix}/1000*(1-{S('com')})",
            re=f"={X('q')}*({S('q_nd')}*{S('p_nd')}+{S('q_dy')}*{dyf('dy', c) if dyf else S('p_dy')}+{S('q_tb')}*{dyf('tb', c) if dyf else S('p_tb')})*{ix}/1000*(1-{S('com')})", rev=f"=SUM({c}{R['nb']}:{c}{R['re']})", op=f"=IF({opn},{S('ore')}*{S('unit')}*(1+{S('opx')})*{ix}*({S('fix')}+(1-{S('fix')})*{X('q')}),0)", roy=f"={S('roy')}*MAX(0,{X('rev')}-{X('op')})", eb=f"={X('rev')}-{X('op')}-{X('roy')}",
            sus=f"={S('sus')}/40*{ix}*{X('q')}+IF({c}$8={K['lastp']},{S('clo')}*{ix},0)", ovh=f"=IF(AND({aft},{c}$8<={K['lastp']}),{S('ovh')}*{ix}*{pt},0)", wcb=f"={S('wc')}*{X('rev')}", wc=f"={X('wcb')}-{Y('wcb')}", cap=f"={X('bld')}*({S('capex')}*(1+{S('over')})*{ix}-{K['credit']})",
            copen=f"=IF({kk}=0,{K['cash0']}+{K['R1']},IF({kk}>0,{Y('cash')},0))", ii=f"={S('cy')}*{X('copen')}*{pt}", dep=f"=IF({opn},IF({c}$8-{K['first']}<8,INDEX(${yc(0)}$9:${yc(7)}$9,1,{c}$8-{K['first']}+1)*{K['tot']},0)+{X('sus')},0)", inta=f"=IF({of},{S('rate')}*{Y('debt')},0)",
            tb=f"=IF({aft},{X('eb')}+{X('ii')}-{X('ovh')}-{X('dep')}-{X('inta')},0)", dpl=f"=MIN(0.5*MAX(0,{X('tb')}),0.22*({X('nb')}+{X('ti')})+0.14*({X('sc')}+{X('re')}))", use=f"=MIN({Y('nol') if y else S('nol')},MAX(0,{X('tb')}-{X('dpl')}))", nol=f"={Y('nol') if y else S('nol')}+MAX(0,-({X('tb')}-{X('dpl')}))-{X('use')}",
            cru=f"=MIN({Y('crd') if y else S('itc')},{S('t_st')}*(MAX(0,{X('tb')}-{X('dpl')})-{X('use')}))", crd=f"={Y('crd') if y else S('itc')}-{X('cru')}", tax=f"=({S('t_fed')}+{S('t_st')})*(MAX(0,{X('tb')}-{X('dpl')})-{X('use')})-{X('cru')}",
            need=f"=IF({bf},{X('cap')}-({X('eb')}-{X('ovh')}-{X('sus')}-{X('wc')}+{X('ii')}),0)", own=f"=IF({bf},MIN(MAX(0,{X('need')}),MAX(0,{X('copen')}-{S('minb')})),0)", draw=f"=IF({bf},MIN(MAX(0,{X('need')}-{X('own')}),{K['L0']}"+(f"-SUM(${yc(0)}{R['draw']}:{p}{R['draw']})" if y else '')+'),0)', rs=f"=IF({bf},MAX(0,{X('need')}-{X('own')}-{X('draw')}),0)", fee=f"={S('fee')}*{X('draw')}", idc=f"=IF({bf},{S('rate')}*({Y('debt')}+{X('draw')}/2),0)",
            av=f"=IF({of},{X('copen')}+{X('ii')}+{X('eb')}-{X('ovh')}-{X('sus')}-{X('wc')}-{X('tax')},0)", intp=f"=MIN({X('inta')},MAX(0,{X('av')}))", miss=f"={X('inta')}-{X('intp')}", sht=f"=MAX(0,-({X('av')}-{X('intp')}))", pre=f"=IF({of},{Y('debt')}+{X('miss')}+{X('sht')},0)", want=f"=IF({X('pre')}>0.000001,MIN({X('pre')},{K['due']}+{Y('arr')}),0)",
            rep=f"=MIN({X('want')},MAX(0,{X('av')}-{X('intp')}))", arr=f"=IF({X('pre')}-{X('rep')}>0.000001,{X('want')}-{X('rep')},0)", debt=f"=IF({bf},{Y('debt')}+{X('draw')}+{X('fee')}+{X('idc')},{X('pre')}-{X('rep')})", keep=f"=IF({c}$8<{K['lastp']},{S('minb')}+0.5*MIN({X('debt')},{K['due']})*(1+{S('rate')}),0)",
            dist=f"=IF(AND({of},{X('arr')}<0.000001),MAX(0,MAX(0,{X('av')}-{X('intp')})-{X('rep')}-{X('keep')}),0)", fc0=f"={X('eb')}-{X('ovh')}-{X('sus')}-{X('wc')}-{X('tax')}-{X('cap')}-IF({kk}=0,{K['credit']},0)", cash=f"=IF({bf},{X('copen')}-{X('need')}+{X('draw')}+{X('rs')}-{X('tax')},IF({of},MAX(0,{X('av')}-{X('intp')})-{X('rep')}-{X('dist')},0))")
        if not study:
            n = yc(y+1) if y < NY-1 else None
            F.update(live=f"=IF(AND({K['W']}<=0,{kk}>0,OR({X('rs')}>0.000000001,{X('miss')}>0.000000001)),0,{Y('live') if y else 1})",
                V=(f"=IF({aft},{n}{R['V']}/(1+{S('wacc')})^({n}$5-{c}$5)+({n}{R['dist']}-{n}{R['rs']}/(1-{S('disc')}))/(1+{S('wacc')})^({n}$6-{c}$5),0)" if n else '=0'), N=f"=IF({kk}<0,0,IF({kk}=0,{N1},{Y('N')})*(1+IF(AND({X('rs')}>0,{K['W']}>0,{X('V')}>0),{X('rs')}/(1-{S('disc')})/MAX(0.000000001,{X('V')}),0)))",
                cum=f"=IF({kk}<0,0,{Y('cum')}+{X('dist')}/MAX(1,{X('N')}))", px=f"=IF(AND({kk}>=0,{K['W']}>0),MAX(0,{X('V')})/MAX(1,{X('N')})+{X('cum')},0)",
                capt=f"={Y('capt')}+IF({kk}=0,{K['credit']},0)+{X('cap')}+{X('fee')}+{X('idc')}", bdep=f"=IF({X('live')}=0,{Y('nbv')},IF({opn},{X('sus')}+MIN({Y('nbv')}+{X('capt')}-{Y('capt')},{X('capt')}/25),0))", nbv=f"=IF({X('live')}=0,0,{Y('nbv')}+{X('capt')}-{Y('capt')}+{X('sus')}-{X('bdep')})")
        for k in names:
            if k in F: m.put(ws, R[k], C0+y, F[k], fm.get(k, 'm'), bold=k in ('rev', 'eb', 'dist', 'debt', 'px'))
    return R, {k: f'{wn}!{v}' for k, v in K.items()}, base+len(names)
BLK = ['A0', 'A1', 'A2', 'B0', 'B1', 'B2']; RESN = ('as planned', 'average', 'bad')
def mine_tab(i):
    n = CASES[i]
    def f(m, ws):
        m.title(f'Mine_{n}', f'{n}: the mine, year by year to 2075, after the loan', 'US$ m, money of the day. Six blocks: loan approved by the end of 2027 or two years later, each built as planned, average or bad. No growth after the ore runs out.'); S0 = lambda k: f'{n}!$D${m.sr[k]}'
        ws = m.sheets[f'Mine_{n}'] if f'Mine_{n}' in m.sheets else ws; timeline(m, ws, S0('infl')); a, z = L(m.col['fy', 0]), L(m.col['fy', 10]); t = f'Tree_{n}'; m.MB = getattr(m, 'MB', {}); m.MB[n] = {}
        for r, k, lab in ((10, 'dy', 'Dysprosium price, $ a kilogram, before price rises'), (11, 'tb', 'Terbium price, $ a kilogram, before price rises')):
            m.put(ws, r, 1, lab)
            for y in range(NY): m.put(ws, r, C0+y, f"={S0(k+'0')}+({S0('p_'+k)}-{S0(k+'0')})*MIN(1,{yc(y)}$8/{S0('fade')})", 'n0')
        ar = lambda key: (lambda kk: f"INDEX({n}!${a}${m.pos[key]}:${z}${m.pos[key]},1,MIN({kk},10)+1)"); q = lambda j: L(TQ0+j); r0 = 13
        for b in BLK:
            j = int(b[1]); qc = I.QC+(8 if b[0] == 'B' else 0); S = lambda k, j=j: S0(k+str(j)) if k in ('over', 'opx', 'grace') else S0(k)
            X = block(m, ws, n, r0, S, ar(f'bld{j}'), ar(f'prd{j}'), f"={S0('c')}"+('+2' if b[0] == 'B' else ''), f"={t}!{q(qc)}{TR_['cash']}", f"={t}!{q(qc)}{TR_['sitec']}", f"={t}!{q(qc)}{TR_['t']}", f"Loan {'on time' if b[0] == 'A' else 'two years late'}, building {RESN[j]}",
                plan=ar('bld0'), N1=f"{t}!${'D' if b[0] == 'A' else 'G'}${CL['N1']}", dyf=lambda k, c: f"{c}${dict(dy=10, tb=11)[k]}")
            m.MB[n][b] = X; r0 = X[2]+2
    return f

# ---------------------------------------------------------------- cash by quarter, the closing day, a refusal, and the tree
TQ0 = 4; NQ = 18; TR_ = dict(j=4, end=5, t=6, spend=7, int=8, cash=9, site=10, sitec=11, eng=12, ovh=13, share=14, fyi=15)
CS, DB = 'cash', 'debt'
NODES = [*[(b, f"Mine built, loan {'on time' if b[0] == 'A' else 'two years late'}, building {RESN[int(b[1])]}") for b in BLK], ('no', 'Loan refused or dropped by the end of 2027'), ('nofund', 'Loan approved, but the money never closes'), ('stopA', 'Loan approved, but the mine is not worth building'), ('late', 'Decision slips, then refused at the end of 2029'), ('stopB', 'Loan approved late, but the mine is not worth building'), ('latenf', 'Loan approved late, but the money never closes')]
UQ = dict(no=5, nofund=9, stopA=I.QC, late=13, stopB=I.QC+8, latenf=17); UY = {k: v//4 for k, v in UQ.items()}; O0 = 18; OA = O0+len(NODES)+1; CL0 = OA+2; CLK = ['W0', 'W1', 'W2', 'E', 'R1', 'Rg', 'N0', 'F', 'ref', 'go', 'N1', 'G0', 'G1', 'G2']; CL = {k: CL0+2+j for j, k in enumerate(CLK)}; U0 = CL['G2']+2; UR = {k: U0+2+j for j, k in enumerate(UQ)}; V0 = U0+9
def tree_tab(i):
    n = CASES[i]
    def f(m, ws):
        t = f'Tree_{n}'; m.title(t, f'{n}: cash by quarter, the closing day, what a refusal leaves, and the twelve outcomes', 'US$ m. No share is sold and no loan is drawn before closing.'); S = lambda k: f'{n}!$D${m.sr[k]}'; q = lambda j: L(TQ0+j); T = TR_; MB = m.MB[n]
        m.head(ws, 4, ['Quarter number (0 = September 2026)', 'Unit', '']+list(range(NQ)))
        for k, lab in dict(end='Quarter end', t='Years from today', spend='Company spending', int='Interest earned', cash='Cash at the end of the quarter', site='   of which on site: counts towards the budget', sitec='Site spending so far since July 2026', eng='   of which studies, engineers, lawyers', ovh='   of which head office', share='Chance the company is still waiting in this quarter', fyi='Fiscal year column').items(): m.put(ws, T[k], 1, lab, bold=k == 'cash')
        W = {k: f'$C${O0+1+j}' for j, (k, _) in enumerate(NODES)}; ends = {**UQ, **{b: I.QC+(8 if b[0] == 'B' else 0) for b in BLK}}
        for j in range(NQ):
            c = q(j); p = q(j-1); yy, mm = 2026+(8+3*j)//12, (8+3*j) % 12+1; m.put(ws, 5, TQ0+j, f'=DATE({yy},{mm+1},1)-1' if mm < 12 else f'=DATE({yy},12,31)', 'd'); m.put(ws, 6, TQ0+j, f"=({c}5-{m.G['valdate']})/365", 'n2')
            if j:
                m.put(ws, 7, TQ0+j, f"=Inputs!{L(5+j-1)}${m.QI['spd']}" if j <= 11 else f"={S('spd2')}", 'm'); m.put(ws, 8, TQ0+j, f"={p}9*{S('cy')}/4", 'm'); m.put(ws, 9, TQ0+j, f'={p}9+{c}8-{c}7', 'm', bold=True)
                m.put(ws, 10, TQ0+j, f"=MAX(0,{c}7-{S('ohq')}-{S('enq')})", 'm'); m.put(ws, 11, TQ0+j, f'={p}11+{c}10', 'm'); m.put(ws, 13, TQ0+j, f"=MIN({c}7,{S('ohq')})", 'm'); m.put(ws, 12, TQ0+j, f'={c}7-{c}10-{c}13', 'm')
            else: m.put(ws, 9, TQ0, f"={S('cash0')}", 'm', bold=True); m.put(ws, 10, TQ0, f"={S('site0')}", 'm'); m.put(ws, 11, TQ0, f'={c}10', 'm')
            m.put(ws, 14, TQ0+j, '='+'+'.join(f'{W[k]}*({j}<={ends[k]})' for k, _ in NODES), 'p'); m.put(ws, 15, TQ0+j, j//4, 'i')
        # the twelve outcomes
        m.sec(ws, O0-1, 'The twelve outcomes', 14); m.head(ws, O0, ['Outcome', '', 'Odds in this case', 'Worth a share that day', 'Same, rate +2 points', 'Same, rate -2 points', 'Years from today', 'Worth today', 'Today, rate +2', 'Today, rate -2', 'Price June 2032', 'Price June 2037', 'Odds, rate +2', 'Odds, rate -2'])
        qA, qB, qL, fd = S('qA'), S('qB'), S('qL'), S('fund'); go = lambda b, d: f"${chr(ord('D' if b == 'A' else 'G')+d)}${CL['go']}"; pre = dict(A=f'{qA}*{fd}', B=f'{qB}*{qL}*{fd}')
        def od(k, d):
            if k in BLK: return f"{pre[k[0]]}*{go(k[0], d)}*{S('pr'+k[1])}"
            if k[:4] == 'stop': return f"{pre[k[4]]}*(1-{go(k[4], d)})"
            return dict(no=f'1-{qA}-{qB}', nofund=f'{qA}*(1-{fd})', late=f'{qB}*(1-{qL})', latenf=f'{qB}*{qL}*(1-{fd})')[k]
        m.TW = getattr(m, 'TW', {}); m.TW[n] = {k: f'{t}!{v}' for k, v in W.items()}; m.CL = getattr(m, 'CL', {}); m.CL[n] = lambda k, b='A', d=0: f"{t}!${chr(ord('D' if b == 'A' else 'G')+d)}${CL[k]}"
        pt = lambda u, e: f"({S('w_ret')}*$H{u}/(1+{S('rb')})^MAX(0,$L{u}-{e})+{S('w_kept')}*$I{u}/(1+{S('rb')})^MAX(0,$M{u}-{e})+(1-{S('w_ret')}-{S('w_kept')})*$J{u}/(1+{S('rb')})^MAX(0,$M{u}-{e}))"
        for j, (k, lab) in enumerate(NODES):
            r = O0+1+j; m.put(ws, r, 1, lab)
            for x, d in ((3, 0), (13, 1), (14, 2)): m.put(ws, r, x, '='+od(k, d), '0.0%')
            if k in BLK:
                for d in range(3): m.put(ws, r, 4+d, f"={chr(ord('D' if k[0] == 'A' else 'G')+d)}{CL['G'+k[1]]}", 'px')
                R, K, _ = MB[k]; m.put(ws, r, 7, '='+K['tcl'], 'n2'); m.put(ws, r, 11, f"=Mine_{n}!{yc(5)}{R['px']}", 'px'); m.put(ws, r, 12, f"=Mine_{n}!{yc(10)}{R['px']}", 'px')
            else:
                u = UR[k]
                for d in range(3): m.put(ws, r, 4+d, f'=$K{u}', 'px')
                m.put(ws, r, 7, f'=$C{u}', 'n2')
                for x, y in ((11, 5), (12, 10)): m.put(ws, r, x, '='+pt(u, f'Mine_{n}!{yc(y)}$5'), 'px')
            for x, y, d in ((8, 'D', '0'), (9, 'E', '0.02'), (10, 'F', '-0.02')): m.put(ws, r, x, f"={y}{r}/(1+{S('wacc')}+{d})^$G{r}", 'px')
        r = OA; m.put(ws, r, 1, 'Average by the odds', bold=True)
        for x in (3, 13, 14): m.put(ws, r, x, f'=SUM({L(x)}{O0+1}:{L(x)}{OA-1})', 'p', bold=True)
        for x in range(8, 13): o_ = {9: 'M', 10: 'N'}.get(x, 'C'); m.put(ws, r, x, f'=SUMPRODUCT(${o_}${O0+1}:${o_}${OA-1},{L(x)}{O0+1}:{L(x)}{OA-1})', 'px', bold=True)
        m.TV = getattr(m, 'TV', {}); m.TV[n] = {k: f'{t}!${c}${r}' for k, c in dict(val='H', hi='I', lo='J', p5='K', p10='L').items()}; m.TC = getattr(m, 'TC', {}); m.TC[n] = lambda k, c: f"{t}!${c}${O0+1+[z for z, _ in NODES].index(k)}"
        # the closing day
        m.sec(ws, CL0, 'The closing day: everybody sees the market, nobody sees how the building will go', 14); m.head(ws, CL0+1, ['', '', '', 'Loan on time', 'rate +2', 'rate -2', 'Two years late', 'rate +2', 'rate -2'])
        for k, lab in dict(W0='Worth of all dividends less later share sales, as planned', W1='Same, average building', W2='Same, bad building', E='Average, with a loss cut at zero', R1='First share sale', Rg='First sale before discount and fees', N0='Shares before the sale (m)', F='Worth of a share if they build = price of the new shares', ref='Worth of a share if they stop', go='Do they build? (1 = yes)', N1='Shares after the sale (m)', G0='Worth of a share if it goes as planned, after options', G1='Same, average building', G2='Same, bad building').items(): m.put(ws, CL[k], 1, lab, bold=k in ('F', 'ref', 'go'))
        for x in range(6):
            b = 'AB'[x//3]; d = x % 3; c = L(4+x); a = ('', 'hi', 'lo')[d]; v = lambda k: f'{c}{CL[k]}'; K = MB[b+'0'][1]
            for j in range(3): m.put(ws, CL[f'W{j}'], 4+x, '='+MB[f'{b}{j}'][1]['W'+a], 'm')
            m.put(ws, CL['E'], 4+x, '='+'+'.join(f"{S(f'pr{j}')}*MAX(0,{v(f'W{j}')})" for j in range(3)), 'm'); m.put(ws, CL['R1'], 4+x, '='+K['R1'], 'm'); m.put(ws, CL['Rg'], 4+x, f"={v('R1')}/(1-{S('disc')})", 'm'); m.put(ws, CL['N0'], 4+x, f"={S('n0')}*(1+{S('staff')})^{K['tcl']}", 'm')
            m.put(ws, CL['F'], 4+x, f"=({v('E')}-{v('Rg')})/{v('N0')}", 'px', bold=True); m.put(ws, CL['ref'], 4+x, f"=$K{UR['stop'+b]}", 'px', bold=True); m.put(ws, CL['go'], 4+x, f"=IF({v('F')}>{v('ref')},1,0)", 'i', bold=True); m.put(ws, CL['N1'], 4+x, f"={v('N0')}+{v('Rg')}/MAX(0.01,{v('F')})", 'm')
            for j in range(3):
                n1 = v('N1'); F_ = f"(MAX(0,{v(f'W{j}')})/{n1})"; g1 = f"IF({F_}>3.64,({F_}*{n1}+5.039*3.64)/({n1}+5.039),{F_})"; n2 = f"({n1}+IF({F_}>3.64,5.039,0))"; f2 = f"({g1}*IF({g1}>12,{n2}/({n2}+1.696),1))"
                m.put(ws, CL[f'G{j}'], 4+x, f"={f2}*IF({f2}>15,({n2}+1.696)/({n2}+3.392),1)", 'px')
        # what a refusal leaves
        m.sec(ws, U0, 'What a refusal or a stop leaves: cash returned or bought, kept, or burned on a new plan', 14); m.head(ws, U0+1, ['Outcome', '', 'Years from today', 'Cash that day', 'Shares (m)', 'Cash a share', 'Quarter number', 'Returned: a share', 'Kept: a share', 'New plan: a share', 'Worth that day', 'Paid: years from today', 'Five years on', 'Share of cash'])
        rl = {k: V0+j*10 for j, k in enumerate(UQ)}; Z = dict(fy=1, c=2, p=3, u=4, e=5, f=6, g=7, h=8, i=9); rw = lambda k, z: rl[k]+Z[z]; g = f"{S('cy')}/4"; wr, wk = S('w_ret'), S('w_kept'); wp = f'(1-{wr}-{wk})'
        for k, u in UR.items():
            c = q(UQ[k]); m.put(ws, u, 1, dict(NODES)[k]); m.put(ws, u, 3, f'={c}6', 'n2'); m.put(ws, u, 4, f'={c}9', 'm'); m.put(ws, u, 5, f"={S('n0')}*(1+{S('staff')})^C{u}", 'm'); m.put(ws, u, 6, f'=D{u}/E{u}', 'px'); m.put(ws, u, 7, UQ[k], 'i')
            m.put(ws, u, 8, f"=MAX(0,INDEX($D{rw(k, 'c')}:$X{rw(k, 'c')},1,{S('nret')}+1)-{S('retc')})/(E{u}+3.392)", 'px'); m.put(ws, u, 9, f"=X{rw(k, 'c')}/E{u}", 'px'); m.put(ws, u, 10, f"=(X{rw(k, 'p')}+{S('f_plan')}*SUM(D{rw(k, 'u')}:X{rw(k, 'u')}))/E{u}", 'px')
            m.put(ws, u, 12, f"=(EOMONTH({c}5,3*{S('nret')})-{m.G['valdate']})/365", 'n2'); m.put(ws, u, 13, f"=(EOMONTH({c}5,60)-{m.G['valdate']})/365", 'n2'); m.put(ws, u, 11, '='+pt(u, f'$C{u}'), 'px', bold=True); m.put(ws, u, 14, f'=K{u}/F{u}', 'p')
            r = rl[k]; m.head(ws, r, [dict(NODES)[k]+': quarters after', '', '']+list(range(21)))
            for z, lab in dict(fy='Fiscal year column', c='Cash if returned or kept', p='Cash if spent on a new plan', u='Spent on the new plan', e='Average of the routes, times the odds: cash', f='   interest', g='   closing, slimming down, head office', h='   the new plan', i='   paid to holders').items(): m.put(ws, rw(k, z), 1, lab)
            for x in range(21):
                c = L(4+x); b = L(3+x); w = W[k]; ret = f"({x}<={S('nret')})"; keep = f"({x}<{S('nret')})"; put = lambda z, f_, fmt='m': m.put(ws, rw(k, z), 4+x, f_, fmt); X = lambda z, c=c: f'{c}{rw(k, z)}'; put('fy', (UQ[k]+x)//4, 'i')
                if x == 0:
                    for z in 'cp': put(z, f'=$D{u}')
                    for z in 'ufghi': put(z, 0)
                else:
                    have = lambda z: f"{X(z, b)}*(1+{g})"; run = lambda s_: S('slimq') if x <= 2 else S(s_)
                    put('c', f"=MAX(0,{have('c')}-{run('leanq')})"); put('p', f"=MAX(0,{have('p')}-{run('planq')})"); put('u', f"={have('p')}-{X('p')}" if x > 2 else 0)
                    put('f', f"={w}*{g}*(({wr}*{ret}+{wk})*{X('c', b)}+{wp}*{X('p', b)})"); put('g', f"={w}*(({wr}*{ret}+{wk})*({have('c')}-{X('c')})"+(f"+{wp}*({have('p')}-{X('p')})" if x <= 2 else '')+f"+{wr}*({x}={S('nret')})*MIN({S('retc')},{X('c')}))"); put('h', f"={w}*{wp}*{X('u')}"); put('i', f"={w}*{wr}*({x}={S('nret')})*MAX(0,{X('c')}-{S('retc')})")
                put('e', f"={w}*(({wr}*{keep}+{wk})*{X('c')}+{wp}*{X('p')})")
        # chance-weighted yearly statement lines
        r = V0+61; m.sec(ws, r, 'Yearly lines for the statements: the average of all outcomes. Five years after a refusal the cash is held level', 14); m.head(ws, r+1, ['Line', '', '']+[f'FY{27+y}' for y in range(11)]); r += 1; E = {}
        fsum = lambda k, y: f"SUMPRODUCT(({q(1)}$15:{q(NQ-1)}$15={y})*{q(1)}${T[k]}:{q(NQ-1)}${T[k]}*{q(1)}$14:{q(NQ-1)}$14)"
        def ln(k, lab, g, fmt='m'):
            nonlocal r; r += 1; E[k] = r; m.put(ws, r, 1, lab)
            for y in range(11): m.put(ws, r, 4+y, '='+g(y), fmt)
        U = list(UQ); x = lambda z, y: '('+('+'.join(f"SUMPRODUCT(($E${rw(k, 'fy')}:$X${rw(k, 'fy')}={y})*$E${rw(k, z)}:$X${rw(k, z)})" for k in U if UQ[k]//4 <= y <= (UQ[k]+20)//4) or '0')+')'
        def left(y):       # cash of the companies that were refused, at year end
            return '('+('+'.join(f"${L(4+min(20, 4*y+3-UQ[k]))}${rw(k, 'e')}" for k in U if 4*y+3 >= UQ[k]) or '0')+')'
        def mb(k, y, live=True): return '('+'+'.join(f"{W[b]}*Mine_{n}!{yc(y)}{MB[b][0][k]}"+(f"*Mine_{n}!{yc(y)}{MB[b][0]['live']}" if live else '') for b in BLK)+')'
        def lost(expr, y):         # first year without the plant
            return '0' if y == 0 else '('+'+'.join(f"{W[b]}*(Mine_{n}!{yc(y-1)}{MB[b][0]['live']}-Mine_{n}!{yc(y)}{MB[b][0]['live']})*{expr(b)}" for b in BLK)+')'
        mr = lambda b, k, y: f"Mine_{n}!{yc(y)}{MB[b][0][k]}"
        for k in ('nb', 'sc', 'ti', 're'): ln('rev_'+k, 'Sales: '+dict(SEGS)[k], lambda y, k=k: mb(k, y))
        ln('op', 'Running costs and royalty', lambda y: f"{mb('op', y)}+{mb('roy', y)}"); ln('ovh', 'Head office, closing and slimming down', lambda y: f"{fsum('ovh', y)}+{mb('ovh', y)}+{x('g', y)}"); ln('eng', 'Studies, engineers, lawyers, new plans', lambda y: f"{fsum('eng', y)}+{x('h', y)}"); ln('oth', 'Stock lost with the plant', lambda y: lost(lambda b: mr(b, 'wcb', y-1), y))
        ln('capex', 'Capital spending incl. interest and fees added to the loan', lambda y: f"{fsum('site', y)}+{mb('cap', y)}+{mb('sus', y)}+{mb('fee', y)}+{mb('idc', y)}"); ln('ii', 'Interest earned', lambda y: f"{fsum('int', y)}+{mb('ii', y)}+{x('f', y)}"); ln('ie', 'Interest on the loan after building', lambda y: mb('inta', y)); ln('tax', 'Tax', lambda y: mb('tax', y))
        ln('draw', 'Loan drawn, with fees, interest and shortfalls added', lambda y: '+'.join(mb(k, y) for k in ('draw', 'fee', 'idc', 'miss', 'sht'))); ln('rep', 'Loan repaid (in a default the lender takes the cash)', lambda y: f"{mb('rep', y)}+{lost(lambda b: f'MIN({mr(b, CS, y-1)},{mr(b, DB, y-1)})', y)}")
        ln('conv', 'Loan wiped out with the plant', lambda y: lost(lambda b: f"MAX(0,{mr(b, 'debt', y-1)}-{mr(b, 'cash', y-1)})", y)); ln('cl', 'Cash above the loan lost with the plant', lambda y: lost(lambda b: f"MAX(0,{mr(b, 'cash', y-1)}-{mr(b, 'debt', y-1)})", y))
        ln('raise', 'Shares sold', lambda y: f"{mb('rs', y)}+"+'+'.join(f"{W[b]}*({y}={MB[b][1]['c']})*{MB[b][1]['R1']}" for b in BLK)); ln('div', 'Paid to shareholders', lambda y: f"{mb('dist', y)}+{x('i', y)}"); ln('wcb', 'Money tied up in stock and unpaid bills', lambda y: mb('wcb', y))
        ln('dep', 'Wear and write-offs in the books', lambda y: '+'.join(f"{W[b]}*{mr(b, 'bdep', y)}" for b in BLK)+''.join(f"+{W[k]}*{q(UQ[k])}$11" for k in U if UY[k] == y)); ln('debt', 'Loan', lambda y: mb('debt', y))
        ln('cash', 'Cash', lambda y: f"{q(min(3+4*y, NQ-1))}$9*("+('+'.join(f'{W[k]}*({3+4*y}<{ends[k]})' for k, _ in NODES))+f")+{mb('cash', y)}+{left(y)}")
        ln('sh', 'Shares (m)', lambda y: f"{S('n0')}*(1+{S('staff')})^Mine_{n}!{yc(y)}$5*("+'+'.join([W[k] for k in U]+[f"{W[b]}*({y}<{MB[b][1]['c']})" for b in BLK])+')+'+'+'.join(f"{W[b]}*{mr(b, 'N', y)}" for b in BLK))
        m.TE = getattr(m, 'TE', {}); m.TE[n] = {k: v for k, v in E.items()}
        ws.column_dimensions['A'].width = 66
        for j in range(3, 26): ws.column_dimensions[L(j)].width = 13
    return f

def hook(m, ws):
    """Links the scenario sheets to the average of all outcomes, then writes the Outcomes tab."""
    pos, col = m.pos, m.col; fy = lambda y: L(col['fy', y]); lastA = L(col['aq', m.ppy-1]); m.X = {}
    for n in CASES:
        s = m.sheets[n]; t = f'Tree_{n}'; e = lambda k, y: f'{t}!{L(4+y)}{m.TE[n][k]}'
        def yr(k, a, fmt='m'):
            for y in range(m.Y): m.put(s, pos[k], col['fy', y], '='+a(y), fmt)
        for k, *_ in SEGS: yr(f'rev_{k}_d', lambda y, k=k: e('rev_'+k, y))
        for k, a in (('cost_op', 'op'), ('cost_ovh', 'ovh'), ('cost_eng', 'eng'), ('capex_core_d', 'capex'), ('eq_raise', 'raise'), ('dividend', 'div'), ('draw_ln', 'draw'), ('repay_ln', 'rep'), ('conv_ln', 'conv')): yr(k, lambda y, a=a: e(a, y))
        yr('cost_oth', lambda y: f"{e('oth', y)}+{e('cl', y)}")
        per = [('fq', i) for i in range(m.nq)]+[('fy', y) for y in range(3, m.Y)]
        def flow(k, f):
            for kd, i in per: m.put(s, pos[k], col[kd, i], f'=({f(m.qfy[i])})/{L(col[kd, i])}$7' if kd == 'fq' else f'={f(i)}', 'm')
        def stock(k, f):
            for kd, i in per:
                if kd == 'fy': g = '='+f(i)
                else: y = m.qfy[i]; j = i if y == 0 else (i-m.stub) % m.ppy; N_ = m.nn[y]; g = '='+f(y) if j == N_-1 else (f'={f(y-1)}+({f(y)}-{f(y-1)})*{j+1}/{N_}' if y else f'={lastA}{pos[k]}+({f(0)}-{lastA}{pos[k]})*{j+1}/{N_}')
                m.put(s, pos[k], col[kd, i], g, 'm')
        flow('int_inc', lambda y: e('ii', y)); flow('int_ln', lambda y: e('ie', y)); flow('tax', lambda y: e('tax', y)); flow('nol_use', lambda y: '0'); flow('sbc', lambda y: f"{n}!$D${m.sr['sbcy']}*{m.nn[y]/4 if y < 3 else 1}"); flow('dep_core', lambda y: e('dep', y)); stock('sh', lambda y: e('sh', y)); stock('ar', lambda y: e('wcb', y))
        for k in ('inv', 'oca', 'ap', 'cl', 'ocl'):
            for kd, i in per: m.put(s, pos[k], col[kd, i], f'={lastA}{pos[k]}', 'm')
        for k, lab in (('ar', 'Stock and unpaid bills'), ('inv', 'Inventory'), ('oca', 'Other current assets'), ('ap', 'Payables'), ('cl', 'Contract liabilities'), ('ocl', 'Other current liabilities')):
            m.put(s, pos[k+'_p'], 1, lab+' as % of sales (shown only)')
            for kd, i in per+[('aq', m.ppy-1)]: c_ = L(col[kd, i]); m.put(s, pos[k+'_p'], col[kd, i], f'=IF({c_}{pos["ttm"]}=0,0,{c_}{pos[k]}/{c_}{pos["ttm"]})', 'p')
        A = m.A[n]; rr = lambda k: int(A[k].split('$')[-1])
        for k in ('5', '10'):
            m.put(s, rr('p'+k), 4, f"=MAX(0.01,{m.TV[n]['p'+k]})", 'px'); m.put(s, rr('p'+k), 5, f'Average of the twelve outcomes, dividends received included, from the {t} tab', italic=True); m.put(s, rr('e'+k), 1, f'Year-{k} business value implied by that price (shown only)'); m.put(s, rr('e'+k), 4, f"=D{rr('p'+k)}*{fy(int(k))}{pos['sh']}+{fy(int(k))}{pos['debt']}-{fy(int(k))}{pos['cash']}", 'm'); m.put(s, rr('e'+k), 5, '')
        T_ = L(m.lastcol); m.put(s, rr('g0'), 4, f"=IFERROR({T_}{pos['rev']}/{L(m.lastcol-1)}{pos['rev']}-1,0)", 'p')
        s.row_dimensions.group(9, 8+len(m.c['scalars']), outline_level=1, hidden=True); s.sheet_properties.outlinePr.summaryBelow = False
        m.put(s, 2, 1, m.c['case_story'][n]+'  [Rows 9 to %d hold the constants and are folded: click + at the left edge. The statements are the average of all twelve outcomes, so no real year will look like them. Mine_%s shows the mine itself.]' % (8+len(m.c['scalars']), n))
        for y in range(m.Y):
            m.checks.append((f'{n}: cash in {m.fyl[y]} ties to the average of the outcomes', f"=ABS({n}!{fy(y)}{pos['cash']}-{e('cash', y)}-{lastA_rest(m)})<0.05")); m.checks.append((f'{n}: loan in {m.fyl[y]} ties', f"=ABS({n}!{fy(y)}{pos['debt']}-{e('debt', y)})<0.05"))
        m.checks.append((f'{n}: the odds of the twelve outcomes sum to 100%', f"=ABS({t}!$C${OA}-1)<0.000001"))
        if n in RER.get('calc', {}): m.checks.append((f'{n}: value ties to the separate Python calculation', f"=ABS({m.TV[n]['val']}-{RER['calc'][n]})<0.005"))
    outcomes(m, ws); fin = m.finish
    def finish():
        fin(); patch(m)
    m.finish = finish
def lastA_rest(m): return '1.729'      # restricted cash: a county road deposit, held flat
def patch(m):
    """The shared tabs divide by today's sales, which are zero. Replace those cells, fold the pages that would only show zeros, and say so in one line."""
    for nm in ('ReverseDCF', 'BuyZone', 'Summary'):
        if nm not in m.sheets: continue
        for row in m.sheets[nm].iter_rows():
            for x in row:
                v = x.value
                if isinstance(v, str) and v.startswith('=') and '/' in v and not v.startswith('=IFERROR'):
                    x.value = '=IFERROR('+v[1:]+(',-1)' if nm == 'BuyZone' else ',"n/a")')
                    if nm == 'BuyZone' and 'x' in str(x.number_format): x.number_format = '0.0"x";"no sales"'
    for nm, t in dict(Sensitivity='Not used. NioCorp has no sales, so these tables would only show zeros. The rows are folded. See WhatIf for what moves the value.', ReverseDCF='Not used. It starts from today\'s sales, which are zero. The rows are folded. See Odds for what the price needs.',
        Valuation='Read rows 5, 21 and 25 to 31. The cash flow and exit lines (7 to 20) blend all outcomes into one path and have no weight.', Metrics='There are no sales in the history, and later years are an average of twelve outcomes. So margins and growth rates on this page mean little.').items():
        ws = m.sheets[nm]; m.put(ws, 2, 1, t, bold=True)
        if nm in ('Sensitivity', 'ReverseDCF'):
            for r in range(3, ws.max_row+1): ws.row_dimensions[r].hidden = True
            ws.freeze_panes = None
    ws = m.sheets['Summary']; X = m.X
    for r in range(4, 20):
        if ws.cell(r, 1).value == 'Signal':
            m.put(ws, r, 3, f'="\"\"Too dear\"\" is this workbook\'s word for Avoid. The loan decision is tested on the Odds tab: after a yes the start range ends at $"&TEXT({X["ey_s1"]},"0.00")&IF({X["ey_s1"]}>={m.G["price"]},", which reaches the price, so the word is Watch for that event only.",", below the price, so it earns no Watch.")', italic=True)

# ---------------------------------------------------------------- summary tabs
def w3(m, f, w=None):
    q = [f"{n}!$D${m.sr['prob']}"+('' if w is None else f'*({w(n)})') for n in CASES]; return '=('+'+'.join(f'{a}*({f(n)})' for a, n in zip(q, CASES))+')'+('' if w is None else '/('+'+'.join(q)+')')
def outcomes(m, ws):
    m.title('Outcomes', 'Value by outcome: what each future is worth and how likely it is', 'US$ a share, in today\'s money. Weighted column: each case counts by its own odds of that outcome.'); r = 3; m.head(ws, r, ['', *CASES, 'Weighted', 'Note']); W, C = m.TW, m.TC; X = m.X
    def ln(k, lab, f, fmt='px', w=None, bold=False, note='', wt=True):
        nonlocal r; r += 1; m.put(ws, r, 1, lab, bold=bold)
        for j, n in enumerate(CASES): m.put(ws, r, 2+j, '='+f(n), fmt, bold=bold); X[k+('_be', '', '_bu')[j]] = f'Outcomes!${"BCD"[j]}${r}'
        if wt: m.put(ws, r, 5, w3(m, f, w), fmt, bold=bold); X[k+'_w'] = f'Outcomes!$E${r}'
        m.put(ws, r, 6, note, italic=True)
    def head(t): nonlocal r; r += 2; m.sec(ws, r, t, 6)
    grp = dict(built=BLK, stop=['stopA', 'stopB'], refuse=['no', 'nofund'], delay=['late', 'latenf']); od = lambda ks: (lambda n: '+'.join(W[n][k] for k in ks)); av = lambda ks: (lambda n: 'IFERROR(('+'+'.join(f"{W[n][k]}*{C[n](k, 'H')}" for k in ks)+')/('+'+'.join(W[n][k] for k in ks)+'),0)')
    head('A. The four outcomes')
    for k, lab, note in (('built', 'Loan approved, mine built', 'On time or two years late. Zero chance in bear and base: the mine is not worth building there'), ('stop', 'Loan approved, but the mine is not worth building', 'June 2028 or June 2030'), ('refuse', 'Loan refused, or approved and never closed', 'End of 2027 or 2028'), ('delay', 'Decision slips two years, then no loan', 'End of 2029 or 2030')):
        ln('o_'+k, lab+': chance', od(grp[k]), 'p', note=note); ln('v_'+k, lab+': worth a share', av(grp[k]), w=od(grp[k]), bold=True)
    ln('val', 'Average = value of the share', lambda n: m.TV[n]['val'], bold=True, note='Ties to Valuation')
    r += 1; m.put(ws, r, 1, 'Does it tie? Sum of odds times value, weighted'); m.put(ws, r, 5, '='+'+'.join(f"{X['o_'+k+'_w']}*{X['v_'+k+'_w']}" for k in grp), 'px'); m.checks.append(('Outcomes: the four outcomes average to the weighted value', f"=ABS(Outcomes!E{r}-{X['val_w']})<0.001"))
    for j in range(3): ks = [f'A{j}', f'B{j}']; ln(f'o_b{j}', f'Mine built, {RESN[j]}: chance', od(ks), '0.0%'); ln(f'v_b{j}', f'Mine built, {RESN[j]}: worth a share', av(ks), w=od(ks))
    head('B. All twelve outcomes')
    for k, lab in NODES: ln('p_'+k, lab+': chance', lambda n, k=k: W[n][k], '0.0%'); ln('w_'+k, lab+': worth a share', lambda n, k=k: C[n](k, 'H'), wt=False)
    head('C. The mine in a normal year (FY38, in FY27 money, average building, loan on time)'); M = lambda n, k, y=11, b='A1': f"Mine_{n}!{yc(y)}{m.MB[n][b][0][k]}"; ix = lambda n, y=11: f'Mine_{n}!{yc(y)}$7'
    for k, lab in (*[(a, b+' sales') for a, b in SEGS], ('rev', 'Total sales'), ('eb', 'Profit before interest, tax and wear')): ln('m_'+k, lab+', $m', lambda n, k=k: f'{M(n, k)}/{ix(n)}', 'm0', wt=False, bold=k in ('rev', 'eb'))
    ln('m_eb0', 'The same profit, built as planned, $m', lambda n: f"{M(n, 'eb', 11, 'A0')}/{ix(n)}", 'm0', wt=False); ln('m_mg', 'Margin', lambda n: f"{M(n, 'eb')}/{M(n, 'rev')}", 'p', wt=False); K = lambda n, k, b='A1': m.MB[n][b][1][k]; S_ = lambda n, k: f'{n}!$D${m.sr[k]}'
    ln('sct', 'Scandium sold, tonnes a year', lambda n: f"{S_(n, 'q_sc')}*{S_(n, 'sc2')}*{M(n, 'q')}", 'n0', wt=False, note='The whole world used about 60 tonnes in 2025')
    for k, j in (('dy', 10), ('tb', 11)):
        for y in (27, 31, 36): ln(f'p{k}{y}', f"{dict(dy='Dysprosium', tb='Terbium')[k]} price in FY{y}, before price rises, $ a kilogram", lambda n, j=j, y=y: f'Mine_{n}!{yc(y-27)}${j}', 'n0', wt=False)
    head('D. Paying for it (loan on time), $m'); CV = lambda k: (lambda n: m.CL[n](k))
    ln('r1', 'First share sale', CV('R1'), 'm0', wt=False); ln('casho', 'Cash left at closing', lambda n: K(n, 'cash0'), 'm0', wt=False); ln('E', 'All shares together after the sale, average of the building results', CV('E'), 'm0', wt=False, note='New holders pay the first share sale. If this is less, nobody pays'); ln('F', 'Worth of a share if they build', CV('F'), wt=False, bold=True); ln('ref', 'Worth of a share if they stop that day', CV('ref'), wt=False, bold=True); ln('go', 'Do they build? (1 = yes)', CV('go'), 'i', wt=False); ln('n0c', 'Shares before (m)', CV('N0'), 'm0', wt=False); ln('n1', 'Shares after (m), if they build', lambda n: f"IF({CV('go')(n)}=1,{CV('N1')(n)},0)", 'm0', wt=False); ln('keep', "Today's holders keep", lambda n: f"IF({CV('go')(n)}=1,{CV('N0')(n)}/{CV('N1')(n)},0)", 'p', wt=False)
    for j in range(3):
        b = f'A{j}'; t_ = f'Built {RESN[j]}: '
        ln(f'tot{j}', t_+'building cost, money of the day, after site work already done', lambda n, b=b: K(n, 'tot', b), 'm0', wt=False); ln(f'ld{j}', t_+'loan at the end of building', lambda n, b=b: f"{K(n, 'due', b)}*{S_(n, 'nrep')}", 'm0', wt=False); ln(f'fees{j}', t_+'of which fees and interest', lambda n, b=b: f"SUM(Mine_{n}!{yc(0)}{m.MB[n][b][0]['fee']}:{LC}{m.MB[n][b][0]['idc']})", 'm0', wt=False)
        ln(f'lat{j}', t_+'later share sales for the overrun', lambda n, b=b: f"SUM(Mine_{n}!{yc(0)}{m.MB[n][b][0]['rs']}:{LC}{m.MB[n][b][0]['rs']})", 'm0', wt=False); ln(f'W{j}', t_+'worth of all dividends less later sales, at closing', lambda n, b=b: K(n, 'W', b), 'm0', wt=False, note='Below zero = nobody would pay for the overrun, so the lender takes the plant'); ln(f'G{j}', t_+'worth of a share at closing', CV(f'G{j}'), wt=False)
        ln(f'pirr{j}', t_+'yearly return of the mine itself, before the loan', lambda n, b=b: f"IFERROR(IRR(Mine_{n}!{yc(0)}{m.MB[n][b][0]['fc0']}:{LC}{m.MB[n][b][0]['fc0']},0.05),-1)", '0.0%', wt=False, note='With 2% price rises. -100% means the money never comes back')
    head('E. Cash, $m'); t = lambda n, j: f"Tree_{n}!{L(TQ0+j)}$9"
    for k, j, lab in (('cash27', 3, '30 June 2027'), ('cashS27', 4, '30 September 2027'), ('cashD27', 5, '31 December 2027: Traxys may leave'), ('cashD29', 13, '31 December 2029: late decision')):
        ln(k, 'Cash on '+lab, lambda n, j=j: t(n, j), 'm0', wt=False); ln(k+'ps', '   a share, with staff awards', lambda n, j=j: f"{t(n, j)}/({n}!$D${m.sr['n0']}*(1+{n}!$D${m.sr['staff']})^Tree_{n}!{L(TQ0+j)}$6)", wt=False)
    for k, lab in (('no', 'end of 2027'), ('stopA', 'June 2028'), ('late', 'end of 2029')):
        u = UR[k]
        for z, c, l2, f in (('rv', 'K', 'worth of a share that day', 'px'), ('rs', 'N', 'the same as a share of the cash', 'p'), ('rc', 'F', 'cash a share that day', 'px'), ('rr', 'H', 'cash returned or bought: paid a share', 'px'), ('rk', 'I', 'cash kept: a share after five years', 'px'), ('rp', 'J', 'new plan or claim: a share after five years', 'px')): ln(f'{z}_{k}', f'Refused or stopped, {lab}: {l2}', lambda n, u=u, c=c: f'Tree_{n}!${c}${u}', f)
    ln('spend12', 'Spending, 12 months to September 2027', lambda n: f'SUM(Tree_{n}!{L(TQ0+1)}$7:{L(TQ0+4)}$7)', 'm0', wt=False, note='Company plan: 85 to 95')
    for j, w in enumerate((64, 13, 13, 13, 13, 70)): ws.column_dimensions[L(1+j)].width = w
def odds(m, ws):
    m.title('Odds', 'What the price needs, and what the loan decision would change', 'All by formula.'); X = m.X; r = 3; W, C = m.TW, m.TC; pr = m.G['price']; prob = [f"{n}!$D${m.sr['prob']}" for n in CASES]; S = lambda n, k: f'{n}!$D${m.sr[k]}'
    def ln(k, lab, f, fmt='px', note='', bold=False):
        nonlocal r; r += 1; m.put(ws, r, 1, lab, bold=bold); m.put(ws, r, 2, '='+f, fmt, bold=bold); m.put(ws, r, 3, note, italic=True); X[k] = f'Odds!$B${r}'
    def head(t): nonlocal r; r += 2; m.sec(ws, r, t, 6)
    head("A. Odds that today's price needs"); vb, vm, vl = X['val_bu'], X['val'], X['val_be']; rest = f"(({prob[0]}*{vl}+{prob[1]}*{vm})/({prob[0]}+{prob[1]}))"
    ln('pbull', 'My odds of the bull case', prob[2], 'p'); ln('pneed', 'Odds of the bull case that make the price fair', f"({pr}-{rest})/({vb}-{rest})", 'p', 'The other two keep their relative weights. Above 100% means that even a sure bull case is worth less than the price', True)
    ln('mine_p', 'My chance that the mine is built', X['o_built_w'], '0.0%', 'Only in the bull case. In the others the mine is not worth building'); ln('mine_v', 'What a share is worth today if so', X['v_built_w']); ln('oth_v', 'What a share is worth today in all other futures', f"({X['val_w']}-{X['mine_p']}*{X['mine_v']})/(1-{X['mine_p']})")
    ln('mine_n', 'Chance that makes the price fair', f"({pr}-{X['oth_v']})/({X['mine_v']}-{X['oth_v']})", 'p', '', True)
    ln('built_w', 'My chance that the loan closes and the mine is built, any case', X['o_built_w'], 'p'); ln('app_w', 'My chance that the loan is approved by 31 December 2027', f"{prob[0]}*{S('Bear', 'qA')}+{prob[1]}*{S('Base', 'qA')}+{prob[2]}*{S('Bull', 'qA')}", 'p')
    head('B. The value if the loan is approved by 31 December 2027, on that day'); td = f"Tree_Base!{L(TQ0+5)}$6"; m.head(ws, r+1, ['', 'Weighted', '', 'Rate +2', 'My rate', 'Rate -2']); r += 1
    def ev(k, lab, ks, base):
        nonlocal r
        r += 1; m.put(ws, r, 1, lab, bold=True); den = '('+'+'.join(f'{p}*({base(n)})' for p, n in zip(prob, CASES))+')'
        for col, c, d, wo in ((4, 'E', '0.02', 'M'), (5, 'D', '0', 'C'), (6, 'F', '-0.02', 'N')):
            m.put(ws, r, col, '=('+'+'.join(f"{p}*("+'+'.join(f"{C[n](o, wo)}*{C[n](o, c)}/(1+{S(n, 'wacc')}+{d})^({C[n](o, 'G')}-{td})" for o in ks)+')' for p, n in zip(prob, CASES))+')/'+den, 'px')
        m.put(ws, r, 2, f'=E{r}', 'px', bold=True); X[k] = f'Odds!$B${r}'; X[k+'_hi'] = f'Odds!$F${r}'; X[k+'_lo'] = f'Odds!$D${r}'; rv = r
        r += 1; m.put(ws, r, 1, '   its price in June 2032'); m.put(ws, r, 2, '=('+'+'.join(f"{p}*("+'+'.join(f"{W[n][o]}*{C[n](o, 'K')}" for o in ks)+')' for p, n in zip(prob, CASES))+')/'+den, 'px'); X[k+'_p5'] = f'Odds!$B${r}'
        r += 1; m.put(ws, r, 1, '   start-buying range that day'); m.put(ws, r, 4, f'=MIN(D{rv},F{r}*0.75)', 'px'); m.put(ws, r, 5, f'=MIN(E{rv},F{r})', 'px'); m.put(ws, r, 6, f"=MIN(F{rv},B{r-1}/(1+{m.G['zr']})^(Mine_Base!{yc(5)}$5-{td}))", 'px'); X[k+'_s0'] = f'Odds!$D${r}'; X[k+'_s1'] = f'Odds!$F${r}'
    ev('ey', 'Approved by 31 December 2027', ['A0', 'A1', 'A2', 'stopA', 'nofund'], lambda n: S(n, 'qA')); ev('en', 'Not approved by then', ['B0', 'B1', 'B2', 'no', 'late', 'stopB', 'latenf'], lambda n: f"1-{S(n, 'qA')}")
    ln('bull_y', 'Chance of the bull case after an approval', f"{prob[2]}*{S('Bull', 'qA')}/{X['app_w']}", 'p'); ln('bull_n', 'Chance of the bull case after no approval', f"{prob[2]}*(1-{S('Bull', 'qA')})/(1-{X['app_w']})", 'p')
    r += 1; m.put(ws, r, 1, 'Does it tie? The two, by their odds, discounted to today'); m.put(ws, r, 2, f"=({X['app_w']}*{X['ey']}+(1-{X['app_w']})*{X['en']})/(1+{S('Base', 'wacc')})^{td}", 'px'); m.checks.append(('Odds: approved and not approved average to the weighted value', f"=ABS(Odds!B{r}-{X['val_w']})<0.001"))
    ln('n_yes', 'Worth of a share on the day of a yes that would make today\'s price fair', f"({pr}*(1+{S('Base', 'wacc')})^{td}-(1-{X['app_w']})*{X['en']})/{X['app_w']}", 'px'); ln('n_yesm', 'The same for the whole company, $m', f"{X['n_yes']}*{S('Base', 'n0')}*(1+{S('Base', 'staff')})^{td}", 'm0', 'Perpetua was worth $2.09B in December 2026, with its loan approved but not closed')
    ln('above', 'Chance that a share turns out worth more than its price, in today\'s money', f"{prob[2]}*({'+'.join(W['Bull'][k] for k in ('A0', 'A1', 'B0', 'B1'))})", '0.0%', 'A good market, a loan, and a mine built as planned or at the average overrun'); m.checks.append(('Odds: only those four outcomes are worth more than the price', '=AND('+','.join([f"{C['Bull'](k, 'H')}>{pr}" for k in ('A0', 'A1', 'B0', 'B1')]+[f"{C[n](k, 'H')}<{pr}" for n in CASES for k in ('no', 'nofund', 'stopA', 'late', 'stopB', 'latenf', 'A2', 'B2')])+')'))
    ln('badb', 'Chance that the mine is built badly', X['o_b2_w'], '0.0%'); ln('planb', 'Chance that the mine is built as planned', X['o_b0_w'], '0.0%'); ln('plansh', 'Mines built as planned, share of all mines built', f"{X['o_b0_w']}/{X['o_built_w']}", 'p', 'The record: 25% of 56 mines')
    head('C. The counting rules behind the odds. Blue = counted cases'); m.head(ws, r+1, ['', 'Chance', 'What was counted', 'Yes', 'No or waiting']); r += 1
    for lab, a, b, note in (('Mine-size US applications older than a year', 1, 1, 'Approved: Perpetua. Waiting: NioCorp'), ('Same, plus seven Australian projects with bank letters', 1, 8, 'None of the seven had a loan by November 2026')):
        r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 2, f'=(D{r}+1)/(D{r}+E{r}+2)', 'p', bold=True); m.put(ws, r, 3, note, italic=True); m.put(ws, r, 4, a, 'i', '0000FF'); m.put(ws, r, 5, b, 'i', '0000FF')
    r += 1; m.put(ws, r, 1, 'Loan: middle of the two'); m.put(ws, r, 2, f'=AVERAGE(B{r-2}:B{r-1})', 'p', bold=True); X['rule'] = f'Odds!$B${r}'; m.put(ws, r, 3, 'Add one yes and one no to a short list', italic=True)
    r += 1; m.put(ws, r, 1, 'An approved loan closes and the mine can be built'); m.put(ws, r, 2, f'=(D{r}+1)/(D{r}+E{r}+2)', 'p', bold=True); m.put(ws, r, 3, 'Yes: Molycorp, Thacker Pass. No: General Moly. Perpetua is still open', italic=True); m.put(ws, r, 4, 2, 'i', '0000FF'); m.put(ws, r, 5, 1, 'i', '0000FF'); m.checks.append(('Odds: the closing chance follows its rule', f"=ABS(Odds!B{r}-{S('Base', 'fund')})<0.001"))
    for ttl, rows in (('Three groups: add one to each', (('Market, bear', 2, prob[0], 'Poor views on scandium in the 2030s: the price in China, and Bloom Energy'), ('Market, base', 2, prob[1], 'Middle views: the consultant in 2025, and Sunrise'), ('Market, bull', 1, prob[2], 'Good view: the consultant in June 2026'))), ('Three groups: add one to each', (('Cash returned or bought', 2, S('Base', 'w_ret'), 'Leo Lithium, Winshear, Montero, Intrepid, counted at half: their cash was the price of the project itself'), ('Cash kept', 1, S('Base', 'w_kept'), 'Berkeley'), ('Cash burned on a new plan or a claim', 2, f"(1-{S('Base', 'w_ret')}-{S('Base', 'w_kept')})", 'Gabriel, Clean TeQ')))):
        a = r+1
        for lab, x, ref, note in rows: r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 2, f'=(D{r}+1)/(SUM($D${a}:$D${a+2})+3)', 'p', bold=True); m.put(ws, r, 3, note, italic=True); m.put(ws, r, 4, x, 'i', '0000FF'); m.checks.append((f'Odds: {lab.lower()} follows its rule', f'=ABS(Odds!B{r}-{ref})<0.001'))
    r += 1; m.put(ws, r, 1, 'Average overrun of a mine that gets built'); m.put(ws, r, 2, '='+'+'.join(f"{S('Base', f'pr{j}')}*{S('Base', f'over{j}')}" for j in range(3)), 'p', bold=True); m.put(ws, r, 3, 'The record: 25% in 63 projects', italic=True); m.checks.append(('Odds: the average overrun is the record of 25%', f'=ABS(Odds!B{r}-0.25)<0.002'))
    ws.column_dimensions['A'].width = 66; ws.column_dimensions['C'].width = 62
def study(m, ws):
    m.title('Study', "Does my mine model give back the company's own value?", "Study inputs, all paid from own money, no head office, no inflation, year-end discounting. US$ m."); ws = m.sheets['Study']; ST = I.ST
    q = dict(part=1, cy=0, infl=0, loan=0, capex=1849, over=0, ovh=0, buf=0, minb=0, itc=144.1, nol=0, sc1=1, sc2=1, q_nb=5262*ST, p_nb=9781e3/202407/ST, com_nb=0, com=0, q_sc=118*ST, p_sc=14331e3/4518/ST, q_ti=59890*ST, s_ti=1, p_ti=3946e3/2305195/ST, q_nd=672*ST, p_nd=138.4, q_dy=67*ST, p_dy=1308, q_tb=17*ST, p_tb=4523, ore=1.1099, life=39, unit=256.44, opx=0, fix=.4, roy=.02, sus=2074, clo=96, wc=0, fee=0, rate=0, nrep=9, disc=.08, t_st=.0399, t_fed=.21, grace=2)
    base = 100; m.head(ws, base, ['Study input', '', 'Value'])
    ref = {}
    for j, (k, v) in enumerate(q.items()): m.put(ws, base+1+j, 1, k); m.put(ws, base+1+j, 3, v, 'n2', '0000FF'); ref[k] = f'$C${base+1+j}'
    b0 = base+len(q)+3
    for lab, row, v in (('Share of budget by year', b0, (.15, .40, .45)+(0,)*8), ('Output by year', b0+1, (0, 0, .10)+(1,)*8)):
        m.put(ws, row, 1, lab)
        for j, x in enumerate(v): m.put(ws, row, C0+j, x, 'p', '0000FF')
    timeline(m, ws, ref['infl']); ar = lambda row: (lambda kk: f'INDEX($D${row}:$N${row},1,MIN({kk},10)+1)')
    R, K, e = block(m, ws, 'Study', 22, lambda k: ref[k], ar(b0), ar(b0+1), '=0', '=0', '=0', '=0', 'The mine with the study inputs', study=True); H = lambda k: f'$D${R[k]}:${LC}${R[k]}'; tab = [(0, 17004), (.05, 6009), (.08, 3489), (.10, 2467), (.12, 1744), (.15, 1022), (.20, 282)]
    m.head(ws, 11, ['After-tax value at a discount rate of', '', '', *[t for t, _ in tab]], fmt='p'); m.put(ws, 12, 1, "The study's figure (read off its chart)"); m.put(ws, 13, 1, 'My mine model'); m.put(ws, 14, 1, 'Difference')
    for j, (t, v) in enumerate(tab):
        c = L(4+j); m.put(ws, 12, 4+j, v, 'm0', '0000FF'); m.put(ws, 13, 4+j, f"=SUMPRODUCT({H('eb')}-{H('sus')}-{H('tax')}-{H('cap')},1/(1+{c}11)^({yc(0)}$8:{LC}$8+1))", 'm0', bold=True); m.put(ws, 14, 4+j, f'={c}13/{c}12-1', '0.0%')
        if .04 < t < .16: m.checks.append((f'Study: my mine model is within 4% of the study at {t:.0%}', f'=ABS(Study!{c}14)<0.04'))
    m.X['st8'] = 'Study!$F$13'; m.X['st12'] = 'Study!$H$13'
    for j, tx in enumerate(('Only the start-up timing was picked to fit (10% of a year in year three, full from year four). The study gives no yearly table.', "The study's own chart shows its value falling by $1.7 billion if building cost rises 30%. In my model 30% on the building budget costs $0.4 billion, and $0.5 billion with upkeep as well. The curve bends as if each change was applied twice (69%). That is my inference, not something the report says, and it explains only $1.2 billion in my model.", 'The study leaves out interest, bank fees, the reserve account, head office and working capital. My case tabs put them in.')): m.put(ws, 16+j, 1, tx)
def growth(m, ws):
    m.title('Growth', 'The growth test, measured from zero sales', 'US$ m, money of the day. A rate from zero has no meaning, so I show sales in money. FY36 is the year to June 2036.'); X = m.X; m.head(ws, 3, ['', *[f'FY{y}' for y in range(30, 42)], 'Growth a year, first full year to five years later']); r = 3; suf = dict(Bear='_be', Base='', Bull='_bu'); aft = {}
    for n in CASES:
        for b, lab, k in (('A0', 'if built as planned', 'sp'), ('A1', 'if built at the average overrun', 'sy')):
            r += 1; m.put(ws, r, 1, f'{n}: the mine on its own, {lab}')
            for j, y in enumerate(range(30, 42)): m.put(ws, r, 2+j, f"=Mine_{n}!{yc(y-27)}{m.MB[n][b][0]['rev']}", 'm0'); X[f'{k}{y}'+suf[n]] = f'Growth!${L(2+j)}${r}'
            f0 = 5 if b == 'A0' else 7; z = lambda y: f"Mine_{n}!{yc(y)}{m.MB[n][b][0]['rev']}"; m.put(ws, r, 14, f'=({z(f0+5)}/{z(f0)})^(1/5)-1', 'p'); X[('gp' if k == 'sp' else 'gr')+suf[n]] = f'Growth!$N${r}'
        r += 1; aft[n] = r; m.put(ws, r, 1, n+': after all odds', bold=True)
        for j, y in enumerate(range(30, 38)): m.put(ws, r, 2+j, f"={n}!{L(m.col['fy', y-27])}{m.pos['rev']}", 'm0', bold=True); X[f'so{y}'+suf[n]] = f'Growth!${L(2+j)}${r}'
    r += 1; m.put(ws, r, 1, 'All three cases, by their odds', bold=True)
    for j, y in enumerate(range(30, 38)): c = L(2+j); m.put(ws, r, 2+j, '='+'+'.join(f"{n}!$D${m.sr['prob']}*{c}{aft[n]}" for n in CASES), 'm0', bold=True); X[f'so{y}_w'] = f'Growth!${c}${r}'
    for t in ('First full year: FY32 if built as planned, FY34 at the average overrun.', 'After the odds bear and base sell nothing, because the mine is not worth building there.', 'After the first years the mine is full. Ore output cannot grow, so sales then rise only with prices and with the share of scandium sold.'): r += 1; m.put(ws, r+1, 1, t)
    ws.column_dimensions['A'].width = 62
def cases_tab(m, ws):
    m.title('Precedents', 'What happened to others: loans, builds and refusals', 'Losers are in the list. Sources: data/research.md, sections C, E and I.'); r = 3
    def tb(t, hd, rows):
        nonlocal r; r += 1; m.sec(ws, r, t, 5); r += 1; m.head(ws, r, hd)
        for x in rows:
            r += 1
            for j, z in enumerate(x): m.put(ws, r, 1+j, z, wrap=True)
        r += 1
    tb('A. Mine-size loans from the US export bank', ['Project', 'What', 'Result', 'Months since application', 'Source'], [('Perpetua, Idaho', '$2.9B, gold and antimony', 'Approved 21 May 2026. Closing slipped to early 2027', 12, PPTA), ('NioCorp, Nebraska', 'About $1.2B target', 'Waiting', 42, EXL), ('US Strategic Metals, Mesabi, SW Arkansas Lithium', 'Applications posted June to September 2026', 'Waiting, too new to count', 'under 7', EXL), ('Seven Australian projects', '$2.2B of letters', 'None had a loan by November 2026', 'n/a', 'https://factrail.ai/articles/australia-us-critical-minerals-funding-gap-december-2026')])
    tb('B. What holders got when the money failed, or the plant did', ['Company', 'What', 'What the board did', 'What holders got', 'Source'], [('General Moly', 'A bank loan of about $665M fell through', 'Waited, then bankrupt', 'Nothing. Shares cancelled in 2021', 'https://www.finra.org/sites/default/files/2021-07/UPC-52-2021-GMOLQ.pdf'), ('Berkeley Energia', 'Permit refused', 'Kept the cash, legal claim, new exploration', 'No cash. A$78.6M at the end of 2021 was A$68.4M four years later. Shares now trade far above the cash', 'https://announcements.asx.com.au/asxpdf/20260311/pdf/06x9bw25blvlmt.pdf'), ('Rare Element Resources', 'Ran out of money in 2016', 'Cut staff from 13 to 7, waited', 'Heavy dilution. The shares came back a decade later', 'https://www.sec.gov/Archives/edgar/data/0001419806/000105291816000897/rer10kmar2116sec.htm'), ('Clean TeQ, now Sunrise', '$1.33B project never funded', 'Wrote it down, new smaller plan', 'Came back as a scandium project', 'https://www.miningweekly.com/article/sunrise-nickelcobaltscandium-project-australia-2020-08-07'), ('Leo Lithium', 'Sold its mine in Mali under pressure from the state', 'Looked for a new project for a year, then gave the cash back', 'A$207M in January 2025 and A$330M in late 2025, 95% of the price', 'https://announcements.asx.com.au/asxpdf/20250227/pdf/06g20qjgmsrwt8.pdf'), ('Intrepid Mines', 'Lost its project in Indonesia, settled for $80M', 'Fought its holders, then bought back shares', 'A$110M at A$0.30 a share in December 2014. The rest was kept', 'https://ca.finance.yahoo.com/news/intrepid-mines-limited-chairmans-letter-143000733.html'), ('Winshear, Montero', 'Tanzania took their projects, then paid', 'Gave most of the money to holders', 'C$0.25 a share (2023), C$15.0M (2025)', 'https://natlawreview.com/press-releases/montero-announces-share-consolidation-and-c15m-return-capital'), ('Gabriel Resources', 'Romania voted against its mine in 2013', 'Spent its cash, and more it raised, on a legal claim. Lost in 2024', 'Nothing. C$42.1M at the end of 2013, $1.0M at the end of 2024', 'https://www.accessnewswire.com/newsroom/en/metals-and-mining/fourth-quarter-and-year-end-2024-results-1016592'), ('ioneer', 'A $996M US loan closed in January 2025', 'The partner left five weeks later over prices. Looking for another', 'Not built, loan not drawn by late 2026', 'https://smallcaps.com.au/article/ioneer-extends-financing-timeframe-for-rhyolite-ridge-lithium-boron-project'), ('Molycorp', 'Fully funded and built', 'Cost rose from $895M to about $1.42B', 'Bankrupt in 2015. Little or nothing', 'https://www.sec.gov/Archives/edgar/data/0001489137/000110465913003990/a12-30306_48k.htm')])
    tb('C. What the market pays for unbuilt projects', ['Company', 'Market value', 'Cash', 'What it is', 'Source'], [('Perpetua', '$2.09B', '$443M', 'Loan approved, not closed', 'https://stockanalysis.com/stocks/ppta/statistics/'), ('Sunrise Energy Metals', 'A$2.85B', 'n/a', 'Scandium, 60 tonnes a year', 'https://stockanalysis.com/quote/asx/SRL/statistics/'), ('Rare Element Resources', '$620M', '$39.8M', 'Rare earths, Wyoming', 'https://stockanalysis.com/quote/otc/REEMF/statistics/'), ('Berkeley Energia', 'A$359M', 'A$62M', 'Uranium, permit refused', 'https://stockanalysis.com/quote/asx/BKY/statistics/'), ('NioCorp', '$370M', '$403M', 'This company', TENQ)])
    for j, w in enumerate((40, 34, 46, 44, 80)): ws.column_dimensions[L(1+j)].width = w
def whatif(m, ws):
    m.title('WhatIf', 'What moves the answer (pasted results of sensitivity.py)', 'US$ a share. Each line reruns the whole calculation with one thing changed. The first line is the model as it stands.'); hd = ['Change', 'Bear', 'Base', 'Bull', 'Weighted', 'Start range from', 'to', 'By price alone', 'Chance of a yes', 'Worth on the day of a yes', 'Range after a yes, from', 'to', 'Reaches the price?', 'Worth without one', 'Range without one, from', 'to']; m.head(ws, 3, hd); r = 3
    for x in RER.get('table', []):
        r += 1; m.put(ws, r, 1, x['lab'], bold=x.get('b', False))
        for j, k in enumerate(('be', 'ba', 'bu', 'w', 's0', 's1', 'sig', 'ch', 'yw', 'y0', 'y1', 'ev', 'nw', 'n0', 'n1')):
            v = x.get(k)
            if v is None or (k in ('yw', 'y0', 'y1', 'ev') and x.get('ch', 1) < 1e-6) or (k in ('nw', 'n0', 'n1') and x.get('ch', 0) > 1-1e-6): continue
            m.put(ws, r, 2+j, v, 'p' if k == 'ch' else 'px', '0000FF' if not isinstance(v, str) else None)
        for z, c in (('wi_', 'E'), ('ws_', 'F'), ('wt_', 'G'), ('wu_', 'D'), ('wy_', 'J'), ('wa_', 'K'), ('wb_', 'L')): m.X[z+x['k']] = f'WhatIf!${c}${r}'
    if RER.get('table'):
        b = RER['table'][0]
        for k, c in (('ey_s0', 'y0'), ('ey_s1', 'y1'), ('en_s0', 'n0'), ('en_s1', 'n1')): m.checks.append((f'Odds: the ranges after the decision tie to the separate calculation ({c})', f"=ABS({m.X[k]}-{b[c]})<0.005"))
    ws.column_dimensions['A'].width = 74
    for c in range(2, 17): ws.column_dimensions[L(c)].width = 13
def memo_keys(m, ws):
    m.title('MemoNumbers', 'Numbers the memo reads', 'Links only.'); (P/'xkeys.json').write_text(json.dumps(sorted(m.X))); r = 3; ws = m.sheets['MemoNumbers']
    for k in sorted(m.X): r += 1; m.put(ws, r, 1, k); m.put(ws, r, 2, '='+m.X[k], 'n2')
    for n in CASES:
        for k in m.c['xkeys']:
            if k in m.X: m.put(m.sheets[n], m.pos['z_'+k], m.col['fy', 0], '='+m.X[k], 'n2')

# ---------------------------------------------------------------- charts
def extra_charts():
    ch = sys.modules.get('charts')
    if ch is None or getattr(ch, '_nb', False): return
    base = ch.run; ch._nb = True
    def run(t):
        base(t)
        if t == 'NB': draw(ch)
    ch.run = run
def draw(ch):
    plt = ch.plt; R = json.loads((P/'results.json').read_text()); out = HERE/'charts'; B = R['rows']; f0 = R['fyl'][0]; z = lambda k: B['Base']['z_'+k][f0]; suf = dict(Bear='_be', Base='', Bull='_bu')
    f, a = plt.subplots(figsize=(7.4, 3.1)); rows = [('Mine built as planned', 'b0'), ('Mine built, average overrun', 'b1'), ('Mine built, bad overrun', 'b2'), ('Loan yes, mine not worth building', 'stop'), ('Loan refused or never closed', 'refuse'), ('Decision slips, then no loan', 'delay')]; top = max(z('v_'+k+'_w') for _, k in rows)*1.3
    for y, (lab, k) in enumerate(rows): v, o = z('v_'+k+'_w'), z('o_'+k+'_w'); a.barh(y, v, height=.62, color=ch.C[1] if v > R['price'] else ch.C[0]); a.text(v+top*.012 if v > R['price'] or v < R['price']-.9 else v+top*.012, y, f'${v:.2f}, chance {o:.0%}', va='center', fontsize=8.5, bbox=dict(facecolor='white', edgecolor='none', pad=1))
    a.axvline(R['price'], color=ch.INK, lw=1.1, ls='--', zorder=0); a.text(R['price']+top*.01, -.68, f"price today ${R['price']:.2f}", fontsize=8.5, va='center'); a.set_yticks(range(len(rows))); a.set_yticklabels([x for x, _ in rows], fontsize=9); a.set_ylim(len(rows)-.5, -1); a.set_xlim(0, top); a.grid(axis='y', visible=False); a.set_title('Worth of a share today, by outcome ($)'); f.tight_layout(); plt.savefig(out/'outcomes.png'); plt.close()
    f, a = plt.subplots(figsize=(7.4, 3.0)); T = _load('calc').value(I.case(1))['R']; q = ["Sep '26", "Dec '26", "Mar '27", "Jun '27", "Sep '27", "Dec '27", "Mar '28", "Jun '28", "Sep '28", "Dec '28", "Mar '29", "Jun '29", "Sep '29", "Dec '29"]; a.plot(range(14), T[:14], color=ch.C[0], lw=2.2)
    for i, lab in ((2, 'earliest\nloan vote'), (5, 'Traxys may\nleave'), (13, 'late\ndecision')): a.plot([i], [T[i]], 'o', color=ch.C[1]); a.annotate(f'{lab}\n${T[i]:.0f}M', (i, T[i]), (0, 9), textcoords='offset points', ha='center' if i < 13 else 'right', fontsize=8)
    a.set_xticks(range(14)); a.set_xticklabels(q, fontsize=7, rotation=45); a.set_ylim(0, 500); a.set_title('Cash if no loan closes and no share is sold ($M)'); f.tight_layout(); plt.savefig(out/'cash.png'); plt.close()
    f, a = plt.subplots(figsize=(7.4, 3.0)); w = .6; xs = range(4); bot = [0]*4; labs = ['Study', *suf]; sd = dict(nb=254, sc=374, ti=102, re=234)
    for j, (k, lab) in enumerate(SEGS):
        v = [sd[k]]+[z('m_'+k+x) for x in suf.values()]; a.bar(xs, v, bottom=bot, width=w, label=lab, color=(ch.C+['#b8a04c', '#5c7f63'])[j] if j < 2 else ['#c9a227', '#6b8f71'][j-2]); bot = [p+q_ for p, q_ in zip(bot, v)]
    for x, y, e in zip(xs, bot, [666]+[z('m_eb'+x) for x in suf.values()]): a.text(x, y+15, f'sales ${y:.0f}M\nprofit '+(f'${e:.0f}M' if e >= 0 else f'-${-e:.0f}M'), ha='center', fontsize=8)
    a.set_xticks(xs); a.set_xticklabels(labs); a.set_ylim(0, max(bot)*1.25); a.grid(axis='x', visible=False); a.legend(fontsize=8, ncol=2, loc='upper center'); a.set_title("The mine in a full year, in today's money ($M)"); f.tight_layout(); plt.savefig(out/'mine.png'); plt.close()

# ---------------------------------------------------------------- configuration
def config():
    extra_charts(); H, S_ = history(); q = H['Q']['2026-09-30']; date, price = market.close('NB'); assert abs(price-I.S['price']) < 1e-9, 'inputs.py uses another share price than the price file'
    X = {**I.S, **{f'pr{j}': I.PR[j] for j in range(3)}, **{f'{k}{j}': I.R_[k][j] for k in I.R_ for j in range(3)}}; ser = []
    def s(k, lab, u, f, v, why, so=JU): ser.append((k, lab, u, f, v if isinstance(v, dict) else list(v), why, so))
    ext = lambda t: list(t)+[0 if t in I.BUILD else t[-1]]*(11-len(t)); yb, yp = ['35 months from closing, the study\'s own path', '42 months: the study plus the average slip of 20%', '49 months: twice that slip'], ['As the study: 10% of a year, then full', '20% below plan in the first full year, then 95%', 'Never above 80%']
    for j in range(3): s(f'bld{j}', f'Share of the building budget by year after closing, {RESN[j]} (first column = closing year)', '%', 'p', ext(I.BUILD[j]), yb[j], MC)
    for j in range(3): s(f'prd{j}', f'Output against plan by year after closing, {RESN[j]} (last value holds)', '%', 'p', ext(I.PROD[j]), yp[j], MC)
    for k, lab in (('ar', 'Receivables'), ('inv', 'Inventory'), ('oca', 'Other current assets'), ('ap', 'Payables'), ('cl', 'Contract liabilities'), ('ocl', 'Other current liabilities')): s(k+'_pct', lab+' (set in the Tree tabs, or held)', '%', 'p', [0]*11, 'Not a driver')
    s('sbc_pct', 'Stock pay (see the constant; this row is not used)', '%', 'p', [0]*11, 'Not a driver'); s('amort_d', 'Amortization of intangibles', '$m', 'm', [.45]+[.6]*8+[.27, 0], 'About $0.15M a quarter', TENQ); s('cash_yield', 'Interest on cash (set in the Tree tabs)', '%', '0.0%', [X['cy']]*11, 'As the constant', TENQ); s('px_index', 'Share price path (not used)', 'x', 'n2', [1]*11, 'Each case sells shares at its own worth, in the Mine tabs'); s('dep_core_r', 'Wear (set in the Tree tabs)', '%', 'p', [0]*11, 'Not used')
    W = {'prob': ('Probability: which market it is', '%', 'p', 'Count of the independent views on scandium in the 2030s, plus one each: 2 poor, 2 middle, 1 good. Counted on the Odds tab', TR), 'wacc': ('Discount rate', '%', 'p', '10-year Treasury 5.04% plus 7 points. After a 65% loan. One point above the Silex model', 'FMP, 24 December 2026'), 'infl': ('Rise of all prices and costs a year', '%', 'p', 'Inflation only', JU), 'price': ("Today's share price (used only in two what-ifs)", 'US$', 'px', 'Today', 'Price file'),
        'qA': ('Chance the loan is approved by 31 December 2027', '%', 'p', 'Counting rule on the Odds tab gives 34%, and so does the weighted average here. Higher in a good market, because the bank needs firm sales contracts', EXL), 'qB': ('Chance the decision slips to the end of 2029', '%', 'p', '42 months of waiting so far, four missed dates', TENK), 'qL': ('Chance of approval then', '%', 'p', 'Below the first chance: Traxys may have left', TRX), 'fund': ('Chance that an approved loan closes and the mine can be built', '%', 'p', 'Two of three (Molycorp, Thacker Pass; not General Moly), add one to each: 60%', PPTA),
        'capex': ('Building budget, 2027 money', '$m', 'm0', 'Study', TR), 'over0': ('Overrun, as planned', '%', 'p', '25% of 56 projects came in on time and on budget', MC), 'over1': ('Overrun, average', '%', 'p', '63 projects: 25% on average', BD), 'over2': ('Overrun, bad', '%', 'p', 'Large projects that went over: 62% on average', BD), 'pr0': ('Chance of building as planned', '%', 'p', 'The record: 25% of 56 mines', MC), 'pr1': ('Chance of an average building', '%', 'p', 'Set so that the average overrun is 25%', BD), 'pr2': ('Chance of a bad building', '%', 'p', 'As above', BD), 'loan': ('Loan, share of the budget', '%', 'p', 'Letter of support, October 2026. Not on overruns', 'https://www.niocorp.com/exim-reiterates-target-to-finance-approximately-65-of-elk-creek-project-upfront-capex/'), 'rate': ('Interest on the loan', '%', '0.00%', '30-year Treasury 5.43% plus 1 point, as Perpetua', PPTA), 'fee': ('Loan fee, added to the loan', '%', 'p', 'Inferred from Perpetua: 2.9 approved against 2.4 for building', PPTA), 'nrep': ('Yearly loan payments', '#', 'i', '13-year loan', PPTA), 'grace0': ('Years after closing in which interest is added to the loan, as planned', '#', 'i', 'Until the plant runs', JU), 'grace1': ('Same, average', '#', 'i', 'Until the plant runs', JU), 'grace2': ('Same, bad', '#', 'i', 'Until the plant runs', JU),
        'buf': ('Reserve for overruns the lender asks for', '%', 'p', 'Share of the budget, raised at closing', JU), 'minb': ('Minimum cash', '$m', 'm0', 'About a year of head office and permits', JU), 'q_nb': ('Niobium, tonnes a year', 't', 'n0', '65% of 8,095 short tons of ferroniobium', TR), 'p_nb': ('Niobium price', 'US$/kg', 'm', 'US import average 2025 / starting point in the report / study', UNB), 'com_nb': ('Sales cost, niobium', '%', '0.00%', 'thyssenkrupp contract', TRX), 'com': ('Sales cost, other products', '%', '0.0%', 'Traxys agency fee', TRX), 'q_sc': ('Scandium oxide, tonnes a year', 't', 'm', '118 short tons', TR),
        'sc1': ('Scandium: share sold to June 2035', '%', 'p', 'Surplus in 2030 to 2034 in the consultant\'s 2025 table', TR), 'sc2': ('Scandium: share sold after', '%', 'p', 'The same table turns short in 2035', TR), 'p_sc': ('Scandium price', 'US$/kg', 'n0', 'Just above China / reserve price in the report / low point of the consultant\'s June 2026 forecast', TR), 'q_ti': ('Titanium tetrachloride, tonnes a year', 't', 'n0', '59,890 short tons', TR), 's_ti': ('Titanium: share sold', '%', 'p', 'Open US market only 20,000 to 40,000 tonnes', TR), 'p_ti': ('Titanium price', 'US$/kg', 'n2', 'Stand-alone cost / low end of base range / study', TR),
        'q_nd': ('Neodymium and praseodymium, tonnes', 't', 'n0', '672 short tons', TR), 'p_nd': ('Price', 'US$/kg', 'm', 'Near 2025 / delivered to the US 2026 / study', TR), 'q_dy': ('Dysprosium, tonnes', 't', 'm', '67 short tons', TR), 'p_dy': ('Price it falls to', 'US$/kg', 'n0', 'Leaving China / reserve price / halfway between reserve and the US price', TR), 'q_tb': ('Terbium, tonnes', 't', 'm', '17 short tons', TR), 'p_tb': ('Price it falls to', 'US$/kg', 'n0', 'As dysprosium', TR), 'dy0': ('Dysprosium: price today, delivered to the US', 'US$/kg', 'n0', 'Technical report', TR), 'tb0': ('Terbium: price today, delivered to the US', 'US$/kg', 'n0', 'Technical report', TR), 'fade': ('Years from FY27 until dysprosium and terbium reach their end price', '#', 'i', 'FY31 / FY33 / FY36. Judgment on how fast supply outside China grows', JU),
        'ore': ('Ore a year, million short tons', 'Mt', 'n2', 'Study', TR), 'unit': ('Running cost a short ton of ore', 'US$', 'px', 'Study, without the 2% royalty', TR), 'opx0': ('Running cost above study, as planned', '%', 'p', 'As the study', TR), 'opx1': ('Same, average', '%', 'p', '30 mines: 10% above plan', MC), 'opx2': ('Same, bad', '%', 'p', 'Half as much again', MC), 'fix': ('Fixed part of running cost', '%', 'p', 'Judgment', JU), 'roy': ('Royalty on sales less running cost', '%', 'p', 'Study', TR), 'sus': ('Upkeep spending over the life', '$m', 'm0', 'Study', TR), 'clo': ('Closure', '$m', 'm0', 'Study', TR), 'life': ('Years of output', '#', 'i', 'Reserve divided by yearly ore, less the ramp-down', TR), 'ovh': ('Head office a year', '$m', 'm', 'FY2026 general costs were 22.2 with stock pay', TENK), 'wc': ('Stock and unpaid bills, share of sales', '%', 'p', 'About 45 days', JU),
        't_fed': ('Federal tax', '%', 'p', 'Law', TR), 't_st': ('Nebraska tax', '%', '0.00%', 'Study', TR), 'itc': ('Nebraska tax credit', '$m', 'm', 'Study', TR), 'nol': ('US tax losses', '$m', 'm', '10-K', TENK), 'n0': ('Shares before new sales (m)', 'm', 'n2', '146.473 common, 3.516 exchangeable, 1.271 cheap warrants', TENQ), 'staff': ('Staff awards a year', '%', '0.0%', 'FY2026 stock pay was 1.2% of the market value', TENK), 'disc': ('Discount and fees on new shares', '%', 'p', '2025 and 2026 sales cost 5% to 8%', TENK),
        'cash0': ('Cash, 30 September 2026', '$m', 'm', 'Without 1.7 restricted', TENQ), 'cy': ('Interest earned on cash', '%', '0.0%', '3.3% in the September quarter', TENQ), 'w_ret': ('After a refusal: chance that cash is returned or bought', '%', 'p', 'Four cases at half weight, plus one: 3 of 8', 'Precedents and Odds tabs'), 'w_kept': ('Chance that the cash is kept', '%', 'p', 'Berkeley, plus one: 2 of 8. The rest burn it', 'Precedents and Odds tabs'), 'rb': ('Discount from the pay-out back to the refusal', '%', '0.00%', '10-year Treasury. The routes and the spending carry the risk', 'FMP, 24 December 2026'), 'slimq': ('Spending in each of the first two quarters after a refusal', '$m', 'm', 'Head office 5, closing the site and paying off staff 5', JU), 'leanq': ('Spending a quarter after that', '$m', 'm', 'FY2025 costs were 12.0 a year', TENK), 'planq': ('Spending a quarter on a new plan or claim', '$m', 'm', '25 a year. Judgment', JU), 'retc': ('Cost of returning the cash or of a sale', '$m', 'm', 'Judgment', JU), 'nret': ('Quarters until the cash is returned or bought', '#', 'i', 'Leo Lithium 2 to 11 months, Intrepid about 8, here plus the poison pill until 2027', 'Precedents tab'), 'f_plan': ('New plan or claim: what the money spent is worth', 'x', 'n2', 'Gabriel nothing, Sunrise far more. One of two', 'Precedents tab')}
    scal = [(k, v[0], v[1], v[2], list(X[k]) if isinstance(X[k], tuple) else X[k], v[3], v[4]) for k, v in W.items()]; c = lambda k, lab, u, f, v, why, so=JU: scal.append((k, lab, u, f, v, why, so)); assert set(W) == set(X), set(W) ^ set(X)
    c('c', 'Closing: fiscal year column (1 = FY28)', '#', 'i', I.C, 'June 2028. Perpetua needs eight months or more after its yes, and Traxys waits until then', PPTA); c('part', 'Part of that fiscal year left after closing', 'x', 'n2', I.PART, 'As above'); c('spd2', 'Spending a quarter from July 2029 while waiting', '$m', 'm', I.SPEND[-1], 'Judgment'); c('ohq', 'Head office a quarter while waiting', '$m', 'm', 5.0, '20 a year', TENK); c('enq', 'Studies, engineers and lawyers a quarter', '$m', 'm', 2.5, 'Judgment'); c('site0', 'Site spending in the September 2026 quarter', '$m', 'm', I.SITE[0], 'Investing cash flow', TENQ); c('sbcy', 'Stock pay a year (books only; the shares count in the value)', '$m', 'm', 5.0, 'FY2026: 4.4', TENK)
    for k, lab, f, v in (('tax_rate', 'Tax rate (engine line, not used)', 'p', .25), ('tg', 'Terminal growth (cross-check only)', 'p', 0), ('tm', 'Terminal margin (cross-check only)', 'p', 0), ('ronic', 'Return on new capital (cross-check only)', 'p', .12), ('nol0', 'Tax losses (engine line, not used)', 'm', 11.0), ('dep_cogs', 'Wear in cost of goods', 'p', 1), ('am_cogs', 'Amortization in cost of goods', 'p', 0), ('sbc_cogs', 'Stock pay in cost of goods', 'p', 0), ('sbc_rnd', 'Stock pay in studies', 'p', 0), ('min_cash', 'Engine minimum cash (the real one is above)', 'm', 0), ('other_claims', 'Other claims', 'm', 0), ('div_ps', 'Dividends a share (counted in the price path)', 'px', 0)): c(k, lab, 'x', f, v, 'Engine setting')
    for k in ('exit_eb5', 'exit_s5', 'exit_eb10', 'exit_s10'): c(k, 'Exit multiple (not used: a mine ends)', 'x', 'x', 0, 'No multiple. The Mine tabs value every year of ore')
    c('exit_metric', 'Exit metric', 'x', 'i', 2, 'Not used'); c('w_dcf', 'Weight: engine DCF', '%', 'p', 0, 'It blends all outcomes into one path'); c('w_exit', 'Weight: year-5 exit', '%', 'p', 0, 'No multiples'); c('w_cust', 'Weight: company method', '%', 'p', 1, 'The Tree tabs')
    one = lambda k, lab, u='$m', f='m': Row(k, lab, u, f, d='=0', agg=None)
    rows = ['Average of all twelve outcomes, from the Tree tabs', *[one(f'rev_{k}_d', lab+' sales') for k, lab in SEGS], one('cost_op', 'Running costs and royalty'), one('cost_ovh', 'Head office'), one('cost_eng', 'Studies, engineers, lawyers'), one('cost_oth', 'Lost with the plant'), one('capex_core_d', 'Capital spending'), 'Numbers for the memo (first column only)', *[one('z_'+k, k, 'x', 'n2') for k in XK]]
    costs = [('op', 'Running costs and royalty', 'cogs', None, None, 'cost_op'), ('eng', 'Studies, engineers, lawyers', 'rnd', None, None, 'cost_eng'), ('ovh', 'Head office', 'sga', None, None, 'cost_ovh'), ('oth', 'Lost with the plant', 'other', None, None, 'cost_oth')]
    zone = lambda k: lambda m: '+'.join(f"{n}!$D${m.sr['prob']}*{m.TV[n][k]}" for n in CASES); ph = {k: [.1, .3, .6]+[.25]*8 for k, _ in SEGS}
    pe = market.peers(['MP', 'UUUU', 'USAR', 'CRML', 'ALB', 'FCX'])
    return dict(ticker='NB', name='NioCorp Developments', cur='USD', gaap='US GAAP', ppy=4, stub=3, last_actual='2026-09-30', price=round(price, 2), price_date=date, price_src='StockAnalysis daily history (Nasdaq), shared/data/raw/px_NB.json', fy_label=lambda d: f'FY{d:%y}', segments=SEGS, hist=H, sources=S_, xkeys=XK, phasing=ph,
        inputs_note='Fiscal years end on 30 June. The statements carry the average of all twelve outcomes.', ppe_classes=[('core', 'Plant, land and site', 'declining')], debt=[('ln', 'US export bank loan')], globals=[('open_ppe_core', 'Opening plant, land and site', '$m', q['ppe'], 'm', 'Balance sheet 30 September 2026', TENQ), ('open_debt_ln', 'Opening loan', '$m', 0.0, 'm', 'No debt', TENQ)], scalars=scal, series=ser,
        qinputs=[('spd', 'Company spending in the quarter, before interest', '$m', 'm', I.SPEND[:11], 'Plan of $85M to $95M for the 12 months to September 2027, then slower', MERL)], driver_rows=rows, costs=costs,
        shares=dict(basic=[('Common shares, 5 November 2026', 146.472789, '2026-11-05', TENQ), ('Exchangeable shares of the Nebraska unit', 3.516140, '2026-09-30', TENQ)], deal=0,
            options=[('Options, average', 5.039419, 3.64, TENQ), ('Warrants from the 2023 merger (17.52m shares)', 17.52, 11.50, TENQ), ('Warrants to September 2028', .296742, 2.31, TENQ), ('Warrants to November 2029', .974651, 2.07, TENQ), ('Earnout shares, first half', 1.695798, 12.0, TENQ), ('Earnout shares, second half', 1.695798, 15.0, TENQ)], converts=[],
            notes=['Exchangeable shares count once, here. The minority share in the accounts is the same claim.', 'Earnout shares have no strike to pay. They count only above their price, or in a takeover. The Tree tabs add them where the cash is returned or bought.', 'The $1.75 warrants expired in November 2026.', 'All claims at any price: about 173m without the earnout shares.']),
        case_story=STORY, zone_alt=(['Rate 14%', 'Rate 12%', 'Rate 10%'], lambda m: (zone('hi')(m), zone('lo')(m)), 'The range moves the discount rate two points each way. Odds, prices, costs and share sales stay as in each case.'),
        val_note='The scenario value is the average of twelve outcomes, after new shares (weight 100%). The DCF line blends all outcomes into one path and has no weight.', verdict=VERDICT, custom_note='Twelve outcomes by their odds, after new shares, from the Tree tab', custom_value=lambda m, si: f"=MAX(0.01,Tree_{CASES[si]}!$H${OA})",
        extra_tabs=_tabs(),
        reverse=dict(m0=0, m0_why='No sales', s2c=.4, s2c_why='Study: $1.85B of plant for about $0.9B of sales', margins=[.30, .40, .50, .60, .65], verdict=REV_V), peers=pe, comps_note='Listed producers of related metals, fetched 24 December 2026. For context only. I use no multiple: NioCorp has no sales, and a mine runs out. The Precedents tab lists companies in the same position.', comp_gp=0, comp_ebitda=None, comp_src='No sales',
        guidance=[('Spending, 12 months to September 2027', 'FY27/28', 85, 95, None, '{z_spend12@fy0}', 'm', 'Middle of the plan', MERL), ('Sales', 'FY27', None, None, 69.8, '{rev@fy0}', 'm', 'No mine can sell anything this year. One estimate, not usable', 'FMP'), ('Sales', 'FY31', None, None, 412.5, '{rev@fy4}', 'm', 'Mine is after all odds. Built as planned, the first sales come in FY31, 10% of a full year', 'FMP'), ('Earnings per share', 'FY27', None, None, -.14, '{ni@fy0}/150.3', 'n2', 'Mine includes the paper gain of the September quarter', 'FMP')],
        unit_econ=[('Sales, average of outcomes', 'm', '{rev}'), ('Cash', 'm', '{cash}'), ('Loan', 'm', '{debt}'), ('Shares (m)', 'm', '{sh}')], hist_kpis=[('k_opex', 'Operating costs', 'm'), ('k_used', 'Cash used, operations and investing', 'm'), ('k_ps', 'Cash a common share, US$', 'px')],
        summary_notes=['Read the Outcomes tab first, then Odds.', 'Assumptions live in inputs.py. After a change there, run sensitivity.py, then build.py twice, then independent_check.py.'])
def _tabs():
    """Tree tabs need the Mine tabs' cells and the other way round. The Mine tabs come first, because they only need fixed rows of the Tree tabs."""
    o = {'Outcomes': stub}
    for i, n in enumerate(CASES): o[f'Mine_{n}'] = mine_tab(i)
    for i, n in enumerate(CASES): o[f'Tree_{n}'] = tree_tab(i)
    o['Odds'] = linked; o['Study'] = study; o['Growth'] = growth; o['Precedents'] = cases_tab; o['WhatIf'] = whatif; o['Hist8'] = hist8; o['MemoNumbers'] = memo_keys; return o
def stub(m, ws): pass
def linked(m, ws): hook(m, m.sheets['Outcomes']); odds(m, m.sheets['Odds'])
STORY = {
 'Bear': 'Bear (37.5%): a poor market. Scandium sells at $1,000 a kilogram and only 40% of it finds a buyer. Even on budget the mine is worth nothing after its loan, so nobody pays for it. Holders have the cash, less what is spent while waiting.',
 'Base': 'Base (37.5%): a middle market. Scandium at $1,966, three quarters sold. If all went as planned the mine would be worth something, but at the average overrun it is not. So nobody pays for it, and holders have the cash that is left.',
 'Bull': 'Bull (25%): a good market. Scandium at $2,900, all of it sold from July 2035. The mine is worth building. A quarter of the time it goes as planned, mostly it costs 25% more, and one time in six it costs 62% more.'}
VERDICT = 'Avoid. The cash is worth more than the price today, but it is being spent, and the mine is worth building only in a good market. Look again when the loan is decided.'
REV_V = ['This tab does not suit a company with no sales. It starts from zero, so it cannot give an answer.', 'The Odds tab asks the better question: how likely must the good outcome be before the price is fair?', '']
