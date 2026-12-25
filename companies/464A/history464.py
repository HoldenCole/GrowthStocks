"""Reads data/processed/accounts.csv (yen) and builds yearly and quarterly history in JPY millions.
Quarters 2 to 4 are differences of the published running totals. Deposits count as cash."""
import csv
from pathlib import Path
P = Path(__file__).parent/'data/processed'
YE = {'FY2023': '2023-05-31', 'FY2024': '2024-05-31', 'FY2025': '2025-05-31', 'FY2026': '2026-05-31'}
CUM = {'FY2025': ('2024-08-31', '2024-11-30', '2025-02-28', '2025-05-31'), 'FY2026': ('2025-08-31', '2025-11-30', '2026-02-28', '2026-05-31')}
IMG = {'FY2025': 1232, 'FY2026': 2221}; TRI = 1166; DEF_Q1 = 583*3
# image sales by quarter: Q1 FY2027 (1,764) and the first half of FY2026 (312) are published, the rest is my split. Q1 FY2026 was first published as 325, more than the half year, so it was restated
IMGQ = {'2024-08-31': 210, '2024-11-30': 400, '2025-02-28': 270, '2025-05-31': 352, '2025-08-31': 156, '2025-11-30': 156, '2026-02-28': 370, '2026-05-31': 1539, '2026-08-31': 1764}
DAQ = {'2024-11-30': None, '2025-02-28': 105, '2025-05-31': 129, '2026-02-28': 480, '2026-05-31': 575}   # third and fourth quarters are my split of the second half

def load():
    D = {}; S = {}
    for r in csv.DictReader(open(P/'accounts.csv')):
        if r['value_jpy'] in ('', None): continue
        D.setdefault(r['period'], {})[r['line']] = float(r['value_jpy'])/1e6; S[r['period'], r['line']] = (r['source_url'], r['page'], r['value_jpy'])
    return D, S

def g(d, key, *no):
    v = [x for k, x in d.items() if k.startswith(key) and not any(n in k for n in no)]
    return v[0] if v else 0

def income(d):
    i = 'income: '; rev = g(d, i+'Net sales'); ni_inc = g(d, i+'Total non-operating income'); ni_exp = g(d, i+'Total non-operating expenses')
    ii, ie = g(d, i+'Interest income'), g(d, i+'Interest expense'); xl, xg = g(d, i+'Total extraordinary losses'), g(d, i+'Total extraordinary income')
    return dict(rev=rev, cogs=g(d, i+'Cost of sales'), rnd=0, sga=g(d, i+'Selling, general and administrative'), other_opex=-(ni_inc-ii)+(ni_exp-ie)+xl-xg, op_rep=g(d, i+'Operating profit'), int_exp=ie, int_inc=ii,
                tax=g(d, i+'Total income taxes'), ni_rep=g(d, i+'Net profit'), k_grant=g(d, i+'Subsidy income')+g(d, i+'Joint research income'), k_ord=g(d, i+'Ordinary profit'), k_op=g(d, i+'Operating profit'))

def balance(d):
    b = 'balance: '; ca, cash = g(d, b+'Total current assets'), g(d, b+'Cash and deposits')
    ar = sum(x for k, x in d.items() if k.startswith((b+'Trade receivables', b+'Contract assets'))); cur, lt = g(d, b+'Current portion of long-term'), g(d, b+'Long-term loans')
    ap, cl, tcl, tnl = g(d, b+'Trade payables'), g(d, b+'Contract liabilities'), g(d, b+'Total current liabilities'), g(d, b+'Total non-current liabilities')
    ta = g(d, b+'Total assets'); ppe = g(d, b+'Total property, plant'); it = g(d, b+'Total intangible assets') or g(d, b+'Intangible assets')
    return dict(cash=cash, ar=ar, inv=0, oca=ca-cash-ar, ppe=ppe, intang=it, goodwill=0, onca=ta-ca-ppe-it, assets_rep=ta, ap=ap, cl=cl, ocl=tcl-cur-ap-cl, debt=cur+lt, oncl=tnl-lt, equity=ta-tcl-tnl, eq_rep=g(d, b+'Total net assets'))

def history():
    D, S = load(); A, Q = {}, {}; prev = g(D['FY2022'], 'balance: Cash and deposits')
    for y, e in YE.items():
        d = D[y]; h = {**income(d), **balance(d)}; c = 'cashflow: '
        h['da'] = g(d, c+'Depreciation'); h['cfo'] = g(d, c+'Net cash from operating'); h['capex'] = -g(d, c+'Purchase of property')-g(d, c+'Purchase of intangible'); h['acq'] = 0; dep = -g(d, c+'Placement of time deposits')+0
        inv = g(d, c+'Net cash from investing'); fin = g(d, c+'Net cash from financing'); iss = g(d, c+'Proceeds from issue of shares')+g(d, c+'Proceeds from exercise')
        h['cfi_oth'] = inv+h['capex']+dep; h['equity_iss'] = iss; h['cff_oth'] = fin-iss; h['fx'] = g(d, c+'FX effect'); h['dcash_rep'] = h['cash']-prev; h['cff_oth'] += h['dcash_rep']-(h['cfo']-h['capex']+h['cfi_oth']+h['equity_iss']+h['cff_oth']+h['fx']); prev = h['cash']; h['sbc'] = 0   # rounding of up to 2
        h['shares_wtd'] = {'FY2023': None, 'FY2024': None, 'FY2025': None, 'FY2026': None}[y]
        img = IMG.get(y); h['seg_def'] = TRI if y == 'FY2026' else 0; h['seg_oth'] = (img-h['seg_def']) if img else h['rev']; h['seg_dev'] = h['rev']-h['seg_def']-h['seg_oth']; A[e] = h
    flow = ('rev', 'cogs', 'rnd', 'sga', 'other_opex', 'op_rep', 'int_exp', 'int_inc', 'tax', 'ni_rep', 'k_grant', 'k_ord', 'k_op')
    for y, ends in CUM.items():
        p = {k: 0 for k in flow}; da1 = None
        for n, (tag, e) in enumerate(zip(('Q1 ', 'H1 ', '9M ', ''), ends)):
            d = D[tag+y]; cum = income(d); h = {k: cum[k]-p[k] for k in flow}; h.update(balance(d)); p = cum
            if n == 0: da1 = h['da'] = -212-h['k_ord']-(h['int_exp']-h['int_inc']) if y == 'FY2026' else 160.0
            elif n == 1: h['da'] = g(d, 'cashflow: Depreciation')-da1
            else: h['da'] = (A[YE[y]]['da']-g(D['H1 '+y], 'cashflow: Depreciation'))*(DAQ[e]/(DAQ[ends[2]]+DAQ[ends[3]]))
            Q[e] = h
    d = D['Q1 FY2027']; d['balance: Current portion of long-term loans (added by hand)'] = 1875.0   # missing in accounts.csv; Q1 results page 4 shows 1,875
    h = {**income(d), **balance(d)}; h['da'] = 633.0; Q['2026-08-31'] = h
    # No quarterly cash flow is published. Spending = rise in fixed assets + wear + write-offs; new shares = rise in paid-in capital; operating cash = what is left, so it includes grants
    fa = lambda h: h['ppe']+h['intang']; es = sorted(Q); first = {**balance(D['FY2024'])}; cap = lambda per: g(D[per], 'balance: Share capital')+g(D[per], 'balance: Share subscription')+(g(D[per], 'balance: Capital surplus') or g(D[per], 'balance: Total capital surplus'))
    names = dict(zip(es, ['Q1 FY2025', 'H1 FY2025', '9M FY2025', 'FY2025', 'Q1 FY2026', 'H1 FY2026', '9M FY2026', 'FY2026', 'Q1 FY2027'])); pc, pn = first, 'FY2024'
    for e in es:
        h = Q[e]; imp = 1636.718 if e == '2024-08-31' else 0; h['capex'] = fa(h)-fa(pc)+h['da']+imp; h['acq'] = h['cfi_oth'] = h['fx'] = 0; h['equity_iss'] = cap(names[e])-cap(pn); h['cff_oth'] = h['debt']-pc['debt']; h['dcash_rep'] = h['cash']-pc['cash']
        h['cfo'] = h['dcash_rep']+h['capex']-h['equity_iss']-h['cff_oth']; pc, pn = h, names[e]
    for e, h in Q.items():
        h['seg_def'] = TRI if e == '2026-05-31' else DEF_Q1 if e == '2026-08-31' else 0; h['seg_oth'] = IMGQ[e]-h['seg_def']; h['seg_dev'] = h['rev']-IMGQ[e]; h['sbc'] = 0
    for h in list(A.values())+list(Q.values()):
        h['ebit_rep'] = h['ni_rep']+h['tax']+h['int_exp']-h['int_inc']; h['other_opex'] = h['rev']-h['cogs']-h['sga']-h['ebit_rep']; h['k_eb'] = h['op_rep']+h['da']; h.pop('op_rep'); [h.update({k: round(v, 3)}) for k, v in h.items() if isinstance(v, float)]
    src = []; seen = set()
    for (per, line), (u, pg, v) in S.items():
        if per in ('FY2022',) or line.startswith('cashflow') and per not in YE: continue
        k = (per, line)
        if k not in seen: seen.add(k); src.append((line, 'Year' if per in YE else 'Running total' if per[0] in 'QH9' else 'Quarter', per, v, 'page '+str(pg), 'Results or annual report', u, ''))
    return {'A': A, 'Q': Q}, src
if __name__ == '__main__':
    H, s = history()
    for fr in H:
        for e, h in H[fr].items():
            chk = h['cash']+h['ar']+h['inv']+h['oca']+h['ppe']+h['intang']+h['onca']-h['ap']-h['cl']-h['ocl']-h['debt']-h['oncl']-h['equity']; pbt = h['ebit_rep']-h['int_exp']+h['int_inc']
            print(fr, e, 'bs', round(chk, 2), 'ni', round(pbt-h['tax']-h['ni_rep'], 2), 'op', round(h['rev']-h['cogs']-h['sga']-h['k_op'], 2), 'cash', round(h.get('cfo', 0)-h.get('capex', 0)+h.get('cfi_oth', 0)+h.get('equity_iss', 0)+h.get('cff_oth', 0)+h.get('fx', 0)-h.get('dcash_rep', 0), 2), {k: h[k] for k in ('rev', 'k_op', 'da', 'ar', 'oca', 'ap', 'cl', 'ocl', 'debt', 'onca', 'k_grant')})
