"""Workbook engine. A company file (companies/T/model.py) supplies drivers, assumptions and history;
this module lays out an identical, fully live model for every company:

Inputs -> Bear / Base / Bull (three complete live models, same layout) -> IS / BS / CF (selected case)
       -> Valuation, Sensitivity, ReverseDCF, Comps, Metrics, Guidance, Checks, Summary

Formula mini-language used in row specs (resolved to cell references):
  {k}    row k, same column                {k<}   row k, previous period
  {k^}   row k, fiscal-year column of this period (use in quarter columns to read annual drivers)
  {s.k}  scenario scalar k ($D cell)       {g.k}  global (non-scenario) input
  {q.k}  quarterly input k (forecast quarters only; 0 elsewhere)
Units: money in millions of reporting currency, shares in millions, prices per share.
"""
import re, json, datetime as dt, calendar
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as L
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule

BLUE, BLACK, GREEN = '0000FF', '000000', '008000'
HEAD = PatternFill('solid', fgColor='1F3864'); SUB = PatternFill('solid', fgColor='D9E1F2')
KEYF = PatternFill('solid', fgColor='FFFF99'); ACT = PatternFill('solid', fgColor='F2F2F2')
F = {'m': '#,##0.0;(#,##0.0);-', 'm0': '#,##0;(#,##0);-', 'p': '0.0%;(0.0%);-', 'x': '0.0x;(0.0x);-', 'd': 'dd-mmm-yy',
     'px': '#,##0.00;(#,##0.00);-', 'n2': '#,##0.00;(#,##0.00);-', 'n3': '0.000', 'i': '0', 'n0': '#,##0;(#,##0);-', 'g': 'General'}
CASES = ['Bear', 'Base', 'Bull']


def eom(d, months):
    y, m = divmod(d.year*12 + d.month-1 + months, 12)
    return dt.date(y, m+1, calendar.monthrange(y, m+1)[1])


class Row:
    def __init__(s, key, label, unit='$m', fmt='m', q=None, a=None, agg='sum', d=None, aq=None, ab=None, bold=False, note='', d0=None):
        s.key, s.label, s.unit, s.fmt, s.q, s.a, s.agg, s.d, s.aq, s.ab, s.bold, s.note, s.d0 = key, label, unit, fmt, q, a, agg, d, aq, ab, bold, note, d0


class Model:
    """cfg keys are documented in shared/MODEL_GUIDE.md"""
    def __init__(m, cfg):
        m.c = cfg; m.wb = Workbook(); m.wb.remove(m.wb.active)
        m.ppy = cfg.get('ppy', 4); m.stub = cfg['stub']; m.nq = m.stub + 2*m.ppy
        last = dt.date.fromisoformat(cfg['last_actual']); step = 12//m.ppy
        m.aq = [eom(last, -step*i) for i in range(m.ppy-1, -1, -1)]
        m.fq = [eom(last, step*(i+1)) for i in range(m.nq)]
        # fiscal years: y=0 is the year containing the stub (or, with no stub, the last reported year)
        m.fy_end0 = eom(last, step*m.stub); m.Y = 11
        m.fye = [eom(m.fy_end0, 12*y) for y in range(m.Y)]
        m.fyl = [cfg['fy_label'](d) for d in m.fye]
        # calc-sheet columns: A label B unit C note D scalar | actual q | forecast q | base FY | FY0..FY10
        c = 5; m.col = {}
        for i in range(m.ppy): m.col['aq', i] = c; c += 1
        for i in range(m.nq): m.col['fq', i] = c; c += 1
        m.col['ab', 0] = c; c += 1
        for y in range(m.Y): m.col['fy', y] = c; c += 1
        m.lastcol = c-1
        m.qfy = [0 if i < m.stub else 1+(i-m.stub)//m.ppy for i in range(m.nq)]
        m.nn = {0: m.stub, 1: m.ppy, 2: m.ppy}
        m.sheets = {}; m.I = {}; m.G = {}; m.S = {}; m.QI = {}; m.H = {}; m.R = {}; m.named = {}; m.checks = []
        for n in ['Summary', 'Inputs', 'Shares', 'Hist_A', 'Hist_Q', 'Bear', 'Base', 'Bull', 'IS', 'BS', 'CF', 'Valuation', 'Sensitivity', 'ReverseDCF',
                  *(['Frontier'] if cfg.get('frontier') else []), 'BuyZone', 'Comps', *cfg.get('extra_tabs', {}), 'Metrics', 'Guidance', 'Checks', 'Sources']:
            ws = m.wb.create_sheet(n); m.sheets[n] = ws; ws.sheet_view.showGridLines = False

    # ---------- cell helpers
    def put(m, ws, r, c, v, fmt=None, color=None, bold=False, fill=None, wrap=False, italic=False):
        ws = m.sheets[ws] if isinstance(ws, str) else ws
        x = ws.cell(r, c, v)
        if color is None:
            color = (GREEN if "!" in v else BLACK) if isinstance(v, str) and v.startswith('=') else BLACK
        x.font = Font(name='Arial', size=10, color=color, bold=bold, italic=italic)
        if fmt: x.number_format = F.get(fmt, fmt)
        if fill: x.fill = fill
        if wrap: x.alignment = Alignment(wrap_text=True, vertical='top')
        return x
    def title(m, name, text, sub=''):
        ws = m.sheets[name]; x = m.put(ws, 1, 1, text, bold=True); x.font = Font(name='Arial', size=14, bold=True)
        if sub: m.put(ws, 2, 1, sub, italic=True)
        return ws
    def head(m, ws, r, vals, c0=1, fmt=None):
        ws = m.sheets[ws] if isinstance(ws, str) else ws
        for i, v in enumerate(vals):
            x = ws.cell(r, c0+i, v); x.font = Font(name='Arial', size=10, bold=True, color='FFFFFF'); x.fill = HEAD
            x.alignment = Alignment(horizontal='left' if i == 0 and c0 == 1 else 'center', wrap_text=True, vertical='center')
            if fmt and i: x.number_format = fmt
    def sec(m, ws, r, text, width=None):
        ws = m.sheets[ws] if isinstance(ws, str) else ws
        for c in range(1, (width or 8)+1): ws.cell(r, c).fill = SUB
        m.put(ws, r, 1, text, bold=True, fill=SUB)

    # ---------- Inputs
    def inputs(m):
        c = m.c; ws = m.title('Inputs', f"{c['name']} - all assumptions",
            f"Blue = input you can change. Every other tab is formulas. Money in {c['cur']} millions unless stated. {c.get('inputs_note','')}")
        r = 4; m.sec(ws, r, 'A. Global', 17); r += 1; m.head(ws, r, ['Item', 'Key', 'Unit', '', 'Value', '', '', 'Reason', 'Source'])
        glob = [('selector', 'Scenario shown on IS / BS / CF / Valuation / Sensitivity (1 = Bear, 2 = Base, 3 = Bull)', '#', 2, 'i', 'Change this cell to switch the case', 'User choice'),
                ('price', 'Share price', c['cur'], c['price'], 'px', 'Last close', c['price_src']),
                ('valdate', 'Valuation date', 'date', dt.date.fromisoformat(c['price_date']), 'd', 'Date of the share price', c['price_src']),
                ('ppy', 'Reporting periods per year', '#', m.ppy, 'i', 'Quarterly = 4, half-yearly = 2', 'Filing calendar'),
                ('mos', 'Extra discount for the buy-more price', '%', c.get('mos', .25), 'p', 'Start buying at fair value, because the discount rate and the bear case already pay for risk. Buy more 25% lower. Project-wide rule', 'Judgment'),
                ('zl', 'Buy zone: low year-5 multiples, against mine', 'x', .75, 'n2', 'Buyers pay a quarter less than I assume. Project-wide rule', 'Judgment'),
                ('zh', 'Buy zone: high year-5 multiples, against mine', 'x', 1.5, 'n2', 'Lifts my base exits to about what the market pays today for companies growing at that speed. Project-wide rule', 'Judgment; peer multiples on Comps'),
                ('zr', 'Buy zone: lowest yearly return I accept at the top of the start range, on my own multiples', '%', .07, 'p', 'About 2 points over the 5.0% ten-year Treasury. Stops the range from reaching prices that only work if buyers pay high multiples. Project-wide rule', 'Judgment; UST 5.03% on 2026-12-23'),
                ('fade', 'Years for growth to fade from the final-year rate to terminal growth', '#', c.get('fade', 10), 'i', 'Growth companies do not stop growing in year 11. Growth falls in even steps over this period; new growth must still be paid for', 'Judgment')] + list(c.get('globals', []))
        for k, lab, u, v, f, why, src in glob:
            r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 2, k); m.put(ws, r, 3, u); m.put(ws, r, 5, v, f, BLUE, fill=KEYF if k in ('selector', 'price') else None)
            m.put(ws, r, 8, why); m.put(ws, r, 9, src); m.G[k] = f'Inputs!$E${r}'
        dv = DataValidation(type='list', formula1='"1,2,3"'); ws.add_data_validation(dv); dv.add(m.G['selector'].split('!')[1].replace('$', ''))
        r += 2; m.sec(ws, r, 'B. Scenario constants', 17); r += 1; m.head(ws, r, ['Assumption', 'Key', 'Unit', '', *CASES, 'Reason', 'Source'])
        for k, lab, u, f, vals, why, src in c['scalars']:
            r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 2, k); m.put(ws, r, 3, u)
            vals = vals if isinstance(vals, (list, tuple)) else [vals]*3
            for i, v in enumerate(vals): m.put(ws, r, 5+i, v, f, BLUE)
            m.put(ws, r, 8, why); m.put(ws, r, 9, src); m.S[k] = r
        r += 2; m.sec(ws, r, 'C. Assumptions by fiscal year' + (f' (the {m.fyl[0]} column covers only the remaining {m.stub} unreported period(s) of that year)' if m.stub else f' ({m.fyl[0]} is already reported, so its column is blank)'), 17)
        r += 1; m.head(ws, r, ['Assumption', 'Key', 'Unit', f"{c['fy_label'](eom(m.fye[0],-12))} actual / seed", *m.fyl, 'Reason', 'Source'])
        for s in c['series']:
            k, lab, u, f, vals, why, src = s[:7]; seed = s[7] if len(s) > 7 else None
            if not isinstance(vals, dict): vals = {n: vals for n in CASES}
            why = why if isinstance(why, (list, tuple)) else [why, '', '']
            r += 1; m.put(ws, r, 1, lab, bold=True); m.put(ws, r, 2, k); m.put(ws, r, 3, u); m.I[k] = r+1
            for i, n in enumerate(CASES):
                r += 1; m.put(ws, r, 1, '   '+n); m.put(ws, r, 2, f'{k}|{n}')
                if seed is not None: m.put(ws, r, 4, seed, f, BLUE)
                v = list(vals[n])
                need = m.Y if m.stub else m.Y-1
                if len(v) != need: raise ValueError(f'{k} {n}: {len(v)} values, need {need}')
                if not m.stub: v = [None]+v
                for y, z in enumerate(v):
                    if z is not None: m.put(ws, r, 5+y, z, f, BLUE)
                m.put(ws, r, 5+m.Y, why[i] if i < len(why) else ''); m.put(ws, r, 6+m.Y, src if i == 0 else '')
        r += 2; m.sec(ws, r, 'D. Assumptions by forecast quarter: revenue phasing within the year, and acquisition / one-off balance sheet entries', 17)
        r += 1; m.head(ws, r, ['Assumption', 'Key', 'Unit', ''] + [m.ql(d) for d in m.fq] + ['Reason', 'Source'])
        qin = list(c.get('qinputs', []))
        for s in c['segments']:
            if not any(q[0] == 'ph_'+s[0] for q in qin): qin.append(('ph_'+s[0], f'Share of annual revenue: {s[1]}', '%', 'p', c.get('phasing', {}).get(s[0]) or m.default_phase(), 'Rising through the year, in line with growth', 'Judgment; compare Hist_Q'))
        for k, lab, u, f, vals, why, src in qin:
            r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 2, k); m.put(ws, r, 3, u); m.QI[k] = r
            if len(vals) != m.nq: raise ValueError(f'{k}: {len(vals)} quarterly values, need {m.nq}')
            for i, v in enumerate(vals): m.put(ws, r, 5+i, v, f, BLUE)  # strings with {q.x}/{g.x} become formulas below
            m.put(ws, r, 5+m.nq, why); m.put(ws, r, 6+m.nq, src)
        for k, rr in m.QI.items():
            for i in range(m.nq):
                x = ws.cell(rr, 5+i)
                if isinstance(x.value, str) and x.value.startswith('='):
                    x.value = re.sub(r'\{(\w)\.(\w+)\}', lambda z: f'{L(5+i)}{m.QI[z[2]]}' if z[1] == 'q' else m.G[z[2]].split('!')[1], x.value); x.font = Font(name='Arial', size=10, color=BLACK)
        for col, w in {'A': 52, 'B': 20, 'C': 9, 'D': 12}.items(): ws.column_dimensions[col].width = w
        for i in range(5, 5+m.Y): ws.column_dimensions[L(i)].width = 11
        ws.freeze_panes = 'E4'
    def ql(m, d):
        q = {4: lambda: f"Q{((d.month-m.fye[0].month-1)%12)//3+1}", 2: lambda: f"H{((d.month-m.fye[0].month-1)%12)//6+1}"}[m.ppy]()
        fy = d.year if d.month <= m.fye[0].month else d.year+1
        return f"{q} {m.c['fy_label'](dt.date(fy, m.fye[0].month, 28))}"
    def default_phase(m):
        w = {4: [.235, .245, .255, .265], 2: [.48, .52]}[m.ppy]
        return ([round(1/m.stub, 6)]*m.stub if m.stub else []) + w*2

    # ---------- History
    def history(m):
        """cfg['hist'] = {'A': {period_end: {line: value}}, 'Q': {...}}; subtotals are rebuilt as formulas and tied to reported totals."""
        c = m.c; segs = [(f'seg_{s[0]}', f'Revenue: {s[1]}') for s in c['segments']]
        lines = segs + [('rev', 'Total revenue'), ('cogs', 'Cost of revenue'), ('gp', 'Gross profit'), ('rnd', 'Research and development'), ('sga', 'Selling, general and administrative'),
            ('other_opex', 'Other operating items'), ('ebit', 'Operating income'), ('int_exp', 'Interest expense'), ('int_inc', 'Interest income and other, net'), ('pbt', 'Pretax income'), ('tax', 'Income tax'), ('ni', 'Net income'), None,
            ('da', 'Depreciation and amortization'), ('sbc', 'Stock-based compensation'), ('ebitda', 'EBITDA (after stock comp)'), ('ebitda_adj', 'EBITDA before stock comp'), ('shares_wtd', 'Weighted diluted shares (m)'), None,
            ('cfo', 'Cash from operations'), ('capex', 'Capital expenditure'), ('acq', 'Acquisitions, net of cash'), ('cfi_oth', 'Securities and other investing'), ('equity_iss', 'Common stock issued'), ('cff_oth', 'Debt and other financing'), ('fx', 'FX effect'), ('dcash', 'Change in cash and restricted cash'), ('fcf', 'Free cash flow (CFO less capex)'), None,
            ('cash', 'Cash, restricted cash and marketable securities'), ('ar', 'Receivables and contract assets'), ('inv', 'Inventory'), ('oca', 'Other current assets'), ('ppe', 'Property, plant and equipment'), ('intang', 'Intangibles'), ('goodwill', 'Goodwill'), ('onca', 'Other non-current assets'), ('assets', 'Total assets'),
            ('ap', 'Payables and accrued'), ('cl', 'Contract liabilities (customer advances)'), ('ocl', 'Other current liabilities'), ('debt', 'Debt (incl. converts, current and non-current)'), ('oncl', 'Other non-current liabilities'), ('equity', 'Equity (incl. mezzanine and minorities)'), ('liab_eq', 'Total liabilities and equity'), ('bs_chk', 'Balance check')]
        lines += [None] + [(k, lab) for k, lab, *_ in c.get('hist_kpis', [])] if c.get('hist_kpis') else []
        form = {'gp': '={rev}-{cogs}', 'ebit': '={gp}-{rnd}-{sga}-{other_opex}', 'pbt': '={ebit}-{int_exp}+{int_inc}', 'ni': '={pbt}-{tax}', 'ebitda': '={ebit}+{da}', 'ebitda_adj': '={ebitda}+{sbc}', 'dcash': '={cfo}-{capex}-{acq}+{cfi_oth}+{equity_iss}+{cff_oth}+{fx}', 'fcf': '={cfo}-{capex}',
                'assets': '=SUM({cash}:{onca})', 'liab_eq': '=SUM({ap}:{equity})', 'bs_chk': '=ROUND({assets}-{liab_eq},3)'}
        for fr, name in (('A', 'Hist_A'), ('Q', 'Hist_Q')):
            H = c['hist'][fr]; ends = sorted(H)[-(6 if fr == 'A' else 9 if m.ppy == 4 else 6):]
            ws = m.title(name, f"{c['name']} - reported {'annual' if fr=='A' else 'quarterly' if m.ppy==4 else 'half-yearly'} history", f"{c['cur']} millions, {c['gaap']}. Blue = reported figure (source per figure on Sources tab). {'Fourth-quarter flows are full year less nine months.' if m.ppy==4 else 'Second-half flows are full year less first half.'}")
            m.head(ws, 3, ['Line'] + [dt.date.fromisoformat(e) for e in ends], fmt=F['d']); m.H[fr] = {'cols': {e: 2+i for i, e in enumerate(ends)}, 'rows': {}}
            rows = m.H[fr]['rows']; r = 3
            for ln in lines:
                r += 1
                if ln: rows[ln[0]] = r
            r = 3
            for ln in lines:
                r += 1
                if not ln: continue
                k, lab = ln; bold = k in form or k == 'rev'; m.put(ws, r, 1, lab, bold=bold)
                for e in ends:
                    cc = m.H[fr]['cols'][e]; v = H[e].get(k); fmt = 'm'
                    for kk in c.get('hist_kpis', []):
                        if kk[0] == k: fmt = kk[2]
                    if k in form: v = re.sub(r'\{(\w+)\}', lambda z: f'{L(cc)}{rows[z[1]]}', form[k])
                    elif v is None: m.put(ws, r, cc, 'n/a', color='999999'); continue
                    m.put(ws, r, cc, v, fmt, BLUE if not str(v).startswith('=') else None, bold=bold)
                    if k == 'rev' and all(H[e].get(s[0]) is not None for s in segs):
                        m.checks.append((f'{name} {e}: segments sum to revenue', f"=ABS(SUM({name}!{L(cc)}{rows[segs[0][0]]}:{L(cc)}{rows[segs[-1][0]]})-{name}!{L(cc)}{r})<0.6"))
                    if k == 'bs_chk' and H[e].get('cash') is not None: m.checks.append((f'{name} {e}: balance sheet balances', f'=ABS({name}!{L(cc)}{r})<0.6'))
                    for tk, tol in (('ni', .6), ('dcash', .6), ('assets', .6), ('ebit', .6)):
                        if k == tk and H[e].get(k+'_rep') is not None:
                            m.checks.append((f'{name} {e}: {lab} ties to reported', f"=ABS({name}!{L(cc)}{r}-({H[e][k+'_rep']}))<{tol}"))
            ws.column_dimensions['A'].width = 48
            for i in range(2, 14): ws.column_dimensions[L(i)].width = 12
            ws.freeze_panes = 'B4'
    def h(m, fr, k, e):
        H = m.H[fr]; return f"{'Hist_A' if fr=='A' else 'Hist_Q'}!{L(H['cols'][e])}{H['rows'][k]}"

    # ---------- Fully diluted shares
    def shares(m):
        c = m.c; S = c['shares']; ws = m.title('Shares', 'Fully diluted share count', 'Options and warrants by the treasury stock method. Converts count as shares above their conversion price, as debt below it.')
        r = 4; m.sec(ws, r, 'Certain shares (count at any price)', 7); r += 1; m.head(ws, r, ['Item', 'Shares (m)', 'As of', 'Source', '', '', '']); r0 = r+1
        for lab, n, asof, src in S['basic']:
            r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 2, n, '#,##0.000', BLUE); m.put(ws, r, 3, asof); m.put(ws, r, 4, src)
        r += 1; m.put(ws, r, 1, 'Total before options, warrants and converts', bold=True); m.put(ws, r, 2, f'=SUM(B{r0}:B{r-1})', '#,##0.000', bold=True); m.named['sh_basic'] = f'Shares!$B${r}'
        r += 1; m.put(ws, r, 1, 'Shares issued in deals closed after the balance sheet date'); m.put(ws, r, 2, S.get('deal', 0), '#,##0.000', BLUE); m.put(ws, r, 4, S.get('deal_src', 'none')); m.named['sh_deal'] = f'Shares!$B${r}'
        r += 2; m.sec(ws, r, 'Options and warrants', 7); r += 1; m.head(ws, r, ['Item', 'Number (m)', 'Strike', 'Net shares at current price', 'Source', '', '']); r0 = r+1
        for lab, n, k, src in (S.get('options') or [('None', 0, 1, '')]):
            r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 2, n, '#,##0.000', BLUE); m.put(ws, r, 3, k, 'px', BLUE); m.put(ws, r, 4, f"=IF({m.G['price']}>C{r},B{r}*(1-C{r}/{m.G['price']}),0)", '#,##0.000'); m.put(ws, r, 5, src)
        m.named['opt_n'] = f'Shares!$B${r0}:$B${r}'; m.named['opt_k'] = f'Shares!$C${r0}:$C${r}'; on = f'SUM(D{r0}:D{r})'
        r += 2; m.sec(ws, r, 'Convertible debt', 7); r += 1; m.head(ws, r, ['Item', 'Principal (m)', 'Conversion price', 'Shares if converted (m)', 'Counted at current price', 'Source', '']); r0 = r+1
        for lab, p, k, src in (S.get('converts') or [('None', 0, 1, '')]):
            r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 2, p, 'm', BLUE); m.put(ws, r, 3, k, 'px', BLUE); m.put(ws, r, 4, f'=B{r}/C{r}', '#,##0.000'); m.put(ws, r, 5, f"=IF({m.G['price']}>C{r},D{r},0)", '#,##0.000'); m.put(ws, r, 6, src)
        m.named['cv_p'] = f'Shares!$B${r0}:$B${r}'; m.named['cv_k'] = f'Shares!$C${r0}:$C${r}'; m.named['cv_n'] = f'Shares!$D${r0}:$D${r}'; cn = f'SUM(E{r0}:E{r})'
        r += 2; m.put(ws, r, 1, 'Fully diluted shares at current price, before post-period deals', bold=True); m.put(ws, r, 2, f"={m.named['sh_basic'].split('!')[1]}+{on}+{cn}", '#,##0.000', bold=True); m.named['sh_fd0'] = f'Shares!$B${r}'
        r += 1; m.put(ws, r, 1, 'Fully diluted shares at current price, including deals', bold=True); m.put(ws, r, 2, f"=B{r-1}+{m.named['sh_deal'].split('!')[1]}", '#,##0.000', bold=True); m.named['sh_fd'] = f'Shares!$B${r}'
        r += 1; m.put(ws, r, 1, 'Fully diluted market value', bold=True); m.put(ws, r, 2, f"=B{r-1}*{m.G['price']}", 'm0', bold=True); m.named['mktcap'] = f'Shares!$B${r}'
        for n, t in enumerate(S.get('notes', [])): m.put(ws, r+2+n, 1, t, italic=True)
        for col, w in zip('ABCDEF', (62, 16, 16, 24, 24, 60)): ws.column_dimensions[col].width = w

    # ---------- Core rows shared by all companies
    def core_rows(m):
        c = m.c; R = []; segs = [s[0] for s in c['segments']]; add = lambda *a, **k: R.append(Row(*a, **k)); sec = lambda t: R.append(t)
        cls = c['ppe_classes']; tr = c['debt']; sm = lambda ks: '+'.join('{%s}' % k for k in ks)
        qk = {q[0] for q in c.get('qinputs', [])}; adj = lambda k: '+{q.adj_%s}' % k if 'adj_'+k in qk else ''
        sec('1. Scenario drivers pulled from Inputs (annual columns)')
        for s in c['series']: R.append(Row(s[0], s[1], s[2], s[3], d='INPUT', ab='SEED', agg=None))
        sec('2. Revenue build by driver (annual columns)'); R += c['driver_rows']
        add('rev_d', 'Total revenue from drivers', d='='+sm('rev_%s_d' % s for s in segs), agg=None, bold=True)
        given = {x.key for x in c['driver_rows'] if not isinstance(x, str)} | {x[0] for x in c['series']}
        for k, lab, _ in cls:
            if f'capex_{k}_d' not in given: add(f'capex_{k}_d', f'Capex: {lab}', d=f'={{capex_{k}_p}}*{{rev_d}}', agg=None)
        sec('3. Income statement')
        for s in c['segments']: add('rev_'+s[0], 'Revenue: '+s[1], q='={rev_%s_d^}*{q.ph_%s}' % (s[0], s[0]), a='={rev_%s_d}' % s[0], aq='seg_'+s[0], ab='seg_'+s[0])
        add('rev', 'Total revenue', q='='+sm('rev_'+s for s in segs), a='='+sm('rev_'+s for s in segs), aq='rev', ab='rev', bold=True)
        for g in ('cogs', 'rnd', 'sga', 'other'):
            for k, lab, gg, base, var, fix in c['costs']:
                if gg != g: continue
                b = '{rev_%s}' % base if base else '{rev}'
                parts = ([f'{{{var}^}}*{b}'] if var else []) + ([f'{{{fix}^}}/{{nq}}'] if fix else [])
                add('c_'+k, 'Cash cost: '+lab, q='='+'+'.join(parts), a='='+'+'.join(([f'{{{var}}}*{b}'] if var else []) + ([f'{{{fix}}}'] if fix else [])), agg='fsum')
        gsum = lambda g: ''.join('+{c_%s}' % k for k, _, gg, *_ in c['costs'] if gg == g)
        same = lambda k, lab, f, **kw: add(k, lab, q=f, a=f, **kw)
        same('cogs', 'Cost of revenue (incl. share of D&A and stock comp)', '=0'+gsum('cogs')+'+{s.dep_cogs}*{dep}+{s.am_cogs}*{amort}+{s.sbc_cogs}*{sbc}', aq='cogs', ab='cogs')
        same('gp', 'Gross profit', '={rev}-{cogs}', aq='gp', ab='gp', bold=True)
        same('rnd', 'Research and development', '=0'+gsum('rnd')+'+{s.dep_rnd}*{dep}+{s.sbc_rnd}*{sbc}', aq='rnd', ab='rnd')
        same('sga', 'Selling, general and administrative', '=0'+gsum('sga')+'+(1-{s.dep_cogs}-{s.dep_rnd})*{dep}+(1-{s.am_cogs})*{amort}+(1-{s.sbc_cogs}-{s.sbc_rnd})*{sbc}', aq='sga', ab='sga')
        same('other_opex', 'Other operating items', '=0'+gsum('other'), aq='other_opex', ab='other_opex')
        same('ebit', 'Operating income', '={gp}-{rnd}-{sga}-{other_opex}', aq='ebit', ab='ebit', bold=True)
        same('int_exp', 'Interest expense', '='+('+'.join('{int_%s}' % t[0] for t in tr) or '0'), aq='int_exp', ab='int_exp')
        same('int_inc', 'Interest income and other', '={cash<}*{cash_yield^}*{frac}', aq='int_inc', ab='int_inc')
        same('pbt', 'Pretax income', '={ebit}-{int_exp}+{int_inc}', aq='pbt', ab='pbt')
        same('tax', 'Income tax', '={s.tax_rate}*(MAX(0,{pbt}+{amort}*(1-{s.am_ded}))-{nol_use})+{s.min_tax}*{frac}', aq='tax', ab='tax')
        same('ni', 'Net income', '={pbt}-{tax}', aq='ni', ab='ni', bold=True)
        add('eps', 'Earnings per share (projected diluted count)', c['cur'], 'n2', q='={ni}/{sh}', a='={ni}/{sh}', agg='={ni}/{sh}')
        same('ebitda', 'EBITDA after stock comp', '={ebit}+{dep}+{amort}', aq='ebitda', ab='ebitda')
        same('ebitda_adj', 'EBITDA before stock comp', '={ebitda}+{sbc}', aq='ebitda_adj', ab='ebitda_adj', bold=True)
        sec('4. Stock comp, depreciation and capex')
        same('sbc', 'Stock-based compensation', '={sbc_pct^}*{rev}', aq='sbc', ab='sbc')
        for k, lab, meth in cls:
            add(f'capex_{k}', f'Capex: {lab}', q=f'={{capex_{k}_d^}}/{{nq}}', a=f'={{capex_{k}_d}}', agg='fsum')
            if meth == 'declining': dq = f'=({{ppe_{k}<}}+{{capex_{k}}}/2)*{{dep_{k}_r^}}*{{frac}}'
            else: dq = f'=MIN({{ppe_{k}<}}+{{capex_{k}}},{{dep_{k}_r^}}*IF({{frac}}<1,1/{{nq}},1))'
            same(f'dep_{k}', f'Depreciation: {lab}', dq, agg='fsum')
            f = f'={{ppe_{k}<}}+{{capex_{k}}}-{{dep_{k}}}' + adj('ppe_'+k); add(f'ppe_{k}', f'Net PP&E: {lab}', q=f, a=f, agg='last', aq=('OPEN', f'ppe_{k}'))
        same('capex', 'Total capex', '='+sm('capex_'+k for k, *_ in cls), aq='capex', ab='capex', bold=True)
        same('dep', 'Total depreciation', '='+sm('dep_'+k for k, *_ in cls), agg='fsum')
        same('amort', 'Amortization of intangibles', '=MIN({intang<}'+adj('intang')+',{amort_d^}*IF({frac}<1,1/{nq},1))', agg='fsum')
        same('da', 'Total D&A', '={dep}+{amort}', aq='da', ab='da')
        sec('5. Working capital')
        add('rev_pf', 'Revenue including acquired businesses before closing', q='={rev}'+('+{q.pf_rev}' if 'pf_rev' in qk else ''), a='={rev}', agg='sum', aq='PF')
        add('ttm', 'Trailing twelve-month revenue base', q='TTM', a='={rev}', agg='last', aq='TTM_LAST')
        wc = [('ar', 'Receivables and contract assets'), ('inv', 'Inventory'), ('oca', 'Other current assets'), ('ap', 'Payables and accrued'), ('cl', 'Contract liabilities'), ('ocl', 'Other current liabilities')]
        for k, lab in wc:
            # an acquisition's balances enter through adj_k; the ratio then glides to the year-end target
            add(k+'_p', lab+' as % of revenue', '%', 'p', q='={%s_p<}+({%s_pct^}-{%s_p<})/{nrem}' % (k, k, k), a='={%s_pct}' % k, agg='last', aq=('PCT', k))
            add(k, lab, q='={%s_p}*{ttm}' % k, a='={%s_p}*{ttm}' % k, agg='last', aq=k)
        dl = lambda k: '({%s}-{%s<}%s)' % (k, k, adj(k).replace('+', '-'))
        f = '='+'+'.join(dl(k) for k in ('ar', 'inv', 'oca'))+'-'+'-'.join(dl(k) for k in ('ap', 'cl', 'ocl'))
        same('dnwc', 'Increase in working capital (cash outflow)', f, agg='fsum', bold=True)
        sec('6. Debt and interest')
        for k, lab in tr:
            f = f'={{debt_{k}<}}+{{draw_{k}^}}/{{nq}}-{{repay_{k}^}}/{{nq}}-{{conv_{k}^}}/{{nq}}'+adj('debt_'+k); g = f'={{debt_{k}<}}+{{draw_{k}}}-{{repay_{k}}}-{{conv_{k}}}'
            add(f'debt_{k}', f'Balance: {lab}', q=f, a=g, agg='last', aq=('OPEN', f'debt_{k}'))
            add(f'int_{k}', f'Interest: {lab}', q=f'=({{debt_{k}<}}'+(('+{q.adj_debt_%s}*{s.deal_frac}' % k) if 'adj_debt_'+k in qk else '')+f')*{{rate_{k}^}}*{{frac}}', a=f'={{debt_{k}<}}*{{rate_{k}}}', agg='fsum')
        dsum = lambda p: '='+('+'.join('{%s_%s}' % (p, k) for k, _ in tr) or '0'); dq = lambda p: '='+('+'.join('{%s_%s^}/{nq}' % (p, k) for k, _ in tr) or '0')
        add('debt', 'Total debt', q=dsum('debt'), a=dsum('debt'), agg='last', aq='debt', bold=True)
        add('ddebt', 'Net borrowing (repayment)', q=dq('draw')+'-('+dq('repay')[1:]+')', a=dsum('draw')+'-('+dsum('repay')[1:]+')', agg='fsum')
        add('conv', 'Debt converted to shares (non-cash)', q=dq('conv'), a=dsum('conv'), agg='fsum')
        sec('7. Tax losses')
        for sfx, base, lab in (('', '{pbt}+{amort}*(1-{s.am_ded})', ''), ('_u', '{ebit}+{amort}*(1-{s.am_ded})', ' (unlevered, for DCF)')):
            f = '=MIN({nol%s<},{s.nol_lim}*MAX(0,%s))' % (sfx, base); add('nol_use'+sfx, 'Losses used'+lab, q=f, a=f, agg='fsum')
            f = '={nol%s<}+MAX(0,-(%s))-{nol_use%s}' % (sfx, base, sfx); add('nol'+sfx, 'Loss carryforward balance'+lab, q=f, a=f, agg='last', aq=('SCALAR', 'nol0'))
        sec('8. Cash flow')
        same('cfo', 'Cash from operations', '={ni}+{da}+{sbc}-{dnwc}'+('+{noncash^}/{nq}' if any(s[0] == 'noncash' for s in c['series']) else ''), aq='cfo', ab='cfo', bold=True)
        R[-1].a = R[-1].a.replace('{noncash^}/{nq}', '{noncash}')
        add('acq', 'Acquisitions, net of cash acquired', q='=0'+('+{q.acq_cash}' if 'acq_cash' in qk else ''), a='=0', aq='acq', ab='acq')
        same('fcf', 'Free cash flow (CFO less capex)', '={cfo}-{capex}', bold=True, aq='fcf', ab='fcf')
        add('bb', 'Buybacks', q='={buyback^}/{nq}', a='={buyback}', agg='fsum'); add('dv', 'Dividends', q='={dividend^}/{nq}', a='={dividend}', agg='fsum')
        add('raise_s', 'Planned equity raise', q='={eq_raise^}/{nq}', a='={eq_raise}', agg='fsum')
        f = '=MAX(0,{s.min_cash}-({cash<}+{cfo}-{capex}-{acq}+{ddebt}-{bb}-{dv}+{raise_s}))'; add('raise_x', 'Extra equity needed to keep minimum cash', q=f, a=f, agg='fsum')
        same('cff', 'Cash from financing', '={ddebt}-{bb}-{dv}+{raise_s}+{raise_x}', agg='fsum')
        same('dcash', 'Net change in cash', '={cfo}-{capex}-{acq}+{cff}', agg='fsum', bold=True)
        sec('9. Balance sheet')
        def st(k, lab, f, aq, **kw): add(k, lab, q=f, a=f, agg='last', aq=aq, **kw)
        st('cash', 'Cash, restricted cash and marketable securities', '={cash<}+{dcash}', 'cash')
        for k, lab in wc[:3]: st('b_'+k, lab, '={%s}' % k, k)
        st('ppe', 'Property, plant and equipment', '='+sm('ppe_'+k for k, *_ in cls), 'ppe')
        def st2(k, lab, core): add(k, lab, q=core+adj(k), a=core, agg='last', aq=k)
        st2('intang', 'Intangibles', '={intang<}-{amort}'); st2('goodwill', 'Goodwill', '={goodwill<}'); st2('onca', 'Other non-current assets', '={onca<}')
        st('assets', 'Total assets', '={cash}+{ar}+{inv}+{oca}+{ppe}+{intang}+{goodwill}+{onca}', 'assets', bold=True)
        for k, lab in wc[3:]: st('b_'+k, lab, '={%s}' % k, k)
        st('b_debt', 'Debt', '={debt}', 'debt'); st2('oncl', 'Other non-current liabilities', '={oncl<}')
        nc = '-{noncash^}/{nq}' if any(s[0] == 'noncash' for s in c['series']) else ''
        if nc: R[-1].q = R[-1].q+nc.replace('-', '+'); R[-1].a += '+{noncash}'
        core = '={equity<}+{ni}+{sbc}+{raise_s}+{raise_x}+{conv}-{bb}-{dv}'; add('equity', 'Equity', q=core+adj('equity'), a=core, agg='last', aq='equity')
        st('liab_eq', 'Total liabilities and equity', '={ap}+{cl}+{ocl}+{debt}+{oncl}+{equity}', 'liab_eq', bold=True)
        st('bs_chk', 'Balance check (must be zero)', '=ROUND({assets}-{liab_eq},4)', None)
        sec('10. Share count')
        add('px', 'Assumed share price for issuance', c['cur'], 'n2', q='={g.price}*{px_index^}', a='={g.price}*{px_index}', agg='last')
        cs = lambda sfx: ''.join('+{conv_%s%s}%s/{s.cp_%s}' % (k, sfx, '/{nq}' if sfx else '', k) for k, _ in tr if any(x[0] == 'cp_'+k for x in c['scalars']))
        f = '={sh<}+({sbc}*{s.sbc_dil}+{raise_s}+{raise_x}-{bb})/{px}'
        add('sh', 'Projected diluted shares', 'm', '#,##0.0', q=f+cs('^')+adj('shares'), a=f+cs(''), agg='last', aq=('SH',), bold=True)
        sec('11. Unlevered free cash flow (stock comp treated as a cash cost)')
        f = '={s.tax_rate}*(MAX(0,{ebit}+{amort}*(1-{s.am_ded}))-{nol_use_u})+{s.min_tax}*{frac}'; add('tax_u', 'Tax on operating income', q=f, a=f, agg='fsum')
        f = '={ebit}-{tax_u}+{da}-{capex}-{dnwc}' ; add('ufcf', 'Unlevered free cash flow', q=f, a=f, agg='fsum', bold=True)
        add('t', 'Discount period (years, mid-period)', 'yrs', '0.00', q='T', a='T', agg=None); add('flag', 'Counted in DCF (1 = yes)', '#', 'i', q='=1', a='=1', agg='=0')
        add('df', 'Discount factor', 'x', '0.000', q='=1/(1+{s.wacc})^{t}', a='=1/(1+{s.wacc})^{t}', agg=None)
        add('pv', 'Present value', q='={ufcf}*{df}', a='={ufcf}*{df}', agg=None)
        return R

    def standard_series(m):
        """Series the core needs but a company may not use: created as zeros so the layout stays identical."""
        c = m.c; have = {s[0] for s in c['series']}; n = m.Y if m.stub else m.Y-1
        def z(k, lab, u='$m', f='m', v=0, why='Not used for this company'):
            if k not in have: c['series'].append((k, lab, u, f, [v]*n, why, 'n/a'))
        for k, lab in c['debt']:
            z('draw_'+k, f'New borrowing: {lab}'); z('repay_'+k, f'Repayment: {lab}'); z('conv_'+k, f'Conversion to shares: {lab}'); z('rate_'+k, f'Interest rate: {lab}', '%', 'p')
        z('eq_raise', 'Planned equity raise', why='No planned raise; the model still raises equity automatically if cash falls below the minimum'); z('buyback', 'Buybacks'); z('dividend', 'Dividends')
        sc = {s[0] for s in c['scalars']}
        for k, lab, u, f, v, why in [('dep_rnd', 'Share of depreciation in R&D', '%', 'p', 0, 'Not disclosed or immaterial'), ('nol_lim', 'Share of taxable income that losses can offset', '%', 'p', .8, 'US federal limit on post-2017 losses'), ('min_tax', 'Minimum annual cash tax (state, foreign)', '$m', 'm', 0, 'Immaterial'),
                                 ('am_ded', 'Share of acquired-intangible amortization that is tax deductible', '%', 'p', 1, 'Deductible in asset deals and tax elections, not in ordinary share deals. Immaterial here'), ('sbc_dil', 'Shares issued per dollar of stock comp', 'x', 'n2', 1, 'Assumes awards are issued at the projected share price'), ('deal_frac', 'Share of closing quarter that acquired debt is outstanding', '%', 'p', 0, 'No deal in the forecast')]:
            if k not in sc: c['scalars'].append((k, lab, u, f, v, why, 'Tax code' if k == 'nol_lim' else 'Judgment'))

    # ---------- Scenario sheets
    def scenario(m, si, name):
        c = m.c; ws = m.title(name, f'{c["name"]} - {name} case (complete live model)', c['case_story'][name]); R = m.rows; m.R = {}
        r = 5; pos = {}
        layout = []
        r = 6 + 2 + len(c['scalars']) + 1
        for x in R:
            r += 1
            if isinstance(x, str): r += 1; layout.append((r, x))
            else:
                if x.key in pos: raise ValueError(f'duplicate row key {x.key!r} ({x.label}): rename it in model.py')
                layout.append((r, x)); pos[x.key] = r
        tl = {'pstart': 4, 'pend': 5}; m.pos = pos
        # timeline
        m.put(ws, 3, 1, 'Case number'); m.put(ws, 3, 4, si+1, 'i', bold=True); case = '$D$3'
        for (kd, i), cc in m.col.items():
            lab = {'aq': lambda: m.ql(m.aq[i])+' A', 'fq': lambda: m.ql(m.fq[i])+' E', 'ab': lambda: c['fy_label'](eom(m.fye[0], -12))+' A', 'fy': lambda: m.fyl[i]+(' A' if i == 0 and not m.stub else ' E')}[kd]()
            m.head(ws, 4, [lab], cc); e = {'aq': lambda: m.aq[i], 'fq': lambda: m.fq[i], 'ab': lambda: eom(m.fye[0], -12), 'fy': lambda: m.fye[i]}[kd]()
            m.put(ws, 5, cc, e, 'd', BLACK); ws.column_dimensions[L(cc)].width = 11.5
            frac = f"=1/{m.G['ppy']}" if kd in ('fq', 'aq') else '=1'; m.put(ws, 6, cc, frac, '0.00')
            if kd == 'fq':
                y = m.qfy[i]; idx = i if y == 0 else (i-m.stub) % m.ppy; m.put(ws, 7, cc, m.nn[y], 'i'); m.put(ws, 8, cc, m.nn[y]-idx, 'i')
            elif kd == 'fy': m.put(ws, 7, cc, 1, 'i'); m.put(ws, 8, cc, 1, 'i')
        m.head(ws, 4, ['Line', 'Unit', 'Note', 'Constant']); m.put(ws, 5, 1, 'Period end'); m.put(ws, 6, 1, 'Fraction of year'); m.put(ws, 7, 1, 'Forecast periods in this fiscal year'); m.put(ws, 8, 1, 'Forecast periods left in year, this one included')
        sr = {}
        for i, s in enumerate(c['scalars']):
            rr = 9+i; sr[s[0]] = rr; m.put(ws, rr, 1, s[1]); m.put(ws, rr, 2, s[2]); m.put(ws, rr, 4, f"=INDEX(Inputs!$E${m.S[s[0]]}:$G${m.S[s[0]]},1,{case})", s[3])
        special = {'frac': 6, 'nq': 7, 'nrem': 8}; m.sr = sr
        order = [m.col['aq', i] for i in range(m.ppy)]+[m.col['fq', i] for i in range(m.nq)]
        def prev(kd, i):
            if kd == 'fq': return order[m.ppy+i-1]
            if kd == 'aq': return order[i-1] if i else None
            return m.col['fy', i-1] if i > 0 else m.col['ab', 0]
        def res(f, kd, i):
            cc = m.col[kd, i]
            def sub(z):
                t = z[1]
                if t.startswith('s.'): return f'$D${sr[t[2:]]}'
                if t.startswith('g.'): return m.G[t[2:]]
                if t.startswith('n.'): return m.named[t[2:]]
                if t.startswith('q.'): return f'Inputs!{L(5+i)}${m.QI[t[2:]]}' if kd == 'fq' else '0'
                k = t.rstrip('<^'); rr = special.get(k) or pos[k]
                if t.endswith('<'): return f'{L(prev(kd,i))}{rr}'
                if t.endswith('^'): return f"{L(m.col['fy', m.qfy[i]] if kd=='fq' else cc)}{'$' if kd=='fq' else ''}{rr}"
                return f'{L(cc)}{rr}'
            return re.sub(r'\{([\w.<^]+)\}', sub, f)
        aqe = [d.isoformat() for d in m.aq]; abe = eom(m.fye[0], -12).isoformat()
        def hist(fr, k, e): return '='+m.h(fr, k, e) if e in m.H[fr]['cols'] and k in m.H[fr]['rows'] and (m.c['hist'][fr][e].get(k) is not None or k in ('gp', 'ebit', 'pbt', 'ni', 'ebitda', 'ebitda_adj', 'fcf', 'assets', 'liab_eq')) else None
        for rr, x in layout:
            if isinstance(x, str): m.sec(ws, rr, x, m.lastcol); continue
            m.put(ws, rr, 1, x.label, bold=x.bold); m.put(ws, rr, 2, x.unit.replace('$', c['cur']+' ') if x.unit == '$m' else x.unit); m.put(ws, rr, 3, x.note)
            P = lambda kd, i, v: v is not None and m.put(ws, rr, m.col[kd, i], v, x.fmt, bold=x.bold, fill=ACT if kd in ('aq', 'ab') else None)
            # driver rows live in annual columns only
            if x.d:
                for y in range(m.Y):
                    if y == 0 and not m.stub: continue
                    if x.d == 'INPUT': P('fy', y, f'=INDEX(Inputs!{L(5+y)}${m.I[x.key]}:{L(5+y)}${m.I[x.key]+2},{case})')
                    else: P('fy', y, res(x.d0 if y == (0 if m.stub else 1) and x.d0 else x.d, 'fy', y))
                seedcol = ('ab', 0) if m.stub else ('fy', 0)
                if x.ab == 'SEED': P(*seedcol, f'=INDEX(Inputs!$D${m.I[x.key]}:$D${m.I[x.key]+2},{case})')
                elif x.ab: P(*seedcol, res(x.ab, *seedcol) if x.ab.startswith('=') else hist('A', x.ab, (abe if m.stub else m.fye[0].isoformat())))
                continue
            for i in range(m.nq):
                if x.q == 'T': P('fq', i, f"=MAX(0,({L(m.col['fq',i])}$5-365/{m.G['ppy']}/2-{m.G['valdate']})/365)")
                elif x.q == 'TTM':
                    cs = order[m.ppy+i-m.ppy+1:m.ppy+i+1]; P('fq', i, f"=SUM({L(cs[0])}{pos['rev_pf']}:{L(cs[-1])}{pos['rev_pf']})")
                elif x.q: P('fq', i, res(x.q, 'fq', i))
            for y in range(m.Y):
                fqs = [i for i in range(m.nq) if m.qfy[i] == y]; ytd = [i for i in range(m.ppy) if y == 0 and m.stub and m.aq[i] > eom(m.fye[0], -12)]
                if y == 0 and not m.stub:
                    if isinstance(x.aq, str) and x.aq not in ('PF', 'TTM_LAST'): P('fy', 0, hist('A', x.aq, m.fye[0].isoformat()))
                    elif x.agg == 'last': P('fy', 0, f"={L(m.col['aq', m.ppy-1])}{rr}")
                    continue
                if y >= 3:
                    if x.a == 'T': P('fy', y, f"=({L(m.col['fy',y])}$5-365/2-{m.G['valdate']})/365")
                    elif x.a: P('fy', y, res(x.a, 'fy', y))
                elif x.agg in ('sum', 'fsum'):
                    a, b = L(m.col['fq', fqs[0]]), L(m.col['fq', fqs[-1]]); f = f'=SUM({a}{rr}:{b}{rr})'
                    if x.agg == 'sum' and ytd and x.aq: f += f"+SUM({L(m.col['aq', ytd[0]])}{rr}:{L(m.col['aq', ytd[-1]])}{rr})"
                    P('fy', y, f)
                elif x.agg == 'last': P('fy', y, f"={L(m.col['fq', fqs[-1]])}{rr}")
                elif x.agg: P('fy', y, res(x.agg, 'fy', y))
            if x.ab and isinstance(x.ab, str): P('ab', 0, hist('A', x.ab, abe))
            lastA = m.ppy-1
            if x.aq == 'PF':
                for i in range(m.ppy): P('aq', i, f"={L(m.col['aq',i])}{pos['rev']}" + (f"+{m.G['pf_q%d' % (i+1)]}" if 'pf_q1' in m.G else ''))
            elif x.aq == 'TTM_LAST': P('aq', lastA, f"=SUM({L(m.col['aq',0])}{pos['rev_pf']}:{L(m.col['aq',lastA])}{pos['rev_pf']})")
            elif isinstance(x.aq, tuple):
                t = x.aq
                v = {'OPEN': lambda: '='+m.G['open_'+t[1]], 'PCT': lambda: f"=({L(m.col['aq',lastA])}{pos[t[1]]}" + (f"+Inputs!$E${m.QI['adj_'+t[1]]}" if 'adj_'+t[1] in m.QI else '') + f")/{L(m.col['aq',lastA])}{pos['ttm']}",
                     'SCALAR': lambda: f"=$D${sr[t[1]]}", 'SH': lambda: '='+m.named['sh_fd0']}[t[0]](); P('aq', lastA, v)
            elif x.aq:
                for i in range(m.ppy): P('aq', i, hist('Q', x.aq, aqe[i]))
        # ---------- valuation block
        r = layout[-1][0]+2; m.sec(ws, r, '12. DCF value per share', m.lastcol); A = {}
        rng = lambda k: f"{L(m.col['fq',0])}{pos[k]}:{L(m.lastcol)}{pos[k]}"; T = L(m.lastcol); s = lambda k: f'$D${sr[k]}'
        def v(k, lab, f, fmt='m', note='', bold=False):
            nonlocal r; r += 1; m.put(ws, r, 1, lab, bold=bold); m.put(ws, r, 4, f, fmt, bold=bold); m.put(ws, r, 5, note, italic=True); A[k] = f'$D${r}'
        v('pvf', 'Present value of forecast cash flows', f"=SUMPRODUCT({rng('ufcf')},{rng('flag')},IF(ISNUMBER({rng('df')}),{rng('df')},0))".replace('IF(ISNUMBER('+rng('df')+'),'+rng('df')+',0)', rng('df')))
        Tp = L(m.lastcol-1); fd = m.G['fade']
        r += 1; m.put(ws, r, 1, 'Fade year number'); kr = r
        for j in range(20): m.put(ws, r, 6+j, j+1, 'i', '808080')
        K = f'$F${kr}:$Y${kr}'
        v('g0', 'Revenue growth in the final forecast year', f"={T}{pos['rev']}/{Tp}{pos['rev']}-1", 'p', note='Starting point of the fade, capped between terminal growth and 20%')
        v('d', 'Growth to fade away (log)', f"=LN(1+MIN(0.2,MAX({s('tg')},{A['g0']})))-LN(1+{s('tg')})", 'p')
        v('tnopat', 'Final-year revenue at terminal margin, after tax', f"={T}{pos['rev']}*{s('tm')}*(1-{s('tax_rate')})", note='Terminal operating margin, fully taxed')
        v('fade0', 'Fade-period cash flows, valued at the final forecast year', '='+m.fade_sum(A['tnopat'], s('wacc'), s('tg'), s('ronic'), A['d'], fd, K), note='Years 11 to 20, mid-year timing like the forecast years. Reinvestment = growth / return on new capital')
        v('tv', 'Terminal value after the fade, valued at the final forecast year', '='+m.fade_tv(A['tnopat'], s('wacc'), s('tg'), s('ronic'), A['d'], fd))
        v('pvtv', 'Present value of everything after the final forecast year', f"=({A['fade0']}+{A['tv']})/(1+{s('wacc')})^(({T}$5-{m.G['valdate']})/365)")
        v('ev', 'Enterprise value', f"={A['pvf']}+{A['pvtv']}", bold=True); v('tvs', 'Share of enterprise value from after the final forecast year', f"=IF({A['ev']}<=0,0,{A['pvtv']}/{A['ev']})", 'p')
        v('tvs2', 'of which after the fade', f"=IF({A['ev']}<=0,0,{A['tv']}/({A['fade0']}+{A['tv']})*{A['tvs']})", 'p')
        lq = L(m.col['aq', m.ppy-1]); v('cash0', 'Cash and securities at last balance sheet', f"={lq}{pos['cash']}")
        v('dealc', 'Less cash paid for deals after that date', f"=-{L(m.col['fq',0])}{pos['acq']}" if 'acq_cash' in m.QI else '=0')
        v('debt0', 'Less debt excluding converts (incl. debt taken on in deals)', '=-('+f"{lq}{pos['debt']}"+(''.join(f"+Inputs!$E${m.QI[k]}" for k in m.QI if k.startswith('adj_debt_')))+f"-SUM({m.named['cv_p']})*{m.G['cv_carry']})" if 'cv_carry' in m.G else '=-('+f"{lq}{pos['debt']}"+(''.join(f"+Inputs!$E${m.QI[k]}" for k in m.QI if k.startswith('adj_debt_')))+')')
        v('oth', 'Other claims and assets (leases excluded, see Inputs)', f"={s('other_claims')}")
        v('eq0', 'Equity value before converts', f"=SUM({A['ev']},{A['cash0']},{A['dealc']},{A['debt0']},{A['oth']})", bold=True)
        p = m.G['price']; N = m.named
        for k in range(8):
            r += 1; m.put(ws, r, 1, f'   Dilution loop {k+1}: price, options, converts' if k else '   Dilution loop 1 starts at current price')
            m.put(ws, r, 6, f'=SUMPRODUCT(({p}>{N["opt_k"]})*{N["opt_n"]}*(1-{N["opt_k"]}/{p}))', '#,##0.0'); m.put(ws, r, 7, f'=SUMPRODUCT(({p}>{N["cv_k"]})*{N["cv_n"]})', '#,##0.0'); m.put(ws, r, 8, f'=SUMPRODUCT(({p}<={N["cv_k"]})*{N["cv_p"]})', 'm')
            m.put(ws, r, 9, f"={N['sh_basic']}+{N['sh_deal']}+F{r}+G{r}", '#,##0.0'); m.put(ws, r, 10, f"=MAX(0.01,({A['eq0']}-H{r})/I{r})", 'px')
            m.put(ws, r, 4, f'=J{r}' if k == 0 else f'=AVERAGE(J{r},D{r-1})', 'px'); p = f'$D${r}'
            if k == 0:
                for j, t in enumerate(['Net option shares', 'Convert shares', 'Converts kept as debt', 'Diluted shares', 'Value per share']): m.put(ws, r-1 if False else r, 11+j, '')
        A['loop'] = r
        v('dcf', 'DCF value per share', f'=J{A["loop"]}', 'px', bold=True, note='Columns F to J in the loop rows: option shares, convert shares, converts left as debt, diluted shares, value')
        A['dsh'] = f"$I${A['loop']}"; A['cvd'] = f"$H${A['loop']}"
        r += 1; r += 1; m.sec(ws, r, '13. Exit value and expected return', m.lastcol)
        for n, y in ((5, 5), (10, 10)):
            C = L(m.col['fy', y if m.stub else y])
            v(f'e{n}', f'Year-{n} exit enterprise value ({m.fyl[y]})', f"=IF({s('exit_metric')}=1,{s('exit_eb%d' % n)}*{C}{pos['ebitda_adj']},{s('exit_s%d' % n)}*{C}{pos['rev']})", note='Exit multiple x EBITDA before stock comp (metric 1) or revenue (metric 2)')
            v(f'p{n}', f'Year-{n} share price', f"=MAX(0.01,(D{r}+{C}{pos['cash']}-{C}{pos['debt']}+{s('other_claims')})/{C}{pos['sh']})", 'px')
            v(f'y{n}', f'Years held', f"=({C}$5-{m.G['valdate']})/365.25", '0.0'); v(f'irr{n}', f'Year-{n} annual return (IRR) from today', f"=(({A[f'p{n}']}+{A[f'y{n}']}*{s('div_ps')})/{m.G['price']})^(1/{A[f'y{n}']})-1", 'p', bold=True, note='Dividends added without reinvestment')
        v('pvexit', 'Year-5 exit price discounted to today', f"={A['p5']}/(1+{s('wacc')})^{A['y5']}", 'px')
        cus = c.get('custom_value'); v('cust', 'Company-specific method value per share', cus(m, si) if cus else '=0', 'px', note=c.get('custom_note', 'Not used'))
        v('val', 'Scenario value per share', f"={s('w_dcf')}*{A['dcf']}+{s('w_exit')}*{A['pvexit']}+{s('w_cust')}*{A['cust']}", 'px', bold=True, note='Weights on Inputs')
        v('imp', 'Value at final forecast year as multiple of its EBITDA before stock comp', f"=IF({T}{pos['ebitda_adj']}>0,({A['fade0']}+{A['tv']})/{T}{pos['ebitda_adj']},0)", 'x')
        fc = f"{L(m.col['fq',0])}"
        m.checks += [(f'{name}: balance sheet balances in every forecast period', f"=SUMPRODUCT(ABS({name}!{fc}{pos['bs_chk']}:{T}{pos['bs_chk']}))<0.01"),
            (f'{name}: opening balance sheet balances', f"=ABS({name}!{lq}{pos['assets']}-{name}!{lq}{pos['liab_eq']})<0.6"),
            (f'{name}: cash never below zero', f"=MIN({name}!{fc}{pos['cash']}:{T}{pos['cash']})>=-0.01"),
            (f'{name}: cash roll-forward ties to cash flow statement', f"=ABS({name}!{T}{pos['cash']}-{name}!{lq}{pos['cash']}-SUM({name}!{fc}{pos['dcash']}:{L(m.col['fq',m.nq-1])}{pos['dcash']})-SUM({name}!{L(m.col['fy',3])}{pos['dcash']}:{T}{pos['dcash']}))<0.01"),
            (f'{name}: opening PP&E classes sum to reported PP&E', f"=ABS({'+'.join(name+'!'+lq+str(pos['ppe_'+k[0]]) for k in c['ppe_classes'])}-{m.h('Q','ppe',aqe[-1])})<0.6"),
            (f'{name}: opening debt tranches sum to reported debt', f"=ABS({'+'.join([name+'!'+lq+str(pos['debt_'+k[0]]) for k in c['debt']] or ['0'])}-{m.h('Q','debt',aqe[-1])})<0.6"),
            (f'{name}: quarters sum to annual driver revenue', f"=ABS(SUM({name}!{L(m.col['fq',m.stub])}{pos['rev']}:{L(m.col['fq',m.stub+m.ppy-1])}{pos['rev']})-{name}!{L(m.col['fy',1])}{pos['rev_d']})<0.01"),
            (f'{name}: discount rate above terminal growth', f"={name}!{s('wacc')}>{name}!{s('tg')}")]
        m.R = pos; m.A = getattr(m, 'A', {}); m.A[name] = A
        ws.column_dimensions['A'].width = 58; ws.column_dimensions['B'].width = 8; ws.column_dimensions['C'].width = 14; ws.column_dimensions['D'].width = 13; ws.freeze_panes = 'E6'
    # value at year 10 of growth fading in even steps to terminal growth (closed form in log growth, so it can sit in one cell)
    @staticmethod
    def fade_sum(np_, w, g, ro, d, n, K):
        lv = f'EXP({K}*LN(1+{g})+{d}*({K}-{K}*({K}+1)/(2*({n}+1))))'; gk = f'(EXP(LN(1+{g})+{d}*(1-{K}/({n}+1)))-1)'
        return f'SUMPRODUCT(({K}<={n})*{np_}*{lv}*(1-{gk}/{ro})/(1+{w})^({K}-0.5))'
    @staticmethod
    def fade_tv(np_, w, g, ro, d, n):
        return f'{np_}*EXP({n}*LN(1+{g})+{d}*{n}/2)*(1+{g})*(1-{g}/{ro})/({w}-{g})/(1+{w})^({n}-0.5)'
    def ref(m, name, k, kd, i): return f'{name}!{L(m.col[kd,i])}{m.R[k]}'
    def val(m, name, k): return f'{name}!{m.A[name][k]}'
    def sel(m, f): return '=CHOOSE('+m.G['selector']+','+','.join(f(n) for n in CASES)+')'

    # ---------- Selected-case statements
    def statements(m):
        c = m.c; segs = [('rev_'+s[0], 'Revenue: '+s[1], 'seg_'+s[0]) for s in c['segments']]
        defs = {'IS': ('Income statement', segs+[('rev', 'Total revenue', 'rev'), ('cogs', 'Cost of revenue', 'cogs'), ('gp', 'Gross profit', 'gp'), ('rnd', 'Research and development', 'rnd'), ('sga', 'Selling, general and administrative', 'sga'), ('other_opex', 'Other operating items', 'other_opex'), ('ebit', 'Operating income', 'ebit'), ('int_exp', 'Interest expense', 'int_exp'), ('int_inc', 'Interest income and other', 'int_inc'), ('pbt', 'Pretax income', 'pbt'), ('tax', 'Income tax', 'tax'), ('ni', 'Net income', 'ni'), ('sh', 'Diluted shares (m)', 'shares_wtd'), ('eps', 'Earnings per share', None), None, ('da', 'D&A', 'da'), ('sbc', 'Stock-based compensation', 'sbc'), ('ebitda', 'EBITDA after stock comp', 'ebitda'), ('ebitda_adj', 'EBITDA before stock comp', 'ebitda_adj')]),
            'BS': ('Balance sheet', [('cash', 'Cash, restricted cash and marketable securities', 'cash'), ('ar', 'Receivables and contract assets', 'ar'), ('inv', 'Inventory', 'inv'), ('oca', 'Other current assets', 'oca'), ('ppe', 'Property, plant and equipment', 'ppe'), ('intang', 'Intangibles', 'intang'), ('goodwill', 'Goodwill', 'goodwill'), ('onca', 'Other non-current assets', 'onca'), ('assets', 'Total assets', 'assets'), ('ap', 'Payables and accrued', 'ap'), ('cl', 'Contract liabilities', 'cl'), ('ocl', 'Other current liabilities', 'ocl'), ('debt', 'Debt', 'debt'), ('oncl', 'Other non-current liabilities', 'oncl'), ('equity', 'Equity', 'equity'), ('liab_eq', 'Total liabilities and equity', 'liab_eq'), ('bs_chk', 'Balance check', 'bs_chk')]),
            'CF': ('Cash flow statement', [('ni', 'Net income', 'ni'), ('da', 'D&A', 'da'), ('sbc', 'Stock-based compensation', 'sbc'), ('dnwc', 'Less: increase in working capital', None), ('cfo', 'Cash from operations', 'cfo'), ('capex', 'Less: capital expenditure', 'capex'), ('acq', 'Less: acquisitions, net of cash', 'acq'), ('fcf', 'Free cash flow', 'fcf'), ('ddebt', 'Net borrowing', None), ('raise_s', 'Planned equity raise', None), ('raise_x', 'Extra equity to keep minimum cash', None), ('bb', 'Less: buybacks', None), ('dv', 'Less: dividends', None), ('cff', 'Cash from financing', None), ('dcash', 'Net change in cash', None), ('cash', 'Closing cash and securities', 'cash')])}
        ha = sorted(m.H['A']['cols'])[-4:]; hq = sorted(m.H['Q']['cols'])[-2*m.ppy:]
        ha = [e for e in ha if dt.date.fromisoformat(e) < m.fye[0] or not m.stub]
        for t, (nm, ls) in defs.items():
            ws = m.title(t, f"{c['name']} - {nm.lower()}, selected case", f"{c['cur']} millions. Case shown:"); m.put(ws, 2, 3, m.sel(lambda n: f'"{n}"'), bold=True)
            cols = [('A', e) for e in ha]+[('Y', y) for y in range(m.Y) if y or m.stub]+[('gap', 0)]+[('Q', e) for e in hq]+[('F', i) for i in range(m.nq)]
            m.scol = {x: 2+i for i, x in enumerate(cols)}; m.srow = getattr(m, 'srow', {}); m.srow[t] = {}
            m.head(ws, 3, ['Line'])
            for x, cc in m.scol.items():
                if x[0] == 'gap': continue
                d = {'A': lambda: c['fy_label'](dt.date.fromisoformat(x[1]))+' A', 'Y': lambda: m.fyl[x[1]]+' E', 'Q': lambda: m.ql(dt.date.fromisoformat(x[1]))+' A', 'F': lambda: m.ql(m.fq[x[1]])+' E'}[x[0]](); m.head(ws, 3, [d], cc); ws.column_dimensions[L(cc)].width = 11.5
            r = 3
            for ln in ls:
                r += 1
                if not ln: continue
                k, lab, hk = ln; m.srow[t][k] = r; b = k in ('rev', 'gp', 'ebit', 'ni', 'assets', 'liab_eq', 'cfo', 'fcf', 'dcash', 'cash', 'ebitda_adj'); m.put(ws, r, 1, lab, bold=b)
                for x, cc in m.scol.items():
                    fr = {'A': 'A', 'Q': 'Q'}.get(x[0]); fmt = 'n2' if k == 'eps' else 'm'
                    if fr:
                        if k == 'eps': f = f"=IFERROR({L(cc)}{m.srow['IS']['ni']}/{L(cc)}{m.srow['IS']['sh']},0)" if c['hist'][fr][x[1]].get('shares_wtd') else None
                        else: f = '='+m.h(fr, hk, x[1]) if hk and (c['hist'][fr][x[1]].get(hk) is not None or hk in ('gp', 'ebit', 'pbt', 'ni', 'ebitda', 'ebitda_adj', 'fcf', 'assets', 'liab_eq', 'bs_chk')) else None
                        if f: m.put(ws, r, cc, f, fmt, bold=b, fill=ACT)
                    elif x[0] in 'YF': m.put(ws, r, cc, m.sel(lambda n: m.ref(n, k, 'fy' if x[0] == 'Y' else 'fq', x[1])), fmt, bold=b)
            ws.column_dimensions['A'].width = 46; ws.freeze_panes = 'B4'
        ws = m.sheets['CF']; m.put(ws, 21, 1, 'Historical columns show reported lines; financing detail for history is on Hist_A and Hist_Q.', italic=True)
        # Metrics
        ws = m.title('Metrics', 'Key metrics: reported vs forecast (selected case)', 'All formulas on IS / BS / CF. Compare the forecast columns with what the company has actually delivered.')
        cols = [x for x in m.scol if x[0] in 'AY']; m.head(ws, 3, ['Metric']+[m.sheets['IS'].cell(3, m.scol[x]).value for x in cols])
        mets = [('Revenue growth', 'p', 'G', 'rev'), ('Gross margin', 'p', 'IS:gp', 'rev'), ('R&D % of revenue', 'p', 'IS:rnd', 'rev'), ('SG&A % of revenue', 'p', 'IS:sga', 'rev'), ('Operating margin', 'p', 'IS:ebit', 'rev'), ('EBITDA margin before stock comp', 'p', 'IS:ebitda_adj', 'rev'), ('Stock comp % of revenue', 'p', 'IS:sbc', 'rev'), ('Capex % of revenue', 'p', 'CF:capex', 'rev'), ('Free cash flow margin', 'p', 'CF:fcf', 'rev'), ('Free cash flow', 'm', 'CF:fcf', None), ('Cash and securities', 'm', 'BS:cash', None), ('Debt', 'm', 'BS:debt', None), ('Diluted shares (m)', 'm', 'IS:sh', None), ('Share count growth', 'p', 'G', 'sh'), ('Receivables % of revenue', 'p', 'BS:ar', 'rev'), ('Inventory % of revenue', 'p', 'BS:inv', 'rev'), ('Contract liabilities % of revenue', 'p', 'BS:cl', 'rev'), ('Revenue / (PP&E + working capital)', 'x', 'CT', None)]
        for j, (lab, fmt, a, b) in enumerate(mets):
            r = 4+j; m.put(ws, r, 1, lab)
            for i, x in enumerate(cols):
                cc = L(m.scol[x]); g = lambda t, k: f'{t}!{cc}{m.srow[t][k]}'
                if a == 'G':
                    if i == 0: continue
                    pc = L(m.scol[cols[i-1]]); f = f"=IFERROR({g('IS',b)}/IS!{pc}{m.srow['IS'][b]}-1,0)"
                elif a == 'CT': f = f"=IFERROR({g('IS','rev')}/({g('BS','ppe')}+{g('BS','ar')}+{g('BS','inv')}-{g('BS','ap')}-{g('BS','cl')}),0)"
                else: t, k = a.split(':'); f = f"=IFERROR({g(t,k)}/{g('IS',b)},0)" if b else f'={g(t,k)}'
                m.put(ws, r, 2+i, f, fmt, fill=ACT if x[0] == 'A' else None)
        m.metcols = cols; ws.column_dimensions['A'].width = 42; ws.freeze_panes = 'B4'
        r = 4+len(mets)+1
        if c.get('unit_econ'):
            m.sec(ws, r, 'Unit economics (selected case)', 1+len(cols)); r += 1
            for lab, fmt, f in c['unit_econ']:
                m.put(ws, r, 1, lab)
                for i, x in enumerate(cols):
                    if x[0] == 'Y': m.put(ws, r, 2+i, m.sel(lambda n: '('+re.sub(r'\{(\w+)\}', lambda z: m.ref(n, z[1], 'fy', x[1]), f)+')'), fmt)
                r += 1

    # ---------- Valuation, sensitivity, reverse DCF, comps, guidance, checks, summary
    def valuation(m):
        c = m.c; ws = m.title('Valuation', f"{c['name']} - valuation by scenario", c['val_note']); m.head(ws, 4, ['', *CASES, 'Probability-weighted', 'Selected case'])
        rows = [('Probability', 'prob', 'p'), None, ('Discount rate', 's:wacc', 'p'), ('Terminal growth', 's:tg', 'p'), ('Terminal operating margin', 's:tm', 'p'), ('Present value of forecast cash flows', 'pvf', 'm0'), ('Present value of cash flows after that (fade, then terminal)', 'pvtv', 'm0'), ('Enterprise value (DCF)', 'ev', 'm0'), ('Share of value from after year 10', 'tvs', 'p'), ('   of which after year 20', 'tvs2', 'p'), ('Implied year-10 value / year-10 EBITDA', 'imp', 'x'), ('Equity value before converts', 'eq0', 'm0'), ('Diluted shares used (m)', 'dsh', 'm'), None,
                ('DCF value per share', 'dcf', 'px'), ('Year-5 exit value, discounted, per share', 'pvexit', 'px'), ('Company-specific method per share', 'cust', 'px'), ('Weight: DCF', 's:w_dcf', 'p'), ('Weight: year-5 exit', 's:w_exit', 'p'), ('Weight: company-specific', 's:w_cust', 'p'), ('SCENARIO VALUE PER SHARE', 'val', 'px'), ('Upside / (downside) to current price', 'UP', 'p'), None, ('Year-5 share price', 'p5', 'px'), ('5-year IRR', 'irr5', 'p'), ('Year-10 share price', 'p10', 'px'), ('10-year IRR', 'irr10', 'p')]
        r = 4; V = {}
        for x in rows:
            r += 1
            if not x: continue
            lab, k, f = x; V[k] = r; b = k in ('val', 'irr5', 'irr10'); m.put(ws, r, 1, lab, bold=b)
            for i, n in enumerate(CASES):
                C = L(2+i); v = f"={n}!$D${m.sr['prob']}" if k == 'prob' else f'={n}!$D${m.sr[k[2:]]}' if k.startswith('s:') else f"={C}{V.get('val')}/{m.G['price']}-1" if k == 'UP' else '='+m.val(n, k)
                m.put(ws, r, 2+i, v, f, bold=b)
            m.put(ws, r, 6, f"=INDEX(B{r}:D{r},1,{m.G['selector']})", f)
            P = f"$B${V['prob']}:$D${V['prob']}"
            if k == 'prob': m.put(ws, r, 5, f'=SUM(B{r}:D{r})', f)
            elif k in ('dcf', 'pvexit', 'cust', 'val', 'p5', 'p10'): m.put(ws, r, 5, f'=SUMPRODUCT({P},B{r}:D{r})', f, bold=b)
            elif k == 'UP': m.put(ws, r, 5, f"=E{V['val']}/{m.G['price']}-1", f)
            elif k in ('irr5', 'irr10'):
                n = k[3:]; m.put(ws, r, 5, f"=((E{V['p'+n]}+{m.val('Base','y'+n)}*({'+'.join(L(2+i)+str(V['prob'])+'*'+n_+'!$D$'+str(m.sr['div_ps']) for i,n_ in enumerate(CASES))}))/{m.G['price']})^(1/{m.val('Base','y'+n)})-1", f, bold=True)
        r += 1; m.put(ws, r, 1, 'Simple average of scenario 5-year IRRs, probability-weighted'); m.put(ws, r, 5, f"=SUMPRODUCT($B${V['prob']}:$D${V['prob']},B{V['irr5']}:D{V['irr5']})", 'p'); V['irr5avg'] = r
        r += 1; m.put(ws, r, 1, 'The weighted IRR above is the return on the probability-weighted future price. It is higher than the average of the IRRs because one big winner lifts the mean.', italic=True)
        r += 2; m.put(ws, r, 1, 'When to buy: see the BuyZone tab.', bold=True)
        r += 1; m.put(ws, r, 1, 'Bear case loss from current price'); m.put(ws, r, 2, f"=B{V['UP']}", 'p')
        r += 2; m.sec(ws, r, 'How sensitive is the answer to the probabilities?', 6); r += 1; m.head(ws, r, ['Bear probability', 'Bull probability', 'Base probability', 'Weighted value', 'vs price', 'Price against this value (for the signal see BuyZone)'])
        for bp in (.2, .3, .4, .5, .6):
            for up in (.1, .2, .3):
                if bp+up > .95: continue
                r += 1; m.put(ws, r, 1, bp, 'p', BLUE); m.put(ws, r, 2, up, 'p', BLUE); m.put(ws, r, 3, f'=1-A{r}-B{r}', 'p'); m.put(ws, r, 4, f"=A{r}*$B${V['val']}+C{r}*$C${V['val']}+B{r}*$D${V['val']}", 'px'); m.put(ws, r, 5, f"=D{r}/{m.G['price']}-1", 'p'); m.put(ws, r, 6, f"=IF(D{r}*(1-{m.G['mos']})>={m.G['price']},\"25% or more below value\",IF(D{r}>={m.G['price']},\"Below value\",\"Above value\"))")
        ws.column_dimensions['A'].width = 62
        for x in 'BCDEF': ws.column_dimensions[x].width = 17
        m.V = V; m.checks += [('Probabilities sum to 100%', f"=ABS(Valuation!E{V['prob']}-1)<0.0001"), ('Method weights sum to 100% in each case', f"=ABS(SUM(Valuation!B{V['s:w_dcf']}:D{V['s:w_cust']})-3)<0.0001")]

        # Sensitivity
        ws = m.title('Sensitivity', 'Sensitivity of DCF value per share (selected case)', 'Every cell is a live formula. Share count and net cash are held at the selected case. Growth and margin tables scale the cash flow strip instead of re-running the full model; the centre cell ties to the DCF.')
        n = m.nq+m.Y-(3 if m.stub else 3); src = [('fq', i) for i in range(m.nq)]+[('fy', y) for y in range(3, m.Y)]
        m.put(ws, 4, 1, 'Period'); strip = [('ufcf', 'Unlevered free cash flow', 'm'), ('rev', 'Revenue', 'm'), ('t', 'Discount period (years)', '0.00')]
        for j, x in enumerate(src): m.head(ws, 4, [m.ql(m.fq[x[1]]) if x[0] == 'fq' else m.fyl[x[1]]], 2+j)
        for i, (k, lab, f) in enumerate(strip):
            m.put(ws, 5+i, 1, lab)
            for j, x in enumerate(src): m.put(ws, 5+i, 2+j, m.sel(lambda z: m.ref(z, k, *x)), f)
        m.put(ws, 8, 1, 'Margin change phase-in (full after 3 years)')
        e = L(1+len(src))
        for j in range(len(src)): m.put(ws, 8, 2+j, f'=MIN(1,{L(2+j)}7/3)', '0.00')
        X = {}; rr = 10
        for k, lab, f, fmt in [('wacc', 'Discount rate', lambda z: f'{z}!$D${m.sr["wacc"]}', 'p'), ('tg', 'Terminal growth', lambda z: f'{z}!$D${m.sr["tg"]}', 'p'), ('tm', 'Terminal operating margin', lambda z: f'{z}!$D${m.sr["tm"]}', 'p'), ('ronic', 'Return on new capital', lambda z: f'{z}!$D${m.sr["ronic"]}', 'p'), ('tax', 'Tax rate', lambda z: f'{z}!$D${m.sr["tax_rate"]}', 'p'),
                          ('net', 'Net cash and other claims after converts', lambda z: f"({m.val(z,'eq0')}-{m.val(z,'ev')}-{m.val(z,'cvd')})", 'm'), ('sh', 'Diluted shares', lambda z: m.val(z, 'dsh'), 'm'), ('g0', 'Final-year growth used in fade', lambda z: f"EXP({m.val(z,'d')}+LN(1+{z}!$D${m.sr['tg']}))-1", 'p'), ('T', 'Years to terminal date', lambda z: f"({z}!{L(m.lastcol)}$5-{m.G['valdate']})/365", '0.00'), ('dcf', 'DCF value per share (model)', lambda z: m.val(z, 'dcf'), 'px')]:
            rr += 1; m.put(ws, rr, 1, lab); m.put(ws, rr, 2, m.sel(f), fmt); X[k] = f'$B${rr}'
        u, rv, t, ph = (f'$B${q}:${e}${q}' for q in (5, 6, 7, 8)); lastrev = f'${e}$6'
        m.put(ws, 9, 1, 'Fade year'); K9 = f'$B$9:${L(21)}$9'
        for j in range(20): m.put(ws, 9, 2+j, j+1, 'i')
        def px(w=X['wacc'], g=X['tg'], tm=X['tm'], dg='0', dm='0'):
            np_ = f"({lastrev}*(1+{dg})^{X['T']}*({tm}+{dm})*(1-{X['tax']}))"; d = f"MAX(0,LN(1+{X['g0']}+{dg})-LN(1+{g}))"; fd = m.G['fade']
            return f"=MAX(0,(SUMPRODUCT(({u}*(1+{dg})^{t}+{rv}*(1+{dg})^{t}*{dm}*{ph}*(1-{X['tax']}))/(1+{w})^{t})+({m.fade_sum(np_, w, g, X['ronic'], d, fd, K9)}+{m.fade_tv(np_, w, g, X['ronic'], d, fd)})/(1+{w})^{X['T']}+{X['net']})/{X['sh']})"
        def table(r, ttl, rl, cl, rs, cs, f, rf='p', cf='p', base_r=None, base_c=None):
            m.sec(ws, r, ttl, 9); m.put(ws, r+1, 1, f'{rl} (down) / {cl} (across)', italic=True)
            for j, d in enumerate(cs): m.put(ws, r+1, 3+j, f'={base_c}+({d})' if base_c else d, cf, bold=True)
            for i, d in enumerate(rs):
                m.put(ws, r+2+i, 2, f'={base_r}+({d})' if base_r else d, rf, bold=True)
                for j in range(len(cs)): x = m.put(ws, r+2+i, 3+j, f(f'$B{r+2+i}', f'{L(3+j)}${r+1}'), 'px'); x.fill = KEYF if (i == len(rs)//2 and j == len(cs)//2) else PatternFill()
            return f'{L(3+len(cs)//2)}{r+2+len(rs)//2}'
        r = rr+2; dw = [-.02, -.01, 0, .01, .02]
        a1 = table(r, 'Discount rate vs terminal growth', 'Discount rate', 'terminal growth', dw, [-.01, -.005, 0, .005, .01], lambda R_, C_: px(w=R_, g=C_), base_r=X['wacc'], base_c=X['tg'])
        a2 = table(r+9, 'Discount rate vs terminal operating margin', 'Discount rate', 'terminal margin', dw, [-.08, -.04, 0, .04, .08], lambda R_, C_: px(w=R_, tm=C_), base_r=X['wacc'], base_c=X['tm'])
        a3 = table(r+18, 'Change in annual revenue growth vs change in operating margin (every year)', 'Growth change per year', 'margin change', [-.06, -.03, 0, .03, .06], [-.06, -.03, 0, .03, .06], lambda R_, C_: px(dg=R_, dm=C_))
        for q, a in (('discount/terminal', a1), ('discount/margin', a2), ('growth/margin', a3)): m.checks.append((f'Sensitivity centre cell ties to DCF ({q})', f"=ABS(Sensitivity!{a}-MAX(0,Sensitivity!{X['dcf'].replace('$','')}))<0.02"))
        ws.column_dimensions['A'].width = 48; ws.freeze_panes = 'B5'
        m.sens = {'r': r}
        # Reverse DCF
        ws = m.title('ReverseDCF', 'Reverse DCF: what must happen for today\'s price to be fair?', 'Independent of my forecast. Revenue grows at one constant rate for 10 years, then growth (capped at 20% from year 11) fades to the terminal rate over the next 10. Operating margin moves in a straight line from today to the target, and growth needs capital. The table solves for the growth rate that gives today\'s enterprise value.')
        g = c['reverse']; P = {}; r = 3
        fwd = m.G
        items = [('ev', 'Enterprise value at current price', f"={N(m,'mktcap')}-({m.val('Base','cash0')}+{m.val('Base','dealc')}+{m.val('Base','debt0')}+{m.val('Base','oth')})+SUMPRODUCT(({m.G['price']}<={m.named['cv_k']})*{m.named['cv_p']})", 'm0', 'Diluted market value less net cash (after deals)'),
                 ('r0', 'Trailing revenue incl. acquired businesses', f"={m.ref('Base','ttm','aq',m.ppy-1)}", 'm', 'Last twelve months'), ('m0', 'Starting operating margin', g['m0'], 'p', g['m0_why']), ('s2c', 'Revenue per unit of new capital', g['s2c'], 'n2', g['s2c_why']), ('tax', 'Tax rate', f"=Base!$D${m.sr['tax_rate']}", 'p', 'Inputs'), ('w', 'Discount rate', f"=Base!$D${m.sr['wacc']}", 'p', 'Base case'), ('tg', 'Terminal growth', f"=Base!$D${m.sr['tg']}", 'p', 'Base case'), ('ron', 'Return on new capital after year 10', f"=Base!$D${m.sr['ronic']}", 'p', 'Base case')]
        for k, lab, v, f, why in items: r += 1; m.put(ws, r, 1, lab); m.put(ws, r, 2, v, f, BLUE if not isinstance(v, str) else None); m.put(ws, r, 3, why, italic=True); P[k] = f'$B${r}'
        r += 2; m.put(ws, r, 1, 'Year'); yr = r
        for j in range(10): m.put(ws, r, 2+j, j+1, 'i')
        Yv = f'$B${yr}:$K${yr}'; r += 3; mg = g['margins']; m.sec(ws, r, 'Enterprise value by growth rate (down) and year-10 operating margin (across)', 8); r += 1; hr = r
        m.put(ws, r, 1, 'Constant revenue growth', bold=True)
        for j, x in enumerate(mg): m.put(ws, r, 2+j, x, 'p', BLUE, bold=True)
        r0 = r+1; m.put(ws, yr+1, 1, 'Fade year'); KR = f'$B${yr+1}:$U${yr+1}'
        for j in range(20): m.put(ws, yr+1, 2+j, j+1, 'i')
        for i in range(41):
            r += 1; m.put(ws, r, 1, f'=A{r-1}+0.02' if i else -.1, 'p', None if i else BLUE)
            for j in range(len(mg)):
                G = f'$A{r}'; M = f'{L(2+j)}${hr}'
                m.put(ws, r, 2+j, f"=SUMPRODUCT({P['r0']}*(1+{G})^{Yv}*(({P['m0']}+({M}-{P['m0']})*{Yv}/10)*(1-{P['tax']}*(({P['m0']}+({M}-{P['m0']})*{Yv}/10)>0))-{G}/(1+{G})/{P['s2c']})/(1+{P['w']})^({Yv}-0.5))+("+m.fade_sum(f"({P['r0']}*(1+{G})^10*{M}*(1-{P['tax']}))", P['w'], P['tg'], P['ron'], f"MAX(0,LN(1+MIN(0.2,{G}))-LN(1+{P['tg']}))", m.G['fade'], KR)+"+"+m.fade_tv(f"({P['r0']}*(1+{G})^10*{M}*(1-{P['tax']}))", P['w'], P['tg'], P['ron'], f"MAX(0,LN(1+MIN(0.2,{G}))-LN(1+{P['tg']}))", m.G['fade'])+f")/(1+{P['w']})^10", 'm0')
        r1 = r; r += 2; m.sec(ws, r, 'Growth needed to justify today\'s price', 8); V2 = {}
        for lab, k in (('Implied revenue growth per year for 10 years', 'g'), ('Implied revenue in year 10', 'rev'), ('Implied year-10 revenue as multiple of today', 'mult')):
            r += 1; m.put(ws, r, 1, lab, bold=True); V2[k] = r
            for j in range(len(mg)):
                C = L(2+j); rg = f'{C}${r0}:{C}${r1}'; mt = f"MATCH({P['ev']},{rg},1)"
                f = f"=IFERROR(INDEX($A${r0}:$A${r1},{mt})+({P['ev']}-INDEX({rg},{mt}))/(INDEX({rg},{mt}+1)-INDEX({rg},{mt}))*0.02,\"above 70%\")" if k == 'g' else f'=IFERROR({P["r0"]}*(1+{C}{V2["g"]})^10,"n/a")' if k == 'rev' else f'=IFERROR((1+{C}{V2["g"]})^10,"n/a")'
                m.put(ws, r, 2+j, f, {'g': 'p', 'rev': 'm0', 'mult': 'x'}[k], bold=True)
        r += 2; m.put(ws, r, 1, 'For comparison: my revenue growth per year to the final forecast year', bold=True)
        for i, n in enumerate(CASES): r += 1; m.put(ws, r, 1, '   '+n); m.put(ws, r, 2, f"=({m.ref(n,'rev','fy',10)}/{P['r0']})^(1/10)-1", 'p'); m.put(ws, r, 3, f"={m.ref(n,'ebit','fy',10)}/{m.ref(n,'rev','fy',10)}", 'p'); V2['cmp'+n] = r
        m.put(ws, r-3, 3, 'Final-year operating margin', bold=True)
        for i, t_ in enumerate(g['verdict']): m.put(ws, r+2+i, 1, t_)
        ws.column_dimensions['A'].width = 62; m.V2 = V2; m.P2 = P; m.midm = 1+len(mg)//2
        for j in range(2, 12): ws.column_dimensions[L(j)].width = 14
        # Comps
        ws = m.title('Comps', 'Peer multiples', c.get('comps_note', 'Enterprise value and trailing results as published by StockAnalysis (S&P Global data); the subject company uses my diluted count and pro forma net cash.'))
        m.head(ws, 4, ['Company', 'Ticker', 'Enterprise value', 'Revenue (12m)', 'Gross profit (12m)', 'EBITDA (12m)', 'EV / sales', 'EV / gross profit', 'EV / EBITDA', 'Revenue growth (1y)', 'Source / as of']); r = 4
        for p_ in c['peers']:
            r += 1
            for j, x in enumerate(p_[:6]): m.put(ws, r, 1+j, x if x is not None else 'n/a', 'm0' if j > 1 else None, BLUE if j > 1 else None)
            for j, C in enumerate('DEF'): m.put(ws, r, 7+j, f'=IFERROR(IF({C}{r}>0,C{r}/{C}{r},"n/m"),"n/m")', 'x')
            m.put(ws, r, 10, p_[6] if p_[6] is not None else 'n/a', 'p', BLUE); m.put(ws, r, 11, p_[7])
        e_ = r; r += 1; m.put(ws, r, 1, 'Peer median', bold=True)
        for j in range(7, 11): m.put(ws, r, j, f'=IFERROR(MEDIAN({L(j)}5:{L(j)}{e_}),"n/m")', 'p' if j == 10 else 'x', bold=True)
        md = r; r += 1; m.put(ws, r, 1, c['name']+' (at current price)', bold=True); m.put(ws, r, 2, c['ticker']); m.put(ws, r, 3, f"=ReverseDCF!{P['ev']}", 'm0'); m.put(ws, r, 4, f"=ReverseDCF!{P['r0']}", 'm0')
        m.put(ws, r, 5, c['comp_gp'] if isinstance(c.get('comp_gp'), str) else c.get('comp_gp'), 'm0', BLUE); m.put(ws, r, 6, c.get('comp_ebitda'), 'm0', BLUE); m.put(ws, r, 11, c.get('comp_src', ''))
        for j, C in enumerate('DEF'): m.put(ws, r, 7+j, f'=IFERROR(IF({C}{r}>0,C{r}/{C}{r},"n/m"),"n/m")', 'x', bold=True)
        m.compr = r; r += 2; m.sec(ws, r, 'Value per share at the peer median', 6)
        for lab, C, j in (('EV / sales', 'D', 7), ('EV / gross profit', 'E', 8), ('EV / EBITDA', 'F', 9)):
            r += 1; m.put(ws, r, 1, lab); K, Pn, Nn, px = m.named['cv_k'], m.named['cv_p'], m.named['cv_n'], m.G['price']; eq = f"{L(j)}{md}*{C}{m.compr}+{m.named['mktcap']}-C{m.compr}"
            m.put(ws, r, 4, f"=IFERROR(({eq})/{m.named['sh_fd']},\"n/m\")", 'px'); m.put(ws, r, 5, 'first pass: converts treated as at the current price', italic=True)
            sw = lambda q: f"SUMPRODUCT(((D{r}>{K})-({px}>{K}))*{q})"  # a convert that is worth its shares today may be debt at this value, or the reverse
            m.put(ws, r, 3, f"=IFERROR(({eq}+{sw(Pn)})/({m.named['sh_fd']}+{sw(Nn)}),\"n/m\")", 'px')
        m.put(ws, r+1, 1, 'Cross-check only. Peer multiples say what others pay, not what the business is worth.', italic=True)
        for j, w in enumerate((40, 9, 16, 14, 16, 14, 11, 14, 12, 14, 60)): ws.column_dimensions[L(1+j)].width = w

    def frontier(m):
        """What the shares are worth if the big idea fully works. Outside the weighted value on purpose: it shows the odds the price implies."""
        c = m.c; f = c['frontier']; V = m.V; ws = m.title('Frontier', 'If the future arrives: ' + f['title'], f['story']); m.fr = F_ = {}; r = 3
        m.head(ws, r, ['Item', 'Value', 'Why / source']); W = f"Valuation!E{V['val']}"; pr = m.G['price']
        def line(k, lab, v, fmt, why='', bold=False):
            nonlocal r; r += 1; F_[k] = r; m.put(ws, r, 1, lab, bold=bold); m.put(ws, r, 2, v, fmt, BLUE if not (isinstance(v, str) and v.startswith('=')) else None, bold=bold); m.put(ws, r, 3, why, wrap=True)
        line('yr', 'Years until it happens', f.get('years', 10), 'n2', f.get('years_why', 'Ten years from the price date'))
        line('rev', 'Revenue in that year', f['rev'], 'm0', f['rev_why']); line('mg', 'Operating margin after stock comp', f['margin'], 'p', f['margin_why'])
        line('mu', 'Enterprise value / operating profit', f['mult'], 'x', f['mult_why']); line('nc', 'Net cash in that year', f.get('net_cash', 0), 'm0', f.get('net_cash_why', 'Set to zero: cash raised is spent on growth'))
        line('sh', 'Diluted shares in that year (m)', f['shares'], 'm', f['shares_why'])
        b = lambda k: f'B{F_[k]}'
        line('px', 'Share price in that year', f"=({b('rev')}*{b('mg')}*{b('mu')}+{b('nc')})/{b('sh')}", 'px', bold=True); line('ret', 'Return a year from today', f"=({b('px')}/{pr})^(1/{b('yr')})-1", 'p'); line('x', 'Times your money', f"={b('px')}/{pr}", 'x')
        line('gr', 'Revenue growth a year this needs', f"=({b('rev')}/ReverseDCF!{m.P2['r0']})^(1/{b('yr')})-1", 'p'); line('pv', 'Worth today at the base discount rate', f"={b('px')}/(1+Base!$D${m.sr['wacc']})^{b('yr')}", 'px', bold=True)
        line('w', 'My weighted value (bear, base, bull)', '='+W, 'px'); line('odds', 'Chance of this outcome the price needs', f"=IF({W}>={pr},0,IF({b('pv')}<={pr},1,({pr}-{W})/({b('pv')}-{W})))", 'p', 'The rest of the odds are spread over my three cases as weighted. 100% means that even this outcome does not justify the price', bold=True)
        if 'my_odds' in f:
            line('me', 'My odds of it', f['my_odds'], 'p', f['my_odds_why']); line('vme', 'Weighted value including those odds', f"={b('me')}*{b('pv')}+(1-{b('me')})*{W}", 'px', bold=True)
        r += 1; m.head(ws, r+1, ['If you give it this chance', 'Value per share', 'Against today\'s price']); r += 1
        for q in (.05, .1, .2, .3): r += 1; m.put(ws, r, 1, q, 'p', BLUE); m.put(ws, r, 2, f"=A{r}*{b('pv')}+(1-A{r})*{W}", 'px'); m.put(ws, r, 3, f"=B{r}/{pr}-1", 'p'); F_[f'v{int(q*100)}'] = r
        for t in f.get('notes', []): r += 1; m.put(ws, r+1, 1, t)
        ws.column_dimensions['A'].width = 48; ws.column_dimensions['B'].width = 16; ws.column_dimensions['C'].width = 110

    def buyzone(m):
        """Two prices as ranges. Start buying at fair value (my odds of the big idea included), buy more a margin of safety below. The range comes from low and high year-5 multiples."""
        c = m.c; g = m.G; V = m.V; y = m.col['fy', 5]; C = L(y); ws = m.title('BuyZone', 'When to buy: two prices, each a range', 'An exact price is false precision, so each price is a range. It moves only the year-5 multiples; sales and margins stay as in each case.'); Z = m.zone = {}; r = 3
        alt = c.get('zone_alt'); hd = alt[0] if alt else ['Low multiples', 'My multiples', 'High multiples']; m.head(ws, r, ['', *hd, 'How it works']); f = [g['zl'], '1', g['zh']]
        def line(k, lab, vals, fmt, why='', bold=False):
            nonlocal r; r += 1; Z[k] = r; m.put(ws, r, 1, lab, bold=bold); [m.put(ws, r, 2+i, v, fmt, bold=bold) for i, v in enumerate(vals) if v is not None]; m.put(ws, r, 5, why, wrap=True); return r
        S = lambda n, k: f'{n}!$D${m.sr[k]}'; A = lambda n, k: f'{n}!{m.A[n][k]}'; X = lambda n, k: f'{n}!{C}{m.R[k]}'
        if alt:
            line('w', 'Weighted value (bear, base, bull)', ['='+alt[1](m)[0], f"=Valuation!E{V['val']}", '='+alt[1](m)[1]], 'px', alt[2])
        else:
            line('f', 'Year-5 multiple against mine', ['='+x for x in f], 'n2', 'Set on Inputs, same for every company')
            for n in CASES: line('s'+n, f'{n}: EV / sales in {m.fyl[5]}', [f"={x}*{A(n,'e5')}/{X(n,'rev')}" for x in f], 'x', 'What a buyer pays that year, per dollar of that year\'s sales')
            line('ebBase', f'Base: EV / EBITDA before stock comp in {m.fyl[5]}', [f"=IF({X('Base','ebitda_adj')}>0,{x}*{A('Base','e5')}/{X('Base','ebitda_adj')},0)" for x in f], 'x', 'Zero means no EBITDA that year')
            for n in CASES: line('p'+n, f'{n}: share price in {m.fyl[5]}', [f"=MAX(0.01,({x}*{A(n,'e5')}+{X(n,'cash')}-{X(n,'debt')}+{S(n,'other_claims')})/{X(n,'sh')})" for x in f], 'px')
            for n in CASES: line('v'+n, f'{n}: value per share today', [f"={A(n,'val')}+{S(n,'w_exit')}*({L(2+i)}{Z['p'+n]}/(1+{S(n,'wacc')})^{A(n,'y5')}-{A(n,'pvexit')})" for i in range(3)], 'px', 'Same method and weights as Valuation. The cash flow part does not move')
            line('w', 'Weighted value (bear, base, bull)', ['='+'+'.join(f"{S(n,'prob')}*{L(2+i)}{Z['v'+n]}" for n in CASES) for i in range(3)], 'px', 'The middle column ties to Valuation')
        F = getattr(m, 'fr', None) or {}; me, pv = (f"Frontier!$B${F['me']}", f"Frontier!$B${F['pv']}") if 'me' in F else ('0', '0')
        line('fv', 'Fair value, counting my odds of the big idea', [f"={me}*{pv}+(1-{me})*{L(2+i)}{Z['w']}" for i in range(3)], 'px', f"My odds and the big idea's value are on Frontier" if 'me' in F else 'No big-idea case for this company', bold=True)
        big = f"{pv}*(1+{S('Base','wacc')})^" ; V5, V10 = V['p5'], V['p10']; line('yrs', 'Years from the price date to the year-5 price', [None, f"={A('Base','y5')}"], 'n2')
        p5 = lambda i: '('+'+'.join(f"{S(n,'prob')}*{L(2+i)}{Z['p'+n]}" for n in CASES)+')' if not alt else f"Valuation!E{V5}"
        line('px5', f'My share price forecast in {m.fyl[5]}, counting the big idea', [f"={me}*{big}C{Z['yrs']}+(1-{me})*{p5(i)}" if i == 1 or (i == 2 and not alt) else None for i in range(3)], 'px', 'Odds times the year-5 price in each case. The big idea counts at what it would be worth that year', bold=True)
        line('px10', f'My share price forecast in {m.fyl[10]}, counting the big idea', [None, f"={me}*{big}(C{Z['yrs']}+5)+(1-{me})*Valuation!E{V10}"], 'px', 'Same, ten years out')
        r += 1; r += 1; m.sec(ws, r, 'The two prices', 5); r += 1; m.head(ws, r, ['', 'From', 'Middle', 'To', 'What to do'])
        v, mos = Z['fv'], g['mos']
        line('start', 'START BUYING', [f'=MIN(B{v},D{r+1}*(1-{mos}))', f'=MIN(C{v},D{r+1})', f"=MIN(D{v},C{Z['px5']}/(1+{g['zr']})^C{Z['yrs']})"], 'px', 'A small first position, only if the facts in the memo still hold. Top: value at high multiples, or the price that still returns the minimum each year on my own five-year share price forecast if that is lower', bold=True)
        line('more', 'BUY MORE', [f"=IF(B{v}*(1-{mos})<B{Z['start']},B{v}*(1-{mos}),B{Z['start']}*(1-{mos}))", f"=MIN(C{v}*(1-{mos}),B{Z['start']})", f"=B{Z['start']}"], 'px', 'Add. Below this range, check first whether something broke', bold=True); st, mo = Z['start'], Z['more']
        pr = g['price']; line('signal', 'Signal at the current price', [f'=IF({pr}>1.25*D{st},"Too dear",IF({pr}>D{st},"Watch",IF({pr}>B{st},"Start buying","Buy more")))'], None, 'Watch = within 25% above the start range', True); line('gap', 'Fall needed to reach the top of the start range', [f'=MIN(0,D{st}/{pr}-1)'], 'p')
        r += 2; m.sec(ws, r, 'What you pay and what you can expect', 5); r += 1; m.head(ws, r, ['At a price of', 'Price', 'EV / trailing sales', 'Return a year, my multiples', 'Return a year, high multiples'])
        K, Pn, Nn, sh = m.named['cv_k'], m.named['cv_p'], m.named['cv_n'], m.named['sh_fd']
        for k, lab, q in (('today', 'Today', f'={pr}'), ('at_hi', 'Top of the start range', f'=D{st}'), ('at_mid', 'Middle of the start range', f'=C{st}'), ('at_more', 'Middle of the buy-more range', f'=C{mo}')):
            r += 1; Z[k] = r; sw = lambda z: f"SUMPRODUCT(((B{r}>{K})-({pr}>{K}))*{z})"; m.put(ws, r, 1, lab); m.put(ws, r, 2, q, 'px')
            m.put(ws, r, 3, f"=(B{r}*({sh}+{sw(Nn)})-{sw(Pn)}-({m.named['mktcap']}-ReverseDCF!{m.P2['ev']}))/ReverseDCF!{m.P2['r0']}", 'x')
            for j, cc in ((4, 'C'),)+(((5, 'D'),) if not alt else ()): m.put(ws, r, j, f"=({cc}{Z['px5']}/B{r})^(1/C{Z['yrs']})-1", 'p')
        r += 1; m.put(ws, r, 1, 'Returns compare the price you pay with my own share price forecast five years out, big idea included.', italic=True)
        if not alt:
            yr = A('Base', 'y5'); nc = '+'.join(f"{S(n,'prob')}*({X(n,'cash')}-{X(n,'debt')}+{S(n,'other_claims')})/{X(n,'sh')}" for n in CASES); ev = '+'.join(f"{S(n,'prob')}*{A(n,'e5')}/{X(n,'sh')}" for n in CASES)
            r += 1; line('need', 'Multiple needed for 10% a year from today, against mine', [f"=({pr}*1.1^{yr}-({nc}))/({ev})"], 'x', 'Weighted year-5 price, big idea left out'); line('needs', f'   that is, base EV / sales in {m.fyl[5]}', [f"=B{Z['need']}*C{Z['sBase']}"], 'x')
        m.checks += [('Buy zone: middle column ties to the weighted value', f"=ABS(BuyZone!C{Z['w']}-Valuation!E{V['val']})<0.005"), ('Buy zone: ranges run from low to high', f'=AND(BuyZone!B{mo}<=BuyZone!D{mo},BuyZone!B{st}<=BuyZone!C{st},BuyZone!C{st}<=BuyZone!D{st})'), ('Buy zone: the top of the start range returns at least the minimum a year', f"=BuyZone!D{Z['at_hi']}>={g['zr']}-0.0001")]
        ws.column_dimensions['A'].width = 58; ws.column_dimensions['E'].width = 74
        for x in 'BCD': ws.column_dimensions[x].width = 20

    def guidance(m):
        c = m.c; ws = m.title('Guidance', 'My forecast vs company guidance vs analyst consensus', 'Model column is the base case.'); m.head(ws, 4, ['Metric', 'Period', 'Guidance low', 'Guidance high', 'Consensus', 'Model (base)', 'Model vs guidance midpoint', 'Model vs consensus', 'Why different', 'Source'])
        for i, (lab, per, lo, hi, con, ref, fmt, why, src) in enumerate(c['guidance']):
            r = 5+i; m.put(ws, r, 1, lab); m.put(ws, r, 2, per)
            for j, v in ((3, lo), (4, hi), (5, con)): m.put(ws, r, j, v if v is not None else 'n/a', fmt, BLUE)
            m.put(ws, r, 6, '='+re.sub(r'\{(\w+)@(fq|fy)(\d+)\}', lambda z: m.ref('Base', z[1], z[2], int(z[3])), ref), fmt)
            d = '-AVERAGE(C{0}:D{0})' if fmt == 'p' else '/AVERAGE(C{0}:D{0})-1'; e = '-E{0}' if fmt == 'p' else '/E{0}-1'
            m.put(ws, r, 7, ('=IFERROR(F{0}'+d+',"n/a")').format(r), 'p'); m.put(ws, r, 8, ('=IFERROR(F{0}'+e+',"n/a")').format(r), 'p'); m.put(ws, r, 9, why, wrap=True); m.put(ws, r, 10, src, wrap=True)
        for j, w in enumerate((34, 12, 13, 13, 13, 13, 16, 16, 70, 60)): ws.column_dimensions[L(1+j)].width = w

    def finish(m):
        c = m.c; ws = m.title('Checks', 'Model integrity checks', 'Every line must read TRUE.'); m.head(ws, 4, ['Check', 'Pass?'])
        for k in m.QI:
            if k.startswith('ph_'):
                for y in (0, 1, 2):
                    q = [i for i in range(m.nq) if m.qfy[i] == y]
                    if q: m.checks.append((f'Phasing sums to 100%: {k[3:]} {m.fyl[y]}', f'=ABS(SUM(Inputs!{L(5+q[0])}{m.QI[k]}:{L(5+q[-1])}{m.QI[k]})-1)<0.001'))
        am = [k for k in m.QI if k.startswith('adj_')]
        if am:
            sign = lambda k: '-' if k[4:].startswith(('ap', 'cl', 'ocl', 'debt', 'oncl', 'equity')) else '+'
            m.checks.append(('Acquisition entries balance (assets acquired = cash paid + liabilities + shares issued)', '=ABS(0'+''.join(f'{sign(k)}Inputs!E{m.QI[k]}' for k in am if k != 'adj_shares')+(f"-Inputs!E{m.QI['acq_cash']}" if 'acq_cash' in m.QI else '')+')<0.5'))
        for i, (lab, f) in enumerate(m.checks): m.put(ws, 5+i, 1, lab); m.put(ws, 5+i, 2, f, color=BLACK)
        e = 4+len(m.checks); m.put(ws, 2, 3, 'All pass?', bold=True); m.put(ws, 2, 4, f'=IF(COUNTIF(B5:B{e},TRUE)=ROWS(B5:B{e}),"ALL PASS","CHECK FAILED")', bold=True)
        ws.conditional_formatting.add(f'B5:B{e}', FormulaRule(formula=['B5=FALSE'], fill=PatternFill('solid', bgColor='FF9999'))); ws.column_dimensions['A'].width = 90; ws.column_dimensions['D'].width = 16
        ws = m.title('Sources', 'Source log', 'One line per reported figure used in Hist_A and Hist_Q, then other inputs.'); m.head(ws, 4, ['Item', 'Frequency', 'Period end', 'Value (raw units)', 'XBRL tag / location', 'Form', 'Accession or URL', 'Filed / as of'])
        for i, x in enumerate(c['sources']):
            for j, z in enumerate(x): m.put(ws, 5+i, 1+j, z)
        for j, w in enumerate((34, 10, 12, 18, 60, 10, 60, 14)): ws.column_dimensions[L(1+j)].width = w
        ws.freeze_panes = 'A5'
        # Summary
        ws = m.title('Summary', f"{c['name']} ({c['ticker']})", f"{c['cur']} millions unless stated. {c['gaap']}. Colours: blue = input, black = formula, green = link to another tab."); V = m.V
        kv = [('Verdict', c['verdict'], None), ('Model checks', '=Checks!D2', None), ('Share price', '='+m.G['price'], 'px'), ('Price date', '='+m.G['valdate'], 'd'), ('Start buying, from', f"=BuyZone!B{m.zone['start']}", 'px'), ('Start buying, up to', f"=BuyZone!D{m.zone['start']}", 'px'), ('Buy more, from', f"=BuyZone!B{m.zone['more']}", 'px'), ('Signal', f"=BuyZone!B{m.zone['signal']}", None), ('Fully diluted shares (m)', '='+m.named['sh_fd'], 'm'), ('Diluted market value', '='+m.named['mktcap'], 'm0'), ('Enterprise value', f"=ReverseDCF!{m.P2['ev']}", 'm0'), ('EV / trailing revenue', f"=ReverseDCF!{m.P2['ev']}/ReverseDCF!{m.P2['r0']}", 'x'), ('Growth per year implied by price (at %s margin)' % format(c['reverse']['margins'][len(c['reverse']['margins'])//2], '.0%'), f"=ReverseDCF!{L(m.midm+1)}{m.V2['g']}", 'p')]
        for i, (a, b, f) in enumerate(kv): m.put(ws, 4+i, 1, a, bold=True); m.put(ws, 4+i, 2, b, f, bold=i < 5)
        r = 4+len(kv)+1; m.head(ws, r, ['Scenario', *CASES, 'Weighted']);
        for lab, k, f in [('Probability', 'prob', 'p'), ('Value per share', 'val', 'px'), ('vs price', 'UP', 'p'), ('Terminal share of DCF value', 'tvs', 'p'), ('5-year IRR', 'irr5', 'p'), ('10-year IRR', 'irr10', 'p')]:
            r += 1; m.put(ws, r, 1, lab)
            for j in range(4):
                if j == 3 and k == 'tvs': continue
                m.put(ws, r, 2+j, f'=Valuation!{L(2+j)}{V[k]}', f)
        for lab, k, y in [(f'Revenue {m.fyl[y]}', 'rev', y) for y in (1, 5, 10)]+[(f'EBITDA before stock comp {m.fyl[y]}', 'ebitda_adj', y) for y in (1, 5, 10)]+[(f'Free cash flow {m.fyl[y]}', 'fcf', y) for y in (1, 5, 10)]+[(f'Diluted shares {m.fyl[10]}', 'sh', 10)]:
            r += 1; m.put(ws, r, 1, lab)
            for j, n in enumerate(CASES): m.put(ws, r, 2+j, '='+m.ref(n, k, 'fy', y), 'm0')
        r += 2; m.put(ws, r, 1, 'What happens in each case', bold=True)
        for n in CASES: r += 1; m.put(ws, r, 1, n+': '+c['case_story'][n])
        r += 2
        for t in c.get('summary_notes', []): m.put(ws, r, 1, t); r += 1
        ws.column_dimensions['A'].width = 50
        for x in 'BCDE': ws.column_dimensions[x].width = 16
        for w in m.wb: w.sheet_properties.pageSetUpPr = None; w.page_setup.orientation = 'landscape'; w.page_setup.fitToWidth = 1

    def build(m, path):
        m.standard_series(); m.inputs(); m.history(); m.shares(); m.rows = m.core_rows()
        for i, n in enumerate(CASES): m.scenario(i, n)
        for n, f in m.c.get('extra_tabs', {}).items(): f(m, m.sheets[n])
        m.statements(); m.valuation()
        if m.c.get('frontier'): m.frontier()
        m.buyzone(); m.guidance(); m.finish()
        if m.c['cur'] != 'USD':   # unit labels typed as '$m' in shared rows mean the company's own currency
            for ws in m.wb:
                for row in ws.iter_rows():
                    for x in row:
                        if x.value in ('$', '$m', '$m a year'): x.value = x.value.replace('$', m.c['cur']+' ' if len(x.value) > 1 else m.c['cur'])
        m.wb.save(path)
        meta = {'V': m.V, 'V2': m.V2, 'P2': m.P2, 'R': m.R, 'A': m.A, 'col': {f'{a}{b}': L(c) for (a, b), c in m.col.items()}, 'fyl': m.fyl, 'fq': [m.ql(d) for d in m.fq], 'aq': [m.ql(d) for d in m.aq], 'sr': m.sr, 'G': m.G, 'named': m.named, 'compr': m.compr, 'fr': getattr(m, 'fr', None), 'zone': m.zone}
        return meta


def N(m, k): return m.named[k]
