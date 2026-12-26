"""Second calculation of the Lyell value in plain Python, separate from the workbook formulas. Also runs every what-if test and writes data/processed/reruns.json.
Futures in each case: weak main data; approved on time; refused over the plant and approved a year later; randomized trial first. After approval: a buyer or not, then the head-to-head trial wins or fails.
Cash, new shares before approval and the price new holders pay are the same in all cases, because nobody knows the case before the drug is sold."""
import copy, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import inputs as I
CASES = I.CASES; YR = range(I.Y0, I.YN+1); W_ = lambda p, x: sum(a*b for a, b in zip(p, x))

def ops(s, s3, res, win, s2, buyer=False):
    """Year-by-year flows. s3 = first year of third-line sales, res = year of the head-to-head result, s2 = first year of second-line sales."""
    out = []; nol = s['nol0']+s['nola']*(s3-2029); prev = 0
    for y in YR:
        f = (1+s['inf'])**(y-2026); after = y > res; k3 = y-s3; k2 = y-s2
        e = (1-s['er'])**max(0, y-s['yi']+1); m3 = s['dose']*s['half']*(1+s['g3'])**(y-2026)*e; m2 = s['dose']*(1-s['half'])*(1+s['g2'])**(min(y, 2031)-2026)*e
        r3 = 0 if k3 < 0 else I.RAMP3[min(k3, 3)]; rw = 0 if k2 < 0 or not win else I.RAMPW[min(k2, 3)]
        sh3 = s['s3']*r3*(s['sl'] if after and not win else 1); sh3 = max(sh3, sh3+(s['sw']-s['s3'])*rw) if s3 < s2 else s['sw']*rw
        d3, d2 = m3*sh3, m2*s['sw']*rw; d = d3+d2; us = d*s['px']*f/1000; xus = us*s['xus']*(rw > 0); live = k3 >= 0 or k2 >= 0
        z = .5+.5*e; cg = (s['fix']*f*z+d*s['vc']*f/1000)*live; ro = us*s['roy']; sg = (s['sgw'] if after and win else s['sgl'] if after else s['sg3'])*f*z*(s['bsg'] if buyer else 1)*live; rd = (s['rdw'] if after and win else s['rdl'] if after else s['rd0'])*f
        eb = us+xus-cg-ro-sg-rd if live else -I.RUN
        if y < s3 and s3 > 2029 and s3 < s2: eb = -I.PRE28
        nol += s['nola']; use = min(nol, s['noll']*max(0, eb)); nol += max(0, -eb)-use; tx = s['tax']*(max(0, eb)-use); wc = s['wc']*(us-prev); prev = us
        out.append(dict(y=y, m3=m3, m2=m2, sh3=sh3, d3=d3, d2=d2, d=d, us3=d3*s['px']*f/1000, us2=d2*s['px']*f/1000, us=us, xus=xus, cg=cg, ro=ro, sg=sg, rd=rd, eb=eb, nol=nol, use=use, tx=tx, wc=wc, cf=eb-tx-wc))
    return out
def pvs(o, w, t0, a, b): return sum(x['cf']/(1+w)**(x['y']-t0-.5) for x in o if a <= x['y'] <= b)
def best(o, w, r, q):               # worth at the end of year r of all later flows, if the board stops when what is left is worth less than nothing
    v = max(0, o[-1]['cf']+o[-1]['wc'])*(1-q)/(w+q)
    for x in reversed(o):
        if x['y'] > r: v = max(0, x['cf']/(1+w)**.5+v/(1+w)); x['v'] = v
    return v
K = lambda: I.LATE/(1-I.LATE)
def node(s, w, t0, cash, debt, s3):
    """The company at approval (end of year t0). post = worth of all shares once the new money is in, going alone. buy = what a buyer pays, before new money."""
    r = max(s['yr'], t0+1); s2 = r+I.LAG; W, L = ops(s, s3, r, True, s2), ops(s, s3, r, False, s2); D = debt+I.LOAN2; c = cash+I.R2+I.LOAN2; low = 9e9; path = []
    for x in W:
        if t0 < x['y'] <= r: c = c+x['cf']+I.YCASH*max(0, c)-I.RLOAN*D; low = min(low, c); path.append(c)
    br = max(0, I.MINC-low); d = (1+w)**(r-t0); sal = next(x['us'] for x in L if x['y'] == r); cheap = I.SALEP*I.SALEX*sal
    ew, el = max(best(W, w, r, s['tail']), cheap), max((1-s['wd'])*best(L, w, r, s['tail']), cheap); cw = c+br; k = lo = 0
    for x in W:
        if x['y'] > r: k += x['cf']; lo = min(lo, cw-D+k)
    more = max(0, I.MINC-lo); eqw = max(0, cw-D+ew-K()*more); eql = max(0, cw-D+el); path_v = (s['ph']*eqw+(1-s['ph'])*eql)/d-br*(1+K())
    quit = max(0, path[0]-D+I.SALEP*I.CHEAP)/(1+w); post = max(path_v, quit, 0)
    B, BL = ops(s, s3, r, True, s2, True), ops(s, s3, r, False, s2, True); buy = pvs(B, w, t0, t0+1, r)+(s['ph']*best(B, w, r, s['tail'])+(1-s['ph'])*(1-s['wd'])*best(BL, w, r, s['tail']))/d+cash-debt
    return dict(post=post, path_v=path_v, quit=quit, buy=buy, br=br, c=c, eqw=eqw, eql=eql, ew=ew, el=el, sal=sal, more=more, r=r, d=d, W=W, L=L, B=B, BL=BL, D=D, path=path)
def rct(s, w, cash, debt):          # the FDA wants the randomized trial first: no sales before it wins
    r = s['yr']; o = ops(s, r+2, r, True, r+2); n = r-2028; need = max(0, (I.RUN+I.RLOAN*debt)*n+I.MINC-cash-I.R3); pre = sum((I.RUN+I.RLOAN*debt)/(1+w)**(j+.5) for j in range(n)); after = best(o, w, r, s['tail']); k = lo = 0
    for x in o:
        if x['y'] > r: k += x['cf']; lo = min(lo, k)
    worth = s['ph']*max(0, after-K()*max(0, -lo))/(1+w)**n
    return dict(post=max(0, cash-debt+I.R3-pre+worth-K()*need), need=need, after=after, o=o, worth=worth, pre=pre)

def run(sca=None, dw=0, P0=None, **k):
    G = {a: getattr(I, a) for a in dir(I) if a.isupper()}; old = {a: getattr(I, a) for a in k}
    for a, b in k.items(): setattr(I, a, b)
    try: return _run(sca or I.SCAL, dw, P0 or I.PRICE)
    finally:
        for a, b in old.items(): setattr(I, a, b)
def _run(sca, dw, price):
    S = sca if isinstance(sca, list) else [{a: v[i] for a, v in sca.items()} for i in range(3)]; p = [s['prob'] for s in S]; w = S[0]['wacc']+dw; g = 1+w
    N0 = I.BASIC+I.UNITS+I.ICT; c27 = I.CASH0-I.SP27A; p1 = price*I.R1K*(1-I.FEE); n1 = I.R1/p1; Nm = N0*(1+I.STAFF)**.5; N1 = Nm*(1+I.STAFF)**1.5+n1*(1+I.STAFF)**1.5
    debt = I.LOAN0+I.LOAN1; c28 = c27+I.LOAN1+I.R1-I.SP27B-I.SP28; net = c28+I.SP28/4-debt
    weak = I.FAILEQ*I.EQ27/Nm
    T = [node(s, w, 2028, c28, debt, 2029) for s in S]; X = [rct(s, w, c28, debt) for s in S]
    def issue(vals, amt, N):        # new holders pay what all cases together are worth, less the fee
        A = W_(p, vals); pay = (1-I.FEE)*A; return A, (amt*N/(pay-amt) if pay > amt*1.05 else None)
    A, nb = issue([x['post'] for x in T], I.R2, N1); nm = I.R2/(price*I.MKR); n2 = I.MKW*nm+(1-I.MKW)*nb if nb else nm; NA = N1+(n2 or 9e9)
    ontime = [dict(alone=x['post']/NA, buy=max(x['buy']/N1, x['post']/NA)) for x in T]
    pl = I.MPLANT*net/N1; nl = I.PRE28/(pl*(1-I.FEE)); NL = (N1+nl)*(1+I.STAFF); TL = [node(s, w, 2029, c28, debt, 2030) for s in S]; AL, nl2 = issue([x['post'] for x in TL], I.R2, NL); NB = NL+(nl2 or 9e9)
    late = [dict(alone=x['post']/NB, buy=max(x['buy']/NL, x['post']/NB)) for x in TL]
    ref = I.MREF*net/N1/g**.15; n3 = I.R3/(I.MREF*net/N1*(1-I.FEE)); go = [x['post']/(N1+n3) for x in X]; goon = W_(p, go); carry = goon > ref and I.R3 <= I.RCAP*I.MREF*net; rc = go if carry else [ref]*len(S)
    out = []
    for i, s in enumerate(S):
        pb = s['pb']; d2 = g**-2.02; d3 = g**-3.02; dm = g**-.52; ot, la = ontime[i], late[i]
        F = {'weak': (1-s['pd'], weak*dm, .52), 'otb': (s['pd']*s['pok']*pb, ot['buy']*d2, 2.02), 'ota': (s['pd']*s['pok']*(1-pb), ot['alone']*d2, 2.02), 'lab': (s['pd']*s['ppl']*pb, la['buy']*d3, 3.02), 'laa': (s['pd']*s['ppl']*(1-pb), la['alone']*d3, 3.02), 'rct': (s['pd']*s['prt'], rc[i]*d2, 2.02)}
        core = sum(a*b for a, b, _ in F.values()); l2 = s['l273']/(N0*(1+I.STAFF)**2+n1); v = core+l2; bid = I.BIDP*I.TDATA; bids = bid*I.BIDX*v; pre = (1-bid)*v+bids
        opt = pre
        for n, k in I.OPTS:
            if opt > k: opt = (opt*N0+n*k)/(N0+n)
        def at(Y): return sum(a*b*((g**t*1.07**(Y-t)) if q in ('weak', 'otb', 'lab') or (q == 'rct' and not carry) else g**Y) for q, (a, b, t) in F.items())*opt/core if core else 0
        out.append(dict(val=opt, core=core, l2=l2, bids=bids, F=F, p5=at(5.02), p10=at(10.02), ontime=ot, late=la, rct=rc[i], T=T[i], TL=TL[i], X=X[i], s=s))
    return dict(o=out, p=p, w=w, v=W_(p, [x['val'] for x in out]), N0=N0, N1=N1, n1=n1, p1=p1, n2=n2, A=A, p2=I.R2/n2 if n2 else None, n3=n3, c28=c28, debt=debt, net=net, weak=weak, ref=ref, goon=goon, carry=carry, pl=pl, nl=nl, NL=NL, nl2=nl2, AL=AL, Nm=Nm)

# ------------------------------------------------------------------ ranges, events, what-ifs
T5 = (__import__('datetime').date(2031, 12, 31)-I.VAL).days/365.25
FR = I.FRONT; FPV = FR['rev']*FR['margin']*FR['mult']/FR['shares']/1.11**FR['years']
def rule(lo, mid, hi, p5, yrs):
    top = min(hi, p5/1.07**yrs); st = [min(lo, .75*top), min(mid, top), top]; return dict(start=st, more=[min(lo*.75, st[0]*.75) if lo*.75 >= st[0] else lo*.75, min(mid*.75, st[0]), st[0]])
def ranges(sca=None, **k):
    r = {d: run(sca, dw=d, **k) for d in (I.DW, 0, -I.DW)}; m = r[0]; p5 = W_(m['p'], [x['p5'] for x in m['o']]); return dict(rule(r[I.DW]['v'], m['v'], r[-I.DW]['v'], p5, T5), v=m['v'], cases=[x['val'] for x in m['o']])
def cap(v, t): return v*(1.11/1.07)**max(0, T5-t)      # the price that still gives 7% a year to the end of 2031
def after(ev, sca=None, **k):
    """My range on the day after an event. yes = approved at the end of 2028. h2h / lost = the head-to-head result, after an approval on time and no buyer yet. trial = the FDA wants the randomized trial first. weak = weak main data."""
    out = {}
    for d in (I.DW, 0, -I.DW):
        r = run(sca, dw=d, **k); g = 1+r['w']; v = []; q = []; t = []
        for p, x in zip(r['p'], r['o']):
            s, T = x['s'], x['T']; NA = r['N1']+r['n2']; l2 = s['l273']/(r['N0']*(1+I.STAFF)**2+r['n1']); bin_ = min(1, .5)
            if ev == 'yes': a, pr, y = s['pb']*x['ontime']['buy']+(1-s['pb'])*x['ontime']['alone'], s['pd']*s['pok'], 2.02
            elif ev == 'trial': a, pr, y = x['rct'], s['pd']*s['prt'], 2.02
            elif ev == 'plant': a, pr, y = (s['pb']*x['late']['buy']+(1-s['pb'])*x['late']['alone'])/g, s['pd']*s['ppl'], 2.02
            elif ev == 'no': aP = (s['pb']*x['late']['buy']+(1-s['pb'])*x['late']['alone'])/g; a, pr, y = (s['ppl']*aP+s['prt']*x['rct'])/(s['ppl']+s['prt']), s['pd']*(s['ppl']+s['prt']), 2.02
            elif ev == 'data': F = x['F']; pr = s['pd']; a, y = sum(F[z][0]*F[z][1] for z in F if z != 'weak')/pr*g**.52, .52
            elif ev == 'weak': a, pr, y = r['weak'], 1-s['pd'], .52; l2 *= 0
            else:
                br = T['br']/T['post']*0 if T['post'] else 0; NN = NA*1.0; h = s['ph'] if ev == 'h2h' else 1-s['ph']; stay = T['path_v'] > T['quit']; y = T['r']-2028+2.02
                a = ((T['eqw'] if ev == 'h2h' else T['eql'])-T['br']*(1+K())*T['d'])/NN if stay else x['ontime']['alone']*T['d']; a = max(0, a); pr = s['pd']*s['pok']*h*(1-s['pb'])*stay
            v.append(a+l2*g**y); q.append(p*pr); t.append(y)
        tot = sum(q); out[d] = (sum(a*b for a, b in zip(v, q))/tot, tot, sum(a*b for a, b in zip(t, q))/tot, v, [z/tot for z in q])
    z = rule(out[I.DW][0], out[0][0], out[-I.DW][0], cap(out[0][0], out[0][2]), 0); return dict(z, chance=out[0][1], t=out[0][2], mid=out[0][0], cases=out[0][3], post=out[0][4])
def h2h(win, sca=None, **k):
    """My range on the day after the head-to-head result, over all three routes (approved on time, a year late, or waiting for the trial), if no buyer came first and the board had not sold out."""
    out = {}
    for d in (I.DW, 0, -I.DW):
        r = run(sca, dw=d, **k); g = 1+r['w']; v = []
        for p, x in zip(r['p'], r['o']):
            s = x['s']; q = p*s['pd']*(s['ph'] if win else 1-s['ph']); l2 = s['l273']/(r['N0']*(1+I.STAFF)**2+r['n1'])
            for T, N, pr, t0 in ((x['T'], r['N1']+r['n2'], s['pok']*(1-s['pb']), 2.02), (x['TL'], r['NL']+r['nl2'], s['ppl']*(1-s['pb']), 3.02)):
                if T['path_v'] > T['quit']: t = T['r']-(2028 if t0 < 3 else 2029)+t0; v.append((q*pr, max(0, (T['eqw'] if win else T['eql'])-T['br']*(1+K())*T['d'])/N+l2*g**t, t))
            X = x['X']; n = s['yr']-2028; h = g**n; base = (r['c28']-r['debt']+I.R3-X['pre']-K()*X['need'])*h; t = n+2.02
            if r['carry'] and X['post'] > 0: v.append((q*s['prt'], max(0, base+(X['worth']*h/s['ph'] if win else 0))/(r['N1']+r['n3'])+l2*g**t, t))
        tot = sum(a for a, _, _ in v); out[d] = (sum(a*b for a, b, _ in v)/tot, tot, sum(a*t for a, _, t in v)/tot)
    return dict(rule(out[I.DW][0], out[0][0], out[-I.DW][0], cap(out[0][0], out[0][2]), 0), chance=out[0][1], t=out[0][2], mid=out[0][0])
def sc(**kw):
    S = copy.deepcopy(I.SCAL)
    for k, v in kw.items(): S[k] = v if isinstance(v, list) else [v]*3
    return S
def mul(**kw):
    S = copy.deepcopy(I.SCAL)
    for k, f in kw.items(): S[k] = [min(.95, x*f) if k in ('ph', 's3', 'sw') else x*f for x in S[k]]
    return S
def add(k, d): S = copy.deepcopy(I.SCAL); S[k] = [x+d for x in S[k]]; return S
def EXTRA():
    S = lambda **k: sc(**k); O = dict(g2=[.05, .10, .13], s3=[.10, .25, .40], sw=[.22, .40, .60], px=[470, 500, 520], xus=[0, .04, .08], sg3=90, sgw=[140, 150, 170], sgl=65)
    return [('min', 'FDA puts in writing that one trial is enough; plant risk stays', S(pok=.68/.82, ppl=.14/.82, prt=0.), {}), ('g-', 'Class growth as in my first version', S(g2=O['g2']), {}), ('g+', 'Class grows faster: second line 18% and 22% a year in base and bull, third line flat', S(g2=[.08, .18, .22], g3=[-.05, 0., 0.]), {}), ('swo', 'Share after a win as in my first version (40%, 60%)', S(sw=O['sw']), {}), ('sgo', 'Selling cost as in my first version (90)', S(sg3=90, sgw=O['sgw'], sgl=65), {}), ('sga', 'Selling cost like Autolus (130, then 170 to 200)', S(sg3=130, sgw=[170, 180, 200], sgl=80), {}), ('s3o', 'Third-line share as in my first version', S(s3=O['s3']), {}), ('pxo', 'Net price as in my first version', S(px=O['px']), {}), ('xuo', 'Partner income as in my first version', S(xus=O['xus']), {}),
        ('r1o', 'New shares in 2027 at 1.18 times today, as in my first version', {}, dict(R1K=1.18)), ('rco', 'The company can always raise the 300 if the trial must come first', {}, dict(RCAP=9.)), ('lag1', 'Second-line sales one year sooner', {}, dict(LAG=1)), ('b27', 'Bull 27%, bear 33%', S(prob=[.33, .40, .27]), {}), ('all0', 'All inputs of my first version', S(**O), dict(R1K=1.18, RCAP=9.))]
def SPEC():
    b = I.SCAL
    L = [('base', 'As published', {}, {}), ('pok1', 'FDA always says yes the first time after good data (68% now)', sc(pok=1., ppl=0., prt=0.), {}), ('pok0', 'FDA says yes 50%, plant 14%, trial first 36%', sc(pok=.5, prt=.36), {}), ('rct', 'FDA wants the randomized trial first for sure', sc(pok=0., ppl=0., prt=1.), {}),
        ('ph+', 'Head-to-head win 10 points likelier', add('ph', .1), {}), ('ph-', 'Head-to-head win 10 points less likely', add('ph', -.1), {}), ('ph53', 'Head-to-head win at the 53% record in every case', sc(ph=.53), {}), ('ph0', 'No head-to-head win at all', sc(ph=0.), {}),
        ('sw+', 'Share after a win a quarter higher', mul(sw=1.25), {}), ('sw-', 'Share after a win a quarter lower', mul(sw=.75), {}), ('s3+', 'Third-line share before the result a quarter higher', mul(s3=1.25), {}), ('s3-', 'Third-line share a quarter lower', mul(s3=.75), {}), ('d+', 'A quarter more cell patients', mul(dose=1.25), {}), ('d-', 'A quarter fewer cell patients', mul(dose=.75), {}),
        ('er0', 'Cells made in the body never take patients', sc(er=0.), {}), ('er2', 'They take patients twice as fast', mul(er=2), {}), ('px+', 'Net price 10% higher', mul(px=1.1), {}), ('px-', 'Net price 10% lower', mul(px=.9), {}), ('vc100', "The company's goal: $100,000 a dose, all in, in every case", sc(fix=0., vc=100), {}), ('cost+', 'Plant and dose costs a quarter higher', mul(fix=1.25, vc=1.25), {}), ('sg+', 'Selling, overhead and research a quarter higher', mul(sg3=1.25, sgw=1.25, sgl=1.25, rd0=1.25, rdw=1.25, rdl=1.25), {}), ('sg-', 'The same a quarter lower', mul(sg3=.75, sgw=.75, sgl=.75, rd0=.75, rdw=.75, rdl=.75), {}),
        ('bull+', 'Bull 35%, bear 25%', sc(prob=[.25, .40, .35]), {}), ('bull-', 'Bull 15%, bear 45%', sc(prob=[.45, .40, .15]), {}), ('list', 'Weights as the list of 12 later drugs has them: bear 50%, base 17%, bull 33%', sc(prob=[.5, 1/6, 1/3]), {}), ('buy0', 'No buyer after approval, none before the data', sc(pb=0.), dict(BIDP=0)), ('buy40', 'Buyer after approval 40%', sc(pb=.4), {}), ('bid0', 'No buyer before the data', {}, dict(BIDP=0)),
        ('mk0', 'New shares after approval always at my own value', {}, dict(MKW=0)), ('mk1', 'New shares after approval always near the market price', {}, dict(MKW=1.)), ('r0', 'New shares in 2027 at 25% under the price today', {}, dict(R1K=.75)), ('r250', '250 raised in 2027, not 150', {}, dict(R1=250., SP28=195.)), ('sp+', 'Spending to the end of 2028 a fifth higher', {}, dict(SP27A=96., SP27B=102., SP28=234.)), ('fail1', 'After weak data or a refusal, holders get cash less loans and no more', {}, dict(FAILEQ=.75, MREF=1., MPLANT=1.)), ('mst', "0.625M milestone shares still owed to ImmPACT's old owners", {}, dict(BASIC=I.BASIC+.625)), *EXTRA(), ('nol', 'All old tax losses usable', sc(nol0=1300.), {}), ('w9', 'Discount rate 9%', sc(wacc=.09), {}), ('w13', 'Discount rate 13%', sc(wacc=.13), {}), ('l0', 'LYL273 worth nothing', sc(l273=0.), {})]
    return L
def runs():
    return [(k, lab, (lambda z: z['cases']+[z['v'], z['start'][2], z['start'][0]])(ranges(S or None, **kw))) for k, lab, S, kw in SPEC()]
def solve(f, lo, hi, target, n=24):
    if (f(hi)-target)*(f(lo)-target) > 0: return None
    up = f(hi) > f(lo)
    for _ in range(n):
        m = (lo+hi)/2
        if (f(m) < target) == up: lo = m
        else: hi = m
    return (lo+hi)/2
def flips():
    P = I.PRICE; bull = lambda x: sc(prob=[(1-x)*.35/.75, (1-x)*.4/.75, x]); o = {}
    for k, lab, S, lo, hi, mine in (('bull', 'Weight of the bull case', bull, .25, .9, .25), ('ph', 'Head-to-head odds, points added in every case', lambda x: add('ph', x), 0, .44, 0), ('pok', 'FDA says yes the first time (rest split as now)', lambda x: sc(pok=x, ppl=(1-x)*14/32, prt=(1-x)*18/32), .68, 1, .68), ('sw', 'Share after a win, times mine', lambda x: mul(sw=x, s3=x), 1, 1.55, 1), ('dose', 'Cell patients, times mine', lambda x: mul(dose=x), 1, 4, 1), ('px', 'Net price, times mine', lambda x: mul(px=x), 1, 3, 1)):
        q = lambda i, t: solve(lambda x: (lambda z: [z['start'][2]*1.25, z['start'][2], z['v']][i])(ranges(S(x))), lo, hi, t, 14); o[k] = dict(label=lab, event=solve(lambda x: after('yes', S(x))['start'][2], lo, hi, P, 14), watch=q(0, P), start=q(1, P), fair=q(2, P), mine=mine)
    return o
def dist(r, y=None):               # every end point today: (chance, worth today per share)
    pts = []
    for p, x in zip(r['p'], r['o']):
        s, T = x['s'], x['T']; ad = x['val']-x['core']; NA = r['N1']+r['n2']; g = 1+r['w']
        for k, (a, b, _) in x['F'].items():
            if k == 'ota' and T['path_v'] > T['quit']:
                for h, e in ((s['ph'], T['eqw']), (1-s['ph'], T['eql'])): pts.append((p*a*h, (e/T['d']-T['br']*(1+K()))/NA/g**2.02+ad))
            else: pts.append((p*a, b+ad))
    return pts
def strict(ev=None):
    G = [('ph', 's3', 'sw', 'yr'), ('g3', 'g2', 'yi', 'er'), ('px', 'fix', 'vc', 'roy', 'xus', 'sgw', 'rdw'), ('l273',)]; pr = I.SCAL['prob']; S = []; import itertools
    for mx in itertools.product(range(3), repeat=len(G)):
        s = {k: v[1] for k, v in I.SCAL.items()}; q = 1
        for gr, i in zip(G, mx): q *= pr[i]; s.update({k: I.SCAL[k][i] for k in gr})
        s['prob'] = q; S.append(s)
    return after(ev, S) if ev else ranges(S)
if __name__ == '__main__':
    r = run(); f = lambda x: round(x, 2) if isinstance(x, float) else x; z = ranges(); EV = {k: after(k) for k in ('data', 'weak', 'yes', 'no', 'plant', 'trial', 'h2h', 'lost')}; EV['win'], EV['lose'] = h2h(True), h2h(False); RU = runs(); FL = flips(); ST = strict(); D = dist(r)
    YR_ = {k: after('yes', S or None, **kw) for k, _, S, kw in SPEC() if k in ('g-', 'g+', 'swo', 'sga', 'sgo', 'b27', 'bull+', 'list', 'ph+', 'ph-', 'px+', 'px-', 'd+', 'd-', 'lag1', 'mk0', 'mk1', 'r1o')}; YS = strict('yes')
    out = dict(yes={k: v['start'] for k, v in YR_.items()}, yes_strict=YS['start'], base=z, runs=RU, after=EV, flips=FL, strict=ST, half=sum(a for a, b in D if b < I.PRICE/2), up=sum(a for a, b in D if b > I.PRICE), dbl=sum(a for a, b in D if b > 2*I.PRICE), nil=sum(a for a, b in D if b < 1), sumd=sum(a*b for a, b in D), dist=D, cases=[{k: x[k] for k in ('val', 'p5', 'p10')} for x in r['o']])
    (Path(__file__).parent/'data/processed/reruns.json').write_text(json.dumps(out, indent=1))
    if '-v' in sys.argv:
        print({k: f(v) for k, v in r.items() if k not in 'o'})
        for n, x in zip(CASES, r['o']): print(n, {k: f(x[k]) for k in ('val', 'core', 'l2', 'bids', 'p5', 'p10', 'rct')}, x['ontime'], x['late'], {k: (round(a, 3), round(b, 2)) for k, (a, b, _) in x['F'].items()}, {k: f(x['T'][k]) for k in ('post', 'path_v', 'quit', 'buy', 'br', 'c', 'eqw', 'eql', 'ew', 'el', 'sal', 'more', 'r')})
    print({k: [round(x, 2) for x in z[k]] for k in ('start', 'more', 'cases')}, round(z['v'], 2))
    for k, v in EV.items(): print(k, round(v['chance'], 3), round(v['t'], 1), [round(x, 2) for x in v['start']], round(v['mid'], 2), [round(x, 2) for x in v.get('cases', [])], [round(x, 2) for x in v.get('post', [])])
    for k, lab, v in RU: print(f'{k:6s} {lab[:62]:62s}', *(f'{x:7.2f}' for x in v))
    for k, v in FL.items(): print(k, v)
    print('yes', {k: round(v['start'][2], 2) for k, v in YR_.items()}, 'strict', [round(q, 2) for q in YS['start']])
    print('strict', ST['v'], ST['start'], ST['more']); print({k: round(out[k], 3) for k in ('half', 'up', 'dbl', 'nil', 'sumd')})
