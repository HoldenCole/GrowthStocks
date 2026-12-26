# York Space Systems (YSS): skeptical portfolio manager

## Part 1. Blind view, saved 26 December 2026 before the model, memo, event, strict and scorecard files were opened

**How blind.** I read only `research.md`, the research CSVs and filings. Three things leaked: my task named the base sales multiple (2.6 times), the bear's worth ($1.10 at 51%) and the 25% loss figure; and while listing files I saw the first lines of `spot_check.md`, which give two outside sums ($3.95 to $6.60). My numbers below are my own, but they are not fully blind.

### What I checked at the source first
| Fact | Source says | Research says |
|---|---|---|
| Sales 2023, 2024, 2025 | 238.103, 253.531, 386.203 ([10-K][k]) | same |
| Gross profit | 54.904, 32.421, 75.460 ([10-K][k]) | same |
| **Operating loss 2023, 2024, 2025** | **46.142, 91.966, 70.664** ([10-K][k]) | **42.9, 91.8, 58.6: wrong** (leaves out deal costs of 3.3, 0.2 and 12.1) |
| **Operating loss Q4 2025** | **17.1** (70.664 less 53.527) | **5.0: wrong** |
| Cash from operations 2025, 2024 | -121.330, +31.614 ([10-K][k]) | in line |
| Cash, loan, open line | 308.939, 147.188, 150.0 ([balance sheet][b], [loan note][r13]) | same |
| Lender floors | 372.5, 426.9, 501.8, 555.0, 617.0, 676.8, 723.0, 758.5 ([loan note][r13]) | same |
| Payment to old owners | 260.6 on a change of control, material breach or early end ([tax note][r14]) | same |
| Contract work billed ahead and behind | 41.2 owed to customers, 151.0 not yet billed ([balance sheet][b]) | same |

**What the research missed in the loan agreement itself** ([Exhibit 10.1][ca]):
- **York may cure a miss with new shares.** The money raised is added to *sales* for the test, dollar for dollar, in that quarter and in later tests that include it (Section 7.02). At most two quarters in any four, and five in all.
- **Lenders may not call the loan while that window is open.** It closes 15 business days after the certificate for the quarter is due. So the test date is 31 March, but the pinch comes around May to June 2027.
- **York may switch to a debt test by written notice at any time.** Debt is counted after cash, but only up to $100M of cash. So $147M counts as $47M. With negative EBITDA it does not pass as things stand. If York repaid about $47M first, counted debt would be nil. Whether nil debt over negative EBITDA passes is a question for a lawyer; the text I could read does not say.
- With Q4 at $97M and Q1 at $95M the miss is about $58M. Curing it would take about 15M shares at $3.80, 11% more.

### My cases (value in $ a share, discount rate 12.5%)
| | Odds | 2031 sales | Sales multiple | Net cash | Shares | 2031 price | Today |
|---|---|---|---|---|---|---|---|
| Bear: no network order, loan repaid, small maker with ground terminals | 40% | 320 | 0.95 | -10 | 210M | 1.40 | 0.78 |
| Base: second maker in the network, late | 38% | 700 | 1.9 | 40 | 195M | 7.03 | 3.90 |
| Bull: large network order in 2027 | 22% | 1,350 | 3.0 | 150 | 185M | 22.70 | 12.60 |

- **Share sales:** base $100M at about $4.25 in 2027; bear $60M at about $2.50; bull $200M at about $9. The rest is stock pay.
- **Why 1.9 times in the base:** about 10% growth, 24% gross margin and a 3% operating margin give about 2.2 times on the project's formula. I take it down because one buyer sets the price and the payment to old owners blocks a buyer.

**Blind value $4.56. Start buying $3.46 to $6.78** (0.75 and 1.5 times my multiples; 7% a year test gives $8.71, so it does not bind). Price $4.14: inside. On these numbers the word is Start buying, but 40% of my odds end in a two-thirds loss.

**Losing half in five years, blind:** the bear (40%) ends at $1.40, a third of today's price. The base ends well above it. I would say 35% to 40%.

**Fourth-quarter report (February to 19 March 2027), blind.** Success: the middle of the first 2027 sales forecast is $425M or more, *and* the loan is dealt with (waiver, new floors or payoff) without a rescue share sale. **Odds 30%.** York cut its first forecast by a third, has $331M of work due in 12 months, and says 2027 award timing "remains unclear".
- After success: odds 22/45/33, value $6.09, range about $4.60 to $9.10.
- After failure: odds 48/35/17, value $3.88, range about $2.95 to $5.80.
- Weighted back: 0.3 x 6.09 + 0.7 x 3.88 = $4.54, which ties to today's $4.56.

[k]: https://www.sec.gov/Archives/edgar/data/2086587/000162828026019923/yorkspacesystemsinc10-k.htm
[b]: https://www.sec.gov/Archives/edgar/data/2086587/000162828026073533/R2.htm
[r13]: https://www.sec.gov/Archives/edgar/data/2086587/000162828026073533/R13.htm
[r14]: https://www.sec.gov/Archives/edgar/data/2086587/000162828026073533/R14.htm
[ca]: https://www.sec.gov/Archives/edgar/data/2086587/000119312525284187/d941199dex101.htm

---

## Part 2. After opening the model, memo and event files (26 December 2026)

Part 1 is unchanged. "Weighted" means the model's weighted value of $3.85. Sizes come from rerunning York's own engine outside the project folder with one change; nothing was saved. The engine first reproduced $1.10, $3.83 and $13.69 exactly.

### Objections

| # | Kind | Objection and evidence | Size, $ a share | What to change | How sure |
|---|---|---|---|---|---|
| 1 | JUDGMENT, too high | **New satellites are priced above York's last big batch, and above its rival.** Base price $12.0M, $12.5M by 2028 (Inputs, `sat_p`). Tranche 2 Alpha sold at $10.0M; SpaceX is put at about $11.5M. The $17.0M Gamma order was ten satellites. 8% lower gives a weighted value of $2.84 and a range of $2.63 to $4.16: Start buying by two cents. 15% lower is Avoid | -1.01 at 8% lower; -1.68 at 15% lower | Start the base at $11.0M to $11.5M, or show a source for $12M | High on the gap, medium on the right price |
| 2 | JUDGMENT, too high | **2.6 times sales is 31 times 2031 EBITDA before stock pay** (BuyZone row 8) and 49 times after it, for a case that still shows an operating loss of 3.9% and free cash flow of $23M. The workbook shows this; the memo does not. MDA Space gets 30 times and OHB 42 times today, in a hot market, *with* profits of 8% and 5% | Base at 1.9 and bull at 3.0: -0.50. Base at 1.5 only: -0.47 | Keep the rule's number, but print the EBITDA multiple beside it in the first paragraph | High on the fact |
| 3 | ERROR in the test, too kind | **The "real makers" test gives the bull the best deal of four (3.3) and the bear the worst (0.8).** The guide asks for the word with the company's own named peers. Their middle is 1.5. At 1.5 the range is $2.52 to $3.46: **Watch**. Bear at 0.8 and the rest at 1.5: $2.42 to $3.28, Avoid by four cents. The memo's opening line uses the kind version ($4.23, "nine cents above") | -1.32 to -1.45 | Say in paragraph one: with real satellite makers the word is Watch | High |
| 4 | ERROR, facts | **Space Systems/Loral is called a maker with "thin margins". It earned $153M before wear on $1.1B, about 14%** ([source][ssl]), and still fetched 0.8 times sales, or 5.7 times that profit. That makes the comparison worse for York, not neutral | Wording; supports 2 and 3 | Correct the memo and the Multiples tab | High |
| 5 | JUDGMENT, too high | **A cut nobody announced.** Base office cost falls from $36.5M in Q4 to $31.5M in Q1 2027, and research and factory cost fall too, about $34M a year in all (note a). No cut costs $0.52 of the weighted value ($1.49 in the base). Half a cut costs $0.33 and gives $3.20 to $5.03 | -0.33 for half | Half in the base. Some fall is fair: York expects costs of the bought companies to fall as their sales rise | Medium |
| 6 | ERROR against the guide | **The sell trigger fires in the base case.** `catalysts.md` says the word falls if the 2027 forecast is under $430M. The base has $395M, and gives a good forecast only 30%. The memo's own trigger is $360M. The two files disagree | No value; it tells a buyer to buy and then sell three times in four | One trigger: under $360M, or a share sale under $3.50 to pay the bank | High |
| 7 | JUDGMENT, event too wide | **One York forecast is treated as near proof.** Good comes in 5% of bear worlds. But York's last first forecast was $570M for a year that will end near $390M. A bear York could easily say $430M. With 15/30/65: good 28%, range $6.21 to $9.18; weak 72%, range $2.58 to $4.14. Then the word after a weak report stays Start buying at today's price, by a hair | Good range -1.5 to -2.1; weak range +0.3 to +0.5 | Use the milder ranges, or put the "tells little" row in `event.json` | Medium to high |
| 8 | PRESENTATION, misleads | **"25% chance of losing half" sits beside a bear defined as "worth half of today's price or less" with 51% odds.** The script spreads the bear, so only about half of it counts (31%), then averages with 21% from a broad record. The memo's own two lists say 38% and 62% | None on value | Keep the script's 25%, and add: "my own odds of ending at half or less are 51%; the closest lists say 38% and 62%" | High |
| 9 | ERROR, facts | **2025 operating loss is $70.7M, not $58.6M** ([10-K][k]). The model leaves out $12.1M of deal costs, which the 10-K shows on its own line. Its note says they sit inside selling and overhead. They do not. Q4 2025 was -$17.1M, not -$5.0M. The check "ties to reported" passes because it is compared with the model's own sum | None on value | Fix `history()`, the plug note, research table A and facts 22, 27, 32. The 2023 answer is 46.1 | High |
| 10 | ERROR, small, too high | **The Q4 loss is still smaller than York guides.** Change 3 was meant to make it slightly larger than Q3's $27.6M. Before one-time cost the base has $27.2M and the bull $22.9M | About -0.02 | Raise Q4 cost by $1M in the base and $5M in the bull | High |
| 11 | JUDGMENT, too high | **Gross margin of 28% in the base and 33% in the bull.** Best quarter so far: 24%. York hopes for the mid-20s through 2028. Three points more materials: $3.02 to $4.73 | -0.55 | Base near 26%, bull near 30% | Medium |
| 12 | JUDGMENT, too **low** | **The bear is harsher than the guide asks.** It ends at 0.47 of today's price. The guide's row for cheap larger loss-makers is 0.54 to 0.80. Bear sales fall to $188M, half of today, though York also holds terminal, weather and secret work. About six more satellites a year: bear $1.70, range $3.73 to $5.82 | +0.08 to +0.30 | Bear sales near $280M, or name the sourced fact that keeps it below the row | Medium |
| 13 | JUDGMENT, too **low** | **Sales are cautious.** Base 2030 is $553M against $882M from analysts. My blind base was $700M in 2031 against $669M here. A third more orders gives $5.05 to $7.69 | Up to +1.84 | None. A haircut of about a third matches York's own miss. Say it is a choice | Medium |
| 14 | PRESENTATION | **The loan part misses the most useful terms** (below) | Under 0.05 | Add them | High |

Note a. The first-quarter step is $8.6M: office $5.0M, research $2.0M, factory $1.5M. That is about $34M a year from 1 January 2027.

### The eight questions

1. **Multiple.** The rule is applied correctly: 1.87, 2.50 and 3.30, times 1.191 to the power one third, times 0.8 in the bear. The eleven peers are not true ones: rockets, drones and big contractors. OHB and MDA are the true ones and are left out of the ratio. They sell at 3.2 to 3.3 times, so adding them would not lower it. The rule's answer stands. The price of it, 31 times EBITDA, must be said.
2. **Loan.** Limits match the filing. All cases miss in March: right. Repaying everything in every case still leaves $3.85, even if I make base and bull keep $110M. So default does **not** hand the company to the lender: cash is twice the loan. What it does do is take the open line with it, so ready money drops from $459M to about $162M on the September figures, and less by summer. Terms the memo leaves out ([agreement][ca]):
   - Money from new shares counts as sales in the test, at most twice in four quarters and five times in all. Curing the base miss of $68M would need about 18M shares at $3.73, 13% more. The next test is missed by $140M, so a cure buys one quarter, not a solution.
   - Lenders cannot call the loan while the cure window is open. Papers are due after York files, then five business days for the certificate, then 15 to cure. That points to early or mid June, not 31 March.
   - York may switch to a debt test by letter. Only $100M of cash counts, so counted debt is $47M, and EBITDA is negative. As it stands York would fail. If it first repaid $47M, counted debt is nil. That may be a cheap way out. It needs a lawyer.
   - **Old owners:** $260.6M falls due on a change of control *or a material breach* of that agreement. A missed sales test is not described as such a breach. No case needs it. Leaving a buyer out is right.
3. **Cash and shares.** Enough in every case, and new shares are priced by the guide's rule in all three. 25% below the path costs only $0.09. Two weak spots: free cash flow is -$16M in Q1 2027 after -$66M in Q3 2026, and average base prices of $5.07 and $6.21 come after a report the author expects to be weak. The bull sells $130M in 2028 that it does not need, only to reach 1.2 times the shares. That is the guide's rule, and it lowers value.
4. **Programs and overhead.** The split adds up to $581M and gives about 57% in a year. It is an estimate and says so. For the cut, see 5.
5. **Losing half.** See 8. Made as the guide asks; misleading as printed.
6. **Changes after the first run.** Change 4 is right: 3.19 times sales at a 12% margin is 26.6 times operating profit. Change 2 follows the guide in direction, but its size was chosen after seeing the bear at $0.82. Office cost of $38M, down 74% from $146M, is severe. With $53M again from 2030 the bear is $0.97 and the range $3.44 to $5.30. Neither change decides the word. Reported openly.
7. **Counted records.** List 1 is fair. List 2 is thin and runs three years, not five. After four years 7 of 11 had lost half, 3 were between, and 1 of 11 (not 3 of 13) had tripled. So 14% to 16% for the bull is not harsh. The kind side is the payoff: the cases average 2.2 times against 1.47 in the record, and the base 2.55 against 1.30. With the record's results the range is $3.06 to $4.54: still Start buying.
8. **Event.** One clear number and a last day, but no known report day. A missing forecast counts as weak, which is fine. Ranges do follow from the model; the odds behind them are too sure of themselves.

### Inputs checked at primary sources
Match: Q3 sales 84.171; gross profit 15.519; office 50.276; cash 308.939; loan 147.188; all eight test levels; $105M floor; unbilled 150.967; advances 41.210; stock 50.903; goodwill 322.499; restricted shares 1,776,030; units 1,026,977; old-owner payment 260.6; contracts left 581.0; 2026 forecast 380 to 400; yearly sales and gross profit 2023 to 2025; cash from operations 2024 and 2025. **Do not match:** operating loss for 2023 and 2025 in the research file, 2025 in the model, and Q4 2025 in both. Research table F also puts stock pay inside selling cost; the release shows it on its own line. Not checked: 2023 cash flow, the OHB and COM DEV deal figures, the share count on the cover.

### Verdict

**Is Start buying fair? Yes, but only just.** The rules were followed and the word survives most tests. I would not call it robust: a satellite price 8% lower, or the true middle of the author's own four deals, takes it to the edge or below.

| | Weighted | Fair value | Start buying |
|---|---|---|---|
| Model | $3.85 | $4.13 | $3.50 to $5.39 |
| My blind view | $4.56 | $4.56 | $3.46 to $6.78 |
| Model with half the overhead cut, 1.9 times in the base and 3.0 in the bull | $3.04 | $3.33 | $2.84 to $4.32 |
| The same, satellites 5% cheaper | $2.67 | $2.98 | $2.52 to $3.90 (Watch) |

I set the blind view beside the corrected model and settle near **$3.60, range $3.05 to $4.75**. That is my judgment between them, not a run.

**My odds for the report:** 28% good. After good $5.90 to $8.70, after weak $2.50 to $4.00, in the money of 31 March 2027. Both come from weighing my blind ranges and the reruns above.

**What would change the word.** To Watch: a new government order under $11M a satellite, or a 1.5 multiple. To Avoid: the network given to others, or a price 15% lower. To Buy more: one signed order of 25 satellites at $12M or above, or an announced cut of $30M a year.

**Would I sign it: yes if** objections 3, 4, 6, 8 and 9 are fixed and the EBITDA multiple is in the first paragraph. The strongest argument against: the value rests on sales being worth 2.6 times to someone in 2031, when the cash flow model for the same case says $1.68.

[ssl]: https://www.satellitetoday.com/telecom/2012/06/28/mda-acquires-space-systemsloral-for-875-million/
