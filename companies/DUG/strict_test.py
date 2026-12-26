"""Stricter test for DUG: oil-tied work (imaging and shared surveys) and hosted contracts are drawn apart. Uses shared/strict/strict.py without changing it. Writes strict.json. Run after a rebuild."""
import sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict')]
import strict as S; from evaluator import *
S.COMPANIES['DUG'] = dict(main='oilwork', why='Oil-tied work (paid imaging and shared surveys) and hosted contracts are drawn apart, not both from the same case.', groups=dict(
    oilwork='mk_g mk_p mk_s mk_c mc_n mc_e mc_l mc_up dl_f dl_v m_img',            # the same oil budgets pay for both
    contracts='nw nw_x rn_p rn_o sw_g od m_new it_f it_v cloud cap27 nol0 min_tax other_claims'),   # state buyers on multi-year terms; the outside owners sit in the same Malaysian unit
    overhead='rd sga_f', size='sbc_pct hall prop dep_hall_r dep_prop_r m_rep fin rate_hpc eq_raise ar_pct ap_pct cl_pct', weights=True)
_init = Workbook.__init__
def init(s, t):
    """DUG's last report is a year-end, so its series start one year later than the shared script expects. A first column is added: the seed where there is one."""
    c0 = Workbook.cases; Workbook.cases = lambda q: q; _init(s, t); Workbook.cases = c0
    seed = {x[0]: x[7] for x in s.c['series'] if len(x) > 7}
    for k, v in s.series.items(): s.series[k] = [[seed.get(k, z[0])]+z for z in v]
    s.ny = 11; s.fy = [s.meta['col'][f'fy{i}'] for i in range(11)]
Workbook.__init__ = init
_run = Workbook.run
def run(s, sc, sr, n):
    """The reported year has no driver rows. It gets a stand-in, which nothing uses."""
    _run(s, sc, sr, n); row = s.row; s.row = lambda k, y: np.arange(1., n+1) if (k, y) == ('rev_d', 0) else row(k, y); return s
Workbook.run = run
def main():
    with np.errstate(**QUIET): S.one('DUG', '--tests' in sys.argv)
if __name__ == "__main__": big_stack(main)
