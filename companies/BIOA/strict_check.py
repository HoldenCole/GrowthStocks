"""Strict test for BIOA. Other companies on the list tie many inputs together in each case, so a strict run draws them apart.
Here the three cases are ends of one tree. Every step already has its own odds, so nothing is left to untie.
1. Walks every end of the tree one by one (rival trial, eye trial, board, second use, buyer, launch size) and adds up odds x value. It must give the headline.
2. Then moves eight judged inputs apart, each low / as modelled / high by the evidence in data/spot_check.md (odds 25/50/25), to show how wide the answer is. That is shown, not used.
Writes strict.json and data/processed/strict_after.json."""
import itertools, json, time
from pathlib import Path
import independent_check as C
I = C.X.I; HERE = Path(__file__).parent
def ends(i, w=None):
    """List of (odds, value today) for every single end."""
    w = i['wacc'] if w is None else w; d = C.value(i, w, True); g = 1+w; pl = i['plat']/C.X.SHARES; o = d['out']; out = []
    def drug_win(k, p, add):
        x = o[k]; t = x['td']; out.append((p*i['q_to'], x['buy']/g**(t+i['gap'])+pl+add)); n = p*(1-i['q_to']); out.append((n*i['q_lic'], x['partps']/g**t+pl+add)); out.append((n*(1-i['q_lic']), x['solops']/g**t+pl+add))
    def rest(p, add=0.0):
        drug_win('eye', p*i['p_eye'], add); f = p*(1-i['p_eye']); out.append((f*i['q_stop'], d['v'][1]+add)); go = f*(1-i['q_stop'])
        drug_win('sec', go*i['p_sec'], add); out.append((go*(1-i['p_sec']), d['v'][0]+add))
    a = i['p_art']; out.append((a*i['q_to'], d['to_a'])); part = a*(1-i['q_to'])*i['q_part']; rest(part, i['lic']/(C.X.SHARES*(1+i['staff']))/g); rest(1-a*i['q_to']-part); return out
MOVES = {'p_eye': (.13, .22, .355), 'p_art': (.05, .15, .25), 'p_sec': (.15, .25, .314), 'q_stop': (.21, .25, .30), 'q_to': (.20, .30, .40), 'to': (500, 950, 1800), 'pay': (.51, .71, .87), 'cost': (.9, 1.0, 1.1)}
def mixes():
    v = []
    for m in itertools.product(range(3), repeat=len(MOVES)):
        k = {a: b[j] for (a, b), j in zip(MOVES.items(), m)}; c = k.pop('cost'); k['cost'] = [I['cost'][0]]+[x*c for x in I['cost'][1:]]; p = 1
        for j in m: p *= (.25, .5, .25)[j]
        v.append((C.value(C.ch(**k))[1], p))
    return sorted(v)
if __name__ == '__main__':
    E = ends(I); tot = sum(p for p, _ in E); val = sum(p*v for p, v in E); assert abs(tot-1) < 1e-9 and abs(val-C.value(I)[1]) < 1e-9, (tot, val)
    lo, top = C.rng(I); more = .75*C.value(I, I['wacc']+.02)[1]; up = sum(p for p, v in E if v > C.PRICE)
    print(len(E), 'ends, odds', round(tot, 6), 'value', round(val, 4), '| chance of an end worth more than the price today', round(up, 3)); [print(f'{p:.4f} {v:7.2f}') for p, v in sorted(E, key=lambda x: -x[1])]
    t = time.time(); M = mixes(); q = lambda z: next(v for j, (v, _) in enumerate(M) if sum(p for _, p in M[:j+1]) >= z) ; mean = sum(v*p for v, p in M); ab = sum(p for v, p in M if v > C.PRICE)
    r = dict(n=len(M), mean=round(mean, 2), lo10=round(q(.10), 2), hi90=round(q(.90), 2), above=round(ab, 3), up=round(up, 3), dbl=round(sum(p for p, v in E if v >= 2*C.PRICE), 3)); print(r, round(time.time()-t, 1), 's'); (HERE/'data/processed/strict_after.json').write_text(json.dumps(r))
    (HERE/'strict.json').write_text(json.dumps(dict(weighted=round(val, 2), start=[round(lo, 2), round(top, 2)], more=[round(min(more, lo), 2), round(lo, 2)], why='The three cases are ends of one tree, and each step in it already has its own odds. So the strict figure is the same as the headline.'), indent=1))
