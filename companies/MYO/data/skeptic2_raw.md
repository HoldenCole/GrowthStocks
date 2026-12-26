# Myomo (MYO): second reader, from scratch

26 December 2026. Price $0.84 (24 December close, [price file](../../../shared/data/raw/px_MYO.json)). Pages were read on 26 December 2026. "Inference" is my own sum. I did not open the first valuation, and I saw no value for it.

**One leak to know about.** research.md, which I was allowed to read, shows the first reader's peer multiples (1.5 to 2.2, and 1.63 for companies that bill insurers). I saw them before I picked mine. I built my own list, but the choice was not blind.

## Answer

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Odds | 40% | 45% | 15% | |
| Sales in 2031 | $39M | $69M | $116M | |
| Sale multiple (value with debt and leases, over sales) | 0.6 | 1.6 | 2.5 | |
| Share price in 2031 | $0.07 | $1.55 | $5.25 | |
| **Value today at 12% a year** | **$0.04** | **$0.88** | **$2.97** | **$0.86** |

- **Start-buying range by the guide's rule: $0.64 to $1.08, middle $0.86.** The top is the price that still returns 7% a year.
- **After a strong next report: $0.90 to $1.50. After a weak one: $0.41 to $0.71.**
- **Would I buy at $0.84? No, although the rule puts the price inside the range.** About 60% sure. I would start at $0.65 or below. Anyone who follows the rule anyway should hold at most 0.5% of a portfolio.

Why I say no when my own cases say $0.86:
1. **The whole gap is a higher sale multiple.** At today's multiple (1.03) the same cases give **$0.47**.
2. **The record says about $0.43 to $0.59** (below). It does not use my cases at all.
3. **Four bad dates come before any proof:** a season of few new people, a likely exchange notice, a share sale, and the first loan repayment in June 2027.

**The one fact that would change my mind:** at least 750 people added in the December quarter, with about 150 of them referred by clinics.

## 1. Facts checked at the source

| Item | Checked figure | Source |
|---|---|---|
| Sales, last three quarters | $10.11M, $11.71M, $12.33M (+3%, +21%, +22%) | [Q1 call][q1], [Q2 call][q2], [Q3 release][q3r] |
| Units | 172, 211, 222 | same |
| Price per unit | $58,800, $55,500, $55,500 | same |
| Orders | 239 (from research.md, not re-checked), 255, 258 | [Q2][q2], [Q3][q3] |
| People added | 723, 739, 600 | [Q1][q1], [Q2][q2], [Q3][q3] |
| Of these, referred by clinics | 11%, 17% (about 122), 18% (about 108) | same |
| Sales from referred people | 20%, 23%, 27% | same |
| Backlog | 226, 218, 217 | same |
| Payers, Q3 | Medicare Part B 54%, private Medicare plans 17% | [Q3][q3] |
| Gross margin | 68.2%, 72.1%, 71.3% | same |
| Operating loss | $3.2M, $2.3M, $1.72M | same |
| Cash and short investments | $11.95M on 30 September | [10-Q][k] |
| Operating cash used | $1.3M in Q3, $5.45M in nine months | [Q3 release][q3r] |
| Book equity | $5.83M on 30 June, $2.75M on 30 September | [SEC data][x] |
| Shares | 40.10M common (3 November) + 3.76M prepaid warrants + 1.77M unvested units = **45.63M** | [10-Q][k], [R36][r36], [SEC data][x] |
| Options | 16,936, far above the price | [R36][r36] |
| Lender's warrant | 1.37M at $0.96 | [R36][r36], [loan 8-K][l8] |
| Medicare fee, larger model | about $68,800 now | [Q3][q3] |
| Medicare fee from 1 January 2027 | **+2.5%** for braces | [CMS notice, 25 November 2026][cms] |

**The loan** ([8-K][l8], [agreement][l10]):
- $12.5M drawn. Prime plus 4.75%, **never under 11.75%**. The company said it was paying 11.75% in June ([conference][ia]).
- Interest only until 4 May 2027, then 24 equal payments of about $0.52M a month. Last date 1 June 2029.
- $5M more can be drawn until 4 May 2027. It delays repayments by six months.
- Up to $10M more in 2027, only if the lender agrees.
- **An end fee of $568,750**, worked out on the full $17.5M.
- Tests: $2.5M of cash at all times. Three-month sales at 75% of plan. Six-month cash use no higher than 150% of plan or $2.0M, whichever is larger.
- The lender holds all assets, patents included. It may turn $3M of loan into shares at about $1.15.

**The exchange:**
- Companies with five years of losses need $6M of equity ([Milestone Scientific's notice][mlss], 2025). A 30-day average value of $50M still excuses them ([SEC order, 13 November 2026][ny], page 18).
- Equity was already short on 30 June. The 30-day average value of the common shares fell under $50M about 18 November, and is now about $36M (inference from prices). **I expect a notice within months.** The SEC filing list to 11 December shows none.
- Like cases got about 18 months to fix it. Under $5M on average, or one close under $0.25, there is no grace.

## 2. What drives sales

**Referred people are worth about three times others, not ten** (inference):

| | Sales per person added the quarter before |
|---|---|
| Referred, Q2 and Q3 2026 | $33,600 and $26,400 |
| All others, Q2 and Q3 2026 | about $8,600 and $9,200 |

- 16% of Q1 orders were referred ([Q1][q1]). That is 38 orders from about 67 people a quarter earlier: 57%.
- On the Q3 call the company said ten times. In September it explained the ten as leads becoming people added, which is an earlier step ([September][h]).
- Counting referred people three times, the funnel shrank 17% from Q2 to Q3, and 8% from Q1. That is milder than the plain -19% and -17%.

**Yearly model.** Direct sales = people added x share who get a brace x price ($63,000, inferred). Germany, brace clinics and Veterans grow at their own rates. Start: $46.45M in 2026, inside guidance of $46M to $47M.

| 2031 driver | Bear | Base | Bull |
|---|---|---|---|
| Referred people a year (2026: about 430) | 440 | 870 | 1,600 |
| Share who get a brace (about 48% now) | 40% | 44% | 48% |
| Other people added (2026: about 2,280) | 1,500 | 2,200 | 2,700 |
| Share who get a brace (about 14.5% now) | 13% | 14.2% | 15% |
| Price per year | flat | +2% | +2.5% |
| Other channels, growth | 2-4% | 12% to 7% | 22% to 15% |

| Base, $M | 2027 | 2028 | 2029 | 2030 | 2031 |
|---|---|---|---|---|---|
| Sales | 50.7 | 55.6 | 60.1 | 64.7 | 69.2 |
| Operating result, after stock pay | -7.0 | -4.8 | -2.8 | -1.0 | 0.5 |
| Shares sold, $M | 8.0 | 0 | 1.1 | 0 | 0 |
| Cash at year end | 10.2 | 8.3 | 5.0 | 5.7 | 8.1 |
| Loan at year end | 8.8 | 10.6 | 8.0 | 8.0 | 8.0 |
| Shares, millions | 60.0 | 62.1 | 65.3 | 67.1 | 68.8 |

- 2027 sales match consensus ($51.1M, [forecast file](../../../shared/data/raw/consensus_MYO.html), last updated 23 November).
- $60M a year is where the company expects to stop using cash. In my base that is 2029, before loan payments.
- Bull: sales $58M in 2027, operating margin 17% in 2031, 63M shares.
- Costs rise 3.5% a year in base, about 40% as fast as sales.

**Share sales.**
- They happen at the market price of the day, which moves from $0.84 toward each case's own 2031 price.
- Buyers get 20% off in base, 15% in bull and 30% in bear, plus a 7% fee. The company's two sales under $1 were 31% off ([January 2023][o1]) and 20% off ([August 2023][o2]), with fees of 7% and 6%.
- Stock pay adds 1.6M to 2.3M shares a year in base.
- Base and bull roll over $8M of the loan in 2028. That is an assumption. Without it: $0.85.

**If money runs out.** Bear needs $29M of new money at falling prices and ends with 209M shares. I give it a 35% chance that holders get nothing: 4 of the 12 record companies that lost half or more ended at about zero. The lender is paid first. Zynex, which also bills insurers, is the recent example: its lenders took [100% of the equity][zy] in March 2026.

### Odds, from a count
I listed US device filers with sales of $25M to $75M, growth of 0% to 35% and an operating loss, first year 2010 to 2020, from [SEC data][fr]. I took out four that are not device makers. **38 remain.**

| After five years | Count |
|---|---|
| Sales at 1.05 times or less | 8 |
| Failed, no sales on file (IMRIS, Valeritas, TearLab, Vapotherm) | 4 |
| Sales at 2.5 times or more | 7 |
| Middle, for the 25 with sales on file | **1.49 times** |
| Lost half or more, of 33 with prices | **12 (36%)** |
| Lost 80% or more | 9 |
| Ended above the start price | 12 |
| Average and middle price result | **0.90 and 0.74 times** |

- **Bear 40%:** 12 of 38 by sales, 12 of 33 by price, plus a few points because the loan falls due while equity is nearly gone.
- **Bull 15%:** 7 of 38 grew 2.5 times, but holders of two of those lost over 90%.
- **Base 45%:** the rest. Base sales end at 1.49 times 2026, the record's middle.

**The record as a price test.** Fourteen of the 33 started at 2.5 times sales or less, as Myomo does. They averaged 1.02 times after five years (middle 0.98). At 12% a year that is $0.49. Four bought companies have no start price. If all four doubled, the figure is $0.59. For all 33 it is $0.43.

## 3. The 2031 multiple, chosen before any value

Rule file written first (`prereg_multiple.md` in my script folder). Value counts leases as debt, on both sides. Living companies enter with the middle of six readings: today and five year-ends ([StockAnalysis][sa]).

| Bills insurers itself | Middle | | Deal | Times sales |
|---|---|---|---|---|
| Electromed | 2.34 | | [Bioness, 2021][bio] (arm and leg stimulation braces) | **1.2** paid at closing |
| Zynex | 2.35 | | Hanger, 2022 (brace clinics, [$1.25B][han]) | 1.1 |
| Tactile | 1.49 | | Nevro, 2025 ([$253M][nev]) | 0.6 |
| Viemed | 1.49 | | BioTelemetry, 2021 ([$2.8B][bt]) | 6.4 |
| electroCore | 1.43 | | | |
| Neuronetics | 1.32 | | | |
| Quipt | 1.12 | | | |
| Lifeward | 0.46 | | | |
| Inogen | 0.30 | | | |

- Middle of all 13: 1.32. Middle of the six that earned money: 1.9.
- **Base 1.6**, halfway, because I expected a thin profit in 2031. The model then gave 0.7%, so 1.6 is on the kind side.
- **Bull 2.5**, what Electromed fetched when it grew and earned.
- **Bear 0.6**, the lower quarter and Nevro's price.
- **Bioness is the closest twin:** about $40M of sales in 2020 and a $14M operating loss (buyer's announcement, read as a search extract). A buyer paid 1.2 times.
- The project formula gives 3.9 for base and 6.0 for bull. I did not use it: 12 of these 13 fetched 2.35 or less.
- Hanger's sales ($1.12B in 2021) come from research.md's ratio. I did not open them.

## 4. Tests

| Change | Value |
|---|---|
| Today's sales multiple (1.03) held to 2031 in base and bull | **$0.47** |
| No funnel recovery in base, bull odds kept | $0.66 |
| No funnel recovery and no bull at all | $0.27 |
| Medicare and plan fees cut by a third in 2028, costs cut 15%, other channels down 15% | **$0.45** |
| No share sale, costs as planned: base breaks the loan's cash test in 2027 | $0.52 |
| Base with no share sale but costs frozen, same sales | base alone $1.27, not $0.88 |
| Share sale only when needed | $0.94 |
| $14M sold at 35% off | $0.74 |
| Stronger than my bull ($157M of sales, 3.0 times): worth $4.92 | adds $0.20 at 5% odds |
| Odds 30/50/20 | $1.05 |
| Odds 50/40/10 | $0.67 |
| Base multiple 1.3 or 1.9 | $0.77 or $0.94 |
| Bull multiple 1.6 | $0.72 |
| 15% fewer or more other people added | $0.73 or $0.98 |
| Costs growing 2 points a year faster or slower | $0.74 or $0.95 |
| Discount rate 10% or 15% | $0.94 or $0.75 |

**Next report** (about March 2027). These are my own odds, not a count:

| | Test | Odds | Range | Middle |
|---|---|---|---|---|
| Strong | 750 or more added, 2027 forecast of $53M or more | 25/50/25 | $0.90 to $1.50 | $1.19 |
| Weak | under 650 added, forecast of $47M or less | 55/38/7 | $0.41 to $0.71 | $0.56 |

## 5. What $0.84 assumes

To earn 12% a year, the share must reach $1.48 by the end of 2031. With 69M shares that takes either:
- about **$66M of sales at 1.6 times**, a clear step up in the multiple, or
- about **$103M of sales at today's 1.03 times**, which is 17% growth a year.

So the price already pays for a middling success. It does not look like a bargain, and it is not absurd either.

## 6. Errors I looked for, both ways

**I may be too harsh:**
- Referred people convert well and referring clinics went from 150 in May to over 500 in November. My base adds only 9% to 23% more referred people a year.
- Freezing costs would do more for holders than a share sale. Management has cut before.
- 1.6 is far below the project formula. A buyer such as a large brace company could pay more. I count no separate buyout.
- Four bought companies are missing from the price record, which makes it look worse than it was.

**I may be too kind:**
- The base re-rates the stock by 55% on almost no profit.
- My bull pays 6.2 times today's price. The best of 33 like companies paid 2.9 times.
- Book equity stays below zero in base from 2028. The listing then depends on a market value above $50M.
- No case has a full loss of Medicare payment. There is no written policy, and the one finished trial found no extra recovery (from research.md, not re-checked).

**Changes I made after a first look at the result.** My first run used odds of 35/45/20 and no planned share sale, and gave $1.10. I then finished the count, moved the odds to 40/45/15 and added an $8M sale in 2027. That gave $0.85. Cutting the bear's wipe-out chance from 50% to 35%, to match the count, gave $0.86. The multiples were never changed.

## 7. research.md: what I found wrong or out of date

1. **"They turn into sales ten times better."** The company did say it on the Q3 call, but its own numbers show about three times. The ten belongs to an earlier step.
2. **Medicare fee "about $65,900."** That is the April 2024 fee. It is about $68,800 now, and rises 2.5% on 1 January 2027.
3. **"Over 3,000 devices."** The Q3 call says over 4,000.
4. **Loan's lowest rate "MISSING."** It is 11.75%. The $568,750 end fee, the possible $10M third part and the six-month delay were not listed.
5. **The equity rule marked as "older text."** The November 2026 SEC order confirms the $50M exemption, as a 30-day average. Equity was already under $6M on 30 June.
6. **Break-even at $15M a quarter** is on free cash flow. It leaves out about $6M a year of loan repayment.

The other figures in the table above matched.

## 8. MISSING, or not checked

- How many people still wear the brace after a year. Not published.
- Start prices for Rochester Medical, Palomar, MGC Diagnostics, Cogentix and TearLab. I counted TearLab as a full loss because it left the market in 2020. I found no page on what holders got.
- One 2018 start value in the project's record for Strata Skin looks too high. I kept its result (0.49).
- Price per unit by channel. My $63,000 for direct sales is inferred.
- The lender's yearly plan, so I cannot tell how near the tests are.
- Clinical trials, patents, rivals, insider trades and insurers' policies. I took these from research.md. I read only the first part of the November fraud proposal.
- The exchange's own rule page. I used the SEC order and another company's notice.
- Any news after 11 December. My search found none.

Scripts: `/tmp/claude-0/s/003028839919/scratchpad/myo_second/` (`model.py`, `tests.py`, `t2.py`, `cohort.py`, `coh2.py`, `px.py`).

[q1]: https://stockanalysis.com/stocks/myo/transcripts/592491-q1-2026/
[q2]: https://stockanalysis.com/stocks/myo/transcripts/662685-q2-2026/
[q3]: https://stockanalysis.com/stocks/myo/transcripts/725286-q3-2026/
[q3r]: https://www.sec.gov/Archives/edgar/data/1369290/000119312526453593/myo-ex99_1.htm
[k]: https://www.sec.gov/Archives/edgar/data/1369290/000119312526453623/myo-20260930.htm
[r36]: https://www.sec.gov/Archives/edgar/data/1369290/000119312526453623/R36.htm
[x]: https://data.sec.gov/api/xbrl/companyfacts/CIK0001369290.json
[l8]: https://www.sec.gov/Archives/edgar/data/1369290/000119312525274238/myo-20251104.htm
[l10]: https://www.sec.gov/Archives/edgar/data/1369290/000119312525274238/myo-ex10_2.htm
[ia]: https://stockanalysis.com/stocks/myo/transcripts/695647-iaccess-alpha-virtual-best-ideas-summer-investment-conference-2026/
[h]: https://stockanalysis.com/stocks/myo/transcripts/743333-h-c-wainwright-28th-annual-global-investment-conference/
[cms]: https://www.cms.gov/files/document/r14058cp.pdf
[mlss]: https://www.barchart.com/story/news/35428640/milestone-scientific-commits-to-regaining-nyse-american-compliance-following-notification
[ny]: https://www.sec.gov/files/rules/sro/nyseamer/2026/34-106893.pdf
[o1]: https://www.sec.gov/Archives/edgar/data/1369290/000119312523008486/d364362d424b4.htm
[o2]: https://www.sec.gov/Archives/edgar/data/1369290/000119312523222697/d505904d424b5.htm
[zy]: https://elevenflo.com/cases/zynex-inc-1899/analysis
[fr]: https://data.sec.gov/api/xbrl/frames/us-gaap/Revenues/USD/CY2015.json
[sa]: https://stockanalysis.com/stocks/elmd/financials/ratios/
[bio]: https://www.sec.gov/Archives/edgar/data/1665988/000162828022005816/bvs-20211231.htm
[han]: https://www.sec.gov/Archives/edgar/data/722723/000110465922081588/tm2221435d2_ex99-1.htm
[nev]: https://www.sec.gov/Archives/edgar/data/1237831/000123783125000031/gmed-20250930x10q.htm
[bt]: https://www.philips.com/a-w/about/news/archive/standard/news/press/2020/20201218-philips-to-become-a-global-leader-in-patient-care-management-solutions-for-the-hospital-and-the-home-through-the-acquisition-of-biotelemetry-inc.html
