"""Strict value for ALLO: groups of inputs that nothing ties together are drawn apart, each with the case odds in inputs.py (38 / 44.7 / 17.3). Patients, launch, price and buyers move together, at the odds of the list of eight approved drugs (2, 3 and 3 of 8). Same rule as shared/strict/README.md. Writes strict.json."""
import json
from pathlib import Path
import independent_check as C
if __name__ == '__main__':
    s = C.strict(); print({k: v for k, v in s.items()})
    out = dict(weighted=round(s['w'], 2), start=[round(s['start'][0], 2), round(s['start'][2], 2)], more=[round(s['more'][0], 2), round(s['more'][2], 2)],
        why='Trial odds, dates, royalties, the autoimmune drug and closing costs are drawn apart. Patients, price and buyers move together, by my list of eight approved drugs. An earlier version drew them apart and gave $0.23, which went against that list.')
    Path(__file__).parent.joinpath('strict.json').write_text(json.dumps(out, indent=1)); print(out)
