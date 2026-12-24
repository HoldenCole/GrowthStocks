"""Stricter test for PRIUA: the large deals (with the plant) and ordinary orders are drawn apart. Uses shared/strict/strict.py without changing it. Writes strict.json. Run after a rebuild."""
import sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict')]
import strict as S; from evaluator import *
S.COMPANIES['PRIUA'] = dict(main='orders', why='The two large deals (with the plant built for them) and ordinary orders are drawn apart, not both from the same case.', groups=dict(
    orders='u_bk u_aid u_oth p_ord m_air svc_r lost oneoff',                      # one aircraft, one price list, the same border and defence buyers
    large='pA pB shA shB u_fo p_big m_big capex_plant_d draw_plant repay_plant opex_plant'), # two buyers decide; the plant follows their signature
    overhead='opex', size='capex_core_d ar_pct inv_pct cl_pct', weights=True)
_run = S.Mixer.run
def run(s, *a):
    """model.py takes customer advances off the year-5 sale value. The shared script reads cash less debt there, so give it debt plus advances."""
    out = _run(s, *a); row = s.row; s.row = lambda k, y: row(k, y)+(row('cl', y) if k == 'debt' else 0); return out
S.Mixer.run = run
def main():
    with np.errstate(**QUIET): S.one('PRIUA', '--tests' in sys.argv)
big_stack(main)
