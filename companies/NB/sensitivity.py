"""Reruns the NioCorp sum (calc.py) with one thing changed at a time, in the other world, and with unrelated things drawn apart; each with and without the link between a yes and the market.
Writes data/processed/reruns.json, strict.json and event.json. Run it after any change in inputs.py, then build.py twice, then independent_check.py."""
import itertools, json, sys
from pathlib import Path
HERE = Path(__file__).parent; sys.path.insert(0, str(HERE)); import calc, inputs as I
S, PR, PX = I.S, I.S['prob'], I.S['price']; Y5 = calc.T[5]; tE = I.tq(5); YES = ('A0', 'A1', 'A2', 'stopA', 'nofund')
pick = lambda k, j: S[k][j] if isinstance(S[k], tuple) else S[k]; mean = lambda k: sum(PR[i]*pick(k, i) for i in range(3)); FLAT = {k: mean(k) for k in ('qA', 'qB', 'qL')}      # the same loan odds in every case
def zone(mid, lo, hi, p5, yrs=Y5):
    top = min(hi, p5/1.07**yrs); m = min(mid, top); b = min(lo, top*.75); return b, m, top, min(m*.75, b*.75), b
def sig(z): return 'Too dear' if PX > 1.25*z[2] else 'Watch' if PX > z[2] else 'Start buying' if PX > z[0] else 'Buy more'
def agg(L, r):
    """L: (weight, value function result). Weighted value, 2032 price, and the same on the day of a yes and without one."""
    a = dict.fromkeys(('v', 'p5', 'y', 'y5', 'n', 'n5', 'pa'), 0.0)
    for z, v in L:
        for k, w in v['w'].items():
            x = z*w*v['day'][k]/(1+r)**(v['t'][k]-tE); f = z*w*v['fut']['p5'][k]; s = 'y' if k in YES else 'n'; a['v'] += x/(1+r)**tE; a['p5'] += f; a[s] += x; a[s+'5'] += f
            if s == 'y': a['pa'] += z*w
    a['y'] /= max(1e-9, a['pa']); a['y5'] /= max(1e-9, a['pa']); a['n'] /= max(1e-9, 1-a['pa']); a['n5'] /= max(1e-9, 1-a['pa']); return a
def three(chg, prob, dr):
    L = []
    for i in range(3):
        o = dict(chg(i) if callable(chg) else chg or {}); o['wacc'] = o.get('wacc', S['wacc'])+dr; L.append((prob[i], calc.value(I.case(i, **o))))
    return L, o['wacc']
def blind(chg, prob, dr):
    """The other world: nobody can tell which market it is. One price for all new shares, and the mine is built in every market if the average is worth it."""
    L, r = three(chg, prob, dr); P = [I.case(i, **{**dict(chg(i) if callable(chg) else chg or {}), 'wacc': r}) for i in range(3)]
    for b, odds in (('A', lambda p: p['qA']*p['fund']), ('B', lambda p: p['qB']*p['qL']*p['fund'])):
        g = [z*odds(p) for (z, _), p in zip(L, P)]; J = [v['J'][b] for _, v in L]; E = sum(x*j['E'] for x, j in zip(g, J))/max(1e-9, sum(g)); Rg = J[0]['R1']/(1-S['disc']); N0 = J[0]['N0']; F = (E-Rg)/N0; ref = sum(x*v['U']['stop'+b]['v'] for x, (_, v) in zip(g, L))/max(1e-9, sum(g)); go = F > ref
        for (z, v), p, j in zip(L, P, J):
            N1 = N0+Rg/max(.01, F)
            for q in range(3): o = calc.path(p, j['M'][q], N1); v['day'][f'{b}{q}'] = o['F']; v['fut']['p5'][f'{b}{q}'] = o['px'][5]; v['w'][f'{b}{q}'] = odds(p)*go*p['pr'][q]
            v['w']['stop'+b] = odds(p)*(not go)
    return L, r
_M = {}
def apart(link, dr):
    """Scandium and the other metals drawn apart. The loan follows scandium (link) or nothing. How the building goes is apart already."""
    if (link, dr) in _M: return _M[link, dr]
    L = []
    for a, b in itertools.product(range(3), repeat=2):
        o = {k: pick(k, a) for k in ('p_sc', 'sc1', 'sc2', 'f_plan')}; o.update({k: pick(k, b) for k in ('p_nb', 's_ti', 'p_ti', 'p_nd', 'p_dy', 'p_tb', 'fade')}); o.update({k: pick(k, a) for k in ('qA', 'qB', 'qL')} if link else FLAT); L.append((PR[a]*PR[b], calc.value(I.case(0, **o, wacc=S['wacc']+dr))))
    _M[link, dr] = L, S['wacc']+dr; return _M[link, dr]
def pack(f):
    """Runs f at three discount rates. Returns the weighted value and the start ranges today, after a yes and without one."""
    m, lo, hi = (agg(*f(d)) for d in (0, .02, -.02)); z = zone(m['v'], lo['v'], hi['v'], m['p5']); y = zone(m['y'], lo['y'], hi['y'], m['y5'], Y5-tE); n = zone(m['n'], lo['n'], hi['n'], m['n5'], Y5-tE); return dict(m=m, z=z, y=y, n=n)
def full(lab, k, chg=None, prob=PR, f=None, b=False):
    f = f or (lambda d: three(chg, prob, d)); P = pack(f); L = f(0)[0]; v = [x['val'] for _, x in L] if len(L) == 3 and f.__name__ != 'bl' else [None]*3
    return dict(lab=lab, k=k, be=v[0], ba=v[1], bu=v[2], w=P['m']['v'], s0=P['z'][0], s1=P['z'][2], sig=sig(P['z']), ch=P['m']['pa'], yw=P['m']['y'], y0=P['y'][0], y1=P['y'][2], nw=P['m']['n'], n0=P['n'][0], n1=P['n'][2], ev='yes' if P['y'][2] >= PX else 'no', m0=P['z'][3], b=b)
STUDY = dict(p_sc=3443.0, sc1=1.0, sc2=1.0, p_nb=53.3, s_ti=1.0, p_ti=1.887, p_nd=138.4, p_dy=1308.0, p_tb=4523.0, dy0=1308.0, tb0=4523.0)
def table():
    T = [full('Today', 'base', b=True)]; a = lambda *x, **y: T.append(full(*x, **y)); bull = lambda **k: (lambda i: k if i == 2 else {})
    a('No link: the same loan odds in every case', 'nolink', FLAT); a('Half the link', 'half', lambda i: {k: (pick(k, i)+FLAT[k])/2 for k in FLAT})
    a('Loan certain by the end of 2027, and always closes', 'loan1', dict(qA=1.0, qB=0.0, fund=1.0)); a('No loan ever', 'loan0', dict(qA=0.0, qB=0.0)); a('Every approved loan closes', 'fund1', dict(fund=1.0)); a('Four in ten approved loans close', 'fund4', dict(fund=.4))
    for x in (10, 15, 20, 30, 35, 40): a(f'Bull odds {x}%', f'bull{x}', prob=((1-x/100)/2, (1-x/100)/2, x/100))
    a('Old case odds, 35 / 45 / 20', 'oldp', prob=(.35, .45, .20))
    a('Study prices, all sold, in every case', 'study', STUDY); a('Everything as the study says, always built on plan', 'all', dict(STUDY, pr=(1.0, 0.0, 0.0)))
    a('Every mine is built as planned', 'plan', dict(pr=(1.0, 0.0, 0.0))); a('Every mine is 25% over budget', 'avg', dict(pr=(0.0, 1.0, 0.0))); a('Bad building twice as likely (34%)', 'bad2', dict(pr=(.25, .41, .34)))
    a('Bull: scandium at $2,500', 'sc2500', bull(p_sc=2500.0)); a('Bull: scandium at $1,966', 'bsc', bull(p_sc=1966.0)); a('Bull: scandium at $3,443, as the study', 'sc3443', bull(p_sc=3443.0)); a('Bull: 75% of the scandium sold after 2035', 'sc75', bull(sc2=.75)); a('No scandium sold', 'sc0', dict(sc1=0.0, sc2=0.0))
    a('Bull: dysprosium and terbium fall to the reserve price', 'dylo', bull(p_dy=410.0, p_tb=1845.0)); a("Bull: dysprosium and terbium stay at today's US price", 'dyhi', bull(p_dy=1200.0, p_tb=4250.0)); a('Bull: niobium at $46', 'nb46', bull(p_nb=46.0))
    a('Building costs 10% more in every case', 'over10', dict(over=(.10, .35, .72))); a('Running costs 10% higher in every case', 'opx10', dict(opx=(.10, .20, .25)))
    a('After a refusal holders get the full cash that day', 'cashfull', dict(cashback=1.0)); a('After a refusal holders get 75% of the cash that day', 'cash75', dict(cashback=.75)); a('After a refusal holders get half the cash that day', 'cashhalf', dict(cashback=.5)); a('Cash is always returned or bought', 'ret1', dict(w_ret=1.0, w_kept=0.0)); a('Cash is always burned on a new plan that is worth nothing', 'burn1', dict(w_ret=0.0, w_kept=0.0, f_plan=0.0))
    a('No spending on site while waiting', 'nospend', dict(spend=[7.5]*17, site=[5.6]+[0]*17)); a('Spending at the top of the plan for as long as it waits', 'spendhi', dict(spend=[23.75]*17, site=[5.6]+[16.25]*17))
    a("First share sale at today's price, $2.47", 'raise1', dict(a=1.0)); a('First share sale at $5', 'raise5', dict(a=1.0, price=5.0)); a('No reserve for overruns asked for', 'buf0', dict(buf=0.0)); a('Loan of 50% of the budget', 'l50', dict(loan=.50))
    a('Discount rate 10%', 'r10', dict(wacc=.10)); a('Discount rate 14%', 'r14', dict(wacc=.14)); a('No inflation in prices and costs', 'inf0', dict(infl=0.0)); a('Prices and costs rise 3% a year', 'inf3', dict(infl=.03))
    def bl(d): return blind(None, PR, d)
    a('Other world: nobody can tell the market, everybody pays the same price', 'blind', f=bl)
    for k, lab, link in (('strict', 'Stricter test: scandium and the other metals drawn apart, loan follows scandium', 1), ('strictn', 'Stricter test, no link', 0)): a(lab, k, f=lambda d, link=link: apart(link, d))
    x = (S['cash0']-20)/150.0; T.append(dict(lab='The board hands back all cash now, after $20M of costs', k='hand', be=x, ba=x, bu=x, w=x)); return T
if __name__ == '__main__':
    P = HERE/'data/processed'; T = table(); D = {x['k']: x for x in T}; v = [D['base'][k] for k in ('be', 'ba', 'bu')]; r2 = lambda x: round(x, 2)
    (P/'reruns.json').write_text(json.dumps(dict(calc=dict(zip(I.CASES, v)), table=T), indent=1)); b, s, sn = D['base'], D['strict'], D['strictn']; ev = b['sig'] == 'Too dear' and b['y1'] >= PX
    for f in ('event.json', 'strict.json'): (HERE/f).unlink(missing_ok=True)
    if ev: (HERE/'event.json').write_text(json.dumps(dict(what='Decision by the US export bank (EXIM) on the loan of about $1.2 billion for Elk Creek', when='the chief executive speaks of early 2027. The rules do not allow it before about March 2027. I test it at the end of 2027, when the sales partner may leave', by='2027-12-31', chance=r2(b['ch']), win=[r2(b['y0']), r2(b['y1'])], lose=[r2(b['n0']), r2(b['n1'])]), indent=1))
    if ev or b['sig'] != 'Too dear': (HERE/'strict.json').write_text(json.dumps(dict(weighted=r2(s['w']), start=[r2(s['s0']), r2(s['s1'])], more=[r2(s['m0']), r2(s['s0'])], why=f"I draw scandium and the other metals apart. How the building goes is apart in both versions. The loan follows scandium only. After an approval the stricter range would be ${s['y0']:.2f} to ${s['y1']:.2f}, and ${sn['y0']:.2f} to ${sn['y1']:.2f} if the loan says nothing about the market.", after_approval=[r2(s['y0']), r2(s['y1'])], after_approval_no_link=[r2(sn['y0']), r2(sn['y1'])]), indent=1))
    print(' '*76, 'bear   base   bull   wtd | start range | yes: odds, value, range | no: range')
    for x in T: print(x['lab'][:75].ljust(76), *[f"{x[k]:6.2f}" if x.get(k) is not None else '   -  ' for k in ('be', 'ba', 'bu', 'w', 's0', 's1', 'ch', 'yw', 'y0', 'y1', 'n0', 'n1')], x.get('sig', ''), x.get('ev', ''))
