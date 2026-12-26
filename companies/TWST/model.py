"""Twist Bioscience (TWST) model configuration. All money in US$ millions, fiscal years end 30 September.
Sources: data/research.md, data/processed/facts.csv, data/spot_check.md. Q4 FY26 is reported, so the stub is zero."""
import csv, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'shared/scripts'))
from modelkit import Row, CASES, L, F
from std import standard
import market
P = Path(__file__).parent/'data/processed'
FACT = {r['id']: r for r in csv.DictReader(open(P/'facts.csv'))}
fv = lambda k: float(FACT[k]['value'])
S10K = 'https://www.sec.gov/Archives/edgar/data/1581280/000158128026000061/twst-20260930.htm'
REL = 'https://www.sec.gov/Archives/edgar/data/1581280/000158128026000053/twst-2026930xex991.htm'
CALL = 'https://stockanalysis.com/stocks/twst/transcripts/722715-q4-2026/ (secondary transcript)'
EVER = 'https://stockanalysis.com/stocks/twst/transcripts/798448-9th-annual-evercore-isi-healthconx-conference/ (secondary transcript)'
GHC = 'https://stockanalysis.com/stocks/twst/transcripts/749845-2026-global-healthcare-conference/ (secondary transcript)'
IDAY = 'https://stockanalysis.com/stocks/twst/transcripts/653161-investor-day-2026/ (secondary transcript)'
GENS = 'https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0816/2026081600021.pdf'
JUDG = 'Judgment'
AI_PER_GENE = 200.0   # assumed blended revenue per AI design, from the $50 DNA / $100 / $200 protein / $300-500 data price ladder

def history():
    ends = {'Q': {'2024-09-30': None, '2024-12-31': 'Q1FY25', '2025-03-31': 'Q2FY25', '2025-06-30': 'Q3FY25', '2025-09-30': 'Q4FY25', '2025-12-31': 'Q1FY26', '2026-03-31': 'Q2FY26', '2026-06-30': 'Q3FY26', '2026-09-30': 'Q4FY26'},
            'A': {'2023-09-30': 'FY23', '2024-09-30': 'FY24', '2025-09-30': 'FY25', '2026-09-30': 'FY26'}}
    seg = {'A': {}, 'Q': {}}; kp = {'A': {}, 'Q': {}}
    get = lambda k, s=1: fv(k)/s if k in FACT else None
    for fr, d in ends.items():
        for e, q in d.items():
            if not q: continue
            u = 1 if q == 'FY23' else 1e3
            dsps, ngs, dx, th, ai = get(f'rev_dsps_{q}', 1e3), get(f'rev_ngs_{q}', u), get(f'rev_ind_diagnostics_{q}', 1e3), get(f'rev_ind_therapeutics_{q}', 1e3), get(f'ai_rev_{q}')
            if q == 'FY23': dsps = fv('rev_synbio_old_FY23')+fv('rev_biopharma_old_FY23')
            o = {}
            if dx is not None: o['seg_dx'] = dx; o['seg_nr'] = ngs-dx
            # AI is disclosed for FY25 and FY26 only, so the DNA lines can only be split from AI in those two years
            if ai is not None: o['seg_ai'] = ai; o['seg_tx'] = th-ai; o['seg_ot'] = dsps-th
            seg[fr][e] = o
            k = {'k_dsps': dsps, 'k_ngs': ngs, 'k_th': th, 'k_ai': ai, 'k_genes': get(f'genes_k_{q}'), 'k_cust': get(f'customers_{q}'), 'k_adopt': get(f'ngs_adopted_{q}'), 'k_top10': get(f'ngs_top10_pct_{q}', 100), 'k_ebitda': get(f'adj_ebitda_{q}', 1e3)}
            if dsps and k['k_genes']: k['k_rpg'] = dsps/k['k_genes']*1e3
            kp[fr][e] = {a: b for a, b in k.items() if b is not None}
    H, src = standard('TWST', seg=seg, kpis=kp)
    H['A'] = {e: v for e, v in H['A'].items() if e >= '2023'}; H['Q'] = {e: v for e, v in H['Q'].items() if e >= '2024-09-30'}
    src = [s for s in src if (s[1] == 'A' and s[2] >= '2023') or (s[1] == 'Q' and s[2] >= '2024-09-30')]
    # Share issues sit under tags the shared loader does not look for: move them out of 'debt and other financing'. Total financing is unchanged.
    iss = {('A', '2026-09-30'): 424.830+17.565, ('A', '2025-09-30'): 9.343, ('Q', '2026-09-30'): 424.830}
    for (fr, e), v in iss.items(): H[fr][e]['equity_iss'] = v; H[fr][e]['cff_oth'] -= v
    # Customer advances carry a different tag in most quarters: move them out of 'other current liabilities'. Total liabilities are unchanged.
    for (fr, e), v in {('A', '2024-09-30'): 2.131, ('Q', '2024-09-30'): 2.131, ('Q', '2024-12-31'): 1.381, ('Q', '2025-03-31'): 1.988, ('Q', '2025-06-30'): 6.234, ('Q', '2025-12-31'): 9.017, ('Q', '2026-03-31'): 7.095}.items():
        H[fr][e]['ocl'] -= v-H[fr][e]['cl']; H[fr][e]['cl'] = v
    H['Q']['2026-09-30']['shares_wtd'] = 65.253
    H['Q']['2025-09-30']['shares_wtd'] = round(4*59.808-59.162-59.649-59.995, 3)
    src += [('Share issues, public offering and at-the-market', 'A', '2026-09-30', 424830000, 'ProceedsFromIssuanceInitialPublicOffering', '10-K', S10K, '2026-11'), ('Option exercise proceeds', 'A', '2026-09-30', 17565000, 'ProceedsFromIssuanceOfSharesUnderIncentiveAndShareBasedCompensationPlansIncludingStockOptions', '10-K', S10K, '2026-11'),
            ('Weighted shares, Q4 FY26', 'Q', '2026-09-30', 65253000, 'Release table', '8-K', REL, '2026-11-12'), ('Weighted shares, Q4 FY25 (4 x full year less nine months: my arithmetic)', 'Q', '2025-09-30', 60426000, 'Derived', '10-K', S10K, '2026-11'),
            ('Diagnostics placed wholly in NGS, and AI placed wholly in therapeutics and DNA synthesis: my assumption, see memo', 'both', '', '', 'Inference', '', '', ''), ('Customer advances in quarters without a current/non-current split', 'Q', 'various', '', 'ContractWithCustomerLiability', '10-Q', 'facts_TWST.json', '')]
    for k, r in FACT.items():
        if k.startswith(('rev_', 'genes', 'customers', 'ngs_', 'ai_', 'g_', 'c_', 'offer', 'atm', 'nol', 'genscript', 'adj_ebitda', 'exsbcda', 'sbc_', 'insider', 'ceo_', 'options', 'rsus', 'psus', 'shares', 'royalty', 'atlas', 'sam')):
            src.append((r['description'], '', r['period_or_asof'], r['value']+' '+r['unit'], r['id'], r['type'], r['source_url'], '2026-12-24'))
    return H, src

# ------------------------------------------------------------------ extra tabs
def share_tab(m, ws):
    m.title('MarketShare', 'How big a share of the market does each case need?', 'FY30 revenue in the model against the company\'s own 2030 market estimate and against outside estimates. Definitions differ between sources, so read these as rough.')
    m.head(ws, 4, ['Market in 2030', 'Size ($m)', 'Twist FY26 revenue in it', 'Bear FY30', 'Base FY30', 'Bull FY30', 'Bear share', 'Base share', 'Bull share', 'Source and comment'])
    dsps = lambda n: '+'.join(m.ref(n, f'rev_{k}', 'fy', 4) for k in ('ai', 'tx', 'ot')); ngs = lambda n: '+'.join(m.ref(n, f'rev_{k}', 'fy', 4) for k in ('dx', 'nr')); ai = lambda n: m.ref(n, 'rev_ai', 'fy', 4); allr = lambda n: m.ref(n, 'rev', 'fy', 4)
    core = lambda n: '+'.join(m.ref(n, f'rev_{k}', 'fy', 4) for k in ('tx', 'ot'))
    rows = [('Company estimate: all products', 13000, 459.433, allr, 'FY26 10-K: more than 13 billion by 2030. Based on third-party reports and internal estimates; the company says it may prove inaccurate', S10K),
            ('Company estimate: DNA synthesis and protein', 7000, 221.892, dsps, 'Antibody discovery 2.5bn, DNA synthesis 2.0bn, protein expression 1.6bn, nucleic acid drugs 1.0bn', S10K),
            ('Company estimate: AI-enabled discovery part', 1000, 59.1, ai, 'Counted inside the 7bn. The company adds that later models put the AI market much higher', S10K),
            ('Company estimate: DNA synthesis only (management expects it to stay flat)', 2000, 162.792, core, 'Investor Day: the DNA market stays at 2 billion in 2030. Non-AI DNA revenue includes some protein work, so this overstates the share', IDAY),
            ('Company estimate: sequencing preparation', 6000, 237.541, ngs, 'Oncology diagnostics 3.6bn, academic 0.8bn, array conversion 0.5bn, rare disease 0.4bn, drug research 0.4bn', S10K),
            ('Outside estimate: gene synthesis (Mordor)', 5290, 221.892, dsps, '2.45bn in 2025. Seen in a search summary, page not opened. Twist\'s line also holds antibody and data work this estimate may leave out', 'https://www.mordorintelligence.com/industry-reports/gene-synthesis-market'),
            ('Outside estimate: sequencing library preparation (Research and Markets)', 4100, 237.541, ngs, '1.9bn in 2024, 13.4% growth. Seen in a search summary, page not opened', 'https://www.researchandmarkets.com/reports/6068576/next-generation-sequencing-library-preparation')]
    r = 4
    for lab, sz, now, f, why, src in rows:
        r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 2, sz, 'm0', '0000FF'); m.put(ws, r, 3, now, 'm', '0000FF')
        for j, n in enumerate(CASES): m.put(ws, r, 4+j, '='+f(n), 'm0'); m.put(ws, r, 7+j, f'={L(4+j)}{r}/$B{r}', 'p')
        m.put(ws, r, 10, why+'. '+src)
    r += 2; m.sec(ws, r, 'Against 2025-26 market sizes', 10)
    for lab, sz, now, why in [('Twist DNA and protein revenue FY26 / gene synthesis 2025 (Mordor)', 2450, 221.892, 'About one tenth today'), ('Twist sequencing revenue FY26 / library preparation 2025 (Grand View)', 2000, 237.541, 'About one eighth today. https://www.grandviewresearch.com/press-release/global-next-generation-sequencing-library-preparation-market (search summary)')]:
        r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 2, sz, 'm0', '0000FF'); m.put(ws, r, 3, now, 'm', '0000FF'); m.put(ws, r, 7, f'=C{r}/B{r}', 'p'); m.put(ws, r, 10, why)
    r += 2; m.sec(ws, r, 'Does the volume tie? Genes shipped, thousands', 10); r += 1; m.head(ws, r, ['Base case', '', 'FY26', *m.fyl[1:7]])
    for lab, f, fm in [('AI designs (assumed)', lambda y: m.ref('Base', 'ai_g', 'fy', y), 'm0'), ('Other genes shipped', lambda y: m.ref('Base', 'gn', 'fy', y), 'm0'), ('Total', lambda y: m.ref('Base', 'ai_g', 'fy', y)+'+'+m.ref('Base', 'gn', 'fy', y), 'm0'), ('DNA and protein revenue per gene, all ($)', lambda y: f"({m.ref('Base','rev_ai','fy',y)}+{m.ref('Base','rev_tx','fy',y)}+{m.ref('Base','rev_ot','fy',y)})/({m.ref('Base','ai_g','fy',y)}+{m.ref('Base','gn','fy',y)})*1000", 'm0')]:
        r += 1; m.put(ws, r, 1, lab)
        for y in range(7): m.put(ws, r, 3+y, '='+f(y), fm)
    m.put(ws, r+1, 1, 'Reported total genes: 938 in FY25, 1,341 in FY26. Twist says capacity rises about 60% (10 to 16 DNA writers, 32m to over 50m pieces a day).', italic=True)
    ws.column_dimensions['A'].width = 66
    for c in 'BCDEFGHI': ws.column_dimensions[c].width = 13
    ws.column_dimensions['J'].width = 110

def ai_tab(m, ws):
    m.title('AI_Stress', 'How much rests on AI customers?', 'AI revenue comes from calls only. Account counts and the split between large and other accounts are my estimates. No customer reached 10% of company revenue in FY26 (10-K), so the largest AI account was under 45.9.')
    r = 3; 
    for n in CASES:
        r += 1; m.sec(ws, r, n+' case', 13); r += 1; m.head(ws, r, ['']+['FY26 A']+m.fyl[1:]); R = lambda k, y: m.ref(n, k, 'fy', y)
        for lab, f, fm, y0 in [('AI revenue', lambda y: R('rev_ai', y), 'm0', 0), ('AI share of revenue', lambda y: f"{R('rev_ai',y)}/{R('rev',y)}", 'p', 0), ('AI share of the year\'s revenue growth', lambda y: f"IFERROR(({R('rev_ai',y)}-{R('rev_ai',y-1)})/({R('rev',y)}-{R('rev',y-1)}),0)", 'p', 1), ('Share of AI revenue from the few largest accounts (my split)', lambda y: f"{R('ai_ln',y)}*{R('ai_lp',y)}/{R('rev_ai',y)}", 'p', 0),
                ('Profit AI adds before fixed costs', lambda y: f"{R('rev_ai',y)}*(1-{R('v_ai',y)}-{R('sg_v',y)})", 'm0', 1), ('EBITDA before stock comp', lambda y: R('ebitda_adj', y), 'm0', 0), ('Same, if AI revenue vanished and fixed costs stayed', lambda y: f"{R('ebitda_adj',y)}-{R('rev_ai',y)}*(1-{R('v_ai',y)}-{R('sg_v',y)})", 'm0', 1), ('Same, if only the largest account left', lambda y: f"{R('ebitda_adj',y)}-{R('ai_lp',y)}*(1-{R('v_ai',y)}-{R('sg_v',y)})", 'm0', 1)]:
            r += 1; m.put(ws, r, 1, lab)
            for y in range(y0, 11): m.put(ws, r, 2+y, '='+f(y), fm)
        r += 1
    ws.column_dimensions['A'].width = 62; ws.freeze_panes = 'B4'

def gs_tab(m, ws):
    m.title('GenScript', 'Twist against its closest listed rival', 'GenScript Life Science Group, six months to 30 June 2026, from its results announcement. Twist FY26 from the 10-K. Both are before stock compensation and after depreciation.')
    m.head(ws, 4, ['US$ millions', 'GenScript Life Science, H1 2026', 'GenScript, H1 2025', 'Twist FY26', 'GenScript % of revenue', 'Twist % of revenue', 'Gap (points)', 'Note'])
    D = 18.647, 1.063, 6.772
    rows = [('Revenue', 318.979, 247.639, 459.433, 'GenScript grew 28.8%. Twist grew about 21% in the same six months and 22% in FY26'), ('Gross profit', 184.514, 126.316, 459.433-194.168-D[0], 'GenScript\'s margin rose from 51.0% and was helped by tariff rebates of undisclosed size'),
            ('Selling, general and administrative', 37.823+26.046, 34.529+22.999, 238.117+D[2], 'This is the real gap: Twist spends more than half its revenue here'), ('Research and development', 26.023, 22.262, 63.060+D[1], '')]
    r = 4
    for lab, a, b, t, why in rows:
        r += 1; m.put(ws, r, 1, lab)
        for j, v in enumerate((a, b, t)): m.put(ws, r, 2+j, v, 'm', '0000FF')
        m.put(ws, r, 5, f'=B{r}/B$5', 'p'); m.put(ws, r, 6, f'=D{r}/D$5', 'p'); m.put(ws, r, 7, f'=F{r}-E{r}', 'p'); m.put(ws, r, 8, why)
    r += 1; m.put(ws, r, 1, 'Operating profit before stock compensation', bold=True)
    for C in 'BCD': m.put(ws, r, 'ABCD'.index(C)+1, f'={C}6-{C}7-{C}8', 'm', bold=True)
    m.put(ws, r, 5, f'=B{r}/B$5', 'p', bold=True); m.put(ws, r, 6, f'=D{r}/D$5', 'p', bold=True); m.put(ws, r, 7, f'=F{r}-E{r}', 'p', bold=True); m.put(ws, r, 8, 'GenScript reports 94.0 after 0.6 of credit losses')
    r += 2; m.put(ws, r, 1, 'After stock compensation: GenScript segment profit before tax was 88.0, or 27.6% of revenue. This is the best evidence of what the business can earn at about 640 of yearly revenue, with much of the work done in China.')
    r += 1; m.put(ws, r, 1, 'Twist FY31 base-case operating margin (after stock comp)'); m.put(ws, r, 6, f"={m.ref('Base','ebit','fy',5)}/{m.ref('Base','rev','fy',5)}", 'p')
    r += 1; m.put(ws, r, 1, 'Twist FY36 base-case operating margin (after stock comp)'); m.put(ws, r, 6, f"={m.ref('Base','ebit','fy',10)}/{m.ref('Base','rev','fy',10)}", 'p')
    m.put(ws, r+1, 1, 'Source: '+GENS+' ; '+S10K, italic=True)
    ws.column_dimensions['A'].width = 56
    for c in 'BCDEFG': ws.column_dimensions[c].width = 17
    ws.column_dimensions['H'].width = 90

def sotp_tab(m, ws):
    m.title('SumOfParts', 'What would the pieces fetch at peer multiples?', 'Base-case FY27 revenue times sales multiples, plus net cash. Cross-check only: weight in value is zero.')
    m.head(ws, 4, ['Business', 'Base-case revenue FY27', 'EV / sales low', 'EV / sales middle', 'EV / sales high', 'Value low', 'Value middle', 'Value high', 'Why this multiple'])
    rows = [('AI drug discovery', ('ai',), 5, 12, 17.5, 'GenScript, the listed AI-exposed rival, trades at 12.6x trailing sales; Natera at 15.4x'), ('Sequencing (diagnostics and research)', ('dx', 'nr'), 3, 5, 7.5, 'Bruker 3.0x, Agilent 7.1x, Danaher 7.4x, Illumina 7.9x trailing, all profitable'), ('DNA synthesis outside AI', ('tx', 'ot'), 2, 3, 5, 'Falling price per gene and new rivals; no pure listed peer')]
    r = 4
    for lab, ks, a, b, c, why in rows:
        r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 2, '='+'+'.join(m.ref('Base', 'rev_'+k, 'fy', 1) for k in ks), 'm0')
        for j, v in enumerate((a, b, c)): m.put(ws, r, 3+j, v, 'x', '0000FF'); m.put(ws, r, 6+j, f'={L(3+j)}{r}*$B{r}', 'm0')
        m.put(ws, r, 9, why)
    r += 1; m.put(ws, r, 1, 'Net cash and private stakes')
    for j in range(3): m.put(ws, r, 6+j, f"={m.val('Base','cash0')}+{m.val('Base','debt0')}+{m.val('Base','oth')}", 'm0')
    r += 1; m.put(ws, r, 1, 'Total', bold=True)
    for j in range(3): m.put(ws, r, 6+j, f'=SUM({L(6+j)}5:{L(6+j)}{r-1})', 'm0', bold=True)
    r += 1; m.put(ws, r, 1, 'Per share', bold=True)
    for j in range(3): m.put(ws, r, 6+j, f"={L(6+j)}{r-1}/{m.named['sh_fd']}", 'px', bold=True)
    r += 1; m.put(ws, r, 1, 'Against price')
    for j in range(3): m.put(ws, r, 6+j, f"={L(6+j)}{r-1}/{m.G['price']}-1", 'p')
    m.put(ws, r+2, 1, 'The buying ranges on the BuyZone tab sit in or below the low and middle columns. These multiples are from a market that already pays up for AI exposure.', italic=True)
    ws.column_dimensions['A'].width = 48
    for c in 'BCDEFGH': ws.column_dimensions[c].width = 15
    ws.column_dimensions['I'].width = 90

def base_tab(m, ws):
    m.title('BaseRates', 'How often has a company this size grown this fast for ten years?', 'US filers with revenue of 300 to 700 in the start year, from SEC XBRL frames (calendar years), read 24 December 2026. Static figures.')
    m.head(ws, 4, ['Start and end year', 'Companies at start', 'Still reporting revenue', 'Grew 18% a year or more', '20% or more', '25% or more', '27% or more'])
    D = [('2008 to 2018', 145, 85, 7, 5, 2, 0), ('2010 to 2020', 622, 299, 17, 13, 5, 5), ('2012 to 2022', 666, 298, 30, 26, 9, 8), ('2015 to 2025', 618, 275, 16, 12, 5, 4)]
    for i, d in enumerate(D):
        for j, v in enumerate(d): m.put(ws, 5+i, 1+j, v, None if j == 0 else 'i', None if j == 0 else '0000FF')
    m.put(ws, 9, 1, 'All', bold=True)
    for j in range(1, 7): m.put(ws, 9, 1+j, f'=SUM({L(1+j)}5:{L(1+j)}8)', 'i', bold=True)
    m.put(ws, 10, 1, 'Share of all companies at start')
    for j in range(2, 7): m.put(ws, 10, 1+j, f'={L(1+j)}9/$B9', 'p1')
    for i, x in enumerate(['Method: the largest value reported under six common revenue tags, per filer. Companies that were bought, failed or changed filer number count as not having done it, so the true share is a little higher.', 'Growth includes acquisitions. Nexstar, SS&C, Gray and Welltower grew mostly by buying. The same company can appear in more than one start year.',
        'Fast growers near this range: MercadoLibre 46%, Roku 31%, DexCom 28% (402.0 to 4,662.0), Pure Storage 24%, Veeva 23% (2015 to 2025); Regeneron 34%, Fortinet 23% (2010 to 2020); Illumina 19% (2008 to 2018).', 'A company already growing 20% to 28%, as Twist is, has better odds than the average filer. This table cannot say how much better.', 'Source: https://data.sec.gov/api/xbrl/frames/ (Revenues, SalesRevenueNet, SalesRevenueGoodsNet, SalesRevenueServicesNet, RevenueFromContractWithCustomer including and excluding tax).']): m.put(ws, 12+i, 1, x)
    ws.column_dimensions['A'].width = 34
    for c in 'BCDEFG': ws.column_dimensions[c].width = 17

def peer_tab(m, ws):
    m.title('PeerMultiples', 'What if buyers pay today\'s peer sales multiples in FY31?', 'Same forecasts, same DCF. Only the year-5 exit changes: 3.0x sales in bear (Bruker today), 8.5x in base (peer median), 12.6x in bull (GenScript today). Weight in value is zero.')
    m.head(ws, 4, ['Item', 'Bear', 'Base', 'Bull', 'Weighted']); C = ('Bear', 'Base', 'Bull'); k = lambda z, x: f"{z}!$D${m.sr[x]}"
    rows = [('EV / sales in FY31', 'x', lambda z, c: {'Bear': 3.0, 'Base': 8.5, 'Bull': 12.6}[z]), ('Year-5 share price', 'px', lambda z, c: f"=({c}5*{m.ref(z,'rev','fy',5)}+{m.ref(z,'cash','fy',5)}-{m.ref(z,'debt','fy',5)}+{k(z,'other_claims')})/{m.ref(z,'sh','fy',5)}"),
            ('Discounted to today', 'px', lambda z, c: f"={c}6/(1+{k(z,'wacc')})^{m.val(z,'y5')}"), ('DCF value (unchanged)', 'px', lambda z, c: '='+m.val(z, 'dcf')), ('Value per share, half each', 'px', lambda z, c: f'=AVERAGE({c}7:{c}8)'), ('Yearly return, 5 years', 'p', lambda z, c: f"=({c}6/{m.G['price']})^(1/{m.val(z,'y5')})-1"),
            ('Exit multiple I use, as EV / sales', 'x', lambda z, c: f"={m.val(z,'e5')}/{m.ref(z,'rev','fy',5)}")]
    for i, (lab, f, fn) in enumerate(rows):
        r = 5+i; m.put(ws, r, 1, lab, bold=i == 4)
        for j, z in enumerate(C): v = fn(z, L(2+j)); m.put(ws, r, 2+j, v, f, '0000FF' if i == 0 else None, bold=i == 4)
    P = '+'.join(f"{L(2+j)}%d*{k(z,'prob')}" for j, z in enumerate(C))
    for r in (6, 7, 8, 9): m.put(ws, r, 5, '='+P.replace('%d', str(r)), 'px', bold=r == 9)
    m.put(ws, 10, 5, f"=(E6/{m.G['price']})^(1/{m.val('Base','y5')})-1", 'p')
    ws.column_dimensions['A'].width = 44
    for c in 'BCDE': ws.column_dimensions[c].width = 15

STRESS = [
    ('As modeled', 8.60, 41.73, 92.35, 43.57),
    ('Discount rate 9.5%', 9.18, 46.05, 103.50, 48.32),
    ('Discount rate 12%', 7.92, 36.77, 80.07, 38.22),
    ('AI revenue 15% lower every year (FY27 at the $100M guide in base)', 8.10, 37.61, 82.62, 39.24),
    ('All revenue 5% higher every year (FY27 beats guidance by about 9% in base)', 9.71, 45.50, 99.69, 47.39),
    ('Stock comp three points of revenue higher every year', 7.41, 38.72, 87.69, 40.69),
    ('Fixed selling and overhead cost grows 8% a year in base after FY27', 8.60, 38.93, 92.42, 42.04),
    ('Operating margin of zero when the FY31 multiple is set (base 4.46x, bull 5.38x)', 8.60, 39.68, 82.40, 40.45),
    ('FY31 multiples without the industry ratio (2.23x, 4.18x, 5.86x)', 7.81, 38.59, 85.37, 40.25),
    ('My own peer multiples from before 26 December 2026 (2.0x, 5.31x, 8.45x)', 7.39, 42.97, 101.38, 45.76),
    ('Four kind changes together: revenue +5%, 9.5% rate, bear at 3.0x, odds 20/50/30', 10.96, 50.11, 111.51, 60.70),]
def stress_tab(m, ws):
    m.title('StressTests', 'One change at a time: value per share', 'Full re-runs of this model on 26 December 2026. Where sales or costs change, the FY31 multiples follow the shared formula again. Static results: re-run after any change to inputs.')
    m.head(ws, 4, ['Change', 'Bear', 'Base', 'Bull', 'Weighted'])
    for i, (lab, *v) in enumerate(STRESS):
        m.put(ws, 5+i, 1, lab)
        for j, x in enumerate(v): m.put(ws, 5+i, 2+j, x, 'px', '0000FF')
    ws.column_dimensions['A'].width = 70
    for c in 'BCDE': ws.column_dimensions[c].width = 13

EXIT_ROWS = [('Bear, FY31', 'Bear', 5, .8, 'exit_s5', 2.0, 'Twist loses money today, on sales over $100M: 0.8 times the middle'), ('Base, FY31', 'Base', 5, 1, 'exit_s5', 5.31, 'Before: 25 times EBITDA before stock pay'), ('Bull, FY31', 'Bull', 5, 1, 'exit_s5', 8.45, 'Before: 30 times EBITDA before stock pay'),
    ('Bear, FY36', 'Bear', 10, .8, 'exit_s10', 1.8, 'Moves only the ten-year return'), ('Base, FY36', 'Base', 10, 1, 'exit_s10', 5.37, 'Before: 18 times EBITDA'), ('Bull, FY36', 'Bull', 10, 1, 'exit_s10', 7.52, 'Before: 21 times EBITDA')]
NOTES = ['Industry ratio: eight makers of laboratory tools and DNA sell at 1.70 times their own formula value today, from 0.98 (Bruker) to 3.64 (10x Genomics). It counts to the power one third, because only part of such a gap lasts five years. All multiples rise 19%.', 'Growth in the year after FY36 is the first step of the fade to long-run growth.']
def exitmult(m, ws):
    """Year-five and year-ten sale multiples by the shared formula (shared/scripts/fair_multiple.py), worked out live from each case's own growth and margins."""
    m.title('ExitMultiple', 'How the sale multiples are set', 'Shared rule of 26 December 2026: what past companies sold for with the same growth and margins (screen/frontier/multiples.md, section 8). It explains about a third of the spread, so one multiple can be far off.')
    m.head(ws, 4, ['Case and year', 'Growth that year', 'Growth the year after', 'Gross margin', 'Operating margin after stock pay', 'Formula, middle', 'Times the industry ratio, to the power one third', 'Part of it used', 'Result', 'Used in the model', 'Before 26 December 2026', 'Note']); r = 4; bad = []; pe = list(csv.reader(open(P/'industry_peers.csv')))[1:]; Q = 4+len(EXIT_ROWS)+2+len(NOTES)+3+len(pe)
    for lab, n, y, fac, key, old, why in EXIT_ROWS:
        r += 1; R = lambda k, z: m.ref(n, k, 'fy', z); tg = f"{n}!$D${m.sr['tg']}"; g = f"{R('rev', y)}/{R('rev', y-1)}-1"
        g2 = f"={R('rev', y+1)}/{R('rev', y)}-1" if y < 10 else f'=EXP(LN(1+{tg})+(LN(1+MIN(0.2,MAX({tg},B{r})))-LN(1+{tg}))*10/11)-1'
        for j, v, f in ((1, lab, None), (2, '='+g, 'p1'), (3, g2, 'p1'), (4, f"={R('gp', y)}/{R('rev', y)}", 'p1'), (5, f"={R('ebit', y)}/{R('rev', y)}", 'p1'), (6, f'=MIN(12,1.55*EXP(2.4*(MIN(0.6,MAX(-0.2,B{r}))+2*MIN(0.6,MAX(-0.2,C{r})))/3+1.5*(MIN(0.7,MAX(0.2,D{r}))-0.2)+1.75*MIN(0.3,MAX(0,E{r}))))', 'n2'), (7, f'=MIN(12,F{r}*MIN(2,MAX(0.5,$H${Q}))^(1/3))', 'n2'), (8, fac, 'n2'), (9, f'=G{r}*H{r}', 'n2'), (10, f"={n}!$D${m.sr[key]}", 'n2'), (11, old, 'n2'), (12, why, None)): m.put(ws, r, j, v, f)
        bad.append(f'ABS(I{r}-J{r})')
    r += 2; m.put(ws, r, 1, 'Largest gap between the rule and the model input'); m.put(ws, r, 9, f"=MAX({','.join(bad)})", 'n2'); m.checks.append(('Sale multiples follow the shared formula (within 0.05)', f'=ExitMultiple!I{r}<0.05'))
    for x in NOTES: r += 1; m.put(ws, r, 1, x)
    r += 2; m.head(ws, r, ['Listed peers, December 2026', 'Growth this year', 'Growth next year', 'Gross margin', 'Operating margin after stock pay', 'Formula, middle', 'EV / sales today', 'Ratio of the two', '', '', '', 'Source']); a = r+1
    for x in pe:
        r += 1; v = [float(z) for z in x[1:6]]
        for j, z, f in ((1, x[0], None), (2, v[1], 'p1'), (3, v[2], 'p1'), (4, v[3], 'p1'), (5, v[4], 'p1'), (6, f'=MIN(12,1.55*EXP(2.4*(MIN(0.6,MAX(-0.2,B{r}))+2*MIN(0.6,MAX(-0.2,C{r})))/3+1.5*(MIN(0.7,MAX(0.2,D{r}))-0.2)+1.75*MIN(0.3,MAX(0,E{r}))))', 'n2'), (7, v[0], 'n2'), (8, f'=MIN(40,MAX(0.2,G{r}))/F{r}', 'n2'), (12, x[6]+', '+x[7], None)): m.put(ws, r, j, z, f, '0000FF' if j in (2, 3, 4, 5, 7) else None)
    r += 1; assert r == Q; m.put(ws, r, 1, 'Industry ratio: the middle one', bold=True); m.put(ws, r, 8, f'=MEDIAN(H{a}:H{r-1})', 'n2', bold=True)
    ws.column_dimensions['A'].width = 52; ws.column_dimensions['L'].width = 90
    for c in 'BCDEFGHIJK': ws.column_dimensions[c].width = 15

def config():
    H, src = history(); q = H['Q']['2026-09-30']; date, price = market.close('TWST')
    est = {int(r['year']): r for r in csv.DictReader(l for l in open(P.parent/'raw/fmp_estimates.csv') if not l.startswith('#'))}
    B = lambda be, ba, bu: {'Bear': be, 'Base': ba, 'Bull': bu}
    ser = []
    def s(k, lab, u, f, v, why, source=JUDG, *seed): ser.append((k, lab, u, f, v, why, source, *seed))
    # ---- AI drug discovery
    s('ai_ln', 'Large AI accounts (model building plus repeat discovery)', '#', 'i', B([5, 2, 2, 2, 3, 3, 3, 4, 4, 4], [6, 7, 8, 9, 10, 11, 12, 13, 14, 15], [7, 9, 11, 13, 15, 17, 19, 21, 23, 25]),
      ['Three of five large accounts drop out in FY28: model building ends, and repeat work moves in-house or to rival robot labs. Repeat orders are not contracted', 'My estimate: count is not disclosed. The CFO says concentration was very high a year and a half ago ("only a handful of customers, very lumpy") but that most revenue from some larger accounts now comes from repeat discovery work, with smoother orders. Adds one a year', 'Every large drug maker and model lab becomes a repeat buyer'], EVER, 5)
    s('ai_lp', 'Revenue per large AI account', '$m', 'n2', B([8.0, 5.0, 5.0, 5.2, 5.4, 5.6, 5.8, 6.0, 6.2, 6.4], [9.0, 11.3, 13.0, 14.2, 15.2, 16.0, 16.8, 17.5, 18.0, 18.5], [10.5, 14.0, 16.5, 19.0, 21.0, 22.5, 24.0, 25.0, 26.0, 27.0]),
      ['Buyers split orders with GenScript and robot labs', 'FY26 seed puts 32 of the 59.1 in five accounts. No customer reached 10% of revenue, so none topped 45.9. Model building runs in the millions, repeat discovery at 0.25 to 1.0 per target', 'Single accounts reach the size of today\'s largest diagnostics accounts and beyond'], CALL+' ; '+S10K, 6.4)
    s('ai_sn', 'Other AI accounts', '#', 'i', B([60, 52, 56, 62, 68, 75, 82, 88, 94, 100], [64, 86, 107, 128, 147, 165, 181, 196, 210, 222], [75, 110, 148, 188, 225, 258, 288, 315, 340, 362]),
      ['Venture funding for AI drug start-ups dries up; survivors keep ordering', '"Dozens of accounts" today, growing nearly every quarter. My count', 'Drug discovery moves to test-every-design as standard practice'], CALL, 45)
    s('ai_sp', 'Revenue per other AI account', '$m', 'n2', B([1.00, .92, .94, .96, .98, 1.00, 1.02, 1.04, 1.06, 1.08], [1.00, 1.17, 1.32, 1.44, 1.55, 1.65, 1.73, 1.81, 1.88, 1.95], [.90, 1.13, 1.32, 1.50, 1.65, 1.78, 1.90, 2.00, 2.10, 2.20]),
      ['Better models need fewer tests per target', 'Repeat discovery work is priced at 0.25 to 1.0 per target. Growth means one to two targets a year per account', 'Two or more targets a year, sold as data rather than DNA'], EVER, .602)
    # ---- diagnostics
    s('dx_tn', 'Ten largest sequencing accounts', '#', 'i', B([10, 9, 9, 9, 9, 9, 9, 9, 9, 9], [10]*10, [10]*10), ['One of the ten takes panel making in-house or moves to a rival in FY28', 'The top ten were 36% to 48% of sequencing revenue in each of the last eight quarters. I treat them all as diagnostics companies', 'As base'], 'Quarterly calls, see data/research.md section B', 10)
    s('dx_tp', 'Revenue per top-ten account', '$m', 'n2', B([11.1, 10.7, 11.2, 11.8, 12.4, 13.0, 13.6, 14.2, 14.8, 15.4], [11.3, 13.1, 15.0, 16.9, 18.8, 20.6, 22.4, 24.1, 25.7, 27.2], [11.9, 14.6, 17.7, 21.1, 24.6, 28.0, 31.4, 34.7, 37.8, 40.7]),
      ['Price concessions at renewal, slower test volumes', 'FY26: quarterly top-ten share times sequencing revenue gives 97.3, or 9.7 each, up 13% on FY25. Fourth quarter diagnostics grew 23% and management expects high growth in cancer-recurrence tests in 2027', 'Cancer-recurrence and early-detection tests win wide insurance cover'], 'Computed from ngs_top10_pct and rev_ngs in facts.csv; '+EVER, 9.73)
    s('dx_on', 'Other adopted sequencing accounts (yearly average)', '#', 'i', B([186, 191, 199, 207, 215, 223, 231, 239, 247, 255], [188, 210, 232, 254, 275, 295, 314, 332, 349, 365], [192, 220, 250, 281, 312, 342, 371, 399, 426, 452]), 'Average of quarter-end adopted accounts was 153 in FY25 and 176 in FY26 (190 at year end), less the top ten', 'Quarterly calls, see data/research.md section B', 166)
    s('dx_op', 'Revenue per other adopted account', '$m', 'n3', B([.415, .405, .410, .415, .420, .425, .430, .435, .440, .445], [.420, .440, .460, .480, .500, .520, .540, .560, .580, .600], [.430, .465, .505, .545, .585, .625, .665, .705, .745, .785]), 'FY26: 67.0 of diagnostics outside the top ten over 166 accounts. Was 0.416 in FY25, so flat to slightly down', 'Computed, 10-K revenue by industry', .4036)
    # ---- research sequencing
    s('nr_n', 'Research and distributor sequencing customers (served, not adopted)', '#', 'i', B([498, 502, 508, 515, 522, 529, 536, 543, 550, 557], [505, 535, 565, 595, 622, 648, 672, 695, 716, 736], [515, 560, 605, 650, 695, 738, 780, 820, 858, 895]), 'Served customers averaged about 650 in FY26 (627, 657 and over 700 in the last three quarters) less 176 adopted', 'Quarterly calls, see data/research.md section B', 474)
    s('nr_p', 'Revenue per research sequencing customer', '$m', 'n3', B([.163, .163, .165, .167, .169, .171, .173, .175, .177, .179], [.164, .172, .180, .188, .195, .202, .209, .216, .223, .230], [.168, .180, .193, .206, .219, .232, .245, .258, .271, .284]), 'FY26 0.154, up 11% on FY25. Includes supply partners who resell and labs switching from arrays to sequencing', 'Sequencing revenue less diagnostics revenue, 10-K', .1545)
    # ---- DNA synthesis outside AI
    s('gn', 'Genes shipped outside AI', 'thousand', 'm0', B([1235, 1345, 1455, 1565, 1675, 1785, 1890, 1990, 2085, 2175], [1255, 1475, 1705, 1940, 2175, 2405, 2625, 2835, 3035, 3225], [1290, 1575, 1895, 2235, 2580, 2920, 3250, 3565, 3860, 4135]),
      ['Rivals with cheaper or longer DNA (Ansa, Elegen, GenScript) take share', 'Total genes rose 43% to 1,341 thousand in FY26. I take out 296 thousand for AI (59.1 of revenue at 200 a design). Growth fades from 20% to 6%', 'Express service and proteins pull in customers from IDT and in-house cloning'], 'Release Q4 FY26; AI share is my estimate', 1045.4)
    s('gp_g', 'Revenue per non-AI gene (includes proteins, libraries, antibodies)', '$', 'm', B([144.5, 132.5, 124, 118, 114, 111, 108.5, 106.5, 105, 104], [147, 140, 135, 131, 128, 125.5, 123.5, 122, 121, 120], [151, 147, 144, 142, 140, 139, 138, 137, 136, 135]),
      ['Price war: Elegen and Ansa cut list prices and Twist follows to fill new writers', 'FY26 is about 156, down about 12% from 177 in FY25 on my split. Shorter antibody genes and lower prices explain most of it. Drop slows as more protein is sold with the gene', 'Protein and antibody services offset gene price cuts'], '10-K revenue less AI, divided by genes; price per base 0.09 standard, 0.12 complex per '+GHC, 155.7)
    s('th_s', 'Share of non-AI DNA revenue sold to drug companies', '%', 'p', B([.63]*10, [.64, .645, .65, .655, .66, .665, .67, .67, .67, .67], [.65, .66, .67, .68, .69, .69, .69, .69, .69, .69]), 'FY26: 103.2 of therapeutics revenue outside AI over 162.8. Was 61% in FY25. Assumes all AI revenue sits in therapeutics', '10-K revenue by industry, my split', .634)
    # ---- costs
    s('v_ai', 'Variable cost of AI revenue (cash)', '%', 'p', B([.325, .34, .34, .34, .34, .34, .34, .34, .34, .34], [.32, .315, .31, .305, .30, .30, .30, .295, .295, .295], [.31, .30, .29, .285, .28, .275, .27, .27, .27, .27]), 'No margin by product exists. Protein and data work uses more material and labour than DNA, so a little above the group', JUDG+'. Weak evidence', .33)
    s('v_ngs', 'Variable cost of sequencing revenue (cash)', '%', 'p', B([.282, .29, .295, .295, .295, .295, .295, .295, .295, .295], [.28, .278, .276, .274, .272, .27, .27, .27, .27, .27], [.275, .27, .265, .26, .255, .25, .25, .25, .25, .25]), ['Price cuts to hold large accounts', 'Material costs rose 26.3 on 82.9 of added revenue in FY26, or 32%. Management claims a 75% to 80% drop-through, which implies 20% to 25%. I sit between', 'Drop-through near the management claim'], S10K+' ; '+CALL, .28)
    s('v_dna', 'Variable cost of non-AI DNA revenue (cash)', '%', 'p', B([.315, .34, .355, .36, .36, .36, .36, .36, .36, .36], [.31, .31, .305, .305, .30, .30, .30, .295, .295, .295], [.305, .30, .295, .29, .285, .28, .28, .28, .28, .28]), ['Falling price per gene on a fixed material bill', 'As above. Synthesis cost per base fell 60% from 2023 to 2026, but price per gene fell too', 'Automation outruns price cuts'], IDAY, .315)
    s('mf', 'Fixed manufacturing cost (cash: plant labour, rent, upkeep)', '$m', 'm', B([64, 63, 61, 62, 63, 64.5, 66, 67.5, 69, 70.5], [64, 71, 78, 85, 92, 99, 106, 113, 120, 127], [66, 77, 90, 104, 118, 132, 146, 160, 173, 186]), ['Second phase of capacity cancelled, then flat', 'FY26 cash cost of revenue was 194.2; less variable cost at the rates above leaves about 58. Adds the new space in South San Francisco and more shifts', 'More sites after 1bn of revenue'], '10-K segment note, my split', 57.6)
    s('rd', 'R&D (cash)', '$m', 'm', B([68, 60, 55, 55, 56, 57, 58.5, 60, 61.5, 63], [68, 76, 84, 92, 101, 110, 119, 128, 137, 146], [70, 85, 103, 123, 145, 168, 191, 214, 236, 257]), ['Cut after the AI drop', '63.1 in FY26, down 10% after the data storage business was sold. Grows about 9% a year. Falls to 8.7% of revenue, near GenScript\'s 8.2%', 'Rises with revenue; new enzyme and protein products'], '10-K segment note ; '+GENS, 63.06)
    s('sg_v', 'SG&A that moves with revenue (commissions, freight, support)', '%', 'p', B([.15, .148, .145, .143, .14, .138, .136, .135, .135, .135], [.15, .148, .145, .14, .135, .13, .126, .122, .119, .116], [.148, .142, .136, .13, .125, .12, .117, .114, .112, .11]), 'Split between variable and fixed is not disclosed. Total cash SG&A was 52% of revenue in FY26', JUDG, .15)
    s('sg_f', 'SG&A that does not (cash)', '$m', 'm', B([178, 160, 145, 143, 144, 146, 149, 152, 155, 158], [178, 185, 193, 201, 209, 217, 226, 235, 244, 254], [182, 200, 219, 239, 260, 282, 304, 326, 348, 370]), ['Sales force cut in FY28 and FY29', 'FY26 238.1 in total, up 24%, faster than sales. Personnel added 28.5. I assume 5% growth in the fixed part in FY27 and 4% a year after that, which is far tighter than FY26. Lands near break-even before stock comp, as guided', 'Hiring follows growth'], '10-K segment note', 169.2)
    s('oneoff', 'One-off costs', '$m', 'm', B([0, 15]+[0]*8, [0]*10, [0]*10), ['Lay-offs and equipment write-downs', 'None assumed. FY26 had 7.2 of net lawsuit cost', ''], S10K, 7.205)
    s('sbc_pct', 'Stock compensation as % of revenue', '%', 'p', B([.145, .135, .12, .105, .095, .088, .08, .075, .07, .065], [.142, .13, .118, .107, .097, .088, .08, .073, .067, .062], [.14, .122, .106, .093, .082, .073, .066, .06, .055, .052]), '69.9 or 15.2% in FY26; 19.5 in the last quarter. FY26 awards were granted near 33 a share, so at today\'s price the same number of shares would cost far more. I assume fewer shares are granted', '10-K stock compensation note', .152)
    # ---- capital
    s('capex_core_d', 'Capital spending, net of landlord money', '$m', 'm', B([75, 40, 28, 30, 32, 34, 36, 38, 40, 42], [75, 75, 58, 62, 67, 72, 77, 82, 86, 90], [78, 90, 95, 105, 118, 130, 140, 150, 160, 168]), ['Second half of the programme is stopped in FY28', 'Company plan is about 150 over FY27 and FY28, which supports more than 1.0bn of revenue. After that about 6% to 7% of revenue', 'A second expansion starts in FY28 because 1bn is reached in FY29'], S10K, 47.583)
    s('dep_core_r', 'Depreciation rate on net plant', '%', 'p', [.235, .235, .235, .23, .23, .23, .23, .23, .23, .23], 'FY26 25.3 over opening plant plus half of capex is 20%. The CFO says new spending adds about 15 a year, a five-year life, so the rate rises', CALL, .20)
    s('amort_d', 'Amortization of intangibles', '$m a year', 'm', [3.483, 3.483, 3.483, 2.866, 2.866, 2.866, 2.866, 2.866, 2.866, 2.866], 'Company schedule after the Invenra licence', '10-K intangible assets note', 1.2)
    s('cash_yield', 'Interest earned on cash', '%', 'p', [.041, .037, .035]+[.033]*7, 'Three-month Treasury bill 4.46% on 23 Dec 2026, less idle cash. The 10-K says one point of yield is worth 5.2 a year', 'US Treasury curve, shared/data/raw/ust_curve.csv')
    s('px_index', 'Share price path used when shares are issued (multiple of today)', 'x', 'n2', B([0.084, 0.1, 0.12, 0.143, 0.17, 0.177, 0.184, 0.191, 0.199, 0.207], [0.389, 0.442, 0.502, 0.571, 0.65, 0.731, 0.821, 0.924, 1.038, 1.167], [0.849, 0.953, 1.07, 1.202, 1.349, 1.54, 1.757, 2.006, 2.289, 2.612]), 'Sets how many shares stock comp and share sales cost. Each year the lower of two: a path from today to the case\'s own share price in years five and ten, or the case\'s own worth, growing from its value today. So new shares never add value (shared/MODEL_GUIDE.md, point 6)', JUDG)
    s('eq_raise', 'Planned equity raise', '$m', 'm', B([0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 116.7, 132.7, 150.9, 171.5, 0, 0, 0, 0, 0], [0, 158.4, 177.9, 199.7, 224.2, 0, 0, 0, 0, 0]), ['None. The price is too low and the cash lasts', 'Shares outstanding grew 1.37 times from November 2021 (49.6M) to November 2026 (68.2M). Past companies averaged 1.3 times in five years, so base now reaches 1.3 times by FY31. Equal numbers of shares sold in FY28 to FY31, at the lower of the price path and what the case is worth. The money stays as cash', 'As base, but 1.2 times, the best fifth of past companies'], 'https://data.sec.gov/api/xbrl/companyfacts/CIK0001581280.json (cover pages); screen/frontier/multiples.md')
    for k, lab, v, why, sd in [('ar', 'Receivables and contract assets', [.152, .15, .15, .15, .15, .15, .15, .15, .15, .15], 'FY26 15.3%; large accounts pay slowly', .153), ('inv', 'Inventory', B([.10, .095, .09, .085, .085, .085, .085, .085, .085, .085], [.10, .097, .094, .091, .09, .09, .09, .09, .09, .09], [.10, .097, .094, .09, .088, .086, .085, .085, .085, .085]), 'FY26 10.1%, up from 7.5%: raw materials rose from 20.2 to 35.8. I do not assume a full reversal', .101), ('oca', 'Other current assets', [.06, .057, .055, .053, .05, .05, .05, .05, .05, .05], 'FY26 8.4% includes an insurance claim of about 15 for the lawsuit, which is collected in FY27', .084),
                       ('ap', 'Payables', [.052, .05, .05, .05, .05, .05, .05, .05, .05, .05], 'FY26 5.4%', .054), ('cl', 'Customer advances', [.027]*10, 'FY26 2.8%. Tiny: customers do not fund growth here', .028), ('ocl', 'Other current liabilities', [.162, .158, .154, .15, .146, .142, .14, .138, .136, .134], 'FY26 20.4% includes a 17.1 lawsuit settlement paid in FY27, bonuses and taxes. Falls as pay becomes a smaller share of revenue', .204)]:
        s(k+'_pct', lab+' as % of revenue', '%', 'p', v, why, S10K, sd)
    c = lambda k, lab, u, f, v, why, so=JUDG: (k, lab, u, f, v, why, so)
    scal = [
        c('prob', 'Probability', '%', 'p', [.25, .55, .20], 'Bear 25%: no AI contract or concentration figure is disclosed, contracted work covers 15 days of sales, and GenScript, Danaher and Ansa are adding capacity. Cut from 30% after the CFO said most revenue from some larger AI accounts is now repeat work. Base 55%: about 19% growth a year to FY31 follows four years of 20% to 28%. Bull 20%: needs AI revenue more than ten times today\'s by FY31 and GenScript-like margins. About 3% of listed US companies of this size grew 20% a year for ten years (BaseRates tab), but Twist starts from 22% to 28%'),
        c('wacc', 'Discount rate', '%', 'p', .105, '10-year Treasury 5.03% plus about 5.5 points. Beta of 2.3 would give over 15%, but net cash of 582, no debt and 4,100 customers argue for less. Same in every case: risk sits in the scenarios', 'US Treasury 2026-12-23; StockAnalysis beta'),
        c('tg', 'Terminal growth', '%', 'p', [.025, .035, .035], 'Nominal economy-like growth. Lower in bear because price per base keeps falling'),
        c('tm', 'Terminal operating margin (after stock comp)', '%', 'p', [.08, .19, .27], 'Close to each case\'s own FY36 margin, except bear, where a larger owner could strip out overhead. GenScript\'s life science unit earned 27.6% after stock comp in H1 2026 with a lower-cost workforce. Danaher and Agilent earn EBITDA margins of 32% and 30%. Base reaches about 70% of GenScript\'s level, bull matches it, bear stays sub-scale', GENS+' ; StockAnalysis, see Comps'),
        c('ronic', 'Return on new capital after year 10', '%', 'p', [.15, .40, .50], 'The plant is light and the growth cost that matters (sales staff, R&D) is already charged in the margin. In the base case extra profit after tax over extra plant and working capital is about 140% from FY31 to FY36. I use less than a third of that because price cuts give returns away over time'),
        c('tax_rate', 'Tax rate', '%', 'p', .23, 'Federal 21% plus state'), c('min_tax', 'Minimum annual cash tax (state, foreign)', '$m', 'm', 1, 'Tax expense was 0.4 in FY26 and 0.7 in FY25', S10K),
        c('dep_cogs', 'Share of depreciation in cost of revenue', '%', 'p', .70, 'FY26: 18.6 of 26.5 of D&A sits in cost of revenue (reported cost less stock comp less cash cost)', S10K), c('dep_rnd', 'Share of depreciation in R&D', '%', 'p', .04, 'FY26: 1.1 of 26.5, same method', S10K),
        c('am_cogs', 'Share of amortization in cost of revenue', '%', 'p', .9, 'Mostly licensed technology used in services'), c('sbc_cogs', 'Share of stock comp in cost of revenue', '%', 'p', .083, 'FY26: 5.8 of 69.9', '10-K stock compensation note'), c('sbc_rnd', 'Share of stock comp in R&D', '%', 'p', .11, 'FY26: 7.7 of 69.9', '10-K stock compensation note'),
        c('min_cash', 'Minimum cash before the model issues shares', '$m', 'm', 100, 'About three months of cash costs'),
        c('nol0', 'Tax losses available at start', '$m', 'm', 1050, 'Federal losses 1,139.2 at 30 September 2026 (938.2 never expire), cut by about 8% for the ownership-change limit, whose size is not disclosed. State losses 709.8 and 46.0 of federal research credits are not counted', S10K),
        c('other_claims', 'Other claims and assets', '$m', 'm', [15, 60, 67.6], 'Private stakes in Atlas (about 53.8) and Invenra (13.8): at book in bull, about 10% off in base, 78% written off in bear. The 15.0 owed to XOMA is counted as debt. Leases of 95.0 left out because rent is in costs', S10K),
        c('exit_metric', 'Exit multiple basis (1 = EBITDA before stock comp, 2 = sales)', '#', 'i', 2, 'The shared rule is stated as value over sales'),
        c('exit_eb5', 'Year-5 EV / EBITDA (not used)', 'x', 'x', [15, 25, 30], 'Not used since 26 December 2026. My own figures from named peers. Base: AI, about a third of FY31 revenue, at 31x, the rest at 22x like Danaher (22.8x). Bull: AI, about two fifths, at 40x, the rest at 23x. Kept as a test: 5.31 and 8.45 times sales', 'StockAnalysis, see Comps'),
        c('exit_s5', 'Year-5 EV / sales', 'x', 'n2', [2.66, 4.99, 6.99], 'Shared formula at each case\'s own growth and margins. Bear: 0.8 times the middle. Twist itself sank to about 1.2x sales on 2 May 2023 (close 11.49, 57.1m shares, 387.7 of cash, 227.8 of trailing sales)', 'ExitMultiple tab; data/processed/multiple_inputs.json; screen/frontier/multiples.md, section 8'), c('exit_eb10', 'Year-10 EV / EBITDA (not used)', 'x', 'x', [12, 18, 21], 'Not used since 26 December 2026'), c('exit_s10', 'Year-10 EV / sales', 'x', 'n2', [2.73, 5.68, 7.14], 'Same formula with FY36 growth and margins. It moves only the ten-year return', 'ExitMultiple tab; data/processed/multiple_inputs.json; screen/frontier/multiples.md, section 8'),
        c('div_ps', 'Dividends per share', '$', 'n2', 0, 'None'), c('w_dcf', 'Weight: DCF', '%', 'p', .5, 'Equal weight: the DCF carries the long view, the exit value limits reliance on years beyond ten'), c('w_exit', 'Weight: year-5 exit value', '%', 'p', .5, 'As above'), c('w_cust', 'Weight: company-specific', '%', 'p', 0, 'Not used'),
        c('ai_d', 'Revenue per AI design (for the volume check only)', '$', 'm', AI_PER_GENE, 'Price ladder: about 50 for DNA, 100 prepared DNA, 200 protein, 300 to 500 data. Does not drive revenue', GHC)]
    ph = lambda k, lab, v, why: ('ph_'+k, 'Share of annual revenue: '+lab, '%', 'p', v, why, 'Compare Hist_Q; Q1 guidance 130 to 132')
    qin = [ph('ai', 'AI drug discovery', [.212, .236, .262, .290, .222, .242, .260, .276], 'The CEO expects orders to speed up through FY27 as capacity is added each week. Lumpy in practice'), ph('dx', 'Diagnostics', [.238, .247, .256, .259, .238, .247, .256, .259], 'First quarter has been flat to down on the fourth in both years'), ph('nr', 'Research sequencing', [.243, .247, .253, .257, .243, .247, .253, .257], 'Steady growth'),
           ph('tx', 'Therapeutics outside AI', [.241, .247, .254, .258, .241, .247, .254, .258], 'Steady growth'), ph('ot', 'Other DNA synthesis', [.241, .247, .254, .258, .241, .247, .254, .258], 'Steady growth')]
    rows = [
        'AI drug discovery: accounts x revenue per account', Row('rev_ai_d', 'AI drug discovery revenue', d='={ai_ln}*{ai_lp}+{ai_sn}*{ai_sp}', ab='seg_ai', agg=None), Row('ai_lg', 'Share from the largest accounts', '%', 'p', d='={ai_ln}*{ai_lp}/{rev_ai_d}', ab='={ai_ln}*{ai_lp}/{rev_ai_d}', agg=None), Row('ai_g', 'Implied AI designs (thousand, check only)', 'k', 'm0', d='={rev_ai_d}/{s.ai_d}*1000', ab='={rev_ai_d}/{s.ai_d}*1000', agg=None),
        'Diagnostics: accounts x revenue per account', Row('dx_top', 'Ten largest accounts', d='={dx_tn}*{dx_tp}', ab='={dx_tn}*{dx_tp}', agg=None), Row('rev_dx_d', 'Diagnostics revenue', d='={dx_top}+{dx_on}*{dx_op}', ab='seg_dx', agg=None),
        'Research sequencing: customers x revenue per customer', Row('rev_nr_d', 'Research sequencing revenue', d='={nr_n}*{nr_p}', ab='seg_nr', agg=None),
        'DNA synthesis outside AI: genes x revenue per gene', Row('dna_d', 'Non-AI DNA and protein revenue', d='={gn}*{gp_g}/1000', ab='={gn}*{gp_g}/1000', agg=None), Row('rev_tx_d', 'Therapeutics outside AI', d='={dna_d}*{th_s}', ab='seg_tx', agg=None), Row('rev_ot_d', 'Other DNA synthesis', d='={dna_d}*(1-{th_s})', ab='seg_ot', agg=None),
        'Checks on the build', Row('exai', 'Revenue outside AI', d='={rev_dx_d}+{rev_nr_d}+{dna_d}', ab='={rev_dx_d}+{rev_nr_d}+{dna_d}', agg=None), Row('exai_g', 'Growth outside AI', '%', 'p', d='={exai}/{exai<}-1', agg=None), Row('ai_gr', 'Growth in AI', '%', 'p', d='={rev_ai_d}/{rev_ai_d<}-1', agg=None)]
    costs = [('ai', 'AI drug discovery, variable', 'cogs', 'ai', 'v_ai', None), ('dx', 'Diagnostics, variable', 'cogs', 'dx', 'v_ngs', None), ('nr', 'Research sequencing, variable', 'cogs', 'nr', 'v_ngs', None), ('tx', 'Therapeutics outside AI, variable', 'cogs', 'tx', 'v_dna', None), ('ot', 'Other DNA synthesis, variable', 'cogs', 'ot', 'v_dna', None), ('mf', 'Fixed manufacturing', 'cogs', None, None, 'mf'),
             ('rd', 'R&D', 'rnd', None, None, 'rd'), ('sg', 'SG&A', 'sga', None, 'sg_v', 'sg_f'), ('one', 'One-off costs', 'other', None, None, 'oneoff')]
    e = lambda y: float(est[y]['rev_avg']); FM = 'FMP financial-estimates, data/raw/fmp_estimates.csv'; SA = 'https://stockanalysis.com/stocks/twst/forecast/'
    ttm = [H['Q'][x] for x in sorted(H['Q'])[-4:]]; gp = round(sum(x['rev']-x['cogs'] for x in ttm), 1); eb = round(sum(x['ebit_rep']+x['da'] for x in ttm)+7.205, 1)
    HKD = 7.8; gs = ('GenScript Biotech', '1548.HK', round(83500/HKD), round(6630/HKD), round(3440/HKD), round(1510/HKD), None, 'https://stockanalysis.com/quote/hkg/1548/statistics/ on 2026-12-24, HKD at 7.8 (currency peg); group figures, life science unit is 78% of revenue')
    return dict(ticker='TWST', name='Twist Bioscience', cur='USD', gaap='US GAAP', ppy=4, stub=0, last_actual='2026-09-30', price=round(price, 2), price_date=date, price_src='StockAnalysis daily history, shared/data/raw/px_TWST.json',
        fy_label=lambda d: f'FY{d:%y}', segments=[('ai', 'AI drug discovery'), ('dx', 'Diagnostics (sequencing)'), ('nr', 'Research and partner sequencing'), ('tx', 'Therapeutics outside AI'), ('ot', 'Other DNA synthesis')], hist=H, sources=src,
        ppe_classes=[('core', 'Plant, DNA writers and labs', 'declining')], debt=[('xoma', 'Owed to XOMA from the 2024 royalty sale (no fixed repayment)')],
        globals=[('open_ppe_core', 'Opening net plant', '$m', q['ppe'], 'm', 'Balance sheet 30 Sep 2026', S10K), ('open_debt_xoma', 'Opening royalty sale liability', '$m', q['debt'], 'm', 'Repaid only from half of future milestones and royalties on certain antibody deals. Twist has no bank debt or bonds', S10K)],
        scalars=scal, series=ser, qinputs=qin, driver_rows=rows, costs=costs,
        shares=dict(basic=[('Common shares, 11 Nov 2026 (10-K cover). Includes the 3.594m August offering shares and 0.749m sold at market', 68.178692, '2026-11-11', S10K)], deal=0, deal_src='None found after 11 November 2026',
            options=[('Options, all exercisable', .552, 38.80, '10-K note, R85'), ('Unvested stock units (2.363m at 30 Sep less 0.366m issued by 11 Nov, assumed to be vesting). Strike = cost not yet charged per unit (80.3 / 2.363)', 1.997, 33.98, '10-K notes, R84 and R82. That cost is charged again in forecast stock comp, so it is treated like an exercise price (treasury stock method)'), ('Unvested performance units at 100% payout. Strike = 28.6 / 2.366', 2.366, 12.09, '10-K notes, R84 and R82, same method. Payout can reach 150%: up to 1.18m more')], converts=[],
            notes=['The August 2026 offering (3,593,750 shares at 96.00, 345.0 gross, 327.7 net) closed before 30 September. Its cash is in the 585.5 opening balance and its shares are in the cover count. Nothing is added twice.', 'Another 100.0 of shares can still be sold under the at-the-market programme. Any use after 30 September is not disclosed and not modelled.']),
        case_story={'Bear': 'AI demand proves uncontracted and mobile: three of five large accounts stop in FY28 as model building ends and repeat work moves to rivals or in-house labs. One top-ten diagnostics account leaves. Rivals cut DNA prices just as new writers come on line. Management cuts capex and staff.',
            'Base': 'AI doubles in FY27, as management says it can, beating the $100M guide, and passes $350M by FY31. The rest grows about 13% a year, fading to 10%. Gross margin gets close to 60% but only in the mid 2030s. Selling cost falls from over half of revenue to under a third.',
            'Bull': 'Testing every AI design becomes standard. AI revenue passes $680M by FY31, cancer-recurrence tests take off, and Twist earns the margins GenScript earns now.'},
        val_note='DCF and year-5 exit weighted equally in every case. The exit multiples follow the shared formula (ExitMultiple tab).', verdict='Avoid at this price', extra_tabs={'AI_Stress': ai_tab, 'MarketShare': share_tab, 'GenScript': gs_tab, 'SumOfParts': sotp_tab, 'PeerMultiples': peer_tab, 'BaseRates': base_tab, 'StressTests': stress_tab, 'ExitMultiple': exitmult},
        frontier=dict(title='the test lab for AI-designed biology', story='AI designs medicines, enzymes and materials by the million, and every design must be made and tested. Twist becomes the default place to do it and sells data, not DNA. By 2036 it is as big as the largest outsourced drug-research company is today.',
            rev=6777, rev_why='WuXi AppTec revenue in 2025: RMB 45,456.2m (HKEX annual results, 23 March 2026, and https://www.biospace.com/press-releases/wuxi-apptec-beat-full-year-guidance-and-achieved-record-performance-in-2025) at 0.2139 CAD per yuan and 1.4347 CAD per dollar (Bank of Canada, 22 December 2026). Over twice my bull case and seven times the company estimate of the AI market in 2030',
            margin=.30, margin_why='GenScript life science earned 27.6% after stock comp in H1 2026. WuXi AppTec reported an adjusted net margin of 32.9% in 2025. A data business at this scale could match them',
            mult=28, mult_why='Judgment: about 36x after-tax profit, a price for a company still growing well above 10% in 2036', my_odds=.05, my_odds_why='Judgment. Only 1% of companies this size grew 25% a year for ten years. Twist starts from 20% to 28% growth with demand it says exceeds capacity, so I go above the base rate', shares=103, shares_why='Base case has about 94m in FY36. A business this size needs more plant and staff, so I add 10%',
            notes=['Base rate: 21 of 2,051 cases of US filers this size (1%) grew 25% a year or more for ten years (BaseRates tab). This outcome needs about 31%.', 'My own odds are 5%: above the base rate because Twist already grows 20% to 28% and says demand exceeds capacity, but far below what the price needs.']),
        reverse=dict(m0=round((sum(x['ebit_rep'] for x in ttm)+7.205)/459.433, 4), m0_why='FY26 operating loss of 139.5 before 7.2 of net lawsuit cost, over revenue', s2c=4.5, s2c_why='Matches the base case: revenue added from FY26 to FY36 over the rise in net plant and working capital', margins=[.15, .20, .25, .30, .35], verdict=[
            'Is it plausible? At a 25% margin the price needs revenue to grow about 25% to 27% a year for ten years. The higher figure is the solver above, which caps growth at 20% from year 11. Without that cap the answer is about 25%. Neither gives credit for tax losses.',
            'Has anyone done it? Yes, rarely. Of 2,051 cases of US filers with 300 to 700 of revenue in 2008, 2010, 2012 or 2015, 21 (1%) grew 25% a year or more over the next ten years. Several of those did it by buying companies. See the BaseRates tab.',
            'DexCom is the best life-science match: 402 in 2015 to 4,662 in 2025, or 28% a year, with a 19.6% operating margin in 2025. Illumina grew 19% a year from 2008 to 2018. DexCom sells one device at a high price to chronic patients. Twist sells thousands of products whose price falls.',
            'It is possible if AI turns every design into a paid test. I would call it a tail outcome, not a central one.']),
        peers=[gs]+market.peers(['DHR', 'A', 'TMO', 'ILMN', 'RGEN', 'TXG', 'NTRA', 'GH', 'TEM', 'BRKR']), comp_gp=gp, comp_ebitda=eb, comp_src='FY26 10-K. EBITDA is after stock comp and before 7.2 of lawsuit cost, to match the peers',
        guidance=[('Revenue', 'Q1 FY27', 130, 132, None, '{rev@fq0}', 'm', 'Twist beat the top of its range by 2.6 to 3.4 in every FY26 quarter. I assume a similar beat', REL), ('Revenue', 'FY27', 550, 560, 556.3, '{rev@fy1}', 'm', 'About 4% above the midpoint. First guides were beaten by 1% in FY25 and 7% in FY26. All of my beat is in AI', REL+' ; '+SA),
            ('AI revenue', 'FY27', 100, 100, None, '{rev_ai@fy1}', 'm', 'The CEO calls 100 "guaranteed" and is "confident" of triple-digit growth in orders and revenue, which means 118 or more. I use 118', CALL), ('Gross margin', 'FY27', .525, .53, .5276, '{gp@fy1}/{rev@fy1}', 'p', 'High end. New depreciation takes back about a point and a half', REL), ('EBITDA before stock comp', 'FY27', 0, None, None, '{ebitda_adj@fy1}', 'm', 'Guidance is only "positive"', REL), ('Capital spending', 'FY27', 75, 75, None, '{capex@fy1}', 'm', 'As guided', REL),
            ('Free cash flow', 'FY27', None, None, -98.2, '{fcf@fy1}', 'm', 'My cash loss is smaller. I count about 23 of interest on the new cash and hold inventory near today\'s share of sales', SA), ('Revenue', 'FY28', None, None, e(2028), '{rev@fy2}', 'm', 'Eight analysts', FM), ('Revenue', 'FY29', None, None, e(2029), '{rev@fy3}', 'm', 'Six analysts', FM), ('Revenue', 'FY30', None, None, e(2030), '{rev@fy4}', 'm', 'Three analysts. The jump of 32% in one year reflects who is left in the average, not a forecast', FM), ('Revenue', 'FY31', None, None, e(2031), '{rev@fy5}', 'm', 'Four analysts. Needs 24% growth a year. I have 19%', FM),
            ('Net income', 'FY27', None, None, float(est[2027]['ni_avg']), '{ni@fy1}', 'm', 'Slightly larger loss. The earnings-per-share average (-1.36) implies a loss near 94, so the two consensus figures do not agree with each other', FM), ('Net income', 'FY28', None, None, float(est[2028]['ni_avg']), '{ni@fy2}', 'm', 'More stock comp and depreciation in mine', FM), ('Net income', 'FY31', None, None, float(est[2031]['ni_avg']), '{ni@fy5}', 'm', 'Consensus needs a quarter more revenue and an operating margin near 15%', FM),
            ('Operating income', 'FY31', None, None, float(est[2031]['ebit_avg']), '{ebit@fy5}', 'm', 'Most of the gap is revenue', FM), ('Earnings per share', 'FY27', None, None, float(est[2027]['eps_avg']), '{eps@fy1}', 'n2', 'Five analysts, GAAP basis. The other published figure, -0.48, leaves out stock comp', FM), ('Earnings per share', 'FY31', None, None, float(est[2031]['eps_avg']), '{eps@fy5}', 'n2', 'As above', FM)],
        unit_econ=[('Revenue outside AI ($m)', 'm0', '{exai}'), ('Growth outside AI', 'p', '{exai_g}'), ('AI share of revenue', 'p', '{rev_ai}/{rev}'), ('Share of AI revenue from largest accounts (my split)', 'p', '{ai_lg}'), ('Top-ten diagnostics accounts, share of revenue', 'p', '{dx_top}/{rev}'), ('Revenue per non-AI gene ($)', 'm0', '{gp_g}'), ('Cash gross margin (before depreciation and stock comp)', 'p', '1-({c_ai}+{c_dx}+{c_nr}+{c_tx}+{c_ot}+{c_mf})/{rev}'), ('Cash SG&A % of revenue', 'p', '{c_sg}/{rev}'), ('EBITDA after stock comp ($m)', 'm0', '{ebitda}')],
        hist_kpis=[('k_dsps', 'DNA Synthesis and Protein Solutions revenue (reported line)', 'm'), ('k_ngs', 'NGS Applications revenue (reported line)', 'm'), ('k_th', 'Therapeutics customers revenue (including AI)', 'm'), ('k_ai', 'AI drug discovery revenue (call only)', 'm'), ('k_genes', 'Genes shipped (thousand)', 'm0'), ('k_rpg', 'DNA and protein revenue per gene ($)', 'm0'), ('k_cust', 'Customers shipped to', 'm0'), ('k_adopt', 'Adopted sequencing accounts', 'm0'), ('k_top10', 'Top-ten share of sequencing revenue', 'p'), ('k_ebitda', 'Adjusted EBITDA as published (before stock comp and lawsuit cost)', 'm')],
        summary_notes=['AI revenue is disclosed on calls only, for FY25 and FY26. The split of DNA revenue between AI, therapeutics and other is my inference from two published tables.', 'Adjusted EBITDA leaves out stock compensation. This model charges it in the DCF and in operating margin.'])
