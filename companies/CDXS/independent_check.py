"""Second calculation for CDXS in plain Python: yearly steps, no workbook engine. Same inputs, so it tests the sums and not the judgment. Run after a build."""
import sys, json; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); from model import config
c = config(); R = json.loads((Path(__file__).parent/'data/processed/results.json').read_text()); S = {x[0]: x[4] for x in c['series']}; K = {x[0]: x[4] for x in c['scalars']}; out = {}
for i, n in enumerate(('Bear', 'Base', 'Bull')):
    f = lambda k, y: S[k][n][y] if isinstance(S[k], dict) else S[k][y]; g = lambda k: K[k][i] if isinstance(K[k], (list, tuple)) else K[k]
    cash, debt, sh, wc, lic, W, dcf, nol = 74.271, 41.278, 109.597529+.05, 15.650+2.096+5.360-9.865-.735-11.697, 0, g('wacc'), 0, g('nol0'); ppe = 13.329; prev = None
    for y in range(11):
        sup = f('n', y)*f('g_c', y)*f('p_g', y)/1e6; srv = f('n', y)*f('sv_c', y); old = lic*g('l_kp'); lic = old+f('lic_n', y) if y else f('lic_n', 0); roy = (f('lic_n', y)*g('l_up')+old*g('l_ms')+f('kg_l', y)*f('roy', y)/1000) if y else 0
        enz = f('enz_a', y)+f('enz_o', y); rev = enz+f('oth', y)+sup+srv+roy; cost = enz*f('enz_c', y)+f('oth', y)*f('oth_c', y)+sup*f('sup_c', y)+srv*.6; e = rev-cost-f('rd_e', y)-f('rd_c', y)-f('sg', y)-f('oneoff', y); capex = f('maint', y)+f('plant', y); fr = .25 if y == 0 else 1
        dep = (ppe+capex/2)*f('dep_core_r', y)*fr; ppe += capex-dep; ebit = e-dep-f('sbc_d', y); base = rev if y else 49.426+rev; new = base*(f('ar_pct', y)+f('inv_pct', y)+f('oca_pct', y)-f('ap_pct', y)-f('cl_pct', y)-f('ocl_pct', y)); dw = new-wc; wc = new
        net = cash*f('cash_yield', y)*fr-debt*f('rate_loan', y)*fr; use = min(nol, .8*max(0, ebit)); tax = .24*(max(0, ebit)-use); nol += max(0, -ebit)-use; u = ebit-tax+dep-capex-dw; t = .25/2 if y == 0 else y-.5+.02
        px = 1.12*f('px_index', y); raise_ = f('eq_raise', y); cash += e+net-tax-dw-capex+raise_+f('draw_loan', y)-f('repay_loan', y); debt += f('draw_loan', y)-f('repay_loan', y); sh += (raise_+f('sbc_d', y))/px; dcf += u/(1+W)**(max(t, 0)+(.25 if y else 0)-(.25 if y else 0))
        if y == 2: sale = max(.01, (.95*g('sx')*(enz+f('oth', y))+cash-debt)/sh)/(1+W)**2.02
        if y == 5: p5 = (g('exit_s5')*rev+cash-debt)/sh; ex = p5/(1+W)**5.02
        growth = rev/last-1 if y else 0; last = rev
    # ten fade years after 2036: growth slides in even steps from the last year's (20% at most) to the long-run rate, then a steady state
    x = rev; tv = 0; lo = g('tg'); hi = min(.2, max(lo, growth))
    for k in range(1, 11):
        x *= 1+hi-(hi-lo)*k/11; nxt = lo if k == 10 else hi-(hi-lo)*(k+1)/11; tv += x*g('tm')*(1-.24)*(1-nxt/g('ronic'))/(1+W)**(k-.5)
    tv += x*(1+lo)*g('tm')*(1-.24)*(1-lo/g('ronic'))/(W-lo)/(1+W)**9.5; eq = dcf+tv/(1+W)**10.02+74.271-41.278; d = max(.01, eq/(109.597529+.05)); v = g('w_dcf')*d+g('w_exit')*ex+g('w_cust')*sale
    out[n] = dict(cash36=round(cash, 1), sh31=None, dcf=round(d, 2), exit=round(ex, 2), sale=round(sale, 2), p5=round(p5, 2), value=round(v, 2)); print(n, out[n], '| model', {k: round(R['V'][k][n], 2) for k in ('dcf', 'pvexit', 'cust', 'p5', 'val')})
w = sum(out[n]['value']*p for n, p in zip(out, K['prob'])); print('weighted', round(w, 2), '| model', round(R['V']['val']['W'], 2))
