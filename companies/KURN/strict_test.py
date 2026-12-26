"""Stricter test for KURN: the US spine business, Medtronic, foot and ankle, the cement, sales abroad and tariffs are drawn apart. Uses shared/strict/strict.py without changing it. Writes strict.json. Run after a rebuild."""
import sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict')]
import strict as S; from evaluator import *
S.COMPANIES['KURN'] = dict(main='spine', why='US spine, the Medtronic contract, foot and ankle, the new cement, sales abroad and tariffs are drawn apart, not all from the same case.', groups=dict(
    spine='acc spa ntap com cog one nol0 eq_raise px_new',              # the same rivals, hospitals and trials decide accounts, use, agents\' pay and a recall
    medtronic='mdt_s mdt_k',                            # one contract, one partner that owns two rival grafts
    foot='exs exk', cement='cem_n p_cem',               # other surgeons and another trial; another product and another clearance
    abroad='intl', tariffs='tar'),                      # other payers; US trade policy
    overhead='sm rd ga', size='sbc_pct cx_core dep_core_r')
_init = S.Mixer.__init__
def init(s, t): _init(s, t); F = s.pub.setdefault('frontier', {}); F['pv'] = 0. if 'me' not in F else F['pv']; F.setdefault('me', 0.)        # the big idea is shown but not counted: strict.py expects its odds
S.Mixer.__init__ = init
def main():
    with np.errstate(**QUIET): S.one('KURN', '--tests' in sys.argv)
if __name__ == "__main__": big_stack(main)
