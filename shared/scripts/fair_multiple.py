"""What past companies sold for in enterprise value over last-12-month sales. Version 2: one formula in place of the first table.
Use: python3 shared/scripts/fair_multiple.py GROWTH_Y5 GROWTH_Y6 GROSS_MARGIN OPERATING_MARGIN     (fractions: 0.12 = 12%)
  GROWTH_Y5 = sales growth of year five, GROWTH_Y6 = of the year after (your own forecast for that case).
  Optional fifth input: the industry ratio (0.5 = peers sell at half of the formula). It counts to the power 1/3, held to 0.5 to 2.
     python3 shared/scripts/fair_multiple.py peers FILE.csv     prints that ratio from peers today. Columns: name, EV/sales, growth this year, growth next year, gross margin, operating margin.
     Needs five or more other companies of the same industry, listed before you see their ratios; leave the company itself out.
  OPERATING_MARGIN = operating income over sales in year five, after stock pay and after depreciation.
By hand: start at 1.55. Growth = a third of year five plus two thirds of year six: x1.27 for each 10 points. Gross margin above 20%: x1.16 for each 10 points.
  Operating margin above zero: x1.09 for each 5 points.
Edges: each growth counts from -20% to +60%, gross margin from 20% to 70%, operating margin from 0% to 30% (a loss counts as zero). The middle is capped at 12.
Bear case: 0.8 times the middle at the bear's own inputs; 0.5 times if the company loses money today on sales under $100M.
Not for drug companies. Fitted on 1,864 past prices of 336 US companies outside drugs, March 2013 to 2025, sales over $20M, survivors on the day. It explains about a third of the spread.
Evidence: screen/frontier/multiples.md, section 8."""
import csv,math,statistics,sys
START,G,GM,OM,CAP=1.55,2.4,1.5,1.75,12.0
clip=lambda v,a,b:min(b,max(a,v))
WEIGHT,MIN_PEERS=1/3,5
def look(g5,g6,gm,om,ratio=1.0):
    """returns lower quartile, middle, upper quartile, average, and the two bear multiples"""
    g=(clip(g5,-.2,.6)+2*clip(g6,-.2,.6))/3
    if ratio<=0: raise ValueError('the industry ratio must be above zero')
    m=min(CAP,START*math.exp(G*g+GM*(clip(gm,.2,.7)-.2)+OM*clip(om,0,.3)))*clip(ratio,.5,2)**WEIGHT
    m=min(CAP,m)
    lo,hi,av=(.73,1.40,1.16) if om>=.05 else (.61,1.63,1.44)
    return dict(low=lo*m,middle=m,high=hi*m,average=av*m,bear=.8*m,bear_small=.5*m)
def peers(path):
    """returns the middle ratio of actual EV/sales to the formula, and the list of (name, ratio). First row may be a header."""
    o=[]
    for i,x in enumerate(csv.reader(open(path,newline=''))):
        if not any(c.strip() for c in x): continue
        try: v=[float(c) for c in x[1:6]]
        except ValueError:
            if i==0: continue
            raise SystemExit(f'Row {i+1} of {path} has a value that is not a number: {x}')
        if len(v)<5: raise SystemExit(f'Row {i+1} of {path} needs six columns: {x}')
        if any(abs(a)>3 for a in v[1:]): raise SystemExit(f'Row {i+1} of {path}: use fractions, 0.12 for 12%')
        o.append((x[0],min(40,max(.2,v[0]))/look(*v[1:])['middle']))
    if not o: raise SystemExit(f'No peers in {path}')
    return statistics.median(a[1] for a in o),o
if __name__=='__main__':
    if len(sys.argv)==3 and sys.argv[1]=='peers':
        q,o=peers(sys.argv[2])
        for a,b in sorted(o,key=lambda a:a[1]): print(f'{a}: {b:.2f}')
        print(f'{len(o)} peers, middle ratio {q:.2f}, so multiply the formula by {clip(q,.5,2)**WEIGHT:.2f}' if len(o)>=MIN_PEERS else f'{len(o)} peers, middle ratio {q:.2f}: too few, needs {MIN_PEERS}. Do not adjust.')
        sys.exit()
    if len(sys.argv) not in(5,6): sys.exit(__doc__)
    a=[float(x) for x in sys.argv[1:]]
    if any(abs(x)>3 for x in a[:4]): print('Check the inputs: use fractions, 0.12 for 12%.')
    r=look(*a); n=[]
    if not(-.2<=a[0]<=.6 and -.2<=a[1]<=.6): n.append('growth held at the edge')
    if not .2<=a[2]<=.7: n.append('gross margin held at the edge')
    if a[3]<0: n.append('loss counted as a zero margin')
    if a[3]>.3: n.append('operating margin held at 30%')
    if len(a)==5: n.append(f'includes the industry ratio {a[4]:.2f}, times {clip(a[4],.5,2)**WEIGHT:.2f}')
    if r['middle']>=CAP: n.append('capped at 12')
    print(f"lower quartile {r['low']:.1f}, middle {r['middle']:.1f}, upper quartile {r['high']:.1f}, average {r['average']:.1f} | if these are bear inputs: {r['bear']:.1f}, or {r['bear_small']:.1f} for a company that loses money today on sales under $100M"+(' | '+', '.join(n) if n else ''))
