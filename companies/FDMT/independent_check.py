"""Second calculation of the FDMT value in plain Python, separate from the workbook formulas. Also runs the what-if tests and writes data/processed/reruns.json.
model.py types those results into the WhatIf tab and checks that the unchanged run equals the workbook.
New shares after a first win are sold at the lower of the case's own value and what shares of such companies fetched after a win."""
import copy, datetime as dt, json, math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'shared/scripts'))
import inputs as I, market
CASES = I.CASES; _d, PRICE = market.close('FDMT'); PRICE = round(PRICE, 2); VAL = dt.date.fromisoformat(_d); NY = 25; ITER = 8
T = lambda y, m=12, d=31: (dt.date(y, m, d)-VAL).days/365
Phi = lambda x: .5*(1+math.erf(x/2**.5)); GRID = [-8+.25*i for i in range(57)]
def passes(d, s, n, m): return Phi((d+m)/(s*(2/n)**.5)-1.96)
def odds(s, L=None):
    """Chance of each pair of results. L: extra weight on each true gap, from a rival's result."""
    w = [math.exp(-.5*((d-s['mu'])/s['tau'])**2) for d in GRID]; t = sum(w); w = [x/t for x in w]; ev = 1
    if L: w = [a*L(d) for a, d in zip(w, GRID)]; ev = sum(w); w = [x/ev for x in w]
    a = [passes(d, s['sd'], s['n1'], s['mg']) for d in GRID]; b = [passes(d, s['sd'], s['n2'], s['mg']) for d in GRID]; S = lambda f: sum(x*f(i) for i, x in enumerate(w))
    p1, p2, ww = S(lambda i: a[i]), S(lambda i: b[i]), S(lambda i: a[i]*b[i]); eu = S(lambda i: passes(GRID[i], s['sd'], s['n1'], s['mge'])*passes(GRID[i], s['sd'], s['n2'], s['mge']))
    return dict(p1=p1, ww=ww, wl=p1-ww, lw=p2-ww, ll=1-p1-p2+ww, qeu=eu/ww, ev=ev)
def rival(k, won):
    """How likely a rival's pass (or miss) is for each true gap of 4D-150. The two gaps share a class effect."""
    r = I.RIVAL[k]; sd = I.SCAL['sd'][1]; u = [-4+.1*i for i in range(81)]; wu = [math.exp(-.5*x*x) for x in u]; tu = sum(wu)
    def L(d):
        m = r['mu']+r['rho']*(d-r['mu']); t = r['tau']*(1-r['rho']**2)**.5; p = 0
        for x, w in zip(u, wu):
            q = 1
            for n in r['n']: q *= passes(m+t*x, sd, n, 4.5)
            p += w/tu*q
        return p if won else 1-p
    return {d: L(d) for d in GRID}.get
def opt(v, N): return v*N/(N+sum(a*(1-c/v) for a, c in I.OPTS if v > c)) if v > 0 else 0
def case(n, ser=I.SERIES, sca=I.SCAL, O=None, L=None, P3=None, w2=0, nofee=False, nostaff=False, mult=1, vol=1, slip=0):
    """O: 'w1', 'l1', 'ww', 'mix', 'll' take that result as certain. P3: chance of approval after two wins."""
    i = CASES.index(n); s = {k: v[i] for k, v in sca.items()}; S = {k: v[n] if isinstance(v, dict) else v for k, v in ser.items()}; w = s['wacc']+w2; Y = range(NY); o = odds(s, L); p3 = s['pf']*s['saf'] if P3 is None else P3; q1 = min(s['q1'], p3)
    g = lambda k, y: S[k][min(y, 10)]; fr = lambda y: .25 if y == 0 else 1
    kp = [1 if 2026+y <= s['y1'] else {1: s['e1'], 2: s['e2']}.get(2026+y-s['y1'], s['e3']) for y in Y]
    peak = (s['new']*s['cls']*s['eye']+s['pool']*s['conv'])*s['open']*s['shr']*vol
    eyes = [peak*g('ramp', y)*kp[y] for y in Y]; px = [s['px0']*(1+s['pg'])**max(0, y-3) for y in Y]; us = [a*b/1000 for a, b in zip(eyes, px)]
    rd = [S['ramd'][y] if y < 11 else min(1, S['ramd'][10]+.15*(y-10)) for y in Y]; dm = [s['q_d']*s['dpk']*peak*rd[y]*kp[y]*px[y]/1000 for y in Y]; pt = [(s['xu']+s['oty'])*o['qeu']*us[y]+(S['ms'][y] if y < 11 else 0) for y in Y]; os_ = [S['os'][y] if y < 11 else 0 for y in Y]
    infl = lambda y: (1+s['infl'])**max(0, y-10); fall = lambda y: .2+.8*kp[y] if y > 10 else 1
    ov = [(g('ga_w', y)+g('se_w', y))*infl(y)*fall(y) for y in Y]; cost = [g('rd_w', y)*infl(y)*fall(y)+ov[y] for y in Y]; one = [S['one_d'][y] if y < 11 else 0 for y in Y]; r1 = s['r1']; at = s['atm']
    C, ar, iv, ap, nol, D = I.C0, I.AR0, I.INV0, I.AP0, s['nol0'], I.LOAN; q = []
    for y in Y:
        sale = us[y]+dm[y]+pt[y]+os_[y]; cg = (us[y]+dm[y])*s['cg']; eb = sale-cg-cost[y]-one[y]; ii = C*s['y_c']*fr(y); ix = D*s['lrt']*fr(y); x = eb+ii-ix; use = min(nol, s['nol_lim']*max(0, x)); nol += max(0, -x)-use; tax = s['tax']*(max(0, x)-use)
        a_, v_, p_ = s['ar']*sale, s['inv']*cg, s['ap']*(cost[y]+cg)/fr(y); dn = a_+v_-p_-(ar+iv-ap); ar, iv, ap = a_, v_, p_; f = eb-tax-dn-g('capex', y); dp = I.LOAN if y == 5 else 0
        r = at+r1 if y == 1 else max(0, s['minc']-(C+f+ii-ix-dp)) if 1 < y < 11 else 0; C += f+ii-ix-dp+r; D -= dp
        q.append(dict(sale=sale, eb=eb, ii=ii, ix=ix, tax=tax, f=f if y < 11 else max(0, f), r=r, C=C, ap=ap, ar=ar, iv=iv, cost=cost[y]))
    # ---- 31 December 2027
    fee = 1 if nofee else 1/(1-s['disc']); st = lambda y: 0 if nostaff else s['staff'] if y <= 4 else s['staff2']; fe = lambda y: 1 if y < 2 else fe(y-1)*(1+st(y)); end = lambda y: (1+w)**-(y-1)/fe(y); mid = lambda y: (1+w)**-(y-1.5)/(fe(y-1)*(1+st(y))**.5)
    cf = sum(q[y]['f']*mid(y) for y in range(9, NY))/end(8); biz = (cf+s['x_m']*mult*q[8]['sale'])/2; AW = sum(q[y]['f']*mid(y) for y in range(2, 9))+max(0, biz)*end(8); rc = sum(q[y]['r']*(fee-1)*end(y) for y in range(3, 11)); r2 = q[2]['r']
    Wb = sum((q[y]['f']+s['sv']*ov[y]*(1-s['tax']))*(1+w)**-(y-1.5) for y in range(2, NY))*mult; stop = max(0, q[2]['C']-.15*cost[3]-q[2]['ap']+q[2]['ar']-s['clo']-I.LREP)
    N1 = (I.N0_BASIC+at/(PRICE*(1-s['afee'])))*(1+st(1)); C1 = q[1]['C']-r1; lu = s['lu']; pay = max(0, C1-I.LREP-q[1]['ap']+q[1]['ar']-s['clo']); H = lambda p: p*(C1+r1+AW-rc-I.LREP+r2)+(1-p)*stop*end(2)*(1+w)**-.15-r2*fee
    def routes(p, c, M, extra=0, cut=0):   # cut: spending a board stops after a first miss. If the drug goes on alone, that money is spent later
        al = opt(max(0, H(p)-extra+lu)/M, M); wb = max(0, p*Wb); net = c+cut-I.LREP-s['cfp']+lu; wk = opt(max(0, net+s['b_w']*wb)/M, M); buy = max(al, opt((net+max(s['b_lo'], min(s['b_hi'], s['b_e']*wb)))/M, M)); c1 = max(0, c-C1+pay+lu)/M if c > C1 else (pay+cut+lu)/M
        return al, wk, buy, c1
    sWW = lambda z: s['q_to']*z[2]+(1-s['q_to'])*(s['q_wk']*max(z[0], z[1])+(1-s['q_wk'])*max(z[0], z[3])); sMX = lambda z: s['q_wk']*max(z[0], z[1], z[3])+(1-s['q_wk'])*max(z[0], z[3])
    ww1 = {'ww': 1, 'mix': 0}.get(O, o['ww']/o['p1']); n1 = 0; dd = (1+w)**-(T(*I.R2)-T(*I.R1))
    for _ in range(ITER):
        M = N1+n1; a, b = routes(p3, C1+r1, M), routes(q1, C1+r1, M); PR1 = max(.01, min(PRICE*s['pw'], ((ww1*sWW(a)+(1-ww1)*sMX(b))*dd*M-r1*fee)/N1)); n1 = r1*fee/PR1
    M = N1+n1; a, b = routes(p3, C1+r1, M), routes(q1, C1+r1, M); c = routes(q1, C1, N1, r1*fee, s['cut']); c1 = (pay+s['cut']+lu)/N1; c2 = (1-s['wsh'])*(pay+s['cut']+lu)/N1/(1+st(2))
    vW, vM, vL = sWW(a), sMX(b), sMX(c); e_ = lambda x: (1+w)**-T(*x); LLv = s['q_cl']*c1*e_(I.END1)+(1-s['q_cl'])*c2*e_(I.END2); lw = o['lw']/(1-o['p1'])
    lose = lw*vL*e_(I.R2)+(1-lw)*LLv; win = max(lose, (ww1*vW+(1-ww1)*vM)*e_(I.R2)); mix = (o['wl']*vM+o['lw']*vL)/(o['wl']+o['lw'])*e_(I.R2)
    val = {None: o['p1']*win+(1-o['p1'])*lose, 'w1': win, 'l1': lose, 'ww': vW*e_(I.R2), 'mix': mix, 'll': LLv}[O]
    def later(y):
        gw, g7 = (1+w)**(T(y)-T(*I.R2)), 1.07**(T(y)-T(*I.R2)); G = lambda al, *z: al*gw if al >= max(z) else max(z)*g7; h = s['q_wk']
        fW = s['q_to']*a[2]*g7+(1-s['q_to'])*(h*G(a[0], a[1])+(1-h)*G(a[0], a[3])); fM = lambda z: h*G(z[0], z[1], z[3])+(1-h)*G(z[0], z[3]); fL = s['q_cl']*c1*1.07**(T(y)-T(*I.END1))+(1-s['q_cl'])*c2*1.07**(T(y)-T(*I.END2))
        W1, L1 = ww1*fW+(1-ww1)*fM(b), lw*fM(c)+(1-lw)*fL; return {None: o['p1']*W1+(1-o['p1'])*L1, 'w1': W1, 'l1': L1, 'ww': fW, 'mix': (o['wl']*fM(b)+o['lw']*fM(c))/(o['wl']+o['lw']), 'll': fL}[O]
    k = (1+w)**-slip
    NE = (N1+n1)*fe(10)+sum(q[y]['r']*fee/(max(.01, vW)*(1+w)**(y-2))*fe(10)/fe(y) for y in range(2, 11))
    return dict(val=val*k, NE=NE, mg=q[10]['eb']/q[10]['sale'], win=win*k, lose=lose*k, wwv=vW*e_(I.R2)*k, mixv=mix*k, llv=LLv*k, vW=vW, vM=vM, vL=vL, PR1=PR1, n1=n1, N1=N1, C1=C1, AW=AW, Wb=Wb, biz=biz, cf=cf, stop=stop, pay=pay, rc=rc, al=a[0], wk=a[1], buy=a[2], cl=a[3], p5=later(2031)*k, p10=later(2036)*k, P=o['ww']*p3+(o['wl']+o['lw'])*q1, p3=p3, peak=peak, q=q, us=us, dm=dm, pt=pt, eyes=eyes, **{'o_'+k: v for k, v in o.items()})
WT = {'w1': lambda b: b['o_p1'], 'l1': lambda b: 1-b['o_p1'], 'ww': lambda b: b['o_ww'], 'mix': lambda b: b['o_wl']+b['o_lw'], 'll': lambda b: b['o_ll'], 'ap': lambda b: b['P'], None: lambda b: 1}
def allc(change=None, key='val', cond=None, vols=None, **k):
    """All three cases and the average. cond: the average counts each case by how likely that result is in it."""
    se, sc = copy.deepcopy(I.SERIES), copy.deepcopy(I.SCAL)
    if change: change(se, sc)
    o = [case(n, se, sc, **k) for n in CASES]; b = [case(n, se, sc) for n in CASES] if cond else o; z = [p*WT[cond](x)*(x['o_ev'] if k.get('L') else 1) for p, x in zip(sc['prob'], b if cond else o)]
    return [x[key] for x in o]+[sum(p*x[key] for p, x in zip(z, o))/sum(z)]
def sset(k, v): return lambda S, C: C.__setitem__(k, list(v) if isinstance(v, (list, tuple)) else [v]*3)
def smul(ks, f): return lambda S, C: [C.__setitem__(k, [x*f for x in C[k]]) for k in ks]
def sadd(k, f): return lambda S, C: C.__setitem__(k, [x+f for x in C[k]])
def both(*f): return lambda S, C: [x(S, C) for x in f]
def mul(keys, f, frm=0):
    def g(S, C):
        for k in keys: S[k] = {n: [a*(f if y >= frm else 1) for y, a in enumerate(v)] for n, v in S[k].items()}
    return g
def late(S, C):
    for k in ('ramp', 'ramd'): S[k] = {n: [0]+v[:-1] for n, v in S[k].items()}
    S['se_w'] = {n: v[:3]+[v[2]]+v[3:-1] for n, v in S['se_w'].items()}
def solve(f, target, lo, hi):
    if f(hi) < target: return None
    for _ in range(50):
        m = (lo+hi)/2
        if f(m) < target: lo = m
        else: hi = m
    return (lo+hi)/2
D1 = (2027, 6, 16); F = I.FRONT; PF = F['rev']*F['margin']*F['mult']/F['shares']; Y5 = (dt.date(2031, 12, 31)-VAL).days/365.25; P0 = allc(None, 'P')[3]
def zone(change=None, cond=None, day=None, **k):
    """Bottom, middle and top of my start-buying range after one change, or on a later day after a result. The odds of the big idea move with the odds of approval."""
    A = lambda key, **a: allc(change, key, cond, **{**k, **a})[3]; dw = k.get('w2', 0); t = T(*day) if day else 0; me = F['odds']*A('P')/P0 if k.get('O') not in ('ll', 'l1', 'mix') else 0
    if k.get('O') in ('w1', 'ww'): me = F['odds']*PA(k['O'])/P0
    f = lambda x: me*PF/1.11**(12-t)+(1-me)*A('val', w2=dw+x)*(1.11+dw+x)**t; p5 = me*PF/1.11**7+(1-me)*A('p5'); top = min(f(-.02), p5/1.07**(Y5-t)); return min(f(.02), .75*top), min(f(0), top), top, me
def PA(O):
    b = [case(n) for n in CASES]; g = lambda x: x['p3'] if O == 'ww' else (x['o_ww']*x['p3']+x['o_wl']*I.SCAL['q1'][b.index(x)])/x['o_p1']; z = [p*WT[O](x) for p, x in zip(I.SCAL['prob'], b)]; return sum(a*g(x) for a, x in zip(z, b))/sum(z)
def riv(k, won):
    sh, cl = I.RIVAL[k]['win' if won else 'lose']; L = rival(k, won); a = lambda key, **z: allc(None, key, L=L, vol=sh*cl, **z); return a, sum(p*case(n, L=L)['o_ev'] for p, n in zip(I.SCAL['prob'], CASES)), zone(L=L, vol=sh*cl)
def lodds(R=I.LISTN['Retina'], G=I.LISTN['Gene'], r=.5, g=.5):
    """Case odds from the launch record: shares of approved worlds, divided by each case's chance of approval."""
    sh = [(r*a/sum(R)+g*b/sum(G))/(r+g) for a, b in zip(R, G)]; z = [x/case(n)['P'] for x, n in zip(sh, CASES)]; return [x/sum(z) for x in z]
def idea(me, terms, frm, t=0):
    """Value and range with a big idea of odds me. frm: 'bull' takes the odds out of the bull case, 'all' out of every case."""
    v = terms['rev']*terms['margin']*terms['mult']/terms['shares']; pb = I.SCAL['prob']; w = [pb[0], pb[1], pb[2]-me] if frm == 'bull' else [x*(1-me) for x in pb]; A = lambda key, d=0: sum(a*case(n, w2=d)[key] for a, n in zip(w, CASES))
    f = lambda d: me*v/1.11**12+A('val', d); top = min(f(-.02), (me*v/1.11**7+A('p5'))/1.07**Y5); b = [case(n) for n in CASES]; pw = sum(p*x['o_p1'] for p, x in zip(pb, b)); t = T(*D1); W = lambda key, d=0: sum(a*x['o_p1']*case(n, w2=d, O='w1')[key] for a, x, n in zip(w, b, CASES))/pw   # the day after a first win: the idea needs that win
    wtop = min(me/pw*v/1.11**(12-t)+W('val', -.02)*1.09**t, (me/pw*v/1.11**7+W('p5'))/1.07**(Y5-t)); return dict(today=v/1.11**12, val=f(0), low=min(f(.02), .75*top), mid=min(f(0), top), top=top, wtop=wtop)
def ideas():
    b = case('Bull'); own = {k: F[k] for k in ('rev', 'margin', 'mult', 'shares')}; bl = dict(own, margin=b['mg'], shares=b['NE']); one_ = lambda lab, *a: dict(lab=lab, **idea(*a))
    return dict(margin=b['mg'], shares=b['NE'], bullwin=b['wwv'], rows=[one_('Left out, as modelled', 0, own, 'bull'), one_('2% out of the bull, first-draft terms', .02, own, 'bull'), one_("2% out of the bull, with the bull's margin and share count", .02, bl, 'bull'), one_("3% out of all three cases, with the bull's margin and share count", .03, bl, 'all')])
COST = ('rd_w', 'ga_w', 'se_w')
RUNS = [('base', 'As modelled', None, {}),
 ('w1', '4FRONT-1 wins, for certain', None, dict(O='w1', cond='w1')), ('l1', '4FRONT-1 fails, for certain', None, dict(O='l1', cond='l1')), ('ww', 'Both trials win, known today (approval still open)', None, dict(O='ww', cond='ww')), ('mix', 'One wins and one misses, known today', None, dict(O='mix', cond='mix')), ('ll', 'Both fail, known today', None, dict(O='ll', cond='ll')), ('sure', 'Both win and approval is certain, known today', None, dict(O='ww', P3=1, cond='ww')),
 ('sure0', 'Both trials certain to win, with the case odds unmoved', None, dict(O='ww')), ('gapu', 'True gap to Eylea one letter smaller in every case', sadd('mu', 1), {}), ('gapd', 'One letter larger', sadd('mu', -1), {}), ('gap18', 'True gap exactly the early reading, 1.8 letters, in every case', both(sset('mu', -1.8), sset('tau', .05)), {}), ('gap0', 'No gap at all', both(sset('mu', 0), sset('tau', .05)), {}), ('eyp', "EyePoint's gap, 3.75 letters, in every case", both(sset('mu', -3.75), sset('tau', .05)), {}), ('lst', 'Centre at the average of the nine programmes, -1.5, in every case', sset('mu', -1.53), {}), ('sd1', 'Patients spread 13.5 letters, the company figure', sset('sd', 13.5), {}), ('sd2', 'Patients spread 10.1 letters, as in LUGANO', sset('sd', 10.1), {}),
 ('two', 'The FDA always wants two wins', sset('q1', 0), {}), ('one', 'One win is as good as two', sset('q1', 1), {}), ('saf0', 'No extra safety risk', sset('saf', 1), {}), ('safd', 'Extra safety risk four times as large', sset('saf', [.68, .80, .88]), {}),
 ('pxh', 'Price a third lower: $27,000, $40,000 and $50,000', smul(('px0',), 2/3), {}), ('px99', 'Price $99,000 in every case', sset('px0', 99), {}), ('pxu', 'Price 12% higher in every case', smul(('px0',), 1.12), {}), ('pxd', 'Price 6% lower', smul(('px0',), .94), {}), ('px457', 'Price $45,000, $70,000 and $90,000', sset('px0', [45, 70, 90]), {}), ('px60', 'Price $60,000 in every case', sset('px0', 60), {}), ('clh', 'Half as many patients choose a gene therapy', both(smul(('cls',), .5), smul(('conv',), .5)), {}), ('cld', 'Twice as many', both(smul(('cls',), 2), smul(('conv',), 2)), {}), ('n16', "The company's 160,000 new patients in every case", sset('new', 160000), {}), ('b20', 'Bull: a gene therapy for 20% of all new patients, as in management\'s research', lambda S, C: C.__setitem__('cls', C['cls'][:2]+[.20/C['open'][2]]), {}), ('ptd', 'Patients 6% fewer in every case', both(smul(('cls',), .94), smul(('conv',), .94)), {}), ('ptu', 'Patients 12% more', both(smul(('cls',), 1.12), smul(('conv',), 1.12)), {}), ('n70', '70,000 new patients a year in every case, a stress test', sset('new', 70000), {}), ('late', 'Launch a year later', late, {}),
 ('d0', 'The diabetic trial fails, for certain', sset('q_d', 0), {}), ('d1', 'The diabetic trial wins, for certain', sset('q_d', 1), {}), ('ot0', 'Nothing more from Otsuka or Europe', both(smul(('xu', 'oty'), 0), lambda S, C: S.update(ms=[0]*11, os=[0]*11)), {}), ('ot1', 'All $335.5M of Otsuka milestones', lambda S, C: S.__setitem__('ms', {n: [x*335.5/sum(v) for x in v] for n, v in S['ms'].items()}), {}), ('lu0', 'Nothing from the lung programme', sset('lu', 0), {}),
 ('nob', 'No strong buyer, ever', sset('q_to', 0), {}), ('buy', 'A strong buyer always comes after two wins', sset('q_to', 1), {}), ('bcap', 'A strong buyer pays no more than $2,200M, as J&J paid for Ollin', sset('b_hi', 2200), {}), ('xm', 'Market pays 5.3 times sales in 2034 in every case', sset('x_m', 5.3), {}), ('xl', 'Market pays 1.8 times sales in every case', sset('x_m', 1.8), {}),
 ('r2x', 'Twice as much new money after a first win', smul(('r1',), 2), {}), ('nofee', 'New shares sold with no discount and no fees', None, dict(nofee=True)), ('nost', 'No staff awards', None, dict(nostaff=True)), ('cst', 'Running costs a fifth lower from 2028', mul(COST, .8, 2), {}), ('csth', 'Running costs a fifth higher from 2028', mul(COST, 1.2, 2), {}), ('b27', '2027 costs $30M higher', lambda S, C: S.__setitem__('rd_w', {n: [v[0], v[1]+30]+v[2:] for n, v in S['rd_w'].items()}), {}), ('nol', 'Tax losses lost to a change of owners', sset('nol0', 0), {}), ('half', 'Results half a year later, at $30M of extra cost', lambda S, C: S.__setitem__('rd_w', {n: [v[0], v[1]+30]+v[2:] for n, v in S['rd_w'].items()}), dict(slip=.5)),
 ('iss0', 'New shares after a first win at each case\'s full value, as in the first draft', sset('pw', 1e6), {}), ('iss1', 'At today\'s price in every case', sset('pw', 1), {}), ('iss2', 'At twice today\'s price in every case', sset('pw', 2), {}), ('r2h', 'Half as much new money after a first win', smul(('r1',), .5), {}), ('cut0', 'No saving after a first miss', sset('cut', 0), {}), ('cut45', '$45M saved after a first miss', sset('cut', 45), {}),
 ('o1', 'Case odds from retina injections alone', sset('prob', lodds(g=0)), {}), ('o2', 'Case odds from gene therapies alone', sset('prob', lodds(r=0)), {}), ('o4', 'Case odds with no copies of older drugs in the list', sset('prob', lodds((4, 2, 3))), {}), ('o5', 'Case odds if Lyfgenia now sells over $390M', sset('prob', lodds(G=(11, 5, 0))), {}), ('o3', 'Case odds of my first draft: 63.9%, 26.8% and 9.3%', sset('prob', [.639, .268, .093]), {}), ('r9', 'Discount rate 9%', None, dict(w2=-.02)), ('r13', 'Discount rate 13%', None, dict(w2=.02))]
def main():
    out = {'runs': [(k, lab, [round(x, 4) for x in allc(c, **a)]+[round(x, 4) for x in (zone(c, **a)[:3])]+[round(zone(c, 'w1', D1, **{**a, 'O': 'w1'})[2], 4) if 'O' not in a else None]) for k, lab, c, a in RUNS]}; wt = lambda c=None, **a: allc(c, **a)[3]; b = [case(n) for n in CASES]
    out['need'] = {'gap': solve(lambda x: wt(sadd('mu', x)), PRICE, 0 if wt() < PRICE else -4, 6), 'px': solve(lambda x: wt(smul(('px0',), x)), PRICE, .2, 20), 'pat': solve(lambda x: wt(both(smul(('cls',), x), smul(('conv',), x))), PRICE, .2, 20)}
    x3 = solve(lambda x: wt(None, O='ww', P3=x), PRICE, .5, 1); out['need'].update(P=x3 if x3 is None or x3 > .86 else None, sure=wt(None, O='ww'), both=wt(None, O='ww', P3=1))   # chance of approval needed if both trial wins were certain in every case, case odds unmoved
    p1 = sum(p*x['o_p1'] for p, x in zip(I.SCAL['prob'], b)); l = allc(None, 'lose', 'l1')[3]; out['need']['win1'] = (PRICE-(1-p1)*l)/p1*1.11**T(*I.R1)
    d1, d2 = D1, (2028, 1, 1); z4 = lambda t: dict(zip(('low', 'mid', 'top', 'me'), t))
    out['after'] = {'w1': z4(zone(None, 'w1', d1, O='w1')), 'l1': z4(zone(None, 'l1', d1, O='l1')), 'ww': z4(zone(None, 'ww', d2, O='ww')), 'mix': z4(zone(None, 'mix', d2, O='mix')), 'll': z4(zone(None, 'll', d2, O='ll'))}
    out['rival'] = {}
    for k in I.RIVAL:
        for won in (True, False):
            a, ev, z = riv(k, won); out['rival'][k+('_w' if won else '_l')] = dict(chance=ev, val=a('val'), p1=a('o_p1')[3], ww=a('o_ww')[3], P=a('P')[3], win=allc(None, 'win', L=rival(k, won), vol=math.prod(I.RIVAL[k]['win' if won else 'lose']))[:3], **z4(z), share=I.SCAL['shr'][1]*I.RIVAL[k]['win' if won else 'lose'][0], vol=math.prod(I.RIVAL[k]['win' if won else 'lose']))
    ev = lambda f: solve(lambda x: zone(both(smul(('px0',), x)), 'w1', D1, O='w1')[2], f, .3, 3); pz = lambda f: solve(lambda x: zone(smul(('px0',), x))[2], f, .3, 4); out['flip'] = dict(event=ev(PRICE), watch=pz(PRICE/1.25), start=pz(PRICE))   # price of the drug, times mine, at which each word starts
    out['idea'] = ideas(); out['lodds'] = lodds()
    out['typ'] = odds(dict(I.SCAL and {k: v[1] for k, v in I.SCAL.items()}, mu=I.TYP[0], tau=I.TYP[1]))
    Path(__file__).parent.joinpath('data/processed/reruns.json').write_text(json.dumps(out, indent=1))
    for k, lab, v in out['runs']: print(f'{lab[:80]:82}', *[f'{x:7.2f}' if x is not None else '      -' for x in v], 'BUY' if PRICE <= v[6] else 'watch' if PRICE <= 1.25*v[6] else 'watch, event' if v[7] and PRICE <= v[7] else 'TOO DEAR')
    for k in ('need', 'after', 'typ', 'idea', 'lodds', 'flip'): print(k, out[k])
    for k, v in out['rival'].items(): print(k, {a: ([round(z, 3) for z in x] if isinstance(x, list) else round(x, 3)) for a, x in v.items()})
    for n, o in zip(CASES, b):
        print('\n', n, {k: round(v, 3) for k, v in o.items() if isinstance(v, float)})
        for k in ('eyes', 'us', 'dm', 'pt'): print('  ', k.ljust(4), [round(x) for x in o[k]])
        for k in ('eb', 'f', 'r', 'C', 'tax'): print('  ', k.ljust(4), [round(x[k]) for x in o['q']])
if __name__ == '__main__': main()
