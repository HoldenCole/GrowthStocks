# Aurora (AUR): skeptical review

26 December 2026. Price $3.50.

## Part 1. Blind (written before opening the model, memo, event, scorecard, catalysts or technicals)

**How blind this was: not fully.** research.md prints the earlier rough fair value ($2.79), its range ($2.04 to $3.51), its bear odds (55%) and its base and bull truck paths. I saw those before setting my own numbers. My truck path and value are my own sums, but they are not independent of that anchor.

### Facts I checked at the source

| Fact | Research file | Source says |
|---|---|---|
| Price, 24 December | $3.50 | $3.50 (price file). One-year low close $3.15, high close $8.40 |
| Cash and short-term investments, 30 September | $1,034M | 141 + 893 = $1,034M; no long-term investments left (10-Q) |
| Shares, 21 October | 1,730.3M + 290.1M | Same (10-Q cover) |
| Units and options | 109M; 77M at $2.26 | Same |
| Nine-month operating loss, operating cash, capital spending, stock pay | 767 / 554 / 92 / 160 | Same |
| Q4 cash use; 2026 sales | about 250; about 9 | Same (Q3 letter) |
| Share sales so far; new room | 189.5M for $1,175M; $1,000M | Same (28 October prospectus) |
| 200 trucks by end of February; 1,000+ by end of 2027; 20 a week from early December | Same | Same (Q3 letter) |
| 30,000+ trucks, $5B, 60% margin, $185M then under $50M capital spending | Same | Same (deck, investor day) |
| Uber | 29.4M at $6.21, 157M left | Same (filing). It does not mention the notes |
| Texas list | 91 | 91 (14 December list) |

**One line in the research is too harsh.** It says the 70% margin goal of 2024 became "60% in 2030". The CFO said in September: "We expect to exceed 60% ... on our pathway to get to 70%", and that 70% "might just take a year longer". It was delayed, not dropped.

**The next report comes before the deadline.** Results are due about 10 or 11 February (last year: 11 February). The 200-truck goal is the end of February. No date is announced yet.

### My four cases (13% a year; cash by quarter to 2028)

| | Fails | Slow | Two years late | About one year late |
|---|---|---|---|---|
| Odds | 25% | 30% | 31% | 14% |
| Trucks, end of 2027 / 2029 / 2031 | wound down | 450 / 2,600 / 6,200 | 650 / 5,000 / 16,500 | 1,000 / 12,500 / 40,000 |
| Sales 2031, $M | 70 | 910 | 2,340 | 5,850 |
| Raised to 2031, $M | 765 | 2,675 | 2,534 | 1,666 |
| Shares 2031, M | 2,816 | 3,997 | 2,869 | 2,464 |
| Share worth 2031 | $0.10 | $0.75 | $8.49 | $27.67 |
| Value now, half on 2031 and half on 2036 | $0.05 | $0.29 | $3.26 | $11.40 |

- New shares sell on a line from $3.50 to each case's own 2031 worth, less 10%.
- **Value $2.71. Start buying $2.10 to $3.90** (multiples at 0.75 and 1.5 times).
- At $3.50 the price is inside that range, above the middle. **I would call it a small first position at best, or wait for February.**
- 59% of my value is the 14% case. Two points of bull odds move it by about $0.21.
- **Odds:** between two records. One of 24 like companies was above its start; 47% of 114 large loss-makers were. I put 45% on cases worth about today's price or more.

### February 2027 report (blind)

Good = over 200 trucks with nobody inside, or the end-of-February date plainly confirmed with a count near it, and the 1,000-truck goal for 2027 kept.

| | Odds | Value | Start-buying range |
|---|---|---|---|
| Good | 40% | $3.70 | $2.90 to $5.30 |
| Not good | 60% | $2.05 | $1.60 to $3.00 |


## Part 2. After opening the model, memo and event

**What I did.** I read the workbook values, the config, the memo and the logs. I reran the whole model with single changes, using the project's own evaluator, without writing to any project file. My rerun gives $2.31 and $2.05 to $2.73, a cent off the published range from rounding.

**In one line:** the sums are clean and Watch is fair. But "Avoid on price" rests on rounding one number down, after the big idea was removed.

### Objections, most serious first

Size = change in the weighted value a share ($2.31) unless stated.

| # | Objection | Size | What to change | How sure |
|---|---|---|---|---|
| 1 | **ERROR. The bull lost a point when the big idea was dropped.** The log says the bull stays at the count of 8%, with 1% of it lent to the idea. The idea went to zero and the point never came back: it is 7%. The count is 7.46%, "rounded down". Too low | +$0.16 at 8%. +$0.08 at 7.5%. Top $2.94 or $2.83. **On price the word turns from Avoid to Watch in both** (line: top must be $2.80) | Use 8% and 58%, or 7.5%. Rewrite "on price alone this is an Avoid" | High |
| 2 | **ERROR in the memo. "What today's price needs: an 11% chance of the bull. Or 25% more trucks."** That only lifts the top of the range to $3.50. For the weighted value to reach $3.50 the bull needs about 14.5%. With 25% more trucks the value is $3.23, still under the price. Makes the price look easier than it is | None on value. 3.5 points on the stated odds | Say 14.5% for value, 11% for the top of the range | High |
| 3 | **JUDGMENT. Price a mile falls to $0.65 by 2036 in plain dollars**, while driver pay ($1.03 today) would rise. Too harsh on that line, but rivals could do it | Held flat after 2031 in base and bull: +$0.45, top $2.83. 15% lower everywhere from 2028: -$0.78 | Keep the path. State both sides, and say it is not inflation-adjusted in the memo, not only in the Inputs | Medium |
| 4 | **JUDGMENT. The truck makers' share (8%), remote staff, network and claims are guesses.** The 8% is the same in all three cases, and nothing published supports it. The base margin (48% in 2031, 57% in 2036) is under the goal of 60% on the way to 70%, so the set as a whole leans a little harsh. Each single line could be much worse | Share at 20%: -$0.64. At 12%: -$0.17. At 4%: +$0.19. Staff twice as many: -$0.37 | Vary the share by case, for example 12%, 8%, 6%. Label all four as guesses in the table itself | Medium on lean, high on "guess" |
| 5 | **JUDGMENT. The good outcome is not one clear thing.** It joins a count, a phrase ("clearly on the way") and a kept goal. The report is due about 10 February, before the 28 February deadline, so 200 cannot be settled that day. The date is a site estimate; no notice is out | Top after good news $4.37, or $3.47 if one count tells little | A number: at least 150 trucks at work with nobody inside on the report day, about 20 a week over the last four weeks, 1,000 for 2027 kept. If no count is given, call it weak | High |
| 6 | **JUDGMENT. The odds of good news clash with the base path.** The base has 160 trucks at the end of March and builds 11 a week, which fails the test, yet good news gets 45% in that case. The truck path does not change after good news either; only the odds do. The first is too kind, the second too harsh | With 15%, 25%, 85%: chance 23%, range $4.81 to $6.71. With 35%, 42%, 55%: $2.60 to $3.47 | Show both ends. Keep 38% as a rough middle | Medium |
| 7 | **JUDGMENT. The bear is too low for its own odds.** It takes 59% of the odds from two lists but its worth (8% of today) from the worse list only. Weighted as the odds are, failures were worth 12% | +$0.05 | Floor of $0.43 in place of $0.29 | Medium |
| 8 | **JUDGMENT. The bull sells shares at $7.93 on average in 2027 and $12.67 in 2028.** That is the guide's even path, but it is 2.3 and 3.6 times today, and the market would have to believe the bull at once | All cases at today's price less 10%: -$0.37. Nearly all of it ($0.33) comes from the bull | Follow the guide. Say the price in the memo beside the bull value (it is in a table now, without comment) | High on fact |
| 9 | **JUDGMENT. The peer cut is used in 2036 too.** The guide's rule is for year five, because only part of a gap lasts that long. The ratio (0.47) also comes from seven mixed companies: sensors, robots and two Chinese robotaxi firms | No cut in 2036: +$0.25 on the value, nothing on the top. No cut at all: +$0.61, top $3.50, Start buying at the line | Leave it out in 2036, or say why ten years. Say in the memo that the peer cut alone decides against Start buying | Medium |
| 10 | **ERROR in wording. "114 past loss-makers" are 114 starting dates from 70 companies.** Of the 114, 56 are drug companies and 28 are devices or tests, by my own sorting. The label "not drugs" in base_rates.csv is wrong: only drug companies without sales were taken out | One vote a company in list 2: 42% bear, 13% bull, so -$0.25. The other 30 rows alone: 37% and 17%, so +$0.08 | Say "114 cases, 70 companies, half of them drug makers". Correct the label. Odds can stay | High |
| 11 | **ERROR in wording. "One was beaten".** The goal that rose is the asking price ($0.65 to $0.85, now $0.85 or more). It is still a goal. No price paid by a customer is published | None | "One was raised; two are open" | High |
| 12 | **ERROR in count. "Of four goals due within a year, Aurora met one".** The list leaves out the 2024 launch, moved in October 2024: one of five. In fairness, the one time Aurora reset a near date (April 2025) it kept it within a day, and the February goal is also a reset date | Good odds about 2 points either way | Say both | Medium |
| 13 | **PRESENTATION. The bear shows two 2031 prices:** $0.26 in the first table (and the -40% return) but the value uses $0.29. "A third lost half or more" is 37% | $0.01 | One price; "over a third" | High |

### The questions I was asked to look at

1. **Cash: enough, and mostly alike.** Q4 fits the guide (246 of about 250, before tax on staff shares). Base cash never falls under $500M, about two quarters of use. All cases sell early. The price rule is the same in all. The amounts differ (bear $500M, base $900M, bull $1,400M in 2027), though a board could not know its case in January. Selling twice as much early in bear and base changes the value by $0.02, so it does not matter.
2. **Trucks: a fair base.** It reaches 7,500 about 1.7 years late and 30,000 about three years late, in line with the record. The bull keeps the 2027 goal in full, which Aurora has never done over a year out; at 7% to 8% that is right for a bull. A further year late in every case, with the same spending, gives $1.51 and Avoid. That is the largest single risk in the table, and the memo shows it.
3. **Kit cost.** About $140,000 comes from fitting the 2027 budget. $100,000 more moves the value by only $0.02, because AUMOVIO owns the third kit. The rent matters more: $0.05 a mile more is -$0.31.
4. **2031 against 2036.** $2.17 from 2031 alone, $2.45 from 2036 alone. The half split decides nothing. The base's 2036 worth is about 17 times operating profit, and the bull's 13 times: not rich. The cash flow model ($1.92 base) is lower, even without the new shares. The memo says so but gives no reason, and I did not find one. Share of all truck miles in 2036: under 6% base, 14% bull. Plausible.
5. **Odds: about right, a little harsh.** *Too harsh:* the rounding in 1, the bear in 7, list 1 starts near the 2021 peak, and Aurora still leads on the road. *Too kind:* it sells at over 700 times sales, and of 57 cases above 20 times sales 49% lost half; list 1 has no bull at all. **My own blind 14% was too kind against the count, and I withdraw it.** I end at 8%.
6. **The event.** See 5 and 6. The range follows from the model: I rebuilt $3.23 to $4.37 and $1.32 to $1.76. As published, Watch rests on it alone. After fix 1 it does not. **One thing the memo should add:** good news moved this stock 16% to 18% before. From $3.50 that is about $4.10, near the top of the good range. Waiting is safer, but may leave little room.
7. **The two changes after the first run.**
   - **More shares in the bull: right by the guide.** The count grew 1.13 times and the guide asks for about 1.2. It is now 1.19. It costs $0.04 and decides nothing.
   - **The big idea left out: allowed in part.** The modeler's brief says the idea must not decide the word, and to show the signal with and without it. The memo does. But the guide builds the range with the idea in, and no rule says to set the odds to zero; the log's "the guide says to leave it out then" is not what the text says. Dropping it was fine only if its 1% went back to the bull. It did not. With the point back, the word on price is Watch **with or without the idea**, so it no longer decides anything.

### Facts and memo numbers

- **Inputs:** every figure in the Part 1 table matches its source. No wrong input found in the model. I did not check plant, total assets, equity or the tax on staff shares.
- **Memo tables against the model:** the case table, truck table, money-per-truck table, sales and cash tables, share table and change table all match, apart from the points above. Uber's $1.13B adds up. The strict test ($1.55 to $2.10, and $2.36 to $3.28 after good news) matches its files.
- **Research file, two corrections:** the 70% margin goal was delayed, not replaced by 60% (part 1). The "not drugs" label is wrong (10).
- **Not checked:** the tax loss note and purchase commitments in the 10-K (the reader stopped before them), the tractor price, February 2025's 46% day, and the older deck.
- **Plain wording:** good for a newcomer. Three spots to fix: "EV / sales 876.9x" with no meaning given, "drawn apart" in the stricter test, and the opening box, which holds four ranges and two failed tests before it says what the company does.

### Verdict

**Would I sign it? Yes, if 1, 2 and 5 are fixed.** Watch is the fair word, and firmer than the memo says.

| | Model | My blind view | After the review |
|---|---|---|---|
| Odds, bear / base / bull | 59 / 34 / 7 | 55 / 31 / 14 | 58 / 34 / 8 |
| Value | $2.31 | $2.71 | **$2.51** |
| Start buying | $2.04 to $2.72 | $2.10 to $3.90 | **$2.25 to $2.99** |
| Word on price | Avoid | Start buying, small | **Watch** (line at $3.74) |
| Good February, odds | 38% | 40% | 38% |
| Range after good news | $3.23 to $4.37 | $2.90 to $5.30 | $3.50 to $4.78 |
| Range after weak news | $1.32 to $1.76 | $1.60 to $3.00 | $1.44 to $1.93 |

The last column is the model with two changes only: odds of 58, 34 and 8, and the bear floor at 12% of today's price. If one count tells little, the top after good news is $3.80, still above the price.

**Strongest case against my own view:** two facts nobody outside knows, the truck makers' share and the price a mile, each turn the word to Avoid alone. My fix rests on one point of odds that no record can fix that finely. The stricter test still says Avoid.

**What would change the word**
- **To Start buying:** a price under $3, or a good February count by the number in 5.
- **To Avoid:** the 1,000-truck goal cut, no count given in February, a share sale of $500M or more under $3, or a truck maker's share near 20%.
