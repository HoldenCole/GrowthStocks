"""Daily dashboard update: python update.py. Downloads closing prices and the list of filings, then rebuilds dashboard/.
Models, fair values and scores change only when a model is rebuilt. This moves prices, signals, ranks, chart readings, and who is on the list."""
import sys, fetch, dashboard
from universe import *
bad=fetch.main(['daily']); px=[b for b in bad if b.startswith('px_')]
if len(px)>5: sys.exit(f'STOP: {len(px)} price files failed, dashboard left as it was')
fetch.famous()
C=dashboard.main()
for d in C:
    if d['newer'] and not d['off']: print(f"*** {d['t']}: {d['newer']}. Model needs rolling forward.")
import re; days=sorted({d['pxDate'] for d in C}); print('price dates',days,'| failed downloads',len(bad))
for r in dashboard.famous({d['t'] for d in C}|set(dashboard.RULES.get('waiting',{})))['rows']:
    if r['px']<=r['hi']<r['prev']: print(f"*** {r['name']} ({r['t']}) fell into its rough range: {r['px']:g}, range {r['lo']:g} to {r['hi']:g}. A quick sum, not a model, so not a buy signal.")
