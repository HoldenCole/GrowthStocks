"""Stricter test for LPTH. Same groups as shared/strict/strict.py, plus the planned share sales (eq_raise), which follow the sales of the mix. Writes strict.json. Run after a rebuild."""
import sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict')]
import strict as S; from evaluator import *
if 'eq_raise' not in S.COMPANIES['LPTH']['size']: S.COMPANIES['LPTH']['size'] += ' eq_raise'
def main():
    with np.errstate(**QUIET): S.one('LPTH', '--tests' in sys.argv)
if __name__ == "__main__": big_stack(main)
