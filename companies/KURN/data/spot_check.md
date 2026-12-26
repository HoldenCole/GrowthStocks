# KURN: inputs, reasons and checks

**Parts 1 to 11 are the first draft. Part 12 holds what replaced them after the review, and part 13 the second run.**

Written on 25 December 2026, before the first run of the model. Money is US$ millions unless shown. The model turns US$ into Swiss francs once, at 1.156341 US$ per franc (European Central Bank file, 24 December 2026, read through `shared/scripts/market.py`). "June" means 30 June 2026.

## 1. How sales are built

US spine sales = average hospital accounts x sales per account x (1 less sales lost to rivals with Medicare add-on pay). A share of that goes through Medtronic. Foot, ankle and trauma sales = surgeons x sales per surgeon. Sales abroad and the new cement are entered in dollars.

Kuros does not publish the split between spine, foot and ankle, and Medtronic. My start points are estimates:

| Start point, H1 2026 | Value | Why |
|---|---|---|
| Foot, ankle and trauma | 6.3 (7% of US sales) | 291 active surgeons at about US$44,000 a year each. A spine surgeon brings about US$140,000. The CEO says foot cases use less material at a lower price |
| Medtronic route | 15% of US spine | Under 15% of sales in H1 2023; "continuously a minority"; "grows no faster than the rest" |

| Input | Bear | Base | Bull | Reason |
|---|---|---|---|---|
| H2 2026 sales | 101 | 106 | 110 | Q3 was 49.4, so Q4 is about 51.5, 57 and 60.5. Q4 rose 30% on Q3 in 2024 and 19% in 2025. Q3 rose 8% on Q2 in both years and only 1% in 2026. Guidance needs 56.8 to 62.7 |
| US accounts, end 2026 / 2028 / 2031 | 760 / 870 / 925 | 787 / 1,045 / 1,300 | 800 / 1,130 / 1,510 | 692 in June. Added per half: 69, 115, 153, 109. New hospitals take six to eight months to approve |
| US spine sales per average account, a year, US$000 | 240 in 2027, then 222 | 252 in 2027, 243 by 2030 | 260, then 276 by 2031 | 263 in H1 2026. All US sales per account fell 13% in a year as new accounts start small |
| Lost to rivals' add-on pay | 4%, 7%, 7%, 5% | 2%, 3%, 2%, 1% | 1%, 1%, 1%, 0 | See part 2 |
| Extremity surgeons, end 2026 / 2028 / 2031 | 325 / 440 / 530 | 345 / 640 / 1,085 | 365 / 800 / 1,510 | 291 in June. 1,818 US surgeons do more than 20 foot fusions a year and 3,922 do 60 or more trauma cases a year |
| Sales per extremity surgeon, US$000 | 45 to 46 | 48 to 58 | 50 to 70 | More cases per surgeon as they gain trust |
| Outside the US, 2027 / 2031 | 5.0 / 6.6 | 6.3 / 16.5 | 6.8 / 26 | 4.7 a year now. Management wants 5% to 10% of sales |
| New cement: sales in 2031 if cleared | 11 | 33 | 46 | Launch in 2028. US market 489 (iData, quoted by Kuros), growing 21% a year; Bonesupport sells 132 in the US |
| Chance the cement is cleared and sells | 35% | 65% | 85% | A light 510(k) filing. The company guides to a launch within two years |
| Medtronic sales kept after January 2030 | 50% | 100% | 100% | The five-year contract ends about then and Medtronic owns Infuse and Grafton |

The bear holds one bad event in 2027: a recall, an FDA action after the late complaint reports, or a weak trial. That is why accounts, use per account and one-off costs all turn at once.

## 2. Medicare add-on pay

Hospitals get up to US$4,396.60 extra per case for Infuse and up to US$3,380 for PearlMatrix from 1 October 2026, in one kind of lower-back fusion (TLIF). Nothing for MagnetOs. Sizing: 369,553 lower and middle back fusions from behind (iData, quoted by Kuros) x 30.3% paid by Medicare (2008, the last national figure I found; test 40%) x a share for MagnetOs of about 6% x about US$2,600 a case = about US$17 million a year exposed. That is 9% of US spine sales. Base loses a third of it at the worst point, bear three quarters, bull a tenth. Add-on pay normally lasts two to three years, so the loss fades by 2030 in the base. General Medicare price pressure sits in sales per account: no price growth is assumed in any case.

## 3. Case odds: rule fixed before the count

- **Who counts.** Makers of spine, bone graft, foot, nerve, cartilage or tissue repair products with a year of 20% or more sales growth that ended with sales of US$100 to 300 million in 2024 dollars. That is half to one and a half times Kuros. If several years fit, the one nearest to 200. A second run counts if the first five years are over. At least two later years must be known, or the later fate.
- **What counts.** Yearly sales growth over the next five years, or to the last accounts. Under 10% is bear, 10% to 20% is base, 20% or more is bull. A shorter record gets a smaller vote (years over five).
- **Result.** Average of all makers and of those with one main product. Round to 5 points.
- **One shift of at most 10 points** for a reason special to Kuros.

I had seen the sales tables of these companies when I wrote the cuts. The size window and the 10% and 20% cuts are round numbers, not fitted. Count: all 25 / 33 / 42, one product 34 / 31 / 34, average 30 / 32 / 38, rounded 30 / 30 / 40. **Shift: 10 points from bull to base.** The bull needs one graft to pass US$490 million by 2031. Of the 15 best-selling US graft brands only Infuse sells more than US$200 million (iData, quoted by Kuros). And the three makers of bone grafts in the list (Orthovita, Osteotech, Xtant) all ended in the bear group. **Odds used: 30 / 40 / 30.** WhatIf shows the unshifted odds.

SeaSpine (one later year), Bonesupport (one later year, +31%) and firms sold before 1996 are left out. Conformis makes knees and is out of scope.

## 4. Costs

| Input | Bear | Base | Bull | Reason |
|---|---|---|---|---|
| Commissions, % of sales, 2027 / 2031 | 43.0 / 43.5 | 42.0 / 40.5 | 41.4 / 39.5 | 39.9, 40.9, 39.8, 41.5, 42.4 in the last five halves. The chief executive says "stable, if not slightly downward". Foot agents take at least five points less |
| Making and shipping before tariffs, % of sales, 2027 / 2031 | 9.6 / 9.4 | 9.2 / 8.7 | 8.8 / 8.1 | 10.0% in 2025 and about 8.6% in H1 2026. A second plant adds cost in 2027 |
| Tariffs, % of sales, H2 26 / 2027 / 2031 | 4.0 / 3.6 / 2.8 | 3.7 / 3.0 / 1.5 | 3.4 / 2.2 / 0.9 | 3.5% in H1 2026; company says 6 to 8 for 2026. The Dutch plant still supplies 2027 |
| Other selling cost, 2027 / 2031 | 30 / 34 | 33 / 55 | 35 / 71 | About 13.4 in H1 2026 |
| Research and trials, 2027 / 2031 | 15.5 / 14.5 | 16 / 22.5 | 17 / 29 | 7.2 in H1 2026, three trials running |
| General cost, 2027 / 2031 | 23.5 / 25 | 24 / 32 | 25 / 40 | About 12.2 in H1 2026, 2.0 of it one-off |
| One-off costs (gain negative) | 1, 10, 3 | 0, -1 | 0, -3.5 | Bear: recall and FDA repair work. Base and bull: part of a tariff refund that Kuros has not booked |
| Share pay, % of sales | 2.4 to 2.2 | 2.4 to 2.0 | 2.5 to 1.6 | 2.9% in 2025, 2.2% in H1 2026. Counted as a cost everywhere |

## 5. Cash, tax, shares

| Input | Value | Reason |
|---|---|---|
| Capital spending on plant | 8.7 in H2 2026, about 3 in 2027 | Company: 15 to 16 in 2026, then 2 to 3 a year. Mine grows with sales |
| Leases | 10.07 of debt, renewals of 1.6 a year and more | H1 2026 balance sheet. I count leases as debt and renewals as spending |
| Working capital | Receivables 25.4% of sales to 22%, stock 15.1% to 12%, payables 24.2% to 23% | June values. Company plans to release some. This puts cash at about 20 at the end of 2026, near the 19.6 of September |
| Tax rate | 23% | Swiss 19.3%, Dutch 25.8%, US 21% plus states. H1 2026 was 25% |
| Usable old losses | 10 / 25 / 45 | 66.1 in all; 42.1 of it lapses in 2030 |
| Minimum cash | 8 | Under two weeks of sales. The undrawn 12.4 bridge loan stands behind it |
| Other claims | 3.58 | Money owed to a former research partner |
| Shares | 39,458,787 plus 2,247,300 options at CHF 4.45, 540,199 share units and 100,000 for the CEO | 2025 report, H1 2026 report. The board may issue 5.43 million more |

## 6. Value

| Input | Bear | Base | Bull | Reason |
|---|---|---|---|---|
| Discount rate | 10% | 10% | 10% | US 10-year bond 5.03% plus about 5 points. The cash flows are in dollars, so the rate is a dollar rate |
| Terminal growth | 1.5% | 2.5% | 3% | US fusions grow about 2% to 3% |
| Terminal margin after share pay | own 2036 margin, rounded down | same | same | |
| Return on new capital | 10% | 20% | 25% | Light plant, but stock and receivables take cash |
| Exit multiples | sales | EBITDA | EBITDA | **Rule:** halfway between what the case's own later cash flows are worth and what peers fetch, losers in. Bear: middle EV to sales of the slow or shrinking peers. Base: average of the middle EV/EBITDA and the middle EV/sales over the case's margin. Bull: the same with the upper quarter |
| Weights | cash flow 40%, year-5 price 40%, sale of the company 20% | same | same | Of the 17 companies in the odds list, 5 were bought within five years (29%). Lower here because of US review of Medtronic as buyer and one holder with 24.8% |
| Premium in a sale | 30% | 30% | 30% | Stryker paid 41% for Orthovita; the Zimmer premium for Paragon 28 was not found |

**The big idea rule.** A material that steers the immune system to regrow bone everywhere goes in only if it is worth at least 1.5 times the bull today once it works. If it goes in, its odds come out of the bull's.
**The ceiling rule.** No case may need more than 25% of US spine fusions. Infuse, the best-selling graft ever, reached 24.89% of US fusions in 2006 (Cahill, JAMA 2009). The price per patient is my sum: about US$384 million of sales to June 2026 over "more than 150,000 patients" is at most about US$2,560.

Ten-year multiples follow the same rule. For the bull the peer side in 2036 is halfway between the upper quarter and the middle, because growth has slowed by then.

## 7. First run and every change after it

**First run, 25 December 2026, inputs as above and guessed exit multiples (sales 1.4x; EBITDA 11.5x and 13.5x in 2031, 10.0x and 11.5x in 2036):** bear 3.35, base 16.44, bull 33.66, weighted CHF 17.68. Start buying from 14.12 to 18.83 at a price of 18.77.

### Changes, in order

| Step | What changed | Weighted value, CHF | Top of the start range | Word at 18.77 |
|---|---|---|---|---|
| First run | See above | 17.68 | 18.83 | Start buying, by 6 centimes |
| 1 | Three fixed rules applied, as written before the run: exit multiples (bear 1.02x sales for 1.4x; base 10.5x for 11.5x, bull 14.8x for 13.5x in 2031), long-run margins at each case's own 2036 margin rounded down (6, 20 and 26% for 7, 19 and 25%), and the price path through each case's own prices | 17.37 | 18.81 | Start buying, by 4 centimes |
| Tried and undone | The big idea counted at 3%, taken from the bull. It passes my size rule (2.0 times the bull). But none of the 17 makers got there, so the 3% had no source | 18.39 | 20.05 | Start buying |

No sales, cost, share or odds input changed after the first run. Repairs that moved no value: the growth test had added the first half of 2026 twice; the 2023 accounts are kept in francs only where no dollar version exists; US sales for the two halves of 2024 use the full-year split; one check pointed at the wrong tab.

**The word hangs on four centimes.** That is far inside the error of this model.

## 8. Odds of a good result on 3 March 2027

Good = 2026 sales of 198.6 or more and a 2027 guide with a middle of 20% growth or more. My chance by case: bear 20%, base 50%, bull 85%. Weighted: 51%.

- For: guidance was raised on 15 October with the third quarter known. The 2028 goal of 300 to 330 needs 21% to 29% a year. The first guides were met in 2025 and raised in 2026.
- Against: the third quarter was flat, my base lands within 0.1 of the mark, and my base grows 20.7% in 2027, so half the time a careful company would guide lower.
- These are judgments, not counts. After a good result the odds become 12 / 39 / 49, after a weak one 49 / 41 / 9. In the stricter test only the odds of US spine move.

## 9. Do the margins ask too much?

A check made after the first run, and disclosed because it speaks against me. I looked up operating margins of the makers in the odds list at the end of their period. Figures exist for 14 of the 18 rows. **Only Globus (30% in 2012) was above 7%.** Ten made losses. [Wrong. Corrected in part 12.] My base has 18% in 2031.

Why I keep it: Kuros earned 5.6% in H1 2026, after share pay and tariffs. Its costs other than commissions, tariffs and making rose 63% from 2024 to the year to June 2026 while sales rose 105%. My base needs them to rise about 68% while sales rise 104% from 2026 to 2031, the same ratio. WhatIf shows costs 20% higher (13% margin): weighted 13.78, top 14.97, Avoid.

## 10. Ten key inputs checked against the filings a second time

Read again from the PDF text, not from accounts.csv.

| Input | In the model | In the filing | Where |
|---|---|---|---|
| Sales, H1 2026 | 92.354 | 92,354 thousand | H1 2026 report, income statement |
| Operating profit, H1 2026 | 5.177 | 5,177 | Same |
| Tariffs, H1 2026 | 3.262 | 3,262 | H1 2026 report, EBITDA table |
| Adjusted EBITDA, H1 2026 | 12.536 | 12,536 | Same |
| Cash, 30 June 2026 | 9.733 | 9,733 | Balance sheet |
| Leases owed | 10.067 | 8,027 + 2,040 = 10,067 | Balance sheet |
| Owed to a former partner | 3.580 | 3,580 | Balance sheet |
| Plant / leased space | 9.819 / 9.595 | 9,819 / 9,595 | Balance sheet |
| Shares issued | 39.458787 | 39,154,928 + 303,859 = 39,458,787 | 2025 report; H1 2026 report, share capital note |
| Options and average strike | 2.2473m at CHF 4.45 | 2,247,300; my average of the 17 lines | 2025 report, option table |
| Share units | 0.540199m | 540,199 | 2025 report |
| Nine-month sales, cash, guidance | 141.8, 19.6, 36% to 40% | "USD 141.8 million", "USD 19.6 million", "36% to 40%" | 15 October 2026 release |

## 11. Currency test

One rate is used everywhere. With the dollar 10% weaker (1.272 US$ per franc) the weighted value is CHF 16.20, the range 12.86 to 17.15, and the word is Watch. With the dollar 10% stronger (1.041): 18.80, 15.62 to 20.82, Start buying. The share price is held at 18.77 in both.

## 12. After the review: inputs settled before the second run

Written on 25 December 2026, after `data/skeptic_raw.md` and before any new run. Parts 1 to 11 describe the first draft. Where this part differs, it replaces them. I had seen the draft's value and the reviewer's, so I could not be blind. Each input below therefore follows a rule or a source, not a target.

### Case odds

- **One treatment for all.** Every maker now votes by the years of sales that are published, up to five, also when a buyer publishes them. One year gives 0.2 of a vote. In the draft Orthovita counted in full with one year and SeaSpine was left out with one year.
- **LifeCell added.** Tissue for repair. US$61.1m, 94.4m and 141.7m in 2004 to 2006, one main product (AlloDerm, 85%). KCI bought it in 2008 and reports US$341.4m for it in 2010. That is 24.6% a year, four years known. Sources: LifeCell 10-K for 2007, KCI release of 1 February 2011.
- **SeaSpine added.** US$191.5m in 2021 and 237.5m in 2022, then merged into Orthofix. One year known.
- **Bonesupport stays out, for a reason the draft gave wrongly.** SEK 898.7m in 2024 is US$85m at 10.57 kronor (World Bank yearly rate), below my window of 100. Its first year inside the window is 2025, with no later year. It is not a one-year record.

| Line between base and bull | Bear | Base | Bull |
|---|---|---|---|
| 19% | 21% | 32% | 47% |
| 20%, the rule | 21% | 32% | 47% |
| 21% | 21% | 47% | 32% |
| Middle of the three | 21% | 37% | 42% |

The reviewer is right that two makers near the line (SI-BONE 20.26%, MiMedx 20.42%) move 15 points. So I use the middle of the three lines and not one of them. Other even treatments give nearly the same middle: one-year records all out 21 / 42 / 37; every maker's own accounts only 22 / 40 / 38; Orthovita in full and LifeCell to 2010 27 / 34 / 39.

Rounded to 5 points: 20 / 40 / 40. **One shift of 10 points, the most my rule allows, this time from bull to bear.** All three makers that sold mainly bone grafts ended in the bear group. The bear also has to pay for a recall, FDA action, a weak trial, a loss at Medtronic and a plain stall. And the bull needs one brand to reach half of Infuse. **Odds: 30 / 40 / 30.** The same numbers as in the draft, for a different reason. The reviewer's 32 / 42 / 26 and my 30 / 45 / 25 are shown as tests.

### Commissions, base

Rule: 42.4% today, five points less on the share of foot, ankle, trauma and cement above today's 7%, and none on sales abroad through distributors above today's 2.6%. The chief executive (not the finance chief, as I had written) said in August: "stable, if not slightly downward". No other fall is assumed.

| % of sales | H2 2026 | 2027 | 2028 | 2031 | 2036 |
|---|---|---|---|---|---|
| Draft | 42.2 | 42.0 | 41.5 | 40.5 | 40.0 |
| Now | 42.4 | 42.3 | 41.9 | 41.1 | 40.5 |

The reviewer has 41.3 in 2031 from the same reasoning. The rest is rounding and the cement. Bull: mix gives 40.7 in 2031 and better terms take 1.2 more, as its reason says. Unchanged. Bear: unchanged.

**A comparison I had missed.** Bonesupport paid 28.0% of all sales in commissions and fees in 2025 (SEK 329.5m on 1,174.7m), and 33.6% of its US sales (326.5 on 971.9; 34.1% in 2024). Kuros pays 42.4%. The fair gap is about 9 points, US against US, not 14. It is still large.

### Own costs

Own costs here are all costs other than making, tariffs and commissions. From the first half of 2024 to the first half of 2026 they grew 0.73% for each 1% of sales (0.68 over the last year, 1.13 over the last half). As a share of sales: 49.9, 47.0, 43.4, 38.0 and 38.6%. **The fall stopped in the last half.** About US$2.0m of the last figure was one-off systems work; without it the share is 36.4%. So the reviewer's sign of a stop is weaker than it looks.

- **Base: 0.77, a little worse than the record.** Growth slows from 40% to about 11% a year, so pay rises and fixed teams weigh more. The makers that grew like my base (10% to 20% a year) earned little. This adds 2% to 5% to the draft. The base margin in 2031 should land near 16%.
- **Bull: 0.73, the record itself.** Adds 1% to 4% until 2032 and takes off up to 3% later.
- **Bear: selling, research and general costs 10% lower from 2028.** A board with no growth cuts. 2027 stays, because that is the year of repair work.

| US$ millions | 2027 | 2028 | 2031 | 2036 |
|---|---|---|---|---|
| Base, draft | 73 | 83 | 109.5 | 138.5 |
| Base, now | 76 | 86 | 114.5 | 141.5 |
| Bull, draft / now | 77 / 80 | 92 / 96 | 140 / 143 | 203 / 197.5 |
| Bear, draft / now | 69 / 69 | 70 / 63 | 73.5 / 66 | 81.5 / 73.5 |

### The margin record, corrected

Part 9 said only Globus was above 7%. **That was wrong.** I had read only the last year and only 14 rows. With 19 of 20 rows read (NuVasive's early accounts are not in the SEC data file):

- Six earned 10% or more in some year of their period: Globus 29% to 30%, LifeCell 23% and 24%, Kyphon 9% to 16%, Organogenesis up to 15%, MiMedx up to 14%, Osteotech 11% in 2000 (19% in 2003 with a lawsuit gain).
- Three reached 16%: Globus, LifeCell and Kyphon. All three are in the bull group.
- Thirteen lost money in their last year on record.
- Bonesupport, outside the list, earned 19.7% in 2025.

### The event on 3 March 2027

Kuros gives floors. It said "at least 60%" in March 2025 and grew 72%. It said "at least 35%" in March 2026 and now expects 36% to 40%. So results beat the floor by 3 to 12 points. My base grows about 21% in 2027. Such a year would come with a floor of about 9% to 18%; a company that aims at US$300 million or more in 2028 would say about 20%.

**Good = 2026 sales of US$198.6m or more and a floor of 17% or more for 2027.** If Kuros gives a range, its low end counts. Chance: bear 15%, base 45%, bull 85%, so 48% in all. Before: 20, 50 and 85%, 51% in all. In base the sales mark is likely met (guidance was raised with the third quarter known) and the floor is about a coin toss. The reviewer has 42%.

### Smaller points

| Input | Before | Now | Reason |
|---|---|---|---|
| Owed to XOMA | 3.58 taken off | 0 | Annual report, note 26: Kuros passes money on "upon receiving these milestones". No milestone, no debt |
| Options | 2,247,300 at 4.45 | 2,105,606 at 4.61 | 303,859 shares were issued in H1 2026 for options and units, and are already in the June count |
| Share units | 540,199 | 378,034 | Units due by about June 2026 add to 162,165. The other 141,694 are options. US$364,000 came in, about CHF 2.05 each, which fits the cheap ones |
| Medtronic in the bear | half lost from 2030 | half lost from 2028 | The conflict exists now: Infuse won its approval for the common lower-back fusion in February 2026 and extra Medicare pay in October |
| Multiples of past sales | June, 174.9 | September, 186.8 | 146.058 less 101.1 plus 141.8. The engine's own growth test still starts from June |
| Exit multiples, long-run margins, price path | | by the same fixed rules | Not chosen |

Not changed: sales in every case, making cost, tariffs, share pay, plant, tax, discount rate, weights.

## 13. The second run

All inputs of part 12 went in together. Then the fixed rules set the rest: long-run margins at each case's own 2036 margin rounded down (9, 19 and 27%; draft 6, 20 and 26%), exit multiples (bear 1.16 and 1.11 times sales; base 10.9 and 9.3, bull 15.3 and 11.1 times EBITDA), and the price path.

**Result:** 3.89 / 14.67 / 34.91, weighted CHF 17.51. Start buying 14.14 to 18.85, buy more 12.09 to 14.14. Price 18.77: Start buying, by 8 centimes.

**A slip on the way, disclosed because it touched the word.** I first typed long-run margins of 7, 19 and 26%. That gave 17.26 and a range up to 18.67, which is Watch. The rule says 9, 19 and 27%, because the cases end at 9.8, 19.5 and 27.4%. I corrected the typing, not the rule. No input of part 12 changed after the first number.

**What the rules did.** With the draft's exit multiples the weighted value is 17.29 and the range ends at 18.22: Watch. With the draft's long-run margins it is 17.35 and 18.85. So the word hangs on small things on both sides.

Currency test, repeated: dollar 10% weaker 16.33, range 12.89 to 17.19, Watch. Dollar 10% stronger 18.95, 15.66 to 20.87, Start buying. Stricter test: 15.26, range 12.20 to 16.27, Watch.

## 14. After the second review: inputs settled before the third run

Written on 25 December 2026, after `data/skeptic2_raw.md` and before any new run. Nothing here was valued first. I had read the reviewer's own effects (for example bull commissions on mix only: Watch), so I was not blind. Each input follows a source or a rule.

### Bull commissions: sales mix only

I looked for a source for "better terms" in every call I have.

| When | Who | Words |
|---|---|---|
| March 2026 | Chief executive, asked about cutting commissions | "we're focused on growing the revenue" |
| June 2026 | Finance chief | the way to a better margin is "territories where we have lower commissions", such as foot and ankle: that is mix |
| August 2026 | Chief executive | "stable, if not slightly downward"; "you have to be cautious with messing with commissions"; some gain as management is spread over more sales. No figure |

The record rose from 39.8% to 42.4% in a year. **No source gives better terms. The 1.2 points go.** The bull now follows the base rule: 42.4% today, five points less on foot, trauma and cement sales, none on sales abroad.

| % of sales | H2 2026 | 2027 | 2028 | 2031 | 2036 |
|---|---|---|---|---|---|
| Bull before | 42.0 | 41.4 | 40.7 | 39.5 | 38.5 |
| Bull now | 42.4 | 42.2 | 41.8 | 40.7 | 39.9 |

### Options: line by line, at each case's own price path

The 17 strikes of the 2025 report (page 46) go in one by one. The first year uses today's price; each later year uses the case's own share price path, which is its own 2031 price in 2031 and its own 2036 price in 2036. This is done in `model.py`; no shared file changes. The 141,694 options used in the first half brought in about CHF 2.05 each. I take 132,194 from the lines under CHF 4 in proportion (1.73 on average) and 9,500 from the CHF 6.50 line, which gives that average. Units as before.

### Sales per hospital and new hospitals: both change

Checked. US sales of each half, per hospital open at its start:

| | H2 2024 | H1 2025 | H2 2025 | H1 2026 |
|---|---|---|---|---|
| US$ | 194,000 | 193,000 | 186,000 | 154,000 |
| Hospitals added in the half | 69 | 115 | 153 | 109 |

The reviewer is right that slow new hospitals do not explain the last fall. My text said they did.

**Do base and bull fade enough? Not on this line alone.** Against a year earlier, spine sales per average hospital fell 0.18% for each 1% more hospitals in H2 2025 and 0.32% in H1 2026. Base had 0.11% and bull had a rise.

**Does base add enough hospitals? Also no.** 268 in 2025, about 204 in 2026, then 140. That is a fall of 24% and then of 31%. The company says new group contracts open almost twice as many hospitals.

**Both change, in base and in bull.** One explains the other: many new small hospitals pull the average down. To cut one and leave the other would count the same fact once and only on the bad side, or only on the good side.

- *New hospitals:* 10% more from 2027. Base adds 154 in 2027, a fall of 24%, the same as in 2026. Bull adds 187.
- *Base, sales per hospital:* 0.18% lower for each 1% more hospitals until 2031, the milder of the two readings, because new hospitals fall from 38% of all to 6%. Then the old yearly change. US$231,000 in 2031, before 243,000.
- *Bull:* holds at today's 263,000 until 2031, then the old yearly change. Before 276,000.
- *Own costs* follow sales by the same rules as before (0.77 and 0.73). Changes of US$0.5m at most in a line.

| Sales, US$ millions | 2027 | 2028 | 2031 | 2036 |
|---|---|---|---|---|
| Base before / now | 240 / 239 | 279 / 279 | 405 / 400 | 534 / 532 |
| Bull before / now | 260 / 262 | 331 / 337 | 565 / 563 | 884 / 888 |

So the two changes nearly cancel, and that is a finding: total sales were in line with the record, but the split was not. The reviewer cuts the bull's sales per hospital and leaves its new hospitals. I treat both cases alike. Weak point: with 0.32 in place of 0.18, base would sell about 10% less in the US spine by 2031. That is shown as a test.

### The event in March: 57%, not 48%

Two years of record. The first floor was 45% of the growth just reported (60 after 132), the second 49% (35 after 72). Growth in 2026 will be 36% to 40%, so the same habit gives 17% to 19%. The other way round: Kuros beat its floors by a factor of 1.2 and about 1.1, so a year of 21% growth, my base, fits a floor of about 18%. My earlier 9% to 18% took the beats in points from years that grew far faster. **The reviewer's figure is the one I can defend.** Bear 15%, base 60%, bull 95%: 57%. Two years are few. The marks stay: US$198.6m and 17%.

### Exit multiples

The rule stays. The ExitCheck tab now shows it beside peers in full (as XVIVO does) and the base at the middle peer sales multiple, 2.03x (as MOBI does).

### Smaller points

- Commissions like for like: 39.2 on US sales of 90.0 is 43.5%, against 33.6% at Bonesupport. The gap is 10 points, not 9. Assumption: none paid abroad.
- Cash: the August slides (page 14) did announce "planned H2 working capital optimization". The finance chief still expected the third quarter to be the low point.
- Third quarter: EBITDA of 6.1 on sales of 49.4 is 12.3%, after tariffs and share pay.
- TrueProfit: the note under the table was wrong. The first forecast column is the full year 2026.
- Kyphon: Medtronic paid US$71 a share, about US$4.2 billion with debt, closed 2 November 2007 (Medtronic release, on biospace.com/medtronic-inc-and-kyphon-inc-complete-merger). That is above the reviewer's bull line of 1.0. My own count uses sales growth, not price, so nothing changes.

## 15. The third run

All inputs of part 14 went in together. The fixed rules set the rest: long-run margins 9, 19 and 26% (the bull now ends 2036 at 26.05%, before 27.4%), exit multiples (bear 1.16 and 1.11 times sales; base 10.9 and 9.3, bull 15.6 and 11.2 times EBITDA) and the price path. For the first pass I left the bull's long-run margin at 27, because its new 2036 margin comes only from a run. That pass gave a top of 18.43, also Watch.

**Result:** 3.87 / 14.50 / 33.54, weighted CHF 17.02. Start buying 13.73 to 18.31, buy more 11.75 to 13.73. Price 18.77: **Watch, 2.5% above the top.** No input changed after this number.

| Undo one change | Weighted | Top | Word |
|---|---|---|---|
| Bull commissions | 17.56 | 18.85 | Start buying |
| Hospitals and sales per hospital, both | 17.10 | 18.48 | Watch |
| Options by strike | 17.06 | 18.38 | Watch |

**So one input moved the word: bull commissions.** The hospital pair alone is worth 8 centimes of value. With either half alone it would be large: without the extra hospitals 15.98 and 17.24.

Currency: dollar 10% weaker 15.87, range 12.52 to 16.69, Watch. Dollar 10% stronger 18.42, 15.20 to 20.27, Start buying. Stricter test: 14.84, range 11.86 to 15.81, Watch.


## 16. Sale multiples and shares, 26 December 2026

Inputs, sources and reasons are in `data/processed/multiple_inputs.json` and `industry_peers.csv`, written before the run. The ExitCheck tab computes the formula and the ratio live and checks the inputs against them.

| 2031 | Bear | Base | Bull |
|---|---|---|---|
| Sales growth, 2031 and 2032 | 2.8%, 3.2% | 10.0%, 8.2% | 13.9%, 13.1% |
| Gross margin | 86% | 89% | 90% |
| Operating margin after share pay | 8.2% | 16.4% | 21.5% |
| The formula, times sales | 4.08 | 5.40 | 6.58 |
| Times 0.811, the industry | 3.31 | 4.38 | 5.34 |
| Used (bear: 0.8 of it) | 2.65 | 4.38 | 5.34 |
| Times EBITDA before share pay | not used | 21.51 | 21.44 |

**Development on the balance sheet.** Kuros bought US$13,000 of intangibles in 2025 and none in the first half of 2026 (2025 report, cash flow statement; H1 2026 report). Nothing comes off its margin.

**Shares.** SIX lists 39,832,170 ([reference data](https://www.six-group.com/fqs/ref.json?select=ShortName,ISIN,NumberInIssue&where=ValorSymbol=KURN), read 26 December 2026), 373,383 more than at the end of June. SIX notices show options used by insiders for 76,024 shares at CHF 1.52 (17 September) and 59,496 at CHF 4.75 (19 October). I take all 373,383 off the options: 37,650 from the CHF 6.50 line, which gives the CHF 4.75 average, and the rest from the lines under CHF 4. The strike money, about CHF 0.8 million, is left out: 2 centimes a share.

New shares sold in 2028 to 2030, each year: bear 1.386, base 1.643, bull 1.732 million. Price in 2028, 2029 and 2030 over today's: bear 0.41, 0.45, 0.50; base 1.38, 1.51, 1.67; bull 2.57, 2.83, 3.12. That is what each case says a share is worth then, below the market path. The 2031 count is 1.20 times today's. Record: 32.81 million at the end of 2020, 39.15 million at the end of 2025, 1.19 times.

**Deals, opened 26 December 2026.** [LifeCell price](https://www.sec.gov/Archives/edgar/data/0000849448/000119312508076377/dex991.htm) and [sales and cash](https://www.sec.gov/Archives/edgar/data/0000849448/000114036108005134/form10k.htm). [Kyphon](https://www.sec.gov/Archives/edgar/data/0000064670/000089710108000126/medtronic080165_ex99-4.htm). [Wright price](https://investors.stryker.com/press-releases/news-details/2019/Stryker-announces-definitive-agreement-to-acquire-Wright-Medical/default.aspx) and [sales](https://data.sec.gov/api/xbrl/companyfacts/CIK0001492658.json): 836.2 in 2018 less 598.0 plus 672.3 for nine months. [Osiris](https://www.sec.gov/Archives/edgar/data/845982/000165495419004505/a5231w.htm).

**Result:** 6.38 / 21.30 / 39.85, weighted CHF 22.39. Start buying 19.78 to 26.37, buy more 15.30 to 19.78. **Buy more.** No input changed after this number.

Currency, with price path and new shares set again: dollar 10% weaker 20.37, range 17.99 to 23.98, Start buying. Dollar 10% stronger 24.86, range 21.96 to 29.28, Buy more. Stricter test: 20.53, range 18.14 to 24.19, Start buying.

Parts 1 to 15 show older numbers on purpose.
