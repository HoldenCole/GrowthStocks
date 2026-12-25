# ALLO inputs and checks, 25 December 2026

Part 1 was written before the model was run for the first time. Later changes are in Part 3, each with its size. Money in US$ millions unless stated. Three figures are bear / base / bull. "Dossier" is `data/research.md`; numbers after F are rows of `data/processed/facts.csv`.

# Part 1. Every input and its reason, fixed before the first run

This part is left as it was written. Where Part 3 changes an input, Part 3 counts.

## Dates and enrolment

| Input | Value | Reason |
|---|---|---|
| Counted patients in March 2026 | 24 over 20 months, 1.2 a month | F159. The dropped arm is left out |
| Pace, monthly | From 3 in spring 2026, rising over 12 months to 5 / 7.5 / 11 | Sites rose from over 50 to over 85 and Asia opened. No count was given. ZUMA-7 took 359 people in about 21 months over 77 sites: 0.22 a site a month (ASCO Post, F185, registry). But it did not need a rare blood test. ALPHA3 at 9.8 a month on 90 sites is 0.11 a site, and it must screen 40 to 60 people a month. Bull is the company's own plan |
| Events | 87 for the main result, half at the early look | F132, F164. Half the watched patients relapse in 6 months (F133), about 30% never do soon (F212 to F216), risk halved by the cells |
| Early look at the end of | March 2028 / September 2027 / June 2027 | The pace above through the Enrol tab, plus time to clean and read data. Bull is guidance |
| Main result at the end of | September 2029 / December 2028 / June 2028 | Same. Bull is guidance, so one case assumes management delivers on time |
| From main result to first sale | 21 / 18 / 15 months | Management: review takes "at least a year, if not 18 months" (F134), after a filing. The blood test needs its own approval |

## Odds of the main trial

| Step | Points | Reason |
|---|---|---|
| Start: 6 of 11 | 55 | Controlled trials closest to this one, losers included. CAR-T against standard care in blood cancer: 4 of 5 won (ZUMA-7, TRANSFORM, KarMMa-3, CARTITUDE-4; BELINDA lost). Treating people in remission or on a blood test: 2 of 6 won (IMvigor011 and REMARC won; ALTAIR, DYNAMIC-III, PRELUDE and PILLAR-2 lost) |
| Donor cells, and 24 patients of proof where others had a full trial | -12 | No donor T-cell has won a controlled cancer trial. CAR-T drugs entering Phase 2 or earlier reach approval far less often (F345 to F347) |
| April 2026: DNA cleared in 7 of 12 against 2 of 12 | +10 | If the cells work (55% clear) this result is about 7 times likelier than if they half work (30% clear). But clearing DNA is not staying well, so I count a factor of 1.5 only. p = 0.089 |
| Weaker lasting effect in the 33 older patients | -6 | 24% still clear of cancer at a year. All also got ALLO-647, since dropped after a death. The death is not counted again |
| Relapse data are blinded | 0 | No news either way |
| **Base** | **47** | Bear 30, bull 65: about 17 points either side, the width of an honest range on 24 patients |

A separate sum (4,000 simulated trials, scratch file) gives 47% to 73% if the old lasting effect holds, 37% if it is weaker, and leaves out toxicity and a failed study. 47% sits at the cautious end of that.

| Input | Value | Reason |
|---|---|---|
| Share of wins that come at the early look | 8% / 18% / 28% | Needs a risk cut near 60% (F165). ZUMA-7 reached 0.40. Management: only "overwhelming" benefit counts |
| Chance the trial or the board stops at the early look | 20% / 8% / 3% | The safety board could stop it; Caribou's board stopped over money in October 2026 with drugs that worked. No rule for stopping is disclosed |
| Chance of approval after a win | 75% / 82% / 90% | Cancer drugs filed: 92% (BIO). But 42% of recent decisions on cell and gene drugs were first refusals, mostly over manufacturing. The company says more plant work is needed, and the test needs approval |

## Patients at full use (US)

| Step | Value | Reason |
|---|---|---|
| New cases a year | 24,000 / 28,000 / 31,000 | SEER study: 28,800 in 2023, 30,800 by 2032 (AJMC). SEER's 5.6 per 100,000 is about 19,000 |
| Finish first treatment in remission | 53% / 57% / 62% | 23% of older patients got no treatment (SEER-Medicare, 2000 to 2007), others stop early; 74% to 78% of trial patients end in complete response (POLARIX) |
| Get the blood test | 45% / 65% / 80% | 10% to 20% now. 83% of 152 doctors say they would if it changed care (F230 to F232) |
| Test positive | 21.3% before new drugs | 426 patients in three studies (F211 to F216) |
| Fewer positives because first treatment gets better | -35% / -20% / -8% | Epkinly with R-CHOP cut progression by half (F206). If half of patients get such a drug the cut is about 25%. Management says 5% to 10% |
| Fit enough | 85% / 90% / 90% | One doctor's view: about 10% too frail |
| Treated at once, not watched | 45% / 68% / 78% | 75% of surveyed doctors say they would. Today 15% to 20% of eligible patients are offered CAR-T |
| Of those, cema-cel rather than Breyanzi or an antibody | 35% / 58% / 75% | Breyanzi is in test in the same patients with the same blood test. Shelf-ready and outpatient use favour cema-cel |
| Years from launch to full use | 6 / 6 / 5 | Breyanzi took 4 years to $1.4B, Yescarta 5 to 8 |
| Europe: patients against the US, start | 20%, 18 months later / 45%, 12 months / 60%, 9 months | Similar number of cases, slower payers. Filing plan not agreed |

## Price and cost

| Input | Value | Reason |
|---|---|---|
| Net US price a dose, 2030 | $0.42M / $0.50M / $0.55M, growing 0% / 1.5% / 2% | Medicare pays $0.56M to $0.61M for patient-made cells (F264 to F266), lists are $0.50M to $0.59M. Management says "ballpark" |
| Net European price | $0.27M / $0.33M / $0.38M | Lower than the US. No net price found |
| Royalties and milestone partners, US | 21% / 17% / 15.5% | Servier low tens to mid-teens, Pfizer single digit (CD19 is a covered target), CIRM low single digit up to nine times the grant |
| Allogene's part of European sales, through a partner | 12% / 18% / 22% | After Servier's 10% and Pfizer. It cannot pay for a European sales force |
| Making and shipping a dose | $0.07M / $0.045M / $0.03M, plus $28M / $25M / $30M a year for the plant | Company target $0.01M to $0.02M (secondary). The 10-K says it cannot be estimated. I add transport, tests, failed batches |
| Paid to Servier and Pfizer on approval | $98M / $68M / $68M, then $26M a year later | 60m euros left for the first use at 1.0695, Pfizer $30M or $60M a target. Split over time is my guess |

## Spending

| Input | Value | Reason |
|---|---|---|
| Cash costs before the result | Q4 2026: 43.5. 2027: 165 / 168 / 175. 2028: 155 / 162 / 165. 2029: 140 | Third quarter 2026: about 44 a quarter without share pay and depreciation. This leaves about 37 of free cash at the end of 2028 in base, matching "into the first quarter of 2029" |
| Yearly cash costs between a win and first sale | 150 / 180 / 220 | Trial follow-up, plant work and filing, sales team. Judgment |
| Yearly cash costs once on sale | 120 / 172 / 260, plus 2.5% a year | Iovance spends about 350 on research, selling and overhead. One drug, fewer centres than a personal product |
| Share pay | 22 in 2027, 20 in 2028, then 20 / 24 / 32 | Guidance 35 for 2026, inflated by the change of chief. Awards already granted are counted as shares, so half of 2027 counts as cost |
| Interest on cash | 3.8% | 4.8 in the third quarter on about 415 |

## Cash back and closing

| Input | Value | Reason |
|---|---|---|
| Staff, trials and other bills in a closing | 45 / 40 / 35 | Caribou guides to $15M to $19M for staff and two small trials. Allogene has 152 people, a 220-patient trial, a $4.3M solar exit fee |
| Price of leaving the leases | 100% / 85% / 60% of the lease debt on that day | Cargo paid $35.8M (secondary) to leave a lease with $29.4M of debt. Newark is a special building |
| Unpaid bills settled | 29.6 | Balance sheet, 30 September 2026: liabilities 118.8 less leases 76.9 less 12.2 other |
| Board closes at once, not a year later | 40% | Caribou has set no date. Cargo paid out; Atea refused a bid and spent on |
| Yearly spending if it waits | 50 | Judgment |
| Price for what is left (ALLO-329, plant) | 0 / 8 / 20 | Owners without an approved product got 0 to 12 (IMTX folder, ten owners) |

## New shares

| Input | Value | Reason |
|---|---|---|
| Shares today | 365.5M | F29 |
| Options | 37.9M at $5.43, counted only above the strike | F19, F20 |
| Sale in the first half of 2027 at today's price | 25 / 15 / 0 | $135M programme open. Cash is enough until the early look, so small |
| Sale before the main result, at the case's own value | 140 in Q3 2028 / 70 in Q2 2028 / 0 | Needed to reach the result. If the case is worth less than the money needed, nobody buys and the company closes |
| Discount and fees | 20% / 15% / 10% | April 2026: $2.00 against $2.17 the day before and $3.06 three days before, plus 6.2% fees |
| Lowest cash | 50 | About one quarter |

## Buyers

| Input | Value | Reason |
|---|---|---|
| Chance of a good buyer soon after a win | 8% / 25% / 42% | Late-stage blood cancer cell companies: Kite and Arcellx bought; Autolus, Legend, Atara, Gamida, 2seventy (sold cheaply later) and bluebird not. 2 of 8 |
| What a good buyer pays | 100% of what the drug is worth to it in that case | It drops most overhead and sells Europe itself. Never outside 55 (Tecelra) to 7,800 (Arcellx) |
| Sale from weakness | 60% find a buyer, who pays 50% of that worth | Ten owners, IMTX folder |
| ALLO-329, autoimmune, value today | 0 / 20 / 70 | 18 patients. Sales of 0 / 500 / 1,200 in the mid-2030s x 10% to 15% odds x 15% to 20% kept, discounted. Counted once: here if it goes on, in the price of leftovers if it closes |
| ALLO-316, Overland stake | 0 | 5 of 20 responded, dangerous overreaction in 36%, no partner. Overland paid nothing |

## After 2036, rates and weights

| Input | Value | Reason |
|---|---|---|
| Discount rate | 11% | Same as other one-drug companies on this list. Trial risk sits in the odds |
| Sales growth in 2037, fading to | 1.5% to 1.5% / 3.5% to 2% / 5% to 2% | Full use is reached. Patent dates were not found |
| Operating margin after 2036, alone | 8% / 24% / 35% | One product, about 20% of sales in royalties |
| Same for a buyer | 22% / 40% / 46% | Overhead shared |
| Price to sales at the end of 2036 | 1.7 / 3.4 / 5.0 | Five peers: 1.9, 2.4, 3.4, 6.8, 19.7. Middle 3.4 |
| Old tax losses that can be used | 600 | $1,121M federal at end 2025, plus 2026. Share sales on this scale limit them (section 382). I take about half |
| Weights | 38% / 44% / 18% | Bear: donor cells have failed two peers this year for lack of money, and enrolment must rise several times. Bull: 3 of 9 approved cell therapies passed $1B within five years, and here timing and trial must work too. I would give 20% before the big idea takes its part |
| Big idea | $3.5B of sales in 2038, 38% margin, 15 times profit, 560M shares, odds 1.5% | The company's own picture is $3.0B to $4.5B. No cell therapy has got there. Chance: 36% approval x 1 in 11 (none of nine so far) x half (still owned by today's holders). It comes out of the bull |

## Signal rule
As written in `shared/MODEL_GUIDE.md`. Whatever comes out stands.

# Part 2. Checks against filings and other sources

## Seventeen ties, SEC data file against what the model uses (US$ millions)

Left: `shared/data/raw/facts_ALLO.json`, the company's tagged numbers at the SEC. Right: `data/processed/facts.csv`, which feeds `inputs.py` and the history tabs.

| Item | SEC data | Used | Ties |
|---|---|---|---|
| Cash, 30 Sept 2026 | 29.270 | 29.27 (F45) | yes |
| Restricted cash, long part | 10.292 | 10.292 (F50) | yes |
| Total assets | 511.320 | 511.32 | yes |
| Total liabilities | 118.768 | 118.768 (F68) | yes |
| Equity | 392.552 | 392.552 (F69) | yes |
| Lease liability | 76.936 | 76.936 (F53) | yes |
| Common shares, 30 Sept 2026 | 346.280M | 346.28M (F12). The model uses the later cover count, 346.467M | yes |
| Research cost, nine months 2026 | 104.658 | 104.66 (F87) | yes |
| Overhead, nine months 2026 | 47.787 | 47.79 (F88) | yes |
| Operating loss, nine months 2026 | -147.805 | -147.81 (F89) | yes |
| Net loss, nine months 2026 | -135.653 | -135.65 (F90) | yes |
| Net loss, 2025 | -190.886 | -190.89 (F84) | yes |
| Operating cash flow, nine months 2026 | -81.027 | -81.03 (F91) | yes |
| Operating cash flow, 2025 | -149.246 | -149.25 (F85) | yes |
| Share pay, nine months 2026 | 27.735 | 27.73 (F92) | yes |
| Assets = liabilities + equity, 30 Sept 2026 | 511.320 | 118.768 + 392.552 = 511.320 | yes |
| Cash and investments | not tagged as one line | 29.270 + 263.688 + 95.915 = 388.873 (F45 to F48, balance sheet page R2) | yes |

The Hist8 tab rebuilds the last eight quarters and five years: operating result, net result, change in cash, and both sides of the balance sheet. All differences are zero.

Guidance: costs of 225 for 2026, of which 35 share pay (F117, F118). Nine months were 152.4, so the fourth quarter is 72.6. The model has 57.6 in the statements, because it follows the cash guide of 165 (F116). The two guides do not meet. The difference is not explained in a filing.

## Where the trial evidence was read

| Claim | Link | Depth |
|---|---|---|
| ZUMA-7 won, risk 0.40 | https://ascopost.com/articles/2022/05-may/axicabtagene-ciloleucel-quadruples-event-free-survival-in-large-b-cell-lymphoma/ | page read |
| TRANSFORM won, 0.35 | ASCO Post, February 2022, link in the Odds tab | page read |
| KarMMa-3 won, 0.49 | ASCO Post, February 2023, link in the Odds tab | page read |
| CARTITUDE-4 won, 0.26 | https://discovery.ucl.ac.uk/10187260/1/nejmoa2303379.pdf | page read |
| BELINDA lost, 1.07 | https://pubmed.ncbi.nlm.nih.gov/34904798/ | page read |
| IMvigor011 won | ASCO Post, October 2025, link in the Odds tab | page read |
| REMARC won | https://cancernetwork.com/view/maintenance-lenalidomide-delayed-progression-after-r-chop-dlbcl | page read |
| ALTAIR lost, 0.79, p 0.107 | https://targetedonc.com/view/trifluridine-tipiracil-demonstrates-numerically-improved-dfs-after-resection-in-ctdna-crc | page read |
| DYNAMIC-III lost | https://researchers.mq.edu.au/en/publications/circulating-tumor-dna-guided-adjuvant-therapy-in-locally-advanced/ | page read |
| PRELUDE lost, 0.92 | https://lymphomahub.com/medical-information/dlbcl-at-high-risk-of-recurrence-after-r-chop-no-improvement-in-dfs-with-enzastaurin-versus-placebo | page read |
| PILLAR-2 lost, 77.8% against 77.0% at two years | none opened | **search summary only** |
| Caribou: cash 94.8, 108.04M shares, liabilities 46.4, closing cost 15 to 19 | https://www.sec.gov/Archives/edgar/data/0001619856/000161985626000061/crbu-20260930.htm | page read |
| Cargo paid about 36.4 to leave a lease | https://panabee.com/news/cargo-therapeutics-pays-nearly-36-4-million-to-exit-major-lease-amid-strategic-review | page read, secondary |
| Nasdaq and reverse splits | https://www.nortonrosefulbright.com/en-us/insights/publications/2025/03/new-nasdaq-and-nyse-rules-on-use-of-reverse-stock-splits | page read |
| 71% of stocks fell in the year after a reverse split, middle fall 39%, 2012 to 2026 | none opened | **search summary only** |

The registry's history pages refused access (403) and one PubMed page asked for a browser check. I did not work around either.

## Other checks run

- `independent_check.py`: the whole valuation again in plain Python, without the workbook. The Checks tab compares it with Excel for each case, the ranges, the outcomes and the tests, within 0.0005.
- Outcomes in every case add up to 100%. With all groups tied together, the strict sum gives the weighted value back.
- Enrolment sum by month: at 9.8 a month from now on, 87 events come in January 2028 and the trial is full in October 2027. Rising to 8 a month, July and June 2028. Rising to 5 a month, May and September 2029.
- Cross-check on the bull weight: 3 of 7 approved CAR-T drugs in blood cancer passed $1B a year (43%). My bull and big idea are 41% to 43% of my chance of approval, depending on whether the big idea is counted on top. With all nine approved cell therapies (33%) the bull weight would be about 13% and the signal Watch.

# Part 3. Changes after the first run

Kept in order. Sizes are on the weighted value per share, without the big idea.

| No. | Change | Before | After | Why |
|---|---|---|---|---|
| 0 | First run | | $0.688 | bear 0.020, base 0.108, bull 3.513 |
| 1 | Second share sale was a fixed 140 / 70 / 0. Now a rule: only what is missing to reach the lowest cash. Bear about 90, base 0, bull 0 | 0.688 | 0.734 | Base had enough cash without it. The sale only paid landlords and suppliers in a failure. **This change helps the value.** |
| 2 | Fourth-quarter 2026 research cost 35 to 39.5 | 0.734 | about 0.729 | Costs did not fit the cash guide of 165 for the year |
| 3 | New shares to staff, 4% a year until the result | about 0.729 | 0.710 | Part 1 promised share pay as a cost before the result. The code had left it out |
| 4 | Sale in the first half of 2027: 25 / 15 / 0 becomes 15 in every case | 0.710 | 0.680 | On that day nobody knows which case is true, so the sale cannot differ by case |
| 5 | Big idea odds 1.5% to 1.2% | fair value | about 0.03 lower | I had typed a 36% chance of approval. The model gives 26.4% |
| 6 | Depreciation in 2031 to 2036, statements only | 0.680 | 0.680 | It was larger than the plant that is left |

The steps were run again one by one in a scratch script. With each step added in order, and with each one undone alone:

| | Weighted | Start buying | Signal at $0.747 |
|---|---|---|---|
| First run, rebuilt | 0.687 | 0.70 to 0.93 | Start buying |
| After 1 | 0.734 | 0.73 to 0.98 | Start buying |
| After 2 | 0.729 | 0.72 to 0.98 | Start buying |
| After 3 | 0.710 | 0.71 to 0.96 | Start buying |
| After 4 | 0.680 | 0.68 to 0.92 | Start buying |
| **After 5, final** | **0.680** | **0.66 to 0.89** | **Start buying** |
| 1 undone alone | 0.636 | 0.63 to 0.84 | Start buying |
| 2 undone alone | 0.684 | 0.66 to 0.89 | Start buying |
| 3 undone alone | 0.699 | 0.67 to 0.91 | Start buying |
| 4 undone alone | 0.710 | 0.68 to 0.92 | Start buying |
| 5 undone alone | 0.680 | 0.68 to 0.92 | Start buying |

No change made the signal. The bull weight can: at 13.9% or less it becomes Watch. The first run rebuilt gives 0.687 against 0.688 on the day. The last cent-fraction comes from small fixes to the cash path that were not logged one by one.

# Part 4. Revision after the review, written before the revised run

Written 25 December 2026, after `data/skeptic_raw.md` and before any run with these inputs. All changes go in together and are run once. Whatever comes out stands. Values not listed here do not change.

## The rule for the bull weight, stated before counting

*Correction, second review: this heading claims too much. See Part 6, "The list". The three winners were already known from Parts 1 and 2. Only the bottom number was open.*

One list now serves the bull case and the big idea. The question it answers: of the cell therapies that got approved, how many sold what my bull case needs?

1. **In:** every cell therapy the FDA has approved for people with a blood cancer, whether made from the patient or from a donor. Blood cancer, because the clinics, payers and doctors are the same. US approval, because about three quarters of my sales are there.
2. **Long enough on sale:** at least two full calendar years by the end of 2026. All three winners sold over $360M in their second or third full year, so a slow start shows by then.
3. **Pass:** $1.2B of sales in one year within six full years. That is what the bull needs.
4. **Out:** drugs that never reached the market. They count once, in the odds of a win and of approval. Drugs for solid tumours, and donor cells for other illnesses, are out because buyers and doctors differ.

| Approved for blood cancer | Full years on sale | Best year, $M | Pass |
|---|---|---|---|
| Kymriah | 9 | 587 (2021) | no |
| Yescarta | 9 | 1,498 in full year 6, 1,570 in 2024 | yes |
| Tecartus | 6 | 403 (2024) | no |
| Breyanzi | 5 | 1,358 (2025), 1,422 in nine months of 2026 | yes |
| Abecma | 5 | 472 (2023) | no |
| Carvykti | 4 | about 2,519 in the last four quarters | yes |
| Aucatzyl | 2 | about 160 guided for 2026 | no, far under the winners' pace |
| Omisirge, donor cells | 3 | no figure found. Its owner went to its lender | no |

**3 of 8, 37.5%.** Left out by rule 2: Zenddmya (approved 22 December 2026).

Other fair counts: CAR-T drugs only, 3 of 7 (43%). The nine of the IMTX list, 3 of 9 (33%). The reviewer's 11, with solid tumours and Ryoncil, 3 of 11 (27%).

**From the list to a weight.** The bull must hold 37.5% of my chance of approval. That chance was 26.4% in the last run, and 56.7% in the bull itself. 37.5% x 26.4 / 56.7 = 17.5%. I round down to **17%**, because all three winners were sold by very large companies. The same sum gives 20% for 3 of 7, 16% for 3 of 9 and 13% for 3 of 11 (12.7%).

## Inputs that change

| Input | Before | After | Reason |
|---|---|---|---|
| Weights | 38 / 44 / 18 | 38 / 45 / 17 | The list above |
| Big idea | 1.2% | **dropped, 0%** | Its size is the company's own "illustrative" picture. Its odds are 26% x 1/11 x 1/2, and the last two numbers have no source. It is shown as a test only. In that test it takes its place in the same list, so the bull falls to 15%: (37.5% x 26.4 - 1.2) / 56.7 |
| Main result | Sept 2029 / Dec 2028 / June 2028 | **Dec 2029 / March 2029 / June 2028** | Company record: in March 2025 it guided to the main result around the end of 2026. In April 2026 that became mid-2028, 18 months later. Trials like it: about one randomised trial in five ends on time. Among industry trials that ran late the middle delay is 9 months (JAMA Network Open study, 2023). Bull: on time, at a 17% weight against one in five. Base: 9 months late. Bear: the company's own 18 months again. The weighted slip is 11 months, before 8 |
| Early look | March 2028 / Sept 2027 / June 2027 | March 2028 / **Dec 2027** / June 2027 | The enrolment sum with the new pace: February 2028 and October 2027, plus one to three months |
| Patients a month, later | 5 / 7.5 / 11 | **4 / 6 / 11** | The pace that gives those dates in the Enrol tab |
| Quarter of a second share sale | Q3 2028 / Q2 2028 / Q1 2028 | Q4 2028 / Q3 2028 / Q1 2028 | About two quarters before the money is needed |
| Spending before the result, from 2028 | research 121 / 126, then 107 / 126; overhead 34 / 36, then 33 / 36 (bear / base) | 2028: **97 / 113** and **30 / 33**. From 2029: **86 / 107** and **28 / 33** | In favour of the shares. A board that sees a delay saves. This one did: staff cut 28% in May 2025, and cash used fell from $52.9M in 1Q25 to $29.7M in 3Q25, 44% less. I take 10% to 15% in base and 20% in bear, because the trial must go on. Bull keeps its plan |
| Years from launch to full use | 6 / 6 / 5 | 6 / **5** / **4** | In favour of the shares. The Carvykti fact was wrong in my draft: it sold about $2.5B in four quarters, not under $2B. Winners reached $1.2B after about 5, 4 and 2.5 full years, 3.8 on average. Kymriah, Tecartus and Abecma peaked in full years 2 to 4. I add one to two years in base because the blood test must spread first |
| US royalties | 21% / 17% / 15.5% | **22% / 19% / 17%** | The dossier's own sum: 11 to 15 for Servier, single digits for Pfizer, low single digits for California. Middle 19 to 20 |
| List for the trial odds | 6 of 11, 55% | 7 of 13, 54% | COBRA stopped early (3 of 7 watched cleared, 1 of 9 treated). E1910 won (risk of death 0.41). Both search summaries |
| Donor cells and thin proof | -12 points | -11 points | The small sample counted twice in part, here and in the +10. Base odds stay **47%** |

## What I looked at and left

- **Net price, $0.50M.** The reviewer divides Yescarta's sales by its patients and gets $403,000 worldwide. But Medicare pays $562,501, which is built on the average selling price in the US. I keep it.
- **Cost of a dose, 75% share in the bull.** No new evidence. Both are in the tests.
- **A 5% chance that the board closes now.** The reviewer found no board that closed in the middle of a deciding trial with good early data. Nor did I. On 15 December the board also changed its rules on holders' nominations. Not added.
- **Base equity after a win.** Low, the reviewer says. The price is what the drug is worth in that case, so faster use lifts it by itself.
- **Bull size.** At $1.4B it is near the smallest of the three winners. It is limited by the number of patients, not by the list.
- **Selling shares at each case's own value.** Kept, as the task asks.

## Sources read for the revision

| Claim | Link | Depth |
|---|---|---|
| Carvykti $710M in 3Q26, up 36%. Legend's own half of nine months fits 597 and 657 in the two quarters before | https://www.sec.gov/Archives/edgar/data/0001801198/000180119826000026/a991earningsreleaseq32026.htm | page read; 555, 597 and 657 from the reviewer's search |
| March 2025: early look first half 2026, main result around the end of 2026, filing in 2027 | https://uk.investing.com/news/transcripts/earnings-call-transcript-allogenes-q4-2024-earnings-beat-expectations-93CH-3979281 | page read |
| One trial in five on time, median delay 12.2 months, industry trials 9.1 | https://pmc.ncbi.nlm.nih.gov/articles/PMC9857498/ | **search summary only**, the page asked for a browser check |
| 582 breast cancer trials: 70% late | ESMO Asia 2023, abstract 21P | **search summary only** |
| Aucatzyl about $160M for 2026 | https://www.sec.gov/Archives/edgar/data/0001730463/000173046326000156/autlex-991pr211226.htm | search summary of the filing |
| E1910, COBRA | ascopost.com, July 2024; onclive.com and cancernetwork.com, January 2024 | **search summary only** |
| New bylaws, 15 December 2026 | https://www.sec.gov/Archives/edgar/data/1737287/000119312526501282/d131223d8k.htm | page read. No reason is given in the filing |
| Yearly sales of the other therapies | `companies/IMTX/data/research.md`, launches table; `data/processed/facts.csv` | as sourced there |

# Part 5. What the revised run gave

One run, no input changed after it. The value per case is $0.02 / $0.17 / $3.49, weighted $0.68. Start buying $0.541 to $0.752, buy more $0.406 to $0.541. At $0.747 the word is Start buying, by half a cent.

Below, "big idea dropped" is the first draft without the idea. Each change is then added alone to that.

| Step | Weighted | Top of start range | Word |
|---|---|---|---|
| First draft, big idea counted | 0.680 | 0.889 | Start buying |
| Big idea dropped | 0.680 | 0.751 | Start buying |
| Plus later dates | 0.637 | 0.705 | Watch |
| Plus weights 38 / 45 / 17 | 0.649 | 0.717 | Watch |
| Plus higher royalties | 0.671 | 0.741 | Watch |
| Plus saving during a delay | 0.684 | 0.756 | Start buying |
| Plus faster launch | 0.742 | 0.821 | Start buying |
| **All together** | **0.679** | **0.752** | **Start buying** |

Each change undone alone from the final model:

| Undone | Weighted | Top | Word |
|---|---|---|---|
| Dates | 0.705 | 0.779 | Start buying |
| Weights | 0.712 | 0.789 | Start buying |
| Royalties | 0.687 | 0.761 | Start buying |
| Saving during a delay | 0.658 | 0.730 | Watch |
| Faster launch | 0.618 | 0.683 | Watch |

So the word rests on two changes in favour of the shares that the reviewer did not ask for: the faster launch and the saving. The evidence for both is in Part 4. A reader who rejects either gets Watch.

The list for the trial odds changed (7 of 13) but the odds did not, so it moves nothing.

**Partial links.** Each group of inputs follows one common case with the chance shown, and is drawn alone otherwise. The reviewer used the first draft's inputs and got somewhat higher values in the middle.

| Link | Weighted | Start buying |
|---|---|---|
| 0 | 0.228 | 0.18 to 0.25 |
| 0.25 | 0.253 | 0.20 to 0.28 |
| 0.5 | 0.330 | 0.26 to 0.37 |
| 0.75 | 0.469 | 0.37 to 0.52 |
| 1 | 0.679 | 0.54 to 0.75 |

# Part 6. Second revision, written before its run

Written 25 December 2026, after `data/skeptic_raw_2.md` and before any run with these inputs or this code. All changes go in together and are run once. Whatever word comes out stands. Values not listed do not change.

## Inputs that change

| Input | Before | After | Reason | Helps or hurts |
|---|---|---|---|---|
| Years to full use when Allogene sells alone | 6 / 5 / 4, the same as a large buyer | **6 / 5 / 6**. A buyer keeps 6 / 5 / 4 | The best launch of a cell therapy by a small company is Amtagvi: about $104M in 2024, $220M in 2025 and about $350M in 2026. Aucatzyl: 74, then about 160. Carvykti was sold half and half with Johnson & Johnson. My bull alone sold 175, 482 and 813 in its first three years, more than twice Amtagvi in year three. At six years it is about 540, still half as much again, and it passes $1.2B in about its sixth full year, which is where my list draws the line. My base alone (48, 128, 215) is already slower than both small companies, so it stays | Hurts |
| Saving during a delay | base 10% in 2028 and 14% after, bear about 18% | **unchanged** | What this board did: in the five quarters after the cut of May 2025, cash used was 29.7, 27.6, 36.6 (without the $23.7M from escrow), 32.0 and 36.1, or 32.4 on average. The two quarters before the cut averaged 44.8. That is 28% less, for five quarters, as long as the saving lasts in my base. I count half of that rate or less, because plant work must grow before a filing and the easy cuts are made. The 10-Q of November 2026 says costs "will continue to increase", which speaks of the plan before a new delay. The cut of 22% in January 2024 came with dropped trials, not with a delay, so I do not lean on it. Fewer patients: 2027 already has 132 in base against 138 in bull. Tests show half and none | Neither |
| Weights | 38 / 45 / 17 | **38.0 / 44.7 / 17.3** | 3 of 8, not rounded. The slower launch alone now carries the point about large owners. Counting it in the weight too would be twice. The sum: if the bull holds 37.5% of my chance of approval, and approvals are 56.7% in bull, 35.5% in base and 1.4% in bear, the bull weighs 17.3%. My 17.5% used an older total | Helps |
| Share sale before the early look | $15M | **$30M** | Cash plan by date: without any sale, base has about $22M left at the main result in March 2029 and needs 50, so $28M is missing. The auditor looks twelve months ahead in March 2028, so the money must be found in 2027. Habit: outside its two big offerings the company sold $5.7M, 13.4, 5.1, 2.9, 7.9, 20.6, 0 and 0 a quarter from late 2024 to September 2026 (`accounts.csv`), $7M on average, so about $28M in the four quarters of 2027. Both give about 30. On that day nobody knows which case is true, so all cases sell the same. Whatever is still missing is sold later, at the case's own value. Tests show 15, 50 and 100 | Hurts |
| Price of that sale | today's price less 20% / 15% / 10% | **25% under today's price in every case, about $0.56** | The stock is under $1, so a reverse split is likely in 2027. Cases, price three months after the split against one month before it: Adicet (donor cells, December 2025) -34%, Atara (donor cells, June 2024) -54%, bluebird (December 2024) -50%, Rallybio (February 2026) +151% after a merger. Atara then sold $36M of shares at $8.25, 52% under its price a month before the split. The middle is -42%. A split needs a vote and may come after the sale, so I count half of it, 22%, plus 3% in fees. The split itself changes no value. A study of 1,600 splits found 15.6% worse than other stocks in a year, and one on biotech alone found gains, both search summaries | Hurts |
| Early look, base | December 2027 | **September 2027** | The corrected enrolment sum, below | Helps |
| The board at the early look | goes on in every case unless the safety board stops it | **closes when closing pays holders more** | The house rule: a board takes the best route open to it. After "carry on" each case compares closing on that day with going on | Helps |

## The enrolment sum, corrected

The tab gave the six-month middle time to relapse to the 70% who relapse. Management says it of the whole watched group. If 30% never relapse, the others must relapse with a middle time of 3.3 months: 70% x (1 - 2^(-6/3.32)) = 50%.

| Patients a month | Half the events | All 87 events |
|---|---|---|
| 4, bear | November 2027 (was February 2028) | June 2029 (was October 2029) |
| 6, base | July 2027 (was November 2027) | August 2028 (was December 2028) |
| 11, bull | April 2027 (was July 2027) | December 2027 (was March 2028) |

At 11 a month the last event falls in December 2027, the date the registry gives. The company's result is mid-2028, so it leaves about six months between the two, and about two months at the early look. The same gaps give: bear early look January 2028 and result December 2029, base September 2027 and February 2029. **So the main results stay at December 2029, March 2029 and June 2028. Only the base early look moves, one quarter sooner.** In the last run base had its early look one month after half the events and its main result three months after the last one. Those gaps were too short, and the relapse sum was too slow. The two errors cancelled.

## The list

**What I said wrongly.** I wrote that the rule was fixed before counting. Part 1 already had 3 of 9 and Part 2 had 3 of 7. I knew the three winners. Any bar from $0.6B to $1.3B passes the same three. What the rule settles is only the bottom number. 3 of 8 stays because it lies between the fair counts, 3 of 7 and 3 of 9. Eight drugs leave an error of about 17 points on the share, or about 8 points on the weight. **The list cannot tell 16% from 18%, and the word turns inside that gap.**

## The strict test

**What was wrong.** The strict test drew bull patients at 17% and bull price at another 17%. My own list says 3 of 8 approved drugs sell what the bull needs, and sales are patients times price. The README ties inputs that share a real cause.

- **Tied now:** patients, launch, price and the chance of a buyer. Price is in because the list measures sales, not patients. Buyers are in because they come for drugs that sell: Kite and Arcellx had strong sellers and were bought, and of the owners of weak sellers (Autolus, Gamida, 2seventy, bluebird) none was bought at a high price near a win. Legend had a strong seller and a partner instead.
- **Odds for that group:** by the list, 3 of 8 at the bull level (Yescarta, Breyanzi, Carvykti), 3 of 8 at the base level (Kymriah, Tecartus, Abecma) and 2 of 8 at the bear level (Aucatzyl, Omisirge). These odds hold once a drug is approved, and these inputs only matter then.
- **Still apart, at the case odds:** evidence, dates with spending, royalties with the cost of a dose, the autoimmune drug, closing and share sale costs. Royalties are in contracts and the cost of a dose is in the plant. I found no cause that ties them to sales.

## How I show the odds after this change

If the board closes after "carry on" in a case, that case can no longer win at the main result. The value counts that. The chance of a win that I print is the chance **if the trial is run to its end**, because that is the question about the drug. The memo also gives the chance that the board closes first.

## Looked at and left

- **Bull on time.** Slightly kind, the reviewer says. One case must hold the company's own plan, and one trial in five ends on time. Shown as a test.
- **Shares after a win** at the case's own value less a discount. The house rule asks for it. A sale 25% under value is a test.
- **Base sooner by a quarter.** The corrected sum is right, but so is the six-month gap. Not moved.

## Sources read for this revision

| Claim | Link | Depth |
|---|---|---|
| Amtagvi $220M in 2025, up 112%. 2024 worked out from that | https://www.barchart.com/story/news/384328/iovance-biotherapeutics-highlights-strong-fourth-quarter-and-full-year-2025-results-business-achievements-and-corporate-updates | **search summary only**. The company's site refused me and I left it |
| Amtagvi about $60M and $91M in the first two quarters of 2026. Company guide of $410M to $420M for 2026 with Proleukin | https://www.barchart.com/story/news/3688105/iovance-biotherapeutics-reports-record-second-quarter-2026-revenue-of-99m-business-achievements-and-corporate-updates ; https://finviz.com/news/396623/iovance-raises-2026-revenue-guidance-to-410-million-420-million | **search summary only**. $350M for the year is my estimate |
| Staff cuts of January 2024 and May 2025 | https://www.biopharmadive.com/news/allogene-restructuring-strategy-car-t-lymphoma-trial/703643/ ; https://www.fiercebiotech.com/biotech/allogene-lays-28-staff-extend-runway-amid-delays-car-t-updates | **search summary only**. The second is also in the 10-Q |
| Prices around four reverse splits | stockanalysis.com price history of ACET, ATRA, BLUE, RLYB, adjusted for splits | data read |
| Atara sold $36M at $8.25, September 2024 | https://uk.investing.com/news/company-news/atara-biotherapeutics-secures-36-million-in-stock-sale-93CH-3676977 | **search summary only** |
| Studies of reverse splits | stern.nyu.edu (Klein and Rosenfeld); sciencegate.app, biotech study | **search summary only** |

# Part 7. What the second revised run gave

One run, no input changed after it. Bear $0.08, base $0.28, bull $2.98, weighted $0.673. Start buying $0.552 to $0.736, buy more $0.420 to $0.552. At $0.747 the word is **Watch**, by one cent.

| Change from the last version | Top, that change added alone | Top, that change undone alone from the final model |
|---|---|---|
| Nothing changed: the last version, rebuilt with the new code | 0.752 | |
| Bull alone takes six years, not four | 0.686 | 0.798 |
| Bull weight 17.3%, not 17% | 0.763 | 0.727 |
| Share sale of $30M, not 15 | 0.736 | 0.750 |
| Sale at 25% under today's price | 0.744 | 0.750 |
| Base early look one quarter sooner | 0.759 | 0.696 |
| The board may close after "carry on" | 0.771 | 0.676 |
| **All together** | | **0.736** |

Three changes help and three hurt. The word turns on any of these undone alone: the slower launch, the size of the sale or its price (all to Start buying).

**The saving in a delay stayed.** Half of it gives a top of $0.733 and none $0.731. It matters less than before, because the board now closes first in bear and base.

**Closing after "carry on".** That day it pays $0.087 a share in bear against nothing, $0.259 in base against $0.159, and $0.41 in bull against $2.67. So bear and base close. This is worth 6 cents of the top, a good part of it because the base look is a quarter sooner. No board that did this was found, so it leans in favour of the shares. The chance of a win that the value counts falls to 15%. If the trial is run to its end it stays 31%, and the chance of approval 26%.

**Mixes of the open choices.** 216 runs: four bull weights, bull alone 0, 1 or 2 years slower than a buyer, saving full, half or none, share sale of 15, 30 or 50, board may close or not. Each mix counts once, which is not a probability.

| Bull weight | Say Start buying | Top, low to high |
|---|---|---|
| 12.1%, 3 of 11 | 0 of 54 | 0.49 to 0.63 |
| 15.1%, 3 of 9 | 0 of 54 | 0.57 to 0.74 |
| 17.3%, 3 of 8 | 20 of 54 | 0.64 to 0.82 |
| 20.3%, 3 of 7 | 51 of 54 | 0.72 to 0.92 |
| All | 71 of 216 | |

**Partial links**, with the sales group drawn by the list when it is drawn alone:

| Link | Weighted | Start buying |
|---|---|---|
| 0, the strict value | 0.605 | 0.50 to 0.66 |
| 0.25 | 0.571 | 0.47 to 0.62 |
| 0.5 | 0.570 | 0.47 to 0.62 |
| 0.75 | 0.603 | 0.49 to 0.66 |
| 1, the headline | 0.673 | 0.55 to 0.74 |

**What changed in `strict.json`.** It was $0.23, with start $0.18 to $0.25. It is now $0.61, with start $0.50 to $0.66. Most of the rise is the sales group: patients, launch, price and buyers move together at the odds of the list. The rest is the board that may close.

**Fixed on the way, no effect on the value.** One what-if test was labelled "stops unless it is a win" but removed the early wins as well. It now keeps them ($0.38). Two rows of the Events tab, a closing at the end of 2026 and in June 2027, used the cash one quarter later than their label. They now read $0.59 and $0.40. The memo used neither.
