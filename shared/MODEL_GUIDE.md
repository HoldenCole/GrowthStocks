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
- Terminal value = NOPAT x (1 - g / return on new capital) / (WACC - g).
- Buy price = lower of (weighted value x (1 - margin of safety)) and the price at which the weighted year-5 price returns 15% a year. Same rule for every company.

## Judgment rules
- Discount rates: start at 10% for a profitable, moderate-risk business and go up for earlier stage. With the 10-year Treasury at 5.0%, below 9% needs an argument. Same rate across cases; risk belongs in the scenarios.
- Terminal growth 3 to 3.5% at most, final-year growth should have faded to under about 10% (otherwise the terminal value understates or overstates: explain).
- Bear must include a realistic way to lose most of the money, with named events. Probabilities need a sentence of justification each.
- Check implied market share and implied terminal multiple against peers. Compare with consensus and explain gaps.
- Every reason column says why, not just what. Sources are URLs or filing + table.
