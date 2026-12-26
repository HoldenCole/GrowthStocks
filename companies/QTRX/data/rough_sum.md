# Quanterix (QTRX): rough sum

26 December 2026. Price $2.57 (24 December close). Dollars in millions, shares in millions. Sales, margins and odds for 2031 are my judgments. Inputs were written to `processed/rough_inputs.json` before the first run. Run again with `python3 processed/rough_sum.py` and `processed/rough_extras.py`. Full output: `processed/rough_output.txt`.

## Answer

- **Wait for the Q4 report and the 2027 guide, expected about 1 March 2027. Do not build the full model yet.**
- Worth today: **bad case $0.94 (42%), middle $3.11 (42%), good $7.76 (16%). Weighted: $2.95.**
- **Start-buying range $2.13 to $3.38.** Buy-more range $1.60 to $2.53.
- **The price is inside the start range.** By the letter of the guide the word is Start buying. I would still wait, for one reason: the answer rests on one number, the sales multiple in 2031, and the evidence for it is split. At a common multiple below 2.0 times sales the stock is not cheap.

## The gap between the two ranges, settled

The quick sum gave $3.77 to $5.09 with the formula's multiples and $0.76 to $1.16 at today's 0.65 times sales. **Neither is right.**

**Why the high range is too high.**
1. The formula was fitted on US companies that survived. This one has lost about a third of its like-for-like sales in two years, burns cash and has no lasting chief executive.
2. The guide itself says the formula runs high when a margin under 5% meets growth under 5%. That is my middle case.
3. Harvard Bioscience is the test. It is a small tool maker with a 57% gross margin, a 1.4% operating margin and 5% growth in nine months of 2026. The formula says 3.1 times sales. It [sells at 0.88](https://stockanalysis.com/stocks/hbio/statistics/). So a return to slow growth alone does not earn 2 to 3 times.
4. The middle case's sales were also a bit high: $180M. I use $165M.

**Why the low range is too low.**
1. It holds today's multiple for five years in every case, even one where sales double and profits arrive.
2. Buyers have paid more for like companies in trouble: 1.5 times for PhenomeX, 1.85 for Akoya, 2.3 for NanoString out of bankruptcy, 4.2 for SomaLogic (`processed/deals.csv`).
3. Today's low multiple prices in the cash burn. My sum already takes that burn off, so using the low multiple as well counts it twice.

**What I use.** The guide allows a company's own kind to be used when three or more named, sourced companies back it. The kind here: small lab-machine makers, at or near a loss, with little scale. The five are Harvard Bioscience 0.88, PhenomeX 1.50, Akoya 1.85, NanoString 2.34 and SomaLogic 4.20. Middle: 1.85. The multiple in each case is the square root of 1.85 times the formula. The industry ratio is then left out, as the guide says.

**Weak spots in that choice.** I had seen these five ratios before I made it. Four of the five are prices paid for control, which run higher than market prices. Akoya's falls to about 1.7 net of its cash, with its leases counted. That would lower my multiples by about 4%.

## The three cases, step by step

| | Bad | Middle | Good |
|---|---|---|---|
| Odds | 42% | 42% | 16% |
| Consumables 2031 | 62 | 91 | 145 |
| Machines | 9 | 18 | 35 |
| Lab work | 9 | 20 | 35 |
| Warranties and other service | 22 | 28 | 35 |
| Tests and licenses | 3 | 8 | 40 |
| **Sales 2031** (2026: about 144) | **105** | **165** | **290** |
| Growth in 2031 / 2032 | -4% / -3% | 4% / 4% | 15% / 13% |
| Gross margin | 42% | 47% | 55% |
| Operating margin | -10% | 1% | 12% |
| Formula multiple | 1.99 | 2.60 | 4.49 |
| Multiple used | 1.54 (0.8 times 1.92) | 2.19 | 2.88 |
| Business value 2031 | 161 | 362 | 836 |
| Cash now | 80.7 | 80.7 | 80.7 |
| Cash used to end 2031 | -120 | -63 | -29 |
| New money raised | +65 | +40 | +50 |
| Cash 2031 | 25.7 | 57.7 | 101.7 |
| Leases 2031 | -20 | -20 | -20 |
| **Worth of the shares 2031** | **167** | **400** | **917** |
| Shares now, with units | 51.9 | 51.9 | 51.9 |
| Sold for new money | 36.7 | 14.5 | 12.2 |
| Stock pay | 21.1 | 13.3 | 9.3 |
| **Shares 2031** | **109.7** | **79.7** | **73.4** |
| **Price 2031** | **$1.52** | **$5.02** | **$12.49** |
| **Worth today at 10% a year** | **$0.94** | **$3.11** | **$7.76** |

**The stories.**
- **Bad.** Drug and university work keeps leaving. Rivals take the Alzheimer's test and the lab benches. Money is raised twice at low prices.
- **Middle.** The fall ends in 2027. About 1,220 Simoa machines buy about $52,000 a year each. Yearly spending falls by about $65M from the Q3 2026 pace, a hard cut. The test stays small.
- **Good.** Clearance, Medicare cover and the hospital version of the machine all work. Tests and licenses bring $40M. At $484 to $897 a test that is 45,000 to 83,000 tests a year.

**Steps worth checking.**
- New shares sell at 10% below a straight line from $2.57 to each case's own 2031 price. In the bad case $40M is raised in 2028 and $25M in 2030. In the others the raise comes in 2027. The 10% is my assumption.
- Without new money, cash in the bad case would fall below zero ($39M short). In the middle case it bottoms at $14M, too little to run on.
- Stock pay is $14M a year in the middle case, less about $18M for units already counted. That avoids counting them twice.
- The share count grows 1.5 times in the middle case. Past companies grew 1.3 times.

**Why these odds.** In my count of 25 cheap, shrinking, loss-making US companies, 48% lost half or more in five years and 20% tripled (`processed/cheap_shrinking_count.csv`). Only one of the 15 companies was a true lab tool maker, and it gave one gain and one heavy loss. I put the bad case just under the 48%, and the good case under the 20%, because rivals here are stronger. The record of larger loss-makers says the worst third end at 0.54 to 0.59 of the start. My bad case ends at 0.59.

## The range

| | Value |
|---|---|
| Fair value (weighted) | $2.95 |
| Bottom: multiples at 0.75 times mine | $2.13 |
| Multiples at 1.5 times mine | $4.69 |
| Price that still returns 7% a year ($4.74 in 2031) | $3.38 |
| **Start-buying range** | **$2.13 to $3.38** |
| Buy more, 25% lower | $1.60 to $2.53 |

**Tests**

| If instead | Fair value | Range |
|---|---|---|
| Formula with the industry ratio (1.12, six peers) | $4.22 | $3.04 to $4.84 |
| Middle case at 0.7 of the formula | $2.71 | |
| Discount rate of 12% | $2.69 | |
| 1.5 times sales in every case | $1.86 | |
| Harvard Bioscience's 0.88 in every case | $1.06 | $0.79 to $1.21 |
| Today's 0.51 in every case | $0.63 | $0.49 to $0.72 |

The industry ratio is shaky: the six peers run from 0.06 to 3.64 times the formula. **One multiple of 2.0 for all three cases gives today's price.** The price needs only 9% odds of the good case on my multiples, but at 0.88 times sales no odds are enough.

**Not counted: a sale.** At 1.5 to 1.85 times this year's sales a buyer would pay about $5 to $6 a share. Each 10 points of odds of such a sale soon would add about $0.25. No sale process is announced, so I leave it out.

## What the next dated event would do

**Q4 report and 2027 guide, about 1 March 2027** (vendor date, not confirmed).

| | What it would show | Odds bad / middle / good | Fair value | Start range |
|---|---|---|---|---|
| Now | | 42 / 42 / 16 | $2.95 | $2.13 to $3.38 |
| Good report | 2027 sales guide of $150M or more, year-end cash of $70M or more, 2027 break-even kept with a cost plan | 30 / 47 / 23 | $3.53 | $2.56 to $4.05 |
| Bad report | Guide under $140M, or break-even moved again, or a share sale | 60 / 33 / 7 | $2.14 | $1.54 to $2.45 |

At $2.57 the stock would sit at the bottom of the range after a good report and above the top after a bad one. **That one report decides it.** The move in odds is my judgment.

**FDA decision on LucentAD, any day.** Clearance: about $3.04, range $2.20 to $3.49. Refusal or a long delay: about $2.67, range $1.93 to $3.07. It matters less than it sounds. Four rival tests are already cleared and the paid market is small.

## Is a full model worth building now?

**Wait.** A full model would add detail but not settle the two things that matter: whether 2027 sales stop falling, and whether cash use drops enough to avoid a big share sale near this price. Both should be in one report about nine weeks away. The cost of waiting is real: a bid or an FDA clearance could lift the price first.

Build it after the report if the guide is $150M or more and break-even in 2027 still stands with a named cost plan. Drop it if the guide is under $140M or new shares are sold below $2.50.
