"""Counts of past five-year outcomes from screen/frontier/calibration.csv (return_5y is a gain, so worth = 1 + return). Run from the repo root."""
import csv,statistics as st
from pathlib import Path
ROOT=Path(__file__).resolve().parents[4]
def num(x):
    try: return float(x)
    except (TypeError,ValueError): return None
R=[x for x in csv.DictReader(open(ROOT/'screen/frontier/calibration.csv')) if x['type']=='earning' and num(x['return_5y']) is not None]
val=lambda x:num(x['value_then_usd_m']) or 0
B=[('lost half or more',-9,.5),('0.5 to 1',.5,1),('1 to 2',1,2),('2 to 3',2,3),('3 to 5',3,5),('5 to 10',5,10),('10 or more',10,1e9)]
def show(n,s):
    v=sorted(1+num(x['return_5y']) for x in s); k=len(v); row=[n,k,len({x['sec_cik'] for x in s})]
    for _,a,b in B: row.append(round(sum(a<=q<b for q in v)/k,3))
    row+=[round(st.median(v),2),round(st.mean(v),2),round(st.mean(v[:int(.35*k)]),2),round(st.mean(v[int(.35*k):int(.8*k)]),2),round(st.mean(v[int(.8*k):]),2)]
    return row
names='SENSATA|MEASUREMENT SPEC|MEMSIC|COGNEX|FARO|NOVANTA|GSI GROUP|ALLEGRO|FLIR|II-VI|IPG|MESA LAB|BADGER|ITRON|OSI SYS|ROGERS|INVENSENSE|CTS CORP|MTS SYS|ROFIN|AMBARELLA|VISHAY PREC|POWER INT|SILICON LAB|MONOLITHIC|UNIVERSAL DISP|CEVA'.split('|')
S=[('earning, all sizes',R),('earning, USD 1,000M to 2,500M at the start',[x for x in R if 1000<=val(x)<=2500]),('earning, sensor and instrument makers I picked by name',[x for x in R if any(x['company'].upper().startswith(n) for n in names)])]
H=['group','cases','companies']+[b[0] for b in B]+['middle','average','average of worst 35%','average of next 45%','average of best 20%']
rows=[show(*s) for s in S]; csv.writer(open(Path(__file__).with_name('odds_count.csv'),'w')).writerows([H]+rows)
for r in rows: print(dict(zip(H,r)))
print(sorted({x['company'] for x in S[2][1]}))
