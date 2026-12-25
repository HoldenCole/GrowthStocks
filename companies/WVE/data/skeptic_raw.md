# WVE: sceptical review of the first draft

Read on 25 December 2026, fresh. Price $2.60. I reran `independent_check.py` in my own folder: every number in `reruns.json` came back the same. The workbook shows 188 checks, no failures and no formula errors. All "$" effects are on the weighted value of $1.13, one change at a time, unless I say otherwise. They do not add up.

**Would I sign it: yes to the word, no to the ranges.** Watch at $2.60 for the 2027 fat data only, and Avoid on price alone. But the draft is too harsh, by about 35 cents of value. Three of the causes are wrong facts or a wrong use of facts, not taste.

| | Draft | Mine |
|---|---|---|
| Value: bear / base / bull | $0.67 / $1.07 / $2.07 | $0.87 / $1.42 / $2.91 |
| Case odds | 33 / 47.5 / 19.5 | 28 / 58 / 14 |
| Weighted | $1.13 | $1.48 |
| Start buying | $0.92 to $1.23 | $1.21 to $1.62 |
| Buy more | $0.80 to $0.92 | $1.00 to $1.21 |
| WVE-006, any approval | 32% | 32% |
| Fat drug, good result | 18% (15 + 3) | 23% (20 + 3) |
| After good fat data | $2.66 to $3.54 | $2.96 to $3.95 |
| After bad fat data | $0.61 to $0.82 | $0.80 to $1.07 |
| WVE-006 approved for certain | $2.05 | $3.11 |
| Stricter test, weighted / start | $1.04 / $0.80 to $1.07 | $1.24 / $0.96 to $1.29 |

Watch on price alone would end at $2.03 on my numbers. The word is the same in both columns.

**My inputs, where they differ.** Paid share of a full year 100 / 100 / 90%. Patient growth 0 / 3 / 5%. Share with Beam on sale 13 / 27 / 40%. Fat add-on odds 20%. Fat money up front 50 / 150 / 450. 2027 costs $240M (data come before year end, so some spending stops). Going the other way: discount on new shares 25%, trial cost 1.4 times the draft. Case odds come from the draft's own launch rule, rerun on my sales with the Viltepso error fixed.

## Objections, most serious first

**1. ERROR, too low. "No growth in patients" rests on a misread Medicare table, and it breaks the link with the Beam model.**
- The draft uses 1,380 users in 2020 and 1,358 in 2025. That table covers only people in traditional Medicare. CMS enrolment data show that group (Part B) fell from 32.24M to 28.11M, down 13%.
- It also leaves out Glassia: 162 users in 2020, 280 in 2025. All four brands: 1,542 to 1,638.
- Per million covered people that is 47.8 to 58.3, up 22%, about 4% a year.
- `inputs.py` says the pool is "same numbers as the Beam model". It is not. The Beam model adds 500 / 800 / 1,500 newly diagnosed people a year. The Wave model takes Beam's yearly removals (12 / 8 / 5%) and drops the additions.
- Effect: growth of 0 / 3 / 5% gives $1.39, or $1.33 with the case odds rerun. The Beam additions as they stand give $1.59.
- Fix: growth of about 3% in the base. Or use one patient stock in both models.

**2. ERROR, too low. Viltepso is counted as zero sales, "no figure found". The maker publishes it.**
- Nippon Shinyaku, results of 15 May 2026: US sales of 17,117M yen in the year to March 2025 (about $112M at its rate of 152.6) and 16,413M the year after (about $109M). The first is the product's fifth year.
- That is a base, not a bear, by the draft's own borders ($60M and $298M). It is also a later entrant, so it counts in both lists.
- The rule then gives 25 / 55.6 / 19.4. Effect: $1.17. All 18 alone: $1.41. The nine later ones: $1.02.
- Rivfloza has the same "no figure found, so zero" treatment. I found none either. It should be left out or marked unknown, not counted as a failure.

**3. ERROR, too low. Part-year use is charged twice.**
- The base price of $100,000 is "Medicare paid $99,565 a plasma user". That is an average over real users, who already miss doses and start mid-year. The draft then multiplies by 85% "of a full year". The Beam file shows where 85% comes from: 198 grams used against 234 for a full year.
- A full-year price would be about $117,000. The insurers' $82,002 is also a cost per user.
- Effect: 100% in bear and base gives $1.15. In all cases it gives $1.20.

**4. JUDGMENT, too low. Beam is charged twice in Wave's share.**
- First the model removes everyone who takes a one-time fix (34% of the pool by 2036 in the base). Then it gives Wave 20% of those left, and says 20% is low because Beam is on sale.
- So Wave serves about 11% of all served patients. The study's 20% was a share of the whole market.
- The study (Régnier and Ridley) also covers only drugs with standard review and little or no gain over older ones. It is a thin guide here.
- People who are left choose between weekly plasma, Sanofi and Wave. 13 / 27 / 40% is fairer. Effect: $1.20, or $1.18 with odds rerun.

**5. JUDGMENT, too low. "Even certain approval is worth less than the price" is not robust.** After points 1 to 4 it is worth $3.11, above $2.60. This headline (point 4 of "The case in five points") should go or be hedged. At the end of 2027 a partner would value the drug at $187M on the draft's average and $315M on mine. Sanofi paid $1.7B in January 2024 for a drug that had finished Phase 1 and was filling its Phase 2. I do not use that price: Beam's data came later and GSK handed Wave's drug back. But a base case of $12M is hard to defend.

**6. JUDGMENT, a little low. Fat drug: 18% and the size of the deal.**
- Metabolic drugs pass Phase 2 45.0% of the time (checked). The bar here is much higher than "pass", so well under half is right.
- The add-on trial is in people with type 2 diabetes. So were both Arrowhead tests, which showed 9.4% against 4.8% (4 and 5 people) and 11% against 5% (14 and 9). Wave's belly fat loss alone, 14.3%, is close to Arrowhead's 15.6% for the same target. That is worth a few points: I use 20% + 3%. Effect: $1.23.
- The deal list used for the up-front money runs from $25M to $350M. It leaves out two larger ones for drugs with weight data: Roche and Zealand, $1,650M up front (another company in this project), and AstraZeneca and CSPC, $1,200M for a group of drugs. It also leaves out Lilly and Versanis, up to $1,925M in all, the closest match in idea: keep muscle, add to GLP-1. Smaller ones are missing too: Novo and United Laboratories $200M, Merck and Hansoh $112M.
- Those drugs mostly cut weight more. The base of $125M still sits inside the list. The bull of $300M is not a bull. 50 / 150 / 450 gives $1.16 and lifts the good range to $2.79 to $3.73.
- The one in four chance of no deal already counts the losers. Fair.
- The event still reaches the price if the deal money is 51% of mine (64% in the draft).

**7. JUDGMENT, too low. The fat data are placed on the last day of 2027.** Costs run at full speed to 31 December, whatever the result. Six-month data "in 2027" will almost surely come earlier, and the model's own board shrinks the firm after a failure. One quarter of full cost saved in most failures is worth 6 to 12 cents. Costs of $240M give $1.19.

**8. PRESENTATION. The test for a "good" result can be checked in part only.** The figures (5% alone, 4 to 5 points on top, six months) are good. Missing:
- the add-on patients have type 2 diabetes. The memo and `event.json` do not say so;
- which dose counts, whether the gap must be statistically clear, and what "muscle kept" means;
- two parts of one trial may report on different days. Say what the word is after the first. The registry shows one trial, 400 people, main finish December 2027.
- "4 to 5 points" is two bars. Pick 4.

**9. JUDGMENT, too high. New shares and the trial are priced kindly.** The model sells 165M new shares, 80% of today's count, after a failure at 15% below worth. 25% with warrants is more likely ($1.12). A controlled two-year trial for $90M is a guess, and the plasma trial needed 345 people. At 1.4 times the cost: $1.11. Both together would cut about 3 to 4 cents.

**10. ERROR, tiny, too low. Share awards are taken out of the cash needed for the trial.** The $25M of awards costs no cash, yet the model sells more shares to replace it: $98M where $73M would do. About 1 cent.

**11. PRESENTATION. "Stopping now is worth $1.16" leaves out the drugs.** That sum is cash only. GSK's rights and payments would survive a closure ($0.26 in the draft's own table). So the honest number is about $1.40, and the point is stronger, not weaker: on the draft's inputs going on loses value. On mine it breaks even.

**12. PRESENTATION. The bull looks smaller than it is.** $2.07 and 4% a year is an average in which the fat drug fails 82% of the time and WVE-006 fails 68%. With both working the draft's bull is $7.98. Show that number beside the case values. As a set of sales inputs it is a real bull: a $2.0B drug in 2029 after a good look.

**13. JUDGMENT, about right. The 14% record for returned drugs.** Checked: it covers deals of 2003 to 2011 from Phase 1 on, in all diseases. It is not like for like with rare drugs in Phase 2 or 3, which gave 25% and 57%. That argues for a few points more. No dose response and GSK's exit argue for fewer. I keep 32%. Even 57% adds only $0.18.

## The questions I was asked

- **Is the burn counted twice?** No. The $252M of 2027 leaves cash once. Drug costs in the trees start in 2028. The $15M of trial cost in 2027 sits in the budget only.
- **Is a middle view below the value of closing fair?** The mechanism is fair. A board with cash rarely stops before its data. $200M goes on research tied to no drug and brings back 0 / 30 / 65. The draft is below only because of points 1 to 4. Mine is close to break-even.
- **Left out?** The GSK $12M is in. GSK payments are in. Tax losses count if Wave sells alone, not for a buyer: fine, US limits apply. Belly fat alone is worth nothing: slightly harsh, a few cents. A trial that starts late kills the drug outright: harsh, 1 to 3 cents.
- **Platform without value:** right. Korro and ProQR trade near cash and Novo left. $30M in the base covers it.
- **Share count:** right. 197.2M common, 7.1M warrants and 3.0M stock units are in, options by strike, each once. $1.86 a share of cash uses every option. $2.08 is the fair figure.
- **Does the event count under the house rule?** Yes. The rule asks for a dated event that could move the range to the price. It sets no lowest odds. At 18% this is the lowest chance on the list (AIRO 20%, BIOA 22%). The memo says plainly that failure is four times as likely, and must keep saying so.
- **The sums after the event:** right. 18% and 82% give back $1.13.
- **Averaging the two launch counts:** fair, and losers are in. The result moves a lot with one product. Amondys gives $1.08, Viltepso $1.17.

## Numbers checked at source

| Number | Source | Result |
|---|---|---|
| Cash and securities $431.0M | 10-Q, 30 September 2026 | Matches |
| Receivable $12.0M; leases $43.271M | 10-Q | Match |
| R&D $53.8M, G&A $25.4M, interest $4.4M in the quarter | 10-Q | Match |
| 197,228,968 shares on 21 October 2026 | 10-Q cover | Matches |
| Operating cash used, nine months, $173.3M | SEC data feed | Matches the three quarters |
| Cash into the third quarter of 2028, GSK not counted | Release for the quarter | Matches |
| Sanofi and Inhibrx $1.7B, plus $5 a share | Sanofi | Matches |
| Beam: 16.1 uM, 94%, down 84% | Beam release, March 2026 | Match. A second dose gave one Grade 4 liver signal in 3 people. The memo leaves that out |
| Arrowhead 11% v 5%, 14 and 9 people | Release | Matches. Diabetes patients |
| Arrowhead 9.4% v 4.8%, 4 and 5 people | SEC exhibit | Matches. Diabetes patients |
| Metabolic Phase 2 45.0%; rare 44.6 / 60.4 / 93.6% | BIO report | Match |
| Returned drugs 14% | Citeline | Matches |
| Medicare $99,565 and 1,358; 1,380 in 2020 | CMS | Match, but misread: points 1 and 3 |
| Share formula 23% + 0.46 - 0.9 a quarter - 6 | Régnier and Ridley | Matches |
| Madrigal $25M and $975M | Search summary of the release | Match |
| Gubra $350M and $1,875M; Rona $100M and $1,060M | Search summaries | Match |
| WVE-006: 13.6 and 11.9 uM, 64% | Search summary of the release | Match. 58.7% at 400 mg not confirmed |
| Belly fat 14.3%, total fat 5.3%, lean 2.4% at six months | Search summary of the release | Match. **Weight 0.9% at six months not confirmed**: the company site refused me |
| WVE-007 trial: 400 people, December 2027 | ClinicalTrials.gov | Matches. The add-on groups have diabetes |
| Viltepso US sales | Nippon Shinyaku | **Wrong in the draft**: point 2 |

Not checked by me: option strike of $7.97 and the stock units (company site), and the FDA talks, known only from the company.

**Would I sign it: yes, Watch for one dated event, if points 1 to 4 are fixed, the ranges are rerun, and the headline on certain approval is corrected.** The strongest argument against the word: at 18% to 23% odds the event will most likely halve the shares, and good data would jump the price past the range before anyone could buy. The house rule still gives Watch.
