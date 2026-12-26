"""Stricter test for BLLN: pregnancy tests, cancer treatment tests, leftover cancer and the Illumina suit are drawn apart. Uses shared/strict/strict.py without changing it. Writes strict.json. Run after a rebuild."""
import sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict')]
import strict as S; from evaluator import *
S.COMPANIES['BLLN'] = dict(main='pregnancy', why='Pregnancy tests with the Medicaid event and slow payment, cancer treatment tests, leftover cancer and the Illumina suit are drawn apart, not all from the same case.', groups=dict(
    pregnancy='pre_s pre_p pre_c md_x md_f md_v ar_pct late leg nol0 eq_raise',             # the same doctors, insurers and states; a Medicaid check moves tests, price, receivables and legal cost
    cancer='sel_n sel_p sel_c rsp_n rsp_p rsp_c oth',                      # other doctors, Medicare's own decision on Response, rivals Guardant and Tempus
    leftover='mrd_n mrd_p mrd_c',                                          # its own proof and its own coverage; Natera leads
    suit='roy_o'),                                                         # a judge decides
    overhead='sgx rd', size='capex_core_p sbc_pct', weights=True)
_init = S.Mixer.__init__
def init(s, t): _init(s, t); s.pub.setdefault('frontier', {'me': 0.0, 'pv': 0.0})        # no big idea in the range: strict.py expects the entry
S.Mixer.__init__ = init
def rest(m):
    g = m.g; known = {k for v in g['groups'].values() for k in v.split()}|set(g['overhead'].split()+g['size'].split())|set(S.MULTIPLES)|set(S.WEIGHTS)|{'tm', 'px_index'}
    return [k for k in m.varying if k not in known]
def main():
    with np.errstate(**QUIET):
        x = rest(S.Mixer('BLLN'))
        if x: raise SystemExit(f'inputs outside every group: {x}')
        S.one('BLLN', '--tests' in sys.argv)
if __name__ == "__main__": big_stack(main)
