"""Score the stocks already on the dashboard with the region search's method (screen/REGION_BRIEF.md), so new names can be compared with them.
Sales in success are each model's own 'If the future arrives' figure. Everything else follows the brief. Usage: python3 screen/calibrate.py"""
import json
from pathlib import Path
s=(Path(__file__).resolve().parents[1]/'dashboard/data.js').read_text(); S=json.loads(s[s.index('window.STOCKS=')+14:].strip().rstrip(';'))
M25={'CAI','BEAM','NTLA','CRSP','PL'}; M20={'LASR','LPTH','TWST','QNT','INFQ','EOS'}   # drugs, tests and data 25%; equipment 20%; launch, energy, materials, services 15%
rows=[]
for d in S:
    if d['off']: continue
    mg=.25 if d['t'] in M25 else .20 if d['t'] in M20 else .15; a=[x for x in d['fin']['m']['sh']['a'] if x]
    g=min(.10,max(.03,(a[-1]/a[0])**(1/(len(a)-1))-1)) if len(a)>1 else .10
    nc=d['p0']*d['shares']-d['ev0']; fail=max(0,nc/d['shares']/2); yrs=d['fr']['yr'] or 10
    win=(d['fr']['rev']*mg*.75*20-d['fr']['nc']*0)/(d['shares']*(1+g)**10)/1.12**10; need=(d['px']-fail)/(win-fail) if win>fail else 9
    rows.append((need,d['t'],d['cur'],d['px'],d['fr']['rev'],mg,g,win,fail,d['fr']['me'],yrs,d['signal']))
print('| Stock | Signal | Success sales, m | Share growth | Success today | Odds needed | My big-idea odds |\n|---|---|---|---|---|---|---|')
for n,t,c,p,r,mg,g,w,f,me,y,sg in sorted(rows): print(f"| {t} | {sg} | {c} {r:,.0f} at {mg:.0%}, {y:.0f}y | {g:.0%} | {w:,.2f} | {'Over 100%' if n>1 or n<0 else f'{n:.0%}'} | {me:.1%} |")
