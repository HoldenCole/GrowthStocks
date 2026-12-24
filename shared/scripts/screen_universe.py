"""Parse StockAnalysis industry pages (screen/raw/ind_*.html) into screen/universe.csv."""
import re, html, csv, json
from pathlib import Path
R = Path(__file__).resolve().parents[2]/'screen'; out = {}
num = lambda s: None if s in ('-', '') else float(s.replace(',', '').rstrip('TBMK%').replace('$', ''))*({'T': 1e6, 'B': 1e3, 'M': 1, 'K': 1e-3}.get(s[-1], 1e-6))  # no suffix = plain dollars
for f in sorted((R/'raw').glob('ind_*.html')):
    t = f.read_text(errors='replace'); m = re.search(r'<table.*?</table>', t, re.S)
    if not m: print('no table', f.name); continue
    head = [html.unescape(re.sub('<.*?>', '', x)).strip() for x in re.findall(r'<th.*?</th>', m[0], re.S)]
    for tr in re.findall(r'<tr.*?</tr>', m[0], re.S):
        c = [html.unescape(re.sub(r'<.*?>', '', x, flags=re.S)).strip() for x in re.findall(r'<td.*?</td>', tr, re.S)]
        if len(c) != len(head): continue
        d = dict(zip(head, c)); d['industry'] = f.name[4:-7]; out[d.get('Symbol')] = d
print(len(out), head)
with open(R/'universe.csv', 'w', newline='') as h:
    w = csv.writer(h); w.writerow(['ticker', 'name', 'industry', 'market_cap_musd', 'revenue_ttm_musd'])
    for k, d in out.items():
        if d.get('Company Name'): w.writerow([k, d.get('Company Name'), d['industry'], num(d.get('Market Cap', '-')), num(d.get('Revenue', '-'))])
