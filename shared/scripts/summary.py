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
def risks(D): return [{**a,'H':[t for t in a['H'] if t in D],'M':[t for t in a['M'] if t in D]} for a in json.loads((ROOT/'shared/risk_map.json').read_text())]
def links(T):
    import pandas as pd, technicals
    X={}
    for t in T: x=technicals.frame(t); X[t]=x[:technicals.cutoff(t)].c
    return pd.DataFrame(X).resample('W-WED').last().pct_change(fill_method=None).iloc[-53:].corr(min_periods=20)  # weekly, so Sydney and New York days line up
def write_md(D,R,C):
    """summary.md: the plain-words front page. Ranks and signals come from the dashboard data, so the two never disagree."""
    s=(ROOT/'dashboard/data.js').read_text(); S=json.loads(s[s.index('window.STOCKS=')+14:].rstrip().rstrip(';')); on=[d for d in S if not d['off']]; off=[d for d in S if d['off']]
    cur=lambda d:'A$' if d['cur']=='AUD' else '$'; m=lambda d,v:f"{cur(d)}{v:,.2f}"; rg=lambda d,z:f"{m(d,z[0])} to {m(d,z[1] if len(z)==2 else z[2])}"
    ids=[d['t'] for d in on]; pr=sorted(((C.loc[a,b],a,b) for i,a in enumerate(ids) for b in ids[i+1:] if C.loc[a,b]==C.loc[a,b]),reverse=True); buys=[d['name'] for d in on if d['signal'] in('Start buying','Buy more')]
    o=['# Growth stock summary','',f"US prices are the close of {max(d['pxDate'] for d in on if d['cur']=='USD')}, Australian prices the close of {max(d['pxDate'] for d in on if d['cur']=='AUD')}. "+('In a buying range: '+', '.join(buys)+'.' if buys else 'Nothing is in a buying range today.')+' The [README](README.md) says where everything is. The dashboard updates every weekday; this page is rebuilt with the models.','',
       '## Ranking','','| | Company | Price | Signal | Start buying | Buy more | Stricter start | Return a year, 5 years |','|---|---|---|---|---|---|---|---|']
    for i,d in enumerate(on): r=(d['x5']/d['px'])**(1/d['y5'])-1; o.append(f"| {i+1} | [{d['name']} ({d['t']})](companies/{d['t']}/writeup.docx) | {m(d,d['px'])} | {d['signal']} | {rg(d,d['zone']['start'])} | {rg(d,d['zone']['more'])} | {rg(d,d['strict']['start']) if d['strict'] else ''} | {r:.0%} |")
    o+=['','The return is what today\'s price earns if my average five-year price forecast is right, big idea included. The stricter range links only things that really cause each other (`shared/strict/`). It is tested for stocks on Watch or closer, and a few others. The truth is probably between the two.','','## Four separate marks','','5 is best. These are my judgments. The reasons are in `summary.xlsx`.','','| Company | Business quality | Growth runway | Balance sheet safety | Valuation |','|---|---|---|---|---|']
    k=lambda d,q:D[d['t']]['s']['ranks'][q]['score']
    o+=[f"| {d['name']} | {k(d,'business')} | {k(d,'runway')} | {k(d,'balance')} | {k(d,'valuation')} |" for d in on]
    o+=['','## Shared risks','','Stocks on the same line can fall for the same reason. Bold means the case depends on it.','','| If this happens | These are hit | Why |','|---|---|---|']
    o+=[f"| {a['risk']} | {', '.join(['**'+t+'**' for t in a['H']]+a['M'])} | {a['what']} |" for a in R]
    o+=['','**Pairs that moved together most** in weekly prices over the last year (1 = always together): '+', '.join(f"{a} and {b} {v:.2f}" for v,a,b in pr[:10])+f". The average pair is {sum(x[0] for x in pr)/len(pr):.2f}.",'','## Off the list','']+[f"- **{d['name']} ({d['t']}):** {'. '.join(d['off'])}." for d in off]
    (ROOT/'summary.md').write_text('\n'.join(o)+'\n'); print('summary.md written')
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
    R=risks(D); lev=lambda a,t:'H' if t in a['H'] else 'M' if t in a['M'] else ''
    sheet('Shared risks',['Shared risk']+list(D)+['What would happen'],[[a['risk']]+[lev(a,t) for t in D]+[a['what']] for a in R],[None]*(len(D)+2),[34]+[7]*len(D)+[80],'H = the case depends on it, M = it matters, blank = little or none. My judgment, except the market line, which is measured.')
    C=links(list(D)); sheet('Move together',['']+list(C.columns),[[a]+[None if C.loc[a,b]!=C.loc[a,b] else round(float(C.loc[a,b]),2) for b in C.columns] for a in C.index],[None]+['0.00']*len(C.columns),[8]+[7]*len(C.columns),'How closely weekly moves matched over the last year. 1 = always together, 0 = no link. Blank = under 20 weeks of prices.')
    wb.save(ROOT/'summary.xlsx'); print('summary.xlsx',len(rows),'companies'); write_md(D,R,C)
if __name__=='__main__': main()
