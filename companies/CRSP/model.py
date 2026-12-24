"""CRISPR Therapeutics (CRSP) model configuration. US$ millions. Main value = risk-adjusted net present value (rNPV) by programme.
Flow: Inputs -> scenario sheets (constants and yearly drivers) -> rNPV_Bear / rNPV_Base / rNPV_Bull (programme maths, 2026-2050)
      -> back into the scenario sheets (statements for FY26-FY36) and into the Valuation tab as the company-specific value.
Sources: data/research.md, data/processed/facts.csv."""
import csv, json, os, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'shared/scripts'))
from modelkit import Row, CASES, L, F, HEAD, SUB
from std import standard
import market
P = Path(__file__).parent/'data/processed'
Q3 = 'https://www.sec.gov/Archives/edgar/data/1674416/000119312526443644/crsp-ex99_1.htm'
TENQ = 'https://www.sec.gov/Archives/edgar/data/1674416/000119312526443665/crsp-20260930.htm'
TENK = 'https://www.sec.gov/Archives/edgar/data/1674416/000119312526165183/2025_ars_for_2026_proxy.pdf'
DECK = 'https://s3.us-east-1.amazonaws.com/crisprtx-assets.investeddigital.com/CRISPR-Therapeutics-Q3-2026-Corporate-Deck_2026-08-10-131618_zkkq.pdf'
BIO = 'BIO / Informa / QLS 2011-2020, https://www.cphi-online.com/46/resourcefile/11/36/30/2021%20Clinical%20Development%20Success%20Rates%202011-2020%20v17.pdf'
VCALL = 'https://stockanalysis.com/stocks/vrtx/transcripts/722769-q3-2026/'
V3Q = 'https://www.sec.gov/Archives/edgar/data/875320/000087532026000287/ex-991_q32026.htm'
CITI = 'https://www.investing.com/news/transcripts/crispr-therapeutics-at-citi-healthcare-conference-pipeline-broadens-93CH-5062019'
MILV = 'https://www.hcplive.com/view/milvexian-fails-to-reduce-recurrent-stroke-phase-3-librexia-stroke-trial'
PELA = 'https://newsroom.heart.org/news/lp-a-horizon-trial-lp-a-fell-by-78-but-cardiovascular-outcomes-unexpectedly-neutral'
CONV = 'https://www.sec.gov/Archives/edgar/data/1674416/000119312526443665/R18.htm'
IONS = 'https://www.biospace.com/press-releases/ionis-reports-third-quarter-2026-financial-results-and-highlights-progress-on-key-programs'
ASPE = 'https://aspe.hhs.gov/sites/default/files/documents/ba3c3c99877862bac0b1d04460ad01b1/drug-development.pdf'
JUDG = 'Judgment'
Y0, YN = 2026, 2050; NY = YN-Y0+1; C0 = 5            # rNPV year columns start at E (2026 = fourth quarter only)
yc = lambda y: L(C0+y-Y0)
TEST = json.loads(os.environ.get('CRSP_TEST', '{}'))                    # used by sensitivity.py only: {input: new values}
RERUN = json.loads((P/'reruns.json').read_text()) if (P/'reruns.json').exists() else []

# ---------------------------------------------------------------- programmes
# key, name, segment, base-rate row used, [phase 1 -> phase 3 start], phase 3, approval
PROG = [('c310', 'CTX310 (severe high triglycerides)', 'p310'), ('fxi', 'CTX611 (blood clots, 50/50 with Sirius)', 'fxi'), ('zon', 'Zugo-cel: lymphoma', 'cart'), ('zai', 'Zugo-cel: autoimmune', 'cart'),
        ('c340', 'CTX340 (refractory hypertension)', 'oth'), ('c460', 'CTX460 (alpha-1 antitrypsin deficiency)', 'oth'), ('lpa', 'CTX321 (high Lp(a), replaces CTX320)', 'oth')]
SEGS = [('casg', 'Casgevy profit share (only when positive)'), ('p310', 'CTX310'), ('fxi', 'CTX611 (CRSP half)'), ('cart', 'Zugo-cel'), ('oth', 'CTX340, CTX460, CTX321'), ('lic', 'Licences, milestones and grants')]
# base rates from Phase 1 and from Phase 2 to approval, and which row they come from
BR = {'c310': (.066, .152, 'Endocrine / metabolic'), 'fxi': (.135, .096, 'siRNA from Phase 1; cardiovascular from Phase 2'), 'zon': (.173, .392, 'CAR-T (small sample)'), 'zai': (.107, .193, 'Autoimmune'), 'c340': (.048, .096, 'Cardiovascular'), 'c460': (.170, .252, 'Rare disease'), 'lpa': (.048, .096, 'Cardiovascular')}
STAGE = {'c310': 'Phase 1b', 'fxi': 'Phase 2', 'zon': 'Phase 1/2', 'zai': 'Phase 1', 'c340': 'Phase 1/2, no data', 'c460': 'Phase 1/2, no data', 'lpa': 'Preclinical'}

def prog_scalars():
    """16 inputs per programme: [Bear, Base, Bull], reason, source"""
    T = {
    'c310': dict(pop=(900, 'Company count of US patients at high risk of pancreatitis (30% of 3m). LDL uses are left out of bear and base', DECK), pen=([.0025, .006, .013], 'New patients treated a year at peak, share of eligible. Base = 5,400 a year. Tryngolza sold only 9 in 3Q26 and its maker cut 2026 guidance to about 50: doctors and payers are moving slowly. A permanent edit after a liver death elsewhere in the class will not be faster', IONS),
        price=([70, 90, 110], 'One-time net price, US$ thousands. Tryngolza lists at 40 a year and its maker assumed about 20 net, so 90 is 4 to 5 years of a rival drug', 'data/research.md section I; '+JUDG), exus=([.15, .25, .35], 'Europe rarely pays US prices for lipid drugs', JUDG), econ=(1, 'Wholly owned', TENK), launch=([2034, 2033, 2031], 'The chief executive says "the trial we have to do is against acute pancreatitis", so attacks must be counted, not just triglycerides. Base: five years from trial start to approval, against an average of 4.6. Bull: management starts in 2027 and it takes four', CITI+'; '+BIO), ramp=([7, 6, 6], 'Cardiometabolic launches are slow', JUDG), ex=(12, 'US law gives biologics 12 years', TENK),
        vc=(.18, 'Cost of goods plus low single-digit royalties on the CRISPR patents', TENK+'; '+JUDG), fix=([60, 120, 200], 'Specialist lipid sales force and patient support', JUDG), sta=([20, 25, 30], 'Phase 1b and preparation. External R&D was 76.6 for all programmes in FY25', TENK), p3s=([2029, 2028, 2027], 'Management says 2027 is possible: bull takes that on trust. Base allows a year for FDA talks and follow-up', CITI), p3c=([340, 380, 420], 'About 1,500 to 2,500 patients, because pancreatitis attacks are rare and approved drugs will be standard care by then. Olezarsen\'s two trials had 1,061 patients for 12 months and cut attacks by 85%, but pancreatitis was a secondary measure. US average is 0.053 per patient in 2018 money', 'https://www.acc.org/latest-in-cardiology/clinical-trials/2025/11/20/22/00/core-timi ; '+ASPE+'; '+JUDG),
        p1=([.25, .50, .70], 'Chance of reaching Phase 3. Strong lipid effect in 25 patients, but follow-up is short and two effective drugs got there first', JUDG), p2=([.50, .58, .65], 'Phase 3 success. Endocrine base rate 66%, gene therapy 50%', BIO), p3=([.80, .85, .90], 'Approval. Endocrine base rate 86%. Liver safety is the question', BIO)),
    'fxi': dict(pop=([2000, 2400, 2800], 'US patients. 2.0m with atrial fibrillation who cannot take today\'s drugs, plus 0.8m for stroke prevention. Milvexian failed in stroke on 14 December 2026, so bear counts none of the stroke market and base only half', DECK+'; '+MILV), pen=([.02, .06, .12], 'Share on treatment at peak. Asundexian is already approved for stroke prevention and larger companies are ahead', MILV), price=([4.5, 5.0, 5.5], 'Net price a year, US$ thousands. A twice-yearly injection competing with pills that lose patent protection before launch', JUDG), exus=([.2, .35, .5], 'Sirius leads in Greater China. The rest is unassigned', TENK), econ=(.5, 'Costs and profits are shared equally with Sirius', TENK), launch=([2033, 2032, 2032], 'Phase 3 design talks are planned for the first half of 2027. Outcome trials take about 4 years', CITI), ramp=([7, 6, 6], 'New class for primary care and cardiology', JUDG), ex=(11, 'Five years of US exclusivity for a new chemical, then patents. Patent dates not checked', JUDG),
        vc=(.15, 'Low cost of goods for an siRNA', JUDG), fix=([120, 220, 380], 'Cardiology sales force, before the 50% split', JUDG), sta=([20, 24, 28], 'Phase 2 close-out and Phase 3 preparation, before the split', JUDG), p3s=([2029, 2028, 2028], 'After the knee-surgery result and FDA talks', CITI), p3c=([400, 480, 600], '6,000 to 10,000 patients, before the split. Milvexian\'s stroke trial had 12,523', MILV+'; '+ASPE),
        p1=([.15, .45, .70], 'Chance of reaching Phase 3. The knee result is due any day and earlier drugs in this class matched or beat enoxaparin there, but the first Phase 3 use management named has just failed for a rival', MILV), p2=([.35, .42, .55], 'Phase 3 success. Cardiovascular base rate 55%, lower here: of the four large Phase 3 trials of this class I found, one won (asundexian in stroke) and three missed or were stopped', BIO+'; https://www.biopharmadive.com/news/bayer-asundexian-factor-XIa-stroke-prevention-trial/806268/ ; '+MILV), p3=([.85, .85, .88], 'Approval. Cardiovascular base rate 83%', BIO)),
    'zon': dict(pop=(6.5, 'US lymphoma patients a year who relapse or do not respond, thousands. About 18,000 new cases a year, of which roughly 35% fail first treatment', TENK+'; '+JUDG), pen=([.04, .10, .18], 'Share of those patients at peak. Own-cell CAR-T and antibody drugs hold the market: Breyanzi alone sold 526 in 3Q26', 'https://www.zacks.com/stock/news/3018802/bmy-q3-earnings-tops-estimates-higher-charges-weigh-on-outlook'), price=([330, 380, 420], 'One-time net price, US$ thousands, below own-cell CAR-T list prices', JUDG), exus=([.15, .25, .35], JUDG, JUDG), econ=(1, 'Wholly owned', TENK), launch=([2033, 2031, 2030], 'Single-arm or small randomised pivotal trial after FDA talks', CITI), ramp=([6, 5, 5], 'Hospitals already give CAR-T', JUDG), ex=(12, 'US law gives biologics 12 years', TENK),
        vc=(.15, 'Company projects cost of goods below US$10,000 a patient; the rest is royalties and logistics', DECK), fix=([45, 60, 90], 'Small hospital sales team', JUDG), sta=([15, 20, 22], 'Phase 1/2, 120 patients planned', 'https://clinicaltrials.gov/api/v2/studies/NCT05643742'), p3s=([2029, 2028, 2027], 'FDA talks under way; Phase 3 possible in 2027', CITI), p3c=([90, 110, 140], 'Several hundred patients', ASPE+'; '+JUDG),
        p1=([.20, .40, .60], 'Chance of reaching a pivotal trial. 67% complete response in 15 patients is good. 18% severe cytokine release and 18% severe nerve toxicity are not better than rivals', 'https://finviz.com/news/432943/'), p2=([.45, .55, .65], 'Pivotal success. CAR-T base rate 67% on a small sample; donor-cell CAR-T has no US approval to point to in my sources', BIO), p3=([.85, .90, .92], 'Approval. Blood cancer base rate 93%', BIO)),
    'zai': dict(pop=(30, 'US patients with severe, treatment-resistant scleroderma, muscle inflammation or lupus, thousands. About 10% of roughly 300,000. The 10% is my estimate', TENK+'; '+JUDG), pen=([.008, .035, .07], 'New patients treated a year at peak, share of eligible. Many companies chase the same use', JUDG), price=([250, 300, 350], 'One-time net price, US$ thousands', JUDG), exus=([.15, .25, .40], JUDG, JUDG), econ=(1, 'Wholly owned', TENK), launch=([2033, 2032, 2031], 'Management wants more patients past six months before Phase 3 talks', CITI), ramp=([7, 6, 6], 'New type of treatment for rheumatologists', JUDG), ex=(12, 'US law gives biologics 12 years', TENK),
        vc=(.15, 'As for lymphoma', DECK), fix=([45, 80, 140], 'Shares sites with the lymphoma team', JUDG), sta=([15, 20, 25], 'Three open Phase 1 trials, 360 patients planned', 'https://clinicaltrials.gov/api/v2/studies?query.spons=CRISPR%20Therapeutics'), p3s=([2029, 2028, 2027], 'As above', CITI), p3c=([130, 160, 220], 'Two indications', ASPE+'; '+JUDG),
        p1=([.15, .35, .55], 'Chance of reaching Phase 3. 9 of 9 muscle and 5 of 6 scleroderma patients responded, but with 3 to 12 months of follow-up', 'https://finviz.com/news/418747/'), p2=([.45, .50, .60], 'Phase 3 success. Autoimmune base rate 65%', BIO), p3=([.85, .90, .92], 'Approval. Autoimmune base rate 94%', BIO)),
    'c340': dict(pop=(1000, 'US patients with refractory hypertension, management figure', CITI), pen=([.001, .003, .007], 'New patients a year at peak, share of eligible. Alnylam\'s twice-yearly drug is years ahead', 'data/research.md section I'), price=([40, 60, 80], 'One-time net price, US$ thousands', JUDG), exus=([.15, .25, .35], JUDG, JUDG), econ=(1, 'Wholly owned', TENK), launch=([2036, 2035, 2034], 'First data 2027; needs an outcomes or blood-pressure Phase 3', CITI), ramp=([7, 6, 6], JUDG, JUDG), ex=(12, 'US law gives biologics 12 years', TENK),
        vc=(.18, 'As for CTX310', JUDG), fix=([40, 60, 120], 'Shares the cardiometabolic sales force', JUDG), sta=([8, 10, 12], 'Phase 1/2, 69 patients', 'https://clinicaltrials.gov/api/v2/studies/NCT07758634'), p3s=([2031, 2030, 2029], 'Phase 1/2 completes mid 2028', 'https://clinicaltrials.gov/api/v2/studies/NCT07758634'), p3c=([160, 200, 300], JUDG, ASPE+'; '+JUDG),
        p1=([.12, .20, .40], 'Cardiovascular base rate for Phase 1 to Phase 3 start is 10.5%. The target is proven, which helps; no patient data yet', BIO), p2=([.30, .40, .50], 'Phase 3 success. Cardiovascular base rate 55%, lower here because the leading rival missed its last Phase 2 goal', BIO), p3=([.80, .82, .88], 'Approval. Cardiovascular base rate 83%', BIO)),
    'c460': dict(pop=(12, 'US patients diagnosed, thousands. About 100,000 exist and fewer than 10% are diagnosed; allows for some growth', TENK), pen=([.012, .03, .05], 'New patients a year at peak, share of diagnosed. Beam\'s version is already dosing its pivotal group', 'https://www.sec.gov/Archives/edgar/data/1745999/000119312526444454/beam-ex99_1.htm'), price=([600, 900, 1200], 'One-time net price, US$ thousands, for a rare disease', JUDG), exus=([.2, .3, .4], JUDG, JUDG), econ=(1, 'Wholly owned', TENK), launch=([2035, 2034, 2033], 'First data 2027', CITI), ramp=([6, 5, 5], 'Few treating centres', JUDG), ex=(12, 'US law gives biologics 12 years', TENK),
        vc=(.18, 'As for CTX310', JUDG), fix=([35, 50, 70], 'Small team', JUDG), sta=([8, 10, 12], 'Phase 1/2, 68 patients', 'https://clinicaltrials.gov/api/v2/studies/NCT07850076'), p3s=([2031, 2030, 2029], JUDG, JUDG), p3c=([70, 90, 110], 'Small trial', JUDG),
        p1=([.20, .35, .50], 'Rare disease base rate for Phase 1 to Phase 3 start is 30%. Beam has shown the approach works in people', BIO), p2=([.45, .55, .65], 'Rare disease base rate 60%', BIO), p3=([.85, .90, .92], 'Rare disease base rate 94%', BIO)),
    'lpa': dict(pop=(2000, 'US patients with heart disease and very high Lp(a) who would be offered it, thousands. My cut from "up to 20% of adults"', TENK+'; '+JUDG), pen=([.001, .003, .006], 'New patients a year at peak', JUDG), price=([40, 50, 60], 'One-time net price, US$ thousands', JUDG), exus=([.2, .3, .4], JUDG, JUDG), econ=(.25, 'Assumes a large partner pays three quarters of an outcomes trial and keeps three quarters of profit. No partner exists', JUDG), launch=([2038, 2037, 2036], 'Still before clinical trials, then an outcomes trial', CITI), ramp=([7, 6, 6], JUDG, JUDG), ex=(12, 'US law gives biologics 12 years', TENK),
        vc=(.18, 'As for CTX310', JUDG), fix=([80, 100, 150], 'Before the split', JUDG), sta=([8, 12, 20], 'Before the split', JUDG), p3s=([2032, 2032, 2031], 'Waits for Amgen\'s OCEAN(a) outcome trial', CITI), p3c=([600, 700, 900], 'Heart outcomes trial, before the split', JUDG),
        p1=([.02, .08, .20], 'Pelacarsen cut Lp(a) by 78% and patients did no better (8,323 people). Unless Amgen\'s trial disagrees, this programme has no reason to exist', PELA), p2=([.30, .40, .50], 'Cardiovascular base rate 55%, cut because the biology is now in doubt', BIO+'; '+PELA), p3=([.80, .82, .85], 'Approval. Cardiovascular base rate 83%', BIO))}
    lab = dict(pop=('eligible US patients (thousands)', 'k', 'n0'), pen=('patients at peak, % of eligible a year', '%', '0.00%'), price=('net price per patient or patient-year (US$ thousands, 2026)', '$k', 'm'), exus=('sales outside the US, % of US sales', '%', 'p'), econ=('CRSP share of profit and cost', '%', 'p'), launch=('launch year if approved', 'year', 'i'), ramp=('years from launch to peak', 'yrs', 'i'), ex=('years of exclusivity after launch', 'yrs', 'i'), vc=('cost of goods and royalties, % of sales', '%', 'p'), fix=('selling cost a year, fixed part', '$m', 'm'), sta=('trial cost a year before Phase 3', '$m', 'm'), p3s=('Phase 3 start year', 'year', 'i'), p3c=('Phase 3 and filing cost, total', '$m', 'm'), p1=('chance of reaching Phase 3', '%', 'p'), p2=('chance Phase 3 succeeds', '%', 'p'), p3=('chance of approval after that', '%', 'p'))
    out = []
    for k, n, _ in PROG:
        short = n.split(' (')[0]
        for f, (lb, u, fm) in lab.items(): v, why, src = T[k][f]; out.append((f'{k}_{f}', f'{short}: {lb}', u, fm, list(v) if isinstance(v, (list, tuple)) else v, why, src))
    return out

# ---------------------------------------------------------------- rNPV calculation sheet, one per case
SUMR = ['casg']+[p[0] for p in PROG]+['plat', 'lic', 'urd', 'gna', 'sbc', 'taxo', 'capwc', 'after']     # summary rows 6.. in this order
SLAB = {'casg': 'Casgevy (40% share, after deferred costs)', 'plat': 'Early platform (in vivo CAR-T, in vivo stem cells, diabetes, siRNA options)', 'lic': 'Vertex licences: milestones, royalties, grants', 'urd': 'Less: research and facilities not tied to a programme', 'gna': 'Less: company overhead', 'sbc': 'Less: stock compensation (unvested units already in the share count are not charged again)', 'taxo': 'Tax saved by losses and company costs, less minimum tax', 'capwc': 'Less: capital spending, working capital and accrued claims', 'after': 'Sales after 2050, closing down when costs exceed income, last working capital', **{k: n for k, n, _ in PROG}}
SR = {k: 6+i for i, k in enumerate(SUMR)}; R_OPS = 6+len(SUMR); R_CASH, R_DEBT, R_EQ, R_PS, R_PSX = R_OPS+1, R_OPS+2, R_OPS+3, R_OPS+4, R_OPS+5
CASG_ROWS = ['sales', 'var', 'fix', 'prof', 'share', 'dopen', 'repay', 'net', 'tax', 'cf', 'nv']
P_ROWS = ['f', 'pts', 'px', 'usales', 'prob', 'rev', 'cogs', 'comm', 'dev', 'mile', 'raw', 'sw', 'op', 'tax', 'cf', 'nv']
CORP_ROWS = ['lic', 'urd', 'gna', 'sbc', 'dbl', 'keep', 'mtax', 'ebt', 'made', 'used', 'gone', 'cred', 'cap', 'cost', 'nwc', 'wc', 'tot', 'best', 'open', 'eff', 'totnv', 'ptx']
R0 = R_PSX+3; RT = R0+1; RDF = R0+2                                   # year header, time, discount factor
RC = {k: R0+5+i for i, k in enumerate(CASG_ROWS)}
RP = {}; _r = RC['nv']+2
for k, *_ in PROG:
    RP[k] = {f: _r+1+i for i, f in enumerate(P_ROWS)}; RP[k]['h'] = _r; _r += len(P_ROWS)+2
RK = {k: _r+1+i for i, k in enumerate(CORP_ROWS)}; RK['h'] = _r

def case_sheet(si):
    n = CASES[si]
    def f(m, ws):
        t = f'rNPV_{n}'; m.title(t, f'Risk-adjusted value by programme, {n} case', 'US$ millions. Every programme cash flow is multiplied by the chance of getting that far. 2026 column = fourth quarter only. Inputs come from the Inputs tab through the scenario sheet.')
        S = lambda k: f'{n}!$D${m.sr[k]}'; sc = lambda k, y: f"{n}!{L(m.col['fy', y-Y0])}${m.pos[k]}"; T = m.G['valdate']; w = S('wacc'); a, z = yc(Y0), yc(YN)
        rng = lambda r: f'${a}${r}:${z}${r}'
        m.sec(ws, 4, 'Value today', 6); m.head(ws, 5, ['Item', '', 'US$ m', 'Per share', '', ''])
        # timeline
        m.head(ws, R0, ['Line', 'Unit', 'PV today', '']+list(range(Y0, YN+1))); m.put(ws, RT, 1, 'Years from today (mid-year)'); m.put(ws, RDF, 1, 'Discount factor'); m.put(ws, R0+3, 1, 'Price index (2026 = 1)')
        for y in range(Y0, YN+1):
            c = yc(y); m.put(ws, RT, C0+y-Y0, '=0' if y == Y0 else f'=(DATE({c}${R0},7,1)-{T})/365', '0.00'); m.put(ws, RDF, C0+y-Y0, f'=1/(1+{w})^{c}{RT}', '0.000'); m.put(ws, R0+3, C0+y-Y0, '=1' if y == Y0 else f'={yc(y-1)}{R0+3}*(1+{S("infl")})', '0.000')
        def row(r, lab, unit, fmt, fn, pv=False, bold=False):
            m.put(ws, r, 1, lab, bold=bold); m.put(ws, r, 2, unit)
            for y in range(Y0, YN+1):
                v = fn(y, yc(y), yc(y-1) if y > Y0 else None, yc(y+1) if y < YN else None)
                if v is not None: m.put(ws, r, C0+y-Y0, v, fmt, bold=bold)
            if pv: m.put(ws, r, 3, f'=SUMPRODUCT({rng(r)},{rng(RDF)})', 'm', bold=True)
        nv = lambda cf: (lambda y, c, p, q: '=0' if q is None else f'={q}{r_nv(cf)}/(1+{w})+{q}{cf}/(1+{w})^0.5')
        r_nv = lambda cf: NVR[cf]
        NVR = {RC['cf']: RC['nv'], RK['tot']: RK['totnv'], **{RP[k]['cf']: RP[k]['nv'] for k, *_ in PROG}}
        # ---- Casgevy
        q = RC; m.sec(ws, R0+4, 'Casgevy: Vertex books the sales, CRSP takes 40% of programme profit or loss', C0+NY-1); g = lambda b, k: (lambda y, c, p, _: f'={sc(k, y)}' if y <= 2036 else f'={p}{q[b]}*(1+{S(b_t[b])})'); b_t = {'sales': 'cg_ts', 'fix': 'cg_tf'}
        row(q['sales'], 'Casgevy sales booked by Vertex', '$m', 'm', g('sales', 'cg_sales')); row(q['var'], 'Cost of goods, royalties and variable cost', '$m', 'm', lambda y, c, p, _: f'={c}{q["sales"]}*{S("cg_var")}'); row(q['fix'], 'Fixed programme cost (trials, launch, factories)', '$m', 'm', g('fix', 'cg_fix'))
        row(q['prof'], 'Programme profit or loss', '$m', 'm', lambda y, c, p, _: f'={c}{q["sales"]}-{c}{q["var"]}-{c}{q["fix"]}'+('' if y <= 2036 else ''), bold=True)
        row(q['share'], 'CRSP share of profit or loss (royalty after an opt-out)', '$m', 'm', lambda y, c, p, _: f'=IF({c}${R0}>={S("cg_oy")},{S("cg_or")}*{c}{q["sales"]},'+(f'{S("cg_sh")}*{c}{q["prof"]})' if y <= 2036 else f'MAX(0,{S("cg_sh")}*{c}{q["prof"]}))'))
        row(q['dopen'], 'Deferred costs still owed to Vertex, start of year', '$m', 'm', lambda y, c, p, _: f'={S("cg_def")}-{S("cg_prv")}' if y == Y0 else f'={p}{q["dopen"]}-{p}{q["repay"]}'); row(q['repay'], 'Repaid out of CRSP profit share', '$m', 'm', lambda y, c, p, _: f'=IF({c}${R0}>={S("cg_oy")},0,MIN({c}{q["dopen"]},{S("cg_cap")}*MAX(0,{c}{q["share"]})))')
        row(q['net'], 'CRSP net share after repayment', '$m', 'm', lambda y, c, p, _: f'={c}{q["share"]}-{c}{q["repay"]}', pv=True); row(q['tax'], 'Tax on profits', '$m', 'm', lambda y, c, p, _: f'={S("tax_rate")}*MAX(0,{c}{q["net"]})'); row(q['cf'], 'Cash flow after tax', '$m', 'm', lambda y, c, p, _: f'={c}{q["net"]}-{c}{q["tax"]}', pv=True, bold=True); row(q['nv'], 'Value at year end of later cash flows', '$m', 'm', nv(q['cf']))
        # ---- programmes
        for k, name, _s in PROG:
            q = RP[k]; s = lambda x, k=k: S(f'{k}_{x}'); m.sec(ws, q['h'], name, C0+NY-1); h = f'${R0}'
            row(q['f'], 'Uptake curve and loss of exclusivity', 'x', '0.00', lambda y, c, p, _: f'=MIN(1,MAX(0,({c}{h}-{s("launch")}+0.5)/{s("ramp")}))*(1-{S("ero")})^MAX(0,{c}{h}-{s("launch")}-{s("ex")}+1)')
            row(q['pts'], 'US patients treated (thousands)', 'k', '#,##0.00', lambda y, c, p, _: f'={s("pop")}*{s("pen")}*{c}{q["f"]}'); row(q['px'], 'Net price (US$ thousands)', '$k', 'm', lambda y, c, p, _: f'={s("price")}*{c}{R0+3}')
            row(q['usales'], 'Worldwide sales if approved', '$m', 'm', lambda y, c, p, _: f'={c}{q["pts"]}*{c}{q["px"]}*(1+{s("exus")})'); row(q['prob'], 'Chance of being on the market', '%', 'p', lambda y, c, p, _: f'=IF({c}{h}>={s("launch")},{s("p1")}*{s("p2")}*{s("p3")},0)')
            row(q['rev'], 'CRSP share of sales x chance', '$m', 'm', lambda y, c, p, _: f'={c}{q["usales"]}*{s("econ")}*{c}{q["prob"]}', pv=True); row(q['cogs'], 'Less cost of goods and royalties', '$m', 'm', lambda y, c, p, _: f'={c}{q["rev"]}*{s("vc")}', pv=True)
            row(q['comm'], 'Less selling cost (half of it in the year before launch)', '$m', 'm', lambda y, c, p, _: f'={S("sellv")}*{c}{q["rev"]}+{s("fix")}*{s("econ")}*{c}{R0+3}*IF({c}{h}>={s("launch")},{c}{q["prob"]}*(1-{S("ero")})^MAX(0,{c}{h}-{s("launch")}-{s("ex")}+1),IF({c}{h}={s("launch")}-1,0.5*{s("p1")}*{s("p2")},0))', pv=True)
            row(q['dev'], 'Less trial cost x chance of reaching the stage', '$m', 'm', lambda y, c, p, _: (f'={s("sta")}*{s("econ")}/4' if y == Y0 else f'={s("econ")}*(IF({c}{h}<{s("p3s")},{s("sta")},0)+IF(AND({c}{h}>={s("p3s")},{c}{h}<{s("launch")}),{s("p1")}*{s("p3c")}/({s("launch")}-{s("p3s")}),0))'), pv=True)
            row(q['mile'], 'Less milestones to partner x chance', '$m', 'm', (lambda y, c, p, _: f'=IF({c}{h}={s("p3s")},{S("sir1")}*{s("p1")},0)+IF({c}{h}={s("launch")},{S("sir2")}*{s("p1")}*{s("p2")}*{s("p3")},0)') if k == 'fxi' else (lambda y, c, p, _: '=0'), pv=True)
            row(q['raw'], 'Cash flow after tax if Phase 3 always goes ahead', '$m', 'm', lambda y, c, p, _: (lambda x: f'={x}-{S("tax_rate")}*MAX(0,{x})')(f'({c}{q["rev"]}-{c}{q["cogs"]}-{c}{q["comm"]}-{c}{q["dev"]}-{c}{q["mile"]})'), pv=True)
            row(q['sw'], 'Start Phase 3? PV column: 1 = yes, 0 = no. Column D: value from that decision on, after working capital', 'x', 'i', lambda y, c, p, _: f'=IF({c}{h}>={s("p3s")},$C{q["sw"]},1)'); a1, z0 = yc(Y0+1), yc(YN-1); m.put(ws, q['sw'], 4, f'=SUMPRODUCT(({rng(R0)}>={s("p3s")})*{rng(q["raw"])}*{rng(RDF)})-({sc("ar_pct", 2036)}+{sc("inv_pct", 2036)})*SUMPRODUCT(${a1}{q["rev"]}:${z}{q["rev"]}-${a}{q["rev"]}:${z0}{q["rev"]},${a1}{RDF}:${z}{RDF})', 'm')
            m.put(ws, q['sw'], 3, f'=IF(AND(D{q["sw"]}>0,'+'+'.join(f'MAX(0,D{RP[j]["sw"]})' for j, *_ in PROG)+f'>C{RK["keep"]}),1,0)', 'i', bold=True)
            row(q['op'], 'Operating cash flow before tax, after that decision', '$m', 'm', lambda y, c, p, _: f'=({c}{q["rev"]}-{c}{q["cogs"]}-{c}{q["comm"]}-{c}{q["dev"]}-{c}{q["mile"]})*{c}{q["sw"]}', pv=True); row(q['tax'], 'Tax on profits', '$m', 'm', lambda y, c, p, _: f'={S("tax_rate")}*MAX(0,{c}{q["op"]})', pv=True)
            row(q['cf'], 'Cash flow after tax', '$m', 'm', lambda y, c, p, _: f'={c}{q["op"]}-{c}{q["tax"]}', pv=True, bold=True); row(q['nv'], 'Value at year end of later cash flows', '$m', 'm', nv(q['cf']))
        # ---- company level
        q = RK; m.sec(ws, q['h'], 'Company level: costs that no programme carries', C0+NY-1)
        tail = lambda r, k, g_: (lambda y, c, p, _: f'={sc(k, y)}' if y <= 2036 else f'={p}{r}*(1+{S(g_)})')
        row(q['lic'], 'Licence milestones, royalties and grants (already risk-weighted)', '$m', 'm', tail(q['lic'], 'lic_d', 't_lic'), pv=True); row(q['urd'], 'Research and facilities not tied to a programme', '$m', 'm', tail(q['urd'], 'urd_d', 't_rd'), pv=True); row(q['gna'], 'Overhead', '$m', 'm', tail(q['gna'], 'gna_d', 't_oh'), pv=True); row(q['sbc'], 'Stock compensation', '$m', 'm', tail(q['sbc'], 'sbc_pct', 't_oh'), pv=True)
        row(q['dbl'], 'Of that, cost of unvested units already in the share count: not charged again', '$m', 'm', lambda y, c, p, _: f'={S("rsu_c")}*(MIN({S("rsu_y")},{y-Y0+.25})-MIN({S("rsu_y")},{max(0, y-Y0-.75)}))/{S("rsu_y")}', pv=True)
        row(q['keep'], 'Hurdle: company costs after 2036 that Casgevy and licences do not cover. New drugs together must beat its PV, or none is started', '$m', 'm', lambda y, c, p, _: '=0' if y <= 2036 else f'={c}{q["urd"]}+{c}{q["gna"]}+{c}{q["sbc"]}+{c}{q["mtax"]}+{c}{q["cap"]}-{c}{q["lic"]}-{c}{RC["cf"]}'); m.put(ws, q['keep'], 3, f'=MAX(0,SUMPRODUCT({rng(q["keep"])},{rng(RDF)}))', 'm', bold=True)
        row(q['mtax'], 'Minimum tax (US, state)', '$m', 'm', lambda y, c, p, _: f'={S("min_tax")}'+('/4' if y == Y0 else ''), pv=True)
        pos_ = lambda c: '+'.join([f'MAX(0,{c}{RC["net"]})']+[f'MAX(0,{c}{RP[k]["op"]})' for k, *_ in PROG])
        row(q['ebt'], 'Company operating result before tax', '$m', 'm', lambda y, c, p, _: f'={c}{RC["net"]}+'+'+'.join(f'{c}{RP[k]["op"]}' for k, *_ in PROG)+f'+{c}{q["lic"]}-{c}{q["urd"]}-{c}{q["gna"]}-{c}{q["sbc"]}', bold=True)
        life = 10; opn = {2030: 275.5, 2031: 275.5, 2032: 926.0, 2033: 1076.7, 2034: 1439.4, 2035: 2017.4}
        row(q['made'], 'Tax losses made so far, incl. those open at end 2025', '$m', 'm', lambda y, c, p, _: f'={S("nol0") if y == Y0 else p+str(q["made"])}+MAX(0,-{c}{q["ebt"]})')
        row(q['used'], 'Tax losses used against the company result (oldest first)', '$m', 'm', lambda y, c, p, _: '=0' if y == Y0 else f'=MIN({p}{q["made"]}-{p}{q["gone"]},{S("nol_lim")}*MAX(0,{c}{q["ebt"]}))')
        row(q['gone'], 'Tax losses used or expired so far (each lasts ten years)', '$m', 'm', lambda y, c, p, _: ('=0' if y == Y0 else f'=MAX({p}{q["gone"]}+{c}{q["used"]},{(yc(y-life)+str(q["made"])) if y-life >= Y0 else opn.get(y, 0)})'))
        txs = lambda c: f'{c}{RC["tax"]}+'+'+'.join(f'{c}{RP[k]["tax"]}' for k, *_ in PROG)
        row(q['cred'], 'Tax saved: rate is paid only on the company result after losses, not on each drug', '$m', 'm', lambda y, c, p, _: f'={txs(c)}-{S("tax_rate")}*(MAX(0,{c}{q["ebt"]})-{c}{q["used"]})', pv=True)
        row(q['cap'], 'Capital spending', '$m', 'm', lambda y, c, p, _: f'={sc("capex_core", y)}' if y <= 2036 else f'={p}{q["cap"]}', pv=True); 
        sold = lambda c, x: '+'.join(f'{c}{RP[k][x]}*{c}{RP[k]["sw"]}' for k, *_ in PROG); z36 = yc(2036)
        row(q['cost'], 'Cash costs that payables follow (2026 = one quarter)', '$m', 'm', lambda y, c, p, _: f'={c}{q["urd"]}+{c}{q["gna"]}+MAX(0,-{c}{RC["net"]})+'+'+'.join(sold(c, x) for x in ('cogs', 'comm', 'dev')))
        row(q['nwc'], 'Working capital held at year end (receivables and stock less payables)', '$m', 'm', lambda y, c, p, _: '='+'+'.join(sc(k, y) for k in ('ar', 'inv', 'oca'))+'-'+'-'.join(sc(k, y) for k in ('ap', 'cl', 'ocl')) if y <= 2036 else f'=({sc("ar_pct", 2036)}+{sc("inv_pct", 2036)})*(MAX(0,{c}{RC["net"]})+{c}{q["lic"]}+{sold(c, "rev")})-{sc("ap", 2036)}*{c}{q["cost"]}/${z36}{q["cost"]}+{sc("oca", 2036)}-{sc("ocl", 2036)}')
        row(q['wc'], 'Increase in working capital (negative = cash released)', '$m', 'm', lambda y, c, p, _: f'={sc("dnwc", y)}' if y <= 2036 else f'={c}{q["nwc"]}-{p}{q["nwc"]}', pv=True)
        row(q['tot'], 'Total cash flow after tax, before interest, if the company never closes', '$m', 'm', lambda y, c, p, _: f'={c}{RC["cf"]}+'+'+'.join(f'{c}{RP[k]["cf"]}' for k, *_ in PROG)+f'+{c}{q["lic"]}-{c}{q["urd"]}-{c}{q["gna"]}-{c}{q["sbc"]}+{c}{q["dbl"]}-{c}{q["mtax"]}+{c}{q["cred"]}-{c}{q["cap"]}-{c}{q["wc"]}', pv=True, bold=True)
        gf = f'((1+{S("infl")})*(1-{S("ero")})-1)'
        row(q['best'], 'Best choice at year end: carry on, or close and collect working capital', '$m', 'm', lambda y, c, p, qn: None if y < 2036 else (f'=MAX({c}{q["nwc"]},MAX(0,{c}{q["tot"]}+{c}{q["wc"]})*(1+{gf})/({w}-{gf})*(1+{w})^0.5+{c}{q["nwc"]}*(-{gf})/({w}-{gf}))' if qn is None else f'=MAX({c}{q["nwc"]},{qn}{q["best"]}/(1+{w})+{qn}{q["tot"]}/(1+{w})^0.5)'))
        row(q['open'], 'Company open? 1 = yes', 'x', 'i', lambda y, c, p, _: '=1' if y <= 2036 else f'=IF({p}{q["best"]}>{p}{q["nwc"]}+0.000001,{p}{q["open"]},0)')
        row(q['eff'], 'Total cash flow used in the value, after that choice (2050 holds all later years)', '$m', 'm', lambda y, c, p, qn: f'={c}{q["tot"]}' if y < 2036 else (f'={c}{q["open"]}*({c}{q["tot"]}+{c}{q["best"]}/(1+{w})^0.5)' if qn is None else f'={c}{q["open"]}*{c}{q["tot"]}+({c}{q["open"]}-{qn}{q["open"]})*{c}{q["nwc"]}/(1+{w})^0.5'), pv=True, bold=True)
        row(q['totnv'], 'Value at year end of later cash flows, incl. platform', '$m', 'm', lambda y, c, p, qn: (f'={S("plat")}*(1+{w})^(({c}${R0}-{Y0}))' if qn is None else f'=({qn}{q["totnv"]}-{S("plat")}*(1+{w})^({qn}${R0}-{Y0}))/(1+{w})+{qn}{q["eff"]}/(1+{w})^0.5+{S("plat")}*(1+{w})^({c}${R0}-{Y0})'), bold=True)
        row(q['ptx'], 'Total trial cost if every Phase 3 goes ahead (no probability)', '$m', 'm', lambda y, c, p, _: '='+'+'.join(f'{S(k+"_econ")}*(IF({c}${R0}<{S(k+"_p3s")},{S(k+"_sta")},0)+IF(AND({c}${R0}>={S(k+"_p3s")},{c}${R0}<{S(k+"_launch")}),{S(k+"_p3c")}/({S(k+"_launch")}-{S(k+"_p3s")}),0))' for k, *_ in PROG)+('' if y > Y0 else ''))
        # ---- bridge
        fdv = {'casg': f'=C{RC["cf"]}', 'plat': f'={S("plat")}', 'lic': f'=C{RK["lic"]}', 'urd': f'=-C{RK["urd"]}', 'gna': f'=-C{RK["gna"]}', 'sbc': f'=C{RK["dbl"]}-C{RK["sbc"]}', 'taxo': f'=C{RK["cred"]}-C{RK["mtax"]}', 'capwc': f'=-C{RK["cap"]}-C{RK["wc"]}', 'after': f'=C{RK["eff"]}-C{RK["tot"]}', **{k: f'=C{RP[k]["cf"]}' for k, *_ in PROG}}
        o1, o2 = m.named['opt_n'].split('!')[1].split(':'); r1 = int(o1.split('$')[-1]); N_ = f"({m.named['sh_basic']}+Shares!$B${r1+1})"; on, ok = f'Shares!$B${r1}', f'Shares!$C${r1}'; cp = m.named['cv_p'].split(':')[0]; ck = m.named['cv_k'].split(':')[0]; cn = m.named['cv_n'].split(':')[0]
        for k in SUMR: m.put(ws, SR[k], 1, SLAB[k]); m.put(ws, SR[k], 3, fdv[k], 'm')
        m.put(ws, R_OPS, 1, 'Value of the business', bold=True); m.put(ws, R_OPS, 3, f'=SUM(C6:C{R_OPS-1})', 'm', bold=True); m.put(ws, R_CASH, 1, 'Cash and securities, 30 September 2026'); m.put(ws, R_CASH, 3, f"={n}!{L(m.col['aq', m.ppy-1])}{m.pos['cash']}", 'm')
        E = f'C{R_OPS}+C{R_CASH}'; m.put(ws, R_DEBT, 1, 'Less: convertible notes (principal), unless the value per share clears the conversion price'); m.put(ws, R_DEBT, 3, f'=IF({value_ps(E, N_, on, ok, cp, ck, cn)}>{ck},0,-{cp})', 'm')
        m.put(ws, R_EQ, 1, 'Equity value', bold=True); m.put(ws, R_EQ, 3, f'=SUM(C{R_OPS}:C{R_DEBT})', 'm', bold=True); m.put(ws, R_PS, 1, 'VALUE PER SHARE', bold=True); m.put(ws, R_PS, 3, f'=MAX(0.01,{value_ps(E, N_, on, ok, cp, ck, cn)})', 'px', bold=True); m.put(ws, R_PS, 5, 'Options and convertible counted by the treasury and if-converted methods at this value', italic=True)
        m.put(ws, R_PSX, 1, 'Shares used (m)'); m.put(ws, R_PSX, 3, f'=C{R_EQ}/C{R_PS}', 'm')
        for r in range(6, R_EQ+1): m.put(ws, r, 4, f'=C{r}/$C${R_PSX}', 'px')
        ws.column_dimensions['A'].width = 66; ws.column_dimensions['B'].width = 7; ws.column_dimensions['C'].width = 12; ws.column_dimensions['D'].width = 11; ws.freeze_panes = f'E{R0+1}' if False else 'D6'
        for j in range(C0, C0+NY): ws.column_dimensions[L(j)].width = 9.5
        # ---- checks
        ck_ = '+'.join(f"ABS({t}!{yc(y)}{RK['ebt']}-{t}!{yc(y)}{RK['ebt']}*0-{sc('ebitda', y)})" for y in range(2027, 2037))
        m.checks += [(f'{n}: rNPV operating result ties to the income statement (EBITDA after stock comp) FY27-FY36', f'={ck_}<0.05'), (f'{n}: sum of parts ties to discounted total cash flow plus platform', f"=ABS({t}!C{R_OPS}-{t}!C{RK['eff']}-{S('plat')})<0.05"),
            (f'{n}: rNPV value is the scenario value', f"=ABS({t}!C{R_PS}-{m.val(n, 'val')})<0.01"), (f'{n}: Casgevy deferred cost never over-repaid', f"=SUM({t}!{rng(RC['repay'])})<={S('cg_def')}+0.01"), (f'{n}: scenario revenue ties to rNPV revenue FY27-FY36', '='+'+'.join(f"ABS({sc('rev', y)}-MAX(0,{t}!{yc(y)}{RC['net']})-{t}!{yc(y)}{RK['lic']}-"+'-'.join(f"{t}!{yc(y)}{RP[k]['rev']}*{t}!{yc(y)}{RP[k]['sw']}" for k, *_ in PROG)+')' for y in range(2027, 2037))+'<0.05')]
    return f

def value_ps(E, N_, on, ok, cp, ck, cn):
    """Value per share, closed form: options by treasury method, convertible as debt below its conversion price and as shares above it. E = value before the convertible."""
    p1, p2, p3 = f'({E}-{cp})/{N_}', f'({E}-{cp}+{on}*{ok})/({N_}+{on})', f'({E}+{on}*{ok})/({N_}+{on}+{cn})'
    return f'IF({p1}<={ok},{p1},IF({p2}<={ck},{p2},MAX({ck},{p3})))'

def hook(m, ws):
    """Runs after the scenario sheets are laid out: links them to the rNPV sheets, then writes the summary tab."""
    pos, col = m.pos, m.col; fy = lambda y: L(col['fy', y]); fq = lambda i: L(col['fq', i]); lastA = L(col['aq', m.ppy-1])
    link = {'cg_net_d': RC['net'], 'cg_nv': RC['nv'], 'tot_nv': RK['totnv'], 'rn_tot': RK['tot'], **{f'{k}_{b}': RP[k][a] for k, *_ in PROG for a, b in (('rev', 'r'), ('cogs', 'c'), ('comm', 's'), ('dev', 'd'), ('mile', 'm'), ('usales', 'u'), ('nv', 'nv'))}}
    for n in CASES:
        t = f'rNPV_{n}'; s = m.sheets[n]
        swr = {f'{k}_{b}': RP[k]['sw'] for k, *_ in PROG for b in 'rcsdm'}
        for k, r in link.items():
            for y in range(m.Y): m.put(s, pos[k], col['fy', y], f'={t}!{yc(Y0+y)}{r}'+(f'*{t}!{yc(Y0+y)}{swr[k]}' if k in swr else ''), 'm')
        for k, r in {**{f'v_{k}': SR[k] for k in SUMR}, 'v_ops': R_OPS, 'v_debt': R_DEBT}.items():
            for y in range(m.Y): s.cell(pos[k], col['fy', y]).value = None
            m.put(s, pos[k], col['fy', 0], f'={t}!C{r}', 'm')
        for y in range(1, m.Y): m.put(s, pos['ap_pct'], col['fy', y], f"=${fy(0)}{pos['ap_pct']}*{t}!{yc(Y0+y)}{RK['cost']}/({t}!{yc(Y0)}{RK['cost']}*4)", 'm')
        for y in range(m.Y): m.put(s, pos['rsu_d'], col['fy', y], f"={t}!{yc(Y0+y)}{RK['dbl']}", 'm')
        def fix_sh(c, d):
            v = s.cell(pos['sh'], c).value; a = f"{L(c)}{pos['sbc']}*"; assert isinstance(v, str) and v.count(a) == 1, v; s.cell(pos['sh'], c).value = v.replace(a, f"({L(c)}{pos['sbc']}-{d})*")
        for i in range(m.nq): fix_sh(col['fq', i], f"{fy(m.qfy[i])}{pos['rsu_d']}/{fq(i)}7")
        for y in range(3, m.Y): fix_sh(col['fy', y], f"{fy(y)}{pos['rsu_d']}")
        # balances that do not follow revenue in a company with almost none: glide to the dollar target instead of a ratio
        for k, lab in (('oca', 'Other current assets'), ('ap', 'Payables and accrued'), ('cl', 'Contract liabilities'), ('ocl', 'Other current liabilities')):
            m.put(s, pos[k+'_p'], 1, lab+' as multiple of revenue (shown only, not a driver)'); m.put(s, pos[k], 1, lab+' (moves to the yearly dollar target on Inputs)')
            for i in range(m.nq):
                c = fq(i); p = fq(i-1) if i else lastA; m.put(s, pos[k], col['fq', i], f"={p}{pos[k]}+({fy(m.qfy[i])}${pos[k+'_pct']}-{p}{pos[k]})/{c}8", 'm'); m.put(s, pos[k+'_p'], col['fq', i], f"={c}{pos[k]}/{c}{pos['ttm']}", 'x')
            m.put(s, pos[k+'_p'], col['aq', m.ppy-1], f"={lastA}{pos[k]}/{lastA}{pos['ttm']}", 'x')
            for y in range(3, m.Y): m.put(s, pos[k], col['fy', y], f"={fy(y)}{pos[k+'_pct']}", 'm'); m.put(s, pos[k+'_p'], col['fy', y], f"={fy(y)}{pos[k]}/{fy(y)}{pos['rev']}", 'x')
            for y in range(3): s.cell(pos[k+'_p'], col['fy', y]).number_format = F['x']
        for i in range(m.nq): m.put(s, pos['sbc'], col['fq', i], f"={fy(m.qfy[i])}${pos['sbc_pct']}/{fq(i)}7", 'm')
        for y in range(3, m.Y): m.put(s, pos['sbc'], col['fy', y], f"={fy(y)}{pos['sbc_pct']}", 'm')
        # convertible due 1 March 2031: shares if the case price clears 76.56, cash if not
        c = fy(5); p = fy(4); k_ = m.named['cv_k'].split(':')[0]; m.put(s, pos['conv_cv'], col['fy', 5], f"=IF({c}{pos['px']}>{k_},{p}{pos['debt_cv']},0)", 'm'); m.put(s, pos['repay_cv'], col['fy', 5], f"={p}{pos['debt_cv']}-{c}{pos['conv_cv']}", 'm')
        m.put(s, pos['noncash'], col['fy', 5], f"=0.493-IF({c}{pos['conv_cv']}>0,0,13.066)", 'm')
        # exit values: the same rNPV rolled forward, not a multiple
        A = m.A[n]
        for q_, y in (('e5', 5), ('e10', 10)):
            r = int(A[q_].split('$')[-1]); m.put(s, r, 1, f'Value of the business at end {m.fyl[y]}: rNPV of all later cash flows'); m.put(s, r, 4, f'={fy(y)}{pos["tot_nv"]}', 'm'); m.put(s, r, 5, 'Replaces the exit multiple: a multiple of revenue or EBITDA means nothing for a company at this stage', italic=True)
        s.row_dimensions.group(9, 8+len(m.c['scalars']), outline_level=1, hidden=True); s.sheet_properties.outlinePr.summaryBelow = False
        m.put(s, 2, 1, m.c['case_story'][n]+'  [Rows 9 to %d hold the constants and are folded: click + at the left edge to open.]' % (8+len(m.c['scalars'])))
    summary_tab(m, ws)

def summary_tab(m, ws):
    m.title('rNPV', 'Main valuation: sum of risk-adjusted parts', 'Each cell links to the three rNPV case tabs. The three cases are different states of the world; the chance of success inside each case is the chance given that state.')
    r = 4; m.sec(ws, r, 'A. Value per share by part', 9); r += 1; m.head(ws, r, ['Part', *CASES, 'Weighted', '', 'Bear US$ m', 'Base US$ m', 'Bull US$ m']); Wt = [f"{n}!$D${m.sr['prob']}" for n in CASES]; a0 = r+1
    wavg = lambda cells: '='+'+'.join(f'{w}*{c}' for w, c in zip(Wt, cells))
    for k, rr in [(SLAB[k], SR[k]) for k in SUMR]+[('Value of the business', R_OPS), ('Cash and securities', R_CASH), ('Convertible notes', R_DEBT)]:
        r += 1; b = rr == R_OPS; m.put(ws, r, 1, k, bold=b)
        for j, n in enumerate(CASES): m.put(ws, r, 2+j, f'=rNPV_{n}!D{rr}', 'px', bold=b); m.put(ws, r, 7+j, f'=rNPV_{n}!C{rr}', 'm0', bold=b)
        m.put(ws, r, 5, wavg([f'{x}{r}' for x in 'BCD']), 'px', bold=b)
    r += 1; m.put(ws, r, 1, 'VALUE PER SHARE', bold=True)
    for j, n in enumerate(CASES): m.put(ws, r, 2+j, f'=rNPV_{n}!C{R_PS}', 'px', bold=True); m.put(ws, r, 7+j, f'=rNPV_{n}!C{R_EQ}', 'm0', bold=True)
    m.put(ws, r, 5, wavg([f'{x}{r}' for x in 'BCD']), 'px', bold=True); rv = r; r += 1; m.put(ws, r, 1, 'Without the early-platform allowance (a judgment, not a calculation)')
    for j, n in enumerate(CASES): m.put(ws, r, 2+j, f'=rNPV_{n}!C{R_PS}-rNPV_{n}!D{SR["plat"]}', 'px')
    m.put(ws, r, 5, wavg([f'{x}{r}' for x in 'BCD']), 'px')
    # B. probability of success against base rates
    r += 2; m.sec(ws, r, 'B. Chance of approval: my cases against industry base rates', 9); r += 1; m.head(ws, r, ['Programme', *CASES, 'Weighted', 'Base rate from Phase 1', 'Base rate from Phase 2', 'Stage today', 'Base-rate group (BIO 2011-2020)']); m.br = {}
    for k, nm, _ in PROG:
        r += 1; m.put(ws, r, 1, nm); m.br[k] = r
        for j, n in enumerate(CASES): m.put(ws, r, 2+j, '='+'*'.join(f"{n}!$D${m.sr[f'{k}_{x}']}" for x in ('p1', 'p2', 'p3')), 'p')
        m.put(ws, r, 5, wavg([f'{x}{r}' for x in 'BCD']), 'p', bold=True); m.put(ws, r, 6, BR[k][0], 'p', '0000FF'); m.put(ws, r, 7, BR[k][1], 'p', '0000FF'); m.put(ws, r, 8, STAGE[k]); m.put(ws, r, 9, BR[k][2])
    r += 1; m.put(ws, r, 1, 'Source: '+BIO+'. The weighted column is the one to compare with base rates. Rows for CAR-T, siRNA and gene therapy rest on small samples.', italic=True)
    # C. programme facts
    r += 2; m.sec(ws, r, 'C. Peak sales if approved, launch year and peak profit share', 9); r += 1; m.head(ws, r, ['Programme', *[f'{n} peak sales' for n in CASES], 'Weighted', 'Base launch', 'Base CRSP share', 'Base exclusivity ends', 'What the peak means', 'Base peak in 2026 dollars'])
    r += 1; m.put(ws, r, 1, 'Casgevy (Vertex sales)')
    for j, n in enumerate(CASES): m.put(ws, r, 2+j, f"=MAX(rNPV_{n}!{yc(Y0)}{RC['sales']}:{yc(YN)}{RC['sales']})", 'm0')
    m.put(ws, r, 5, wavg([f'{x}{r}' for x in 'BCD']), 'm0'); m.put(ws, r, 6, 'on sale'); m.put(ws, r, 7, f"=Base!$D${m.sr['cg_sh']}", 'p'); m.put(ws, r, 8, 2035, 'i', '0000FF'); m.put(ws, r, 9, 'US biologic exclusivity runs 12 years from December 2023; sales decline from 2037 in the model'); m.cgpk = r; real = lambda q: f"=SUMPRODUCT(MAX(rNPV_Base!{yc(Y0)}{q}:{yc(YN)}{q}/rNPV_Base!{yc(Y0)}{R0+3}:{yc(YN)}{R0+3}))"; m.put(ws, r, 10, real(RC['sales']), 'm0')
    for k, nm, _ in PROG:
        r += 1; m.put(ws, r, 1, nm)
        for j, n in enumerate(CASES): m.put(ws, r, 2+j, f"=MAX(rNPV_{n}!{yc(Y0)}{RP[k]['usales']}:{yc(YN)}{RP[k]['usales']})", 'm0')
        m.put(ws, r, 5, wavg([f'{x}{r}' for x in 'BCD']), 'm0'); m.put(ws, r, 6, f"=Base!$D${m.sr[k+'_launch']}", 'i'); m.put(ws, r, 7, f"=Base!$D${m.sr[k+'_econ']}", 'p'); m.put(ws, r, 8, f"=F{r}+Base!$D${m.sr[k+'_ex']}", 'i'); m.put(ws, r, 9, f"=TEXT(1000*Base!$D${m.sr[k+'_pop']}*Base!$D${m.sr[k+'_pen']},\"#,##0\")&\" US patients a year at peak\""); m.put(ws, r, 10, real(RP[k]['usales']), 'm0')
    # D. the two failed trials
    r += 2; m.sec(ws, r, 'D. What the milvexian and pelacarsen results took away (base case)', 9); r += 1; m.head(ws, r, ['Item', 'Today', 'Before the news', 'Difference US$ m', 'Per share', '', '', '', 'How it is measured'])
    B = 'rNPV_Base!'; s_ = lambda k: f"Base!$D${m.sr[k]}"
    up = lambda k: f"({B}C{RP[k]['rev']}*(1-{s_(k+'_vc')}-{s_('sellv')})*(1-{s_('tax_rate')}))"
    r += 1; m.put(ws, r, 1, 'CTX611 value: stroke market counted in full, 55% chance of reaching Phase 3'); m.put(ws, r, 2, f'={B}C{SR["fxi"]}', 'm0'); dv = f"({B}C{RP['fxi']['dev']}+{B}C{RP['fxi']['mile']}-{B}C{RP['fxi']['tax']}*0)"
    m.put(ws, r, 3, f"={B}C{RP['fxi']['raw']}+{up('fxi')}*(2800/{s_('fxi_pop')}*0.55/{s_('fxi_p1')}-1)-({B}C{RP['fxi']['comm']}-{s_('sellv')}*{B}C{RP['fxi']['rev']})*(0.55/{s_('fxi_p1')}-1)-{dv}*(0.55/{s_('fxi_p1')}-1)*0.6", 'm0'); m.put(ws, r, 4, f'=B{r}-C{r}', 'm0'); m.put(ws, r, 5, f'=D{r}/{B}$C${R_PSX}', 'px'); m.put(ws, r, 9, 'Milvexian failed in 12,523 stroke patients on 14 December 2026. About 60% of CTX611 development cost depends on reaching Phase 3'); m.mil = r
    r += 1; m.put(ws, r, 1, 'CTX321 value: 25% chance of reaching Phase 3, 55% Phase 3 success, three times the patients'); m.put(ws, r, 2, f'={B}C{SR["lpa"]}', 'm0'); kk = f"(0.25*0.55/({s_('lpa_p1')}*{s_('lpa_p2')}))"
    m.put(ws, r, 3, f"={B}C{RP['lpa']['raw']}+{up('lpa')}*(3*{kk}-1)-({B}C{RP['lpa']['comm']}-{s_('sellv')}*{B}C{RP['lpa']['rev']})*({kk}-1)-{B}C{RP['lpa']['dev']}*(0.25/{s_('lpa_p1')}-1)*0.5", 'm0'); m.put(ws, r, 4, f'=B{r}-C{r}', 'm0'); m.put(ws, r, 5, f'=D{r}/{B}$C${R_PSX}', 'px'); m.put(ws, r, 9, 'Pelacarsen cut Lp(a) 78% with no benefit in 8,323 patients')
    r += 1; m.put(ws, r, 1, 'Casgevy value if CRSP could swap its 40% share for the royalty from 2028'); m.put(ws, r, 2, f'={B}C{SR["casg"]}', 'm0'); rg_ = lambda q: f"{B}${yc(Y0)}${q}:${yc(YN)}${q}"
    m.put(ws, r, 3, f"=B{r}+SUMPRODUCT(({rg_(R0)}>=2028)*{rg_(RDF)}*({s_('cg_or')}*{rg_(RC['sales'])}*(1-{s_('tax_rate')})-{rg_(RC['cf'])}))", 'm0'); m.put(ws, r, 4, f'=C{r}-B{r}', 'm0'); m.put(ws, r, 5, f'=D{r}/{B}$C${R_PSX}', 'px'); m.put(ws, r, 9, 'Third column = value after the swap. Not in any value above. The contract allows an opt-out for each product "after [***]": the trigger and every royalty rate are blacked out'); m.opt = r
    # E. discount rate
    r += 2; m.sec(ws, r, 'E. Value per share at other discount rates (platform allowance, cash, closing date and value after 2050 held constant)', 9); r += 1; m.head(ws, r, ['Discount rate', *CASES, 'Weighted'])
    o1 = int(m.named['opt_n'].split('$')[2].split(':')[0]); N_ = f"({m.named['sh_basic']}+Shares!$B${o1+1})"; args = (N_, f'Shares!$B${o1}', f'Shares!$C${o1}', m.named['cv_p'].split(':')[0], m.named['cv_k'].split(':')[0], m.named['cv_n'].split(':')[0]); m.vargs = args
    for d in (.08, .09, .10, .11, .12, .13, .14):
        r += 1; m.put(ws, r, 1, d, 'p', '0000FF')
        for j, n in enumerate(CASES):
            t = f'rNPV_{n}!'; x = lambda q: f'{t}${yc(Y0)}${q}:${yc(YN)}${q}'; E = f"(SUMPRODUCT({x(RK['eff'])},(1+$A{r})^(-{x(RT)}))+{t}$C${SR['plat']}+{t}$C${R_CASH})"; m.put(ws, r, 2+j, f'=MAX(0.01,{value_ps(E, *args)})', 'px')
        m.put(ws, r, 5, wavg([f'{x}{r}' for x in 'BCD']), 'px')
        m.dr = getattr(m, 'dr', {}); m.dr[d] = r
        if d == .11: m.checks.append(('rNPV discount-rate table ties to the base case at 11%', f"=OR(ABS(rNPV!C{r}-rNPV!C{rv})<0.02,ABS(Base!$D${m.sr['wacc']}-0.11)>0.00001)"))
    r += 2; m.sec(ws, r, 'F. The best pipeline outcome inside the bull case: CTX310, CTX611 and both zugo-cel uses all approved', 9); U = 'rNPV_Bull!'; u_ = lambda k: f"Bull!$D${m.sr[k]}"; r0_ = r
    for k, nm, _ in PROG[:4]:
        r += 1; q = RP[k]; pp = f"({u_(k+'_p1')}*{u_(k+'_p2')}*{u_(k+'_p3')})"; m.put(ws, r, 1, 'Extra value if approved for certain: '+nm); m.put(ws, r, 2, f"=({U}C{q['rev']}-{U}C{q['cogs']}-{U}C{q['comm']})*(1-{u_('tax_rate')})*(1/{pp}-1)-{U}C{q['dev']}*(1/{u_(k+'_p1')}-1)", 'm0')
    r += 1; m.put(ws, r, 1, 'Value per share in that outcome', bold=True); m.put(ws, r, 2, f"={value_ps(f'({U}$C${R_OPS}+{U}$C${R_CASH}+SUM(B{r0_+1}:B{r-1}))', *args)}", 'px', bold=True); m.tail = r
    r += 1; m.put(ws, r, 1, 'Chance of it that the bull case already counts, so it is not added again'); m.put(ws, r, 2, '='+'*'.join(f"{u_(k+'_'+x)}" for k, *_ in PROG[:4] for x in ('p1', 'p2', 'p3')), '0.0%', bold=True); m.tail5 = r
    r += 2; m.sec(ws, r, 'G. Cross-checks on the value: simple sums', 9); r += 1; m.head(ws, r, ['Per share, US$', *CASES, 'Weighted'])
    def sumrow(lab, fn, key):
        nonlocal r
        r += 1; m.put(ws, r, 1, lab)
        for j, n in enumerate(CASES): m.put(ws, r, 2+j, fn(n), 'px')
        m.put(ws, r, 5, wavg([f'{x}{r}' for x in 'BCD']), 'px'); setattr(m, key, r)
    sumrow('Cash less convertible notes, nothing else', lambda n: f"={value_ps(f'(rNPV_{n}!$C${R_CASH})', *args)}", 'g1')
    sumrow('Plus the gross parts, with every company-level cost gone (not achievable: the same people run the trials)', lambda n: f"={value_ps(f'(rNPV_{n}!$C${R_CASH}+SUM(rNPV_{n}!$C$6:$C${SR["lic"]}))', *args)}", 'g2')
    sumrow('If a buyer removed half of research, overhead and stock comp', lambda n: f"={value_ps(f'(rNPV_{n}!$C${R_OPS}+rNPV_{n}!$C${R_CASH}-0.5*SUM(rNPV_{n}!$C${SR["urd"]}:$C${SR["sbc"]}))', *args)}", 'g4')
    nt = f"(-PV(0.08,(DATE(2031,3,1)-{m.G['valdate']})/365,{args[3]}*0.017308,{args[3]}))"; sumrow('If the notes were deducted at what they are worth at an 8% rate, not at face value', lambda n: f"={value_ps(f'(rNPV_{n}!$C${R_OPS}+rNPV_{n}!$C${R_CASH}+{args[3]}-{nt})', *args)}", 'g5')
    r += 1; m.put(ws, r, 1, 'Bear case, company wound up at the end of FY28: cash less notes, leases (192.9) and 50 of closing costs, discounted'); m.gw = r; y2 = L(m.col['fy', 2])
    m.put(ws, r, 2, f"=(Bear!{y2}{m.pos['cash']}-{args[3]}-192.9-50)/Bear!{y2}{m.pos['sh']}/(1+Bear!$D${m.sr['wacc']})^((Bear!{y2}$5-{m.G['valdate']})/365)", 'px'); m.put(ws, r, 9, 'Not used in the bear value. Shows what a board that stops early could still hand back')
    r += 1; m.put(ws, r, 1, 'Enterprise value of Intellia (NTLA) or Beam (BEAM) in place of my value of the business'); m.g3 = r; m.put(ws, r, 5, 'CRSP leases of 192.9 taken off: the vendor counts leases as debt', italic=True)
    for j, tk in enumerate(('NTLA', 'BEAM')):
        ev = next(p[2] for p in m.c['peers'] if p[1] == tk); m.put(ws, r, 6+j, ev, 'm0', '0000FF'); m.put(ws, r, 2+j, f"={value_ps(f'(rNPV_Base!$C${R_CASH}+{L(6+j)}{r}-192.9)', *args)}", 'px')
    m.put(ws, r, 9, 'First figure: Intellia. Second: Beam. Enterprise values from the Comps tab source')
    r += 2; m.sec(ws, r, 'H. Whole-model reruns: one change at a time (typed in from sensitivity.py, which rebuilds this workbook for each)', 9); r += 1; m.head(ws, r, ['Value per share, US$', *CASES, 'Weighted', 'Change in weighted']); m.rr = {}; rb = r+1
    for k, lab, v in RERUN:
        r += 1; m.rr[k] = r; m.put(ws, r, 1, lab)
        for j in range(3): m.put(ws, r, 2+j, v[j], 'px', '0000FF')
        m.put(ws, r, 5, wavg([f'{x}{r}' for x in 'BCD']), 'px', bold=True); m.put(ws, r, 6, f'=E{r}-E{rb}', 'px')
    if RERUN and not TEST: m.checks.append(('Reruns are current: their unchanged run equals the model', f'=ABS(rNPV!E{rb}-rNPV!E{rv})<0.02'))
    rs, rn = m.rr.get('swap'), m.rr.get('now')
    if rs: r += 1; m.put(ws, r, 1, 'Royalty swap, if CRSP held the right and used it only where it helps: added to weighted value'); m.put(ws, r, 6, '='+'+'.join(f'{w}*MAX(0,{x}{rs}-{x}{rn})' for w, x in zip(Wt, 'BCD')), 'px'); m.swg = r
    r += 2; m.sec(ws, r, 'I. Casgevy cost against sales, whole programme (cost inferred from the CRSP charge: charge / 0.4 + sales)', 9); r += 1; Q_ = [e for e in sorted(m.c['hist']['Q']) if '2025-03-31' <= e <= '2026-09-30']; m.head(ws, r, ['US$ m', *Q_]); f0 = r+1
    for lab, key in (('Casgevy sales', 'k_cs'), ('Total programme cost', 'k_cc')):
        r += 1; m.put(ws, r, 1, lab)
        for j, e in enumerate(Q_): m.put(ws, r, 2+j, m.c['hist']['Q'][e][key], 'm', '0000FF')
    xs, ys = f'$B${f0}:$H${f0}', f'$B${f0+1}:$H${f0+1}'
    for lab, k, fm, ft in (('Extra cost for each extra 1.00 of sales', 'slope', f'=SLOPE({ys},{xs})', '0.00'), ('Fixed cost a quarter in that fit', 'icpt', f'=INTERCEPT({ys},{xs})', 'm'), ('Standard error of the first figure', 'se', f'=STEYX({ys},{xs})/SQRT(DEVSQ({xs}))', '0.00'), ('Correlation of sales with time: too high to separate growth in sales from the factory build-out', 'cor', f'=CORREL({xs},{{1,2,3,4,5,6,7}})', '0.00')): r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 2, fm, ft, bold=True); setattr(m, 'ft_'+k, r)
    ws.column_dimensions['A'].width = 74; ws.column_dimensions['J'].width = 16
    for c, w in zip('BCDEFGHI', (13, 15, 15, 13, 14, 14, 18, 16)): ws.column_dimensions[c].width = w
    ws.freeze_panes = 'B4'

def reverse_tab(m, ws):
    """What today's price needs, base case."""
    m.title('ReverseRNPV', 'What must be true for today\'s price to be fair? (base case as the starting point)', 'The ReverseDCF tab solves for revenue growth. That says little for a company with almost no revenue, so this tab asks which probabilities or peak sales the price needs.')
    B = 'rNPV_Base!'; s_ = lambda k: f"Base!$D${m.sr[k]}"; w = s_('wacc'); r = 4; m.sec(ws, r, 'A. The gap', 6); X = {}
    def ln(k, lab, f, fmt='m0', why='', bold=False):
        nonlocal r; r += 1; m.put(ws, r, 1, lab, bold=bold); m.put(ws, r, 2, f, fmt, bold=bold); m.put(ws, r, 3, why, italic=True); X[k] = f'$B${r}'
    ln('cap', 'Diluted market value at today\'s price', f"={m.named['mktcap']}"); ln('cv', 'Plus convertible notes (debt at this price)', f"=IF({m.G['price']}>{m.vargs[4]},0,{m.vargs[3]})"); ln('cash', 'Less cash and securities', f'={B}C{R_CASH}')
    ln('need', 'Price of the business', f"={X['cap']}+{X['cv']}-{X['cash']}", bold=True); ln('ops', 'My base value of the business', f'={B}C{R_OPS}'); ln('gap', 'Gap to close', f"={X['need']}-{X['ops']}", bold=True, why='Positive = the price needs more than my base case')
    ln('ovh', 'For reference: research, overhead, stock comp, tax and capital costs in base', f"=-SUM({B}C{SR['urd']}:C{SR['capwc']})", why='These must be paid before shareholders see anything'); ln('gross', 'So Casgevy, pipeline, licences and platform must be worth together', f"={X['need']}+{X['ovh']}")
    ln('gross0', 'My base value of the same', f"={X['ops']}+{X['ovh']}"); ln('mult', 'Multiple needed', f"={X['gross']}/{X['gross0']}", 'x')
    r += 2; m.sec(ws, r, 'B. Pipeline only: Casgevy stays at my base case', 6); r += 1; m.head(ws, r, ['Programme', 'PV of profits after launch', 'PV of selling cost, fixed part', 'My chance of approval', 'Chance the price needs', 'Base rate from Phase 2']); b0 = r+1
    for k, nm, _ in PROG:
        r += 1; q = RP[k]; m.put(ws, r, 1, nm); m.put(ws, r, 2, f"=({B}C{q['rev']}-{B}C{q['cogs']}-{B}C{q['comm']})*(1-{s_('tax_rate')})", 'm0'); m.put(ws, r, 3, f"=({B}C{q['comm']}-{s_('sellv')}*{B}C{q['rev']})*(1-{s_('tax_rate')})", 'm0'); m.put(ws, r, 4, f'=rNPV!C{m.br[k]}', 'p'); m.put(ws, r, 6, f'=rNPV!G{m.br[k]}', 'p')
    b1 = r; r += 1; m.put(ws, r, 1, 'Total', bold=True); m.put(ws, r, 2, f'=SUM(B{b0}:B{b1})', 'm0', bold=True); m.put(ws, r, 3, f'=SUM(C{b0}:C{b1})', 'm0', bold=True); tr = r; ln('sg', 'Cost avoided by not starting Phase 3 where it loses money (must be paid again if odds rise)', '='+'+'.join(f"{B}C{RP[k]['cf']}-{B}C{RP[k]['raw']}" for k, *_ in PROG), 'm0')
    ln('kp', 'Every chance of approval must be multiplied by', f"=1+({X['gap']}+{X['sg']})/B{tr}", 'x', 'Trial costs held constant', True); ln('ks', 'Or every peak sales figure must be multiplied by', f"=1+({X['gap']}+{X['sg']})/(B{tr}+C{tr})", 'x', 'Chances unchanged; fixed selling cost and trial cost held constant', True)
    for i in range(b0, b1+1): m.put(ws, i, 5, f"=IF(D{i}*{X['kp']}>1,\"over 100%\",D{i}*{X['kp']})", 'p')
    r += 2; m.sec(ws, r, 'C. Casgevy only: pipeline stays at my base case', 9); r += 1; q = RC; x = lambda k: f"{B}${yc(Y0+1)}${q[k]}:${yc(YN)}${q[k]}"; df = f"{B}${yc(Y0+1)}${RDF}:${yc(YN)}${RDF}"
    m.head(ws, r, ['Multiple of my base Casgevy sales in every year', 'Value of CRSP share, US$ m', 'Peak sales, US$ m', 'Peak infusions a year (about)', 'Value per share']); c0 = r+1
    def cg(M): return f"(SUMPRODUCT({df}*{s_('cg_sh')}*({M}*{x('sales')}*(1-{s_('cg_var')})-{x('fix')}*(1+0.25*({M}-1)))*(1-{s_('tax_rate')}*({M}*{x('sales')}*(1-{s_('cg_var')})-{x('fix')}*(1+0.25*({M}-1))>0)))+{B}{yc(Y0)}{q['cf']}-(1-{s_('tax_rate')})*SUMPRODUCT({df},{x('repay')}))"
    E = lambda d: f"({B}$C${R_OPS}+{B}$C${R_CASH}+({d}))"
    for i in range(17):
        r += 1; m.put(ws, r, 1, 1+i*.5, 'x', '0000FF'); m.put(ws, r, 2, '='+cg(f'$A{r}'), 'm0'); m.put(ws, r, 3, f'=A{r}*rNPV!$C${m.cgpk}', 'm0'); m.put(ws, r, 4, f"=C{r}/Base!{L(m.col['fy',7])}{m.pos['cg_px']}", 'n0'); m.put(ws, r, 5, f"=MAX(0.01,{value_ps(E(f'B{r}-B${c0}'), *m.vargs)})", 'px')
    c1 = r; m.put(ws, r+1, 1, 'Fixed programme cost rises by a quarter of the rise in sales. Deferred cost repaid on the base timetable.', italic=True); r += 1
    mt = f"MATCH({m.G['price']},$E${c0}:$E${c1},1)"; ln('kc', 'Casgevy sales multiple that supports today\'s price', f"=IFERROR(INDEX($A${c0}:$A${c1},{mt})+({m.G['price']}-INDEX($E${c0}:$E${c1},{mt}))/(INDEX($E${c0}:$E${c1},{mt}+1)-INDEX($E${c0}:$E${c1},{mt}))*0.5,\"above 9x\")", 'x', '', True); ln('kcs', 'Which means peak Casgevy sales of about, US$ m', f"=IFERROR({X['kc']}*rNPV!$C${m.cgpk},\"above range\")", 'm0', '3Q26 sales were 99.2, or about 397 a year', True)
    r += 2; m.sec(ws, r, 'D. Both together: value per share', 9); r += 1; m.put(ws, r, 1, 'Casgevy sales multiple (down), multiple of every pipeline chance of approval (across)', italic=True); h = r
    for j, v in enumerate((1, 1.5, 2, 2.5, 3, 4)): m.put(ws, r, 2+j, v, 'x', '0000FF', bold=True)
    for i, v in enumerate((1, 1.5, 2, 2.5, 3, 4)):
        r += 1; m.put(ws, r, 1, v, 'x', '0000FF', bold=True)
        for j in range(6): m.put(ws, r, 2+j, f"=MAX(0.01,{value_ps(E(f'{cg(f'$A{r}')}-$B${c0}+MAX(0,({L(2+j)}${h}-1)*$B${tr}-{X["sg"]})'), *m.vargs)})", 'px')
    m.mix = (h+3, h+1)
    m.checks.append(('Reverse tab: multiple of 1.0x returns the base value', f"=ABS(ReverseRNPV!B{h+1}-{B}C{R_PS})<0.02")); m.checks.append(('Reverse tab: Casgevy recomputed at 1.0x is close to the main calculation', f"=ABS(ReverseRNPV!B{c0}-{B}C{SR['casg']})<25"))
    m.put(ws, r+2, 1, 'Multiplying an 18% chance by 3 gives 54%. For comparison, the best industry base rate from Phase 1 is 23.9% (blood diseases).', italic=True)
    ws.column_dimensions['A'].width = 80
    for c in 'BCDEFGH': ws.column_dimensions[c].width = 19
    for n in CASES:
        s = m.sheets[n]
        for k, a in (('x_need', X['need']), ('x_kp', X['kp']), ('x_ks', X['ks']), ('x_kc', X['kc']), ('x_kcs', X['kcs']), ('x_mult', X['mult']), ('x_ovh', X['ovh']), *[(f'w_p_{k}', f'rNPV!$E${m.br[k]}') for k, *_ in PROG], *[(f'w_pk_{k}', f'rNPV!$C${m.cgpk+1+i}') for i, (k, *_) in enumerate(PROG)], ('x_wt', f"rNPV!$E${m.br['c310']}"), ('x_mil', f'rNPV!$D${m.mil}'), ('x_opt', f'rNPV!$E${m.opt}'), ('x_tail', f'rNPV!$B${m.tail}'), ('x_tailp', f'rNPV!$B${m.tail5}'), ('x_half', f'rNPV!$E${m.g4}'), ('x_note', f'rNPV!$E${m.g5}'), ('x_slope', f'rNPV!$B${m.ft_slope}'), ('x_se', f'rNPV!$B${m.ft_se}'), *([('x_swg', f'rNPV!$F${m.swg}')] if RERUN else []), ('x_cgr', f'rNPV!$J${m.cgpk}'), ('x_sg', X['sg']), *[(f't_{k}', f'rNPV!$E${m.rr[k]}') for k, *_ in RERUN], *[(f'r_{k}', f'rNPV!$J${m.cgpk+1+i}') for i, (k, *_) in enumerate(PROG)], ('x_wind', f'rNPV!$B${m.gw}'), ('x_d9', f'rNPV!$E${m.dr[.09]}'), ('x_d13', f'rNPV!$E${m.dr[.13]}'), ('x_mix', f'$G${m.mix[0]}'), ('x_cg2', f'$B${m.mix[0]}-$B${m.mix[1]}'), ('x_g1', f'rNPV!$C${m.g1}'), ('x_g2', f'rNPV!$C${m.g2}'), ('x_g2w', f'rNPV!$E${m.g2}'), ('x_ntla', f'rNPV!$B${m.g3}'), ('x_beam', f'rNPV!$C${m.g3}')):
            for y in range(m.Y): s.cell(m.pos[k], m.col['fy', y]).value = None
            m.put(s, m.pos[k], m.col['fy', 0], f"={a}" if '!' in a else '=ReverseRNPV!'+a.replace('-$', '-ReverseRNPV!$'), 'n2')

def runway(m, ws):
    m.title('Runway', 'Cash, the 2031 notes and the next share sale', 'Cash in the scenario sheets already includes the planned raise. The lines here take raises out, to show when the company needs money.')
    r = 3; X = {}; ys = list(range(m.Y))
    for n in CASES:
        r += 1; m.head(ws, r, [f'{n} case, US$ m']+[m.fyl[y] for y in ys]); R = {}
        def ln(k, lab, f, fmt='m0', bold=False):
            nonlocal r; r += 1; R[k] = r; m.put(ws, r, 1, lab, bold=bold)
            for y in ys:
                v = f(y, L(2+y), L(1+y))
                if v is not None: m.put(ws, r, 2+y, v, fmt, bold=bold)
        g = lambda k, y: m.ref(n, k, 'fy', y)
        ln('cash', 'Cash and securities, year end (with raises)', lambda y, c, p: '='+g('cash', y)); ln('ra', 'Shares sold for cash in the year', lambda y, c, p: f"={g('raise_s', y)}+{g('raise_x', y)}"); ln('cum', 'Raised so far', lambda y, c, p: f"={c}{R['ra']}"+(f"+{p}{r}" if y else ''))
        ln('nora', 'Cash if no shares are sold', lambda y, c, p: f"={c}{R['cash']}-{c}{R['cum']}", bold=True); ln('fcf', 'Free cash flow', lambda y, c, p: '='+g('fcf', y)); ln('rep', 'Convertible notes repaid in cash', lambda y, c, p: f"={g('repay_cv', y)}")
        ln('yrs', 'Years of next year\'s spending covered, after setting aside the notes', lambda y, c, p: None if y == m.Y-1 else f"=IF({L(3+y)}{R['fcf']}<0,MAX(0,({c}{R['nora']}-{g('debt', y)})/-{L(3+y)}{R['fcf']}),99)", '0.0')
        ln('all3', 'Extra yearly cost if every Phase 3 goes ahead', lambda y, c, p: f"=rNPV_{n}!{yc(Y0+y)}{RK['ptx']}-"+'-'.join(f"rNPV_{n}!{yc(Y0+y)}{RP[k]['dev']}" for k, *_ in PROG) if y else None)
        r += 1; m.put(ws, r, 1, 'First year end with less than two years of spending after the notes', bold=True); m.put(ws, r, 2, f"=IFERROR(INDEX($B$4:${L(1+m.Y)}$4,MATCH(TRUE,INDEX($B${R['yrs']}:${L(m.Y)}${R['yrs']}<2,0),0)),\"not reached\")", bold=True); X[n] = r
        r += 1; m.put(ws, r, 1, 'First year end below zero with no raise', bold=True); m.put(ws, r, 2, f"=IFERROR(INDEX($B$4:${L(1+m.Y)}$4,MATCH(TRUE,INDEX($B${R['nora']}:${L(1+m.Y)}${R['nora']}<0,0),0)),\"not reached\")", bold=True); r += 1
    r += 1; m.sec(ws, r, 'What a raise costs holders', 8); r += 1; m.head(ws, r, ['Raise, US$ m', 'Sale price', 'New shares (m)', 'Share count growth', 'Base value per share before', 'Base value per share after', 'Change']); 
    for amt in (400, 700):
        for f in (.7, 1, 1.5):
            r += 1; m.put(ws, r, 1, amt, 'm0', '0000FF'); m.put(ws, r, 2, f"={f}*{m.G['price']}", 'px'); m.put(ws, r, 3, f'=A{r}/B{r}', 'm'); m.put(ws, r, 4, f'=C{r}/rNPV_Base!C{R_PSX}', 'p'); m.put(ws, r, 5, f'=rNPV_Base!C{R_PS}', 'px'); m.put(ws, r, 6, f'=(E{r}*rNPV_Base!C{R_PSX}+A{r}*0.95)/(rNPV_Base!C{R_PSX}+C{r})', 'px'); m.put(ws, r, 7, f'=F{r}/E{r}-1', 'p')
    r += 1; m.put(ws, r, 1, 'Selling shares above my value helps remaining holders; selling below it hurts them. 5% fee and discount assumed. The company can sell up to 557.2 through its existing at-the-market programme.', italic=True)
    ws.column_dimensions['A'].width = 66
    for j in range(2, 14): ws.column_dimensions[L(j)].width = 13
    ws.freeze_panes = 'B4'

def custom(m, si): return f'=rNPV_{CASES[si]}!$C${R_PS}'

def history():
    H, src = standard('CRSP')
    for fr in 'AQ':
        for e, o in H[fr].items(): o.update({f'seg_{k}': 0.0 for k, _ in SEGS}); o['seg_lic'] = o['rev']
    cg = {'2024-12-31': (8.0, 10.4), '2025-03-31': (14.2, 57.5), '2025-06-30': (30.4, 45.2), '2025-09-30': (16.9, 57.1), '2025-12-31': (54.3, 53.7), '2026-03-31': (42.9, 45.9), '2026-06-30': (76.4, 40.3), '2026-09-30': (99.2, 41.3)}
    for e, (s, c) in cg.items(): H['Q'][e].update(k_cs=s, k_ce=c, k_cc=c/.4+s)
    H['Q']['2024-09-30'].update(k_cs=2.0)
    for e, s, c in (('2024-12-31', 10.0, 120.7), ('2025-12-31', 115.8, 213.5)): H['A'][e].update(k_cs=s, k_ce=c, k_cc=c/.4+s)
    H['A'] = {e: v for e, v in H['A'].items() if e >= '2022'}; H['Q'] = {e: v for e, v in H['Q'].items() if e >= '2024-09-30'}
    src = [s for s in src if (s[1] == 'A' and s[2] >= '2022') or (s[1] == 'Q' and s[2] >= '2024-09-30')]
    for r in csv.reader(open(P/'facts.csv')):
        if r[0] != 'id': src.append((r[1], '', r[4], r[2]+' '+r[3], 'facts.csv row '+r[0], r[5], r[6], '2026-12-24'))
    return H, src

def extra_charts():
    """Adds two company charts to the standard set each time the build draws charts. Wraps charts.run in memory, for CRSP only."""
    ch = sys.modules.get('charts')
    if ch is None or getattr(ch, '_crsp', False): return
    base = ch.run; ch._crsp = True
    def run(t):
        base(t)
        if t == 'CRSP': draw(ch)
    ch.run = run
def draw(ch):
    import json; plt = ch.plt; r = json.loads((P/'results.json').read_text()); out = P.parents[1]/'charts'; C = ch.C; N = r['shares']; B = r['rows']; f0 = r['fyl'][0]
    parts = [('Cash less convertible', None), ('Casgevy', ['casg']), ('CTX310', ['c310']), ('CTX611', ['fxi']), ('Zugo-cel', ['zon', 'zai']), ('CTX340, 460, 321', ['c340', 'c460', 'lpa']), ('Platform, licences,\nafter 2050', ['plat', 'lic', 'after']), ('Research not in\na programme', ['urd']), ('Overhead, stock\ncomp, tax, other', ['gna', 'sbc', 'taxo', 'capwc'])]
    b = B['Base']; v = [b['cash'][list(b['cash'])[3]] if False else r['hist']['Q']['Cash, restricted cash and marketable securities']['2026-09-30']+b['v_debt'][f0]]+[sum(b['v_'+k][f0] for k in ks) for _, ks in parts[1:]]; v = [x/N for x in v]
    f, a = plt.subplots(figsize=(7.6, 3.3)); cum = 0; labs = [p[0] for p in parts]+['Value per share', 'Price today']
    for i, x in enumerate(v): a.bar(i, abs(x), bottom=min(cum, cum+x), color=C[0] if x >= 0 else C[1], width=.62); a.text(i, max(cum, cum+x)+.4, f'{x:+.1f}', ha='center', fontsize=8); cum += x
    a.bar(len(v), cum, color=ch.CASE['Base'], width=.62); a.text(len(v), cum+.4, f'${cum:.1f}', ha='center', fontsize=8.5); a.bar(len(v)+1, r['price'], color='#7f8fa6', width=.62); a.text(len(v)+1, r['price']+.4, f"${r['price']:.1f}", ha='center', fontsize=8.5)
    a.set_xticks(range(len(labs))); a.set_xticklabels(labs, fontsize=7, rotation=28, ha='right'); a.set_title('Base case value per share, part by part (US$)'); a.grid(axis='x', visible=False); a.axhline(0, color='#999', lw=.8); a.set_ylim(top=max(r['price'], cum, max(v)+2)*1.15); f.tight_layout(); plt.savefig(out/'parts.png'); plt.close()
    f, a = plt.subplots(figsize=(7.2, 3.1)); ys = r['fyl'][1:]
    for c in ('Bear', 'Base', 'Bull'): a.plot(ys, [B[c]['cg_sales'][y] for y in ys], color=ch.CASE[c], label=f'{c}: sales')
    be = [b['cg_fix'][y]/(1-b['const']['cg_var']) for y in ys]; a.plot(ys, be, color=ch.INK, ls='--', lw=1.2, label='Base: sales needed to break even'); a.legend(fontsize=8, loc='upper left'); a.set_ylim(bottom=0); a.set_title('Casgevy sales booked by Vertex, and the breakeven line (US$ m)'); plt.savefig(out/'casgevy.png'); plt.close()
    f, a = plt.subplots(figsize=(7.4, 3.2)); bot = [0.0]*len(r['fyl']); xs = r['fyl']      # replaces the standard revenue chart, whose legend covers the 2023 bar
    for i, (k, lab) in enumerate(SEGS):
        if not any(b['rev_'+k].get(y, 0) > .05 for y in xs): continue
        v = [b['rev_'+k].get(y, 0) for y in xs]; a.bar(xs, v, bottom=bot, color=C[i % len(C)], label=lab, width=.68, edgecolor='white', linewidth=.8); bot = [p+q for p, q in zip(bot, v)]
    for x, v in zip(xs, bot): a.text(x, v+max(bot)*.012, f'{v:,.0f}', ha='center', fontsize=7.5)
    a.legend(loc='upper left', fontsize=8); a.grid(axis='x', visible=False); a.set_title('CRSP revenue in the base case, chance-weighted (US$ m)'); plt.savefig(out/'revenue.png'); plt.close()

def config():
    extra_charts(); H, src = history(); q = H['Q']['2026-09-30']; date, price = market.close('CRSP')
    B = lambda be, ba, bu: {'Bear': be, 'Base': ba, 'Bull': bu}; ser = []
    def s(k, lab, u, f, v, why, source=JUDG, *seed): ser.append((k, lab, u, f, v, why, source, *seed))
    # ---- Casgevy
    s('cg_init', 'Casgevy: patients started in the year (FY26 column = full year)', '#', 'n0', B([450, 450, 420, 390, 360, 340, 320, 300, 280, 260, 240], [455, 540, 640, 740, 830, 900, 950, 980, 990, 980, 950], [460, 620, 850, 1100, 1400, 1700, 2000, 2200, 2350, 2400, 2400]),
      ['Beam\'s rival is approved in 2027-28 with an easier process and takes new patients; Gulf orders run off', '301 started in 2025 and about 340 in the first nine months of 2026, steady at a little over 100 a quarter. Growth from new ages and Gulf and European access, then a plateau near 1,000. Sales jump in 2027 because more than 750 have started and only about 200 are infused: the queue is already there. About 5,800 people infused by 2036, or 16% of the 37,000 eligible in North America and Europe', 'Gentler preparation arrives by 2030 (company goal) and doubles demand. About 11,900 infused by 2036, or 20% of the 60,000 eligible worldwide'], VCALL, 301)
    s('cg_px', 'Casgevy: revenue per infusion', '$m', 'n2', B([1.71]+[1.70]*10, [1.71]+[round(1.70*1.02**i, 3) for i in range(10)], [1.71]+[round(1.72*1.02**i, 3) for i in range(10)]), ['Flat, so it falls 2% a year after inflation: rivals and outcome rebates', '1.81 in 2025 and 1.71 in 9M26, against a US list price of 2.2. From 2028 it rises 2% a year, the same rate as every pipeline drug. It stays below today\'s list price until after 2036', 'As base, with a little more of the mix in the US'], 'data/research.md section L (my division of sales by infusions)')
    s('cg_fix', 'Casgevy: fixed programme cost, 100% basis (FY26 column = fourth quarter)', '$m', 'm', B([150, 600, 535, 435, 340, 270, 225, 190, 165, 145, 130], [155, 620, 590, 550, 505, 465, 430, 405, 390, 380, 375], [160, 650, 670, 680, 680, 670, 660, 650, 640, 630, 620]),
      ['Both owners cut until the losses end', 'Total cost implied by CRSP\'s charge was 725 over the last four quarters and 202 in 3Q26. Less 40% of sales leaves 155 a quarter in the last two quarters, or about 620 a year. Both companies say they are building factories ahead of demand. Falls as launch, children\'s trials and factory start-up finish, to a little under a third of sales. That leaves a programme margin near 30%. Vertex gives no figure', 'A real success: today\'s spending already pays for factories built ahead of demand, so growth shows up in variable cost. Fixed cost falls to about a sixth of sales and the programme margin reaches about 50%'], Q3+' ; '+V3Q)
    # ---- company level
    s('lic_d', 'Licence milestones, royalties and grants, risk-weighted (FY26 = fourth quarter)', '$m', 'm', B([.4]+[2]*10, [.4, 6, 8, 12, 12, 12, 12, 12, 12, 10, 10], [.4, 15, 25, 30, 30, 30, 30, 30, 30, 25, 25]), ['Grants only', 'Up to 2,130 is possible on paper (125 on diabetes, 410 on each of three targets, 775 on two muscle diseases). Vertex has just dropped one option. I count about 5%. 12.3 of the 12.7 booked in 3Q26 was a one-time release', 'About 13% of the paper total'], TENK)
    s('urd_d', 'Research, staff and facilities not tied to a programme (cash)', '$m', 'm', B([38, 150, 115, 65, 40, 25, 20, 16, 14, 12, 10], [38, 150, 148, 138, 122, 105, 90, 78, 70, 64, 60], [38, 160, 172, 180, 180, 172, 160, 148, 138, 130, 124]),
      ['No late-stage trial is started, so the staff who would run them leave by 2031', 'FY25 R&D without stock comp and depreciation was 239.9. Of that 76.6 was outside trial and research cost and 13.0 a one-off, leaving about 150 of staff, labs and factory. Fades from 2029 to the staff needed for the programmes I value, because I give no value to programmes that do not exist yet', 'More money, more projects'], TENK)
    s('gna_d', 'Overhead (cash)', '$m', 'm', B([6.5, 27, 26, 23, 20, 18, 16, 15, 14, 14, 14], [6.5, 28, 30, 32, 35, 38, 41, 43, 44, 45, 46], [6.5, 30, 35, 42, 50, 58, 64, 68, 72, 75, 78]), 'FY25 was 26.6 without stock comp and depreciation. Grows only with success', TENK)
    s('sbc_pct', 'Stock compensation (US$ m a year, not a % here; FY26 = fourth quarter)', '$m', 'm', B([18, 65, 48, 30, 21, 16, 13, 12, 11, 10, 10], [18, 70, 69, 65, 60, 55, 51, 48, 46, 44, 43], [18, 75, 80, 86, 92, 96, 100, 104, 107, 110, 113]), 'FY25 72.5, 9M26 51.6. Moves with headcount. A real cost to holders: counted in full', TENQ)
    s('noncash', 'Issue cost of the notes, charged to interest but not paid (reverses when the notes are repaid)', '$m', 'n2', [.74, 2.958, 2.958, 2.958, 2.958, -12.573, 0, 0, 0, 0, 0], '586.9 is carried, 600.0 is owed. The 13.1 gap builds up in other liabilities. FY31 is a formula on the case sheets', CONV)
    s('capex_core_d', 'Capital spending', '$m', 'm', B([.6, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2], [.6, 3, 4, 6, 8, 8, 8, 8, 8, 8, 8], [.6, 5, 10, 15, 20, 20, 20, 20, 20, 20, 20]), '1.6 in 9M26. The company already owns a cell factory with spare room; Vertex pays for Casgevy plants through the shared cost', TENQ)
    s('dep_core_r', 'Depreciation rate', '%', 'p', [.16]+[.17]*10, '4.2 a quarter on 108 of net property', TENQ); s('amort_d', 'Amortization', '$m', 'm', [0]*11, 'No intangibles', TENQ)
    s('cash_yield', 'Interest earned on cash', '%', 'p', [.038, .039, .037, .035, .035, .035, .035, .035, .035, .035, .035], '3Q26 other income of 18.7 plus 3.3 of interest is 3.8% a year on cash. Three-month Treasury 4.46%', Q3)
    s('px_index', 'Share price path used when shares are issued (multiple of today)', 'x', 'n2', B([1, 0.6, 0.35, 0.2, 0.13, 0.09, 0.09, 0.1, 0.1, 0.11, 0.11], [1, 0.85, 0.7, 0.55, 0.45, 0.36, 0.4, 0.44, 0.48, 0.52, 0.56], [1, 1.2, 1.45, 1.7, 2.0, 2.37, 2.65, 2.93, 3.21, 3.49, 3.77]), 'Moves from today\'s price to the case\'s own year-5 and year-10 share prices. Decides how many shares stock pay and raises cost, and whether the notes convert', JUDG)
    s('eq_raise', 'Planned sale of shares', '$m', 'm', B([0]*11, [0, 0, 0, 400, 0, 0, 0, 0, 0, 0, 0], [0, 0, 600]+[0]*8), ['None planned. The model still sells shares if cash falls below the minimum', 'Two years before the notes fall due, to keep Phase 3 trials funded', 'Raised on good data'], JUDG)
    for k, lab, v, why in [('ar', 'Receivables, % of revenue', [0]*6+[.12]*5, 'None today; about 45 days once products sell'), ('inv', 'Inventory, % of revenue', [0]*6+[.08]*5, 'None today'), ('oca', 'Other current assets: year-end balance in US$ m, not a %', [12.5]*11, 'Held at today\'s level'), ('ap', 'Payables and accrued: year-end balance in US$ m, not a %', [90.1]*11, '102.6 at 30 September, less the 12.5 Sirius milestone payable in the fourth quarter. From FY27 the case sheets replace this with a formula: payables move with cash costs, incl. the Casgevy loss share'),
                       ('cl', 'Contract liabilities: year-end balance in US$ m, not a %', [2.2, 0]+[0]*9, 'Released to revenue'), ('ocl', 'Other current liabilities: year-end balance in US$ m, not a %', [35.8, 17.6]+[17.6]*9, '35.8 at 30 September, less the 18.2 accrued for a licensor claim, assumed paid in 2027. The company says the claim could cost materially more')]:
        s(k+'_pct', lab, '%' if k in ('ar', 'inv') else '$m', 'p' if k in ('ar', 'inv') else 'm', v, why, TENQ)
    s('repay_cv', 'Repayment of the notes (FY31 is a formula on the case sheets)', '$m', 'm', [0]*5+[586.934]+[0]*5, 'Due 1 March 2031. Repaid in cash unless the case price is above 76.56', CONV); s('conv_cv', 'Notes converted to shares (FY31 is a formula on the case sheets)', '$m', 'm', [0]*11, 'Converts only if the case price is above 76.56', CONV); s('rate_cv', 'Interest rate on the notes, incl. issue cost', '%', '0.00%', [.02273]*5+[.0038]+[0]*5, '1.7308% coupon on 600 plus issue cost, on 586.9 carried. 3.33 in 3Q26. Two months in 2031', CONV)
    c = lambda k, lab, u, f, v, why, so=JUDG: (k, lab, u, f, v, why, so)
    scal = [c('prob', 'Probability', '%', 'p', [.35, .45, .20], 'Bear 35%: two outside trials have already hurt the pipeline, a rival to Casgevy files about now, and the class has had one liver death. Bull 20%: needs Casgevy well above US$2bn and two of the three late programmes to work'),
        c('wacc', 'Discount rate', '%', 'p', .11, 'Clinical risk is in the probabilities, so the rate covers business and funding risk only. Ten-year Treasury 5.03% plus about 6 points. Practitioners use 10-13% for in-process research. Measured beta is 1.9', 'https://alacrita.com/wp-content/uploads/2018/09/Pharmaceutical-Asset-Valuation-When-to-Use-NPV-vs-rNPV.pdf'),
        c('infl', 'Yearly rise in drug prices and selling cost', '%', 'p', .02, 'Company-level costs are entered in money of the day'), c('ero', 'Yearly loss of sales after exclusivity ends', '%', 'p', .25, 'Gene therapies are hard to copy, but better ones will exist by then'), c('sellv', 'Selling cost that moves with sales, % of sales', '%', 'p', .15, 'On top of the fixed part for each programme'),
        c('cg_q4', 'Casgevy: infusions in 4Q26', '#', 'i', [50, 57, 64], 'About 58 in 3Q26 (99.2 / 1.71). Vertex guides to more than 500 for Casgevy and Journavx together, which needs 144.6 in the quarter; it also warns of seasonality', VCALL), c('cg_conv', 'Casgevy: share of started patients who are infused', '%', 'p', [.55, .66, .72], 'About 200 infused from more than 750 started, but the journey takes 6 to 12 months. 188 infusions in 2026 against an average of 378 starts in 2025 and 2026 is 50%, and rising', VCALL),
        c('cg_var', 'Casgevy: cost of goods, royalties and variable cost, % of sales', '%', 'p', [.45, .40, .33], 'Two weak clues. (1) Over seven quarters each extra 1.00 of sales came with 0.55 of cost, give or take 0.16. That is probably too high, because sales and factory building rose together (92% correlated with time). (2) Bluebird aimed for a 70% gross margin on similar products, so 0.30 before royalties and logistics. Weighting the two by how firm they are gives about 0.38 to 0.40. Neither company discloses it', 'CRSP and Vertex quarterly releases, facts.csv; Bluebird Q4 2023 call (secondary); '+JUDG), c('cg_sh', 'Casgevy: CRSP share of profit and loss', '%', 'p', .4, '40% to CRSP, 60% to Vertex', TENK), c('cg_def', 'Casgevy: deferred costs owed to Vertex', '$m', 'm', 221.8, 'Costs from 2022-24, repaid only out of future programme profit. Not on the balance sheet', TENK), c('cg_prv', 'Casgevy: priority review voucher credit against that', '$m', 'm', 43, 'Vertex owes up to 43.0 for the voucher: in cash if used before the first profitable year, otherwise as an offset', TENK), c('cg_cap', 'Casgevy: share of CRSP profit that goes to repayment each year', '%', 'p', .5, 'A yearly cap exists and is not disclosed. My assumption'),
        c('cg_oy', 'Casgevy: year CRSP opts out and takes a royalty instead (2099 = never)', 'year', 'i', 2099, 'Never, in every case. Section 17.3.1 of the 2021 contract lets either side opt out of a product "after [***]". The trigger, the notice period and every royalty rate are blacked out, so the right cannot be valued. The rNPV tab shows what it would add', 'https://www.sec.gov/Archives/edgar/data/0000875320/000087532021000027/a2021q210-qexhibit101.htm'), c('cg_or', 'Casgevy: royalty after opt-out, % of sales', '%', 'p', [.08, .10, .12], 'Contract range is high single digits to mid teens. The tiers are not disclosed', TENK),
        c('cg_ts', 'Casgevy: sales growth a year after 2036', '%', 'p', [-.12, -.05, -.02], 'Editing inside the body and easier rivals arrive in the mid 2030s; exclusivity ends December 2035. After 2050 Casgevy fades 25% a year like every other drug: at 2% a year for ever, bull would treat about 54,000 of the 60,000 eligible people'), c('cg_tf', 'Casgevy: fixed cost growth a year after 2036', '%', 'p', [-.12, -.05, -.02], 'Moves with sales. After 2036 a loss is set to zero: the partners would stop'),
        *prog_scalars(), c('sir1', 'CTX611: milestones to Sirius at Phase 3 start', '$m', 'm', 25, '75.0 remains; the split by event is not disclosed', TENK), c('sir2', 'CTX611: milestones to Sirius at approval', '$m', 'm', 50, 'As above', TENK),
        c('plat', 'Allowance for the early platform', '$m', 'm', [50, 250, 900], 'Not a calculation. Buyers paid up to 2,100 (Capstan) and 3,250 upfront (Kelonia) for in vivo CAR-T in Phase 1. CRSP\'s is not in the clinic. Base is about a tenth of those prices', 'data/research.md section E'),
        c('t_lic', 'Licence income growth after 2036', '%', 'p', -.1, 'Fades'), c('t_rd', 'Research cost growth after 2036', '%', 'p', [-.4, -.3, -.2], 'Runs off, because no new programmes are valued'), c('t_oh', 'Overhead and stock comp growth after 2036', '%', 'p', [-.15, -.08, -.05], 'Shrinks with the product base'),
        c('tg', 'Terminal growth (DCF cross-check only)', '%', 'p', .02, 'Products lose exclusivity, so growth forever needs new research'), c('tm', 'Terminal operating margin (DCF cross-check only)', '%', 'p', [.10, .25, .35], 'Mature biotech after replacement research'), c('ronic', 'Return on new capital after year 10 (DCF cross-check only)', '%', 'p', [.11, .15, .20], 'Not far above the discount rate'),
        c('tax_rate', 'Tax rate', '%', 'p', [.13, .13, .15], 'Swiss mixed-company rate 11.9% plus some US and state tax. The 15% global minimum could apply at bull size', TENK), c('min_tax', 'Minimum yearly cash tax', '$m', 'm', 3, 'Paid 2.985 in FY25, all in the US', TENK), c('dep_cogs', 'Share of depreciation in cost of revenue', '%', 'p', 0, 'None today'), c('dep_rnd', 'Share of depreciation in R&D', '%', 'p', .55, '10.6 of 19.4 in FY25', TENK), c('am_cogs', 'Share of amortization in cost of revenue', '%', 'p', 0, 'None'), c('sbc_cogs', 'Share of stock comp in cost of revenue', '%', 'p', 0, 'None'), c('sbc_rnd', 'Share of stock comp in R&D', '%', 'p', .45, '8.1 of 17.96 in 3Q26', TENQ),
        c('min_cash', 'Minimum cash before the model sells shares', '$m', 'm', 300, 'About one year of spending'), c('nol0', 'Swiss tax losses open at end 2025', '$m', 'm', 2017.4, 'Swiss federal and Zug losses, each 2,017.4 (the same losses under two taxes, so not added). No US federal losses. Split by year for expiry from pretax losses of 2022 to 2025; the remaining 275.5 is put in 2020', TENK), c('nol_lim', 'Share of the company result that losses can offset', '%', 'p', 1, 'Swiss rule, which is the one that applies: no percentage cap. Losses from 2020 on last ten years, by a law in force from 1 January 2028 (seven before). The US 80% cap does not apply because CRSP has no US federal losses. The first version used 50% as a rough cut for averaging: a simulation of 20,000 outcomes shows that averaging understates tax by only about US$0.09 a share in base and US$0.03 in bull, so no cut is made', TENK+' ; https://kpmg.com/us/en/taxnewsflash/news/2026/11/switzerland-extension-loss-carry-forward-10-years.html ; https://taxsummaries.pwc.com/switzerland/corporate/deductions'),
        c('rsu_c', 'Unbooked cost of unvested stock units already in the share count', '$m', 'm', 74.0, 'The 1.976m units are counted as shares, so this part of future stock comp is not charged a second time. Booked evenly over the period below. The 56.1 for options stays charged: they are under water at the bear and base values, so the share count gives them no cost', 'https://www.sec.gov/Archives/edgar/data/1674416/000119312526443665/R20.htm'), c('rsu_y', 'Years over which it is booked', 'yrs', '0.0', 2.4, 'Weighted-average period', 'https://www.sec.gov/Archives/edgar/data/1674416/000119312526443665/R20.htm'),
        
        c('other_claims', 'Other claims and assets', '$m', 'm', 0, 'Accrued claims sit in working capital. Leases of 192.9 are left out because rent is in costs', TENQ), c('exit_metric', 'Exit basis (not used: see case sheets, section 13)', '#', 'i', 2, 'Exit value is the rNPV rolled forward to that year'), c('exit_eb5', 'Year-5 EV / EBITDA (not used)', 'x', 'x', 0, 'Not used'), c('exit_s5', 'Year-5 EV / sales (not used)', 'x', 'x', 0, 'Not used'), c('exit_eb10', 'Year-10 EV / EBITDA (not used)', 'x', 'x', 0, 'Not used'), c('exit_s10', 'Year-10 EV / sales (not used)', 'x', 'x', 0, 'Not used'), c('div_ps', 'Dividends per share', '$', 'n2', 0, 'None'),
        c('w_dcf', 'Weight: DCF', '%', 'p', 0, 'Cross-check only. A ten-year forecast ends just as products launch, and a perpetuity does not fit drugs that lose exclusivity'), c('w_exit', 'Weight: year-5 exit value', '%', 'p', 0, 'Same rNPV seen from 2031, so it adds no new information'), c('w_cust', 'Weight: rNPV', '%', 'p', 1, 'Main method'),
        c('cp_cv', 'Carrying value per conversion share', '$', 'n2', 74.893, '586.934 carried / 7.837 shares. The holder\'s conversion price is 76.56', CONV)]
    if TEST:
        f3 = lambda v: list(v) if isinstance(v, list) else [v]*3; got = set()
        for i, x in enumerate(scal):
            if x[0] in TEST: scal[i] = (*x[:4], TEST[x[0]], *x[5:]); got.add(x[0])
        for i, x in enumerate(ser):
            if x[0] in TEST: ser[i] = (*x[:4], {n: [a*b for a, b in zip(x[4][n], TEST[x[0]][n])] for n in CASES}, *x[5:]); got.add(x[0])
        assert got == set(TEST), set(TEST)-got
    qin = [(f'ph_{k}', f'Share of annual revenue: {n}', '%', 'p', [1]+[.25]*8, 'Even through the year: no seasonal pattern to rely on', JUDG) for k, n in SEGS]
    Z = '=0'; rows = ['Casgevy: patients started x share infused x price', Row('cg_inf', 'Casgevy infusions', '#', 'n0', d='={s.cg_conv}*({cg_init<}+{cg_init})/2', d0='={s.cg_q4}', agg=None), Row('cg_sales', 'Casgevy sales booked by Vertex', d='={cg_inf}*{cg_px}', ab='k_cs', agg=None), Row('cg_be', 'Sales needed to break even', d='={cg_fix}/(1-{s.cg_var})', agg=None), Row('cg_net_d', 'CRSP net share of profit or loss (from rNPV tab)', d=Z, agg=None), Row('cg_nv', 'Value at year end of CRSP share', d=Z, agg=None)]
    for k, n, _ in PROG: rows += [n+' (from rNPV tab)', Row(k+'_u', 'Worldwide sales if approved', d=Z, agg=None), Row(k+'_r', 'CRSP share of sales x chance', d=Z, agg=None), Row(k+'_c', 'Cost of goods and royalties', d=Z, agg=None), Row(k+'_s', 'Selling cost', d=Z, agg=None), Row(k+'_d', 'Trial cost x chance', d=Z, agg=None), Row(k+'_m', 'Milestones to partner x chance', d=Z, agg=None), Row(k+'_nv', 'Value at year end of later cash flows', d=Z, agg=None)]
    sg = lambda x: [k for k, _, y in PROG if y == x]; pl = lambda b, ks: '='+'+'.join('{%s_%s}' % (k, b) for k in ks); allp = [k for k, *_ in PROG]
    rows += ['Revenue lines', Row('rev_casg_d', 'Casgevy profit share (only when positive)', d='=MAX(0,{cg_net_d})', agg=None), *[Row(f'rev_{x}_d', lab, d=pl('r', sg(x)), agg=None) for x, lab in SEGS[1:5]], Row('rev_lic_d', 'Licences, milestones and grants', d='={lic_d}', ab='seg_lic', agg=None),
        'Cost lines', Row('cost_cg', 'Casgevy net loss share (collaboration expense)', d='=MAX(0,-{cg_net_d})', agg=None), Row('cost_cogs', 'Cost of goods and royalties, all programmes', d=pl('c', allp), agg=None), Row('cost_dev', 'Trial cost, all programmes', d=pl('d', allp), agg=None), Row('cost_sell', 'Selling cost, all programmes', d=pl('s', allp), agg=None), Row('cost_mile', 'Milestones to Sirius', d=pl('m', allp), agg=None),
        'rNPV results today (first column only, US$ m)', *[Row('v_'+k, SLAB[k], d=Z, agg=None) for k in SUMR], Row('v_ops', 'Value of the business', d=Z, agg=None), Row('v_debt', 'Convertible counted as debt', d=Z, agg=None), Row('tot_nv', 'Value of the business at year end', d=Z, agg=None), Row('rn_tot', 'Total cash flow after tax, before interest', d=Z, agg=None), Row('rsu_d', 'Stock comp for unvested units already in the share count', d=Z, agg=None),
        'What the price needs (from ReverseRNPV, first column only)', *[Row(k, lab, 'x', 'n2', d=Z, agg=None) for k, lab in (('x_need', 'Price of the business, US$ m'), ('x_kp', 'Multiple on every chance of approval'), ('x_ks', 'Multiple on every peak sales figure'), ('x_kc', 'Multiple on Casgevy sales'), ('x_kcs', 'Peak Casgevy sales needed, US$ m'), ('x_mult', 'Multiple on all gross value'), ('x_ovh', 'PV of company-level cost, base, US$ m'), *[(f'w_p_{k}', n.split(' (')[0]+': weighted chance of approval') for k, n, _ in PROG], *[(f'w_pk_{k}', n.split(' (')[0]+': base peak sales, US$ m') for k, n, _ in PROG], ('x_wt', 'CTX310 weighted chance of approval'), ('x_mil', 'Milvexian effect on CTX611, US$ m'), ('x_opt', 'Base value per share added by a Casgevy opt-out'), ('x_tail', 'Tail outcome value per share'), ('x_tailp', 'Chance of it inside the bull case'), ('x_half', 'Weighted value with half of company-level cost'), ('x_note', 'Weighted value with notes at 8% present value'), ('x_slope', 'Casgevy: extra cost per extra 1.00 of sales'), ('x_se', 'Standard error of that'), *([('x_swg', 'Weighted value added by the royalty swap where it helps')] if RERUN else []), ('x_cgr', 'Casgevy base peak, 2026 dollars'), ('x_sg', 'Cost avoided by the stop decision, base, US$ m'), *[(f't_{k}', 'Rerun, weighted value: '+lab) for k, lab, _ in RERUN], *[(f'r_{k}', n.split(' (')[0]+': base peak sales in 2026 dollars, US$ m') for k, n, _ in PROG], ('x_wind', 'Bear wind-up value per share'), ('x_d9', 'Weighted value at a 9% rate'), ('x_d13', 'Weighted value at a 13% rate'), ('x_mix', 'Value with Casgevy x2 and all odds x4'), ('x_cg2', 'Value added by doubling Casgevy'), ('x_g1', 'Net cash per share'), ('x_g2', 'Base value per share with no company-level cost'), ('x_g2w', 'Weighted value per share with no company-level cost'), ('x_ntla', 'Value per share at Intellia enterprise value'), ('x_beam', 'Value per share at Beam enterprise value'))]]
    costs = [('cogs', 'Cost of goods and royalties', 'cogs', None, None, 'cost_cogs'), ('dev', 'Trials', 'rnd', None, None, 'cost_dev'), ('urd', 'Research, staff and facilities', 'rnd', None, None, 'urd_d'), ('gna', 'Overhead', 'sga', None, None, 'gna_d'), ('sell', 'Selling', 'sga', None, None, 'cost_sell'), ('casg', 'Casgevy loss share', 'other', None, None, 'cost_cg'), ('mile', 'Milestones to Sirius', 'other', None, None, 'cost_mile')]
    FM = 'FMP financial-estimates, 2026-12-24 (analyst means)'
    return dict(ticker='CRSP', name='CRISPR Therapeutics', cur='USD', gaap='US GAAP', ppy=4, stub=1, last_actual='2026-09-30', price=round(price, 2), price_date=date, price_src='StockAnalysis daily history, shared/data/raw/px_CRSP.json', fy_label=lambda d: f'FY{d:%y}', segments=SEGS, hist=H, sources=src,
        inputs_note='The statements carry expected values: each programme line is multiplied by its chance of success.', ppe_classes=[('core', 'Property and equipment', 'declining')], debt=[('cv', 'Convertible notes due March 2031')],
        globals=[('open_ppe_core', 'Opening property and equipment', '$m', q['ppe'], 'm', 'Balance sheet 30 Sep 2026', TENQ), ('open_debt_cv', 'Opening convertible notes, carrying value', '$m', q['debt'], 'm', 'Balance sheet 30 Sep 2026; 600.0 principal less issue cost', CONV), ('cv_carry', 'Convertible sits inside reported debt (1 = yes)', '#', 1, 'i', 'Avoids counting it twice', CONV)],
        scalars=scal, series=ser, qinputs=qin, driver_rows=rows, costs=costs,
        shares=dict(basic=[('Common shares, 30 October 2026 (cover page)', 97.000813, '2026-10-30', TENQ)], deal=0, options=[('Options, average strike', 6.647199, 56.07, 'https://www.sec.gov/Archives/edgar/data/1674416/000119312526443665/R20.htm'), ('Restricted stock units', 1.976199, 0, 'https://www.sec.gov/Archives/edgar/data/1674416/000119312526443665/R20.htm')], converts=[('1.7308% convertible notes due 2031', 600.0, 76.56, CONV)],
            notes=['Options are counted at one average strike. Some are in the money today; a strike table was not available.', 'A takeover could add up to 3.5m more conversion shares (make-whole maximum 11.36m). Not counted.', 'Unvested stock units (1.98m) are in the share count. Their unbooked cost (74.0) is therefore taken out of future stock comp, in the value and in the shares issued later. Awards not yet made are charged in full. The income statement still shows the full expense.', 'Up to 557.2 of shares can still be sold through the at-the-market programme. None was sold in the first nine months of 2026.']),
        case_story={'Bear': 'Beam\'s sickle cell therapy takes new patients from 2028 and Casgevy sales fall. CTX611 most likely stops after the knee trial, CTX310 meets a liver safety limit or a crowded market. Management halves research by 2029 and starts no late-stage trial that loses money, but it keeps paying 40% of Casgevy\'s losses and has used much of the cash.',
            'Base': 'Casgevy reaches about US$1.1bn in the mid 2030s and starts to earn a profit around 2030. CTX310, zugo-cel and CTX460 go into late-stage trials with roughly industry-average odds. CTX611, CTX340 and CTX321 stop first, because their late-stage trials would cost more than they are likely to earn. Shares are sold before the 2031 notes fall due.',
            'Bull': 'Gentler preparation takes Casgevy to about US$3bn. CTX310 and zugo-cel enter Phase 3 with clean safety and CTX611 wins a large stroke or heart-rhythm market. The notes convert.'},
        zone_alt=(['Rate 13%', 'My rate, 11%', 'Rate 9%'], lambda m: (f"rNPV!$E${m.dr[.13]}", f"rNPV!$E${m.dr[.09]}"), 'CRSP has too little revenue for a sales multiple to mean anything, so the range comes from the discount rate instead: 13% at the low end, 9% at the high end. Practitioners use about 10% to 13% for such drugs.'),
        val_note='The scenario value is the rNPV (weight 100%). The DCF line is a cross-check with zero weight: it stops at FY36, four years after most launches, then assumes a perpetuity.', verdict='AVOID at this price. See the BuyZone tab. The market pays for about three times the Casgevy sales in my base case, or for an odds-defying pipeline.', custom_note='Risk-adjusted value by programme, from the rNPV tabs', custom_value=custom,
        extra_tabs={'rNPV': hook, **{f'rNPV_{n}': case_sheet(i) for i, n in enumerate(CASES)}, 'ReverseRNPV': reverse_tab, 'Runway': runway},
        frontier=dict(title='one infusion that ends high cholesterol for life', years=12, years_why='Twelve years. The first heart use would need its own large trials after the pancreatitis trial, so approval before about 2033 is unlikely. By 2038 it has five years of sales',
            story='A single infusion that edits the liver becomes a normal way to prevent heart attacks, and CRSP is one of the two or three companies that sell it. By 2038 the drug is as big as Lipitor was at its peak.',
            rev=13000, rev_why='Lipitor sold about 12.9bn at its 2006 peak (ftloscience.com table, citing Pfizer). One way to get there: 24.0m US adults have clogged-artery disease and 73% are above the LDL goal of 70 (2019 claims study, PMC8968014), so 17.4m. Treat 1.2% of them a year at US$45,000 net, about 209,000 people, for 9.4bn, plus 38% abroad. For scale: Repatha passed 3bn in 2025, growing 36%, and Leqvio sold 1.2bn, growing 57%',
            margin=.40, margin_why='Judgment. One infusion is cheap to make next to the price, but it needs a large sales force and safety follow-up for life', mult=14, mult_why='Judgment: about 16x after-tax profit. Below a normal growth multiple because a one-time cure uses up its own patients',
            my_odds=.03, my_odds_why='Judgment, from three steps: a liver edit proves safe enough for people with common disease (25%), CRSP rather than Lilly or another rival is a leader (30%), and payers fund it for hundreds of thousands a year (40%). That multiplies to 3%', shares=150, shares_why='About 99m counted today and 130m to 145m by 2036 in my base and bull cases. Heart outcome trials and a primary-care launch need several billion dollars more, partly from shares',
            notes=['It is larger than the bull case on every line that matters: sales of 13,000 against about 2,900 in FY36, and a value today of more than twice the bull. It leaves out cash and all other drugs, so it is on the low side.', 'The three cases hold CTX310 only for severe high triglycerides. None of them holds this outcome.', 'The growth rate starts from 25 of trailing revenue, half of it one-time, so it means little here. Read the odds instead.']),
        reverse=dict(m0=0, m0_why='The true figure is about -2,100% (532 of operating loss on 25 of revenue), which breaks the straight-line method. Zero ignores all losses on the way, so the growth shown is too low. Use the ReverseRNPV tab', s2c=2.9, s2c_why='What the base case needs: revenue added to FY36 over capital spending plus working capital', margins=[.20, .25, .30, .35, .40], verdict=['This tab suits a company with revenue to grow. CRSP has almost none, and about half of the last twelve months was a one-time release.', 'Taken at face value, the price needs revenue to grow by roughly half every year for ten years. I found no comparable case to point to, and CRSP does not yet own an approved product outright.', 'The tab also ignores the losses between now and then, so it flatters the price. Read ReverseRNPV instead: it shows which probabilities or peak sales the price needs.']),
        peers=market.peers(['BEAM', 'NTLA', 'EDIT', 'VRTX']), comps_note='Sales multiples say little here: none of the gene-editing peers has a meaningful product. Compare enterprise values: what the market pays for each pipeline after cash.', comp_gp=round(sum(H['Q'][x]['rev'] for x in sorted(H['Q'])[-4:]), 1), comp_ebitda=round(sum(H['Q'][x]['ebit_rep']+H['Q'][x]['da'] for x in sorted(H['Q'])[-4:]), 0), comp_src='Reported, last four quarters. No cost of revenue is reported',
        guidance=[('Revenue', 'FY26', None, None, 36.4, '{rev@fy0}', 'm', 'Consensus needs about 12 in the fourth quarter. Nothing announced supports that, and 12.3 of third-quarter revenue was a one-time release', FM), ('Revenue', 'FY27', None, None, 120.6, '{rev@fy1}', 'm', 'Range runs from 2 to 532, so some analysts count Casgevy sales as CRSP revenue. CRSP does not book them', FM), ('Revenue', 'FY28', None, None, 490.8, '{rev@fy2}', 'm', 'As above. No product of CRSP\'s own can be on sale by 2028. 2029 and 2030 means are left out: one estimate distorts them', FM),
            ('Earnings per share', 'FY26', None, None, -4.52, '({ni@fy0})/96.7', 'n2', 'In line', FM), ('Earnings per share', 'FY27', None, None, -3.56, '{eps@fy1}', 'n2', 'I carry a Casgevy loss share of about 110 and more trial cost', FM), ('Earnings per share', 'FY28', None, None, -1.98, '{eps@fy2}', 'n2', 'Consensus appears to assume Casgevy turns profitable by 2028. My breakeven is about 2030', FM),
            ('Casgevy plus Journavx (Vertex books both)', 'Q4 FY26', 144.6, None, None, '{cg_sales@fy0}+58.3', 'm', 'Vertex guides to more than 500 for the two together in 2026. My figure is my Casgevy forecast plus Journavx held at its 3Q26 sales of 58.3', V3Q)],
        unit_econ=[('Casgevy infusions', 'n0', '{cg_inf}'), ('Casgevy sales, Vertex books', 'm0', '{cg_sales}'), ('Casgevy sales needed to break even', 'm0', '{cg_be}'), ('CRSP net share of Casgevy profit', 'm0', '{cg_net_d}'), ('Trial cost, chance-weighted', 'm0', '{cost_dev}'), ('Research not tied to a programme', 'm0', '{urd_d}')],
        hist_kpis=[('k_cs', 'Casgevy sales booked by Vertex', 'm'), ('k_ce', 'CRSP share of Casgevy loss', 'm'), ('k_cc', 'Casgevy programme cost, 100% basis (inferred: charge / 0.4 + sales)', 'm')],
        summary_notes=['Main value is the rNPV tab. The statements carry expected (chance-weighted) values, so no single year will look like this.', 'CTX131 and CTX450 are valued at zero: no results found or status unclear. CTX213 (diabetes) sits in the platform allowance.'])
