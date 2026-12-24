"""Read processed market data: last price, stats, peer table."""
import json, re, html, csv
from universe import *
def prices(t):
    d = json.loads((RAW/f'px_{t}.json').read_text())['data']; d.sort(key=lambda r: r['t']); return d
def last(t, cutoff=None):
    d = [r for r in prices(t) if not cutoff or r['t']<=cutoff]; return d[-1]['t'], d[-1]['c']
def cutoff(t):
    """Last completed session: drop today's row if the file was fetched before the close (21:00 UTC US, 06:00 ASX, 07:00 Tokyo and Seoul, 17:00 Europe)."""
    import datetime as dt
    m=dt.datetime.fromtimestamp((RAW/f'px_{t}.json').stat().st_mtime,dt.UTC); x=U.get(t,('','','s/'))[2].upper(); close=21 if x[0] in 'SE' else {'ASX':6,'TYO':7,'KRX':7,'KOSDAQ':7}.get(x[2:].split('-')[0],17)
    log=[l.split(',') for l in (RAW/'fetch_log.csv').read_text().splitlines() if l.startswith(f'px_{t}.json')]
    if log: m=dt.datetime.fromisoformat(log[-1][2].replace('Z','+00:00'))
    return str(m.date() if m.hour>=close else m.date()-dt.timedelta(1))
def usd(cur):
    """US dollars for one unit of a currency"""
    if cur=='USD': return 1.0
    if cur=='AUD': return float((RAW/'rba_fx.csv').read_text(errors='replace').strip().splitlines()[-1].split(',')[1])
    r=dict(re.findall(r"currency='([A-Z]{3})' rate='([\d.]+)'",(RAW/'ecb_fx.xml').read_text())); return float(r['USD'])/(1 if cur=='EUR' else float(r[cur]))
def close(t):
    """(date, price) of the last completed session"""
    return last(t,cutoff(t))
def text(name):
    b = (RAW/name).read_text(errors='replace')
    return re.sub(r'\s+',' ',html.unescape(re.sub(r'<script.*?</script>|<style.*?</style>|<[^>]+>',' ',b,flags=re.S)))
def num(s):
    s=s.replace('$','').replace(',','').strip(); s=re.sub(r'^(-?)[A-Z]{3}\s*',r'\1',s); m=re.match(r'(-?[\d.]+)([BMTK%]?)',s)
    return None if not m else float(m[1])*{'B':1e3,'M':1,'T':1e6,'K':1e-3,'%':.01,'':1}[m[2]]
FIELDS={'mktcap':'Market Cap','ev':'Enterprise Value','ev_sales':'EV / Sales','ev_ebitda':'EV / EBITDA','rev':'Revenue','gp':'Gross Profit','ebitda':'EBITDA',
 'beta':r'Beta \(5Y\)','short_float':'Short % of Float','fwd_ps':'Forward PS','gm':'Gross Margin'}
def stats(t, f=None):
    x=text(f or f'stats_{t}.html'); i=x.find('Total Valuation'); x=x[i:]; o={}; j=x.find('Income Statement'); inc=x[j:]
    for k,l in FIELDS.items():
        m=re.search(l+r' (-?\$?[\d.,]+[BMTK%]?|-\$[\d.,]+[BMTK]?|n/a)',x); o[k]=num(m[1].replace('-$','-')) if m and m[1]!='n/a' else None
    for k,l in (('rev','Revenue'),('gp','Gross Profit'),('ebitda','EBITDA')):  # take these from the income statement block, not the ratio block
        m=re.search(l+r' (-?\$?[\d.,]+[BMT]|-\$[\d.,]+[BMT])',inc); o[k]=num(m[1].replace('-$','-')) if m else None
    p=RAW/f'overview_{t}.html'
    if p.exists():
        y=text(p.name); g=re.search(r'Revenue \(ttm\) [\d.,]+[BMT] ([+-][\d.,]+%)',y); o['growth']=num(g[1].lstrip('+').replace(',','')) if g else None
    return o
def peers(ts):
    """Rows for the Comps tab: name, ticker, EV, revenue, gross profit, EBITDA, growth, source"""
    out=[]
    for t in ts:
        try: s=stats(t)
        except FileNotFoundError: continue
        if not s['ev'] or not s['rev']: continue
        out.append((PEERS.get(t) or U[t][0],t,s['ev'],s['rev'],s['gp'],s['ebitda'],s.get('growth'),f'StockAnalysis statistics page, stats_{t}.html'))
    return out
if __name__=='__main__':
    for t in U: print(t,close(t),stats(t))
