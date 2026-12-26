"""Stricter test for PODD: US type 1, US type 2, abroad and safety are drawn apart. Uses shared/strict/strict.py without changing it. Writes strict.json. Run after a rebuild."""
import sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict')]
import strict as S; from evaluator import *
S.COMPANIES['PODD'] = dict(main='us1', why='The fight with three rivals in the US, the type 2 business, sales abroad and safety are drawn apart, not all from the same case.', groups=dict(
    us1='t1_s t1_l t1_p thr1',                        # the same rivals decide share and price; one price serves both types
    type2='t2_s t2_l thr2',                           # doctors, the no-input system and drugs decide this
    abroad='in_s in_l in_p', safety='rec'),           # other payers; plant faults
    overhead='sg rd cpu', size='capex_core_d sbc_pct inv_pct', weights=True, funding=True)
FUND = {'buyback', 'eq_raise', 'repay_tl', 'repay_sn', 'repay_ot'}
_init = S.Mixer.__init__
def init(s, t): _init(s, t); s.pub.setdefault('frontier', {'me': 0.0, 'pv': 0.0}); s.pub['frontier'].setdefault('me', 0.0)        # the big idea has no odds: strict.py expects the entry
S.Mixer.__init__ = init
def rest(m):
    g = m.g; known = {k for v in g['groups'].values() for k in v.split()}|set(g['overhead'].split()+g['size'].split())|set(S.MULTIPLES)|set(S.WEIGHTS)|{'tm', 'px_index'}
    return [k for k in m.varying if k not in known]
def main():
    with np.errstate(**QUIET):
        x = [k for k in rest(S.Mixer('PODD')) if k not in FUND]
        if x: raise SystemExit(f'inputs outside every group: {x}')
        S.one('PODD', '--tests' in sys.argv)
if __name__ == "__main__": big_stack(main)
