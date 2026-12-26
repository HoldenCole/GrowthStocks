"""Stricter test for XVIVO: lung, heart, and liver with kidney are drawn apart. Uses shared/strict/strict.py without changing it. Writes strict.json. Run after a rebuild."""
import sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict')]
import strict as S; from evaluator import *
S.COMPANIES['XVIVO'] = dict(main='lung', why='Lungs, hearts, and livers with kidneys are drawn apart, not all from the same case.', groups=dict(
    lung='lg_n cu_r lt_s lt_p mc_n lc_s lc_p v_lk sv_r v_sv one',                  # one largest customer, the same two rivals, the same US agencies buy tests and services
    heart='hx_n hx_s hx_p hu_n hu_s hu_p p_hu v_ht hc_a hc_b capex_dev_d dep_dev_r', # one FDA decision and one trial read by Europe's payers; the write-down follows a refusal
    abdomen='li_n li_s li_p lu_n lu_s lu_p p_lu ki_n ki_s ki_p v_ab'),                  # other surgeons, other rivals, another filing
    overhead='sg_v sg_f rd', size='capex_pp_d inv_pct eq_raise', weights=True)
def main():
    with np.errstate(**QUIET): S.one('XVIVO', '--tests' in sys.argv)
if __name__ == "__main__": big_stack(main)
