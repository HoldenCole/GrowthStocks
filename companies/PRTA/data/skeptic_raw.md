# PRTA: the skeptic's review

25 December 2026. Price $7.49. I did not build this model. I worked on a copy. Scripts and downloads are in my scratch folder.

**Would I sign it?** The word Watch: yes. The range $4.03 to $5.37: no, it is a little low. I get **$4.61 to $6.15** to start, **$3.46 to $4.61** to buy more. On my numbers Watch ends at $7.68, so the price alone earns the word, by 19 cents. That is thin. The arithmetic is clean. The faults are in how a win, a buyer and a launch are treated, and they point both ways.

## My numbers

| | Bear | Base | Bull | Weighted | With big idea | Start buying | Buy more |
|---|---|---|---|---|---|---|---|
| Model | $2.26 (53%) | $4.63 (24%) | $9.45 (23%) | $4.51 | $4.85 | $4.03 to $5.37 | $3.31 to $4.03 |
| Mine | $2.16 (51%) | $4.83 (23%) | $11.20 (26%) | $5.13 | $5.50 | $4.61 to $6.15 | $3.46 to $4.61 |

Without the big idea my start range is $4.34 to $5.78. Watch by price then ends at $7.23, and the word again rests on a dated event. So the big idea still decides the price-only word in my version. Say so if you adopt it.

| Change, one after another | Weighted value | Effect |
|---|---|---|
| Model | 4.51 | |
| A buyer of the claims before the results asks 13% a year, not 8% | 4.37 | -0.14 |
| Parkinson's trial 30%, not 27% | 4.56 | +0.19 |
| Launch sizes 3, 4 and 2 of nine, not 3, 4 and 1 of eight | 4.85 | +0.29 |
| Yearly cost after a win $40M, not $25M | 4.76 | -0.09 |
| After an approval, half the weight goes to a sale to a buyer who asks 10% a year | 5.13 | +0.37 |

On the day of the Parkinson's result my start range is $12.53 to $16.71 after a win and $2.66 to $3.55 after a loss (model: $10.56 to $14.07 and $2.54 to $3.38). After a win for the rival amlenetug in 2028 it is $6.83 to $9.11, else $4.89 to $6.52. I moved the Parkinson's odds to 46% or 24.5% for that.

What breaks my range: royalties that end in 2036 instead of 2042 give $4.08 and a start range of $3.66 to $4.88. Every approved Parkinson's launch at Roche's size gives $7.44 and $6.63 to $8.83, which is Start buying.

## Objections, most serious first

**1. A win is worth its slow run-off, a loss is worth its market price. ERROR of consistency, value too low.**
After a double failure the model asks what holders could sell for (77% of cash, from a list). After a win it never asks. It makes the company run alone to 2042, costs $25M a year, and counts the payments at 11%. The only other exit is `sellc`, 75% of the 11% value (inputs.py; Ends!E12). Yet before the results the same claims can be sold whole at 100% of their 8% value (Tree!C27). So a claim with trial risk sells for more than the same claim without it. Brief rule: a buyer's price follows worth, and the board takes the best route open.
Market evidence. BioArctic is the nearest case: a brain antibody, a big partner, a royalty and lump sums. It was worth SEK 24.0B at the end of 2022, three months after its win and before approval, up 128% in the year. That is about $2.3B. Half of that for Prothena's claims, plus its cash, is about $22 a share. Protagonist, with a royalty from J&J and a second partnered drug, was worth about $2.5B in November 2024. These are two cases picked by hand, so I use them only for direction. The model's middle on the win day is $12.97. The memo's own "If I am wrong" story has the shares at $20 on that day, outside its own range.
Fix: allow a sale after approval at 10%, the low double digits that Royalty Pharma says it earns on approved drugs. Always sold: +$0.59 on the original model. Half the time: +$0.30.

**2. The buyer's 8% is not what buyers ask. ERROR of source, value too high.**
Royalty Pharma says its returns on approved drugs have trended to "the low double-digit range" and on development-stage drugs are "in the teens" (investor day release, September 2025). The model uses 8% for untested drugs. Effects:
- A certain sale by mid-2028 is worth $5.64 at 13%, not $7.08. The memo's "near the price" goes.
- Weighted value -$0.14.
- The cliramitug check reads wrong. At $4B of peak sales the $250M means odds of 34% at 8%, but 52% at 13%, or 72% if all of the extra $175M is paid too. So that buyer is far more hopeful than the model's 31% for the second drug. The memo says 34% to 43%.
- `rp()` gives $639M for the Roche claim "after an approval was certain". That is money of today. On the result day the same figure is about $790M. PRESENTATION.

**3. Size of a win. JUDGMENT, value too low.**
The rule for the list is "US approvals 2015 to 2024 for adults, first of their kind, that claim to slow the disease". Spinraza fits and is missing. The FDA approved it on 23 December 2016 for "pediatric and adult patients". It sold $2,097M in 2019. That is large. The list becomes 3 small, 4 middle, 2 large.
The list also mixes in drugs for a few hundred to a few thousand people. Qalsody treats one gene form of ALS. It says little about a disease with 1.1M US patients. And the rule sizes Leqembi and Kisunla at today's pace while Kisunla grew 175% in a year.
Roche or the brokers? They do not conflict. CHF 3B is a peak "unadjusted" for risk. CHF 0.2B is a broker average for 2030, the first possible year, and it probably already holds a cut for risk (my inference). The model has nothing in 2030 and $59M in 2031 on average, so brokers are ahead of the model, not behind it. The model's average approved launch peaks at $1.06B in 2026 dollars, a third or so of Roche's figure. Mine is $1.23B. I do not take Roche's figure as the middle: the benefit so far is about two points on a motor score, by monthly drip.

**4. The 27%. JUDGMENT, slightly too low.**
I rebuilt it. All of PADOVA gives 27.8%, the levodopa group 32.3%, and 4 of 17 is 23.5%. The arithmetic is right.
- Counted twice? Partly. The doubt centered on no effect is justified by "0 of 5". Two of those five are prasinezumab's own trials, and PADOVA then enters again as data. The 4 of 17 class also exists because phase 2 missed. A near miss at p = 0.066 should do better than the average of that class. The same paper says the gap between good and missed phase 2 vanishes (61% against 61%) once diseases where nearly all trials win or lose are taken out.
- Left out: Roche's own adjusted result, hazard ratio 0.81 with nominal p = 0.033, and 0.76 for the levodopa group. They would give 34% and 39%. I do not use them as the main case, because they were not the main analysis.
- Good signs I give no credit: open-label data have no placebo arm. Roche's care is not proof either. Its two Alzheimer's antibodies, gantenerumab and crenezumab, both lost in final trials. The favored group switched between trials.
- With a spread of 0.08 instead of 0.10 the sums give 21% to 23%. With 0.13, 36% to 44%. The honest range is 20% to 40%. I use 30%, the trial sums alone. The 17-trial record is a check, not half the answer.

**5. Costs after a win fall to half. JUDGMENT, value too high.**
Core cost drops from $50M to $25M (2026 dollars) the moment the drug wins. This company raised research spending from $82M in 2021 to $221M in 2023, after partners paid it. The house rule says to raise costs with success. $40M: -$0.06 alone. $50M: -$0.08.

**6. Royalty end and "certain adjustments". JUDGMENT, too high if wrong.**
The filing says the royalty is "subject to certain adjustments" and lasts until the "Roche Royalty Terms" end. Neither is defined in what I or the author could read. The model assumes 2042 and no cut. An end in 2036 costs $0.76. A cut of a fifth costs $0.30. The memo shows the first in one sentence. Put both in the flip table. With odds of 27%, this and size are the two real unknowns.

**7. The event date. PRESENTATION. Use the nearer one.**
Under the written rule, September 2029 is allowed. The rule has no time limit, and two other names on the list use March 2029. For someone who might buy today it is of little use: 2.8 years of costs come first. The memo says this honestly. But two nearer events meet the rule. Amlenetug, first half of 2028, lifts the model's range to $5.85 to $7.80, which holds $7.49. On my numbers a good tau result in the first half of 2027 gives $5.64 to $7.51, which just touches it. Lead event.json and the memo with amlenetug (25% chance), and keep PARAISO as the one that decides.
The sum holds. 0.27 x 12.97 + 0.73 x 3.23, taken back 2.77 years at 11%, is $4.39. That is the value for a company still on its own, big idea included. The fifth of futures in which the board acts first is worth $6.21. Together they give $4.51 without the idea. The memo should print this. A reader who tries the sum gets $4.39 and cannot tie it to $4.85.

**8. The board. JUDGMENT, 20% plus 20% is fair, but the sale half has no list.**
The 20% rests on 4 of 15 (BIOA Record tab: 34 US drug firms priced below cash in June 2022). I retraced it. Prothena is priced above cash, so it is not yet in that class. After a double failure it would be. The half that goes to a whole-company sale rests on four shells "picked by hand". The rule asks for a list with losers in. It is worth $0.17, or less at 13%.
What the record says: the November 2025 proxy states the board "has not made any final decision" on returning capital. 34% of votes went against one director in May 2026. All five large holders file as passive (dossier, not rechecked). William Scully bought 1,861,000 shares at $8.51 from May to December. No insider bought. The 10-Q says the company will look for partners for PRX012, PRX012-TfR and PRX123. After 31 December I expect a small new buyback or silence, not a sale. A royalty sale adds nothing at the return buyers ask. It helps only if the buyer has better odds.
Running costs of $44M to $50M are believable. The rise in 2028 and 2029 for a new trial is not in the filings. The 10-Q speaks of partners, the release of "preclinical". Costs a tenth lower would add about $0.15.

**9. 77% of cash after a failure. Fair.**
I checked the 12 rows against the RNAC list. The average is 77%, the middle 71%, all 48 names 117%. Prothena's own case is missing: from mid-September to mid-November 2025, 4 to 6 months after its lead drug failed, it was worth $434M to $584M against $331M of cash, 1.3 to 1.8 times. It still had live claims then, so I would not add it. Keep 77%. Using 71% costs $0.04.

**10. Heart drug. Fair, a guess either way.**
$52M at the model's rate. It is about a fifth of the rival's fixed price, for payments that stop. I keep 38% and the sizes. Moving one large drug to the middle because this one comes second is sensible. The hidden steps move the value from $4.03 to $5.11. No one can narrow that.

**11. Tax. Fair.**
The 10-Q confirms $237.5M "permanently reinvested" in the US and a withholding tax if it moves. Most likely cost 4% to 5%, at the treaty rate the model uses. Yearly costs are paid from the same US cash first, so less would be left to move. Range 0% to 15%. Even 30% costs only $0.21. The Irish losses matter more: with none usable the value falls $0.18. Whether a bare shell's royalties count as trading income is open.

**12. Other shots. Not zero, and rightly small.**
Tau is worth $0.19 at 6%, own drugs $0.15. The own-drug list holds five deals that happened and no drugs that found no partner. One in five is a judgment. The $55M Prothena once hoped for in 2026 was tied to PRX019, which Bristol dropped. It is gone, and the model has none of it.

**13. Three changes after the first run.** All three are allowed by the brief. The middle launch and the value after a failure have evidence. The sale route is right in kind, but it came with the 8% buyer, which is too kind. The same care was not given downward: the 8% rate, the cost after a win and the royalty "adjustments" were all visible in the folder. Net effect of what I found: up, not down.

**14. Case odds and discount rate.** 53/24/23 follows from the trial odds and the published filing rates. No fault. Trial risk is not counted twice in the 11%. But cash is also discounted at 11% while it earns 3.3%. At 5% for cash and costs the value is $4.66. That is list practice, so I leave it.

**15. Frontier and growth. PRESENTATION.**
The bets are frontier. The company is a cash box that waits for them. The 9% a year compares 2036 with a year that holds a one-time $50M. From 2031 to 2036 bull income is flat ($125M to $124M), because approval payments fill the first years. For the list, write "no product, no meaningful growth figure". If a number is needed, use royalties alone in the bull case: about $5M in 2031 and $110M in 2036. Do not show "above 40%", which starts from under $3M.

## The second calculation
It reads inputs.py, not the workbook, and rebuilds every figure. I reran it: the output is byte for byte the same as reruns.json. It is a true check on arithmetic. It is not a check on design, because it has the same tree, the same exits and the same 8% buyer. Faults 1 and 2 sit in both. The what-if table is typed in from it. It matches.

## Numbers I rechecked at source

| # | Item | Model or memo | Source |
|---|---|---|---|
| 1 | Cash with restricted cash, 30 Sept 2026, $M | 272.228 | 272.228, SEC data |
| 2 | Cash alone | 271.4 | 271.368, SEC data |
| 3 | Shares, 29 Oct 2026 | 51,349,796 | same, SEC data |
| 4 | Options and average strike | 10,907,212 at $20.98 | same, SEC data |
| 5 | Unvested share units | 944,047 | same, 10-Q |
| 6 | Revenue, nine months | 52.714 | same, SEC data |
| 7 | Research, office cost, Q3 | 8.427, 10.594 | same, SEC data |
| 8 | Pay in shares, Q3 | 6.408 | same, SEC data |
| 9 | Equity, total assets | 268.837, 283.520 | same, SEC data |
| 10 | Operating cash flow, nine months | -8.1 | -8.135, SEC data |
| 11 | Buyback | $26.6M, 2.75M shares, $9.69 | $26.6M, 2,745,380, $9.69; ends 31 Dec, 10-Q |
| 12 | Left from Roche | 290, 155, 175 | same, 10-Q |
| 13 | Roche royalty words | "high single-digit to high double-digit royalties in the teens" | same, plus "subject to certain adjustments", 10-Q |
| 14 | Left from Novo | 1,080, sales steps only | same, no royalty and no approval payment found, 10-Q |
| 15 | US cash | 237.5 | same, with withholding tax, 10-Q |
| 16 | 2026 guide | year-end cash about 259 | $259M middle, use $18M to $23M, Q3 release |
| 17 | PADOVA, all | 0.84 (0.69 to 1.01), p 0.0657 | same, Roche slides |
| 18 | PADOVA, levodopa | 0.79 (0.63 to 0.99), p 0.043 | same, p = 0.0438, Roche slides |
| 19 | MAO-B group | 0.96 (0.67 to 1.39) | same, Roche slides |
| 20 | Trials after a missed or good phase 2 | 4 of 17, 34 of 60 | same, journal paper |
| 21 | PARAISO | 900 people, 30 June 2029 | same, registry today |
| 22 | CLEOPATTRA | 1,280 people, 29 June 2029 | same, stored registry file |
| 23 | Amlenetug, cliramitug main data | 17 Feb 2028, 6 Dec 2027 | same, stored registry files |
| 24 | Royalty Pharma deal | $125M, $125M, up to $175M, 3% to 4% | same, release |
| 25 | Broker average for 2030 | CHF 0.2B | 0.2bn, Roche deck, April 2026 |
| 26 | Peak above CHF 3B, unadjusted | yes | Prothena deck quotes it as above $3.5B; Roche slide: "Peak sales shown unadjusted" |
| 27 | Votes against, May 2026 | 34%, 27% | 34.4%, 27.2%, 8-K |
| 28 | Staff | 67, 17 to go | same; 16 of the 17 in research, 10-K |
| 29 | Room for payouts | about $480M | $479.7M, proxy |
| 30 | Scully's buying | 1,861,000 at $8.51 | same, my sum of the stored list |
| 31 | Theravance sale | $17.00, 22% | same, only 10% above its average price since the result |
| 32 | Close on 24 December | $7.49 | same, FMP |

No mismatch found in the inputs.

**Not checked:** the 2025 proxy's pay figures and holder table (the reading tool cut off the page), the Irish loss note, Novo's slide figures, and Roche's royalty term. BioArctic's dollar value uses about 10.4 kronor to the dollar, my estimate.

**Sources I added:** [BioArctic market value](https://stockanalysis.com/quote/sto/BIOA.B/market-cap/), [Royalty Pharma investor day](https://www.royaltypharma.com/news/royalty-pharma-investor-day-highlights-strong-growth-outlook-and-companys-plans-to-drive-value-creation/), [Spinraza approval](https://investors.biogen.com/news-releases/news-release-details/us-fda-approves-biogens-spinrazatm-nusinersen-first-treatment), [Spinraza 2019 sales](https://www.sec.gov/Archives/edgar/data/875045/000087504520000002/q42019pressrelease.htm) (both Spinraza items seen as search extracts), Protagonist market value from FMP.

**Would I sign it: yes for Watch. Yes for the range if points 1 to 5 are settled together and rerun once.** The strongest case against my own number: it adds a kinder launch and a kinder exit to a drug that has missed twice. If the odds are 24% and the royalty ends in 2036, my version gives $3.82 and the word is too dear.
