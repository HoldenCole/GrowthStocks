"""Stricter test for PRCT: US robots with their use and price, sales abroad and the cancer program are drawn apart. Uses shared/strict/strict.py without changing it. Writes strict.json. Run after a rebuild."""
import sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict')]
import strict as S; from evaluator import *
S.COMPANIES['PRCT'] = dict(main='us', why='US robots with their use and price, sales abroad and the cancer program are drawn apart, not all from the same case.', groups=dict(
    us='new rep clo use stk hp_p rob_p rep_p sv_p pool u_rob u_hp leg sale_x',      # the same rivals and the same payers decide new robots, use and price; unit cost falls with volume; an early sale happens when the US stalls
    abroad='ou_n ou_p ou_u ou_h ou_s cp_ous',                                       # other payers
    cancer='p_ca ca_s ca_p ca_c wat'),                                              # one trial and the FDA
    overhead='sg rd', size='sn capex_core_d cp_svc eq_raise', weights=True)
_init = S.Mixer.__init__
def init(s, t): _init(s, t); F = s.pub.setdefault('frontier', {}); F['pv'] = 0. if 'me' not in F else F['pv']; F.setdefault('me', 0.)        # no big idea is counted: strict.py expects its odds
S.Mixer.__init__ = init
def main():
    with np.errstate(**QUIET): S.one('PRCT', '--tests' in sys.argv)
if __name__ == "__main__": big_stack(main)
