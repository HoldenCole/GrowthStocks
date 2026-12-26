# FLEXQ: skeptical portfolio manager, 26 December 2026

## Part 1. Blind valuation (written before opening the model, memo, rough sum, spot check or any result)

Read first: data/research.md, the fact tables, and the originals of the Q3, Q2 and Q1 2026, Q3 and Q4 2025 reports and the releases of 7 October 2025, 19 March, 14 April, 1 May, 12 June, 24 July, 23 September and 12 December 2026.

**What I rely on**
- Phase one: about USD 19.5M, which the company calls about half of the plan at two sites (Q2 report). So about USD 20M a full site is derived from company words, not a guess.
- Next phase: USD 30M in all, 4M ordered, the rest "could be confirmed" in the first quarter, subject to price talks (12 December).
- The company's own size of the prize if today's proven uses are rolled out further: "several hundred million Swedish kronor" over the coming years, more with a broader rollout (Q2 report). The research file leaves this out. It caps how much I give the base case.
- Everyone else: about SEK 125M a year, flat since 2021.
- Costs: materials 53%, other costs that move with sales about 11%, fixed about 26M a quarter. Break-even near SEK 270M to 290M a year.
- Bank limit was 40M at the end of 2024 (32.7M used, 7.3M free). It is 30M now, and the bank holds a 10M cash pledge. That is a tighter bank, not just a full overdraft.

| 2031, SEK | Bear | Base | Bull | Big idea |
|---|---|---|---|---|
| Odds | 48.5% | 34% | 16% | 1.5% |
| Large customer | 20M | 190M | 800M | |
| Others | 150M | 200M | 480M | |
| Sales | 170M | 390M | 1,280M | |
| Operating margin | loss 5% | 6% | 13% | |
| Value over sales, by the formula and industry ratio | 0.95 | 2.2 | 3.4 | |
| Value today, sale value | 4.9 | 27 | 124 | |
| Value today, cash flows only | 1.4 | 10 | 48 | |
| **Value today, half of each** | **3.2** | **18** | **86** | 260 |

- **Discount rate 14%:** one customer, value of about USD 50M, a full overdraft, project sales.
- **Odds:** of 57 past jumpers, 59% were gone or lower after five years and 23% had more than doubled. The repeat order lifts FlexQube above that record; the weak sample (survivors, wrong tags) pulls the other way.
- **Multiple:** my own pick without the formula would be 1.6 for the base and 2.6 for the bull. That takes the middle from 25.5 to 22.
- **New shares:** I put a sale in every case (2028 or 2029). The company has sold shares in 2018, 2021, 2023 and 2025.

| Blind range, SEK | From | Middle | To |
|---|---|---|---|
| **Now** | 19 | **25** | 32 |
| After the full next order | 23 | 30 | 38 |
| After none by summer 2027 | 9 | 12.5 | 16 |

Odds that the full order comes by summer 2027: about 77%.

## Part 2. After opening the model, memo and rough sum

Tests were run on a copy of the model with its own rerun code, so multiples, price paths and new shares are solved again each time. "Range" is the start-buying range.

### Why the values differ

| | Blind | Model | Rough sum |
|---|---|---|---|
| Bear / base / bull | 3.2 / 18 / 86 | 1.4 / 28.9 / 99.8 | 3.0 / 36.7 / 130.9 |
| Odds | 48.5 / 34 / 16, idea 1.5 | 48 / 34 / 18 | 48 / 35 / 17, idea 4 |
| Discount rate | 14% | 12% | 12% |
| Fair value | 25 | 28.5 | 43.5 |
| Range | 19 to 32 | 25.0 to 35.4 | 33.4 to 54.7 |

- **Rate:** 14% in the model gives 24.81, so -3.6. INTEG and MYO use 12%. For the same footing I accept 12%.
- **Large customer in base:** mine totals about SEK 1,075M over 2027 to 2031, the model's about 1,500M. Worth about -3 on the weighted value.
- **Bear:** mine is worth 1.8 more, +0.9. **Bull odds:** -2. **Big idea:** I counted 1.5%, about +4. Leaving it out, as the model does, is better: it was a guess.
- **Multiples:** nearly the same, because both use the formula.
- **Rough sum to model:** 6.9 is the big idea and about 8 is the half weight on cash flows. Both cuts are right. The rough sum is the furthest from the truth.
- **Nearest to the truth:** between my blind middle and the model.

### Errors

1. **ERROR, text says something the model does not do.** The memo says twice that in the bear the customer "takes the second halves in 2027 and stops". The model delivers 0.9 of the 2.0 second halves, about US$9M of a US$30M phase (Bear, "Second halves"; the input note says "a late and smaller order"). Effect on today's value: none if the text is fixed.
2. **ERROR, event range after a signing is too low.** The event odds say the full order is signed in 45% of bear worlds. The bear used after a signing still delivers only US$9M. With the whole phase in 2027 the bear is worth 3.26, and the signed range is 33.28 to 46.84, not 32.68 to 46.25 (fair 37.80, not 37.21). Too harsh by about 0.6.
3. **ERROR by omission, base too kind.** The memo says the company "says only" that the customer has "several" suitable sites. The Q2 2026 report also says that if the solutions verified to date are rolled out further, the total sales potential at this customer "over the coming years could amount to several hundred million Swedish kronor", and more with a broader rollout. Base takes about 1,500M in 2027 to 2031. The phase of US$30M is 315M of that. Neither the research file nor the memo shows the sentence. With the next phase in full, then half a site a year, the base is 20.25 and fair value 25.54 (22.29 to 32.02).
4. **ERROR, source of service.** The memo rests US$0.9M a half a year on two July orders. Both releases (23 and 24 July) call them "additional components for FlexQube's AMR platform and tugger train solutions". Only the Q3 report calls them aftermarket, spare parts and service. So they may be one-time. Against that, the memo leaves out the better source: 2027 recurring revenue from the 2026 projects "could exceed the revenue generated in any single quarter of 2025". Read plainly that is over SEK 36M, the best quarter, not "over 17" as the input note says. Base has 31M. Both directions: 5% a year of fade gives 25.31 (22.07 to 31.79). SEK 37M gives 30.36 (26.72 to 37.65).
5. **ERROR, small.** "Shares went up 2.3 times in five years" counts from 7.43M shares. The sale of 1 December 2021 had already made it 8.23M five years ago. It is 2.1 times. No effect on value.
6. **Left out of the memo.** The bank limit was 40M at the end of 2024 (annual report 2025, note 20: 32.7 used, 7.3 free). It is now 30M with 10M pledged. The lender has pulled back. The spot check knows it, the memo does not say it. Too kind in tone.

### Judgments

7. **The multiple is rich on profit.** Base 2.16 times sales is 27 times 2031 operating profit. Five peers with a real profit sell at 11, 14, 16, 22 and 27 times (Jungheinrich, Daifuku, KION, Kardex, AutoStore; EV/sales over margin in `industry_peers.csv`). At the middle, 16 times, for base and bull, fair value is 23.99 (21.53 to 28.93): Watch. The rule was followed properly, and Geekplus is used on price only (without it, 28.7). But the memo should show this test. The bear's half multiple also follows the rule: at 0.8 it is 28.78.
8. **The total is far above the record the memo quotes.** In the 222 small US loss-makers the worst 48% were worth 0.08 of the start after five years, the next 34% 0.98, the best 18% 4.6, all together 1.2 (my count from `calibration.csv`). The model has 0.16, 2.05, 6.9 and 2.0. So the bear is not too harsh on this record. On the 0.31 record it is. The memo shows only the second against the bear. The kindness sits in base and bull. FlexQube is cheaper on sales than many of those, which excuses part of it.
9. **The bear loses money and sells shares every year to 2036.** The guide warns against that. Break-even by 2030 lifts the bear to 1.95 and fair value by 0.3. Its 2031 sales are 0.30 of 2026, against 0.44 for the middle of its own group in the count: with 148M of sales the bear is 3.82, fair value 29.61. Given point 8 I leave the bear alone.
10. **Order of the odds.** The rule was written after the count and the rough sum's odds were known, and it lands within one point of them. The file says so honestly. The memo says so too, but not that the cut moved: the rough sum called anything "lower or gone" bad (60%), the rule only "a fifth lower", with half of the unknown ones moved to base (49%). I rebuilt the 57 and agree with 28 / 16 / 13. Of the 20 whose sales were US$25M to 60M, as FlexQube's, 3 (15%) passed two times. So 18% for the bull is at the high end, not wrong. No change.
11. **Chance of a signing, 67%, looks low.** On this project the company was at or above its word each time: "USD 6 million or more" became 19.5M, and "150 million in final talks" became about 183M (13 + 3.9 + 2.5). The spot check says "150M into 123M", which leaves out the April orders. The one miss was a pilot in another project. I would say about 73%. Signed is then 28 to 40 on my numbers, none 8 to 12. Today's value does not move.
12. **The order should be the main event.** The guide allows "one decision or one report: a contract". The company gives a window, the first quarter of 2027, and the file can hold "by 30 June 2027". The order moves fair value between 11 and 37, the report between 22 and 35. Move the February report to the note.
13. **The "good report" line sits above base.** Base has fourth-quarter sales of 71M, but "good" needs 75M and is given 58% in base. By the model's own split about 64M of the large customer's orders were left on 30 September, and the Q3 report says those of the quarter go out mostly in 2026. Base puts 36M in the quarter. I expect 75M to 85M. Raise base by about 10M (value +0.2) or lower the line.
14. **New shares "never needed" fits the cash plan, not the company.** It sold shares in 2018, 2021, 2023 and 2025, the last to fund "larger volume orders", and the board may sell 10% now. Base stock peaks at 107M in mid-2027, with 30M of the 81M of cash borrowed. The model does sell SEK 223M and 508M later, at no gain, so value is safe (without them 30.06). Say "none forced by the plan, but I expect one".
15. **The stricter test is built right but is not a second opinion.** Sites, price, service, payment and share sales all sit in one group, and that group is most of the value. Linked sums keep their average, so it had to land near the main range. Drawing service apart from sites gives 20.2 to 29.2 (Watch), though that mix is not clean: the bear has no service because the robots are gone. Do not write that it "agrees".
16. **A buyer counts for nothing here,** 18% in INTEG and 25% in MYO. Rockwell bought Agilox in November 2026. Too harsh, if anything. Not run. Give the reason or use the same record.
17. **Chance of losing half, 50%:** right. The bear loses it 93% of the time, base 12%, bull 3%: 49%, and the record says 52%.

### Wording a non-expert would misread
- "An unnamed US online store" is wrong in scale. The company says "one of the world's largest e-commerce and logistics companies".
- The customer stays unnamed in the memo, which is right. The research file calls it "probably Amazon" and states for one risk that the buyer is "probably the world's largest maker of warehouse robots". Keep both marked as inference.
- "Halves" needs one line: half of the robots and trains planned for one warehouse.
- "Start buying" next to "above my weighted value" confuses. Say: the price is 11% above fair value.

### What held up
- Q3 2026 sales, profit, materials, cash, debt, advances and shares; the 12 December, 19 March and 14 April releases; price 31.70 and the jump of 38%. All read by me at the source on 26 December.
- US$20M a site follows from company words: 19.5M was "approximately 50 percent" at two sites, page 7 of the Q2 report. The number of sites is a guess, and the memo says so.
- The split: orders of 293M less about 64M left gives 229M delivered. Consistent, but both ends are inference.
- Costs: 11.3% of sales plus 7.3M a quarter over 14 quarters, as stated. The balance sheet, tax and cash tie.
- Dollar and duty tests move the right lines. At the average rate of the last year the word is Watch.

### My final word

| SEK | From | Middle | To |
|---|---|---|---|
| **Start buying** (base with half a site a year after the next phase, all else the model's) | **22** | **25.5** | **32** |
| Buy more | 17 | | 22 |
| After the full order, bear with the whole phase, odds of the model | 30 | 34 | 42.5 |
| After none by 30 June 2027 | 8 | 9.5 | 12 |

By the rule this is **Start buying at 31.70, by 1%**. At the peers' own multiple it is Watch (20 to 28). I would treat it as Watch with money: 24% above my middle, with one unsigned order that moves the value to 34 or 10.

**Strongest argument against buying:** the company itself sizes this customer at "several hundred million kronor", most of which is the phase already in the price.

**Would I sign it: yes, if** points 1 to 4 are fixed, the order becomes the main event, and the box says that the price is above fair value and that peers' prices on profit give Watch.

**Not checked:** who the customer is, contract terms, today's overdraft terms, the order book, robot margins, whether carts are on the metal tariff list, the insider register, and most of the accounts before 2025.
