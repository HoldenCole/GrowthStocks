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
run('as is',lambda c:None)
run('JLWS exercise 100% all cases',sc('jl_ex',lambda v:[1,1,1]))
run('JLWS exercise 0%',sc('jl_ex',lambda v:[0,0,0]))
run('Production probability 100% base',sc('por_pr',lambda v:[0,1,1]))
run('Production probability 0',sc('por_pr',lambda v:[0,0,0]))
run('Hardware margin +10 pts',se('vc_hw',lambda a:a-.10))
run('Product variable cost -5 pts',both(se('vc_dp',lambda a:a-.05),se('vc_cm',lambda a:a-.05)))
run('Sensing growth +10 pts a year',se('ms_g',lambda a:a+.10))
run('Win prob x2',se('aw_p',lambda a:min(1,a*2)))
run('win prob 0',se('aw_p',lambda a:0))
run('Other hardware growth +5pts',se('od_g',lambda a:a+.05))
run('WACC 9%',sc('wacc',lambda v:[.09]*3))
run('Exit 25x base/30x bull',sc('exit_eb5',lambda v:[9,25,30]))
