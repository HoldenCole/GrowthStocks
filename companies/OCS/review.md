# Two skeptic reviews of OCS and what changed

Two fresh readers with no stake in the model attacked it, one after the other. Full texts: `data/skeptic_raw.md` and `data/skeptic_raw_2.md`. Both times I checked each objection at source, wrote down the new inputs, changed them together and ran the model once. The first review moved the signal from Watch to Start buying. The second moves it back to Watch, on one dated event only.

| Per share, US$ | First version, at $8.42 | After review 1, at $8.34 | After review 2, at $8.34 |
|---|---|---|---|
| Bear / base / bull value | 1.57 / 3.50 / 15.88 | 1.74 / 4.49 / 22.36 | 1.38 / 3.16 / 11.45 |
| Case odds | 35% / 45% / 20% | 35% / 45% / 20% | 55% / 30% / 15% |
| The same, if PIONEER-1 wins | 2.86 / 6.92 / 26.68 | 2.89 / 7.81 / 34.45 | 2.58 / 6.14 / 18.86 |
| The same, if it fails | 1.22 / 1.30 / 1.78 | 1.24 / 1.32 / 1.64 | 1.02 / 1.09 / 1.40 |
| Average if it wins / fails | 12.22 / 1.33 | 14.12 / 1.33 | 8.05 / 1.08 |
| Chance PIONEER-1 wins / of approval | 36% / 25% | 45% / 32% | 34% / 22% |
| Weighted value | 5.30 | 7.10 | 3.43 |
| With the big idea | 5.73 | 7.72 | Left out |
| Start buying | 4.64 to 6.19 | 6.41 to 8.55 | 2.73 to 3.64 |
| Buy more | 4.05 to 4.64 | 5.27 to 6.41 | 2.43 to 2.73 |
| Stricter test: value / start buying | 3.78 / 3.33 to 4.44 | 4.86 / 4.41 to 5.89 | 2.59 / 2.02 to 2.69 |
| Range after a win / stricter | | 13.65 to 18.20 / 9.09 to 12.11 | 7.24 to 9.66 / 4.83 to 6.44 |
| Weighted return a year, 5 / 10 years | 0% / 4% | 6% / 7% | -9% / -1% |
| Signal | Watch, by event | Start buying, by 2% | Watch, by event |

## Review 2: each objection

| # | Objection | Verdict | What I did | That change alone, on the version before |
|---|---|---|---|---|
| 1 | The big idea is smaller than the approved bull | Right, my error | Dropped. It was the bull case with wider use working, which the bull already counts at 30%. I found no sourced idea that is clearly larger | Top of the range $8.55 to $7.90 |
| 2 | The net price is too high. "Tepezza kept 58%" was a forecast | Right, my error | Read at source: a company statement on approval day. Out. Price is now $60,000 / 80,000 / 100,000, from Medicare's $73,093 per Acthar prescription, the 20% that rare-disease drugs give up, and the chief executive's $100,000. I read the three insurers' policies: they refuse Acthar. The royalty from abroad follows, 3 / 9 / 28 | $7.10 to $5.13 |
| 3 | The bull case is too likely | Right | One rule for all three cases. Eight real launches split three small, three middle, two large. The approved worlds now split 36% / 37% / 27% | $7.10 to $5.66 |
| 4 | The trial date is the earliest possible | Right | 15 May 2028: the middle of the stated window, mid-February, plus three months of usual slip. Waiting costs $15M more | $7.10 to $6.67 |
| 5 | One win is enough too often | Right | Halved to 5% / 10% / 15%. Not zero: the FDA approved Syfovre after one win and one miss | $7.10 to $6.88 |
| 6 | Staff awards are too low before sales | Right | 3% a year to 2030, 1.5% after. Peers of this size before sales: middle 1.9%, average 2.6%. Oculis in 2027: 3.4% | $7.10 to $6.80 |
| 7 | The odds use a ceiling as the estimate | Right | The small trial now counts 1.3 / 3.7 / 10.3 times, by a standard test, not 2 / 5.8 / 16.7 | $7.10 to $6.45 |
| 8 | The signal is inside the noise | Right | It no longer is, by price. The price is 129% above the top of the range | |

**What moved the value most.** The price of the drug ($1.97), the case odds ($1.44) and the small trial's weight ($0.65), each alone on the version before.

**Where I did not follow the second reader.**

- They would sign $60,000 / 100,000 / 160,000 for the price. Nothing on record supports $160,000 after discounts, so I stop at $100,000. With my last prices the value would be $4.47.
- They said one in eight launches gets as big as the bull, so its weight should be 8%. That count was for a $2 billion drug. My bull now sells about $1 billion, and two of eight launches passed the line. So 15%.
- They left the trial odds as they were, with a warning. I lowered them.

**The Watch rule, both ways.** By price: no. Watch ends 25% above the range, at $4.55. By a dated event: yes, narrowly. After a PIONEER-1 win my range would be $7.24 to $9.66, which holds $8.34. `event.json` says so. Two warnings: the stricter range after a win ends at $6.44, and if the case odds stayed fixed after a win the range would end at $7.24.

**A side effect.** The case odds come from launch sizes, but each case also carries its own trial odds. More weight on bear lowers the chance of approval from 26% to 22%. At the old case odds the value would be $4.20. The signal would be the same.

**About the big idea after the cuts.** The old idea is worth $31 a share today. The approved bull is worth $22, or $27 if wider use works. At the chief executive's $100,000 the idea itself falls to $27. So the two are the same future at about the same size. I left it out before I ran the numbers, and I did not put it back.

**What I changed after seeing the result.** No input. I fixed one line of code: no chance of a win now makes the price fair, and the script did not expect that.

**Not confirmed.** What insurers would pay for privosegtor. How many filings with one win and one miss the FDA refused. Whether the $100,000 is a list price: I read it so. How often eye trials run late, as I found figures only for all diseases.

**Strongest argument against my verdict.** Viridian and Belite are worth about $4 billion or more after winning. If the market paid Oculis half of that on a win, today's price would be fair at my odds. My value on that day is about $680M, near Ocular.

## Review 1: each objection

| # | Objection | Verdict | What I did then | Still in the model? |
|---|---|---|---|---|
| 1 | The win column is weighted wrongly | Right, my error | Averages after a win count each case by how often it wins. A check ties odds, win, failure and value | Yes |
| 2 | The starting odds are cut twice | Right, my error | One chain, each step once. It gives back the published rates for a typical drug | Yes, with less weight on the small trial |
| 3 | "New shares take 14% off" is mostly staff awards | Right, my error | The two are apart. Staff awards went from 3% for ever to 2%, then 1% | The split, yes. The rates are now 3%, then 1.5% |
| 4 | "The FDA wants both trials" is overstated | Half right | One win may be enough: 10% / 20% / 30% | Halved |
| 5 | Acthar is quoted by the vial, not the course | Right, my error | Price by the course, times Tepezza's 58% | No. The course is a label dose, and the 58% was a forecast |
| 6 | Viridian and Belite's values are left out | Right | Shown in the memo | Yes |
| 7 | The bear share sale never happens, and base shows two prices | Right | Labels | Yes |
| 8 | Two facts are missing | Right | The 90,000 people in claims, and that the retraction does not touch privosegtor | Yes |

I rejected two claims in review 1: a 25% starting chance taken as given, and that nobody said two trials are needed. The chief executive said it on 9 November 2026.
