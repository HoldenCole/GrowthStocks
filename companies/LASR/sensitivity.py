"""Reruns the model with one input changed at a time and prints value per share [bear, base, bull, weighted].
Source of the hand-entered sensitivity table in memo.md. Writes nothing in the project. Run: python3 companies/LASR/sensitivity.py"""
import sys, tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]; sys.path.insert(0,str(ROOT/'shared/scripts'))
import importlib.util
from modelkit import Model; from recalc import recalc; from openpyxl import load_workbook
D=tempfile.mkdtemp()+'/'
def cfg():
    sp=importlib.util.spec_from_file_location('m',ROOT/'companies/LASR/model.py'); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m.config()
def run(name,f):
    c=cfg(); f(c); m=Model(c); p=D+'t.xlsx'; meta=m.build(p); recalc(p); w=load_workbook(p,data_only=True)['Valuation']; r=meta['V']['val']
    print(f'{name:55}',[round(w.cell(r,k).value,2) for k in (2,3,4,5)],'buy',round(w.cell(meta['V']['buy'],2).value,2),flush=True)
def sc(k,v):
    def f(c):
        for i,x in enumerate(c['scalars']):
            if x[0]==k: y=list(x); y[4]=v(x[4] if isinstance(x[4],list) else [x[4]]*3); c['scalars'][i]=tuple(y)
    return f
def se(k,fn):
    def f(c):
        for i,x in enumerate(c['series']):
            if x[0]==k:
                y=list(x); v=x[4] if isinstance(x[4],dict) else {n:x[4] for n in('Bear','Base','Bull')}; y[4]={n:[a if j==0 else fn(a) for j,a in enumerate(q)] for n,q in v.items()}; c['series'][i]=tuple(y)
    return f
def both(*fs):
    def f(c):
        for g in fs: g(c)
    return f
def series(k,n,fn):
    # fn(list for case n) -> new list
    def f(c):
        for i,x in enumerate(c['series']):
            if x[0]==k:
                y=list(x); v=x[4] if isinstance(x[4],dict) else {q:x[4] for q in('Bear','Base','Bull')}; y[4]={**v,n:fn(list(v[n]))}; c['series'][i]=tuple(y)
    return f
# Extra base revenue that lifts FY28, FY29, FY30 to consensus (443.0, 499.0, 583.7), then grows with my base case. Booked as new production orders
from json import loads
B=loads((ROOT/'companies/LASR/data/processed/results.json').read_text())['rows']['Base']['rev']; Y=[f'FY{y}' for y in range(26,37)]
gap=[0,0]+[c-B[y] for c,y in((443.0,'FY28'),(499.0,'FY29'),(583.7,'FY30'))]; gap+=[gap[4]*B[y]/B['FY30'] for y in Y[5:]]
cons=series('aw_m','Base',lambda v:[a+g/.20 for a,g in zip(v,gap)])
early=series('por_u','Base',lambda v:v[2:]+[16,18])
run('As built',lambda c:None)
run('Win rate on new orders doubled',series('aw_p','Base',lambda v:[2*a for a in v]))
run('Win rate on new orders zero',series('aw_p','Base',lambda v:[0]*11))
run('Sensing growth +10 pts a year',se('ms_g',lambda a:a+.10))
run('Product variable cost -5 pts',both(se('vc_dp',lambda a:a-.05),se('vc_cm',lambda a:a-.05)))
run('Production after prototypes certain (base)',sc('por_pr',lambda v:[0,1,1]))
run('Production two years earlier (base)',early)
run('All JLWS options exercised (base)',sc('jl_ex',lambda v:[v[0],1,1]))
run('All JLWS options and certain production (base)',both(sc('jl_ex',lambda v:[v[0],1,1]),sc('por_pr',lambda v:[0,1,1])))
run('Base revenue at consensus to FY30',cons)
run('Exit 12x base, 16x bull',sc('exit_eb5',lambda v:[v[0],12,16]))
run('Exit 20x base, 28x bull',sc('exit_eb5',lambda v:[v[0],20,28]))
run('Discount rate 10%',sc('wacc',lambda v:[.10]*3))
run('Consensus revenue, exit 20x and 28x, 10% rate',both(cons,sc('exit_eb5',lambda v:[v[0],20,28]),sc('wacc',lambda v:[.10]*3)))
run('Stock comp never below 8% of revenue',se('sbc_pct',lambda a:max(a,.08)))
run('Bull odds 20%, base 45%',sc('prob',lambda v:[.35,.45,.20]))
run('Bull odds 30%, bear 25%, base 45%',sc('prob',lambda v:[.25,.45,.30]))
