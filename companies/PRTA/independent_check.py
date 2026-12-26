"""Second calculation of the PRTA model in plain Python. Reads inputs.py only. Writes data/processed/reruns.json for the WhatIf tab.
Run before build.py after any change of input."""
import copy, datetime as dt, importlib.util, json, sys
from pathlib import Path
HERE = Path(__file__).parent
_s = importlib.util.spec_from_file_location('prta_inputs', HERE/'inputs.py'); X = importlib.util.module_from_spec(_s); _s.loader.exec_module(X)
PRICE = 7.49
yr = lambda d: (dt.date(*d)-dt.date(*X.T0)).days/365
T = {k: yr(v) for k, v in X.D.items()}; mid = lambda y: yr((y, 1, 1))+.5-T['res']          # middle of a year, in years after the results
YEARS = range(2031, 2046)

def shares(V, n):
    """Per share after options and share units (treasury method), counted once."""
    if V <= 0: return 0.0
    v = V/n; return V/(n+sum(o*(1-k/v) for _, o, k in X.OPTS if v > k))
def royalty(i, s):
    b, r = i['band'], i['rate']; return sum((r[j]-(r[j-1] if j else 0))*max(0, s-b[j]) for j in range(4))
def drug(i, k):
    """Yearly partner money for each launch size: list of (us, exus, royalty, lump sums, tax, net) by year."""
    p = i[k]; out = []
    for s in range(3):
        L = i.get('nol_'+k, 0); row = []; pu = px = 0
        for y in YEARS:
            on = p['y0'] <= y <= p['last']; us = p['pat']*p['sh'][s]*p['px']/1000*(1+p['pg'])**(y-2026)*p['ramp'][min(y-p['y0'], 6)] if on else 0; ex = us*p['xr']
            step = lambda tab, now, was: sum(a for t, a in p.get(tab, []) if now >= t > was)
            roy = 0 if k == 'cor' else royalty(i, us)+royalty(i, ex) if k == 'pra' else royalty(i, us+ex); lump = sum(a for z, a in p.get('appr', []) if z == y)+step('us', us, pu)+step('xus', ex, px)+step('ww', us+ex, pu+px)
            inc = roy+lump; use = min(L, inc); L -= use; tax = i['tax']*(inc-use); row.append((us, ex, roy, lump, tax, inc-tax)); pu, px = us, ex
        out.append(row)
    return out
pv = lambda row, w: sum(r[5]/(1+w)**mid(y) for y, r in zip(YEARS, row))
def cash(i):
    y, c = i['y_c'], i['cost']; c26 = i['cash0']*(1+y/4)-c[0]; c27 = c26*(1+y)-c[1]; c28 = c27*(1+y)-c[2]; cr = c28+.75*(c28*y-c[3]); c29 = c28*(1+y)-c[3]; own = i['p_own']*i['own']; c30 = (c29+own)*(1+y)-c[4]; cl = (c29+own)*(1+y/8)-c[4]/8
    return dict(c26=c26, c27=c27, c28=c28, cr=cr, c29=c29, c30=c30, own=own, cl=cl)
def value(i, w=None, detail=False):
    w = i['wacc'] if w is None else w; g = 1+w; wc = i.get('w_cash', w); gc = 1+wc; C = cash(i); N = lambda t: X.SHARES*(1+i['staff'])**t; o = X.odds(i); tr = T['res']; z = 1+i['zr']; T5, T10 = yr((2031, 12, 31)), yr((2036, 12, 31))
    V = {k: [0]+[pv(r, w) for r in drug(i, k)] for k in ('pra', 'cor')}; A = sum(a*pv(r, w) for a, r in zip(i['tau']['size'], drug(i, 'tau'))); tau = i['p_tau']*A/N(tr)/g**tr; F, K = i['fm'], i['cvr']; B = {k: [0]+[pv(r, i['fund_won']) for r in drug(i, k)] for k in ('pra', 'cor')}          # B: worth to a buyer once approved
    infl = lambda y: (1+i['infl'])**(y-2026); on = lambda y1: .25*i['cost'][3]/gc**.125+i['cost'][4]/gc**mid(2030)+sum(i['core']*infl(y)/gc**mid(y) for y in range(2031, y1+1))
    keep = 1-i['mv']; early = shares(i['pay']*keep*C['c27'], N(T['early_pay'])); stop = shares(i['pay']*keep*(C['cr']+C['own']), N(T['stop'])); late = shares(i['fm']*C['cl'], N(T['late'])) if 'hold' not in i else shares(i['pay_late']*keep*C['c30'], N(yr((2031, 3, 31)))); ends = []; NE = N(T['early_pay']); fd = i['fund']; fv = lambda k, od, sz: od*sum(a*pv(r, fd) for a, r in zip(sz, drug(i, k)))
    claims = (fv('pra', o['P'], i['pra']['size'])+fv('cor', o['C'], i['cor']['size'])+fv('tau', i['p_tau'], i['tau']['size']))/(1+fd)**(tr-T['early_pay']); sale = shares(i['pay']*keep*C['c27']+claims, NE)
    op = {'pra': [1-o['P']]+[o['P']*s for s in i['pra']['size']], 'cor': [1-o['C']]+[o['C']*s for s in i['cor']['size']]}
    for a in range(4):
        for b in range(4):
            q = op['pra'][a]*op['cor'][b]; S = V['pra'][a]+V['cor'][b]; last = i['pra']['last'] if a else i['last_cor']; case = 'Bull' if a else 'Base' if b else 'Bear'; tp = T['early_pay']
            if i.get('sure_sale'): ends.append((case, 'sale', a, b, q, sale/gc**tp, sale*z**(T5-tp), sale*z**(T10-tp))); continue
            v = shares(K*S, NE)/g**tr+K*tau; ends.append((case, 'early', a, b, q*i['q_early'], early/gc**tp+v, early*z**(T5-tp)+v*g**T5, early*z**(T10-tp)+v*g**T10))
            if S:
                W, Z = C['cr']+C['own'], B['pra'][a]+B['cor'][b]; won = shares(keep*W+Z, N(tr))/g**tr+tau; alone = shares(max(W+S-on(last), F*(W+Z)), N(tr))/g**tr+F*tau
                for nm, qq, v in (('bought', i['q_won'], won), ('go on', 1-i['q_won'], alone)): ends.append((case, nm, a, b, q*(1-i['q_early'])*qq, v, v*g**T5, v*g**T10))
            else:
                for nm, qq, d, t in (('stop', i['q_stop'], stop, T['stop']), ('spend', 1-i['q_stop'], late, T['late'])): u = K*tau if nm == 'stop' else F*tau if 'hold' in i else 0; t = yr((2031, 3, 31)) if nm == 'spend' and 'hold' in i else t; ends.append((case, nm, a, b, q*(1-i['q_early'])*qq, d/gc**t+u, d*z**(T5-t)+u*g**T5, d*z**(T10-t)+u*g**T10))
    P = [sum(e[4] for e in ends if e[0] == c) for c in X.CASES]; col = lambda j: [sum(e[4]*e[j] for e in ends if e[0] == c)/max(p, 1e-12) for c, p in zip(X.CASES, P)]; v = col(5); tot = sum(e[4]*e[5] for e in ends)
    if not detail: return v, tot, P
    return dict(v=v, tot=tot, P=P, ends=ends, V=V, B=B, A=A, tau=tau, C=C, early=early, sale=sale, claims=claims, stop=stop, late=late, p5=col(6), p10=col(7), on42=on(2042), on37=on(2037))
ID = X.IDEA; ID_PX = (ID['rev']*ID['margin']*ID['mult']+ID['net_cash'])/ID['shares']
idea = lambda i, t=0: ID_PX/(1+i['wacc'])**(ID['years']-t)          # worth t years from now if the big idea happens
def me(i):
    """Odds of the big idea. They move with the odds that the Parkinson's drug is approved, and vanish if the company is sold first."""
    return ID['odds']*X.odds(i)['P']/X.odds()['P']*(0 if i.get('sure_sale') else 1)
def fair(i, w=None): q = me(i); return q*idea(i)+(1-q)*value(i, w)[1]
def rng(i, q=None):
    """Start range, counting the big idea, as the BuyZone tab does. q=0 leaves it out."""
    q = me(i) if q is None else q; Y = yr((2031, 12, 31)); at = lambda w: q*idea(i)+(1-q)*value(i, w)[1]; lo, hi = at(i['wacc']+.02), at(i['wacc']-.02); d = value(i, detail=True); p5 = q*idea(i, Y)+(1-q)*sum(a*b for a, b in zip(d['P'], d['p5'])); top = min(hi, p5/1.07**Y); return min(lo, .75*top), top
def ch(**k):
    i = copy.deepcopy(X.I)
    for a, b in k.items():
        if '__' in a: x, y = a.split('__'); i[x][y] = b
        else: i[a] = b
    return i
def after(win):
    """Value and ranges on the day PARAISO reports, for a company still on its own. The big idea is left out. After a win the filing can still fail. The heart result is not known yet."""
    r = {}; f = X.I['f_pra']; t = T['res']; av = lambda E, j: sum(e[4]*e[j] for e in E)/sum(e[4] for e in E)
    for dw in (.02, 0, -.02):
        d = value(X.I, X.I['wacc']+dw, True); g = 1+X.I['wacc']+dw; L = [e for e in d['ends'] if e[1] != 'early']; U, Z = [e for e in L if e[2]], [e for e in L if not e[2]]; no = av(Z, 5); r[dw] = ((f*av(U, 5)+(1-f)*no) if win else no)*g**t
        if dw == 0: n5 = av(Z, 6); p5 = f*av(U, 6)+(1-f)*n5 if win else n5
    Y = yr((2031, 12, 31)); top = min(r[-.02], p5/1.07**(Y-t)); low = min(r[.02], .75*top); return dict(low=round(low, 2), mid=round(r[0], 2), top=round(top, 2), more=round(.75*r[.02], 2))
def early_news(t=1.5, **k):
    """The same in the middle of 2028 (t = 1.5 years) or 2027 (0.5), after a result moves the odds. The big idea is left out."""
    i = ch(**k); g = 1.11**t; lo, hi = rng(i, 0); m = value(i)[1]; return dict(low=round(lo*g, 2), mid=round(m*g, 2), top=round(hi*g, 2))
def tie():
    """Ties the two ranges of the result day to today's value, big idea left out."""
    t = T['res']; g = 1.11**t; w, l = after(True)['mid'], after(False)['mid']; p = X.I['p_pra']; E = [e for e in value(X.I, detail=True)['ends'] if e[1] == 'early']; e = sum(x[4]*x[5] for x in E)/sum(x[4] for x in E); back = (p*w+(1-p)*l)/g
    return dict(years=t, day=p*w+(1-p)*l, back=back, early=e, total=(1-X.I['q_early'])*back+X.I['q_early']*e)
def mix():
    """Eight judged inputs drawn apart: low, mine, high, at odds of 25/50/25."""
    import itertools
    L = [('p_pra', (.20, .32, .40)), ('p_cor', (.20, .38, .55)), ('q_early', (0, .20, .50)), ('pay', (.60, .71, .90)), ('p_tau', (.02, .061, .123)), ('size', ([.60, .30, .10], None, [.25, .40, .35])), ('k', (.8, 1, 1.2)), ('rate', ([.07, .10, .13, .16], None, [.09, .14, .17, .19]))]; W = (.25, .5, .25); out = []
    for z in itertools.product(range(3), repeat=8):
        i = copy.deepcopy(X.I); q = 1
        for (k, v), j in zip(L, z):
            q *= W[j]
            if k == 'size':
                if v[j]: i['pra']['size'] = v[j]
            elif k == 'k': i['cost'] = [14.6]+[c*v[j] for c in i['cost'][1:]]; i['core'] *= v[j]
            elif v[j] is not None: i[k] = v[j]
        out.append((fast(i, z), q))
    out.sort(); cum = lambda p: next(a for (a, _), c in zip(out, itertools.accumulate(b for _, b in out)) if c >= p); return dict(mean=sum(a*b for a, b in out), lo10=cum(.1), hi90=cum(.9), above=sum(b for a, b in out if a > PRICE))
_c = {}
_drug = drug
def drug(i, k):
    key = (k, str(i[k]), str(i['rate']), i['tax'], i.get('nol_'+k)); _c[key] = _c.get(key) or _drug(i, k); return _c[key]
fast = lambda i, z: value(i)[1]
def solve(f, lo, hi, target=PRICE):
    a = f(lo) > target
    if (f(hi) > target) == a: return None
    for _ in range(60):
        m = (lo+hi)/2
        if (f(m) > target) == a: lo = m
        else: hi = m
    return m
def parts(i):
    """Sum of the parts, one share today. Each line is the change when that thing is switched on."""
    j = copy.deepcopy(i); j.update(q_won=0, cvr=1, p_tau=0, p_own=0, cost=[0]*5, core=0, pay=1, fm=1, mv=0, staff=0, w_cash=i['y_c'])
    z = lambda q: value(dict(q, p_pra=0, p_cor=0))[1]; v = z(j); out = [('Cash today, all of it', i['cash0']/X.SHARES)]; add = lambda lab, new: (out.append((lab, new-tot())), None); tot = lambda: sum(x for _, x in out)
    add('Share units already promised to staff, and rounding of interest', v)
    for lab, up in (('Running the company to the end of 2030', dict(cost=i['cost'])), ('Closing costs, and shares trading below cash after a failure', dict(pay=i['pay'], fm=i['fm'])), ('Tax and cost of moving US cash', dict(mv=i['mv'])), ('New awards to staff', dict(staff=i['staff'])), ('Waiting: cash earns 3.3%, I ask 11%', dict(w_cash=i['wacc'])), ('Chance that an own drug finds a partner', dict(p_own=i['p_own'])), ('Bristol: tau drug', dict(p_tau=i['p_tau']))): j.update(up); add(lab, z(j))
    j2 = dict(j, p_cor=i['p_cor'], p_pra=0); add('Novo: sales milestones, heart drug', value(j2)[1]); add('Roche: royalty and milestones, Parkinson\'s drug', value(j)[1]); j.update(core=i['core'], cvr=i['cvr']); add('Yearly cost after a win, and the part of a claim that a buyer of the shell keeps', value(j)[1]); add('Chance that the whole company is bought after a win', value(i)[1]); return out
def rp():
    """Royalty Pharma's price for a 3% to 4% royalty on cliramitug, turned into odds, and the same buyer's view of Prothena's claims. All at the return that a buyer asks before the results."""
    ramp = [.10, .30, .50, .70, .85, 1.0]; f = lambda peak, w: sum(.035*peak*ramp[min(y-2029, 5)]/(1+w)**(yr((y, 1, 1))+.5+.42) for y in range(2029, 2043)); w = X.I['fund']; d = value(X.I, w, True); b = value(X.I, X.I['fund_won'], True); g = (1+w)**T['res']; o = X.odds(); av = lambda k: sum(a*b for a, b in zip(X.I[k]['size'], d['V'][k][1:]))/g
    return dict(pv3=f(3000, w), pv4=f(4000, w), pv5=f(5000, w), odds4=250/(f(4000, w)-175/(1+w)**2), odds4b=250/f(4000, w), odds4_10=250/f(4000, .10), odds4_15=250/f(4000, .15), pra=o['P']*av('pra'), cor=o['C']*av('cor'), pra_day=sum(x*y for x, y in zip(X.I['pra']['size'], b['V']['pra'][1:])), cor_day=sum(x*y for x, y in zip(X.I['cor']['size'], b['V']['cor'][1:])))
if __name__ == '__main__':
    I = X.I; runs = [('base', 'As modelled', I)]; add = lambda k, lab, **a: runs.append((k, lab, ch(**a))); big, mid_, sml = [0, 0, 1], [0, 1, 0], [1, 0, 0]
    add('w9', 'Discount rate 9%', wacc=.09); add('w13', 'Discount rate 13%', wacc=.13); add('wc', 'Cash and running costs discounted at 5%, partner claims at 11%', w_cash=.05)
    add('p0', "Parkinson's trial: no chance", p_pra=0); add('p20', "Parkinson's trial 20%: low end of the honest range", p_pra=.20); add('p24', "Parkinson's trial 24%: only the record after a missed phase 2", p_pra=.235); add('p40', "Parkinson's trial 40%: high end of the honest range", p_pra=.40); add('p46', "Parkinson's trial 46%: all brain drugs from phase 3, filing certain", p_pra=.46, f_pra=1); add('p57', "Parkinson's trial 57%: as if phase 2 had been a clear win", p_pra=.567); add('p100', "Parkinson's trial certain to win", p_pra=1.0)
    add('c0', 'Heart trial: no chance', p_cor=0); add('c20', 'Heart trial 20%: only the record of drugs that clear deposits', p_cor=.20); add('c55', 'Heart trial 55%: all heart drugs', p_cor=.552); add('c80', 'Heart trial 80%: the record in this disease', p_cor=.80); add('c100', 'Heart trial certain to win', p_cor=1.0)
    add('t0', 'Tau drug: no chance', p_tau=0); add('t12', 'Tau drug 12.3%: all brain drugs from phase 2', p_tau=.123); add('ow0', 'Own drugs: no partner', p_own=0); add('ow50', 'Own drugs: 50% chance of a partner', p_own=.5)
    add('e0', 'Board never stops early', q_early=0, q_stop=0); add('e1', 'Board surely pays out by mid-2028 and holders keep 85% of the claims', q_early=1.0); add('es', 'Whole company surely sold by mid-2028, buyer asks 12.5%', sure_sale=1); add('es10', 'The same, buyer asks 10%', sure_sale=1, fund=.10); add('es15', 'The same, buyer asks 15%', sure_sale=1, fund=.15); add('qw0', 'After a win nobody buys the company', q_won=0); add('qw50', 'After a win the company is bought half the time', q_won=.5); add('qw100', 'After a win the company is always bought', q_won=1.0); add('fw8', 'A buyer of an approved claim asks 8%', fund_won=.08); add('fw12', 'A buyer of an approved claim asks 12%', fund_won=.12); add('cv100', 'If the board stops, holders keep all of the claims', cvr=1.0); add('e27', 'Board: 27% before the results, 27% after', q_early=.27, q_stop=.27); add('s1', 'Board surely stops after a double failure', q_stop=1.0); add('hold', 'After a double failure holders wait until 2031 for the last payout, as in the first run', hold=1); add('fm50', 'After a double failure the shares fetch 50% of cash, not 77%', fm=.5); add('fm100', 'After a double failure the shares fetch all of the cash', fm=1.0); add('pay90', 'Holders get 90% of the cash when the board stops', pay=.90); add('best', 'Board stops at the end of 2027 and holders get 95%', q_early=1.0, pay=.95); add('bests', 'Whole company surely sold by mid-2028, holders get 95% of the cash', sure_sale=1, pay=.95)
    add('c10', 'Running costs a fifth lower from 2027', cost=[14.6]+[.8*c for c in I['cost'][1:]], core=38.4); add('c12', 'Running costs a fifth higher from 2027', cost=[14.6]+[1.2*c for c in I['cost'][1:]], core=57.6); add('lean', 'Own research stops now: $18m a year in all from 2027', cost=[14.6, 25, 18, 18, 18], core=18, p_own=0); add('co40', 'Cost after a win $40m a year', core=40); add('co25', 'Cost after a win $25m a year, as before the review', core=25); add('mv0', 'Moving US cash costs nothing', mv=0); add('mv15', 'Moving US cash costs 15%', mv=.13); add('mv30', 'Moving US cash costs 30%', mv=.26)
    add('sm', "Every approved drug sells little (Parkinson's $0.3bn, heart $0.6bn a year)", pra__size=sml, cor__size=sml, tau__size=sml); add('rog', "Parkinson's drug sells what Roche shows, if approved", pra__size=big); add('bigall', 'Every approved drug sells like the largest', pra__size=big, cor__size=big, tau__size=big); add('kis', 'Kisunla counted as a large launch', pra__size=[5/12, 3/12, 4/12]); add('s8', 'Launch sizes as before the review: 3, 4, 1 of 8', pra__size=[3/8, 4/8, 1/8]); add('m13', "Parkinson's middle launch reaches 13% of patients, as in the first run", pra__sh=[.04, .13, .33]); add('px20', "Parkinson's price $20,000 a year", pra__px=20.0); add('px45', "Parkinson's price $45,000 a year", pra__px=45.0)
    add('rlo', 'Royalty steps 7%, 10%, 13%, 16%', rate=[.07, .10, .13, .16]); add('rhi', 'Royalty steps 9%, 14%, 17%, 19%', rate=[.09, .14, .17, .19]); add('rcut', 'Royalties cut by a fifth for payments to others', rate=[x*.8 for x in I['rate']]); add('a0', 'Roche approval payments: 60% of mine', pra__appr=[(y, a*.6) for y, a in I['pra']['appr']]); add('a1', 'Roche pays the full $285m by first sale', pra__appr=[(2031, 150), (2032, 135)])
    add('n_lo', 'Novo steps start at half my sales levels', cor__ww=[(a/2, b) for a, b in I['cor']['ww']]); add('n_hi', 'Novo steps start at double my sales levels', cor__ww=[(a*2, b) for a, b in I['cor']['ww']]); add('n_back', 'Novo pays mostly for the top steps', cor__ww=[(500, 30), (1000, 70), (2000, 180), (3000, 300), (5000, 500)]); add('late', 'Sales start a year later', pra__y0=2032, cor__y0=2032, pra__appr=[(2032, 120), (2033, 105)]); add('l36', "Parkinson's royalties end in 2036", pra__last=2036); add('nol0', 'Irish losses cannot be used', nol_pra=0, nol_cor=0); add('st0', 'No new staff awards', staff=0); add('l36c', "Parkinson's royalties end in 2036 and are cut by a fifth", pra__last=2036, rate=[x*.8 for x in I['rate']])
    add('good', "Four together: Parkinson's 40%, heart 55%, board stops 40%, costs a fifth lower", p_pra=.40, p_cor=.552, q_early=.4, q_stop=.4, cost=[14.6]+[.8*c for c in I['cost'][1:]], core=38.4); add('bad', "Four together: Parkinson's 20%, heart 20%, board never stops, costs a fifth higher", p_pra=.20, p_cor=.20, q_early=0, q_stop=0, cost=[14.6]+[1.2*c for c in I['cost'][1:]], core=57.6)
    out = []
    for k, lab, i in runs: v, tot, P = value(i); lo, top = rng(i); out.append((k, lab, [round(x, 4) for x in (*v, tot, lo, min(max(fair(i), lo), top), top)]+[round(x, 5) for x in P]+[round(rng(i, 0)[1], 4)]))
    f = lambda **k: value(ch(**k))[1]; top = lambda **k: rng(ch(**k), 0)[1]; w = lambda **k: 1.25*top(**k)
    need = dict(p_pra=solve(lambda x: f(p_pra=x), .05, 1), p_cor=solve(lambda x: f(p_cor=x), .05, 1), both=solve(lambda x: f(p_pra=min(1, .32*x), p_cor=min(1, .38*x)), .5, 3.6), top_pra=solve(lambda x: top(p_pra=x), .05, 1), top_cor=solve(lambda x: top(p_cor=x), .05, 1), w_pra=solve(lambda x: w(p_pra=x), .05, 1), w_cor=solve(lambda x: w(p_cor=x), .05, 1), sales=solve(lambda x: f(pra__px=30*x), .3, 20), top_sales=solve(lambda x: top(pra__px=30*x), .3, 20), w_sales=solve(lambda x: w(pra__px=30*x), .3, 20))
    d = value(I, detail=True); E = d['ends']; bear = [e for e in E if e[0] == 'Bear']
    mk = dict(dbl=sum(e[4] for e in E if e[5] >= 2*PRICE), up=sum(e[4] for e in E if e[5] > PRICE), half=sum(e[4] for e in E if e[5] < PRICE/2))
    noidea = [round(x, 3) for x in rng(I, 0)]; res = dict(noidea=noidea, tie={k: round(v, 4) for k, v in tie().items()}, runs=out, need={k: (None if v is None else round(v, 4)) for k, v in need.items()}, after=dict(win=after(True), lose=after(False), cli_win=early_news(p_cor=.60), cli_lose=early_news(p_cor=.233), both_win=early_news(p_pra=.51, p_cor=.60), aml_win=early_news(p_pra=.51), aml_lose=early_news(p_pra=.257), tau_win=early_news(.5, p_tau=.20), tau_lose=early_news(.5, p_tau=0)), parts=[(a, round(b, 4)) for a, b in parts(I)], rp={k: round(v, 4) for k, v in rp().items()}, mk={k: round(v, 4) for k, v in mk.items()}, stop27=round(d['early'], 3), sale=round(d['sale'], 3), saleclaims=round(d['claims'], 2), mix={k: round(v, 4) for k, v in mix().items()})
    (HERE/'data/processed/reruns.json').write_text(json.dumps(res, indent=1))
    for k, lab, v in out: print(f'{lab[:80]:81}', *[f'{x:7.2f}' for x in v[:7]], f'{v[10]:7.2f}', 'START' if PRICE <= v[10] else 'watch' if PRICE <= 1.25*v[10] else '')
    print(res['noidea'], res['tie'], res['need'], res['after'], res['rp'], res['mk'], res['sale'], res['mix'], sep='\n'); s = 0
    for a, b in res['parts']: s += b; print(f'{a:66}{b:8.3f}{s:8.3f}')
    if '-v' in sys.argv:
        print({k: v for k, v in d.items() if k not in ('ends',)}); [print(e[0], e[1], e[2], e[3], *[round(x, 3) for x in e[4:]]) for e in E]
        for k in ('pra', 'cor', 'tau'):
            for s, r in enumerate(drug(I, k)): print(k, s, [tuple(round(z) for z in x) for x in r])
