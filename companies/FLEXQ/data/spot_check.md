# FlexQube: rules, odds and inputs written down before the first run, and checks against filings

## 1. Rule for the odds (26 December 2026, 11:21 UTC, before the first run)

The list is the dossier's count of US makers whose sales rose 2 to 6 times in one year from US$5M to 50M: 57 with a jump year from 2010 to 2020 (`data/processed/sales_jump_count.csv`). I had seen the count and the rough sum's odds (48 / 35 / 17) before I wrote this rule, so it is not blind.

- Sales five years after the jump year, as a multiple of that year: under 0.8 is bear, 0.8 to 2 is base, 2 or more is bull.
- No figure after five years: bear if the last figure on file was under 1 times or missing. Otherwise half bear and half base, because some were bought and some failed.
- First reading: all 57. Second reading: the 15 whose report names one dominant customer. I take the middle of the two.
- One shift for a reason special to FlexQube, named now: 5 points from bear to base. The customer came back on 12 December 2026 with a signed first part of the next phase. Most companies in the list had no such order in hand.

| Reading | Companies | Bear | Base | Bull |
|---|---|---|---|---|
| All | 57 | 28 (49%) | 16 (28%) | 13 (23%) |
| One dominant customer | 15 | 8.5 (57%) | 4.5 (30%) | 2 (13%) |
| Middle | | 53% | 29% | 18% |
| **After the shift: my odds** | | **48%** | **34%** | **18%** |

- **Second record, on prices.** Of 222 small US loss-makers worth under $300M, 54% lost over half in five years and 8% made more than four times (`screen/frontier/calibration.csv`, from the dossier). This says 48% for the bear is not harsh, and 18% for a bull that pays over four times is generous.
- **Third.** Four of six suppliers with one very large customer fell sharply afterward (`one_customer_cases.csv`).

## 2. Odds after an event, set before the first run

| Event | Chance in bear / base / bull | In all | Odds after it | Odds after the other way |
|---|---|---|---|---|
| Report of 10 February 2027 is good: fourth-quarter sales of 75 or more and cash above 47.1 | 42% / 58% / 66% | 52% | 39 / 38 / 23 | 58 / 30 / 13 |
| Full order (about US$30M in all) signed by 30 June 2027 | 45% / 85% / 90% | 67% | 32 / 43 / 24 | 79 / 15 / 5 |

- **The report says little.** Sales fall from the third quarter in every case. One quarter's cash depends on which bills were paid that week.
- **The order says more, but it is not proof.** In 45% of bear worlds it is signed, late or in part, and is the last one. Two in three in all: this customer turned "final talks" for SEK 150M into 123M in three weeks in March 2026, but an expanded pilot of "US$5.5M" became 1.1M. The company gives no firm date. "Summer 2027" is my own cut-off.

## 3. Bear below the record: the reason, written before the run

The guide's row for this kind of company (lost money, sales under US$100M, bought at under 4 times sales) says the worst 35% were worth 0.29 of the starting price after five years, or 0.65 as a mean of start years (41 cases). The row for all prices and the worst 40% says 0.31. If my bear ends below that, the sourced fact is this: one customer gave about 228 of the last 352 of sales, and the bear loses all of it. I will test the bear both ways: at the record, and with the customer staying small instead of leaving.

## 4. Multiple, decided before the run

The guide's formula with the industry ratio. Seven listed makers of warehouse robots and machines sell at 0.64 of the formula, so the factor is 0.86. Geekplus is Chinese and used as evidence on price only; without it 0.66 and 0.87. FlexQube reports materials only. So I add freight and installation (11% of sales), factory staff (4%) and people on site to product cost before the gross margin goes into the formula. No exception for the company. The bear takes half, because the last full year was a loss on sales under US$100M.

## 5. The big idea, decided before the run

Sales of SEK 6,000M in 2036, 15% margin, 30 million shares, 4% odds. **It is left out of the value and of both ranges, whatever it does.** FlexQube is not a frontier company today: carts, and a robot that moves them, on bought-in navigation, for one large buyer.

## 6. Inputs before the first run (26 December 2026, 11:21 UTC)

SEK millions unless shown. Every yearly path and reason is frozen in `data/processed/inputs_first.csv`. Nothing had been run when I wrote it.

| Input | Bear | Base | Bull | Reason |
|---|---|---|---|---|
| Price of a first / second half of a site, US$M | 9.75 / 10.1 | same, 1% a year lower from 2028 | 9.75 / 10.1 | 19.5 for the first half of two sites; 30 for two second halves and one first |
| Halves delivered: Q4 2026 / 2027 / 2028 / 2031 | 0.05 / 0.9 / 0 / 0 | 0.1 / 2.5 / 1.8 / 1.6 | 0.15 / 3.2 / 3.6 / 5.4 | The next phase is three halves |
| Sites with at least a first half, end of 2031 (2 today) | 2, then taken out | 6 | 12 | "Several" suit. The company gives no number |
| Its other projects, US$M: 2027 / 2031 | 1 / 0 | 3 / 5 | 5 / 16 | Pilots of 1 to 2 a year now |
| Service for each half in use, US$M a year | 0.8, gone by 2031 | 0.9 | 1.0 | Two orders of 1.1 in July 2026 |
| Other customers: carts 2027 / 2031 | 72 / 75 | 84 / 96 | 92 / 126 | About 80 now, my split |
| Other robots and trains 2027 / 2031 | 21 / 24 | 34 / 60 | 45 / 165 | About 28 of orders in fifteen months |
| Other service 2027 / 2031 | 12 / 13 | 16 / 22 | 18 / 45 | My split |
| Materials: large customer / carts / robots | 55% / 46% / 53% | same | 54%, 53% later / 46% / 53% | 52.5% of all sales in Q3 2026 |
| Other cost that moves with sales | 11% + 4% staff | same | same | 14 quarters; staff cost Q1 to Q3 2026 |
| Fixed costs 2027 / 2029 / 2031 | 78 / 52 / 46 | 88 / 97 / 107 | 95 / 150 / 215 | 21.5 a quarter now |
| Early payment of bills, % of equipment sales | 1.8% | 1.8%, then 1.2% | 1.8%, then 1.0% | 3.0 on 164 in Q3 2026 |
| Bills of the large customer, share of the quarter's sales | 60% | 55% | 50% | 53% in Q3 2026 |
| Advances, share of the next two quarters' deliveries | 20% | 25% | 30% | About 30% in June once unpaid advance bills are taken out |
| Overdraft of 30 | cut to 0 in 2028 to 2030 | paid back 2029 to 2031 | paid back 2028 to 2030 | Limit was 40 in 2024 |
| Least cash | 20 | 20 | 20 | About nine weeks of fixed cost |
| Discount rate | 12% | 12% | 12% | Small, one customer, losses in 2021 to 2025 |
| Shares in five years, at least | 1.5 times | 1.3 | 1.2 | The guide. FlexQube's own record is 2.3 |
| Discount on new shares | none | none | none | The October 2025 sale was 0.7% under the close |
| Dollar | 10.508 | same | same | European Central Bank, 24 December 2026 |


## 7. What the first run said, and what I changed afterward

**First run:** bear 1.42, base 28.86, bull 99.82, weighted 28.46. Start buying from 24.98 to 35.42. Buy more from 18.73 to 24.98. Word: Start buying. The stricter test gave 26.11 and 22.78 to 32.78. No formula errors, all checks passed.

**No input, odds, event chance or rule was changed after it.** The numbers above are still the numbers in the model. These things were changed:

| What | Why | Effect on value |
|---|---|---|
| The word in the config, from the placeholder "Watch" to "Start buying" | The rule gives it | none |
| Three sentences on what the price asks for, written | They need the result | none |
| A line in CashByQuarter: cash if a third of the large customer's bills are still unpaid | Shows what the next report hinges on | none |
| Three tests that show where the word flips: bear odds 54%, large customer 10% less, dollar 5% lower | The call is thin, and a reader must see how thin | none |
| EBITDA of the last twelve months in the peer table, 47.0 to 48.3, and gross profit 164.6 to 164.5 | My slip. The four quarters add up to 48.3 and 164.5 | none, shown only |
| "Growth of about 20%" to "about 17%" in the note on what a buyer pays today | My slip | none |
| "2 of 57" to "3 of 57" companies that grew over nine times | My slip in counting. The 4% stays: it was judgment, and it is not in the value | none |
| Source of "approximately 50 percent" of two sites, from the April release to page 7 of the second-quarter report | Found in the check below | none |

**Against the rough sum (43.51).** The big idea gave 6.94 of that and is left out here: 36.57. On the 2031 price alone this model gives 37.10. Half weight on cash flows takes it to 28.46, because the base and bull cash flows are worth less than their 2031 prices.

**The odds I gave after events** average back to today's odds, so the event ranges are consistent with the main one.

## 8. Ten key inputs against the filing

Read again in the company's files on 26 December 2026.

| Input | In the model | In the filing | Where | Same? |
|---|---|---|---|---|
| Sales, Q3 2026 | 205.784 | 205 784 | Q3 2026 report, page 15 | yes |
| Operating result, Q3 2026 | 52.644 | 52 644 | page 15 | yes |
| Materials, Q3 2026 | 107.981 | 107 981 | page 15 | yes |
| Sales, twelve months | 352.454 | 352 454 | page 20 | yes |
| Cash | 47.064 | 47 064 | page 16 | yes |
| Overdraft used | 30.0 | 30 000 | page 17 | yes |
| Advances from customers | 29.944 | 29 944 | page 17 | yes |
| Shares | 17,220,360 | 17,220,360 | page 14 | yes |
| Next phase, US$M: whole and ordered | 30 and 4 | "approximately 30 MUSD, including the orders of approximately 4 MUSD now received" | Release of 12 December 2026, page 1 | yes |
| First phase, US$M | 19.5 | "approximately USD 19.5 million to date" | Release of 14 April 2026, page 1 | yes |

## 9. Checks of the old accounts that fail

3 of 127. All three compare a year-end report with the audited annual report (2023, 2024, 2025). Total operating costs are laid out differently. In 2025, depreciation in the cash flow is 8.701 in one and 7.529 in the other, moved from another line. Each cost line and the operating cash flow agree. No input rests on these subtotals. Details are in `processed/accounts_checks.csv`.

## 10. After two outside reviews: inputs written down before the second run (26 December 2026, 11:41 UTC)

I had read both reviews, with their values, before I set these. So this set is not blind. All changes were made together, before one run. Every path is frozen in `processed/inputs_second.csv`; `processed/inputs_first.csv` keeps the old set.

| Input | Was | Now | Reason |
|---|---|---|---|
| Base: halves after the next phase | 1.6 to 1.8 a year | 1.0 a year | Second-quarter report, page 8: if the solutions verified to date are implemented further, sales to this customer "over the coming years could amount to several hundred million Swedish kronor". I read that as 300 to 900. The next phase is 315 of it. Old base: about 1,500 for 2027 to 2031, with no source |
| Base: other projects, US$M a year | 3 to 7 | 2 to 3 | Pilots until an order says otherwise |
| Base: fixed costs 2031 / 2036 | 107 / 132 | 100 / 120 | Fewer sites need fewer people |
| Bull: halves 2027 / 2028 / 2031 / 2036 | 3.2 / 3.6 / 5.4 / 6.0 | 3.0 / 2.5 / 4.2 / 4.8 | The next phase exactly, then the "broader rollout" for which the company says "the potential is higher". It gives no number, so the bull is judgment |
| Bull: other projects 2031, fixed costs 2031 | 16, 215 | 14, 192 | Same |
| Service for each half in use, US$M: 2027 / 2028 / later | bear 0.8 / 0.55; base 0.9 / 0.9 / 0.9; bull 1.0 | bear 1.0 / 0.55; base 1.10 / 0.80 / 0.65; bull 1.30 / 1.0 / 0.85 | Page 5: 2027 recurring revenue from the 2026 projects "could exceed the revenue generated in any single quarter of 2025". Read plainly that is over 36.1, not over 17 as I had it. I take about two thirds of the hope for the 2026 fleet |
| Extra parts for each half delivered, US$M | inside service | bear 0, base 0.5, bull 1.0 | Both July releases say "additional components". Only the third-quarter report calls them spare parts and service. So they are one-time here |
| Bear: next phase | 0.9 half | 1.7 halves of 3 | The average of two roads: signed in full and then gone (half), or only the December parts (half) |
| Bear: fleet taken out | gone by 2031 | the same | |
| Chance of the full order by 30 June 2027 | 45 / 85 / 90%, 67% in all | 50 / 88 / 92%, 71% in all | See below |
| "Good" line for the February report | sales of 75 | sales of 70 | Base has about 71, so 75 did not fit a 58% chance in base. Chances stay |

**Order odds.** The readers say 67% (mine before), 70% and 73%. I checked the six promises on this customer that the second reader lists. Four came as said: 63% to 67%. I add a little, because the same pattern in February 2026 (a small order for long-lead parts, a large one in talks) led to signed orders in three to seven weeks, and the customer has now run the system. I do not go to 73%, because this order is larger, depends on price talks, and the May promise is still behind.

**After a signing** the bear takes the whole phase (3 halves) and then stops. **After none** it takes only the December parts, and base and bull slip a year.

**Case odds: 48 / 34 / 18, not moved.** The rule reads the count of 57 and one shift for the December order. The list of suppliers with one large customer is not in the rule. It now has eight names, not six: Plug Power and Kornit are added, checked in SEC filings. Four fell sharply, one never got its large orders, three grew. Plug was already in the 57.

**Kept:** the multiple rule, 12%, half weight on cash flows, no buyer, the big idea out.

**New tests, set before the run:** service low and high, SEK 30M and 50M sold in 2027 at 20% under the market in every case, 16 times operating profit, the second reader's 0.8 / 1.7 / 2.7.

## 11. What the second run said, what I checked, and what I changed afterward

**Second run:** bear 1.60, base 16.86, bull 83.95, weighted 21.61. Start buying from 18.81 to 27.21. Buy more from 14.11 to 18.81. Word: Watch. Stricter test 19.15, 16.52 to 24.43, Avoid. After the order 25.96 to 37.19, after none 6.51 to 9.83, both in money of 30 June 2027.

**No input, odds or rule was changed after it.** Changed since: the word in the config (the rule gives it), the sentences on what the price asks for, and one slip in a note: my service for the 2026 projects is 23, not the 24 written in part 10 (1.10 x 2 x 10.51). The input is the same.

**Claims of the readers, checked at the source**

| Claim | Source | Holds? |
|---|---|---|
| "several hundred million Swedish kronor", more with a broader rollout | Q2 2026 report, page 8 | yes |
| 2027 service "could exceed the revenue generated in any single quarter of 2025"; best quarter 36.1M | Q2 2026 report, page 5; quarterly.csv | yes |
| July orders are "additional components"; the Q3 report says spare parts and service | Releases of 23 and 24 July 2026; Q3 2026 report, page 6 | yes, both |
| Overdraft limit 30M, was 40M | Annual report 2025, note 20 | yes |
| Advances "invoiced but not recognized as revenue" | Q2 2026 report, page 12 | yes. The unpaid amount is not given |
| Bills are paid early for a fee | Q2 2026 report, page 5; Q3 2026 report, page 9 | yes |
| Shares up 2.1 times | 17.220 over 8.233 million after the sale of 1 December 2021 | yes, 2.09 |
| USD 455,000 order counted in Q4 2025 | Release of 2 January 2026 | yes |
| Orders from England (EUR 475,000) and Poland (SEK 1.1M to 2M) missing | Releases of 1 April 2026 and 3 December 2025 | yes, added |
| Plug: Amazon deal in April 2017; sales USD 103M to 701M in 2022 | 8-K of April 2017; SEC company facts | yes |
| Kornit: Amazon deal in January 2017; sales USD 114M to 272M in 2022 | 20-F for 2017; SEC company facts | yes. Sales peaked at 322M in 2021 and were 208M in 2025. Amazon was 13% of 2017 sales |
| March: 4% on the day, 30% over three weeks | Price file: 15.50 on 26 February, 19.45 on 18 March, 20.20 on 19 March | yes. The share had already risen 32% on 26 February itself |
| Peers with a real profit: middle 16 times | industry_peers.csv: 11.4, 14.1, 16.1, 21.7, 26.9 | yes |

**Tables corrected:** orders.csv, quarterly.csv (orders of the large customer and of others in Q4 2025 and Q1 2026, after moving the USD 455,000 order) and one_customer_cases.csv. No model input rests on that split.

**Not independent:** I read both reviews before setting the inputs. The stricter test mixes my own numbers.
