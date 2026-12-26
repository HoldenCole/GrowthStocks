"""Builds accounts.csv, accounts_checks.csv and quarterly.csv from the text of FlexQube's own reports (rows parsed beforehand into a JSON file given as argument 1).
Money in thousand kronor in the reports, written in kronor. Run: python3 -I companies/FLEXQ/data/processed/build_accounts.py rows.json"""
import csv,json,re,sys,glob
from pathlib import Path
P=Path(__file__).resolve().parent; RAW=P.parent/'raw'
M=dict((l.split()[0].split('/')[1],l.split()[1]) for l in open(RAW/'pdfmap.txt'))
AR={'FY 2021':'a30eb54d1ce80c2d_dff1a.pdf','FY 2022':'ba19d13f3068b93c_2969a.pdf','FY 2023':'a7dcd860ee89d747_9581d.pdf','FY 2024':'flexqubes-arsredovisning-2024_144ee.pdf','FY 2025':'arsredovisning_2025_b7fee.pdf'}
CLEAN={r'^Cash flow from operating activities before.*':'Cash flow before changes in working capital',r'^Earnings per share.*':'Earnings per share (SEK)',r'^Cash and cash equivalents at the beg.*':'Cash at start of period',r'^CASH AND CASH EQUIVALENTS AT THE.*|^OF THE PERIOD.*|^THE PERIOD.*|^12 935 33 146.*':'Cash at end of period',r'^Totalt? operating expenses':'Total operating expenses',r'^Total current recievables':'Total current receivables',r'^Cash flow from invest.*':'Cash flow from investing activities',r'^Cash flow from financing.*':'Cash flow from financing activities',r'^(period|working capital) \(cont.*':None}
def clean(l):
    l=l.replace('*','').strip()
    for k,v in CLEAN.items():
        if re.match(k,l,re.I) : return v
    return l.replace(' (cont.)','').strip()
def num(s): return 0.0 if s=='-' else float(s.replace(' ','').replace(',','.'))
rows=json.load(open(sys.argv[1])); out=[];D={}
for per,end,fy,sec,lab,n,f,pg in rows:
    if re.search('Overdraft limit|Unused part|Owner of the|^Attributable',lab): continue
    l=clean(lab)
    if not l: continue
    if l in('cash flow','of the') : continue
    k=1 if 'per share' in l else 1000
    half=None
    sect='equity and liabilities' if False else sec
    def put(p,v):
        key=(p,sec+': '+l)
        if key in D:                              # the same words twice (loans long and short, income in equity)
            key=(p,sec+': '+l+' (short-term)')
            if key in D or sec!='balance': return
        D[key]=v; out.append([p,end,key[1],round(v*k,2) if k==1 else int(v*k),M[f],pg])
    put(per,num(n[0]))
    if fy: put(fy,num(n[2] if sec!='balance' else n[0]))
out.sort(key=lambda r:(r[1],r[0]))
csv.writer(open(P/'accounts.csv','w',newline='')).writerows([['period','period_end','line','value_sek','source_url','page']]+out)
g=lambda p,l:D.get((p,l)); C=[]
def chk(p,t,a,b,tol=2,why=''):
    if a is None or b is None: C.append([p,t,a,b,'','NOT TESTED',why or 'line missing']); return
    d=a-b; C.append([p,t,int(a*1000),int(b*1000),int(round(d*1000)),'ok' if abs(d)<=tol else 'DIFFERENCE',why if abs(d)>tol else ('rounding in thousands' if d else '')])
pers=[]; [pers.append(r[0]) for r in out if r[0] not in pers]
for p in pers:
    chk(p,'assets = equity and liabilities',g(p,'balance: TOTAL ASSETS') or g(p,'balance: Total assets'),g(p,'balance: TOTAL EQUITY AND LIABILITIES'))
    chk(p,'equity + long + short liabilities = total',sum(g(p,'balance: '+x) or 0 for x in('Total equity','Total non-current liabilities','Total current liabilities')),g(p,'balance: TOTAL EQUITY AND LIABILITIES'))
    chk(p,'operating + investing + financing = cash flow',sum(g(p,'cash flow: '+x) or 0 for x in('Cash flow from operating activities','Cash flow from investing activities','Cash flow from financing activities')),g(p,'cash flow: CASH FLOW FOR THE PERIOD'))
    chk(p,'start cash + flow + currency = end cash',sum(g(p,'cash flow: '+x) or 0 for x in('Cash at start of period','CASH FLOW FOR THE PERIOD','Exchange difference in cash and cash equivalents')),g(p,'cash flow: Cash at end of period'))
    chk(p,'end cash = balance sheet cash',g(p,'cash flow: Cash at end of period'),g(p,'balance: Cash and cash equivalents'))
    chk(p,'EBIT + financial net + tax = income',sum(g(p,'income: '+x) or 0 for x in('Operating income (EBIT)','Total financial items','Income taxes')),g(p,'income: Income for the period'))
for y in('2024','2025'):
    for l in('income: Net sales','income: Operating income (EBIT)','income: Income for the period','cash flow: Cash flow from operating activities'):
        chk('FY '+y,'four quarters = year, '+l,sum(g(f'Q{q} {y}',l) for q in(1,2,3,4)),g('FY '+y,l))
for y in('FY 2021','FY 2022','FY 2023','FY 2024','FY 2025'):              # unaudited year-end report against the audited annual report
    t=re.sub(r'[\u2212\u2013]','-',open(RAW/'txt'/(AR[y]+'.txt')).read()); t=re.sub(r'(?<=\d) (?=\d{3}\b)',' ',t); miss=[];n=0
    for (p,l),v in D.items():
        if p==y and abs(v)>=1000:
            n+=1; s=f'{int(abs(v)):,}'.replace(',',' ')
            if s not in t: miss.append(f'{l} {int(v)}')
    C.append([y,f'{n} lines of the year-end report found in the audited annual report',n-len(miss),n,-len(miss),'ok' if not miss else 'DIFFERENCE','; '.join(miss)[:600]])
W={'FY 2023':'Only a subtotal: the annual report lays out total operating costs differently. Every single cost line agrees.','FY 2024':'Only a subtotal: the annual report lays out total operating costs differently. Every single cost line agrees.','FY 2025':'Subtotal as above; EBITDA is not printed in the annual report; depreciation in the cash flow is 8,701 there against 7,529, moved from other non-cash items. Operating cash flow is the same.'}
for x in C:
    if x[5]=='DIFFERENCE' and x[0] in W: x[-1]+=' WHY: '+W[x[0]]
csv.writer(open(P/'accounts_checks.csv','w',newline='')).writerows([['period','test','left_sek','right_sek','difference_sek','result','why']]+C)
print(len(out),'rows'); [print(c) for c in C if c[5]!='ok']; print(sum(c[5]=='ok' for c in C),'ok of',len(C))
