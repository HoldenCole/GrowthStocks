"""Second calculation for Fiberpro, built apart from the workbook.
It takes the typed drivers (units, prices, orders, cost rates) and does the rest in its own yearly steps: no workbook formula, no shared engine.
Differences on purpose: whole years, cash at mid-year, plant written off at one rate on the average of the year, loans repaid at once out of cash.
Run: python3 companies/368770/second_calc.py"""
import sys; from math import exp, log; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/scripts'), str(R/'companies/368770')]
from model import inputs, CASES
ser, scal, _ = inputs(); D = {k: v for k, _, _, _, v, _, _ in ser}; S = {k: v for k, _, _, _, v, _, _ in scal}
def d(k, n, y): v = D[k]; v = v[n] if isinstance(v, dict) else v; return v[min(y, len(v)-1)]
def c(k, i): v = S[k]; return v[i] if isinstance(v, (list, tuple)) else v
# balance sheet of 30 September 2026, KRW m (Q3 report)
CASH, LOANS, PLANT, DEV, SH, PRICE = 14834, 13760, 18438, 2286, 32.853, 12240      # plant without land; shares in millions, less treasury, with the old options; price of 24 December 2026
WC0 = 11703+23908+1472-1052-8346                             # customer bills, stock, other, less payables and other current liabilities
GAP = 7/365                                                  # value on 24 December 2026, the date of the price. Year ends are 31 December
def nwc(n, y, rev): return rev*(d('ar_pct', n, y)+d('inv_pct', n, y)+d('oca_pct', n, y)-d('ap_pct', n, y)-d('ocl_pct', n, y))
def case(i, n):
    w, tax, tm, g, ro = c('wacc', i), c('tax_rate', i), c('tm', i), c('tg', i), c('ronic', i); pp, dv, wc = PLANT, DEV, WC0; pv = 0.; cash = CASH-LOANS; rv = []; sh = SH
    for y in range(11):                                  # y = 0 is the last quarter of 2026
        fx = d('fxr', n, y); part = .25 if y == 0 else 1.
        home = d('bk_h', n, y)+d('nw_h', n, y); exp_ = (d('u_gu', n, y)+d('u_us', n, y)+d('u_nw', n, y))*d('p_x', n, y)*fx/1000; test = (d('t_c', n, y)+d('t_o', n, y))*fx
        chip = d('ch_k', n, y)*(1+d('ch_x', n, y)*(fx/d('fxr', n, 0)-1)); oth = d('ot_k', n, y); rev = home+exp_+test+chip+oth
        cost = home*d('v_nh', n, y)+exp_*d('v_nx', n, y)+test*d('v_tg', n, y)+chip*d('v_ph', n, y)+oth*d('v_ot', n, y)+d('f_cs', n, y)+d('sg', n, y)+d('rd', n, y)+rev*d('sbc_pct', n, y)
        a, b = d('capex_pp_d', n, y), d('capex_dv_d', n, y); ra, rb = .10*part, max(d('dep_dv_r', n, y), .12*part if y == 0 else 0); da = (pp+a/2)*ra+(dv+b/2)*(rb if y else .03); pp += a-(pp+a/2)*ra; dv += b-(dv+b/2)*(rb if y else .03)
        op = rev-cost-da; new = nwc(n, y, rev if y else rev+47314.2); fc = op-max(0, op)*tax+da-a-b-(new-wc); wc = new; t = 0 if y == 0 else y-.5+GAP
        pv += fc/(1+w)**t; cash += fc+d('eq_raise', n, y); sh += d('eq_raise', n, y)/(PRICE*d('px_index', n, y)); rv.append(rev)      # planned share sales of FY28 to FY30
        if y == 2: sale = (c('bu_x', i)*rev+cash)/sh/(1+w)**(2+GAP)
        if y == 5: ex = (c('exit_s5', i)*rev+cash)/sh/(1+w)**(5+GAP); m5 = op/rev
    # after 2036: growth falls in ten even steps to the long-run rate, new growth is paid for at the return on new capital
    prof = rev*tm*(1-tax); g0 = min(.2, max(g, rv[10]/rv[9]-1)); tail = 0.
    for k in range(1, 11): gk = exp(log(1+g)+(log(1+g0)-log(1+g))*(1-k/10))-1; prof *= 1+gk; tail += prof*(1-gk/ro)/(1+w)**(k-.5)
    tail += prof*(1+g)*(1-g/ro)/(w-g)/(1+w)**10; dcf = (pv+tail/(1+w)**(10+GAP)+CASH-LOANS)/SH
    return .45*dcf+.45*ex+.10*sale, dcf, ex, sale, rv[5], m5
out = [case(i, n) for i, n in enumerate(CASES)]; P = c('prob', 0), c('prob', 1), c('prob', 2)
for n, o in zip(CASES, out): print(f'{n:5s} value {o[0]:7.0f} | cash flow {o[1]:7.0f} exit {o[2]:7.0f} sale {o[3]:7.0f} | sales 2031 {o[4]:8.0f} margin {o[5]:.1%}')
print('weighted', round(sum(p*o[0] for p, o in zip(P, out))))
