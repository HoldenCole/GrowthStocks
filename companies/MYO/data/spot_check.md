# Myomo: rules and inputs written down before the first run, and checks against filings

## 1. Rule for the odds, written before I looked at what became of the companies (26 December 2026, 09:44 UTC)

The list: US device companies that file with the SEC, sales of $20M to $60M in the start year, a loss that year, starts 2010 to 2020, first matching case of each company. Myomo's sales grow about 14% in 2026.

- First reading: growth of 5% to 25% at the start. Second reading: 0% to 30%.
- Sales five years later under 1.2 times the start: bear. 1.2 to 2.0 times: base. 2.0 times or more: bull.
- A company with no sales on file after five years: if a tender or merger form is on file, half base and half bear, because buyers take good and bad ones. Any other end is bear.
- I take the middle of the two readings, rounded to 5 points.
- One shift for a reason special to Myomo, named now: 5 points from bull to bear. People added fell 27%, equity is $2.75M, and loan repayments start in 2027. A list of growing companies does not show that.
- The chance of a buyer within five years is the share of the list with a takeover form in that time.

## 2. The count and the odds (written 26 December 2026, 09:49 UTC, before the first run)

Fates come from the SEC's list of filings for each company (data.sec.gov, read 26 December 2026). List: `data/processed/odds_rule.csv`.

| Growth at the start | Companies | Bear | Base | Bull | Bought within five years |
|---|---|---|---|---|---|
| 5% to 25% | 31 | 11.5 (37%) | 11.5 (37%) | 8 (26%) | 9 (29%) |
| 0% to 30% | 42 | 20.5 (49%) | 11.5 (27%) | 10 (24%) | 9 (21%) |

Middle of the two: 43 / 32 / 25, rounded to 45 / 30 / 25. With the one shift named in part 1: **50 / 30 / 20.** A buyer within five years: middle of 29% and 21%, so **25%**. Middle sales after five years: bear 0.9 to 1.0 times, base 1.5 to 1.6, bull 2.6 to 2.7. My cases should land near those.

## 3. The sale multiple: the test, written before I looked at its result (26 December 2026, 09:49 UTC)

The dossier chose the square root of (1.63 x the formula). The guide takes a root because only part of a gap to the formula lasts five years. For companies that bill insurers themselves this can be tested, because six yearly readings exist for five named companies.

- For each company and each year-end from 2020 to 2024 I work out the formula from that company's own growth of the next two years, gross margin and operating margin (SEC data), and divide the real EV/sales by it. Leases are left out of EV on both sides.
- **Rule.** If the middle ratio is under 0.5 in at least four of the five years, the gap lasted. Then the group's discount counts in full: multiple = formula x the middle of all ratios. If not, I keep the square root.
- The bear takes half of its multiple, as the guide asks.
- I have not worked out these ratios before writing this. But I have read the rough sum, so I know that a lower multiple gives a lower value. I also know the EV/sales figures. So this choice is not fully blind, and the memo shows the value and the word at every candidate.

**Result (09:52 UTC, before any value was worked out).** 19 readings, `data/processed/biller_gap.csv`.

| Year-end | Companies | Middle ratio to the formula |
|---|---|---|
| 2021 | 4 | 0.44 |
| 2022 | 5 | 0.32 |
| 2023 | 5 | 0.27 |
| 2024 | 4 | 0.26 |
| Fiscal 2025 (Electromed only) | 1 | 0.42 |
| **All 19** | | **0.33** |

The table of past multiples starts at the end of 2021, so I have four full years, not five. All four are under 0.5, and the gap did not close. **So by the rule: multiple = 0.33 x the formula at each case's own growth and margins. Bear: half of that.** This gives about what such companies really sell for: Tactile 1.7 with a 9% margin, Electromed 2.5 with 19%, Viemed 1.1, Inogen 0.25, Zynex 0.56 before its shares were cancelled.

**This departs from the guide**, which would take the root (sqrt of 1.63 x formula). The guide's reason for the root is that gaps shrink. For this group they did not. Size points the same way: nine growing US device companies worth under $150M sell at 0.26 of the formula. I use one discount, not two on top of each other.

## 4. Inputs, chosen before the first run (26 December 2026, 09:52 UTC)

$ millions unless shown. 2026 has only the fourth quarter left. Full yearly paths are on the Inputs tab.

**The funnel.** I split the 222 units of the third quarter with the reported sales by channel and one guess for each price: 124 direct at $67,000, 65 abroad at $32,000, 29 through US clinics at $34,000, 4 Veterans. They add up to 222. Orders come from the people added one and two quarters before. Backlog: 46% of (backlog + new orders) is delivered each quarter and 17% of orders are lost. That repeats the last four quarters.

| Input | Bear | Base | Bull | Reason |
|---|---|---|---|---|
| People added by ads and other routes: Q4 2026 / 2027 / 2031 (492 in Q3; about 2,290 in twelve months, my split) | 490 / 1,950 / 1,650 | 540 / 2,100 / 2,000 | 585 / 2,400 / 2,700 | The company plans fewer ad dollars in 2027. Bear: ad fraud rule and dearer leads |
| People referred: same (108 in Q3, 122 in Q2) | 115 / 500 / 630 | 140 / 640 / 1,170 | 165 / 720 / 1,850 | October ran 30% above Q3's month: 140 a quarter. **Base needs 160 a quarter in 2027, 48% above Q3.** Evidence: 500 clinics against 300 a quarter before, and 30% of referrals from clinics that referred before. Against: referrals fell in Q3 while clinics rose |
| Orders per person added: ads / referred | 13% / 42% | 13.8% / 45% | 14.5% / 48% | Fits Q3: 124 direct units, of which about 50 referred. Not published by the company |
| Payer yes, today = 1: 2028 / 2031 | 0.95 / 0.90 | 1 / 1 | 1.04 / 1.13 | Bear: a narrower Medicare policy. Bull: private plans open after the trials |
| Direct price, $000: 2027 / 2031 | 67 / 66 | 67.5 / 71.5 | 68.3 / 74 | Medicare raised fees about 2% in 2026 |
| Outside the US: 2027 / 2031 (about 8.0 now) | 8.0 / 8.3 | 9.1 / 14.5 | 10.2 / 21.8 | +48% in 2025; hand-only device from mid-2027 |
| US clinics: 2027 / 2031 (about 3.6 now) | 3.9 / 4.2 | 4.8 / 8.3 | 5.4 / 13.0 | Doubled in 2025 |
| Product cost: each unit / fixed a year, 2027 | $7,200 / 7.2 | $7,000 / 7.3 | $6,800 / 7.6 | $7,000 and 1.8 a quarter repeat Q3 |
| Ads for each person added by ads, $, 2027 | 4,400 | 3,800 | 3,600 | About 4,400 in Q3, 3,550 over twelve months |
| Field and sales staff / research / general, cash, 2027 | 12.0 / 6.2 / 11.2 | 12.8 / 6.8 / 11.6 | 13.8 / 7.4 / 12.4 | Reported costs less stock pay and wear, plus bonuses that were paid in shares this year |
| The same three together, 2031 | 24.8 | 38.2 | 55.3 | Base grows about 5% a year; bear cuts in 2028 |
| Stock pay, % of sales, 2027 / 2031 | 5.5 / 4 | 6 / 4.2 | 6.5 / 3.8 | 0.6 a quarter is normal, 1.3 in Q3 |
| Shares sold on purpose | 7 in 2027 | 9 in 2027, 6 in 2028 | 12 in 2027 | Equity rule, lender's limit and repayments. More is sold whenever cash would fall under 4 |
| Discount on them | 25% | 25% | 25% | Own record under $1: 31% and 20% |
| Loan | 24 equal payments from June 2027 (balance sheet: 2.08 due by September 2027). 11.75%. The second $5M is not drawn | same | same | Filing; finance chief. If the share path is at $1.15 or more in 2028, the lender turns $3.0M into shares |
| The lender steps in | 25% | 0 | 0 | See below |
| What shareholders get then, a share | $0.05 | | | Zynex 2026: all shares cancelled. A forced sale at 0.4 times sales would leave about $0.14, and I give that one chance in three |
| A buyer within five years | 25% | 25% | 25% | The count in part 2. Pays the case's share price at the end of 2029 plus 30%, but no more than 0.6 / 2.5 / 4.7 times sales (Nevro, IRRAS, Paragon 28) |
| Weights | cash flows 25%, 2031 price 25%, buyer 25%, lender 25% | 37.5%, 37.5%, 25% | same as base | Cash flows and the 2031 price weigh the same |
| Discount rate | 12% | 12% | 12% | Two points above a steady company |
| Shares in 2031, at least | 1.5 times | 1.3 | 1.2 | Guide |

**The lender, 25% of the bear.** In the bear part of the list, two of about 20 (IMRIS, Valeritas) stopped without a sale and a third (Project Sage) left the SEC's list. That is 10% to 15%. Myomo has a secured loan with three tests, repayments from June 2027 and little cash, so I take about double. Judgment.

**The big idea, not in the range.** The brace becomes normal care after a stroke: $400M of sales in 2036. Anchor: the company counts 40,000 to 80,000 new people a year in the US who suit it. A tenth of 60,000 is 6,000 a year; at $60,000 that is $360M, plus $40M abroad. That is 8.6 times today's sales. Of 44 loss-making US device companies with $20M to $60M of sales (starts 2010 to 2015), eight reached 8.6 times within ten years. Of the 26 that started with growth under 30%, one did: Nevro, 4%. **My odds: 4%.**

**Next report, about 8 March 2027.** Good = a 2027 sales forecast whose middle is $50.0M or more. No forecast counts as weak. Chance by case: bear 15%, base 45%, bull 80%, so 37% in all. Myomo set its first 2026 forecast at 9% above 2025 sales; the same step from 46.5 gives about 50.5, so the line is a fair one.

**What I expect the word to rest on:** the multiple and the people referred. I will not change these inputs because of the value. Later changes are listed in part 6.

## 5. Faults in the automatic history that I put right

- Myomo's payables sit under a tag the script does not read, so they were missing. Now 6.86 in September 2026, as on the balance sheet.
- The loan's book value (13.44) mixes the money owed with the fair value of the lender's right to take shares, less costs. The model uses what is owed: 12.5 plus the 0.41 final fee. The rest (0.54) sits in other long-term liabilities.
- Equipment and software spending in 2025 was split wrongly by quarter. It now adds to 3.33 for the year.
- Share sales sat in "other financing". Moved: 9.6 in 2023, 21.2 in 2024.
- Interest and changes in the value of the warrants are one line in the accounts, so the history shows interest as zero and the whole amount in "other".
- Test of multiples: the first run took Inogen's sales without rentals. Fixed before any value was worked out. 2021 moved from 0.43 to 0.44; the middle of all 19 stayed at 0.33.

## 6. What I changed after seeing a result

1. **09:58 UTC. Bear costs from 2028.** The first build (sale multiples not yet solved) showed the bear losing about 10 a year until 2036 without a reaction. The guide forbids that. The board now cuts field, research and general costs to about 17.8 by 2031, close to the 17.0 of 2023 (my sum: reported costs less ads, stock pay and wear). Sales, people and ads in the bear stay as they were. The WhatIf tab shows the value with the first costs.
2. **09:59 UTC. Bull costs after 2031.** The first solved run gave bear 0.07, base 0.51, bull 3.39, fair value 0.86, start range 0.70 to 0.93. The bull's operating margin reached 28% in 2036. That is above every company that bills insurers itself (Electromed is best with 19%) and above the 20% I had written down for the big idea, which has twice the sales. Two of my own inputs did not fit each other. Bull costs now grow faster from 2032, so the margin ends near 20%. Costs to 2031 stay as they were. The change lowers the value. The WhatIf tab shows the first version.

**What I saw and left alone.** The bear is worth about 0.15 of today's price after five years. Past small loss-makers were worth 0.31 in the worst 40%. The guide says to look at bear sales first, and to leave a bear this low only for a sourced fact written down before the run. That fact is the secured loan with three tests, repayments from June 2027 and 2.75 of equity (part 4 above). Bear sales end 18% lower, against 3% to 8% lower in the middle of the bear group. I left both, because raising them after the run would have raised the value. A test shows the value with a bear at the record.

## 7. Ten inputs checked again (26 December 2026, 10:04 UTC)

| Input | Model | Source today | Match |
|---|---|---|---|
| Sales, third quarter 2026 | 12.331 | 12.330517, SEC data, 10-Q filed 9 November 2026 | yes |
| Operating result, same quarter | -1.724 | -1.723564, same | yes |
| Cash and short-term investments | 11.946 | 11.099159 + 0.847027, same | yes |
| Equity | 2.751 | 2.750692, same | yes |
| Receivables / stock of goods | 5.922 / 3.096 | 5.922058 / 3.096156, same | yes |
| Ads, same quarter | 2.176 | 2.176200, same | yes |
| Stock pay, nine months | 2.956 | 2.956308, same | yes |
| People added / orders / backlog / units | 600 / 258 / 217 / 222 | same figures, third-quarter call | yes |
| Referred people, share of those added | 18% | 18%, third-quarter call | yes |
| 2026 forecast | 46 to 47 | "$46 million-$47 million", same call | yes |

The company's "30% more in October" counts all direct people, ads and referrals together. I used it for referrals too. That is my step, not the company's.

## 8. The results, for the record

Bear 0.07, base 0.51, bull 2.95. Weighted 0.78. Start buying 0.67 to 0.89, buy more 0.54 to 0.67. Stricter test: 0.45, start 0.40 to 0.53. After the run I changed two inputs (part 6) and no other. The two changes together moved the weighted value from 0.85 to 0.78.

## 9. Revision after two outside reviews: sources checked, and inputs written before the run (26 December 2026, 10:26 UTC)

No value had been worked out with these inputs when I wrote this part. I had read both reviews, so I knew their values. The choice is therefore not blind. They are run once and kept.

**Facts checked at the source**

| Point | What the source says | Result |
|---|---|---|
| Sale multiples of the second reader's nine companies | stockanalysis.com ratio pages, middle of today and up to five year-ends: Electromed 2.33, Zynex 2.35, Tactile 1.48, Viemed 1.49, electroCore 1.43, Neuronetics 1.32, Quipt 1.11, Lifeward 0.46, Inogen 0.30 | match within 0.01 |
| Their four deals | Bioness: 48.9 paid at closing (buyer's 10-K), sales about 40 (buyer's release, search extract). BioTelemetry: 2,800 over 439 (Philips). Hanger and Nevro: research sources; Hanger's 2021 sales 1,120.5 (search extract of its release) | match |
| iRhythm and Novocure bill insurers themselves | Both 10-Ks for 2024 say so. Middles 6.64 and 3.67. Neither has had an operating profit in the last five years | added |
| Medicare fee | "It is now $68,800 for the flagship MyoPro Motion G" (Q3 call). CMS transmittal 14058, 25 November 2026: 2.5% more from 1 January 2027 | was wrong here: 65,872 is the April 2024 fee |
| Devices so far | "over 4,000 devices" (Q3 call) | was over 3,000 |
| Late-paid claims | 10-Q: 0.688 in the third quarter, 1.351 in nine months; 0.707 and 1.246 a year before | was 0.5 a year here |
| Anthem's policy OR-PR.00005 | Reviewed 13 August 2026, published 1 October: "investigational and not medically necessary for all indications", codes L8701 and L8702 | was missing |
| Commonwealth Care Alliance, guideline 126 | Covers it for its two Massachusetts plans, approval always needed, revised 22 January 2026 | was missing |
| Loan | Rate: the greater of prime plus 4.75% and 11.75%. Final payment: 3.25% of the $17.5M commitment, $568,750. No payments of principal for 18 months, 24 if the second part is drawn. A third part of up to $10.0M in 2027 if both agree | the fee was 0.406 here |
| Equity | 5.829 on 30 June 2026 (SEC data), under the 6 already | was missing |
| Exchange rule | Milestone Scientific, October 2025: 6 of equity after five years of losses, about 18 months to repair (search extract). SEC order 34-106893, page 18: a 30-day average value of 50 excuses a company | confirmed |
| Private plans, May 2025 call | First approvals "used to be somewhere around the 30% range", now "probably less than half of that" | agrees with 15% |
| Germany | 35% of approvals get their own device at once; 65% have a trial and 35% of those go on. So about 58% end with one | was "about 35%" |
| 27 checked claims | From the August 2025 call | had no date, and the wrong source |
| Referred people | Company on the third-quarter call: "10x". From its sales and people added: $33,600 and $26,400 for each referred person against about $8,600 and $9,200, so about three times (second reader's sum) | my 45% against 13.8% is 3.3 times: no change needed |

**Sale multiples in 2031 and 2036: bear 0.6, base 1.7, bull 2.5. The 0.33 rule is dropped.**

- List: `data/processed/multiple_list.csv`. The second reader fixed base as halfway between the middle of all and the middle of those that earned money. With 13 names that is (1.32 + 1.91) / 2 = 1.6. With iRhythm and Novocure the middle of all moves to 1.43, the middle of the earners stays, and halfway is 1.67. **Same rule, new middle: 1.7.**
- Bear 0.6 is Nevro's price, the third lowest of 15. Bull 2.5 is what Electromed sells for with growth and profit. Both as the second reader set them.
- These multiples count leases as debt, so I take leases off the 2031 and 2036 price. Myomo owes 7.8 of leases today. By contract about 1.3 is left at the end of 2031; renewed in full it would be near today's. I use 4.0, as the second reader did. Rent is already in the costs, so the cash-flow value does not lose it again.
- The guide's own rule is the square root of (1.63 x the formula), with half for the bear. It is run beside mine and shown.

**Other inputs that change**

| Input | Before | Now | Reason |
|---|---|---|---|
| Late-paid claims, base: Q4 2026, 2027 to 2036 | 0.1, then 0.5 a year | 0.45; 1.5, 1.3, 1.1, 0.9, 0.8, 0.7, 0.6, 0.5, 0.5, 0.5 | Record: 1.35 in nine months, 1.8 a year. They are paid for braces delivered before the insurer agreed. The company now books most plans at delivery with approval in hand, and contracts grow, so fewer such files are left |
| The same, bear | 0, then 0.2 | 0.30; 1.2, 1.0, 0.8, 0.6, 0.5, 0.4, 0.3, 0.3, 0.3, 0.3 | Refusals last, and Medicare checks more |
| The same, bull | 0.2, then 0.7 | 0.50; 1.7, 1.6, 1.5, 1.4, 1.3, 1.2, 1.1, 1.0, 1.0, 1.0 | More appeals won |
| Direct price, $000, base: 2027, then | 67.5, about 1.5% a year | 68.6, then 1.5% a year | 2.5% more from Medicare in January, on nearly all direct sales |
| The same, bear / bull 2027 | 67 / 68.3 | 68.2, then 67.2 flat / 68.7, then 2% a year | Same rise; in the bear private plans do not follow |
| Final loan fee | 0.406 | 0.569 | Loan agreement |
| Chance of a good report: bear / base / bull | 15% / 45% / 80% | 10% / 30% / 55% | See below |

**2027 base sales and the $50M forecast now fit each other.** With people and conversion as they were, the price and the late claims alone lift base sales for 2027 from 45.9 to about 47.4 (my sum on the funnel, sales only). That is inside the first reader's 47 to 48. Past first forecasts were 0.89, 1.26 and 0.96 times what the year brought (`data/processed/forecast_record.csv`; the third is still a forecast). With the middle of the three and their spread, a forecast of 50 or more has a chance of 9% at bear sales (40.8), 30% at base sales (47.4) and 56% at bull sales (53.8). Rounded: 10%, 30%, 55%. Three past years are few.

**Not changed:** people added, conversion, costs, odds of 50 / 30 / 20, the lender at 25% of the bear, the buyer at 25%, the discount rate. The planned share sales stay (7 in the bear, 9 and 6 in the base, 12 in the bull) at 25% under the market, the middle of Myomo's own two sales under $1. Anthem's policy is not new in substance, so today's approval rates already hold it; a test takes away all gains with private plans in the bull.

## 10. Results of the revision, for the record (26 December 2026)

Bear 0.07, base 0.76, bull 3.32. Weighted 0.93. Start buying 0.81 to 1.08, buy more 0.64 to 0.81. Stricter test: 0.58, start 0.52 to 0.69, Watch. By the guide's root: 1.16, 1.04 to 1.39, Buy more. No input of part 9 was changed after the run.

Two display faults were put right after the first build, without effect on the value: a check pointed at the wrong column, and today's EV over sales left out the 3.0 of the loan that can turn into shares (now 0.87, or 1.04 with leases). The test "today's multiple" uses the 1.04.

One more fact corrected: 150 clinics had referred people by the May 2026 call, not at the start of 2026. Not opened: the Milestone notice itself (the page came back empty) and Hanger's and Bioness's sales releases (search extracts).
