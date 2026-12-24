"""One command per company: python build.py RKLB [--no-memo]
Reads companies/T/model.py (assumptions in code) + companies/T/inputs_override.json (your edits made in Excel, if synced),
writes model.xlsx, recalculates it, checks it, and refreshes results.json, charts, technicals.md and writeup.docx."""
import sys, json, importlib.util, time
from universe import *; from modelkit import Model, CASES; from recalc import recalc; import results, charts, technicals, memo, market
def load_cfg(t):
    p=ROOT/f'companies/{t}/model.py'; sp=importlib.util.spec_from_file_location(f'model_{t}',p); mod=importlib.util.module_from_spec(sp); sp.loader.exec_module(mod); c=mod.config()
    o=ROOT/f'companies/{t}/inputs_override.json'
    if o.exists():
        ov=json.loads(o.read_text())
        c['globals']=[(k,l,u,ov.get('global',{}).get(k,v),*r) for k,l,u,v,*r in c.get('globals',[])]
        c['scalars']=[(k,l,u,f,ov.get('scalar',{}).get(k,v),*r) for k,l,u,f,v,*r in c['scalars']]
        c['series']=[(k,l,u,f,ov.get('series',{}).get(k,v),*r) for k,l,u,f,v,*r in c['series']]
        c['qinputs']=[(k,l,u,f,ov.get('quarter',{}).get(k,v),*r) for k,l,u,f,v,*r in c.get('qinputs',[])]
    return c
def build(t,do_memo=True):
    s=time.time(); m=Model(load_cfg(t)); p=ROOT/f'companies/{t}/model.xlsx'; meta=m.build(p); e=recalc(p); r=results.extract(t,meta)
    print(f"{t}: {time.time()-s:.0f}s | formula errors {len(e)} {e[:8]} | checks {r['checks_n']-len(r['checks_failed'])}/{r['checks_n']} pass"); [print('   FAILED',x) for x in r['checks_failed']]
    V=r['V']; print('   price',r['price'],'| value',{k:round(x,2) for k,x in V['val'].items() if x is not None},'| start',[round(x,2) for x in r['zone']['start'][:3]],'more',[round(x,2) for x in r['zone']['more'][:3]],r['zone']['signal'][0],'| irr5',{k:round(x,3) for k,x in V['irr5'].items() if x is not None},'| irr10',{k:round(x,3) for k,x in V['irr10'].items() if x is not None},'| terminal share',{k:round(x,2) for k,x in V['tvs'].items() if x is not None})
    technicals.run(t); charts.run(t)
    if do_memo and (ROOT/f'companies/{t}/memo.md').exists(): memo.build(t); print('   writeup.docx rebuilt')
    return e or r['checks_failed']
if __name__=='__main__':
    a=[x for x in sys.argv[1:] if x in U] or [t for t in U if (ROOT/f'companies/{t}/model.py').exists()]; bad=[t for t in a if build(t,'--no-memo' not in sys.argv)]; sys.exit(1 if bad else 0)
