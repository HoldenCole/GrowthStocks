# Skeptic review of FDMT and what changed

A fresh reader with no stake in the model attacked it. Full text: `data/skeptic_raw.md`. They reran my numbers and got the same results. They would sign Watch if objections 1 to 4 were fixed. I checked each point at source, wrote every new input with its reason in `data/spot_check.md` (section F), changed all of them together and ran the model once. **The word stays Watch, but for a weaker reason.** Before, the price was within 25% of the range. Now it is 49% above it, which is too dear on price alone. Only a dated event, the 4FRONT-1 result, keeps it at Watch.

| Per share, $ | Before | After |
|---|---|---|
| Bear / base / bull value | 0.49 / 8.59 / 49.06 | 0.58 / 8.57 / 41.88 |
| The same, if 4FRONT-1 wins | 0.66 / 11.11 / 54.15 | 0.66 / 10.78 / 45.40 |
| The same, if it misses | 0.29 / 1.58 / 14.97 | 0.48 / 1.76 / 15.40 |
| Weighted value: today / after a win / after a miss | 7.18 / 11.05 / 0.99 | 5.60 / 8.40 / 1.02 |
| Case odds | 63.9% / 26.8% / 9.3% | 71.8% / 19.9% / 8.3% |
| Start buying | 6.14 to 8.19 | 4.78 to 6.37 |
| Buy more | 4.68 to 6.14 | 3.73 to 4.78 |
| Start range on the day of a 4FRONT-1 win | 9.77 to 13.03 | 7.42 to 9.89 |
| Start range on the day of a miss | 0.87 to 1.16 | 0.89 to 1.18 |
| Stricter test: value, start range | 2.17, 1.77 to 2.36 | 1.72, 1.38 to 1.84 |
| Reviewer's tied version: value, start range | 5.77, about 4.95 to 6.58 | 4.35, 3.69 to 4.92 |
| Weighted return a year, 5 years / 10 years | 4% / 7% | -1% / 4% |

| # | Objection | Verdict | What I did | Before to after |
|---|---|---|---|---|
| 1 | The stricter test is too low. Tie all sales inputs at the launch record's odds | Half right | For total sales the tied version is nearer the truth, because the record measures patients times price. The memo shows it and says so. `strict.json` keeps the shared rule: I found no source for a cause that ties price to use. Evidence points the other way, as cheap Avastin leads | Tied version 4.35, shared rule 1.72. Neither reaches the price |
| 2 | Lyfgenia with Zynteglo at $436M is a company total | Right, my error | Confirmed at the company's own release: three drugs, no split. Now three lines with their last known figures. I reread all the launch figures and found two more errors of mine: Papzimeos has a figure ($72.9M in a quarter), and Cimerli belongs on the list by its own rule | 23 launches to 27. Weighted value -1.04 |
| 3 | A registry does not show 70,000 new patients | Right, my error | The paper counts 1,108,707 people before its filters. The claim is gone. 70,000 stays only as a stress test | No change in value |
| 4 | The reason for leaving out the big idea is stale | Right | On the bull's own terms it is worth $82.56, more than the bull after two wins ($47.42). New reason: the one drug behind it already counts in the bull's odds. Four versions in the memo | See below |
| 5 | The word is thin, show small changes | Right | In the flip table | Price or patients +12%: Watch, for the event. -6%: Too dear |
| 6 | Outlook is missing. A win could send the shares far above my value | Right | Added at a $93M market value. The memo says the shares could go far above my range. As the reviewer advised, I did not raise the value | No change in value |
| 7 | The bull sells $350M at $56.90 the day after a win | Right | New shares now sell at the lower of the case value and today's price times 0.95, 1.04 or 1.52. Those are the lower quarter, middle and upper quarter of nine eye companies after a final-stage win | Base $11.67 to $9.86, bull $56.90 to $14.41. Weighted value -0.73 |
| 8 | A board would cut spending after a first miss | Right | $25M saved in late 2027, spent in 2028 if the second trial wins | Weighted value +0.06. At $0 or $45M: 5.53 or 5.65 |
| 9 | Management's own figure of 20% of new patients is left out | Right | In the memo, next to my 6.6%, 13.6% and 24.5%. Doctors named 30% to 40% in another question, so I kept the inputs | No change. Bull at 20%: 5.02, Too dear |
| 10 | The bear shows 904M to 993M shares that are never sold | Right, my error | That case now sells no shares after June 2027. About 80M when it is sold or closed | 993M to 96M in 2036. No change in value |
| 11 | Eylea is entered at 2016. The second active part is left out | Right | Eylea family at $5,968M (2024). The memo names the part against VEGF-C and says no controlled trial has shown a gain | No change in value |

**The big idea, with and without.** Sales of $5B a year, with odds of about 2%.

| Version | Weighted value | Start range up to | After a win, up to | Word |
|---|---|---|---|---|
| Left out, as in the model | 5.60 | 6.37 | 9.89 | Watch, for the event |
| 2% out of the bull, my first terms | 5.99 | 6.67 | 10.56 | Watch, for the event |
| 2% out of the bull, the bull's own terms | 6.41 | 7.08 | 11.27 | Watch, for the event |
| 3% out of all three cases, the bull's own terms | 7.91 | 8.67 | 13.89 | Watch, by price |

The reviewer showed that taking 3% from all cases gave Start buying in my first draft. After the corrections it no longer does.

**What moved the value most.** Switched on one by one: the corrected launch list, -$1.04. The price of new shares after a win, -$0.73. The true gap to Eylea back to its fixed average of -1.9 letters, +$0.14. On the list, Genetix and Cimerli weigh about the same, near $0.56 each.

**What I changed after seeing a first result.** No input. After the run I added output only: the top of the range after a win for every test, the four versions of the big idea, and the drug price at which each word starts.

**What I rejected.** The tied test in `strict.json` (1), for want of a sourced cause. A value of about $6.80 with a start range up to $7.75: the reviewer fixed Genetix alone. They had tested Cimerli and Byooviz as an option, but could not find a sales figure. I found one for Cimerli, $52.4M in one quarter, from the company. And the reviewer kept the $56.90 price as a test, while I put a real price in the model.

**Not confirmed.** Nine of the 27 sales figures are secondary: Jetrea and Zolgensma from news reports, and seven gene therapies from one trade list. Beovu and the three Genetix drugs come from company filings that I saw only through a search extract. Today's sales of Lyfgenia and Zynteglo apart are not published. If Lyfgenia were above $390M my value would be $5.86. The number of new US patients traces back to management.

**Strongest arguments against my verdict.** From below: the Watch hangs on 41 cents. A drug price 4% lower, or patients 6% lower, takes the range after a win under today's price, and the word becomes Too dear. From above: the launch list rules the value. Retina injections alone would give $9.89 and Start buying. If doctors see 4D-150 as one more injection and not as a gene therapy, I am too low.
