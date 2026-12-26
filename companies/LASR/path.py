"""Solves the price of new shares in each case and writes data/processed/share_price.json, which model.py reads. Rule: shared/MODEL_GUIDE.md, point 6.
Stock pay goes out at the market path, with no discount: staff get shares at the market price of the day. The path runs in even yearly steps from today's price to the case's own 2031 price, then to its 2036 price.
The shares sold in 2028 to 2031 only match the record of share growth, so they go at the lower of that path and the case's own worth, which grows from the value today to the same 2031 and 2036 prices. Their dollars stay as typed in model.py.
The engine has one price a year, so each year gets the average, weighted by shares. Run it after any change to inputs, then rebuild LASR."""
import json, sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R/'shared/strict')]
from evaluator import *
def main():
    s = Workbook('LASR'); sc, sr = s.pick({}, np.arange(3)); sr['px_index'] = np.array(sr['px_index'], float); p0 = s.price; C = ('Bear', 'Base', 'Bull')
    for z in range(200):
        with np.errstate(**QUIET): s.run(sc, sr, 3)
        v, p5, p10 = (np.array(s.value(k), float) for k in ('val', 'p5', 'p10')); new = np.ones((11, 3))
        for y in range(1, 11):
            mk, own = (a*(p5/a)**(y/5) if y < 6 else p5*(p10/p5)**((y-5)/5) for a in (p0, v)); pay = np.asarray(s.row('sbc', y), float)*sc['sbc_dil']; sold = np.asarray(s.row('raise_s', y), float)+np.asarray(s.row('raise_x', y), float)
            new[y] = (pay+sold)/(pay/mk+sold/np.minimum(mk, own))/p0
        g = np.abs(new/sr['px_index']-1).max(); sr['px_index'] = new
        if g < 1e-6: break
    print('rounds', z, 'gap', g, 'value', v.round(2), 'weighted', round(float(v@s.odds), 2), '2031', p5.round(2), 'shares 2031 over 58.2', (np.asarray(s.row('sh', 5))/58.2).round(3)); print(new.round(3).T)
    (Path(__file__).parent/'data/processed/share_price.json').write_text(json.dumps({n: [round(float(x), 4) for x in new[:, j]] for j, n in enumerate(C)}, indent=1))
if __name__ == '__main__': big_stack(main)
