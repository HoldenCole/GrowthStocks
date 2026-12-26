"""Case odds from similar US test labs. Reads data/processed/labs_history.csv (listed labs) and labs_unlisted.csv (labs without XBRL accounts), writes odds_rule.csv and odds_tests.csv.
The rule in one sentence: a lab is a bear if it failed or grew less than 10% a year, a bull if it grew more than 25% a year, and a base case otherwise, and a fast grower that still lost money at the end counts two thirds as base and one third as bull.
List: US labs that sell specialist tests (genetic, cancer or special blood panels). Out: general labs, drug tests, slide-reading practices, covid tests.
Start: the first fiscal year with sales of at least 100 and growth of at least 20%. If the first year ever published is already above 100, it counts as the start.
End: five fiscal years later, or the last report before a sale, or the last year filed if at least three years have passed. Shorter runs are listed but not counted. Cash paid for deals in those years, divided by 3 times sales, comes off the last sales.
Labs without XBRL accounts: same line of 100, known from a filing or a press report I could find. Failed is bear. Sold with no later year of sales public: the price decides, under 2.5 times sales is bear, over 5 is bull (half way between the multiples of my cases when the rule was written, 1.5, 3.5 and 6.6. The cuts stayed when the multiples changed on 26 December 2026: with cuts at 4.6 and 7.8 the odds would be 40 / 41 / 19).
The first version (24 December) moved every loss maker down one case, so labs growing 14% to 19% became bears. The review was right that a loss is a reason to deny the bull, not to call a bear."""
import csv, sys
from pathlib import Path
P = Path(__file__).resolve().parent/'data/processed'; H = {}; X = list(csv.DictReader(open(P/'labs_unlisted.csv')))
for r in csv.DictReader(open(P/'labs_history.csv')): H.setdefault(r['company'], {})[int(r['fiscal_year'])] = (float(r['sales']), float(r['operating_profit']) if r['operating_profit'] else None, float(r['cash_paid_for_deals'] or 0))
END = {'Sequenom': (2015, 'taken over'), 'Foundation Medicine': (2017, 'taken over'), 'Genoptix': (2010, 'taken over'), 'Genomic Health': (2018, 'taken over'), 'Bio-Reference': (2014, 'taken over'), 'Invitae': (2022, 'bankrupt'), 'Progenity': (2020, 'closed its lab'), '23andMe': (2024, 'bankrupt')}
WIDE = {'Bio-Reference': 'general lab with a genetics arm', '23andMe': 'sells to consumers'}; COVID = {'Fulgent'}
def drop(a, mg, old): return a if mg is None or mg >= 0 else max(0, a-1) if old or a == 2 else a      # old: every loss maker one case down
def run(line=100, grow=.20, lo=.10, hi=.25, wide=False, div=3, five=5, short=3, skip=(), more=True, old=False, pl=2.5, ph=5.0):
    out = []
    for n, h in H.items():
        if n in COVID or n in skip or (n in WIDE and not wide): continue
        ys = sorted(h); st = next((y for y in ys if h[y][0] >= line and (y-1 not in h or h[y][0]/h[y-1][0]-1 >= grow)), None)
        if st is None: continue
        last, what = END.get(n, (ys[-1], 'still files')); y = min(st+five, last); fail = what in ('bankrupt', 'closed its lab') and last <= st+five
        if what == 'taken over' and last > st+five: what = 'still filed'
        if what in ('bankrupt', 'closed its lab') and not fail: what = 'still filed'
        if y == st and not fail: out.append(dict(company=n, start=st, end=y, what='too early', sales0=h[st][0], sales1='', growth='', margin='', a='', b='')); continue
        ded = sum(h[k][2] for k in range(st+1, y+1) if k in h)/div; g = (max(1, h[y][0]-ded)/h[st][0])**(1/max(1, y-st))-1; mg = h[y][1]/h[y][0] if h[y][1] is not None else None
        d = dict(company=n, start=st, end=y, what=what, sales0=h[st][0], sales1=h[y][0], growth=round(g, 3), margin=round(mg, 3) if mg is not None else '', a='', b='')
        if y-st < short and what == 'still files': d['what'] = 'too early'; out.append(d); continue
        a = 0 if fail or g < lo else 1 if g < hi else 2; d['a'] = a; d['b'] = drop(a, mg, old); out.append(d)
    for r in X if more else ():
        if r['company'] in skip: continue
        g = float(r['growth'] or 0); ps = float(r['price_sales'] or 0); mg = float(r['margin']) if r['margin'] else None
        a = 0 if r['how'] == 'failed' else (0 if g < lo else 1 if g < hi else 2) if r['how'] == 'growth' else (0 if ps < pl else 1 if ps <= ph else 2)
        out.append(dict(company=r['company'], start=int(r['start']), end=int(r['end']), what=r['what'], sales0=float(r['sales0']), sales1=r['sales1'], growth=r['growth'], margin=r['margin'], a=a, b=drop(a, mg, old), price=r['price_sales'], how=r['how']))
    return out
def later(need=.195):
    """BillionToOne passed its own start year in 2024 and kept growing. Same rule, but counted from one year after the start and only for labs that grew 20% or more in that year."""
    out = []
    for x in run(more=False):
        n, s = x['company'], x['start']+1; h = H[n]
        if s not in h or h[s][0]/h[s-1][0]-1 < need: continue
        ys = sorted(h); last, what = END.get(n, (ys[-1], 'still files')); y = min(s+5, last); fail = what in ('bankrupt', 'closed its lab') and last <= s+5
        if y == s or (y-s < 3 and what == 'still files'): continue
        ded = sum(h[k][2] for k in range(s+1, y+1) if k in h)/3; g = (max(1, h[y][0]-ded)/h[s][0])**(1/(y-s))-1; a = 0 if fail or g < .10 else 1 if g < .25 else 2; out.append(dict(company=n, a=a, b=drop(a, h[y][1], False)))
    return out
def odds(o, w=2):
    k = [x for x in o if x['a'] != '']; n = len(k); A = [sum(x['a'] == i for x in k)/n for i in range(3)]; B = [sum(x['b'] == i for x in k)/n for i in range(3)]
    return n, A, B, [(a+w*b)/(1+w) for a, b in zip(A, B)]
if __name__ == '__main__':
    o = run(); w = csv.DictWriter(open(P/'odds_rule.csv', 'w', newline=''), list(o[0].keys())+['price', 'how']); w.writeheader(); w.writerows(o); L = dict(more=False)
    for x in o: print(*[x.get(k, '') for k in ('company', 'start', 'end', 'what', 'growth', 'margin', 'price', 'a', 'b')], sep=' | ')
    T = [('The rule', {}), ('Listed labs only, same rule', L), ('First version: every loss maker one case down, listed labs only', dict(more=False, old=True)), ('First version of the rule on the longer list', dict(old=True)), ('Case cuts at 7% and 22%', dict(lo=.07, hi=.22)), ('Case cuts at 13% and 28%', dict(lo=.13, hi=.28)), ('Price cuts at 2 and 4 times sales', dict(pl=2, ph=4)), ('Price cuts at 3 and 7 times sales', dict(pl=3, ph=7)),
         ('Without the two heart-panel labs that failed', dict(skip=('Health Diagnostic Laboratory', 'Atherotech'))), ('Without labs placed by price', dict(skip=('Counsyl', 'Athena Diagnostics', 'Dianon Systems'))), ('Only labs whose tests are mainly genetic', dict(skip=('Health Diagnostic Laboratory', 'Atherotech', 'IMPATH', 'Dianon Systems', 'NeoGenomics', 'Genoptix'))), ('Listed: start line at sales of 75', dict(line=75, **L)), ('Listed: start line at 150', dict(line=150, **L)), ('Listed: start line at 437, its size today', dict(line=437, **L)), ('Three years, not five', dict(five=3)), ('With Bio-Reference and 23andMe', dict(wide=True))]
    R = []; f = lambda v: ' '.join(f'{100*x:.0f}' for x in v)
    def add(lab, n, A, B, C): R.append([lab, n, *[round(x, 3) for x in A+B+C]]); print(f'{lab:75} n={n} {f(A)} | {f(B)} | {f(C)}')
    for lab, kw in T: add(lab, *odds(run(**kw)))
    add('Growth alone and the loss rule weighted equally', *odds(run(), 1)); add('Loss rule alone', *odds(run(), 1e9)); add('Growth alone', *odds(run(), 0))
    k = [x for x in o if x['a'] != '']; n, A, B, C = odds(k); z = 1/(n+1); add('With True Health as a bear (its sales were 80 to 100, under the line)', n+1, *[[(v*n+(i == 0))*z for i, v in enumerate(q)] for q in (A, B, C)])
    nx = {x['company']: H[x['company']][x['start']+1][0]/x['sales0']-1 for x in run(more=False) if x['a'] != ''}; nx.update({r['company']: float(r['next_growth']) for r in X if r['next_growth']})
    add('Only labs that grew 20% or more in the next year', *odds([x for x in k if nx.get(x['company'], 0) >= .195])); add('Only labs that did not', *odds([x for x in k if nx.get(x['company'], 1) < .195])); add('Listed, counted from one year later, only if still growing 20%', *odds(later()))
    csv.writer(open(P/'odds_tests.csv', 'w', newline='')).writerows([['test', 'n', 'a_bear', 'a_base', 'a_bull', 'b_bear', 'b_base', 'b_bull', 'bear', 'base', 'bull']]+R)
