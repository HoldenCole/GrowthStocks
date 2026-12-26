"""Full model runs behind the ArrivalGrid tab. Run: python3 companies/QNT/grid.py, then rebuild. Writes data/processed/grid.json. Each run changes only the inputs named."""
import sys, json, datetime, tempfile
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R/'shared/scripts'))
import build; from modelkit import Model, CASES; from recalc import recalc; from openpyxl import load_workbook
ST = {c: i for i, c in enumerate(CASES)}
def run(job, full=False):
    """job: {(case, key): value or function of the old value}; case None = every case."""
    case, ch = job; c = build.load_cfg('QNT'); keys = set()
    def new(v, f): return [f(x) for x in v] if callable(f) and isinstance(v, list) else f(v) if callable(f) else f
    for grp, at in (('scalars', 4), ('series', 4)):
        out = []
        for row in c[grp]:
            row = list(row); k = row[0]
            if k in ch:
                keys.add(k); v = row[at]; mul = ch[k]; f = (lambda x, z=mul[1]: x*z) if isinstance(mul, tuple) else mul
                if grp == 'scalars': v = list(v) if isinstance(v, (list, tuple)) else [v]*3; v = [new(x, f) for x in v] if case is None else [new(x, f) if i == ST[case] else x for i, x in enumerate(v)]
                else:
                    assert case; v = dict(v) if isinstance(v, dict) else {n: list(v) for n in CASES}; v[case] = new(v[case], f)
                row[at] = v
            out.append(tuple(row))
        c[grp] = out
    assert keys == set(ch), (keys, ch)
    m = Model(c)
    with tempfile.TemporaryDirectory(dir=SCR) as d:
        p = Path(d)/'x.xlsx'; m.build(p); e = recalc(p); assert not e, e[:3]; wb = load_workbook(p, data_only=True)
        g = lambda k: wb[case][m.A[case][k]].value
        if case is None: return tuple(wb[n][m.A[n]['val']].value for n in CASES)
        lc = wb['LongCurve'].cell(4+ST[case]*21+18, 2).value; y = lambda k, i: wb[case].cell(m.R[k], m.col['fy', i]).value
        if full: return dict(value=(lc+g('pvexit'))/2, lc=lc, pvexit=g('pvexit'), p5=g('p5'), sh5=y('sh', 5), rev=y('rev', 10), ebit=y('ebit', 10), sh=y('sh', 10), market=y('mk_t', 10), share=y('ft_rev', 10)/y('fm_d', 10), raised=sum(y('raise_s', i)+y('raise_x', i) for i in range(11)), rev5=y('rev', 5))
        return g('val'), lc, g('pvexit')
SCR = sys.argv[1] if len(sys.argv) > 1 else None
# The big idea run like the other cases: the bull's costs, dates and market (57B in 2036, the size Infleqtion's memo uses), with a 25% share instead of 14%. The only other change is the price at which shares are sold.
IDEA = dict(ft_sh=.25, exit_s5=12, exit_s10=12, px_index=[1, .899, .868, .927, 1.024, 1.092, 1.664, 2.517, 3.780, 5.642, 8.380])
if len(sys.argv) > 2 and sys.argv[2] == 'idea':
    for nm, ch in (('idea', IDEA), ('idea, margin allowed to reach 35%', dict(IDEA, tm=.35, cm=.42)), ('idea at a 71B market', dict(IDEA, fm_cap=145))): print(nm, run(('Bull', ch), True))
    sys.exit()
if __name__ == '__main__':
    yrs = [2030, 2032, 2034, 2036]; caps = [35, 70, 115, 170]; shs = [.05, .10, .14, .20, .30]
    J = {}
    for y in yrs:
        for k in caps: J['a', y, k] = ('Base', dict(arr=y, fm_cap=k)); J['c', y, k] = ('Bull', dict(arr=y, fm_cap=k))
    for s in shs:
        for k in caps: J['b', s, k] = ('Bull', dict(arr=2030, ft_sh=s, fm_cap=k))
    one = [('Base case as published', {}), ('Machines pay two years sooner (2030)', dict(arr=2030)), ('Machines pay two years later (2034)', dict(arr=2034)), ('Market half as big', dict(fm_cap=35)), ('Market 65% bigger', dict(fm_cap=115)), ('Share 5% instead of 10%', dict(ft_sh=.05)), ('Share 20% instead of 10%', dict(ft_sh=.20)),
           ('Kept from each extra dollar after 2036: 5 points less', dict(cm=.28)), ('Kept from each extra dollar after 2036: 5 points more', dict(cm=.38)), ('Mature operating margin 30% instead of 22% (little effect: the margin only reaches about 22%)', dict(tm=.30)), ('Fixed R&D 20% lower', dict(rd=('x', .8))), ('Fixed R&D 20% higher', dict(rd=('x', 1.2))), ('Twice as many Helios and Sol orders', dict(pre_n=('x', 2))), ('Discount rate 11%', dict(wacc=.11)), ('Discount rate 13%', dict(wacc=.13)), ('Year-5 multiple 5.82x sales, the lower quartile', dict(exit_s5=5.82)), ('Year-5 multiple 15.55x sales, the upper quartile', dict(exit_s5=15.55)), ('Year-5 multiple 18x sales, my own before 26 December', dict(exit_s5=18))]
    for a, d in one: J['o', a] = ('Base', d)
    for w in (.10, .11, .13): J['w', w] = (None, dict(wacc=w))
    with ProcessPoolExecutor(1) as ex: O = dict(zip(J, ex.map(run, J.values())))
    cap = [f'Market grows toward ${k}B' for k in caps]; r2 = lambda x: round(x, 2)
    T = [dict(title='Base case costs, 10% share. Cash flow value per share (no exit multiple)', corner='First full year customers pay', cols=cap, rows=[str(y) for y in yrs], v=[[r2(O['a', y, k][1]) for k in caps] for y in yrs]),
         dict(title='Bull case costs, orders and margins, machines pay from 2030. Cash flow value per share', corner='Quantinuum share of the error-corrected market', cols=cap, rows=[f'{s:.0%}' for s in shs], v=[[r2(O['b', s, k][1]) for k in caps] for s in shs]),
         dict(title='Bull case costs, orders and margins, 14% share. Cash flow value per share', corner='First full year customers pay', cols=cap, rows=[str(y) for y in yrs], v=[[r2(O['c', y, k][1]) for k in caps] for y in yrs])]
    out = dict(date=str(datetime.date.today()), tables=T, one=[[a]+[r2(x) for x in O['o', a]] for a, _ in one], centre=O['a', 2032, 70][1], wacc={str(w): [r2(x) for x in O['w', w]] for w in (.10, .11, .13)})
    (Path(__file__).parent/'data/processed/grid.json').write_text(json.dumps(out, indent=1)); print(json.dumps(out, indent=0))
