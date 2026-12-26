"""A second calculation of the three case values, in plain Python with no engine code. It reads the case inputs from model.xlsx. Opening balances are typed here from the Q3 2026 report. Prints the gap to the workbook."""
import datetime as dt, json, math, openpyxl
from pathlib import Path
wb = openpyxl.load_workbook(Path(__file__).parent/'model.xlsx', data_only=True); D0 = dt.date(2026, 12, 24); FX = 1334.75
OPEN = dict(ar=50947+1558, inv=211464, oca=414855-78421-53452-50947-1558-211464, ap=14062, cl=88633, ocl=18644+3290)      # KRW m, balance sheet of 30 September 2026
PH = dict(on=[.17, .22, .24, .37]*2, tr=[.15, .25, .30, .30]*2, sm=[.12, .27, .21, .40]*2, la=[.24, .23, .23, .30]*2, ge=[.30, .15, .20, .35]*2); SG = {'ar': 1, 'inv': 1, 'oca': 1, 'ap': -1, 'cl': -1, 'ocl': -1}
def sheet(n):
    ws = wb[n]; hd = {}
    for r in range(1, ws.max_row+1):
        a = str(ws.cell(r, 1).value or '')
        if a: hd.setdefault(a, r)
    cols = [c for c in range(1, ws.max_column+1) if str(ws.cell(4, c).value or '').startswith('FY') and str(ws.cell(4, c).value).endswith('E')]; return ws, hd, cols
def case(n):
    ws, hd, cols = sheet(n); A = lambda lab: [float(ws.cell(next(r for a, r in hd.items() if a.startswith(lab)), c).value or 0) for c in cols]; S = lambda lab: float(ws.cell(next(r for a, r in hd.items() if a.startswith(lab)), 4).value)
    lq, io, ry, ol, kd, hb, he, nw, tr = (A(x) for x in ('Leqvio, and', 'Tryngolza and', 'Rytelo (G', 'Spinraza and', 'Kidney drug (sef', 'Hepatitis B drug: sales', 'Olpasiran and', 'Other new drugs', 'Material for trials')); pi = A('Price for the same'); sm, lab, gen = A('Small molecules'), A('Contract lab work'), A('Generic ingredients')
    U = [dict(on=(lq[y]+io[y]+ry[y]+ol[y]+kd[y]*.91*.85+hb[y]*.15+he[y]*.05+nw[y])*pi[y]*FX, tr=tr[y]*pi[y]*FX, sm=sm[y]*FX, la=lab[y], ge=gen[y]) for y in range(11)]
    v = dict(zip(('on', 'tr', 'sm', 'ge', 'la'), (A(x) for x in ('Cost that moves with sales, drugs on', 'Cost that moves with sales, trial', 'Cost that moves with sales, small', 'Cost that moves with sales, gen', 'Cost that moves with sales, lab')))); fc, sg, rd, sb = A('Plant staff and other fixed cost of sales'), A('Selling and administration (cash'), A('Research (cash'), A('Stock pay as %')
    cap, am = A('Plant and equipment bought'), A('Write-off of intangibles'); wc = {k: A(l) for k, l in dict(ar='Customer bills as', inv='Stock as', oca='Other current assets as', ap='Trade payables as', cl='Prepayments and other', ocl='Tax owed and').items()}; px, eq, cy = A('Share price for new'), A('Shares sold'), A('Interest earned on cash'); w, tg, tm, ro, x5, oc = (S(x) for x in ('Discount rate', 'Growth for good', 'Operating margin for good', 'Return on new', 'Exit EV / sales, year 5', 'Governance cost')); tx = .22
    bear = n == 'Bear'; bk, cv, ls = 30372., 17835.9178, 1594.; pay = dict(bk=[0]*11, ls=[250, 740, 400, 204]+[0]*7, cv=[0]*11); conv = [0]*11
    if bear: pay['cv'][1] = cv
    else: pay['bk'][5] = bk; conv[2] = cv
    ppe = 355837.+1527-59900; intan = 15064.; cash = 78421.+53452; sh = 20.876638+.270568; T = [129100., 66961., 108484., 97578.]; pr = {k: OPEN[k]/sum(T) for k in OPEN}; nwc = sum(SG[k]*OPEN[k] for k in OPEN); pv = 0; R = []; nol = 34150.; nlu = 34150.
    for y in range(11):
        N = 1 if y == 0 else 4 if y < 3 else 1; fr = .25 if y < 3 else 1.; tot = 0
        for h in range(N):
            f = lambda k: PH[k][(y-1)*4+h] if N == 4 else 1.; s = {k: U[y][k]*f(k) for k in U[y]}; rev = sum(s.values()); tot += rev; cp = cap[y]/N; dep = (ppe+cp/2)*.112*fr; ppe += cp-dep; a = min(intan, am[y]/N); intan -= a
            ebit = rev-sum(s[k]*v[k][y] for k in s)-(fc[y]+sg[y]+rd[y])/N-sb[y]*rev-dep-a; pbt = ebit+cash*cy[y]*fr-(bk*.035+cv*.10+ls*.04)*fr
            lu = min(nlu, .8*max(0, ebit)); nlu += max(0, -ebit)-lu; l2 = min(nol, .8*max(0, pbt)); nol += max(0, -pbt)-l2
            T = T[1:]+[rev] if y < 3 else [rev]; tt = sum(T); pr = {k: pr[k]+(wc[k][y]-pr[k])/(N-h) for k in pr}; nn = sum(SG[k]*pr[k]*tt for k in pr); dn, nwc = nn-nwc, nn
            end = dt.date(2026, 12, 31) if y == 0 else dt.date(2026+y, [3, 6, 9, 12][h], [31, 30, 30, 31][h]) if N == 4 else dt.date(2026+y, 12, 31); t = max(0, ((end-D0).days-365*fr/2)/365)
            pv += (ebit-tx*(max(0, ebit)-lu)+dep+a-cp-dn)/(1+w)**t; cash += pbt-tx*(max(0, pbt)-l2)+dep+a+sb[y]*rev-dn-cp-sum(pay[k][y] for k in pay)/N+eq[y]/N
            if bear and y == 1: sh -= .270568/N      # the bond is paid in cash, so its shares go
            bk -= pay['bk'][y]/N; ls -= pay['ls'][y]/N; cv -= (pay['cv'][y]+conv[y])/N; sh += (sb[y]*rev+eq[y]/N)/(81800*px[y])
        R.append(tot)
        if y == 5: p5 = (x5*tot+cash-bk-cv-ls+oc)/sh
    g0 = min(.2, max(tg, R[10]/R[9]-1)); d = math.log(1+g0)-math.log(1+tg); nop = R[10]*tm*(1-tx); V = 0; lv = 1.
    for k in range(1, 11): gr = (1+tg)*math.exp(d*(1-k/10))-1; lv *= 1+gr; V += nop*lv*(1-gr/ro)/(1+w)**(k-.5)
    V += nop*lv*(1+tg)*(1-tg/ro)/(w-tg)/(1+w)**(10-.5); ev = pv+V/(1+w)**((dt.date(2036, 12, 31)-D0).days/365); eqv = ev+78421+53452-30372-1594+oc; q = 81800.
    for _ in range(80): q = (q+((eqv-(21550.214 if q <= 79648 else 0))/(20.876638+(.270568 if q > 79648 else 0)+.20521*max(0, 1-98785/q))))/2
    e = p5/(1+w)**((dt.date(2031, 12, 31)-D0).days/365); return q, e, .5*q+.5*e, p5, R[5]
if __name__ == '__main__':
    pub = json.loads((Path(__file__).parent/'data/processed/results.json').read_text())['V']
    for n in ('Bear', 'Base', 'Bull'): q, e, v, p5, s5 = case(n); print(f"{n}: cash flows {q:,.0f} (workbook {pub['dcf'][n]:,.0f}), 2031 sale {e:,.0f} ({pub['pvexit'][n]:,.0f}), value {v:,.0f} ({pub['val'][n]:,.0f}), price in 2031 {p5:,.0f} ({pub['p5'][n]:,.0f}), sales 2031 {s5:,.0f}")
