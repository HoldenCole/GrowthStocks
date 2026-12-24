"""Turn XBRL history into the standard lines used by modelkit. All values in millions.
Plugs are explicit: 'other' lines = reported total less the lines shown, so every statement ties to the filing."""
import json, datetime as dt
from history import build, FLOW, STOCK
from universe import *
DEBT_TAGS=['LongTermDebt','LongTermDebtNoncurrent','LongTermDebtCurrent','DebtCurrent','ConvertibleNotesPayable','ConvertibleLongTermNotesPayable','ConvertibleDebtNoncurrent','ConvertibleNotesPayableCurrent','LongTermNotesPayable','NotesPayableCurrent','OtherLongTermDebt','DebtLongtermAndShorttermCombinedAmount','ConvertibleDebtCurrent','ShortTermBorrowings','LineOfCredit']
def V(row,k):
    r=row.get(k); return None if not r else r['val']/1e6
def standard(t, override=None, fix=None, seg=None, kpis=None):
    """fix: {('Q','2026-09-30','inv'): value_in_millions} manual corrections (must be sourced in cfg sources)
       seg: {'A': {period_end: {'seg_launch': v}}, 'Q': {...}} from filings."""
    A,Q=build(t,override); out={}; src=[]
    for fr,X in (('A',A),('Q',Q)):
        out[fr]={}
        for e,r in X.items():
            v=lambda k:V(r,k); z=lambda k:v(k) or 0.0; o={}
            if v('revenue') is None: continue
            o['rev']=v('revenue'); o['cogs']=v('cogs') if v('cogs') is not None else (o['rev']-v('gross_profit') if v('gross_profit') is not None else None)
            o['rnd']=z('rnd'); o['sga']=v('sga') if v('sga') is not None else z('gna')+z('snm')
            o['ebit_rep']=v('op_income')
            if o['cogs'] is None: o['cogs']=0.0
            o['other_opex']=o['rev']-o['cogs']-o['rnd']-o['sga']-(v('op_income') if v('op_income') is not None else 0)
            o['int_exp']=z('interest_exp'); o['int_inc']=z('pretax')-z('op_income')+o['int_exp']; o['tax']=z('tax'); 
            o['ni_rep']=v('net_income'); 
            if o['ni_rep'] is not None and abs(z('pretax')-o['tax']-o['ni_rep'])>.05: o['int_inc']+=o['ni_rep']-(z('pretax')-o['tax']); o['_note']='int_inc includes equity-method / discontinued items'
            o['da']=z('da'); o['sbc']=z('sbc'); o['shares_wtd']=v('shares_wtd')
            if v('cfo') is not None:
                o['cfo']=v('cfo'); o['capex']=z('capex'); o['acq']=z('acq'); o['cfi_oth']=z('cfi')+o['capex']+o['acq']; o['equity_iss']=z('equity_iss'); o['cff_oth']=z('cff')-o['equity_iss']; o['fx']=z('fx')
                if v('dcash') is not None:
                    o['dcash_rep']=v('dcash') if abs(z('cfo')+z('cfi')+z('cff')+z('fx')-v('dcash'))<.6 else v('dcash')+z('fx')
            if v('assets') is not None:
                o['cash']=max(z('cash'),z('cash_restricted_total'))+z('st_inv')+z('lt_inv'); o['ar']=z('ar')+z('contract_assets'); o['inv']=z('inventory')
                rc=z('cash_restricted_total')-z('cash') if v('cash_restricted_total') else 0
                o['oca']=z('cur_assets')-z('cash')-z('st_inv')-o['ar']-o['inv']; o['ppe']=z('ppe'); o['intang']=z('intangibles'); o['goodwill']=z('goodwill')
                o['onca']=v('assets')-z('cur_assets')-o['ppe']-o['intang']-o['goodwill']-z('lt_inv')-rc
                o['assets_rep']=v('assets'); o['ap']=z('ap')+z('accrued'); o['cl']=z('contract_liab_cur')+z('contract_liab_nc'); o['debt']=z('debt_cur')+z('debt_nc')
                o['ocl']=z('cur_liab')-o['ap']-z('contract_liab_cur')-z('debt_cur'); eq=v('assets')-(v('liabilities') if v('liabilities') is not None else v('assets')-z('equity_total')-z('mezz'))
                o['equity']=eq; o['oncl']=v('assets')-eq-z('cur_liab')-z('debt_nc')-z('contract_liab_nc')
            o.update((seg or {}).get(fr,{}).get(e,{})); o.update((kpis or {}).get(fr,{}).get(e,{}))
            out[fr][e]=o
            for k,x in r.items():
                if x and k in FLOW|STOCK: src.append((k,fr,e,x['val'],x['tag'],x['form'],x['accn'],x['filed']))
    for (fr,e,k),val in (fix or {}).items(): out[fr][e][k]=val
    # any debt tag that the standard lines miss would hide inside 'other liabilities' and still balance: say so loudly
    raw=json.loads((RAW/f'facts_{t}.json').read_text())['facts'].get('us-gaap',{})
    for e in sorted(out['Q'])[-8:]:
        big=max([(r['val']/1e6,tag) for tag in DEBT_TAGS for r in raw.get(tag,{}).get('units',{}).get('USD',[]) if r['end']==e and 'start' not in r] or [(0,'')])
        if big[0]>max(1,1.15*out['Q'][e].get('debt',0)): print(f"WARNING {t} {e}: {big[1]} reports {big[0]:,.1f}m but model debt is {out['Q'][e].get('debt',0):,.1f}m. Check std override/fix.")
    return out,src
