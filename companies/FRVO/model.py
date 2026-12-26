"""Fervo Energy (FRVO) model configuration. US$ millions. A power-plant builder: every statement line comes from five project groups
(megawatts, hours, price, cooling, redrilling, build cost, debt, tax credits). Sources: data/research.md, data/processed/facts.csv, data/raw/*."""
import csv, json, re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]/'shared/scripts'))
from modelkit import CASES, L, F, Row
import market
RAWC = HERE/'data/raw'
FACT = {r['id']: r for r in csv.DictReader(open(HERE/'data/processed/facts.csv'))}
fv = lambda k: float(FACT[k]['value'])
S = 'https://www.sec.gov/Archives/edgar/data/1853868/'
Q3 = S+'000162828026072482/frvo-20260930.htm'; PR3 = S+'000162828026071911/exhibit991earningsrelease1.htm'; P424 = S+'000162828026034849/fervoenergy-424b4.htm'
DRS = S+'000162827926000385/filename1.htm'; GOOG = S+'000162828026059707/frvo-20260826.htm'; DOE = S+'000162828026079475/frvo-20261216.htm'
GRAN = S+'000162828026025821/exhibit1016-sx1.htm'; HOLD = S+'000162828026025821/exhibit1013-sx1.htm'; INTM = S+'000162828026025821/exhibit1014-sx1.htm'
CALL3 = 'https://www.fool.com/earnings/call-transcripts/2026/11/09/fervo-energy-frvo-q3-2026-earnings-call-transcript/'; CALL2 = 'https://www.fool.com/earnings/call-transcripts/2026/08/19/fervo-energy-frvo-q2-2026-earnings-call-transcript/'
IRP = 'https://www.nvenergy.com/publish/content/dam/nvenergy/brochures_arch/about-nvenergy/rates-regulatory/recent-regulatory-filings/irp/IRP-Volume-26.pdf'
NDOM = 'https://www.arcgis.com/sharing/rest/content/items/dcccb7e35aee4885aa4e2aed84b505cf/data'; FERCHO = 'https://pangea.stanford.edu/ERE/pdf/IGAstandard/SGW/2025/Fercho.pdf'
LAZ = 'https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf'; ORMQ = 'https://www.sec.gov/Archives/edgar/data/0001296445/000143774926034968/ex_1038582.htm'
SA = 'https://stockanalysis.com/stocks/frvo/financials/ (S&P data), saved in data/raw/sa_fin_*.html'; XB = 'https://data.sec.gov/api/xbrl/companyfacts/CIK0001853868.json'; JUDG = 'Judgment'
PJ = [('p1', 'Cape blocks 1-3'), ('gg', 'Cape for Google, 396 MW'), ('cor', 'Corsac, Nevada'), ('ca', 'Late or unclear contracts'), ('nx', 'Plants not yet signed')]
KS = [k for k, _ in PJ]

# ------------------------------------------------------------------ history
def history():
    U = json.load(open(market.RAW/'facts_FRVO.json'))['facts']['us-gaap']
    def flow(tag, s, e):
        for r in reversed(U.get(tag, {}).get('units', {}).get('USD', [])):
            if r.get('start') == s and r['end'] == e: return r['val']/1e6
    def ytd(tag, q, y):  # quarter from year-to-date totals
        ends = [f'{y}-03-31', f'{y}-06-30', f'{y}-09-30']; a = flow(tag, f'{y}-01-01', ends[q-1]); b = flow(tag, f'{y}-01-01', ends[q-2]) if q > 1 else 0
        return (a or 0)-(b or 0)
    Q = {}; e_ = {1: '03-31', 2: '06-30', 3: '09-30'}
    def pack(rev, om, rnd, ga, lease, da, op, ie, pbt, tax, sbc, shw, cfo, cx, cff, eq, dc):
        return dict(seg_p1=rev, seg_gg=0.0, seg_cor=0.0, seg_ca=0.0, seg_nx=0.0, rev=rev, cogs=om+da, rnd=rnd, sga=ga+lease, other_opex=0.0, ebit_rep=op, int_exp=ie, int_inc=pbt-op+ie, tax=tax, ni_rep=pbt-tax, da=da, sbc=sbc, shares_wtd=shw,
                    cfo=cfo, capex=cx, acq=0.0, cfi_oth=0.0, equity_iss=eq, cff_oth=cff-eq, fx=0.0, dcash_rep=dc)
    for y in (2025, 2026):
        for q in (1, 2, 3):
            g = lambda t: ytd(t, q, y); rev, om, ga, ls, da, op = (g(t) for t in ('Revenues', 'CostOfRevenue', 'GeneralAndAdministrativeExpense', 'OperatingLeaseCost', 'DepreciationDepletionAndAmortization', 'OperatingIncomeLoss'))
            rnd = rev-om-ga-ls-da-op  # research cost net of grants: the one line not tagged; ties to the filing's (0.711) and 0.287 nine-month totals
            sh = [r['val']/1e6 for r in U['WeightedAverageNumberOfDilutedSharesOutstanding']['units']['shares'] if r['end'] == f'{y}-{e_[q]}' and r.get('start') in (f'{y}-{ {1: "01", 2: "04", 3: "07"}[q]}-01',)][-1]
            eq = g('ProceedsFromIssuanceOfCommonStock')+g('ProceedsFromIssuanceInitialPublicOffering')+g('ProceedsFromWarrantExercises')-g('PaymentsForRepurchaseOfCommonStock')-g('PaymentsOfStockIssuanceCosts')
            Q[f'{y}-{e_[q]}'] = pack(rev, om, rnd, ga, ls, da, op, g('InterestExpenseNonoperating'), g('IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest'), g('IncomeTaxExpenseBenefit'), g('ShareBasedCompensation'), sh,
                g('NetCashProvidedByUsedInOperatingActivities'), g('PaymentsToAcquireProductiveAssets'), g('NetCashProvidedByUsedInFinancingActivities'), eq, g('CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalentsPeriodIncreaseDecreaseIncludingExchangeRateEffect'))
    # annual: prospectus summary table (thousands); stock comp and financing detail for 2024 from S&P data
    A = {'2024-12-31': pack(.199, .380, -.097, 34.735, 6.895, .124, -41.838, .766, -41.054, .056, 1.37, 12.438, -54.748, 178.693, 403.754, .07+366.6, 170.313),
         '2025-12-31': pack(.138, .388, -.133, 38.718, 9.681, .290, -48.806, 8.406, -57.787, .001, 2.665, 12.462, -31.757, 465.659, 765.824, .49-1.943+462.0, 268.408)}
    f, n = A['2025-12-31'], [Q[f'2025-{e_[i]}'] for i in (1, 2, 3)]
    Q['2025-12-31'] = {k: (v if k == 'shares_wtd' else v-sum(x[k] for x in n)) for k, v in f.items()}
    # balance sheets. 'debt' = bank and project debt + accrued construction bills + partners' stakes (all three are claims ahead of shareholders)
    def bs(cash, ar, oca, ppe, onca, ap, ocl, bank, acc, part, oncl, eq, tot): return dict(cash=cash, ar=ar, inv=0.0, oca=oca, ppe=ppe, intang=0.0, goodwill=0.0, onca=onca, assets_rep=tot, ap=ap, cl=0.0, ocl=ocl, debt=bank+acc+part, oncl=oncl, equity=eq, k_bank=bank, k_acc=acc, k_part=part)
    b26 = bs(1916.477+11.0, 9.504, 21.367, 1491.721, 106.600+29.911+17.696+34.271, 19.461, 11.061, 18.686+282.923, 163.765, 106.408+113.045, 32.154+97.546+2.821, 2790.677, 3638.547)
    b25 = bs(461.836+6.0, 10.580, 9.714, 793.234, 58.713+15.234+9.857, 10.789, 16.997, 172.837, 119.303, 102.586+77.344, 4.822+72.639+11.407, 1022.942-246.498, 1365.168)
    pit = lambda tag, e: next((r['val']/1e6 for r in reversed(U[tag]['units']['USD']) if r['end'] == e and not r.get('start')), 0) if tag in U else 0
    def bq(e):  # quarter-end balance sheet from the tagged filing; plant is total assets less every other tagged line
        g = lambda x: pit(x, e); rc = g('RestrictedCashNoncurrent'); cash = g('CashAndCashEquivalentsAtCarryingValue'); ar = g('GovernmentAssistanceAmountCumulativeCurrent'); on = g('OperatingLeaseRightOfUseAsset')+g('DepositsAssetsNoncurrent')+g('OtherAssetsNoncurrent')
        return bs(cash+rc, ar, g('AssetsCurrent')-cash-ar, g('Assets')-g('AssetsCurrent')-rc-on, on, g('AccountsPayableOtherCurrent'), g('LiabilitiesCurrent')-g('AccountsPayableOtherCurrent')-g('LongTermDebtCurrent')-g('ConstructionPayableCurrent')-g('OperatingLeaseLiabilityCurrent'), g('LongTermDebtNoncurrent')+g('LongTermDebtCurrent'),
                  g('ConstructionPayableCurrent'), g('RedeemableNoncontrollingInterestEquityCarryingAmount'), g('Liabilities')-g('LiabilitiesCurrent')-g('LongTermDebtNoncurrent')+g('OperatingLeaseLiabilityCurrent'), g('StockholdersEquity')+g('TemporaryEquityCarryingAmountAttributableToParent'), g('Assets'))
    Q['2026-03-31'].update(bq('2026-03-31')); Q['2026-06-30'].update(bq('2026-06-30'))
    # 2024: S&P groups leases with plant (285.37) and accrued capex with other liabilities (22.87): kept as published
    b24 = bs(199.428, 3.95, 7.92, 285.37, 531.30-199.428-3.95-7.92-285.37, 35.04, 5.51+1.48, 39.02, 22.87, 0.0, 1.93+40.85+.30-.01, 561.5-177.2, 531.30)
    # third-decimal rounding goes to other long-term assets / liabilities
    for b in (b26, b25, b24):
        b['onca'] += b['assets_rep']-sum(b[k] for k in ('cash', 'ar', 'oca', 'ppe', 'onca')); b['oncl'] += b['assets_rep']-sum(b[k] for k in ('ap', 'ocl', 'debt', 'oncl', 'equity'))
    A['2024-12-31'].update(b24); A['2025-12-31'].update(b25); Q['2025-12-31'].update(b25); Q['2026-09-30'].update(b26)
    src = []
    for e, o in Q.items():
        for k, tag in (('rev', 'Revenues'), ('ebit_rep', 'OperatingIncomeLoss'), ('ni_rep', 'pretax less IncomeTaxExpenseBenefit (includes partners\' share)'), ('capex', 'PaymentsToAcquireProductiveAssets'), ('cfo', 'NetCashProvidedByUsedInOperatingActivities'), ('sbc', 'ShareBasedCompensation'), ('int_exp', 'InterestExpenseNonoperating')):
            src.append((k, 'Q', e, round(o[k]*1e6), tag+(' (year less nine months)' if e == '2025-12-31' else ' (quarter = difference of year-to-date totals)'), '10-Q' if e != '2025-12-31' else '424B4 less 10-Q', XB, '2026-12-24'))
    for e, o in A.items():
        for k in ('rev', 'cogs', 'rnd', 'sga', 'ebit_rep', 'int_exp', 'tax', 'ni_rep', 'cfo', 'capex'): src.append((k, 'A', e, round(o[k]*1e6), 'Summary Consolidated Financial and Other Data', '424B4', P424, '2026-05-14'))
        src.append(('sbc', 'A', e, round(o['sbc']*1e6), 'Stock-Based Compensation', 'S&P data', SA, '2026-12-24')); src.append(('balance sheet', 'A', e, round(o['assets_rep']*1e6), 'Total assets', '10-Q comparative' if '2025' in e else 'S&P data', Q3 if '2025' in e else SA, '2026-12-24'))
    src += [('balance sheet', 'Q', e, round(Q[e]['assets_rep']*1e6), 'All tagged balance sheet lines; plant is the remainder', '10-Q', XB, '2026-12-24') for e in ('2026-03-31', '2026-06-30')]; src.append(('balance sheet', 'Q', '2026-09-30', 3638547000, 'All balance sheet lines read from the filing', '10-Q', Q3, '2026-11-10'))
    for k, r in FACT.items():
        if not k.startswith('ndom'): src.append((r['description'], '', r['period_or_asof'], r['value']+' '+r['unit'], k, r['type'], r['source_url'], '2026-12-24'))
    return {'A': A, 'Q': Q}, src

# ------------------------------------------------------------------ project cash flows, 40 years, all three cases
NAVR = {n: 6+i for i, n in enumerate(CASES)}   # fixed row of each case in the summary block of the Projects tab
def projects(m, ws):
    m.title('Projects', 'Project cash flows to 2065 and value by project', 'Years to FY36 come straight from each case sheet. After that no new plants are added: the fleet runs to the end of its life. Interest while building is left out here, because the discount rate already pays the lender. Each group has its own discount rate, because a running plant with a signed buyer is safer than a plant with no site or buyer.')
    G = m.G; Y0 = 2026; NY = 40; C0 = 5; col = lambda i: L(C0+i); valq = G['valdate']
    m.head(ws, 5, ['Value today, $m', *[lab for _, lab in PJ], 'Overheads and land', 'Cash', 'Debt, bills and partners', 'Other claims', 'Equity value', 'Per share', 'Worth of new and late plants, per share', 'Everything after FY36 (plants run to the end, no new ones), value at the end of FY36'])
    r = 12; m.sec(ws, r, 'Value created per megawatt (project value above, plus or minus what is still to be spent, per MW)', 8); r += 1; m.head(ws, r, ['Case', *[lab for _, lab in PJ]]); PM = {n: r+1+i for i, n in enumerate(CASES)}
    r = 18; m.sec(ws, r, 'Return on each group before debt and tax-free overheads (yearly, on money still to be spent; blank if nothing is left to spend or it never pays back)', 8); r += 1; m.head(ws, r, ['Case', *[lab for _, lab in PJ]]); IR = {n: r+1+i for i, n in enumerate(CASES)}
    r = 25; m.CELL = {}
    for n in CASES:
        P = m.pos; X = lambda k, i: f"{n}!{L(m.col['fy', i])}{P[k]}"; s = lambda k: f'{n}!$D${m.sr[k]}'
        m.sec(ws, r, f'{n} case', C0+NY-1); r += 1; m.head(ws, r, ['Line', 'Unit', 'Total', 'Present value']); 
        for i in range(NY): m.head(ws, r, [f'FY{Y0+i-2000}'], C0+i)
        hd = r; r += 1; yr = r; m.put(ws, r, 1, 'Calendar year')
        for i in range(NY): m.put(ws, r, C0+i, Y0+i, 'i')
        r += 1; tr = r; m.put(ws, r, 1, 'Years from today (middle of the period)')
        for i in range(NY): m.put(ws, r, C0+i, f"=MAX(0,(DATE({col(i)}{yr},{'11,15' if i == 0 else '7,1'})-{valq})/365)", '0.00')
        npv = {}
        for k, lab in PJ:
            r += 1; m.put(ws, r, 1, f'{lab}', bold=True); rr = {}
            r += 1; m.put(ws, r, 1, '   Average opening year'); m.put(ws, r, 4, f"=IFERROR(SUMPRODUCT({X('add_'+k,0)}:{X('add_'+k,10).split('!')[1]},{col(0)}{yr}:{col(10)}{yr})/SUM({X('add_'+k,0)}:{X('add_'+k,10).split('!')[1]}),2027)", '0.0'); av = f'$D${r}'
            r += 1; m.put(ws, r, 1, '   Discount rate'); m.put(ws, r, 4, f"={s('dr_'+k)}", 'p'); dr = f'$D${r}'
            def line(key, label, unit, f, fmt='m'):
                nonlocal r; r += 1; rr[key] = r; m.put(ws, r, 1, '   '+label); m.put(ws, r, 2, unit)
                for i in range(NY): m.put(ws, r, C0+i, f(i), fmt)
            c_ = lambda key, i: f'{col(i)}{rr[key]}'; Yc = lambda i: f'{col(i)}${yr}'
            # each opening year retires after its own 30 years: spread evenly over the four years around the average for groups opened over time
            line('mw', 'Megawatts running, average', 'MW', lambda i: f"={X('mwa_'+k,i)}" if i < 11 else f"={X('mwe_'+k,10)}*MAX(0,MIN(1,({av}+{s('life')}+2-{Yc(i)})/4))", 'm0')
            line('p', 'Price', '$/MWh', lambda i: f"={X('pr_'+k,i)}" if i < 11 else f"=IF({Yc(i)}<{av}+15,{X('pr_'+k,10)},{s('pr_after')}*1.02^({Yc(i)}-2026))", 'n2')
            line('rev', 'Revenue', '$m', lambda i: f"={X('rev_'+k+'_d',i)}" if i < 11 else f"={c_('mw',i)}*8.76*{s('cf')}*{X('out_1' if k == 'p1' else 'out_2',10)}*{c_('p',i)}/1000")
            line('om', 'Running cost', '$m', lambda i: f"={X('om_'+k,i)}" if i < 11 else f"={c_('mw',i)}*{s('om')}*(1+{s('om_g')})^({Yc(i)}-2026)/1000")
            line('ptc', 'Tax credits sold', '$m', lambda i: f"={X('tc_'+k,i)}" if i < 11 else f"=IF({Yc(i)}<{av}+10,{X('mwe_'+k,10)}*8.76*{s('cf')}*{X('out_1' if k == 'p1' else 'out_2',10)}*{X('ptc',10)}*1.02^({Yc(i)}-2036)*{s('ptc_sale')}/1000,0)")
            line('mk', 'Replacement wells', '$m', lambda i: f"={X('mk_'+k,i)}" if i < 11 else f"=IF({Yc(i)}>{av}+{s('life')}-4,0,{c_('mw',i)}*{X('dec',10)}*{X('wcost',10)}/1000)")
            line('cx', 'Build cost, less investment credit and interest while building', '$m', lambda i: (f"={X('cb_'+k,i)}"+(f"-{X('itc',i)}" if k == 'p1' else f"-{X('idc_'+k,i)}")) if i < 11 else '=0')
            line('pool', 'Tax write-offs left', '$m', lambda i: (f"={s('pool_p1') if k == 'p1' else s('gg_spent') if k == 'gg' else '0'}" if i == 0 else f"={col(i-1)}{r}-{col(i-1)}{r+1}")+f"+{c_('cx',i)}+{c_('mk',i)}")
            line('use', 'Write-offs used', '$m', lambda i: f"=MIN({c_('pool',i)},{s('nol_lim')}*MAX(0,{c_('rev',i)}-{c_('om',i)}))")
            line('tax', 'Tax', '$m', lambda i: f"={s('tax_rate')}*(MAX(0,{c_('rev',i)}-{c_('om',i)})-{c_('use',i)})")
            line('fcf', 'Cash flow before debt', '$m', lambda i: f"={c_('rev',i)}-{c_('om',i)}+{c_('ptc',i)}-{c_('mk',i)}-{c_('cx',i)}-{c_('tax',i)}")
            f = rr['fcf']; m.put(ws, f, 3, f'=SUM({col(0)}{f}:{col(NY-1)}{f})', 'm0'); m.put(ws, f, 4, f'=SUMPRODUCT({col(0)}{f}:{col(NY-1)}{f},(1+{dr})^(-{col(0)}{tr}:{col(NY-1)}{tr}))', 'm0', bold=True); npv[k] = f'D{f}'
            m.CELL[n, k] = dict(rr, yr=yr, tr=tr, av=av)
            j = 2+KS.index(k); mwt = f"{X('mwe_'+k,10)}"; m.put(ws, PM[n], j, f"=IF({mwt}>0,{npv[k]}/{mwt},0)", 'n2')
            m.put(ws, IR[n], j, f'=IFERROR(IF({mwt}>0,IRR({col(0)}{f}:{col(NY-1)}{f},0.1),""),"")' if k != 'p1' else '=""', 'p')
        m.put(ws, PM[n], 1, n); m.put(ws, IR[n], 1, n)
        r += 2; m.put(ws, r, 1, 'Overheads and land, less the tax they save', bold=True); ov = r
        for i in range(NY): m.put(ws, r, C0+i, f"={X('ga',i)}+{X('sbc_usd',i)}+{X('devx',i)}-MIN({s('tax_rate')}*({X('ga',i)}+{X('sbc_usd',i)}),{'+'.join(col(i)+str(m.CELL[n,k]['tax']) for k in KS)})" if i < 11 else f"=({X('ga',10)}+{X('sbc_usd',10)})*{s('ga_run')}*1.02^({Yc(i)}-2036)*(1-{s('tax_rate')})*({col(i)}{m.CELL[n,'gg']['mw']}+{col(i)}{m.CELL[n,'nx']['mw']}>0)", 'm')
        m.put(ws, r, 4, f"=-SUMPRODUCT({col(0)}{r}:{col(NY-1)}{r},(1+{s('wacc')})^(-{col(0)}{tr}:{col(NY-1)}{tr}))", 'm0', bold=True)
        R = NAVR[n]; m.put(ws, R, 1, n, bold=True)
        for j, k in enumerate(KS): m.put(ws, R, 2+j, '='+npv[k], 'm0')
        m.put(ws, R, 7, f'=D{ov}', 'm0'); m.put(ws, R, 8, '='+m.val(n, 'cash0'), 'm0'); m.put(ws, R, 9, '='+m.val(n, 'debt0'), 'm0'); m.put(ws, R, 10, '='+m.val(n, 'oth'), 'm0'); m.put(ws, R, 11, f'=SUM(B{R}:J{R})', 'm0', bold=True)
        m.put(ws, R, 12, f"=MAX(0.01,K{R}/{m.named['sh_fd']})", 'px', bold=True); m.put(ws, R, 13, f"=SUM(D{R}:F{R})/{m.named['sh_fd']}", 'px')
        aft = lambda rw: f"SUMPRODUCT({col(11)}{rw}:{col(NY-1)}{rw},(1+{s('wacc')})^(-({col(11)}{yr}:{col(NY-1)}{yr}-2036.5)))"
        m.put(ws, R, 14, '='+'+'.join(aft(m.CELL[n,k]['fcf']) for k in KS)+'-'+aft(ov), 'm0')
        r += 2
    m.put(ws, 10, 1, 'Shares are the diluted count at today\'s price. Plants opened after FY36 are left out here and counted in the company-wide cash flow method instead.', italic=True)
    ws.column_dimensions['A'].width = 44
    for i in range(2, 15): ws.column_dimensions[L(i)].width = 15
    ws.freeze_panes = 'B6'
    patch(m)

def patch(m):
    """Live links from Inputs to driver rows (debt follows construction, stock comp in dollars, depreciation by asset life, exit multiple built from its parts)."""
    ws = m.sheets['Inputs']
    for k, row in (('draw_go', 'dr_go'), ('repay_go', 'rp_go'), ('draw_nx', 'dr_nx'), ('repay_nx', 'rp_nx'), ('sbc_pct', 'sbc_lnk'), ('dep_plant_r', 'dp_lnk'), ('dep_well_r', 'dw_lnk')):
        for i, n in enumerate(CASES):
            for y in range(m.Y): m.put(ws, m.I[k]+i, 5+y, f"={n}!{L(m.col['fy', y])}{m.pos[row]}", 'p' if k == 'sbc_pct' else 'm')
    for i, n in enumerate(CASES):  # the engine capitalises one year's profit for ever, which charges for replacing young plants at once and drops credits still owed. This margin makes it return the value of the fleet's own cash flows after FY36
        s = lambda q: f'{n}!$D${m.sr[q]}'; T = L(m.lastcol); K = '{'+','.join(str(j) for j in range(1, 21))+'}'
        unit = '('+m.fade_sum('1', s('wacc'), s('tg'), s('wacc'), m.val(n, 'd'), m.G['fade'], K)+'+'+m.fade_tv('1', s('wacc'), s('tg'), s('wacc'), m.val(n, 'd'), m.G['fade'])+')'  # growth that earns only the discount rate adds nothing
        m.put(ws, m.S['tm'], 5+i, f"=Projects!$N${NAVR[n]}/({unit}*{n}!{T}{m.pos['rev']}*(1-{s('tax_rate')}))", 'p')
        m.checks.append((f'{n}: terminal margin gives back the value of the plants after FY36', f"=ABS({s('tm')}*{n}!{T}{m.pos['rev']}*(1-{s('tax_rate')})*{unit}-Projects!$N${NAVR[n]})<1"))
        X = lambda q, y: f"{n}!{L(m.col['fy', y])}{m.pos[q]}"; s = lambda q: f'{n}!$D${m.sr[q]}'
        m.put(ws, m.S['exit_eb5'], 5+i, f"=({s('mx_op5')}*({X('ebitda_adj',5)}-{X('sbc',5)}-{X('ptc_d',5)}+{X('rr_d',5)})+{s('mx_tc5')}*({X('ptc_d',5)}+{X('rr_tc',5)})+{X('cip',5)})/{X('ebitda_adj',5)}", 'x')
        m.put(ws, m.S['exit_eb10'], 5+i, f"=Projects!$N${NAVR[n]}/{X('ebitda_adj',10)}", 'x')
        # build cost follows megawatts: 10% two years before opening, 45% the year before, 45% in the opening year
        fy = lambda q, y: X(q, y) if y < m.Y else '0'
        for k in ('cor', 'ca', 'nx'):
            for y in range(m.Y): m.put(ws, m.I['st_'+k]+i, 5+y, f"=0.45*{fy('add_'+k,y)}+0.45*{fy('add_'+k,y+1)}+0.1*{fy('add_'+k,y+2)}", 'n0')
            m.checks.append((f'{n}: every MW opened is paid for, and nothing else: {dict(PJ)[k]}', f"=ABS(SUM({X('st_'+k,0)}:{X('st_'+k,10).split('!')[1]})-SUM({X('add_'+k,0)}:{X('add_'+k,10).split('!')[1]}))<0.01"))
        m.put(ws, m.S['gg_mw'], 5+i, f"=SUM({X('add_gg',0)}:{X('add_gg',10).split('!')[1]})", 'n0')
        # company-wide cash flow before debt: add back the interest that sits inside build cost
        cs = m.sheets[n]; u = m.pos['ufcf']
        for kd, N in (('fq', m.nq), ('fy', m.Y)):
            for j in range(N):
                if kd == 'fy' and j < 3: continue   # FY26 to FY28 add up their quarters
                y = j if kd == 'fy' else 0 if j == 0 else 1+(j-1)//4; cell = cs.cell(u, m.col[kd, j]); cell.value = f"{cell.value}+{X('idc_d',y).split('!')[1]}"+('/4' if kd == 'fq' and j else '')
        S_ = lambda q: f"(SUM({n}!{L(m.col['fq',0])}{m.pos[q]}:{L(m.col['fq',m.nq-1])}{m.pos[q]})+SUM({n}!{L(m.col['fy',3])}{m.pos[q]}:{L(m.lastcol)}{m.pos[q]}))"
        m.checks.append((f'{n}: interest while building is added back once', f"=ABS({S_('ufcf')}-{S_('ebit')}+{S_('tax_u')}-{S_('da')}+{S_('capex')}+{S_('dnwc')}-SUM({n}!{L(m.col['fy',0])}{m.pos['idc_d']}:{L(m.lastcol)}{m.pos['idc_d']}))<0.5"))
        m.checks.append((f'{n}: plants under construction never negative', f"=MIN({n}!{L(m.col['fy',0])}{m.pos['cip']}:{L(m.lastcol)}{m.pos['cip']})>=-0.5"))
        m.checks.append((f'{n}: Google build spending shares sum to 100%', f"=ABS(SUM({n}!{L(m.col['fy',0])}{m.pos['sp_gg']}:{L(m.lastcol)}{m.pos['sp_gg']})-1)<0.001"))
        m.checks.append((f'{n}: project cash flow revenue ties to the income statement in FY31', f"=ABS({'+'.join('Projects!'+L(10)+str(m.CELL[n,k]['rev']) for k in KS)}-{n}!{L(m.col['fy',5])}{m.pos['rev']})<0.01"))

def nav_value(m, si): return f'=Projects!$L${NAVR[CASES[si]]}'

def block_returns(m, ws):
    m.title('BlockReturns', 'What one new kilowatt earns', 'Before company overheads and tax. Change the yellow cells. Thirty years, running cost grows with inflation, tax credits for ten years, price fixed for 15 years and then at the assumed later price.')
    s = lambda k: f'Base!$D${m.sr[k]}'; it = [('Price, $/MWh', '=Base!'+L(m.col['fy', 5])+str(m.pos['pr_nx']), 'n2'), ('Hours run, share of the year', '='+s('cf'), 'p'), ('Running cost, $/kW a year (2026)', '='+s('om'), 'n0'), ('Running cost growth', '='+s('om_g'), 'p'), ('Tax credit, $/MWh, after sale discount', 30.4, 'n2'), ('Price after year 15, $/MWh in 2026 money', '='+s('pr_after'), 'n2'), ('Drilling share of build cost', .5, 'p')]
    for i, (a, b, f) in enumerate(it): m.put(ws, 4+i, 1, a); m.put(ws, 4+i, 2, b, f, None if isinstance(b, str) else '0000FF', fill=__import__('modelkit').KEYF)
    m.put(ws, 8, 3, 'Production credit $31/MWh growing about 2% a year for a 2031 opening, sold at 91 cents: 31 x 1.02^5 x 0.91 = 31.1; rounded down for rounding rules', italic=True)
    r = 13; m.sec(ws, r, 'Yearly return by build cost (down) and share of output lost to cooling each year, made good by new wells (across)', 8); hr = r+1
    decs = [.01, .025, .045, .08, .12]; costs = [7000, 6000, 5500, 4500, 3500, 3000]; m.head(ws, hr, ['Build cost, $ per kW', *decs], fmt='0.0%')
    base = 30; k = 0; m.put(ws, base-2, 1, 'Cash flows behind the table ($ per kW)', bold=True); m.head(ws, base-1, ['Cost, cooling', 'Cost', 'Cooling', 'Return', *range(0, 31)])
    m.grid = {}
    for i, c in enumerate(costs):
        m.put(ws, hr+1+i, 1, c, 'n0', '0000FF', bold=True)
        for j, d in enumerate(decs):
            q = base+k; k += 1; m.put(ws, q, 2, f'=$A${hr+1+i}', 'n0'); m.put(ws, q, 3, f'={L(2+j)}${hr}', 'p'); m.put(ws, q, 5, f'=-B{q}', 'n0')
            for y in range(1, 31):
                pr = f"IF({y}<=15,$B$4,$B$9*1.02^({y}+5))"; m.put(ws, q, 5+y, f"=8.76*$B$5*({pr}+IF({y}<=10,$B$8,0))-$B$6*(1+$B$7)^({y}+5)-IF(AND({y}>2,{y}<27),$C{q}*$B{q}*$B$10*0.85,0)", 'n0')
            m.put(ws, q, 4, f'=IFERROR(IRR(E{q}:{L(35)}{q},0.08),-0.99)', 'p'); m.put(ws, hr+1+i, 2+j, f'=D{q}', 'p'); m.grid[c, d] = f'{L(2+j)}{hr+1+i}'
    m.put(ws, hr+8, 1, 'Replacement wells cost 85% of the original drilling share: later wells are cheaper and pads, pipes and lines already exist. Starts in year 3, stops in year 26.', italic=True)
    # federal loan or bank loan
    r = base+k+2; m.sec(ws, r, 'Google 400 in the base case: what shareholders put in and earn, by lender', 8); r += 1; m.head(ws, r, ['Lender', 'Loan, $m', 'Rate', 'Shareholders fund, $m', 'Yearly loan payment', 'Cash after payment, year 2', 'Cover (cash before payment / payment)', 'Yearly return on shareholders\' money'])
    X = lambda q, y: f"Base!{L(m.col['fy', y])}{m.pos[q]}"; tot = f"{s('c_gg')}*396/1000"; m.loan = {}
    for lab, ln, rt, why in (('Federal loan closes', fv('doe_400_cost')+fv('doe_400_idc'), .0565, 'Costs plus interest while building. My estimate: Treasuries near 5.1% (the ten-year is 5.03%) plus 0.525%'), ('Bank loan at 65% of cost', f'=0.65*{tot}', .072, 'Management aims for about 70%. SOFR near 4.3% plus about 2.9%'), ('Cautious bank loan at 45% of cost', f'=0.45*{tot}', .08, 'If decline in Utah worries lenders'), ('No loan', 0, 0, 'No loan, so no interest while building: $6,000 per kW')):
        r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 2, ln, 'n0', '0000FF' if not isinstance(ln, str) else None); m.put(ws, r, 3, rt, 'p', '0000FF'); m.put(ws, r, 4, f'={tot}-B{r}'+(f"-{s('idc_kw')}*396/1000" if lab == 'No loan' else ''), 'n0'); m.put(ws, r, 5, f'=IF(B{r}>0,-PMT(C{r},15,B{r}),0)', 'n0')
        cf = r+8; m.put(ws, cf, 1, f'   cash flow: {lab}'); m.put(ws, cf, 5, f'=-D{r}', 'n0')
        c = m.CELL['Base', 'gg']; 
        for y in range(1, 31): cc = L(5+3+y); m.put(ws, cf, 5+y, f"=Projects!{cc}{c['rev']}-Projects!{cc}{c['om']}+Projects!{cc}{c['ptc']}-Projects!{cc}{c['mk']}-IF({y}<=15,E{r},0)", 'n0')
        m.put(ws, r, 6, f'=G{cf}', 'n0'); m.put(ws, r, 7, f'=IF(E{r}>0,(G{cf}+E{r})/E{r},0)', 'x'); m.put(ws, r, 8, f'=IFERROR(IRR(E{cf}:{L(35)}{cf},0.1),-0.99)', 'p', bold=True); m.put(ws, r, 9, why, italic=True); m.loan[lab] = r
    m.put(ws, r+1, 1, 'Before tax and before company overheads. Whole cost counted, including the part already spent. Year 1 is the first full year after all four Google units open.', italic=True)
    q = r+11; m.put(ws, q, 1, 'Google blocks after tax, whole cost including the part already spent, before debt: yearly return', bold=True); g = m.CELL['Base', 'gg']; N = L(5+39)
    m.put(ws, q+1, 1, '   cash flow, FY26 to FY65'); m.put(ws, q, 8, f'=IRR(E{q+1}:{N}{q+1},0.08)', 'p', bold=True); m.gtax = q
    for i in range(40): m.put(ws, q+1, 5+i, f"=Projects!{L(5+i)}{g['fcf']}"+(f"-{s('gg_spent')}" if i == 0 else ''), 'n0')
    ws.column_dimensions['A'].width = 52
    for i in range(2, 9): ws.column_dimensions[L(i)].width = 14

def mwcheck(m, ws):
    m.title('ValuePerMW', 'Cross-check: what are buyers paying per megawatt?', 'Outside the valuation. Ormat is the only listed geothermal company of size. Its megawatts include solar; batteries are listed apart.')
    st = market.stats('ORA', str(RAWC/'stats_ORA.html')); rows = [('Ormat enterprise value, $m', st['ev'], 'n0', 'StockAnalysis statistics page, saved in data/raw/stats_ORA.html'), ('Ormat geothermal and solar MW', fv('ormat_mw'), 'n0', ORMQ), ('Ormat battery MW', 495, 'n0', ORMQ), ('Value of batteries, $m per MW', .8, 'n2', 'Judgment: about new-build cost of a short battery'), ('Ormat plants under construction, $m', 1093.232, 'n0', 'Balance sheet, 30 Sep 2026. Taken out, because Fervo\'s unfinished plants are handled apart. '+ORMQ), ('Ormat value per running geothermal MW, $m', '=(B4-B6*B7-B8)/B5', 'n2', ''),
            ('Ormat expected 2026 EBITDA before stock comp, $m', 645, 'n0', 'Company guidance 640 to 650. '+ORMQ), ('Ormat value without unfinished plants / that EBITDA', '=(B4-B8)/B10', 'x', 'Includes about 65 of tax credit income')]
    for i, (a, b, f, w) in enumerate(rows): m.put(ws, 4+i, 1, a); m.put(ws, 4+i, 2, b, f, '0000FF' if not isinstance(b, str) else None); m.put(ws, 4+i, 3, w)
    r = 12; m.head(ws, r, ['Fervo at today\'s price', 'Value', 'How']); X = lambda q, y: f"Base!{L(m.col['fy', y])}{m.pos[q]}"; s = lambda k: f'Base!$D${m.sr[k]}'
    rows = [('Enterprise value (with bills and partners), $m', f"=ReverseDCF!{m.P2['ev'] if hasattr(m,'P2') else '$B$4'}", 'n0', 'ReverseDCF tab'), ('Still to spend on blocks 1-11, base case, $m', f"={'+'.join(X('cb_gg',y) for y in range(11))}+{'+'.join(X('cb_p1',y) for y in range(3))}", 'n0', 'Base case sheet'), ('MW once blocks 1-11 run', f"={X('mwe_p1',10)}+{X('mwe_gg',10)}", 'n0', 'Contracted, dated before 2029'),
            ('Price per finished MW if nothing else had value, $m', '=(B13+B14)/B15', 'n2', ''), ('   against Ormat', '=B16/B9', 'x', ''), ('Those MW at Ormat\'s value per MW, less spending still to come, $m', '=B15*B9-B14', 'n0', 'Ormat\'s market value is already after its own overheads of about $119M a year'), ('Left over: what buyers pay for plants not yet built or started, $m', '=B13-B18', 'n0', ''),
            ('   per share, $', f"=B19/{m.named['sh_fd']}", 'px', ''), ('What today\'s price needs from new plants', None, None, ''), ('Value today of blocks 1-11, base case, after what is still to be spent, $m', f"=Projects!B{NAVR['Base']}+Projects!C{NAVR['Base']}", 'n0', 'Projects tab'), ('Overheads and land, value today, base case, $m', f"=Projects!G{NAVR['Base']}", 'n0', 'Projects tab. A smaller company would spend less, but then it would not build the new plants'),
            ('So plants not yet started must be worth, $m today', '=B13-B22-B23', 'n0', 'Enterprise value less blocks 1-11, plus overheads'), ('Value a new unsigned MW adds, base case, $m today', f"=Projects!F{NAVR['Base']}/{X('mwe_nx',10)}", 'n2', 'After its own build cost, at the discount rate for unsigned plants'), ('   bull case', f"=Projects!F{NAVR['Bull']}/Bull!{L(m.col['fy',10])}{m.pos['mwe_nx']}", 'n2', 'Lower build cost, slower cooling, higher price'),
            ('MW of new plants needed by 2036, base economics', '=IF(B25>0,B24/B25,"none is enough")', 'n0', 'Google framework is up to 3,000 MW and not binding'), ('   bull economics', '=IF(B26>0,B24/B26,"none is enough")', 'n0', '')]
    for i, (a, b, f, w) in enumerate(rows): m.put(ws, 13+i, 1, a); m.put(ws, 13+i, 2, b, f); m.put(ws, 13+i, 3, w); (b is None and m.sec(ws, 13+i, a, 3))
    ws.column_dimensions['A'].width = 66; ws.column_dimensions['B'].width = 18; ws.column_dimensions['C'].width = 90

def rock(m, ws):
    m.title('RockRecord', 'Nevada pilot: the only long public record of this kind of well', 'Monthly figures from the Nevada regulator, saved in data/raw/ndom_project_red_monthly.json. '+NDOM)
    d = json.load(open(RAWC/'ndom_project_red_monthly.json'))['months']; m.head(ws, 4, ['Month', 'Water out, million gallons', 'Temperature out, F', 'Water in, million gallons', 'Lost, share']); r = 4; pos = {}
    for x in d:
        r += 1; pos[x['month_end'][:7]] = r; m.put(ws, r, 1, __import__('datetime').date.fromisoformat(x['month_end']), 'd')
        for j, k, q in ((2, 'production_gal', 1e6), (3, 'production_temp_f', 1), (4, 'injection_gal', 1e6)): v = x.get(k); m.put(ws, r, j, None if v is None else v/q, 'n2' if j != 3 else 'n0', '0000FF')
        m.put(ws, r, 5, f'=IF(D{r}>1,1-B{r}/D{r},"")', 'p')
    a, b = pos['2025-11'], pos['2026-05']; e = r; r += 2
    out = [('Change a year, Nov 2025 to May 2026, F', f'=SLOPE(C{a}:C{b},A{a}:A{b})*365.25', 'n1'), ('Water not recovered over the whole record', f'=1-SUM(B5:B{e})/SUM(D5:D{e})', 'p'), ('Extra output for 30F hotter rock, company figure', fv('p2_temp_gain')/100, 'p'), ('So output change per degree F', None, 'p'), ('Output lost a year at the pilot\'s recent rate', None, 'p'), ('Company simulation for Utah: fall over 30 years, F', (fv('cape_model_t0')-fv('cape_model_t30'))*1.8, 'n0'), ('Output lost a year in that simulation', None, 'p'), ('Pumped Nevada fields, average fall a year, F', fv('nv_avg_decline'), 'n1'), ('Output lost a year at that rate', None, 'p')]
    z = {}
    for i, (l_, f, fm) in enumerate(out):
        z[i] = r+i; f = f or {3: f'=LN(1+B{r+2})/30', 4: f'=1-EXP(B{r}*B{r+3})', 6: f'=1-EXP(-B{r+5}/30*B{r+3})', 8: f'=1-EXP(-B{r+7}*B{r+3})'}[i]
        m.put(ws, r+i, 1, l_, bold=True); m.put(ws, r+i, 2, f, {'n1': '0.0'}.get(fm, fm), '0000FF' if not isinstance(f, str) else None)
    m.put(ws, r+10, 1, 'My cases sit between the simulation and the pilot. Low-flow months give unreliable temperatures, so the trend uses only the seven steady months.', italic=True)
    ws.column_dimensions['A'].width = 52
    for c in 'BCDE': ws.column_dimensions[c].width = 18
    m.rk = z

def exit_range(m, ws):
    m.title('ExitRange', 'Buy range: year-5 multiples 25% lower and 50% higher than mine', 'Same rule as every company in the project. Shown per dollar of EBITDA, because one year of sales is $0.4M and a sales multiple means nothing here.')
    f = [m.G['zl'], '1', m.G['zh']]; m.head(ws, 4, ['', 'Low multiples', 'My multiples', 'High multiples']); C = L(m.col['fy', 5]); r = 4; V = {}
    for i, a in enumerate(f): m.put(ws, 5, 2+i, '='+a, 'n2')
    m.put(ws, 5, 1, 'Year-5 multiple against mine')
    for n in CASES:
        s = lambda k: f'{n}!$D${m.sr[k]}'; X = lambda k: f'{n}!{C}{m.pos[k]}'; b = 6+4*CASES.index(n)
        m.put(ws, b, 1, f'{n}: value / FY31 EBITDA after stock comp, power sales only'); m.put(ws, b+1, 1, f'{n}: whole-company value / FY31 EBITDA before stock comp'); m.put(ws, b+2, 1, f'{n}: share price in FY31'); m.put(ws, b+3, 1, f'{n}: value per share today', bold=True); V[n] = b+3
        for i in range(3):
            c = L(2+i); m.put(ws, b, 2+i, f"={c}$5*{s('mx_op5')}", 'x'); m.put(ws, b+1, 2+i, f"={c}$5*{s('exit_eb5')}", 'x')
            m.put(ws, b+2, 2+i, f"=MAX(0.01,({c}$5*{m.val(n,'e5')}+{X('cash')}-{X('debt')}+{s('other_claims')})/{X('sh')})", 'px'); m.put(ws, b+3, 2+i, f"={m.val(n,'val')}+{s('w_exit')}*({c}{b+2}/(1+{s('wacc')})^{m.val(n,'y5')}-{m.val(n,'pvexit')})", 'px', bold=True)
    m.put(ws, 19, 1, 'Weighted value', bold=True)
    for i in range(3): m.put(ws, 19, 2+i, '='+'+'.join(f"{n}!$D${m.sr['prob']}*{L(2+i)}{V[n]}" for n in CASES), 'px', bold=True)
    ws.column_dimensions['A'].width = 62
    for c in 'BCD': ws.column_dimensions[c].width = 16

def sale_check(m, ws):
    m.title('SaleCheck', 'Does the sale price fit the cash the plants earn?', 'A buyer in FY31 pays the model\'s year-5 price, finishes the build plan to 2036, runs the plants to the end and pays the overheads. What return do they get? Same question for FY36.')
    m.head(ws, 4, ['', *CASES]); lab = ['Year-5 sale value, $m', 'What the same cash flows are worth at the end of FY31 at the company discount rate, $m', 'Sale value / cash flow value', 'Buyer\'s yearly return at the year-5 price', 'Year-10 value used in the model (plants\' own cash flows), $m', 'Year-10 value at peer multiples, $m', 'Buyer\'s yearly return at the peer-multiple price', 'Share price in FY36, model', 'Share price in FY36 at peer multiples', '10-year return, model', '10-year return at peer multiples', 'Interest while building taken out of the cash flow methods to FY36, $m', 'Parent cash in FY36 per share, if project lenders took the plants (before guarantees)']
    for i, x in enumerate(lab): m.put(ws, 5+i, 1, x)
    b = 22; m.put(ws, b-1, 1, 'Cash flows behind the table, $m (first column: the price paid)', bold=True)
    for i, n in enumerate(CASES):
        c = L(2+i); s = lambda k: f'{n}!$D${m.sr[k]}'; X = lambda q, y: f"{n}!{L(m.col['fy', y])}{m.pos[q]}"; P = lambda j: L(5+j); ov = m.CELL[n, 'nx']['fcf']+2
        r5, r10 = b+3*i, b+3*i+1; m.put(ws, r5, 1, f'{n}: FY32 to FY65'); m.put(ws, r10, 1, f'{n}: FY37 to FY65')
        for y0, rr in ((6, r5), (11, r10)):
            for j in range(y0, 40): m.put(ws, rr, 3+j-y0, '='+'+'.join(f"Projects!{P(j)}{m.CELL[n,k]['fcf']}" for k in KS)+f'-Projects!{P(j)}{ov}', 'm0')
        e5, e10 = L(3+33), L(3+28); w = s('wacc'); alt = f"{s('mx_op10')}*({X('ebitda_adj',10)}-{X('sbc',10)}-{X('ptc_d',10)}+{X('rr_d',10)})+{s('mx_tc10')}*({X('ptc_d',10)}+{X('rr_tc',10)})+{X('cip',10)}"
        m.put(ws, r5, 2, f'=-{c}5', 'm0'); m.put(ws, r10, 2, f'=-{c}10', 'm0')
        m.put(ws, 5, 2+i, '='+m.val(n, 'e5'), 'm0'); m.put(ws, 6, 2+i, f'=NPV({w},C{r5}:{e5}{r5})*(1+{w})^0.5', 'm0'); m.put(ws, 7, 2+i, f'=IF({c}6>0,{c}5/{c}6,"n/a")', 'x')
        irr = lambda rr, e: f'=IF(SUM(B{rr}:{e}{rr})<=0,"loses money",IRR(B{rr}:{e}{rr},0.06))'
        m.put(ws, 8, 2+i, irr(r5, e5), 'p'); m.put(ws, 9, 2+i, '='+m.val(n, 'e10'), 'm0'); m.put(ws, 10, 2+i, '='+alt, 'm0'); m.put(ws, 11, 2+i, irr(r10, e10), 'p')
        m.put(ws, 12, 2+i, '='+m.val(n, 'p10'), 'px'); m.put(ws, 13, 2+i, f"=MAX(0.01,({c}10+{X('cash',10)}-{X('debt',10)}+{s('other_claims')})/{X('sh',10)})", 'px')
        m.put(ws, 14, 2+i, '='+m.val(n, 'irr10'), 'p'); m.put(ws, 15, 2+i, f"=({c}13/{m.G['price']})^(1/{m.val(n,'y10')})-1", 'p')
        m.put(ws, 16, 2+i, f"=SUM({X('idc_d',0)}:{X('idc_d',10).split('!')[1]})", 'm0'); m.put(ws, 17, 2+i, f"={X('cash',10)}/{X('sh',10)}", 'px')
        m.checks.append((f'{n}: year-10 sale value equals the plants\' own cash flows', f"=ABS({m.val(n,'e10')}-Projects!$N${NAVR[n]})<1"))
    m.put(ws, 18, 1, 'Cash is counted from the middle of each year in row 6; the return rows use whole years, which makes them slightly low. The year-5 price is what buyers pay for listed power companies today. The base buyer earns a little under my 10%. The company-wide cash flow method also counts more tax and working capital after FY31 than the project lines do, and slightly less value after FY36. The rest of the gap per share is loans below 10% and new shares.', italic=True)
    ws.column_dimensions['A'].width = 88
    for i in range(2, 6): ws.column_dimensions[L(i)].width = 14

# ------------------------------------------------------------------ configuration
def config():
    H, src = history(); q = H['Q']['2026-09-30']; date, price = market.close('FRVO'); est = {int(e['date'][:4]): e for e in json.load(open(RAWC/'fmp_estimates.json'))['financial_estimates']}
    B = lambda be, ba, bu: {'Bear': be, 'Base': ba, 'Bull': bu}; ser = []
    def s(k, lab, u, f, v, why, so=JUDG, *seed): ser.append((k, lab, u, f, v, why, so, *seed))
    hrs = [2208]+[8760, 8784, 8760, 8760, 8760, 8784, 8760, 8760, 8760, 8784]; s('hrs', 'Hours in the period', 'h', 'n0', hrs, 'Calendar. FY26 covers only October to December', 'Calendar')
    # ---- megawatts entering service
    A_ = {'p1': B([0, 62]+[0]*9, [0, 62]+[0]*9, [0, 62]+[0]*9), 'gg': B([0, 0, 0, 99, 198]+[0]*6, [0, 0, 99, 297]+[0]*7, [0, 0, 396]+[0]*8), 'cor': B([0]*11, [0]*4+[115]+[0]*6, [0]*4+[115]+[0]*6),
          'ca': B([0]*11, [0]*6+[150, 150, 0, 0, 0], [0]*5+[100, 350, 0, 0, 0, 0]), 'nx': B([0]*11, [0]*5+[200, 200, 200, 250, 300, 350], [0]*4+[500, 300, 300, 400, 500, 600, 700])}
    why = {'p1': 'Blocks 2 and 3 are due by 1 January 2027. Contracts are 31 MW (Shell, running) and 62 MW (Southern California Edison), so 95 MW net in all, not 100',
           'gg': ['One to two years late, and the fourth 99 MW unit is never built because the first wells cool fast', 'Company says first power in mid 2028 and all 396 MW by the end of 2028. I assume one unit in 2028 and three in 2029: drilling was only 18% done in November and 83 of 179 permits were still open', 'On the company plan: all by the end of 2028'],
           'cor': ['Contract lost: the buyer may leave after 360 days of delay', 'Contract date is 1 February 2030; a few months late', 'On time'], 'ca': ['None of the late contracts is built', 'About 450 MW have no firm date (about 400 MW now "circling 2032", 26 MW due January 2031, 40 MW with no update). I count two thirds', 'All 450 MW built'],
           'nx': ['No new plants: nobody lends against wells that cool like this', 'The next 600 MW at Cape is real enough to have a date (June 2030), a county permit and an offered federal loan, but no contract. I open it from 2031 to 2033, about two years late, then 900 MW more by 2036', 'Google takes the extra 600 MW and most of its 3,000 MW framework, two to three years after 2033. The company meets its target of 1,100 MW at the end of 2030, on time. By 2036 it runs more than all US geothermal does today']}
    so = {'p1': PR3, 'gg': CALL3, 'cor': IRP, 'ca': CALL3, 'nx': GOOG}
    for k, lab in PJ: s('add_'+k, f'MW starting up: {lab}', 'MW', 'n0', A_[k], why[k], so[k])
    fr = {'p1': [1, .99]+[1]*9, 'gg': B([1, 1, 1, .4, .5]+[1]*6, [1, 1, .15, .6]+[1]*7, [1, 1, .22]+[1]*8), 'cor': B([1]*11, [1]*4+[.5]+[1]*6, [1]*4+[.9]+[1]*6), 'ca': B([1]*11, [1]*6+[.5, .5, 1, 1, 1], [1]*5+[.5]*2+[1]*4), 'nx': B([1]*11, [1]*5+[.5]*6, [1]*4+[.5]*7)}
    for k, lab in PJ: s('fr_'+k, f'Share of the first year running: {lab}', '%', 'p', fr[k], 'Half a year unless dates are known. Google units on the company plan come online between mid and late 2028, about 22% of a full year', so[k])
    # ---- rock
    s('dec', 'Output lost to cooling and paid back with new wells, a year', '%', 'p', B([.06]*11, [.045]*11, [.025]*11), ['The rock cools about 10% a year. The company redrills six points of it and lives with the rest (see next line)', 'Twice the company simulation (about 2%) and a quarter of the pilot\'s recent pace (about 18%). See RockRecord. Equals about two new wells per 50 MW block every five years', 'Close to the company simulation'], 'RockRecord tab; '+NDOM+' ; '+FERCHO)
    s('out_1', 'Output against rating: blocks 1-3', '%', 'p', B([.80, .90, .92, .88, .85, .82, .79, .77, .75, .73, .71], [.80, .93, .97, .97, .96, .96, .96, .95, .95, .95, .95], [.80, .97]+[1]*9), 'FY26: only block 1 for the full quarter. 2027 includes several weeks of lost sales while a third party ties into the substation', CALL2)
    s('out_2', 'Output against rating: later blocks', '%', 'p', B([1, 1, 1, .90, .88, .85, .82, .79, .76, .73, .70], [1, 1, 1, .95, .97, .97, .97, .97, .97, .97, .97], [1]*11), ['Pilot wells ran at 41% of forecast. Utah wells tested far better, so I assume a smaller miss that grows', 'Small shortfall while new blocks settle', 'Full output'], JUDG+'; RockRecord tab')
    s('wcost', 'Cost of new wells to win back 1 kW', '$/kW', 'n0', B([3400]*6+[3300, 3200, 3200, 3100, 3100], [3000, 3000, 2900, 2800, 2700, 2600, 2550, 2500, 2450, 2400, 2350], [2750, 2700, 2500, 2300, 2150, 2000, 1900, 1800, 1700, 1650, 1600]), 'Drilling and completion is about half of build cost. That is $14M to $17M a well', CALL2)
    # ---- prices
    s('pr_p1', 'Price: blocks 1-3', '$/MWh', 'n2', [99]*11, 'Not disclosed. $99 is a Jefferies estimate for the Edison contract, quoted by a short seller. Flat', 'https://www.morpheus-research.com/fervo/')
    s('pr_gg', 'Price: Google 396 MW', '$/MWh', 'n2', [108.8]*11, 'Not disclosed. Backlog rose by $4.7B when it was signed; over 15 years at 83% of hours that is $108.8. Assumed flat', GOOG+' ; '+PR3)
    s('pr_cor', 'Price: Corsac', '$/MWh', 'n2', [107]*11, 'Published: $107.00 flat for 15 years', IRP)
    s('pr_ca', 'Price: late contracts', '$/MWh', 'n2', B([100]*11, [100]*11, [104]*11), 'Old backlog works out at $100 at 83% of hours. New terms are not known', PR3)
    s('pr_nx', 'Price: plants not yet signed (average of the group)', '$/MWh', 'n2', B([108]*11, [108]*6+[109, 110, 111, 112, 113], [112]*6+[113.5, 115, 116.5, 118, 119.5]), ['Not used', 'New deals: $107 for Ormat with Google, $105 for Zanskar with Amazon, $107 for new gas. Up slowly with inflation in later contracts', 'Management talks of $100 to $130'], CALL2+' ; '+LAZ)
    # ---- building
    s('sp_gg', 'Google blocks: share of remaining build cost paid in the year', '%', 'p', B([.25, .36, .23, .12, .04]+[0]*6, [.20, .45, .27, .08]+[0]*7, [.22, .50, .28]+[0]*8), 'FY26 fits guidance for $450M to $500M of total capex in the last quarter', PR3)
    def starts(add):  # MW-equivalent of money spent: 45% in the opening year, 45% the year before, 10% two years before
        a = add+[0, 0]; return [round(.45*a[i]+.45*a[i+1]+.10*a[i+2], 1) for i in range(11)]
    W = 'Formula: follows the MW rows. Money goes out 10% two years before opening, 45% the year before and 45% in the opening year. FY36 pays only for plants that open by then, so that the growth after FY36 is not charged twice'
    for k in ('cor', 'ca', 'nx'): s('st_'+k, f'MW paid for in the year: {dict(PJ)[k]}', 'MW', 'n0', {n: starts(A_[k][n]) for n in CASES}, W)
    s('c_nx', 'Build cost: plants not yet signed', '$/kW', 'n0', B([5500]*11, [5500, 5400, 5300, 5200, 5000, 4900, 4800, 4700, 4600, 4500, 4400], [5500, 5200, 4900, 4600, 4300, 4100, 3900, 3700, 3500, 3400, 3300]), ['Not used', 'Company: $7,000 for the first blocks, $5,500 target next, $3,000 long term. I give credit for hotter rock and faster drilling, but not for $3,000. Turbines and power lines do not follow a drilling curve. Includes interest while building', 'Nearly at the $3,000 goal by 2036'], CALL3)
    s('devx', 'Land, test wells, grid work and early engineering', '$m', 'm', B([34, 50, 25, 10, 5, 5, 5, 5, 5, 5, 5], [34, 67, 67, 35, 35, 35, 35, 15, 15, 15, 15], [34, 67, 67, 55, 55, 55, 55, 25, 25, 25, 25]), 'In early 2026 the company planned about $1.2B of capital spending over 12 months: $125M for Cape Phase I, $940M for Phase II, so about $135M for everything else ($34M a quarter). My estimate: half of that is test wells and deposits for plants whose full cost the model already charges, so $67M a year is extra. It halves once those sites are proven, and falls again from FY33, because later tests are for plants after 2036, which I do not count', DRS+' (12-month plan); '+JUDG)
    s('cb_p1', 'Blocks 1-3: cost still to pay', '$m', 'm', [40, 25]+[0]*9, 'Plan in March was $125M over 12 months for blocks 1-3; about two thirds should be spent', DRS)
    s('itc', 'Cash from selling the investment credit on blocks 1-3', '$m', 'm', B([0, 60]+[0]*9, [0, 89]+[0]*9, [0, 100]+[0]*9), '30% of about $340M of wells and field, sold at 87 cents. Amount not disclosed. A sale is agreed', GRAN)
    # ---- credits, running cost, overheads
    s('ptc', 'Production tax credit', '$/MWh', 'n2', [31, 31, 32, 33, 33, 34, 35, 35, 36, 37, 37], '$31 for 2026, rises with inflation and is rounded. Ten years per plant. Building must start by the end of 2033 for the full credit; plants to 2036 can meet that. Needs 40% to 60% non-Chinese content', 'https://www.law.cornell.edu/uscode/text/26/45Y')
    s('ga', 'Overheads in cash, including land leases', '$m', 'm', B([28, 112, 95, 80, 65, 55, 52, 50, 50, 50, 50], [28, 115, 116, 117, 118, 120, 122, 125, 129, 133, 137], [28, 118, 126, 136, 148, 160, 172, 185, 198, 210, 222]), ['Cut by half once growth stops', 'Third quarter was about $28M: $39.4M of overheads less $13.8M of stock pay, plus $2.6M of leases. Close to flat after that, because it was built for a bigger company: Ormat runs 1,358 MW on about $119M a year of selling and administration, stock pay included ($89.4M in nine months). The finance chief said in November that outside help was filling gaps and "hopefully, some of that service work will come down". I count no saving, because hiring goes on', 'Grows with the fleet'], Q3+' ; '+ORMQ+' ; '+CALL3)
    s('sbc_usd', 'Stock pay', '$m', 'm', B([14.5, 55, 40, 28, 22, 20, 20, 20, 20, 20, 20], [14.5, 60, 56, 52, 50, 50, 50, 51, 52, 54, 56], [15, 66, 72, 78, 85, 92, 100, 106, 112, 118, 125]), 'Third quarter was $14.2M. $33.5M of awards made in September and $41.6M of price-linked options are still to be expensed. Base falls a little afterwards, because the listing awards run off and my share price path is lower', S+'000162828026072482/R53.htm')
    # ---- capital structure
    s('cash_yield', 'Interest earned on cash', '%', 'p', [.031, .036, .035, .034, .033]+[.033]*6, 'Third quarter: $15.4M on about $2.0B, or 3.1% a year at that pace. Money market funds pay more, so I drift up', Q3)
    s('dsch', 'Google loan: share drawn in the year', '%', 'p', B([0, 0, .40, .40, .20]+[0]*6, [0, .30, .45, .25]+[0]*7, [0, .45, .55]+[0]*8), 'Management expects project debt in mid 2027. The federal loan has no closing date', CALL3)
    s('am_go', 'Google loan: share of balance repaid in the year', '%', 'p', B([0]*5+[.045, .05, .055, .062, .07, .08], [0]*4+[.045, .05, .055, .062, .07, .08, .09], [0]*3+[.045, .05, .055, .062, .07, .08, .09, .10]), 'About 15 years after opening, level payments', DOE)
    s('rate_go', 'Interest rate: Google loan', '%', 'p', B([0, 0, 0, .04, .07]+[.082]*6, [0, 0, 0, .035, .061]+[.061]*6, [0, 0, 0]+[.0565]*8), ['Bank loan with a higher margin', 'Between the federal rate (Treasuries near 5.1% plus 0.525%) and a bank loan near 7%. I give the federal loan about 60% odds. Zero while building, because that interest is inside the build cost', 'Federal loan closes'], DOE)
    s('lev_nx', 'Later plants: debt as share of build cost', '%', 'p', B([0]*11, [.60]*11, [.68]*11), 'Management aims for about 70% on the Google blocks. Lenders lend less to plants without a long record', CALL3)
    s('am_nx', 'Later plants: share of balance repaid in the year', '%', 'p', [0]*5+[.02, .03, .035, .04, .045, .05], 'Mostly loans on plants still being built', JUDG)
    s('rate_nx', 'Interest rate: later plants (on the whole balance)', '%', 'p', B([.07]*11, [0]*4+[.02, .035, .042, .046, .05, .052, .054], [0]*4+[.025, .04, .044, .046, .048, .05, .052]), 'Loans cost about 6.8%. The part on plants being built is inside the build cost, so the rate on the whole balance is lower', JUDG)
    s('draw_gr', 'New borrowing: Project Granite (blocks 1-3)', '$m', 'm', [40, 30]+[0]*9, '$82.7M was still undrawn', Q3); s('repay_gr', 'Repayment: Project Granite', '$m', 'm', [0, 90, 10, 11, 12, 13, 14, 15, 16, 18, 20], 'Credit sale money repays the bridge part in 2027. The rest is due March 2031 and is assumed to be renewed', GRAN); s('rate_gr', 'Interest rate: Project Granite', '%', 'p', [.072]+[.07]*10, 'SOFR plus 3.0%, mostly swapped at 3.94%', GRAN)
    s('repay_me', 'Repayment: Mercuria credit line', '$m', 'm', [0, 30]+[0]*9, 'Due November 2027', DRS); s('rate_me', 'Interest rate: Mercuria', '%', 'p', [.118]*11, 'SOFR plus 7.5%', DRS)
    s('repay_ac', 'Payment of construction bills already accrued', '$m', 'm', [0, 40, 60, 63.765]+[0]*7, 'Plant built but not yet paid for at 30 September. Runs down as the Google blocks finish. No interest', Q3)
    s('repay_pt', 'Cash to outside owners of blocks 1-3 above their yearly return', '$m', 'm', [0, 0, 8, 12, 14, 16, 18, 20, 21, 22, 23], 'Catalyst put in $100M and gets $139M by 2041. Centaurus put in $75M, takes 60% of cash until repaid, 53.6% until it earns 12.5%, then 20%. The exact split is not public', HOLD+' ; '+INTM); s('rate_pt', 'Return to outside owners', '%', 'p', [.09]*11, 'Between 5% (Catalyst) and 12.5% (Centaurus)', HOLD+' ; '+INTM)
    for k, lab in (('draw_go', 'New borrowing: Google loan'), ('repay_go', 'Repayment: Google loan'), ('draw_nx', 'New borrowing: later plants'), ('repay_nx', 'Repayment: later plants'), ('dep_plant_r', 'Depreciation: plants'), ('dep_well_r', 'Depreciation: replacement wells')): s(k, lab, '$m', 'm', [0]*11, 'Formula: linked to the case sheets so that it follows the build plan', 'Calculated')
    s('sbc_pct', 'Stock pay as % of revenue', '%', 'p', [0]*11, 'Formula: dollars above divided by revenue', 'Calculated')
    s('amort_d', 'Amortization of intangibles', '$m', 'm', [0]*11, 'None', Q3)
    s('px_index', 'Share price path used when shares are issued (multiple of today)', 'x', 'n2', B([1, .536, .332, .204, .135, .079, .063, .056, .048, .039, .03], [1, .785, .323, .574, .504, .465, .506, .543, .588, .638, .693], [1, 1.092, 1.182, 1.270, 1.357, 1.404, 1.695, 1.999, 2.405, 2.865, 3.432]), 'Follows each case\'s own year-5 and year-10 share price. Moved on 26 December 2026 with the year-5 multiples: old path x k^(year/5) to year 5, then moving to the year-10 price. In a year with a planned share sale it is the lower of that path and the case\'s own worth per share, so that new shares do not create value', JUDG)
    s('eq_raise', 'Planned share sale', '$m', 'm', B([0]*5+[100]+[0]*5, [0, 0, 126]+[0]*8, [0, 0, 231]+[0]*8), 'Not needed for cash. It brings the FY31 count to 1.5 times (bear), 1.3 (base) and 1.2 (bull) today\'s shares outstanding, the usual growth of past companies. This one listed in 2026 and has no record of its own. Bear: sold at the year-5 price, so it adds shares and no value. Base and bull: sold in FY28', 'shared/MODEL_GUIDE.md, year-five sale multiples, rules 5 and 6')
    for k, lab, v in (('ar', 'Receivables', .12), ('inv', 'Inventory', .01), ('oca', 'Other current assets', .05), ('ap', 'Payables', .08), ('cl', 'Contract liabilities', 0), ('ocl', 'Other current liabilities', .03)): s(k+'_pct', lab+' as % of revenue', '%', 'p', [v]*11, 'Monthly billing to utilities. Too little history to fit. Construction bills are held under debt instead', JUDG)
    c = lambda k, lab, u, f, v, why, so=JUDG: (k, lab, u, f, v, why, so)
    scal = [c('prob', 'Probability', '%', 'p', [.35, .45, .20], 'Bear 35%: the only long record of such wells is falling fast, no outside report covers Utah, and quakes, permits or power lines could also stop growth. Bull 20%: block 1 opened on time and Google signed, but it needs mild cooling, costs down 40% and buyers for 4,400 MW together'),
        c('wacc', 'Discount rate', '%', 'p', .10, 'Ten-year Treasury 5.03% plus 5 points, one rate for every case. Two points above the signed plants (8%), because this rate also covers plants with no buyer, overheads, and shares that sit behind the lenders. Lower than other young companies in this project (11% to 12%), because sales are fixed for 15 years by utilities and Alphabet. At 12% the value would be lower: see the memo', 'US Treasury 2026-12-23'), c('tg', 'Terminal growth', '%', 'p', [.01, .02, .025], 'Contracts are flat in dollars, so growth comes only from new contracts'),
        c('tm', 'Terminal operating margin (calculated)', '%', 'p', [.12, .30, .38], 'Formula: set so that the value after FY36 equals the cash the plants then running still earn to the end of their lives, after upkeep wells, tax and overheads, plus credits still owed. A plain margin would charge for replacing plants that are four years old and would drop the credits', 'Projects tab'),
        c('ronic', 'Return on new capital after year 10', '%', 'p', [.10, .10, .10], 'Equal to the discount rate in every case, so plants opened after 2036 add no value. Credits shrink for plants started after 2033 and nobody can judge returns that far out. The first draft gave the bull 12%'), c('tax_rate', 'Tax rate', '%', 'p', .23, 'Federal 21% plus state'), c('min_tax', 'Minimum annual cash tax', '$m', 'm', 1, 'Small state taxes'),
        c('nol0', 'Losses and early write-offs that shield income', '$m', 'm', [700, 2600, 5500], '$124M of losses in June plus about $60M since. The rest stands for two things my income statement cannot show: plants are written off for tax in about their first year, and credit sales are tax-free. Sized so that little tax is paid while the fleet grows', S+'000162828026056457/frvo-20260630.htm ; '+JUDG),
        c('dep_cogs', 'Share of depreciation in cost of revenue', '%', 'p', 1, 'All plant and wells'), c('am_cogs', 'Share of amortization in cost of revenue', '%', 'p', 1, 'None'), c('sbc_cogs', 'Share of stock comp in cost of revenue', '%', 'p', 0, 'Split not disclosed; mostly overheads'), c('sbc_rnd', 'Share of stock comp in R&D', '%', 'p', 0, 'As above'),
        c('min_cash', 'Minimum cash before the model issues shares', '$m', 'm', [250, 350, 500], 'Lenders want reserves, and one bad well field must not end the company'),
        c('other_claims', 'Other claims and assets', '$m', 'm', -15.9, 'Loans are carried net of $15.9M of costs, so the amount owed is higher. Leases are left out because rent is in overheads', Q3),
        c('exit_metric', 'Exit multiple basis (1 = EBITDA before stock comp, 2 = sales)', '#', 'i', 1, 'Sales mean little for a plant builder'), c('exit_eb5', 'Year-5 value / EBITDA before stock comp (calculated)', 'x', 'x', 10, 'Formula: power sales at the multiple below, tax credits at their own lower multiple, plants being built at cost, and plants opened in the year counted for a full year', 'Calculated'), c('exit_s5', 'Year-5 EV / sales (not used)', 'x', 'x', 1, 'Not used'), c('exit_eb10', 'Year-10 value / EBITDA before stock comp (calculated)', 'x', 'x', 10, 'Formula: what the plants running at the end of FY36 still earn to the end of their lives, less overheads, at the company discount rate (Projects tab), divided by EBITDA. Same figure as the cash flow method uses', 'Projects tab'), c('exit_s10', 'Year-10 EV / sales (not used)', 'x', 'x', 1, 'Not used'),
        c('mx_op5', 'Year 5: value / full-year EBITDA after stock comp, without tax credits', 'x', 'x', [7.2, 14.3, 14.3], 'Middle of four owners of clean power plants with long contracts, with their unfinished plants taken out at cost where I could: Brookfield Renewable 12.9x, Clearway 13.7x (not taken out), Ormat 14.9x, NextEra 19.0x. Fervo\'s unfinished plants are added at cost. Same in base and bull, with no haircut or premium of mine. Before 26 December 2026: 8, 12.3 and 15. Bear: half the middle, the guide\'s factor for a company that loses money today on sales under $100M. The project\'s sales formula is not used, because its record holds no power producer', 'StockAnalysis, see Comps; '+ORMQ+' ; https://data.sec.gov/api/xbrl/companyconcept/CIK0000753308/us-gaap/ConstructionInProgressGross.json ; https://data.sec.gov/api/xbrl/companyconcept/CIK0001791863/ifrs-full/ConstructionInProgress.json ; data/processed/multiple_inputs.json'), c('mx_op10', 'Year 10: same (SaleCheck tab only)', 'x', 'x', [7, 10.5, 12.3], 'Used only to show what a buyer paying peer prices would mean. The model\'s own year-10 price comes from the plants\' cash flows'), c('mx_tc5', 'Year 5: value / tax credit income', 'x', 'x', [5, 6, 6.5], 'Seven to nine years of payments left, discounted at 7% to 8%'), c('mx_tc10', 'Year 10: same (SaleCheck tab only)', 'x', 'x', [2.5, 4.5, 5], 'Older plants are near the end of their ten years'),
        c('div_ps', 'Dividends per share', '$', 'n2', 0, 'None'), c('w_dcf', 'Weight: company-wide cash flow', '%', 'p', .25, 'Half the weight goes to cash flow methods, split evenly between one rate for the whole company and a rate per project'), c('w_exit', 'Weight: year-5 exit value', '%', 'p', .5, 'What a buyer would pay once the Google plants run. Same weight as for most companies in this project'), c('w_cust', 'Weight: project by project', '%', 'p', .25, 'As above'),
        c('cf', 'Hours run, share of the year', '%', 'p', [.81, .83, .85], 'Company example uses 83%. The Edison contract volume works out at 78%, Corsac at 87%, the reserves engineer at 91%', DRS+' ; '+IRP), c('om', 'Running cost, $ per kW a year (2026)', '$', 'n0', [190, 170, 160], 'Company example is $160, which Lazard also uses. One plant has run for three months. Small 33 MW blocks cost more', DRS+' ; '+LAZ), c('om_g', 'Growth of running cost', '%', 'p', .025, 'Inflation. Contracts are flat, so this squeezes margins every year'), c('ptc_sale', 'Cash per dollar of production credit sold', '$', 'n2', .91, 'Expected minimum in the loan papers', GRAN),
        c('c_gg', 'Build cost: Google blocks, interest while building included', '$/kW', 'n0', [7100, 6400, 5900], 'Target is $5,500 against about $7,000 for the first three. The federal offer shows about $158M of interest on top, or $400 per kW. Bear: 6,700 plus 400. Base: 6,000 plus 400, two thirds of the promised saving. Bull: the target plus 400', CALL3+' ; '+DOE), c('idc_kw', 'Interest while building inside the Google cost', '$/kW', 'n0', 400, '$158M in the federal offer over 396 MW. Real money for the loan and the year-5 sale, but taken out of the two cash flow methods, where the discount rate already pays the lender', DOE), c('r_lt', 'Full loan rate on later plants', '%', 'p', .068, 'The gap between this and the rate shown in the accounts is interest on plants being built, which sits inside their build cost', JUDG), c('gg_spent', 'Already spent on the Google blocks at 30 September 2026', '$m', 'm', 600, 'Not disclosed. Plants under construction were about $980M in the balance sheet; I put about $120M in blocks 2 and 3, and $260M in land, tests and deposits', Q3+' ; '+JUDG),
        c('gg_mw', 'Google MW built', 'MW', 'n0', [297, 396, 396], 'Formula: sum of the MW rows'), c('c_cor', 'Build cost: Corsac', '$/kW', 'n0', [6500, 5600, 5000], 'New field, less learning. Includes interest while building'), c('c_ca', 'Build cost: late contracts', '$/kW', 'n0', [6500, 4900, 4300], 'Built at Cape after the Google blocks. Includes interest while building'), c('L_go', 'Loan for the Google blocks', '$m', 'm', [900, 1650, 1908], 'Federal offer: $1,750M of cost plus $158M of interest. It is sized on cautious output at 1.40 times cover and is not closed. Base: 60% odds of the federal loan at $1,908M and 40% odds of a bank loan near $1,250M. Bear: bank loan at about 45% of cost', DOE),
        c('life', 'Plant life', 'years', 'n0', [25, 30, 30], 'Company says 30 years or more', DRS), c('dlife', 'Years to depreciate plants', 'years', 'n0', 25, 'Not disclosed. Between contract length and claimed life'), c('wlife', 'Years to depreciate replacement wells', 'years', 'n0', 12, 'Wells that cool are written off faster'),
        c('pr_after', 'Price after contracts end, in 2026 money', '$/MWh', 'n2', [65, 80, 95], 'Contracts last 15 years. New gas costs $107 at today\'s turbine prices and $51 to $129 across cases; solar with storage $61 to $156. Grows 2% a year', LAZ), c('ga_run', 'Share of overheads needed once building stops', '%', 'p', .4, 'Projects tab only: after FY36 the fleet runs and nothing new is built'), c('pool_p1', 'Tax write-offs from blocks 1-3', '$m', 'm', 550, 'About $680M of cost less half the investment credit and a little already used'),
        c('dr_p1', 'Discount rate: blocks 1-3', '%', 'p', .08, 'Mix of lenders and owners: 65% debt at 6.1% (4.7% after tax) and 35% shareholders who want 14% gives 8.0%. Ormat, with old plants, deserves about 7%'), c('dr_gg', 'Discount rate: Google blocks', '%', 'p', .08, 'Same mix. Alphabet guarantees the payments and the federal loan would be cheaper still. Building risk sits in the cases: cost, delay and cooling differ in each'), c('dr_cor', 'Discount rate: Corsac', '%', 'p', .09, 'Signed, not started, a field without a test at scale'), c('dr_ca', 'Discount rate: late contracts', '%', 'p', .095, 'Terms and power lines still open'), c('dr_nx', 'Discount rate: plants not yet signed', '%', 'p', .105, '60% debt at 6.8% (5.2% after tax) and 40% shareholders who want 18% gives 10.3%. Higher than signed plants because there is no buyer yet. Not higher still, because the cases already decide how many get built')]
    z8 = lambda v: v
    ph = lambda k, lab, v, why: ('ph_'+k, f'Share of annual revenue: {lab}', '%', 'p', v, why, CALL2)
    qin = [ph('p1', PJ[0][1], [1, .17, .25, .29, .29]+[.25]*4, 'Early 2027 is weak because of the substation work'), ph('gg', PJ[1][1], [1]+[.25]*4+[0, 0, .1, .9], 'First power in the second half of 2028'), *[ph(k, lab, [1]+[.25]*8, 'No revenue in these years') for k, lab in PJ[2:]]]
    # ---- rows
    rows = ['Megawatts, power and sales by project group']
    def R(k, lab, u, f, d, **kw): rows.append(Row(k, lab, u, f, d=d, agg=None, **kw))
    for k, lab in PJ:
        op = {'p1': 33}.get(k, 0); out = 'out_1' if k == 'p1' else 'out_2'
        R('mwe_'+k, f'MW at year end: {lab}', 'MW', 'n0', f'={{mwe_{k}<}}+{{add_{k}}}', d0=f'={op}+{{add_{k}}}'); R('mwa_'+k, f'MW running, average: {lab}', 'MW', 'n0', f'={{mwe_{k}}}-{{add_{k}}}*(1-{{fr_{k}}})')
        R('gwh_'+k, f'Power sold: {lab}', 'GWh', 'n0', f'={{mwa_{k}}}*{{hrs}}*{{s.cf}}*{{{out}}}/1000'); rows.append(Row(f'rev_{k}_d', f'Sales: {lab}', d=f'={{gwh_{k}}}*{{pr_{k}}}/1000', ab='seg_'+k, agg=None))
    yrs = '({hrs}/8760)'
    rows.append('Running cost, tax credits and replacement wells')
    R('infl', 'Running cost, $ per kW a year', '$', 'n0', '={infl<}*(1+{s.om_g})', d0='={s.om}')
    for k, lab in PJ: R('om_'+k, f'Running cost: {lab}', '$m', 'm', f'={{mwa_{k}}}*{{infl}}/1000*{yrs}'); R('tc_'+k, f'Tax credits sold: {lab}', '$m', 'm', f'={{gwh_{k}}}*{{ptc}}*{{s.ptc_sale}}/1000')
    for k, lab in PJ:
        R('ml_'+k, f'MW at the end of the year before: {lab}', 'MW', 'n0', f'={{mwe_{k}<}}', d0='=0'); R('mk_'+k, f'Replacement wells: {lab} (from the third year)', '$m', 'm', f'={{ml_{k}<}}*{{dec}}*{{wcost}}/1000', d0='=0')
    p = lambda pre: '='+'+'.join('{%s%s}' % (pre, k) for k in KS)
    R('om_d', 'Total running cost', '$m', 'm', p('om_')); R('ptc_d', 'Total tax credit income', '$m', 'm', p('tc_')); R('ptc_n', 'Tax credit income, shown as negative cost', '$m', 'm', '=-{ptc_d}'); R('capex_well_d', 'Capex: replacement wells', '$m', 'm', p('mk_')); R('mw_tot', 'MW at year end, all plants', 'MW', 'n0', p('mwe_')); R('mwa_tot', 'MW running, average, all plants', 'MW', 'n0', p('mwa_')); R('gwh_tot', 'Power sold, all plants', 'GWh', 'n0', p('gwh_'))
    rows.append('Building')
    R('cb_gg', 'Build cost paid: Google blocks', '$m', 'm', '=({s.c_gg}*{s.gg_mw}/1000-{s.gg_spent})*{sp_gg}'); R('cb_cor', 'Build cost paid: Corsac', '$m', 'm', '={st_cor}*{s.c_cor}/1000'); R('cb_ca', 'Build cost paid: late contracts', '$m', 'm', '={st_ca}*{s.c_ca}/1000'); R('cb_nx', 'Build cost paid: plants not yet signed', '$m', 'm', '={st_nx}*{c_nx}/1000')
    R('idc_gg', 'Interest while building inside that cost: Google blocks', '$m', 'm', '={s.idc_kw}*{s.gg_mw}/1000*{dsch}'); R('idc_lt', 'Interest while building inside that cost: later plants', '$m', 'm', '=MAX(0,{s.r_lt}-{rate_nx})*{debt_nx<}', d0='=0')
    for k in ('cor', 'ca', 'nx'): R('idc_'+k, f'   of which {dict(PJ)[k]}', '$m', 'm', f'=IF({{cb_cor}}+{{cb_ca}}+{{cb_nx}}>0,{{idc_lt}}*{{cb_{k}}}/({{cb_cor}}+{{cb_ca}}+{{cb_nx}}),0)')
    R('idc_d', 'Interest while building, added back in both cash flow methods', '$m', 'm', '={idc_gg}+{idc_cor}+{idc_ca}+{idc_nx}')
    R('capex_plant_d', 'Capex: plants, land and tests, less investment credit', '$m', 'm', p('cb_')+'+{devx}-{itc}')
    R('ga_p1', 'Entering service at cost: blocks 1-3', '$m', 'm', '={add_p1}*3.0'); R('aic', 'Entering service at cost: all plants', '$m', 'm', '={ga_p1}+{add_gg}*{s.c_gg}/1000+{add_cor}*{s.c_cor}/1000+{add_ca}*{s.c_ca}/1000+{add_nx}*{c_nx}/1000')
    R('cip', 'Plants under construction, at cost', '$m', 'm', '={cip<}'+p('cb_').replace('=', '+')+'-{aic}', d0='={s.gg_spent}+121'+p('cb_').replace('=', '+')+'-{aic}')
    R('gis', 'Plants in service at cost, year end', '$m', 'm', '={gis<}+{aic}-{itc}', d0='=514.3+{aic}'); R('dp_lnk', 'Depreciation of plants', '$m', 'm', f'=({{gis}}-{{aic}}/2)/{{s.dlife}}*{yrs}')
    R('mkc', 'Replacement wells at cost, total', '$m', 'm', '={mkc<}+{capex_well_d}', d0='=0'); R('dw_lnk', 'Depreciation of replacement wells', '$m', 'm', '=({mkc}-{capex_well_d}/2)/{s.wlife}')
    rows.append('Debt that follows the build plan')
    R('dr_go', 'Google loan drawn', '$m', 'm', '={s.L_go}*{dsch}'); R('rp_go', 'Google loan repaid', '$m', 'm', '={am_go}*{debt_go<}', d0='=0'); R('dr_nx', 'Later plants: loans drawn', '$m', 'm', '={lev_nx}*({cb_cor}+{cb_ca}+{cb_nx})'); R('rp_nx', 'Later plants: loans repaid', '$m', 'm', '={am_nx}*{debt_nx<}', d0='=0')
    rows.append('Stock pay link, and what a buyer sees at year end'); R('sbc_lnk', 'Stock pay as % of revenue', '%', 'p', '={sbc_usd}/{rev_d}')
    mg = lambda k: f"({{mwe_{k}}}-{{mwa_{k}}})*({{hrs}}*{{s.cf}}*{{{'out_1' if k == 'p1' else 'out_2'}}}*{{pr_{k}}}/1000000-{{infl}}/1000)"; R('rr_d', 'Extra EBITDA if year-end plants had run all year', '$m', 'm', '='+'+'.join(mg(k) for k in KS)); R('rr_tc', 'Extra tax credits if year-end plants had run all year', '$m', 'm', '='+'+'.join(f"({{mwe_{k}}}-{{mwa_{k}}})*{{hrs}}*{{s.cf}}*{{{'out_1' if k == 'p1' else 'out_2'}}}*{{ptc}}*{{s.ptc_sale}}/1000000" for k in KS))
    rows.append('Results read back from the project tabs (one figure per case, repeated across the years; nothing else in this sheet uses them)')
    for i, (k, lab) in enumerate(PJ+[('oh', 'Overheads and land')]): R('nv_'+k, f'Value today: {lab}', '$m', 'm0', f'=INDEX(Projects!${L(2+i)}$6:${L(2+i)}$8,$D$3)')
    for i, (k, lab) in enumerate(PJ): R('vm_'+k, f'Value today per MW: {lab}', '$m', 'n2', f'=INDEX(Projects!${L(2+i)}$14:${L(2+i)}$16,$D$3)'); i and R('ir_'+k, f'Yearly return on money still to spend: {lab}', '%', 'p', f'=IFERROR(INDEX(Projects!${L(2+i)}$20:${L(2+i)}$22,$D$3)+0,0)')
    for zk, rw, lab, u, f in (('z_e5', 5, 'Year-5 sale value', '$m', 'm0'), ('z_c5', 6, 'Year-5 value at the company discount rate', '$m', 'm0'), ('z_b5', 8, 'Buyer return at the year-5 price', '%', 'p'), ('z_e10', 9, 'Year-10 value from plant cash flows', '$m', 'm0'), ('z_m10', 10, 'Year-10 value at peer multiples', '$m', 'm0'), ('z_b10', 11, 'Buyer return at the year-10 peer price', '%', 'p'), ('z_pm', 13, 'FY36 share price at peer multiples', '$', 'px'), ('z_im', 15, '10-year return at peer multiples', '%', 'p'), ('z_idc', 16, 'Interest while building taken out', '$m', 'm0'), ('z_walk', 17, 'Parent cash per share in FY36', '$', 'px')): R(zk, lab, u, f, f'=IFERROR(INDEX(SaleCheck!$B${rw}:$D${rw},$D$3)+0,-1)')
    R('x_gt', 'Google blocks after tax on whole cost, before debt', '%', 'p', '=BlockReturns!$H$78')
    for k, lab, a, u, f in (('x_ora', 'Ormat value per MW', 'ValuePerMW!$B$9', '$m', 'n2'), ('x_pmw', 'Fervo price per finished MW', 'ValuePerMW!$B$16', '$m', 'n2'), ('x_sop', 'Blocks 1-11 at Ormat\'s value per MW, less spending to come', 'ValuePerMW!$B$18', '$m', 'n0'), ('x_need', 'What plants not yet started must be worth at today\'s price', 'ValuePerMW!$B$24', '$m', 'n0'), ('x_mwb', 'MW needed, base economics', 'ValuePerMW!$B$27', 'MW', 'n0'), ('x_mwu', 'MW needed, bull economics', 'ValuePerMW!$B$28', 'MW', 'n0'),
                            *[(f'x_r{c}{q}', f'Return on a new kW: ${c},000 cost'.replace('55,000', '5,500').replace('45,000', '4,500')+f', {w} cooling', f'BlockReturns!${col}${rw}', '%', 'p') for c, rw in ((7, 15), (55, 17), (45, 18), (3, 20)) for q, col, w in (('l', 'C', '2.5%'), ('', 'D', '4.5%'), ('h', 'F', '12%'))],
                            ('x_lf', 'Google blocks: owners\' return with the federal loan', 'BlockReturns!$H$64', '%', 'p'), ('x_lb', 'Google blocks: owners\' return with a bank loan', 'BlockReturns!$H$65', '%', 'p'), ('x_ln', 'Google blocks: owners\' return with no loan', 'BlockReturns!$H$67', '%', 'p'), ('x_ef', 'Google blocks: owners fund, federal loan', 'BlockReturns!$D$64', '$m', 'n0'), ('x_eb', 'Google blocks: owners fund, bank loan', 'BlockReturns!$D$65', '$m', 'n0'), ('x_cv', 'Google blocks: cover on the federal loan', 'BlockReturns!$G$64', 'x', 'x')): R(k, lab, u, f, '='+a)
    costs = [('om', 'Running the plants', 'cogs', None, None, 'om_d'), ('ga', 'Overheads', 'sga', None, None, 'ga'), ('ptc', 'Tax credits sold (income)', 'other', None, None, 'ptc_n')]
    pf = (95*8.76*.83*99/1000-.373)/4; e = lambda y, k='revenueAvg': est[y][k]/1e6; FM = 'FMP analyst estimates, 2026-12-24, data/raw/fmp_estimates.json'
    def peer(t, name):
        st = market.stats(t, str(RAWC/f'stats_{t}.html')); g = re.search(r'Revenue \(ttm\) [\d.,]+[BMT] ([+-][\d.,]+)%', market.text(str(RAWC/f'overview_{t}.html'))); return (name, t, st['ev'], st['rev'], st['gp'], st['ebitda'], float(g[1])/100 if g else None, f'StockAnalysis statistics page, companies/FRVO/data/raw/stats_{t}.html')
    return dict(ticker='FRVO', name='Fervo Energy', cur='USD', gaap='US GAAP', ppy=4, stub=1, last_actual='2026-09-30', price=round(price, 2), price_date=date, price_src='StockAnalysis daily history, shared/data/raw/px_FRVO.json', fy_label=lambda d: f'FY{d:%y}',
        segments=PJ, hist=H, sources=src, ppe_classes=[('plant', 'Plants, wells, land', 'straight'), ('well', 'Replacement wells', 'straight')],
        debt=[('gr', 'Project Granite, blocks 1-3'), ('me', 'Mercuria credit line'), ('go', 'Google loan'), ('nx', 'Loans on later plants'), ('ac', 'Construction bills already accrued'), ('pt', 'Outside owners of blocks 1-3')],
        globals=[('open_ppe_plant', 'Opening plant', '$m', q['ppe'], 'm', 'Balance sheet 30 Sep 2026', Q3), ('open_ppe_well', 'Opening replacement wells', '$m', 0, 'm', 'None yet', Q3), ('open_debt_gr', 'Opening: Project Granite, net of costs', '$m', round(q['k_bank']-30, 3), 'm', '301.6 carried in total, less 30.0 Mercuria. Amount owed is 287.5', Q3), ('open_debt_me', 'Opening: Mercuria', '$m', 30, 'm', '10-Q', Q3), ('open_debt_go', 'Opening: Google loan', '$m', 0, 'm', 'Not signed', DOE), ('open_debt_nx', 'Opening: later loans', '$m', 0, 'm', 'None', JUDG), ('open_debt_ac', 'Opening: accrued construction bills', '$m', q['k_acc'], 'm', 'Balance sheet. Treated as debt because the plant is already in my build-cost total', Q3), ('open_debt_pt', 'Opening: outside owners of blocks 1-3', '$m', q['k_part'], 'm', 'Catalyst 106.4 and Centaurus 113.0, carried outside shareholders\' equity', Q3),
            *[(f'pf_q{i+1}', f'Blocks 1-3 at full output, added to {n}', '$m', round(pf, 3), 'm', 'The last year had $0.4M of sales, too little to measure anything against. EV / sales and the reverse DCF use blocks 1-3 at a full year of output: 95 MW x 83% x $99, about $68M', JUDG) for i, n in enumerate(('Q4 25', 'Q1 26', 'Q2 26', 'Q3 26'))]],
        scalars=scal, series=ser, qinputs=qin, driver_rows=rows, costs=costs,
        shares=dict(basic=[('Class A shares, 5 Nov 2026', fv('sh_a'), '2026-11-05', Q3), ('Class B shares, 5 Nov 2026', fv('sh_b'), '2026-11-05', Q3)], options=[('Options outstanding at 30 Sep 2026 (strike is the May average)', fv('opts'), fv('opt_strike'), Q3+' ; '+P424), ('Share awards at 30 Sep 2026', fv('rsu'), 0, S+'000162828026072482/R53.htm')],
            notes=['Options include 7.3M that vest only at higher share prices or milestones. All are counted. Their future cost is also in stock pay, so there is a small double count.', 'The company can issue 35.1M more shares under its 2026 plan, plus up to 5% a year.', 'No warrants or convertible notes are left.']),
        case_story={'Bear': 'Utah wells cool the way the Nevada pilot did, only slower. The federal loan does not close. Google\'s blocks come one to two years late at $7,100 per kW with interest, the last 99 MW is never built, Corsac and the California contracts are lost, and nobody finances more. Overheads are cut in half.',
            'Base': 'The rock cools twice as fast as the company\'s simulation, and new wells make up for it. Google\'s 396 MW runs by late 2029, about nine months late, at $6,400 per kW with interest. Corsac, two thirds of the late contracts and 1,500 MW of new plants follow by 2036, the first 600 MW of it for Google two years late. Costs fall to $4,400 per kW.',
            'Bull': 'Cooling is close to the simulation. Google\'s blocks open on time at the $5,500 per kW target (plus interest) with the federal loan. The company meets its 1,100 MW target for 2030, Google takes most of its framework, and costs fall to $3,300 per kW. About 4,400 MW run by 2036.'},
        val_note='Half the value comes from a year-5 sale at multiples of EBITDA. A quarter comes from company-wide cash flow at one rate, a quarter from the Projects tab, where each project group has its own rate.', verdict='Avoid at this price', custom_note='Projects tab', custom_value=nav_value,
        extra_tabs={'Projects': projects, 'BlockReturns': block_returns, 'ValuePerMW': mwcheck, 'RockRecord': rock, 'ExitRange': exit_range, 'SaleCheck': sale_check},
        zone_alt=(['Low multiples', 'My multiples', 'High multiples'], lambda m: ('ExitRange!B19', 'ExitRange!D19'), 'The range uses year-5 EBITDA multiples 25% below and 50% above mine, the same rule as for the other companies. Last year\'s sales were $0.4M, so a sales multiple would mean nothing.'),
        frontier=dict(title='the first big new power source since shale gas', story='Drilled heat works almost anywhere with hot rock. By 2036 Fervo runs 10,000 MW, as much steady power as about nine large nuclear reactors, for data centres, factories and towns.',
            rev=8400, rev_why='10,000 MW x 86% of hours x $111. Google\'s framework is 3,000 MW, Cape\'s heat estimate is 8,400 MW and Beaver County has approved 4,000 MW more. All US geothermal today is about 4,000 MW', margin=.42, margin_why='Judgment. Build cost $3,300 per kW and mild cooling: about $950 of sales per kW less $190 running cost, $220 of depreciation and wells, and $140 of overheads and stock pay. Includes no tax credits',
            mult=20, mult_why='Judgment. About 26x after-tax profit for a company still adding 1,500 MW a year. NextEra trades near 21x EBITDA', net_cash=-7000, net_cash_why='About $18B owed to lenders, half of a $35B build, less about $11B for tax credits still to come on plants under ten years old (10,000 MW x 7,500 hours x $34 = $2.5B a year, at 4.5 times)', shares=470, shares_why='324M today, about 35M for stock pay as in the bull case, and about 110M sold at $40 to $60 to fund plants the bull case does not build',
            my_odds=.05, my_odds_why='Judgment. No plant of this type has held its heat for ten years, and building 1,500 MW a year is more than Ormat has built in total. Low odds, but a real path: a buyer, land and cheap federal money exist',
            notes=['US geothermal capacity is about 4,000 MW (3,969 MW in 2024, National Laboratory of the Rockies market report, https://nlr.gov/geothermal/2025-us-geothermal-market-report).']),
        reverse=dict(m0=-.3, m0_why='The true figure today is about -160%. Overheads barely grow, so a straight line from there would charge years of losses that growth removes. From -30% the line crosses zero in about four years, as in my base case', s2c=.43, s2c_why='Set at the company\'s own long-term goal, NOT at my base case: $815 of sales per kW on $3,000 of cost less $1,100 for tax credits. At my base cost (0.24) no growth rate justifies the price, because each new plant earns little more than the discount rate', margins=[.40, .45, .50, .55, .60], verdict=['Is it plausible? The table already grants the company its $3,000 per kW goal, against $7,000 today. Even then the price needs about 55% growth a year for ten years, to roughly 7,000 MW running.', 'Has anyone done it? Ormat took decades to reach 1,358 MW. All US geothermal is about 4,000 MW. Builders of solar and wind have added this much, but with parts that come from factories, not wells.', 'At my base costs the table has no answer. New plants earn only a little more than money costs, so the price would need many times the Google framework (see ValuePerMW).']),
        peers=[peer('ORA', 'Ormat Technologies'), peer('CWEN', 'Clearway Energy'), peer('BEPC', 'Brookfield Renewable'), peer('CEG', 'Constellation Energy'), peer('VST', 'Vistra'), peer('NEE', 'NextEra Energy'), peer('BE', 'Bloom Energy'), peer('OKLO', 'Oklo')], comp_gp=round(68.4-95*.17, 0), comp_ebitda=-123, comp_src='Blocks 1-3 at a full year of output (not reported figures): sales about $68M, running cost about $16M, overheads about $175M with stock pay',
        guidance=[('Revenue', 'Q4 FY26', 4, 6, None, '{rev@fq0}', 'm', 'Company says mid single digits', CALL3), ('Revenue', 'FY27', 60, 80, e(2027), '{rev@fy1}', 'm', 'Low end assumes a long outage early in the year', CALL2), ('Revenue', 'FY28', None, None, e(2028), '{rev@fy2}', 'm', 'One Google unit late in the year. Even on the company\'s own dates 2028 is hard to lift above about $150M', FM), ('Revenue', 'FY29', None, None, e(2029), '{rev@fy3}', 'm', 'Signed plants at full output earn about $380M. Consensus needs plants with no dated contract', FM), ('Revenue', 'FY30', None, None, e(2030), '{rev@fy4}', 'm', 'Consensus needs roughly the 1,100 MW target. I have 606 MW', FM),
            ('Capex', 'Q4 FY26', 450, 500, None, '{capex@fq0}', 'm', 'In range', PR3), ('EBITDA before stock comp', 'FY28', None, None, e(2028, 'ebitdaAvg'), '{ebitda_adj@fy2}', 'm', 'Consensus series looks model-made. Mine includes tax credit income', FM), ('EBITDA before stock comp', 'FY30', None, None, e(2030, 'ebitdaAvg'), '{ebitda_adj@fy4}', 'm', 'Same reason as revenue', FM), ('Net income', 'FY30', None, None, e(2030, 'netIncomeAvg'), '{ni@fy4}', 'm', 'One analyst only', FM)],
        unit_econ=[('MW at year end', 'n0', '{mw_tot}'), ('Sales per kWh sold, $/MWh', 'n2', '{rev_d}/{gwh_tot}*1000'), ('Cash per running kW before replacement wells, $', 'n0', '({rev_d}+{ptc_d}-{om_d})/{mwa_tot}*1000'), ('Replacement wells per running kW, $', 'n0', '{capex_well_d}/{mwa_tot}*1000')],
        hist_kpis=[('k_bank', 'Bank and project debt as reported', 'm'), ('k_acc', 'Construction bills accrued', 'm'), ('k_part', 'Outside owners\' stakes in blocks 1-3', 'm')],
        inputs_note='Cells in black on this tab are formulas that follow the build plan.', summary_notes=['Balance sheet "Debt" holds three things: bank and project loans as reported, accrued construction bills, and outside owners\' stakes in blocks 1-3. All three rank ahead of shareholders.'])
