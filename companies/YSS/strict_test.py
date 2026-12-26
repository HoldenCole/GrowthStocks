"""Stricter test for YSS: new government orders, other customers, and cost are drawn apart. Uses shared/strict/strict.py without changing it. Writes strict.json. Run after a rebuild."""
import sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict')]
import strict as S; from evaluator import *
S.COMPANIES['YSS'] = dict(main='network', why='Government orders, other customers with the bought companies, and the cost of building are drawn apart, not all from the same case.', groups=dict(
    network='sat_n sat_p t1_b t2_b',                     # one customer decides both the new orders and how the old ones end
    others='com_b com_aw term_n osub',                   # Tomorrow.io, the Navy and buyers of engines and terminals
    cost='mat_t mat_n mat_s loss_p'),                    # suppliers, design and how well York estimates
    overhead='fac sg rd sbc_d otc', size='capex_pl_d ar_pct inv_pct oca_pct ap_pct cl_pct', weights=True, funding=True)
def main():
    with np.errstate(**QUIET): S.one('YSS', '--tests' in sys.argv)
big_stack(main)
