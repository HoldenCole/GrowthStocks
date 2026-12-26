"""Lyell Immunopharma (LYEL) model configuration. US$ millions.
Flow: inputs.py -> Inputs tab -> Val_Bear / Val_Base / Val_Bull (nine year-by-year tables to 2042 for each way the approval and the head-to-head trial can go) -> World tab (new shares, sold at what all three cases together are worth)
      -> value per share in each case -> back into the scenario sheets as chance-weighted statements, and into Valuation as the company method (weight 100%).
Sources and reasons: data/spot_check.md, data/research.md, data/processed/facts.csv."""
import csv, importlib.util, json, sys
from pathlib import Path
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.resolve().parents[1]/'shared/scripts'))
from modelkit import Row, CASES, L, F
from std import standard
import market
_s = importlib.util.spec_from_file_location('lyel_inputs', HERE/'inputs.py'); I = importlib.util.module_from_spec(_s); _s.loader.exec_module(I)
P = HERE/'data/processed'; FACT = {r['id']: r for r in csv.DictReader(open(P/'facts.csv'))}; RR = json.loads((P/'reruns.json').read_text())
K10 = 'https://www.sec.gov/Archives/edgar/data/1806952/000162828026017253/lyel-20251231.htm'; Q3 = 'https://www.sec.gov/Archives/edgar/data/1806952/000162828026070171/lyel-20260930.htm'; OXF = 'https://www.sec.gov/Archives/edgar/data/1806952/000119312526492746/d178954d8k.htm'
CALL = 'https://stockanalysis.com/stocks/lyel/transcripts/830599-study-update/'; ASH3 = 'https://www.sec.gov/Archives/edgar/data/1806952/000119312526496741/d199330d8k.htm'; H2H = 'https://clinicaltrials.gov/study/NCT07188558'; CMS = 'https://cdn.ymaws.com/www.apheresis.org/resource/resmgr/guideline_file/addendum_b_cms_09-2026_final.pdf'; ASCO = 'https://ascopubs.org/doi/10.1200/JCO-24-01654'; IRS = 'https://www.irs.gov/irb/2026-50_IRB'
JUDG, SPOT, BLUE = 'Judgment', 'data/spot_check.md', '0000FF'; YR = range(I.Y0, I.YN+1); C0 = 6; yc = lambda y: L(C0+y-I.Y0); A_, Z_ = yc(I.Y0), yc(I.YN); SEGS = [('us', 'Ronde-cel, US'), ('xus', 'Partner income, other countries')]

def history():
    H, src = standard('LYEL')
    for fr in 'AQ':
        for o in H[fr].values(): o.update(seg_us=o['rev'], seg_xus=0.0)
    H['A'] = {e: v for e, v in H['A'].items() if e >= '2021'}; H['Q'] = {e: v for e, v in H['Q'].items() if e >= '2024-09-30'}
    src = [s for s in src if (s[1] == 'A' and s[2] >= '2021') or (s[1] == 'Q' and s[2] >= '2024-09-30')]
    src += [(r['description'], '', r['period_or_asof'], r['value']+' '+r['unit'], 'facts.csv row '+k, r['type(reported|guidance|consensus|inference)'], r['source_url'], '2026-12-25') for k, r in FACT.items()]
    return H, src

# ------------------------------------------------------------------ World: what is the same in every case
W = {}; ZC = 'BCD'; ZL = ('as used', 'rate 2 points higher', 'rate 2 points lower')
def world(m, ws):
    m.title('World', 'Money and new shares: the same in every case', 'US$ millions. Nobody knows which case is true before the drug is sold. So cash, the board and the price of new shares are the same in all three. Blue = input, with its reason in data/spot_check.md.'); r = 3; W.clear()
    def sec(t): nonlocal r; r += 2; m.sec(ws, r, t, 6)
    def one(k, lab, v, f='m', why=''): nonlocal r; r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 2, v, f, None if str(v).startswith('=') else BLUE); m.put(ws, r, 5, why, italic=True); W[k] = f'World!$B${r}'
    sec('A. Inputs')
    for k, lab, v, f, why in (('cash', 'Cash and securities at the end of 2026', I.CASH0, 'm', '194.0 on 30 September, 76 from the November sale after fees, 20 of loan, less 35 spent'), ('loan0', 'Loan drawn', I.LOAN0, 'm', 'Oxford, December 2026'), ('loan1', 'More loan after good main data', I.LOAN1, 'm', '45 plus the last 10 of the first part'), ('loan2', 'More loan after approval', I.LOAN2, 'm', ''), ('rl', 'Loan rate', I.RLOAN, 'p1', 'At least 8.85%'), ('yc', 'Interest on cash', I.YCASH, 'p1', ''), ('s27a', 'Spending, first half of 2027', I.SP27A, 'm', '139 in the last four quarters'), ('s27b', 'Spending, second half of 2027', I.SP27B, 'm', ''), ('s28', 'Spending, 2028', I.SP28, 'm', 'Launch team and head-to-head trial'),
        ('r1', 'New shares after good main data, $m', I.R1, 'm', '25 of 51 firms sold within 30 days of a good final trial, for 30% of market value in the middle'), ('r1k', 'Price then, times today', I.R1K, 'n2', 'House rule reading: good data already have 92% odds here, so good news is worth 7% if the price is fair. The 25 firms rose 18% in the middle, from lower odds'), ('fee', 'Fees', I.FEE, 'p', ''), ('r2', 'New shares after approval, $m', I.R2, 'm', ''), ('mkw', 'Chance that this sale finds a price near the market', '=6/11', 'p', '6 of 11 approvals of cell and gene drugs'), ('mkr', 'That price, times today, after fees', I.MKR, 'n2', 'Average of the six'), ('late', 'Discount on later new shares', I.LATE, 'p', 'Sold at the case\'s own worth'), ('minc', 'Lowest cash', I.MINC, 'm', ''),
        ('staff', 'New shares to staff a year, to approval', I.STAFF, 'p', '17.7 of awards on 475 of market value'), ('pre28', 'Cost of a year while the plant is repaired', I.PRE28, 'm', ''), ('run', 'Cost of a year while waiting for the trial, no approval', I.RUN, 'm', ''), ('r3', 'New shares if the trial must come first, $m', I.R3, 'm', 'Two years of cost'), ('rcap', 'Largest sale the market would take then, times what the company is worth', I.RCAP, 'n2', 'Judgment. A firm refused over its data is worth about 155 by the record. It cannot sell twice that'), ('faileq', 'After weak data, holders get this part of equity', I.FAILEQ, 'p', '12 companies, companies/KROS, Board tab'), ('eq27', 'Equity in mid-2027', I.EQ27, 'm', 'My estimate from 192.7 on 30 September'), ('mref', 'Refused over data: market value / cash less loans', I.MREF, 'n2', 'Seven companies, companies/KYTX, Record tab'), ('mpl', 'Refused over the plant: the same', I.MPLANT, 'n2', 'Seven companies, same tab'),
        ('salex', 'A drug sold from weakness fetches, times sales', I.SALEX, 'n2', '2seventy, companies/IMTX, Deals tab'), ('salep', 'Chance of finding that buyer', I.SALEP, 'p', '4 of 5'), ('cheap', 'Middle price of four such sales', '=MEDIAN(415,102,55,29)', 'm', 'Provenge 415, Abecma 102, Tecelra 55, bluebird 29'), ('bidp', 'Buyer before the main data, a year', I.BIDP, 'p', 'House rule'), ('bidx', 'and pays, times the case\'s own worth', I.BIDX, 'n2', 'House rule'), ('td', 'Years to the main data', I.TDATA, 'n2', '')): one(k, lab, v, f, why)
    r += 1; m.put(ws, r, 1, 'Climb of third-line sales, years 1 to 4'); [m.put(ws, r, 2+j, x, 'p', BLUE) for j, x in enumerate(I.RAMP3)]; W['ra3'] = f'World!$B${r}:$E${r}'; r += 1; m.put(ws, r, 1, 'Climb after a win, years 1 to 4'); [m.put(ws, r, 2+j, x, 'p', BLUE) for j, x in enumerate(I.RAMPW)]; W['raw'] = f'World!$B${r}:$E${r}'
    sec('B. Shares and cash to the end of 2028'); w = W; g = f"(1+{w['staff']})"
    one('n0', 'Shares counted today (m)', f"={m.named['sh_basic']}", 'n2', 'Common, awards, and shares that may go to ICT'); one('p1', 'Price of the 2027 shares', f"={m.G['price']}*{w['r1k']}*(1-{w['fee']})", 'px'); one('n1', 'New shares in 2027 (m)', f"={w['r1']}/{w['p1']}", 'n2'); one('nm', 'Shares in mid-2027, before the sale (m)', f"={w['n0']}*{g}^0.5", 'n2'); one('N1', 'Shares at the end of 2028 (m)', f"=({w['nm']}+{w['n1']})*{g}^1.5", 'n2')
    one('c27', 'Cash in mid-2027, before new money', f"={w['cash']}-{w['s27a']}"); one('c28', 'Cash at the end of 2028', f"={w['c27']}+{w['loan1']}+{w['r1']}-{w['s27b']}-{w['s28']}"); one('d28', 'Loans at the end of 2028', f"={w['loan0']}+{w['loan1']}"); one('net', 'Cash less loans one quarter before the FDA answer', f"={w['c28']}+{w['s28']}/4-{w['d28']}"); one('weak', 'Weak main data: worth a share that day', f"={w['faileq']}*{w['eq27']}/{w['nm']}", 'px')
    one('l2n', 'Shares that carry LYL273 (m)', f"={w['n0']}*{g}^2+{w['n1']}", 'n2'); one('k', 'Cost of late money: a dollar raised costs holders this much more', f"={w['late']}/(1-{w['late']})", 'n3')
    sec('C. New shares after the FDA answer'); r += 1; m.head(ws, r, ['', *ZL])
    pr = [f"{n}!$D${m.sr['prob']}" for n in CASES]
    def tri(k, lab, f, ft='m', why=''):
        nonlocal r; r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 5, why, italic=True)
        for z in range(3): m.put(ws, r, 2+z, '='+f(z), ft); W[f'{k}{z}'] = f'World!${ZC[z]}${r}'
    val = lambda k, z: '('+'+'.join(f'{a}*Val_{n}!${ZC[z]}${VR[k]}' for a, n in zip(pr, CASES))+')'; q = lambda k, z: W[f'{k}{z}']; gz = lambda z: f"(1+Base!$D${m.sr['wacc']}+{(0, I.DW, -I.DW)[z]})"
    tri('A', 'Approved on time: worth of the company with the new money in, all cases', lambda z: val('o_post', z), 'm0'); tri('nb', 'New shares if sold at that worth less fees (m)', lambda z: f"{w['r2']}*{w['N1']}/((1-{w['fee']})*{q('A', z)}-{w['r2']})", 'n2'); tri('n2', 'New shares, by the odds of the two prices (m)', lambda z: f"{w['mkw']}*{w['r2']}/({m.G['price']}*{w['mkr']})+(1-{w['mkw']})*{q('nb', z)}", 'n2'); tri('NA', 'Shares after that (m)', lambda z: f"{w['N1']}+{q('n2', z)}", 'n2')
    tri('pl', 'Refused over the plant: market price a share', lambda z: f"{w['mpl']}*{w['net']}/{w['N1']}", 'px', 'The record of refused companies'); tri('NL', 'Shares after paying for the repair year (m)', lambda z: f"({w['N1']}+{w['pre28']}/({q('pl', z)}*(1-{w['fee']})))*{g}", 'n2'); tri('AL', 'Approved a year late: worth, all cases', lambda z: val('t_post', z), 'm0'); tri('NB', 'Shares after that (m)', lambda z: f"{q('NL', z)}+{w['r2']}*{q('NL', z)}/((1-{w['fee']})*{q('AL', z)}-{w['r2']})", 'n2')
    tri('ref', 'Trial first: worth a share at the record of refused companies', lambda z: f"{w['mref']}*{w['net']}/{w['N1']}/{gz(z)}^0.15", 'px'); tri('N3', 'Shares if the company goes on (m)', lambda z: f"{w['N1']}+{w['r3']}/({w['mref']}*{w['net']}/{w['N1']}*(1-{w['fee']}))", 'n2'); tri('goon', 'Worth a share if it goes on, all cases', lambda z: f"{val('r_post', z)}/{q('N3', z)}", 'px'); tri('carry', 'Goes on? (1 = yes: it is worth more, and the sale is not bigger than the company)', lambda z: f"IF(AND({q('goon', z)}>{q('ref', z)},{w['r3']}<={w['rcap']}*{w['mref']}*{w['net']}),1,0)", 'i')
    m.checks.append(('World: the money can be raised after approval in every reading', '=AND('+','.join(f"{q('A', z)}*(1-{w['fee']})>1.05*{w['r2']},{q('AL', z)}*(1-{w['fee']})>1.05*{w['r2']}" for z in range(3))+')')); ws.column_dimensions['A'].width = 74; ws.column_dimensions['E'].width = 60
    for c in 'BCD': ws.column_dimensions[c].width = 14
    ws.freeze_panes = 'B4'

# ------------------------------------------------------------------ one calculation sheet per case
BL = [('OW', 'Approved on time, head-to-head trial won'), ('OL', 'Approved on time, trial lost'), ('OB', 'The same win, in the hands of a buyer'), ('OC', 'The same loss, in the hands of a buyer'), ('TW', 'Approved a year late, trial won'), ('TL', 'Approved a year late, trial lost'), ('TB', 'Late win, buyer'), ('TC', 'Late loss, buyer'), ('RW', 'Trial needed first, and won')]
BR = [('f', 'Price and cost index, 2026 = 1', 'n2'), ('aft', 'After the head-to-head result? (1 = yes)', 'i'), ('e', 'Patients left by cells made in the body and other rivals', 'p'), ('m3', 'US cell doses, third line or later', 'n0'), ('m2', 'US cell doses, second line', 'n0'), ('r3', 'Climb, third line', 'p'), ('rw', 'Climb after a win', 'p'), ('sh', 'Share of third-line doses', 'p'), ('d3', 'Ronde-cel doses, third line', 'n0'), ('d2', 'Ronde-cel doses, second line', 'n0'), ('d', 'Ronde-cel doses', 'n0'), ('us', 'US sales', 'm'), ('xus', 'Partner income, other countries', 'm'), ('live', 'On sale? (1 = yes)', 'i'), ('cg', 'Plant and doses', 'm'), ('ro', 'Royalties', 'm'), ('sg', 'Selling and overhead', 'm'), ('rd', 'Research', 'm'), ('eb', 'Operating result', 'm'), ('use', 'Tax losses used', 'm'), ('nol', 'Tax losses left', 'm'), ('tx', 'Tax', 'm'), ('wc', 'Money tied up in unpaid bills and stock', 'm'), ('cf', 'Cash flow', 'm'), ('c', 'Cash until the result, new money and loan in', 'm'), ('k', 'Cash flow added up after the result', 'm'), ('lc', 'Helper: cash in the years that count, else a large number', 'm0'), ('lk', 'Helper: added-up cash flow in the years that count, else a large number', 'm0'), ('v0', 'Worth of all later flows, if the board may stop: as used', 'm0'), ('v1', '   rate 2 points higher', 'm0'), ('v2', '   rate 2 points lower', 'm0')]
RB0 = 100; BH = len(BR)+3; RBL = {b: RB0+i*BH for i, (b, _) in enumerate(BL)}; RX = {(b, k): RBL[b]+1+j for b, _ in BL for j, (k, _, _) in enumerate(BR)}; HD = RB0-2
NODE = [('br', 'Money missing before the result', 'm0'), ('ew', 'Worth of later flows after a win', 'm0'), ('el', 'Worth of later flows after a loss, or of a sale', 'm0'), ('more', 'Money missing after a win', 'm0'), ('eqw', 'Shares worth after a win, on the day', 'm0'), ('eql', 'Shares worth after a loss, on the day', 'm0'), ('path', 'Worth at approval if the trial is run to its end', 'm0'), ('quit', 'Worth at approval if the board sells out after one year of sales', 'm0'), ('post', 'WORTH AT APPROVAL, new money in', 'm0'), ('buy', 'What a buyer pays, before new money', 'm0'), ('al', 'A share, going on alone', 'px'), ('bs', 'A share, if a buyer comes', 'px')]
VR = {}; r_ = 5
for t_ in 'ot':
    r_ += 1
    for k_, _, _ in NODE: VR[f'{t_}_{k_}'] = r_; r_ += 1
r_ += 1
for k_ in ('r_need', 'r_after', 'r_worth', 'r_pre', 'r_post', 'r_ps'): VR[k_] = r_; r_ += 1
r_ += 2
FUT = [('weak', 'Weak main data'), ('otb', 'Approved on time, a buyer comes'), ('ota', 'Approved on time, alone'), ('lab', 'Approved a year late, a buyer comes'), ('laa', 'Approved a year late, alone'), ('rct', 'Randomized trial needed first')]
for k_, _ in FUT: VR['q_'+k_] = r_; r_ += 1
for k_ in ('core', 'l2', 'bid', 'pre', 'o1', 'o2', 'val', 'p5', 'p10'): VR[k_] = r_; r_ += 1
r_ += 2
for k_ in ('sumw', 'pwin', 'papp'): VR[k_] = r_; r_ += 1
def case_sheet(si):
    n = CASES[si]; t = f'Val_{n}'
    def f(m, ws):
        m.title(t, f'{n} case: what each outcome is worth', 'US$ millions unless stated. Top: worth on the day of each event, then a share today, at the discount rate used and at two points more and less. Below: nine year-by-year tables. Sales are sales after a yes: no odds are inside them.')
        S = lambda k: f'{n}!$D${m.sr[k]}'; w = W; H = lambda c: f'{c}${HD}'; rg = lambda b, k: f'${A_}${RX[b, k]}:${Z_}${RX[b, k]}'; hd = f'${A_}${HD}:${Z_}${HD}'; con = lambda b, j: f'${"ABCDE"[j]}${RBL[b]}'; rate = lambda z: f"({S('wacc')}+{(0, I.DW, -I.DW)[z]})"; g = lambda z: f'(1+{rate(z)})'
        m.head(ws, HD, ['Year by year', '', '', '', '']+list(YR))
        for b, lab in BL:
            r0 = RBL[b]; late = b[0] == 'T'; rct = b[0] == 'R'; win = b[1] in 'WB'; buy = b[1] in 'BC'; m.sec(ws, r0-1, lab+'. Columns B to E: first year of third-line sales, year of the result, first year of second-line sales, end of the approval year', C0+len(YR)-1)
            s3 = f'={S("yr")}+2' if rct else (I.Y0+late); m.put(ws, r0, 1, 'Dates'); m.put(ws, r0, 2, s3, 'i'); m.put(ws, r0, 3, f'={S("yr")}' if rct else f'=MAX({S("yr")},B{r0})', 'i'); m.put(ws, r0, 4, f'=C{r0}+2', 'i'); m.put(ws, r0, 5, f'=B{r0}-1', 'i'); s3, res, s2, t0 = (f'${c}${r0}' for c in 'BCDE'); R = lambda k: RX[b, k]
            for j, (k, l, ft) in enumerate(BR):
                m.put(ws, R(k), 1, l, bold=k in ('us', 'eb', 'cf'))
                for y in YR:
                    c, p = yc(y), yc(y-1) if y > I.Y0 else None; h = H(c); x = lambda q: f'{c}{R(q)}'
                    if k == 'f': v = f"=(1+{S('inf')})^({h}-2026)"
                    elif k == 'aft': v = f'=IF({h}>{res},1,0)'
                    elif k == 'e': v = f"=(1-{S('er')})^MAX(0,{h}-{S('yi')}+1)"
                    elif k == 'm3': v = f"={S('dose')}*{S('half')}*(1+{S('g3')})^({h}-2026)*{x('e')}"
                    elif k == 'm2': v = f"={S('dose')}*(1-{S('half')})*(1+{S('g2')})^(MIN({h},2031)-2026)*{x('e')}"
                    elif k == 'r3': v = f"=IF({h}<{s3},0,INDEX({w['ra3']},1,MIN({h}-{s3},3)+1))"
                    elif k == 'rw': v = f"=IF({h}<{s2},0,INDEX({w['raw']},1,MIN({h}-{s2},3)+1))" if win else 0
                    elif k == 'sh': a = f"{S('s3')}*{x('r3')}"+('' if win else f"*IF({x('aft')}=1,{S('sl')},1)"); v = f"={S('sw')}*{x('rw')}" if rct else f"={a}+MAX(0,{S('sw')}-{S('s3')})*{x('rw')}"
                    elif k == 'd3': v = f"={x('m3')}*{x('sh')}"
                    elif k == 'd2': v = f"={x('m2')}*{S('sw')}*{x('rw')}"
                    elif k == 'd': v = f"={x('d3')}+{x('d2')}"
                    elif k == 'us': v = f"={x('d')}*{S('px')}*{x('f')}/1000"
                    elif k == 'xus': v = f"=IF({x('rw')}>0,{S('xus')},0)*{x('us')}"
                    elif k == 'live': v = f'=IF({h}>={s3},1,0)'
                    elif k == 'cg': v = f"={x('live')}*{x('f')}*({S('fix')}*(0.5+0.5*{x('e')})+{x('d')}*{S('vc')}/1000)"
                    elif k == 'ro': v = f"={x('us')}*{S('roy')}"
                    elif k == 'sg': v = f"={x('live')}*{x('f')}*(0.5+0.5*{x('e')})*IF({x('aft')}=1,{S('sgw' if win else 'sgl')},{S('sg3')})"+(f"*{S('bsg')}" if buy else '')
                    elif k == 'rd': v = f"={x('f')}*IF({x('aft')}=1,{S('rdw' if win else 'rdl')},{S('rd0')})"
                    elif k == 'eb': v = f"=IF({x('live')}=1,{x('us')}+{x('xus')}-{x('cg')}-{x('ro')}-{x('sg')}-{x('rd')},-{w['pre28' if late else 'run']})"
                    elif k == 'use': v = f"=MIN({(p+str(R('nol'))) if p else '('+S('nol0')+'+'+S('nola')+'*('+s3+'-2029))'}+{S('nola')},{S('noll')}*MAX(0,{x('eb')}))"
                    elif k == 'nol': v = f"={(p+str(R('nol'))) if p else '('+S('nol0')+'+'+S('nola')+'*('+s3+'-2029))'}+{S('nola')}-{x('use')}+MAX(0,-{x('eb')})"
                    elif k == 'tx': v = f"={S('tax')}*(MAX(0,{x('eb')})-{x('use')})"
                    elif k == 'wc': v = f"={S('wc')}*({x('us')}-{p+str(R('us')) if p else 0})"
                    elif k == 'cf': v = f"={x('eb')}-{x('tx')}-{x('wc')}"
                    elif k == 'c':
                        if b not in ('OW', 'TW'): continue
                        st = f"({w['c28']}+{w['r2']}+{w['loan2']})"; q_ = f'IF({h}={t0}+1,{st},{p}{R(k)})' if p else st; D = f"({w['d28']}+{w['loan2']})"; v = f"=IF({h}<={t0},{st},IF({h}>{res},0,{q_}+{x('cf')}+{w['yc']}*MAX(0,{q_})-{w['rl']}*{D}))"
                    elif k == 'k':
                        if b not in ('OW', 'TW', 'RW'): continue
                        v = f"=IF({h}>{res},{p+str(R(k)) if p else 0}+{x('cf')},0)"
                    elif k in ('lc', 'lk'):
                        if b not in ('OW', 'TW'): continue
                        v = f"=IF(AND({h}>{t0},{h}<={res}),{x('c')},999999)" if k == 'lc' else f"=IF({h}>{res},{x('k')},999999)"
                    else:
                        z = int(k[1]); nx = f'{yc(y+1)}{R(k)}' if y < I.YN else f"(MAX(0,{x('cf')}+{x('wc')})*(1-{S('tail')})/({rate(z)}+{S('tail')}))"; v = f'=IF({h}>{res},MAX(0,{x("cf")}/{g(z)}^0.5+{nx}/{g(z)}),0)'
                    m.put(ws, R(k), C0+y-I.Y0, v, ft, bold=k in ('us', 'eb', 'cf'))
        m.head(ws, 4, ['', *ZL])
        C = lambda k, z: f'{ZC[z]}{VR[k]}'
        def tri(k, lab, fn, ft='m0', bold=False, note=''):
            m.put(ws, VR[k], 1, lab, bold=bold); m.put(ws, VR[k], 6, note, italic=True)
            for z in range(3): m.put(ws, VR[k], 2+z, '='+fn(z), ft, bold=bold)
        for q, (bw, bl, bb, bc), lab in (('o', ('OW', 'OL', 'OB', 'OC'), 'APPROVED ON TIME, end of 2028'), ('t', ('TW', 'TL', 'TB', 'TC'), 'REFUSED OVER THE PLANT, approved at the end of 2029')):
            m.sec(ws, VR[f'{q}_br']-1, lab, 8); res, t0 = f'$C${RBL[bw]}', f'$E${RBL[bw]}'; D = f"({w['d28']}+{w['loan2']})"; low = f"MIN({rg(bw, 'lc')})"; cr = f"SUMPRODUCT(({hd}={res})*{rg(bw, 'c')})"; at = lambda b, z: f"SUMPRODUCT(({hd}={res}+1)*{rg(b, f'v{z}')})"; sal = f"SUMPRODUCT(({hd}={res})*{rg(bl, 'us')})*{w['salex']}*{w['salep']}"; d = lambda z: f'{g(z)}^({res}-{t0})'; cw = lambda z: f"({cr}+{C(q+'_br', z)})"
            fn = {'br': lambda z: f"MAX(0,{w['minc']}-{low})", 'ew': lambda z: f"MAX({at(bw, z)},{sal})", 'el': lambda z: f"MAX((1-{S('wd')})*{at(bl, z)},{sal})", 'more': lambda z: f"MAX(0,{w['minc']}-MIN(0,{cw(z)}-{D}+MIN({rg(bw, 'lk')})))",
                'eqw': lambda z: f"MAX(0,{cw(z)}-{D}+{C(q+'_ew', z)}-{w['k']}*{C(q+'_more', z)})", 'eql': lambda z: f"MAX(0,{cw(z)}-{D}+{C(q+'_el', z)})", 'path': lambda z: f"({S('ph')}*{C(q+'_eqw', z)}+(1-{S('ph')})*{C(q+'_eql', z)})/{d(z)}-{C(q+'_br', z)}*(1+{w['k']})", 'quit': lambda z: f"MAX(0,SUMPRODUCT(({hd}={t0}+1)*{rg(bw, 'c')})-{D}+{w['salep']}*{w['cheap']})/{g(z)}", 'post': lambda z: f"MAX(0,{C(q+'_path', z)},{C(q+'_quit', z)})",
                'buy': lambda z: f"SUMPRODUCT(({hd}>{t0})*({hd}<={res})*{rg(bb, 'cf')}/{g(z)}^({hd}-{t0}-0.5))+({S('ph')}*{at(bb, z)}+(1-{S('ph')})*(1-{S('wd')})*{at(bc, z)})/{d(z)}+{w['c28']}-{w['d28']}", 'al': lambda z: f"{C(q+'_post', z)}/{w[('NA' if q == 'o' else 'NB')+str(z)]}", 'bs': lambda z: f"MAX({C(q+'_buy', z)}/{w['N1'] if q == 'o' else w['NL'+str(z)]},{C(q+'_al', z)})"}
            for k, l, ft in NODE: tri(f'{q}_{k}', l, fn[k], ft, k in ('post', 'al'))
        m.sec(ws, VR['r_need']-1, 'THE FDA WANTS THE RANDOMIZED TRIAL FIRST', 8); res = f'$C${RBL["RW"]}'; yrs = f'({res}-2028)'; cost = f"({w['run']}+{w['rl']}*{w['d28']})"
        tri('r_need', 'Money missing even after new shares', lambda z: f"MAX(0,{cost}*{yrs}+{w['minc']}-{w['c28']}-{w['r3']})"); tri('r_after', 'Worth of all flows after a win, on the day', lambda z: f"SUMPRODUCT(({hd}={res}+1)*{rg('RW', f'v{z}')})"); tri('r_worth', 'The same at the end of 2028, times the odds of a win', lambda z: f"{S('ph')}*MAX(0,{C('r_after', z)}-{w['k']}*MAX(0,-MIN(0,MIN({rg('RW', 'k')}))))/{g(z)}^{yrs}"); tri('r_pre', 'Cost of waiting, at the end of 2028', lambda z: f"SUMPRODUCT(({hd}<={res})*{cost}/{g(z)}^({hd}-2028.5))"); tri('r_post', 'WORTH, new money in', lambda z: f"MAX(0,{w['c28']}-{w['d28']}+{w['r3']}-{C('r_pre', z)}+{C('r_worth', z)}-{w['k']}*{C('r_need', z)})", bold=True); tri('r_ps', 'A share', lambda z: f"IF({w[f'carry{z}']}=1,{C('r_post', z)}/{w[f'N3{z}']},{w[f'ref{z}']})", 'px', True)
        m.sec(ws, VR['q_weak']-2, 'A SHARE TODAY', 8); m.head(ws, VR['q_weak']-1, ['Outcome', *ZL, 'Chance']); T = {'weak': .52, 'otb': 2.02, 'ota': 2.02, 'lab': 3.02, 'laa': 3.02, 'rct': 2.02}
        on = {'weak': lambda z: w['weak'], 'otb': lambda z: C('o_bs', z), 'ota': lambda z: C('o_al', z), 'lab': lambda z: C('t_bs', z), 'laa': lambda z: C('t_al', z), 'rct': lambda z: C('r_ps', z)}; ch = {'weak': f"1-{S('pd')}", 'otb': f"{S('pd')}*{S('pok')}*{S('pb')}", 'ota': f"{S('pd')}*{S('pok')}*(1-{S('pb')})", 'lab': f"{S('pd')}*{S('ppl')}*{S('pb')}", 'laa': f"{S('pd')}*{S('ppl')}*(1-{S('pb')})", 'rct': f"{S('pd')}*{S('prt')}"}
        for k, lab in FUT: tri('q_'+k, lab, lambda z, k=k: f"{on[k](z)}/{g(z)}^{T[k]}", 'px'); m.put(ws, VR['q_'+k], 5, '='+ch[k], 'p1')
        a, b = VR['q_weak'], VR['q_rct']; er = f'$E${a}:$E${b}'
        tri('core', 'Ronde-cel and cash, by the odds', lambda z: f"SUMPRODUCT({er},{ZC[z]}{a}:{ZC[z]}{b})", 'px'); m.put(ws, VR['core'], 5, f'=SUM({er})', 'p1'); tri('l2', 'LYL273, the colon cancer drug', lambda z: f"{S('l273')}/{w['l2n']}", 'px'); bp = f"({w['bidp']}*{w['td']})"; tri('bid', 'Buyer before the main data: chance times price', lambda z: f"{bp}*{w['bidx']}*({C('core', z)}+{C('l2', z)})", 'px'); tri('pre', 'Before options', lambda z: f"(1-{bp})*({C('core', z)}+{C('l2', z)})+{C('bid', z)}", 'px')
        o = int(m.named['opt_n'].split('$')[2].split(':')[0]); on_, ok = (lambda j: f'Shares!$B${o+j}'), (lambda j: f'Shares!$C${o+j}')
        step = lambda p, j, z: f"IF({p}>{ok(j)},({p}*{w['n0']}+{on_(j)}*{ok(j)})/({w['n0']}+{on_(j)}),{p})"
        tri('o1', 'After the few options at $11.07', lambda z: step(C('pre', z), 0, z), 'px'); tri('o2', 'After the options at $20.96', lambda z: step(C('o1', z), 1, z), 'px'); tri('val', 'VALUE PER SHARE, after all options', lambda z: step(C('o2', z), 2, z), 'px', True)
        cash_ = lambda k: '1' if k in ('weak', 'otb', 'lab') else '0'
        for k, Y in (('p5', 5.02), ('p10', 10.02)):
            tri(k, f"Share price at the end of {2031 if k == 'p5' else 2036}: money paid out earns 7%, the rest the discount rate", lambda z, Y=Y: '('+'+'.join(f"$E${VR['q_'+q]}*{C('q_'+q, z)}*"+(f'{g(z)}^{T[q]}*1.07^({Y}-{T[q]})' if q in ('weak', 'otb', 'lab') else f"IF({w[f'carry{z}']}=1,{g(z)}^{Y},{g(z)}^{T[q]}*1.07^({Y}-{T[q]}))" if q == 'rct' else f'{g(z)}^{Y}') for q, _ in FUT)+f")*{C('val', z)}/{C('core', z)}", 'px')
        m.put(ws, VR['sumw'], 1, 'Odds of all outcomes add up to'); m.put(ws, VR['sumw'], 2, f"=E{VR['core']}", 'p1'); m.put(ws, VR['papp'], 1, 'Chance of a first approval by the end of 2029'); m.put(ws, VR['papp'], 2, f"={S('pd')}*({S('pok')}+{S('ppl')})", 'p1'); m.put(ws, VR['pwin'], 1, 'Chance that the head-to-head trial wins, if it is run'); m.put(ws, VR['pwin'], 2, f"={S('ph')}", 'p1')
        ws.column_dimensions['A'].width = 66
        for c in 'BCDE': ws.column_dimensions[c].width = 13
        for y in YR: ws.column_dimensions[yc(y)].width = 10
        ws.freeze_panes = 'B5'; b_ = RR['cases'][si]
        m.checks += [(f'{n}: odds of all outcomes add up to one', f"=ABS({t}!E{VR['core']}-1)<0.000001"), (f'{n}: value equals the scenario value', f"=ABS({t}!B{VR['val']}-{m.val(n, 'val')})<0.0001"), (f'{n}: plain Python gives the same value', f"=ABS({t}!B{VR['val']}-{b_['val']:.8f})<0.0005"), (f'{n}: and the same share price in 2031', f"=ABS({t}!B{VR['p5']}-{b_['p5']:.8f})<0.0005"), (f'{n}: approval is worth at least as much alone as nothing, and a buyer never pays less', f"=AND({t}!B{VR['o_al']}>=0,{t}!B{VR['o_bs']}>={t}!B{VR['o_al']})"), (f'{n}: a head-to-head win is worth at least as much as a loss', f"=AND({t}!B{VR['o_eqw']}>={t}!B{VR['o_eql']},{t}!B{VR['t_eqw']}>={t}!B{VR['t_eql']})")]
    return f

# ------------------------------------------------------------------ statements, weighted by the odds
FLOW = [('rev_us_d', 'us'), ('rev_xus_d', 'xus'), ('cost_cg', 'cg'), ('cost_ro', 'ro'), ('cost_sg', 'sg'), ('cost_rd', 'rd'), ('cost_idle', None), ('x_doses', 'd')]
def hook(m, ws):
    world(m, ws); pos, col = m.pos, m.col; fq = lambda i: L(col['fq', i]); lastA = L(col['aq', m.ppy-1]); m.X = {}
    for n in CASES:
        s = m.sheets[n]; t = f'Val_{n}'; S = lambda k: f"$D${m.sr[k]}"; w = W; hd = lambda y: 2026+y
        qo, ql, qr = f"{S('pd')}*{S('pok')}", f"{S('pd')}*{S('ppl')}", f"{S('pd')}*{S('prt')}"; col_ = lambda y: yc(2026+y)
        def alive(b, y): return f"({t}!{col_(y)}{RX[b, 'v0']}>0)*1"
        def wt(y):       # weight of each table in that year: outcomes still running, as if no buyer took the company
            Y = 2026+y; stay = lambda q: f"IF({t}!$B${VR[q+'_path']}>{t}!$B${VR[q+'_quit']},1,0)"; o = {}
            for q, p, a, b in (('o', qo, 'OW', 'OL'), ('t', ql, 'TW', 'TL')):
                res = f'{t}!$C${RBL[a]}'; t0 = f'{t}!$E${RBL[a]}'; first = f'IF({Y}<={t0}+1,1,{stay(q)})'
                o[a] = f"{p}*{first}*IF({Y}<={res},1,{S('ph')}*{alive(a, y)})"; o[b] = f"{p}*{first}*IF({Y}<={res},0,(1-{S('ph')})*(1-{S('wd')})*{alive(b, y)})"
            res = f'{t}!$C${RBL["RW"]}'; o['RW'] = f"{qr}*{w['carry0']}*({t}!$B${VR['r_post']}>0)*IF({Y}<={res},1,{S('ph')}*{alive('RW', y)})"; return o
        for y in range(m.Y):
            cc = col['fy', y]; put = lambda k, f, ft='m': m.put(s, pos[k], cc, f, ft)
            if y < 3:
                put('rev_us_d', 0); put('rev_xus_d', 0); [put(k, 0) for k in ('cost_cg', 'cost_ro', 'x_doses')]; g_ = {0: '9.3', 1: '40', 2: f"60*{S('pd')}"}[y]; tot = {0: '35+0', 1: f"{w['s27a']}+{w['s27b']}*{S('pd')}", 2: f"{w['s28']}*{S('pd')}"}[y]
                put('cost_sg', '='+g_); put('cost_rd', f'={tot}-{g_}'); put('cost_idle', 0)
            else:
                o = wt(y)
                for k, a in FLOW:
                    if a: put(k, '='+('0.001+' if k == 'rev_us_d' else '')+'+'.join(f"({q})*{t}!{col_(y)}{RX[b, a]}*{t}!{col_(y)}{RX[b, 'live']}" for b, q in o.items()), 'n0' if a == 'd' else 'm')
                put('cost_idle', '='+'+'.join(f"-({q})*(1-{t}!{col_(y)}{RX[b, 'live']})*{t}!{col_(y)}{RX[b, 'eb']}" for b, q in o.items()))
            Y = 2026+y; need = '+'.join(f"{p}*IF({t}!$B${VR[q+'_path']}>{t}!$B${VR[q+'_quit']},1,0)*(({Y}={t}!$C${RBL[a]})*{t}!$B${VR[q+'_br']}+({Y}={t}!$C${RBL[a]}+1)*{S('ph')}*{t}!$B${VR[q+'_more']})" for q, p, a in (('o', qo, 'OW'), ('t', ql, 'TW')))
            put('eq_raise', {0: 76, 1: f"={w['r1']}*{S('pd')}", 2: f"={w['r2']}*{qo}"}.get(y) or '='+(f"({w['pre28']}+{w['r2']})*{ql}+{w['r3']}*{qr}*{w['carry0']}*({t}!$B${VR['r_post']}>0)+" if y == 3 else '')+need)
            put('draw_loan', {0: f"={w['loan0']}", 1: f"={w['loan1']}*{S('pd')}", 2: f"={w['loan2']}*{qo}", 3: f"={w['loan2']}*{ql}"}.get(y, 0)); put('repay_loan', {1: f"={w['loan0']}*(1-{S('pd')})", 4: f"=IF(AND({t}!$B${VR['o_path']}<={t}!$B${VR['o_quit']},{t}!$B${VR['t_path']}<={t}!$B${VR['t_quit']}),{L(col['fy', 3])}{pos['debt_loan']},0)"}.get(y, 0) if y != 6 else f"={L(col['fy', 5])}{pos['debt_loan']}")
        for k, a in (('w_us', 'us'), ('w_eb', 'eb'), ('w_cf', 'cf'), ('w_d', 'd'), ('w_d2', 'd2')):
            for y in range(m.Y): m.put(s, pos[k], col['fy', y], 0 if y < 3 else f"={t}!{col_(y)}{RX['OW', a]}", 'n0' if a in ('d', 'd2') else 'm')
        for y in range(m.Y): m.put(s, pos['l_us'], col['fy', y], 0 if y < 3 else f"={t}!{col_(y)}{RX['OL', 'us']}", 'm')
        per = [('fq', i) for i in range(m.nq)]+[('fy', y) for y in range(3, m.Y)]
        def flow(k, f):
            for kd, i in per: m.put(s, pos[k], col[kd, i], f'=({f(m.qfy[i])})/{fq(i)}$7' if kd == 'fq' else f'={f(i)}', 'm')
        flow('sbc', lambda y: {0: '4.5', 1: '18', 2: '18'}.get(y) or f"12*({L(col['fy', y])}{pos['x_doses']}>0)")
        def tax(y): return '0' if y < 3 else '+'.join(f"({q})*{t}!{col_(y)}{RX[b, 'tx']}" for b, q in wt(y).items())
        flow('tax', tax); flow('nol_use', lambda y: '0' if y < 3 else '+'.join(f"({q})*{t}!{col_(y)}{RX[b, 'use']}" for b, q in wt(y).items()))
        sh = {0: w['n0'], 1: f"({w['nm']}+{w['n1']}*{S('pd')})*(1+{w['staff']})^0.5", 2: f"{w['N1']}+{w['n20']}*{qo}"}
        for kd, i in per:
            y = m.qfy[i] if kd == 'fq' else i; cc = col[kd, i]
            if kd == 'fq': j = (i-m.stub) % m.ppy+1; v = '='+sh[0] if y == 0 else f'=({sh[y-1]})+(({sh[y]})-({sh[y-1]}))*{j}/{m.ppy}'
            elif y == 3: v = f"={sh[2]}+(({w['NB0']}-{w['N1']})*{ql}+({w['N30']}-{w['N1']})*{qr}*{w['carry0']}*({t}!$B${VR['r_post']}>0))"
            else: v = f"={L(col['fy', y-1])}{pos['sh']}*(1+0.01)+{L(cc)}{pos['eq_raise']}/{L(cc)}{pos['px']}"
            m.put(s, pos['sh'], cc, v, '#,##0.0')
        for k in ('inv', 'ap', 'oca', 'ocl', 'cl'):
            for kd, i in per: m.put(s, pos[k], col[kd, i], f'={lastA}{pos[k]}', 'm')
        for kd, i in per: m.put(s, pos['ar'], col[kd, i], f'={lastA}{pos["ar"]}' if kd == 'fq' else f"={lastA}{pos['ar']}+{S('wc')}*{L(col['fy', i])}{pos['rev']}", 'm')
        for k in ('ar', 'inv', 'oca', 'ap', 'cl', 'ocl'): m.put(s, pos[k+'_p'], 1, 'Held at the last amount' if k != 'ar' else 'Working capital: a share of sales'); [m.put(s, pos[k+'_p'], col[kd, i], None) for kd, i in per]
        A = m.A[n]; rr = lambda k: int(A[k].split('$')[-1])
        for k, y, a in (('5', 5, 'p5'), ('10', 10, 'p10')):
            fy = L(col['fy', y]); m.put(s, rr('p'+k), 4, f"=MAX(0.01,{t}!B{VR[a]})", 'px'); m.put(s, rr('p'+k), 5, f'Average of all outcomes, from the {t} tab', italic=True); m.put(s, rr('e'+k), 1, f'Year-{k} business value implied by that price (shown only)'); m.put(s, rr('e'+k), 4, f"=D{rr('p'+k)}*{fy}{pos['sh']}-{fy}{pos['cash']}+{fy}{pos['debt']}", 'm'); m.put(s, rr('e'+k), 5, '')
        s.row_dimensions.group(9, 8+len(m.c['scalars']), outline_level=1, hidden=True); s.sheet_properties.outlinePr.summaryBelow = False
        m.put(s, 2, 1, m.c['case_story'][n]+'  [Rows 9 to %d hold the constants and are folded: click + at the left edge. Statements are the average of all outcomes, weighted by their odds, as if no buyer came.]' % (8+len(m.c['scalars'])))
        m.checks += [(f'{n}: the engine did not have to add shares on its own', f"=SUM({n}!{L(col['fy', 0])}{pos['raise_x']}:{L(col['fy', m.Y-1])}{pos['raise_x']})<0.01"), (f'{n}: weighted cash never falls below zero', f"=MIN({n}!{L(col['fy', 0])}{pos['cash']}:{L(col['fy', m.Y-1])}{pos['cash']})>=0")]

SX = ('_be', '', '_bu', '_w'); XK = []
def parts(m, ws):
    m.title('Parts', 'Value by outcome', 'US$ per share unless stated. Each number comes from the Val tabs. In the last column each case counts by its own weight and its own chance of that outcome, so the outcomes add up to the weighted value.'); r = 3; Wt = [f"{n}!$D${m.sr['prob']}" for n in CASES]; V = VR
    def sec(t): nonlocal r; r += 2; m.sec(ws, r, t, 6); r += 1; m.head(ws, r, ['', *CASES, 'Weighted', 'Note'])
    def ln(k, lab, f, fmt='px', w='avg', bold=False, note=''):
        nonlocal r; r += 1; m.put(ws, r, 1, lab, bold=bold); [m.put(ws, r, 2+j, f(n), fmt, bold=bold) for j, n in enumerate(CASES)]; m.put(ws, r, 6, note, italic=True)
        if w == 'avg': m.put(ws, r, 5, '='+'+'.join(f'{a}*{c}{r}' for a, c in zip(Wt, 'BCD')), fmt, bold=bold)
        elif w: q = m.X[w].split('$')[-1]; m.put(ws, r, 5, '=('+'+'.join(f'{a}*{c}{q}*{c}{r}' for a, c in zip(Wt, 'BCD'))+f')/E{q}', fmt, bold=bold)
        for j, c in enumerate(SX):
            if j < 3 or w: m.X[k+c] = f'Parts!${"BCDE"[j]}${r}'
    v = lambda k, c='B': (lambda n: f'=Val_{n}!${c}${V[k]}'); S = lambda n, k: f"{n}!$D${m.sr[k]}"
    sec('A. Odds'); [ln('p_'+k, lab, v('q_'+k, 'E'), 'p1') for k, lab in FUT]; ln('papp', 'First approval by the end of 2029', v('papp'), 'p1', bold=True); ln('ph', 'Head-to-head trial wins, if it is run to its end', v('pwin'), 'p1', bold=True); ln('pboth', 'Approved on time and then a head-to-head win', lambda n: f"={S(n, 'pd')}*{S(n, 'pok')}*{S(n, 'ph')}", 'p1')
    sec('B. Worth today, by outcome'); [ln('v_'+k, lab, v('q_'+k), 'px', 'p_'+k) for k, lab in FUT]; ln('l2', 'LYL273', v('l2')); ln('core', 'Ronde-cel and cash, by the odds', v('core')); ln('bid', 'Buyer before the main data', v('bid'), note='3% a year at 1.65 times each case\'s own worth, for half a year. On its own line, as the house rule asks'); ln('val', 'VALUE PER SHARE, after options', v('val'), bold=True)
    m.checks.append(('Outcomes by their overall odds add up to the weighted value before options and bids', '=ABS('+'+'.join(f"{m.X[f'p_{k}_w']}*{m.X[f'v_{k}_w']}" for k, _ in FUT)+f"-{m.X['core_w']})<0.00001"))
    sec('C. On the day'); ln('o_al', 'Approved on time, alone: a share', v('o_al')); ln('o_bs', 'Approved on time, buyer: a share', v('o_bs')); ln('o_buy', 'What that buyer pays ($m)', v('o_buy'), 'm0', None, note='Below zero in bear: nobody would buy it for its sales. The board then sells out after a year'); ln('o_eqw', 'Head-to-head win: all shares worth ($m)', v('o_eqw'), 'm0', None); ln('o_eql', 'Head-to-head loss: all shares worth ($m)', v('o_eql'), 'm0', None); ln('o_br', 'Money missing before that result ($m)', v('o_br'), 'm0', None); ln('o_more', 'Money missing after a win ($m)', v('o_more'), 'm0', None); ln('r_ps', 'Trial first: a share', v('r_ps')); ln('r_day', 'Year of the head-to-head result', lambda n: '='+S(n, 'yr'), 'i', None)
    sec('D. Business after a head-to-head win, approved on time'); at = lambda k, y, b='OW': (lambda n: f'=Val_{n}!{yc(y)}{RX[b, k]}')
    for y in (2029, 2030, 2032, 2034, 2036): ln(f'us{y}', f'US sales in {y} ($m)', at('us', y), 'm0', None)
    ln('d34', 'Doses in 2034', at('d', 2034), 'n0', None); ln('m34', 'US cell doses for this lymphoma in 2034, all makers', lambda n: f"=Val_{n}!{yc(2034)}{RX['OW', 'm3']}+Val_{n}!{yc(2034)}{RX['OW', 'm2']}", 'n0', None); ln('m29', 'The same in 2029', lambda n: f"=Val_{n}!{yc(2029)}{RX['OW', 'm3']}+Val_{n}!{yc(2029)}{RX['OW', 'm2']}", 'n0', None); ln('s34', 'Ronde-cel share of them', lambda n: f"=Val_{n}!{yc(2034)}{RX['OW', 'd']}/(Val_{n}!{yc(2034)}{RX['OW', 'm3']}+Val_{n}!{yc(2034)}{RX['OW', 'm2']})", 'p', None)
    ln('cd34', 'Cost of a dose in 2034, all in ($ thousand)', lambda n: f"=1000*Val_{n}!{yc(2034)}{RX['OW', 'cg']}/Val_{n}!{yc(2034)}{RX['OW', 'd']}", 'm0', None); ln('gm34', 'Gross margin after royalties in 2034', lambda n: f"=1-(Val_{n}!{yc(2034)}{RX['OW', 'cg']}+Val_{n}!{yc(2034)}{RX['OW', 'ro']})/Val_{n}!{yc(2034)}{RX['OW', 'us']}", 'p', None); ln('eb34', 'Operating result in 2034 ($m)', at('eb', 2034), 'm0', None); ln('eb30', 'Operating result in 2030 ($m)', at('eb', 2030), 'm0', None); ln('cd30', 'Cost of a dose in 2030, third line only ($ thousand)', lambda n: f"=1000*Val_{n}!{yc(2030)}{RX['OW', 'cg']}/Val_{n}!{yc(2030)}{RX['OW', 'd']}", 'm0', None); ln('pk', 'Best year of US sales ($m)', lambda n: f"=MAX(Val_{n}!{A_}{RX['OW', 'us']}:{Z_}{RX['OW', 'us']})", 'm0', None)
    sec('E. After a head-to-head loss'); ln('lus32', 'US sales in 2032 ($m)', at('us', 2032, 'OL'), 'm0', None); ln('leb32', 'Operating result in 2032 ($m)', at('eb', 2032, 'OL'), 'm0', None)
    r += 2; m.sec(ws, r, 'F. How far apart the outcomes are (every end point, typed in from independent_check.py)', 6)
    for k, lab, x in (('d_half', 'Worth less than half of today\'s price', 'half'), ('d_up', 'Worth more than today\'s price', 'up'), ('d_dbl', 'Worth more than twice today\'s price', 'dbl'), ('d_nil', 'Worth less than $1', 'nil')): r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 5, RR[x], 'p1', BLUE); m.X[k] = f'Parts!$E${r}'
    ws.column_dimensions['A'].width = 66; ws.column_dimensions['F'].width = 70
    for c in 'BCDE': ws.column_dimensions[c].width = 13
    ws.freeze_panes = 'B4'

EVN = [('data', 'Main data good, mid-2027'), ('weak', 'Main data weak'), ('yes', 'FDA says yes, end of 2028'), ('no', 'FDA does not say yes: both kinds of refusal together'), ('plant', '   refused over the plant'), ('trial', '   wants the randomized trial first'), ('win', 'Head-to-head trial won, no buyer before it'), ('lose', 'Head-to-head trial lost, no buyer before it')]
def events(m, ws):
    m.title('Events', 'What each result would do to my buying range', 'US$ per share on the day after the event. Typed in from independent_check.py. Each case counts by its own chance of the event.'); r = 4; m.head(ws, r, ['Event', 'Chance from today', 'Years from today', 'Start buying, from', 'Start buying, up to', 'Fair value'])
    for k, lab in EVN:
        r += 1; a = RR['after'][k]; m.put(ws, r, 1, lab, bold=True)
        for j, (v, f, x) in enumerate(((a['chance'], 'p1', 'c'), (a['t'], 'n1' if 'n1' in F else 'n2', 't'), (a['start'][0], 'px', 'l'), (a['start'][2], 'px', 'h'), (a['mid'], 'px', 'm'))): m.put(ws, r, 2+j, v, f, BLUE); m.X[f'e_{k}_{x}'] = f'Events!${"BCDEF"[j]}${r}'
    m.put(ws, r+2, 1, 'The last two rows leave out the outcomes where a buyer came first, the main data were weak, or the board had already sold out. So they add up to about half.', italic=True); ws.column_dimensions['A'].width = 52
    for c in 'BCDEF': ws.column_dimensions[c].width = 18

T_ = 'companies/'
LATER = [('Brukinsa', .366, 'Bull', 'Beat the leader head to head. Pill'), ('Calquence', .303, 'Bull', 'Pill'), ('Jaypirca', .054, 'Bear', 'Pill'), ('Ojjaara', .136, 'Base', 'Pill'), ('Doptelet', .145, 'Base', 'Pill'), ('Sarclisa', .047, 'Bear', 'Infusion'), ('Inrebic', .017, 'Bear', 'Pill'), ('Vonjo', .020, 'Bear', 'Pill')]
CELLS = [('Breyanzi, five years after Yescarta', 359/(359+114), 'Bull', 'Share of the two US sales in 3Q26'), ('Carvykti, a year after Abecma', 1900/(1900+427), 'Bull', 'Share of the two in 2025'), ('Tecartus', None, 'Bear', '344 in 2025, falling. Small cancers'), ('Aucatzyl', None, 'Bear', 'About 160 guided for 2026, second year')]
FIRST = [('Yes the first time', 14, 'Casgevy, Lyfgenia, Amtagvi, Lenmeldy, Beqvez, Tecelra, Aucatzyl, Kebilidi, Symvess, Papzimeos, Waskyra, Otarmeni, Voceryq, anito-cel'), ('Refused over the plant', 3, 'Kresladi, tab-cel, UX111'), ('Refused over the data', 3, 'Deramiocel, RP1, RGX-121')]
def odds(m, ws):
    m.title('Odds', 'Where the odds come from', 'Lists with a stated rule, losers in. Lists marked "companies/..." were built and checked for other companies in this project.'); r = 4; X = m.X
    m.head(ws, r, ['A. First FDA answers on new cell and gene drugs tested without a control, January 2023 to December 2026 (companies/KYTX, Odds tab)', 'Number', 'Share', 'I use', 'Names']); a = r+1
    for j, (lab, x, nm) in enumerate(FIRST): r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 2, x, 'i', BLUE); m.put(ws, r, 3, f'=B{r}/SUM(B${a}:B${a+2})', 'p'); m.put(ws, r, 4, f"=Base!$D${m.sr[('pok', 'ppl', 'prt')[j]]}", 'p'); m.put(ws, r, 5, nm); X[f'fr{j}'] = f'Odds!$C${r}'
    for t in ('Up: 10 of 10 filings of blood cancer cells were approved to 2023 (NEWDIGS). Zenddmya, 22 December 2026: accelerated, one arm, 117 patients, with two approved cells for the same cancer.', 'Down: FDA leaders wrote in December 2025 that randomized trials "should generally form the basis of initial approval for new CAR T-cell therapies when feasible and ethical". Third-line lymphoma has approved cells. One-arm trials "may remain appropriate" in heavily treated patients.', 'Up: the randomized trial is already running, which the FDA wants for an accelerated approval. Net: "trial first" gets three points more than the list, two from yes and one from the plant.'): r += 1; m.put(ws, r, 1, t, italic=True)
    r += 2; m.head(ws, r, ['B. Head-to-head trial against approved cells', 'Share won', '', 'I use', 'Source']); 
    for lab, x, so in (('Randomized cancer trials built to show a better result, 791 trials', .53, 'https://jamanetwork.com/journals/jamaoncology/articlepdf/2834980/jamaoncology_sherry_2025_oi_250016_1752269265.39461.pdf (search summary)'), ('Bowel and stomach cancer, 193 trials', 69/193, 'https://pmc.ncbi.nlm.nih.gov/articles/PMC6512293 (search summary)'), ('Cells against chemotherapy in blood cancer, five trials', .8, 'companies/ALLO, Odds tab')): r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 2, x, 'p', BLUE); m.put(ws, r, 5, so)
    r += 1; m.put(ws, r, 1, 'My odds, weighted by case', bold=True); m.put(ws, r, 4, '='+X['ph_w'], 'p', bold=True)
    r += 1; m.head(ws, r+1, ['Without growth at 12 months', 'Ronde-cel', 'Breyanzi', 'Yescarta', 'Note']); r += 1
    for lab, x, nt in (('Third line or later', (.64, .44, .44), 'Older trials, about three prior treatments against two'), ('Second line', (.63, .631, None), '40 patients, 86% hard to treat, against 92 patients, 73% hard to treat. The rival figure is from TRANSFORM, https://pmc.ncbi.nlm.nih.gov/articles/PMC10646768')): r += 1; m.put(ws, r, 1, lab); [m.put(ws, r, 2+j, z, 'p', BLUE) for j, z in enumerate(x) if z is not None]; m.put(ws, r, 5, nt)
    r += 2; m.head(ws, r, ['C. Later drugs in a class someone else opened', 'Share of the class', 'Case', '', 'Note']); a = r+1
    for x in LATER+CELLS: r += 1; m.put(ws, r, 1, x[0]); m.put(ws, r, 2, x[1], 'p', BLUE) if x[1] is not None else None; m.put(ws, r, 3, x[2]); m.put(ws, r, 5, x[3])
    b = r; r += 1; m.put(ws, r, 1, 'Pills and infusions: companies/KROS, SecondDrugs tab. Cells: companies/IMTX, Launches tab, and row 3 of the sales table in data/research.md', italic=True); r += 1; m.head(ws, r, ['', *CASES]); r += 1; m.put(ws, r, 1, 'Share of the 12 names'); [m.put(ws, r, 2+j, f'=COUNTIF($C${a}:$C${b},"{n}")/COUNTA($C${a}:$C${b})', 'p') for j, n in enumerate(CASES)]; X['ls_bull'] = f'Odds!$D${r}'; X['ls_bear'] = f'Odds!$B${r}'; r += 1; m.put(ws, r, 1, 'Weight I use', bold=True); [m.put(ws, r, 2+j, f"={n}!$D${m.sr['prob']}", 'p', bold=True) for j, n in enumerate(CASES)]
    for t in ('The 76% of Breyanzi is a share of a pair, not of a wide field. Bull is below the list: all four winners had a large owner or partner, three had already won a randomized trial, and Lyell sells alone from one plant. The odds of that trial are counted apart, so they are not used a second time here.', 'Bear is below the list too: the names there include drugs that lost or never ran such a trial. That risk also sits in the trial odds.'): r += 1; m.put(ws, r, 1, t, italic=True)
    r += 2; m.head(ws, r, ['D. What changes the signal (one input at a time, all cases together)', 'Watch by price from', 'Start buying from', 'Fair value equals the price at', 'Mine', 'An FDA yes lifts the range to the price from'])
    for k, x in RR['flips'].items():
        r += 1; m.put(ws, r, 1, x['label']); f = 'p' if k in ('bull', 'pok') else '+0%;-0%;0%' if k == 'ph' else '0.00"x"'
        for c, z in ((2, 'watch'), (3, 'start'), (4, 'fair')): m.put(ws, r, c, x[z] if x[z] is not None else 'cannot', f, BLUE); X[f'fl_{k}_{z}'] = f'Odds!${L(c)}${r}'
        m.put(ws, r, 5, x['mine'], f); m.put(ws, r, 6, x['event'] if x['event'] is not None else 'cannot', f, BLUE); X[f'fl_{k}_event'] = f'Odds!$F${r}'
    r += 2; m.head(ws, r, ['E. Stricter test: four groups drawn apart, 81 mixes', 'US$']); st = RR['strict']
    for k, lab, v in (('st_w', 'Weighted value', st['v']), ('st_l', 'Start buying, from', st['start'][0]), ('st_h', 'Start buying, up to', st['start'][2]), ('st_m', 'Buy more, from', st['more'][0])): r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 2, v, 'px', BLUE); X[k] = f'Odds!$B${r}'
    m.put(ws, r+1, 1, 'Groups: share with trial odds and date; patients with rival drugs; price, costs and partner income; LYL273. Sections D and E are typed in from independent_check.py.', italic=True); ws.column_dimensions['A'].width = 84; ws.column_dimensions['E'].width = 90; ws.column_dimensions['F'].width = 24
    for c in 'BCD': ws.column_dimensions[c].width = 20

DEALS = [('Kite (Yescarta)', 'Gilead, 2017', 11900, 'Trial won, approval near', 'High'), ('Juno (later Breyanzi)', 'Celgene, 2018', 9000, 'Main trial running', 'High, before the result'), ('Arcellx (Zenddmya)', 'Gilead, 2026', 7800, 'Trial won, approval pending', 'High'), ('Provenge (Dendreon)', 'Valeant, 2015', 415, 'On sale, out of bankruptcy', 'Cheap'), ('2seventy (half of Abecma)', 'Bristol Myers, 2025', 102, 'On sale. After its cash', 'Cheap, about 0.8 times sales'), ('Tecelra (Adaptimmune)', 'US WorldMeds, 2025', 55, 'On sale for a year', 'Cheap'), ('bluebird bio', 'Carlyle and SK Capital, 2025', 29, 'On sale', 'Cheap'), ('Autolus (Aucatzyl)', 'No buyer', None, 'Approved 2024', 'Alone'), ('Legend (half of Carvykti)', 'No buyer', None, 'Approved 2022', 'Alone'), ('Iovance (Amtagvi)', 'No buyer', None, 'Approved 2024', 'Alone'), ('Gamida (Omisirge)', 'No buyer', None, 'Approved 2023', 'Its lender took it. Holders got nothing'), ('Cargo (firi-cel, the same lymphoma)', 'Concentra, 2025', 0, 'Trial stopped', 'Bought for its cash, $4.38 a share against equity of $7.82')]
def deals(m, ws):
    m.title('Deals', 'What buyers paid for firms like this one', 'US$ m, without later payments. From companies/IMTX and companies/KROS, where each has its link. Losers in.'); m.head(ws, 4, ['Company (drug)', 'Buyer', 'Price', 'Stage', 'What it was']); r = 4
    for x in DEALS: r += 1; [m.put(ws, r, 1+j, v, 'm0' if j == 2 else None, BLUE if j == 2 else None) for j, v in enumerate(x) if v is not None]
    r += 2
    for t in ('Two of ten late-stage cell companies were bought at a high price around the win. The house rate is 22% within two years. I use 22%.', 'Zenddmya is a third cell drug for its cancer, and Gilead still paid 7,800. But Gilead was already the partner and had no cell drug for that cancer. The natural buyers of ronde-cel each sell a lymphoma cell drug already. That argues for less. Better remissions argue for more. I leave the rate alone.', 'What buyers paid for others is not used as my price. A buyer pays what the drug is worth in each case: Parts tab, section C.'): r += 1; m.put(ws, r, 1, t, italic=True)
    for c, w in zip('ABCDE', (38, 30, 12, 30, 60)): ws.column_dimensions[c].width = w

def whatif(m, ws):
    m.title('WhatIf', 'One change at a time', 'US$ per share. Typed in from independent_check.py, a second calculation in plain Python. The first line must equal the model.'); r = 4; m.head(ws, r, ['Change', *CASES, 'Weighted value', 'Change', 'Top of my start range', 'Bottom of it', 'Price against that range'])
    for k, lab, v in RR['runs']:
        r += 1; m.put(ws, r, 1, lab); [m.put(ws, r, 2+j, x, 'px', BLUE) for j, x in enumerate(v[:4])]; m.put(ws, r, 6, f'=E{r}-$E$5', 'px'); m.put(ws, r, 7, v[4], 'px', BLUE); m.put(ws, r, 8, v[5], 'px', BLUE); p = m.G['price']; m.put(ws, r, 9, f'=IF({p}>1.25*G{r},"Too dear",IF({p}>G{r},"Watch",IF({p}>=H{r},"Start buying","Buy more")))')
        for q, c in (('w', 'E'), ('t', 'G'), ('l', 'H'), ('b', 'C'), ('u', 'D'), ('e', 'B')): m.X[f't{q}_{k}'] = f'WhatIf!${c}${r}'
    m.checks.append(('Plain Python equals the workbook in every case', '=AND('+','.join(f"ABS(WhatIf!{c}5-Val_{n}!B{VR['val']})<0.0005" for c, n in zip('BCD', CASES))+')')); ws_ = lambda k, c: '('+'+'.join(f"{n}!$D${m.sr['prob']}*Val_{n}!{c}{VR[k]}" for n in CASES)+')'; m.checks.append(('Plain Python gives the same buying range', f"=AND(ABS(WhatIf!G5-MIN({ws_('val', 'D')},{ws_('p5', 'B')}/1.07^((DATE(2031,12,31)-{m.G['valdate']})/365.25)))<0.0005,ABS(WhatIf!H5-MIN({ws_('val', 'C')},0.75*WhatIf!G5))<0.0005)")); m.checks.append(('Every end point by its odds adds up to the weighted value', f"=ABS({RR['sumd']:.8f}-WhatIf!E5)<0.0005"))
    ws.column_dimensions['A'].width = 78
    for c in 'BCDEFGHI': ws.column_dimensions[c].width = 15

def hist8(m, ws):
    H = m.c['hist']; m.title('Hist8', 'Last eight quarters and five years: does the history tie?', 'US$ m. Rebuilt less reported. Fourth quarters are the year less nine months.'); per = [('Q', e) for e in sorted(H['Q'])[-8:]]+[('A', e) for e in sorted(H['A'])[-5:]]; m.head(ws, 4, ['Line']+[('Year to ' if a == 'A' else 'Quarter to ')+e for a, e in per]); g = lambda *k: (lambda o: sum((-1 if x[0] == '-' else 1)*(o.get(x.strip('-')) or 0) for x in k))
    rows = [('Revenue less costs', g('rev', '-cogs', '-rnd', '-sga', '-other_opex')), ('Operating result, reported', g('ebit_rep')), ('Difference', '={0}5-{0}6'), ('Interest, one-off items and tax', g('int_inc', '-int_exp', '-tax')), ('Net result, reported', g('ni_rep')), ('Difference', '={0}6+{0}8-{0}9'), ('Operating cash flow', g('cfo')), ('Investing', g('cfi_oth', '-capex', '-acq')), ('Shares and other financing', g('equity_iss', 'cff_oth')), ('Change in cash, reported', g('dcash_rep')), ('Difference', '=SUM({0}11:{0}13)-{0}14'), ('Total assets, reported', g('assets_rep')), ('Sum of asset lines', g('cash', 'ar', 'inv', 'oca', 'ppe', 'intang', 'goodwill', 'onca')), ('Sum of liability and equity lines', g('ap', 'cl', 'ocl', 'debt', 'oncl', 'equity')), ('Difference, assets', '={0}17-{0}16'), ('Difference, liabilities', '={0}18-{0}16')]
    for i, (lab, f) in enumerate(rows):
        r = 5+i; m.put(ws, r, 1, lab, bold=isinstance(f, str))
        for j, (a, e) in enumerate(per):
            c = L(2+j); m.put(ws, r, 2+j, f.format(c) if isinstance(f, str) else round(f(H[a][e]), 3), 'n2', None if isinstance(f, str) else BLUE, bold=isinstance(f, str))
            if 'Difference' in lab: m.checks.append((f'Hist8 {a} {e}: {lab} (row {r}) is zero', f'=ABS(Hist8!{c}{r})<0.06'))
    r = 22; m.put(ws, r, 1, 'What to know', bold=True)
    for t in ('Cash includes securities and $1.6m of restricted cash.', 'Other operating items hold purchased research ($87.2m in 2024, $66.3m in 2025), write-downs ($51.3m in 2024) and small gains. No line was forced to fit.', 'Interest includes a $17.6m gain on a share agreement in the first quarter of 2026.', 'Leases of $44.3m stay in other liabilities. Their rent is inside spending. They are not debt here.', 'The filing tags no revenue in some quarters. The amounts are under $0.1m a quarter.'): r += 1; m.put(ws, r, 1, t)
    ws.column_dimensions['A'].width = 46
    for j in range(len(per)): ws.column_dimensions[L(2+j)].width = 13
    for n in CASES:
        for k in XK_:
            if k in m.X: m.put(m.sheets[n], m.pos['z_'+k], m.col['fy', 0], '='+m.X[k], 'n2')
            elif k in W: m.put(m.sheets[n], m.pos['z_'+k], m.col['fy', 0], '='+W[k], 'n2')
            else: print('missing X key', k)
NOW = ('o_buy', 'o_eqw', 'o_eql', 'o_br', 'o_more', 'r_day', 'us2029', 'us2030', 'us2032', 'us2034', 'us2036', 'd34', 'm34', 'm29', 's34', 'cd34', 'gm34', 'eb34', 'eb30', 'cd30', 'pk', 'lus32', 'leb32')
PKEY = ['p_'+k for k, _ in FUT]+['papp', 'ph', 'pboth']+['v_'+k for k, _ in FUT]+['l2', 'core', 'bid', 'val', 'o_al', 'o_bs', 'r_ps']+list(NOW)
XK_ = [k+x for k in PKEY for x in SX if not (x == '_w' and k in NOW)]+['d_half', 'd_up', 'd_dbl', 'd_nil']+[f'e_{k}_{x}' for k, _ in EVN for x in 'ctlhm']+['fr0', 'fr1', 'fr2', 'ls_bull', 'ls_bear', 'st_w', 'st_l', 'st_h', 'st_m']+[f'fl_{k}_{z}' for k in RR['flips'] for z in ('watch', 'start', 'fair', 'event')]+[f't{q}_{k}' for k, _, _ in RR['runs'] for q in 'wtlbue']+['n0', 'p1', 'n1', 'N1', 'c27', 'c28', 'd28', 'net', 'weak', 'n20', 'NA0', 'pl0', 'NB0', 'ref0', 'N30', 'goon0', 'A0']

def peers():
    raw_ = market.RAW; market.RAW = HERE.parent/'ALLO/data/raw/peers'; out = []
    for t, nm in (('AUTL', 'Autolus (blood cancer cells)'), ('LEGN', 'Legend (blood cancer cells)'), ('IOVA', 'Iovance (melanoma cells)'), ('IMCR', 'Immunocore (one T-cell drug)'), ('REPL', 'Replimune (one melanoma drug)'), ('KRYS', 'Krystal (one gene therapy)')):
        s = market.stats(t); out.append((nm, t, s['ev'], s['rev'], s['gp'], s['ebitda'], s.get('growth'), f'https://stockanalysis.com/stocks/{t.lower()}/statistics/ (24 December 2026)'))
    market.RAW = raw_; return out
def extra_charts():
    ch = sys.modules.get('charts')
    if ch is None or getattr(ch, '_lyel', False): return
    base = ch.run; ch._lyel = True
    def run(t):
        base(t)
        if t == 'LYEL': draw(ch)
    ch.run = run
def draw(ch):
    plt = ch.plt; r = json.loads((P/'results.json').read_text()); out = HERE/'charts'; B = r['rows']['Base']; f0 = r['fyl'][0]; z = lambda k: B['z_'+k][f0]
    f, a = plt.subplots(figsize=(7.4, 3.3)); ks = [('weak', 'Weak main\ndata, 2027'), ('trial', 'FDA wants the\ntrial first'), ('plant', 'FDA refuses\nover the plant'), ('yes', 'FDA says yes,\nend of 2028'), ('lose', 'Head-to-head\nlost, about 2030'), ('win', 'Head-to-head\nwon, about 2030')]
    for i, (k, lab) in enumerate(ks):
        lo, hi = z(f'e_{k}_l'), z(f'e_{k}_h'); a.bar(i, max(hi-lo, .15), bottom=lo, width=.55, color='#0f9d7a' if k in ('yes', 'win') else ch.C[1]); near = lo < r['price']*1.05 and hi+4 > r['price']; a.text(i, (max(hi, r['price']) if near else hi)+.8, f"\\${lo:{'.0f' if hi > 20 else '.1f'}} to \\${hi:{'.0f' if hi > 20 else '.1f'}}\n{z(f'e_{k}_c'):.0%} chance", ha='center', fontsize=8)
    a.axhline(r['price'], color=ch.INK, lw=1.1, ls='--'); a.text(-.42, r['price']+.5, f"price today \\${r['price']:.2f}", fontsize=8); a.set_xticks(range(len(ks))); a.set_xticklabels([l for _, l in ks], fontsize=8); a.set_ylim(0, z('e_win_h')*1.22); a.grid(axis='x', visible=False); a.set_title('My start-buying range on the day after each result (US\\$ a share)', fontsize=10); f.tight_layout(); plt.savefig(out/'events.png'); plt.close()
    from openpyxl import load_workbook
    wb = load_workbook(HERE/'model.xlsx', data_only=True, read_only=False); f, a = plt.subplots(figsize=(7.4, 3.1)); yy = list(YR)
    for n in CASES:
        ws = wb[f'Val_{n}']
        for b, st in (('OW', '-'), ('OL', ':')): a.plot(yy, [ws.cell(RX[b, 'us'], C0+i).value for i in range(len(yy))], st, color=ch.CASE[n], lw=2 if b == 'OW' else 1.5, label=f"{n}, head-to-head {'won' if b == 'OW' else 'lost'}")
    a.set_ylabel('US$ m'.replace('$', '\\$')); a.set_ylim(-60, 2100); a.legend(fontsize=7.5, ncol=3, loc='upper left'); a.set_title('US sales of ronde-cel if approved on time. No odds inside', fontsize=10); f.tight_layout(); plt.savefig(out/'sales.png'); plt.close()

VERDICT = 'AVOID at this price: too dear. A first yes from the FDA in 2028 would lift my start range close to the price, but not to it'
def config():
    extra_charts(); H, src = history(); q = H['Q']['2026-09-30']; date, price = market.close('LYEL'); assert (str(date), price) == (str(I.VAL), I.PRICE), (date, price); V = I.SCAL; ser = []
    def s(k, lab, why, so=JUDG, v=0, u='$m', f='m'): ser.append((k, lab, u, f, v if isinstance(v, (list, dict)) else [v]*11, why, so))
    c = lambda k, lab, u, f, why, so=SPOT, v=None: (k, lab, u, f, v if v is not None else V[k] if len(set(V[k])) > 1 else V[k][0], why, so); nu = lambda k, lab, f, v: (k, lab, 'x', f, v, 'Not used', JUDG)
    s('sbc_pct', 'Share pay (set on the scenario sheet: 4.5 in 4Q26, 18 a year, then 12 while the drug is on sale)', '4.5 a quarter now', Q3); s('capex_core_d', 'Capital spending', 'The plant is built. Under 0.5 a year now. Later spending is inside plant costs', Q3, .5); s('dep_core_r', 'Depreciation rate', '2.05 a quarter on 28.5. Not in the cash value', Q3, .25, '%', 'p'); s('amort_d', 'Amortization', 'None', Q3, 0); s('eq_raise', 'New shares sold (from the World tab, times the odds)', 'See the World tab', JUDG, 0); s('draw_loan', 'Loan drawn (from the World tab, times the odds)', 'Oxford loan', OXF, 0); s('repay_loan', 'Loan repaid (set on the scenario sheet: all in 2032, or in 2030 if the board has sold the drug)', 'Due December 2031, can move to 2032', OXF, 0); s('rate_loan', 'Loan rate', 'At least 8.85%', OXF, I.RLOAN, '%', 'p1')
    s('px_index', 'Price of later new shares (times today), for the share count only', 'Values come from the World tab, not from here', JUDG, [1, 1.11, 1, .9, 1, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6], 'x', 'n2'); s('cash_yield', 'Interest earned on cash', '2.8 in 3Q26 on about 212', Q3, [.01]+[I.YCASH]*10, '%', 'p1')
    for k, lab in (('ar', 'Receivables'), ('inv', 'Inventory'), ('oca', 'Other current assets'), ('ap', 'Payables'), ('cl', 'Contract liabilities'), ('ocl', 'Other current liabilities')): s(k+'_pct', lab+' (held at the last amount)', 'Not a driver', JUDG, 0, '%', 'p')
    KY, IM, KR, AL = (T_+x for x in ('KYTX, Odds and Record tabs', 'IMTX, Deals and Launches tabs', 'KROS, SecondDrugs and Board tabs', 'ALLO, Odds tab'))
    sca = [c('prob', 'Weight of the case', '%', 'p', 'How many doctors choose the drug and how fast rivals come. Trial odds are counted apart. 4 of 12 later drugs did very well, 2 fairly, 6 poorly', 'Odds tab, section C'), c('wacc', 'Discount rate', '%', 'p', 'House rate for one-drug companies. Trial risk sits in the odds'),
        c('pd', 'Main trial data good', '%', 'p', '69 of 75 have already responded in the same trial. The field\'s record, 11 of 17, is for trials without data yet', ASH3), c('pok', 'FDA says yes the first time', '%', 'p', '14 of 20 such drugs, less two points for the December 2025 article', 'Odds tab, section A'), c('ppl', 'FDA refuses over the plant, then approves a year later', '%', 'p', '3 of 20. Six of seven were repaired', KY), c('prt', 'FDA wants the randomized trial first', '%', 'p', '3 of 20 refused over data, plus three points for the article', 'https://www.aabb.org/news-resources/news/article/2025/12/12/fda-leaders-outline-new-regulatory-framework-for-oncologic-car-t-cell-therapy-approvals'),
        c('ph', 'Head-to-head trial wins', '%', 'p', '53% of 791 cancer trials won, mostly against weaker care. In second line ronde-cel and Breyanzi are level so far', 'Odds tab, section B'), c('wd', 'Third-line approval taken back after a lost trial', '%', 'p', '30 of 198 accelerated cancer approvals were withdrawn', ASCO), c('pb', 'A buyer comes within two years of approval', '%', 'p', 'House rule. My list: 2 of 10', IM), c('yr', 'Head-to-head result at the end of', 'year', 'i', 'Registry: December 2029. Late trials ran nine months over', H2H),
        c('dose', 'US cell doses for this lymphoma, 2026', '#', 'n0', 'US sales of 473 in 3Q26, times four, at $550,000, less 400 for other cancers', 'https://www.sec.gov/Archives/edgar/data/0000014272/000001427226000022/a2026q3ex991-filing.htm'), c('half', 'of which third line or later', '%', 'p', 'Company', CALL), c('g3', 'Growth of third-line doses a year', '%', 'p', 'Cells move to earlier use. About 1,750 such doses in 2022, 1,500 now'), c('g2', 'Growth of second-line doses a year, to 2031', '%', 'p', 'Doses of the two grew 16% in 2025 and 11% in the last four quarters, part of it new uses. Bull keeps today\'s pace for all cells, base two thirds, bear a fifth'), c('yi', 'Cells made in the body start to take patients in', 'year', 'i', 'First US trial of one such drug begins in early 2027', 'https://www.ajmc.com/view/legend-s-in-vivo-car-t-lb2501-achieves-100-cr-in-b-cell-nhl'), c('er', 'and take this much a year', '%', 'p', 'Judgment'),
        c('s3', 'Share of third-line doses, best year, before the result', '%', 'p', 'Third to market, best numbers, 13% severe nerve events. Base first sales then match those of Autolus', KR), c('sw', 'Share of both lines after a win', '%', 'p', 'Brukinsa 33% to 40% after beating the leader. Breyanzi has 76% of a pair. Ronde-cel would face two approved cells and more to come', 'Odds tab, section C'), c('sl', 'Third-line share kept after a loss', '%', 'p', 'Judgment'), c('px', 'Net price a dose, 2026 money', '$k', 'm0', 'Medicare\'s January 2027 file: $578,675 and $590,570, average price plus 6%', 'https://www.cms.gov/medicare/payment/part-b-drugs/asp-pricing-files'), c('inf', 'Growth of price and costs a year', '%', 'p', 'Judgment'), c('xus', 'Partner income from other countries, share of US sales', '%', 'p', 'No partner yet. The two leaders sell 80% as much abroad as in the US. At a 20% royalty this is 10%, 30% and 55%'),
        c('fix', 'Plant and quality staff a year, 2026 money', '$m', 'm0', 'Set so that margins match Autolus and Iovance at their size', 'https://www.sec.gov/Archives/edgar/data/0001801198/000180119826000026/a991earningsreleaseq32026.htm'), c('vc', 'Cost of each dose on top, 2026 money', '$k', 'm0', 'Published full costs run from $96,000 to $220,000', IM), c('roy', 'Royalties', '%', 'p', 'UCLA and the old owners of ImmPACT', K10), c('sg3', 'Selling and overhead: third line only', '$m', 'm0', 'Autolus: 117 in nine months of 2026, in three regions. Office costs 37 here today', 'https://www.sec.gov/Archives/edgar/data/0001730463/000173046326000141/autlex-991pr111026.htm'), c('sgw', 'Selling and overhead after a win', '$m', 'm0', 'Iovance: 154 on sales of 486. Autolus: about 156 a year', IM), c('sgl', 'Selling and overhead after a loss', '$m', 'm0', 'Cut'), c('rd0', 'Research until the result', '$m', 'm0', '164 a year now, with the plant and two big trials', Q3), c('rdw', 'Research after a win', '$m', 'm0', 'Judgment'), c('rdl', 'Research after a loss', '$m', 'm0', 'Judgment'), c('wc', 'Working capital, share of sales growth', '%', 'p', 'Judgment'),
        c('tax', 'Tax rate', '%', 'p', '21% federal plus states'), ('tax_rate', 'Tax rate (engine cross-check)', '%', 'p', .25, 'Same', JUDG), c('nol0', 'Usable tax losses at the start of 2029', '$m', 'm0', 'New losses of 2027 and 2028, plus two years of the limit on old ones', K10), c('nola', 'Old losses that become usable each year', '$m', 'm0', 'Market value times the IRS rate of 4.18%. The filing gives no limit', IRS), c('noll', 'Share of profit that losses can offset', '%', 'p', 'US rule'), c('l273', 'LYL273, the colon cancer drug', '$m', 'm0', 'About 66 was paid for it in November 2025', 'https://www.sec.gov/Archives/edgar/data/1806952/000119312525273269/d57756d8k.htm'), c('bsg', "Part of selling and overhead a buyer still needs", '%', 'p', 'It has its own team'), c('tail', 'Sales lost each year after 2042', '%', 'p', 'Protection ends about 2040'),
        c('tg', 'Terminal growth (cross-check only)', '%', 'p', 'Protection ends', JUDG, 0.0), c('tm', 'Terminal operating margin (cross-check only)', '%', 'p', 'Not used in the value', JUDG, .2), c('ronic', 'Return on new capital (cross-check only)', '%', 'p', 'Near the discount rate', JUDG, .12), c('nol0_', 'Not used', '$m', 'm', 'Not used', JUDG, 0),
        *[c(k, lab, '%', 'p', 'Not split', JUDG, x) for k, lab, x in (('dep_cogs', 'Share of depreciation in cost of goods', 0), ('am_cogs', 'Share of amortization in cost of goods', 0), ('sbc_cogs', 'Share of share pay in cost of goods', 0), ('sbc_rnd', 'Share of share pay in research', .5))], c('min_cash', 'Engine minimum cash', '$m', 'm', 'Share sales are set on the World tab', JUDG, 0), c('other_claims', 'Other claims', '$m', 'm', 'None', JUDG, 0),
        nu('exit_metric', 'Exit metric', 'i', 2), nu('exit_eb5', 'Exit EBITDA multiple 5', 'x', 0), nu('exit_s5', 'Exit sales multiple 5', 'x', 0), nu('exit_eb10', 'Exit EBITDA multiple 10', 'x', 0), nu('exit_s10', 'Exit sales multiple 10', 'x', 0), nu('div_ps', 'Dividends per share', 'px', 0), c('w_dcf', 'Weight: DCF', '%', 'p', 'Cross-check only', JUDG, 0), c('w_exit', 'Weight: year-5 exit', '%', 'p', 'Not used', JUDG, 0), c('w_cust', 'Weight: company method', '%', 'p', 'The Val tabs', JUDG, 1)]
    sca = [x for x in sca if x[0] != 'nol0_']
    one = lambda k, lab, u='$m', f='m', **kw: Row(k, lab, u, f, d='=0', agg=None, **kw)
    rows = ['If approved on time and the head-to-head trial wins (from the Val tabs, no odds inside)', one('w_d', 'Doses', '#', 'n0'), one('w_d2', 'of which second line', '#', 'n0'), one('w_us', 'US sales'), one('w_eb', 'Operating result'), one('w_cf', 'Cash flow'), one('l_us', 'US sales if the trial is lost'), 'After the odds', one('x_doses', 'Doses, after the odds', '#', 'n0'), one('rev_us_d', 'Ronde-cel, US (plus $1,000 a year so that no ratio divides by zero)'), one('rev_xus_d', 'Partner income, other countries'), one('cost_cg', 'Plant and doses'), one('cost_ro', 'Royalties'), one('cost_sg', 'Selling and overhead'), one('cost_rd', 'Research'), one('cost_idle', 'Years without sales after a refusal'), 'Numbers for the memo (first column only)', *[one('z_'+k, k, 'x', 'n2') for k in XK_]]
    costs = [('cg', 'Plant and doses', 'cogs', None, None, 'cost_cg'), ('ro', 'Royalties', 'cogs', None, None, 'cost_ro'), ('sg', 'Selling and overhead', 'sga', None, None, 'cost_sg'), ('rd', 'Research', 'rnd', None, None, 'cost_rd'), ('idle', 'Years without sales after a refusal', 'rnd', None, None, 'cost_idle')]
    zone = lambda col_: lambda m: '+'.join(f"{n}!$D${m.sr['prob']}*Val_{n}!${col_}${VR['val']}" for n in CASES); FC = 'https://stockanalysis.com/stocks/lyel/forecast/'; fr = I.FRONT; lq = sorted(H['Q'])[-4:]
    return dict(ticker='LYEL', name='Lyell Immunopharma', cur='USD', gaap='US GAAP', ppy=4, stub=1, last_actual='2026-09-30', price=price, price_date=date, price_src='StockAnalysis daily history (Nasdaq), shared/data/raw/px_LYEL.json', fy_label=lambda d: f'FY{d:%y}', segments=SEGS, hist=H, sources=src, xkeys=XK_,
        inputs_note='The statements are averages over all outcomes, weighted by their odds, as if no buyer came.', ppe_classes=[('core', 'Property and equipment', 'declining')], debt=[('loan', 'Oxford loan')], globals=[('open_ppe_core', 'Opening property and equipment', '$m', q['ppe'], 'm', 'Balance sheet 30 September 2026', Q3), ('open_debt_loan', 'Opening loan', '$m', 0, 'm', 'None on 30 September 2026. $20m was drawn in December', OXF)], scalars=sca, series=ser,
        qinputs=[(f'ph_{k}', f'Share of annual revenue: {n}', '%', 'p', [1]+[.25]*8, 'No sales before 2029', JUDG) for k, n in SEGS], driver_rows=rows, costs=costs,
        shares=dict(basic=[('Common shares', I.BASIC, '2026-11-06', FACT_SH), ('Share awards', I.UNITS, '2026-09-30', Q3), ('Shares that may still go to ICT for LYL273', I.ICT, '2026-09-30', K10)], deal=0, options=[('Performance options', *I.OPTS[0], Q3), ('Options not yet earned, average worked out from the total', *I.OPTS[1], Q3), ('Options that can be used now', *I.OPTS[2], Q3)], converts=[], notes=['Options count only when my value passes their price. No warrants and no prefunded warrants were found in the filings.', 'New shares sold later are on the World tab.', "0.625m shares tied to the ImmPACT purchase may still be owed. I could not see whether they were issued. If owed, they take about 10 cents off the weighted value."]),
        case_story={'Bear': 'Doctors stay with Breyanzi, which they know. Ronde-cel gets one in ten third-line patients. Cells made in the body take patients from 2031. The launch loses about $240m a year, so the board sells the drug cheaply after one year on the market. Holders are left with about a dollar a share or less.',
            'Base': 'Ronde-cel becomes a solid third choice: three in ten third-line cell patients. That does not pay for the company. Everything rests on the head-to-head trial, with a 38% chance and a result at the end of 2030. After a win it takes 38% of both lines and US sales reach about $750m in 2034. After a loss the loans are worth more than the drug.',
            'Bull': 'Doctors move to ronde-cel as they moved from Yescarta to Breyanzi. It takes 40% of third-line cell patients, then wins the head-to-head trial on the registry date with a 55% chance, and takes 52% of both lines. US sales reach about $1.5bn in 2034. Cells made in the body come late.'},
        zone_alt=(['Discount rate 2 points higher', 'My discount rate, 11%', 'Discount rate 2 points lower'], lambda m: (zone('C')(m), zone('D')(m)), 'The low end uses a 13% discount rate, the high end 9%. The top is also held to the price that still returns 7% a year to 2031 on my own forecast.'),
        val_note='The scenario value is the company method (weight 100%): six outcomes in each case, from the Val tabs. The DCF line is a cross-check with no weight. It cannot see a board that stops or a buyer.', verdict=VERDICT, custom_note='Six outcomes, weighted by their odds: Val tabs', custom_value=lambda m, si: f"=MAX(0.01,Val_{CASES[si]}!$B${VR['val']})",
        extra_tabs={'World': hook, **{f'Val_{n}': case_sheet(i) for i, n in enumerate(CASES)}, 'Parts': parts, 'Events': events, 'Odds': odds, 'Deals': deals, 'WhatIf': whatif, 'Hist8': hist8},
        frontier=dict(title='I count no big idea on top', years=fr['years'], years_why='A solid-tumor cell drug would need a new main trial after 2027', story='Left out, at odds of zero. The figures show what it would take: cells that work against colon cancer, a disease with far more patients than this lymphoma. LYL273 shrank tumors in 6 of 12 patients in the US, but one of them died and it has no main trial yet. I found no source for odds on it, so counting it would be hope. A small value for LYL273 is already in the base and bull cases.',
            rev=fr['rev'], rev_why='Not a forecast. About 5,000 patients at $500,000, more than the $1.9bn a year that Yescarta and Breyanzi sell in the US together', margin=fr['margin'], margin_why=JUDG, mult=fr['mult'], mult_why=JUDG, shares=fr['shares'], shares_why='About 64m after approval in my model, plus shares sold for one more main trial', my_odds=0, my_odds_why='No source supports any number', notes=['Lyell makes a better version of an existing kind of product. The newer way, cells made inside the body, belongs to others. That is why I would not call it a frontier company.']),
        reverse=dict(m0=0, m0_why='The true margin is far below zero, which breaks the straight line', s2c=2, s2c_why='Judgment. The plant is built', margins=[.10, .20, .30, .40, .50], verdict=['This tab suits a company with sales. Lyell sells nothing yet.', 'Read the Odds tab, section D, instead. It shows what must be true for the price to be fair.']),
        peers=peers(), comps_note='Cross-check only. No multiple is used in my value. Lyell has no sales, so the lines at the bottom mean nothing for it.', comp_gp=0, comp_ebitda=round(sum(H['Q'][x]['ebit_rep']+H['Q'][x]['da'] for x in lq), 1), comp_src='Reported, last four quarters, with $66.3m of purchased research',
        guidance=[('Loss per share', 'FY26', None, None, -6.69, '{eps@fy0}', 'n2', 'I divide by the 33.3m shares I count at year end. On the average count, about 25m, my loss is near -6.3. Nine months were -4.93', FC), ('Loss per share', 'FY27', None, None, -5.91, '{eps@fy1}', 'n2', 'I add the November shares and a sale of 9m more in mid-2027. The analyst average may still use the older count', FC)],
        unit_econ=[('Doses after a head-to-head win', 'n0', '{w_d}'), ('US sales after a head-to-head win', 'm', '{w_us}'), ('Operating result after a win', 'm', '{w_eb}'), ('Sales after the odds', 'm', '{rev_us_d}')], hist_kpis=[],
        summary_notes=['Read the Parts tab first: what each result is worth and how likely it is.', 'Assumptions live in inputs.py. After a change there, run independent_check.py, then build.py.'])
FACT_SH = next((r['source_url'] for r in FACT.values() if r['value'].replace(',', '') in ('32015715', '32.015715', '32.016')), Q3)
