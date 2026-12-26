"""Cross-check of the case odds. Puts each shock, alone and together, through the base case, weighs the results by my rough odds and
solves for the bear odds that give the same weighted value. Writes data/odds_check.csv. Run: python3 companies/CAI/odds.py"""
import csv, itertools, tempfile
import sensitivity as S
from sensitivity import se, sc, cfg, Model, recalc, load_workbook, ROOT
from fair_multiple import look, peers
RATIO = peers(ROOT/'companies/CAI/data/processed/industry_peers.csv')[0]
ODDS = {'tissue': .20, 'blood': .10, 'theft': .20, 'settlement': .15}; FAIL = .15; BULL = .20; B = ('Base',)
CUT = [1, 1, 1, .99, .90, .81, .74, .72, .72, .72, .72]            # tissue price against base: next Medicare reset, 15% a year cap
LOST = [1, .95, .88, .85, .85, .85, .85, .85, .85, .85, .85]        # cases against base after a confirmed theft
def costs(path): return [se(k, lambda a, j: a*path[j], B, 0) for k in ('sm', 'ga', 'rd')]
def shock(names):
    f = []; c = [1.0]*11
    if 'tissue' in names: f.append(se('ts_p', lambda a, j: a*CUT[j], B, 0)); c = [x*(1 if j < 4 else .95 if j == 4 else .90) for j, x in enumerate(c)]
    if 'blood' in names: f.append(se('bl_p', lambda a, j: 2500, B))
    if 'theft' in names: f += [se('ts_n', lambda a, j: a*LOST[j], B, 0), se('bl_n', lambda a, j: a*LOST[j], B, 0), se('oneoff', lambda a, j: a+{1: 30, 2: 15}.get(j, 0), B)]; c = [x*(1 if j < 2 else .95 if j == 2 else .90) for j, x in enumerate(c)]
    if 'settlement' in names: f.append(se('oneoff', lambda a, j: a+(85 if j == 2 else 0), B))
    return f+costs(c), 0 if 'tissue' in names else 1
TS = [52.6, 219, 235, 247, 257, 265, 271, 277, 282, 287, 292]; BL = [12.4, 57, 68, 78, 87, 95, 102, 108, 113, 118, 123]
def fail():   # no shock: growth halves, price stays flat, costs are cut to 88% of base from 2029
    f = [se('ts_n', lambda a, j: TS[j], B, 0), se('bl_n', lambda a, j: BL[j], B, 0), se('ts_p', lambda a, j: min(a, 4451), B, 0)]
    return f+costs([1, 1, 1]+[.88]*8), 0
def value(fs, mid):
    """base value; the terminal margin follows the case's own final year plus one point, as in the base case, floor 4%. The 2031 sale multiple follows the formula of 26 December 2026 for the state's own
    growth and margins: in full (mid = 1), or 0.8 of it for a tissue price cut or plain failure (mid = 0), as in the bear case.
    New shares fetch no more than the state itself is worth, as in the model"""
    tm = None; x = None; worth = None
    for _ in range(6):
        c = cfg(); [f(c) for f in fs]; s = {x[0]: x[4] for x in c['scalars']}
        if fs and x is not None: sc('exit_metric', [2, 2, 1])(c); sc('exit_s5', [s['exit_s5'][0], x, 6])(c)
        if fs and worth is not None:
            m = S.module(); old = m.PXN['Base']; new_ = [min(a, worth*1.105**(j+2.02)/c['price']) for j, a in enumerate(old, 1)]      # years from today to the end of 2029, 2030 and 2031, as in the model
            se('px_new', lambda a, j: new_[j-3] if j in (3, 4, 5) else a, B)(c); se('buyback', lambda a, j: a*new_[j-3]/old[j-3] if j in (3, 4, 5) else a, B)(c)
        if tm is not None: sc('tm', [s['tm'][0], tm, s['tm'][2]])(c)
        mod = Model(c); p = tempfile.mkdtemp()+'/t.xlsx'; meta = mod.build(p); recalc(p); w = load_workbook(p, data_only=True); V = meta['V']; ws = w['Base']; R = meta['R']['Base'] if 'Base' in meta['R'] else meta['R']; g = lambda k, y=10: ws[f"{meta['col'][f'fy{y}']}{R[k]}"].value
        new = max(.04, round(g('ebit')/g('rev')+.01, 3)); vals = [w['Valuation'].cell(V['val'], k).value for k in (2, 3, 4)]; r = look(g('rev', 5)/g('rev', 4)-1, g('rev', 6)/g('rev', 5)-1, g('gp', 5)/g('rev', 5), g('ebit', 5)/g('rev', 5), RATIO); nx = round(r['middle' if mid else 'bear'], 3)
        if not fs or (tm == new and x == nx and abs(vals[1]-worth) < .02): break
        tm, x, worth = new, nx, vals[1]
    return vals, tm, x
if __name__ == '__main__':
    (be, ba, bu), _, _ = value([], 1); rows = [('none', 0, ba, '')]; none = 1.0
    for q in ODDS.values(): none *= 1-q
    tot = {0: none, 1: 0, 2: 0}; av = {0: ba*none, 1: 0, 2: 0}
    for n in (1, 2, 3, 4):
        for c in itertools.combinations(ODDS, n):
            p = 1.0
            for k, q in ODDS.items(): p *= q if k in c else 1-q
            v, tm, x = value(*shock(c)); rows.append((' + '.join(c), p, v[1], tm)); tot[min(n, 2)] += p; av[min(n, 2)] += p*v[1]; print(c, round(p, 4), round(v[1], 2), tm, x, flush=True)
    v, tm, x = value(*fail()); vf = v[1]; print('plain failure', round(vf, 2), tm, x)
    live = 1-FAIL; tree = FAIL*vf+live*(av[1]+av[2])+(live*none-BULL)*ba+BULL*bu; pb = (BULL*bu+(1-BULL)*ba-tree)/(ba-be)
    print('case values', be, ba, bu, '| one shock', tot[1], av[1]/tot[1], '| two or more', tot[2], av[2]/tot[2], '| tree', tree, '| matching bear odds', pb)
    with open(ROOT/'companies/CAI/data/odds_check.csv', 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['state', 'odds', 'value_per_share', 'terminal_margin']); w.writerows([('no shock (base)', round(none*live-BULL, 4), round(ba, 2), ''), ('no shock (bull)', BULL, round(bu, 2), '')]+[(a, round(b*live, 4), round(c, 2), d) for a, b, c, d in rows[1:]]+[('plain failure', FAIL, round(vf, 2), tm), ('all states weighted', 1, round(tree, 2), ''), ('bear odds that match', round(pb, 4), round(be, 2), '')])
