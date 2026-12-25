# HYLN: counting rules, inputs with reasons, checks against filings, and later changes

## Part 1. How I count similar companies. Written before any company was counted and before any value was seen, 25 December 2026

**The question.** Of young makers of power and clean-energy hardware with real money and almost no sales, how many ended five years later nearest my bear, base or bull case?

**Who is on the list (the starting rule).** Every company in the SEC's tagged data (data.sec.gov) that, in one year from 2010 to 2021,
1. has one of these SEC industry codes: 3510, 3511, 3519 (engines, turbines), 3600, 3612, 3613, 3620, 3621, 3690, 3691, 3692 (electrical equipment, motors, generators, batteries). Added by hand from code 3674 (chips and solar): only makers whose main product is a solar panel, a fuel cell or a power converter;
2. had yearly sales of $20M or less, zero included (Hyliion: $15.9M, all research);
3. spent $5M or more on research and made a loss (Hyliion: $35.8M);
4. had total assets of $50M or more, so penny shells stay out (Hyliion: $176M).
Each company counts once, in the first year it passes. Losers stay in: a company with no accounts in year five is looked up in its SEC filing list (bankruptcy, takeover, or gone).

**Where each one goes.** My cases have 2031 sales of about $15M (bear), $60M (base) and $300M (bull), fixed from drivers before any value. The borders are the geometric middles: $30M and $135M.
- **Bull:** sales in year five of $135M or more.
- **Base:** $30M to $135M.
- **Bear:** less than $30M, or bankrupt, or gone without accounts.
- A company with a gross loss in year five drops one case, because all my cases rest on selling at a profit.
- **Taken over before year five:** judged on its last accounts, with the borders of that year on a straight log path from its starting sales; if it had less than $30M of sales it is bear.
- Starts in 2021 are judged on the last twelve months to September 2026.

**The rule for the odds.** The shares of the list, rounded to a whole percent. If the list gives no bull at all, I say so and use the wide list.

**Tests of the line.** Sales limit $10M and $30M; assets $30M and $100M; borders 25% lower and higher; gross loss ignored; without the solar names; a wide list with every hardware code from 3400 to 3899 but no medical codes, and vehicles (3711 to 3716). All are shown. None sets the odds.

**The big idea.** Written before counting: the share of the list that reached $3B of sales within ten years, or later if noted, is the first guide to its odds.

## Part 1b. What the count gave, and the odds. Fixed before any value was seen

**Main list: 12 companies. 9 bear, 1 base, 2 bull (75%, 8%, 17%).** Names, years and figures: `processed/similar_companies.csv` and the Similar tab.

| Test of the line | Main list: bear, base, bull | Wide list: bear, base, bull |
|---|---|---|
| The rule as written | 75%, 8%, 17% (12 names) | 80%, 14%, 7% (59 names) |
| Sales limit $10M | 67%, 17%, 17% | 77%, 15%, 8% |
| Sales limit $30M | 75%, 8%, 17% | 78%, 14%, 7% |
| Assets of $30M or more | 75%, 8%, 17% | 79%, 14%, 7% |
| Assets of $100M or more | 64%, 18%, 18% | 78%, 14%, 8% |
| Borders 25% lower | 50%, 33%, 17% | 71%, 22%, 7% |
| Borders 25% higher | 83%, 0%, 17% | 83%, 10%, 7% |
| Gross loss ignored | 58%, 25%, 17% | 75%, 15%, 10% |
| Without the solar name | 73%, 9%, 18% | 79%, 14%, 7% |

**Odds: bear 75%, base 15%, bull 10%.** The bear is the main list as counted. The bull is not, and I say why. Both main-list bulls bought their size in: Energy Vault sells battery projects built with other makers' cells, and FREYR (now T1 Energy) bought Trina's Texas solar plant. No company on the main list reached $135M of sales in five years with its own invention. So the honest count for "own product at scale" is 0 of 12, the list as written says 17%, and the wide list says 7%. I use 10%. The base takes the rest. This departs from my own rule "the shares of the list, rounded", so both lists as written are run as tests, and a kinder set (60%, 25%, 15%) too.

**The big idea.** One of 59 on the wide list passed $3B of sales within ten years (Rivian). None of the 12 did. Bloom, not on the list because it was private, took about 18 years. By the rule I use 1 of 59, or 2%.

**An outside check that sets nothing.** What holders of the 12 got: share price about five years after the start, against the end of the start year (or the first year listed). Plug 0.57 times, Eos 0.55, Energy Vault 0.34, Enovix 0.27, Solid Power 0.16, QuantumScape 0.12, T1 0.05, SES AI 0.04, and about zero for ESS, Hyzon, Nuvve and Ascent. Average 0.17, middle 0.09. **Not one of the 12 made money for its holders over the period.** The start prices of 2020 and 2021 were high, so this is a warning and not a forecast.

**What letters of intent became.** From press and filings, losers in:

| Maker | Non-binding interest | What came of it |
|---|---|---|
| Lordstown | more than 100,000 trucks (January 2021) | six trucks sold by February 2023, bankrupt (motor1.com/news/655984) |
| Nikola fuel-cell trucks | about 14,000 reservations | 235 sold to dealers by October 2024, bankrupt February 2025 (sec.gov, Nikola 8-K of 31 October 2024) |
| Hyliion trucks | 210 orders with deposits | about $3M of sales in all, business shut (10-K 2022, 2023) |
| ESS Tech | 2 GWh frame deal with SB Energy (2021), at least $300M | total sales of all kinds about $16M, bankrupt November 2026 (SEC data) |
| Eos | $1.6B of letters (2023); the company itself expected about 30% to convert | $807M of orders in hand by June 2026, at a gross loss (utilitydive.com, energy-storage.news) |
| Mainspring | $150M frame deal with NextEra (2021) | units shipped not disclosed; first 190 MW sold to AEP in 2026 |

Lordstown turned 0% into sales, Nikola about 2%, ESS about 5%, Hyliion's trucks perhaps 7% (about $3M at some $200,000 a truck, my estimate). Eos expected about 30%. Mainspring is unknown. The plain average of the five is about 9%. For Hyliion I use 5% in the bear, 10% in the base and 35% in the bull, spread over five years, and I give the disputed letter nothing in any case. Letters without it are about 500 cores or 100 MW. **They are a check on units, not a driver:** output is set by printers and by proof that the unit runs.

**What holders of similar shells got.** Market value on the day over gross cash:

| Company | Moment | Market value | Cash | Times |
|---|---|---|---|---|
| Hyliion itself | November 2023, truck business shut | $100M | $291M | 0.35 |
| XL Fleet | September 2022, buys Spruce Power | $152M | $322M | 0.47 |
| FREYR | 5 November 2024, day before the Trina deal | $148M | $182M | 0.81 |
| Embark | May 2023, sold to Applied Intuition | $71M | $126M | 0.56 |
| ElectraMeccanica | March 2024, taken by Xos for shares | $25M | $66M | 0.39 |
| Hyzon | 20 December 2024, plan to dissolve | $9M | $30M | 0.28 |

Changing course averaged 0.54, a sale 0.48, a winding up 0.28. After the change of course Spruce fell another 90%, T1 about 50%, and Hyliion rose 3.7 times. Prices: FMP daily history, 25 December 2026. Cash and shares: data.sec.gov.

## Part 2. Inputs and reasons, written before the first run of the model

While I set the shape of the cases I made rough sums by hand of sales, cost and cash needs. I had no value per share from the model.

| Input | Bear | Base | Bull | Reason and source |
|---|---|---|---|---|
| Navy money already funded: $45.5M left | 90% is earned (17, 13 and 8 a year) | all: 2.9 in Q4 2026, then 19, 15, 8.6 | same as base | Q3 2026 call: "bulk" over the next couple of years. The contract runs to July 2029. The Navy can cancel |
| New Navy and energy department work, $M a year from 2027 | 2, 3, 5, 9, 12, then flat | 4, 7, 8, 14, 15, 16 | 5, 9, 14, 20, 22, 24, up to 28 | $67M was awarded in about 2.5 years, one large award among it. About $8M more is promised but unsigned, and the energy department grant is $6M |
| Margin on that work | 7.5% | 7.5% | 7.5% | Last 12 months. Cost plus a fixed fee |
| Yearly output the plant can reach, MW at year end | 8, then the line closes | 9, 12, 16, 21, 28, then to 80 in 2036 | 15, 28, 50, 90, 145, then to 415 | 5 to 10 today, 15 with faster printing. Austin holds 250. The bull needs a second site from about 2033 |
| Share of it shipped | 4%, 10% | 12%, 28%, 45%, 60%, 72%, then 80% | 28%, 48%, 65%, 78%, 86%, then 90% | 10 units (2 MW) in two years, against a goal of 10 units in half a year. Base = commercial launch a year later than the company now says. Its dates have slipped by 1 to 20 months |
| Price per kW, 2027 | 2,400, down 3% a year | 2,650, down 1% | 2,500, down 1.5% | Company $2,500; letters $2,667; Mainspring up to $2,500. Small and difficult sites pay more, large buyers bargain. See the PriceVsRivals tab for what a buyer can afford |
| Share of shipped units sold (the rest is lent) | 60%, 85%, then all | same | same | The company says some 2027 units may be lent |
| Cash cost per kW of the first 2 MW | 5,000 | 4,500 | 4,500 | Not disclosed. 1.8 times the price. In their first year Enphase's cost was 4.5 times its sales; Eos was at 2.3 times in year seven |
| Part of cost that does not fall with volume | 1,000 | 1,000 | 1,000 | Above the $650 at which INNIO sells whole large engines |
| Fall in the rest of the cost for each doubling | 10% | 20% | 20% | Fuel cells 21%, give or take 4 points (ECN and TNO study). Base and bull learn at the same rate and differ by volume |
| What that gives: cash margin on units | never positive | zero around 2031, about 27% in 2036 | zero around 2030, about 20% in 2031, 34% in 2036 | Bloom needed about 10 years from first sale, Capstone 13, Enphase 3. Bloom earns 33.8% today, Capstone 32% |
| Magnets: chance of a supply stop in the year | 30%, 30%, 20% | 20%, 20%, 12%, 8%, 5% | 10%, 10%, 6%, 4%, 3% | 10-K: limits on imports from China. New source not named. Rule for US defense goods from 1 January 2027. A stop costs 40% of the year's units and 15% of the year's Navy work |
| Magnets: extra cost | $110 per kW | $55 | $55 | About 0.55 kg per kW (slow direct-drive wind generators use 0.4 to 0.7), at $100 more per kg than Chinese magnets. My estimate; no source gives either figure for this product |
| Research, selling and administration, cash, $M | 10.5 in Q4, 41, 33, then 8 and 6 | 10.5, 43, 41, 33, 29, 28, then up to 37 | 10.5, 45, 50, 55, 60, 66, then up to 118 | Q3 2026: 13.0 less stock pay and depreciation = about 10. The base board cuts in 2029 because sales come late |
| Closing cost | $12M in 2029 | none | none | Closing trucks cost $20.4M with 175 jobs lost. There are about 113 staff now |
| Upkeep income | none | $55 per kW a year on units a year old, 18% margin | same | Mainspring's upkeep target is under 0.7 cents per kWh, or $56 a year at 8,000 hours. Bloom's service margin is 17.8% |
| Money per MW of new yearly output | none | $1.8M falling to $1.5M | $1.5M falling to $1.2M | Company goal $1.5M, not yet shown. Mainspring's new plant about $0.7M |
| Planned share sale | $40M in 2027 in every case | | | The company says it needs more capital for printers, and has a $100M program open. The board does not know which case it is in |
| Price of new shares | 2027: middle between today and the case's own value. Later: the case's own value | | | One price path per case, solved by path.py |
| Equipment loan | none | $10M in 2029 | $10M to $30M a year from 2028, $117M in all, at 10% | The company sought $10M to $15M in 2026 and dropped it |
| Stock pay, $M | 6, 5, then 2 and 1 | 6.5, then up to 11 | 7 to 24 | 6.3 in the last 12 months. The 8.9M unvested units are counted here and not in the shares |
| Class action and holder suit | $3M | $3M | $3M | About half of such cases settle, at a middle of $17.3M in 2025 (Cornerstone). Insurance should carry most; cover is not disclosed |
| Discount rate | 13% | 13% | 13% | Treasury 5.0% plus 8 points. One point above AMPX of this project, which sells a product. No debt |
| Exit in 2031, EV over sales | 0.8 | 2.1 | 4.0 | Bear: Babcock. Base: between the middle of six weak or small names (1.3) and the middle of all thirteen (3.0). Bull: the middle of the seven with growth or full order books (4.0) |
| Exit in 2036 | 0.8 | 1.4 | 2.2 | Cummins 1.9, Power Solutions 1.4, GE's engine unit sold at 2.5 |
| Board's choice at the end of 2028 | 75%: change course 35%, sale 20%, winding up 20%, at 0.45 of cash. 25%: goes on as a small Navy shop | 15% sold, for cash plus 2.5 times sales | 5% sold, for cash plus 4 times sales | Table of shells above. The founder holds 19% and has changed course once already |
| Big idea | 1,500 MW and $3B of sales in 2036, 14% margin, 16 times profit, 420M shares, odds 2% | | | About a third of the 4 GW or so a year that Enverus expects for on-site engines, turbines and fuel cells |


**Note:** Part 2 is left as it was written before the first run. Four rows no longer match the model. They are in Part 4.

## Part 3. Ten inputs against the filings

Source: SEC company facts, `shared/data/raw/facts_HYLN.json`, 10-Q filed 10 November 2026 unless noted.

| Input | In the model | In the filing |
|---|---|---|
| Sales, Q3 2026 | 7.452 | 7,452,000 |
| Cost of sales, Q3 2026 | 6.900 | 6,900,000 |
| Research, Q3 2026 | 8.699 | 8,699,000 |
| Selling and administration, Q3 2026 | 4.291 | 4,291,000 |
| Stock pay, nine months of 2026 | 4.844 | 4,844,000 |
| Cash from operations, nine months of 2026 | -30.278 | -30,278,000 |
| Plant and equipment, 30 September 2026 | 33.031 | 33,031,000 |
| Receivables, 30 September 2026 | 6.618 | 6,618,000 |
| Cash 16.706 plus investments 37.914 and 66.740 | 121.360 | 16,706,000; 37,914,000; 66,740,000 |
| Shares, 6 November 2026 | 178.92M | 178,923,821 |

The shared history script misses the investments from June 2026, because the filings use new tags. I move them to cash in `model.py`.

## Part 4. What I changed after I had seen values

The first full run, with the share price path solved, gave bear $0.11, base $0.08, bull $0.67, weighted $0.16, and a start-buying range of $0.21 to $0.29. The word was Avoid. I then changed inputs. **Every change I tried raised the value, so I checked each one against the rule: would the reason hold if the value had moved the other way?**

**Kept, because the reason does not depend on the direction**

| Input | Before the run | Now | Reason |
|---|---|---|---|
| Base: research, selling and administration, $M from 2028 | 41, 33, 29, 28, 29, 31, 33, 35, 37 | 38, 27, 21, 20, 21, 22, 23.5, 25, 26.5 | The first run sold billions of new shares at a few cents to pay for the overhead. No board does that. It cuts first |
| Base: odds of a sale at the end of 2028 | 15% | 40% | Same fault. If the unit works but growth cannot be paid for, a sale is the better route. Weak evidence: only 7 of 59 on the wide list were bought or merged away |
| Stock pay, bear and base | 6, 5, 2, 1 and 6.5, 6.5, 6 up to 11 | 5, 1.5, 0.6, 0.5 and 6, 4, 3.5 up to 6.5 | Awards are numbers of shares. Their cost in dollars has to follow the share price of the case |
| Receivables at the end of 2026 | 35% of yearly sales | 20% | Sales fall to $3M in the fourth quarter. The Navy pays most of the September bill by then. Cash at year end is now $115M, inside the guided range |

Together they add $0.01 to the bear, $0.15 to the base, nothing to the bull and $0.03 to the weighted value.

**Tried and taken back, because I had no new evidence**

| Input | Tried | Back to |
|---|---|---|
| Cost of the first units, base and bull | $4,000 per kW | $4,500 |
| Base: price per kW in 2027 | $2,850 | $2,650 |
| Bull: overhead from 2032 | 83 to 107 | 88 to 118 |
| Bull: cost of new plant from 2030 | falls to $1.0M per MW | falls to $1.2M |

With the first two of these the base would be $0.25 and the bull $0.73. The word would be the same. Part 6 replaces this decision: each of the four now stands or falls on its evidence.

**Display only.** The ReverseDCF tab starts from a margin of zero, not from the real -352%, because no growth rate solves from there. The tab says so.

## Part 5. A second calculation

A separate script, without the shared engine, uses yearly steps, one rate for working capital and a simpler share price path. It uses the same inputs, so it tests the arithmetic and not the judgment. It gives bear $0.13, base $0.26, bull $0.76 and weighted $0.21, against $0.12, $0.23, $0.67 and $0.19 in the model. The gap comes from the simpler share path, which issues fewer shares.

**A stop today, by parts.** Cash and investments 121.4, less closing costs 12, leases 8.7, a few months of running costs 10 and claims 3, leaves $88M. Over 187.8M shares and stock units that is $0.47. With the technology at the $37M paid in 2022 it is $0.66. The closing and running costs are my estimates.

## Part 6. After the independent review. Written before the new run, 25 December 2026

I checked the reviewer's claims at source and settled every input below before the first run. What I changed after that run is in Part 7.

**Inputs that change**

| Input | First draft | Now | Evidence |
|---|---|---|---|
| Price per kW from 2027, base and bull | 2,650 (-1% a year); 2,500 (-1.5%) | 2,750, falling 1.5% a year, in both | Management on the Q2 and Q3 2026 calls: 1 MW of capacity is worth "approximately $2.5 -$3 million" of sales a year. I read both. 2,750 is the middle. A buyer can pay about 2,900 at 500 kW without the tax credit, and at 3 MW with it. Prices fall as makers grow: Bloom's fell from about 4,670 in 2019 to 3,910 in 2020 |
| Bull: fall in unit cost for each doubling | 20% | 23% | The study gives 21%, give or take 4. The bull is the good half: 23% is halfway from the middle to the top. Bloom's cost went 3,292, 3,372, 2,881 and about 2,500 per kW from 2017 to 2020. The base stays at 20%, just under the middle, because Eos, ESS and FuelCell Energy never got there |
| Bull: plant per MW | 1.5M, to 1.2M | 1.5M to 2030, then down in steps to 1.0M in 2033 | Mainspring's plant is about 0.7M per MW. Bloom puts each further GW at $100M to $150M, or 0.1M to 0.15M per MW (10-K 2025) |
| Base: plant per MW | 1.8M, to 1.5M | 1.8M, to 1.5M in 2031, then down to 1.2M in 2035 | Same record. The company's goal is reached late |
| Bull: margin after year 10 | 13% | 15% | Has to fit a unit that pays. INNIO earns 21% before depreciation, Cummins Power Systems 25% |
| Share price path | Climbs from the blended value today to 2031 | One path: the 2031 price of the case, discounted at 13%. 2027 is halfway from today. Later years run from the 2031 price to the 2036 price. New shares bring in 3% less, the fee of the open program | House rule. The reviewer is right that the old path gave one case two values |
| Bear: what holders get for each dollar of cash | 0.45 | 0.58 | See the shell table below. Debts now come off first |
| Base: the board stops or sells at the end of 2028 | 40%, all as a sale | 50%: half a sale (all the cash plus 2.5 times sales), half a stop (0.58 of cash) | Count below |
| Magnets | A stop costs 40% of that year's units | In the base and bull a stop in 2027 or 2028 puts the whole output line back a year. From 2029 it costs 40% of the year's units | In the first two years a stop delays proof, not only units |
| Case odds | 75%, 15%, 10% | 77%, 11%, 12% | See below |
| Big idea: shares | 420M | The bull's 2036 count, plus shares to pay for the other 1,085 MW of plant at $1.0M per MW, sold halfway between the bull's 2036 price and the idea's | It cannot use fewer shares than the bull |

**The four changes I took back in the first draft, now judged on evidence alone**

| Change | Decision |
|---|---|
| First units at 4,000 per kW, not 4,500 | Stays out. No source on the cost of a unit, either way |
| Base price of 2,850 | In, at 2,750. The two calls support the middle of 2,500 to 3,000, not more |
| Lower bull overhead from 2032 | Stays out. No source for a lower level |
| Cheaper plant in the bull | In, 1.0M by 2033. Mainspring and Bloom support it |

**Shells again, debts first.** Market value or deal price over cash less all liabilities (SEC data):

| Company | Value | Cash | Liabilities | Times net cash |
|---|---|---|---|---|
| Hyliion, November 2023 | 100.4 | 291 | 22 | 0.37 |
| XL Fleet, September 2022 | 151.6 | 322.4 | 18.7 | 0.50 |
| FREYR, November 2024 | 147.5 | 181.9 | 76.3 | 1.40, counted as 1.00 |
| Embark, sold | 71.0 | 126.2 | 27.7 | 0.72 |
| ElectraMeccanica, sold | 25.4 | 65.5 | 21.0 | 0.57 |
| Hyzon, wound up | 8.5 | 30.4 | 39.5 | No net cash. I found no report of any payment to holders. Not used |

The bear has $85M at the end of 2028 and about $10M of debts, so $75M net. A change of course brings 0.62 of that, a sale 0.65. My own sum for a wind-up: 85, less 12 to close, 10 of debts and 8 to run it off, leaves $55M. At my odds (35, 20 and 20) that is 0.58 of the cash. Only the two sales are real payments to holders. The rest are prices on one day.

**Do boards act when the shares fall below the cash?** I took the companies on my lists, Hyliion included, with a market value below cash and investments at a year end or a quarter end from 2022 to 2024.

| Company | When | Value against cash, $M | Next |
|---|---|---|---|
| Hyliion | End 2022 | 421 against 422 | Shut its business after 11 months |
| ElectraMeccanica | End 2022 | 71 against 134 | Sold after 15 months |
| FREYR | Nov 2024 | 148 against 182 | Changed course the same month |
| Hyzon | Dec 2024 | 9 against 30 | Wound up |
| Solid Power | End 2023 | 258 against 416 | Carried on |
| SES AI | Sept 2024 | about 230 against 274 | Carried on |
| REE | End 2022 | 116 against 154 | Carried on, paused production in 2025 |

Four of seven acted. I use 50% at the end of 2028, about a year after the slip shows. XL Fleet and Embark also acted, but I knew them because they acted, so they do not count. ESS, Nuvve and others may belong here; the price data for them is broken by share splits.

**Odds.** My written rule says: the shares of the main list, and the wide list if the main list has no bull. If size bought from others counts, the main list gives 75%, 8% and 17%. If it does not, the main list has no bull and the rule sends me to the wide list: 80%, 14% and 7%. I cannot settle that point, so I take the middle: 77%, 11% and 12%. Both lists are run as tests.

**Kept against the reviewer**

- Bear spending of $41M and $33M in 2027 and 2028. The reviewer cuts it, because the board would see the failure. In the year this board closed the truck business, research was $82.2M, against $81.6M the year before without the GE purchase. It did not cut early.
- Bull volume. The reviewer agrees. The brokers need 130 MW in 2029. That takes about $180M of printers by then, and the company only restarts buying printers in 2027.

**One more look for errors that make the value too LOW**

1. Price per kW below management's range in the bull. Fixed.
2. Share price path. Fixed.
3. Bear burns the cash and then takes the market's fear of burn as well. Fixed by taking debts off first.
4. Bull margin after year 10 below what its units earn. Fixed.
5. Units lent in 2027 and 2028 earn nothing and are never sold. Left as it is: at most about $1M in the base and $4M in the bull.
6. Management says the cash "is sufficient to carry us through commercialization". The memo left that out. Now in. I keep the $40M sale, because it also said growth needs more capital.

**And for errors that make it too HIGH**

1. The big idea used 420M shares, fewer than the bull's 531M. Fixed.
2. Magnets cost nothing, because only loss-making units were lost. Fixed.
3. New shares were sold without fees. Fixed, at 3%.
4. In the base, every ending was a sale at a full price. Fixed: half are a stop.
5. The $0.01 floor hides negative cash-flow values in the bear and base. Holders cannot lose more than the price, so the floor stays, but the memo shows the figure without it.
6. The base case works a year late and may also lose a year to magnets. A small double count, and it cuts the other way.

**Quotations.** "Currently restricted" is not in the 10-K. The filing says: "We are currently experiencing limitations on the importation of high strength rare earth magnets". The 10-Q says the company "believes the claims are without merit", not "lack merit". "As with fuel cells" was a paraphrase, not a quote. All three are corrected. The other quotes were found in the transcripts or releases.

## Part 7. After the run

The settled inputs gave bear $0.15, base $0.17, bull $1.23 and weighted $0.28, with a start-buying range of $0.31 to $0.42.

**Changed after seeing it, one input.** The bull gave 5% to a sale at the end of 2028, at $0.98 a share. The same case has the share at $2.26 that day. A buyer cannot pay less than the market, and one case cannot hold two prices, so the weight is now zero. Bull $1.23 to $1.26. Weighted value up by $0.003.

**Tried and taken back, one input.** I took the base off its cash flows, because they are worth less than nothing. That is a reason about the answer and not evidence. It lifted the base from $0.17 to $0.20 and the weighted value by $0.003. The base is back at the settled weights.

**Which change moved the value.** Each line puts one first-draft input back into the final model:

| Back to the first draft | Bull | Weighted |
|---|---|---|
| Nothing | 1.26 | 0.28 |
| Prices per kW | 0.71 | 0.22 |
| Fall in cost, bull 20% | 0.96 | 0.25 |
| Odds 75%, 15%, 10% | 1.26 | 0.26 |
| Bear at 0.45 of cash (0.12) | 1.26 | 0.26 |
| Bull plant cost | 1.18 | 0.27 |
| Bull margin after year 10 | 1.14 | 0.27 |
| Share price path | 1.22 | 0.28 |

**The bull is thin.** Its cash flows are worth $0.75 a share. The part that comes from operations is only $15M, so growth earns just over 13%. With the old prices, the old fall in cost, the old plant cost or the old late margin, that part is below zero.

**Second calculation, with the new inputs.** Bear $0.15, base $0.20, bull $1.12, weighted $0.28. The model has $0.15, $0.17, $1.26 and $0.28. The gap comes from simpler working capital and share timing. It uses the same inputs, so it tests the sums and not the judgment.

**The reviewer's outside check, redone.** Price on 24 December 2026, or the last one known, over the price of 30 December 2022: Eos 1.16, Energy Vault 1.07, Solid Power 0.55, QuantumScape 0.46, SES AI 0.12, Enovix 0.11, Plug 0.09, T1 Energy 0.06, and about zero for ESS, Hyzon and Nuvve. The average is 0.33. Prices for the first eight at the end of 2022 are from FMP. I did not look up those of the last three. Times $2.06, brought back four years at 13%, that is $0.42.

**One more error of mine.** The texts said the bull borrows $127M. The loans add up to $117M. The model was right and the texts are fixed.
