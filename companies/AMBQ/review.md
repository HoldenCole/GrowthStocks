# Skeptic review of AMBQ and what changed

A fresh reader attacked the model and the memo. Full text: `data/skeptic_raw.md`. They traced sales, cash, customer shares and the share count to the filings, and those match. They raised 14 objections. I checked each at source and accept all of them in whole or in part. The verdict stays Avoid. It is further from Watch than before, not closer.

| Per share, $ | Before | After |
|---|---|---|
| Bear / base / bull value | 8.05 / 26.62 / 66.67 | 6.93 / 18.20 / 43.07 |
| Odds, bear / base / bull | 35% / 50% / 15% | 27.5% / 42.5% / 30% (3 points of the bull are the big idea) |
| Weighted value | 26.13 | 21.93 |
| Weighted value with the big idea (4% before, 3% now) | 30.18 | 25.09 |
| Start buying | 26.70 to 35.60 | 20.41 to 27.21 |
| Buy more | 20.61 to 26.70 | 18.02 to 20.41 |
| Weighted return a year, 5 years / 10 years | 2% / 3% | -8% / -1% |
| Signal at $49.21 | Avoid | Avoid. Watch needs a top of $39.37, or a price of $34.02 |

Every input was written down with its reason in `data/spot_check.md` before the first new run. Where a number depends on the run, the rule was fixed there. One input changed after the run. I say which below.

| # | Objection | Verdict | What I did | Before to after |
|---|---|---|---|---|
| 1 | The base exit is four times what its own cash flows support | Right | I cannot show the growth that 4.0 times sales needs: about 31% a year for ten years after 2031 at my margin, or 18% at a 20% margin. My base grows 6%. New rule: 65% own cash flows, 35% the chance of a sale. The `ExitTest` tab shows it live | Year-5 exit, base / bull: 4.0x / 6.5x to 1.4x / 3.5x |
| 2 | The odds fit no wider record | Right in method. I do not take 25 / 60 / 15 | Each of the 41 companies goes to the case nearest its own growth, losers in. Result: 11, 17 and 12, with one that cannot be placed. The reviewer's count of fast growers was short by two (Quantenna and Adesto) | 35 / 50 / 15 to 27.5 / 42.5 / 30 |
| 3 | The bull needs over half of the world's bands and watches | Right, my error | Share by year is in the memo and the `ChipsAndPrice` tab. About 43% of the market is open to Ambiq. Its fastest gain is ten points in one year, partly stock. No rival publishes a chip share | Bull chips in 2036: 111M (54%) to 70M (34%) |
| 4 | Near-term base sales are timid | Half right | Rebuilt by customer from the Q4 rate. Without Whoop's run-down I get $197M for 2027, inside the analysts' range. Whoop takes off $11M. In 2028 it is about half of the gap. For the rest, analysts need 28% growth and my other customers grow 20% | 2027: $189M to $186M. 2028: $220M to $205M |
| 5 | Costs were cut because of the result | Right, my error | Costs now follow the sample at the same sales. The memo says what the first draft did | R&D and overhead in 2031, share of sales: base 49% to 53%, bull 43% to 51%. In 2036: 44% to 47% and 35% to 39% |
| 6 | The base ignores its own Whoop warning | Right | A stock count by year in every case. Stock falls to half a year of use by 2030 in base and bull. The run-down starts at once in the bear | Base sales to Whoop in 2028: $33M to $7.5M |
| 7 | The customer names are firmer than the memo says | Right, my error | The memo quotes the January 2026 prospectus and the "same three" line in the Q2 filing, with links. "Not Whoop" is now "close to ruled out" | Wording only |
| 8 | "One in nine grew as fast as the bull" is wrong | Right, my error | MaxLinear also did, by buying a company as large as itself. So it was two of nine. The list of nine is gone, and the sample of 41 replaces it | Wording only |
| 9 | The big idea overlaps the bull | Right, my error | All of its odds come out of the bull. It holds 90M wearable chips against the bull's 70M | 4% from all cases to 3% from the bull |
| 10 | The bear buyer pays less than that case's market price | Right, my error | The bear share price never exceeds what the buyer pays at the end of 2028. I kept the 50% odds of a sale, because not every shrinking company found a buyer | Bear price at end 2028: 18.70 to 11.66. The buyer pays 11.65 |
| 11 | The FY26 profit row is wrong | Right, my error | Adds the depreciation already reported | -0.55 to -0.35. Consensus -0.43 |
| 12 | Two insider facts are missing | Right | The memo says the November shares came from options at $12.60 and that the chief executive's 443,900 shares did not change. The dossier line is corrected | Wording only |
| 13 | Source slips | Right, my error | Whoop's band count cites the right page. "48 times sales" is now 34. MaxLinear is named as left out, with the reason | Wording only |
| 14 | The price ladder is weaker than described | Right | The memo calls $2.67 an outside estimate and reports what the analyst and the finance chief said | Base value across the ladder: 17.22 to 19.31 |

**What moved the value most.** I put each old input back alone in the final model and read the weighted value of $21.93. With the old exit multiples it is $26.72, so the new ones cost $4.79. With the old odds it is $17.99, so the new ones add $3.94. With the old bull chips it is $24.67, so the cut costs $2.74. The Whoop run-down costs $2.37. The new costs move almost nothing in total ($0.03). They take $0.50 off the base. They add $0.67 to the bull, whose sales are now much smaller.

**What I changed after seeing a result.** One input. My written list gave the bull no sale of the company, because "holders do better alone". The run showed the opposite: a sale is worth $53.52 a share in that case, and going alone $37.45. In the sample, half of the fast growers were bought within about five years. The bull now has the same 35% as the base. Bull $37.45 to $43.07, weighted $20.36 to $21.93, top of the start range $26.51 to $27.21. The signal is the same either way.

**What I found late and did not change.** MIPS was also bought, so the sample gives 39% for a sale, not 37%. I kept 35%. At 40% the start range tops out at $27.76. Samsung moved its new watches from its own chip to Qualcomm in July 2026. The memo says so. Ambiq did not win that place, so the bull stays as it is.

**What I rejected.** The odds of 25 / 60 / 15 (2): the stated rule gives more bull and slightly more bear. With them the top would be $22.73. A base exit of 3.0 times (1): even that is above what the cash flows support. With it the top would be $29.08. Base sales of $196M to $201M in 2027 (4): this fits only if Whoop keeps buying four chips for each band.

**How the odds could differ.** The slump of 2009 matters. I measure those companies from the average of 2009 and 2010. From 2009 alone the top is $27.83. From 2010 alone it is $24.52.

**Not confirmed.** The original teardown behind $2.67. Omdia's own page for Whoop's 0.7M bands. The third-quarter call, which I read only as a third-party transcript. Current energy tests of Ambiq's newest chips. Why Whoop buys so much.

**Strongest argument against my verdict, which I accept as unresolved:** sales doubled, every guide I collected was beaten, and buyers have paid far more for rivals this year than the older deals I lean on. At the 9.6 times sales paid for Silicon Labs, my base is worth about $32. My Avoid is a view that Ambiq will not earn a margin that supports such a price. Still, analysts' sales, my first-draft multiples and a 10% discount rate together are needed to reach Watch.

## Correction of 26 December 2026: what the shares sell for in 2031

Not a new review. A study of 1,864 past prices ([multiples.md](../../screen/frontier/multiples.md), section 8) gave every company one formula for the year-five sale multiple. My old ones were 65% the model's own later cash flows and 35% the chance of a sale. That counted the cash flows twice. The inputs were written before the run, in `data/processed/multiple_inputs.json`. Nothing in sales, costs, margins or odds moved.

| Per share, $ | Before | First run | Second run |
|---|---|---|---|
| Sale multiple 2031, times sales, bear / base / bull | 0.80 / 1.40 / 3.50 | 1.68 / 3.09 / 3.87 | 1.68 / 3.08 / 3.86 |
| Shares in 2031 against the 24.5M issued today | 1.25 / 1.22 / 1.16 | 1.24 / 1.30 / 1.20 | 1.24 / 1.30 / 1.20 |
| Bear / base / bull value | 6.93 / 18.20 / 43.07 | 7.49 / 21.43 / 44.22 | 7.49 / 20.97 / 44.06 |
| Weighted value, without / with the big idea | 21.93 / 25.09 | 23.82 / 26.93 | 23.58 / 26.69 |
| Start buying | 20.41 to 27.21 | 22.36 to 29.81 | 22.18 to 29.57 |
| Buy more | 18.02 to 20.41 | 19.12 to 22.36 | 18.94 to 22.18 |
| Signal at $49.21 | Avoid | Avoid. Watch at $37.27 | Avoid. Watch at $36.96 |

- **Why a second run.** The rule got one more input that day, an industry ratio. The nine peers I had named before sell at 0.99 of the formula: Himax 0.74, STMicro 0.76, NXP 0.86, Ambarella 0.97, Nordic 0.99, CEVA 1.00, Microchip 1.02, Synaptics 1.36, Silicon Labs 1.76. That takes off 0.2%, about $0.03 a share. With all fifteen chip firms in the model the ratio is 1.00. The rest of the change is a fault of my first run: base and bull sold new shares above what each case says they are worth. They now sell at the lower price.
- **Margins that feed the formula.** Gross margin counts chips, fixed cost, stock pay and depreciation. Operating margin is after all stock pay: -3% in the base, 2% in the bull. Neither is kind, so nothing counts twice.
- **Shares.** Ambiq listed in 2025, so it has no five-year record. Base and bull sell 1.8M and 1.0M extra shares from 2028 to 2030. That costs $0.09.
- **My own peers, for the test.** The nine in the memo, at 8.95 times gross profit in the base and 9.56 in the bull: 4.47 and 5.13 times sales. Bear 0.8, the cheapest takeover in my list. Top of the start range $32.46, still Avoid.
- **Bear.** Its 2031 price is 0.20 of today's. The record has 0.46 to 0.53 for the worst 25% to 30% of loss-makers with sales over $100M. The multiple is not the cause, sales are: they fall 14% a year from 2026, and the middle of my own 11 shrinking chip makers fell 9%. With half the shrinkage from 2028 the bear is worth $8.05 and the top is $29.76. I left it.
- **Chance of losing half:** about 30%, by the one sum for all companies (`shared/scripts/half.py`): 41% from my three cases, 21% from past companies of its kind. The 13% I first gave counted only the bear.
- **Price of new shares, checked again under the last rule.** Nothing to correct. No case needs money: cash never falls below $188M to 2031. All the extra shares only match the record, so they stay at the lower of the market path and the case's worth.
- **Where the rule may be wrong here.** The formula says 3.1 times sales for a base that earns nothing. My own cash flows support 0.8. Nine better earners sell for 4.5. All three give an Avoid.
