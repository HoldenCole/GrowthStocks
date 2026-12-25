"""Second calculation of the KYTX value in plain Python, separate from the workbook formulas. Also runs the what-if tests and writes data/processed/reruns.json.
Nobody knows the case on the day of the FDA decision (day D) or on the day of the myasthenia result (day M). They know what the FDA said, what the trial showed and if a safety event happened.
So on each of those days there is one price for new shares, one bid and one board decision, averaged over all cases still open. A case shows itself after a year of sales (quarter K). From then on it goes its own way.
Paths: O yes on time; L refused, repaired later; F refused, the repair fails; N refused, the stiff person use is dropped and only the myasthenia trial goes on.
g: 1 myasthenia wins and is approved, 2 it wins and the FDA says no, 0 the trial fails. z: safety event."""
import copy, datetime as dt, functools, itertools, json, math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import inputs as I
CASES, VAL, PRICE = I.CASES, I.VAL, I.PRICE
QE = [dt.date(2026, 12, 31)]+[dt.date(y, m, d) for y in range(2027, 2031) for m, d in ((3, 31), (6, 30), (9, 30), (12, 31))]
END = QE+[dt.date(y, 12, 31) for y in range(2031, 2037)]; P = range(len(END)); YR = [0]+[1+(i-1)//4 if i < 17 else i-12 for i in P if i]
LEN = [.25]*17+[1]*6; FR = [1]+[.25]*16+[1]*6; KD = 2                          # KD: the quarter of the FDA decision
def T(d): return (d-VAL).days/365
BEG = [dt.date(2026, 9, 30)]+END[:-1]; TE = [T(e) for e in END]; TM = [TE[0]/2]+[(TE[i]+TE[i-1])/2 for i in P if i]; M28 = T(dt.date(2028, 6, 30)); T31, T36 = TE[17], TE[22]
def later(d, q):
    k = d.year*12+d.month-1+3*q; y, m = divmod(k, 12); return dt.date(y+(m == 11), (m+1) % 12+1, 1)-dt.timedelta(1)
def fade(np_, w, g, ro, d, n=10):
    s = 0
    for k in range(1, n+1): s += np_*math.exp(k*math.log(1+g)+d*(k-k*(k+1)/(2*(n+1))))*(1-(math.exp(math.log(1+g)+d*(1-k/(n+1)))-1)/ro)/(1+w)**(k-.5)
    return s+np_*math.exp(n*math.log(1+g)+d*n/2)*(1+g)*(1-g/ro)/(w-g)/(1+w)**(n-.5)
def opt(v, N): return v*N/(N+sum(a*(1-c/v) for a, c in I.OPTS if v > c)) if v > 0 else 0      # v = value per share before options
def loan(i): return I.LN0+15-(I.LN0+15)/I.LKN*max(0, min(I.LKN, i-I.LK0+1)) if i >= 0 else I.LN0
def known(s, j, g, z):
    """Quarter from which the case and all FDA answers are known on this path."""
    tm = s['tm']+z*s['ps_q']; ld = KD+1+(s['dl'] if j in 'LF' else 0)
    if j in 'OL': return max(tm, ld+I.KNOW)
    return min(16, tm+s['lagm']+I.KNOW) if g == 1 else tm+s['lagm'] if g == 2 else max(tm, ld) if j == 'F' else tm
def run(s, b_, S, j, g, z):
    """Cash on one path, alone to 2036. s: the case. b_: the base case, whose budget everybody spends until quarter K."""
    tm = s['tm']+z*s['ps_q']; K = known(s, j, g, z); pt = s['ps_pt'] if z else 1; d0 = END[KD]; LD = {'O': later(d0, 1), 'L': later(d0, 1+s['dl'])}.get(j); LM = later(END[tm], s['lagm']) if g == 1 else None; lm, ld = tm+s['lagm'], KD+1+s['dl']
    C, nol, W, pool = I.C0, s['nol0'], 0, s['diag']*s['fail']*s['fit']*s['reach']; new = s['newd']*s['fail']*s['fit']*s['reach']; R = []; WB = 0
    for i in P:
        x = lambda k: (b_ if k in I.UNTIL and i <= K else s)[k]
        y, L, f = YR[i], LEN[i], (1+s['inf'])**max(0, TM[i]-M28); on = lambda d: max(0, min(1, (END[i]-d).days/(END[i]-BEG[i]).days)) if d else 0; yrs = lambda d: ((END[i]-d).days+max(0, (BEG[i]-d).days))/730 if d and END[i] > d else 0
        a, b = on(LD), on(LM); pf = (1+s['pg'])**(TM[i]-M28); med = 1-(s['med'] if i < 8 else 0)
        sp = pool*s['pace']*min(1, yrs(LD)/s['ry'])*a*L*med*pt*S['riv'][y]; pool = max(0, pool*(1-s['mort']*L)+new*L-sp)
        mg = S['starts'][y]*s['sh']*min(1, yrs(LM)/s['rym'])*b*L*med*pt*S['riv'][y]; us = (sp+mg)*s['px']*pf; inc = us*(1+(s['eu'] if i >= 17 else 0)); try_ = i > KD and (j == 'L' or j == 'F' and i <= ld); o = max(a, b); o += s['fixl']*(1-o)*try_          # half the plant minimums run on while the answer to a refusal is open
        cg = (sp+mg)*s['vc']+x('fixc')*o*L*f+s['roy']*us; first = LD or LM; mil = s['m1']*bool(first and BEG[i] <= first < END[i])
        if i <= KD: rd, sg = I.RD0[i], I.GA0[i]
        else:
            m = i > tm; lost = m and (g == 0 or g == 2 and i > lm)          # the myasthenia use is gone
            if j == 'O': r_, g_ = (x('rd_x'), x('sg_x')) if lost else (x('rd_1'), x('sg_p')*(1-b)+x('sg_1')*b) if m else (s['rd_o'], s['sg_o'])
            elif try_:
                r_, g_ = (x('rd_x'), x('sg_x')) if lost else (x('rd_1'), x('sg_p')*(1-b)+x('sg_1')*b) if m else (s['rd_l'], s['sg_o'])
                g_ = a*g_+(1-a)*s['sg_l']
            else: r_, g_ = (x('rd_x'), s['sg_n']) if lost else (x('rd_1'), .5*x('sg_p')*(1-b)+.85*x('sg_1')*b) if m else (s['rd_n'], s['sg_n'])
            q_ = 1-s['cut']*(i >= 17); rd, sg = r_*L*f*q_, g_*L*f*q_          # from 2031 a weak seller has cut a fifth
        if i == 0: sg += s['kite']
        if j in 'LF' and KD < i <= KD+4: rd += s['rem']/4
        eb = inc-cg-mil-rd-sg; sb = S['sbc'][y]*FR[i]; ii = C*s['yc']*L; bal0 = loan(i-1) if i else I.LN0; draw = 15 if i == 0 else 0; bal = loan(i); intr = bal0*s['lr']*L; rep = bal0+draw-bal; cx = s['cx']*L
        pbt = eb-sb-S['dep'][y]*FR[i]+ii-intr; use = min(nol, s['nol_l']*max(0, pbt)); nol += max(0, -pbt)-use; tax = s['tax']*(max(0, pbt)-use)
        Wn = s['wc']*inc/L; op = eb-tax-(Wn-W)-cx; W = Wn; r = s['r0'] if i == 1 else (s['r1'] if i == KD+1 and j == 'O' else 0)
        if i > KD: r = max(r, s['minc']-(C+op+ii-intr+draw-rep))
        C += op+ii-intr+draw-rep+r
        # what the same sales are worth to a large owner: part of the costs falls away
        be = inc-(sp+mg)*s['vc']-x('fixc')*s['bfx']*o*L*f-s['roy']*us-mil-rd*s['brd']-sg*s['bsg']; bf = be*(1-s['tax'])-(Wn-WB)-cx; WB = Wn
        R.append(dict(sp=sp, mg=mg, pool=pool, us=us, inc=inc, cg=cg, mil=mil, rd=rd, sg=sg, eb=eb, sb=sb, sbv=sb*(I.SBCV[i] if i < 5 else 1), ii=ii, intr=intr, op=op, r=r, C=C, bal=bal, be=be, bf=bf))
    return dict(R=R, tm=tm, K=K)
JS, GS = 'OLFN', (1, 2, 0)
def members(S, C, names=None):
    """The cases as a list of (weight, inputs, series). names: other mixes of the inputs, for the strict test."""
    names = names or [(p, {k: i for k in list(C)+list(S)}) for i, p in enumerate(C['prob'])]; out = []
    for p, ix in names:
        s = {k: v[ix.get(k, 1)] for k, v in C.items()}; q = {k: (v[CASES[ix.get(k, 1)]] if isinstance(v, dict) else v) for k, v in S.items()}; b = {k: v[1] for k, v in C.items()}
        out.append(dict(p=p, s=s, b=b, X={(j, z, g): run(s, b, q, j, g, z) for j in JS for z in (0, 1) for g in GS}))
    return out
def world(M, dw=0, mult=1):
    """Values the whole tree for all cases together."""
    b = M[0]['b']; w = b['wacc']+dw; g1 = 1+w; N = I.N0+b['r0']/(PRICE*(1-b['r0d'])); Td = TE[KD]; fl = b['blo']*mult; bhi = b['bhi']; tot = sum(m['p'] for m in M)
    df = lambda k, t: g1**(TM[k]-t); de = lambda k, t: g1**(TE[k]-t); clo = lambda s, C, k: max(0, C-loan(k)-s['wu_s']-s['bills']+s['wu_a']*mult); bid = lambda f, v: min(bhi, max(fl, f*v))
    # ---- 1. every path: worth on day K, when its case is known
    for m in M:
        s = m['s']; m['L'] = {}
        for (j, z, g), x in m['X'].items():
            R, K, tm = x['R'], x['K'], x['tm']; e = R[-1]; Tk, Tm = TE[K], TE[tm]; aft = range(K+1, 23); alive = j in 'OL' or g == 1; gr, ms = (s['g36'], s['ms']) if g == 1 else (s['g36x'], s['msx']); dg = math.log(1+gr)-math.log(1+s['tg']); C = R[K]['C']
            tail = lambda np_, m_: .5*(fade(np_, w, s['tg'], s['ronic'], dg)+ms*m_*e['inc'])/g1**(T36-Tk); fee = s['d2']/(1-s['d2']); q = dict(K=K, cl=clo(s, C, K), eq=C-loan(K), al=-9e9, dv=0)
            if alive: q['al'] = q['eq']+sum((R[k]['op']-R[k]['sbv'])/df(k, Tk) for k in aft)+tail(max(0, e['eb']-e['sb'])*(1-s['tax']), mult)+s['oth']-fee*sum(R[k]['r']/de(k, Tk) for k in aft); q['dv'] = (sum(R[k]['bf']/df(k, Tk) for k in aft)+tail(max(0, e['be'])*(1-s['tax']), 1)+s['oth'])*mult
            q.update(tv=tail(max(0, e['eb']-e['sb'])*(1-s['tax']), mult) if alive else 0, sx=sum(R[k]['sbv']/df(k, Tm) for k in range(tm+1, K+1)), rw=sum(R[k]['r']/de(k, Tm) for k in range(tm+1, K+1)), bw=mult*sum(R[k]['bf']/df(k, Tm) for k in range(tm+1, K+1)), clM=clo(s, R[tm]['C'], tm), eqM=R[tm]['C']-loan(tm),
                sD=sum(R[k]['sbv']/df(k, Td) for k in range(KD+1, tm+1)), rD=sum(R[k]['r']/de(k, Td) for k in range(KD+1, tm+1)), bD=mult*sum(R[k]['bf']/df(k, Td) for k in range(KD+1, tm+1))); m['L'][j, z, g] = q
        # once the case is known: alone, a cheap sale if a buyer is found, or closing. Until the myasthenia approval is decided (O and L) both answers are still open
        m['G'] = {}
        for j in JS:
            for z in (0, 1):
                mix = lambda gs, k: sum(p*m['L'][j, z, g][k] for g, p in gs)
                for win, sets in ((1, [((1, s['pa']), (2, 1-s['pa']))] if j in 'OL' else [((1, 1),), ((2, 1),)]), (0, [((0, 1),)])):
                    out = []
                    for gs in sets:
                        q = {k: mix(gs, k) for k in m['L'][j, z, 0] if k != 'K'}; K = m['L'][j, z, gs[0][0]]['K']; alive = j in 'OL' or gs[0][0] == 1; sale = max(0, bid(s['bw'], q['dv'])+q['eq']) if alive else 0; A = max(q['al'], q['cl']); B = max(A, sale)
                        q.update(K=K, V=s['qwk']*B+(1-s['qwk'])*A, B=B, A=A, soldB=sale > A, aloneA=q['al'] >= q['cl'], P=1 if len(sets) == 1 else (s['pa'] if gs[0][0] == 1 else 1-s['pa'])); out.append(q)
                    m['G'][j, z, win] = out
    avg = lambda it: (lambda l: sum(a*x for a, x in l)/sum(a for a, _ in l))(list(it))
    pz = lambda m, z: m['p']*max(1e-12, m['s']['ps'] if z else 1-m['s']['ps'])
    # ---- 2. the day of the myasthenia result: one answer for all
    D = {}
    def dayM(rt, mixj, z, win):
        it = [(pz(m, z)*pj*q['P'], q, m['X'][j, z, 0]['tm']) for m in M for j, pj in mixj if pj for q in m['G'][j, z, win]]; tm = it[0][2]; Tm = TE[tm]
        A = avg((a, q['V']/g1**(TE[q['K']]-Tm)) for a, q, _ in it); sx = avg((a, q['sx']) for a, q, _ in it); rw = avg((a, q['rw']) for a, q, _ in it)/(1-(b['d2'] if win else b['dn'])); go = A-sx-rw
        cl = avg((a, q['clM']) for a, q, _ in it); eq = avg((a, q['eqM']) for a, q, _ in it); dv = max(0, avg((a, q['bw']+max(0, q['dv'])/g1**(TE[q['K']]-Tm)) for a, q, _ in it)); qg = b['qto']*(b['ps_to'] if z else 1); buyers = bool(win or rt == 'O' or b.get('rbuy'))
        return lottery(go, cl, eq, dv, qg, buyers, dict(A=A, sx=sx, rw=rw, f=max(0, go)/A if A > 0 else 0, tm=tm, Tm=Tm))
    def lottery(go, cl, eq, dv, qg, buyers, o):
        """A good buyer comes, or a cheap one, or none. Each time the board takes the most. It may go on if nobody comes."""
        good, wk = bid(b['be'], dv)+eq, max(0, bid(b['bw'], dv)+eq); base = max(go, cl); leaves = []
        for p, off in (((qg, good), ((1-qg)*b['qwk'], wk), ((1-qg)*(1-b['qwk']), None)) if buyers else ((1, None),)):
            leaves.append((p, 'sold', off) if off is not None and off > base else (p, 'go', go) if go > 0 and go >= cl else (p, 'closed', cl))
        return dict(o, go=go, cl=cl, eq=eq, dv=dv, good=good, wk=wk, leaves=leaves, V=sum(p*v for p, _, v in leaves), listed=sum(p for p, h, _ in leaves if h == 'go'))
    pw = lambda z: b['pw']*(b['ps_mg'] if z else 1)
    def route(rt, mixj, z, dd):
        H = {win: dayM(rt, mixj, z, win) for win in (1, 0)}; P_ = {1: pw(z), 0: 1-pw(z)}; Tm = H[0]['Tm']; it = [(pz(m, z)*pj, m['L'][j, z, 0]) for m in M for j, pj in mixj if pj]; A = sum(P_[k]*H[k]['V'] for k in H)/g1**(Tm-Td); sx = avg((a, q['sD']) for a, q in it); rD = avg((a, q['rD']) for a, q in it); rs = rD/(1-dd); gp = A-sx-rs; r1 = b['r1']/de(KD+1, Td); gm = (A-sx-(rD-r1)/(1-dd))*N/(N+b['r1']/(PRICE*b['mkr'])); q_ = b['mkw']*(b['rz'] if z else 1) if rt == 'O' else 0; go = q_*gm+(1-q_)*gp
        dv = max(0, avg((a, q['bD']) for a, q in it)+sum(P_[k]*H[k]['dv'] for k in H)/g1**(Tm-Td)); return dict(H=H, A=A, sx=sx, rs=rs, go=go, gp=gp, gm=gm, f=max(0, go)/A if A > 0 else 0, dv=dv, pw=P_, mixj=mixj, Tm=Tm)
    # ---- 3. the day of the FDA decision
    for z in (0, 1):
        Cd = avg((pz(m, z), m['X']['O', z, 0]['R'][KD]['C']) for m in M); cl = avg((pz(m, z), clo(m['s'], m['X']['O', z, 0]['R'][KD]['C'], KD)) for m in M); eq = Cd-loan(KD); qg = b['qto']*(b['ps_to'] if z else 1)
        for a in ('yes', 'plant', 'data'):
            if a == 'yes': r = route('O', [('O', 1)], z, b['dn'] if z else b['d1']); D[a, z] = lottery(r['go'], cl, eq, r['dv'], qg, True, r); D[a, z]['name'] = 'O'; continue
            fx = b['fixf'] if a == 'plant' else b['fixd']; rs = [('A', route('A', [('L', fx), ('F', 1-fx)], z, b['dn'])), ('B', route('B', [('N', 1)], z, b['dn']))]; nm, r = max(rs, key=lambda x: x[1]['go']); D[a, z] = dict(lottery(r['go'], cl, eq, r['dv'], qg, bool(b.get('rbuy')), r), name=nm, both={k: v['go'] for k, v in rs})
            # half of the safety events come after the FDA day, so on that day the market prices only the other half. The record: what the market paid for refused companies three to six months later, as a multiple of cash less loan. rv = 1: the holder can sell at that price
            d = D[a, z]; rv = b['refv']*(b['rz'] if z else 1); d['rec'] = max(cl, (b['rmp'] if a == 'plant' else b['rmd'])*max(0, eq)*mult/g1**b['rt']); d['own'] = d['V']; d['leaves'] = [(rv, 'mkt', d['rec'])]+[((1-rv)*p, h, v) for p, h, v in d['leaves']]; d['V'] = rv*d['rec']+(1-rv)*d['own']; d['listed'] = rv+(1-rv)*d['listed']
    # ---- 4. what one holder gets in each case
    pa_ = lambda a, z: (lambda f, d: dict(yes=1-f-d, plant=f, data=d)[a])(*((b['pfs'], b['pds']) if z else (b['pf'], b['pd']))); o7 = lambda Y, t: 1.07**(Y-t); Of = lambda v: opt(max(0, v)/N, N)
    def endings(m, a, z, onlyM=None):
        """All ends of one case after answer a: (chance, value on day D, price in year Y). onlyM: only worlds still listed on day M with that result, chance on that basis"""
        e = D[a, z]; out = []
        for p, how, v in e['leaves']:
            if how != 'go':
                if onlyM is None: out.append((p, v, lambda Y, v=v: v*o7(Y, Td)))
                continue
            for win in (1, 0):
                h = e['H'][win]; Tm = h['Tm']; dM = g1**(Tm-Td)
                if onlyM is not None and win != onlyM: continue
                for p2, how2, v2 in h['leaves']:
                    c = p*(e['pw'][win] if onlyM is None else 1)*p2
                    if how2 != 'go':
                        out.append((c, e['f']*v2/dM, lambda Y, v2=v2, Tm=Tm: e['f']*v2*o7(Y, Tm))); continue
                    for j, pj in e['mixj']:
                        for q in m['G'][j, z, win]:
                            Tk = TE[q['K']]; k = e['f']*h['f']; dK = g1**(Tk-Td)
                            for p3, val, alone in ((m['s']['qwk'], q['B'], not q['soldB'] and q['aloneA']), (1-m['s']['qwk'], q['A'], q['aloneA'])):
                                if pj*q['P']*p3: out.append((c*pj*q['P']*p3, k*val/dK, (lambda Y, x=k*val, t=Tk: x*g1**(Y-t)) if alone else (lambda Y, x=k*val, t=Tk: x*o7(Y, t))))
        return out
    cs = []
    for m in M:
        r = dict(p=m['p'], s=m['s'], X=m['X'], L=m['L'], G=m['G'], v={}); val = p5 = p10 = 0
        for z in (0, 1):
            for a in ('yes', 'plant', 'data'):
                E = endings(m, a, z); w_ = (m['s']['ps'] if z else 1-m['s']['ps'])*pa_(a, z); v = sum(c*Of(x) for c, x, _ in E); y5, y10 = (sum(c*Of(f(Y)) for c, _, f in E) for Y in (T31, T36)); assert abs(sum(c for c, *_ in E)-1) < 1e-9; r['v'][a, z] = dict(p=w_, v=v, p5=y5, p10=y10, E=E); val += w_*v; p5 += w_*y5; p10 += w_*y10
        r.update(val=val/g1**Td, p5=p5, p10=p10); cs.append(r)
    return dict(c=cs, D=D, N=N, w=w, tot=tot, endings=endings, M=M, Of=Of, Td=Td, pz=pz, pa=pa_)
W_ = lambda o, k='val': sum(c['p']*c[k] for c in o['c'])/o['tot']

# ------------------------------------------------------------------ ranges, events, what-ifs
def build(change=None):
    S, C = copy.deepcopy(I.SERIES), copy.deepcopy(I.SCAL)
    if change: change(S, C)
    return members(S, C)
RT = (I.DW, 0, -I.DW)
def rule(lo, mid, hi, p5, yrs):
    top = min(hi, p5/1.07**yrs); st = [min(lo, .75*top), min(mid, top), top]; return dict(start=st, more=[lo*.75 if lo*.75 < st[0] else st[0]*.75, min(mid*.75, st[0]), st[0]])
def ranges(M, r=None, **a):
    r = r or {d: world(M, dw=d, **a) for d in RT}; return dict(rule(W_(r[I.DW]), W_(r[0]), W_(r[-I.DW]), W_(r[0], 'p5'), T31), w=W_(r[0]), p5=W_(r[0], 'p5'))
def after(r, ev):
    """Range on the day of the FDA decision, for the price of that day."""
    al = dict(yes=['yes'], letter=['plant', 'data'], plant=['plant'], data=['data'])[ev]
    def f(o, k): l = [(c['p']*c['v'][a, z]['p'], c['v'][a, z][k]) for c in o['c'] for a in al for z in (0, 1)]; return sum(a*v for a, v in l)/sum(a for a, _ in l), sum(a for a, _ in l)/o['tot']
    v = {d: f(r[d], 'v')[0] for d in RT}; m, t = f(r[0], 'v'); li = sum(c['p']*c['v'][a, z]['p']*r[0]['D'][a, z]['listed'] for c in r[0]['c'] for a in al for z in (0, 1))/t/r[0]['tot']
    return dict(rule(v[I.DW], m, v[-I.DW], f(r[0], 'p5')[0], T31-r[0]['Td']), mid=m, chance=t, listed=li, today=m/(1+r[0]['w'])**r[0]['Td'])
def after_mg(r, win):
    """Range on the day of the myasthenia result after a yes from the FDA on the first use, only for worlds in which the shares still trade that morning. all: average over every such world, a sold or closed company at what it paid, with 7% a year since."""
    def f(o):
        a = v = p5 = tt = allw = av = 0
        for c, m in zip(o['c'], o['M']):
            for (an, z), e in c['v'].items():
                if an != 'yes': continue
                d = o['D'][an, z]; w_ = c['p']*e['p']*d['pw'][win]; allw += w_; av += w_*(sum(p*(o['Of'](x*1.07**(d['Tm']-o['Td'])) if h != 'go' else o['Of'](d['f']*d['H'][win]['V'])) for p, h, x in d['leaves'])); w_ *= d['listed']
                if not w_: continue
                Tm = d['Tm']; E = [(c_/d['listed'], x, y) for c_, x, y in o['endings'](m, an, z, win)]; a += w_; tt += w_*Tm; v += w_*sum(c_*o['Of'](x*(1+o['w'])**(Tm-o['Td'])) for c_, x, _ in E); p5 += w_*sum(c_*o['Of'](y(T31)) for c_, _, y in E)
        return (v/a, p5/a, tt/a, a/o['tot'], allw/o['tot'], av/allw) if a else None
    q = {d: f(r[d]) for d in RT}
    if not all(q.values()): return dict(start=[0, 0, 0], more=[0, 0, 0], mid=0, all=0, chance=0, listed=0, day='')
    v, p5, t, a, aw, av = q[0]; return dict(rule(q[I.DW][0], v, q[-I.DW][0], p5, T31-t), mid=v, all=av, chance=aw, both=a, listed=a/aw, day=str(VAL+dt.timedelta(days=round(t*365))))
def sset(k, v): return lambda S, C: C.__setitem__(k, v if isinstance(v, list) else [v]*3)
def mul(ks, x):
    def f(S, C):
        for k in ks:
            if k in C: C[k] = [y*x for y in C[k]]
            else: S[k] = {n: [y*x for y in v] for n, v in S[k].items()}
    return f
def both(*fs): return lambda S, C: [f(S, C) for f in fs] and None
def add(k, x, lo=0, hi=1): return lambda S, C: C.__setitem__(k, [min(hi, max(lo, y+x)) for y in C[k]])
def fda(y):               # chance of a yes on time in a calm world; the two refusals keep their shares
    def f(S, C):
        for a, b in (('pf', 'pd'), ('pfs', 'pds')):
            for i in range(3): k = min((1-y)/.33, .999/(C[a][i]+C[b][i])); C[a][i] *= k; C[b][i] *= k
    return f
def bull(x): return lambda S, C: C.__setitem__('prob', [C['prob'][0]*(1-x)/(1-C['prob'][2]), C['prob'][1]*(1-x)/(1-C['prob'][2]), x])
SELL = ('rd_1', 'sg_p', 'sg_1', 'rd_x', 'sg_x', 'rd_o', 'sg_o')
def al(**k): return lambda S, C: [C.__setitem__(a, [v]*3) for a, v in k.items()] and None
YES, NO, LATE = al(pf=0, pd=0, pfs=0, pds=0), al(pf=17/33, pd=16/33, pfs=20/45, pds=25/45), al(pf=1, pd=0, pfs=1, pds=0, fixf=1, refv=0)
nocancer = lambda l: [x for x in l if x[0] not in I.CANCER]; sp3 = lambda l: I.split(l, *I.LINES)
RUNS = [('today', 'As modeled', None),
 ('p20', 'Case odds 50/30/20, as in my first draft', sset('prob', [.5, .3, .2])), ('noca', 'Cancer drugs out of the list: 50/36/14', sset('prob', sp3(nocancer(I.FIFTH)))), ('p30', 'Papzimeos counts as bull: 45/25/30', sset('prob', [.45, .25, .30])), ('own', 'Only drugs made for each patient, any owner, cancer in: 25/31/44', sset('prob', sp3(I.OWNLIST))), ('ownn', 'The same without cancer: 50/33/17', sset('prob', sp3(nocancer(I.OWNLIST)))),
 ('yes', 'The FDA says yes on time, for certain', YES), ('no', 'The FDA refuses in June 2027, for certain', NO), ('late', 'The approval comes, but late, for certain, valued by my own estimate', LATE), ('fda10', 'Chance of a yes on time 10 points higher', fda(.77)), ('fdad', 'Chance of a yes on time 10 points lower', fda(.57)),
 ('mgy', 'Myasthenia wins and is approved, for certain', al(pw=1, pa=1, ps_mg=1)), ('mgn', 'Myasthenia fails, for certain', al(pw=0)), ('mg10', 'Chance of a myasthenia trial win 10 points higher', add('pw', .1)), ('mgd', 'Chance of a myasthenia trial win 10 points lower', add('pw', -.1)), ('mgr', 'The same chance as Cartesian: 52%', al(pw=.52)),
 ('all', 'Everything works: yes on time, myasthenia approved, no safety event', both(YES, al(pw=1, pa=1, ps=0))), ('s0', 'No serious safety event, for certain', al(ps=0)), ('s1', 'A serious safety event, for certain', al(ps=1)), ('s5', 'Chance of a safety event 40 / 45 / 55%', sset('ps', [.40, .45, .55])),
 ('ptu', 'A quarter more stiff person patients', mul(('diag', 'newd'), 1.25)), ('ptd', 'A quarter fewer stiff person patients', mul(('diag', 'newd'), .75)), ('co', "The company's 6,000 patients in every case", sset('diag', 6000)), ('shu', 'A quarter more myasthenia patients', mul(('sh',), 1.25)), ('shd', 'A quarter fewer myasthenia patients', mul(('sh',), .75)), ('ln', 'Both launches one year slower', both(add('ry', 1, 0, 9), add('rym', 1, 0, 9))),
 ('pxu', 'Net price 20% higher', mul(('px',), 1.2)), ('pxd', 'Net price 20% lower', mul(('px',), .8)), ('fxo', 'Plant cost as in my first version: 32 / 35 / 38', sset('fixc', [32, 35, 38])), ('vcd', 'Cost of a dose and the plant a third lower', mul(('vc', 'fixc'), 2/3)), ('vcu', 'Cost of a dose and the plant a third higher', mul(('vc', 'fixc'), 4/3)), ('exd', 'Research, selling and overhead after approval 20% lower', mul(SELL, .8)), ('exu', 'Research, selling and overhead after approval 20% higher', mul(SELL, 1.2)),
 ('med', 'Medicare pays in full from the first day', sset('med', 0)), ('r00', 'No new money before the FDA day', sset('r0', 0)), ('r0x', 'A sale of $97m before the FDA day, for certain', sset('r0', 97)), ('r0p', 'That sale 27% below the market, as in December 2025', sset('r0d', .31)), ('rown', 'A refused company at my own estimate, as in the last version', sset('refv', 0)), ('rcash', 'A refused company at its cash less the loan, no more', al(rmp=1, rmd=1)), ('rhalf', 'Half of the refused companies are worth nothing', al(rmp=1.475, rmd=1.055)), ('rz1', 'A safety event does not lower the price of a refused company', sset('rz', 1)), ('rz0', 'A safety event ends every sale near the market', sset('rz', 0)), ('mk0', 'After a yes nobody pays a price near the market', sset('mkw', 0)), ('mk1', 'After a yes the sale near the market always works', sset('mkw', 1)), ('mk3', 'It works, at bluebird\'s price: a third of the market', al(mkr=.29)), ('v2', 'All three points as in the last version', al(r0=10, r0d=.05, refv=0, mkw=0)), ('t5', 'Myasthenia result in early 2028, as the company plans', sset('tm', 5)), ('nob', 'No good buyer, ever', sset('qto', 0)), ('b40', 'Chance of a good buyer 40%: 4 of the 10 that sold or failed', sset('qto', .4)), ('buy', 'A good buyer always comes', both(sset('qto', 1), sset('ps_to', 1))), ('bpd', 'Buyers pay a quarter less than I think', 'low'), ('bpu', 'Buyers pay half as much again', 'high'), ('free', 'New shares cost no discount or fee', al(d1=0, dn=0, d2=0)), ('dbl', 'The discount on new shares is half as large again', mul(('d1', 'dn', 'd2'), 1.5)),
 ('ms', 'Market multiple in 2036 one third higher', mul(('ms', 'msx'), 4/3)), ('blo', 'Lowest price for an approved drug $25m, not $55m', sset('blo', 25)), ('r9', 'Discount rate 9%', al(wacc=.09)), ('r13', 'Discount rate 13%', al(wacc=.13))]
def solve(f, target, lo, hi):
    a, b = f(lo), f(hi)
    if (a-target)*(b-target) > 0: return None
    for _ in range(40):
        m = (lo+hi)/2
        if (f(m)-target)*(a-target) > 0: lo = m
        else: hi = m
    return (lo+hi)/2
def fifth(m):              # sales in 2032, the fifth full year, if the FDA says yes on time and there is no safety event, average over the myasthenia result
    g = m['s']['pw']*m['s']['pa']; return g*m['X']['O', 0, 1]['R'][18]['inc']+(1-g)*m['X']['O', 0, 0]['R'][18]['inc']
def uses(M):
    """What each use earns before shared costs: sales less doses and royalties, to 2036, worth today at 11%, if approved on time, no safety event"""
    out = {}
    for n, m in zip(CASES, M):
        s = m['s']; R = m['X']['O', 0, 1]['R']; f = lambda k: sum((r['inc']*(r[k]/(r['sp']+r['mg']) if r['sp']+r['mg'] else 0)-r[k]*s['vc']-s['roy']*r['us']*(r[k]/(r['sp']+r['mg']) if r['sp']+r['mg'] else 0))/1.11**TM[i] for i, r in enumerate(R))
        fx = -sum((r['cg']-(r['sp']+r['mg'])*s['vc']-s['roy']*r['us'])/1.11**TM[i] for i, r in enumerate(R) if i > KD); R0 = m['X']['O', 0, 0]['R']; ov = -sum((r['rd']+r['sg'])/1.11**TM[i] for i, r in enumerate(R) if i > KD); out[n] = dict(sp=f('sp'), mg=f('mg'), fx=fx, ov=ov, ov0=-sum((r['rd']+r['sg'])/1.11**TM[i] for i, r in enumerate(R0) if i > KD), pw=s['pw']*s['pa'])
    return out
def groups():              # the case inputs in five groups that need not move together
    G = {'sales': ['diag', 'fail', 'fit', 'reach', 'newd', 'pace', 'ry', 'med', 'sh', 'rym', 'eu', 'px', 'pg', 'roy', 'starts', 'riv', 'g36', 'tg', 'ronic', 'ms', 'msx', 'cx', 'rd_1', 'sg_p', 'sg_1', 'rd_x', 'sg_x', 'sbc', 'oth', 'cut'], 'cost of a dose': ['vc', 'fixc'], 'safety': ['ps'], 'dates': ['dl', 'lagm'], 'closing and share sales': ['d2', 'wu_s', 'wu_a']}
    used = {k for v in G.values() for k in v}; miss = [k for k, v in I.SCAL.items() if len(set(v)) > 1 and k not in used and k != 'prob']; assert not miss, miss; return G
def strict():              # the five groups are drawn one by one, each at the case odds. Nobody knows the mix until sales show it
    G = list(groups().values()); pr = I.SCAL['prob']; M = members(I.SERIES, I.SCAL, [(math.prod(pr[i] for i in ix), {k: j for j, g in zip(ix, G) for k in g}) for ix in itertools.product(range(3), repeat=len(G))]); r = {d: world(M, dw=d) for d in RT}; return dict(ranges(None, r), win=after_mg(r, 1), yes=after(r, 'yes'))
def word(start): return 'Too dear' if PRICE > 1.25*start[2] else 'Watch' if PRICE > start[2] else 'Start buying' if PRICE > start[0] else 'Buy more'
def main():
    M = build(); R3 = {d: world(M, dw=d) for d in RT}; b = R3[0]; H = ranges(None, R3); out = dict(price=PRICE); f5 = [fifth(m) for m in M]; odds = sp3(I.FIFTH); assert max(abs(x-y) for x, y in zip(odds, I.SCAL['prob'])) < 1e-9
    out['base'] = dict(val=[o['val'] for o in b['c']], w=W_(b), p5=[o['p5'] for o in b['c']], p10=[o['p10'] for o in b['c']], h=H); out['fifth'] = dict(sales=f5, lo=I.LINES[0], hi=I.LINES[1], live=[math.sqrt(f5[0]*f5[1]), math.sqrt(f5[1]*f5[2])], odds=odds, own=sp3(I.OWNLIST), noca=sp3(nocancer(I.FIFTH)), ownn=sp3(nocancer(I.OWNLIST)))
    t = out['after'] = {e: after(R3, e) for e in ('yes', 'letter', 'plant', 'data')}; assert abs(t['yes']['chance']+t['letter']['chance']-1) < 1e-9 and abs(t['yes']['chance']*t['yes']['today']+t['letter']['chance']*t['letter']['today']-W_(b)) < 1e-9
    out['after_mg'] = dict(winy=after_mg(R3, 1), losey=after_mg(R3, 0)); out['runs'] = []; out['evt'] = []
    for k, lab, c in RUNS:
        if isinstance(c, str): r = {d: world(M, dw=d, mult=dict(low=I.ZL, high=I.ZH)[c]) for d in RT}
        else: m = build(c); r = {d: world(m, dw=d) for d in RT}
        z = ranges(None, r); w = after_mg(r, 1); out['runs'].append([k, lab, [x['val'] for x in r[0]['c']]+[z['w'], z['start'][2], z['start'][0]]]); out['evt'].append([k, lab, w['start'][0], w['start'][2], w['mid'], w['listed'], z['start'][2], word(z['start'])])
    st = out['apart'] = strict(); out['evt'].append(['apart', 'Sales, dose cost, safety, dates and closing drawn apart', st['win']['start'][0], st['win']['start'][2], st['win']['mid'], st['win']['listed'], st['start'][2], word(st['start'])])
    top = lambda f: (lambda x: ranges(build(f(x)))); win = lambda f: (lambda x: after_mg((lambda m: {d: world(m, dw=d) for d in RT})(build(f(x))), 1)['start'][2])
    out['evt_bull'] = solve(win(bull), PRICE, .02, .95); out['uses'] = uses(M)
    KN = [('bull', 'Weight of the bull case', bull, .05, .9, .25), ('fda', 'Chance of a yes on time', fda, .1, .999, .67), ('pw', 'Chance that myasthenia wins its trial', lambda x: sset('pw', x), .05, 1, I.SCAL['pw'][1]), ('sp', 'Stiff person patients, times mine', lambda x: mul(('diag', 'newd'), x), .3, 4, 1), ('sh', 'Myasthenia patients, times mine', lambda x: mul(('sh',), x), .3, 4, 1), ('px', 'Net price, times mine', lambda x: mul(('px',), x), .5, 2.5, 1), ('ex', 'Research, selling and overhead after approval, times mine', lambda x: mul(SELL, x), .1, 2, 1)]
    out['flips'] = {k: dict(label=lab, mine=mine, start=solve(lambda x: top(f)(x)['start'][2], PRICE, lo_, hi_), watch=solve(lambda x: top(f)(x)['start'][2], PRICE/1.25, lo_, hi_), fair=solve(lambda x: top(f)(x)['w'], PRICE, lo_, hi_)) for k, lab, f, lo_, hi_, mine in KN}
    F = I.FRONT; big = F['rev']*F['margin']*F['mult']/F['shares']; out['big'] = dict(then=big, today=big/1.11**F['years'], one=.99*W_(b)+.01*big/1.11**F['years'])
    s = I.SCAL; pz = [(p, z, s['ps'][i] if z else 1-s['ps'][i]) for i, p in enumerate(s['prob']) for z in (0, 1)]; pw = lambda z: s['pw'][1]*s['pa'][1]*(s['ps_mg'][1] if z else 1)
    out['chance'] = dict(yes=t['yes']['chance'], ever=sum(p*q*(b['pa']('yes', z)+b['pa']('plant', z)*s['fixf'][1]+b['pa']('data', z)*s['fixd'][1]) for p, z, q in pz), mg=sum(p*q*pw(z) for p, z, q in pz), safe=sum(p*x for p, x in zip(s['prob'], s['ps'])))
    ends = [(c['p']*e['p']*a, b['Of'](x)/(1+b['w'])**b['Td']) for c in b['c'] for e in c['v'].values() for a, x, _ in e['E']]; assert abs(sum(a*v for a, v in ends)-W_(b)) < 1e-9
    out['ends'] = dict(up=sum(a for a, v in ends if v > PRICE), half=sum(a for a, v in ends if v < PRICE/2), nil=sum(a for a, v in ends if v < .3))
    lv = lambda l: [[h, p, v] for p, h, v in l]; out['days'] = {f'{a}{z}': dict(name=d['name'], go=d['go'], gp=d['gp'], gm=d['gm'], rec=d.get('rec'), own=d.get('own'), A=d['A'], sx=d['sx'], rs=d['rs'], cl=d['cl'], eq=d['eq'], dv=d['dv'], good=d['good'], wk=d['wk'], V=d['V'], f=d['f'], listed=d['listed'], leaves=lv(d['leaves']), both=d.get('both'), M={k: dict({x: h[x] for x in ('go', 'cl', 'eq', 'dv', 'good', 'wk', 'V', 'listed', 'f', 'rw')}, leaves=lv(h['leaves'])) for k, h in d['H'].items()}) for (a, z), d in b['D'].items()}
    d0 = b['D']['yes', 0]; out['share'] = dict(newp=d0['gp']/b['N']*(1-I.SCAL['d1'][1]), mktp=PRICE*I.SCAL['mkr'][1], mkt=d0['gm']/b['N'], pool=d0['gp']/b['N'], go=d0['go']/b['N'])
    Path(__file__).parent.joinpath('data/processed/reruns.json').write_text(json.dumps(out, indent=1)); return out
if __name__ == '__main__':
    o = main(); f = lambda v: ' '.join(f'{x:7.2f}' for x in v); print('base', o['base'], o['fifth'])
    for (k, lab, v), e in zip(o['runs'], o['evt']): print(f'{lab[:74]:76}', f(v), ' win', f(e[2:6]), e[7])
    for k in ('after', 'after_mg', 'uses', 'flips', 'apart', 'big', 'chance', 'ends', 'days', 'share'): print(k, *(o[k].items()), sep='\n   ')
    print(o['evt'][-1], o['evt_bull'])
