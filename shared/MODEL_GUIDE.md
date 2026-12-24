# How to build a company model with `modelkit`

`companies/T/model.py` must define `config()` returning a dict. `python shared/scripts/build.py T` does the rest.
`companies/RKLB/model.py` is the worked example: read it before writing a new one.

## Layout the engine produces
Inputs (every assumption, three cases side by side, with reason and source) -> Bear / Base / Bull sheets (three complete live models) -> IS / BS / CF (case picked by the selector) -> Valuation, Sensitivity, ReverseDCF, Comps, Metrics, Guidance, Checks, Sources, Summary.
All three cases are always live, so probability-weighted value and IRR never go stale when the selector or an input changes.

## Time axis
`last_actual` = last reported balance sheet. `stub` = reporting periods left in the current fiscal year (0 if the last report was a year-end). `ppy` = 4 or 2 (EOS).
Forecast quarters = stub + two full years, then annual to FY+10. `fyl[0]` = current fiscal year (its Inputs column covers ONLY the unreported stub periods; with stub 0 the column is skipped and each series has 10 values instead of 11).

## Config keys
| Key | Meaning |
|---|---|
| ticker, name, cur, gaap, fy_label (fn date->'FY26'), last_actual, stub, ppy | identity and calendar |
| price, price_date, price_src | use `market.close(T)` |
| segments | `[(key, label)]`. History needs `seg_<key>` in `hist`; driver rows must include `rev_<key>_d` |
| hist, sources | from `std.standard(T, override, fix, seg, kpis)`; EOS builds its own dict in the same shape |
| series | annual assumptions: `(key, label, unit, fmt, values or {'Bear':[],'Base':[],'Bull':[]}, reason or [r_bear,r_base,r_bull], source, seed?)` |
| scalars | one value per case: `(key, label, unit, fmt, value or [bear,base,bull], reason, source)` |
| qinputs | per forecast quarter: `ph_<seg>` phasing (defaults exist), deal entries `adj_<bs line>`, `acq_cash`, `pf_rev`, `adj_shares` |
| driver_rows | `Row(key,label,unit,fmt,d='=formula', d0='=first forecast year formula', ab=base-year value)` evaluated in annual columns |
| costs | `(key,label,group,segment or None,variable % series,fixed $ series or driver row)`; group = cogs, rnd, sga, other. Costs EXCLUDE D&A and stock comp, which come from their schedules |
| ppe_classes | `(key,label,'declining' or 'straight')`; needs series `dep_<key>_r` (rate, or $ a year for straight) and `capex_<key>_p` (% of revenue) or a driver row / series `capex_<key>_d` ($m) |
| debt | `(key,label)` tranches with series draw_/repay_/conv_/rate_ (missing ones default to zero). Converts also need scalar `cp_<key>` = conversion price |
| globals | `open_ppe_<k>`, `open_debt_<k>` (must sum to reported), `pf_q1..pf_qN` (acquired revenue in the last ppy actual periods), `cv_carry`=1 if converts sit inside reported debt |
| shares | basic / options / converts lists, `deal` shares issued after the balance sheet date |
| required scalars | prob, wacc, tg, tm, ronic, tax_rate, dep_cogs, am_cogs, sbc_cogs, sbc_rnd, min_cash, nol0, other_claims, exit_metric (1 EBITDA, 2 sales), exit_eb5, exit_s5, exit_eb10, exit_s10, div_ps, w_dcf, w_exit, w_cust |
| required series | sbc_pct, amort_d, cash_yield, px_index, ar_pct, inv_pct, oca_pct, ap_pct, cl_pct, ocl_pct |
| extra_tabs, custom_value, custom_note | company-specific tabs (for example rNPV) and the cell they feed into the scenario value |
| reverse, peers, comp_gp, comp_ebitda, guidance, unit_econ, case_story, val_note, verdict, summary_notes | see RKLB |

Formula tokens: `{k}` same column, `{k<}` previous period, `{k^}` fiscal-year column of this quarter, `{s.k}` scalar, `{g.k}` global, `{q.k}` quarterly input.

## Accounting choices built in (say so in the memo if they matter)
- Working capital uses trailing-12-month revenue ratios that glide from today's ratio to the year target.
- Stock comp is a cash-like cost in the DCF (never added back). In exit values and IRR it shows up as share count growth instead. Today's value per share uses fully diluted shares (treasury method, converts if-converted).
- Interest is on opening balances, so there is no circularity. If cash falls below `min_cash` the model issues equity at the scenario share price path and dilutes: that is how a forced raise shows up.
- After year 10, growth fades in even steps over `fade` years (default 10) from the final-year rate (capped at 20%) to terminal growth, with reinvestment = growth / return on new capital; then terminal value = NOPAT x (1 - g / RONIC) / (WACC - g). `tvs` = share of value after year 10, `tvs2` = share after the fade.
- Buy price = lower of (weighted value x (1 - margin of safety)) and the price at which the weighted year-5 price returns 15% a year. Same rule for every company.

## Judgment rules
- Discount rates: start at 10% for a profitable, moderate-risk business and go up for earlier stage. With the 10-year Treasury at 5.0%, below 9% needs an argument. Same rate across cases; risk belongs in the scenarios.
- Terminal growth 3 to 3.5% at most, final-year growth should have faded to under about 10% (otherwise the terminal value understates or overstates: explain).
- Bear must include a realistic way to lose most of the money, with named events. Probabilities need a sentence of justification each.
- Check implied market share and implied terminal multiple against peers. Compare with consensus and explain gaps.
- Every reason column says why, not just what. Sources are URLs or filing + table.

## Verdict rule (same for every company)
- **Buy now**: price at or below the buy price in the model.
- **Buy below $X**: a business worth owning, price within about 50% above X, and nothing important unresolved.
- **Watch**: worth following, but either the price is far above X or a dated event must resolve first. Name the event or price.
- **Avoid**: weighted expected return is negative or the odds of a large loss are not paid for. A good company can be an Avoid at the wrong price: say so.
Confidence (low / medium / high) describes how much of the value rests on hard evidence, not how strongly you feel.

## Lessons already learned
- All checks can pass on a wrong model. Always run `python shared/scripts/show.py T Base` (also Bear, Bull) and read every line: margins, growth, cash, share count, implied multiples. The engine now rejects duplicate row keys because one such clash halved launch costs unnoticed.
- `cost` percentages are CASH costs: reported (non-GAAP) margins include depreciation, so add it back before you calibrate. Test Q-one of the forecast against guidance.
- If DCF and exit values differ by more than about 2x, find out why before publishing (usually return on capital, fade, or an exit multiple that is too generous).
- Bear cases: management cuts spending after a failure. Do not model a company that burns cash for ten years without reacting; use a break-up or liquidation value if that is what would happen.
- Bull margins drift too high because fixed costs are fixed. Raise R&D and SG&A with success.

## Files you write for each company (RKLB is the example for all of them)
- `model.py` (config), `memo.md` (memo source), `technicals_note.md` (3 short paragraphs), `catalysts.md` (dated table + what breaks the thesis), `scorecard.json` (size, confidence, four 1-5 ranks with reasons), `review.md` (skeptic objections and what was done about each).
- `python shared/scripts/build.py T` makes everything else: model.xlsx, results.json, charts, technicals.md, writeup.docx. Never hand-edit generated files.
- Memo numbers that come from the model are tokens: `{{V('val','Base'):px}}`, `{{R('rev','Base','FY30'):m}}`, `{{K('wacc'):p1}}`, `{{HA('Total revenue','2025-12-31'):m}}`, `{{C('EV / sales','peer'):x}}`, `{{REV(2)['g']:p}}`, `{{price:px2}}`, `{{buy:px}}`. Formats are listed at the top of `memo.py`. The build prints an error for a bad token. Look at `data/processed/memo_filled.md` afterwards.
- Memo: 5 to 8 pages, plain words, short sentences, no em-dashes, no jargon that is not explained. Lead with verdict, price, buy price, scenario table. Follow the section order of RKLB's memo.md.

## Working rules
- Do not edit anything in `shared/`. If the engine lacks something or looks wrong, use driver rows or an extra tab, and report the problem.
- Scratch files go in your own folder `/tmp/claude-0/s/003028839919/scratchpad/T/`. Never delete anything outside it.
- Nothing from memory. Every input has a source; judgments are labelled as judgments.

## Lessons from the RKLB skeptic review (24 December)
- Engine changed: fade and terminal flows now use mid-year timing (values rise a little); new scalar `am_ded` (share of acquired amortization that is deductible, default 1: set near 0 for share purchases); a `WARNING` prints when any XBRL debt tag exceeds model debt. Clear every warning.
- Exit multiples must be blended when segments differ (show the sum in the reason). Do not put a growth multiple on a slow business, including in the bear case.
- Show both the DCF and the exit value in the memo and explain the gap. If the bear DCF is near zero, say so.
- `px_index` must follow the case's own year-5 and year-10 share prices, or raises dilute at prices the case contradicts.
- Claims such as "a year behind plan" must be true in every year of the driver row. Growth that jumps or stalls between two years needs a reason.
- `s2c` in the reverse DCF should match what the base case needs (revenue added / new plant and working capital).
- State the gap with consensus on profit, not only on revenue. Pre-mortem numbers must come from the bear sheet.
- Compare the buy price with a simple sum of the parts and explain any conflict.
- If buyers are paying for a tail outcome that no case includes, say what a 5% chance of it would add.
