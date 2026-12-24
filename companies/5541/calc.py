"""Second calculation of the 5541 sum of the parts, in plain Python, independent of the workbook formulas. Used by whatif.py. Reads inputs.py only."""
from datetime import date
import inputs as I
YS = list(range(I.Y0, I.YN+1))
def pick(i, ch=None):
    ch = ch or {}; g = lambda v: v[i] if isinstance(v, (list, tuple)) else v
    s = {k: g(v[3]) for k, v in I.S.items()}; y = {k: list((v[3], v[4] or v[3], v[5] or v[3])[i]) for k, v in I.Y.items()}; o = dict(I.OTH)
    for k, f in ch.items():
        d = s if k in s else y if k in y else o; d[k] = f(d[k], i) if callable(f) else g(f)
    return s, y, o
def ext(k, v, infl):
    v = list(v); g = 1+infl if k in ('lme', 'r_gas') else 1
    while len(v) < len(YS): v.append(v[-1]*g)
    return v
def run(i, ch=None, dw=0, sy=None, pe=None):
    s, y, o = sy or pick(i, ch); y = {k: ext(k, v, s['infl']) for k, v in y.items()}; val = date(2026, 12, 24); r = s['wacc']+dw
    T = [max(0, (date(2026, 12, 30)-val).days/365)]+[(date(a-1, 9, 29)-val).days/365 for a in YS[1:]]; D = [1/(1+r)**t for t in T]
    lr = 26.0-2.5; rs, ts, tl = 37.0*s['resx']-2.6, 76.3*s['resx']-4.6, 47.2-4.8; out = dict(np=[], div=[], n1=[], n2=[])
    for j, a in enumerate(YS):
        c = a-1
        if j == 0: out['np'].append(y['div0'][0]); out['div'].append(y['div0'][0]); continue
        ix = (1+s['pinf'])**(c-2025); P = y['lme'][j]; px = P*y['ratio'][j]; pl = P*s['lratio']; fr = 1 if c == 2027 else 1/3 if c == 2028 else 0
        q = min(s['sap_rt'], max(0, rs)); rs -= q; l = s['lim_rt']*fr
        n1 = max(0, (1-s['mtax'])*((q*px+l*pl+(2+7*fr)*(q > 0))*s['php']*(1-s['roy_rt'])-ix*(q*s['cs_rt']+l*s['cl'])))
        q = min(s['sap_tg'], max(0, ts)); ts -= q; l = min(s['lim_tg'], max(0, tl)); tl -= l
        n2 = max(0, (1-s['mtax'])*((q*px*s['prem']+l*pl+8*(l > 0))*s['php']*(1-s['roy_tg'])-ix*(q*s['cs_tg']+l*s['cl'])))*(s['ren'] if c > 2034 else 1)
        sh = (.36*n1+.335*n2)*s['fx']/s['php']; out['np'].append(sh); out['div'].append(sh*s['pay']); out['n1'].append(n1); out['n2'].append(n2)
    pvm = sum(a*b for a, b in zip(out['div'], D))*(1-s['wht']); ix = [(1+s['infl'])**j for j in range(len(YS))]; fx = [157.94 if j == 0 else s['fx'] for j in range(len(YS))]; half = [.5]+[1]*(len(YS)-1)
    con = [(s['real']*y['lme'][j]-(y['lme'][j]*y['ratio'][j]+s['frt']*ix[j])*s['wmt'])*fx[j]/1e6-(s['othv']-s['sav']*y['w_sav'][j])*ix[j] for j in range(len(YS))]
    sm = [con[j]*y['vol'][j]-(s['fixp']+s['ga'])*half[j]*ix[j] for j in range(len(YS))]; cx = [s['capc']*half[j] for j in range(len(YS))]
    tr = lambda a: .3136*(.5 if a <= 2041 else 1); lean = lambda j, a: s['lean']*ix[j] if out['div'][j]*(1-s['wht']) > s['lean']*ix[j] else 0
    def shut(a, y0):
        j = a-I.Y0; return s['clo']*ix[j]*{0: .5, 1: .3, 2: .2}.get(a-y0, 0)+s['wcl']*o['inv']*(a == y0)-s['land']*o['land']*(a == y0+2)
    A, B, PA, PB = [], [], [], []; S0 = s['yd']+2; E = S0+s['nl']; own = s['refit']*(1-s['share'])
    for j, a in enumerate(YS):
        g0 = y['g_oth'][j]; go = g0 if a < s['yc'] else max(0, g0)
        pa = go+(sm[j] if a < s['yc'] else -lean(j, a)-shut(a, s['yc'])); PA.append(pa); A.append(pa-tr(a)*max(0, pa)-(cx[j] if a < s['yc'] else 0))
        go = g0 if a < E else max(0, g0)
        if a < S0: pb = go+sm[j]; k = cx[j]+(own/2*ix[j] if a >= s['yd'] else 0); rec = 0
        elif a < E: pb = go+s['fee']*s['nv']*s['fx']*s['mk']/(1+s['mk'])-s['ga']*ix[j]*(1-s['absb']); k = 500*ix[j]; rec = own*s['rec']/5 if a < S0+5 else 0
        else: pb = go-lean(j, a)-shut(a, E); k = rec = 0
        PB.append(pb+rec); B.append(pb-tr(a)*max(0, pb)-k+rec)
    pv = lambda q: sum(a*b for a, b in zip(q, D)); va, vb = pv(A), pv(B); pe = (s['pn'] if vb > va else 0) if pe is None else pe
    # working capital, as on the case sheets to FY37: it follows nickel sales, and the fee and small lines need little
    ns = [sum(w*(y['vol'][j]*s['real']*y['lme'][j]*fx[j]/1e6 if a < end else 0) for w, end in ((pe, S0), (1-pe, s['yc']))) for j, a in enumerate(YS)]; wc = 0; dn = []
    ot = [y['r_gas'][j]+y['r_oth'][j]+pe*((s['fee']*s['nv']*s['fx'] if S0 <= a < E else 0)+(own*s['rec']/5 if S0 <= a < min(E, S0+5) else 0)) for j, a in enumerate(YS)]; last = 3300+6952+1720-999-512
    for j in range(11):
        n = 1.02*ns[j]+.05*ot[j]
        if j == 0: n *= (5449+ns[0]+ot[0])/(ns[0]+ot[0])
        dn.append(n-last); wc += (last-n)*D[j]; last = n
    oth = o['sowa']*s['sowa']+o['amita']+o['nac']+o['mir']*s['mir']+o['small']*.5
    p = dict(cash=o['cash']-o['interim']-o['minor'], mines=pvm*(1-s['disc']), oth=oth, smel=va, nod=pe*(vb-va), wc=wc)
    out.update(parts=p, pvm=pvm, va=va, vb=vb, pe=pe, A=A, B=B, con=con, sm=sm, eq=sum(p.values()), ps=max(.01, sum(p.values())/I.PRICE_SH), wc=wc)
    # five-year share price: cash carried on the statements, plus the value at March 2032 of everything later
    F = [pe*b+(1-pe)*a for a, b in zip(A, B)]; cash, eq, core = 18073.0, 62410.0, 6999.0; nodcap = []; paid = []
    for j in range(6):
        a = YS[j]; ws = pe*(a < S0)+(1-pe)*(a < s['yc']); sell = s['sell']*(a == s['yc']); gone = s['sell']*(a >= s['yc']); sow = y['sowa_p'][j]*(1-gone)
        dep = 156 if j == 0 else 330*ws+(core*(1-pe) if a == s['yc'] else 0); dn5 = sum(nodcap[-5:])/5; cxc = pe*(s['capc']*half[j] if a < S0 else 500*ix[j] if a < E else 0)+(1-pe)*(cx[j] if a < s['yc'] else 0); rf = pe*(own/2*ix[j] if s['yd'] <= a < S0 else 0)
        div = 1131 if j == 0 else min(s['doe']*eq, max(0, cash-s['floor'])); it = .009*cash*half[j]; wh = out['div'][j]*s['wht']; op = pe*PB[j]+(1-pe)*PA[j]; tj = pe*tr(a)*max(0, PB[j]-(own*s['rec']/5 if S0 <= a < min(E, S0+5) else 0))+(1-pe)*tr(a)*max(0, PA[j])
        cash += F[j]-dn[j]+out['div'][j]-wh+.5*sow+it+sell*oth-div; eq += op-dep-dn5+it+out['np'][j]+sow-wh-tj-div; core += cxc-dep; nodcap.append(rf); paid.append(div)
    nv = oth*(1-s['sell']*(2032 >= s['yc']))+sum((F[j]+out['div'][j]*(1-s['wht'])*(1-s['disc']))/(1+r)**(YS[j]-2032-.5) for j in range(6, len(YS)))
    out.update(cash5=cash, eq5=eq, p5=max(.01, (nv+cash-o['minor'])/I.PRICE_SH), dps=sum(paid[1:])/5/I.PRICE_SH, burn=-sum(F[:3])/2.5); return out
YR5 = (date(2032, 3, 31)-date(2026, 12, 24)).days/365.25
def ranges(sy, odds, me=None):
    """Published rule (dividends not counted; topd shows the top if they were): value, low and high ends, five-year price, start range. sy: list of (inputs, weight)."""
    import copy; W = dict(v=0, lo=0, hi=0, p5=0, dv=0); cases = []
    for sy_, w in zip(sy, odds):
        b = run(0, sy=sy_); cases.append(b['ps'])
        for k, dw, dd in (('lo', .02, .10), ('hi', -.02, -.10)):
            q = copy.deepcopy(sy_); q[0]['disc'] += dd; x = run(0, sy=q, dw=dw, pe=b['pe']); W[k] += w*max(.01, x['ps']+(b['wc']-x['wc'])/I.PRICE_SH)
        W['v'] += w*b['ps']; W['p5'] += w*b['p5']; W['dv'] += w*b['dps']
    me = FR['me'] if me is None else me; pv = FR['px']/1.10**FR['yr']; r0 = sy[len(sy)//2][0]['wacc']; pv = FR['px']/(1+r0)**FR['yr']
    f = {k: me*pv+(1-me)*W[k] for k in ('lo', 'v', 'hi')}; px5 = me*pv*(1+r0)**YR5+(1-me)*W['p5']; top = min(f['hi'], px5/1.07**YR5); topd = min(f['hi'], (px5+YR5*W['dv'])/1.07**YR5); lo = min(f['lo'], top*.75)
    return dict(cases=cases, weighted=W['v'], fair=f['v'], start=[lo, top], topd=topd, more=[lo*.75, lo], p5=W['p5'], dv=W['dv'], px5=px5)
FR = dict(px=(94800*.13*10+134000)/17.4, yr=10.27, me=.02)
if __name__ == '__main__':
    pr = I.S['prob'][3]; w = 0
    for i in range(3): o = run(i); w += pr[i]*o['ps']; print({k: round(v) for k, v in o['parts'].items()}, 'va', round(o['va']), 'vb', round(o['vb']), 'pvm', round(o['pvm']), 'ps', round(o['ps'], 1), 'raw', round(o['eq']/I.PRICE_SH)); print('  div', [round(x) for x in o['div'][:13]], '\n  A', [round(x) for x in o['A'][:10]], '\n  B', [round(x) for x in o['B'][:12]])
    print('weighted', round(w, 1))
