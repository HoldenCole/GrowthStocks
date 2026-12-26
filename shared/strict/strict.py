"""Strict value for CAI, LPTH, EOS and ASTS: inputs that nothing ties together are drawn apart, not all from the same case.
Run: python3 shared/strict/strict.py [CAI LPTH EOS ASTS] [--tests]     --tests shows other ways to tie the inputs and writes nothing."""
import sys; sys.dont_write_bytecode = True
from evaluator import *
import itertools

# Inputs in one group always come from the same case. The groups are drawn apart, each with the odds of the three cases. Keys are those of model.py.
# overhead and size: not drawn. They follow the sales of the mix, along the line through the three cases.
COMPANIES = {
 'CAI': dict(main='volume', why='Test volumes, insurer prices and the new tests (relapse and screening) are drawn apart, not all from the same case.', groups=dict(
    volume='ts_n bl_n pharma pharma_c ts_c bl_c oneoff nol0 buyback rate_tl px_new',      # cost per test falls with volume; a proven data theft costs both customers and money
    price='ts_p bl_p older',                                                       # set by Medicare's formula and by insurers, not by the number of tests. odds.py treats the two as separate too
    new_tests='cf_n cf_p cf_c dt_n dt_p dt_c'),                                    # rest on their own trials and their own coverage decisions
    overhead='sm ga rd', size='sbc_pct capex_core_p inv_pct'),
 'LPTH': dict(main='programmes', why='Camera and defence programmes, drone lenses and the Lockheed missile win are drawn apart, not all from the same case.', groups=dict(
    programmes='tc_book tc_conv cu sp_s bo_n oth ir_c ge_sh vi_c es v_am v_ir v_vis writeoff other_claims',    # same plants, own glass and defence buyers; unit cost falls with this volume
    drones='dr_u dr_p',                                                            # another market with another customer
    missile='ng_p ng_u ng_c'),                                                     # one Army decision between competitors
    overhead='f_mfg rd sg', size='sbc_pct capex_core_p ar_pct ap_pct ocl_pct inv_pct eq_raise'),
 'EOS': dict(main='kuwait', why='Kuwait with the MARSS business, weapon stations and lasers are drawn apart, not all from the same case.', groups=dict(
    kuwait='kw_pct kw_c kw_dmg ma_book ma_conv ma_turn ma_c other_claims oneoff',  # MARSS delivers Kuwait, and other countries wait to see if it works
    weapons='rw_book rw_conv rw_turn df_c at_rev sp_rev',                          # German, Australian and Gulf vehicle orders; the ATS software goes onto these stations
    lasers='hl_book hl_conv'),                                                     # Dutch follow-on order and the UAE venture
    overhead='opex', size='capex_core_p capex_dev_d ar_pct inv_pct oca_pct ap_pct cl_pct ocl_pct eq_raise', weights=True),
 'ASTS': dict(main='fleet', why='The satellite fleet and its cost, phone use with pay per user, and government work are drawn apart, not all from the same case.', groups=dict(
    fleet='nl lp bp wip cx_o bl grant',                                            # more launches bring cost down; the grant is paid as satellites fly
    use='us_ph us_ac in_sub in_ac gbu us_net in_net mc xc_var',                    # one rival, SpaceX, decides both how many use AST and what carriers pay
    government='gv_aw gv_cv gw_n jp_l xc_gw'),                                     # another buyer with other needs
    overhead='eng ga xc_net sbc_d', size='cl_d xc_sp', funding=True, floor=True)}
MULTIPLES = ['exit_metric', 'exit_eb5', 'exit_s5', 'exit_eb10', 'exit_s10', 'tg', 'ronic']      # follow the sales of the mix: a multiple depends on growth
WEIGHTS = ['w_dcf', 'w_exit', 'w_cust']


class Mixer(Workbook):
    def __init__(s, t):
        super().__init__(t); s.g = COMPANIES[t]; s.cases()
        s.sales = np.array([s.row('rev_d', y) for y in range(s.ny)]); s.margin = s.row('ebit', 10)/s.row('rev', 10)
        if not (np.diff(s.sales, axis=1) > 0).all(): fail(f'{t}: sales no longer rise from bear to base to bull in every year, which this method needs')
    @staticmethod
    def place(x, three):
        """Where x sits between the three case figures: 0 bear, 1 base, 2 bull, on a log scale."""
        return np.interp(np.log(np.maximum(x, 1e-9)), np.log(three), [0, 1, 2])
    @staticmethod
    def between(three, q): return np.interp(q, [0, 1, 2], np.asarray(three, float))

    def value_mixes(s, ix, rounds=50):
        """ix: {group: array of 0, 1, 2}. Returns value per share at 0.75x, 1x and 1.5x of my year-5 multiples (3, n) and the year-5 price (n)."""
        g = s.g; main = ix[g['main']]; n = len(main); at = {k: ix[name] for name, ks in g['groups'].items() for k in ks.split()}
        follow = g['overhead'].split()+g['size'].split(); known = set(at)|set(follow)|set(MULTIPLES)|{'tm', 'px_index'}|(set(WEIGHTS) if g.get('weights') else set())
        rest = [k for k in s.varying if k not in known]
        if rest and not g.get('funding'): fail(f'{s.t}: these inputs differ by case but belong to no group: {rest}. Add them to COMPANIES in strict.py')
        sc, sr = s.pick(at, main); s.run(sc, sr, n); sales = np.array([s.row('rev_d', y) for y in range(s.ny)])
        for k in follow: v = np.array(s.series[k], float).T; sr[k] = np.array([s.between(v[y], s.place(sales[y], s.sales[y])) for y in range(s.ny)])
        q5, q10 = s.place(sales[5], s.sales[5]), s.place(sales[10], s.sales[10])
        for k in ('tg', 'ronic'): sc[k] = s.between(s.scalars[k], q10)
        if rest:                                            # ASTS: loans, share sales, note swaps and the rescue bid come as one package, that of the case with the nearest year-5 sales
            j = np.round(q5).astype(int)
            for k in rest:
                if k in sc: sc[k] = np.array(s.scalars[k], float)[j]
                else: sr[k] = np.array(s.series[k], float).T[:, j]
        q = main.astype(float); path = np.log(np.array(s.series['px_index'], float).T); extra = np.array(s.scalars['tm'])-s.margin; o = np.argsort(s.margin); sc['exit_metric'] = np.full(n, 2.); a = np.arange(n)
        for z in range(rounds):                             # the share price path must agree with the year-5 price it leads to, so go round until it does
            sr['px_index'] = np.exp(np.array([s.between(path[y], q) for y in range(s.ny)]))
            if g.get('weights'):
                for k in WEIGHTS: sc[k] = s.between(s.scalars[k], q)          # EOS: the break-up method fades in as the shares near the bear price
            s.run(sc, sr, n); m = s.row('ebit', 10)/s.row('rev', 10); sc['tm'] = np.maximum(s.scalars['tm'][0], m+np.interp(m, s.margin[o], extra[o]))     # long-run margin follows the mix's own last-year margin
            for y, eb, es, p in ((5, 'exit_eb5', 'exit_s5', q5), (10, 'exit_eb10', 'exit_s10', q10)):      # what a buyer pays, per dollar of sales, between the two nearest cases; never under the bear's sales multiple
                mg = s.row('ebitda_adj', y)/s.row('rev', y); ev = np.array([(s.scalars[es][c] if s.scalars['exit_metric'][c] == 2 else s.scalars[eb][c]*mg)*np.ones(n) for c in range(3)])
                lo = np.floor(np.minimum(p, 1)).astype(int); f = p-lo; sc[es] = np.maximum((1-f)*ev[lo, a]+f*ev[lo+1, a], min(s.scalars[es]))
            s.run(sc, sr, n); p5 = s.value('p5'); new = s.place(p5, s.p53); gap = np.abs(new-q).max(); q = new if z < 4 else (q+new)/2
            if z >= 13 and gap <= .02: break               # at least 14 rounds; AST needs 16
        if gap > .02: fail(f'{s.t}: the share price path did not settle')
        v = s.value('val'); net = s.row('cash', 5)-s.row('debt', 5)+sc['other_claims']; at_x = lambda x: np.maximum(.01, (x*s.value('e5')+net)/s.row('sh', 5))/(1+sc['wacc'])**s.value('y5')
        zl, zh = (s.m.wb['Inputs'][s.meta['G'][k].split('!')[1].replace('$', '')].value for k in ('zl', 'zh')); V = np.array([v+sc['w_exit']*(at_x(x)-s.value('pvexit')) for x in (zl, 1, zh)])
        if g.get('floor'): mixed = np.any([ix[k] != main for k in ix], axis=0); V = np.where(mixed, np.maximum(V, s.v3[0]), V)      # ASTS: a rescue bid is worth as much in a mix as in the bear case
        return V, np.array(p5)

    def grid(s, tie={}):
        """Every mix and its odds. tie: {group: other group it copies}"""
        free = [k for k in s.g['groups'] if k not in tie]; C = np.array(list(itertools.product(range(3), repeat=len(free)))); ix = {k: C[:, i] for i, k in enumerate(free)}
        return {**ix, **{a: ix[b] for a, b in tie.items()}}, s.odds[C].prod(1)

    def zone(s, V, p5, q):
        z = s.ranges(V@q, p5@q)
        if s.t == 'ASTS':                                   # AST sells shares on the way down, so its published range is lower than the engine's. Same share off here
            r = json.loads((ROOT/'companies/ASTS/data/processed/range.json').read_text()); f = (r['lo']/r['runs'][0][2], r['hi']/r['runs'][0][4]); z['engine'] = z['start']; lo, hi = z['start'][0]*f[0], z['start'][1]*f[1]
            z['start'] = [lo, hi]; z['more'] = [.75*lo, lo]; z['scaled'] = f
        return z


def one(t, tests):
    s = Mixer(t); c = np.arange(3); V3, p3 = s.value_mixes({k: c for k in s.g['groups']})
    if np.abs(V3[1]-s.published).max() > .02: fail(f'{t}: the three whole cases change when they pass through the mixer')
    whole = s.zone(V3, p3, s.odds); s.check_ranges(whole)
    ix, q = s.grid(); V, p5 = s.value_mixes(ix); z = s.zone(V, p5, q); v = V[1]
    print(f"   strict: {len(q)} mixes, weighted {z['weighted']:.2f} against {whole['weighted']:.2f} | start {np.round(z['start'], 2)} more {np.round(z['more'], 2)} | {s.signal(z)} | 7% rule allows up to {z['cap']:.2f}"+(', which sets the top' if z['limited'] else ''))
    print(f'   chance worth under a quarter of the price {q[v < s.price/4].sum():.0%}, above the price {q[v > s.price].sum():.0%}'+(f" | ASTS range scaled by {z['scaled'][0]:.3f} and {z['scaled'][1]:.3f}, engine range {np.round(z['engine'], 2)}" if t == 'ASTS' else ''))
    if not tests: return s.write(z, s.g['why'])
    for k in np.linspace(0, 1, 101):                        # how much linkage the Watch signal needs
        h = s.zone(np.hstack([V, V3]), np.hstack([p5, p3]), np.r_[(1-k)*q, k*s.odds]); r = s.price/h['start'][1]-1
        if r <= .25: print(f'   Watch needs at least {k:.0%} linkage'); break
    if k == 1 and r > .25: print('   no degree of linkage gives Watch')
    h = s.zone(np.hstack([V, V3]), np.hstack([p5, p3]), np.r_[q, s.odds]/2); print(f"   half linked: weighted {h['weighted']:.2f}, start {np.round(h['start'], 2)}, {s.signal(h)}")
    for a in s.g['groups']:
        for b in s.g['groups']:
            if a < b: ix, q2 = s.grid({b: a}); h = s.zone(*s.value_mixes(ix), q2); print(f"   {b} tied to {a}: weighted {h['weighted']:.2f}, start {np.round(h['start'], 2)}, {s.signal(h)}")

if __name__ == '__main__':
    def main():
        with np.errstate(**QUIET):
            for t in [x for x in sys.argv[1:] if x in COMPANIES] or COMPANIES: one(t, '--tests' in sys.argv)
    big_stack(main)
