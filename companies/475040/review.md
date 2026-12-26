# Skeptic review of 475040 and what changed

A fresh reader with no stake in the model attacked it. Full text: `data/skeptic_raw.md`. They raised 12 objections. I checked each at source where I could. I accept eleven in full or in most parts, and one in part. The verdict stays Avoid, and by a wider margin.

| Per share, ₩ | Before | After |
|---|---|---|
| Bear / base / bull value | 274 / 439 / 5,053 | 327 / 286 / 3,520 |
| Odds | 38% / 44% / 18% | 36% / 44% / 20% |
| Weighted value | 1,206 | 947 |
| Weighted value, with my 3% odds of the big idea | 1,466 | 1,215 |
| If the prospectus came true | 7,758 | 8,027 |
| Start buying | 1,285 to 1,715 | 1,010 to 1,345 |
| Buy more | 1,005 to 1,285 | 860 to 1,010 |
| Weighted return a year, 5 years / 10 years | -7% / 4% | -14% / 0% |
| Bull odds needed for Watch / to start buying | 32% / 44% | 52% / 70% |

| # | Objection | Verdict | What I did | Before to after |
|---|---|---|---|---|
| 1 | The claim that a sale beats carrying on (640 against 439) comes from new holders' money | Right, my error | Every stop now counts cash without new shares. New shares sell at what each case is worth, less 20%. Every what-if sets that price again | Sale at the end of 2027 in the base: 640 to 294 |
| 2 | Stopping early beats the base case, and the memo does not show it | Mostly right | New Choices tab. Each case has odds of stopping at the end of 2026, stopping at the end of 2027, or carrying on. The memo gives the worth of a stop on 31 December | Base, stop at the end of 2026: 580, 1,080 or 1,580 on paper; 732 after six months of selling, by my odds. If the board always stopped then, fair value would be 1,513 |
| 3 | The bull rests on contracts nobody has signed | Right | Said under the first table, with a table for 0, 2, 3, 4 and 6 contracts. Bull 6 to 5 a year from 2029, the best year so far. Base 4 to 3.5, the middle of the record | Bull 4,231 to 3,520 |
| 4 | The reason for 18% bull odds does not hold | Right | Starting rate 21% from the study of 105 listings. Up 6 points because the bull needs only 54% of planned 2028 sales. Down 7 because it is a third-year test | 18% to 20%; weighted value +64 |
| 5 | Base royalties are cut harder than the label says | Right | Memo gives 16% of plan in 2028 and 23% in 2029. Signed cars 60% to 75% of plan, still a year late. The company's own stress case cancels a fifth | Base 269 to 286 |
| 6 | No software-only price to compare with | Right | Cerence added. I also found a closer one: Seeing Machines, safety software, about ₩10,300 a car. My prices stay | At ₩6,900 throughout: bull 232, fair value 570 |
| 7 | Development work is generous beside the cost cut | Right, my error | Jobs are 1.2 for each contract won, the 2026 ratio. From 2028 half of the staff cost follows the jobs | Weighted value: about 80 lower from the base and 95 lower from the bull |
| 8 | The ₩30B sale has no comparable, and the bear acts too late | Right | Six similar firms on the Choices tab. Prices of 0, ₩27B and ₩54B at 50/30/20 in the bear and 40/35/25 in the base. The bear cuts at once in mid-2027, and one time in four it stops a year sooner | Average price ₩30B to ₩19B. Bear 274 to 327 |
| 9 | The base exit multiple is richer than the bull's | Right, my error | Both get 12 times EBITDA. That is 1.5 and 3.0 times sales | Base 295 to 286 |
| 10 | The convertible breaks the price path | Right, my error | No convertible in the base. In the bull it converts at the price on that path, ₩3,526. The share sale comes in the second quarter of 2027 | No change in value |
| 11 | Today's royalties outside Aptiv run above the plan in 2027 | Right, my error | Cars now follow the plan: ₩0.7B in 2027 | Weighted value -6 |
| 12 | "Sells shares twice" and the Vuno wording | Right | Both rewritten | Wording only |

Before and after figures for single changes come from the final model with that one input put back.

**What moved the value most.** Jobs tied to contracts and staff cost took about 175 off the weighted value. The lower number of contracts in the bull took about 140 off. Odds on what the board does added about 105, against a base case that always carries on.

**What I changed after seeing a first result.** Two things.

1. **The odds of the base case.** My first run gave only 15% to a stop and 85% to carrying on. New shares then had to sell at about ₩50, under the ₩100 par value. KOSDAQ also removes shares that stay under ₩1,000. I had missed that rule, and it is in the prospectus. So I gave 55% to a stop at the end of 2027 and 30% to carrying on. The base rose from about 170 to 286, and the weighted value by about 50.
2. **The five and ten-year figures now count money paid out in a stop,** carried forward at 7% a year. Before, that money vanished from them. The top of the start-buying range rose from 1,201 to 1,345. The values per case did not move.

**What I rejected.** Part of objection 2: the reviewer's ₩1,140 for an early sale assumes a certain buyer at ₩30B and no cash used while selling. Three of six similar firms closed with no reported price. I count the odds of no buyer and six months of cost. In objection 6 I add the voice price but do not adopt it, because the closer match supports mine.

**Not confirmed.** The odds of each route and the ₩54B price are my judgment. The study has no third-year figures. Vuno's final price, whether the November bond was repaid, and the result of the regulator's review.

**Strongest argument against my verdict, which I accept as unresolved:** Aptiv is locked in until 2029 and needs this software for its next camera. It may pay for new shares, or for the company, at a price that my cases do not justify. A 20% chance of a bid 30% above today's price would lift fair value to 1,689. The signal would still be Avoid.

## 26 December 2026: what the shares sell for in 2031

Not a new review. A study of 1,864 past prices (`screen/frontier/multiples.md`, section 8) gave every company one formula for the year-five sale multiple. Mine was a judgment: 12 times EBITDA in base and bull. The inputs were written before the run, in `data/processed/multiple_inputs.json`. Nothing in cars, prices, costs or odds moved.

| Per share, ₩ | Before | After |
|---|---|---|
| Sale multiple 2031, times sales, base / bull | 1.53 / 3.05 | 3.85 / 5.21 |
| Bear / base / bull value | 327 / 286 / 3,520 | 327 / 360 / 4,584 |
| Weighted value | 947 | 1,193 |
| Weighted value, with my 3% odds of the big idea | 1,215 | 1,453 |
| Start buying | 1,010 to 1,345 | 1,275 to 1,700 |
| Buy more | 860 to 1,010 | 1,000 to 1,275 |
| Bull odds needed for Watch / to start buying | 52% / 70% | 35% / 47% |
| Signal at 3,090 | Avoid | Avoid. Watch at 2,123 |

- **The kind margin.** The model's gross margin was 94%, because the company prints no cost of sales. That would count twice, in profit and in the multiple. The last printed margins, staff counted, were 12% in 2022 and 26% in 2021. So half of the team, less when there are fewer jobs, now counts as cost of sales, with its rent and equipment. Base 61%, bull 56%. With the 94% the multiples would have been 4.4 and 6.4.
- **Industry ratio.** Six driver-assistance firms: Innoviz 0.14, Mobileye 0.47, Hesai 0.85, Ambarella 0.97, Horizon 0.99, Arbe 1.32 of the formula. The middle, 0.91, takes 3% off. Without it the top of the start range is 1,729. The word is Avoid with and without.
- **Bear.** Kept. Every route there is a sale or a closing. Its 2031 worth is 0.16 of today's price. The worst 35% of small loss-makers in the record came to 0.26.
- **Shares.** Base count in 2031: 25 times today's before, 5 times now, because new shares sell at a higher worth. Bull 1.27 times. Both are above or near the usual 1.2 to 1.3, so nothing was added.
- **A reason that went.** I gave 55% to a stop at the end of 2027 partly because new shares would sell under the ₩100 par value. They would now sell near ₩260. See the next section.
- **My own peers, for the test.** 3.2 times sales in base, 7.6 in bull. Top 2,020, still Avoid.
- **Chance of losing half.** See the last section.
- **Where the rule may be wrong here.** It pays 3.9 times sales, or 30 times EBITDA, for a base that earns a 2% margin. Mobileye sells for 1.3 times. At 12 times EBITDA the top was 1,345.

## 26 December 2026, later: new odds for the base case

The old odds of a stop had lost their reason, so I set them again from evidence. I wrote it down before the run, in `data/processed/multiple_inputs.json` (odds_of_routes).

| | What it says |
|---|---|
| Cash against burn | About four quarters. The base needs ₩35B in 2027, a fifth of today's market value. It must raise |
| Par value, ₩100 | Stops nothing, at ₩3,090 or at ₩260 |
| Under ₩1,000 | Makes it harder. [One merger of shares, up to 10 for 1](https://www.dt.co.kr/article/12062253), is allowed if none was done in the year before |
| Past listings of this kind | [27 of 171](https://www.the-stock.kr/news/articleView.html?idxno=31837) since 2021 sold shares to the public or holders later. [5 of 300](https://view.asiae.co.kr/article/2026090409151204545) were removed. [18 were on the watch list](https://news.nate.com/view/20260309n04039) in March 2026 |
| Small loss-makers | 36% lost half in five years, 19% lost 80%. They fell. They did not mostly close |

- **The sum.** Money failed for between 5 of 32 (16%) and 23 of 50 (46%). The middle is 31%, of the 85% that did not stop sooner. A stop at the end of 2027 goes from 55% to 25%, and carrying on from 30% to 60%. The periods differ and private sales are not counted, so this is a guide.
- **Result.** Base 360 to 359. Weighted value 1,193, unchanged. Start range 1,274 to 1,698 before, 1,286 to 1,715 now. Buy more from 998 to 991 at the low end. Avoid before and after. Watch at 2,144. I knew before the run that the value would hardly move, because the two routes are worth the same.
- **It matters more elsewhere.** Good news now lifts the base more and bad news cuts it more. With the signed contracts on plan the base is worth 1,407, not 924.
- **Not changed: the 15% for a stop at the end of 2026.** It never rested on the price of new shares. But I found no firm of this kind that chose to close and pay out its holders, so it looks generous. At zero, the base would be about 294 and the weighted value about 1,164.
- **Chance of losing half.** Replaced the same day by one sum for all companies. See the next section.

## 26 December 2026, last: the price of new shares that pay for a need

The rule changed. Shares that fund a need in the case's own cash plan sell on the market price path, less the usual discount. Only stock pay and shares added to match the record are held to the case's own worth. My base sold ₩52B at its own worth, near ₩260 a share. That was too harsh, so I corrected it and ran it once.

| Per share, ₩ | Before | After |
|---|---|---|
| Price of new shares in 2027, base / bull | 263 / 3,312 | 2,444 / 3,078 |
| Bear / base / bull value | 327 / 359 / 4,584 | 327 / 696 / 4,549 |
| Weighted value | 1,193 | 1,334 |
| With my 3% odds of the big idea | 1,453 | 1,590 |
| Start buying | 1,286 to 1,715 | 1,425 to 1,920 |
| Buy more | 991 to 1,286 | 1,068 to 1,425 |
| Signal at 3,090 | Avoid | Avoid. Watch at 2,400 |

- **How.** The path goes from today's price to the case's own 2031 price if it carries on, by the same percentage each year, less 20%. The bull was halfway to its worth. It now follows the same path, a little lower.
- **Stock pay** in the base is given at the case's own worth: 2.5 times as many shares for each won.
- **What it rests on.** Buyers of new shares pay about ₩2,400 for what this case says is worth about ₩856. If they paid only its worth, the base would be ₩361 and the top 1,706.
- **The 25% odds of a stop now matter.** With the old 55% the weighted value would be 1,260, not 1,334. Before, the two routes were worth the same. The evidence for 25% did not use the share price, so it stands.
- **Chance of losing half: about 50%.** One sum for all companies (`shared/scripts/half.py`): 51% from my three cases, 52% from past companies of this kind. My own 70% rested on a lower base.
- **My own peers.** Top 2,183, still Avoid.
