"""Reads data/processed/accounts.csv, segments.csv and notes_costs.csv and builds five years and nine quarters of history in KRW millions. Fourth quarters are the year less nine months.
Everything below operating profit (interest, currency, bond revaluation) sits in one line, "interest income and other", so that net profit ties to the reports."""
import csv
from pathlib import Path
P = Path(__file__).parent/'data/processed'
END = {2020: 18.609, 2021: 18.812, 2022: 18.812, 2023: 18.812, 2024: 20.152888, 2025: 20.701684}
CUM = lambda y, q: {1: f'Q1 {y}', 2: f'H1 {y}', 3: f'9M {y}', 4: f'FY{y}'}[q]
QS = [(2024, 3), (2024, 4), (2025, 1), (2025, 2), (2025, 3), (2025, 4), (2026, 1), (2026, 2), (2026, 3)]
EOQ = {1: '03-31', 2: '06-30', 3: '09-30', 4: '12-31'}
def load():
    D, S = {}, []
    for r in csv.DictReader(open(P/'accounts.csv')):
        if r['value_krw'] in ('', None): continue
        d = D.setdefault((r['period'], r['statement']), {})
        if r['line'] in d: continue
        d[r['line']] = float(r['value_krw'])/1e6; S.append(r)
    N = {(r['period'], r['item']): float(r['value_krw_bn'])*1000 for r in csv.DictReader(open(P/'notes_costs.csv'))}; G = {}
    for r in csv.DictReader(open(P/'segments.csv')): G.setdefault(r['period'], {}).setdefault(r['segment'].split(' (')[0], float(r['value_krw'])/1e6)
    return D, S, N, G
def g(d, *ks): return sum(d.get(k, 0.) for k in ks)
def bs(d):
    cash = g(d, 'Cash and cash equivalents', 'Financial assets at fair value through profit or loss (current)', 'Short-term financial instruments (deposits)'); ar = g(d, 'Trade receivables', 'Contract assets'); inv = d['Inventories']; ppe = g(d, 'Property, plant and equipment', 'Right-of-use assets'); it = g(d, 'Intangible assets')
    dc = g(d, 'Short-term borrowings', 'Current portion of long-term borrowings', 'Lease liabilities (current)'); dn = g(d, 'Long-term borrowings', 'Convertible bonds (non-current)', 'Long-term borrowings and convertible bonds', 'Lease liabilities (non-current)'); ap, cl = g(d, 'Trade payables'), g(d, 'Other current liabilities')
    return dict(cash=cash, ar=ar, inv=inv, oca=d['Current assets']-cash-ar-inv, ppe=ppe, intang=it, goodwill=0., onca=d['Non-current assets']-ppe-it, assets_rep=d['Total assets'], ap=ap, cl=cl, ocl=d['Current liabilities']-ap-cl-dc, debt=dc+dn, oncl=d['Non-current liabilities']-dn, equity=d['Total equity'], k_net=cash-dc-dn)
def inc(d, N, p):
    f = lambda k: abs(d[k]); op, pbt, ni = d['Operating profit'], d['Profit before tax'], d['Net profit']; rd = N[p, 'research']; rev = d['Revenue']
    return dict(rev=rev, cogs=f('Cost of sales'), rnd=rd, sga=f('Selling and administrative expenses')-rd, other_opex=0., ebit_rep=op, int_exp=0., int_inc=pbt-op, tax=pbt-ni, ni_rep=ni, da=N[p, 'da'], sbc=N[p, 'sbc'], k_gm=1-f('Cost of sales')/rev, k_em=op/rev)
def cf(d):
    cx = g(d, 'Purchase of property, plant and equipment', 'Purchase of intangible assets'); iss = g(d, 'Exercise of share options')
    return dict(cfo=d['Net cash from operating activities'], capex=-cx, acq=0., cfi_oth=d['Net cash from investing activities']-cx, equity_iss=iss, cff_oth=d['Net cash from financing activities']-iss, fx=d.get('Exchange effect on cash', 0.), k_div=-g(d, 'Dividends paid'))
def close(o, dc): o['dcash_rep'] = dc; o['fx'] = dc-o['cfo']+o['capex']-o['cfi_oth']-o['equity_iss']-o['cff_oth']; o['k_fcf'] = o['cfo']-o['capex']
def segs(G, p, rev):
    d = G.get(p) or {}
    if 'of which drugs on sale' not in d: return {}
    # Q4 2024 uses the restated split of the later deck: 65.2 on sale and 17.1 in trials
    on, tr = (65200., 17000.) if p == 'Q4 2024' else (d['of which drugs on sale'], d['Oligonucleotide contract making']-d['of which drugs on sale']); sm, lab = d['Small-molecule new-drug ingredients'], d['Contract lab work']
    return dict(seg_on=on, seg_tr=tr, seg_sm=sm, seg_la=lab, seg_ge=rev-on-tr-sm-lab)
def history():
    D, S, N, G = load(); H = {'A': {}, 'Q': {}}; C = 'Cash and cash equivalents'
    for y in range(2021, 2026):
        p = f'FY{y}'; b = D[p, 'BS']; o = inc(D[p, 'IS'], N, p); o.update(cf(D[p, 'CF'])); close(o, b[C]-D[p, 'CF']['Opening cash and cash equivalents']); o.update(bs(b)); o.update(segs(G, p, o['rev'])); o['shares_wtd'] = (END[y]+END[y-1])/2; H['A'][f'{y}-12-31'] = o
    for y, q in QS:
        p = f'Q{q} {y}'; b = D[CUM(y, q), 'BS']; pb = D[CUM(y, q-1) if q > 1 else f'FY{y-1}', 'BS']; o = inc(D[p, 'IS'], N, p); c = cf(D[CUM(y, q), 'CF'])
        if q > 1: a = cf(D[CUM(y, q-1), 'CF']); c = {k: c[k]-a[k] for k in c}
        o.update(c); close(o, b[C]-pb[C]); o.update(bs(b)); o.update(segs(G, p, o['rev'])); o['shares_wtd'] = None; H['Q'][f'{y}-{EOQ[q]}'] = o
    for f in H.values():
        for h in f.values():
            for k, v in h.items():
                if v is not None: h[k] = round(v, 6)
    src = [(r['line'], 'A' if r['period'].startswith('FY') else 'Q or cumulative', r['period_end'], float(r['value_krw']), 'page '+r['page'], r['period'], r['source_url'], '2026-12-26') for r in S if r['period_end'][:4] >= '2024']
    src += [(r['item'], '', r['period'], float(r['value_krw_bn'])*1e9, 'notes to the accounts', r['note'], r['source_url'], '2026-12-26') for r in csv.DictReader(open(P/'notes_costs.csv'))]
    src += [(r['description'], '', r['period_or_asof'], f"{r['value']} {r['unit']}", r['id'], r['type'], r['source_url'], '2026-12-26') for r in csv.DictReader(open(P/'facts.csv'))]
    return H, src
if __name__ == '__main__':
    H, _ = history()
    for f in H:
        for e, h in H[f].items():
            a = h['cash']+h['ar']+h['inv']+h['oca']+h['ppe']+h['intang']+h['onca']-h['ap']-h['cl']-h['ocl']-h['debt']-h['oncl']-h['equity']; n = h['rev']-h['cogs']-h['rnd']-h['sga']-h['ebit_rep']; print(f, e, 'rev', round(h['rev']), 'op', round(h['ebit_rep']), 'debt', round(h['debt']), 'ocl', round(h['ocl']), 'fx', round(h['fx']), 'ge', h.get('seg_ge'), 'fcf', round(h['k_fcf']), 'gaps', round(a, 2), round(n, 2))
