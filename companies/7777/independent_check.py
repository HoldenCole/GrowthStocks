"""A second calculation of the three case values, in plain Python with no engine code. It reads the case inputs from model.xlsx. Opening balances, options and the half-year split are typed here from the half-year report. Prints the gap to the workbook."""
import datetime as dt, math, openpyxl
from pathlib import Path
wb = openpyxl.load_workbook(Path(__file__).parent/'model.xlsx', data_only=True); D0 = dt.date(2026, 12, 25)
def sheet(n):
    ws = wb[n]; hd = {}
    for r in range(1, ws.max_row+1):
        a = str(ws.cell(r, 1).value or '')
        if a: hd.setdefault(a, r)
    cols = [c for c in range(1, ws.max_column+1) if str(ws.cell(4, c).value or '').startswith('FY') and str(ws.cell(4, c).value).endswith('E')]
    return ws, hd, cols
def case(n):
    ws, hd, cols = sheet(n); A = lambda lab: [float(ws.cell(hd[lab], c).value or 0) for c in cols]; S = lambda lab: float(ws.cell(hd[lab], 4).value)
    add, use, pg, ent = A('US user hospitals gained in the period, net of those lost'), A('Gel cases per user hospital a year'), A('US price per case: change'), A('US ear-nose-throat and other uses')
    eg, jg, og, fs, vs, rd, sl, sb = A('Europe and Middle East: growth'), A('Japan: growth'), A('Other, mostly Australia: growth'), A("Fixed selling and administration after the exchange rate"), A('Selling cost that moves with US sales'), A('Research after the exchange rate'), A('Stock written off'), A('Stock pay as % of sales')
    cap, dr, am = A('Equipment and software bought'), A('Depreciation of equipment'), A('Amortization'); wc = {k: A(k+' as % of sales') for k in ('Receivables', 'Inventory', 'Supplier advances, prepayments', 'Payables', 'Accrued pay and costs', 'Tax owed and other')}
    rep, rt, cy, px, eq = A('Bank loans repaid'), A('Interest rate'), A('Interest on cash'), A('Share price for new shares, against today'), A('Shares sold'); w, tg, tm, ro, tx, lim, nol, mt, oc, x5 = (S(k) for k in ('Discount rate', 'Terminal growth', 'Terminal operating margin', 'Return on new capital', 'Tax rate once losses are used', "Share of a year's profit that old losses can cover", 'Old losses I count as usable', 'Tax that is due in any case', 'Other assets: cash from the warrant', 'Exit EV / sales, year 5'))
    cu, co, e2, j2, o2 = (S(k) for k in ('US cost of goods at today\'s price', 'Cost of goods outside the US', 'Europe and Middle East, November 2026 to April 2027', 'Japan, same months', 'Other, same months'))
    u, p, ppe, cash, debt, ey, jy, oy, nolu, sh = 880., 450., 5.603, 2110.984, 600., 0, 0, 0, nol, None; PH = {'us': [.475, .525, .48, .52], 'eu': [.49, .51, .49, .51], 'jp': [.5]*4, 'ot': [.48, .52, .48, .52]}
    bal0 = {k: v/12790.732 for k, v in wc0.items()}; ttm = [6078.508, 6712.228]; nwc = nw({k: wc0[k] for k in wc0}); pr = dict(bal0); pv = 0; sh = 136.620535+sum(q*(1-k/342) for q, k in OPT if k < 342); intan = .928; R = []; end = [dt.date(2027+i, 4, 30) for i in range(11)]
    for y in range(11):
        u0 = u; u += add[y]; p *= 1+pg[y]; us = ((u0+u)/2*use[y]/1000*(.5 if y == 0 else 1)*p/1000+ent[y])*161.95
        if y == 0: eu, jp, ot = e2, j2, o2; ey, jy, oy = 1192+e2, 567+j2, 428.228+o2
        else: ey *= 1+eg[y]; jy *= 1+jg[y]; oy *= 1+og[y]; eu, jp, ot = ey, jy, oy
        parts = [(1., .5)] if y == 0 else [(None, .5)]*2 if y < 3 else [(1., 1.)]; N = len(parts)
        for h, (_, fr) in enumerate(parts):
            f = lambda k: PH[k][(y-1)*2+h] if 0 < y < 3 else 1.; U, E, Jn, O = us*f('us'), eu*f('eu'), jp*f('jp'), ot*f('ot'); rev = U+E+Jn+O; cp = cap[y]/N; dep = (ppe+cp/2)*dr[y]*fr; ppe += cp-dep; a = min(intan, am[y]/N); intan -= a
            ebit = rev-U*cu*450/p-(E+Jn+O)*co-sl[y]/N-rd[y]/N-vs[y]*U-fs[y]/N-sb[y]*rev-dep-a
            use_u = min(nolu, lim*max(0, ebit)); nolu += max(0, -ebit)-use_u; pbt = ebit-debt*rt[y]*fr+cash*cy[y]*fr; use_l = min(nol, lim*max(0, pbt)); nol += max(0, -pbt)-use_l
            ttm = ttm[1:]+[rev] if y < 3 else [rev]; T = sum(ttm); pr = {k: pr[k]+(wc[k][y]-pr[k])/(N-h) for k in pr}; nn = nw({k: pr[k]*T for k in pr}); dn, nwc = nn-nwc, nn
            tu = tx*(max(0, ebit)-use_u)+mt*fr; tl = tx*(max(0, pbt)-use_l)+mt*fr; fcf = ebit-tu+dep+a-cp-dn; m = (end[y]-D0).days if y >= 3 else ((dt.date(end[y].year-1, 10, 31) if N == 2 and h == 0 else end[y])-D0).days
            t = m/365-fr/2 if y >= 3 else None
            pv += fcf*DF(ws, hd, n, y, h, w, t); cash += pbt-tl+dep+a+sb[y]*rev-dn-cp-rep[y]/N+eq[y]/N; debt -= rep[y]/N; sh += (sb[y]*rev+eq[y]/N)/(342*px[y])
        R.append(us+eu+jp+ot)
        if y == 5: p5 = (x5*R[5]+cash-debt+oc)/sh; y5 = (end[5]-D0).days/365
    g0 = min(.2, max(tg, R[10]/R[9]-1)); d = math.log(1+g0)-math.log(1+tg); nop = R[10]*tm*(1-tx); v = 0; lv = 1.
    for k in range(1, 11):
        g = (1+tg)*math.exp(d*(1-k/10))-1; lv *= 1+g; v += nop*lv*(1-g/ro)/(1+w)**(k-.5)
    v += nop*lv*(1+tg)*(1-tg/ro)/(w-tg)/(1+w)**(10-.5); ev = pv+v/(1+w)**((end[10]-D0).days/365); eqv = ev+2110.984-600+oc; q = 342.
    for _ in range(60): q = (q+eqv/(136.620535+sum(a*max(0, 1-k/q) for a, k in OPT)))/2
    return q, p5/(1+w)**y5, .5*q+.5*p5/(1+w)**y5, p5
def DF(ws, hd, n, y, h, w, t):
    """half-year steps in the first three years: middle of each half"""
    if t is None: e = [dt.date(2027, 4, 30), dt.date(2027, 10, 31), dt.date(2028, 4, 30), dt.date(2028, 10, 31), dt.date(2029, 4, 30)][0 if y == 0 else 2*y-1+h]; t = max(0, ((e-D0).days/365)-.25) if y else (e-D0).days/365/2
    return 1/(1+w)**t
wc0 = {'Receivables': 2967.3-48.4, 'Inventory': 4437.7, 'Supplier advances, prepayments': 193.1+317.7, 'Payables': 1221.8, 'Accrued pay and costs': 452.0, 'Tax owed and other': 125.6+210.5}
nw = lambda b: b['Receivables']+b['Inventory']+b['Supplier advances, prepayments']-b['Payables']-b['Accrued pay and costs']-b['Tax owed and other']
OPT = [(.0366, 905), (.0632, 791), (.2042, 535), (.1424, 477), (.5178, 394), (.2946, 339), (.0984, 321), (.2494, 218), (.2341, 195), (.010, 169), (.1731, 148), (.040, 141), (.040, 137), (.030, 130), (.024, 130)]
if __name__ == '__main__':
    import json; pub = json.loads((Path(__file__).parent/'data/processed/results.json').read_text())['V']
    for n in ('Bear', 'Base', 'Bull'): q, e, v, p5 = case(n); print(f"{n}: cash flows {q:.1f} (workbook {pub['dcf'][n]:.1f}), 2032 sale {e:.1f} ({pub['pvexit'][n]:.1f}), value {v:.1f} ({pub['val'][n]:.1f}), price in 2032 {p5:.0f} ({pub['p5'][n]:.0f})")
