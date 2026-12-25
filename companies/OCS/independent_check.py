"""Second calculation of the OCS value in plain Python, separate from the workbook formulas. Also runs the what-if tests and writes data/processed/reruns.json.
model.py types those results into the WhatIf tab and checks that the unchanged run equals the workbook.
Shares sold after the trial result are priced at the case's own value, so their cost to holders is the money raised plus the discount: no share price has to be typed in."""
import copy, datetime as dt, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import inputs as I
sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'shared/scripts'))
import market
CASES = I.CASES; _d, PRICE = market.close('OCS'); VAL = dt.date.fromisoformat(_d); NY = 25
T = lambda y, m=12, d=31: (dt.date(y, m, d)-VAL).days/365
def opt(v, N, O=None): return v*N/(N+sum(a*(1-c/v) for a, c in (O or I.OPTS) if v > c)) if v > 0 else 0
def lica(s):
    """What licaminlimab is worth to Oculis in mid-2027 after a trial win: its share of a partner's value."""
    w = s['wacc']; pv = sum(s['l_pk']*r*s['l_cm']*(1-s['tax'])/(1+w)**k for k, r in enumerate(I.L_RAMP)); cost = sum(s['l_cost']/3/(1+w)**k for k in range(3))
    return s['l_sp']*max(0, s['l_p2']*pv-cost)
def p1of(s):
    """One chain: base rate, cut for the class, the drug's own trial, PIONEER-1, PIONEER-2 given a first win."""
    o = s['prior']/(1-s['prior'])*s['cls']*s['bf']; q = o/(1+o); p1 = q*s['pow']+(1-q)*s['fp']; q2 = q*s['pow']/p1; return p1, q, q2, q2*s['pow']+(1-q2)*s['fp']
def p23of(s): p2 = p1of(s)[3]; return (p2+(1-p2)*s['q1'])*s['p3']   # two wins, or one win and the FDA accepts it
def jzs(p, a, b, r=2**-.5):
    """How far a two-sided p-value from two groups moves the odds: the default t test of Rouder and others (2009), summed by hand."""
    import math; v = a+b-2; N = a*b/(a+b); quad = lambda f, lo, hi, n: (hi-lo)/n*(sum(f(lo+i*(hi-lo)/n) for i in range(1, n))+(f(lo)+f(hi))/2); c = math.gamma((v+1)/2)/math.sqrt(v*math.pi)/math.gamma(v/2)
    t = solve(lambda x: -2*quad(lambda z: c*(1+z*z/v)**(-(v+1)/2), x, 60, 6000), -p, 0, 20)
    return quad(lambda u: (1+N*r*r*math.exp(u))**-.5*(1+t*t/((1+N*r*r*math.exp(u))*v))**(-(v+1)/2)*(2*math.pi)**-.5*math.exp(-u/2-math.exp(-u)/2), -12, 40, 20000)/(1+t*t/v)**(-(v+1)/2)
def case(n, ser=I.SERIES, sca=I.SCAL, P1=None, P23=None, PL=None, w2=0, free=False, c0=0, mult=1, N0=None, LV=None, slip=0):
    i = CASES.index(n); s = {k: v[i] for k, v in sca.items()}; S = {k: v[n] if isinstance(v, dict) else v for k, v in ser.items()}; w = s['wacc']; Y = range(NY)
    p1 = p1of(s)[0] if P1 is None else P1; p23 = p23of(s) if P23 is None else P23; pl = s['p_l']; Lv = lica(s) if LV is None else LV
    g = lambda k, y: S[k][y] if y < 11 else S[k][10]
    # ---- sales if approved
    K = lambda y, last: 1 if y <= last else {1: s['e1'], 2: s['e2']}.get(y-last, s['e3'])
    k1 = [K(2026+y, s['y1']) for y in Y]; k2 = [K(2026+y, s['y2']) for y in Y]; kp = [s['q_pat']*b+(1-s['q_pat'])*a for a, b in zip(k1, k2)]
    pat = [s['cases']*s['reach']*s['take']*(g('ramp', y))*kp[y] for y in Y]; px = [s['px0']*(1+s['pg'])**max(0, y-4) for y in Y]
    us = [a*b/1000 for a, b in zip(pat, px)]; xu = [s['xus']*g('ramp', y)*k2[y] for y in Y]; ex = [s['q_x']*s['extp']*(min(1, S['ramx'][10]+.2*(y-10)) if y > 10 else S['ramx'][y])*kp[y] for y in Y]
    # ---- if all goes well and it stays alone
    infl = lambda y: (1+s['infl'])**max(0, y-10); fall = lambda y: .2+.8*kp[y]/kp[10] if y > 10 else 1
    cost = [(g('rd_w', y)+g('ga_w', y)+g('se_w', y))*infl(y)*fall(y) for y in Y]; li = [0, pl*Lv]+[0]*(NY-2); gr = [S['gr_d'][y] if y < 11 else 0 for y in Y]; one = [S['one_d'][y] if y < 11 else 0 for y in Y]
    cg = [us[y]*s['cg']+ex[y]*s['xcg'] for y in Y]; cx = [S['capex'][y] if y < 11 else 1 for y in Y]
    fr = lambda y: .25 if y == 0 else 1; C, ar, iv, ap, nol = I.C0+c0, I.AR0, I.INV0, I.AP0, s['nol0']; q, loss = [], []
    for y in Y:
        sale = us[y]+xu[y]+ex[y]; eb = sale+li[y]+gr[y]-cg[y]-cost[y]-one[y]; ii = C*s['y_c']*fr(y); x = eb+ii
        use = min(nol, max(0, x)); loss.append(max(0, -x)); nol = min(nol+loss[-1]-use, sum(loss[max(0, y-6):y+1])+(s['nol0'] if y < 7 else 0)); tax = s['tax']*(max(0, x)-use)
        a_, v_, p_ = s['ar']*sale, s['inv']*cg[y], s['ap']*(cost[y]+cg[y])/fr(y); dn = a_+v_-p_-(ar+iv-ap); ar, iv, ap = a_, v_, p_
        f = eb-tax-dn-cx[y]; r = max(S['plan'][y], s['minc']-(C+f+ii) if y > 1 else 0, 0) if y < 11 else 0; C += f+ii+r; fv = f if y < 11 else max(0, f)   # after 2036 a business that loses money is stopped, not funded
        q.append(dict(sale=sale, eb=eb, ii=ii, tax=tax, use=use, nol=nol, dn=dn, f=fv, r=r, C=C, ap=ap, ar=ar, iv=iv, cost=cost[y]))
    # ---- value on the day PIONEER-1 reports. The yearly path is dated from the end of 2027 and moves back with that day
    fee = 1 if free else 1/(1-s['disc']); rate = lambda y: 0 if free else s['staff'] if y <= 4 else s['staff2']; st = rate(1); w += w2; fe = lambda y: 1 if y < 2 else fe(y-1)*(1+rate(y)); mid = lambda y: (1+w)**-(y-1.5)/(fe(y-1)*(1+rate(y))**.5); end = lambda y: (1+w)**-(y-1)/fe(y); C1 = q[1]['C']+((PL-pl)*Lv if PL is not None else 0)
    N1 = (N0 or I.N0_BASIC+I.N0_DEAL)*(1+st); s34 = q[8]['sale']; cf = sum(q[y]['f']*mid(y) for y in range(9, NY))/end(8); biz = (cf+s['x_m']*mult*s34)/2
    AW = sum(q[y]['f']*mid(y) for y in range(2, 9))+max(0, biz)*end(8); rc = sum(q[y]['r']*(fee-1)*end(y) for y in range(3, NY)); r2 = q[2]['r']
    stop = max(0, C1+q[2]['f']+q[2]['ii']+r2-.5*cost[3]-q[2]['ap']+q[2]['ar']-s['clo']); H = p23*(C1+AW-rc+r2)+(1-p23)*stop*end(3)-r2*fee
    al = opt(max(0, H)/N1, N1); c1 = max(0, C1-q[1]['ap']+q[1]['ar']-s['clo'])/N1; c2 = max(0, C1-s['wait']-q[1]['ap']+q[1]['ar']-s['clo'])/N1/(1+st)
    buy = max(opt((C1+s['bp']*mult)/N1, N1), al); wkv = opt((C1+s['wk']*mult)/N1, N1); go = s['q_wk']*max(wkv, al)+(1-s['q_wk'])*max(al, c1); win28 = s['q_to']*buy+(1-s['q_to'])*go
    lose = s['q_cl']*c1/(1+w)**T(*I.END1)+(1-s['q_cl'])*c2/(1+w)**T(*I.END2); win = max(win28/(1+w)**T(*I.RES), lose); val = p1*win+(1-p1)*lose
    F7 = lambda y, a, b: 1.07**(T(y)-T(a, *b)); fl = lambda y: s['q_cl']*c1*F7(y, I.END1[0], I.END1[1:])+(1-s['q_cl'])*c2*F7(y, I.END2[0], I.END2[1:])
    gw, g7 = (lambda y: (1+w)**(T(y)-T(*I.RES))), (lambda y: 1.07**(T(y)-T(*I.RES))); gg = lambda y: s['q_wk']*(al*gw(y) if al >= wkv else wkv*g7(y))+(1-s['q_wk'])*(al*gw(y) if al >= c1 else c1*g7(y)); p5, p10 = (p1*(s['q_to']*buy*1.07**(T(y)-T(*I.RES))+(1-s['q_to'])*gg(y))+(1-p1)*fl(y) for y in (2031, 2036))
    val, win, lose, p5, p10 = (x*(1+w)**-slip for x in (val, win, lose, p5, p10))   # slip: the first result comes this many years later
    return dict(p1=p1, p23=p23, P=p1*p23, val=val, win=win, lose=lose, win28=win28, buy=buy, al=al, wkv=wkv, go=go, c1=c1, c2=c2, N1=N1, C1=C1, AW=AW, biz=biz, cf=cf, s34=s34, H=H, stop=stop, rc=rc, L=Lv, p5=p5, p10=p10, q=q, us=us, xu=xu, ex=ex, pat=pat, px=px, kp=kp)
def allc(change=None, key='val', cond=None, **k):
    se, sc = copy.deepcopy(I.SERIES), copy.deepcopy(I.SCAL)
    if change: change(se, sc)
    o = [case(n, se, sc, **k)[key] for n in CASES]; b = [case(n, se, sc) for n in CASES] if cond else None   # a win is likelier in the better cases, so the average win counts those cases more
    z = [p*(1 if not cond else b[i]['p1'] if cond == 'w' else 1-b[i]['p1'] if cond == 'l' else b[i]['P']) for i, p in enumerate(sc['prob'])]; return o+[sum(p*v for p, v in zip(z, o))/sum(z)]
def sset(k, v): return lambda S, C: C.__setitem__(k, list(v) if isinstance(v, (list, tuple)) else [v]*3)
def smul(ks, f): return lambda S, C: [C.__setitem__(k, [x*f for x in C[k]]) for k in ks]
def mul(keys, f, frm=0):
    def g(S, C):
        for k in keys:
            if isinstance(S[k], dict): S[k] = {n: [a*(f if y >= frm else 1) for y, a in enumerate(v)] for n, v in S[k].items()}
            else: S[k] = [a*(f if y >= frm else 1) for y, a in enumerate(S[k])]
    return g
def late(S, C):
    for k in ('ramp', 'ramx'): S[k] = {n: [0]+v[:-1] for n, v in S[k].items()}
    S['se_w'] = {n: v[:4]+[v[3]]+v[4:-1] for n, v in S['se_w'].items()}
def both(*f): return lambda S, C: [x(S, C) for x in f]
def later(S, C):
    """Half a year more of overhead and trial upkeep before the first result, about $20m."""
    v = S['one_d']; S['one_d'] = {n: [x[0], x[1]+20]+list(x[2:]) for n, x in (v.items() if isinstance(v, dict) else ((n, v) for n in CASES))}
COST = ('rd_w', 'ga_w', 'se_w')
def fxr(x):
    """The franc moves by x against the dollar. CHF 142.1m of the cash was in francs, and I take overhead as a franc cost."""
    return both(mul(('ga_w',), 1+x), smul(('nol0',), 1+x)), dict(c0=142.1*I.FX*x)
def solve(f, target, lo, hi):
    if f(hi) < target: return None
    for _ in range(60):
        m = (lo+hi)/2
        if f(m) < target: lo = m
        else: hi = m
    return (lo+hi)/2
RUNS = [('base', 'As modelled', None, {}),
 ('p1w', 'PIONEER-1 wins, for certain (approval still open)', None, dict(P1=1, cond='w')), ('p1l', 'PIONEER-1 fails, for certain', None, dict(P1=0, cond='l')), ('sure', 'Privosegtor is approved, for certain', None, dict(P1=1, P23=1, cond='a')), ('bio', 'Chance of approval at the eye-drug rate from phase 3, 46.7%, in every case', None, dict(P1=.512, P23=.912)), ('bio2', 'Chance of approval at the eye-drug rate from phase 2, 16.6%, in every case', None, dict(P1=.355, P23=.467)),
 ('cls1', 'The earlier failures of nerve-saving drugs are ignored', sset('cls', 1), {}), ('cls0', 'They count double: odds cut to a quarter', sset('cls', .25), {}), ('two', 'The FDA always wants two winning trials', sset('q1', 0), {}), ('one', 'One winning trial is always enough', sset('q1', 1), {}),
 ('plw', 'PREDICT-1 wins, for certain', None, dict(PL=1)), ('pll', 'PREDICT-1 fails, for certain', None, dict(PL=0)),
 ('l300', 'PREDICT-1 wins for certain and a partner pays what Bayer paid for Perfuse, $300m', None, dict(PL=1, LV=300)),
 ('c18', 'Only today\'s 18.2% of patients are reached', sset('reach', .182), {}), ('c30', 'The company\'s 30,000 US cases, in every case', sset('cases', 30000), {}), ('c30r', '30,000 cases and nine in ten reached', both(sset('cases', 30000), sset('reach', .9)), {}),
 ('px2', 'Price doubled', smul(('px0',), 2), {}), ('pxh', 'Price halved', smul(('px0',), .5), {}), ('x0', 'No wider use, ever', sset('q_x', 0), {}), ('x1', 'Works in MS relapse or NAION too, for certain, if it works in optic neuritis', sset('q_x', 1), {}),
 ('pat0', 'The 2040 patents fail: copies from 2037 or 2038', sset('q_pat', 0), {}), ('pat1', 'The 2040 patents hold', sset('q_pat', 1), {}), ('late', 'Launch one year later', late, {}),
 ('slip', 'PIONEER-1 reports in November 2028, half a year later than I plan', later, dict(slip=.5)), ('early', 'PIONEER-1 reports at the end of 2027, the company\'s date', lambda S, C: S.__setitem__('one_d', [6.8]+[0]*10), dict(slip=T(2027)-T(*I.RES))),
 ('buy', 'A buyer always comes after a win, at the price in each case', sset('q_to', 1), {}), ('pxo', 'The last version\'s net prices: $60,000, $120,000 and $200,000', both(sset('px0', [60, 120, 200]), sset('xus', [3, 13, 56])), {}), ('wo', 'The last version\'s case odds: 35%, 45% and 20%', sset('prob', [.35, .45, .20]), {}), ('bfo', 'The small trial counts for the most a p-value can say: 2, 5.8 and 16.7 times', sset('bf', [2.0, 5.8, 16.7]), {}), ('q1o', 'The FDA accepts one win twice as often', sset('q1', [.10, .20, .30]), {}),
 ('nob', 'No buyer after a win, ever', sset('q_to', 0), {}), ('b22', 'A buyer always comes and pays what J&J paid for Ollin, $2.2bn', both(sset('q_to', 1), sset('bp', 2200)), {}),
 ('best', 'Privosegtor is approved for certain and a buyer always pays $2.2bn', both(sset('q_to', 1), sset('bp', 2200)), dict(P1=1, P23=1, cond='a')),
 ('nofee', 'New shares are sold with no discount and no fees', sset('disc', 0), {}), ('nost', 'No staff awards', both(sset('staff', 0), sset('staff2', 0)), {}), ('st3', 'Staff awards stay at 3% of shares a year for ever', sset('staff2', .03), {}), ('st2', 'Staff awards at the last version\'s 2%, then 1%', both(sset('staff', .02), sset('staff2', .01)), {}),
 ('free', 'No new shares and no staff shares', None, dict(free=True)), ('r300', 'Twice as many new shares after a win', lambda S, C: S.__setitem__('plan', {n: v[:2]+[2*v[2]]+v[3:] for n, v in S['plan'].items()}), {}),
 ('cst', 'Running costs one fifth lower from 2028', mul(COST, .8, 2), {}), ('csth', 'Running costs one fifth higher from 2028', mul(COST, 1.2, 2), {}), ('cl', 'After a failure the company closes at once, always', sset('q_cl', 1), {}), ('dr', 'After a failure it always spends another year first', sset('q_cl', 0), {}), ('dr2', 'After a failure it spends another year and twice as much', both(sset('q_cl', 0), sset('wait', 90)), {}),
 ('fxu', 'The franc rises 10% against the dollar', *fxr(.1)), ('fxd', 'The franc falls 10% against the dollar', *fxr(-.1)),
 ('r9', 'Discount rate 9%', None, dict(w2=-.02)), ('r13', 'Discount rate 13%', None, dict(w2=.02)), ('mh', 'Buyers and the market pay half as much again', None, dict(mult=1.5)), ('ml', 'Buyers and the market pay a quarter less', None, dict(mult=.75))]
DAY = (I.RES[0], I.RES[1], I.RES[2]+1)
def top(f, p5): return min(f(-.02), p5/1.07**((dt.date(2031, 12, 31)-VAL).days/365.25))
def zone(change=None, **k):
    """Top and bottom of my start-buying range after one change. The odds of the big idea move with the odds of approval."""
    S, F = I.SCAL, I.FRONT; pf = F['rev']*F['margin']*F['mult']/F['shares']; w = lambda key, **a: allc(change, key, **{**k, **a})[3]; me = F['odds']*w('P')/allc(None, 'P')[3]
    dw = lambda x: (k.get('w2', 0)+x); f = lambda x: me*pf/1.11**12+(1-me)*w('val', w2=dw(x)); p5 = me*pf/1.11**7+(1-me)*w('p5'); return min(f(.02), .75*top(f, p5)), min(f(0), top(f, p5)), top(f, p5)
def after(kind):
    """My buying range just after a trial result. The three cases and the big idea get new odds, because a win is likelier in the better cases."""
    S, F = I.SCAL, I.FRONT; pr = [case(n)['p1'] if kind[0] == 'P' else S['p_l'][i] for i, n in enumerate(CASES)]; won = kind[1] == 'w'; po = [p*(a if won else 1-a) for p, a in zip(S['prob'], pr)]; po = [x/sum(po) for x in po]
    if kind[0] == 'L': po = list(S['prob'])   # another drug: its result says nothing about optic neuritis
    if kind[-1] == 'x': po = list(S['prob'])
    day = DAY if kind[0] == 'P' else (2027, 1, 8); pf = F['rev']*F['margin']*F['mult']/F['shares']; pa = lambda z: sum(a*case(n)['P'] for a, n in zip(z, CASES)); w0 = pa(S['prob'])
    if kind[0] == 'P': me = F['odds']*sum(a*case(n)['p23'] for a, n in zip(po, CASES))/w0 if won else 0; k = dict(P1=1 if won else 0)
    else: me = F['odds']*pa(po)/w0; k = dict(PL=1 if won else 0)
    g = lambda w: (1+w)**T(*day); fv = lambda dw: (1-me)*sum(a*case(n, w2=dw, **k)['val'] for a, n in zip(po, CASES))*g(.11+dw)+me*pf/1.11**(T(2038)-T(*day))
    p5 = (1-me)*sum(a*case(n, **k)['p5'] for a, n in zip(po, CASES))+me*pf/1.11**7; low, mid, hi = fv(.02), fv(0), fv(-.02); top = min(hi, p5/1.07**(T(2031)-T(*day))); mid = min(mid, top); return dict(low=min(low, .75*top), mid=mid, top=top, odds=me, po=po, more=mid*.75)
if __name__ == '__main__':
    import csv
    price = round(PRICE, 2); wt = lambda c=None, **a: allc(c, **a)[3]
    out = {'runs': [(k, lab, [round(x, 4) for x in allc(c, **a)]+[round(x, 4) for x in zone(c, **a)]) for k, lab, c, a in RUNS]}
    
    def f1(m, key='val'):   # the odds of a win go up by the same factor in each case, so the cases stay apart
        r = [(p, case(n)['p1'], n) for p, n in zip(I.SCAL['prob'], CASES)]; q = [m*x/(1-x)/(1+m*x/(1-x)) for _, x, _ in r]; return sum(a[0]*(z if key == 'P' else case(a[2], P1=z)['val']) for a, z in zip(r, q))
    m_ = solve(f1, price, .1, 1e4); out['need'] = {'p1': f1(m_, 'P') if m_ else None,   # None: even a certain win leaves the value under the price
                    'bp': solve(lambda x: wt(both(sset('q_to', 1), sset('bp', x))), price, 10, 20000), 'px': solve(lambda x: wt(smul(('px0',), x)), price, .5, 20), 'pat': solve(lambda x: wt(smul(('cases',), x)), price, .5, 20), 'winpx': None}
    b = allc(None, 'lose', 'l')[3]; pw = sum(p*case(n)['p1'] for p, n in zip(I.SCAL['prob'], CASES)); out['need']['p1w'] = pw; out['need']['winpx'] = (price-(1-pw)*b)/pw*1.11**T(*DAY); out['need']['P'] = sum(p*case(n)['P'] for p, n in zip(I.SCAL['prob'], CASES))
    out['jzs'] = [jzs(.069, 15, 13), jzs(.004, 15, 14)]
    out['after'] = {k: after(k) for k in ('Pw', 'Pwx', 'Pl', 'Lw', 'Ll')}
    Path(__file__).parent.joinpath('data/processed/reruns.json').write_text(json.dumps(out, indent=1))
    for k, lab, v in out['runs']: print(f'{lab[:88]:90}', *[f'{x:7.2f}' for x in v], {True: 'BUY', False: 'watch' if price <= 1.25*v[6] else ''}[price <= v[6]])
    print(out['need']); [print(k, {a: (round(b, 3) if isinstance(b, float) else b) for a, b in v.items()}) for k, v in out['after'].items()]; print('p5', allc(key='p5'), 'p10', allc(key='p10'))
    for n in CASES:
        o = case(n); print('\n', n, {k: round(v, 3) for k, v in o.items() if isinstance(v, float)})
        for k in ('pat', 'us', 'xu', 'ex'): print('  ', k.ljust(4), [round(x) for x in o[k]])
        for k in ('eb', 'f', 'r', 'C', 'tax'): print('  ', k.ljust(4), [round(x[k]) for x in o['q']])
