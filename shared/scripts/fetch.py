"""Download raw data. Usage: python fetch.py [prices] [sec] [macro] [TICKER ...]  (no args = everything)
Raw responses are stored untouched in shared/data/raw with a fetch log (source, UTC time)."""
import sys, json, re, html, datetime as dt, urllib.request, time
from concurrent.futures import ThreadPoolExecutor
from universe import *
LOG = RAW/'fetch_log.csv'
def get(url, tries=3):
    for i in range(tries):
        try: return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30).read()
        except Exception as e:
            err = e; time.sleep(2*(i+1))
    raise RuntimeError(f'{url}: {err}')
def save(job):
    name, url = job
    try:
        b = get(url); (RAW/name).write_bytes(b)
        return f"{name},{url},{dt.datetime.now(dt.UTC):%Y-%m-%dT%H:%M:%SZ},ok,{len(b)}"
    except Exception as e: return f"{name},{url},{dt.datetime.now(dt.UTC):%Y-%m-%dT%H:%M:%SZ},FAILED {str(e)[:80]},0"
def famous():
    """Two last closes of the names with only a quick sum, so the dashboard table moves. 'base' is the close on the day the sum was made, on today's share count: if it moved, shares were split."""
    import csv; f=ROOT/'screen/frontier/famous.csv'; out=ROOT/'screen/frontier/famous_px.json'; old=json.loads(out.read_text()) if out.exists() else {}
    def one(r):
        m,t=r['symbol'].split('/'); y=dt.datetime.strptime(r['price_date'],'%b %d, %Y').date().isoformat()
        try:
            d=json.loads(get(f"https://stockanalysis.com/api/symbol/{'s/'+t if m=='us' else 'a/'+m.upper()+'-'+t}/history?range=5Y&period=Daily"))['data']
            return t.upper(),dict(date=d[0]['t'],c=d[0]['c'],prev=d[1]['c'],base=next(x['c'] for x in d if x['t']<=y))
        except Exception as e: print('FAILED famous',t,str(e)[:80]); return t.upper(),old.get(t.upper())
    with ThreadPoolExecutor(6) as p: o=dict(p.map(one,csv.DictReader(f.open())))
    out.write_text(json.dumps({k:v for k,v in o.items() if v},indent=0)+'\n')
def main(a):
    kinds = [x for x in a if x in ('prices','sec','macro','daily')] or ['prices','sec','macro']
    tk = [x for x in a if x in U] or list(U)
    jobs = []
    if 'prices' in kinds:
        for t in tk:
            s = U[t][2]; page = 'stocks/'+t.lower() if s[0]=='s' else 'quote/'+U[t][2][2:].split('-',1)[0].lower()+'/'+U[t][2].split('-',1)[1]
            jobs += [(f'px_{t}.json', f'https://stockanalysis.com/api/symbol/{s}/history?range=5Y&period=Daily'),
                     (f'stats_{t}.html', f'https://stockanalysis.com/{page}/statistics/'),
                     (f'consensus_{t}.html', f'https://stockanalysis.com/{page}/forecast/'), (f'overview_{t}.html', f'https://stockanalysis.com/{page}/')]
        if tk==list(U) or 'peers' in a:
            for t in PEERS: jobs += [(f'stats_{t}.html', f'https://stockanalysis.com/stocks/{t.lower()}/statistics/'), (f'overview_{t}.html', f'https://stockanalysis.com/stocks/{t.lower()}/')]
        jobs += [(f'px_{i}.json', f'https://stockanalysis.com/api/symbol/{s}/history?range=5Y&period=Daily') for i,s in INDEX.items()]
    if 'daily' in kinds:  # small daily set for the dashboard: prices, list of filings, Australian dollar
        jobs += [(f'px_{t}.json', f'https://stockanalysis.com/api/symbol/{U[t][2]}/history?range=5Y&period=Daily') for t in tk]+[(f'px_{i}.json', f'https://stockanalysis.com/api/symbol/{s}/history?range=5Y&period=Daily') for i,s in INDEX.items()]
        jobs += [(f'sub_{t}.json', f'https://data.sec.gov/submissions/CIK{U[t][1]:010d}.json') for t in tk if U[t][1]]+[('rba_fx.csv', 'https://www.rba.gov.au/statistics/tables/csv/f11.1-data.csv'), ('ecb_fx.xml', 'https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml')]
    if 'sec' in kinds:
        for t in tk + (list(EXTRA_CIK) if tk==list(U) else []):
            c = U[t][1] if t in U else EXTRA_CIK[t]
            if c: jobs += [(f'facts_{t}.json', f'https://data.sec.gov/api/xbrl/companyfacts/CIK{c:010d}.json'),
                           (f'sub_{t}.json', f'https://data.sec.gov/submissions/CIK{c:010d}.json')]
    if 'macro' in kinds:
        y = dt.date.today().year
        jobs += [('ust_curve.csv', f'https://home.treasury.gov/resource-center/data-chart-center/interest-rates/daily-treasury-rates.csv/{y}/all?type=daily_treasury_yield_curve&field_tdr_date_value={y}&_format=csv'),
                 ('boc_fx.json', 'https://www.bankofcanada.ca/valet/observations/FXUSDCAD/json?recent=5'),
                 ('rba_fx.csv', 'https://www.rba.gov.au/statistics/tables/csv/f11.1-data.csv'), ('ecb_fx.xml', 'https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml')]
    with ThreadPoolExecutor(6) as p: rows = list(p.map(save, jobs))
    new = not LOG.exists()
    with LOG.open('a') as f:
        if new: f.write('file,url,fetched_utc,status,bytes\n')
        f.write('\n'.join(rows)+'\n')
    bad = [r for r in rows if 'FAILED' in r]; print(len(rows),'files,',len(bad),'failed'); print('\n'.join(bad)); return bad
if __name__ == '__main__':
    A = sys.argv[1:]; bad = [x for x in A if x not in ('prices','sec','macro','daily','peers','all') and x not in U]
    if not A or bad: sys.exit(f'Unknown: {bad}. Use: fetch.py [all | daily | prices | sec | macro | peers] [TICKER ...]')  # a typo must not refresh everything
    main([x for x in A if x != 'all'])
