"""Stricter test for NVCR: the brain device, China, lung, pancreas and the D58 trial are drawn apart. Uses shared/strict/strict.py without changing it. Writes strict.json. Run after a rebuild."""
import sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict')]
import strict as S; from evaluator import *
C5 = ('us', 'de', 'fr', 'jp', 'ot')
S.COMPANIES['NVCR'] = dict(main='brain', why='The brain device, China, lung, pancreas and the brain trial with an immune drug are drawn apart, not all from the same case.', groups=dict(
    brain=' '.join(f'{k}_{c}' for k in ('rx', 'mo', 'npm') for c in C5)+' late_n cpm nol0 p_rv',      # one device, one set of payers and rivals
    china='cn_n',                                       # one partner, two local rivals
    lung='act_lua npm_lua l2_n p_l2',                   # LUNAR-2 decides both the new use and cover of the old one
    pancreas='rx_pax mo_pax npm_pax', d58='d58_u p_d58'),       # other doctors and another trial; the drug is what D58 tests
    overhead='sm_f rd_f ga_f one', size='sbc_pct capex_core_d dep_core_r')
_init = S.Mixer.__init__
def init(s, t): _init(s, t); F = s.pub.setdefault('frontier', {}); F['pv'] = 0. if 'me' not in F else F['pv']; F.setdefault('me', 0.)        # the big idea is shown but not counted: strict.py expects its odds
S.Mixer.__init__ = init
def main():
    with np.errstate(**QUIET): S.one('NVCR', '--tests' in sys.argv)
if __name__ == "__main__": big_stack(main)
