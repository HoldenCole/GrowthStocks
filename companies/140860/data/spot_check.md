# Park Systems (140860): inputs settled before the first run

Written 26 December 2026, 10:25 UTC, before `model.py` existed and before any share value was worked out. Only two small sums were run first: orders to sales, and sales to margin. Neither shows a share value.

**What I already knew.** The rough sum of the same day (fair value ₩201,000, "Start buying"; ₩138,000 and "Watch" at rivals' 22 times profit) is in the folder, so I did not choose blind. Where I leave it, the reason is below.

## 1. The sale multiple, settled first

**Choice: the shared formula times the industry ratio of seven named rivals (0.95, to the power one third), in base and bull. The bear takes 0.8 of it. No exception, no blend.**

Why, with the evidence I collected before the run (StockAnalysis ratio and income pages, opened 26 December 2026; growth is what really followed):

1. **Park itself.** At its five year-ends from 2021 to 2025 it sold at 12.3, 6.1, 8.1, 8.2 and 7.1 times sales. The formula gives 10.6, 9.1, 6.6, 7.0 and 6.8. The ratio was 1.16, 0.67, 1.21, 1.17 and 1.05: middle 1.16. So there is no sign of a lasting Korean discount, and none of a lasting premium I would dare to use.
2. **Rivals in the past.** The same sum for Nova, Camtek, Onto, Bruker, KLA, Oxford Instruments and Lasertec, 35 year-ends: middle close to 1. The slow growers sold lower: Oxford 0.64 to 0.99, Bruker 0.80 to 1.26.
3. **Profit multiples.** Rivals sell at 22.3 times next year's profit today (middle of seven). At their last five year-ends the middle was near 27, and Park's own was 27.5. So 22.3 is a low reading, not a normal one. But the formula will give a number above 27 for a company with a 20% margin. That is a real doubt, and the memo must show it.
4. **Rule for the test.** I show the word at each of these: 22.3 times next year's operating profit after tax (rivals today), 27.5 times (Park's own past), 3.2 times sales (Bruker and Oxford, the two slow rivals), 5.2 times (Park today), 8.1 times (Park's own middle). The word stays with the formula whatever they show. If one of them changes it, the first paragraph says so.

## 2. Odds: a list, not a feeling

List: `screen/frontier/calibration.csv`, losers in. Cut points fixed first: a case where the shares end below 1.15 times the start is a bear, above 2.8 times a bull.

| Group | Starts with a five-year result | Bear | Base | Bull |
|---|---|---|---|---|
| All companies that were earning | 519 | 45% | 40% | 15% |
| Makers of chip tools and measuring tools that were earning | 14 | 36% | 29% | 36% |

The second group is closer in business, but 9 of the 14 start in March 2021 and rode one boom. I give it one third of the weight: 42 / 36 / 22. **Used: 40 / 38 / 22.** I move two points from bear to base, because Park grew through 2019 and 2023. The rough sum had 35 / 45 / 20.

## 3. Orders, backlog and sales

**What ten years show** (year-end backlog from each annual report on DART, ₩B):

| Year end | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|
| Backlog | 4.1 | 6.3 | 13.1 | 15.6 | 14.2 | 20.9 | 43.7 | 51.9 | 61.2 | 63.6 |
| Change | | +53% | +107% | +19% | -9% | +47% | +108% | +19% | +18% | +4% |
| Sales the year after | +34% | +27% | +24% | +37% | +20% | +46% | +16% | +21% | +17% | |
| Backlog / next year's sales | 0.13 | 0.15 | 0.25 | 0.22 | 0.17 | 0.17 | 0.30 | 0.30 | 0.30 | |

- After the two great builds (+107% and +108%) sales rose 24% and 16%. So a build is real demand, but it never brought growth to match. Part of each build is slower shipping, for good: the backlog went from 0.15 to 0.30 of the next year's sales.
- This time backlog is +69% on the year, and each quarter of 2026 shipped a smaller part of the backlog and new orders than the same quarter of 2025 (31%, 32%, 36% against 36%, 43%, 41%).
- Base: sales up about 20% in 2027. That sits in the middle of the record.

**Inputs, orders in ₩B (Q4 2026, 2027, 2028). The split between China and the rest is my estimate: China is about 30% of sales by one broker (KIRS).**

| | Bear | Base | Bull | Why |
|---|---|---|---|---|
| Orders outside China | 35 / 174 / 154 | 42 / 208 / 232 | 48 / 238 / 286 | Q4 2025 total 55.9, Q4 2024 49.2. Twelve months to September 2026: 255.9 in total |
| Orders from China | 13 / 50 / 30 | 15 / 68 / 67 | 18 / 78 / 88 | Bear: halved by 2028, by US rules or local tools |
| Shipped in Q4 2026, share of backlog and new orders | 42% | 44% | 47% | Past fourth quarters 51% and 47%, cut because 2026 ran slower |
| Sales 2026 | 220 | 228 | 236 | Consensus 239.7 |
| Sales 2027, 2028 | 230, 200 | 273, 296 | 309, 361 | Consensus 2027 288.3 |
| Growth 2029 to 2032 | 5, 9, 8, 5% | 3, 11, 12, 10% | 8, 20, 20, 16% | One weak year in every case, so 2031 is on the trend line and not a peak |
| **Sales 2031** | **248** | **379** | **562** | |

- **Base 2031:** 11% a year from 2025. QY Research sees the whole market grow 11.2% a year, MarketsandMarkets 7.1%. Park's share held near 23.5%. So the base holds its share of the faster forecast. The rough sum had 417: I see no source for a gain of share, and growth without purchases was 2% this year.
- **Bull 2031:** 18% a year from 2025, the pace of the last three full years. It is close to half of the market QY sees.
- **Bear, the downturn:** in 2019 and 2023 chip equipment sales fell 7% and 1%, but measuring companies fell more: Nova -10% and -9%, Onto -19% and Camtek -2% in 2023. I take -10% for the cycle, and China at half takes off another 15% of sales over two years. Park's own sales never fell, so this is harsher than its record.

## 4. Costs

- **Gross margin 2031:** 64 / 66.5 / 68.5%. It was 63.8% to 66.4% in five years and 67.8% in nine months of 2026, with help from a weak won.
- **What stops growing.** Pay rose 28% in nine months but only 6.5% in Q3 on the year. The new head office has been in the cost since March. Fees (+₩1.8B) held purchase work. **What does not:** development +27%, staff 659 against 611 at the end of 2025.
- **Best margin: 26.2% in 2022.** Sales rose 46% and staff costs lagged. It fell to 19.0% the next year, when the hiring came. So it was a peak year's margin.
- **Operating margin 2031:** 10 / 20 / 26%. Base: the company's goal is 20% or more, the five-year average 21.7%. Bull: the record, held. Bear: just under this year's 11.9%, after a low near 3% in 2028.
- **After 2036:** 11.5 / 21.5 / 27.5%.

## 5. Bond, building, purchases, shares

- **Bond (₩100B, 8 June 2026).** Counted as debt, though the accounts show it as equity. No reset of the ₩267,747 price is in the notice. No coupon for three years. After that 3% a year, compounded back to the first day, and one point more each year. On 8 June 2029 Park may repay at face value. So bear and base repay then, with cash and a bank loan: it is free that day and dear the day after. In the bull the shares stand above ₩267,747 by then, so holders take 373,486 shares.
- **Purchases (₩40B of the bond money).** Not in sales, and the cash stays in. A fair purchase adds nothing. The what-if table shows the loss if the money is wasted.
- **Uiwang:** ₩23.5B of land still owed to July 2028. The building has no published cost. Gwacheon cost ₩78B, and the bond notice sets aside ₩40B for plant. Base ₩60B, halfway. Bull ₩78B. Bear ₩10B: a board in a slump waits.
- **Shares.** Base and bull: Park's own record (6.95M in 2021, 6.96M now, 0.2% a year), so only stock pay, plus the bond's shares in the bull. Bear: 1.2 times today's count, sold in 2030 and 2031 at the lower of the price path and the case's own worth.
- **Stock pay:** 1.2% of sales, divided by the market price path with no discount. (I first wrote 0.9%, the line in operating cost. The cash flow note shows ₩1.85B in nine months, 1.2%. Changed before the first run.)

## 6. Value

10% a year, terminal growth 2.5 / 3 / 3%, tax 21%. Cash flow value and year-five price at half each. A buyer needs the founder (32.3%), and at a fair price would change nothing, so no odds of a sale.
**Big idea:** none. No source gives a market clearly larger than the bull needs.

**Limits:** the bear should land between 0.66 and 0.77 of today's price after five years (worst 40% of earning companies). China may hold it a little lower.


## 7. Inputs checked against the filings (after the build, 26 December 2026)

All figures in ₩M unless marked. Q3 2026 report: [DART 20261113001327](https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20261113001327).

| Input | In the model | In the filing | Where |
|---|---|---|---|
| Order book, 30 September 2026 | 109,336 | 109,336 | Q3 2026 report, order table |
| New orders, nine months | 200,055 | 200,055 | Same table |
| Sales, nine months | 154,352 | 154,352 | Same table and income statement |
| Bank loans | 82,327 | 31,682 + 50,112 + 533 = 82,327 | Note on loans by due date |
| Trade receivables | 62,580.8 | 62,580.8 | Balance sheet |
| Inventory | 67,333.7 | 67,333.7 | Balance sheet and inventory note |
| Land and plants under construction | 47,950.4 | 13,422.6 + 34,527.8 | Plant note |
| Buildings | 92,241.8 | 92,241.8 | Plant note |
| Leased assets | 6,878.4 | 6,878.3 | Plant note and lease note |
| All plant | 159,258.0 | 159,258.0 | Balance sheet |
| Development in operating cost, nine months | 17,990.3 | 17,990.3 | Note on selling and administrative costs |
| Trade payables | 11,907.6 | 11,907.6 | Balance sheet |
| Shares issued | 7,002,469 | 7,002,469 | Share section |
| Options open | 86,490 | 86,490 | Option table, eleven grants added up |
| Bond: price and number of new shares | ₩267,747 and 373,486 | ₩267,747 and 373,486 | Note on earnings per share |

**Three choices about the accounts.** (1) Deposits of ₩36,000M sit in "other current financial assets". I count them as cash. (2) The bond sits in equity at ₩106,601M. I move ₩100,000M to debt and take out the ₩6,601M asset for the right to buy part of it back. (3) Depreciation for 2022 comes from a broker's EBITDA, not from the filing.

## 8. What changed after the first run

First run: 26 December 2026. No business input, no odds, no rate and no choice of multiple changed.

| Change | Why | Effect on the weighted value |
|---|---|---|
| Sale multiples and the price path set to the rule at the model's own growth and margins | The first run had placeholders (3.2 / 5.6 / 7.5) | ₩135,031 to about ₩133,700 |
| Bear shares sold: 0.62M in each of 2030 and 2031, at 0.38 of today's price in 2031 | To reach 1.2 times the count, at no more than the case is worth | In the line above |
| 12,000 unvested awards taken out of the count | Their cost is already in stock pay | +₩220 |
| Event test: noise around one quarter's sales from ₩9B to ₩15B | With ₩9B, one report moved the bull odds from 22% to 49%. That is too much for one quarter. Decided after I saw it. It pulls both ranges toward the middle | None. Good range was ₩174,292 to ₩268,908, now ₩147,946 to ₩229,672. Weak range was ₩86,410 to ₩137,769, now ₩93,503 to ₩148,307 |
| The row for rivals' 22.3 times profit in the what-if table | A fault: the rerun was skipped and showed the main result | None on the value. The row now says Watch |
| 2026 sales in the market, growth and guidance tables | A fault: nine months were counted twice | None on the value |

**What I noticed late and did not change:** pay slowed to +6.5% in Q3, but with benefits staff cost rose 20%, and all running costs rose 30%. So my cost inputs may be too kind. The inputs stay as written, and the what-if with fixed costs 10% higher shows the result: ₩116,083 and Watch.


## 9. After the two outside reviews: inputs settled before the second run

Written 26 December 2026, before the run. I had read both reviews, so this is not blind. Everything below was changed together and run once.

**Opened at the source today:** the enrolled text of S. 6088 ([govinfo](https://www.govinfo.gov/content/pkg/BILLS-119s6088enr/html/BILLS-119s6088enr.htm)), the order table and its notes in the Q3 2026 report, European Central Bank rates, the KIRS note, [Asia Economy, 23 December](https://view.asiae.co.kr/en/article/2026122116390536023), [The Viewers](https://theviewers.co.kr/View.aspx?No=4320781), StockAnalysis. Investing.com and a list site for earnings dates refused me. For those I use the first reader's reading and say so.

### Orders in the third quarter

Note 2 under the order table says the book is stated at the closing exchange rate. New orders are what makes the table add up. So a change in the rate lands in "new orders". Won per dollar, European Central Bank, my cross rate: 1,404 (Sept 2025), 1,444 (Dec), 1,525 (March 2026), 1,551 (June), 1,355 (Sept), 1,335 (24 December). Third-quarter average 1,419.

- Opening book of 112.5 at the new rate: -12.6% on the dollar part. With 60% to 90% in dollars (not published), that hides 8.5 to 12.8. **True orders: ₩67B to ₩72B, not ₩58.8B. The second reader is right.** With part of the book shipped at the average rate, my own sum at 75% gives about ₩69B.
- The same effect made the first two quarters look too good: about ₩2.9B and ₩1.3B. Nine months: about ₩207B, not ₩200B.
- **But those won were weak won.** In today's money (₩1,335, 75% in dollars) the last twelve months are about ₩51B, ₩56B, ₩71B and ₩66B, or ₩245B, against ₩256B as printed. So the two corrections pull in opposite directions.

| Orders, ₩B, today's won | Before | Now | Why |
|---|---|---|---|
| Q4 2026, bear / base / bull | 48 / 57 / 66 | 52 / 62 / 72 | About 20% above Q4 2025 in the same money. Nine months grew by about a third |
| 2027 | 224 / 276 / 316 | 227 / 276 / 316 | 2026 is then about 255 in the base. 276 is 8% more, the same growth I used before. The hidden orders and the stronger won cancel out |
| 2028 before the export act | 184 / 299 / 374 | 189 / 299 / 374 | |

Mainland China is now 26% of sales, not 30%. KIRS puts Greater China at 47.2%. That is the share of overseas sales. Of all sales it is 41.0%. If its 30% has the same base, the mainland is 26%. In the bear, orders outside China fall by the same 14% and Chinese orders by the same 61% as before.

### The export act

There are two rules. (1) Listed "key chokepoint" tools, for the whole country. (2) Section 3(b)(1)(B), (c)(1)(C) and (c)(2): **every** "applicable item" to a "covered facility" is refused, and servicing needs a license. An applicable item is any foreign tool with more than zero US content, or with chips made with US technology. A covered facility is a Chinese-owned plant for advanced chips, a Chinese-owned plant already under US limits on 1 October 2026, or a restricted Chinese maker of chip tools. It binds countries that make key tools; Asia Economy names South Korea. Almost any modern tool holds such chips (my reading). Time: 150 days after signing, and one delay of up to 90 days.

- **Odds that Park is stopped at such plants: 60%.** Judgment, from the first reader. The text is clear, so the doubt is whether Seoul follows, how Washington enforces it, and licenses.
- **Share of Chinese orders at such plants: one third.** Judgment. Park names no Chinese customer and I found no source for the share.
- **60% times one third is 20%.** Chinese orders are 20% lower from 2028 in base and bull: 46 (was 58) and 61 (was 76). Half of the lost share of sales is made up by fixed costs 2% lower. The bear already loses 61%.

### Bond

Holders pay with the bond itself. The bull does this already: in 2029 debt falls by 100,000 for the bond, shares rise by 373,486, and cash moves only with free cash flow and a bank repayment. I add a check to the Bond tab. No change of value.

### February report

- Consensus for the quarter is ₩79.7B (first reader, from Investing.com). My ₩85B was the yearly average less nine months, with old forecasts in it.
- Date: 4 February by StockAnalysis's estimate, 11 February by Investing.com. Last year's came on 5 February by two secondary sources. None is confirmed.
- **Three results, not two.** Strong: ₩80B or more, the consensus. Weak: under ₩70B. In between lies my base case, and it changes little.
- One quarter says little about five years. So each case's own fourth quarter counts for 40% of its distance from the average, with a spread of ₩8B. Before the run this gives a strong report about 2.6 times as likely in the bull as in the bear, and a weak one 2.8 times as likely in the bear. The second reader uses 2.5 and 2.25.

**Not changed:** odds 40 / 38 / 22, the multiple rule, 10%, half weight on cash flows, costs other than the 2% above.

### What came out, and what I touched after the run

- Bear / base / bull ₩41,236 / ₩134,335 / ₩287,355. Weighted ₩130,760. Start buying ₩109,943 to ₩172,394. The word stays Start buying. Before: ₩133,694 and ₩112,350 to ₩176,381.
- Stricter test: ₩119,509, ₩99,436 to ₩159,653, Watch.
- No input was changed after the first look at the result. The second pass of the build only settles the exit multiple and the share price path, which depend on each other.
- The export act costs about ₩4,400. Orders, the won and the 26% share together add about ₩1,500.
- The lines at ₩80B and ₩70B were set before the run. The run then showed that the word turns at about ₩72B. So a report between ₩70B and ₩72B counts as in between, but the word would be Watch. The memo says so. I left the lines alone.
- The bond check passes in all three cases.
