# SCTX: skeptical portfolio manager

## Part 1. Blind valuation (written 26 December 2026, before opening the model, memo, scripts or any JSON)

Read so far: research.md, facts.csv, accounts.csv, and the sources listed below. Judgments are labeled.

**What I checked myself**

| Point | Found | Source, opened 26 Dec 2026 |
|---|---|---|
| Cash $174.2m; deferred revenue $38.4m; liabilities $62.8m; 18,937,519 shares; 3,007,765 options at $12.37 | Matches | data.sec.gov companyfacts CIK0001853921 |
| Price $12.86, 24 Dec; $28 to $34 in late August and September | Matches | stockanalysis history feed |
| First data first half 2027, rising-dose part only, no doses given; cash into first half 2029 | Matches | SEC, Q3 release, sctx-ex99_1.htm |
| Trial: 64 people, main completion 30 Dec 2028. Lilly Phase 2: 175 people, Aug 2028. nChroma: 9 people, dosing over | Matches | clinicaltrials.gov API |
| VERVE-102: 9/44/45/33/51/62% by dose, 35 people | Matches | biospace release, 25 May 2026 |
| Verve price around its first good data | $3.26 on 11 Apr 2025; $4.12 on 14 Apr; $5.47 on 23 Apr; $6.27 on 16 Jun, the day before the bid | stockanalysis history feed |
| Verve cash | $497.1m on 31 Mar 2025, 89.14m shares = $5.58 a share; all liabilities $140.7m | data.sec.gov companyfacts CIK0001840574 |

**Two facts that shape my numbers**

1. After good first human data on this same target, Verve traded at about its own cash. The market paid about $62m above cash on the day before the bid.
2. Lilly's $936m for Verve bought $497m of cash. The drug and tools cost $439m, or $580m if every liability is added. The dossier's "$44.50 a share for a Verve-size sale" gives Scribe holders Verve's cash. Like for like it is $27 to $33 a share. Too high by about a third.

**Three linked cases (one event, first human data, mid-2027)**

| Case | Odds | What happens | Worth at mid-2027 |
|---|---|---|---|
| Good: LDL down 50% or more, clean liver, holds for months | 42% | Partner or buyer needed. $1bn peak sales, a quarter of sales as profit, launch 2034, later odds 60% x 65% x 85% = 33%. Tools $50m. 25% chance of a sale at $510m plus cash. One stock sale | $18.4 |
| Mixed: 35% to 50%, or doubts on how long | 30% | 40% of the sales, 60% of the odds. Longer Phase 1 | $8.1 |
| Bad: weak, fading or unsafe | 28% | Three quarters of net cash after closing costs, $5m for tools | $4.1 |

At 12% a year the three give $10.8 today. A big idea of $4.5bn on 40m shares in ten years, at 3% odds, brings it to **$11.5**.

**Start-buying range, blind: $9.50 to $14.** After good data $14 to $24. After mixed $6.50 to $10. After bad $3 to $5.50.

At $12.86 the price is inside the range, above its middle. Small first position at most.

What moves it (value today): half the sales $10.2; double the sales $14.1; good odds 50% (bad 25%) $12.4; good odds 35% (bad 35%) $10.6; no buyer $10.0; buyer 40% $12.5; discount 10% $12.4 or 14% $10.8.

## Part 2. After opening the model

Tests ran on a copy in the scratch folder. "Value" is the weighted value a share. "Top" is the top of the start range after good first data. The model has value $7.39, start range $6.21 to $8.30, top $12.68. The top only has to pass $12.86 for the word to become Watch.

### Mine against the model

| | Blind | Model |
|---|---|---|
| Good / mixed / bad odds | 42 / 30 / 28% | 50 / 20 / 30% |
| Worth on the day: good / mixed / bad | $18.4 / $8.1 / $4.1 | $10.75 / $4.45 / $4.61 |
| Later odds after good data | 33% | 33% |
| Peak sales, middle case | $1.0bn | $1.15bn |
| Drug to a buyer after good data | $510m | $264m, all cases averaged |
| Weighted value | $11.5 with the idea, $10.8 without | $7.39 without |

**Where I was wrong.** I credited nearly all the cash after good and mixed data. The model spends $213m from mid-2027 to mid-2030, of which only $75m is the second trial. That gap is real. With it, my good value is about $14.6, my mixed value about $5.5, and my weighted value about $8.5 without the idea.

### Objections, most serious first

1. **ERROR in the evidence. Later odds: wrong record beside them (reads as too low).** The memo and spot_check set 33% after good data beside "5 of 15 PCSK9 drugs that reached people were approved, 33%". That record starts at the first human trial. The model's like figure is 19%. The model's own test for drugs that had already worked in people is 45%: value $8.99, top $16.22. The odds may stay lower, because a one-time gene drug has more ways to fail. The stated support for them does not hold. Fix the comparison and argue the discount openly. At 40%: $8.29 and $14.68.

2. **ERROR. Spending after good data is too low (value too high).** The memo says "my spending agrees" with cash into the first half of 2029. It agrees only because the $75m second trial is squeezed inside the company's plan. The company's cash plan funds Phase 1 (prospectus use of proceeds, by way of research.md; that the plan leaves out a second trial is my inference). Analysts see a 2028 loss of $98.5m against $68m of cash used here. A fifth more spending: $7.05, top $11.93.

3. **ERROR of footing. Worth after a failure (value too low).** The 12-firm record divides market value by cash less *debt* (Odds tab, D). The model applies 0.80 to cash less *all* bills and leases, $24.4m. The memo says "times the cash". $3.3m of that $24.4m is also grant money received ahead of work (10-Q note 16), which is work owed, like deferred revenue. On the record's footing bad data leave $5.62, not $4.61. Value $7.88, top $12.90. Part of the bills would be paid by then, so the true effect is between nothing and +$0.49.

4. **JUDGMENT. Bull weight and its list (too low).** The list of 14 later drugs has Praluent and a hemophilia drug but leaves out Leqvio. Leqvio came later on this same target, wins on fewer doses, and sold $506m in 3Q26, up 63% (Novartis release). It is the closest case there is. With it the list has 5 of 15 bulls, 33%, against 17% used. A cut is fair, because the class must first become common. But the bull case already carries its own low 12% share for one-time drugs. I would use 20%: $8.11, top $14.23.

5. **JUDGMENT. The one real price says sales are too kind (value too high).** The model's tables give $674m for Verve. Lilly paid $439m above cash. The model matches that price only with sales 23% lower. Counting half of the later payment of up to $3.00 a share, 10% lower. At 10% lower: $6.74, top $11.24. The memo uses $674m to show it is "not harsher". It should also say that the test points down.

6. **The board that stops early: a base rate exists, but it is applied to one case.**
   - The 4 of 15 comes from BIOA (firms priced below cash) and is used there at 25% and in PRTA at 20%. FDMT uses 30% and KROS 31% from their own lists. BEAM, DTIL and LYEL have no such odds. So it is house practice in part, not a rule.
   - It was added after the first word, and the memo says so. It adds $0.11 to value and $0.24 to the top. It does not flip the word.
   - The memo says going on is worth less than stopping in bear *and* base, yet only bear can stop. With both: $7.45, top $12.81. Keep the input, and use it in both.

7. **JUDGMENT. In 83% of the weight, good news is worth less than bad news.** Alone after good data: bear $2.52 and base $2.73, against $4.61 after bad data. The brief says a win is never worth less than a failure. The defense is fair: the board cannot know the case in 2027. A floor at the failure value gives $8.04 and $14.20, which is too kind, because it lets the board see the future. A license right after good data, with the partner paying for the second trial, is a real route and is not modeled.

8. **The big idea: right to leave out, for a better reason.** The $2.43 gain treats the idea as new. It is mostly the bull case with the drug approved, which is worth about $123 a share today against $251. Net of that, 1% adds about $1.3. It also pays 15 times profit in 2041, two years before the 2043 patent ends and six before the model's own sales decline. DTIL uses 11 and left its idea out because it was the same size as its bull. Say the same here. The 15% and 40% steps have no source.

9. **PRESENTATION and list gap.** The five price moves after good data leave out CTX310, the closest LDL case: $55.12 on 7 November 2025 to $54.58 on 10 November, 0.99 times. The average falls from 1.36 to about 1.30. Effect on value: a few cents.

10. **PRESENTATION, dossier.** "A Verve-size sale is $44.50 a share" hands Scribe holders Verve's $497m of cash. Like for like it is $27 to $33. The model does not use the figure.

### Points that hold

- **Trial odds are not counted twice** in the tree. Sales are after approval, and odds apply once. Case weights carry share, price and FDA demands only.
- **The 85% kept after the second trial** has no source, as the memo says. At 100%: $7.89, top $13.79. At 60%: $6.54, top $10.81. It overlaps in part with the 11% rate.
- **Buyer odds of 22%** follow the house rule. In bear and base that buyer pays for cash and gets a drug worth nothing. One price at the average worth would give the same weighted value.
- **FDA doubt** is handled as a case input. The Lerochol letter of 12 December 2025 asks only for a study in children, as stated.
- **Share count** ($100m at $17.36, then $80m, 35m shares by 2030) is reasonable.
- **DTIL and BEAM.** Same 11% rate. DTIL's odds change by case, and its base chain is about 19% (35% x 60% x 90%) against 33% here. A proven target explains part. BEAM counts no buyer and no early stop.
- **Checked and correct:** cash, liabilities, deferred revenue, shares, options, price, Verve cash and prices, Editas at $63m above cash, Repatha $666m US and $419m elsewhere, Leqvio, list prices, hemophilia uptake, trial records.

### All corrections together

| | Start range | After good | After mixed | After bad |
|---|---|---|---|---|
| Model | $6.21 to $8.30 | $8.66 to $12.68 | $3.75 to $5.25 | $3.46 to $4.61 |
| Points 2, 3 (in full) and 6 | $6.44 to $8.58 | $8.55 to $12.48 | $4.26 to $5.84 | $4.21 to $5.62 |
| The same, bull at 20% | $7.06 to $9.41 | $9.53 to $14.01 | $4.57 to $6.33 | $4.21 to $5.62 |
| The same, and sales 10% lower | $6.42 to $8.57 | $8.58 to $12.41 | $4.26 to $5.84 | $4.21 to $5.62 |

**Final word: AVOID, on the border. Start buying at $6.50 to $9.** After good data $8.75 to $13, after mixed $4.25 to $6, after bad $4.20 to $5.60. The errors I can prove nearly cancel. Fair judgments put the top after good data anywhere from about $11 to $14, so the last 1.4% means nothing. The stricter test ($4.33, top $6.10) leans to Avoid.

**Strongest argument against my word.** The model's own list weights (value $10.11, top $18.54) and the 45% record for LDL drugs that worked in people each make it Watch, and Leqvio shows a late drug on this target can win.

**Would I sign it: yes, if** points 1, 2, 3 and 6 are fixed, Leqvio is added to the list with the bull weight argued again, and the memo gives the top after good data as a range, not as $12.68 against $12.86.

### Could not check

- The FDA review of Merck's pill (file too large to open), so "accepted surrogate" rests on the dossier.
- Royalties, patents and monkey doses in the prospectus (the page cuts off).
- What the $8.2m of other long-term liabilities is.
- Any FDA view on a one-time gene drug, any patient survey on one-time against pill or shots, any maker's price.
- Why nChroma stopped. Fierce Biotech and BioPharma Dive extracts give no reason.
- Praluent's US sales, the trial-cost study and the approval-rate tables: not opened.

### Sources opened 26 December 2026

data.sec.gov company facts for CIK 1853921, 1840574 and 1650664; SEC pages for Scribe's third-quarter release, 10-Q, note 16 and prospectus (first part); Verve offer release; Editas, Amgen and Novartis third-quarter releases; clinicaltrials.gov records NCT07428473, NCT07839936, NCT07200193, NCT06008756; FDA letter for BLA 761427; stockanalysis price history for SCTX, VERV, EDIT, BEAM, DTIL, WVE, CRSP; BioSpace release on VERVE-102 (25 May 2026); BioPharma Dive on hemophilia (5 December 2025); peptidenewsdigest.org price page. The terms of Verve's later payment come from a search extract of Lilly's offer.
