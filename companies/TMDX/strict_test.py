"""Stricter test for TMDX: the core US business, donors, the two trials, kidney and Europe are drawn apart. Uses shared/strict/strict.py without changing it. Writes strict.json. Run after a rebuild."""
import sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict')]
import strict as S; from evaluator import *
S.COMPANIES['TMDX'] = dict(main='core', why='TransMedics\' share and price in the US, the number of donors, the two trials, kidney and Europe are drawn apart, not all from the same case.', groups=dict(
    core='lv_s ht_s lg_s p_pr p_fl p_su cp_us cp_fl cp_su oth leg',       # the same rivals decide share and price; cost per case follows volume
    donors='don lv_y ht_y lg_y',                                          # families, agencies and the law decide this, not TransMedics
    trials='ht_t ht_u lg_t lg_u p_ht p_lg',                               # one machine, one cold box and one trial team
    kidney='kd_n kd_p p_kd cp_kd', europe='eu_n eu_p cp_eu'),             # another machine and approval; other payers
    overhead='sg rd', size='capex_core_d sbc_pct', weights=True, funding=True)       # funding: how the notes and the building are paid comes as one package from the nearest case
FUND = {'draw_nl', 'repay_nl', 'repay_cv', 'conv_cv', 'cp_cv', 'repay_hq', 'draw_hq', 'rate_hq', 'rate_nl', 'other_claims', 'eq_raise'}
_init = S.Mixer.__init__
def init(s, t): _init(s, t); s.pub.setdefault('frontier', {'me': 0.0, 'pv': 0.0})        # no big idea in the range: strict.py expects the entry
S.Mixer.__init__ = init
def rest(m):
    g = m.g; known = {k for v in g['groups'].values() for k in v.split()}|set(g['overhead'].split()+g['size'].split())|set(S.MULTIPLES)|set(S.WEIGHTS)|{'tm', 'px_index'}
    return [k for k in m.varying if k not in known]
def main():
    with np.errstate(**QUIET):
        x = [k for k in rest(S.Mixer('TMDX')) if k not in FUND]
        if x: raise SystemExit(f'inputs outside every group: {x}')
        S.one('TMDX', '--tests' in sys.argv)
if __name__ == "__main__": big_stack(main)
