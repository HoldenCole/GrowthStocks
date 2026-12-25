"""Not in use since the review: the verdict is Avoid, so no strict.json is kept. Run it again only if the verdict moves to Watch or closer.
Stricter test for Fiberpro: navigation exports, test gear, home navigation, and chips with other goods are drawn apart. Uses shared/strict/strict.py without changing it. Writes strict.json. Run after a rebuild.
With --event it also prints the range after the half-year report of 2027, which says something about exports only."""
import sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict')]
import strict as S; from evaluator import *
S.COMPANIES['368770'] = dict(main='exports', why='Navigation exports, test gear, home navigation, and chips with other goods are drawn apart, not all from the same case.', groups=dict(
    exports='u_gu u_us u_nw p_x v_nx bu_x tax_rate',      # foreign weapon and drone makers: units, price and unit cost move with each other. A buyer pays for this part
    testgear='t_c t_o v_tg',                              # data-center optics: other buyers, another cycle
    home='bk_h nw_h v_nh',                                # one Korean missile maker
    chips='ch_k ch_x ot_k v_ph v_ot'),
    overhead='f_cs sg rd sbc_pct', size='capex_pp_d capex_dv_d ar_pct inv_pct ocl_pct')
def main():
    with np.errstate(**QUIET):
        S.one('368770', '--tests' in sys.argv)
        if '--event' in sys.argv:
            s = S.Mixer('368770'); ix, q = s.grid(); V, p5 = s.value_mixes(ix); a = [x for x in sys.argv if x.startswith('odds=')][0][5:]; w = np.array([float(x) for x in a.split(',')])
            q2 = q*(w/s.odds)[ix['exports']]; z = s.zone(V, p5, q2); print('after the event', q2.sum().round(3), {k: np.round(z[k]) for k in ('weighted', 'start', 'more')})
if __name__ == '__main__': big_stack(main)
