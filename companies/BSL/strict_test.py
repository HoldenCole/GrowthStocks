"""Stricter test for BSL: the order cycle to 2028, growth outside China, China, and prices with cost are drawn apart. Uses shared/strict/strict.py without changing it. Writes strict.json. Run after a rebuild.
Two things the shared script does not expect are handled here: this model has no big idea, and Q4 2026 sales are the same in every case (parts set the limit), so the first column borrows its place from 2027."""
import sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict')]
import strict as S; from evaluator import *
_M = S.Mixer
class Mixer(_M):
    def __init__(s, t): super().__init__(t); s.pub.setdefault('frontier', dict(me=0., pv=0.))
    def run(s, sc, sr, n): super().run(sc, sr, n); f = s.row; s.row = lambda k, y: f(k, 1 if k == 'rev_d' and y == 0 else y); return s
S.Mixer = Mixer
S.COMPANIES['BSL'] = dict(main='cycle', why='The order cycle to 2028, growth outside China, China, and prices with cost are drawn apart, not all from the same case.', groups=dict(
    cycle=' '.join(f'{a}{q}' for a in ('ot', 'or') for q in (1, 2, 3, 4))+' cx oneoff mx_cn mx_am mx_em',   # one order wave, its cancellations, its job cuts and its regions
    growth='vg_ot bu_x',                                                                                    # market and share outside China after 2028; a buyer pays for growth
    china='vg_cn pg_cn',                                                                                    # local rivals and local policy
    price='pg_ot vc_cn vc_ot'),                                                                             # prices abroad and the cost of parts
    overhead='mf sm ga rd', size='capex_dev_d capex_tan_d capex_rou_d draw_lease repay_lease eq_raise ar_pct inv_pct ap_pct ocl_pct')
def main():
    with np.errstate(**QUIET): S.one('BSL', '--tests' in sys.argv)
if __name__ == "__main__": big_stack(main)
