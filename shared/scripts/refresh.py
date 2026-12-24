"""Refresh everything: python refresh.py [TICKER ...] [--prices-only]
1 keep your Excel edits  2 download prices (and SEC data)  3 rebuild, recalculate, check  4 rebuild summary.
When a company reports a new quarter the script says so: then update last_actual / stub / guidance in companies/T/model.py (see README)."""
import sys, json, datetime as dt
from universe import *; import fetch, build, sync_inputs
from history import build as hist
def main():
    a=[x for x in sys.argv[1:] if x in U] or [t for t in U if (ROOT/f'companies/{t}/model.py').exists()]
    for t in a:
        if (ROOT/f'companies/{t}/model.xlsx').exists(): sync_inputs.sync(t)
    fetch.main(['prices']+([] if '--prices-only' in sys.argv else ['sec','macro'])+a)
    for t in a:
        if U[t][1]:
            _,Q=hist(t); last=max(Q); cur=build.load_cfg(t)['last_actual']
            if last>cur: print(f'*** {t}: new period {last} is in SEC data but the model stops at {cur}. Roll model.py forward.')
        build.build(t)
    try: import summary; summary.main()
    except ImportError: pass
if __name__=='__main__': main()
