"""What past companies sold for, by growth and gross margin.
Use: python3 shared/scripts/fair_multiple.py GROWTH GROSS_MARGIN y|n     (year five: sales growth of that year, gross margin, making money or not)
Reads the table of screen/frontier/multiples.csv (see multiples.md). Not for drug companies. Falls back to the cell without the profit split when it has under 23 rows."""
import csv,sys,pathlib
ROOT=pathlib.Path(__file__).resolve().parents[2]
def look(g,gm,money):
    G='under 0' if g<0 else '0-10%' if g<.1 else '10-20%' if g<.2 else '20-35%' if g<.35 else '35-60%' if g<.6 else 'over 60%'
    M='under 35%' if gm<.35 else '35-60%' if gm<.6 else 'over 60%'; best=None
    for r in csv.DictReader(open(ROOT/'screen/frontier/multiples.csv')):
        if (r['part'],r['field'],r['years'],r['measure'],r['growth_measure'],r['growth_band'],r['gross_margin_band'],r['size_band'])!=('table','other','all 2013-2026','EV/sales','year just ended',G,M,''): continue
        n=int(r['rows']); mm=r['making_money'].lower()
        if mm=='' and best is None: best=r
        if mm and mm.startswith('y' if money else 'n') and n>=23: return r,G,M
    return best,G,M
if __name__=='__main__':
    r,G,M=look(float(sys.argv[1]),float(sys.argv[2]),sys.argv[3].startswith('y'))
    print(f"growth {G}, gross margin {M}, profit split: {r['making_money'] or 'both'} | lower quartile {r['lower_quartile']}, middle {r['middle']}, upper quartile {r['upper_quartile']}, average {r['average_capped']} | {r['rows']} rows, {r['companies']} companies")
