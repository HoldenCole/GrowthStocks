"""Stricter test for MYO: the funnel, the payers, and the other sales channels are drawn apart, not all from the same case. Uses shared/strict/strict.py without changing it. Writes strict.json. Run after a rebuild and after sensitivity.py."""
import sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict')]
import strict as S; from evaluator import *
import sensitivity
S.COMPANIES['MYO'] = dict(main='funnel', why='People added and orders, what payers allow, and sales abroad and through clinics are drawn apart, not all from the same case.', groups=dict(
    funnel='a_ads a_ref cv_ads cv_ref thr cpa cu nol0 eq_plan xsh px_new repay_cv conv_cv deal_x w_lend w_cust w_dcf w_exit',      # the people who come in decide cash, share sales and the lender's patience
    payers='pay px_us old',                                    # Medicare and private plans decide on their own
    channels='in_rev_int in_rev_op in_rev_va'),                # Germany, clinics and Veterans have their own budgets and their own prices
    overhead='cgf fld rdc gna', size='sbc_pct capex_eq_d')
_init = S.Mixer.__init__
def init(s, t): _init(s, t); F = s.pub.setdefault('frontier', {}); F['pv'] = 0. if 'me' not in F else F['pv']; F.setdefault('me', 0.)        # the big idea is shown but not counted
S.Mixer.__init__ = init
def main():
    with np.errstate(**QUIET):
        S.one('MYO', '--tests' in sys.argv)
        if '--tests' in sys.argv: return
        m = S.Mixer('MYO'); ix, q0 = m.grid(); V, p5 = m.value_mixes(ix); out = []; G = sensitivity.GUIDE
        for k, l, w in (('snow', 'Stricter test: funnel, payers and other channels drawn apart', None), ('s_good', 'Stricter test after a good report', G), ('s_weak', 'Stricter test after a weak one', 1-G)):
            q = q0 if w is None else q0*w[ix['funnel']]; q = q/q.sum(); z = m.zone(V, p5, q); a = [round(float(x), 2) for x in z['start']]; h = ix['funnel']
            out.append(dict(key=k, label=l, cases=[round(float((V[1]*q*(h == j)).sum()/(q*(h == j)).sum()), 2) for j in range(3)], weighted=round(float(z['weighted']), 2), start=a, signal=sensitivity.lab(m.price, a))); print(out[-1])
        f = R/'companies/MYO/data/processed/reruns.json'; d = json.loads(f.read_text()); d['rows'] = [x for x in d['rows'] if x['key'] not in ('snow', 's_good', 's_weak')]+out; f.write_text(json.dumps(d, indent=1)+'\n')
if __name__ == "__main__": big_stack(main)
