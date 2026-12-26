"""nLIGHT (LASR) model configuration. All money in US$ millions. Sources: data/research.md, data/processed/facts.csv, SEC XBRL."""
import csv, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'shared/scripts'))
from modelkit import Row, CASES, L
from std import standard
from history import build as xbuild
import market
P = Path(__file__).parent/'data/processed'
FACT = {r['id']: r for r in csv.DictReader(open(P/'facts.csv'))}
fv = lambda k: float(FACT[k]['value'])
SEC = 'https://www.sec.gov/Archives/edgar/data/1124796/'
S10Q = SEC+'000112479626000043/lasr-20260930.htm'
S10K = SEC+'000112479626000012/lasr-20251231.htm'
PR3 = SEC+'000112479626000041/exhibit991-q32026.htm'
PROXY = SEC+'000112479626000018/lasr-20260424.htm'
CALL2 = 'https://www.fool.com/earnings/call-transcripts/2026/08/13/nlight-lasr-q2-2026-earnings-call-transcript/ (secondary transcript)'
CALL3 = 'https://www.fool.com/earnings/call-transcripts/2026/11/06/nlight-lasr-q3-2026-earnings-call-transcript/ (secondary transcript)'
CALL4 = 'https://www.fool.com/earnings/call-transcripts/2026/02/26/nlight-lasr-q4-2025-earnings-call-transcript (secondary transcript)'
JLWS = 'https://breakingdefense.com/2026/07/pentagon-picks-lockheed-nlight-for-laser-defense-project/'
JBUD = 'https://www.defensenews.com/industry/techwatch/2026/04/28/what-we-know-about-the-us-militarys-new-joint-laser-weapon-system/'
HG = 'HigherGov copies of DoD budget lines 0603924D8Z, 0604924D8Z, 0602890D8Z (data/research.md section I)'
EHEL = 'https://breakingdefense.com/2026/09/army-awards-first-ever-laser-production-contract-to-av-with-465m-value/'
IFPC = 'https://breakingdefense.com/2023/07/lockheed-secures-221m-army-deal-for-high-powered-air-defense-laser-prototype/'
AV405 = 'https://www.uasvision.com/2026/11/26/av-gets-405m-order-for-locust-x3-laser-defence-systems-from-middle-east-2/'
E26 = 'https://defence-blog.com/u-s-army-awards-av-464-8-million-laser-weapon-deal/ (26 systems over five years, citing the Laser Wars newsletter; page refuses robots, read as a search extract) ; Defense News 2026-04-28: up to 24 systems planned'
IRON = 'https://en.globes.co.il/en/article-defense-ministry-signs-nis-2b-laser-defense-systems-deal-1001492483'
JUDG = 'Judgment'

def history():
    ends = {'Q': {'2024-09-30': 'Q3_24', '2024-12-31': 'Q4_24', '2025-03-31': 'Q1_25', '2025-06-30': 'Q2_25', '2025-09-30': 'Q3_25', '2025-12-31': 'Q4_25', '2026-03-31': 'Q1_26', '2026-06-30': 'Q2_26', '2026-09-30': 'Q3_26'},
            'A': {'2023-12-31': 'FY2023', '2024-12-31': 'FY2024', '2025-12-31': 'FY2025'}}
    seg, kp = {'Q': {}, 'A': {}}, {'Q': {}, 'A': {}}
    for fr, d in ends.items():
        for e, q in d.items():
            tot, lp, dev, de = (fv(f'{k}_{q}')/1e6 for k in ('total_revenue', 'laser_products_revenue', 'advanced_development_revenue', 'aerospace_defense_revenue'))
            seg[fr][e] = {'seg_defp': de-dev, 'seg_dev': dev, 'seg_comm': tot-de}
            o = {'k_pgm': fv(f'laser_products_segment_gp_{q}')/1e6/lp, 'k_dgm': fv(f'advanced_development_segment_gp_{q}')/1e6/dev, 'k_def': de/tot}
            if fr == 'A':
                y = q[2:]; o['k_bk'] = fv(f'funded_backlog_YE{y}')/1e6; o['k_unf'] = fv(f'unfunded_contract_value_YE{y}')/1e6; o['k_btb'] = (o['k_bk']-fv(f'funded_backlog_YE{int(y)-1}')/1e6+tot)/tot
            if f'usg_direct_pct_{q}' in FACT: o['k_gov'] = fv(f'usg_direct_pct_{q}')/100
            if fr == 'Q' and f'usg_direct_pct_{q[:2]}_20{q[3:]}' in FACT: o['k_gov'] = fv(f'usg_direct_pct_{q[:2]}_20{q[3:]}')/100
            kp[fr][e] = o
    ov = {'contract_assets': ['ContractWithCustomerAssetNet'], 'debt_nc': ['LongTermLineOfCredit'], 'debt_cur': ['LinesOfCreditCurrent'], 'contract_liab_nc': ['ContractWithCustomerLiability'], 'da': ['Depreciation']}
    H, src = standard('LASR', ov, seg=seg, kpis=kp)
    A2, Q2 = xbuild('LASR', {'da': ['AdjustmentForAmortization']})
    for fr, X in (('A', A2), ('Q', Q2)):
        for e, o in H[fr].items():
            r = X[e]['da']
            if r: o['da'] += r['val']/1e6; src.append(('da (amortization part, added to depreciation)', fr, e, r['val'], r['tag'], r['form'], r['accn'], r['filed']))
            # the filing gives TOTAL contract liabilities; the long-term part sits in other long-term liabilities, so remove the double count of the current part
            cur = (X[e].get('contract_liab_cur') or {}).get('val', 0)/1e6; o['cl'] -= cur; o['oncl'] += cur
    H['A'] = {e: v for e, v in H['A'].items() if e >= '2023'}; H['Q'] = {e: v for e, v in H['Q'].items() if e >= '2024-09-30'}
    src = [s for s in src if (s[1] == 'A' and s[2] >= '2023') or (s[1] == 'Q' and s[2] >= '2024-09-30')]
    for k, r in FACT.items(): src.append((r['description'], '', r['period_or_asof'], r['value']+' '+r['unit'], k, r['type'], r['source_url'], '2026-12-24'))
    for a, b, c_ in [('IFPC-HEL prototype contract value and count (up to four 300 kW systems)', '220.8 $m', IFPC), ('2025 annual PRSU measure: total return against Russell 2000, 200% at 75th percentile', 'n/a', PROXY), ('Purchase commitments at end 2025, all due in 2026', '55.692 $m', S10K)]: src.append((a, '', '', b, '', 'reported', c_, '2026-12-24'))
    return H, src

def programmes(m, ws):
    m.title('Programmes', 'Defence revenue by programme: value x probability x timing', 'Live links to the three case sheets. The ceiling of a contract is not backlog: only the funded part is.')
    R = [('Defence products', None), ('Missile laser sensing (one named US missile family)', 'ms_rev'), ('Lasers and amplifiers for other integrators, allied buyers, classified sensing', 'od_rev'), ('HELSI-2 amplifiers (programme ending)', 'he_a'), ('New production awards: market x win probability', 'aw_rev'), ('JLWS options delivered as hardware', 'jl_hw'), ('Production after JLWS prototypes: units x price x share x probability', 'por_rev'),
         ('Advanced development', None), ('JLWS: funded part ($44m)', 'jl_fr'), ('JLWS: unfunded options x probability x timing', 'jl_dv'), ('Other Pentagon laser development: budget x share', 'core_rev'), ('Golden Dome laser money x probability x share', 'gd_rev')]
    r = 3
    for n in CASES:
        r += 1; m.head(ws, r, [f'{n} case, $m']+[f'{y}' for y in m.fyl]); 
        for lab, k in R:
            r += 1; m.put(ws, r, 1, lab, bold=k is None)
            if k:
                for y in range(m.Y): m.put(ws, r, 2+y, '='+m.ref(n, k, 'fy', y), 'm')
        r += 1; m.put(ws, r, 1, 'Total JLWS revenue booked from 1 October 2026', bold=True); m.put(ws, r, 2, '=SUM('+','.join(f"{n}!{L(m.col['fy',0])}{m.R[k]}:{L(m.col['fy',10])}{m.R[k]}" for k in ('jl_fr', 'jl_dv', 'jl_hw'))+')', 'm0', bold=True); m.put(ws, r, 3, 'of a 627 ceiling. 44 is funded; about 4 of it was probably booked in Q3 26 (my estimate)', italic=True)
        r += 1
    r += 1; m.sec(ws, r, 'Cross-check: does the money exist? (US$ millions, FY27 request and out-year plan)', 12); r += 1
    m.head(ws, r, ['Item', 'Amount', 'Note']); r0 = r
    rows = [('JLWS money in the published plan, FY27 to FY31 (Navy + Army)', 675.9, '94.8 + 243.3 (Navy) + 337.8 (Army, from FY28). '+JBUD, 'm0', 0),
            ('Less Navy money in that line for another laser (HELCAP)', -15.0, 'As above. More of the Navy line may pay for other lasers, so this is still on the high side', 'm0', 0),
            ('nLIGHT share, low: its share of first money', '=44/86', '44 of 86; Lockheed has the rest. '+JLWS, 'p', 1), ('nLIGHT share, high: its share of the ceilings', '=627/847', '627 of 847', 'p', 1), ('Already funded in FY26, on top', 44, 'The Army also sought 51 of mandatory FY26 money for JLWS, so the first awards are probably outside the FY27 to FY31 figure', 'm0', 0),
            ('What the plan could pay nLIGHT through FY31, low', f'=(B{r+1}+B{r+2})*B{r+3}+B{r+5}', 'Compare with the 627 ceiling', 'm0', 1), ('What the plan could pay nLIGHT through FY31, high', f'=(B{r+1}+B{r+2})*B{r+4}+B{r+5}', 'As above', 'm0', 1)]
    for lab, v, why, f, blk in rows: r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 2, v, f, None if blk else '0000FF'); m.put(ws, r, 3, why)
    lo, hi = r-1, r
    for n in CASES:
        z = '=SUM('+','.join(f"{n}!{L(m.col['fy',0])}{m.R[k]}:{L(m.col['fy',5])}{m.R[k]}" for k in ('jl_fr', 'jl_dv', 'jl_hw'))+')'
        r += 1; m.put(ws, r, 1, f'{n}: JLWS revenue through FY31 as share of the low and the high figure'); m.put(ws, r, 2, z+f'/B{lo}', 'p'); m.put(ws, r, 3, z+f'/B{hi}', 'p')
    m.put(ws, r, 4, 'Above 100% needs money that is not in the published plan, for example Golden Dome')
    r += 2; m.sec(ws, r, 'Core Pentagon laser lines', 12); r += 1; m.head(ws, r, ['US$ millions', 'FY26 enacted', 'FY27 request', 'Change']); r1 = r
    for lab, a, b in [('High Energy Laser Advanced Technology 0603924D8Z (paid for HELSI)', 251.34, 201.125), ('Laser prototype development 0604924D8Z', 33.117, 44.485), ('Navy directed energy 0603925N', 75.48, 94.825), ('High Energy Laser Research 0602890D8Z', 95.8, 50.4)]:
        r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 2, a, 'm', '0000FF'); m.put(ws, r, 3, b, 'm', '0000FF'); m.put(ws, r, 4, f'=C{r}/B{r}-1', 'p')
    r += 1; m.put(ws, r, 1, 'Four lines together', bold=True)
    for C in 'BC': m.put(ws, r, 'ABC'.index(C)+1, f'=SUM({C}{r1+1}:{C}{r-1})', 'm', bold=True)
    m.put(ws, r, 4, f'=C{r}/B{r}-1', 'p', bold=True); m.put(ws, r, 5, 'Two lines rise and two fall. The total falls.', italic=True)
    r += 2; m.sec(ws, r, 'Cross-check: share of the laser weapon market', 12); r += 1; m.head(ws, r, ['US$ millions']+list(m.fyl)); mk = r+1
    m.put(ws, mk, 1, 'High energy laser weapon market (2,170 in 2026, +8.6% a year, MarketsandMarkets; secondary, estimates vary widely)')
    for y in range(m.Y): m.put(ws, mk, 2+y, 2170 if y == 0 else f'={L(1+y)}{mk}*1.086', 'm0', '0000FF' if y == 0 else None)
    r = mk
    for n in CASES:
        r += 1; m.put(ws, r, 1, f'{n}: nLIGHT directed energy revenue / market (all development plus defence products excluding missile sensing)')
        for y in range(1, m.Y): m.put(ws, r, 2+y, f"=({m.ref(n,'rev_dev','fy',y)}+{m.ref(n,'rev_defp','fy',y)}-{m.ref(n,'ms_rev','fy',y)})/{L(2+y)}{mk}", 'p')
    r += 1; m2 = r; m.put(ws, r, 1, 'Wider forecast: lasers at 45% of a directed energy market of 41 billion in 2035 (average of Meticulous 42.2 and Future Market Insights 39.9), even growth from the line above in 2026')
    for y in range(m.Y): m.put(ws, r, 2+y, f'=B{mk}*(18450/B{mk})^({y}/9)', 'm0')
    for n in CASES:
        r += 1; m.put(ws, r, 1, f'{n}: share of the wider forecast')
        for y in range(1, m.Y): m.put(ws, r, 2+y, f"=({m.ref(n,'rev_dev','fy',y)}+{m.ref(n,'rev_defp','fy',y)}-{m.ref(n,'ms_rev','fy',y)})/{L(2+y)}{m2}", 'p')
    ws.column_dimensions['A'].width = 88
    for c in range(2, 13): ws.column_dimensions[L(c)].width = 11

def sotp(m, ws):
    m.title('SumOfParts', 'What would the pieces fetch today?', 'Cross-check only: zero weight in value. Base-case FY27 revenue at sales multiples listed peers trade on now, plus cash.')
    m.head(ws, 4, ['Business', 'Revenue FY27', 'EV / sales low', 'EV / sales middle', 'EV / sales high', 'Value low', 'Value middle', 'Value high', 'Why these multiples'])
    r = 4
    for lab, k, a, b, c_, why in [('Defence products', 'rev_defp', 3.5, 5.5, 9, 'AeroVironment 3.5x, Mercury 5.6x, Karman 9.0x trailing sales'), ('Defence development', 'rev_dev', .8, 1, 1.3, 'Cost-plus work at about 8% gross margin. Defence primes trade near 2x sales but earn 10 to 13% after overhead'), ('Commercial', 'rev_comm', 1.3, 1.7, 2.3, 'IPG Photonics 1.7x trailing sales')]:
        r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 2, '='+m.ref('Base', k, 'fy', 1), 'm')
        for j, v in enumerate((a, b, c_)): m.put(ws, r, 3+j, v, 'x', '0000FF'); m.put(ws, r, 6+j, f'={L(3+j)}{r}*$B{r}', 'm0')
        m.put(ws, r, 9, why)
    r += 1; m.put(ws, r, 1, 'Net cash and other claims'); 
    for j in range(3): m.put(ws, r, 6+j, f"={m.val('Base','cash0')}+{m.val('Base','debt0')}+{m.val('Base','oth')}", 'm0')
    r += 1; m.put(ws, r, 1, 'Equity value', bold=True)
    for j in range(3): m.put(ws, r, 6+j, f'=SUM({L(6+j)}5:{L(6+j)}{r-1})', 'm0', bold=True)
    r += 1; m.put(ws, r, 1, 'Per share', bold=True)
    for j in range(3): m.put(ws, r, 6+j, f"={L(6+j)}{r-1}/{m.named['sh_fd']}", 'px', bold=True)
    r += 1; m.put(ws, r, 1, 'EV / sales the market pays for defence products alone, after taking the rest at the middle value'); m.put(ws, r, 7, f"=({m.named['mktcap']}-G6-G7-G8)/B5", 'x', bold=True)
    ws.column_dimensions['A'].width = 80; ws.column_dimensions['I'].width = 90
    for c in 'BCDEFGH': ws.column_dimensions[c].width = 15

EXIT_ROWS = [('Bear, FY31', 'Bear', 5, .8, 'exit_s5', 1.0, 'nLIGHT loses money today, on sales over $100M: 0.8 times the middle'), ('Bear, sale at the end of FY28', 'Bear', 2, .8, 'bu_x', 1.0, 'A sale of the whole company, not a wind-up, so the same rule'),
    ('Base, FY31', 'Base', 5, 1, 'exit_s5', 3.67, 'Before: 16 times EBITDA before stock pay'), ('Bull, FY31', 'Bull', 5, 1, 'exit_s5', 5.21, 'Before: 22 times EBITDA before stock pay'), ('Bear, FY36', 'Bear', 10, .8, 'exit_s10', 1.0, 'Moves only the ten-year return'), ('Base, FY36', 'Base', 10, 1, 'exit_s10', 3.45, 'Before: 14 times EBITDA'), ('Bull, FY36', 'Bull', 10, 1, 'exit_s10', 4.34, 'Before: 17 times EBITDA')]
NOTES = ['Industry ratio: eleven listed makers of defense electronics and lasers sell at 1.02 times their own formula value, so it changes almost nothing. nLIGHT itself sold at 1.27 in past prices.', 'Growth in the year after FY36 is the first step of the fade to long-run growth.']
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

def newshares(m, ws):
    """Price of new shares, worked out live from each case's own 2031 and 2036 prices. The engine has one price a year, so Inputs holds the average (path.py)."""
    m.title('NewShares', 'At what price do new shares go out?', 'Stock pay: the market path, because staff get shares at the market price of the day. Shares sold to match the record of share growth: the lower of that path and what the case is worth. No case needs money.'); r = 3
    for n in CASES:
        r += 1; m.sec(ws, r, n, 11); r += 1; m.head(ws, r, ['']+[m.fyl[y] for y in range(1, 11)]); a = r+1; p0, p5, p10, v = m.G['price'], m.val(n, 'p5'), m.val(n, 'p10'), m.val(n, 'val'); ok = []
        for i, lab in enumerate(['Market path', 'What the case is worth then', 'Stock pay that turns into shares', 'Money from shares sold', 'Price of the shares sold', 'Average price of all new shares', 'Price the model uses']): m.put(ws, a+i, 1, lab, bold=i > 4)
        for y in range(1, 11):
            c = L(1+y); R = lambda k: m.ref(n, k, 'fy', y); f = lambda s: f'={s}*({p5}/{s})^({y}/5)' if y < 6 else f'={p5}*({p10}/{p5})^({y-5}/5)'
            for i, (x, q) in enumerate(((f(p0), 'px'), (f(v), 'px'), (f"={R('sbc')}*{n}!$D${m.sr['sbc_dil']}", 'm'), (f"={R('raise_s')}+{R('raise_x')}", 'm'), (f'=MIN({c}{a},{c}{a+1})', 'px'), (f'=({c}{a+2}+{c}{a+3})/({c}{a+2}/{c}{a}+{c}{a+3}/{c}{a+4})', 'px'), (f"={R('px')}", 'px'))): m.put(ws, a+i, 1+y, x, q, bold=i > 4)
            ok.append(f'ABS({c}{a+6}/{c}{a+5}-1)')
        r = a+7; m.put(ws, r, 1, 'Largest gap between the last two lines'); m.put(ws, r, 2, '=MAX('+','.join(ok)+')', 'p1'); m.checks.append((f'NewShares: {n} uses the price the rule gives', f'=NewShares!B{r}<0.01')); r += 1
    ws.column_dimensions['A'].width = 44
    for y in range(1, 11): ws.column_dimensions[L(1+y)].width = 11

def breakup(m, si):
    c = L(m.col['fy', 2]); x = lambda k: f'{c}{m.pos[k]}'; sc = lambda k: f'$D${m.sr[k]}'
    return f"=MAX(0.01,({sc('bu_x')}*{x('rev')}+{x('cash')}-{x('debt')}+{sc('other_claims')})/{x('sh')})/(1+{sc('wacc')})^(({c}$5-{m.G['valdate']})/365)"

def config():
    H, src = history(); q = H['Q']['2026-09-30']; date, price = market.close('LASR')
    est = {int(r['year']): r for r in csv.DictReader(l for l in open(P.parent/'raw/fmp_estimates.csv') if not l.startswith('#'))}
    B = lambda be, ba, bu: {'Bear': be, 'Base': ba, 'Bull': bu}
    gr = lambda x0, g, n=10: [round(x0*(1+g)**i, 2) for i in range(n)]
    ser = []
    def s(k, lab, u, f, v, why, source=JUDG, *seed): ser.append((k, lab, u, f, v, why, source, *seed))
    # ---- defence products
    s('ms_g', 'Missile laser sensing: growth', '%', 'p', B([0, .12, .05, .02, 0, 0, .02, .02, .02, .02, .02], [0, .30, .22, .17, .13, .10, .08, .06, .05, .04, .04], [0, .40, .30, .22, .18, .14, .11, .09, .07, .06, .05]),
      ['Missile restocking peaks early and a second source is qualified', 'Second award was twice the first ($50M against $25M) for about the same period of performance; management expects units and content per missile to keep growing. Fades as restocking ends', 'Restocking lasts longer and a second missile family is won'], CALL2)
    s('od_g', 'Lasers for other integrators, allied buyers and classified sensing: growth', '%', 'p', B([0, .04, -.05, -.05, 0, .02, .02, .02, .02, .02, .02], [0, .30, .12, .11, .10, .08, .07, .06, .05, .05, .04], [0, .40, .20, .17, .15, .12, .10, .08, .07, .06, .05]),
      ['Integrators (KORD, RTX and others) lose their programmes: two US laser weapons have already stopped at prototype', 'Q4 guidance implies 27 in the quarter, or 108 a year. The CFO expects growth to continue into the first part of 2027 but would not comment on later quarters, so I take 100 for 2027, a little under that rate. Classified sensing is only in low-rate production. No order names or values are disclosed, so this is weak evidence', 'Classified sensing moves to full rate, allied orders repeat'], 'No disclosure; residual of '+S10Q)
    s('he_a', 'HELSI-2 amplifiers', '$m', 'm', [2, 1]+[0]*9, 'CFO: "largely finished with shipping amplifier power". Work has moved to assembling the 1 MW laser', CALL3)
    s('aw_m', 'New laser production orders open to nLIGHT, laser content per year', '$m', 'm0', B([0, 40, 60, 80, 100, 120, 140, 160, 180, 200, 220], [0, 60, 140, 220, 300, 330, 363, 400, 440, 484, 532], [0, 60, 160, 280, 400, 500, 600, 700, 790, 870, 950]),
      'Known orders in 16 months: AeroVironment 465 (US Army), 405 and 50 (foreign buyers); EOS about 83 plus a conditional 80. That is about 1.1 billion, or 800 a year of whole systems. The laser itself was about 37% of the Iron Beam order (200 of about 536), so about 300 a year of laser content. New orders reach revenue over several years, so I get there by FY30 and then grow 10% a year. Closed programmes are left out: Germany gave its naval laser to Rheinmetall and MBDA in 2026', EHEL+' ; '+AV405+' ; '+IRON+' ; data/research.md section I')
    s('aw_p', 'Share of those orders nLIGHT wins', '%', 'p', B([0, .05]+[.06]*9, [0]+[.20]*10, [0, .30, .40]+[.45]*8),
      ['Attalon (ex-Coherent) and IPG hold the lower-power market', 'nLIGHT is in none of the orders named so far, was not in the December Dugway trials, and has named no HADES order. Four credible laser suppliers (nLIGHT, Attalon, IPG, Lockheed) would make 25% an even split; I go below it because the orders so far are for about 30 kW and nLIGHT leads with 70 kW and up', 'HADES at 70 kW and up becomes the default laser for Western integrators'], EHEL+' ; https://dronexl.co/2026/12/16/pentagon-laser-gauntlet-dugway-four-1-million-contracts/')
    # ---- JLWS
    s('jl_f', 'JLWS funded part: share of $44M booked in the period', '%', 'p', [.18, .59, .14]+[0]*8, 'Revenue began in Q3 26 (I assume about 9% then) and ramps in 2027', CALL2)
    s('jl_t', 'JLWS unfunded options: timing of the part that is exercised', '%', 'p', B([0, .30, .45, .25]+[0]*7, [0, .11, .18, .20, .19, .16, .10, .06]+[0]*3, [0, .10, .20, .25, .20, .15, .10]+[0]*4),
      ['Two prototypes are paid for, then the money stops', 'Navy plans about 30 of contracts by March 2027; Army money starts in FY28; system demonstrations from 2028', 'On the Pentagon schedule: systems fielded in 2028'], JBUD)
    s('jl_h', 'Share of exercised JLWS options delivered as hardware (booked as product)', '%', 'p', B([0]*11, [0, 0, 0, .20, .40, .50]+[.6]*5, [0, .10, .40, .55, .65, .70]+[.7]*5), 'The award covers development, integration and production options. No split is disclosed. Early years are cost-plus development', JLWS)
    s('por_u', 'Laser weapon systems a year bought after the prototypes (both vendors)', '#', 'i', B([0]*11, [0, 0, 0, 0, 2, 4, 6, 8, 10, 12, 14], [0, 0, 0, 2, 6, 12, 18, 24, 29, 33, 36]),
      ['No programme of record', 'The CEO says the Pentagon has discussed fielding JLWS in 2028. In my reading that means systems bought with JLWS options. The published plan to FY31 holds only R&D money and no purchases, and the Army\'s 300 kW laser ran more than two years late. So follow-on buying starts in FY30, two years after the target. For scale, the Army\'s 30 kW E-HEL buy is reported as 26 systems over five years', 'On time: systems fielded in 2028 with option money, then a purchase programme from FY29'], CALL3+' ; '+CALL2+' ; '+E26)
    s('por_p', 'Price per system', '$m', 'm', [0, 0, 0]+gr(35, .02, 8), 'Between E-HEL at about 18 for a 30 kW system with support (465 over a reported 26 systems; 10 to 19 if "dozens" means 24 to 48) and IFPC-HEL prototypes at about 55 each (221 for up to four 300 kW systems)', E26+' ; '+IFPC)
    # ---- development
    s('bud', 'Three core Pentagon laser development lines (Navy line excluded: it pays for JLWS)', '$m', 'm', B([95, 281, 265, 240, 220, 210, 210, 212, 214, 216, 218], [95, 296, 294, 279, 265, 260, 268, 276, 284, 293, 302], [95, 310, 320, 320, 320, 325, 335, 345, 355, 366, 377]),
      ['Congress trims the plan 5 to 20%', 'FY26 enacted 380 (one quarter of it in the first column). FY27 request 296, FY28 294, falling to 260 in FY31. The research line has no published figure after FY27: I hold it at 50. Then 3% growth', 'Congress adds to the request, as it did in FY26'], HG, 380.3)
    s('bud_s', 'nLIGHT share of those lines', '%', 'p', B([.168, .17]+[.16]*9, [.168, .19, .18, .18, .18, .18, .20, .22, .22, .22, .22], [.168, .20, .22, .23, .24, .24, .25, .25, .25, .25, .25]),
      ['No successor to HELSI-2', 'FY26 development revenue without JLWS is about 83, or 22% of the enacted lines. HELSI-2 ends around year end, so share dips, then a successor returns it to 22%', 'nLIGHT leads the next scaling step'], S10Q+' ; '+HG)
    s('gd', 'Golden Dome laser money requested', '$m', 'm0', [0, 452, 452, 452, 452, 452, 452, 452, 460, 470, 480], 'FY27 request, held flat. Not appropriated: the stopgap to 19 March 2027 has no extra Golden Dome money', 'https://www.thedefensenews.com/news-details/Pentagon-Requests-Over-2-Billion-for-Directed-Energy-Research-in-FY2027-Budget/')
    s('gd_p', 'Probability that it is funded and open to nLIGHT', '%', 'p', B([0, 0, .05]+[.05]*8, [0, .10, .30, .35, .40, .40, .40, .40, .40, .40, .40], [0, .20, .60]+[1]*8), 'Policy bill allowed just under 400, but the money still has to pass', 'https://www.defensenews.com/pentagon/2026/12/14/government-funding-bill-includes-27b-boost-for-military/')
    s('gd_s', 'nLIGHT share of it', '%', 'p', B([0]+[.10]*10, [0]+[.12]*10, [0]+[.20]*10), 'Below its share of the core lines, because prime contractors and optics take more of a demonstration', JUDG)
    # ---- commercial
    s('cm_mf', 'Microfabrication lasers', '$m', 'm', B([12.5, 44, 37, 36, 40, 41, 42, 43, 44, 45, 46], [13.8, 52, 50, 51, 53, 54.5, 56, 58, 60, 61.5, 63], [14, 55, 57, 60, 63, 66, 69, 72, 75, 78, 81]),
      ['A normal down-cycle to the bottom half of the 32 to 48 a year range', 'CFO gives 8 to 12 a quarter through the cycle; Q2 26 was 13.3. Stays a little above the range on consumer electronics and chip packaging demand', 'Demand stays at the top'], CALL2)
    s('cm_in', 'Other industrial lasers (after leaving cutting and welding)', '$m', 'm', B([8.5, 30, 28, 27, 27, 27, 27, 27, 27, 27, 27], [10.2, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46], [10.5, 40, 43, 46, 49, 52, 55, 58, 61, 64, 67]),
      ['Price erosion and Chinese rivals', 'Q3 26 commercial revenue of 21.3 less about 12 to 13 of microfabrication, with supply held back. Company expects Q4 to grow', 'Additive manufacturing grows'], S10Q)
    s('cm_cu', 'Catch-up of products held back by Chinese optics', '$m', 'm', B([0, 4]+[0]*9, [0, 12]+[0]*9, [0, 15]+[0]*9), ['China keeps blocking and customers buy elsewhere', 'About 15 is delayed, mostly commercial, now expected in the first half of 2027. It has slipped twice, so I count 12', 'All of it ships'], CALL3)
    # ---- costs
    s('vc_dp', 'Defence products: variable cost', '%', 'p', B([.405, .42, .43, .44, .44, .44, .44, .44, .44, .44, .44], [.395, .39, .385, .385, .385, .385, .385, .385, .385, .385, .385], [.39, .38, .375, .37, .365, .365, .365, .365, .365, .365, .365]),
      ['Lower volumes and price pressure', 'Fitted: 42% of product revenue plus 9.4 a quarter of fixed cost including depreciation reproduces product margin within about 4 points in the four quarters to Q2 26. Q3 26 beat the fit by 10 points, helped by items the CFO said will not repeat. The defence and commercial split is not disclosed; I assume defence is richer', 'Yield and scale'], S10Q+' ; segment table in facts.csv')
    s('vc_cm', 'Commercial products: variable cost', '%', 'p', B([.46, .48, .50, .51, .51, .51, .51, .51, .51, .51, .51], [.455, .455, .46, .46, .46, .46, .46, .46, .46, .46, .46], [.45, .45, .45, .445, .44, .44, .44, .44, .44, .44, .44]), 'As above. The 10-K describes steady price erosion in commercial lasers', S10K)
    s('vc_hw', 'Laser weapon systems (JLWS hardware, later production): variable cost', '%', 'p', B([.80]*11, [.75, .75, .75, .75, .75, .74, .73, .72, .71, .70, .70], [.72, .72, .72, .72, .71, .70, .69, .68, .67, .66, .65]), 'Whole systems include bought-in containers, optics, power and cooling, so margin sits near defence hardware norms (Kratos 23%, Leonardo DRS 25%, AeroVironment 28% gross margin), not near component margin', 'StockAnalysis statistics pages, see Comps')
    s('vc_dv', 'Advanced development: cash cost', '%', 'p', B([.92]+[.93]*10, [.915]*11, [.91]*11), 'Mostly cost-plus-fixed-fee. Segment margin was 7.2%, 7.5% and 8.3% in the last three quarters; guided to about 8%. The 12.4% of FY25 came from fixed-price work that has ended', PR3)
    s('mf', 'Fixed manufacturing cost (cash)', '$m', 'm', B([7.5, 31, 29, 27.5, 27, 27, 27.5, 28, 28.5, 29, 29.5], [7.4, 31.5, 33, 34.5, 36.5, 38.5, 40.5, 42.5, 44.5, 46.5, 48.5], [7.4, 33, 39, 47, 56, 66, 77, 88, 99, 109, 117]),
      ['Footprint is cut after revenue falls', 'About 7.1 a quarter fits the last two years. Longmont adds 50,000 sq ft in 2027', 'A second expansion'], 'Fitted to segment margins, '+S10Q)
    s('rd', 'R&D (cash, before stock comp and depreciation)', '$m', 'm', B([10.3, 42, 37, 33, 32, 32, 32.5, 33, 34, 35, 36], [10.2, 43, 45.5, 48.5, 51.5, 55, 58.5, 62, 65.5, 69, 72.5], [10.2, 45, 55, 69, 85, 102, 120, 138, 154, 168, 180]), ['Cut after JLWS stops', 'Q3 26 was 12.5 including 2.4 of stock comp. Grows a little slower than revenue', 'More programmes and more rivals to stay ahead of'], S10Q)
    s('sg', 'SG&A (cash, before stock comp and depreciation)', '$m', 'm', B([7.3, 30, 28, 26, 25, 25, 25.5, 26, 26.5, 27, 27.5], [7.2, 31, 32.5, 34.5, 36.5, 39, 41.5, 44, 46.5, 49, 51.5], [7.2, 32, 39, 49, 60, 72, 84, 96, 107, 117, 125]), 'Q3 26 was 13.7 including 6.4 of stock comp. Guidance is 17 to 19 a quarter for R&D and SG&A together, before stock comp', PR3)
    s('oneoff', 'Restructuring and other one-off cost', '$m', 'm', B([1, 2, 6, 4]+[0]*7, [1]+[0]*10, [1]+[0]*10), 'China operations closed in Q3 26 (7.5). Bear includes a second round', S10Q)
    s('sbc_pct', 'Stock compensation as % of revenue', '%', 'p', B([.115, .115, .11, .10, .095, .09, .085, .08, .08, .08, .08], [.115, .10, .089, .082, .077, .073, .071, .069, .067, .065, .064], [.115, .095, .08, .068, .06, .053, .048, .045, .043, .041, .040]), 'Q3 26 13.4% of revenue, FY25 12.8%. Falls because the special 2025 award does not repeat. After FY28 the base case grows about 3 to 6% a year in dollars. AeroVironment pays about 2% of revenue, so a falling share with scale is normal', S10Q)
    # ---- capital
    s('capex_core_p', 'Capex as % of revenue', '%', 'p', B([.055, .05, .03, .025, .025, .025, .025, .025, .025, .025, .025], [.055, .050, .043, .038, .036, .035, .034, .033, .032, .031, .030], [.055, .058, .055, .05, .047, .045, .042, .04, .038, .036, .034]), 'Nine-month 2026 capex was 4.8% of revenue. Longmont fit-out in 2027. Company gave no figure for its cost', S10Q)
    s('dep_core_r', 'Depreciation rate on opening net PP&E', '%', 'p', [.27, .26, .25, .24, .23, .22, .21, .21, .21, .21, .21], 'Q3 26 depreciation of 2.9 is 27% a year of opening net PP&E; falls as the asset base gets younger', S10Q)
    s('amort_d', 'Amortization of intangibles', '$m', 'm', [0]*11, 'Intangibles are fully written off', S10Q)
    s('cash_yield', 'Interest earned on cash', '%', 'p', [.035, .036, .035, .035, .035, .035, .035, .035, .035, .035, .035], 'Q3 26 interest of 2.5 on 331 of cash and securities is 3.0% a year; three-month Treasury is higher', S10Q)
    PXI = json.loads((P/'share_price.json').read_text())
    s('px_index', 'Share price path used when shares are issued (multiple of today)', 'x', 'n2', PXI, 'Sets how many shares stock comp and share sales cost. Average of two prices, weighted by shares. Stock comp: the market path, in even yearly steps from today to the case\'s own share price in years five and ten, with no discount. Shares sold to match the record of share growth: the lower of that path and the case\'s own worth, growing from its value today, so they never add value (shared/MODEL_GUIDE.md, point 6). Solved by path.py, shown and checked on the NewShares tab', JUDG)
    s('eq_raise', 'Planned equity raise', '$m', 'm', B([0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 31.7, 35.8, 40.5, 45.7, 0, 0, 0, 0, 0], [0, 0, 47.2, 53.9, 61.5, 70.2, 0, 0, 0, 0, 0]), ['None. The price is too low and the cash lasts', 'Shares outstanding grew 1.33 times from November 2021 (43.9M) to November 2026 (58.2M). Past companies averaged 1.3 times in five years, so sales were set to bring the base to 1.3 times by FY31. With stock pay at the market price since 26 December 2026 it reaches 1.25. Equal numbers of shares sold in FY28 to FY31, at the lower of the price path and what the case is worth. The money stays as cash', 'As base, but 1.2 times, the best fifth of past companies'], 'https://data.sec.gov/api/xbrl/companyfacts/CIK0001124796.json (cover pages); screen/frontier/multiples.md')
    for k, lab, v, why in [('ar', 'Receivables and contract assets', B([.215, .21, .21, .21, .21, .21, .21, .21, .21, .21, .21], [.215]+[.21]*10, [.215]+[.21]*10), 'Q3 26 21.8% (45.3 receivables plus 24.0 contract assets). Contract assets grow with cost-plus work'), ('inv', 'Inventory', B([.18, .18, .17, .16, .16, .16, .16, .16, .16, .16, .16], [.183, .172, .165, .16, .157, .155, .152, .15, .15, .15, .15], [.183, .172, .165, .16, .157, .155, .152, .15, .15, .15, .15]), 'Q3 26 18.8% after building stock ahead of supply problems; 17.4% at end 2025'),
                       ('oca', 'Other current assets', [.035]*11, 'Q3 26 3.5%'), ('ap', 'Payables and accrued', [.142, .137, .135, .135, .135, .135, .135, .135, .135, .135, .135], 'Q3 26 14.7%, 15.3% at end 2025'), ('cl', 'Contract liabilities (customer money in advance)', [.045, .042, .04, .04, .04, .04, .04, .04, .04, .04, .04], 'Q3 26 4.6%'), ('ocl', 'Other current liabilities', [.0075]*11, 'Current part of leases')]:
        s(k+'_pct', lab+' as % of revenue', '%', 'p', v, why, S10Q)
    s('rate_rev', 'Interest rate: revolver', '%', 'p', [.06]*11, 'Undrawn; quoted at 6.00% on 30 September 2026', S10Q)

    c = lambda k, lab, u, f, v, why, so=JUDG: (k, lab, u, f, v, why, so)
    scal = [
        c('prob', 'Probability', '%', 'p', [.35, .50, .15], 'Bear 35%: both earlier US Army laser weapons in nLIGHT\'s field (DE M-SHORAD, IFPC-HEL) stopped at prototype and the first production award went to a rival supplier. Bull 15%: every event in it now happens, and on time. One in three recent US laser efforts reached production; about half of those would be on schedule, which gives 17%, and Golden Dome money and a 45% win rate must come too. With 35% odds of production inside the base case, the total chance of production is about one in three'),
        c('wacc', 'Discount rate', '%', 'p', .11, '10-year Treasury 5.03% plus 6 points. One point above a steady business: small company, GAAP losses, budget-driven sales. Net cash and no debt argue against going higher. Measured beta is 2.4', 'US Treasury 2026-12-23; StockAnalysis beta'),
        c('tg', 'Terminal growth', '%', 'p', [.02, .03, .035], 'Nominal economy-like growth or a little less'),
        c('tm', 'Terminal operating margin (after stock comp)', '%', 'p', [.03, .16, .20], 'Base sits between large defence contractors (10 to 13%) and Teledyne (about 20%), and matches what the base case reaches in FY36. nLIGHT has not earned a full-year operating profit in its last four years, so even the base case is a claim about the future', 'Case sheets; StockAnalysis'),
        c('ronic', 'Return on new capital after year 10', '%', 'p', [.09, .30, .35], 'How much must be reinvested to grow. By FY36 the base case earns about 40% after tax on plant and working capital; I assume competition takes some of that away'),
        c('tax_rate', 'Tax rate', '%', 'p', .23, 'Federal 21% plus state'), c('min_tax', 'Minimum annual cash tax (state, foreign)', '$m', 'm', .7, 'Tax expense was 0.7 in FY25', S10K),
        c('dep_cogs', 'Share of depreciation in cost of revenue', '%', 'p', .80, 'Mostly factory equipment; split not disclosed'), c('dep_rnd', 'Share of depreciation in R&D', '%', 'p', .12, 'Not disclosed'), c('am_cogs', 'Share of amortization in cost of revenue', '%', 'p', .5, 'No amortization left'),
        c('sbc_cogs', 'Share of stock comp in cost of revenue', '%', 'p', .11, 'Nine months 2026: 3.4 of 31.8', S10Q), c('sbc_rnd', 'Share of stock comp in R&D', '%', 'p', .235, 'Nine months 2026: 7.4 of 31.8', S10Q),
        c('sbc_dil', 'Shares issued per dollar of future stock comp', 'x', 'n2', 1, 'The 61.4 still to be charged on existing awards is netted in the share count (Shares tab), so all future stock comp issues shares', S10Q),
        c('min_cash', 'Minimum cash before the model issues shares', '$m', 'm', 60, 'About two months of cost'), c('nol0', 'Tax losses available at start', '$m', 'm', 205, 'Federal losses at end 2025. 2026 taxable result not known; a change-of-control limit is possible after the 2026 share sale', S10K),
        c('other_claims', 'Other claims and assets', '$m', 'm', [-6, -6, -6], 'Long-term tax accrual of 6.0. Leases of 19.3 left out because rent is in costs', S10Q),
        c('exit_metric', 'Exit multiple basis (1 = EBITDA before stock comp, 2 = sales)', '#', 'i', 2, 'The shared rule is stated as value over sales'),
        c('exit_eb5', 'Year-5 EV / EBITDA (not used)', 'x', 'x', [9, 16, 22], 'Not used since 26 December 2026. My own figures from named peers. Base: defence products 17x (77%), commercial 12x (20%), development 10x (3%) = 16x. Bull: 24x (84%), 13x (13%), 10x (3%) = 22x. Kept as a test: 3.67 and 5.21 times sales', 'StockAnalysis, see Comps'),
        c('exit_s5', 'Year-5 EV / sales', 'x', 'n2', [1.52, 2.90, 4.02], 'Shared formula at each case\'s own growth and margins. Bear: 0.8 times the middle', 'ExitMultiple tab; data/processed/multiple_inputs.json; screen/frontier/multiples.md, section 8'),
        c('exit_eb10', 'Year-10 EV / EBITDA (not used)', 'x', 'x', [8, 14, 17], 'Not used since 26 December 2026'), c('exit_s10', 'Year-10 EV / sales', 'x', 'n2', [1.57, 3.18, 3.43], 'Same formula with FY36 growth and margins. It moves only the ten-year return', 'ExitMultiple tab; data/processed/multiple_inputs.json; screen/frontier/multiples.md, section 8'),
        c('div_ps', 'Dividends per share', '$', 'n2', 0, 'None'), c('w_dcf', 'Weight: DCF', '%', 'p', [0, .5, .5], 'Equal weight with the year-5 exit: the DCF carries the long view, the exit limits reliance on production that no one has ordered. Zero in the bear: the DCF there assumes ten years of small losses that nobody fixes, which is worth less than the cash. A board would sell'), c('w_exit', 'Weight: year-5 exit value', '%', 'p', .5, 'As above'), c('w_cust', 'Weight: sale value (bear only)', '%', 'p', [.5, 0, 0], 'Replaces the DCF in the bear'), c('bu_x', 'Sale value of the business at end FY28, EV / sales', 'x', 'n2', 1.04, 'Shared formula with the bear\'s FY28 growth and margins, times 0.8. The market paid roughly 1.1x at the April 2025 low (6.44 a share less net cash)', 'ExitMultiple tab; data/processed/multiple_inputs.json; screen/frontier/multiples.md, section 8'),
        c('ms0', 'Missile laser sensing, FY26 revenue', '$m', 'm', 36, 'RTX was 11% of revenue in Q3 and in nine months 2026 (26.0). Used as a stand-in for the missile programme. RTX also buys lasers for weapons, so this may be too high', S10Q), c('ms_q4', 'Missile laser sensing, Q4 26', '$m', 'm', 10, 'Newer sensing programmes "started to really ramp"', CALL3),
        c('od0', 'Other defence hardware, FY26 revenue', '$m', 'm', 77, 'Residual: defence products of 94.0 in nine months, less RTX 26.0, less about 17 of HELSI-2 amplifiers (US government direct sales less development revenue), plus Q4', S10Q), c('od_q4', 'Other defence hardware, Q4 26', '$m', 'm', [25, 27, 28], 'Guided products of 63 less about 24 commercial, 10 sensing and 2 amplifiers', PR3),
        c('jl_un', 'JLWS: unfunded part of the ceiling', '$m', 'm0', 583, '627 ceiling less 44 funded', JLWS), c('jl_fn', 'JLWS: funded part', '$m', 'm', 44, 'Initial award, 9 July 2026', JLWS),
        c('jl_ex', 'JLWS: probability-weighted share of unfunded options exercised', '%', 'p', [.15, .50, 1], 'The published plan could pay nLIGHT roughly 380 to 530 through FY31 including the funded 44, depending on whether it keeps 51% (its share of first money) or 74% (its share of the ceilings). The base books 53 to 75% of that (Programmes tab). Bear matches a programme that ends at prototypes. Bull exercises everything, which needs money beyond the plan', JBUD),
        c('por_pr', 'Probability of production after JLWS prototypes', '%', 'p', [0, .35, 1], 'Of three recent US laser weapon efforts (DE M-SHORAD, IFPC-HEL, E-HEL) one reached production. The bull is a success case, so it is certain there', EHEL), c('por_sh', 'nLIGHT revenue share of those systems', '%', 'p', [0, .5, .6], 'Two vendors; nLIGHT had 51% of initial JLWS money', JLWS)]
    qin = [('ph_defp', 'Share of annual revenue: Defence products', '%', 'p', [1, .24, .25, .25, .26, .235, .245, .255, .265], 'Starts near the Q4 26 rate: the CFO expects growth to continue into early 2027', 'Compare Hist_Q'), ('ph_dev', 'Share of annual revenue: Advanced development', '%', 'p', [1, .215, .24, .265, .28, .24, .25, .25, .26], 'JLWS ramps through 2027', CALL2),
           ('ph_comm', 'Share of annual revenue: Commercial', '%', 'p', [1, .25, .27, .24, .24, .24, .25, .255, .255], 'Delayed products ship in the first half of 2027', CALL3)]
    rows = ['Defence products: programme value x probability x timing',
        Row('ms_b', 'Missile laser sensing, full-year base', d='={ms_b<}*(1+{ms_g})', d0='={s.ms0}', agg=None), Row('ms_rev', 'Missile laser sensing (first column: Q4 26 only)', d='={ms_b}', d0='={s.ms_q4}', agg=None),
        Row('od_b', 'Other defence hardware, full-year base', d='={od_b<}*(1+{od_g})', d0='={s.od0}', agg=None), Row('od_rev', 'Other defence hardware (first column: Q4 26 only)', d='={od_b}', d0='={s.od_q4}', agg=None),
        Row('aw_rev', 'New production awards: market x win probability', d='={aw_m}*{aw_p}', agg=None),
        Row('jl_opt', 'JLWS options exercised: unfunded ceiling x probability x timing', d='={s.jl_un}*{s.jl_ex}*{jl_t}', agg=None), Row('jl_hw', 'JLWS options delivered as hardware', d='={jl_opt}*{jl_h}', agg=None),
        Row('por_rev', 'Production after prototypes: units x price x share x probability', d='={por_u}*{por_p}*{s.por_sh}*{s.por_pr}', agg=None),
        Row('rev_defp_d', 'Defence products revenue', d='={ms_rev}+{od_rev}+{he_a}+{aw_rev}+{jl_hw}+{por_rev}', ab='seg_defp', agg=None), Row('vc_defp', 'Defence products variable cost % (component and system mix)', '%', 'p', d='=(({ms_rev}+{od_rev}+{he_a}+{aw_rev})*{vc_dp}+({jl_hw}+{por_rev})*{vc_hw})/{rev_defp_d}', agg=None),
        'Advanced development: funded work, options, budget x share', Row('jl_fr', 'JLWS funded part', d='={s.jl_fn}*{jl_f}', agg=None), Row('jl_dv', 'JLWS options booked as development', d='={jl_opt}-{jl_hw}', agg=None), Row('core_rev', 'Other Pentagon laser development: budget x share', d='={bud}*{bud_s}', agg=None), Row('gd_rev', 'Golden Dome: money x probability x share', d='={gd}*{gd_p}*{gd_s}', agg=None),
        Row('rev_dev_d', 'Advanced development revenue', d='={jl_fr}+{jl_dv}+{core_rev}+{gd_rev}', ab='seg_dev', agg=None),
        'Commercial', Row('rev_comm_d', 'Commercial revenue', d='={cm_mf}+{cm_in}+{cm_cu}', ab='seg_comm', agg=None), Row('jl_tot', 'Memo: JLWS revenue', d='={jl_fr}+{jl_opt}', agg=None),
        Row('pgm', 'Memo: product gross margin after depreciation, before stock comp', '%', 'p', d='=1-({rev_defp_d}*{vc_defp}+{rev_comm_d}*{vc_cm}+{mf}+{s.dep_cogs}*{dep})/({rev_defp_d}+{rev_comm_d})', agg=None)]
    costs = [('defp', 'Defence products, variable', 'cogs', 'defp', 'vc_defp', None), ('comm', 'Commercial products, variable', 'cogs', 'comm', 'vc_cm', None), ('dev', 'Advanced development', 'cogs', 'dev', 'vc_dv', None), ('mf', 'Fixed manufacturing', 'cogs', None, None, 'mf'), ('rd', 'R&D', 'rnd', None, None, 'rd'), ('sg', 'SG&A', 'sga', None, None, 'sg'), ('one', 'Restructuring', 'other', None, None, 'oneoff')]
    e = lambda y, k='rev_avg': float(est[y][k]); FM = 'FMP financial-estimates, 2026-12-24'
    qs = sorted(H['Q'])[-4:]; T = lambda k: sum(H['Q'][x][k] for x in qs); ttm_eb = T('rev')-T('cogs')-T('rnd')-T('sga')+T('da')
    return dict(ticker='LASR', name='nLIGHT', cur='USD', gaap='US GAAP', ppy=4, stub=1, last_actual='2026-09-30', price=round(price, 2), price_date=date, price_src='StockAnalysis daily history, shared/data/raw/px_LASR.json',
        fy_label=lambda d: f'FY{d:%y}', segments=[('defp', 'Defence products'), ('dev', 'Defence development'), ('comm', 'Commercial (microfabrication, industrial)')], hist=H, sources=src,
        ppe_classes=[('core', 'All plant and equipment', 'declining')], debt=[('rev', 'Revolver (undrawn, 2027)')],
        globals=[('open_ppe_core', 'Opening PP&E', '$m', q['ppe'], 'm', 'Balance sheet 30 Sep 2026', S10Q), ('open_debt_rev', 'Opening debt: revolver', '$m', 0, 'm', '20.0 repaid in Q2 26; 40.0 available', S10Q)],
        scalars=scal, series=ser, qinputs=qin, driver_rows=rows, costs=costs,
        shares=dict(basic=[('Common shares, 4 Nov 2026 (cover page)', 58.234103, '2026-11-04', S10Q)],
            options=[('Options', .036, 2.75, S10Q), ('Unvested stock units', 1.009, 11.86, S10Q), ('Special 2025 performance units: all price goals met, vest Jan 2028 and Jan 2029', 2.157, 11.86, PROXY), ('2025 performance units at 200%', 1.002, 11.86, S10Q+' (0.501 at target)'), ('2024 performance units at 200%', 1.008, 11.86, S10Q+' (0.504 at target)')],
            notes=['The 11.86 "strike" on unvested awards is not a price anyone pays. It is the 61.4 of stock comp still to be charged on them, divided by 5.18m awards. This is the treasury stock method US GAAP uses. Without it the model would count these awards once as shares and again as cost.', 'Annual performance units pay on total return against the Russell 2000, 200% at or above the 75th percentile. LASR closed at 12.78 on 2024-04-01 and 11.67 on 2025-05-09, so both grants are far ahead at today\'s price. The 2024 grant is measured in March 2027. At my weighted value the 2025 grant would still be well above its 11.67 start, so I keep 200%. The 2022 and 2023 grants paid 200%.', 'Data sites that use 58.2m basic shares understate market value by about 8%.']),
        case_story={'Bear': 'JLWS builds two prototypes and stops, as DE M-SHORAD and IFPC-HEL did. Rival lasers win the lower-power production orders. Missile restocking peaks in 2028 and microfabrication turns down. Management cuts cost, but the company earns almost nothing after stock comp, and it is sold at the end of 2028 or trades near its cash plus one and a half times sales.',
            'Base': 'JLWS options are exercised about as far as the published budget allows. Missile sensing keeps growing. nLIGHT wins a fifth of new laser production orders, and there is a 35% chance of real production after the prototypes, starting in FY30.',
            'Bull': 'The Pentagon keeps its schedule. JLWS systems are fielded in 2028, every option is exercised, and a purchase programme follows from FY29. Golden Dome pays for high-power lasers, HADES wins nearly half of open US and allied orders, and missile sensing triples by 2031.'},
        val_note='DCF and year-5 exit weighted equally in base and bull; year-5 exit and sale value in the bear. Production revenue inside each case is already multiplied by a probability, so the base case is an expected path, not a single event.', verdict='Avoid at this price', custom_note='Sale of the business at end FY28 plus cash, discounted to today (used in Bear only)', custom_value=breakup, extra_tabs={'Programmes': programmes, 'SumOfParts': sotp, 'ExitMultiple': exitmult, 'NewShares': newshares},
        frontier=dict(title='laser weapons become standard kit', story='Every ship, air base and brigade carries a laser against drones and cruise missiles, as they carry radar today. Shots cost a few dollars, so armies stop trading missiles for drones. nLIGHT is the default laser inside the higher-power half of those weapons.',
            rev=3300, rev_why='Laser weapon systems market of about 20 billion a year in 2036: 45% lasers in a directed energy market of about 41 billion in 2035 (Meticulous Research 42.2, Future Market Insights 39.9), plus one year of growth. Laser content 37% of a system (Iron Beam: Elbit got 200 of about 536). nLIGHT supplies 40% of that content: 3.0 billion. Plus 0.3 billion of missile sensing and commercial lasers. MarketsandMarkets has laser weapons at only 4.5 billion in 2035, so this case needs the big number',
            margin=.22, margin_why='Judgment, after stock comp. Teledyne earns about 20%; volume lasers are components, not whole systems, so margin can go a little higher', mult=25, mult_why='Judgment: about 32x after-tax profit for a business still growing. Defence electronics names trade above that on this measure today, which I do not assume lasts',
            my_odds=.07, my_odds_why='Judgment, two steps. About one in four that lasers become standard kit within ten years: production orders finally came in 2026, but power, weather and dwell time still limit them. Then about 30% that nLIGHT holds 40% of the laser content: it has the high-power lead and none of the orders so far', shares=82, shares_why='Bull case has about 73m in FY36. I add about 9m for a second factory paid partly in shares and for a larger staff', notes=['For scale: 3.3 billion is about ten times today and about half of what Raytheon sold in one quarter of 2026 (6.95 billion).']),
        reverse=dict(m0=-.033, m0_why='Trailing operating loss of 18.9 less 8.4 of restructuring, on revenue of 317.7', s2c=3.5, s2c_why='Matches the base case: 3.6 of added revenue per unit of new plant and working capital between FY26 and FY36. Trailing revenue is 2.8 times plant plus working capital', margins=[.10, .14, .18, .22, .26], verdict=[
            'READING THIS TABLE. At an 18% operating margin, already better than most defence contractors, the whole company must grow about 22% a year for ten years, to about 2.3 billion.',
            'Is that plausible? About 0.2 billion of that could be missile sensing and commercial lasers, as in my base case. The other 2.1 billion must come from laser weapons. That is more than 40% of the market in the lowest forecast (about 4.9 billion in 2036) and about 10% of it in the widest one (about 23 billion). So the answer depends on how big the market gets.',
            'Has anyone done it? Of US companies with under 325 million of sales (2015 dollars), about 18% grew faster than 20% a year after inflation for ten years. For those with 325 to 700 million it was about 5%. Source: Credit Suisse, The Base Rate Book, 2016, Exhibit 4. nLIGHT sits in the first group. Few of them also reached an 18% margin.',
            'nLIGHT itself: defence revenue grew about 38% a year from FY23 to the last twelve months. The whole company grew about 3.5% a year from 2021, because it closed cutting and welding on purpose.',
            'My bull case grows about 20% a year, reaches a 19% margin and is worth more than the price. My base case grows about 8% a year.']),
        peers=market.peers(['AVAV', 'KTOS', 'KRMN', 'MRCY', 'DRS', 'IPGP', 'COHR', 'TDY', 'LHX', 'LMT', 'EOS']), comp_gp=round(T('rev')-T('cogs'), 0), comp_ebitda=round(ttm_eb, 1), comp_src='Reported last four quarters; EBITDA after stock comp, before restructuring',
        guidance=[('Revenue', 'Q4 FY26', 84, 90, None, '{rev@fq0}', 'm', 'At the midpoint. Company beat the top of its range in six of the last seven quarters, so upside of 2 to 4 is likely', PR3),
            ('Product revenue', 'Q4 FY26', 63, 63, None, '{rev_defp@fq0}+{rev_comm@fq0}', 'm', 'Company gave one figure, "approximately $63 million"', PR3), ('Development revenue', 'Q4 FY26', 24, 24, None, '{rev_dev@fq0}', 'm', 'As above', PR3),
            ('Gross margin', 'Q4 FY26', .30, .36, None, '{gp@fq0}/{rev@fq0}', 'p', 'Near the middle', PR3), ('Adjusted EBITDA (before restructuring)', 'Q4 FY26', 12, 18, None, '{ebitda_adj@fq0}+{other_opex@fq0}', 'm', 'Near the middle', PR3),
            ('Revenue', 'FY26', 320.5, 326.5, e(2026), '{rev@fy0}', 'm', 'Guidance is nine months reported plus the Q4 range', FM), ('Revenue', 'FY27', None, None, e(2027), '{rev@fy1}', 'm', 'Slightly above. I hold other defence hardware near its Q4 26 rate, so defence products grow about 20% even though HELSI-2 amplifiers end, and I count 12 of the 15 delayed', FM), ('Revenue', 'FY28', None, None, e(2028), '{rev@fy2}', 'm', 'Gap opens. JLWS is capped by the published budget in my model', FM), ('Revenue', 'FY29', None, None, e(2029), '{rev@fy3}', 'm', 'As above', FM), ('Revenue', 'FY30', None, None, e(2030), '{rev@fy4}', 'm', 'Consensus needs production orders by 2030 that no one has placed; I weight them by probability', FM),
            ('Adjusted EBITDA', 'FY26', 47.6, 53.6, e(2026, 'ebitda_avg'), '{ebitda_adj@fy0}+{other_opex@fy0}', 'm', 'Do not use the FMP series. It sits above the top of the guided range with one week left in the year. FMP net income also divides by a stale 50.9m shares', PR3+' ; '+FM), ('Adjusted EBITDA', 'FY27', None, None, e(2027, 'ebitda_avg'), '{ebitda_adj@fy1}+{other_opex@fy1}', 'm', 'FMP figure less its FY26 overshoot of about 12 is near 60, close to mine', FM), ('Adjusted EBITDA', 'FY30', None, None, e(2030, 'ebitda_avg'), '{ebitda_adj@fy4}', 'm', 'Same unreliable series, one EPS estimate', FM),
            *[('Earnings per share before stock comp', f'FY{y-2000}', None, None, float(est[y]['eps_avg']), '({ni@fy%d}+{sbc@fy%d}+{other_opex@fy%d})/{sh@fy%d}' % ((y-2026,)*4), 'n2', w, FM) for y, w in ((2026, 'Close. The EPS consensus fits company guidance; the EBITDA consensus does not. Use this row'), (2027, 'In line'), (2028, 'Lower revenue, see above. Four analysts'))]],
        unit_econ=[('Product segment gross margin (before stock comp; compare 45.1% in nine months 2026)', 'p', '{pgm}'), ('Development cash margin', 'p', '1-{vc_dv}'), ('Development share of revenue', 'p', '{rev_dev}/{rev}'), ('Defence share of revenue', 'p', '({rev_dev}+{rev_defp})/{rev}'), ('JLWS revenue ($m; first column Q4 only)', 'm', '{jl_tot}'), ('Fixed manufacturing, R&D and SG&A cash cost ($m; first column Q4 only)', 'm', '{mf}+{rd}+{sg}')],
        hist_kpis=[('k_pgm', 'Products segment gross margin (defence and commercial together, before stock comp)', 'p'), ('k_dgm', 'Development segment gross margin (before stock comp)', 'p'), ('k_def', 'Defence share of revenue', 'p'), ('k_gov', 'US government direct share of revenue', 'p'), ('k_bk', 'Funded backlog', 'm'), ('k_unf', 'Unfunded government contract value (not backlog)', 'm'), ('k_btb', 'Funded book-to-bill', 'n2')],
        summary_notes=['The JLWS contract is a $627M ceiling with $44M funded. The Programmes tab shows what each case books and what the budget could pay.', 'nLIGHT does not disclose defence product margin on its own: the 47% of Q3 2026 covers defence and commercial products together and included items that will not repeat.'])
