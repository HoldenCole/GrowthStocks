"""The mine and the tree of outcomes for NioCorp, in plain Python. The workbook does the same sum with live formulas; independent_check.py compares the two.
US$ millions, fiscal years to 30 June, money of the day (prices and costs rise with inflation)."""
import datetime as dt
VAL = dt.date(2026, 12, 24); NY = 49; Y0 = 2027; YRS = [Y0+i for i in range(NY)]
T = [(dt.date(y, 6, 30)-VAL).days/365 for y in YRS]; MID = [T[0]/2]+[t-.5 for t in T[1:]]
when = lambda d: (dt.date(*d)-VAL).days/365
PROD = ('nb', 'sc', 'ti', 're'); MACRS = (.1429, .2449, .1749, .1249, .0893, .0892, .0893, .0446)

def result(p, j):
    """The inputs of a case with one building result: 0 as planned, 1 average, 2 bad."""
    q = dict(p); q.update({k: p[k][j] for k in ('over', 'opx', 'grace', 'build', 'prod')}); q['plan'] = p['build'][0]; return q
def mine(p, c, cash0, credit, tclose, study=False):
    """One mine, closed in fiscal column c. Returns yearly rows and W: the worth of all dividends at closing, less later share sales."""
    r = p['wacc']; g = p['infl']; o = {k: [0.0]*NY for k in ('nb', 'sc', 'ti', 're', 'rev', 'op', 'roy', 'eb', 'sus', 'ovh', 'capex', 'fee', 'idc', 'intp', 'dep', 'tax', 'wc', 'draw', 'rep', 'raise', 'dist', 'debt', 'cash', 'arr', 'ii', 'miss')}
    ix = [(1+g)**i for i in range(NY)]; b = lambda y: p['build'][y-c] if 0 <= y-c < len(p['build']) else 0
    def pr(y):
        k = y-c
        if k < 0: return 0
        return p['prod'][k] if k < len(p['prod']) else p['prod'][-1]
    first = next(y for y in range(NY) if pr(y) > 0); lastp = min(NY-1, first+p['life']-1)
    P = [pr(y) if y <= lastp else 0 for y in range(NY)]; g_ = c+p['grace']      # last year in which interest is added to the loan
    L0 = p['loan']*p['capex']; pl = lambda y: p.get('plan', p['build'])[y-c] if 0 <= y-c < len(p.get('plan', p['build'])) else 0
    ends = [y for y in range(NY) if pl(y) > 0]; R1 = max(0, sum(pl(y)*p['capex']*ix[y] for y in ends)-credit+sum(p['ovh']*ix[y]*(p['part'] if y == c else 1) for y in ends)+p['buf']*p['capex']+p['minb']-L0-cash0) if not study else 0
    cash = cash0+R1; debt = arr = nol = 0.0; used = 0.0; cred = p['itc']; nol = p['nol']; prev = 0; D = [0.0]*(NY+10); o['raise'][c] = 0
    caps = [b(y)*(p['capex']*(1+p['over'])*ix[y]-credit) for y in range(NY)]; tot = sum(caps)
    due = 0
    for y in range(NY):
        if y < c: continue
        sh = p['sc1'] if YRS[y] < 2036 else p['sc2']; q = P[y]
        o['nb'][y] = q*p['q_nb']*p['p_nb']*ix[y]/1e3*(1-p['com_nb']); o['sc'][y] = q*p['q_sc']*sh*p['p_sc']*ix[y]/1e3*(1-p['com']); o['ti'][y] = q*p['q_ti']*p['s_ti']*p['p_ti']*ix[y]/1e3*(1-p['com'])
        o['re'][y] = q*(p['q_nd']*p['p_nd']+p['q_dy']*fade(p, 'dy', y)+p['q_tb']*fade(p, 'tb', y))*ix[y]/1e3*(1-p['com'])
        rev = o['rev'][y] = sum(o[k][y] for k in PROD); op = o['op'][y] = p['ore']*p['unit']*(1+p['opx'])*ix[y]*(p['fix']+(1-p['fix'])*q) if q > 0 else 0
        roy = o['roy'][y] = p['roy']*max(0, rev-op); eb = o['eb'][y] = rev-op-roy; sus = o['sus'][y] = p['sus']/40*ix[y]*q+(p['clo']*ix[y] if y == lastp else 0)
        ovh = o['ovh'][y] = p['ovh']*ix[y]*(p['part'] if y == c else 1) if y <= lastp else 0; ii = o['ii'][y] = p['cy']*cash*(p['part'] if y == c else 1); cap = o['capex'][y] = caps[y]; wc = o['wc'][y] = p['wc']*(rev-prev); prev = rev
        if q > 0:
            j = y-first; o['dep'][y] = (MACRS[j]*tot if j < 8 else 0)+sus
        fee = idc = intp = rep = draw = rs = 0
        if y <= g_:                       # building: own money first, then the loan, then new shares
            minc = p['minb'] if y < g_ else p['minb']; pre = eb-ovh-sus-wc+ii; need = cap-pre; own = min(max(0, need), max(0, cash-minc)); rest = need-own
            draw = min(max(0, rest), L0-used); rs = max(0, rest-draw); used += draw; fee = p['fee']*draw; idc = p['rate']*(debt+draw/2); debt += draw+fee+idc; cash = cash-need+draw+rs
            tb = eb+ii-ovh-o['dep'][y]; t = tax(p, o, y, tb, nol, cred); nol, cred = t[1], t[2]; o['tax'][y] = t[0]; cash -= t[0]; due = debt/p['nrep']
        else:
            it = p['rate']*debt; tb = eb+ii-ovh-o['dep'][y]-it; t = tax(p, o, y, tb, nol, cred); nol, cred = t[1], t[2]; o['tax'][y] = t[0]
            av = cash+ii+eb-ovh-sus-wc-t[0]; intp = min(it, max(0, av)); debt += it-intp; av -= intp; o['miss'][y] = it-intp
            if av < 0: debt -= av; av = 0
            want = min(debt, due+arr) if debt > 0 else 0; rep = min(want, av); debt -= rep; av -= rep; arr = max(0, want-rep) if debt > 1e-6 else 0
            keep = (p['minb']+.5*min(debt, due)*(1+p['rate'])) if y < lastp else 0; dist = max(0, av-keep) if arr < 1e-6 else 0; o['dist'][y] = dist; cash = av-dist
        for k, v in dict(fee=fee, idc=idc, intp=intp, rep=rep, draw=draw, cash=cash, debt=debt, arr=arr).items(): o[k][y] = v
        o['raise'][y] = rs
    o['R1'] = R1; o['first'] = first; d = p['disc']; dcf = lambda t0, k, y1=0: sum(o[k][y]/(1+r)**(MID[y]-t0) for y in range(NY) if MID[y] > t0 and y >= y1)
    o['W'] = dcf(tclose, 'dist')-dcf(tclose, 'raise')/(1-d); o['dcf'] = dcf; o['c'] = c; return o
def fade(p, k, y):
    """Dysprosium and terbium: a straight line from today's US price to the end price of the case."""
    return p[k+'0']+(p['p_'+k]-p[k+'0'])*min(1, y/p['fade']) if 'fade' in p else p['p_'+k]
def close(p, c, q, cash0, credit, ref):
    """The closing day. Everybody sees the market, nobody sees how the building will go. New shares are sold at the average worth; if that is below the refusal value, the board stops."""
    t = p['tq'](q); d = p['disc']; M = [mine(result(p, j), c, cash0, credit, t) for j in range(3)]; E = sum(w*max(0, m['W']) for w, m in zip(p['pr'], M)); Rg = M[0]['R1']/(1-d); N0 = p['n0']*(1+p['staff'])**t; a = p.get('a', 0); Pm = p['price']
    if a: b = 1-a; A_, B_, C_ = b*N0, a*Pm*N0+Rg-b*E, -E*a*Pm; F = (-B_+(B_*B_-4*A_*C_)**.5)/(2*A_) if a < 1 else E*Pm/(Pm*N0+Rg)
    else: F = (E-Rg)/N0
    iss = max(.01, a*Pm+(1-a)*F); return dict(M=M, E=E, F=F, iss=iss, N0=N0, N1=N0+Rg/iss, R1=M[0]['R1'], build=int(F > ref) if 'build_always' not in p else 1, t=t)
def path(p, o, N1):
    """Worth of a share at closing, and its price path with dividends received, for one building result."""
    W, c, d, dcf = o['W'], o['c'], p['disc'], o['dcf']; o['F'] = extra(p, max(0, W)/N1, N1); live = 1; o['live'] = [1]*NY
    for y in range(NY):
        if W <= 0 and y > c and (o['raise'][y] > 1e-9 or o['miss'][y] > 1e-9): live = 0      # worth nothing: the lender takes the plant in the first year it needs new money or misses interest
        o['live'][y] = live
    N = N1; o['N'] = [0.0]*NY; o['px'] = [0.0]*NY; cum = 0
    for y in range(c, NY):
        V = dcf(T[y], 'dist', y+1)-dcf(T[y], 'raise', y+1)/(1-d)
        if o['raise'][y] and W > 0: N = N*(1+o['raise'][y]/(1-d)/max(1e-9, V)) if V > 0 else N   # sold at that day's worth
        cum += o['dist'][y]/N; o['N'][y] = N; o['px'][y] = (max(0, V)/N+cum) if W > 0 else 0
    return o
def extra(p, F, N):
    """Options, 2023 warrants and earnout shares, each only when the price is above its strike."""
    if F > 3.64: F = (F*N+5.039*3.64)/(N+5.039); N += 5.039
    if F > 12: F = F*N/(N+1.696); N += 1.696
    if F > 15: F = F*N/(N+1.696)
    return F
def tax(p, o, y, tb, nol, cred):
    dpl = min(.5*max(0, tb), .22*(o['nb'][y]+o['ti'][y])+.14*(o['sc'][y]+o['re'][y])) ; t = tb-dpl
    if t < 0: return 0.0, nol-t, cred
    u = min(nol, t); t -= u; st = p['t_st']*t; c = min(cred, st); return p['t_fed']*t+st-c, nol-u, cred-c

def refused(p, C, q0):
    """What holders get after a refusal or a stop at the end of quarter q0 with C in the bank, quarter by quarter: cash returned or bought, kept, or burned on a new plan."""
    t0 = p['tq'](q0); N = p['n0']*(1+p['staff'])**t0; g = p['cy']/4; rows = {}
    if 'cashback' in p: x = p['cashback']*C/N; return dict(v=x, at=lambda t: x)      # a test: that share of the cash, that day
    for k, run in (('ret', p['leanq']), ('kept', p['leanq']), ('plan', p['planq'])):
        c = C; rows[k] = [C]; used = 0      # used: spent on the plan itself, never more than the cash there is
        for n in range(1, 21): have = c*(1+g); x = min(have, p['slimq'] if n <= 2 else run); c = have-x; used += x if n > 2 else 0; rows[k].append(c)
    n = p['nret']; pay = dict(ret=(n, max(0, rows['ret'][n]-p['retc'])/(N+3.392)), kept=(20, rows['kept'][20]/N), plan=(20, (rows['plan'][20]+p['f_plan']*used)/N))
    w = dict(ret=p['w_ret'], kept=p['w_kept'], plan=1-p['w_ret']-p['w_kept']); at = lambda t: sum(w[k]*v/(1+p['rb'])**max(0, p['tq'](q0+m)-t) for k, (m, v) in pay.items())
    return dict(pay=pay, w=w, v=at(t0), at=at, rows=rows, N=N)

def runway(p):
    """Cash at each quarter end from Sept 2026 if no share is sold and no loan closes."""
    c = p['cash0']; out = [c]
    for s in p['spend']: c += c*p['cy']/4-s; out.append(c)
    return out
QE = lambda i: (2026+(8+3*i)//12, (8+3*i) % 12+1)      # quarter end i (0 = Sept 2026): (year, month)

def value(p):
    R = runway(p); r = p['wacc']; q = p['q_close']; site = lambda n: sum(p['site'][:n+1]); UQ = dict(no=5, nofund=9, stopA=q, late=13, stopB=q+8, latenf=17)
    U = {k: refused(p, R[i], i) for k, i in UQ.items()}; J = dict(A=close(p, p['c'], q, R[q], site(q), U['stopA']['v']), B=close(p, p['c']+2, q+8, R[q+8], site(q+8), U['stopB']['v'])); f = p['fund']; qA, qB, qL = p['qA'], p['qB'], p['qL']
    w = dict(no=1-qA-qB, nofund=qA*(1-f), stopA=qA*f*(1-J['A']['build']), late=qB*(1-qL), stopB=qB*qL*f*(1-J['B']['build']), latenf=qB*qL*(1-f)); v = {k: U[k]['v'] for k in U}; t = {k: p['tq'](i) for k, i in UQ.items()}; fut = {n: {k: U[k]['at'](T[y]) for k in U} for n, y in (('p5', 5), ('p10', 10))}
    for b, g in (('A', qA*f), ('B', qB*qL*f)):
        for j in range(3):
            k = f'{b}{j}'; o = path(p, J[b]['M'][j], J[b]['N1']); w[k] = g*J[b]['build']*p['pr'][j]; v[k] = o['F']; t[k] = J[b]['t']; fut['p5'][k] = o['px'][5]; fut['p10'][k] = o['px'][10]
    pv = {k: v[k]/(1+r)**t[k] for k in v}; return dict(val=sum(w[k]*pv[k] for k in w), w=w, pv=pv, day=v, t=t, J=J, U=U, R=R, p5=sum(w[k]*fut['p5'][k] for k in w), p10=sum(w[k]*fut['p10'][k] for k in w), fut=fut)
