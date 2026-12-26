"""Counts US-listed software and government technology companies with yearly sales of $14M to $27M, and where sales were five years later.
Run: python3 -I companies/ROC/data/processed/count_software.py   (needs data/raw/frames/all.json: SEC yearly sales frames and company industry codes)"""
import json,csv,statistics as s
from pathlib import Path
H=Path(__file__).resolve().parent
D=json.load(open(H.parent/'raw/frames/all.json')); S=D['S']; K=D['sic']
CODES={'7371','7372','7373','7374','3669','3577'}   # software, systems, data processing, alarms and signals, computer add-ons
rows=[]
for k,(sic,name,tick,st) in K.items():
    if sic not in CODES: continue
    for y in range(2011,2021):                      # first year in the window with a sales figure two years earlier too
        a=S[str(y)].get(k); p=S[str(y-2)].get(k) if y-2>=2010 else None
        if a and 14e6<=a<=27e6 and p and p>5e6:
            g=(a/p)**.5-1
            if .0<=g<=.60:
                b=S[str(y+5)].get(k); rows.append((name,k,sic,y,round(a/1e6,2),round(g,3),round(b/1e6,2) if b else '',round(b/a,2) if b else '')); break
csv.writer(open(H/'software_record.csv','w',newline='')).writerows([['company','cik','sic','start_year','sales_usd_m','growth_two_years','sales_five_years_later','times']]+sorted(rows))
v=[r[7] for r in rows if r[7]!='']
print(len(rows),'companies;',len(v),'still report five years later; middle',s.median(v))
for a,b in((0,1),(1,2),(2,3),(3,4),(4,6),(6,10),(10,999)): print(a,b,sum(a<=x<b for x in v))
q=[r for r in rows if .08<=r[5]<=.35]; w=[r[7] for r in q if r[7]!='']; print('growth 8 to 35%',len(q),len(w),s.median(w),'>=2',sum(x>=2 for x in w),'>=4',sum(x>=4 for x in w),'<1',sum(x<1 for x in w))
print([r for r in rows if r[7]!='' and r[7]>=4])
