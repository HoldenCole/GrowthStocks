"""Reads data/processed/accounts.csv and segments.csv (yen) and builds six years and seven half years of history in JPY millions.
Second halves are the full year less the first half. Currency gains, write-downs and other items below operating profit sit in "other operating items", so that net profit ties."""
import csv
from pathlib import Path
P = Path(__file__).parent/'data/processed'
YE = {f'FY20{y}': f'20{y}-04-30' for y in range(21, 27)}
HALF = {'FY2024 H1': '2023-10-31', 'FY2025 H1': '2024-10-31', 'FY2026 H1': '2025-10-31', 'FY2027 H1': '2026-10-31'}
END = {'FY2021': 44.416, 'FY2022': 55.131, 'FY2023': 64.385, 'FY2024': 81.641, 'FY2025': 110.293, 'FY2026': 127.972}   # shares at year-end, millions

def load():
    D, S = {}, {}
    for r in csv.DictReader(open(P/'accounts.csv')):
        if r['value_jpy'] in ('', None): continue
        D.setdefault(r['period'], {})[r['line']] = float(r['value_jpy'])/1e6; S[r['period'], r['line']] = (r['source_url'], r['page'], float(r['value_jpy']), r['period_end'])
    G = {}
    for r in csv.DictReader(open(P/'segments.csv')):
        G.setdefault((r['period'], r['basis'][:7]), {}).setdefault(r['segment'], float(r['value_jpy'])/1e6)
    return D, S, G

def seg(G, p, rev):
    g = G.get((p, 'company')) or {}
    if g: us, eu, jp = g.get('United States', 0), g['Europe and Middle East'], g['Japan']
    else: g = G[p, 'billing']; us, eu, jp = g.get('United States', 0), g['Germany']+g['Netherlands'], g['Japan']
    return dict(seg_us=us, seg_eu=eu, seg_jp=jp, seg_ot=rev-us-eu-jp)

def flows(d):
    i = lambda k: d.get('income: '+k, 0) or 0; c = lambda k: d.get('cash: '+k, 0) or 0; rev = i('Net sales'); op = i('Operating profit (loss)')
    pbt = i('Profit (loss) before income taxes'); tax = i('Total income taxes'); ie, ii = i('Interest expense'), i('Interest income'); eb = pbt+ie-ii
    capex = -c('Purchase of property, plant and equipment')-c('Purchase of intangible assets'); iss = c('Proceeds from issuance of shares')+c('Proceeds from issuance of share acquisition rights')
    fin, inv = c('Net cash from financing activities'), c('Net cash from investing activities')
    return dict(rev=rev, cogs=i('Cost of sales'), rnd=i('Research and development expenses'), sga=i('Selling, general and administrative expenses'), other_opex=op-eb, int_exp=ie, int_inc=ii, tax=tax, da=c('Depreciation'), sbc=c('Share-based payment expenses'),
                cfo=c('Net cash from operating activities'), capex=capex, acq=0, cfi_oth=inv+capex, equity_iss=iss, cff_oth=fin-iss, fx=c('Effect of exchange rate change on cash'), ebit_rep=eb, ni_rep=i('Profit (loss)'), dcash_rep=c('Net increase (decrease) in cash and cash equivalents'),
                k_op=op, k_fx=i('Foreign exchange gains')-i('Foreign exchange losses'), k_inv=c('Decrease (increase) in inventories'), k_ar=c('Decrease (increase) in trade receivables'), k_tax=c('Income taxes paid'))

def balance(d):
    b = lambda k: d.get('balance: '+k, 0) or 0; ta, ca, tl = b('Total assets'), b('Total current assets'), b('Total liabilities'); ar = b('Accounts receivable - trade')+b('Allowance for doubtful accounts'); cb = b('Convertible bonds (non-current)'); cb1 = b('Convertible bonds due within one year')
    ppe = b('Total property, plant and equipment') or b('Property, plant and equipment'); it = b('Intangible assets'); cash, inv = b('Cash and deposits'), b('Inventories'); sb = b('Short-term borrowings'); ap, cl = b('Accounts payable - other'), b('Accrued expenses')
    return dict(cash=cash, ar=ar, inv=inv, oca=ca-cash-ar-inv, ppe=ppe, intang=it, goodwill=0, onca=ta-ca-ppe-it, assets_rep=ta, ap=ap, cl=cl, ocl=round(ta-b('Total net assets')-(b('Total non-current liabilities')-cb)-(sb+cb1+cb)-ap-cl, 4), debt=sb+cb1+cb, oncl=b('Total non-current liabilities')-cb, equity=b('Total net assets'))

def history():
    D, S, G = load(); A, Q = {}, {}; F = {p: flows(D[p]) for p in [*YE, *HALF]}; GS = {p: seg(G, p, F[p]['rev']) for p in F}
    for p, e in YE.items(): A[e] = {**F[p], **GS[p], **balance(D[p]), 'shares_wtd': (END[p]+END.get(f'FY{int(p[2:])-1}', END[p]))/2}
    for p, e in HALF.items():
        y = p[:6]; wt = {'FY2026 H1': 114.38, 'FY2027 H1': 127.98}.get(p) or (END[f'FY{int(y[2:])-1}']*.5+(END.get(y) or 0)*.5)
        Q[e] = {**F[p], **GS[p], **balance(D[p]), 'shares_wtd': wt}
        if y in YE: Q[YE[y]] = {**{k: F[y][k]-F[p][k] for k in F[y]}, **{k: GS[y][k]-GS[p][k] for k in GS[y]}, **balance(D[y]), 'shares_wtd': END[y]}
    for h in [*A.values(), *Q.values()]:
        for k, v in h.items(): h[k] = round(v, 4)
    src = [(ln, 'Year' if p in YE else 'Half year', e, v, 'page '+str(pg), 'Results notice or annual report', u, '') for (p, ln), (u, pg, v, e) in S.items() if p in YE or p in HALF]
    return {'A': A, 'Q': dict(sorted(Q.items()))}, src
if __name__ == '__main__':
    H, s = history()
    for f in H:
        for e, h in H[f].items():
            a = h['cash']+h['ar']+h['inv']+h['oca']+h['ppe']+h['intang']+h['onca']-h['ap']-h['cl']-h['ocl']-h['debt']-h['oncl']-h['equity']; n = h['rev']-h['cogs']-h['rnd']-h['sga']-h['other_opex']-h['int_exp']+h['int_inc']-h['tax']-h['ni_rep']; c = h['cfo']-h['capex']+h['cfi_oth']+h['equity_iss']+h['cff_oth']+h['fx']-h['dcash_rep']
            print(f, e, 'rev', h['rev'], 'op', h['k_op'], 'seg', h['seg_us'], h['seg_eu'], h['seg_jp'], h['seg_ot'], 'gaps', round(a, 2), round(n, 2), round(c, 2))
