"""Reruns every formula of the PODD model with one change at a time and writes data/processed/reruns.json, which the WhatIf tab shows.
Uses the shared formula evaluator (shared/strict/evaluator.py); nothing in shared/ is changed. In each rerun the share price path is redrawn through that rerun's own 2031 and 2036 prices. Exit multiples stay as they are unless the row says otherwise. Run it, then rebuild PODD."""
import csv, sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict')]
from evaluator import *
def path(j, a, b): l = [a/1.1**(5-i) for i in range(1, 6)]; return np.array([1., l[0]**.5, *l[1:]]+[a*(b/a)**(i/5) for i in range(1, 6)])
def main():
    s = Workbook('PODD'); s.cases(); G = {k: s.m.wb['Inputs'][v.split('!')[1].replace('$', '')].value for k, v in s.meta['G'].items() if k in ('zl', 'zh', 'zr', 'mos')}; c3 = np.arange(3)
    def case(ch, odds=None):
        sc, sr = s.pick({}, c3); sc = {k: v.astype(float).copy() for k, v in sc.items()}; sr = {k: v.astype(float).copy() for k, v in sr.items()}
        for k, f in ch.items(): d = sc if k in sc else sr; d[k] = np.array(np.asarray(f(d[k]) if callable(f) else np.broadcast_to(f, d[k].shape), float))
        for _ in range(8 if ch else 1):
            with np.errstate(**QUIET): s.run(sc, sr, 3); v = s.value('val'); p5 = s.value('p5'); p10 = s.value('p10')
            if ch: sr['px_index'] = np.column_stack([path(j, max(.02, p5[j]/s.price), max(.02, p10[j]/s.price)) for j in range(3)])
        net = s.row('cash', 5)-s.row('debt', 5)+sc['other_claims']; pv5 = s.value('pvexit'); at = lambda x: np.maximum(.01, (x*s.value('e5')+net)/s.row('sh', 5))/(1+sc['wacc'])**s.value('y5'); V = [v+sc['w_exit']*(at(x)-pv5) for x in (G['zl'], 1, G['zh'])]
        q = s.odds if odds is None else np.array(odds)/sum(odds); y = float(s.value('y5')[0]); fair = [float(x@q) for x in V]; top = min(fair[2], float(p5@q)/(1+G['zr'])**y)
        lo = min(fair[0], top*(1-G['mos'])); return dict(cases=[round(float(x), 1) for x in v], weighted=round(float(v@q), 1), start=[round(lo, 1), round(top, 1)], cap=bool(top < fair[2]))
    yrs = lambda f, a=1: (lambda v: np.vstack([v[:a], f(v[a:])]))
    def only(j, x):
        def g(v): v = v.copy(); v[:, j] = x(v[:, j]) if callable(x) else x; return v
        return g
    def ramp(f, n=5): return lambda v: v*np.array([1+f*min(i, n)/n for i in range(11)])[:, None]
    def bump(i, d):
        def g(v): v = v.copy(); v[i] += d; return v
        return g
    sale = lambda x: dict(w_cust=x, w_dcf=(1-x)/2, w_exit=(1-x)/2); mult = lambda f: {k: (lambda v: v*f) for k in ('exit_eb5', 'exit_eb10')}
    flat2 = lambda v: np.vstack([v[:2], np.repeat(v[1:2], 9, axis=0)])
    # an FDA stop of three months in 2027: a quarter of US starts and a fifth of US sales that year are lost, and 12% more users leave
    stop = dict(t1_l=bump(1, .12), t2_l=bump(1, .12), t1_s=lambda v: np.vstack([v[:1], v[1:2]*.6, v[2:]]), t2_s=lambda v: np.vstack([v[:1], v[1:2]*.6, v[2:]]), rec=bump(1, 430.))
    T = [('now', 'Model as it stands', {}, {}),
      ('t2_20', 'Type 2 users leave at 20% a year from 2027 in every case', dict(t2_l=yrs(lambda x: x*0+.20)), {}), ('t2_40', 'Type 2 users leave at 40% a year from 2027 in every case', dict(t2_l=yrs(lambda x: x*0+.40)), {}), ('t2_5', 'Type 2 loss rate 5 points higher in every case', dict(t2_l=yrs(lambda x: x+.05)), {}), ('t2_5l', 'Type 2 loss rate 5 points lower in every case', dict(t2_l=yrs(lambda x: x-.05)), {}),
      ('t2_split', 'Type 2 users pay 75% of what type 1 users pay, not 90%', dict(t2_rel=.75), {}),
      ('px_up', 'US price holds at the 2027 level in every case', dict(t1_p=flat2), {}), ('px_dn', 'US price 10% lower by 2031 in every case', dict(t1_p=ramp(-.10)), {}), ('px_1', 'US price 1% lower from 2027 in every case', dict(t1_p=yrs(lambda x: x*.99)), {}), ('px_hcv', 'Base price path of the hepatitis C drugs: rebates jump to 46% of gross in 2028', dict(t1_p=only(1, lambda v: np.concatenate([v[:2], np.full(9, 460*.54/.746)]))), {}),
      ('st_dn', 'US type 1 starts 20% lower from 2027 in every case', dict(t1_s=yrs(lambda x: x*.8)), {}), ('st_up', 'US type 1 starts 20% higher from 2027 in every case', dict(t1_s=yrs(lambda x: x*1.2)), {}),
      ('cost', 'Cost per user falls 1% a year slower in every case', dict(cpu=lambda v: v*np.array([1.01**i for i in range(11)])[:, None]), {}), ('sg1', 'Selling and administration 1 point of sales higher from 2027 in every case', dict(sg=yrs(lambda x: x+.01)), {}),
      ('intl_dn', 'Starts abroad 20% lower from 2027 in every case', dict(in_s=yrs(lambda x: x*.8)), {}), ('intl_up', 'Starts abroad 20% higher from 2027 in every case', dict(in_s=yrs(lambda x: x*1.2)), {}),
      ('noin', 'Base without the type 2 no-input system: type 2 starts stay at 53,000 and loss at 27.5%', dict(t2_s=only(1, lambda v: np.concatenate([v[:1], np.full(10, 53.)])), t2_l=only(1, .275)), {}), ('glp', 'GLP-1 drugs take a quarter of type 2 starts from 2029 in every case', dict(thr2=lambda v: np.maximum(v, np.array([0, 0, .10]+[.25]*8)[:, None])), {}), ('thr0', 'No threat from drugs or cell therapy', dict(thr1=0., thr2=0.), {}),
      ('stop', 'FDA stops US sales for three months in 2027, and 12% of US users leave', stop, {}), ('recall', 'One recall of 150 in 2027, three times both of 2026 together', dict(rec=bump(1, 150.)), {}),
      ('nosale', 'No buyer', sale(0.), {}), ('sale25', 'A sale at the pace of the record, 28%', sale(.28), {}), ('beat', 'Base close to the brokers: price falls 1% a year from 2028, sales of 4.8 billion and a 22% margin in 2030', dict(t1_p=only(1, lambda v: np.concatenate([v[:2], v[1]*.99**np.arange(1, 10)])), in_p=only(1, lambda v: np.concatenate([v[:2], np.full(9, v[1])])), t2_s=only(1, lambda v: np.concatenate([v[:2], v[2:]*1.15])), in_s=only(1, lambda v: np.concatenate([v[:2], v[2:]*1.10])), sg=only(1, [.411, .395, .390, .385, .380, .376, .374, .372, .370, .370, .370]), tm=lambda v: np.array([v[0], .24, v[2]])), {}),
      ('r9', 'Discount rate 9%', dict(wacc=.09), {}), ('r11', 'Discount rate 11%', dict(wacc=.11), {}), ('m_lo', 'Exit multiples 25% lower, both years', mult(.75), {}), ('m_hi', 'Exit multiples 25% higher, both years', mult(1.25), {}), ('peer', 'Exit at peer multiples in full', dict(exit_eb5=np.array(PEER5), exit_eb10=np.array(PEER10)), {}), ('dcfo', 'Cash flow alone: no sale price in 2031, no buyer', dict(w_cust=0., w_exit=0., w_dcf=1.), {}), ('cash', 'No buyback after 2026; the cash stays in the bank', dict(buyback=yrs(lambda x: x*0)), {}),
      ('org', 'Case odds 31/31/38: without companies that had grown by merging', {}, dict(odds=(.31, .31, .38))), ('next', 'Case odds 53/35/12: next year under 15% growth, counted again', {}, dict(odds=(9, 6, 2))), ('lead', 'Case odds 55/9/36: the eleven leaders, by the lines of the rule', {}, dict(odds=(6, 1, 4))), ('bear45', 'Case odds 40/35/25', {}, dict(odds=(.40, .35, .25))), ('cut10', 'Case odds 50/28/22: bull line at 13.5%', {}, dict(odds=(.50, .28, .22))), ('every', 'Case odds 27/33/40: every start year counted', {}, dict(odds=(.27, .33, .40)))]
    T += [('both', 'Case odds 33/50/17: next year under 15% growth, and no mergers', {}, dict(odds=(4, 6, 2))), ('t2win', 'The type 2 system wins for certain: bull type 2 starts and losses in every case', dict(t2_s=all_(2), t2_l=all_(2)), {}), ('t2lose', 'The type 2 system fails for certain: bear type 2 starts and losses in every case', dict(t2_s=all_(0), t2_l=all_(0)), {}),
      ('gd_hi', f'February guide for 2027 with a middle of 11.6% growth or more: odds {od(GD[0])}', {}, dict(odds=tuple(GD[0]))), ('gd_lo', f'February guide below 11.6%: odds {od(GD[1])}', {}, dict(odds=tuple(GD[1]))),
      ('hi_raw', 'The same good guide, bare count 0/50/50', {}, dict(odds=(0, 4, 4))), ('lo_raw', 'The same weak guide, bare count 90/0/10', {}, dict(odds=(9, 0, 1))),
      ('noprem', 'A buyer pays no premium in the bull case', dict(prem=lambda v: np.array([v[0], v[1], 0.])), {}), ('lessbear', 'Any one bear company left out: odds 47/24/29', {}, dict(odds=(8, 4, 5))), ('bm_up', 'Base margin 2 points higher from 2027', dict(sg=only(1, lambda v: np.concatenate([v[:1], v[1:]-.02])), tm=lambda v: np.array([v[0], v[1]+.02, v[2]])), {})]
    # leave one bull company out: the count becomes 9/4/4 and the bull margin follows the four that are left
    for i, (k, n) in enumerate((('ab', 'Abiomed'), ('al', 'Align'), ('dx', 'Dexcom'), ('mi', 'Mindray'), ('pe', 'Penumbra'))):
        d = float((CH.sum()-CH[i])/4-CH.mean()); T.append((f'less_{k}', f'{n} left out: odds 53/24/24, bull margin in 2031 {.1843+CH.mean()+d:.1%}', dict(sg=only(2, lambda v, d=d: v-d*np.array([min(i, 5)/5 for i in range(11)])), tm=lambda v, d=d: np.array([v[0], v[1], v[2]+d])), dict(odds=(9, 4, 4))))
    out = []
    for k, lab, ch, kw in T: r = case(ch, **kw); out.append(dict(key=k, label=lab, **r)); print(f"{k:8s} {r['cases']} w {r['weighted']} start {r['start']} {'cap' if r['cap'] else ''}")
    now = out[0]; assert abs(now['start'][1]-s.pub['zone']['start'][2]) < .2 and abs(now['start'][0]-s.pub['zone']['start'][0]) < .2, 'published range not reproduced'
    lab = lambda r: 'Buy more' if s.price < r['start'][0] else 'Start buying' if s.price <= r['start'][1] else 'Watch' if s.price <= 1.25*r['start'][1] else 'Avoid'
    for x in out: x['signal'] = lab(x)
    print({n: [x['key'] for x in out if x['signal'] == n] for n in ('Buy more', 'Start buying', 'Watch', 'Avoid')})
    if '--dry' not in sys.argv: (R/'companies/PODD/data/processed/reruns.json').write_text(json.dumps(dict(rows=out), indent=1, default=float))
all_ = lambda j: (lambda v: np.repeat(v[:, j:j+1], 3, axis=1))
od = lambda q: '/'.join(f'{100*x:.0f}' for x in q/q.sum())
GD = np.array([1., 5, 5]), np.array([10., 1, 2])          # GuideRecord tab: the 18 companies by growth in their next year, one added to each case
CH = np.array([(float(d['op_income_end_m'])+float(d['one_time_end_m']))/float(d['sales_end_m'])-(float(d['op_income_start_m'])+float(d['one_time_start_m']))/float(d['sales_start_m']) for d in csv.DictReader(open(R/'companies/PODD/data/processed/bull_margin.csv'))])
PEER5, PEER10 = [10.2, 11.6, 14.0], [10.0, 11.7, 11.9]          # ExitCheck, line "Peers, on the engine's basis"
if __name__ == "__main__": big_stack(main)
