"""Stricter test for OUST: lasers, cameras and software are drawn apart. Uses shared/strict/strict.py without changing it. Prints the result; strict.json is written only when the word is Watch or closer (run with --write)."""
import sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict')]
import strict as S; from evaluator import *
S.COMPANIES['OUST'] = dict(main='lasers', why='Lasers, cameras and software are drawn apart, not all from the same case.', groups=dict(
    lasers='g_ld d_ld c_ld q_ld mf y_roy y_con',      # one product line, one factory, the same buyers
    cameras='g_cm d_cm vc_cm q_cm',                   # another product, other rivals (RealSense), other robots
    software='y_sof'),                                # cities and yards
    overhead='rd sg oneoff', size='sbc_pct capex_core_d inv_pct', weights=True, funding=True)
def main():
    p = R/'companies/OUST/strict.json'
    with np.errstate(**QUIET): S.one('OUST', '--write' not in sys.argv)
if __name__ == '__main__': big_stack(main)
