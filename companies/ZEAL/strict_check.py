"""Case odds and strict value for ZEAL. Works out the workbook's own formulas through shared/strict/evaluator.py, which first must reproduce the published cases and ranges.
--odds   the rule for the case odds: seven groups of inputs drawn apart, low / middle / high at 25% / 50% / 25% each; a mix belongs to the case whose value is nearest. Also writes what each step of the bull adds. Does not need the published ranges.
(none)   the strict value of shared/strict/README.md: the same groups, each drawn with the case odds. Writes strict.json.
--tests  other ways to tie the groups. Writes nothing."""
import sys; sys.dont_write_bytecode = True
import itertools
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'shared/strict'))
from evaluator import *
GROUPS = {'petrelintide': 'ps ln ny loe shr cls mon q3a y3a q3b y3b cpp pdev fix lcm rowp royr rwm cogs px_index',  # its trial: a clean, strong result is what makes people choose a gentle drug and stay on it
 'price': 'p27 d1 d2 eur',                                                                              # insurers, Medicare and rivals set it
 'patients': 'us35 eu35 pg',                                                                            # how many people take any obesity drug
 'combination': 'pz pc3 cf cln cloe cshr cprem ccg cfix',                                               # another trial
 'survodutide': 'pob sln svs svx plv lvn lvp sroy sloe sqs',                                            # another company runs it
 'rare': 'gep pgu gup gul rsh pda dap dsh qup rupf',                                                    # other diseases
 'board': 'kres keepg keepp waste pipe_d gna_d qbid tm'}                                                # research returns, cuts and deals
NAMES = {'petrelintide': 'A better petrelintide trial: more people choose it and stay', 'price': 'US prices fall 4% a year, not 7%', 'patients': '38 million US patients in 2035, not 30 million', 'combination': 'The combination works', 'survodutide': 'Survodutide does well', 'rare': 'The rare drugs do well', 'board': 'Own research earns more than it costs'}
WHY = 'The petrelintide trial, drug prices, the number of patients, the combination, survodutide, the rare drugs and the board\'s use of cash are drawn apart, not all from the same case.'
OUT = Path(__file__).parent/'data/processed'
def main():
    s = Workbook('ZEAL').cases(); known = {k for v in GROUPS.values() for k in v.split()}; rest = [k for k in s.varying if k not in known]
    if rest: fail(f'these inputs differ by case but belong to no group: {rest}')
    def mixes(groups, odds, tied=False):
        n = 3 if tied else 3**len(groups); ix = np.array([[i]*len(groups) for i in range(3)] if tied else list(itertools.product(range(3), repeat=len(groups)))).T
        w = odds if tied else np.prod(odds[ix], axis=0); at = {k: ix[j] for j, v in enumerate(groups.values()) for k in v.split()}; s.run(*s.pick(at, np.zeros(n, int)+1), n); return ix, w, s.value('val')
    def ranges(w, v):
        W = [float((w*x).sum()) for x in (s.row('f_lo13', 0), v, s.row('f_hi9', 0))]; z = s.ranges(W, float((w*s.value('p5')).sum()))
        if z['more'][0] >= z['start'][0]: z['more'][0] = .75*z['start'][0]                                  # as modelkit now does; evaluator.py does not yet
        return z
    if '--odds' in sys.argv:
        q = np.array([.25, .5, .25]); ix, w, v = mixes(GROUPS, q); near = np.abs(v[:, None]-s.v3[None]).argmin(1); o = [float(w[near == i].sum()) for i in range(3)]
        print('   case odds by the rule (bear, base, bull)', np.round(o, 4), 'mean of the mixes', round(float((w*v).sum()), 1), 'cases at those odds', round(float(np.dot(o, s.v3)), 1), 'edges', (s.v3[0]+s.v3[1])/2, (s.v3[1]+s.v3[2])/2)
        both = [k for k in GROUPS]; print('   bull mixes with petrelintide high', round(float(w[(near == 2) & (ix[0] == 2)].sum()/max(o[2], 1e-9)), 3))
        L_ = list(GROUPS); at = {}; n = len(L_)+1; rows = np.array([[2 if j < i else 1 for i in range(n)] for j in range(len(L_))]); alone = np.array([[2 if j == i else 1 for i in range(len(L_))] for j in range(len(L_))]); ix2 = np.hstack([rows, alone]); s.run(*s.pick({k: ix2[j] for j, g in enumerate(GROUPS.values()) for k in g.split()}, np.zeros(ix2.shape[1], int)+1), ix2.shape[1]); u = s.value('val'); st = [[NAMES[k], float(u[i+1]-u[i]), float(u[n+i]-u[0])] for i, k in enumerate(L_)]
        for a in st: print('   step', a[0], round(a[1], 1), 'alone', round(a[2], 1))
        (OUT/'odds.json').write_text(json.dumps(dict(odds=o, base=float(u[0]), bull=float(u[n-1]), steps=st, mean=float((w*v).sum()), all_seven=.25**7))); return
    _, w, v = mixes(GROUPS, s.odds, True); s.check_ranges(ranges(w, v)); ix, w, v = mixes(GROUPS, s.odds); z = ranges(w, v); o = np.argsort(v); c = np.cumsum(w[o]); q = lambda p: float(v[o][np.searchsorted(c, p)])
    print('   strict', {k: np.round(x, 2) for k, x in z.items() if k != 'limited'}, s.signal(z)); print('   spread of the mixes: 10th, 50th, 90th', [round(q(p)) for p in (.1, .5, .9)], 'chance of less than the price', round(float(w[v < s.price].sum()), 3))
    _, w1, v1 = mixes(GROUPS, np.array([.25, .5, .25])); z1 = ranges(w1, v1); print('   the same with 25 / 50 / 25 in each group', round(z1['weighted'], 1), np.round(z1['start'], 1), s.signal(z1))
    if '--tests' in sys.argv:
        for a, b in (('price', 'patients'), ('patients', 'petrelintide'), ('petrelintide', 'combination'), ('petrelintide', 'board'), ('petrelintide', 'price')):
            h = {k: x for k, x in GROUPS.items() if k not in (a, b)}; h[a+'+'+b] = GROUPS[a]+' '+GROUPS[b]; _, w, v = mixes(h, s.odds); y = ranges(w, v); print('   tie', a, 'and', b, np.round(y['weighted'], 1), np.round(y['start'], 1), s.signal(y))
        return
    s.write(z, WHY); (OUT/'strict_extra.json').write_text(json.dumps(dict(p10=q(.1), p50=q(.5), p90=q(.9), below=float(w[v < s.price].sum()), own=[z1['weighted'], *z1['start']])))
if __name__ == '__main__': big_stack(main)
