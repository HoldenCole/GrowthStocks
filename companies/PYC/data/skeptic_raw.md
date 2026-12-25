# PYC: skeptical portfolio manager's objections, 25 December 2026

I re-ran values with a copy of `independent_check.py` and `strict_check.py`, one change at a time from A$0.760. "Too low" and "too high" describe the memo's figure.

1. **ERROR, too low. "Even certain approval barely pays" (A$1.62) uses the wrong case weights.**
   - It keeps 35/45/20 although approval odds differ by case (6.3%, 14.7%, 26.9%; Odds tab). Weighted by those odds, the cases become 15/47/38 and the value is A$2.49, 63% above the price.
   - The memo already re-weights this way for its 2027 results. So it shows good 2027 tests as A$1.21 in one table and A$1.78 on the day (A$1.60 in today's money) in another.
   - `MODELER_BRIEF.md` requires the re-weighting. The "91% chance needed" rests on the same A$1.62.
   - Effect on today's value: none. Effect on the headline argument: large.
   - Fix: use A$2.49, redo the flip table and the 91%, drop the opening claim and correct `scorecard.json`, which repeats it.

2. **JUDGMENT, too low. All three cases use 42,000 patients.**
   - The 37.5% comes from insurance claims with early-complication markers (PMID 33970726). It misses patients seen only on scans, and it includes some already transplanted.
   - PYC's trial enrols Mayo classes 1C to 1E. These were 357 of 590 Mayo Clinic patients, 60.5% (PMC4279733). That is a referral clinic, so it is a high end. It gives about 67,000.
   - Effect: 67,200 in the bull only gives A$0.93; in every case A$0.98.
   - Fix: vary the pool by case. Today the bull is not a full bull on the input that matters most.

3. **ERROR (internal conflict), slightly too high. The bear board stops in Q1 2027 even after good data.**
   - The 12-month patients are already enrolled, so stopping then is not realistic. It gains only A$0.03 in that branch.
   - The event odds of 28% (`event.json`) count bear successes that the value tree excludes. The tree itself uses 22%.
   - Effect: running the bear to Q4 2027 gives A$0.345 in the bear, A$0.75 weighted, and makes 28% consistent.

4. **PRESENTATION, important. The Watch signal leans on the big idea.**
   - After good Q4 2027 data the strict range tops at A$1.76 only because the big idea's odds rise from 1.5% to 6.3%. Without the big idea it tops at A$1.11, and the strict value that day is A$1.02. Both are below A$1.525.
   - The headline range without the big idea is A$1.34 to A$1.92, which still holds the price.
   - The clause is met under the project rule in both tests, but the memo must say this.
   - Q1 2027 is the nearer event. Its headline top, A$1.531, passes the price by half a cent; its strict top is A$1.06. Keeping Q4 as the named event is right.

5. **JUDGMENT, too low. Licence terms are thin and not shown.**
   - Base licenses before Phase 2/3, yet the memo never states the terms: US$112.5M up front and a 10% royalty.
   - The source deal (Travere and Everest, June 2026) also had about US$1.03B of milestones, for up to five uses, and royalties from high single to double digits. The model has no milestones. One deal is not a base rate.
   - Effect: doubling the up-front payment as a stand-in gives A$0.78.
   - Fix: add odds-weighted milestones, use several deals, print the terms.

6. **PRESENTATION. The memo's base sales, cash, share sales and share count follow a route base does not take.**
   - Base licenses (A$646M against A$500M alone) or is bought. The A$660M of FY36 sales, A$598M of new shares, 1,652M shares and the cash table all assume PYC goes alone. The memo says so only late.
   - Fix: show the licence path beside it.

7. **JUDGMENT, direction open. Regulus's sales forecast may already be cut for risk.**
   - The filing lists "the probability of success in obtaining regulatory approval of farabursen" among the forecast's assumptions. The memo notes the doubt only for the buyer's price.
   - It also matters for market size: the uncut forecast would be larger, so "close to that forecast" would no longer support a 25% class share. My test (class share doubled, buyer's share of worth halved) gives A$1.11. Halving the buyer's share alone gives A$0.73.
   - The model's own note says a better-tolerated class "may double" tolvaptan's 7,000 to 9,000 users. Base has about 10,500.

8. **JUDGMENT, too high. The 32% share assumes PYC matches Novartis's promotion.**
   - The full paper is free (zenodo.org/record/896657), though the memo says only the summary was read. Peak share = 0.23 + 0.46 x promotion share - 0.009 x quarters late - 0.06 if a third drug comes.
   - At 25% to 30% of promotion the share is 21% to 24%. The sample is 29 second drugs with little or no added benefit. The memo names no real second-entrant case.
   - Effect: base at 24% gives A$0.75.

9. **JUDGMENT, too low. The RP11 trial is forced to run at a loss.**
   - The other two small drugs can stop; RP11 cannot (`go = 1`). The memo says the board "takes the best route open".
   - Effect: stopping it gives A$0.80. Fix: let it stop, or call it a deliberate penalty. The 2/6/12% odds themselves look fair.

10. **JUDGMENT, too high. Even odds on the tax refund are generous.**
    - Search extracts of Australian Tax Office small-business guides list interest from business bank accounts as part of turnover. I could not open the page (403), and the guides are not about the research refund.
    - Effect: 80% to 90% odds of losing it give A$0.74.

**Checked and accepted.** Cash of A$655M, research payments, interest, the PC1 result (1.46, range 1.11 to 1.92, n=7), the A$350M plan, the trial's enrolment and Novartis's trial (966 patients, started 8 December 2026, June 2030) match the originals. Approval odds of 14% against 17% for rare diseases and 5% for antisense are fair; I found no step counted twice. The US$150,000 net price is fair. Buyers are in every case. The input changes after the first run are disclosed in `spot_check.md` and moved value from A$0.71 to A$0.76. The gap to the A$4.07 target is explained as far as the evidence allows.

**Would I sign it: yes, if** objections 1, 3 and 4 are fixed and the patient pool varies by case. My combined fixes (bull pool 67,200, RP11 stopped, refund odds 85% against, licence up front US$150M) give about A$0.96, with the start range topping near A$1.13. The shares are still too dear on price, and Watch on the Q4 2027 event stands.

**Strongest argument against the verdict:** if the kidney drug works, the shares are worth well above today's price. The memo's opening line says the opposite.
