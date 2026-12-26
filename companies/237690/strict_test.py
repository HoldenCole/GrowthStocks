"""Stricter test for ST Pharm: known drugs, new drugs with trial work, and price with cost per unit are drawn apart. Uses shared/strict/strict.py without changing it. Writes strict.json. Run after a rebuild. --tests writes nothing."""
import sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict')]
import strict as S; from evaluator import *
S.COMPANIES['237690'] = dict(main='known', why='Known customer drugs, new drugs with trial work, and price with cost per unit are drawn apart, not all from the same case.', groups=dict(
    known='lq io ry ol kd_s hb_s he_s cap other_claims',     # the present buyers decide how much they buy outside; the plant is built for them
    new='nw tr sm lab gen',                                  # other buyers, among them those leaving Chinese makers
    price='pi v_on v_tr v_sm v_ge v_la'),                    # rival plants and enzyme methods
    overhead='f_cs sg rd', size='capex_pl_d inv_pct ar_pct eq_raise repay_bk repay_cv conv_cv conv_bk')
def main():
    with np.errstate(**QUIET): S.one('237690', '--tests' in sys.argv)
if __name__ == '__main__': big_stack(main)
