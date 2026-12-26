"""Second calculation of DUG in plain Python. It reads only the input cells of model.xlsx, never a formula result, and works everything out again. Then it compares with results.json.
Run: python3 companies/DUG/independent_check.py"""
import json, math, datetime as dt, openpyxl
from pathlib import Path
H = Path(__file__).parent; wb = openpyxl.load_workbook(H/'model.xlsx', data_only=True); I = wb['Inputs']; pub = json.loads((H/'data/processed/results.json').read_text()); FX = I['E15'].value
S, Y, Q = {}, {}, {}
for r in I.iter_rows(min_row=5, values_only=True):
    k = r[1]
    if not isinstance(k, str): continue
    if '|' in k: Y.setdefault(k.split('|')[1], {})[k.split('|')[0]] = [r[3]]+list(r[5:15])     # index 0 = seed, 1 = FY27 ... 10 = FY36
    elif k.startswith('ph_'): Q[k[3:]] = r[4:8]
    elif all(isinstance(x, (int, float)) for x in r[4:7]): S[k] = r[4:7]
D0 = dt.date(2026, 12, 24); PRICE = 1.70; FD = 135.706722+3.748895+.288575; BASIC = 135.706722

def case(c, n):
    s = {k: v[c] for k, v in S.items()}; y = Y[n]; e = lambda k, t: y[k][t] or 0
    # --- drivers, US$M
    mk, bk, lib, soft, stock = s['mk0'], s['bk0'], s['mc0'], s['sw0'], 0.; buys = [6, 1.5, 3.1, 31.3, 8.4, 32]; run0 = od0 = sv0 = None; A = []
    for t in range(1, 11):
        mk *= (1+e('mk_g', t))*(1+e('mk_p', t)); o = mk*e('mk_s', t); sv = (bk+o)*e('mk_c', t); bk += o-sv
        mc = e('mc_n', t)*e('mc_e', t)+lib*e('mc_l', t); lib += e('mc_n', t)
        kept = stock*(1-e('nw_x', t)); nw = (kept+kept+e('nw', t))/2; stock = kept+e('nw', t)
        first = e('ct_pet', t)+e('ct_n2', t)+e('ct_n3', t); after = 0 if t == 1 else s['rn_o']*(max(0, 4.65-e('ct_n2', t))+max(0, 8.43-e('ct_n3', t))); pet = e('ct_pet', t)+s['rn_p']*max(0, 14.2-e('ct_pet', t))
        if t == 1: nw = stock/2
        ct = first-e('ct_pet', t)+pet+after+nw; soft *= 1+e('sw_g', t); sw = soft+s['sw_sh']*ct; hp = (1-s['sw_sh'])*ct+e('od', t); rev = sv+mc+sw+hp
        run = 27.28+stock if t == 1 else first-e('ct_pet', t)+pet+after+stock
        buy = s['cap27'] if t == 1 else e('m_new', t)*max(0, run+e('od', t)-run0-od0)+e('m_img', t)*max(0, sv-sv0)+e('m_rep', t)*sum(buys[-5:])/5
        wear = (buy/2+sum(buys[-4:])+buys[-5]/2)/5; buys.append(buy); run0, od0, sv0 = run, e('od', t), sv
        A.append(dict(sv=sv, mc=mc, sw=sw, hp=hp, rev=rev, pet=pet, buy=buy, wear=wear))
    # --- statements, A$M: four half years, then years
    ppe = dict(hpc=50.7/FX, hall=16.053/FX, prop=17.584/FX, lib=0.); intang = .7/FX; dh, dp = 36.365/FX, 19.212/FX; cash = 10.501/FX; nol = nolu = s['nol0']; sh = FD
    hist = [40.363/FX, (86.387-40.363)/FX]; wc0 = dict(ar=21.719/FX, oca=(1.386+.962)/FX, ap=5.824/FX, cl=7.971/FX, ocl=3.586/FX); ttm = 86.387/FX; pc = {k: v/ttm for k, v in wc0.items()}; bal = dict(wc0); pv = 0; out = {}; val0 = D0.toordinal()
    for t in range(1, 11):
        a = A[t-1]; n_ = 2 if t <= 2 else 1; dh_open, dp_open = dh, dp
        for h in range(n_):
            w = {k: (Q[q][2*(t-1)+h] if n_ == 2 else 1)*a[d]/FX for k, q, d in (('sv', 'svc', 'sv'), ('mc', 'mc', 'mc'), ('sw', 'sw', 'sw'), ('hp', 'hpc', 'hp'))}; R = sum(w.values()); fr = 1/n_
            cost = e('dl_v', t)*w['sv']+e('it_v', t)*w['hp']+fr*(e('dl_f', t)+e('it_f', t)+e('cloud', t)+e('rd', t)+e('sga_f', t)+s['ceg']*a['pet']+s['own']*a['mc'])/FX
            sbc = e('sbc_pct', t)*R; cap = dict(hpc=a['buy']/FX, hall=e('hall', t)/FX, prop=e('prop', t)/FX, lib=e('mc_up', t)*a['mc']/FX); lim = dict(hpc=a['wear']/FX, hall=e('dep_hall_r', t), prop=e('dep_prop_r', t)); dep = 0; spend = 0
            for k in ppe:
                x = cap[k]*fr; d = (ppe[k]+x/2)*e('dep_lib_r', t)*fr if k == 'lib' else min(ppe[k]+x, lim[k]*fr); ppe[k] += x-d; dep += d; spend += x
            am = min(intang, e('amort_d', t)*fr); intang -= am; ebit = R-cost-sbc-dep-am; intr = (dh*e('rate_hpc', t)+dp*e('rate_prop', t))*fr; pbt = ebit-intr+cash*e('cash_yield', t)*fr
            use = min(nol, s['nol_lim']*max(0, pbt)); nol += max(0, -pbt)-use; tax = s['tax_rate']*(max(0, pbt)-use)+s['min_tax']*fr; useu = min(nolu, s['nol_lim']*max(0, ebit)); nolu += max(0, -ebit)-useu; taxu = s['tax_rate']*(max(0, ebit)-useu)+s['min_tax']*fr
            hist.append(R); ttm = sum(hist[-2:]) if n_ == 2 else R; left = n_-h; dw = 0
            for k in pc:
                pc[k] += (e(k+'_pct', t)-pc[k])/left; b = pc[k]*ttm; dw += (b-bal[k])*(1 if k in ('ar', 'oca') else -1); bal[k] = b
            draw = e('fin', t)*cap['hpc']; rep = e('rep_o', t)*dh_open+e('rep_n', t)*draw; dr2, rp2 = .9*cap['prop'], .11*dp_open; dh += (draw-rep)*fr; dp += (dr2-rp2)*fr
            cfo = pbt-tax+dep+am+sbc-dw; sold = e('eq_raise', t)*fr; c1 = cash+cfo-spend+(draw-rep+dr2-rp2)*fr+sold; more = max(0, s['min_cash']-c1); cash = c1+more; sh += (sbc+sold+more)/(PRICE*e('px_index', t))
            u = ebit-taxu+dep+am-spend-dw; end = dt.date(2026, 12, 31) if (t, h) == (1, 0) else dt.date(2026+t, 6, 30) if h == n_-1 else dt.date(2025+t, 12, 31); T = max(0, (end.toordinal()-365/n_/2-val0)/365); pv += u/(1+s['wacc'])**T
        out[t] = dict(R=R if n_ == 1 else sum(hist[-2:]), cash=cash, debt=dh+dp, sh=sh)
    # --- after FY36: growth fades over ten years, then a steady state
    g0 = out[10]['R']/out[9]['R']-1; tg, k, ro = s['tg'], s['wacc'], s['ronic']; np_ = out[10]['R']*s['tm']*(1-s['tax_rate']); d = math.log(1+min(.2, max(tg, g0)))-math.log(1+tg); f, lev = 0., np_
    for j in range(1, 11): g = math.exp(math.log(1+tg)+d*(1-j/11))-1; lev *= 1+g; f += lev*(1-g/ro)/(1+k)**(j-.5)
    f += lev*(1+tg)*(1-tg/ro)/(k-tg)/(1+k)**9.5; ev = pv+f/(1+k)**((dt.date(2036, 6, 30).toordinal()-val0)/365); eq = ev+10.501/FX-55.577/FX+s['other_claims']; p = PRICE; prev = None
    for z in range(8): q = max(.01, eq/(FD+(.328121*(1-4/p) if p > 4 else 0))); prev = q if prev is None else (q+prev)/2; p = prev
    dcf = q; o = out[5]; p5 = max(.01, (s['exit_s5']*o['R']+o['cash']-o['debt']+s['other_claims'])/o['sh']); yr = (dt.date(2031, 6, 30).toordinal()-val0)/365.25; o = out[3]
    sale = max(.01, (s['sale_x']*o['R']+o['cash']-o['debt']+s['other_claims'])/o['sh'])/(1+k)**((dt.date(2029, 6, 30).toordinal()-val0)/365)
    return s['w_dcf']*dcf+s['w_exit']*p5/(1+k)**yr+s['w_cust']*sale, p5, dcf
bad = 0
for c, n in enumerate(('Bear', 'Base', 'Bull')):
    v, p5, dcf = case(c, n); w = pub['V']; print(f"{n}: value {v:.4f} against {w['val'][n]:.4f} | year-five price {p5:.4f} against {w['p5'][n]:.4f} | cash flow value {dcf:.4f} against {w['dcf'][n]:.4f}"); bad = max(bad, abs(v-w['val'][n]), abs(p5-w['p5'][n]))
print('largest gap', round(bad, 4)); raise SystemExit(0 if bad < .01 else 'the two calculations do not agree')
