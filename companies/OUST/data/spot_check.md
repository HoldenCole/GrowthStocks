# OUST: spot check of inputs, and rules fixed before the run

## Part 1. Ten inputs against filings

Checked on 26 December 2026 against the SEC's structured data for the 10-Q of 30 September 2026 (accession 0001628280-26-069640), unless another source is named.

| Input | In the model | In the filing | Match |
|---|---|---|---|
| Sales, Q3 2026 | 59.325 | 59.325 | yes |
| Cost of sales, Q3 2026 | 34.066 | 34.066 | yes |
| Operating loss, Q3 2026 | 19.260 | 19.260 | yes |
| Cash, short investments and restricted cash | 421.231 | 88.899 + 330.897 + restricted cash 1.435 (Q3 release: $421.2M) | yes |
| Inventory | 36.527 | 36.527 | yes |
| Plant, building and equipment | 39.510 | 39.510 | yes |
| Customer payments in advance | 14.224 | 14.224 | yes |
| Goodwill / bought patents and names | 38.525 / 30.791 | 38.525 / 30.791 | yes |
| Equity | 561.293 | 561.293 | yes |
| Shares, 30 October 2026 | 72.997169M | 72,997,169 (cover page) | yes |
| Amortization, Q4 2026 and 2027 | 2.116 / 8.416 | 2.116 / 8.416 (schedule in the 10-Q) | yes |
| Royalties, Q3 2026 | 3.293 | 3.293 (revenue note) | yes |

Receivables in the model are 45.669. The balance sheet line is 39.269; contract assets of 6.400 are added.

Not in any filing: camera prices, software sales, cost to make a laser, factory overhead. They are my estimates and are labeled so in the Inputs tab.

## Part 2. Rules written before the first run

These are the rules of the first version. Part 4 lists what the review changed: the odds count, the price of stock pay (rule 6) and three driver lines.

1. **Cases first, from the drivers.** Sales growth 2026 to 2031: bear about 7% a year, base about 17%, bull about 32%.
2. **Odds are counted.** Each past company goes to the case whose growth is nearest. Cut points: 12.0% and 24.4%. Bankrupt counts as bear. The odds are the plain average of two lists.
   - List 1: US-listed makers of hardware (SEC industry codes 3559, 3569, 357x, 366x, 367x without chips, 3812, 382x, 3861, 3873). First year of 2010 to 2020 with sales of $120M to $350M, growth of 20% or more and an operating margin under 5%. 38 companies: 20 bear, 10 base, 8 bull.
   - List 2: loss-makers, no drug developers, sales of $100M to $400M with growth of 20% or more, market value of 5 to 15 times sales, starts from March 2012 to March 2021 (`screen/frontier/calibration.csv`). 36 companies, 34 with growth known: 6 bear, 14 base, 14 bull.
   - Average: 35%, 34%, 31%. The first rule, written before the count, used list 1 alone. I changed it before any run of the model, for the reason given in the memo. I had a rough hand sum of value at that time and did not write down its size. The change of rule moved the weighted value from $11.82 to $14.65.
3. **Odds of a sale of the company:** 12 of 38 in list 1 left the data within five years with no known bankruptcy; 12 of 36 in list 2 are marked as bought. One third in every case.
4. **Odds of the big idea:** 2 of 50 grew 15.6 times or more in ten years. I take 3%, out of the bull.
5. **Multiples:** the shared formula with each case's own growth and margins, times 0.97 for six peers picked before their ratios were seen. 0.8 of that in the bear. See `processed/multiple_inputs.json`.
6. **New shares:** no case needs money, so stock pay and extra sales use the lower of the market path and the case's own worth. Count in 2031 against today: 1.3 times in the base, 1.2 in the bull, at least 1.2 in the bear.
7. **Buyer at the end of 2028:** 3.45 times sales in the base (middle of three deals), 5.9 in the bull (RealSense), the bear multiple plus 25% in the bear. Never less than the case's own worth at that date.

**What changed after the first run.** Nothing that moves a sales, margin or odds input. The first run used placeholder multiples and no share price path. The rules above then replaced them. Chart labels and the wording of notes changed after that.

## Part 3. The bear against the record

The record gives the worst 35% of loss-makers with sales over $100M, priced at 8 to 20 times sales, a worth of 0.32 to 0.41 of the start after five years. After the review the bear ends at 0.38 (0.32 before). Its shares grow 1.2 times and its sales are 1.5 times today's. So it is neither far below nor above its row. List 2 on its own gives 0.49 for its worst 35%.

## Part 4. Changes after the review of 26 December 2026, set down before the rerun

All came from the review (`skeptic_raw.md`) and were made together, then run once.

| What | Before | Now | Why |
|---|---|---|---|
| Price used for stock pay | Lower of the market path and the case's own worth | The market path. Only extra shares sold to match the record use the lower one | Guide, point 6c |
| Laser price a year | Bear -7% to -5%, base -5% to -6%, bull -3% to -4% | -5%, -2%, -1% | The old 4% set contract dollars out against contract lasers in. On one basis the fall was 1.9% a year (Units tab) |
| Cost to make a laser | Fell in step with the old price in the base | The same share of the price as before in bear and base; the base share in the bull | So that the price change alone does not move the margin |
| Bull gross margin in 2031 | 50% | 45%, held to 2036. Reached through cameras at the base cost and higher factory, freight and support cost | No source for a higher figure. Best quarter so far 42.5% |
| Odds before the big idea | 35 / 34 / 31 | 40 / 35 / 25 | Only companies with five full years or a bankruptcy: list 1 14/8/4 of 26, list 2 6/9/8 of 23. I counted again and got the same |
| Guide in March 2027 | Good or poor | Good 35%, middle about 33%, poor about 32%. By case: good 8/33/80, poor 60/20/3 | The old rule called every near miss poor |

Not moved: units, costs in dollars, discount rate, the big idea (3%), the odds of a sale.

**Open point.** The cut points for the odds (12.0% and 24.4%) sit halfway between the first cases (7%, 17%, 32%). Slower price falls lift growth to about 9%, 20% and 35%. By my own rule the cuts would move to about 14% and 28%, and the odds to about 54 / 26 / 21. I kept the reviewer's 40 / 35 / 25 and show the other as a test.

**Result.** Bear, base and bull went from $6.07, $10.61 and $30.28 to $7.17, $13.37 and $32.10. Weighted $14.65 to $15.06. Start buying $13.55 to $18.06 became $13.89 to $18.53.

**What changed after seeing a result.** No input moved. One thing was settled after the run: the top after a good guide is $29.23 with the big idea and $27.83 without it, on either side of the price. The brief says the big idea must not decide the word, so I take the word without it: Avoid. event.json holds the ranges without the idea for the same reason. The names of the test rows and the text changed too.

**Stricter test (not needed for Avoid, so no strict.json).** With lasers, cameras and software drawn apart, `strict_test.py` gives a weighted value of $14.37, start buying $13.32 to $17.77, buy more $10.93 to $13.32: Avoid on price.
