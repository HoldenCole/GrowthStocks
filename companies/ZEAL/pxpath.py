"""Writes data/processed/pxpath.json: value today, year-5 price and year-10 price of each case over today's price. Run after a build, then build again, until nothing moves."""
import json
from pathlib import Path
P = Path(__file__).parent/'data/processed'; r = json.loads((P/'results.json').read_text()); V = r['V']
(P/'pxpath.json').write_text(json.dumps({c: [round(1.0, 4), round(V['p5'][c]/r['price'], 4), round(V['p10'][c]/r['price'], 4)] for c in ('Bear', 'Base', 'Bull')})); print((P/'pxpath.json').read_text())
