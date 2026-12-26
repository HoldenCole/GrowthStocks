"""TransMedics Group (TMDX) model configuration. US$ millions; cases, donors and organs in units; prices per case in US$ thousands. Sources: data/research.md, data/processed/facts.csv, SEC XBRL. Reasons for every input: data/spot_check.md"""
import csv, json, re, sys, datetime as dt
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'shared/scripts'))
from modelkit import Row, CASES, L, F
from std import standard
import market, fair_multiple
P = Path(__file__).parent/'data/processed'; RAWC = Path(__file__).parent/'data/raw'
FACT = {r['id']: r for r in csv.DictReader(open(P/'facts.csv'))}
fv = lambda k: float(FACT[k]['value'])
Q10 = 'https://www.sec.gov/Archives/edgar/data/1756262/000119312526449827/'
K10 = 'https://www.sec.gov/Archives/edgar/data/1756262/000119312526067032/'
TR = 'https://stockanalysis.com/stocks/tmdx/transcripts/'
C3, C2, C1, C425 = [f'{TR}{x}/ (secondary transcript)' for x in ('723973-q3-2026', '661016-q2-2026', '566833-q1-2026', '406201-q4-2025')]
PIP, STI, JPM, JEF = [f'{TR}{x}/ (secondary transcript)' for x in ('788447-piper-sandler-38th-annual-healthcare-conference', '788425-stifel-2026-healthcare-conference-2026', '536827-44th-annual-j-p-morgan-healthcare-conference', '788439-jefferies-global-healthcare-conference')]
UNOS = 'https://unos.org/media-resources/releases/u-s-surpasses-49000-organ-transplants-while-deceased-organ-donations-dip/'
LEVAN = 'https://doi.org/10.1111/ctr.70574 (registry data; copy in data/raw/donor_decline_levan_2026.pdf)'
KTC = 'https://kidneytransplantcollaborative.com/wp-content/uploads/KTC-LOSING-TRANSPLANTS-FOR-ALL-THE-WRONG-REASONS.pdf'
STRATA = 'https://www.fool.com/earnings/call-transcripts/2026/11/03/strata-critical-medical-srta-q3-2026-earnings-call-transcript/ (secondary)'
TERUMO = 'https://stockanalysis.com/quote/tyo/4543/transcripts/621505-investor-day-2026/ (secondary)'
NMP = 'https://pmc.ncbi.nlm.nih.gov/articles/PMC13869467/ (read in a search extract)'
GLOBE = 'https://www.bostonglobe.com/2026/05/31/business/paragonix-transmedics-organ-transplants/'
CORN = 'https://www.cornerstone.com/insights/reports/securities-class-action-settlements-2025-review-analysis'
FRAMES = 'https://data.sec.gov/api/xbrl/frames/; data/processed/base_rates.csv'
FDA = 'FDA MDUFA report (media/192669) as counted in companies/XVIVO/data/fact_check.md'
RATIO = fair_multiple.peers(Path(__file__).resolve().parent/'data/processed/industry_peers.csv')      # the 15 device makers' EV / sales against the formula today: middle, list
COMPS = 'StockAnalysis statistics pages, 24 Dec 2026, companies/TMDX/data/raw/stats_*.html. Integer (bought by KKR on 17 Nov 2026) and Penumbra (at Boston Scientific\'s offer) are left out: a deal price is not a market price'
JUDG = 'Judgment'
QE = {'2024-09-30': 'q3_24', '2024-12-31': 'q4_24', '2025-03-31': 'q1_25', '2025-06-30': 'q2_25', '2025-09-30': 'q3_25', '2025-12-31': 'q4_25', '2026-03-31': 'q1_26', '2026-06-30': 'q2_26', '2026-09-30': 'q3_26'}
CASE_P = {'24': fv('case_product_2024'), '25': fv('case_product_2025'), '26': fv('case_product_2025')}   # product revenue per US case, $k; 2026 is held at 2025, as in the dossier

def accounts():
    A = {}
    for x in csv.DictReader(open(P/'accounts.csv')): A[x['period'], x['line']] = x['value_usd']
    return lambda p, l: float(A[p, l])/1e6 if A.get((p, l)) not in (None, '') else 0.0

def history():
    seg = {'A': {}, 'Q': {}}; kp = {'A': {}, 'Q': {}}
    def split(q):
        eu, ot, fl = fv('rev_outside_us_'+q), fv('rev_other_service_'+q), fv('logistics_rev_'+q); p, s = fv('rev_product_'+q), fv('rev_service_'+q)
        return {'seg_usp': p-eu, 'seg_fly': fl, 'seg_sur': s-fl-ot, 'seg_kid': 0.0, 'seg_eu': eu, 'seg_oth': ot}
    for e, q in QE.items():
        o = split(q); n = o['seg_usp']/CASE_P[q[-2:]]*1e3; seg['Q'][e] = o
        kp['Q'][e] = {'k_c': n, 'k_pp': o['seg_usp']/n*1e3, 'k_fl': o['seg_fly']/n*1e3, 'k_su': o['seg_sur']/n*1e3, 'k_li': fv('rev_us_liver_'+q), 'k_he': fv('rev_us_heart_'+q), 'k_lu': fv('rev_us_lung_'+q), 'k_gp': fv('gm_product_'+q), 'k_gs': fv('gm_service_'+q)}
    for y in ('24', '25'):
        e = f'20{y}-12-31'; T = [split(f'q{i}_{y}') for i in range(1, 5)]; o = {k: sum(t[k] for t in T) for k in T[0]}; n = fv('us_cases_20'+y); seg['A'][e] = o
        kp['A'][e] = {'k_c': n, 'k_pp': o['seg_usp']/n*1e3, 'k_fl': o['seg_fly']/n*1e3, 'k_su': o['seg_sur']/n*1e3, **{k: sum(fv(f'{w}_q{i}_{y}') for i in range(1, 5)) for k, w in (('k_li', 'rev_us_liver'), ('k_he', 'rev_us_heart'), ('k_lu', 'rev_us_lung'))}}
    H, src = standard('TMDX', override={'cash': ['CashAndCashEquivalentsAtCarryingValue', 'Cash']}, seg=seg, kpis=kp); a = accounts()
    for fr in H:
        for e, o in H[fr].items():
            if e < '2023-12-31': continue
            b = 'BS '+e; per = 'FY'+e[:4] if fr == 'A' else f'Q{int(e[5:7])//3} {e[:4]}'
            # debt = notes + bank loan (both parts) + headquarters lease; the lease asset goes to plant
            hq, rou = a(b, 'FinanceLeaseLiability'), a(b, 'FinanceLeaseRightOfUseAsset'); d = a(b, 'ConvertibleDebtNoncurrent')+a(b, 'LongTermDebtCurrent')+a(b, 'OtherLongTermDebtNoncurrent')+hq
            o['oncl'] += o['debt']-d; o['debt'] = d; o['ppe'] += rou; o['onca'] -= rou
            iss = a(per, 'ProceedsFromStockOptionsExercised')+a(per, 'ProceedsFromStockPlans'); o['equity_iss'] = iss; o['cff_oth'] -= iss
            if e == '2026-09-30': o['acq'] = 5.31; o['cfi_oth'] += 5.31                        # PAD Aviation, net of cash
    for e, y in (('2024-12-31', '2024-12-31'), ('2025-12-31', '2025-12-31')):                  # fourth quarter: four times the year less three quarters
        H['Q'][e]['shares_wtd'] = 4*H['A'][y]['shares_wtd']-sum(H['Q'][y[:5]+m]['shares_wtd'] for m in ('03-31', '06-30', '09-30'))
    H['A'] = {e: v for e, v in H['A'].items() if e >= '2023-12-31'}; H['Q'] = {e: v for e, v in H['Q'].items() if e in QE}
    src = [s for s in src if (s[1] == 'A' and s[2] in H['A']) or (s[1] == 'Q' and s[2] in QE)]
    for k, r in FACT.items(): src.append((r['description'], '', r['period_or_asof'], r['value']+' '+r['unit'], r['id'], r['type'], r['source_url'], '2026-12-25'))
    return H, src

# ------------------------------------------------------------------ helpers for extra tabs
def sc(m, n, k): return f'{n}!$D${m.sr[k]}'
def widths(ws, a, rest, last=None):
    ws.column_dimensions['A'].width = a
    for j in range(2, 16): ws.column_dimensions[L(j)].width = rest
    if last: ws.column_dimensions[last[0]].width = last[1]
def notes(m, ws, r, ts):
    for i, t in enumerate(ts): m.put(ws, r+i, 1, t, italic=True)
LATE = []
def late(f): return lambda m, ws: LATE.append((f, ws))      # tabs that need Valuation or BuyZone first
def first(f):
    def g(m, ws):
        m.X = {}; LATE.clear(); zone = m.buyzone
        def after():
            zone()
            for fn, w in LATE: fn(m, w)
            for n in CASES:
                for k in m.c['xkeys']:
                    if k in m.X: m.put(m.sheets[n], m.pos['z_'+k], m.col['fy', 0], '='+m.X[k], 'n2')
        m.buyzone = after; f(m, ws)
    return g
XKEYS = ['ratio', 'ratio_x', 'own5_bear', 'own5_base', 'own5_bull', 'peer5_bear', 'peer5_base', 'peer5_bull', 'eb5_bear', 'eb5_base', 'eb5_bull', 'shx_bear', 'shx_base', 'shx_bull', 'g5_bear', 'g5_base', 'g5_bull', 'or_be', 'or_ba', 'or_bu', 'or_n', 'cut_lo', 'cut_hi', 'br_lo', 'br_mid', 'br_hi', 'br10_hi', 'adj_lo', 'adj_hi', 'idea_px', 'idea_pv', 'idea_x', 'idea_rev', 'room', 'ox_sh', 'maxliv', 'sale_rec', 'cv_sh', 'bear_28', 'base_27', 'base_28', 'bull_27', 'bull_28', 'win_h', 'win_l', 'win_k']+[f'w_{k}_w' for k in 'lv50 lv65 don_dn don_up px_dn px_up fl_dn sg_up m30 ht0 ht1 lg0 lg1 kd0 kd1 win3 eu0 eu2 cash fit suit r9 r11 r12 m_lo m_hi peer dcfo nosale sale33 o_2nd o_avg o_rev o_old bund svc10 cashb xold noind nosell om14 om14b omold gm3 bearold sale10 gd_hi gd_lo ev_hi ev_lo hwin hlose snow'.split()]+[f'w_{k}_{a}' for k in 'o_2nd o_avg o_rev o_old s_2nd s_avg s_rev s_old bearold snow gd_hi gd_lo ev_hi ev_lo eu0 eu2 ht0 ht1 bund'.split() for a in ('lo', 'hi')]+['w_lv50_ba', 'w_lv65_ba', 'w_don_dn_ba', 'w_don_up_ba', 'w_m30_ba', 'w_m30_hi', 'w_kd0_bu', 'w_eu0_bu', 'w_peer_hi', 'w_m_hi_hi']

def ceiling(m, ws):
    m.title('OrganCeiling', 'No case may need more organs than exist', 'Organs come from donors. "If every trial wins" counts the heart, lung and kidney gains in full, not after odds. That is the hardest test of the ceiling.')
    r = 3; ok = []; R = lambda n, k, y: m.ref(n, k, 'fy', y); mx = {}
    for n in CASES:
        r += 1; m.head(ws, r, [f'{n} case', *m.fyl[1:]]); r0 = r
        rows = [('Deceased donors in the US', lambda y: R(n, 'don', y), 'n0'), ('Livers used', lambda y: R(n, 'lv_n', y), 'n0'), ('   on TransMedics', lambda y: R(n, 'lv_c', y), 'n0'), ('   share', lambda y: R(n, 'lv_s', y), 'p'),
                ('Hearts used', lambda y: R(n, 'ht_n', y), 'n0'), ('   on TransMedics if the trial wins', lambda y: f"{R(n,'ht_n',y)}*({R(n,'ht_s',y)}+{R(n,'ht_u',y)})+{R(n,'ht_t',y)}", 'n0'), ('   share', lambda y: f'{{c}}{r0+6}/{{c}}{r0+5}', 'p'),
                ('Lungs used (transplants)', lambda y: R(n, 'lg_n', y), 'n0'), ('   on TransMedics if the trial wins', lambda y: f"{R(n,'lg_n',y)}*({R(n,'lg_s',y)}+{R(n,'lg_u',y)})+{R(n,'lg_t',y)}", 'n0'), ('   share', lambda y: f'{{c}}{r0+9}/{{c}}{r0+8}', 'p'),
                ('Kidneys used today plus unused, moved with donors', lambda y: f"30000*{R(n,'don',y)}/16550", 'n0'), ('   on TransMedics if approved', lambda y: R(n, 'kd_n', y), 'n0'), ('   share', lambda y: f'{{c}}{r0+12}/{{c}}{r0+11}', 'p'),
                ('All four organs: share on TransMedics if everything wins', lambda y: f'({{c}}{r0+3}+{{c}}{r0+6}+{{c}}{r0+9}+{{c}}{r0+12})/({{c}}{r0+2}+{{c}}{r0+5}+{{c}}{r0+8}+{{c}}{r0+11})', 'p')]
        for lab, f, fmt in rows:
            r += 1; m.put(ws, r, 1, lab, bold=lab[0] != ' ')
            for y in range(1, 11): c = L(1+y); m.put(ws, r, 1+y, '='+f(y).replace('{c}', c), fmt)
        ok += [f'MAX(OrganCeiling!B{r0+k}:K{r0+k})<={cap}' for k, cap in ((4, .75), (7, .75), (10, .6), (13, .6))]; mx[n] = r0; r += 1
    m.checks.append(('OrganCeiling: no case uses more than 75% of livers or hearts, or 60% of lungs or kidneys, even if every trial wins', '=AND('+','.join(ok)+')')); m.X['maxliv'] = f"OrganCeiling!$K${mx['Bull']+4}"
    r += 1; m.sec(ws, r, 'How much liver room is left? A rough count with one weak input', 8); r += 1; m.head(ws, r, ['', 'Value', 'Source']); q = r
    for lab, v, fmt, w in (('OrganOx sales forecast, year to March 2027, JPY bn', 25.5, 'm', TERUMO), ('US dollars per yen', round(market.usd('JPY'), 6), '0.00000', 'ECB rate in the shared price files'), ('Share sold in North America', .85, 'p', 'My assumption: Terumo says "mainly from North America"'),
                           ('Revenue per liver, US$000', 40, 'm', 'My assumption, weak: no US price is published. TransMedics takes 69 for the set; UK set price GBP 6,000 plus lease; a Canadian study had US$15,358 to 16,720 a run'), ('Livers a year on OrganOx', f'=B{q+1}*1000*B{q+2}*B{q+3}/B{q+4}*1000', 'n0', 'Follows'), ('Deceased-donor livers used, 2027 base', '='+R('Base', 'lv_n', 1), 'n0', 'Model'),
                           ('OrganOx share', f'=B{q+5}/B{q+6}', 'p', 'Would be 17% at US$70,000 a liver and 46% at US$25,000'), ('TransMedics share, late 2026 (model)', '='+R('Base', 'lv_s', 0), 'p', '"Mid to high 40%s" of US livers, '+PIP), ('Left for ice, cold pumps and pumping in the donor', f'=1-B{q+7}-B{q+8}', 'p', 'Every point of share above this must come from OrganOx')):
        r += 1; m.put(ws, r, 1, lab, bold='Left' in lab); m.put(ws, r, 2, v, fmt, None if isinstance(v, str) else '0000FF'); m.put(ws, r, 3, w)
    m.X.update(room=f'OrganCeiling!$B${r}', ox_sh=f'OrganCeiling!$B${r-2}')
    notes(m, ws, r+1, ['A registry study found warm machines on 22.9% of livers after brain death and 59.7% after circulatory death in early 2025. The US registry says machine use is not collected in a consistent way, so company claims and studies do not add up. '+NMP])
    r += 4; m.sec(ws, r, 'Why did donors fall? 2024 to 2025, US registry', 8); r += 1; m.head(ws, r, ['', '2024', '2025', 'Change']); q = r
    for lab, a, b in (('All deceased donors', 16989, 16495), ('After brain death', 9706, 8389), ('After circulatory death', 7283, 8103), ('Aged 19 to 30', 2157, 1792), ('Aged 31 to 40', 2776, 2506), ('Over 70', 573, 909), ('Indiana, Michigan, Ohio (region 10)', 1694, 1462)):
        r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 2, a, 'n0', '0000FF'); m.put(ws, r, 3, b, 'n0', '0000FF'); m.put(ws, r, 4, f'=C{r}/B{r}-1', 'p')
    notes(m, ws, r+1, ['Source: '+LEVAN+'. Donors rose in five of the seven months to July 2025 and fell in every month after that.', 'The authors name four things that came at the same time: fewer overdose deaths, critical press, tighter oversight and public distrust. They cannot prove a cause.', 'Between 20 July and 10 August 2025, 5,423 people left the California register, with 841 in one day; the 2024 average was 36 a day. '+KTC, 'Livers per donor rose while donors fell: 11,635 deceased-donor livers in 2025 is 0.70 per donor. '+UNOS])
    widths(ws, 60, 12)

def trials(m, ws):
    m.title('Trials', 'Three bets, each with its own odds', 'The value in each case uses the odds of that case. Weighted by the case odds they come back to the starting estimate below.'); X = m.X
    m.head(ws, 4, ['', 'Trial works', 'FDA says yes after that', 'Both', *CASES, 'Weighted', 'Why'])
    D = [('Heart: hearts after brain death, under 4 hours (ENHANCE B)', .58, 'p_ht', 'win_h', 'About 600 patients against a cold box, 30-day survival without moderate or severe early graft failure. For: the same machine was approved three times out of three; a new fluid aims at the heart\'s weak point. Against: it must beat a box, not match it, in a group where cold storage already does well'),
         ('Lung: all donor lungs (DENOVO)', .48, 'p_lg', 'win_l', 'About 450 patients against a cold box, 30-day survival without severe early lung failure. Early failure is common, so there is room to win. Against: lungs kept near 10C also do well, and doctors dropped OCS Lung once already (2% share eight years after approval)'),
         ('Kidney: approval by about 2031', .47, 'p_kd', 'win_k', 'First patients moved from H1 to H2 2027. The later trial must beat cold pumps that are far cheaper')]
    for i, (lab, w, k, x, why) in enumerate(D):
        r = 5+i; m.put(ws, r, 1, lab); m.put(ws, r, 2, w, 'p', '0000FF'); m.put(ws, r, 3, '=111/136', 'p'); m.put(ws, r, 4, f'=B{r}*C{r}', 'p', bold=True)
        for j, n in enumerate(CASES): m.put(ws, r, 5+j, '='+sc(m, n, k), 'p')
        m.put(ws, r, 8, '='+'+'.join(f"{L(5+j)}{r}*{sc(m,n,'prob')}" for j, n in enumerate(CASES)), 'p', bold=True); m.put(ws, r, 9, why); X[x] = f'Trials!$H${r}'
    m.checks.append(('Trials: weighted odds sit within 1.5 points of the starting estimate', '=AND('+','.join(f'ABS(Trials!H{r}-Trials!D{r})<0.015' for r in (5, 6, 7))+')'))
    notes(m, ws, 9, ['"Trial works" is my judgment. "FDA says yes": of 136 device files of this type decided by 31 March 2026 the FDA had approved 111, some after a first refusal. '+FDA, 'The comparison arm is the company\'s own cold box, CHOPS, not a rival\'s. A win would not show that OCS beats the boxes of Paragonix or XVIVO. CHOPS itself still needs FDA clearance, hoped for in H2 2027.', 'Trial design: https://clinicaltrials.gov/study/NCT07145515 and https://clinicaltrials.gov/study/NCT07340710 (copies in data/raw). The registry still shows the older plan: Part B against plain cold storage.', 'Stifel, November 2026: the chief executive described the heart endpoint as severe graft failure and survival. The registry says moderate or severe. The final version was not found.'])
    r = 14; m.head(ws, r, ['Sales after odds, $m', *m.fyl[1:]])
    for n in CASES:
        for lab, f in ((f'{n}: heart, from a trial win', lambda y: f"{m.ref(n,'ht_n','fy',y)}*{m.ref(n,'ht_u','fy',y)}*{sc(m,n,'p_ht')}*{m.ref(n,'case_r','fy',y)}/1000"), (f'{n}: lung, from a trial win', lambda y: f"{m.ref(n,'lg_n','fy',y)}*{m.ref(n,'lg_u','fy',y)}*{sc(m,n,'p_lg')}*{m.ref(n,'case_r','fy',y)}/1000"), (f'{n}: kidney', lambda y: m.ref(n, 'rev_kid', 'fy', y)), (f'{n}: outside the US', lambda y: m.ref(n, 'rev_eu', 'fy', y))):
            r += 1; m.put(ws, r, 1, lab); [m.put(ws, r, 1+y, '='+f(y), 'm') for y in range(1, 11)]
    widths(ws, 58, 12)

def mix(m, ws):
    m.title('MarginMix', 'Product, flights and surgeons each earn a different margin', 'The company reports only product and service. The split of service is my estimate, built on one outside figure: Strata, a flight broker, earned 20.8% on organ flights in Q3 2026.')
    m.head(ws, 4, ['Q3 2026, $m', 'Sales', 'Reported-basis cost', 'Margin', 'Depreciation and stock pay inside cost', 'Cash cost % of sales', 'Basis'])
    q = '2026-09-30'; h = lambda k: m.h('Q', k, q)
    D = [('Product, US and abroad', f"={h('seg_usp')}+{h('seg_eu')}", f"=B5*(1-{h('k_gp')})", 1.2, 'Margin reported: 79.2%'), ('Flights', f"={h('seg_fly')}", '=B6*(1-0.21)', 4.8, 'Assumed at Strata\'s margin. Planes stand at 296 gross; most of the depreciation outside the headquarters'), ('Charter by PAD and other', f"={h('seg_oth')}", '=B7*0.95', .05, 'Gross margin was 61.1% without PAD and 58.5% with it, so PAD earned about 5%'), ('Surgeons, staff and other transplant service', f"={h('seg_sur')}", None, .45, 'What is left')]
    for i, (lab, s, c, d, w) in enumerate(D):
        r = 5+i; m.put(ws, r, 1, lab); m.put(ws, r, 2, s, 'm'); m.put(ws, r, 3, '=C9-C6-C7' if i == 3 else c, 'm'); m.put(ws, r, 4, f'=1-C{r}/B{r}', 'p'); m.put(ws, r, 5, d, 'n2', '0000FF'); m.put(ws, r, 6, f'=(C{r}-E{r})/B{r}', 'p', bold=True); m.put(ws, r, 7, w)
    m.put(ws, 9, 1, 'All service, as reported'); m.put(ws, 9, 2, '=SUM(B6:B8)', 'm'); m.put(ws, 9, 3, f"=B9*(1-{h('k_gs')})", 'm'); m.put(ws, 9, 4, '=1-C9/B9', 'p'); m.put(ws, 9, 7, 'Margin reported: 32.2%')
    m.checks.append(('MarginMix: product and service add up to reported sales and cost', f"=AND(ABS(B5+B9-{h('rev')})<0.2,ABS(C5+C9-{h('cogs')})<0.3)".replace('B5', 'MarginMix!B5').replace('B9', 'MarginMix!B9').replace('C5', 'MarginMix!C5').replace('C9', 'MarginMix!C9')))
    r = 11; m.head(ws, r, ['Cash gross margin in the model', *m.fyl[1:]]); S = (('usp', 'US product', 'cp_us'), ('fly', 'Flights', 'cp_fl'), ('sur', 'Surgeons and staff', 'cp_su'), ('kid', 'Kidney', 'cp_kd'), ('eu', 'Outside the US', 'cp_eu'))
    for n in CASES:
        for k, lab, c in S: r += 1; m.put(ws, r, 1, f'{n}: {lab}'); [m.put(ws, r, 1+y, f"=1-{m.ref(n,c,'fy',y)}", 'p') for y in range(1, 11)]
        r += 1; m.put(ws, r, 1, f'{n}: all, before depreciation and stock pay', bold=True); [m.put(ws, r, 1+y, f"=1-({'+'.join(m.ref(n,'c_'+k,'fy',y) for k in ('usp','fly','sur','kid','eu','oth'))})/{m.ref(n,'rev','fy',y)}", 'p', bold=True) for y in range(1, 11)]
        r += 1; m.put(ws, r, 1, f'{n}: service share of sales'); [m.put(ws, r, 1+y, f"=({m.ref(n,'rev_fly','fy',y)}+{m.ref(n,'rev_sur','fy',y)}+{m.ref(n,'rev_oth','fy',y)})/{m.ref(n,'rev','fy',y)}", 'p') for y in range(1, 11)]
    widths(ws, 54, 13)

def funding(m, ws):
    m.title('Funding', 'Two bills by mid-2028: the building and the notes', 'Cash at 30 September 2026 was 511.4 with 18.4 of it tied up. Building 374.6 by 31 December 2027, notes 460.0 on 1 June 2028. Each case pays in its own way. New shares sold in 2029 to 2031 are not needed for either bill.'); r = 3
    for n in CASES:
        r += 1; m.head(ws, r, [f'{n} case, $m', *m.fyl[:5], 'What happens']); why = {'Bear': 'Shares under 94, so holders want cash. The option on the building lapses and the company rents. A 100 loan covers the gap', 'Base': 'Buys the building with cash and a 150 loan. The case is worth more than 94 a share in mid-2028, so the notes turn into shares and no second loan is needed', 'Bull': 'Pays for the building from cash. Notes turn into shares; the capped call takes some back'}[n]; r0 = r
        for i, (lab, f) in enumerate((('Cash at start', lambda y: m.ref(n, 'cash', 'fy', y-1) if y else m.ref(n, 'cash', 'aq', m.ppy-1)), ('Cash from operations' , lambda y: m.ref(n, 'cfo', 'fy', y) if y else m.ref(n, 'cfo', 'fq', 0)), ('Less: spending on plant and planes', lambda y: '-'+(m.ref(n, 'capex', 'fy', y) if y else m.ref(n, 'capex', 'fq', 0))),
                ('Building bought (0 = rented), net of interest added to the lease', lambda y: f"{m.ref(n,'draw_hq','fy',y)}-{m.ref(n,'repay_hq','fy',y)}"), ('Notes repaid in cash, net of cost written up', lambda y: f"{m.ref(n,'draw_cv','fy',y)}-{m.ref(n,'repay_cv','fy',y)}"), ('Bank loan repaid', lambda y: f"-{m.ref(n,'repay_ln','fy',y)}"), ('New loan, net', lambda y: f"{m.ref(n,'draw_nl','fy',y)}-{m.ref(n,'repay_nl','fy',y)}"),
                ('New shares sold (2029 to 2031)', lambda y: m.ref(n, 'raise_s', 'fy', y) if y else m.ref(n, 'raise_s', 'fq', 0)), ('Extra shares sold to keep minimum cash', lambda y: m.ref(n, 'raise_x', 'fy', y) if y else m.ref(n, 'raise_x', 'fq', 0)))):
            r += 1; m.put(ws, r, 1, lab); [m.put(ws, r, 2+y, '='+f(y), 'm') for y in range(5)]
            if i == 0: m.put(ws, r, 7, why)
        r += 1; m.put(ws, r, 1, 'Cash at end', bold=True); [m.put(ws, r, 2+y, f'=SUM({L(2+y)}{r0+1}:{L(2+y)}{r-1})', 'm', bold=True) for y in range(5)]; m.checks.append((f'Funding: {n} cash walk ties to the model', '=AND('+','.join(f"ABS(Funding!{L(2+y)}{r}-{m.ref(n,'cash','fy',y)})<0.1" for y in range(5))+')')); m.X.update({'Bear': {'bear_28': f'Funding!$D${r}'}, 'Base': {'base_27': f'Funding!$C${r}', 'base_28': f'Funding!$D${r}'}, 'Bull': {'bull_27': f'Funding!$C${r}', 'bull_28': f'Funding!$D${r}'}}[n])
        r += 1; m.put(ws, r, 1, 'Notes turned into shares, net new shares (m)'); [m.put(ws, r, 2+y, f"={m.ref(n,'conv_cv','fy',y)}/{sc(m,n,'cp_cv')}", 'n2') for y in range(5)]
        if n == 'Bull': m.X['cv_sh'] = f'Funding!$D${r}'
        r += 1
    r += 1; m.sec(ws, r, 'The notes are counted once', 8)
    notes(m, ws, r+1, ['Conversion price 94.00: 4.894m shares. The company bought capped calls that hand back the value between 94.00 and 141.88. So up to 141.88 the true cost of the notes is about their 460 principal, and I count them as debt.', 'Above 141.88 they cost 460/141.88 = 3.24m shares. The Shares tab uses that strike. Reported diluted shares (40.8m) count all 4.894m and ignore the capped calls.', 'In base and bull the notes turn into shares in 2028. New shares = 460 / share price up to 141.88, and 4.894m less 234.3 / share price above it. The debt goes away at the same moment.', 'The bear case keeps the building as a lease. Rent starts at 23.9 in 2028 and rises 2% a year three times, then 3%, to January 2044. Those payments are worth about 257 today at 7%, not the 351.5 in the accounts, so "other claims" adds back 95.', 'No filing or call that I read says what it will cost to fit out the building or how the purchase will be paid for. My fit-out figure is a guess of about US$100 a square foot on 498,286 square feet.'])
    widths(ws, 60, 13)

PEER = [('MMSI', 'Merit Medical'), ('LIVN', 'LivaNova'), ('HAE', 'Haemonetics'), ('LMAT', 'LeMaitre Vascular'), ('GMED', 'Globus Medical'), ('EW', 'Edwards Lifesciences'), ('AORT', 'Artivion'), ('IRTC', 'iRhythm'), ('INSP', 'Inspire Medical'), ('SIBN', 'SI-BONE'), ('TNDM', 'Tandem Diabetes'), ('GKOS', 'Glaukos'), ('AXGN', 'Axogen'), ('TMCI', 'Treace Medical'), ('PRCT', 'Procept BioRobotics')]
def peer_rows():
    out = []
    for t, nm in PEER:
        s = market.stats(t, RAWC/f'stats_{t}.html'); g = re.search(r'Revenue \(ttm\) [\d.,]+[BMT] ([+-][\d.,]+)%', market.text(RAWC/f'overview_{t}.html'))
        out.append((nm, t, s['ev'], s['rev'], s['gp'], s['ebitda'], float(g[1].replace(',', ''))/100 if g else None, f'StockAnalysis statistics page, companies/TMDX/data/raw/stats_{t}.html'))
    return out

def exit_tab(m, ws):
    m.title('ExitCheck', 'Where the 2031 multiple comes from', 'Rule since 26 December 2026: 1.55 x e^(2.4 x growth + 1.5 x (gross margin - 20%) + 1.75 x operating margin), times sales. Growth is a third of that year and two thirds of the next. It was fitted on 1,864 past prices of 336 US companies outside drugs and explains about a third of the spread (screen/frontier/multiples.md, section 8). The result is then multiplied by the industry ratio to the power one third: how the 15 peers below sell today against the same formula. The bear takes 0.8 of it.')
    m.head(ws, 4, ['Peer (US device makers, sales above $200m)', 'EV / sales', 'EV / EBITDA', 'Sales growth', 'EBITDA margin', 'Growth, next 12 months', 'Gross margin', 'Operating margin', 'EV / sales over the formula']); PR = m.c['peers']; IP = {x[0]: [float(v) for v in x[1:6]] for x in list(csv.reader(open(P/'industry_peers.csv')))[1:]}
    for i, x in enumerate(PR):
        r = 5+i; m.put(ws, r, 1, x[0]); m.put(ws, r, 2, x[2]/x[3], 'x', '0000FF'); m.put(ws, r, 3, x[2]/x[5] if x[5] > 0 else 'loss', 'x', '0000FF'); m.put(ws, r, 4, x[6], 'p', '0000FF'); m.put(ws, r, 5, x[5]/x[3], 'p', '0000FF')
        for j, v in enumerate(IP[x[0]][2:]): m.put(ws, r, 6+j, v, 'p', '0000FF')
        H = lambda v, lo, hi: f'MIN({hi},MAX({lo},{v}))'; m.put(ws, r, 9, f"=B{r}/MIN(12,1.55*EXP(2.4*({H(f'D{r}',-.2,.6)}+2*{H(f'F{r}',-.2,.6)})/3+1.5*({H(f'G{r}',.2,.7)}-0.2)+1.75*{H(f'H{r}',0,.3)}))", 'n2')
    z = 4+len(PR); a = z+2; m.put(ws, z+1, 1, 'Industry ratio: the middle of the last column', bold=True); m.put(ws, z+1, 9, f'=MEDIAN(I5:I{z})', 'n2', bold=True); m.checks.append(('ExitCheck: the industry ratio is the one from fair_multiple.py', f'=ABS(ExitCheck!I{z+1}-{RATIO[0]:.6f})<0.005'))
    for i, (lab, f) in enumerate((('Lower quarter', '(SMALL({r},{a})+SMALL({r},{b}))/2'), ('Middle', 'MEDIAN({r})'), ('Upper quarter', '(LARGE({r},{a})+LARGE({r},{b}))/2'), ('Three former fast growers, sales now -7% to +7%: Inspire, Tandem, Treace', None))):
        m.put(ws, a+i, 1, lab, bold=True)
        for j, c in enumerate('BC'):
            if f: m.put(ws, a+i, 2+j, '='+f.replace('{r}', f'{c}5:{c}{z}').replace('{a}', '42'[j]).replace('{b}', '43'[j]), 'x', bold=True)
    ix = [5+[p[0] for p in PR].index(n) for n in ('Inspire Medical', 'Tandem Diabetes', 'Treace Medical')]; m.put(ws, a+3, 2, f"=AVERAGE({','.join('B%d' % i for i in ix)})", 'x', bold=True)
    m.put(ws, a+1, 6, COMPS)
    r = a+5; R = lambda n, k, y=5: m.ref(n, k, 'fy', y); V = m.val
    def own(n, y0):
        w = sc(m, n, 'wacc'); cf = '+'.join(f"{R(n,'ufcf',y)}/(1+{w})^{y-y0-.5}" for y in range(y0+1, 11)); return (f'({cf}+' if cf else '(')+f"({V(n,'fade0')}+{V(n,'tv')})/(1+{w})^{10-y0})"
    aft = lambda n, y: f"{R(n,'ebitda',y)}/{R(n,'rev',y)}"; pi = lambda x: 5+[p[0] for p in PR].index(x)
    PEERS = {5: {'Bear': lambda y: f'B{a+3}', 'Base': lambda y: f"AVERAGE(C{a+1}*{aft('Base',y)},B{a+1})", 'Bull': lambda y: f"AVERAGE(C{a+2}*{aft('Bull',y)},B{a+2})"},
        10: {'Bear': lambda y: f'B{a+3}', 'Base': lambda y: f"MEDIAN(C{pi('Merit Medical')},C{pi('Haemonetics')})*{aft('Base',y)}", 'Bull': lambda y: f"C{a+1}*{aft('Bull',y)}"}}
    for y, lab in ((5, 'Year 5 (FY31)'), (10, 'Year 10 (FY36)')):
        m.head(ws, r, [lab, *CASES, 'How']); q = r; nx = min(y+1, 10); F = lambda v, lo, hi: f'MIN({hi},MAX({lo},{v}))'
        rows = [('Sales growth that year', lambda n, c: f"{R(n,'rev',y)}/{R(n,'rev',y-1)}-1", 'p', 'Model'), ('Sales growth the year after', lambda n, c: f"{R(n,'rev',nx)}/{R(n,'rev',nx-1)}-1", 'p', 'Model' if y < 10 else 'No year eleven in the forecast, so the same year again'),
            ('Gross margin, full cost', lambda n, c: f"{R(n,'gp',y)}/{R(n,'rev',y)}", 'p', 'As the company reports it: planes, pilots, surgeons and their depreciation are in the cost'), ('Operating margin after stock pay', lambda n, c: f"{R(n,'ebit',y)}/{R(n,'rev',y)}", 'p', 'Model'),
            ('Middle of past companies like it, times sales', lambda n, c: f"MIN(12,1.55*EXP(2.4*({F(f'{c}{q+1}',-.2,.6)}+2*{F(f'{c}{q+2}',-.2,.6)})/3+1.5*({F(f'{c}{q+3}',.2,.7)}-0.2)+1.75*{F(f'{c}{q+4}',0,.3)}))", 'n2', 'shared/scripts/fair_multiple.py'), ('Industry ratio to the power one third', lambda n, c: f'$I${z+1}^(1/3)', 'n3', 'Only part of a gap to the formula lasts five years. The evidence is thin: seven industry groups'), ('Share of it used', lambda n, c: '0.8' if n == 'Bear' else '1', 'm', 'Bear 0.8, because the company earns money today'),
            ('The rule', lambda n, c: f'{c}{q+5}*{c}{q+6}*{c}{q+7}', 'n2', ''), ('Used', lambda n, c: sc(m, n, f'exit_s{y}'), 'n2', 'Input, two decimals'), ('Same, times EBITDA after stock pay', lambda n, c: f"{V(n,'e%d' % y)}/{R(n,'ebitda',y)}", 'x', ''),
            ('Test: my own peers, times sales', lambda n, c: PEERS[y][n](y), 'n2', ('Base: average of the middle EV / EBITDA of those with profits, times the margin, and the middle EV / sales of all. Bull: same with the upper quarter. Bear: the three former fast growers' if y == 5 else 'Base: the middle of two slow growers with profits (Merit, Haemonetics). Bull: the middle of all with profits. Bear: as 2031')),
            ('For information: what the case\'s own later cash flows are worth, times sales', lambda n, c: f"{own(n,y)}/{R(n,'rev',y)}", 'n2', 'Not used any more. Until 26 December 2026 half of the multiple came from this line')]
        for i, (lb, f, fmt, w) in enumerate(rows): m.put(ws, q+1+i, 1, lb, bold=lb in ('Used', 'The rule')); [m.put(ws, q+1+i, 2+j, '='+f(n, L(2+j)), fmt, bold=lb == 'Used') for j, n in enumerate(CASES)]; m.put(ws, q+1+i, 5, w)
        m.checks.append((f'ExitCheck: the {2026+y} multiple used is the rule in every case', '=AND('+','.join(f'ABS(ExitCheck!{c}{q+8}-ExitCheck!{c}{q+9})<0.011' for c in 'BCD')+')'))
        if y == 5: m.X.update({f'own5_{n.lower()}': f'ExitCheck!${c}${q+12}' for n, c in zip(CASES, 'BCD')}); m.X.update({f'peer5_{n.lower()}': f'ExitCheck!${c}${q+11}' for n, c in zip(CASES, 'BCD')}); m.X.update(ratio=f'ExitCheck!$I${z+1}', ratio_x=f'ExitCheck!$B${q+6}'); m.X.update({f'eb5_{n.lower()}': f'ExitCheck!${c}${q+10}' for n, c in zip(CASES, 'BCD')})
        r = q+len(rows)+2
    m.sec(ws, r, 'Shares: diluted count at the end of 2031 over today', 8); [m.put(ws, r+1, 2+j, f"={R(n,'sh')}/{m.named['sh_fd']}", 'n2', bold=True) for j, n in enumerate(CASES)]; m.put(ws, r+1, 1, 'Growth in the share count, times'); m.put(ws, r+1, 5, 'Own record: 27.77m on 31 October 2021 to 34.73m on 2 November 2026, 1.25 times (10-Q cover pages). Past companies: 1.3 in the middle, 1.2 for the best fifth')
    m.X.update({f'shx_{n.lower()}': f'ExitCheck!${c}${r+1}' for n, c in zip(CASES, 'BCD')}); m.checks.append(('ExitCheck: the share count grows at least 1.195 times in five years in every case', f'=MIN(ExitCheck!B{r+1}:D{r+1})>=1.195')); widths(ws, 62, 13)

DEALS = [('OrganOx (warm liver machine)', 'Terumo', '2025', 'US$1,500m', 21.2, 'https://www.ox.ac.uk/news/2025-10-31-terumo-completes-acquisition-university-oxford-spinout-organox-record-15bn'), ('Paragonix (cold boxes), up front', 'Getinge', '2024', 'US$253m', 5.9, 'Getinge release, 2024, in companies/XVIVO'), ('Paragonix, with all later payments', 'Getinge', '2024', 'US$477m', 11.1, 'Same'), ('Lifeline Scientific (kidney pump)', 'Shanghai Genext', '2016', 'US$87.8m', 2.2, 'https://www.marketscreener.com, in companies/XVIVO')]
def deals(m, ws):
    m.title('Deals', 'Could TransMedics be bought?', 'Nine makers of organ machines were found for the XVIVO work. Five were sold in ten years, four were not.'); m.head(ws, 4, ['Deal', 'Buyer', 'Year', 'Price', 'Price / prior-year sales', 'Per TMDX share today at that multiple', 'Source'])
    for i, x in enumerate(DEALS):
        r = 5+i; [m.put(ws, r, 1+j, v, 'x' if j == 4 else None, '0000FF' if j == 4 else None) for j, v in enumerate(x[:5])]; m.put(ws, r, 7, x[5]); m.put(ws, r, 6, f"=(E{r}*{m.ref('Base','ttm','aq',m.ppy-1)}+{m.val('Base','cash0')}+{m.val('Base','debt0')}-460)/{m.named['sh_fd']}", 'px')
    m.put(ws, 10, 1, 'Share sold in ten years (5 of 9)'); m.put(ws, 10, 2, '=5/9', 'p'); m.put(ws, 11, 1, 'Same pace over five years', bold=True); m.put(ws, 11, 2, '=1-(1-B10)^0.5', 'p', bold=True); m.X['sale_rec'] = 'Deals!$B$11'
    m.put(ws, 12, 1, 'What I use'); m.put(ws, 12, 2, '='+sc(m, 'Base', 'w_cust'), 'p'); m.put(ws, 12, 3, 'Below the record, and below the 23% of similar US companies that were taken over within five years (OddsRule). Four of the five were small or private. TransMedics is eight times larger than the biggest of them by sales. The two natural buyers, Terumo and Getinge, own its rivals and would face a competition review. The founder holds 4.3%')
    m.head(ws, 14, ['', *CASES]); P3 = lambda n: f"{m.G['price']}*{m.ref(n,'px_index','fy',3)}"
    for i, (lab, f, fmt) in enumerate((('Share price in the case, end of 2029', P3, 'px'), ('Premium', lambda n: sc(m, n, 'prem'), 'p'), ('Price paid, worth today', lambda n: m.val(n, 'cust'), 'px'), ('Not used: enterprise value / sales that year', lambda n: f"({P3(n)}*(1+{sc(m,n,'prem')})*{m.ref(n,'sh','fy',3)}-{m.ref(n,'cash','fy',3)}+{m.ref(n,'debt','fy',3)})/{m.ref(n,'rev','fy',3)}", 'x'))): m.put(ws, 15+i, 1, lab); [m.put(ws, 15+i, 2+j, '='+f(n), fmt) for j, n in enumerate(CASES)]
    widths(ws, 52, 18, ('G', 70))

def growth(m, ws):
    m.title('GrowthTest', 'Does it grow at least 15% a year for five years in the bull case?', 'The list asks for 15% a year. Start: 2026 sales, three quarters reported.'); m.head(ws, 4, ['', *CASES, 'Test'])
    for i, (lab, f, fmt) in enumerate((('Sales FY26', lambda n, c: m.ref(n, 'rev', 'fy', 0), 'm0'), ('Sales FY31', lambda n, c: m.ref(n, 'rev', 'fy', 5), 'm0'), ('Yearly growth, five years', lambda n, c: f'({c}6/{c}5)^(1/5)-1', 'p'), ('Sales FY36', lambda n, c: m.ref(n, 'rev', 'fy', 10), 'm0'), ('Yearly growth, ten years', lambda n, c: f'({c}8/{c}5)^(1/10)-1', 'p'), ('US cases FY28', lambda n, c: m.ref(n, 'us_c', 'fy', 2), 'n0'))): m.put(ws, 5+i, 1, lab, bold='Yearly' in lab); [m.put(ws, 5+i, 2+j, '='+f(n, L(2+j)), fmt, bold='Yearly' in lab) for j, n in enumerate(CASES)]
    m.put(ws, 7, 5, '=IF(D7>=0.15,"Passes in the bull case","Fails in the bull case")', bold=True); m.put(ws, 10, 5, 'Company target: 10,000 in 2028'); m.X.update(g5_bear='GrowthTest!$B$7', g5_base='GrowthTest!$C$7', g5_bull='GrowthTest!$D$7'); widths(ws, 40, 14, ('E', 34))

def odds_rule(m, ws):
    m.title('OddsRule', 'Case odds: one count, each company sorted by its own growth and margin together', 'Similar US companies: sales of $500m to $1.2bn after 20% to 60% growth a year for three years, gross margin of 40% or more. Third rule, written on 26 December 2026 before the count, but after two values and a second reader\'s count were known (data/spot_check.md, part 9.1). Data from row 44.')
    D = [r for r in csv.DictReader(l for l in open(P/'odds_rule.csv') if not l.startswith('#'))]; m.head(ws, 43, ['Company', 'Start', 'Sales at start, $m', 'What happened', 'Growth a year, bought sales taken off', 'Growth in the next year', 'Gross margin at start', 'Operating margin in the last year', 'Sales at the end over sales at the start, times what the sale formula pays'])
    f = lambda g, o: f"(1+{g})^5*EXP(2.4*{g}+1.75*MIN(0.3,MAX(0,{o})))"
    for i, d in enumerate(D):
        r = 44+i; m.put(ws, r, 1, d['company']); m.put(ws, r, 2, int(d['start_year']), 'i', '0000FF'); m.put(ws, r, 3, float(d['sales_start']), 'm', '0000FF'); m.put(ws, r, 4, d['what'])
        for j, (k, fm) in enumerate((('growth', 'p'), ('next_year', 'p'), ('gross_margin', 'p'), ('end_margin', 'p'))):
            if d[k]: m.put(ws, r, 5+j, float(d[k]), fm, '0000FF')
        if d['growth'] and d['gross_margin'] and (d['end_margin'] or d['what'] == 'bankrupt'): m.put(ws, r, 9, 0 if d['what'] == 'bankrupt' else '='+f(f'E{r}', f'H{r}'), 'n2')
    z = 43+len(D); rg = lambda c: f'${c}$44:${c}${z}'; R = lambda n, k, y: m.ref(n, k, 'fy', y)
    m.head(ws, 4, ['The same number for my cases', *CASES]); rows = [('Sales growth a year, 2026 to 2031', lambda n, c: f"({R(n,'rev',5)}/{R(n,'rev',0)})^(1/5)-1", 'p1'), ('Operating margin in 2031', lambda n, c: f"{R(n,'ebit',5)}/{R(n,'rev',5)}", 'p1'), ('Number', lambda n, c: f(f'{c}5', f'{c}6'), 'n2')]
    for i, (lab, g, fm) in enumerate(rows): m.put(ws, 5+i, 1, lab); [m.put(ws, 5+i, 2+j, '='+g(n, L(2+j)), fm) for j, n in enumerate(CASES)]
    m.put(ws, 8, 1, 'Cut below this case: used in the count'); m.put(ws, 8, 3, 1.943, 'n2', '0000FF'); m.put(ws, 8, 4, 3.956, 'n2', '0000FF'); m.put(ws, 9, 1, 'Halfway between my cases now'); m.put(ws, 9, 3, '=(B7+C7)/2', 'n2'); m.put(ws, 9, 4, '=(C7+D7)/2', 'n2'); m.put(ws, 9, 5, 'The count was made once, before the trial odds moved the cases by about 1%')
    m.head(ws, 11, ['Growth in the next year', *CASES, 'Starts', 'My chance for TransMedics in 2027'])
    for i, (l, a, b, w) in enumerate([('Under 10%', -9, .10, .15), ('10% to 18%', .10, .18, .35), ('18% to 30%', .18, .30, .50)]):
        r = 12+i; m.put(ws, r, 1, l); m.put(ws, r, 6, w, 'p', '0000FF'); base = f'{rg("F")},">={a}",{rg("F")},"<{b}",{rg("G")},">=0.4",{rg("I")}'; m.put(ws, r, 5, f'=COUNTIFS({base},">=0")', 'i')
        for j, q in enumerate((f'{base},"<"&$C$8', f'{base},">="&$C$8,{rg("I")},"<"&$D$8', f'{base},">="&$D$8')): m.put(ws, r, 2+j, f'=COUNTIFS({q})/$E{r}', 'p')
    m.put(ws, 15, 1, 'With my chances', bold=True); [m.put(ws, 15, 2+j, f'=SUMPRODUCT({L(2+j)}12:{L(2+j)}14,$F$12:$F$14)', 'p1', bold=True) for j in range(3)]; m.put(ws, 15, 5, '=SUM(E12:E14)', 'i'); m.put(ws, 16, 1, 'My odds', bold=True); [m.put(ws, 16, 2+j, '='+sc(m, n, 'prob'), 'p', bold=True) for j, n in enumerate(CASES)]
    for i, w in enumerate(('still files', 'taken over', 'bankrupt', 'other or tag gap', 'sold before the next report')): m.put(ws, 26+i, 1, 'All companies: '+w); m.put(ws, 26+i, 2, f'=COUNTIF({rg("D")},"{w}")', 'i')
    m.checks.append(('OddsRule: my odds are the written rule, within one point', '=AND('+','.join(f'ABS(OddsRule!{c}15-OddsRule!{c}16)<0.01' for c in 'BCD')+')'))
    m.X.update({f'or_{n}': f'OddsRule!${c}$15' for n, c in zip(('be', 'ba', 'bu'), 'BCD')}); m.X['or_n'] = 'OddsRule!$E$15'
    notes(m, ws, 32, ['Bankrupt companies count as bear. Companies taken over count up to the last report before the sale. What their holders were paid is not in the data.', 'Cash paid for other companies over the five years, divided by 3 times sales, is taken off the last sales. At 2 times the odds would be 32 / 38 / 30, at 4 times 31 / 36 / 33. Deals paid in shares are not caught.', 'Without 14 drug makers, which the sale formula was not made for, 31 / 38 / 31. With a starting margin of 5% to 20% and no drug makers 37 / 31 / 33, on 48 starts.', 'The group that grew 18% to 30% in its next year has 43 starts and decides most of the bull odds. Start years overlap, so the counts are not independent.', 'Earlier rules: 35 / 40 / 25 (25 December, before any value) and 42 / 34 / 24 (25 December, the average of a count by sales and a count by profit; dropped because it made a fast grower with thin profit half a bull and half a bear). '+FRAMES]); widths(ws, 58, 16)

def base_rates(m, ws):
    m.title('BaseRates', 'Older table: how fast did companies like this grow over five and ten years?', 'Used for the first draft\'s odds and still for the ten-year comparison. The odds now come from OddsRule. US companies with sales of $500m to $1.2bn that had grown 20% to 60% a year for three years, and what came next. TransMedics: about $770m, 47% a year since 2023. Data from row 38.')
    D = [r for r in csv.DictReader(l for l in open(P/'base_rates.csv') if not l.startswith('#'))]; m.head(ws, 37, ['Company', 'Years', 'Start', 'Sales at start, $m', 'Sales at end, $m', 'Growth a year'])
    for i, d in enumerate(D):
        r = 38+i; m.put(ws, r, 1, d['company']); m.put(ws, r, 2, int(d['years']), 'i', '0000FF'); m.put(ws, r, 3, int(d['start_year']), 'i', '0000FF'); m.put(ws, r, 4, float(d['sales_start']), 'm', '0000FF')
        if d['growth']: m.put(ws, r, 5, float(d['sales_end']), 'm', '0000FF'); m.put(ws, r, 6, float(d['growth']), 'p', '0000FF')
    z = 37+len(D); B, G = f'$B$38:$B${z}', f'$F$38:$F${z}'; g = lambda n, y: f"({m.ref(n,'rev','fy',y)}/{m.ref(n,'rev','fy',0)})^(1/{y})-1"
    m.put(ws, 33, 1, 'Growth that came from buying companies, taken off (points a year, my guess)'); m.put(ws, 33, 2, .02, 'p', '0000FF')
    for r0, y in ((4, 5), (18, 10)):
        import statistics as st; m.head(ws, r0, [f'Next {y} years', *CASES, 'All']); a = r0+2
        cnt = lambda j, z: [f'COUNTIFS({B},{y},{G},"<"&(C{a}+{z}))', f'COUNTIFS({B},{y},{G},">="&(C{a}+{z}),{G},"<"&(D{a}+{z}))', f'COUNTIFS({B},{y},{G},">="&(D{a}+{z}))'][j]
        for i, (lab, f, fmt) in enumerate((('Growth a year in my cases', lambda n, j: g(n, y), 'p'), ('Cut below this case (halfway to the one before)', lambda n, j: None if j == 0 else f'({L(1+j)}{r0+1}+{L(2+j)}{r0+1})/2', 'p'), ('Companies in this band', lambda n, j: cnt(j, 0), 'i'), ('Share of those still filing', lambda n, j: f'{L(2+j)}{r0+3}/$E${r0+3}', 'p'),
                ('Companies in this band, bought growth taken off', lambda n, j: cnt(j, '$B$33'), 'i'), ('Share, bought growth taken off', lambda n, j: f'{L(2+j)}{r0+5}/$E${r0+5}', 'p'), ('My odds', lambda n, j: sc(m, n, 'prob'), 'p'))):
            r = r0+1+i; m.put(ws, r, 1, lab, bold='Share' in lab)
            for j, n in enumerate(CASES):
                v = f(n, j)
                if v: m.put(ws, r, 2+j, '='+v, fmt, bold='Share' in lab)
        for k in (3, 5): m.put(ws, r0+k, 5, f'=SUM(B{r0+k}:D{r0+k})', 'i')
        m.put(ws, r0+8, 1, 'Companies at the start'); m.put(ws, r0+8, 5, f'=COUNTIF({B},{y})', 'i'); m.put(ws, r0+9, 1, 'Middle company, growth a year')
        m.put(ws, r0+9, 5, st.median(float(d['growth']) for d in D if d['growth'] and int(d['years']) == y), 'p', '0000FF')
    m.X.update(cut_lo='BaseRates!$C$6', cut_hi='BaseRates!$D$6', br_lo='BaseRates!$B$8', br_mid='BaseRates!$C$8', br_hi='BaseRates!$D$8', br10_hi='BaseRates!$D$24', adj_lo='BaseRates!$B$10', adj_hi='BaseRates!$D$10')
    notes(m, ws, 30, ['The first draft took 2 points a year off as a guess for bought growth and set 35 / 40 / 25. The raw five-year count was near 29 / 41 / 30 with a judgment on the bull. OddsRule replaces both.', 'About 30% of the companies stopped filing within five years. They were bought or failed. The table cannot say which, so they are left out.', 'Source: '+FRAMES+'. All industries. Start years overlap, so the counts are not independent.']); widths(ws, 58, 16)

def big_idea(m, ws):
    m.title('BigIdea', 'Is there a much bigger company here? The test, and the answer', 'Rule set before the first run: a big idea goes into the buying range only if, once it succeeds, it is worth at least 1.5 times the bull case today.')
    m.head(ws, 4, ['2036: every donated organ travels on a machine', 'Organs a year', 'Share on TransMedics', '$000 per organ', 'Sales, $m', 'Why'])
    D = [('US livers, hearts and lungs', 26000, .60, 130, '19,833 in 2025, up about 2.5% a year. Bull already has a similar share if both trials win'), ('US kidneys', 36000, .45, 42, '30,000 used or thrown away today'), ('Livers, hearts and lungs in wider Europe', 19000, .40, 105, '14,664 in 2024 (living liver donors left out)')]
    for i, (a, b, c, d, w) in enumerate(D): r = 5+i; m.put(ws, r, 1, a); m.put(ws, r, 2, b, 'n0', '0000FF'); m.put(ws, r, 3, c, 'p', '0000FF'); m.put(ws, r, 4, d, 'n0', '0000FF'); m.put(ws, r, 5, f'=B{r}*C{r}*D{r}/1000', 'm0'); m.put(ws, r, 6, w)
    Z = [('Sales', '=SUM(E5:E7)', 'm0', ''), ('Operating margin', .30, 'p', 'The company\'s own long-term target'), ('Times operating profit after tax of 25%', 24, 'x', 'A still growing leader; Edwards trades near this'), ('Cash less debt', '='+m.ref('Bull', 'cash', 'fy', 10)+'-'+m.ref('Bull', 'debt', 'fy', 10), 'm0', 'As in the bull case'), ('Shares, m', '='+m.ref('Bull', 'sh', 'fy', 10), 'm', 'As in the bull case'), ('Share price in 2036', '=(E8*E9*(1-0.25)*E10+E11)/E12', 'px', ''), ('Worth today', f"=E13/(1+{sc(m,'Bull','wacc')})^{m.val('Bull','y10')}", 'px', 'Discounted at the same rate'), ('Bull case today', '='+m.val('Bull', 'val'), 'px', ''), ('Big idea against bull', '=E14/E15', 'x', ''), ('Growth needed for ten years', f"=(E8/{m.ref('Bull','rev','fy',0)})^(1/10)-1", 'p', '')]
    for i, (a, v, f, w) in enumerate(Z): r = 8+i; m.put(ws, r, 1, a, bold=i in (0, 6, 8)); m.put(ws, r, 5, v, f, None if isinstance(v, str) else '0000FF', bold=i in (0, 6, 8)); m.put(ws, r, 6, w)
    m.put(ws, 19, 1, '=IF(E16>=1.5,"Clearly more than the bull case: include it","Not clearly more than the bull case: leave it out")', bold=True); m.X.update(idea_px='BigIdea!$E$13', idea_pv='BigIdea!$E$14', idea_x='BigIdea!$E$16', idea_rev='BigIdea!$E$8')
    m.checks.append(('BigIdea: below 1.5 times the bull case, so it is left out of the range', '=BigIdea!E16<1.5'))
    notes(m, ws, 21, ['Everything sold to every organ at a 100% share would be about $5.7bn a year today: $2.4bn for US hearts, livers and lungs, $1.8bn for US kidneys and $1.5bn for Europe. Ten times today\'s value needs about $7.6bn of sales.', 'To be ten times bigger the company would need far more donors, much higher prices, or a new use for the machine. I found no evidence for any of the three. Pig organs are made to order and close to the patient, and are not in these numbers.']); widths(ws, 52, 15, ('F', 70))

def whatif(m, ws):
    f = P/'reruns.json'; T = json.loads(f.read_text())['rows'] if f.exists() else []
    m.title('WhatIf', 'One change at a time: value, buying range and signal', 'Every formula of the model rerun with one change (companies/TMDX/sensitivity.py). Static results: rerun after any change to inputs. The first row must match the live model.')
    m.head(ws, 4, ['Change', *CASES, 'Weighted', 'Start buying from', 'to', 'Signal'])
    for i, x in enumerate(T):
        r = 5+i; m.put(ws, r, 1, x['label']); [m.put(ws, r, 2+j, v, 'px', '0000FF') for j, v in enumerate([*x['cases'], x['weighted'], *x['start']])]; m.put(ws, r, 8, x['signal'])
        for a, c in (('be', 'B'), ('ba', 'C'), ('bu', 'D'), ('w', 'E'), ('lo', 'F'), ('hi', 'G')): m.X[f"w_{x['key']}_{a}"] = f'WhatIf!${c}${r}'
    if T: m.checks.append(('WhatIf: the typed rerun matches the live model', f"=ABS(WhatIf!$E$5-Valuation!E{m.V['val']})<0.2"))
    widths(ws, 84, 13)

# ------------------------------------------------------------------ share price path and the notes: rules, not choices
PXR = {'Bear': (0.52, 0.62), 'Base': (1.46, 2.05), 'Bull': (2.92, 4.68)}  # each case's own 2031 and 2036 share price over today's price; set by iteration
def path(n):
    a, b = PXR[n]; line = [a/1.1**(5-i) for i in range(1, 6)]                  # the case's own 2031 price brought back at 10% a year
    return [1.0]+[round(x, 3) for x in (line[0]**.5, *line[1:])]+[round(a*(b/a)**(i/5), 3) for i in range(1, 6)]
XS = {'Bear': 0.87, 'Base': 0.7, 'Bull': 0.64}      # shares sold in each of 2029, 2030 and 2031, millions
def note_price(n, price):
    """principal divided by net new shares when the notes convert in mid-2028"""
    p = price*PXR[n][0]/1.1**3.58                                               # the case's own line on 1 June 2028
    if p <= 94: return None                                                    # holders ask for cash
    return round(p if p <= 141.88 else 460/(4.893805-4.893805*(141.88-94)/p), 2)

def config():
    H, src = history(); q = H['Q']['2026-09-30']; date, price = market.close('TMDX'); est = {int(r['year']): r for r in csv.DictReader(l for l in open(RAWC/'fmp_estimates.csv') if not l.startswith('#'))}
    T4 = [H['Q'][x] for x in sorted(H['Q'])[-4:]]; tt = lambda f: sum(f(o) for o in T4); B = lambda be, ba, bu: {'Bear': be, 'Base': ba, 'Bull': bu}; ser = []
    def s(k, lab, u, f, v, why, source=JUDG, *seed): ser.append((k, lab, u, f, v, why, source, *seed))
    g = lambda a, r, n: [round(a*(1+r)**i, 4) for i in range(n)]
    # ---- organs
    s('don', 'Deceased donors in the US (FY26 column: fourth quarter only)', '#', 'n0', B([3900, 15500, 15150]+[14850]*8, [3950, 15750, 15750]+[round(15750*1.01**i) for i in range(1, 9)], [4000, 16050]+[round(16050*1.02**i) for i in range(1, 10)]),
      ['Distrust and changes at up to 35 regional agencies pull donors down three more years, by about 2% a year, then no recovery', '16,550 in 2025, down 2.5%; down about 6% in Q3 2026, so 2026 runs near 15,800. Flat in 2027 and 2028, then up 1% a year. Donors rose in 33 of 38 years before 2025, and new federal rules push weak agencies out. But the young donors lost (overdoses, brain death) do not come back', 'Trust returns and the agency reform works: up 1% to 2% a year. Growth was faster than this before 2025'], UNOS+'; '+LEVAN+'; '+C3, 16550)
    s('lv_y', 'Livers used per donor', '#', 'n3', B([.745, .745, .745, .748, .75, .752, .755, .757, .76, .76, .76], [.75, .76, .77, .778, .785, .792, .798, .804, .81, .815, .82], [.752, .768, .783, .797, .81, .82, .83, .84, .85, .857, .862]),
      ['Older donors and donors after circulatory death give fewer good livers', '0.70 in 2025, from about 0.64 in 2024: machines let surgeons use livers they refused before. Heart, liver and lung transplants still grew mid single digits in Q3 2026 with fewer donors. The easy gains come first, so it slows', 'Machines rescue most of what is left'], UNOS+'; '+STRATA, 11635/16550)
    s('lv_s', 'Share of US livers on TransMedics', '%', 'p', B([.45]+[.46]*10, [.455, .495, .53, .555, .57, .58, .585, .59, .59, .59, .59], [.458, .51, .56, .60, .635, .66, .68, .69, .70, .70, .70]),
      ['OrganOx now offers flights and staff through partners at a lower price, and a cheap cold pump arrives. Share stops at 46%', '17%, 26% and 36% in 2023 to 2025, mid to high 40%s now. Management sees 60% to 70%. Gains shrink from about 8 points a year to 5, 3 and 1. OrganOx also grows 30% to 40% a year, so the two soon meet: see OrganCeiling', 'The top of management\'s 60% to 70%. Big centres already use OCS on 90% to 95% of livers'], PIP+'; '+C425+'; '+TERUMO, .361)
    s('ht_y', 'Hearts used per donor', '#', 'n3', B([.285]*11, [.285, .287, .288, .289, .29, .291, .292, .293, .294, .295, .296], [.285, .288, .291, .294, .297, .30, .302, .304, .306, .308, .31]), '4,646 hearts in 2025 from 16,550 donors is 0.281. Hearts after circulatory death add a little', C1, 4646/16550)
    s('ht_s', 'Share of US hearts, today\'s approved uses', '%', 'p', B([.20, .19, .18, .17, .16, .15, .14, .135, .13, .125, .12], [.205, .205, .21, .215, .22, .22, .22, .22, .22, .22, .22], [.207, .215, .225, .235, .245, .255, .26, .265, .27, .275, .28]),
      ['XVIVO enters in 2028 and pumping in the donor grows', '18% in 2025. Heart sales grew 21% in Q3 2026. The approved uses are distant and circulatory-death hearts. XVIVO and Paragonix hold back further gains', 'New version keeps hearts longer and wins distant donors'], C425, 854/4646)
    s('ht_t', 'Heart trial cases on OCS (ENHANCE B)', '#', 'n0', B([0, 100, 180, 60]+[0]*7, [0, 150, 200, 50]+[0]*7, [0, 200, 200]+[0]*8), 'About 400 OCS patients over 12 to 18 months from Q1 2027. The company books these as sales. Its last trial dates slipped, so base starts slowly', C3+'; '+STI)
    s('ht_u', 'Extra share of hearts if the trial wins', '%', 'p', B([0]*4+[0, .02, .04, .05, .06, .07, .08], [0]*4+[.03, .065, .095, .12, .135, .15, .16], [0]*3+[.02, .06, .11, .16, .20, .235, .26, .28]),
      ['Doctors stay with cheaper boxes', 'The new use covers 2,131 hearts, 46% of the total. Data in 2028, approval about 2030. I give OCS a third of them by 2036. The price is about four times a cold box, and OCS Lung shows that approval alone does not bring use', 'OCS takes 60% of the new use'], C1+'; '+GLOBE)
    s('lg_y', 'Lung transplants per donor', '#', 'n3', B([.205]*11, [.205, .205, .205, .206, .207, .208, .21, .212, .214, .216, .218], [.205, .206, .208, .21, .212, .214, .216, .218, .22, .222, .225]), 'About 3,490 in 2025: the company total of 19,833 less livers and hearts. Down about 9% to mid November 2026 (XVIVO call)', C425, 3490/16550)
    s('lg_s', 'Share of US lungs, today\'s approved uses', '%', 'p', B([.015, .014, .013, .012, .011]+[.01]*6, [.016, .016, .016, .016, .017, .018, .019, .02, .02, .02, .02], [.017, .017, .02, .022, .025, .03, .033, .036, .04, .04, .04]), '88 cases in 2025, about 2%, and sales have halved since', C425, 88/3490)
    s('lg_t', 'Lung trial cases on OCS (DENOVO)', '#', 'n0', B([0, 50, 120, 60]+[0]*7, [0, 80, 150, 70]+[0]*7, [0, 110, 160, 30]+[0]*7), 'About 300 OCS patients from Q1 2027', C3)
    s('lg_u', 'Extra share of lungs if the trial wins', '%', 'p', B([0]*5+[.02, .04, .06, .07, .08, .08], [0]*4+[.01, .05, .10, .15, .19, .22, .25], [0]*4+[.04, .10, .17, .24, .31, .38, .45]),
      ['Little use, as after 2018', 'Data about 2029, approval about 2030. A win would make OCS the only warm lung machine that beat ice in a large trial. A quarter of lungs by 2036', 'Nearly half of lungs'], C3)
    s('kd_n', 'Kidney cases if approved', '#', 'n0', B([0]*6+[300, 1000, 1800, 2500, 3000], [0]*5+[400, 1700, 3300, 4900, 6300, 7500], [0]*4+[500, 2200, 4700, 7500, 10000, 12200, 14000]),
      ['Late and small', 'About 21,000 kidneys used and 9,000 thrown away a year. First patients H2 2027, then a randomised trial, so sales from 2031. The company speaks of 5,000 to 8,000 added transplants a year. 7,500 in 2036 is a quarter of the pool', 'Sales from 2030, 14,000 in 2036: just under half of the pool'], PIP+'; '+STI)
    # ---- prices, $000
    s('p_pr', 'Product revenue per US case', '$000', 'n2', B([69.2]*3+[67.8]*8, [69.2]*3+[67.8]*8, [69.2]+g(69.9, .01, 10)),
      ['As base. A deeper cut has no source yet: no price has moved in three years. WhatIf shows 10% less', '68.5, 69.2 and 69.2 in 2023 to 2025: no price growth, so none assumed. 2% off from 2029 for the Medicare check of agency charges', '1% a year'], C425+'; '+K10, 69.2)
    s('p_fl', 'Flight revenue per US case', '$000', 'n2', B([26.0, 26.0]+[25.7]*9, [26.3, 26.0, 25.7]+g(25.96, .01, 8), [26.5, 26.5, 26.7]+g(27.1, .015, 8)),
      ['The fuel charge fades and nothing grows. The bundle stays: one claim is in discovery and there is no ruling. WhatIf shows it ending', '4.8, 20.2, 21.7 a case in 2023 to 2025, and 26.6 in Q3 2026 with fuel charges and a new logistics contract. Own planes now fly 86% of trips, so that gain is nearly spent. Strata saw trips 10% shorter. The fuel charge fades by 2028 (my guess: 4%), then 1% a year', 'The fuel charge fades, then 1.5% a year'], C3+'; '+STRATA, fv('case_logistics_2025'))
    s('p_su', 'Surgeons and other transplant service per US case', '$000', 'n2', B([24.2]*11, [24.4, 24.7]+g(24.95, .01, 9), [24.5, 25.0]+g(25.4, .015, 9)), ['No growth. The bundle stays', '21.0, 23.5, 22.8 a case in 2023 to 2025, 24.7 in Q3 2026. 1% a year, under wage growth', 'A little faster'], C3, fv('case_clinical_2025'))
    s('kd_p', 'Revenue per kidney, all in', '$000', 'n1', B([32]*11, [38]*6+g(38, .01, 5), [42]*5+g(42, .01, 6)), 'Not disclosed. Management says kidney will be priced lower and two kidneys come near one other organ. Half of 69 is 35, plus some service', JEF)
    s('eu_n', 'Cases outside the US', '#', 'n0', B([95, 370, 460, 520, 560, 590, 610, 620, 630, 640, 650], [100, 440, 680, 950, 1230, 1500, 1750, 1980, 2180, 2350, 2500], [100, 520, 950, 1500, 2150, 2800, 3400, 3950, 4400, 4750, 5000]),
      ['OrganOx and XVIVO hold Europe with cheaper tools', 'The service opens in Italy, the Netherlands and Belgium in H1 2027 (2,549 donors, 15% of the US number). Management expects real sales from H2 2027. Wider Europe did 14,664 heart, lung and deceased-donor liver transplants in 2024, so 2,500 is 17%', 'A third of wider Europe by 2036'], C3+'; '+PIP)
    s('eu_p', 'Revenue per case outside the US', '$000', 'n1', B([70]*11, [70, 73, 74, 75, 75, 75, 75, 75, 76, 76, 76], [70, 75, 76, 77, 78, 79, 80, 80, 81, 82, 82]), 'Cases abroad are not disclosed. About $70,000 a case would mean about 95 cases a quarter now. The finance chief says product earns less and service more than in the US', PIP)
    s('oth', 'Charter flights by PAD and other service', '$m', 'm', B([5, 14, 12]+[10]*8, [5.5, 18, 16]+[15]*8, [6]+[20]*10), 'PAD made 9.4 in Q3 2026 and about 14 is expected for the half year, so about 4.6 in Q4, plus about 1 of other service. The company wants to move PAD from charter to organs', C3)
    # ---- costs
    s('cp_us', 'Cash cost of US product', '%', 'p', B([.197]*11, [.197]*11, [.195, .193, .19, .188, .186, .184, .182, .18, .178, .176, .175]), ['As base', 'Product margin 79.2% in Q3 2026 and 77% to 80% over two years. Less depreciation and stock pay, cash cost is about 19.7%', 'Scale'], 'MarginMix tab')
    s('cp_fl', 'Cash cost of flights', '%', 'p', B([.69, .70, .71, .72, .73]+[.74]*6, [.675, .672]+[.67]*9, [.67, .665, .655, .645, .64, .635, .63, .625, .62, .62, .62]), ['Planes fly with fewer cases', 'Not disclosed. Strata earns 20.8% on the same work. I use 21% after depreciation, which is 67% cash cost', 'Two shifts a day per plane'], 'MarginMix tab; '+STRATA)
    s('cp_su', 'Cash cost of surgeons and staff', '%', 'p', B([.51, .52, .53, .54, .55]+[.55]*6, [.50, .50, .50, .495, .495, .49, .49, .49, .49, .49, .49], [.49, .485, .48, .475, .47, .465, .46, .455, .45, .45, .45]), 'What is left of the 32.2% service margin after flights and PAD: about 50% cost', 'MarginMix tab')
    s('cp_kd', 'Cash cost of kidney', '%', 'p', B([.65]*11, [.62]*6+[.56, .52, .49, .47, .46], [.60]*5+[.54, .49, .46, .44, .42, .41]), 'Same kind of set at half the price, so a lower margin. Judgment', JUDG)
    s('cp_eu', 'Cash cost outside the US', '%', 'p', B([.50, .56, .55, .54, .53]+[.52]*6, [.45, .50, .47, .45, .43, .42, .41, .40, .40, .40, .40], [.45, .48, .44, .41, .39, .38, .37, .36, .36, .36, .36]), 'The finance chief says the economics are about the same as in the US once running. Four hubs in Italy open first', PIP)
    s('cp_ot', 'Cash cost of charter and other', '%', 'p', [.93]*11, 'PAD earned about 5% in its first quarter', 'MarginMix tab')
    s('rd', 'Research and development (cash)', '$m', 'm', B([27.5, 108, 98, 84, 74, 66, 60, 56, 54, 54, 54], [28, 112, 116, 114, 115, 118, 122, 127, 132, 137, 142], [28.5, 118, 132, 146, 160, 175, 191, 208, 225, 243, 260]),
      ['Kidney work is stopped in 2029', '29.2 in Q3 2026 with 1.1 of stock pay and an estimated 0.5 of depreciation. Management: spending should "stabilize" near this level. Two trials with about 1,050 patients and the kidney programme keep it there', 'Success brings more programmes'], C3+'; '+PIP)
    s('sg', 'Selling, general and administrative (cash)', '$m', 'm', B([47, 205, 212, 208, 200, 190, 197, 203, 207, 208, 208], [47.5, 208, 230, 252, 273, 296, 313, 331, 348, 366, 383], [48, 215, 256, 301, 354, 413, 466, 520, 575, 629, 682]),
      ['Cuts follow lower sales until 2031. After that the margin holds near 14%', '61.3 in Q3 2026 with 11.0 of stock pay and an estimated 3.6 of depreciation. Reported cost grew 41%, 10% and about 32% in 2024, 2025 and 2026. I add 10% in 2027 and 11% in 2028 with the new building and Europe, then 10% falling to 5%. Set so that the 2031 margin is 18%: what it earned in 2025, and between the middle (14% to 15%) and the upper quarter (21% to 22%) of similar companies', 'Grows with a larger company. Set so that the 2031 margin is 23%, between the middle and the upper quarter of similar companies'], Q10)
    s('leg', 'Lawsuit and one-off costs', '$m', 'm', B([1, 10, 65]+[0]*8, [1, 5, 15]+[0]*8, [1, 3, 5]+[0]*8), ['Settlement well above the usual size', 'Class action over purchases from February 2023 to January 2025, partly allowed on 21 July 2026. No reserve found. The middle US settlement was 17.3 in 2025. Insurance should pay part, but losses in this case were large', 'Insurance pays'], CORN+'; '+Q10+'R20.htm')
    s('sbc_pct', 'Stock compensation as % of revenue', '%', 'p', B([.062, .060, .058, .055, .052]+[.05]*6, [.062, .060, .057, .054, .051, .049, .047, .046, .045, .044, .043], [.061, .056, .052, .048, .045, .042, .040, .039, .038, .037, .036]), '6.2% in Q3 2026, 5.5% in nine months, 6.1% in 2025. 71.7 is still to be booked over 2.6 years. Falls slowly with size', Q10+'R18.htm')
    # ---- capital
    s('capex_core_d', 'Capex: planes, machines, plant', '$m', 'm', B([9, 60, 48, 34, 32]+[30]*6, [10, 79, 65, 48, 50, 52, 54, 56, 58, 60, 62], [10, 84, 85, 75, 80, 88, 95, 102, 108, 114, 120]),
      ['Rented building still needs fitting out (about 40)', '22 of spending without land in nine months of 2026. 22 planes at about 14 each over 15 years is 20 a year; the rest is machines and plants. 2027 and 2028 add 50 for fitting out the headquarters (a guess, not disclosed) and 4.4 of the building price that the accounts book against land', 'More planes and a kidney line'], Q10+'R20.htm; '+C425)
    s('dep_core_r', 'Depreciation rate: planes, machines, plant', '%', 'p', [.092]*11, '10.8 in Q3 2026 less 2.1 for the building and 0.1 for intangibles is 9.2% a year on 373 of net plant', Q10)
    s('capex_hq_d', 'Capex: headquarters', '$m', 'm', [0]*11, 'The purchase is a repayment of the lease that the accounts already show as debt', Q10+'R20.htm')
    s('dep_hq_r', 'Depreciation: headquarters', '$m a year', 'm', [2.07]+[8.3]*10, 'Straight line over 40 years, as in the accounts', Q10+'R20.htm')
    s('amort_d', 'Amortization of intangibles', '$m a year', 'm', [.1]+[.4]*6+[.3]+[0]*3, '2.8 from PAD and others', Q10)
    s('cash_yield', 'Interest earned on cash', '%', 'p', [.026, .026, .025]+[.025]*8, '3.2 in Q3 2026 on 491 is 2.6% a year', Q10)
    s('px_index', 'Share price path used when shares are issued (multiple of today)', 'x', 'n2', B(path('Bear'), path('Base'), path('Bull')), 'Rule: half way to the case\'s own line in 2027, on it from 2028. The line is the 2031 price brought back at 10% a year, then on to the 2036 price', JUDG)
    s('eq_raise', 'New shares sold, in dollars', '$m', 'm', {n: [round(XS[n]*price*path(n)[y], 1) if y in (3, 4, 5) else 0 for y in range(11)] for n in CASES}, ['Stock pay takes the count to about 1.13 times. New shares reach the 1.20 that the rule asks of a bear', 'No bill needs the money. But the count grew 1.25 times in five years (27.77m on 31 October 2021 to 34.73m on 2 November 2026), and stock pay and the notes give less. So it sells equal numbers in 2029, 2030 and 2031 at the case\'s own price, up to 1.25 times today\'s diluted count. The cash stays in', 'The same, up to 1.20 times, what the best fifth of past companies kept to'], 'SEC XBRL, 10-Q cover pages: https://data.sec.gov/api/xbrl/companyfacts/CIK0001756262.json; screen/frontier/multiples.md')
    for k, lab, v, why in [('ar', 'Receivables', [.158]*11, '15.8% at Q3 2026, 13.9% at end 2025'), ('inv', 'Inventory', [.080]*11, '8.0% at Q3 2026'), ('oca', 'Other current assets', [.036]*11, '3.6% at Q3 2026'), ('ap', 'Payables', [.014]*11, '1.4% at Q3 2026'), ('cl', 'Contract liabilities', [.002]*11, '0.2%'), ('ocl', 'Accrued and other current liabilities', [.118, .115]+[.112]*9, '11.9% at Q3 2026, 10.9% at end 2025')]:
        s(k+'_pct', lab+' as % of revenue', '%', 'p', v, why, Q10)
    # ---- debt
    s('draw_cv', 'Notes: cost written up to 460 (not cash)', '$m', 'm', [.73, 2.95, 1.33]+[0]*8, '0.73 a quarter. It raises interest and debt by the same amount', Q10+'R17.htm')
    s('repay_cv', 'Notes repaid in cash', '$m', 'm', B([0, 0, 460.004]+[0]*8, [0]*11, [0]*11), ['Shares below 94, so holders take cash on 1 June 2028', 'Notes turn into shares: the case is worth more than 94 a share by then', 'Notes turn into shares'], Q10+'R17.htm')
    s('conv_cv', 'Notes turned into shares', '$m', 'm', B([0]*11, [0, 0, 460.004]+[0]*8, [0, 0, 460.004]+[0]*8), ['Not converted', 'Share price above 94 in mid-2028 in this case, by the path below', 'Far above 94'], Q10+'R17.htm')
    s('rate_cv', 'Interest rate: notes, with cost written up', '%', 'p', [.0216]*11, '1.50% coupon plus 0.73 a quarter', Q10+'R17.htm')
    s('repay_ln', 'Bank loan repaid', '$m', 'm', [5, 49.818]+[0]*9, 'Monthly payments, all due by July 2027', Q10+'R17.htm'); s('rate_ln', 'Interest rate: bank loan', '%', 'p', [.055]*11, '5.3% plus fees', Q10+'R17.htm')
    s('draw_hq', 'Headquarters lease: interest added (not cash)', '$m', 'm', [3.87, 14.80]+[0]*9, '3.87 a quarter now; 18.67 left to add before the purchase', Q10+'R20.htm')
    s('repay_hq', 'Headquarters bought', '$m', 'm', B([0]*11, [0, 370.203]+[0]*9, [0, 370.203]+[0]*9), ['Not bought. It keeps cash for the notes and rents from January 2028', '374.6 by 31 December 2027. The accounts assume this. 4.4 of it sits in capex', 'Same'], Q10+'R20.htm')
    s('rate_hq', 'Interest rate: headquarters lease', '%', 'p', B([.0440, .0417, .0646, .0659, .0673, .0686, .0705, .0727, .0748, .0770, .0794], [.0440, .0417]+[0]*9, [.0440, .0417]+[0]*9), ['From 2028 this is the rent: 23.9, up 2% three times, then 3%', '4.4% in the accounts', 'Same'], Q10+'R20.htm')
    s('draw_nl', 'New loan', '$m', 'm', B([0, 0, 100]+[0]*8, [0, 150]+[0]*9, [0]*11), ['To pay the notes', '150 to buy the building. The notes turn into shares, so no second loan', 'Not needed'], JUDG)
    s('repay_nl', 'New loan repaid', '$m', 'm', B([0]*6+[50, 50, 0, 0, 0], [0]*3+[50, 50, 50]+[0]*5, [0]*11), 'From cash'); s('rate_nl', 'Interest rate: new loan', '%', 'p', B([.09]*11, [.07]*11, [.07]*11), 'Bank loan costs 5.3% now. A weak borrower pays more')
    c = lambda k, lab, u, f, v, why, so=JUDG: (k, lab, u, f, v, why, so); cp = {n: note_price(n, price) for n in CASES}
    if cp['Base'] is None or cp['Bull'] is None or cp['Bear'] is not None: print('WARNING: notes: the share price path does not fit the funding story', cp)
    scal = [c('prob', 'Probability', '%', 'p', [.32, .36, .32], 'One count of 145 starts by similar US companies, each sorted by its own growth and margin together, weighted by what 2027 is likely to bring: see OddsRule', FRAMES),
        c('p_ht', 'Chance that the heart trial wins and the FDA agrees', '%', 'p', [.20, .50, .72], 'Weighted 47%: 58% that the trial works times 82% that the FDA agrees', 'Trials tab; '+FDA), c('p_lg', 'Chance that the lung trial wins and the FDA agrees', '%', 'p', [.13, .41, .63], 'Weighted 39%: 48% times 82%', 'Trials tab; '+FDA), c('p_kd', 'Chance that the kidney machine is approved', '%', 'p', [.04, .44, .66], 'Weighted 38%: 47% times 82%', 'Trials tab; '+FDA),
        c('cp_cv', 'Notes: principal per net new share when converted', '$', 'n2', [100, cp['Base'] or price, cp['Bull'] or price], 'Rule: the share price in mid-2028 up to 141.88; above that the capped call hands back only part. The bear does not convert, so its figure is not used', Q10+'R51.htm'),
        c('wacc', 'Discount rate', '%', 'p', .10, '10-year Treasury 5.03% plus about 5 points. Same as XVIVO and the same in every case: risk sits in the cases. The share has moved almost twice as much as the market (beta 1.93), so WhatIf shows 11% and 12%', 'US Treasury 2026-12-23'), c('tg', 'Terminal growth', '%', 'p', [.015, .025, .03], 'Organs grow about 1% a year. Price adds a little'),
        c('tm', 'Terminal operating margin (after stock comp)', '%', 'p', [0.13, 0.20, 0.26], 'Rule: each case\'s own 2036 margin, rounded down. Never above the company\'s 30% target', C425), c('ronic', 'Return on new capital after year 10', '%', 'p', [.10, .20, .25], 'Planes and machines are needed for each added case'),
        c('tax_rate', 'Tax rate', '%', 'p', .25, 'Company guide: 24% to 26%', C1), c('min_tax', 'Minimum annual cash tax (state, foreign)', '$m', 'm', 3, 'Tax expense less the deferred part was 2.1 in nine months of 2026', Q10),
        c('nol0', 'Tax losses available at start', '$m', 'm', 320, '370.9 federal at end 2025, less about 50 used in 2026 (my estimate). 74 of it expires 2030 to 2037', K10+'R22.htm'), c('dep_cogs', 'Share of depreciation in cost of revenue', '%', 'p', .555, 'My estimate: planes and plant yes, the building and offices no', 'MarginMix tab'), c('dep_rnd', 'Share of depreciation in R&D', '%', 'p', .05, 'Not disclosed'), c('am_cogs', 'Share of amortization in cost of revenue', '%', 'p', 0, 'Immaterial'),
        c('sbc_cogs', 'Share of stock comp in cost of revenue', '%', 'p', .038, 'Q3 2026: 0.47 of 12.6', Q10+'R18.htm'), c('sbc_rnd', 'Share of stock comp in R&D', '%', 'p', .087, 'Q3 2026: 1.10 of 12.6', Q10+'R18.htm'), c('min_cash', 'Minimum cash before the model issues shares', '$m', 'm', 75, 'About two weeks of sales plus the 10 the bank requires', Q10+'R17.htm'),
        c('other_claims', 'Other claims and assets', '$m', 'm', [95, 0, 0], 'Bear only: rent to 2044 is worth about 257 at 7%, not the 351.5 lease in the accounts. Operating leases (5.6) are left out because rent is in costs', Q10+'R20.htm'),
        c('exit_metric', 'Exit multiple basis (1 = EBITDA before stock comp, 2 = sales)', '#', 'i', 2, 'The rule is fitted on sales'), c('exit_eb5', 'Year-5 EV / EBITDA before stock comp', 'x', 'x', [10.4, 16.0, 19.8], 'Not used. The sales multiple in other words, as it stood on 26 December 2026', 'ExitCheck tab'), c('exit_s5', 'Year-5 EV / sales', 'x', 'n2', [2.59, 4.38, 6.08], 'What past companies with the same growth and margins sold for (shared/scripts/fair_multiple.py), times 0.95 because device makers sell a little under that today. The bear takes 0.8 of it', 'ExitCheck tab; screen/frontier/multiples.md, section 8'),
        c('exit_eb10', 'Year-10 EV / EBITDA before stock comp', 'x', 'x', [10.5, 14.9, 16.1], 'Not used, as above', 'ExitCheck tab'), c('exit_s10', 'Year-10 EV / sales', 'x', 'n2', [2.57, 4.23, 5.37], 'Same rule with 2036 growth and margins', 'ExitCheck tab; screen/frontier/multiples.md, section 8'), c('div_ps', 'Dividends per share', '$', 'n2', 0, 'None'),
        c('prem', 'Premium a buyer pays', '%', 'p', .30, 'Middle of listed health-care bids in the XVIVO work was 33%; I use a little less because the price is a cap on what antitrust would allow', 'companies/XVIVO Deals tab'), c('w_dcf', 'Weight: DCF', '%', 'p', .425, 'Equal weight with the year-5 exit'), c('w_exit', 'Weight: year-5 exit value', '%', 'p', .425, 'As above'), c('w_cust', 'Weight: company-specific (sale of the company)', '%', 'p', .15, 'Chance of a sale within five years. The record is 33% for makers of organ machines and 23% for similar US companies; see Deals', 'Deals tab')]
    ph = lambda k, lab, v, why, so=JUDG: ('ph_'+k, 'Share of annual revenue: '+lab, '%', 'p', [1]+v, why, so); US = [.236, .249, .249, .266, .243, .250, .246, .261]; wu = 'First quarter near the fourth, a dip in the third and a strong end, as in 2025 and 2026'
    qin = [ph('usp', 'US product', US, wu, 'Compare Hist_Q'), ph('fly', 'Flights', US, wu), ph('sur', 'Surgeons and staff', US, wu), ph('kid', 'Kidney', [.25]*8, 'No sales'), ph('eu', 'Outside the US', [.19, .22, .28, .31, .22, .24, .26, .28], 'Management: real sales from H2 2027', PIP), ph('oth', 'Charter and other', [.20, .24, .28, .28]*2, 'Charter slows in H1 2027', STI)]
    D0 = lambda k, lab, f, fmt='n0', u='#', ab=None, **kw: Row(k, lab, u, fmt, d=f, ab=ab, agg=None, **kw)
    rows = ['Organs and cases', D0('lv_n', 'US livers from deceased donors', '={don}*{lv_y}'), D0('lv_c', 'Liver cases', '={lv_n}*{lv_s}'), D0('ht_n', 'US hearts', '={don}*{ht_y}'), D0('ht_c', 'Heart cases, after odds', '={ht_n}*({ht_s}+{s.p_ht}*{ht_u})+{ht_t}'), D0('lg_n', 'US lungs', '={don}*{lg_y}'), D0('lg_c', 'Lung cases, after odds', '={lg_n}*({lg_s}+{s.p_lg}*{lg_u})+{lg_t}'),
        D0('us_c', 'US cases: liver, heart, lung', '={lv_c}+{ht_c}+{lg_c}', ab='k_c', bold=True), D0('us_sh', 'Share of all three organs', '={us_c}/({lv_n}+{ht_n}+{lg_n})', 'p', '%'), D0('kd_c', 'Kidney cases, after odds', '={kd_n}*{s.p_kd}'), D0('case_r', 'Revenue per US case', '={p_pr}+{p_fl}+{p_su}', 'n1', '$000'),
        'Sales', Row('rev_usp_d', 'US product', d='={us_c}*{p_pr}/1000', ab='seg_usp', agg=None), Row('rev_fly_d', 'Flights', d='={us_c}*{p_fl}/1000', ab='seg_fly', agg=None), Row('rev_sur_d', 'Surgeons and staff', d='={us_c}*{p_su}/1000', ab='seg_sur', agg=None), Row('rev_kid_d', 'Kidney, after odds', d='={kd_c}*{kd_p}/1000', ab='seg_kid', agg=None), Row('rev_eu_d', 'Outside the US', d='={eu_n}*{eu_p}/1000', ab='seg_eu', agg=None), Row('rev_oth_d', 'Charter and other', d='={oth}', ab='seg_oth', agg=None),
        'Numbers for the memo (first column only)', *[Row('z_'+k, k, 'x', 'n2', d='=0', d0='=0', agg=None) for k in XKEYS]]
    costs = [('usp', 'US product', 'cogs', 'usp', 'cp_us', None), ('fly', 'Flights', 'cogs', 'fly', 'cp_fl', None), ('sur', 'Surgeons and staff', 'cogs', 'sur', 'cp_su', None), ('kid', 'Kidney', 'cogs', 'kid', 'cp_kd', None), ('eu', 'Outside the US', 'cogs', 'eu', 'cp_eu', None), ('oth', 'Charter and other', 'cogs', 'oth', 'cp_ot', None), ('rd', 'R&D', 'rnd', None, None, 'rd'), ('sg', 'SG&A', 'sga', None, None, 'sg'), ('leg', 'Lawsuit and one-off costs', 'other', None, None, 'leg')]
    FM = 'FMP financial-estimates, 2026-12-24 (analyst averages), companies/TMDX/data/raw/fmp_estimates.csv'; e = lambda y, k='rev_avg': float(est[y][k]); ebit4 = tt(lambda o: o['rev']-o['cogs']-o['rnd']-o['sga']-o['other_opex']); gp4 = tt(lambda o: o['rev']-o['cogs'])
    return dict(ticker='TMDX', name='TransMedics Group', cur='USD', gaap='US GAAP', ppy=4, stub=1, last_actual='2026-09-30', price=round(price, 2), price_date=date, price_src='StockAnalysis daily history, shared/data/raw/px_TMDX.json', fy_label=lambda d: f'FY{d:%y}', xkeys=XKEYS,
        segments=[('usp', 'US product (OCS sets)'), ('fly', 'Flights'), ('sur', 'Surgeons and other transplant service'), ('kid', 'Kidney, after odds'), ('eu', 'Outside the US'), ('oth', 'Charter and other service')], hist=H, sources=src,
        inputs_note='Donors, organs and cases in units, prices per case in $000. The FY26 column holds only the fourth quarter.', ppe_classes=[('core', 'Planes, machines and plant', 'declining'), ('hq', 'Headquarters', 'straight')], debt=[('cv', 'Convertible notes (June 2028)'), ('ln', 'CIBC bank loan (July 2027)'), ('hq', 'Headquarters lease'), ('nl', 'New loan')],
        globals=[('open_ppe_core', 'Opening plant: planes, machines, land', '$m', round(q['ppe']-330.4, 3), 'm', 'Balance sheet 30 Sep 2026', Q10), ('open_ppe_hq', 'Opening plant: headquarters lease asset', '$m', 330.4, 'm', 'Balance sheet 30 Sep 2026', Q10+'R20.htm'), ('open_debt_cv', 'Opening debt: convertible notes (principal 460.0)', '$m', 454.994, 'm', 'Balance sheet 30 Sep 2026', Q10), ('open_debt_ln', 'Opening debt: bank loan (principal 55.0)', '$m', 54.818, 'm', 'Balance sheet 30 Sep 2026', Q10), ('open_debt_hq', 'Opening debt: headquarters lease', '$m', 351.533, 'm', 'Balance sheet 30 Sep 2026', Q10+'R20.htm'), ('open_debt_nl', 'Opening debt: new loan', '$m', 0, 'm', 'None', 'n/a'),
                 ('cv_carry', 'Notes sit inside reported debt (1 = yes)', '#', q['debt'] and round(454.994/459.996, 6), 'n3', 'Book value over principal. The engine takes the notes out of debt and counts them as debt or shares, never both', Q10)],
        scalars=scal, series=ser, qinputs=qin, driver_rows=rows, costs=costs,
        shares=dict(basic=[('Common shares, 2 Nov 2026 (cover page)', 34.733883, '2026-11-02', Q10)],
            options=[('Vested options (estimate)', 2.056, 39.1, K10+'R21.htm, rolled forward'), ('Unvested options: strike 78.5 plus 41.6 of cost not yet booked (estimate)', .738, 120.1, K10+'R21.htm; '+Q10+'R18.htm'), ('Share units: 41 of cost not yet booked (estimate)', .69, 59.4, Q10+'R18.htm')],
            converts=[('1.50% notes, June 2028: debt up to 141.88 because of the capped call', 459.996, 141.88, Q10+'R17.htm, R51.htm')],
            notes=['Options at end 2025: 2.594m at 44.99, of which 1.937m vested at 34.63. Nine months of 2026: 0.381m granted, about 0.131m used (4.2 of cash at about 32). The 10-Q gives no new total, so September is my estimate.', 'Share units: 0.606m at end 2025, 0.382m granted, about 0.27m paid out, 0.03m lost.',
                   'The notes convert at 94.00. The capped call covers 94.00 to 141.88, so the true cost up to 141.88 is about the 460 principal. See Funding.', 'Check: reported diluted shares in Q3 were 40.83m, or 35.94m without the notes, at a lower average share price.']),
        case_story={'Bear': 'Growth stops. Donors keep falling for three years, and OrganOx sells a cheaper box with flights through partners, so TransMedics\' share of livers stops at 46%. Price per case barely moves and the bundle holds. The heart and lung trials probably fail and kidney work stops in 2029. The lawsuit costs 76. The shares stay below 94, so the notes are repaid in cash and the headquarters is rented.',
            'Base': 'The core works. Liver share climbs from 46% to 58% in 2031 and stops near 59%. Donors hold steady, then grow 1% a year. Price is flat, with one 2% cut in 2029. Heart, lung and kidney count at their odds. Europe opens in 2027 and reaches 2,500 cases by 2036. The building is bought in 2027 with a loan of 150. The notes turn into shares in 2028. Operating margin is 18% in 2031, what it earned in 2025.',
            'Bull': 'Share of livers reaches 70%, the top of management\'s range. Both trials probably win. Kidney probably sells from 2030. A third of wider Europe\'s organs travel on OCS by 2036. Operating margin reaches 23% in 2031 and 27% in 2036, short of the 30% target.'},
        val_note='Cash flows and a year-5 exit weigh 42.5% each. A 15% weight goes to a sale of the company at a premium to the case\'s own price. The DCF treats stock comp as a cash cost.', verdict=VERDICT, custom_note='A buyer pays the case\'s own share price at the end of 2029 plus a premium, discounted to today',
        custom_value=lambda m, si: f"={m.G['price']}*{L(m.col['fy', 3])}${m.pos['px_index']}*(1+$D${m.sr['prem']})/(1+$D${m.sr['wacc']})^((${L(m.col['fy', 3])}$5-{m.G['valdate']})/365.25)",
        extra_tabs={'OrganCeiling': first(ceiling), 'Trials': trials, 'MarginMix': mix, 'Funding': funding, 'ExitCheck': exit_tab, 'Deals': deals, 'GrowthTest': growth, 'OddsRule': odds_rule, 'BaseRates': base_rates, 'BigIdea': late(big_idea), 'WhatIf': late(whatif)},
        reverse=dict(m0=round(ebit4/tt(lambda o: o['rev']), 3), m0_why='Operating profit of the last four quarters over sales', s2c=3.0, s2c_why='Sales added per dollar of new plant and working capital, as the base case needs from FY26 to FY36: 819 of sales on 140 of plant after wear and 123 of working capital. The building is left out', margins=[.16, .20, .24, .28, .32], verdict=REVERSE),
        peers=peer_rows(), comp_gp=round(gp4, 1), comp_ebitda=round(ebit4+tt(lambda o: o['da']), 1), comp_src='Last four quarters from 10-Q and 10-K, after stock comp',
        guidance=[('Total revenue', 'Q4 FY26', 764-566.9, 774-566.9, e(2026)-566.9, '{rev@fq0}', 'm', 'Year guide less the 566.9 already reported. Management says the end of the quarter is usually strong; October was soft', C3), ('Total revenue', 'FY26', 764, 774, e(2026), '{rev@fy0}', 'm', 'Three quarters are reported', C3+'; '+FM), ('Operating margin', 'FY26', .125, .14, None, '{ebit@fy0}/{rev@fy0}', 'p', 'Company figure is adjusted and leaves out PAD. Mine is as reported, with 5.1 of deal costs', C3), ('Gross margin', 'Q4 FY26', None, None, None, '{gp@fq0}/{rev@fq0}', 'p', 'Guide: "around current levels" (58.5% in Q3)', C3),
            ('Total revenue', 'FY27', 1.20*769, 1.25*769, e(2027), '{rev@fy1}', 'm', 'The company talks of 20% to 25% and gives no formal guide until February. By my estimate US cases grew 7%, 4% and 1% in the first three quarters of 2026', STI+'; '+FM), ('Total revenue', 'FY28', None, None, e(2028), '{rev@fy2}', 'm', 'Lower: liver share gains shrink to 3.5 points, and the fuel charge on flights fades. Still above the lowest broker (985)', FM), ('Total revenue', 'FY29', None, None, e(2029), '{rev@fy3}', 'm', 'Lower than all six brokers who go this far (lowest 1,106). The heart and lung trials end and approvals are not in. Their average needs a liver share near 63%; I have 55.5%', FM), ('US cases', 'FY28', 10000, 10000, None, '{us_c@fy2}', 'n0', 'Company target from 2023, repeated in 2026. It would need 27.5% more cases a year for two years', JPM),
            ('Operating profit', 'FY26', None, None, e(2026, 'ebit_avg'), '{ebit@fy0}', 'm', 'Consensus is adjusted', FM), ('Operating profit', 'FY27', None, None, e(2027, 'ebit_avg'), '{ebit@fy1}', 'm', 'In line', FM), ('Operating profit', 'FY28', None, None, e(2028, 'ebit_avg'), '{ebit@fy2}', 'm', '4% lower sales, 15 of lawsuit cost, the new building and faster selling cost', FM), ('Operating profit', 'FY29', None, None, e(2029, 'ebit_avg'), '{ebit@fy3}', 'm', '23% lower on 9% lower sales: I hold the margin near its 2025 level, 18%, as similar companies did', FM),
            ('Earnings per share, taxed at 25%', 'FY27', None, None, e(2027, 'eps_avg'), '{pbt@fy1}*0.75/{sh@fy1}', 'n2', 'Like for like. The EPS line of the model pays little tax while past losses last, so it is higher', FM), ('Operating margin', 'FY28', .30, .30, None, '{ebit@fy2}/{rev@fy2}', 'p', 'Target of January 2026. By December the finance chief would not give a date', JPM+'; '+PIP), ('Total revenue', 'FY32', 2000, 2000, None, '{rev@fy6}', 'm', 'Company aim: more than 2 billion on 30,000 transplants, most of them kidneys and Europe', C2)],
        unit_econ=[('US cases', 'n0', '{us_c}'), ('Share of US hearts, livers and lungs', 'p', '{us_sh}'), ('Revenue per US case ($000)', 'm', '{case_r}'), ('Liver cases', 'n0', '{lv_c}'), ('Heart cases, after odds', 'n0', '{ht_c}'), ('Lung cases, after odds', 'n0', '{lg_c}'), ('Kidney, Europe and charter, % of sales', 'p', '({rev_kid}+{rev_eu}+{rev_oth})/{rev}'), ('EBITDA margin after stock comp', 'p', '{ebitda}/{rev}')],
        hist_kpis=[('k_c', 'US cases (years: reported; quarters: my estimate from product sales)', 'n0'), ('k_pp', 'Product per US case ($000; 2026 held at 2025)', 'm'), ('k_fl', 'Flights per US case ($000)', 'm'), ('k_su', 'Surgeons and other service per US case ($000)', 'm'), ('k_li', 'US liver sales', 'm'), ('k_he', 'US heart sales', 'm'), ('k_lu', 'US lung sales', 'm'), ('k_gp', 'Product gross margin', 'p'), ('k_gs', 'Service gross margin', 'p')],
        summary_notes=['US product is product sales less all sales outside the US, as in the dossier. Some sales abroad are service, so US product is slightly too low.', 'Debt here includes the headquarters lease (351.5) and plant includes the leased building (330.4). The company shows them on their own lines.', '2023 operating items include 27.2 for a one-time purchase of unfinished technology.', 'Fourth-quarter diluted shares are four times the year less three quarters.'])
VERDICT = 'Start buying'
REVERSE = ['At a 24% operating margin, above the 20% my base case earns in 2036, sales must grow about 14% a year for ten years. That is about 2.6 billion of sales, 3.6 times today. My base case grows 8% a year.',
    'At the company\'s 30% target the price needs about 11% a year. My bull case has 14% a year at a 27% margin, so the price lies between my base and my bull case.',
    'Has anyone done it? Of 220 US companies of this size and past growth that still filed ten years later, 52 grew 14% a year or more and 80 grew 10% or more. Many of them bought other companies. TransMedics also has a limit that they did not have: the number of donors.',
    'A sales pool check: all US hearts, livers and lungs are worth about 2.4 billion a year at today\'s revenue per case. So the price needs kidneys, Europe or both, on top of a larger US share.']
