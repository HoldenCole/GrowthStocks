"""Standard memo charts from results.json: value ranges, revenue build, scenarios vs consensus, cash, reverse DCF."""
import json, sys, csv, numpy as np
from universe import *; from style import *
def run(t):
    d=ROOT/f'companies/{t}'; r=json.loads((d/'data/processed/results.json').read_text()); ch=d/'charts'; ch.mkdir(exist_ok=True); cur=U[t][3]; s=MONEY[cur][0]; fy=r['fyl']; V=r['V']; out=lambda n:(plt.savefig(ch/n),plt.close())
    # 1 value vs price
    f,a=plt.subplots(figsize=(7,2.9)); cs=['Bear','Base','Bull']; vals=[V['val'][c] for c in cs]+[V['val']['W']]; lab=[f"{c} ({V['prob'][c]:.0%})" for c in cs]+['Weighted']
    b=a.barh(lab[::-1],vals[::-1],color=['#7f8fa6']+[CASE[c] for c in cs[::-1]],height=.55); a.axvline(r['price'],color=INK,lw=1.2,ls='--'); z=r['zone']; a.axvspan(z['more'][0],z['more'][2],color='#0f9d7a',alpha=.28,lw=0); a.axvspan(z['start'][0],z['start'][2],color='#0f9d7a',alpha=.13,lw=0); mx=max(vals+[r['price']])
    for y,v in zip(range(4),vals[::-1]): a.text(v+mx*.01,y,f'{s}{v:,.2f}' if v<20 and cur not in ('JPY','KRW') else f'{s}{v:,.0f}',va='center',zorder=5,bbox=dict(fc='white',ec='none',pad=.8))
    # tight: the price sits inside the zone, so the zone's label goes to its left
    a.set_ylim(-.6,4.1); a.text(r['price'],3.72,f" price {s}{r['price']:,.{0 if cur in ('JPY','KRW') and r['price']>=100 else 2}f}",fontsize=8.5); tight=z['more'][0]*.9<r['price']<z['start'][2]+mx*.02; a.text(z['more'][0] if tight else z['start'][2],3.72,'buy zone ',fontsize=8.5,ha='right',color='#0b6b53'); a.set_xlim(0,mx*1.15); a.grid(axis='y',visible=False); a.set_title('Value per share by scenario'); out('value.png')
    # 2 revenue by segment, base
    seg=[k for k in r['rows']['Base'] if k.startswith('rev_') and k not in('rev_d','rev_pf') and not k.endswith('_d')]; hs=[k for k in r['hist']['A'] if k.startswith('Revenue: ')]
    he=sorted(r['hist']['A']['Total revenue']); he=[e for e in he if all(e in r['hist']['A'][h] for h in hs)][-3:]; fys=[y for y in fy if y in r['rows']['Base']['rev'] and y not in []][:11]
    def lb(e): return next((x for x in [None]),None)
    names=[h.replace('Revenue: ','') for h in hs]; xs=[e[:4]+' A' for e in he]; f,a=plt.subplots(figsize=(7.6,3.3)); bot=np.zeros(len(he)+len(fys))
    skip=0 if r['rows']['Base']['rev_d'].get(fy[0]) else 1; fys=fys[skip:]; bot=np.zeros(len(he)+len(fys)); pal=C if len(seg)<=8 else C
    for i,(k,h) in enumerate(zip(seg,hs)):
        v=np.array([r['hist']['A'][h][e] for e in he]+[r['rows']['Base'][k].get(y,0) for y in fys]); a.bar(xs+[y+' E' for y in fys],v,bottom=bot,color=pal[i],label=names[i],width=.68,edgecolor='white',linewidth=.8); bot+=v
    for x,v in enumerate(bot): a.text(x,v+max(bot)*.012,f'{v/1000:,.1f}B' if v>=1000 else f'{v:,.0f}M',ha='center',fontsize=7.5)
    if len(seg)>1: a.legend(loc='upper left',fontsize=8)
    a.grid(axis='x',visible=False); a.set_title(f'Revenue by segment, base case ({cur} millions)'); plt.xticks(rotation=30,fontsize=8); out('revenue.png')
    # 3 scenarios vs consensus
    f,a=plt.subplots(figsize=(7,3.1)); 
    for c in cs: a.plot(fys,[r['rows'][c]['rev'][y] for y in fys],color=CASE[c],label=c)
    p=d/'data/raw/fmp_estimates.csv'
    if p.exists():
        E=[x for x in csv.DictReader(l for l in p.open() if not l.startswith('#'))]; k={int(e['year']):float(e['rev_avg']) for e in E}; pts=[(y,k[2000+int(y[2:])]) for y in fys if 2000+int(y[2:]) in k]
        if pts: a.plot([q[0] for q in pts],[q[1] for q in pts],'o',ms=6,color=INK,label='Analyst consensus')
    a.legend(loc='upper left',fontsize=8); a.set_title('Revenue: my scenarios'+(' vs consensus' if any(l.get_label()=='Analyst consensus' for l in a.lines) else '')+f' ({cur} millions)'); a.set_ylim(bottom=0); out('scenarios.png')
    # 4 cash and FCF small multiples
    f,ax=plt.subplots(1,2,figsize=(7.6,2.8))
    for c in cs: ax[0].plot(fys,[r['rows'][c]['fcf'][y] for y in fys],color=CASE[c],label=c); ax[1].plot(fys,[r['rows'][c]['cash'][y]-r['rows'][c]['debt'][y] for y in fys],color=CASE[c])
    ax[0].axhline(0,color='#999',lw=.8); ax[1].axhline(0,color='#999',lw=.8); ax[0].legend(fontsize=8); ax[0].set_title(f'Free cash flow ({cur} m)'); ax[1].set_title(f'Net cash ({cur} m)')
    for x in ax: x.tick_params(axis='x',rotation=45,labelsize=7)
    f.tight_layout(); out('cash.png')
    # 5 reverse DCF
    R=[x for x in r['reverse'] if isinstance(x['g'],(int,float))]
    if R:
        f,a=plt.subplots(figsize=(7,2.6)); a.plot([f"{x['margin']*100:g}%" for x in R],[x['g']*100 for x in R],'-o',color=C[0],ms=6)
        for i,x in enumerate(R): a.annotate(f"{x['g']:.0%} a year",(i,x['g']*100),xytext=(0,8),textcoords='offset points',ha='center',fontsize=8.5)
        a.set_xlim(-.35,len(R)-.65); a.set_ylim(min(0,min(x['g'] for x in R)*100-5),max(x['g'] for x in R)*100*1.25+4); a.set_xlabel('Operating margin reached in year 10'); a.set_ylabel('% growth a year'); a.set_title('Revenue growth needed for 10 years to justify today\'s price'); out('reverse.png')
if __name__=='__main__':
    for t in sys.argv[1:]: run(t)
