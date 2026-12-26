"""Infleqtion (INFQ) model configuration. All money in US$ millions. Sources: data/research.md, data/processed/facts.csv.
History is built by hand: the XBRL file mixes the shell company (Churchill Capital Corp X) with the operating company, so standard() cannot be used."""
import csv, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'shared/scripts'))
from modelkit import Row, CASES, L, F
import market
P = Path(__file__).parent/'data/processed'; BLUE = '0000FF'
EX = json.loads((P/'exit.json').read_text())      # sales multiples by the formula, share price path and the bear's share sale in 2031, all set by path.py
PX0 = dict(zip(('Bear', 'Base', 'Bull'), ([1, .6, .35, .22, .15, .10, .08, .07, .06, .05, .04], [1, .85, .60, .42, .32, .265, .28, .295, .31, .33, .345], [1, .85, .85, .90, .97, 1.03, 1.17, 1.33, 1.52, 1.72, 1.95])))      # price path typed before 26 December 2026. path.py bends it to the new 2031 price
FACT = {r['id']: r for r in csv.DictReader(open(P/'facts.csv'))}
fv = lambda k: float(FACT[k]['value'])
Q10 = 'https://www.sec.gov/Archives/edgar/data/2007825/000162828026074188/'
QT = Q10+'0001628280-26-074188.txt'
R2, R4 = Q10+'R2.htm', Q10+'R4.htm'
REL = 'https://www.sec.gov/Archives/edgar/data/0002007825/000162828026074184/infq-20260930xex991.htm'
FY25 = 'https://www.sec.gov/Archives/edgar/data/2007825/000119312526134690/d104197dex991.htm'
REST = 'https://www.sec.gov/Archives/edgar/data/2007825/000162828026057508/R8.htm'
XB = 'https://data.sec.gov/api/xbrl/companyfacts/CIK0002007825.json'
SA = 'https://stockanalysis.com/stocks/infq/financials/ (S&P data, secondary)'
NASA = 'https://www.usaspending.gov/award/CONT_AWD_80NSSC24CA177_8000_-NONE-_-NONE-'
CALL3 = 'https://stockanalysis.com/stocks/infq/transcripts/731528-q3-2026/ (secondary)'
ADAY = 'https://stockanalysis.com/stocks/infq/transcripts/560304-analyst-day-2026/ (secondary)'
QUDI = 'https://ir.infleqtion.com/news-events/press-releases/detail/215/infleqtion-uk-to-develop-deployable-quantum-radio-frequency-direction-finding-system'
PROQ = 'https://ir.infleqtion.com/news-events/press-releases/detail/221/uk-government-selects-infleqtion-to-advance-utility-scale-quantum-computing-as-part-of-flagship-proqure-programme'
COMM = 'https://ir.infleqtion.com/news-events/press-releases/detail/188/infleqtion-signs-letter-of-intent-with-the-u-s-department-of-commerce-for-100-million-to-accelerate-u-s-leadership-in-quantum-computing'
RYD = 'https://www.sec.gov/Archives/edgar/data/0002007825/000162828026080778/infq-20261222xexx991.htm'
VA = 'https://www.sec.gov/Archives/edgar/data/1824920/000119312526071562/R13.htm'
MCK = 'https://postquantum.com/industry-news/mckinsey-quantum-monitor-2026/ (secondary)'
MORD = 'https://www.mordorintelligence.com/industry-reports/quantum-sensors-market (secondary)'
QBTS = 'https://www.sec.gov/Archives/edgar/data/0001907982/000190798226000186/qbts-20260930.htm'
MA = 'https://ecgi.global/node/117 ("five percent of U.S. public firms acquired in a typical year")'
BASE = 'The Base Rate Book, Credit Suisse, 2016, Exhibit 4: https://josephnoko.com/wp-content/uploads/2024/04/The-Base-Rate-Book-Michael-Mauboussin.pdf'
JUDG = 'Judgment'
TAXW = 28.3          # payroll and income tax withheld on option exercises, not yet paid over

def history():
    # income statement: rev, cogs, rnd, sga, other operating items (impairment less grant income), interest and other, tax, net income reported
    IS = {'A': {'2023-12-31': (10.950, 6.514, 33.824, 27.746, -1.337, 3.031, 0, -52.766), '2024-12-31': (28.094, 21.008, 22.303, 27.287, 13.539-1.057, -.758, -.002, -55.742), '2025-12-31': (31.108, 19.728, 24.089, 25.343, -2.333, 3.491, 0, -32.228)},
          'Q': {'2024-12-31': (9.255, 4.168, 4.650, 7.131, .335-.264, -1.506, -.005, -8.266), '2025-03-31': (8.195, 4.652, 5.167, 5.784, -.624, .965, 0, -5.819), '2025-06-30': (5.277, 4.599, 5.311, 6.250, -.471, 1.226, 0, -9.186), '2025-09-30': (7.311, 3.611, 4.846, 5.989, -.436, .506, 0, -6.193),
                '2025-12-31': (10.325, 6.866, 8.765, 7.320, -.802, .794, 0, -11.030), '2026-03-31': (9.907, 7.372, 9.951, 26.320, -.705, 3.312, 0, -29.719), '2026-06-30': (13.538, 11.371, 12.675, 19.818, -.468, 5.163, 0, -24.695), '2026-09-30': (9.149, 10.270, 11.486, 22.031, -.159, 14.800, 0, -19.679)}}
    # cash flow: da, sbc, shares, cfo, capex, acq, equity issued, other financing, fx, change in cash, total investing
    CF = {'A': {'2023-12-31': (2.134, 3.543, 35.065, -47.332, 3.676, 0, 1.636, -7.484, -.342, -69.858, -16.336), '2024-12-31': (2.616, 3.741, 39.808, -32.467, 2.858, 5.696, 48.865, -.475, .451, 20.480, 4.106), '2025-12-31': (3.692, 3.056, 46.186, -24.145, 2.372, 0, 50.183, -9.431, .676, -36.248, -53.531)},
          'Q': {'2024-12-31': (.795, .975, 41.580, -2.884, .805, 0, 25.378, 0, .206, 21.895, -.805), '2025-03-31': (.701, 1.118, 14.738, -6.972, .408, 0, .371, -.713, .763, -6.959, -.408), '2025-06-30': (.854, .769, 15.587, -2.755, .690, 0, 49.635, 0, .424, 46.614, -.690), '2025-09-30': (.855, .773, 16.369, -6.217, .114, 0, .042, -4.140, -.864, -62.708, -51.529),
                '2025-12-31': (1.282, .396, 48.372, -8.201, 1.160, 0, .132, -4.575, .353, -13.195, -.904), '2026-03-31': (.948, 8.293, 118.162, -19.159, .312, 0, 525.156, 0, .048, 72.980, -433.065), '2026-06-30': (.980, 12.066, 219.744, 13.185, 1.390, 0, 3.958, 0, -.418, -24.455, -41.180), '2026-09-30': (1.096, 10.937, 225.170, -16.339, 5.197, 0, .892, -.786, -.041, -7.395, 8.879)}}
    # balance sheet: cash+securities, receivables+unbilled, inventory, current assets, PP&E, goodwill, total assets, payables+accrued, contract liabilities, current liabilities, total liabilities, withheld tax inside accrued
    BS = {'2023-12-31': (40.122, 3.361, 1.279, 48.518, 13.440, 9.315, 71.885, 3.083+2.356, 2.551, 9.086, 13.074, 0), '2024-12-31': (47.942, 7.591, 2.223, 60.951, 10.015, 9.315, 86.318, 10.639, 3.402, 16.727, 21.909, 0), '2025-12-31': (63.169, 12.180, 4.299, 72.527, 8.674, 9.315, 113.216, 14.567, 6.871, 22.985, 27.059, 0),
          '2025-09-30': (76.304, 8.321, 4.055, 95.603, 13.879, 9.315, 119.570, 10.955, 3.067, 18.880, 23.190, 0), '2026-03-31': (568.657, 11.926, 4.869, 464.876, 8.045, 9.315, 612.611, 13.521, 8.942, 23.551, 27.356, 0),
          '2026-06-30': (581.738, 9.024, 5.834, 500.349, 8.684, 9.315, 641.454, 49.956, 2.588, 53.546, 67.071, 27.0), '2026-09-30': (560.022, 12.757, 7.786, 506.980, 12.792, 9.315, 640.407, 50.552, 7.504, 58.557, 74.968, TAXW)}
    LT = {'2025-12-31': 17.157, '2026-03-31': 125.117, '2026-06-30': 104.780, '2026-09-30': 81.307}   # securities due after one year, part of the cash line
    # my split of revenue (gov, sens, comp): NOT reported. See the 'Split' tab for the method
    SEG = {'A': {'2024-12-31': (4.0, 14.7), '2025-12-31': (10.1, 11.5)}, 'Q': {'2024-12-31': (1.5, 4.7), '2025-03-31': (1.1, 4.4), '2025-06-30': (1.4, 2.1), '2025-09-30': (1.8, 3.1), '2025-12-31': (5.8, 1.9), '2026-03-31': (5.2, 2.2), '2026-06-30': (8.0, 2.2), '2026-09-30': (4.0, 2.25)}}
    RPO = {'2025-12-31': 23.6, '2026-03-31': 19.5, '2026-06-30': 22.5, '2026-09-30': 51.2}; GOV = {'2026-03-31': .85, '2026-06-30': .92, '2026-09-30': .89}
    H = {'A': {}, 'Q': {}}
    for fr in H:
        for e, x in IS[fr].items():
            o = dict(zip(('rev', 'cogs', 'rnd', 'sga', 'other_opex', 'int_inc', 'tax', 'ni_rep'), x)); o['int_exp'] = 0.0
            c = CF[fr][e]; o.update(dict(zip(('da', 'sbc', 'shares_wtd', 'cfo', 'capex', 'acq', 'equity_iss', 'cff_oth', 'fx', 'dcash_rep'), c))); o['cfi_oth'] = round(c[10]+c[4]+c[5], 3)
            if e in BS:
                b = BS[e]; o.update(cash=b[0], ar=b[1], inv=b[2], oca=round(b[3]-(b[0]-LT.get(e, 0))-b[1]-b[2], 3), ppe=b[4], intang=0.0, goodwill=b[5]); o['onca'] = round(b[6]-b[3]-b[4]-b[5]-LT.get(e, 0), 3)
                o.update(assets_rep=b[6], ap=round(b[7]-b[11], 3), cl=b[8], ocl=round(b[9]-b[7]-b[8]+b[11], 3), debt=0.0, oncl=round(b[10]-b[9], 3), equity=round(b[6]-b[10], 3))
            if e in SEG[fr]: g, s = SEG[fr][e]; o.update(seg_gov=g, seg_sens=s, seg_comp=round(o['rev']-g-s, 3))
            o['k_rpo'] = RPO.get(e); o['k_gov'] = {'A2024-12-31': .80, 'A2025-12-31': .81}.get(fr+e) if fr == 'A' else GOV.get(e)
            H[fr][e] = o
    src = []; add = lambda k, fr, e, v, tag, form, acc, d: src.append((k, fr, e, v, tag, form, acc, d))
    for fr in H:
        for e, o in H[fr].items():
            u, f, d = (SA, 'secondary', '2026-12-24') if e[:4] == '2023' or (fr == 'Q' and e == '2024-12-31') else (REST+' (revenue and cost as corrected); '+FY25, '10-Q and 8-K/A', '2026-08-18') if fr == 'A' else (XB, '10-Q', '2026-11-16')
            for k in ('rev', 'cogs', 'rnd', 'sga', 'other_opex', 'int_inc', 'ni_rep', 'da', 'sbc', 'cfo', 'capex', 'cash', 'ar', 'inv', 'ppe', 'assets_rep', 'ap', 'cl', 'equity'):
                if o.get(k) is not None: add(k, fr, e, o[k], 'US$ millions', f, u if not (e == '2025-09-30' and k in ('cash', 'ar', 'inv', 'ppe', 'assets_rep', 'ap', 'cl', 'equity')) else SA, d)
    for x in ['Plugs and choices in the history', 'FY2024, FY2025 and Q1 2026 use the figures as corrected on 18 August 2026. The December 2024 balance sheet is as first reported: the correction to equity (-1.978) was published without a line split.',
              'Q4 2024 and FY2023 are not in any filing I could open. They come from StockAnalysis (S&P data) and are as first reported. Q4 2024 carries none of the FY2024 correction (-0.742 of revenue).',
              'March and June 2025 balance sheets were never published on their own: only the shell company tagged those dates.',
              'PP&E at December 2023 and September 2025 includes leased buildings (secondary source gives one figure); later dates exclude them, and leases sit in other non-current assets.',
              'Withheld payroll tax (27.0 in June, 28.3 in September 2026) is moved from payables and accrued to other current liabilities, because it is a debt to the tax office and not working capital.',
              'March 2026 equity is as first reported (585.255); the later correction (583.389) was published without a full balance sheet.',
              'Interest and other in Q3 2026 includes a 9.742 paper gain on the Oratomic stake.', 'Revenue by business (government sensor research, clocks and sensors, computing) is MY ESTIMATE. The company reports one segment.']: add(x, '', '', '', '', 'note', '', '')
    for r in FACT.values(): add(r['description'], '', r['period_or_asof'], f"{r['value']} {r['unit']}", r['id'], r['type'], r['source_url'], '2026-12-24')
    return H, src

# ---------- company tabs
def split(m, ws):
    m.title('Split', 'How I split revenue into three businesses', 'The company reports one segment. This is my estimate, US$ millions. Blue = estimate or input.')
    m.head(ws, 4, ['Line', 'FY2024', 'FY2025', '9M 2025', '9M 2026', 'How I got it'])
    rows = [('NASA gravity sensor', 1.0, 6.9, 1.9, 14.8, 'The filing says NASA added 12.9 to nine-month revenue. About 22.7 of the 40.1 contract had been paid out and I estimate 17.5 was still to be booked at 30 September. The rest follows: 2 x first nine months of 2025 + Q4 2025 = about 8.7. Q4 is about 5.0, because service revenue jumped by that much'),
            ('Other government sensor research', 3.0, 3.2, 2.4, 2.4, 'Judgment, about 0.8 a quarter'),
            ('Computers, computing research and software', 9.4, 9.5, 6.9, 8.7, 'Company says two thirds sensing, one third computing historically, and that 2026 is similar. I use 30% to 33%, and 27% for nine months of 2026 because NASA was so large'),
            ('Clocks and other sensors (what is left)', None, None, None, None, 'Total less the three lines above. Includes the 10.9 Army clock contract that ended in September 2026')]
    tot = (28.094, 31.108, 20.783, 32.594)
    for i, (lab, *v, why) in enumerate(rows):
        r = 5+i; m.put(ws, r, 1, lab)
        for j, x in enumerate(v): m.put(ws, r, 2+j, x if x is not None else f'={L(2+j)}9-SUM({L(2+j)}5:{L(2+j)}7)', 'm', '0000FF' if x is not None else None)
        m.put(ws, r, 6, why, wrap=True)
    m.put(ws, 9, 1, 'Total revenue (reported)', bold=True)
    for j, x in enumerate(tot): m.put(ws, 9, 2+j, x, 'm', '0000FF', bold=True)
    m.put(ws, 9, 6, R4)
    m.put(ws, 10, 1, 'Sensing share, all kinds')
    for j in range(4): m.put(ws, 10, 2+j, f'=1-{L(2+j)}7/{L(2+j)}9', 'p')
    m.put(ws, 11, 1, 'Growth without NASA, nine months'); m.put(ws, 11, 5, '=(E9-E5)/(D9-D5)-1', 'p')
    ws.column_dimensions['A'].width = 46; ws.column_dimensions['F'].width = 120
    for c in 'BCDE': ws.column_dimensions[c].width = 12

def contracts(m, ws):
    m.title('Contracts', 'Contracts won and ended, and how much of 2027 is already signed', 'US$ millions. A list from filings, award records and releases. Values in dollars at the rate used in the source.')
    m.head(ws, 4, ['Contract', 'Business', 'Value', 'Start', 'End', 'State', 'What the model does', 'Source'])
    C = [('NASA quantum gravity sensor', 'Government research', 40.118, 'Jul 2024', '30 Dec 2027', 'Running. 22.7 paid out', 'I assume 17.5 left: 4.2 in Q4 2026 and 13.3 in 2027, then zero', NASA),
         ('NASA options not yet used', 'Government research', 12.778, '', '', 'Open', 'A share is used in 2027 and 2028: 25% bear, 60% base, all in bull', NASA),
         ('UK QuDiFi, radio direction finder', 'Government research', 12.0, 'Oct 2026', 'Not stated', 'Won after quarter end', 'Spread to 2029', QUDI),
         ('Army rack clocks', 'Clocks and sensors', 10.9, 'Sep 2024', '28 Sep 2026', 'ENDED, no follow-on found', 'Zero from Q4 2026', 'USAspending search, data/research.md'),
         ('Air Force Tiqker', 'Clocks and sensors', 1.9, '', '30 Oct 2026', 'ENDED', 'Tail in Q4 2026', 'USAspending search, data/research.md'),
         ('Navy N6833526C0102', 'Clocks and sensors', 1.0, 'Feb 2026', '15 Feb 2028', 'Running', 'Small contracts line', 'USAspending search, data/research.md'),
         ('NIST optical clocks for official US time', 'Clocks and sensors', .41875, 'Sep 2026', '12 Feb 2027', 'Running', 'About two clocks at the stated price', 'USAspending search, data/research.md'),
         ('Illinois computer (IQMP)', 'Computing', 10.0, 'Q3 2026', 'End 2027', 'Running. Value from the chief executive, not a filing', 'Base slips 2.2 into 2028', CALL3),
         ('UK ProQure Phase 1, 1,000 qubits', 'Computing', 18.2, 'Dec 2026', 'Not stated', 'Won after quarter end', 'Spread to 2029. Partners take a share', PROQ),
         ('ARPA-E ENCODE', 'Computing', 5.3, 'Jan 2026', '', 'Running', 'Research and software line', QT), ('DARPA HARQ', 'Computing', 2.0, 'Feb 2026', '', 'Running', 'Research and software line', QT)]
    for i, x in enumerate(C):
        for j, v in enumerate(x): m.put(ws, 5+i, 1+j, v, 'm' if j == 2 else None, '0000FF' if j == 2 else None)
    r = 5+len(C)+1; m.sec(ws, r, 'Is 2027 already in the bag?', 8); m.head(ws, r+1, ['', *CASES])
    lines = [('Signed at 30 September and due in 2027 (filing)', lambda n: 36.1), ('QuDiFi and ProQure, signed later: 2027 part in the model', lambda n: f"={m.ref(n,'qd','fy',1)}+{m.ref(n,'pq','fy',1)}"), ('Revenue in 2027 in the model', lambda n: f"={m.ref(n,'rev','fy',1)}"), ('Covered by signed work', None), ('Still to be won and delivered inside 2027', None)]
    for i, (lab, f) in enumerate(lines):
        rr = r+2+i; m.put(ws, rr, 1, lab)
        for j, n in enumerate(CASES):
            c = L(2+j); v = f(n) if f else (f'=({c}{r+2}+{c}{r+3})/{c}{r+4}' if i == 3 else f'={c}{r+4}-{c}{r+2}-{c}{r+3}'); m.put(ws, rr, 2+j, v, 'p' if i == 3 else 'm')
    r += 9; m.sec(ws, r, 'Signed work at 30 September: what I can name and what I cannot', 8); r1 = r+1
    for i, (lab, v) in enumerate([('NASA, my estimate of what is left', 17.5), ('Illinois computer, all of it', 10.0), ('ENCODE, all of it (some is already booked)', 5.3), ('HARQ, all of it', 2.0), ('Navy and NIST', 1.41875)]): m.put(ws, r1+i, 1, lab); m.put(ws, r1+i, 2, v, 'm', '0000FF')
    m.put(ws, r1+5, 1, 'Signed work in the filing'); m.put(ws, r1+5, 2, 51.2, 'm', '0000FF'); m.put(ws, r1+6, 1, 'UNKNOWN: signed work I cannot match to a contract', bold=True); m.put(ws, r1+6, 2, f'=B{r1+5}-SUM(B{r1}:B{r1+4})', 'm', bold=True)
    m.put(ws, r1+7, 1, 'Either more of NASA is left than I think, or there are contracts I have not found. Only 4.2 of the 51.2 is due after 2027, so it does not fill the gap in 2028.', italic=True)
    m.checks.append(('NASA contracted revenue in the base case sums to my estimate of what was left at 30 September', f"=ABS({m.ref('Base','nasa_c','fy',0)}+{m.ref('Base','nasa_c','fy',1)}-{fv('infq_nasa_remaining')})<0.05"))
    for a, w in zip('ABCDEFGH', (56, 22, 12, 12, 14, 44, 56, 70)): ws.column_dimensions[a].width = w

def two(m, ws):
    m.title('TwoBusinesses', 'The sensor business has customers now; the computer business is a long shot', 'US$ millions. Selling and administration, fixed production cost and stock pay are shared by my judgment: half each.')
    r = 3
    for n in CASES:
        r += 1; m.head(ws, r, [f'{n} case', *m.fyl[1:]])
        def line(lab, f, fmt='m0', bold=False):
            nonlocal r; r += 1; m.put(ws, r, 1, lab, bold=bold)
            for y in range(1, m.Y): m.put(ws, r, 1+y, f(y, L(1+y)), fmt, bold=bold)
        g = lambda k, y: m.ref(n, k, 'fy', y)
        line('Sensors: revenue (clocks, sensors, government sensor research)', lambda y, C: f"={g('rev_sens',y)}+{g('rev_gov',y)}"); a = r
        line('Sensors: gross profit before shared cost', lambda y, C: f"={C}{a}-{g('c_sens',y)}-{g('c_gov',y)}")
        line('Sensors: profit after own R&D and half of shared cost', lambda y, C: f"={C}{r-1}-{g('rd_s',y)}-0.5*({g('sg',y)}+{g('fx',y)}+{g('sbc',y)})", bold=True)
        line('Computers: revenue', lambda y, C: f"={g('rev_comp',y)}"); b = r
        line('Computers: gross profit before shared cost', lambda y, C: f"={C}{b}-{g('c_comp',y)}")
        line('Computers: profit after own R&D and half of shared cost', lambda y, C: f"={C}{r-1}-{g('rd_c',y)}-0.5*({g('sg',y)}+{g('fx',y)}+{g('sbc',y)})", bold=True); r += 1
    ws.column_dimensions['A'].width = 66
    for j in range(2, 13): ws.column_dimensions[L(j)].width = 11

def rule_x(m, n, y, fac=1, ind='1'):
    """The project's formula (shared/scripts/fair_multiple.py) as a live cell: what past companies with this growth and these margins sold for, over sales. ind = cell with the industry factor"""
    x = lambda k, i: m.ref(n, k, 'fy', i); g = lambda i: f"MIN(0.6,MAX(-0.2,{x('rev',i)}/{x('rev',i-1)}-1))"; y2 = min(y+1, m.Y-1)
    return f"={fac}*MIN(12,{ind}*MIN(12,1.55*EXP(2.4*({g(y)}+2*{g(y2)})/3+1.5*(MIN(0.7,MAX(0.2,{x('gp',y)}/{x('rev',y)}))-0.2)+1.75*MIN(0.3,MAX(0,{x('ebit',y)}/{x('rev',y)})))))"
def industry(m, ws, r):
    """The industry ratio: every company of the same business that this model named before 26 December 2026, none left out. Returns the cell with the factor"""
    X = list(csv.reader((P/'industry_peers.csv').open()))[1:]; a, b = r+1, r+len(X); c = lambda v, lo, hi: f'MIN({hi},MAX({lo},{v}))'
    m.head(ws, r, ['Industry ratio: all companies of the same business that I had named before', 'EV / sales', 'Growth, last 12 months', 'Growth, forecast', 'Gross margin', 'Operating margin', 'Formula', 'Price over formula'])
    for q, x in enumerate(X, a):
        m.put(ws, q, 1, x[0]); [m.put(ws, q, 2+i, float(v), 'n2' if i == 0 else 'p', BLUE) for i, v in enumerate(x[1:6])]
        m.put(ws, q, 7, f"=MIN(12,1.55*EXP(2.4*({c(f'C{q}',-.2,.6)}+2*{c(f'D{q}',-.2,.6)})/3+1.5*({c(f'E{q}',.2,.7)}-0.2)+1.75*{c(f'F{q}',0,.3)}))", 'n2'); m.put(ws, q, 8, f'={c(f"B{q}",.2,40)}/G{q}', 'n2')
    m.put(ws, b+1, 1, 'Middle ratio'); m.put(ws, b+1, 8, f'=MEDIAN(H{a}:H{b})', 'n2', bold=True); m.put(ws, b+2, 1, 'Factor: the ratio, held to 0.5 to 2, to the power one third'); m.put(ws, b+2, 8, f'={c(f"H{b+1}",.5,2)}^(1/3)', 'n2', bold=True)
    m.put(ws, b+3, 1, 'StockAnalysis, 24 to 26 December 2026, links and dates in data/processed/industry_peers.csv. On the past record a third of such a gap lasted five years. The evidence is thin: seven industry groups, and a gain in accuracy of about 1%.'); return f'$H${b+2}'
def multiples(m, ws):
    m.title('Multiples', 'What a buyer pays in 2031 and 2036', 'Enterprise value / sales by the project formula: what past US companies with the same growth and margins sold for. path.py sets the numbers on Inputs.')
    ind = industry(m, ws, 11); m.head(ws, 4, ['Growth, gross margin, operating margin after stock pay, and the industry ratio below', '2031, formula', '2031, used', '2036, formula', '2036, used', 'My own peers, 2031 (test only)'])
    for i, (n, fac) in enumerate((('Bear', .5), ('Base', 1), ('Bull', 1))):
        q = 5+i; m.put(ws, q, 1, n+(': half of the middle, because it loses money today on sales under $100M' if i == 0 else ': the middle')); [m.put(ws, q, c, rule_x(m, n, y, fac, ind), 'n2') for c, y in ((2, 5), (4, 10))]
        [m.put(ws, q, c, f"={n}!$D${m.sr[k]}", 'n2', bold=True) for c, k in ((3, 'exit_s5'), (5, 'exit_s10'))]; m.put(ws, q, 6, f'=SumOfParts!{L(2+i)}{m.blend}', 'n2')
    m.put(ws, 8, 1, 'Fitted on 1,864 past prices, 2013 to 2025. It explains about a third of the spread. Every case still loses money in 2031, where half of the past companies sold between 0.61 and 1.63 times the middle. So the band is at its widest here.')
    m.checks.append(('Multiples: the formula gives the multiples used', '=MAX('+','.join(f'ABS(Multiples!{a}{q}-Multiples!{b}{q})' for q in (5, 6, 7) for a, b in (('B', 'C'), ('D', 'E')))+')<0.011'))
    ws.column_dimensions['A'].width = 88
    for c in 'BCDEFGH': ws.column_dimensions[c].width = 15

def sotp(m, ws):
    m.title('SumOfParts', 'What are you paying for the computer business?', 'Two views. First, today at prices buyers have paid or paper values. Second, the year-5 multiple by business, which is now only a test: the formula on Multiples sets the number. Both have zero weight.')
    m.head(ws, 4, ['Today', 'Low', 'Middle', 'High', 'Why'])
    q = lambda k: m.ref('Base', k, 'fy', 1); sh = m.named['sh_fd']
    rows = [('Clocks and sensors: revenue in 2027, base', [f"={q('rev_sens')}"]*3, 'm', ''),
            ('   times EV / sales', [2.3, 5.2, 15], 'x', 'Middle: IonQ paid 181.5 for Vector Atomic, 5.2 times its first-quarter sales (8.7) times four. One quarter is thin evidence. Its federal contracts since 2019 average about 12 a year, which would make the price 15 times: that is the high case. Frequency Electronics, a profitable clock maker, trades at 13.2 times. Low: IonQ paid in shares at about 70; at 31.24 they are worth 81, or 2.3 times. Nobody agreed to that price'),
            ('Government sensor research: revenue in 2027, base', [f"={q('rev_gov')}"]*3, 'm', ''), ('   times EV / sales', [.5, 1.0, 2.0], 'x', 'Funded research at about 33% margin before shared cost, half of it a contract that ends in December 2027'),
            ('Computer business', [0, 500, 1000], 'm0', 'Judgment from private and public marks. Atom Computing 714 (Sacra, secondary); QuEra 750 to 1,000, unconfirmed; Pasqal 1,330 enterprise value. All three are ahead of Infleqtion on error correction, on DARPA status or on installed systems, so the middle is a cut to the lowest mark. Buyers paid 535 net for Quantum Circuits and 1,581 for Oxford Ionics, both almost without sales (Sale tab). Low is zero: no profit is in sight'),
            ('Net cash after the tax debt, and the Oratomic stake', [f"={m.ref('Base','cash','aq',m.ppy-1)}-{TAXW}+{m.val('Base','oth')}"]*3, 'm0', 'Balance sheet at 30 September')]
    r = 4
    for lab, vs, f, why in rows:
        r += 1; m.put(ws, r, 1, lab); [m.put(ws, r, 2+j, v, f, None if isinstance(v, str) else '0000FF') for j, v in enumerate(vs)]; m.put(ws, r, 5, why, wrap=True)
    r += 1; m.put(ws, r, 1, 'Value per share', bold=True)
    for j in range(3): c = L(2+j); m.put(ws, r, 2+j, f'=({c}5*{c}6+{c}7*{c}8+{c}9+{c}10)/{sh}', 'px', bold=True)
    m.sp = r; r += 1; m.put(ws, r, 1, 'Computer business implied by today\'s price')
    for j in range(3): c = L(2+j); m.put(ws, r, 2+j, f'={m.named["mktcap"]}-{c}5*{c}6-{c}7*{c}8-{c}10', 'm0')
    m.put(ws, r, 5, 'Today\'s market value less the sensor business and the cash', wrap=True); r += 1
    m.put(ws, r, 1, '   as a multiple of its 2027 revenue, base')
    for j in range(3): m.put(ws, r, 2+j, f"={L(2+j)}{r-1}/{q('rev_comp')}", 'x')
    r += 1; m.put(ws, r, 1, 'This view counts none of the cash still to be burned. My cash flow model does, which is most of the gap.', italic=True)
    r += 2; m.head(ws, r, [f'Year-5 multiple by business ({m.fyl[5]})', *CASES, 'Why']); r0 = r
    for lab, k, v, why in [('Clocks and sensors', 'rev_sens', (1.5, 4, 7), 'Base: below Teledyne today (5.0 times) and the 5.2 times IonQ paid, because this business still loses money in 2031. Frequency Electronics at 13.2 times shows what a proven clock maker can fetch'), ('Government sensor research', 'rev_gov', (.7, 1, 2), 'Contract research'), ('Computers', 'rev_comp', (1, 5, 10), 'Judgment. IonQ trades at 17 times next year\'s sales today, in a hot market, growing faster than this. By 2031 the sector has shown whether it earns money')]:
        r += 1; m.put(ws, r, 1, lab); [m.put(ws, r, 2+j, x, 'x', '0000FF') for j, x in enumerate(v)]; m.put(ws, r, 5, why, wrap=True)
    r += 1; m.put(ws, r, 1, 'Blend, weighted by revenue', bold=True)
    for j, n in enumerate(CASES):
        g = lambda k: m.ref(n, k, 'fy', 5); c = L(2+j); m.put(ws, r, 2+j, f"=({c}{r0+1}*{g('rev_sens')}+{c}{r0+2}*{g('rev_gov')}+{c}{r0+3}*{g('rev_comp')})/{g('rev')}", 'x', bold=True)
        m.blend = r
    ws.column_dimensions['A'].width = 62; ws.column_dimensions['E'].width = 120
    for c in 'BCD': ws.column_dimensions[c].width = 13

def mkt(m, ws):
    m.title('MarketCheck', 'Does the forecast fit the market?', 'Market sizes are forecasts by consultants, not facts. Company revenue is from the model.'); m.head(ws, 4, ['Line', *CASES, 'Source or note'])
    r = 4
    def row(lab, f, fmt, why=''):
        nonlocal r; r += 1; m.put(ws, r, 1, lab)
        for j, n in enumerate(CASES): v = f(n, L(2+j)); m.put(ws, r, 2+j, v, fmt, None if isinstance(v, str) else '0000FF')
        m.put(ws, r, 5, why, wrap=True); return r
    a = row('Clock revenue in 2031', lambda n, C: f"={m.ref(n,'tk_rev','fy',5)}", 'm'); b = row('Optical, atomic and quantum clock market in 2031', lambda n, C: 550, 'm0', MORD+': sensors 1,570 in 2031, clocks 36%'); row('Share', lambda n, C: f'={C}{a}/{C}{b}', 'p')
    a = row('All sensor revenue in 2035', lambda n, C: f"={m.ref(n,'rev_sens','fy',9)}+{m.ref(n,'rev_gov','fy',9)}", 'm'); b = row('Quantum sensing market in 2035, upper figure', lambda n, C: 10000, 'm0', 'McKinsey as quoted by the company: '+RYD); row('Share', lambda n, C: f'={C}{a}/{C}{b}', 'p')
    a = row('Computer revenue in 2035', lambda n, C: f"={m.ref(n,'rev_comp','fy',9)}", 'm'); b = row('Quantum computing market in 2035, middle of the range', lambda n, C: 57000, 'm0', MCK+': 43,000 to 71,000. Every listed quantum company together sold about 0.5bn in the last twelve months, most of it IonQ\'s bought businesses'); row('Share', lambda n, C: f'={C}{a}/{C}{b}', '0.00%')
    row('Ten-year revenue growth a year, from the last twelve months', lambda n, C: f"=({m.ref(n,'rev','fy',10)}/{m.ref(n,'ttm','aq',m.ppy-1)})^(1/10)-1", 'p', 'How often it happened: of US companies starting under 325 of sales (2015 dollars), 18% grew faster than 20% a year after inflation for ten years, 12% faster than 25%, 8% faster than 30%, 5% faster than 35% and 2% faster than 45%. Survivors only. '+BASE)
    ws.column_dimensions['A'].width = 60; ws.column_dimensions['E'].width = 120
    for c in 'BCD': ws.column_dimensions[c].width = 13

def whatif(m, ws):
    m.title('WhatIf', 'What one change does to the value per share', 'STATIC: each line is a full rebuild run on 26 December 2026 at a price of 9.11 (companies/INFQ/sensitivity.py). A refresh does not update it. The sales multiple follows the formula at the new growth and margins, unless the line sets it.')
    m.head(ws, 4, ['One change at a time', *CASES, 'Weighted', 'Fair value with the big idea', 'Top of the start-buying range'])
    for i, x in enumerate(json.loads((P/'reruns.json').read_text()) if (P/'reruns.json').exists() else []):
        for j, v in enumerate(x): m.put(ws, 5+i, 1+j, v, 'px' if j else None)
    ws.column_dimensions['A'].width = 96
    for c in 'BCDEFG': ws.column_dimensions[c].width = 13

def sale_f(m, n='', lead='$D$'):
    """A buyer pays a price for the business plus the cash left at the end of FY28, less closing costs. Discounted to today."""
    q = f'{n}!' if n else ''; c = L(m.col['fy', 2]); x = lambda k: f"{q}{c}{m.pos[k] if not n else m.R[k]}"; sc = lambda k: f'{q}$D${m.sr[k]}'
    return f"MAX(0.01,({sc('sale_v')}-{sc('sale_c')}+{x('cash')}+{sc('other_claims')})/{x('sh')})/(1+{sc('wacc')})^(({q}{c}$5-{m.G['valdate']})/365)"
def breakup_f(m, n=''):
    """Bear floor: computing is closed, the sensor unit is sold and the cash is handed back at the end of FY30."""
    q = f'{n}!' if n else ''; c = L(m.col['fy', 4]); x = lambda k: f"{q}{c}{m.pos[k] if not n else m.R[k]}"; sc = lambda k: f'{q}$D${m.sr[k]}'
    return f"MAX(0.01,({sc('bu_s')}*{x('rev_sens')}+{sc('bu_g')}*{x('rev_gov')}+{x('cash')}-{sc('bu_c')}+{sc('other_claims')})/{x('sh')})/(1+{sc('wacc')})^(({q}{c}$5-{m.G['valdate']})/365)"
def sale_or_breakup(m, si):
    sc = lambda k: f'$D${m.sr[k]}'
    return f"=({sc('sale_p')}*{sale_f(m)}+{sc('w_exit')}*{breakup_f(m)})/{sc('w_cust')}" if si == 0 else f"={sc('sale_p')}*{sale_f(m)}/MAX(0.0001,{sc('w_cust')})"

def sale_tab(m, ws):
    m.title('Sale', 'What if a larger company buys it?', 'US$ millions unless stated. Deal values from the buyers\' filings. Today\'s value uses the buyers\' share prices on 24 December 2026: IonQ 31.24, D-Wave 9.18.')
    m.head(ws, 4, ['Deal', 'Closed', 'Price at signing', 'of which cash', 'Shares issued (m)', 'Buyer price today', 'Cash in the target', 'Net price at signing', 'Net price at today\'s share prices', 'Sales at the time', 'Source'])
    D_ = [('Oxford Ionics, by IonQ (trapped-ion computers)', 'Sep 2025', 1589.7, 10.0, 25.372150, 31.24, 8.722, 'Not material', VA), ('Quantum Circuits, by D-Wave (superconducting computers)', 'Jan 2026', 538.508, 256.030, 10.430444, 9.18, 3.209, '1.3 of revenue and 25.4 of losses in the first eight months', QBTS),
          ('Lightsynq, by IonQ (quantum networking)', 'May 2025', 306.2, .1, 6.185119, 31.24, 16.854, 'Not material', VA), ('Vector Atomic, by IonQ (clocks and sensors)', 'Oct 2025', 181.479, 0, 2.607452, 31.24, 13.637, '8.7 in the first quarter', VA)]
    for i, (n, d, tot, cash, sh, px, tc, rv, s) in enumerate(D_):
        r = 5+i
        for j, (v, f) in enumerate([(n, None), (d, None), (tot, 'm'), (cash, 'm'), (sh, 'n2'), (px, 'px'), (tc, 'm'), (f'=C{r}-G{r}', 'm0'), (f'=D{r}+E{r}*F{r}-G{r}', 'm0'), (rv, None), (s, None)]): m.put(ws, r, 1+j, v, f, '0000FF' if isinstance(v, (int, float)) else None)
    m.put(ws, 9, 1, 'Middle of the four', bold=True); m.put(ws, 9, 8, '=MEDIAN(H5:H8)', 'm0', bold=True); m.put(ws, 9, 9, '=MEDIAN(I5:I8)', 'm0', bold=True)
    m.put(ws, 10, 1, 'These companies had little cash, so the price was for technology and people. IonQ paid almost only in shares. Those paid for Oxford Ionics and Vector Atomic have since lost about half their value or more. Share awards taken over are left out of the last column but one.', italic=True)
    m.head(ws, 12, ['Value per share today', *CASES, 'Note']); r = 12
    for lab, f, fmt, why in [('Chance of a sale by 2031', lambda n: f"={n}!$D${m.sr['sale_p']}", 'p', 'About 5% of US listed companies a year: '+MA), ('Price for the business', lambda n: f"={n}!$D${m.sr['sale_v']}", 'm0', ''), ('Cash left at the end of FY28', lambda n: f"={m.ref(n,'cash','fy',2)}", 'm0', 'Not today\'s cash: two more years of losses come off first'), ('Diluted shares at the end of FY28 (m)', lambda n: f"={m.ref(n,'sh','fy',2)}", 'm', ''),
                             ('Sale of the whole company, value today', lambda n: '='+sale_f(m, n), 'px', 'Not used in the bull case'), ('Break-up at the end of FY30, value today', lambda n: '='+breakup_f(m, n), 'px', 'Used in the bear case only, and only when the company is not sold'), ('Scenario value without any sale', lambda n: f"=({n}!{m.A[n]['val']}-{n}!$D${m.sr['sale_p']}*{sale_f(m, n)})/(1-{n}!$D${m.sr['sale_p']})", 'px', ''), ('Scenario value as used', lambda n: f"={n}!{m.A[n]['val']}", 'px', '')]:
        r += 1; m.put(ws, r, 1, lab); [m.put(ws, r, 2+j, f(n), fmt) for j, n in enumerate(CASES)]; m.put(ws, r, 5, why)
    m.checks.append(('Sale: weights in base and bear leave exactly the odds of a sale', '=AND('+','.join(f"ABS({n}!$D${m.sr['w_dcf']}+{n}!$D${m.sr['w_exit']}+{n}!$D${m.sr['w_cust']}-1)<0.0001" for n in CASES)+f",ABS(Base!$D${m.sr['w_cust']}-Base!$D${m.sr['sale_p']})<0.0001,ABS(Bear!$D${m.sr['w_cust']}-Bear!$D${m.sr['sale_p']}-Bear!$D${m.sr['w_exit']})<0.0001)"))
    ws.column_dimensions['A'].width = 62; ws.column_dimensions['J'].width = 46; ws.column_dimensions['K'].width = 60
    for c in 'BCDEFGHI': ws.column_dimensions[c].width = 15
    # The engine's enterprise value uses all cash. Take off the tax owed, and recount options at each BuyZone price
    old, N_ = m.buyzone, m.named
    def bz():
        a = m.P2['ev'].replace('$', ''); s = m.wb['ReverseDCF']; s[a].value = f"{s[a].value}+Base!$D${m.sr['tax_pay']}"
        s[a.replace('B', 'C')].value = 'Diluted market value less net cash (after deals and after the withheld tax still to be paid)'
        old(); z = m.sheets['BuyZone']
        for k in ('today', 'at_hi', 'at_mid', 'at_more'):
            q = f"B{m.zone[k]}"; z[f"C{m.zone[k]}"].value = f"=({q}*({N_['sh_basic']}+{N_['sh_deal']}+SUMPRODUCT(({q}>{N_['opt_k']})*{N_['opt_n']}*(1-{N_['opt_k']}/{q})))-({N_['mktcap']}-ReverseDCF!{m.P2['ev']}))/ReverseDCF!{m.P2['r0']}"
    m.buyzone = bz

def config():
    H, src = history(); q = H['Q']['2026-09-30']; date, price = market.close('INFQ')
    est = {int(r['year']): r for r in csv.DictReader(l for l in open(P.parent/'raw/fmp_estimates.csv') if not l.startswith('#'))}
    B = lambda be, ba, bu: {'Bear': be, 'Base': ba, 'Bull': bu}; ser = []
    def s(k, lab, u, f, v, why, source=JUDG, *seed): ser.append((k, lab, u, f, v, why, source, *seed))
    # ---- clocks and sensors
    s('tk_n', 'Optical clocks sold (Tiqker and later models)', '#', 'm0', B([3, 10, 14, 18, 23, 28, 33, 38, 43, 48, 53], [3, 14, 28, 55, 95, 150, 215, 290, 370, 445, 515], [3, 20, 55, 130, 250, 420, 640, 900, 1190, 1480, 1750]),
      ['Laboratories and a few test fields only. The Army buys the rival clock, which still has a live contract', 'No volume is disclosed. Off-the-shelf sales of all kinds were 3.0 in nine months, so today is at most about 15 clocks a year. Doubles a year to 2029 from that tiny start if a defence buyer fields the clock, then slows. 515 a year in 2036 is a small instrument business', 'Portable clock order from a defence programme such as Farseer (up to 200 in total) in 2027, then use in data centres, ships and aircraft. In 2036 one clock line sells about five a day'], QT+' ; '+ADAY)
    s('tk_p', 'Price per clock', '$m', 'n3', B([.225, .22, .215, .21, .205, .20, .20, .20, .20, .20, .20], [.225, .22, .21, .195, .18, .165, .155, .146, .138, .132, .128], [.225, .22, .20, .175, .155, .14, .13, .122, .116, .112, .11]),
      ['Little volume, so little price fall', 'Chief executive: about 225,000 today, goal near 100,000. A caesium clock costs more than 70,000 and a hydrogen maser about 200,000, so volume needs the price to fall by half', 'Falls faster because volume comes sooner'], ADAY)
    s('sp', 'Other sensors and parts (radio receivers, motion sensors, lasers, atom cells)', '$m', 'm', B([1.0, 4, 4.5, 5, 6, 7, 8, 9, 10, 11, 12], [1.0, 5, 7, 10, 15, 21, 29, 38, 47, 55, 62], [1.1, 6, 10, 18, 30, 46, 66, 90, 115, 140, 162]),
      ['Laboratory customers', 'Point-in-time sales ran at about 4 a year. Radio receivers become a product after the UK direction finder is proven in 2028 to 2029', 'Radio receivers and motion sensors are designed into aircraft and ships'], QT)
    s('ct', 'Small sensor contracts already running', '$m', 'm', [.9, 1.4, .3]+[0]*8, 'Air Force clock work ended in October 2026, the Navy contract ends in February 2028. The 10.9 Army contract ended on 28 September 2026 and is zero here', 'USAspending search, data/research.md')
    s('ar_v', 'New defence clock and sensor orders, if won', '$m', 'm', [0, 4, 12, 18, 22, 24, 25, 26, 27, 28, 29], 'About twice the ended Army contract (10.9 over two years) by 2028. Vector Atomic has 82 of federal contracts since 2019 and AOSense 108, or 12 to 15 a year for a good specialist', 'USAspending search, data/research.md')
    # ---- government sensor research
    s('nasa_c', 'NASA gravity sensor: signed work', '$m', 'm', B([4.2, 13.3]+[0]*9, [4.2, 13.3]+[0]*9, [4.4, 13.1]+[0]*9), 'About 17.5 was left at 30 September (my estimate: 40.1 signed, less what I think has been booked). The contract ends on 30 December 2027. This is the cliff', NASA)
    s('no_t', 'NASA options: share of the used amount booked in the year', '%', 'p', [0, .55, .45]+[0]*8, 'Options must be signed before the contract ends; work on them runs into 2028', NASA)
    s('fo_v', 'Next NASA or defence flight sensor programme, if won', '$m', 'm', [0, 0, 6, 12, 16, 18, 20, 21, 22, 23, 24], 'NASA plans to fly the sensor in 2030, so building and testing must be paid for in 2028 to 2030. The first contract averages about 12 a year', NASA+' ; '+'https://thequantuminsider.com/2026/02/10/infleqtion-and-nasa-to-fly-the-worlds-first-quantum-gravity-sensor-to-space/ (secondary)')
    s('qd', 'UK QuDiFi radio direction finder', '$m', 'm', [.8, 4.7, 4.8, 1.7]+[0]*7, 'Worth 9 million pounds, about 12. End date not stated; I spread it over about three years', QUDI)
    s('og', 'Other government sensor research, with Rydberg Technologies', '$m', 'm', B([1.0, 3.5, 4, 4.5, 5, 5, 5, 5, 5, 5, 5], [1.0, 4, 6.5, 9, 11, 13, 14.5, 16, 17, 18, 19], [1.0, 5, 9, 13, 16, 19, 21, 23, 25, 27, 29]),
      ['Flat research budgets', 'About 3 a year now. Rydberg adds about 1 to 2 (9.5 of federal contracts since 2017). Radio and navigation research is the part of the budget that grows', 'More flagship research awards'], RYD+' ; USAspending search, data/research.md')
    # ---- computers
    s('il', 'Illinois computer', '$m', 'm', B([.8, 4.5, 4.7]+[0]*8, [.8, 7.0, 2.2]+[0]*8, [.9, 9.1]+[0]*9), ['Late, as first machines often are', 'About 10 in all. Management books it in 2027; I let a fifth slip', 'On time by the end of 2027'], CALL3)
    s('pq', 'UK ProQure Phase 1 computer', '$m', 'm', B([.2, 4.5, 7, 6.5]+[0]*7, [.2, 5.0, 8, 5]+[0]*7, [.2, 7, 8, 3]+[0]*7), 'Worth 14 million pounds, about 18.2. No end date is given. Partners (Riverlane, Strathclyde, Edinburgh) take a part', PROQ)
    s('qc_n', 'Further computers, by share completed in the year', '#', 'n2', B([0, 0, .2, .3, .35, .4, .4, .4, .4, .4, .4], [0, 0, .4, .8, 1.1, 1.5, 2.0, 2.5, 3.0, 3.4, 3.7], [0, .2, 1.0, 2.0, 3.2, 4.6, 6.4, 8.4, 10.4, 12.2, 13.6]),
      ['QuEra, Atom Computing and Pasqal win the public tenders. A half-finished machine every year or two', 'Three machines sold in the company\'s life so far, all to governments or public bodies. Base has three every two years by 2031 and under four a year by 2036: a steady supplier to national laboratories, not a cloud computing giant. Cut by about a quarter after the review, together with research spending', '100 logical qubits arrive in 2028 to 2029, ProQure moves to its next phase and buyers order larger machines'], CALL3)
    s('qc_p', 'Price per further computer', '$m', 'm', B([0, 12, 12, 13, 13, 14, 14, 15, 15, 16, 16], [0, 14, 15, 17, 19, 21, 23, 25, 27, 28, 29], [0, 16, 18, 22, 26, 30, 34, 38, 41, 44, 46]), 'Illinois about 10, UK about 18, QuEra got about 41 in Japan (6.5 billion yen). The chief executive speaks of "tens and tens of millions" for later machines', 'https://www.quera.com/press-releases/aist-selects-quera ; '+CALL3)
    s('cr', 'Computing research contracts and software', '$m', 'm', B([2.9, 7, 6, 5.5, 5, 5, 5, 5, 5, 5, 5], [2.9, 8, 9.5, 11, 13, 15, 17, 19, 21, 23, 25], [2.9, 9.5, 13, 17, 22, 28, 34, 41, 48, 55, 61]),
      ['ENCODE and HARQ end and are not replaced', 'ENCODE 5.3 and HARQ 2.0 run in 2026 and 2027. Software has no reported figure, so I do not split it', 'Paid cloud access and software grow with the machines'], QT)
    # ---- direct cost
    s('v_se', 'Direct cash cost of clocks and sensors, % of revenue', '%', 'p', B([.70, .66, .65, .64, .63, .62, .62, .62, .62, .62, .62], [.68, .60, .57, .54, .51, .48, .46, .45, .44, .43, .43], [.68, .58, .53, .49, .45, .42, .40, .39, .38, .38, .38]),
      ['Hand-built in small numbers', 'Not disclosed. Company goal is 50% to 60% gross margin for sensors, no date. Base reaches the middle of that before shared production cost only in the 2030s', 'Reaches the company goal by 2031'], 'https://stockanalysis.com/stocks/infq/transcripts/668390-j-p-morgan-54th-annual-global-technology-media-and-communications-conference/ (secondary)')
    s('v_go', 'Direct cash cost of government sensor research, % of revenue', '%', 'p', B([.70]+[.69]*10, [.69, .67, .66]+[.65]*8, [.68, .65, .64]+[.63]*8), 'NASA added 12.9 of revenue and 8.7 of direct cost in nine months: 67%. Subcontractors take a large part', QT)
    s('v_co', 'Direct cash cost of computing, % of revenue', '%', 'p', B([.70, .72, .72, .70, .68, .68, .68, .68, .68, .68, .68], [.68, .66, .63, .60, .57, .54, .52, .50, .49, .48, .48], [.67, .63, .58, .54, .50, .47, .45, .44, .43, .43, .43]),
      ['First machines at fixed prices overrun; August 2026 accounts already carried loss provisions', 'No machine cost is disclosed. IQM earns 48% gross margin and Pasqal 61% on small sales. First machines earn less', 'Learning and larger machines'], 'StockAnalysis, see Comps')
    s('fx', 'Shared production cost (cash)', '$m', 'm', B([1.9, 7, 6.5, 5, 4, 4, 4, 4, 4, 4, 4], [1.8, 7, 8, 9, 10, 11, 12, 13.5, 15, 16.5, 18], [1.8, 7.5, 9.5, 12, 15, 18, 22, 26, 30, 34, 38]), 'Set so that Q4 2026 gross margin lands between Q2 (16%) and Q3 (-12%). Louisville adds 68,000 square feet in 2027', R4)
    # ---- operating cost
    s('rd_s', 'Research spending on sensors (cash)', '$m', 'm', B([3.6, 14, 12, 9, 7, 7, 7, 7, 7, 7, 7], [3.6, 15, 15.5, 16, 17, 18, 19, 20, 21, 22, 23], [3.6, 16, 18, 21, 25, 30, 36, 42, 48, 53, 58]), 'Split not disclosed. I put 35% of Q3 research (9.8 before stock pay) on sensors', REL)
    s('rd_c', 'Research spending on computing (cash)', '$m', 'm', B([6.7, 29, 27, 17, 9, 8, 8, 8, 8, 8, 8], [6.7, 29, 30, 26, 22, 21, 21, 22, 23, 24, 25], [6.7, 31, 36, 42, 50, 58, 67, 76, 85, 93, 100]),
      ['Two more years of full spending, then cuts after the 2028 goal is missed', 'Q3 pace is about 26 a year. Rises a little for the 100-logical-qubit machine due in 2028. A cost review then cuts it by about 30% by 2031: a board that sees this unit lose more than its revenue every year would not leave it alone. The bear case already had such a cut', 'Spending follows success'], REL)
    s('sg', 'Selling and administration (cash)', '$m', 'm', B([14.5, 56, 50, 36, 26, 24, 24, 24, 24, 24, 24], [14.3, 57, 56, 52, 49, 49, 51, 54, 57, 60, 63], [14.3, 59, 64, 71, 80, 90, 102, 115, 128, 140, 150]),
      ['Cut by half after NASA ends and orders fail to come', 'Q3 was 14.0 before stock pay, or 1.5 times revenue. Fixing controls and being public cost money in 2027; the review after 2028 takes out about 15%. This assumes discipline the company has not yet shown', 'Sales offices and support grow with orders'], REL)
    s('oneoff', 'Deal, control-repair and tax-penalty costs less grant income', '$m', 'm', [1.6, 5, 1]+[0]*8, 'Deal costs ran at 0.6 to 0.9 a quarter. A late payment of 28.3 of withheld tax can cost up to 10% in penalties (my allowance, not a disclosed figure)', QT)
    s('sbc_pct', 'Stock compensation as % of revenue', '%', 'p', B([.85, .75, .85, .75, .55, .45, .40, .38, .36, .34, .32], [.85, .62, .50, .35, .27, .215, .178, .152, .135, .125, .118], [.85, .58, .44, .31, .235, .18, .145, .12, .105, .095, .09]),
      ['Falls with staff cuts', 'Q3 was 10.9, or 120% of revenue. 39.8 is still to be expensed over 1.8 years on awards already made. Those awards are expensed by 2028. After that I run about 26 a year, 28% below 2027: fewer staff, and new awards at a much lower share price. Part of the 39.8 is still counted twice, see Shares', 'Rises in dollars with staff'], QT)
    # ---- capital
    s('capex_core_p', 'Capex as % of revenue', '%', 'p', B([.36, .24, .12, .08]+[.06]*7, [.36, .24, .16, .13, .11, .09, .08, .075, .07, .065, .06], [.36, .26, .17, .13, .11, .10, .09, .085, .08, .075, .07]), 'Q3 was 5.2 after 1.7 in the first half. Management calls it a "measured step-up": Louisville, Oxford and Chicago are being fitted out', QT)
    s('dep_core_r', 'Depreciation rate', '%', 'p', [.36, .32, .28, .26, .25, .24, .23, .22, .22, .22, .22], 'Q3 was 1.1 on about 11 of assets, or 39% a year. Falls as buildings are added', QT)
    s('amort_d', 'Amortization of intangibles', '$m a year', 'm', [0]*11, 'None on the balance sheet; the Rydberg price is all put in goodwill', R2)
    s('cash_yield', 'Interest earned on cash', '%', 'p', [.037, .037, .036, .035, .035, .035, .035, .035, .035, .035, .035], 'Q3 earned 5.3 on about 571 on average: 3.7% a year', R4)
    s('eq_raise', 'Share sales: Commerce Department, and the bear in 2031', '$m', 'm', B([0]*5+[EX['raise_bear_2031']]+[0]*5, [0, 40, 20, 20, 20]+[0]*6, [0, 40, 20, 20, 20]+[0]*6), ['The letter is never turned into a contract. The sum in 2031 is a share sale at that year\'s price, so that the count grows 1.5 times in five years, as at past small loss-makers. It adds no value a share', 'Letter of intent for up to 100, unsigned seven months later. The release says part is paid up front and the rest on milestones; it does not give the split, so 40 up front is my assumption. It counts in the share price paths and the sale value, not in the cash flow value. The release says all shares are issued on the award date. The engine issues them with the cash, so base has about 21m new shares, not the 12.9m that 100 buys at 85% of today\'s price. That costs base about 0.01 a share', 'As base'], COMM)
    s('px_index', 'Share price path used when shares are issued (multiple of today)', 'x', 'n2', EX['px'], '2027 is 85% of today in base and bull so that the Commerce shares come in at the agreed discount. After that it moves to each case\'s own year-5 and year-10 prices. Set by path.py', COMM)
    for k, lab, v, why in [('ar', 'Receivables and unbilled work', [.28, .26, .25, .25, .24, .24, .23, .23, .22, .22, .22], 'Now 30%; one customer is 80% of it'), ('inv', 'Inventory', [.17, .16, .16, .16, .15, .15, .15, .15, .15, .15, .15], 'Now 18%'), ('oca', 'Other current assets', [.16, .13, .11, .10, .09, .08, .08, .07, .07, .07, .07], 'Now 18%, mostly prepaid cost and interest due'),
                           ('ap', 'Payables and accrued (without the withheld tax)', [.47, .36, .31, .28, .25, .22, .20, .19, .18, .17, .17], 'Now 52% because revenue is so small; includes 3.3 still owed on an old deal'), ('cl', 'Contract liabilities (customer money in advance)', [.17, .16, .15, .14, .13, .13, .12, .12, .12, .12, .12], 'Now 17%'), ('ocl', 'Other current liabilities', [.012]*11, 'The 28.3 of withheld tax is paid in Q4 2026. Management said it would be paid in Q3 and it was not')]:
        s(k+'_pct', lab+' as % of revenue', '%', 'p', v, why, R2)
    c = lambda k, lab, u, f, v, why, so=JUDG: (k, lab, u, f, v, why, so)
    scal = [
        c('prob', 'Probability', '%', 'p', [.40, .42, .18], 'Bear 40%: NASA ends on a known date, the main clock contract has already ended, and gross profit has just gone negative. Base 42%: it needs about 22% growth a year for ten years, or 19% after inflation, which about a fifth of companies this size managed; new orders and 532 of cash argue for better than that. Bull 18%: about one chance in four that useful quantum computers sell in real numbers by the early 2030s times about 60% that this company is one of those that lasts, plus 5 points for a win on sensors alone, makes 20%. Two of those points are the big idea on Frontier, which is added separately, so they come off here. Bull needs 38% a year, or about 35% after inflation; 5% of companies this size managed that, so 18% is still more than three times the base rate. Each case stands for the range of outcomes around it', BASE+' ; '+JUDG),
        c('wacc', 'Discount rate', '%', 'p', .12, '10-year Treasury 5.03% plus about 7 points. One point above other small loss-making names in this project: revenue is mostly research contracts, no product has sold in volume and controls are weak. Net cash argues against more. Same in every case', 'US Treasury 2026-12-23'),
        c('tg', 'Terminal growth', '%', 'p', [.025, .035, .035], 'Like the wider economy in nominal terms'),
        c('tm', 'Operating margin after year 10 (after stock comp)', '%', 'p', [.03, .15, .21], 'Base: Teledyne and other instrument groups earn high teens; I use less because the FY36 margin in the model is far lower and half of revenue is machines and research. At 8% the base cash flow value is close to zero. Bull: a good instrument company'),
        c('ronic', 'Return on new capital after year 10', '%', 'p', [.12, .25, .30], 'Little plant, but working capital and engineers must grow'),
        c('tax_rate', 'Tax rate', '%', 'p', .23, 'Federal 21% plus state'), c('min_tax', 'Minimum annual cash tax', '$m', 'm', .1, 'None paid in 2025'),
        c('dep_cogs', 'Share of depreciation in cost of revenue', '%', 'p', .5, 'Not disclosed'), c('dep_rnd', 'Share of depreciation in R&D', '%', 'p', .3, 'Not disclosed'), c('am_cogs', 'Share of amortization in cost of revenue', '%', 'p', 0, 'None'),
        c('sbc_cogs', 'Share of stock comp in cost of revenue', '%', 'p', .18, 'Nine months: 5.0 of 31.3; Q3: 2.2 of 10.9', QT), c('sbc_rnd', 'Share of stock comp in R&D', '%', 'p', .25, 'Nine months: 8.9 of 31.3', QT),
        c('min_cash', 'Minimum cash before the model issues shares', '$m', 'm', [40, 75, 100], 'About nine months of spending: a company that sells to governments must look solvent'),
        c('nol0', 'Tax losses available at start', '$m', 'm', 200, 'Federal 117.4 and UK 7.8 at end 2025. 2026 adds the year\'s loss and a large deduction for option exercises (139.6 of gain). I cut the total by about a third: no Section 382 study exists and ownership has changed a lot', FY25+' ; '+XB),
        c('tax_pay', 'Withheld payroll tax not yet paid over', '$m', 'm', TAXW, 'Taken off cash in the enterprise value on ReverseDCF, Comps and BuyZone. The cash flow model pays it in Q4 2026', QT),
        c('other_claims', 'Other claims and assets', '$m', 'm', 12.7, 'The Oratomic stake at its marked value. It cost 3.0 in May 2026, so this could be too high. Leases of 16.9 are left out because rent is in cost', QT),
        c('exit_metric', 'Exit multiple basis (1 = EBITDA before stock comp, 2 = sales)', '#', 'i', [2, 2, 2], 'No case has a normal EBITDA margin by year 5'),
        c('exit_s5', 'Year-5 EV / sales', 'x', 'n2', EX['five'], 'The project formula at each case\'s own growth, gross margin and operating margin, times 1.26 because peers sell above it today. Bear: half of it. See Multiples. My own blend by business (SumOfParts) gives 1.2, 3.8 and 7.9', 'shared/scripts/fair_multiple.py ; screen/frontier/multiples.md, section 8'), c('exit_eb5', 'Year-5 EV / EBITDA (not used)', 'x', 'x', 0, 'Not used'),
        c('exit_s10', 'Year-10 EV / sales', 'x', 'n2', EX['ten'], 'Same formula with that year\'s growth and margins. Teledyne trades at 5.0 times sales', 'shared/scripts/fair_multiple.py'), c('exit_eb10', 'Year-10 EV / EBITDA (not used)', 'x', 'x', 0, 'Not used'),
        c('div_ps', 'Dividends per share', '$', 'n2', 0, 'None'), c('w_dcf', 'Weight: DCF', '%', 'p', [0, .375, .5], 'If the company is not sold: equal weight with the year-5 exit in base and bull. Not used in the bear case: nobody would run the company for ten years of losses'), c('w_exit', 'Weight: year-5 exit value', '%', 'p', [.375, .375, .5], 'Half of what is left after the chance of a sale'),
        c('w_cust', 'Weight: sale of the whole company, and break-up (bear)', '%', 'p', [.625, .25, 0], 'Base: the 25% chance of a sale. Bear: the 25% chance of a sale plus 37.5% for the break-up. The two are different outcomes and never both paid. Bull: none, because a sale there would be at about the bull value'),
        c('sale_p', 'Chance the whole company is sold by 2031', '%', 'p', [.25, .25, 0], 'About 5% of US listed companies are bought in a typical year, or 23% over five years. Buyers in this field are active, which argues for more. Their shares are far below the prices they paid with, and Infleqtion at today\'s price costs more than any of the targets did, which argues for less. I found no report of a bid', MA),
        c('sale_v', 'Sale: price paid for the technology, contracts and staff', '$m', 'm0', [150, 300, 0], 'Net of cash bought, deals at signing were 168 (Vector Atomic), 289 (Lightsynq), 535 (Quantum Circuits) and 1,581 (Oxford Ionics). At today\'s prices of the buyers\' shares they come to about 68, 176, 349 and 794. Base 300 is near the middle of the second set. Bear 150: sensors at about the Vector Atomic price, computing at nothing', VA+' ; '+QBTS),
        c('sale_c', 'Sale: deal costs and losses until closing', '$m', 'm0', [60, 60, 0], 'A buyer pays for the cash that is there on closing day, dollar for dollar, not for the cash that is there today. Six months of losses at about 80 a year, plus 20 of fees and severance. I do not take off later losses: the targets above were losing money too, so the price for the technology already reflects that', JUDG),
        c('bu_s', 'Break-up: clocks and sensors, EV / sales', 'x', 'x', 2.3, 'What IonQ\'s shares paid for Vector Atomic are worth today', VA), c('bu_g', 'Break-up: government research, EV / sales', 'x', 'x', .5, 'Contracts end; staff leave'), c('bu_c', 'Break-up: cost of closing', '$m', 'm', 25, 'Leases of 29 undiscounted plus severance, less sublets', QT),
        c('no_p', 'Share of NASA options used', '%', 'p', [.25, .60, 1.0], 'Obligations have grown from 1.0 to 40.1 in two years, so NASA does add money. The budget is under pressure', NASA),
        c('ar_p', 'Chance of new defence clock and sensor orders', '%', 'p', [.10, .40, .80], 'The Army hired two clock makers one week apart. The rival\'s contract runs to March 2027 and this one has ended'), c('fo_p', 'Chance of the next flight sensor programme', '%', 'p', [.15, .55, .90], 'The builder of the first instrument is the natural choice, if NASA pays for the 2030 flight')]
    ph = lambda a: [1, *a, *a]
    qin = [('ph_gov', 'Share of annual revenue: Government sensor research', '%', 'p', ph([.25, .25, .25, .25]), 'NASA work is spread evenly to its end', 'Judgment'), ('ph_sens', 'Share of annual revenue: Clocks and sensors', '%', 'p', ph([.20, .23, .27, .30]), 'Growth through the year', 'Judgment'), ('ph_comp', 'Share of annual revenue: Computing', '%', 'p', ph([.19, .23, .27, .31]), 'Illinois is delivered at the end of 2027', CALL3),
           ('acq_cash', 'Rydberg Technologies: cash paid', '$m', 'm', [15]+[0]*8, 'PRICE NOT DISCLOSED. I assume 30 in all, half in cash. The target has had 9.5 of federal contracts since 2017. No filing of share issuance above 1% was needed so far, which caps the share part near 20. The deal closes in 2027; the model books it at the end of 2026 so that it is counted', RYD),
           ('adj_goodwill', 'Rydberg Technologies: goodwill', '$m', 'm', [30]+[0]*8, 'Whole price, until accounts exist', JUDG), ('adj_equity', 'Rydberg Technologies: value of shares issued', '$m', 'm', [15]+[0]*8, 'Half of my assumed price', JUDG), ('adj_shares', 'Rydberg Technologies: shares issued', 'm', 'n2', [round(15/price, 2)]+[0]*8, 'At today\'s price', JUDG)]
    rows = [
        'Clocks and sensors: units x price, contracts won and ended', Row('tk_rev', 'Optical clocks', d='={tk_n}*{tk_p}', agg=None), Row('ar_rev', 'New defence orders x chance of winning', d='={ar_v}*{s.ar_p}', agg=None), Row('rev_sens_d', 'Clocks and sensors revenue', d='={tk_rev}+{sp}+{ct}+{ar_rev}', ab='seg_sens', agg=None),
        'Government sensor research: signed, options, next programme', Row('nasa_o', 'NASA options used', d=f"={fv('infq_nasa_unexercised')}"+'*{s.no_p}*{no_t}', agg=None), Row('fo_rev', 'Next flight programme x chance of winning', d='={fo_v}*{s.fo_p}', agg=None), Row('rev_gov_d', 'Government sensor research revenue', d='={nasa_c}+{nasa_o}+{fo_rev}+{qd}+{og}', ab='seg_gov', agg=None), Row('nasa_sh', 'NASA gravity sensor, share of all revenue', '%', 'p', d='=({nasa_c}+{nasa_o})/({rev_gov_d}+{rev_sens_d}+{rev_comp_d})', agg=None),
        'Computers: machines x price, plus research and software', Row('qc_rev', 'Further computers', d='={qc_n}*{qc_p}', agg=None), Row('rev_comp_d', 'Computing revenue', d='={il}+{pq}+{qc_rev}+{cr}', ab='seg_comp', agg=None)]
    costs = [('sens', 'Clocks and sensors', 'cogs', 'sens', 'v_se', None), ('gov', 'Government sensor research', 'cogs', 'gov', 'v_go', None), ('comp', 'Computing', 'cogs', 'comp', 'v_co', None), ('fix', 'Shared production', 'cogs', None, None, 'fx'),
             ('rds', 'R&D on sensors', 'rnd', None, None, 'rd_s'), ('rdc', 'R&D on computing', 'rnd', None, None, 'rd_c'), ('sg', 'SG&A', 'sga', None, None, 'sg'), ('one', 'One-off items less grants', 'other', None, None, 'oneoff')]
    e = lambda y, k='rev_avg': float(est[y][k]); FM = 'FMP and https://stockanalysis.com/stocks/infq/forecast/, 2026-12-24'
    HQ = sorted(H['Q'])[-4:]; ttm = lambda k: sum(H['Q'][x][k] for x in HQ); op = lambda x: x['rev']-x['cogs']-x['rnd']-x['sga']-x['other_opex']
    def peer(t):
        s_ = market.stats(t, f'../../../companies/INFQ/data/raw/stats_{t}.html'); import re
        g = re.search(r'Revenue \(ttm\) [\d.,]+[BMT] ([+-][\d.,]+%)', market.text(f'../../../companies/INFQ/data/raw/overview_{t}.html')); n = {'IONQ': 'IonQ', 'RGTI': 'Rigetti', 'QBTS': 'D-Wave', 'PSQL': 'Pasqal', 'IQMX': 'IQM', 'FEIM': 'Frequency Electronics (clocks)'}[t]
        return (n, t, s_['ev'], s_['rev'], s_['gp'], s_['ebitda'], market.num(g[1].lstrip('+')) if g else None, f'StockAnalysis statistics page, companies/INFQ/data/raw/stats_{t}.html')
    def named(t, n): x = market.peers([t])[0]; return (n, *x[1:])
    exp = round(15/price, 2)
    return dict(ticker='INFQ', name='Infleqtion', cur='USD', gaap='US GAAP, as corrected in August 2026', ppy=4, stub=1, last_actual='2026-09-30', price=round(price, 2), price_date=date, price_src='StockAnalysis daily history, shared/data/raw/px_INFQ.json',
        fy_label=lambda d: f'FY{d:%y}', segments=[('gov', 'Government sensor research (NASA and others)'), ('sens', 'Clocks and sensors'), ('comp', 'Computers, computing research, software')], hist=H, sources=src, inputs_note='Revenue by business is my own split: the company reports one segment (Split tab).',
        ppe_classes=[('core', 'Property and equipment', 'declining')], debt=[], globals=[('open_ppe_core', 'Opening PP&E', '$m', q['ppe'], 'm', 'Balance sheet 30 Sep 2026', R2)],
        scalars=scal, series=ser, qinputs=qin, driver_rows=rows, costs=costs,
        shares=dict(basic=[('Common shares, 12 Nov 2026 (cover page)', fv('infq_shares_nov')/1e6, '2026-11-12', Q10), ('Morton Photonics deferred shares (maximum)', .569444, '2026-09-30', QT)], deal=exp, deal_src='Rydberg Technologies: my assumption of 15 paid in shares at today\'s price. Not disclosed',
            options=[('Older options (estimate: all options less 2026 grants)', fv('infq_options_old_n')/1e6, fv('infq_options_old_k'), QT), ('Options granted in 2026', fv('infq_options_2026')/1e6, fv('infq_options_2026_k'), QT), ('Restricted stock units', fv('infq_rsus')/1e6, 0, QT), ('Warrants, expire 13 Feb 2031', fv('infq_warrants')/1e6, fv('infq_warrants_k'), QT)], converts=[],
            notes=['Commerce shares are not counted here: the letter is unsigned. At 85% of today\'s price 100 buys about 12.9m shares. They enter the base and bull share price paths in 2027.', 'Unvested options and units are counted in full here, and their unbooked cost (39.8) also sits in forecast stock comp for 2027 and 2028. That counts part of it twice, about 0.10 a share against the company. Most of that cost is for options struck near 13, which are worth nothing at my values.',
                   'Earn-outs: none left for insiders. The sponsor\'s 1.5m shares vested in April 2026. SiNoptiq\'s 0.51m contingent shares are "not probable" and left out.', 'The company can call the public warrants at 0.01 once the price holds 18.00, so holders would then exercise: about 120 of cash in and 10.4m shares out.']),
        case_story={'Bear': 'NASA ends in December 2027 with little to follow. The Army fields the rival clock. Atom Computing and QuEra win the public computer tenders. Management cuts spending by more than half from 2029, closes computing, sells the sensor unit and hands back what cash is left at the end of 2030. In one bear case out of four a larger company buys the whole business first, around the end of 2028.',
            'Base': 'Clocks and radio sensors grow from research tools into a small instrument business. A follow-on programme fills part of the NASA gap. After the 2028 qubit goal the board cuts computing research by about 30% and administration by 15%. Three computers every two years go to national laboratories by 2031. It covers its cash running costs from about 2034 and lives on the cash it has plus the Commerce share sale. There is a 25% chance that a larger company buys it around the end of 2028.',
            'Bull': 'A defence programme fields the clock in 2027 and 2028. 100 logical qubits arrive about a year late, the UK moves to its next phase, and larger machines sell. Sales pass 300 in 2031 and 1,000 in 2036.'},
        val_note='Base: 25% sale of the company, the rest split equally between the cash flow model and the year-5 exit. Bull: cash flow model and exit equally. Bear: 25% sale, the rest split equally between year-5 exit and break-up. The year-5 prices and returns shown leave the sale out. The exit uses sales because no case earns a normal margin by 2031. SumOfParts is a cross-check.', verdict='Avoid at this price', custom_note='Sale of the company at end FY28 (base); sale and break-up at end FY30 weighted by their odds (bear). See the Sale tab', custom_value=sale_or_breakup,
        extra_tabs={'TwoBusinesses': two, 'Sale': sale_tab, 'SumOfParts': sotp, 'Multiples': multiples, 'Contracts': contracts, 'Split': split, 'MarketCheck': mkt, 'WhatIf': whatif},
        frontier=dict(title='atoms that keep time, steer ships and compute', story='Optical clocks and quantum sensors go into ships, aircraft and data centres as GPS becomes unreliable, and neutral atoms become one of the two or three kinds of quantum computer that work. Infleqtion holds a real share of both.',
            rev=3850, rev_why='5% of a 57bn quantum computing market in 2035 (middle of McKinsey\'s 43bn to 71bn) = 2,850, plus 10% of the 10bn upper figure for quantum sensing = 1,000. That sensing figure is the top of the range and the company itself quotes it. Sources: '+MCK+' ; '+RYD, margin=.25, margin_why='Judgment. Instrument leaders such as Teledyne earn high teens; a leader in a new kind of computer should earn more',
            mult=25, mult_why='Judgment: about 32 times after-tax profit, for a business still growing fast', shares=400, shares_why='Bull has about 325m in FY36. Building at this scale needs more capital than the bull case, so I add about a quarter', my_odds=.02, my_odds_why='Judgment, checked against history. About one chance in four that quantum computing is a market of this size by 2036: no machine does useful work better than a normal computer yet. Then about one in twelve that this company holds 5% of it AND 10% of sensing, with a dozen funded rivals and several further ahead on error correction. History says the same: 2.1% of companies this size grew faster than 45% a year for ten years after inflation, counting survivors and bought growth, and this needs 57%. It was 4% before the review',
            notes=['The market forecasts come from a consultancy and are quoted by companies that benefit from them.']),
        reverse=dict(m0=-1.5, m0_why='The last twelve months were about -230% without listing costs. I start at -150% because spending does not rise in step with sales: at -230% the sum would assume losses in dollars that grow with revenue', s2c=3.0, s2c_why='Revenue per dollar of new plant and working capital; base case needs about this', margins=[.15, .20, .25, .30, .35], verdict=[
            'Has anyone done it? Rarely. Of US companies starting under $325M of sales in 2015 dollars, 5% grew faster than 35% a year after inflation for ten years and 2% faster than 45%. Companies that failed are not in that sample, so the true share is lower. Source: Credit Suisse, The Base Rate Book, 2016, Exhibit 4.',
            'Base grows about 23% a year and bull about 38%. The price needs more than the bull case.',
            'Plausible only if quantum computers become a real market in this decade AND this company takes a real share. The sensor business alone cannot carry the price.']),
        peers=[peer('FEIM'), named('TDY', 'Teledyne'), named('LASR', 'nLIGHT'), named('KTOS', 'Kratos'), named('MRCY', 'Mercury Systems'), peer('IONQ'), named('QNT', 'Quantinuum'), peer('IQMX'), peer('PSQL'), peer('RGTI'), peer('QBTS')],
        comp_gp=round(ttm('rev')-ttm('cogs'), 1), comp_ebitda=round(sum(op(H['Q'][x]) for x in HQ)+ttm('da'), 1), comp_src='Last twelve months from Hist_Q, corrected figures',
        guidance=[('Revenue', 'FY26', 45.1, 45.1, e(2026), '{rev@fy0}', 'm', 'Company says "at least" in the release and "approximately" on the call. I sit on it: 10.9 of the 12.5 needed in Q4 was already signed', REL),
            ('Revenue', 'FY27', None, None, e(2027), '{rev@fy1}', 'm', 'Close. 36.1 was signed at 30 September and two UK awards came later', FM), ('Revenue', 'FY28', None, None, e(2028), '{rev@fy2}', 'm', 'One analyst. I have NASA falling away and only part of it replaced', FM), ('Revenue', 'FY29', None, None, e(2029), '{rev@fy3}', 'm', 'One analyst', FM), ('Revenue', 'FY30', None, None, e(2030), '{rev@fy4}', 'm', 'One analyst, who has sales jump 170% in a year. That is a wave of large computer sales that no signed order supports. Even my bull case is lower', FM),
            ('Net loss per share', 'FY27', None, None, e(2027, 'eps_avg'), '{ni@fy1}/{sh@fy1}', 'n2', 'I lose more: consensus appears to leave out part of the stock pay', FM), ('Net loss per share', 'FY30', None, None, e(2030, 'eps_avg'), '{ni@fy4}/{sh@fy4}', 'n2', 'Follows from the revenue gap', FM),
            ('Gross profit', 'FY26', None, None, 12.4, '{gp@fy0}', 'm', 'Nine months gave 3.6, so consensus is stale or leaves out stock pay', 'https://stockanalysis.com/stocks/infq/forecast/')],
        unit_econ=[('Clocks sold', 'm0', '{tk_n}'), ('Price per clock ($m)', 'n3', '{tk_p}'), ('NASA share of revenue', 'p', '{nasa_sh}'), ('Direct margin: clocks and sensors', 'p', '1-{v_se}'), ('Direct margin: government research', 'p', '1-{v_go}'), ('Direct margin: computing', 'p', '1-{v_co}'), ('Cash gross margin after shared production cost', 'p', '1-({c_sens}+{c_gov}+{c_comp}+{c_fix})/{rev}'), ('Cash operating cost (R&D and SG&A)', 'm', '{rd_s}+{rd_c}+{sg}')],
        hist_kpis=[('k_rpo', 'Signed work not yet done (remaining performance obligations)', 'm'), ('k_gov', 'Share of revenue from governments', 'p')],
        summary_notes=['Revenue by business is my estimate; the company reports one segment.', 'The Commerce share sale (100) is unsigned. The price of Rydberg Technologies is not disclosed: 30 is my assumption.'])
