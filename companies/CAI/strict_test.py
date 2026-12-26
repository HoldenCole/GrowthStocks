"""Stricter test for CAI. Uses shared/strict/strict.py as it stands. Writes strict.json. Run after a rebuild."""
import sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict')]
import strict as S; from evaluator import *
def main():
    with np.errstate(**QUIET): S.one('CAI', '--tests' in sys.argv)
if __name__ == '__main__': big_stack(main)
