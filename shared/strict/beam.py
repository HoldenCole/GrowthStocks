"""Strict value for Beam (BEAM). Inputs that nothing ties together are drawn apart, not all from the same case.
A plain Python copy of the drug-by-drug value, fast enough for 3 x 6,561 mixes. Inputs come from model.py. The formulas are a second version of the workbook's, so the
script first checks itself: the three published values, then 3,000 random mixes against the workbook's own formulas.
Run: python3 shared/strict/beam.py [--tests]     --tests frees or ties one group at a time and writes nothing."""
import sys; sys.dont_write_bytecode = True
from evaluator import *
import itertools
WHY = 'BEAM-302 price, approval, patient pool and rivals, risto-cel market, price and approval, and the two small drugs are drawn apart, not all from the same case.'
RATES = (.11, .09, .13)                                     # my rate, then the two ends of the published range
# Each block is drawn on its own with the case odds. Fields are model.py keys without the drug name in front. Company costs and all else follow the case.
BLOCKS = {
 'price of BEAM-302': {'aat': {'yrs', 'dsc'}},                                       # a pricing decision; insurers' limits do not depend on trial results
 'approval of BEAM-302': {'aat': {'p2', 'p3', 'launch', 'p3c', 'post', 'gy'}},       # odds, date and trial cost belong together: a hard FDA moves all of them
 'patients for BEAM-302': {'aat': {'pool'}},                                         # a fact about the disease
 'rivals of BEAM-302': {'aat': {'s0', 's1', 'sn'}},                                  # other companies' trials
 'risto-cel market': {'ris': {'pool', 'new', 'r1', 'n', 's0', 's1', 'sn', 'exus', 'fix', 'fy', 'fd'}},      # clinic capacity sets the uptake, the share and the selling cost
 'risto-cel price': {'ris': {'px', 'cogs'}},
 'approval of risto-cel': {'ris': {'p3', 'launch', 'p3c', 'gy'}},
 'small drugs': None}                                                                # every field of gsd and pku
DRUGS = ('aat', 'ris', 'gsd', 'pku'); Y = np.arange(2026, 2051)


class Beam:
    def __init__(s, w):
        s.w = w; s.SC = w.scalars; s.SR = w.series; s.Q = w.odds; s.v0 = dt.date.fromisoformat(w.c['price_date']); G = s.G = lambda k: s.SC[k][1]
        BLOCKS['small drugs'] = {k: {f[len(k)+1:] for f in s.SC if f.startswith(k+'_')} for k in ('gsd', 'pku')}
        s.T = np.array([0 if y == 2026 else (dt.date(y, 7, 1)-s.v0).days/365 for y in Y]); s.PI = (1+G('infl'))**(Y-2026); H = w.c['hist']['Q']; h = H[max(H)]; s.cash, s.debt = h['cash'], h['debt']
        s.aug = next(g[3] for g in w.c['globals'] if g[0] == 'aug'); sh = w.c['shares']; s.basic = sum(x[1] for x in sh['basic'])+sum(n for _, n, k, *_ in sh['options'] if k == 0); s.opt = sorted((k, n) for _, n, k, *_ in sh['options'] if k > 0)
        yr = G('rsu_y'); s.award = np.array([G('rsu_c')*(min(yr, j+.25)-min(yr, max(0, j-.75)))/yr for j in range(25)])     # cost of units already in the share count
        base = lambda k: s.SR[k][1][0]; s.nwc0 = base('ap_pct')+base('ocl_pct')-G('lease_c')-base('oca_pct')
        s.pct = s.ext(np.array(s.SR['ar_pct'][1])+np.array(s.SR['inv_pct'][1]), 0); s.pct[11:] = s.pct[10]; s.col = [s.company(i) for i in range(3)]
    @staticmethod
    def ext(v, g, zero=False): return np.array(list(v)+[0 if zero else v[-1]*(1+g)**(k+1) for k in range(14)])       # ten forecast years, then to 2050
    def company(s, i):
        t = s.SC['t_oh'][i]; e = s.ext; r = lambda k: s.SR[k][i]
        return dict(sup=e(r('sup_d'), t), res=e(r('res_d'), 0, True), gna=e(r('gna_d'), t), sbc=e(r('sbc_pct'), t), cap=e(r('capex_core_d'), t), lic=e(r('lic_d'), s.SC['t_lic'][i]), pmul=s.SC['pmul'][i], oc=s.SC['other_claims'][i])

    def drug(s, k, ix):
        """ix(field) -> 0, 1 or 2. Profit, sales and cost a year if approved, cost before launch, odds"""
        G = s.G; f_ = lambda f: s.SC[f'{k}_{f}'][ix(f)]; ero = G('ero'); pool = f_('pool'); trt = 0; Lc = f_('launch'); u = np.zeros(25)
        for j, y in enumerate(Y):
            if j: pool = pool-trt+f_('new')*(.25 if y == 2027 else 1)
            start = 2026 if k == 'ris' else Lc-.5; r0 = f_('u0')/f_('pool'); trt = pool*(r0+(f_('r1')-r0)*min(1, max(0, (y-start)/f_('n'))))*(.25 if j == 0 else 1)
            loe = (1-ero)**max(0, y-Lc-f_('ex')+1)*(1-f_('fd'))**max(0, y-f_('fy')); share = 0 if y < Lc else (f_('s0')+(f_('s1')-f_('s0'))*min(1, (y-Lc)/f_('sn')))*loe
            u[j] = trt*share*(f_('yrs')*s.aug*(1-f_('dsc')) if k == 'aat' else f_('px'))*s.PI[j]/1000*(1+f_('exus'))
        on = Y >= Lc; loe = np.array([(1-ero)**max(0, y-Lc-f_('ex')+1)*(1-f_('fd'))**max(0, y-f_('fy')) for y in Y])
        cogs = u*(f_('cogs')+G('roy')+(G('roy2')*(Y <= 2038) if k == 'aat' else 0)); sell = f_('vs')*u+f_('fix')*s.PI*loe*on; post = f_('post')*(on & (Y < Lc+5))
        op = np.where(on, u-cogs-sell-post-f_('mil')*(Y == Lc), 0); cost = np.where(on, cogs+sell+post, 0); late = (Y > Lc+4) & (op < 0)      # taken off the market once it loses money
        op, cost, rev = (np.where(late, 0, x) for x in (op, cost, u*on)); p3s = f_('p3s')
        return dict(op=op, rev=rev, cost=cost, a=np.where(Y == 2026, f_('sta')/4, f_('sta')*(Y < p3s)), b=np.where((Y >= p3s) & (Y < Lc) & (Y > 2026), f_('p1')*f_('p3c')/(Lc-p3s), 0.), se=np.where(Y == Lc-1, .4*f_('fix')*s.PI, 0), p1=f_('p1'), p2=f_('p2'), p3=f_('p3'), gy=f_('gy'))
    @staticmethod
    def before(k, d): return d['a']+d['b']*(np.where(Y > d['gy'], d['p2'], 1) if k == 'aat' else 1)+d['se']*d['p1']*d['p2']

    def equity(s, i, op, rev, cost, Pa, p2, stop, gy):
        """Equity value at the three rates for mixes (n, 25) in case i. Pa: chance BEAM-302 is on sale. stop: 1 if it is dropped and sold"""
        G = s.G; K = s.col[i]; F = np.where(Y < 2029, 1, 1-G('cut')*(1-Pa)[:, None]); sale = (stop*G('aat_sale')*p2)[:, None]*(Y[None, :] == gy[:, None])
        e = op+K['lic']+sale-F*(K['sup']+K['res']+K['gna']+K['sbc']); rv = rev+K['lic']+sale; cs = cost+F*(K['sup']+K['res']+K['gna']); shut = (Y > 2036) & (e <= 0); e = np.where(shut, 0, e)
        nol = np.full(len(e), G('nol0'))+np.maximum(0, -e[:, 0]); tax = np.zeros_like(e)
        for j in range(1, 25): us = np.minimum(nol, G('nol_lim')*np.maximum(0, e[:, j])); tax[:, j] = G('tax_rate')*(np.maximum(0, e[:, j])-us); nol = nol+np.maximum(0, -e[:, j])-us
        k = s.nwc0/(4*cs[:, :1]); nw = np.where(shut, 0, s.pct*rv-k*cs); nw[:, 0] = -s.nwc0; flow = e-tax-np.where(shut, 0, K['cap'])+np.minimum(s.award, F*K['sbc'])+K['pmul']*F*K['res']; out = []
        for w in RATES: D = (1+w)**-s.T; out.append(flow@D-nw@np.append(D[:-1]-D[1:], 0)-s.nwc0+s.cash-s.debt-K['oc'])
        return out
    def per_share(s, E):
        (k1, n1), (k2, n2) = s.opt; N = s.basic; a = E/N; b = (E+n1*k1)/(N+n1); d = (E+n1*k1+n2*k2)/(N+n1+n2); return np.maximum(.01, np.where(a <= k1, a, np.where(b <= k2, b, d)))

    def mixes(s, blocks):
        """All mixes of the blocks in each case. Returns index grid, odds and value per share (3 cases, 3 rates, n)"""
        names = list(blocks); where = {(k, f): b for b in names for k, fs in blocks[b].items() for f in fs}; C = np.array(list(itertools.product(range(3), repeat=len(names))), int).reshape(3**len(names), len(names)); n = len(C); q = s.Q[C].prod(1); D = (1+RATES[0])**-s.T; out = []
        for i in range(3):
            prof = {}
            for k in DRUGS:
                bs = [b for b in names if k in blocks[b]]; st = {}
                for z in itertools.product(range(3), repeat=len(bs)): m = dict(zip(bs, z)); d = s.drug(k, lambda f: m[where[k, f]] if (k, f) in where else i); st[z] = dict(d, p=d['p1']*d['p2']*d['p3'], pre=s.before(k, d))
                key = [tuple(int(r[names.index(b)]) for b in bs) for r in C]; prof[k] = {x: np.array([st[z][x] for z in key]) for x in ('op', 'rev', 'cost', 'pre', 'p', 'p2', 'gy')}
            go = {}                                         # the two small drugs go on only if the money still to be spent is earned back
            for k in ('gsd', 'pku'): r = prof[k]; go[k] = ((r['op']*r['p'][:, None]-r['pre'])*(Y >= r['gy'][:, None]))@D > 0
            plans = []                                      # keep or drop each of the two main drugs, whichever plan is worth most
            for a, b in ((1, 1), (1, 0), (0, 1), (0, 0)):
                sw = {'aat': np.full(n, a), 'ris': np.full(n, b), **go}; o = r = c = 0
                for k in DRUGS: x = prof[k]; on = np.where(Y < x['gy'][:, None], 1, sw[k][:, None].astype(float)); p = x['p'][:, None]; o = o+on*(x['op']*p-x['pre']); r = r+on*x['rev']*p; c = c+on*(x['cost']*p+x['pre'])
                plans.append(s.equity(i, o, r, c, prof['aat']['p']*a, prof['aat']['p2'], np.full(n, 1-a), prof['aat']['gy']))
            plans = np.array(plans); out.append(s.per_share(plans[plans[:, 0].argmax(0), :, np.arange(n)].T))
        return names, C, q, np.array(out)
    def weighted(s, blocks): _, _, q, V = s.mixes(blocks); return s.Q@(V@q)


def engine(w, at, case, n):
    """The same mixes through the workbook's own formulas: value and year-5 price per share. The share price path is that of the case nearest in year-5 price."""
    sc, sr = w.pick(at, case); path = np.log(np.array(w.series['px_index'], float).T); q = case.astype(float)
    for z in range(6):
        sr['px_index'] = np.exp(np.array([np.interp(q, [0, 1, 2], path[y]) for y in range(w.ny)])); w.run(sc, sr, n); q = np.interp(np.log(w.value('p5')), np.log(w.p53), [0, 1, 2])
    return np.array(w.value('val')), np.array(w.value('p5'))

def year5(p5, v, mean):
    """Average year-5 price from a random sample, corrected with the exact average value"""
    b = np.cov(p5, v)[0, 1]/v.var(ddof=1); r = p5-b*(v-mean); return r.mean(), r.std(ddof=1)/len(r)**.5

def main():
    with np.errstate(**QUIET):
        w = Workbook('BEAM').cases(); s = Beam(w); W0 = s.weighted({}); V0 = s.mixes({})[3][:, 0, 0]
        if np.abs(V0-w.published).max() > .02: fail(f'BEAM: this script gives {np.round(V0, 2)}, not the published case values')
        z0 = w.ranges([W0[2], W0[0], W0[1]], w.p53@s.Q); w.check_ranges(z0)
        if '--tests' in sys.argv:
            for b in BLOCKS: print(f"   free only {b}: {s.weighted({b: BLOCKS[b]})[0]:.2f} | all free but {b}: {s.weighted({k: v for k, v in BLOCKS.items() if k != b})[0]:.2f}", flush=True)
            return
        names, C, q, V = s.mixes(BLOCKS); W = s.Q@(V@q)
        rng = np.random.default_rng(1); n = 3000; case = rng.choice(3, n, p=s.Q); j = rng.choice(len(q), n, p=q); at = {f'{k}_{f}': C[j, names.index(b)] for b in names for k, fs in BLOCKS[b].items() for f in fs}; v, p5 = engine(w, at, case, n)
        gap = np.abs(v-V[case, 0, j]).max(); print(f'   {n} random mixes against the workbook formulas: largest gap {gap:.4f}')
        if gap > .02: fail('BEAM: this script and the workbook differ on mixed inputs')
        m5, se = year5(p5, v, W[0]); z = w.ranges([W[2], W[0], W[1]], m5)
        print(f"   strict: {3*len(q)} mixes, weighted {W[0]:.2f} against {W0[0]:.2f} | start {np.round(z['start'], 2)} more {np.round(z['more'], 2)} | {w.signal(z)} | year-5 price {m5:.2f} (error {se:.2f}), 7% rule allows up to {z['cap']:.2f}"+(', which sets the top' if z['limited'] else '')); w.write(z, WHY)
if __name__ == '__main__': big_stack(main)
