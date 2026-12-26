"""Writes the small tables. Figures were read from the pages named in each row, 25 and 26 December 2026. Run from anywhere: python3 build_csvs.py"""
import csv,json
from pathlib import Path
D=Path(__file__).parent; S='https://www.sec.gov/Archives/edgar/data/1285550/'
Q3=S+'000119312526436412/'; Q3R=S+'000119312526436125/clpt-ex99_1.htm'; DECK=S+'000119312526436125/clpt-ex99_2.htm'; Q2=S+'000119312526330842/R13.htm'; Q1=S+'000119312526221890/R13.htm'
Q2R=S+'000119312526330541/clpt-ex99_1.htm'; Q1R=S+'000119312526221596/clpt-ex99_1.htm'; Q4R=S+'000119312526110780/clpt-ex99_1.htm'; K=S+'000119312526111231/clpt-20251231.htm'; K15=S+'000119312526111231/R15.htm'
Q324=S+'000119312525270019/clpt-ex99_1.htm'; Q424=S+'000095017025027716/clpt-ex99_1.htm'; JAN=S+'000119312526009867/clpt-ex99_1.htm'; IR=S+'000119312525269992/clpt-ex99_1.htm'; PF=S+'000119312526039470/clpt-ex99_3.htm'
ATM=S+'000119312526467272/clpt-20261118.htm'; S3=S+'000168316826008937/clearpoint_s3.htm'; O24=S+'000110465924029960/tm247180d4_8k.htm'; X='https://data.sec.gov/api/xbrl/companyfacts/CIK0001285550.json'
CT='https://clinicaltrials.gov/study/'; WB='https://www.webull.com/news/15381704337351680'; WB3='https://www.webull.com/news/15827976911479808'; GEN='https://www.genengnews.com/topics/genome-editing/fda-sets-may-1-pdufa-action-date-for-uniqures-huntingtons-disease-gene-therapy/'
BPD='https://www.biopharmadive.com/news/uniqure-huntingtons-four-year-data-gene-therapy-results/831611/'; NRDD='https://media.nature.com/original/magazine-assets/d41573-025-00036-8/50677254'; SA='https://stockanalysis.com/stocks/clpt/forecast/'
def w(n,h,rows):
    assert all(len(r)==len(h) for r in rows),(n,[r for r in rows if len(r)!=len(h)])
    with open(D/n,'w',newline='') as f: csv.writer(f,lineterminator='\n').writerows([h]+rows)
    print(n,len(rows))
M='MISSING'
L=[['FY2023',M,M,13600,8500,M,M,1800,23955,'reported (lines rounded to 0.1 million)',Q424],
['FY2024',5606,11704,17310,10285,2735,1060,3795,31390,'reported',K15],['FY2025',7338,11702,19040,14831,1690,1410,3100,36971,'reported',K15],
['Q4 2024',M,M,4200,2900,M,M,600,7771,'reported (lines rounded to 0.1 million)',Q424],
['Q1 2025',1780,2911,4691,3277,234,283,517,8485,'reported',Q1],['Q2 2025',1871,2868,4739,3432,694,350,1044,9215,'reported',Q2],['Q3 2025',1292,3110,4402,3422,647,390,1037,8861,'reported',Q3+'R14.htm'],
['Q4 2025',2395,2813,5208,4700,115,387,502,10410,'full year less nine months',K15],
['Q1 2026',1895,2913,4808,5887,1020,413,1433,12128,'reported',Q1],['Q2 2026',943,3088,4031,5552,881,416,1297,10880,'reported',Q2],['Q3 2026',1185,3710,4895,5438,1268,474,1742,12075,'reported',Q3+'R14.htm'],
['9M 2025',4943,8889,13832,10131,1575,1023,2598,26561,'reported',Q3+'R14.htm'],['9M 2026',4023,9711,13734,16877,3169,1303,4472,35083,'reported',Q3+'R14.htm']]
for r in L:
    if M not in r: assert r[1]+r[2]==r[3] and r[5]+r[6]==r[7] and r[3]+r[4]+r[7]==r[8],r
for a in range(1,9):
    assert sum(r[a] for r in L[8:11])==L[12][a] and sum(r[a] for r in L[4:7])==L[11][a] and sum(r[a] for r in L[4:8])==L[2][a],a
w('sales_by_line.csv',['period','biologics_disposables','biologics_services_license','biologics_total','neuro_navigation_therapy','capital_systems_software','capital_services','capital_total','total_usd_thousand','basis','source_url'],L)
P=[['Kebilidi (Upstaza in Europe)','PTC Therapeutics','AADC deficiency','Approved: EU July 2022, UK November 2022, US 14 November 2024 (accelerated)',M,'SmartFlow part numbers are on the US label','Patients treated and product sales: MISSING','https://www.fda.gov/news-events/press-announcements/fda-approves-first-gene-therapy-treatment-aromatic-l-amino-acid-decarboxylase-deficiency'],
['AMT-130 (ifezuntirgene inilparvovec)','uniQure','Huntington disease','Application accepted 2 November 2026 with priority review','2027-05-01','ClearPoint deck','Advisory committee tentatively planned, no date',GEN],
['AMT-130 confirming trial','uniQure','Huntington disease','Phase 3, not yet recruiting, 192 patients','2032-12','ClearPoint deck; trial record says only MRI-guided','',CT+'NCT08000239'],
['bemdaneprocel','BlueRock (Bayer)','Parkinson disease','Phase 3, recruiting, 102 patients','2028-10','ClearPoint deck; trial record names no device','',CT+'NCT06944522'],
['sasineprocel (ANPD001)','Aspen Neuroscience','Parkinson disease','Phase 3, started 3 November 2026, 160 patients','2028-12','ClearPoint deck; trial record names no device','FDA fast-track type status (RMAT)',CT+'NCT08001721'],
['AB-1005 (AAV2-GDNF)','AskBio (Bayer)','Parkinson disease','Phase 2, 59 enrolled, not recruiting','2028-08-31','ClearPoint deck; trial record names no device','',CT+'NCT06285643'],
['AB-1005 infusion study','AskBio (Bayer)','Parkinson disease','Phase 2, not yet recruiting, 18 patients','2028-04-30','Trial record: cannula, guided by MRI or CT, no brand','CT guidance would not need a scan in the MRI',CT+'NCT07215403'],
['rezanecel (NRTX-1001)','Neurona, bought by UCB (June 2026)','Temporal lobe epilepsy','Phase 3 part to enroll from first half 2027','2029-02','ClearPoint deck; trial record says MRI-guided','Record lists 88 patients; press says up to 125',CT+'NCT05135091'],
['AVB-101','AviadoBio','Frontotemporal dementia (GRN gene)','Phase 1/2, recruiting, 18 patients','2027-04-01','ClearPoint deck','Astellas let its option lapse',CT+'NCT06064890'],
['RNDP-001','Kenai Therapeutics','Parkinson disease','Phase 1/2, 12 patients, enrolled July 2026','2027-09','ClearPoint deck','',CT+'NCT07106021'],
['ASP2246','Astellas','Movement loss after stroke','Phase 1/2, started 5 November 2026, 84 patients','2030-02-28','Trial record names SmartFlow Neuro cannula','',CT+'NCT07318714'],
['RGX-121','REGENXBIO','Hunter syndrome','Refused 7 February 2026; new hold August 2026',M,'ClearPoint deck','No date for a new application','https://finviz.com/news/416751'],
['SRN-101','Siren Biotechnology','Glioma','Phase 1/2, not yet recruiting, 40 patients',M,'ClearPoint deck','',CT+'NCT07902037'],
['AMT-260','uniQure','Temporal lobe epilepsy','Phase 1/2, recruiting, 12 patients','2026-11-30','Not on the ClearPoint slide; device not named','',CT+'NCT06063850']]
w('partners_programs.csv',['drug','partner','disease','stage_december_2026','next_date_or_primary_completion','link_to_clearpoint','note','source_url'],P)
w('share_count.csv',['item','date','million_shares','price_usd','note','source_url'],[
['Common shares','2020-12',17.05,'','yearly history',X],['Common shares','2021-12',23.67,'','',X],['Common shares','2022-12',24.58,'','',X],['Common shares','2023-12',24.65,'','',X],['Common shares','2024-12',27.62,'','',X],['Common shares','2025-12',29.37,'','',X],
['Common shares','2026-10-21',32.054,'','cover of the quarterly report',Q3+'R1.htm'],['Options','2026-09-30',1.0345,5.96,'average strike; all can be used now',Q3+'R20.htm'],['Unvested stock units','2026-09-30',1.4634,'','11.4 million of cost not yet booked',Q3+'R20.htm'],['Shares still owed for IRRAS','2026-09-30',0.19,'','up to about 0.2 million',Q3+'R13.htm'],
['Full count at 7.01','2026-12-24',33.86,7.01,'inference: options by the treasury method',''],
['Sold: offering','2021-02',2.1277,23.50,'0.2775 million of these at 22.09; net 46.8 million',X],['Sold: offering','2024-03',2.6538,6.50,'net about 16.2 million',O24],['Sold: to the lender','2025-05',0.2758,12.69,'net 3.3 million',Q3+'R20.htm'],['Issued: IRRAS','2025-11-20',1.319,13.51,'price is the close that day; valued at 17.8 million',Q3+'R13.htm'],['Sold: at the market','2026-Q3',1.53,14.72,'net 22.0 million; price worked out from the filing',Q3+'R20.htm'],
['Room to sell','2026-11-18','','','market program raised to 150 million dollars; 200 million shelf in force 17 December 2026',ATM]])
C=[['Cash','2025-12-31',45.923,'reported',X],['Cash','2026-03-31',35.6,'reported',Q1R],['Cash','2026-06-30',29.4,'reported',Q2R],['Cash','2026-09-30',46.184,'reported',X]]
for q,v in zip(['2024-Q1','2024-Q2','2024-Q3','2024-Q4','2025-Q1','2025-Q2','2025-Q3','2025-Q4','2026-Q1','2026-Q2','2026-Q3'],[-3.84,-2.67,-1.20,-1.24,-6.17,-2.55,-3.12,-12.06,-7.97,-7.02,-5.11]): C.append(['Operating cash flow',q,v,'reported (quarters worked out from year-to-date figures)',X])
C+=[['Free cash flow, last 12 months','2026-09-30',-33.2,'inference',X],['Secured notes, carrying value','2026-09-30',50.840,'reported',Q3+'R18.htm'],['Secured notes, due May and November 2031','2026-09-30',52.517,'reported',Q3+'R18.htm'],['Notes not drawn, lapse 31 December 2026','2026-09-30',25.0,'reported; a further 30.0 needs both sides',Q3+'R18.htm'],['Lease debt, present value','2026-09-30',22.859,'reported',Q3+'R19.htm'],['Purchase commitments','2026-09-30',7.5,'reported',Q3+'R19.htm'],['Interest cost, quarter','2026-Q3',-1.446,'reported',Q3R]]
w('cash_debt.csv',['item','period','usd_million','type','source_url'],C)
w('events.csv',['date_or_window','event','what_it_could_change','status','source_url'],[
['2026-12-31','Right to draw 25 million more of notes lapses','Cash runway','No draw announced in the filings read',Q3+'R18.htm'],
['2027-01 (second week, expected)','First sales figure for 2026 and forecast for 2027','Growth without purchases; five points of 2027 growth move fair value by about 0.40 a share','Expected from past practice and the October call; no date announced',WB3],
['before 2027-05-01','FDA advisory committee on AMT-130','Odds of approval','Tentative, no date',GEN],
['2027-05-01','FDA decision date for AMT-130','Range 3.69 to 6.53 if approved, 0.58 to 1.23 if refused (event-day money, inference)','Set',GEN],
['after acceptance, date MISSING','FDA filing for ClearPoint device to go with AMT-130','Whether the device is ready on day one','Planned by management',WB3],
['2027-04 to 2027-09','Small trials end: AVB-101, RNDP-001','Little','Trial records',CT+'NCT06064890'],
['2028-08 to 2029-02','Main results: AB-1005 Phase 2, bemdaneprocel, sasineprocel, rezanecel','Second and third therapy','Trial records',CT+'NCT06944522'],
['2031-05 and 2031-11','Notes fall due, about 53 million','Refinancing','Contract',Q3+'R18.htm']])
w('deals.csv',['target','buyer','announced','usd_million','what_the_price_is','sales_usd_million','sales_year','price_to_sales','source_url'],[
['IRRAS','ClearPoint Neuro','2025-11',22.8,'cash 5.0 plus shares 17.8',9.0,'yearly pace 2025',2.5,IR],
['Nalu Medical','Boston Scientific','2025-10-17',600,'whole company',60,'2025, more than',10.0,'https://news.bostonscientific.com/2025-10-17-Boston-Scientific-Announces-Agreement-to-Acquire-Nalu-Medical,-Inc'],
['Relievant Medsystems','Boston Scientific','2023-09-19',850,'paid at closing, more later',70,'2023, more than',12.1,'https://news.bostonscientific.com/2023-09-19-Boston-Scientific-Announces-Agreement-to-Acquire-Relievant-Medsystems,-Inc'],
['Silk Road Medical','Boston Scientific','2024-06-18',1160,'enterprise value',196,'2024 forecast, middle',5.9,'https://news.bostonscientific.com/2024-06-18-Boston-Scientific-Announces-Agreement-to-Acquire-Silk-Road-Medical,-Inc'],
['Paragon 28','Zimmer Biomet','2025-01-28',1200,'enterprise value',256,'2024',4.7,'https://investor.zimmerbiomet.com/news-and-events/news/2025/01-28-2025-225939148'],
['SPR Therapeutics','Medtronic','2026',650,'search result only, page not opened',M,'',M,'']])
F=[]
def f(d,v,u,p,t,s,n=''): F.append([len(F)+1,d,v,u,p,t,s,n])
for r in L[1:]:
    for h,v in zip(['Biologics disposables','Biologics services and license','Biologics total','Neurosurgery navigation and therapy','Capital systems and software','Capital services','Capital total','Total sales'],r[1:9]):
        if v!=M: f(h,v,'USD thousand',r[0],'inference' if 'less' in r[9] else 'reported',r[10],r[9])
for r in C: f(r[0],r[2],'USD million',r[1],r[3].split(' ')[0].strip(';'),r[4],r[3])
f('Common shares',32.054268,'million','2026-10-21','reported',Q3+'R1.htm'); f('Options',1.03454,'million','2026-09-30','reported',Q3+'R20.htm'); f('Average option strike',5.96,'USD','2026-09-30','reported',Q3+'R20.htm'); f('Unvested stock units',1.463445,'million','2026-09-30','reported',Q3+'R20.htm')
f('Full share count at 7.01',33.86,'million','2026-12-24','inference','','treasury method'); f('Share price',7.01,'USD','2026-12-24','reported','','shared/data/raw/px_CLPT.json')
f('Sales if IRRAS had been owned',33.350,'USD million','9M 2025','reported',Q3+'R13.htm','pro forma'); f('Sales if IRRAS had been owned',35.083,'USD million','9M 2026','reported',Q3+'R13.htm','pro forma'); f('Growth without purchases',5.2,'%','9M 2026','inference',Q3+'R13.htm','35.083 / 33.350'); f('Sales if IRRAS had been owned',44.457,'USD million','FY2025','reported',S+'000119312526111231/R14.htm','pro forma'); f('Sales if IRRAS had been owned',36.880,'USD million','FY2024','reported',S+'000119312526111231/R14.htm','pro forma')
for d,v,p,s in(('IRRAS sales inside ClearPoint',1.2,'Q4 2025',Q4R),('IRRAS sales inside ClearPoint',2.3,'Q1 2026',Q1R)): f(d,v,'USD million',p,'reported',s)
f('IRRAS sales inside ClearPoint',2.45,'USD million','Q2 2026','reported',WB,'secondary: summary of the call, 2.1 disposables and 0.35 capital')
for a,b,p,s in((54,60,'2026 as of Nov 2025 and 12 Jan 2026',JAN),(52,56,'2026 as of 17 Mar 2026',Q4R),(48,52,'2026 as of 3 Aug 2026',Q2R),(48,50,'2026 as of 28 Oct 2026',Q3R),(36,41,'2025, first',Q424),(36,38,'2025, narrowed',Q324)): f('Sales forecast, low end',a,'USD million',p,'guidance',s); f('Sales forecast, high end',b,'USD million',p,'guidance',s)
for y,v,n in((2026,48.4,2),(2027,55.7,2),(2028,64.4,1),(2029,76.2,1)): f('Sales, analysts',v,'USD million',f'FY{y}','consensus','https://financialmodelingprep.com/',f'{n} analyst(s): weak evidence; raw/fmp_estimates.json')
for y,v,n in((2026,-1.17,2),(2027,-.97,2),(2028,-.86,1),(2029,-.77,1)): f('Loss per share, analysts',v,'USD',f'FY{y}','consensus','https://financialmodelingprep.com/',f'{n} analyst(s)')
f('Average price target',17.67,'USD','December 2026','consensus',SA,'3 analysts, 10 to 25')
for p,g,s in(('Q3 2026',58,Q3R),('Q3 2025',63,Q3R),('Q2 2026',62,Q2R),('Q1 2026',64,Q1R),('FY2025',61,Q4R),('FY2024',61,Q4R),('FY2023',57,Q424)): f('Gross margin',g,'%',p,'reported',s)
for d,v in(('Research and development',4.018),('Sales and marketing',5.532),('General and administrative',3.841),('Operating loss',-6.332),('Net loss',-7.460),('Stock pay',1.880)): f(d,v,'USD million','Q3 2026','reported',Q3R)
for d,v in(('Research and development',13.9),('Sales and marketing',16.5),('General and administrative',16.5),('Operating loss',-24.2),('Net loss',-25.5),('Stock pay',8.18)): f(d,v,'USD million','FY2025','reported',Q4R)
f('Paid per patient, usual partner, low',12000,'USD','August 2026','reported',WB,'secondary: summary of the call'); f('Paid per patient, usual partner, high',15000,'USD','August 2026','reported',WB,'secondary'); f('Paid per patient, uniQure, low',15000,'USD','August 2026','reported',WB,'secondary'); f('Paid per patient, uniQure, high',25000,'USD','August 2026','reported',WB,'secondary')
f('AMT-130 price, analyst guess',1.7,'USD million per patient','June 2026','consensus',BPD,'one broker'); f('AMT-130 sales in 2030, analyst guess',2500,'USD million','June 2026','consensus',BPD,'one broker, before the four-year data'); f('AMT-130 peak yearly sales, average of other analysts',1700,'USD million','November 2026','consensus',GEN); f('AMT-130 peak yearly sales, highest',4000,'USD million','November 2026','consensus',GEN,'one analyst, by 2032')
for a,b in((1000,'1,700 / 1.7'),(1470,'2,500 / 1.7'),(2350,'4,000 / 1.7')): f('AMT-130 patients a year',a,'patients','peak','inference','',b)
f('Drug interest margin over the base rate',3.95,'%','2026-09-30','reported',Q3+'R18.htm','base rate at least 4.30; total held between 8.25 and 9.50'); f('Effective interest rate on the notes',11.3,'%','2026-09-30','reported',Q3+'R18.htm')
for d,v in(('Rare-disease gene therapy: phase 1 to 2',55.0),('Rare-disease gene therapy: phase 2 to 3',49.2),('Rare-disease gene therapy: phase 3 to filing',68.4),('Rare-disease gene therapy: filing to approval',100),('All drugs: filing to approval',90.6)): f(d,v,'%','1988 to 2023','reported',NRDD,'filing row rests on 12 of 12' if 'filing to' in d and 'Rare' in d else '')
F[[r[1] for r in F].index('Drug interest margin over the base rate')][1]='Note interest margin over the base rate'
w('facts.csv',['id','description','value','unit','period_or_asof','type','source_url','note'],F)
for r in F: float(r[2])
