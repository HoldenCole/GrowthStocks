# Skeptic review of RNAC and what changed

## Third round: failure, new shares and a buyer, checked against real companies

The question was whether two inputs made the range too low. I wrote the rules first, counted, wrote the inputs with their reasons in `data/spot_check.md`, part 7, and ran once. **The word stays Avoid.** One input was too low, one brought a better price but no higher value, and a third, which I looked for in the other direction, was too high.

| US$ per share | Before | After |
|---|---|---|
| Bear / base / bull value | 2.41 / 2.46 / 2.55 | 1.40 / 1.59 / 3.72 |
| Weighted value | 2.46 | 1.93 |
| Weighted value, with the big idea | 2.98 | 2.45 |
| Start buying | 2.35 to 3.14 | 1.91 to 2.68 |
| Buy more | 1.81 to 2.35 | 1.43 to 1.91 |
| Value today if AURORA wins | 4.48 | 3.17 |
| Value today if it fails | 0.25 | 0.56 |
| Start range after a win, with the big idea | 4.38 to 5.84 | 3.24 to 4.68 |
| The same, without it | 3.48 to 4.65 | 2.21 to 3.47 |
| After a failure, on the day | 0.15 to 0.45 | 0.43 to 0.58 |
| Strict start range | 1.51 to 2.07 | 1.35 to 1.80 |
| Chance the shares prove worth less than $1 / more than the price | 64% / 11% | 70% / 7% |
| Return a year, weighted, 5 / 10 years | -9% / -1% | -12% / -3% |

| Point | What the record says | What I did | Alone, weighted value with the idea |
|---|---|---|---|
| After a failure | 48 companies: 1.17 times net cash three to six months later, 0.79 times net cash before the news. 13 more with heavy loans or no cash: middle value $20.9M | 0.79 times Cartesian's cash less loan: $20.5M, or $0.58 on the day. Not a closing | 2.98 to 3.13 |
| New shares after a win | 25 of 51 sold within 30 days, at 1.18 times the last price before, for 48% of their market value. 3 of 51 stopped or sold cheaply within a year | $92M at that price less fees in 49 of 100 wins. The board then goes on, with 6% odds of a stop. Otherwise as before | 2.98 to 2.86 |
| The other direction: an early buyer | 1 of the 51 was bought at a good price within a year. My 20% was two of ten cell therapy companies | 3 of 59, 5% | 2.98 to 2.44 |

**Why does a better price for new shares not raise the value?** Before, my board stopped on the day of a win, because going on was worth $0.40 a share and selling the company $3.10. With new money real boards go on. Then today's holders get about $2.50, more than $0.40 but less than $3.10. If the board took the money and sold the company anyway, the value would be 2.10 instead of 1.93, without the big idea.

**Where I left my own rule.** I had written that I would use net cash after the failure, less every bill and closing cost. For Cartesian that is almost nothing, and my rule also says that a ratio then means nothing. So I measured the same companies on their last balance sheet before the news. I added that second measure after the rule. To the letter the value would be 1.68 instead of 1.93. The word is the same.

**What still leans low.** Companies that did not sell at once often sold later. My model gives Cartesian no such second chance, because the loan floor comes within months. The average of the 13 with heavy loans would give $0.99 after a failure.

**What still leans high.** Companies of this size got a weaker price: 10 of 22 sold, at 0.95. Two of the 25 sales came with warrants, which flatters the price. The price of the sale follows the market price, so a higher price today lifts my value a little. The two lists may lack names I did not find. Winners are easier to find than losers.

**A share sale before the result** is unlikely to be large. **Nothing new** on cash, the trial date or the loan since 5 November.

## Second round: the review


A fresh reader attacked the model. Full text: `data/skeptic_raw.md`. They reran the second calculation and every published number came back. They raised 15 points about the assumptions and would not sign Start buying. They would sign Watch, on one dated event. I checked their points at source and accepted most of them. **The word went from Start buying to Avoid.** That is one step further than the reader went.

| US$ per share | Before | After |
|---|---|---|
| Bear / base / bull value | 0.36 / 1.54 / 32.50 | 2.41 / 2.46 / 2.55 |
| Case odds, with the big idea in the bull | 40 / 44 / 16 | 34.5 / 46.3 / 19.2 |
| Chance of a win / of approval | 53% / 45% | 52% / 45% |
| Weighted value | 5.86 | 2.46 |
| Weighted value, with the big idea | 6.36 | 2.98 |
| Start buying | 5.25 to 7.12 | 2.35 to 3.14 |
| Buy more | 3.94 to 5.25 | 1.81 to 2.35 |
| Value today if AURORA wins, weighted | 10.91 | 4.48 |
| Value today if it fails, weighted | 0.07 | 0.25 |
| Start range after a win, with the big idea | 10.01 to 13.43 | 4.38 to 5.84 |
| The same, without it | not given | 3.48 to 4.65 |
| On the day of a failure | 0.03 to 0.07 | 0.15 to 0.45 |
| Strict start range | 2.18 to 2.96 | 1.51 to 2.07 |
| Return a year, weighted, 5 / 10 years | 10% / 10% | -9% / -1% |

The three cases now have nearly the same value, because on the day of a win nobody knows which case it is. If people knew, a win would be worth 1.05 / 2.27 / 34.97 today.

I wrote every input with its reason in `data/spot_check.md`, part 5, changed them together, and ran once. No input changed after that. Part 6 gives what I repaired and the size of each step.

| # | Objection | Verdict | What I did | Effect, with the big idea unless marked |
|---|---|---|---|---|
| 1 | After a win the board knows at once which case it is in | Right, my error. The largest one | One budget, one price for new shares and one bid until a year of sales is in. Then the board may cut, sell or close. The wait comes from five real boards, 3 months to 3 years after approval. The bidder is blind too | 4.79 to 2.98. Known at approval: 3.11 |
| 2 | World sales against a US model | Right, my error | US sales for every product where I could find them. The Launches tab marks the rest | In 3 |
| 3 | The wrong list | Right on the point, but I did not take their list | Mine has a rule: rare diseases, small companies, first sale since 2010, losers in. 21 drugs and 20 cell and gene therapies, half the weight each. 16 products made for each patient are a cross-check: 3 bull, all blood cancer, none of six outside cancer | 3.71 to 2.98 |
| 4 | "The drug group rises with placebo" is not shown | Right, my error | The claim is gone. I work the odds out with and without the link (71% and 64%) and take the middle. All cases share one set of trial odds | Chance of a win 53% to 52% |
| 5 | The nerve-disease line also moved the bull share | Right, my error | Win odds now change alone. The base chance is already close to the nerve-disease rate | At 45%: 2.15 without the idea. At 60%: 2.79 |
| 6 | The strict test is too harsh as built | Right | The patient odds are solved so that year-five sales still split like the list. The literal version is in the workbook. I think the truth is nearer my method, because a drug that works well wins patients, price and repeats together | Strict top 2.96 to 2.07. Literal: 1.63 |
| 7 | The range after a win is too high, and the 35% fall in 2024 is missing | Right | Both in the memo, with four more first days after a win. The first share sale is 20% below worth, fees included | Top after a win 13.43 to 5.84 |
| 8 | Two main goals in the company deck | Checked | The registry and the filings name one. They count. The other reading is a test | If both: 2.13 without the idea |
| 9 | Failure is too harsh | Right, mostly | The company repays the loan and closes for $13M in every case, not 18 to 26. I kept $12M of unpaid bills that the reader left out, so I end at 0.15 to 0.45, not 0.20 to 0.60 | +0.06 |
| 10 | The loan floor falls to 50% after a win | Right, my error | $27M in the text and the Loan tab. I assume the board keeps $40M | none |
| 11 | Repeats rest on five people | Right | 20 / 35 / 50%, not 30 / 45 / 52. Flip line in the memo: 47% in base for Watch | 3.26 to 2.98 |
| 12 | The bull plant is too cheap | Right | $125M more in 2029 to 2031, the cost of the plant Iovance built, not the reader's $150M | 3.05 to 2.98 |
| 13 | "Fails the growth test" is unfair | Right | It passes on the rule for companies with no product. The memo says that growth from almost nothing cannot be measured, and shows sales | Wording |
| 14 | Say where the word comes from | Right | House rule, first-run word, the change made after seeing the value, the loss in a day and the chance under $1 are in the memo | Wording |
| 15 | The range should move the discount rate | Right, a house rule I missed | 13%, 11% and 9% | In the ranges |

**What moved the value most.** 1. Nobody knows the case on the day of a win: -1.81. 2. The new list: -0.73. 3. Fewer repeats: -0.28. Two changes raised it: cost cuts once sales disappoint (+0.15) and a milder failure (+0.06). The steps overlap and do not add up.

**My own error, not in the review.** I had written that Compass sold shares 44% below its last close. It was 5% ($8.00 against $8.45).

**What I rejected.**
- *Watch.* With the big idea the top after a win is 5.84, 22 cents above the price, and the event rule would give Watch. Without it the top is 4.65. The house rule says the big idea must not decide the word, so it is Avoid. `event.json` holds the range without the big idea. This is a judgment on two rules that pull apart, and the owner can take the other side.
- *Their list.* It mixes in products of large companies (Elevidys, Rystiggo, Zilbrysq) and some world sales. The bull share comes out nearly the same, 18% against my 19%.
- *Their start range of 2.75 to 4.25.* Theirs kept each case on its own budget and a cheaper discount on new shares. With mine, going on after a win is worth almost nothing.

**Strongest argument against my verdict.** On my numbers the board stops on the day of a win and sells, and in a third of the wins no buyer comes and holders get nothing. A real board would hardly close after a win. If it went on where no buyer came, the value rises by only 0.07. The real risk to my view is a buyer: one who always came and paid $2,000M would make the shares worth about $25 today. And hopeful investors may pay more than the shares are worth. But today's price needs a jump of 93% on the day, and the best of five recent wins brought 64%.

**Also thin.** The two lists give very different values alone. With the drug list the value is 4.72 without the big idea, and the word would be Start buying with it and Watch without it. With the cell and gene list the value is 0.79 and the word stays Avoid. Weighing them half each is my judgment. I also knew most of the sales figures when I wrote the rule.

**Not verified.** Five products on the list have no sales figure and count as bear. Eight figures are secondary. The US part of Rezurock, Livdelzi and Onpattro is not published. The reader, not I, read the Gilead and Novartis tables for 2022. The lender's fee letter is not public. The company's planned placebo rate is unknown.
