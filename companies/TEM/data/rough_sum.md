# Tempus AI (TEM): rough sum

26 December 2026. Price $66.57 (24 December close). Facts and links are in [research.md](research.md). The sum runs from [rough_sum.py](processed/rough_sum.py) and the tests from [rough_sum_tests.py](processed/rough_sum_tests.py). I wrote the inputs down before the first run and kept them. **The odds, growth paths and margins are my judgment.**

## Answer

**Do not build a full model now. Wait for one dated thing: the yearly report and 2027 forecast in late February 2027** (last year it came on 24 February).

| | |
|---|---|
| Fair value today | **$45.74** |
| Start-buying range | **$34.23 to $52.52** |
| Buy-more range (25% lower) | $25.67 to $39.39 |
| Price against the top | **27% above** |
| Word under the guide | **Watch, only just** |

**Why wait.** The accounts we have are out of date. On 1 December Tempus paid about $600M in cash, issued about 14M shares and took a $500M loan. The exact share count, the joint cash burn and the first forecast with Personalis all come in that report. A model built today would need new opening accounts in two months.

**Why only just Watch.** The price is a little past the guide's 25% line. One dated event can still lift the range to it: the FDA decision on the xF blood test, hoped for in the second half of 2027. With approval and a $7,500 price, the top reaches $67.45. That is a margin of 1%. With a $5,000 price it does not get there. **If you do not count that event, the word is Avoid.**

**Build sooner** if the price falls below about $53.

## Three linked cases to the end of 2031

| | Bad | Middle | Good |
|---|---|---|---|
| **Odds** | **30%** | **47%** | **23%** |
| The story | Blood test refused or late, Medicare cuts, data contracts renew lower | Price step one lands, the blood test gets about $5,000, data grows less than the target | Both price steps land in full, data stays near 25%, relapse test works |

**Step 1. Sales by line, $M**

| | 2026 start | 2031 bad | 2031 middle | 2031 good |
|---|---|---|---|---|
| Profiling tests, thousand | 348 | 525 | 623 | 748 |
| times price, $ | 1,875 | 1,920 | 2,350 | 2,750 |
| = profiling sales | 652 | 1,007 | 1,465 | 2,058 |
| Relapse tests with Personalis | 100 | 200 | 410 | 660 |
| Hereditary tests | 436 | 481 | 612 | 702 |
| Data and applications | 426 | 643 | 949 | 1,267 |
| Other tests | 70 | 90 | 130 | 180 |
| **Sales** | **1,684** | **2,421** | **3,565** | **4,867** |
| Growth a year from 2026 | | 7.5% | 16.2% | 23.6% |
| Growth in 2031, then 2032 | | 4.8%, 3.9% | 12.0%, 11.0% | 17.4%, 15.4% |

2026 is the company's forecast of about 1,600 plus a full year of Personalis.

**Step 2. Value in 2031, $M**

| | Bad | Middle | Good |
|---|---|---|---|
| Gross margin | 61% | 66% | 69% |
| Operating margin, after stock pay | -1% | 8% | 17% |
| Sales multiple, guide's formula | 2.63 (0.8 of the middle) | 4.85 | 6.65 |
| **Value of the business** | 6,380 | 17,276 | 32,364 |
| Cash less loans at the start, before the notes | 14 | 14 | 14 |
| Cash made over five years | -40 | 730 | 1,920 |
| Shares sold to repay notes | 400 | 0 | 0 |
| Pathos stake | 0 | 165 | 330 |
| Cash from the extra shares below | 570 | 2,103 | 3,064 |
| Notes still owed | -1,210 | -750 | 0 |
| **Value for shareholders** | 6,114 | 19,539 | 37,692 |

**Step 3. Shares, millions**

| | Bad | Middle | Good |
|---|---|---|---|
| Full count today | 208.8 | 208.8 | 208.8 |
| Stock pay, at the market price path | 18.4 | 16.0 | 12.3 |
| Sold to repay notes | 12.4 | 0 | 0 |
| Extra, to match the usual growth in shares | 31.8 | 36.2 | 29.4 |
| Notes turned into shares | 0 | 6.6 | 15.6 |
| **Count in 2031** | 271.4 (1.30 times) | 267.6 (1.28) | 266.1 (1.27) |

**Step 4. Price**

| | Bad | Middle | Good | Weighted |
|---|---|---|---|---|
| **Price in 2031** | $22.53 | $73.02 | $141.67 | $73.66 |
| **Value today at 10% a year** | **$13.99** | **$45.34** | **$87.97** | **$45.74** |

**Step 5. Range.** Bottom: the same sum with multiples at 0.75 times, $34.23. Top: the lower of multiples at 1.5 times ($68.28) and the price that still returns 7% a year ($73.66 / 1.07^5 = $52.52).

The earlier quick sum gave $38.30 to $58.60. It left out the Personalis cash, shares and loan.

### Where the inputs come from

- **Tests.** Profiling volume grows about 22% now. Middle: 17% next year, fading to 9%.
- **Price.** The company expects about $200 more in 2027 and $550 more after the blood test is approved. The good case uses all of it. The middle uses the first step and under half of the second. The bad case gets part of the first and then slow cuts.
- **Relapse tests.** The company's own plan for Personalis reaches $457M in 2031. My middle case is a little lower. Tempus's own small relapse sales are inside this line.
- **Data.** The target is about 30% a year. The middle starts at 22% and fades to 14%, because two big renewals came in flat or lower.
- **Hereditary.** It grows 3% now. The middle uses 7% because daily orders picked up in September and October.
- **Margins.** The company will put two thirds of extra gross profit back into spending for three years. My middle case spends about half of it over five years. Quest and Labcorp earn 11% to 15%.
- **Multiple.** I listed twelve other test makers and ran the peer ratio once. It is 1.12, which lifts the formula by 4%. The ratios range from 0.3 to 5.7, so this is weak evidence. [Peer file](processed/industry_peers.csv)
- **Extra shares.** They follow the guide's share record and bring in cash at fair worth, so they change the value little.
- **Notes.** They count as shares only when the price is above the conversion price. The capped calls would help a little in the good case. I left them out.

### Why these odds

- **Good, 23%.** Of past companies this size, 7% grew 20% a year or more for five years. I go well above that because Tempus already grows 23% without purchases and has a dated price rise. Analysts expect about 20% a year to 2030, and my middle case sits 5% below them that year.
- **Bad, 30%.** It ends at 0.34 of today's price. In our record, the worst third of large loss-makers this dear were worth 0.32 to 0.41 after five years. So it is a fair bad case.

## What would change the answer

| Test | Range | Price against the top |
|---|---|---|
| Main run | 34.23 to 52.52 | +27% |
| 11% a year instead of 10% | 32.72 to 52.52 | +27% |
| Data grows 5 points faster each year | 37.35 to 57.21 | +16% |
| Data grows 5 points slower | 31.81 to 48.89 | +36% |
| Operating margin 5 points higher | 37.06 to 56.78 | +17% |
| Middle case raised to $3.8B of sales in 2031, the analysts' path carried on | 35.79 to 54.85 | +21% |
| 4M more shares than I counted | 33.63 to 51.61 | +29% |
| No peer ratio | 32.94 to 50.58 | +32% |
| Good case at 35% | 39.41 to 60.08 | +11% |
| **Good case at 45%** | 43.72 to 66.38 | **about level** |

**So today's price needs about 45% odds of the good case.** I give 23%.

## What the dated events would do

Ranges are in the money of the event day. I set these odds after the main run, so treat them as a guide. They do not enter the value.

| Event | Result | Range |
|---|---|---|
| **Late February 2027: forecast with Personalis** | Good: 25% or more without Personalis, and cash positive for the year. Odds 22 / 47 / 31 | $39.48 to **$60.00** |
| | As expected | $34.79 to $53.13 |
| | Bad: under 20%, or a large cash burn. Odds 40 / 46 / 14 | $29.28 to $45.03 |
| **H2 2027: FDA decision on xF, then its price** | Approved near $7,500. Odds 22 / 47 / 31, and a higher price and margin in the middle case | $45.46 to **$67.45** |
| | Approved near $5,000. Odds 26 / 50 / 24 | $39.07 to $58.26 |
| | Refused or two years late. Odds 42 / 46 / 12 | $28.18 to $42.49 |

**February alone does not make the stock a buy at $66.57.** It makes the model worth building, because it replaces my three weakest inputs: shares, net debt and cash burn. Look for five things:

1. Growth without Personalis: 25% or more is good, under 20% is bad.
2. Net debt and the share count after the deal.
3. Free cash flow promised for 2027.
4. The first weeks at the $4,500 price.
5. Hereditary growth back above 5%.

## Five and ten times

| | Sales needed | Growth a year for ten years |
|---|---|---|
| 5 times in 10 years ($333 a share) | about $21B | 29% |
| 10 times in 10 years ($666 a share) | about $42B | 38% |

I assume 1.5 times the shares and five times sales. The good case reaches 2.1 times in five years. The five largest names in this field sell at about $7.5B a year together today. I did not add a big-idea case to the value. A 3% chance of five times in ten years would add about $2.50 a share, after taking the 3% from the other cases.

## Limits

One quick sum with my own paths, no full accounts. The share count (about 14.45M for Personalis) and net debt (about $1.2B) are my estimates. The multiple formula explains about a third of what past companies sold for.
