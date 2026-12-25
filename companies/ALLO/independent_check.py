"""Second calculation of the ALLO value in plain Python, separate from the workbook formulas. Also runs the what-if tests and writes data/processed/reruns.json.
model.py types those results into the WhatIf tab and checks that the unchanged run equals the workbook.
Five futures in each case: stopped at the early look; early win; no early win and then a win or a failure at the main result; and after any win a refusal by the FDA.
The small share sale of 2027 goes 25% under today's price. Later ones go at the case's own value that day, so they cost holders the discount and fees.
After "carry on" at the early look the board closes if that pays holders more."""
import copy, datetime as dt, itertools, json, math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import inputs as I
CASES, VAL, PRICE = I.CASES, I.VAL, I.PRICE
QE = [dt.date(2026, 12, 31)]+[dt.date(y, m, d) for y in range(2027, 2031) for m, d in ((3, 31), (6, 30), (9, 30), (12, 31))]
END = QE+[dt.date(y, 12, 31) for y in range(2031, 2037)]; P = range(len(END)); YR = [0]+[1+(i-1)//4 if i < 17 else i-12 for i in P if i]
LEN = [.25]*17+[1]*6; FR = [1]+[.25]*16+[1]*6         # share of the yearly column (the first column is one quarter already)
def T(d): return (d-VAL).days/365
BEG = [dt.date(2026, 9, 30)]+END[:-1]; MID = [T(END[0])/2]+[(T(END[i])+T(END[i-1]))/2 for i in P if i]; M30 = T(dt.date(2030, 6, 30))
def later(d, q):
    k = d.year*12+d.month-1+3*q; y, m = divmod(k, 12); return dt.date(y+(m == 11), (m+1) % 12+1, 1)-dt.timedelta(1)
def fade(np_, w, g, ro, d, n=10):
    s = 0
    for k in range(1, n+1): s += np_*math.exp(k*math.log(1+g)+d*(k-k*(k+1)/(2*(n+1))))*(1-(math.exp(math.log(1+g)+d*(1-k/(n+1)))-1)/ro)/(1+w)**(k-.5)
    return s+np_*math.exp(n*math.log(1+g)+d*n/2)*(1+g)*(1-g/ro)/(w-g)/(1+w)**(n-.5)
def opt(v, N): return v*N/(N+sum(a*(1-c/v) for a, c in I.OPTS if v > c)) if v > 0 else 0
def funnel(s): return s['inc']*s['fin']*s['tst']*s['pos']*(1-s['cut'])*s['fit']*s['trt']*s['shr']
def block(s, S, t, win, ok, c0, free=False):
    """One future: result at the end of period t; win or not; approved or refused. Returns rows and the first-sale date."""
    LD = later(END[t], s['lag']); C, nol, W, R = c0, s['nol0'], 0, []; PK = funnel(s); shut = False
    for i in P:
        y, L = YR[i], LEN[i]; a = i <= t; on = max(0, min(1, (END[i]-LD).days/(END[i]-BEG[i]).days)) if win and not a else 0; b = (1-on) if win and not a else 0; c = on if ok else 0
        x = ((END[i]-LD).days+max(0, (BEG[i]-LD).days))/730 if on else 0; pf = (1+s['pg'])**(MID[i]-M30); f = (1+s['inf'])**max(0, MID[i]-M30)
        us, bus = (PK*min(1, x/s[z])*c*L for z in ('rya', 'ry')); eu, beu = (PK*s['eur']*max(0, min(1, (x-s['eul'])/s[z]))*c*L for z in ('rya', 'ry')); su, se, bsu, bse = us*s['px']*pf, eu*s['pxe']*pf, bus*s['px']*pf, beu*s['pxe']*pf; inc = su+se*s['eun']
        cg = us*s['vc']+s['fixc']*c*L*f+s['roy']*su; m = (s['m1']*(BEG[i] <= LD < END[i])+s['m2']*(BEG[i] <= later(LD, 4) < END[i]))*(ok and win)
        rd = a*S['rd0'][y]*FR[i]+b*s['rd_p']*L+c*s['rd_c']*L*f; ga = a*S['ga0'][y]*FR[i]+b*s['ga_p']*L+c*s['ga_c']*L*f; sl = b*s['sl_p']*L+c*s['sl_c']*L*f
        live = a+b+c; ii = C*s['yc']*L*live; cx = (a*1+(b+c)*s['cx'])*L; WC = s['wc']*inc/L; r1 = s['r1']*(i == s['t1'] and i <= t)+(s['r2'] if t == s['tf'] else 0)*(i == s['t2'] and i <= t)
        end = (i == t and not win) or (win and not ok and BEG[i] <= LD < END[i]); lump = s['wu_s']+s['wu_l']*S['lease'][y] if end else 0
        pre = inc-cg-rd-ga-sl-m
        if end: lump = max(0, min(lump, C+pre+ii-cx+r1))
        eb = pre-lump; sb = S['sbc'][y]*FR[i]*live; pbt = eb-sb-S['dep'][y]*FR[i]+ii; use = min(nol, s['nol_l']*max(0, pbt)); nol += max(0, -pbt)-use; tax = s['tax']*(max(0, pbt)-use)
        op = eb-tax-(WC-W)-cx; W = WC; r = r1+(max(0, s['minc']-(C+op+ii)) if i > t and win and live and not end else 0); C += op+ii+r
        R.append(dict(bn=bus+beu, bsu=bsu, bse=bse, us=us, eu=eu, su=su, se=se, inc=inc, cg=cg, m=m, rd=rd, ga=ga, sl=sl, lump=lump, eb=eb, sb=sb, ii=ii, pbt=pbt, tax=tax, use=use, nol=nol, W=W, cx=cx, op=op, r=r, C=C, b=b, c=c, f=f, pre=pre, L=L))
    return R, LD
def closing(s, S, C, y, mult, w):
    k = s['wu_s']+s['wu_l']*S['lease'][y]+s['bills']; now, lat = (max(0, x-k+s['wu_a']*mult) for x in (C, C-s['drift'])); return s['qnow']*now/(1+w)**.5+(1-s['qnow'])*lat/(1+w)**1.25, now, lat
def case(n, ser=I.SERIES, sca=I.SCAL, P1=None, mult=1, free=False, mix=None, c0=None, stop=None, dw=0, P2=None, delay=0, close=True):
    i = CASES.index(n); mix = mix or {}; s = {k: v[mix.get(k, i)] for k, v in sca.items()}; S = {k: (v[CASES[mix.get(k, i)]] if isinstance(v, dict) else v) for k, v in ser.items()}; w = s['wacc'] = s['wacc']+dw; c0 = I.C0 if c0 is None else c0
    if P1 is not None: s['p1'] = P1
    if P2 is not None: s['p2'] = P2
    if stop is not None: s['qs'] = stop
    for k_ in ('ti', 'tf', 't2'): s[k_] += delay
    ti, tf = s['ti'], s['tf']; path = c0                      # cash before the result with no second share sale
    for k_ in range(tf+1): y = YR[k_]; path += path*s['yc']*LEN[k_]-(S['rd0'][y]+S['ga0'][y])*FR[k_]-LEN[k_]+s['r1']*(k_ == s['t1'])
    s['r2'] = max(0, s['minc']-path); sf = lambda t: 1+s['staff']*max(0, T(END[t])-T(dt.date(2027, 6, 30)))
    d = 0 if free else s['disc']; n1 = s['r1']/(PRICE*(1-(0 if free else s['r1d']))) if s['t1'] <= ti else 0; Nb = I.N0+n1; Ne = Nb*sf(ti); G36 = math.log(1+s['g36'])-math.log(1+s['tg']); pv = lambda i, t: (1+w)**(MID[i]-T(END[t]))
    def afterwin(t):
        A, LD = block(s, S, t, True, True, c0); D, _ = block(s, S, t, True, False, c0); Te, Tl = T(END[t]), T(LD); C = A[t]['C']; z = A[-1]
        tv = .5*(fade(z['inc']*s['tm']*(1-s['tax']), w, s['tg'], s['ronic'], G36)+s['ms']*mult*z['inc'])/(1+w)**(T(END[-1])-Te)
        rs = lambda R: sum(R[k]['r']/(1+w)**(T(END[k])-Te) for k in P if k > t)
        yes = C+s['a329']+sum((A[k]['op']-A[k]['sb'])/pv(k, t) for k in P if k > t)+tv-d/(1-d)*rs(A)
        kl = next(k for k in P if BEG[k] <= LD < END[k]); no = max(0, D[kl-1]['C']-s['wu_s']-s['wu_l']*S['lease'][YR[kl]]-s['bills'])/(1+w)**(Tl-Te)-rs(D)/(1-d)
        al = s['p2']*yes+(1-s['p2'])*no
        dv = 0; WB = 0
        for k in P:
            if k <= t: continue
            q = A[k]; L, f = q['L'], q['f']; pre = -q['b']*L*(s['brd']+s['bsl']*s['sl_p']+s['bga']*s['ga_p']); post = q['bsu']*(1-s['roy'])+q['bse']*(1-s['roye'])-q['bn']*s['vc']-s['fixc']*q['c']*L*f-q['m']-q['c']*L*f*(s['brc']+s['bsl']*s['sl_c']+s['bga']*s['ga_c'])
            wb = s['wc']*(q['bsu']+q['bse'])/L; dv += ((pre-q['b']*s['cx']*L)*1+pre*-s['tax']+s['p2']*(post*(1-s['tax'])-(wb-WB)-q['c']*s['cx']*L))/pv(k, t); WB = wb
        sb = z['bsu']+z['bse']; tvb = .5*(fade(sb*s['tmb']*(1-s['tax']), w, s['tg'], s['ronic'], G36)+s['ms']*sb)/(1+w)**(T(END[-1])-Te); dv += s['p2']*tvb+s['a329']
        bid = lambda k, fix: (s.get(fix) or min(s['bhi'], max(s['blo'], s[k]*dv)))*mult; bp, wk = bid('be', 'bp_fix'), bid('bw', 'wk_fix'); cl, now, lat = closing(s, S, C, YR[t], mult, w)
        poor = max(cl, s['qwk']*(wk+C)+(1-s['qwk'])*cl); buy = max(bp+C, al); go = max(al, poor); tot = s['qto']*buy+(1-s['qto'])*go
        return dict(tot=tot, buy=buy, al=al, poor=poor, go=go, dv=dv, bp=bp, wk=wk, cl=cl, C=C, tv=tv, yes=yes, no=no, A=A, D=D, LD=LD, rw=sum(A[k]['r'] for k in P if k > t))
    E, W = afterwin(ti), afterwin(tf); F, _ = block(s, S, tf, False, False, c0); X, _ = block(s, S, ti, False, False, c0)
    Cf, Cs = W['C'], E['C']; lf, l1, l2 = closing(s, S, Cf, YR[tf], mult, w); ls, s1, s2 = closing(s, S, Cs, YR[ti], mult, w); g = 1+w
    pc = s['p1']*(1-s['e1'])/(1-s['p1']*s['e1']); tot = pc*W['tot']+(1-pc)*lf; r2 = s['r2'] if s['t2'] > ti else 0; t2 = s['t2']; gr = g**(T(END[tf])-T(END[t2])); dead = r2 > 0 and tot*(1-d) <= 1.02*r2*gr
    if dead: Ct = W['A'][t2]['C']-s['r2']; lt, d1, d2 = closing(s, S, Ct, YR[t2], mult, w); N1 = Nb*sf(t2); carry = lt/N1/g**(T(END[t2])-T(END[ti])); wf = lossf = lt/N1/g**(T(END[t2]))
    else:
        N1 = Nb*sf(tf)/(1-r2*gr/(tot*(1-d))) if r2 else Nb*sf(tf); o = lambda v: opt(v/N1, N1); win = s['qto']*o(W['buy'])+(1-s['qto'])*o(W['go']); carry = (pc*win+(1-pc)*lf/N1)/g**(T(END[tf])-T(END[ti])); wf, lossf = win/g**T(END[tf]), lf/N1/g**T(END[tf])
    oe = lambda v: opt(v/Ne, Ne); we = s['qto']*oe(E['buy'])+(1-s['qto'])*oe(E['go']); go_on, sh = carry, ls/Ne; shut = close == 'all' or (close and sh > carry); carry = sh if shut else carry; cont = s['p1']*s['e1']*we+(1-s['p1']*s['e1'])*carry; Vi = s['qs']*ls/Ne+(1-s['qs'])*cont; di = g**T(END[ti]); val = Vi/di
    Pe, Pw, Pf = (1-s['qs'])*s['p1']*s['e1'], (0 if dead else (1-s['qs'])*s['p1']*(1-s['e1'])), (1-s['qs'])*(1-s['p1']); Pd = (1-s['qs'])*(1-s['p1']*s['e1']) if dead else 0; Pf = 0 if dead else Pf; Pc = 0; pwin = Pe+Pw
    if shut: Pc, Pw, Pf, Pd = Pw+Pf+Pd, 0, 0, 0          # the board closes after "carry on": no main result. pwin stays the odds if the trial is run to its end
    def later_px(yy):          # money paid out is carried at 7% a year
        Y = T(dt.date(yy, 12, 31)); h = lambda o_, N, t, op_: s['qto']*op_(o_['buy'])*1.07**(Y-T(END[t]))+(1-s['qto'])*(op_(o_['al'])*g**(Y-T(END[t])) if o_['al'] >= o_['poor'] else op_(o_['poor'])*1.07**(Y-T(END[t])))
        cl = lambda a_, b_, t, N: (s['qnow']*a_*1.07**(Y-T(END[t])-.5)+(1-s['qnow'])*b_*1.07**(Y-T(END[t])-1.25))/N
        k = dict(stop=cl(s1, s2, ti, Ne), early=h(E, Ne, ti, oe), late=0 if dead else h(W, N1, tf, o), fail=cl(d1, d2, t2, N1) if dead else cl(l1, l2, tf, N1)); k['carry'] = k['stop'] if shut else k['fail'] if dead else pc*k['late']+(1-pc)*k['fail']
        k['all'] = (s['qs']+Pc)*k['stop']+Pe*k['early']+Pw*k['late']+(Pf+Pd)*k['fail']; return k
    p31, p36 = later_px(2031), later_px(2036)
    return dict(val=val, stop=ls/Ne/di, early=we/di, late=wf, fail=lossf, carry=carry/di, Vi=Vi, cont=cont, Pe=Pe, Pw=Pw, Pf=Pf, Ps=s['qs']+Pc, Pc=Pc, qs=s['qs'], shut=shut, go_on=go_on, sh=sh, Pd=Pd, dead=dead, N1=N1, Nb=Nb, n1=n1, n2=N1-Nb, E=E, W=W, F=F, X=X, Cf=Cf, Cs=Cs, s1=s1/Ne, s2=s2/Ne, l1=(d1 if dead else l1)/N1, l2=(d2 if dead else l2)/N1, r2=r2, Ne=Ne, path=path, pc=pc, tot=tot, p5=p31['all'], p10=p36['all'], px31=p31, s=s, w=w, peak=funnel(s), pwin=pwin)

# ------------------------------------------------------------------ weighted value, ranges, events, what-ifs
F_ = I.FRONT; FP = F_['rev']*F_['margin']*F_['mult']/F_['shares']; T31, T36 = T(dt.date(2031, 12, 31)), T(dt.date(2036, 12, 31)); T38 = F_['years']; FPV = FP/1.11**T38
def allc(change=None, **a):
    S, C = copy.deepcopy(I.SERIES), copy.deepcopy(I.SCAL)
    if change: change(S, C)
    o = [case(n, S, C, **a) for n in CASES]; return o, C['prob'], C
W_ = lambda r, k='val': sum(p*x[k] for p, x in zip(r[1], r[0]))
def outcomes(o):
    """(name, chance, value today, date in years) for each way a case can go"""
    return dict(stop=(o['Ps'], o['stop']), early=(o['Pe'], o['early']), late=(o['Pw'], o['late']), fail=(o['Pf']+o['Pd'], o['fail']))
def pwin(r): return sum(p*x['pwin'] for p, x in zip(r[1], r[0]))
def papp(r): return sum(p*x['pwin']*q for p, x, q in zip(r[1], r[0], r[2]['p2']))
def rule(lo, mid, hi, p5, yrs):
    top = min(hi, p5/1.07**yrs); st = [min(lo, .75*top), min(mid, top), top]; return dict(start=st, more=[lo*.75 if lo*.75 < st[0] else st[0]*.75, min(mid*.75, st[0]), st[0]])
def ranges(change=None, me=None, dw=0, **a):
    me = F_['odds'] if me is None else me; r = {d: allc(change, dw=d+dw, **a) for d in (I.DW, 0, -I.DW)}; v = {d: me*FPV+(1-me)*W_(x) for d, x in r.items()}
    return dict(rule(v[I.DW], v[0], v[-I.DW], me*FPV*1.11**T31+(1-me)*W_(r[0], 'p5'), T31), fair=v[0], w=W_(r[0]))
def split(o):      # chance, value per share on the day, average price in 2031 and the day itself, for each event
    s = o['s']; g = 1+o['w']; Te, Tf = T(END[s['ti']]), T(END[s['t2'] if o['dead'] else s['tf']]); q = o['px31']
    d = dict(early=(o['Pe'], o['early']*g**Te, q['early'], Te), stop=(o['qs'], o['stop']*g**Te, q['stop'], Te), carry=((1-o['qs'])*(1-s['p1']*s['e1']), o['carry']*g**Te, q['carry'], Te), late=(o['Pw'], o['late']*g**Tf, q['late'], Tf), fail=(o['Pf']+o['Pd'], o['fail']*g**Tf, q['fail'], Tf))
    d['win'] = d['late'] if not o['Pe'] else (o['Pe']+o['Pw'], (o['Pe']*d['early'][1]+o['Pw']*d['late'][1])/(o['Pe']+o['Pw']), (o['Pe']*q['early']+o['Pw']*q['late'])/(o['Pe']+o['Pw']), (o['Pe']*Te+o['Pw']*Tf)/(o['Pe']+o['Pw'])); return d
def after(ev, change=None, idea=True, **a):
    """My buying range on the day after an event. A result at the main look, or "any win", supposes that the trial was run to its end.
     Each case is weighted by its own chance of that event; the big idea's odds move with the chance of approval."""
    a.setdefault('close', ev in ('early', 'carry', 'stop')); r = {d: allc(change, dw=d, **a) for d in (I.DW, 0, -I.DW)}; pr, C = r[0][1], r[0][2]; sp = {d: [split(o) for o in x[0]] for d, x in r.items()}; q = [p*s[ev][0] for p, s in zip(pr, sp[0])]; tot = sum(q); mean = lambda d, j: sum(x*s[ev][j] for x, s in zip(q, sp[d]))/tot
    t = mean(0, 3); k = F_['odds']/papp(r[0]); pc = lambda o, p2: o['pc']*p2*(not o['dead'])
    ap = {'early': lambda i: C['p2'][i], 'late': lambda i: C['p2'][i], 'win': lambda i: C['p2'][i], 'carry': lambda i: pc(r[0][0][i], C['p2'][i])*(not r[0][0][i]['shut'])}.get(ev, lambda i: 0); me = k*sum(x*ap(i) for i, x in enumerate(q))/tot if idea else 0; big = FP/1.11**(T38-t)
    v = {d: (1-me)*mean(d, 1)+me*big for d in r}; p5 = (1-me)*sum(x*s[ev][2]/1.07**(T31-s[ev][3]) for x, s in zip(q, sp[0]))/tot+me*big*1.11**(T31-t)/1.07**(T31-t); z = rule(v[I.DW], v[0], v[-I.DW], p5, 0)
    return dict(z, chance=tot, mid=v[0], day=str(VAL+dt.timedelta(days=round(t*365))), post=[x/tot for x in q], odds=me, today=sum(x*{'early': o['early'], 'stop': o['stop'], 'carry': o['carry'], 'late': o['late'], 'fail': o['fail'], 'win': (o['Pe']*o['early']+o['Pw']*o['late'])/max(1e-9, o['pwin'])}[ev] for x, o in zip(q, r[0][0]))/tot)
def sset(k, v):
    def f(S, C): C[k] = v if isinstance(v, list) else [v]*3
    return f
def mul(ks, x, top=9e9):
    def f(S, C):
        for k in ks:
            if k in C: C[k] = [min(top, y*x) for y in C[k]]
            else: S[k] = {n: [y*x for y in v] for n, v in S[k].items()}
    return f
def add(k, x, lo=0, hi=1):
    def f(S, C): C[k] = [min(hi, max(lo, y+x)) for y in C[k]]
    return f
def both(*fs): return lambda S, C: [f(S, C) for f in fs] and None
def logodds(x):
    def f(S, C): C['p1'] = [1/(1+math.exp(-(math.log(p/(1-p))+x))) for p in C['p1']]
    return f
def ontime(S, C): C['ti'], C['tf'], C['t2'], C['lag'] = [2]*3, [6]*3, [5]*3, [5]*3
def stopnow(i_=None):      # the board stops today (None) or at the end of period i_ and hands back what is left, half a year later
    out = []; now = i_ is None
    for n in CASES:
        i = CASES.index(n); s = {k: v[i] for k, v in I.SCAL.items()}; o = case(n); C = I.C0 if now else o['W']['A'][i_]['C']; L = 76.936 if now else I.SERIES['lease'][YR[i_]]; N = I.N0 if now or i_ < s['t1'] else o['Nb']; t = 0 if now else T(END[i_])
        out.append(max(0, C-s['wu_s']-s['wu_l']*L-s['bills']+s['wu_a'])/N/1.11**(.5+t))
    return out+[sum(p*x for p, x in zip(I.SCAL['prob'], out))]
def solve(f, target, lo, hi):
    a, b = f(lo), f(hi)
    if (a-target)*(b-target) > 0: return None
    for _ in range(50):
        m = (lo+hi)/2
        if (f(m)-target)*(a-target) > 0: lo = m
        else: hi = m
    return (lo+hi)/2
def saving(x):             # x = share of the saving given back: 1 = the plan with no saving
    PLAN = {'rd0': dict(Bear=[121]+[107]*8, Base=[126]*9), 'ga0': dict(Bear=[34]+[33]*8, Base=[36]*9)}
    def f(S, C):
        for k, d in PLAN.items(): S[k] = {n: (v[:2]+[a+x*(b-a) for a, b in zip(v[2:], d[n])] if n in d else v) for n, v in S[k].items()}
    return f
def late_bull(S, C): C['ti'], C['tf'], C['t2'] = ([*C[k][:2], C[k][2]+1] for k in ('ti', 'tf', 't2'))
COST0, COSTL = ('rd0', 'ga0'), ('rd_p', 'ga_p', 'sl_p', 'rd_c', 'ga_c', 'sl_c')
RUNS = [('today', 'As modelled', None, {}),
 ('p1u', 'Trial odds 10 points higher in every case', add('p1', .1), {}), ('p1d', 'Trial odds 10 points lower in every case', add('p1', -.1), {}), ('pall', 'Trial odds 47% in every case', sset('p1', .47), {}), ('p2d', 'Chance of approval after a win 60% in every case', sset('p2', .6), {}),
 ('ptsu', 'A quarter more patients', mul(('trt',), 1.25), {}), ('ptsd', 'A quarter fewer patients', mul(('trt',), .75), {}), ('shrd', 'Breyanzi and the antibodies take half of my cema-cel share', mul(('shr',), .5), {}), ('cut0', 'Better first treatments cut nothing from the group', sset('cut', 0), {}), ('cut5', 'Better first treatments halve the group', sset('cut', .5), {}),
 ('pxu', 'Net price 20% higher', mul(('px', 'pxe'), 1.2), {}), ('pxd', 'Net price 20% lower', mul(('px', 'pxe'), .8), {}), ('vc', 'Cost to make a dose twice as high', mul(('vc',), 2), {}), ('eu0', 'No sales in Europe', sset('eur', 0), {}),
 ('d1', 'Every date one quarter later', None, dict(delay=1)), ('d2', 'Every date two quarters later', None, dict(delay=2)), ('d4', 'Every date one year later', None, dict(delay=4)), ('ont', 'The company\'s own dates in every case', ontime, {}),
 ('c0u', 'Spending before the result 15% higher', mul(COST0, 1.15), {}), ('c0d', 'Spending before the result 15% lower', mul(COST0, .85), {}), ('clu', 'Spending after a win 20% higher', mul(COSTL, 1.2), {}), ('cld', 'Spending after a win 20% lower', mul(COSTL, .8), {}),
 ('nob', 'No good buyer after a win, ever', sset('qto', 0), {}), ('buy', 'A good buyer always comes after a win', sset('qto', 1), {}), ('bpd', 'Buyers pay a quarter less', mul(('be', 'bw'), .75), {}), ('fst', 'The board always closes at the early look unless it is a win', None, dict(close='all')), ('ncl', 'The board never closes by choice', None, dict(close=False)), ('qn', 'After a failure the board closes at once, always', sset('qnow', 1), {}),
 ('cla', 'Closing costs a third higher', mul(('wu_s', 'wu_l'), 4/3), {}), ('a0', 'The autoimmune drug is worth nothing', both(sset('a329', 0), sset('wu_a', 0)), {}), ('a2', 'The autoimmune drug is worth twice as much', mul(('a329', 'wu_a'), 2), {}), ('free', 'Selling new shares costs no discount or fee', None, dict(free=True)), ('st0', 'No new shares to staff before the result', sset('staff', 0), {}),
 ('r9', 'Discount rate 9%', None, dict(dw=-.02)), ('r13', 'Discount rate 13%', None, dict(dw=.02)), ('ml', 'Buyers and the market pay 25% less', None, dict(mult=I.ZL)), ('mh', 'Buyers and the market pay 50% more', None, dict(mult=I.ZH)), ('msb', 'Market multiple of the bull case 3.4 times sales, not 5', sset('ms', [1.7, 3.4, 3.4]), {}),
 ('la1', 'Bull alone reaches full use one year after a large buyer, not two', sset('rya', [6, 5, 5]), {}), ('la0', 'Bull alone as fast as a large buyer', sset('rya', [6, 5, 4]), {}), ('ldr', 'Launch speed as in the first draft, for everyone', both(sset('ry', [6, 6, 5]), sset('rya', [6, 6, 5])), {}),
 ('svh', 'Half the saving during a delay', saving(.5), {}), ('sv0', 'No saving during a delay', saving(1), {}),
 ('r15', 'Share sale of $15M in 2027, not 30', sset('r1', 15), {}), ('r50', 'Share sale of $50M in 2027', sset('r1', 50), {}), ('r100', 'Share sale of $100M in 2027', sset('r1', 100), {}), ('rp0', 'The 2027 sale at today\'s price, not 25% under', sset('r1d', 0), {}), ('w75', 'Every later share sale 25% under value', sset('disc', .25), {}),
 ('bq', 'Bull one quarter late', late_bull, {})]
GROUPS = {'evidence': (['p1', 'e1', 'qs', 'p2'], []), 'dates and spending before the result': (['ti', 'tf', 't2', 'lag'], ['rd0', 'ga0', 'sbc']),
 'sales: patients, launch, price and the buyers they bring': (['px', 'pg', 'pxe', 'eun', 'qto', 'inc', 'fin', 'tst', 'cut', 'fit', 'trt', 'shr', 'ry', 'rya', 'eur', 'eul', 'fixc', 'rd_p', 'ga_p', 'sl_p', 'rd_c', 'ga_c', 'sl_c', 'cx', 'brd', 'brc', 'g36', 'tm', 'tmb', 'ms', 'tg', 'ronic'], []),
 'royalties and cost of a dose': (['roy', 'vc', 'm1'], []), 'the autoimmune drug': (['a329', 'wu_a'], []), 'closing and share sales': (['wu_s', 'wu_l', 'disc'], [])}
_MIX = {}
def mixes(groups=GROUPS):      # every mix of case levels for the groups: value, value at the two discount rates, 2031 price, approval
    used = {k for g in groups.values() for k in g[0]+g[1]}; miss = [k for k, v in I.SCAL.items() if len(set(v)) > 1 and k not in used and k != 'prob']+[k for k, v in I.SERIES.items() if isinstance(v, dict) and k not in used]; assert not miss, miss
    if not _MIX:
        for ix in itertools.product(range(3), repeat=len(groups)):
            mix = {k: j for j, g in zip(ix, groups.values()) for k in g[0]+g[1]}; o = case('Base', mix=mix); _MIX[ix] = dict(val=o['val'], p5=o['p5'], app=o['pwin']*I.SCAL['p2'][ix[0]], shut=o['shut'], lo=case('Base', mix=mix, dw=I.DW)['val'], hi=case('Base', mix=mix, dw=-I.DW)['val'])
    return _MIX
SG = [k[:5] for k in GROUPS].index('sales')
def strict(L=0, me=0, pr=None, so=None):
    """L is the link: each group follows one common case with chance L and is drawn alone otherwise. 0 = all apart, 1 = the headline.
    Drawn alone, the sales group uses the odds of the list of approved drugs (it only matters after an approval). The others use the case odds."""
    pr = pr or I.SCAL['prob']; so = so or I.SALES_ODDS; q = [so if g == SG else pr for g in range(len(GROUPS))]; out = dict(val=0, lo=0, hi=0, p5=0, app=0)
    for ix, v in mixes().items():
        w = sum(pr[c]*math.prod(L*(j == c)+(1-L)*q[g][j] for g, j in enumerate(ix)) for c in range(3))
        for k in out: out[k] += w*v[k]
    f = lambda v: me*FPV+(1-me)*v; return dict(rule(f(out['lo']), f(out['val']), f(out['hi']), me*FPV*1.11**T31+(1-me)*out['p5'], T31), w=f(out['val']), app=out['app'])
def grid():
    """Every mix of the open choices: bull weight, speed of a lone launch in the bull, saving in a delay, size of the 2027 share sale, and whether the board may close. How many say Start buying?"""
    WT = (I.weight(3/11)[2], I.weight(3/9)[2], .173, I.weight(3/7)[2]); rows = {w: [] for w in WT}
    for la, sv, r1, cl in itertools.product((4, 5, 6), (0, .5, 1), (15, 30, 50), (True, False)):
        ch = both(sset('rya', [6, 5, la]), saving(sv), sset('r1', r1)); v = {d: allc(ch, dw=d, close=cl)[0] for d in (0, -I.DW)}
        for w in WT: p = [.38, .62-w, w]; m = lambda d, k: sum(a*o[k] for a, o in zip(p, v[d])); rows[w].append(min(m(-I.DW, 'val'), m(0, 'p5')/1.07**T31))
    return [dict(w=w, n=len(t), start=sum(x >= PRICE for x in t), lo=min(t), hi=max(t), mid=sorted(t)[len(t)//2]) for w, t in rows.items()]
def main():
    b = allc(); out = {}; pr = b[1]; app = papp(b); out['base'] = dict(val=[o['val'] for o in b[0]], w=W_(b), p5=[o['p5'] for o in b[0]], app=app, win=pwin(b), h=ranges())
    out['runs'] = []
    for k, lab, c, a in RUNS: r = allc(c, **a); z = ranges(c, **a); out['runs'].append([k, lab, [x['val'] for x in r[0]]+[W_(r), z['start'][2], z['start'][0]]])
    w20 = lambda x: (lambda S, C: C.__setitem__('prob', [pr[0], 1-pr[0]-x, x]))      # what the bull gains, the base loses
    for nm, lab, x in (('b7', 'Bull weight 20.3%: 3 of 7, CAR-T drugs only', I.weight(3/7)[2]), ('b9', 'Bull weight 15.1%: 3 of 9, the IMTX list', I.weight(3/9)[2]), ('b11', 'Bull weight 12.1%: 3 of 11, the first reviewer\'s list', I.weight(3/11)[2])): z = ranges(w20(x)); out['runs'].append([nm, lab, [o['val'] for o in b[0]]+[z['w'], z['start'][2], z['start'][0]]])
    ID = sset('prob', I.IDEA['prob']); z1 = ranges(ID, me=I.IDEA['odds']); out['runs'].append(['id1', 'With the big idea at 1.2% and the bull at 14.9%', [o['val'] for o in b[0]]+[z1['fair'], z1['start'][2], z1['start'][0]]]); take = I.IDEA['odds']/app; s1 = strict(0, I.IDEA['odds'], I.IDEA['prob'], [I.SALES_ODDS[0], I.SALES_ODDS[1]+take, I.SALES_ODDS[2]-take])
    out['four'] = {k: dict(w=x, start=z['start'], more=z['more']) for k, x, z in (('p0', out['base']['w'], out['base']['h']), ('p1', z1['fair'], z1), ('s0', strict()['w'], strict()), ('s1', s1['w'], s1))}; out['links'] = [dict(L=L, w=strict(L)['w'], start=strict(L)['start'], more=strict(L)['more'], app=strict(L)['app']) for L in (0, .25, .5, .75, 1)]
    out['after'] = {e: after(e) for e in ('early', 'carry', 'stop', 'late', 'fail', 'win')}; out['stopnow'] = [stopnow(), stopnow(0), stopnow(2)]; out['look'] = [dict(shut=o['shut'], close=o['sh'], go=o['go_on'], pc=o['Pc'], qs=o['qs'], Pw=case(n, close=False)['Pw'], Pf=case(n, close=False)['Pf']+case(n, close=False)['Pd']) for n, o in zip(CASES, b[0])]; out['mix'] = grid(); assert b[0][0]['dead'], 'the bull weight supposes that bear cannot pay for the main result'
    m_ = [['start', 'top of the range at the price: above this it is no longer Start buying', 2], ['more', 'bottom of the range at the price: Buy more', 0]]; fl = {}
    KN = [('bull', 'Weight of the bull case', w20, 0, .6), ('p1', 'Trial odds, points added in every case', lambda x: add('p1', x), -.3, .3), ('pt', 'Patients, times mine', lambda x: mul(('inc',), x), .3, 2.2), ('px', 'Net price, times mine', lambda x: mul(('px', 'pxe'), x), .3, 2.2), ('c0', 'Spending before the result, times mine', lambda x: mul(COST0, x), .4, 1.9), ('r1', 'Share sale in 2027, US$ m', lambda x: sset('r1', x), 0, 134)]
    for k, lab, f, lo, hi in KN: fl[k] = dict(label=lab, top=solve(lambda x: ranges(f(x))['start'][2], PRICE, lo, hi), low=solve(lambda x: ranges(f(x))['start'][0], PRICE, lo, hi), fair=solve(lambda x: ranges(f(x))['fair'], PRICE, lo, hi), watch=solve(lambda x: ranges(f(x))['start'][2], PRICE/1.25, lo, hi))
    out['flips'] = fl; fd = fl['p1']['fair']
    def odds(x): r = allc(add('p1', x)); return pwin(r), papp(r)
    out['need'] = dict(points=fd, win=odds(fd)[0], app=odds(fd)[1], bull=fl['bull']['fair']); nw = solve(lambda x: W_(allc(add('p1', x))), PRICE, -.3, .3); out['need'].update(points0=nw, win0=odds(nw)[0], app0=odds(nw)[1])
    d = {q: ranges(delay=q) for q in range(0, 5)}; out['delay'] = {q: dict(w=x['w'], cases=[o['val'] for o in allc(delay=q)[0]]) for q, x in d.items()}; out['strict'] = strict(); chk = strict(1); assert abs(chk['w']-W_(b)) < 1e-9 and abs(chk['start'][2]-out['base']['h']['start'][2]) < 1e-9, (chk['w'], W_(b))
    s = out['base']; tie = sum(p*sum(a*c for a, c in outcomes(o).values()) for p, o in zip(pr, b[0])); assert abs(tie-s['w']) < 1e-9, ('outcomes do not add up', tie, s['w'])
    Path(__file__).parent.joinpath('data/processed/reruns.json').write_text(json.dumps(out, indent=1)); return out
if __name__ == '__main__':
    o = main(); f = lambda v: ' '.join(f'{x:7.3f}' for x in v); print('base', {k: v for k, v in o['base'].items()})
    for k, lab, v in o['runs']: print(f'{lab[:70]:72}', f(v))
    for k in ('after', 'stopnow', 'flips', 'need', 'delay', 'strict', 'four', 'links', 'look', 'mix'): print('\n', k); [print('  ', a, x) for a, x in (o[k].items() if isinstance(o[k], dict) else enumerate(o[k]))]
