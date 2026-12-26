"""Stricter test for BWXT: naval work, uranium, micro-reactors, refurbishment, new reactors, and stoppages with joint ventures are drawn apart. Uses shared/strict/strict.py without changing it. Writes strict.json. Run after a rebuild."""
import sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict')]
import strict as S; from evaluator import *
S.COMPANIES['BWXT'] = dict(main='naval', why='Naval work, uranium and enrichment, micro-reactors, refurbishment and services, new reactors, and stoppages with the joint ventures are drawn apart, not all from the same case.', groups=dict(
    naval='nv_n nv_p nv_f cv_nv',                                         # one buyer, one pricing agreement
    uranium='sp_b hp_t en_c en_pr cv_sp',                                 # another agency and its budget
    micro='ad_b mr_n mr_pr cv_ad',                                        # development money
    refurbishment='sg_n pc_r cc_o rf_n sv_o cv_co cv_sv',                 # Canadian utilities
    new_reactors='nb_d sm_o sm_pr ap_o ap_pr cu_o cu_pr cv_nb fx_c',      # utilities worldwide; the commercial plant is built for these orders
    stoppage='oneoff jv'),                                                # the regulator, and contracts re-bid one by one
    overhead='fx_g rd sg', size='cx_g cl_pct buyback', funding=True)      # funding: refinancing, dividends and other claims come as one package from the nearest case
FUND = {'draw_new', 'repay_new', 'rate_new', 'dividend', 'div_ps', 'other_claims'}
_init = S.Mixer.__init__
def init(s, t): _init(s, t); s.pub.setdefault('frontier', {'me': 0.0, 'pv': 0.0})        # no big idea in the range: strict.py expects the entry
S.Mixer.__init__ = init
def rest(m):
    g = m.g; known = {k for v in g['groups'].values() for k in v.split()}|set(g['overhead'].split()+g['size'].split())|set(S.MULTIPLES)|set(S.WEIGHTS)|{'tm', 'px_index'}
    return [k for k in m.varying if k not in known]
def main():
    with np.errstate(**QUIET):
        x = [k for k in rest(S.Mixer('BWXT')) if k not in FUND]
        if x: raise SystemExit(f'inputs outside every group: {x}')
        S.one('BWXT', '--tests' in sys.argv)
if __name__ == "__main__": big_stack(main)
