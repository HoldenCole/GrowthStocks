"""Keep edits you made to blue cells on the Inputs tab: python sync_inputs.py RKLB
Compares model.xlsx Inputs with companies/T/model.py and stores the differences in inputs_override.json, which build.py applies."""
import sys, json, importlib.util
from openpyxl import load_workbook
from universe import *
def sync(t):
    p=ROOT/f'companies/{t}/model.py'; sp=importlib.util.spec_from_file_location('m',p); mod=importlib.util.module_from_spec(sp); sp.loader.exec_module(mod); c=mod.config()
    from modelkit import Model
    m=Model(c); m.standard_series(); m.inputs(); a=m.sheets['Inputs']; b=load_workbook(ROOT/f'companies/{t}/model.xlsx')['Inputs']; o={'global':{},'scalar':{},'series':{},'quarter':{}}
    diff=lambda r,cs:any(a.cell(r,x).value!=b.cell(r,x).value and not (isinstance(a.cell(r,x).value,(int,float)) and isinstance(b.cell(r,x).value,(int,float)) and abs(a.cell(r,x).value-b.cell(r,x).value)<1e-9) for x in cs)
    for k,ref in m.G.items():
        r=int(ref.split('$')[-1])
        if k not in('price','valdate','selector') and diff(r,[5]): o['global'][k]=b.cell(r,5).value
    for k,r in m.S.items():
        if diff(r,(5,6,7)): o['scalar'][k]=[b.cell(r,x).value for x in (5,6,7)]
    s0=5 if m.stub else 6
    for k,r in m.I.items():
        if any(diff(r+i,range(s0,5+m.Y)) for i in range(3)): o['series'][k]={n:[b.cell(r+i,x).value for x in range(s0,5+m.Y)] for i,n in enumerate(('Bear','Base','Bull'))}
    for k,r in m.QI.items():
        if diff(r,range(5,5+m.nq)): o['quarter'][k]=[b.cell(r,x).value for x in range(5,5+m.nq)]
    n=sum(map(len,o.values())); f=ROOT/f'companies/{t}/inputs_override.json'
    if n: f.write_text(json.dumps(o,indent=1))
    print(t,n,'edited inputs stored' if n else 'no edits found (existing overrides already in the workbook are kept)')
if __name__=='__main__':
    for t in sys.argv[1:]: sync(t)
