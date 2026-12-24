"""Technical snapshot. Usage: python technicals.py [TICKER ...]. Writes technicals.md, charts and data/processed/technicals.json.
A hand-written read of the chart lives in companies/T/technicals_note.md and is merged in."""
import sys, json, numpy as np, pandas as pd
from universe import *; from market import cutoff
try: from style import *
except ImportError: pass  # the daily dashboard update needs no matplotlib
def frame(t):
    d=pd.DataFrame(json.loads((RAW/f'px_{t}.json').read_text())['data']); d['t']=pd.to_datetime(d.t); d=d.sort_values('t').set_index('t'); return d[d.v.cumsum()>0] if d.v.sum()>0 else d  # drop listing-price rows before the first real trade
def pivots(c,w=10):
    hi=c[(c==c.rolling(2*w+1,center=True).max())]; lo=c[(c==c.rolling(2*w+1,center=True).min())]; return hi,lo
def cluster(v,tol=.04):
    v=sorted(v); out=[]
    for x in v:
        if out and x/np.mean(out[-1])-1<tol: out[-1].append(x)
        else: out.append([x])
    return [(float(np.mean(o)),len(o)) for o in out]
def run(t,cut=None,write=True):
    d=frame(t); cut=cut or cutoff(t); d=d[:cut] if cut else d; cur=U[t][3]
    c=d.c; p=c.iloc[-1]; s50=c.rolling(50).mean(); s200=c.rolling(200).mean(); y=d.iloc[-252:]
    ix={k:frame(k).c.reindex(c.index).ffill() for k in ('IWM',U[t][4])}
    ret=lambda s,n:s.iloc[-1]/s.iloc[-1-n]-1 if len(s)>n else np.nan
    lr=np.log(c).diff(); delta=c.diff(); up=delta.clip(lower=0).ewm(alpha=1/14).mean(); dn=(-delta.clip(upper=0)).ewm(alpha=1/14).mean(); rsi=100-100/(1+up/dn)
    tr=pd.concat([d.h-d.l,(d.h-c.shift()).abs(),(d.l-c.shift()).abs()],axis=1).max(axis=1); atr=tr.rolling(14).mean().iloc[-1]
    H,Lo=pivots(c.iloc[-300:]); lv=cluster(list(H.dropna())+list(Lo.dropna()))
    sup=sorted([x for x in lv if x[0]<p*.99],key=lambda x:-x[0])[:3]; res=sorted([x for x in lv if x[0]>p*1.01],key=lambda x:x[0])[:3]
    dd=c/c.cummax()-1
    o=dict(ticker=t,currency=cur,date=str(c.index[-1].date()),price=float(p),sma50=float(s50.iloc[-1]),sma200=float(s200.iloc[-1]),sma50_slope=float(s50.iloc[-1]/s50.iloc[-21]-1),sma200_slope=float(s200.iloc[-1]/s200.iloc[-21]-1),
     hi52=float(y.h.max()),hi52_date=str(y.h.idxmax().date()),lo52=float(y.l.min()),lo52_date=str(y.l.idxmin().date()),ath=float(c.max()),ath_date=str(c.idxmax().date()),dd_high=float(p/y.h.max()-1),maxdd=float(dd.min()),
     rsi=float(rsi.iloc[-1]),vol60=float(lr.iloc[-60:].std()*252**.5),vol252=float(lr.iloc[-252:].std()*252**.5),atr_pct=float(atr/p),adv20=float((d.v*c).iloc[-20:].mean()/1e6),volratio=float(d.v.iloc[-20:].mean()/d.v.iloc[-252:].mean()),
     ret={k:float(ret(c,n)) for k,n in (('1m',21),('3m',63),('6m',126),('12m',252))},rel={ixn:{k:float((1+ret(c,n))/(1+ret(s,n))-1) for k,n in (('1m',21),('3m',63),('6m',126),('12m',252))} for ixn,s in ix.items()},
     support=[x[0] for x in sup],resistance=[x[0] for x in res],beta_iwm=float(np.cov(lr.iloc[-252:].fillna(0),np.log(ix['IWM']).diff().iloc[-252:].fillna(0))[0,1]/np.log(ix['IWM']).diff().iloc[-252:].var()))
    trend='too newly listed to say' if o['sma200']!=o['sma200'] else 'downtrend' if p<o['sma200'] and o['sma50']<o['sma200'] else 'uptrend' if p>o['sma200'] and o['sma50']>o['sma200'] else 'in transition'; o['trend']=trend
    if not write: return o
    out=ROOT/f'companies/{t}'; ch=out/'charts'; ch.mkdir(parents=True,exist_ok=True); w=slice(c.index[-504 if len(c)>504 else 0],None)
    f,a=plt.subplots(3,1,figsize=(8.2,7),sharex=True,gridspec_kw={'height_ratios':[3.2,1,1.5],'hspace':.16})
    a[0].plot(c[w],color=C[0],label='Close'); a[0].plot(s50[w],color=C[1],lw=1.2,label='50-day average'); a[0].plot(s200[w],color=C[2],lw=1.2,label='200-day average')
    for nm,xs,ls,va in (('support',o['support'],':','top'),('resistance',o['resistance'],'--','bottom')):
        for x in xs[:1]: a[0].axhline(x,color=MUTE,lw=.8,ls=ls); a[0].text(1.005,x,f'{nm} {x:.2f}',transform=a[0].get_yaxis_transform(),fontsize=7.5,color=MUTE,va=va)
    a[0].set_title(f'{t}: price ({cur}) with moving averages'); a[0].legend(loc='upper left',ncol=3,fontsize=8)
    a[1].bar(d.v[w].index,d.v[w]/1e6,color='#b8c4d6',width=1.4); a[1].set_title('Daily volume (millions of shares)')
    for i,(k,s) in enumerate(ix.items()): r=(c/s)[w]; a[2].plot(r/r.iloc[0]*100,color=C[i],lw=1.4,label=f'vs {k}'+(' (US small caps)' if k=='IWM' else ' (sector)'))
    a[2].set_title('Relative strength (start = 100; rising = beating the index)'); a[2].legend(loc='upper left',fontsize=8,ncol=2); f.savefig(ch/'technicals.png'); plt.close(f)
    P=lambda x:f'{x:+.0%}' if x==x else 'n/a'; m=lambda x:f'{x:,.0f}' if cur in ('JPY','KRW') and abs(x)>=100 else f'{x:,.2f}'
    note=out/'technicals_note.md'
    md=f"""# {t} technicals

Data: daily prices to {o['date']} (StockAnalysis). Currency {cur}. Technicals here only inform entry timing. They say nothing about whether the business is good.

![chart](charts/technicals.png)

| Measure | Value |
|---|---|
| Close | {m(p)} |
| Trend | {trend} |
| 50-day average | {m(o['sma50'])} ({P(p/o['sma50']-1)} price vs average; average {P(o['sma50_slope'])} over the last month) |
| 200-day average | {'n/a: fewer than 200 trading days' if o['sma200']!=o['sma200'] else f"{m(o['sma200'])} ({P(p/o['sma200']-1)} price vs average; average {P(o['sma200_slope'])} over the last month)"} |
| 52-week high / low | {m(o['hi52'])} on {o['hi52_date']} / {m(o['lo52'])} on {o['lo52_date']} |
| Drawdown from 52-week high | {P(o['dd_high'])} |
| Worst drawdown in 5 years | {P(o['maxdd'])} |
| Annualised volatility, 60 days / 1 year | {o['vol60']:.0%} / {o['vol252']:.0%} |
| Average daily range (14-day) | {o['atr_pct']:.1%} of price |
| RSI (14-day) | {o['rsi']:.0f} |
| Beta to US small caps (1 year) | {o['beta_iwm']:.1f} |
| Average daily value traded (20 days) | {cur} {o['adv20']:,.{0 if o['adv20']>=10 else 1}f}m, volume {o['volratio']:.1f}x its one-year average |
| Support | {', '.join(m(x) for x in o['support']) or 'none below in the last 300 sessions'} |
| Resistance | {', '.join(m(x) for x in o['resistance']) or 'none above in the last 300 sessions'} |

| Return | 1 month | 3 months | 6 months | 12 months |
|---|---|---|---|---|
| {t} | {' | '.join(P(x) for x in o['ret'].values())} |
"""+''.join(f"| Relative to {k} | {' | '.join(P(x) for x in v.values())} |\n" for k,v in o['rel'].items())+f"""
Support and resistance are averages of clustered swing highs and lows over the last 300 sessions, not precise levels.

## Reading it

{note.read_text() if note.exists() else '_Not written yet._'}
"""
    (out/'technicals.md').write_text(md); (out/'data/processed/technicals.json').write_text(json.dumps(o,indent=1)); return o
if __name__=='__main__':
    for t in sys.argv[1:] or U:
        o=run(t); print(t,o['date'],round(o['price'],2),o['trend'],'dd %.0f%%'%(100*o['dd_high']),'rsi %.0f'%o['rsi'],'vol %.0f%%'%(100*o['vol252']),'sup',[round(x,1) for x in o['support']],'res',[round(x,1) for x in o['resistance']],{k:round(v,2) for k,v in o['rel']['IWM'].items()})
