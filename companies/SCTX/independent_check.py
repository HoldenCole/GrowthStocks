"""Second calculation of the Scribe value in plain Python, separate from the workbook formulas. Also runs every what-if and writes data/processed/reruns.json.
The tree, the same in every case: first human data are good, mixed or bad. Mixed data turn good a year later or do not. After good data a buyer comes within two years or the company goes on alone to the end of the second trial, then sells or licenses the drug.
Trial odds, cash, new shares and their price are the same in all cases. The cases differ in what the FDA wants, how many people choose a one-time treatment, Scribe's share and the price."""
import copy, itertools, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import inputs as I
CASES = I.CASES; W_ = lambda p, x: sum(a*b for a, b in zip(p, x))

def table(s, w, d):                 # one drug, first full year of sales = yl + d. Worth at the end of the second trial
    L = s['yl']+d; T = I.VAL.year+1+I.TD-.015+I.T2-0+d; o = []; prev = 0; nol = 0
    for y in range(I.Y0, I.YN+1):
        f = (1+s['inf'])**(y-2026); k = y-L; e = (1-s['tail'])**max(0, y-s['yend'])
        n = 1000*s['pool']*s['starts']*s['ot']*s['sh']*(0 if k < 0 else I.RAMP[min(k, 6)])*e
        us = n*s['px']*f; ww = us*(1+s['xus']); cv = s['cva']/I.CVN*f if 0 <= k < I.CVN else 0
        fx = s['fix']*f*e*(0 if k < -1 else .5 if k < 0 else .7 if k < 2 else 1); eb = ww*(1-s['cogs']-s['roy']-s['sv'])-fx-cv
        use = min(nol, max(0, eb)); nol += max(0, -eb)-use; tx = s['tax']*(max(0, eb)-use); cf = eb-tx-s['wc']*(ww-prev); prev = ww
        j = y-(L-4); c3 = (s['p3c']+s['cvb'])*I.P3W[j]*f if 0 <= j < 4 else 0
        o.append(dict(y=y, n=n, us=us, ww=ww, eb=eb, tx=tx, cf=cf, c3=c3, df=(1+w)**-(y+.5-T)))
    post = sum(x['cf']*x['df'] for x in o); c3 = sum(x['c3']*x['df'] for x in o); sal = sum(x['ww']*x['df'] for x in o)
    v3 = max(0, s['p3']*s['pa']*post-c3)
    return dict(o=o, post=post, c3=c3, v3=v3, roy=I.DEAL*v3/(s['p3']*s['pa']*sal), peak=max(x['ww'] for x in o), T=T)

def run(sca=None, dw=0, P0=None, **k):
    old = {a: getattr(I, a) for a in k}
    for a, b in k.items(): setattr(I, a, b)
    try: return _run(sca or I.SCAL, dw, P0 or I.PRICE)
    finally:
        for a, b in old.items(): setattr(I, a, b)
def _run(sca, dw, price):
    S = sca if isinstance(sca, list) else [{a: v[i] for a, v in sca.items()} for i in range(3)]; p = [s['prob'] for s in S]; w = S[0]['wacc']+dw; g = 1+w; q = 1+I.STAFF
    N0 = I.BASIC; c1 = I.CASH0-I.SPA; pg_ = price*I.R1K; n1 = I.R1/(pg_*(1-I.FEE)); Ng = N0*q**I.TD+n1; Nm = N0*q**(I.TD+1)+n1
    c2 = c1+I.R1-sum(I.SPG)+I.INT+I.R2; cm = c2-I.SPM; bad = I.FAILR*c1/(N0*q**I.TD); badl = I.FAILR*(c1-I.SPM)/(N0*q**(I.TD+1)); stopc = I.R1-I.SPG[0]-I.SPG[1]/2+5   # cash a year after good data, against the day of the data
    A = [table(s, w, 0) for s in S]; B = [table(s, w, 1) for s in S]
    eq = lambda s, t, c: (s['p2']*(c-I.LIAB+I.DEAL*t['v3']+s['plat']*g**I.T2)+(1-s['p2'])*I.FAILR*c)   # all shares at the end of the second trial, by the odds
    E, EM = [eq(s, t, c2) for s, t in zip(S, A)], [eq(s, t, cm) for s, t in zip(S, B)]
    pay = (1-I.FEE)*W_(p, E)/g**1.5; Nx = Ng*q**1.5; nb = I.R2*Nx/(pay-I.R2) if pay > 1.05*I.R2 else None; nm = I.R2/(pg_*g**1.5*(1-I.FEE)); n2 = I.MKW*nm+(1-I.MKW)*(nb if nb else nm)
    out = []
    for i, s in enumerate(S):
        def node(t, e, c, N):       # a share on the day of good data. ps = the board stops a year later, when the FDA has said what it wants
            st = I.FAILR*(c+stopc)/(N*q); al = (1-s['ps'])*e/g**I.T2/(N*q**I.T2+n2)+s['ps']*st/g; vg = max(0, s['p2']*t['v3']/g**I.T2-I.P2C/g**1.5); return dict(al=al, st=st, vg=vg, bs=max(al, (c+I.R1-I.LIAB+vg+s['plat'])/N))
        G, M = node(A[i], E[i], c1, Ng), node(B[i], EM[i], c1-I.SPM, Nm); pb, pg, pm, pl = s['pb'], s['pg'], s['pm'], s['pl']; d = g**-I.TD; dm = g**-(I.TD+1)
        F = {'gb': (pg*pb, G['bs']*d, I.TD+1), 'ga': (pg*(1-pb), G['al']*d, 99), 'mb': (pm*pl*pb, M['bs']*dm, I.TD+2), 'ma': (pm*pl*(1-pb), M['al']*dm, 99), 'mx': (pm*(1-pl), badl*dm, I.TD+1), 'bad': (1-pg-pm, bad*d, I.TD)}
        core = v = sum(a*b for a, b, _ in F.values()); bid = I.BIDP*I.TD; bids = bid*I.BIDX*v; opt = (1-bid)*v+bids
        for n, k in I.OPTS:
            if opt > k: opt = (opt*N0+n*k)/(N0+n)
        def at(Y): return sum(a*b*(g**min(t, Y)*1.07**max(0, Y-t)) for a, b, t in F.values())*opt/core
        out.append(dict(val=opt, core=core, bids=bids, F=F, p5=at(5.02), p10=at(10.02), G=G, M=M, A=A[i], B=B[i], E=E[i], s=s))
    return dict(o=out, p=p, w=w, v=W_(p, [x['val'] for x in out]), N0=N0, n1=n1, Ng=Ng, Nm=Nm, n2=n2, nb=nb, N2=Ng*q**I.T2+n2, c1=c1, c2=c2, cm=cm, bad=bad, badl=badl, pg_=pg_)

T5 = (__import__('datetime').date(2031, 12, 31)-I.VAL).days/365.25
def rule(lo, mid, hi, p5, yrs):
    top = min(hi, p5/1.07**yrs); bot = min(lo, .75*top); return dict(start=[bot, min(mid, top), top], more=[bot*.75, min(mid*.75, bot), bot])
def ranges(sca=None, **k):
    r = {d: run(sca, dw=d, **k) for d in (I.DW, 0, -I.DW)}; m = r[0]; p5 = W_(m['p'], [x['p5'] for x in m['o']])
    return dict(rule(r[I.DW]['v'], m['v'], r[-I.DW]['v'], p5, T5), v=m['v'], cases=[x['val'] for x in m['o']])
def after(ev, sca=None, **k):
    """My range on the day after an event. good / mixed / bad = first human data. late = mixed data that turn good a year later. ph2 / ph2x = the second trial works or fails, if no buyer came first."""
    out = {}
    for d in (I.DW, 0, -I.DW):
        r = run(sca, dw=d, **k); g = 1+r['w']; q = 1+I.STAFF; v = []; a = []
        for x in r['o']:
            s, G, M = x['s'], x['G'], x['M']
            if ev == 'good': z, c, y = s['pb']*G['bs']+(1-s['pb'])*G['al'], s['pg'], I.TD
            elif ev == 'late': z, c, y = s['pb']*M['bs']+(1-s['pb'])*M['al'], s['pm']*s['pl'], I.TD+1
            elif ev == 'mixed': z, c, y = (s['pl']*(s['pb']*M['bs']+(1-s['pb'])*M['al'])+(1-s['pl'])*r['badl'])/g, s['pm'], I.TD
            elif ev == 'bad': z, c, y = r['bad'], 1-s['pg']-s['pm'], I.TD
            else:
                win = ev == 'ph2'; y = I.TD+I.T2; c = s['pg']*(1-s['pb'])*(1-s['ps'])*(s['p2'] if win else 1-s['p2']); z = (r['c2']-I.LIAB+I.DEAL*x['A']['v3']+s['plat']*g**I.T2 if win else I.FAILR*r['c2'])/r['N2']
            for n, k_ in I.OPTS:
                if z > k_: z = (z*r['N0']+n*k_)/(r['N0']+n)
            v.append(z); a.append(c)
        out[d] = (W_(r['p'], v), W_(r['p'], a), y, v)
    lo, mid, hi = out[I.DW][0], out[0][0], out[-I.DW][0]; t = out[0][2]
    z = rule(lo, mid, hi, mid*(1.11/1.07)**max(0, T5-t) if ev not in ('bad', 'ph2x') else hi, 0); return dict(z, chance=out[0][1], t=t, mid=mid, hi=hi, cases=out[0][3])
def sc(**kw):
    S = copy.deepcopy(I.SCAL)
    for k, v in kw.items(): S[k] = v if isinstance(v, list) else [v]*3
    return S
def mul(**kw):
    S = copy.deepcopy(I.SCAL)
    for k, f in kw.items(): S[k] = [x*f for x in S[k]]
    return S
def bullw(x): b = I.SCAL['prob']; return sc(prob=[(1-x)*b[0]/(b[0]+b[1]), (1-x)*b[1]/(b[0]+b[1]), x])
def goodp(x): r = (1-x)/.5; return sc(pg=x, pm=.2*r)      # the rest keeps its 2 to 3 split
def SPEC():
    b = I.SCAL
    return [('base', 'As published', {}, {}), ('pg1', 'The first human data are good for sure', goodp(1.), {}), ('pg+', 'Good first data 60%', goodp(.6), {}), ('pg-', 'Good first data 40%', goodp(.4), {}),
        ('p2+', 'Second trial works 77%', sc(p2=.77), {}), ('p2-', 'Second trial works 57%', sc(p2=.57), {}), ('p3+', 'Final trials work 80%', sc(p3=.80), {}), ('p3-', 'Final trials work 60%', sc(p3=.60), {}), ('l33', 'Later odds 33% in all, as before the review', sc(p2=.60, p3=.65), {}),
        ('rec', 'Later odds as gene therapy in general (39%, 50%, 100%)', sc(p2=.386, p3=.5, pa=1.), {}), ('hrt', 'Later odds as heart drugs in general (21%, 55%, 83%)', sc(p2=.21, p3=.552, pa=.825), {}), ('ldl', 'Later odds as PCSK9 drugs that had halved LDL in people (45% in all)', sc(p2=.72, p3=.72, pa=.87), {}),
        ('cv0', 'No heart outcome trial is ever paid for by the owner', sc(cvb=0., cva=0.), {}), ('cvb', 'The FDA wants the outcome trial before any approval, in every case', sc(cvb=[500, 400, 450], cva=0., yl=[2037, 2038, 2037]), {}), ('lag+', 'Sales start two years later in every case', sc(yl=[2039, 2037, 2036]), {}), ('lag-', 'Sales start one year sooner', sc(yl=[2036, 2034, 2033]), {}),
        ('ot+', 'A third more people choose one-time treatment', mul(ot=4/3), {}), ('ot-', 'A third fewer', mul(ot=2/3), {}), ('sh+', "Scribe's share, or the net price, a quarter higher", mul(sh=1.25), {}), ('sh-', "Scribe's share, or the net price, a quarter lower", mul(sh=.75), {}),
        ('b30', 'Bull 30%', bullw(.30), {}), ('b10', 'Bull 10%', bullw(.10), {}), ('list', 'Weights as the list of 15 later drugs has them: bear 53%, base 13%, bull 33%', sc(prob=[8/15, 2/15, 5/15]), {}),
        ('buy0', 'No buyer, before or after the data', sc(pb=0.), dict(BIDP=0.)), ('buy40', 'Buyer after good data 40%', sc(pb=.4), {}), ('bid0', 'No buyer before the data', {}, dict(BIDP=0.)), ('st0', 'The board never stops early', sc(ps=0.), {}), ('st1', 'In the bear and middle cases the board always stops in 2028', sc(ps=[1., 1., 0.]), {}), ('vrv', 'Sales cut until my tables give what Lilly paid for Verve', mul(px=vfit(VPAID)), {}), ('deal1', 'The drug fetches its full worth after the second trial', {}, dict(DEAL=1.)), ('deal7', 'It fetches 70% of its worth', {}, dict(DEAL=.7)),
        ('r1', 'New shares after good data at today\'s price', {}, dict(R1K=1.)), ('r2', 'New shares after good data at 1.6 times today', {}, dict(R1K=1.6)), ('mk0', 'The later share sale always at my own value', {}, dict(MKW=0.)), ('mk1', 'The later share sale always at the market path', {}, dict(MKW=1.)), ('sp+', 'Spending after good data another tenth higher', {}, dict(SPG=[x*1.1 for x in I.SPG])), ('sp-', 'Spending after good data a sixth lower, as before the review', {}, dict(SPG=[x/1.2 for x in I.SPG])),
        ('f1', 'After bad data the stock trades at its cash', {}, dict(FAILR=1.)), ('f6', 'After bad data it trades at 60% of its cash', {}, dict(FAILR=.6)), ('pl0', 'Other programs and partners worth nothing', sc(plat=0.), {}), ('pl2', 'Other programs and partners worth twice as much', mul(plat=2), {}), ('w9', 'Discount rate 9%', sc(wacc=.09), {}), ('w13', 'Discount rate 13%', sc(wacc=.13), {})]
def runs():
    return [(k, lab, (lambda z: z['cases']+[z['v'], z['start'][2], z['start'][0]])(ranges(S or None, **kw)), after('good', S or None, **kw)['start'][2]) for k, lab, S, kw in SPEC()]
def solve(f, lo, hi, target, n=30):
    if (f(hi)-target)*(f(lo)-target) > 0: return None
    up = f(hi) > f(lo)
    for _ in range(n):
        m = (lo+hi)/2
        if (f(m) < target) == up: lo = m
        else: hi = m
    return (lo+hi)/2
def flips():
    P = I.PRICE; o = {}
    for k, lab, S, lo, hi, mine in (('pg', 'Good first data', goodp, .0, 1., .5), ('later', 'Odds of approval after good data, all steps', lambda x: sc(p2=(x/.85)**.5, p3=(x/.85)**.5), .1, .8, .67*.70*.85), ('bull', 'Weight of the bull case', bullw, .0, .9, .20), ('sales', 'Sales in every year (patients, share or price), times mine', lambda x: mul(px=x), .3, 5, 1)):
        q = lambda i, t: solve(lambda x: (lambda z: [z['start'][2]*1.25, z['start'][2], z['start'][0], z['v']][i])(ranges(S(x))), lo, hi, t, 22)
        o[k] = dict(label=lab, event=solve(lambda x: after('good', S(x))['start'][2], lo, hi, P, 22), watch=q(0, P), start=q(1, P), more=q(2, P), fair=q(3, P), mine=mine)
    return o
def dist(r):                        # every end point: (chance, worth today a share). The second trial and the final trials are opened up
    pts = []; g = 1+r['w']; q = 1+I.STAFF
    for p, x in zip(r['p'], r['o']):
        s = x['s']; ad = x['val']-x['core']
        for k, (a, b, _) in x['F'].items():
            if k in ('ga', 'ma'):
                c, t, N, y = (r['c2'], x['A'], r['N2'], I.TD+I.T2) if k == 'ga' else (r['cm'], x['B'], r['Nm']*q**I.T2+r['n2'], I.TD+1+I.T2)
                pts.append((p*a*s['ps'], x['G' if k == 'ga' else 'M']['st']/g**(y-2)+ad))
                for h, e in ((s['p2'], c-I.LIAB+I.DEAL*t['v3']+s['plat']*g**I.T2), (1-s['p2'], I.FAILR*c)): pts.append((p*a*(1-s['ps'])*h, e/N/g**y+ad))
            else: pts.append((p*a, b+ad))
    return pts
def mixes():
    G = [('yl', 'cvb', 'cva', 'p3c', 'ps'), ('starts', 'ot'), ('sh', 'px', 'xus', 'cogs', 'fix'), ('plat',)]; pr = I.SCAL['prob']; S = []
    for mx in itertools.product(range(3), repeat=len(G)):
        s = {k: v[1] for k, v in I.SCAL.items()}; z = 1
        for gr, i in zip(G, mx): z *= pr[i]; s.update({k: I.SCAL[k][i] for k in gr})
        s['prob'] = z; S.append(s)
    return S
def idea(odds=None):                # the same ranges if the big idea counted at my odds of it. The odds rise after good data, because approval needs them
    F = I.FRONT; o = I.FRONT_ODDS if odds is None else odds; pv = F['rev']*F['margin']*F['mult']/F['shares']/1.11**F['years']; r = {d: run(dw=d) for d in (I.DW, 0, -I.DW)}; m = r[0]; mix = lambda a, x=1.: (1-o)*a+o*pv*x
    z = rule(mix(r[I.DW]['v']), mix(m['v']), mix(r[-I.DW]['v']), mix(W_(m['p'], [x['p5'] for x in m['o']]), 1.11**T5), T5); s = I.SCAL; q = o/(s['pg'][0]+s['pm'][0]*s['pl'][0]); g = after('good'); mid = (1-q)*g['mid']+q*pv*1.11**I.TD
    lift = q*pv*1.11**I.TD; x = m['o'][2]; t = x['A']; have = (m['c2']-I.LIAB+I.DEAL*(t['post']-t['c3'])+x['s']['plat']*1.11**I.T2)/m['N2']/1.11**(I.TD+I.T2)   # a share today in the bull case with the drug approved: already counted
    add = lambda p_: o*(p_-have); return dict(have=have, net=add(pv), net11=add(pv*11/F['mult']), v_net=m['v']+add(pv), good_net=g['start'][2]+q*(pv-have)*1.11**I.TD, pv=pv, odds=o, v=mix(m['v']), start=z['start'], good_top=min((1-q)*g['hi']+lift, mid*(1.11/1.07)**(T5-I.TD)))
VERVE = dict(yl=[2034, 2032, 2031], sh=[.5]*3)     # the same drug tables for the leader in mid-2025
VPAID = 10.50*89.14-497.1      # Lilly, June 2025: $10.50 a share on 89.14m shares, less cash of 497.1. About 439. Up to $3.00 a share more later
def vfit(target): return solve(lambda x: W_(I.SCAL['prob'], verve(x)), .3, 3, target)      # sales, times mine, at which my tables give the price paid for Verve
def verve(x=1.):
    S = [{a: v[i]*(x if a == 'px' else 1) for a, v in sc(**VERVE).items()} for i in range(3)]; old = I.VAL; I.VAL = __import__('datetime').date(2024, 12, 24)
    try: T = [table(s, .11, 0) for s in S]
    finally: I.VAL = old
    return [max(0, s['p2']*t['v3']/1.11**I.T2-I.P2C/1.11**1.5) for s, t in zip(S, T)]
if __name__ == '__main__':
    r = run(); z = ranges(); EV = {k: after(k) for k in ('good', 'mixed', 'bad', 'late', 'ph2', 'ph2x')}; RU = runs(); FL = flips(); MX = mixes(); ST = ranges(MX); SG = after('good', MX); SB = after('bad', MX); D = dist(r); VV = verve(); P = I.PRICE; f = lambda x: round(x, 2) if isinstance(x, float) else x
    out = dict(base=z, runs=RU, after=EV, flips=FL, strict=dict(ST, cases=None), strict_good=dict(SG, cases=None), half=sum(a for a, b in D if b < P/2), up=sum(a for a, b in D if b > P), dbl=sum(a for a, b in D if b > 2*P), nil=sum(a for a, b in D if b < 1), sumd=sum(a*b for a, b in D), idea=idea(), dist=D, verve=VV+[W_(I.SCAL['prob'], VV)], vpaid=VPAID, vfit=vfit(VPAID), vfit_half=vfit(VPAID+1.5*89.14), cases=[{k: x[k] for k in ('val', 'p5', 'p10')} for x in r['o']])
    (Path(__file__).parent/'data/processed/reruns.json').write_text(json.dumps(out, indent=1))
    print({k: f(v) for k, v in r.items() if k != 'o'})
    for n, x in zip(CASES, r['o']): print(n, {k: f(x[k]) for k in ('val', 'core', 'bids', 'p5', 'p10', 'E')}, {k: f(v) for k, v in x['G'].items()}, {k: f(v) for k, v in x['M'].items()}, {k: (round(a, 3), round(b, 2)) for k, (a, b, _) in x['F'].items()}, {k: round(x['A'][k], 3) for k in ('post', 'c3', 'v3', 'roy', 'peak', 'T')})
    print('idea', idea()); print('range', {k: [round(x, 2) for x in z[k]] for k in ('start', 'more', 'cases')}, round(z['v'], 2)); print('verve', [round(x) for x in out['verve']], 'paid', round(VPAID, 1), 'sales to match', round(out['vfit'], 3), 'with half the later payment', round(out['vfit_half'], 3))
    for k, v in EV.items(): print(k, round(v['chance'], 3), round(v['t'], 2), [round(x, 2) for x in v['start']], round(v['mid'], 2), [round(x, 2) for x in v['cases']])
    for k, lab, v, e in RU: print(f'{k:6s} {lab[:62]:62s}', *(f'{x:7.2f}' for x in v), f'| good {e:6.2f}')
    for k, v in FL.items(): print(k, {a: f(b) for a, b in v.items()})
    print('strict', f(ST['v']), [f(x) for x in ST['start']], [f(x) for x in ST['more']], 'good', [f(x) for x in SG['start']], 'bad', [f(x) for x in SB['start']]); print({k: round(out[k], 3) for k in ('half', 'up', 'dbl', 'nil', 'sumd')})
