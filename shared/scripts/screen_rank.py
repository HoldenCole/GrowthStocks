"""Apply the numeric screen to downloaded pages -> screen/screened.csv. Criteria in screen/README.md"""
import csv, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import market
R = Path(__file__).resolve().parents[2]/'screen'; market.RAW = R/'raw/stats'; out = []
for r in csv.DictReader(open(R/'universe.csv')):
    if not (R/f"raw/stats/stats_{r['ticker']}.html").exists(): continue
    try: s = market.stats(r['ticker'])
    except Exception as e: print(r['ticker'], e); continue
    x = market.text(f"stats_{r['ticker']}.html")
    g = lambda l: (lambda m: market.num(m[1].replace('-$', '-')) if m else None)(re.search(l+r' (-?\$?[\d.,]+[BMTK%]?|-\$[\d.,]+[BMTK]?)', x))
    out.append({**r, 'ev': s['ev'], 'ev_sales': s['ev']/s['rev'] if s['ev'] and s['rev'] else None, 'growth': s.get('growth'), 'gross_margin': s['gp']/s['rev'] if s['gp'] and s['rev'] else None,
        'ebitda': s['ebitda'], 'fwd_growth_3y': g('Revenue Growth Forecast \\(3Y\\)') or g('Revenue Growth Forecast \\(5Y\\)'), 'fwd_ps': s['fwd_ps'], 'net_cash': g('Net Cash'), 'fcf': g('Free Cash Flow'), 'share_growth': g('Shares Change \\(YoY\\)'), 'chg_52w': g('52-Week Price Change')})
w = csv.DictWriter(open(R/'screened.csv', 'w', newline=''), out[0].keys()); w.writeheader(); w.writerows(out)
