"""Mobia Medical (MOBI) model configuration. All money in US$ millions unless shown; prices per unit in US$.
Sources: data/research.md, data/processed/facts.csv, data/processed/accounts.csv, prospectus (424B4), 10-Qs for 2026."""
import csv, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'shared/scripts'))
from modelkit import Row, CASES, L, F
import market
P = Path(__file__).parent/'data/processed'; RAWM = Path(__file__).parent/'data/raw'
FACT = {r['id']: r for r in csv.DictReader(open(P/'facts.csv'))}
fv = lambda k: float(FACT[k]['value'])
A_ = 'https://www.sec.gov/Archives/edgar/data/1489993/'
PROS = 'https://www.sec.gov/Archives/edgar/data/0001489993/000162828026032843/mobiamedical-424b4.htm'
S10Q = A_+'000119312526450041/mobi-20260930.htm'
AWD = A_+'000119312526450041/R20.htm'
DEBT = A_+'000119312526450041/R15.htm'
REL = 'https://www.sec.gov/Archives/edgar/data/0001489993/000119312526449807/mobi-ex99_1.htm'
Q1R = A_+'000119312526257552/mobi-20260331.htm'
Q2R = A_+'000119312526344666/mobi-ex99_1.htm'
CALL = 'Q3 2026 call (secondary transcript) https://stockanalysis.com/stocks/mobi/transcripts/730276-q3-2026/'
SA24 = 'StockAnalysis balance sheet page (secondary) https://stockanalysis.com/stocks/mobi/financials/balance-sheet/'
FR27 = 'https://www.govinfo.gov/content/pkg/FR-2026-11-06/html/2026-22739.htm'
FR25 = 'https://www.govinfo.gov/content/pkg/FR-2024-11-27/html/2024-25521.htm'
RULE = 'https://www.hfma.org/wp-content/uploads/2026/11/510160-CY-2027-OPPS-ASC-Final-Rule-Summary.pdf'
G65 = 'https://www.entnet.org/news/aao-hns-summary-of-cy-2027-opps-asc-final-rule/'
CMSF = 'https://www.cms.gov/files/zip/2027-nprm-opps-cost-statistics-files.zip'
CVRC = 'CVRx Q3 2026 call (secondary transcript) https://stockanalysis.com/stocks/cvrx/transcripts/726752-q3-2026/'
UCONN = 'https://pmc.ncbi.nlm.nih.gov/articles/PMC13440776/'
KFF = 'https://www.kff.org/medicare/medicare-advantage-in-2026-enrollment-update-and-key-trends/'
INSP21 = 'https://www.sec.gov/Archives/edgar/data/1609550/000160955022000014/insp-20211231.htm'
INSP25 = 'https://s204.q4cdn.com/356479583/files/doc_financials/2025/ar/Annual-Report-2025-FINAL.pdf'
PAT = 'https://www.sec.gov/Archives/edgar/data/1489993/000148999326000003/filename1.htm'
BR = 'data/processed/base_rates.csv (SEC XBRL frames)'
JUDG = 'Judgment'

def history():
    """The accounts are typed by hand: XBRL holds no 10-K year yet, so the shared history builder stops with an error. US$ thousands as filed."""
    ac = {r['item_usd_thousand']: r for r in csv.DictReader(open(P/'accounts.csv'))}
    QN = {'2025-03-31': '2025Q1', '2025-06-30': '2025Q2', '2025-09-30': '2025Q3', '2025-12-31': '2025Q4', '2026-03-31': '2026Q1', '2026-06-30': '2026Q2', '2026-09-30': '2026Q3'}
    pl = lambda qs: {k: sum(float(ac[i][x]) for x in qs) for k, i in (('rev', 'revenue'), ('cogs', 'cogs'), ('rnd', 'rnd'), ('sga', 'sga'), ('ebit_rep', 'operating_income'), ('ni_rep', 'net_income'))}
    # tax, interest, stock pay, D&A, cash flow. int_inc is everything between operating loss and net loss except interest and tax (fair value changes on notes and warrants, interest earned)
    X = {'2025-03-31': dict(tax=1, int_exp=239, da=31, sbc=201, cfo=-9723, capex=23, cff=32424, eq=211, sh=821.16),
         '2025-06-30': dict(tax=2, int_exp=241, da=32, sbc=404, cfo=-10999, capex=0, cff=11, eq=11, sh=843.168),
         '2025-09-30': dict(tax=1, int_exp=244, da=39, sbc=406, cfo=-11592, capex=236, cff=37, eq=37, sh=858.354),
         '2025-12-31': dict(tax=1, int_exp=243, da=48, sbc=439, cfo=-13381, capex=105, cff=32554, eq=0, sh=884.03),
         '2026-03-31': dict(tax=0, int_exp=357, da=56, sbc=407, cfo=-17728, capex=42, cff=39908, eq=358, sh=918.935),
         '2026-06-30': dict(tax=2, int_exp=254, da=135, sbc=1607, cfo=-15670, capex=1540, cff=138575, eq=134000+182, sh=19089.211),
         '2026-09-30': dict(tax=2, int_exp=257, da=177, sbc=2563, cfo=-12922, capex=58, cff=-3418, eq=124, sh=33302.302)}
    # balance sheets. Payables include accrued items; other current liabilities are the lease and the warranty reserve
    BS = {'2024-12-31': dict(cash=14620, ar=2830, inv=3430, oca=290, ppe=300, onca=620, ap=4143, ocl=457, debt=7090, oncl=1610, equity=8790, assets_rep=22090),
          '2025-12-31': dict(cash=33587, ar=4435, inv=5457, oca=1943+935, ppe=669, onca=1068+55, ap=2223+4854+992+935, ocl=358+844, debt=7130, oncl=948+865, equity=179773-150773, assets_rep=48149),
          '2026-03-31': dict(cash=55725, ar=4854, inv=6049, oca=1590+3496, ppe=738, onca=1001+143, ap=11834-358-1029, ocl=358+1029, debt=7257, oncl=870+882+40728, equity=12025, assets_rep=73596),
          '2026-06-30': dict(cash=177090, ar=5664, inv=6949, oca=2446, ppe=2060, onca=932+143, ap=14472-358-1263, ocl=358+1263, debt=7279, oncl=790+134, equity=172609, assets_rep=195284),
          '2026-09-30': dict(cash=160692, ar=7005, inv=8351, oca=2175, ppe=1941, onca=860+143, ap=3300+7399+2486, ocl=358+1572, debt=7301, oncl=708+134, equity=157909, assets_rep=181167)}
    def make(qs, x, bs):
        o = pl(qs); o['seg_new'] = o['rev']; o['seg_rep'] = 0.0; o['other_opex'] = 0.0
        if x: o.update(tax=x['tax'], int_exp=x['int_exp'], da=x['da'], sbc=x['sbc'], cfo=x['cfo'], capex=x['capex'], acq=0, cfi_oth=0, equity_iss=x['eq'], cff_oth=x['cff']-x['eq'], fx=0, shares_wtd=x['sh'], dcash_rep=x['cfo']-x['capex']+x['cff'])
        else: o.update(tax=0, int_exp=0)
        o['int_inc'] = o['ni_rep']-(o['rev']-o['cogs']-o['rnd']-o['sga'])+o['int_exp']+o['tax']
        if bs: o.update(bs); o.update(intang=0, goodwill=0, cl=0)
        return {k: v/1e3 for k, v in o.items()}
    Q = {e: make([q], X[e], BS.get(e)) for e, q in QN.items()}
    yr = lambda y: [f'{y}Q{i}' for i in (1, 2, 3, 4)]
    A = {'2024-12-31': make(yr(2024), dict(tax=14, int_exp=970, da=120, sbc=760, cfo=-24315, capex=41, cff=15658, eq=658, sh=800), BS['2024-12-31']),
         '2025-12-31': make(yr(2025), dict(tax=5, int_exp=967, da=150, sbc=1450, cfo=-45695, capex=364, cff=65026, eq=300, sh=851), BS['2025-12-31'])}
    # company measures. Units: Q2 and Q3 2026 reported; the rest are sales / $36,744 (my sum)
    kp = {'2025-03-31': (None, None), '2025-06-30': (181, 18.5), '2025-09-30': (245, 22.5), '2025-12-31': (291, None), '2026-03-31': (328, 30.5), '2026-06-30': (367, 35.5), '2026-09-30': (425, 40)}
    cash = {'2025-03-31': 37.298, '2025-06-30': 26.310, '2025-09-30': 14.519}
    for e, (u, t) in kp.items():
        if u: Q[e]['k_u'] = u
        if t: Q[e]['k_t'] = t; Q[e]['k_st'] = Q[e]['rev']/t; Q[e]['k_gt'] = Q[e]['sga']/t
        if e in cash: Q[e]['k_c'] = cash[e]
    A['2025-12-31'].update(k_u=872, k_im=700)
    src = []
    where = {'2024-12-31': (PROS, 'Prospectus quarterly table and MD&A; balance sheet from StockAnalysis (secondary)'), '2025-12-31': (PROS, 'Prospectus; Q4 = year less nine months; balance sheet in the 10-Q for 30 September 2026'), '2025-03-31': (Q1R, 'Q1 2026 10-Q, prior-year columns'), '2025-06-30': (Q2R, 'Q2 2026 filings, prior-year columns'), '2025-09-30': (S10Q, 'Q3 2026 10-Q, prior-year columns'), '2026-03-31': (Q1R, 'Q1 2026 10-Q'), '2026-06-30': (Q2R, 'Q2 2026 filings'), '2026-09-30': (S10Q, 'Q3 2026 10-Q')}
    for fr, H in (('A', A), ('Q', Q)):
        for e, o in H.items():
            for k, v in o.items():
                if not k.endswith('_rep'): src.append((k, fr, e, v, where[e][1], '', where[e][0], '2026-12-24'))
    for k, r in FACT.items(): src.append((r['description'], '', r['period_or_asof'], f"{r['value']} {r['unit']}", k, r['type'], r['source_url'], r['note']))
    return {'A': A, 'Q': Q}, src

# ---------------------------------------------------------------- extra tabs
BL = lambda x: None if isinstance(x, str) else '0000FF'
def wid(ws, a, rest, cols='BCDEFGHIJKLM', last=None, w=90):
    ws.column_dimensions['A'].width = a
    for c in cols: ws.column_dimensions[c].width = rest
    if last: ws.column_dimensions[last].width = w

def quarters11(m, ws):
    m.title('Quarters', 'Eleven quarters of results', 'US$ thousands as filed. The model tabs hold only the seven quarters for which cash flow was also published.')
    ac = [x for x in csv.DictReader(open(P/'accounts.csv')) if x['item_usd_thousand'] != 'source_url']; qs = [k for k in ac[0] if k != 'item_usd_thousand']; m.head(ws, 4, ['US$ thousands', *qs]); r = 4; R = {}
    for x in ac:
        r += 1; R[x['item_usd_thousand']] = r; m.put(ws, r, 1, x['item_usd_thousand'].replace('_', ' ').capitalize())
        for j, k in enumerate(qs): m.put(ws, r, 2+j, float(x[k]), 'n0', '0000FF')
    for lab, f, n0 in [('Sales growth on the year before', lambda c, p, y: f"={c}{R['revenue']}/{y}{R['revenue']}-1", 4), ('Sales growth on the quarter before', lambda c, p, y: f"={c}{R['revenue']}/{p}{R['revenue']}-1", 1), ('Gross margin', lambda c, p, y: f"={c}{R['gross_profit']}/{c}{R['revenue']}", 0), ('Selling and overhead / sales', lambda c, p, y: f"={c}{R['sga']}/{c}{R['revenue']}", 0), ('Check: operating income adds up (zero)', lambda c, p, y: f"={c}{R['revenue']}-{c}{R['cogs']}-{c}{R['rnd']}-{c}{R['sga']}-{c}{R['operating_income']}", 0)]:
        r += 1; m.put(ws, r, 1, lab)
        for j in range(n0, len(qs)): m.put(ws, r, 2+j, f(L(2+j), L(1+j), L(max(1, j-2))), 'n0' if 'Check' in lab else 'p')
    wid(ws, 40, 11, 'BCDEFGHIJKL')

def payers(m, ws):
    m.title('Payers', 'Who pays, how often they say yes, and what the hospital keeps', 'The company discloses no payer mix and no approval rate. The mix is my estimate, held to two facts: at most about 418 Medicare claims for some 700 implants in 2025, and 55% of people in Medicare are in private plans.')
    r = 4; m.head(ws, r, ['What a hospital keeps on one Medicare outpatient case (US$)', '2026 and 2027, now', 'If moved to the next group, 2027 rate', 'Note'])
    a = r+1
    for lab, x, y, why in [('Medicare payment', 45000.50, 35071.57, 'New Technology group 1580, final for 2026 and 2027. Next group down is 5465: final 2027 rate, slightly under the 35,413.65 proposed'), ('Device price', fv('price_unit_q3'), fv('price_unit_q3'), 'Q3 2026 sales / 425 units'), ('Left for theatre, staff and overhead', f'=B{a}-B{a+1}', f'=C{a}-C{a+1}', 'The hospital loses money after the move, before it pays a nurse'),
                           ('Cost of the operation without the device', f'={44239.67}-B{a+1}', f'=B{a+3}', 'Medicare\'s average cost for this code in 2025 claims was 44,240, all products. I take the device price off'), ('Kept after all costs', f'=B{a+2}-B{a+3}', f'=C{a+2}-C{a+3}', ''), ('Device price at which the hospital breaks even', f'=B{a}-B{a+3}', f'=C{a}-C{a+3}', 'A cut of about a quarter from today\'s price'), ('Price change needed', f'=B{a+5}/B{a+1}-1', f'=C{a+5}/C{a+1}-1', '')]:
        r += 1; m.put(ws, r, 1, lab, bold=lab.startswith('Left')); m.put(ws, r, 2, x, 'p' if 'change' in lab else 'n0', BL(x)); m.put(ws, r, 3, y, 'p' if 'change' in lab else 'n0', BL(y)); m.put(ws, r, 4, why)
    m.py0 = a
    r += 2; m.sec(ws, r, 'Payer types in the model', 13); r += 1; m.head(ws, r, ['Line', *m.fyl, 'Note'])
    for n in CASES:
        r += 1; m.sec(ws, r, n, 13)
        for lab, k, f, why in [('Implants paid by traditional Medicare', 'imp_f', 'n0', 'No prior approval. FY26 is the fourth quarter only'), ('Implants paid by private Medicare plans', 'imp_m', 'n0', 'Needs approval each time'), ('Implants paid by commercial plans and Medicaid', 'imp_o', 'n0', 'Needs approval each time; the largest insurers refuse in writing'), ('Approval rate, private Medicare', 'ap_m', 'p', 'CVRx: 51% in 30 days for all such plans in Q3 2026, 60% a quarter before; 12% at the largest insurer against 83% in 2025'), ('Approval rate, commercial and Medicaid', 'ap_o', 'p', ''), ('Chance that Medicare has ended the group', 'drop', 'p', 'By my yearly chance from 2028'), ('Medicare payment if it stays ($)', 'pay', 'n0', ''), ('Medicare payment if it is cut ($)', 'pay2', 'n0', 'Unconfirmed starting point'), ('List price per system ($)', 'pl', 'n0', ''), ('Hospital shortfall per Medicare case ($)', 'gap', 'n0', ''), ('Price realised ($)', 'price', 'n0', 'List price less the part of the shortfall that Mobia gives back'), ('Share of traditional Medicare cases hospitals still do', 'keep', 'p', '')]:
            r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 13, why)
            for y in range(m.Y): m.put(ws, r, 2+y, '='+m.ref(n, k, 'fy', y), f)
    wid(ws, 60, 13, 'BCDEFGHIJKL', 'M', 80); ws.column_dimensions['B'].width = 20; ws.column_dimensions['C'].width = 22; ws.column_dimensions['D'].width = 14

def stock(m, ws):
    m.title('HospitalStock', 'Units sold against units implanted', 'Hospitals buy a starting stock and then reorder. In 2025 about 170 more units were sold than implanted. This tab shows what happens to sales when that stock is run down.')
    r = 4; m.head(ws, r, ['2025', 'Units', 'Note']);
    for lab, v, why in [('Units sold (my sum)', '=32041/36.744', '2025 sales / the Q3 2026 price. The prospectus says units rose 108.1% and sales 104.8%'), ('Units implanted, as the company rounds it', 700, PROS), ('Gap', '=B5-B6', 'Likely hospital stock. The company does not say'), ('Gap as share of units sold', '=B7/B5', '')]:
        r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 2, v, 'p' if 'share' in lab else 'n0', BL(v)); m.put(ws, r, 3, why)
    r += 2; m.head(ws, r, ['Line', *m.fyl, 'Note'])
    for n in CASES:
        r += 1; m.sec(ws, r, n, 13)
        for lab, k, f, why in [('Units implanted', 'imp', 'n0', 'FY26 is the fourth quarter only'), ('Hospital stock at year end', 'hs', 'n0', ''), ('Change in hospital stock', 'dhs', 'n0', 'Minus means hospitals live off stock and Mobia sells fewer than are implanted'), ('Units sold', 'units', 'n0', ''), ('Stock in weeks of implants', 'stk', 'n1', '')]:
            r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 13, why)
            for y in range(m.Y): m.put(ws, r, 2+y, '='+m.ref(n, k, 'fy', y)+('*52' if k == 'stk' else ''), f)
    r += 2; m.sec(ws, r, 'If all hospitals cut stock to five weeks within 2027 (base case)', 13); r += 1; s = r
    for lab, v, f, why in [('Stock at the end of 2026', '='+m.ref('Base', 'hs', 'fy', 0), 'n0', ''), ('Five weeks of 2027 implants', '='+m.ref('Base', 'imp', 'fy', 1)+'*5/52', 'n0', ''), ('Units not bought', f'=B{s}-B{s+1}', 'n0', ''), ('Lost sales in 2027 against implants ($m)', f"=B{s+2}*{m.ref('Base','price','fy',1)}/1000000", 'm', ''), ('As share of base-case 2027 sales', f"=(B{s+2}+{m.ref('Base','dhs','fy',1)})*{m.ref('Base','price','fy',1)}/1000000/{m.ref('Base','rev','fy',1)}", 'p', 'Swing against the base case, which also has some stock building')]:
        m.put(ws, r, 1, lab); m.put(ws, r, 2, v, f); m.put(ws, r, 3, why); r += 1
    m.hsr = s; wid(ws, 52, 12, 'BCDEFGHIJKL', 'M', 80)

def patients(m, ws):
    m.title('Patients', 'Who can use it, who will accept surgery, and what share the model needs', 'Company figures lead to one million people. The next two steps are mine. Blue = input.')
    r = 4; m.head(ws, r, ['Step', 'People', 'Share of step before', 'Where it comes from']); st = {}
    for k, lab, v, sh, why in [('surv', 'US stroke survivors', 10e6, None, 'Prospectus'), ('clot', 'Clot-type stroke, the approved kind', 9e6, 1, 'Prospectus'), ('arm', 'Moderate to severe lasting arm weakness', 4e6, 1, 'Prospectus'), ('ini', '"Initial" market in the company\'s words', 1e6, 1, 'Prospectus. The cut from 4 million is not shown as a sum'),
                               ('fit', 'Fit the trial\'s arm score and can start therapy', None, .77, 'Trial: of 195 people who agreed, 31 were outside the score range and 13 had too little hand movement. That leaves 77%'), ('acc', 'Accept an implant when offered', None, .15, 'My judgment. In the trial 32 of about 151 who qualified withdrew before surgery, but those people had already volunteered. Most survivors have left specialist care and will never be asked')]:
        r += 1; st[k] = r; m.put(ws, r, 1, lab); m.put(ws, r, 2, v if v else f'=B{r-1}*C{r}', 'n0', '0000FF' if v else None)
        if sh == 1: m.put(ws, r, 3, f'=B{r}/B{r-1}', 'p')
        elif sh: m.put(ws, r, 3, sh, 'p', '0000FF')
        m.put(ws, r, 4, why)
    r += 1; m.put(ws, r, 1, 'New people each year at the same rates'); m.put(ws, r, 2, f"=50000*C{st['fit']}*C{st['acc']}", 'n0'); m.put(ws, r, 4, '50,000 new "initial" patients a year (prospectus)'); st['new'] = r
    r += 1; m.put(ws, r, 1, 'Realistic pool to the end of 2036', bold=True); m.put(ws, r, 2, f"=B{st['acc']}+10*B{st['new']}", 'n0', bold=True); st['pool'] = r
    r += 2; m.head(ws, r, ['Line', *m.fyl, 'Note']); m.ptr = {}
    for n in CASES:
        r += 1; m.sec(ws, r, n, 13)
        r += 1; m.put(ws, r, 1, 'New implants in the year'); a = r; m.ptr[n] = {'imp': r}
        for y in range(m.Y): m.put(ws, r, 2+y, '='+m.ref(n, 'impy', 'fy', y), 'n0')
        m.put(ws, r, 13, 'FY26 is the full year here')
        r += 1; m.put(ws, r, 1, 'Implanted so far, running total')
        for y in range(m.Y): m.put(ws, r, 2+y, f'=1000+SUM($B{a}:{L(2+y)}{a})', 'n0')
        r += 1; m.put(ws, r, 1, 'Share of the 1 million, running total')
        for y in range(m.Y): m.put(ws, r, 2+y, f"={L(2+y)}{r-1}/$B${st['ini']}", 'p1')
        r += 1; m.put(ws, r, 1, 'Share of the realistic pool, running total', bold=True); m.ptr[n]['pool'] = r
        for y in range(m.Y): m.put(ws, r, 2+y, f"={L(2+y)}{r-2}/$B${st['pool']}", 'p', bold=True)
        r += 1; m.put(ws, r, 1, 'Implants in the year / new "initial" patients that year'); m.ptr[n]['yr'] = r
        for y in range(m.Y): m.put(ws, r, 2+y, f'={L(2+y)}{a}/50000', 'p')
    m.pts = st; wid(ws, 56, 12, 'BCDEFGHIJKL', 'M', 60); ws.column_dimensions['B'].width = 14

def territories(m, ws):
    H = history()[0]['Q']; l4 = sorted(H)[-4:]; TT = [round(sum(H[x]['rev'] for x in l4), 3), round(sum(H[x]['sga'] for x in l4), 3)]
    m.title('Territories', 'Does a territory earn its keep?', 'The most important table in this model. A territory must sell more than it costs. Today it does not, and peers show how long the gap took to close.')
    r = 4; m.head(ws, r, ['Mobia, a quarter', 'Active territories (average)', 'Sales each ($000)', 'Selling and overhead each ($000)', 'Units each', 'Note'])
    for e, lab in (('2025-06-30', 'Q2 2025'), ('2025-09-30', 'Q3 2025'), ('2026-03-31', 'Q1 2026'), ('2026-06-30', 'Q2 2026'), ('2026-09-30', 'Q3 2026')):
        r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 2, '='+m.h('Q', 'k_t', e), 'm'); m.put(ws, r, 3, '='+m.h('Q', 'k_st', e)+'*1000', 'n0'); m.put(ws, r, 4, '='+m.h('Q', 'k_gt', e)+'*1000', 'n0'); m.put(ws, r, 5, f"={m.h('Q','k_u',e)}/B{r}", 'n1')
        m.put(ws, r, 6, {'2026-03-31': 'Territory count is my estimate'}.get(e, ''))
    r += 2; m.head(ws, r, ['Peers, a year', 'Territories (average or year end)', 'Sales each ($m)', 'Selling and overhead each ($m)', 'Sales ($m)', 'Source']); m.tp = {}
    for lab, t, s, g, src in [('Mobia, four quarters to Q3 2026 (year end)', 42.25, TT[0], TT[1], REL), ('Mobia, Q3 2026 x 4 (average)', 40, 15.616*4, 28.983*4, REL), ('Inspire 2018 (year end)', 46, 50.6, 53.5, 'Inspire Q4 2018 release; SEC XBRL'), ('Inspire 2021 (average of 107 and 157)', 132, 233.4, 202.6, INSP21), ('Inspire 2025 (average of 335 and 295)', 315, 912.0, 624.6, INSP25), ('CVRx 2026 (56 US territories, Q3 US sales x 4; 2025 overhead)', 56, 52.0, 88.5, 'CVRx Q3 2026 release; SEC XBRL')]:
        r += 1; m.tp[lab[:12]] = r; m.put(ws, r, 1, lab); m.put(ws, r, 2, t, 'n0', '0000FF'); m.put(ws, r, 5, s, 'm', '0000FF'); m.put(ws, r, 3, f'=E{r}/B{r}', 'n2'); m.put(ws, r, 4, round(g, 1) if False else f'={g}/B{r}', 'n2'); m.put(ws, r, 6, src)
    r += 2; m.head(ws, r, ['Model', *m.fyl[1:], 'Note']); m.tr = {}
    for n in CASES:
        r += 1; m.sec(ws, r, n, 12); m.tr[n] = {}
        for lab, k, f, fn in [('Active territories (average)', 'act', 'n0', lambda y, n=n: m.ref(n, 'act', 'fy', y)), ('Implants per territory', 'ipt', 'n0', lambda y, n=n: m.ref(n, 'ipt', 'fy', y)), ('Sales per territory ($m)', 'spt', 'n2', lambda y, n=n: f"{m.ref(n,'rev','fy',y)}/{m.ref(n,'act','fy',y)}"), ('Selling and overhead per territory ($m)', 'gpt', 'n2', lambda y, n=n: f"{m.ref(n,'sga','fy',y)}/{m.ref(n,'act','fy',y)}"), ('Sales per territory needed to break even ($m)', 'npt', 'n2', lambda y, n=n: f"({m.ref(n,'sga','fy',y)}+{m.ref(n,'rnd','fy',y)})/({m.ref(n,'gp','fy',y)}/{m.ref(n,'rev','fy',y)})/{m.ref(n,'act','fy',y)}")]:
            r += 1; m.tr[n][k] = r; m.put(ws, r, 1, lab)
            for y in range(1, m.Y): m.put(ws, r, 1+y, '='+fn(y), f)
    wid(ws, 60, 14, 'BCDEFGHIJK', 'L', 70)

def cashneed(m, ws):
    m.title('CashNeed', 'Sales, costs, and the money still to be raised', 'Growth alone is not enough. This tab sets sales beside costs each year and adds up the cash burned and the shares issued to pay for it.')
    r = 4; m.head(ws, r, ['Line', *m.fyl, 'Note']); m.cn = {}
    for n in CASES:
        r += 1; m.sec(ws, r, n, 13); m.cn[n] = {}
        for lab, k, f, fn, why in [('Sales', 'rev', 'm', lambda y, n=n: m.ref(n, 'rev', 'fy', y), 'FY26 here is the full year, three quarters reported'), ('All costs, stock pay included', 'cost', 'm', lambda y, n=n: f"{m.ref(n,'rev','fy',y)}-{m.ref(n,'ebit','fy',y)}", ''), ('Sales less costs', 'ebit', 'm', lambda y, n=n: m.ref(n, 'ebit', 'fy', y), ''), ('Free cash flow', 'fcf', 'm', lambda y, n=n: m.ref(n, 'fcf', 'fy', y), ''), ('New shares sold for cash ($m)', 'rs', 'm', lambda y, n=n: f"{m.ref(n,'raise_s','fy',y)}+{m.ref(n,'raise_x','fy',y)}", ''), ('Price they are sold at ($)', 'px', 'px', lambda y, n=n: m.ref(n, 'px', 'fy', y), ''), ('Cash at year end', 'cash', 'm', lambda y, n=n: m.ref(n, 'cash', 'fy', y), ''), ('Diluted shares (m)', 'sh', 'm', lambda y, n=n: m.ref(n, 'sh', 'fy', y), '')]:
            r += 1; m.cn[n][k] = r; m.put(ws, r, 1, lab, bold=k == 'ebit'); m.put(ws, r, 13, why)
            for y in range(m.Y): m.put(ws, r, 2+y, '='+fn(y), f, bold=k == 'ebit')
        c = m.cn[n]; r += 1; c['tot'] = r; m.put(ws, r, 1, 'Raised in all, 2027 to 2036 ($m)'); m.put(ws, r, 2, f"=SUM(C{c['rs']}:L{c['rs']})", 'm')
        r += 1; c['burn'] = r; m.put(ws, r, 1, 'Cash burned in the loss years, 2027 on ($m)'); m.put(ws, r, 2, f"=-SUMIF(C{c['fcf']}:L{c['fcf']},\"<0\")", 'm')
        r += 1; c['g5'] = r; m.put(ws, r, 1, 'Sales growth a year, FY26 to FY31'); m.put(ws, r, 2, f"=(G{c['rev']}/B{c['rev']})^(1/5)-1", 'p')
    r += 2; m.sec(ws, r, 'Growth test for the list: at least 15% a year for five years in the bull case', 13); r += 1; m.put(ws, r, 1, 'Bull case, FY26 to FY31'); m.put(ws, r, 2, f"=B{m.cn['Bull']['g5']}", 'p', bold=True); m.put(ws, r, 3, f"=IF(B{r}>=0.15,\"Pass\",\"Fail\")"); m.cn['test'] = r
    wid(ws, 48, 11, 'BCDEFGHIJKL', 'M', 60)

def launches(m, ws):
    m.title('LaunchPaths', 'What happened to device makers that looked like this', 'Losers are included. Sales in US$ millions from SEC filings.')
    rows = [r for r in csv.DictReader(l for l in open(P/'base_rates.csv') if not l.startswith('#'))]
    r = 4; m.head(ws, r, ['US device makers: first year with $40M to $80M of sales after growth of 50% or more, 2010 to 2020', 'Year', 'Sales', 'Growth that year', 'Sales later', 'Later year', 'Growth a year after', 'Note']); a = r+1
    for x in rows:
        r += 1; m.put(ws, r, 1, x['company']); m.put(ws, r, 2, int(x['start_year']), '0'); m.put(ws, r, 3, float(x['start_sales']), 'm', '0000FF'); m.put(ws, r, 4, float(x['growth_in_start_year']), 'p', '0000FF'); m.put(ws, r, 5, float(x['end_sales']), 'm', '0000FF'); m.put(ws, r, 6, int(x['end_year']), '0')
        if x['growth_a_year_after']: m.put(ws, r, 7, f'=(E{r}/C{r})^(1/(F{r}-B{r}))-1', 'p')
        m.put(ws, r, 8, x['note'])
    b = r; r += 2; m.lp = {}
    k = [f"({m.ref(n,'rev','fy',5)}/{m.ref(n,'rev','fy',0)})" for n in CASES]; m.head(ws, 4, ['Year-five multiple', 'Counts as bear', 'Counts as base', 'Counts as bull'], 9)
    for q in range(a, b+1):
        x = f'$I{q}'; m.put(ws, q, 9, f'=IF(G{q}="",0,(1+G{q})^5)', 'n1'); m.put(ws, q, 10, f'=IF({x}<={k[0]},1,IF({x}<{k[1]},({k[1]}-{x})/({k[1]}-{k[0]}),0))', 'n2'); m.put(ws, q, 12, f'=IF({x}>={k[2]},1,IF({x}>{k[1]},({x}-{k[1]})/({k[2]}-{k[1]}),0))', 'n2'); m.put(ws, q, 11, f'=1-J{q}-L{q}', 'n2')
    for j, n in enumerate(CASES): m.put(ws, b+1, 10+j, f'=AVERAGE({L(10+j)}{a}:{L(10+j)}{b})', 'p', bold=True)
    m.put(ws, b+1, 9, 'Odds used', bold=True)
    for k, lab, f in [('n', 'Companies', f'=COUNTA(A{a}:A{b})'), ('n35', 'Grew 35% a year or more', f'=COUNTIF(G{a}:G{b},">=0.35")'), ('n15', 'Grew about 15% a year or more', f'=COUNTIF(G{a}:G{b},">=0.148")'), ('lo', 'Grew less, shrank or failed', f'=B{r}-B{r+2}'), ('win', 'Grew as fast as my bull case or faster', f"=COUNTIF(G{a}:G{b},\">=\"&(("+m.ref('Bull', 'rev', 'fy', 5)+"/"+m.ref('Bull', 'rev', 'fy', 0)+")^(1/5)-1))"), ('med', 'Middle company, growth a year', f'=(LARGE(G{a}:G{b},16))')]:
        m.lp[k] = r; m.put(ws, r, 1, lab, bold=True); m.put(ws, r, 2, f, 'p' if k == 'med' else 'i', bold=True); r += 1
    m.put(ws, r, 1, 'Not in the list: Axonics jumped over the band (13.8 in 2019 to 111.5 in 2020). Later starters are not yet five years old. A few of these grew partly by buying others.'); r += 2
    m.head(ws, r, ['Neurostimulator launches, years after sales first passed about $40M', 'Year 0', '1', '2', '3', '4', '5', 'What happened']);
    for lab, v, why in [('Inspire (2018)', [50.6, 82.0, 115.4, 233.4, 407.9, 624.8], 'Won: 18 insurers had written approval policies at year 0. Now 1.4 times sales'), ('Nevro (2015)', [69.6, 228.5, 326.7, 387.3, 390.3, 362.0], 'Stalled near $400M, lost money in every year but one, sold in April 2025 for about $250M'), ('Silk Road (2019)', [63.4, 75.2, 101.5, 138.6, 177.1], 'Bought in 2024 for $1.1B, 6.4 times sales'), ('NeuroPace (2020)', [41.1, 45.2, 45.5, 65.4, 79.9, 100.0], 'Two flat years, then steady. Now 3.2 times sales'), ('CVRx (2023)', [39.3, 51.3, 56.7, 56.5], 'Stalled when private Medicare plans refused. Now 0.2 times sales. Last figure is 2026 guidance')]:
        r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 8, why)
        for j, x in enumerate(v): m.put(ws, r, 2+j, x, 'm', '0000FF')
    for n in CASES:
        r += 1; m.put(ws, r, 1, f'Mobia (2026), {n.lower()} case', bold=True)
        for y in range(6): m.put(ws, r, 2+y, '='+m.ref(n, 'rev', 'fy', y), 'm', bold=True)
    ws.column_dimensions['A'].width = 74; ws.column_dimensions['H'].width = 90
    for c in 'BCDEFGIJKL': ws.column_dimensions[c].width = 13

EXIT_ROWS = [('Bear, sale at the end of FY27', 'Bear', 1, .5, 'sale_x', .6, 'Mobia loses money today on sales under $100M: 0.5 times the middle. A sale of the whole company, not a wind-up'), ('Bear, FY31, if the board does not sell', 'Bear', 5, .5, 'exit_s5', .6, 'No weight in the value'), ('Base, FY31', 'Base', 5, 1, 'exit_s5', 3.4, 'Before: middle of 14 listed peers plus Nevro'), ('Bull, FY31', 'Bull', 5, 1, 'exit_s5', 6.5, 'Before: average of four takeovers'),
    ('Bear, FY36', 'Bear', 10, .5, 'exit_s10', .6, 'Moves only the ten-year return'), ('Base, FY36', 'Base', 10, 1, 'exit_s10', 2.2, ''), ('Bull, FY36', 'Bull', 10, 1, 'exit_s10', 3.8, '')]
NOTES = ['Industry ratio: my fourteen listed device makers sell at 0.84 times their own formula value today, from 0.06 (CVRx) to 2.98 (Glaukos). It counts to the power one third, so all multiples fall 6%.', 'Growth in the year after FY36 is the first step of the fade to long-run growth.']
def exitmult(m, ws):
    """Year-five and year-ten sale multiples by the shared formula (shared/scripts/fair_multiple.py), worked out live from each case's own growth and margins."""
    m.title('ExitMultiple', 'How the sale multiples are set', 'Shared rule of 26 December 2026: what past companies sold for with the same growth and margins (screen/frontier/multiples.md, section 8). It explains about a third of the spread, so one multiple can be far off.')
    m.head(ws, 4, ['Case and year', 'Growth that year', 'Growth the year after', 'Gross margin', 'Operating margin after stock pay', 'Formula, middle', 'Times the industry ratio, to the power one third', 'Part of it used', 'Result', 'Used in the model', 'Before 26 December 2026', 'Note']); r = 4; bad = []; pe = list(csv.reader(open(P/'industry_peers.csv')))[1:]; Q = 4+len(EXIT_ROWS)+2+len(NOTES)+3+len(pe)
    for lab, n, y, fac, key, old, why in EXIT_ROWS:
        r += 1; R = lambda k, z: m.ref(n, k, 'fy', z); tg = f"{n}!$D${m.sr['tg']}"; g = f"{R('rev', y)}/{R('rev', y-1)}-1"
        g2 = f"={R('rev', y+1)}/{R('rev', y)}-1" if y < 10 else f'=EXP(LN(1+{tg})+(LN(1+MIN(0.2,MAX({tg},B{r})))-LN(1+{tg}))*10/11)-1'
        for j, v, f in ((1, lab, None), (2, '='+g, 'p1'), (3, g2, 'p1'), (4, f"={R('gp', y)}/{R('rev', y)}", 'p1'), (5, f"={R('ebit', y)}/{R('rev', y)}", 'p1'), (6, f'=MIN(12,1.55*EXP(2.4*(MIN(0.6,MAX(-0.2,B{r}))+2*MIN(0.6,MAX(-0.2,C{r})))/3+1.5*(MIN(0.7,MAX(0.2,D{r}))-0.2)+1.75*MIN(0.3,MAX(0,E{r}))))', 'n2'), (7, f'=MIN(12,F{r}*MIN(2,MAX(0.5,$H${Q}))^(1/3))', 'n2'), (8, fac, 'n2'), (9, f'=G{r}*H{r}', 'n2'), (10, f"={n}!$D${m.sr[key]}", 'n2'), (11, old, 'n2'), (12, why, None)): m.put(ws, r, j, v, f)
        bad.append(f'ABS(I{r}-J{r})')
    r += 2; m.put(ws, r, 1, 'Largest gap between the rule and the model input'); m.put(ws, r, 9, f"=MAX({','.join(bad)})", 'n2'); m.checks.append(('Sale multiples follow the shared formula (within 0.05)', f'=ExitMultiple!I{r}<0.05'))
    for x in NOTES: r += 1; m.put(ws, r, 1, x)
    r += 2; m.head(ws, r, ['Listed peers, December 2026', 'Growth this year', 'Growth next year', 'Gross margin', 'Operating margin after stock pay', 'Formula, middle', 'EV / sales today', 'Ratio of the two', '', '', '', 'Source']); a = r+1
    for x in pe:
        r += 1; v = [float(z) for z in x[1:6]]
        for j, z, f in ((1, x[0], None), (2, v[1], 'p1'), (3, v[2], 'p1'), (4, v[3], 'p1'), (5, v[4], 'p1'), (6, f'=MIN(12,1.55*EXP(2.4*(MIN(0.6,MAX(-0.2,B{r}))+2*MIN(0.6,MAX(-0.2,C{r})))/3+1.5*(MIN(0.7,MAX(0.2,D{r}))-0.2)+1.75*MIN(0.3,MAX(0,E{r}))))', 'n2'), (7, v[0], 'n2'), (8, f'=MIN(40,MAX(0.2,G{r}))/F{r}', 'n2'), (12, x[6]+', '+x[7], None)): m.put(ws, r, j, z, f, '0000FF' if j in (2, 3, 4, 5, 7) else None)
    r += 1; assert r == Q; m.put(ws, r, 1, 'Industry ratio: the middle one', bold=True); m.put(ws, r, 8, f'=MEDIAN(H{a}:H{r-1})', 'n2', bold=True)
    ws.column_dimensions['A'].width = 52; ws.column_dimensions['L'].width = 90
    for c in 'BCDEFGHIJK': ws.column_dimensions[c].width = 15

def bearsale(m, ws):
    m.title('BearSale', 'Bear case: when should the board sell?', 'A board should take the best route open to it. Value today of a sale at the end of each year, at 1.5 times sales (shared formula at the numbers of 2027), plus cash, less debt.')
    r = 4; m.head(ws, r, ['Line', *m.fyl[1:], 'Note']); n = 'Bear'; R = {}
    for k, lab, f, fn in [('rev', 'Sales', 'm', lambda y, c: '='+m.ref(n, 'rev', 'fy', y)), ('cash', 'Cash less debt', 'm', lambda y, c: f"={m.ref(n,'cash','fy',y)}-{m.ref(n,'debt','fy',y)}"), ('fcf', 'Free cash flow', 'm', lambda y, c: '='+m.ref(n, 'fcf', 'fy', y)), ('eq', 'Sale price plus net cash', 'm', lambda y, c: f"={n}!$D${m.sr['sale_x']}*{c}5+{c}6"), ('ps', 'Per share then', 'px', lambda y, c: f"=MAX(0.01,{c}8/{m.ref(n,'sh','fy',y)})"), ('pv', 'Per share today', 'px', lambda y, c: f"={c}9/(1+{n}!$D${m.sr['wacc']})^(({m.ref(n,'rev','fy',y).split('!')[0]}!{L(m.col['fy',y])}$5-{m.G['valdate']})/365)")]:
        r += 1; R[k] = r; m.put(ws, r, 1, lab, bold=k == 'pv')
        for y in range(1, m.Y): m.put(ws, r, 1+y, fn(y, L(1+y)), f, bold=k == 'pv')
    m.put(ws, 12, 1, 'The bear case uses the sale at the end of 2027. Medicare publishes its final 2028 rate in November 2027, and the board has then seen a year of refusals. Waiting only burns cash. Nevro fetched 0.6 times sales. If no buyer comes, 0.2 times sales (CVRx today) is the market price.'); m.bs = R
    wid(ws, 40, 12, 'BCDEFGHIJK', 'L', 60)

def sale27(m, si):
    c = L(m.col['fy', 1]); x = lambda k: f"{c}{m.pos[k]}"; sc = lambda k: f'$D${m.sr[k]}'
    return f"=MAX(0.01,({sc('sale_x')}*{x('rev')}+{x('cash')}-{x('debt')}+{sc('other_claims')})/{x('sh')})/(1+{sc('wacc')})^(({c}$5-{m.G['valdate']})/365)"

def extra_charts():
    """Adds company charts each time the build draws the standard set. Wraps charts.run in memory, for MOBI only."""
    ch = sys.modules.get('charts')
    if ch is None or getattr(ch, '_mobi', False): return
    base = ch.run; ch._mobi = True
    def run(t):
        base(t)
        if t == 'MOBI': draw(ch)
    ch.run = run
def draw(ch):
    plt = ch.plt; r = json.loads((P/'results.json').read_text()); out = Path(__file__).parent/'charts'; B = r['rows']; ys = r['fyl']
    f, a = plt.subplots(figsize=(7.4, 3.5))
    for lab, v, c, dx in [('Inspire, from 2018', [50.6, 82.0, 115.4, 233.4], '#0f9d7a', 0), ('Nevro, from 2015', [69.6, 228.5, 326.7, 387.3, 390.3, 362.0], '#8e6bbf', 0), ('Silk Road, from 2019', [63.4, 75.2, 101.5, 138.6, 177.1], '#c98a1b', 0), ('NeuroPace, from 2020', [41.1, 45.2, 45.5, 65.4, 79.9, 100.0], '#7f8fa6', 0), ('CVRx, from 2023', [39.3, 51.3, 56.7, 56.5], '#b5483a', 0)]:
        a.plot(range(len(v)), v, color=c, lw=1.5, marker='o', ms=3, label=lab)
    for n in CASES: a.plot(range(6), [B[n]['rev'][y] for y in ys[:6]], color=ch.CASE[n], lw=2.4, ls='--'); a.text(5.06, B[n]['rev'][ys[5]], f'Mobia {n.lower()}', color=ch.CASE[n], fontsize=8.5, va='center')
    a.text(2.9, 245, 'Inspire reached 625\nin year 5', fontsize=7.5, color='#0f9d7a', va='bottom', ha='right'); a.set_xlim(-.1, 5.85); a.set_ylim(0, 420); a.set_xticks(range(6)); a.set_xlabel('Years after sales first passed about $40M'); a.set_ylabel('Sales, US$ m'); a.legend(fontsize=7.5, loc='upper left'); a.set_title('Mobia\'s three cases against five implant launches'); f.tight_layout(); plt.savefig(out/'paths.png'); plt.close()
    f, ax = plt.subplots(1, 2, figsize=(7.6, 3.1)); yy = ys[1:]
    x0 = ['Q2 25', 'Q3 25', 'Q1 26', 'Q2 26', 'Q3 26']; s0 = [361*4/1e3, 401*4/1e3, 396*4/1e3, 380*4/1e3, 390*4/1e3]; g0 = [786*4/1e3, 16.828/22.5*4, 25.186/30.5*4, 26.886/35.5*4, 28.983/40*4]
    ax[0].plot(x0+yy, s0+[B['Base']['rev'][y]/B['Base']['act'][y] for y in yy], color=ch.CASE['Base'], lw=2, label='Sales each'); ax[0].plot(x0+yy, g0+[B['Base']['sga'][y]/B['Base']['act'][y] for y in yy], color='#b5483a', lw=2, label='Selling and overhead each'); ax[0].axvline(4.5, color='#999', lw=.8, ls=':'); ax[0].set_ylim(0, 3.7); ax[0].set_title('Per active territory, base case\n(US$ m a year)', fontsize=9.5); ax[0].legend(fontsize=7.5, loc='lower right')
    for n in CASES: ax[1].plot(yy, [B[n]['ipt'][y] for y in yy], color=ch.CASE[n], label=n)
    ax[1].axhline(40, color='#999', lw=.8, ls='--'); ax[1].text(.1, 35.2, 'about 40 a year now', fontsize=7.5, color='#555'); ax[1].set_ylim(bottom=0); ax[1].set_title('Implants a year per active territory', fontsize=9.5); ax[1].legend(fontsize=7.5)
    for x in ax: x.tick_params(axis='x', rotation=60, labelsize=7)
    f.tight_layout(); plt.savefig(out/'territory.png'); plt.close()

def peer_rows():
    nm = {'INSP': 'Inspire Medical', 'NPCE': 'NeuroPace', 'CVRX': 'CVRx', 'LIVN': 'LivaNova', 'PRCT': 'PROCEPT BioRobotics', 'GKOS': 'Glaukos', 'AXGN': 'Axogen', 'SIBN': 'SI-BONE', 'IRTC': 'iRhythm', 'LUNG': 'Pulmonx', 'TMCI': 'Treace Medical', 'CBLL': 'CeriBell', 'BBNX': 'Beta Bionics', 'NVCR': 'NovoCure'}; out = []
    for t, n in nm.items():
        s = market.stats(t, RAWM/f'stats_{t}.html'); g = re.search(r'Revenue \(ttm\) [\d.,]+[BMT] ([+-][\d.,]+)%', market.text(RAWM/f'overview_{t}.html'))
        out.append((n, t, s['ev'], s['rev'], s['gp'], s['ebitda'], float(g[1])/100 if g else None, f'StockAnalysis statistics page, 24 Dec 2026, companies/MOBI/data/raw/stats_{t}.html'))
    return out

def config():
    extra_charts(); H, src = history(); q = H['Q']['2026-09-30']; date, price = market.close('MOBI')
    est = {int(e['date'][:4]): e for e in json.load(open(RAWM/'fmp_estimates.json'))['financial_estimates_annual'] if not e['date'].startswith('2025')}
    (RAWM/'fmp_estimates.csv').write_text('year,rev_avg,eps_avg,ebitda_avg\n'+''.join(f"{y},{est[y]['revenueAvg']/1e6},{est[y]['epsAvg']},{est[y]['ebitdaAvg']/1e6}\n" for y in sorted(est)))
    B = lambda be, ba, bu: {'Bear': be, 'Base': ba, 'Bull': bu}; ser = []
    def s(k, lab, u, f, v, why, source=JUDG, *seed): ser.append((k, lab, u, f, v, why, source, *seed))
    s('qf', 'Share of a full year in this column', '%', 'p', [.25]+[1]*10, 'The 2026 column covers only the fourth quarter', 'n/a')
    # ---- territories
    s('add', 'Active territories added (yearly rate, net)', '#', 'n1', B([18, 9, -6, -5, -2, 0, 0, 0, 0, 0, 0], [18, 15, 12, 9, 8, 7, 6, 5, 4, 4, 4], [18, 19, 18, 16, 14, 12, 11, 10, 8, 7, 6]),
      ['Hiring stops in mid 2027 when approvals fall. Weak territories close in 2028 and 2029', 'The company plans 4 to 5 a quarter, which I keep for Q4 2026. It then slows: the count rose from 18.5 to 40 in five quarters, and the best hospitals are taken first. Ends near 121, or one per 12 target stroke centres. Inspire peaked at 335 territories and cut to 295', 'Above the company\'s present pace for four years, paid for by a share sale'], CALL+'; '+INSP25)
    s('yr', 'Implants of a first-year territory, against a mature one', '%', 'p', [.60]*11, 'Not disclosed. The count nearly doubled in a year while sales per territory held at $390,000, so new ones cannot be far behind older ones, or older ones are improving. The company says "disproportionately more" of growth came from existing customers', CALL)
    # ---- payers
    s('cand', 'Patients put forward per mature territory a year', '#', 'n1', B([66, 65, 64, 64, 64, 64, 64, 64, 64, 64, 64], [66.5, 69.2, 72.3, 75.5, 78.9, 82.5, 85.4, 87.9, 90.1, 91.9, 92.8], [67, 72, 77, 82, 87, 92, 96, 100, 103, 106, 108]),
      ['Hospitals stop putting patients forward when most are refused. At CVRx over 80% of first refusals handled by the customer were dropped', 'Set so that Q4 2026 matches guidance. It then grows about 4.4% a year to 2031, 2.4% after. Past pace: sales per territory rose 8% in five quarters, about 6% a year (361 thousand in Q2 2025, 390 in Q3 2026), though none of that came after Q3 2025 (401). Reasons for a step up: older territories stop being diluted by new ones, a new system, the registry papers from 2027, and Inspire\'s sales per territory, which went from 1.1 to 1.8 to 2.9 million in 2018, 2021 and 2025', 'Follows the Inspire path: more referrals from therapists and a better system'], CALL+'; '+INSP21+'; Territories tab')
    s('mx_m', 'Private Medicare plans, share of patients put forward', '%', 'p', [.39]*11, 'Estimate. 55% of people in Medicare are in private plans, so they should match or exceed traditional Medicare', KFF)
    s('mx_o', 'Commercial plans and Medicaid, share of patients put forward', '%', 'p', [.27]*11, 'Estimate. Trial patients averaged about 60 years of age, so many are too young for Medicare unless disabled. The rest, 34%, is traditional Medicare', JUDG)
    s('ap_m', 'Approved: private Medicare', '%', 'p', B([.54, .38, .30, .30, .31, .32, .33, .34, .35, .35, .35], [.55, .53, .50, .50, .52, .54, .56, .58, .59, .60, .60], [.56, .58, .61, .65, .69, .72, .75, .77, .78, .78, .78]),
      ['UnitedHealthcare and one or two others do to Mobia what they did to CVRx', 'Not disclosed. CVRx reports 51% for all private Medicare plans within 30 days, 60% a quarter earlier. I let some of that squeeze reach Mobia in 2027 and 2028, then a slow repair as papers arrive', 'Registry data and the stroke guideline bring written policies from 2028'], CVRC)
    s('ap_o', 'Approved: commercial and Medicaid', '%', 'p', B([.44, .38, .34, .34, .34, .34, .34, .34, .34, .34, .34], [.45, .45, .45, .47, .50, .53, .56, .58, .59, .60, .60], [.45, .47, .51, .57, .63, .68, .72, .75, .77, .78, .78]),
      ['Written refusals are enforced', 'Not disclosed. UnitedHealthcare, Cigna and Aetna refuse in writing, and Cigna did so again on 15 December 2026. One hospital was still paid for all 21 patients after appeals. A first large policy may open about 2030', 'Two or three national insurers cover it by 2029. Inspire had 18 written policies at this sales level; Mobia has none I could find'], UCONN+'; Cigna policy 0350')
    haz = lambda h: [0, 0]+[round(1-(1-h)**k, 3) for k in range(1, 10)]
    s('drop', 'Chance that Medicare has ended the temporary payment group', '%', 'p', B(haz(.35), haz(.15), haz(.05)),
      ['35% a year from 2028', '15% a year from 2028. The rule keeps a service until claims are sufficient and sets no year limit. The two earlier nerve or vessel stimulators in these groups and the vagus code have had seven yearly reviews I can source. One was a cut of about 10,000 (the phrenic device, 55,000 to 45,000 in 2024), so one in seven. For 2025 Medicare proposed moving both earlier devices to group 5465 and then dropped it. The prospectus says such groups normally last two to three years', '5% a year from 2028'], FR27+'; '+FR25)
    s('pay', 'Medicare outpatient payment per case, group 1580', '$', 'n0', [45000]*11, '45,000.50 every year since 2024, final for 2027. The band has a fixed price', FR27)
    s('pay2', 'Medicare payment if moved to group 5465', '$', 'n0', [35072, 35072, 36100, 37200, 38300, 39500, 40700, 41900, 43100, 44400, 45800], '35,072 in 2027, unconfirmed: a medical society summary gives it, and the Federal Register text does not. Plus 3% a year', G65)
    s('need', 'Hospital cost of the operation, without the device', '$', 'n0', [7500, 7650, 7800, 7960, 8120, 8280, 8450, 8620, 8790, 8960, 9140], 'Weak. Average cost of the code in 2025 claims was 44,240, less the device. Medicare says these claims mix in sleep-apnoea implants. Plus 2% a year', CMSF)
    s('pl', 'List price per system', '$', 'n0', B([36700, 36500, 36000, 35500, 35000, 34500, 34000, 33500, 33000, 32500, 32000], [36750, 36750, 36750, 36750, 36750, 36750, 36750, 36400, 36000, 35600, 35200], [36800, 37000, 37300, 37600, 38000, 38400, 38700, 38700, 38700, 38700, 38700]),
      ['Falls 1% to 1.5% a year', '36,744 in Q3 2026. Flat: price fell about 1.6% in 2025 (units +108.1%, sales +104.8%). From 2033 it slips 1% a year, after the last licensed patent ends in 2032. A copy still needs its own trial and FDA approval, so I do not assume a collapse', 'Rises about 1% a year with a new system'], S10Q+'; '+PAT)
    s('pass', 'Share of the hospital\'s shortfall that Mobia gives back in price', '%', 'p', B([.6]*11, [.5]*11, [.5]*11), 'Judgment. One price list serves all payers, so a cut made for Medicare cases hits every unit', JUDG)
    s('els', 'Medicare cases lost per 1% of price left uncovered', 'x', 'n1', [1.5]*11, 'Judgment. Some hospitals keep going because the patient brings weeks of paid therapy. Others stop', JUDG)
    # ---- units, stock, price
    s('stk', 'Hospital stock, as share of a year of implants', '%', 'p', B([.23, .15, .08, .07, .06, .06, .06, .06, .06, .06, .06], [.235, .21, .18, .16, .14, .13, .12, .11, .10, .10, .10], [.24, .23, .22, .20, .18, .17, .16, .15, .15, .15, .15]),
      ['Hospitals live off the shelf in 2027 and 2028, as some CVRx centres did', 'About 170 more units were sold than implanted in 2025, and I estimate 370 units, or 12 weeks, on shelves in September 2026. It falls to about five weeks as fewer new hospitals open', 'New hospitals keep filling shelves'], PROS+'; '+CVRC)
    s('rr', 'Implants replaced when the battery ends, five years on', '%', 'p', B([.15]*11, [.25]*11, [.35]*11), 'Judgment. The battery lasts about five years. Few people have reached that date. Those who no longer train the arm have little reason to have a second operation', PROS)
    s('rp', 'Price of a replacement generator', '$', 'n0', B([22000]*11, [25000]*11, [27000]*11), 'Not disclosed. The lead stays in place, so I take about two thirds of the system price', JUDG)
    s('uc', 'Cash cost to make one system', '$', 'n0', B([6100, 6100, 6200, 6200, 6200, 6200, 6200, 6200, 6200, 6200, 6200], [6100, 6050, 6000, 5900, 5800, 5700, 5600, 5500, 5450, 5400, 5350], [6100, 6000, 5850, 5700, 5500, 5350, 5200, 5100, 5000, 4900, 4800]), '6,155 in Q3 2026 with depreciation and warranty. The company guides to a gross margin in the low 80s, so I allow only small savings', REL)
    # ---- running costs
    s('fc', 'Field cost per territory, trainees included', '$m a year', 'n2', B([1.0, 1.0, .95, .90, .90, .90, .92, .94, .96, .98, 1.0], [1.0, 1.02, 1.04, 1.05, 1.06, 1.07, 1.08, 1.10, 1.12, 1.14, 1.16], [1.0, 1.05, 1.10, 1.15, 1.20, 1.25, 1.30, 1.35, 1.40, 1.45, 1.50]),
      ['Support staff are cut', 'Not disclosed. Covers one manager, one therapy specialist, commission and travel. About 1% a year net of better use of staff', 'Commission grows with sales'], JUDG)
    s('ov', 'Marketing, payer support and head office (cash)', '$m a year', 'm', B([54, 49, 27, 18, 15, 14, 14, 14, 14, 14, 14], [54, 56, 57, 57, 57, 57, 57, 57, 58, 59, 60], [54, 62, 69, 75, 81, 87, 92, 97, 102, 107, 112]),
      ['Cut by half within two years', 'Selling and overhead was 28.98 in Q3 2026, of which about 2.3 was stock pay. That is 107 a year in cash. I put 54 here and the rest in the field. Held almost flat: the board has to close the gap between a territory\'s sales and its cost', 'Grows with a company four times larger'], REL)
    s('rd', 'Research and development (cash)', '$m a year', 'm', B([10, 9, 5, 4, 3, 3, 3, 3, 3, 3, 3], [10, 12, 13, 14, 15, 16, 17, 18, 19, 20, 20], [10, 14, 18, 22, 26, 30, 34, 38, 42, 46, 50]), ['Next system is dropped', '2.5 in Q3 2026. The IPO set 18.5 aside for research and trials. A new system and a second trial are needed', 'Trials for leg movement and other uses'], REL+'; '+PROS)
    s('sbc_pct', 'Stock compensation as % of sales', '%', 'p', B([.16, .13, .11, .10, .09, .08, .07, .07, .06, .06, .06], [.16, .135, .11, .095, .085, .075, .07, .065, .06, .058, .055], [.16, .13, .105, .09, .08, .075, .07, .065, .06, .058, .055]), '16.4% in Q3 2026. 28.2 of cost on awards already made will be booked over 3.3 years. NeuroPace paid 11% at 100 of sales, Inspire 14% at 912, CVRx 20% at 57', AWD+'; SEC XBRL')
    # ---- capital
    s('capex_core_p', 'Capex as % of sales', '%', 'p', [.03, .025, .022, .02, .02, .02, .02, .02, .02, .02, .02], '1.6 in nine months of 2026, mostly in Q2. Contract makers own the plants', S10Q)
    s('dep_core_r', 'Depreciation rate', '%', 'p', [.35]*11, '0.18 in Q3 2026 on about 2.0 of net plant', S10Q)
    s('amort_d', 'Amortization of intangibles', '$m a year', 'm', [0]*11, 'None on the balance sheet', S10Q)
    s('cash_yield', 'Interest earned on cash', '%', 'p', [.034, .034, .033, .032, .032, .032, .032, .032, .032, .032, .032], '1.445 in Q3 2026 on about 169 is 3.4% a year', S10Q)
    s('eq_raise', 'Shares sold for cash', '$m', 'm', B([0]*11, [0, 100, 0, 0, 90, 0, 0, 0, 0, 0, 0], [0, 150, 0, 0, 0, 0, 0, 0, 0, 0, 0]),
      ['None: the price is too low and the board cuts costs instead', 'Two sales. The first in the second half of 2027, when the company is old enough to sell shares quickly and before cash falls below a year and a half of losses. The second in 2030', 'One larger sale in 2027 to pay for faster hiring'], JUDG)
    RL = json.loads((P/'rules.json').read_text())
    s('px_index', 'Share price path used when shares are issued (multiple of today)', 'x', 'n2', RL['px'], 'By rule (rules.py): the case\'s own worth, in even yearly steps from value today to its own share price in 2031 and then in 2036. I found no source for why buyers would pay more', JUDG)
    for k, lab, v, why in [('ar', 'Receivables', [.135]*11, '13.5% of last twelve months\' sales at Q3 2026, 13.8% at end 2025'), ('inv', 'Inventory', [.17, .16, .15, .14, .13, .125, .12, .12, .12, .12, .12], '16.1% at Q3 2026, 17.0% at end 2025. Purchase orders of 16.8 fall due within a year, about 2,700 units at today\'s cost'), ('oca', 'Other current assets', [.042, .04, .035, .03, .03, .03, .03, .03, .03, .03, .03], '4.2% at Q3 2026'),
                           ('ap', 'Payables and accrued', [.25, .225, .205, .19, .18, .175, .17, .165, .16, .16, .16], '25.4% at Q3 2026, over half of it accrued pay and bonus. Falls as pay shrinks against sales'), ('cl', 'Contract liabilities', [0]*11, 'None'), ('ocl', 'Lease and warranty reserve', [.036, .034, .032, .03, .03, .03, .03, .03, .03, .03, .03], '3.7% at Q3 2026')]:
        s(k+'_pct', lab+' as % of sales', '%', 'p', v, why, S10Q)
    s('repay_hz', 'Repayment: Horizon loan', '$m', 'm', [0, 0, 7.301]+[0]*8, 'Interest only to 1 January 2028, all due by 1 January 2029', DEBT)
    s('rate_hz', 'Interest rate: Horizon loan', '%', 'p', [.14]*11, '0.257 in Q3 2026 on 7.3 of book value, fees included. The floor is 12.25%', DEBT)

    c = lambda k, lab, u, f, v, why, so=JUDG: (k, lab, u, f, v, why, so)
    scal = [c('prob', 'Probability', '%', 'p', RL['prob'], 'By rule (rules.py, LaunchPaths tab). I place each of 31 US device makers that stood where Mobia stands by its year-five sales, as a multiple of year-zero sales, against my three cases. Beyond an end it counts there in full. Between two cases it is shared by distance. No cut for refusing insurers: I have not checked enough of these companies to support one', BR),
        c('wacc', 'Discount rate', '%', 'p', .12, 'The company\'s own secured lender charges at least 12.25%, and shareholders stand behind it. 10-year Treasury 5.03% plus 7 points. One product, no profit, payer risk. Same in every case', DEBT+'; US Treasury 2026-12-23'),
        c('tg', 'Terminal growth', '%', 'p', [.0, .03, .03], 'Nominal economy-like growth; none in the bear'),
        c('tm', 'Terminal operating margin (after stock comp)', '%', 'p', [.03, .12, .20], 'Base assumes a larger owner or years of cost control. Inspire earned 6% on 912 of sales in 2025. Nevro lost money in every year but one, on sales of about 400. LivaNova earns about 18% before depreciation on 1,510. Bull is what Dexcom reached in 2025, on 4,662 of sales', 'SEC XBRL; StockAnalysis, see Comps'),
        c('ronic', 'Return on new capital after year 10', '%', 'p', [.12, .25, .30], 'Little plant is needed'),
        c('tax_rate', 'Tax rate', '%', 'p', .25, 'Federal 21% plus about 4 points of state tax'), c('min_tax', 'Minimum annual cash tax (state)', '$m', 'm', .01, '0.004 in nine months of 2026', S10Q),
        c('nol0', 'Tax losses available at start', '$m', 'm', [60, 150, 170], '127.4 federal at end 2025 plus about 50 in 2026. No study of ownership limits has been done, and the IPO may have triggered one, so the cases differ', A_+'000119312526450041/R17.htm'),
        c('dep_cogs', 'Share of depreciation in cost of revenue', '%', 'p', .30, 'Not disclosed'), c('dep_rnd', 'Share of depreciation in R&D', '%', 'p', .10, 'Not disclosed'), c('am_cogs', 'Share of amortization in cost of revenue', '%', 'p', 1, 'No amortization'),
        c('sbc_cogs', 'Share of stock comp in cost of revenue', '%', 'p', .01, 'Small', AWD), c('sbc_rnd', 'Share of stock comp in R&D', '%', 'p', .10, 'Estimate', AWD),
        c('min_cash', 'Minimum cash before the model issues shares', '$m', 'm', [15, 30, 40], 'About a quarter of a year of costs. I found no minimum-cash clause in the loan note; I did not open the agreement', DEBT),
        c('other_claims', 'Other claims and assets', '$m', 'm', -.3, 'Loan principal is 7.5 against 7.3 in the books, and warrants are 0.1. Leases left out because rent is in costs', S10Q),
        c('hs0', 'Hospital stock, 30 Sep 2026', '#', 'n0', 370, 'Estimate: 170 built in 2025, about 50 before that, and 150 in nine months of 2026 so that stock stays near 12 weeks of implants', PROS), c('ac0', 'Active territories, 30 Sep 2026', '#', 'n1', 42.25, 'The third-quarter average was 40, with 4 to 5 added a quarter', CALL),
        c('im9', 'Implants in the first nine months of 2026', '#', 'n0', 970, 'Estimate: 1,120 units sold less 150 added to hospital stock', JUDG), c('im25', 'Implants in 2025', '#', 'n0', 700, 'Company figure, rounded', PROS), c('im24', 'Implants in 2024', '#', 'n0', 200, 'Estimate. Over 1,000 in all by end 2025, of which about 700 in 2025', PROS), c('im23', 'Implants in 2023', '#', 'n0', 60, 'Estimate', PROS), c('im22', 'Implants in 2022', '#', 'n0', 15, 'Estimate', PROS), c('im21', 'Implants in 2021', '#', 'n0', 5, 'Estimate. Trial implants left out', PROS),
        c('exit_metric', 'Exit multiple basis (1 = EBITDA before stock comp, 2 = sales)', '#', 'i', [2, 2, 2], 'None of the cases earns enough in FY31 for a profit multiple to mean much'),
        c('exit_eb5', 'Year-5 EV / EBITDA (not used)', 'x', 'x', [6, 15, 20], 'Not used'),
        c('exit_s5', 'Year-5 EV / sales', 'x', 'n2', [1.74, 4.65, 5.22], 'Shared formula at each case\'s own growth and margins. Bear: half the middle, and only for the price if the board does not sell. My own figures before 26 December 2026, kept as a test: 0.6 (what Globus paid for Nevro), 3.4 (middle of my 14 listed peers plus Nevro) and 6.5 (average of Nevro 0.6, Silk Road 6.4, Axonics 9.3, Nalu a little under 10)', 'ExitMultiple tab; data/processed/multiple_inputs.json; screen/frontier/multiples.md, section 8'),
        c('sale_x', 'Bear: EV / sales in a sale at the end of FY27', 'x', 'n2', 1.50, 'Half the formula\'s middle at the bear\'s own FY27 growth and margins. Nevro fetched 0.6x, on falling sales near 400. CVRx trades at 0.2x with no buyer', 'ExitMultiple tab; data/processed/multiple_inputs.json; screen/frontier/multiples.md, section 8'),
        c('exit_eb10', 'Year-10 EV / EBITDA (not used)', 'x', 'x', [6, 13, 16], 'Not used'), c('exit_s10', 'Year-10 EV / sales', 'x', 'n2', [1.53, 3.91, 4.84], 'Same formula with FY36 growth and margins. It moves only the ten-year return', 'ExitMultiple tab; data/processed/multiple_inputs.json; screen/frontier/multiples.md, section 8'),
        c('div_ps', 'Dividends per share', '$', 'n2', 0, 'None'), c('w_dcf', 'Weight: DCF', '%', 'p', [0, .25, .25], 'Low. Almost all the profit comes after 2036, so the cash flow model rests on guesses about the far end. In the base case it shows that Mobia is worth nothing on its own cash flows. Bear: none, because the board sells'), c('w_exit', 'Weight: year-5 exit value', '%', 'p', [0, .75, .75], 'What a buyer or the market pays per dollar of sales in 2031. A larger owner can strip out head office and share the sales force: Boston Scientific bought Axonics, Silk Road and Nalu'), c('w_cust', 'Weight: company-specific', '%', 'p', [1, 0, 0], 'Bear only: sale of the company at the end of 2027 (BearSale tab)')]
    ph = lambda k, lab, v, why, so=JUDG: ('ph_'+k, 'Share of annual revenue: '+lab, '%', 'p', [1]+v, why, so)
    qin = [ph('new', 'New systems', [.224, .241, .259, .276, .232, .244, .256, .268], 'Steady growth through the year from the Q4 2026 level. Past quarters grew 12% to 19% on the one before', 'Compare Hist_Q'), ph('rep', 'Replacement generators', [.22, .24, .26, .28, .22, .24, .26, .28], 'Starts near zero')]
    R = Row
    rows = ['Territories: hires become active after nine months, then ramp up', R('act_e', 'Active territories, year end', '#', 'n1', d='={act_e<}+{add}*{qf}', ab='={s.ac0}'), R('act', 'Active territories, average', '#', 'n1', d='=({act_e<}+{act_e})/2'), R('yng', 'of which in their first year', '#', 'n1', d='=MAX(0,({add}+{add<})/2)', d0='={add}'), R('eff', 'Mature-equivalent territories', '#', 'n1', d='={act}-(1-{yr})*{yng}'), R('posts', 'Territories paid for, trainees included', '#', 'n1', d='={act}+0.75*MAX(0,{add})'),
        'Payers: patients put forward x approval, by type', R('ref', 'Patients put forward', '#', 'n0', d='={eff}*{cand}*{qf}'), R('gap', 'Hospital shortfall per traditional Medicare case, weighted by the chance of a cut', '$', 'n0', d='={drop}*MAX(0,{pl}+{need}-{pay2})+(1-{drop})*MAX(0,{pl}+{need}-{pay})'), R('price', 'Price realised per system', '$', 'n0', d='={pl}-{pass}*{gap}'), R('keep', 'Share of traditional Medicare cases hospitals still do', '%', 'p', d='=MAX(0,1-{els}*(1-{pass})*{gap}/{pl})'),
        R('imp_f', 'Implants: traditional Medicare', '#', 'n0', d='={ref}*(1-{mx_m}-{mx_o})*{keep}'), R('imp_m', 'Implants: private Medicare', '#', 'n0', d='={ref}*{mx_m}*{ap_m}'), R('imp_o', 'Implants: commercial and Medicaid', '#', 'n0', d='={ref}*{mx_o}*{ap_o}'), R('imp', 'Implants, all payers', '#', 'n0', d='={imp_f}+{imp_m}+{imp_o}'), R('impy', 'Implants, full calendar year', '#', 'n0', d='={imp}', d0='={s.im9}+{imp}', ab='={s.im25}'), R('ipt', 'Implants per active territory, yearly rate', '#', 'n1', d='={imp}/{act}/{qf}'),
        'Units sold = implants + change in hospital stock', R('hs', 'Hospital stock, year end', '#', 'n0', d='={stk}*{imp}/{qf}', ab='={s.hs0}'), R('dhs', 'Change in hospital stock', '#', 'n0', d='={hs}-{hs<}'), R('units', 'Units sold', '#', 'n0', d='={imp}+{dhs}'), R('rev_new_d', 'New systems revenue', d='={units}*{price}/1000000', ab='seg_new'),
        'Replacements: implants five years earlier', R('k1', 'Implants one year earlier', '#', 'n0', d='={impy<}'), R('k2', 'Implants two years earlier', '#', 'n0', d='={k1<}', d0='={s.im24}'), R('k3', 'Implants three years earlier', '#', 'n0', d='={k2<}', d0='={s.im23}'), R('k4', 'Implants four years earlier', '#', 'n0', d='={k3<}', d0='={s.im22}'), R('k5', 'Implants five years earlier', '#', 'n0', d='={k4<}', d0='={s.im21}'), R('ru', 'Replacement units', '#', 'n0', d='={k5}*{rr}*{qf}'), R('rev_rep_d', 'Replacement revenue', d='={ru}*{rp}/1000000', ab='seg_rep'),
        'Costs in dollars', R('cn_p', 'Cost of systems % of revenue', '%', 'p', d='={uc}/{price}'), R('cr_p', 'Cost of replacements % of revenue', '%', 'p', d='=0.8*{uc}/{rp}'), R('fld', 'Field cost', d='={posts}*{fc}*{qf}'), R('ovh', 'Marketing, payer support and head office', d='={ov}*{qf}'), R('rdx', 'Research and development', d='={rd}*{qf}')]
    costs = [('new', 'Systems', 'cogs', 'new', 'cn_p', None), ('rep', 'Replacement generators', 'cogs', 'rep', 'cr_p', None), ('rd', 'R&D', 'rnd', None, None, 'rdx'), ('fld', 'Field force', 'sga', None, None, 'fld'), ('ovh', 'Marketing, payer support and head office', 'sga', None, None, 'ovh')]
    FM = 'FMP financial-estimates, 2026-12-24 (1 to 3 analysts), companies/MOBI/data/raw/fmp_estimates.json'; e = lambda y, k='revenueAvg', d=1e6: est[y][k]/d
    last4 = sorted(H['Q'])[-4:]; ttm = lambda f: sum(f(H['Q'][x]) for x in last4); gp4 = ttm(lambda o: o['rev']-o['cogs']); ebit4 = ttm(lambda o: o['rev']-o['cogs']-o['rnd']-o['sga'])
    vo, vk, to, tk = 2.135591, 3.42, 7.189968, 8.47; uo = to-vo; rs = .287010; rsc = 3.9
    return dict(ticker='MOBI', name='Mobia Medical', cur='USD', gaap='US GAAP', ppy=4, stub=1, last_actual='2026-09-30', price=round(price, 2), price_date=date, price_src='StockAnalysis daily history, shared/data/raw/px_MOBI.json', fy_label=lambda d: f'FY{d:%y}',
        segments=[('new', 'New systems'), ('rep', 'Replacement generators')], hist=H, sources=src, inputs_note='The FY26 column holds only the fourth quarter. Territory, implant and unit counts are whole numbers, not thousands.', ppe_classes=[('core', 'Equipment', 'declining')], debt=[('hz', 'Horizon term loan (January 2029)')],
        globals=[('open_ppe_core', 'Opening PP&E', '$m', q['ppe'], 'm', 'Balance sheet 30 Sep 2026', S10Q), ('open_debt_hz', 'Opening debt: Horizon loan', '$m', q['debt'], 'm', 'Balance sheet 30 Sep 2026 (principal 7.5)', DEBT)],
        scalars=scal, series=ser, qinputs=qin, driver_rows=rows, costs=costs,
        shares=dict(basic=[('Common shares, 30 Oct 2026 (cover page)', 33.327912, '2026-10-30', S10Q)], options=[('Vested options', vo, vk, AWD), ('Unvested options: strike 10.60 plus 4.81 of cost not yet booked', round(uo, 6), round((to*tk-vo*vk+28.2-rsc)/uo, 2), AWD), ('Stock units: my split of cost not yet booked', rs, round(rsc/rs, 2), AWD), ('Lender warrants', .02962, 8.8618, A_+'000119312526450041/R19.htm')],
            notes=['Stock comp still to be booked on existing awards (28.2) is already in the forecast as a cost. Counting those awards in full as well would charge owners twice, so it is treated like an exercise price. This is the accounting (GAAP) method.', 'Counting every award in full gives 40.8m shares; the treasury method without the unbooked cost gives 37.4m.', 'The 2026 plan reserved 6.44m shares for awards and grows each year. The lock-up on over 98% of shares ended about 3 November 2026.']),
        case_story={'Bear': 'What happened to CVRx happens here. In 2027 private Medicare plans start to refuse most requests. Hospitals live off their shelves and stop putting patients forward. The board freezes hiring in mid 2027. In November it learns Medicare\'s 2028 rate, and it sells the company at the end of the year for 1.5 times sales plus its cash.',
            'Base': 'Growth goes on, more slowly each year. Private plans tighten a little, then ease. Each year from 2028 there is a 15% chance that Medicare ends the higher rate, and Mobia then gives back half the hospital\'s loss in price. Territories get busier as they age, and reach about the sales that Inspire\'s had seven to ten years after launch. Two share sales pay for the losses. The company covers its costs only in the 2030s.',
            'Bull': 'Registry papers and the guideline bring written cover from two or three national insurers by 2029. Medicare most likely keeps the higher rate. A new system lifts referrals. Mobia follows a path between Nevro and Inspire and sells about six times as much in 2031 as in 2026.'},
        val_note='Base and bull: three quarters year-5 value, one quarter DCF. Bear: sale of the company at the end of 2027. The DCF treats stock comp as a cash cost. Exit multiples are on sales, because none of the cases earns much by 2031.', custom_value=sale27, custom_note='Sale at the end of FY27 at the bear sale multiple plus net cash, discounted (used in the bear only)', verdict='Avoid',
        extra_tabs={'Quarters': quarters11, 'Territories': territories, 'Payers': payers, 'HospitalStock': stock, 'Patients': patients, 'CashNeed': cashneed, 'LaunchPaths': launches, 'BearSale': bearsale, 'ExitMultiple': exitmult},
        frontier=dict(title='an implant becomes part of normal stroke care', story='Every large stroke centre offers the implant to people whose arm has stopped improving. All insurers pay without a fight. By 2036 about 40,000 people a year get one, and the first users come back for new batteries.',
            rev=1500, rev_why='40,000 implants a year at 36,000 is 1.44B, plus replacements. Growing 40% a year from 1,389 in 2026 adds up to 138,000 implants by 2036, or 80% of the 173,000 people I think would accept one (Patients tab)', margin=.20, margin_why='What Dexcom earned in 2025 on 4.7B of sales, up from 11% on 2.4B in 2021 (SEC XBRL). The only sourced figure I have', mult=22, mult_why='Judgment: about 29x after-tax profit for a business still growing 15% or more', shares=56, shares_why='Bull case count in 2036 (about 49) plus about 15% for a larger sales force and trials',
            my_odds=.03, my_odds_why='From the record. Of 31 US device makers that stood where Mobia stands, one, Dexcom, passed 1.5B of sales within ten years (49 in 2010, 1,927 in 2020). Inspire does not count: 881 over the last year, below 912 in 2025. Shockwave does not count: it was bought at 730',
            notes=['What would raise my odds: a written policy from UnitedHealthcare, Cigna or Aetna; a second blinded trial that repeats the first; a permanent Medicare group above the device price; sales per territory above $450,000 a quarter.']),
        reverse=dict(m0=-.35, m0_why='Trailing margin is about -130% while the sales force is built. I start near my own FY28 base margin; starting lower would only raise the growth needed', s2c=6.0, s2c_why='Sales per dollar of new plant and working capital. Little of either is needed', margins=[.06, .10, .15, .20, .25], verdict=['Read the 20% margin column, which is what Dexcom earned in 2025. Sales must then grow about 30% a year for ten years, to about $740M. That is about 19,000 implants a year, against some 1,400 in 2026.', 'My bull case has 27% a year and the same margin. My base case has 19% a year and a 7% margin.', 'Of 31 US device makers that stood where Mobia stands, six grew as fast as my bull case for the next five years, and most still lost money. Verdict: the price needs a little more than my bull case. That is possible, not likely.']),
        peers=peer_rows(), comp_gp=round(gp4, 1), comp_ebitda=round(ebit4+ttm(lambda o: o['da']), 1), comp_src='Four quarters to 30 September 2026, prospectus and 10-Qs, after stock comp',
        guidance=[('Revenue', 'Q4 FY26', 15.8, 16.3, None, '{rev@fq0}', 'm', 'Range implied by the yearly guide less three quarters. A small beat, as in Q2 and Q3', REL), ('Revenue', 'FY26', 57.0, 57.5, e(2026), '{rev@fy0}', 'm', 'Three quarters are reported', REL+'; '+FM), ('Gross margin', 'Q4 FY26', .80, .84, None, '{gp@fq0}/{rev@fq0}', 'p', 'Company says low 80s', CALL),
            ('Revenue', 'FY27', None, None, e(2027), '{rev@fy1}', 'm', 'A little above: new hospitals still fill their shelves. No company guide yet', FM), ('Revenue', 'FY28', None, None, e(2028), '{rev@fy2}', 'm', 'Below: hospitals trim stock and private plans tighten', FM), ('Revenue', 'FY29', None, None, e(2029), '{rev@fy3}', 'm', 'Well below: fewer new territories, and a growing chance of a Medicare cut. One analyst', FM), ('Revenue', 'FY30', None, None, e(2030), '{rev@fy4}', 'm', 'Well below. Analysts keep growth near 40% a year. One or two analysts', FM),
            ('EBITDA after stock comp', 'FY27', None, None, e(2027, 'ebitdaAvg'), '{ebitda@fy1}', 'm', 'Similar', FM), ('EBITDA after stock comp', 'FY28', None, None, e(2028, 'ebitdaAvg'), '{ebitda@fy2}', 'm', 'My board slows hiring, so the loss is a little smaller', FM), ('EBITDA after stock comp', 'FY30', None, None, e(2030, 'ebitdaAvg'), '{ebitda@fy4}', 'm', 'A much larger loss, because sales are about 40% lower', FM), ('Loss per share', 'FY27', None, None, e(2027, 'epsAvg', 1), '{eps@fy1}', 'n2', 'S&P shows -2.66', FM)],
        unit_econ=[('Active territories, average', 'n1', '{act}'), ('Implants per active territory, yearly rate', 'n1', '{ipt}'), ('Units sold', 'n0', '{units}'), ('Price realised per system ($)', 'n0', '{price}'), ('Sales per active territory ($m, yearly rate)', 'n2', '{rev}/{act}/{qf}'), ('Selling and overhead per active territory ($m, yearly rate)', 'n2', '{sga}/{act}/{qf}'), ('EBITDA margin after stock comp', 'p', '{ebitda}/{rev}')],
        hist_kpis=[('k_u', 'Units sold (Q2 and Q3 2026 reported, the rest my sums)', 'n0'), ('k_im', 'Units implanted (company, rounded)', 'n0'), ('k_t', 'Active territories, average', 'm'), ('k_st', 'Sales per active territory', 'n2'), ('k_gt', 'Selling and overhead per active territory', 'n2'), ('k_c', 'Cash, where no balance sheet was published', 'm')],
        summary_notes=['Only two full years of accounts exist: the prospectus starts in 2024. Cash flow by quarter starts in 2025; the Quarters tab has eleven quarters of results. No balance sheets were published for March, June and September 2025. The balance sheet for December 2024 comes from a data site, because the web copy of the prospectus stops before the accounts.', 'The IPO closed in May 2026, so share counts before that are not comparable.'])
