"""Firefly Aerospace (FLY) model configuration. All money in US$ millions. Sources: data/research.md, data/processed/facts.csv, data/raw/fmp_estimates.csv, SEC filings."""
import csv, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'shared/scripts'))
from modelkit import Row, CASES, L, F
from std import standard
import market
P = Path(__file__).parent/'data/processed'
FACT = {r['id']: r for r in csv.DictReader(open(P/'facts.csv'))}
fv = lambda k: float(FACT[k]['value'])
A = 'https://www.sec.gov/Archives/edgar/data/1860160/'
S10Q = A+'000186016026000031/fly-20260930.htm'
R12 = A+'000186016026000031/R12.htm'
R14 = A+'000119312526116309/R14.htm'
REL = A+'000186016026000030/fly-ex99_1.htm'
ASTQ = 'https://www.sec.gov/Archives/edgar/data/1780312/000119312526453759/R27.htm'
ASTP = 'https://www.sec.gov/Archives/edgar/data/1780312/000149315226053004/form424b5.htm'
CALL = 'Q3 2026 earnings call (secondary transcript), see data/research.md'
CALL4 = 'Q4 2025 earnings call (secondary transcript), see data/research.md'
RK = 'companies/RKLB (Neutron base case and call notes)'
JUDG = 'Judgment'
AST_PX = fv('fly_ast_px'); AST_N = 10.0; AST_STK = round(AST_PX*AST_N, 2)
FMPB = 'FMP balance sheet, 2026-12-24; equity matches SEC XBRL'

def history():
    """Corrections to the automatic history, all sourced: deferred revenue tag, 2023 and March 2025 balance sheets (before listing, not in XBRL), 2026 share issue, segment split."""
    H, src = standard('FLY')
    H['A'] = {e: v for e, v in H['A'].items() if e >= '2023'}; H['Q'] = {e: v for e, v in H['Q'].items() if e >= '2024-12-31'}
    src = [s for s in src if (s[1] == 'A' and s[2] >= '2023') or (s[1] == 'Q' and s[2] >= '2024-12-31')]
    note = lambda lab, fr, e, v, why, u: src.append((lab, fr, e, v, 'manual', why, u, '2026-12-24'))
    dc = {'2024-12-31': (108.069, 45.904), '2025-06-30': (82.706, 75.824), '2025-09-30': (95.202, 74.516), '2025-12-31': (116.135, 92.565), '2026-03-31': (146.239, 52.525), '2026-06-30': (151.174, 58.365), '2026-09-30': (171.172, 46.004)}
    bs = {('A', '2023-12-31'): dict(cash=95.146, ar=2.704, inv=.247, oca=149.945-81.945-2.445-2.704-.247, ppe=138.257, intang=0, goodwill=17.097, onca=321.207-149.945-138.257-17.097-10.756, assets_rep=321.207, ap=27.624+16.473, cl=89.404+33.751, debt=.965+95.614, ocl=136.772-27.624-16.473-89.404-.965),
          ('Q', '2025-03-31'): dict(cash=192.274, ar=14.904, inv=0, oca=209.602-176.879-.829-14.904, ppe=155.999, intang=0, goodwill=17.097, onca=439.166-209.602-155.999-17.097-14.566, assets_rep=439.166, ap=36.881+20.072, cl=82.745+50.053, debt=6.633+141.068, ocl=151.038-36.881-20.072-82.745-6.633)}
    rs = {('A', '2023-12-31'): (-504.485, 0), ('Q', '2025-03-31'): (-838.724, 0)}
    for (fr, e), b in bs.items():
        o = H[fr][e]; tl = b['assets_rep']-rs[fr, e][0]; o.update(b)
        # preferred stock sat between liabilities and equity before the IPO: shown in equity, as for later dates. FMP includes it in other long-term liabilities
        pref = {'2023-12-31': 537.039-8.4, '2025-03-31': 917.650-20.0}[e]
        o['equity'] = rs[fr, e][0]+pref; o['oncl'] = b['assets_rep']-o['equity']-b['ap']-b['cl']-b['debt']-b['ocl']
        note('Balance sheet, all lines', fr, e, b['assets_rep'], 'Not tagged in SEC XBRL because the company was private. PP&E here includes leased assets. Preferred stock (my split, about 8 to 20 left as other liabilities) is shown in equity', FMPB)
    for fr in 'AQ':
        for e, o in H[fr].items():
            if e in dc:
                c, n = dc[e]; o['cl'] = c+n; o['ocl'] -= c; o['oncl'] -= n; note('Deferred revenue (current + non-current)', fr, e, c+n, 'XBRL DeferredRevenueCurrent and DeferredRevenueNoncurrent; the standard list looks for another tag', 'SEC company facts')
    for e, g in {'2026-06-30': 184.111}.items():
        o = H['Q'][e]; o['cff_oth'] -= g; o['equity_iss'] = g; note('Common stock issued', 'Q', e, g, 'XBRL ProceedsFromIssuanceOfCommonStock, June 2026 offering before 2.6 of costs', 'SEC company facts')
    for e, x in {'2026-06-30': 3.699}.items():
        o = H['Q'][e]
        if o['acq'] == 0: o['acq'] = x; o['cfi_oth'] += x; note('Acquisitions, net of cash', 'Q', e, x, 'XBRL, Space-ng purchase', 'SEC company facts')
    note('Interest expense, Q4 2025 (negative)', 'Q', '2025-12-31', -1.23, 'Full year less nine months. The 10-K uses a different tag from the quarterly reports (15.92 against 17.15 for nine months). Pretax income still ties', 'SEC company facts')
    # segments. Launch is reported. SciTec inside Spacecraft Solutions is reported only for Nov-Dec 2025; 2026 is my split (see Quality tab)
    lq = {'2025-03-31': 'Q125', '2025-06-30': 'Q225', '2025-09-30': 'Q325', '2025-12-31': 'Q425', '2026-03-31': 'Q126', '2026-06-30': 'Q226', '2026-09-30': 'Q326'}
    sci = {'2025-12-31': 35.168, '2026-03-31': 52.0, '2026-06-30': 58.0, '2026-09-30': 66.0}
    adj = {'2024-12-31': None, '2025-03-31': -47.1, '2025-06-30': -47.9, '2025-09-30': -46.3, '2025-12-31': -57.3, '2026-03-31': -64.7, '2026-06-30': -61.2, '2026-09-30': -69.5}
    rpo = {'2025-06-30': 542.8, '2025-09-30': 723.1, '2025-12-31': 684.9, '2026-03-31': 652.6, '2026-06-30': 563.7, '2026-09-30': 549.3}
    bk = {'2024-12-31': 1098.8, '2025-09-30': 1278.3, '2025-12-31': 1351.1, '2026-03-31': 1293.2, '2026-06-30': 1468, '2026-09-30': 1674}
    al = {'Q': {'2024-12-31': 0, '2025-03-31': 0, '2025-06-30': 1, '2025-09-30': 0, '2025-12-31': 0, '2026-03-31': 1, '2026-06-30': 0, '2026-09-30': 0}, 'A': {'2023-12-31': 2, '2024-12-31': 1, '2025-12-31': 1}}
    for fr in 'AQ':
        for e, o in H[fr].items():
            la = (fv('fly_launch_rev_FY'+e[2:4]) if fr == 'A' else fv('fly_launch_rev_'+lq[e]) if e in lq else None)
            for k in ('sci', 'moon', 'alpha', 'ecl', 'ast'): o['seg_'+k] = 0.0
            if la is None: o['seg_moon'] = None; o['seg_alpha'] = None; o['seg_sci'] = o['seg_ecl'] = o['seg_ast'] = None  # Q4 2024 split not published
            else:
                o['seg_alpha'] = la/1e3; o['seg_sci'] = 35.168 if (fr, e) == ('A', '2025-12-31') else sci.get(e, 0) if fr == 'Q' else 0; o['seg_moon'] = o['rev']-o['seg_alpha']-o['seg_sci']
            if fr == 'Q' and adj.get(e): o['k_adj'] = adj[e]
            if fr == 'A' and e >= '2024': o['k_adj'] = {'2024': -190.6, '2025': -198.6}[e[:4]]
            if e in rpo: o['k_rpo'] = rpo[e]
            if e in bk: o['k_bk'] = bk[e]
            o['k_fl'] = al[fr].get(e, 0)
    for e in ('2026-03-31', '2026-06-30', '2026-09-30'): note('Revenue: SciTec', 'Q', e, sci[e], 'MY ESTIMATE. SciTec is not disclosed in 2026. Set so that what is left for Moon and spacecraft tracks the largest customer (19.6, 48.6, 32.0), which I take to be NASA', 'Quality tab; '+A+'000186016026000031/R10.htm')
    for k, r in FACT.items(): src.append((r['description'], '', r['period_or_asof'], r['value']+' '+r['unit'], r['id'], r['type'], r['source_url'], '2026-12-24'))
    return H, src

BLUE = '0000FF'
class Tab:
    """Small helper for the company tabs."""
    def __init__(s, m, ws, w): s.m, s.ws, s.r, s.X, s.w = m, ws, 3, {}, w
    def sec(s, t, *h): s.r += 1; s.m.sec(s.ws, s.r, t, s.w+2); s.r += 1; s.m.head(s.ws, s.r, [*h])
    def row(s, k, lab, vals, f, why='', bold=False):
        s.r += 1; s.X[k] = s.r; s.m.put(s.ws, s.r, 1, lab, bold=bold)
        for i, v in enumerate(vals):
            if v is not None: s.m.put(s.ws, s.r, 2+i, v, f if not isinstance(f, (list, tuple)) else f[i], None if isinstance(v, str) else BLUE, bold=bold)
        s.m.put(s.ws, s.r, 2+s.w, why)
    def gap(s): s.r += 1

def quality(m, ws):
    m.title('Quality', 'How real are the growth and the backlog?', 'Blue figures are from filings, or marked as my estimate. Black are formulas.'); t = Tab(m, ws, 4); X = t.X
    t.sec('A. Growth with and without the SciTec purchase', 'Item', 'Q3', 'Nine months', 'Full year 2025 vs 2024', '', 'Source or reason')
    t.row('n', 'Revenue as reported, latest period', [110.682, 309.244, 159.855], 'm', 'Q3-26 release; 10-K FY25', True); t.row('p', 'Same period a year earlier, as reported', [30.778, 102.182, 60.792], 'm', 'As above'); t.row('g', 'Reported growth', [f'={c}{X["n"]}/{c}{X["p"]}-1' for c in 'BCD'], 'p')
    t.row('pn', 'Latest period with SciTec owned throughout', [110.682, 309.244, 328.2], 'm', '10-Q pro forma note; 10-K pro forma note'); t.row('pp', 'Earlier period with SciTec owned throughout', [89.5, 248.8, 231.2], 'm', 'As above'); t.row('pg', 'Real growth', [f'={c}{X["pn"]}/{c}{X["pp"]}-1' for c in 'BCD'], 'p', 'The number to use', True)
    t.gap(); t.sec('B. Firm contracts', 'Item', 'Jun-26 quarter', 'Sep-26 quarter', '', '', 'Source or reason')
    t.row('o', 'Firm contract value at the start', [652.6, 563.7], 'm', R12); t.row('c', 'At the end', [563.7, 549.3], 'm', R12); t.row('rv', 'Revenue in the quarter', [117.683, 110.682], 'm', 'Releases'); t.row('a', 'Firm work added', [f'={c}{X["c"]}-{c}{X["o"]}+{c}{X["rv"]}' for c in 'BC'], 'm', 'At most, since some revenue never passes through this figure', True)
    t.row('w', 'NASA lunar awards announced in the quarter', [219, 13], 'm', 'MoonFall 75 and near side 144 in the June quarter; SkyFall 13 in July'); t.row('q', 'Headline backlog, end', [1468, 1674], 'm', 'Digest of the 10-Q (secondary)'); t.row('fs', 'Firm share of the headline', [f'={c}{X["c"]}/{c}{X["q"]}' for c in 'BC'], 'p', '', True)
    t.gap(); t.sec('C. My split of Spacecraft Solutions revenue', 'Item', 'Q1 26', 'Q2 26', 'Q3 26', 'Nine months', 'Source or reason')
    t.row('sp', 'Spacecraft Solutions, reported', [67.627, 108.283, 105.958, f'=SUM(B{t.r+1}:D{t.r+1})'], 'm', R12); t.row('nc', 'Largest customer, probably NASA', [f'=E{t.r+1}-C{t.r+1}-D{t.r+1}', '=0.413*117.683', '=0.289*110.682', '=0.324*309.244'], 'm', 'Customer shares in the 10-Q; the name is withheld. NASA is my inference')
    t.row('s', 'SciTec (MY ESTIMATE)', [52, 58, 66, f'=SUM(B{t.r+1}:D{t.r+1})'], 'm', 'SciTec made about 204 in 2025 (my subtraction from pro forma figures)'); t.row('mo', 'Moon and spacecraft, what is left', [f'={c}{X["sp"]}-{c}{X["s"]}' for c in 'BCDE'], 'm', 'Tracks the largest customer over nine months', True)
    t.gap(); t.sec('D. Alpha: price talked about against price in the backlog', 'Item', 'Low', 'High', '', '', 'Source or reason')
    t.row('mb', 'Launch deals with no mission scheduled, September 2026', [400.3, 400.3], 'm', 'Digest of the 10-Q (secondary)'); t.row('nl', 'Launches in those deals', [30, 23], 'i', 'My guess at the count: "more than 30" launches were under contract at the end of 2025, some of them already scheduled'); t.row('pl', 'Average price per launch', [f'=B{X["mb"]}/B{X["nl"]}', f'=C{X["mb"]}/C{X["nl"]}'], 'm', 'Against about 22 quoted by the chief executive', True)
    ws.column_dimensions['A'].width = 58; ws.column_dimensions['F'].width = 95
    for c in 'BCDE': ws.column_dimensions[c].width = 15

def astdeal(m, ws):
    m.title('AST', 'The AST SpaceMobile engine deal: what is cash, what is stock, what is sales', 'Signed 6 November 2026. No filing by either company up to 24 December confirms that the 400 of cash arrived.'); t = Tab(m, ws, 3); X = t.X
    r = lambda n, k, y: '='+m.ref(n, k, 'fy', y)
    t.sec('A. The parts', 'Part', 'Bear', 'Base', 'Bull', 'Source or reason'); S = lambda k: [f'={n}!$D${m.sr[k]}' for n in CASES]
    t.row('cs', 'Licence: cash promised', [400, 400, 400], 'm', ASTQ); t.row('sh', 'Licence: share of that cash that arrives', S('ast_ok'), 'p', 'Named event in each case'); t.row('st', 'Licence: 10.0m AST shares at the last close', [f'={AST_N}*{AST_PX}']*3, 'm', ASTP+'; up to 4.0m more may come and are not counted')
    t.row('sv', 'Services over about three years, contract', [250]*3, 'm', ASTQ); t.row('hw', '36 engines, contract', [250]*3, 'm', ASTQ)
    t.gap(); t.sec('B. Sales from AST by year', 'Year', 'Bear', 'Base', 'Bull', 'Licence, services and engines')
    for y in range(1, 6): t.row(f'r{y}', m.fyl[y], [r(n, 'rev_ast', y) for n in CASES], 'm')
    t.row('rt', 'Total to '+m.fyl[5], [f'=SUM({c}{X["r1"]}:{c}{X["r5"]})' for c in 'BCD'], 'm', '', True)
    t.gap(); t.sec('C. The stock: when it can be sold', 'Block', 'Shares (m)', 'Value at last close', 'Value today at the base discount rate', 'Source or reason'); wa = f"Base!$D${m.sr['wacc']}"
    for k, lab, n, y in (('l0', 'Free at issue, sold early in 2027', 2.4, .25), ('l1', 'Unlocks about 17 May 2027', 2.533, .4), ('l2', 'Unlocks about 17 November 2027', 2.533, .9), ('l3', 'Unlocks about 17 November 2029', 2.534, 2.9)): t.r += 1; X[k] = t.r; m.put(ws, t.r, 1, lab); m.put(ws, t.r, 2, n, 'n2', BLUE); m.put(ws, t.r, 3, f'=B{t.r}*{AST_PX}', 'm'); m.put(ws, t.r, 4, f'=C{t.r}/(1+{wa})^{y}', 'm'); m.put(ws, t.r, 5, ASTP if k == 'l0' else 'Dates disclosed; the split of the 7.6m locked shares is not. I use three equal blocks')
    t.r += 1; m.put(ws, t.r, 1, 'Total', bold=True); a, b = X['l0'], X['l3']; [m.put(ws, t.r, i, f'=SUM({c}{a}:{c}{b})', f, bold=True) for i, c, f in ((2, 'B', 'n2'), (3, 'C', 'm'), (4, 'D', 'm'))]; q = t.r; m.put(ws, t.r, 5, 'The model sells each block when it unlocks, at the last close, with no price growth. Discounting then does the job of a lock-up discount')
    t.r += 1; m.put(ws, t.r, 1, 'Lock-up discount this implies'); m.put(ws, t.r, 4, f'=1-D{q}/C{q}', 'p'); t.r += 1; m.put(ws, t.r, 1, 'Per Firefly share, before tax'); m.put(ws, t.r, 4, f"=D{q}/{m.named['sh_fd']}", 'px')
    ws.column_dimensions['A'].width = 52; ws.column_dimensions['E'].width = 100
    for c in 'BCD': ws.column_dimensions[c].width = 18

def moon(m, ws):
    m.title('Moon', 'Moon and spacecraft work, mission by mission', 'Contract values are from awards. Percent earned so far is not disclosed: it is my estimate, held to what the reported revenue allows.'); t = Tab(m, ws, 7); X = t.X; rf = lambda k, y: m.ref('Base', k, 'fy', y)
    t.sec('A. Signed missions, base case', 'Mission', 'Contract', 'Earned by Sep 2026 (my estimate)', 'Rest of FY26', *m.fyl[1:4], 'Left after '+m.fyl[3], 'Launch and status')
    for k, lab, v, e0, why in MISSIONS:
        t.r += 1; r = t.r; X[k] = r; m.put(ws, r, 1, lab); m.put(ws, r, 2, v, 'm', BLUE); m.put(ws, r, 3, f'={e0}*B{r}', 'm')
        for j in range(4): m.put(ws, r, 4+j, f'={rf("s_"+k, j)}*B{r}', 'm')
        m.put(ws, r, 8, f'=B{r}-SUM(C{r}:G{r})', 'm'); m.put(ws, r, 9, why)
    a, b = X[MISSIONS[0][0]], t.r; t.r += 1; m.put(ws, t.r, 1, 'Total', bold=True)
    for c in 'BCDEFGH': m.put(ws, t.r, 'ABCDEFGH'.index(c)+1, f'=SUM({c}{a}:{c}{b})', 'm', bold=True)
    m.put(ws, t.r, 9, 'Moon and spacecraft revenue was 261 from 2023 to September 2026 (without SciTec), and Mission 1 took a large part of that')
    t.gap(); t.sec('B. New awards against the market', 'Base case', *m.fyl[1:8], 'Reason')
    ys = range(1, 8); t.row('n', 'New lunar awards won', ['='+rf('aw_n', y) for y in ys], 'n2', 'Eight firms share the contract'); t.row('v', 'Value of those awards', ['='+rf('aw_v', y) for y in ys], 'm'); t.row('mk', 'NASA lunar delivery ceiling a year', [1000]*7, 'm', '10 billion over ten years, nothing obligated: '+FACT['fly_award_bgnear']['source_url']); t.row('sr', 'Share of the ceiling', [f'={L(1+i)}{X["v"]}/{L(1+i)}{X["mk"]}' for i in range(1, 8)], 'p', 'An equal share would be 12.5%. companies/LUNR has Intuitive Machines at 1.0 to 1.4 awards a year', True)
    ws.column_dimensions['A'].width = 46; ws.column_dimensions['I'].width = 90
    for c in 'BCDEFGH': ws.column_dimensions[c].width = 14

def sotp(m, ws):
    m.title('SumOfParts', 'What are you paying for the rockets?', 'Takes the businesses with revenue at simple multiples, adds cash and the AST deal, and shows what is left for Alpha and Eclipse. Cross-check only: weight in value is zero.'); t = Tab(m, ws, 3); X = t.X; f1 = lambda k: m.ref('Base', k, 'fy', 1)
    t.sec('Parts', 'Item', 'Low', 'Middle', 'High', 'Reason'); V = []
    def v(k, lab, mult, base, why): t.row(k+'x', lab+': multiple of FY27 base sales', mult, 'x', why); t.row(k, '   value', [f'={c}{X[k+"x"]}*{base}' for c in 'BCD'], 'm0'); V.append(k)
    v('sci', 'SciTec', [1.2, 2.0, 2.7], f1('rev_sci'), 'Bought for 550 in October 2025, or 2.7x 2025 sales; Kratos 3.1x, L3Harris 2.5x trailing'); v('moon', 'Moon and spacecraft', [1.0, 1.5, 3.0], f1('rev_moon'), 'York 1.1x, Redwire 2.7x, Intuitive Machines 3.4x trailing')
    nc = f"({m.val('Base','cash0')}+{m.val('Base','debt0')}+{m.val('Base','oth')})"; t.row('nc', 'Net cash at 30 September, less other claims', [f'={nc}']*3, 'm0', 'Base sheet'); V.append('nc'); t.row('as', 'AST: licence cash', [0, 400, 400], 'm0', 'Not confirmed: zero in the low column'); V.append('as'); t.row('ak', 'AST: 10m shares, after lock-up', [f'=AST!D{x}' for x in [astrow(m)]*3], 'm0', 'AST tab'); V.append('ak'); t.row('ap', 'AST: profit on services and engines', [0, 90, 125], 'm0', 'About 20% to 25% of 500'); V.append('ap')
    t.row('oh', 'Head office cost not covered elsewhere, 8 years', [-500, -400, -300], 'm0', 'Judgment. Overhead of about 150 a year, of which SciTec would need perhaps half'); V.append('oh')
    t.row('tot', 'Businesses, cash and AST together', ['='+'+'.join(f'{c}{X[k]}' for k in V) for c in 'BCD'], 'm0', '', True); t.row('ps', 'Per share', [f"={c}{X['tot']}/{m.named['sh_fd']}" for c in 'BCD'], 'px', 'Worth without any value for Alpha, Eclipse or the spending on them', True); t.row('left', 'What today\'s price pays for Alpha and Eclipse', [f"={m.named['mktcap']}-{c}{X['tot']}" for c in 'BCD'], 'm0', '', True); t.row('rem', 'Eclipse development and capital still to spend before paid flights (base)', [f"={'+'.join(m.ref('Base','rd_e','fy',y) for y in (0,1,2,3))}+{'+'.join(m.ref('Base','cx_e','fy',y) for y in (0,1,2,3))}"]*3, 'm0', 'My estimate. Nothing is disclosed')
    ws.column_dimensions['A'].width = 66; ws.column_dimensions['E'].width = 95
    for c in 'BCD': ws.column_dimensions[c].width = 14

def astrow(m):
    ws = m.sheets['AST']; return next(r for r in range(1, 60) if ws.cell(r, 1).value == 'Total' and str(ws.cell(r, 4).value).startswith('=SUM'))

def eclipse(m, ws):
    m.title('Eclipse', 'Does Eclipse pay back what it costs?', 'Everything the model spends on Eclipse and everything it earns, before stock pay, overhead and tax. Development spending is my estimate: the company discloses nothing.'); t = Tab(m, ws, 11); X = t.X; wa = f"Base!$D${m.sr['wacc']}"
    for n in ('Base', 'Bull', 'Bear'):
        t.sec(f'{n} case', 'US$ m', *['Q4 FY26' if y == 0 else m.fyl[y] for y in range(11)], 'Note'); R = lambda k: ['='+m.ref(n, k, 'fy', y) for y in range(11)]; c = [L(2+i) for i in range(11)]; k = lambda z: z+n
        t.row(k('n'), 'Paid flights', R('ec_n'), 'i'); t.row(k('r'), 'Revenue', R('rev_ecl_d'), 'm', 'Northrop work, then flights'); t.row(k('o'), 'Cost of flights, pads and Northrop work', ['=-'+m.ref(n, 'ecl_cost', 'fy', y) for y in range(11)], 'm'); t.row(k('d'), 'Development', ['=-'+m.ref(n, 'rd_e', 'fy', y) for y in range(11)], 'm'); t.row(k('x'), 'Capex', ['=-'+m.ref(n, 'cx_e', 'fy', y) for y in range(11)], 'm')
        t.row(k('t'), 'Cash in or out', [f'=SUM({q}{X[k("r")]}:{q}{X[k("x")]})' for q in c], 'm', '', True); t.row(k('cu'), 'Running total', [f'=SUM($B{X[k("t")]}:{q}{X[k("t")]})' for q in c], 'm')
        T_ = X[k('t')]; t.row(k('pv'), 'Worth today: these years', [f'=B{T_}/(1+{wa})^0.14+SUMPRODUCT(C{T_}:L{T_}/(1+{wa})^(COLUMN(C{T_}:L{T_})-2.5+0.27))'], 'm', 'Discounted at the model rate, mid-year'); t.row(k('tv'), 'Worth today: after FY36, at 12x the last year', [f'=MAX(0,12*L{T_})/(1+{wa})^10.02'], 'm', 'Judgment: 12x pre-tax cash flow'); t.row(k('sum'), 'Eclipse worth today', [f'=B{X[k("pv")]}+B{X[k("tv")]}'], 'm', '', True); t.row(k('ps'), 'Per Firefly share', [f"=B{X[k('sum')]}/{m.named['sh_fd']}"], 'px'); t.gap()
    ws.column_dimensions['A'].width = 46; ws.column_dimensions['M'].width = 50

def stress(m, ws):
    m.title('Stress', 'What moves the value? One change at a time', 'Each line is a separate full run of this model with one input changed. Fixed numbers, last run 24 December 2026: they do not update when you edit Inputs.'); t = Tab(m, ws, 4)
    t.sec('Value per share', 'Change', 'Bear', 'Base', 'Bull', 'Weighted', 'What was changed'); f = P/'stress.json'
    for k, a, b, c, w, why in (json.loads(f.read_text()) if f.exists() else []): t.row(k, k, [a, b, c, w], 'px', why, k.startswith('As'))
    ws.column_dimensions['A'].width = 62; ws.column_dimensions['F'].width = 90
    for c in 'BCDE': ws.column_dimensions[c].width = 12

def breakup(m, si):
    c = L(m.col['fy', BU_Y]); x = lambda k: f"{c}{m.pos[k]}"; sc = lambda k: f'$D${m.sr[k]}'
    return f"=MAX(0.01,({sc('bu_sc')}*{x('rev_sci')}+{sc('bu_mn')}*{x('rev_moon')}+{x('cash')}-{x('debt')}+{sc('other_claims')})/{x('sh')})/(1+{sc('wacc')})^(({c}$5-{m.G['valdate']})/365)"
BU_Y = 3

# key, name, contract value, share earned by 30 Sep 2026 (estimate), status
MISSIONS = [('bg2', 'Blue Ghost 2, far side', 130.0, .70, '2027 (was 2026). Cameras fitted December 2026'), ('bg3', 'Blue Ghost 3, Gruithuisen Domes', 179.6, .30, '2028. Design review done'), ('bg4', 'Blue Ghost 4, south pole', 176.7, .12, 'No earlier than 2029; design review done 1 December 2026'),
            ('bgn', 'Accelerated near-side mission', 144.0, .04, '2028. Awarded 30 June 2026'), ('mfl', 'MoonFall drones (Elytra)', 75.0, .06, 'Ready late 2028; NASA buys the rocket'), ('sky', 'SkyFall Mars aeroshell', 13.0, .10, 'Late 2028, hardware only')]

def config():
    H, src = history(); q = H['Q']['2026-09-30']; date, price = market.close('FLY'); est = {int(r['year']): r for r in csv.DictReader(l for l in open(P.parent/'raw/fmp_estimates.csv') if not l.startswith('#'))}
    B = lambda be, ba, bu: {'Bear': be, 'Base': ba, 'Bull': bu}
    gr = lambda x0, g, n=10: [round(x0*(1+g)**i, 3) for i in range(n)]
    pad = lambda *v: list(v)+[0]*(11-len(v))
    ser = []
    def s(k, lab, u, f, v, why, source=JUDG, *seed): ser.append((k, lab, u, f, v, why, source, *seed))
    # ---- SciTec
    s('sc_h', 'SciTec staff, average', '#', 'm0', B([610, 618]+gr(624, .01, 9), [620, 635, 682, 725, 765, 803, 839, 873, 903, 931, 957], [620, 660, 735, 812, 885, 953, 1017, 1076, 1130, 1180, 1225]),
      ['Missile-warning work is re-competed and grows with inflation', '475 at the purchase in October 2025. My 2026 revenue estimate implies about 550 to 600 now. Growth fades from 8% to 3%. SciTec grew about 19% in 2025', 'More missile-defence work under Golden Dome'], 'https://fireflyspace.com/news/firefly-aerospace-closes-acquisition-of-scitec-national-security-technology-company/')
    s('sc_r', 'SciTec revenue per head', '$m a year', '0.000', B([.44]+gr(.445, .02), [.44]+gr(.45, .025), [.44]+gr(.455, .03)), 'About 204 of 2025 revenue on 475 staff is 0.43. Then wage inflation', R14)
    s('sc_g', 'Space-based interceptor work if SciTec is chosen for the next phase', '$m', 'm', pad(0, 0, 40, 80, 110, 130, 150, 165, 180, 190, 200), 'Twelve companies share a 3.2 billion pool, or 267 each on average over several years. Own award not disclosed. Weak evidence', FACT['fly_award_forge1']['source_url'])
    s('sc_c', 'SciTec cash cost, % of revenue', '%', 'p', B([.80]*11, [.79]*3+[.785]*8, [.79]+[.78]*10), 'Mostly cost-plus work. Group gross margin fell from 27.7% to about 21% when SciTec came in', CALL)
    # ---- Moon
    ms = {'bg2': B([.06, .13, .06, .05], [.07, .15, .08], [.08, .22]), 'bg3': B([.07, .19, .15, .13, .10, .06], [.08, .24, .17, .13, .08], [.08, .33, .27, .02]), 'bg4': B([.05, .13, .17, .20, .17, .10, .06], [.06, .18, .20, .22, .14, .08], [.06, .27, .31, .24]),
          'bgn': B([.07, .22, .22, .20, .15, .10], [.08, .28, .26, .22, .12], [.09, .42, .42, .03]), 'mfl': B([.08, .24, .22, .20, .12, .08], [.09, .30, .26, .20, .09], [.10, .42, .40, .02]), 'sky': B([.12, .35, .25, .18], [.12, .40, .25, .13], [.14, .45, .31])}
    for k, lab, v, e0, why in MISSIONS:
        s('s_'+k, f'{lab}: share of the {v:g} contract earned', '%', 'p', {n: pad(*x) for n, x in ms[k].items()}, [('The lander crashes or tips over in 2027; later missions are delayed about a year. ' if k == 'bg2' else 'Delayed about a year. ')+f'{e0:.0%} already earned (my estimate)', f'{why}. {e0:.0%} already earned (my estimate); the rest follows the 10-Q: 205 of all firm work is due in the next 12 months, 124 in the 12 after that, 220 later. That is slower than the launch dates alone would give', 'On the company\'s dates'], FACT['fly_award_bgnear']['source_url'] if k == 'bgn' else 'Award releases, see data/research.md B3')
    s('aw_n', 'New lunar delivery awards', '#', 'n2', B([0, .5, .3, .4, .5, .5, .5, .5, .5, .5, .5], [0, 1.0, 1.2, 1.3, 1.4, 1.4, 1.5, 1.5, 1.6, 1.6, 1.7], [0, 1.5, 2.0, 2.3, 2.6, 2.9, 3.2, 3.4, 3.6, 3.8, 4.0]),
      ['A failed second landing. NASA gives work to Blue Origin, SpaceX and others', 'Firefly has won about one lander order a year since 2021, and two lunar orders plus MoonFall and SkyFall in the 12 months to July 2026. Eight firms share the new 10 billion contract. companies/LUNR has 1.0 to 1.55 a year for Intuitive Machines; Firefly gets a little more because its lander stood up', 'Second upright landing makes Blue Ghost the standard lander; NASA buys close to the ceiling'], 'CLPS 2 release, see data/research.md B3')
    s('aw_p', 'Price per lunar delivery', '$m', 'm', B([150]+gr(148, .01), [165]+gr(165, .02), [172]+gr(175, .03)), 'The last three lander awards were 179.6, 176.7 and 144. Management expects 150 to 200 a mission. companies/LUNR uses 160 for a smaller lander', CALL4)
    s('aw_c', 'New lunar work: share of opening backlog earned', '%', 'p', B([0]+[.34]*10, [0]+[.38]*10, [0]+[.41]*10), 'Missions take about three years from award to landing. Same as companies/LUNR', JUDG)
    s('mn_o', 'Other spacecraft work: Elytra, cameras, data, paying extras on landers', '$m', 'm', B([5]+gr(18, .03), [5, 26, 36, 46, 56, 66, 77, 88, 99, 110, 121], [6, 34, 55, 80, 110, 140, 170, 200, 230, 260, 290]), ['Elytra stays a one-off', 'Elytra demonstration for the Defense Innovation Unit in 2027. No value disclosed. Weak evidence', 'Elytra wins a repeat military order'], CALL)
    s('mn_c', 'Moon and spacecraft cash cost, % of revenue', '%', 'p', B([.78, .90, .92, .90, .87]+[.85]*6, [.75, .78, .79, .79, .785, .78, .775, .77, .765, .765, .765], [.75, .76, .75, .745, .74, .735, .73, .73, .73, .73, .73]), ['Failure review, rework and more loss provisions (12.4 now)', 'Fitted: with SciTec at 21% before depreciation, group gross margin comes out near the 21.6% reported for nine months of 2026 (22.9% in Q3). Loss provisions rose from 8.0 to 12.4 in 2026, so signed missions leave little room. Before SciTec joined, when Moon work was most of sales, group gross margin was 26% to 28% (Q2 and Q3 25). companies/LUNR has far thinner lander margins (4% to 11%) because its two open missions are loss contracts; the Stress tab shows Firefly at that level', 'Repeat builds of one lander'], R12)
    # ---- Alpha
    s('al_n', 'Alpha flights', '#', 'i', B(pad(0, 1, 2, 2), [0, 2, 3, 4, 5, 6, 7, 7, 8, 8, 9], [0, 3, 5, 7, 8, 10, 11, 12, 13, 13, 14]),
      ['Flight 8 fails in early 2027; nine months on the ground; Alpha is retired after 2029', 'One flight in 2026 against a plan of four; seven in five years. Flight 8 is due in Q1 2027. I assume half of what the company will probably plan', 'Block II works at once. The factory is being sized for 12 a year'], CALL, 1)
    s('al_p', 'Alpha revenue per flight', '$m', 'n2', B([15]+gr(15, .02), [16, 16.5, 17.5, 19, 20.5, 22, 22.5, 23, 23.4, 23.9, 24.4], [17, 18, 20, 22, 23.5, 24.5, 25.2, 26, 26.7, 27.5, 28.4]), ['Rideshare pulls prices down', 'The chief executive talks of 22 or more. The 400 of unscheduled launch deals works out at only 13 to 17 each (Quality tab), so older contracts fly first', 'New orders at 22 and above come through sooner'], CALL)
    s('al_v', 'Alpha variable cost per flight (cash)', '$m', 'n2', B([0]+[20]*10, [0, 19, 18, 17, 16, 15.2, 14.6, 14.2, 13.8, 13.6, 13.4], [0, 18, 16.5, 15, 14, 13.2, 12.6, 12.1, 11.8, 11.6, 11.5]), 'Not disclosed. Electron costs 4.8 at 21 flights a year for a third of the payload. A one-ton rocket built three times a year costs far more each. Today this cost sits in R&D; I show it in cost of sales. Weak evidence', RK+'; '+JUDG)
    # ---- Eclipse
    s('ec_s', 'Eclipse work paid by Northrop (first stage, progress payments, launch sites)', '$m', 'm', B([6, 22, 22, 8]+[0]*7, [6.5, 28, 42, 45, 30, 15]+[0]*5, [7, 36, 48, 40, 20]+[0]*6), 'Launch revenue without a flight was 9.4 in Q2 26 and 4.7 in Q3 26. The first stage for Northrop was due at year-end 2026 and is not announced as delivered', R12)
    s('ec_n', 'Eclipse flights with outside revenue', '#', 'i', B([0]*11, [0, 0, 0, 1, 2, 4, 6, 8, 10, 11, 12], [0, 0, 1, 3, 6, 9, 13, 17, 20, 23, 25]),
      ['First flight slips to early 2029 and fails. Money is short and the programme stops', 'First test flight in late 2028. The company says "no earlier than 2027" and would not confirm 2027 in November. Antares 330 for Northrop comes first. One year behind Neutron in companies/RKLB and fewer flights after that', 'Flies at the turn of 2027-28. Reused from 2030. Falcon 9 first flew in 2010 and reached 26 flights a year in 2020, so 25 in 2036 matches the best record there is'], 'https://fireflyspace.com/eclipse/ ; https://en.wikipedia.org/wiki/List_of_Falcon_9_and_Falcon_Heavy_launches ; '+RK)
    s('ec_p', 'Price per Eclipse flight', '$m', 'm', B([0]+[55]*10, [0]+gr(58, .015), [0]+gr(64, .02)), ['Not used', 'Not disclosed. Neutron lists at 70 and sold eight at about 64 for 13 tonnes. Eclipse lifts 16 tonnes but has no record, no reuse at first, and AST will build a rival with the same engine', 'Close to Neutron\'s price'], RK)
    s('ec_v', 'Variable cost per Eclipse flight (cash)', '$m', 'm', B([0]+[60]*10, [0, 0, 0, 58, 52, 45, 40, 37, 35, 34, 33], [0, 0, 56, 48, 40, 34, 31, 29, 28, 27.5, 27]), 'Not disclosed. Eight engines at the price AST pays (6.9 each) would be 56 alone, so an expendable Eclipse cannot earn money at 58. Falls as boosters are reused. Neutron in companies/RKLB goes from 45 to 25', ASTQ+'; '+RK)
    s('ec_f', 'Fixed Eclipse operating cost once flying (cash)', '$m', 'm', B([0]*11, [0, 0, 0, 40, 60, 75, 88, 100, 110, 118, 125], [0, 0, 30, 65, 90, 115, 140, 160, 180, 195, 210]), 'Pads at Wallops, factory overhead, recovery. About half of the Neutron figure in companies/RKLB because Northrop shares the pad and flights are fewer', RK)
    # ---- AST
    s('as_l', 'AST: share of licence and services booked', '%', 'p', B(pad(0, .33, .22, .05), pad(0, .27, .34, .33, .06), pad(0, .35, .33, .32)), ['AST slows, then drops its own rocket in 2028. The stock and licence money not yet booked (about 194) stays on the balance sheet as an advance; it has no effect on cash or value', 'Management: starts in earnest in 2027, ramping gradually, over about three years', 'As planned'], CALL)
    s('as_i', 'AST: share of the arriving licence cash received', '%', 'p', B(pad(0, 1), pad(0, 1), pad(1)), ['Late, and only half', 'Counted in 2027, not 2026, because no filing confirms it. The model spreads it over the four quarters of 2027; in life it would come in one payment. AST said "within days" on 9 November and issued the shares on 17 November', 'Before year-end 2026'], ASTP)
    s('as_e', 'AST: engine sales', '$m', 'm', B([0]*11, pad(0, 0, 50, 100, 80, 20), pad(0, 10, 80, 100, 90, 110, 120, 120, 130, 130, 130)), ['None', '250 for 36 engines, mostly paid on delivery from the second year. AST\'s rocket is due in late 2028 and rockets slip. No repeat order, because the licence lets AST build its own', 'AST buys more engines instead of building them'], ASTQ)
    s('as_x', 'AST stock still held, share of the 10.0m', '%', 'p', pad(1, .2534, .2534, 0), 'No sale is announced, so none before year-end 2026. Then sold as each block unlocks: the 2.4m free shares early in 2027, then May 2027, November 2027 and November 2029. The size of each later block is not disclosed; I use thirds. Priced at the last close in every case', ASTP)
    # ---- shared costs
    s('rd_e', 'R&D: Eclipse and its engines, until it earns money (cash)', '$m', 'm', B([34, 145, 130, 60, 10]+[0]*6, [34, 150, 150, 85, 45, 35, 32, 30, 30, 30, 30], [34, 155, 105, 70, 55, 50, 50, 50, 52, 54, 56]),
      ['Two and a half more years, then a stop', 'Nothing is disclosed. Total cash R&D is about 258 a year now; I give Eclipse half of today\'s R&D. That puts about 420 more into it through the year of the first paid flight, plus 175 of capex. Check: Rocket Lab had spent about 360 on Neutron by the end of 2025, put the total near 400, then had two tank failures and is still spending (secondary, companies/RKLB)', 'Shorter road to first flight'], 'Total R&D: '+REL+'; split is '+JUDG)
    s('rd_o', 'R&D: Alpha production team, Block II, Elytra and new products (cash)', '$m', 'm', B([31, 82, 60, 40, 20]+gr(12, .02, 6), [31, 86, 84, 83, 82, 82, 83, 85, 88, 91, 94], [31, 90, 94, 100, 109, 120, 132, 145, 158, 170, 182]), ['Cut with Alpha', 'Q3 26 total was 76.0, less 8.3 of stock pay and about 3 of depreciation, less Eclipse. That is 124 a year, and it includes building Alphas: about two a year at close to 19. From FY27 I charge that to cost of sales, so it leaves this line', 'Success brings new programmes'], REL)
    s('ga_c', 'Overhead excluding stock pay (cash)', '$m', 'm', B([37, 150, 130, 95, 65]+gr(52, .02, 6), [37]+[154, 160, 165, 165, 167, 172, 178, 184, 190, 196], [37]+[160, 175, 193, 212, 232, 252, 272, 291, 309, 326]), 'Q3 26 was 50.9, less 7.0 of stock pay, about 7 of amortization and about 1 of depreciation. Includes the 1.1 a year fee on the unused credit line. Base: held nearly flat from FY29 to FY31, when AST revenue ends and total revenue falls. Bear: the head office shrinks to what SciTec and the lander need', REL)
    s('as_m', 'AST: cash cost of licence and services, % of that revenue', '%', 'p', B([.30]*11, [.27]*11, [.25]*11), 'Three quarters is a licence with little cost; services at about 75% cost. Management only promises "incremental gross margin expansion", so it probably moves engine development cost out of R&D and into cost of sales. That changes gross margin, not profit', CALL)
    s('as_q', 'AST: cash cost of engines, % of revenue', '%', 'p', B([.85]*11, [.80]*11, [.75]*11), 'New engine at low volume', JUDG)
    s('sbk', 'Stock pay', '$m', 'm', B([15, 55, 45, 32, 22]+gr(18, .02, 6), [15.3, 63, 65, 66, 66, 66, 68, 70, 73, 76, 79], [15.3, 66, 72, 80, 88, 96, 104, 112, 120, 128, 136]), '15.3 in Q3 26. 158.9 of awards not yet expensed, over 2.8 years, is 57 a year before new grants. Unvested units are also in the share count, so this is slightly harsh', A+'000186016026000031/R22.htm')
    # ---- capital
    s('cx_p', 'Capex without Eclipse, % of revenue (AST left out)', '%', 'p', B([.08, .07, .05]+[.04]*8, [.08, .07, .06, .055, .05]+[.045]*6, [.08, .075, .065, .06, .055, .05]+[.045]*5), 'Total capex was 14 to 25 a quarter in 2026, or 18% of sales, including Eclipse', REL)
    s('cx_e', 'Capex: Eclipse pads, factory and boosters', '$m', 'm', B([10, 45, 40, 10]+[0]*7, [10, 50, 60, 55, 50, 45, 45, 45, 45, 45, 45], [10, 60, 70, 70, 70, 70, 70, 70, 70, 70, 70]), 'Not disclosed. The Neutron line in companies/RKLB is 110 to 140 a year. Northrop owns part of the Wallops site', JUDG)
    s('dep_core_r', 'Depreciation rate', '%', 'p', [.135]*11, '6.3 in Q3 26 on 186 of opening plant is 13.5% a year', A+'000186016026000031/R13.htm')
    s('amort_d', 'Amortization of intangibles', '$m a year', 'm', [26.98, 25.2, 23.0, 17.3, 16.3, 16.1, 14, 11, 9, 6.6, 0], 'Filing schedule: 6.745 in the rest of 2026 (26.98 at an annual rate), then 25.4, 23.3, 17.1, 16.3 by 12-month steps', A+'000186016026000031/R16.htm')
    s('cash_yield', 'Interest earned on cash', '%', 'p', [.036, .035, .033]+[.032]*8, 'Q3 26 interest income was 4.5 on 635 of opening cash, or 2.8% a year; Treasury bills yield 4.46%', REL)
    s('px_index', 'Share price path used when shares are issued (multiple of today)', 'x', 'n2', PXI, 'Only sets how many shares stock pay and any raise cost. Follows each case\'s own year-5 and year-10 prices', JUDG)
    s('ar_b', 'Receivables and contract assets, % of revenue without AST', '%', 'p', [.21]+[.20]*10, '21% of pro forma revenue at 30 September', S10Q)
    s('oca_b', 'Prepaid launch cost and other current assets, % of revenue without AST', '%', 'p', B([.24, .18, .15]+[.13]*8, [.24, .17, .14]+[.12]*8, [.24, .16, .13]+[.11]*8), '25% now. Mostly the rocket ride for the far-side mission, used up when it launches in 2027', S10Q)
    s('ap_b', 'Payables and accrued, % of revenue without AST', '%', 'p', [.27, .24, .22]+[.20]*8, '28% now', S10Q); s('ocl_b', 'Other current liabilities, % of revenue without AST', '%', 'p', [.06, .055]+[.05]*9, '6% now, includes 12.4 of contract loss provisions', R12)
    s('cl_b', 'Customer advances, % of revenue without AST', '%', 'p', B([.50, .36, .28, .23, .20]+[.18]*6, [.53, .42, .36, .32, .29, .27, .25, .24, .23, .22, .22], [.54, .46, .42, .39, .36, .34, .32, .31, .30, .29, .28]), '56% now: 217.2, of which 79.3 launch and 137.9 spacecraft. About 90% of a launch is paid before flight. Runs down as old missions fly; new launch deposits fill part of the gap', R12)
    s('repay_nt', 'Repayment: notes payable', '$m', 'm', [1.9, 7.3, 7.5, 5.5, 2.9]+[0]*6, 'Maturity table in the 10-Q', A+'000186016026000031/R19.htm'); s('rate_nt', 'Interest rate: notes payable', '%', 'p', [.08]*11, '7.7% to 8.3%', A+'000186016026000031/R19.htm')

    c = lambda k, lab, u, f, v, why, so=JUDG: (k, lab, u, f, v, why, so)
    scal = [
        c('prob', 'Probability', '%', 'p', [.35, .45, .20], 'Bear 35%: Alpha has failed or missed its orbit in two or three of seven flights and lost another rocket on the stand; Eclipse has slipped from 2026 to no date; the second lander still has to stand up; most new medium rockets slip or fail early. Same odds as the bear in companies/RKLB. Bull 20%: needs Alpha, Eclipse, the lander and AST to go right together'),
        c('wacc', 'Discount rate', '%', 'p', .115, '10-year Treasury 5.03% plus about 6.5 points. Half a point above companies/LUNR (11%), because Firefly burns far more and most value rests on a rocket that has not flown; one point above companies/RKLB (10.5%), which has Iridium cash flow. Same in every case: risk sits in the scenarios', 'US Treasury 2026-12-23'),
        c('tg', 'Terminal growth', '%', 'p', [.02, .035, .035], 'Nominal economy-like growth'),
        c('tm', 'Terminal operating margin (after stock pay)', '%', 'p', [.05, .10, .20], 'Defence primes earn 8% to 14%. Base: the model reaches about 5% in FY36 with 12 Eclipse flights. I allow 5 more points as fixed cost (pads, overhead and R&D, about a fifth of FY36 sales) spreads over a business that doubles again in the fade years. That is generous. companies/RKLB uses 22% and 28%, but has Iridium and a better record'),
        c('am_ded', 'Share of acquired-intangible amortization that is tax deductible', '%', 'p', 0, 'Not deductible', R14), c('ronic', 'Return on new capital after year 10', '%', 'p', [.09, .18, .25], 'Customers pay in advance, which keeps capital low; rockets need plant'),
        c('tax_rate', 'Tax rate', '%', 'p', .23, 'Federal 21% plus state'), c('min_tax', 'Minimum annual cash tax', '$m', 'm', .5, 'Almost none paid today', REL),
        c('dep_cogs', 'Share of depreciation in cost of revenue', '%', 'p', .3, 'Not disclosed'), c('dep_rnd', 'Share of depreciation in R&D', '%', 'p', .5, 'Test stands and factory support rockets still in R&D; not disclosed'), c('am_cogs', 'Share of amortization in cost of revenue', '%', 'p', 0, 'Assumed in overhead; not disclosed'),
        c('sbc_cogs', 'Share of stock pay in cost of revenue', '%', 'p', 0, 'None', A+'000186016026000031/R22.htm'), c('sbc_rnd', 'Share of stock pay in R&D', '%', 'p', .54, '8.3 of 15.3 in Q3 26', A+'000186016026000031/R22.htm'),
        c('min_cash', 'Minimum cash before the model issues shares', '$m', 'm', [100, 125, 150], 'The credit line needs about 76 of cash on hand while undrawn, plus a small cushion. The 305 line itself is not counted as money: liquidity must stay above 381.25 including the unused part, so drawing it does not help. It ends in August 2028', FACT['fly_cov']['source_url']),
        c('nol0', 'Tax losses available at start', '$m', 'm', 780, 'Federal 595.4 at end 2025 plus about 250 in nine months of 2026, less a cut for ownership-change limits', A+'000119312526116309/R26.htm'),
        c('other_claims', 'Other claims and assets', '$m', 'm', [-50, -25, -15], 'Warrant liability 12.6 (0.65m warrants, carried here and not in the share count) and finance leases 2.3. Rest is an allowance for the Alpha class action: 35, 10 and 0. Nothing is accrued for it', S10Q),
        c('exit_metric', 'Exit multiple basis (1 = EBITDA before stock pay, 2 = sales)', '#', 'i', [2, 2, 2], 'In 2031 Eclipse is in its third year and still below normal margin, so a profit multiple would misstate it in either direction'),
        c('exit_eb5', 'Year-5 EV / EBITDA (not used)', 'x', 'x', [8, 15, 20], 'Not used'), c('exit_s5', 'Year-5 EV / sales', 'x', 'x', EX5, EX5W, 'StockAnalysis, see Comps'), c('exit_eb10', 'Year-10 EV / EBITDA (not used)', 'x', 'x', [8, 12, 14], 'Not used'), c('exit_s10', 'Year-10 EV / sales', 'x', 'x', [.8, 1.8, 3.2], 'Growth near 10% by then. Blend, base: SciTec 1.6x, Moon 1.3x, Alpha 2x, Eclipse 2.2x. L3Harris trades at 2.5x and Lockheed at 2.0x with better margins. Equals about 13x EBITDA before stock pay in base and 12x in bull', 'StockAnalysis, see Comps'),
        c('div_ps', 'Dividends per share', '$', 'n2', 0, 'None'), c('w_dcf', 'Weight: DCF', '%', 'p', [0, .5, .5], 'Equal weight with the year-5 exit in base and bull. Not used in the bear case, where the group would be broken up'), c('w_exit', 'Weight: year-5 exit value', '%', 'p', .5, 'As above'), c('w_cust', 'Weight: break-up value', '%', 'p', [.5, 0, 0], 'Bear only: after Eclipse stops, SciTec and the lander business are worth something to a defence company'),
        c('bu_sc', 'Break-up: SciTec EV / sales', 'x', 'x', 1.4, 'Firefly paid 2.7x 2025 sales in October 2025; a forced seller gets less', R14), c('bu_mn', 'Break-up: Moon and spacecraft EV / sales', 'x', 'x', .5, 'After a failed landing'),
        c('ast_ok', 'AST: share of the 400 licence cash that arrives', '%', 'p', [.5, 1, 1], 'Named event. AST had 2.8 billion of cash in September and has issued the shares, so it can pay. Bear: it pays half, then renegotiates when its own rocket slips; companies/ASTS puts the bills AST has already agreed to close to its 2.4 billion of free cash. That is a 17.5% odds-weighted loss on the money, more than the record suggests; the Stress tab shows zero and full payment', ASTQ),
        c('sc_gp', 'SciTec: chance of the interceptor follow-on', '%', 'p', [0, .3, .8], 'One of twelve companies; perhaps three or four go on')]
    mv = '+'.join(f'{{s_{k}}}*{v}' for k, _, v, _, _ in MISSIONS)
    rows = ['SciTec: staff x revenue per head, plus one award x chance', Row('sci_b', 'SciTec base work', d='={sc_h}*{sc_r}', d0='={sc_h}*{sc_r}/4', agg=None), Row('rev_sci_d', 'SciTec revenue', d='={sci_b}+{sc_g}*{s.sc_gp}', ab='seg_sci', agg=None),
        'Moon and spacecraft: signed missions, new awards, other', Row('mn_s', 'Signed missions: contract value x share earned', d='='+mv, agg=None), Row('aw_v', 'New awards won', d='={aw_n}*{aw_p}', agg=None), Row('aw_o', 'New awards: opening backlog', d='={aw_k<}', d0='=0', agg=None), Row('aw_r', 'New awards: revenue (12% of the award in its first year)', d='={aw_o}*{aw_c}+{aw_v}*0.12', agg=None), Row('aw_k', 'New awards: closing backlog', d='={aw_o}+{aw_v}-{aw_r}', agg=None), Row('rev_moon_d', 'Moon and spacecraft revenue', d='={mn_s}+{aw_r}+{mn_o}', ab='seg_moon', agg=None),
        'Alpha: flights x revenue per flight', Row('rev_alpha_d', 'Alpha revenue', d='={al_n}*{al_p}', ab='seg_alpha', agg=None), Row('alpha_cost', 'Alpha cash cost of flights', d='={al_n}*{al_v}', agg=None),
        'Eclipse: work for Northrop, then flights x price', Row('rev_ecl_d', 'Eclipse revenue', d='={ec_s}+{ec_n}*{ec_p}', agg=None), Row('ecl_cost', 'Eclipse cash cost: Northrop work at 85%, flights, fixed cost', d='={ec_s}*0.85+{ec_n}*{ec_v}+{ec_f}', agg=None),
        'AST: licence, services and engines', Row('ast_t', 'Licence and services total: cash that arrives + stock + 250 of services', d=f'=400*{{s.ast_ok}}+{AST_STK}+250', agg=None), Row('ast_lr', 'Licence and services revenue', d='={ast_t}*{as_l}', agg=None), Row('rev_ast_d', 'AST revenue', d='={ast_lr}+{as_e}', agg=None), Row('ast_cost', 'AST cash cost', d='={ast_lr}*{as_m}+{as_e}*{as_q}', agg=None),
        Row('ast_in', 'Licence cash received', d='=400*{s.ast_ok}*{as_i}', agg=None), Row('ast_df', 'Licence money and stock not yet booked as revenue (closing)', d=f'={{ast_df<}}+{{ast_in}}-{{ast_lr}}*(1-250/{{ast_t}})', d0=f'={AST_STK}+{{ast_in}}-{{ast_lr}}*(1-250/{{ast_t}})', agg=None), Row('ast_hs', 'AST stock still held at the last close', d=f'={AST_STK}*{{as_x}}', agg=None),
        'Working capital: ratios on revenue without AST, with AST stock and unearned licence money added back', Row('xs', 'Share of revenue that is not AST', '%', 'p', d='=1-{rev_ast_d}/{ttm}', agg=None), Row('sbc_pct', 'Stock pay as % of revenue', '%', 'p', d='={sbk}/{rev_d}', agg=None),
        Row('ar_pct', 'Receivables, % of total revenue', '%', 'p', d='={ar_b}*{xs}', agg=None), Row('inv_pct', 'Inventory, % of total revenue', '%', 'p', d='=0', agg=None), Row('oca_pct', 'Other current assets incl. AST stock, % of total revenue', '%', 'p', d='={oca_b}*{xs}+{ast_hs}/{ttm}', agg=None), Row('ap_pct', 'Payables, % of total revenue', '%', 'p', d='={ap_b}*{xs}', agg=None), Row('ocl_pct', 'Other current liabilities, % of total revenue', '%', 'p', d='={ocl_b}*{xs}', agg=None), Row('cl_pct', 'Customer advances incl. unearned licence money, % of total revenue', '%', 'p', d='={cl_b}*{xs}+{ast_df}/{ttm}', agg=None),
        'Capex', Row('capex_core_d', 'Total capex', d='={cx_p}*({rev_d}-{rev_ast_d})+{cx_e}', agg=None)]
    costs = [('sci', 'SciTec', 'cogs', 'sci', 'sc_c', None), ('moon', 'Moon and spacecraft', 'cogs', 'moon', 'mn_c', None), ('alpha', 'Alpha flights', 'cogs', None, None, 'alpha_cost'), ('ecl', 'Eclipse', 'cogs', None, None, 'ecl_cost'), ('ast', 'AST', 'cogs', None, None, 'ast_cost'), ('rde', 'R&D, Eclipse', 'rnd', None, None, 'rd_e'), ('rdo', 'R&D, Alpha and other', 'rnd', None, None, 'rd_o'), ('ga', 'Overhead', 'sga', None, None, 'ga_c')]
    e = lambda y: float(est[y]['rev_avg']); eb = lambda y: float(est[y]['ebitda_avg']); ei = lambda y: float(est[y]['ebit_avg']); FM = 'FMP financial-estimates, 2026-12-24'
    qs = sorted(H['Q'])[-4:]; ttm_gp = sum(H['Q'][x]['rev']-H['Q'][x]['cogs'] for x in qs); eb4 = sum(H['Q'][x]['ebit_rep']+H['Q'][x]['da'] for x in qs); z = lambda v: [v]+[0]*8
    xa = lambda y: f'{{rev@fy{y}}}-{{rev_ast@fy{y}}}'
    return dict(ticker='FLY', name='Firefly Aerospace', cur='USD', gaap='US GAAP', ppy=4, stub=1, last_actual='2026-09-30', price=round(price, 2), price_date=date, price_src='StockAnalysis daily history, shared/data/raw/px_FLY.json',
        fy_label=lambda d: f'FY{d:%y}', segments=[('sci', 'SciTec defence software (from Nov 2025)'), ('moon', 'Moon landers and spacecraft'), ('alpha', 'Alpha launches (history: all launch work)'), ('ecl', 'Eclipse'), ('ast', 'AST licence, services, engines')], hist=H, sources=src,
        ppe_classes=[('core', 'Plant, pads and test stands', 'declining')], debt=[('nt', 'Notes payable')],
        globals=[('open_ppe_core', 'Opening PP&E', '$m', q['ppe'], 'm', 'Balance sheet 30 Sep 2026', S10Q), ('open_debt_nt', 'Opening debt: notes payable', '$m', q['debt'], 'm', 'Balance sheet 30 Sep 2026', S10Q), ('pf_q1', 'SciTec revenue before ownership, October 2025', '$m', 21.7, 'm', 'Pro forma 2025 of 328.2 less pro forma nine months of 248.8, less 57.7 reported in Q4 25', R14), ('pf_q2', 'Before ownership, Q1 26', '$m', 0, 'm', 'Owned', S10Q), ('pf_q3', 'Before ownership, Q2 26', '$m', 0, 'm', 'Owned', S10Q), ('pf_q4', 'Before ownership, Q3 26', '$m', 0, 'm', 'Owned', S10Q)],
        scalars=scal, series=ser, qinputs=[('ph_ast', 'Share of annual revenue: AST', '%', 'p', [1, .16, .23, .29, .32, .24, .25, .25, .26], 'Ramps as staff are hired', CALL), ('ph_alpha', 'Share of annual revenue: Alpha', '%', 'p', [1, .35, .10, .20, .35, .22, .24, .26, .28], 'Flight 8 in the first quarter', CALL), ('ph_moon', 'Share of annual revenue: Moon and spacecraft', '%', 'p', [1, .25, .25, .25, .25, .245, .25, .25, .255], 'Milestones, not steady growth: 16, 50 and 40 in the first three quarters of 2026 by my split', 'Quality tab'),
            ('adj_oca', 'AST: 10.0m shares received on 17 November 2026', '$m', 'm', z(AST_STK), f'10.0m x {AST_PX} (23 December close)', ASTP), ('adj_cl', 'AST: matching unearned revenue', '$m', 'm', z(AST_STK), 'Stock received ahead of the work', ASTP)],
        driver_rows=rows, costs=costs,
        shares=dict(basic=[('Common shares, 4 Nov 2026 (cover page)', 171.755841, '2026-11-04', S10Q)], options=[('Stock options', 7.597, 1.47, A+'000186016026000031/R22.htm'), ('Unvested stock units', 5.164, 0, A+'000186016026000031/R22.htm')],
            notes=['Data sites use about 167m to 172m shares. Options at 1.47 and stock units add 12m.', 'The 0.646m warrants are taken at their 12.6 book value in other claims. The dossier gives a 21.17 strike, but 12.6 for 0.646m warrants is 19.4 each, which only fits a strike near zero. Small either way.', 'Performance stock units are not disclosed in total and are missing here.']),
        case_story={'Bear': 'Alpha Flight 8 fails in early 2027 and the far-side lander does not land upright. AST pays half its licence cash, then drops its own rocket. Eclipse flies in early 2029, fails, and is stopped. The company sells shares cheaply, then is broken up around SciTec.',
            'Base': 'AST pays in early 2027. The far-side landing works and NASA buys one to two missions a year. Alpha flies twice in 2027 and six times in 2031. Eclipse makes a test flight in late 2028, two years after the first plan, and four paid flights in 2031.',
            'Bull': 'Management delivers on its own dates: Block II works in the first quarter, a second upright landing in 2027, Eclipse flies at the turn of 2027-28 and nine times in 2031, AST pays on time and buys more engines.'},
        val_note='DCF and year-5 exit weighted equally in base and bull; year-5 exit and break-up value in bear. The exit uses sales multiples because Eclipse is not at a normal margin by 2031. Tax losses left after FY36 (about 1,800 in base) are not counted after year 10: worth roughly 0.50 a share in the base cash flow value and about 0.10 in the weighted value.', verdict=VERDICT, custom_note='Break-up value at end FY29, discounted to today (used in Bear only)', custom_value=breakup, extra_tabs={'AST': astdeal, 'Eclipse': eclipse, 'Moon': moon, 'Quality': quality, 'SumOfParts': sotp, 'Stress': stress},
        reverse=dict(m0=-.30, m0_why=M0W, s2c=S2C, s2c_why=S2CW, margins=[.10, .125, .15, .20, .25], verdict=RV),
        peers=market.peers(['RKLB', 'LUNR', 'VOYG', 'RDW', 'YSS', 'KRMN', 'KTOS', 'AVAV', 'LHX', 'LMT', 'SPCX']), comp_gp=round(ttm_gp+21.7*.21, 0), comp_ebitda=round(eb4+1, 0), comp_src='Pro forma for October 2025 of SciTec: gross profit plus 21% of 21.7; EBITDA after stock pay',
        frontier=dict(title='the freight company of the inner solar system', story='People stay on the Moon, and Firefly flies the cargo. Blue Ghost lands every month or two, Eclipse flies every ten days on reused boosters, Alpha launches at a day\'s notice for the military, and other rocket builders buy its engines.',
            rev=7200, rev_why='Four parts. Moon 3,000: 15% of a lunar transport, power and communications market of about 20 billion a year in 2036, my arithmetic on Deloitte\'s August 2026 fast case (derived and sourced in companies/LUNR, where the same market gives Intuitive Machines a fifth). Eclipse and Alpha 2,800: 36 Eclipse flights at 70, the Neutron list price, plus 12 Alphas at 25; Rocket Lab flew Electron 25 times in 2026 and SpaceX flew 165 times in 2025 (space.com). Engines 400: about 55 a year at the AST price of 6.9. Spacecraft and SciTec 1,000: near my bull case',
            margin=.20, margin_why='Judgment. About what my bull case reaches in FY36 (21%); lander work earns less than launch. SpaceX earns an EBITDA margin of 37% with its own network, which Firefly does not have', mult=25, mult_why='Judgment, the same as companies/LUNR: about 32x after-tax profit for a leader still growing about 20% a year',
            shares=FRSH, shares_why='Bull-case count in FY36 (about 203M) plus about 85M for roughly 4,000 raised at an average near 47 a share to build landers, boosters and pads', my_odds=.05, my_odds_why='Judgment with a base rate. Of US companies this small, 7.7% grew faster than 30% a year after inflation for ten years (Base Rate Book, 2016, Exhibit 4, as used in companies/PL); this needs 34% a year, or about 31% after 2.5% inflation, so the rate is a little under 7.7%. The only upright commercial Moon landing and an engine licence argue for that rate. I take some off because it needs both a funded Moon base and a rocket that has not flown',
            notes=['NASA plans about 20 billion over seven years for its Moon base, or 3 billion a year. A 20 billion market needs about seven times that (companies/LUNR).', 'companies/LUNR gives a Moon-base boom 5% too. Both companies can win in the same world, so the two bets move together.', 'This outcome is left out of the bear, base and bull cases.']),
        guidance=[('Revenue', 'Q4 FY26', 130.8, 140.8, None, '{rev@fq0}', 'm', 'Implied by the FY26 guide of 440 to 450, less 309.2. No Alpha flight', REL), ('Revenue', 'FY26', 440, 450, e(2026), '{rev@fy0}', 'm', 'Inside the range', REL+' ; '+FM), ('EBITDA before stock pay', 'Q4 FY26', None, None, None, '{ebitda_adj@fq0}', 'm', 'Company figure for Q3 26 was -69.5', REL),
            ('Revenue', 'FY27', None, None, e(2027), '{rev@fy1}', 'm', 'A little below. AST starts slower than an even spread, as management said, and I hold signed missions to the schedule in the 10-Q', FM), ('Revenue without AST', 'FY27', None, None, None, xa(1), 'm', 'No consensus split. About a quarter above FY26, close to the 24% of 2026 without the purchase', JUDG), ('Revenue', 'FY28', None, None, e(2028), '{rev@fy2}', 'm', 'I have no paid Eclipse flight in 2028 and only three Alphas', FM), ('Revenue', 'FY29', None, None, e(2029), '{rev@fy3}', 'm', 'One paid Eclipse flight', FM), ('Revenue', 'FY30', None, None, e(2030), '{rev@fy4}', 'm', 'Five analysts. AST licence money has ended by then, so consensus needs many Eclipse flights', FM),
            ('EBITDA before stock pay', 'FY27', None, None, eb(2027), '{ebitda_adj@fy1}', 'm', 'FMP does not define its figure, and it is kinder than the company\'s own: it shows -209 for 2026, while the company already reported -195 after nine months and loses about 70 a quarter. That explains about 60 of the gap', FM), ('EBITDA before stock pay', 'FY28', None, None, eb(2028), '{ebitda_adj@fy2}', 'm', 'Consensus range is 97 to 546, so analysts disagree among themselves', FM), ('EBITDA before stock pay', 'FY30', None, None, eb(2030), '{ebitda_adj@fy4}', 'm', 'Biggest gap. FMP has 752 of EBITDA but only 209 of operating profit, which does not fit together', FM), ('Operating profit', 'FY30', None, None, ei(2030), '{ebit@fy4}', 'm', 'The fairer comparison', FM)],
        unit_econ=[('Alpha flights', 'i', '{al_n}'), ('Alpha cash margin before fixed cost', 'p', 'IF({rev_alpha}>0,1-{c_alpha}/{rev_alpha},0)'), ('Eclipse flights', 'i', '{ec_n}'), ('Eclipse revenue less all cash cost and development', 'm', '{rev_ecl}-{c_ecl}-{c_rde}-{cx_e}'), ('SciTec cash gross margin', 'p', '1-{sc_c}'), ('Moon and spacecraft cash gross margin', 'p', '1-{mn_c}'), ('Revenue without AST', 'm', '{rev}-{rev_ast}'), ('EBITDA before stock pay, without AST', 'm', '{ebitda_adj}-{rev_ast}+{c_ast}'), ('New lunar awards', 'n2', '{aw_n}')],
        hist_kpis=[('k_adj', 'Adjusted EBITDA as reported by the company', 'm'), ('k_fl', 'Alpha flights', 'i'), ('k_rpo', 'Firm contract value (remaining performance obligations)', 'm'), ('k_bk', 'Headline backlog', 'm')],
        summary_notes=['SciTec joined on 31 October 2025. The split of 2026 revenue between SciTec and spacecraft is my estimate.', 'AST stock is non-cash revenue. The model keeps it out of cash until the shares are sold.'])

# Values that depend on the finished model (checked after each build)
VERDICT = 'Avoid at this price'
PXI = {'Bear': [1, .4, .15, .07, .06, .055, .05, .05, .05, .05, .05], 'Base': [1, .45, .42, .46, .51, .57, .59, .61, .63, .65, .67], 'Bull': [1, 1.6, 1.8, 2, 2.24, 2.49, 2.8, 3.1, 3.5, 3.9, 4.34]}
FRSH = 290
EX5, EX5W = [.9, 2.5, 4.4], 'Blend by business. Base: SciTec 2.0x, Moon 1.5x, Alpha and Eclipse 4x, AST 1x. Bull: SciTec 2.7x, Moon 3x, Alpha 6x, Eclipse 7x, AST 3x. Bear: SciTec 1.1x, Moon 0.4x. Trailing today: Kratos 3.1x, L3Harris 2.5x, Lockheed 2.0x, Redwire 2.7x, York 1.1x, Karman 9x. The 4x for launch is what companies/RKLB gives Rocket Lab as a whole in 2031 (15x EBITDA on 28% margins), so it is kind to a rocket still losing money'
M0W = 'Kinder than the record: the trailing operating margin is about -97%, because R&D is three quarters of sales. I start from about where my base case has FY27 (-27%). Starting from the trailing figure would raise the growth needed'; S2C, S2CW = 3.5, 'About what the base case needs from FY26 to FY36: revenue added over net new plant. Customers fund working capital'
RV = ['Growth: at a 20% operating margin after stock pay, the price needs revenue to grow about 29% a year for ten years, to roughly 4.8 billion. At a defence-company margin of 10% to 12.5% it needs about 38% to 43% a year. Firefly grew about 24% in 2026 without the SciTec purchase, and 42% in 2025 on the same basis.',
      'Has anyone done it? Some have. Trailing revenue of 389 is about 274 in 2015 dollars (consumer prices 336.0 now, 237.0 in 2015). Of large US companies starting below 325 million, 11.9% grew faster than 25% a year after inflation for ten years and 7.7% faster than 30% (The Base Rate Book, Credit Suisse, 2016, Exhibit 4). Growth of 29% is about 26% after inflation, so roughly one in nine. Rocket Lab grew 77% a year from 2020 to 2025, but from 35 million.',
      'The margin is the harder half. Those one in nine did not also have to go from a trailing operating margin near -97% to +20%. BWX Technologies, a well-run government supplier, grew 8% a year from 2016 to 2025. My base case grows about 18% a year and my bull case about 27%. The AST money (400 of cash not yet confirmed and 286 of stock) is not in the enterprise value here. Counting all of it would lower the growth needed by about 2 to 3 points a year.']
