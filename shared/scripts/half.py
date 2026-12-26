"""Chance that a stock loses half of its value in five years. The same sum for every company.
Run: python3 shared/scripts/half.py [TICKER ...]
It is the middle of two readings, rounded to 5%:
  own     my three cases, each with the spread that past companies showed around the price their sales, share count and starting multiple pointed to
          (725 past cases outside drugs, 2012 to 2021 starts). A case that ends at today's price still lost half 12% of the time for an earner, 21% for a loss-maker.
  record  how many past companies of the same kind lost half: 3,404 cases, screen/frontier/calibration.md. Drug companies use their own row.
  recent  a profit last year but a loss in either of the two years before. Of 159 such past cases outside drugs 15% lost half, against 11% of 287 steady earners (equal weight
          per start year; both halves of the period agree, but the gap could be anywhere from -1 to +11 points). So it gets its own record row, and its cases sit midway between the two tables.
"""
import json,math,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
X=[.1,.17,.25,.33,.42,.5,.56,.62,.71,.83,1,1.25,1.67,2.5,4,7]   # price after five years / price today
TAB={'earner':[1,.99,.94,.84,.64,.5,.4,.32,.26,.17,.12,.04,.02,.01,0,0],'loser':[.99,.92,.84,.73,.62,.5,.44,.38,.33,.28,.21,.16,.12,.08,.06,.03]}
RECORD={'drug developer that loses money':.52,'drug company that earns money':.24,'earns money':.10,'earns money, but lost money within the last three years':.15,'loses money, sales of $100M or more':.21,'loses money, sales under $100M':.52,'sells above 20 times sales':.64}
NOT_DRUG={'TWST','CAI','XVIVO','TMDX','KURN','BLLN','7777','CDXS','237690'}   # in the biology theme, but they sell products or tests
GRANTS={'464A','KROS'}   # shows a profit only because of public grants (464A) or a one-time licence payment (KROS), so it counts as losing money
CAPITALIZES={'XVIVO'}   # a profit only because development cost goes on the balance sheet; with it expensed, as in the US accounts behind the record, it shows a small loss. Its sales are 8% under the $100M line, and the loss is small, so it takes the row above that line
def lost(x,kind):
    if kind=='recent': return (lost(x,'earner')+lost(x,'loser'))/2
    if x<=X[0]: return TAB[kind][0]
    if x>=X[-1]: return TAB[kind][-1]
    i=next(i for i in range(1,len(X)) if x<=X[i]); w=math.log(x/X[i-1])/math.log(X[i]/X[i-1])
    return TAB[kind][i-1]*(1-w)+TAB[kind][i]*w
def rate(t):
    sys.path.insert(0,str(ROOT/'shared/scripts'))
    from universe import U; import market
    return market.usd(U[t][3])
def chance(t,R,usd=None):
    """R: results.json as a dict; usd: dollars for one unit of the model's currency"""
    usd=usd or rate(t)
    rules=json.loads((ROOT/'shared/dashboard_rules.json').read_text()); V=R['V']; p=R['price']
    ni=next((v for k,v in R['hist']['A'].items() if k.lower().startswith('net income') or k.lower().startswith('net loss')),{}); ni=[ni[k] for k in sorted(ni) if ni[k] is not None]
    earns=bool(ni) and ni[-1]>0 and t not in GRANTS|CAPITALIZES; recent=earns and any(v<=0 for v in ni[-3:-1]); s=R['ttm'] or 0; drug=t in rules['themes']['Gene editing and biology'] and t not in NOT_DRUG
    kind=('drug company that earns money' if earns else 'drug developer that loses money') if drug else 'sells above 20 times sales' if s<=0 or R['ev']/s>20 else ('earns money, but lost money within the last three years' if recent else 'earns money') if earns else 'loses money, sales of $100M or more' if s*usd>=100 or t in CAPITALIZES else 'loses money, sales under $100M'
    own=sum(V['prob'][c]*lost(max(.001,V['p5'][c]/p),'recent' if recent and not drug else 'earner' if earns else 'loser') for c in('Bear','Base','Bull'))
    return dict(chance=max(.05,round((own+RECORD[kind])/2*20)/20),own=round(own,3),record=RECORD[kind],kind=kind)
def text(t,R,usd=None):
    c=chance(t,R,usd); return f"The chance of losing half your money in five years is about {c['chance']:.0%}: {c['own']:.0%} from my own three cases, {c['record']:.0%} from past companies of its kind ({c['kind']})."
if __name__=='__main__':
    for t in sys.argv[1:] or sorted(a.name for a in (ROOT/'companies').iterdir() if (a/'data/processed/results.json').exists()):
        R=json.loads((ROOT/f'companies/{t}/data/processed/results.json').read_text()); c=chance(t,R); print(f"{t:7} {c['chance']:.0%}  own {c['own']:.0%}  record {c['record']:.0%}  {c['kind']}  |  model says {R['verdict'] if isinstance(R['verdict'],str) else R['verdict']}"[:190])
