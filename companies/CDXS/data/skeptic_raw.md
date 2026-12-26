# CDXS: skeptic review

## Part 1. My own rough cases, written before the memo, the model or the frontier tables

Written 2026-12-26 03:33 UTC. Read so far: the brief, the guide, data/research.md, accounts.csv, facts.csv, segments.csv, industry_peers.csv. The task note gave away the modeler's odds (42/42/16), the word (Watch) and the big idea odds (3%), so my odds are not fully blind. I had not seen any value per share.

Year five is 2031. Discount rate 13%. Figures in $M except per share.

| Case | Odds | What happens | Sales 2031 | EV / sales | Net debt | Shares (M) | Price 2031 | Today |
|---|---|---|---|---|---|---|---|---|
| Bear | 45% | No large ECO deal. A share sale below $1 in 2027 to satisfy the cash rule. Cost cuts in 2028. The enzyme business falls back toward its 2024-26 middle | 55 | 1.2 | 20 | 195 | $0.24 | $0.13 |
| Base | 38% | Enzymes grow to about 80. Small ECO licences and test work, about 40. Near break-even. Below consensus, which has 169 already in 2030 | 120 | 2.5 | 20 | 190 | $1.47 | $0.80 |
| Bull | 17% | Two or three ECO licences, one drug in late trials, enzymes about 110 | 230 | 5.0 | -30 | 185 | $6.38 | $3.46 |

- Weighted, without a big idea: **about $0.95**. My honest range is $0.65 to $1.40.
- A 3% big idea would add about $0.10 to $0.20. That gives about $1.05 to $1.15, close to the $1.12 price.
- First word before reading the memo: Watch, or a very small Start buying. It is a coin toss, and it rests on the terms of one share sale.

## Part 2. Comparison with the memo

Written 2026-12-26 03:41 UTC. Pages were opened on 26 December 2026. SEC pages and calls were read through a summarizing tool, so quotes are short. Reruns used the workbook's own formulas and a copy of path.py in scratch. Nothing in the project was changed except this file.

| | My first look | Memo | After review |
|---|---|---|---|
| Bear / base / bull odds | 45 / 38 / 17 | 42 / 42 / 16 | 44 / 42 / 14 |
| Bear / base / bull value | $0.13 / $0.80 / $3.46 | $0.18 / $0.44 / $2.60 | $0.18 / $0.49 / $2.57 |
| Weighted, no big idea | $0.95 | $0.67 | **$0.64** |
| With the big idea at 3% | about $1.10 | $0.84 | **$0.81** |
| Start buying | not worked out | $0.73 to $1.06 | **$0.71 to $1.02** |
| Word at $1.12 | coin toss, Watch or small Start | Watch | **Watch** |

**Why I came down.** My first base had sales of $120M in 2031 and my bull $230M. Two things moved me: the history of customer A (objection 2) and the record of like companies (objection 1). My first look was too kind.

**The sums are right.** I wrote my own yearly model in plain Python. It gives $0.18, $0.44 and $2.61, or $0.676 weighted and $0.844 with the idea. The workbook has $0.674 and $0.842.

## Objections, most serious first

**1. JUDGMENT. The cases pay more than the memo's own list. Value too high.**
- The odds come from 183 loss-makers worth $70M to $250M (screen/frontier/calibration.csv). The bear's worth comes from another list, 249 companies with sales of $20M to $100M. Two lists, each used where it fits.
- I split the lists at the memo's odds. Figures are the average worth after five years over the starting price.

| | Worst 42% | Next 42% | Best 16% | Average |
|---|---|---|---|---|
| The memo's 183 | 0.03 | 0.75 | 3.67 | 0.91 |
| All 1,063 loss-makers | 0.20 | 1.26 | 4.81 | 1.38 |
| Memo, 2031 price over $1.12 | 0.30 | 1.43 | 5.51 | 1.61 |

- Only 3% to 4% of either list made 5.5 times or more. The bull has 16% odds of that.
- In fairness, the 183 include firms with almost no sales. Codexis has real sales and cash, so it should beat them. The bear at 0.30 fits its proper row (0.31). The bear is fair. The base and the bull are the kind ones.
- Fix: bull 14%, bear 44%. The weighted value falls $0.05 and the top falls from $1.06 to $1.00. Say in the memo that two lists are used.

**2. ERROR of omission. The filings say more about customer A than the memo does. This supports the cut to $16M a year.**
- The memo says 2025 sales to A are "not given". They can be bounded. The receivable shares at December 2025 match one for one: A, G and H in the [Q3 10-Q](https://www.sec.gov/Archives/edgar/data/1200375/000120037526000026/R20.htm) are 40%, 13% and 14%, and D, F and J in the [10-K](https://www.sec.gov/Archives/edgar/data/1200375/000120037526000006/R25.htm) are 40%, 13% and 14%. So A is the 10-K's customer D (my inference).
- D was 10% of 2024 sales, about $5.9M, and under 10% of 2025, so under $7.0M. Then about $24M in 2026. That is a jump of about four times in one year.
- By quarter in 2026, from the [Q1](https://www.sec.gov/Archives/edgar/data/1200375/000120037526000012/cdxs-20260331.htm) and [Q2](https://www.sec.gov/Archives/edgar/data/1200375/000120037526000019/cdxs-20260630.htm) reports: about $3.2M, $4.6M and $8.3M.
- Against the cut: management ties growth to "the approval and launch of new products by our customers" ([release](https://www.sec.gov/Archives/edgar/data/1200375/000119312526458492/d189706dex991.htm)). Nothing says A is storing. "Some stockpile drug, some don't" was a general answer about launches. So the one third is a guess, as the memo admits.
- My view: $16M is fair. At $12M the top is $1.03, at $20M $1.10, at $24M $1.12.

**3. ERROR of omission. $5.0M of the $15.9M growth is enzymes for trials, not for sold drugs. Slightly too kind.**
- The [10-Q](https://www.sec.gov/Archives/edgar/data/1200375/000120037526000026/cdxs-20260930.htm) splits nine-month growth into $11.0M for commercial drugs and $5.0M for trials and process work. In Q2 most of the growth was trial work. Such orders stop when a trial ends.
- The memo starts "all other" sales at $29.5M in 2027 and grows them 6% to 8%. That is up from about $27M. At $28.5M and 4% growth the base is $0.38 and the top $1.03.

**4. ERROR of omission. The memo never mentions contract assets.** They are sales booked but not billed: $0.5M in December, $4.3M in June, $8.6M in September ([balance sheet](https://www.sec.gov/Archives/edgar/data/1200375/000120037526000026/R2.htm)).
- They track customer A's quarterly sales closely: $4.3M against $4.6M in Q2, $8.6M against $8.3M in Q3. That is a pattern, not proof. If it is real, A's sales are booked before they are billed, and one buyer decides the cash.
- Fix: one line in the memo, and a bad sign in "What to watch". No change to value.

**5. JUDGMENT. The base is not how a board would act. Value slightly too low.**
- The base loses money at the operating line every year to 2033. Its cash flows are worth about -$73M before net cash. It sells $86M of shares to get there. Yet the memo says that closing ECO is worth the same.
- That test leaves overhead at about $22M to $23M. The memo's own stand-alone sum says the enzymes need $19M.
- I closed ECO in the base in mid-2028, with overhead of $20M from 2029. The base earns 5% by 2031 and sells $30M of shares, not $86M. Value goes from $0.44 to $0.49, the top from $1.06 to $1.09.
- At $22.4M of overhead there is no gain. So the guide's rule on ten-year cash burners is broken in form, but the cost is only about five cents in the base.
- Fix: use the shutdown as the base if no license is signed by the end of 2028.

**6. JUDGMENT and PRESENTATION. "The enzymes are worth the price" is too strong.** This feeds no value, but it is the memo's title and first point.
- Way 1 values profit before depreciation. It leaves out capital spending ($2M in the base), stock pay and all tax. It grows 5% for ever, while the base uses 2.5%. With $3.5M of those costs taken off it is about $47M to $62M, not $106M.
- Way 2 uses 2.4 times sales from Biocatalysts. That divides a price paid in [May 2021](https://chemanager-online.com/de/news/brain-biotech-erhoeht-anteil-am-enzymproduzenten-biocatalysts) by sales of the year to 2017. The same page says sales grew strongly since. The true multiple was lower. deals.csv says so, the memo does not. The page itself gives no sales figure.
- At today's 1.9 times, way 2 is about $102M. The middle, one year earlier, is about **$70M, not $104M**. My range is $60M to $105M. Without customer A's $16M, the unit would make no profit at $19M of overhead.
- Nobody can own the enzymes alone. To get there, 2027 must first burn about $35M.
- Fix: title such as "a good small enzyme business, and a costly option". Say $60M to $105M.

**7. The one price for the 2027 sale: the correction is right.** Three prices for one sale in months cannot stand. The modeler's brief says the next sale can follow today's price.
- The guide's default is 10% off unless the company's record shows another. The record is wider than the memo says, and the model's price is net cash per share.
- July 2026: $24.9M net for 18.0M shares is $1.38, or **30% under** the $1.99 last price, not 25% ([prospectus](https://www.sec.gov/Archives/edgar/data/1200375/000119312526316045/d131805d424b5.htm), 10-Q). In 2025 the open program sold 7.24M shares and cost about 5%, not 3% ([10-K](https://www.sec.gov/Archives/edgar/data/1200375/000120037526000006/cdxs-20251231.htm)). The dossier misses that sale.
- The program has $26.4M left. The stock trades about 1.2M shares on a middle day (29 October to 24 December, [prices](https://stockanalysis.com/stocks/cdxs/history/)). Selling $30M is about 30M shares, or 25 full days of trading. In half a year that is hard without a block sale.
- So 20% is my number for the first sale. 15% is a little kind.
- **It does not decide the word.** Top at each discount: 5% $1.08, 10% throughout $1.08, 15% $1.06, 20% $1.05, 25% $1.04. All are Watch.

**8. The big idea does shape the word, and the memo is mostly honest about it.**
- The memo gives the word with and without the idea, near the top. That is good. The headline is Watch both ways.
- But without the idea it holds by less than one cent (top $0.903, line $0.896). Nearly every small change makes it Avoid. With the idea, 3% gives Watch and **4% gives Start buying** ($1.12). One point on a guess moves the word.
- The strict word is Watch only with the idea. By the rule, the strict word should read Avoid.
- There is a second route the memo does not use. The guide also gives Watch for a dated event that could lift the range to the price. A deal in 2027 at 35% with a range of $1.40 to $1.98 does that. So Watch stands without the idea. Fix: rest the word on that event, and say the strict word without the idea is Avoid.

**9. JUDGMENT. The deal odds of 35% have no clock behind them. Slightly kind.**
- The list of 14 is a real list with losers. But it counts what happened at any time, not within a year. Two of the seven wins are Codexis's own older products. The Ajinomoto line counts as use by others while its note says no license to others was found.
- Of the eight RNA and DNA methods on the list, I count two clear cases of a paid deal or outside use, or three with Ajinomoto.
- Two dates were missed. The loan, the price and the new sales chief all argue for a slower deal. Term sheets and a first transfer to a large drug maker argue the other way.
- I use 30% for 2027 and 45% by the end of 2028. This changes the event odds, not the value today.
- The memo's 30% for a kilogram by the end of 2028 looks **too dark**. Scale rose tenfold in each of the last steps, and the company aims for the end of 2027. For fragments I would say 45%. It feeds no value.
- Royalties of $25 to $60 a gram are guesses. Half of that cuts the bull to $1.76 and the top to $0.90. This is the largest single unknown.

**10. The loan: read correctly, with two gaps.** I read the [8-K](https://www.sec.gov/Archives/edgar/data/1200375/000119312526454447/d187712d8k.htm) and section 4.2(w) of the [agreement](https://www.sec.gov/Archives/edgar/data/1200375/000119312526454447/d187712dex101.htm).
- The test runs at all times on the last closing price, not at year end. Liquidity counts only free cash in controlled accounts, less bills over 90 days late. The model tests year ends only.
- *Bear:* shares are sold, the plant stops, and the loan is repaid from the cash that guards it. Sound.
- *Base:* cash sits $2.6M above the line in 2028 and 2029. One slow customer payment breaks it. The loan earns nothing: about $1.5M of interest comes in and $4.5M goes out each year. Repaying it at the end of 2028 adds one cent.
- *Bull:* cash is $10M to $24M **below** the loan from 2028 to 2030. That is allowed only while market value stays above $400M. One close under it is an instant default without a cure, because cash is far below 90%. inputs_log.md says this. The memo does not. If the bull keeps the cash at all times, the weighted value falls by half a cent.

**11. JUDGMENT. The sale multiple follows the rule, but the peers suit it poorly. Slightly too high.**
- The seven ratios run from 0.28 (BRAIN) to 4.24 (Maravai). BRAIN is the closest in size and business. The big profitable drug makers and Novonesis set the middle. Agilent and Twist were left out openly.
- The rule was kept: list before ratios, more than five, power of one third. So this is not an error. The lift of 1.10 adds about $0.07 to the top ($0.99 without it).
- The base sells at 4.1 times sales with a loss of 9% of sales. Today it sells at 1.9 times. The guide says the formula runs high at thin margins, but only when growth is under 5%. Base growth is 8%, so the note does not apply. At 0.7 times the middle the top would be $0.97.
- The memo says plainly that the base rests on this. Good.

**12. JUDGMENT. The buyer is counted once and the odds are modest, but no list supports 40%.** That is 17% over all cases at $0.39 in 2028. At a weight of 25% the top is $1.05. Adding 15% odds of a sale at 3.5 times sales in the base gives $1.08. Neither moves the word. A sale of the enzymes alone would trigger the loan and leave ECO without income, so I would not add one.

**13. PRESENTATION. The base is below the lowest broker, and the memo does not say so.** The 2027 base is $58.9M. The five estimates run from $78.7M to $105.8M (data/raw/fmp_estimates.json). Against that file, 2024 sales came in lower (59.3 against 65.3) and 2023 and 2025 higher, 2025 only with the Merck payment. Caution is fair, but the reader should know.

**14. ERROR, small. Wrong pages cited.**
- The $2.75M milestone and the regions are in [R11](https://www.sec.gov/Archives/edgar/data/1200375/000120037526000026/R11.htm). facts.csv, segments.csv and research.md cite R12, which is loss per share. Customer shares are in R20, not R11.
- The Enzymes tab says the stockpile remark came on the Q3 call. It came on the [Q2 call](https://stockanalysis.com/stocks/cdxs/transcripts/662644-q2-2026/). The Q3 call has no such words.
- "Codexis closed under $1 on three days" is right: 11, 12 and 24 November.

## Key inputs checked at the source

| Input | Model | Source | Same? |
|---|---|---|---|
| Cash and investments, 30 Sep 2026 | 72.659 | R2, XBRL: 29,213 + 43,446 | Yes |
| Restricted cash | 1.612 | R2 | Yes |
| Debt | 41.278 | R2, XBRL | Yes |
| Receivables and contract assets | 15.650 | R2 | Yes |
| Shares, 9 Nov 2026 | 109.598M | XBRL cover | Yes |
| Product sales, Q3 and nine months | 15.740, 36.149 | Q3 release | Yes |
| Customer A | 33%, 11% | R20 | Yes |
| Guidance | $72M to $76M | Q3 release | Yes |
| Loan rule, rate, fees | 42.5, 400, 10.5%, 5%, 3/2/1% | 8-K | Yes |
| July sale | $1.50, 25% under | Prospectus: $1.99 last. Net $1.38 | Headline yes, net no |
| Open program cost | 3% | 10-K: 0.8 on 17.3 in 2025 | No, about 5% |
| 50-gram contract | low seven figures, half product | Q4 call: "fairly evenly split" | Yes |
| Leases | 31.0 | R18. Most is paid by 2031, so little effect on the exit | Yes |
| Alnylam plant | $250M, late 2027 | [release](https://investors.alnylam.com/press-release?id=29466) | Yes |
| Price, 24 Dec 2026 | $1.12 | price page | Yes |

Hongene: the [page](https://drug-dev.com/?p=146193) says "clinical-grade batches" and gives no scale. The memo's wording is fair.

## What flips the word at $1.12

| Toward Start buying (top of $1.12 or more) | Toward Avoid (top under $0.90) |
|---|---|
| Big idea at 4%, not 3% | No deal by the end of 2027 ($0.53) |
| Bull odds of 18%, not 16% | The modeler's own peers ($0.86) |
| Customer A keeps $24M a year (just) | Half the bull royalty: $0.90, on the line |
| Customer A at $20M and ECO shut in the base ($1.17) | Big idea left out, with almost any one bad change |
| A signed deal ($1.98) | |

**The price of the 2027 share sale is not on this list.** The first run's $1.13 came from selling bull shares at $1.97 months from now.

## Does it belong on the list?

Yes, but near the bottom, as an option and not a holding. The bull is 13 times today's price in ten years and the big idea 19 times, so it could be far bigger. But the base only doubles in ten years, ECO has no lasting customer, and simpler methods lead. It should move up only on a signed deal. If the list is meant to be short, leave it off until then.

## Would I sign it

**Yes, if** the title changes, objections 2 to 4 go into the memo, and the word rests on the dated deal and not on the big idea. I would sign Watch. I am about 65% sure of the word and about 35% sure that the true value is within 25% of mine.

**The strongest case against Watch:** without the big idea and with the bull at 14%, the top is $0.84 to $0.86 and the word is Avoid.
**The strongest case for buying:** management ties the growth to launches. If customer A holds its volume and a board under pressure shuts ECO, the top is $1.23.
