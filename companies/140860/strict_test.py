"""Stricter test for Park Systems: orders outside China, China, growth after 2028, and prices with unit cost are drawn apart. Uses shared/strict/strict.py without changing it. Writes strict.json. Run after a rebuild.
This model has no big idea, which the shared script does not expect: handled here."""
import sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict')]
import strict as S; from evaluator import *
_M = S.Mixer
class Mixer(_M):
    def __init__(s, t): super().__init__(t); s.pub.setdefault('frontier', dict(me=0., pv=0.))
S.Mixer = Mixer
S.COMPANIES['140860'] = dict(main='orders', why='Orders outside China, China, growth after 2028, and prices with unit cost are drawn apart, not all from the same case.', groups=dict(
    orders='ow cvm mx_ind mx_res',        # the chip cycle outside China, and how fast plants take the tools
    china='oc',                           # US rules and local tools
    growth='vg_ind vg_res',               # whether chip makers use AFM for regular checks after 2028
    price='vc vs'),                       # tool prices, parts and agents' pay
    overhead='rd pp gx', size='capex_bld_d capex_eqp_p capex_rou_d draw_lease repay_lease eq_raise ar_pct inv_pct ap_pct ocl_pct repay_bond conv_bond draw_bank repay_bank')
def main():
    with np.errstate(**QUIET): S.one('140860', '--tests' in sys.argv)
if __name__ == "__main__": big_stack(main)
