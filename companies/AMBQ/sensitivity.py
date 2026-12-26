"""Reruns the model with one input changed at a time and prints value per share and both buying ranges.
Source of the hand-entered what-if table in memo.md. Writes nothing in the project. Run: python3 companies/AMBQ/sensitivity.py"""
import sys, tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]; sys.path.insert(0,str(ROOT/'shared/scripts'))
import importlib.util
from modelkit import Model; from recalc import recalc; from openpyxl import load_workbook
D=tempfile.mkdtemp()+'/'; N=('Bear','Base','Bull')
def cfg():
    sp=importlib.util.spec_from_file_location('m',ROOT/'companies/AMBQ/model.py'); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m.config()
def run(name,*fs):
    c=cfg(); [f(c) for f in fs]; m=Model(c); p=D+'t.xlsx'; m.build(p); recalc(p); b=load_workbook(p,data_only=True); w=b['Valuation']; r=m.V['val']; z=b['BuyZone']; s=m.zone['start']; mo=m.zone['more']; base=b['Base']; col=m.col['fy',5]; c2=m.col['fy',2]
    g=lambda q,k,y: b[q].cell(m.R[k],m.col['fy',y]).value
    print(f'{name:58}',[round(w.cell(r,k).value,2) for k in (2,3,4,5)],'start',[round(z.cell(s,k).value,2) for k in (2,3,4)],'more',[round(z.cell(mo,k).value,2) for k in (2,4)],z.cell(m.zone['signal'],2).value,'| base rev FY27,28,31',[round(g('Base','rev',y)) for y in (1,2,5)],'adj EBITDA FY31',round(g('Base','ebitda_adj',5)),flush=True)
def sc(k,v):
    def f(c):
        for i,x in enumerate(c['scalars']):
            if x[0]==k: y=list(x); y[4]=v(x[4] if isinstance(x[4],list) else [x[4]]*3); c['scalars'][i]=tuple(y); return
        raise KeyError(k)
    return f
def se(k,fn,cases=N):
    # fn(list) -> list
    def f(c):
        for i,x in enumerate(c['series']):
            if x[0]==k:
                y=list(x); v=x[4] if isinstance(x[4],dict) else {n:x[4] for n in N}; y[4]={n:fn(list(q)) if n in cases else q for n,q in v.items()}; c['series'][i]=tuple(y); return
        raise KeyError(k)
    return f
add=lambda d,a=1,b=11: (lambda v:[x+(d if a<=i<b else 0) for i,x in enumerate(v)])
BB=('Base','Bull')
def odds(be,ba,bu,idea=.03):
    # case odds out of 100%, big idea taken from the bull; the engine wants the odds "if the big idea does not happen"
    def f(c): sc('prob',lambda v:[be/(1-idea),ba/(1-idea),(bu-idea)/(1-idea)])(c); c['frontier']['my_odds']=idea
    return f
def chips(path): return lambda v:[0]+[b/a-1 for a,b in zip(path,path[1:])]
exits=lambda b5,u5,b10,u10: (lambda c:(sc('exit_s5',lambda v:[v[0],b5,u5])(c),sc('exit_s10',lambda v:[v[0],b10,u10])(c)))
sale=lambda b: sc('bu_x',lambda v:[v[0],b,v[2]])
def no_sale(c): sc('w_cust',lambda v:[0,0,0])(c); sc('w_dcf',lambda v:[0,.5,.5])(c); sc('w_exit',lambda v:[1,.5,.5])(c)
def cost(g):
    return lambda v:[x if k<2 else v[1]*(1+g)**(k-1) if k<6 else v[1]*(1+g)**4*v[k]/v[5] for k,x in enumerate(v)]
W=[
('As built',),
('Whoop keeps buying at today\'s rate for good, base',se('g_who',lambda v:[0]*11,('Base',))),
('Whoop runs down stock from January 2027, base',se('g_who',chips([11.61,1.0,1.5,5.6,6.2,6.6,6.9,7.1,7.3,7.5,7.6]),('Base',))),
('China goes to zero in 2027, base and bull',se('g_chn',lambda v:[0,-.98]+[0]*9,BB)),
('Google leaves over 2028 to 2030, base',se('g_goo',lambda v:v[:2]+[-.35,-.5,-.6]+[0]*6,('Base',))),
('Atomiq never sells, base',se('a6',lambda v:[0]*11,('Base',))),
('Atomiq twice as fast, base (up to 65%)',se('a6',lambda v:[min(.65,2*x) for x in v],('Base',))),
('Same chip never gets cheaper, base',se('er',lambda v:[0]*11,('Base',))),
('Same chip 6% cheaper a year, base',se('er',lambda v:[0]+[-.06]*10,('Base',))),
('Price ladder 2x a step (Apollo5 5.34, Atomiq 10.70)',sc('p5',lambda v:[5.34]*3),sc('p6',lambda v:[10.7]*3)),
('Price ladder 1.5x a step (Apollo5 4.00, Atomiq 6.00)',sc('p5',lambda v:[4.0]*3),sc('p6',lambda v:[6.0]*3)),
('R&D and SG&A grow 10% a year 2028 to 2031, base',se('rd',cost(.10),('Base',)),se('sg',cost(.10),('Base',))),
('R&D and SG&A 15% lower from 2028, base',se('rd',lambda v:[x*(.85 if k>1 else 1) for k,x in enumerate(v)],('Base',)),se('sg',lambda v:[x*(.85 if k>1 else 1) for k,x in enumerate(v)],('Base',))),
('Old multiples, partly from own cash flows (0.8x, 1.4x, 3.5x)',sc('exit_s5',lambda v:[.8,1.4,3.5]),sc('exit_s10',lambda v:[.8,1.5,3.0])),
('Own named peers (0.8x, 4.47x, 5.13x)',sc('exit_s5',lambda v:[.8,4.47,5.13]),sc('exit_s10',lambda v:[.8,4.69,5.27])),
('Bear multiple as before (0.8x)',sc('exit_s5',lambda v:[.8,v[1],v[2]])),
('No extra shares sold',se('eq_raise',lambda v:[0]*11)),
('Bear sales shrink half as fast from 2028 (every customer group outside Whoop)',*[se(k,lambda v:v[:2]+[x/2 for x in v[2:]],('Bear',)) for k in ('g_gar','g_goo','g_chn','g_ow')]),
('Exit at first-draft multiples (4.0x, 6.5x; 3.5x, 5.5x)',exits(4.0,6.5,3.5,5.5)),
('Year-5 multiples as built times 1.5',sc('exit_s5',lambda v:[1.5*x for x in v])),
('Discount rate 10%',sc('wacc',lambda v:[.10]*3)),
('Discount rate 13%',sc('wacc',lambda v:[.13]*3)),
('Odds, 2009 starters from 2009 (22.5/47.5/30)',odds(.225,.475,.30)),
('Odds, 2009 starters from 2010 (37.5/37.5/25)',odds(.375,.375,.25)),
('Odds 25/60/15 (the reviewer)',odds(.25,.60,.15)),
('Odds 20/45/35',odds(.20,.45,.35)),
('Buyer pays 4.8x, as onsemi for Synaptics, base',sale(4.8)),
('Buyer pays 9.6x, as Texas Instruments for Silicon Labs, base',sale(9.6)),
('No sale of the company in any case',no_sale),
('Big idea odds 10%, from the bull',odds(.275,.425,.30,.10)),
('Big idea odds 15%, from the bull',odds(.275,.425,.30,.15)),
('Big idea odds 20%, from the bull',odds(.275,.425,.30,.20)),
]
# base sales lifted to consensus in FY27 (200.9) and FY28 (255.3), gap then grows with the base case. Booked as sales outside wearables at the same margin
def cons(c):
    from json import loads
    B=loads((ROOT/'companies/AMBQ/data/processed/results.json').read_text())['rows']['Base']['rev']; Y=[f'FY{y}' for y in range(26,37)]
    gap=[0,200.93-B['FY27'],255.29-B['FY28']]; gap+=[gap[2]*B[y]/B['FY28'] for y in Y[3:]]
    M=[x[4] for x in c['series'] if x[0]=='nw_m'][0]; M=M['Base'] if isinstance(M,dict) else M
    se('nw_s',lambda v:[a+g/m for a,g,m in zip(v,gap,M)],('Base',))(c)
first=exits(4.0,6.5,3.5,5.5)
W+=[('Base sales at consensus in FY27 and FY28',cons),
('Consensus sales and first-draft multiples',cons,first),
('Consensus, first-draft multiples, 10% rate',cons,first,sc('wacc',lambda v:[.10]*3)),
('Consensus, first-draft multiples, 10% rate, odds 20/45/35',cons,first,sc('wacc',lambda v:[.10]*3),odds(.20,.45,.35))]
if __name__=='__main__':
    pick=sys.argv[1:]
    for w in W:
        if not pick or any(p.lower() in w[0].lower() for p in pick): run(*w)
