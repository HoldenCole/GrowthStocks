"""Illumina (ILMN) model configuration. All money in US$ millions. Sources: data/research.md, data/processed/facts.csv, SEC XBRL (shared/data/raw/facts_ILMN.json).
Fiscal quarters end on the Sunday nearest the calendar quarter end; they are labelled with calendar month-ends here so the shared engine can place them. FY26 has 53 weeks and ends 3 January 2027."""
import csv, sys, datetime as dt
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'shared/scripts'))
from modelkit import Row, CASES, L, F
from std import standard
from history import load
import market
P = Path(__file__).parent/'data/processed'
FACT = {r['id']: r for r in csv.DictReader(open(P/'facts.csv'))}
fv = lambda k: float(FACT[k]['value'])
S = 'https://www.sec.gov/Archives/edgar/data/1110803/'
REL = S+'000111080326000202/q326earningsrelease.htm'
Q10 = S+'000111080326000207/ilmn-20260927.htm'
K10 = S+'000111080326000024/ilmn-20251228.htm'
CALL = 'https://www.fool.com/earnings/call-transcripts/2026/10/30/illumina-ilmn-q3-2026-earnings-call-transcript/'
CALL1 = 'https://www.fool.com/earnings/call-transcripts/2026/04/30/illumina-ilmn-q1-2026-earnings-transcript/'
CALL2 = 'https://www.fool.com/earnings/call-transcripts/2026/08/03/illumina-ilmn-q2-2026-earnings-call-transcript/'
UBS = 'https://za.investing.com/news/stock-market-news/illumina-at-ubs-global-healthcare-conference-clinical-demand-drives-growth-93CH-4565668'
RIV = 'https://www.globalbankingandfinance.com/roche-launches-axelios-gene-sequencer-bid-loosen-illuminas/'
JUDG = 'Judgment'

def me(e):
    """fiscal period end -> nearest calendar quarter end"""
    d = dt.date.fromisoformat(e); c = []
    for y in (d.year-1, d.year):
        for mth, day in ((3, 31), (6, 30), (9, 30), (12, 31)): c.append(dt.date(y, mth, day))
    return min(c, key=lambda x: abs((x-d).days)).isoformat()

QS = {'2024-09-29': '2024Q3', '2024-12-29': '2024Q4', '2025-03-30': '2025Q1', '2025-06-29': '2025Q2', '2025-09-28': '2025Q3', '2025-12-28': '2025Q4', '2026-03-29': '2026Q1', '2026-06-28': '2026Q2', '2026-09-27': '2026Q3'}
YS = {'2023-12-31': 'FY2023', '2024-12-29': 'FY2024', '2025-12-28': 'FY2025'}
LINES = ('seq_cons', 'seq_instr', 'seq_svc', 'arr_cons', 'arr_instr', 'arr_svc')

def history():
    seg, kp = {'A': {}, 'Q': {}}, {'A': {}, 'Q': {}}
    for fr, D in (('A', YS), ('Q', QS)):
        for e, q in D.items():
            v = {k: fv(f'rev_{k}_{q}') for k in LINES}; tot = fv(f'rev_total_{q}')
            arr = v['arr_cons']+v['arr_instr']+v['arr_svc']; gap = tot-v['seq_cons']-v['seq_instr']-v['seq_svc']-arr   # filings round each line; the 1-2 rounding difference goes to arrays
            seg[fr][e] = {'seg_cons': v['seq_cons'], 'seg_inst': v['seq_instr'], 'seg_svc': v['seq_svc'], 'seg_arr': arr+gap}
            g = lambda k, s=1: fv(f'{k}_{q}')*s if f'{k}_{q}' in FACT else None
            kp[fr][e] = {'k_plc': g('nvx_place'), 'k_vx': g('nvx_volshare', .01), 'k_rx': g('nvx_revshare', .01), 'k_cx': g('clin_x', .01), 'k_cn': g('china_rev'), 'k_rpo': fv('rpo_'+e) if 'rpo_'+e in FACT else None, 'k_om': g('om_ng', .01), 'k_gm': g('gm_ng', .01), 'k_eps': g('eps_ng')}
            if fr == 'A': kp[fr][e]['k_cn'] = fv(f'geo_Greater_China_{q}')
    H, src = standard('ILMN', override={'cash': ['CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents']}, seg=seg, kpis=kp)   # Illumina tags cash only under this name; without the override the engine also leaves the same cash in other current assets.
    # debt comes from the engine mapping (LongTermNotesPayable + NotesPayableCurrent); no override here, so it cannot be counted twice
    X = load('ILMN'); at = lambda tag, e: max((r for r in X[tag] if r['end'] == e), key=lambda r: r['filed'])['val']/1e6
    for fr in 'AQ':
        for e, o in H[fr].items():
            if 'assets_rep' not in o or e < '2023-12-01': continue
            cur = at('ContractWithCustomerLiabilityCurrent', e); tot = at('ContractWithCustomerLiability', e)
            o['ap'] -= cur; o['ocl'] += cur; o['cl'] = tot; o['oncl'] -= tot-cur    # accrued liabilities as reported already contain current contract liabilities; the long-term part sits in other liabilities
    assert abs(H['Q']['2026-09-27']['oca']-293) < 1 and abs(H['A']['2025-12-28']['oca']-238) < 1, 'other current assets must equal the reported prepaid and other line'
    da = {'2026-03-29': 51+18, '2026-06-28': 102+37-69, '2026-09-27': 154+57-139}   # Depreciation + AmortizationOfIntangibleAssets, year-to-date differences
    for e, v in da.items(): H['Q'][e]['da'] = float(v)
    H['A'] = {me(e): v for e, v in H['A'].items() if e >= '2023-06'}; H['Q'] = {me(e): v for e, v in H['Q'].items() if e >= '2024-09-01'}
    src = [s for s in src if (s[1] == 'A' and s[2] >= '2023-06') or (s[1] == 'Q' and s[2] >= '2024-09-01')]
    src.append(('da', 'Q', '2026 quarters', '69 / 70 / 72', 'Depreciation plus AmortizationOfIntangibleAssets, year-to-date differences', '10-Q', Q10, '2026-10-30'))
    for k, r in FACT.items():
        if k.startswith(('rev_', 'nvx_', 'clin_', 'china_', 'geo_Greater', 'rpo_', 'guide', 'cap_', 'bb_', 'om_ng', 'gm_ng', 'eps_ng', 'tariff', 'amort_', 'sbc_', 'ind_', 'cons_', 'res_growth', 'tax_')):
            src.append((r['description'], '', r['period_or_asof'], r['value']+' '+r['unit'], r['id'], r['type'], r['source_url'], '2026-12-24'))
    return H, src

# ------------------------------------------------------------------ extra tabs
def pricevol(m, ws):
    """What the disclosed NovaSeq X shares say about price per gigabase"""
    m.title('PriceVolume', 'How much of the price fall is the move to NovaSeq X, and how much is NovaSeq X itself getting cheaper?', 'Management gives the share of high-throughput gigabases and the share of high-throughput consumables revenue that run on NovaSeq X. Two shares are enough to back out relative price per gigabase. My inference, not a company figure.')
    qs = ['2024Q4', '2025Q1', '2025Q2', '2025Q3', '2025Q4', '2026Q1', '2026Q2', '2026Q3']
    m.head(ws, 4, ['']+[f'Q{q[-1]} {q[:4]}' for q in qs])
    rows = [('Share of high-throughput gigabases on X (reported)', lambda c, i: fv('nvx_volshare_'+qs[i])/100, 'p'), ('Share of high-throughput consumables revenue on X (reported)', lambda c, i: fv('nvx_revshare_'+qs[i])/100, 'p'),
            ('Price per gigabase on X as a fraction of the older machines', lambda c, i: f'=({c}6/{c}5)/((1-{c}6)/(1-{c}5))', '0.00'),
            ('Average price per gigabase (older machines = 1.00, held flat)', lambda c, i: f'={c}5*{c}7+(1-{c}5)', '0.00'),
            ('Change from a year earlier', lambda c, i: f'={c}8/{L(2+i-4)}8-1' if i > 3 else None, 'p'),
            ('   of which moving work to X, at last year\'s X price', lambda c, i: f'=({c}5*{L(2+i-4)}7+(1-{c}5))/{L(2+i-4)}8-1' if i > 3 else None, 'p'),
            ('   of which X itself becoming cheaper', lambda c, i: f'={c}9-{c}10' if i > 3 else None, 'p')]
    for j, (lab, f, fmt) in enumerate(rows):
        m.put(ws, 5+j, 1, lab)
        for i in range(8):
            v = f(L(2+i), i)
            if v is not None: m.put(ws, 5+j, 2+i, v, fmt, None if isinstance(v, str) else '0000FF')
    m.put(ws, 13, 1, 'How sure is this? Shares are rounded to a whole point. Q3 2026 X price ratio if the volume share is:'); m.put(ws, 14, 1, '   one point lower'); m.put(ws, 14, 2, '=(I6/(I5-0.01))/((1-I6)/(1-I5+0.01))', '0.00'); m.put(ws, 15, 1, '   one point higher'); m.put(ws, 15, 2, '=(I6/(I5+0.01))/((1-I6)/(1-I5-0.01))', '0.00')
    m.put(ws, 17, 1, 'High-throughput revenue lost if every older-machine job moved to X today, before extra volume'); m.put(ws, 17, 2, '=1-I7/I8', 'p')
    m.put(ws, 18, 1, 'Management expects clinical conversion to reach only 80-85% in the coming quarters, so not all of that goes soon.', italic=True)
    ws.column_dimensions['A'].width = 82
    for i in range(8): ws.column_dimensions[L(2+i)].width = 11

def cleanq3(m, ws):
    m.title('CleanQ3', 'Q3 2026 with and without tariff refunds', 'Refunds of import duties cut costs by 79 and credits passed to customers cut revenue by 37. Neither will repeat. The forecast starts from the clean column.')
    m.head(ws, 4, ['US$ millions', 'As reported', 'Tariff refunds', 'Clean', 'Q3 2025', 'Clean growth', 'Source'])
    h = lambda k, e: m.h('Q', k, e); a, b = '2026-09-30', '2025-09-30'
    R = [('Revenue', '='+h('rev', a), -37, '='+h('rev', b)), ('Cost of revenue', '='+h('cogs', a), -79, '='+h('cogs', b)), ('Gross profit', '=B5-B6', '=C5-C6', '=E5-E6'), ('Operating expense', '='+h('rnd', a)+'+'+h('sga', a), '=C7-C9', '='+h('rnd', b)+'+'+h('sga', b)), ('Operating income (GAAP)', '=B7-B8', 33, '=E7-E8'),
         ('Deal amortization and transformation costs', 20, 0, 38), ('Operating income (non-GAAP, still after stock comp)', '=B9+B10', '=C9', '=E9+E10')]
    for j, (lab, x, y, d) in enumerate(R):
        r = 5+j; m.put(ws, r, 1, lab)
        for c_, v in ((2, x), (3, y), (5, d)): m.put(ws, r, c_, v, 'm', None if isinstance(v, str) else '0000FF')
        m.put(ws, r, 4, f'=B{r}-C{r}', 'm', bold=True); m.put(ws, r, 6, f'=D{r}/E{r}-1', 'p'); m.put(ws, r, 7, REL)
    m.put(ws, 13, 1, 'Non-GAAP operating margin')
    for c in 'BDE': m.put(ws, 13, 'ABCDE'.index(c)+1, f'={c}11/{c}5', 'p')
    m.put(ws, 14, 1, 'Non-GAAP earnings per share'); m.put(ws, 14, 2, 1.62, 'px', '0000FF'); m.put(ws, 14, 3, .18, 'px', '0000FF'); m.put(ws, 14, 4, '=B14-C14', 'px', bold=True); m.put(ws, 14, 5, 1.34, 'px', '0000FF'); m.put(ws, 14, 6, '=D14/E14-1', 'p'); m.put(ws, 14, 7, REL)
    m.put(ws, 16, 1, 'Stock comp in the quarter, already deducted in every line above'); m.put(ws, 16, 2, '='+h('sbc', a), 'm'); m.put(ws, 17, 1, 'Proof: non-GAAP operating income is only 20 above GAAP, and the listed adjustments (deals 15, transformation 5) explain all of it. Stock comp of 74 is not on the list, so non-GAAP earnings already bear it.', italic=True)
    ws.column_dimensions['A'].width = 62
    for c in 'BCDEF': ws.column_dimensions[c].width = 14

def nongaap(m, ws):
    m.title('NonGAAP', 'Bridge from model earnings to the non-GAAP numbers analysts quote', 'Non-GAAP adds back amortization of acquired assets and one-off costs. It does NOT add back stock compensation. FY26 is nine months reported (clean of refunds) plus the Q4 forecast.')
    ys = list(range(0, 11)); r = 3
    for n in CASES:
        r += 1; m.head(ws, r, [n+' case']+[m.fyl[y] for y in ys]); t = r
        ref = lambda k, y: m.ref(n, k, 'fy', y); q = lambda k: m.ref(n, k, 'fq', 0); tx = f"{n}!$D${m.sr['tax_rate']}"
        items = [('Revenue, clean', lambda y: f"={ref('rev',y)}"+('+37' if y == 0 else ''), 'm0'), ('Non-GAAP operating income', lambda y: f"={ref('ebit',y)}+{ref('amort',y)}+{ref('c_one',y)}" if y else f"=791+{q('ebit')}+{q('amort')}+{q('c_one')}", 'm0'), ('Non-GAAP operating margin', lambda y: f'={L(2+y)}{t+2}/{L(2+y)}{t+1}', 'p'),
                 ('Non-GAAP EPS', lambda y: f"=({ref('ni',y)}+({ref('amort',y)}+{ref('c_one',y)})*(1-{tx}))/{ref('sh',y)}" if y else f"=3.90+({q('ni')}+({q('amort')}+{q('c_one')})*(1-{tx}))/{q('sh')}", 'px'), ('Today\'s price / non-GAAP EPS', lambda y: f"={m.G['price']}/{L(2+y)}{t+4}", 'x')]
        for j, (lab, f, fmt) in enumerate(items):
            m.put(ws, t+1+j, 1, lab)
            for y in ys: m.put(ws, t+1+j, 2+y, f(y), fmt)
        r = t+len(items)+1
        if n == 'Base':
            m.put(ws, r, 1, 'Analyst consensus EPS')
            for y, v in enumerate([5.426, 6.175, 7.077, 7.895, 8.93]): m.put(ws, r, 2+y, v, 'px', '0000FF')
            r += 1; m.put(ws, r, 1, 'My EPS vs consensus')
            for y in range(5): m.put(ws, r, 2+y, f'={L(2+y)}{t+4}/{L(2+y)}{r-1}-1', 'p')
            r += 1
    ws.column_dimensions['A'].width = 44
    for y in ys: ws.column_dimensions[L(2+y)].width = 11

def share(m, ws):
    m.title('MarketShare', 'Does the forecast fit inside the market?', 'Sequencing market about 7.3bn and Illumina about 70% of it, per analysts quoted by Reuters in June 2026 (secondary). The market growth rate is my assumption.')
    m.put(ws, 4, 1, 'Sequencing market 2026 ($m)'); m.put(ws, 4, 2, 7300, 'm0', '0000FF'); m.put(ws, 5, 1, 'Market growth per year, first five years'); m.put(ws, 5, 2, .09, 'p', '0000FF'); m.put(ws, 6, 1, 'Market growth per year, next five'); m.put(ws, 6, 2, .08, 'p', '0000FF'); m.put(ws, 4, 3, RIV); m.put(ws, 5, 3, 'In 2024 the company claimed clinical would grow 18% and research 6% a year; I use less because prices keep falling')
    ys = (1, 2, 3, 5, 10); m.head(ws, 8, ['']+[m.fyl[y] for y in ys]); m.put(ws, 9, 1, 'Market')
    for j, y in enumerate(ys): m.put(ws, 9, 2+j, f'=$B$4*(1+$B$5)^{min(y,5)}*(1+$B$6)^{max(0,y-5)}', 'm0')
    for i, n in enumerate(CASES):
        m.put(ws, 10+2*i, 1, f'{n}: sequencing revenue'); m.put(ws, 11+2*i, 1, f'{n}: implied share', bold=True)
        for j, y in enumerate(ys): m.put(ws, 10+2*i, 2+j, f"={m.ref(n,'rev','fy',y)}-{m.ref(n,'rev_arr','fy',y)}", 'm0'); m.put(ws, 11+2*i, 2+j, f'={L(2+j)}{10+2*i}/{L(2+j)}9', 'p', bold=True)
    m.put(ws, 17, 1, 'Same definition, 2026 clean'); m.put(ws, 17, 2, f"=({m.ref('Base','rev','fy',0)}+37-{m.ref('Base','rev_arr','fy',0)})/B4", 'p')
    ws.column_dimensions['A'].width = 48
    for j in range(2, 8): ws.column_dimensions[L(j)].width = 12

def config():
    H, src = history(); q = H['Q']['2026-09-30']; date, price = market.close('ILMN'); est = {int(r['year']): r for r in csv.DictReader(l for l in open(P.parent/'raw/fmp_estimates.csv') if not l.startswith('#'))}
    notes = [('n27', '5.750% notes due 2027', 499, 'Principal 500'), ('n29', '4.950% notes due 2029', 297, 'Principal 300, net proceeds about 297'), ('n30', '4.750% notes due 2030', 497, 'Principal 500'), ('n31', '2.550% notes due 2031', 496, 'Principal 500. The 1,789 carrying total is reported; the split of the 11 discount is my estimate'), ('new', 'New notes', 0, 'None yet')]
    assert abs(sum(n[2] for n in notes)-q['debt']) < .6, 'debt tranches must equal the debt in history'
    B = lambda be, ba, bu: {'Bear': be, 'Base': ba, 'Bull': bu}
    gr = lambda x0, g, n=10: [round(x0*(1+g)**i, 2) for i in range(n)]
    ser = []
    def s(k, lab, u, f, v, why, source=JUDG, *seed): ser.append((k, lab, u, f, v, why, source, *seed))
    # ---- high-throughput consumables outside China: gigabases x revenue per gigabase
    s('g_vc', 'Clinical gigabase growth, high-throughput, outside China (FY26: reference only)', '%', 'p', B([.55, .25, .20, .17, .16, .15, .14, .13, .12, .11, .10], [.55, .37, .30, .265, .235, .21, .195, .18, .165, .15, .135], [.55, .38, .35, .31, .28, .25, .225, .205, .185, .17, .155]),
      ['Large cancer and prenatal labs qualify a second supplier for new tests from 2027. Total market volume keeps growing; Illumina gets less of it', 'Total output has grown more than 30% every quarter for two years and clinical "well above that". I infer 50-65% for clinical in 2026. Growth slows as conversion ends and tests mature. Blended with research this gives about 26% in FY27, the company\'s own long-run planning rate (mid-20s)', 'Cancer-recurrence tests and whole genomes scale faster; converted customers sequence deeper'], CALL1)
    s('g_vr', 'Research gigabase growth, high-throughput, outside China (FY26: reference only)', '%', 'p', B([.08, .03, .03, .05, .05, .05, .05, .05, .05, .05, .05], [.08, .09, .11, .11, .11, .105, .10, .095, .09, .09, .085], [.08, .12, .14, .14, .14, .13, .12, .115, .11, .105, .10]),
      ['US research budgets cut again; academic labs buy cheaper rival boxes', 'Research revenue fell 6% in Q3 26 with about 90% already on X, so volume can only be up a little. Management sees it stabilising', 'Large population and AI-training data projects such as Singapore\'s 450,000 genomes'], CALL)
    s('v_c', 'Share of clinical gigabases on NovaSeq X', '%', 'p', B([.78, .83, .87, .90, .92, .93, .94, .95, .96, .96, .96], [.78, .83, .86, .885, .905, .92, .935, .945, .955, .96, .96], [.78, .82, .845, .865, .885, .90, .915, .93, .94, .95, .95]), 'Stuck at 78% in Q2 and Q3 26. Management expects 80-85% "in the coming quarters" because some customers keep approved tests on the older NovaSeq 6000. In the bear, rivals force the pace; slower conversion helps revenue', CALL, .59)
    s('v_r', 'Share of research gigabases on NovaSeq X', '%', 'p', [.91, .93, .945, .955, .96, .965, .97, .97, .97, .97, .97], '90% in Q1 26. Nearly done', CALL1, .88)
    s('dp_x', 'Change in revenue per gigabase on NovaSeq X (FY26: reference only)', '%', 'p', B([-.14, -.17, -.16, -.13, -.10, -.08, -.07, -.065, -.06, -.06, -.06], [-.14, -.09, -.08, -.075, -.07, -.065, -.0625, -.06, -.06, -.055, -.055], [-.14, -.08, -.06, -.055, -.055, -.05, -.05, -.05, -.05, -.045, -.045]),
      ['Roche, Element and Ultima quote 60-150 per genome against about 200. Illumina matches to keep the big labs', 'Backed out of reported shares, X revenue per gigabase was about 15% lower than a year earlier on average over four quarters, relative to older machines, but only 3% lower in Q3 26; rounding is large (PriceVolume tab). I take 9%, between the two: management says research pricing is "normal" but three cheaper rivals launched in 2026', 'Rivals stay niche; library prep and software matter more than price'], 'Inference from '+CALL+' ; rivals: '+RIV)
    s('dp_l', 'Change in revenue per gigabase on older machines', '%', 'p', B([0, -.05, -.05, -.04, -.04, -.04, -.04, -.04, -.04, -.04, -.04], [0]+[-.02]*10, [0]+[-.01]*10), 'Customers who stay are locked into approved tests, so price holds. Weak evidence', JUDG)
    s('g_mt', 'Growth in mid- and low-throughput consumables (NextSeq, MiSeq), outside China (FY26: reference only)', '%', 'p', B([-.075, -.09, -.08, -.05, -.03, -.02, -.01, -.01, -.01, -.01, -.01], [-.075, -.045, -.025, -.01, 0, .005, .01, .01, .015, .015, .015], [-.075, -.02, 0, .015, .02, .025, .03, .03, .03, .03, .03]), ['German injunction on MiSeq spreads; cheap rivals such as Element take labs', 'Calls describe mid-throughput as "muted" and hurt by the macro climate. New MiSeq i100 (1,000 placed in 2025) steadies it. Dollar size is my inference', 'Research funding recovers'], CALL2)
    s('cn', 'Greater China revenue, all products (FY26 column = full year)', '$m', 'm', B([224, 130, 40, 30, 30, 30, 30, 30, 30, 30, 30], [225, 222, 215, 212, 212, 214, 216, 218, 220, 222, 224], [226, 238, 248, 258, 268, 279, 290, 302, 314, 326, 339]), ['China answers the US listing of BGI and MGI (October 2026) with a new ban', 'Nine months 2026: 167. Fell from 384 in FY23 to 243 in FY25; quarterly sales have been 52-59 for five quarters. Still on China\'s Unreliable Entity List', 'Ban stays lifted and instruments ship again'], Q10, 243)
    # ---- instruments
    s('x_n', 'NovaSeq X placements (FY26 column = full year)', '#', 'i', B([338, 230, 190, 170, 160, 160, 160, 160, 160, 160, 160], [340, 305, 290, 290, 295, 300, 305, 310, 315, 320, 325], [342, 340, 345, 355, 365, 375, 385, 395, 400, 405, 410]), ['Labs that took 360 systems in a year have spare capacity, and new buyers split orders with Roche and Ultima', 'More than 255 in nine months; Q4 guided below last year\'s 100+. Management says placements will not drive 2027 growth. Replacements begin around 2030', 'Labs keep adding capacity'], CALL, 260)
    s('x_p', 'Average revenue per NovaSeq X placed', '$m', 'n2', B([.92, .84, .78, .75, .73, .72, .72, .72, .72, .72, .72], [.92, .91, .90, .89, .88, .88, .88, .88, .88, .89, .90], [.92, .92, .92, .92, .92, .93, .94, .95, .96, .97, .98]), 'List price 0.985 (X) and 1.25 (X Plus). Realised price is not disclosed; I assume some discount, checked against reported instrument revenue. Roche lists at 0.75, Element 0.69', RIV)
    s('g_oi', 'Growth in other sequencing instruments, outside China (FY26: reference only)', '%', 'p', B([-.05, -.10, -.08, -.05, -.03, 0, 0, 0, 0, 0, 0], [-.05, -.01, .01, .02, .02, .02, .02, .02, .02, .02, .02], [-.05, .04, .05, .05, .04, .04, .03, .03, .03, .03, .03]), 'NextSeq, MiSeq, NovaSeq 6000. Dollar size is what is left after NovaSeq X', JUDG)
    s('x_ret', 'NovaSeq X retired each year, % of opening base', '%', 'p', [0, 0, 0, .01, .02, .03, .04, .05, .05, .06, .06], 'First units shipped in 2023; I assume a seven to ten year life. Only feeds the pull-through check', JUDG)
    # ---- services, arrays, SomaLogic, new products
    s('g_sv', 'Growth in service contracts and lab services, outside China (FY26: reference only)', '%', 'p', B([.06, .02, .01, .01, .01, .01, .01, .01, .01, .01, .01], [.06, .055, .055, .05, .05, .045, .045, .04, .04, .04, .04], [.06, .07, .07, .065, .06, .06, .055, .055, .05, .05, .05]), 'Sequencing service grew 7% in Q1 26, 14% in Q2 and 7% clean in Q3. A larger installed base needs more contracts', REL)
    s('dl', 'Development and licensing revenue (FY26 column = full year)', '$m', 'm', B([148]+gr(130, 0), [150]+gr(152, .02), [152]+gr(160, .04)), '38, 43 and 33 in the first three quarters of 2026. Lumpy, tied to drug-company partnerships', Q10)
    s('newp', 'Extra revenue from new products above FY26 (BioInsight data, single-cell, spatial)', '$m', 'm', B([0, 8, 15, 22, 28, 34, 40, 45, 50, 55, 60], [0, 25, 55, 90, 125, 160, 195, 230, 260, 290, 315], [0, 50, 110, 180, 260, 340, 420, 500, 570, 640, 700]), ['Little traction', 'Company expects new products, SomaLogic included, to add 1 to 2 points of growth in 2027, or 46-93. SomaLogic is counted separately, so I take the lower half', 'Becomes a real second business'], 'https://quartr.com/events/illumina-inc-ilmn-jefferies-global-healthcare-conference_3YN8IiXZ')
    s('g_ar', 'Growth in arrays excluding SomaLogic, outside China (FY26: reference only)', '%', 'p', B([-.07, -.07, -.07, -.06, -.05, -.04, -.03, -.03, -.03, -.03, -.03], [-.07]+[-.03, -.02, -.015, -.01, -.01, -.01, -.01, -.01, -.01, -.01], [-.07, 0, .01, .01, .01, .01, .01, .01, .01, .01, .01]), 'Mature genotyping product, slowly replaced by sequencing. Fell about 7% in 2026 once SomaLogic is removed (inferred)', Q10)
    s('so', 'SomaLogic revenue (FY26 column = 11 months owned)', '$m', 'm', B([95, 100, 104, 108, 112, 116, 120, 124, 128, 132, 136], [96, 116, 134, 152, 170, 187, 204, 220, 235, 249, 262], [97, 130, 165, 205, 250, 295, 340, 385, 425, 460, 490]), 'Not disclosed. 2.4 points of growth in Q3 26 implies about 26 a quarter; "towards the high end of our deal expectations"', 'Inference from '+REL)
    # ---- costs
    s('c_cons_v', 'Variable cash cost of sequencing consumables', '%', 'p', B([.15, .165, .182, .195, .20, .205, .205, .205, .205, .205, .205], [.15, .15, .149, .148, .147, .146, .145, .145, .145, .145, .145], [.15, .148, .146, .144, .142, .14, .14, .14, .14, .14, .14]), ['Price falls faster than cost per gigabase', 'Holding this flat means cost per gigabase must fall about as fast as price, roughly 10% a year. Denser flow cells have done that so far. Split between products is not disclosed: product cost was about 28% of product revenue in clean Q3 26, before separating fixed cost', 'Denser flow cells (14 and 35 billion reads) cut cost faster than price'], REL)
    s('c_inst_v', 'Variable cash cost of instruments', '%', 'p', B([.62, .67, .70, .70, .70, .70, .70, .70, .70, .70, .70], [.62, .62, .62, .61, .61, .60, .60, .60, .60, .60, .60], [.62, .60, .59, .58, .58, .57, .57, .57, .57, .57, .57]), 'Not disclosed. Instruments earn a low margin so that consumables can earn a high one; memory-chip and freight costs are rising', JUDG+'; '+CALL)
    s('c_svc_v', 'Variable cash cost of service, licensing and new products', '%', 'p', B([.35, .37, .38, .39, .40, .40, .40, .40, .40, .40, .40], [.35, .35, .345, .34, .34, .34, .34, .34, .34, .34, .34], [.35, .34, .33, .32, .31, .31, .30, .30, .30, .30, .30]), 'Service and other cost was 82 on about 187 of clean service revenue in Q3 26 (44%), of which I treat about 9 points as fixed or non-cash', REL)
    s('c_arr_v', 'Variable cash cost of arrays and SomaLogic', '%', 'p', B([.27, .29, .30, .31, .32, .32, .32, .32, .32, .32, .32], [.27, .265, .26, .255, .25, .25, .25, .25, .25, .25, .25], [.27, .26, .25, .24, .235, .23, .23, .23, .23, .23, .23]), 'Not disclosed. SomaLogic carries a lower margin and cost 100bp of group margin in 2026', JUDG)
    s('fx_ops', 'Fixed manufacturing, supply chain and service cost (cash)', '$m', 'm', B([57, 228, 218, 208, 204, 204, 206, 209, 212, 215, 218], [57, 232, 240, 249, 258, 268, 279, 290, 301, 313, 325], [57, 236, 252, 270, 290, 311, 333, 356, 380, 405, 430]), 'Plants, quality and logistics overhead. Sized so that clean Q3 26 non-GAAP gross margin comes out at 69.4%', 'Judgment, fitted to '+REL)
    s('rd', 'R&D (cash)', '$m', 'm', B([215, 865, 805, 735, 700, 690, 695, 705, 718, 732, 748], [215, 882, 940, 1000, 1062, 1126, 1194, 1265, 1341, 1422, 1507], [215, 905, 1000, 1110, 1230, 1360, 1500, 1650, 1800, 1955, 2120]), ['Management cuts by a fifth in 2028-30 after the margin miss, then holds it near inflation', 'Q3 26 was 244 including 25 of stock comp and some depreciation. Rivals force steady investment; grows about 6% a year, in line with sales', 'Raised 9-11% a year with success, so margins do not run away'], REL)
    s('sg_v', 'SG&A that moves with sales (cash), % of revenue', '%', 'p', [.06]*11, 'Commissions, freight, credit costs. Split not disclosed', JUDG)
    s('sg_f', 'SG&A that is fixed (cash)', '$m', 'm', B([149, 590, 555, 515, 495, 490, 495, 503, 512, 521, 531], [149, 588, 616, 647, 679, 713, 749, 786, 825, 866, 909], [149, 600, 645, 705, 775, 850, 930, 1020, 1115, 1215, 1320]), 'Q3 26 SG&A was 281 including 45 of stock comp, some depreciation and about 9 of refund-related cost. Grows about 5% a year in the base. Bear is cut by a fifth. New enterprise system goes live in the first half of 2027', REL)
    s('oneoff', 'One-off costs: transformation, integration, legal', '$m', 'm', B([6, 60, 200, 70, 25, 10, 10, 10, 10, 10, 10], [6, 24, 12, 10, 10, 10, 10, 10, 10, 10, 10], [6, 22, 10, 8, 8, 8, 8, 8, 8, 8, 8]), ['Restructuring in 2027-29, and a settlement of the class action due for trial in March 2028', 'Transformation costs were 15 in nine months of 2026', 'As base'], REL)
    s('sbc_pct', 'Stock compensation as % of revenue', '%', 'p', B([.062, .062, .062, .061, .06, .06, .06, .06, .06, .06, .06], [.062, .061, .060, .059, .058, .057, .056, .055, .055, .055, .055], [.062, .061, .059, .057, .055, .054, .053, .052, .051, .05, .05]), 'Q3 26 75 (6.4% of clean revenue), FY25 6.3%, FY24 8.5%. This sits INSIDE non-GAAP costs, so earnings already bear it', S+'000111080326000207/R53.htm')
    # ---- capital
    s('capex_core_p', 'Capex % of revenue', '%', 'p', B([.037, .033, .030, .029, .029, .029, .029, .029, .029, .029, .029], [.037, .036, .037, .038, .038, .038, .038, .038, .038, .038, .038], [.037, .040, .042, .043, .043, .042, .042, .041, .041, .04, .04]), '3.4% in FY25 and 3.5% in nine months of 2026, well below depreciation. That cannot last with volume up more than 20% a year, so it rises. It was 11% in 2017', K10)
    s('dep_core_r', 'Depreciation rate on net plant', '%', 'p', [.28, .275, .265, .255, .25, .25, .25, .25, .25, .25, .25], 'Q3 26 depreciation of 52 on 745 of opening net plant is 28% a year', Q10)
    s('amort_d', 'Amortization of acquired intangibles', '$m a year', 'm', [20, 78, 76, 46, 40, 33, 25, 22, 20, 17, 14], '10-Q schedule to 2030: 20, 78, 76, 46, 40, then 131 in total', S+'000111080326000207/R8.htm')
    s('cash_yield', 'Interest earned on cash', '%', 'p', [.038, .037, .035, .033, .032, .032, .032, .032, .032, .032, .032], 'Q3 26 interest income 12 on about 1,170 of average cash; three-month Treasury 4.46%, over a third of cash is abroad', Q10)
    s('px_index', 'Share price path for buybacks and stock awards (multiple of today)', 'x', 'n2', B([1, 0.78, 0.62, 0.48, 0.38, 0.3, 0.31, 0.33, 0.35, 0.36, 0.38], [1, 1.04, 1.07, 1.11, 1.15, 1.19, 1.28, 1.37, 1.48, 1.59, 1.7], [1, 1.15, 1.32, 1.52, 1.74, 2.0, 2.17, 2.36, 2.56, 2.78, 3.02]), 'Runs from today to each case\'s own year-5 and year-10 share price', JUDG)
    s('buyback', 'Buybacks', '$m', 'm', B([25, 400, 250, 250, 400, 550, 650, 700, 740, 780, 800], [25, 700, 1000, 1250, 1400, 1550, 1700, 1850, 2000, 2150, 2300], [25, 750, 1200, 1550, 1900, 2250, 2600, 2950, 3250, 3550, 3850]), ['Slowed to protect the balance sheet, then resumed', 'About 750 in 2025 at 96 a share, 375 in nine months of 2026 but only 9 in Q3 at 191. 1,770 of authority left. I assume most free cash flow goes to buybacks, at prices above my value', 'As base, larger'], Q10)
    for k, lab, v, why in [('ar', 'Receivables', B([.180]+[.170]*10, [.178]+[.170]*10, [.178]+[.168]*10), 'Q3 26 16% of trailing revenue; year-ends run higher (19.7% in FY25)'), ('inv', 'Inventory', B([.143, .145, .148, .15, .15, .15, .15, .15, .15, .15, .15], [.142, .138, .135, .133, .13, .13, .13, .13, .13, .13, .13], [.142, .135, .13, .128, .125, .125, .125, .125, .125, .125, .125]), 'Q3 26 14.5%; up 13% in a year on memory and component buying'), ('oca', 'Other current assets', [.062]+[.06]*10, 'Q3 26 6.4%'), ('ap', 'Payables and accrued', [.200]+[.196]*10, 'Q3 26 19.6% (excluding customer advances); higher at year-end when bonuses accrue')]:
        s(k+'_pct', lab+' as % of revenue', '%', 'p', v, why, Q10)
    s('cl_pct', 'Contract liabilities as % of revenue', '%', 'p', [.074]+[.071]*10, 'Q3 26 7.0%, year-end FY25 8.0%. Prepaid service contracts', Q10)
    s('ocl_pct', 'Other current liabilities as % of revenue', '%', 'p', [0]*11, 'None: every other current item is in accrued liabilities', Q10)
    # ---- debt: refinance at maturity, gross debt flat
    for k, y, amt, r_, w in [('n27', 1, 499, .0575, '13 December 2027'), ('n29', 3, 297, .0495, '19 September 2029'), ('n30', 4, 497, .0475, '12 December 2030'), ('n31', 5, 496, .0255, '23 March 2031')]:
        s('repay_'+k, f'Repayment: {w[-4:]} notes', '$m', 'm', [amt if i == y else 0 for i in range(11)], f'Matures {w}', Q10); s('rate_'+k, f'Interest rate: {w[-4:]} notes', '%', 'p', [r_]*11, 'Coupon', Q10)
    s('draw_new', 'New notes to replace maturing ones', '$m', 'm', [0, 499, 0, 297, 497, 496]+[0]*5, 'Gross debt held near 1.8bn, about 1.4x EBITDA. The company refinanced the same way in August 2026', JUDG); s('rate_new', 'Interest rate: new notes', '%', 'p', B([.065]*11, [.057]*11, [.055]*11), 'August 2026 three-year notes priced at Treasuries plus 65bp; five-year Treasury is 4.87%', S+'000119312526341332/d173650d424b2.htm')

    c = lambda k, lab, u, f, v, why, so=JUDG: (k, lab, u, f, v, why, so)
    scal = [
        c('prob', 'Probability', '%', 'p', [.30, .50, .20], 'Bear 30%: three rivals launched cheaper high-throughput machines in 2026, X revenue per gigabase is already falling, customers are concentrated, and Illumina has stalled for years before (revenue was lower in 2025 than in 2021). Bull 20%: needs mid-teens or better clinical growth for years, slower price erosion and new products at the same time. Base gets half because clinical demand is broad and shows in reported numbers'),
        c('wacc', 'Discount rate', '%', 'p', .10, 'The guide\'s starting point for a profitable, moderate-risk business, and I keep it. Lower: about two thirds of revenue is repeat consumables, net debt is small, notes yield only 0.65 points over Treasuries. Higher: beta 1.46, 10-year Treasury at 5.03%, and concentrated customers. The two roughly cancel. The Sensitivity tab shows 8% to 12%', 'US Treasury 2026-12-23; StockAnalysis beta'),
        c('tg', 'Terminal growth', '%', 'p', [.02, .035, .035], 'Long-run nominal growth; bear lower because price erosion does not stop'),
        c('tm', 'Terminal operating margin (after stock comp)', '%', 'p', [.165, .29, .33], 'Best year in the last eight was 27.8% (GAAP, FY19: 985 on 3,543). Each case ends near its own FY36 level. Base is a little above the 2019 level; bull well above; bear is a price war that sticks', 'XBRL OperatingIncomeLoss, facts_ILMN.json'),
        c('ronic', 'Return on new capital after year 10', '%', 'p', [.12, .30, .35], 'Light in plant (capex under 4% of sales); growth mostly needs R&D, which is already in the margin'),
        c('tax_rate', 'Tax rate', '%', 'p', .21, 'Non-GAAP rate has been 20.5%; GAAP 17.6% in nine months of 2026. Singapore incentives (0.24 of FY25 EPS) start to expire in 2035', S+'000111080326000024/R18.htm'),
        c('am_ded', 'Share of acquired-intangible amortization that is tax deductible', '%', 'p', .45, 'The 10-Q says SomaLogic goodwill is tax deductible, so I treat its intangibles (186 at purchase, just under half of the 391 left) the same way. The rest came with share deals and is assumed not deductible', Q10),
        c('dep_cogs', 'Share of depreciation in cost of revenue', '%', 'p', .55, 'Plants and service equipment; not disclosed'), c('dep_rnd', 'Share of depreciation in R&D', '%', 'p', .15, 'Not disclosed'),
        c('am_cogs', 'Share of amortization in cost of revenue', '%', 'p', .93, 'Nine months 2026: 53 of 57', REL), c('sbc_cogs', 'Share of stock comp in cost of revenue', '%', 'p', .07, 'Nine months 2026: 15 of 207', S+'000111080326000207/R53.htm'), c('sbc_rnd', 'Share of stock comp in R&D', '%', 'p', .36, 'Nine months 2026: 75 of 207', S+'000111080326000207/R53.htm'),
        c('min_cash', 'Minimum cash before the model issues shares', '$m', 'm', 500, 'Also has an undrawn 1,000 revolver', Q10),
        c('nol0', 'Tax losses available at start', '$m', 'm', 0, 'Federal losses are only 59, worth about 12, and use is limited; counted in other claims so they do not flatter Q4 earnings. State losses of 1,829 are worth little and mostly reserved', S+'000111080326000024/R18.htm'),
        c('other_claims', 'Other claims and assets', '$m', 'm', [-240, -65, -15], 'GRAIL revenue rights -36 (2.5% of GRAIL revenue to 2033). Lease payments not in earnings -133 (lease liability 524 less asset 356, after tax: written-down offices still paid for in cash). Note discount -11. Private investments +55. Federal tax credits +100 (173 on hand, discounted) and losses +12. Then lawsuits: -50 base, -225 bear (on top of the settlement in costs), 0 bull. No reserve is disclosed', S+'000111080326000207/R14.htm ; '+Q10),
        c('exit_metric', 'Exit multiple basis (1 = EBITDA before stock comp, 2 = sales)', '#', 'i', 1, 'All cases earn EBITDA'),
        c('exit_eb5', 'Year-5 EV / EBITDA before stock comp', 'x', 'x', [8.5, 15.5, 19], 'Peers trade on EBITDA AFTER stock comp: Danaher 22.8x, Agilent 23.9x, Thermo 24.9x, Bruker 19.1x. I assume about 18x after stock comp in the base, a fifth below Danaher, Agilent and Thermo, because growth is about 6% by then. That is 15.5x before stock comp, which is about 15% of EBITDA. Bear about 11x for a shrinking business, bull about 22x, the peer level. One multiple for the group: over 90% of revenue is sequencing or its services', 'StockAnalysis, see Comps'),
        c('exit_s5', 'Year-5 EV / sales (not used)', 'x', 'x', [2, 5, 7], 'Not used'), c('exit_eb10', 'Year-10 EV / EBITDA before stock comp', 'x', 'x', [8, 14, 16.5], 'About 16x after stock comp in the base, for growth near 5%'), c('exit_s10', 'Year-10 EV / sales (not used)', 'x', 'x', [2, 4, 6], 'Not used'),
        c('div_ps', 'Dividends per share', '$', 'n2', 0, 'None paid'), c('w_dcf', 'Weight: DCF', '%', 'p', .5, 'Equal weight. The company is profitable now, so both methods work; the exit check brings in what buyers pay for similar companies'), c('w_exit', 'Weight: year-5 exit value', '%', 'p', .5, 'As above'), c('w_cust', 'Weight: company-specific', '%', 'p', 0, 'Not used'),
        # opening levels for driver chains
        c('ch0', 'FY26 clinical high-throughput consumables outside China, 52 weeks', '$m', 'm', [1455, 1460, 1465], 'Inferred. High-throughput total of 2,255 = 1.25m per NovaSeq X x 1,060 average base / 58.75% revenue share on X. Clinical gets 64.7% from the volume and price split, which matches management\'s "about 65%"', 'Inference from '+CALL+' and '+CALL1),
        c('rh0', 'FY26 research high-throughput consumables outside China, 52 weeks', '$m', 'm', [793, 795, 797], 'Same method', 'Inference'), c('mt0', 'FY26 mid- and low-throughput consumables outside China, 52 weeks', '$m', 'm', [653, 655, 657], 'What is left of reported consumables', 'Inference'),
        c('r0', 'Revenue per gigabase on NovaSeq X, as fraction of older machines, FY26', 'x', 'n3', .2855, 'From reported shares: 83.3% of volume and 58.75% of revenue on X on average in 2026. See PriceVolume tab', CALL),
        c('cons9', 'Nine-month consumables, clean of refund credits', '$m', 'm', 2293, '726 + 775 + 792', REL), c('inst9', 'Nine-month instruments, clean', '$m', 'm', 349, '118 + 125 + 106', REL), c('svc9', 'Nine-month sequencing service, clean', '$m', 'm', 463, '151 + 154 + 158', REL), c('arr9', 'Nine-month arrays and SomaLogic, clean', '$m', 'm', 311, '96 + 105 + 110', REL),
        c('xw_c', 'Extra week in Q4 FY26: consumables', '$m', 'm', 14, 'Company says the 53rd week adds about half a point to the year, roughly 22. Not in FY27, so it is kept out of the growth base', CALL2), c('xw_s', 'Extra week in Q4 FY26: service', '$m', 'm', 8, 'As above', CALL2),
        c('oi0', 'FY26 other sequencing instruments outside China', '$m', 'm', [183, 186, 189], 'Full-year instruments of about 505 less NovaSeq X and China', 'Inference'), c('sv0', 'FY26 service contracts and lab services outside China', '$m', 'm', [438, 440, 442], 'Sequencing service less licensing and China', 'Inference'), c('ar0', 'FY26 arrays outside China, without SomaLogic', '$m', 'm', [312, 314, 316], 'Arrays less inferred SomaLogic and China', 'Inference'),
        c('cn_c', 'China mix: consumables', '%', 'p', .75, 'Not disclosed. Instruments were banned for most of 2025, so consumables weigh more than in the group'), c('cn_i', 'China mix: instruments', '%', 'p', .03, 'As above'), c('cn_s', 'China mix: service', '%', 'p', .14, 'As above'),
        c('xb25', 'NovaSeq X installed at end of FY25', '#', 'i', 890, 'Q4 2025 call', 'https://equibles.com/stocks/ilmn/calls/2025-q4')]
    ph = lambda k, lab, v: ('ph_'+k, f'Share of annual revenue: {lab}', '%', 'p', [1]+v*2, 'Average seasonal pattern of FY25 and FY26 without the extra week', 'Compare Hist_Q')
    qin = [ph('cons', 'Sequencing consumables', [.238, .251, .255, .256]), ph('inst', 'Sequencing instruments', [.232, .235, .223, .310]), ph('svc', 'Service', [.243, .247, .252, .258]), ph('arr', 'Arrays and SomaLogic', [.235, .247, .253, .265])]
    rows = [
        'High-throughput consumables outside China: gigabases x revenue per gigabase (volume index = $m at FY26 older-machine prices)',
        Row('p_x', 'Revenue per gigabase on NovaSeq X (older machine FY26 = 1)', 'x', 'n3', d='={p_x<}*(1+{dp_x})', d0='={s.r0}', agg=None), Row('p_l', 'Revenue per gigabase on older machines', 'x', 'n3', d='={p_l<}*(1+{dp_l})', d0='=1', agg=None),
        Row('rg_c', 'Clinical: average revenue per gigabase', 'x', 'n3', d='={v_c}*{p_x}+(1-{v_c})*{p_l}', agg=None), Row('rg_r', 'Research: average revenue per gigabase', 'x', 'n3', d='={v_r}*{p_x}+(1-{v_r})*{p_l}', agg=None),
        Row('vol_c', 'Clinical gigabases (index)', '#', 'm0', d='={vol_c<}*(1+{g_vc})', d0='={s.ch0}/{rg_c}', agg=None), Row('vol_r', 'Research gigabases (index)', '#', 'm0', d='={vol_r<}*(1+{g_vr})', d0='={s.rh0}/{rg_r}', agg=None),
        Row('g_vt', 'Growth in total gigabases', '%', 'p', d='=({vol_c}+{vol_r})/({vol_c<}+{vol_r<})-1', d0='=0', agg=None), Row('g_rg', 'Change in average revenue per gigabase', '%', 'p', d='=(({ch}+{rh})/({vol_c}+{vol_r}))/(({ch<}+{rh<})/({vol_c<}+{vol_r<}))-1', d0='=0', agg=None),
        Row('ch', 'Clinical high-throughput consumables', d='={vol_c}*{rg_c}', agg=None), Row('rh', 'Research high-throughput consumables', d='={vol_r}*{rg_r}', agg=None), Row('mt', 'Mid- and low-throughput consumables', d='={mt<}*(1+{g_mt})', d0='={s.mt0}', agg=None), Row('cn_cons', 'Greater China consumables', d='={cn}*{s.cn_c}', agg=None),
        Row('cons_fy', 'Sequencing consumables, full year, 52 weeks', d='={ch}+{rh}+{mt}+{cn_cons}', agg=None, bold=True), Row('g_cons', 'Growth, 52-week basis', '%', 'p', d='={cons_fy}/{cons_fy<}-1', d0='={cons_fy}/2939-1', agg=None),
        Row('rev_cons_d', 'Sequencing consumables revenue (first column: Q4 only)', d='={cons_fy}', d0='={cons_fy}+{s.xw_c}-{s.cons9}', ab='seg_cons', agg=None),
        'Instruments: NovaSeq X placed x price, plus others', Row('oth_i', 'Other instruments outside China', d='={oth_i<}*(1+{g_oi})', d0='={s.oi0}', agg=None), Row('inst_fy', 'Sequencing instruments, full year', d='={x_n}*{x_p}+{oth_i}+{cn}*{s.cn_i}', agg=None),
        Row('rev_inst_d', 'Sequencing instruments revenue (first column: Q4 only)', d='={inst_fy}', d0='={inst_fy}-{s.inst9}', ab='seg_inst', agg=None),
        'Check: installed base x pull-through', Row('xb', 'NovaSeq X installed, year end', '#', 'm0', d='={xb<}*(1-{x_ret})+{x_n}', d0='={s.xb25}+{x_n}', agg=None), Row('xr', 'Consumables run on NovaSeq X, outside China', d='=({vol_c}*{v_c}+{vol_r}*{v_r})*{p_x}', agg=None),
        Row('pt', 'Implied consumables per NovaSeq X per year (company: about 1.3)', '$m', 'n2', d='={xr}/(({xb<}+{xb})/2)', d0='={xr}/(({s.xb25}+{xb})/2)', agg=None),
        'Service, licensing and new products', Row('sv_c', 'Service contracts and lab services outside China', d='={sv_c<}*(1+{g_sv})', d0='={s.sv0}', agg=None), Row('svc_fy', 'Service, full year, 52 weeks', d='={sv_c}+{dl}+{newp}+{cn}*{s.cn_s}', agg=None),
        Row('rev_svc_d', 'Service revenue (first column: Q4 only)', d='={svc_fy}', d0='={svc_fy}+{s.xw_s}-{s.svc9}', ab='seg_svc', agg=None),
        'Arrays and SomaLogic', Row('ar_c', 'Arrays outside China', d='={ar_c<}*(1+{g_ar})', d0='={s.ar0}', agg=None), Row('arr_fy', 'Arrays and SomaLogic, full year', d='={ar_c}+{so}+{cn}*(1-{s.cn_c}-{s.cn_i}-{s.cn_s})', agg=None),
        Row('rev_arr_d', 'Arrays and SomaLogic revenue (first column: Q4 only)', d='={arr_fy}', d0='={arr_fy}-{s.arr9}', ab='seg_arr', agg=None)]
    costs = [('cons', 'Consumables', 'cogs', 'cons', 'c_cons_v', None), ('inst', 'Instruments', 'cogs', 'inst', 'c_inst_v', None), ('svc', 'Service', 'cogs', 'svc', 'c_svc_v', None), ('arr', 'Arrays and SomaLogic', 'cogs', 'arr', 'c_arr_v', None), ('ops', 'Fixed operations', 'cogs', None, None, 'fx_ops'),
             ('rd', 'R&D', 'rnd', None, None, 'rd'), ('sgv', 'SG&A, variable', 'sga', None, 'sg_v', None), ('sgf', 'SG&A, fixed', 'sga', None, None, 'sg_f'), ('one', 'One-off costs', 'other', None, None, 'oneoff')]
    e = lambda y, k='rev_avg': float(est[y][k]); FM = 'FMP financial-estimates, 2026-12-24'
    ng = lambda c_: f'({{ni@{c_}}}+({{amort@{c_}}}+{{c_one@{c_}}})*0.79)/{{sh@{c_}}}'; om = lambda c_: f'({{ebit@{c_}}}+{{amort@{c_}}}+{{c_one@{c_}}})/{{rev@{c_}}}'
    u = fv('cap_rsu')+fv('cap_psu'); k_ = round(fv('cap_unrec')/u, 2)
    ttm = sorted(H['Q'])[-4:]; gp = sum(H['Q'][x]['rev']-H['Q'][x]['cogs'] for x in ttm)-42; eb = sum(H['Q'][x]['ebit_rep']+H['Q'][x]['da'] for x in ttm)-33
    return dict(ticker='ILMN', name='Illumina', cur='USD', gaap='US GAAP', ppy=4, stub=1, last_actual='2026-09-30', price=round(price, 2), price_date=date, price_src='StockAnalysis daily history, shared/data/raw/px_ILMN.json',
        inputs_note='Fiscal quarters are labelled with calendar month-ends. For driver series marked "full year", the FY26 column is the whole year; the model subtracts the nine months already reported.',
        fy_label=lambda d: f'FY{d:%y}', segments=[('cons', 'Sequencing consumables'), ('inst', 'Sequencing instruments'), ('svc', 'Service, licensing, new products'), ('arr', 'Arrays and SomaLogic')], hist=H, sources=src,
        ppe_classes=[('core', 'Plant and equipment', 'declining')], debt=[(k, n) for k, n, *_ in notes],
        globals=[('open_ppe_core', 'Opening plant and equipment', '$m', q['ppe'], 'm', 'Balance sheet 27 Sep 2026', Q10), *[(f'open_debt_{k}', f'Opening debt: {n}', '$m', v, 'm', w, Q10) for k, n, v, w in notes],
            *[(f'pf_q{i+1}', f'Refund credits added back to revenue, {n}', '$m', v, 'm', 'Tariff refund credits cut Q3 26 revenue by 37; added back so ratios and EV / sales use clean revenue', REL) for i, (n, v) in enumerate([('Q4 25', 0), ('Q1 26', 0), ('Q2 26', 0), ('Q3 26', 37)])]],
        scalars=scal, series=ser, qinputs=qin, driver_rows=rows, costs=costs,
        shares=dict(basic=[('Common shares, 23 October 2026 (10-Q cover)', fv('cap_shares'), '2026-10-23', Q10)], options=[('Unvested stock units, 3.754m restricted + 1.992m performance (strike = unrecognised cost per unit, 442 / 5.746)', round(u, 3), k_, S+'000111080326000207/R12.htm')],
            notes=['Treasury method for stock units: the 442 of cost not yet expensed will run through future earnings, so counting every unit in full as well would charge owners twice. Counting them all would add 1.9m shares (1.2%).', 'Performance units can pay 0 to 250% of target on 2025 awards; the count here is the number the company reports as outstanding.', 'No options, warrants, convertible notes or preferred stock.']),
        case_story={'Bear': 'A price war. Roche, Element and Ultima win second-supplier slots at the largest cancer and prenatal labs in 2027-28 and Illumina cuts price to defend. China bans it again over the BGI and MGI listing. A class action is settled around the 2028 trial. Margins fall below 10% in 2028. A fifth of R&D and overhead goes, and margins settle in the mid to high teens.',
            'Base': 'High-throughput clinical sales grow 18% in 2027, slowing to about 10% by 2031. Research is flat. NovaSeq X price per gigabase keeps slipping. Total revenue grows about 4.5% in 2027 (5% without the extra week) and about 6% a year after that, below the company\'s target. Operating margin passes its 2019 level around 2031.',
            'Bull': 'Rivals stay niche. Cancer-recurrence testing and national genome programmes keep high-throughput clinical growth near 20% to 2030. New products become a second business. Revenue grows about 10% a year and operating margin reaches a third.'},
        val_note='DCF and year-5 exit weighted equally in every case. Stock compensation is a cost in both: it is deducted once in the DCF, and the exit multiple is set lower because it is applied to EBITDA before stock comp.', verdict='Avoid at this price', extra_tabs={'PriceVolume': pricevol, 'CleanQ3': cleanq3, 'NonGAAP': nongaap, 'MarketShare': share},
        reverse=dict(m0=.203, m0_why='Trailing GAAP operating margin without tariff refunds: 927 on 4,575', s2c=7.0, s2c_why='Revenue added per dollar of new plant and working capital: base case adds about 3,500 of sales on about 490 from Q3 26 to FY36', margins=[.21, .25, .28, .31, .34], verdict=[
            'With a 28% margin, equal to the best year of the last eight, sales must grow about 13% a year for ten years. Illumina grew about 18% a year from 2009 to 2019, but from 666. Sales were lower in 2025 (4,343) than in 2021 (4,526).',
            'It has been done from this size. Intuitive Surgical went from 4,478 in 2019 to 10,065 in 2025, 14.5% a year, at a margin near 29%. Illumina would have to do it while collecting about 10% less per gigabase each year, so volume has to grow 25% or more a year just to give 13%.',
            'Possible, but not the likely outcome. My base case grows about 6% a year and my bull case about 10%.']),
        peers=market.peers(['TMO', 'DHR', 'A', 'BRKR', 'RGEN', 'TXG', 'PACB', 'TWST', 'NTRA', 'GH']), comp_gp=round(gp, 0), comp_ebitda=round(eb, 0), comp_src='Trailing twelve months clean of tariff refunds (42 of gross profit, 33 of operating income). EBITDA is after stock comp, like the peers',
        guidance=[('Revenue, 14 weeks', 'Q4 FY26', 1220, 1240, None, '{rev@fq0}', 'm', 'Upper half. The company beat its midpoint in each of the last four quarters', CALL), ('Non-GAAP operating margin', 'Q4 FY26', .25, .25, None, om('fq0'), 'p', 'In line with "approximately 25%"', CALL), ('Non-GAAP EPS', 'Q4 FY26', 1.51, 1.56, None, ng('fq0'), 'px', 'In line', CALL),
            ('Revenue, clean of refund credits', 'FY26', 4640, 4660, e(2026), '{rev@fy0}+37', 'm', 'In line', REL), ('Non-GAAP EPS, clean', 'FY26', 5.40, 5.45, e(2026, 'eps_avg'), '3.9+'+ng('fq0'), 'px', 'Nine months reported 3.90 plus Q4', REL),
            ('Revenue', 'FY27', None, None, e(2027), '{rev@fy1}', 'm', 'Company target is high single digit (words only). I am a little under consensus: the 53rd week drops out, placements stop helping and clinical growth has slowed for three quarters', FM), ('Non-GAAP operating margin', 'FY27', .255, None, None, om('fy1'), 'p', 'Company said "no less than 25.5%" as a starting point (secondary report, not formal guidance)', UBS), ('Non-GAAP EPS', 'FY27', None, None, e(2027, 'eps_avg'), ng('fy1'), 'px', 'Lower sales but a higher margin. Consensus profit implies about 24.5% (my arithmetic); I take the 25.5% the company calls its starting point', FM),
            ('Revenue', 'FY28', None, None, e(2028), '{rev@fy2}', 'm', 'Consensus has growth speeding up to 7.7%. I have 6.2%, with NovaSeq X price per gigabase still falling 8%', FM), ('Non-GAAP EPS', 'FY28', None, None, e(2028, 'eps_avg'), ng('fy2'), 'px', 'As 2027. Seven analysts', FM), ('Revenue', 'FY30', None, None, e(2030), '{rev@fy4}', 'm', 'Gap opens in FY27-28 and holds', FM), ('Non-GAAP EPS', 'FY30', None, None, e(2030, 'eps_avg'), ng('fy4'), 'px', 'Only two analysts; weak evidence. I assume about 5% fewer shares from buybacks', FM)],
        unit_econ=[('Growth in total gigabases', 'p', '{g_vt}'), ('Change in revenue per gigabase', 'p', '{g_rg}'), ('NovaSeq X installed, year end', 'm0', '{xb}'), ('Consumables per NovaSeq X per year ($m)', 'n2', '{pt}'), ('Clinical high-throughput consumables', 'm0', '{ch}'), ('Research high-throughput consumables', 'm0', '{rh}'), ('Consumables variable cash margin', 'p', '1-{c_cons_v}'), ('Greater China revenue', 'm0', '{cn}')],
        hist_kpis=[('k_plc', 'NovaSeq X placements (company says "more than")', 'i'), ('k_vx', 'Share of high-throughput gigabases on NovaSeq X', 'p'), ('k_rx', 'Share of high-throughput consumables revenue on NovaSeq X', 'p'), ('k_cx', 'Share of clinical gigabases on NovaSeq X', 'p'), ('k_cn', 'Greater China revenue', 'm'), ('k_rpo', 'Backlog (remaining performance obligations)', 'm'), ('k_gm', 'Non-GAAP gross margin (Q3 26 clean of refunds)', 'p'), ('k_om', 'Non-GAAP operating margin (Q3 26 clean of refunds)', 'p'), ('k_eps', 'Non-GAAP EPS (Q3 26 clean of refunds)', 'px')],
        summary_notes=['Comparison point only: at about $35B this is far above the small and mid cap range.', 'Annual history before the June 2024 spin-off includes GRAIL (impairments of 827 in FY23 and 1,889 in FY24, and a 2024 gain when the EU fine was cancelled). Q3 26 as reported includes tariff refunds: see CleanQ3.'])
