"""Reruns the model with one input changed at a time and prints value per share [bear, base, bull, weighted].
Source of the hand-entered sensitivity table in memo.md. Writes data/sensitivity.csv. Run: python3 companies/CAI/sensitivity.py"""
import sys, tempfile, importlib.util
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT/'shared/scripts'))
from modelkit import Model; from recalc import recalc; from openpyxl import load_workbook; from fair_multiple import look, peers
D = tempfile.mkdtemp()+'/'; N = ('Bear', 'Base', 'Bull')
OUT = []; RATIO = peers(ROOT/'companies/CAI/data/processed/industry_peers.csv')[0]
def module(): sp = importlib.util.spec_from_file_location('m', ROOT/'companies/CAI/model.py'); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
def cfg(): return module().config()
def build(fs):
    c = cfg(); [f(c) for f in fs]; m = Model(c); p = D+'t.xlsx'; meta = m.build(p); recalc(p); return c, meta, load_workbook(p, data_only=True)
def follow(meta, b, c, ratio):
    """the 2031 multiples, the long-run margin and the price of new shares that the rule gives for the changed inputs"""
    out = {}; eb, s5, tm, px = [6, 0, 0], [0, 3, 6], [], {}
    for i, n in enumerate(N):
        R = meta['R'][n] if n in meta['R'] else meta['R']; g = lambda k, y=5: b[n][f"{meta['col'][f'fy{y}']}{R[k]}"].value
        x = look(g('rev')/g('rev', 4)-1, g('rev', 6)/g('rev')-1, g('gp')/g('rev'), g('ebit')/g('rev'), ratio); u = x['bear' if n == 'Bear' else 'middle']
        if n == 'Bear': s5[0] = round(u, 2)
        else: eb[i] = round(round(u, 2)*g('rev')/g('ebitda_adj'), 2)
        o = g('ebit', 10)/g('rev', 10); tm.append(max(.04, round(o+(.01 if n == 'Base' else 0), 3))); w = b['Valuation'].cell(meta['V']['val'], i+2).value; pr = c['price']
        q = next(z for z in c['series'] if z[0] == 'px_index')[4][n]; k = next(z for z in c['scalars'] if z[0] == 'wacc')[4]; px[n] = [1, 1, 1, *[min(q[y], max(.05, w*(1+k)**(y+.02)/pr)) for y in (3, 4, 5)], *[1]*5]
    return eb, s5, tm, px
def run(name, *fs, ratio=None, keep=False):
    """keep: the 2031 multiples stay as in the model, for tests that change the multiples themselves"""
    c, meta, b = build(fs); ratio = ratio or RATIO; old = None
    for _ in range(5):
        if name == 'As built': break
        eb, s5, tm, px = follow(meta, b, c, ratio); new = (() if keep else (eb, s5, tm)); w = b['Valuation'].cell(meta['V']['val'], 5).value
        if old == new and abs(w-was) < .01: break
        old, was = new, w; x = [] if keep else [sc('exit_eb5', eb), sc('exit_s5', s5), sc('tm', tm)]; zero = any(z[0] == 'buyback' and all(max(-v, 0) == 0 for v in z[4]['Base']) for z in c['series'])
        def money(c, px=px):
            f = {n: v for n, v in next(z for z in c['series'] if z[0] == 'px_new')[4].items()}
            for i, z in enumerate(c['series']):
                if z[0] == 'buyback': y = list(z); y[4] = {n: [v*px[n][j]/f[n][j] if v < 0 else v for j, v in enumerate(q)] for n, q in z[4].items()}; c['series'][i] = tuple(y)
                if z[0] == 'dividend': y = list(z); y[4] = {n: [v*px[n][j]/f[n][j] for j, v in enumerate(q)] for n, q in z[4].items()}; c['series'][i] = tuple(y)
                if z[0] == 'px_new': y = list(z); y[4] = px; c['series'][i] = tuple(y)
        c, meta, b = build([*fs, *x, money])
    w = b['Valuation']; V = meta['V']; zs = b['BuyZone']; Z = meta['zone']; price = c['price']; X = {z[0]: z[4] for z in c['scalars']}; s2 = [round(zs[f"C{Z[k]}"].value, 2) for k in ('sBear', 'sBase', 'sBull')]
    v = [round(w.cell(V['val'], k).value, 2) for k in (2, 3, 4, 5)]; s = [round(zs[f'{x}{Z["start"]}'].value, 2) for x in 'BCD']; mo = [round(zs[f'{x}{Z["more"]}'].value, 2) for x in 'BCD']
    sig = 'Buy more' if price <= mo[2] else 'Start buying' if price <= s[2] else 'Watch' if price <= 1.25*s[2] else 'Avoid'; OUT.append([name, *v, *s, *mo, sig, *s2]); print(f'{name:70}', v, 'start', s, 'more', mo, sig, 'x', s2, flush=True)
def sc(k, v):
    def f(c):
        for i, x in enumerate(c['scalars']):
            if x[0] == k: y = list(x); y[4] = v; c['scalars'][i] = tuple(y)
    return f
def se(k, fn, cases=N, y0=1):
    def f(c):
        for i, x in enumerate(c['series']):
            if x[0] == k:
                y = list(x); v = x[4] if isinstance(x[4], dict) else {n: x[4] for n in N}; y[4] = {n: [fn(a, j) if n in cases and j >= y0 else a for j, a in enumerate(q)] for n, q in v.items()}; c['series'][i] = tuple(y)
    return f
def ramp(total, years):  # reaches the full change after some years
    return lambda a, j: a*(1+total*min(1, j/years))
def fr(o):
    def f(c): c['frontier']['my_odds'] = o
    return f
def gift(c):  # the new shares bring nothing: the money raised leaves again as a payout in the same year
    b = next(x for x in c['series'] if x[0] == 'buyback')[4]; c['series'].append(('dividend', 'Money raised, paid out again', '$m', 'm', {n: [max(0, -v) for v in b[n]] for n in N}, 'Test', 'Test'))
def runs():
    run('As built')
    run('Odds: bear 5 points lower, bull 5 higher', sc('prob', [PB-.05, .8-PB, .25])); run('Odds: bear 5 points lower, base 5 higher', sc('prob', [PB-.05, .85-PB, .20]))
    run('Odds: bear 5 points higher, base 5 lower', sc('prob', [PB+.05, .75-PB, .20])); run('Odds: bear 5 points higher, bull 5 lower', sc('prob', [PB+.05, .8-PB, .15]))
    run('Odds: 20% bear, 50% base, 30% bull', sc('prob', [.2, .5, .3])); run('Big idea: odds 0%', fr(0)); run('Big idea: odds 5%', fr(.05)); run('Big idea: odds 6%', fr(.06))
    run('Cases grow 3.5 points a year faster to FY31 (base)', se('ts_n', lambda a, j: a*1.0315**min(j, 5), ('Base',)), se('bl_n', lambda a, j: a*1.0315**min(j, 5), ('Base',)))
    run('2027 cases +18%, not +21% (base)', se('ts_n', lambda a, j: a*281/288.5, ('Base',)), se('bl_n', lambda a, j: a*281/288.5, ('Base',)))
    run('Cases grow 2.5 points a year faster to FY31 (base)', se('ts_n', lambda a, j: a*1.0225**min(j, 5), ('Base',)), se('bl_n', lambda a, j: a*1.0225**min(j, 5), ('Base',)))
    run('Cases grow 2.5 points a year slower to FY31 (base)', se('ts_n', lambda a, j: a/1.0225**min(j, 5), ('Base',)), se('bl_n', lambda a, j: a/1.0225**min(j, 5), ('Base',)))
    run('Tissue price up 2 points a year more (base)', se('ts_p', lambda a, j: a*1.02**j, ('Base',))); run('Tissue price 2 points a year less (base)', se('ts_p', lambda a, j: a*.98**j, ('Base',)))
    run('Prices 10% higher from 2027 (base)', se('ts_p', lambda a, j: a*1.10, ('Base',)), se('bl_p', lambda a, j: a*1.10, ('Base',)))
    run('Blood price stays at 2,500 (base)', se('bl_p', lambda a, j: 2500, ('Base',))); run('Every payer follows the blood rate, 3,580 (base)', se('bl_p', lambda a, j: 3580 if j > 1 else 3200, ('Base',)))
    run('Running costs 5% lower by FY30 (base)', *[se(k, ramp(-.05, 4), ('Base',)) for k in ('sm', 'ga', 'rd')]); run('Running costs 5% higher by FY30 (base)', *[se(k, ramp(.05, 4), ('Base',)) for k in ('sm', 'ga', 'rd')])
    run('Stock pay stays at 6.7% of sales (all)', se('sbc_pct', lambda a, j: .067)); run('Stock pay falls to 4.1% by FY36, as first modelled (base)', se('sbc_pct', lambda a, j: [.067, .063, .059, .055, .052, .049, .047, .045, .043, .042, .041][j], ('Base',)))
    LAB = lambda k, t, b_, cases: [se('ts_c', lambda a, j: a*(1+t*min(1, j/5)), cases), se('bl_c', lambda a, j: a*(1+b_*min(1, j/5)), cases)]
    TS = [1, .992, .976, .96, .944, .928, .912, .90, .888, .876, .864]; BL = [1, .957, .914, .876, .838, .805, .773, .746, .724, .703, .686]; B = ('Base',)
    run('Cost per test: old savings back in the base, 7% tissue and 19% blood', se('ts_c', lambda a, j: a*TS[j], B), se('bl_c', lambda a, j: a*BL[j], B))
    run('Cost per test: half of the old savings (base)', se('ts_c', lambda a, j: a*(1+TS[j])/2, B), se('bl_c', lambda a, j: a*(1+BL[j])/2, B))
    run('Cost per test: flat in every case, bull too', se('ts_c', lambda a, j: 1135, ('Bull',)), se('bl_c', lambda a, j: 2345, ('Bull',)))
    run('Cost per test: up 5% by 2027 and flat after (base)', se('ts_c', lambda a, j: a*1.05, B), se('bl_c', lambda a, j: a*1.05, B))
    run('Blood test starts at 2,140 and tissue at 1,183, same total (base, bull)', se('ts_c', lambda a, j: a*1183/1135, ('Base', 'Bull'), 0), se('bl_c', lambda a, j: a*2140/2345, ('Base', 'Bull'), 0))
    run('As first split, blood 1,850 and tissue 1,250, flat (base)', se('ts_c', lambda a, j: 1250, B, 0), se('bl_c', lambda a, j: 1850, B, 0))
    run('Industry ratio 1.0', ratio=1.0); run('Industry ratio 1.12, the ten named before', ratio=1.12); run('Industry ratio 1.50, with Illumina and Agilent', ratio=1.5); run('Industry ratio 0.76, past medical laboratories', ratio=.76)
    M = lambda be, ba, bu: (sc('exit_metric', [2, 2, 2]), sc('exit_s5', [be, ba, bu])); U = [UB, UM, UU]
    run("The second reader's multiples: 1.8, 4.0 and 5.8 times sales", *M(1.8, 4.0, 5.8), keep=True); run('Quest, Labcorp and NeoGenomics for the base: 1.0, 2.43 and 4.71 times sales', *M(1.0, 2.43, 4.71), keep=True); run('Base alone at 2.43 times sales', *M(UB, 2.43, UU), keep=True)
    for q in (1.1, 1.05, .95, .9, .75): run(f'2031 multiples {abs(q-1):.0%} {"higher" if q > 1 else "lower"} (all)', *M(*[a*q for a in U]), keep=True)
    run('Bear alone at 1.0 times sales', *M(1.0, UM, UU), keep=True)
    run('No new shares sold', se('buyback', lambda a, j: max(a, 0), N)); run('The same new shares, nothing received', gift)
    run('Exit value only, no cash flow model', sc('w_dcf', 0), sc('w_exit', 1)); run('Cash flow model only', sc('w_dcf', 1), sc('w_exit', 0))
    run('Discount rate 9%', sc('wacc', .09)); run('Discount rate 12%', sc('wacc', .12))
    run('No tax losses usable (all)', sc('nol0', [0, 0, 0])); run('Justice Department settlement of 300 (base)', se('oneoff', lambda a, j: a+(300 if j == 2 else 0), ('Base',)))
    run('No relapse or screening tests at all (base)', se('cf_n', lambda a, j: 0, ('Base',)), se('dt_n', lambda a, j: 0, ('Base',)))
    import csv
    with open(ROOT/'companies/CAI/data/sensitivity.csv', 'w', newline='') as f: w = csv.writer(f); w.writerow(['change', 'bear', 'base', 'bull', 'weighted', 'start_from', 'start_middle', 'start_to', 'more_from', 'more_middle', 'more_to', 'signal', 'multiple_bear', 'multiple_base', 'multiple_bull']); w.writerows(OUT)
import json; _r = json.load(open(ROOT/'companies/CAI/data/processed/results.json'))['zone']; UB, UM, UU = [_r[k][1] for k in ('sBear', 'sBase', 'sBull')]
PB = next(x for x in cfg()['scalars'] if x[0] == 'prob')[4][0]
if __name__ == '__main__': runs()
