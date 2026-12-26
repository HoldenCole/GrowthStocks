# Insulet (PODD): second reader, valued blind

**Part 1 written 26 December 2026, 02:43 UTC, before I opened our memo, model, results, strict file or earlier reviews.** Price $143.90 (24 Dec 2026 close). Millions of dollars unless marked.

What I had read: research.md, accounts.csv, facts.csv, MODEL_GUIDE.md, multiples.md. One leak: multiples.md itself names PODD as a stock whose old base multiple was "below the lower quartile" and says the new lookup lifts its bull and cuts its bear. I knew the direction of the correction, not the value.

## My answer before opening the model

| | By the guide's rule, to the letter | **My own call** |
|---|---|---|
| Fair value | $167 | **$149** |
| Start-buying range | $142 to $216 | **$129 to $189** |
| Buy-more range (25% lower) | $107 to $162 | **$97 to $142** |
| Word at $143.90 | Buy more | **Start buying** (misses Buy more by $2) |

The only difference is the year-five sale multiple in base and bull. See "Why I do not take the formula whole".

## Three linked cases (2026 start: 3,306, broker mean and guide agree)

| | Bear | Base | Bull |
|---|---|---|---|
| Odds | 35% | 45% | 20% |
| Story | Four tubeless makers split pharmacy cover. US falls 3 years. Type 2 users leave. Net price down | Share slips but market grows. 2027 at the low end of guide, then a slow fade | Omnipod 6 and the no-input type 2 pump keep the lead |
| US growth 2027 to 2031 | 3, -5, -5, -2, 0% | 9.5, 8.5, 8, 7.5, 7% | 13, 13, 12, 11, 10% |
| Growth abroad | 10, 4, 2, 2, 2% | 17, 14, 12, 11, 9% | 23, 20, 17, 15, 13% |
| Sales 2031 | 3,314 | 5,200 | 6,260 |
| Growth 2031 / 2032 | 0.7% / 1.4% | 7.7% / 6.7% | 11.1% / 10.1% |
| Full-cost gross margin 2031 | 60% | 72% | 74% |
| Operating margin after stock pay 2031 | 7% | 22% | 25% |
| Tax | 20.5% | 20.5% | 20.5%, then 21% |
| Cash tied up per $1 of new sales | 0.45 | 0.45 | 0.45 |
| Buyback, five years, after about 400 in Q4 2026 | 500 | 1,350 | 1,850 |
| Net cash 2031 (starts at -770 with leases and Q4 buyback) | 256 | 1,165 | 1,156 |
| Shares 2031 (67.5M after Q4) | 72 | 67.5 | 66 |
| Formula multiple x industry 0.88 (bear also x 0.8) | 2.3 | 5.0 | 5.7 |
| **Multiple I use** | 2.3 | **4.0** | **4.4** |
| 2031 share price, mine | $109 | $329 | $434 |
| Sale value today at 10% | $68 | $204 | $270 |
| Cash-flow value today at 10% | $31 | $155 | $238 |
| Half and half | $50 | $180 | $254 |

Checks: 2030 base sales 4,829 against brokers' 4,883. Base margin is below brokers' 23.5% for 2030. The company guides to about one point a year, which would give 24%.

**Shares.** The guide wants 1.2 to 1.3 times. Insulet's own record is 1.05 times in five years (65.9M diluted in 2020, 69.5M in Q3 2026), and it is buying back. I use its record. Bear 1.07 times.

**Bear against the record.** Earner, value under 4 times sales, 35% odds: 0.66 to 0.72. Mine is 0.76. My first draft was 0.83, too kind, so I cut US sales, margin and gross margin. I stop here: sales flat for five years and margin cut by two thirds is already worse than what happened to Align.

**Industry ratio.** Named first: Dexcom 1.00, Tandem 0.44, MiniMed 0.45, Beta Bionics 1.30, embecta 0.38, Senseonics 0.89. Middle 0.67, times 0.88. Adding Align (0.46) and ResMed (1.09) gives the same middle. EV and margins: stockanalysis.com statistics pages, 24 Dec 2026. Growth: [forecast pages](https://stockanalysis.com/stocks/dxcm/forecast/) and FMP broker estimates, 26 Dec 2026.

## Why I do not take the formula whole

- Today's inputs (growth 22% then 12%, gross margin 72%, operating margin 18%) give 6.5 times. The market pays 3.27. The stock sells at **half** of the formula.
- The rule then gives 5.0 times in 2031, when growth is 7%, not 15%. So it assumes the multiple rises by half while growth halves.
- 5.0 times is 23 times operating profit at 7% growth. Today Insulet sells at 18, Dexcom at 25 (growth 10% to 12%), ResMed at 17, Align at 12.
- 4.0 times is 18 times operating profit. It is also the square root of formula times today's multiple.
- Cash flows do not use a multiple. They give $128 weighted, below the price.
- The guide allows this halfway step only for a named fact with three companies. I do not have that. It is my judgment, so I show both.

## What moves it

| Change | Value |
|---|---|
| Base and bull margin 3 points lower / higher | $139 / $158 |
| US growth 2 points a year lower / higher | $140 / $158 |
| Bear odds 40% / 30% | $141 / $159 |
| Base multiple stays at today's 3.27, bull 3.9 | $138 |
| Cash flows only | $128 |

---

# Part 2: after opening our model (26 December 2026, 02:50 UTC)

**A slip of mine in Part 1.** I took "buy more" as 25% below the whole start range. The engine's rule is: from 25% below the bottom of the start range up to that bottom. So my blind buy-more range is $97 to $129, and by the letter of the rule $107 to $142. **At $143.90 both of my blind readings say Start buying.** The values and start ranges in Part 1 are unchanged.

**Versions compared.** (a) model.py 02:25 and results.json 02:40 UTC: $166.09, $147.13 to $204.00, Buy more. (b) model.py 02:47:16 and results.json 02:47:20 UTC, with the new bear: **$159.62, $141.06 to $196.75, Start buying.** The memo was still the 02:27 one and still said Buy more.

## Final answer

| | Blind | **After seeing our evidence** | Our model (b) |
|---|---|---|---|
| Value | $149 | **$144** | $160 |
| Start buying | $129 to $189 | **$124 to $183** | $141 to $197 |
| Buy more | $97 to $129 | **$93 to $124** | $106 to $141 |
| Word | Start buying | **Start buying** | Start buying |

**How sure: 60%** that Start buying is the right word. About 10% for Buy more, 30% for Watch. The only change after looking: my odds go from 35/45/20 to 40/38/22, because our count of 18 device makers is evidence and my 35% was a guess.

**"Buy more" was wrong.** It hung on a bear that ended at 0.94 of today's price and on a buyer who pays 30% above an already full price.

## Where we differ, from our $160 to my blind $149

| Step | Effect | Who is right |
|---|---|---|
| No separate buyer at a 30% premium (14% weight) | -$14 | Me on the premium (-$8). The odds of a sale are fair |
| My odds in place of 50 / 22 / 28 | +$5 | Between. I moved half way |
| Multiples 4.0 and 4.4 in place of 4.67 and 6.05 | -$17 | Me, but it is judgment. The guide asks for theirs |
| Sales, margins, cash and tax | +$15 | Mostly me. Ours is harsh in base |

| 2031 | Bear: ours / mine | Base: ours / mine | Bull: ours / mine |
|---|---|---|---|
| Sales | 3,260 / 3,314 | 4,712 / 5,200 | 6,606 / 6,260 |
| Operating margin | 7.9% / 7% | 18.7% / 22% | 22.4% / 25% |
| Shares, millions | 84 / 72 | 69.6 / 67.5 | 68.8 / 66 |
| Multiple | 2.39 / 2.3 | 4.67 / 4.0 | 6.05 / 4.4 |
| 2031 price | $115 / $109 | $347 / $329 | $621 / $434 |
| Cash flows today | $27 / $31 | $106 / $155 | $225 / $238 |

## Errors, both directions

**Too kind**
1. **The buyer's premium.** The sale line takes the formula price and adds 30%. In base that is about 6 times sales, or over 26 times EBITDA after stock pay. Our memo says Hologic fetched 13.6. The guide's drug rule says no premium on top of full worth. The same logic holds here.
2. **The bull multiple.** 6.05 times sales is 27 times operating profit in 2031. The stock sells at 18 times today, while growing faster.
3. **The memo's "how firm" paragraph** gave $152 and $144 for a stock that keeps its own gap. That was the honest answer and should lead.

**Too harsh**
1. **Base margin.** Our 2027 base is 18.6%. The 2026 guide is about 19.1% adjusted, Q3 was 22.0% adjusted, and [management](https://stockanalysis.com/stocks/podd/transcripts/740218-wells-fargo-21st-annual-healthcare-conference/) said it can deliver "100 basis points of margin expansion". Brokers have 21% in 2027. Ours falls short of all of them.
2. **Base US price.** We cut 4% in 2027. The company's low end assumes a stable price. One of three contracts is signed, so some cut is fair, but not all of it.
3. **The bear sells stock it does not need.** It holds 2.3B of cash and still sells 458M of shares in 2031, only to reach the guide's 1.2 times. The effect is small. A reader will ask why.

## Does the formula suit Insulet?

**Partly.** Growth of 5% to 14% and margins of 12% to 22% sit well inside its data. But it says 6.5 for today and the market pays 3.3. A formula that misses by half today should not be trusted in full in 2031. Device peers explain only a small part (0.76). I would let half of the gap last. The guide has no rule for this, so change the guide for all companies or leave it and say so. Do not patch it for one stock.

## Checked at source (all match our model)

| Input | Filing or release | Ours |
|---|---|---|
| Q3 sales: US 570.4, abroad 266.2, total 842.0 | [Q3 release](https://www.sec.gov/Archives/edgar/data/0001145197/000114519726000190/podd2026-09x30ex991.htm) | Same |
| Operating income 189.8 (22.5%); adjusted 185.2 (22.0%) | Same | Same |
| Nine months: sales 2,405.4, free cash 211.7, stock pay 61.5 | Same | Same |
| 2026 guide: total 21% to 22%, US 17.5% to 18.5%, abroad 32% to 33%, margin up about 1.5 points, about 400 of buybacks in Q4 | Same | 3,311 and 400: fits |
| Cash 584.4, debt 962.2 | [10-Q](https://www.sec.gov/Archives/edgar/data/1145197/000114519726000192/podd-20260930.htm) | Same |
| Shares 69,371,043 on 27 October | Same | Same |
| Rebates owed 275.4, from 205.5 in December | Same | Same |
| Tax 20.0% for nine months | Same | Fits |

Leases (about 52) are left out on both sides. That is about $0.70 a share.

## News after our research

- 22 December: Mizuho starts at Underperform, target $110. A survey of 20 doctors sees tubeless pumps going from 47% to 61% of new pump starts by 2029, and Insulet's share from 31% to 27%. ([Yahoo Finance](https://finance.yahoo.com/markets/stocks/articles/insulet-started-underperform-mizuho-warns-154400070.html), 22 Dec.) On those numbers Insulet's starts hold flat only if all pump starts grow about 15%. That fits our base, not our bull. Twenty doctors is a tiny sample. Our file had the target, not the survey.
- 21 December: a new chief medical officer. The old one leaves after ten years. ([Yahoo Finance](https://finance.yahoo.com/healthcare/articles/insulet-crowns-medical-chief-competitors-203110978.html).) One more change in a new team.
- No SEC filing after 8 December except insider forms ([SEC list](https://data.sec.gov/submissions/CIK0001145197.json), read 26 Dec).

**Neither item changes my case.**

## Five changes I would make

Each on its own, on version (b). They overlap, so they do not add up exactly.

| # | Change | Size |
|---|---|---|
| 1 | Drop the 30% premium on the sale line, all cases | -$8 (range $127 to $201) |
| 2 | Let half of today's gap last: about 3.6 in base and 4.7 in bull | about -$20 |
| 3 | Base margin 22% in 2031, about one point more in 2027 | about +$5 |
| 4 | Base US price down 2% to 3% in 2027, not 4%, unless the contracts say so | about +$4 |
| 5 | Odds 40 / 38 / 22 | +$3 |

**The one fact that flips the word:** the February 2027 guide. If the middle of the US range is under about 5%, my bear odds go to about 65%, my value to about $100, and the word to Watch.

**What I would do:** no "Buy more". At most a small first position, and nothing is lost by waiting for February.

**Missing:** the 2027 pharmacy contracts, type 2 users who leave, and the survey's sponsor.
