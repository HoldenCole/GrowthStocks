# Skeptic review of CAI and what changed

A fresh reader with no stake in the model attacked it. Full text: `data/skeptic_raw.md`. The reader reproduced the workbook exactly, then raised 15 objections. I reopened the source behind each one: the quarterly report on sec.gov, Medicare's own rate file, call transcripts and annual reports of larger peers. I fixed the new inputs before I looked at the new range, with one lapse, described below. The verdict stays Watch. The range fell a little, because the corrections that hurt (bull multiple, stock pay, blood price) outweighed those that helped (price guide, bear case, odds).

| | Before | After |
|---|---|---|
| Verdict at $17.18 | Watch | Watch |
| Start buying | $11.68 to $15.58 | $11.24 to $14.98 |
| Buy more | $8.88 to $11.68 | $8.59 to $11.24 |
| Price above the top of the start range | 10% | 15% |
| Bear / base / bull value | $2.25 / $11.77 / $30.94 | $2.97 / $11.12 / $26.52 |
| Weighted value | $12.27 | $11.75 |
| Middle of the start range, with 2% odds of the big idea | $13.26 | $12.76 |
| Odds, bear / base / bull | 35% / 45% / 20% | 30% / 50% / 20% |
| Five-year return on the weighted price | 6% | 5% |
| Average of the three five-year returns | about 0% | about 0% |
| Base revenue, FY27 / FY31 | $1,259M / $2,031M | $1,304M / $2,044M |
| Base EBITDA after stock pay, FY27 / FY31 | $116M / $274M | $137M / $259M |

| # | Objection | Verdict | What I did |
|---|---|---|---|
| 1 | Several inputs flip the signal and the memo hid it | Right | A table on page one shows changes in both directions, to the cent, with the verdict each gives. Every row comes from `sensitivity.py` |
| 2 | Base is below guidance on price and cases | Right. The guide is $265M for 65,000 cases, or $4,077 each, with no older payments | Base now starts at $4,077. Cases grow 21% in 2027 (was 18%), because the finance chief called growth above 20% "a fair assumption" |
| 3 | Bear odds and bear contents do not match | Right | Both rebuilt. `odds.py` puts each bad event, alone and together, through the base case. All states average $11.87 a share. A 29% bear weight gives the same value, so I use 30% (was 35%) |
| 4 | Memo left out that Medicare's 2027 file keeps the $8,455 rate | Right. The file shows a private median of $8,455.00 | Now in the memo. Odds of a hard cut fall from 25% to 20%. The bear cut moves to the next reset in 2030, at the legal limit of 15% a year |
| 5 | The same fact weakens the blood price rise | Right | $5,250 is what private insurers already paid at the middle. Base counts Medicare plus contracts worth 20% of sales: 57% of the full rise by 2029. Bear gets the Medicare part only. Odds of no rise at all fall from 25% to 10%, because a formula sets the rate |
| 6 | Blood growth of 67% is not a company number | Right in the main | The company said both tests sped up from the June quarter, so blood grew between 50% and 67%. I now use 11,500 blood cases (about 50%) and 50,000 tissue cases (about 16%), marked as my estimate. The reader's low end of 47% conflicts with "sped up" |
| 7 | Cash flow model values year ten far below my own multiple | Right as a disclosure. Method kept | The memo shows both figures and why they differ: 10.5% is charged for ever to a business that by then grows about 5%. The cash flow half is the cautious half. Using the exit value alone gives $11.65 to $16.75, still Watch |
| 8 | Stock pay falls with no reason | Right | Now 6.0% of sales in FY31 and 5.5% in FY36 (was 4.9% and 4.1%). Exact Sciences went from 9.9% at $2.1B of sales to 6.7% at $3.2B |
| 9 | Base margin has no precedent here | Accepted as a disclosure | The memo shows that 18% of new clean sales became EBITDA last year, against 25% in my base. I raised costs with the extra cases. I did not add a further 5%, which would give $10.76 to $14.35 |
| 10 | Bull multiple is above its best match | Right | 23x after stock pay, equal to Veracyte (was 25x) |
| 11 | Bear managers do nothing for years | Right | They stop hiring in 2027, cut from 2028, end screening work, repay the loan and stay just profitable after a small loss in 2027 |
| 12 | Two different returns for one purchase | Right. It comes from the shared rule | Both shown with what each assumes. 5% uses my 2031 share price without the big idea. 4% assumes the price drifts to fair value, which includes the cautious cash flow half and the big idea |
| 13 | "Good outcome" for the next report was below guidance | Right | Good is now above $4,130 a case and bad is below $4,000 |
| 14 | Next best tissue rate is not $5,000 | Right. The $5,000 codes are blood tests | Now $4,500, so $8,455 is 88% higher |
| 15 | Share count shortcut | Accepted in part | Vested and unvested options are now separate, which adds 1.7M shares (293.3M). I did not count every stock unit, because its unbooked cost of about $125M is already charged as future stock pay. The memo gives the full count of 300.4M |

**The lapse in order.** My first run of `odds.py` gave a matching bear weight of 24%, which would round to 25%. Its "plain failure" state ended with a higher margin than the base case, which makes no sense, and its costs were not the ones I had set beforehand. I changed the cost path after seeing that number and got 29%. I then put every setting back to the ones fixed before any run, and got 28.5%. That last run is the one used. With 25% bear and 55% base the start range would be $11.59 to $15.45, still Watch.

**Also tested and not adopted.** Stock pay flat at 6.7% in every case: $11.07 to $14.77. No tax losses usable: $10.87 to $14.49. Discount rate 9%: $12.10 to $16.13. Discount rate 12%: $10.10 to $13.75. All stay Watch. The full list is in `data/sensitivity.csv`.

**Other changes.** Base payments for older tests start lower and follow the guide of none in the December quarter. The path for share prices used when stock is issued follows the new case values. The final margin rule is unchanged, but now gives 15.5% in the base case (was 17%). The text of the quarterly report confirms the Justice Department demand and the $2.9M settlement of 2022.

**Not verified.** Medicare's final 2027 list was not posted on 24 December 2026. The quarterly report does not mention the founder's pledged shares, so the April proxy is the only source, and it gives no loan size. The data theft claim has no company confirmation. Call comments come from third-party transcripts.

**Strongest argument against my verdict, which I accept as unresolved:** growth is rising, the high tissue price is backed by what private insurers really paid, and the stock has halved on news that may prove small. If cases grow 3.5 points a year faster than I assume to 2031, today's price is already inside the start range. The opposite is just as easy: 2.5 points slower and the verdict is Avoid. The signal is a close call, not a firm one.

**Later change, 24 December.** The shared range formula was corrected: the 7% test now uses my own 2031 share price forecast. Start buying moved from $11.24-14.98 to $11.45-15.36 and buy more from $8.59-11.24 to $8.59-11.45. Both return figures now use that forecast, so objection 12 is settled at the source.

## Correction of 26 December 2026: sale multiples, share count, cost per test

All models now take the year-five sale multiple from one formula, fitted on 1,864 past prices (screen/frontier/multiples.md, section 8), adjusted by a third for what companies of the same trade sell at today. Two earlier versions were tried the same day and replaced. A second reader then valued Caris from scratch and checked the model: `data/skeptic2_raw.md`. This part answers that review. The table compares with the state before today.

| US dollars a share | Before | After |
|---|---|---|
| Price | 17.18 (23 December) | 16.93 (24 December) |
| Sale multiples 2031, times sales, bear / base / bull | 1.00 / 2.43 / 4.71 | 1.98 / 4.16 / 6.17 |
| The same, times EBITDA before stock pay, base / bull | 13 / 18 | 31.30 / 26.45 |
| Sale multiples 2036, times sales, bear / base / bull | 1.00 / 2.71 / 4.27 | 2.07 / 3.79 / 5.63 |
| Cash cost per test in 2031, base: tissue / blood | 1,160 / 1,490 | 1,135 / 2,345 |
| Operating margin 2031 after stock pay, base | 9.9% | 4.5% |
| Shares in 2031 against today, bear / base / bull | 1.11 / 1.11 / 1.08 | 1.20 / 1.20 / 1.20 |
| Bear / base / bull value | 2.97 / 11.12 / 26.52 | 3.55 / 11.45 / 28.26 |
| Weighted value, without and with the big idea | 11.75 / 12.76 | 12.44 / 13.31 |
| Start buying | 11.45 to 15.36 | 11.48 to 16.96 |
| Buy more | 8.59 to 11.45 | 8.61 to 11.48 |
| Stricter test, start buying | 9.49 to 12.65 (Avoid) | 9.93 to 14.74 (Watch, by 15%) |
| Chance of losing half in five years | 30%, from the bear point | 20%, the shared sum of my cases and the record (first 14%) |
| Word | Watch | Start buying, by 3 cents |

Multiples by the formula and shares add $2.92, the industry ratio $0.86, the new costs take off $3.09. Costs, peers and the rule for the odds were written down before the run (`data/processed/cost_and_peers.json`, `multiple_inputs.json`). There was one run and I kept it.

| The second reader said | Answer |
|---|---|
| From scratch $17.0, within $14.3 to $19.5 | Stated on page one. The price sits almost on the reader's middle value |
| The cost cuts have no support: 7% tissue, 19% blood | Right, and the start was wrong too. The June report gives the split: the blood laboratory cost $19.0M more on about 7,000 more tests in half a year, $2,400 a test in materials alone. I had $1,850 in all. Now $2,345, with tissue at $1,135 and the same total. Of the 10% rise in cost per test, about 4 points are mix and 6 like for like. Base and bear are flat. The bull keeps the old savings. Old savings in the base: $14.25. Half: $13.36. None in the bull either: $11.43, Watch |
| Fair multiples 1.8, 4.0 and 5.8 | Not used, since the rule must be the same for every company. Shown as a line: $12.04, range to $16.38, Watch |
| Test makers sell at 1.36 times the formula today, past laboratories at 0.76 | The twelve were listed before I looked up their ratios in this pass, though I knew the reader's figure. Result 1.36. My ten earlier names alone give 1.12 (range to $16.26, Watch), 1.0 gives $15.86 (Watch), 0.76 gives $14.98 (Watch), and with Illumina and Agilent 1.50 gives $17.34 (Start). This input decides the word |
| The "listed labs" test is one-sided | Right. It used Quest, Labcorp and NeoGenomics only. Now named as the three slow labs. It gives $9.76, range to $13.06, Avoid |
| Margin tests should let the multiple follow | Done. In every test the multiple, the long-run margin and the price of new shares now follow |
| Without late payments Caris breaks even | Right. It counts as a loss-maker: 30% times 48% is 14%. The shared sum that replaced this later the same day gives 20% |
| New shares must not create value | They now sell at the lower of the market path and what the case is worth. New shares a year: 6.5, 10.4 and 12.0 million |
| Bear odds | The event tree was the stated method before today: its 29% became my 30%. I reran it with the same chances. All states average $12.55, which matches 28.7%, so 30% stays |
| Not reached: late payments, Justice Department | Both now read in the September report: "$17.2 million" of revenue for earlier tests, and a demand that is "in too early a stage to assess potential outcomes" |
| Not reached: final 2027 rates, the bill, the data theft | Still unconfirmed. Medicare's page showed no final rates on 26 December. The site of Congress refused the request. Caris has filed no report on the theft claim. I opened no rate file behind a licence page |

**Is the rule right here? I think it is still high for the base case.** Base sells at 31 times EBITDA before stock pay and 57 times after it, with an operating margin of 4.5%. The formula gives little weight to profit. By 2036 growth is 4.8% and the margin 5.6%, close to the zone where the guide warns it runs high. The cash flow half values the base at $5.05, the sale at $17.85. The stricter test, the ratio at 1.0 and the reader's multiples all say Watch.

**The other way.** Base profit now grows by 14 cents on each new dollar of sales, against 18 in the last year. Management expects savings, and I count none. The reader's own value is $17.0.

**The bear against the record.** Its 2031 price is 0.51 of today's. The row for larger loss-makers at 30% odds says 0.53.

**Bear and long-run margin.** With flat costs the bear only breaks even in 2036. Its long-run margin is held at 4%, the floor `odds.py` already used, since owners would close tests that lose money.

**The event file, added later on 26 December.** Good means a first 2027 sales guide with a middle of $1,254M or more, the consensus of ten analysts. I set the chances before I computed the ranges.

| | Bear | Base | Bull | All |
|---|---|---|---|---|
| Sales in 2027, my model | $1,118M | $1,304M ($1,274M without older payments) | $1,414M | |
| Chance of a good guide | 10% | 40% | 85% | 40% |
| Odds after a good guide | 7.5% | 50% | 42.5% | value $18.00, start $16.16 to $23.95 |
| Odds after a poor guide | 45% | 50% | 5% | value $8.74, start $8.37 to $12.30 |

The two values average back to $12.44. The record of guides against consensus:

| Date | Guide, middle | Consensus then | |
|---|---|---|---|
| Aug 2025, for 2025 | $680M | $588M | Above. [Investing.com](https://ng.investing.com/news/earnings/caris-life-sciences-shares-up-7-as-revenue-guidance-tops-estimates-93CH-2058887) |
| **Feb 2026, first guide for 2026** | **$1,010M** | **$1,020M** | **1% below.** [Earnings Whispers](https://www.earningswhispers.com/epsdetails/CAI/202512). Benzinga gave $1,198M, far from the others, so I set it aside |
| May 2026 | $1,010M, kept | $1,010M | Level. [Earnings Whispers](https://www.earningswhispers.com/epsdetails/CAI/202603) |
| Aug 2026 | $1,035M | $989M | Above. [Earnings Whispers](https://www.earningswhispers.com/epsdetails/CAI/202606) |
| Nov 2026 | $1,045M | $1,020M | Above. [Earnings Whispers](https://www.earningswhispers.com/epsdetails/CAI/202609) |

Raises during a year beat consensus, partly on late payments for older tests. The only first guide of a year did not, and this event is a first guide. In the base case the company would have to guide within 2% of my own figure without older payments. An analyst on the November call recalled that the finance chief takes a conservative stance when he guides, and he gave no answer on 2027. So 40%, not more. One case is thin evidence. The consensus figures come from secondary sites, read on 26 December 2026.

Tables in the parts above show older numbers on purpose.
