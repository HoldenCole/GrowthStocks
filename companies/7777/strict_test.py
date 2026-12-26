"""Stricter test for 3-D Matrix: US gut use with its price, US ear-nose-throat, and all other countries are drawn apart. Uses shared/strict/strict.py without changing it. Writes strict.json. Run after a rebuild. --tests writes nothing."""
import sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict')]
import strict as S; from evaluator import *
S.COMPANIES['7777'] = dict(main='gut', why='US gut use with its price, US ear-nose-throat use, and sales in all other countries are drawn apart, not all from the same case.', groups=dict(
    gut='us_add us_c us_pg cg_us f_sl nol0',        # one buying committee looks at the trial, the rivals and the price together; US losses are used up by US profit
    nose='us_ent',                                  # other doctors, other studies
    abroad='eu_g jp_g ot_g eu_h2 jp_h2 ot_h2 cg_ot'),   # other payers and sellers
    overhead='f_sga f_rd', size='sbc_pct capex_eq_d ar_pct inv_pct eq_raise repay_b')
def main():
    with np.errstate(**QUIET): S.one('7777', '--tests' in sys.argv)
if __name__ == '__main__': big_stack(main)
