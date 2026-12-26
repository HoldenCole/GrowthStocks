# Skeptic reviews of XVIVO and what changed

**Where it stands: Start buying, by 7%.** The price of 191.20 (23 December 2026) is 7% under the top of my start-buying range. **The last change, a new fourth quarter of 2026, moved the range from 152 to 203 up to 154 to 206. The word did not change. The chance of a good report on 28 January fell from 55% to 45%.** It stands at the end of this file. With my own named peers, or at the average exchange rates of 2026, it is Watch. The newest change is first. Older sections stand as they were written then.

# Year-five sale multiples and a second reader, 26 December 2026

One formula now sets the sale multiples of every company outside drugs: the middle of what past companies sold for, by growth, gross margin and operating margin, times an industry ratio (`screen/frontier/multiples.md`, section 8). I wrote the inputs in `data/processed/multiple_inputs.json` first, then ran. Earlier versions of the same day, a table with quartiles and a formula without the industry ratio, are withdrawn. **My weighted value rises by 21 and the top of the range by 28. The word goes from Watch to Start buying.**

| SEK per share, price 191.20 | Before | After | Without the industry ratio | Test: my own peers |
|---|---|---|---|---|
| Sale price in 2031, times sales: bear / base / bull | 1.7 / 3.1 / 6.1 | 2.9 / 5.1 / 6.7 | 3.0 / 5.3 / 6.9 | 2.9 / 3.1 / 5.7 |
| Bear / base / bull value | 29 / 129 / 369 | 41 / 169 / 379 | 42 / 172 / 385 | 41 / 128 / 349 |
| Weighted value / with the idea | 149 / 150 | 171 / 171 | 174 / 174 | 149 / 149 |
| Start buying | 132 to 176 | 152 to 203 | 155 to 207 | 130 to 174 |
| Buy more | 103 to 132 | 116 to 152 | | |
| Stricter test: weighted value | 136 | 165 | | |
| Stricter test: start buying / buy more | 115 to 154 / 94 to 115 | 148 to 197 / 112 to 148 | | |
| US heart approved / refused (stricter test) | 144 / 100 | 172 / 128 | | |
| Shares in five years, bear / base / bull | 1.02 / 1.02 / 1.02 times | 1.20 / 1.10 / 1.10 times | same | same |
| Signal (the stricter test gives the same word) | Watch | **Start buying** | Start buying | **Watch** |

| Formula inputs, 2031 | Bear | Base | Bull |
|---|---|---|---|
| Sales growth, 2031 / 2032 | 2.5% / 2.9% | 11.0% / 9.6% | 17.8% / 12.5% |
| Gross margin (counts up to 70%) | 70% | 70% | 74% |
| Operating margin, reported / all development expensed | 4.9% / 4.0% | 14.7% / 13.2% | 25.0% / 23.3% |
| Middle, with the industry ratio | 3.7 | 5.1 | 6.7 |

**Industry ratio 0.91, so times 0.97.** Ten device makers, every one this file named before today, written down before I computed a ratio: Getinge 0.76, Ambu 0.83, LeMaitre 0.87, iRhythm 0.88, Terumo 0.89, TransMedics 0.93, Vitrolife 1.21, Bonesupport 1.24, CellaVision 1.30, Penumbra 1.46. I left out United Therapeutics: it sells drugs. Figures and links are in the IndustryPeers tab. I had seen the peers' EV/sales in earlier work, so the list is fixed but not blind.

**Development.** The formula rests on US accounts, which expense development. I take off what goes on the balance sheet and add back the write-off of old development, for XVIVO and for the peers. Taking off the whole amount without adding back the write-off would count it twice. That reading gives 162 and a top of 191.3, still Start buying by a few hundredths of a krona.

**What each change is worth, one put back at a time:** base multiple 15, bull multiple 7, bear multiple 5, new shares -4, bull margin -1.

**New shares.** They now sell at the lower of the price path and what the case itself is worth: about SEK 50 in the bear, 204 in base and 315 in bull. My first run today sold them above that in bear and base, which made value from nothing.

**Which kind of sale (guide, point 6, as corrected on 26 December 2026).** Shares sold to fund a need in the cash plan go at the market path. Shares added only to match the record go at the lower of that path and the case's worth. I took the sales out and looked at cash: the lowest year-end is about 200M in the bear, 153M in base and 214M in the bull, against a minimum of 75M. No case needs the money. So every sale is of the second kind and the model stays as it is. At the market path the weighted value would be 172.5, 1% higher, and still Start buying. Stock pay should now follow the lower price too. I left it at the market path: the change is under 0.1%.

## The second reader (`data/skeptic2_raw.md`)

| Point | My answer | What I did | Effect |
|---|---|---|---|
| The bull's 27% operating margin is above every close peer | Right | 25% in 2031. LeMaitre earns 25.7% and Bonesupport 25.5%, the two best peers with a gross margin above 70% (StockAnalysis, opened 26 December 2026). Done with more selling cost: 1.7% of sales from 2031 | -1 on value and top |
| "At 4.1 times, 175 and 207" was wrong | Right, my error | I had left the price path of a buyer at the higher multiple. Redrawn on today's model: 163 and 193, Start buying by 1% | Wording |
| Operating margin should be on the US basis | Right | Done, see above | -4 on value, with the reader's first point |
| New shares add value in bear and base | Right | Fixed, with a check in the MultipleCheck tab | -2 |
| Chance of losing half is 9% to 33%, not 9% | Right | One figure: 15%, by the shared script, see below | None |
| "Has not grown for three quarters" is too harsh | Right | The third-quarter report says warm lung work is slower in summer, and calls the year-ago quarter weak. Clean sales rose about 45% on it. The forecast does not change: it starts from the clean year | Wording |
| Say on page one what the 2026 average currencies do | Right | Done: 154 and a top of 183. On today's numbers that is Watch, not Start buying | Wording |
| My own-peer test leaves out peers with thin margins | Partly right | Shown: with all eleven peers base is 3.9 times and the top 182, still Watch. The test keeps the eight I named before | Wording |

**Chance of losing half: about 15%.** The shared script `half.py` takes the middle of 24% from my three cases and 10% from past earners. It replaces the 9% and 19% I worked out by hand today. With all development expensed XVIVO would show a loss of about 37M. As a loss-maker with sales of US$100M or more the same sum gives about 25%. The memo states 15% and says this beside it.

**Bear against the record.** The bear ends 2031 at 85, or 0.44 of today's price. The worst 40% of past earners ended at 0.77, of larger loss-makers at 0.67. My bear is harsher because its sales in 2031 are 0.95 times today's: the largest customer (16% of sales) leaves. I leave it.

**What I did not change.** The bull's margin still climbs to 31% by 2036, above every peer. Held at 25% for good, the value is 166 and the top 199, still Start buying. The bear uses the 0.8 factor of a company that earns money, because XVIVO reports a profit. With the factor and share count of a small loss-maker (0.5 and 1.5 times) the top is 196, still Start buying.

**No exception, and no other plain errors found.**

# One donor path with the TransMedics file, 25 December 2026

The review of `companies/TMDX` lists where the two files disagree. TransMedics' file starts US organs from donors, who are falling. Mine grew 2% a year from too high a start. **The change takes 4.7 off my weighted value and 5.4 off the top of the range. The signal stays Watch.**

| SEK per share, price 191.20 | Before | After |
|---|---|---|
| Bear / base / bull value | 32 / 140 / 380 | 29 / 129 / 369 |
| Case odds | 40.1 / 35.9 / 24.0% | 39.0 / 36.3 / 24.7% |
| Weighted value / with the idea | 154 / 155 | 149 / 150 |
| Start buying / buy more | 136 to 182 / 106 to 136 | 132 to 176 / 103 to 132 |
| Stricter test: weighted value | 142 | 136 |
| Stricter test: start buying / buy more | 119 to 159 / 98 to 119 | 115 to 154 / 94 to 115 |
| US heart approved / refused (stricter test) | 150 / 104 | 144 / 100 |

| Top of the start range | With my odds of the idea | Without it |
|---|---|---|
| Three whole cases (published) | 176: Watch | 176: Watch |
| Stricter test | 154: Watch, 0.5% short of Avoid | 153: Watch, on the line with Avoid |

| Row in their table | Better source | What I did | Effect on value |
|---|---|---|---|
| US donors | Theirs: a national count, then the 2026 fall | Taken, case by case. New Donors tab, with a check | In the rows below |
| US hearts, 2025 and later | Theirs | 4,520 / 4,722 / 5,048 in 2027 / 2031 / 2036, not 4,720 / 5,109 / 5,641 | -1.9 |
| US livers | Theirs, plus 709 living donors | 14,690 in 2036, not 16,110. Now differs by case, and bull goes up | +0.1 |
| US lungs | Mine for the 2026 fall, theirs for the link | 41% of the world path is US and now follows donors: 11.2 thousand in 2036, not 12.7. The rest is unchanged | -5.1 |
| US livers on a machine, 2023 | Theirs | Text only | None |
| US heart price | Theirs for their own machine | US$69,200, or about 120,000 with service. My US$40,000 stays: it is XVIVO's price | None |
| Share of US hearts, both bulls | Neither | The memo says that both cannot come true: 56% + 27% + 27% is 110% | None |

**How it counts once.** My lung sales in 2026 and 2027 come from real quarters, which already had fewer donors. So I kept those sales and restated share and sales per lung on fewer lungs. Growth after that is slower. Taken off those years too, the value would be 145 and the top 171.

**The rest of the change.** Case odds gave 2.8 back: the cuts follow my own sales, which are lower. At the old odds the value is 147 and the top 173. Exit multiples and long-run margin, by rule, took 2.0. Selling and development costs, by rule, gave 1.5.

**Left alone.** World kidneys: not in their table, and US deceased donors give 19% of them. Hearts and livers abroad have other donors. The stricter test still draws lungs, hearts and livers apart, though US donors now link them; tied in pairs, its top is 160 to 164, still Watch.

**Run.** Inputs were written in `data/spot_check.md` first. The first run gave 152.6 and a top of 180. Items that follow by rule made it 149.5 and 176. No input changed after.

# Second review, 25 December 2026

A new reader raised 14 points (`data/skeptic_raw_2.md`) and would not sign Start buying. I wrote rules first, then counted, then wrote all inputs in `data/spot_check.md`, then ran. **The rule now gives Watch, in all four tests.**

| SEK per share, price 191.20 | Before | After |
|---|---|---|
| Bear / base / bull value | 30 / 155 / 411 | 32 / 140 / 380 |
| Case odds | 39.6 / 40.6 / 19.8% | 40.1 / 35.9 / 24.0% |
| Weighted value | 156 | 154 |
| Odds of the big idea | 2% | 0.1% |
| Weighted value with the idea | 176 | 155 |
| Start buying | 152 to 203 | 136 to 182 |
| Buy more | 122 to 152 | 106 to 136 |
| Stricter test: weighted value | 144 | 142 |
| Stricter test: start buying / buy more | 140 to 186 / 114 to 140 | 119 to 159 / 98 to 119 |
| US heart approved (stricter test) | 155, range 150 to 200 | 150, range 127 to 170 |
| US heart refused (stricter test) | 110, range 106 to 142 | 104, range 81 to 108 |
| Signal | Start buying | **Watch** |

| Top of the start range | With my odds of the idea | Without it |
|---|---|---|
| Three whole cases (published) | 182: Watch | 181: Watch |
| Stricter test | 159: Watch | 158: Watch |

**One rule I changed after a count, before any run.** I first wrote that the big idea's odds count companies whose sales grew fast enough. Seven of 258 did, which gives 1.3%. Most of them issued many new shares. The idea's value assumes 34 million shares, so I now count sales per share. One of 258 passes, which gives 0.1%. At 1.3% the top is 189, still Watch. The change does not decide the word.

| # | Point | Verdict | What I did | Effect |
|---|---|---|---|---|
| 1 | 2% odds on the idea are too high and decide the signal | Right | Count of 258 companies, halved because one of two companies with pig organs in human trials is very likely the leaving customer, rounded down: 0.1% | Top of the range -11 at the new size |
| 2 | The size is half sourced | Right | SEK 67,000 an organ, from my own 2036 prices and today's mix, not 100,000. Sales 9.3bn, not 14bn. The doubling and the 40% have no source, and the memo says so | Worth today 766, not 1,153 |
| 3 | The memo hides that raised heart prices hold the signal up | Right | It stands on page 1. At both old prices: 132, top 149, **Avoid**. Abroad alone: top 163. US alone: top 169. The memo also says that each revision ran twice | Wording |
| 4 | The heart price check mixes in US trial hearts | Right, my error | Taken out: 39.5M on about 52 to 102 hearts, SEK 390,000 to 760,000. 400,000 stays at the low end. At 500,000: 161, top 189. With 20% fewer hearts too: 151, top 178 | None |
| 5 | Lung testing in 2027 is too high | Right | Rebuilt from the last four quarters without the lease entry and stock build. Base 2027 is 366M, not 419M. The quarters are in the memo | Value -11 |
| 6 | The 92 dropouts were not slower | Right, in my favour | 70 of them reported again and are counted: 267 companies, 107 / 96 / 64. The two harsh tests are gone | Value +10. About 3 is the dropouts, about 7 the cuts, which moved with my lower sales |
| 7 | "Companies like this" is loose, and no names are saved | Half right | Names saved in `data/processed/base_rate_companies.csv` and `base_rate_ten_years.csv`. I keep all industries, because 39 medical companies are few. With those alone, at the reader's cuts: 150 | None |
| 8 | 104 approvals do not reproduce | Right, my error | 111 of 136 approved by March 2026, 114 of 139 by now: 82%. The reader's 84% divides later approvals by earlier decisions. Used 82% | Under +1, with the smaller write-down |
| 9 | Bull too sells above its own cash flows | Right | In the memo: base 18% above, bull 24% above | None |
| 10 | Bear spends too much on development | Right, by my own rule | From 2029 bear spends the same share of sales as base | Bear 30 to 32, weighted +1 |
| 11, 12 | Buyer and leaving customer are fair | Agreed | Unchanged | None |
| 13 | Give the chance of loss | Right | In the verdict box: 24% of the stricter mixes are worth more than the price, average return -1%, base return 2% a year | Wording |
| 14 | No US heart sales in base in 2027 | Agreed, small | Not changed. 60 trial places at US$32,000 would be about SEK 20M | None |

**What I rejected.** The reader's top of 187. My count gives lower odds for the idea, and the lung quarters give lower sales. I also did not take the 84%.

**What I changed after seeing a first result.** No input. The first run gave 159 and a top of 186. The items that follow by rule (price path, exit multiples, long-run margin) made it 154 and 182. Both say Watch.

**Strongest arguments against Watch.** For buying: the gap is only 5%, and one step up in exit multiples (9%) closes it. Lung testing on the old path would give 168 and Start buying. For Avoid: old heart prices, or no US heart sales at all, both give Avoid, and the stricter test is 4% from it.

**Not confirmed.** The 48 US trial hearts are my estimate. The analyst's 18 cases come from a transcript. XVIVO publishes no heart price. I did not open the filings of the seven fast growers beyond sales and share counts.

---

# First review, as written before the second

Two readers with no stake in the model checked it. One raised 15 objections (`data/skeptic_raw.md`). The other compared the figures with their sources (`data/fact_check.md`). I checked each point at source. **The rule still gives Start buying, but only just.** The price is 6% under the top of the range. Before, it was 18% under. Three of four tests now say Watch.

| SEK per share, price 191.20 | Before | After |
|---|---|---|
| Bear / base / bull value | 38 / 187 / 387 | 30 / 155 / 411 |
| Case odds | 30 / 50 / 20% | 39.6 / 40.6 / 19.8% |
| Weighted value | 182 | 156 |
| Weighted value, with my 2% odds of the big idea | 201 | 176 |
| Start buying | 174 to 232 | 152 to 203 |
| Buy more | 139 to 174 | 122 to 152 |
| Stricter test: weighted value | 172 | 144 |
| Stricter test: start buying / buy more | 162 to 215 / 133 to 162 | 140 to 186 / 114 to 140 |
| Stricter test, US heart approved | not measured this way (230 was wrong) | 155, start buying 150 to 200 |
| Stricter test, US heart refused | not measured this way (84 was wrong) | 110, start buying 106 to 142 |
| Weighted return a year, 5 years / 10 years | 9% / 11% | 6% / 9% |

At my 76% odds, the approved and refused values give back 144. They tie.

| Top of the start range, against 191.20 | With the 2% idea | Without it |
|---|---|---|
| Three whole cases (published) | 203: Start buying | 184: Watch |
| Stricter test | 186: Watch | 163: Watch |

I wrote all 15 inputs with their reasons in `data/spot_check.md` before the run, put them in together, and ran once.

| # | Objection | Verdict | What I did | Before to after |
|---|---|---|---|---|
| 1 | An approval of 230 and a refusal of 84 mix in news about lungs and the customer | Right, my error | Only the odds of the heart group move now. Replaced in the memo, WhatIf, `catalysts.md` and `sensitivity.py` | 230 / 84 to 155 / 110, from a start of 144 |
| 2 | The margin is thin once tests are combined | Right | The four-way table stands under the verdict box. The title says "only just" | Without the idea: Start buying to Watch |
| 3 | The chief executive said the FDA accepted the file | Right, I missed it | The memo gives both: accepted, by the call (a transcript); receipt only, in writing | No direct change in value |
| 4 | Heart share abroad needs nearly all hearts at the centres in reach | Right | Rebuilt from registries: share of centres served times share of their hearts. Base reaches 60% of Europe's centres in 2031, for 30% of their hearts. The fastest example is SherpaPak, 27% of US hearts in four years | 2031 share 9.0 / 16.3 / 19.8% to 5.1 / 11.7 / 17.1%. Value -12 |
| 5 | Heart sales are still at pre-launch prices | Right, I missed it | Quoted. Range worked out from sales and counts: SEK 390,000 to 760,000. Base takes 400,000. Tests: 25% higher 174, 25% lower 138, trial fee everywhere 136 | Abroad 300,000 to 400,000 (base). US 32,000 to 40,000 dollars. Value +13 and +8 |
| 6 | Two new lung rivals cost the base nothing | Right | Share follows what happened after OCS Lung came: the field doubled and the older machine kept half. Price is flat, because I found no price cut after a rival came, but an identical fluid is new | 2031 share 8.2 / 14.2 / 18.9% to 6.5 / 10.7 / 17.6%. Value -12 for share, -4 for price |
| 7 | Bull at 20% does not follow from its own reason | Right about the reason | New base rate: 197 US companies of this size and past growth. 39 of them grew like the bull case. That gives 19.8%, close to the old number, but the bear rises to 39.6% | Value -13 |
| 8 | Base approval odds were raised to hit a target | Right, my error | One base rate, 76%, stated before the run. Base is 86% because the three cases must add up to it | 67% to 76% weighted. Value under +1 |
| 9 | 67% is cautious, and panel files are left out | Right | Panel files added: 136 decided, 32 not. "Not refused" can mean "not yet", so I checked real approvals: 104, the same 76%. The heart office alone gives 85%, shown but not used. The launch date stays at the middle review time: a year earlier adds under 1 | As in 8 |
| 10 | The trials are reported one-sidedly | Right | A table gives both trials, for and against | Wording |
| 11 | The sell trigger is already true | Right, my error | It now counts only development put on the balance sheet: 175M today against a trigger of 200M, and never above 180M in base | Wording |
| 12 | Say what the exit multiple means in earnings | Right | The memo says base sells at 28 times 2031 earnings and above its own cash flow value | Multiple kept |
| 13 | Bear is about right | Agreed | Kept. At LifePort's sales multiple the weighted value is 158 | None |
| 14 | 2027 profit is far under consensus | Right | The verdict box says the buyer pays 59 times my 2027 earnings. My guess about the analysts is marked as a guess. Short interest: 27 days of trading, no published short report found | Wording |
| 15 | The takeover premium may count twice | Half right | Odds kept, and the no-buyer value is in the memo: 146, top 202, still Start buying | None |

**Fact-check items also changed.** The 8.5M lease entry is out of the starting margin (12.7% to 11.9%), and profit after all development is -37M, not -29M. TorEx's fluid is called a copy. The "lower" price I put in TransMedics' mouth is gone. The Paragonix price is for all its boxes. US livers on a pump: 15.5%, not 12.5%. "Yes the first time" is now "not refused". Paragonix's later payments "may exceed" US$224M. US kidneys fell 0.4%, not 3%. Kidney growth in 2027 is 25%, not 30%. Peers do put some development on the balance sheet. OrganOx's sales come from its own accounts, GBP 55.2M, or 21.2 times. The loan is 85.3M.

**What moved the value most.** Each input is put back to its old value alone, from the final model. Case odds took 13 away. Lung share took 12 away, and heart share abroad 12. The heart price abroad gave 13 back, and the US heart price 8. The exit multiples and long-run margin, which follow by rule, took 4. These do not add up exactly to the fall of 26, because they affect each other.

**What I changed after seeing a first result.** No input. The first run gave 161. Then I brought the items that follow by rule up to date (share price path, exit multiples, long-run margin), and it became 156. The rules were written before the run. I later redefined one test of the case odds. It moves no published value.

**What I rejected.** The odds of 30/55/15 for the cases (7): the count of companies gives more bear, not less bull. The heart share of 12% to 13% (4) I did not take as given, but the registries led me to 11.7%. A price for lung testing that falls 2% a year (6): no example shows it. As a test it gives 153, still Start buying. The approval odds of the heart office, 85% (9): only 40 files, and I do not know which office reviews this one.

**Not confirmed.** Acceptance of the file in writing. The size of the US trial goals. SherpaPak's 27% at its source: both pages refused me. Canada's hearts are for 2023 and from a search extract. XVIVO publishes no heart price. MedTech Dive's page is not used.

**Strongest argument against my verdict, which I accept as unresolved.** The signal rests on a 2% chance of a far-off idea. Below 0.8% it is Watch. The price is 22% above my weighted value. If the 92 companies that stopped reporting count as growing slower than my bull case, the value is 136 and the signal Watch. A reader who wants a margin of safety should wait for about 152, or for orders from the new heart centres.

## The report of 28 January 2027: line and chances, written before any range was computed (26 December 2026)

**Partly withdrawn.** The record and the line stand. The chances, the ranges and the figure of 241M were replaced the same day by the section below.

**Which period.** SEK 256M and 241M are both sales in the **fourth quarter of 2026**. 256 is not a published number for the quarter. It is the consensus for the whole of 2026 (988M, five analysts) less the 732.5M reported in nine months. The analysts' range of 977 to 1,000 gives 244 to 268 for the quarter.

**Record of sales against consensus** (Modular Finance's collected estimates, except Q4 2025; every page opened 26 December 2026)

| Quarter | Sales | Consensus | Gap | Page date |
|---|---|---|---|---|
| Q4 2024 | 227.6 | 213 | +7% | [28 Jan 2025](https://www.placera.se/telegram/xvivo-perfusions-ebitda-resultat-hogre-an-vantat-2025-01-28) |
| Q1 2025 | 218.6 | 213 | +3% | [22 Apr 2025](https://www.placera.se/telegram/xvivo-perfusion-xvivo-perfusion-vantas-redovisa-44-2-miljoner-kronor-i-justerat-ebitda-modular-20250422) |
| Q2 2025 | 178.3 | 224 | **-20%** | [11 Jul 2025](https://www.privataaffarer.se/placeringar/aktier/xvivo-minskar-omsattningen-mer-an-vantat/) |
| Q3 2025 | 189.1 | 185 | +2% | [23 Oct 2025](https://www.placera.se/telegram/xvivo-perfusion-xvivo-perfusions-rorelseresultat-hogre-an-vantat-20251023) |
| Q4 2025 | 226.1 | not given | +6%, a broker against Bloomberg | [28 Jan 2026](https://www.privataaffarer.se/placeringar/aktier/flera-riktkurshojningar-for-xvivo-efter-rapport/) |
| Q1 2026 | 241.0 | 232 | +4% | [21 Apr 2026](https://borsvarlden.com/artiklar/xvivo-perfusion-vantas-redovisa-36-miljoner-kronor-i-justerat-rorelseresultat-modular) |
| Q2 2026 | 239.0 | 234 | +2% | [14 Jul 2026](https://borsvarlden.com/artiklar/xvivo-perfusions-rorelseresultat-lagre-an-vantat) |
| Q3 2026 | 252.6 | 238 | +6% | [22 Oct 2026](https://borsvarlden.com/artiklar/xvivo-perfusions-resultat-klart-hogre-an-vantat) |

Seven of eight beat. The one miss was large, and the share fell 32.7% that day. Without the lease entry (8.5M) and the early orders (10M), Q3 2026 would have been 234M, a small miss. A search result says Q3 2024 also missed (198.5 against 208), but that page refused me, so it is not counted.

**Who is likelier right.** The consensus is likelier to be nearer, though not by much.

- For more than 241: my figure assumes almost no growth on the clean third quarter (234M, or about 241M at the fourth quarter's exchange rates). The fourth quarter was 6%, 15% and 20% above the third in 2023, 2024 and 2025. The dollar averaged 10.12 kronor so far this quarter against 9.42 a year ago, which adds about 5% to all sales if a little over half are in dollars.
- Against 256: 10M of orders came early. The year-ago quarter had 8M of US trial hearts, which have nearly stopped. US lung transplants were down 9% to mid-November, while analysts want 15% more lung sales (SB1).
- My sum: 226 less 7 of trial hearts, plus 5% currency, plus 12% to 18% real growth, less 10M of early orders. That is about 248M to 261M, middle near 254M. The 18% is the first quarter of 2026 without trial hearts, against a normal quarter. The 12% is my guess for fewer US lung transplants.

I do not change the model. The quarter sits inside 2026, and 2027 is built from its own inputs, so the gap hardly moves the value.

**The line.** Good = SEK 256M or more, 13% growth. That is what the analysts need, and it is above all three of my cases (229, 241, 252), so reaching it would be real news. Take off any new one-time lease entry first.

**The chance.** The record alone says about 80% (seven of eight, with one more of each added for caution). My own sum says about 45% (middle 254, usual error 14M, my guess). Neither is enough alone: the record is against numbers collected days before each report, and this 256 is implied from a yearly figure and may be old. The share of orders taken early also counts against it. I use about 55%.

**By case: bear 45%, base 57%, bull 68%.** The cases differ mainly on the largest customer leaving in 2027 and on the FDA's heart decision. This report settles neither, so one quarter should move the odds less than TransMedics' yearly guide does (50, 68, 85).

**What came out** (same formulas as the model, only the case odds changed; computed after the lines above were written)

| | Odds bear / base / bull | Weighted value | Start buying | Word at 191.20 |
|---|---|---|---|---|
| Today | 39 / 36 / 25 | 170.7 | 152.5 to 203.3 | Start buying |
| Good, 55% | 32 / 38 / 30 | 192.0 | 171.2 to 228.2 | Start buying |
| Poor, 45% | 48 / 35 / 17 | 144.6 | 129.6 to 172.9 | Watch, 11% above |

The two values average back to 170.7. If the report says less about the cases (50, 55, 62%), a poor one gives a top of 187 and the word is Watch by 2%. If it says more (35, 60, 80%), a poor one gives a top of 144, 33% under the price, which is an Avoid.

**Half now or wait: wait.** On four report days with sales above consensus the share rose 2% to 7% (Q4 2024, Q1, Q3 and Q4 2025, from the Finwire table of 21 April 2026). At 7% more it would still be inside the good range. So waiting a month costs little, and it avoids a price above the range in the other 45%.

## Fourth quarter of 2026 rebuilt by driver (26 December 2026, inputs written before any new value was seen)

**Why.** The section above calls 254M likelier than the model's 241M, and gives 55% to a figure that all three cases missed. That was a contradiction. The model must hold my own best estimate. I knew today's value (170.7) and range (152.5 to 203.3), not the new ones.

Figures are SEK M. "Fixed" means average 2026 exchange rates. The fourth quarter's own rates add 6% to dollar sales and 2% to the rest.

| Line | Q4 2025 | Old base | Bear | **Base** | Bull | Reason |
|---|---|---|---|---|---|---|
| Largest customer, fixed | about 33 | 32 | 20 | **23** | 33 | Normal quarter is 33 (133 a year). Base: the 10 of early orders reverses in full. Bear: also 9% less, as US lungs. Bull: it keeps the stock for its own machine |
| Other lung testing with machines, fixed | about 40 | 46.6 | 44 | **52.8** | 59 | Base: the level of the first half (57 and 49). The old figure leaned on the slow summer quarter. US lungs down 9% eat the growth. Bear: 10% above a year ago. Bull: 12% above the first half |
| Cold lung fluid, reported | 58.8 | 56.1 | 59.9 | **62.9** | 65.4 | Local growth of -3%, 2% and 6%. PERFADEX grew 2% in the third quarter and 6% in nine months. The old base had it falling 9%, which was a mistake |
| Hearts outside the US, fixed | about 8 | 20.3 | 20.5 | **21.8** | 24.2 | Second and third quarters without the US trial were 23.0 and 20.5. Base is their middle, bull 5% above the better one |
| Liver, reported | 42.6 | 44.7 | 45 | **48.0** | 50.2 | Local growth 3%, 10%, 15%. The third quarter grew 10% |
| Kidney, reported | 18.7 | 22.2 | 21.2 | **23.0** | 25.1 | Local growth 10%, 19%, 30%. The third quarter grew 19% |
| Services, reported | 17.8 | 13.8 | 12.7 | **13.8** | 14.3 | Not changed |
| **All, about** | **226** | **241** | **228** | **250** | **277** | |

Built line by line, my best estimate is about 250M, not the 254M of the quick sum above. The quick sum used one growth rate for everything.

**What carries into 2027 and later.**

- **Early orders: nothing.** They only move 10M from one quarter to the one before. The customer's 2026 becomes 133M, not 143M. Its path from 2027 does not move, because that depends on when LungFX opens.
- **Other lung testing: nothing more.** 2027 already starts from the last four reported quarters and grows 20%. That is 55M a quarter, above the 52.8M here.
- **Cold fluid: yes, 3.2% in every later year and case.** The rule is this year's sales over this year's lungs. With the fourth quarter at 60.5M fixed it gives 31.0 thousand kronor a lung, against 30.07 before. I use 59.8M for the third quarter, not 68.2M, because the company says PERFADEX grew 2%.
- **Hearts, liver, kidney: nothing.** Their 2027 is built from centres, livers and kidneys, and lies above the new quarter's pace.

**The chance of 256M or more: 45%, was 55%.** With a middle near 250M and a usual error of 14M (my guess), the sum gives about one third. The record of seven beats in eight pulls up. By case: bear 35%, base 47%, bull 58%. That moves the odds as much as before. I do not read the three case figures as if each were certain: a company can lose its customer in 2027 and still have a good December.

**What came out** (computed after everything above was written)

| SEK per share, price 191.20 | Before | After |
|---|---|---|
| Sales, fourth quarter of 2026: bear / base / bull | 229 / 241 / 252 | 228 / 250 / 277 |
| Bear / base / bull value | 41 / 169 / 379 | 42 / 171 / 381 |
| Weighted value | 170.7 | 172.7 |
| Start buying | 152.5 to 203.3 | 154.2 to 205.6 |
| Buy more | 116.4 to 152.5 | 117.9 to 154.2 |
| Stricter test: weighted value, start buying | 164.9, 147.6 to 196.8 | 167.1, 149.5 to 199.3 |
| Good report: chance, start buying | 55%, 171.2 to 228.2 | 45%, 177.1 to 236.1 |
| Poor report: start buying | 129.6 to 172.9 | 135.5 to 180.6 |
| Word today / after good / after poor | Start buying / Start buying / Watch (11% above) | Start buying / Start buying / Watch (6% above) |

Almost all of the rise comes from cold fluid. The items that follow by rule were brought up to date: sale multiples (2.95 / 5.13 / 6.75 times sales in 2031), long-run margin (6.0 / 19.1 / 30%), share price path and new shares.

**Checks run again.** Case odds: the cuts are now 5.5% and 18.6% (18.9% before), and the count is the same, 104 / 97 / 66. Peers: the ratio of 0.91 uses only the peers' own figures, so it does not move. Four statements in the memo changed. An 11% discount rate no longer turns the word to Watch, by less than 1%, and 12% does. A US heart refusal gives Watch, 24% above the top, not Avoid. Base can sell at 3.7 times sales, not 3.9, and bear odds can reach 49%, not 47%, before the word is Watch.

**If the report says less or more about the cases.** With chances of 40, 45 and 52%, a poor report gives a top of 193 and the word stays Start buying, by 1%. With 25, 50 and 70% it gives 157, which is Watch, 22% above.

**Half now or wait: still wait**, but with less at stake. On report days with sales above consensus the share rose 2% to 7%, which would stay inside the good range. In the other 55% today's price is above the range.
