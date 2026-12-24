"""Stricter test for 5541. Inputs that nothing ties together are drawn apart, each with the case odds: five lines, 3^5 = 243 mixes. Runs on calc.py, which reproduces the workbook. Writes strict.json. Run after a rebuild. --tests tries other ties and writes nothing."""
import copy, itertools, json, sys
from pathlib import Path
H = Path(__file__).resolve().parent; sys.path.insert(0, str(H))
import calc as C, inputs as I
G = dict(market='lme ratio fx',                                            # one nickel market moves both the mines and the smelter
         mines='sap_rt sap_tg lim_tg resx ren roy_rt roy_tg div0',         # ore in the ground, permits and Philippine royalties
         smelter='vol sav yc clo wcl land lean sell r_oth g_oth',          # does matte work, when does the board shut it, at what cost
         nodules='pn yd refit share nv fee mk rec nl absb',                # US permit, TMC's money and contract terms
         stakes='sowa mir')                                                # unlisted holdings
O = I.S['prob'][3]; R = json.loads((H/'data/processed/results.json').read_text())
def mixes(groups):
    P = [C.pick(i) for i in range(3)]; vary = {k for i in (0, 2) for d in (0, 1) for k in P[1][d] if P[i][d][k] != P[1][d][k]}-{'prob'}; have = {k for g in groups for k in g.split()}; assert vary <= have, vary-have
    for z in itertools.product(range(3), repeat=len(groups)):
        s, y, o = copy.deepcopy(P[1]); w = 1
        for g, i in zip(groups, z):
            w *= O[i]
            for k in g.split(): d, q = (s, 0) if k in s else (y, 1); d[k] = copy.deepcopy(P[i][q][k])
        if s['yc'] == 2099:                                                # matte works, but if nickel or ore still leaves a loss the board shuts the plant after two more years, where that is worth more
            t = copy.deepcopy(s); t['yc'] = 2032
            if C.run(0, sy=(t, y, o))['ps'] > C.run(0, sy=(s, y, o))['ps']: s = t
        yield (s, y, o), w
def test(groups):
    m = list(mixes(groups)); assert abs(sum(w for _, w in m)-1) < 1e-9; return C.ranges([a for a, _ in m], [w for _, w in m]), sorted(zip([C.run(0, sy=a)['ps'] for a, _ in m], [w for _, w in m]))
if __name__ == '__main__':
    base = C.ranges([C.pick(i) for i in range(3)], O); Z = R['zone']; assert max(abs(base['weighted']-R['V']['val']['W']), abs(base['start'][0]-Z['start'][0]), abs(base['start'][1]-Z['start'][2]), abs(base['more'][0]-Z['more'][0])) < 5, 'published figures not reproduced'
    r, dist = test(list(G.values())); print('strict', {k: v for k, v in r.items() if k != 'cases'}); c = 0
    for v, w in dist:
        for q in (.1, .25, .5, .75, .9):
            if c < q <= c+w: print(f'  {q:.0%} of outcomes are below {v:,.0f}')
        c += w
    print('  chance a mix is worth more than the price:', round(sum(w for v, w in dist if v > R['price']), 3), '| more than the bull case:', round(sum(w for v, w in dist if v >= base['cases'][2]), 3))
    if '--tests' in sys.argv:
        g = G; [print(k, {a: (round(b) if isinstance(b, float) else [round(x) for x in b]) for a, b in test(v)[0].items() if a in ('weighted', 'start', 'more')}) for k, v in (('smelter and nodules tied', [g['market'], g['mines'], g['smelter']+' '+g['nodules'], g['stakes']]), ('nickel market and smelter tied', [g['market']+' '+g['smelter'], g['mines'], g['nodules'], g['stakes']]), ('nickel price apart from ore ratio', ['lme fx', 'ratio', g['mines'], g['smelter'], g['nodules'], g['stakes']]))]
    else: (H/'strict.json').write_text(json.dumps(dict(weighted=round(r['weighted'], 2), start=[round(x, 2) for x in r['start']], more=[round(x, 2) for x in r['more']], why='The nickel market, the mines, the smelter, the nodule work and the unlisted stakes are drawn apart, not all from the same case.'), indent=1))
