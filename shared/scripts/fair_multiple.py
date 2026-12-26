"""What past companies sold for in enterprise value over last-12-month sales. Version 2: one formula in place of the first table.
Use: python3 shared/scripts/fair_multiple.py GROWTH_Y5 GROWTH_Y6 GROSS_MARGIN OPERATING_MARGIN     (fractions: 0.12 = 12%)
  GROWTH_Y5 = sales growth of year five, GROWTH_Y6 = of the year after (your own forecast for that case).
  OPERATING_MARGIN = operating income over sales in year five, after stock pay and after depreciation.
By hand: start at 1.55. Growth = a third of year five plus two thirds of year six: x1.27 for each 10 points. Gross margin above 20%: x1.16 for each 10 points.
  Operating margin above zero: x1.09 for each 5 points.
Edges: each growth counts from -20% to +60%, gross margin from 20% to 70%, operating margin from 0% to 30% (a loss counts as zero). The middle is capped at 12.
Bear case: 0.8 times the middle at the bear's own inputs; 0.5 times if the company loses money today on sales under $100M.
Not for drug companies. Fitted on 1,864 past prices of 336 US companies outside drugs, March 2013 to 2025, sales over $20M, survivors on the day. It explains about a third of the spread.
Evidence: screen/frontier/multiples.md, section 8."""
import math,sys
START,G,GM,OM,CAP=1.55,2.4,1.5,1.75,12.0
clip=lambda v,a,b:min(b,max(a,v))
def look(g5,g6,gm,om):
    """returns lower quartile, middle, upper quartile, average, and the two bear multiples"""
    g=(clip(g5,-.2,.6)+2*clip(g6,-.2,.6))/3
    m=min(CAP,START*math.exp(G*g+GM*(clip(gm,.2,.7)-.2)+OM*clip(om,0,.3)))
    lo,hi,av=(.73,1.40,1.16) if om>=.05 else (.61,1.63,1.44)
    return dict(low=lo*m,middle=m,high=hi*m,average=av*m,bear=.8*m,bear_small=.5*m)
if __name__=='__main__':
    if len(sys.argv)!=5: sys.exit(__doc__)
    a=[float(x) for x in sys.argv[1:]]
    if any(abs(x)>3 for x in a): print('Check the inputs: use fractions, 0.12 for 12%.')
    r=look(*a); n=[]
    if not(-.2<=a[0]<=.6 and -.2<=a[1]<=.6): n.append('growth held at the edge')
    if not .2<=a[2]<=.7: n.append('gross margin held at the edge')
    if a[3]<0: n.append('loss counted as a zero margin')
    if a[3]>.3: n.append('operating margin held at 30%')
    if r['middle']>=CAP: n.append('capped at 12')
    print(f"lower quartile {r['low']:.1f}, middle {r['middle']:.1f}, upper quartile {r['high']:.1f}, average {r['average']:.1f} | if these are bear inputs: {r['bear']:.1f}, or {r['bear_small']:.1f} for a company that loses money today on sales under $100M"+(' | '+', '.join(n) if n else ''))
