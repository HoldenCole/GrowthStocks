# Skeptic review of EOS and what changed

A fresh reader with no stake in the model attacked it. Full text: `data/skeptic_raw.md`. The reader rebuilt the base and bull cases independently and matched the workbook, traced the main inputs to the filings with no mismatch, then raised 14 objections. I checked each one against the filing texts. The verdict stays Avoid.

| Per share, A$ | Before | After |
|---|---|---|
| Bear / base / bull value | 0.42 / 3.54 / 12.62 | 0.42 / 3.80 / 10.40 |
| Weighted value | 4.60 | 4.24 |
| Buy below | 3.45 | 3.18 |
| Buy below, with my 5% frontier odds | not shown | 3.90 |
| Weighted 5-year return a year | 5.5% | 3.8% |
| Weighted value if licences arrive | 5.89 | 5.37 |

| # | Objection | Verdict | What I did | Before to after |
|---|---|---|---|---|
| 1 | Covenant paragraph leads with a test EOS would already have failed twice | Right, my error | Memo and Covenant tab now lead with equity less goodwill only, which fits both dates (235.5 and 244.1). The other version is given and ruled out. The $35M cash test is described as applying to certain group companies. The bear case is also shown without its share sales: 201 in the first half of 2028 | Base headroom, December 2026: 81 to 183. Bear low: 3 to 125 |
| 2 | "Costs are rising almost as fast as sales" is true for one half only | Right | Point 4 rewritten. All three quarters shown (33.6, 45.1, 57.7) and mix named as the bigger drag in 2027 | Wording only |
| 3 | 2021 left out of the profit record | Right, my error | Memo, scorecard and SumOfParts tab now say one profitable half since 2021, and give 2021 (22.8 on 212.3 of sales, with EM Solutions, without SpaceLink) | Wording only |
| 4 | Peer-multiple line understates the opposite case | Right | Exit method alone is now shown, and it leads the section on why the market may be right. The old Elbit comparison is gone; the Frontier section replaces it | "About $5" to 12.73 in 2031, about 11% a year |
| 5 | Growth needed starts from stale sales | Right | Both starting points shown, live in the WhatIf tab. "Needs a decade of wins" dropped | 33% to 27% a year |
| 6 | Bear odds rest on a selective count of failed contracts | Right on the reason, not on the number | The count is gone. The 30% now rests on contract terms, a first job at this size and lost funding, with the favourable facts listed. I keep 30 / 48 / 22 | No change in value |
| 7 | "Funding until mid-2027" is out of date | Right | Statement dated 9 October. Stress added: $100M more tied up at the end of 2027 | Share sales by end 2028 in the stress: 20 to 64 |
| 8 | The earn-out is evidence on the Kuwait margin | Fair | Both readings are in the memo and the input note. I keep 24%: the earn-out was priced before this contract was signed and covers all orders, so it does not tell us this margin. The "no Kuwait" test now takes out the delivery team | Kuwait's worth in the base case: 0.40 to about 0.25 |
| 9 | Overhead too harsh in 2028 to 2030 | Right | My yardstick was wrong: 1H25 held a $12.0M penalty reversal. Clean drop-through is 35 cents, not 29. Kuwait team now runs off by 2030. Later years rejoin the old path, because the margin is then near the top of the peer range | FY28 to FY31: 254 / 274 / 294 / 318 to 254 / 272 / 287 / 305. Base +0.26 |
| 10 | Bull margins above the peers I cite | Right, went most of the way | EBITDA margin capped at 18% before stock pay (about 17% after) and terminal margin cut to 14%. I did not go to 16% and 12%: L3Harris earns 18% after stock pay, and a bull case should be allowed to come close | FY36 EBITDA margin 20.8% to 18%. Bull 12.61 to 10.40. At 16% and 12% bull is 9.07 and the weighted value 3.94 |
| 11 | Discount rate counts Kuwait twice | Right on the reason, not on the number | Reason rewritten. I keep 11% on four years of losses and a lender charging 14.75%. The memo shows 10% and 12% | At 10% the weighted value is 4.60 |
| 12 | December cash too low, and the January test contradicts it | Right | Receivables at December set at last year's share of sales (32%, was 38%). The January test now leaves out the deposit release: good above 190, bad below 150, my base about 170 | Free cash at December 2026: 201 to 224, or 147 to about 171 without the release and ATS |
| 13 | Last MARSS payment treated as settled | Right | My estimate of what is already earned on it (25) stays a liability until 1H27. The likely second-half paper loss is now put at about 40 | Equity at December 2026 lower by 25 |
| 14 | Licence change described loosely | Right | Inputs, memo and catalysts say it is now a term of a live contract with a fixed date, so a miss is a breach | Wording only |

**Also changed.** The February test (second-half underlying EBITDA; my base has about 6, above 20 means my overhead is wrong) stands beside the April licence date in the verdict box, the memo and `catalysts.md`. The exit multiple is now explained on the peer basis: 14x before stock pay is about 15x after it. The share price path follows the new cases. A Frontier section tests lasers becoming standard kit: 67 a share in 2036, 17% odds needed, 5% given. New evidence found for it: AeroVironment has won about US$920M of laser orders since September.

**What I rejected.** The bear odds (6), the Kuwait margin (8), the discount rate (11) and the deeper bull cut (10) keep my numbers, for the reasons above.

**Strongest argument against my verdict, which I accept as unresolved:** if listed peers still trade on 25 times EBITDA in 2031 and my base case merely happens, a buyer today earns about 11% a year. My case for Avoid needs those multiples to fall. It also needs my overhead number to be about right, and February will test that.

## 26 December 2026: the year-five sale multiple

A study of 1,864 past prices (`screen/frontier/multiples.md`, section 8) gave one formula for what buyers pay. It now holds for every company. I wrote the inputs down before the run (`data/processed/multiple_inputs.json`), ran once and kept what came out. A first version of the rule, used for a few hours on this day, ignored operating margins and is withdrawn.

| Per share, A$ | Before today | Now |
|---|---|---|
| Sale multiple 2031, times sales: bear / base / bull | 0.70 / 2.15 / 3.06 | 1.29 / 2.61 / 3.23 |
| Shares in 2031: bear / base / bull | 411M / 273M / 269M | 380M / 318.5M / 294.0M |
| Bear / base / bull value | 0.42 / 3.80 / 10.40 | 0.56 / 4.19 / 10.47 |
| Weighted value | 4.24 | 4.48 |
| Start buying | 4.64 to 6.31 | 4.82 to 6.51 |
| Buy more | 3.48 to 4.64 | 3.62 to 4.82 |
| Start buying, stricter test | 4.05 to 5.42, too dear | 4.43 to 6.06, Watch by a hair (24.1% above the top, the line is 25%) |
| Signal | Watch | Watch |

**Full cost first.** EOS counts only materials in cost of sales. In the first half of 2026 its other costs were staff 53.3, administration 25.1 and depreciation and amortization 10.3. Hensoldt has 83% of its staff in production, research and service ([annual report 2025](https://www.edrmagazine.eu/wp-content/uploads/2026/03/2025-Q4-Hensoldt.pdf), note 31). So I count 83% of staff and half of depreciation as the cost of making things: 56% of the other costs. Base gross margin in 2031 falls from 50% to 27%. Saab shows both views and puts 75% there ([annual report 2025](https://www.saab.com/globalassets/corporate/investor-relations/annual-report/2026/saab-ar25-eng.pdf), note 5). At 75% the top is 6.16. On materials only it is 7.92, which would be Start buying. EOS does not publish the split, so this is the weakest number in the change.

**No exception for weapon makers.** I tested it before the run. 17 of them, put through the formula with their own growth and margins, sell at 0.99 times its answer in the middle (range 0.52 for Huntington Ingalls to 1.53 for Elbit). The formula already carries what makes them cheap.

**Industry ratio 0.99.** The rule's last addition. The same 17 are in `data/processed/industry_peers.csv`. I had seen their ratios before. The model also named Mercury, Karman, Ondas and Red Cat before today; with them the ratio is still 0.99. It counts to the power one third, so it moves nothing.

**Development cost.** EOS follows Australian standards and puts development on its balance sheet. US accounts, on which the formula rests, would show neither that nor its later write-off. So the net comes off the operating margin: A$15M less 9M in 2031 in the base, 5M less 4M in the bear, 30M less 15M in the bull. The base margin goes from 9.2% to 8.5%, which takes about 0.03 off the weighted value. An earlier run today took off the full A$15M; that gave 4.45 and a top of 6.46, and put the stricter test just past the line to too dear. The write-off of the A$25M already on the books is not split out in the model and not added back; it would lift the multiple by about 0.5%. Hensoldt and Saab are treated the same way in the peer file. For the other six makers on IFRS I had no figure; at 3% of sales each the ratio would be 1.00.

**With my own named peers the word is the same.** 2.15 and 3.06 times sales give a top of 6.14, a Watch.

**Bear.** 0.8 times the formula's middle, because EOS loses money on sales of about US$165M. My bear ends at 0.19 of today's price after five years. The record's worst 30% of such companies ended at 0.53. Bear sales are not the cause: they are 1.4 times today's, as in the record. The gap comes from a price of 6.9 times trailing sales today and from share sales at the bottom after Kuwait takes back its contract. I leave it, and note that it is harsher than the record.

**Chance of losing half.** Now worked out by `shared/scripts/half.py`, the same sum for every company. The memo shows the result.

**Shares.** My count grew 1.11 times in five years in the base and 1.10 in the bull. Past companies had 1.3 and 1.2, and EOS itself 1.76 since 2021. Both are raised by a share sale in 2028 at the case's own price, and the money counts as cash. If the new shares brought in nothing, the top would be 6.28.

**Price of new shares, checked both ways and left.** The rule now separates two kinds. Sales that fund a cash need go at the market path, less a discount. For EOS that is 9.3%, as in [May 2026](https://www.asx.com.au/asx/v2/statistics/displayAnnouncement.do?display=pdf&idsId=03094866). Shares added only to match the record, and stock pay, go at the lower of that path and the case's own worth. My bear sells for a need at A$2.62 in 2028, under a path of about A$3.90. That is too low. My base sells A$353M beyond its need at A$7.60, above its own worth of about A$5.70. The bull's A$304M goes at A$12.05, above the path. Both are too high. Undoing the first adds 0.2% to the weighted value, undoing the second takes off 1.4%, and both together take off 1.2%: 4.43, with a top of 6.46. That is under the 2% line, so I note it and change nothing. **But the strict word sits on the edge.** With both undone the strict top falls from 6.06 to 5.99. The price is then 25.5% above it, not 24.2%, and the strict word turns from Watch to Avoid, too dear. The main word stays Watch.

**What followed.** The ten-year multiples use the same formula. The price path was solved again. The big idea now has 365 million shares, not 350.
