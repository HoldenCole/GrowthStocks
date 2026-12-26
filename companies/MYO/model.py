"""Myomo, Inc. (NYSE American: MYO) model configuration. US dollars, US accounts, calendar years. See data/spot_check.md for every input and the time it was set.
Sales come from a funnel by quarter: people added, orders one and two quarters later, delivery from the backlog, price.
data/processed/solved.json holds what follows from the inputs by rule (price path, extra shares, long-run margin, whether the lender takes shares): sensitivity.py --solve writes it, and checks in the workbook test it."""
import csv, json, re, statistics, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'shared/scripts'))
from modelkit import Row, CASES, L
import market, std
HERE = Path(__file__).parent; P = HERE/'data/processed'; JUDG = 'Judgment'; SC_ = 'data/spot_check.md'
rd = lambda f: list(csv.DictReader(open(P/f)))
XB, F10Q = 'https://data.sec.gov/api/xbrl/companyfacts/CIK0001369290.json', 'https://www.sec.gov/Archives/edgar/data/1369290/000119312526453623/'
BS, Q3C = F10Q+'R2.htm', 'https://stockanalysis.com/stocks/myo/transcripts/725286-q3-2026/'
LOAN, K25 = 'https://www.sec.gov/Archives/edgar/data/1369290/000119312525274238/myo-20251104.htm', 'https://www.sec.gov/Archives/edgar/data/1369290/000119312526098531/'
HCW, CHAN = 'https://stockanalysis.com/stocks/myo/transcripts/743333-h-c-wainwright-28th-annual-global-investment-conference/', 'data/processed/channels.csv; Q3 call'
C3 = ('B', 'C', 'D'); LQ = '2026-09-30'
FORM = 'MIN(12,1.55*EXP(2.4*(MIN(.6,MAX(-.2,{c}{a}))+2*MIN(.6,MAX(-.2,{c}{b})))/3+1.5*(MIN(.7,MAX(.2,{c}{g}))-.2)+1.75*MIN(.3,MAX(0,{c}{o}))))'      # shared/scripts/fair_multiple.py, without a ratio
MULT = rd('multiple_list.csv'); med = lambda f: statistics.median(float(r['ev_to_sales']) for r in MULT if f(r))
BASE_X = round((med(lambda r: True)+med(lambda r: r['earned_money'] == 'yes'))/2, 1); SALE_X = [.6, BASE_X, 2.5]; LEASE31 = 4.0      # data/spot_check.md, part 9
TARGET = {'Bear': 1.5, 'Base': 1.3, 'Bull': 1.2}
SOLVED = dict(tm=[.03, .08, .15], px={n: [1.0]*11 for n in CASES}, new={n: [1.0]*11 for n in CASES}, xsh=[0., 0., 0.], conv=[0, 0, 0])
if (P/'solved.json').exists(): SOLVED = json.loads((P/'solved.json').read_text())

# ------------------------------------------------------------------ history
def history():
    """Standard lines from the SEC data, with the faults of the automatic reading put right. Each correction is explained in data/spot_check.md, part 5."""
    raw = json.loads((HERE.parents[1]/'shared/data/raw/facts_MYO.json').read_text())['facts']['us-gaap']
    def bal(tag, e):
        v = [x for u in raw[tag]['units'].values() for x in u if x['end'] == e and 'start' not in x]; return max(v, key=lambda x: x['filed'])['val']/1e6 if v else 0.0
    o, src = std.standard('MYO')
    for fr in 'AQ':
        for e, r in o[fr].items():
            if e < '2022-12-31' or 'cash' not in r: continue
            ap, cl, tx = (bal(t, e) for t in ('AccountsPayableAndAccruedLiabilitiesCurrent', 'DeferredIncomeCurrent', 'TaxesPayableCurrent')); r['cash'] = bal('CashAndCashEquivalentsAtCarryingValue', e)+bal('ShortTermInvestments', e) if e != '2025-03-31' else 19.793799+1.730460
            r['oca'] = bal('PrepaidExpenseAndOtherAssetsCurrent', e); r['debt'] = {'2025-06-30': 4.0, '2025-09-30': 4.0, '2025-12-31': 11.222, '2026-03-31': 13.659, '2026-06-30': 11.979, LQ: 13.06875}.get(e, 0.0)
            r['ap'], r['cl'], r['ocl'] = ap, cl, tx; r['onca'] = r['assets_rep']-r['cash']-r['ar']-r['inv']-r['oca']-r['ppe']; r['intang'] = 0.0
            if e == LQ: r['intang'] = 1.651534; r['onca'] -= r['intang']
            r['oncl'] = r['assets_rep']-r['equity']-ap-cl-tx-r['debt']                      # leases, warrants and the gap between what is owed on the loan and its book value
    A, Q = o['A'], o['Q']
    for e, v in {'2023-12-31': .164, '2024-12-31': .206, '2025-12-31': .859}.items(): A[e]['da'] = v
    for e, v in {'2024-09-30': .049, '2024-12-31': .092, '2025-12-31': .263}.items(): Q[e]['da'] = v
    for D, e, v in ((A, '2025-12-31', 3.333111), (Q, '2025-06-30', 1.257348), (Q, '2025-12-31', .352219), (Q, '2026-03-31', .494345), (Q, '2026-06-30', .077575), (Q, LQ, .080252)): D[e]['cfi_oth'] += v-D[e]['capex']; D[e]['capex'] = v
    for D, e, v in ((A, '2023-12-31', 9.6), (A, '2024-12-31', 21.2), (Q, '2024-12-31', 15.8)): D[e]['cff_oth'] -= v; D[e]['equity_iss'] = v
    Q['2025-12-31']['shares_wtd'] = round(4*41.855607-3*41.737724, 3); Q['2024-12-31']['shares_wtd'] = round(4*37.758837-3*37.359366, 3)
    for r in rd('channels.csv'):
        e = r['year']+'-12-31'; v = [float(r[k])/1e6 for k in ('direct_to_patients_usd', 'international_usd', 'us_clinics_usd', 'veterans_usd')]; A[e].update(zip(('seg_us', 'seg_int', 'seg_op', 'seg_va'), v))
    fun = {r['quarter']: r for r in rd('funnel.csv')}; qn = lambda e: f"Q{int(e[5:7])//3} {e[:4]}"; num = lambda x: float(x) if x else None
    REF = {'2026-06-30': 122.0, LQ: 108.0}
    for e, r in Q.items():
        f = fun.get(qn(e))
        if f: r.update(k_units=num(f['units']), k_ord=num(f['orders']), k_bl=num(f['backlog']), k_add=num(f['people_added']), k_ref=REF.get(e), k_ads=num(f['people_added'])-REF[e] if e in REF else None)
    Q[LQ].update(k_pads=617.0, k_pref=122.0, k_odir=143.0, k_bdir=120.0, k_udir=124.0)
    rows = [(k, fr, e, v, tag, form, acc, XB, fd) for k, fr, e, v, tag, form, acc, fd in src if e >= '2023-01-01']
    rows = [(a[0], a[1], a[2], a[3], a[4], f'{a[5]} {a[6]}', a[7], a[8]) for a in rows]+[(r['description'], r['type'], r['period_or_asof'], f"{r['value']} {r['unit']}", r['note'], r['id'], r['source_url'], '2026-12-26') for r in rd('facts.csv')]
    return o, rows

# ------------------------------------------------------------------ helpers for extra tabs
def sc(m, n, k): return f'{n}!$D${m.sr[k]}'
def widths(ws, a, rest, *last):
    ws.column_dimensions['A'].width = a
    for j in range(2, 18): ws.column_dimensions[L(j)].width = rest
    for c, w in last: ws.column_dimensions[c].width = w
def notes(m, ws, r, ts):
    for i, t in enumerate(ts): m.put(ws, r+i, 1, t, italic=True)
def table(m, ws, r, rows, c0=1):
    for i, (a, v, f, w, *z) in enumerate(rows): m.put(ws, r+i, c0, a); z and m.put(ws, r+i, c0+3, z[0]); m.put(ws, r+i, c0+1, v, f, None if isinstance(v, str) else '0000FF'); m.put(ws, r+i, c0+2, w)
    return r+len(rows)
LATE = []
def late(f): return lambda m, ws: LATE.append((f, ws))      # tabs that need Valuation or BuyZone first
def fund(m):
    """Quarter detail the engine does not have: sales and unit costs of the quarter itself, loan repayments from June 2027, share sales in the quarter they happen.
    Shares sold for a need fetch the price path less the discount. Shares added only to match the record fetch px_new, the lower of the path and the worth in the case."""
    for n in CASES:
        o = m.sheets[n][m.A[n]['oth'].replace('$', '')]; assert 'other_claims' not in str(o.value) and str(o.value).startswith('='); o.value = 0; m.sheets[n].cell(o.row, 1).value = 'Leases: not taken off here, rent is already in the costs'
        ws = m.sheets[n]; p = m.pos; G = m.G['price']; k = f"(1/(1-$D${m.sr['disc']})-1)"
        for y in range(0, 11):
            c = L(m.col['fy', y]); r = lambda x: f'{c}{p[x]}'
            ws[r('eq_raise')].value = f"={r('eq_plan')}+{r('xsh')}*{G}*{r('px_new')}"
            if y >= 3: ws[r('sh')].value += f"+({r('eq_plan')}+{r('raise_x')})*{k}/{r('px')}+{r('xsh')}*(1-{G}*{r('px_new')}/{r('px')})"
        for i in range(m.nq):
            c = L(m.col['fq', i]); f = L(m.col['fy', m.qfy[i]]); I = L(5+i); w = lambda q: f'Inputs!{I}${m.QI[q]}'
            for a, b in (('rev_us', 'rev_us_d'), ('c_prod', 'cgv'), ('c_ads', 'adc')): ws[f'{c}{p[a]}'].value = f'={c}{p[b]}'
            ws[f"{c}{p['raise_s']}"].value = f"={f}{p['eq_raise']}*{w('w_eq')}"
            for t in ('ln', 'cv', 'fee'):
                old = f"{f}${p['repay_'+t]}/{c}7"
                for row in ('debt_'+t, 'ddebt'):
                    x = ws[f'{c}{p[row]}']; assert old in x.value, (row, old, x.value); x.value = x.value.replace(old, f"{f}${p['repay_'+t]}*{w('w_rep')}")
            ws[f"{c}{p['sh']}"].value += f"+({c}{p['raise_s']}+{c}{p['raise_x']})*{k}/{c}{p['px']}"
def first(f):
    def g(m, ws):
        m.X = {}; LATE.clear(); zone = m.buyzone
        def after():
            zone(); fund(m)
            for fn, w in LATE: fn(m, w)
            for n in CASES:
                for k in m.c['xkeys']:
                    if k in m.X: m.put(m.sheets[n], m.pos['z_'+k], m.col['fy', 0], '='+m.X[k], 'n2')
        m.buyzone = after; f(m, ws)
    return g
WK = 'now root usual form m16 m143 old33 tiny today deal06 deal11 deal25 bullnp late5 lease8 odd2 ref600 reflo refhi flat fun_lo fun_hi conv cons fee fee2 cover priv both cost5h cost5l old draw big15 d10 d40 nolend lend50 zero nobuy buy40 odd0 r10 r14 idea4 dcf good weak goodx weakx bmar brec bull15 snow s_good s_weak'.split()
XKEYS = ['mid_all', 'mid_earn', 'mid_half', 'mid13', 'evs', 'evl', 'form_bear', 'form_base', 'form_bull', 'x5_bear', 'x5_base', 'x5_bull', 'gr6_base', 'om_bear', 'om_base', 'om_bull', 'sh_bear', 'sh_base', 'sh_bull', 'n_bear', 'n_base', 'n_bull', 'raise_bear', 'raise_base', 'raise_bull', 'idea_x', 'root_bear', 'root5', 'root_bull', 'usual5', 'eq27', 'eq28', 'eqb27', 'mc27_bear', 'mc27_base', 'mc27_bull', 'lowq_bear', 'lowq_base', 'lowq_bull', 'new1', 'new_be', 'd10k', 'd50k', 'buy_be', 'buy_ba', 'buy_bu']+[f'w_{k}_{a}' for k in WK for a in ('be', 'ba', 'bu', 'w', 'lo', 'hi')]

def funnel(m, ws):
    X = m.X; m.title('Funnel', 'From a person who shows interest to a paid brace, by quarter', 'Reported quarters in gray. The split between ads and referrals before the second quarter of 2026 is not published. Orders come half from the people added in the quarter before and half from the quarter before that.')
    r = 3; aqs = [d.isoformat() for d in m.aq]
    for n in CASES:
        r += 1; m.head(ws, r, [f'{n} case', *[m.ql(d) for d in m.aq], *[m.ql(d) for d in m.fq]]); top = r
        for lab, k, h, f in (('People added', 'add', 'k_add', 'n0'), ('   by ads and other routes', 'ad_ads', 'k_ads', 'n0'), ('   referred by clinics', 'ad_ref', 'k_ref', 'n0'), ('Direct US orders', 'odir', 'k_odir', 'n0'), ('Direct US backlog at the end', 'bdir', 'k_bdir', 'n0'), ('Direct US units delivered', 'udir', 'k_udir', 'n0'), ('All units', 'units', 'k_units', 'n0'), ('Direct US sales, $m', 'rev_us', None, 'm'), ('All sales, $m', 'rev', 'rev', 'm')):
            r += 1; m.put(ws, r, 1, lab, bold=k in ('add', 'rev'))
            for j, e in enumerate(aqs):
                if h and m.c['hist']['Q'][e].get(h) is not None: m.put(ws, r, 2+j, m.c['hist']['Q'][e][h] if h.startswith('k_') else '='+m.h('Q', h, e), f, '808080' if h.startswith('k_') else None)
            for i in range(m.nq): m.put(ws, r, 6+i, '='+m.ref(n, k, 'fq', i), f)
        r += 1
    m.head(ws, r+1, ['By year', *m.fyl[1:]]); r += 1
    for n in CASES:
        for lab, k, f in (('people added', 'add', 'n0'), ('of them referred', 'ad_ref', 'n0'), ('all units', 'units', 'n0'), ('sales, $m', 'rev', 'm')): r += 1; m.put(ws, r, 1, f'{n}: {lab}'); [m.put(ws, r, 1+y, '='+m.ref(n, k, 'fy', y), f) for y in range(1, 11)]
    r += 2; m.head(ws, r, ['Do the parts repeat the third quarter of 2026?', 'My parts', 'Reported', 'Note']); q = r
    T = [('Direct US units: (8.97m of sales less 0.69m of old claims) over $67,000', '=(8.97-0.688)/0.067', 124, 'Sales reported; price is my guess, near the Medicare fee'), ('Units outside the US: 17% of sales over $32,000', '=0.17*12.331/0.032', 65, 'Price is my guess: a trial brings about $20,000, a final sale more'), ('Units through US clinics: 8% of sales over $34,000', '=0.08*12.331/0.034', 29, 'Clinics pay about half of the direct price (company)'), ('Veterans: 2% of sales over $60,000', '=0.02*12.331/0.06', 4, ''), ('All units', f'=SUM(B{q+1}:B{q+4})', 222, 'Reported: 222'),
         ('Direct orders from people added in the two quarters before: 13.8% of 615 and 45% of about 116', '=0.138*615+0.45*116', 143, '258 orders in all'), ('Backlog left: 46% of (backlog + orders) delivered, 17% of orders lost. All routes', '=(218+258)*(1-0.46)-0.17*258', 217, 'Reported: 217'), ('The same, one quarter earlier', '=(226+255)*(1-0.46)-0.17*255', 218, 'Reported: 218'), ('Product cost: 222 units at $7,000 and 1.8m fixed, plus 0.15m of wear and stock pay', '=222*0.007+1.8+0.15', 3.54, 'Reported: 3.54m')]
    for i, (a, v, c, w) in enumerate(T): m.put(ws, q+1+i, 1, a); m.put(ws, q+1+i, 2, v, 'n2' if i == 8 else 'n0'); m.put(ws, q+1+i, 3, c, 'n2' if i == 8 else 'n0', '0000FF'); m.put(ws, q+1+i, 4, w)
    m.checks.append(('Funnel: my parts repeat the third quarter of 2026 within 6%', '=AND('+','.join(f'ABS(Funnel!B{q+1+i}/Funnel!C{q+1+i}-1)<0.06' for i in (0, 1, 2, 4, 5, 6, 7, 8))+')'))
    X.update(new1=f"{m.ref('Base','ad_ref','fy',1)}/4/108-1", new_be=f"{m.ref('Base','ad_ref','fy',5)}/{m.ref('Base','ad_ref','fy',1)}"); widths(ws, 84, 11)

def payment(m, ws):
    m.title('Payment', 'Who pays, and what a cut would do', 'Medicare pays by a code made for this brace, but no written policy says when. Each claim is judged on its records.'); m.head(ws, 4, ['Fact', 'Figure', 'Note', 'Source'])
    B2 = 'https://www.cms.gov/files/document/2023-hcpcs-application-summary-biannual-2-2023-non-drug-and-non-biological-items-and-services.pdf'; IDAY = 'https://stockanalysis.com/stocks/myo/transcripts/349198-investor-day-2025/'; ANT = 'https://www.anthem.com/medpolicies/abcny/active/mp_pw_c174286.html'; CCA = 'https://www.commonwealthcarealliance.org/ma/wp-content/uploads/2026/01/MyoPro-Upper-Limb-Compensatory-Device-MNG-126.pdf'
    T = [('Medicare Part B, share of sales', .54, 'p', 'Third quarter of 2026', Q3C), ('Private Medicare plans, share of sales', .17, 'p', 'Same', Q3C), ('Medicare fee for the larger model (L8702), $', 68800, 'n0', '65,872 from April 2024 (CMS). 2.5% more from 1 January 2027 (CMS transmittal 14058)', Q3C), ('   from January 2027, $', '=B7*1.025', 'n0', '', 'Follows'), ('Claims checked before payment and decided', 27, 'n0', 'As of August 2025: 21 paid, 6 refused and appealed', 'https://stockanalysis.com/stocks/myo/transcripts/343613-q2-2025/'), ('   share paid', '=21/B9', 'p', '', 'Follows'), ('Private plans: first requests approved', .15, 'p', 'June 2025. Two years before it was 37%', IDAY), ('Appeals won by those who stay', .475, 'p', '45% to 50%', IDAY),
         ('Anthem (Elevance) policy OR-PR.00005', 'says no', 'n0', 'Reviewed 13 August 2026: investigational and not medically necessary for all uses', ANT), ('Commonwealth Care Alliance guideline 126', 'says yes', 'n0', 'Revised 22 January 2026: covered with prior approval, two Massachusetts plans', CCA)]
    for i, (a, v, f, w, s) in enumerate(T): m.put(ws, 5+i, 1, a); m.put(ws, 5+i, 2, v, f, None if isinstance(v, str) else '0000FF'); m.put(ws, 5+i, 3, w); m.put(ws, 5+i, 4, s)
    m.head(ws, 16, ['Payer yes in my cases, today = 1', *m.fyl])
    for i, n in enumerate(CASES): m.put(ws, 17+i, 1, n); [m.put(ws, 17+i, 2+y, '='+m.ref(n, 'pay', 'fy', y), 'n2') for y in range(11)]
    m.head(ws, 22, ['What a change is worth, $ a share', 'Today', 'With it', 'Start buying from', 'to', 'Word']); m.pay_ws = ws; widths(ws, 60, 12)

def exit_tab(m, ws):
    X = m.X; m.exit_ws = ws; m.title('ExitCheck', 'What the company sells for in 2031 and 2036, and why', 'What buyers paid for companies that bill insurers themselves. The list and the rule are the second outside reader\'s, fixed before they had a value; I checked each number and added two companies.')
    K0 = 47; Z = K0+len(MULT); z1 = {'mid_all': Z+1, 'mid_earn': Z+2, 'mid_half': Z+3, 'mid13': Z+4}
    for y0, q in ((5, 4), (10, 14)):
        R = lambda n, k, y=y0: m.ref(n, k, 'fy', y); m.head(ws, q, [m.fyl[y0], *CASES, 'How']); nx = lambda n: f"{R(n,'rev',6)}/{R(n,'rev',5)}-1" if y0 == 5 else f"{R(n,'rev',10)}/{R(n,'rev',9)}-1"
        rows = [('Sales growth of the year', lambda n, c: f"{R(n,'rev')}/{R(n,'rev',y0-1)}-1", 'p1', 'Model'), ('Sales growth of the next year', lambda n, c: nx(n), 'p1', 'Model' if y0 == 5 else 'The model stops here, so the same growth again'), ('Gross margin', lambda n, c: f"{R(n,'gp')}/{R(n,'rev')}", 'p1', 'Model'), ('Operating margin', lambda n, c: f"{R(n,'ebit')}/{R(n,'rev')}", 'p1', 'Model, after stock pay'), ('The formula alone', lambda n, c: FORM.format(c=c, a=q+1, b=q+2, g=q+3, o=q+4), 'x', 'shared/scripts/fair_multiple.py'),
                ('The guide\'s root, not used', lambda n, c: ('.5*' if n == 'Bear' else '')+f'SQRT(1.63*{c}{q+5})', 'x', 'shared/MODEL_GUIDE.md: square root of 1.63 times the formula, half for the bear'), ('Used', lambda n, c: sc(m, n, f'exit_s{y0}'), 'x', 'Bear: Nevro. Base: halfway line in the list below. Bull: Electromed')]
        for i, (lab, f, fmt, w) in enumerate(rows): m.put(ws, q+1+i, 1, lab, bold=i > 5); [m.put(ws, q+1+i, 2+j, '='+f(n, L(2+j)), fmt, bold=i > 5) for j, n in enumerate(CASES)]; m.put(ws, q+1+i, 5, w)
        m.checks.append((f'ExitCheck: the {m.fyl[y0]} base multiple is the halfway line of the list', f'=ABS(ExitCheck!C{q+7}-ROUND(ExitCheck!B{Z+3},1))<0.001'))
        if y0 == 5:
            X.update({f'{k}_{n.lower()}': f'ExitCheck!${c}${q+i}' for k, i in (('om', 4), ('x5', 7), ('form', 5)) for n, c in zip(CASES, C3)}); X['gr6_base'] = f'ExitCheck!$C${q+2}'
            X.update(root_bear=f'ExitCheck!$B${q+6}', root5=f'ExitCheck!$C${q+6}', root_bull=f'ExitCheck!$D${q+6}', usual5=f'ExitCheck!$C${q+5}*0.47^(1/3)')
    m.head(ws, 24, ['Price path and new shares', *CASES, 'Rule'])
    for i, (lab, f, w) in enumerate((('Price path in 2031, $', lambda n: f"{m.G['price']}*{m.ref(n,'px_index','fy',5)}", 'Must equal the case\'s own 2031 price'), ('The case\'s own 2031 price, $', lambda n: m.val(n, 'p5'), 'Engine'), ('Extra shares in 2030 fetch, $', lambda n: f"{m.G['price']}*{m.ref(n,'px_new','fy',4)}", 'The lower of the two lines below'), ('   the path that year', lambda n: f"{m.G['price']}*{m.ref(n,'px_index','fy',4)}", ''), ('   what the case says a share is worth that year', lambda n: f"{m.val(n,'val')}*(1+{sc(m,n,'wacc')})^(({n}!{L(m.col['fy',4])}$5-{m.G['valdate']})/365.25)", ''))): m.put(ws, 25+i, 1, lab); [m.put(ws, 25+i, 2+j, '='+f(n), 'px') for j, n in enumerate(CASES)]; m.put(ws, 25+i, 5, w)
    m.checks += [('ExitCheck: the price path ends at each case\'s own 2031 price', '=AND('+','.join(f'ABS(ExitCheck!{c}25/ExitCheck!{c}26-1)<0.015' for c in C3)+')'), ('ExitCheck: extra shares fetch the lower of the path and the worth in the case', '=AND('+','.join(f'ABS(ExitCheck!{c}27/MIN(ExitCheck!{c}28,ExitCheck!{c}29)-1)<0.015' for c in C3)+')')]
    m.put(ws, 32, 1, 'The same with today\'s leases of 7.8 counted as debt'); m.put(ws, 32, 2, f"=B31+7.767/SUM({m.ref('Base','rev','aq',0)}:{L(m.col['aq',3])}{m.R['rev']})", 'x'); X['evl'] = 'ExitCheck!$B$32'; m.put(ws, 31, 1, 'Myomo today, EV over sales of twelve months, all of the loan counted, leases left out', bold=True); m.put(ws, 31, 2, f"=({m.named['mktcap']}-{m.val('Base','cash0')}-{m.val('Base','debt0')}+3)/SUM({m.ref('Base','rev','aq',0)}:{L(m.col['aq',3])}{m.R['rev']})", 'x', bold=True); X['evs'] = 'ExitCheck!$B$31'; m.eq = 34
    m.head(ws, K0, ['Companies and deals that bill insurers themselves', 'EV / sales', 'Earned money', 'In the reader\'s list', 'Basis'])
    for i, d in enumerate(MULT):
        k = K0+1+i; m.put(ws, k, 1, d['name']); m.put(ws, k, 2, float(d['ev_to_sales']), 'n2', '0000FF'); m.put(ws, k, 3, 1 if d['earned_money'] == 'yes' else 0, 'i', '0000FF'); m.put(ws, k, 4, 1 if d['in_second_readers_list'] == 'yes' else 0, 'i', '0000FF'); m.put(ws, k, 5, d['basis']); m.put(ws, k, 11, d['source'])
    V_ = [f'B{K0+1+i}' for i in range(len(MULT))]; pick = lambda t: ','.join(v for v, d in zip(V_, MULT) if t(d))
    for lab, k, f in (('Middle of all 15', 'mid_all', f'=MEDIAN({pick(lambda d: True)})'), ('Middle of the six that earned money', 'mid_earn', f"=MEDIAN({pick(lambda d: d['earned_money'] == 'yes')})"), ('Halfway: my base', 'mid_half', f'=(B{Z+1}+B{Z+2})/2'), ('Middle of the reader\'s own 13', 'mid13', f"=MEDIAN({pick(lambda d: d['in_second_readers_list'] == 'yes')})")): m.put(ws, z1[k], 1, lab, bold=True); m.put(ws, z1[k], 2, f, 'n2', bold=True); X[k] = f'ExitCheck!$B${z1[k]}'
    notes(m, ws, Z+5, ['Leases count as debt in every multiple here, so 4.0 of leases comes off the 2031 and 2036 price of Myomo.', 'The gap to the formula did not close for five such companies at four year-ends: data/processed/biller_gap.csv.'])
    r = Z+8; m.head(ws, r, ['Tiny US device companies that grow 10% to 35%, all but six worth under $150m', 'EV / sales', 'Shares, $m', 'Its price over the formula']); D = rd('tiny_peers.csv')
    for i, d in enumerate(D): m.put(ws, r+1+i, 1, d['name']); m.put(ws, r+1+i, 2, float(d['ev_to_sales']), 'n2', '0000FF'); m.put(ws, r+1+i, 3, float(d['shares_value_usd_m']), 'n0', '0000FF'); m.put(ws, r+1+i, 4, float(d['ratio_to_formula']), 'n2', '0000FF')
    widths(ws, 74, 12, ('E', 16))

def odds_tab(m, ws):
    D = rd('odds_rule.csv'); m.title('OddsRule', 'Case odds and buyer odds from US device companies of this size', 'Rule written before I looked at what became of them: sales after five years under 1.2 times is bear, 2 times or more is bull. A bought company counts half base and half bear. Any other end is bear.')
    r0 = 20; m.head(ws, r0, ['Company', 'Start year', 'Growth then', 'Sales then, $', 'Times after five years', 'End', 'First reading: bear', 'base', 'bull', 'Second reading: bear', 'base', 'bull', 'Bought in five years', 'Source']); pts = lambda g: [None]*3 if not g else [.5, .5, 0.0] if g == 'bought' else [float(g == k) for k in ('bear', 'base', 'bull')]
    for i, d in enumerate(D):
        r = r0+1+i; m.put(ws, r, 1, d['company']); m.put(ws, r, 2, int(d['start_year']), 'i'); m.put(ws, r, 3, float(d['growth_start']), 'p', '0000FF'); m.put(ws, r, 4, float(d['sales_start_usd']), 'n0', '0000FF'); m.put(ws, r, 5, float(d['times']) if d['times'] else None, 'n2', '0000FF'); m.put(ws, r, 6, d['end']); m.put(ws, r, 13, int(d['bought_in_5y']), 'i', '0000FF'); m.put(ws, r, 14, d['source'])
        for j, v in enumerate(pts(d['group_a'])+pts(d['group_b'])): m.put(ws, r, 7+j, v, 'n1', '0000FF')
    z = r0+len(D); m.head(ws, 4, ['Reading', *CASES, 'Companies', 'Bought'])
    for r, lab, cs in ((5, 'First: growth of 5% to 25% at the start', 'GHI'), (6, 'Second: growth of 0% to 30% at the start', 'JKL')):
        m.put(ws, r, 1, lab); m.put(ws, r, 5, f'=COUNT({cs[0]}{r0+1}:{cs[0]}{z})', 'i'); [m.put(ws, r, 2+j, f'=SUM({c}{r0+1}:{c}{z})/E{r}', 'p1') for j, c in enumerate(cs)]; m.put(ws, r, 6, f'=SUMPRODUCT(({cs[0]}{r0+1}:{cs[0]}{z}<>"")*M{r0+1}:M{z})/E{r}', 'p1')
    m.put(ws, 7, 1, 'Middle of the two', bold=True); [m.put(ws, 7, 2+j, f'=({c}5+{c}6)/2', 'p1', bold=True) for j, c in enumerate((*C3, None, 'F')) if c]
    m.put(ws, 8, 1, 'Rounded to 5 points'); [m.put(ws, 8, 2+j, v, 'p', '0000FF') for j, v in enumerate((.45, .30, .25))]; m.put(ws, 9, 1, 'Shift for a reason special to Myomo'); [m.put(ws, 9, 2+j, v, 'p', '0000FF') for j, v in enumerate((.05, 0, -.05))]; m.put(ws, 9, 5, 'People added fell 27%, equity is 2.75m, loan repayments start in 2027'); m.put(ws, 10, 1, 'My odds', bold=True); [m.put(ws, 10, 2+j, '='+sc(m, n, 'prob'), 'p', bold=True) for j, n in enumerate(CASES)]
    m.checks.append(('OddsRule: my odds are the rounded count plus one shift of at most 10 points', '=AND('+','.join(f'ABS(OddsRule!{c}8+OddsRule!{c}9-OddsRule!{c}10)<0.001,ABS(OddsRule!{c}8-OddsRule!{c}7)<0.03' for c in C3)+')'))
    m.put(ws, 12, 1, 'My sales in 2031 against 2026'); [m.put(ws, 12, 2+j, f"={m.ref(n,'rev','fy',5)}/{m.ref(n,'rev','fy',0)}", 'n2') for j, n in enumerate(CASES)]; m.X.update({f'n_{n.lower()}': f'OddsRule!${c}$12' for n, c in zip(CASES, C3)}); m.put(ws, 13, 1, 'Middle of each group in the first reading'); [m.put(ws, 13, 2+j, v, 'n2', '0000FF') for j, v in enumerate((.97, 1.49, 2.57))]
    m.put(ws, 14, 1, 'Second outside reader: 38 companies, other cases'); [m.put(ws, 14, 2+j, v, 'p', '0000FF') for j, v in enumerate((.40, .45, .15))]; m.put(ws, 14, 5, 'Not used: their bull starts at 2.5 times, and their cases are drawn otherwise. WhatIf shows the value')
    notes(m, ws, 15, ['Nine of 31 and nine of 42 were bought within five years. The middle, 25%, is my chance of a buyer.', 'A sales record says nothing about share prices.', 'Some companies sit in the two readings with different start years, because their first year with matching growth differs.']); widths(ws, 44, 13)

def cash_tab(m, ws):
    X = m.X; m.title('CashAndShares', 'Cash by quarter, the lender, the exchange, and new shares', '$ millions unless shown.'); D = rd('share_sales.csv'); m.head(ws, 4, ['Past share sale', 'Price', 'Last price before', 'Discount', 'Net raised', 'Source'])
    for i, d in enumerate(D): r = 5+i; m.put(ws, r, 1, d['date']); m.put(ws, r, 2, float(d['price_usd']), 'n3', '0000FF'); m.put(ws, r, 3, float(d['last_price_before_usd']), 'n2', '0000FF'); m.put(ws, r, 4, f'=1-B{r}/C{r}', 'p'); m.put(ws, r, 5, float(d['net_proceeds_usd_m']), 'm', '0000FF'); m.put(ws, r, 6, d['source'])
    m.put(ws, 9, 1, 'The two sales under $1, middle', bold=True); m.put(ws, 9, 4, '=AVERAGE(D5:D6)', 'p', bold=True); r = 11; low = {}
    for n in CASES:
        m.head(ws, r, [f'{n} case', *[m.ql(d) for d in m.fq], *m.fyl[3:]]); R = lambda k, i: m.ref(n, k, 'fq', i) if i < m.nq else m.ref(n, k, 'fy', i-m.nq+3); N = m.nq+8
        for lab, k, f in (('Cash before new shares and loan payments (free cash flow)', 'fcf', 'm'), ('Net loan payments', 'ddebt', 'm'), ('Shares sold on purpose', 'raise_s', 'm'), ('Shares sold because cash would fall under 4', 'raise_x', 'm'), ('Cash at the end', 'cash', 'm'), ('Equity at the end', 'equity', 'm'), ('Share price on the path, $', 'px', 'px'), ('Shares, m', 'sh', 'm')):
            r += 1; m.put(ws, r, 1, lab); [m.put(ws, r, 2+i, '='+R(k, i), f) for i in range(N)]
            if k == 'cash': low[n] = r
        r += 1; m.put(ws, r, 1, 'Cash if no shares were sold at all', italic=True)
        for i in range(N): m.put(ws, r, 2+i, f"={R('cash',i)}-SUM($B{r-6}:{L(2+i)}{r-5})", 'm')
        X[f'lowq_{n.lower()}'] = f'CashAndShares!$J${r}'; r += 2
    m.checks.append(('CashAndShares: cash stays above the lender\'s 2.5 in every period of every case', '=AND('+','.join(f'MIN(CashAndShares!B{low[n]}:{L(1+m.nq+8)}{low[n]})>=2.5' for n in CASES)+')'))
    X.update({f'mc27_{n.lower()}': f"{m.ref(n,'cash','fy',1)}" for n in CASES}); X.update(eq27=m.ref('Base', 'equity', 'fy', 1), eq28=m.ref('Base', 'equity', 'fy', 2), eqb27=m.ref('Bear', 'equity', 'fy', 1))
    m.head(ws, r, ['By 2031', *CASES, 'Note']); q = r
    for i, (lab, f, fmt, w) in enumerate((('Money raised with new shares', lambda n: f"SUM({m.ref(n,'raise_s','fy',0)}:{L(m.col['fy',5])}{m.R['raise_s']})+SUM({m.ref(n,'raise_x','fy',0)}:{L(m.col['fy',5])}{m.R['raise_x']})", 'm', ''), ('Shares against today', lambda n: f"{m.ref(n,'sh','fy',5)}/{m.named['sh_fd']}", 'n2', 'At least 1.5, 1.3 and 1.2'), ('What the buyer pays in 2029, $ a share', lambda n: f"MIN({m.G['price']}*{m.ref(n,'px_index','fy',3)}*(1+{sc(m,n,'prem')}),MAX(0.01,({sc(m,n,'deal_x')}*{m.ref(n,'rev','fy',3)}+{m.ref(n,'cash','fy',3)}-{m.ref(n,'debt','fy',3)})/{m.ref(n,'sh','fy',3)}))", 'px', 'The path plus 30%, or the like deal if lower'))): m.put(ws, q+1+i, 1, lab); [m.put(ws, q+1+i, 2+j, '='+f(n), fmt) for j, n in enumerate(CASES)]; m.put(ws, q+1+i, 5, w)
    for n, c in zip(CASES, C3): X.update({f'raise_{n.lower()}': f'CashAndShares!${c}${q+1}', f'sh_{n.lower()}': f'CashAndShares!${c}${q+2}', 'buy_'+{'Bear': 'be', 'Base': 'ba', 'Bull': 'bu'}[n]: f'CashAndShares!${c}${q+3}'})
    m.checks.append(('CashAndShares: shares grow at least 1.5, 1.3 and 1.2 times by 2031', '=AND('+','.join(f"CashAndShares!{c}{q+2}>={TARGET[n]-.005}" for n, c in zip(CASES, C3))+')'))
    r = q+6; m.head(ws, r, ['The rules that bind', 'Figure', 'What it means', 'Source'])
    table(m, ws, r+1, [('Lender: least free cash at all times', 2.5, 'm', 'Also: three-month sales at 75% of budget, and a limit on cash use over six months. A breach not cured in 10 to 30 days lets the lender take the collateral: everything the company owns'), ('Loan principal owed', 12.5, 'm', '24 equal payments from June 2027. The balance sheet shows 2.08 due by September 2027, which is four payments of 0.52'), ('Final fee', '=17.5*0.0325', 'n3', '3.25% of the full 17.5 the lender committed: $568,750', LOAN), ('Exchange: equity asked for after five years of losses', 6.0, 'm', 'Unless 30-day average value is 50 or more. About 18 months to repair in a like case (Milestone Scientific, October 2025)', 'SEC order 34-106893, page 18; company notice'), ('Equity, 30 June 2026', '='+m.h('Q', 'equity', '2026-06-30'), 'm', 'Already under 6'), ('Equity, 30 September 2026', '='+m.h('Q', 'equity', LQ), 'm', 'Balance sheet'), ('Exchange: price for instant removal, $', .25, 'px', 'Search extract of the rules, not opened')])
    r += 10; m.head(ws, r, ['Trading, last 63 days', 'Value', 'Note']); table(m, ws, r+1, [('A normal day, $', 245000, 'n0', 'Middle of 63 days, stockanalysis.com prices to 24 December 2026'), ('Days to buy or sell $10,000, at 10% of a normal day', f'=10000/(B{r+1}*0.1)', 'n1', ''), ('Days to buy or sell $50,000, at 10% of a normal day', f'=50000/(B{r+1}*0.1)', 'n1', ''), ('Bid after hours on 24 December, $', .81, 'px', 'FMP quote'), ('Ask after hours, $', 1.04, 'px', 'Same. A holiday evening: the gap in a normal session is not known')]); X.update(d10k=f'CashAndShares!$B${r+2}', d50k=f'CashAndShares!$B${r+3}'); widths(ws, 62, 11)

def big_idea(m, ws):
    X = m.X; m.title('BigIdea', 'What if the brace becomes normal care after a stroke?', 'Written down before the first run. Not counted in the value or the range.'); m.head(ws, 4, ['Step', 'Value', 'Why'])
    table(m, ws, 5, [('New people a year in the US who suit it', 60000, 'n0', 'Middle of 40,000 to 80,000, the company\'s own count. No independent count found'), ('Share who get one', .10, 'p', 'Judgment'), ('$000 for each', 60, 'n0', 'Below today\'s price: a larger market usually means a lower fee'), ('US sales, $m', '=B5*B6*B7/1000', 'm0', ''), ('Outside the US, $m', 40, 'm0', 'Judgment'), ('Sales in 2036, $m', '=B8+B9', 'm0', ''), ('Times sales of 2026', f"=B10/{m.ref('Base','rev','fy',0)}", 'x', ''), ('Bull case today, $', '='+m.val('Bull', 'val'), 'px', ''), ('Big idea today, $', '=Frontier!B%d' % m.fr['pv'], 'px', 'Frontier tab'), ('Big idea against bull', '=B13/B12', 'x', 'The guide asks for clearly more than the bull')]); X['idea_x'] = 'BigIdea!$B$14'
    m.head(ws, 17, ['The record: 44 US device companies with a loss and $20m to $60m of sales, starts 2010 to 2015', 'Best sales within ten years, times the start', 'Start'])
    for i, (a, v, w) in enumerate((('DexCom', 39.6, 2010), ('Tandem Diabetes', 27.6, 2013), ('iRhythm', 27.2, 2014), ('Novocure', 19.8, 2015), ('Nevro (growth under 30% at the start)', 18.1, 2013), ('Glaukos', 15.0, 2013), ('Zeltiq', 13.9, 2010), ('MiMedx', 13.3, 2012))): m.put(ws, 18+i, 1, a); m.put(ws, 18+i, 2, v, 'x', '0000FF'); m.put(ws, 18+i, 3, w, 'i')
    notes(m, ws, 27, ['Eight of 44 reached 8.6 times. Of the 26 that started with growth under 30%, as Myomo does, one did: 4%. That is my chance. Sales from the SEC data service, read 26 December 2026.']); widths(ws, 74, 16, ('C', 70))

def whatif(m, ws):
    f = P/'reruns.json'; T = json.loads(f.read_text())['rows'] if f.exists() else []
    m.title('WhatIf', 'One change at a time: $ a share', 'Every formula of the model rerun with one change (sensitivity.py), with sale multiples, price path and new shares worked out again. Static: rerun after any change. The first row must match the live model.'); m.head(ws, 4, ['Change', *CASES, 'Fair value', 'Start buying from', 'to', 'Word'])
    for i, x in enumerate(T):
        r = 5+i; m.put(ws, r, 1, x['label']); [m.put(ws, r, 2+j, v, 'px', '0000FF') for j, v in enumerate([*x['cases'], x['weighted'], *x['start']])]; m.put(ws, r, 8, x['signal'])
        for a, c in (('be', 'B'), ('ba', 'C'), ('bu', 'D'), ('w', 'E'), ('lo', 'F'), ('hi', 'G')): m.X[f"w_{x['key']}_{a}"] = f'WhatIf!${c}${r}'
    if T:
        m.checks.append(('WhatIf: the rerun matches the live model', f"=ABS(WhatIf!$E$5-Valuation!E{m.V['val']})<0.012")); at = {x['key']: 5+i for i, x in enumerate(T)}
        m.head(m.exit_ws, m.eq, ['The same model with other sale multiples', *CASES, 'Fair value', 'Start from', 'to', 'Word']); r = m.eq
        for k in ('now', 'root', 'usual', 'form', 'm16', 'm143', 'old33', 'tiny', 'today', 'deal06', 'deal11', 'deal25'):
            if k in at: r += 1; m.put(m.exit_ws, r, 1, f'=WhatIf!A{at[k]}'); [m.put(m.exit_ws, r, 2+j, f'=WhatIf!{L(2+j)}{at[k]}', 'px') for j in range(7)]
        r = 22
        for k in ('fee', 'fee2', 'cover', 'priv', 'both', 'bullnp'):
            if k in at: r += 1; m.put(m.pay_ws, r, 1, f'=WhatIf!A{at[k]}'); m.put(m.pay_ws, r, 2, f'=WhatIf!E{at["now"]}', 'px'); [m.put(m.pay_ws, r, 3+j, f'=WhatIf!{c}{at[k]}', 'px') for j, c in enumerate('EFGH')]
    widths(ws, 104, 13)

# ------------------------------------------------------------------ inputs
STORY = {'Bear': 'Ads bring fewer people, the fraud rule makes them dearer, and clinics refer too few. A narrower Medicare policy arrives around 2028. The board cuts costs back towards the level of 2023 and sells shares at falling prices to repay the loan. One time in four the lender steps in and shareholders get almost nothing.',
         'Base': 'The funnel that exists holds: ads bring slightly fewer people, clinics refer about 160 a quarter in 2027 and more later. Sales grow little in 2027 and about 9% to 12% a year after. New shares for about $19M pay for the losses and the loan by 2029.',
         'Bull': 'The new trials help and private Medicare plans pay more often. Referrals grow more than four times by 2031. Germany gets a hand-only device. The company earns money from about 2029.'}
VERDICT = 'Start buying'
REVERSE = ['With an operating margin of 10% in year ten, today\'s price needs sales to grow about 17% a year for ten years. With 15% it needs about 9%.', 'My base case grows about 8% a year and ends with a margin of 11%. My bull grows 16% and ends near 20%. So cash flows alone ask for something between the two.', 'Of 31 US device companies of this size that grew 5% to 25%, eight doubled their sales or more in five years. That takes 15% a year.']

def config():
    H, src = history(); date, price = market.close('MYO'); ser = []; scal = []; B = lambda a, b, c: {'Bear': a, 'Base': b, 'Bull': c}
    def s(k, lab, u, f, v, why, source=JUDG, *seed): ser.append((k, lab, u, f, v, why, source, *seed))
    def c(k, lab, u, f, v, why, source=JUDG): scal.append((k, lab, u, f, v, why, source))
    s('a_ads', 'People added by ads and other routes (2026: fourth quarter only)', '#', 'n0', B([490, 1950, 1850, 1750, 1700, 1650, 1600, 1550, 1550, 1550, 1550], [540, 2100, 2050]+[2000]*8, [585, 2400, 2500, 2600, 2650]+[2700]*6), ['Dearer leads and the ad fraud rule', '492 in the third quarter, about 2,290 in twelve months (my split). The company plans fewer ad dollars in 2027', 'Better leads for the same money'], Q3C)
    s('a_ref', 'People referred by clinics (2026: fourth quarter only)', '#', 'n0', B([115, 500, 540, 570, 600, 630, 650, 670, 690, 700, 710], [140, 640, 780, 920, 1050, 1170, 1280, 1380, 1470, 1550, 1620], [165, 720, 980, 1270, 1560, 1850, 2120, 2370, 2600, 2810, 3000]), ['Clinics send one patient and stop', '108 in the third quarter; October ran about 30% above that pace, or 140 a quarter. Over 500 clinics now, aim of 1,000', 'More clinics and more patients from each'], Q3C)
    s('cv_ads', 'Orders for each person added by ads', '%', 'p1', B([.13]*11, [.138]*11, [.145]*11), 'My split: fits the third quarter. Not published', 'Funnel tab'); s('cv_ref', 'Orders for each person referred', '%', 'p1', B([.42]*11, [.45]*11, [.48]*11), 'My split. Referred people are half on Medicare, others a quarter', 'Funnel tab; '+HCW)
    s('pay', 'Payer yes, today = 1', 'x', 'n2', B([1, 1, .95]+[.90]*8, [1]*11, [1, 1, 1.04, 1.08, 1.11, 1.13, 1.15, 1.16, 1.17, 1.18, 1.19]), ['A narrower Medicare policy around 2028', 'No change: contracts help, audits hurt', 'Two trials read out in 2027 and private plans open'], 'Payment tab')
    s('thr', 'Share of backlog and new orders delivered each quarter', '%', 'p1', B([.47]+[.46]*10, [.50]+[.46]*10, [.52]+[.46]*10), '46.6% and 43.9% in the last two quarters. More in the fourth, because the company guides to 11.9 to 12.9 of sales with a month of data in hand', Q3C)
    s('px_us', 'Direct price for each brace', '$000', 'n1', B([67, 68.2]+[67.2]*9, [67, 68.6, 69.6, 70.7, 71.7, 72.8, 73.9, 75.0, 76.1, 77.3, 78.4], [67, 68.7, 70.1, 71.5, 72.9, 74.4, 75.9, 77.4, 78.9, 80.5, 82.1]), 'My guess for 2026 fits third-quarter sales. Medicare pays about 68,800 for the larger model now and 2.5% more from January 2027', 'Payment tab')
    s('old', 'Old claims paid late, pure margin', '$m', 'n2', B([.3, 1.2, 1.0, .8, .6, .5, .4, .3, .3, .3, .3], [.45, 1.5, 1.3, 1.1, .9, .8, .7, .6, .5, .5, .5], [.5, 1.7, 1.6, 1.5, 1.4, 1.3, 1.2, 1.1, 1.0, 1.0, 1.0]), '1.35 in nine months of 2026 and 1.25 a year before. It fades, because more braces are now delivered with approval in hand', F10Q)
    s('rev_int', 'Sales outside the US', '$m', 'm', B([2.2, 8.0, 8.0, 8.1, 8.2, 8.3, 8.4, 8.5, 8.6, 8.8, 8.9], [2.3, 9.1, 10.6, 12.0, 13.3, 14.5, 15.7, 16.9, 18.0, 19.1, 20.1], [2.4, 10.2, 13.2, 16.2, 19, 21.8, 24.5, 27, 29.5, 31.8, 34]), ['Few go on after the trial', '6.8 in 2025, about 8.0 now. Hand-only device from mid-2027', 'Company aim: over 15 by 2028. Even my bull is below it'], CHAN)
    s('rev_op', 'Sales through US clinics', '$m', 'm', B([1.0, 3.9, 4.0, 4.1, 4.2, 4.2, 4.3, 4.3, 4.4, 4.4, 4.5], [1.1, 4.8, 5.8, 6.7, 7.5, 8.3, 9, 9.7, 10.4, 11, 11.6], [1.15, 5.4, 7.4, 9.3, 11.2, 13, 14.8, 16.5, 18.2, 19.8, 21.3]), '2.9 in 2025, twice the year before, about 3.6 now', CHAN)
    s('rev_va', 'Sales to Veterans', '$m', 'm', B([.2]+[.7]*10, [.2, .8, .8, .85, .9, .9, .95, 1.0, 1.0, 1.05, 1.1], [.22, .9, 1.1, 1.3, 1.5, 1.6, 1.7, 1.8, 1.9, 2.0, 2.1]), '0.8 in 2025. The Veterans trial has its main date in April 2027', CHAN)
    s('cu', 'Product cost that moves with units', '$000', 'n2', B([7.2]*11, [7.0, 7.0, 6.9, 6.8, 6.9, 7.0, 7.1, 7.2, 7.3, 7.4, 7.5], [7.0, 6.8, 6.6, 6.6, 6.6, 6.7, 6.8, 6.9, 7.0, 7.1, 7.2]), 'With 1.8 fixed a quarter it repeats the third quarter. Printing in house saves a little', 'Funnel tab')
    s('cgf', 'Product cost that is fixed', '$m', 'm', B([1.8, 7.2, 6.8, 6.8, 6.9, 7.0, 7.1, 7.3, 7.5, 7.7, 7.9], [1.8, 7.3, 7.6, 8.0, 8.4, 8.8, 9.2, 9.6, 10, 10.4, 10.8], [1.8, 7.6, 8.5, 9.4, 10.4, 11.4, 12.4, 13.4, 14.4, 15.3, 16.2]), 'Plant, and clinical staff who fit the brace', 'Funnel tab')
    s('cpa', 'Ad spending for each person added by ads', '$000', 'n2', B([4.0, 4.4, 4.5, 4.6, 4.7, 4.8, 4.9, 5.0, 5.1, 5.2, 5.3], [3.7, 3.8, 3.9, 4.0, 4.1, 4.2, 4.3, 4.45, 4.6, 4.7, 4.85], [3.5, 3.6, 3.7, 3.8, 3.9, 4.0, 4.1, 4.2, 4.3, 4.4, 4.5]), '4.4 in the third quarter, about 3.55 over twelve months', 'data/processed/quarters.csv')
    s('fld', 'Field and sales staff, cash', '$m', 'm', B([3.1, 12.0, 9.3, 8.0, 7.6, 7.5, 7.7, 7.8, 8.0, 8.1, 8.3], [3.2, 12.8, 13.7, 14.7, 15.8, 16.9, 18.0, 19.1, 20.2, 21.3, 22.4], [3.2, 13.8, 16.2, 19, 22, 25, 29.5, 34, 39, 43.5, 48]), ['The board cuts from 2028. With research and general costs it ends near the 17.0 of 2023', 'Selling cost less ads: 12.6 in twelve months with some stock pay. Referrals need people in the field', 'Staff grows with referrals. From 2032 costs grow so that the margin ends near 20%, the best of the companies that bill insurers themselves'], XB)
    s('rdc', 'Research, cash', '$m', 'm', B([1.7, 6.2, 3.9, 3.0, 2.7, 2.6, 2.65, 2.7, 2.75, 2.8, 2.9], [1.7, 6.8, 7.0, 7.3, 7.6, 7.9, 8.3, 8.6, 9, 9.4, 9.8], [1.7, 7.4, 8.4, 9.4, 10.5, 11.6, 13.2, 14.9, 16.6, 18.3, 20]), '6.8 in twelve months. MyoPro 3, the hand-only device and the Utah trial', XB)
    s('gna', 'General costs, cash', '$m', 'm', B([2.7, 11.2, 8.8, 8.0, 7.7, 7.7, 7.85, 8.0, 8.2, 8.35, 8.5], [2.7, 11.6, 12.0, 12.4, 12.9, 13.4, 13.9, 14.5, 15, 15.6, 16.2], [2.7, 12.4, 13.8, 15.3, 17, 18.7, 21, 23.5, 26, 28.5, 31]), '14.4 in twelve months with about 3 of stock pay and wear. Bonuses paid in shares this year return to cash', XB)
    s('sbc_pct', 'Stock pay, % of sales', '%', 'p1', B([.055, .055, .05, .045]+[.04]*7, [.055, .06, .055, .05, .045, .042, .04, .038, .036, .034, .032], [.055, .065, .055, .048, .042, .038, .036, .034, .032, .03, .03]), 'About 0.6 a quarter is normal; 1.3 in the third quarter', F10Q+'R48.htm')
    s('capex_eq_d', 'Equipment and software', '$m', 'm', B([.2, .7]+[.6]*9, [.2, 1.0, .9, .9, 1.0, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6], [.2, 1.3, 1.5, 1.7, 2.0, 2.3, 2.6, 2.8, 3.0, 3.2, 3.4]), '0.65 in nine months of 2026, software included; 3.3 in 2025', XB); s('dep_eq_r', 'Wear, % of balance', '%', 'p', [.45]*11, 'With software write-offs it repeats 0.41 a quarter', XB); s('amort_d', 'Write-off of software on the balance sheet', '$m', 'm', [.15]+[.6]*10, '1.65 on the balance sheet', BS)
    s('ar_pct', 'Receivables, % of sales', '%', 'p1', [.122]+[.12]*10, '13.0% of twelve-month sales in September', BS); s('inv_pct', 'Stock, % of sales', '%', 'p1', [.068]*11, 'September 2026', BS); s('oca_pct', 'Prepaid items, % of sales', '%', 'p1', [.05]*11, '5.6% in September', BS); s('ap_pct', 'Payables and accrued costs, % of sales', '%', 'p1', [.145]+[.14]*10, '15.1% in September', BS); s('cl_pct', 'Deferred sales, % of sales', '%', 'p1', [.003]*11, 'September 2026', BS); s('ocl_pct', 'Taxes owed, % of sales', '%', 'p1', [.019]*11, 'September 2026', BS)
    s('cash_yield', 'Interest on cash', '%', 'p1', [.03]*11, 'My assumption, below the Treasury yield'); 
    cvn = SOLVED['conv']; Y = lambda f: {n: f(cvn[i]) for i, n in enumerate(CASES)}
    s('repay_ln', 'Loan: repayment of the part that cannot turn into shares (9.5)', '$m', 'n2', [0, 2.771, 4.75, 1.979]+[0]*7, '24 equal payments from June 2027 on 12.5: seven in 2027', LOAN+' ; '+BS); s('repay_cv', 'Loan: repayment of the part that can (3.0)', '$m', 'n2', Y(lambda v: [0, 0 if v else .875, 0 if v else 1.5, 0 if v else .625]+[0]*7), 'As above, unless the lender takes shares', LOAN)
    s('conv_cv', 'Loan turned into shares at $1.15', '$m', 'n2', Y(lambda v: [0, 0, 3.0 if v else 0]+[0]*8), 'In 2028, if the share path is then at $1.15 or more', LOAN); s('repay_fee', 'Loan: final fee', '$m', 'n2', [0, 0, 0, .56875]+[0]*7, '3.25% of the 17.5 commitment: $568,750', LOAN)
    s('rate_ln', 'Interest on the loan', '%', 'p1', [.1175]*11, 'Prime plus 4.75%, but never under 11.75%', LOAN); s('rate_cv', 'Interest on the part that can turn into shares', '%', 'p1', [.1175]*11, 'Same', LOAN)
    s('eq_plan', 'New shares sold on purpose, $m', '$m', 'm', B([0, 7]+[0]*9, [0, 9, 6]+[0]*8, [0, 12]+[0]*9), ['The board sells while it can', 'For losses, the loan and the exchange\'s equity rule', 'One larger sale after good news'], 'CashAndShares tab')
    s('xsh', 'Extra shares sold to match the record, millions', 'm', 'n2', {n: [0]*3+[SOLVED['xsh'][i]]*3+[0]*5 for i, n in enumerate(CASES)}, 'Only if a case ends under 1.5, 1.3 or 1.2 times today\'s shares', 'shared/MODEL_GUIDE.md, shares, 6b')
    s('eq_raise', 'All new shares sold on purpose, $m (the case sheets work it out)', '$m', 'm', [0]*11, 'Plan plus extra shares at their price', 'Case sheets')
    s('px_index', 'Share price path (multiple of today)', 'x', 'n3', {n: SOLVED['px'][n] for n in CASES}, 'Even yearly steps from today\'s price to the case\'s own 2031 price, then to its 2036 price', 'shared/MODEL_GUIDE.md, shares, 6a; sensitivity.py --solve')
    s('px_new', 'Price of the extra shares (multiple of today)', 'x', 'n3', {n: SOLVED['new'][n] for n in CASES}, 'The lower of the path and what the case says a share is worth that year', 'shared/MODEL_GUIDE.md, shares, 6b')
    c('prob', 'Chance of this case', '%', 'p', [.50, .30, .20], 'Count of US device companies of this size, 45 / 30 / 25, then one shift of 5 points from bull to bear. OddsRule tab', 'data/processed/odds_rule.csv')
    c('lost', 'Orders that never become a delivery', '%', 'p', .17, '16% to 20% in the last quarters, from orders, units and backlog', 'data/processed/funnel.csv'); c('u_int', 'Average sale outside the US', '$000', 'n0', 32, 'My guess: a trial brings about 20', 'Funnel tab'); c('u_op', 'Average sale to a US clinic', '$000', 'n0', 34, 'About half of the direct price', HCW); c('u_va', 'Average sale to Veterans', '$000', 'n0', 60, 'My guess', 'Funnel tab')
    c('cp_cv', 'Price at which the lender can take shares', '$', 'n2', 1.15, '$1.152: 120% of the warrant price of $0.96', LOAN); c('disc', 'Discount on shares sold for a need', '%', 'p', .25, 'Own record under $1: 31% and 20%', 'data/processed/share_sales.csv')
    c('wacc', 'Discount rate', '%', 'p', .12, '10% for a steady company, two points more for a tiny one that loses money', 'shared/MODEL_GUIDE.md'); c('tg', 'Growth after 2036 has faded', '%', 'p', [.015, .02, .025], 'Below the growth of the economy'); c('tm', 'Operating margin in the long run', '%', 'p', SOLVED['tm'], 'Rule: each case\'s own 2036 margin, at least 3%', 'sensitivity.py --solve'); c('ronic', 'Return on new capital after year 10', '%', 'p', [.10, .15, .20], 'Little plant, but receivables take cash')
    c('tax_rate', 'Tax rate', '%', 'p', .25, 'Federal 21% and states'); c('min_tax', 'Least tax a year', '$m', 'm', .4, '0.43 in the last twelve months, on losses: Germany and states', XB); c('nol0', 'Old tax losses I expect to use', '$m', 'm', [20, 40, 50], '97 federal at the end of 2025, but only a small part a year can be used', K25)
    c('dep_cogs', 'Share of wear in product cost', '%', 'p', .3, 'My guess'); c('am_cogs', 'Share of software write-offs in product cost', '%', 'p', 0, 'My guess'); c('sbc_cogs', 'Share of stock pay in product cost', '%', 'p', .05, 'My guess'); c('sbc_rnd', 'Share of stock pay in research', '%', 'p', .15, 'My guess')
    c('min_cash', 'Least cash before the model sells shares', '$m', 'm', 4, 'The lender asks for 2.5 at all times', LOAN); c('other_claims', 'Leases taken off the 2031 and 2036 price', '$m', 'm', -LEASE31, 'The sale multiples count leases as debt. 7.8 owed today, about 1.3 by contract at the end of 2031, more if renewed. Not taken off the cash-flow value, where rent is already a cost', F10Q)
    c('exit_metric', 'Sale multiple basis (1 = EBITDA, 2 = sales)', '#', 'i', 2, 'Profit is too thin'); XT = 'ExitCheck tab'; c('exit_s5', '2031 EV / sales', 'x', 'n2', SALE_X, 'Bear: Nevro\'s price in 2025. Base: halfway between the middle of all 15 billers and of the six that earned money. Bull: Electromed, which grows and earns', 'data/processed/multiple_list.csv'); c('exit_s10', '2036 EV / sales', 'x', 'n2', SALE_X, 'Same, 2036', XT); c('exit_eb5', '2031 EV / EBITDA', 'x', 'x', 0, 'Not used'); c('exit_eb10', '2036 EV / EBITDA', 'x', 'x', 0, 'Not used'); c('div_ps', 'Dividends per share', '$', 'n2', 0, 'None')
    c('prem', 'Premium a buyer pays over the path', '%', 'p', .30, 'Below the project\'s record of about 40%, because some small device sales are distress sales', 'screen/frontier/buyouts.md'); c('deal_x', 'Most a buyer pays, times sales', 'x', 'n1', [.6, 2.5, 4.7], 'Nevro 2025, IRRAS 2025, Paragon 28 2025', 'data/processed/deals.csv')
    c('w_buy', 'Chance of a buyer within five years', '%', 'p', .25, 'Middle of 29% and 21% in the odds list', 'OddsRule tab'); c('w_lend', 'Chance that the lender steps in', '%', 'p1', [.25, 0, 0], 'Two or three of about 20 in the bear part of the list ended that way. Doubled for the secured loan and thin cash', SC_); c('lend_ps', 'What shareholders get then, today\'s money', '$', 'n2', .05, 'Zynex 2026: shares cancelled. One chance in three of a forced sale that leaves about $0.14', 'https://www.sec.gov/Archives/edgar/data/846475/000110465926035292/zyxi-20260326x1512g.htm')
    c('w_dcf', 'Weight: cash flows', '%', 'p1', [.25, .375, .375], 'Equal weight with the 2031 price'); c('w_exit', 'Weight: 2031 price', '%', 'p1', [.25, .375, .375], 'As above'); c('w_cust', 'Weight: a buyer or the lender', '%', 'p1', [.50, .25, .25], 'The two chances above added')
    D = lambda k, lab, f, u='$m', fmt='m', **kw: Row(k, lab, u, fmt, d=f, agg=None, **kw)
    def Qr(k, lab, q, a, u='#', f='n0', agg='fsum', **kw): return Row(k, lab, u, f, q=q, a=a, agg=agg, **kw)
    rows = ['Funnel by quarter (2026 column: fourth quarter only, unless it says reported)', Qr('ad_ads', 'People added by ads and other routes', '={a_ads^}*{q.sea}', '={a_ads}', aq='k_ads'), Qr('ad_ref', 'People referred', '={a_ref^}*{q.sea}', '={a_ref}', aq='k_ref'), Qr('add', 'People added, reported quarters included', '={ad_ads}+{ad_ref}', '={ad_ads}+{ad_ref}', agg='sum', aq='k_add', bold=True),
            Qr('p_ads', 'Added by ads one quarter before', '={ad_ads<}', '={ad_ads}', agg='last', aq='k_pads'), Qr('p_ref', 'Referred one quarter before', '={ad_ref<}', '={ad_ref}', agg='last', aq='k_pref'),
            Qr('odir', 'Direct US orders', '=(({ad_ads<}+{p_ads<})/2*{cv_ads^}+({ad_ref<}+{p_ref<})/2*{cv_ref^})*{pay^}', '=((0.375*{ad_ads<}+0.625*{ad_ads})*{cv_ads}+(0.375*{ad_ref<}+0.625*{ad_ref})*{cv_ref})*{pay}', aq='k_odir'),
            Qr('udir', 'Direct US units delivered', '={thr^}*({bdir<}+{odir})', '=(1-{s.lost})*{odir}-({bdir}-{bdir<})', aq='k_udir', bold=True), Qr('bdir', 'Direct US backlog at the end', '={bdir<}+{odir}*(1-{s.lost})-{udir}', '={odir}/4*((1-{s.lost})/{thr}-1)', agg='last', aq='k_bdir'),
            Qr('units', 'All units, reported quarters included', '={udir}+({rev_int^}/{s.u_int}+{rev_op^}/{s.u_op}+{rev_va^}/{s.u_va})*1000/{nq}', '={udir}+({rev_int}/{s.u_int}+{rev_op}/{s.u_op}+{rev_va}/{s.u_va})*1000', agg='sum', aq='k_units', bold=True), Qr('unew', 'All units, forecast quarters only', '={units}', '={units}'),
            'Sales and the costs that move with them', Qr('rev_us_d', 'Direct to US patients', '={udir}*{px_us^}/1000+{old^}/{nq}', '={udir}*{px_us}/1000+{old}', u='$m', f='m', bold=True), D('rev_int_d', 'Outside the US', '={rev_int}', bold=True), D('rev_op_d', 'US clinics', '={rev_op}', bold=True), D('rev_va_d', 'Veterans', '={rev_va}', bold=True),
            Qr('cgv', 'Product cost that moves with units', '={unew}*{cu^}/1000', '={unew}*{cu}/1000', u='$m', f='m'), Qr('adc', 'Ads', '={ad_ads}*{cpa^}/1000', '={ad_ads}*{cpa}/1000', u='$m', f='m'),
            'Numbers for the memo (first column only)', *[Row('z_'+k, k, 'x', 'n2', d='=0', d0='=0', agg=None) for k in XKEYS]]
    ser = [tuple('in_'+x if i == 0 and x in ('rev_int', 'rev_op', 'rev_va') else x for i, x in enumerate(t)) for t in ser]
    for r in rows:
        if not isinstance(r, str):
            for a in ('q', 'a', 'd'):
                v = getattr(r, a)
                if v: setattr(r, a, re.sub(r'\{rev_(int|op|va)(\^?)\}', r'{in_rev_\1\2}', v))
    q = H['Q'][LQ]; ph = lambda k, v, w: ('ph_'+k, 'Share of the year in each quarter: '+dict(us='direct', int='outside the US', op='US clinics', va='Veterans')[k], '%', 'p1', [1.0]+v*2, w, JUDG); up = [.235, .245, .255, .265]
    return dict(ticker='MYO', name='Myomo', cur='$', gaap='US GAAP', ppy=4, stub=1, last_actual=LQ, price=price, price_date=date, price_src='NYSE American close, shared/data/raw/px_MYO.json', fy_label=lambda d: f'FY{d:%y}', xkeys=XKEYS,
        segments=[('us', 'Direct to US patients'), ('int', 'Outside the US'), ('op', 'US clinics'), ('va', 'Veterans')], hist=H, sources=src, inputs_note='The FY26 column covers only the fourth quarter of 2026.',
        hist_kpis=[('k_add', 'People added', 'n0'), ('k_ref', 'of them referred by clinics (18% of the third quarter; earlier not published)', 'n0'), ('k_ads', 'of them by ads and other routes', 'n0'), ('k_ord', 'Orders and approvals', 'n0'), ('k_bl', 'Backlog', 'n0'), ('k_units', 'Units delivered', 'n0'),
            ('k_pads', 'By ads, one quarter earlier', 'n0'), ('k_pref', 'Referred, one quarter earlier', 'n0'), ('k_odir', 'Direct US orders (my split)', 'n0'), ('k_bdir', 'Direct US backlog (my split)', 'n0'), ('k_udir', 'Direct US units (my split)', 'n0')],
        ppe_classes=[('eq', 'Equipment', 'declining')], debt=[('ln', 'Loan, part that cannot turn into shares'), ('cv', 'Loan, part that can turn into shares at $1.15'), ('fee', 'Final fee')],
        globals=[('open_ppe_eq', 'Opening equipment', '$m', round(q['ppe'], 4), 'm', 'Balance sheet 30 September 2026', BS), ('open_debt_ln', 'Loan that cannot turn into shares', '$m', 9.5, 'm', '12.5 drawn less 3.0', LOAN), ('open_debt_cv', 'Loan that can turn into shares', '$m', 3.0, 'm', 'At $1.15', LOAN), ('open_debt_fee', 'Final fee owed', '$m', .56875, 'n3', '3.25% of the 17.5 commitment', LOAN), ('cv_carry', 'Part of the convertible debt that sits in the debt above', 'x', 1, 'n2', 'All of it', LOAN)],
        scalars=scal, series=ser, qinputs=[('sea', 'People added: share of the year in each quarter', '%', 'p1', [1.0]+[.25, .26, .26, .23]*2, 'The company calls the fourth quarter the weakest for ads. 2025: 23%, 27%, 27%, 22%', Q3C), ('w_rep', 'Loan payments: share of the year in each quarter', '%', 'p1', [0, 0, 1/7, 3/7, 3/7]+[.25]*4, 'First payment June 2027', LOAN), ('w_eq', 'Planned share sales: share of the year in each quarter', '%', 'p1', [1, 0, 1, 0, 0, 0, 1, 0, 0], 'My guess: second quarter, after the yearly report and with the exchange\'s rule in view', JUDG),
            ph('us', up, 'Not used: the funnel gives each quarter'), ph('int', up, 'Rising through the year'), ph('op', up, 'Rising through the year'), ph('va', [.25]*4, 'Even')], driver_rows=rows,
        costs=[('prod', 'Product, moves with units', 'cogs', None, None, 'cgv'), ('fixc', 'Product, fixed', 'cogs', None, None, 'cgf'), ('rdc', 'Research', 'rnd', None, None, 'rdc'), ('ads', 'Ads', 'sga', None, None, 'adc'), ('fld', 'Field and sales staff', 'sga', None, None, 'fld'), ('gna', 'General', 'sga', None, None, 'gna')],
        shares=dict(basic=[('Common shares, 3 November 2026', 40.099174, '2026-11-03', F10Q), ('Prepaid warrants (cost $0.0001 to use)', 3.763258, '2026-11-12', 'SEC EDGAR, CIK 1369290, Schedule 13G/A of 12 November 2026'), ('Share units not yet vested', 1.765235, LQ, F10Q+'R36.htm')], options=[('Lender\'s warrant, to 4 November 2030', 1.367187, .96, F10Q+'R36.htm')], converts=[('Loan that can turn into shares', 3.0, 1.15, LOAN)], notes=['The case sheets count the lender\'s warrant at today\'s price, so it is left out there. In the bull it would add up to 2% more shares by 2031.', 'If the company is sold, the lender gets the warrant shares without paying.']),
        case_story=STORY, val_note='Cash flows and a 2031 price weigh the same. A buyer weighs 25% in every case. In the bear the lender weighs another 25%.', verdict=VERDICT, custom_note='A buyer in 2029 (path plus 30%, at most the like deal), and in the bear the lender, by their chances',
        custom_value=lambda m, si: (lambda c, p, S: f"=($D${S['w_buy']}*MIN({m.G['price']}*{c}${p['px_index']}*(1+$D${S['prem']}),MAX(0.01,($D${S['deal_x']}*{c}{p['rev']}+{c}{p['cash']}-{c}{p['debt']})/{c}{p['sh']}))/(1+$D${S['wacc']})^((${c}$5-{m.G['valdate']})/365.25)+$D${S['w_lend']}*$D${S['lend_ps']})/MAX(0.0001,$D${S['w_buy']}+$D${S['w_lend']})")(L(m.col['fy', 3]), m.pos, m.sr),
        extra_tabs={'Funnel': first(funnel), 'Payment': payment, 'ExitCheck': exit_tab, 'OddsRule': odds_tab, 'CashAndShares': cash_tab, 'BigIdea': late(big_idea), 'WhatIf': late(whatif)},
        frontier=dict(title='normal care after a stroke', story='One in ten of the new people who suit the brace gets one each year. Sums on the BigIdea tab.', rev='=BigIdea!B10', rev_why='6,000 US braces a year at $60,000, plus $40m abroad', margin=.20, margin_why='Electromed, a device company that bills Medicare itself, earns 19%', mult=12, mult_why='About 2.4 times sales, what Electromed sells for (2.5)', net_cash=0, net_cash_why='New money is spent on the way', shares=80, shares_why='1.75 times today: several share sales on the way', notes=['My odds are 4%: one of 26 like companies grew sales 8.6 times in ten years. NOT counted in my value or in either price range. The WhatIf tab shows both.']),
        reverse=dict(m0=-.10, m0_why='Third quarter of 2026: -14%, and about -9% with normal stock pay', s2c=4.0, s2c_why='Receivables and stock less payables take little cash; equipment is small', margins=[.03, .06, .10, .15, .20], verdict=REVERSE),
        peers=[('Tactile Systems', 'TCMD', 600.78, 356.42, 274.46, 40.5, .114, 'https://stockanalysis.com/stocks/tcmd/statistics/'), ('Electromed', 'ELMD', 189.59, 75.57, 59.68, 15.63, .1412, 'https://stockanalysis.com/stocks/elmd/statistics/'), ('Inogen', 'INGN', 87.11, 355.06, 156.82, -7.99, .018, 'https://stockanalysis.com/stocks/ingn/statistics/'), ('Viemed', 'VMD', 350.88, 310.37, 178.17, 56.4, .18, 'https://stockanalysis.com/stocks/vmd/statistics/')], comp_gp=31.92, comp_ebitda=-8.56, comp_src='StockAnalysis, 26 December 2026, last twelve months',
        comps_note='Four companies that bill insurers themselves. A fifth, Zynex, went through court protection and its shares were cancelled in March 2026.',
        guidance=[('Sales', 'FY26', 46.0, 47.0, None, '{rev@fy0}', 'm', 'The guide leaves 11.9 to 12.9 for the fourth quarter', Q3C), ('Sales', 'Q4 FY26', 11.85, 12.85, 12.03, '{rev@fq0}', 'm', 'Consensus from FMP', Q3C), ('Sales', 'FY27', None, None, 51.1, '{rev@fy1}', 'm', 'No guidance yet. Consensus needs about 820 people added a quarter at today\'s conversion; 600 came in the third quarter', 'https://stockanalysis.com/stocks/myo/forecast/'), ('Sales', 'FY28', None, None, 58.8, '{rev@fy2}', 'm', 'Same', 'FMP financial estimates, 26 December 2026')],
        unit_econ=[('People added', 'n0', '{add}'), ('All units', 'n0', '{units}'), ('Sales for each unit, $000', 'n1', '{rev}/{units}*1000')])
