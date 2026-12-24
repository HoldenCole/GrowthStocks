# Skeptic review of NTLA, 24 December 2026

Fresh reader. I reran the rNPV from the Inputs with my own working-capital step. It matches the workbook to the cent on all three cases ($0.01 / $1.18 / $41.96, weighted $8.93) and on six of the author's reruns. "Weighted" means bear/base/bull before the big idea. "Fair value" includes it. The effects below come from my script, one change at a time, and do not add up exactly.

**Summary.** The filed facts are clean and the arithmetic is good. The errors I found point both ways and nearly cancel, so on arithmetic alone "start buying" survives. It does not survive one modelling choice: the case method assumes that a high price, fast uptake, good trial odds and a big heart market all arrive together. Loosen that halfway and fair value is about $7.50, with a start range of about $6.30 to $9.00. $9.52 is then above the range. **My verdict is WATCH, not START BUYING.**

**My own view, written before I read the author's reasons:** lonvo-z approval 88% to 92%; 900 to 1,000 US patients over ten years in a middle case; net price $1.7M to $1.9M; nex-z heart odds 20% to 28%; value $6 to $10 a share, about $8. My odds match the author's. My middle-case patient count is half of his 1,946 by 2036.

## Objections, most serious first

**1. JUDGMENT, decides the signal. Everything good is stacked in one 20% case.**
- Inside each drug, price, patients and trial odds multiply. Bull has all of them high at once: $2.4M net price, 40% of switchers, 9,000 patients, 49% trial odds, $900k nex-z price, 3.5% yearly treatment. Nothing in the evidence ties a high HAE price to fast uptake. The finance chief's "a lot of resistance" at the top of the range suggests the opposite.
- I kept every input and its 35/45/20 odds, and only let some inputs vary on their own:

| What varies on its own | Weighted value | Fair-value range (13% / 11% / 9%), author's big idea |
|---|---|---|
| Nothing (author) | $8.93 | $8.32 / $9.78 / $11.62 |
| Lonvo-z price and cost of goods | $7.38 | $7.00 / $8.25 / $9.81 |
| Nex-z trial and approval odds | $6.70 | $6.54 / $7.58 / $8.87 |
| Both | $5.05 | $5.13 / $5.95 / $6.97 |

- Freeing the nex-z odds alone puts $9.52 above the range.
- Full independence is too harsh. A drug that wins well also sells well, and company costs would adapt. Halfway is my best guess. The author's version is one extreme, and the memo never says so.
- The two drugs being good together is not the problem: separating them from each other changes little ($8.55).
- Fix: show this table, take the middle, and move the range.

**2. ERROR, too harsh. The 7,500 patients are already adults.**
- The deck (slide 48) says "About 7,500 U.S. Adults Are Treated for HAE". The model multiplies by 92% to remove people under 16 (`lz_elig`).
- Setting base to 100%: base goes from $1.18 to $2.36, weighted **+$0.53**. Bear (7,000, "patients" in the 10-K) and bull (9,000, from BioCryst's wider count) can keep the cut. In all cases: +$1.12.

**3. ERROR. The big idea is counted twice.**
- The author's 1% is built from outcomes where nex-z wins and lonvo-z does as well as in bull. Those outcomes are already in the bull case, worth $72 a share when nex-z wins. The memo admits the overlap, but the model adds the full 1% x $95. The guide says the odds must not overlap the bull's.
- Adding only the extra ($95 less $72) gives +$0.23, not +$0.86. Fair value **-$0.62**, to $9.16. That is below today's price.

**4. JUDGMENT, too kind. The nex-z bull has no patient limit.**
- Lonvo-z correctly uses up its patients. Nex-z does not. Bull treats 3,780 Americans every year at peak, against the 5,000 to 8,000 new cases a year the model itself cites. That is 47% to 76% of all new cases, for about a decade, against pills, cheap generics and Alnylam.
- "About as much as Amvuttra does today" misleads. Amvuttra is paid for every year by the same patients. A one-time drug must find new ones.
- At 2.5% a year instead of 3.5%: weighted **-$1.30**. At 2%: -$1.97.
- Fix: give nex-z a shrinking pool like lonvo-z, or cap it at about a third of new cases.

**5. PRESENTATION, important. "Uptake like Hemgenix" is true only to 2030.**
- Base has treated 7% of eligible patients by 2030, then 28% by 2036 (1,946 people) and 43% by 2045. Bull reaches 47% by 2036. The memo shows only the four-year figure. The 28% is on the Launch tab.
- If base stays at the Hemgenix pace after 2030 (about 140 a year), base is worth $0.01 and the weighted value falls $0.53.
- Evercore's $500M is a ceiling ("top out at") and was set before the Phase 3 result. "Close to my base" means base sits at that analyst's best case, and the bull is 2.6 times it. Consensus for 2030 is higher, so base is still defensible.
- Base also assumes the share of switchers never falls, although two six-monthly drugs report in 2027. A 7% yearly slide after 2031 costs $1.04.

**6. JUDGMENT, too kind. Bull pays nothing for a Broad licence.**
- The patent board has ruled for Broad again, and no Intellia licence is disclosed. There is a price for this: Vertex paid Editas $50M upfront, up to $50M more, and $10M to $40M a year to 2034 for Casgevy. That is in `CRSP/data/research.md` but not in this memo. Success makes a claim more likely, not less.
- 3% in bull, as in base: weighted **-$0.47**. 5%: -$0.77.

**7. JUDGMENT, too harsh. Tax losses capped at 60%.**
- US law allows 80% and BEAM uses 80%. The 10-K found no material limit up to 2022. Using 80%: weighted **+$0.26**. The averaging argument was tested and rejected for CRSP and BEAM. The share-sale limit is a real risk, but it applies to BEAM too.

**8. PRESENTATION. The real spread of outcomes is worse than the memo shows.**
- I split each case into actual approval and trial results, with a floor at zero in each. On the author's own inputs: **about a 70% chance the shares are worth less than $1, a 29% chance they are worth more than $9.52, and an 8% chance of more than five times.** About 9 of the 29 points are base-case wins worth only $9.70 to $9.90. The middle outcome is close to zero.
- "Return a year if I am right: 12%" is the return on an average. Put these odds beside it.

**9. JUDGMENT. New shares, the zero floor and a sale of the company roughly cancel. The memo's claim is close to right, but for the wrong pair.**
- Selling $368.5M at today's price: -$0.63. I confirm it. Floor in each outcome: +$0.34. These two leave -$0.29, so they do not cancel.
- Counting the author's own sale odds (15% base, 10% bear) adds +$0.37, and then all three net to about +$0.08. Leaving all three out is fair.
- The sale odds look low, not high, for a company with one approved drug. At 30% in base the effect would be about +$0.75.
- The share sale matters most right after 10 March 2027. It is a reason to wait.

**10. JUDGMENT. The bear is right to be near zero.**
- Bear equity is -$553M before the floor. Cash with no new money is $100M at the end of 2027, against a $75M loan and $156M of leases. The wind-up tests are sound. A 35% chance of losing nearly everything is fair for this company.
- One case is missing: approval, slow sales and a sale of lonvo-z in 2027 while cash remains. I would allow $0.50 to $1.00, or +$0.17 to +$0.35. BEAM's bear now has a sale value and this one does not.

**11. Checked and right: nex-z odds of 22%.**
- The two-trial method is sensible and the source figures match. A 15% deeper effect is generous. Against that, this trial runs until enough events happen, while the failed one ended on a set date, which helps nex-z. I would use 20% to 25%.
- The death, the hold and the gene marker are treated fairly. The chief executive says the marker is "almost certainly" specific to nex-z, and no lonvo-z patient has had a liver rise above Grade 2.
- Not in the memo: he said at Jefferies that heart enrolment is "ahead of our schedule".

**12. ERROR, small. Flip points use old working capital.**
- `independent_check.py` keeps the workbook's FY26 to FY36 working capital when sales change. With it updated, nex-z odds can fall 34% (memo: 31%) or must rise 29% (memo: 27%). Lonvo-z price: $1.58M and $2.10M (memo: $1.59M and $2.09M). Patients: 23% fewer (memo: 22%). The bull odds of 15.6% and 23.4% are right.

**13. PRESENTATION. What the bull needs.**
- The memo says the bull "needs a fast launch and a clean heart trial together". It does not need the heart trial to win. Bull with a failed trial is still $21.80. Say that the 20% is for good conditions and that the heart result is a further 40% chance.

**14. Partner payments: treatment is right.**
- The 10-K confirms: Regeneron takes about 25% of nex-z costs and commercial profit, lonvo-z is wholly owned, and Caribou is owed a low to mid single-digit royalty. The $100M Rewrite milestone applies only to products using that technology. The 10-K names no other royalty owner.

**15. JUDGMENT. The range is too narrow.**
- 9% to 13% moves fair value from $8.32 to $11.62. Moving the bull odds from 10% to 30% moves the weighted value from $4.73 to $13.12. The memo says the range understates doubt, then gives an instruction based on it. The company's secured loan costs 11.1%, so 11% for its shares is on the low side. I kept 11% because CRSP and BEAM use it.

## All corrections together

| Version | 13% | 11% | 9% | $9.52 is |
|---|---|---|---|---|
| Author | $8.32 | $9.78 | $11.62 | inside |
| Objections 2, 3, 6, 7 fixed | $7.97 | $9.50 | $11.39 | inside, at fair value |
| Same, stacking loosened halfway | $6.30 | $7.51 | $9.01 | 6% above the top: **WATCH** |
| Same, and bull nex-z at 2.5% a year | $5.52 | $6.57 | $7.88 | 21% above the top: **WATCH** |

## Same treatment as CRSP and BEAM?

| Item | NTLA | Match? |
|---|---|---|
| Discount rate 11%, price growth 2%, 25% fade, 12 years | same | yes |
| Case odds 35/45/20 | as CRSP; BEAM 30/50/20 | yes |
| Unvested awards | in the share count, $50.6M taken out of future stock pay | yes |
| Tax losses | 60%; BEAM 80%; CRSP 100% for ten years (Swiss) | **no**, objection 7 |
| Receivables and stock | collected as sales shrink | yes |
| Payables | held at $59.3M to 2050; CRSP and BEAM tie them to costs | **no**, small in base, nothing in bear because of the floor |
| Go-or-stop tests | per drug, no company costs. The author's 27 tests show no fall in value per share | result yes, method simpler |
| Company costs | one path per case, as CRSP; BEAM links them to failure | as CRSP |
| Sale value in bear | none; BEAM has one | **no**, objection 10 |
| Early platform (base) | $75M; CRSP $250M; BEAM about 1.0 times cost | lower, and I agree |

## Facts checked at source

| Fact | Model | Source | Result |
|---|---|---|---|
| FDA date | 10 March 2027, priority review, no advisory meeting planned | [8 September release](https://www.sec.gov/Archives/edgar/data/1652130/000119312526385194/ntla-ex99_1.htm) | match |
| Phase 3 | 80 patients (52 and 28), -87%, 0.26 against 2.10, 62% against 11% | [April release](https://www.sec.gov/Archives/edgar/data/1652130/000119312526179401/d138980dex991.htm) | match |
| Confidence interval 78% to 93%; 7,500; 65% on prevention | same | [November deck](https://www.sec.gov/Archives/edgar/data/1652130/000119312526460948/ntla-ex99_1.htm) | match, but 7,500 are **adults** |
| Cash $614.8M, revenue 7.2, R&D 83.3, overhead 46.1, loss 127.5, equity 613.1 | same | [3Q26 release](https://www.sec.gov/Archives/edgar/data/1652130/000119312526448673/ntla-ex99_1.htm) | match |
| 140,358,512 shares; $368.5M left to sell; 240M authorised | same | [Shelf filing](https://www.sec.gov/Archives/edgar/data/1652130/000119312526470525/d150437ds3asr.htm), pages read in part | match |
| Loan steps, 6.15% margin, $50M minimum cash, September 2031 | same | [Loan 8-K](https://www.sec.gov/Archives/edgar/data/1652130/000119312526383645/d110798d8k.htm) | match |
| Failed eplontersen trial 0.89, 1.14, 0.71 | same | [AJMC](https://www.ajmc.com/view/eplontersen-misses-attr-cm-end-point-shows-less-functional-decline) | match |
| Regeneron, Caribou, Rewrite | same | 10-K text | match |
| Editas licence terms | not in memo | [BioPharma Dive](https://www.biopharmadive.com/news/editas-vertex-crispr-patent-deal-gene-editing/702499/), search summary | confirmed |

**Not confirmed.** Research section B7 cites the Jefferies talk for "most payers may require other drugs first". Two automated reads of that page did not find it. I found no news of a share sale or an FDA problem in December, but my search returned nothing dated after 5 November. I did not reopen the April share-sale 8-K or the stock award note.

## Would I put real money in at $9.52?

**No.** My fair value is about $7.50, about 70% of outcomes lose nearly everything, and two dated events favour waiting.

- **Waiting is cheap on the author's own numbers.** Approval lifts his weighted value by about $1.00. A final rejection cuts it by about $7.90. A share sale after approval is likely, and that is a natural entry point.
- **If someone insists on owning it now:** at most 0.5% of the portfolio, treated as money already lost, with no adding before the FDA decision.
- **I would start** below about $7.50 before the decision, or after approval, once the price and the share sale are known. Ceiling of 1% until at least 30 paid patients are treated.

**Strongest argument against me:** the median analyst target is $13 to $15, the drug works, the FDA odds are about 90%, and a buyer who already sells HAE drugs could justify about $17 on the author's inputs. If a bid comes in 2027, waiting costs the whole gain.

**Would I sign it: yes if** the verdict becomes WATCH, the memo shows how much value depends on the bull's inputs arriving together, the adult patient count and the double-counted big idea are fixed, and the outcome odds in objection 8 appear in the verdict box. I would not sign "START BUYING at $9.52".
