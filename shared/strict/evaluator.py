"""Works out a company's own workbook formulas in Python, for many sets of inputs at once.

The formulas come from modelkit, which builds them from companies/T/model.py into a temporary file. No number and no formula is copied here.
Only the Base sheet is used: the three case sheets hold the same formulas, so feeding Bear inputs into Base gives the Bear case.
"""
import sys; sys.dont_write_bytecode = True
import ast, importlib.util, json, re, tempfile, threading, datetime as dt, numpy as np
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT/'shared/scripts'))
from modelkit import Model, CASES
from openpyxl.utils import get_column_letter as L, column_index_from_string as CI

QUIET = dict(over='ignore', divide='ignore', invalid='ignore')
ZERO_DAY = dt.date(1899, 12, 30)                       # day 0 of the spreadsheet calendar


# ---------- the spreadsheet functions the workbooks use
def _fold(f, args):
    out = None
    for x in args:
        if isinstance(x, np.ndarray) and x.ndim == 2: x = f.reduce(x, axis=0)
        out = x if out is None else f(out, x)
    return out
def SUM(*a): return sum(np.nansum(x, axis=0) if isinstance(x, np.ndarray) and x.ndim == 2 else x for x in a)
def MAX(*a): return _fold(np.maximum, a)
def MIN(*a): return _fold(np.minimum, a)
def SUMPRODUCT(*a):
    p = 1
    for x in a: p = p*x
    return np.sum(p, axis=0)
def IF(c, a, b=lambda: 0):                              # only works out the branch it needs, as a spreadsheet does
    c = np.asarray(c()); return a() if c.all() else b() if not c.any() else np.where(c, a(), b())
def INDEX(r, i, j=None): return r[int(np.max(i if j is None else j))-1]     # used on one row or one column only
def AND(*a): return np.logical_and.reduce(np.broadcast_arrays(*a))
def OR(*a): return np.logical_or.reduce(np.broadcast_arrays(*a))
def DATE(y, m, d): return np.vectorize(lambda q: float((dt.date(int(q), int(m), int(d))-ZERO_DAY).days))(y)
def AVERAGE(*a): return sum(a)/len(a)
def ROUND(x, n): return np.round(x, int(n))
FUN = dict(SUM=SUM, MAX=MAX, MIN=MIN, SUMPRODUCT=SUMPRODUCT, IF=IF, INDEX=INDEX, AND=AND, OR=OR, DATE=DATE, AVERAGE=AVERAGE, ROUND=ROUND, EXP=np.exp, LN=np.log, ABS=np.abs)
CELL = re.compile(r"(?:(\w+)!)?\$?([A-Z]{1,2})\$?(\d+)(?::\$?([A-Z]{1,2})\$?(\d+))?(?![\w(])")

class _LazyIf(ast.NodeTransformer):
    def visit_Call(s, n):
        s.generic_visit(n)
        if n.func.id == 'IF': n.args = [ast.Lambda(ast.arguments([], [], None, [], [], None, []), a) for a in n.args]
        return n


def published(t): return json.loads((ROOT/f'companies/{t}/data/processed/results.json').read_text())

def fail(msg): sys.exit(f'\n*** STOP: {msg}\n*** Nothing was written. Rebuild the company or repair shared/strict before using the strict figure. ***')

def big_stack(main):
    """Long formula chains need more room than Python gives by default. An error inside still ends the program with an error code."""
    bad = []
    def go():
        try: main()
        except SystemExit as x: bad.append(x.code)
        except BaseException:
            import traceback; traceback.print_exc(); bad.append(1)
    sys.setrecursionlimit(1_000_000); threading.stack_size(1000*2**20); h = threading.Thread(target=go); h.start(); h.join()
    if bad and bad[0] not in (None, 0): sys.exit(bad[0])


class Workbook:
    def __init__(s, t):
        p = ROOT/f'companies/{t}/model.py'; sp = importlib.util.spec_from_file_location('model_'+t, p); mod = importlib.util.module_from_spec(sp); sp.loader.exec_module(mod)
        if (p.parent/'inputs_override.json').exists(): fail(f'{t} has an inputs_override.json. This script reads model.py only')
        s.t = t; s.m = Model(mod.config()); s.c = s.m.c
        with tempfile.TemporaryDirectory() as d: s.meta = s.m.build(f'{d}/{t}.xlsx')
        s.code = {}; s.R = s.meta['R']; s.A = s.meta['A']['Base']; s.sr = s.meta['sr']; s.price = s.c['price']
        s.scalars = {x[0]: (list(x[4]) if isinstance(x[4], (list, tuple)) else [x[4]]*3) for x in s.c['scalars']}                        # key -> [bear, base, bull]
        s.series = {x[0]: ([list(x[4][n]) for n in CASES] if isinstance(x[4], dict) else [list(x[4])]*3) for x in s.c['series']}            # key -> three lists by year
        s.odds = np.array(s.scalars['prob']); s.ny = len(s.series['px_index'][0]); s.fy = [s.meta['col'][f'fy{i}'] for i in range(s.ny)]
        s.pub = published(t); s.published = np.array([s.pub['V']['val'][n] for n in CASES])
        s.varying = [k for k, v in s.scalars.items() if len(set(map(str, v))) > 1 and k != 'prob']+[k for k, v in s.series.items() if v[0] != v[1] or v[1] != v[2]]

    def _compiled(s, sheet, a):
        k = (sheet, a)
        if k not in s.code:
            v = s.m.wb[sheet][a].value
            if isinstance(v, str) and v.startswith('='):
                f = lambda z: f'G("{z[1] or sheet}","{z[2]}{z[3]}")' if not z[4] else f'RG("{z[1] or sheet}","{z[2]}",{z[3]},"{z[4]}",{z[5]})'
                e = re.sub(r'(?<![<>!=])=(?!=)', '==', CELL.sub(f, v[1:]).replace('^', '**').replace('<>', '!=')).strip()
                s.code[k] = (True, compile(ast.fix_missing_locations(_LazyIf().visit(ast.parse(e, mode='eval'))), a, 'eval'))
            else:
                if isinstance(v, dt.datetime): v = v.date()
                if isinstance(v, dt.date): v = float((v-ZERO_DAY).days)
                s.code[k] = (False, 0. if v is None else np.nan if isinstance(v, str) else v)
        return s.code[k]

    def pick(s, at, default):
        """Inputs for many mixes. at: {input key: array of 0, 1, 2}; default: the same for every key not named. Returns scalars {key: (n)} and series {key: (years, n)}"""
        return {k: np.array(v, float)[at.get(k, default)] for k, v in s.scalars.items()}, {k: np.array(v, float).T[:, at.get(k, default)] for k, v in s.series.items()}

    def run(s, sc, sr, n):
        """Loads the inputs. After this value(key) and row(key, year) give results for each of the n mixes."""
        over = {f'D{s.sr[k]}': np.asarray(v, float) for k, v in sc.items()}; memo = {}
        for k, v in sr.items():
            for y in range(s.ny):
                a = f'{s.fy[y]}{s.R[k]}'
                if 'INDEX(Inputs' in str(s.m.wb['Base'][a].value): over[a] = np.asarray(v[y], float)      # cells a model fills by its own formula stay formulas
        def G(sheet, a):
            k = (sheet, a)
            if k not in memo:
                if sheet == 'Base' and a in over: memo[k] = over[a]
                else: live, v = s._compiled(sheet, a); memo[k] = eval(v, env) if live else v
            return memo[k]
        def RG(sheet, c1, r1, c2, r2): return np.array([np.broadcast_to(np.asarray(G(sheet, f'{L(c)}{r}'), float), (n,)) for r in range(r1, r2+1) for c in range(CI(c1), CI(c2)+1)])
        env = dict(FUN, G=G, RG=RG)
        s.value = lambda k: np.broadcast_to(np.asarray(G('Base', s.A[k].replace('$', '')), float), (n,))
        s.row = lambda k, y: np.broadcast_to(np.asarray(G('Base', f'{s.fy[y]}{s.R[k]}'), float), (n,))
        return s

    def cases(s):
        """The three published cases. Stops the program if they do not come out as published."""
        s.run(*s.pick({}, np.arange(3)), 3); s.v3 = s.value('val'); s.p53 = s.value('p5'); gap = np.abs(s.v3-s.published).max()
        print(f'{s.t}: bear, base, bull {np.round(s.v3, 2)}, published {np.round(s.published, 2)}, largest gap {gap:.4f}')
        if not gap < .02: fail(f'{s.t}: the three published values are not reproduced')
        return s

    def ranges(s, W, p5):
        """Both buying ranges by the shared rule (MODEL_GUIDE.md, "Two prices"). A big idea that is left out counts as nothing. W: weighted value at low, own and high multiples (or discount rates). p5: weighted year-five price."""
        G = {k: s.m.wb['Inputs'][v.split('!')[1].replace('$', '')].value for k, v in s.meta['G'].items() if k in ('mos', 'zr')}; f = s.pub.get('frontier') or {}; me, pv = f.get('me') or 0, f.get('pv') or 0; y = float(s.value('y5')[0]); w = s.scalars['wacc'][1]
        fair = [me*pv+(1-me)*x for x in W]; px5 = me*pv*(1+w)**y+(1-me)*p5; cap = px5/(1+G['zr'])**y; top = min(fair[2], cap); low = min(fair[0], top*(1-G['mos']))
        return dict(weighted=W[1], start=[low, top], more=[(fair[0] if fair[0]*(1-G['mos']) < low else low)*(1-G['mos']), low], cap=cap, limited=bool(cap < fair[2]))

    def check_ranges(s, z, want=None):
        a = np.array(z['start']+z['more']); b = np.array(want or [s.pub['zone']['start'][0], s.pub['zone']['start'][2], s.pub['zone']['more'][0], s.pub['zone']['more'][2]]); print(f'   whole cases: start and buy-more ranges {np.round(a, 2)}, published {np.round(b, 2)}')
        if np.abs(a-b).max() > .03: fail(f'{s.t}: the published buying ranges are not reproduced')

    def signal(s, z):
        r = s.price/z['start'][1]-1; return ('Start buying or better' if r <= 0 else 'Watch' if r <= .25 else 'Avoid')+f' (price {r:+.0%} against the top)'

    def write(s, z, why):
        o = dict(weighted=round(float(z['weighted']), 2), start=[round(float(x), 2) for x in z['start']], more=[round(float(x), 2) for x in z['more']], why=why)
        (ROOT/f'companies/{s.t}/strict.json').write_text(json.dumps(o, indent=1)+'\n'); print('   wrote', f'companies/{s.t}/strict.json', o)
