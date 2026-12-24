"""Frontier screen: no revenue test. Downloads the overview page of every $150M-$25B name, tags its business description by theme.
Usage: python screen_frontier.py [fetch]. Output: screen/frontier_tagged.csv"""
import csv, sys, re, subprocess, time, html
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
R=Path(__file__).resolve().parents[2]/'screen'; D=R/'raw/stats'; D.mkdir(parents=True,exist_ok=True)
THEME={
 'quantum':r'quantum (comput|process|annealing|sensing|network|system|inertial|technolog)|qubit',
 'fusion and new nuclear':r'fusion (energy|power)|small modular|microreactor|micro-reactor|advanced (nuclear|reactor|fission)|fast reactor|nuclear fuel|HALEU|laser enrichment|radioisotope power',
 'space':r'satellite|spacecraft|space station|lunar|launch vehicle|launch service|\borbit|in-space|space infrastructure|space-based|space exploration|space system',
 'robots and autonomy':r'humanoid|robotic|robots\b|autonomous (vehicle|driving|truck|system|robot|delivery|drone|aerial|vessel|flight|mobile)|lidar|self-driving',
 'flying taxis, hypersonics, new propulsion':r'eVTOL|electric vertical|urban air mobility|advanced air mobility|hypersonic|supersonic|air taxi|electric aircraft|hybrid-electric',
 'lasers and drones':r'directed energy|high-energy laser|high energy laser|unmanned|drone|counter-UAS|swarm',
 'gene editing and genetic medicine':r'gene[- ]edit|genome edit|base edit|prime edit|CRISPR|gene therap|genetic medicine|in vivo CAR|RNA edit|epigenetic edit|epigenom',
 'brain and body interfaces':r'brain[- ]computer|neural interface|neurostimul|neuromodul|exoskeleton|bionic|implantable',
 'AI-designed biology':r'(artificial intelligence|machine learning|\bAI\b|computational)[^.]{0,120}(drug|protein|antibod|biolog|molecul)|(drug|protein|antibod|biolog|molecul)[^.]{0,120}(artificial intelligence|machine learning|\bAI\b)|synthetic biology|bioengineer|synthetic DNA|genetically engineered pig|xenotransplant',
 'longevity and regeneration':r'longevity|\baging\b|age-related (disease|decline)|regenerative|cell reprogram|senolytic|cryo-?preserv|bioprint|tissue engineer|lab-grown',
 'new computing':r'photonic|optical (comput|interconnect)|neuromorphic|silicon photonics|augmented reality|spatial computing|smart glasses|holograph|metamaterial|superconduct',
 'new energy storage':r'solid[- ]state (battery|lithium)|silicon anode|lithium-metal|long[- ]duration energy|enhanced geothermal|wireless power|space solar'}
def rows(): return [r for r in csv.DictReader(open(R/'universe.csv')) if 150<=float(r['market_cap_musd'] or 0)<=25000 and r['industry']!='shell-companies']
def dl(r):
    f=D/f"overview_{r['ticker']}.html"
    if f.exists() and f.stat().st_size>20000: return None
    x=subprocess.run(['curl','-sS','-A','ResearchClient/1.0','--max-time','40','-o',str(f),'-w','%{http_code}',f"https://stockanalysis.com/stocks/{r['ticker'].lower()}/"],capture_output=True,text=True).stdout
    time.sleep(.3); return None if x=='200' else (r['ticker'],x)
def main():
    rs=rows()
    if 'fetch' in sys.argv:
        with ThreadPoolExecutor(3) as p: bad=[b for b in p.map(dl,rs) if b]
        print(len(rs),'names, failed',bad)
    out=[]
    for r in rs:
        f=D/f"overview_{r['ticker']}.html"
        if not f.exists(): continue
        s=f.read_text(errors='replace'); m=re.search(r'>About [^<]{1,12}</h2>.*?<p>(.*?)</p>',s,re.S)
        if not m: continue
        t=html.unescape(re.sub('<.*?>','',m[1])); y=re.search(r'Founded.{0,120}?((?:18|19|20)\d\d)',re.sub('<.*?>',' ',s),re.S); ipo=re.search(r'IPO Date.{0,160}?((?:19|20)\d\d)',re.sub('<.*?>',' ',s),re.S)
        tags=[k for k,p in THEME.items() if re.search(p,t,re.I)]
        if tags: out.append([r['ticker'],r['name'],r['industry'],r['market_cap_musd'],r['revenue_ttm_musd'],y[1] if y else '',ipo[1] if ipo else '','; '.join(tags),t])
    with open(R/'frontier_tagged.csv','w',newline='') as h: w=csv.writer(h); w.writerow('ticker,name,industry,market_cap_musd,revenue_ttm_musd,founded,ipo,themes,description'.split(',')); w.writerows(out)
    print(len(rs),'in size range,',len(out),'tagged')
if __name__=='__main__': main()
