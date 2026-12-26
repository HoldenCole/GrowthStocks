"""Stricter test for INTEG: use at US hospitals, US payers, sales abroad and study income are drawn apart, not all from the same case. Uses shared/strict/strict.py without changing it. Writes strict.json. Run after a rebuild."""
import sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict')]
import strict as S; from evaluator import *
import sensitivity                                       # starts the series one year earlier, see the note there
S.COMPANIES['INTEG'] = dict(main='us', why='Use at US hospitals, US payers, sales outside the US and study income are drawn apart, not all from the same case.', groups=dict(
    us='reach px_us pt_us cog nol0 eq_plan xsh px_new',  # the same hospitals and surgeons decide operations, price and parts, and how much money is needed
    payers='pay',                                        # insurers and Medicare decide on their own, and on their own dates
    abroad='ops_ot px_ot', study='study'),               # Ukraine and Germany; a US defense contract
    overhead='fix dev', size='capex_eq_d')
_init = S.Mixer.__init__
def init(s, t): _init(s, t); F = s.pub.setdefault('frontier', {}); F['pv'] = 0. if 'me' not in F else F['pv']; F.setdefault('me', 0.)        # the big idea is shown but not counted
S.Mixer.__init__ = init
_run = Workbook.run
def run(s, sc, sr, n):
    """The reported year has no driver rows. It gets a stand-in, which nothing uses."""
    _run(s, sc, sr, n); row = s.row; s.row = lambda k, y: np.arange(1., n+1) if (k, y) == ('rev_d', 0) else row(k, y); return s
Workbook.run = run
GUIDE = sensitivity.GUIDE
def main():
    with np.errstate(**QUIET):
        S.one('INTEG', '--tests' in sys.argv)
        if '--tests' in sys.argv: return
        m = S.Mixer('INTEG'); ix, q0 = m.grid(); V, p5 = m.value_mixes(ix); out = []
        for k, l, w in (('snow', 'Stricter test: US use, payers, sales abroad and study income drawn apart', None), ('s_good', 'Stricter test after a good report on 11 February 2027', GUIDE), ('s_weak', 'Stricter test after a weak one', 1-GUIDE)):
            q = q0 if w is None else q0*w[ix['us']]; q = q/q.sum(); z = m.zone(V, p5, q); a = [round(float(x), 2) for x in z['start']]; h = ix['us']
            out.append(dict(key=k, label=l, cases=[round(float((V[1]*q*(h == j)).sum()/(q*(h == j)).sum()), 2) for j in range(3)], weighted=round(float(z['weighted']), 2), start=a, signal='Buy more' if m.price <= a[0] else 'Start buying' if m.price <= a[1] else 'Watch' if m.price <= 1.25*a[1] else 'Avoid')); print(out[-1])
        f = R/'companies/INTEG/data/processed/reruns.json'; d = json.loads(f.read_text()); d['rows'] = [x for x in d['rows'] if x['key'] not in ('snow', 's_good', 's_weak')]+out; f.write_text(json.dumps(d, indent=1)+'\n')
if __name__ == "__main__": big_stack(main)
