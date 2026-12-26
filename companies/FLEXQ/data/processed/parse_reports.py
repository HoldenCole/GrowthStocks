import re,csv,sys
R='/home/user/GrowthStocks/companies/FLEXQ/data/'
M=dict((l.split()[0].split('/')[1],l.split()[1]) for l in open(R+'raw/pdfmap.txt'))
# file, period, period_end, IS column idx for quarter, FY column (in Q4 report)
F=[('a1552c1711022169_f2ec9.pdf','Q4 2021','2021-12-31','FY 2021'),('ba3dc8b3c6159696_5e7e3.pdf','Q4 2022','2022-12-31','FY 2022'),('9e19f8475cd08f13_ed33b.pdf','Q4 2023','2023-12-31','FY 2023'),('b478d937db85d881_ebee2.pdf','Q1 2024','2024-03-31',0),('a1073ecaca58e45e_15a25.pdf','Q2 2024','2024-06-30',0),('3096154_8ad01.pdf','Q3 2024','2024-09-30',0),('q4-2024-report-eng_231ca.pdf','Q4 2024','2024-12-31','FY 2024'),('q1-2025-report-eng_057c9.pdf','Q1 2025','2025-03-31',0),('q2-2025-report-eng_560d0.pdf','Q2 2025','2025-06-30',0),('q3-2025-report-eng_fc671.pdf','Q3 2025','2025-09-30',0),('q4-2025-report-eng_089c8.pdf','Q4 2025','2025-12-31','FY 2025'),('q1-2026-report-eng_98e7a.pdf','Q1 2026','2026-03-31',0),('q2-2026-report-eng_65958.pdf','Q2 2026','2026-06-30',0),('q3-2026-report-eng_ca1ed.pdf','Q3 2026','2026-09-30',0)]
NUM=re.compile(r'^-?\d{1,3}(?: \d{3})*$|^-$|^-?\d+[.,]\d+$')
def split(l):
    parts=[p.strip() for p in re.split(r'\s{2,}',l.strip()) if p.strip()]
    lab=[];nums=[]
    for p in parts:
        p=p.replace('–','-').replace('−','-')
        if NUM.match(p): nums.append(p)
        else:
            m=re.match(r'^(.*?[A-Za-z*)])\s+(-?\d.*|-)$',p) if not nums else None
            q=[]
            if nums:
                # two numbers with single space
                q=re.findall(r'-?\d{1,3}(?: \d{3})+|-?\d{1,3}(?!\d)|-(?=\s|$)',p); nums+=q
            else: lab.append(p)
    return ' '.join(lab),nums
rows=[]
for f,per,end,fy in F:
    t=open(R+'raw/txt/'+f+'.txt').read(); pages=t.split('\f'); sec=None
    for pn,pg in enumerate(pages,1):
        fl=re.sub(r'\s+',' ',pg)
        if 'PARENT COMPANY' in fl or 'QUARTERLY OVERVIEW' in fl or 'CONSOLIDATED CHANGES' in fl: continue
        if re.search(r'CONSOLIDATED INCOME STATEMENT|Goods for resale',fl) and 'Net sales' in fl and 'Goods for resale' in fl: sec='income'
        elif 'CONSOLIDATED BALANCE SHEET' in fl or ('TOTAL ASSETS' in fl.upper() and 'Inventories' in fl): sec='balance'
        elif re.search(r'OPERATING ACTIVITIES',fl) and re.search(r'INVEST',fl): sec='cash flow'
        else: continue
        prev=''
        for l in pg.split('\n'):
            if not l.strip(): continue
            lab,n=split(l)
            if re.search(r'^(TSEK|Q\d 20)|FlexQube AB|^Specification|Oct-Dec|Jan-|Quarter',l.strip()): prev='';continue
            if not n: prev=lab; continue
            if not lab: lab=prev+' (cont.)'
            rows.append((per,end,fy,sec,lab,n,f,pn)); prev=lab
import json; json.dump(rows,open(sys.argv[1],'w'))   # argument 1: where to write the parsed rows; build_accounts.py reads them
from collections import Counter
for f,per,end,fy in F:
    c=Counter(); [c.update([(r[3],len(r[5]))]) for r in rows if r[0]==per]; print(per,dict(c))
