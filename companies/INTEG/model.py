"""Integrum AB (Stockholm: INTEG B) model configuration. Swedish kronor, IFRS accounts. Years end in October: see data/spot_check.md for every input and the time it was set.
US sales are built in US$ and turned into kronor once, at FX (European Central Bank). data/processed/solved.json holds what follows from the inputs by rule (sale multiples, price path, extra shares, long-run margin): sensitivity.py --solve writes it, and checks in the workbook test it."""
import csv, json, os, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'shared/scripts'))
from modelkit import Row, CASES, L
import market
from fair_multiple import peers as peer_ratio
HERE = Path(__file__).parent; P = HERE/'data/processed'
FX = round(1/market.usd('SEK'), 6)      # kronor for one US dollar
JUDG = 'Judgment'
rd = lambda f: list(csv.DictReader(open(P/f)))
Q2 = 'https://storage.mfn.se/82dbc554-fa19-4d23-bc19-411b4b02ffb3/integrum-interim-report-august-october-2026-final.pdf'
AR = 'https://storage.mfn.se/5374dcb2-2699-4a3f-a5d5-3b5d2801a8f5/arsredovisning-2025-2026.pdf'
YOUNG, SKIN = 'https://pubmed.ncbi.nlm.nih.gov/41084122/', 'https://pubmed.ncbi.nlm.nih.gov/21290085'
VA, ANTH, AETNA = 'https://department.va.gov/vha/community-care/cdi-templates/cdi-00008/', 'https://www.anthem.com/medpolicies/abc/active/gl_pw_e003563.html', 'https://www.aetna.com/cpb/medical/data/1000_1099/1045.html'
OPS, SC_ = 'data/processed/operations.csv (company reports)', 'data/spot_check.md'
C3 = ('B', 'C', 'D')
NQ = ['Q3 2023/24', 'Q4 2023/24', 'Q1 2024/25', 'Q2 2024/25', 'Q3 2024/25', 'Q4 2024/25', 'Q1 2025/26', 'Q2 2025/26', 'Q3 2025/26', 'Q4 2025/26', 'Q1 2026/27', 'Q2 2026/27']
NE = ['2024-01-31', '2024-04-30', '2024-07-31', '2024-10-31', '2025-01-31', '2025-04-30', '2025-07-31', '2025-10-31', '2026-01-31', '2026-04-30', '2026-07-31', '2026-10-31']
WTD = [18.435, 18.435, 18.93, 19.397, 19.397, 20.94, 21.334, 21.334, 24.40, 26.668, 26.668, 27.97]      # my estimate from issue dates
SHARES = dict(sh=29.334701)
TARGET = {'Bear': 1.5, 'Base': 1.3, 'Bull': 1.2}
SOLVED = dict(s5=[1.2, 3.0, 4.5], s10=[1.2, 3.0, 4.0], tm=[.03, .10, .18], px={n: [1.0]*10 for n in CASES}, new={n: [1.0]*10 for n in CASES}, xsh=[1., 1., 1.])
if (P/'solved.json').exists(): SOLVED = json.loads((P/'solved.json').read_text())

# ------------------------------------------------------------------ history
def accounts():
    D = {}
    for r in rd('accounts.csv'): D.setdefault(r['period'], {})[r['line']] = float(r['value_sek'])/(1 if 'per share' in r['line'] else 1e6)
    return D
def pick(d, *starts):
    for s in starts:
        for k, v in d.items():
            if k.startswith(s): return v
    return 0.0
def history():
    D = accounts(); ops = {r['quarter']: r for r in rd('operations.csv')}; H = {'A': {}, 'Q': {}}; allq = {}
    for q, e, w in zip(NQ, NE, WTD):
        d = D[q]; b = D['FY '+q[3:]] if q.startswith('Q4') else d; i = lambda *k: pick(d, *['income: '+x for x in k]); c = lambda *k: pick(d, *['cashflow: '+x for x in k]); B = lambda *k: pick(b, *['balance: '+x for x in k]); o = ops[q]; stu = float(o['study_income_sek_thousand'] or 0)/1000
        own, oth = i('Work performed'), i('Other operating income'); da = -i('Depreciation')
        h = {'seg_us': round(float(o['sales_us'])/1000-stu, 3), 'seg_ot': float(o['sales_other'])/1000, 'seg_st': stu, 'rev': i('Net sales'), 'cogs': -i('Cost of goods'), 'rnd': 0.0, 'sga': -i('Other external')-i('Personnel')+da, 'other_opex': -i('Other operating expenses')-own-oth, 'ebit_rep': i('Operating profit'),
             'int_exp': -i('Financial expenses'), 'int_inc': i('Financial income'), 'tax': -i('Income tax'), 'ni_rep': i('Profit/loss for the period', 'Profit/loss for the year'), 'da': da, 'sbc': 0.0, 'shares_wtd': w}
        h['seg_us'] = round(h['rev']-h['seg_ot']-h['seg_st'], 6)
        cap = -c('Cash flow from investing'); iss = c('New share issue')+c('Warrants'); fin = c('Cash flow from financing'); s, z = c('Liquid assets at the start'), c('Liquid assets at end')
        cfo = c('Cash flow from operating activities (my sum', ) if any(k.startswith('cashflow: Cash flow from operating activities (my sum') for k in d) else d.get('cashflow: Cash flow from operating activities', c('Cash flow from operating activities before')+c('Cash flow from changes'))
        h.update(cfo=cfo, capex=cap, acq=0.0, cfi_oth=0.0, equity_iss=iss, cff_oth=fin-iss, dcash_rep=z-s); h['fx'] = round(z-s-cfo+cap-fin, 6)
        lease = B('Lease liabilities')+B('Total non-current liabilities'); eq = B('Total equity attributable', 'Total equity')
        h.update(cash=B('Liquid assets'), ar=B('Accounts receivable')+B('Other receivables'), inv=B('Total inventories'), oca=B('Tax assets')+B('Prepaid'), ppe=B('Total tangible assets')+B('Right of use'), intang=B('Total intangible assets'), goodwill=0.0, onca=B('Deferred tax assets'), assets_rep=B('TOTAL ASSETS'),
                 ap=B('Accounts payable')+B('Accrued expenses'), cl=0.0, ocl=B('Other current liabilities'), debt=lease, oncl=0.0, equity=eq)
        gap = sum(h[k] for k in 'cash ar inv oca ppe intang onca'.split())-sum(h[k] for k in 'ap ocl debt equity'.split()); h['ocl'] = round(h['ocl']+gap, 6) if abs(gap) < .02 else h['ocl']      # the reports round to thousands: up to 0.003 goes here
        h.update(k_ous=float(o['first_operations_us'] or 0) or None, k_oot=float(o['first_operations_other'] or 0) or None, k_own=own, k_ext=cap-own)
        allq[e] = h
        if e >= '2024-10-31': H['Q'][e] = h
    FL = 'seg_us seg_ot seg_st rev cogs rnd sga other_opex ebit_rep int_exp int_inc tax ni_rep da sbc cfo capex acq cfi_oth equity_iss cff_oth fx dcash_rep k_own k_ext'.split()
    for y in (2024, 2025, 2026):
        es = NE[4*(y-2024):4*(y-2024)+4]; last = allq[es[-1]]; a = {k: round(sum(allq[e][k] for e in es), 6) for k in FL}; a['shares_wtd'] = round(sum(allq[e]['shares_wtd'] for e in es)/4, 3)
        a.update({k: last[k] for k in 'cash ar inv oca ppe intang goodwill onca assets_rep ap cl ocl debt oncl equity'.split()})
        if y > 2024: a.update({k: sum(allq[e][k] for e in es) for k in ('k_ous', 'k_oot')})
        H['A'][es[-1]] = a
    src = [(r['line'], r['period'], r['period_end'], round(float(r['value_sek']), 2), 'page '+r['page'], 'data/processed/accounts.csv', r['source_url'], '2026-12-26') for r in rd('accounts.csv') if r['period'] in NQ or 'audited' in r['period']]
    src += [(r['description'], r['type'], r['period_or_asof'], f"{r['value']} {r['unit']}", r['note'], r['id'], r['source_url'], '2026-12-26') for r in rd('facts.csv')]
    return H, src, D

# ------------------------------------------------------------------ helpers for extra tabs
def sc(m, n, k): return f'{n}!$D${m.sr[k]}'
def widths(ws, a, rest, *last):
    ws.column_dimensions['A'].width = a
    for j in range(2, 16): ws.column_dimensions[L(j)].width = rest
    for c, w in last: ws.column_dimensions[c].width = w
def notes(m, ws, r, ts):
    for i, t in enumerate(ts): m.put(ws, r+i, 1, t, italic=True)
def table(m, ws, r, rows, c0=1):
    """rows: (label, value, format, note). Blue = typed input."""
    for i, (a, v, f, w) in enumerate(rows): m.put(ws, r+i, c0, a); m.put(ws, r+i, c0+1, v, f, None if isinstance(v, str) else '0000FF'); m.put(ws, r+i, c0+2, w)
    return r+len(rows)
LATE = []
def late(f): return lambda m, ws: LATE.append((f, ws))      # tabs that need Valuation or BuyZone first
def fund(m):
    """New money. Shares sold for the plan (eq_plan), and any the engine adds to keep the least cash, fetch the price path less the discount. Shares added only to match the record (xsh) fetch px_new, the lower of the path and the worth in the case."""
    for n in CASES:
        ws = m.sheets[n]; p = m.pos; G = m.G['price']; k = f"(1/(1-$D${m.sr['disc']})-1)"
        for y in range(1, 11):
            c = L(m.col['fy', y]); r = lambda x: f'{c}{p[x]}'
            ws[r('eq_raise')].value = f"={r('eq_plan')}+{r('xsh')}*{G}*{r('px_new')}"
            if y >= 3: ws[r('sh')].value += f"+({r('eq_plan')}+{r('raise_x')})*{k}/{r('px')}+{r('xsh')}*(1-{G}*{r('px_new')}/{r('px')})"
        for i in range(m.nq):
            c = L(m.col['fq', i]); f = L(m.col['fy', m.qfy[i]]); ws[f"{c}{p['sh']}"].value += f"+({f}{p['eq_plan']}/{m.nn[m.qfy[i]]}+{c}{p['raise_x']})*{k}/{c}{p['px']}"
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
WK = 'code29 cost5h cost5l fxold buy25 now idea3 g_lo g_hi half blip price parts ukr med code press study cost cogs fxd fxu peers tinyall nordic norat own18 dealmid nobuy buy2 odd0 oddr r10 r14 idea1 raise dcf snow s_good s_weak good weak goodx weakx'.split()
XKEYS = ['pct_new', 'pct_skin', 'cum_bear', 'cum_base', 'cum_bull', 's31_bear', 's31_base', 's31_bull', 'px_us', 'x5_bear', 'x5_base', 'x5_bull', 'gr5_bear', 'gr5_base', 'gr5_bull', 'gr6_bear', 'gr6_base', 'gr6_bull', 'om_bear', 'om_base', 'om_bull', 'ratio', 'rfac', 'tiny', 'nord', 'evs', 'bidnow', 'bidx', 'mult_bear', 'mult_base', 'mult_bull', 'sh_bear', 'sh_base', 'sh_bull', 'r5_bear', 'r5_base', 'r5_bull', 'n_bear', 'n_base', 'n_bull', 'idea_rev', 'idea_x', 'tp6', 'tp12', 'ltmg', 'd100', 'd500', 'fxavg', 'pay_bear', 'pay_base', 'pay_bull', 'dev31', 'own_px', 'od_be', 'od_ba', 'od_bu', 'raise_bear', 'raise_base', 'raise_bull']+[f'w_{k}_{a}' for k in WK for a in ('be', 'ba', 'bu', 'w', 'lo', 'hi')]

def patients(m, ws):
    X = m.X; m.title('Patients', 'Who can get this operation in the US, and how many my cases need', 'Sourced = from a paper or report. Judgment = my guess. The waiting pool is the weakest number on this page.')
    m.head(ws, 4, ['Step', 'Number', 'Label and source'])
    r = table(m, ws, 5, [('Above-knee amputations in the data, 2001 to 2014', 362867, 'n0', 'Sourced: '+YOUNG), ('of which suited an implant', 8444, 'n0', 'Sourced, same paper'), ('New people a year who suit it', '=B6/14', 'n0', 'Follows. The data are 12 years old and leave out military patients'), ('Share with skin trouble from a socket', .36, 'p', 'Sourced, one US survey: '+SKIN), ('New people a year with trouble', '=B7*B8', 'n0', 'Follows'),
        ('Years of such people still alive and waiting', 30, 'n0', 'Judgment. No count exists'), ('Waiting pool at the start', '=B9*B10', 'n0', 'Judgment. I use 6,500'), ('US first operations, 12 months to October 2026', '='+m.h('A', 'k_ous', '2026-10-31'), 'n0', 'Reported: '+Q2), ('   as a share of all new people who suit it', '=B12/B7', 'p', 'Follows'), ('   as a share of new people with trouble', '=B12/B9', 'p', 'Follows. So growth must come from the waiting pool'), ('US hospital systems that offer it', 30, 'n0', 'Reported in December 2024: "over 30". No newer count'), ('First operations a year for each', '=B12/B15', 'n1', 'Follows')])
    X.update(pct_new='Patients!$B$13', pct_skin='Patients!$B$14'); r += 1
    m.head(ws, r, ['First operations by quarter', *[e[:7] for e in NE[3:]], 'Source'])
    for k, lab in (('k_ous', 'US'), ('k_oot', 'Other countries')):
        r += 1; m.put(ws, r, 1, lab); [m.put(ws, r, 2+j, '='+m.h('Q', k, e), 'n0') for j, e in enumerate(NE[3:])]; m.put(ws, r, 11, OPS)
    r += 1; m.put(ws, r, 1, 'All', bold=True); [m.put(ws, r, 2+j, f'={L(2+j)}{r-2}+{L(2+j)}{r-1}', 'n0', bold=True) for j in range(9)]
    r += 1; m.put(ws, r, 1, 'Growth on a year earlier'); [m.put(ws, r, 2+j, f'={L(2+j)}{r-1}/{L(j-2)}{r-1}-1', 'p') for j in range(4, 9)]
    r += 1; m.put(ws, r, 1, 'US: twelve months, growth'); m.put(ws, r, 10, f"={m.h('A','k_ous','2026-10-31')}/{m.h('A','k_ous','2025-10-31')}-1", 'p', bold=True); X['ltmg'] = f'Patients!$J${r}'; ok = []; r += 2
    for n in CASES:
        m.head(ws, r, [f'{n} case', *m.fyl[1:]]); R = lambda k, y: m.ref(n, k, 'fy', y); q = r
        for i, (lab, f, fmt) in enumerate((('US first operations', lambda y, c: R('ops_us', y), 'n0'), ('Waiting pool at the end of the year', lambda y, c: R('pool', y), 'n0'), ('Payer access, today = 1', lambda y, c: R('pay', y), 'n2'), ('Share of the pool treated in the year', lambda y, c: f"{R('ops_us',y)}/{R('pool',y-1)}", 'p1'), ('Against all new people who suit it', lambda y, c: f'{c}{q+1}/$B$7', 'p'), ('Treated since today, all years', lambda y, c: f'SUM($B{q+1}:{c}{q+1})', 'n0'))): m.put(ws, q+1+i, 1, lab); [m.put(ws, q+1+i, 1+y, '='+f(y, L(1+y)), fmt) for y in range(1, 11)]
        ok += [f'Patients!F{q+5}<=0.6', f'Patients!K{q+2}>0']; X[f's31_{n.lower()}'] = f'Patients!$F${q+5}'; X[f'cum_{n.lower()}'] = f'Patients!$K${q+6}'; r = q+8
    m.checks.append(('Patients: no case treats over 60% of the yearly new people by FY31 or empties the pool by FY36', '=AND('+','.join(ok)+')'))
    m.head(ws, r, ['What one US patient brings', 'Value', 'Source']); H = lambda k: m.h('A', k, '2026-10-31')
    table(m, ws, r+1, [('US sales, 12 months, without study income, SEK m', '='+H('seg_us'), 'm', 'Reported by region; study income 6.2 taken out'), ('First operations', '='+H('k_ous'), 'n0', 'Reported'), ('SEK m for each', f'=B{r+1}/B{r+2}', 'n3', 'Follows'), ('Average SEK for a US$ in those months, weighted by US sales', '=FX!B16', 'n2', 'FX tab'), ('US$000 for each first operation', f'=B{r+3}/B{r+4}*1000', 'n1', 'Follows. The dossier said 59, at the rate of 24 December'), ('   of which system and both operations', f"={m.ref('Base','px_us','fy',1)}", 'n1', 'My split'), ('   of which parts for earlier patients', f'=B{r+5}-B{r+6}', 'n1', 'My split. 600 earlier patients is my estimate'), ('What one US study says the hospital pays for the operations, US$000', 54.463, 'n1', 'Quoted by Aetna: '+AETNA)]); X['px_us'] = f'Patients!$B${r+5}'
    widths(ws, 62, 11, ('C', 14))

def payment(m, ws):
    X = m.X; m.title('Payment', 'Who pays in the US, and what a yes or a no would change', 'A narrow yes from three payers, a no from one, and silence from Medicare.'); m.head(ws, 4, ['Payer', 'Position', 'Since', 'What it means', 'Source'])
    D = [('Veterans Affairs', 'Pays: needed care', 'June 2024', 'Weight, blood-vessel, diabetes and bone limits', VA), ('Anthem', 'Pays: needed care', 'February 2025, reviewed February 2026', 'Ages 18 to 70, no diabetes, cannot use a socket. Also covers the shin and the arm', ANTH), ('Humana, Kentucky Medicaid plan', 'Members may be eligible', 'Policy HUM-2194-001, effective 7 October 2025', 'FDA criteria, ages 22 to 65, thigh only. The arm is ruled out. One state plan: I did not confirm others', 'https://assets.humana.com/is/content/humana/Prostheticspdf'), ('Aetna', 'Does not pay: unproven', '', 'The Axor II safety part too', AETNA), ('Medicare', 'No national decision found', '', 'Hospitals ask case by case. I did not open the rate files, which need a license', 'data/research.md, part G'), ('Billing code for the operation', 'None: billed as "unlisted" (27599)', '', 'No request for a limb implant on the code panel agendas of September 2025, February, May and September 2026 and February 2027, read 26 December 2026. So a permanent code before 2029 looks unlikely (inference)', 'https://www.ama-assn.org/system/files/cpt-panel-february-2027-agenda.pdf'), ('Billing code for the connector', 'L5991', 'October 2023', 'The outer part has a code', 'data/research.md, part G')]
    for i, d in enumerate(D): [m.put(ws, 5+i, 1+j, v) for j, v in enumerate(d)]
    m.head(ws, 14, ['Payer access in my cases, today = 1', *m.fyl[1:]])
    for i, n in enumerate(CASES): m.put(ws, 15+i, 1, n); [m.put(ws, 15+i, 1+y, '='+m.ref(n, 'pay', 'fy', y), 'n2') for y in range(1, 11)]; X[f'pay_{n.lower()}'] = f'Payment!$F${15+i}'
    m.head(ws, 20, ['What a change is worth, SEK a share', 'Today', 'With it', 'How I ran it']); m.pay_ws = ws
    widths(ws, 44, 13)

def bid(m, ws):
    X = m.X; m.title('Bid', 'The offer of 2025: what happened, and what it says today', 'OsteoCentric, a private Texas maker of bone screws, offered SEK 44 in cash. It got 69.4% and needed 90%.'); D = rd('bid_timeline.csv'); m.head(ws, 4, ['Date', 'Event', 'SEK a share', 'Source'])
    for i, d in enumerate(D): m.put(ws, 5+i, 1, d['date']); m.put(ws, 5+i, 2, d['event']); m.put(ws, 5+i, 3, float(d['price_sek']) if d['price_sek'] else None, 'px', '0000FF'); m.put(ws, 5+i, 4, d['source'])
    r = 6+len(D); m.head(ws, r, ['The sums', '', 'Value', 'Note']); q = r
    T = [('Shares accepted, millions', 14.809139, 'n3', 'Securities Council 2025:45'), ('Shares at the time, millions', 21.334328, 'n3', 'Company'), ('Accepted', f'=C{q+1}/C{q+2}', 'p1', ''), ('Founder: shares left out because of wrong account numbers, millions', 6.01778, 'n3', 'Company, November 2025'), ('With the founder', f'=(C{q+1}+C{q+4})/C{q+2}', 'p1', 'Over the 90% that was asked. The bidder could also have gone on with 69.4% and chose not to'), ('Shares today, millions', '='+m.named['sh_basic'], 'n3', ''), ('SEK 44 on all shares of today, SEK m', f'=44*C{q+6}', 'm0', 'A buyer would have to pay this much for the same price per share'), ('SEK 939m, spread over the shares of today, SEK', f'=939/C{q+6}', 'px', 'The same total as in 2025'), ('That total over 12-month sales', f"=939/{m.h('A','rev','2026-10-31')}", 'x', ''), ('Fall since the bid price', f"={m.G['price']}/44-1", 'p', '')]
    for i, (a, v, f, w) in enumerate(T): m.put(ws, q+1+i, 1, a); m.put(ws, q+1+i, 3, v, f, None if isinstance(v, str) else '0000FF'); m.put(ws, q+1+i, 4, w)
    X.update(bidnow=f'Bid!$C${q+8}', bidx=f'Bid!$C${q+9}')
    notes(m, ws, q+12, ['Swedish rules (Takeover rules for certain trading platforms 2025, II.24): a bidder whose offer lapses may not return for 12 months unless the target board backs the new offer. That bar ended about 16 September 2026. I found no new offer.', 'The bid price is not an input anywhere in this model. A buyer in my cases pays the price of that case plus a premium, at a chance taken from past companies of this kind.'])
    r = q+16; m.head(ws, r, ['A buyer in my cases', *CASES]); S = lambda n: f"{m.G['price']}*{m.ref(n,'px_index','fy',3)}"
    for i, (lab, f, fmt) in enumerate((('Chance within five years', lambda n: sc(m, n, 'w_cust'), 'p'), ('Share price in the case, October 2029', S, 'px'), ('Premium', lambda n: sc(m, n, 'prem'), 'p'), ('What the buyer pays', lambda n: f"{S(n)}*(1+{sc(m,n,'prem')})", 'px'), ('Worth today', lambda n: m.val(n, 'cust'), 'px'), ('Price over sales of that year', lambda n: f"({S(n)}*(1+{sc(m,n,'prem')})*{m.ref(n,'sh','fy',3)}-{m.ref(n,'cash','fy',3)}+{m.ref(n,'debt','fy',3)})/{m.ref(n,'rev','fy',3)}", 'x'))): m.put(ws, r+1+i, 1, lab); [m.put(ws, r+1+i, 2+j, '='+f(n), fmt) for j, n in enumerate(CASES)]
    X.update({f'mult_{n.lower()}': f'Bid!${c}${r+6}' for n, c in zip(CASES, C3)})
    r += 9; m.head(ws, r, ['Prices paid for device companies', 'Buyer', 'Price over sales', 'SEK a share for Integrum today', 'Source']); D = rd('deals.csv')
    for i, d in enumerate(D): k = r+1+i; m.put(ws, k, 1, d['target']+(' (failed)' if d['target'] == 'Integrum' else '')); m.put(ws, k, 2, d['buyer']); m.put(ws, k, 3, float(d['price_to_sales']), 'x', '0000FF'); m.put(ws, k, 4, f"=(C{k}*{m.h('A','rev','2026-10-31')}+{m.val('Base','cash0')}+{m.val('Base','debt0')})/{m.named['sh_fd']}", 'px'); m.put(ws, k, 5, d['source_url'])
    notes(m, ws, r+2+len(D), ['Sellers in this list are the ones that found a buyer. The multiples rest on last year\'s or that year\'s sales, as the source gives them.']); widths(ws, 62, 16, ('B', 44))

def fx(m, ws):
    m.title('FX', 'The dollar: what the last twelve months were earned at', 'US sales come in dollars. The dossier divided them by the rate of 24 December, which made a US patient look 10% cheaper than they are.'); m.head(ws, 4, ['Quarter to', 'SEK for a US$, average', 'US sales, SEK m', 'US sales, US$ m', 'Source'])
    for i, d in enumerate(rd('fx_quarters.csv')): r = 5+i; m.put(ws, r, 1, d['quarter_end']); m.put(ws, r, 2, float(d['sek_per_usd_average']), 'n2', '0000FF'); m.put(ws, r, 3, f"={m.h('Q','seg_us',d['quarter_end'])}+{m.h('Q','seg_st',d['quarter_end'])}", 'm'); m.put(ws, r, 4, f'=C{r}/B{r}', 'n2'); m.put(ws, r, 5, d['source'])
    m.put(ws, 15, 1, 'Rate used in the model'); m.put(ws, 15, 2, '='+sc(m, 'Base', 'usd'), 'n3'); m.put(ws, 15, 5, 'European Central Bank, 24 December 2026, through shared/scripts/market.py'); m.put(ws, 16, 1, 'Average of the last four quarters, weighted by US sales', bold=True); m.put(ws, 16, 2, '=SUM(C10:C13)/SUM(D10:D13)', 'n2', bold=True); m.put(ws, 17, 1, 'Lift to US sales from today\'s rate'); m.put(ws, 17, 2, '=B15/B16-1', 'p'); m.X['fxavg'] = 'FX!$B$16'
    m.put(ws, 18, 1, 'US sales in dollars, last four quarters against the four before... growth of the last two quarters on a year earlier'); m.put(ws, 18, 2, '=(D12+D13)/(D8+D9)-1', 'p'); ws['A18'].value = 'US sales in dollars, last two quarters on a year earlier (study income in)'
    notes(m, ws, 20, ['About 40% of running costs are in dollars (10 of 36 staff, on average, sat in the US in 2025/26, plus the US sales effort): my estimate. So a 10% move in the dollar moves profit by about 10% of US sales less a third of itself.']); widths(ws, 60, 16)

FORM = 'MIN(12,1.55*EXP(2.4*(MIN(.6,MAX(-.2,{c}{a}))+2*MIN(.6,MAX(-.2,{c}{b})))/3+1.5*(MIN(.7,MAX(.2,{c}{g}))-.2)+1.75*MIN(.3,MAX(0,{c}{o}))))'      # shared/scripts/fair_multiple.py, without the industry ratio
KIND = [(r['name'], *[float(r[k]) for k in ('EV/sales', 'growth this year', 'growth next year', 'gross margin', 'operating margin')], r['source']) for r in rd('industry_peers.csv')]
KR = 34+len(KIND)
RATIO = peer_ratio(str(P/'industry_peers.csv'))[0]
def exit_tab(m, ws):
    X = m.X; m.exit_ws = ws; m.title('ExitCheck', 'What the company sells for in FY31 and FY36, and why', 'One formula for every company in this project (shared/scripts/fair_multiple.py), fitted on 1,864 past prices of US companies with sales over $20M. Integrum is smaller than all of them, so I test it against tiny device companies below.')
    for y0, q in ((5, 4), (10, 16)):
        R = lambda n, k, y=y0: m.ref(n, k, 'fy', y); m.head(ws, q, [f'FY{26+y0}', *CASES, 'How'])
        nx = (lambda n: f"{R(n,'rev',6)}/{R(n,'rev',5)}-1") if y0 == 5 else (lambda n: f"{R(n,'rev',10)}/{R(n,'rev',9)}-1")
        rows = [('Sales growth of the year', lambda n, c: f"{R(n,'rev')}/{R(n,'rev',y0-1)}-1", 'p1', 'Model'), ('Sales growth of the next year', lambda n, c: nx(n), 'p1', 'Model' if y0 == 5 else 'The model stops here, so the same growth again'), ('Gross margin', lambda n, c: f"{R(n,'gp')}/{R(n,'rev')}", 'p1', 'Model. The formula counts it up to 70%, and with the 13% of commissions taken off it would still be near 70%'), ('Operating margin, all development as cost', lambda n, c: f"({R(n,'ebit')}+{R(n,'amort')})/{R(n,'rev')}", 'p1', 'Model. The write-off of old development is added back, as US rules would show neither'),
                ('The formula with the industry ratio, times sales', lambda n, c: ('.5*' if n == 'Bear' else '')+'MIN(12,'+FORM.format(c=c, a=q+1, b=q+2, g=q+3, o=q+4)+f'*$H${KR+1})', 'x', 'Base and bull: the middle. Bear: half of it, the rule for a small company that loses money today'), ('Used', lambda n, c: sc(m, n, f'exit_s{y0}'), 'x', 'solved.json, rounded')]
        for i, (lab, f, fmt, w) in enumerate(rows): m.put(ws, q+1+i, 1, lab, bold=i > 3); [m.put(ws, q+1+i, 2+j, '='+f(n, L(2+j)), fmt, bold=i > 3) for j, n in enumerate(CASES)]; m.put(ws, q+1+i, 5, w)
        m.checks.append((f'ExitCheck: the FY{26+y0} multiples are those of the formula in every case', '=AND('+','.join(f'ABS(ExitCheck!{c}{q+5}-ExitCheck!{c}{q+6})<0.02' for c in C3)+')'))
        if y0 == 5: X.update({f'{k}_{n.lower()}': f'ExitCheck!${c}${q+i}' for k, i in (('gr5', 1), ('gr6', 2), ('om', 4), ('x5', 6)) for n, c in zip(CASES, C3)})
    m.head(ws, 26, ['Price path and new shares', *CASES, 'Rule'])
    for i, (lab, f, fmt, w) in enumerate((('Price path in FY31, SEK', lambda n: f"{m.G['price']}*{m.ref(n,'px_index','fy',5)}", 'px', 'Must equal the case\'s own FY31 price'), ('The case\'s own FY31 price, SEK', lambda n: m.val(n, 'p5'), 'px', 'Engine'), ('Extra shares in FY30 fetch, SEK', lambda n: f"{m.G['price']}*{m.ref(n,'px_new','fy',4)}", 'px', 'The lower of the two lines below'), ('   the path that year', lambda n: f"{m.G['price']}*{m.ref(n,'px_index','fy',4)}", 'px', ''), ('   what the case says a share is worth that year', lambda n: f"{m.val(n,'val')}*(1+{sc(m,n,'wacc')})^(({n}!{L(m.col['fy',4])}$5-{m.G['valdate']})/365.25)", 'px', ''))): m.put(ws, 27+i, 1, lab); [m.put(ws, 27+i, 2+j, '='+f(n), fmt) for j, n in enumerate(CASES)]; m.put(ws, 27+i, 5, w)
    m.checks += [('ExitCheck: the price path ends at each case\'s own FY31 price', '=AND('+','.join(f'ABS(ExitCheck!{c}27/ExitCheck!{c}28-1)<0.01' for c in C3)+')'), ('ExitCheck: extra shares fetch the lower of the path and the worth in the case', '=AND('+','.join(f'ABS(ExitCheck!{c}29/MIN(ExitCheck!{c}30,ExitCheck!{c}31)-1)<0.01' for c in C3)+')')]
    X.update({f'r5_{n.lower()}': f"{m.ref(n,'px_index','fy',5)}" for n in CASES})
    r = 33; m.head(ws, r, ['Industry ratio: makers of limbs, joints and bone implants', 'EV / sales', 'Growth this year', 'Growth next year', 'Gross margin', 'Operating margin', 'The formula', 'Its multiple over the formula'])
    for i, (n, *v, s) in enumerate(KIND): k = r+1+i; m.put(ws, k, 1, n); m.put(ws, k, 2, v[0], 'x', '0000FF'); [m.put(ws, k, 3+j, x, 'p', '0000FF') for j, x in enumerate(v[1:])]; m.put(ws, k, 7, '='+FORM.format(c='', a=f'C{k}', b=f'D{k}', g=f'E{k}', o=f'F{k}'), 'x'); m.put(ws, k, 8, f'=B{k}/G{k}', 'n2')
    m.put(ws, KR, 1, 'Middle', bold=True); m.put(ws, KR, 2, f'=MEDIAN(B{r+1}:B{KR-1})', 'x', bold=True); m.put(ws, KR, 8, f'=MEDIAN(H{r+1}:H{KR-1})', 'n2', bold=True); m.put(ws, KR+1, 1, 'What the formula is multiplied by: the ratio to the power one third', bold=True); m.put(ws, KR+1, 8, f'=MAX(.5,MIN(2,H{KR}))^(1/3)', 'n2', bold=True); X.update(ratio=f'ExitCheck!$H${KR}', rfac=f'ExitCheck!$H${KR+1}', own_px=f'ExitCheck!$B${KR}')
    r = KR+4; T = rd('tiny_peers.csv'); m.head(ws, r, ['Tiny listed device companies, named before I saw their prices', 'EV / sales', 'Sales growth', 'Operating margin', 'Nordic', 'Source'])
    for i, d in enumerate(T): k = r+1+i; m.put(ws, k, 1, d['name']); m.put(ws, k, 2, f"={d['ev_m']}/{d['sales_12m_m']}", 'x'); m.put(ws, k, 3, float(d['growth_12m']), 'p', '0000FF'); m.put(ws, k, 4, float(d['operating_margin']), 'p', '0000FF'); m.put(ws, k, 5, 'yes' if i < 3 else ''); m.put(ws, k, 6, d['source'])
    z = r+len(T); m.put(ws, z+1, 1, 'Middle of the ten', bold=True); m.put(ws, z+1, 2, f'=MEDIAN(B{r+1}:B{z})', 'x', bold=True); m.put(ws, z+2, 1, 'Middle of the three Nordic ones', bold=True); m.put(ws, z+2, 2, f'=MEDIAN(B{r+1}:B{r+3})', 'x', bold=True); m.put(ws, z+3, 1, 'Integrum today', bold=True); m.put(ws, z+3, 2, f"=({m.named['mktcap']}-{m.val('Base','cash0')}-{m.val('Base','debt0')})/{m.h('A','rev','2026-10-31')}", 'x', bold=True); X.update(tiny=f'ExitCheck!$B${z+1}', nord=f'ExitCheck!$B${z+2}', evs=f'ExitCheck!$B${z+3}')
    m.eq = z+6; notes(m, ws, z+4, ['Dropped before the count: Ekso Bionics (became a computing company) and Episurf (sales up more than sixfold through a purchase). Most American ones on this list shrink or lose half of their sales or more each year.']); widths(ws, 62, 13, ('F', 16))

def odds_tab(m, ws):
    D = rd('odds_rule.csv'); m.title('OddsRule', 'Case odds from 49 small US device companies', 'Rule written before I looked at what became of them: sales after five years under 1.3 times is bear, 2.5 times or more is bull. A bought company counts half base and half bear. Any other end is bear.')
    r0 = 20; m.head(ws, r0, ['Company', 'Start year', 'Growth then', 'Sales then, US$', 'Times after five years', 'End', 'First reading: bear', 'base', 'bull', 'Second reading: bear', 'base', 'bull', 'Source'])
    pts = lambda g: [None]*3 if not g else [.5, .5, 0.0] if g == 'bought' else [float(g == k) for k in ('bear', 'base', 'bull')]
    for i, d in enumerate(D):
        r = r0+1+i; m.put(ws, r, 1, d['company']); m.put(ws, r, 2, int(d['start_year']), 'i'); m.put(ws, r, 3, float(d['growth_start']), 'p', '0000FF'); m.put(ws, r, 4, float(d['sales_start_usd']), 'n0', '0000FF'); m.put(ws, r, 5, float(d['times']) if d['times'] else None, 'n2', '0000FF'); m.put(ws, r, 6, d['end']); m.put(ws, r, 13, d['source'])
        for j, v in enumerate(pts(d['group_a'])+pts(d['group_b'])): m.put(ws, r, 7+j, v, 'n1', '0000FF')
    z = r0+len(D); m.head(ws, 4, ['Reading', *CASES, 'Companies'])
    for r, lab, cs in ((5, 'First: growth of 10% to 20% at the start', 'GHI'), (6, 'Second: growth of 0% to 20% at the start', 'JKL')):
        m.put(ws, r, 1, lab); m.put(ws, r, 5, f'=COUNT({cs[0]}{r0+1}:{cs[0]}{z})', 'i'); [m.put(ws, r, 2+j, f'=SUM({c}{r0+1}:{c}{z})/E{r}', 'p1') for j, c in enumerate(cs)]
    m.put(ws, 7, 1, 'Middle of the two', bold=True); [m.put(ws, 7, 2+j, f'=({c}5+{c}6)/2', 'p1', bold=True) for j, c in enumerate(C3)]; m.put(ws, 8, 1, 'Rounded to 5 points'); [m.put(ws, 8, 2+j, v, 'p', '0000FF') for j, v in enumerate((.5, .3, .2))]; m.put(ws, 9, 1, 'Shift for a reason special to Integrum'); [m.put(ws, 9, 2+j, v, 'p', '0000FF') for j, v in enumerate((-.05, .05, 0))]; m.put(ws, 9, 5, 'First operations up 24% in the last six months, and close to break-even'); m.put(ws, 10, 1, 'My odds', bold=True); [m.put(ws, 10, 2+j, '='+sc(m, n, 'prob'), 'p', bold=True) for j, n in enumerate(CASES)]
    m.checks.append(('OddsRule: my odds are the rounded count plus one shift of at most 10 points', '=AND('+','.join(f'ABS(OddsRule!{c}8+OddsRule!{c}9-OddsRule!{c}10)<0.001,ABS(OddsRule!{c}8-OddsRule!{c}7)<0.03,ABS(OddsRule!{c}9)<0.101' for c in C3)+')')); m.X.update(od_be='OddsRule!$B$7', od_ba='OddsRule!$C$7', od_bu='OddsRule!$D$7')
    m.put(ws, 12, 1, 'My sales in FY31, times today'); [m.put(ws, 12, 2+j, f"={m.ref(n,'rev','fy',5)}/{m.ref(n,'rev','fy',0)}", 'n2') for j, n in enumerate(CASES)]; m.put(ws, 12, 5, 'About 8 points of this come from the stronger dollar'); m.X.update({f'n_{n.lower()}': f'OddsRule!${c}$12' for n, c in zip(CASES, C3)}); m.put(ws, 13, 1, 'Middle of each group in the first reading'); [m.put(ws, 13, 2+j, v, 'n2', '0000FF') for j, v in enumerate((.71, 1.57, 6.89))]
    notes(m, ws, 15, ['Five of the 27 and nine of the 49 were bought within five years: 18% in both. That is my chance of a buyer.', 'These are US companies that file with the SEC. Integrum is Swedish. A sales record says nothing about share prices.', 'Two companies sit in different groups in the two readings, because their first year with matching growth is a different one.']); widths(ws, 44, 13)

def cash_tab(m, ws):
    X = m.X; m.title('CashAndShares', 'Cash, who paid for new shares before, and how each case is funded', 'SEK m unless shown.'); m.head(ws, 4, ['Date', 'Kind', 'New shares, m', 'Price, SEK', 'Close before', 'Discount', 'Raised', 'Source']); D = rd('share_issues.csv'); num = lambda x: float(x) if x.replace('.', '').isdigit() else None
    for i, d in enumerate(D): r = 5+i; n_ = num(d['new_shares']); m.put(ws, r, 1, d['date']); m.put(ws, r, 2, d['kind']); m.put(ws, r, 3, n_/1e6 if n_ else 'missing', 'n2', '0000FF'); m.put(ws, r, 4, num(d['price_sek']) or 'missing', 'n2', '0000FF'); m.put(ws, r, 5, num(d['close_before_sek']), 'n2', '0000FF'); m.put(ws, r, 6, float(d['discount_pct'])/100 if num(d['discount_pct']) else None, 'p1', '0000FF'); m.put(ws, r, 7, float(d['gross_sek_million']), 'm', '0000FF'); m.put(ws, r, 8, d['source_url'])
    z = 4+len(D); m.put(ws, z+1, 1, 'Average', bold=True); m.put(ws, z+1, 6, f'=AVERAGE(F5:F{z})', 'p1', bold=True); r = z+3
    notes(m, ws, r, ['The buyers of September 2026: Cicero Fonder, Nowo Fund Management, Curam Holding, three private investors or their firms, Exelity and Nordic Compound Invest. In December 2025: the holders. Costs of that sale were about 5.2 of 42.7.', 'So I sell new shares 15% under the path: about 8 points of discount and 7 of cost.']); r += 3
    m.head(ws, r, ['How each case is funded', *m.fyl]); B = lambda n, k, y: m.ref(n, k, 'fy', y)
    for n in CASES:
        for lab, f, fmt in ((f'{n}: cash at year end', lambda y: B(n, 'cash', y), 'm'), (f'{n}: cash used before new shares (free cash flow)', lambda y: B(n, 'fcf', y) if y else None, 'm'), (f'{n}: raised for the plan', lambda y: f"{B(n,'eq_plan',y)}+{B(n,'raise_x',y)}" if y else None, 'm'), (f'{n}: raised to match the record', lambda y: f"{B(n,'raise_s',y)}-{B(n,'eq_plan',y)}" if y else None, 'm'), (f'{n}: shares, m', lambda y: B(n, 'sh', y), 'm')):
            r += 1; m.put(ws, r, 1, lab); [m.put(ws, r, 2+y, '='+f(y), fmt) for y in range(11) if f(y)]
        X[f'raise_{n.lower()}'] = f'SUM(CashAndShares!$C${r-2}:$G${r-2})'
        X[f'sh_{n.lower()}'] = f'CashAndShares!$B${r+0}' if False else f"{B(n,'sh',5)}/{m.named['sh_fd']}"
    m.checks.append(('CashAndShares: shares grow at least 1.5, 1.3 and 1.2 times by FY31', '=AND('+','.join(f"{X[f'sh_{n.lower()}']}>={TARGET[n]-.005}" for n in CASES)+')'))
    r += 2; m.head(ws, r, ['Trading, 12 months', 'Value', 'Note']); q = r
    table(m, ws, r+1, [('A normal day, SEK', 273000, 'n0', 'Middle of 250 days, stockanalysis.com prices, read 26 December 2026'), ('An average day, SEK', 434000, 'n0', 'A few busy days lift it'), ('Days with less than SEK 100,000', 48, 'n0', 'Of 250'), ('Days to buy or sell SEK 100,000, at 10% of a normal day', f'=100000/(B{q+1}*0.1)', 'n1', ''), ('Days to buy or sell SEK 500,000, at 10% of a normal day', f'=500000/(B{q+1}*0.1)', 'n1', 'Half as many at 20%')]); X.update(d100=f'CashAndShares!$B${q+4}', d500=f'CashAndShares!$B${q+5}'); widths(ws, 56, 12, ('B', 16))

def profit_tab(m, ws):
    X = m.X; m.title('TrueProfit', 'Profit with all development as cost, SEK m', 'Integrum puts most development on its balance sheet. US rules would not. My forecast books all of it as cost.'); q = sorted(m.H['Q']['cols'])[-8:]; m.head(ws, 4, ['', *[e[:7] for e in q], 'Last 12 months', 'Last 6 months'])
    rows = [('Sales', 'rev'), ('Operating result, as reported', 'ebit'), ('Development put on the balance sheet: own staff', 'k_own'), ('Bought from others', 'k_ext'), ('Write-off of assets', 'da')]
    for i, (lab, k) in enumerate(rows): r = 5+i; m.put(ws, r, 1, lab); [m.put(ws, r, 2+j, '='+m.h('Q', k, e), 'm') for j, e in enumerate(q)]; m.put(ws, r, 10, f'=SUM(F{r}:I{r})', 'm', bold=True); m.put(ws, r, 11, f'=SUM(H{r}:I{r})', 'm', bold=True)
    m.put(ws, 10, 1, 'One-time: customs refund (-), April write-downs (+)'); [m.put(ws, 10, 2+j, v, 'm', '0000FF') for j, v in enumerate((0, 0, 0, 0, 0, 15.0, -6.2, 0))]; m.put(ws, 10, 10, '=SUM(F10:I10)', 'm', bold=True); m.put(ws, 10, 11, '=SUM(H10:I10)', 'm', bold=True)
    m.put(ws, 11, 1, 'Result before write-offs, all development as cost, no one-time items', bold=True); [m.put(ws, 11, c, f'={L(c)}6-{L(c)}7-{L(c)}8+{L(c)}9+{L(c)}10', 'm', bold=True) for c in range(2, 12)]; m.put(ws, 12, 1, 'Study income in it'); [m.put(ws, 12, 2+j, '='+m.h('Q', 'seg_st', e), 'm') for j, e in enumerate(q)]; m.put(ws, 12, 10, '=SUM(F12:I12)', 'm'); m.put(ws, 12, 11, '=SUM(H12:I12)', 'm')
    X.update(tp12='TrueProfit!$J$11', tp6='TrueProfit!$K$11'); notes(m, ws, 13, ['The write-downs are "about 15" in the year-end report, 7 of it stock. The part of other spending that went into tools is in "bought from others": most of it is development.', 'Write-offs in April 2026 hold a write-down too, so the April column here is a little too kind. Look at the last six months.'])
    m.head(ws, 17, ['Running costs in my cases', *m.fyl[1:]]); r = 17
    for n in CASES:
        for lab, k in (('running costs', 'c_fix'), ('development', 'c_dev'), ('operating result', 'ebit')): r += 1; m.put(ws, r, 1, f'{n}: {lab}'); [m.put(ws, r, 1+y, '='+m.ref(n, k, 'fy', y), 'm') for y in range(1, 11)]
    X['dev31'] = m.ref('Base', 'c_dev', 'fy', 5)
    r += 2; m.head(ws, r, ['Check on the start: running costs, last six months, SEK m', 'Value', 'Note']); H = lambda k: f"({m.h('Q',k,q[-2])}+{m.h('Q',k,q[-1])})"
    table(m, ws, r+1, [('Outside costs and staff', f"={H('sga')}-{H('da')}", 'm', 'Reported'), ('less commissions, freight and storage at 13% of sales', f"=-0.13*{H('rev')}", 'm', '11.9 of 91.4 moved in 2025/26'), ('For a full year', f'=2*(B{r+1}+B{r+2})', 'm', 'Own development staff is still in it'), ('At today\'s dollar, with 40% in dollars', f"=B{r+3}*(1+0.4*(FX!B15/9.62-1))", 'm', '9.62 is the average rate of those six months'), ('My FY27, running costs and own development staff (4)', f"={m.ref('Base','c_fix','fy',1)}+4", 'm', 'Base')]); widths(ws, 62, 11)

def audit(m, ws):
    D = m.c['raw']; m.title('AuditedYears', 'Do the figures tie? Audited years against the quarters, SEK m', 'The company\'s years ended in April. My history adds four quarters to October, so this tab shows that the quarters add up to the audited years, and explains what does not.')
    Y = ['2023/24', '2024/25', '2025/26']; r = 3
    LN = [('Sales', 'income: Net sales', 'income: Nettoomsättning'), ('Operating result', 'income: Operating profit', 'income: Rörelseresultat'), ('Result', 'income: Profit/loss for the', 'income: Årets resultat'), ('Cash at year end', 'balance: Liquid assets', 'cashflow: Likvida medel vid årets slut')]
    ok = []
    for y in Y:
        r += 1; m.head(ws, r, [f'Year to April 20{y[-2:]}', 'Audited', 'Four quarters', 'Gap', 'Why'])
        A = D[f'FY {y} audited']; Qs = [D.get(f'Q{i} {y}') for i in (1, 2, 3, 4)]; F_ = D[f'FY {y}']
        for lab, k, sv in LN:
            a = pick(A, sv); s = pick(F_, k) if 'balance' in k else sum(pick(q, k) for q in Qs); r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 2, a, 'n2', '0000FF'); m.put(ws, r, 3, s, 'n2', '0000FF'); m.put(ws, r, 4, f'=B{r}-C{r}', 'n2'); ok.append(f'ABS(AuditedYears!D{r})<0.3'); m.put(ws, r, 5, '' if abs(a-s) < .03 else 'The audit changed the year-end report a little, after the quarters were printed')
        r += 1
    m.checks.append(('AuditedYears: four quarters come within 0.3 of the audited year in every line', '=AND('+','.join(ok)+')'))
    r += 1; m.head(ws, r, ['Sums that did not tie (21 of 253)', 'Left', 'Right', 'Gap', 'Why, and what the model does'])
    DO = {'Q2 2024/25': ' Model: long-term lease debt counted once; the sheet balances.', 'FY 2025/26': ' Model: uses the quarters as printed; total cash ties.', 'FY 2023/24': ' Model: uses the quarters as printed; total cash ties.'}
    for d in rd('accounts_checks.csv'):
        if d['result'] == 'DIFFERENCE': r += 1; m.put(ws, r, 1, f"{d['period']}: {d['test']}"); [m.put(ws, r, 2+j, float(d[k])/1e6, 'n2', '0000FF') for j, k in enumerate(('left_sek', 'right_sek', 'difference_sek'))]; m.put(ws, r, 5, d['why']+DO.get(d['period'], ' Model: not used, or the audited figure.'))
    widths(ws, 74, 13, ('E', 90))

def big_idea(m, ws):
    X = m.X; m.title('BigIdea', 'What if limbs that feel become normal?', 'Three things at once by 2036: the FDA widens the label to below the knee, most insurers pay, and e-OPRA is on sale. Written down before the first run.'); m.head(ws, 4, ['Step', 'Value', 'Why'])
    table(m, ws, 5, [('First operations a year in 2036', 2000, 'n0', 'Judgment. I found no count of below-knee people who would suit it. 603 a year above the knee suit it today: this needs three times that, so the shin must open'), ('US$000 for each', '='+m.ref('Bull', 'px_us', 'fy', 10), 'n1', 'As in the bull case. A nerve-linked version would probably cost more'), ('People with an implant who buy parts', 9000, 'n0', 'Judgment: ten years of growth to 2,000 a year'), ('US$000 a year for each', '='+m.ref('Bull', 'pt_us', 'fy', 10), 'n2', 'As in the bull case'), ('Sales, SEK m', '=(B5*B6+B7*B8)/1000*'+sc(m, 'Bull', 'usd'), 'm0', ''), ('Times sales today', f"=B9/{m.h('A','rev','2026-10-31')}", 'x', ''), ('Bull case today, SEK', '='+m.val('Bull', 'val'), 'px', ''), ('Big idea today, SEK', '=Frontier!B%d' % m.fr['pv'], 'px', 'Frontier tab'), ('Big idea against bull', '=B12/B11', 'x', 'The guide asks for clearly more than the bull')]); X.update(idea_rev='BigIdea!$B$9', idea_x='BigIdea!$B$13')
    m.head(ws, 16, ['The record: 47 small device companies that started in 2011 to 2015', 'Sales after about ten years, times the start', 'Start and latest year read'])
    for i, (a, v, w) in enumerate((('Novocure', 655.4/10.4, '2013 to 2025'), ('Axogen', 225.2/4.8, '2011 to 2025'), ('Semler Scientific', 56.3/2.3, '2013 to 2024'), ('Nevro', 408.5/18.1, '2012 to 2024'), ('ViewRay (went bankrupt, no 2023 accounts)', 102.2/3.2, '2013 to 2022'), ('Zynex', 192.4/34.1, '2011 to 2024'), ('Pro-Dex', 77.5/24.1, '2011 to 2026'))): m.put(ws, 17+i, 1, a); m.put(ws, 17+i, 2, v, 'x', '0000FF'); m.put(ws, 17+i, 3, w)
    notes(m, ws, 25, ['Sales from the SEC data service, read 26 December 2026. Several of these started under US$5M, so their multiples flatter. About four of 47 (9%) reached 13 times and lasted.', 'Mine needs three separate wins, so I take about a third of that: 3%. In June 2026 e-OPRA moved to a subsidiary, Afyri, that may bring in other owners. Then Integrum holders would own less of it.', 'What is known of the nerve link: four people with an upper-arm version used it at home for three to seven years. The first US patient was treated in September 2026. The main result of that study is due in May 2028.']); widths(ws, 62, 16, ('C', 80))

def whatif(m, ws):
    f = P/'reruns.json'; T = json.loads(f.read_text())['rows'] if f.exists() else []
    m.title('WhatIf', 'One change at a time: SEK a share', 'Every formula of the model rerun with one change (sensitivity.py), with sale multiples, price path and new shares worked out again. Static: rerun after any change. The first row must match the live model.'); m.head(ws, 4, ['Change', *CASES, 'Fair value', 'Start buying from', 'to', 'Word'])
    for i, x in enumerate(T):
        r = 5+i; m.put(ws, r, 1, x['label']); [m.put(ws, r, 2+j, v, 'px', '0000FF') for j, v in enumerate([*x['cases'], x['weighted'], *x['start']])]; m.put(ws, r, 8, x['signal'])
        for a, c in (('be', 'B'), ('ba', 'C'), ('bu', 'D'), ('w', 'E'), ('lo', 'F'), ('hi', 'G')): m.X[f"w_{x['key']}_{a}"] = f'WhatIf!${c}${r}'
    if T:
        m.checks.append(('WhatIf: the rerun matches the live model', f"=ABS(WhatIf!$E$5-Valuation!E{m.V['val']})<0.06")); at = {x['key']: 5+i for i, x in enumerate(T)}
        m.head(m.exit_ws, m.eq, ['The same model with other sale multiples', *CASES, 'Fair value', 'Start from', 'to', 'Word']); r = m.eq
        for k in ('now', 'norat', 'peers', 'tinyall', 'nordic', 'dealmid'):
            if k in at: r += 1; m.put(m.exit_ws, r, 1, f'=WhatIf!A{at[k]}'); [m.put(m.exit_ws, r, 2+j, f'=WhatIf!{L(2+j)}{at[k]}', 'px') for j in range(7)]
        r = 20
        for k, w in (('code29', 'Base gets the payer access of the bull from FY29'), ('code', 'Base gets the payer access of the bull'), ('med', 'Every case keeps the payer access of the bear'), ('press', 'A press-fit rival is approved in 2028: half of US growth after FY28 goes to it, and prices fall 10%, in base and bull')):
            if k in at: r += 1; m.put(m.pay_ws, r, 1, f'=WhatIf!A{at[k]}'); m.put(m.pay_ws, r, 2, f'=WhatIf!E{at["now"]}', 'px'); m.put(m.pay_ws, r, 3, f'=WhatIf!E{at[k]}', 'px'); m.put(m.pay_ws, r, 4, w)
    widths(ws, 100, 13)

# ------------------------------------------------------------------ inputs
OPS_US = {'Bear': [.0192, .0191, .0191, .0190, .0190, .0191, .0191, .0193, .0194, .0196], 'Base': [.0220, .0235, .0247, .0258, .0269, .0282, .0295, .0308, .0320, .0333], 'Bull': [.0232, .0260, .0285, .0313, .0346, .0380, .0415, .0457, .0502, .0550]}
PAY = {'Bear': [.98, .93]+[.90]*8, 'Base': [1.0, 1.03, 1.07, 1.11, 1.15, 1.18, 1.21, 1.24, 1.27, 1.30], 'Bull': [1.05, 1.15, 1.28, 1.40, 1.50, 1.58, 1.65, 1.70, 1.75, 1.80]}
grow = lambda a, g, n=10: [round(a*(1+g)**i, 4) for i in range(n)]

def config():
    H, src, raw = history(); date, price = market.close('INTEG'); ser = []; scal = []; B = lambda a, b, c: {'Bear': a, 'Base': b, 'Bull': c}; same = lambda v: B(v, v, v); N0 = SHARES['sh']
    def s(k, lab, u, f, v, why, source=JUDG, *seed): ser.append((k, lab, u, f, v, why, source, *seed))
    def c(k, lab, u, f, v, why, source=JUDG): scal.append((k, lab, u, f, v, why, source))
    s('reach', 'Share of the waiting pool treated in the year, at today\'s payer access', '%', 'p1', {k: v for k, v in OPS_US.items()}, ['The last six months were a blip. Focus hospitals stay few', '127 of 6,500 is 2.0% today. More from today\'s hospitals and a few new ones. US first operations rose 5% over twelve months and 19% over the last six', 'Hospitals add surgeons and the patient website works'], OPS, .0195)
    s('pay', 'Payer access in the US, today = 1', 'x', 'n2', PAY, ['One payer tightens, or an approved press-fit rival takes its place', 'Veterans Affairs and Anthem pay, Aetna does not. A few smaller payers follow', 'Most private payers follow Anthem and the operation gets a billing code around 2029'], f'{VA} ; {ANTH} ; {AETNA}', 1.0)
    s('ops_ot', 'First operations outside the US', '#', 'n0', B([62, 61, 60, 61, 62, 63, 64, 65, 66, 67], [76, 84, 92, 99, 106, 114, 122, 130, 138, 145], [86, 106, 128, 150, 172, 192, 211, 229, 246, 262]), ['Ukraine stays a pilot and Germany does not grow', '68 in twelve months, 52 a year before. Ukraine: up to 25 operations in 2026, more than half with OPRA', 'Ukraine buys for years and Germany grows'], OPS, 68)
    s('px_us', 'US income for each first operation: implant, rod, tools', 'US$000', 'n1', B([57.5]*10, grow(57.5, .01), grow(57.5, .02)), ['Hospitals push back', 'Without study income and currency, sales grew as fast as operations, so price did not rise', 'A code of its own supports the price'], 'Patients tab; my split', 57.5)
    s('pt_us', 'US parts and upkeep for each earlier patient, a year', 'US$000', 'n2', B([1.70]*10, grow(1.75, .01), grow(1.80, .015)), 'Safety part (Axor II), rods and screws. The company gives no figure. My split of US income: about an eighth', 'Patients tab; '+JUDG, 1.75)
    s('px_ot', 'Income for each first operation outside the US', 'SEK m', 'n3', B([.34]*10, grow(.34, .01), grow(.34, .02)), '23.1 over 68 in twelve months', OPS, .34)
    s('study', 'Study income', '$m', 'm', B([2]+[0]*9, [5.5, 4, 2]+[0]*7, [8, 8, 6, 4, 2]+[0]*5), ['Paid in advance and used up: other short debts fell from 9.4 to 4.6 in six months', '6.2 in the last six months. The below-knee study runs to 2028', 'A second study follows'], Q2, 6.2)
    s('cog', 'Product cost, % of sales', '%', 'p1', B([.18]*10, [.17]*10, [.165, .165, .165, .16, .16]+[.16]*5), '16.7% last quarter on the new footing; 18.2% the quarter before without the customs refund', Q2, .17)
    s('com', 'Commissions, freight and storage, % of sales', '%', 'p1', [.13]*10, '11.9 of cost moved out of product cost for 2025/26: 13.0% of sales. No sign that it falls with size', Q2, .13)
    s('fix', 'Other running costs', '$m', 'm', B([88, 78, 74, 74, 74, 75.5, 77, 78.5, 80, 82], [90, 96, 103, 110, 118, 125, 132.5, 140, 147.5, 155], [95, 109, 124, 140, 158, 176, 193, 210, 226, 242]), ['The board cuts, as it did in 2025', '88.5 a year at the pace of the last six months, 92 at today\'s dollar, less 4 shown as development. Then 7% a year, easing to 5%', 'More sales staff and surgeon training: 14% a year, easing to 7%'], 'TrueProfit tab', 88)
    s('dev', 'Development, all booked as cost', '$m', 'm', B([7, 4]+[3]*8, [8, 8.2, 8.4, 8.6, 8.8, 9.0, 9.1, 9.2, 9.4, 9.5], [9, 9.5, 10, 10.5, 11, 11.6, 12.2, 12.8, 13.4, 14]), ['Only upkeep of the approval', '4.2 of own staff time and 4.2 bought in last six months, at a yearly pace', 'Below-knee and arm filings'], Q2, 8)
    s('sbc_pct', 'Share pay, % of sales', '%', 'p1', [.01]*10, 'None is reported: staff buy options at market value. I count about 370,000 options a year as a cost', AR)
    s('capex_eq_d', 'Tools and machines bought', '$m', 'm', B([1]*10, [1.5, 1.6, 1.7, 1.8, 1.9, 2.0, 2.1, 2.2, 2.4, 2.5], [2, 2.2, 2.4, 2.6, 2.8, 3, 3.3, 3.5, 3.8, 4]), '5.4 on the balance sheet with a five-year life', AR); s('dep_eq_r', 'Wear of tools, % of balance', '%', 'p', [.33]*10, 'Five-year life', AR)
    s('capex_rou_d', 'Lease renewals, counted as spending', '$m', 'm', [1.7]*10, 'Matched by new lease debt', Q2); s('dep_rou_r', 'Wear of leased space, a year', '$m', 'm', [1.7]*10, '0.83 in the last six months', Q2)
    s('draw_ls', 'New leases', '$m', 'm', [1.7]*10, 'Same as the renewals', Q2); s('repay_ls', 'Lease payments', '$m', 'm', [1.8]+[1.7]*9, '0.88 in the last six months', Q2); s('rate_ls', 'Interest on leases', '%', 'p', [.06]*10, 'My assumption')
    s('amort_d', 'Write-off of old development, a year', '$m', 'm', [7.0]*9+[4.293], '67.3 on the balance sheet. Six-month charge 5.3, less leases 0.8 and tools 1.0', Q2)
    s('ar_pct', 'Receivables, % of sales', '%', 'p1', [.27]+[.25]*9, '29% of twelve-month sales in October, 24% of the last quarter\'s yearly pace', Q2); s('inv_pct', 'Stock, % of sales', '%', 'p1', [.235, .225, .215, .21, .205]+[.20]*5, '27% in October. It has stayed near 30 for two years while sales rose', Q2); s('oca_pct', 'Prepaid items, % of sales', '%', 'p1', [.03]*10, 'October 2026', Q2); s('ap_pct', 'Payables and accrued costs, % of sales', '%', 'p1', [.10]*10, 'October 2026', Q2); s('cl_pct', 'Customer advances', '%', 'p1', [0]*10, 'Shown in other short debts', Q2); s('ocl_pct', 'Other short debts, % of sales', '%', 'p1', [.04]*10, 'October 2026', Q2)
    s('cash_yield', 'Interest on cash', '%', 'p1', [.01]*10, 'Almost none in the last year', Q2)
    s('eq_plan', 'New shares sold to fund the plan, SEK m', '$m', 'm', B([25, 10]+[0]*8, [25]+[0]*9, [30]+[0]*9), ['The bear uses about 43 before it stops burning and starts with 31. So the board sells about 35 while it can, then cuts', 'One sale while the price is good, near the 32 a time of the last three', 'The same, to pay for growth'], 'CashAndShares tab')
    s('xsh', 'Extra shares sold to match the record, millions', 'm', 'n2', {n: [0, 0]+[SOLVED['xsh'][i]]*3+[0]*5 for i, n in enumerate(CASES)}, 'Past companies grew their share count 1.3 times in five years, small loss-makers 1.5, the best fifth 1.2. This fills the gap in FY29 to FY31. The cash stays in the company', 'shared/MODEL_GUIDE.md, shares, 6b')
    s('eq_raise', 'All new shares, SEK m (the case sheets work it out)', '$m', 'm', [0]*10, 'Plan plus extra shares at their price. The formula sits on the case sheets', 'Case sheets')
    s('px_index', 'Share price path (multiple of today)', 'x', 'n3', {n: SOLVED['px'][n] for n in CASES}, 'Even yearly steps from today\'s price to the case\'s own FY31 price, then to its FY36 price', 'shared/MODEL_GUIDE.md, shares, 6a; sensitivity.py --solve')
    s('px_new', 'Price of the extra shares (multiple of today)', 'x', 'n3', {n: SOLVED['new'][n] for n in CASES}, 'The lower of the path and what the case says a share is worth that year. So these shares create no value', 'shared/MODEL_GUIDE.md, shares, 6b; sensitivity.py --solve')
    c('prob', 'Chance of this case', '%', 'p', [.45, .35, .20], 'Count of 49 small US device companies, 50 / 30 / 20, then one shift of 5 points from bear to base. OddsRule tab', 'data/processed/odds_rule.csv'); c('usd', 'SEK for a US$', 'SEK', '0.000000', FX, 'The only conversion rate. US sales are built in dollars', 'European Central Bank, 24 Dec 2026, shared/data/raw/ecb_fx.xml')
    c('pool0', 'Waiting pool in the US today', '#', 'n0', 6500, 'Judgment: 217 new people a year with skin trouble, times 30 years', 'Patients tab'); c('new', 'New people a year who join it', '#', 'n0', 217, '603 who suit it, times 36% with skin trouble', f'{YOUNG} ; {SKIN}'); c('pts0', 'US patients with an implant today', '#', 'n0', 600, 'My estimate: US sales since the approval, over income per patient', 'Patients tab'); c('lost', 'Share of them lost each year', '%', 'p', .02, 'Judgment. 72% of implants were in place after 15 years', 'https://pubmed.ncbi.nlm.nih.gov/31888375')
    c('disc', 'Discount and cost on shares sold for the plan', '%', 'p', .15, 'Seven past sales: 7.7% under the market on average. Costs of the last rights issue came to 12% of it, less for a sale to funds', 'CashAndShares tab')
    c('wacc', 'Discount rate', '%', 'p', .12, '10% for a steady company, two points more for a tiny one that loses money', 'shared/MODEL_GUIDE.md'); c('tg', 'Growth after 2036 has faded', '%', 'p', [.015, .02, .025], 'Below the growth of the economy'); c('tm', 'Operating margin in the long run', '%', 'p', SOLVED['tm'], 'Rule: each case\'s own FY36 margin with old write-offs added back, at least 3%', 'sensitivity.py --solve'); c('ronic', 'Return on new capital after year 10', '%', 'p', [.10, .15, .20], 'Stock and receivables take cash'); c('tax_rate', 'Tax rate', '%', 'p', .21, 'The annual report counts 37.1 of tax value on 180.3 of old losses: 20.6%', AR+' note on tax')
    c('nol0', 'Old tax losses I expect to use', '$m', 'm', [60, 150, 180], '180.3 in April 2026, with no end date', AR); c('nol_lim', 'Share of profit that old losses can offset', '%', 'p', .8, 'My guess: part of profit is taxed in the US')
    c('dep_cogs', 'Share of wear in product cost', '%', 'p', 0, 'Integrum shows wear on its own line'); c('am_cogs', 'Share of old write-offs in product cost', '%', 'p', 0, 'Same'); c('sbc_cogs', 'Share of share pay in product cost', '%', 'p', 0, 'Same'); c('sbc_rnd', 'Share of share pay in development', '%', 'p', 0, 'Same')
    c('min_cash', 'Least cash before the model sells shares', '$m', 'm', 12, 'About five weeks of costs. A bank line of up to 24.1 against invoices needs the bank\'s yes each time', AR); c('other_claims', 'Other claims', '$m', 'm', 0, 'None found')
    c('exit_metric', 'Sale multiple basis (1 = EBITDA, 2 = sales)', '#', 'i', 2, 'Profit is too thin'); XT = 'ExitCheck tab'; c('exit_s5', 'FY31 EV / sales', 'x', 'x', SOLVED['s5'], 'The project\'s formula at each case\'s own growth and margins, with the ratio of 14 limb and bone companies. Bear takes half', XT); c('exit_s10', 'FY36 EV / sales', 'x', 'x', SOLVED['s10'], 'Same, FY36', XT); c('exit_eb5', 'FY31 EV / EBITDA', 'x', 'x', 0, 'Not used'); c('exit_eb10', 'FY36 EV / EBITDA', 'x', 'x', 0, 'Not used'); c('div_ps', 'Dividends per share', 'SEK', 'n2', 0, 'None')
    c('prem', 'Premium a buyer pays', '%', 'p', .30, 'Below the project\'s record for buyouts of about 40%, because some small device sales are distress sales', 'screen/frontier/buyouts.md'); c('w_dcf', 'Weight: cash flows', '%', 'p', .41, 'Equal weight with the FY31 price'); c('w_exit', 'Weight: FY31 price', '%', 'p', .41, 'As above'); c('w_cust', 'Weight: a buyer', '%', 'p', .18, '5 of 27 and 9 of 49 in the odds list were bought within five years', 'OddsRule tab')
    D = lambda k, lab, f, u='$m', fmt='m', **kw: Row(k, lab, u, fmt, d=f, agg=None, **kw)
    rows = ['US patients', D('ops_us', 'US first operations', '={pool<}*{reach}*{pay}', '#', 'n0', ab='k_ous'), D('pool', 'Waiting pool at the end of the year', '={pool<}+{s.new}-{ops_us}', '#', 'n0', ab='={s.pool0}'), D('pts', 'US patients with an implant, end of year', '={pts<}*(1-{s.lost})+{ops_us}', '#', 'n0', ab='={s.pts0}'),
            'Sales', D('sys_u', 'US systems, US$ m', '={ops_us}*{px_us}/1000', 'US$m', 'n1'), D('par_u', 'US parts and upkeep, US$ m', '=({pts<}+{pts})/2*{pt_us}/1000', 'US$m', 'n1'), D('rev_us_d', 'US patients, in kronor', '=({sys_u}+{par_u})*{s.usd}', bold=True), D('rev_ot_d', 'Other countries', '={ops_ot}*{px_ot}', bold=True), D('rev_st_d', 'Study income', '={study}', bold=True), D('ops', 'All first operations', '={ops_us}+{ops_ot}', '#', 'n0', bold=True),
            'Numbers for the memo (first column only)', *[Row('z_'+k, k, 'x', 'n2', d='=0', d0='=0', agg=None) for k in XKEYS]]
    a26 = H['A']['2026-10-31']; q = H['Q']['2026-10-31']; ph = lambda k: ('ph_'+k, 'Share of the year in each quarter', '%', 'p1', [.22, .255, .255, .27]*2, 'November to January was the weakest quarter in the last twelve months: 38 of 195 first operations', OPS); eq = [.25]*8
    return dict(ticker='INTEG', name='Integrum', cur='SEK', gaap='IFRS', ppy=4, stub=0, last_actual='2026-10-31', price=price, price_date=date, price_src='Nasdaq Stockholm close, shared/data/raw/px_INTEG.json', fy_label=lambda d: f'FY{d:%y}', xkeys=XKEYS, raw=raw,
        segments=[('us', 'US patients'), ('ot', 'Other countries'), ('st', 'Study income')], hist=H, sources=src, inputs_note='Years end in October, because the company\'s quarters did. FY27 is November 2026 to October 2027. The company itself moves to calendar years from January 2027.',
        ppe_classes=[('eq', 'Tools and machines', 'declining'), ('rou', 'Leased space', 'straight')], debt=[('ls', 'Leases')],
        globals=[('open_ppe_eq', 'Opening tools and machines', '$m', 5.441, 'm', 'Balance sheet 31 October 2026', Q2), ('open_ppe_rou', 'Opening leased space', '$m', 2.069, 'm', 'Balance sheet 31 October 2026', Q2), ('open_debt_ls', 'Opening leases owed', '$m', round(q['debt'], 4), 'm', 'Balance sheet 31 October 2026', Q2)],
        scalars=scal, series=ser, qinputs=[ph('us'), ph('ot'), ('ph_st', 'Study income: share of the year in each quarter', '%', 'p1', eq, 'Even', JUDG)], driver_rows=rows,
        costs=[('cog', 'Product', 'cogs', None, 'cog', None), ('dev', 'Development', 'rnd', None, None, 'dev'), ('com', 'Commissions, freight, storage', 'sga', None, 'com', None), ('fix', 'Other running costs', 'sga', None, None, 'fix')],
        shares=dict(basic=[('Shares, 31 October 2026 (640,000 A and 28,694,701 B)', N0, '2026-10-31', Q2)], options=[(r['program'], float(r['most_shares'])/1e6, float(r['strike_sek']), r['source_url']) for r in rd('warrants.csv') if '(over)' not in r['last_day']], notes=['The 2023 Swedish program (285,000 at SEK 59.83) ended on 30 November 2026 and is left out. All but 75,000 of the others have strikes above today\'s price.', 'The case sheets take options at today\'s price. In the bull, up to 1.2 million more shares (4%) would come with SEK 40m of strike money. That moves the bull by about 1%.']),
        case_story=STORY, val_note='Cash flows and an FY31 price weigh 41% each. A buyer weighs 18% and pays the market price path in October 2029 plus 30%. The SEK 44 of 2025 is not used.', verdict=VERDICT, custom_note='A buyer pays the case\'s own share price at the end of FY29 plus a premium, discounted to today',
        custom_value=lambda m, si: f"={m.G['price']}*{L(m.col['fy', 3])}${m.pos['px_index']}*(1+$D${m.sr['prem']})/(1+$D${m.sr['wacc']})^((${L(m.col['fy', 3])}$5-{m.G['valdate']})/365.25)",
        extra_tabs={'Patients': first(patients), 'Payment': payment, 'Bid': bid, 'FX': fx, 'ExitCheck': exit_tab, 'OddsRule': odds_tab, 'CashAndShares': cash_tab, 'TrueProfit': profit_tab, 'AuditedYears': audit, 'BigIdea': late(big_idea), 'WhatIf': late(whatif)},
        frontier=dict(title='limbs that feel', story='The FDA lets the implant be used below the knee, most insurers pay, and the version linked to nerves is on sale. Sums on the BigIdea tab.', rev='=BigIdea!B9', rev_why='2,000 first operations a year and 9,000 people buying parts, at the bull\'s prices', margin=.25, margin_why='Above the bull: running costs spread over far more patients', mult=24, mult_why='About six times sales. The formula gives about that for 15% to 20% growth at this margin', net_cash=0, net_cash_why='New money is spent on the way', shares=42, shares_why='1.43 times today: a wider label needs trials and new money', notes=['My odds are 3%: a third of the 9% of similar companies that reached 13 times their sales in about ten years, because it needs three wins at once. It is NOT counted in my value or in either price range, because at 3% it alone would lift the word from Watch to Start buying. The WhatIf tab shows both.']),
        reverse=dict(m0=-.10, m0_why='Last six months, all development as cost and without the customs refund. TrueProfit tab', s2c=2.5, s2c_why='Receivables and stock take about 35 to 40 of every 100 of new sales', margins=[.05, .10, .15, .20, .25], verdict=REVERSE),
        peers=[(d['name'], d['ticker'], float(d['ev_m']), float(d['sales_12m_m']), float(d['gross_profit_m']), float(d['ebitda_m']), float(d['growth_12m']), d['source']) for d in rd('tiny_peers.csv')], comp_gp=80.8, comp_ebitda=-14.8, comp_src='StockAnalysis, 26 December 2026, last twelve months',
        comps_note='Ten tiny listed device companies, named before I saw their prices. StockAnalysis, 26 December 2026, each in its own money. Larger limb and bone companies are on the ExitCheck tab.',
        guidance=[('First operations', 'FY27', None, None, None, '{ops@fy1}', 'n0', 'The company gives no guidance in numbers. 195 in the last twelve months; 208 at the pace of the last six', Q2), ('Sales', 'FY27', None, None, None, '{rev@fy1}', 'm', 'No guidance and no broker forecast. 108.2 in the last twelve months, 126 at the pace of the last six', Q2), ('Sales', 'Q1 FY27', None, None, None, '{rev@fq0}', 'm', 'November to January. The company reports November and December on 11 February 2027', Q2), ('Operating result', 'FY27', None, None, None, '{ebit@fy1}', 'm', 'All development as cost', JUDG)],
        unit_econ=[('US first operations', 'n0', '{ops_us}'), ('First operations elsewhere', 'n0', '{ops_ot}'), ('Payer access, today = 1', 'n2', '{pay}'), ('US patients with an implant', 'n0', '{pts}'), ('Waiting pool', 'n0', '{pool}'), ('Running costs, % of sales', 'p', '{fix}/{rev}')], hist_kpis=[('k_ous', 'US first operations', 'n0'), ('k_oot', 'First operations elsewhere', 'n0'), ('k_own', 'Own development put on the balance sheet', 'm'), ('k_ext', 'Bought development and tools', 'm')],
        summary_notes=['Years end in October. Each history year adds four reported quarters; the AuditedYears tab ties them to the audited April years.', 'Study income was named only in the last two quarters. I take it out of US sales, which is my reading.', 'The company moved commissions, freight and storage out of product cost in 2026/27. Older quarters are as filed, so their gross margin looks lower.', 'Average share counts are my estimates from the dates of the share sales.'])
STORY = {'Bear': 'The strong half-year was a blip. The study money stops. One payer tightens or a press-fit rival is approved. US first operations slip under today\'s level. The board sells shares at falling prices, then cuts costs by a sixth.',
         'Base': 'The recent pace holds in part. US first operations rise about 10% a year from more use at today\'s hospitals and a few new ones. Payers open slowly. Costs grow more slowly than sales. The company covers its running costs from about 2029 and shows an operating profit from 2032.',
         'Bull': 'Private insurers follow Anthem and the operation gets its own billing code around 2029. US first operations reach 337 a year in 2031, over half of all new people who suit it. Germany and Ukraine grow.'}
VERDICT = 'Watch'
REVERSE = ['With an operating margin of 20% in year ten, today\'s price needs sales to grow about 19% a year for ten years. With 25% it needs about 15%.', 'My base case grows 10% a year and ends with a margin of 9%. My bull case grows 18% and ends at 24%. So the price asks for something close to the bull, with cash flows alone.', 'Of 47 small US device companies that started in 2011 to 2015, I found six that grew sales more than 5 times in about ten years. One of them went bankrupt. The price asks for 4 to 6 times.']
