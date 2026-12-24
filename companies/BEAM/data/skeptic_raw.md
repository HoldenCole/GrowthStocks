# Skeptic review of BEAM, 24 December 2026

Fresh reader. I rebuilt the rNPV in a separate script from the Inputs tab. It matches all three cases to the cent ($0.50 / $5.16 / $68.45, weighted $16.42). "Weighted" below means the bear/base/bull value before the big idea. The three runs behind objection 2 were also done in the workbook itself. Other effects come from my script.

**Summary.** The inputs are clean and the stock is not a buy at $26.23. But two headline statements are wrong, the decision to launch risto-cel contradicts the model's own cost rule, and AVOID rather than WATCH does not follow from the project's verdict rule.

My own view of BEAM-302, formed before reading the reasons: net price $1.0M to $1.5M, 500 to 1,000 US patients a year at peak for Beam, about 60% odds of approval. The base case sits inside that range, at the low end on price.

## Objections, most serious first

**1. ERROR. "If BEAM-302 were certain to be approved, the weighted value would be $19.62" is wrong, and so is point 5 of the case.**
- Tests row 13 keeps 30% weight on a bear case in which FDA asks for scans and Beam stops the drug. That case still shows $0.50 (B13). Approval and that bear cannot both happen.
- Reweighting the cases by how likely each is to produce approval gives 0% / 67% / 33% and about **$31**. If half the bear's weight is kept for a late approval, about $27. Both are above the price.
- So "Good trial results alone do not get me to the price" and "no single dated event would close that gap on my numbers" are false on the model's own numbers.
- The risto-cel decision (3Q27 or December 2027) has the same effect. The bear is defined by a rejection. On approval the value is about $23.8, or $28.1 at the 9% rate that sets the top of the range. If half the bear survives: $20.0 and $23.6.
- Fix: reweight the cases in every "approved" or "fails" test. Rewrite point 5 and "Why Avoid and not Watch?".

**2. ERROR. The go-or-stop test ignores company costs, so good news lowers the value.**
- `rNPV_Base!C47` and `C65` look only at a drug's direct profit. Row 105 then cuts company cost by 20% if risto-cel fails or stops (`cut2`) and by 70% for BEAM-302.
- Workbook run, risto-cel odds set to 0 in base: base value **rises** from $5.16 to $7.91, weighted to $17.80. Odds set to 100%: base **falls** to $4.99.
- Workbook run, bear BEAM-302 price raised from 9 to 12 years of therapy: bear **falls** from $0.50 to $0.01, because the drug now "goes ahead" and brings the company cost with it.
- Tests row 14 ("Risto-cel never reaches the market", $13.17) leaves the 20% cut out. With the model's own rule in base and bull it is $15.67.
- Fix, one of two: include the linked company cost in the decision (base stops risto-cel, weighted **+$1.37**), or apply the 20% cut only when both drugs fail (weighted **-$0.10**). I prefer the second. A company selling BEAM-302 does not shed 20% of all its staff because risto-cel is gone.

**3. ERROR. The verdict sits on a cliff, and known errors are on the wrong side of it.**
- WATCH reaches to 25% above the top of the range: $20.03 x 1.25 = $25.04. The price is $26.23, so AVOID holds by $1.19.
- Working capital is built up to FY36 and never released (`rNPV_*` row 116 is zero from 2037, while sales run down). Worth +$0.36 base, +$1.09 bull, **+$0.40** weighted.
- Base keeps the company open at a loss from 2046 to 2050: **+$0.11**.
- Unvested stock units are counted twice (objection 4): **+$0.73**.
- With these three, the top of the range is about $21.7 and the WATCH limit about $26.7, above the price. Adding objection 7, which cuts the other way, brings the limit back to about $25.3.
- The rule also gives WATCH for "a dated event that could move the range up to the price". Objection 1 shows there is one.
- Fix: correct the arithmetic, then apply the rule as written. I get WATCH, naming the risto-cel decision and the BEAM-302 data.

**4. ERROR (disclosed, not fixed). Unvested awards are counted twice.** The suspicion is right.
- The 3.83m units are in the share count (`Shares!B15`), and their $81.6M of unbooked cost is also inside future stock pay. Worth about $0.73 weighted, or about $0.65 after discounting over the 2.7 years.
- The options are not double counted in bear and base, where they are out of the money.
- The filing's 3,825,844 combines stock units and restricted stock awards. Any awards already in the common share count would be counted a third time. The filing does not give the split.
- Fix: take the $81.6M out of future stock pay. CRSP has the same flaw (about 2%), so change both.

**5. PRESENTATION, important. The odds in the memo table are not the odds in the value.**
- The table says 64% for BEAM-302 and "I sit above" the 57% industry rate. But bear stops the drug, so the chance that it reaches the market in the model is 0.5 x 68% + 0.2 x 86% = **51%**, below the industry rate.
- For risto-cel the table says 91%. The model holds **65%**, against a 93% industry rate from filing.
- Commercial failure explains part of this, but the reader is told the opposite of what the value contains.
- Fix: add a column "chance it is sold, all cases" and drop "I sit above them".

**6. JUDGMENT. Company-wide costs are not handled as in CRSP, and the memo does not say so.**

| Item | BEAM | CRSP | Effect on BEAM of using CRSP's way |
|---|---|---|---|
| Success-rate source, 11% rate, 2% price growth, 25% fade, 12 years | same | same | none |
| Costs linked to failure in base | yes, 70% and 20% | rejected in `review.md` item 6 | about -$2.1 |
| Fade of unassigned research staff to FY36 | 100 to 85 | 150 to 60 | +$0.6 |
| Value of early research (bear / base / bull) | $55M / $539M / $1,578M | $50M / $250M / $900M | -$2.4 |
| Share of profit that losses can shelter | 80% | 50% | -$0.4 |
| Cash flows after 2050 | left out | counted | about nil |

- The memo says only that discount rate, price growth and patent fade match.
- On two rows BEAM is right. US law allows 80%, and I split base into its four outcomes: averaging does not understate tax here. Linking cost to failure is also more sensible than CRSP's method.
- Net, BEAM is the more generous model by roughly $2 to $4 a share.
- Fix: put this table in the memo. Align the research value or defend it.

**7. JUDGMENT. The bull pays itself $13.60 a share for research with no named drug.**
- Bull values early research at 2.0 times cost, $1,578M. CRSP's bull uses $900M for similar work, resting on the same Capstan and Kelonia prices.
- At $900M the bull is $62.91 and the weighted value $15.32 (**-$1.11**). At 1.0 times cost it is $15.14.
- Fix: cap at CRSP's figure, or give a Beam-specific reason.

**8. PRESENTATION. The $28 "large buyer" value is not comparable with CRSP's $23.**
- BEAM removes all overhead, stock pay and early research and half the development staff (`rNPV!C63`). CRSP removes half of each and calls full removal "not achievable" (`rNPV!A77`).
- On CRSP's definition BEAM is about **$26**. The "84% odds of a sale" then become about 100%: even a certain sale only matches the price.
- This makes the case against the stock stronger. Fix: use one definition in both.

**9. JUDGMENT. BEAM-302's price decides the verdict, and the benchmark is on the low side.**
- 25% more on price adds about $5 a share. 50% more gives $25.83, which is the market price.
- $99,565 is spending per Medicare user, including people who start, stop or die in the year. The CMS file the memo cites shows about 198 grams per user in 2024. At 60 mg/kg a week, a 75 kg patient (my weight) needs 234 grams. A full year therefore costs about 18% more, worth roughly +$3.5 weighted if used.
- Medicare's price per unit rose 4.9% a year from 2020 to 2024. The model uses 2%. Carrying 4.9% to 2029 adds $1.74.
- Against: private insurers paid $82,002 in older data. Canada's drug agency found weekly therapy needs a price cut of at least 93% to be cost-effective ([CADTH](https://www.cjht.test.sfulib10.publicknowledgeproject.org/index.php/cjht/article/download/st0702/666?inline=1), read in a search summary, not opened). That is a real risk to the 30% of sales from abroad, and it is not in the memo.
- The yardsticks differ inside the model. PKU is priced at about 4 years of its pill, BEAM-302 at 12 years of infusions less 20%.
- Fix: keep $1.0M, show the $1.2M to $1.3M case beside it, and state the full-year cost.

**10. JUDGMENT. Bear is too harsh at the end.**
- Bear puts price, new patients, uptake, rivals, launch year and odds at their worst together, although the memo says this was pulled in.
- Any one of price, new patients, uptake or settled share at its base level makes BEAM-302 worth continuing.
- Beam then stops a drug whose data still have a 70% chance of holding, and gets nothing for it. The memo itself says the market pays $127M for Wave and $956M for Intellia after cash.
- Selling BEAM-302 for $200M to $400M in 2028 would add $0.47 to $0.93 to the weighted value.
- Fix: add a sale value to bear. Near-total loss is otherwise possible: the wind-up arithmetic ($395M cash, $200M debt, $144M leases, $75M closing cost) is right.

**11. JUDGMENT. Base is worth less than net cash even when both lead drugs succeed.**
- Split into outcomes, base with both drugs approved is **$7.93** a share. Net cash is $8.64.
- At the end of 2034 base values everything except new research at about $1.5B on $1.2B of sales, or 1.2 times sales (`rNPV_Base!M120` less `M119`).
- The arithmetic is right: $2.2B of company cost, tax and capital against $1.8B of drugs, and cures that use up patients. "Below net cash plus an advanced drug" is therefore a view on spending, not a mistake.
- But the CRSP memo has a section on exactly this and the BEAM memo does not. No board or buyer would accept this outcome for long, and no case includes a sale.
- Fix: add that section, show the $7.93, and say the base assumes nobody bids.

**12. ERROR. The big idea is smaller than the bull case, which the guide does not allow.**
- `MODEL_GUIDE.md` asks for the idea "fully working, bigger than the bull case". It gives $272 in 2041. The bull's $68.45 growing at 11% for 15 years is about $327.
- The memo blames time and share count. The larger reason is that the big idea sets the four existing drugs and all cash to zero.
- Fix: add the big idea on top of the bull. It would then be worth about $125 today, the odds the price needs fall from 24% to about 9%, and 2% odds add $2.2 instead of $0.8.

**13. JUDGMENT. 83% from one case is right, but the memo should say what it means.**
- 0.2 x $68.45 / $16.42 = 83%. A near-zero bear and a base with heavy fixed cost make this unavoidable.
- It means the answer is the 20% itself. Bull needs a high price, fast testing and weak rivals together. With base inputs for BEAM-302 alone, the bull drops to $28.41.
- The bull is a fair bull, not an extreme one: $1.35M net is below the $2.2M to $3.1M list prices of the one-time drugs in the files, and its peak is below the $4B outside estimate.
- Fix: no change to the number. Say plainly that the verdict is a view on the bull's odds.

**14. PRESENTATION. The two AATD forecasts nearly collide.**
- CRSP's base gives CTX460 360 US patients a year at peak, around 2039. BEAM's base has 1,107 for all brands that year, of which Beam takes 553.
- That leaves about 194 for Serapha, Prime, Wave, Tessera and AIRNA together.
- Both can be right only if most rivals fail. Fix: one sentence in each memo.

**15. PRESENTATION. Smaller points.**
- The case table gives BEAM-302 sales in 2033 money ($905M and $3.6B), while the drug table uses 2026 dollars. Label them.
- At the UBS talk the chief executive called an analyst's "10% penetration" of about 10,000 treated patients at $1M a "conservative" assumption. It is company promotion, but it is the opposite view on patients and the memo leaves it out.

## Inputs checked

I opened five cited sources: 10-Q pages R2, R19 and R22, the third-quarter release, and the UBS transcript. I also read both CMS data files. **No mismatch found.**

| Input | Model | Source |
|---|---|---|
| Cash and securities | 1,043.9 | 213.267 + 830.606 |
| Loan | 100.4 | 100.364 |
| Total liabilities; leases | 316.4; 143.5 | 316.398; 143.508 |
| Common shares, 30 September 2026 (before Editas) | 103.44m | 103,443,235 |
| Options and strikes | 12.73m at 34.92, 8.21m exercisable at 39.19 | same |
| Unvested awards and unbooked cost | 3.83m, 81.6 | same |
| 3Q26 revenue, R&D, overhead, net loss | 0.3, 110.1, 31.5, -134.4 | same |
| Loan terms | 10.6%; 40 / 80 / 125 under $1.75B | same |
| Runway | mid-2029 with $200M of loans | same |
| Medicare spend per user, 2025 | 99,565, 1,358 users | same |

Not opened: the S-3ASR (104.6m shares, checked only against the repo's own files) and the analyst notes on peak sales.

## Verdict

**Strongest argument against AVOID:** the market is paying for BEAM-302 to work. If it does, this model, properly reweighted, says about $31. The drug has human proof, an agreed route and data due in 1H28.

**Strongest argument for it:** correcting everything I can measure, in both directions, still gives about $15 to $18 against $26.23, and even a buyer who halves company costs only gets to about $26.

**Would I sign it: yes if** objections 1 and 2 are fixed, the arithmetic in 3 and 4 is corrected, the odds in the table match the odds in the value, and the verdict becomes WATCH with the risto-cel decision and the BEAM-302 data named. I would not sign "AVOID, no single dated event would close the gap".
