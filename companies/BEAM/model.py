"""Beam Therapeutics (BEAM) model configuration. US$ millions. Main value = risk-adjusted net present value (rNPV) by program.
Flow: Inputs -> scenario sheets (constants, yearly drivers) -> rNPV_Bear / rNPV_Base / rNPV_Bull (patients, sales, odds, company costs, tax, 2026-2050)
      -> back into the scenario sheets (statements FY26-FY36) and into the Valuation tab as the company-specific value.
Tests and ReverseRNPV recompute company tax for every test, so all results stay live. Sources: data/research.md, data/processed/facts.csv."""
import csv, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'shared/scripts'))
from modelkit import Row, CASES, L, F
from std import standard
from history import build
import market
HERE = Path(__file__).parent; P = HERE/'data/processed'
S_ = 'https://www.sec.gov/Archives/edgar/data/1745999/'
TENK = S_+'000119312526161561/ars_2026.pdf'; Q3 = 'https://www.sec.gov/Archives/edgar/data/0001745999/000119312526444454/beam-ex99_1.htm'
BAL, LIC, PART, EQN, AWD, LOAN, SEG = [S_+f'000119312526444455/R{n}.htm' for n in (2, 16, 17, 18, 19, 22, 23)]
S3 = S_+'000119312526508549/d193165ds3asr.htm'; EDIT8K = S_+'000119312526499596/d109001d8k.htm'
T_ = 'https://stockanalysis.com/stocks/beam/transcripts/'
WELLS = T_+'742221-wells-fargo-21st-annual-healthcare-conference/'; UBS = T_+'796968-ubs-global-biopharma-conference-2026/'; EVER = T_+'796971-9th-annual-evercore-isi-healthconx-conference/'; JEFF = T_+'796969-jefferies-global-healthcare-conference/'
BIO = 'BIO / Informa / QLS 2011-2020, https://www.cphi-online.com/46/resourcefile/11/36/30/2021%20Clinical%20Development%20Success%20Rates%202011-2020%20v17.pdf'
CMSQ = 'https://data.cms.gov/data-api/v1/dataset/bf6a5b3b-31ee-4abb-b1ad-2607a1e7510a/data?filter[HCPCS_Cd]=J0256'
V3Q = 'https://www.sec.gov/Archives/edgar/data/875320/000087532026000287/ex-991_q32026.htm'; GX = 'https://www.webull.com/news/15933956958635008'; TIF = 'https://thalassaemia.org.cy/?p=39054'
HEMG = 'https://pharmacally.com/hemgenix-100-commercial-treatments-hemophilia-b-gene-therapy-access-expands/'; PTC = 'https://www.sec.gov/Archives/edgar/data/0001070081/000110465926120200/tmb-ex99d1.htm'
UGX = 'https://www.biopharmadive.com/news/ultragenyx-fda-approve-genglycos-GSDIa-gene-therapy/828369/'; NEJM = 'https://www.medschool.umaryland.edu/media/som/offices-of-the-dean/student-affairs/documents/address-pdfs/Base-Editing-of-HBG1-and-HBG2-Promoters-for-Sickle-Cell-Disease.pdf'
ERS = 'https://finviz.com/news/389319/beam-therapeutics-presents-updated-clinical-data-from-the-phase-12-trial-of-beam-302-in-alpha-1-antitrypsin-deficiency-aatd-at-the-european-respiratory-society-ers-congress-2026'
J = 'Judgment'; DOS = 'data/research.md '
Y0, YN = 2026, 2050; NY = YN-Y0+1; C0 = 5            # rNPV year columns start at E (2026 = fourth quarter only)
yc = lambda y: L(C0+y-Y0)
PROG = [('ris', 'Risto-cel (sickle cell disease)', 'ris'), ('aat', 'BEAM-302 (alpha-1 antitrypsin deficiency)', 'aat'), ('gsd', 'BEAM-301 (glycogen storage disease 1a)', 'oth'), ('pku', 'BEAM-304 (PKU)', 'oth')]
KEYS = [p[0] for p in PROG]
SEGS = [('ris', 'Risto-cel'), ('aat', 'BEAM-302'), ('oth', 'BEAM-301 and BEAM-304'), ('lic', 'Partners: licenses and milestones')]
STAGE = {'ris': ('Pivotal goal met, filing due', .931, 'Blood disease, filing to approval'), 'aat': ('Pivotal group being dosed', .566, 'Rare disease, Phase 3 to approval'), 'gsd': ('Phase 1/2, 6 patients', .250, 'Metabolic, Phase 2 to approval'), 'pku': ('Trial cleared, nobody dosed', .155, 'Metabolic, Phase 1 to approval')}

PXI = {'Bear': [1, .6, .3, .15, .08, .06, .06, .07, .07, .07, .07], 'Base': [1, .86, .73, .59, .46, .32, .36, .4, .43, .47, .51], 'Bull': [1, 1.26, 1.59, 2.01, 2.54, 3.2, 3.45, 3.72, 4.01, 4.33, 4.67]}
ACCDEF = 1992.62
VERDICT = 'AVOID at this price: too dear. Was WATCH until the patient numbers for BEAM-302 were corrected on 25 December 2026. See the BuyZone tab for the buying ranges, NewPatients for the correction and GoStop for what good news would do.'
FR_CASH = 8900

def prog_scalars():
    """[Bear, Base, Bull], reason, source for every program input. The same lines exist for all four drugs."""
    T = {
    'ris': dict(
        pool=([7000, 10000, 13000], 'Severe US patients who could be treated, all brands. Beam\'s own planning number is 10,000 of 100,000. It is a claim, so bear cuts it and bull adds the children from age 2 that Casgevy won in July 2026', EVER), new=([150, 200, 300], 'Patients who become eligible each year', J), u0=(155, 'US sickle cell patients treated in 2026, all brands. Lyfgenia about 60 a year (67 to 76 in eight weeks) plus about half of 186 Casgevy infusions. Vertex gives no split', TIF+' ; '+V3Q),
        r1=([.055, .085, .12], 'Share of the remaining pool treated each year at peak. Base means about 690 people a year at the top, against 155 now', J), n=([8, 8, 7], 'Years from 2026 to that peak. The queue exists: more than 750 have started Casgevy worldwide and about 200 are infused', V3Q),
        s0=([.05, .08, .12], 'Beam share of patients in its first full year', J), s1=([.25, .33, .42], 'Beam share once settled, three brands. Beam is quicker: 4.5 months from collection to infusion, 65% need one collection. No proof that it works better, and it uses the same chemotherapy', NEJM+' ; '+UBS), sn=([6, 5, 4], 'Years to settle', J), exus=([0, .05, .15], 'No plan outside the US has been announced; the trial ran at US sites only', DOS+'section G'),
        px=([1650, 1900, 2200], 'Net price, US$ thousands. Casgevy collects 1.71m a patient. Genetix collects 2.62m over two products listed at 2.8m and 3.1m. Medicaid rebates apply to most patients', DOS+'section L'), launch=([2029, 2028, 2028], 'First full sales year. Base: ordinary or priority review, approval in 3Q27 to December 2027. Bear: FDA asks for more on manufacturing and it costs a year', JEFF),
        p1=(1, 'Pivotal goal already met', DOS+'section B'), p2=(1, 'Pivotal goal already met', DOS+'section B'), p3=([.85, .92, .96], 'Approval. Base rate for blood diseases from filing: 93%. One patient died after the chemotherapy, and 12-month rates are not public yet', BIO),
        cogs=([.31, .28, .24], 'Making one dose by hand. Bluebird aimed for 30% on similar products', 'Bluebird Q4 2023 call (secondary); '+J), vs=(.05, 'Patient support and logistics', J), fix=([90, 130, 170], 'Launch team, plant and 50 to 70 centres, a year. The CEO says about 100. I use more, because Casgevy\'s implied cost is several times that', WELLS),
        sta=(40, 'Filing, validation runs and follow-up, a year', J), p3s=(2027, 'n/a: already at that stage', J), gy=([2028, 2027, 2027], 'When Beam decides whether to launch. In bear, after FDA\'s reply', J), p3c=([60, 35, 35], 'Cost from 2027 to launch', J), post=(15, 'Fifteen-year follow-up and younger children, a year for five years', J), mil=(30, 'To Harvard, Broad and Editas around approval. The caps are 75.9, 75.9 and 68.8 per product; the split by event is not disclosed', TENK),
        ex=(12, 'US law gives biologics 12 years', TENK), fy=([2034, 2036, 2040], 'Last year before easier treatment starts to replace it', J), fd=([.10, .05, .03], 'Sales lost each year after that to editing inside the body, from Beam or others. Same 5% as my CRSP base case', J)),
    'aat': dict(
        pool=([10000, 12500, 15000], 'US patients already diagnosed. The company says 10,000 to 15,000, with 8,000 to 9,000 on weekly infusions', UBS), new=([150, 300, 600], 'Finds less deaths. Middle: the average of three readings, 150 (Medicare since 2023), 210 (counts of plasma users in 2017 and 2026) and 570 (Medicare, five years). Low: the pace since 2023. High: the best five years go on for good. Checked against the largest US test program, which found about 400 severe cases a year at its 2017 pace. About 3% of the group die each year. Was 500 / 800 / 1,500 until 25 December 2026: no source supports it, and it took no deaths out. The same numbers as in my Wave model', 'data/new_patients.md ; companies/WVE/data/new_patients.md'), u0=(0, 'Nothing approved', J),
        r1=([.05, .08, .12], 'Share of the pool that takes a one-time edit each year at peak, any brand. Two guides point opposite ways. Hemgenix, a one-time fix that replaces regular infusions, reached about 100 paying patients in three and a half years. Hepatitis C cures, simple pills, reached 4.8% of patients in 2014 and 16.9% in 2017. BEAM-302 sits between: one infusion, but permanent and dear', HEMG+' ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10372973/'), n=([7, 6, 5], 'Years from launch to that peak', J),
        s0=([.85, 1, 1], 'Beam share in the first year', J), s1=([.40, .50, .60], 'Beam share once rivals settle. Serapha\'s pivotal readout is about a year behind. Prime, CRISPR, Tessera, AIRNA and Wave follow', DOS+'section I'), sn=([4, 6, 7], 'Years to get there', J), exus=([.20, .30, .35], 'The pivotal trial runs in six countries. Several European countries pay for weekly infusions, at lower prices', DOS+'section G'),
        yrs=([9, 12, 16], 'Years of weekly therapy a payer would prepay', J), dsc=([.25, .20, .15], 'Discount for paying up front, refunds if the effect fades, and rebates', J), launch=([2032, 2029, 2029], 'Base and bull take management\'s date: data in 1H28, launch in 2029. Bear: FDA asks for a longer trial with lung scans', UBS),
        p1=(1, 'The pivotal group is already being dosed', Q3), p2=([.70, .85, .93], 'Data hold in 50 patients. So far every 60 mg patient reached 11 uM. The risk is a liver event or a weaker average', ERS), p3=([.60, .80, .92], 'FDA approves on the blood marker. The route rests on the company\'s account of private talks. Wave reports the same advice. FDA\'s public table does not list it', DOS+'section B'),
        cogs=(.08, 'Lipid particles and guide RNA: cheap next to the price', J), vs=(.10, 'Infusion centres, patient support, testing programs', J), fix=([55, 75, 110], 'Lung and liver sales team, a year', J),
        sta=(45, 'Pivotal group in six countries and lung and liver parts, a year', J), p3s=(2027, 'n/a: already at that stage', J), gy=(2028, 'Pivotal data come in 1H28. Money spent before that is gone either way', Q3), p3c=([260, 100, 100], 'Cost from 2027 to launch. Bear adds a longer trial', J), post=([35, 28, 28], 'Confirmatory trial and long follow-up, a year for five years. Its design is not disclosed. Grifols followed 345 patients for three years', DOS+'section B'), mil=(60, 'To Harvard, Broad, Editas and the 2024 settlement (10.0 left to approval, up to 35.0 on sales)', LIC),
        ex=(12, 'US law gives biologics 12 years', TENK), fy=(2040, 'Last year before exclusivity takes over', J), fd=(0, 'None before exclusivity ends', J)),
    'gsd': dict(
        pool=([240, 300, 340], 'US patients with the R83C mutation', DOS+'section B'), new=(6, 'Births', J), u0=(0, 'Nothing approved for this mutation by editing', J), r1=([.08, .12, .16], 'Share of the pool treated each year at peak', J), n=(4, 'Years to peak', J), s0=([.8, .9, 1], 'Beam share. Ultragenyx\'s Genglycos is approved for the same disease', UGX), s1=([.4, .6, .75], 'Beam share later', J), sn=(5, 'Years to settle', J), exus=([.2, .4, .5], J, J),
        px=([2000, 2400, 2700], 'Net price, US$ thousands. Genglycos lists at 2.7m', UGX), launch=([2033, 2031, 2030], 'Phase 1/2 still raising the dose', J), p1=([.40, .60, .75], 'Reaches a pivotal trial. Two of three at 40 mg stopped taking starch; four of six had drug-related serious events', DOS+'section B'), p2=([.55, .65, .75], 'Pivotal success. Metabolic base rate 64% (55.7% to approval at 87.5% on filing)', BIO), p3=([.80, .88, .92], 'Approval', BIO),
        cogs=(.08, 'As BEAM-302', J), vs=(.10, 'As BEAM-302', J), fix=(12, 'Shares the liver team', J), sta=(12, 'Phase 1/2 cost a year', J), p3s=([2030, 2029, 2028], J, J), gy=([2029, 2029, 2028], 'Start of the pivotal trial. In bear, when the lead drugs stop', J), p3c=(45, 'Small trial', J), post=(5, 'Follow-up', J), mil=(15, 'Licensors', TENK), ex=(12, 'US law', TENK), fy=(2040, 'n/a', J), fd=(0, 'n/a', J)),
    'pku': dict(
        pool=([6000, 10000, 12000], 'About 20,000 US patients. Beam says three editors would cover about 50%', DOS+'section B'), new=([80, 120, 150], 'Births', J), u0=(0, 'Nothing approved', J), r1=([.025, .05, .07], 'Share of the pool treated each year at peak. The pill Sephience is selling fast and is safe', PTC), n=(6, 'Years to peak', J), s0=(1, 'First editor', J), s1=([.4, .55, .7], 'Rivals follow', J), sn=(6, 'Years to settle', J), exus=([.2, .35, .5], J, J),
        px=([900, 1200, 1400], 'Net price, US$ thousands. About four years of Sephience at roughly 290 a year (145 of US sales a quarter over 2,000 patients)', PTC), launch=([2035, 2033, 2032], 'First patient early 2027', Q3), p1=([.20, .35, .50], 'Reaches Phase 3', BIO), p2=([.50, .60, .70], 'Phase 3 success', BIO), p3=([.80, .88, .92], 'Approval', BIO),
        cogs=(.08, 'As BEAM-302', J), vs=(.10, 'As BEAM-302', J), fix=(35, 'Metabolic centres', J), sta=(18, 'Phase 1/2, 86 patients planned, a year', Q3), p3s=([2031, 2030, 2029], J, J), gy=([2029, 2030, 2029], 'Start of Phase 3. In bear, when the lead drugs stop', J), p3c=(110, 'One trial with diet and blood marker goals', J), post=(8, 'Follow-up', J), mil=(15, 'Licensors', TENK), ex=(12, 'US law', TENK), fy=(2040, 'n/a', J), fd=(0, 'n/a', J))}
    lab = dict(pool=('US patients who could be treated now, all brands', '#', 'n0'), new=('new US patients a year', '#', 'n0'), u0=('US patients treated in 2026, all brands', '#', 'n0'), r1=('share of the pool treated each year at peak, all brands', '%', '0.0%'), n=('years to that peak', 'yrs', 'i'), s0=('Beam share at launch', '%', 'p'), s1=('Beam share once settled', '%', 'p'), sn=('years to settle', 'yrs', 'i'), exus=('sales outside the US, % of US sales', '%', 'p'),
        px=('net price per patient (US$ thousands, 2026 money)', '$k', 'n0'), yrs=('years of weekly therapy the price equals, before discount', 'yrs', 'i'), dsc=('discount for up-front payment, refunds and rebates', '%', 'p'), launch=('first full sales year if approved', 'year', 'i'), p1=('chance of reaching the pivotal stage', '%', 'p'), p2=('chance the pivotal data hold', '%', 'p'), p3=('chance of approval after that', '%', 'p'),
        cogs=('cost of goods, % of sales', '%', 'p'), vs=('selling cost that moves with sales, % of sales', '%', 'p'), fix=('fixed selling, launch and plant cost a year (2026 money)', '$m', 'm'), sta=('trial cost a year before the pivotal stage', '$m', 'm'), p3s=('year the pivotal stage starts', 'year', 'i'), gy=('year of the go or stop decision', 'year', 'i'), p3c=('pivotal and filing cost, total', '$m', 'm'), post=('trials after approval, a year for five years', '$m', 'm'), mil=('milestones to licensors in the launch year', '$m', 'm'),
        ex=('years of exclusivity', 'yrs', 'i'), fy=('last year before easier rivals bite', 'year', 'i'), fd=('sales lost each year after that', '%', 'p'))
    out = []
    for k, n, _ in PROG:
        for f, (lb, u, fm) in lab.items():
            if (k, f) == ('aat', 'new'): lb = 'new US patients a year, net of deaths'
            if f in T[k]: v, why, src = T[k][f]; out.append((f'{k}_{f}', f'{n.split(" (")[0]}: {lb}', u, fm, list(v) if isinstance(v, (list, tuple)) else v, why, src))
    return out

# ---------------------------------------------------------------- GoStop tab layout: which lead drugs are worth carrying on with, company costs counted
GSK = {'aat': 'H', 'ris': 'I'}
VAR = [('base', 'As modeled'), ('hold', 'BEAM-302 pivotal data hold (approval still uncertain)'), ('aat1', 'BEAM-302 certain to be approved'), ('pxa+', 'BEAM-302 price 25% higher'), ('ris1', 'Risto-cel certain to be approved'), ('pxr+', 'Risto-cel price 25% higher'), ('both', 'Both certain to be approved'), ('pxa-', 'BEAM-302 price 25% lower'), ('aat0', 'BEAM-302 not approved'), ('ris0', 'Risto-cel not approved')]
VK = [v[0] for v in VAR]; GOOD = ('hold', 'aat1', 'pxa+', 'ris1', 'pxr+', 'both')
gsr = lambda i, v: 8+i*(len(VAR)+3)+VK.index(v)
EVL = {'hold': ('BEAM-302 data hold, 1H28', 'hold'), 'nhold': ('BEAM-302 data do not hold', 'aat0'), 'appr': ('BEAM-302 is approved', 'aat1'), 'nappr': ('BEAM-302 is not approved', 'aat0'), 'rany': ('Risto-cel is approved, on time or a year late', 'ris1'), 'rist': ('Risto-cel is approved by the end of 2027', 'ris1'), 'risn': ('Risto-cel is not approved by the end of 2027', 'ris0')}

# ---------------------------------------------------------------- rNPV sheet layout, one sheet per case
SUMR = KEYS+['lic', 'sale', 'sup', 'res', 'plat', 'gna', 'sbc', 'tax', 'capwc', 'shut']; COSTP = SUMR[6:]
SLAB = {**{k: n for k, n, _ in PROG}, 'lic': 'Partner money (Pfizer, Lilly), risk-weighted', 'sale': 'Sale of BEAM-302 if Beam stops it (sale value x chance the data hold)', 'sup': 'Less: development staff, plant and quality not tied to one drug', 'res': 'Less: early research, 2026 to 2036', 'plat': 'Plus: value that research creates (multiple x its cost)', 'gna': 'Less: company overhead', 'sbc': 'Less: stock compensation (unvested units already in the share count are not charged again)', 'tax': 'Less: tax on company profit, after losses', 'capwc': 'Less: capital spending and working capital, released at the end', 'shut': 'Plus: late losses avoided by closing the company after 2036'}
SR = {k: 6+i for i, k in enumerate(SUMR)}; R_OPS = 6+len(SUMR); R_CASH, R_OTH, R_DEBT, R_EQ, R_PS, R_SH = [R_OPS+i for i in range(1, 7)]
P_ROWS = ['pool', 'rate', 'trt', 'shr', 'pts', 'px', 'usales', 'prob', 'rev', 'cogs', 'sell', 'dev', 'mile', 'raw', 'sw', 'op']
K_ROWS = ['fac', 'lic', 'sale', 'sup', 'res', 'gna', 'sbc', 'awd', 'ebt', 'shut', 'nol', 'use', 'tax', 'cap', 'rv', 'cost', 'nwc', 'wc', 'tot', 'nv', 'plv', 'all']
R0 = R_SH+3; RT, RDF, RPI = R0+1, R0+2, R0+3
RP = {}; _r = RPI+2
for k in KEYS: RP[k] = {f: _r+1+i for i, f in enumerate(P_ROWS)}; RP[k]['h'] = _r; _r += len(P_ROWS)+2
RK = {k: _r+1+i for i, k in enumerate(K_ROWS)}; RK['h'] = _r
A_, Z_ = yc(Y0), yc(YN); rng = lambda r, t='': f'{t}${A_}${r}:${Z_}${r}'

def vps(E, m):
    """Value per share for equity E: options in two strike groups by the treasury method, warrants and stock units in full. Closed form, no circularity."""
    r = m.optr; N = f"({m.named['sh_basic']}+Shares!$B${r[2]})"; (n1, k1), (n2, k2) = [(f'Shares!$B${i}', f'Shares!$C${i}') for i in r[:2]]
    a, b, c = f'({E})/{N}', f'(({E})+{n1}*{k1})/({N}+{n1})', f'(({E})+{n1}*{k1}+{n2}*{k2})/({N}+{n1}+{n2})'
    return f'IF({a}<={k1},{a},IF({b}<={k2},{b},{c}))'

def case_sheet(si):
    n = CASES[si]
    def f(m, ws):
        t = f'rNPV_{n}'; m.title(t, f'Risk-adjusted value by drug, {n} case', 'US$ millions. Every sale and cost is multiplied by the chance of getting that far. 2026 column = fourth quarter only. No value is counted after 2050. Inputs come from the Inputs tab through the scenario sheet.')
        S = lambda k: f'{n}!$D${m.sr[k]}'; sc = lambda k, y: f"{n}!{L(m.col['fy', y-Y0])}${m.pos[k]}"; w = S('wacc'); V = m.G['valdate']; q4 = lambda y: '/4' if y == Y0 else ''
        m.sec(ws, 4, 'Value today', 6); m.head(ws, 5, ['Item', '', 'US$ m', 'Per share', '', ''])
        m.head(ws, R0, ['Line', 'Unit', 'PV today', '']+list(range(Y0, YN+1))); m.put(ws, RT, 1, 'Years from today (mid-year)'); m.put(ws, RDF, 1, 'Discount factor'); m.put(ws, RPI, 1, 'Price index (2026 = 1), the same for every drug')
        for y in range(Y0, YN+1):
            c, j = yc(y), C0+y-Y0; m.put(ws, RT, j, '=0' if y == Y0 else f'=(DATE({c}${R0},7,1)-{V})/365', '0.00'); m.put(ws, RDF, j, f'=1/(1+{w})^{c}{RT}', '0.000'); m.put(ws, RPI, j, '=1' if y == Y0 else f'={yc(y-1)}{RPI}*(1+{S("infl")})', '0.000')
        def row(r, lab, unit, fmt, fn, pv=False, bold=False):
            m.put(ws, r, 1, lab, bold=bold); m.put(ws, r, 2, unit)
            for y in range(Y0, YN+1): m.put(ws, r, C0+y-Y0, fn(y, yc(y), yc(y-1) if y > Y0 else None), fmt, bold=bold)
            if pv: m.put(ws, r, 3, f'=SUMPRODUCT({rng(r)},{rng(RDF)})', 'm', bold=True)
        h = f'${R0}'
        for k, name, _s in PROG:
            q = RP[k]; s = lambda x, k=k: S(f'{k}_{x}'); m.sec(ws, q['h'], name, C0+NY-1); loe = lambda c, s=s: f'(1-{S("ero")})^MAX(0,{c}{h}-{s("launch")}-{s("ex")}+1)*(1-{s("fd")})^MAX(0,{c}{h}-{s("fy")})'
            row(q['pool'], 'US patients left to treat, start of year', '#', 'n0', lambda y, c, p: f'={s("pool")}' if y == Y0 else f'={p}{q["pool"]}-{p}{q["trt"]}+{s("new")}'+q4(y-1))
            st = '2026' if k == 'ris' else f'({s("launch")}-0.5)'
            row(q['rate'], 'Share of them treated in the year, all brands', '%', '0.0%', lambda y, c, p: f'={s("u0")}/{s("pool")}+({s("r1")}-{s("u0")}/{s("pool")})*MIN(1,MAX(0,({c}{h}-{st})/{s("n")}))')
            row(q['trt'], 'US patients treated, all brands', '#', 'n0', lambda y, c, p: f'={c}{q["pool"]}*{c}{q["rate"]}'+q4(y)); row(q['shr'], 'Beam share, incl. loss of exclusivity and easier rivals', '%', 'p', lambda y, c, p: f'=IF({c}{h}<{s("launch")},0,({s("s0")}+({s("s1")}-{s("s0")})*MIN(1,({c}{h}-{s("launch")})/{s("sn")}))*{loe(c)})')
            row(q['pts'], 'US patients treated by Beam', '#', 'n0', lambda y, c, p: f'={c}{q["trt"]}*{c}{q["shr"]}'); px = f'{s("yrs")}*{m.G["aug"]}*(1-{s("dsc")})' if k == 'aat' else s('px')
            row(q['px'], 'Net price per patient (US$ thousands)', '$k', 'n0', lambda y, c, p: f'={px}*{c}{RPI}'); row(q['usales'], 'Worldwide sales if approved', '$m', 'm', lambda y, c, p: f'={c}{q["pts"]}*{c}{q["px"]}/1000*(1+{s("exus")})')
            row(q['prob'], 'Chance of being on the market', '%', 'p', lambda y, c, p: f'=IF({c}{h}>={s("launch")},{s("p1")}*{s("p2")}*{s("p3")},0)'); row(q['rev'], 'Sales x chance', '$m', 'm', lambda y, c, p: f'={c}{q["usales"]}*{c}{q["prob"]}', pv=True)
            row(q['cogs'], 'Less cost of goods and royalties', '$m', 'm', lambda y, c, p: f'={c}{q["rev"]}*({s("cogs")}+{S("roy")}'+(f'+{S("roy2")}*({c}{h}<=2038)' if k == 'aat' else '')+')', pv=True)
            row(q['sell'], 'Less selling cost (40% of the fixed part in the year before launch)', '$m', 'm', lambda y, c, p: f'={s("vs")}*{c}{q["rev"]}+{s("fix")}*{c}{RPI}*IF({c}{h}>={s("launch")},{c}{q["prob"]}*{loe(c)},IF({c}{h}={s("launch")}-1,0.4*{s("p1")}*{s("p2")},0))', pv=True)
            row(q['dev'], 'Less trial cost x chance of reaching the stage'+(' (after the 2028 data, only if they hold)' if k == 'aat' else ''), '$m', 'm', lambda y, c, p: f'={s("sta")}/4' if y == Y0 else f'=IF({c}{h}<{s("p3s")},{s("sta")},0)+IF(AND({c}{h}>={s("p3s")},{c}{h}<{s("launch")}),{s("p1")}*{s("p3c")}/({s("launch")}-{s("p3s")})'+(f'*IF({c}{h}>{s("gy")},{s("p2")},1)' if k == 'aat' else '')+f',0)+IF({c}{h}<{s("launch")}+5,{s("post")}*{c}{q["prob"]},0)', pv=True)
            row(q['mile'], 'Less milestones to licensors x chance', '$m', 'm', lambda y, c, p: f'=IF({c}{h}={s("launch")},{s("mil")}*{c}{q["prob"]},0)', pv=True); row(q['raw'], 'Profit before company costs and tax if the drug always goes ahead', '$m', 'm', lambda y, c, p: f'={c}{q["rev"]}-{c}{q["cogs"]}-{c}{q["sell"]}-{c}{q["dev"]}-{c}{q["mile"]}', pv=True)
            row(q['sw'], 'Go ahead? PV column: 1 = worth paying for from the decision year on'+(' (from the GoStop tab, company costs counted)' if k in GSK else '')+'. Yearly: 0 also when a drug past its fifth year loses money', 'x', 'i', lambda y, c, p: f'=IF({c}{h}>={s("gy")},$C{q["sw"]},1)*IF(AND({c}{h}>{s("launch")}+4,{c}{q["raw"]}<0),0,1)'); m.put(ws, q['sw'], 3, f"=GoStop!${GSK[k]}${gsr(si, 'base')}" if k in GSK else f'=IF(SUMPRODUCT(({rng(R0)}>={s("gy")})*{rng(q["raw"])}*{rng(RDF)})>0,1,0)', 'i', bold=True)
            row(q['op'], 'Profit before company costs and tax, after that decision', '$m', 'm', lambda y, c, p: f'={c}{q["raw"]}*{c}{q["sw"]}', pv=True, bold=True)
        q = RK; m.sec(ws, q['h'], 'Company level', C0+NY-1); a = RP['aat']; tail = lambda k, y, c, p, g: f'{sc(k, y)}*{c}{q["fac"]}' if y <= 2036 else g
        row(q['fac'], 'Company size from 2029: shrinks if BEAM-302 fails or is stopped (weighted by that chance)', 'x', '0.00', lambda y, c, p: '=1' if y < 2029 else f'=1-{S("cut")}*(1-{S("aat_p1")}*{S("aat_p2")}*{S("aat_p3")}*$C{a["sw"]})')
        row(q['lic'], 'Partner money (already risk-weighted)', '$m', 'm', lambda y, c, p: f'={sc("lic_d", y)}' if y <= 2036 else f'={p}{q["lic"]}*(1+{S("t_lic")})', pv=True)
        row(q['sale'], 'Sale of BEAM-302 if Beam stops it, x chance the data hold', '$m', 'm', lambda y, c, p: f'=IF({c}{h}={S("aat_gy")},(1-$C{a["sw"]})*{S("aat_sale")}*{S("aat_p1")}*{S("aat_p2")},0)', pv=True)
        row(q['sup'], 'Development staff, plant and quality not tied to one drug', '$m', 'm', lambda y, c, p: '='+tail('sup_d', y, c, p, f'{p}{q["sup"]}*(1+{S("t_oh")})'), pv=True); row(q['res'], 'Early research (no new spending modeled after 2036, and no new value)', '$m', 'm', lambda y, c, p: '='+tail('res_d', y, c, p, '0'), pv=True)
        row(q['gna'], 'Overhead', '$m', 'm', lambda y, c, p: '='+tail('gna_d', y, c, p, f'{p}{q["gna"]}*(1+{S("t_oh")})'), pv=True); row(q['sbc'], 'Stock compensation', '$m', 'm', lambda y, c, p: '='+tail('sbc_pct', y, c, p, f'{p}{q["sbc"]}*(1+{S("t_oh")})'), pv=True)
        row(q['awd'], 'Of that, cost of unvested stock units already in the share count: not charged again', '$m', 'm', lambda y, c, p: f'=MIN({c}{q["sbc"]},{spread(S, y)})', pv=True)
        row(q['ebt'], 'Company profit before tax', '$m', 'm', lambda y, c, p: '='+'+'.join(f'{c}{RP[k]["op"]}' for k in KEYS)+f'+{c}{q["lic"]}+{c}{q["sale"]}-{c}{q["sup"]}-{c}{q["res"]}-{c}{q["gna"]}-{c}{q["sbc"]}', pv=True, bold=True)
        row(q['shut'], 'Losses avoided by closing the company once the drugs have faded (after 2036)', '$m', 'm', lambda y, c, p: '=0' if y <= 2036 else f'=MAX(0,-{c}{q["ebt"]})', pv=True)
        row(q['nol'], 'Tax losses left at year end', '$m', 'm', lambda y, c, p: '='+(S('nol0') if y == Y0 else f'{p}{q["nol"]}')+f'+MAX(0,-{c}{q["ebt"]}-{c}{q["shut"]})-{c}{q["use"]}'); row(q['use'], 'Tax losses used', '$m', 'm', lambda y, c, p: '=0' if y == Y0 else f'=MIN({p}{q["nol"]},{S("nol_lim")}*MAX(0,{c}{q["ebt"]}))')
        row(q['tax'], 'Tax on company profit', '$m', 'm', lambda y, c, p: f'={S("tax_rate")}*(MAX(0,{c}{q["ebt"]})-{c}{q["use"]})', pv=True); row(q['cap'], 'Capital spending', '$m', 'm', lambda y, c, p: f'={sc("capex_core", y)}' if y <= 2036 else f'=IF({c}{q["shut"]}>0,0,{sc("capex_core", 2036)}*(1+{S("t_oh")})^{y-2036})', pv=True)
        row(q['rv'], 'Revenue, all drugs after the go or stop decision', '$m', 'm', lambda y, c, p: '='+'+'.join(f'{c}{RP[k]["rev"]}*{c}{RP[k]["sw"]}' for k in KEYS)+f'+{c}{q["lic"]}+{c}{q["sale"]}'); wr = f'({sc("ar_pct", 2036)}+{sc("inv_pct", 2036)})'
        row(q['cost'], 'Cash costs that payables follow (2026 = one quarter)', '$m', 'm', lambda y, c, p: f'={c}{q["sup"]}+{c}{q["res"]}+{c}{q["gna"]}+'+'+'.join(f'({c}{RP[k]["cogs"]}+{c}{RP[k]["sell"]}+{c}{RP[k]["dev"]})*{c}{RP[k]["sw"]}' for k in KEYS)); z36 = f'${yc(2036)}{q["cost"]}'
        row(q['nwc'], 'Working capital at year end: receivables and stock less payables. Cleared when the company closes and in 2050', '$m', 'm', lambda y, c, p: '='+'+'.join(sc(k, y) for k in ('ar', 'inv', 'oca'))+'-'+'-'.join(sc(k, y) for k in ('ap', 'cl', 'ocl')) if y <= 2036 else f'=-{S("lease_c")}' if y == YN else f'=-{S("lease_c")}+IF({c}{q["shut"]}>0,0,{wr}*{c}{q["rv"]}+({sc("oca", 2036)}-{sc("ap", 2036)}-{sc("ocl", 2036)}+{S("lease_c")})*{c}{q["cost"]}/{z36})')
        row(q['wc'], 'Increase in working capital (negative = cash released)', '$m', 'm', lambda y, c, p: f'={sc("dnwc", y)}' if y <= 2036 else f'={c}{q["nwc"]}-{p}{q["nwc"]}', pv=True); row(q['tot'], 'Total cash flow after tax, before interest', '$m', 'm', lambda y, c, p: f'={c}{q["ebt"]}+{c}{q["shut"]}-{c}{q["tax"]}-{c}{q["cap"]}-{c}{q["wc"]}+{c}{q["awd"]}', pv=True, bold=True)
        row(q['nv'], 'Value at year end of later cash flows', '$m', 'm', lambda y, c, p: '=0' if y == YN else f'=({yc(y+1)}{q["nv"]}+{yc(y+1)}{q["tot"]}*(1+{w})^0.5)/(1+{w})'); row(q['plv'], 'Value of what early research has created and will create', '$m', 'm', lambda y, c, p: f'=$C${SR["plat"]}*(1+{w})^((DATE({c}{h},12,31)-{V})/365)'); row(q['all'], 'Value of the business at year end', '$m', 'm', lambda y, c, p: f'={c}{q["nv"]}+{c}{q["plv"]}', bold=True)
        fdv = {**{k: f'=C{RP[k]["op"]}' for k in KEYS}, **{k: f'=C{q[k]}' for k in ('lic', 'sale', 'shut')}, 'sbc': f'=C{q["awd"]}-C{q["sbc"]}', **{k: f'=-C{q[k]}' for k in ('sup', 'res', 'gna', 'tax')}, 'plat': f'={S("pmul")}*C{q["res"]}', 'capwc': f'=-C{q["cap"]}-C{q["wc"]}'}
        for k in SUMR: m.put(ws, SR[k], 1, SLAB[k]); m.put(ws, SR[k], 3, fdv[k], 'm')
        m.put(ws, R_OPS, 1, 'Value of the business', bold=True); m.put(ws, R_OPS, 3, f'=SUM(C6:C{R_OPS-1})', 'm', bold=True); m.put(ws, R_CASH, 1, 'Cash and securities, 30 September 2026 (no restricted cash)'); m.put(ws, R_CASH, 3, f"={n}!{L(m.col['aq', m.ppy-1])}{m.pos['cash']}", 'm')
        m.put(ws, R_OTH, 1, 'Other claims, net: success payments, acquisition payments, Orbital escrow'); m.put(ws, R_OTH, 3, f'=-{S("other_claims")}', 'm'); m.put(ws, R_DEBT, 1, 'Less: Sixth Street loan at carrying value (floating rate signed in 2026, so worth about par)'); m.put(ws, R_DEBT, 3, f"=-{m.G['open_debt_ss']}", 'm')
        m.put(ws, R_EQ, 1, 'Equity value', bold=True); m.put(ws, R_EQ, 3, f'=SUM(C{R_OPS}:C{R_DEBT})', 'm', bold=True); m.put(ws, R_PS, 1, 'VALUE PER SHARE', bold=True); m.put(ws, R_PS, 3, f"=MAX(0.01,{vps(f'C{R_EQ}', m)})", 'px', bold=True); m.put(ws, R_PS, 5, 'Options by the treasury method at this value. Warrants and stock units in full', italic=True); m.put(ws, R_SH, 1, 'Shares used (m)'); m.put(ws, R_SH, 3, f"=IF(C{R_EQ}>0,C{R_EQ}/C{R_PS},{m.named['sh_basic']}+Shares!$B${m.optr[2]})", 'm')
        for r in range(6, R_EQ+1): m.put(ws, r, 4, f'=C{r}/$C${R_SH}', 'px')
        ws.column_dimensions['A'].width = 70; ws.column_dimensions['B'].width = 6
        for x in 'CD': ws.column_dimensions[x].width = 11
        for j in range(C0, C0+NY): ws.column_dimensions[L(j)].width = 9.5
        ws.freeze_panes = 'D6'
        m.checks += [(f'{n}: rNPV company profit ties to the income statement (EBITDA after stock comp) FY27-FY36', '='+'+'.join(f"ABS({t}!{yc(y)}{q['ebt']}-{sc('ebitda', y)})" for y in range(2027, 2037))+'<0.05'), (f'{n}: sum of parts ties to discounted total cash flow plus platform', f'=ABS({t}!C{R_OPS}-{t}!C{q["tot"]}-{t}!C{SR["plat"]})<0.05'),
            (f'{n}: rNPV value is the scenario value', f"=ABS({t}!C{R_PS}-{m.val(n, 'val')})<0.01"), (f'{n}: revenue in the statements ties to the rNPV tab FY27-FY36', '='+'+'.join(f"ABS({sc('rev', y)}-{t}!{yc(y)}{q['lic']}-{t}!{yc(y)}{q['sale']}-"+'-'.join(f'{t}!{yc(y)}{RP[k]["rev"]}*{t}!{yc(y)}{RP[k]["sw"]}' for k in KEYS)+')' for y in range(2027, 2037))+'<0.05'),
            (f'{n}: no drug treats more patients than exist', '=MIN('+','.join(rng(RP[k]['pool'], t+'!') for k in KEYS)+')>=0')]
    return f

def hook(m, ws):
    """Runs after the scenario sheets are laid out: links them to the rNPV sheets, then writes the summary tab."""
    r1 = int(m.named['opt_n'].split('!')[1].split(':')[0].split('$')[-1]); m.optr = (r1, r1+1, r1+2)      # rows of the two option groups and the stock units on Shares
    pos, col = m.pos, m.col; fy = lambda y: L(col['fy', y]); fq = lambda i: L(col['fq', i]); lastA = L(col['aq', m.ppy-1])
    link = {**{f'{k}_{b}': (RP[k][a], None if a in ('pts', 'usales', 'trt') else RP[k]['sw']) for k in KEYS for b, a in (('n', 'pts'), ('t', 'trt'), ('u', 'usales'), ('r', 'rev'), ('c', 'cogs'), ('s', 'sell'), ('d', 'dev'), ('m', 'mile'))}, **{f'e_{k}': (RK[k], None) for k in ('sup', 'res', 'gna')}, 'aat_x': (RK['sale'], None), 'rsu_d': (RK['awd'], None), 'tot_nv': (RK['all'], None), 'rn_tot': (RK['tot'], None)}
    for n in CASES:
        t = f'rNPV_{n}'; s = m.sheets[n]
        for k, (r, sw) in link.items():
            for y in range(m.Y): m.put(s, pos[k], col['fy', y], f'={t}!{yc(Y0+y)}{r}'+(f'*{t}!{yc(Y0+y)}{sw}' if sw else ''), 'm')
        for k, r in {**{f'v_{k}': SR[k] for k in SUMR}, 'v_ops': R_OPS, 'v_cash': R_CASH, 'v_oth': R_OTH, 'v_debt': R_DEBT}.items():
            for y in range(m.Y): s.cell(pos[k], col['fy', y]).value = None
            m.put(s, pos[k], col['fy', 0], f'={t}!C{r}', 'm')
        # balances that do not follow revenue while there is almost none: glide to a dollar target instead of a ratio
        for k, lab in (('oca', 'Other current assets'), ('ap', 'Payables'), ('cl', 'Contract liabilities'), ('ocl', 'Accrued and other current liabilities')):
            m.put(s, pos[k+'_p'], 1, lab+' as multiple of revenue (shown only, not a driver)'); m.put(s, pos[k], 1, lab+' (moves to the yearly dollar target on Inputs)')
            for i in range(m.nq):
                c = fq(i); p = fq(i-1) if i else lastA; m.put(s, pos[k], col['fq', i], f"={p}{pos[k]}+({fy(m.qfy[i])}${pos[k+'_pct']}-{p}{pos[k]})/{c}8", 'm'); m.put(s, pos[k+'_p'], col['fq', i], f"={c}{pos[k]}/{c}{pos['ttm']}", 'x')
            m.put(s, pos[k+'_p'], col['aq', m.ppy-1], f"={lastA}{pos[k]}/{lastA}{pos['ttm']}", 'x')
            for y in range(3, m.Y): m.put(s, pos[k], col['fy', y], f"={fy(y)}{pos[k+'_pct']}", 'm'); m.put(s, pos[k+'_p'], col['fy', y], f"={fy(y)}{pos[k]}/{fy(y)}{pos['rev']}", 'x')
            for y in range(3): s.cell(pos[k+'_p'], col['fy', y]).number_format = F['x']
        for y in range(1, m.Y):                     # payables, accruals and prepaid costs follow cash costs, so a shrinking company pays them down
            ra = f"{t}!{yc(Y0+y)}{RK['cost']}/({t}!{yc(Y0)}{RK['cost']}*4)"; le = f"{n}!$D${m.sr['lease_c']}"
            for k in ('ap', 'oca'): m.put(s, pos[k+'_pct'], col['fy', y], f"=${fy(0)}{pos[k+'_pct']}*{ra}", 'm')
            m.put(s, pos['ocl_pct'], col['fy', y], f"={le}+(${fy(0)}{pos['ocl_pct']}-{le})*{ra}", 'm')
        sb = lambda y: f'{t}!{yc(Y0+y)}${RK["sbc"]}'
        for i in range(m.nq): m.put(s, pos['sbc'], col['fq', i], f"={sb(m.qfy[i])}/{fq(i)}7", 'm')
        for y in range(3, m.Y): m.put(s, pos['sbc'], col['fy', y], '='+sb(y), 'm')
        def fix_sh(c, d):                           # units already in the share count are not issued a second time
            v = s.cell(pos['sh'], c).value; a = f"{L(c)}{pos['sbc']}*"; assert isinstance(v, str) and v.count(a) == 1, v; s.cell(pos['sh'], c).value = v.replace(a, f"({L(c)}{pos['sbc']}-{d})*")
        for i in range(m.nq): fix_sh(col['fq', i], f"{fy(m.qfy[i])}{pos['rsu_d']}/{fq(i)}7")
        for y in range(3, m.Y): fix_sh(col['fy', y], f"{fy(y)}{pos['rsu_d']}")
        A = m.A[n]                                  # exit values: the same rNPV rolled forward, not a multiple
        for q_, y in (('e5', 5), ('e10', 10)):
            r = int(A[q_].split('$')[-1]); m.put(s, r, 1, f'Value of the business at end {m.fyl[y]}: rNPV of all later cash flows'); m.put(s, r, 4, f'={fy(y)}{pos["tot_nv"]}', 'm'); m.put(s, r, 5, 'Replaces the exit multiple, which means nothing for a company at this stage', italic=True)
        s.row_dimensions.group(9, 8+len(m.c['scalars']), outline_level=1, hidden=True); s.sheet_properties.outlinePr.summaryBelow = False
        m.put(s, 2, 1, m.c['case_story'][n]+'  [Rows 9 to %d hold the constants and are folded: click + at the left edge to open.]' % (8+len(m.c['scalars'])))
    summary_tab(m, ws)

def spread(S, y): return f'{S("rsu_c")}*(MIN({S("rsu_y")},{y-Y0+.25})-MIN({S("rsu_y")},{max(0, y-Y0-.75)}))/{S("rsu_y")}'
def wavg(m, cells): return '='+'+'.join(f"{n}!$D${m.sr['prob']}*{c}" for n, c in zip(CASES, cells))

def summary_tab(m, ws):
    m.title('rNPV', 'Main valuation: sum of risk-adjusted parts', 'Each cell links to the three rNPV case tabs. The cases are different states of the world; the chance of success inside a case is the chance given that state.')
    r = 4; m.sec(ws, r, 'A. Value per share by part', 9); r += 1; m.head(ws, r, ['Part', *CASES, 'Weighted', '', 'Bear US$ m', 'Base US$ m', 'Bull US$ m']); X = m.X = {}
    def line(lab, fn, fmt='px', bold=False, note='', dollars=None):
        nonlocal r; r += 1; m.put(ws, r, 1, lab, bold=bold)
        for j, n in enumerate(CASES):
            m.put(ws, r, 2+j, fn(n), fmt, bold=bold)
            if dollars: m.put(ws, r, 7+j, dollars(n), 'm0', bold=bold)
        m.put(ws, r, 5, wavg(m, [f'{x}{r}' for x in 'BCD']), fmt, bold=bold)
        if note: m.put(ws, r, 6, note, italic=True)
        return r
    for lab, rr in [(SLAB[k], SR[k]) for k in SUMR]+[('Value of the business', R_OPS), ('Cash and securities', R_CASH), ('Other claims, net', R_OTH), ('Sixth Street loan', R_DEBT)]: line(lab, lambda n: f'=rNPV_{n}!D{rr}', bold=rr == R_OPS, dollars=lambda n: f'=rNPV_{n}!C{rr}')
    X['val'] = line('VALUE PER SHARE', lambda n: f'=rNPV_{n}!C{R_PS}', bold=True, dollars=lambda n: f'=rNPV_{n}!C{R_EQ}')
    S = lambda n, k: f'{n}!$D${m.sr[k]}'; E = lambda n, d='0': vps(f'(rNPV_{n}!$C${R_EQ}+({d}))', m)
    r += 2; m.sec(ws, r, 'B. Early research: its cost beside the value it creates', 9); r += 1; m.head(ws, r, ['US$ m, present value', *CASES, 'Weighted'])
    line('Early research cost, 2026 to 2036', lambda n: f'=rNPV_{n}!C{SR["res"]}', 'm0'); line('Value created per dollar spent (my assumption)', lambda n: '='+S(n, 'pmul'), 'x'); line('Value created', lambda n: f'=rNPV_{n}!C{SR["plat"]}', 'm0'); X['pnet'] = line('Net', lambda n: f'=rNPV_{n}!C{SR["plat"]}+rNPV_{n}!C{SR["res"]}', 'm0', True)
    line('Net, per share', lambda n: f'=rNPV_{n}!D{SR["plat"]}+rNPV_{n}!D{SR["res"]}'); r += 1; m.put(ws, r, 1, 'Beam\'s own record: losses to date, US$ m'); m.put(ws, r, 2, m.c['accdef'], 'm0', '0000FF'); m.put(ws, r, 6, 'Accumulated deficit, balance sheet 30 Sep 2026. The market pays about this much for everything it produced', italic=True); r += 1; m.put(ws, r, 1, 'Price of the business today / losses to date'); m.put(ws, r, 2, f"=({m.named['mktcap']}-rNPV_Base!C{R_CASH}-rNPV_Base!C{R_DEBT})/B{r-1}", 'x'); X['rec'] = r
    r += 2; m.sec(ws, r, 'C. Chance of approval against industry base rates', 9); r += 1; m.head(ws, r, ['Drug', *CASES, 'Weighted', 'Base rate', 'Stage today', '', 'Base-rate group (2011-2020)']); X['pr'] = {}
    for k, nm, _ in PROG:
        X['pr'][k] = line(nm, lambda n: '='+'*'.join(S(n, f'{k}_{x}') for x in ('p1', 'p2', 'p3')), 'p'); m.put(ws, r, 6, STAGE[k][1], 'p', '0000FF'); m.put(ws, r, 7, STAGE[k][0]); m.put(ws, r, 9, STAGE[k][2])
    r += 1; m.head(ws, r, ['Chance that Beam sells it: approved, and not stopped in that case', *CASES, 'All cases']); X['ps'] = {}
    for k, nm, _ in PROG: X['ps'][k] = line(nm, lambda n: '='+'*'.join(S(n, f'{k}_{x}') for x in ('p1', 'p2', 'p3'))+f'*rNPV_{n}!$C{RP[k]["sw"]}', 'p')
    r += 1; m.put(ws, r, 1, 'Source: '+BIO+'. The first table is the chance if every case went ahead. The second is what the value contains, because the bear case stops drugs that no longer pay.', italic=True)
    r += 2; m.sec(ws, r, 'D. Peak sales if approved', 9); r += 1; m.head(ws, r, ['Drug, US$ m', *CASES, 'Weighted', 'Base, 2026 money', 'Base launch', 'Most US patients in a year, base', 'Does it go ahead? (Bear, Base, Bull)']); X['pk'] = {}
    for k, nm, _ in PROG:
        X['pk'][k] = line(nm, lambda n: f"=MAX({rng(RP[k]['usales'], f'rNPV_{n}!')})", 'm0'); u = rng(RP[k]['usales'], 'rNPV_Base!'); m.put(ws, r, 6, f"=SUMPRODUCT(MAX({u}/{rng(RPI, 'rNPV_Base!')}))", 'm0'); m.put(ws, r, 7, '='+S('Base', k+'_launch'), 'i'); m.put(ws, r, 8, f"=MAX({rng(RP[k]['pts'], 'rNPV_Base!')})", 'n0'); m.put(ws, r, 9, '='+'&" / "&'.join(f'IF(rNPV_{n}!C{RP[k]["sw"]}=1,"yes","no")' for n in CASES))
    r += 2; m.sec(ws, r, 'E. Discount rate: value per share', 9); r += 1; m.head(ws, r, ['Discount rate', *CASES, 'Weighted']); X['dr'] = {}
    for d in (.08, .09, .10, .11, .12, .13, .14):
        def fn(n):
            t = f'rNPV_{n}!'; return f"=MAX(0.01,{vps(f'(SUMPRODUCT({rng(RK["tot"], t)}+{S(n, "pmul")}*{rng(RK["res"], t)},(1+$A{r})^(-{rng(RT, t)}))+SUM({t}$C${R_CASH}:$C${R_DEBT}))', m)})"
        X['dr'][d] = line(d, fn); m.put(ws, r, 1, d, 'p', '0000FF')
    m.checks.append(('rNPV discount-rate table ties to the base case at 11%', f"=OR(ABS(rNPV!C{X['dr'][.11]}-rNPV!C{X['val']})<0.02,ABS({S('Base', 'wacc')}-0.11)>0.00001)"))
    r += 2; m.sec(ws, r, 'F. Simple sums to check the answer', 9); r += 1; m.head(ws, r, ['Per share, US$', *CASES, 'Weighted'])
    bs = lambda n, ks: '+'.join(f'rNPV_{n}!$C${SR[k]}' for k in ks); X['g1'] = line('Cash less loan and claims, nothing else', lambda n: f"={E(n, f'-rNPV_{n}!$C${R_OPS}')}"); X['g2'] = line('Plus the drugs and partner money before any company cost or tax (nobody can collect this)', lambda n: f"={E(n, f'-({bs(n, COSTP)})')}")
    X['g3'] = line('If a buyer removed half of development staff, early research, overhead and stock pay (same test as CRSP)', lambda n: f"={E(n, f'-0.5*({bs(n, ["sup", "res", "gna", "sbc"])})')}", note='Keeps the full value of early research, as in the CRSP model. Before the buyer\'s own costs. Tax held at my figure')
    y3 = L(m.col['fy', 3]); X['wind'] = line('Company wound up at the end of FY28: cash after loan, leases (143.5) and 75 of closing costs, discounted', lambda n: f"=MAX(0,({n}!{L(m.col['fy', 2])}{m.pos['cash']}-{n}!{L(m.col['fy', 2])}{m.pos['debt']}-143.5-75)/{n}!{L(m.col['fy', 2])}{m.pos['sh']}/(1+{S(n, 'wacc')})^(({n}!{L(m.col['fy', 2])}$5-{m.G['valdate']})/365))", note='Not used in any value. Shows what is left if both drugs fail and the board stops')
    X['ov'] = line('Unvested units: what counting them twice would cost (they are in the share count, and 81.6 of their cost is not booked yet)', lambda n: f"={E(n)}-{E(n, f'-rNPV_{n}!$C${RK["awd"]}')}", note='Fixed: that cost is taken out of future stock pay')
    ws.column_dimensions['A'].width = 78
    for c in 'BCDE': ws.column_dimensions[c].width = 12
    for c in 'FGHI': ws.column_dimensions[c].width = 17
    ws.freeze_panes = 'B4'

# ---------------------------------------------------------------- tests: each one rebuilds company profit, losses and tax for every year
def block(m, ws, r, n, ebt, plat=None, rate=None):
    """Three rows from r: profit, tax losses, tax. Returns the value-per-share formula. ebt(y, column) -> formula text."""
    t = f'rNPV_{n}!'; S = lambda k: f'{n}!$D${m.sr[k]}'
    for y in range(Y0, YN+1):
        c, j = yc(y), C0+y-Y0+6; me = L(j); pv = L(j-1); m.put(ws, r, j, '='+(ebt(y, c) if y <= 2036 else f'MAX(0,{ebt(y, c)})'), 'm0')
        m.put(ws, r+2, j, '=0' if y == Y0 else f'={S("tax_rate")}*(MAX(0,{me}{r})-MIN({pv}{r+1},{S("nol_lim")}*MAX(0,{me}{r})))', 'm0'); m.put(ws, r+1, j, f'={S("nol0")}+MAX(0,-{me}{r})' if y == Y0 else f'={pv}{r+1}+MAX(0,-{me}{r})-MIN({pv}{r+1},{S("nol_lim")}*MAX(0,{me}{r}))', 'm0')
    a, z = L(C0+6), L(C0+6+NY-1); x = lambda i: f'${a}${r+i}:${z}${r+i}'
    pl = plat or f'{t}$C${SR["plat"]}'
    return f"MAX(0.01,{vps(f'(SUMPRODUCT({x(0)}-{x(2)}-{rng(RK["cap"], t)}-{rng(RK["wc"], t)}+{rng(RK["awd"], t)},{rng(RDF, t)})+{pl}+SUM({t}$C${R_CASH}:$C${R_DEBT}))', m)})"

def gostop(m, ws):
    m.title('GoStop', 'Is each lead drug worth carrying on with, once company costs are counted?', 'Each row values four choices with company cost, tax losses, tax and working capital rebuilt for every year (working rows from column K). The rNPV tabs take their decision from the "As modeled" rows. BEAM-301 and BEAM-304 are small and add no company cost, so they decide on their own profit.')
    m.sec(ws, 4, 'A. Equity value of the four choices, US$ m, and the best one', 10); rw = 80; m.head(ws, rw-2, ['Working rows (columns K to AI are 2026 to 2050)']); X0 = C0+6; a_, z_ = L(X0), L(X0+NY-1); X = lambda r: f'${a_}${r}:${z_}${r}'; Q = lambda k: f'{k}'
    for i, n in enumerate(CASES):
        t = f'rNPV_{n}!'; S = lambda k: f'{n}!$D${m.sr[k]}'; sc = lambda k, y: f"{n}!{L(m.col['fy', y-Y0])}${m.pos[k]}"; hd = gsr(i, 'base')-1; DF = rng(RDF, t); yr = lambda c: f'{t}{c}${R0}'
        m.head(ws, hd, [f'{n} case', 'Both go on', 'BEAM-302 only', 'Risto-cel only', 'Neither', 'Best choice, value per share', 'Change against as modeled', 'BEAM-302 goes on?', 'Risto-cel goes on?', 'Per share, decision as modeled'])
        def wrow(lab, fn, fmt='m0'):
            nonlocal rw; rw += 1; m.put(ws, rw, 1, f'{n}: {lab}')
            for y in range(Y0, YN+1): m.put(ws, rw, X0+y-Y0, '='+fn(y, yc(y), L(X0+y-Y0), L(X0+y-Y0-1)), fmt)
            return rw
        q = RK; O = wrow('profit from BEAM-301, BEAM-304 and partners', lambda y, c, me, p: f'{t}{c}{RP["gsd"]["op"]}+{t}{c}{RP["pku"]["op"]}+{t}{c}{q["lic"]}'); OR = wrow('their revenue', lambda y, c, me, p: '+'.join(f'{t}{c}{RP[k]["rev"]}*{t}{c}{RP[k]["sw"]}' for k in ('gsd', 'pku'))+f'+{t}{c}{q["lic"]}')
        C1 = wrow('development staff, overhead and stock pay at full size', lambda y, c, me, p: '+'.join(sc(k, y) for k in ('sup_d', 'gna_d', 'sbc_pct')) if y <= 2036 else f'{p}{rw}*(1+{S("t_oh")})'); C2 = wrow('early research at full size', lambda y, c, me, p: sc('res_d', y) if y <= 2036 else '0')
        CP = wrow('capital spending', lambda y, c, me, p: sc('capex_core', y) if y <= 2036 else f'{p}{rw}*(1+{S("t_oh")})'); pct = lambda y: f'({sc("ar_pct", min(y, 2036))}+{sc("inv_pct", min(y, 2036))})'; W = wrow('cost today of holding a dollar of working capital through the year', lambda y, c, me, p: '0' if y == YN else f'{t}{c}{RDF}-{t}{yc(y+1)}{RDF}', '0.0000'); N0 = f'({sc("ap_pct", Y0)}+{sc("ocl_pct", Y0)}-{S("lease_c")}-{sc("oca_pct", Y0)})'
        OC = wrow('cash costs of BEAM-301 and BEAM-304', lambda y, c, me, p: '+'.join(f'({t}{c}{RP[k]["cogs"]}+{t}{c}{RP[k]["sell"]}+{t}{c}{RP[k]["dev"]})*{t}{c}{RP[k]["sw"]}' for k in ('gsd', 'pku'))); BC = f'(4*{t}${yc(Y0)}${q["cost"]})'
        SB = f"{n}!{L(m.col['fy', 0])}${m.pos['sbc_pct']}"; pr = lambda k: f'{S(k+"_p1")}*{S(k+"_p2")}*{S(k+"_p3")}'
        for v, lab in VAR:
            nP = {'hold': f'({S("aat_p1")}*{S("aat_p3")})', 'aat1': '1', 'both': '1', 'aat0': '0'}.get(v, f'({pr("aat")})'); nR = {'ris1': '1', 'both': '1', 'ris0': '0'}.get(v, f'({pr("ris")})'); pre = f'(1/{S("aat_p2")}-1)' if v in ('hold', 'aat1', 'both') else '0'; sp = '1' if pre != '0' else '0' if v == 'aat0' else f'{S("aat_p1")}*{S("aat_p2")}'
            D = {}
            for k, new, dx in (('aat', nP, {'pxa+': .25, 'pxa-': -.25}.get(v, 0)), ('ris', nR, .25 if v == 'pxr+' else 0)):
                z = RP[k]; LA = S(k+'_launch'); f = f'{new}/({pr(k)})'; mg = lambda c: f'({t}{c}{z["rev"]}-{t}{c}{z["cogs"]}-{S(k+"_vs")}*{t}{c}{z["rev"]})'
                def raw(y, c, me, p):
                    g = f'({t}{c}{z["raw"]}+{dx}*{mg(c)})*{f}'; e = f'{t}{c}{z["raw"]}'+(f'-{pre}*({t}{c}{z["sell"]}+({yr(c)}>{S("aat_gy")})*{t}{c}{z["dev"]})' if k == 'aat' and pre != '0' else '')
                    return f'IF({yr(c)}<{LA},{e},IF({yr(c)}>{LA}+4,MAX(0,{g}),{g}))'
                a = wrow(f'{lab}: {k} profit before company costs', raw); D[k] = (a, wrow(f'{lab}: {k} revenue', lambda y, c, me, p: f'IF(AND({yr(c)}>{LA}+4,{me}{a}=0),0,{t}{c}{z["rev"]}*(1+{dx})*{f})'),
                    wrow(f'{lab}: {k} cash costs', lambda y, c, me, p: f'IF({yr(c)}<{LA},{t}{c}{z["sell"]}+{t}{c}{z["dev"]},IF(AND({yr(c)}>{LA}+4,{me}{a}=0),0,({t}{c}{z["cogs"]}*(1+{dx})+{t}{c}{z["sell"]}+{dx}*{S(k+"_vs")}*{t}{c}{z["rev"]}+{t}{c}{z["dev"]})*{f}))'))
            row = gsr(i, v); m.put(ws, row, 1, lab, bold=v == 'base')
            for j, (go, gr) in enumerate(((1, 1), (1, 0), (0, 1), (0, 0))):
                fac = f'(1-{S("cut")}*(1-{nP}*{go}))'; on = lambda k, g, c: '1' if g else f'({yr(c)}<{S(k+"_gy")})'; nm = f'{lab}, choice {j+1}: '
                sale = lambda c: '' if go else f'+({yr(c)}={S("aat_gy")})*{S("aat_sale")}*{sp}'
                rv = wrow(nm+'working capital held at year end', lambda y, c, me, p: f'-{N0}' if y == Y0 else ('' if y <= 2036 else f'IF({me}{rw+1}=0,0,1)*')+f'({pct(y)}*({me}{OR}+{me}{D["aat"][1]}*{on("aat", go, c)}+{me}{D["ris"][1]}*{on("ris", gr, c)}{sale(c)})-{N0}/{BC}*({me}{OC}+{me}{D["aat"][2]}*{on("aat", go, c)}+{me}{D["ris"][2]}*{on("ris", gr, c)}+({sc("sup_d", y)+"+"+sc("gna_d", y)+"+"+sc("res_d", y) if y <= 2036 else f"({sc('sup_d', 2036)}+{sc('gna_d', 2036)})*(1+{S('t_oh')})^{y-2036}"})'+('' if y < 2029 else f'*{fac}')+'))')
                def eb(y, c, me, p):
                    x = f'{me}{O}+{me}{D["aat"][0]}*{on("aat", go, c)}+{me}{D["ris"][0]}*{on("ris", gr, c)}{sale(c)}-({me}{C1}+{me}{C2})'+('' if y < 2029 else f'*{fac}'); return x if y <= 2036 else f'MAX(0,{x})'
                e = wrow(nm+'profit before tax, closed after 2036 if negative', eb); us = lambda me, p: f'MIN({p}{e+1},{S("nol_lim")}*MAX(0,{me}{e}))'
                wrow(nm+'tax losses left', lambda y, c, me, p: f'{S("nol0")}+MAX(0,-{me}{e})' if y == Y0 else f'{p}{e+1}+MAX(0,-{me}{e})-{us(me, p)}'); tx = wrow(nm+'tax', lambda y, c, me, p: '0' if y == Y0 else f'{S("tax_rate")}*(MAX(0,{me}{e})-{us(me, p)})')
                aw = '+'.join(f'MIN({sc("sbc_pct", y)}'+('' if y < 2029 else f'*{fac}')+f',{spread(S, y)})*{t}{yc(y)}{RDF}' for y in range(Y0, Y0+4)); early = f'({rng(R0, t)}<2029)'
                m.put(ws, row, 2+j, f'=SUMPRODUCT({X(e)}-{X(tx)}-{X(CP)}*(1-({rng(R0, t)}>2036)*({X(e)}=0)),{DF})-SUMPRODUCT({X(rv)},{X(W)})-{N0}+{S("pmul")}*SUMPRODUCT({X(C2)}*({early}+(1-{early})*{fac}),{DF})+{aw}+SUM({t}$C${R_CASH}:$C${R_DEBT})', 'm0')
            b = gsr(i, 'base'); m.put(ws, row, 6, f"=MAX(0.01,{vps(f'MAX(B{row}:E{row})', m)})", 'px', bold=True); m.put(ws, row, 7, f'=F{row}-F{b}', 'px'); m.put(ws, row, 8, f'=IF(MAX(B{row}:C{row})>=MAX(D{row}:E{row}),1,0)', 'i'); m.put(ws, row, 9, f'=IF(MAX(B{row},D{row})>=MAX(C{row},E{row}),1,0)', 'i'); m.put(ws, row, 10, f"=MAX(0.01,{vps(f'INDEX(B{row}:E{row},1,1+(1-$I${b})+2*(1-$H${b}))', m)})", 'px')
        m.checks += [(f'{n}: better odds or a higher price for either lead drug never lowers the value', '=MIN('+','.join(f'GoStop!G{gsr(i, v)}' for v in GOOD)+')>=-0.005'), (f'{n}: the GoStop value of the case ties to the rNPV value', f'=ABS(GoStop!F{gsr(i, "base")}-{t}C{R_PS})<0.1'), (f'{n}: the go or stop decision is the best of the four choices', f'=ABS(GoStop!F{gsr(i, "base")}-GoStop!J{gsr(i, "base")})<0.005')]
    r = gsr(2, 'ris0')+2; m.sec(ws, r, 'B. What the value becomes after each piece of news', 10); r += 1; m.put(ws, r, 1, 'News changes the odds of the cases too. A case in which Beam has stopped BEAM-302 cannot end in approval. New odds = old odds x chance of the news in that case, scaled to 100%. Values are in today\'s money at my discount rate.', italic=True)
    r += 1; m.head(ws, r, ['News', 'Chance today', 'Bear odds after', 'Base odds after', 'Bull odds after', 'Bear value', 'Base value', 'Bull value', 'WEIGHTED VALUE AFTER', 'Change']); m.ev = {}
    for e, (lab, v) in EVL.items():
        r += 1; m.put(ws, r, 1, lab); S = lambda n, k: f'{n}!$D${m.sr[k]}'; Pa = lambda n, i: f'({S(n, "aat_p1")}*{S(n, "aat_p2")}*{S(n, "aat_p3")}*'+('0)' if n == 'Bear' else '1)'); Pr = lambda n, i: f'({S(n, "ris_p1")}*{S(n, "ris_p2")}*{S(n, "ris_p3")})'; ot = lambda n: f'({S(n, "ris_launch")}<=2028)'
        lk = {'hold': lambda n, i: S(n, 'aat_p2'), 'nhold': lambda n, i: f'(1-{S(n, "aat_p2")})', 'appr': Pa, 'nappr': lambda n, i: f'(1-{Pa(n, i)})', 'rany': Pr, 'rist': lambda n, i: f'{Pr(n, i)}*{ot(n)}', 'risn': lambda n, i: f'(1-{Pr(n, i)}*{ot(n)})'}[e]
        m.put(ws, r, 2, '='+'+'.join(f'{S(n, "prob")}*{lk(n, i)}' for i, n in enumerate(CASES)), 'p')
        for i, n in enumerate(CASES):
            m.put(ws, r, 3+i, f'={S(n, "prob")}*{lk(n, i)}/$B{r}', 'p'); b = gsr(i, 'base'); x = f"{'J' if e in ('nhold', 'nappr', 'risn') else 'F'}{gsr(i, v)}"
            kept = lambda q: f"MAX(0.01,{vps(f'MAX(B{gsr(i, q)}:C{gsr(i, q)})', m)})"
            m.put(ws, r, 6+i, f'={kept(v)}' if e in ('appr', 'nappr') and n != 'Bear' else f'=F{b}' if e in ('appr', 'nappr') else f'=IF({ot(n)},{x},F{b})' if e == 'risn' else f'={x}', 'px')
        m.put(ws, r, 9, f'=C{r}*F{r}+D{r}*G{r}+E{r}*H{r}', 'px', bold=True); m.put(ws, r, 10, f"=I{r}-({'+'.join(S(n, 'prob')+'*F'+str(gsr(i, 'base')) for i, n in enumerate(CASES))})", 'px')
        m.ev.update({f'{a}_{e}': f'GoStop!${c}${r}' for a, c in (('ev', 'I'), ('eb', 'C'), ('ea', 'D'), ('eu', 'E'), ('ep', 'B'))})
    assert r < 76
    for x in ('The two approval rows assume that Beam still owns BEAM-302 in base and bull. In bear it has stopped the drug. My base case is so close to the line that a small change decides whether Beam keeps the drug or sells it (section A).', 'A late approval of risto-cel is possible in bear, so the plain "approved" row keeps bear alive. The "by the end of 2027" row does not, because bear is defined by a delay.', 'Three cases are a coarse picture. On-time approval of risto-cel says little about BEAM-302, yet it rules out the whole bear case here, including its BEAM-302 part. Treat that row as the high end.'): r += 1; m.put(ws, r, 1, x, italic=True)
    ws.column_dimensions['A'].width = 66; ws.freeze_panes = 'B4'
    for c in 'BCDEFGHIJ': ws.column_dimensions[c].width = 15

def redo(m, ws, rw, i, variants):
    """Values one case under changed assumptions, with the choice to keep or stop each lead drug made again. The same steps as GoStop, with more things that can change.
    variants: (key, label, options). Options: nP, nR odds; dxa, dxr extra sales (number, or function of the column); roy extra margin on sales; mil2; half; cut; pmul; sale; late; own.
    Returns {key: row}: columns B to E of that row hold the equity value of the four choices."""
    n = CASES[i]; t = f'rNPV_{n}!'; X0 = C0+6; a_, z_ = L(X0), L(X0+NY-1); X = lambda r: f'${a_}${r}:${z_}${r}'; S = lambda k: f'{n}!$D${m.sr[k]}'; sc = lambda k, y: f"{n}!{L(m.col['fy', y-Y0])}${m.pos[k]}"; DF = rng(RDF, t); yr = lambda c: f'{t}{c}${R0}'; q = RK; out = {}
    def wrow(lab, fn, fmt='m0'):
        nonlocal rw; rw += 1; m.put(ws, rw, 1, f'{n}: {lab}')
        for y in range(Y0, YN+1): m.put(ws, rw, X0+y-Y0, '='+fn(y, yc(y), L(X0+y-Y0), L(X0+y-Y0-1)), fmt)
        return rw
    pr = lambda k: f'{S(k+"_p1")}*{S(k+"_p2")}*{S(k+"_p3")}'; pct = lambda y: f'({sc("ar_pct", min(y, 2036))}+{sc("inv_pct", min(y, 2036))})'
    N0 = f'({sc("ap_pct", Y0)}+{sc("ocl_pct", Y0)}-{S("lease_c")}-{sc("oca_pct", Y0)})'; BC = f'(4*{t}${yc(Y0)}${q["cost"]})'
    size = lambda ks: (lambda y, c, me, p: '+'.join(sc(k, y) for k in ks) if y <= 2036 else f'{p}{rw}*(1+{S("t_oh")})')
    C1 = wrow('development staff, overhead and stock pay at full size', size(('sup_d', 'gna_d', 'sbc_pct'))); CH = wrow('of that, overhead and stock pay', size(('gna_d', 'sbc_pct'))); C2 = wrow('early research at full size', lambda y, c, me, p: sc('res_d', y) if y <= 2036 else '0')
    CP = wrow('capital spending', lambda y, c, me, p: sc('capex_core', y) if y <= 2036 else f'{p}{rw}*(1+{S("t_oh")})'); W = wrow('cost today of holding a dollar of working capital through the year', lambda y, c, me, p: '0' if y == YN else f'{t}{c}{RDF}-{t}{yc(y+1)}{RDF}', '0.0000')
    OR = wrow('revenue of BEAM-301, BEAM-304 and partners', lambda y, c, me, p: '+'.join(f'{t}{c}{RP[k]["rev"]}*{t}{c}{RP[k]["sw"]}' for k in ('gsd', 'pku'))+f'+{t}{c}{q["lic"]}'); OD = wrow('of that, drug sales', lambda y, c, me, p: f'{me}{OR}-{t}{c}{q["lic"]}')
    O = wrow('profit from BEAM-301, BEAM-304 and partners', lambda y, c, me, p: f'{t}{c}{RP["gsd"]["op"]}+{t}{c}{RP["pku"]["op"]}+{t}{c}{q["lic"]}'); OM = wrow('milestones of BEAM-301 and BEAM-304', lambda y, c, me, p: '+'.join(f'{t}{c}{RP[k]["mile"]}*{t}{c}{RP[k]["sw"]}' for k in ('gsd', 'pku')))
    OC = wrow('cash costs of BEAM-301 and BEAM-304', lambda y, c, me, p: '+'.join(f'({t}{c}{RP[k]["cogs"]}+{t}{c}{RP[k]["sell"]}+{t}{c}{RP[k]["dev"]})*{t}{c}{RP[k]["sw"]}' for k in ('gsd', 'pku')))
    for v, lab, o in variants:
        nP, nR = o.get('nP', f'({pr("aat")})'), o.get('nR', f'({pr("ris")})'); cut, pm, roy = o.get('cut', S('cut')), o.get('pmul', S('pmul')), o.get('roy', '0'); mil = 1 if o.get('mil2') else 0; ks = o.get('half', 0); D = {}
        for k, new, dx in (('aat', nP, o.get('dxa', 0)), ('ris', nR, o.get('dxr', 0))):
            z = RP[k]; LA = S(k+'_launch'); f = f'{new}/({pr(k)})'; cel = lambda c, x: f'{t}{c}{z[x]}'; d = dx if callable(dx) else (lambda c, dx=dx: f'({dx})'); mg = lambda c: f'({cel(c, "rev")}-{cel(c, "cogs")}-{S(k+"_vs")}*{cel(c, "rev")})'
            shift = k == 'aat' and o.get('late'); up = f'(1+{S("infl")})^2'
            def raw(y, c, me, p):
                if shift and y >= Y0+2:
                    u = yc(y-2); sold = f'({cel(u, "rev")}-{cel(u, "cogs")}-{cel(u, "sell")}-{cel(u, "mile")}-({yr(u)}>={LA})*{cel(u, "dev")})*{up}'
                    e = f'{sold}-({yr(c)}<{LA})*{cel(c, "dev")}-({yr(c)}>={LA})*({yr(c)}<{LA}+2)*40*{S("aat_p2")}'; return f'IF({yr(c)}>{LA}+6,MAX(0,{e}),{e})'
                g = f'({cel(c, "raw")}+{d(c)}*{mg(c)}+{roy}*{cel(c, "rev")}*(1+{d(c)})-{mil}*{cel(c, "mile")})*{f}'
                return f'IF({yr(c)}<{LA},{cel(c, "raw")},IF({yr(c)}>{LA}+4,MAX(0,{g}),{g}))'
            def rev(y, c, me, p):
                if shift and y >= Y0+2: return f'IF(AND({yr(c)}>{LA}+6,{me}{a}=0),0,{cel(yc(y-2), "rev")}*{up})'
                return f'IF(AND({yr(c)}>{LA}+4,{me}{a}=0),0,{cel(c, "rev")}*(1+{d(c)})*{f})'
            def cost(y, c, me, p):
                if shift and y >= Y0+2: u = yc(y-2); return f'IF(AND({yr(c)}>{LA}+6,{me}{a}=0),0,({cel(u, "cogs")}+{cel(u, "sell")})*{up}+{cel(c, "dev")})'
                return f'IF({yr(c)}<{LA},{cel(c, "sell")}+{cel(c, "dev")},IF(AND({yr(c)}>{LA}+4,{me}{a}=0),0,({cel(c, "cogs")}*(1+{d(c)})+{cel(c, "sell")}+{d(c)}*{S(k+"_vs")}*{cel(c, "rev")}+{cel(c, "dev")}-{roy}*{cel(c, "rev")}*(1+{d(c)}))*{f}))'
            a = wrow(f'{lab}: {k} profit before company costs', raw); D[k] = (a, wrow(f'{lab}: {k} revenue', rev), wrow(f'{lab}: {k} cash costs', cost))
        sale = o.get('sale') or S('aat_sale'); sale = sale(D) if callable(sale) else sale; sp = '0' if nP == '0' else f'{S("aat_p1")}*{S("aat_p2")}'; row = rw = rw+1; out[v] = row; m.put(ws, row, 1, f'{n}: {lab}. Columns B to E: equity value, US$ m, if both go on, BEAM-302 only, risto-cel only, neither', bold=True)
        for j, (go, gr) in enumerate(((1, 1), (1, 0), (0, 1), (0, 0))):
            fac = f'(1-{cut}*(1-{nP}*{go}))'; on = lambda k, g, c: '1' if g else f'({yr(c)}<{S(k+"_gy")})'; nm = f'{lab}, choice {j+1}: '; sold = lambda c: '' if go else f'+({yr(c)}={S("aat_gy")})*{sale}*{sp}'
            own = (lambda y, me: f'-{S("cut2")}*(1-{nP}*{go})*{gr}*({me}{C1}+{me}{C2})') if o.get('own') else (lambda y, me: '')
            co = lambda y: (f'({sc("sup_d", y)}+{sc("gna_d", y)}*{1-ks}+{sc("res_d", y)})' if y <= 2036 else f"({sc('sup_d', 2036)}+{sc('gna_d', 2036)}*{1-ks})*(1+{S('t_oh')})^{y-2036}")
            rv = wrow(nm+'working capital held at year end', lambda y, c, me, p: f'-{N0}' if y == Y0 else ('' if y <= 2036 else f'IF({me}{rw+1}=0,0,1)*')+f'({pct(y)}*({me}{OR}+{me}{D["aat"][1]}*{on("aat", go, c)}+{me}{D["ris"][1]}*{on("ris", gr, c)}{sold(c)})-{N0}/{BC}*({me}{OC}-{roy}*{me}{OD}+{me}{D["aat"][2]}*{on("aat", go, c)}+{me}{D["ris"][2]}*{on("ris", gr, c)}+{co(y)}'+('' if y < 2029 else f'*{fac}')+'))')
            def eb(y, c, me, p):
                x = f'{me}{O}+{roy}*{me}{OD}-{mil}*{me}{OM}+{me}{D["aat"][0]}*{on("aat", go, c)}+{me}{D["ris"][0]}*{on("ris", gr, c)}{sold(c)}-({me}{C1}-{ks}*{me}{CH}+{me}{C2})'+('' if y < 2029 else f'*{fac}'+own(y, me)); return x if y <= 2036 else f'MAX(0,{x})'
            e = wrow(nm+'profit before tax, closed after 2036 if negative', eb); us = lambda me, p: f'MIN({p}{e+1},{S("nol_lim")}*MAX(0,{me}{e}))'
            wrow(nm+'tax losses left', lambda y, c, me, p: f'{S("nol0")}+MAX(0,-{me}{e})' if y == Y0 else f'{p}{e+1}+MAX(0,-{me}{e})-{us(me, p)}'); tx = wrow(nm+'tax', lambda y, c, me, p: '0' if y == Y0 else f'{S("tax_rate")}*(MAX(0,{me}{e})-{us(me, p)})')
            aw = '+'.join(f'MIN({sc("sbc_pct", y)}*{1-ks}'+('' if y < 2029 else f'*{fac}')+f',{spread(S, y)})*{t}{yc(y)}{RDF}' for y in range(Y0, Y0+4)); early = f'({rng(R0, t)}<2029)'
            m.put(ws, row, 2+j, f'=SUMPRODUCT({X(e)}-{X(tx)}-{X(CP)}*(1-({rng(R0, t)}>2036)*({X(e)}=0)),{DF})-SUMPRODUCT({X(rv)},{X(W)})-{N0}+{pm}*SUMPRODUCT({X(C2)}*({early}+(1-{early})*{fac}),{DF})+{aw}+SUM({t}$C${R_CASH}:$C${R_DEBT})', 'm0')
    return out, rw

NPV_ = [('old', 'The numbers used until 25 December 2026: 500 / 800 / 1,500', 'net', (500, 800, 1500)), ('lo', 'My low number, 150, in every case', 'net', (150, 150, 150)), ('hi', 'My high number, 600, in every case', 'net', (600, 600, 600)), ('dth', 'Finds of 450 / 675 / 1,050 less 3% deaths on those left, year by year', 'gross', 1),
        ('s25', 'Step up: finds a quarter higher from the year after launch', 'gross', 1.25), ('s2', 'Step up: finds double from the year after launch', 'gross', 2), ('s29', 'Step up: finds 2.9 times, as in transthyretin heart disease', 'gross', 2.9)]
def patients_tab(m, ws):
    """Other paths for new alpha-1 patients. Each gives a yearly ratio of patients treated against the case, which the Tests tab uses."""
    m.title('NewPatients', 'New alpha-1 patients in the US: other paths', 'The value uses 150 / 300 / 600 a year net of deaths. Reasons: data/new_patients.md. Whether a much better drug lifts testing: data/testing_step_up.md. The answer there is "not shown", so the step is a what-if. Rows that start from finds take 3% deaths a year off the people left.')
    r = 4; F = {}
    for k, v, lab in (('d', .03, 'Deaths a year, share of the diagnosed not yet treated'),): r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 2, v, 'p', '0000FF'); F[k] = f'$B${r}'
    r += 1; m.head(ws, r, ['Finds a year before deaths', *CASES]); r += 1; m.put(ws, r, 1, 'Net number in the value plus 3% of the group today')
    for j, n in enumerate(CASES): m.put(ws, r, 2+j, f"={n}!$D${m.sr['aat_new']}+{F['d']}*{n}!$D${m.sr['aat_pool']}", 'n0'); F[n] = f'${L(2+j)}${r}'
    m.npr = {}; q = RP['aat']; r += 1
    for n in CASES:
        t = f'rNPV_{n}!'; S = lambda x: f'{n}!$D${m.sr["aat_"+x]}'; r += 1; m.head(ws, r, [f'{n} case', '', '', '']+list(range(Y0, YN+1)))
        for i_, (k, lab, kind, x) in enumerate([('base', 'As modeled', '', 0)]+NPV_):
            r += 1; a = r; m.put(ws, a, 1, lab+': diagnosed, not yet treated', bold=k == 'base'); m.put(ws, a+1, 1, '   treated in the year, all brands')
            if k == 'base': 
                for y in range(Y0, YN+1): c = yc(y); m.put(ws, a, C0+y-Y0, f'={t}{c}{q["pool"]}', 'n0'); m.put(ws, a+1, C0+y-Y0, f'={t}{c}{q["trt"]}', 'n0')
                b = a; r += 1; continue
            m.put(ws, a+2, 1, '   treated against the case, minus 1')
            if kind == 'net': m.put(ws, a, 2, x[CASES.index(n)], 'n0', '0000FF')
            else: m.put(ws, a, 2, x, 'n2', '0000FF')
            for y in range(Y0, YN+1):
                c, p = yc(y), yc(y-1); q4 = '/4' if y-1 == Y0 else ''
                add = f'$B{a}{q4}' if kind == 'net' else f'({F[n]}*IF({p}${{hd}}>{S("launch")},$B{a},1)-{F["d"]}*{p}{a}){q4}'
                m.put(ws, a, C0+y-Y0, f'={S("pool")}' if y == Y0 else f'={p}{a}-{p}{a+1}+'+add.replace('${hd}', f'${b-1}'), 'n0'); m.put(ws, a+1, C0+y-Y0, f'={c}{a}*{t}{c}{q["rate"]}'+('/4' if y == Y0 else ''), 'n0'); m.put(ws, a+2, C0+y-Y0, f'=IF({c}{b+1}=0,0,{c}{a+1}/{c}{b+1}-1)', 'p')
            m.npr[n, k] = a+2; r += 2
        r += 1
    ws.column_dimensions['A'].width = 72; ws.freeze_panes = 'E5'

def tests(m, ws):
    m.title('Tests', 'What moves the answer: one change at a time', 'All live. Each test rebuilds company costs, tax losses, tax and working capital for every year, and then makes the choice to keep or stop each lead drug again (working rows from row 60 down, columns K on). A company that loses money after 2036 closes.')
    r = 4; m.head(ws, r, ['Value per share, US$', *CASES, 'Weighted', 'Change in weighted', 'What it means', 'Does Beam keep BEAM-302? (Bear, Base, Bull)']); m.t = {}; sv = lambda n, k: f'{n}!$D${m.sr[k]}'
    half = lambda n: (lambda D: f"(0.5*SUMPRODUCT(({rng(R0, f'rNPV_{n}!')}>{sv(n, 'aat_gy')})*${L(C0+6)}${D['aat'][0]}:${L(C0+6+NY-1)}${D['aat'][0]},{rng(RDF, f'rNPV_{n}!')})/INDEX({rng(RDF, f'rNPV_{n}!')},1,{sv(n, 'aat_gy')}-{Y0-1})/{sv(n, 'aat_p2')})")
    T = [('0', 'As modeled', lambda n: {}, ''),
        ('roy5', 'Royalties of 5% of sales, not 8%', lambda n: dict(roy=f'({sv(n, "roy")}-0.05)'), 'Harvard, Broad and Editas rates are ranges only; stacking is not disclosed'), ('roy12', 'Royalties of 12%', lambda n: dict(roy=f'({sv(n, "roy")}-0.12)'), 'All three stack in full'), ('mil2', 'Licensor milestones twice as high', lambda n: dict(mil2=1), 'Caps add to more than 200 a product'),
        ('px-', 'BEAM-302 price 25% lower', lambda n: dict(dxa=-.25), 'About US$0.72m in the base case'), ('px+', 'BEAM-302 price 25% higher', lambda n: dict(dxa=.25), 'About US$1.2m. The same as 25% more patients'), ('px50', 'BEAM-302 price 50% higher', lambda n: dict(dxa=.5), 'About US$1.4m in the base case'),
        ('dose', 'BEAM-302 priced on a full year of weekly doses, 18% higher', lambda n: dict(dxa=.18), 'A 75 kg patient at 60 mg per kg a week needs 234 grams a year. Medicare users averaged 198 in 2024, because some start or stop part-way'), ('noex', 'BEAM-302 sells nothing outside the US', lambda n: dict(dxa=f'-{sv(n, "aat_exus")}/(1+{sv(n, "aat_exus")})'), 'Canada\'s drug agency said weekly therapy needs a price cut of at least 93% to be worth its cost'),
        ('late', 'BEAM-302 two years late, with 40 a year of extra trial cost', lambda n: dict(late=1), 'FDA wants lung scans or more follow-up'), ('ris0', 'Risto-cel never reaches the market, case odds unchanged', lambda n: dict(nR='0'), 'Launch money spent where Beam goes on. For the odds of the cases after that news, see GoStop, section B'), ('own', 'If BEAM-302 fails, risto-cel alone needs 20% more of today\'s company', lambda n: dict(own=1), 'I charge risto-cel its own plant, launch team and centres, and assume it is sold or run very small if BEAM-302 fails'), ('ris2', 'Risto-cel sells twice as much', lambda n: dict(dxr=1), 'Fixed cost unchanged, so this flatters it'),
        ('nov', 'Early research creates nothing', lambda n: dict(pmul='0'), 'The money is spent and lost'), ('half', 'Overhead and stock pay cut in half', lambda n: dict(half=.5), 'Leaner company or a buyer'), ('nocut', 'Company does not shrink if BEAM-302 fails (as in the CRSP model)', lambda n: dict(cut='0'), 'Management keeps spending, research included'), ('cut50', 'Company shrinks by half, not 90%, if BEAM-302 fails', lambda n: dict(cut='0.5'), 'A slow or partial cut'),
        ('sale0', 'A stopped BEAM-302 fetches nothing', lambda n: dict(sale='0'), 'The 127 in the value is what the market pays for Wave'), ('saleh', 'A stopped BEAM-302 fetches half of what it is worth to a buyer with no extra company costs', lambda n: dict(sale=half(n)), 'The 127 does not follow the worth of the drug in the case. I chose half as a round figure'),
        *[('np_'+k, 'New alpha-1 patients. '+lab, (lambda n, k=k: dict(dxa=lambda c: f"NewPatients!{c}${m.npr[n, k]}")), 'See the NewPatients tab') for k, lab, _, _ in NPV_]]
    rw = 60; m.head(ws, rw-2, ['Working rows for the tests above (columns K to AI are 2026 to 2050)']); assert 5+len(T) < rw-3; got = {}
    for i, n in enumerate(CASES): got[n], rw = redo(m, ws, rw, i, [(k, lab, fn(n)) for k, lab, fn, _ in T])
    for k, lab, fn, why in T:
        r += 1; m.t[k] = r; m.put(ws, r, 1, lab, bold=k == '0'); m.put(ws, r, 7, why, italic=True); g = lambda n: got[n][k]
        for j, n in enumerate(CASES): m.put(ws, r, 2+j, f"=MAX(0.01,{vps(f'MAX($B${g(n)}:$E${g(n)})', m)})", 'px', bold=k == '0')
        m.put(ws, r, 5, wavg(m, [f'{x}{r}' for x in 'BCD']), 'px', bold=True); m.put(ws, r, 6, f"=E{r}-E{m.t['0']}", 'px'); m.put(ws, r, 8, '='+'&" / "&'.join(f'IF(MAX($B${g(n)}:$C${g(n)})>=MAX($D${g(n)}:$E${g(n)}),"yes","no")' for n in CASES))
    m.checks.append(('Tests tab: the unchanged run returns the model value in all three cases', '='+'+'.join(f"ABS(Tests!{x}{m.t['0']}-rNPV_{n}!C{R_PS})" for x, n in zip('BCD', CASES))+'<0.02'))
    r += 2; m.sec(ws, r, 'Base case: keep BEAM-302 or sell it in 2028?', 8); g0 = got['Base']['0']
    r += 1; m.put(ws, r, 1, 'Value per share if Beam keeps it'); m.put(ws, r, 2, f"=MAX(0.01,{vps(f'MAX($B${g0}:$C${g0})', m)})", 'px'); m.tk = f'Tests!$B${r}'; r += 1; m.put(ws, r, 1, 'Value per share if Beam sells it after good data and cuts the company'); m.put(ws, r, 2, f"=MAX(0.01,{vps(f'MAX($D${g0}:$E${g0})', m)})", 'px'); m.ts = f'Tests!$B${r}'
    r += 1; m.put(ws, r, 1, 'What half of its worth to a buyer comes to in 2028, US$ m, if the data hold'); rh = got['Base']['0']; m.put(ws, r, 2, '='+half('Base')({'aat': (rh-6,)}), 'm0'); m.tb = f'Tests!$B${r}'; assert r < rw and r < 57
    ws.column_dimensions['A'].width = 70; ws.column_dimensions['F'].width = 18; ws.column_dimensions['G'].width = 60; ws.column_dimensions['H'].width = 24; ws.freeze_panes = 'B5'

def reverse_tab(m, ws):
    """What today's price needs, starting from the base case, and why the market pays it."""
    m.title('ReverseRNPV', 'What must be true for today\'s price to be fair, and why the market pays it', 'The ReverseDCF tab solves for revenue growth, which says little for a company with almost no revenue. This tab asks which BEAM-302 sales and odds the price needs, with everything else at my base case.')
    B = 'rNPV_Base!'; r = 4; m.sec(ws, r, 'A. The gap', 8); Z = {}
    def ln(k, lab, f, fmt='m0', why='', bold=False):
        nonlocal r; r += 1; m.put(ws, r, 1, lab, bold=bold); m.put(ws, r, 2, f, fmt, bold=bold); m.put(ws, r, 3, why, italic=True); Z[k] = f'$B${r}'
    ln('cap', 'Diluted market value at today\'s price', f"={m.named['mktcap']}"); ln('net', 'Less cash after the loan and other claims', f'=SUM({B}C{R_CASH}:C{R_DEBT})'); ln('need', 'Price of the business', f"={Z['cap']}-{Z['net']}", bold=True); ln('ops', 'My base value of the business', f'={B}C{R_OPS}'); ln('gap', 'Gap', f"={Z['need']}-{Z['ops']}", bold=True)
    ln('gross', 'My base value of the four drugs and partner money before company costs and tax', '='+'+'.join(f'{B}C{SR[k]}' for k in KEYS+['lic'])); ln('ovh', 'Company costs and tax I charge against that, net of research value', f"={Z['gross']}-{Z['ops']}", why='Early research nets to zero in base, so this is development staff, overhead, stock pay, tax, capital')
    ln('gx', 'Price of the business / those gross drug values', f"={Z['need']}/{Z['gross']}", 'x', 'Near 1x means the market price equals the drugs with no company cost charged. That is close to how many analysts add up parts', True)
    r += 2; m.sec(ws, r, 'B. Value per share if BEAM-302 sells more (down) and is more likely to be approved (across)', 8); r += 1; m.put(ws, r, 1, 'BEAM-302 sales as a multiple of my base case, every year; chance of approval across', italic=True); hd = r; odds = ('p0', .85, 1.0)
    m.put(ws, r, 2, f"=rNPV!C{m.X['pr']['aat']}", 'p', bold=True); m.put(ws, r, 3, .85, 'p', '0000FF', bold=True); m.put(ws, r, 4, 1, 'p', '0000FF', bold=True); m.put(ws, r, 5, 'Peak sales, US$ m', bold=True); m.put(ws, r, 6, 'Peak, 2026 money', bold=True); m.put(ws, r, 7, 'Beam patients a year at peak, US', bold=True); g0 = r+1; rw = 60; m.head(ws, rw-2, ['Working rows for table B (columns K to AI are 2026 to 2050)'])
    Ms = (1, 1.5, 2, 2.5, 3, 3.5, 4, 5, 6); got, rw = redo(m, ws, rw, 1, [((M, j), f'{M}x, column {L(2+j)}', dict(dxa=f'($A${g0+x}-1)', nP=f'(${L(2+j)}${hd})')) for x, M in enumerate(Ms) for j in range(3)])
    for M in Ms:
        r += 1; m.put(ws, r, 1, M, 'x', '0000FF', bold=True)
        for j in range(3): m.put(ws, r, 2+j, f"=MAX(0.01,{vps(f'MAX($B${got[M, j]}:$E${got[M, j]})', m)})", 'px')
        m.put(ws, r, 5, f"=A{r}*rNPV!C{m.X['pk']['aat']}", 'm0'); m.put(ws, r, 6, f"=A{r}*rNPV!F{m.X['pk']['aat']}", 'm0'); m.put(ws, r, 7, f"=A{r}*rNPV!H{m.X['pk']['aat']}", 'n0')
    g1 = r; m.checks.append(('Reverse tab: 1.0x at my odds returns the base value', f"=ABS(ReverseRNPV!B{g0}-{B}C{R_PS})<0.02")); r += 1; m.put(ws, r, 1, 'Extra sales arrive as more patients or a higher price. Fixed selling cost and overhead do not rise, so the table flatters large multiples.', italic=True)
    for j, (k, lab) in enumerate((('m0', 'Sales multiple that supports today\'s price at my odds'), ('m85', 'Sales multiple at 85% odds'), ('m100', 'Sales multiple if approval were certain'))):
        c = L(2+j); mt = f"MATCH({m.G['price']},${c}${g0}:${c}${g1},1)"; ix = lambda col, o='': f'INDEX(${col}${g0}:${col}${g1},{mt}{o})'; ln(k, lab, f"=IFERROR({ix('A')}+({m.G['price']}-{ix(c)})/({ix(c, '+1')}-{ix(c)})*({ix('A', '+1')}-{ix('A')}),IF({m.G['price']}<{c}{g0},1,99))", 'x', '99 = above the table', True)
    ln('pk0', 'Which means peak sales of about, US$ m, at my odds', f"={Z['m0']}*rNPV!C{m.X['pk']['aat']}", 'm0'); ln('pk100', 'And if approval were certain', f"={Z['m100']}*rNPV!C{m.X['pk']['aat']}", 'm0'); ln('pt0', 'US patients treated by Beam in the best year, at my odds and price', f"={Z['m0']}*rNPV!H{m.X['pk']['aat']}", 'n0')
    r += 2; m.sec(ws, r, 'C. Why the market pays what it does', 8); r += 1; m.head(ws, r, ['Peak BEAM-302 sales estimates, US$ m', 'Peak', 'x my base peak', 'Value per share in my base case at that peak', 'Where it comes from']); pk = f"rNPV!$C${m.X['pk']['aat']}"
    for lab, v, src in (('JonesResearch (2036, at 35% odds)', 1900, 'Search summary, not opened'), ('Jefferies', 2500, 'Search summary, not opened'), ('Firm quoted by BioSpace, probably H.C. Wainwright', 4000, 'https://www.biospace.com/drug-development/beams-base-editor-advances-to-pivotal-development-on-back-of-impressive-aatd-data')):
        r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 2, v, 'm0', '0000FF'); m.put(ws, r, 3, f'=B{r}/{pk}', 'x'); mt = f'MATCH(C{r},$A${g0}:$A${g1},1)'; m.put(ws, r, 4, f'=IFERROR(INDEX($B${g0}:$B${g1},{mt})+(C{r}-INDEX($A${g0}:$A${g1},{mt}))/(INDEX($A${g0}:$A${g1},{mt}+1)-INDEX($A${g0}:$A${g1},{mt}))*(INDEX($B${g0}:$B${g1},{mt}+1)-INDEX($B${g0}:$B${g1},{mt})),"above range")', 'px'); m.put(ws, r, 5, src, italic=True); Z[f'a{v}'] = f'$D${r}'
    r += 2; m.head(ws, r, ['Enterprise value of similar companies, US$ m', 'EV', 'What it holds', '', 'Source'])
    for lab, v, why, src in (('Intellia (NTLA)', 955.76, 'Liver editing in Phase 3, filed with FDA', 'shared/data/raw/stats_NTLA.html'), ('Prime Medicine (PRME)', 934.83, 'AAT editor not yet in patients', 'https://stockanalysis.com/stocks/prme/statistics/'), ('Wave Life Sciences (WVE)', 127.03, 'AAT drug with human data, given every two or four weeks', 'https://stockanalysis.com/stocks/wve/statistics/'), ('CRISPR Therapeutics (CRSP)', 2400.0, 'Casgevy share, broad pipeline', 'shared/data/raw/stats_CRSP.html')):
        r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 2, v, 'm0', '0000FF'); m.put(ws, r, 3, why); m.put(ws, r, 5, src, italic=True)
    r += 1; m.put(ws, r, 1, 'Beam at today\'s price, leases left out'); m.put(ws, r, 2, f"={Z['need']}", 'm0', bold=True); m.put(ws, r, 3, 'Vendor figures count leases as debt')
    ws.column_dimensions['A'].width = 80
    for c in 'BCDEFGH': ws.column_dimensions[c].width = 18
    X = m.X; tt = lambda k: f"Tests!$E${m.t[k]}"
    out = {**{f'x_{k}': 'ReverseRNPV!'+v for k, v in Z.items()}, 'x_p85': f'ReverseRNPV!$C${g0}', 'x_2x': f'ReverseRNPV!$B${g0+2}', 'x_2x1': f'ReverseRNPV!$D${g0+2}', **{f't_{k}': tt(k) for k in m.t}, 't_keep': m.tk, 't_sell': m.ts, 't_buyh': m.tb, 't_fbase': f"GoStop!$J${gsr(1, 'aat0')}", 't_sbase': f"GoStop!$F${gsr(1, 'aat1')}", 't_both': f"GoStop!$F${gsr(1, 'both')}", 't_lbase': f"Tests!$C${m.t['late']}", 't_fbull': f"GoStop!$J${gsr(2, 'aat0')}", 't_sbull': f"GoStop!$F${gsr(2, 'aat1')}",
        **{f'w_p_{k}': f"rNPV!$E${X['pr'][k]}" for k in KEYS}, **{f'w_k_{k}': f"rNPV!$F${X['pk'][k]}" for k in KEYS}, **{f'w_h_{k}': f"rNPV!$H${X['pk'][k]}" for k in KEYS}, **{f'w_s_{k}': f"rNPV!$E${X['ps'][k]}" for k in KEYS}, **m.ev, **{f'x_d{int(d*100)}': f"rNPV!$E${X['dr'][d]}" for d in X['dr']}, 'x_g1': f"rNPV!$C${X['g1']}", 'x_g2': f"rNPV!$C${X['g2']}", 'x_g2w': f"rNPV!$E${X['g2']}", 'x_g3': f"rNPV!$C${X['g3']}", 'x_g3w': f"rNPV!$E${X['g3']}", 'x_wind': f"rNPV!$B${X['wind']}", 'x_ov': f"rNPV!$C${X['ov']}", 'x_rec': f"rNPV!$B${X['rec']}", **m.scd, **m.aatx, **m.run}
    b10 = f"Bull!{L(m.col['fy', 10])}{m.pos['cash']}"; q = RK; m.checks.append(('Frontier: net cash ties to the bull case within 3%', f"=ABS({FR_CASH}/({b10}+SUM(rNPV_Bull!{yc(2037)}{q['tot']}:{yc(2041)}{q['tot']})+rNPV_Bull!{yc(2041)}{q['nv']}-6000)-1)<0.03"))
    assert set(out) == set(m.c['xkeys']), set(out) ^ set(m.c['xkeys'])
    for n in CASES:
        s = m.sheets[n]
        for k, a in out.items():
            for y in range(m.Y): s.cell(m.pos[k], m.col['fy', y]).value = None
            m.put(s, m.pos[k], m.col['fy', 0], '='+a.replace('{case}', n), 'n2')

CRSP = [57, 328.35, 389.4, 455.4, 518.1, 570.9, 610.5, 636.9, 650.1, 650.1, 636.9]      # Casgevy infusions worldwide, all uses, my CRSP base case, copied 24 December 2026
def sickle(m, ws):
    m.title('SickleCell', 'Sickle cell gene therapy: does the market fit the evidence?', 'Real counts first, then the category in each case, then a comparison with my CRSP model.')
    r = 4; m.sec(ws, r, 'A. What has happened', 6); r += 1; m.head(ws, r, ['Fact', 'Casgevy', 'Genetix (Lyfgenia and Zynteglo)', 'Lyfgenia alone, US', 'Source'])
    for row in (('Patients started or enrolled since launch', 750, 700, 301, 'More than 750 and more than 700. Lyfgenia at 19 May 2026'), ('Patients who finished cell collection', None, None, 139, 'Lyfgenia at 19 May 2026'), ('Patients infused since launch', 200, None, 76, 'About 200 (Vertex call)'), ('Infused in 2025', 64, 100, None, 'More than 100 for Genetix'), ('Infused in nine months of 2026', 128, 125, None, 'Vertex: "twice" 2025. My arithmetic'), ('Sales in nine months of 2026, US$ m', 218.5, 327, None, 'Both include beta thalassaemia'), ('Sales per infusion, US$ m', 1.71, 2.62, None, 'My division')):
        r += 1; m.put(ws, r, 1, row[0])
        for j, v in enumerate(row[1:4]):
            if v is not None: m.put(ws, r, 2+j, v, 'n2' if v < 5 else 'n0', '0000FF')
        m.put(ws, r, 5, row[4], italic=True)
    r += 1; m.put(ws, r, 1, 'Sources: '+V3Q+' ; '+GX+' ; '+TIF+' ; data/research.md section B', italic=True); ys = list(range(Y0, 2041)); m.scd = {}; X = {}
    for n in CASES:
        t = f'rNPV_{n}!'; q = RP['ris']; r += 2; m.head(ws, r, [f'{n} case, US sickle cell, all brands']+ys)
        def ln(k, lab, f, fmt='n0', bold=False):
            nonlocal r; r += 1; X[n, k] = r; m.put(ws, r, 1, lab, bold=bold)
            for j, y in enumerate(ys): m.put(ws, r, 2+j, f(yc(y), L(2+j), L(1+j), y), fmt, bold=bold)
        ln('t', 'Patients treated (2026 column: full year)', lambda c, me, p, y: f'={t}{c}{q["trt"]}'+('*4' if y == Y0 else '')); ln('cum', 'Treated since launch (about 100 to the end of 2025, my estimate)', lambda c, me, p, y: f'=100+{me}{X[n, "t"]}' if y == Y0 else f'={p}{r}+{me}{X[n, "t"]}'); ln('pct', 'As a share of Beam\'s 10,000', lambda c, me, p, y: f'={me}{X[n, "cum"]}/10000', 'p')
        ln('usd', 'Category sales at my Beam price, US$ m of 2026 money', lambda c, me, p, y: f"={me}{X[n, 't']}*{n}!$D${m.sr['ris_px']}/1000", 'm0', True); ln('b', 'Beam patients', lambda c, me, p, y: f'={t}{c}{q["pts"]}'); ln('sh', 'Beam share', lambda c, me, p, y: f'={t}{c}{q["shr"]}', 'p')
    z = L(1+len(ys)); mx = lambda n, k: f"MAX(SickleCell!$B${X[n, k]}:${z}${X[n, k]})"; m.scd = {'s_cat': mx('Base', 'usd'), 's_catb': mx('Bear', 'usd'), 's_catu': mx('Bull', 'usd'), 's_pk': mx('Base', 't'), 's_cum': f"SickleCell!${L(2+10)}${X['Base', 'cum']}", 's_pct': f"SickleCell!${L(2+10)}${X['Base', 'pct']}"}
    r += 2; m.sec(ws, r, 'B. Does this agree with my CRSP model?', 12); r += 1; m.head(ws, r, ['Base case, infusions a year']+ys[1:11]); a = r
    r += 1; m.put(ws, r, 1, 'Casgevy worldwide, all uses, CRSP model')
    for j, v in enumerate(CRSP[1:]): m.put(ws, r, 2+j, v, 'n0', '0000FF')
    r += 1; m.put(ws, r, 1, 'This model: US sickle cell patients not treated by Beam')
    for j in range(10): m.put(ws, r, 2+j, f"={L(3+j)}{X['Base', 't']}-{L(3+j)}{X['Base', 'b']}", 'n0')
    r += 1; m.put(ws, r, 1, 'If Casgevy takes 60% of those (Lyfgenia the rest)')
    for j in range(10): m.put(ws, r, 2+j, f'=0.6*{L(2+j)}{r-1}', 'n0')
    r += 1; m.put(ws, r, 1, 'Share of all Casgevy infusions that implies', bold=True)
    for j in range(10): m.put(ws, r, 2+j, f'={L(2+j)}{r-1}/{L(2+j)}{r-3}', 'p', bold=True)
    m.scd['s_ck'] = f'SickleCell!${L(9)}${r}'
    for x in ('The two models fit together if US sickle cell patients are between about a third and half of all Casgevy infusions. Vertex does not give the split, so this cannot be checked further.', 'Shared assumptions: 11% discount rate, 2% yearly price rise for every drug, 25% yearly loss after 12 years of exclusivity, 5% yearly loss after 2036 as editing inside the body arrives.', 'Different on purpose: Beam pays all of its own costs and keeps all of the profit. CRSP pays 40%. Risto-cel is priced a little above what Casgevy collects today (1.90 against 1.71) and below Genetix (2.62).'): r += 1; m.put(ws, r, 1, x, italic=True)
    ws.column_dimensions['A'].width = 72; ws.freeze_panes = 'B4'
    for j in range(2, 19): ws.column_dimensions[L(j)].width = 11

def aat_tab(m, ws):
    m.title('AAT_Price', 'BEAM-302: price, how it would be paid, and how many patients are left', 'The benchmark is weekly replacement therapy. Medicare paid US$99,565 a user in 2025.'); r = 4; aug = m.G['aug']; m.aatx = {}
    m.sec(ws, r, 'A. What a payer saves', 8); r += 1; m.head(ws, r, ['Years of weekly therapy avoided', 'Saving, US$ thousands, at 3% real', 'At 8% (an insurer\'s own cost of money)', 'Bear price / saving at 3%', 'Base', 'Bull']); pr = lambda n: f"({n}!$D${m.sr['aat_yrs']}*{aug}*(1-{n}!$D${m.sr['aat_dsc']}))"
    for y in (3, 5, 8, 10, 12, 15, 20, 25):
        r += 1; m.put(ws, r, 1, y, 'i', '0000FF'); m.put(ws, r, 2, f'=-PV(0.03,A{r},{aug})', 'n0'); m.put(ws, r, 3, f'=-PV(0.08,A{r},{aug})', 'n0')
        for j, n in enumerate(CASES): m.put(ws, r, 4+j, f'={pr(n)}/B{r}', 'x')
    r += 1; m.put(ws, r, 1, 'Net price in the model, US$ thousands', bold=True); 
    for j, n in enumerate(CASES): m.put(ws, r, 4+j, f'={pr(n)}', 'n0', bold=True)
    m.aatx['a_px'] = f'AAT_Price!$E${r}'; m.aatx['a_pxb'] = f'AAT_Price!$D${r}'; m.aatx['a_pxu'] = f'AAT_Price!$F${r}'; r += 1; m.put(ws, r, 1, 'Years until the payer breaks even, no interest', bold=True)
    for j, n in enumerate(CASES): m.put(ws, r, 4+j, f'={L(4+j)}{r-1}/{aug}', 'm', bold=True)
    m.aatx['a_be'] = f'AAT_Price!$E${r}'
    r += 1; m.put(ws, r, 1, 'Years until break-even with money at 8% a year')
    for j, n in enumerate(CASES): m.put(ws, r, 4+j, f'=IFERROR(NPER(0.08,-{aug},{L(4+j)}{r-2}),"never")', 'm')
    m.aatx['a_be8'] = f'AAT_Price!$E${r}'
    r += 2; m.sec(ws, r, 'B. Ways to pay, base price', 8); r += 1; m.head(ws, r, ['Method', 'Paid by insurer in year 1, US$ thousands', 'Each year after, for', 'years', 'Value to Beam today at 11%', '% of one payment']); b = L(5); p = m.aatx['a_px'].replace('AAT_Price!', '')
    for lab, up, yr, k in (('One payment', 1, 0, 0), ('Five equal payments, stops if the protein level falls', .2, .2, 4), ('Ten equal payments', .1, .1, 9), ('One payment, 20% back if the level falls (chance 15%)', 1, 0, 0)):
        r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 2, f'={up}*{p}', 'n0'); m.put(ws, r, 3, f'={yr}*{p}', 'n0'); m.put(ws, r, 4, k, 'i', '0000FF'); m.put(ws, r, 5, f'=B{r}-IF(D{r}>0,PV(0.11,D{r},C{r}),0)'+(f'*0.97' if k == 4 else '*0.94' if k == 9 else '')+('-0.2*0.15*'+p if 'back' in lab else ''), 'n0'); m.put(ws, r, 6, f'=E{r}/{p}', 'p')
        if k == 4: m.aatx['a_five'] = f'AAT_Price!$F${r}'
    r += 1; m.put(ws, r, 1, 'My price takes 20% off for this. Five yearly payments cost Beam about the same as that discount. Private insurers may lose the patient to another insurer before they break even, so expect a refund or instalment deal. Assumed share of later payments missed: 3% and 6%.', italic=True)
    r += 2; m.sec(ws, r, 'C. How long the patients last', 8); ys = list(range(2028, 2046)); q = RP['aat']
    for n in CASES:
        t = f'rNPV_{n}!'; r += 1; m.head(ws, r, [f'{n} case, US']+ys)
        for lab, k in (('Diagnosed and not yet treated, start of year', 'pool'), ('Treated in the year, all one-time edits', 'trt'), ('Of which Beam, if approved', 'pts')):
            r += 1; m.put(ws, r, 1, lab)
            for j, y in enumerate(ys): m.put(ws, r, 2+j, f'={t}{yc(y)}{q[k]}', 'n0')
            if k == 'trt': rt = r
        r += 1; m.put(ws, r, 1, 'Treated so far as a share of everyone diagnosed')
        for j, y in enumerate(ys): m.put(ws, r, 2+j, f"=SUM($B{rt}:{L(2+j)}{rt})/(SUM($B{rt}:{L(2+j)}{rt})+{L(2+j)}{rt-1}-{L(2+j)}{rt})", 'p')
        if n == 'Base': m.aatx['a_cum'] = f'AAT_Price!${L(2+12)}${r}'
    r += 2; m.sec(ws, r, 'D. A warning from hemophilia B', 8)
    for x in ('Hemgenix is a one-time infusion that replaces regular infusions costing several hundred thousand dollars a year. It was approved in November 2022.', 'About 100 paying patients had been treated worldwide by early 2026. Pfizer withdrew its rival, Beqvez.', 'Reasons that BEAM-302 could do better: the edit is in the patient\'s own DNA, so it should not fade; it also treats the liver; weekly infusions last a lifetime.', 'Reasons that it could do no better: patients on therapy feel stable, an edit cannot be undone, and doctors wait for lung data.', 'Source: '+HEMG): r += 1; m.put(ws, r, 1, x)
    ws.column_dimensions['A'].width = 66; ws.freeze_panes = 'B4'
    for j in range(2, 21): ws.column_dimensions[L(j)].width = 13

def runway(m, ws):
    m.title('Runway', 'Cash, the loan and share sales', 'Management says cash lasts to mid-2029, counting US$200m of loans it has not yet earned. This tab takes loans and share sales out one at a time.')
    r = 4; m.sec(ws, r, 'A. The Sixth Street loan: up to US$500m, due 24 February 2033', 7); r += 1; m.head(ws, r, ['Part, US$100m each', 'Condition', '', '', 'Bear', 'Base', 'Bull'])
    for a in (('First', 'Drawn 24 February 2026', 'done', 'done', 'done'), ('Draw A', 'FDA accepts the risto-cel filing by an undisclosed date', '2027', '2027', '2027'), ('Draw B', 'FDA approves risto-cel by an undisclosed date; Beam may choose', 'lost', '2028', '2027'), ('Third', 'Risto-cel sales reach an undisclosed target; Beam may choose', 'lost', 'not counted', '2030'), ('Fourth', 'Both sides agree', 'not counted', 'not counted', 'not counted')):
        r += 1; m.put(ws, r, 1, a[0]); m.put(ws, r, 2, a[1])
        for j, v in enumerate(a[2:]): m.put(ws, r, 5+j, v)
    for x in ('Rate: three-month SOFR (at least 1%) plus 6.50%, about 10.6% all in. Fee of 4.0% at the end and 0.75% a year on money not drawn. First claim on all assets.', 'Minimum cash US$40m, then US$80m after draw A and US$125m after draw B, tested only when market value is below US$1.75bn. Source: '+LOAN): r += 1; m.put(ws, r, 1, x, italic=True)
    X = {}; ys = list(range(m.Y)); g = lambda n, k, y: m.ref(n, k, 'fy', y)
    for n in CASES:
        r += 2; m.head(ws, r, [f'{n} case, US$ m']+[m.fyl[y] for y in ys]); R = {}; hd = r
        def ln(k, lab, f, fmt='m0', bold=False):
            nonlocal r; r += 1; R[k] = r; m.put(ws, r, 1, lab, bold=bold)
            for y in ys: m.put(ws, r, 2+y, f(y, L(2+y), L(1+y)), fmt, bold=bold)
        cum = lambda c, p, y, x: f'={c}{x}'+(f'+{p}{r+1}' if y else '')
        ln('cash', 'Cash at year end, as modeled', lambda y, c, p: '='+g(n, 'cash', y)); ln('fcf', 'Free cash flow in the year', lambda y, c, p: '='+g(n, 'fcf', y)); ln('ra', 'Shares sold for cash', lambda y, c, p: f"={g(n, 'raise_s', y)}+{g(n, 'raise_x', y)}"); ln('dr', 'New loans drawn', lambda y, c, p: '='+g(n, 'draw_ss', y))
        ln('cra', 'Share sales so far', lambda y, c, p: f'={c}{R["ra"]}'+(f'+{p}{r}' if y else '')); ln('cdr', 'New loans so far', lambda y, c, p: f'={c}{R["dr"]}'+(f'+{p}{r}' if y else '')); ln('nora', 'Cash if no shares are sold', lambda y, c, p: f'={c}{R["cash"]}-{c}{R["cra"]}', bold=True); ln('no2', 'Cash if no shares are sold and no more loans are drawn', lambda y, c, p: f'={c}{R["nora"]}-{c}{R["cdr"]}', bold=True)
        for k, src, lim, lab in (('o1', 'nora', 0, 'Cash runs out with no share sale (year and part of a year). Management says mid-2029'), ('o2', 'no2', 40, 'Cash reaches the 40 loan minimum with no share sale and no more loans')):
            a, z = L(2), L(1+m.Y); rr = R[src]; mt = f'MATCH(TRUE,INDEX($C${rr}:${z}${rr}<{lim},0),0)'; r += 1; m.put(ws, r, 1, lab, bold=True); m.put(ws, r, 2, f'=IFERROR(2026+{mt}+(INDEX($B${rr}:${z}${rr},{mt})-{lim})/(INDEX($B${rr}:${z}${rr},{mt})-INDEX($C${rr}:${z}${rr},{mt})),"not reached")', '0.0', bold=True); X[n, k] = r
    m.run = {'r_o1': f"Runway!$B${X['Base', 'o1']}", 'r_o2': f"Runway!$B${X['Base', 'o2']}", 'r_b1': f"Runway!$B${X['Bear', 'o1']}", 'r_b2': f"Runway!$B${X['Bear', 'o2']}"}
    r += 2; m.sec(ws, r, 'C. What a share sale does to holders (base value)', 8); r += 1; m.head(ws, r, ['Sale, US$ m', 'Sale price', 'New shares (m)', 'Growth in shares', 'Value per share before', 'After', 'Change'])
    for amt in (350, 500):
        for f in (.5, 1, 1.5): r += 1; m.put(ws, r, 1, amt, 'm0', '0000FF'); m.put(ws, r, 2, f"={f}*{m.G['price']}", 'px'); m.put(ws, r, 3, f'=A{r}/B{r}', 'm'); m.put(ws, r, 4, f'=C{r}/rNPV_Base!C{R_SH}', 'p'); m.put(ws, r, 5, f'=rNPV_Base!C{R_PS}', 'px'); m.put(ws, r, 6, f'=(E{r}*rNPV_Base!C{R_SH}+A{r}*0.95)/(rNPV_Base!C{R_SH}+C{r})', 'px'); m.put(ws, r, 7, f'=F{r}/E{r}-1', 'p')
    r += 1; m.put(ws, r, 1, 'Selling shares above my value helps the holders who stay. 5% fee and discount. About 236 is left on the share-sale program.', italic=True); ws.column_dimensions['A'].width = 66
    for j in range(2, 14): ws.column_dimensions[L(j)].width = 13

def custom(m, si): return f'=rNPV_{CASES[si]}!$C${R_PS}'

def history():
    H, src = standard('BEAM'); raw = dict(zip('AQ', build('BEAM'))); X = lambda fr, e, k: ((raw[fr][e].get(k) or {}).get('val') or 0)/1e6
    for fr in 'AQ':
        for e, o in H[fr].items():
            if o.get('cash') is not None:                 # the filing's "cash and marketable securities" leaves restricted cash out; keep it in other non-current assets
                rc = max(0, X(fr, e, 'cash_restricted_total')-X(fr, e, 'cash')); o['cash'] -= rc; o['onca'] += rc; o['_rc'] = rc
            o.update({f'seg_{k}': 0.0 for k, _ in SEGS}); o['seg_lic'] = o['rev']
    for e, v in (('2026-03-31', 1.0), ('2026-06-30', 2.673), ('2026-09-30', 2.722)): H['Q'][e]['int_exp'] += v; H['Q'][e]['int_inc'] += v
    for e, v in {'2023-12-31': (155.1, 109.9, 40.0, 31.3, 53.8), '2024-12-31': (115.2, 98.8, 25.1, 34.8, 55.9), '2025-12-31': (142.7, 117.4, 28.3, 43.1, 59.1)}.items(): H['A'][e].update(zip(('k_er', 'k_sr', 'k_eg', 'k_sg', 'k_fa'), v))
    H['Q']['2026-09-30'].update(k_er=31.497, k_sr=32.242, k_eg=9.447, k_sg=12.486, k_fa=16.358)
    H['A'] = {e: v for e, v in H['A'].items() if e >= '2022'}; H['Q'] = {e: v for e, v in H['Q'].items() if e >= '2024-09-30'}
    src = [s for s in src if (s[1] == 'A' and s[2] >= '2022') or (s[1] == 'Q' and s[2] >= '2024-09-30')]
    for r in csv.reader(open(P/'facts.csv')):
        if r[0] != 'id': src.append((r[1], '', r[4], r[2]+' '+r[3], 'facts.csv row '+r[0], r[5], r[6], '2026-12-24'))
    return H, src

def extra_charts():
    """Adds four company charts each time the build draws the standard set. Wraps charts.run in memory, for BEAM only."""
    ch = sys.modules.get('charts')
    if ch is None or getattr(ch, '_beam', False): return
    base = ch.run; ch._beam = True
    def run(t):
        base(t)
        if t == 'BEAM': draw(ch)
    ch.run = run
def draw(ch):
    plt = ch.plt; r = json.loads((P/'results.json').read_text()); out = HERE/'charts'; C = ch.C; B = r['rows']; f0 = r['fyl'][0]; b = B['Base']; g = lambda k: b['v_'+k][f0]; N = (sum(g(k) for k in SUMR)+g('cash')+g('oth')+g('debt'))/r['V']['val']['Base']
    parts = [('Cash less loan\nand claims', ['cash', 'oth', 'debt']), ('Risto-cel', ['ris']), ('BEAM-302: cost,\nthen sale', ['aat', 'sale']), ('BEAM-301, 304,\npartners', ['gsd', 'pku', 'lic']), ('Early research:\ncost', ['res']), ('Early research:\nvalue made', ['plat']), ('Development\nstaff, plant', ['sup']), ('Overhead,\nstock pay', ['gna', 'sbc']), ('Tax, capital,\nclosing', ['tax', 'capwc', 'shut'])]
    v = [sum(g(k) for k in ks)/N for _, ks in parts]; f, a = plt.subplots(figsize=(7.6, 3.4)); cum = 0; labs = [p[0] for p in parts]+['Value per\nshare', 'Price today']; top = 0
    for i, x in enumerate(v): a.bar(i, abs(x), bottom=min(cum, cum+x), color=C[0] if x >= 0 else C[1], width=.62); a.text(i, max(cum, cum+x)+.4, f'{x:+.1f}', ha='center', fontsize=8); cum += x; top = max(top, cum, cum-x)
    a.bar(len(v), cum, color=ch.CASE['Base'], width=.62); a.text(len(v), cum+.4, f'${cum:.1f}', ha='center', fontsize=8.5); a.bar(len(v)+1, r['price'], color='#7f8fa6', width=.62); a.text(len(v)+1, r['price']+.4, f"${r['price']:.1f}", ha='center', fontsize=8.5)
    a.set_xticks(range(len(labs))); a.set_xticklabels(labs, fontsize=7, rotation=28, ha='right'); a.set_title('Base case value per share, part by part (US$)'); a.grid(axis='x', visible=False); a.axhline(0, color='#999', lw=.8); a.set_ylim(top=max(top, r['price'])*1.13); f.tight_layout(); plt.savefig(out/'parts.png'); plt.close()
    ys = r['fyl'][1:]; f, ax = plt.subplots(1, 2, figsize=(7.6, 2.9))
    for c in CASES: ax[0].plot(ys, [B[c]['ris_t'][y] for y in ys], color=ch.CASE[c], label=c); ax[1].plot(ys, [B[c]['aat_n'][y] for y in ys], color=ch.CASE[c], label=c)
    ax[0].plot(ys, [b['ris_n'][y] for y in ys], color=ch.CASE['Base'], ls='--', lw=1.2, label='Base: Beam only'); ax[0].set_title('Sickle cell: US patients treated a year,\nall brands', fontsize=9); ax[1].set_title('BEAM-302: US patients treated a year,\nif Beam launches it', fontsize=9); ax[0].legend(fontsize=7.5); ax[1].legend(fontsize=7.5)
    for x in ax: x.tick_params(axis='x', rotation=45, labelsize=7); x.set_ylim(bottom=0)
    f.tight_layout(); plt.savefig(out/'patients.png'); plt.close()
    f, a = plt.subplots(figsize=(7.2, 3)); ys = r['fyl'][:7]; cu = lambda k: [sum(b[k][z] for z in ys[:i+1]) for i in range(len(ys))]; rs = [p+q for p, q in zip(cu('raise_s'), cu('raise_x'))]; nd = cu('draw_ss')
    a.plot(ys, [b['cash'][y] for y in ys], color=ch.CASE['Base'], label='As modeled, with a share sale'); a.plot(ys, [b['cash'][y]-s for y, s in zip(ys, rs)], color=C[1], ls='--', label='No share sale'); a.plot(ys, [b['cash'][y]-s-d for y, s, d in zip(ys, rs, nd)], color=C[5], ls=':', label='No share sale, no more loans'); a.axhline(125, color='#999', lw=.8); a.text(0.05, 20, 'loan minimum after draw B: 125', fontsize=7.5, color='#555'); a.axhline(0, color='#999', lw=.8); a.legend(fontsize=8); a.set_title('Base case cash at year end (US$ m)'); a.set_ylim(bottom=-700); plt.savefig(out/'runway.png'); plt.close()
    f, a = plt.subplots(figsize=(7.4, 3.2)); xs = r['fyl'][1:]; bot = [0.0]*len(xs)       # replaces the standard revenue chart: its history is partner income only
    for i, (k, lab) in enumerate(SEGS): v = [b['rev_'+k].get(y, 0) for y in xs]; a.bar(xs, v, bottom=bot, color=C[i % len(C)], label=lab, width=.68, edgecolor='white', linewidth=.8); bot = [p+q for p, q in zip(bot, v)]
    for x, v in zip(xs, bot): a.text(x, v+max(bot)*.012, f'{v:,.0f}', ha='center', fontsize=7.5)
    a.legend(loc='upper left', fontsize=8); a.grid(axis='x', visible=False); a.set_title('Revenue in the base case, chance-weighted (US$ m)'); plt.savefig(out/'revenue.png'); plt.close()

def config():
    extra_charts(); H, src = history(); q = H['Q']['2026-09-30']; date, price = market.close('BEAM')
    B = lambda be, ba, bu: {'Bear': be, 'Base': ba, 'Bull': bu}; ser = []
    def s(k, lab, u, f, v, why, source=J): ser.append((k, lab, u, f, v, why, source))
    # ---- company costs, before the size factor
    s('sup_d', 'Development staff, plant and quality not tied to one drug (cash; FY26 = fourth quarter)', '$m', 'm', B([26, 100, 85, 78, 66, 56, 48, 44, 40, 38, 36], [26, 100, 98, 96, 93, 90, 88, 86, 85, 85, 85], [26, 104, 108, 112, 116, 120, 123, 126, 129, 132, 135]),
      ['Management halves it by 2031', 'Cash costs were 102.0 in 3Q26: outside research 31.5, research staff 32.2, buildings and IT 16.4, overhead 21.9. Beam gives no split by drug. My split of the 80.1 that is not overhead: 28.8 on the four drugs, 26 here, 25 on early research. Flat in money of the day after 2028', 'More drugs, more staff'], SEG)
    s('res_d', 'Early research (cash; FY26 = fourth quarter)', '$m', 'm', B([25, 95, 60, 50, 45, 38, 32, 30, 30, 30, 30], [25, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100], [25, 108, 118, 128, 138, 145, 150, 150, 150, 150, 150]),
      ['Cut by more than half after setbacks', 'A quarter of today\'s spending: delivery to blood stem cells, new liver targets, ESCAPE. My split, not disclosed. It buys the platform value shown beside it', 'Good data bring more projects'], SEG)
    s('gna_d', 'Overhead (cash; FY26 = fourth quarter)', '$m', 'm', B([22.5, 90, 80, 75, 70, 64, 60, 57, 55, 54, 53], [22.5, 92, 97, 102, 107, 110, 113, 116, 119, 122, 125], [22.5, 95, 108, 120, 132, 142, 150, 156, 162, 168, 174]), ['Cut after setbacks', '21.9 in 3Q26, up from about 17 a quarter in FY25 as launch staff and legal work grew. Grows 3 to 5% a year', 'Larger commercial company'], SEG)
    s('sbc_pct', 'Stock compensation (US$ m a year, not a % here; FY26 = fourth quarter)', '$m', 'm', B([18.7, 74, 60, 54, 48, 42, 38, 35, 33, 32, 31], [18.7, 76, 77, 78, 80, 82, 84, 86, 88, 90, 92], [18.7, 80, 90, 98, 106, 112, 118, 124, 130, 136, 142]), '18.6 in 3Q26, 94.2 in FY25. Counted in full as a cost', SEG)
    s('lic_d', 'Partner milestones and royalties, risk-weighted (FY26 = fourth quarter)', '$m', 'm', B([.3, 3, 3, 4, 5, 5, 5, 5, 5, 5, 5], [.3, 8, 10, 12, 15, 15, 15, 15, 15, 12, 12], [.3, 20, 25, 30, 35, 35, 30, 30, 25, 22, 20]), ['About 7% of the paper total', 'Paper total 650: up to 350 from Pfizer for one liver drug, up to 300 more from Lilly on the heart drugs it bought. I count about 20%. Lilly\'s first heart drug starts Phase 2 about now', 'About 42% of the paper total'], TENK)
    s('capex_core_d', 'Capital spending', '$m', 'm', B([2]+[8]*3+[5]*7, [2, 12, 14]+[12]*8, [2, 16, 25, 30, 25, 20, 20, 20, 20, 20, 20]), '5.9 in 9M26, 15.0 in FY25. The North Carolina plant is built', SEG)
    s('dep_core_r', 'Depreciation rate', '%', 'p', [.22]+[.2]*10, '5.4 a quarter on 94.0 of net property', SEG); s('amort_d', 'Amortization', '$m', 'm', [0]*11, 'No intangibles', BAL)
    s('cash_yield', 'Interest earned on cash', '%', 'p', [.034, .034, .033]+[.032]*8, '3Q26: 6.1 net income plus 2.7 of loan interest on 1,044 is 3.4% a year', SEG)
    s('px_index', 'Share price path used when shares are issued (multiple of today)', 'x', 'n2', B(PXI['Bear'], PXI['Base'], PXI['Bull']), 'Runs from today\'s price to the case\'s own year-5 and year-10 share prices. Decides how many shares stock pay and share sales cost', J)
    s('eq_raise', 'Planned sale of shares', '$m', 'm', B([0]*11, [0, 0, 350]+[0]*8, [0, 0, 400]+[0]*8), ['None planned. The model sells shares when cash falls to the minimum', 'After the BEAM-302 data in 1H28. The company has sold shares every one to two years', 'Raised on good data'], J)
    # ---- loan
    s('draw_ss', 'Sixth Street loan: new money', '$m', 'm', B([0, 100]+[0]*9, [0, 100, 100]+[0]*8, [0, 200, 0, 0, 100]+[0]*6), ['Draw A comes when FDA accepts the filing. The delay loses draw B', 'Draw A in 2027 and draw B in 2028. The third needs an undisclosed sales target, so I leave it out', 'All three parts that Beam can earn alone'], LOAN)
    s('repay_ss', 'Sixth Street loan: repaid', '$m', 'm', B([0]*7+[200.364]+[0]*3, [0]*7+[300.364]+[0]*3, [0]*7+[400.364]+[0]*3), 'Due 24 February 2033 in one payment', LOAN); s('rate_ss', 'Sixth Street loan: interest rate, all in', '%', '0.0%', [.106]*7+[.018]+[0]*3, 'Effective rate 10.6%, incl. fees. 2033 column covers two months', LOAN)
    for k, lab, v, why in [('ar', 'Receivables, % of revenue', [0, 0, .12]+[.12]*8, 'None today; about 45 days once products sell'), ('inv', 'Inventory, % of revenue', [0, 0, .06]+[.06]*8, 'Judgment'), ('oca', 'Other current assets: year-end balance in US$ m, not a %', [round(q['oca'], 1)]*11, 'Today\'s level, then follows cash costs'), ('ap', 'Payables: year-end balance in US$ m, not a %', [round(q['ap'], 1)]*11, 'Today\'s level, then follows cash costs'),
                       ('cl', 'Contract liabilities: year-end balance in US$ m, not a %', [0]*11, 'None left: the old deals have been fully booked'), ('ocl', 'Accrued and other current liabilities: year-end balance in US$ m, not a %', [round(q['ocl'], 1)]*11, 'Today\'s level. All but the 15.6 of leases then follows cash costs')]:
        s(k+'_pct', lab, '%' if k in ('ar', 'inv') else '$m', 'p' if k in ('ar', 'inv') else 'm', v, why, BAL)
    c = lambda k, lab, u, f, v, why, so=J: (k, lab, u, f, v, why, so)
    scal = [c('prob', 'Probability', '%', 'p', [.30, .50, .20], 'Bear 30%: needs both a slow sickle cell market and a harder FDA. Each is about a one-in-two risk on its own, and they are only partly linked. Lower than my 35% for CRSP, because both lead drugs already work in patients. Bull 20%: needs a price near US$1.35m, new patients at the best pace on record and rivals that stumble, all together. Kept when the patient numbers were corrected on 25 December 2026: these odds rest on judgment, not on a list'),
        c('wacc', 'Discount rate', '%', 'p', .11, 'Clinical risk sits in the odds, so the rate covers business and funding risk only. Ten-year Treasury about 5% plus 6 points. Same as CRSP. Measured beta is 2.2', 'https://alacrita.com/wp-content/uploads/2018/09/Pharmaceutical-Asset-Valuation-When-to-Use-NPV-vs-rNPV.pdf'),
        c('infl', 'Yearly rise in drug prices and fixed selling cost', '%', 'p', .02, 'The same for every drug. Company costs are entered in money of the day'), c('ero', 'Yearly loss of share after exclusivity ends', '%', 'p', .25, 'As in my CRSP model'),
        c('roy', 'Royalties to Harvard, Broad and Editas, % of sales', '%', 'p', .08, 'MY ASSUMPTION. Filings give ranges only: Harvard low single digit, Broad low single digit, Editas a pass-through plus low to mid single digit. 2.5% + 2.5% + 3% = 8%. Reductions exist and are not quantified. Tested at 5% and 12% on the Tests tab', TENK), c('roy2', 'BEAM-302: extra royalty from the 2024 settlement, through 2038', '%', 'p', .01, '1% on BEAM-302. Risto-cel is not named', LIC),
        *prog_scalars(), c('pmul', 'Early research: value created per dollar spent', 'x', 'n2', [.3, 1, 1.15], 'Base 1.0: research earns its cost of capital and no more. The market prices all of Beam at about 0.9 times what it has lost since 2017. Bear 0.3: some projects are sold. Bull 1.15 gives about 900 of value, the figure my CRSP bull uses. Both rest on the same prices: 2,100 (Capstan) and 3,250 (Kelonia) for in vivo cell-editing companies in Phase 1. Was 2.0 before the review', 'data/research.md section I; companies/CRSP/data/research.md'),
        c('cut', 'Share of company cost cut from 2029 if BEAM-302 fails or is stopped', '%', 'p', .9, 'BEAM-302 is the reason for the current size. 10% is left: a board that closes or shrinks the company, not one that burns the cash. Risto-cel pays for its own plant, launch team and centres in its own lines. Before the review this was 70% for BEAM-302 and 20% for risto-cel. The second part made bad risto-cel news raise the value'), c('cut2', 'Tests tab only: extra share of company cost that stays if BEAM-302 fails and risto-cel carries on', '%', 'p', .2, 'Used in one test, not in the value'),
        c('aat_sale', 'Price for BEAM-302 if Beam stops it and the data hold', '$m', 'm', 127, 'What the market pays for all of Wave after cash. Wave has a rival drug with human data, and GSK gave that drug back. Counted only when the case stops BEAM-302', 'https://stockanalysis.com/stocks/wve/statistics/'), c('rsu_c', 'Unbooked cost of unvested stock units already in the share count', '$m', 'm', 81.6, 'The 3.826m units are counted as shares, so this part of future stock pay is not charged a second time. Booked evenly over the period below. The 85.0 for options stays charged: they are under water at the bear and base values', AWD), c('lease_c', 'Part of accrued liabilities that is current lease debt: does not follow costs', '$m', 'm', 15.645, 'Paid through rent, which is already in the cost lines', 'https://data.sec.gov/api/xbrl/companyconcept/CIK0001745999/us-gaap/OperatingLeaseLiabilityCurrent.json'), c('rsu_y', 'Years over which it is booked', 'yrs', '0.0', 2.7, 'Weighted-average period', AWD), c('t_oh', 'Company cost growth after 2036', '%', 'p', [-.12, -.07, -.05], 'Shrinks with the ageing drugs, because no new ones are modeled'), c('t_lic', 'Partner money growth after 2036', '%', 'p', -.1, 'Fades'),
        c('tg', 'Terminal growth (DCF cross-check only)', '%', 'p', .02, 'Drugs lose exclusivity, so growth forever needs new research'), c('tm', 'Terminal operating margin (DCF cross-check only)', '%', 'p', [.10, .25, .35], 'Mature biotech after replacement research'), c('ronic', 'Return on new capital after year 10 (DCF cross-check only)', '%', 'p', [.11, .15, .20], 'Not far above the discount rate'),
        c('tax_rate', 'Tax rate', '%', 'p', .25, '21% federal plus state', TENK), c('dep_cogs', 'Share of depreciation in cost of revenue', '%', 'p', 0, 'None today'), c('dep_rnd', 'Share of depreciation in R&D', '%', 'p', .8, 'Plant and laboratories'), c('am_cogs', 'Share of amortization in cost of revenue', '%', 'p', 0, 'None'), c('sbc_cogs', 'Share of stock comp in cost of revenue', '%', 'p', 0, 'None'), c('sbc_rnd', 'Share of stock comp in R&D', '%', 'p', .6, '56.1 of 94.2 in FY25', TENK),
        c('min_cash', 'Minimum cash before the model sells shares', '$m', 'm', 150, 'The loan needs 125 after draw B while market value is below 1.75bn', LOAN), c('nol0', 'Tax losses available at start', '$m', 'm', 1500, '512 of federal losses at end 2025, about 330 lost in 9M26, about 400 of research cost still to be deducted, and 71.9 of federal credits worth about 290 of losses at 25%. An ownership change could limit their use', TENK),
        c('other_claims', 'Other claims, less the Orbital escrow', '$m', 'm', [-8.6, -5.9, 79.2], 'Acquisition payments 7.2, plus success payments to Harvard and Broad: 2, 4.7 (book value) and 90. Those rise with the share price, up to 90 each, so they cost most in bull. Less 70% of the 25.8 still in the Orbital escrow, in every case', S_+'000119312526444455/R16.htm'),
        c('exit_metric', 'Exit basis (not used: see case sheets, section 13)', '#', 'i', 2, 'Exit value is the rNPV rolled forward to that year'), c('exit_eb5', 'Year-5 EV / EBITDA (not used)', 'x', 'x', 0, 'Not used'), c('exit_s5', 'Year-5 EV / sales (not used)', 'x', 'x', 0, 'Not used'), c('exit_eb10', 'Year-10 EV / EBITDA (not used)', 'x', 'x', 0, 'Not used'), c('exit_s10', 'Year-10 EV / sales (not used)', 'x', 'x', 0, 'Not used'), c('div_ps', 'Dividends per share', '$', 'n2', 0, 'None'),
        c('w_dcf', 'Weight: DCF', '%', 'p', 0, 'Cross-check only. A perpetuity does not fit one-time cures that use up their patients'), c('w_exit', 'Weight: year-5 exit value', '%', 'p', 0, 'Same rNPV seen from 2031, so it adds nothing new'), c('w_cust', 'Weight: rNPV', '%', 'p', 1, 'Main method')]
    qin = [(f'ph_{k}', f'Share of annual revenue: {n}', '%', 'p', [1]+[.25]*4+([.10, .20, .30, .40] if k == 'ris' else [.25]*4), 'Launch year builds up' if k == 'ris' else 'Even through the year', J) for k, n in SEGS]
    Z = '=0'; rows = []
    for k, n, _ in PROG: rows += [n+' (from rNPV tab)', Row(k+'_t', 'US patients treated, all brands', '#', 'n0', d=Z, agg=None), Row(k+'_n', 'US patients treated by Beam if approved', '#', 'n0', d=Z, agg=None), Row(k+'_u', 'Worldwide sales if approved', d=Z, agg=None), Row(k+'_r', 'Sales x chance', d=Z, agg=None), Row(k+'_c', 'Cost of goods and royalties', d=Z, agg=None), Row(k+'_s', 'Selling cost', d=Z, agg=None), Row(k+'_d', 'Trial cost x chance', d=Z, agg=None), Row(k+'_m', 'Milestones to licensors x chance', d=Z, agg=None)]
    pl = lambda b: '='+'+'.join('{%s_%s}' % (k, b) for k in KEYS)
    xk = [('x_cap', 'Diluted market value'), ('x_net', 'Net cash after claims'), ('x_need', 'Price of the business'), ('x_ops', 'Base value of the business'), ('x_gap', 'Gap'), ('x_gross', 'Base gross drug value'), ('x_ovh', 'Company costs and tax'), ('x_gx', 'Price / gross drug value'), ('x_m0', 'BEAM-302 sales multiple needed, my odds'), ('x_m85', 'at 85% odds'), ('x_m100', 'if certain'), ('x_pk0', 'Peak sales needed, my odds'), ('x_pk100', 'Peak sales needed if certain'), ('x_pt0', 'Beam patients in best year needed'), ('x_a1900', 'Value at a 1,900 peak'), ('x_a2500', 'Value at a 2,500 peak'), ('x_a4000', 'Value at a 4,000 peak'), ('x_p85', 'Value at 85% odds'), ('x_2x', 'Value with BEAM-302 sales doubled'), ('x_2x1', 'Value with sales doubled and approval certain'),
        *[(f't_{k}', 'Test, weighted value: '+k) for k in ('0', 'roy5', 'roy12', 'mil2', 'px-', 'px+', 'px50', 'dose', 'noex', 'late', 'ris0', 'own', 'ris2', 'nov', 'half', 'nocut', 'cut50', 'sale0', 'saleh', *['np_'+k for k, *_ in NPV_])], ('t_keep', 'Base value if Beam keeps BEAM-302'), ('t_sell', 'Base value if Beam sells BEAM-302'), ('t_buyh', 'Half of the worth of BEAM-302 to a buyer in 2028, base, US$ m'), ('t_fbase', 'Base value if BEAM-302 fails'), ('t_sbase', 'Base value if BEAM-302 is approved'), ('t_lbase', 'Base value if BEAM-302 is two years late'), ('t_fbull', 'Bull value if BEAM-302 fails'), ('t_sbull', 'Bull value if BEAM-302 is approved'), ('t_both', 'Base value if both lead drugs are approved'), *[(f'w_s_{k}', f'{k}: chance Beam sells it, all cases') for k in KEYS], *[(f'{a}_{e}', f'{l}: {EVL[e][0]}') for e in EVL for a, l in (('ev', 'Value if'), ('eb', 'Bear odds after'), ('ea', 'Base odds after'), ('eu', 'Bull odds after'), ('ep', 'Chance of'))], *[(f'w_{a}_{k}', f'{k}: {l}') for a, l in (('p', 'weighted chance of approval'), ('k', 'base peak sales, 2026 money'), ('h', 'base peak Beam patients')) for k in KEYS], *[(f'x_d{d}', f'Weighted value at a {d}% rate') for d in range(8, 15)],
        ('x_g1', 'Net cash per share'), ('x_g2', 'Base value before company costs'), ('x_g2w', 'Weighted value before company costs'), ('x_g3', 'Base value to a large buyer'), ('x_g3w', 'Weighted value to a large buyer'), ('x_wind', 'Bear wind-up value'), ('x_ov', 'Awards counted twice, per share'), ('x_rec', 'Market price of the business / losses to date'), ('s_cat', 'Sickle cell category peak, base, 2026 money'), ('s_catb', 'same, bear'), ('s_catu', 'same, bull'), ('s_pk', 'Sickle cell patients at peak, base'), ('s_cum', 'Treated by 2036, base'), ('s_pct', 'as a share of 10,000'), ('s_ck', 'US sickle cell share of Casgevy implied, 2034'), ('a_px', 'BEAM-302 net price, base, US$ k'), ('a_pxb', 'bear'), ('a_pxu', 'bull'), ('a_be', 'Years to break even'), ('a_be8', 'Years to break even at 8%'), ('a_five', 'Value of five payments / one'), ('a_cum', 'Share of diagnosed treated by 2040, base'), ('r_o1', 'Base: cash runs out with no share sale'), ('r_o2', 'Base: cash hits 40 with no share sale or loan'), ('r_b1', 'Bear: same as first'), ('r_b2', 'Bear: same as second')]
    rows += ['Revenue lines', Row('aat_x', 'Sale of BEAM-302 if stopped (in partner revenue)', d=Z, agg=None), Row('rev_ris_d', 'Risto-cel', d='={ris_r}', agg=None), Row('rev_aat_d', 'BEAM-302', d='={aat_r}', agg=None), Row('rev_oth_d', 'BEAM-301 and BEAM-304', d='={gsd_r}+{pku_r}', agg=None), Row('rev_lic_d', 'Partners', d='={lic_d}+{aat_x}', ab='seg_lic', agg=None),
        'Cost lines', Row('cost_cogs', 'Cost of goods and royalties, all drugs', d=pl('c'), agg=None), Row('cost_dev', 'Trial cost, all drugs', d=pl('d'), agg=None), Row('cost_mile', 'Milestones to licensors', d=pl('m'), agg=None), Row('cost_sell', 'Selling cost, all drugs', d=pl('s'), agg=None), Row('e_sup', 'Development staff, plant and quality, after the size factor', d=Z, agg=None), Row('e_res', 'Early research, after the size factor', d=Z, agg=None), Row('e_gna', 'Overhead, after the size factor', d=Z, agg=None),
        'rNPV results today (first column only, US$ m)', *[Row('v_'+k, SLAB[k], d=Z, agg=None) for k in SUMR], Row('v_ops', 'Value of the business', d=Z, agg=None), Row('v_cash', 'Cash and securities', d=Z, agg=None), Row('v_oth', 'Other claims, net', d=Z, agg=None), Row('v_debt', 'Loan', d=Z, agg=None), Row('tot_nv', 'Value of the business at year end', d=Z, agg=None), Row('rsu_d', 'Stock pay for unvested units already in the share count', d=Z, agg=None), Row('rn_tot', 'Total cash flow after tax, before interest', d=Z, agg=None),
        'Results of the other tabs (first column only)', *[Row(k, lab, 'x', 'n2', d=Z, agg=None) for k, lab in xk]]
    costs = [('cogs', 'Cost of goods and royalties', 'cogs', None, None, 'cost_cogs'), ('dev', 'Trials', 'rnd', None, None, 'cost_dev'), ('sup', 'Development staff, plant and quality', 'rnd', None, None, 'e_sup'), ('res', 'Early research', 'rnd', None, None, 'e_res'), ('mile', 'Milestones to licensors', 'rnd', None, None, 'cost_mile'), ('gna', 'Overhead', 'sga', None, None, 'e_gna'), ('sell', 'Selling and launch', 'sga', None, None, 'cost_sell')]
    FM = 'FMP financial-estimates, 2026-12-24 (analyst means), data/raw/fmp_estimates.json'
    return dict(ticker='BEAM', name='Beam Therapeutics', cur='USD', gaap='US GAAP', ppy=4, stub=1, last_actual='2026-09-30', price=round(price, 2), price_date=date, price_src='StockAnalysis daily history, shared/data/raw/px_BEAM.json', fy_label=lambda d: f'FY{d:%y}', segments=SEGS, hist=H, sources=src, accdef=ACCDEF, xkeys=[k for k, _ in xk],
        inputs_note='The statements carry expected values: every line of a drug is multiplied by its chance of getting that far.', ppe_classes=[('core', 'Property and equipment', 'declining')], debt=[('ss', 'Sixth Street loan due February 2033')],
        globals=[('open_ppe_core', 'Opening property and equipment', '$m', q['ppe'], 'm', 'Balance sheet 30 Sep 2026', BAL), ('open_debt_ss', 'Opening loan, carrying value', '$m', q['debt'], 'm', '100.0 principal plus the 4.0 final fee, less cost not yet booked', LOAN), ('aug', 'Weekly replacement therapy, Medicare spend per user in 2025', '$k', 99.565, 'n1', 'The price to compare BEAM-302 with. Medicare Part B, 1,358 users. Some start, stop or die in the year, so a full year costs about 18% more. See the Tests tab', CMSQ)],
        scalars=scal, series=ser, qinputs=qin, driver_rows=rows, costs=costs,
        shares=dict(basic=[('Common shares, 21 December 2026, incl. 1.08m issued to Editas on 16 December', 104.598695, '2026-12-21', S3), ('Pre-funded warrants, US$0.01 strike', 1.404988, '2026-09-30', EQN)], deal=0,
            options=[('Options not yet exercisable, average strike', 4.525745, 27.18, AWD), ('Options exercisable, average strike', 8.206874, 39.19, AWD), ('Restricted stock units', 3.825844, 0, AWD)], converts=[],
            notes=['Options come in two groups. The strike of the first is my arithmetic from the two averages Beam reports (all 34.92, exercisable 39.19). No finer strike table is given, so options with low strikes are undercounted.', 'Unvested stock units (3.83m) are in the count. Their unbooked cost (81.6) is therefore taken out of future stock pay, in the value and in the share count of later years. The 85.0 for options stays charged. The filing gives one figure for stock units and restricted awards together, so a few may already be in the common count.', 'About 236 of shares can still be sold through the at-the-market program. None was sold in 2025 or the first nine months of 2026. Awards can add 4% a year to the share count until 2029.']),
        case_story={'Bear': 'FDA sends risto-cel back at the end of 2027 and draw B is lost. The sickle cell market stays near 300 US patients a year, too few to pay for a third launch. In 2028 FDA asks for a longer BEAM-302 trial with lung scans, which moves launch to 2032, behind Serapha, at a lower price. Neither drug is then worth its remaining cost to a company of this size. Beam cuts deeply in 2028, stops both, and sells BEAM-302 for what the market pays for Wave today. Most of the cash is already spent.',
            'Base': 'Risto-cel is approved around the end of 2027 and settles at a third of a market that treats about 690 US patients a year at its peak. BEAM-302 data hold in 1H28. But only 300 new patients a year join the group that can be treated, rivals arrive from 2030 and take half, and the net price is just under US$1m. That does not pay for a company of this size, so on my numbers Beam does a little better by selling BEAM-302 after the data and cutting the company. Going on and launching in 2029 is worth slightly less. The Tests tab shows both.',
            'Bull': 'BEAM-302 works in all 50 patients and FDA approves on time. Payers accept about US$1.35m. New patients come at the best pace on record, 600 a year net of deaths, and rivals stumble on safety or patents. Risto-cel becomes the brand of choice in a larger sickle cell market.'},
        val_note='The scenario value is the rNPV (weight 100%). The DCF line is a cross-check with zero weight: it stops at FY36 and assumes a perpetuity, which does not fit cures that use up their patients.', verdict=VERDICT, custom_note='Risk-adjusted value by drug, from the rNPV tabs', custom_value=custom,
        extra_tabs={'rNPV': hook, **{f'rNPV_{n}': case_sheet(i) for i, n in enumerate(CASES)}, 'GoStop': gostop, 'NewPatients': patients_tab, 'Tests': tests, 'SickleCell': sickle, 'AAT_Price': aat_tab, 'Runway': runway, 'ReverseRNPV': reverse_tab},
        frontier=dict(title='one-time DNA letter fixes for common liver and heart risk', years=15, years_why='Fifteen years. Beam sold its three heart targets, so it must pick new ones, prove them safe and run its own outcome trials. Lilly\'s Phase 2 is only starting now. A launch before the late 2030s is unlikely',
            story='Changing one letter of DNA in the liver becomes a normal way to prevent heart attacks and liver disease, given once to millions of people. Beam owns or co-owns two or three of these drugs, on targets that are not the ones it sold to Lilly.',
            rev=9000, rev_why='About 21.7m US adults have clogged-artery disease (my arithmetic: 12.2% of 177.7m adults, JAMA 2026) and 80% are above their LDL goal, so 17.3m. Treat 0.8% of them a year at US$45,000 net, about 139,000 people, for 6.2bn, plus 45% abroad. For scale: Repatha sold 1.09bn in 3Q26, up 37%, or 4.3bn a year. Alnylam, which built the liver RNA class, guides to about 5bn of product sales in 2026',
            margin=.40, margin_why='Judgment, the same as for CRSP. A dose is cheap to make, but the sales force is large and safety follow-up lasts for life', mult=14, mult_why='Judgment, the same as for CRSP: about 19x after-tax profit at a 25% tax rate. Below a growth multiple because a one-time cure uses up its patients', my_odds=.02, my_odds_why='Judgment, from three steps: a liver edit proves safe enough for common disease (25%, the same as for CRSP), Beam rather than Lilly, CRSP or another rival owns a leading drug although it sold its heart rights (20%), and payers fund it for more than 100,000 people a year (40%). That multiplies to 2%', shares=145, shares_why='About 110m counted today and 128m by 2036 in my bull case, growing about 1% a year with stock pay, plus options in the money. The trials are paid for from the cash of the existing drugs',
            net_cash=FR_CASH, net_cash_why='The idea sits on top of the bull case, as the guide asks. Bull cash at the end of 2036, plus its cash flow from 2037 to 2041, plus the value then left in the existing drugs, less 6,000 (my judgment) for outcome trials and launch. No interest is added. Early research value is left out, because this idea is what that research would have made. A check ties the figure to the bull case',
            notes=['None of the three cases holds this outcome. They hold only Lilly\'s remaining payments on the heart targets.', 'Lilly owns VERVE-102: one dose cut LDL by up to 62% in 35 people. Beam\'s share is up to 300 of payments and a capped part of royalties. CRSP has its own candidate, CTX310.', 'The growth rate starts from trailing revenue that was almost all old partner money, so read the odds instead.']),
        zone_alt=(['Rate 13%', 'My rate, 11%', 'Rate 9%'], lambda m: (f"rNPV!$E${m.X['dr'][.13]}", f"rNPV!$E${m.X['dr'][.09]}"), 'Beam has no product sales, so a sales multiple means nothing. The range comes from the discount rate instead: 13% at the low end, 9% at the high end. Practitioners use about 10% to 13% for such drugs.'),
        reverse=dict(m0=0, m0_why='The true margin is far below zero, which breaks the straight-line method. Zero ignores all losses on the way, so the growth shown is too low. Use the ReverseRNPV tab', s2c=3.5, s2c_why='What the base case needs: revenue added to FY36 over capital spending plus working capital', margins=[.20, .25, .30, .35, .40], verdict=['This tab suits a company with revenue to grow. Beam has no product, and almost all of the last twelve months of revenue was old partner money.', 'Growth from that base is not a useful measure. Read ReverseRNPV: it shows which BEAM-302 sales and odds the price needs.', 'The tab also ignores the losses between now and then, so it flatters the price.']),
        peers=market.peers(['CRSP', 'NTLA', 'EDIT', 'VRTX']), comps_note='Sales multiples say little here: none of the gene-editing peers has a meaningful product. Compare enterprise values: what the market pays for each pipeline after cash. The ReverseRNPV tab adds Prime and Wave, the closest rivals to BEAM-302.', comp_gp=round(sum(H['Q'][x]['rev'] for x in sorted(H['Q'])[-4:]), 1), comp_ebitda=round(sum(H['Q'][x]['ebit_rep']+H['Q'][x]['da'] for x in sorted(H['Q'])[-4:]), 0), comp_src='Reported, last four quarters. No cost of revenue is reported',
        guidance=[('Revenue', 'FY26', None, None, 38.6, '{rev@fy0}', 'm', 'Consensus needs 6.0 in the fourth quarter. Third-quarter revenue was 0.3 and the old deals are fully booked, so I see no source for it', FM), ('Revenue', 'FY27', None, None, 24.5, '{rev@fy1}', 'm', 'Range 4 to 84. I count only risk-weighted partner money. First sales come in 2028', FM), ('Revenue', 'FY28', None, None, 59.3, '{rev@fy2}', 'm', '108 of mine is the sale of BEAM-302, weighted for good data. The rest is the first year of risto-cel', FM), ('Revenue', 'FY29', None, None, 237.6, '{rev@fy3}', 'm', 'Five analysts. My base case has no BEAM-302 sales, because Beam sells the drug in 2028', FM), ('Revenue', 'FY30', None, None, 592.0, '{rev@fy4}', 'm', 'Five analysts, range 218 to 1,030. Mine is chance-weighted risto-cel and small items, with no BEAM-302', FM),
            ('Net income', 'FY27', None, None, -567, '{ni@fy1}', 'm', 'My loss is smaller. The cash runway guidance implies about 113 of spending a quarter, and mine matches that', FM), ('Net income', 'FY28', None, None, -592, '{ni@fy2}', 'm', 'My loss is smaller, because it counts the sale of BEAM-302 and no launch cost for it', FM), ('Earnings per share', 'FY26', None, None, -4.64, '({ni@fy0})/103.0', 'n2', 'Leaves out the 30 non-cash charge for the Editas patents due in the fourth quarter, about 0.29 a share', FM), ('Earnings per share', 'FY30', None, None, -1.81, '{eps@fy4}', 'n2', 'Four analysts', FM),
            ('Cash and securities', 'End of 1H29 (runway guidance)', None, None, None, '({cash@fy2}+{cash@fy3})/2-{raise_s@fy2}-{raise_x@fy2}', 'm', 'Management: cash into mid-2029 with 200 more of loans. My figure takes out share sales. It is higher because base sells BEAM-302 in 2028 and cuts costs. If Beam keeps the drug, my cash also runs out in the first half of 2029', Q3)],
        unit_econ=[('Sickle cell patients treated in the US, all brands', 'n0', '{ris_t}'), ('Risto-cel patients if approved', 'n0', '{ris_n}'), ('BEAM-302 US patients if approved', 'n0', '{aat_n}'), ('BEAM-302 worldwide sales if approved', 'm0', '{aat_u}'), ('Trial cost, chance-weighted', 'm0', '{cost_dev}'), ('Early research', 'm0', '{e_res}')],
        hist_kpis=[('k_er', 'External research cost', 'm'), ('k_sr', 'Research staff', 'm'), ('k_fa', 'Buildings and IT', 'm'), ('k_eg', 'External overhead', 'm'), ('k_sg', 'Overhead staff', 'm')],
        summary_notes=['Main value is the rNPV tab. The statements carry expected (chance-weighted) values, so no single year will look like this.', 'No value is counted for a priority review voucher. I found no designation for risto-cel or BEAM-301, and the US program ends on 30 September 2029.', 'BEAM-201 (cell therapy for leukemia) and ESCAPE are valued only inside early research.'])
