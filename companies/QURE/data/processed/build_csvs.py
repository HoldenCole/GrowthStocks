#!/usr/bin/env python3
"""Writes the small tables of the uniQure research. Values were read from the linked pages on 26 December 2026."""
import csv, os
H=os.path.dirname(os.path.abspath(__file__)); B='https://www.sec.gov/Archives/edgar/data/1590560/'
def w(n,head,rows):
    with open(os.path.join(H,n),'w',newline='') as f: c=csv.writer(f); c.writerow(head.split(',')); c.writerows([[str(x) for x in r] for r in rows])
    assert all(len(r)==len(head.split(',')) for r in rows),(n,[r for r in rows if len(r)!=len(head.split(','))][:2])
S26=B+'000110465926111654/tm2626514d1_ex99-1.htm'; R26=B+'000110465926111654/tm2626514d1_ex99-2.htm'; R25=B+'000110465925092740/qure-20250924xex99d1.htm'
LAN='https://pubmed.ncbi.nlm.nih.gov/43186682/'; Q3=B+'000110465926122362/tm2628930d1_ex99-1.htm'
w('results.csv','source_cut,dose,month,n_treated,n_control,measure,treated,control,difference,slowing_pct,p_value,note,source_url',[
['June 2025','high',36,12,940,'cUHDRS',-0.38,-1.52,1.14,75,0.003,'main goal; peer-reviewed; 95% CI 0.38 to 1.90',LAN],
['June 2025','high',36,12,940,'TFC',-0.36,-0.88,0.53,60,0.033,'95% CI 0.04 to 1.01',LAN],
['June 2025','high',36,12,940,'SDMT',-0.44,-3.73,3.29,88,0.057,'missed; ends the planned order of tests; 95% CI -0.10 to 6.67',LAN],
['June 2025','high',36,12,940,'SWRT','MISSING','MISSING','MISSING',113,0.0021,'nominal',R25],
['June 2025','high',36,12,940,'TMS','MISSING','MISSING','MISSING',59,0.1741,'not significant',R25],
['June 2025','low',36,12,626,'cUHDRS','MISSING','MISSING','MISSING','MISSING','MISSING','company: variable trends',R25],
['June 2026','high',36,15,1337,'cUHDRS',-0.28,-1.39,1.12,80,0.005,'nominal',S26],
['June 2026','high',36,15,1337,'TFC',-0.27,-0.82,'MISSING',67,0.011,'nominal',S26],
['June 2026','high',48,12,1337,'cUHDRS',-0.90,-1.61,'MISSING',44,0.144,'main goal at four years, missed',S26],
['June 2026','high',48,12,1337,'TFC',-0.37,-0.94,'MISSING',61,0.008,'nominal',S26],
['June 2026','high',48,12,1337,'SDMT',-2.75,-3.43,'MISSING',20,0.731,'not significant',S26],
['June 2026','high',48,12,1337,'SWRT',0.95,-7.53,'MISSING',113,0.006,'nominal',S26],
['June 2026','high',48,12,1337,'TMS',4.82,5.10,'MISSING',5.6,0.908,'not significant; higher is worse',S26],
['June 2026','high',48,12,940,'cUHDRS',-0.90,-1.94,'MISSING',54,0.041,'after the fact, older comparison group',S26],
['June 2026','low against high',48,12,12,'cUHDRS',-0.91,-1.94,1.03,'','','high -0.91, low -1.94; the Q3 release says 1.1',S26],
['June 2026','low against high',48,12,12,'TFC',-0.30,-0.70,0.40,'','','high -0.30, low -0.70; the Q3 release says 0.33',S26]])
P='https://www.pharmavoice.com/news/novartis-zolgensma-sales-gene-therapy-market-woes-persist/753623/'; V='https://www.biopharmadive.com/news/vertex-earnings-casgevy-q4-2025/812243/'; BL='https://www.sec.gov/Archives/edgar/data/1293971/000129397125000009/blue-20241231.htm'
w('ramps.csv','therapy,company,approved_us,period,launch_year,usd_million,note,source_url',
 [['Zolgensma','Novartis','2019-05',y,i+1,s,'world',P if y<2025 else 'https://www.novartis.com/investors/financial-data/product-sales'] for i,(y,s) in enumerate([(2019,361),(2020,920),(2021,1350),(2022,1370),(2023,1210),(2024,1210),(2025,1232)])]+[
 ['Elevidys','Sarepta','2023-06',2023,1,200.4,'half year','https://www.businesswire.com/news/home/20240228046825/en'],
 ['Elevidys','Sarepta','2023-06',2024,2,820.8,'preliminary figure','https://www.businesswire.com/news/home/20250113863102/en/'],
 ['Elevidys','Sarepta','2023-06',2025,3,898.7,'label cut after deaths from liver failure','https://www.businesswire.com/news/home/20260225315000/en/'],
 ['Elevidys','Sarepta','2023-06','9M 2026',4,283.6,'102.0 + 98.1 + 83.5; Q4 guided similar to Q3','https://www.sec.gov/Archives/edgar/data/0000873303/000119312526449822/srpt-ex99_1.htm'],
 ['Casgevy','Vertex','2023-12',2024,1,'MISSING','109 people started treatment in 2024',V],
 ['Casgevy','Vertex','2023-12',2025,2,116,'64 people infused, 301 started by the end of 2025',V],
 ['Casgevy','Vertex','2023-12','9M 2026',3,218,'43 + 76 + 99','https://biospace.com/press-releases/vertex-reports-third-quarter-2026-financial-results'],
 ['Zynteglo','bluebird bio','2022-08',2023,1,16.7,'',BL],['Skysona','bluebird bio','2022-09',2023,1,12.4,'',BL],
 ['Zynteglo, Skysona, Lyfgenia','bluebird bio','2022 and 2023',2024,2,83.8,'37 infusions; split MISSING',BL],
 ['Luxturna','Spark','2017-12',2018,1,27.0,'US; 75 vials','https://www.sec.gov/Archives/edgar/data/1609351/000160935119000035/spark-exhibit991fullyear20.htm'],
 ['Luxturna','Spark','2017-12','9M 2019',2,28.2,'US; no figure after Roche bought it','https://www.sec.gov/Archives/edgar/data/1609351/000160935119000072/spark-201993010xq.htm'],
 ['Hemgenix','CSL','2022-11','to July 2026',4,'MISSING','more than 100 people treated for sale since approval; sales +25% in the year to June 2026','https://newsroom.csl.com/2026-07-24-Our-Continued-Commitment-to-the-Hemophilia-B-Community-An-Update-on-HEMGENIX-R-etranacogene-dezaparvovec-drlb-Supply-and-Patient-Access'],
 ['Kebilidi','PTC','2024-11','all',1,'MISSING','PTC gives no figure in the parts read','https://www.sec.gov/Archives/edgar/data/1070081/000110465926017575/tmb-20251231x10k.htm']])
R15=B+'000110465926122367/R15.htm'; F='https://data.sec.gov/api/xbrl/companyfacts/CIK0001590560.json'
w('share_count.csv','item,date,million_shares,price_usd,note,source_url',[
['Common shares','2021-10-21',46.214,'','',F],['Common shares','2022-10-28',46.815,'','',F],['Common shares','2023-11-02',47.811,'','',F],['Common shares','2024-10-31',48.743,'','',F],['Common shares','2025-11-06',62.292,'','',F],['Common shares','2026-07-24',69.366,'','',F],['Common shares','2026-11-02',70.139,'','latest cover page',F],
['Options','2026-09-30',4.899,16.14,'average strike',R15],['Restricted units','2026-09-30',2.535,'','',R15],['Performance units','2026-09-30',0.029,'','',R15],['Prepaid warrants','2026-09-30',0,'','all 0.526 exercised in August 2026',B+'000110465926122367/R14.htm'],
['Full count, treasury method','2026-12-24',73.46,19.09,'inference','rough_sum.py'],
['Share sale','2025-01',4.4,17.00,'70.1 million net; 0.7 more in February',B+'000110465926021898/qure-20251231x10k.htm'],['Share sale','2025-09',6.7,47.50,'323.7 million net with 0.5 of prepaid warrants',B+'000110465926021898/qure-20251231x10k.htm'],['Share sale','2026-06',5.69,45.50,'242.7 million net',B+'000110465926077336/tm2618428-2_424b5.htm']])
w('cash_debt.csv','item,period,usd_million,type,source_url',[['Cash and securities',a,b,'reported',c] for a,b,c in [('2025-09-30',694.2,Q3),('2025-12-31',622.5,B+'000110465926021898/qure-20251231x10k.htm'),('2026-03-31',586.6,F),('2026-06-30',810.3,F),('2026-09-30',768.4,Q3)]]+
[['Cash used in operations',q,v,'reported or difference of reported',F] for q,v in [('Q1 2024',-60.6),('Q2 2024',-32.7),('Q3 2024',-36.6),('Q4 2024',-52.8),('Q1 2025',-44.1),('Q2 2025',-39.9),('Q3 2025',-16.4),('Q4 2025',-77.6),('Q1 2026',-38.2),('Q2 2026',-28.6),('Q3 2026',-47.8)]]+
[['Hercules loan drawn','2026-09-30',50,'reported',B+'000110465926122367/R12.htm'],['Hercules, more after approval before June 2027','until 2027-09-30',100,'reported',B+'000110465926122367/R12.htm'],['Hercules, more at the lender\'s choice','',25,'reported',B+'000110465926122367/R12.htm'],['Royalty financing liability, repaid only from Hemgenix','2026-09-30',502.1,'reported',B+'000110465926122367/R13.htm'],['Up to, owed to former Corlieve holders','2026-09-30',162.4,'reported',B+'000110465926122367/qure-20260930x10q.htm']])
w('programs.csv','program,disease,stage_december_2026,latest,next_date,owed_to_others,source_url',[
['AMT-130','Huntington','US application accepted, priority review; UK under review','Four-year data 29 September 2026','2027-05-01','Cold Spring Harbor: single-digit royalty, fees, milestones',B+'000110465926120915/tm2628699d1_ex99-1.htm'],
['AMT-130 confirming trial','Huntington','Phase 3, not yet recruiting, 192 people','Record updated 22 December 2026','2032-12','','https://clinicaltrials.gov/study/NCT08000239'],
['AMT-260','Temporal lobe epilepsy','Phase 1/2','Six people at six months: three had 79% to 100% fewer seizures, three ranged from 33% fewer to 36% more','First half 2027','Up to 162.4 million USD to former Corlieve holders; Regenxbio mid single to low double digit; Inserm low single digit',B+'000110465926076044/qure-20260619xex99d1.htm'],
['AMT-191','Fabry','Phase 1/2','11 people; paused for liver signals, resumed August 2026','First half 2027','',Q3],
['AMT-162','SOD1 ALS','Stopped','Five people dosed, followed for safety','','','https://finance.yahoo.com/sectors/healthcare/articles/uniqure-q1-earnings-call-highlights-202009640.html'],
['Hemgenix','Hemophilia B','Sold by CSL','More than 100 people treated for sale since approval; supply limited in 2026','','Lowest royalty tier sold until 693.8 million is paid by June 2032 or 843.8 million by 2038',B+'000110465926122367/R13.htm']])
w('events.csv','date_or_window,event,what_it_could_change,status,source_url',[
['by 2026-12-31','First screening in the confirming trial','A trial that has started helps approval','Company target; record of 22 December still says not yet recruiting','https://clinicaltrials.gov/study/NCT08000239'],
['before 2027-05-01','FDA outside advisers','Odds of approval','Tentative, no date',B+'000110465926120915/tm2628699d1_ex99-1.htm'],
['2027-05-01','FDA decision','Range 28 to 34 USD if approved, top about 4 USD if refused (inference, event-day money)','Set',B+'000110465926120915/tm2628699d1_ex99-1.htm'],
['2027-05','Skyhawk pill, main result of FALCON-HD in Australia and New Zealand','Peak sales','Registry estimate','https://clinicaltrials.gov/study/NCT06873334'],
['first half 2027','AMT-260 and AMT-191 data','A small part of value','Company forecast',Q3],
['2027','UK decision','A small part of value; shows how a second agency reads the data','Under review, no date',Q3],
['2027-09-30','Last day to draw 100 million after an approval before June 2027','Cash','Contract',B+'000110465926122367/R12.htm'],
['2028-06','Pridopidine Phase 3','Rival','Registry estimate','https://clinicaltrials.gov/study/NCT07609108'],
['2028-12','Skyhawk world trial, 400 people','Peak sales','Registry estimate','https://clinicaltrials.gov/study/NCT07378644'],
['2030-04-02','Votoplam (Novartis) Phase 3, 770 people','Peak sales','Registry estimate','https://clinicaltrials.gov/study/NCT07326709'],
['2030-10-01','Hercules loan due','Cash','Contract',B+'000110465926021898/R17.htm'],
['2032-12','AMT-130 confirming trial, main result','Keeps or loses the approval','Registry estimate','https://clinicaltrials.gov/study/NCT08000239']])
w('deals.csv','target,buyer,announced,usd_million,price_per_share,premium_pct,stage,later,source_url',[
['AveXis','Novartis','2018-04',8700,'MISSING','MISSING','Before approval, gene therapy for a nerve disease','Zolgensma sold 1.2 to 1.4 billion a year','https://fortune.com/2018/04/09/novartis-avexis-gene-therapy/'],
['Spark','Roche','2019-02',4300,114.50,122,'Just approved, eye gene therapy','740 million Swiss francs written off in 2022','https://www.roche.com/media/releases/med-cor-2019-02-25'],
['Audentes','Astellas','2019-12',3000,'MISSING','MISSING','Middle stage, muscle gene therapy','','https://fortune.com/2019/12/03/astellas-gene-therapy-deal/'],
['Prevail','Lilly','MISSING',880,22.50,'MISSING','Early stage, brain gene therapy; up to 4.00 a share more','One of its therapies later stopped','https://es.tradingview.com/chart/PRVL/xhOgllMs-Lilly-to-acquire-Prevail-for-22-50-per-share-in-cash'],
['Avidity','Novartis','2025-10',12000,72.00,46,'Phase 3, muscle, not a gene therapy','','https://www.statnews.com/2025/10/26/novartis-acquire-avidity-rna-neuromuscular-diseases/'],
['Adverum','Lilly','MISSING','MISSING',3.56,'MISSING','Phase 3, eye gene therapy; up to 8.91 a share more','','https://www.biopharmadive.com/news/lilly-adverum-gene-therapy-deal-acquisition-eye-disease-amd/803746/'],
['Neurona','UCB','2026',650,'private','','Epilepsy cell therapy; up to 1,150 in all','Same disease as AMT-260','https://dealroom.co/news/127455-ucb-pays-up-to-1-15b-for-neurona-s-epilepsy-cell-therapy-bet-1/'],
['LoQus23','Lilly','2026-11','MISSING','private','','Huntington pill before human tests; up to 725 in all','','https://www.fiercebiotech.com/biotech/eli-lilly-inks-725m-loqus23-deal-zero-huntingtons-target']])
FD='https://www.fda.gov/vaccines-blood-biologics/cellular-gene-therapy-products/approved-cellular-and-gene-therapy-products'
ok1='Luxturna Zolgensma Zynteglo Skysona Hemgenix Vyjuvek Elevidys Casgevy Lyfgenia Lenmeldy Beqvez Kebilidi Encelto Papzimeos Itvisma Waskyra Otarmeni Genglycos Voceryq Imlygic'.split()
ext={'Zolgensma':'https://neurologylive.com/view/unprecedented-improvements-sma-type-1-zolgensma','Skysona':'https://fda.gov/media/162098/download','Lenmeldy':'https://www.fda.gov/media/177578/download','Kebilidi':'https://fda.gov/media/184353/download'}
late=[['Adstiladrin','2020-04','manufacturing','approved 2022-12','no','https://fda.gov/media/164532/download'],['Roctavian','2020-08','evidence: wanted two-year data','approved later','no','https://insights.citeline.com/PS142765/Not-Such-A-Sure-Thing-FDA-Knocks-Back-BioMarins-Roctavian/'],['Zevaskyn','2024-04','manufacturing (secondary)','approved 2025-04-28','no','https://www.fda.gov/vaccines-blood-biologics/development-approval-process-cber/2025-biological-license-application-approvals'],['Kresladi','2024-06','manufacturing','approved 2026-03-26','no','https://www.biopharmadive.com/news/rocket-pharma-fda-reject-gene-therapy-kresladi-manufacturing/720145/'],['Fayuvi','2025-07','manufacturing','approved 2026-09-17','yes','https://www.neurologylive.com/view/fda-approves-ux111-first-gene-therapy-sanfilippo-syndrome-type-a'],['Tudriqev','2025-07 and 2026-04','evidence','approved 2026-08-06, after a panel voted 10 to 3 for','no','https://www.fda.gov/vaccines-blood-biologics/development-approval-process-cber/2026-biological-license-application-approvals'],['RGX-121','2026-02','evidence: outside comparison and marker','not approved; new hold August 2026','yes','https://biopharmadive.com/news/regenxbio-fda-reject-gene-therapy-mps-hunter-syndrome/811775']]
w('precedents.csv','therapy,first_decision,refused_when,reason,outcome,main_proof_against_outside_group,source_url',
 [[t,'approved (no earlier refusal found)','','','approved','yes' if t in ext else 'no or not checked',ext.get(t,FD)] for t in ok1]+[[a,'refused',b,c,d,e,u] for a,b,c,d,e,u in late])
# facts
f=[]
def a(d,v,u,p,t,s,n=''): f.append([len(f)+1,d,v,u,p,t,s,n])
a('Price',19.09,'USD','2026-12-24','reported','https://stockanalysis.com/stocks/qure/','shared px file')
a('Cash and securities',768.4,'USD million','2026-09-30','reported',Q3)
a('Runway, last year covered',2030,'year','2026-11-04','guidance',Q3,'into 2030')
a('Revenue',5.196,'USD million','Q3 2026','reported',Q3,'mostly royalties that go to the royalty buyer')
a('Research spending',35.5,'USD million','Q3 2026','reported',Q3); a('Selling and office cost',23.9,'USD million','Q3 2026','reported',Q3); a('Net loss',61.2,'USD million','Q3 2026','reported',Q3)
a('Research spending',140.7,'USD million','FY2025','reported',F); a('Selling and office cost',65.5,'USD million','FY2025','reported',F); a('Stock pay',17.7,'USD million','FY2025','reported',F); a('Stock pay',15.6,'USD million','9M 2026','reported',F)
a('Common shares',70.139,'million','2026-11-02','reported',F); a('Options',4.899,'million','2026-09-30','reported',R15,'average strike 16.14'); a('Restricted units',2.535,'million','2026-09-30','reported',R15)
a('Loan drawn',50,'USD million','2026-09-30','reported',B+'000110465926122367/R12.htm','rate at least 9.45%, end charge 5.5%')
a('Royalty liability',502.1,'USD million','2026-09-30','reported',B+'000110465926122367/R13.htm','paid only from Hemgenix royalties')
a('Royalties passed to buyer',15.3,'USD million','FY2025','reported',B+'000110465926021898/R18.htm'); a('Royalties passed to buyer',15.4,'USD million','9M 2026','reported',B+'000110465926122367/R13.htm')
a('Tax losses, Netherlands',539.2,'USD million','2025-12-31','reported',B+'000110465926021898/R26.htm'); a('Dutch tax rate',25.8,'percent','2025','reported',B+'000110465926021898/R26.htm')
K10=B+'000110465926021898/qure-20251231x10k.htm'
a('People with symptoms, US',40000,'people','2025 report','reported',K10,'company estimate'); a('People with Huntington, US, EU and UK',75000,'people','2025 report','reported',K10,'company estimate')
a('Early-stage share, insured by employers',53.7,'percent','2022 paper','reported','https://informahealthcare.com/doi/full/10.1080/13696998.2022.2076997','search summary; page refused')
a('Early-stage share, Medicare',23.4,'percent','2022 paper','reported','https://karger.com/ned/article/56/3/192/825243/'); a('Early-stage share, Medicaid under 65',22.6,'percent','2022 paper','reported','https://karger.com/ned/article/56/3/192/825243/')
a('New cases a year per 100,000, North America',1.21,'per 100000','2011 to 2022','reported','https://pmc.ncbi.nlm.nih.gov/articles/PMC10086981/','two studies, 0.14 to 2.29'); a('New cases a year per 100,000, Europe',0.38,'per 100000','2011 to 2022','reported','https://pmc.ncbi.nlm.nih.gov/articles/PMC10086981/','0.27 to 0.49')
a('Screened and taken into the first trial',31,'percent','2026 paper','reported',LAN,'44 of 144')
a('Surgery time, low',12,'hours','2026','reported','https://news.umiamihealth.org/?p=12449','search summary'); a('Surgery time, high',18,'hours','2026','reported','https://news.umiamihealth.org/?p=12449','search summary')
a('Hospitals ready at launch',15,'hospitals','2026-11','guidance','https://www.webull.com/news/15827976911479808','could grow to 25 to 30')
a('Broker list price guess, US',1.7,'USD million','2026-06','consensus','https://www.biopharmadive.com/news/uniqure-huntingtons-four-year-data-gene-therapy-results/831611/','one broker')
for y,v,n in [(2026,21.3,8),(2027,116.5,8),(2028,362.9,8),(2029,596.1,6),(2030,819.3,6)]: a('Revenue, analysts\' average',v,'USD million','FY%d'%y,'consensus','https://financialmodelingprep.com/','FMP, %d analysts'%n)
a('Peak sales, highest analyst',4000,'USD million','by 2032','consensus','https://www.genengnews.com/topics/genome-editing/fda-sets-may-1-pdufa-action-date-for-uniqures-huntingtons-disease-gene-therapy/'); a('Peak sales, average of others',1700,'USD million','peak','consensus','https://www.genengnews.com/topics/genome-editing/fda-sets-may-1-pdufa-action-date-for-uniqures-huntingtons-disease-gene-therapy/')
a('Approved after a yes vote',97,'percent','2010 to 2021','reported','https://pmc.ncbi.nlm.nih.gov/articles/PMC10329213/','142 of 147; 85% within a year'); a('Approved after a no vote',33,'percent','2010 to 2021','reported','https://pmc.ncbi.nlm.nih.gov/articles/PMC10329213/','20 of 60; 12% within a year')
a('Gene therapies approved at first decision',74,'percent','to December 2026','inference','precedents.csv','20 of 27'); a('Same, proof against an outside group',67,'percent','to December 2026','inference','precedents.csv','4 of 6')
a('Odds of approval used',60,'percent','2027-05-01','inference','rough_sum.md','45 to 75')
a('Main patent end',2035,'year','US 10,174,321','reported','https://patents.google.com/patent/US10174321B2/en','Google estimate, 23 December 2035, before any extension')
a('Short interest',8.68,'million shares','December 2026','reported','https://stockanalysis.com/stocks/qure/statistics/','14.9% of free shares')
w('facts.csv','id,description,value,unit,period_or_asof,type,source_url,note',f); print(len(f))
