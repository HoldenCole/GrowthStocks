# Second skeptic review: IMCR, 26 December 2026

Price $29.08 (24 December close). Model under review: weighted value $25.24, start buying $21.38 to $28.50, Watch by 58 cents.

**My answer: Start buying, narrowly, with a small position. I am about 60% sure of the word.** My final value is $27.22. My start range is $23.18 to $30.90. The stricter test on my inputs still says Watch ($20.77 to $27.69). A gap of 58 cents is 2% of the price. This model cannot measure that. The shares are fairly priced, and the word depends mainly on how one table of case odds is put together.

All reruns use a copy of `independent_check.py`. Nothing in the model was edited. Effects are on weighted value per share and do not add up exactly.

## 1. My own valuation, before I opened the model

Written down at 00:21 UTC on 26 December, after `research.md`, the November deck, the Q3 release and the Q2 call. I was not fully blind. The assignment text had told me the price, the first word, the model's 43%, and its $21 and $30.64.

| | Mine from scratch |
|---|---|
| **Value per share, 10% rate** | **$31.30** (12% rate: $28.82) |
| Range | $25 to $38 |
| If TEBE-AM fails / if it wins and is approved | $24.50 / $40.70 |
| Without any value for PRISM, its cost still paid | $25.84 |

- **Eye melanoma.** 2026 sales of $430M: US 270, Europe 138, other 22. US net price up 2.2% a year, Europe down 1%. Pills take 18% in the middle case, 32% and 8% at the ends. Sales stay between $405M and $440M to 2035, then fall 30% a year.
- **TEBE-AM.** 45% to win, 42% to be sold. My simulation gives 43% if the likely true effect is a death rate 15% lower, 50% if it is 18% lower. Middle win: 600 US and 520 European patients, six months each, $312M in 2031.
- **Costs.** Selling $163M now, up about $65M after a win, down $18M after a failure. Research falls to about $190M by 2029 after a failure. Early research after 2028 counts at half its cost.
- **PRISM.** 22% times $700M at the peak. This is the softest part.
- **Balance sheet.** Cash $901M less $120M of rebates due now, less the notes at the value of their payments.

## 2. Why mine differs from the model

| Step, from the model to mine | Change |
|---|---|
| Model | $25.24 |
| Later value from cash flows only, no market multiple | +$2.07 |
| Case odds 30/50/20 | +$1.71 |
| Rate 10%, not 10.5% | +$0.90 |
| Sales fall 30% a year from 2036, not about 14% | **-$4.19** |
| PRISM 22% x $700M, not about 27% x $320M | +$1.41 |
| No new programs after a failure | +$0.65 |
| Early research at half cost from 2029, none from 2032 | +$1.37 |
| TEBE-AM odds, and pills at 32/18/8 | +$0.66 |
| Left over: a larger skin launch and lower value after a failure in mine | +$1.48 |
| Mine | $31.30 |

**What I take back.** My PRISM peak and my free pass for early research were too kind. My 30% yearly fall after 2035 was too harsh. The model is the more careful build. I use it, with fixes, for my final value.

## 3. How each disputed point was settled

### Case odds 31/53/16: the point that decides the word. Too low. **ERROR of method, about -$1.78**

The odds come from two lists. For second uses, the author dropped the very large owners (Libtayo, Welireg), so 2 of 7 took off. With them it is 4 of 9. For first rivals, the author averaged the list with large owners (3 of 8 kept growing) and without them (3 of 4). So the rule that cuts the good outcomes is applied in full, and the same rule that would cut the bad outcomes is applied by half.

| One rule on both lists | Bear / base / bull | Value | Top of range | Word |
|---|---|---|---|---|
| Large owners out of both | 18 / 61 / 21 | $29.04 | $32.71 | Start buying |
| Large owners in both | 35 / 48 / 17 | $24.97 | $28.24 | Watch |
| **Average of those two** | **26 / 55 / 19** | **$27.03** | **$30.50** | **Start buying** |
| The model's mix | 31 / 53 / 16 | $25.24 | $28.50 | Watch |

No consistent rule gives a bull of 16%. Both give more.

The rival record is also used twice. It sets the 21% loss in base and then sets the odds of the bear with 39%. The weighted loss is 24.5% before the approval odds. The author's own middle estimate is 21%. After a failure, the second-use list has no meaning at all, yet it still sets the odds there. I do not add these to the $1.78, because they are the same dollars.

The other way: the bull needs patients, prices, the launch, cost cuts and market mood all to go well, on odds built from two of them. That is why the stricter test is lower. It is a real reason to stay careful.

### Sales multiples cut from 3.0 and 2.3 to 2.5 and 1.6 (-$0.81). Partly right. **JUDGMENT, about $0.26 to $0.34 too harsh**

- The author did apply the draft's own rule, and wrote the new figures down first. Moving off 3.0 and 2.3 was right.
- The rule is weak where it matters. It uses the 2031 margin. In the model's own base case after a failure, profit before stock pay is $106M in 2031, $216M in 2033 and $291M in 2035, because research ends. A 7.5 times multiple comes from peers whose margins are flat.
- At the end of 2031 the model's own later cash flows are worth 3.2 times sales after a failure and 2.9 after a win.
- The author's own records point higher than 1.6: slow one-drug companies at 1.8, ten setbacks at 1.95.
- I use 2.6 and 1.9: +$0.26. With 2.7 and 1.9 the value is $25.58 and the top is $29.01.

### The big idea from 1% to 0%. Right

It has no list behind it, and the house rule says it must not decide the word. I count 0% too. At 1% on my inputs the range would be $23.61 to $31.47, the same word. The memo should keep saying that 1% would have made it Start buying by two cents.

### Were faults in the other direction looked for with the same care? No

After $26.05 the author looked again and found two faults, both down. The search stopped once the word was Watch. The same look would have found the mismatch in the owner rule, $188M of new programs after a failure with no value beside them, and a PRISM share of 12%. But two kind points were also missed: the slow fade after 2035, and cash that earns little.

### Pills at 21 / 39 / 8. Fair, but one stated fact is wrong. **ERROR in text, about zero effect**

- The memo says: "The filing asks for all patients." The source does not say that. The release says "patients with metastatic uveal melanoma". In May 2026 IDEAYA's chief executive called a label for Kimmtrak's tissue type "potential upside", not the base case. The data for that group were to follow later. The main plan was treatment guidelines and payer lists. ([MarketBeat, on Yahoo](https://finance.yahoo.com/sectors/healthcare/articles/ideaya-biosciences-spotlights-darovasertib-win-230346624.html))
- So 75% odds of a label for all is too high. I would say about 45%. But guidelines can bring payment without a label, so use without it is nearer 60% than 33%. The two fixes cancel: 24% in place of 26%. With base 20% and bull 13%, the value moves by -$0.16.
- 36% is a response rate used as a switching rate. It is a guess.
- The Q2 call and the UBS talk in November say time on drug is stable at 14 months. No loss has shown up yet, but the pills are not yet approved.

### TEBE-AM at 43%. A little low. **JUDGMENT, 45%, +$0.19**

- **My rebuild.** With 250 deaths a comparison I get 43% to 50% for a middle view. The author's table is right: at a death rate 20% lower I also get about 44%.
- **Skepticism counted twice.** The start of 47.7% already covers drugs that went into final trials without a control group. The author then takes 7.5 points off for that. The second route halves all effects, and also gives two failed drugs of other types 40% of the weight. Then the middle is rounded down. Without the 7.5 points, the middle is 47%.
- **The class record is a little too good.** Three of three misses catumaxomab, a drug of the same broad kind. Its trial in 258 people with cancer fluid met its goal, but survival only showed "a positive trend" ([PubMed 20473913](https://pubmed.ncbi.nlm.nih.gov/20473913/)). A second trial of it on survival (NCT04222114, 282 people) was due in 2023 and has never reported there. With one non-win added, route one loses about five points.
- **The delay.** At UBS the finance chief said not to "read too much into the shift". No step is right.
- The Immatics folder still says 46.5% for the same trial. Two files, one trial, two figures. Pick one.

### Worth after a failure ($21.17) and after a win ($30.64)

- **After a failure.** $21 is 1.67 times 2026 sales, after the rebate payment. Ten setbacks had a middle of 1.95. That would be about $23.50. Slow companies sold for 4.7 and 6.6 times. A buyer at three times sales would pay about $32. So $21 is defensible and on the low side. I use $22.80.
- **After a win.** $30.64 is 5% above today's price. The model's 2.8 times sales equals the lowest of seven winners. Most winners had larger markets, so the middle of 11.8 does not apply. No case on the list is lower. I use $32.70. My scratch value of $40.70 shows it could be more.
- With $21 and $31, today's price needs an 84% chance of a win. That is a sign that the two values are low, not only that the market is kind. On my inputs it needs 64%.

### US net price growth of 2.5%. Fair, a little low at first

Medicare's file agrees: spending per dose rose 5.0% in 2024. The notice confirms $22,050 on 1 July 2026. Medicare and Medicaid claw back the part above inflation, other payers do not. A blend is nearer 3% to 4% now, and 2.5% is right for the long run. At 3% in base: +$0.36. I leave it.

## 4. What everyone missed

1. **Copies after 2035. Too kind, -$0.63.** Base loses 7% in 2035, 18% in 2036, then 14% a year. It rests on a general study of small biologics. If sales fall faster (18% and 32%, then 20% a year) the value drops by $1.19. I take half.
2. **New programs after a failure. Too harsh, +$0.16.** $188M of spending from 2029 to 2036 has no product beside it. The author removed this same fault on the win side. I count half.
3. **PRISM's share. Too harsh, +$0.24.** Base has 12% of patients. Opdualag, on the author's own source, took 30% in the US by its third year in the same setting. I use 15%. The company now says results "sometime in 2028" (UBS, 17 November).
4. **Partners for the early drugs.** At UBS the finance chief said they would look for partners in autoimmune and infectious disease. That could lift part of the cost. The memo does not say so.
5. **Notes below face, and idle cash. These cancel.** The notes trade at $363.6M, so market value adds $0.63. But the cash earned only $10.6M in nine months, about 1.6% a year. If it could earn 4.5%, idle cash costs about $0.75 by 2028. Counting both at face is fair. The filing shows no plan to buy back notes or shares, and nothing sold under the $250M share program.
6. **News since the Q3 report.** Lung and ovarian data on 14 December, no change to value. No firm news that moves it. The shares rose 9% on the day of the report, fell to $26.41 on 20 November, and closed at $28.07 on 16 December. So the price was inside the model's own range ten days ago. "Wait for $28.50" is waiting for an ordinary day.
7. **Holders.** RTW, Wellington, Tang and Point72 remain. Trackers disagree on sizes, and I did not reach the filings. Directors got options at $28.52 in May. No open-market buying by officers.

## 5. Facts that rest on memory, summaries or a source that does not hold them

| Fact | Problem | Effect |
|---|---|---|
| **Eight rival drugs (Rivals tab)** | Most rows cite `research.md`. It has none of the eight. Only Juxtapid and Zelboraf have a real link. Spinraza, Nexavar, Cinryze, Unituxin, Firdapse and Korlym cannot be traced | **Largest.** They set 16% of the pills and half of the case odds: about $1.80 either way |
| **17 multiples after setbacks and wins (Boards tab)** | "My sums", no link by row. I rebuilt three: Vanda 0.54, Akebia about 0.1, Novocure 1.9. All match. The rest are open | The bear floor of 0.53 rests on three of them and is worth $1.40. At 0.8 it adds $0.56 |
| ADC Therapeutics at 1.0 | Between below zero and 2.6 | In the bear floor |
| Evrysdi took a quarter of Spinraza's US sales in a year | No link | Pace of the pills, small |
| Amtagvi's 9% share | "My count" in another folder | Skin share of 30%, about $2 for a third |
| Medicare model: cut of 55%, spending floor | A guess, and a law firm note | $0.28 in all |
| DUET-UVEAL and ovarian trial: size and cost | The company gives none | $0.51 |
| TIL survival ratio of 0.83 | Cited to the first reviewer | Under $0.10 |
| Rubraca price of $70M, list prices of 2022 and 2025, the forecast for Q3 | Search summaries | None on value |
| "The filing asks for all patients" | Not in the source | See the pills |

## 6. Numbers I checked at the source

| # | Item | In the folder | Source | Match |
|---|---|---|---|---|
| 1 | Notes, market value | 363.6 | 363.578, 10-Q | Yes |
| 2 | Interest on the notes, nine months | 3.1% rate | 9.172, rate 3.06%, 10-Q | Yes |
| 3 | Interest earned, nine months | 10.6 | 10.606, 10-Q | Yes |
| 4 | Rebates owed, roll-forward | 132.8 to 176.6 | 132.780 + 112.511 - 68.665 = 176.626, 10-Q | Yes |
| 5 | Share awards | 913,757 | same, 10-Q | Yes |
| 6 | Options and those usable now | 10,713,054; 7,858,731 at $29.40 | same, 10-Q | Yes |
| 7 | Sales through partners, nine months | 30.9 | 30.9, 10-Q | Yes |
| 8 | List price | $22,050 | $22,050, company notice of 29 June 2026 | Yes |
| 9 | Medicare spending on Kimmtrak, 2024 | $87.1M, 4,017 claims | 87.088, 4,017, data.cms.gov. Also 174 people | Yes |
| 10 | Medicare price per dose, 2024 | up 5% | up 5.01% | Yes |
| 11 | Medicare model: dates, quarter of patients, rare-only drugs out | same | CMS page: 1 January 2027 to 31 March 2032 | Yes. The memo says "from April 2027". That is when patients' costs can fall |
| 12 | Refusals of filings for new uses | 30% to 7% | "approximately from 30% in FY2008 to 7% in FY2024", FDA report | Yes |
| 13 | Final cancer trials that moved on | 47.7% of 495 | same; filing to approval 92.0% of 324, BIO report | Yes |
| 14 | Opdualag's share | 30%, third year | "30% market share", Bristol Myers, 31 October 2024. US only | Yes |
| 15 | Control group in TEBE-AM | 10 to 11 months | same, UBS call, 17 November | Yes |
| 16 | Research spending of 11 companies after setbacks | Boards tab | company XBRL files, all base years and later years I could test | Yes |
| 17 | Vanda, Akebia, Novocure multiples | 0.5, 0.1, 1.9 | 0.54, about 0.1, 1.9, from filings and prices | Yes |
| 18 | Pills in Kimmtrak's tissue type | 13 people, 27.1 months | same, 7.4 months without growth. Median follow-up 10.4 months across 101 people | Yes |
| 19 | Time on drug | 14 months; 10 to 11 in the trial | same, UBS call | Yes |
| 20 | "The filing asks for all patients" | stated as fact | not in the source | **No** |

I could not test the Deciphera multiple: the price feed is broken. Peer multiples come from saved pages, which I did not recheck.

## 7. My final value

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Odds | 26% | 55% | 19% | |
| Value | $9.74 | $24.52 | $59.04 | **$27.22** |
| After a win (45%) | $10.01 | $28.02 | $77.15 | $32.66 |
| After a failure (55%) | $9.52 | $21.66 | $44.22 | $22.77 |

Changes from the model: odds 26/55/19, multiples 2.6 and 1.9, TEBE-AM 45%, PRISM share up a quarter in bear and base, half of the new programs, half of the faster fade after 2035.

| | Bottom | Middle | Top |
|---|---|---|---|
| **Start buying** | **$23.18** | **$27.22** | **$30.90** |
| **Buy more** | **$19.04** | **$20.42** | **$23.18** |
| Stricter test, start buying | $20.77 | $24.73 | $27.69 |

**How sure.** I drew the disputed inputs at random 600 times around my view. The top of the range was at or above $29.08 in 75% of draws. That test uses my own centers, and the stricter test says Watch. So I say **60%**. With the model's odds of 31/53/16 and all my other fixes, the top is $28.91 and the word is Watch. So the owner's question comes down to the case odds. On my inputs the word goes back to Watch if TEBE-AM falls to 30%, or if the pills take 22% in every case.

**Is a wrong "Start buying" costly?** Yes. The bear is $10 and holds a quarter of the odds. The trial is close to a coin flip in the second quarter of 2027. A small position is part of the word, not an extra.

## 8. Would I sign the present memo

**No, not as it stands.** The model is sound and the memo is honest about how close it is. But the word rests on case odds that treat the two lists by different rules. I would sign Start buying with a small position. I would also accept Watch, if the memo said plainly that the evidence cannot separate the two words.

**Must be fixed before it is shown:**

1. Case odds: one owner rule on both lists, or the average of both rules on both lists. Then rerun, whatever word comes out.
2. Correct "The filing asks for all patients", and set the odds of the label again.
3. Give a real link for each of the eight rivals and the 17 multiples, or say they are not traced. They hold more value than any other inputs without a source.
4. The multiple after a failure: explain why a low-margin year is priced for good, or use 1.9.
5. New programs after a failure: give them some value, or take them out.
6. Say in the verdict that 58 cents is inside the error of the model, and that the price was under $28.50 on 16 December.
7. Use one figure for TEBE-AM in this file and in the Immatics file.
8. Add catumaxomab to the class record, and show the value with a faster fade after 2035.
