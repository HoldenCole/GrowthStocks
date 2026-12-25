# Skeptic review of KYTX and what changed

A fresh reader attacked the model. Full text: `data/skeptic_raw.md`. They reran the second calculation and every published number came back. They raised 12 points and would sign Avoid, not Watch, with a fair value of 2.93. I checked their points at source and accepted most of them. **The word goes from Watch to Avoid.** My value then ended below theirs. A second round raised it to 2.61. That comes first here.

## Second round

Three points were checked against the record of comparable companies. Values and reasons were written in `data/spot_check.md`, Part 7, and on the Record tab. **The word stays Avoid. The range was too low, and it goes up.**

| US$ per share | Before | After the second round |
|---|---|---|
| Bear / base / bull value | 1.58 / 1.57 / 1.76 | 2.47 / 2.48 / 3.04 |
| Weighted value | 1.62 | **2.61** |
| Start buying | 1.20 to 1.65 | **2.01 to 2.68** |
| Buy more | 0.90 to 1.20 | 1.70 to 2.01 |
| Strict start range | 1.18 to 1.60 | 1.98 to 2.64 |
| Start range after an FDA yes (63%) | 2.01 to 2.69 | 2.36 to 3.15 |
| After a refusal (37%) | 0.00 to 0.03 | 1.60 to 2.13 |
| After a yes and a myasthenia win, shares still listed | 0.24 to 1.95 | 3.32 to 4.43 |

| # | Point | What the record says | What I did | Alone, on the version before |
|---|---|---|---|---|
| 1 | Money before the FDA day | 11 of 17 companies with about a year of cash sold shares in the six months before their date. Average size 28% of market value, about 2% under the last close | $60M, which is chance times size, at 15% under today's price. Before: $10M | +0.44 |
| 2 | Worth of a refused company | Seven refused over the factory: 2.95 times cash less loans, three to six months later. Seven over the data: 2.11 times. Price against the day before, all 21: 0.78 | The averages. Before: my own estimate. My value now drops to 0.77 of the day before, close to the record | +0.31 |
| 3 | Price of new shares after a yes | 6 of 11 approvals were followed by a sale within 30 days, at 1.08 times the price before the approval, from 0.31 to 1.63 | In 6 of 11 futures the first $150M is sold at $5.40 after fees. Otherwise at $1.26, what all cases leave less 25% | +0.13 |

Together +0.99. They help each other, because new money also raises what a refused company is worth.

- **One change after the first run.** It gave 2.74. In it a refused company fetched the full record even after a death, and was then worth more than an approved one. That could not be right. Half of the safety events come after the FDA day, so the two market prices now hold for half of those futures. That took off 0.13.
- **The order of the ranges** is now what you would expect: a win lifts the range. The memo also shows the average over all such futures, with sold and closed companies in, marked as not a price to trade at.
- **Strict test and one-change tests** carry the same three points. 58 changes: 57 Avoid, none Watch, one Start buying.
- **It is closer than it was.** After a yes and a win the range would reach 5.29 in 12 of the 58 changes, up from 4 of 49. A bull weight of 29% and not 25% is enough. One more bull name on the list (Papzimeos misses the line by $4M) would do it. The house rule would then allow Watch, on an event with a 10% chance: a yes, a win and shares that still trade.
- **What still leans high.** The two values after a refusal are market prices, and the market pays more than I think a drug is worth. A yes keeps my own value. The sale after a yes assumes the market still pays about $5.29 on that eve. The lists are short, with two very large deals in the first.
- **What still leans low.** If every sale after a yes found the market price, fair value is 2.69. With a sure sale of $97M before the FDA day it is 2.94.

## First round


| US$ per share | Version 1 | After the first round |
|---|---|---|
| Bear / base / bull value | 0.65 / 1.30 / 11.46 | 1.58 / 1.57 / 1.76 |
| Case odds | 45 / 30 / 25 | same |
| Weighted value | 3.55 | 1.62 |
| Start buying | 2.82 to 3.95 | 1.20 to 1.65 |
| Buy more | 2.12 to 2.82 | 0.90 to 1.20 |
| Strict start range | 2.18 to 2.96 | 1.18 to 1.60 |
| Start range after an FDA yes | 3.62 to 4.90 | 2.01 to 2.69 |
| After a refusal | 2.09 to 2.86 | 0.00 to 0.03 |
| After a myasthenia win | 4.51 to 6.26, all paths mixed | 0.24 to 1.95, only shares that still trade, after a yes |
| Chance of an FDA yes / a myasthenia win / its approval | 60 / 63 / 53% | 63 / 60 / 51% |
| Return a year, weighted, 5 years | 1% | -15% |

I wrote every input with its reason in `data/spot_check.md`, Part 5, before the new model existed. Then I changed them together and ran once. No input changed after that. The three cases now have nearly the same value, because nobody knows the case while the company is being sold or funded.

| # | Objection | Verdict | What I did | Effect on fair value |
|---|---|---|---|---|
| 1 | The board knows its case in June 2027 | Right, my error. The largest one | One budget, one price for new shares and one bid until a year of sales is in, as in companies/RNAC. I found the same error in two more places: the model knew if a refusal could be repaired, and if a trial win would be approved | Items 1, 4 and 5 together with the buyer's own spending: -1.44 |
| 2 | The range after a win mixes sold and listed companies | Right, my error of meaning | Only futures in which the shares still trade. That is 26% of the wins after a yes, or one future in ten. The range stops at 1.95, so `event.json` is gone | None on value. It decides the word |
| 3 | Factory margins of two peers are wrong | Right, checked in the 10-Q and the release | Autolus 57%, Abeona 58%, both US GAAP cost of sales. The data site adds research. Plant cost 21 / 24 / 27, not 32 / 35 / 38. Facts, dossier and memo corrected | +0.17 |
| 4 | A refused drug is sold at full price the same day | Right, my error | No buyer after a refusal, until a win or an approval. None of three was bought | In 1. Put back alone: +0.52 |
| 5 | New shares in the bull at two and a half times the price | Right | One price averaged over all open cases, less 25% | In 1 |
| 6 | The two lists are treated unevenly | Right on the reason | One rule: cancer drugs stay in both. Tested without them in both. The odds stay 45 / 30 / 25 | None. Cancer out: 0.97 |
| 7 | "11 of 12" has no source | Right, my error | A linked list: 13 of 17 final placebo trials. CAR-T against usual care: 4 of 5. With the general record that gives 69%, not 72%. The memo explains RNAC's 52% | -0.13 |
| 8 | Safety is best in the case with the most patients | Right, my error | One rule by patients treated: 27 / 29 / 37%, not 35 / 26 / 18% | -0.47 |
| 9 | The strict test cannot be shrugged off | Right | Every test is in the first lines. `strict.json` is gone, because the word is Avoid without it | None |
| 10 | Buyer odds too low | Partly | 4 of 17, or 23.5%. The three refused companies leave the count, because the model has no buyer after a refusal. I do not take 25% or 40%: the seven that nobody bought must stay in | +0.08 |
| 11 | Kite counted twice | Right, my error | Bills of 20.3, not 24 | 0.00 |
| 12 | Presentation | Right | One range, one word, the share that is still listed beside the range | None |

The effects of 3, 7, 8, 10 and 11 are each alone on the old model. All new inputs together take the old model from 3.55 to 3.06.

**What moved the value most.** 1. Who knows what: -1.44. 2. Safety that grows with patients: -0.47. 3. One trial date, the third quarter of 2028, in every case: -0.25. Changes that raised it: the plant (+0.17), buyers (+0.08), one budget (+0.06), and milder refusal odds after a late death (+0.03).

**My own errors, not in the review.** The buyer on the FDA day did not pay for its own spending until the trial result. Put back alone: +0.41. A board that found no buyer had to sell cheaply or close, and now may go on. The link for the Arcellx deal opened another page.

**An earlier change of odds after a value was seen.** In version 1 I raised the bull from 20% to 25% after the first value. It added 0.54 and turned Avoid into Watch. I keep 25% now, because the rule and the lines were fixed before this run. With the first odds, fair value is now 2.30. With today's sales the lines would be 57 and 274, the bull 30% and fair value 2.90. All say Avoid.

**How many tests left each word in the first round.** 49 runs: 48 Avoid, none Watch, one Start buying. That one changes three things at once: an FDA yes, myasthenia approved and no safety event. In three more the range after a win would reach 5.29: the list of patient-made drugs with cancer in, a sure myasthenia approval, and a net price 20% higher. Shares would still trade in about a quarter of those wins.

**What I rejected.**
- *Their values.* I did not aim at 2.93. Mine is lower because I also took away knowledge of the repair and the later approval, and the free ride of the buyer. They tested item 1 alone.
- *25% for a good buyer* and *68% for the trial.* My counts give 23.5% and 69%.
- *A flat 28% for safety.* More patients mean more risk.

**Strongest argument against my verdict.** A good buyer on the day of a yes would pay about 6 a share. I give that 24%, and less after a safety event. If one always came, fair value is 3.75. Still Avoid.

**Also thin.** The odds rest on 20 names, five of them with no sales figure. No death rate for this class is published. The safety odds were set with hand counts of 3, 13 and 49 paying patients. The workbook counts 3, 15 and 58, which would lower fair value by about 4 cents.

**Not verified.** An FDA inspection of ElevateBio, the yearly minimums in the factory contract, the loan's cash floor, the price of the drug, and how much stock made before approval flatters the margins of Autolus and Abeona.
