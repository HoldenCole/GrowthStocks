"""summary.xlsx: all companies side by side, from each model's results.json plus companies/T/scorecard.json (ranks and reasons are judgment, kept separate)."""
import json, datetime as dt
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter as L
from universe import *
def load():
    o={}
    for t in U:
        p=ROOT/f'companies/{t}/data/processed'
        if (p/'results.json').exists() and (ROOT/f'companies/{t}/review.md').exists():  # only companies that have been through the skeptic review
            o[t]=dict(r=json.loads((p/'results.json').read_text()),t=json.loads((p/'technicals.json').read_text()),s=json.loads((ROOT/f'companies/{t}/scorecard.json').read_text()) if (ROOT/f'companies/{t}/scorecard.json').exists() else {})
    return o
def main():
    D=load(); wb=Workbook(); fx=None
    fx=float((RAW/'rba_fx.csv').read_text(errors='replace').strip().splitlines()[-1].split(',')[1])
    b=RAW/'boc_fx.json'; cad=1/float(max(json.loads(b.read_text())['observations'],key=lambda x:x['d'])['FXUSDCAD']['v']) if b.exists() else None
    FX={'USD':1,'AUD':fx,'CAD':cad}
    H=PatternFill('solid',fgColor='1F3864'); 
    def sheet(n,heads,rows,fmts,widths,note=''):
        ws=wb.create_sheet(n); ws['A1']=n; ws['A1'].font=Font(name='Arial',size=14,bold=True); ws['A2']=note; ws['A2'].font=Font(name='Arial',size=10,italic=True)
        for j,h in enumerate(heads): c=ws.cell(4,1+j,h); c.font=Font(name='Arial',size=10,bold=True,color='FFFFFF'); c.fill=H; c.alignment=Alignment(wrap_text=True,vertical='center'); ws.column_dimensions[L(1+j)].width=widths[j]
        for i,r in enumerate(rows):
            for j,v in enumerate(r):
                c=ws.cell(5+i,1+j,v); c.font=Font(name='Arial',size=10); c.alignment=Alignment(wrap_text=True,vertical='top')
                if fmts[j] and not isinstance(v,str): c.number_format=fmts[j]
        ws.freeze_panes='C5'; ws.auto_filter.ref=f'A4:{L(len(heads))}{4+len(rows)}'; return ws
    wb.remove(wb.active); p='0%;-0%;0%'; x='0.0"x"'; m='#,##0'; d='#,##0.00'
    rows=[]; rk=[]; tl=[]
    for t,o in D.items():
        r,T,s=o['r'],o['t'],o['s']; V=r['V']; Z=r['zone']; f=FX[U[t][3]]; B=r['rows']['Base']; fy=r['fyl']; y=lambda k,i:B[k].get(fy[i]); mid=r['reverse'][len(r['reverse'])//2]
        rows.append([U[t][0],t,s.get('size',''),r['verdict'],U[t][3],r['price'],Z['signal'][0],Z['start'][0],Z['start'][2],Z['more'][0],Z['more'][2],Z['gap'][0],Z['at_mid'][1],Z['fv'][1],V['val']['Bear'],V['val']['Base'],V['val']['Bull'],V['val']['W'],V['UP']['W'],V['prob']['Bear'],V['prob']['Base'],V['prob']['Bull'],V['irr5']['Bear'],V['irr5']['Base'],V['irr5']['Bull'],V['irr5']['W'],V['irr10']['W'],V['tvs']['Base'],s.get('confidence',''),r['mktcap']*f,r['ev']*f,r['ttm']*f,r['ev']/r['ttm'] if r['ttm'] else None,mid['g'] if not isinstance(mid['g'],str) else mid['g'],mid['margin'],(y('rev',5)/r['ttm'])**.2-1 if r['ttm'] else None,'Yes' if r['checks_pass'] else 'NO'])
        k=s.get('ranks',{}); rk.append([U[t][0],t]+sum([[k.get(q,{}).get('score'),k.get(q,{}).get('why','')] for q in('business','runway','balance','valuation')],[]))
        tl.append([U[t][0],t,T['date'],T['price'],T['trend'],T['price']/T['sma50']-1,T['price']/T['sma200']-1,T['dd_high'],T['rsi'],T['vol252'],T['rel']['IWM']['3m'],T['rel']['IWM']['12m'],(T['support'] or [None])[0],(T['resistance'] or [None])[0]])
    sheet('Side by side',['Company','Ticker','Size label','Verdict','Currency','Price','Signal','Start buying from','Start buying up to','Buy more from','Buy more up to','Fall needed to reach the start range','EV / sales at the middle of the start range','Fair value with my odds','Bear value','Base value','Bull value','Weighted value','Weighted vs price','P(bear)','P(base)','P(bull)','5y IRR bear','5y IRR base','5y IRR bull','5y IRR weighted','10y IRR weighted','Base value from terminal period','Confidence','Diluted market value (US$m)','Enterprise value (US$m)','Trailing revenue (US$m)','EV / sales','Growth a year implied by price','...at operating margin','My base growth, 5y','Model checks pass'],rows,[None]*5+[d,None,d,d,d,d,p,x,d,d,d,d,d]+[p]*10+[None,m,m,m,x,p,p,p,None],[26,8,16,16,8]+[11]*23+[12,14,14,14,9,12,10,10,9],f'Per-share values in local currency. EOS converted at A$1 = US${fx} for US$ columns. Built {dt.date.today()} from each model.xlsx.')
    fr=[]
    for t,o in D.items():
        F=o['r'].get('frontier')
        if F: fr.append([U[t][0],t,o['r'].get('frontier_title',''),o['r']['price'],F['px'],F['x'],F['ret'],F['gr'],F['odds'],F.get('me'),F['w'],F.get('vme')])
    if fr: sheet('If the future arrives',['Company','Ticker','The big idea','Price','Share price if it works','Times your money','Return a year','Revenue growth a year it needs','Odds the price needs','My odds','Value without it','Fair value with my odds'],fr,[None]*3+[d,d,x,p,p,p,p,d,d],[26,8,44]+[12]*9,'The big idea fully working, usually ten years out. It is outside the main weighted value. Odds near or above 100% mean even this outcome does not justify the price.')
    sheet('Rankings',['Company','Ticker','Business quality (1-5)','Why','Growth runway (1-5)','Why','Balance sheet safety (1-5)','Why','Valuation (1-5)','Why'],rk,[None]*10,[26,8,11,46,11,46,11,46,11,46],'5 = best. Four separate judgments, not added into one score.')
    sheet('Technicals',['Company','Ticker','Date','Price','Trend','vs 50-day','vs 200-day','From 52-week high','RSI','1y volatility','3m vs US small caps','12m vs US small caps','Nearest support','Nearest resistance'],tl,[None,None,None,d,None,p,p,p,'0',p,p,p,d,d],[26,8,12,10,14]+[11]*9,'Entry timing only.')
    f=ROOT/'shared/data/processed/risk_map.json'
    if f.exists():
        R=json.loads(f.read_text()); sheet('Shared risks',['Shared risk']+list(D)+['What would happen'],[[a['risk']]+[a['exposure'].get(t,'') for t in D]+[a['what']] for a in R],[None]*(len(D)+2),[34]+[9]*len(D)+[70],'H = thesis depends on it, M = meaningful, L = small, blank = none.')
    wb.save(ROOT/'summary.xlsx'); print('summary.xlsx',len(rows),'companies')
if __name__=='__main__': main()
