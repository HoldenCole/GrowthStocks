"""Second calculation of the BIOA model in plain Python. Reads inputs.py only. Writes data/processed/reruns.json for the WhatIf tab.
Run before build.py after any change of input."""
import copy, datetime as dt, importlib.util, json
from pathlib import Path
HERE = Path(__file__).parent
_s = importlib.util.spec_from_file_location('bioa_inputs', HERE/'inputs.py'); X = importlib.util.module_from_spec(_s); _s.loader.exec_module(X)
PRICE = 5.21; Y = range(2028, 2047)
yr = lambda d: (dt.date(*d)-dt.date(*X.T0)).days/365
abst = lambda y: (dt.date(int(y), 1, 1)-dt.date(*X.T0)).days/365+(y-int(y))     # calendar point, e.g. 2031.5, in years from today

def shares(V, n):
    """Per share after options and warrants (treasury method), counted once."""
    if V <= 0: return 0.0
    v = V/n; return V/(n+sum(o*(1-k/v) for _, o, k in X.OPTS if v > k))
def cash_path(i):
    C = [i['cash0']]
    for y in range(11):
        fr = .25 if y == 0 else 1; C.append(C[-1]+i['cashin'][y]-i['cost'][y]+C[-1]*i['y_c']*fr)
    return C[1:]                                                                 # year ends 2026 ...
def drug(i, k, td, w):
    """Worth on day td (years from today) of taking a drug on after its phase 2 win. Year by year to 2046."""
    p = i[k]; start = X.D[k][0]+dt.date(*X.D[k]).timetuple().tm_yday/365; inf = lambda y: (1+i['infl'])**(y-2026); pv1 = pv2 = s1 = s2 = 0; sy = int(start)-2026; nol = i['nol0']+sum(i['cost'][1:sy])+i['cost'][sy]*(start-int(start)); p3c = dict(p['p3'])
    for y in Y:
        a, b = max(y, start), min(y+1, p['p3end'])                               # before the phase 3 result
        if b > a:
            c = i['core']*inf(y)*(b-a)+p3c.get(y, 0); t = abst((a+b)/2)-td; pv1 += c/(1+w)**t; s1 += c; nol += c
        a, b = max(y, p['p3end']), min(y+1, p['y0'])                             # after a win, before the first sale
        if b > a:
            c = i['core']*inf(y)*(b-a)+(p['pre'] if y == p['y0']-1 else 0); t = abst((a+b)/2)-td; pv2 += c/(1+w)**t; s2 += c; nol += c
    val = []; peak = []; path = []
    for s in range(3):
        pk = p['pat']*p['trt']*p['bad']*p['sh'][s]*p['px']/1000; v = 0; L = nol; pw = 0; row = []
        for y in Y:
            if y < p['y0']: row.append((0, 0, 0)); continue
            keep = 1 if y <= i['last'] else i['tail'] if y == i['last']+1 else 0; rmp = i['ramp'][min(y-p['y0'], len(i['ramp'])-1)]
            us = pk*(1+i['pg'])**(y-2026)*rmp*keep*((1-p['cut']) if y >= p['ycut'] else 1); eb = us*(1+i['xus'])-us*i['vc']-p['fix'][s]*inf(y)*(.6 if y == p['y0'] else 1)*(1 if keep == 1 else keep)
            use = min(L, i['nol_lim']*max(0, eb)); L = L-use+max(0, -eb); tax = i['tax']*(max(0, eb)-use); W = i['wc']*us; f = eb-tax-(W-pw); pw = W; v += f/(1+w)**(abst(y+.5)-td); row.append((us, eb, f))
        val.append(max(0, v)); peak.append(pk); path.append(row)
    A = sum(a*b for a, b in zip(i['size'], val)); p3, pf = i['p3_'+k], i['pf_'+k]
    L = i['nol0']+sum(i['cost'][1:sy])+i['cost'][sy]*(start-int(start)); R = 0; rp = []       # royalties from a partner on average sales, taxed after losses
    for j, y in enumerate(Y):
        r = i['roy']*(1+i['abroad'])*sum(a*path[s][j][0] for s, a in enumerate(i['size'])); use = min(L, i['nol_lim']*r); L -= use; f = r-i['tax']*(r-use); rp.append(r); R += f/(1+w)**(abst(y+.5)-td)
    return dict(E=-pv1+p3*(-pv2+pf*A), roy=p3*pf*R, rp=rp, pv1=pv1, pv2=pv2, s1=s1, s2=s2, A=A, sizes=val, peak=peak, path=path, nol=nol)
def value(i, w=None, detail=False):
    w = i['wacc'] if w is None else w; C = cash_path(i); g = 1+w; N0 = X.SHARES; N = lambda t: N0*(1+i['staff'])**t; o = X.odds(i)
    te, ts, ta, tb, tc = (yr(X.D[k]) for k in ('eye', 'sec', 'art', 'pay_base', 'pay_bear')); G = i['gap']
    Ce = C[1]+31/366*(i['cashin'][2]-i['cost'][2]+C[1]*i['y_c']); Cs = C[2]+.5*(i['cashin'][3]-i['cost'][3]+C[2]*i['y_c'])
    pl = i['plat']/N0
    base_d = (i['pay']*Ce+i['rights'])/N(tb); base = base_d/g**tb+.5*pl; bear_d = i['pay_bear']*Cs/N(tc); bear = bear_d/g**tc+pl
    out = {}
    for k, td, cash in (('eye', te, Ce), ('sec', ts, Cs)):
        d = drug(i, k, td, w); r1 = max(0, d['s1']+i['minc']-cash); r2 = d['s2']; m = i['fee']/(1-i['fee']); fee = m*(r1+i['p3_'+k]*r2/g**(abst(i[k]['p3end'])-td))
        alone = (cash+d['E']-fee)*(1+i['staff'])**-(abst(i[k]['p3end'])-td); solo = max(alone, cash-m*r1, i.get('mk', 0)); part = max(cash+i['lic']/g**.5+d['roy'], i.get('mk', 0)); own = i['q_lic']*part+(1-i['q_lic'])*solo
        a, pp, sp = shares(i['to']*(i['to_sec'] if k == 'sec' else 1), N(td+G)), shares(part, N(td)), shares(solo, N(td)); b = i['q_lic']*pp+(1-i['q_lic'])*sp
        out[k] = dict(d=d, r1=r1, r2=r2, fee=fee, alone=alone, part=part, solo=solo, own=own, buy=a, partps=pp, solops=sp, ownps=b, day=i['q_to']*a/g**G+(1-i['q_to'])*b, cash=cash, td=td)
    B, S = (out[k]['day']/g**out[k]['td']+pl for k in ('eye', 'sec'))
    q = i['p_eye']; rest = q*B+(1-q)*(i['q_stop']*base+(1-i['q_stop'])*(i['p_sec']*S+(1-i['p_sec'])*bear))
    to_a = shares(i.get('to_art', i['to']), N(ta+G))/g**(ta+G)+pl; lic_a = i['lic']/N(1)/g; wA = i['q_to']+(1-i['q_to'])*i['q_part']; A = (i['q_to']*to_a+(1-i['q_to'])*i['q_part']*(rest+lic_a))/wA
    pb = o['A']+o['B']+o['C']; bull = (o['A']*A+o['B']*B+o['C']*S)/pb; P = [o['Bear'], o['Base'], pb]; v = [bear, base, bull]; tot = sum(a*b for a, b in zip(P, v))
    if not detail: return v, tot, P
    def later(y):
        t = yr((y, 12, 31)); z = 1+i['zr']; c = lambda ps, td: ps*z**(t-td); h = lambda k: i['q_to']*c(out[k]['buy'], out[k]['td']+G)+(1-i['q_to'])*out[k]['ownps']*g**(t-out[k]['td'])
        be, ba, eb, sb = c(bear_d, tc), c(base_d, tb), h('eye'), h('sec'); re = q*eb+(1-q)*(i['q_stop']*ba+(1-i['q_stop'])*(i['p_sec']*sb+(1-i['p_sec'])*be)); aa = (i['q_to']*c(shares(i.get('to_art', i['to']), N(ta+G)), ta+G)+(1-i['q_to'])*i['q_part']*(re+c(i['lic']/N(1), 1)))/wA
        pz = pl*g**t; return be+pz, ba+.5*pz, (o['A']*aa+o['B']*eb+o['C']*sb)/pb+pz
    return dict(v=v, tot=tot, P=P, A=A, B=B, S=S, rest=rest, to_a=to_a, base_d=base_d, bear_d=bear_d, out=out, C=C, Ce=Ce, Cs=Cs, p5=later(2031), p10=later(2036), odds=o)
def rng(i):
    """Start-buying range as BuyZone does it: values at rate +2 and -2 points; the top also must earn 7% a year to end 2031."""
    lo, hi = value(i, i['wacc']+.02)[1], value(i, i['wacc']-.02)[1]; d = value(i, detail=True); p5 = sum(a*b for a, b in zip(d['P'], d['p5'])); top = min(hi, p5/1.07**5.02); return min(lo, .75*top), top
def to_buyer(k, s=None, fix=.5, xus=.35, w=.09, second=True, p3=.512):
    """Worth to a large buyer on the day of the win, cash included (data/spot_check.md, After the review, 1). s: one launch size, or None for the average."""
    i = ch(core=0, xus=xus, p3_eye=p3, **({} if s is None else dict(size=[float(j == s) for j in range(3)])))
    for z in ('eye', 'sec'): i[z]['fix'] = [x*fix for x in i[z]['fix']]
    C = cash_path(X.I); cash = C[1]+31/366*(X.I['cashin'][2]-X.I['cost'][2]+C[1]*X.I['y_c']) if k == 'eye' else C[2]+.5*(X.I['cashin'][3]-X.I['cost'][3]+C[2]*X.I['y_c']); t = {z: yr(X.D[z]) for z in ('eye', 'sec')}; v = drug(i, k, t[k], w)['E']
    if k == 'eye' and second: v += X.I['p_sec']*drug(ch_sec(i), 'sec', t['sec'], w)['E']/(1+w)**(t['sec']-t['eye'])
    return v+cash
def ch_sec(i): j = copy.deepcopy(i); j['size'] = X.I['size']; return j
def ch(**k):
    i = copy.deepcopy(X.I)
    for a, b in k.items():
        if '__' in a: x, y = a.split('__'); i[x][y] = b
        else: i[a] = b
    return i
def after(i, k):
    """My value and start range on the day of a result: Ew/El eye trial wins or fails, Aw/Al the rival's heart trial wins or fails."""
    Q = i['p_eye']; r = {}
    for dw in (.02, 0, -.02):
        w = i['wacc']+dw; d = value(i, w, True); g = 1+w; t = yr(X.D['eye' if k[0] == 'E' else 'art']); fail = i['q_stop']*d['v'][1]+(1-i['q_stop'])*(i['p_sec']*d['S']+(1-i['p_sec'])*d['v'][0])
        v = {'Ew': d['B'], 'El': fail, 'Al': d['rest'], 'Aw': i['q_to']*d['to_a']+(1-i['q_to'])*(d['rest']+i['q_part']*i['lic']/(X.SHARES*(1+i['staff']))/g)}[k]; r[dw] = v*g**t
        if dw == 0:
            o = d['out']; z = 1+i['zr']; T5 = yr((2031, 12, 31)); pz = i['plat']/X.SHARES*g**T5; h = lambda kk: pz+i['q_to']*o[kk]['buy']*z**(T5-o[kk]['td']-i['gap'])+(1-i['q_to'])*o[kk]['ownps']*g**(T5-o[kk]['td'])
            f5 = i['q_stop']*d['p5'][1]+(1-i['q_stop'])*(i['p_sec']*h('sec')+(1-i['p_sec'])*d['p5'][0]); r5 = Q*h('eye')+(1-Q)*f5
            p5 = {'Ew': h('eye'), 'El': f5, 'Al': r5, 'Aw': i['q_to']*(pz+shares(i.get('to_art', i['to']), X.SHARES*(1+i['staff'])**(t+i['gap']))*z**(T5-t-i['gap']))+(1-i['q_to'])*(r5+i['q_part']*i['lic']/(X.SHARES*(1+i['staff']))*z**(T5-1))}[k]
    top = min(r[-.02], p5/1.07**(T5-t)); low = min(r[.02], .75*top); return dict(low=round(low, 3), mid=round(min(max(r[0], low), top), 3), top=round(top, 3), more=round(.75*r[.02], 3))
def solve(f, lo, hi):
    a = f(lo) > PRICE
    if (f(hi) > PRICE) == a: return None
    for _ in range(60):
        m = (lo+hi)/2
        if (f(m) > PRICE) == a: lo = m
        else: hi = m
    return m
if __name__ == '__main__':
    import sys
    I = X.I; d = value(I, detail=True)
    X_ = I; e = lambda **k: ch(**k); big = [0, 0, 1]; runs = [('base', 'As modelled', I)]; add = lambda k, lab, **a: runs.append((k, lab, ch(**a)))
    add('w9', 'Discount rate 9%', wacc=.09); add('w13', 'Discount rate 13%', wacc=.13)
    add('e0', 'Eye trial: no chance', p_eye=0); add('e13', 'Eye trial 13%: record without faricimab', p_eye=.13); add('e19', 'Eye trial 19%: the record alone', p_eye=.19); add('e24', 'Eye trial 24%: the trial sums alone', p_eye=.24); add('e355', 'Eye trial 35.5%: average of all eye drugs', p_eye=.355); add('e45', 'Eye trial 45%: the pill surely acts like an IL-6 injection', p_eye=.45); add('e100', 'Eye trial certain to win', p_eye=1.0)
    add('p51', 'Eye phase 3 at the published 51.2%', p3_eye=.512); add('ind', 'Eye trial 35.5% and phase 3 51.2%: published odds throughout', p_eye=.355, p3_eye=.512)
    add('s27', 'Board stops after an eye failure: 27% (my line)', q_stop=.27); add('s21', 'Board stops: 21% (wide line)', q_stop=.21); add('s0', 'Board never stops', q_stop=0); add('s100', 'Board surely stops after an eye failure', q_stop=1.0); add('pay51', 'If it stops, holders get 51% of the cash (Jounce)', pay=.51); add('pay87', 'If it stops, holders get 87% (Cyteir)', pay=.87)
    add('t10', 'Buyer after a win: 10%', q_to=.10); add('t30', 'Buyer after a win: 30%', q_to=.30); add('t40', 'Buyer after a win: 40%', q_to=.40); add('to375', 'Buyer pays $375m, the middle of the six eye deals', to=375, to_sec=1); add('own40', 'Buyer uses my own phase 3 odds, 40%, in its sum', to=to_buyer('eye', p3=.40)); add('to800', 'Buyer pays $800m', to=800, to_sec=1); add('to950', 'Buyer pays $950m, $900m after the second use: the old price', to=950, to_sec=900/950); add('old', 'The old price and the old 30% together: as before 26 December', to=950, to_sec=900/950, q_to=.30); add('art1200', 'After an ARTEMIS win the buyer pays $1,200m, as Lilly did for Ventyx', to_art=1200); add('to1800', 'Buyer pays $1,800m, the middle of the 19 deals', to=1800, to_sec=1); add('gap0', 'Buyer pays on the day of the result', gap=0); add('gap12', 'Buyer pays a year after the result', gap=1); add('roy15', 'Partner pays a 15% royalty', roy=.15); add('lic0', 'No partner ever', q_lic=0, q_part=0); add('mk600', 'After a win with no buyer the shares can be sold at a value of $600m (counts the hope of a buyer twice)', mk=600); add('mk454', 'The same at $450m: cash plus what Monte Rosa is worth above its cash today', mk=454); add('all417', 'Any win makes the company worth $417m that day, buyer or not: the middle of nine such days', to=417, to_sec=1, q_to=1, gap=0); add('all600', 'The same at $600m', to=600, to_sec=1, q_to=1, gap=0)
    add('sec0', 'Second use: no chance', p_sec=0); add('sec31', 'Second use 31.4%', p_sec=.314); add('art0', 'Rival heart trial: no chance', p_art=0); add('art30', 'Rival heart trial 30%', p_art=.30)
    add('px5', 'Eye price $5,000 a year', eye__px=5.0); add('px16', 'Eye price $16,000 a year', eye__px=16.0); add('big', 'Every approved drug sells like the largest (US peak 720 and 420)', size=big); add('p3c', 'Eye phase 3 costs a third less', eye__p3=[(a, b*.67) for a, b in I['eye']['p3']]); add('c80', 'Spending $80m a year after the eye trial fails', cost=I['cost'][:2]+[80, 80]+I['cost'][4:])
    add('c90', 'Running costs 10% lower from 2027', cost=[34]+[c*.9 for c in I['cost'][1:]]); add('c110', 'Running costs 10% higher from 2027', cost=[34]+[c*1.1 for c in I['cost'][1:]]); add('st0', 'No staff awards', staff=0); add('plat', 'Novartis later payments worth nothing', plat=0); add('apj', 'Obesity pill worth $30m today (I count nothing)', plat=41)
    add('art10', 'Rival heart trial 10%', p_art=.10); add('good', 'Four together: eye 35.5%, phase 3 51.2%, buyer 40% at $1,250m', p_eye=.355, p3_eye=.512, q_to=.40, to=1250); add('bad', 'Four together: eye 13%, second use 15%, buyer 10% at $375m', p_eye=.13, p_sec=.15, q_to=.10, to=375)
    out = []
    for k, lab, i in runs: v, tot, P = value(i); lo, top = rng(i); mid = min(max(tot, lo), top); out.append((k, lab, [round(x, 4) for x in (*v, tot, lo, mid, top)]+[round(x, 5) for x in P]))
    f = lambda **k: value(ch(**k))[1]; N0 = X.SHARES
    need = dict(p_eye=solve(lambda x: f(p_eye=x), .22, 1), p_eye0=solve(lambda x: f(p_eye=x, p_sec=0, p_art=0), .22, 1), to=solve(lambda x: f(to=x), 300, 20000), q_to=solve(lambda x: f(q_to=x), .05, 1), mk=solve(lambda x: f(mk=x), 10, 20000), p_sec=solve(lambda x: f(p_sec=x), .1, 1), q_stop=solve(lambda x: f(q_stop=x), .1, 1), top_pe=None)
    lo, hi = .02, 1
    for _ in range(50): m = (lo+hi)/2; lo, hi = (m, hi) if rng(ch(p_eye=m))[1] < PRICE else (lo, m)
    need['top_pe'] = lo
    lo, hi = .02, 1
    for _ in range(50): m = (lo+hi)/2; lo, hi = (m, hi) if 1.25*rng(ch(p_eye=m))[1] < PRICE else (lo, m)
    need['watch_pe'] = lo
    for nm, key, lo, hi, f_ in (('watch_to', 'to', 100, 5000, 1.25), ('watch_q', 'q_to', .01, 1, 1.25), ('top_to', 'to', 300, 9000, 1), ('top_art', 'p_art', .02, 1, 1)):
        if f_*rng(ch(**{key: hi}))[1] < PRICE: need[nm] = None; continue
        for _ in range(50): m = (lo+hi)/2; lo, hi = (m, hi) if f_*rng(ch(**{key: m}))[1] < PRICE else (lo, m)
        need[nm] = lo
    now = I['pay']*I['cash0']/(N0*(1+I['staff'])**(8/12)); stopnow = dict(paid=now, pv=now/(1+I['wacc'])**(8/12), full=(I['cash0']-21.2)/N0)
    # what the price holds once the cash that comes back is taken off: payout after an eye failure if the board surely stops, in today's money, times the chance of failure is not used; this is the certain-failure value
    fl = dict(stop=d['v'][1], go=I['p_sec']*d['S']+(1-I['p_sec'])*d['v'][0]); fl['mix'] = I['q_stop']*fl['stop']+(1-I['q_stop'])*fl['go']
    res = dict(runs=out, need={k: (None if v is None else round(v, 4)) for k, v in need.items()}, after={k: after(I, k) for k in ('Ew', 'El', 'Aw', 'Al')}, stopnow={k: round(v, 3) for k, v in stopnow.items()}, fail={k: round(v, 3) for k, v in fl.items()}, buyer={k: [round(to_buyer(k, j)) for j in (0, 1, 2, None)] for k in ('eye', 'sec')})
    (HERE/'data/processed/reruns.json').write_text(json.dumps(res, indent=1))
    for k, lab, v in out: print(f'{lab[:75]:76}', *[f'{x:7.2f}' for x in v[:7]], 'FLIP' if PRICE <= v[6] else 'watch' if PRICE <= 1.25*v[6] else '')
    print(res['need'], res['after'], res['stopnow'], res['fail'], res['buyer'], sep='\n')
    if '-v' in sys.argv:
        print({k: ([round(x, 3) for x in v] if isinstance(v, (list, tuple)) else round(v, 3)) for k, v in d.items() if k not in ('out', 'odds')})
        for k, o in d['out'].items(): print(k, {a: (round(b, 2) if not isinstance(b, dict) else {c: (round(e, 1) if isinstance(e, (int, float)) else [round(z, 0) for z in e]) for c, e in b.items() if c != 'path'}) for a, b in o.items()})
        print('range', rng(I))
