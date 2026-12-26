"""Stricter test for PARRO: drone orders outside the US, US orders with the duty and the ban, and Pix4D are drawn apart. Uses shared/strict/strict.py without changing it. Writes strict.json. Run after a rebuild."""
import sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict')]
import strict as S; from evaluator import *
S.COMPANIES['PARRO'] = dict(main='allies', why='Drone orders outside the US, US orders with the duty and the ban, and Pix4D are drawn apart, not all from the same case.', groups=dict(
    allies='n_eu n_rw fr price v_drn drn_h2 oth_s min_tax',       # one drone, one price list, the same armies and follow-on habits
    america='n_us us_on d_rate d_own',                            # one country's law, duty and Army program
    software='pix_h2 pix_g'),                                     # another product and other customers
    overhead='prod rd_f sm_f ga_f', size='sbc_pct capex_eq_d dep_eq_r ar_pct inv_pct oca_pct ap_pct ocl_pct draw_hor repay_hor eq_raise', weights=True)
def main():
    with np.errstate(**QUIET): S.one('PARRO', '--tests' in sys.argv)
if __name__ == '__main__': big_stack(main)
