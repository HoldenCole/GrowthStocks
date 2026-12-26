# Skeptic review of MOBI and what changed

A fresh reader with no stake in the model attacked it. Full text: `data/skeptic_raw.md`. They matched sales, cash, territories, guide, loan and the 2027 Medicare rate to the sources. They raised 12 objections. I checked each at source. The verdict moves from Watch to **Avoid**, by 50 cents at $18.66.

| Per share | Before, at $17.73 | After, at $18.66 |
|---|---|---|
| Odds: bear / base / bull | 35 / 42 / 23 | 40 / 26 / 34 |
| Bear / base / bull value | 1.53 / 5.84 / 24.99 | 2.21 / 3.91 / 23.37 |
| Weighted value | 8.73 | 9.85 |
| Weighted value, with my 3% odds of the big idea | 10.85 | 10.71 |
| Start buying | 9.12 to 14.31 | 8.80 to 14.53 |
| Buy more | 6.84 to 9.12 | 6.60 to 8.80 |
| Watch up to | 17.89 | 18.16 |
| Stricter test: weighted, start buying | 6.11, 7.13 to 10.66 | 8.30, 7.56 to 12.51 |
| If Medicare keeps its rate for good: weighted, start buying | 9.45, 9.74 to 15.15 | 10.15, 9.05 to 14.92 |
| Weighted return a year, 5 / 10 years | 0% / 2% | 1% / 2% |

Every input was written into `data/spot_check.md` with its reason before the run. Two follow a rule instead of a number: the odds, and the price of new shares.

| # | Objection | Verdict | What I did | Before to after |
|---|---|---|---|---|
| 1 | At $18.66 the first draft is Avoid | Right | Latest price. The memo opens with Avoid | Watch to Avoid |
| 2 | The bull odds are asserted, and the bull grows faster than the winners I count | Right | One rule places all 31 companies by five-year sales against my cases. The missing company, Co-Diagnostics, is in. No cut for insurers, because I checked only one winner for it | 35/42/23 to 40/26/34. The reader's version gave 33/35/32, with faster bull and slower base cases |
| 3 | The big idea holds up Watch | Right, my error | Margin 20% (Dexcom, 2025). Sales of $1.5B, so the implants fit the pool. Odds 3%: Dexcom alone, 1 of 31. Inspire is out | Worth $246 to $120 a share in 2036. Implants needed: 177,000 to 138,000 |
| 4 | The bear sells too late | Right | Sale at the end of 2027, a month after the final 2028 rate | On its own $1.11 to $2.21 |
| 5 | The 2029 Medicare cut is not certain | Right | A chance each year from 2028: 35% bear, 15% base, 5% bull. Seven sourced yearly reviews brought one cut | Base chance by 2031: 100% to 48% |
| 6 | Sell triggers fire in my own base case | Right, my error | Rewritten and checked against the new base. Lowest cash is 14 months of burn. The Medicare trigger is a July 2027 proposal | 8.7 months under a trigger of nine, to 14 |
| 7 | New shares are sold too dear | Right | Sold at each case's own worth | Base sale in 2027: $16.31 to $4.65. Base value: 5.85 to 3.91 |
| 8 | Buyer prices leave out the losers | Right | Nevro at 0.6x is in all three multiples. Sale odds stated: 11 of 31 | 1.0x / 3.8x / 6.5x to 0.6x / 3.4x / 6.5x |
| 9 | Territory pace leaves out a quarter | Right, my error | Q2 2025 is in the table | "None" to 8% in five quarters |
| 10 | The Inspire comparison is not like for like | Right, my error | Full year over year-end territories for both | $1.6M to $1.23M, against $1.10M |
| 11 | The stricter test separates things that move together | Right | Patients and insurers are one group | See the first table |
| 12 | Patent extension and the 90-day CVRx rate are missing | Right | Both are in. The patent office lists the request, but not among granted ones (8 September 2026) | No value change |

**What moved the value most.** Each step alone, from the final model back to the first draft. The odds: 7.79 to 9.85. The price of new shares: 10.25 to 9.85. The year of the bear sale: 9.40 to 9.85. The big idea does not touch the weighted value, but it takes the top of the start range from 15.75 to 14.53.

**Which old inputs would give Watch today.** Three, each put back alone: the old price of new shares (top 15.03), the old Medicare path (15.28, because the old bull also had rising rates), and the old big idea (15.75).

**What I did in the first draft and did not disclose.** After I saw "Watch by 16 cents", I cut the big idea's margin from 28% to 24% and the bull's margin from 22% to 20%. The first cut alone gave a range of 8.78 to 13.97, which was Avoid. The second alone gave 9.06 to 14.25, still Watch. I then restored both and kept Watch. I should have said so. Both are now 20%, the only figure I can source.

**What I changed after seeing the result this time.** No input. I corrected one written reason: the Medicare record is seven reviews with one cut, not eight with none. The 15% stands, since one in seven is 14%. At 25% the weighted value would be 9.80.

**What I rejected.** Parts of three points. In (5), that the rate simply stays: Mobia's own prospectus says such groups normally last two to three years. In (8), a base multiple of 2.8x: the middle of 15 companies with the loser included is 3.4x. In (2), the 33/35/32 split: I use what the rule gives with my new cases.

**No `event.json`.** I looked for a dated event that could lift the start range to $18.66. Cigna's review in December 2027 gets the top to 15.01. Every private plan approving 80% gets it to 16.49. Medicare keeping its rate gets it to 14.92.

**Not confirmed.** The $35,072 lower rate: the public rule text names the group, not the rate, and I did not open the licensed file. The hospital's cost without the device. Barostim's group in 2027. Whether the patent extension was granted. My bear prices staff shares a little too low, which costs it about $0.12.

**Strongest argument against my verdict, which I accept as unresolved:** the company can sell shares at today's price, not at my value. If it sold $100M at $18.66 in 2027, the base case would be worth $5.10, the start range would top out at $14.96, and the signal would be Watch by four cents. My Avoid rests on the view that the price will not hold until then.

## 26 December 2026: sale multiples by one rule

The figures above are from the build of 25 December. The rule is in `shared/MODEL_GUIDE.md`. The inputs are in `data/processed/multiple_inputs.json`, written before the run. The ExitMultiple tab works them out live.

| EV / sales | Bear sale, end 2027 | Bear 2031, no weight | Base 2031 | Bull 2031 |
|---|---|---|---|---|
| Before | 0.6 | 0.6 | 3.4 | 6.5 |
| Formula alone | 1.60 | 1.85 | 4.93 | 5.54 |
| With the industry ratio (0.84, so 0.94 times) | 1.50 | 1.74 | 4.65 | 5.22 |

| Per share, at $18.66 | Bear | Base | Bull | Weighted | Start buying | Buy more | Watch up to | Word |
|---|---|---|---|---|---|---|---|---|
| Before. Also the test with my own peer multiples | $2.21 | $3.91 | $23.37 | $9.85 | $8.80 to $14.53 | $6.60 to $8.80 | $18.16 | Avoid |
| Without the industry ratio | $3.77 | $7.34 | $19.72 | $10.12 | $9.14 to $14.59 | $6.86 to $9.14 | $18.24 | Avoid |
| Now | $3.62 | $6.72 | $18.51 | $9.49 | $8.66 to $13.70 | $6.50 to $8.66 | $17.12 | Avoid |
| Now, bear sale kept at the Nevro price of 0.6 | $2.40 | $6.72 | $18.51 | $9.00 | $8.19 to $13.23 | $6.14 to $8.19 | $16.54 | Avoid |

- **Stricter test:** weighted $8.31, start buying $7.68 to $12.23, Avoid. It was $8.30 and $7.56 to $12.51.
- **Margins.** The base and bull still lose money in 2031 after stock pay, so the formula counts their margin as zero. No margin is counted twice. Gross margin is held at 70%, well under the reported 83%.
- **Bear.** I read its sale at the end of 2027 as the sale of a going business, not a wind-up. So the rule applies. That raises the bear by $1.22.
- **Peers.** The fourteen are all the names in the Comps tab. They run from 0.06 (CVRx) to 2.98 (Glaukos). I had seen rough ratios before I fixed the list, so I took them all.
- **Shares.** The base count grows 1.8 times in five years and the bull 1.4 times. The same dollars are raised as before. New shares follow the case's own worth, so a higher base value means fewer of them.
- **Bear against the record.** The sale pays about 0.2 of today's price. The worst two fifths of past small loss-makers kept 0.31. The gap is smaller than before.
- **Chance of losing half: about 50%.** From `shared/scripts/half.py`: 50% from my three cases, 52% from past companies of this kind.
- **Price of new shares, checked later the same day.** The guide now lets shares that fund a need sell on the market path, from today's price toward the case's 2031 price, less the usual discount. My sales of $190M (base) and $150M (bull) are of that kind. I held them to the case's own worth. With a 12% discount the base rises to $7.79, the bull falls to $18.17 and the weighted value goes from $9.49 to $9.65, up 1.7%. The start range would be $8.79 to $13.93, still Avoid. That is under the 2% line, so the model stays as it is.
- **It is close to that line.** The 12% is the middle of two sales in 2026, fees included: [nLIGHT](https://www.sec.gov/Archives/edgar/data/1124796/000162828026005454/a424b5finalsupp022026.htm) netted 16% less than its last price, [Twist](https://www.sec.gov/Archives/edgar/data/1581280/000110465926091202/tm2622018-3_424b5.htm) about 8%. At 16% the move is 0.9%, at 8% it is 2.4%. The word is Avoid in all three.
