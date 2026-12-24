"""Download statistics + overview pages for universe names that pass the size filter in theme industries."""
import csv, subprocess, time
from pathlib import Path
R=Path(__file__).resolve().parents[2]/'screen'; IND='aerospace-and-defense biotechnology communication-equipment computer-hardware diagnostics-and-research electrical-equipment-and-parts electronic-components medical-devices medical-instruments-and-supplies other-industrial-metals-and-mining scientific-and-technical-instruments semiconductors semiconductor-equipment-and-materials specialty-industrial-machinery uranium specialty-chemicals'.split()
(R/'raw/stats').mkdir(parents=True,exist_ok=True); n=0; bad=[]
for r in csv.DictReader(open(R/'universe.csv')):
    c=float(r['market_cap_musd'] or 0); v=float(r['revenue_ttm_musd'] or 0)
    if r['industry'] not in IND or not 300<=c<=10000 or v<25: continue
    for k,p in (('stats','statistics/'),('overview','')):
        f=R/f"raw/stats/{k}_{r['ticker']}.html"
        if f.exists() and f.stat().st_size>20000: continue
        x=subprocess.run(['curl','-sS','-A','ResearchClient/1.0','-o',str(f),'-w','%{http_code}',f"https://stockanalysis.com/stocks/{r['ticker'].lower()}/{p}"],capture_output=True,text=True).stdout
        if x!='200': bad.append((r['ticker'],k,x))
        time.sleep(.15)
    n+=1
print(n,'names; failed:',bad)
