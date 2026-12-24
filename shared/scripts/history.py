"""Build standardised annual and quarterly history from SEC companyfacts XBRL.
Q4 = FY less 9M. Every figure keeps tag, form, accession and filing date. Latest filing wins (captures restatements)."""
import json, sys, csv, datetime as dt
from universe import *
D=dt.date.fromisoformat
FLOW={ # standard line -> ordered candidate tags (first with data for the period wins)
 'revenue':['RevenueFromContractWithCustomerExcludingAssessedTax','Revenues','RevenueFromContractWithCustomerIncludingAssessedTax'],
 'cogs':['CostOfRevenue','CostOfGoodsAndServicesSold'],
 'gross_profit':['GrossProfit'],
 'rnd':['ResearchAndDevelopmentExpense','ResearchAndDevelopmentExpenseExcludingAcquiredInProcessCost'],
 'sga':['SellingGeneralAndAdministrativeExpense'],'gna':['GeneralAndAdministrativeExpense'],'snm':['SellingAndMarketingExpense'],
 'opex':['OperatingExpenses','CostsAndExpenses'],
 'op_income':['OperatingIncomeLoss'],'interest_exp':['InterestExpenseNonoperating','InterestExpense','InterestExpenseDebt'],
 'interest_inc':['InvestmentIncomeInterest','InterestIncomeOther','InvestmentIncomeInterestAndDividend'],
 'pretax':['IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest','IncomeLossFromContinuingOperationsBeforeIncomeTaxesMinorityInterestAndIncomeLossFromEquityMethodInvestments'],
 'tax':['IncomeTaxExpenseBenefit'],'net_income':['ProfitLoss','NetIncomeLoss'],'ni_parent':['NetIncomeLoss'],
 'cfo':['NetCashProvidedByUsedInOperatingActivities'],'cfi':['NetCashProvidedByUsedInInvestingActivities'],'cff':['NetCashProvidedByUsedInFinancingActivities'],
 'fx':['EffectOfExchangeRateOnCashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents'],
 'dcash':['CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalentsPeriodIncreaseDecreaseIncludingExchangeRateEffect','CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalentsPeriodIncreaseDecreaseExcludingExchangeRateEffect'],
 'capex':['PaymentsToAcquirePropertyPlantAndEquipment','PaymentsToAcquireProductiveAssets'],
 'acq':['PaymentsToAcquireBusinessesNetOfCashAcquired'],
 'da':['DepreciationDepletionAndAmortization','DepreciationAndAmortization','DepreciationAmortizationAndAccretionNet'],
 'sbc':['ShareBasedCompensation'],'equity_iss':['ProceedsFromIssuanceOfCommonStock'],
 'shares_wtd':['WeightedAverageNumberOfDilutedSharesOutstanding','WeightedAverageNumberOfShareOutstandingBasicAndDiluted','WeightedAverageNumberOfSharesOutstandingBasic']}
STOCK={
 'cash':['CashAndCashEquivalentsAtCarryingValue'],'cash_restricted_total':['CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents'],
 'st_inv':['MarketableSecuritiesCurrent','ShortTermInvestments','AvailableForSaleSecuritiesDebtSecuritiesCurrent'],
 'lt_inv':['MarketableSecuritiesNoncurrent','LongTermInvestments','AvailableForSaleSecuritiesDebtSecuritiesNoncurrent'],
 'ar':['AccountsReceivableNetCurrent','ReceivablesNetCurrent'],'contract_assets':['ContractWithCustomerAssetNetCurrent'],
 'inventory':['InventoryNet'],'prepaids':['PrepaidExpenseAndOtherAssetsCurrent','PrepaidExpenseCurrent'],'cur_assets':['AssetsCurrent'],
 'ppe':['PropertyPlantAndEquipmentNet','PropertyPlantAndEquipmentAndFinanceLeaseRightOfUseAssetAfterAccumulatedDepreciationAndAmortization'],'goodwill':['Goodwill'],
 'intangibles':['IntangibleAssetsNetExcludingGoodwill','FiniteLivedIntangibleAssetsNet'],'assets':['Assets'],
 'ap':['AccountsPayableCurrent'],'accrued':['AccruedLiabilitiesCurrent'],
 'contract_liab_cur':['ContractWithCustomerLiabilityCurrent'],'contract_liab_nc':['ContractWithCustomerLiabilityNoncurrent'],'cur_liab':['LiabilitiesCurrent'],
 'debt_cur':['LongTermDebtCurrent','DebtCurrent','ConvertibleNotesPayableCurrent','NotesPayableCurrent'],'debt_nc':['LongTermDebtNoncurrent','ConvertibleLongTermNotesPayable','ConvertibleDebtNoncurrent','ConvertibleNotesPayable','LongTermNotesPayable','OtherLongTermDebt','LongTermDebt'],
 'liabilities':['Liabilities'],'equity_total':['StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest','StockholdersEquity'],'equity_parent':['StockholdersEquity'],
 'mezz':['TemporaryEquityCarryingAmountAttributableToParent','RedeemableNoncontrollingInterestEquityCarryingAmount'],'liab_equity':['LiabilitiesAndStockholdersEquity'],'rpo':['RevenueRemainingPerformanceObligation']}
def load(t):
    f=json.loads((RAW/f'facts_{t}.json').read_text())['facts']; out={}
    for ns in ('us-gaap','dei','ifrs-full'):
        for tag,v in f.get(ns,{}).items():
            for unit,rows in v['units'].items(): out.setdefault(tag,[]).extend(dict(r,unit=unit) for r in rows)
    return out
def best(F,tags,start,end,flow):
    for tag in tags:
        c=[r for r in F.get(tag,[]) if r['end']==end and (not flow or abs((D(r['start'])-start).days)<=6)] if not flow or start else []
        if c: r=max(c,key=lambda r:r['filed']); return dict(val=r['val'],tag=tag,form=r['form'],accn=r['accn'],filed=r['filed'])
    return None
def periods(F):
    """Fiscal years from 10-K duration facts; quarters in between from 10-Q facts."""
    ann={}; q=set()
    for tag in FLOW['net_income']+FLOW['cfo']+FLOW['revenue']:
        for r in F.get(tag,[]):
            if 'start' not in r: continue
            n=(D(r['end'])-D(r['start'])).days
            if 350<=n<=380 and r['form'].startswith(('10-K','10-KT','20-F')): ann[r['end']]=r['start']
            if 80<=n<=100: q.add((r['start'],r['end']))
    return ann,sorted(q,key=lambda x:x[1])
def build(t, tag_override=None):
    F=load(t); fl={**FLOW,**{k:v for k,v in (tag_override or {}).items() if k in FLOW}}; st={**STOCK,**{k:v for k,v in (tag_override or {}).items() if k in STOCK}}
    ann,qs=periods(F); A={}; Q={}
    for e,s in sorted(ann.items())[-6:]:
        A[e]={'start':s,**{k:best(F,v,D(s),e,True) for k,v in fl.items()},**{k:best(F,v,None,e,False) for k,v in st.items()}}
    ends=sorted({e for _,e in qs}|set(ann))[-14:]
    for e in ends:
        fy=[(s,x) for x,s in ann.items() if s<e<=x]; fs=D(fy[0][0]) if fy else D(max(ann))+dt.timedelta(1) if ann else D(e[:4]+'-01-01')  # no annual report yet: assume calendar years
        prev=[x for x in ends if x<e and D(x)>fs]; pe=prev[-1] if prev else None
        row={}
        for k,v in fl.items():
            r=None
            for s,x in qs:
                if x==e and (r:=best(F,v,D(s),e,True)): break
            if not r:  # derive from cumulative YTD
                a=best(F,v,fs,e,True)
                if a and pe is None: r=a
                elif a and k!='shares_wtd':
                    b=best(F,v,fs,pe,True)
                    if b: r=dict(a,val=a['val']-b['val'],tag=a['tag']+(' (YTD difference)' if a['tag']==b['tag'] else f" less {b['tag']} (YTD)"))
            row[k]=r
        row.update({k:best(F,v,None,e,False) for k,v in st.items()}); Q[e]=row
    return A,Q
def dump(t,ov=None):
    A,Q=build(t,ov); p=(PROC if t not in U else ROOT/f'companies/{t}/data/processed')/f'xbrl_history{"" if t in U else "_"+t}.csv'
    with p.open('w',newline='') as f:
        w=csv.writer(f); w.writerow(['line','freq','period_end','value','tag','form','accession','filed'])
        for fr,X in (('A',A),('Q',Q)):
            for e,row in X.items():
                for k,r in row.items():
                    if isinstance(r,dict): w.writerow([k,fr,e,r['val'],r['tag'],r['form'],r['accn'],r['filed']])
    return A,Q
if __name__=='__main__':
    for t in sys.argv[1:] or [x for x in U if U[x][1]]+list(EXTRA_CIK):
        A,Q=dump(t); print('\n==',t)
        for nm,X in (('A',list(A.items())[-4:]),('Q',list(Q.items())[-9:])):
            print(nm,' '.join(e for e,_ in X))
            for k in list(FLOW)+list(STOCK):
                v=[row.get(k) for _,row in X]
                if any(v): print(f'  {k:22s}',' '.join('      .' if not x else f"{x['val']/1e6:9.1f}" for x in v))
