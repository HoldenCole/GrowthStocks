# ALLO: skeptical portfolio manager's review, 25 December 2026

Draft: Start buying, small, at $0.747. Start $0.66 to $0.89, buy more $0.49 to $0.66, weighted $0.68.

I reran `independent_check.py` in a scratch copy. It gives the same `reruns.json`, and the workbook ties to it. The arithmetic is sound. My quarrel is with the bull weight, one missing fact, and the word. Cents are changes in weighted value unless I say "top", which means the top of the start range ($0.889). The top must stay at or above $0.747 for Start.

## Would I sign it?

**No, not as Start buying. Yes as WATCH, with the early look due in mid-2027 as the event.**

| | Draft | Mine |
|---|---|---|
| Weights | 38 / 44 / 18 | 38 / 49 / 13 |
| Values per case | $0.01 / $0.20 / $3.26 | unchanged |
| Weighted | $0.68 | $0.53 |
| With the 1.2% big idea | $0.79 | $0.64 |
| Start buying | $0.66 to $0.89 | **$0.54 to $0.72** |
| Buy more | $0.49 to $0.66 | **$0.40 to $0.54** |
| Top without the big idea | $0.751 | $0.58 |
| Start range after a trial win | $2.25 to $3.01 | $1.89 to $2.51 |

The price is 4% above my top, so this is a near miss, not a condemnation.

## Objections, most serious first

**1. The bull weight does not match the draft's own list. JUDGMENT, with an inconsistency. Too high by 15 cents (top -17).**
- `spot_check.md` Part 1, fixed before the first run, justifies the bull with "3 of 9 approved cell therapies passed $1B". Three of nine gives about 13%, not 18%. The 3 of 7 that supports 18% appears only in the later cross-check. The big idea still uses nine ("none of nine"). One memo, two denominators.
- My list, rule first: approved cell therapies for cancer or transplant with a sales record, passing if sales reach about $1.2B a year within five to six full years. That is what the bull needs (1,212 in 2034, 1,390 in 2036).

| Passed | Failed |
|---|---|
| Yescarta, Breyanzi, Carvykti | Kymriah (peak 587), Tecartus (about 400), Abecma (peak 472), Aucatzyl (113 in nine months of 2026), Amtagvi (253 in nine months), Tecelra (sold for 55), Omisirge (owner lost to its lender), Ryoncil (115 in its first full year) |

- That is 3 of 11. Blood cancer CAR-T plus the two donor or ready-made products is 3 of 9. Aucatzyl, Amtagvi and Ryoncil are young, so 3 of 11 is a little harsh.
- All three winners were sold by very large companies. None of the donor or ready-made ones passed.
- Share of approvals held by bull plus idea: 41% at a weight of 18%, 32% at 13%, 27% at 10%. So 10% to 13% is right and I take the kind end.
- Cross-check: average equity after a win at the main result, less cash, is $873M in the draft and $680M in mine. In the IMTX and ALLO folders, owners after approval run from 0 (Gamida), 55, 102 and 462 to 1,040, 2,050, 2,560, 2,590 and 7,800. Mine is not harsh.
- Fix: 13%, with the list in the memo. The flip is at 13.8% to 13.9%.

**2. The big idea decides the word. JUDGMENT. Top +14 cents.**
- Without it the top is $0.751 against $0.747: half a cent, less than a day's move. `MODELER_BRIEF.md` says the idea must not decide the word. With a 15% bull and no idea the top is $0.65.
- Size is the company's own "illustrative" picture. Odds are 26% x 1/11 x 1/2. The last two are conventions, not evidence.
- It does not overlap the bull in the arithmetic (the bull stops at $1.4B, and 20% was cut to 18%).
- It does need more than the present trial. $3.5B at $0.55M is about 6,400 patients. The bull finds 2,712 fit, test-positive Americans.

**3. The memo leaves out the trial's own delay. ERROR of omission. Too high by 3 to 10 cents.**
- In March 2025 management guided to the EFS early look in the first half of 2026, the main result around the end of 2026, a filing in 2027, and enrolment full around the first half of 2026 ([4Q24 call](https://uk.investing.com/news/transcripts/earnings-call-transcript-allogenes-q4-2024-earnings-beat-expectations-93CH-3979281)). Now: mid-2027, mid-2028, end of 2027. **An 18-month slip in the main result since then.** The dossier says only that dates moved "early".
- Base rates seen in search summaries only: 70% of 582 breast cancer trials ran late; among 1,260 randomised trials that finished late, the median delay was 12 months; 24% of a Japanese group's trials filled on time. ZEST, a blood-test trial, randomised 40 of a planned 800.
- The draft's weighted slip is about 8 months, with 18% of the weight on time. That is slightly kind. One more quarter in base alone: -4. In every case: -8 (top $0.81). A year: -21 (top $0.68, Watch).
- Base cash of $55M sits $5M above the model's $50M floor, so one quarter halves the base value ($0.20 to $0.10). The memo should say so.

**4. The strict range is nearer the truth. JUDGMENT. At links of 0.25 to 0.5, too high by 28 to 36 cents (not added to objection 1: they overlap).**
- Fully tied gives $0.68. Fully apart gives $0.24. I drew the six groups with partial links, using the draft's own weights:

| Link between groups | Weighted | Start range |
|---|---|---|
| 0 | $0.24 | $0.31 to $0.41 |
| 0.25 | $0.32 | $0.37 to $0.49 |
| 0.5 | $0.40 | $0.44 to $0.59 |
| 0.75 | $0.50 | $0.52 to $0.70 |
| 1 | $0.67 | $0.65 to $0.88 |

- Start needs links well above 0.75. Good trial data help uptake and buyers. They do not set Medicare's price or cure slow enrolment. I put the link at about 0.25 to 0.5.
- `strict.json` follows the rule in `shared/strict/README.md`: every input that differs by case is in one group.
- A smooth version, with all inputs sliding together between the three cases, gives $0.676. Three cases are not too coarse.

**5. Trial odds are fair. No change needed; at most -5 cents.**
- Conditional on reaching a result, the three cases average 44% to win and about 36% to be approved. After lack of money it is 26%. Halfway between the industry's 11% from Phase 2 and 44% from Phase 3 is 27%.
- My own simulation (87 events, clearance drawn from 7 of 12 and 2 of 12, watched patients at the three published rates) gives a win in 28%, 51% and 67% of runs if 60%, 75% and 85% of cleared patients stay well for two years. The older cells kept 24 of 42 points at one year, or 57%. So 47% needs better durability than was seen, which small tumours may give.
- Small sample is counted twice in part: inside the -12 and again in cutting a factor of 7 to 1.5. Worn-off effect is counted once. The +10 is modest. These roughly cancel.
- The list of 11 is incomplete both ways. COBRA (bowel, DNA clearance as the goal) stopped for futility with 3 of 7 watched against 1 of 9 treated clearing. E1910 (blinatumomab in remission) won. Seven of 13 is 54%: no change. Add them, because COBRA shows watched patients can "clear".
- The early-look share (18% of wins in base) fits management's "small amount of alpha". No futility rule is disclosed for 2027.

**6. Bear $0.01 and base $0.20 are about right. At most +3 cents.**
- Closing today does pay about $0.70. But Concentra's Cargo, Elevation, Kronos, Allakos and IGM all sold after a drug or partner had failed. I found no board that closed in the middle of a pivotal trial with good early data.
- A 5% chance of closing now, taken from bear and base, adds 2 cents.
- Left out of the memo: on 15 December the board tightened its bylaws on holders' nominations and proposals ([8-K](https://www.sec.gov/Archives/edgar/data/1737287/000119312526501282/d131223d8k.htm)). That makes an activist payout less likely.
- If bear cuts spending by 30% from 2028 it reaches its result and is worth $0.03 (+0.5).
- After a win at the main result, base equity is $172M including $55M of cash. That is low. A buyer paying double adds 3 cents.

**7. "No cell therapy has passed about $2B" is wrong. ERROR. Slightly too harsh.** Carvykti sold 555 + 597 + 657 + 710 = about $2.5B in the last four quarters ([Legend 3Q26](https://www.sec.gov/Archives/edgar/data/0001801198/000180119826000026/a991earningsreleaseq32026.htm)). Still none at $3.5B, so the 1 in 11 stands. Fix the memo and the Frontier tab.

**8. Patients, price and costs. JUDGMENT. Mildly kind, -1 to -5 cents.**
- Net price of $0.50M: on the memo's own figures Yescarta earned about $403,000 a patient worldwide. My blend of the draft's US and European prices is about $0.45M in base and $0.49M in bull. Mix may explain the gap. Price 20% lower costs 21 cents.
- US royalties of 17% and 15.5% sit below the dossier's "high teens to low twenties": -1.
- Cost per dose of $45,000 leans on a target seen second-hand. Doubled: -4.
- Bull share of 75% against Breyanzi is the largest single lever. At 58%: -19 (top $0.68).

**9. Later changes. PRESENTATION.** `spot_check.md` states all six honestly. The memo says "five", gives no sizes, and does not say the largest one helped (+4.6 cents, second share sale removed). None flipped the word. Undoing that one alone leaves a top of $0.84.

**10. `event.json`. PRESENTATION.** Win range and 31% tie to the model. "Lose" at $0.00 to $0.01 leaves out the 12% stopped at the early look ($0.09 to $0.12). Name the first event as mid-2027, where 81% is "carry on". At my weights: chance 0.30, win $1.89 to $2.51.

**11. Shares. No error of size.** 346.47 + 16.71 + 2.32 = 365.49M ties to the 10-Q cover, the note and the Form 4s. No warrants on ALLO stock found. No sale programme use was reported to 30 September, the count moved only 0.19M by 3 November, and no offering filing appears since. Sales after 3 November cannot be seen. If the 4.7M performance awards and 1.5M staff-plan shares come on top: -1.

**12. Cash. Ties.** 29.3 + 263.7 + 95.9 = 388.9, plus 10.3 restricted. Base agrees with "into the first quarter of 2029". The 4Q26 gap between the $225M and $165M guides is disclosed only in `spot_check.md`. Spending 15% higher: -7.

**13. Growth and frontier fit.** Frontier: yes, narrowly. Growth passes only in the bull case, as the memo says. Today's $4.6M is a one-off, so growth has no base to measure from.

**14. Base case text.** The Summary tab (A38) and Base tab (A2) say base sales are "about $450m in 2036". The model has $428M.

## Strongest argument against me

Seven blood cancer CAR-T drugs are a fair peer set, and 3 of 7 supports 18%. The price is below cash per share, insiders bought at $0.789, and a win pays three times. At 14% the word flips back.

## Not verified

Allogene's investor site and Fierce Biotech refused me (403), and PMC asked for a browser check. I left them. Delay rates, COBRA, E1910, ZEST, Ryoncil and Carvykti quarters are from search summaries. Sales of the other cell therapies are from the IMTX folder.

**Would I sign it: no as Start buying. Yes as Watch, with a 13% bull weight, the list, and the 18-month slip in the memo.**
