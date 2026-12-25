"""Stricter test for MOBI: patients (with insurers), Medicare's rate and the device price are drawn apart. Uses shared/strict/strict.py without changing it. Writes strict.json. Run after a rebuild."""
import sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict')]
import strict as S; from evaluator import *
S.COMPANIES['MOBI'] = dict(main='patients', why="Patients, hiring and insurers' approvals move together, because refusals make hospitals stop sending patients. Medicare's rate and the device price are drawn apart.", groups=dict(
    patients='add cand stk rr uc fc nol0 min_cash ap_m ap_o',   # refusals cut referrals, and hiring follows how busy territories are
    medicare='drop pass',                     # one yearly rule by Medicare, and how much of a cut Mobia gives back
    price='pl rp'),                           # rivals and expiring patents
    overhead='ov rd', size='sbc_pct eq_raise', weights=True)
def main():
    with np.errstate(**QUIET): S.one('MOBI', '--tests' in sys.argv)
big_stack(main)
