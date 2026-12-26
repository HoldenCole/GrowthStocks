"""Stricter test for AUR: how many trucks run, what a mile pays, and what a truck costs to run are drawn apart. Uses shared/strict/strict.py without changing it. Writes strict.json. Run after a rebuild."""
import sys, json, datetime as dt; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict')]
import strict as S; from evaluator import *
S.COMPANIES['AUR'] = dict(main='trucks', why='How many trucks run, what a mile pays, and what a truck costs to run are drawn apart, not all from the same case.', groups=dict(
    trucks='t1 t2 t3 t4 own_cap ds_mi ow_mi oth',        # one safety case, one build line, the same truck makers
    price='ds_p ow_p',                                   # set by rivals and by what drivers cost
    cost='ow_c kit_fee kit2 tps claims netc'),           # suppliers, staff and insurers
    overhead='rd sg sbc_d buyback pool', size='capex_oth_d', weights=True, funding=True)
def after_good(s, good=(.20, .35, .70)):
    """Same mixes, after a good February count: the odds move with the truck part only. Money of 15 March 2027"""
    ix, q = s.grid(); V, p5 = s.value_mixes(ix); q = q*np.array(good)[ix['trucks']]; c = q.sum(); z = s.zone(V, p5, q/c); up = (1+s.scalars['wacc'][1])**((dt.date(2027, 3, 15)-dt.date.fromisoformat(s.pub['date'])).days/365); o = dict(chance=round(float(c), 3), win=[round(float(x)*up, 2) for x in z['start']]); print('   stricter range after a good count', o); return o
def main():
    with np.errstate(**QUIET):
        S.one('AUR', '--tests' in sys.argv)
        if '--tests' not in sys.argv: (R/'companies/AUR/data/processed/strict_event.json').write_text(json.dumps(dict(after_good(S.Mixer('AUR')), little=after_good(S.Mixer('AUR'), (.25, .33, .42)))))
big_stack(main)
