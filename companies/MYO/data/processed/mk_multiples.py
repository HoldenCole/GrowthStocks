"""Writes the two lists used to settle the sale multiple. Run: python3 companies/MYO/data/processed/mk_multiples.py
Figures read from the statistics, forecast and financials pages of stockanalysis.com on 26 December 2026 (prices of 24 December)."""
import csv,sys,statistics as st
from pathlib import Path
H=Path(__file__).resolve().parent; sys.path.insert(0,str(H.parents[3]/'shared/scripts'))
from fair_multiple import look
def src(s): return 'https://stockanalysis.com/'+('quote/' if '/' in s else 'stocks/')+s+'/statistics/'
L='no forecast: growth of the last 12 months used twice'
P=[('Lifeward',.52,.0451,.7437,.3147,-1.2437,'lfwd',''),('Ottobock',2.04,.0653,.0405,.5305,.1870,'etr/OBCK',''),('Embla Medical',2.30,.0901,.0692,.6220,.1356,'cph/EMBLA',''),
('Integrum',3.12,.1174,.1174,.7455,-.2482,'sto/INTEG.B',L),('Cyberdyne',5.77,-.0745,-.0745,.5705,-.1331,'tyo/7779',L),('Mobia Medical',9.05,.7873,.3988,.8256,-1.3055,'mobi','listed May 2026'),
('electroCore',1.49,.2501,.3297,.8767,-.3315,'ecor',''),('Tactile Systems',1.69,.0987,.0916,.7700,.0944,'tcmd',''),('Electromed',2.51,.1155,.1094,.7898,.1945,'elmd',''),('Inogen',.25,-.1072,-.0108,.4417,-.0807,'ingn',''),
('Enovis',1.30,.0390,.0454,.6134,.0399,'enov',''),('OrthoPediatrics',3.44,.1492,.1210,.7376,-.0815,'kids',''),('Viemed Healthcare',1.13,.1762,.1003,.5741,.0836,'vmd',''),('BrainsWay',5.64,.3358,.2304,.7607,.1363,'bway','')]
# the count: name, ticker, value of the shares $M, EV/sales, growth of the September quarter, growth this year, next year, gross margin, operating margin, note
T=[('KORU Medical','krmd',159.62,3.37,.112,.1728,.1568,.6363,-.0124,''),('Pro-Dex','pdex',226.80,2.92,.110,.1331,.1331,.3245,.1684,L),('Precision Optics','poci',45.63,1.23,.220,.5297,.5297,.1916,-.0737,L),
('EDAP TMS','focl',139.30,1.48,.255,-.2784,.2433,.4512,-.3504,'selling part of the business: forecast is for what stays'),('Iradimed','irmd',1150,12.21,.142,.1004,.1114,.7551,.3230,''),('Sonoma Pharmaceuticals','snoa',5.67,.07,.280,.3869,.3869,.3923,-.0332,L),
('Interpace Biosciences','idxg',26.44,.65,.185,-.0991,-.0991,.6563,.0165,L),('Nephros','neph',35.87,1.49,.180,.1833,.1632,.6055,.0848,''),('Stereotaxis','stxs',83.21,2.76,.196,-.0230,.2708,.5254,-.6571,''),
('Electromed','elmd',205.41,2.51,.106,.1155,.1094,.7898,.1945,''),('Sight Sciences','sght',812.56,8.79,.252,.1969,.1219,.8627,-.2172,''),('electroCore','ecor',54.43,1.49,.115,.2501,.3297,.8767,-.3315,''),
('TriSalus','tlsi',130.18,2.65,.113,.0346,.1948,.8646,-.6295,''),('Alpha Pro Tech','apt',66.61,.76,.123,.0783,.0783,.3857,.0868,L)]
with open(H/'industry_peers.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['name','EV/sales','growth this year','growth next year','gross margin','operating margin','source','date','note'])
    for a in P: w.writerow([*a[:6],src(a[6]),'2026-12-26',a[7]])
R=[]
for n,t,mc,ev,q,g1,g2,gm,om,nt in T: R.append([n,t.upper(),mc,ev,q,g1,g2,gm,om,round(look(g1,g2,gm,om)['middle'],2),round(max(.2,ev)/look(g1,g2,gm,om)['middle'],2),src(t),'2026-12-26',nt])
with open(H/'tiny_peers.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['name','ticker','shares_value_usd_m','ev_to_sales','growth_sep_quarter','growth_this_year','growth_next_year','gross_margin','operating_margin','formula_middle','ratio_to_formula','source','date','note']); w.writerows(R)
if __name__=='__main__':
    for r in sorted(R,key=lambda r:r[2]): print(r[0],r[2],r[3],r[9],r[10])
    def s(n,x): print(f'{n}: {len(x)} companies, middle EV/sales {st.median(a[3] for a in x):.2f}, middle ratio {st.median(a[10] for a in x):.2f}')
    s('all',R); s('value under $150M',[a for a in R if a[2]<150]); s('value under $100M',[a for a in R if a[2]<100]); s('loss-making',[a for a in R if a[8]<0]); s('loss-making under $150M',[a for a in R if a[8]<0 and a[2]<150])
    m=look(.1276,.1071,.70,0)['middle']; print('Myomo now: formula %.2f'%m, 'ratio %.2f'%(.95/m))
