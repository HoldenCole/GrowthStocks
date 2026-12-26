"""Quarterly and yearly accounts of Hyperfine from SEC company facts. Run: python3 -I companies/HYPR/data/processed/make_quarters.py. $ thousands."""
import json,csv
from datetime import date
from pathlib import Path
H=Path(__file__).resolve().parent; F=json.load(open(H.parents[3]/'shared/data/raw/facts_HYPR.json'))['facts']['us-gaap']
T=dict(sales='RevenueFromContractWithCustomerExcludingAssessedTax',cost_of_sales='CostOfGoodsAndServicesSold',gross_profit='GrossProfit',research='ResearchAndDevelopmentExpense',general='GeneralAndAdministrativeExpense',selling='SellingAndMarketingExpense',operating_result='OperatingIncomeLoss',net_result='NetIncomeLoss',warrant_revaluation='FairValueAdjustmentOfWarrants',stock_pay='AllocatedShareBasedCompensationExpense',cash_from_operations='NetCashProvidedByUsedInOperatingActivities',equipment='PaymentsToAcquirePropertyPlantAndEquipment',cash_from_financing='NetCashProvidedByUsedInFinancingActivities',net_result2='ProfitLoss',stock_pay2='ShareBasedCompensation')
def d(tag):
    o={}
    for a in F[tag]['units']['USD']:
        if a.get('start') and a['end']>='2020-01-01' and not(tag=='NetIncomeLoss' and a['start']=='2022-01-01' and a['val']==-44238000): o[(a['start'],a['end'])]=a['val']   # later filings overwrite; the 10-K of March 2025 tags the 2023 loss as 2022 by mistake
    return o
def q(tag,y,k):
    x=d(tag); s=[f'{y}-01-01',f'{y}-04-01',f'{y}-07-01',f'{y}-10-01'][k-1]; e=[f'{y}-03-31',f'{y}-06-30',f'{y}-09-30',f'{y}-12-31']
    if (s,e[k-1]) in x: return x[(s,e[k-1])]
    a=x.get((f'{y}-01-01',e[k-1])); b=0 if k==1 else x.get((f'{y}-01-01',e[k-2]))
    if b is None and k==4: b=sum(q(tag,y,i) or 0 for i in(1,2,3))
    return None if a is None or b is None else a-b
def inst(tag,e):
    v=None
    for a in F[tag]['units']['USD']:
        if a['end']==e: v=a['val']
    return v
rows=[]
P=[(y,k) for y in range(2022,2027) for k in(1,2,3,4) if (y,k)<=(2026,3)]
cols=list(T)
def f(v): return '' if v is None else round(v/1000)
def line(lbl,g,e):
    r={c:g(T[c]) for c in cols}
    r['net_result']=r['net_result'] if r['net_result'] is not None else r['net_result2']; r['stock_pay']=r['stock_pay'] if r['stock_pay'] is not None else r['stock_pay2']
    if r['gross_profit'] is None and r['sales'] and r['cost_of_sales']: r['gross_profit']=r['sales']-r['cost_of_sales']
    m=round(100*r['gross_profit']/r['sales'],1) if r['sales'] else ''
    return [lbl]+[f(r[c]) for c in cols[:-2]]+[m]+[f(inst(t,e)) for t in('CashAndCashEquivalentsAtCarryingValue','RevenueRemainingPerformanceObligation','AccountsReceivableNetCurrent','InventoryNet','StockholdersEquity')]
head=['period']+cols[:-2]+['gross_margin_pct','cash_end','contracted_not_yet_booked','receivables','inventory','equity']
E={1:'03-31',2:'06-30',3:'09-30',4:'12-31'}
Q=[line(f'Q{k} {y}',lambda t,y=y,k=k:q(t,y,k),f'{y}-{E[k]}') for y,k in P]
Y=[line(str(y),lambda t,y=y:d(t).get((f'{y}-01-01',f'{y}-12-31')),f'{y}-12-31') for y in range(2020,2026)]
for n,R in(('quarters.csv',Q),('years.csv',Y)):
    csv.writer(open(H/n,'w',newline='')).writerows([head]+R)
for r in[head]+Q+Y: print(*r,sep='\t')
