"""Second calculation of the DTIL value in plain Python, apart from the workbook. Also runs the what-if tests, flip points and the spread of outcomes.
Writes data/processed/reruns.json. model.py types those results into the workbook and checks that the unchanged run equals it."""
import copy, datetime as dt, json, sys
from pathlib import Path
HERE = Path(__file__).parent; sys.path.insert(0, str(HERE))
import inputs as I
CASES = I.CASES; VAL = dt.date.fromisoformat(I.VAL); YS = range(I.Y0, I.YN+1)
T = lambda y, m=12, d=31: (dt.date(y, m, d)-VAL).days/365
def pps(E, N):
    """Value per share: stock units always count, each warrant only when the shares end above its strike, and then its cash comes in."""
    E = max(0, E); N += I.RSU; p = E/N
    if p <= I.K1: return p
    E += I.W1*I.K1; N += I.W1; p = E/N
    if p <= I.K1: return I.K1
    if p <= I.K2: return p
    E += I.W2*I.K2; N += I.W2; return max(I.K2, E/N)
def case(n, sc=I.SCAL, se=I.SERIES, zone=0, p2=None, sure=False, slip=False, early=False):
    i = CASES.index(n); s = {k: v[i] for k, v in sc.items()}; S = {k: v[n] if isinstance(v, dict) else v for k, v in se.items()}
    w = I.ZONE[zone] if zone else s['wacc']; p2 = s['p2'] if p2 is None else p2; pq = 1 if sure else s['p3']*s['pa']; L = s['L']; dL = s['dL']; pdw = s['pd1']*s['pd2']
    g = lambda k, y: S[k][min(y, 2036)-2026]; df = lambda y: (1+w)**-((dt.date(y, 7, 1)-dt.date(2028, 12, 31)).days/365)
    # ---- muscular dystrophy, 2029 on, if the first biopsies are good; and partner income
    dnpv = 0; part = 0
    for y in range(2029, I.YN+1):
        ex = (1-s['ero'])**max(0, y-dL-s['exyr']+1); idx = (1+s['infl'])**(y-2026); sale = 1000*s['dpk']*min(1, max(0, (y-dL+.5)/3))*ex*s['dpx']*idx
        cost = g('ddev', y)*ex; op = sale*(1-.15-.05-.08)-(s['dfix']*idx*ex if y >= dL else 0)-(cost if y >= dL else 0); op -= s['tax']*max(0, op)
        dnpv += (s['pd2']*(op+(s['vou'] if y == dL else 0)) if y >= dL else -cost)*df(y); part += (g('part', y) if y <= 2036 else g('part', 2036)*.9**(y-2036))*df(y)
    dnpv = s['pd1']*max(0, dnpv); oth = dnpv+part; god = s['pd1'] if dnpv > 0 else 0                 # where the muscle drug is worth nothing, spending stops after the first biopsies
    # ---- cash to the end of 2028, by quarter
    C = I.CASH0; sh = I.BASIC
    for q in range(9):
        y = 2026 if q == 0 else 2027+(q-1)//4; nq = 1 if q == 0 else 4; dd = g('ddev', y) if y < 2028 else god*g('ddev', y)+(1-god)*g('dfu', y)
        C += (g('part', y)-g('hdev', y)-dd-g('res', y)-g('gna', y)-g('capex', y)+g('atm', y)+(I.OFFER if y == 2026 else 0))/nq+C*s['yld']/4-I.LOAN*I.RATE/4
        sh += g('atm', y)/nq/(I.PRICE*g('pxi', y)*(1-s['disc']))
        if q == 4: C7, N7 = C, sh*(1+s['staff'])**1.25
    if slip: C -= g('hdev', 2028)+g('res', 2028)+g('gna', 2028)-g('part', 2028)-C*s['yld']     # one more year of cost before the result
    N = sh*(1+s['staff'])**2.25; claims = I.LOANP+I.LOANF+I.SERV; net = C-claims; D = {}
    # ---- hepatitis B if approved
    us, jp, cn = s['us0']*s['elig'], s['jp0']*s['elig'], s['cn0']*s['elig']; nol = s['nol0']; Cw = C; rows = []; h0 = 0; res, gna, sbc = 0, 0, 0; ex0 = 1; cum = 0
    for y in YS:
        ex = (1-s['ero'])**max(0, y-L-s['exyr']+1); idx = (1+s['infl'])**(y-2026); r = min(1, max(0, (y-L+.5)/s['ramp']))*ex
        ut, jt, ct = us*s['up_']*r, jp*s['up_']*s['exf']*r, cn*s['cnu']*r; g_ = s['new']-s['drain']; us = us*(1+g_)-ut*s['leave']; jp = jp*(1+g_)-jt*s['leave']; cn = cn*(1+g_)-ct*s['leave']
        uss = ut*s['hp']*idx; xs = (jt*s['jpx']+ct*s['cpx'])*idx; h = uss+s['xr']*xs; cum += ut
        if y <= 2036: res, gna, sbc = g('res', y), g('gna', y), g('sbc', y)
        else: res, gna, sbc = (v*(1+s['infl'])*ex/ex0 for v in (res, gna, sbc))
        ex0 = ex; sell = s['selv']*uss+s['fix']*idx*ex if y >= L else .5*s['fix']*idx if y == L-1 else 0; hd = g('hdev', y)*(1 if y <= 2036 else ex)
        eb = h-uss*(s['cog']+s['roy'])-sell-hd-res-gna-sbc; use = min(nol, s['lim']*max(0, eb)) if y > 2026 else 0; nol += max(0, -eb)-use; tax = s['tax']*(max(0, eb)-use)
        f = eb-tax-s['kwc']*(h-h0)-g('capex', y); h0 = h; ra = 0
        if y >= 2029:
            cf = f+sbc+Cw*s['yld']+(s['upf'] if y == 2029 else 0)-(I.LOANP+I.LOANF if y == 2029 else 0); ra = max(0, s['minc']-(Cw+cf)); Cw += cf+ra
        rows.append(dict(y=y, us=ut, jp=jt, cn=ct, uss=uss, xs=xs, h=h, eb=eb, tax=tax, f=f, ra=ra, cum=cum, sell=sell, C=Cw))
    # ---- end of 2028
    bn = sum((pq*((r['uss']+r['xs'])*(1-s['cog']-s['roy']-.25)*(1-.21)) if r['y'] >= L else 0)*df(r['y']) for r in rows)-sum(g('hdev', y)*df(y) for y in range(2029, L))
    le = (1+w)**-((dt.date(L-1, 12, 31)-dt.date(2028, 12, 31)).days/365); VL = sum(r['f']*df(r['y']) for r in rows if r['y'] >= L)/le; pre = sum(r['f']*df(r['y']) for r in rows if 2029 <= r['y'] < L)
    fee = s['disc']/(1-s['disc'])*(sum(r['ra']*df(r['y']) for r in rows if 2029 <= r['y'] < L)+pq*sum(r['ra']*df(r['y']) for r in rows if r['y'] >= L))
    al_b = pre+s['upf']*df(2029)+pq*max(0, VL)*le-(1-pq)*s['wu']*le-fee; save = (g('hdev', 2028)+g('res', 2028)+g('gna', 2028)) if early else 0; fail = pps(s['keep']*max(0, net+save-s['wu'])+oth, N); alone = pps(net+al_b+oth, N)
    drug = min(s['bcap'], s['sh_b']*max(0, bn)); lic = s['sh_l']*max(0, bn); weak = pps(lic+s['keep']*max(0, net-s['wu'])+oth, N); nob = max(alone, weak, fail); buy = max(pps(drug+net+oth-s['bsw'], N), nob); win = s['q_to']*buy+(1-s['q_to'])*nob; d28 = (1+w)**-(T(2028)+slip)
    early_ = min(s['bcap'], s['sh_b']*max(0, s['pe']*bn/(1+w)-g('hdev', 2028))); bid = max(I.PRICE*g('pxi', 2027), pps(early_+C7-claims+oth/(1+w)-s['bsw'], N7)); bid0 = bid*(1+w)**-T(2027); qe = s['qe']
    ev28 = p2*win+(1-p2)*fail; g7 = lambda y: 1.07**(T(y)-T(2028)); gw = lambda y: (1+w)**(T(y)-T(2028))
    pf = lambda y: qe*bid*1.07**(T(y)-T(2027))+(1-qe)*pf_(y)
    pf_ = lambda y: p2*(s['q_to']*buy*g7(y)+(1-s['q_to'])*nob*(gw(y) if alone >= max(weak, fail) else g7(y)))+(1-p2)*fail*g7(y)
    return dict(val=qe*bid0+(1-qe)*ev28*d28, bid=bid, bid0=bid0, qe=qe, win=win*d28, lose=fail*d28, buy28=buy, alone28=alone, weak28=weak, fail28=fail, nob28=nob, win28=win, cash28=C, net28=net, N28=N, VL=VL, pre=pre, fee=fee, al_b=al_b, bn=bn, drug=drug, lic=lic, dnpv=dnpv, part=part, p5=pf(2031), p5n=pf_(2031), p10=pf(2036), rows=rows, p2=p2, pq=pq, q=s['q_to'], alone_ok=alone >= max(weak, fail))
def allc(ch=None, key='val', **k):
    sc, se = copy.deepcopy(I.SCAL), copy.deepcopy(I.SERIES)
    if ch: ch(sc, se)
    o = [case(n, sc, se, **k)[key] for n in CASES]; return o+[sum(p*v for p, v in zip(sc['prob'], o))]
def rng(o0, o1, o2, p5, me=None):
    """The start-buying range, by the same rule as the BuyZone tab: o0, o1, o2 = weighted value as used, low, high; p5 = weighted share price at end 2031."""
    F = I.FRONT; me = F['odds'] if me is None else me; px = F['rev']*F['margin']*F['mult']/F['shares']; pv = px/1.11**F['years']; yr = T(2031); fv = lambda v: me*pv+(1-me)*v
    p5 = me*pv*1.11**yr+(1-me)*p5; top = min(fv(o2), p5/1.07**yr); mid = min(fv(o0), top); more = mid*.75; return dict(low=min(fv(o1), top*.75), mid=mid, top=top, mlow=fv(o1)*.75, mmid=fv(o0)*.75)
def top(ch=None): return rng(allc(ch)[3], allc(ch, zone=1)[3], allc(ch, zone=2)[3], allc(ch, 'p5')[3])['top']
def scale(k, x, cap=None):
    def f(sc, se):
        if k in sc: sc[k] = [min(cap, v*x) if cap else v*x for v in sc[k]]
        else: se[k] = {n: [v*x if j > 2 else v for j, v in enumerate(q)] for n, q in se[k].items()}
    return f
def setv(**kw):
    def f(sc, se):
        for k, v in kw.items(): sc[k] = v if isinstance(v, list) else [v]*3
    return f
def both(*fs):
    def f(sc, se): [g(sc, se) for g in fs]
    return f
def bull(x):
    def f(sc, se): p = sc['prob']; r = (1-x)/(p[0]+p[1]); sc['prob'] = [p[0]*r, p[1]*r, x]
    return f
def solve(fn, goal, lo, hi):
    if fn(hi) < goal: return None
    for _ in range(60):
        m = (lo+hi)/2; lo, hi = (m, hi) if fn(m) < goal else (lo, m)
    return hi
TIES = dict(hep=['p2', 'p3', 'pa', 'L', 'cure', 'up_', 'ramp', 'cog', 'roy', 'selv', 'fix', 'pe', 'q_to', 'qe', 'bsw', 'upf', 'keep', 'disc', 'staff', 'minc', 'hdev', 'res', 'gna', 'sbc', 'atm', 'pxi'], price=['hp', 'jpx', 'cpx', 'xr'], pool=['drain', 'new', 'exf', 'cnu'], dmd=['pd1', 'pd2', 'dpk', 'dpx', 'dfix', 'vou'], part=['part'])
def strict(ties=TIES):
    """The stricter test (shared/strict/README.md): inputs that nothing ties together are drawn apart, each with the odds of the whole cases."""
    import itertools
    g = list(ties.values()); used = set(sum(g, [])); assert not [k for k, v in I.SCAL.items() if k != 'prob' and len(set(v)) > 1 and k not in used] and not [k for k, v in I.SERIES.items() if isinstance(v, dict) and len({tuple(x) for x in v.values()}) > 1 and k not in used]
    o = [0, 0, 0, 0]; same = [0]*3
    for mix in itertools.product(range(3), repeat=len(g)):
        pr = 1; sc = {k: list(v) for k, v in I.SCAL.items()}; se = dict(I.SERIES)
        for ks, c in zip(g, mix):
            pr *= I.SCAL['prob'][c]
            for k in ks:
                if k in sc: sc[k] = [I.SCAL[k][c]]*3
                else: se[k] = {n: I.SERIES[k][CASES[c]] for n in CASES}
        rs = [case('Bear', sc, se, zone=z) for z in range(3)]
        for z in range(3): o[z] += pr*rs[z]['val']
        o[3] += pr*rs[0]['p5']
        if len(set(mix)) == 1: same[mix[0]] = rs[0]['val']
    assert all(abs(a-b) < 1e-9 for a, b in zip(same, allc()[:3])); return dict(o=o, **rng(*o))
def main():
    P = I.PRICE; D28 = (1+.11)**T(2028); base = allc(); rows = [('base', 'As modelled', base)]; pr = I.SCAL['prob']; p2 = I.SCAL['p2']
    def run(k, lab, ch=None, **kw): rows.append((k, lab, allc(ch, **kw)))
    run('win', 'Phase 2 works for certain (case odds and early bid odds as now)', p2=1); run('sure', 'Phase 2, Phase 3 and approval all certain', p2=1, sure=True); run('lose', 'Phase 2 fails for certain (early bid odds as now)', p2=0)
    run('bio', "Published odds in every case: 38.4% for Phase 2, 63.9% for Phase 3, 92.9% for approval", setv(p2=.384, p3=.639, pa=.929)); run('buy1', "A buyer is certain after a Phase 2 win, at each case's price", setv(q_to=1)); run('buy0', 'No buyer ever, before or after the result', setv(q_to=0, qe=0)); run('bid0', 'No bid before the Phase 2 result', setv(qe=0)); run('bid2', 'A one in four chance of a bid by the end of 2027, in every case', setv(qe=.25)); run('bp2', 'Buyers and licensees pay twice my prices', both(scale('sh_b', 2), scale('sh_l', 2), setv(bcap=9400))); run('sh1', 'Buyers pay the whole value of the drug, not 80%', setv(sh_b=1)); run('sh6', 'Buyers pay 60%', setv(sh_b=.6)); run('nolic', 'No buyer and no licence ever', setv(q_to=0, qe=0, sh_l=0))
    run('pool', "The company's patient counts: 250,000 US, 440,000 Japan and Europe, 4 million China", setv(us0=250, jp0=440, cn0=4000)); run('gsk', "GSK's counts for the US and Japan, and the pace they imply (4.7% of all on pills)", both(setv(us0=120, jp0=619.3), scale('up_', 188/120))); run('gsk0', "GSK's counts at my pace", setv(us0=120, jp0=619.3)); run('nokt', 'Without Korea and Taiwan', setv(jp0=326.3, jpx=[30, 40, 55], exf=[.6, .8, .9])); run('nodr', 'Treated patients never leave the pool', setv(leave=0)); run('px47', 'US price 47,000 in every case, the published value of a 30% cure', setv(hp=46.6)); run('px100', "US price 100,000 in every case, about Hibsago's price less a quarter", setv(hp=100)); run('up2', 'Twice the share of patients treated each year', scale('up_', 2)); run('up5', 'Half the share of patients treated each year', scale('up_', .5))
    run('saf', 'Safety scare: Phase 2 odds halved, half the patients', both(scale('p2', .5), scale('up_', .5))); run('late', 'Phase 2 results a year later, at the end of 2029', slip=True)
    run('early', 'After a failure the company stops a year earlier and saves all 2028 costs', early=True)
    run('ex8', 'Protection ends eight years after launch, not twelve', setv(exyr=8)); run('dmd0', 'The muscle drug fails for certain', setv(pd1=0)); run('dmd1', 'The muscle drug has good first biopsies for certain', setv(pd1=1)); run('par0', 'No partner income from 2027', lambda sc, se: se.update(part={n: [0]*11 for n in CASES})); run('par2', 'Twice the partner income', lambda sc, se: se.update(part={n: [2*x for x in v] for n, v in se['part'].items()}))
    run('k1', 'After a failure all cash left goes back to holders', setv(keep=1)); run('k0', 'After a failure no cash goes back', setv(keep=0)); run('r9', 'Discount rate 9%', setv(wacc=.09)); run('r13', 'Discount rate 13%', setv(wacc=.13)); run('nosh', 'No share sales in 2027 and 2028', lambda sc, se: se.update(atm={n: [0]*11 for n in CASES}))
    run('all', 'Phase 2 certain, buyer certain, twice the price paid', both(setv(q_to=1, bcap=9400), scale('sh_b', 2)), p2=1); run('evt', 'A bad serious event: Phase 2 odds a third of mine', scale('p2', 1/3))
    # ---- the odds move toward the better cases once Phase 2 has worked, and toward the worse ones if it fails
    r0 = [case(n) for n in CASES]; qe = I.SCAL['qe']; ww = [a*b*(1-e) for a, b, e in zip(pr, p2, qe)]; wl = [a*(1-b)*(1-e) for a, b, e in zip(pr, p2, qe)]; Q = sum(a*e for a, e in zip(pr, qe)); EQ = sum(a*e*r['bid0'] for a, e, r in zip(pr, qe, r0)); PP = (P-EQ)/(1-Q); av = lambda w, x: sum(a*b for a, b in zip(w, x))/sum(w)
    cond = dict(p2w=sum(ww)/(1-Q), qe=Q, bid0=EQ/Q, reach=sum(a*b*r['pq'] for a, b, r in zip(pr, p2, r0)), win=av(ww, [r['win'] for r in r0]), win28=av(ww, [r['win28'] for r in r0]), lose=av(wl, [r['lose'] for r in r0]), lose28=av(wl, [r['fail28'] for r in r0]))
    cond['need'] = (PP-cond['lose'])/(cond['win']-cond['lose']); cond['need28'] = ((PP-(1-cond['p2w'])*cond['lose'])/cond['p2w'])*D28; cond['needb'] = ((PP-.616*cond['lose'])/.384)*D28; cond['cap28'] = cond['need28']*(sum(a*r['N28'] for a, r in zip(ww, r0))/sum(ww)+I.RSU+I.W1)-I.W1*I.K1
    # my range on the day of a good Phase 2 result, with the case odds moved
    q = [x/sum(ww) for x in ww]; sc = copy.deepcopy(I.SCAL); at = lambda z: sum(a*case(n, zone=z, p2=1)['win28'] for a, n in zip(q, CASES)); cap = lambda w, pn, y, k='p5n': sum(a*case(n, p2=b)[k] for a, b, n in zip(w, pn, CASES))/sum(w)/1.07**(T(2031)-T(y))     # the top must still return 7% a year to my 2031 price, as on the BuyZone tab
    def rule(lo, mid, hi, c): hi = min(hi, c); return min(lo, .75*hi), min(mid, hi), hi
    a = rule(at(1), at(0), at(2), cap(q, [1]*3, 2028)); cond.update(a_low=a[0], a_mid=a[1], a_top=a[2])
    ql = [x/sum(wl) for x in wl]; atl = lambda z: sum(a*case(n, zone=z, p2=0)['fail28'] for a, n in zip(ql, CASES)); a = rule(atl(1), atl(0), atl(2), cap(ql, [0]*3, 2028)); cond.update(l_low=a[0], l_mid=a[1], l_top=a[2])
    # the first Phase 2 data, 2H27: 80% of drugs that will work look good by then, and 30% of those that will fail
    for tag, hw, hl in (('g', .8, .3), ('b', .2, .7)):
        wt = [x*(y*hw+(1-y)*hl) for x, y in zip(pr, p2)]; pn = [y*hw/(y*hw+(1-y)*hl) for y in p2]; up7 = (1.11)**T(2027); v7 = lambda z: sum(a*case(n, zone=z, p2=b)['val'] for a, b, n in zip(wt, pn, CASES))/sum(wt)*(1+I.ZONE[z])**T(2027); a = rule(v7(1), v7(0), v7(2), cap(wt, pn, 2027, 'p5')); cond.update({f'{tag}_low': a[0], f'{tag}_mid': a[1], f'{tag}_top': a[2], f'{tag}_p2': sum(a*b for a, b in zip(wt, pn))/sum(wt), f'{tag}_ch': sum(wt)})
    # ---- what flips the signal: Watch needs the top of the range at price/1.25, Start buying needs it at the price
    fl = {}
    pt = lambda x: (lambda sc, se: se.update(part={n: [x*v for v in w] for n, w in se['part'].items()}))
    for k, lab, f, hi, now in (('bull', 'Odds of the bull case (from bear and base in proportion)', bull, 1, .18), ('p2', 'Odds that Phase 2 works, times mine (capped at certain)', lambda x: scale('p2', x, 1), 7, 1), ('bp', 'Price a buyer or licensee pays, times mine', lambda x: both(scale('sh_b', x), scale('sh_l', x), setv(bcap=1e5)), 30, 1), ('q', 'Chance of a buyer after Phase 2, times mine (capped at certain)', lambda x: scale('q_to', x, 1), 7, 1), ('qe', 'Chance of a bid by the end of 2027, the same in every case', lambda x: setv(qe=x), 1, Q), ('hp', 'Prices per patient, times mine', lambda x: both(scale('hp', x), scale('jpx', x), scale('cpx', x)), 30, 1), ('up', 'Share of patients treated each year, times mine', lambda x: scale('up_', x), 12, 1), ('pool', 'Patients to draw on, times mine', lambda x: both(scale('us0', x), scale('jp0', x), scale('cn0', x)), 30, 1), ('p3', 'Odds of Phase 3 and approval, times mine (capped at certain)', lambda x: both(scale('p3', x, 1), scale('pa', x, 1)), 4, 1), ('part', 'Partner income, times mine', pt, 60, 1)):
        lo = 0
        g = lambda x, f=f: top(f(x)); fl[k] = [lab, now, solve(g, P/1.25, lo, hi), solve(g, P, lo, hi)]
    z = rng(base[3], allc(zone=1)[3], allc(zone=2)[3], allc(key='p5')[3])
    # ---- spread of outcomes, worth today: each case x Phase 2 x buyer x (if alone) Phase 3
    out = []
    for n, a in zip(CASES, pr):
        r = case(n); i = CASES.index(n); d = 1/D28; out.append((a*r['qe'], r['bid0'])) if r['qe'] else None; a *= 1-r['qe']; out.append((a*(1-r['p2']), r['lose'])); out.append((a*r['p2']*r['q'], r['buy28']*d)); rest = a*r['p2']*(1-r['q'])
        if r['alone_ok']:
            le = (1.11)**-((dt.date(I.SCAL['L'][i]-1, 12, 31)-dt.date(2028, 12, 31)).days/365); oth = r['dnpv']+r['part']; good = pps(r['net28']+r['pre']+I.SCAL['upf'][i]*.95+r['VL']*le-r['fee']+oth, r['N28']); pq = r['pq']; bad = (r['alone28']-pq*good)/(1-pq); out += [(rest*pq, good*d), (rest*(1-pq), max(0, bad)*d)]
        else: out.append((rest, r['nob28']*d))
    chance = lambda f: sum(a for a, v in out if f(v)); s_ = sorted(out, key=lambda x: x[1]); c = 0
    for a, v in s_:
        c += a
        if c >= .5: med = v; break
    dist = dict(lt2=chance(lambda v: v < 2), gtp=chance(lambda v: v > P), gt2=chance(lambda v: v > 2*P), med=med)
    J = dict(price=P, runs=rows, cond=cond, flip=fl, zone=z, dist=dist, out=s_, strict=strict(), chk={k: [r[k] for r in r0] for k in ('val', 'win', 'lose', 'bid0', 'cash28', 'N28', 'VL', 'p5', 'p10')})
    (HERE/'data/processed/reruns.json').write_text(json.dumps(J, indent=1)); return J
if __name__ == '__main__':
    J = main()
    for n in CASES: r = case(n); print(n, {k: round(v, 2) for k, v in r.items() if isinstance(v, (int, float))})
    for k, l, v in J['runs']: print(k.ljust(6), [round(x, 2) for x in v], l)
    for k in ('cond', 'zone', 'dist'): print(k, {a: round(b, 3) for a, b in J[k].items()})
    for k, v in J['flip'].items(): print(k, [x if isinstance(x, str) or x is None else round(x, 3) for x in v])
    print('strict', J['strict'])
    print([(round(a, 3), round(b, 2)) for a, b in J['out']])
