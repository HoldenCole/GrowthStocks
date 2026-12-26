"""uniQure (QURE) model configuration. US$ millions.
Flow: inputs.py -> World tab (odds, patients, prices, funding) -> Out_C / Out_D / Out_E / Out_B (one sheet per future, year by year, no odds inside) -> Cases tab (five futures mapped to bear, base and bull)
      -> scenario sheets (statements weighted by the odds inside each case) and Valuation as the company method (weight 100%).
Sources and reasons: data/spot_check.md, data/research.md, data/processed/*.csv. Second calculation: independent_check.py."""
import csv, importlib.util, json, sys
from pathlib import Path
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.resolve().parents[1]/'shared/scripts'))
from modelkit import Row, CASES, L, F
import market, std
_s = importlib.util.spec_from_file_location('qure_inputs', HERE/'inputs.py'); I = importlib.util.module_from_spec(_s); _s.loader.exec_module(I)
P = HERE/'data/processed'; RR = json.loads((P/'reruns.json').read_text())
Q3 = 'https://www.sec.gov/Archives/edgar/data/1590560/000110465926122367/qure-20260930x10q.htm'; K25 = 'https://www.sec.gov/Archives/edgar/data/1590560/000110465926021898/qure-20251231x10k.htm'; PR3 = 'https://www.sec.gov/Archives/edgar/data/1590560/000110465926122362/tm2628930d1_ex99-1.htm'; R15 = 'https://www.sec.gov/Archives/edgar/data/1590560/000110465926122367/R15.htm'; FC = 'https://stockanalysis.com/stocks/qure/forecast/'; CF = 'https://data.sec.gov/api/xbrl/companyfacts/CIK0001590560.json'
JUDG, SPOT, BLUE = 'Judgment', 'data/spot_check.md', '0000FF'; YR = list(range(I.Y0, I.YN+1)); C0 = 6; yc = lambda y: L(C0+y-I.Y0); A_, Z_ = yc(I.Y0), yc(I.YN)
OUTS = ['C', 'D', 'E', 'B']; ZC = 'BCD'; ZL = ('as used', 'rate 2 points higher', 'rate 2 points lower'); SEGS = [('hem', 'Hemgenix royalties, passed on to the lender'), ('amt', 'AMT-130, the Huntington gene therapy')]
HTM, HTN = 'DebtSecuritiesHeldToMaturityAmortizedCostAfterAllowanceForCreditLossCurrent', 'DebtSecuritiesHeldToMaturityAmortizedCostAfterAllowanceForCreditLossNoncurrent'

def history():
    """The standard reader misses bonds held to maturity. They are most of the cash, so they move from the 'other' lines to cash."""
    H, src = std.standard('QURE'); raw = json.loads((std.RAW/'facts_QURE.json').read_text())['facts']['us-gaap']
    for tag, frm in ((HTM, 'oca'), (HTN, 'onca')):
        for x in raw.get(tag, {}).get('units', {}).get('USD', []):
            for fr in 'AQ':
                o = H[fr].get(x['end'])
                if o and 'cash' in o and tag not in o: o[tag] = 1; o['cash'] += x['val']/1e6; o[frm] -= x['val']/1e6; src.append((tag, fr, x['end'], x['val'], tag, x['form'], x['accn'], x['filed']))
    for fr in 'AQ':
        for o in H[fr].values(): o.pop(HTM, None); o.pop(HTN, None); o['seg_hem'] = o['rev']; o['seg_amt'] = 0.0
    for f in ('facts', 'cash_debt'):
        for r in csv.DictReader(open(P/f'{f}.csv')): v = list(r.values()); src.append((v[0], '', '', ' | '.join(str(z) for z in v[1:-1]), f'{f}.csv', '', v[-1], '2026-12-26'))
    return H, src

W = {}; VI = {}                                     # World cells; per-outcome inputs
OI = [('e', 'Early enough', 'p', lambda o: I.PAT[o][0]), ('fit', 'Fit for the operation', 'p', lambda o: I.PAT[o][1]), ('yes', 'Say yes', 'p', lambda o: I.PAT[o][2]), ('net', 'Net US price ($m a patient)', 'n2', lambda o: I.NET[o]), ('xnet', 'Net price elsewhere ($m)', 'n2', lambda o: I.XNET[o]), ('cogs', 'Making it, and royalties, share of sales', 'p', lambda o: I.COGS[o]), ('tw', 'Confirming trial wins', 'p', lambda o: I.TRIAL[o][0]), ('tl', 'Approval lost', 'p', lambda o: I.TRIAL[o][1])]
def world(m, ws):
    m.title('World', 'Odds, people, prices, trial and funding', 'US$ millions unless stated. Blue = input. Reasons are in data/spot_check.md, written before the first run.'); r = 3; W.clear(); VI.clear()
    def sec(t): nonlocal r; r += 2; m.sec(ws, r, t, 7)
    def one(k, lab, v, f='m', why=''): nonlocal r; r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 2, v, f, None if str(v).startswith('=') else BLUE); m.put(ws, r, 7, why, italic=True); W[k] = f'World!$B${r}'
    sec('A. Odds of the five futures'); w = W
    for a in (('papp', 'Approved by 1 May 2027', I.PAPP, 'p', '20 of 27 gene therapies passed first time. 4 of 6 with an outside comparison group. Tested at 45% and 75%'), ('late', 'A refusal that turns into an approval in 2030', I.LATE, 'p1', 'Judgment'), ('sC', 'After approval: few patients', I.SPLIT['C'], 'p', 'Odds tab, section B'), ('sD', 'After approval: middling use', I.SPLIT['D'], 'p', ''), ('sE', 'After approval: wide use', I.SPLIT['E'], 'p', '')): one(*a)
    one('qA', 'A. Refused, never approved', f"=(1-{w['papp']})*(1-{w['late']})", 'p1', 'Bear'); one('qB', 'B. Refused, approved in 2030', f"=(1-{w['papp']})*{w['late']}", 'p1', 'Base'); [one('q'+o, f'{o}. {I.OUT[o]}', f"={w['papp']}*{w['s'+o]}", 'p1', c) for o, c in (('C', 'Bear'), ('D', 'Base'), ('E', 'Bull'))]
    sec('B. People, the same in every future')
    for a in (('sick', 'US people with symptoms', I.SICK, 'i', 'Company, 10-K 2025'), ('new', 'New US cases a year', I.NEW, 'i', 'Between two regional rates that give 1,300 and 4,100'), ('leave', 'Leave the early stage each year', I.LEAVE, 'p', 'Keeps the early group steady at about a third of all'), ('take', 'Most of the waiting list treated in one year', I.TAKE, 'p', 'Judgment'), ('inf', 'Growth of price and cost a year', I.INF, 'p', 'Judgment'), ('prot', 'Last protected year', I.PROT, 'i', 'Twelve years for a biologic from approval. Patent to December 2035 before any extension'), ('tail', 'Sales lost each year after that', I.TAIL, 'p', 'Judgment'), ('fw', 'Sales from 2033 after the trial wins', I.TF[0], 'n2', 'Judgment'), ('fl', '   after the approval is lost', I.TF[1], 'n2', 'Judgment'), ('fm', '   after a muddle', I.TF[2], 'n2', 'Judgment'), ('noloss', 'No operating loss from this year on', I.NOLOSS, 'i', "Matters only where sales never reach Krystal's"), ('ks', "Sales at which a company costs what Krystal does ($m)", I.KS, 'm', 'Krystal, 2025. 10-K filed 17 February 2026'), ('kcum', '   all sales since launch, to the end of 2025 ($m)', '=50.7+290.5+389.1', 'm', 'Krystal, 2023 to 2025'), ('ksg', '   selling and office cost, share of sales', '=146.7/389.1', 'p1', 'Krystal, 2025'), ('krd', '   research cost, share of sales', '=58/389.1', 'p1', 'Krystal, 2025'), ('ss', 'Sales of a larger seller ($m)', I.SS, 'm', 'Sarepta, 2025'), ('ssg', '   selling and office cost, share of sales', '=491.7/2198.2', 'p1', 'Sarepta, 2025'), ('maty', 'These shares apply from this year at the earliest', I.MATY, 'i', 'data/spot_check.md, section 6'), ('lag', '   and this many years after both sales levels are first reached', I.LAG, 'i', 'Judgment')): one(*a)
    sec('C. Inputs that differ by future'); r += 1; m.head(ws, r, ['', *(f'{o}. {I.OUT[o]}' for o in OUTS)])
    for k, lab, f, fn in OI:
        r += 1; m.put(ws, r, 1, lab)
        for j, o in enumerate(OUTS):
            v = fn(o) if o != 'B' else (f'=C{r}' if k not in ('tw', 'tl') else 0); m.put(ws, r, 2+j, v, f, None if str(v)[0] == '=' else BLUE); VI[k, o] = f'World!${"BCDE"[j]}${r}'
    r += 1; m.put(ws, r, 1, 'Other drugs ($m)')
    for j, o in enumerate(OUTS): m.put(ws, r, 2+j, I.PIPE[o], 'm0', BLUE); VI['pipe', o] = f'World!${"BCDE"[j]}${r}'
    r += 1; m.put(ws, r, 1, 'Stock pay a year, 2027 ($m)')
    for j, o in enumerate(OUTS): m.put(ws, r, 2+j, I.SBC[o], 'm0', BLUE); VI['sbc', o] = f'World!${"BCDE"[j]}${r}'
    sec('D. Money and shares')
    for a in (('cash', 'Cash and securities at the end of 2026', I.CASH0, 'm', '768.4 on 30 September less a quarter like the last (47.8 used)'), ('yld', 'Interest on cash', I.YLD, 'p1', 'Judgment'), ('debt', 'Hercules loan with its 5.5% end charge', I.DEBT, 'm', '50 drawn, due October 2030'), ('lr', 'Loan rate', I.LOANR, 'p2' if 'p2' in F else 'p1', 'At least 9.45%'), ('gen', 'Genezen note and shares', I.GEN, 'm', '31.5 on the books. Counted at about half: a private company'), ('pre', 'Spent from January to April 2027', I.PRE, 'm', 'As now, plus launch costs'), ('failr', 'After a final no: market value / cash less debt', I.FAILR, 'n2', 'Odds tab, section D'), ('raise', 'Share sale after approval', I.RAISE, 'm', 'Judgment. The last one brought 242.7'), ('disc', '   discount to the market price', I.DISC, 'p', '$45.50 in June 2026 against $48.16'), ('raiseb', 'Share sale on a late approval', I.RAISEB, 'm', 'Judgment'), ('discb', '   discount', I.DISCB, 'p', 'Judgment'), ('pb', 'Buyer within two years of approval', I.PB, 'p', 'House rule'), ('svs', '   saves this part of selling and office cost', I.SAVE_S, 'p', 'Judgment'), ('svr', '   and this part of research cost', I.SAVE_R, 'p', 'Judgment'), ('bidp', 'Buyer before the decision, a year', I.BIDP, 'p', 'House rule'), ('bidx', "   and pays, times the case's own worth", I.BIDX, 'n2', 'House rule'), ('stopc', 'Few patients: the board gives up at the end of', I.STOPC, 'i', 'Three years on the market. Added after the first run'), ('tax', 'Dutch profit tax', I.TAX, 'p1', ''), ('nols', 'Losses cover this part of a year\'s profit', I.NOLSH, 'p', ''), ('nol', 'Old tax losses', I.NOL0, 'm0', '539 Dutch, 20 US, about 70 French'), ('wc', 'Working capital, share of sales growth', I.WC, 'p', 'Judgment'), ('capex', 'Capital spending a year', I.CAPEX, 'm', '0.4 in 2025. The drug is made by a partner')): one(*a)
    P0 = m.G['price']; one('n0', 'Shares: common and restricted (m)', f"={m.named['sh_basic']}", 'n2'); one('on', 'Options (m)', f"=SUM({m.named['opt_n']})", 'n2'); one('ok', '   average price', '='+m.named['opt_k'].split(':')[0], 'px'); one('td', 'Years to the FDA date', f"=(DATE({I.DEC.year},{I.DEC.month},{I.DEC.day})-{m.G['valdate']})/365", 'n3'); one('t5', 'Years to the end of 2031', 5.02, 'n2'); one('t10', 'Years to the end of 2036', 10.02, 'n2')
    base = f"Base!$D${m.sr['wacc']}"; one('ref', 'A share on the day of a final no', f"={w['failr']}*({w['cash']}-{w['pre']}-{w['debt']}+{w['cash']}*{w['yld']}*{w['td']})/{w['n0']}", 'px', 'Record of failed drug firms'); one('pa', 'Market price after an approval', f"=MAX({P0},({P0}*(1+{base})^{w['td']}-0.4*{w['ref']})/0.6)", 'px', "Worked out from today's price, if the market also sees 40% odds of a refusal. Used only for the price of new shares"); one('nn', 'New shares sold then (m)', f"={w['raise']}/((1-{w['disc']})*{w['pa']})", 'n2')
    m.checks.append(('World: the five futures add up to one', f"=ABS({'+'.join(w['q'+o] for o in 'ABCDE')}-1)<0.000001")); m.checks.append(('World: the case weights are the futures they hold', f"=AND(ABS({w['qA']}+{w['qC']}-Bear!$D${m.sr['prob']})<0.000001,ABS({w['qD']}+{w['qB']}-Base!$D${m.sr['prob']})<0.000001,ABS({w['qE']}-Bull!$D${m.sr['prob']})<0.000001)"))
    ws.column_dimensions['A'].width = 56; ws.column_dimensions['G'].width = 80
    for c in 'BCDEF': ws.column_dimensions[c].width = 17
    ws.freeze_panes = 'B4'

BR = [('cen', 'Hospitals', 'i'), ('ops', 'Operations a hospital', 'n1'), ('pill', 'Patients left after pills', 'p'), ('xus0', 'Patients outside the US, before pills', 'i'), ('sg0', 'Selling and office cost, 2027 money', 'm0'), ('rd0', 'Research cost, 2027 money', 'm0'), ('tc0', 'Confirming trial, 2027 money', 'm0'), None,
      ('f', 'Price and cost index, 2027 = 1', 'n3'), ('wait', 'People waiting: early, fit and willing', 'i'), ('cap', 'Operations the hospitals can do', 'i'), ('n', 'US patients treated', 'i'), ('x', 'Patients outside the US', 'i'), ('tf', 'Trial result, weighted', 'n3'), ('sales', 'Sales', 'm0'), ('cg', 'Making it, and royalties', 'm0'), ('cums', 'All sales since launch', 'm0'), ('mat', 'Mature seller? (1 = yes)', 'i'), ('shs', 'Selling share of a mature seller of this size', 'p1'), ('sg', 'Selling and office cost', 'm0'), ('rd', 'Research cost', 'm0'), ('tc', 'Confirming trial', 'm0'), ('cut', 'Cuts that end the losses', 'm0'), ('eb', 'Operating result', 'm0'), ('use', 'Old losses used', 'm0'), ('nol', 'Old losses left', 'm0'), ('tax', 'Tax', 'm0'), ('cf', 'Cash flow, stock pay counted as a cost', 'm0'), None,
      ('ebs', 'Operating result for a buyer', 'm0'), ('uses', 'Old losses used', 'm0'), ('nols', 'Old losses left', 'm0'), ('cfs', 'Cash flow for a buyer', 'm0'), None,
      ('sbc', 'Stock pay', 'm'), ('cash', 'Cash at the end of the year, if no buyer comes', 'm0'), ('d0', 'Discount factor', 'n3'), ('d1', '   rate 2 points higher', 'n3'), ('d2', '   rate 2 points lower', 'n3'), ('pp5', 'Share price on the path to 2031, for stock pay', 'px'), ('pp10', 'Share price on the path to 2036, for stock pay', 'px')]
SM = [('pv', 'Worth of the cash flows', 'm0'), ('pvs', 'Worth of the cash flows to a buyer', 'm0'), ('net', 'Cash less loan, plus other drugs and Genezen', 'm0'), ('new', 'New shares sold (m)', 'n2'), ('ns', 'Shares after the sale (m)', 'n2'), ('al', 'A share today, going on alone', 'px'), ('bu', 'A share today, if a buyer comes', 'px'), ('v', 'A SHARE TODAY', 'px'), ('p5', 'Share price at the end of 2031', 'px'), ('p10', 'Share price at the end of 2036', 'px'), ('s5', 'Shares at the end of 2031 (m)', 'n2'), ('own', 'Going on, before the choice to wind down', 'px')]
S0 = 5; SR = {k: S0+i for i, (k, _, _) in enumerate(SM)}; HD = S0+len(SM)+2; BX = {x[0]: HD+1+i for i, x in enumerate(BR) if x}
RATE = lambda m, z: f"(Base!$D${m.sr['wacc']}+{(0, I.DW, -I.DW)[z]})"
def solve(X, N): return f"IF(({X})/({N})>{W['ok']},(({X})+{W['on']}*{W['ok']})/(({N})+{W['on']}),({X})/({N}))"
def out_sheet(o):
    def f(m, ws):
        w = W; k_ = 'D' if o == 'B' else o; s_ = I.SHIFT if o == 'B' else 0; T = f'Out_{o}'; v = lambda k: VI[k, o]
        m.title(T, f'Future {o}: {I.OUT[o]}', 'US$ millions, year by year, with no odds of approval inside. Top: worth today, at the discount rate used and at two points more and less. Below: inputs in blue, then the sum.'); m.head(ws, 4, ['', *ZL]); m.head(ws, HD, ['Year by year', '', '', '', '']+YR)
        inp = {'cen': lambda i: I.CEN[k_][i-s_] if i >= s_ else 0, 'ops': lambda i: I.OPS[k_][i-s_] if i >= s_ else 0, 'pill': lambda i: I.PILL[k_][i], 'xus0': lambda i: I.XUS[k_][i-s_] if i >= s_ else 0, 'sg0': lambda i: I.SGA[o][i], 'rd0': lambda i: I.RD[o][i], 'tc0': lambda i: I.TCOST[i] if o != 'B' else 0}
        for x in BR:
            if not x: continue
            k, lab, ft = x; m.put(ws, BX[k], 1, lab, bold=k in ('n', 'sales', 'eb', 'cf', 'cash'))
            for i, y in enumerate(YR):
                c = yc(y); p = yc(y-1) if i else None; R = lambda a: f'{c}{BX[a]}'; pv = lambda a, z='0': f'{p}{BX[a]}' if p else z; h = f'{c}${HD}'
                if k in inp: m.put(ws, BX[k], C0+i, inp[k](i), ft, BLUE); continue
                sh = f"{v('fit')}*{v('yes')}"; tax = lambda e, u: f"{w['tax']}*(MAX(0,{e})-{u})"
                fl = {'f': f"(1+{w['inf']})^{i}", 'wait': f"{w['sick']}*{v('e')}*{sh}" if not i else f"({pv('wait')}-{pv('n')})*(1-{w['leave']})+{w['new']}*{sh}", 'cap': f"{R('cen')}*{R('ops')}", 'n': f"MIN({R('cap')},{w['take']}*{R('wait')}*{R('pill')})", 'x': f"{R('xus0')}*{R('pill')}", 'tf': f"IF({h}<2033,1,{v('tw')}*{w['fw']}+{v('tl')}*{w['fl']}+(1-{v('tw')}-{v('tl')})*{w['fm']})" if o != 'B' else '1',
                    'sales': f"({R('n')}*{v('net')}+{R('x')}*{v('xnet')})*{R('f')}*{R('tf')}*(1-{w['tail']})^MAX(0,{h}-{w['prot']})", 'cg': f"{R('sales')}*{v('cogs')}", 'mat': '0' if i < I.LAG else f"IF(AND({h}>={w['maty']},COUNTIFS(${A_}{BX['sales']}:{yc(y-I.LAG)}{BX['sales']},\">=\"&{w['ks']},${A_}{BX['cums']}:{yc(y-I.LAG)}{BX['cums']},\">=\"&{w['kcum']})>0),1,0)", 'cums': f"SUM(${A_}{BX['sales']}:{R('sales')})", 'shs': f"MAX({w['ssg']},{w['ksg']}-({w['ksg']}-{w['ssg']})*MAX(0,{R('sales')}-{w['ks']})/({w['ss']}-{w['ks']}))", 'sg': f"IF({R('mat')}=1,{R('shs')}*{R('sales')},{R('sg0')}*{R('f')})", 'rd': f"IF({R('mat')}=1,{w['krd']}*{R('sales')},{R('rd0')}*{R('f')})", 'tc': f"{R('tc0')}*{R('f')}", 'cut': f"IF({h}>={w['noloss']},MAX(0,{R('cg')}+{R('sg')}+{R('rd')}+{R('tc')}-{R('sales')}),0)", 'eb': f"{R('sales')}-{R('cg')}-{R('sg')}-{R('rd')}-{R('tc')}+{R('cut')}",
                    'use': f"MIN({pv('nol', w['nol'])},{w['nols']}*MAX(0,{R('eb')}))", 'nol': f"{pv('nol', w['nol'])}+MAX(0,-{R('eb')})-{R('use')}", 'tax': tax(R('eb'), R('use')), 'cf': f"{R('eb')}-{R('tax')}-{w['wc']}*({R('sales')}-{pv('sales')})-{w['capex']}",
                    'ebs': f"MAX(IF({h}>={w['noloss']},0,-1E9),{R('sales')}-{R('cg')}-{R('sg')}*(1-{w['svs']})-{R('rd')}*(1-{w['svr']})-{R('tc')})", 'uses': f"MIN({pv('nols', w['nol'])},{w['nols']}*MAX(0,{R('ebs')}))", 'nols': f"{pv('nols', w['nol'])}+MAX(0,-{R('ebs')})-{R('uses')}", 'cfs': f"{R('ebs')}-({tax(R('ebs'), R('uses'))})-{w['wc']}*({R('sales')}-{pv('sales')})-{w['capex']}",
                    'sbc': f"{v('sbc')}*{R('f')}", 'cash': f"{pv('cash', '('+w['cash']+'+'+w['gen']+')')}*(1+{w['yld']})+{R('cf')}+{R('sbc')}"+(f"-{w['lr']}*50" if i < 4 else '')+(f"-{w['debt']}" if i == 3 else '')+(f"+{w['raise']}" if i == 0 and o != 'B' else '')+(f"+{w['raiseb']}" if i == 3 and o == 'B' else '')}.get(k)
                if k in ('d0', 'd1', 'd2'): fl = f"(1+{RATE(m, int(k[1]))})^-({i}+0.52)"
                if k in ('pp5', 'pp10'): n_ = 5 if k == 'pp5' else 10; fl = f"MAX(1,{m.G['price']}+({p0(k[2:], m, o)}-{m.G['price']})*{min(1, (i+1)/5)})" if i < n_ else None
                if fl: m.put(ws, BX[k], C0+i, '='+fl, ft, bold=k in ('n', 'sales', 'eb', 'cf', 'cash'))
        rg = lambda k, a=A_, b=Z_: f'${a}${BX[k]}:${b}${BX[k]}'; C = lambda k, z: f'{ZC[z]}{SR[k]}'
        for k, lab, ft in SM:
            m.put(ws, SR[k], 1, lab, bold=k == 'v')
            for z in range(3):
                g = f"(1+{RATE(m, z)})"; X = f"{C('net', z)}+{C('pv', z)}"; stop = yc(I.STOPC); ks = I.STOPC-I.Y0
                sc = f"({C('ns', z)}+SUM({rg('sbc', A_, stop)})/{m.G['price']})"; end = f"MAX(0.01,{w['failr']}*({stop}{BX['cash']}-{w['debt']})/{sc})"
                if k == 'pv': e = f"SUMPRODUCT({rg('cf')},{rg('d'+str(z))})"
                elif k == 'pvs': e = f"SUMPRODUCT({rg('cfs')},{rg('d'+str(z))})"
                elif k == 'net': e = f"{w['cash']}-{w['debt']}+{w['gen']}+{v('pipe')}"
                elif k == 'new': e = w['nn'] if o != 'B' else f"{w['raiseb']}/((1-{w['discb']})*MAX(1,{solve(X, w['n0'])})*{g}^3.35)"
                elif k == 'ns': e = f"{w['n0']}+{C('new', z)}"
                elif k == 'own': e = solve(f"{X}+{w['raiseb']}/{g}^3.35", C('ns', z)) if o == 'B' else f"{C('al', z)}"
                elif k == 'al': e = f"MAX({C('own', z)},{w['ref']}/{g}^{w['td']})" if o == 'B' else f"{end}/{g}^{ks+1.02}" if o == 'C' else solve(f"{X}+{w['raise']}/{g}^{w['td']}", C('ns', z))
                elif k == 'bu': e = C('al', z) if o == 'B' else f"MAX({C('al', z)},{solve(C('net', z)+'+'+C('pvs', z)+'+'+w['raise']+'/'+g+'^'+w['td'], C('ns', z))})"
                elif k == 'v': e = C('al', z) if o == 'B' else f"(1-{w['pb']})*{C('al', z)}+{w['pb']}*{C('bu', z)}"
                elif z: continue
                elif k in ('p5', 'p10', 's5'):
                    n_ = 5 if k != 'p10' else 10; Tt = w['t5'] if n_ == 5 else w['t10']; bb = f"{C('bu', 0)}*{g}^({w['td']}+1)*1.07^({Tt}-{w['td']}-1)"
                    if o == 'C': a_, s5 = f"{end}*1.07^({Tt}-{ks+1.02})", sc
                    else: s5 = f"({C('ns', 0)}+SUMPRODUCT({rg('sbc', A_, yc(I.Y0+n_-1))},1/{rg('pp'+str(n_), A_, yc(I.Y0+n_-1))}))"; a_ = f"MAX(0.01,{solve(xx(str(n_), m, o), s5)})"
                    fb = f"{w['ref']}*1.07^({Tt}-{w['td']})"; e = s5 if k == 's5' else f"IF({C('own', 0)}<{w['ref']}/{g}^{w['td']},{fb},{a_})" if o == 'B' else f"(1-{w['pb']})*{a_}+{w['pb']}*{bb}"
                m.put(ws, SR[k], 2+z, '='+e, ft, bold=k == 'v')
        t_ = RR['trace'][o]; c31 = yc(2031)
        m.checks += [(f'{T}: plain Python gives the same patients, sales, result and cash flow in 2031', f"=AND(ABS({T}!{c31}{BX['n']}-{t_[4][0]:.6f})<0.001,ABS({T}!{c31}{BX['sales']}-{t_[4][1]:.6f})<0.001,ABS({T}!{c31}{BX['eb']}-{t_[4][2]:.6f})<0.001,ABS({T}!{c31}{BX['cf']}-{t_[4][3]:.6f})<0.001)"), (f'{T}: plain Python gives the same worth and share price', f"=AND(ABS({T}!B{SR['v']}-{RR['out'][o]['v']:.8f})<0.0005,ABS({T}!B{SR['p5']}-{RR['out'][o]['p5']:.8f})<0.0005,ABS({T}!B{SR['p10']}-{RR['out'][o]['p10']:.8f})<0.0005)"), (f'{T}: never more people treated than are waiting or than hospitals can take', f"=AND(SUMPRODUCT(--({T}!{rg('n')}>{T}!{rg('wait')}+0.001))=0,SUMPRODUCT(--({T}!{rg('n')}>{T}!{rg('cap')}+0.001))=0)"), (f'{T}: all treated up to any year never exceed those waiting at launch plus new ones', '=AND('+','.join(f"SUM({T}!${A_}{BX['n']}:{yc(y)}{BX['n']})<={T}!{A_}{BX['wait']}+{y-I.Y0}*{w['new']}*{VI['fit', o]}*{VI['yes', o]}+0.001" for y in YR)+')'), (f'{T}: a buyer never pays less than going alone is worth', f"={T}!B{SR['bu']}>={T}!B{SR['al']}")]
        if o == 'C': m.checks.append((f"{T}: sales never reach a mature seller's size", f"=SUM({T}!{rg('mat')})=0"))
        if o != 'C': m.checks.append((f'{T}: cash never runs out', f"=MIN({T}!{rg('cash')})>0"))
        ws.column_dimensions['A'].width = 52
        for c in 'BCDE': ws.column_dimensions[c].width = 13
        for y in YR: ws.column_dimensions[yc(y)].width = 9
        ws.freeze_panes = 'B5'
    return f
def xx(k, m, o):       # worth of all shares at the end of 2031 or 2036
    n_ = int(k); c, d = yc(I.Y0+n_-1), yc(I.Y0+n_); g = f"(1+{RATE(m, 0)})"; Tt = W['t5'] if n_ == 5 else W['t10']; return f"{c}{BX['cash']}+{VI['pipe', o]}*{g}^{Tt}+SUMPRODUCT(${d}${BX['cf']}:${Z_}${BX['cf']},${d}${BX['d0']}:${Z_}${BX['d0']})*{g}^{Tt}"
def p0(k, m, o): return f"({xx(k, m, o)})/$B${SR['ns']}".replace(f"{yc(I.Y0+int(k)-1)}{BX['cash']}", f"${yc(I.Y0+int(k)-1)}${BX['cash']}")

CX = {}
def cases_tab(m, ws):
    m.title('Cases', 'From five futures to three cases', 'US$ a share today. Bear = A and C. Base = D and B. Bull = E. The odds come from the World tab.'); w = W; r = 4; m.X = {}; X = m.X; head = ['Future', *ZL, 'Chance', 'Price end 2031', 'Price end 2036', 'Alone', 'With a buyer', 'Case']; m.head(ws, r, head); RO = {}
    for o, c in (('A', 'Bear'), ('C', 'Bear'), ('B', 'Base'), ('D', 'Base'), ('E', 'Bull')):
        r += 1; RO[o] = r; m.put(ws, r, 1, f'{o}. {I.OUT[o]}')
        for z in range(3): m.put(ws, r, 2+z, f"={w['ref']}/(1+{RATE(m, z)})^{w['td']}" if o == 'A' else f"=Out_{o}!{ZC[z]}{SR['v']}", 'px')
        m.put(ws, r, 5, '='+w['q'+o], 'p1'); [m.put(ws, r, 6+j, f"={w['ref']}*1.07^({w[t]}-{w['td']})" if o == 'A' else f"=Out_{o}!B{SR[k]}", 'px') for j, (k, t) in enumerate((('p5', 't5'), ('p10', 't10')))]; [m.put(ws, r, 8+j, f'=B{r}' if o == 'A' else f"=Out_{o}!B{SR[k]}", 'px') for j, k in enumerate(('al', 'bu'))]; m.put(ws, r, 10, c)
        for k, cc in (('v', 'B'), ('q', 'E'), ('p5', 'F'), ('al', 'H'), ('bu', 'I')): X[f'{k}_{o}'] = f'Cases!${cc}${r}'
    r += 2; m.put(ws, r, 1, 'A buyer before the decision: chance times the extra it pays'); bump = f'Cases!$B${r}'; m.put(ws, r, 2, f"={w['bidp']}*{w['td']}*({w['bidx']}-1)", 'p2' if 'p2' in F else 'p1'); m.put(ws, r, 5, '3% a year at 1.65 times my own worth, for four months', italic=True)
    r += 2; m.head(ws, r, ['Case', *ZL, 'Chance', 'Price end 2031', 'Price end 2036'])
    for n in CASES:
        r += 1; CX[n] = r; a = I.MAP[n]; m.put(ws, r, 1, n, bold=True); q = '+'.join(f'$E${RO[o]}' for o in a)
        for j, c in enumerate('BCDFG'): e = '('+'+'.join(f'$E${RO[o]}*{c}{RO[o]}' for o in a)+f')/({q})'; m.put(ws, r, (2, 3, 4, 6, 7)[j], f'={e}'+(f'*(1+{bump})' if j < 3 else ''), 'px', bold=j == 0)
        m.put(ws, r, 5, '='+q, 'p1'); X['val_'+n] = f'Cases!$B${r}'; b = RR['cases'][CASES.index(n)]
        m.checks += [(f'{n}: value equals the scenario value', f"=ABS(Cases!B{r}-{m.val(n, 'val')})<0.0001"), (f'{n}: plain Python gives the same value and prices', f"=AND(ABS(Cases!B{r}-{b['val']:.8f})<0.0005,ABS(Cases!F{r}-{b['p5']:.8f})<0.0005,ABS(Cases!G{r}-{b['p10']:.8f})<0.0005)")]
    r += 1; m.put(ws, r, 1, 'Weighted', bold=True); a, b = CX['Bear'], CX['Bull']; [m.put(ws, r, j, f'=SUMPRODUCT({c}{a}:{c}{b},$E{a}:$E{b})', 'px', bold=True) for j, c in ((2, 'B'), (3, 'C'), (4, 'D'), (6, 'F'), (7, 'G'))]; CX['w'] = r
    r += 2; m.sec(ws, r, 'What it means', 8); g = f"(1+Base!$D${m.sr['wacc']})^{w['td']}"
    for k, lab, f, ft in (('app', 'Approved: average worth today', f"=(E{RO['C']}*B{RO['C']}+E{RO['D']}*B{RO['D']}+E{RO['E']}*B{RO['E']})/{w['papp']}", 'px'), ('nay', 'Refused: average worth today', f"=(E{RO['A']}*B{RO['A']}+E{RO['B']}*B{RO['B']})/(1-{w['papp']})", 'px'), ('mv', 'Market value on all shares ($m)', f"={m.named['mktcap']}", 'm0'), ('cps', 'Cash less the loan, a share, 30 September 2026', f"=(768.4-{w['debt']})/{w['n0']}", 'px'), ('buyer', 'Part of the weighted value that comes from buyers', f"={RR['buyer']:.6f}", 'px'), ('half', "Odds that it is worth less than half of today's price today", f"={RR['half']:.6f}", 'p'), ('up', "Odds that it is worth more than today's price today", f"={RR['up']:.6f}", 'p')): r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 2, f, ft); X[k] = f'Cases!$B${r}'
    for k in ('ref', 'pa', 'nn', 'cash'): X[k] = W[k]
    for o in 'CDE':
        for k in ('n', 'x', 'sales', 'eb', 'wait', 'cap', 'cash'):
            for y in (2027, 2028, 2029, 2031, 2033): X[f'{k}{o}{y}'] = f'Out_{o}!${yc(y)}${BX[k]}'
        X['mx'+o] = f"MAX(Out_{o}!${A_}${BX['sales']}:${Z_}${BX['sales']})"; X['mn'+o] = f"MAX(Out_{o}!${A_}${BX['n']}:${Z_}${BX['n']})"; X['s5'+o] = f"Out_{o}!$B${SR['s5']}"; X['cum'+o] = f"SUM(Out_{o}!${A_}${BX['n']}:${yc(2036)}${BX['n']})"
    ws.column_dimensions['A'].width = 62
    for c in 'BCDEFGHIJ': ws.column_dimensions[c].width = 15
    ws.freeze_panes = 'B5'; statements(m)

def statements(m):
    """Statements: each case is the average of its futures by their odds, as if no buyer came. A refusal follows the wind-down plan; few patients stops at the end of 2029."""
    pos, col = m.pos, m.col; fq = lambda i: L(col['fq', i]); lastA = L(col['aq', m.ppy-1]); w = W
    for n in CASES:
        s = m.sheets[n]; T = {'Bear': [('A', w['qA']), ('C', w['qC'])], 'Base': [('D', w['qD']), ('A', w['qB'])], 'Bull': [('E', w['qE'])]}[n]; tot = '('+'+'.join(q for _, q in T)+')'; wt = {o: f'{q}/{tot}' for o, q in T}; run = [o for o in wt if o != 'A']
        on = lambda o, y: not (o == 'C' and I.Y0+y-1 > I.STOPC); G = lambda o, k, y: f'Out_{o}!{yc(I.Y0+y-1)}{BX[k]}'; mix = lambda k, y: '+'.join(f'{wt[o]}*{G(o, k, y)}' for o in run if on(o, y)) or '0'
        ia = {y: (I.SGA['A'][y-1]*1.02**(y-1), I.RD['A'][y-1]*1.02**(y-1), I.SBC['A']*1.02**(y-1)*(1 if y < 3 else .5)) for y in range(1, m.Y)}; aa = lambda j, y: f"+{wt['A']}*{ia[y][j]:.4f}" if 'A' in wt else ''
        for y in range(m.Y):
            cc = col['fy', y]; put = lambda k, f, ft='m': m.put(s, pos[k], cc, f, ft); hem = 5.3 if y == 0 else 21.0
            put('rev_hem_d', hem); put('cost_pass', hem)
            if y == 0: put('rev_amt_d', 0); put('cost_make', 0); put('cost_sg', 21.6); put('cost_rd', 32.0); [put(k, 0) for k in ('w_n', 'w_x', 'w_eb')]; put('eq_raise', 0); continue
            put('rev_amt_d', '='+mix('sales', y)); put('cost_make', '='+mix('cg', y)); sh = lambda o: f"{G(o, 'cut', y)}*{G(o, 'sg', y)}/({G(o, 'sg', y)}+{G(o, 'rd', y)}+{G(o, 'tc', y)})"
            put('cost_sg', '='+('+'.join(f"{wt[o]}*({G(o, 'sg', y)}-{sh(o)}-{G(o, 'sbc', y)}/2)" for o in run if on(o, y)) or '0')+(aa(0, y)+(f"-{wt['A']}*{ia[y][2]/2:.4f}") if 'A' in wt else '')); put('cost_rd', '='+('+'.join(f"{wt[o]}*({G(o, 'rd', y)}+{G(o, 'tc', y)}-({G(o, 'cut', y)}-{sh(o)})-{G(o, 'sbc', y)}/2)" for o in run if on(o, y)) or '0')+(aa(1, y)+(f"-{wt['A']}*{ia[y][2]/2:.4f}") if 'A' in wt else ''))
            for k, a in (('w_n', 'n'), ('w_x', 'x'), ('w_eb', 'eb')): put(k, '='+mix(a, y), 'n1' if a != 'eb' else 'm')
            put('eq_raise', '='+'+'.join(f"{w['raise']}*{wt[o]}" for o in run) if y == 1 else 0)
        per = [('fq', i) for i in range(m.nq)]+[('fy', y) for y in range(3, m.Y)]
        def flow(k, fn):
            for kd, i in per: m.put(s, pos[k], col[kd, i], f'=({fn(m.qfy[i])})/{fq(i)}$7' if kd == 'fq' else f'={fn(i)}', 'm')
        flow('sbc', lambda y: '5.4' if y == 0 else mix('sbc', y)+aa(2, y)); flow('tax', lambda y: '0.5' if y == 0 else mix('tax', y)); flow('nol_use', lambda y: '0' if y == 0 else mix('use', y))
        for kd, i in per:      # shares: today's, plus the sale at the market price after approval, plus stock pay at the market price path
            y = m.qfy[i] if kd == 'fq' else i; cc = col[kd, i]; prev = w['n0'] if kd == 'fq' and i == 0 else f"{(fq(i-1) if kd == 'fq' else L(col['fy', i-1]))}{pos['sh']}"; div = f'/{m.ppy}' if kd == 'fq' else ''
            pay = '+'.join(f"{wt[o]}*{G(o, 'sbc', y)}/{G(o, 'pp5' if y <= 5 else 'pp10', y) if o != 'C' else m.G['price']}" for o in run if y and on(o, y)) or '0'; m.put(s, pos['sh'], cc, w['n0'] if False else f"={prev}"+(f"+({pay}){div}" if y else '')+(f"+{w['nn']}*({'+'.join(wt[o] for o in run)})" if kd == 'fq' and y == 1 and (i-m.stub) == 1 else ''), '#,##0.0')
        for k in ('inv', 'ap', 'oca', 'cl', 'ocl', 'ar'):
            for kd, i in per:
                y = m.qfy[i] if kd == 'fq' else i; j = (i-m.stub) % m.ppy+1 if kd == 'fq' else 0; add = '' if k != 'ar' or y == 0 else (f"+{w['wc']}*(({mix('sales', y-1) if y > 1 else '0'})+(({mix('sales', y)})-({mix('sales', y-1) if y > 1 else '0'}))*{j}/{m.ppy})" if kd == 'fq' else f"+{w['wc']}*({mix('sales', y)})")
                m.put(s, pos[k], col[kd, i], f'={lastA}{pos[k]}{add}', 'm')
            m.put(s, pos[k+'_p'], 1, 'Held at the last amount'+(', plus 12% of AMT-130 sales' if k == 'ar' else '')); [m.put(s, pos[k+'_p'], col[kd, i], None) for kd, i in per]
        A = m.A[n]; rr = lambda k: int(A[k].split('$')[-1])
        for k, y, a in (('5', 5, 'F'), ('10', 10, 'G')): fy = L(col['fy', y]); m.put(s, rr('p'+k), 4, f"=MAX(0.01,Cases!{a}{CX[n]})", 'px'); m.put(s, rr('p'+k), 5, 'Average of the futures in this case, from the Cases tab', italic=True); m.put(s, rr('e'+k), 1, f'Year-{k} business value implied by that price (shown only)'); m.put(s, rr('e'+k), 4, f"=D{rr('p'+k)}*{fy}{pos['sh']}-{fy}{pos['cash']}+{fy}{pos['debt']}", 'm'); m.put(s, rr('e'+k), 5, '')
        s.row_dimensions.group(9, 8+len(m.c['scalars']), outline_level=1, hidden=True); s.sheet_properties.outlinePr.summaryBelow = False
        m.put(s, 2, 1, m.c['case_story'][n]+'  [Constants are folded: click + at the left edge. Statements are the average of the futures in this case, by their odds, as if no buyer came.]')
        f0, fZ = L(col['fy', 0]), L(col['fy', m.Y-1]); m.checks += [(f'{n}: the engine did not have to add shares on its own', f"=SUM({n}!{f0}{pos['raise_x']}:{fZ}{pos['raise_x']})<0.01"), (f'{n}: cash at the end of 2026 is within 4 of the World tab', f"=ABS({n}!{f0}{pos['cash']}-{w['cash']})<4")]
        if n == 'Bull':
            c31 = L(col['fy', 5]); m.checks.append(('Bull: statement cash in 2031 ties to the Out_E tab within 3%', f"=ABS(Bull!{c31}{pos['cash']}/(Out_E!{yc(2031)}{BX['cash']}-{w['gen']}*(1+{w['yld']})^5)-1)<0.03"))

EV = [('win', 'Approved by 1 May 2027'), ('lose', 'Refused')]
def events(m, ws):
    m.title('Events', 'What the FDA decision would do to my buying range', 'US$ a share in the money of 1 May 2027. Typed in from independent_check.py. After an approval the odds of the big idea rise to 2.5%. After a refusal they are zero.'); r = 4; X = m.X; m.head(ws, r, ['Result', 'Chance', 'Start buying, from', 'Start buying, middle', 'Start buying, up to', 'Up to, without the big idea'])
    for k, lab in EV:
        r += 1; z = RR[k]['start']; m.put(ws, r, 1, lab, bold=True)
        for j, (v, f, x) in enumerate((('='+W['papp'] if k == 'win' else f"=1-{W['papp']}", 'p', 'c'), (z[0], 'px', 'l'), (z[1], 'px', 'm'), (z[2], 'px', 'h'), (RR['noidea_win']['start'][2] if k == 'win' else z[2], 'px', 'n'))): m.put(ws, r, 2+j, v, f, None if str(v)[0] == '=' else BLUE); X[f'e_{k}_{x}'] = f'Events!${"BCDEF"[j]}${r}'
    r += 2; m.sec(ws, r, 'Stricter test: use, price, and pills with the trial drawn apart (27 mixes)', 6); r += 1; m.head(ws, r, ['', 'Weighted value', 'Start buying, from', 'Middle', 'Start buying, up to'])
    for k, lab in (('strict', 'Today'), ('strict_win', 'After an approval')):
        r += 1; z = RR[k]; m.put(ws, r, 1, lab)
        for j, (v, x) in enumerate(((z['v'], 'v'), (z['start'][0], 'l'), (z['start'][1], 'm'), (z['start'][2], 'h'))): m.put(ws, r, 2+j, v, 'px', BLUE); X[f'{k}_{x}'] = f'Events!${"BCDE"[j]}${r}'
    m.checks.append(('Events: an approval lifts the range', '=Events!E5>Events!E6')); ws.column_dimensions['A'].width = 60
    for c in 'BCDEF': ws.column_dimensions[c].width = 20

ONE = [('Zolgensma', 1370, 'Yes, Spinraza', 'Good', 'Yes'), ('Elevidys', 899, 'No', 'Middling', 'Yes'), ('Casgevy', 317, 'No', 'Middling', 'Yes'), ('Zynteglo', 17, 'No', 'Few', 'Yes'), ('Lyfgenia', None, 'No', 'Few', 'No: same disease as Casgevy'), ('Hemgenix', None, 'Yes', 'Few', 'No'), ('Roctavian', None, 'Yes', 'Few', 'No'), ('Beqvez', None, 'Yes', 'Few', 'No')]
FAILS = [('ProQR', 54.6, 117.7), ('Praxis', 105.5, 123.7), ('Relmada', 100.6, 132.4), ('Oramed', 134.3, 153.7), ('Kodiak', 133.5, 285.5), ('Mersana', 235.9, 183.9), ('AlloVir', 87.1, 140.5), ('AN2', 69.0, 104.5), ('Fulcrum', 215.7, 241.0), ('Atea', 268.3, 454.7), ('Alector', 238.3, 196.7), ('Tenax', 69.5, 113.7)]
CRL = [('Replimune, July 2025', 12.33, 2.81, 219, 356.6, 'Approved in August 2026, after a second refusal'), ('Replimune, April 2026', 4.76, 1.70, 141, 185.6, 'Same drug'), ('Capricor, July 2025', 11.40, 7.64, 349, 122.8, 'Refused again in November 2026'), ('Capricor, November 2026', 7.59, 1.92, 111.6, 197.6, ''), ('Regenxbio, February 2026', 10.31, 8.85, 457, 241, 'Has other drugs'), ('Biohaven, November 2025', 13.95, 8.34, None, None, 'Outside comparison. Little net cash'), ('Applied Therapeutics, November 2024', 8.57, 2.03, None, None, '')]
def odds(m, ws):
    m.title('Odds', 'Where the odds come from', 'Lists with a stated rule, losers in.'); X = m.X; r = 4; pre = list(csv.DictReader(open(P/'precedents.csv')))
    m.head(ws, r, ['A. First decision of the FDA on 27 gene therapies', 'First answer', 'Main proof against an outside group', 'Later']); a = r+1
    for x in pre: r += 1; m.put(ws, r, 1, x['therapy']); m.put(ws, r, 2, 'approved' if x['first_decision'].startswith('approved') else 'refused'); m.put(ws, r, 3, 'yes' if x['main_proof_against_outside_group'] == 'yes' else 'no'); m.put(ws, r, 4, x['outcome'] if x['first_decision'] == 'refused' else '')
    b = r
    for lab, f, k in (('Approved first time', f'=COUNTIF(B{a}:B{b},"approved")/COUNTA(B{a}:B{b})', 'o_all'), ('   with an outside comparison group', f'=COUNTIFS(B{a}:B{b},"approved",C{a}:C{b},"yes")/COUNTIF(C{a}:C{b},"yes")', 'o_out'), ('What I use', '='+W['papp'], 'o_me')): r += 1; m.put(ws, r, 1, lab, bold=True); m.put(ws, r, 2, f, 'p', bold=True); X[k] = f'Odds!$B${r}'
    for t in ('Below the list. The four-year main goal missed (p = 0.144), 12 to 15 people were compared with outside patients, and the FDA doubted that comparison in late 2025. Biohaven was refused in November 2025 over an outside comparison.', 'Above a coin toss. The FDA accepted the filing with priority review, a second four-year measure slowed by 61%, and later refusals were often reversed.'): r += 1; m.put(ws, r, 1, t, italic=True)
    r += 2; m.head(ws, r, ['B. One-time therapies with more than about 1,000 possible US patients', 'Best year, $m', 'Good older drug?', 'Group', 'In the corrected count?']); a = r+1
    for x in ONE: r += 1; [m.put(ws, r, 1+j, z if z is not None else 'not reported apart, small', 'm0' if j == 1 else None, BLUE if j == 1 and z else None) for j, z in enumerate(x)]
    b = r; r += 1; m.head(ws, r, ['', 'Few', 'Middling', 'Good'])
    for lab, fn in (('All eight', lambda g: f'=COUNTIF($D${a}:$D${b},"{g}")/COUNTA($D${a}:$D${b})'), ('The corrected count', lambda g: f'=COUNTIFS($D${a}:$D${b},"{g}",$E${a}:$E${b},"Yes")/COUNTIF($E${a}:$E${b},"Yes")')): r += 1; m.put(ws, r, 1, lab); [m.put(ws, r, 2+j, fn(g), 'p') for j, g in enumerate(('Few', 'Middling', 'Good'))]
    r += 1; m.put(ws, r, 1, 'What I use after an approval', bold=True); [m.put(ws, r, 2+j, '='+W['s'+o], 'p', bold=True) for j, o in enumerate('CDE')]; r += 1; m.put(ws, r, 1, 'What I use lies halfway between my odds before the review (35 / 45 / 20) and the corrected count. Zolgensma stays in: it did well against an older rival, so a rival is no excuse. A therapy that did poorly against a good rival says little about a disease with none. Groups by best year: over $1,300m good, $300m to $1,300m middling, less is few. Casgevy is nine months of 2026 at $218m plus a last quarter like the third. Sources: data/processed/ramps.csv. The hemophilia drugs: biopharmadive.com, 5 December 2025, "weak uptake", one withdrawn.', italic=True)
    r += 2; m.head(ws, r, ['C. Can hospitals do it?', 'Few', 'Middling', 'Wide'])
    for lab, fn, f in (('US patients in the best year', lambda o: '='+X['mn'+o], 'i'), ('Hospitals in 2031', lambda o: f"=Out_{o}!{yc(2031)}{BX['cen']}", 'i'), ('Operations a hospital a year, 2031', lambda o: f"=Out_{o}!{yc(2031)}{BX['ops']}", 'n1'), ('Hours in the operating room a week, each hospital, at 15 hours', lambda o: f"=Out_{o}!{yc(2031)}{BX['ops']}*15/50", 'n1'), ('People treated by 2036, share of the 40,000 with symptoms today', lambda o: f"={X['cum'+o]}/{W['sick']}", 'p1')): r += 1; m.put(ws, r, 1, lab); [m.put(ws, r, 2+j, fn(o), f) for j, o in enumerate('CDE')]; X.update({f'h{r}_{o}': f'Odds!${"BCD"[j]}${r}' for j, o in enumerate('CDE')})
    for o, c in zip('CDE', 'BCD'): X['pen'+o] = f'Odds!${c}${r}'; X['hrs'+o] = f'Odds!${c}${r-1}'
    r += 1; m.put(ws, r, 1, "For scale: Yale, a large center, does just over 50 shorter brain-implant operations a year. Casgevy treated 64 people in its second full year. Zolgensma's best year is about 700 patients at $2m each.", italic=True)
    r += 2; m.head(ws, r, ['D. Drug firms after a failed main result: market value against cash less debt, 90 to 180 days later (companies/PRTA)', 'Market value / cash', 'Market value', 'Cash less debt']); a = r+1
    for nm, mv, nc in FAILS: r += 1; m.put(ws, r, 1, nm); m.put(ws, r, 3, mv, 'm', BLUE); m.put(ws, r, 4, nc, 'm', BLUE); m.put(ws, r, 2, f'=C{r}/D{r}', 'n2')
    b = r; r += 1; m.put(ws, r, 1, 'Middle, then average', bold=True); m.put(ws, r, 2, f'=MEDIAN(B{a}:B{b})', 'n2'); m.put(ws, r, 3, f'=AVERAGE(B{a}:B{b})', 'n2'); X['fmed'] = f'Odds!$B${r}'; r += 1; m.put(ws, r, 1, 'A longer list of 48 (companies/RNAC): middle, average without the extremes'); m.put(ws, r, 2, .87, 'n2', BLUE); m.put(ws, r, 3, .94, 'n2', BLUE); r += 1; m.put(ws, r, 1, 'What I use', bold=True); m.put(ws, r, 2, '='+W['failr'], 'n2', bold=True)
    r += 2; m.head(ws, r, ['E. Drug stocks around a refusal by the FDA', 'Close before', 'Close after', 'Change', 'Market value after, $m', 'Cash less debt, $m', 'Value / cash', 'Note']); a = r+1
    for nm, x, y, mv, nc, t in CRL:
        r += 1; m.put(ws, r, 1, nm); m.put(ws, r, 2, x, 'px', BLUE); m.put(ws, r, 3, y, 'px', BLUE); m.put(ws, r, 4, f'=C{r}/B{r}-1', 'p'); m.put(ws, r, 8, t)
        if mv: m.put(ws, r, 5, mv, 'm0', BLUE); m.put(ws, r, 6, nc, 'm0', BLUE); m.put(ws, r, 7, f'=E{r}/F{r}', 'n2')
    X['crl'] = f'Odds!$D${r+1}'; m.put(ws, r+1, 1, 'Middle', bold=True); m.put(ws, r+1, 4, f'=MEDIAN(D{a}:D{r})', 'p'); m.put(ws, r+1, 7, f'=MEDIAN(G{a}:G{r})', 'n2'); r += 1
    r += 2; m.head(ws, r, ['F. What changes the word (one input at a time)', 'Watch through an approval from', 'Watch by price from', 'Start buying from', 'Fair value equals the price at', 'Mine'])
    for k, x in RR['flips'].items():
        r += 1; m.put(ws, r, 1, x['label']); ft = 'p' if k in ('papp', 'wide') else '0.00"x"'
        for c, z in ((2, 'event'), (3, 'watch'), (4, 'start'), (5, 'fair')): m.put(ws, r, c, x[z] if x[z] is not None else 'never', ft, BLUE); X[f'fl_{k}_{z}'] = f'Odds!${L(c)}${r}'
        m.put(ws, r, 6, x['mine'], ft)
    ws.column_dimensions['A'].width = 92
    for c in 'BCDEFG': ws.column_dimensions[c].width = 19
    ws.column_dimensions['H'].width = 50

def whatif(m, ws):
    m.title('WhatIf', 'One change at a time', 'US$ a share. Typed in from independent_check.py, a second calculation in plain Python. The first line must equal the model.'); r = 4; m.head(ws, r, ['Change', *CASES, 'Weighted value', 'Fair value, with the big idea', 'Change', 'Start buying, from', 'Start buying, up to', 'Price against that range', 'Up to, after an approval', 'Word']); p = m.G['price']
    for k, lab, v in RR['runs']:
        r += 1; m.put(ws, r, 1, lab); [m.put(ws, r, 2+j, x, 'px', BLUE) for j, x in enumerate(v[:4])]; m.put(ws, r, 6, v[5], 'px', BLUE); m.put(ws, r, 7, f'=F{r}-$F$5', 'px'); m.put(ws, r, 8, v[4], 'px', BLUE); m.put(ws, r, 9, v[6], 'px', BLUE); m.put(ws, r, 10, f'=IF({p}>1.25*I{r},"Too dear",IF({p}>I{r},"Within 25%",IF({p}>H{r},"Start buying","Buy more")))'); m.put(ws, r, 11, v[7], 'px', BLUE); m.put(ws, r, 12, f'=IF({p}<=H{r},"Buy more",IF({p}<=I{r},"Start buying",IF(OR({p}<=1.25*I{r},K{r}>={p}),"Watch","Avoid")))')
        for q, c in (('e', 'B'), ('b', 'C'), ('u', 'D'), ('w', 'E'), ('f', 'F'), ('l', 'H'), ('t', 'I'), ('g', 'K')): m.X[f't{q}_{k}'] = f'WhatIf!${c}${r}'
    me, pv, cw = I.FRONT['odds'], RR['idea']['pv'], CX['w']; yr = f"((DATE(2031,12,31)-{m.G['valdate']})/365.25)"; fv = lambda c: f'({me}*{pv:.8f}+(1-{me})*Cases!{c}{cw})'
    m.checks += [('Plain Python equals the workbook in every case', '=AND('+','.join(f"ABS(WhatIf!{c}5-Cases!B{CX[n]})<0.0005" for c, n in zip('BCD', CASES))+')'), ('Plain Python gives the same buying range', f"=AND(ABS(WhatIf!I5-MIN({fv('D')},({me}*{pv}*(1+{I.WACC})^{yr}+(1-{me})*Cases!F{cw})/1.07^{yr}))<0.0005,ABS(WhatIf!F5-{fv('B')})<0.0005,ABS(WhatIf!H5-MIN({fv('C')},0.75*WhatIf!I5))<0.0005)")]; ws.column_dimensions['A'].width = 66
    for c in 'BCDEFGHIJKL': ws.column_dimensions[c].width = 15
    for n in CASES:
        for k in XK_:
            tgt = m.X.get(k)
            if tgt: m.put(m.sheets[n], m.pos['z_'+k], m.col['fy', 0], '='+tgt, 'n2')
            else: print('missing X key', k)
XK_ = [f'{k}_{o}' for k in ('v', 'q', 'p5', 'al', 'bu') for o in 'ABCDE']+['app', 'nay', 'mv', 'cps', 'buyer', 'half', 'up', 'ref', 'pa', 'nn', 'cash']+[f'{k}{o}{y}' for o in 'CDE' for k in ('n', 'x', 'sales', 'eb', 'wait', 'cap', 'cash') for y in (2027, 2028, 2029, 2031, 2033)]+[k+o for k in ('mx', 'mn', 's5', 'cum', 'pen', 'hrs') for o in 'CDE']+[f'e_{k}_{x}' for k, _ in EV for x in 'clmhn']+[f'{k}_{x}' for k in ('strict', 'strict_win') for x in 'vlmh']+['o_all', 'o_out', 'fmed', 'crl']+[f'fl_{k}_{z}' for k in RR['flips'] for z in ('event', 'watch', 'start', 'fair')]+[f't{q}_{x[0]}' for x in RR['runs'] for q in 'ebuwfltg']

def extra_charts():
    ch = sys.modules.get('charts')
    if ch is None or getattr(ch, '_qure', False): return
    base = ch.run; ch._qure = True
    def run(t):
        base(t)
        if t == 'QURE': draw(ch)
    ch.run = run
def draw(ch):
    plt = ch.plt; r = json.loads((P/'results.json').read_text()); out = HERE/'charts'; B = r['rows']['Base']; f0 = r['fyl'][0]; z = lambda k: B['z_'+k][f0]; zn = RR['zone']['start']
    f, a = plt.subplots(figsize=(7.4, 3.1)); rows = [('Refused\n1 May 2027, 40%', z('e_lose_l'), z('e_lose_h'), ch.C[1]), ('Today', zn[0], zn[2], ch.C[0]), ('Approved\n1 May 2027, 60%', z('e_win_l'), z('e_win_h'), '#0f9d7a')]
    for i, (lab, lo, hi, c) in enumerate(rows): a.bar(i, hi-lo, bottom=lo, width=.45, color=c); a.text(i, lo-.5, f"\\${lo:.2f} to \\${hi:.2f}", ha='center', va='top', fontsize=9)
    a.axhline(r['price'], color=ch.INK, lw=1.1, ls='--'); a.text(.5, r['price']+.5, f"price today \\${r['price']:.2f}", fontsize=9); a.set_xticks(range(3)); a.set_xticklabels([x[0] for x in rows], fontsize=9); a.set_ylim(0, 24); a.set_ylabel('US\\$ a share'); a.grid(axis='x', visible=False); a.set_title('My start-buying range today and after the FDA decision', fontsize=10); f.tight_layout(); plt.savefig(out/'events.png'); plt.close()
    f, ax = plt.subplots(1, 2, figsize=(7.4, 3.0)); yy = list(range(2027, 2040))
    for o, n, lab in (('C', 'Bear', 'Few patients'), ('D', 'Base', 'Middling'), ('E', 'Bull', 'Wide use')):
        t = RR['trace'][o]; last = I.STOPC-I.Y0+1 if o == 'C' else len(yy)
        for j, a in enumerate(ax): a.plot(yy[:last], [x[j] for x in t[:last]], color=ch.CASE[n], lw=2, label=lab)
    ax[0].set_title('US patients a year, if approved', fontsize=9.5); ax[1].set_title('World sales, US\\$ m, if approved', fontsize=9.5); ax[0].legend(fontsize=8, loc='upper right'); [a.set_ylim(0) for a in ax]; [a.set_xticks(range(2027, 2040, 3)) for a in ax]; f.tight_layout(); plt.savefig(out/'patients.png'); plt.close()

VERDICT = 'WATCH, only just. If the FDA says yes by 1 May 2027 my range would reach $16.69 to $22.26. Buy interest today starts near $16'
def config():
    extra_charts(); H, src = history(); q = H['Q']['2026-09-30']; date, price = market.close('QURE'); assert (str(date), price) == (str(I.VAL), I.PRICE), (date, price); ser = []; assert abs(q['cash']-769.96) < .1, q['cash']; o_ = RR['out']; pr_ = [x['prob'] for x in RR['cases']]
    def s(k, lab, why, so=JUDG, v=0, u='$m', f='m'): ser.append((k, lab, u, f, v if isinstance(v, (list, dict)) else [v]*11, why, so))
    c = lambda k, lab, u, f, why, so, v: (k, lab, u, f, v, why, so); nu = lambda k, lab, f, v: (k, lab, 'x', f, v, 'Not used', JUDG)
    s('sbc_pct', 'Stock pay (set on the scenario sheet)', '17.7 in 2025', K25); s('capex_core_d', 'Capital spending', '0.4 in 2025', K25, [.3]+[2]*10); s('dep_core_r', 'Depreciation rate', 'About 0.9 a quarter on 9.9', Q3, .3, '%', 'p'); s('amort_d', 'Amortization', 'About 4 a quarter in the third quarter of 2026', Q3, [2.5]+[8]*10); s('eq_raise', 'New shares sold (from the World tab, times the odds)', 'See the World tab'); s('draw_note', 'Loan drawn', 'None in my plan', Q3); s('repay_note', 'Loan repaid', 'Due October 2030', Q3, [0, 0, 0, 0, 50.345]+[0]*6); s('rate_note', 'Loan rate', 'At least 9.45%', Q3, .0945, '%', 'p1'); s('px_index', 'Share price path (shown only)', 'The share rows use the prices on the Out tabs'  , JUDG, 1, 'x', 'n2'); s('cash_yield', 'Interest earned on cash', 'Judgment', JUDG, .035, '%', 'p1')
    for k, lab in (('ar', 'Receivables'), ('inv', 'Inventory'), ('oca', 'Other current assets'), ('ap', 'Payables'), ('cl', 'Contract liabilities'), ('ocl', 'Other current liabilities')): s(k+'_pct', lab+' (set on the scenario sheet)', 'Not a driver', JUDG, 0, '%', 'p')
    sca = [c('prob', 'Weight of the case', '%', 'p', 'Bear: refused for good 35%, few patients 18%. Base: middling use 29%, late approval 5%. Bull: wide use 13%', 'World tab, section A', [round(x, 6) for x in pr_]), c('wacc', 'Discount rate', '%', 'p', 'House rate for one-drug companies. The odds of approval are counted apart', JUDG, I.WACC), c('tax_rate', 'Tax rate', '%', 'p1', 'Netherlands', JUDG, I.TAX), c('tg', 'Terminal growth (cross-check only)', '%', 'p', 'Protection ends', JUDG, 0.0), c('tm', 'Terminal operating margin (cross-check only)', '%', 'p', 'Not used in the value', JUDG, .1), c('ronic', 'Return on new capital (cross-check only)', '%', 'p', 'Near the discount rate', JUDG, .12),
        *[c(k, lab, '%', 'p', 'Not split', JUDG, x) for k, lab, x in (('dep_cogs', 'Share of depreciation in cost of goods', 0), ('am_cogs', 'Share of amortization in cost of goods', 0), ('sbc_cogs', 'Share of stock pay in cost of goods', 0), ('sbc_rnd', 'Share of stock pay in research', .5))], c('min_cash', 'Engine minimum cash', '$m', 'm', 'Share sales are set on the World tab', JUDG, 0), c('other_claims', 'Other claims', '$m', 'm', 'None', JUDG, 0), c('nol0', 'Old tax losses', '$m', 'm0', '539.2 Dutch, 20.1 US and EUR 59.8m French', K25, I.NOL0),
        nu('exit_metric', 'Exit metric', 'i', 2), nu('exit_eb5', 'Exit EBITDA multiple 5', 'x', 0), nu('exit_s5', 'Exit sales multiple 5', 'x', 0), nu('exit_eb10', 'Exit EBITDA multiple 10', 'x', 0), nu('exit_s10', 'Exit sales multiple 10', 'x', 0), nu('div_ps', 'Dividends per share', 'px', 0), c('w_dcf', 'Weight: DCF', '%', 'p', 'Cross-check only', JUDG, 0), c('w_exit', 'Weight: year-5 exit', '%', 'p', 'Not used', JUDG, 0), c('w_cust', 'Weight: company method', '%', 'p', 'The Out and Cases tabs', JUDG, 1)]
    one = lambda k, lab, u='$m', f='m', **kw: Row(k, lab, u, f, d='=0', agg=None, **kw)
    rows = ['AMT-130, average of the futures in this case', one('w_n', 'US patients treated', '#', 'n1'), one('w_x', 'Patients elsewhere', '#', 'n1'), one('w_eb', 'Operating result of the drug and the company'), one('rev_hem_d', 'Hemgenix royalties'), one('rev_amt_d', 'AMT-130 sales'), one('cost_make', 'Making the drug, and royalties owed'), one('cost_sg', 'Selling and office cost, before stock pay'), one('cost_rd', 'Research and the confirming trial, before stock pay'), one('cost_pass', 'Hemgenix royalties passed on to the lender'), 'Numbers for the memo (first column only)', *[one('z_'+k, k, 'x', 'n2') for k in XK_]]
    costs = [('make', 'Making the drug, and royalties owed', 'cogs', None, None, 'cost_make'), ('sg', 'Selling and office', 'sga', None, None, 'cost_sg'), ('rd', 'Research and trials', 'rnd', None, None, 'cost_rd'), ('pass', 'Hemgenix royalties passed on', 'other', None, None, 'cost_pass')]
    lq = sorted(H['Q'])[-4:]; fr = I.FR
    return dict(ticker='QURE', name='uniQure', cur='USD', gaap='US GAAP', ppy=4, stub=1, last_actual='2026-09-30', price=price, price_date=date, price_src='StockAnalysis daily history (Nasdaq), shared/data/raw/px_QURE.json', fy_label=lambda d: f'FY{d:%y}', segments=SEGS, hist=H, sources=src, xkeys=XK_, verdict=VERDICT,
        inputs_note='The statements are averages of the futures inside each case, by their odds, as if no buyer came. The Hemgenix royalty goes straight to the lender, so it adds nothing for shareholders. Interest that is only added to that royalty debt is left out of the forecast.', ppe_classes=[('core', 'Property and equipment', 'declining')], debt=[('note', 'Hercules loan')], globals=[('open_ppe_core', 'Opening property and equipment', '$m', q['ppe'], 'm', 'Balance sheet 30 September 2026', Q3), ('open_debt_note', 'Opening loan', '$m', q['debt'], 'm', 'Hercules, book value', Q3)], scalars=sca, series=ser,
        qinputs=[('ph_hem', 'Share of annual revenue: Hemgenix', '%', 'p', [1]+[.25]*8, 'Even', JUDG), ('ph_amt', 'Share of annual revenue: AMT-130', '%', 'p', [1, 0, .1, .3, .6, .16, .22, .28, .34], 'Launch in May 2027', JUDG)], driver_rows=rows, costs=costs,
        shares=dict(basic=[('Common shares', I.BASIC, '2026-11-02', Q3), ('Restricted and performance units', I.RSU, '2026-09-30', R15)], deal=0, options=[('Options, average price', I.OPTN, I.OPTK, R15)], converts=[], notes=['All prepaid warrants were exercised in August 2026. No preferred shares or convertible debt.', 'The share sale after an approval is on the World tab.']),
        case_story={'Bear': f'Two futures. Either the FDA refuses the drug for good (35%), and the shares trade below cash like most failed drug firms. Or it is approved but few people choose a day-long brain operation (18%). About 90 a year are treated at the best, costs stay far above sales, and the board gives up at the end of 2029.', 'Base': 'The drug is approved. About 420 Americans have the operation in 2031, at 30 hospitals. Sales reach about $880m and then fall, because the first wave has passed and pills arrive. From 2033 costs are the shares of sales that Krystal and Sarepta report. The case also holds a 5% chance of a late approval, worth little more than winding down.', 'Bull': 'Approval, and doctors trust it. About 990 Americans are treated in 2031, more than any one-time gene therapy has managed. Europe follows. Sales pass $2.3bn. The confirming trial succeeds in most of these futures.'},
        zone_alt=(['Discount rate 2 points higher', 'My discount rate, 11%', 'Discount rate 2 points lower'], lambda m: (f"Cases!C{CX['w']}", f"Cases!D{CX['w']}"), 'The low end uses a 13% discount rate, the high end 9%. The top is also held to the price that still returns 7% a year to 2031 on my own forecast.'),
        val_note='The scenario value is the company method (weight 100%): five futures from the Out tabs, mapped on the Cases tab. The DCF line is a cross-check with no weight.', custom_note='Five futures, weighted by their odds: Cases tab', custom_value=lambda m, si: f"=MAX(0.01,Cases!$B${14+si})",
        extra_tabs={'World': world, **{f'Out_{o}': out_sheet(o) for o in OUTS}, 'Cases': cases_tab, 'Events': events, 'Odds': odds, 'WhatIf': whatif},
        frontier=dict(title='one operation holds back Huntington disease, and the same method works for epilepsy', years=fr['years'], years_why='The confirming trial reads out in December 2032. Treating people before symptoms needs another trial of about four years', story='The drug is given once, before the disease shows. Most new patients in the US and Europe have the operation. The same way of delivering genes to the brain also stops seizures in one hard form of epilepsy.',
            rev=I.FRONT['rev'], rev_why=f"{fr['hd']:,} Huntington patients a year (three quarters of about 3,900 new cases in the US and Europe) at $1.9m, and {fr['ep']:,} epilepsy patients at $0.9m. Zolgensma's best year was $1.37bn, so this is five times the record", margin=fr['margin'], margin_why='Judgment. Few rivals, but costly to make and to teach', mult=fr['mult'], mult_why='Judgment. Protection would be near its end', shares=fr['shares'], shares_why='82m after the first sale in my model, plus stock pay and one more sale', my_odds=I.FRONT['odds'], my_odds_why='Three steps: wide use after approval (13%), it also works before symptoms and most new patients choose it (about 40%), and brain gene therapy works in epilepsy (about 30%). That is about 1.5%. The last two have no source', notes=['Without the big idea the word is the same. See the memo.']),
        reverse=dict(m0=0, m0_why='The true margin is far below zero, which breaks the straight line', s2c=2, s2c_why='Judgment', margins=[.10, .20, .30, .40, .50], verdict=['This tab suits a company with sales. uniQure\'s only revenue is a royalty that goes to a lender.', 'Read the Odds tab, section F, instead.']),
        peers=market.peers(['BEAM', 'CRSP', 'NTLA', 'WVE', 'VRTX']), comps_note='Cross-check only. No multiple is used in my value. None of these firms sells a one-time brain therapy.', comp_gp=round(sum(H['Q'][x]['rev']-H['Q'][x]['cogs'] for x in lq), 1), comp_ebitda=round(sum(H['Q'][x]['ebit_rep']+H['Q'][x]['da'] for x in lq), 1), comp_src='Reported, last four quarters',
        guidance=[('Revenue', 'FY26', None, None, 21.3, '{rev@fy0}', 'm', 'Royalties', FC), ('Revenue', 'FY27', None, None, 116.5, '{rev@fy1}', 'm', 'Analysts expect a fast launch from May. No past one-time therapy in a hospital treated many people in its first months', FC), ('Revenue', 'FY28', None, None, 362.9, '{rev@fy2}', 'm', 'I have about 75 US patients in the first full year in this case. Casgevy treated 64 in its second', FC), ('Revenue', 'FY29', None, None, 596.1, '{rev@fy3}', 'm', 'Same', FC), ('Revenue', 'FY30', None, None, 819.3, '{rev@fy4}', 'm', 'Same', FC)],
        unit_econ=[('US patients treated', 'n1', '{w_n}'), ('Patients elsewhere', 'n1', '{w_x}'), ('AMT-130 sales', 'm', '{rev_amt_d}')], hist_kpis=[], summary_notes=['Read the Cases tab first: five futures and how they make three cases.', 'Assumptions live in inputs.py. After a change there, run independent_check.py, then build.py.'])
