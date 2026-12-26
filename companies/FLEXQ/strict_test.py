"""Stricter test for FLEXQ: the large customer, robots for others and carts for others are drawn apart, not all from the same case. Uses shared/strict/strict.py without changing it. Writes strict.json and adds its rows to reruns.json. Run after a rebuild and after sensitivity.py."""
import sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict')]
import strict as S; from evaluator import *
import sensitivity
S.COMPANIES['FLEXQ'] = dict(main='customer', why='The large customer, robots for other buyers and carts for other buyers are drawn apart, not all from the same case.', groups=dict(
    customer='addp first second p_first p_second proj svc lost lq1 lq2 lq3 lq4 m_lh epc one repay_od xsh px_new nol0 w_al w_il w_ad',    # one buyer decides sites, projects, price, service and how it pays; its orders decide how much money is needed
    robots='oc_rob oc_srv',                              # a second robot buyer is another company with its own plans
    carts='oc_car'),                                     # factories, data-center suppliers, truck makers
    overhead='fix dev', size='capex_eq_d ar_pct inv_pct ap_pct cl_pct ocl_pct')
_init = S.Mixer.__init__
def init(s, t): _init(s, t); F = s.pub.setdefault('frontier', {}); F['pv'] = 0. if 'me' not in F else F['pv']; F.setdefault('me', 0.)        # the big idea is shown but not counted
S.Mixer.__init__ = init
def main():
    with np.errstate(**QUIET):
        S.one('FLEXQ', '--tests' in sys.argv)
        if '--tests' in sys.argv: return
        m = S.Mixer('FLEXQ'); ix, q0 = m.grid(); V, p5 = m.value_mixes(ix); out = []; A, B = sensitivity.REPORT, sensitivity.ORDER
        for k, l, w in (('snow', 'Stricter test: the large customer, other robots and other carts drawn apart', None), ('s_good', 'Stricter test after a good report on 10 February 2027', A), ('s_weak', 'Stricter test after a weak one', 1-A), ('s_yes', 'Stricter test after the full order', B), ('s_no', 'Stricter test with no full order by 30 June 2027', 1-B)):
            q = q0 if w is None else q0*w[ix['customer']]; q = q/q.sum(); z = m.zone(V, p5, q); a = [round(float(x), 2) for x in z['start']]; h = ix['customer']
            old = {x['key']: x for x in json.loads((sensitivity.P/'reruns.json').read_text())['rows']}; sh = (old[k[2:]], old[k[2:]+'0']) if k in ('s_yes', 's_no') else None      # after the order the bear itself changes: add what that does to the main ranges
            if sh: a = [round(x+sh[0]['start'][i]-sh[1]['start'][i], 2) for i, x in enumerate(a)]; z['weighted'] = float(z['weighted'])+sh[0]['weighted']-sh[1]['weighted']
            out.append(dict(key=k, label=l, cases=[round(float((V[1]*q*(h == j)).sum()/(q*(h == j)).sum()), 2) for j in range(3)], weighted=round(float(z['weighted']), 2), start=a, signal=sensitivity.word(m.price, a))); print(out[-1])
        f = sensitivity.P/'reruns.json'; d = json.loads(f.read_text()); d['rows'] = [x for x in d['rows'] if not x['key'].startswith('s_') and x['key'] != 'snow']+out; f.write_text(json.dumps(d, indent=1)+'\n')
if __name__ == '__main__': big_stack(main)
