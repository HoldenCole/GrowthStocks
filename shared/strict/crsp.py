"""Strict value for CRISPR Therapeutics (CRSP). Inputs that nothing ties together are drawn apart, not all from the same case.
A plain Python copy of the drug-by-drug value, fast enough for all 531,441 mixes (the first version of this test drew a million at random). Inputs come from model.py.
The formulas are a second version of the workbook's, so the script first checks itself: the three published values, then 3,000 random mixes against the workbook's own formulas.
Run: python3 shared/strict/crsp.py [--tests]     --tests shows other ways to tie the inputs and writes nothing."""
import sys; sys.dont_write_bytecode = True
from evaluator import *
from beam import engine, year5
import itertools
WHY = 'Casgevy uptake, all prices with Casgevy cost of goods, and the results of three drug families (liver editing, zugo-cel, CTX611) are drawn apart, not all from the same case.'
RATES = (.09, .11, .13); Y = np.arange(2026, 2051)
# What is drawn, each with the case odds:
#   casgevy  patients started, share infused, fixed cost, tax rate: clinics and spending grow together
#   price    one draw for Casgevy (revenue per infusion and cost of goods) and one for each of the seven programmes: insurers decide each on its own
#   liver, zugo, ctx611   trial odds, launch year, trial cost AND uptake of the drugs in the family: the same technology carries them, and a better result sells better
#   company overhead, research, licence income and platform value follow liver, the main technology and most of the pipeline
FAMILY = dict(c310='liver', fxi='ctx611', zon='zugo', zai='zugo', c340='liver', c460='liver', lpa='liver'); PROGRAMMES = list(FAMILY); FAMILIES = ['liver', 'zugo', 'ctx611']
TRIAL = ('p1', 'p2', 'p3', 'p3s', 'launch', 'p3c', 'sta', 'pop'); UPTAKE = ('pen', 'exus', 'ramp', 'fix')
COMPANY = ('lic_d', 'urd_d', 'gna_d', 'sbc_pct', 'capex_core_d', 't_lic', 't_rd', 't_oh', 'plat')


class Crispr:
    def __init__(s, w):
        s.w = w; s.SC = w.scalars; s.Q = w.odds; k = s.k = lambda key: s.SC[key][1]; G = w.meta['G']; v0 = dt.date.fromisoformat(w.c['price_date']); H = w.c['hist']['Q']; h = H[max(H)]; first = lambda key, y=0: w.series[key][1][y]
        s.T = np.array([0 if y == 2026 else (dt.date(y, 7, 1)-v0).days/365 for y in Y]); s.PI = (1+k('infl'))**(Y-2026.); s.df = (1+k('wacc'))**-s.T; s.ero = 1-k('ero'); s.fade = (1+k('infl'))*s.ero-1
        src = (ROOT/'companies/CRSP/model.py').read_text(); s.expiry = ast.literal_eval(re.search(r'opn = (\{[^}]*\})', src)[1])      # Swiss tax losses that have run out by each year
        sh = w.c['shares']; s.basic = sum(x[1] for x in sh['basic'])+sum(n for _, n, x, *_ in sh['options'] if x == 0); (_, s.opt_n, s.opt_k, *_), = [x for x in sh['options'] if x[2] > 0]; _, s.note, s.note_k, *_ = sh['converts'][0]
        s.award = np.array([k('rsu_c')*(min(k('rsu_y'), y-2026+.25)-min(k('rsu_y'), max(0, y-2026-.75)))/k('rsu_y') for y in Y]); s.min_tax = k('min_tax')*np.array([.25]+[1]*24); s.cash = h['cash']
        s.trade = first('ar_pct', 10)+first('inv_pct', 10); s.trade_from = 2026+next(y for y in range(w.ny) if first('ar_pct', y) > 0); s.payables = first('ap_pct'); s.fixed_wc = first('oca_pct', 1)-first('ocl_pct', 1); s.wc26 = first('oca_pct')-first('ap_pct')-first('cl_pct')-first('ocl_pct'); s.wc_step = s.wc26-(h['oca']-h['ap']-h['cl']-h['ocl'])
        e = s.ext; ser = lambda key, i: w.series[key][i]; s.co = {a: np.array([e(ser(b, i), s.SC[g][i] if g else 0) for i in range(3)]) for a, b, g in (('lic', 'lic_d', 't_lic'), ('urd', 'urd_d', 't_rd'), ('gna', 'gna_d', 't_oh'), ('sbc', 'sbc_pct', 't_oh'), ('cap', 'capex_core_d', None))}
        s.plat = np.array(s.SC['plat'], float); s.tax = np.array(s.SC['tax_rate'], float); s.casgevy(); s.programmes()
    @staticmethod
    def ext(v, g): return np.r_[v, v[-1]*(1+g)**np.arange(1, 15)]
    def casgevy(s):
        """Net profit share by [uptake case, price case, year]"""
        w = s.w; w.run(*w.pick({}, np.arange(3)), 3); sales = np.array([w.row('cg_sales', y) for y in range(w.ny)]).T; s.cas = np.zeros((3, 3, 25)); k = s.k; px = [np.r_[v, [v[-1]]*14] for v in w.series['cg_px']]
        for u in range(3):
            s0 = s.ext(sales[u], s.SC['cg_ts'][u]); fix = s.ext(w.series['cg_fix'][u], s.SC['cg_tf'][u])
            for q in range(3):
                x = s0*px[q]/px[u]; owed = k('cg_def')-k('cg_prv')
                for j in range(25): pr = k('cg_sh')*(x[j]*(1-s.SC['cg_var'][q])-fix[j]); pr = max(0, pr) if Y[j] > 2036 else pr; rp = min(owed, k('cg_cap')*max(0, pr)); owed -= rp; s.cas[u, q, j] = pr-rp
    def programmes(s):
        """Expected profit, sales and cost by [programme, family case, price case, year], and value from the start of phase 3"""
        k = s.k; s.op = np.zeros((7, 3, 3, 25)); s.rev = s.op.copy(); s.cst = s.op.copy(); s.pre = np.zeros((7, 3, 25)); s.fwd = np.zeros((7, 3, 3)); s.fwd_pos = s.fwd.copy()
        for i, p in enumerate(PROGRAMMES):
            for o in range(3):
                for q in range(3):
                    g = lambda x: s.SC[f'{p}_{x}'][o if x in TRIAL+UPTAKE else q if x == 'price' else 1]; Lc, S = g('launch'), g('p3s'); a, b, c = g('p1'), g('p2'), g('p3'); on = a*b*c; er = s.ero**np.maximum(0, Y-Lc-g('ex')+1); f = np.clip((Y-Lc+.5)/g('ramp'), 0, 1)*er
                    rev = g('pop')*g('pen')*f*g('price')*s.PI*(1+g('exus'))*g('econ')*np.where(Y >= Lc, on, 0); sell = k('sellv')*rev+g('fix')*g('econ')*s.PI*np.where(Y >= Lc, on*er, np.where(Y == Lc-1, .5*a*b, 0))
                    dev = g('econ')*np.where(Y == 2026, g('sta')/4, np.where(Y < S, g('sta'), np.where(Y < Lc, a*g('p3c')/(Lc-S), 0))); mile = (k('sir1')*a*(Y == S)+k('sir2')*on*(Y == Lc)) if p == 'fxi' else 0
                    x = rev*(1-g('vc'))-sell-dev-mile; late = Y >= S; s.op[i, o, q], s.rev[i, o, q], s.cst[i, o, q] = x, rev, rev*g('vc')+sell+dev; s.pre[i, o] = ~late; s.fwd[i, o, q] = (x*s.df*late).sum()-s.trade*(np.diff(rev)*s.df[1:]).sum(); s.fwd_pos[i, o, q] = (np.maximum(0, x)*s.df*late).sum()
    def value(s, b):
        """b: index arrays casgevy, cprice, company, and lists of seven: family, price. Value per share at the three rates (3, n)"""
        n = len(b['casgevy']); w = s.k('wacc'); cn = s.cas[b['casgevy'], b['cprice']]; t = s.tax[b['casgevy']]; lic, urd, gna, sbc, cap = (s.co[x][b['company']] for x in ('lic', 'urd', 'gna', 'sbc', 'cap')); tt = t[:, None]; g = s.fade
        keep = np.maximum(0, ((urd+gna+sbc+s.k('min_tax')+cap-lic-(cn-tt*np.maximum(0, cn)))*s.df*(Y > 2036)).sum(1)); ix = [(i, b['family'][i], b['price'][i]) for i in range(7)]; fw = np.stack([s.fwd[x]-t*s.fwd_pos[x] for x in ix])
        go = (fw > 0) & (np.maximum(0, fw).sum(0) > keep); pr = np.zeros((n, 25)); rv = pr.copy(); cs = pr.copy()      # a programme enters phase 3 only if it earns its money back, and together they must pay for the company
        for i, x in enumerate(ix): m = np.where(go[i][:, None], 1., s.pre[i][x[1]]); pr += s.op[x]*m; rv += s.rev[x]*m; cs += s.cst[x]*m
        ebt = cn+pr+lic-urd-gna-sbc; made = s.k('nol0')+np.maximum(0, -ebt[:, 0]); M = [made]; gone = np.zeros(n); tax = np.zeros((n, 25)); tax[:, 0] = t*np.maximum(0, ebt[:, 0])
        for j in range(1, 25):                              # losses run out after ten years
            e = np.maximum(0, ebt[:, j]); use = np.minimum(made-gone, s.k('nol_lim')*e); made = made+np.maximum(0, -ebt[:, j]); M.append(made); gone = np.maximum(gone+use, M[j-10] if j >= 10 else s.expiry.get(int(Y[j]), 0)); tax[:, j] = t*(e-use)
        cost = urd+gna+np.maximum(0, -cn)+cs; rev = np.maximum(0, cn)+lic+rv; nwc = s.trade*rev*(Y >= s.trade_from)+s.fixed_wc-s.payables*cost/cost[:, :1]/4; nwc[:, 0] = s.wc26; wc = np.diff(nwc, axis=1, prepend=nwc[:, :1]); wc[:, 0] = s.wc_step
        tot = ebt+s.award-tax-s.min_tax-cap-wc; B = np.zeros((n, 25)); half = (1+w)**.5; B[:, -1] = np.maximum(nwc[:, -1], np.maximum(0, (tot[:, -1]+wc[:, -1])*(1+g)/(w-g))*half+nwc[:, -1]*(-g)/(w-g))
        for j in range(23, 9, -1): B[:, j] = np.maximum(nwc[:, j], B[:, j+1]/(1+w)+tot[:, j+1]/half)      # after 2036 the company closes when going on is worth less than closing
        eff = tot.copy(); alive = np.ones(n, bool)
        for j in range(11, 25): shut = alive & (B[:, j-1] <= nwc[:, j-1]+1e-6); eff[shut, j-1] += nwc[shut, j-1]/half; alive &= ~shut; eff[~alive, j] = 0
        eff[alive, -1] += B[alive, -1]/half; N, on, ok, K, D = s.basic, s.opt_n, s.opt_k, s.note_k, s.note; out = []
        for r in RATES:
            E = (eff*(1+r)**-s.T).sum(1)+s.plat[b['company']]+s.cash; a = (E-D)/N; c = (E-D+on*ok)/(N+on); d = np.maximum(K, (E+on*ok)/(N+on+D/K)); out.append(np.maximum(.01, np.where(a <= ok, a, np.where(c <= K, c, d))))
        return np.array(out)

DRAWS = ['casgevy', 'cprice']+FAMILIES+['price_'+p for p in PROGRAMMES]
def bundle(C, tie={}):
    """Turns a table of draws into the index arrays value() needs. tie: {draw: other draw it copies}"""
    at = {d: C[:, i].astype(int) for i, d in enumerate([d for d in DRAWS if d not in tie])}; at.update({a: at[b] for a, b in tie.items()})
    return dict(casgevy=at['casgevy'], cprice=at['cprice'], company=at['liver'], family=[at[FAMILY[p]] for p in PROGRAMMES], price=[at['price_'+p] for p in PROGRAMMES])
def total(s, tie={}):
    """Exact weighted value at the three rates, and the chances under a quarter of the price and above it"""
    C = np.array(list(itertools.product(range(3), repeat=len(DRAWS)-len(tie))), np.int8); W = np.zeros(3); lo = hi = 0
    for c in np.array_split(C, max(1, len(C)//20000)): v = s.value(bundle(c, tie)); q = s.Q[c].prod(1); W += v@q; lo += q[v[1] < s.w.price/4].sum(); hi += q[v[1] > s.w.price].sum()
    return W, len(C), lo, hi

def main():
    with np.errstate(**QUIET):
        w = Workbook('CRSP').cases(); s = Crispr(w); c = np.arange(3); V3 = s.value(dict(casgevy=c, cprice=c, company=c, family=[c]*7, price=[c]*7))
        if np.abs(V3[1]-w.published).max() > .02: fail(f'CRSP: this script gives {np.round(V3[1], 2)}, not the published case values')
        W0 = V3@s.Q; w.check_ranges(w.ranges([W0[2], W0[1], W0[0]], w.p53@s.Q))
        if '--tests' in sys.argv:
            P7 = ['price_'+p for p in PROGRAMMES]
            for lab, tie in (('all prices tied to Casgevy uptake', {d: 'casgevy' for d in ['cprice']+P7}), ('programme prices tied to their family', {'price_'+p: f for p, f in FAMILY.items()}), ('the three families tied together', dict(zugo='liver', ctx611='liver')), ('families tied to Casgevy, only prices free', {f: 'casgevy' for f in FAMILIES})): r = total(s, tie); print(f'   {lab}: {r[0][1]:.2f}', flush=True)
            return
        rng = np.random.default_rng(1); n = 3000; C = rng.choice(3, (n, len(DRAWS)), p=s.Q); b = bundle(C); at = {f'{p}_{x}': b['family'][i] for i, p in enumerate(PROGRAMMES) for x in TRIAL+UPTAKE}; at.update({f'{p}_price': b['price'][i] for i, p in enumerate(PROGRAMMES)}); at.update({k: b['company'] for k in COMPANY}); at.update(cg_px=b['cprice'], cg_var=b['cprice'])
        v, p5 = engine(w, at, b['casgevy'], n); gap = np.abs(v-s.value(b)[1]); print(f'   {n} random mixes against the workbook formulas: largest gap {gap.max():.4f}')
        if gap.max() > .02: fail('CRSP: this script and the workbook differ on mixed inputs')
        W, k, lo, hi = total(s); m5, se = year5(p5, v, W[1]); z = w.ranges([W[2], W[1], W[0]], m5)
        print(f"   strict: {k} mixes, weighted {W[1]:.2f} against {W0[1]:.2f} | start {np.round(z['start'], 2)} more {np.round(z['more'], 2)} | {w.signal(z)} | year-5 price {m5:.2f} (error {se:.2f}), 7% rule allows up to {z['cap']:.2f}"+(', which sets the top' if z['limited'] else '')); w.write(z, WHY)
if __name__ == '__main__': big_stack(main)
