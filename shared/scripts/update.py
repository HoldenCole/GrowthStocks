"""Daily dashboard update: python update.py. Downloads closing prices and the list of filings, then rebuilds dashboard/.
Models, fair values and scores change only when a model is rebuilt. This moves prices, signals, ranks, chart readings, and who is on the list."""
import sys, fetch, dashboard
from universe import *
bad=fetch.main(['daily']); px=[b for b in bad if b.startswith('px_')]
if len(px)>5: sys.exit(f'STOP: {len(px)} price files failed, dashboard left as it was')
C=dashboard.main()
for d in C:
    if d['newer'] and not d['off']: print(f"*** {d['t']}: {d['newer']}. Model needs rolling forward.")
import re; days=sorted({d['pxDate'] for d in C}); print('price dates',days,'| failed downloads',len(bad))
