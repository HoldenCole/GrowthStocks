"""Intellia Therapeutics (NTLA) model configuration. US$ millions. Main value = risk-adjusted net present value (rNPV) by drug.
Flow: Inputs -> scenario sheets (constants and yearly drivers) -> rNPV_Bear / rNPV_Base / rNPV_Bull (drug maths, 2026-2050)
      -> back into the scenario sheets (statements for FY26-FY36) and into the Valuation tab as the company-specific value.
Method, discount rate, success-rate source and company-cost treatment follow companies/CRSP/model.py. Differences are listed in memo.md.
Sources: data/research.md, data/processed/facts.csv."""
import csv, json, os, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'shared/scripts'))
from modelkit import Row, CASES, L, F
from std import standard
import market
P = Path(__file__).parent/'data/processed'
S_ = 'https://www.sec.gov/Archives/edgar/data/1652130/'
Q3 = S_+'000119312526448673/ntla-ex99_1.htm'; BLA = S_+'000119312526385194/ntla-ex99_1.htm'; DECK = S_+'000119312526460948/ntla-ex99_1.htm'; TENK = S_+'000119312526197422/d25958dars.pdf'
R16, R17, R18, R19, R20, R23 = (S_+f'000119312526449862/R{i}.htm' for i in (16, 17, 18, 19, 20, 23)); LOAN = S_+'000119312526383645/d110798d8k.htm'; S3 = S_+'000119312526470525/d150437ds3asr.htm'
XB = 'https://data.sec.gov/api/xbrl/companyfacts/CIK0001652130.json'
JEF = 'https://stockanalysis.com/stocks/ntla/transcripts/801025-jefferies-global-healthcare-conference/'; MS = 'https://stockanalysis.com/stocks/ntla/transcripts/746169-morgan-stanley-24th-annual-global-healthcare-conference/'
FP = 'https://fiercepharma.com/pharma/ash-csl-proves-hemophilia-b-gene-therapy-hemgenix-holds-after-5-years-post-dosing'; ROC = 'https://www.biomarin.com/?p=10145'
BIO = 'BIO / Informa / QLS 2011-2020, https://www.cphi-online.com/46/resourcefile/11/36/30/2021%20Clinical%20Development%20Success%20Rates%202011-2020%20v17.pdf'
EPLO = 'https://www.ajmc.com/view/eplontersen-misses-attr-cm-end-point-shows-less-functional-decline'; HELB = 'https://www.ajmc.com/view/vutrisiran-effects-consistent-with-without-tafamidis-in-attr-cm'
HEMU = 'https://newsroom.csl.com/2026-07-24-Our-Continued-Commitment-to-the-Hemophilia-B-Community-An-Update-on-HEMGENIX-R-etranacogene-dezaparvovec-drlb-Supply-and-Patient-Access'; ICER = 'https://www.managedhealthcareexecutive.com/view/fda-approves-hemgenix-3-5-million-hemophilia-b-gene-therapy'
IQV = 'https://www.iqvia.com/insights/the-iqvia-institute/reports-and-publications/reports/the-burden-of-delayed-diagnosis-in-transthyretin-amyloid-cardiomyopathy'; PNP = 'https://ojrd.biomedcentral.com/articles/10.1186/s13023-020-01623-1'
MED = 'https://medcitynews.com/2025/08/ionis-dawnzera-fda-approval-hereditary-angioedema-hae-prophylaxis-donidalorsen-ions/'; BCJ = 'https://stockanalysis.com/stocks/bcrx/transcripts/537694-44th-annual-j-p-morgan-healthcare-conference/'; BC3 = 'https://www.webull.com/news/15866696934333440'
MHE = 'https://www.managedhealthcareexecutive.com/view/what-to-know-about-attr-cm-and-treatment-options'; MOFO = 'https://www.mofo.com/resources/insights/260407-the-ptab-reaffirms-priority-decision-for-crispr-ip'; CT1 = 'https://clinicaltrials.gov/study/NCT06128629'; CT2 = 'https://clinicaltrials.gov/study/NCT06672237'
JUDG = 'Judgment'
EDV = 'https://www.sec.gov/Archives/edgar/data/1650664/000165066423000038/edit-20231212.htm'
# Low, middle and high of the inputs that nothing ties to lonvo-z uptake. In the headline they follow the case. For the strict test independent_check.py draws them apart: 27 combinations in each case
FREE = {'px': [{'lz_price': a, 'lz_cog': b} for a, b in ((1.4, .12), (1.9, .08), (2.4, .06))], 'p2': [{'cm_p2': x} for x in (.15, .32, .49)], 'np': [{'nx_price': a, 'nx_cog': b} for a, b in ((450, .15), (650, .12), (900, .09))]}
Y0, YN = 2026, 2050; NY = YN-Y0+1; C0 = 5            # rNPV year columns start at E (2026 = fourth quarter only)
yc = lambda y: L(C0+y-Y0)
TEST = json.loads(os.environ.get('NTLA_TEST', '{}'))                    # used by sensitivity.py only: {input: new values}
FLIP = json.loads((P/'flips.json').read_text()) if (P/'flips.json').exists() else {}
RERUN = json.loads((P/'reruns.json').read_text()) if (P/'reruns.json').exists() else []
PR = [('cm', 'Nex-z: heart disease (ATTR-CM)'), ('pn', 'Nex-z: nerve disease (ATTRv-PN)')]
SEGS = [('lz', 'Lonvo-z (HAE)'), ('nx', 'Nex-z, all sales before Regeneron share'), ('col', 'Regeneron cost share, licences')]

# ---------------------------------------------------------------- rNPV calculation sheet, one per case
SUMR = ['lz', 'cm', 'pn', 'plat', 'lic', 'urd', 'gna', 'sbc', 'taxo', 'capwc', 'after']
SLAB = {'lz': 'Lonvo-z: hereditary angioedema (HAE)', **dict(PR), 'plat': 'Early platform (unnamed research targets, Regeneron targets beyond haemophilia)', 'lic': 'Licence milestones and royalties (haemophilia B at Regeneron, small stakes)', 'urd': 'Less: research, staff and buildings not tied to a drug', 'gna': 'Less: company overhead', 'sbc': 'Less: stock compensation (new awards only)', 'taxo': 'Tax losses and company costs deducted, less minimum tax', 'capwc': 'Less: capital spending and working capital', 'after': 'Cash flows after 2050, and last loss-making years left out'}
SR = {k: 6+i for i, k in enumerate(SUMR)}; R_OPS = 6+len(SUMR); R_CASH, R_DEBT, R_EQ, R_PS, R_PSX = (R_OPS+i for i in range(1, 6))
LZ_ROWS = ['ex', 'lo', 'lt', 'oo', 'ot', 'pts', 'cum', 'pen', 'px', 'us', 'exus', 'prob', 'rev', 'cogs', 'roy', 'lic2', 'sv', 'sf', 'dev', 'op', 'tax', 'cf', 'ug', 'nv']
P_ROWS = ['f', 'pts', 'px', 'us', 'prob', 'rev', 'cogs', 'roy', 'comm', 'dev', 'regn', 'op', 'tax', 'cf', 'ug', 'nv']
CORP_ROWS = ['lic', 'urd', 'gna', 'sbc', 'sbcr', 'mtax', 'ebt', 'pool', 'used', 'cred', 'capd', 'cap', 'cost', 'wc', 'tail', 'pre', 'rem', 'shut', 'stop', 'tot', 'totnv']
R0 = R_PSX+3; RT, RDF, RX = R0+1, R0+2, R0+3
RL = {k: R0+5+i for i, k in enumerate(LZ_ROWS)}; RP = {}; _r = RL['nv']+2
for k, _ in PR: RP[k] = {f: _r+1+i for i, f in enumerate(P_ROWS)}; RP[k]['h'] = _r; _r += len(P_ROWS)+2
RK = {k: _r+1+i for i, k in enumerate(CORP_ROWS)}; RK['h'] = _r

def vps(E, m):
    """Value per share: stock units always count, options by the treasury method."""
    o1 = int(m.named['opt_n'].split('$')[2].split(':')[0]); N = f"({m.named['sh_basic']}+Shares!$B${o1+1})"; on, ok = f'Shares!$B${o1}', f'Shares!$C${o1}'
    return f'IF(({E})/{N}<={ok},({E})/{N},(({E})+{on}*{ok})/({N}+{on}))'

def nsh(m): return f"({m.named['sh_basic']}+Shares!$B${int(m.named['opt_n'].split('$')[2].split(':')[0])+1})"   # common shares plus stock units
def case_sheet(si):
    n = CASES[si]
    def f(m, ws):
        t = f'rNPV_{n}'; m.title(t, f'Risk-adjusted value by drug, {n} case', 'US$ millions. Every cash flow is multiplied by the chance of getting that far. 2026 column = fourth quarter only. Inputs come from the Inputs tab through the scenario sheet.')
        S = lambda k: f'{n}!$D${m.sr[k]}'; sc = lambda k, y: f"{n}!{L(m.col['fy', y-Y0])}${m.pos[k]}"; T = m.G['valdate']; w = S('wacc'); a, z = yc(Y0), yc(YN); h = f'${R0}'
        rng = lambda r: f'${a}${r}:${z}${r}'; last = yc(YN)
        m.sec(ws, 4, 'Value today', 6); m.head(ws, 5, ['Item', '', 'US$ m', 'Per share', '', '']); m.head(ws, R0, ['Line', 'Unit', 'PV today', 'Go on? 1 = yes']+list(range(Y0, YN+1)))
        NVR = {RL['cf']: RL['nv'], RK['tot']: RK['totnv'], **{RP[k]['cf']: RP[k]['nv'] for k, _ in PR}}
        def row(r, lab, unit, fmt, fn, pv=False, bold=False):
            m.put(ws, r, 1, lab, bold=bold); m.put(ws, r, 2, unit)
            for y in range(Y0, YN+1):
                v = fn(y, yc(y), yc(y-1) if y > Y0 else None, yc(y+1) if y < YN else None)
                if v is not None: m.put(ws, r, C0+y-Y0, v, fmt, bold=bold)
            if pv: m.put(ws, r, 3, f'=SUMPRODUCT({rng(r)},{rng(RDF)})', 'm', bold=True)
        nv = lambda cf: (lambda y, c, p, q: '=0' if q is None else f'=({q}{NVR[cf]}+{q}{cf}*(1+{w})^0.5)/(1+{w})')
        row(RT, 'Years from today (mid-year)', 'yrs', '0.00', lambda y, c, p, _: '=0' if y == Y0 else f'=(DATE({c}{h},7,1)-{T})/365'); row(RDF, 'Discount factor', 'x', '0.000', lambda y, c, p, _: f'=1/(1+{w})^{c}{RT}'); row(RX, 'Price index (2026 = 1)', 'x', '0.000', lambda y, c, p, _: '=1' if y == Y0 else f'={p}{RX}*(1+{S("infl")})')
        q = RL; ser = lambda k: (lambda y, c: sc(k, min(y, 2036)))
        gl = lambda y: '1' if y < 2029 else f'$D${RL["ug"]}'
        # ---- lonvo-z: a stock of patients that shrinks as people are treated
        m.sec(ws, R0+4, 'Lonvo-z: a stock of US patients that shrinks as people are treated', C0+NY-1); pool0 = lambda sh: f'{S("lz_us")}*{S("lz_elig")}*{sh}'
        row(q['ex'], 'Loss of exclusivity (12 years from approval)', 'x', '0.00', lambda y, c, p, _: f'=(1-{S("ero")})^MAX(0,{c}{h}-2027-{S("lz_ex")}+1)')
        row(q['lo'], 'Untreated patients on yearly preventive drugs, start of year', '#', 'n0', lambda y, c, p, _: '='+pool0(S('lz_ltp')) if y <= 2027 else f'={p}{q["lo"]}-{p}{q["lt"]}+{S("lz_new")}*{pool0(S("lz_ltp"))}')
        row(q['lt'], 'Of these, treated in the year if approved = pool x share that changes drug x share of those who pick lonvo-z', '#', 'n0', lambda y, c, p, _: f'={c}{q["lo"]}*{S("lz_sw")}*{ser("lz_win")(y, c)}*{c}{q["ex"]}')
        row(q['oo'], 'Untreated patients on attack drugs only, start of year', '#', 'n0', lambda y, c, p, _: '='+pool0(f'(1-{S("lz_ltp")})') if y <= 2027 else f'={p}{q["oo"]}-{p}{q["ot"]}+{S("lz_new")}*'+pool0(f'(1-{S("lz_ltp")})'))
        row(q['ot'], 'Of these, treated in the year if approved', '#', 'n0', lambda y, c, p, _: f'={c}{q["oo"]}*{ser("lz_od")(y, c)}*{c}{q["ex"]}')
        row(q['pts'], 'US patients treated if approved', '#', 'n0', lambda y, c, p, _: f'={c}{q["lt"]}+{c}{q["ot"]}', bold=True); row(q['cum'], 'Treated so far if approved', '#', 'n0', lambda y, c, p, _: f'={c}{q["pts"]}' if y == Y0 else f'={p}{q["cum"]}+{c}{q["pts"]}')
        row(q['pen'], 'Treated so far, % of today\'s eligible patients', '%', 'p', lambda y, c, p, _: f'={c}{q["cum"]}/({S("lz_us")}*{S("lz_elig")})'); row(q['px'], 'Net price', '$m', 'n2', lambda y, c, p, _: f'={S("lz_price")}*{c}{RX}')
        row(q['us'], 'US sales if approved', '$m', 'm', lambda y, c, p, _: f'={c}{q["pts"]}*{c}{q["px"]}'); row(q['exus'], 'Income from partners outside the US if approved', '$m', 'm', lambda y, c, p, _: f'=IF({c}{h}>=2029,{S("lz_exus")}*{c}{q["us"]},0)')
        row(q['prob'], 'Chance of approval', '%', 'p', lambda y, c, p, _: '=0' if y == Y0 else f'={S("lz_p")}*{gl(y)}'); row(q['rev'], 'Revenue x chance', '$m', 'm', lambda y, c, p, _: f'=({c}{q["us"]}+{c}{q["exus"]})*{c}{q["prob"]}', pv=True, bold=True)
        ue = lambda c: f'{c}{q["us"]}*{c}{q["prob"]}'
        row(q['cogs'], 'Less cost of goods', '$m', 'm', lambda y, c, p, _: f'={ue(c)}*{S("lz_cog")}', pv=True); row(q['roy'], 'Less royalty to Caribou (University of California patents)', '$m', 'm', lambda y, c, p, _: f'={ue(c)}*{S("roy1")}', pv=True); row(q['lic2'], 'Less second patent licence, if one is needed', '$m', 'm', lambda y, c, p, _: f'={ue(c)}*{S("roy2")}', pv=True)
        row(q['sv'], 'Less selling and patient support that moves with sales', '$m', 'm', lambda y, c, p, _: f'={ue(c)}*{S("lz_sellv")}', pv=True); pay = lambda c, y: '1' if y == Y0 else f'(0.35+0.65*{S("lz_p")})' if y == 2027 else S('lz_p')
        fx = lambda c, y: f'{sc("lz_fix", y)}*{pay(c, y)}' if y <= 2036 else f'{sc("lz_fix", 2036)}*{pay(c, y)}*{c}{RX}/{yc(2036)}{RX}*{c}{RL["ex"]}'; dx = lambda c, y: f'{sc("lz_dev", y)}*{pay(c, y)}' if y <= 2036 else f'{sc("lz_dev", 2036)}*{pay(c, y)}*{c}{RL["ex"]}'
        def go(r, y0, expr, force=None):
            """Cash flow after tax if never stopped, and the decision in column D: go on only if the later cash flows are worth more than nothing."""
            row(r, f'Same, if never stopped. Column D: carry on after {y0-1} only if the cash flows from {y0} are worth more than nothing today', '$m', 'm', lambda y, c, p, _: None if y < y0 else f'={expr(c, y)}-{S("tax_rate")}*MAX(0,{expr(c, y)})')
            pvx = f'SUMPRODUCT({yc(y0)}{r}:{yc(YN)}{r},{yc(y0)}{RDF}:{yc(YN)}{RDF})'; m.put(ws, r, 4, f'=IF({pvx}>0,1,0)' if force is None else f'=IF(OR({force}=1,{pvx}>0),1,0)', 'i', bold=True)
        row(q['sf'], 'Less sales team and launch cost, fixed part', '$m', 'm', lambda y, c, p, _: f'={fx(c, y)}*{gl(y)}', pv=True); row(q['dev'], 'Less trials, follow-up and factory work', '$m', 'm', lambda y, c, p, _: f'={dx(c, y)}*{gl(y)}', pv=True)
        row(q['op'], 'Operating cash flow before tax', '$m', 'm', lambda y, c, p, _: f'={c}{q["rev"]}-SUM({c}{q["cogs"]}:{c}{q["dev"]})', pv=True); row(q['tax'], 'Tax on profits', '$m', 'm', lambda y, c, p, _: f'={S("tax_rate")}*MAX(0,{c}{q["op"]})', pv=True); row(q['cf'], 'Cash flow after tax', '$m', 'm', lambda y, c, p, _: f'={c}{q["op"]}-{c}{q["tax"]}', pv=True, bold=True); row(q['nv'], 'Value at year end of later cash flows', '$m', 'm', nv(q['cf']))
        go(q['ug'], 2029, lambda c, y: f'({c}{RL["us"]}*{S("lz_p")}*(1-{S("lz_cog")}-{S("roy1")}-{S("roy2")}-{S("lz_sellv")})+{c}{RL["exus"]}*{S("lz_p")}-{fx(c, y)}-{dx(c, y)})')
        # ---- nex-z, two uses
        for k, name in PR:
            q = RP[k]; s = lambda x, k=k: S(f'{k}_{x}'); gn = lambda y, q=q: '1' if y < 2028 else f'$D${q["ug"]}'; m.sec(ws, q['h'], name+'. Lines show 100% of sales and cost; Regeneron takes its share further down', C0+NY-1)
            row(q['f'], 'Uptake curve and loss of exclusivity', 'x', '0.00', lambda y, c, p, _: f'=MIN(1,MAX(0,({c}{h}-{s("launch")}+0.5)/{s("ramp")}))*(1-{S("ero")})^MAX(0,{c}{h}-{s("launch")}-{s("ex")}+1)')
            row(q['pts'], 'US patients treated, after leaving out carriers of the risk gene', '#', 'n0', lambda y, c, p, _: f'=1000*{s("pop")}*(1-{S("nx_hla")})*{s("pen")}*{c}{q["f"]}'); row(q['px'], 'Net price', '$m', 'n2', lambda y, c, p, _: f'={S("nx_price")}/1000*{c}{RX}')
            row(q['us'], 'Worldwide sales if approved', '$m', 'm', lambda y, c, p, _: f'={c}{q["pts"]}*{c}{q["px"]}*(1+{S("nx_exus")})'); row(q['prob'], 'Chance of being on the market', '%', 'p', lambda y, c, p, _: f'=IF({c}{h}>={s("launch")},{s("p1")}*{s("p2")}*{s("p3")},0)*{gn(y)}')
            row(q['rev'], 'Sales x chance', '$m', 'm', lambda y, c, p, _: f'={c}{q["us"]}*{c}{q["prob"]}', pv=True, bold=True); row(q['cogs'], 'Less cost of goods', '$m', 'm', lambda y, c, p, _: f'={c}{q["rev"]}*{S("nx_cog")}', pv=True); row(q['roy'], 'Less royalties: Caribou and any second licence', '$m', 'm', lambda y, c, p, _: f'={c}{q["rev"]}*({S("roy1")}+{S("roy2")})', pv=True)
            er = lambda c: f'(1-{S("ero")})^MAX(0,{c}{h}-{s("launch")}-{s("ex")}+1)'
            row(q['comm'], 'Less selling cost (half of the fixed part in the year before launch)', '$m', 'm', lambda y, c, p, _: f'={S("sellv")}*{c}{q["rev"]}+{s("fix")}*{c}{RX}*IF({c}{h}>={s("launch")},{c}{q["prob"]}*{er(c)},IF({c}{h}={s("launch")}-1,0.5*{s("p1")}*{s("p2")}*{gn(y)},0))', pv=True)
            pf = lambda c, y: '1' if y <= 2027 else f'IF({c}{h}>={s("launch")},{s("p1")}*{s("p2")}*{s("p3")},IF({c}{h}={s("launch")}-1,{s("p1")}*{s("p2")},{s("p1")}))'
            row(q['dev'], 'Less trial cost x chance of still running', '$m', 'm', lambda y, c, p, _: f'={sc(k+"_dev", y)}*{pf(c, y)}*{gn(y)}' if y <= 2036 else f'={sc(k+"_dev", 2036)}*{pf(c, y)}*{er(c)}*{gn(y)}', pv=True)
            row(q['regn'], 'Less Regeneron share of profit (negative = it repays its share of cost)', '$m', 'm', lambda y, c, p, _: f'={S("nx_regn")}*({c}{q["rev"]}-{c}{q["cogs"]}-{c}{q["roy"]}-{c}{q["comm"]}-{c}{q["dev"]})', pv=True)
            row(q['op'], 'Operating cash flow before tax, NTLA share', '$m', 'm', lambda y, c, p, _: f'={c}{q["rev"]}-SUM({c}{q["cogs"]}:{c}{q["regn"]})', pv=True); row(q['tax'], 'Tax on profits', '$m', 'm', lambda y, c, p, _: f'={S("tax_rate")}*MAX(0,{c}{q["op"]})', pv=True); row(q['cf'], 'Cash flow after tax', '$m', 'm', lambda y, c, p, _: f'={c}{q["op"]}-{c}{q["tax"]}', pv=True, bold=True); row(q['nv'], 'Value at year end of later cash flows', '$m', 'm', nv(q['cf']))
            pfull = f'{s("p1")}*{s("p2")}*{s("p3")}'; dv = lambda c, y: f'{sc(k+"_dev", min(y, 2036))}*{pf(c, y)}'+('' if y <= 2036 else f'*{er(c)}')
            go(q['ug'], 2028, lambda c, y: f'(1-{S("nx_regn")})*(IF({c}{h}>={s("launch")},{pfull}*({c}{q["us"]}*(1-{S("nx_cog")}-{S("roy1")}-{S("roy2")}-{S("sellv")})-{s("fix")}*{c}{RX}*{er(c)}),IF({c}{h}={s("launch")}-1,-0.5*{s("p1")}*{s("p2")}*{s("fix")}*{c}{RX},0))-{dv(c, y)})', S('cm_force') if k == 'cm' else None)
        # ---- company level
        trv = lambda c: f'({c}{RL["rev"]}+{c}{RK["lic"]}+'+'+'.join(f'{c}{RP[k]["rev"]}+MAX(0,-{c}{RP[k]["regn"]})' for k, _ in PR)+')'
        q = RK; m.sec(ws, q['h'], 'Company level: costs that no drug carries', C0+NY-1); ops = [RL['op']]+[RP[k]['op'] for k, _ in PR]; tx = [RL['tax']]+[RP[k]['tax'] for k, _ in PR]; cfs = [RL['cf']]+[RP[k]['cf'] for k, _ in PR]
        tail = lambda r, k, g_: (lambda y, c, p, _: f'={sc(k, y)}' if y <= 2036 else f'={p}{r}*(1+{S(g_)})')
        row(q['lic'], 'Licence milestones and royalties (already risk-weighted)', '$m', 'm', tail(q['lic'], 'lic_d', 't_lic'), pv=True); row(q['urd'], 'Research, staff and buildings not tied to a drug', '$m', 'm', tail(q['urd'], 'urd_d', 't_rd'), pv=True); row(q['gna'], 'Overhead', '$m', 'm', tail(q['gna'], 'gna_d', 't_oh'), pv=True); row(q['sbc'], 'Stock compensation', '$m', 'm', tail(q['sbc'], 'sbc_pct', 't_oh'), pv=True)
        row(q['sbcr'], 'Add back: stock pay for units already in the share count', '$m', 'm', lambda y, c, p, _: f'={sc("sbc_rsu", y)}' if y <= 2036 else '=0', pv=True)
        row(q['mtax'], 'Minimum tax (states)', '$m', 'm', lambda y, c, p, _: f'={S("min_tax")}'+('/4' if y == Y0 else ''), pv=True)
        row(q['ebt'], 'Company operating result before tax', '$m', 'm', lambda y, c, p, _: '='+'+'.join(f'{c}{r}' for r in ops)+f'+{c}{q["lic"]}-{c}{q["urd"]}-{c}{q["gna"]}-{c}{q["sbc"]}', bold=True)
        row(q['pool'], 'Tax losses available at year end', '$m', 'm', lambda y, c, p, _: f'={S("nol0")}+MAX(0,-{c}{q["ebt"]})' if y == Y0 else f'={p}{q["pool"]}-{c}{q["used"]}+MAX(0,-{c}{q["ebt"]})')
        row(q['used'], 'Tax losses used', '$m', 'm', lambda y, c, p, _: '=0' if y == Y0 else f'=MIN({p}{q["pool"]},{S("nol_lim")}*('+'+'.join(f'MAX(0,{c}{r})' for r in ops)+'))'); row(q['cred'], 'Tax saved', '$m', 'm', lambda y, c, p, _: f'={S("tax_rate")}*{c}{q["used"]}', pv=True)
        row(q['capd'], 'Tax saved because company costs are deductible (tax never above the rate on the company result)', '$m', 'm', lambda y, c, p, _: '=MAX(0,'+'+'.join(f'{c}{r}' for r in tx)+f'-{c}{q["cred"]}-{S("tax_rate")}*MAX(0,{c}{q["ebt"]}))', pv=True)
        row(q['cap'], 'Capital spending', '$m', 'm', lambda y, c, p, _: f'={sc("capex_core", y)}' if y <= 2036 else f'={p}{q["cap"]}', pv=True); row(q['cost'], 'Cash costs that payables follow (2026 = one quarter)', '$m', 'm', lambda y, c, p, _: f'={c}{q["urd"]}+{c}{q["gna"]}+'+'+'.join(f'{c}{RL[x]}' for x in ('cogs', 'sv', 'sf', 'dev'))+'+'+'+'.join(f'{c}{RP[k][x]}' for k, _ in PR for x in ('cogs', 'comm', 'dev'))); apx = lambda c: f'{sc("ap_pct", 2036)}*{c}{q["cost"]}/${yc(2036)}{q["cost"]}'
        row(q['wc'], 'Increase in working capital (minus = paid back as sales run down; the rest at the end of 2050). Payables follow cash costs', '$m', 'm', lambda y, c, p, _: f'={sc("dnwc", y)}' if y <= 2036 else f'=({sc("ar_pct", 2036)}+{sc("inv_pct", 2036)})*({trv(c)}-{trv(p)})-({apx(c)}-{apx(p)})'+('' if y < YN else f'-({sc("ar_pct", 2036)}+{sc("inv_pct", 2036)})*{trv(c)}+{apx(c)}-{sc("oca_pct", 2036)}'), pv=True)
        pg = f'(1+{S("infl")})*(1-{S("ero")})'; perp = lambda x, g_: f'{x}*(1+{g_})/({w}-({g_}))'
        row(q['tail'], 'Cash flows after 2050, shrinking at the rates on Inputs (zero if negative: the company would stop)', '$m', 'm', lambda y, c, p, qn: '=0' if qn is not None else '=MAX(0,'+perp('('+'+'.join(f'{c}{r}' for r in cfs)+')', f'{pg}-1')+'+'+perp(f'{c}{q["lic"]}', S('t_lic'))+'-'+perp(f'{c}{q["urd"]}', S('t_rd'))+'-'+perp(f'({c}{q["gna"]}+{c}{q["sbc"]}+{c}{q["cap"]})', S('t_oh'))+')', pv=True)
        row(q['pre'], 'Total before closing the company', '$m', 'm', lambda y, c, p, _: '='+'+'.join(f'{c}{r}' for r in cfs)+f'+{c}{q["lic"]}-{c}{q["urd"]}-{c}{q["gna"]}-{c}{q["sbc"]}+{c}{q["sbcr"]}-{c}{q["mtax"]}+{c}{q["cred"]}+{c}{q["capd"]}-{c}{q["cap"]}-{c}{q["wc"]}+{c}{q["tail"]}')
        row(q['rem'], 'Value today of this and later years if the company closes at the best moment (from 2037)', '$m', 'm', lambda y, c, p, qn: None if y < 2037 else f'=MAX(0,({c}{q["pre"]}+{c}{q["wc"]})*{c}{RDF}'+(f'+{qn}{q["rem"]}' if qn else '')+')')
        row(q['shut'], 'Closed? 1 = yes', '#', 'i', lambda y, c, p, _: None if y < 2037 else f'=IF({c}{q["rem"]}<=0,1,0)' if y == 2037 else f'=IF(OR({p}{q["shut"]}=1,{c}{q["rem"]}<=0),1,0)')
        row(q['stop'], 'Loss-making last years left out (working capital is still collected)', '$m', 'm', lambda y, c, p, _: '=0' if y < 2037 else f'=-{c}{q["shut"]}*({c}{q["pre"]}+{c}{q["wc"]})', pv=True)
        row(q['tot'], 'Total cash flow after tax, before interest', '$m', 'm', lambda y, c, p, _: f'={c}{q["pre"]}+{c}{q["stop"]}', pv=True, bold=True)
        pl = lambda c: f'{S("plat")}*(1+{w})^({c}{h}-{Y0})'
        row(q['totnv'], 'Value at year end of later cash flows, incl. platform', '$m', 'm', lambda y, c, p, qn: '='+pl(c) if qn is None else f'=({qn}{q["totnv"]}-{pl(qn)}+{qn}{q["tot"]}*(1+{w})^0.5)/(1+{w})+{pl(c)}', bold=True)
        # ---- bridge
        fdv = {'lz': f'=C{RL["cf"]}', 'cm': f'=C{RP["cm"]["cf"]}', 'pn': f'=C{RP["pn"]["cf"]}', 'plat': f'={S("plat")}', 'lic': f'=C{q["lic"]}', 'urd': f'=-C{q["urd"]}', 'gna': f'=-C{q["gna"]}', 'sbc': f'=-C{q["sbc"]}+C{q["sbcr"]}', 'taxo': f'=C{q["cred"]}+C{q["capd"]}-C{q["mtax"]}', 'capwc': f'=-C{q["cap"]}-C{q["wc"]}', 'after': f'=C{q["tail"]}+C{q["stop"]}'}
        for k in SUMR: m.put(ws, SR[k], 1, SLAB[k]); m.put(ws, SR[k], 3, fdv[k], 'm')
        lq = L(m.col['aq', m.ppy-1]); m.put(ws, R_OPS, 1, 'Value of the business', bold=True); m.put(ws, R_OPS, 3, f'=SUM(C6:C{R_OPS-1})', 'm', bold=True); m.put(ws, R_CASH, 1, 'Cash and securities, 30 September 2026'); m.put(ws, R_CASH, 3, f"={n}!{lq}{m.pos['cash']}", 'm')
        m.put(ws, R_DEBT, 1, 'Less: OrbiMed loan at face value with its exit fee, plus small stakes'); m.put(ws, R_DEBT, 3, f"=-{n}!{lq}{m.pos['debt']}+{S('other_claims')}", 'm'); m.put(ws, R_EQ, 1, 'Equity value (negative = nothing left for shareholders)', bold=True); m.put(ws, R_EQ, 3, f'=SUM(C{R_OPS}:C{R_DEBT})', 'm', bold=True)
        m.put(ws, R_PS, 1, 'VALUE PER SHARE', bold=True); m.put(ws, R_PS, 3, f'=MAX(0.01,{vps(f"C{R_EQ}", m)})', 'px', bold=True); m.put(ws, R_PS, 5, 'Stock units counted in full, options by the treasury method at this value. Not below zero', italic=True); m.put(ws, R_PSX, 1, 'Shares used (m)'); m.put(ws, R_PSX, 3, f'=IF(C{R_EQ}>0,C{R_EQ}/C{R_PS},{nsh(m)})', 'm')
        for r in range(6, R_EQ+1): m.put(ws, r, 4, f'=C{r}/$C${R_PSX}', 'px')
        for c_, w_ in zip('ABCD', (74, 7, 12, 11)): ws.column_dimensions[c_].width = w_
        ws.freeze_panes = 'D6'
        for j in range(C0, C0+NY): ws.column_dimensions[L(j)].width = 9.5
        tr = lambda y: f"{t}!{yc(y)}"
        m.checks += [(f'{n}: rNPV operating result ties to the income statement (EBITDA after stock comp) FY27-FY36', '='+'+'.join(f"ABS({tr(y)}{RK['ebt']}-{sc('ebitda', y)})" for y in range(2027, 2037))+'<0.05'), (f'{n}: sum of parts ties to discounted total cash flow plus platform', f"=ABS({t}!C{R_OPS}-{t}!C{RK['tot']}-{S('plat')})<0.05"),
            (f'{n}: rNPV value is the scenario value', f"=ABS({t}!C{R_PS}-{m.val(n, 'val')})<0.01"), (f'{n}: lonvo-z patients treated never exceed today\'s pool plus new patients', f"={t}!{last}{RL['cum']}<={S('lz_us')}*{S('lz_elig')}*(1+{S('lz_new')}*24)"), (f'{n}: shares used in rNPV tie to the Shares tab', f"=ABS({t}!C{R_PSX}-{nsh(m)})<0.01+IF({t}!C{R_PS}>{str(m.named['opt_k']).split(':')[0]},99,0)"),
            (f'{n}: scenario revenue ties to rNPV revenue FY27-FY36', '='+'+'.join(f"ABS({sc('rev', y)}-{tr(y)}{RL['rev']}-{tr(y)}{RK['lic']}-"+'-'.join(f"{tr(y)}{RP[k]['rev']}-MAX(0,-{tr(y)}{RP[k]['regn']})" for k, _ in PR)+')' for y in range(2027, 2037))+'<0.05')]
    return f

ROWMAP = {'lz_pts': RL['pts'], 'lz_cum': RL['cum'], 'lz_pen': RL['pen'], 'lz_us_s': RL['us'], 'lz_r': RL['rev'], 'lz_c': RL['cogs'], 'lz_y1': RL['roy'], 'lz_y2': RL['lic2'], 'lz_sv': RL['sv'], 'lz_sf': RL['sf'], 'lz_dv': RL['dev'], 'lz_opm': RL['op'], 'tot_nv': RK['totnv'], 'rn_tot': RK['tot'],
          **{f'{k}_{b}': RP[k][a] for k, _ in PR for a, b in (('pts', 'n'), ('us', 'u'), ('rev', 'r'), ('cogs', 'c'), ('roy', 'y'), ('comm', 's'), ('dev', 'd'), ('regn', 'g'))}}
def hook(m, ws):
    """Runs after the scenario sheets are laid out: links them to the rNPV sheets, then writes the summary tab."""
    pos, col = m.pos, m.col; fy = lambda y: L(col['fy', y]); fq = lambda i: L(col['fq', i]); lastA = L(col['aq', m.ppy-1])
    for n in CASES:
        t = f'rNPV_{n}'; s = m.sheets[n]
        for k, r in ROWMAP.items():
            for y in range(m.Y): m.put(s, pos[k], col['fy', y], f'={t}!{yc(Y0+y)}{r}', 'p' if k == 'lz_pen' else 'n0' if k in ('lz_pts', 'lz_cum', 'cm_n', 'pn_n') else 'm')
        for k, r in {**{f'v_{k}': SR[k] for k in SUMR}, 'v_ops': R_OPS, 'v_debt': R_DEBT, 'v_eq': R_EQ}.items():
            for y in range(m.Y): s.cell(pos[k], col['fy', y]).value = None
            m.put(s, pos[k], col['fy', 0], f'={t}!C{r}', 'm')
        for y in range(1, m.Y): m.put(s, pos['ap_pct'], col['fy', y], f"=${fy(0)}{pos['ap_pct']}*{t}!{yc(Y0+y)}{RK['cost']}/({t}!{yc(Y0)}{RK['cost']}*4)", 'm')
        def fix_sh(c, d):                           # units already in the share count are not issued a second time (as BEAM and CRSP)
            v = s.cell(pos['sh'], c).value; a = f"{L(c)}{pos['sbc']}*"; assert isinstance(v, str) and v.count(a) == 1, v; s.cell(pos['sh'], c).value = v.replace(a, f"({L(c)}{pos['sbc']}-{d})*")
        for i in range(m.nq): fix_sh(col['fq', i], f"{fy(m.qfy[i])}{pos['sbc_rsu']}/{fq(i)}7")
        for y in range(3, m.Y): fix_sh(col['fy', y], f"{fy(y)}{pos['sbc_rsu']}")
        # balances that do not follow revenue: glide to a yearly dollar target instead of a ratio
        for k, lab in (('oca', 'Other current assets'), ('ap', 'Payables and accrued'), ('cl', 'Contract liabilities'), ('ocl', 'Other current liabilities')):
            m.put(s, pos[k+'_p'], 1, lab+' as multiple of revenue (shown only, not a driver)'); m.put(s, pos[k], 1, lab+' (moves to the yearly dollar target on Inputs)')
            for i in range(m.nq):
                c = fq(i); p = fq(i-1) if i else lastA; m.put(s, pos[k], col['fq', i], f"={p}{pos[k]}+({fy(m.qfy[i])}${pos[k+'_pct']}-{p}{pos[k]})/{c}8", 'm'); m.put(s, pos[k+'_p'], col['fq', i], f"={c}{pos[k]}/{c}{pos['ttm']}", 'x')
            m.put(s, pos[k+'_p'], col['aq', m.ppy-1], f"={lastA}{pos[k]}/{lastA}{pos['ttm']}", 'x')
            for y in range(3, m.Y): m.put(s, pos[k], col['fy', y], f"={fy(y)}{pos[k+'_pct']}", 'm'); m.put(s, pos[k+'_p'], col['fy', y], f"={fy(y)}{pos[k]}/{fy(y)}{pos['rev']}", 'x')
            for y in range(3): s.cell(pos[k+'_p'], col['fy', y]).number_format = F['x']
        for i in range(m.nq): m.put(s, pos['sbc'], col['fq', i], f"={fy(m.qfy[i])}${pos['sbc_pct']}/{fq(i)}7", 'm')
        for y in range(3, m.Y): m.put(s, pos['sbc'], col['fy', y], f"={fy(y)}{pos['sbc_pct']}", 'm')
        A = m.A[n]                                                          # exit values: the same rNPV rolled forward, not a multiple
        for q_, y in (('e5', 5), ('e10', 10)):
            r = int(A[q_].split('$')[-1]); m.put(s, r, 1, f'Value of the business at end {m.fyl[y]}: rNPV of all later cash flows'); m.put(s, r, 4, f'={fy(y)}{pos["tot_nv"]}', 'm'); m.put(s, r, 5, 'Replaces the exit multiple: a multiple of revenue or EBITDA means nothing for a company at this stage', italic=True)
        s.row_dimensions.group(9, 8+len(m.c['scalars']), outline_level=1, hidden=True); s.sheet_properties.outlinePr.summaryBelow = False
        m.put(s, 2, 1, m.c['case_story'][n]+'  [Rows 9 to %d hold the constants and are folded: click + at the left edge to open.]' % (8+len(m.c['scalars'])))
    summary_tab(m, ws)

def summary_tab(m, ws):
    m.title('rNPV', 'Main valuation: sum of risk-adjusted parts', 'Each cell links to the three rNPV case tabs. The three cases are different states of the world; the chance of success inside each case is the chance given that state.')
    r = 4; m.sec(ws, r, 'A. Value per share by part', 9); r += 1; m.head(ws, r, ['Part', *CASES, 'Weighted', '', 'Bear US$ m', 'Base US$ m', 'Bull US$ m']); Wt = [f"{n}!$D${m.sr['prob']}" for n in CASES]; a0 = r+1
    wavg = lambda r: '='+'+'.join(f'{w}*{c}{r}' for w, c in zip(Wt, 'BCD')); m.X = {}
    for k, rr in [(SLAB[k], SR[k]) for k in SUMR]+[('Value of the business', R_OPS), ('Cash and securities', R_CASH), ('Loan, exit fee and small stakes', R_DEBT), ('Equity before the floor at zero', R_EQ)]:
        r += 1; b = rr in (R_OPS, R_EQ); m.put(ws, r, 1, k, bold=b)
        for j, n in enumerate(CASES): m.put(ws, r, 2+j, f'=rNPV_{n}!D{rr}', 'px', bold=b); m.put(ws, r, 7+j, f'=rNPV_{n}!C{rr}', 'm0', bold=b)
        m.put(ws, r, 5, wavg(r), 'px', bold=b)
    r += 1; rv = r; m.put(ws, r, 1, 'VALUE PER SHARE (not below zero)', bold=True)
    for j, n in enumerate(CASES): m.put(ws, r, 2+j, f'=rNPV_{n}!C{R_PS}', 'px', bold=True)
    m.put(ws, r, 5, wavg(r), 'px', bold=True); m.X['w'] = f'rNPV!$E${r}'
    ru = rv
    if FLIP: m.checks.append(('Second calculation in plain Python equals the workbook in every case', '=AND('+','.join(f"ABS({c}{rv}-{FLIP['val']['0.11'][j]})<0.02".replace(f'({c}', f'(rNPV!{c}') for j, c in enumerate('BCD'))+')'))
    # B chance of approval
    m.orow, m.srow = {}, {}
    r += 2; m.sec(ws, r, 'B. Chance of approval: my cases against industry base rates', 9); r += 1; m.head(ws, r, ['Drug', *CASES, 'Weighted', 'Base rate at this stage', '', 'Stage today', 'Base-rate group (BIO 2011-2020)'])
    for k, nm, br, st, gr in (('lz', 'Lonvo-z', .936, 'Under FDA review', 'Rare disease, filing to approval. All drugs 90.6%'), ('cm', 'Nex-z, heart', .456, 'Phase 3', 'Cardiovascular, from Phase 3. Gene therapy 50.0% on a small sample'), ('pn', 'Nex-z, nerves', .566, 'Phase 3, fully enrolled', 'Rare disease, from Phase 3')):
        r += 1; m.put(ws, r, 1, nm)
        for j, n in enumerate(CASES): m.put(ws, r, 2+j, f"={n}!$D${m.sr['lz_p']}" if k == 'lz' else '='+'*'.join(f"{n}!$D${m.sr[f'{k}_{x}']}" for x in ('p1', 'p2', 'p3')), 'p')
        m.put(ws, r, 5, wavg(r), 'p', bold=True); m.put(ws, r, 6, br, 'p', '0000FF'); m.put(ws, r, 8, st); m.put(ws, r, 9, gr); m.orow[k] = r; m.X['w_'+k] = f'rNPV!$E${r}'; m.X['b_'+k] = f'rNPV!$C${r}'
    for k, nm in (('lz', 'Lonvo-z'), ('cm', 'Nex-z, heart'), ('pn', 'Nex-z, nerves')):
        r += 1; m.put(ws, r, 1, nm+': chance it stays on sale (zero where a case stops the drug; typed in from independent_check.py)', bold=True)
        for j, n in enumerate(CASES): m.put(ws, r, 2+j, FLIP['stay'][j][('lz', 'cm', 'pn').index(k)] if FLIP else 0, 'p', '0000FF', bold=True)
        m.put(ws, r, 5, wavg(r), 'p', bold=True); m.srow[k] = r; m.X['s_'+k] = f'rNPV!$E${r}'
    r += 1; m.put(ws, r, 1, 'Source: '+BIO+'. The same table CRSP uses.', italic=True)
    # C peaks
    r += 2; m.sec(ws, r, 'C. Peak sales if approved, in 2026 dollars, and patients', 9); r += 1; m.head(ws, r, ['Item', *CASES, 'Weighted'])
    mx = lambda n, q: f"rNPV_{n}!{yc(Y0)}{q}:{yc(YN)}{q}"
    for k, nm, fn, ft in (('pk_lz', 'Lonvo-z: peak US sales, US$ m', lambda n: f"=SUMPRODUCT(MAX({mx(n, RL['us'])}/{mx(n, RX)}))", 'm0'), ('pt_lz', 'Lonvo-z: most US patients in one year', lambda n: f"=MAX({mx(n, RL['pts'])})", 'n0'), ('pk_cm', 'Nex-z heart: peak worldwide sales, 100% basis', lambda n: f"=SUMPRODUCT(MAX({mx(n, RP['cm']['us'])}/{mx(n, RX)}))", 'm0'), ('pt_cm', 'Nex-z heart: most US patients in one year', lambda n: f"=MAX({mx(n, RP['cm']['pts'])})", 'n0'), ('pk_pn', 'Nex-z nerves: peak worldwide sales, 100% basis', lambda n: f"=SUMPRODUCT(MAX({mx(n, RP['pn']['us'])}/{mx(n, RX)}))", 'm0')):
        r += 1; m.put(ws, r, 1, nm); [m.put(ws, r, 2+j, fn(n), ft) for j, n in enumerate(CASES)]; m.put(ws, r, 5, wavg(r), ft); m.X[k] = f'rNPV!$C${r}'; m.X[k+'_bull'] = f'rNPV!$D${r}'; m.X[k+'_bear'] = f'rNPV!$B${r}'
    for lab, d in (('Nex-z heart: that is, share of the middle of the range of new US cases (6,500 a year; IQVIA gives 5,000 to 8,000)', 6500), ('Nex-z heart: share of the top of the range (8,000)', 8000)):
        r += 1; m.put(ws, r, 1, lab); [m.put(ws, r, 2+j, f"={c}{int(m.X['pt_cm'].split('$')[-1])}/{d}", 'p') for j, c in enumerate('BCD')]
        if d == 8000: m.X['newtop'] = f'rNPV!$D${r}'
        else: m.X['newmid'] = f'rNPV!$C${r}'
    # D discount rates
    r += 2; m.sec(ws, r, 'D. Value per share at other discount rates (platform allowance and cash held constant)', 9); r += 1; m.head(ws, r, ['Discount rate', *CASES, 'Weighted']); m.dr = {}
    for d in (.08, .09, .10, .11, .12, .13, .14):
        r += 1; m.put(ws, r, 1, d, 'p', '0000FF')
        for j, n in enumerate(CASES):
            t = f'rNPV_{n}!'; x = lambda q: f'{t}${yc(Y0)}${q}:${yc(YN)}${q}'; E = f"SUMPRODUCT({x(RK['tot'])},(1+$A{r})^(-{x(RT)}))+{t}$C${SR['plat']}+{t}$C${R_CASH}+{t}$C${R_DEBT}"; m.put(ws, r, 2+j, f"=MAX(0.01,{vps(E, m)})", 'px')
        m.put(ws, r, 5, wavg(r), 'px'); m.dr[d] = r
        if d == .11: m.checks.append(('rNPV discount-rate table ties to the base case at 11%', f"=OR(ABS(rNPV!C{r}-rNPV!C{ru})<0.02,ABS(Base!$D${m.sr['wacc']}-0.11)>0.00001)"))
    # E simple sums
    r += 2; m.sec(ws, r, 'E. Cross-checks: simple sums', 9); r += 1; m.head(ws, r, ['Per share, US$', *CASES, 'Weighted'])
    def sumrow(lab, fn, key):
        nonlocal r
        r += 1; m.put(ws, r, 1, lab); [m.put(ws, r, 2+j, f'=MAX(0.01,{vps(fn(n), m)})', 'px') for j, n in enumerate(CASES)]; m.put(ws, r, 5, wavg(r), 'px'); m.X[key] = f'rNPV!$C${r}'; m.X[key+'w'] = f'rNPV!$E${r}'
    net = lambda n: f'rNPV_{n}!$C${R_CASH}+rNPV_{n}!$C${R_DEBT}'; cost = lambda n: f'SUM(rNPV_{n}!$C${SR["urd"]}:$C${SR["sbc"]})'
    sumrow('Cash less loan, nothing else', net, 'g1'); sumrow('Plus the drugs, with every company-level cost gone (not achievable)', lambda n: f'{net(n)}+rNPV_{n}!$C${R_OPS}-{cost(n)}', 'g2'); sumrow('A buyer removes half of research, overhead and stock comp', lambda n: f'{net(n)}+rNPV_{n}!$C${R_OPS}-0.5*{cost(n)}', 'g4')
    sumrow('A buyer who already sells HAE drugs removes three quarters of those costs and half of the lonvo-z sales team', lambda n: f'{net(n)}+rNPV_{n}!$C${R_OPS}-0.75*{cost(n)}+0.5*rNPV_{n}!$C${RL["sf"]}*(1-{n}!$D${m.sr["tax_rate"]})', 'g5'); sumrow('Lonvo-z alone, after tax, plus net cash, no other cost', lambda n: f'{net(n)}+rNPV_{n}!$C${SR["lz"]}', 'g6')
    y2 = L(m.col['fy', 2]); ra = '+'.join(f"Bear!{L(m.col['fy', y])}{m.pos[k]}" for y in range(3) for k in ('raise_s', 'raise_x'))
    r += 1; m.put(ws, r, 1, 'Bear, wound up at the end of FY28: cash without new shares, less loan, less leases (156.4) and 40 of closing costs, today\'s money'); m.put(ws, r, 2, f"=MAX(0,Bear!{y2}{m.pos['cash']}-({ra})-Bear!{y2}{m.pos['debt']}-156.4-40)/rNPV_Bear!$C${R_PSX}/(1+Bear!$D${m.sr['wacc']})^2", 'px'); m.X['wind'] = f'rNPV!$B${r}'
    cy = lambda q: f"rNPV_Bear!{yc(2029)}{q}:{yc(YN)}{q}"; tb = f"(1-Bear!$D${m.sr['tax_rate']})"
    r += 1; m.put(ws, r, 1, 'Same, and lonvo-z is sold at that date to a company with its own HAE sales team (half the team cost goes through 2036)'); m.put(ws, r, 2, f"=MAX(0,Bear!{y2}{m.pos['cash']}-({ra})-Bear!{y2}{m.pos['debt']}-156.4-40+(SUMPRODUCT({cy(RL['ug'])},{cy(RDF)})+0.5*{tb}*Bear!$D${m.sr['lz_p']}*SUMPRODUCT(Bear!{L(m.col['fy', 3])}{m.pos['lz_fix']}:{L(m.col['fy', 10])}{m.pos['lz_fix']},rNPV_Bear!{yc(2029)}{RDF}:{yc(2036)}{RDF}))/rNPV_Bear!{yc(2028)}{RDF})/rNPV_Bear!$C${R_PSX}/(1+Bear!$D${m.sr['wacc']})^2", 'px'); m.X['wsale'] = f'rNPV!$B${r}'
    # F reruns
    r += 2; m.sec(ws, r, 'F. Whole-model reruns: one change at a time (typed in from independent_check.py; sensitivity.py repeats some of them with the workbook itself)', 9); r += 1; m.head(ws, r, ['Value per share, US$', *CASES, 'Weighted', 'Change in weighted', 'Weighted, case odds moved to fit the result', 'Strict test, weighted']); rb = r+1; m.rr = {}
    for k, lab, v, sv in RERUN:
        r += 1; m.rr[k] = r; m.put(ws, r, 1, lab); m.put(ws, r, 8, sv, 'px', '0000FF'); m.X['ts_'+k] = f'rNPV!$H${r}'; [m.put(ws, r, 2+j, v[j], 'px', '0000FF') for j in range(3)]; m.put(ws, r, 5, wavg(r), 'px', bold=True); m.put(ws, r, 6, f'=E{r}-E{rb}', 'px')
        if k in ('ok', 'crl', 'nx1', 'nx0'):
            o = m.orow['lz'] if k in ('ok', 'crl') else m.srow['cm']; po = [f'{w}*'+(f'{c}{o}' if k in ('ok', 'nx1') else f'(1-{c}{o})') for w, c in zip(Wt, 'BCD')]
            m.put(ws, r, 7, '=('+'+'.join(f'{x}*{c}{r}' for x, c in zip(po, 'BCD'))+')/('+'+'.join(po)+')', 'px', bold=True); m.X['r_'+k] = f'rNPV!$G${r}'
    if RERUN and not TEST: m.checks.append(('Reruns are current: their unchanged run equals the model', f'=ABS(rNPV!E{rb}-rNPV!E{ru})<0.02'))
    if FLIP:
        def typed(lab, key, vals, ft='px', note=None, bold=False):
            nonlocal r; r += 1; m.put(ws, r, 1, lab, bold=bold)
            for j, v in enumerate(vals):
                if v is not None: m.put(ws, r, 2+j, v, ft, None if isinstance(v, str) and v.startswith('=') else '0000FF', bold=bold)
            if key: m.X.update({f'{key}{j}': f'rNPV!${"BCDE"[j]}${r}' for j, v in enumerate(vals) if v is not None and not (isinstance(v, str) and v[0] != '=')})
            if note: m.put(ws, r, 6, note, italic=True)
        r += 2; m.sec(ws, r, 'G. What would change the signal at today\'s price (typed in from independent_check.py; one change at a time, in all three cases)', 9); r += 1; m.head(ws, r, ['Input', 'WATCH from, AVOID below (price within 25% of the top of the range)', 'START BUYING from (price inside the range)', 'Today'])
        for k, lab, now, ft in (('bull', 'Odds of the bull case (taken from bear and base in proportion)', f"=Bull!$D${m.sr['prob']}", 'p1'), ('lzpx', 'Lonvo-z net price, times my figures', 1, 'x2'), ('lzup', 'Lonvo-z patients from 2028, times my figures', 1, 'x2'), ('nxod', 'Nex-z odds of winning the heart trial, times my figures', 1, 'x2'), ('nxpx', 'Nex-z net price, times my figures', 1, 'x2'), ('link', 'How far price and trial odds move with uptake (100% = headline, all at once; 0% = strict test)', 1, 'p1')):
            typed(lab, f'f_{k}', [x if x is not None else 'cannot' for x in FLIP['flip'][k]]+[now], ft)
        e = FLIP['event']; typed('Share price: START BUYING at or below, WATCH at or below', 'zpx', [FLIP['rng']['start'][2], 1.25*FLIP['rng']['start'][2]])
        typed('Top of the start range after FDA approval: price not known, low price, middle price, high price', 'ev', [e['ok'], e['lo'], e['mid'], e['hi']]); typed('The same in the strict test', 'sev', [e['sok'], e['slo'], e['smid'], e['shi']])
        typed('Once approved, the lonvo-z net price (US$ m, known for certain) that makes it WATCH, and START BUYING', 'need', FLIP['need'], 'n2'); typed('The same in the strict test', 'sneed', FLIP['sneed'], 'n2')
        m.checks.append(('Flip points are current: second calculation equals the model', f"=ABS(rNPV!$E${ru}-{FLIP['w']})<0.02"))
        r += 2; m.sec(ws, r, 'H. A second patent licence: is 3% of sales a fair guess?', 9); r += 1; m.head(ws, r, ['US$ m, value today', *CASES])
        r += 1; m.put(ws, r, 1, 'My charge: 3% of chance-weighted sales of both drugs'); [m.put(ws, r, 2+j, f"=rNPV_{n}!C{RL['lic2']}+{n}!$D${m.sr['roy2']}*(rNPV_{n}!C{RP['cm']['rev']}+rNPV_{n}!C{RP['pn']['rev']})", 'm') for j, n in enumerate(CASES)]; m.X['broad'] = f'rNPV!$C${r}'
        r += 1; m.put(ws, r, 1, 'Yardstick: the Vertex terms with Editas at even odds: 50 upfront, half of the 50 contingent, 25 a year (middle of 10 to 40) for 2027 to 2034'); [m.put(ws, r, 2+j, f"=0.5*(50+25+25*(1-1/(1+{n}!$D${m.sr['wacc']})^8)/{n}!$D${m.sr['wacc']})", 'm') for j, n in enumerate(CASES)]; m.X['edit'] = f'rNPV!$C${r}'
        r += 1; m.put(ws, r, 1, 'Casgevy treats two larger diseases and Editas had one owner of rights to deal with, so neither figure is a quote for Intellia. Source: Editas 8-K, December 2023.', italic=True)
        r += 2; m.sec(ws, r, 'I. THE STRICT TEST: the lonvo-z price, the heart-trial odds and the nex-z price drawn apart from uptake (typed in from independent_check.py)', 9); r += 1; m.head(ws, r, ['Value per share, US$', *CASES, 'Weighted', 'Start buying from', 'to', 'Buy more from', 'to']); V_ = FLIP['val']['0.11']; F_ = FLIP['sval']['0.11']
        for k, lab, v, z in (('lf', 'Headline: all three follow the case, low in bear, middle in base, high in bull', V_, FLIP['rng']), ('lh', 'Half way', [(a+b)/2 for a, b in zip(V_, F_)], FLIP['hrng']), ('ln', 'Strict test: 27 mixes of low, middle and high in each case (odds 35/45/20 each), each floored at zero', F_, FLIP['srng'])):
            typed(lab, k, [*v, wavg(r+1)])
            for j, x in enumerate((z['start'][0], z['start'][2], z['more'][0], z['more'][2])): m.put(ws, r, 6+j, x, 'px', '0000FF'); m.X[f'{k}r{j}'] = f'rNPV!${"FGHI"[j]}${r}'
        typed('Year-5 share price in the strict test', 'sp', [*FLIP['sp5'], wavg(r+1)])
        r += 1; m.put(ws, r, 1, 'The strict test uses its own odds of the big idea (same rule) and its own share price path for stock sales. Every company on the list falls in this test. Headlines are kept as whole cases so that companies can be compared.', italic=True)
        r += 2; m.sec(ws, r, 'J. The spread of real outcomes: each case times approval yes or no, times each trial won or lost (typed in from independent_check.py)', 9); r += 1; m.head(ws, r, ['', 'Headline, all cases', *CASES, '', 'Strict, all cases', 'Strict, base', 'Strict, bull']); D_, G_ = FLIP['dist'], FLIP['sdist']
        for k, lab, ft in (('lt1', 'Chance the shares are worth less than $1', 'p'), ('gtp', "Chance they are worth more than today's price", 'p'), ('gt2', "Chance they are worth more than twice today's price", 'p'), ('med', 'Middle outcome (half are worse)', 'px'), ('nwin', 'Chance nex-z wins its heart trial and is approved', 'p')):
            typed(lab, k, [D_[k]]+(D_['case_'+k] if 'case_'+k in D_ else []), ft)
            for j, x in enumerate([G_[k]]+(G_['case_'+k][1:] if 'case_'+k in G_ else [])): m.put(ws, r, 7+j, x, ft, '0000FF'); m.X[f's{k}{j}'] = f'rNPV!${"GHI"[j]}${r}'
        typed('Average value if nex-z wins, by case', 'win', [None]+D_['win'], 'px')
        r += 2; m.sec(ws, r, 'K. Three things left out of the value, measured together (typed in from independent_check.py)', 9); r += 1; m.head(ws, r, ['Weighted value per share, US$', 'Value']); lf = FLIP['left']
        for k, lab, v in (('u0', 'As used', FLIP['w']), ('u1', 'With the floor at zero applied to every real outcome', lf['floor']), ('u2', 'With 368.5 of new shares sold at today\'s price (5% cost)', lf['raise_']), ('u3', 'With a chance that a buyer takes the company and drops half of its company-level cost: 10% in bear, 15% in base, none in bull (judgment)', lf['sale']), ('u4', 'All three together', lf['all']), ('u5', 'For scale: a buyer with half the cost, for certain', lf['half'])): typed(lab, k, [v])
    ws.column_dimensions['A'].width = 92
    for c, w in zip('BCDEFGHI', (13, 13, 13, 13, 16, 13, 20, 46)): ws.column_dimensions[c].width = w
    ws.freeze_panes = 'B4'

# ---------------------------------------------------------------- supporting tabs
def odds_tab(m, ws):
    """How likely is the heart trial to win? Built from the two finished trials of the same idea."""
    m.title('NexzOdds', 'How likely is the nex-z heart trial to win?', 'Built from the two finished heart trials of drugs that lower the same protein, split by whether patients were already on a stabiliser. Rate ratio below 1 = fewer heart deaths and events.')
    r = 4; m.head(ws, r, ['Trial and group', 'Rate ratio', 'CI low', 'CI high', 'Log ratio', 'Standard error', 'Weight', 'Source']); R = {}
    for k, lab, v, lo, hi, src in (('e1', 'Eplontersen, on a stabiliser', 1.14, .85, 1.53, EPLO), ('h1', 'Vutrisiran, on tafamidis', .79, .51, 1.21, HELB), ('e0', 'Eplontersen, not on a stabiliser', .71, .54, .93, EPLO), ('h0', 'Vutrisiran, not on tafamidis', .67, .49, .93, HELB), ('ea', 'Eplontersen, everyone (missed its goal)', .89, .73, 1.09, EPLO), ('ha', 'Vutrisiran, everyone (met its goal, approved)', .72, .56, .93, 'https://pubmed.ncbi.nlm.nih.gov/40380962/')):
        r += 1; R[k] = r; m.put(ws, r, 1, lab); [m.put(ws, r, 2+i, x, 'n2', '0000FF') for i, x in enumerate((v, lo, hi))]; m.put(ws, r, 5, f'=LN(B{r})', 'n3'); m.put(ws, r, 6, f'=(LN(D{r})-LN(C{r}))/3.92', 'n3'); m.put(ws, r, 7, f'=1/F{r}^2', 'm'); m.put(ws, r, 8, src)
    r += 1; m.sec(ws, r+1, 'Two ways to read them', 8); r += 2; m.head(ws, r, ['Step', 'By group', 'Whole trials', 'Middle', 'Note']); X = {}
    def ln(k, lab, a, b, ft, note='', d=None, inp=False):
        nonlocal r; r += 1; X[k] = r; m.put(ws, r, 1, lab); m.put(ws, r, 2, a, ft, '0000FF' if inp else None); m.put(ws, r, 3, b, ft, '0000FF' if inp else None); m.put(ws, r, 5, note, italic=True)
        if d: m.put(ws, r, 4, d, ft, bold=True)
    pl = lambda a, b: f'(E{R[a]}*G{R[a]}+E{R[b]}*G{R[b]})/(G{R[a]}+G{R[b]})'; se = lambda a, b: f'SQRT(1/(G{R[a]}+G{R[b]}))'
    ln('st', 'Share of nex-z patients on a stabiliser', .8, .8, 'p', '"Running around 80%, which is what we projected", chief executive, second-quarter 2026 call. The second column ignores it, which is generous', inp=True); ln('on', 'Pooled rate ratio, on a stabiliser', f'=EXP({pl("e1","h1")})', f'=EXP({pl("ea","ha")})', 'n2', 'About 1.0: no sign that lowering the protein helps patients who already take a stabiliser'); ln('off', 'Pooled rate ratio, not on a stabiliser', f'=EXP({pl("e0","h0")})', f'=EXP({pl("ea","ha")})', 'n2')
    ln('k', 'Extra effect from a deeper cut', 1.15, 1.15, 'n2', 'Nex-z cuts the protein by about 90%, against about 78% for the two drugs in these trials (77% for eplontersen): 90/78. Whether deeper helps is unproven', inp=True); ln('mu', 'Expected log rate ratio in the nex-z trial', f'=B{X["k"]}*(B{X["st"]}*LN(B{X["on"]})+(1-B{X["st"]})*LN(B{X["off"]}))', f'=C{X["k"]}*LN(C{X["on"]})', 'n3'); ln('rr', '   as a rate ratio', f'=EXP(B{X["mu"]})', f'=EXP(C{X["mu"]})', 'n2')
    ln('s1', 'Uncertainty in that effect', f'=SQRT((B{X["st"]}*{se("e1","h1")})^2+((1-B{X["st"]})*{se("e0","h0")})^2)', f'={se("ea","ha")}', 'n3'); ln('s2', 'Noise in a trial of 1,200 patients, two on drug for each on placebo', f'=F{R["ea"]}*SQRT(1432/1200*0.25/(2/9))', f'=B{r+1}', 'n3', 'Scaled from the eplontersen trial (1,432 patients, 140 weeks), so it assumes about the same follow-up')
    f = lambda c: f'=NORMSDIST((-{c}{X["mu"]}-1.96*{c}{X["s2"]})/SQRT({c}{X["s1"]}^2+{c}{X["s2"]}^2))'; ln('p', 'Chance the trial meets its goal', f('B'), f('C'), 'p', 'Both readings are open questions about biology. Bear uses the first column, base the middle, bull the second', d=f'=AVERAGE(B{r+1}:C{r+1})')
    m.X.update(o_lo=f'NexzOdds!$B${X["p"]}', o_hi=f'NexzOdds!$C${X["p"]}', o_on=f'NexzOdds!$B${X["on"]}', o_off=f'NexzOdds!$B${X["off"]}', o_rr=f'NexzOdds!$B${X["rr"]}')
    if not any(k.startswith('cm_p2') for k in TEST): m.checks.append(('Nex-z heart odds on Inputs match this calculation (within 1 point)', '=AND('+','.join(f"ABS({n}!$D${m.sr['cm_p2']}-NexzOdds!{c}{X['p']})<0.01" for n, c in zip(CASES, 'BDC'))+')'))
    for t in ('This is a small calculation on two trials, not proof. The subgroup results are noisy, and "on a stabiliser" may mark sicker or later patients.', 'It leaves out the lower death rate in the eplontersen trial (hazard ratio 0.77, CI 0.60 to 0.99) and the matched comparison in nex-z Phase 1 (3.9 against 12.7 deaths per 100 patient-years), which was made after the fact.', 'Management says it may adjust the trial, for example by capping some patient groups. That could raise the odds.'): r += 1; m.put(ws, r+1, 1, t)
    ws.column_dimensions['A'].width = 68
    for c in 'BCDEFG': ws.column_dimensions[c].width = 13
    ws.column_dimensions['H'].width = 80

def launch_tab(m, ws):
    m.title('Launch', 'Lonvo-z uptake against Hemgenix', 'Hemgenix is the closest warning: a one-time liver treatment for a rare disease whose patients already have drugs that work.'); r = 4
    m.head(ws, r, ['', *CASES, 'Hemgenix', 'Note']); tr = lambda n, y, q: f"rNPV_{n}!{yc(y)}{q}"; q = RL
    r += 1; m.put(ws, r, 1, 'Eligible US patients at launch'); [m.put(ws, r, 2+j, f"={n}!$D${m.sr['lz_us']}*{n}!$D${m.sr['lz_elig']}", 'n0') for j, n in enumerate(CASES)]; m.put(ws, r, 5, 860, 'n0', '0000FF'); m.put(ws, r, 6, 'ICER, November 2022. '+ICER); e = r
    r += 1; m.put(ws, r, 1, 'Patients treated by end of 2030 (3.8 years after approval)'); [m.put(ws, r, 2+j, '='+tr(n, 2030, q['cum']), 'n0') for j, n in enumerate(CASES)]; m.put(ws, r, 5, '=100*50/75', 'n0'); m.put(ws, r, 6, 'More than 100 worldwide by July 2026, 3.7 years after approval, with a supply gap. An earlier count had 50 of 75 in the US, so I take two thirds (inference; the split was seen in a search summary only, the page could not be opened). '+HEMU+' ; '+FP); c_ = r
    r += 1; m.put(ws, r, 1, 'Share of eligible patients treated by then', bold=True); [m.put(ws, r, 2+j, f'={c}{c_}/{c}{e}', 'p', bold=True) for j, c in enumerate('BCDE')]; m.put(ws, r, 6, 'Eligible counts run from 800 to 1,000, so Hemgenix is 7% to 8%. My base case is close to its pace, the bear about a quarter of it, the bull not quite double'); m.X['hem'] = f'Launch!$E${r}'; m.X['pen30'] = f'Launch!$C${r}'; m.X['pen30_bull'] = f'Launch!$D${r}'; m.X['pen30_bear'] = f'Launch!$B${r}'
    r += 1; m.put(ws, r, 1, 'Share treated by end of 2036'); [m.put(ws, r, 2+j, f"={tr(n, 2036, q['cum'])}/{c}{e}", 'p') for j, (n, c) in enumerate(zip(CASES, 'BCD'))]; m.X['pen36'] = f'Launch!$C${r}'
    r += 2; m.head(ws, r, ['US patients treated if approved', *range(2027, 2037)])
    for n in CASES: r += 1; m.put(ws, r, 1, n); [m.put(ws, r, 2+i, '='+tr(n, y, q['pts']), 'n0') for i, y in enumerate(range(2027, 2037))]
    for lab, qq, ft in (('Base: from yearly drugs', 'lt', 'n0'), ('Base: from attack drugs only', 'ot', 'n0'), ('Base: net price, US$ m', 'px', 'n2'), ('Base: US sales if approved, US$ m', 'us', 'm0')): r += 1; m.put(ws, r, 1, lab); [m.put(ws, r, 2+i, '='+tr('Base', y, q[qq]), ft) for i, y in enumerate(range(2027, 2037))]
    r += 2; m.head(ws, r, ['Base peak-year US sales, US$ m of 2026: price down, patients across', 100, 200, 300, 400, 500])
    hr = r
    for p in (1.4, 1.9, 2.5, 3.5): r += 1; m.put(ws, r, 1, p, 'n2', '0000FF'); [m.put(ws, r, 2+i, f'=$A{r}*{c}${hr}', 'm0') for i, c in enumerate('BCDEF')]
    r += 1; m.put(ws, r, 1, 'A second warning: BioMarin withdrew Roctavian (haemophilia A, one-time) in February 2026 after failing to find a buyer. It sold 26 in 2024 (BioPharma Dive). '+ROC, italic=True)
    r += 1; m.put(ws, r, 1, 'Company survey answers (88% of doctors would treat at least one patient; 44% of patients pick lonvo-z first) are upper limits: the company paid for them.', italic=True)
    ws.column_dimensions['A'].width = 74
    for c in 'BCDEFGHIJK': ws.column_dimensions[c].width = 12

def reverse_tab(m, ws):
    m.title('ReverseRNPV', "What must be true for today's price to be fair? (base case as the starting point)", 'The ReverseDCF tab solves for revenue growth. That says little for a company with almost no revenue, so this tab asks what lonvo-z sales or nex-z odds the price needs.')
    B = 'rNPV_Base!'; s_ = lambda k: f"Base!$D${m.sr[k]}"; r = 4; m.sec(ws, r, 'A. The gap', 6); X = {}
    def ln(k, lab, f, fmt='m0', why='', bold=False):
        nonlocal r; r += 1; m.put(ws, r, 1, lab, bold=bold); m.put(ws, r, 2, f, fmt, bold=bold); m.put(ws, r, 3, why, italic=True); X[k] = f'$B${r}'
    ln('cap', "Diluted market value at today's price", f"={m.named['mktcap']}"); ln('net', 'Less cash, net of loan', f'={B}C{R_CASH}+{B}C{R_DEBT}'); ln('need', 'Price of the business', f"={X['cap']}-{X['net']}", bold=True); ln('ops', 'My base value of the business', f'={B}C{R_OPS}'); ln('gap', 'Gap to close', f"={X['need']}-{X['ops']}", bold=True, why='Positive = the price needs more than my base case')
    ln('ovh', 'Company-level costs in base: research, overhead, stock comp', f'=-SUM({B}C{SR["urd"]}:C{SR["sbc"]})', why='These must be paid before shareholders see anything'); ln('gross', 'So the drugs, licences, platform and tax savings must be worth together', f"={X['need']}+{X['ovh']}"); ln('gross0', 'My base value of the same', f"={X['ops']}+{X['ovh']}")
    q, c = RL, RP['cm']; keep = f'(1-{s_("tax_rate")}*(1-{s_("nol_lim")}))'
    ln('a', 'Lonvo-z: PV of sales less costs that move with sales, after tax', f'=({B}C{q["rev"]}-{B}C{q["cogs"]}-{B}C{q["roy"]}-{B}C{q["lic2"]}-{B}C{q["sv"]})*{keep}', why='Tax at the rate left after losses are used'); ln('f', 'Lonvo-z: PV of the fixed sales team, after tax', f'={B}C{q["sf"]}*{keep}'); ln('b', 'Nex-z heart: PV of profit after launch, NTLA share, after tax', f'=({B}C{c["rev"]}-{B}C{c["cogs"]}-{B}C{c["roy"]}-{B}C{c["comm"]})*(1-{s_("nx_regn")})*{keep}'); ln('p0', 'My chance that nex-z reaches the heart market', f"={m.X['b_cm']}", 'p')
    r += 2; m.sec(ws, r, 'B. One change at a time', 6); ln('kl', 'Lonvo-z sales must be this multiple of my base case, every year', f"=1+{X['gap']}/({X['a']}-0.25*{X['f']})", 'x', 'Sales team grows by a quarter as fast as sales', True); ln('kls', '   that is, peak US sales in 2026 dollars of about', f"={X['kl']}*{m.X['pk_lz']}", 'm0'); ln('kp', 'Or nex-z must reach the heart market with a chance of', f"={X['p0']}*(1+{X['gap']}/{X['b']})", 'p', 'Above 100% = not enough on its own', True); ln('kn', 'Or nex-z heart sales, if approved, must be this multiple of mine', f"=1+{X['gap']}/{X['b']}", 'x', 'My odds held', True)
    r += 2; m.sec(ws, r, 'C. Both together: value per share, base case', 9); r += 1; h = r; m.put(ws, r, 1, 'Lonvo-z sales multiple (down), chance that nex-z reaches the heart market (across)', italic=True)
    for j, v in enumerate((0, f"={X['p0']}", .35, .5, .75, 1)): m.put(ws, r, 2+j, v, 'p', None if j == 1 else '0000FF', bold=True)
    for i, v in enumerate((.5, 1, 1.5, 2, 3)):
        r += 1; m.put(ws, r, 1, v, 'x', '0000FF', bold=True)
        for j in range(6): cc = L(2+j); m.put(ws, r, 2+j, f"=MAX(0.01,{vps(f'{B}$C${R_OPS}+{X['net']}+($A{r}-1)*({X['a']}-0.25*{X['f']})+({cc}${h}/{X['p0']}-1)*{X['b']}', m)})", 'px')
    m.checks.append(('Reverse tab: my own inputs return the base value', f"=ABS(ReverseRNPV!C{h+2}-{B}C{R_PS})<0.02")); m.put(ws, r+2, 1, 'Trial cost is held at my base case. Approximate on tax: the reruns on the rNPV tab are exact.', italic=True)
    ws.column_dimensions['A'].width = 80
    for c_ in 'BCDEFGH': ws.column_dimensions[c_].width = 15
    m.X.update({'x_'+k: 'ReverseRNPV!'+v for k, v in X.items()}); m.X.update(d9=f'rNPV!$E${m.dr[.09]}', d13=f'rNPV!$E${m.dr[.13]}', **{'t_'+k: f'rNPV!$E${v}' for k, v in m.rr.items()}, **{'tb_'+k: f'rNPV!$C${v}' for k, v in m.rr.items()}, **{'tu_'+k: f'rNPV!$D${v}' for k, v in m.rr.items()})
    for n in CASES:
        s = m.sheets[n]
        for k in m.c['xkeys']:
            for y in range(m.Y): s.cell(m.pos['z_'+k], m.col['fy', y]).value = None
            if k in m.X: m.put(s, m.pos['z_'+k], m.col['fy', 0], '='+m.X[k], 'n2')

def runway(m, ws):
    m.title('Runway', 'Cash, the loan and the next share sale', 'Cash in the scenario sheets already includes planned raises. The lines here take raises out, to show when the company needs money.'); r = 3; ys = list(range(m.Y))
    for n in CASES:
        r += 1; m.head(ws, r, [f'{n} case, US$ m']+[m.fyl[y] for y in ys]); R = {}
        def ln(k, lab, f, fmt='m0', bold=False):
            nonlocal r; r += 1; R[k] = r; m.put(ws, r, 1, lab, bold=bold); [m.put(ws, r, 2+y, f(y, L(2+y), L(1+y)), fmt, bold=bold) for y in ys]
        g = lambda k, y: m.ref(n, k, 'fy', y)
        ln('cash', 'Cash and securities, year end (with raises and loan draws)', lambda y, c, p: '='+g('cash', y)); ln('ra', 'Shares sold for cash in the year', lambda y, c, p: f"={g('raise_s', y)}+{g('raise_x', y)}"); ln('dr', 'Loan drawn less repaid', lambda y, c, p: f"={g('ddebt', y)}"); ln('cum', 'Raised and drawn so far', lambda y, c, p: f"={c}{R['ra']}+{c}{R['dr']}"+(f"+{p}{r}" if y else ''))
        ln('nora', 'Cash with no new shares and no new loan draws', lambda y, c, p: f"={c}{R['cash']}-{c}{R['cum']}", bold=True); ln('lz', 'Of which chance-weighted lonvo-z cash flow so far, before tax', lambda y, c, p: f"={g('lz_opm', y)}"+(f"+{p}{r}" if y else '')); ln('fcf', 'Free cash flow', lambda y, c, p: '='+g('fcf', y)); ln('sh', 'Diluted shares (m)', lambda y, c, p: '='+g('sh', y), 'm')
        r += 1; m.put(ws, r, 1, 'First year end below zero with no new money', bold=True); m.put(ws, r, 2, f"=IFERROR(INDEX($B$4:${L(1+m.Y)}$4,MATCH(TRUE,INDEX($B${R['nora']}:${L(1+m.Y)}${R['nora']}<0,0),0)),\"not reached\")", bold=True); r += 1
        if n == 'Base': m.X['run27'] = f'Runway!$C${R["nora"]}'
    r += 1; m.sec(ws, r, 'What a share sale today would do to value per share, case by case', 9); r += 1; m.head(ws, r, ['Raise, US$ m', 'Sale price', 'New shares (m)', 'Share count growth', *CASES, 'Weighted', 'Change in weighted']); Wt = [f"{n}!$D${m.sr['prob']}" for n in CASES]
    for amt in (200, 368.5, 700):
        for f in (.7, 1, 1.5):
            r += 1; m.put(ws, r, 1, amt, 'm0', '0000FF'); m.put(ws, r, 2, f"={f}*{m.G['price']}", 'px'); m.put(ws, r, 3, f'=A{r}/B{r}', 'm'); m.put(ws, r, 4, f'=C{r}/rNPV_Base!C{R_PSX}', 'p')
            for j, n in enumerate(CASES): m.put(ws, r, 5+j, f'=MAX(0.01,(rNPV_{n}!C{R_EQ}+0.95*$A{r})/(rNPV_{n}!C{R_PSX}+$C{r}))', 'px')
            m.put(ws, r, 8, '='+'+'.join(f'{w}*{c}{r}' for w, c in zip(Wt, 'EFG')), 'px', bold=True); m.put(ws, r, 9, f"=H{r}/{m.X['w']}-1", 'p')
            if f == 1: m.X[f'rs{int(amt)}'] = f'Runway!$H${r}'
    m.put(ws, r+1, 1, 'Money raised in the bear case is spent before holders see any of it, so a raise lowers the weighted value even at today\'s price. The rNPV per share does not count future raises, as in the CRSP model. 5% fee and discount assumed. 368.5 is what is left on the at-the-market programme; 700 is about what the base case sells through 2031.', italic=True)
    ws.column_dimensions['A'].width = 66
    for j in range(2, 14): ws.column_dimensions[L(j)].width = 13
    ws.freeze_panes = 'B4'

def custom(m, si): return f'=rNPV_{CASES[si]}!$C${R_PS}'

def history():
    H, src = standard('NTLA')
    for fr in 'AQ':
        for e, o in H[fr].items(): o.update(seg_lz=0.0, seg_nx=0.0, seg_col=o['rev'])
    # share sales by quarter: the XBRL tag is annual only, so the quarterly amounts come out of "Debt and other financing"
    for e, v in (('2025-09-30', 114.9), ('2026-03-31', 33.6), ('2026-06-30', 194.6)): o = H['Q'][e]; o['equity_iss'] = v; o['cff_oth'] = o['cff_oth']-v
    for e, a, b, c, d in (('2023-12-31', 54.454, 24.56, 356.055, 19.6), ('2024-12-31', 69.793, 42.173, 354.345, 21.9), ('2025-12-31', 90.458, 47.748, 250.655, 31.9)): H['A'][e].update(k_nx=a, k_lz=b, k_ot=c, k_rg=d)
    for e, a, b, c in (('2025-09-30', 19.944, 15.069, 59.734), ('2026-09-30', 21.449, 10.216, 51.681)): H['Q'][e].update(k_nx=a, k_lz=b, k_ot=c)
    H['Q']['2026-09-30']['k_rg'] = 6.8
    H['A'] = {e: v for e, v in H['A'].items() if e >= '2022'}; H['Q'] = {e: v for e, v in H['Q'].items() if e >= '2024-09-30'}
    src = [s for s in src if (s[1] == 'A' and s[2] >= '2022') or (s[1] == 'Q' and s[2] >= '2024-09-30')]
    for r in csv.reader(open(P/'facts.csv')):
        if r[0] != 'id': src.append((r[1], '', r[4], r[2]+' '+r[3], 'facts.csv row '+r[0], r[5], r[6], '2026-12-24'))
    return H, src

def extra_charts():
    """Adds company charts to the standard set each time the build draws charts. Wraps charts.run in memory, for NTLA only."""
    ch = sys.modules.get('charts')
    if ch is None or getattr(ch, '_ntla', False): return
    base = ch.run; ch._ntla = True
    def run(t):
        base(t)
        if t == 'NTLA': draw(ch)
    ch.run = run
def draw(ch):
    plt = ch.plt; r = json.loads((P/'results.json').read_text()); out = P.parents[1]/'charts'; C = ch.C; N = r['shares']; B = r['rows']; f0 = r['fyl'][0]; b = B['Base']
    parts = [('Cash less loan', None), ('Lonvo-z', ['lz']), ('Nex-z heart', ['cm']), ('Nex-z nerves', ['pn']), ('Platform,\nlicences', ['plat', 'lic', 'after']), ('Research not\ntied to a drug', ['urd']), ('Overhead', ['gna']), ('Stock comp', ['sbc']), ('Tax savings,\nworking capital', ['taxo', 'capwc'])]
    v = [r['hist']['Q']['Cash, restricted cash and marketable securities']['2026-09-30']+b['v_debt'][f0]]+[sum(b['v_'+k][f0] for k in ks) for _, ks in parts[1:]]; v = [x/N for x in v]
    f, a = plt.subplots(figsize=(7.6, 3.3)); cum = 0; labs = [p[0] for p in parts]+['Base value', 'Price today']; top = 0
    for i, x in enumerate(v): a.bar(i, abs(x), bottom=min(cum, cum+x), color=C[0] if x >= 0 else C[1], width=.62); a.text(i, max(cum, cum+x)+.25, f'{x:+.1f}', ha='center', fontsize=8); cum += x; top = max(top, cum)
    a.bar(len(v), max(cum, 0), color=ch.CASE['Base'], width=.62); a.text(len(v), max(cum, 0)+.25, f'${cum:.1f}', ha='center', fontsize=8.5); a.bar(len(v)+1, r['price'], color='#7f8fa6', width=.62); a.text(len(v)+1, r['price']+.25, f"${r['price']:.2f}", ha='center', fontsize=8.5)
    a.set_xticks(range(len(labs))); a.set_xticklabels(labs, fontsize=7, rotation=28, ha='right'); a.set_title('Base case value per share, part by part (US$)'); a.grid(axis='x', visible=False); a.axhline(0, color='#999', lw=.8); a.set_ylim(top=max(r['price'], top)*1.15); f.tight_layout(); plt.savefig(out/'parts.png'); plt.close()
    f, ax = plt.subplots(1, 2, figsize=(7.6, 3.0)); ys = r['fyl'][1:]
    for c in ('Bear', 'Base', 'Bull'): ax[0].plot(ys, [B[c]['lz_pts'][y] for y in ys], color=ch.CASE[c], label=c); ax[1].plot(ys, [100*B[c]['lz_pen'][y] for y in ys], color=ch.CASE[c], label=c)
    ax[1].plot(['FY30'], [100*b['z_hem'][f0]], 'D', color=ch.INK, ms=6); ax[1].annotate('Hemgenix after\nabout 4 years', ('FY30', 100*b['z_hem'][f0]), xytext=(-8, 16), textcoords='offset points', fontsize=7.5, ha='right'); ax[0].set_title('US patients treated a year'); ax[1].set_title('% of eligible patients treated so far'); ax[0].legend(fontsize=8, loc='upper left')
    for x in ax: x.tick_params(axis='x', rotation=45, labelsize=7); x.set_ylim(bottom=0)
    f.tight_layout(); plt.savefig(out/'lonvo.png'); plt.close()

def config():
    extra_charts(); H, src = history(); q = H['Q']['2026-09-30']; date, price = market.close('NTLA')
    B = lambda be, ba, bu: {'Bear': be, 'Base': ba, 'Bull': bu}; ser = []; D = 'data/research.md, '
    def s(k, lab, u, f, v, why, source=JUDG): ser.append((k, lab, u, f, v, why, source))
    # ---- lonvo-z
    s('lz_win', 'Lonvo-z: of patients on yearly drugs who change treatment in the year, share who pick it', '%', 'p', B([0, .004, .025, .05, .07]+[.08]*6, [0, .012, .07, .145, .205]+[.24]*6, [0, .025, .13, .27, .36]+[.40]*6),
      ['The drug joins a crowded market. Doctors and payers wait for five-year safety data, as they did with Hemgenix, and new pills and twice-yearly shots take most of those who change', 'About one in four at peak. In the company\'s own survey 44% of patients picked it first; survey answers run high, and a one-time gene edit cannot be undone. The ramp follows management: first contracts and revenue in months 3 to 6, most insured lives by month 9', 'Close to the company\'s own survey (44%), helped by clean long-term safety'], DECK+' ; '+JEF)
    s('lz_od', 'Lonvo-z: share of patients who only treat attacks that is treated in the year', '%', '0.00%', B([0, .0004, .0015, .003, .004]+[.005]*6, [0, .001, .005, .011, .015]+[.018]*6, [0, .002, .010, .022, .030]+[.035]*6), 'These people have chosen not to take a yearly drug, so few will want a permanent edit. No data', JUDG)
    s('lz_fix', 'Lonvo-z: sales team, patient support and launch cost, fixed part (FY26 = fourth quarter)', '$m', 'm', B([19, 95, 85, 68, 62, 60, 61, 62, 63, 64, 65], [19, 105, 122, 128, 132, 135, 138, 141, 144, 147, 150], [19, 120, 140, 150, 156, 160, 164, 168, 172, 176, 180]),
      ['Cut when the launch disappoints', 'Overhead rose from 30.5 to 46.1 a quarter over the year, about 62 a year of launch spending before the first sale. BioCryst spends about 144 a year on sales and marketing for one HAE pill', 'More field staff'], Q3+' ; '+BC3)
    s('lz_dev', 'Lonvo-z: follow-up, factory and trial cost', '$m', 'm', [10, 34, 28, 24, 21, 18, 16, 15, 15, 15, 15], 'Outside cost was 10.2 in 3Q26 and 27.9 in nine months. Pivotal trial is over; 15-year follow-up, younger patients and factory work go on', R23)
    # ---- nex-z trial cost, before Regeneron's share
    s('cm_dev', 'Nex-z heart: trial cost, 100% basis', '$m', 'm', [23.5, 112, 115, 95, 60, 30, 20, 15, 15, 12, 12], 'Regeneron paid 6.8 in 3Q26 for its 25%, so the whole programme costs about 27 a quarter. "A few hundred patients remain" of 1,200; each is followed at least 18 months', R23+' ; '+MS)
    s('pn_dev', 'Nex-z nerves: trial cost, 100% basis', '$m', 'm', [3.7, 16, 14, 8, 6, 5, 4, 4, 4, 4, 4], 'My split of the total. The trial has 67 patients and is fully enrolled', CT2)
    # ---- company level
    s('lic_d', 'Licence milestones and royalties, risk-weighted (FY26 = fourth quarter)', '$m', 'm', B([.4]+[1]*10, [.4, 4, 6, 8, 8, 8, 8, 8, 8, 7, 7], [.4, 10, 18, 22, 25, 25, 25, 25, 25, 22, 20]), 'Regeneron pays up to 320 per target, but its option to pick new ones ended in April 2026. I count a few percent', TENK)
    s('urd_d', 'Research, staff and buildings not tied to a drug (cash)', '$m', 'm', B([36, 135, 100, 60, 38, 26, 20, 16, 14, 12, 10], [36, 140, 130, 112, 95, 80, 68, 60, 54, 50, 48], [36, 148, 155, 158, 155, 148, 138, 128, 120, 114, 110]),
      ['The company shrinks to one drug', 'R&D outside the two outside-cost lines was 51.7 in 3Q26. Less about 8 of stock comp and 1 of depreciation, and less about 6 of staff cost Regeneron shares in, leaves about 36 a quarter. It includes rent (32.5 due in 2027). It fades because I give no value to drugs that do not exist yet. It falls faster than in the CRSP model: Intellia has two late-stage drugs, not five programmes', 'Success brings new projects'], R23+' ; '+R20)
    s('gna_d', 'Overhead without launch cost (cash)', '$m', 'm', B([19.5, 72, 58, 45, 38, 33, 30, 28, 27, 26, 26], [19.5, 76, 74, 74, 74, 74, 74, 75, 76, 77, 78], [19.5, 80, 84, 88, 92, 96, 100, 103, 106, 108, 110]), 'G&A of 46.1 in 3Q26, less about 7 of stock comp and depreciation, less about 19 of launch cost', Q3)
    s('sbc_pct', 'Stock compensation (US$ m a year, not a % here; FY26 = fourth quarter)', '$m', 'm', B([14.5, 54, 38, 24, 17, 13, 11, 10, 9, 9, 9], [14.5, 60, 58, 56, 53, 50, 48, 47, 46, 45, 45], [14.5, 66, 72, 78, 84, 88, 92, 95, 98, 100, 102]), '46.0 in nine months of 2026. Moves with headcount. A real cost to holders: counted in full', R20)
    s('sbc_rsu', 'Of which: cost still to be booked on stock units already in the share count', '$m', 'm', [7, 23, 14, 6.6]+[0]*7, 'The filing shows 50.6 of unbooked cost on the 6.3m units, over 1.75 years on average. Those units are counted as shares today, so charging them again would count them twice. The split by year is mine', R20)
    s('capex_core_d', 'Capital spending', '$m', 'm', B([.9]+[2]*10, [.9]+[4]*10, [.9]+[8]*10), '2.8 in 9M26. Outside firms make the drug', XB)
    s('dep_core_r', 'Depreciation rate', '%', 'p', [.55]+[.45]*10, '1.9 a quarter on 13.9 of net property', XB); s('amort_d', 'Amortization', '$m', 'm', [0]*11, 'No intangibles', XB)
    s('cash_yield', 'Interest earned on cash', '%', 'p', [.038, .037, .036]+[.035]*8, '5.8 in 3Q26 on about 620 of cash. Three-month Treasury was 4.46%', Q3)
    s('px_index', 'Share price path used when shares are issued (multiple of today)', 'x', 'n2', B(*PXI), 'Moves from today\'s price to the case\'s own year-5 and year-10 share prices. Decides how many shares stock pay and raises cost', JUDG)
    s('eq_raise', 'Planned sale of shares', '$m', 'm', B([0, 100]+[0]*9, [0, 200, 150]+[0]*8, [0, 300]+[0]*9), ['A small raise after approval', 'Companies raise after good news: 194.6 was sold in April 2026 after the trial result. 368.5 is still open on the at-the-market programme. Approval in March 2027 is the natural moment', 'One raise after approval at a better price'], S3)
    s('draw_tl', 'OrbiMed loan: new draws', '$m', 'm', B([0, 75]+[0]*9, [0, 105]+[0]*9, [0, 105, 40, 40]+[0]*7), '75 can be drawn on approval, 30 after an equity raise, and three of 40 on sales targets', LOAN)
    s('repay_tl', 'OrbiMed loan: repayment', '$m', 'm', B([0]*5+[148.731]+[0]*5, [0]*5+[178.731]+[0]*5, [0]*5+[258.731]+[0]*5), 'Due in one payment on 4 September 2031', LOAN); s('conv_tl', 'OrbiMed loan: conversion', '$m', 'm', [0]*11, 'Not convertible', LOAN)
    s('rate_tl', 'OrbiMed loan: interest rate incl. exit fee', '%', '0.00%', [.111]*5+[.0752]+[0]*5, 'Effective rate 11.1%: one-month SOFR (floor 3%) plus 6.15%, plus fees. Eight months in 2031', R18)
    for k, lab, v, why in [('ar', 'Receivables, % of revenue', [.15]*11, '7.5 at 30 September on 52.9 of trailing revenue. About 55 days'), ('inv', 'Inventory, % of revenue', [0]+[.05]*10, 'None today. A small stock of doses'), ('oca', 'Other current assets: year-end balance in US$ m, not a %', [24.7]*11, 'Held at today\'s level'), ('ap', 'Payables and accrued: year-end balance in US$ m, not a %', [59.3]*11, 'Today\'s level. From FY27 the case sheets replace this with a formula: payables follow cash costs, as in the BEAM and CRSP models'), ('cl', 'Contract liabilities: year-end balance in US$ m, not a %', [0]*11, 'None'), ('ocl', 'Other current liabilities: year-end balance in US$ m, not a %', [21.0]*11, 'Current part of leases')]:
        s(k+'_pct', lab, '%' if k in ('ar', 'inv') else '$m', 'p' if k in ('ar', 'inv') else 'm', v, why, XB)
    AV = ' The same in every case: nothing I found ties it to how fast doctors take up lonvo-z, so each case uses the 35/45/20 average of my low, middle and high'; ROY2 = .03
    FC = ' It follows the case, like every other company on this list. The strict test draws it apart'
    c = lambda k, lab, u, f, v, why, so=JUDG: (k, lab, u, f, v, why, so); nu = lambda k, lab, f, v: c(k, lab, 'x', f, v, 'Not used')
    scal = [c('prob', 'Probability', '%', 'p', [.35, .45, .20], 'Bear 35%: slow first years are the usual result for one-time treatments of patients who already have good drugs. Hemgenix reached about 100 people in 3.7 years and Roctavian was withdrawn in 2026. Nex-z has already had one death after a liver injury. Bull 20%: needs fast uptake of lonvo-z, a high price and clean safety in both drugs, all together. It does not need the heart trial to win. The same weights as CRSP: Intellia is closer to its first sale but depends on two drugs from one platform'),
        c('wacc', 'Discount rate', '%', 'p', .11, 'Same as CRSP. Clinical risk is in the probabilities, so the rate covers business and funding risk only. Ten-year Treasury 5.03% plus about 6 points. Practitioners use 10-13%. Measured beta is 1.8. The company\'s own loan costs 11.1%, so 11% is not a high rate for its shares', 'https://alacrita.com/wp-content/uploads/2018/09/Pharmaceutical-Asset-Valuation-When-to-Use-NPV-vs-rNPV.pdf'),
        c('infl', 'Yearly rise in drug prices and selling cost', '%', 'p', .02, 'Company-level costs are entered in money of the day'), c('ero', 'Yearly loss of sales after exclusivity ends', '%', 'p', .25, 'As CRSP. Gene therapies are hard to copy, but better ones will exist by then'), c('sellv', 'Nex-z: selling cost that moves with sales, % of sales', '%', 'p', .15, 'As CRSP. On top of the fixed part'),
        c('lz_us', 'Lonvo-z: US patients treated for HAE today', '#', 'n0', 7300, 'Adults. The company\'s claims study counts about 7,500 treated adults. Its 10-K says about 7,000 patients and BioCryst more than 10,000, both of all ages. Weighted average of 7,500, of 7,000 less 8% children, and of 9,000 less 8% children.'+AV, DECK+' ; '+BCJ), c('lz_elig', 'Lonvo-z: share old enough for the label', '%', 'p', 1, 'The patient count is already adults (company deck, slide 48). The first version cut it by 8% for children, which counted them twice', DECK), c('lz_ltp', 'Lonvo-z: share on yearly preventive drugs', '%', 'p', .65, '65% prevention, 35% attack drugs only. BioCryst says 80% use prevention', DECK), c('lz_new', 'Lonvo-z: new patients a year, % of today\'s pool', '%', 'p', .02, 'Diagnosis and children turning 16. Preventive use grows 3-5% a year'),
        c('lz_sw', 'Lonvo-z: share of patients on yearly drugs who change drug each year', '%', 'p', [.15, .20, .22], 'About 20% change each year, by Ionis\' count. This caps how fast anything new can grow', MED), c('lz_price', 'Lonvo-z: net price in 2026 dollars', '$m', 'n2', [1.4, 1.9, 2.4], 'Low, middle and high.'+FC+'. No price has been set. Preventive drugs cost 0.64 a year per patient, so 1.9 pays back in three years. The company tests two to five times a yearly cost of about 0.7 with payers (1.4 to 3.5) and meets "a lot of resistance" at the upper end. Other one-time treatments list at 2.2 to 3.5. Net is after rebates and refunds', DECK+' ; '+MS), c('lz_exus', 'Lonvo-z: income from outside the US, % of US sales', '%', 'p', [.02, .05, .10], 'Partners only; no deal yet. European prices for HAE drugs are far lower', TENK),
        c('lz_p', 'Lonvo-z: chance of approval', '%', 'p', [.85, .93, .97], 'BIO base rate for rare-disease filings is 93.6%. Phase 3 met every goal, priority review, no advisory meeting planned. Against that: nex-z uses the same delivery and had a death', BIO), c('lz_ex', 'Lonvo-z: years before loss of exclusivity', 'yrs', 'i', 12, 'US biologic exclusivity of 12 years from approval. Patents run to 2037 or later', TENK),
        c('lz_cog', 'Lonvo-z: cost of goods, % of sales', '%', 'p', [.12, .08, .06], 'Moves with the price. Management: "a very high-margin product". No figure given. Includes treatment-centre and outside factory cost', JEF), c('roy1', 'Royalty to Caribou, % of sales', '%', 'p', .04, '"Low to mid single digit" on products under its Cas9 patents. I assume it covers both drugs', TENK), c('roy2', 'Second patent licence, % of sales', '%', 'p', ROY2, 'JUDGMENT, not a disclosed rate. The US patent board ruled for the Broad Institute again in March 2026 and no Intellia licence is disclosed. 3% is a 6% royalty at even odds. 6% fits what Beam owes Broad (low single digit) plus Editas (low to mid single digit). Second yardstick: Vertex pays Editas 50 upfront, up to 50 more, and 10 to 40 a year to 2034 for Casgevy. See the rNPV tab, section H. A win makes a claim more likely, not less, so bull pays it too', MOFO+' ; '+EDV), c('lz_sellv', 'Lonvo-z: selling and support that moves with sales, % of sales', '%', 'p', .08, 'Below the 15% used for other drugs: at nearly 2m a patient the same work is a smaller share'),
        c('nx_hla', 'Nex-z: share of patients left out because of the risk gene (HLA-C*05:01)', '%', 'p', [.12, .12, .10], '10% to 12% carry it. The trial now tests for it and lets carriers decide; the chief executive says the aim is not to screen people out. I assume that once other drugs are on offer, carriers will not take this one', MS), c('nx_price', 'Nex-z: net price in 2026 dollars, one-time', '$k', 'n0', [450, 650, 900], 'Low, middle and high.'+FC+'. Yearly rivals list at about 268 (tafamidis) and 477 (Amvuttra) before rebates. Tafamidis goes generic in June 2031. Two to three years of a rival\'s net price', MHE), c('nx_exus', 'Nex-z: sales outside the US, % of US sales', '%', 'p', [.15, .25, .35], 'Judgment. Amvuttra and tafamidis both sell worldwide'), c('nx_cog', 'Nex-z: cost of goods, % of sales', '%', 'p', [.15, .12, .09], 'Moves with the price. Same kind of product at a third of the price'), c('nx_regn', 'Nex-z: Regeneron share of cost and profit', '%', 'p', .25, 'Regeneron 25%, Intellia 75%', TENK)]
    pd = {'cm': [('pop', 'US patients with the disease (thousand)', '#k', 'm', 120, 'More than 120,000 diagnosed by 2024; 5,000 to 8,000 new cases a year', IQV), ('pen', 'share treated in a peak year', '%', '0.00%', [.005, .015, .025], 'A one-time drug must find new patients every year. Bull is capped at about 2,700 a year: one third of the top of the range of new cases (5,000 to 8,000 a year). It was 3,780. Base is about 1,600, or a quarter of the middle of that range. Rivals are pills, cheap generics and four shots a year, and most patients are over 70', IQV), ('launch', 'first full launch year', 'year', 'i', [2032, 2031, 2030], 'About half of the 1,200 patients were in by late 2026. At least 18 months of follow-up after the last one, then filing and review', CT1+' ; '+JEF), ('ramp', 'years to peak', 'yrs', 'i', [6, 5, 5], 'Heart doctors must refer for a one-time edit', JUDG), ('ex', 'years of exclusivity', 'yrs', 'i', 12, 'As lonvo-z', TENK),
                 ('p1', 'chance the trial finishes and safety allows a filing', '%', 'p', [.60, .80, .90], 'One liver death in October 2025 and a hold that ended in early 2026 with new screening and monitoring', TENK), ('p2', 'chance the trial meets its goal', '%', 'p', [.15, .32, .49], 'From the NexzOdds tab: low, middle and high.'+FC+'. The sales figures already assume a win. Below the 55.2% industry rate for heart trials, because a drug with the same target has just failed', EPLO+' ; '+HELB), ('p3', 'chance of approval after success', '%', 'p', [.75, .85, .90], 'Industry rate for heart drugs is 82.5%', BIO), ('fix', 'fixed selling cost, 100% basis, 2026 dollars', '$m', 'm', [120, 150, 220], 'Management says the heart sales force will be larger than for HAE', MS)],
          'pn': [('pop', 'US patients with the disease (thousand)', '#k', 'm', [2.5, 4, 6.4], 'Published range 2,488 to 6,400', PNP), ('pen', 'share treated in a peak year', '%', '0.00%', [.025, .04, .06], 'Drugs that silence the same gene already work well here', JUDG), ('launch', 'first full launch year', 'year', 'i', [2030, 2029, 2029], 'Fully enrolled at 67. Readout about mid 2028: 18 months after the last patient', CT2), ('ramp', 'years to peak', 'yrs', 'i', [5, 4, 4], 'Small, known group of centres', JUDG), ('ex', 'years of exclusivity', 'yrs', 'i', 12, 'As lonvo-z', TENK),
                 ('p1', 'chance the trial finishes and safety allows a filing', '%', 'p', [.70, .85, .92], 'As the heart trial, with fewer and younger patients', JUDG), ('p2', 'chance the trial meets its goal', '%', 'p', .83, 'Average of 75%, 85% and 92%, for the same reason. Three drugs with the same action won in this disease. Industry rate for rare disease is 60.4%', BIO), ('p3', 'chance of approval after success', '%', 'p', [.60, .75, .88], 'Below the 93.6% industry rate: a small safety record, one death, and good drugs exist', BIO), ('fix', 'fixed selling cost, 100% basis, 2026 dollars', '$m', 'm', [30, 40, 50], 'Small team', JUDG)]}
    for k, nm in PR: scal += [c(f'{k}_{a}', f'{nm.split(" (")[0]}: {lab}', u, f, v, why, so) for a, lab, u, f, v, why, so in pd[k]]
    scal += [c('cm_force', 'Nex-z heart: finish the trial even if it is not worth it (0 = no; used by the reruns only)', '#', 'i', 0, 'Lets the reruns test a trial that runs to the end and fails', JUDG)]
    scal += [c('plat', 'Allowance for the early platform', '$m', 'm', [0, 75, 300], 'Not a calculation. No unnamed programme is in the clinic. For scale: buyers paid 2,100 (Capstan) and 3,250 upfront (Kelonia) for in-body cell therapy in Phase 1, a different field', 'companies/CRSP/data/research.md section E'),
        c('t_lic', 'Licence income growth after 2036', '%', 'p', -.1, 'Fades'), c('t_rd', 'Research cost growth after 2036', '%', 'p', [-.4, -.3, -.2], 'Runs off, because no new programmes are valued. As CRSP'), c('t_oh', 'Overhead and stock comp growth after 2036', '%', 'p', [-.15, -.08, -.05], 'Shrinks with the product base. As CRSP'),
        c('tg', 'Terminal growth (DCF cross-check only)', '%', 'p', .02, 'Products lose exclusivity, so growth forever needs new research'), c('tm', 'Terminal operating margin (DCF cross-check only)', '%', 'p', [.10, .25, .35], 'Mature biotech after replacement research'), c('ronic', 'Return on new capital after year 10 (DCF cross-check only)', '%', 'p', [.11, .15, .20], 'Not far above the discount rate'),
        c('tax_rate', 'Tax rate', '%', 'p', .25, 'US 21% plus states. CRSP pays 13% because it is Swiss'), c('min_tax', 'Minimum yearly cash tax', '$m', 'm', .5, 'State minimums. None paid today', XB), c('dep_cogs', 'Share of depreciation in cost of revenue', '%', 'p', 0, 'None today'), c('dep_rnd', 'Share of depreciation in R&D', '%', 'p', .8, 'Mostly labs'), c('am_cogs', 'Share of amortization in cost of revenue', '%', 'p', 0, 'None'), c('sbc_cogs', 'Share of stock comp in cost of revenue', '%', 'p', 0, 'None'), c('sbc_rnd', 'Share of stock comp in R&D', '%', 'p', .53, '24.4 of 46.0 in 9M26', R20),
        c('min_cash', 'Minimum cash before the model sells shares', '$m', 'm', 200, 'About half a year of spending. The loan requires 50 until approval', LOAN), c('nol0', 'Tax losses available at start', '$m', 'm', 2450, '1,671 of federal losses and 517 of research cost not yet deducted at end 2025, plus about 260 for 2026. 262 of tax credits are left out', TENK), c('nol_lim', 'Share of profit that losses can offset', '%', 'p', .8, 'The US legal limit, as in the BEAM model. CRSP uses 100% because Swiss law has no such cap, but its losses expire. It was 60%. Share sales can trigger a yearly limit; the last study, to 2022, found no material one. The sensitivity table shows 60%', TENK),
        c('other_claims', 'Other claims: gap between loan face value and book, and exit fee', '$m', 'm', -4.832, 'Owed at the end: 75.0 plus a 3.563 exit fee. The books carry 73.731, so 4.832 is still to come. Stakes in AvenCell and Kyverna are small and left out, as is 15.4 of restricted cash. Leases of 156 are left out because rent is in costs', LOAN), c('exit_metric', 'Exit basis (not used: see case sheets, section 13)', '#', 'i', 2, 'Exit value is the rNPV rolled forward to that year'), nu('exit_eb5', 'Year-5 EV / EBITDA (not used)', 'x', 0), nu('exit_s5', 'Year-5 EV / sales (not used)', 'x', 0), nu('exit_eb10', 'Year-10 EV / EBITDA (not used)', 'x', 0), nu('exit_s10', 'Year-10 EV / sales (not used)', 'x', 0), c('div_ps', 'Dividends per share', '$', 'n2', 0, 'None'),
        c('w_dcf', 'Weight: DCF', '%', 'p', 0, 'Cross-check only. A ten-year forecast does not fit drugs that lose exclusivity soon after'), c('w_exit', 'Weight: year-5 exit value', '%', 'p', 0, 'Same rNPV seen from 2031, so it adds no new information'), c('w_cust', 'Weight: rNPV', '%', 'p', 1, 'Main method')]
    if TEST:
        got = set()
        for i, x in enumerate(scal):
            if x[0] in TEST: scal[i] = (*x[:4], TEST[x[0]], *x[5:]); got.add(x[0])
        for i, x in enumerate(ser):
            if x[0] in TEST: v = x[4] if isinstance(x[4], dict) else {n: x[4] for n in CASES}; ser[i] = (*x[:4], {n: [a*b for a, b in zip(v[n], TEST[x[0]][n])] for n in CASES}, *x[5:]); got.add(x[0])
        assert got == set(TEST), set(TEST)-got
    qin = [('ph_lz', 'Share of annual revenue: '+SEGS[0][1], '%', 'p', [1, 0, .03, .27, .70, .15, .22, .29, .34], 'Approval date is 10 March 2027. First contracts and revenue three to six months later', JEF)]+[(f'ph_{k}', f'Share of annual revenue: {n}', '%', 'p', [1]+[.25]*8, 'Even through the year', JUDG) for k, n in SEGS[1:]]
    Z = '=0'; row = lambda k, lab, u='m', *a: Row(k, lab, *((u, a[0]) if a else ()), d=Z, agg=None); rr_ = lambda pre, L_: [Row(pre+k, lab, d=Z, agg=None) for k, lab in L_]
    cost_l = (('r', 'Sales x chance'), ('c', 'Cost of goods'), ('y', 'Royalties'), ('s', 'Selling cost'), ('d', 'Trial cost x chance'), ('g', 'Regeneron share (negative = it pays us)'))
    rows = ['Lonvo-z (from rNPV tab)', Row('lz_pts', 'US patients treated if approved', '#', 'n0', d=Z, agg=None), Row('lz_cum', 'Treated so far if approved', '#', 'n0', d=Z, agg=None), Row('lz_pen', 'Treated so far, % of eligible', '%', 'p', d=Z, agg=None), *rr_('lz_', [('us_s', 'US sales if approved'), ('r', 'Revenue x chance'), ('c', 'Cost of goods'), ('y1', 'Royalty to Caribou'), ('y2', 'Second patent licence'), ('sv', 'Selling cost that moves with sales'), ('sf', 'Sales team and launch cost, fixed'), ('dv', 'Trials, follow-up and factory work'), ('opm', 'Lonvo-z operating cash flow before tax')])]
    for k, n in PR: rows += [n+' (from rNPV tab, 100% basis)', Row(k+'_n', 'US patients treated if approved', '#', 'n0', d=Z, agg=None), Row(k+'_u', 'Worldwide sales if approved', d=Z, agg=None), *rr_(k+'_', cost_l)]
    names = {'w': 'Weighted value per share', 'd9': 'Weighted value at a 9% rate', 'd13': 'Weighted value at a 13% rate', 'wind': 'Bear wind-up value per share', 'g1': 'Cash less loan per share', 'g2': 'Base value with no company-level cost', 'g2w': 'Weighted, same', 'g4': 'Base value, half the company cost', 'g4w': 'Weighted, same', 'g5': 'Base value to an HAE drug maker', 'g5w': 'Weighted, same', 'g6': 'Lonvo-z alone plus net cash, base', 'g6w': 'Weighted, same', 'o_lo': 'Heart trial odds, low', 'o_hi': 'Heart trial odds, high', 'o_on': 'Pooled rate ratio on a stabiliser', 'o_off': 'Pooled rate ratio off a stabiliser', 'o_rr': 'Expected rate ratio in the trial', 'hem': 'Hemgenix share treated', 'pen30': 'Lonvo-z share treated by 2030, base', 'pen30_bull': 'same, bull', 'pen30_bear': 'same, bear', 'pen36': 'Lonvo-z share treated by 2036, base', 'run27': 'Base cash at end FY27 with no new money', 'wsale': 'Bear, lonvo-z sold at end FY28', 'newtop': 'Bull nex-z patients, share of 8,000 new cases', 'newmid': 'Base nex-z patients, share of 6,500 new cases', 'broad': 'Second licence, my charge, base', 'edit': 'Second licence, Vertex-Editas yardstick', **({'zpx0': 'Start buying at or below', 'zpx1': 'Watch at or below', 'ev0': 'Top of range after approval, price not known', 'ev1': 'same, low price', 'ev2': 'same, middle price', 'ev3': 'same, high price', 'sev0': 'Strict: top of range after approval', 'sev1': 'Strict: same, low price', 'sev2': 'Strict: same, middle price', 'sev3': 'Strict: same, high price', 'need0': 'Net price once approved that makes it Watch', 'need1': 'Net price once approved that makes it Start buying', 'sneed0': 'Strict: same, Watch', 'sneed1': 'Strict: same, Start buying', 'med0': 'Middle outcome', 'smed0': 'Strict: middle outcome', 'gt20': 'Chance above twice the price', 'sgt20': 'Strict: same', 'nwin0': 'Chance nex-z wins the heart', 'win2': 'Base value if nex-z wins', 'win3': 'Bull value if nex-z wins', **{f'lt1{j}': f'Chance under $1 ({x})' for j, x in enumerate(('all', *CASES))}, **{f'gtp{j}': f'Chance above the price ({x})' for j, x in enumerate(('all', *CASES))}, **{f's{k}{j}': f'Strict: {k} ({x})' for k in ('lt1', 'gtp') for j, x in enumerate(('all', 'base', 'bull'))}, **{f'{k}{j}': f'{x}, {y}' for k, x in (('lf', 'Headline'), ('lh', 'Half way'), ('ln', 'Strict test')) for j, y in ((0, 'bear'), (1, 'base'), (2, 'bull'), (3, 'weighted'), ('r0', 'start from'), ('r1', 'start to'), ('r2', 'more from'), ('r3', 'more to'))}, **{f'u{i}0': f'Left-out items, row {i}' for i in range(6)}} if FLIP else {}), **{f'f_{k}{j}': f'Flip point {k}, '+('watch', 'start buying')[j] for k in ('bull', 'lzpx', 'lzup', 'nxod', 'nxpx', 'link') for j in (0, 1) if FLIP and FLIP['flip'][k][j] is not None}, 'rs200': 'Weighted value after a 200 raise at the price', 'rs368': 'Weighted value after a 368.5 raise at the price', 'rs700': 'Weighted value after a 700 raise at the price',
        **{f'w_{k}': f'Weighted chance of approval: {k}' for k in ('lz', 'cm', 'pn')}, **{f'b_{k}': f'Base chance of approval: {k}' for k in ('lz', 'cm', 'pn')}, **{f's_{k}': f'Weighted chance it stays on sale: {k}' for k in ('lz', 'cm', 'pn')}, **{f'r_{k}': f'Weighted value, case odds moved to fit: {k}' for k in ('ok', 'crl', 'nx1', 'nx0')}, **{f'{k}{x}': f'{k} {x[1:] or "base"}' for k in ('pk_lz', 'pt_lz', 'pk_cm', 'pt_cm', 'pk_pn') for x in ('', '_bull', '_bear')}, **{'x_'+k: 'Reverse: '+k for k in ('cap', 'net', 'need', 'ops', 'gap', 'ovh', 'gross', 'gross0', 'a', 'f', 'b', 'p0', 'kl', 'kls', 'kp', 'kn')}, **{'ts_'+k: 'Rerun, strict: '+lab for k, lab, _, _ in RERUN}, **{'t_'+k: 'Rerun, weighted: '+lab for k, lab, _, _ in RERUN}, **{'tb_'+k: 'Rerun, base: '+lab for k, lab, _, _ in RERUN}, **{'tu_'+k: 'Rerun, bull: '+lab for k, lab, _, _ in RERUN}}
    pre = ('lz', 'cm', 'pn'); P2 = lambda b: '+'.join('{%s_%s}' % (k, b) for k, _ in PR); neg = '+'.join('MAX(0,-{%s_g})' % k for k, _ in PR); posi = '+'.join('MAX(0,{%s_g})' % k for k, _ in PR); one = lambda k, lab, d, **kw: Row(k, lab, d=d, agg=None, **kw)
    rows += ['Revenue lines', one('rev_lz_d', 'Lonvo-z', '={lz_r}'), one('rev_nx_d', 'Nex-z, all sales before Regeneron share', '='+P2('r')), one('rev_col_d', 'Regeneron cost share and licences', '={lic_d}+'+neg, ab='seg_col'),
        'Cost lines', one('cost_cogs', 'Cost of goods and royalties', '={lz_c}+{lz_y1}+{lz_y2}+'+P2('c')+'+'+P2('y')), one('cost_dev', 'Trials, follow-up and factory work', '={lz_dv}+'+P2('d')), one('cost_sell', 'Selling and launch', '={lz_sv}+{lz_sf}+'+P2('s')), one('cost_regn', 'Regeneron profit share', '='+posi),
        'rNPV results today (first column only, US$ m)', *[one('v_'+k, SLAB[k], Z) for k in SUMR], one('v_ops', 'Value of the business', Z), one('v_debt', 'Loan, exit fee and small stakes', Z), one('v_eq', 'Equity value', Z), one('tot_nv', 'Value of the business at year end', Z), one('rn_tot', 'Total cash flow after tax, before interest', Z), 'Figures used in the memo (first column only)', *[Row('z_'+k, lab, 'x', 'n2', d=Z, agg=None) for k, lab in names.items()]]
    costs = [('cogs', 'Cost of goods and royalties', 'cogs', None, None, 'cost_cogs'), ('dev', 'Trials and follow-up', 'rnd', None, None, 'cost_dev'), ('urd', 'Research, staff and buildings', 'rnd', None, None, 'urd_d'), ('gna', 'Overhead', 'sga', None, None, 'gna_d'), ('sell', 'Selling and launch', 'sga', None, None, 'cost_sell'), ('regn', 'Regeneron profit share', 'other', None, None, 'cost_regn')]
    FM = 'FMP financial-estimates, 2026-12-24 (analyst means)'; SA = 'StockAnalysis forecast page, 2026-12-24'
    return dict(ticker='NTLA', name='Intellia Therapeutics', cur='USD', gaap='US GAAP', ppy=4, stub=1, last_actual='2026-09-30', price=round(price, 2), price_date=date, price_src='StockAnalysis daily history, shared/data/raw/px_NTLA.json', fy_label=lambda d: f'FY{d:%y}', segments=SEGS, hist=H, sources=src, xkeys=list(names),
        inputs_note='The statements carry expected values: each drug line is multiplied by its chance of success.', ppe_classes=[('core', 'Property and equipment', 'declining')], debt=[('tl', 'OrbiMed term loan due September 2031')],
        globals=[('open_ppe_core', 'Opening property and equipment', '$m', q['ppe'], 'm', 'Balance sheet 30 Sep 2026', XB), ('open_debt_tl', 'Opening term loan, carrying value', '$m', q['debt'], 'm', 'Balance sheet 30 Sep 2026; 75.0 principal less cost', R18)],
        scalars=scal, series=ser, qinputs=qin, driver_rows=rows, costs=costs,
        shares=dict(basic=[('Common shares, 30 October 2026 (cover page)', 140.358512, '2026-10-30', S_+'000119312526449862/R1.htm')], deal=0, options=[('Options, average strike', 5.70049, 36.57, R20), ('Restricted stock and performance units', 6.298156, 0, R20)], converts=[],
            notes=['Options are counted at one average strike, far above the price. A strike table was not available.', '1.07m of the units depend on share price or performance targets. All are counted.', 'The 50.6 of cost still to be booked on these units is taken out of future stock pay in the rNPV, so they are counted once.', '240m shares are authorised and about 140m are issued. Large raises at a low price would need holders to vote for more.', '368.5 can still be sold through the at-the-market programme.']),
        case_story={'Bear': 'Lonvo-z is approved but sells at about a quarter of the Hemgenix pace and at a low net price of US$1.4m: only about 20 US patients in 2028, on the way to a peak near 80 a year. It stays on sale but does not pay for the company around it. The heart and nerve trials stop, because their odds no longer justify the cost. Research is cut hard, and the cash is gone during 2028. Shareholders are left with nothing: the share count on this sheet shows what it would take to keep going, which no market would fund.',
            'Base': 'FDA approves lonvo-z in March 2027, on the date management expects. First sales come in the third quarter of 2027. At the peak about 270 US patients a year choose it, for sales of about US$0.5bn. The nex-z heart trial finishes, but has less than a one in three chance of winning, because about 80% of patients already take a drug that helps.',
            'Bull': 'Doctors take up lonvo-z fast: four in ten patients who change drug pick it. Its net price is US$2.4m, my high, and it peaks near US$1.1bn. Both drugs stay clean on safety. Nex-z has about even odds in its heart trial, my high, and this case does not need it to win. If it does win, it treats about 2,700 Americans a year, a third of the top estimate of new cases, and sells about 70% of what Amvuttra sells today.'},
        zone_alt=(['Rate 13%', 'My rate, 11%', 'Rate 9%'], lambda m: (f"rNPV!$E${m.dr[.13]}", f"rNPV!$E${m.dr[.09]}"), 'Intellia has too little revenue for a sales multiple to mean anything, so the range comes from the discount rate instead: 13% at the low end, 9% at the high end. Practitioners use about 10% to 13% for such drugs. Same method as CRSP.'),
        val_note='The scenario value is the rNPV (weight 100%). The DCF line is a cross-check with zero weight: it stops at FY36 and then assumes a perpetuity.', verdict=VERDICT, custom_note='Risk-adjusted value by drug, from the rNPV tabs', custom_value=custom,
        extra_tabs={'rNPV': hook, **{f'rNPV_{n}': case_sheet(i) for i, n in enumerate(CASES)}, 'NexzOdds': odds_tab, 'Launch': launch_tab, 'Runway': runway, 'ReverseRNPV': reverse_tab},
        frontier=dict(title='one infusion replaces a lifetime of shots, in two diseases', years=12, years_why='Twelve years. Nex-z cannot reach heart patients before about 2030, and needs five or more years of sales to lead the market. That is 2036 to 2038',
            story='Intellia becomes the first company to sell one-time gene edits at scale. Nex-z wins its heart trial, even in patients who already take a stabiliser, and becomes the main treatment for this heart disease. Lonvo-z sells more than in my bull case.',
            rev=10500, rev_why='Two parts, in 2038 money. Nex-z at 9,000, or about 7,100 in 2026 dollars: about 60% of what all drugs for this disease sell today. At my bull price that is about 5,800 US patients a year, most of the 5,000 to 8,000 new cases. That is roughly 12,000 a year: Alnylam 4,600 and Attruby 1,000 at the 3Q26 rate, and tafamidis 6,400 in 2025. Lonvo-z at 1,500, above my bull case',
            margin=.45, margin_why='Judgment. My bull case reaches 48% in 2036 after Regeneron takes its 25% of nex-z profit. A larger heart sales force costs a little more', mult=12, mult_why='Judgment: about 16x after-tax profit at a 25% tax rate. Below a growth multiple because a one-time treatment uses up its own patients', net_cash=20000, net_cash_why='From a run of independent_check.py in this world: bull prices and costs, all three uses approved, eight years to peak sales, no dividends. The first version typed 9,500, what the old bull case held in 2036',
            my_odds=round(FLIP['odds'][0], 5) if FLIP else .005, my_odds_why='Worked out in independent_check.py from judgments: the weighted chance that nex-z reaches the heart market (rNPV tab, section B), times 10% that it takes most of the market although it comes fourth and generics have arrived, times 50% that lonvo-z also does well. Then cut by about two fifths, because the bull case already counts the worth of a nex-z win. The first version used a flat 1% and counted that twice', shares=200, shares_why='My bull case reaches about 185m by 2036, from about 147m today',
            notes=['Bigger than my bull case on purpose: the bull holds only about a 40% chance of nex-z reaching heart patients, and well under half of the sales.', 'Read the odds, not the growth rate: today\'s revenue is Regeneron paying its share of trial cost.']),
        reverse=dict(m0=0, m0_why='The true figure is about -800%, which breaks the straight-line method. Zero ignores all losses on the way, so the growth shown is too low. Use the ReverseRNPV tab', s2c=4, s2c_why='Judgment. Outside firms make the drugs, so growth needs little capital', margins=[.20, .25, .30, .35, .40], verdict=REV_V),
        peers=market.peers(['CRSP', 'BEAM', 'EDIT', 'VRTX']), comps_note='Sales multiples say little here: none of the gene-editing peers books meaningful product sales. Compare enterprise values: what the market pays for each pipeline after cash.', comp_gp=round(sum(H['Q'][x]['rev'] for x in sorted(H['Q'])[-4:]), 1), comp_ebitda=round(sum(H['Q'][x]['ebit_rep']+H['Q'][x]['da'] for x in sorted(H['Q'])[-4:]), 0), comp_src='Reported, last four quarters. No cost of revenue is reported',
        guidance=[('Revenue', 'FY26', None, None, 43.5, '{rev@fy0}', 'm', 'Consensus needs about 14 in the fourth quarter, double the last two quarters. Nothing announced supports that', FM), ('Revenue', 'FY27', None, None, 81.5, '{rev@fy1}', 'm', 'At the November Jefferies conference one analyst had 23 for lonvo-z and put consensus at about 38 for the second half. I have 25 after the chance of approval', FM), ('Revenue', 'FY28', None, None, 209.6, '{rev@fy2}', 'm', 'Same shape, slightly slower launch', FM), ('Revenue', 'FY29', None, None, 595.2, '{rev@fy3}', 'm', 'Consensus assumes a much faster launch, and some nex-z sales. A drug taken once in place of drugs that work has not grown that fast in a disease this size', FM), ('Revenue', 'FY30', None, None, 1327.5, '{rev@fy4}', 'm', 'Five analysts, from 462 to 3,865. The mean counts nex-z as if it succeeds; mine is chance-weighted and launches in 2031', FM),
            ('Earnings per share', 'FY26', None, None, -3.32, '({ni@fy0})/134.4', 'n2', 'In line. 134.4m is my estimate of the average share count for the year', SA), ('Earnings per share', 'FY27', None, None, -2.96, '{eps@fy1}', 'n2', 'My loss is about the same in dollars. I assume shares are sold after approval, so each share carries less', SA), ('Earnings per share', 'FY28', None, None, -2.21, '{eps@fy2}', 'n2', 'As above: more shares outstanding', SA), ('Operating cash use', 'FY27', None, 400, None, '-{cfo@fy1}', 'm', 'Management named about 400 a year as its baseline in February 2026, before launch cost', 'https://stockanalysis.com/stocks/ntla/transcripts/413899-q4-2025/')],
        unit_econ=[('Lonvo-z: US patients treated if approved', 'n0', '{lz_pts}'), ('Lonvo-z sales x chance', 'm0', '{lz_r}'), ('Lonvo-z cash flow after its own costs', 'm0', '{lz_opm}'), ('Nex-z sales x chance, all of it', 'm0', '{rev_nx_d}'), ('Trial cost, chance-weighted', 'm0', '{cost_dev}'), ('Research not tied to a drug', 'm0', '{urd_d}')],
        hist_kpis=[('k_nx', 'Nex-z outside trial cost, before Regeneron share', 'm'), ('k_lz', 'Lonvo-z outside trial cost', 'm'), ('k_ot', 'Other R&D: staff, buildings, research', 'm'), ('k_rg', 'Regeneron cost share booked as revenue', 'm')],
        summary_notes=['Main value is the rNPV tab. The statements carry expected (chance-weighted) values, so no single year will look like this.', 'The NexzOdds tab shows how the heart trial odds are worked out from two finished trials.'])
# share price path by case; moved to match each case's own year-5 and year-10 prices after the first build
STRICT_PXI = ([1, .6, .3, .1, .03, .01, .01, .01, .01, .01, .01], [1, .9, .75, .65, .58, .53, .58, .63, .69, .75, .81], [1, 1.3, 1.5, 1.7, 1.9, 2.05, 2.25, 2.45, 2.7, 2.9, 3.15])     # strict test only
PXI = ([1, .6, .3, .1, .03, .01, .01, .01, .01, .01, .01], [1, .94, .87, .81, .75, .69, .76, .83, .9, .97, 1.05], [1, 1.76, 2.53, 3.29, 4.05, 4.81, 5.3, 5.75, 6.2, 6.7, 7.15])
VERDICT = 'WATCH, and only if good things arrive together. The price is about 4% above the top of my start-buying range, and FDA approval on 10 March 2027 would lift the top to about the price. In the strict test, where price and trial odds do not follow uptake, the top is about half of the price and the answer is AVOID. About 64% of outcomes leave the shares worth under $1 in the strict test, and about 71% in the headline. See the BuyZone tab and rNPV sections G to K.'
REV_V = ['This tab suits a company with revenue to grow. Intellia has none of its own yet: today\'s revenue is Regeneron paying its share of trial cost.', 'It also ignores the losses between now and then, so it flatters the price. Read ReverseRNPV instead: it shows which lonvo-z sales or nex-z odds the price needs.']
