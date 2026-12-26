"""Second calculation of uniQure in plain Python, plus every what-if. Reads inputs.py, writes data/processed/reruns.json for model.py.
Run: python3 independent_check.py"""
import copy, datetime as dt, importlib.util, itertools, json
from pathlib import Path
HERE = Path(__file__).parent
def load():
    s = importlib.util.spec_from_file_location('qure_inputs', HERE/'inputs.py'); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return {k: getattr(m, k) for k in dir(m) if k.isupper()}
I0 = load(); I0['LOSS'] = I0['DEBT']; OK = 'CDE'
YR = range(I0['Y0'], I0['YN']+1); TD = (I0['DEC']-I0['VAL']).days/365; T5 = 5.02; T10 = 10.02
def patients(I, o, pat=None):
    k = 'D' if o == 'B' else o; e, f, y = I['PAT'][k]; sh = f*y; w = I['SICK']*e*sh; new = I['NEW']*sh; s = I['SHIFT'] if o == 'B' else 0; out = []; prev = 0
    for i in range(I['NY']):
        w = w if i == 0 else (w-prev)*(1-I['LEAVE'])+new
        cap = I['CEN'][k][i-s]*I['OPS'][k][i-s] if i >= s else 0
        prev = min(cap, I['TAKE']*w*I['PILL'][k][i]); out.append((w, cap, prev))
    return out
def flows(I, o, save=False):
    """year by year: sales, operating result, tax, cash flow"""
    k = 'D' if o == 'B' else o; s = I['SHIFT'] if o == 'B' else 0; P = patients(I, o); nol = I['NOL0']; ps = 0; R = []; win, lose = I['TRIAL'][k] if o != 'B' else (0, 0); a, b, c = I['TF']; big = None; cum = 0; tf = win*a+lose*b+(1-win-lose)*c if o != 'B' else 1
    for i in range(I['NY']):
        y = I['Y0']+i; f = (1+I['INF'])**i; x = I['XUS'][k][i-s]*I['PILL'][k][i] if i >= s else 0
        sales = (P[i][2]*I['NET'][k]+x*I['XNET'][k])*f*(tf if y >= 2033 else 1)*(1-I['TAIL'])**max(0, y-I['PROT'])
        sg, rd = I['SGA'][o][i]*f, I['RD'][o][i]*f
        if big is not None and y >= max(I['MATY'], big+I['LAG']): sg, rd = sales*max(I['SSG'], I['KSG']-(I['KSG']-I['SSG'])*max(0, sales-I['KS'])/(I['SS']-I['KS'])), sales*I['KRD']     # a mature seller
        cum += sales
        if big is None and sales >= I['KS'] and cum >= I['KCUM']: big = y
        if save: sg, rd = sg*(1-I['SAVE_S']), rd*(1-I['SAVE_R'])
        eb = sales*(1-I['COGS'][k])-sg-rd-(I['TCOST'][i]*f if o != 'B' else 0)
        if y >= I['NOLOSS']: eb = max(0, eb)
        use = min(nol, I['NOLSH']*max(0, eb)); nol += max(0, -eb)-use; tax = I['TAX']*(max(0, eb)-use)
        R.append(dict(y=y, wait=P[i][0], cap=P[i][1], n=P[i][2], x=x, sales=sales, eb=eb, tax=tax, cf=eb-tax-I['WC']*(sales-ps)-I['CAPEX'])); ps = sales
    return R
def solve(X, N, I):      # options count when the worth passes their price
    p = X/N; return (X+I['OPTN']*I['OPTK'])/(N+I['OPTN']) if p > I['OPTK'] else p
def refused(I, w, day=False):
    """A share after a final no: record of failed drug firms, on the day of the decision"""
    v = I['FAILR']*(I['CASH0']-I['PRE']-I['DEBT']+I['CASH0']*I['YLD']*TD)/(I['BASIC']+I['RSU']); return v if day else v/(1+w)**TD
def outcome(I, o, w, Rv=None):
    """worth today, share price end 2031, end 2036, and parts"""
    N = I['BASIC']+I['RSU']; g = 1+w
    if o == 'A': v = refused(I, w); return dict(v=v, p5=v*g**TD*1.07**(T5-TD), p10=v*g**TD*1.07**(T10-TD), alone=v, buyer=v)
    F = flows(I, o); t = lambda i: i+.52; pv = sum(r['cf']/g**t(i) for i, r in enumerate(F)); net = I['CASH0']-I['DEBT']+I['GEN']+I['PIPE'][o]; sb = I['SBC'][o]
    if o == 'B': TB = 3.35; b0 = solve(net+pv, N, I); n = I['RAISEB']/((1-I['DISCB'])*max(1, b0)*g**TB); rs, ty, q, X = I['RAISEB'], 3, 0, net+pv+I['RAISEB']/g**TB
    else: n = I['RAISE']/((1-I['DISC'])*I['PRICE_A']); rs, ty, q, X = I['RAISE'], 0, I['PB'], net+pv+I['RAISE']/g**TD
    NS = N+n
    c = I['CASH0']+I['GEN']; path = []
    for i, r in enumerate(F): c += c*I['YLD']+r['cf']+sb*(1+I['INF'])**i-(I['LOANR']*50 if i < 4 else 0)-(I['DEBT'] if i == 3 else 0)+(rs if i == ty else 0); path.append(c)
    if o == 'C':                 # the board gives up: what is left sells like a failed drug firm
        k = I['STOPC']-I['Y0']; sc = NS+sum(sb*(1+I['INF'])**j/I['PRICE'] for j in range(k+1)); T = k+1.02; end = max(.01, I['FAILR']*(path[k]-I['DEBT'])/sc); al = end/g**T
    else: al = solve(X, NS, I)
    bu = al
    if q: Fb = flows(I, o, True); bu = max(al, solve(X-pv+sum(r['cf']/g**t(i) for i, r in enumerate(Fb)), NS, I))
    # cash path and the share price in five and ten years
    def later(k, T, prev):
        X5 = path[k]+I['PIPE'][o]*g**T+sum(r['cf']/g**(t(i)-T) for i, r in enumerate(F) if i > k); p0 = X5/NS; s = NS
        for j in range(5 if k == 4 else 10): s += sb*(1+I['INF'])**j/max(1, I['PRICE']+(p0-I['PRICE'])*min(1, (j+1)/5))
        return solve(X5, s, I), s
    if o == 'C': p5, s5, p10, s10 = end*1.07**(T5-T), sc, end*1.07**(T10-T), sc
    else: p5, s5 = later(4, T5, None); p10, s10 = later(9, T10, None)
    if o == 'B' and al < refused(I, w): return outcome(I, 'A', w)|dict(F=F, path=path, ns=NS, n=n, pv=pv, own=al)     # the board would rather wind down
    b5 = bu*g**(TD+1)*1.07**(T5-TD-1); b10 = bu*g**(TD+1)*1.07**(T10-TD-1)
    return dict(v=(1-q)*al+q*bu, alone=al, buyer=bu, p5=(1-q)*max(.01, p5)+q*b5, p10=(1-q)*max(.01, p10)+q*b10, p5a=p5, s5=s5, s10=s10, n=n, ns=NS, pv=pv, path=path, F=F)
def odds(I):
    a = I['PAPP']; o = {'A': (1-a)*(1-I['LATE']), 'B': (1-a)*I['LATE']}; o.update({k: a*I['SPLIT'][k] for k in OK}); return o
def model(I, w=None):
    I = dict(I); w = I['WACC'] if w is None else w; q = odds(I); g0 = 1+I['WACC']
    if 'PRICE_A' not in I or I.get('PRICE_A') is None:       # market price after an approval: today's price, less what a refusal leaves
        rv = refused(I, I['WACC'], True); I['PRICE_A'] = max(I['PRICE'], (I['PRICE']*g0**TD-.40*rv)/.60)      # the market's odds stay at 60% in every test
    O = {o: outcome(I, o, w) for o in 'ABCDE'}; bp = I['BIDP']*TD; bump = 1+bp*(I['BIDX']-1)
    for o in O: O[o]['val'] = O[o]['v']*bump
    return I, O, q
def cases(I, O, q, k='val'):
    r = {}
    for c, L in I['MAP'].items(): s = sum(q[o] for o in L); r[c] = (s, sum(q[o]*O[o][k] for o in L)/s if s else 0)
    return r
def idea(I, w=None): F = I['FR']; w = I['WACC'] if w is None else w; return (F['hd']*F['hdp']+F['ep']*F['epp'])*F['margin']*F['mult']/F['shares'], F['years']
def zone(I, given=None, me=None, day=False):
    """the house range. given: outcomes still possible"""
    given = given or 'ABCDE'; me = I['FRONT']['odds'] if me is None else me; out = []; px, yrs = idea(I); w0 = I['WACC']; big = px/(1+w0)**yrs
    for dw in (I['DW'], 0, -I['DW']):
        J, O, q = model(I, w0+dw); s = sum(q[o] for o in given); out.append((sum(q[o]*O[o]['val'] for o in given)/s, sum(q[o]*O[o]['p5'] for o in given)/s))
    fv = [me*big+(1-me)*v for v, _ in out]; p5 = me*big*(1+w0)**T5R+(1-me)*out[1][1]; g = (1+w0)**TD if day else 1; ty = T5R-(TD if day else 0)
    top = min(fv[2]*g, p5/1.07**ty); mid = min(fv[1]*g, top); lo = min(fv[0]*g, .75*top)
    return dict(start=[lo, mid, top], more=[lo*.75 if fv[0]*g*.75 >= lo else fv[0]*g*.75, min(fv[1]*g*.75, lo), lo], fv=fv[1]*g, w=out[1][0], p5=p5)
T5R = (dt.date(2031, 12, 31)-I0['VAL']).days/365.25
def word(p, z): s = z['start']; return 'Buy more' if p <= s[0] else 'Start buying' if p <= s[2] else 'Watch' if p <= 1.25*s[2] else 'Too dear'

def aft(I, ok, me=None): return zone(I, 'CDE' if ok else 'AB', (I['FRONT']['odds']/I['PAPP'] if me is None else me) if ok else 0, True)
def mod(**k):
    I = copy.deepcopy(I0)
    for a, v in k.items():
        if a == 'pat': I['PAT'] = {o: (e, f, y*v) for o, (e, f, y) in I['PAT'].items()}; I['OPS'] = {o: [x*v for x in L] for o, L in I['OPS'].items()}; I['XUS'] = {o: [x*v for x in L] for o, L in I['XUS'].items()}
        elif a == 'yes': I['PAT'] = {o: (e, f, y*v) for o, (e, f, y) in I['PAT'].items()}
        elif a == 'ops': I['OPS'] = {o: [x*v for x in L] for o, L in I['OPS'].items()}
        elif a == 'price': I['NET'] = {o: x*v for o, x in I['NET'].items()}; I['XNET'] = {o: x*v for o, x in I['XNET'].items()}
        elif a == 'cost': I['SGA'] = {o: [x*v for x in L] for o, L in I['SGA'].items()}; I['RD'] = {o: [x*v for x in L] for o, L in I['RD'].items()}; I['KSG'], I['SSG'], I['KRD'] = I['KSG']*v, I['SSG']*v, I['KRD']*v
        elif a == 'yesD': e, f, _ = I['PAT']['D']; I['PAT'] = dict(I['PAT'], D=(e, f, v))
        elif a == 'opsD': I['OPS'] = dict(I['OPS'], D=[x*v for x in I['OPS']['D']])
        elif a == 'pill': I['PILL'] = {o: [max(.05, 1-(1-x)*v) for x in L] for o, L in I['PILL'].items()}
        elif a == 'lose': I['TRIAL'] = {o: (max(0, w-v), l+v) for o, (w, l) in I['TRIAL'].items()}
        elif a == 'split': I['SPLIT'] = dict(zip('CDE', v))
        elif a == 'idea': I['FRONT'] = dict(I['FRONT'], odds=v)
        elif a == 'xus': I['XUS'] = {o: [x*v for x in L] for o, L in I['XUS'].items()}
        elif a == 'peak': I['OPS'] = {o: [x*v.get(o, 1) for x in L] for o, L in I['OPS'].items()}; I['PAT'] = {o: (e, f, y*v.get(o, 1)) for o, (e, f, y) in I['PAT'].items()}
        else: I[a] = v
    return I
def line(I):
    J, O, q = model(I); c = cases(J, O, q); z = zone(I); return [c['Bear'][1], c['Base'][1], c['Bull'][1], z['w'], z['start'][0], z['start'][1], z['start'][2], aft(I, True)['start'][2]]
def flip(f, lo, hi, test, up=True):
    """smallest (up) x at which test holds"""
    if not test(f(hi)): return None
    if test(f(lo)): return lo
    for _ in range(40):
        m = (lo+hi)/2; lo, hi = (lo, m) if test(f(m)) else (m, hi)
    return hi
def strict(ok=None):
    J = copy.deepcopy(I0); ws = I0['SPLIT']; res = []
    for a, b, c in itertools.product('CDE', repeat=3):      # a: use, hospitals, cost; b: price; c: pills, trial, other drugs
        I = copy.deepcopy(I0)
        for K, z in (('NET', b), ('XNET', b), ('COGS', b), ('PILL', c), ('TRIAL', c), ('PIPE', c)): I[K] = dict(I0[K]); I[K][a] = I0[K][z]
        res.append((ws[a]*ws[b]*ws[c], a, I))
    out = []; w0 = I0['WACC']; me = I0['FRONT']['odds']; px, yrs = idea(I0); pa = I0['PAPP']
    for dw in (I0['DW'], 0, -I0['DW']):
        bp = 1+I0['BIDP']*TD*(I0['BIDX']-1); v = p5 = 0
        for wt, a, I in res: M, O, _ = model(I, w0+dw); v += wt*O[a]['val']; p5 += wt*O[a]['p5']
        _, O, q = model(I0, w0+dw); r = (q['A']*O['A']['val']+q['B']*O['B']['val'])/(1-pa), (q['A']*O['A']['p5']+q['B']*O['B']['p5'])/(1-pa)
        out.append((pa*v+(1-pa)*r[0], pa*p5+(1-pa)*r[1], v, p5))
    def zz(i, m, day):
        g = (1+w0)**TD if day else 1; big = px/(1+w0)**yrs; fv = [(m*big+(1-m)*o[i])*g for o in out]; p = m*big*(1+w0)**T5R+(1-m)*out[1][i+1]; top = min(fv[2], p/1.07**(T5R-(TD if day else 0))); lo = min(fv[0], .75*top); return dict(v=out[1][i], start=[lo, min(fv[1], top), top], more=[fv[0]*.75, lo])
    return zz(0, me, False), zz(2, me/pa, True)
if __name__ == '__main__':
    J, O, q = model(I0); c5, c10, c = cases(J, O, q, 'p5'), cases(J, O, q, 'p10'), cases(J, O, q); P = I0['PRICE']; Z = zone(I0); W = aft(I0, True); L = aft(I0, False)
    RUN = [('base', 'As modelled', {}), ('q45', 'Approval odds 45%', dict(PAPP=.45)), ('q50', 'Approval odds 50%', dict(PAPP=.50)), ('q75', 'Approval odds 75%', dict(PAPP=.75)), ('q100', 'Approval certain', dict(PAPP=.9999)),
     ('pat-', 'A quarter fewer patients', dict(pat=.75)), ('pat+', 'A quarter more patients', dict(pat=1.25)), ('yes-', 'A quarter fewer people say yes, same hospitals', dict(yes=.75)), ('yes+', 'A quarter more people say yes, same hospitals', dict(yes=1.25)), ('ops-', 'A quarter fewer operations per hospital', dict(ops=.75)), ('ops+', 'A quarter more operations per hospital', dict(ops=1.25)),
     ('px-', 'Net price a fifth lower', dict(price=.8)), ('px+', 'Net price a fifth higher', dict(price=1.2)), ('sp8', 'After approval: 63 / 25 / 12, all eight therapies', dict(split=(.63, .25, .12))), ('sp6', 'After approval: 50 / 33 / 17, each disease once', dict(split=(.50, .33, .17))), ('sp4', 'After approval: 25 / 50 / 25, without hemophilia', dict(split=(.25, .50, .25))), ('sp0', 'After approval: 33 / 67 / 0, without Zolgensma too', dict(split=(1/3, 2/3, 0))), ('spo', 'After approval: 35 / 45 / 20, before the review', dict(split=(.35, .45, .20))),
     ('pill0', 'No pill ever', dict(pill=0)), ('pill2', 'Pills take one and a half times as many patients', dict(pill=1.5)), ('trw', 'Approval is lost 20 points more often', dict(lose=.20)), ('trs', 'Confirming trial changes nothing', dict(TF=(1, 1, 1))), ('cst+', 'Selling and research cost 15% higher', dict(cost=1.15)), ('cst-', 'Selling and research cost 15% lower', dict(cost=.85)), ('yD', 'Middling case: 30% say yes, not 25%', dict(yesD=.30)), ('oD', 'Middling case: 18 operations a hospital, not 15', dict(opsD=1.2)), ('yoD', 'Both together', dict(yesD=.30, opsD=1.2)), ('plan', 'Late costs as before the review', dict(MATY=2099)), ('k26', "Krystal's lower shares of 2026", dict(KSG=114.6/362.9, KRD=44.7/362.9)), ('u52', "Selling cost at Ultragenyx's 52% of sales, at any size", dict(KSG=.519, SSG=.519)), ('r30', "Research at twice Krystal's share", dict(KRD=2*58.0/389.1)), ('lag5', "Mature cost shares two years later", dict(LAG=5)), ('st28', 'Few patients: gives up a year earlier', dict(STOPC=2028)), ('st31', 'Few patients: gives up two years later', dict(STOPC=2031)), ('xus0', 'No sales outside the US', dict(xus=0)),
     ('buy0', 'No buyer', dict(PB=0, BIDP=0)), ('buy40', 'Buyer odds 40%', dict(PB=.40)), ('rs0', 'No share sale after approval', dict(RAISE=1e-6)), ('rs2', 'Twice as large a share sale', dict(RAISE=500)), ('rsp', "New shares at today's price", dict(PRICE_A=I0['PRICE'])), ('fl-', 'After a refusal shares trade at 0.6 of net cash', dict(FAILR=.6)), ('fl+', 'After a refusal shares trade at 1.05 of net cash', dict(FAILR=1.05)), ('pip0', 'Other drugs worth nothing', dict(PIPE=dict.fromkeys('ABCDE', 0))), ('w9', 'Discount rate 9%', dict(WACC=.09)), ('w12', 'Discount rate 12%', dict(WACC=.12)), ('w13', 'Discount rate 13%', dict(WACC=.13)), ('id0', 'No big idea', dict(idea=0)), ('id3', 'Big idea at 3%', dict(idea=.03))]
    n31 = {o: O[o]['F'][4]['n'] for o in 'DE'}
    runs = [(k, lab, line(mod(**a))) for k, lab, a in RUN]
    F = {'papp': ('Approval odds', lambda x: mod(PAPP=x), .05, .999, .60), 'pat': ('Patients, against mine', lambda x: mod(pat=x), .3, 3, 1), 'price': ('Net price, against mine', lambda x: mod(price=x), .3, 3, 1), 'wide': ('Wide use, share of approvals (the rest keep their ratio)', lambda x: mod(split=((1-x)*.30/.78, (1-x)*.48/.78, x)), .0, .9, .22)}
    T = {'start': lambda I: zone(I)['start'][2] >= P, 'watch': lambda I: 1.25*zone(I)['start'][2] >= P, 'fair': lambda I: zone(I)['fv'] >= P, 'event': lambda I: aft(I, True)['start'][2] >= P}
    flips = {k: dict(label=a[0], mine=a[4], **{t: flip(a[1], a[2], a[3], f) for t, f in T.items()}) for k, a in F.items()}
    ends = [(q['A'], O['A']['val']), (q['B'], O['B']['val'])]+[e for o in 'CDE' for e in ((q[o]*(1-I0['PB']), O[o]['alone']), (q[o]*I0['PB'], O[o]['buyer']))]; sh = lambda f: sum(p for p, v in ends if f(v))
    st, sg = strict(); NI = zone(I0, me=0); NW = aft(I0, True, 0); vw = sum(q[o]*O[o]['val'] for o in 'CDE')/I0['PAPP']; vl = sum(q[o]*O[o]['val'] for o in 'AB')/(1-I0['PAPP']); px, yrs = idea(I0)
    R = dict(cases=[dict(prob=c[n][0], val=c[n][1], p5=c5[n][1], p10=c10[n][1]) for n in I0['CASES']], out={o: {k: O[o][k] for k in ('val', 'v', 'alone', 'buyer', 'p5', 'p10')}|{'q': q[o]} for o in O}, PA=J['PRICE_A'], runs=runs, flips=flips, zone=Z, win=W, lose=L, noidea=NI, noidea_win=NW, vw=vw, vl=vl, half=sh(lambda v: v < P/2), up=sh(lambda v: v > P), dbl=sh(lambda v: v > 2*P), strict=st, strict_win=sg, idea=dict(px=px, pv=px/(1+I0['WACC'])**yrs, adds=Z['fv']-NI['fv']), buyer=runs[0][2][3]-[r for r in runs if r[0] == 'buy0'][0][2][3], n31=n31, trace={o: [[r['n'], r['sales'], r['eb'], r['cf']] for r in O[o]['F']] for o in 'BCDE'}, word=word(P, Z))
    (HERE/'data/processed/reruns.json').write_text(json.dumps(R, indent=1))
    print('P_A', J['PRICE_A']); [print(k, {a: round(b, 2) for a, b in v.items()}) for k, v in R['out'].items()]; print(R['cases'])
    for k in ('zone', 'win', 'lose', 'noidea', 'noidea_win', 'strict', 'strict_win'): print(k, {a: ([round(x, 2) for x in b] if isinstance(b, list) else round(b, 2)) for a, b in R[k].items()})
    [print(f'{k:6}{lab[:58]:60}', [round(x, 2) for x in v]) for k, lab, v in runs]; [print(k, v) for k, v in flips.items()]; print({k: round(R[k], 3) for k in ('half', 'up', 'dbl', 'vw', 'vl', 'buyer')}, R['idea'], R['word'])
