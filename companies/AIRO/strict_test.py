"""Stricter test for AIRO: Europe and Ukraine on one side, the United States and the new RQ-70 on the other, are drawn apart. Uses shared/strict/strict.py without changing it. Writes strict.json. Run after a rebuild."""
import sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict')]
import strict as S; from evaluator import *
S.COMPANIES['AIRO'] = dict(main='europe', why='European and Ukrainian orders, and American orders with the new RQ-70, are drawn apart, not both from the same case.', groups=dict(
    europe='cv_int t_int ua_war pc ua_keep eu_u rq_p rq_c sv',      # one product, one price list, the same donors and ministries, one war
    america='cv_us t_us us_u r7_u r7_p r7_c'),                       # other buyers, another factory, and a new aircraft that starts there
    overhead='op_dr corp fx_c el_c in_av av_r in_tr tr_r oneoff leak', size='capex_core_d ar_pct inv_pct sbc_pct', weights=True, funding=True)
def main():
    with np.errstate(**QUIET): S.one('AIRO', '--tests' in sys.argv)
big_stack(main)
