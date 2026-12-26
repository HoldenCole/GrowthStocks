"""Stricter test for ILMN: the sequencing business, research demand, China, new products and the class action are drawn apart. Uses shared/strict/strict.py without changing it. Writes strict.json. Run after a rebuild."""
import sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict')]
import strict as S; from evaluator import *
S.COMPANIES['ILMN'] = dict(main='sequencing', why='The sequencing business (clinical use, prices, machines and their costs), research demand, China, new products and the class action are drawn apart, not all from the same case.', groups=dict(
    sequencing='g_vc v_c ch0 dp_x dp_l x_n x_p g_mt mt0 oi0 g_oi g_sv sv0 c_cons_v c_inst_v c_svc_v',      # the same three rivals decide price, machines placed and which lab moves volume; unit cost follows volume
    research='g_vr rh0',                                                  # public grants
    china='cn',                                                           # two governments
    products='newp so dl g_ar ar0 c_arr_v',                               # other products, other buyers
    lawsuit='oneoff other_claims'),                                       # a court
    overhead='fx_ops rd sg_f', size='sbc_pct capex_core_p buyback ar_pct inv_pct rate_new')
_init = S.Mixer.__init__
def init(s, t): _init(s, t); s.pub.setdefault('frontier', {'me': 0.0, 'pv': 0.0})        # no big idea in the range: strict.py expects the entry
S.Mixer.__init__ = init
def main():
    with np.errstate(**QUIET): S.one('ILMN', '--tests' in sys.argv)
if __name__ == "__main__": big_stack(main)
