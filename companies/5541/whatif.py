"""One change at a time, with calc.py. Writes data/processed/reruns.json, which PartsValue shows. Run after a build, then build again. --dry writes nothing."""
import json, sys
from pathlib import Path
H = Path(__file__).resolve().parent; sys.path.insert(0, str(H))
import calc as C, inputs as I
R = json.loads((H/'data/processed/results.json').read_text()); PX = R['price']; O = I.S['prob'][3]
def go(ch=None, odds=O, me=None): return C.ranges([C.pick(i, ch) for i in range(3)], odds, me)
sig = lambda r: 'Buy more' if PX <= r['start'][0] else 'Start buying' if PX <= r['start'][1] else 'Watch' if PX <= 1.25*r['start'][1] else 'Avoid'
all_ = lambda v: [v]*3
flat = lambda x: [round(x*1.02**max(0, k-3), 1) for k in range(11)]
scale = lambda f: (lambda v, i: [v[0]]+[x*f for x in v[1:]])
T = [('now', 'Model as it stands', {}, {}),
 ('ni_spot', 'Nickel stays at today\'s 14,880, then rises with costs, all cases', dict(lme=lambda v, i: flat(14880)), {}), ('ni_up', 'Nickel 10% higher in every case from FY28', dict(lme=scale(1.1)), {}), ('ni_dn', 'Nickel 10% lower in every case from FY28', dict(lme=scale(.9)), {}),
 ('ore_old', 'Ore price back to its 2022 to 2024 link to nickel from FY28, all cases', dict(ratio=lambda v, i: [v[0]]+[.00152]*10), {}), ('ore_now', 'Ore keeps today\'s link to nickel, all cases', dict(ratio=lambda v, i: [.00228]*11), {}),
 ('disc0', 'No discount for the minority stakes', dict(disc=0.0), {}), ('disc45', 'Discount of 45%, the top of the studies', dict(disc=.45), {}), ('mine4', 'Mine stakes at half of my value (discount of 62.5%)', dict(disc=.625), {}),
 ('shut28', 'The board shuts the smelter in FY28, bear and base', dict(yc=[2028, 2028, 2099]), {}), ('shut2', 'The smelter shuts two years later than I assume, bear and base', dict(yc=[2032, 2033, 2099]), {}), ('shut4', 'Four years later', dict(yc=[2034, 2035, 2099]), {}), ('nobull', 'Matte works no better in the bull case than in the base case; the plant shuts in FY31', dict(sav=[.10, .35, .35], yc=[2030, 2031, 2031], vol=lambda v, i: v if i < 2 else [1956, 3800]+[4500]*9), {}),
 ('clo+', 'Closing costs 50% more', dict(clo=lambda v, i: v*1.5), {}), ('clo-', 'Closing costs half as much', dict(clo=lambda v, i: v*.5), {}), ('fix+', 'Fixed cost of the plant 15% higher', dict(fixp=3800*1.15), {}), ('fix-', 'Fixed cost of the plant 15% lower', dict(fixp=3800*.85), {}),
 ('nod0', 'No nodule work in any case', dict(pn=0.0), {}), ('nod1', 'Nodule work certain where it beats closing, on my terms', dict(pn=1.0), {}), ('nodm', 'Same odds, but PAMCO earns half on top of cost instead of 8% to 15%', dict(mk=.5), {}), ('nod1m', 'Nodule work certain and earning half on top of cost', dict(pn=1.0, mk=.5), {}), ('nodpay', 'PAMCO pays the whole refit and gets nothing back', dict(share=0.0, rec=0.0), {}),
 ('cash80', 'Cash and the other stakes counted at 80%, because the board keeps them', dict(cash=18073-.2*(18073-1131), sowa=lambda v, i: v*.8, amita=2058*.8, nac=1273*.8, mir=lambda v, i: v*.8), {}),
 ('yen', 'Yen at 140 per dollar from FY28', dict(fx=140), {}), ('r8', 'Discount rate 8%', dict(wacc=.08), {}), ('r12', 'Discount rate 12%', dict(wacc=.12), {}),
 ('odds1', 'Bull odds 10%, bear 45%', {}, dict(odds=(.45, .45, .10))), ('odds2', 'Bull odds 30%, bear 25%', {}, dict(odds=(.25, .45, .30))), ('me0', 'No odds on the big idea', {}, dict(me=0.0)), ('me5', 'Big idea at 5%', {}, dict(me=.05))]
if __name__ == '__main__':
    out = []
    for k, lab, ch, kw in T:
        r = go(ch, **kw); d_ = dict(r, start=[r['start'][0], r['topd']]); out.append(dict(key=k, label=lab, cases=[round(x, 1) for x in r['cases']], weighted=round(r['weighted'], 1), fair=round(r['fair'], 1), start=[round(x, 1) for x in r['start']], signal=sig(r), signal_div=sig(d_))); print(f"{k:8s}", out[-1]['cases'], 'w', out[-1]['weighted'], 'start', out[-1]['start'], out[-1]['signal'], '| with dividends', out[-1]['signal_div'])
    n = go(); Z = R['zone']; V = R['V']; print('p5', round(n['p5'], 1), V['p5']['W'], 'dv', round(n['dv'], 1), [round(C.run(i)['p5'], 1) for i in range(3)], V['p5'], [round(C.run(i)['dps'], 1) for i in range(3)], [round(C.run(i)['cash5']) for i in range(3)])
    bad = max(abs(n['weighted']-V['val']['W']), abs(n['start'][0]-Z['start'][0]), abs(n['start'][1]-Z['start'][2]), abs(n['more'][0]-Z['more'][0])); print('largest gap to the workbook', round(bad, 2)); assert bad < 5 or '--dry' in sys.argv, 'calc.py does not reproduce the workbook'
    lab = lambda r: sig(r)
    print('nickel change for each signal (all cases, from FY28):', [(round(f, 2), lab(go(dict(lme=scale(f))))) for f in (.7, .75, .8, .85, .9, .95, .98, 1, 1.05, 1.1, 1.2, 1.3)])
    print('bull odds (bear takes the rest of 55%):', [(round(b, 2), lab(go(odds=(.55-b, .45, b)))) for b in (0, .05, .10, .15, .18, .2, .25, .3, .4)])
    if '--dry' not in sys.argv: (H/'data/processed/reruns.json').write_text(json.dumps(dict(rows=out), indent=1))
