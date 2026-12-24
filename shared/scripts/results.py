"""Read computed values out of a finished workbook into results.json, the single source for charts, memo and summary."""
import json, datetime as dt
from openpyxl import load_workbook
from universe import *
def extract(t, meta):
    wb=load_workbook(ROOT/f'companies/{t}/model.xlsx',data_only=True); g=lambda s,a:wb[s][a.replace('$','')].value
    gv=lambda ref:g(*ref.split('!')); v={}
    for k,r in meta['V'].items():
        if k.startswith('b'): v[k]=g('Valuation',f'B{r}')
        else: v[k]={n:g('Valuation',f'{c}{r}') for n,c in zip(('Bear','Base','Bull','W'),'BCDE')}
    rows={}
    for n in ('Bear','Base','Bull'):
        rows[n]={k:{} for k in meta['R']}
        for k,r in meta['R'].items():
            for c,l in meta['col'].items():
                x=g(n,f'{l}{r}')
                if isinstance(x,(int,float)):
                    kd,i=c[:2],int(c[2:]); lab={'fy':lambda:meta['fyl'][i],'fq':lambda:meta['fq'][i],'aq':lambda:meta['aq'][i],'ab':lambda:'prior'}[kd](); rows[n][k][lab]=x
        rows[n]['const']={k:g(n,f'D{r}') for k,r in meta['sr'].items()}
    hist={}
    for fr,s in (('A','Hist_A'),('Q','Hist_Q')):
        ws=wb[s]; hist[fr]={}; heads=[c.value for c in ws[3]][1:]
        for row in ws.iter_rows(min_row=4):
            if row[0].value: hist[fr][row[0].value]={h.strftime('%Y-%m-%d'):c.value for h,c in zip(heads,row[1:]) if h is not None and isinstance(c.value,(int,float))}
    rd=wb['ReverseDCF']; mg=[]
    hr=None
    for row in rd.iter_rows(max_col=8):
        if row[0].value=='Constant revenue growth': hr=[c.value for c in row[1:] if c.value is not None]
    for j,m in enumerate(hr or []):
        C='BCDEFGH'[j]; mg.append(dict(margin=m,g=rd[f"{C}{meta['V2']['g']}"].value,rev=rd[f"{C}{meta['V2']['rev']}"].value,mult=rd[f"{C}{meta['V2']['mult']}"].value))
    chk=[(r[0].value,r[1].value) for r in wb['Checks'].iter_rows(min_row=5) if r[0].value]
    out=dict(ticker=t,price=gv(meta['G']['price']),date=str(gv(meta['G']['valdate']))[:10],shares=gv(meta['named']['sh_fd']),mktcap=gv(meta['named']['mktcap']),ev=g('ReverseDCF',meta['P2']['ev']),ttm=g('ReverseDCF',meta['P2']['r0']),verdict=wb['Summary']['B4'].value,
        checks_pass=all(c[1] is True for c in chk),checks_n=len(chk),checks_failed=[c[0] for c in chk if c[1] is not True],V=v,rows=rows,hist=hist,reverse=mg,fyl=meta['fyl'],
        comps={wb['Comps'].cell(4,c).value:{'peer':wb['Comps'].cell(meta['compr']-1,c).value,'self':wb['Comps'].cell(meta['compr'],c).value} for c in range(7,11)})
    if meta.get('fr'): out['frontier']={k:g('Frontier',f'B{r}') for k,r in meta['fr'].items()}; out['frontier_title']=wb['Frontier']['A1'].value.split(': ',1)[-1]
    out['zone']={k:[g('BuyZone',f'{c}{r}') for c in 'BCDE'] for k,r in meta['zone'].items()}
    if 'f' not in meta['zone']: out['zone_note']=wb['BuyZone'].cell(meta['zone']['w'],5).value
    p=ROOT/f'companies/{t}/data/processed'; (p/'results.json').write_text(json.dumps(out,indent=1,default=str)); (p/'meta.json').write_text(json.dumps(meta)); return out
