"""Odds count for PODD. The rule is in data/spot_check.md and was written before any value was seen.
Reads data/processed/odds_all.csv (every device maker and year), writes odds_rule.csv and odds_moves.csv."""
import csv
from pathlib import Path
P = Path(__file__).parent/'data/processed'; NUM = ('start', 's0', 'g3', 'org3', 'end', 's1', 'bought', 'g', 'next', 'm0', 'm1')
R = [{k: (float(v) if k in NUM and v != '' else (None if k in NUM else v)) for k, v in r.items()} for r in csv.DictReader(l for l in open(P/'odds_all.csv') if not l.startswith('#'))]
SKIP = {'INSULET': 'the company itself', 'Enovis': 'made pumps and welding gear at its start year'}
def run(lo=500, hi=7000, g=.15, cut=(.055, .12), first=True, minyr=3, div=3, loss=True, keep=lambda r: True):
    out = []; seen = set()
    for r in R:
        if any(k in r['name'] for k in SKIP) or not (lo <= r['s0'] <= hi and r['org3'] >= g) or r['g'] is None or not keep(r): continue
        yrs = r['end']-r['start']; gone = r['lastfiled'] < '2026-01-01'
        if (yrs < minyr and not gone) or (first and r['name'] in seen): continue
        gr = (max(1, r['s1']-r['bought']/div)/r['s0'])**(1/yrs)-1 if yrs else None
        if gr is None: continue
        seen.add(r['name']); c = 'Bear' if gr < cut[0] else 'Base' if gr < cut[1] else 'Bull'
        if loss and c == 'Bull' and r['m1'] is not None and r['m1'] < 0: c = 'Base'
        out.append((r, gr, c))
    return out
def share(out): n = len(out); return n, [sum(x[2] == c for x in out)/n for c in ('Bear', 'Base', 'Bull')]
MERGED = ('ICU', 'Integer', 'LivaNova', 'MASIMO', 'Wright')
MOVES = [('The rule', {}), ('Size from $1bn (only 10 companies, so the rule lowers the line)', dict(lo=1000)), ('Size from $700m', dict(lo=700)), ('Size from $400m', dict(lo=400)), ('Growth before of 10% or more', dict(g=.10)), ('Growth before of 20% or more', dict(g=.20)),
    ('Lines at 4% and 12%', dict(cut=(.04, .12))), ('Lines at 7% and 12%', dict(cut=(.07, .12))), ('Lines at 5.5% and 10.5%', dict(cut=(.055, .105))), ('Lines at 5.5% and 13.5%', dict(cut=(.055, .135))),
    ('Every start year, not only the first', dict(first=False)), ('Bought sales at 2 times sales', dict(div=2)), ('Bought sales not taken off', dict(div=1e9)), ('No rule for losses', dict(loss=False)),
    ('Without five that grew by merging before the start (ICU, Integer, LivaNova, Masimo, Wright)', dict(keep=lambda r: not any(m in r['name'] for m in MERGED))), ('Without the two with a Covid peak at the start (Hologic, West)', dict(keep=lambda r: not any(m in r['name'] for m in ('HOLOGIC', 'WEST')))),
    ('Added after the first run: only starts whose next year grew under 15%', dict(keep=lambda r: r['next'] is not None and r['next'] < .15)), ('Added after the first run: the same, and without the five that merged', dict(keep=lambda r: r['next'] is not None and r['next'] < .15 and not any(m in r['name'] for m in MERGED)))]
if __name__ == '__main__':
    o = run(); w = csv.writer(open(P/'odds_rule.csv', 'w')); w.writerow(['company', 'start', 'sales_start', 'growth_before', 'end', 'sales_end', 'bought', 'growth', 'next_year', 'margin_start', 'margin_end', 'case', 'last_filing'])
    for r, gr, c in o: w.writerow([r['name'], int(r['start']), r['s0'], r['org3'], int(r['end']), r['s1'], r['bought'], round(gr, 4), r['next'], r['m0'], r['m1'], c, r['lastfiled']])
    w = csv.writer(open(P/'odds_moves.csv', 'w')); w.writerow(['move', 'cases', 'bear', 'base', 'bull'])
    for lab, kw in MOVES:
        n, s = share(run(**kw)); w.writerow([lab, n, *[round(x, 3) for x in s]]); print(n, [round(x, 2) for x in s], lab)
