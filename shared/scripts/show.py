"""Print the key lines of a finished model: python show.py RKLB [Base] [row keys]"""
import json,sys
from universe import *
def show(t,case='Base',keys=None):
    r=json.loads((ROOT/f'companies/{t}/data/processed/results.json').read_text()); R=r['rows'][case]; ks=keys or [k for k in R if k.startswith('rev_') and k not in('rev_d','rev_pf') and not k.endswith('_d')]+['rev','gp','rnd','sga','ebit','int_exp','int_inc','tax','ni','eps','sbc','ebitda','ebitda_adj','dep','amort','capex','dnwc','cfo','fcf','raise_x','cash','debt','ar','inv','cl','equity','sh','ufcf','nol_u']
    cols=(['Q'+''] if 0 else [])+list(dict.fromkeys([c for k in ks for c in R[k]])); order=[c for c in cols if c[0]!='F' or ' ' in c]
    q=[c for c in cols if ' ' in c]; y=[c for c in cols if c in r['fyl']]
    print(t,case); print(f"{'':22}"+''.join(f'{c:>9}' for c in y)); 
    for k in ks: print(f'{k:22}'+''.join(f"{R[k].get(c,float('nan')):9.3f}" if isinstance(R[k].get(c),(int,float)) and abs(R[k][c])<3 else f"{R[k].get(c,float('nan')):9.0f}" for c in y))
    print(f"{'quarters':22}"+''.join(f'{c:>9}' for c in q[:16]))
    for k in ('rev','gp','ebit','ebitda_adj','fcf','cash'): print(f'{k:22}'+''.join(f"{R[k].get(c,float('nan')):9.0f}" for c in q[:16]))
    gm=[R['gp'].get(c,0)/R['rev'][c] for c in y if R['rev'].get(c)]; om=[R['ebit'].get(c,0)/R['rev'][c] for c in y if R['rev'].get(c)]; print('gm',[round(x,3) for x in gm]); print('om',[round(x,3) for x in om])
    V=r['V']; print({k:({n:round(x,2) for n,x in v.items() if isinstance(x,(int,float))} if isinstance(v,dict) else v) for k,v in V.items() if k in('dcf','pvexit','cust','val','p5','p10','irr5','irr10','tvs','imp','dsh','ev','eq0','buy')})
    print('reverse',[(m['margin'],m['g'] if isinstance(m['g'],str) else round(m['g'],3)) for m in r['reverse']],'ev',round(r['ev']),'ttm',round(r['ttm']),'cap',round(r['mktcap']),'sh',round(r['shares'],1)); print(r['comps'])
if __name__=='__main__': show(sys.argv[1],sys.argv[2] if len(sys.argv)>2 else 'Base',sys.argv[3].split(',') if len(sys.argv)>3 else None)
