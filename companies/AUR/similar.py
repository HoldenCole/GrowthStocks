"""Counts what became of companies like Aurora. Rule written before the first run (data/spot_check.md, part 1):
bear = worth half or less after five years, base = more than half and under three times, bull = three times or more. Lists: 24 like companies; 114 loss-makers worth $4B to $12B."""
import csv, json, statistics as st; from pathlib import Path
R = Path(__file__).resolve().parents[2]; P = R/'companies/AUR/data/processed'
f = lambda v: None if v in ('', 'NOT YET') else 1+float(v); case = lambda x: 'Bear' if x <= .5 else 'Bull' if x >= 3 else 'Base'
A = [float(r['worth_start_1']) for r in csv.DictReader(open(P/'similar_companies.csv'))]
B = [f(r['return_5y']) for r in csv.DictReader(open(R/'screen/frontier/calibration.csv')) if r['type'] == 'loss-making' and 4000 <= float(r['value_then_usd_m']) <= 12000 and f(r['return_5y']) is not None]
sh = lambda L: [round(sum(case(x) == k for x in L)/len(L), 4) for k in ('Bear', 'Base', 'Bull')]; mean = lambda L, k: round(st.mean([x for x in L if case(x) == k]), 3) if any(case(x) == k for x in L) else None
o = dict(list1=sh(A), n1=len(A), mean1=round(st.mean(A), 3), list2=sh(B), n2=len(B), mean2=round(st.mean(B), 3), fail_worth=mean(A, 'Bear'), fail_n=sum(case(x) == 'Bear' for x in A), record_worth=[mean(B, k) for k in ('Bear', 'Base', 'Bull')], best2=round(max(B), 2), ten=sum(x >= 10 for x in B))
o['average'] = [round((a+b)/2, 4) for a, b in zip(o['list1'], o['list2'])]; (P/'similar_counts.json').write_text(json.dumps(o, indent=1)); print(json.dumps(o, indent=1))
