"""Second calculation of the IMCR value in plain Python, separate from the workbook formulas. Also runs the what-if tests and writes data/processed/reruns.json.
model.py types those results into the WhatIf tab and checks that the unchanged run equals the workbook."""
import copy, datetime as dt, itertools, json, math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import inputs as I
CASES = I.CASES; VAL = dt.date(2026, 12, 24); PRICE = 29.08; NY = 20; Y = range(NY)
T = lambda y, m=12, d=31: (dt.date(y, m, d)-VAL).days/365
MID = lambda y: .5*(T(2026+y)+(0 if y == 0 else T(2025+y)))
def opt(v, N):     # value per share after options, share awards and the notes' right to convert
    return v*N/(N+sum(a*(1-c/v) for a, c in I.OPTS+[(I.CV['n'], I.CV['k'])] if v > c)) if v > 0 else 0
def case(n, ser=I.SERIES, sca=I.SCAL, P=None, mult=1, mix=None, c0=0, stop=0, lev=0):
    i = CASES.index(n); mix = mix or {}; s = {k: v[mix.get(k, i)] for k, v in sca.items()}; S = {k: v[CASES[mix.get(k, i)]] if isinstance(v, dict) else v for k, v in ser.items()}; w = s['wacc']; fr = lambda y: .25 if y == 0 else 1
    g = lambda k, y: S[k][min(y, 10)]; keep = [g('keep', y)*s['kd']**max(0, y-10) for y in Y]; keepb = [s['kd']**max(0, y-12) for y in Y]
    pill = [1-s['p_da']*s['pl']*g('pl_r', y) for y in Y]; us = [g('el_us', y)*g('sh_us', y)*g('tod', y)/12*pill[y]*fr(y) for y in Y]; eu = [g('el_eu', y)*g('sh_eu', y)*g('tod', y)/12*pill[y]*fr(y) for y in Y]
    left = 1-s['p_an']*s['an_c']; ku = [g('psk_us', y)*s['sk_us']*g('sk_r', y)*left*s['tsk']/12 for y in Y]; ke = [g('psk_eu', y)*s['sk_eu']*g('sk_r', y)*left*s['tsk']/12 for y in Y]
    ea = [s['nk']*sum(s.get('x_'+nm, 1)*p*pk[mix.get('early', i)]*min(1, max(0, (2026+y-l+1)/6)) for nm, (_, p, l, pk) in I.EARLY.items()) for y in Y]; nx = [s['nk']*s['newn']*I.NEW['p']*I.NEW['peak']*min(1, max(0, (2026+y-I.NEW['year']+1)/6)) for y in Y]; R, V = {}, {}
    for b in 'sf':
        cut = [1-(s['p_ap']*s['cut']*g('cut_r', y) if b == 's' else 0) for y in Y]; eye = [(us[y]*g('px_us', y)+eu[y]*g('px_eu', y)*cut[y]+(g('ot', y)))*keep[y] for y in Y]
        skin = [s['p_ap']*(ku[y]*g('px_us', y)+ke[y]*g('px_eu', y)*(1-s['cut']*g('cut_r', y)))*keep[y] if b == 's' else 0 for y in Y]
        pr = [s['p_pr'+b]*s['p_pa']*g('pr_s', y)*keepb[y] for y in Y]; usk = [s['p_ap']*ku[y]*g('px_us', y)*keep[y] if b == 's' else 0 for y in Y]; use_ = [us[y]*g('px_us', y)*keep[y] for y in Y]; gl = [s['gl']*g('gl_r', y)*(s['p_ap']*use_[y]+usk[y]) if b == 's' else 0 for y in Y]; at = [s['p_at']*g('at_s', y)*keep[y] for y in Y]; nw = [ea[y] if b == 's' else ea[y]*s['nf']+nx[y] for y in Y]
        C, ar, iv, rb, ap, nol, nu, q = I.C0+c0, I.AR0, I.INV0, I.REB0, I.AP0, s['nol0'], s['nol0'], []
        for y in Y:
            k = (eye[y]+skin[y])/(eye[10]+skin[10]) if y > 10 else 1; sale = eye[y]+skin[y]+pr[y]+at[y]
            rd = [g(x+b, y) for x in ('rc_', 'rt_')]+[g('rp', y), g('rn_'+b, y)]; rd = [s['kr']*k*rd[0], s['kr']*k*rd[1], k*rd[2], 0] if y > 10 else rd; sg = g('sg_'+b, y)*(s['ks']+(1-s['ks'])*k if y > 10 else 1); sb = g('sb_'+b, y)*k; one = g('on_f', y) if b == 'f' and y <= 10 else 0
            cg, vs = s['cg']*sale, s['vs']*(pr[y]+at[y]); cost = cg+vs+sg+sum(rd)+gl[y]+one; eb = sale+nw[y]-cost; ii = C*s['y_c']*fr(y); ie = I.CV['carry']*I.CV['coupon']*(fr(y) if y < 4 else 1/12 if y == 4 else 0)
            pbt = eb-sb-g('dep', y)+ii-ie; use = min(nol, s['nol_l']*max(0, pbt)); nol += max(0, -pbt)-use; tx = s['tx1'] if y < 10 else s['tx2']; tax = tx*(max(0, pbt)-use)
            pu = eb-sb-g('dep', y); uu = min(nu, s['nol_l']*max(0, pu)); nu += max(0, -pu)-uu; tu = tx*(max(0, pu)-uu)     # tax without interest, for the value
            x = (s['ar']*sale/fr(y), s['inv']*sale/fr(y), s['reb']*(eye[y]+skin[y])/fr(y), s['ap']*cost/fr(y)); dn = x[0]+x[1]-x[2]-x[3]-(ar+iv-rb-ap); ar, iv, rb, ap = x; cx = g('capex', y)
            op = eb-tax-dn-cx; rp = I.CV['carry'] if y == 4 else 0; r = max(0, s['minc']-(C+op+ii-ie-rp)); C += op+ii-ie-rp+r; fv = op+(0 if lev else tax-tu)-I.SBCV[y]*sb; fv = max(0, fv) if y > 10 else fv; fv += s['nt']*nw[y]*(1-tx) if y == NY-1 else 0
            q.append(dict(eye=eye[y], skin=skin[y], pr=pr[y], at=at[y], nw=nw[y], sale=sale, rd=sum(rd), sg=sg, cost=cost, eb=eb, sb=sb, pbt=pbt, tax=tax, dn=dn, op=op, r=r, C=C, rb=rb, fv=fv, pv=fv/(1+w)**MID(y)))
        near, far = sum(z['pv'] for z in q[:6]), sum(z['pv'] for z in q[6:]); mk = s['ms_'+b]*mult*q[5]['sale']/(1+w)**T(2031); fee = s['disc']/(1-s['disc'])*sum(z['r']/(1+w)**T(2026+y) for y, z in enumerate(q))
        v = I.C0+c0-I.CV['face']+near+.5*far+.5*mk-fee; sav = sum((s['b_g']*q[y]['sg']+s['b_r']*(g('rc_'+b, y)+g('rn_'+b, y)))*(1-s['tx1'])/(1+w)**MID(y) for y in range(2, 11)); up = (1+w)**T(2030); ps = lambda z: opt(max(0, z)/I.N0*up, I.N0)/up
        if b == 's': lic = sum((s['lr']*usk[y]-(gl[y]-s['gl']*g('gl_r', y)*usk[y] if s['lr'] else 0))*(1-(s['tx1'] if y < 10 else s['tx2']))/(1+w)**MID(y) for y in Y)/I.N0
        al, buy = ps(v), ps(v+s['b_h']*sav); floor = ps((q[1]['C']-I.CV['face']+s['ms_l']*mult*(1-s['fee_l'])*q[1]['sale'])/(1+w)**T(2027)) if s['ms_l'] else 0; V[b] = dict(floor=floor, near=near, far=far, mk=mk, v=v, sav=sav, al=al, buy=buy, val=s['q_'+b]*buy+(1-s['q_'+b])*al, dcf=ps(I.C0+c0-I.CV['face']+near+far-fee), mkt=ps(I.C0+c0-I.CV['face']+near+mk-fee)); R[b] = q
    P = s['p1'] if P is None else P; lose = max(V['f']['val'], V['f']['floor']); lose = stop*max(lose, runoff(n, ser, sca)[0])+(1-stop)*lose if stop else lose; win = max(V['s']['val'], lose+max(0, lic)); val = P*win+(1-P)*lose
    return dict(lic=lic, P=P, val=val, win=win, lose=lose, V=V, R=R, us=us, eu=eu, ku=ku, ke=ke, p5=val*(1+w)**T(2031), p10=val*(1+w)**T(2036), w=w)
def runoff(n, ser=I.SERIES, sca=I.SCAL, rb=15, cut=.75, close=60, NOL=None):
    """Kimmtrak alone: all research stops in mid-2027 except 15 a year of duties, selling and overhead cut by a quarter, 60 to close the rest. No multiple anywhere."""
    i = CASES.index(n); s = {k: v[i] for k, v in sca.items()}; S = {k: v[n] if isinstance(v, dict) else v for k, v in ser.items()}; g = lambda k, y: S[k][min(y, 10)]; o = case(n, ser, sca)['R']['f']; w = s['wacc']; nol = NOL or s['nol0']; v = I.C0-I.CV['face']; ap, reb, ar = I.AP0, I.REB0, I.AR0+I.INV0; rows = []
    for y in Y:
        fr = .25 if y == 0 else 1; e = o[y]['eye']; k = e/o[10]['eye'] if y > 10 else 1; h = 0 if y == 0 else .5 if y == 1 else 1; full = sum(g(x, y) for x in ('rc_f', 'rt_f', 'rp', 'rn_f')); rd = (1-h)*full+h*rb*k; sg = g('sg_f', y)*(1-(1-cut)*h)*(s['ks']+(1-s['ks'])*k if y > 10 else 1); sb = g('sb_f', y)*(1-.6*h)*k; cost = s['cg']*e+rd+sg+(close if y == 1 else 0)
        eb = e-cost; pbt = eb-sb-g('dep', y); use = min(nol, s['nol_l']*max(0, pbt)); nol += max(0, -pbt)-use; tax = (s['tx1'] if y < 10 else s['tx2'])*(max(0, pbt)-use); x = ((s['ar']+s['inv'])*e/fr, s['reb']*e/fr, s['ap']*cost/fr); dn = x[0]-x[1]-x[2]-(ar-reb-ap); ar, reb, ap = x
        f = eb-tax-dn-2*fr-I.SBCV[y]*sb; f = max(0, f) if y > 10 else f; v += f/(1+w)**MID(y); rows.append(f)
    up = (1+w)**T(2030); return opt(max(0, v)/I.N0*up, I.N0)/up, v, rows
def allc(change=None, key='val', **k):
    se, sc = copy.deepcopy(I.SERIES), copy.deepcopy(I.SCAL)
    if change: change(se, sc)
    o = [case(n, se, sc, **k)[key] for n in CASES]; return o+[sum(p*v for p, v in zip(sc['prob'], o))]
def sset(k, v): return lambda S, C: C.__setitem__(k, list(v) if isinstance(v, (list, tuple)) else [v]*3)
def smul(ks, f): return lambda S, C: [C.__setitem__(k, [x*f for x in C[k]]) for k in ks]
def mul(keys, f, frm=0):
    def h(S, C):
        for k in keys: S[k] = {n: [a*(f if y >= frm else 1) for y, a in enumerate(v)] for n, v in S[k].items()} if isinstance(S[k], dict) else [a*(f if y >= frm else 1) for y, a in enumerate(S[k])]
    return h
def trials(S, C, sg=-1):   # takes the two trials out of the cost lines and DUET out of the early drugs
    a = lambda k, pr, c: S.__setitem__(k, {n: [x+sg*pr*z for x, z in zip(v, c)] for n, v in S[k].items()}); a('rp', I.DUET_P, I.DUET); a('rn_s', I.OVA_S, I.OVA); a('rn_f', I.OVA_F, I.OVA); C['x_duet'] = [0]*3
def newp(S, C): S['rn_f'] = {n: [x-(z if n == 'Base' else 0) for x, z in zip(v, I.NEWP)] for n, v in S['rn_f'].items()}; C['newn'] = [0]*3
def back(keys):   # puts the draft's values back
    def h(S, C):
        for k in keys:
            if k[0] == '+': (trials if k == '+trials' else newp)(S, C)
            else: (S if k in S else C)[k] = copy.deepcopy(I.OLD[k])
    return h
def grow(k, d):
    def h(S, C): S[k] = {n: [a*(1+d)**y for y, a in enumerate(v)] for n, v in S[k].items()}
    return h
def allcase(ks, n):   # one group of inputs from one case, in all three cases
    def h(S, C):
        for k in ks:
            if k in S and isinstance(S[k], dict): S[k] = {c: S[k][n] for c in CASES}
            elif k in C: C[k] = [C[k][CASES.index(n)]]*3
    return h
def both(*f): return lambda S, C: [x(S, C) for x in f]
def late(S, C): S['sk_r'] = {n: [0]+v[:-1] for n, v in S['sk_r'].items()}
def flat27(S, C):   # research never cut after a failure: it follows the win line without the new Kimmtrak trials
    for a in ('rc_', 'rn_'): S[a+'f'] = copy.deepcopy(S[a+'s'])
    C['nf'] = [1]*3; C['newn'] = [0]*3
def nopr(S, C): S['rp'] = {n: v[:2]+[round(a+I.DUET_P*b, 3) for a, b in zip([25, 10]+[4]*7, I.DUET[2:])] for n, v in S['rp'].items()}; C['p_prs'] = C['p_prf'] = [0]*3
def noat(S, C): C['p_at'] = [0]*3; S['rt_s'] = mulr(S['rt_s'], ATC); S['rt_f'] = mulr(S['rt_f'], ATC)
ATC = [0, 9, 13, 13, 12, 11, 10, 8, 5, 3, 2]          # my estimate of ATOM inside the Kimmtrak trial line
def mulr(d, c): return {n: [max(0, a-b) for a, b in zip(v, c)] for n, v in d.items()}
def noearly(S, C):
    for k in ('rn_s', 'rn_f'): S[k] = {n: v[:2]+[12]+[0]*8 for n, v in S[k].items()}
    C.update({'x_'+k: [0]*3 for k in ('prame', 'piwil', 'auto', 'hiv')}); C['newn'] = [0]*3
def back1(keys): return lambda S, C: [(S if k in S else C).__setitem__(k, copy.deepcopy(I.REV1[k])) for k in keys]
FK = {'Bear': ([.82, .68], .78), 'Base': ([.82, .68], .80), 'Bull': ([.90, .78], .86)}
def fade(half=False):   # the second reviewer's faster fall after 2035
    def h(S, C):
        o = {n: S['keep'][n][9:] for n in CASES}; S['keep'] = {n: [1]*9+[(a+b)/2 if half else a for a, b in zip(FK[n][0], o[n])] for n in CASES}; C['kd'] = [(FK[n][1]+b)/2 if half else FK[n][1] for n, b in zip(CASES, C['kd'])]
    return h
RUNS = [('base', 'As modelled', None, {}), ('win', 'TEBE-AM wins, for certain (approval still 95%)', None, dict(P=1)), ('lose', 'TEBE-AM fails, for certain', None, dict(P=0)), ('p30', 'Chance TEBE-AM wins: 30%, the bear\'s number', sset('p1', .30), {}), ('p40', 'Chance TEBE-AM wins: 40%', sset('p1', .40), {}), ('p55', 'Chance TEBE-AM wins: 55%', sset('p1', .55), {}),
 ('pl0', 'IDEAYA\'s pills are refused', sset('p_da', 0), {}), ('pl30', 'The pills take 30% of Kimmtrak\'s eye melanoma patients, in every case', both(sset('p_da', 1), sset('pl', .30)), {}), ('pl50', 'The pills take half', both(sset('p_da', 1), sset('pl', .50)), {}), ('pxu', 'Net price grows one point a year faster everywhere', both(grow('px_us', .01), grow('px_eu', .01)), {}), ('pxd', 'Net price grows one point a year slower everywhere', both(grow('px_us', -.01), grow('px_eu', -.01)), {}),
 ('shu', 'Eye melanoma: 10% more patients', mul(('el_us', 'el_eu'), 1.1), {}), ('shd', 'Eye melanoma: 10% fewer patients', mul(('el_us', 'el_eu'), .9), {}), ('sku', 'Skin melanoma: one third more patients', smul(('sk_us', 'sk_eu'), 4/3), {}), ('skd', 'Skin melanoma: one third fewer patients', smul(('sk_us', 'sk_eu'), 2/3), {}), ('tsu', 'Skin melanoma: two months longer on the drug', lambda S, C: C.__setitem__('tsk', [x+2 for x in C['tsk']]), {}), ('late', 'Skin melanoma launch one year later', late, {}), ('cut0', 'No European price cut', sset('cut', 0), {}),
 ('pr0', 'PRISM is stopped at the end of 2027', nopr, {}), ('pr1', 'PRISM wins, for certain', both(sset('p_prs', 1), sset('p_prf', 1)), {}), ('at0', 'ATOM is stopped at the end of 2026', noat, {}), ('ne', 'All early drugs are stopped by early 2028', noearly, {}), ('nocut', 'After a failure the board does not cut staff or early drugs at all', flat27, {}), ('cutb', 'After a failure the board cuts as in my bull case, always', allcase(('rc_f', 'rt_f', 'rn_f', 'sg_f', 'sb_f', 'on_f', 'nf', 'newn'), 'Bull'), {}), ('cst', 'All running costs 10% higher from 2028', mul(('rc_s', 'rc_f', 'rt_s', 'rt_f', 'rp', 'rn_s', 'rn_f', 'sg_s', 'sg_f'), 1.1, 2), {}), ('csl', 'All running costs 10% lower from 2028', mul(('rc_s', 'rc_f', 'rt_s', 'rt_f', 'rp', 'rn_s', 'rn_f', 'sg_s', 'sg_f'), .9, 2), {}),
 ('sb0', 'Stock pay left out as a cost', mul(('sb_s', 'sb_f'), 0), {}), ('gl0', 'No Medicare price model', sset('gl', 0), {}), ('glb', 'The Medicare price model covers all patients after a win, to 2035', lambda S, C: (S.__setitem__('gl_r', {n: v[:3]+[1]*7+[0] for n, v in S['gl_r'].items()}), C.__setitem__('gl', [.20]*3)), {}), ('fl0', 'No lowest value and no licence: the board always goes on', both(sset('ms_l', 0), sset('lr', 0)), {}), ('du2', 'DUET-UVEAL and the ovarian trial cost twice as much', lambda S, C: (trials(S, C, 1), C.pop('x_duet')), {}), ('rec', 'After a failure base research falls as in the draft, 47% in four years', back(('+newp', 'nf')), {}), ('nol0', 'No tax losses at all', sset('nol0', 0), {}), ('tx', 'Tax at 25% from the start', sset('tx1', .25), {}), ('kph', 'Copies halve Kimmtrak in 2036 and take 30% a year after that', lambda S, C: (S.__setitem__('keep', {n: [1]*9+[.8, .5] for n in CASES}), C.__setitem__('kd', [.7]*3)), {}), ('kpl', 'No copies before 2041', lambda S, C: (S.__setitem__('keep', [1]*11), C.__setitem__('kd', [.95]*3)), {}),
 ('nob', 'No buyer, ever', both(sset('q_s', 0), sset('q_f', 0)), {}), ('buy', 'A buyer always comes, at the price in each case', both(sset('q_s', 1), sset('q_f', 1)), {}), ('cvm', 'The notes counted at their market value, 363.6, not at 402.5', None, dict(c0=38.9)), ('bad', 'Pills take 30% in every case, and after a failure the board does not cut', both(sset('p_da', 1), sset('pl', .30), flat27), {}), ('good', 'Skin melanoma: a third more patients, and the pills are refused', both(smul(('sk_us', 'sk_eu'), 4/3), sset('p_da', 0)), {}), ('prn', 'PRISM fails, for certain, and its cost is still paid', both(sset('p_prs', 0), sset('p_prf', 0)), {}), ('atn', 'ATOM fails, for certain, and its cost is still paid', sset('p_at', 0), {}), ('hv0', 'HIV brings nothing, cost still paid', sset('x_hiv', 0), {}), ('au0', 'Autoimmune brings nothing, cost still paid', sset('x_auto', 0), {}), ('pm0', 'PRAME drugs outside melanoma bring nothing, cost still paid', sset('x_prame', 0), {}), ('pw0', 'The bowel cancer drug brings nothing, cost still paid', sset('x_piwil', 0), {}), ('stop', 'After a failure the board stops all research at once and runs Kimmtrak for cash, for certain', None, dict(stop=1)), ('r9', 'Discount rate 9%', sset('wacc', .09), {}), ('r12', 'Discount rate 12%', sset('wacc', .12), {}), ('m30', 'Base multiples as in the draft, 3.0 and 2.3', both(sset('ms_s', [1.3, 3.0, 4.5]), sset('ms_f', [1.1, 2.3, 3.3])), {}), ('m26', 'Second reviewer\'s multiples, 2.6 and 1.9', both(sset('ms_s', [1.3, 2.6, 4.5]), sset('ms_f', [1.1, 1.9, 3.3])), {}), ('p43', 'Chance TEBE-AM wins: 43%, as after the first review', sset('p1', .43), {}), ('ca_o', 'Case odds with very large owners out of both lists, 18 / 61 / 21', sset('prob', [.18, .61, .21]), {}), ('ca_i', 'Case odds with very large owners in both lists, 35 / 48 / 17', sset('prob', [.35, .48, .17]), {}), ('ca_1', 'Case odds as after the first review, 31 / 53 / 16', sset('prob', [.31, .53, .16]), {}), ('ca_f', 'Case odds without Firdapse, 32 / 52 / 16', sset('prob', [.32, .52, .16]), {}), ('kpf', 'Sales fall faster after 2035: in base 18% in 2035, 32% in 2036, then 20% a year', fade(), {}), ('kpm', 'Half of that faster fall', fade(True), {}), ('n0', 'New programs after a failure: no cost and no value', newp, {}), ('nx0', 'New programs after a failure: cost, but no value', sset('newn', 0), {}), ('pr12', 'PRISM takes 12% of patients in base, as before', back1(('pr_s',)), {}), ('plr', 'Second reviewer\'s figures for the pills, 39 / 20 / 13', sset('pl', [.39, .20, .13]), {}), ('ml', 'Market multiples 25% lower', None, dict(mult=I.ZL)), ('mh', 'Market multiples 50% higher', None, dict(mult=I.ZH))]
F = I.FRONT; FP = F['rev']*F['margin']*F['mult']/F['shares']; W0 = I.SCAL['wacc'][1]; FPV = FP/(1+W0)**F['years']; Y5 = (dt.date(2031, 12, 31)-VAL).days/365.25
TIES = {'eye': ('el_us', 'el_eu', 'sh_us', 'sh_eu', 'tod', 'pl', 'ot'), 'price': ('px_us', 'px_eu', 'cut', 'keep', 'kd'), 'skin': ('psk_us', 'psk_eu', 'sk_r', 'sk_us', 'sk_eu', 'tsk', 'an_c', 'rc_s', 'rt_s', 'sg_s', 'sb_s', 'rn_s', 'gl_r'), 'later': ('pr_s', 'at_s', 'rp', 'early'), 'board': ('rc_f', 'rt_f', 'rn_f', 'sg_f', 'sb_f', 'on_f', 'nf', 'newn'), 'market': ('ms_s', 'ms_f', 'q_s', 'q_f')}
def strict_runs(change=None, **k):
    """Six groups that nothing ties together are drawn apart, each with the same case odds."""
    S, C = copy.deepcopy(I.SERIES), copy.deepcopy(I.SCAL)
    if change: change(S, C)
    used = {x for v in TIES.values() for x in v}; miss = [a for a, v in C.items() if len(set(v)) > 1 and a not in used and a != 'prob']+[a for a, v in S.items() if isinstance(v, dict) and a not in used and len({tuple(z) for z in v.values()}) > 1]; assert not miss, miss
    for ix in itertools.product(range(3), repeat=len(TIES)): yield math.prod(C['prob'][j] for j in ix), case('Base', S, C, mix={x: j for grp, j in zip(TIES.values(), ix) for x in grp}, **k)
def strict(**k):
    o = dict(val=0, p5=0, win=0, lose=0, L=[])
    for w, c in strict_runs(**k):
        for a in ('val', 'p5', 'win', 'lose'): o[a] += w*c[a]
        o['L'].append((c['win'], c['lose'], w))
    return o
def ranges(f, me=None, t0=0):
    """BuyZone rule. f(key, mult) = weighted value or weighted year-5 price, both seen from the day t0 years from today"""
    me = F['odds'] if me is None else me; gr = (1+W0)**t0; v = [me*FPV*gr+(1-me)*f('val', m)*gr for m in (I.ZL, 1, I.ZH)]; top = min(v[2], (me*FPV*(1+W0)**Y5+(1-me)*f('p5', 1))/1.07**(Y5-t0)); mid = min(v[1], top); lo = min(v[0], .75*top); return dict(start=[lo, mid, top], more=[.75*v[0] if .75*v[0] < lo else .75*lo, min(.75*v[1], lo), lo])
def rng(change=None, me=None, t0=0, mult=1, **a): return ranges(lambda k, m: allc(change, key=k, mult=m*mult, **a)[3], me, t0)
def sig(r, p=PRICE): a = r['start']; return 'Too dear' if p > 1.25*a[2] else 'Watch' if p > a[2] else 'Start buying' if p > a[0] else 'Buy more'
def solve(f, target, lo, hi):
    if (f(hi)-target)*(f(lo)-target) > 0: return None
    up = f(hi) > f(lo)
    for _ in range(50):
        m = (lo+hi)/2
        if (f(m) < target) == up: lo = m
        else: hi = m
    return (lo+hi)/2
def odds_half(L, frac=.5):  # chance that my value per share, seen on the day after the result, is under half of today's price
    return sum(w*(I.SCAL['p1'][1]*(a < frac*PRICE)+(1-I.SCAL['p1'][1])*(b < frac*PRICE)) for a, b, w in L)
if __name__ == '__main__':
    wt = lambda c=None, **a: allc(c, **a)[3]; out = {'runs': [[k, lab, [round(x, 4) for x in allc(c, **a)], *(lambda r: [r['start'], sig(r)])(rng(c, **a))] for k, lab, c, a in RUNS]}; D = (2027, 7, 1); t0 = T(*D)
    out['headline'] = rng(); out['idea1'] = rng(me=.01); out['win'] = rng(P=1, me=F['odds']*1.0, t0=t0); out['fail'] = rng(P=0, t0=t0); out['win0'], out['fail0'] = rng(P=1, me=0, t0=t0), rng(P=0, me=0, t0=t0)
    out['need'] = dict(p=solve(lambda x: wt(sset('p1', x)), PRICE, 0, 1), sk=solve(lambda x: wt(smul(('sk_us', 'sk_eu'), x)), PRICE, 0, 4))
    out['runoff'] = {n: runoff(n)[:2] for n in CASES}
    p0 = I.SCAL['prob']; prb = lambda x: (lambda S, C: C.__setitem__('prob', [p0[0]/(1-p0[2])*(1-x), p0[1]/(1-p0[2])*(1-x), x])); bear = lambda x: (lambda S, C: C.__setitem__('prob', [x, p0[1]/(1-p0[0])*(1-x), p0[2]/(1-p0[0])*(1-x)]))
    FL = [('p1', 'Chance TEBE-AM wins', I.SCAL['p1'][1], lambda x: rng(sset('p1', x)), 0, 1), ('bear', 'Odds of the bear case', p0[0], lambda x: rng(bear(x)), 0, 1), ('bull', 'Odds of the bull case', p0[2], lambda x: rng(prb(x)), 0, 1), ('pl', 'Eye melanoma patients lost to the pills, in every case', 'x', lambda x: rng(both(sset('p_da', 1), sset('pl', x))), 0, .95), ('sk', 'Skin melanoma patients, times mine', 1, lambda x: rng(smul(('sk_us', 'sk_eu'), x)), 0, 4), ('rf', 'All costs after a failure from 2028, times mine', 1, lambda x: rng(mul(('rc_f', 'rt_f', 'rn_f', 'sg_f', 'rp'), x, 2)), .3, 2.5), ('px', 'US and European net price, times mine', 1, lambda x: rng(mul(('px_us', 'px_eu'), x)), .3, 2.5), ('ms', 'Market multiples, times mine', 1, lambda x: ranges(lambda k, m: allc(key=k, mult=m*x)[3]), .05, 4)]
    out['flips'] = {k: dict(label=lab, now=now, **{z: solve(lambda x: f(x)['start'][j], PRICE/dv, lo, hi) for z, j, dv in (('dear', 2, 1.25), ('watch', 2, 1), ('more', 0, 1))}) for k, lab, now, f, lo, hi in FL}
    st = {m: strict(mult=m) for m in (I.ZL, 1, I.ZH)}; sr = ranges(lambda k, m: st[m][k]); out['strict'] = dict(w=st[1]['val'], half=odds_half(st[1]['L']), low3=sum(w*((1-I.SCAL['p1'][1])*(b < 20)+I.SCAL['p1'][1]*(a < 20)) for a, b, w in st[1]['L']), **sr); out['strict0'] = ranges(lambda k, m: st[m][k], me=0)
    w0 = wt(); undo = [[a, wt(back(ks))] for a, _, ks in I.CHANGED]; out['undo'] = undo; D_ = I.DRAFT; out['first'] = dict(w=D_['first'][0], start=[D_['first'][1], None, D_['first'][2]])
    allb = lambda S, C: [back(ks)(S, C) for _, _, ks in I.CHANGED]; out['draft_check'] = allc(allb)      # all changes undone must give the draft
    out['undo2'] = [[a, wt(back1(ks))] for a, ks in I.CHANGED2]; out['check2'] = allc(lambda S, C: [back1(ks)(S, C) for _, ks in I.CHANGED2]); step = []; done = []
    for a, ks in reversed(I.CHANGED2): done.append(ks); step.append([a, wt(lambda S, C: [back1(k)(S, C) for k in done])])
    out['step2'] = step      # changes taken away one after another, last first: adds up exactly
    out['g5'] = {n: {b: (case(n)['R'][b][5]['sale']) for b in 'sf'} for n in CASES}
    pc = [(case(n)['win'], case(n)['lose'], p) for n, p in zip(CASES, I.SCAL['prob'])]; out['half'] = odds_half(pc)
    Path(__file__).parent.joinpath('data/processed/reruns.json').write_text(json.dumps(out, indent=1))
    for k, lab, v, r, sg_ in out['runs']: print(f'{lab[:80]:82}', *[f'{x:7.2f}' for x in v], '|', *[f'{x:6.1f}' for x in r], sg_)
    for k in ('headline', 'idea1', 'win', 'win0', 'fail', 'fail0', 'need', 'runoff', 'strict', 'strict0', 'half', 'undo', 'draft_check', 'undo2', 'check2', 'step2', 'first'): print(k, out[k])
    for k, v in out['flips'].items(): print(k, v)
    print('FPV', FPV, 'p5', allc(key='p5'))
    if len(sys.argv) > 1:
        for n in CASES:
            o = case(n); print('\n', n, {k: round(v, 2) for k, v in o.items() if isinstance(v, float)}); [print('  ', b, {k: round(x, 1) for k, x in o['V'][b].items()}) for b in 'sf']; print('   us py', [round(x) for x in o['us'][:11]], 'skin us', [round(x) for x in o['ku'][:11]])
            for b in 'sf':
                for k in ('eye', 'skin', 'pr', 'at', 'nw', 'sale', 'rd', 'sg', 'eb', 'pbt', 'tax', 'dn', 'fv', 'C', 'r'): print('  ', b, k.ljust(5), [round(x[k]) for x in o['R'][b]])
