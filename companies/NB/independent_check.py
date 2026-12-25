"""Does the workbook give the same answer as the separate Python sum? Reads model.xlsx (after a build) and compares it with calc.py.
Also two plain checks that use neither: a mine valued by hand in fixed money, and cash per share after a refusal."""
import sys
from pathlib import Path
HERE = Path(__file__).parent; sys.path.insert(0, str(HERE)); import calc, inputs as I, openpyxl
wb = openpyxl.load_workbook(HERE/'model.xlsx', data_only=True); bad = n = 0; worst = 0
def eq(lab, a, b, tol=1e-4):
    global bad, n, worst
    n += 1; d = abs((a or 0)-(b or 0)); worst = max(worst, d/max(1, abs(b or 0)))
    if d > tol*max(1, abs(b or 0)): bad += 1; print('  DIFFERS', lab, a, b)
LAB = dict(nb='Niobium sales', sc='Scandium sales', ti='Titanium tetrachloride sales', re='Rare earth sales', op='Running costs', eb='Profit before interest, tax and wear', capex='Building cost', tax='Tax', draw='From the loan', fee='Loan fee, added to the loan', idc='Interest while building, added to the loan', intp='Interest paid', rep='Loan repaid', debt='Loan at year end', dist='Paid to shareholders', cash='Cash at year end', live='Plant still belongs to shareholders (1 = yes)', N='Shares (m)', px='Worth of a share incl. dividends received')
for i, c in enumerate(I.CASES):
    v = calc.value(I.case(i)); ws = wb[f'Mine_{c}']; rows = {}
    for r in range(1, ws.max_row+1): rows.setdefault(ws.cell(r, 1).value, []).append(r)
    for b, k in enumerate(('A0', 'A1', 'A2', 'B0', 'B1', 'B2')):
        o = v['J'][k[0]]['M'][int(k[1])]
        for key, lab in LAB.items():
            for y in range(calc.NY): eq(f'{c} {k} {lab} {calc.YRS[y]}', ws.cell(rows[lab][b], 4+y).value, o[key][y])
    t = wb[f'Tree_{c}']; lab = {}
    for r in range(1, t.max_row+1): lab.setdefault(t.cell(r, 1).value, []).append(r)
    for j in range(18): eq(f'{c} cash quarter {j}', t.cell(9, 4+j).value, v['R'][j])
    for j, k in enumerate(('A0', 'A1', 'A2', 'B0', 'B1', 'B2', 'no', 'nofund', 'stopA', 'late', 'stopB', 'latenf')):
        for col, x in ((3, v['w'][k]), (4, v['day'][k]), (8, v['pv'][k]), (11, v['fut']['p5'][k]), (12, v['fut']['p10'][k])): eq(f'{c} outcome {k} column {col}', t.cell(19+j, col).value, x)
    for j, k in enumerate('AB'):
        for l2, key in (('First share sale', 'R1'), ('Shares before the sale (m)', 'N0'), ('Shares after the sale (m)', 'N1'), ('Worth of a share if they build = price of the new shares', 'F'), ('Do they build? (1 = yes)', 'build')): eq(f'{c} closing {k} {key}', t.cell(lab[l2][0], 4+3*j).value, v['J'][k][key])
    for j, k in enumerate(('no', 'nofund', 'stopA', 'late', 'stopB', 'latenf')):
        for q in range(21): eq(f'{c} refusal {k} cash {q}', t.cell(lab['Cash if returned or kept'][j], 4+q).value, v['U'][k]['rows']['kept'][q]); eq(f'{c} refusal {k} plan {q}', t.cell(lab['Cash if spent on a new plan'][j], 4+q).value, v['U'][k]['rows']['plan'][q])
    print(f"{c}: value {v['val']:.3f}, June 2032 {v['p5']:.2f}, June 2037 {v['p10']:.2f}")
print(f'{n} cells compared, {bad} differ, largest gap {worst:.1e}')
# plain checks that use neither: a mine by hand in fixed 2027 money, no loan, 12% less 2% inflation, average building; and the cash after a refusal
r = 1.12/1.02-1; af = (1-(1+r)**-39)/r/(1+r)**4.5; plant = 1849*1.25/(1+r)**1.9
for i in (1, 2):
    p = I.case(i); E = (sum(p[a]*p[b]*(p[s] if s else 1)/1e3*(1-p[m]) for a, b, s, m in (('q_nb', 'p_nb', None, 'com_nb'), ('q_sc', 'p_sc', 'sc2', 'com'), ('q_ti', 'p_ti', 's_ti', 'com'), ('q_nd', 'p_nd', None, 'com'), ('q_dy', 'p_dy', None, 'com'), ('q_tb', 'p_tb', None, 'com')))*.95-p['ore']*p['unit']*1.1*.97)*.98; net = (E-52-20)*(.84 if i == 2 else .9)
    print(f'By hand, {I.CASES[i]}, average building: profit ${E:.0f}M a year, after upkeep, head office and tax ${net:.0f}M. Worth at closing ${net*af:.0f}M, less a plant of ${plant:.0f}M: ${net*af-plant:.0f}M before loan effects.')
c = 309.0; h = c+4.9*2*5-20-3.5*18; print(f'By hand, cash after a refusal at the end of 2027: ${c:.0f}M, about $10M of interest a year, $20M of closing and $63M of head office in 4.5 years. Left: about ${h:.0f}M, or ${h/153.6:.2f} a share.')
sys.exit(1 if bad else 0)
