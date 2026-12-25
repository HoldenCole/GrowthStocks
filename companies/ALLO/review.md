# Skeptic reviews of ALLO and what changed

Two fresh readers attacked the folder, one after the other. Both would sign Watch. **After the second revision the word is Watch, by one cent.** The top of my range is $0.736 and the price is $0.747. The first review and its answers are further down, as they were written then.

# Second review

Full text: `data/skeptic_raw_2.md`. They reproduced every number. I wrote each new input with its reason in `data/spot_check.md` (Part 6), changed them together, and ran the model once. No input changed after that run. Sizes are in Part 7.

| US$ per share | Before | After | The reviewer's own |
|---|---|---|---|
| Bear / base / bull value | 0.02 / 0.17 / 3.49 | 0.08 / 0.28 / 2.98 | 0.06 / 0.18 / 3.33 |
| Weights | 38 / 45 / 17 | 38 / 44.7 / 17.3 | 38 / 45 / 17 |
| Weighted value | 0.68 | 0.67 | 0.67 |
| Start buying | 0.54 to 0.75 | 0.55 to 0.74 | 0.55 to 0.74 |
| Buy more | 0.41 to 0.54 | 0.42 to 0.55 | 0.41 to 0.55 |
| Strict start range | 0.18 to 0.25 | 0.50 to 0.66 | 0.44 to 0.63 |
| After any win | 1.96 to 2.61 | 1.74 to 2.32 | 1.87 to 2.49 |
| After "carry on" | 0.47 to 0.65 | 0.49 to 0.65 | 0.46 to 0.61 |

| # | Point | Verdict | What I did | Effect on the top |
|---|---|---|---|---|
| 1a | A lone small company cannot launch as fast as a large one | Right | Bull alone now takes six years to full use, a buyer still four. The reviewer took one year, I took two: even at six years the bull sells half as much again in year three as Amtagvi, the best launch by a small company. Base alone is already slower than Amtagvi and Aucatzyl, so it stays | -6 cents |
| 1b | Savings in a delay are half to fully earned | Kept in full | The board's own record: cash use was 28% lower for five quarters after May 2025. I count half that rate. The reviewer's case for less, that costs "will continue to increase", is shown as a test. Lower cost from fewer patients in 2027 was already in: 132 in base against 138 in bull | none; half would be under 1 cent |
| 2 | 3 of 8 is fair, rounding it down and slowing the launch count one fact twice | Right | Weight 17.3%, not rounded | +1 cent |
| 2 | "Fixed before counting" is overstated | Right, my error | Said so in the memo and in spot_check. The winners were known, only the bottom number was open | none |
| 3a | The Enrol tab gives six months to the wrong group | Right, my error | Fixed. Events now come three to four months sooner. The company's own six months between the last event and the result keep the main dates. The base early look moves to September 2027 | +4 cents with the board free to close |
| 3b | Share sale of $15M is too small | Right | $30M: base is $28M short at the main result, and the company sold about $7M a quarter outside its offerings. $50M gives a top of $0.72, $100M $0.69. Both are in the memo | -1 cent |
| 3c | Sales after a reverse split go at lower prices | Right | The 2027 sale is priced 25% under today, from four cases | -1 cent |
| 3d | Bull on time is slightly kind | Partly | Kept. One case must hold the company's plan. One quarter late gives $0.70 | none |
| 3e | Shares after a win at three quarters of value | Kept | The house rule asks for the case's own value. The test gives $0.72 | none |
| 4 | The board should close at the early look when that pays more | Right, against the house rule | Built in. Bear and base close after "carry on". I found no board that did this, and say so. If it never closes, the top is $0.68 | +6 cents |
| 5 | The strict figure contradicts the memo's own list | Right, my error | Patients, launch, price and buyers now move together at 2, 3 and 3 of 8. The memo no longer says "far too dear" | none on the headline |
| 6 | Wrong label on one test, old note in `strict_check.py` | Right | Both fixed. I also found two rows on the Events tab that were one quarter off, and fixed them | none |
| 7 | Growth passes only on a technicality | Right | The memo says that growth from almost nothing cannot be measured and gives sales in dollars | none |

**Where I differ from the reviewer.** The launch is slower than theirs, the share sale larger, and the base early look sooner. These nearly cancel. We land on the same range.

**Strongest argument against my word.** Three single changes, each defensible, turn it back to Start buying: a sale of $18M or less, a lone launch one year slower instead of two, or a bull weight of 17.7%. Of 216 mixes of the open choices 71 say Start buying, and 20 of 54 at my own weight. What would settle it is an enrolment count: nine or more a month makes the top $0.86.

**Strongest argument the other way.** The board's freedom to close is worth 6 cents and no board was found that used it. Without it the top is $0.68, and the drug must do more of the work.

# First review

A fresh reader attacked the first draft. Full text: `data/skeptic_raw.md`. They reran the sums and found no error in them. They would sign Watch, not Start buying. I checked their claims, wrote every new input with its reason in `data/spot_check.md` (Part 4), and ran the model once. No input changed after that run.

**At that time the word stayed Start buying, by half a cent.** The top of my range is $0.752 and the price is $0.747. That is a coin toss between Start buying and Watch, and the memo says so. I would wait for $0.68.

| US$ per share | Before | After |
|---|---|---|
| Bear / base / bull value | 0.01 / 0.20 / 3.26 | 0.02 / 0.17 / 3.49 |
| Weights | 38% / 44% / 18% | 38% / 45% / 17% |
| Weighted value | 0.68 | 0.68 |
| Fair value used for the range | 0.79, with the big idea | 0.68, without it |
| Start buying | 0.66 to 0.89 | 0.54 to 0.75 |
| Buy more | 0.49 to 0.66 | 0.41 to 0.54 |
| Strict start range | 0.31 to 0.41 | 0.18 to 0.25 |
| Start range after a trial win | 2.25 to 3.01 | 1.96 to 2.61 |
| Start range after "carry on" | 0.58 to 0.78 | 0.47 to 0.65 |

| # | Objection | Verdict | What I did | Effect on the top of the range |
|---|---|---|---|---|
| 1 | The bull weight does not match its own list | Right | One rule (I wrote "fixed before counting", which claimed too much, see the second review): approved for blood cancer, two full years on sale, $1.2B in a year within six years. 3 of 8 pass, so 17%. I did not take 3 of 11: solid tumours and Ryoncil have other doctors and buyers. The memo shows 3 of 7, 3 of 8, 3 of 9 and 3 of 11. The first two give Start buying, the last two Watch | -3 cents |
| 2 | The big idea decides the word | Right | Dropped. The size is the company's own illustration and the odds had no source. Shown as a test | -14 cents |
| 3 | The memo leaves out the 18-month delay | Right, my omission | In the memo. Base is now 9 months late and bear 18. The weighted slip is 11 months, before 8 | -5 cents |
| 4 | The strict range is nearer the truth | Partly | The memo gives strict and partly linked values and says why they differ. I keep the whole cases as the headline, as the house rule asks. On every partial link I tested, the price is too dear | none |
| 5 | Trial odds are fair, list incomplete | Right | COBRA and E1910 added: 7 of 13. The small sample counted partly twice, so one point back. Base stays 47% | none |
| 6 | Bear and base about right, slightly harsh | Partly | The board now saves money during a delay, as it did in 2025. I did not add a 5% chance of closing now: neither of us found a board that did so in the middle of such a trial. The new bylaws are in the memo | +0.5 cent alone, +2 with the later dates |
| 7 | "No cell therapy has passed about $2B" is wrong | Right, my error | Carvykti sold about $2.5B in four quarters. Fixed in the memo and the Frontier tab. It also showed that my launches were too slow. Bull now takes 4 years to full use and base 5 | +7 cents |
| 8 | Patients, price and costs slightly kind | Partly | Royalties raised to 22%, 19% and 17%. I keep the price: Medicare's payment of $562,501 for Yescarta is built on the US selling price. No new evidence on cost or on the 75% share | -1 cent |
| 9 | Later changes badly told | Right | The memo says six, gives the size of the largest and says it helped | none |
| 10 | `event.json` leaves out the early stop | Right, my error | The loss range is now $0.00 to $0.10. The text names both dates and the 81% chance of "carry on" | none |
| 11 | Shares | No error found | None | none |
| 12 | Cash ties | No error found | The gap between the two cost guides stays in `data/spot_check.md` | none |
| 13 | Growth passes only in the bull case | Right | The memo already said so | none |
| 14 | Base sales quoted as $450M | Right, my error | Text fixed: the model has $440M in 2036 | none |

**What decides the word.** Two changes in favour of the shares that the reviewer did not ask for: the faster launch and the saving. Undo the first and the top is $0.68. Undo the second and it is $0.73. Both give Watch. The evidence for them is real launches and the company's own 2025 cuts. Undoing the later dates or the lower bull weight lifts the top by 3 to 4 cents.

**What I rejected.** The bull weight of 13%, the lower price, the 5% chance of closing now, and the strict range as the headline. Reasons are above.

**Not confirmed.** Sales of Omisirge. The study of late trials, COBRA and E1910 were seen only in search summaries. Three of the four Carvykti quarters come from the reviewer's search, though Legend's own nine-month income fits two of them.

**Strongest argument against my word.** Half a cent is less than a day's move. The likely news in 2027, "carry on", puts the top of my range at $0.65, under today's price. One more failure on the list, one more quarter of delay, or any partial link between inputs gives Watch or worse. I accept that. The rule gives Start buying, and I did not move an input to change it in either direction.
