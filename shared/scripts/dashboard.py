"""Build the dashboard data: python dashboard.py
Finds every finished company folder, applies shared/dashboard_rules.json, ranks, and writes dashboard/data.js, prices.js and history.csv.
A company joins by having a finished folder. It leaves by breaking a rule. Nothing is deleted: it moves to the 'Off the list' table with the reason."""
import json, re, html, math, csv, datetime as dt
from universe import *; import technicals, half; from market import usd
RULES=json.loads((ROOT/'shared/dashboard_rules.json').read_text()); OUT=ROOT/'dashboard'; HIST=OUT/'history.csv'
NEED={'about.json':'description','data/processed/results.json':'model','scorecard.json':'scores','catalysts.md':'catalysts','data/processed/memo_filled.md':'memo','writeup.docx':'memo'}
MET=[('rev','Revenue','Total revenue'),('gp','Gross profit','Gross profit'),('ebitda','EBITDA after stock pay','EBITDA (after stock comp)'),('ni','Net income','Net income'),('fcf','Free cash flow','Free cash flow (CFO less capex)'),('cash','Cash and securities','Cash, restricted cash and marketable securities'),('sh','Diluted shares','Weighted diluted shares (m)')]
# ---------- small markdown reader (our own files only; text is escaped)
def inline(s):
    s=html.escape(s,quote=False); s=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s); s=re.sub(r'(?<![\w*])\*([^*]+?)\*(?!\w)',r'<i>\1</i>',s); s=re.sub(r'`([^`]+)`',r'<code>\1</code>',s)
    return re.sub(r'\[([^\]]+)\]\((https://[^)\s]+)\)',lambda m:f'<a href="{m[2].replace(chr(34),"%22")}">{m[1]}</a>',re.sub(r'\[([^\]]+)\]\((?!https://)[^)]*\)',r'\1',s))
def md(t):
    o=[]; L=t.strip().split('\n'); i=0
    while i<len(L):
        l=L[i].rstrip()
        if not l or l.startswith('!['): i+=1; continue
        if l.startswith('|'):
            rows=[]
            while i<len(L) and L[i].startswith('|'): rows.append([c.strip() for c in L[i].strip().strip('|').split('|')]); i+=1
            rows=[r for r in rows if not all(re.fullmatch(r':?-+:?',c) for c in r)]; h=rows[0]
            o.append('<div class="scroll"><table><thead><tr>'+''.join(f'<th>{inline(c)}</th>' for c in h)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{inline(c)}</td>' for c in r)+'</tr>' for r in rows[1:])+'</tbody></table></div>'); continue
        m=re.match(r'(#+) (.*)',l)
        if m: o.append(f'<h4>{inline(m[2])}</h4>'); i+=1; continue
        m=re.match(r'(- |\d+\. )',l)
        if m:
            tag='ul' if m[1]=='- ' else 'ol'; it=[]
            while i<len(L) and L[i].strip():
                k=re.match(r'\s*(- |\d+\. )(.*)',L[i])
                if k: it.append(k[2])
                else: it[-1]+=' '+L[i].strip()
                i+=1
            o.append(f'<{tag}>'+''.join(f'<li>{inline(x)}</li>' for x in it)+f'</{tag}>'); continue
        p=[]
        while i<len(L) and L[i].strip() and not re.match(r'(\||#|- |\d+\. |!\[)',L[i]): p.append(re.sub(r'^>\s?','',L[i].strip())); i+=1
        if not p: p=[l]; i+=1
        o.append(f'<p>{inline(" ".join(p))}</p>')
    return ''.join(o)
def sections(t):
    p=re.split(r'^## (.+)$',t,flags=re.M); return [('Verdict',md(re.sub(r'^# .*$','',p[0],count=1,flags=re.M)))]+[(p[i],md(p[i+1])) for i in range(1,len(p),2)]
# ---------- catalysts
MON={m:i+1 for i,m in enumerate('jan feb mar apr may jun jul aug sep oct nov dec'.split())}
def when(s):
    """Latest plausible date of a free-text 'When' cell, or None when it gives no date."""
    x=re.sub(r'[*]','',s).lower(); best=None
    for m in re.finditer(r'(?:(\d{1,2}) )?(?:(late|early|mid)[- ]?)?(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?(?: (20\d\d))?',x):
        y=m[4] or (re.search(r'20\d\d',x[m.end():]) or [None])[0]
        if not y: continue
        mo=MON[m[3]]; d=int(m[1]) if m[1] and int(m[1])<32 else {'late':28,'early':8,'mid':15}.get(m[2],28)
        try: best=max(best or dt.date.min,dt.date(int(y),mo,min(d,28) if not m[1] else d))
        except ValueError: pass
    if best: return best
    m=re.search(r'(?:q([1-4])|([1-4])q)\s*(20\d\d)',x)
    if m: return dt.date(int(m[3]),3*int(m[1] or m[2]),28)
    m=re.search(r'(?:(1h|h1|first half|mid|early|spring)|(2h|h2|second half|late|summer))[- ]*(?:of )?(?:20)?(\d\d)\b',x)
    if m: return dt.date(2000+int(m[3]),6 if m[1] else 12,28)
    m=re.findall(r'20\d\d',x); return dt.date(int(m[-1]),12,28) if m else None
def events(t):
    s=(ROOT/f'companies/{t}/catalysts.md').read_text(); o=[]; intable=False
    for l in s.split('\n'):
        if re.match(r'\| *When',l): intable=True; continue
        if intable and not l.startswith('|'): break
        if intable and not re.match(r'\|[ :-]+\|',l):
            c=[x.strip() for x in l.strip().strip('|').split('|')]; d=when(c[0]); o.append(dict(when=re.sub(r'\*','',c[0]),what=re.sub(r'\*','',c[1]),good=c[2] if len(c)>2 else '',bad=c[3] if len(c)>3 else '',d=str(d) if d else None))
    return o,md(re.sub(r'^# .*$','',s,count=1,flags=re.M))
# ---------- one company
def newer_report(t,last):
    p=RAW/f'sub_{t}.json'
    if not U[t][1] or not p.exists():
        return 'A newer half-year report is probably out' if (dt.date.today()-dt.date.fromisoformat(last)).days>245 else None
    r=json.loads(p.read_text())['filings']['recent']
    for f,d,e in zip(r['form'],r['filingDate'],r['reportDate']):
        if f in ('10-Q','10-K','20-F','40-F') and e>last and (dt.date.fromisoformat(e)-dt.date.fromisoformat(last)).days>20: return f'{f} for the period to {e} was filed on {d}'
def sig(v): return float(f'{v:.6g}') if isinstance(v,(int,float)) else None
def company(t):
    c=ROOT/f'companies/{t}'; P=c/'data/processed'; R=json.loads((P/'results.json').read_text()); T=technicals.run(t,write=False); S=json.loads((c/'scorecard.json').read_text())
    bad=[k for k,v in S['ranks'].items() if not 1<=v['score']<=5]
    if bad: raise SystemExit(f'{t}: scores must run from 1 to 5: {bad}')
    k=usd(U[t][3]); z=R['zone']; p0=R['price']; fy=R['fyl']; f0=int(re.search(r'\d+',fy[0])[0])
    ha=R['hist']['A']; hq=R['hist']['Q']; ad=sorted(ha['Total revenue']); lab={d:f'FY{f0-len(ad)+i}' for i,d in enumerate(ad)}
    fin={'years':[lab[d] for d in ad]+fy,'na':len(ad),'q':sorted(hq.get('Total revenue',{}))[-8:],'m':{}}
    for key,name,h in MET:
        fin['m'][key]=dict(name=name,a=[sig(ha.get(h,{}).get(d)) for d in ad],f={n:[sig(R['rows'][n].get(key,{}).get(y)) for y in fy] for n in ('Bear','Base','Bull')},q=[sig(hq.get(h,{}).get(d)) for d in fin['q']])
    seg=[x[9:] for x in ha if x.startswith('Revenue: ')]; rk=list(R['rows']['Base']); i=rk.index('rev'); sk=rk[i-len(seg):i]
    if seg and all(x.startswith('rev_') for x in sk): fin['seg']=dict(names=seg,a=[[sig(ha['Revenue: '+s].get(d)) or 0 for d in ad] for s in seg],f={n:[[sig(R['rows'][n][q].get(y)) or 0 for y in fy] for q in sk] for n in ('Bear','Base','Bull')})
    memo=(P/'memo_filled.md').read_text(); ev,cat=events(t); last=max(hq['Total revenue']); note=c/'technicals_note.md'; V=R['V']
    title=re.match(r'# (.*)',memo)[1]; J=RULES['joint_ventures'].get(t)
    # sales of a plant the company part-owns never reach its own revenue line, so the growth test adds its share
    sales=lambda n,y:(R['rows'][n]['rev'].get(y) or 0)+(J['share']*(R['rows'][n][J['row']].get(y) or 0)/(k if J['usd'] else 1) if J else 0)
    yr=10 if t in RULES['no_product_yet']['tickers'] else 5
    # a revenue line that already counts the odds of failure is swapped for the company's own income if its drug is approved, as the other drug makers' lines show it
    A=RULES.get('income_if_approved',{}).get(t)
    if A and A['row'] in R['rows']['Bull']: end=lambda n:R['rows'][n][A['row']].get(fy[yr]) or 0
    else: end=lambda n:sales(n,fy[yr])
    st=lambda n:sales(n,fy[0])-((A or {}).get('one_time_usd_m') or 0)/k  # less old partner money booked in one go
    g=lambda n:(end(n)/st(n))**(1/yr)-1 if st(n)>0 else None
    inb=t in RULES['idea_in_bull']['tickers']; fr=None if inb else R.get('frontier')
    return dict(t=t,inBull=inb,half=half.chance(t,R,k),about=json.loads((c/'about.json').read_text()),strict=json.loads((c/'strict.json').read_text()) if (c/'strict.json').exists() else None,event=json.loads((c/'event.json').read_text()) if (c/'event.json').exists() else None,name=U[t][0],cur=U[t][3],fx=k,etf=U[t][4],line=re.sub(r'^.*?\): ','',title),size=S.get('size'),conf=S.get('confidence'),ranks={a:S['ranks'][a] for a in ('business','runway','balance')},valwhy=S['ranks']['valuation']['why'],
        modelDate=R['date'],p0=p0,shares=R['shares'],ev0=R['ev'],ttm=R['ttm'],last=last,x5=z['px5'][1],x10=z['px10'][1],y5=z['yrs'][1],zone={a:[sig(v) if not isinstance(v,str) else v for v in z[a]] for a in z if a not in ('signal','gap','px5','px10','yrs')},znote=R.get('zone_note'),
        val={a:{b:sig(V[a][b]) for b in V[a]} for a in ('prob','val','p5','irr5','irr10','dcf','pvexit') if a in V},rev=R['reverse'],comps=R['comps'],fr=dict(title=R.get('frontier_title'),**{a:sig(fr[a]) for a in fr}) if fr else None,
        growth={n:sig(g(n)) for n in ('Bear','Base','Bull')},checks=[R['checks_n'],R['checks_pass']],tech={a:T[a] for a in ('support','resistance','maxdd','vol60','vol252','atr_pct','adv20','beta_iwm')},technote=md(note.read_text()) if note.exists() else '',
        fin=fin,events=ev,cat=cat,memo=sections(memo),reviewed=(c/'review.md').exists(),review=md(re.sub(r'^# .*$','',(c/'review.md').read_text(),count=1,flags=re.M)) if (c/'review.md').exists() else '',newer=newer_report(t,last) or (None if .4<T['price']/p0<2.5 else 'The price is far from the one the model used, which can mean a share split'),px=T['price'],pxDate=T['date'])
# ---------- rules, score, signal (dashboard/index.html repeats score and signal so that live prices move them)
def score(d,p):
    w=RULES['weights']; q=RULES['price_score']; r=p/d['zone']['start'][2]; v=max(0,min(1,math.log(q['zero']/r)/math.log(q['zero']/q['full'])))
    x=[g['x'] for g in RULES['regions'] if d['cur'] in g['cur']]  # preference for where the share trades; it moves the rank, never the signal
    if len(x)!=1: raise SystemExit(f"{d['t']}: {d['cur']} must be in one region of dashboard_rules.json")
    return x[0]*100*(w['price']*v+sum(w[a]*(d['ranks'][a]['score']-1)/4 for a in ('runway','business','balance')))
def signal(d,p):
    s,m=d['zone']['start'],d['zone']['more']
    e=d['event']  # a dated event that could lift the start range to today's price also earns Watch, if it comes within three years (MODEL_GUIDE.md)
    if p>s[2]*RULES['watch_above']: return 'Watch' if e and p<=e['win'][1] and str(dt.date.today())<=e['by']<=str(dt.date.today()+dt.timedelta(days=1096)) else 'Too dear'
    if p>s[2]: return 'Watch'
    if not d['reviewed'] or d['newer']: return 'In range, check first'
    return 'Start buying' if p>s[0] else 'Buy more' if p>=m[0] else 'Below range, check first'
def broken(d,theme,was_off):
    L=RULES['limits']; o=[]; cap=d['px']*d['shares']*d['fx']; lim=L['max_cap_usd_m'] if was_off else L['remove_cap_usd_m']
    if not theme: o.append('It fits none of the frontier themes')
    if d['about']['country'] in ('United States', 'USA'): d['about']['country'] = 'US'
    if d['about']['country'] not in RULES['countries']['allowed']: o.append(f"Based in {d['about']['country']}, outside the countries you chose")
    nf=RULES['not_frontier'].get(d['t'])
    if nf: o.append(nf)
    elif not d['fr'] and not d['inBull']: o.append('I found no sourced case for something much bigger than my bull case')
    if cap>lim: o.append(f'Too large at ${cap/1000:.0f}B, over the ${lim/1000:.0f}B limit')
    if d['growth']['Bull'] is not None and d['growth']['Bull']<L['min_bull_growth']: o.append(f"Too slow: {d['growth']['Bull']:.1%} a year even in my bull case, under the {L['min_bull_growth']:.0%} floor")
    if (dt.date.today()-dt.date.fromisoformat(d['pxDate'])).days>L['max_price_age_days']: o.append(f"No price since {d['pxDate']}: it may be delisted or bought")
    if not d['checks'][1]: o.append('Its model fails a check')
    return o
def leaving(C):
    """Who gives up a place first when the list is full: never the original picks; names off the ranked list, dearest first, then the lowest ranked. A stock in a buying range keeps its place."""
    o=[d for d in C if d['keep'] is None and d['signal'] not in ('Start buying','Buy more','In range, check first','Below range, check first')]
    o.sort(key=lambda d:(0,-d['px']/d['zone']['start'][2]) if d['off'] else (1,d['score']))
    return [d['t'] for d in o[:10]]
def famous(done):
    """Well-known names with only a quick sum (screen/frontier/famous.csv), at the last close (famous_px.json). One leaves the table when it gets a full model."""
    f=ROOT/'screen/frontier/famous.csv'; q=ROOT/'screen/frontier/famous_px.json'; q=json.loads(q.read_text()) if q.exists() else {}; o=[]
    for r in csv.DictReader(f.open()) if f.exists() else []:
        t=r['symbol'].split('/')[-1].upper(); lo,hi,p,half=(float(r[k]) for k in('range_low','range_top','price','range_top_good_odds_halved')); x=q.get(t)
        if t in done: continue
        k=x['base']/p if x else 1; k=k if abs(k-1)>.2 else 1  # a big gap on the same day means the shares were split
        c,prev=(x['c'],x['prev']) if x else (p,p); lo,hi,half=(float(f'{v*k:.3g}') for v in(lo,hi,half))
        o.append(dict(t=t,name=r['name'],what=r['what_it_does'],cur=r['currency'],px=c,prev=prev,date=x['date'] if x else '2026-12-24',lo=lo,hi=hi,gap=round(c/hi-1,3),hard=round(c/half-1,3)))
    return dict(date='2026-12-24',last=max((r['date'] for r in o),default=''),rows=sorted(o,key=lambda x:x['gap']))
def main():
    OUT.mkdir(exist_ok=True); today=str(dt.date.today()); th={t:k for k,v in RULES['themes'].items() for t in v}
    old=list(csv.DictReader(HIST.open())) if HIST.exists() else []; prev={}; 
    for r in old:
        if r['date']<today: prev[r['ticker']]=r
    C=[]; pipe=[]; off=[]
    for t in U:
        c=ROOT/f'companies/{t}'
        if not c.exists() or t in RULES['manual'] and RULES['manual'][t].get('off'): continue
        miss=sorted({v for k,v in NEED.items() if not (c/k).exists()})
        if miss:
            px=RAW/f'px_{t}.json'; px=json.loads(px.read_text())['data'][0] if px.exists() else {}; pipe.append(dict(t=t,name=U[t][0],theme=th.get(t),px=px.get('c'),pxDate=px.get('t'),cur=U[t][3],state=RULES.get('waiting',{}).get(t) or 'Research done, model not started' if (c/'data/research.md').exists() and 'model' in miss else 'Research started' if 'model' in miss else 'Model and memo drafted, not finished' if (c/'memo.md').exists() else 'Model started')); continue
        d=company(t); d['theme']=th.get(t); d['off']=broken(d,d['theme'],prev.get(t,{}).get('status')=='off'); d['keep']=d['off'] if t in RULES['always']['tickers'] else None; d['off']=[] if d['keep'] is not None else d['off']; d['score']=round(score(d,d['px']),1); d['signal']=signal(d,d['px']); C.append(d)
    used=len(C)+len(pipe); cap=RULES['limits']['max_companies']
    if used>cap: raise SystemExit(f'{used} companies, over the limit of {cap}. Rotate {used-cap} out first: {leaving(C)}')
    on=sorted([d for d in C if not d['off']],key=lambda d:-d['score'])
    for i,d in enumerate(on): d['rank']=i+1; q=prev.get(d['t'],{}); d['was']=int(q['rank']) if q.get('rank') else None
    new=[dict(date=today,ticker=d['t'],status='off' if d['off'] else 'on',rank=d.get('rank',''),signal=d['signal'],score=d['score'],price=d['px']) for d in C]
    rows=[r for r in old if r['date']!=today]+new
    recent=set(sorted({r['date'] for r in rows})[-5:]); keep=[]; seen={}  # short file: first row, every change, and the last five days
    for r in rows:
        q=seen.get(r['ticker'])
        if not q or r['date'] in recent or (q['status'],q['signal'])!=(r['status'],r['signal']): keep.append(r)
        seen[r['ticker']]=r
    rows=keep
    with HIST.open('w',newline='') as f: w=csv.DictWriter(f,['date','ticker','status','rank','signal','score','price']); w.writeheader(); w.writerows(rows)
    log=[]; last={}
    for r in rows:
        q=last.get(r['ticker'])
        if q and q['status']!=r['status']: log.append((r['date'],r['ticker'],'Left the list' if r['status']=='off' else 'Back on the list'))
        elif q and q['signal']!=r['signal']: log.append((r['date'],r['ticker'],f"{q['signal']} to {r['signal']}"))
        elif not q and r['date']>rows[0]['date']: log.append((r['date'],r['ticker'],'Added'))
        last[r['ticker']]=r
    gone=[dict(t=t,name=m['name'],why=m['off'],date=m.get('date')) for t,m in RULES['manual'].items() if m.get('off')]
    ids={d['t'] for d in on}; risk=[{**r,'H':[t for t in r['H'] if t in ids],'M':[t for t in r['M'] if t in ids]} for r in json.loads((ROOT/'shared/risk_map.json').read_text())]; risk=[r for r in risk if r['H'] or r['M']]
    meta=dict(money=MONEY,built=dt.datetime.now(dt.UTC).strftime('%Y-%m-%dT%H:%MZ'),rules={k:RULES[k] for k in ('limits','weights','price_score','watch_above','regions')},themes=[k for k,v in RULES['themes'].items() if v],pipe=pipe,gone=gone,places=dict(used=used,cap=cap,modeled=len(C),out=leaving(C)),risk=risk,famous=famous({d['t'] for d in C}|set(RULES.get('waiting',{}))),order=json.loads((ROOT/'shared/buy_order.json').read_text()) if (ROOT/'shared/buy_order.json').exists() else None,log=log[::-1][:30])
    dump=lambda o:json.dumps(o,separators=(',',':'),default=str).replace('<','\\u003c')
    (OUT/'data.js').write_text('window.META='+dump(meta)+';\nwindow.STOCKS=[\n'+',\n'.join(dump(d) for d in on+[d for d in C if d['off']])+'\n];\n')
    L=['window.PX={']
    for t in [d['t'] for d in C]+sorted({d['etf'] for d in C}|{'IWM'}):
        x=technicals.frame(t); x=x[:technicals.cutoff(t)]; L.append(f'"{t}":{{"d":'+dump([str(i.date()) for i in x.index])+',\n"c":'+dump([sig(v) for v in x.c])+(',\n"v":'+dump([round(v/1e3) for v in x.v]) if t in U else '')+'},')
    (OUT/'prices.js').write_text('\n'.join(L)+'\n};\n')
    for d in on: print(d['rank'],d['t'],d['score'],d['signal'],round(d['px'],2),d['newer'] or '', 'reviewed' if d['reviewed'] else 'draft')
    for d in C:
        if d['off']: print('off',d['t'],'; '.join(d['off']))
    print('pipeline',[p['t']+': '+p['state'] for p in pipe]); return C
if __name__=='__main__': main()
