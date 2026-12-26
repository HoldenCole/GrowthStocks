"""Reruns every formula of the JOBY model with one change at a time, the price path and the multiples solved again each time, and writes data/processed/reruns.json for the WhatIf tab. Run it, then rebuild."""
import sys, json, datetime as dt; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict')]
from evaluator import *
sys.path.insert(0, str(Path(__file__).resolve().parent)); import path as PATH
def main():
    s = Workbook('JOBY'); s.cases(); x = lambda k: s.row(k, 2)[0]; g0 = lambda k: s.scalars[k][0]; s.m_stop = max((x('cash')+g0('br_bl')*x('rev_bl')+g0('br_rs')*x('rs_r')+g0('br_ip')-g0('br_cl')-x('debt')+g0('other_claims'))/x('sh'), g0('br_min')); G = {k: s.m.wb['Inputs'][v.split('!')[1].replace('$', '')].value for k, v in s.meta['G'].items() if k in ('zl', 'zh', 'zr', 'mos')}; fr = s.pub['frontier']; c3 = np.arange(3); MI = json.loads((PATH.P/'multiple_inputs.json').read_text())['cases']
    def case(ch, odds=None, me=None, mult=True, flat_sbc=False, bear=None, bear5=None, rec=None, day=None, **kw):
        sc, sr = s.pick({}, c3); sc = {k: v.copy() for k, v in sc.items()}; sr = {k: np.array(v, float) for k, v in sr.items()}
        for k, f in ch.items(): d = sc if k in sc else sr; d[k] = np.asarray(f(d[k].copy()) if callable(f) else np.broadcast_to(np.asarray(f, float), d[k].shape), float)
        sr['eq_raise'] = sr['toy']+sr['atm']; PATH.solve(s, sc, sr, mult, 1e-4, **kw)
        with np.errstate(**QUIET):
            v = np.array(s.value('val'), float); net = s.row('cash', 5)-s.row('debt', 5)+sc['other_claims']; pv5 = s.value('pvexit'); p5 = np.array(s.value('p5'), float); at = lambda x: np.maximum(.01, (x*s.value('e5')+net)/s.row('sh', 5))/(1+sc['wacc'])**s.value('y5')
            if bear is not None: v[0] = bear
            if bear5 is not None: p5[0] = bear5
            V = [v+sc['w_exit']*(at(x)-pv5) for x in (G['zl'], 1, G['zh'])]
            if rec is not None: p5 = np.array(rec)*s.price; v = p5/(1+sc['wacc'])**s.value('y5'); z = s.pub['zone']['w']; V = [v*z[0]/z[1], v, v*z[2]/z[1]]
        q = s.odds if odds is None else np.array(odds); q = q/q.sum(); me = fr['me'] if me is None else me; w = sc['wacc'][1]; pv = fr['px']/(1+w)**fr['yr']; y = float(s.value('y5')[0]); fair = [me*pv+(1-me)*float(x@q) for x in V]; px5 = me*pv*(1+w)**y+(1-me)*float(p5@q); top = min(fair[2], px5/(1+G['zr'])**y); low = min(fair[0], top*(1-G['mos']))
        if day is not None:                       # the range in the money of the end of that forecast year: each case's own cash, debt and shares then, and only the cash flows after it
            t = (dt.date(2026+day, 12, 31)-dt.date.fromisoformat(s.pub['date'])).days/365; g = (1+w)**t; yl = y-t
            with np.errstate(**QUIET):
                ev = (sum(s.row('pv', k) for k in range(day+1, s.ny))+s.value('pvtv'))*g; dcf = np.maximum(.01, (ev+s.row('cash', day)-s.row('debt', day)+sc['other_claims'])/s.row('sh', day)); late = lambda x: at(x)*(1+sc['wacc'])**s.value('y5')/(1+w)**yl; VT = [sc['w_dcf']*dcf+sc['w_exit']*late(x)+sc['w_cust']*s.value('cust')*g for x in (G['zl'], 1, G['zh'])]
            v = VT[1]; pvT = fr['px']/(1+w)**(fr['yr']-t); fair = [me*pvT+(1-me)*float(x@q) for x in VT]; top = min(fair[2], (me*pvT*(1+w)**yl+(1-me)*float(p5@q))/(1+G['zr'])**yl); low = min(fair[0], top*(1-G['mos']))
        return dict(p5w=float(p5@q), sh5=np.array(s.row('sh', 5), float), net5=np.array(net, float), e5=np.array(s.value('e5'), float), rev31=[round(float(x)) for x in s.row('rev', 5)], shares31=[round(float(x)) for x in s.row('sh', 5)], p5=[round(float(x), 2) for x in p5], cases=[round(float(x), 2) for x in v], weighted=round(float(v@q), 2), fair=round(fair[1], 2), start=[round(float(low), 2), round(float(top), 2)])
    def on(js, f, a=1):
        def g(v):
            for j in np.atleast_1d(js): v[a:, j] = f(v[a:, j])
            return v
        return g
    al = lambda f, a=1: on([0, 1, 2], f, a)
    def shift(js):
        def g(v):
            for j in np.atleast_1d(js): v[1:, j] = v[:-1, j]
            return v
        return g
    def add(y, x):
        def g(v): v[y] = v[y]+np.asarray(x, float); return v
        return g
    zero = lambda v: v*0; late = {k: shift([0, 1, 2]) for k in ('c_in', 'own_p', 'sold_p', 'fl_d', 'pax', 'ac_c', 'fac')}
    nodeal = dict(rs_r=zero, oneoff=add(0, [-450]*3))
    A = s.odds; U = lambda b: [A[0]-(b-A[2]), A[1], b]
    b5 = .4*float(s.m_stop)+.6*s.scalars['br_fl'][0]
    T = [('now', 'Model as it stands', {}, {}),
      ('bear1', 'Bear case certain', {}, dict(odds=(1, 0, 0), me=0.)), ('base1', 'Base case certain', {}, dict(odds=(0, 1, 0), me=0.)), ('bull1', 'Bull case certain', {}, dict(odds=(0, 0, 1), me=0.)), ('noidea', 'Without the big idea', {}, dict(me=0.)),
      ('o_list1', 'Odds from new aircraft makers alone: 57%, 26% and 17%', {}, dict(odds=(.57, .26, .17))), ('o_list2', 'Odds from listed hardware makers alone: 65%, 18% and 18%', {}, dict(odds=(.647, .1765, .1765))), ('o_list3', 'Odds from all loss-makers alone: 33%, 47% and 20%', {}, dict(odds=(.33, .47, .20))),
      ('cert1', 'Certificate a year later in every case, spending goes on', dict(late, rd=lambda v: np.vstack([v[:2], np.maximum(v[2], v[1]*.8)[None], v[2:-1]])), {}), ('never0', 'The certificate is sure to come (odds shared by base and bull)', {}, dict(odds=(.312, .30+.208*.30/.48, .18+.208*.18/.48))),
      ('vol-', 'A third fewer aircraft', dict(own_p=al(lambda x: x*2/3), sold_p=al(lambda x: x*2/3)), {}), ('vol+', 'A third more aircraft', dict(own_p=al(lambda x: x*4/3), sold_p=al(lambda x: x*4/3)), {}),
      ('bull20', 'The bull case with 20% more aircraft', dict(own_p=on(2, lambda x: x*1.2), sold_p=on(2, lambda x: x*1.2)), {}), ('fare-', 'Fares a quarter lower', dict(fare=al(lambda x: x*.75)), {}), ('fare+', 'Fares at the $195 Blade seat', dict(fare=al(lambda x: x*0+195)), {}), ('util', 'Aircraft fly 36 times a day by 2031, as in the 2021 plan', dict(fl_d=al(lambda x: x*0+36, 5)), {}),
      ('cost+', 'Each aircraft costs $1M more to build', dict(ac_c=al(lambda x: x+1)), {}), ('cost-', 'Each aircraft costs $1M less to build', dict(ac_c=al(lambda x: np.maximum(x-1, 1.3))), {}), ('price-', 'Aircraft sell for $1M less', dict(ac_p=al(lambda x: x-1)), {}),
      ('spend+', 'Development and overhead 20% higher', dict(rd=al(lambda x: x*1.2), sg=al(lambda x: x*1.2)), {}), ('spend-', 'Development and overhead 20% lower', dict(rd=al(lambda x: x*.8), sg=al(lambda x: x*.8)), {}),
      ('nodeal', 'Without the purchase of Resonant', nodeal, {}), ('rs+', 'Resonant grows 25% a year to 2031 in every case', dict(rs_r=lambda v: np.vstack([v[:1]]+[np.full((1, 3), 140*1.25**(y-1) if y <= 5 else 140*1.25**4*1.08**(y-5)) for y in range(1, 11)])), {}),
      ('bl0', 'New York closes the heliports to Blade in 2028 (sales halve)', dict(bl_n=al(lambda x: x*.5, 2)), {}), ('toy0', 'Toyota never pays the next $250M', dict(toy=zero), {}), ('award1', 'Aerosonic award stands in full', dict(aero=116.9), {}), ('award0', 'No award is paid', dict(aero=0.), {}),
      ('ban', 'An order on the probe or an import ban costs six months ($400M in 2028)', dict(oneoff=add(2, [400]*3)), {}), ('flat', 'New shares for cash all sell at today\'s price, no discount', {}, dict(flat=True, cut=1.)),
      ('x_lo', 'Buyers in 2031 pay a quarter less', {}, dict(scale=.75)), ('x_hi', 'Buyers in 2031 pay twice as much', {}, dict(scale=2.)), ('x_peer', 'My own named peers set the multiple: 1.2, 1.7 and 4.3 times sales', dict(exit_s5=np.array([MI[n]['own_peer_multiple_for_the_test'] for n in CASES])), dict(mult=False)), ('x_cap', 'Buyers in 2031 pay 12 times sales in base and bull, the most the rule allows', dict(exit_s5=np.array([1.67, 12, 12])), dict(mult=False)),
      ('bearrec', 'Bear case as good as the record if Resonant\'s sales are counted (0.41 of today\'s price after five years)', {}, dict(bear=.41*s.price/1.12**5, bear5=.41*s.price)), ('rec', 'All three cases do as well as past loss-makers of this size (0.35, 1.38 and 4.01 times today\'s price in five years)', {}, dict(rec=[.351, 1.376, 4.006])), ('bear5', 'Bear price in 2031 counted as in the bear method, not at one cent', {}, dict(bear5=b5)), ('r10', 'Discount rate 10%', dict(wacc=.10), {}), ('r14', 'Discount rate 14%', dict(wacc=.14), {})]
    lab = lambda r: 'Start buying or better' if s.price <= r['start'][1]+.005 else 'Watch' if s.price <= 1.25*r['start'][1] else 'Avoid'; out = []
    for k, l, ch, kw in T: r = case(ch, **kw); r['signal'] = lab(r); [r.pop(z) for z in ('p5w', 'sh5', 'net5', 'e5')]; out.append(dict(key=k, label=l, **r)); print(f"{k:8s} {r['cases']} w {r['weighted']} fair {r['fair']} start {r['start']} {r['signal'][:5]} p5 {r['p5']} sh {r['shares31']} rev {r['rev31']}")
    now = out[0]; assert abs(now['start'][1]-s.pub['zone']['start'][2]) < .03 and abs(now['start'][0]-s.pub['zone']['start'][0]) < .03, 'published range not reproduced'
    B = [(round(float(b), 3), lab(case({}, odds=[(1-b)*A[0]/(A[0]+A[1]), (1-b)*A[1]/(A[0]+A[1]), b]))) for b in np.arange(.18, .9, .01)]; first = lambda L, *n: next((b for b, l in L if l in n), None); bw, bs = first(B, 'Watch', 'Start buying or better'), first(B, 'Start buying or better'); print('bull odds for Watch', bw, 'Start', bs)
    X = [(round(float(x), 2), lab(case({}, scale=x))) for x in np.arange(1, 4.1, .1)]; print('multiples for Watch', first(X, 'Watch', 'Start buying or better'), 'Start', first(X, 'Start buying or better'))
    assert fr['pv'] >= s.pub['V']['p10']['Bull']/(1+s.scalars['wacc'][1])**10-.005, ('the big idea is worth less than the bull case in 2036', fr['pv'], s.pub['V']['p10']['Bull'])
    vol = [(round(float(f), 2), case(dict(own_p=al(lambda x: x*f), sold_p=al(lambda x: x*f)))) for f in np.arange(.6, 1.01, .05)]; need = [(f, r['cases'][2], r['rev31'][2]) for f, r in vol]; print('bull worth by share of its aircraft', need)
    EV = {}; L_ = {'pilots': (1, (.25, .75, 1.)), 'certificate': (2, (0., .85, 1.))}
    for k, (day, l) in L_.items():
        o = A*np.array(l); c = float(o.sum()); w, x = o/c, (A-o)/(1-c); R3 = lambda z: [round(float(i), 3) for i in z]
        a, b, n, t0 = case({}, odds=w, day=day, bear5=b5), case({}, odds=x, me=0., day=day, bear5=b5), case({}, odds=w, me=0., day=day, bear5=b5), case({}, odds=w, bear5=b5); po = case({}, bear5=b5, odds=w, me=fr['me']/(fr['me']+(1-fr['me'])*c), day=day)
        EV[k] = dict(chance=round(c, 2), day=f'31 December {2026+day}', win=a['start'], lose=b['start'], win_noidea=n['start'], win_today_money=t0['start'], win_idea_all_odds=po['start'], win_cases=a['cases'], win_w=a['weighted'], lose_w=b['weighted'], win_odds=R3(w), lose_odds=R3(x), win_signal=lab(a), win_signal_noidea=lab(n)); print(k, EV[k])
        for lab2, d2 in (('valued a year later', day+1),): z = case({}, odds=w, day=d2, bear5=b5); EV[k]['later'] = z['start']; print('   ', lab2, z['start'])
    o = A*np.array([0, .35, 1.]); z = case({}, odds=o/o.sum(), day=2); EV['certificate']['by_end_2028'] = dict(chance=round(float(o.sum()), 2), win=z['start']); print('certificate by the end of 2028 only', EV['certificate']['by_end_2028'])
    o0 = A*np.array([0, .85, 1.]); o1 = np.array([.56, .26, .18])*np.array([0, .85, 1.]); TT = {k: (ch, kw) for k, l, ch, kw in T}; FL = {}
    for k in ('now', 'vol-', 'vol+', 'bull20', 'cost+', 'cost-', 'spend+', 'fare-', 'nodeal', 'x_lo', 'x_peer', 'ban', 'award1', 'toy0', 'r10', 'r14'):
        ch, kw = TT[k]; z, n = case(ch, odds=o0/o0.sum(), day=2, **kw), case(ch, odds=o0/o0.sum(), me=0., day=2, **kw); FL[k] = dict(win=z['start'], noidea=n['start']); print('certificate win range with', k, z['start'], 'no idea', n['start'])
    z, n = case({}, odds=o1/o1.sum(), day=2), case({}, odds=o1/o1.sum(), me=0., day=2); FL['oldodds'] = dict(win=z['start'], noidea=n['start']); print('old odds', FL['oldodds'])
    EV['certificate']['flips'] = FL
    # gap to the record: weighted 2031 price over today's price, one Joby fact taken away after another
    fl = s.scalars['br_fl'][0]; q = s.price; wr = lambda p, o: float(np.array(p)@np.array(o)/np.sum(o)/q); cum = []
    base = case({}, bear5=b5); cum.append(('My cases', wr(base['p5'], A)))
    nl = dict(aero=0., oneoff=lambda v: v*0+np.array([[0, 0, 0]]*3+[[40, 0, 0]]+[[0, 0, 0]]*7)); a = case(nl, bear5=b5); cum.append(('No award, court or claim cost', wr(a['p5'], A)))
    sure = np.array([.312, .30+.208*.30/.48, .18+.208*.18/.48]); a5 = a['p5'].copy(); a5[0] = fl; cum.append(('And the certificate is sure to come', wr(a5, sure)))
    b = np.maximum((a['e5']+a['net5'])/(1.3*s.pub['shares']), .01); b[0] = max(b[0], fl); cum.append(('And shares grow only 1.3 times, as at past companies', wr(b, sure)))
    print('GAP', cum, 'case prices with 1.3x shares', b)
    # the record of all loss-makers of this size in place of my cases
    C = json.loads((PATH.P/'similar_counts.json').read_text()); rec = C['mean3']*s.price/1.12**5; print('record of all loss-makers, worth today', round(rec, 2))
    (PATH.P/'reruns.json').write_text(json.dumps(dict(gap=cum, bear5=round(b5, 2), stop28=round(float(s.m_stop), 3), rows=out, bull_watch=bw, bull_start=bs, mult_watch=first(X, 'Watch', 'Start buying or better'), mult_start=first(X, 'Start buying or better'), events=EV, record_value=round(rec, 2), bull_volume=need), indent=1))
big_stack(main)
