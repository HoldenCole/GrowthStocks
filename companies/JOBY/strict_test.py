"""Stricter test for JOBY: the aircraft (certificate, output, cost, buyers), what passengers pay and how often they fly, and the Blade and defense businesses are drawn apart. Uses shared/strict/strict.py without changing it.
Writes strict.json, and adds the stricter range after a certificate, in the money of 31 December 2028, to data/processed/strict_event.json. Run after a rebuild."""
import sys, json, datetime as dt; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict')]
import strict as S; from evaluator import *
S.COMPANIES['JOBY'] = dict(main='aircraft', why='The aircraft program (certificate, output, cost and buyers), what air taxi passengers pay and how often they fly, and the Blade and defense businesses are drawn apart, not all from the same case.', groups=dict(
    aircraft='c_in own_e own_p sold_p ac_p ac_c svc toy',          # one certificate, one plant, one partner
    flying='fl_d pax fare cf_v cf_f',                              # riders, landing sites and pilots decide these, not the FAA
    today='bl_n bl_p bl_cg rs_r jb_r df_cg'),                      # helicopters and radar work, sold to others
    overhead='rd sg fac sbc_d', size='capex_core_d inv_pct ocl_pct', weights=True, funding=True)
def after_win(s, share=(0., .85, 1.), day=2):
    """Same mixes, but only worlds where the certificate comes; cash, debt and shares of each mix on the day"""
    ix, q = s.grid(); V, p5 = s.value_mixes(ix); q = q*np.array(share)[ix['aircraft']]; q = q/q.sum(); w = s.scalars['wacc'][1]; n = len(q)
    G = {k: s.m.wb['Inputs'][s.meta['G'][k].split('!')[1].replace('$', '')].value for k in ('zl', 'zh', 'zr', 'mos')}; t = (dt.date(2026+day, 12, 31)-dt.date.fromisoformat(s.pub['date'])).days/365; g = (1+w)**t; y = float(s.value('y5')[0]); yl = y-t; val = s.value('val'); ex = s.value('pvexit'); cu = s.value('cust'); dc = s.value('dcf')
    ev = (sum(s.row('pv', k) for k in range(day+1, s.ny))+s.value('pvtv'))*g; other = s.scalars['other_claims'][1]; dcf = np.maximum(.01, (ev+s.row('cash', day)-s.row('debt', day)+other)/s.row('sh', day)); A = np.c_[dc, ex, cu]
    qx = np.interp(s.place(p5, s.p53), [0, 1, 2], [0, 1, 2]); wd, wx, wc = (s.between(s.scalars[k], qx) for k in ('w_dcf', 'w_exit', 'w_cust')); assert np.abs(wd*dc+wx*ex+wc*cu-val).max() < .05, 'weights of the mixes not reproduced'
    VT = [wd*dcf+(V[i]-V[1]+wx*ex+wc*cu)*g for i in range(3)]; fr = s.pub['frontier']; out = {}
    for name, me in (('with', fr['me']), ('without the big idea', 0.)):
        pv = fr['px']/(1+w)**(fr['yr']-t); fair = [me*pv+(1-me)*float(v@q) for v in VT]; top = min(fair[2], (me*pv*(1+w)**yl+(1-me)*float(p5@q))/(1+G['zr'])**yl); out[name] = [round(float(min(fair[0], top*(1-G['mos']))), 2), round(float(top), 2)]
    print('   stricter range after a certificate, 31 December', 2026+day, out); return out
def main():
    with np.errstate(**QUIET):
        S.one('JOBY', '--tests' in sys.argv)
        if '--tests' not in sys.argv: (R/'companies/JOBY/data/processed/strict_event.json').write_text(json.dumps(after_win(S.Mixer('JOBY')), indent=1))
big_stack(main)
