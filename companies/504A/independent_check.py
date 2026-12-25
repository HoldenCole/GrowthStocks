"""Second calculation of the 504A value, in plain Python, apart from the workbook. Also runs every what-if.
python3 independent_check.py writes data/processed/whatif.json, which model.py copies into the WhatIf tab."""
import copy, datetime as dt, json, sys
from pathlib import Path
import inputs as I
V0 = dt.date(2026, 12, 24); Y = list(range(2026, 2046)); MOS, ZR = .25, .07
def yrs(d): return (d-V0).days/365
def tmid(y): return max(0, yrs(dt.date(y, 12, 31))-(.125 if y == 2026 else .5))
def base(): return copy.deepcopy(I.SERIES), {k: list(v) for k, v in I.SCALARS.items()}
def path(si, S, K, w=None, us=None, mix=None):
    ix = lambda x: (mix or {}).get(x, si); k = lambda x: K[x][ix(x)]; s = {a: list(v[I.CASES[ix(a)]]) for a, v in S.items()}; w0 = k('wacc'); w = w0 if w is None else w
    for a in s:                                  # extend 2037-2045
        g = k('late') if a.startswith('pt_') else k('fixg')
        for _ in range(9): s[a].append(s[a][-1]*(1+g) if a not in ('pre',) else 0)
    R = range(20); fr = [.25]+[1]*19
    px = lambda r, i: k('px_'+r)*(1+k(f'pt_{r}_g'))**i
    net = {r: [s['pt_'+r][i]*px(r, i) for i in R] for r in ('jp', 'eu', 'us')}
    first = {r: next((i for i in R if s['pt_'+r][i] > 0), 99) for r in net}
    cu = [k('cg_v')*(1+k('inf'))**i/k('yld') for i in R]
    own = {r: [k('a_'+r)*(net[r][i]*(1-k('us_v')-k('ev'))-s[r+'_fx'][i]) for i in R] for r in ('eu', 'us')}
    lic = {r: [k('a_'+r)*(net[r][i]*k('k_'+r)+(k('m_'+r) if i == first[r] else 0)) for i in R] for r in ('eu', 'us')}
    pv0 = lambda x, a=3: sum(x[i]/(1+w0)**tmid(Y[i]) for i in R if i >= a)
    fl = {r: ((1 if pv0(own[r]) > pv0(lic[r]) else 0) if us is None else us) for r in ('eu', 'us')}
    jp = [k('a_jp')*(net['jp'][i]*k('k_jp')+(k('m_jp') if i == first['jp'] else 0)) for i in R]; eu = [(k('a_eu')*net['eu'][i] if fl['eu'] else lic['eu'][i])+(k('up_eu') if i == 3 else 0) for i in R]
    usr = [k('a_us')*net['us'][i] if fl['us'] else lic['us'][i] for i in R]; sell = [sum(fl[r]*k('a_'+r)*(net[r][i]*(k('us_v')+k('ev'))+s[r+'_fx'][i]) for r in fl) for i in R]
    dose = [sum(k('a_'+r)*s['pt_'+r][i] for r in net) for i in R]; cg = [dose[i]*cu[i]+s['plant'][i] for i in R]
    up = [k('up_jp') if i == 1 else 0 for i in R]; prod = [k('a_jp')*net['jp'][i]*k('k_jp')+sum(k('a_'+r)*net[r][i]*(1 if fl[r] else k('k_'+r)) for r in fl) for i in R]
    out = {}
    for fut in 'wf':
        C, nol, cum, ar = I.CASH0, k('nol0'), 0, 0; L = []
        for i in R:
            win = fut == 'w'
            if win or i < 2: rev, c_, sl, rd, ga, gr, cx, sb = (jp[i]+eu[i]+usr[i] if win else 0)+up[i], cg[i] if win else 0, sell[i] if win else 0, s['rd'][i], s['ga'][i], s['grant'][i], s['capex_core_d'][i], s['staff_d'][i]
            elif i == 2: rev, c_, sl, rd, ga, gr, cx, sb = 0, 0, 0, s['rd'][2]*k('f28'), s['ga'][2]*k('f28'), s['grant'][2], 0, 0
            else: rev = c_ = sl = rd = ga = gr = cx = sb = 0
            eb = rev-c_-sl-rd-ga+gr; roy = min(k('eib_r')*prod[i], k('eib_cap')-cum) if win and Y[i] <= I.LAST_EIB else 0; cum += roy
            pbt = eb-roy-cx; use = min(nol, k('nol_lim')*max(0, pbt)); tax = k('tax_rate')*(max(0, pbt)-use); nol += max(0, -pbt)-use
            wc = I.WC*prod[i] if win else 0; dn = wc-ar; ar = wc; ii = C*I.YIELD*fr[i] if win or i < 3 else 0; f = eb-roy-tax-cx-dn
            r = s['pre'][i] if i < 2 else (max(0, k('minc')-(C+f+ii)) if win else 0); C += f+ii+r
            if not win and i == 2: end = C
            L.append(dict(rev=rev, cg=c_, sell=sl, rd=rd, ga=ga, gr=gr, eb=eb, roy=roy, tax=tax, dn=dn, cx=cx, f=f, ii=ii, r=r, C=C, sb=sb, dose=dose[i]))
        out[fut] = L
    W, Fa = out['w'], out['f']; t28 = yrs(dt.date(2028, 12, 31)); d = lambda i: (1+w)**-(tmid(Y[i])-t28)
    last = W[19]; dec = k('dec')
    tail = (1+w)**-(tmid(2045)-t28+.5)*(1+dec)/(w-dec)
    s13 = max(0, k('s13_p')*k('s13_v')/(1+w)**5.5-k('s13_c')/(1+w)**2)
    O = sum((W[i]['f']-W[i]['sb'])*d(i) for i in range(3, 20))+max(0, last['f']+last['dn']-last['sb'])*tail+s13
    full = [sum(k('a_'+r)*net[r][i] for r in net) for i in R]; br, cb = [], 0
    for i in R: x = min(k('eib_r')*full[i], k('eib_cap')-cb) if Y[i] <= I.LAST_EIB else 0; cb += x; br.append(x)
    bf = [(full[i]*(1-k('b_v'))-cg[i]-br[i])*(1-k('tax_rate'))-(s['rd'][i] if i <= 5 else 0) for i in R]
    bv = max(0, sum(bf[i]*d(i) for i in range(3, 20))+max(0, bf[19])*tail+s13)        # worth to an owner with its own sales force
    fee = k('d2')/(1-k('d2')); fric = sum(W[i]['r']*fee*d(i) for i in range(3, 20)); r28 = W[2]['r']; net28 = W[2]['C']-r28
    alone = O+W[2]['C']-r28/(1-k('d2'))-fric; shut = max(0, net28-k('wu_c')); hand = net28; go = max(alone, hand)      # no buyer: keep it, or hand it over for nothing
    self_ = max(0, alone-net28); price = k('bp') or self_+k('b_sh')*max(0, bv-self_); buy = max(go, net28+price)                                # a buyer pays the worth alone plus a share of the gain
    fail = max(0, Fa[2]['C']-k('wu_c')); f28 = fail/(1+w)**(I.FAIL_DAYS/365); p = k('p_t'); win = max(f28, k('q_to')*buy+(1-k('q_to'))*go)
    sb = sum(W[i]['sb']/(1+w)**tmid(Y[i]) for i in range(3)); pre = W[1]['r']
    P27 = I.PRICE*k('px27')                    # one price in every case: nobody knows the case before the result
    N27 = I.N0+(pre/(P27*(1-k('d1'))) if pre else 0)
    def opt(E):                                   # options at the win price
        P = E/N27; (n1, k1), (n2, k2) = I.OPT
        if P <= k1: return P
        P = (E+n1*k1)/(N27+n1); return P if P <= k2 else (E+n1*k1+n2*k2)/(N27+n1+n2)
    w28o = opt(win); val = max(.01, (p*w28o+(1-p)*f28/N27)/(1+w)**t28-sb/N27)
    g31, g36 = yrs(dt.date(2031, 12, 31))-t28, yrs(dt.date(2036, 12, 31))-t28; q = k('q_to')
    tw = lambda g: q*opt(max(buy, f28))*(1+ZR)**g+(1-q)*opt(max(go, f28))*((1+w)**g if alone >= max(hand, f28) else (1+ZR)**g); p5, p10 = (p*tw(g)+(1-p)*fail/N27*(1+ZR)**(g-I.FAIL_DAYS/365) for g in (g31, g36))
    return dict(p5w=tw(g31), val=val, w_ps=w28o, p5=p5, p10=p10, alone=alone, O=O, win=win, w28=w28o, fail=fail, fail_ps=fail/N27, buy=buy, go=go, shut=shut, hand=hand, price=price, P27=P27, x27=P27*(1-k('d1')), N27=N27, fl=fl, net28=net28, W=W, F=Fa, s13=s13, tv=max(0, last['f']+last['dn']-last['sb'])*tail, bv=bv, net=net, r28=r28, need=sum(x['r'] for x in W[2:11]), fric=fric, wv=win/(1+w)**t28/N27)
AVG = ('p5w', 'val', 'w_ps', 'w28', 'p5', 'p10', 'fail_ps', 'wv', 'N27')
def case(si, S, K, w=None, us=None, mix=None):
    """One case: the path with a share sale before the result and the path without one, weighted by the same chance in every case."""
    q = K['p_s'][si]; a = path(si, S, K, w, us, mix); b = path(si, {**S, 'pre': {n: [0]*11 for n in I.CASES}}, K, w, us, mix)
    return {**a, **{k: q*a[k]+(1-q)*b[k] for k in AVG}, 'need': q*a['need']+(1-q)*b['need'], 'sale': a, 'none': b}
def run(chg=None, w=None, **k):
    S, K = base()
    if chg: chg(S, K)
    R = [case(i, S, K, w=(None if w is None else K['wacc'][i]+w), **k) for i in range(3)]; P = K['prob']
    return R, sum(p*r['val'] for p, r in zip(P, R)), K
def ranges(w=.0, chg=None, me=I.ODDS, big=I.BIG, **k):
    """Start-buying and buy-more ranges by the project rule for a company without a useful multiple (discount rate two points up and down)."""
    R, mid, K = run(chg, **k); lo, hi = run(chg, w=.02, **k)[1], run(chg, w=-.02, **k)[1]; P = K['prob']; y5 = yrs(dt.date(2031, 12, 31))*365/365.25
    pv = big/1.12**12; fv = [me*pv+(1-me)*x for x in (lo, mid, hi)]; p5 = me*pv*1.12**y5+(1-me)*sum(p*r['p5'] for p, r in zip(P, R)); top = min(fv[2], p5/(1+ZR)**y5)
    st = [min(fv[0], top*(1-MOS)), min(fv[1], top), top]; return dict(w=mid, lo=lo, hi=hi, fv=fv, p5=p5, start=st, more=[fv[0]*(1-MOS), fv[1]*(1-MOS), st[0]])
DAY = dt.date(2028, 7, 1)
def after(win, chg=None, runs=None):
    """My two buying ranges on 1 July 2028, right after the report. The result changes the odds of the cases and of the big idea."""
    t, t28, t31 = yrs(DAY), yrs(dt.date(2028, 12, 31)), yrs(dt.date(2031, 12, 31)); rr = {}
    for d in (.02, 0, -.02):
        L = runs(d) if runs else (lambda x: list(zip(x[2]['prob'], x[2]['p_t'], x[0])))(run(chg, w=d or None)); q = [a*(b if win else 1-b) for a, b, _ in L]; tot = sum(q); r = .12+d
        v = sum(x*(o['w28'] if win else o['fail_ps']/(1+r)**(I.FAIL_DAYS/365)) for x, (_, _, o) in zip(q, L))/tot/(1+r)**(t28-t); v5 = sum(x*(o['p5w'] if win else o['fail_ps']*(1+ZR)**(t31-t28-I.FAIL_DAYS/365)) for x, (_, _, o) in zip(q, L))/tot
        me = I.ODDS/sum(a*b for a, b, _ in L) if win else 0; big = I.BIG/1.12**(12-t); rr[d] = ((1-me)*v+me*big, (1-me)*v5+me*I.BIG/1.12**(12-t31), [x/tot for x in q][:3], me)
    top = min(rr[-.02][0], rr[0][1]/(1+ZR)**(t31-t)); st = [min(rr[.02][0], top*(1-MOS)), min(rr[0][0], top), top]
    return dict(start=st, more=[rr[.02][0]*(1-MOS), rr[0][0]*(1-MOS), st[0]], fv=[rr[x][0] for x in (.02, 0, -.02)], post=rr[0][2], me=rr[0][3])
def scale(ks, f):
    def g(S, K):
        for k in ks:
            if k in S: S[k] = {n: [x*f for x in v] for n, v in S[k].items()}
            else: K[k] = [x*f for x in K[k]]
    return g
def put(**kw):
    def g(S, K):
        for k, v in kw.items():
            if k in S: S[k] = {n: list(v) for n in I.CASES}
            else: K[k] = list(v) if isinstance(v, (list, tuple)) else [v]*3
    return g
def both(*fs):
    def g(S, K): [f(S, K) for f in fs]
    return g
PT, PX = ('pt_jp', 'pt_eu', 'pt_us'), ('px_jp', 'px_eu', 'px_us')
def delay(S, K):
    for k in PT+('us_fx', 'eu_fx', 'plant'): S[k] = {n: [0]+v[:-1] for n, v in S[k].items()}
    for k in ('rd', 'ga'): S[k] = {n: v[:4]+[v[3]]+v[4:-1] for n, v in S[k].items()}
def burn(f):
    def g(S, K):
        for k in ('rd', 'ga'): S[k] = {n: [v[0], v[1]*f, v[2]*f]+v[3:] for n, v in S[k].items()}
    return g
def company(S, K):      # the company's own sum: 10% of target patients at the Alofisel price, reached in 2036
    for r, n in (('jp', 12000), ('eu', 43000), ('us', 32000)): S['pt_'+r] = {c: [x/v[-1]*n for x in v] for c, v in S['pt_'+r].items()}
    put(px_jp=5.62, px_eu=54*I.EUR/1000, px_us=54*I.EUR/1000)(S, K)
E_, U_ = I.EUR/1000, I.USD/1000
TESTS = [('u', 'As modelled', None, {}), ('win', 'Fidelia wins for certain', put(p_t=1), {}), ('ok', 'Fidelia wins and all three regions approve, for certain', put(p_t=1, a_jp=1, a_eu=1, a_us=1), {}), ('lose', 'Fidelia fails for certain', put(p_t=0), {}),
  ('bio', 'Industry odds in every case: 57.1% for the trial, 90.9% for each approval', put(p_t=.571, a_jp=.909, a_eu=.909, a_us=.909), {}), ('rec', 'Only the record of blinded trials in this field: 33% in every case', put(p_t=1/3), {}), ('sub', 'The picked subgroup is right: 97% for the trial', put(p_t=.97), {}),
  ('alo', 'Alofisel prices: Y5.62M in Japan, EUR 54,000 in Europe and in the US', put(px_jp=5.62, px_eu=54*E_, px_us=54*E_), {}), ('sns', 'Nerve stimulator prices: Y1.71M in Japan, about EUR 12,700 in Europe, US$25,000 in the US', put(px_jp=1.71, px_eu=12.7*E_, px_us=25*U_), {}), ('px75', 'All prices 25% lower', scale(PX, .75), {}), ('px125', 'All prices 25% higher', scale(PX, 1.25), {}), ('maci', 'US price of US$70,000 in every case, the insurer median seen for MACI', put(px_us=70*U_), {}),
  ('pt50', 'Half as many patients', scale(PT, .5), {}), ('pt200', 'Twice as many patients', scale(PT, 2), {}), ('co', "The company's own sum: 10% of its target patients by 2036, at the Alofisel price", company, {}),
  ('bl15', 'Bull odds 15%, the 5 points go to base', lambda S, K: K.update(prob=(.35, .50, .15)), {}), ('bl25', 'Bull odds 25%, the 5 points come from bear', lambda S, K: K.update(prob=(.30, .45, .25)), {}), ('sc', 'A share sale before the result is certain', put(p_s=1), {}),
  ('cg15', 'Cells cost 50% more to make', scale(('cg_v',), 1.5), {}), ('cgj', "Cells cost what J-TEC's own-cell products seem to: Y1.28M a patient", put(cg_v=1.28), {}), ('kl10', 'Partners leave 10 points less of sales with Innovacell', lambda S, K: [K.update({k: [x-.1 for x in K[k]]}) for k in ('k_jp', 'k_eu', 'k_us')], {}), ('k10', 'Partners leave 10 points more of sales with Innovacell', lambda S, K: [K.update({k: [x+.1 for x in K[k]]}) for k in ('k_jp', 'k_eu', 'k_us')], {}), ('own', 'Innovacell sells alone in the US and Europe through service firms, as it plans', None, {'us': 1}),
  ('q0', 'No buyer after a win', put(q_to=0), {}), ('q1', 'A buyer for certain after a win, paying by worth', put(q_to=1), {}), ('sh31', 'The seller gets 31% of the gain, the average of all industries', put(b_sh=.31), {}), ('sh70', 'The seller gets 70% of the gain', put(b_sh=.70), {}), ('sh100', 'The seller gets all of the gain', put(b_sh=1), {}), ('qj', 'A buyer for certain at the J-TEC price, Y33.3B', put(q_to=1, bp=33300), {}), ('qo', 'A buyer for certain at the Oceana price, Y48.6B', put(q_to=1, bp=300*I.USD), {}), ('qt', 'A buyer for certain at the TiGenix price, Y90.1B', put(q_to=1, bp=520*I.EUR), {}),
  ('nora', 'No share sale before the result', put(p_s=0), {}), ('ramk', "The 2027 sale at today's price, with a 9% discount", put(px27=1, d1=.09), {}), ('ra25', 'The 2027 sale at a quarter of today\'s price', put(px27=.25), {}), ('b20', 'Spending in 2027 and 2028 is 20% higher', burn(1.2), {}), ('b-20', 'Spending in 2027 and 2028 is 20% lower', burn(.8), {}),
  ('late', 'Every launch one year later', delay, {}), ('eib0', 'No EIB royalty', put(eib_r=0), {}), ('eib12', 'EIB royalty rate twice as high', put(eib_r=.12), {}), ('fee0', 'No fee from the Japan partner in 2027', put(up_jp=0), {}), ('b26', 'Research from 2027 at the 2026 rate, Y2,155M a year until the report', lambda S, K: S.update(rd={n: [v[0], 2155, 2155]+v[3:] for n, v in S['rd'].items()}), {}), ('zf', 'After a failure nothing is paid out', put(wu_c=(9e9, 9e9, 9e9)), {}),
  ('fxu', 'Euro and dollar 10% stronger against the yen', lambda S, K: fx(S, K, 1.1), {}), ('fxd', 'Euro and dollar 10% weaker against the yen', lambda S, K: fx(S, K, .9), {}), ('w10', 'Discount rate 10%', None, {'w': -.02}), ('w14', 'Discount rate 14%', None, {'w': .02})]
def fx(S, K, f):
    scale(('px_eu', 'px_us', 'eib_cap', 'up_eu', 'm_eu', 'm_us', 'cg_v', 'bp'), f)(S, K); g = 1+(f-1)*.8       # about four fifths of spending is in euros
    for k in ('rd', 'ga', 'plant', 'us_fx', 'eu_fx', 'grant'): S[k] = {n: [x*g for x in v] for n, v in S[k].items()}
def solve(fn, target, lo, hi):
    if fn(hi) < target: return None
    for _ in range(50): m = (lo+hi)/2; lo, hi = (m, hi) if fn(m) < target else (lo, m)
    return hi
if __name__ == '__main__':
    R, W, K = run(); Z0 = ranges(); out = dict(tests=[(k, lab, [r['val'] for r in x[0]], x[1]) for k, lab, f, a in TESTS for x in [run(f, **a)]], zone=Z0)
    for n, r in zip(I.CASES, R): print(n, {a: (round(b, 1) if isinstance(b, (int, float)) else b) for a, b in r.items() if a not in ('W', 'F', 'net', 'sale', 'none')})
    print('weighted', W, {k: ([round(x) for x in v] if isinstance(v, list) else round(v)) for k, v in Z0.items()})
    for t in out['tests']: print(t[0].ljust(6), t[1][:75].ljust(76), [round(x) for x in t[2]], round(t[3]))
    top = lambda f: ranges(chg=f)['start'][2]; fl = {}
    def odds(x): return put(p_t=[min(1, a*x) for a in I.SCALARS['p_t']])
    def bull(x): r = (1-x)/.8; return put(prob=[.35*r, .45*r, x])
    for k, lab, f, hi in (('p', 'Odds that Fidelia wins, times mine (no odds above 100%)', odds, 2.7), ('px', 'Prices, times mine', lambda x: scale(PX, x), 12), ('pt', 'Patients, times mine', lambda x: scale(PT, x), 12), ('bull', 'Odds of my bull case', bull, 1), ('sh', 'Share of the gain that a buyer pays the seller (mine is 51%)', lambda x: put(b_sh=x), 1), ('q', 'Chance of a buyer after a win, in every case, paying by worth', lambda x: put(q_to=x), 1), ('bp', 'What a certain buyer pays after a win, Y billion', lambda x: put(q_to=1, bp=x*1000), 400)):
        fl[k] = (lab, solve(lambda x: top(f(x)), I.PRICE/1.25, 0, hi), solve(lambda x: top(f(x)), I.PRICE, 0, hi)); print(fl[k])
    out['flip'] = fl; out['bpfair'] = solve(lambda x: ranges(chg=put(q_to=1, bp=x*1000))['fv'][1], I.PRICE, 0, 400); print('certain buyer, fair value = price', out['bpfair'])
    out['after_win'], out['after_fail'] = after(True), after(False); print('after a win', out['after_win']); print('after a failure', out['after_fail'])
    out['tops'] = [(k, lab, after(True, f)['start'][2]) for k, lab, f, o in TESTS if not o and k in ('sc', 'nora', 'bl15', 'bl25', 'sh31', 'sh70', 'kl10', 'px75', 'px125', 'late', 'cg15', 'b26')]; print('top of the range after a win:', [(k, round(v)) for k, _, v in out['tops']])
    if 'write' in sys.argv: (Path(__file__).parent/'event.json').write_text(json.dumps(dict(what='The Fidelia report, the last large trial of its bowel leakage cells', when='expected in mid-2028, by the company', by='2028-08-31', chance=round(sum(a*b for a, b in zip(I.SCALARS['prob'], I.SCALARS['p_t'])), 2), win=[round(out['after_win']['start'][j]) for j in (0, 2)], lose=[round(out['after_fail']['start'][j]) for j in (0, 2)])))
    lo, hi = 0, 1
    if after(True, put(p_s=1))['start'][2] < I.PRICE <= after(True, put(p_s=0))['start'][2]:
        for _ in range(40): x = (lo+hi)/2; lo, hi = (x, hi) if after(True, put(p_s=x))['start'][2] >= I.PRICE else (lo, x)
        out['sale_be'] = lo; print('the top after a win equals the price at a sale chance of', round(lo, 3))
    fair = W*1.12**tmid(2027)/I.PRICE; print('2027 sale price: mine', I.PX27, 'my own weighted worth then', round(fair, 3)); assert abs(fair/I.PX27-1) < .1, 'set PX27 in inputs.py'
    # the day of the result: what the shares are worth then, and what the crowd must pay for today's price to be fair
    P = K['prob']; pw = sum(p*q for p, q in zip(P, K['p_t'])); out['pw'] = pw; out['win28'] = sum(p*q*r['w_ps'] for p, q, r in zip(P, K['p_t'], R))/pw; out['fail28'] = sum(p*(1-q)*r['fail_ps'] for p, q, r in zip(P, K['p_t'], R))/(1-pw)
    y = yrs(dt.date(2028, 12, 31)); out['jump'] = (I.PRICE*1.12**y-(1-pw)*out['fail28'])/pw; out['jump_bio'] = (I.PRICE*1.12**y-(1-.571)*out['fail28'])/.571; N = sum(p*r['N27'] for p, r in zip(P, R)); out['n27'] = N; out['jump_mv'] = out['jump']*N; out['jump_bio_mv'] = out['jump_bio']*N
    print({k: round(v, 3) for k, v in out.items() if isinstance(v, float)})
    if 'write' in sys.argv: Path(__file__).with_name('data').joinpath('processed', 'whatif.json').write_text(json.dumps(out, indent=1))
