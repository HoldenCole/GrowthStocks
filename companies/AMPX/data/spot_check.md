# AMPX: inputs with reasons, checks against filings, and later changes

## Part 1. How I count similar companies. Written before any company was counted and before any value was seen, 25 December 2026

**The question.** Of electrical and aircraft hardware makers that were about this size and growing this fast, how many ended five years later nearest my bear, base or bull case?

**Who is on the list (the starting rule).** Every company in the SEC's tagged data (data.sec.gov, XBRL frames) that
1. has one of these SEC industry codes: 3600, 3612, 3613, 3620, 3621, 3690 (electrical equipment; 3690 is Amprius's own code and holds the battery makers), 3691, 3692 (batteries), 3720, 3721, 3724, 3728 (aircraft and parts);
2. had yearly sales of $50M to $300M (Amprius: $127M over the last twelve months);
3. had grown sales by at least 40% in that year (Amprius: 99% in 2026 on my numbers). I set it well under Amprius's own pace to get enough names;
4. did so in a year from 2010 to 2020, so that five later years can be seen. Each company counts once, in the first year it passes.

**Losers stay in.** A company with no accounts five years later is looked up in its SEC filing list: bankruptcy notice, takeover papers, or neither.

**Where each one goes.** My cases have 2031 sales of about 0.8, 2.8 and 5.2 times 2026 sales, and margins of profit before interest, tax, depreciation and stock pay (EBITDA) of about zero, 10% and 17%. The borders are the geometric middles for sales and the plain middle for margin.
- **Bull:** sales at least 3.8 times the start, and an EBITDA margin of at least 13%.
- **Bear:** sales below 1.5 times the start; or EBITDA below zero in year five; or bankrupt; or off the exchange with no accounts.
- **Base:** everything between.
- **Taken over before year five:** the same borders turned into yearly growth (8% and 31% a year), on the last yearly accounts. A takeover inside one year goes to base, unless the company lost money, which is bear.

**The rule for the odds.** The shares of the list, rounded to a whole percent, become the case odds. No adjustment for taste.

**Tests of the line.** I repeat the count with growth of 25% and of 60%, with sales of $75M to $200M and $30M to $500M, with battery code 3690 alone, with a softer sales border for the bull (3.0 times), and with a border on profit alone. All are shown. None is used to set the odds.

**Known battery makers the rule misses.** Makers that file no tagged US accounts, or passed before 2010, are listed beside the count and not used.

**The rule for the big idea, also written before counting.** Long-flying drones, electric aircraft and robots together. The company's hired firm sizes five target markets at $35B in 2035. A tenth of that is $3.5B, or 24 times my 2026 sales, and well above my bull. For the starts from 2010 to 2015 I count how many reached 24 times in ten years. That share becomes its odds, taken out of the bull's. If none did, I have no source for its odds and I leave it out of the value.

## Part 1b. What the count gave, and two choices made after it but before any value

**Main list: 14 companies. 10 bear, 4 base, 0 bull.** Names, years and figures are in `processed/similar_companies.csv` and on the Similar tab. All ten that grew 60% or more in their first year ended in the bear group.

| Test of the line | Bear | Base | Bull |
|---|---|---|---|
| The rule as written | 10 | 4 | 0 |
| Growth at least 25% | 14 | 4 | 0 |
| Growth at least 60% | 10 | 0 | 0 |
| Sales $75M to $200M | 5 | 1 | 0 |
| Sales $30M to $500M | 15 | 4 | 0 |
| Sales $30M to $500M and growth at least 25% | 20 | 6 | 0 |
| Battery code 3690 alone | 4 | 3 | 0 |
| Bull border at 3.0 times | 10 | 4 | 0 |
| All hardware makers, codes 3400 to 3899, without medical | 111 | 41 | 5 |

1. **Odds: 65%, 29% and 6%.** The raw shares are 71%, 29% and 0%. Fourteen names cannot prove that the bull never happens. So I add one company to each case, the standard repair for a zero in a short list: 11, 5 and 1 of 17. This breaks my own line "no adjustment for taste". It raises the value, not lowers it. The wide list of 157 makers gives 71%, 26% and 3%, so 6% for the bull is on the kind side. The WhatIf tab shows both raw counts.
2. **The bull case is lifted to the company's own plan, about a year late.** Before the count I planned 5.2 times 2026 sales by 2031. That is the brokers' average, not "management delivers". The five bulls on the wide list grew 4.8 to 10.7 times. So the bull now reaches about 5.7 times, with an EBITDA margin of about 19%.

**The big idea.** None of the main list grew 24 times in ten years. On the wide list one of 121 did: Tesla. So its odds are 0% and it stays out of the value.

**Known battery makers the rule misses:** Valence (sales of $46M, bankrupt 2012), Northvolt, Powin, Natron and Morrow (private, all failed 2024 to 2026), Enovix, SES AI and Eos (passed after 2020; shares down 82% to 86% in the last year). Only the last three and the four failures are from the dossier; Valence is from SEC data.

## Part 2. Inputs and reasons, written before the first run of the model

| Input | Bear | Base | Bull | Reason |
|---|---|---|---|---|
| Starting price, $ per kWh | | US 600, rest of Europe 520, Ukraine 480, Asia 380 | | Judgment. Average about $490. The company gives $350 as a long-run floor for cells, $600 to $1,300 for packs, and about $700 for its US line. Volume = known sales divided by price, so sales do not move when the price guess does |
| Yearly loss of the price premium over ordinary cells | 8%, then 15% down to 6% | 5%, then 8% to 5% | 2%, then 5% to 3% | Rivals match the cell. SES AI and Enovix triple and double their lines by mid-2027. Ordinary cells: $150, falling 2% a year |
| US volume growth 2027, 2028 | 40%, 5% | 90%, 60% | 125%, 105% | The finance chief hopes to double the US. Ban on Chinese parts from 2028 |
| Rest of Europe volume growth 2027, 2028 | 25%, 2% | 48%, 38% | 68%, 60% | 143% growth outside Ukraine in Q3 2026, all regions |
| Ukraine-based volume, if the war goes on | flat | +5%, then +3% | +10%, then +8% to 4% | Q3 2026 was 8.7, against a peak of 11.3 in Q4 2025 |
| Lasting ceasefire before the year starts | 4%, 36%, 53% ... | 2%, 20%, 33% ... | 1%, 12%, 20% ... | Averages to 3%, 30%, 45%, 55%, 62%, 67%, 71%, 74%, 76%, 78%, the odds used for AIRO |
| A ceasefire: Ukraine sales kept | 25% | 35% | 45% | AeroVironment lost 45% with no ceasefire at all |
| Same: other European sales lost | 20% | 20% | 12% | About 40% of them end in Ukraine (my guess), half of that goes |
| Same: price of every cell | -10% | -8% | -5% | Scarcity ends |
| Cell cost, $ per kWh | 303 | 291 | 276 | 27% gross margin, less 11% freight and about 2% fixed cost, leaves about 60% of $490 |
| Share of each price cut passed to makers | 77% | 76% | 85% | Berzelius and four Chinese makers live on the volume, but their own margins are thin |
| Extra cost of rule-clean cells in the US by 2031 | 30% | 25% | 20% | North American packs cost $145 per kWh against $117, 24% more |
| Freight, share of sales | 11% to 8% | 10.5% to 6.5% | 9.5% to 5% | 11% in Q3. Sea freight may save 5 points |
| Cash operating cost 2027, 2031, $M | 52, 20 | 55, 68 | 57, 124 | Q3 ran at 12.6 a quarter before stock pay |
| Planned share sale 2027, $M | 50 | 50 | 50 | A new shelf was filed in October 2026. The board does not know which case it is in |
| Discount rate | 12% | 12% | 12% | 5.0% Treasury plus 7 points: losses, one product, supply from China, but no debt and a clean audit |
| Sales multiple 2031 | 0.6x | 1.7x | 3.0x | Middle of six battery makers in trouble; middle of 17 listed battery and drone-parts names, losers in, and the EnerSys price for Ultralife; middle of AeroVironment, Kratos, Leonardo DRS and American Superconductor |
| Sales multiple 2036 | 0.6x | 1.3x | 2.0x | Growth has faded. EnerSys trades at 1.4x |
| Company sold at the end of 2028 | 25% at 0.8x | 15% at 1.7x | 5% at 3.5x | 2 of 14 on the main list were bought. EnerSys pays 1.7x for Ultralife |

**One share price path per case.** In 2027 new shares are sold at the middle between today's price and the case's own value, because the board can sell soon and does not yet know the case. After that they sell at the case's own value.

## Part 3. What I changed after the first run

The first run gave a weighted value of $1.13, a top of $1.39 and the word Avoid. The word never moved.

| Change | Why | Effect on weighted value |
|---|---|---|
| Share price path solved so that new shares sell at prices the case supports | The first run used guesses | +$0.07 |
| Odds of a sale in the bear raised from 25% to 50%, and depreciation in Q4 2026 set to a yearly rate (the engine cuts it to the quarter itself) | In the bear the company holds about $79M of cash at the end of 2028, with falling sales. A sale is worth more than carrying on, so a board would look for a buyer. The other change is an entry error of mine | +$0.09 |
| Big idea: margin 15% instead of 12% | It was below my own bull margin, which made no sense. Its odds are zero | none |

**The memo's typed numbers.** Bull odds of 66% and 86% share the rest between bear and base at 65 to 29. The other lines come from `processed/reruns.json`.

Before the first run the bull was lifted from 5.2 to about 5.7 times (part 1b).

**Second calculation.** I worked out sales, volume, price and gross margin in a separate Python script before the workbook existed. It gave base case sales of $378M in 2031 and $521M in 2036, with a cash gross margin of 26.8% and 26.6%. The workbook gives the same to within $1M and 0.1 points. By hand for the base case: 1.7 times $378M, plus $121M of cash and $13M of grants, is $776M. Over 179.3M shares that is $4.33 in 2031, or $2.45 today at 12%. The Valuation tab shows the same.

## Part 4. Ten inputs against the filings

SEC data file `shared/data/raw/facts_AMPX.json`. 10-Q of 12 November 2026 is accession 0001899287-26-000071; the 10-K for 2025 is 0001899287-26-000015.

| Input | In the model | In the filing | Source |
|---|---|---|---|
| Sales, Q3 2026 | 39.145 | 39.145 | 10-Q, Revenues |
| Sales, nine months of 2026 | 101.713 | 101.713 | 10-Q, Revenues |
| Sales, 2025 | 73.011 | 73.011 | 10-K, Revenues |
| Cost of sales, Q3 2026 | 28.630 | 28.630 | 10-Q, CostOfRevenue |
| Research, Q3 2026 | 6.407 | 6.407 | 10-Q |
| Selling and administration, Q3 2026 | 8.834 | 8.834 | 10-Q |
| Cash with restricted cash, 30 Sep 2026 | 61.841 | 60.685 + 1.156 = 61.841 | 10-Q |
| Receivables, 30 Sep 2026 | 45.859 | 45.859 | 10-Q |
| Inventory, 30 Sep 2026 | 15.890 | 15.890 | 10-Q |
| Orders in hand, 30 Sep 2026 and 2025 | 46.0 and 53.3 | 46.0 and 53.3 | 10-Qs, remaining performance obligation |
| Shares, 6 Nov 2026 | 146,643,613 | 146,643,613 | 10-Q cover |

**Not reported and filled in by me.** Regions for Q4 2024: the US is the year less nine months ($8.216M less $5.766M). The rest is split like the year. For 2023 the filing gives only the US and the rest of the world, and I show the rest under Europe. Weighted shares of each fourth quarter are four times the year less the other three. Region figures are published rounded; the rounding sits in the rest of Europe.

**History.** Sales use the tag Revenues. The standard script picks the narrower contract-revenue tag for this company, which misses grant and other revenue ($71.9M instead of $73.0M in 2025).

## Part 5. The review: every input settled before the second model was run, 25 December 2026

Written after reading `skeptic_raw.md` and before any new value was seen. I looked at volumes, prices and margins outside the workbook while setting these, never at a value. Then one run.

**The new rule for the odds.** Growth sets the case. Sales 3.8 times or more after five years: bull. From 1.5 to 3.8 times: base. Below 1.5 times, bankrupt, or gone without accounts: bear. A company whose EBITDA is below zero drops one case. Takeovers: the same borders as yearly growth. No company is added by hand. The odds are the shares of the main list.

| Test | Main list of 14 | Wide list of 157 | Wide list, share |
|---|---|---|---|
| **The rule as written** | **9, 4, 1** | 104, 41, 12 | 66%, 26%, 8% |
| EBITDA must be 5% or more | 9, 4, 1 | 107, 41, 9 | 68%, 26%, 6% |
| Sales growth alone, profit ignored | 8, 4, 2 | 93, 46, 18 | 59%, 29%, 11% |
| Bull from 3.0 times | 8, 5, 1 | 103, 35, 19 | 66%, 22%, 12% |
| Bull from 5.0 times | 10, 4, 0 | 107, 42, 8 | 68%, 27%, 5% |
| Bear below 1.2 times | 9, 4, 1 | 90, 55, 12 | 57%, 35%, 8% |
| Bear below 2.0 times | 10, 3, 1 | 117, 28, 12 | 75%, 18%, 8% |
| Only those that grew 60% or more at the start | 9, 1, 0 | 72, 21, 10 of 103 | 70%, 20%, 10% |

Tesla, Everpure (Pure Storage), Mandiant (FireEye) and Microvast now count as bulls, CBAK as base. Plug stays a bear: sales grew 3.6 times and it lost money. Its buyers did well all the same, so the rule is harsh on Plug. The outside check in the memo shows that.

| Input | Before | Now | Reason and source |
|---|---|---|---|
| Odds | 65 / 29 / 6 | **64 / 29 / 7** | The rule above, main list, nothing added |
| Extra cost of clean US cells | 30% / 25% / 20% by 2030 | **12% in every case** | The old figure was a price gap. A cost model from Stanford's business school (updated 2 February 2026, same chemistry everywhere) gives $101 per kWh in China, $109 in Korea and $118 in the US: 8% and 17% more. Half Korean and half American supply gives 12%. A gap in cost between countries does not depend on my case. No price rise is added, so the US price loses its premium like the others |
| Price cut on every cell after a ceasefire | 10% / 8% / 5% | **0** | I could not show that it is not already in the yearly loss of the premium. Ukraine and other European volume still fall |
| Share of a price cut that makers absorb | 77% / 76% / 85% | **77% in every case** | Nothing shows that a larger Amprius gets better terms. Needed because the lower cost above would otherwise push the bull margin past what any battery maker but Energizer earns |
| Freight, share of sales | to 8% / 6.5% / 5%, then flat | same in 2027, then **9.5% / 8% / 6%** by 2036 | Freight is paid by weight. When the price per kWh falls, its share of sales rises. Energy per kilo improves about 1% a year and takes part of that back |
| Base gross margin that follows | 27% in 2031 | **about 30%** | 27% in Q3, plus about 4 points of freight, less about 1 point of price and clean supply. Markers: guide 28% for 2026, EnerSys 30%, Ultralife 26%. Enovix reported 30.1% in Q3 2026 (checked in its release) but 22.3% for nine months. The bull ends near 34%: product range up to the high 30s, Q4 guide near 35%, Energizer 38% |
| Sales multiple 2031 | 0.6 / 1.7 / 3.0 | **19 times EBITDA after stock pay, turned into a sales multiple; 0.6 in the bear** | The middle of seven profitable names: EnerSys 8.3, Energizer 10.2, Ultralife 18.8, Leonardo DRS 19.2, AeroVironment 31.4, American Superconductor 40.8, Kratos 57.5. Also about what EnerSys pays for Ultralife ($320M over $16.5M). So the multiple follows from the margin of the case. The bear earns about nothing, so it keeps the middle of the six makers in trouble |
| Operating margin after year 10, base | 7% | **9%** (changed to 10% after the run, see part 6) | It must not fall below the last year of the case, which now ends higher. Middle between Ultralife (6%) and EnerSys (14%) is 10% |
| Receivables | falling to 28% / 26% / 25% of sales | **108 days of sales in every case** | 112, 109 and 107 days in the last three quarters, 84 to 93 before that. Nothing shows customers paying faster. The share of yearly sales still falls as growth slows: 33% in 2027 and 31% in 2031 in the base. A flat 36% would mean ever slower payers |
| Company sold at the end of 2028, bear | 50% | **22%** | 34 of 157 on the wide list were bought within five years. No source supports one in two. Base 15% (2 of 14) and bull 5% stay |
| Grant cash of $13M in that sale | left out | **counted** | The other two methods count it |
| Base volumes, erosion, operating cost, discount rate, share sale, awards, big idea | | **unchanged** | See `review.md` |

**The March guide.** The first guide for 2026 was $125M and the year will end near $145M, 14% lower. On that habit my cases would first guide about 14% under their 2027 sales. Hurdle: $200M. With a spread of 15% around that, the chances are about 1% in the bear, 15% in the base and 60% in the bull. One year of habit is thin.

## Part 6. The second run, and what I touched after it

**Effects, one step at a time** (`sensitivity.py`, share price path solved at each step):

| Step | Weighted value after | Effect |
|---|---|---|
| First draft | 1.29 | |
| Grant cash of $13M counted in a sale | 1.31 | +0.02 |
| Odds 64 / 29 / 7 | 1.38 | +0.07 |
| Bear sold at 22%, not 50% | 1.27 | -0.11 |
| Sales multiples follow the margin | 1.30 | +0.03 |
| Operating margin after year 10 of the base, 7% to 10% | 1.33 | +0.03 |
| Receivables held at 108 days | 1.29 | -0.04 |
| Freight share creeps up | 1.26 | -0.03 |
| Makers absorb 77% in every case | 1.26 | 0.00 |
| No price cut at a ceasefire | 1.33 | +0.07 |
| Clean US cells cost 12% more | 1.47 | +0.14 |

**After I had seen a value.** Three builds came before the last one.
1. The exit rule of part 5 was missing in the first build, because my edit of `path.py` had stopped half way. The value then was 1.43. With the rule as written: 1.46.
2. I had written 9% for the operating margin after year 10 of the base, with the reason that it must not fall below the last year of the case and that the middle of the peers is 10%. The last year came out at 10.1%, so 9% broke my own reason. It is now 10%. Effect +0.01.

**The memo's typed numbers** come from `processed/reruns.json` (rows, walk, guide). Bull odds of 62% and 81% share the rest between bear and base at 64 to 29.

**The outside check.** The reviewer looked up what the 14 were worth five years later, over sales at the start. I rechecked the three largest with FMP: Plug $1,124M over $64.2M is 17.5; Microvast $1,189M over $107.5M is 11.1; Hollysys $829M over $262.8M is 3.2. All agree. Average 2.8, or 1.7 without Plug. For Amprius: 2.8 times $145M is $406M, plus about $125M of cash and claims in 2031, over about 188M shares, discounted five years at 12%, is $1.60. At 1.7 times it is about $1.10. My cases, at their odds, give 3.0 times.
