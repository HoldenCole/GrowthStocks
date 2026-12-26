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
- **Two prices, each a range (BuyZone tab, same rule for every company).** Fair value = weighted value including `my_odds` of the Frontier case. The range comes from year-5 multiples at 0.75x (low) and 1.5x (high) of yours; sales and margins do not move.
  - *Start buying* (small first position): middle = fair value, with no extra discount, because the discount rate and the bear case already pay for risk. Top = fair value at high multiples, or, if lower, the price that still returns 7% a year on your own year-5 share price forecast, big idea counted (`px5` / 1.07^years). Until late on 24 December 2026 the code grew fair value at the full discount rate instead, which tested a different thing; fixed for every company. Bottom = fair value at low multiples.
  - *Buy more*: 25% below.
  - The first standard (25% below weighted value, or 15% a year if lower) counted safety twice: it needed 17% to 24% a year. The user changed it on 24 December 2026.
  - A company valued by rNPV has no useful multiple. Give the config `zone_alt=(three column names, lambda m: (low cell, high cell), note)` with the weighted value at a discount rate two points higher and two points lower. CRSP is the example.

## Judgment rules
- Discount rates: start at 10% for a profitable, moderate-risk business and go up for earlier stage. With the 10-year Treasury at 5.0%, below 9% needs an argument. Same rate across cases; risk belongs in the scenarios.
- Terminal growth 3 to 3.5% at most, final-year growth should have faded to under about 10% (otherwise the terminal value understates or overstates: explain).
- Bear must include a realistic way to lose most of the money, with named events. Probabilities need a sentence of justification each.
- Check implied market share and implied terminal multiple against peers. Compare with consensus and explain gaps.
- Every reason column says why, not just what. Sources are URLs or filing + table.

## Year-five sale multiples (second version, 26 December 2026, same for every company outside drugs)
Why: against 1,864 past prices ([multiples.md](../screen/frontier/multiples.md), section 8) our base multiples ran too low for some companies and too high for others. This changes an input to the value, not the buying rule. The first version of this rule (a table with quartiles) ignored operating margins and is withdrawn.
1. **Look it up**: `python3 shared/scripts/fair_multiple.py GROWTH_Y5 GROWTH_Y6 GROSS_MARGIN OPERATING_MARGIN`, for each case, with that case's own numbers. Operating margin is after stock pay and depreciation. The formula rests on US accounts, which expense development: if the company puts development on its balance sheet (IFRS), take that year's capitalized amount off first and add back that year's write-off of development capitalized earlier, since US accounts would show neither. Gross margin must count the full cost of making the product: if the company reports materials only, add the labor and factory cost first and say so.
2. **Base and bull: use the middle it gives.** Not your own guess, not a blend, never a multiple from the model's own later cash flows.
3. **Industry ratio, always, up and down.** Industries keep part of their discount or premium to the formula. List at least five other companies of the same business before you see their ratios: first the peers your model already named before 26 December, then add the closest ones until you have five. Put them in `companies/T/data/processed/industry_peers.csv` (name, EV/sales, growth this year, growth next year, gross margin, operating margin, source link, date) and run `python3 shared/scripts/fair_multiple.py peers FILE`. Give the ratio as the fifth input in every case. It counts to the power one third, because only part of a gap lasts five years: peers at half of the formula give 0.79 times. With fewer than five, do not adjust, and say so. Same footing for leases and capitalized development on both sides. The evidence is thin (seven industry groups; the gain in accuracy is about 1%), so never present this as precise.
   **One exception instead of it:** a fact about the company itself, not its industry, that growth and margins do not show, backed by at least three named, sourced companies of that kind. Then use the square root of (their middle times the formula's middle), without the industry ratio. Name it before you run the model. Power producers, miners and others that are priced on plant rather than sales do not use the formula at all: use named companies of their kind.
4. **Bear:** 0.8 times the middle at the bear's own inputs; 0.5 times if the company loses money today on sales under $100M. If the bear is a wind-up or a break-up, keep that value instead.
5. **Check the bear against the record** (table in section 8). Bear shares should grow at least 1.2 times in five years (1.5 for small loss-makers), and the bear's five-year worth should land near the row for its odds. Use the row for how dear the stock is (split table in the same section). If it is far below, look at bear sales first, and leave it only for a sourced fact about the company, written down before the run. The same holds upward: a bear that ends well above its row, or above today's price, is not a bad case. Lower it to the row unless a sourced fact (cash, signed contracts) holds it up.
6. **Shares.** Past companies grew their share count about 1.3 times in five years, the best fifth 1.2 times. If yours is lower in base or bull, raise it or give the company's own five-year record. The price of new shares depends on why they are sold. (a) Shares sold to fund a need in the case's own cash plan sell at the market price path: from today's price toward the case's own year-five price in even yearly steps, less a 10% discount unless the company's own record shows another. The market learns the case over time, not on day one, and past companies did raise money above what later proved to be their worth. (b) Shares added only to match the record of share growth must not create value: the lower of that path and the case's own worth. (c) Stock pay brings in no cash. If you work it out from dollars, divide by the market price path in (a), because staff are granted shares at the market price of the day. Dividing by a worth that has collapsed turns a normal pay bill into hundreds of millions of shares (found in the Joby review, 26 December 2026). The 10% discount is for shares sold to investors and does not apply to stock pay. An [audit of all 68 models](../screen/frontier/audit_stock_pay.md) found the old way in 29. No word changed and most values move by under 2%, so only the largest (Voyager, AST, Intuitive Machines, nLight) were rebuilt at once. Fix the others when their next accounts go in.
7. **The chance of losing half.** Do not work it out by hand: put the token `{{HALF}}` in the memo. `shared/scripts/half.py` takes the middle of two readings: your three cases with the spread past companies showed around such a case, and the share of past companies of the same kind that lost half. A company with a profit last year but a loss in either of the two years before has its own row (15%, against 10% for earners). The earlier way counted only the bear, so it was far too low for a stock whose base case also loses half.
8. **Show one test:** the word if you used your own named peers instead of the formula. If it differs, say so in the memo's first paragraph.
Write the inputs down before you run the model, run it once, keep what comes out. The formula rests on US companies that lasted and explains about a third of the spread, so a single multiple can be far off. It runs high when a thin operating margin (under 5%) meets growth under 5%: such companies sold at about 0.7 times the middle. Say so if that is your base case.

## Drug companies: counting a buyer (26 December 2026)
From the audit of all 20 drug models, [buyouts.md](../screen/frontier/buyouts.md).
1. **After a win:** count a buyer once. 22% within two years, unless the company's own list of like deals says otherwise. A base case under 10% or over 30% needs a reason. The price is what the drug is worth to a buyer in that case, with no premium on top.
2. **Before the main result:** small, about 2% of value for each year until the result. New drug models count 3% a year at 1.65 times each case's own value, never the market price. Older models add it at their next full update.
3. Show it on its own line. If a word changes only through this rule, keep the old word. A real bid or a sale process can change it.

## Verdict rule (same for every company)
- **Buy more**: price in or below the buy-more range, and the facts in the memo still hold.
- **Start buying**: price inside the start-buying range, and the facts still hold.
- **Watch**: price up to about 25% above the top of the start-buying range, so a normal fall for these stocks reaches it, or a dated event **within three years** that could move the range up to the price. A later one does not count: too much changes first, new shares above all. The event must be one decision or one report: a trial result, an approval, a contract, or the next report or yearly forecast. Results after another full year of trading do not count, because then almost every growing company would be Watch. Name it, and write it to `companies/T/event.json` (see DTIL), with both ranges in the money of the event day, because that is when the price is compared with them, so the dashboard shows Watch, the date, my odds and the range after a win and after a loss.
- **Avoid**: further away than that. A good company can be an Avoid at the wrong price: say so.
Never move an input to reach a verdict.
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
- Memo numbers that come from the model are tokens: `{{V('val','Base'):px}}`, `{{R('rev','Base','FY30'):m}}`, `{{K('wacc'):p1}}`, `{{HA('Total revenue','2025-12-31'):m}}`, `{{C('EV / sales','peer'):x}}`, `{{REV(2)['g']:p}}`, `{{price:px2}}`, `{{ZN('start')}}` and `{{ZN('more')}}` (ranges as text), `{{ZV('start',1):px}}` (0 from, 1 middle, 2 to). Put `{{BUYZONE}}` alone on a line just before the second section: it writes the whole "When to buy" section. Formats are listed at the top of `memo.py`. The build prints an error for a bad token. Look at `data/processed/memo_filled.md` afterwards.
- Memo: 5 to 8 pages, plain words, short sentences, no em-dashes, no jargon that is not explained. Lead with verdict, price, both buying ranges, scenario table. Follow the section order of RKLB's memo.md.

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

## The owner's aim, and the Frontier section (added 24 December)
The owner wants high-growth frontier companies that could help build a "sci-fi" future over 5 to 10 years or more, not long-established contractors. Judge each name on that, without loosening the honesty rules: a great future and a good price are separate questions.
- Every model except the comparison points (ILMN, BWXT) gets a `frontier` entry in the config. The engine builds a `Frontier` tab. Keys: `title`, `story`, `rev`, `rev_why`, `margin`, `margin_why`, `mult` (EV / operating profit), `mult_why`, `shares`, `shares_why`, optional `years` (default 10), `net_cash`, `notes`. Also give `my_odds` and `my_odds_why`: the tab then shows the weighted value including the idea (`FR('me')`, `FR('vme')`), and both buying ranges on BuyZone start from it. The memo's verdict box states both ranges and your odds. See RKLB.
- It describes the big idea fully working, bigger than the bull case. Anchor revenue to something real and sourced (a market size times a share, a drug class, a company that already did it), and count the shares it takes to get there.
- It stays outside the weighted value. It shows the odds the price needs. Memo tokens: `FR('px')`, `FR('x')`, `FR('ret')`, `FR('gr')`, `FR('pv')`, `FR('odds')`, `FR('v5')`, `FR('v10')`, `FR('v20')`.
- Memo: a section "If the future arrives: ..." before "The business", with the small table RKLB uses, your own odds with a reason, and what evidence in the next two to three years would raise them.

## More lessons (LPTH, TWST and PL reviews)
- Peer EV/EBITDA from StockAnalysis is AFTER stock comp. The engine's exit multiple is applied to EBITDA BEFORE stock comp. Convert: set the multiple so that it equals the peer-based one after stock comp, or say plainly how generous it is.
- The reverse DCF caps growth at 20% from year 11 on. Say "about", and name more than one base rate for the growth needed.
- Do not count unvested awards in the share count and their unrecognised cost again in stock comp without saying so.
- State the average of the scenario returns as well as the return on the weighted price.
- Rows in the charts: any driver whose key starts with `rev_` is plotted as a segment. Look at the revenue chart.
- `std.py` can count cash twice when a company tags only cash including restricted cash (ILMN), counts current restricted cash twice, and omits software capex (PL). Check cash against the filing.
- An in-the-money convert must not be counted both as debt and as shares in the year-5 price.
- At least one case should assume management delivers on time, or the memo must say none does.

## Lessons from the frontier reviews (24 December, second batch)
- First forecast period: `amort_d` and `dep_<class>_r` are the amount for the part of the year still to come, not a yearly rate. Two models carried four times too much amortization.
- Go-or-stop tests in an rNPV must count the company costs that go with the drug. Test that better odds or a higher price never lowers a case's value.
- Unvested awards: count them in the shares or as future stock pay, never both.
- Odds shown in the memo must be the odds the value uses, after any case that stops a drug or project. A "certain approval" test must drop the case in which it is stopped.
- The big idea must be worth at least as much as the bull case, and its odds must not overlap the bull's.
- Give base and bear stated odds of a sale of the company where buyers have paid for similar ones.
- Never let the memo's sell trigger fire in its own base case.
- When a company deals with another one in this project (Firefly and AST, Beam and CRISPR), both models must use the same facts.
- State which changes flip the signal, in both directions, to the cent, when the price is within 25% of a range.

## Accounts in one currency, shares in another
Model in the currency the shares trade in, because the buying ranges are in it. Translate every reported figure at one stated rate: the latest European Central Bank rate in `shared/data/raw/ecb_fx.xml` (`market.py`). Using one rate keeps growth and margins as reported. Say so at the top of Inputs and in the memo, name the rate and date, and show the effect of a 10% move in the rate on the weighted value. Tie the untranslated figures to the filings in `data/spot_check.md`.
