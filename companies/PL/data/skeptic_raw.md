# PL: skeptical portfolio manager review, 24 December 2026

Price $12.82 (23 December close). Scenario tests were run by changing input cells in a scratch copy of `model.xlsx` and recalculating. Value effects are per share. "Weighted" is the probability-weighted value, now $4.45.

## Independent recompute (base case)

Rebuilt in separate Python from the Inputs tab, not from the workbook formulas.

| | Mine | Workbook |
|---|---|---|
| FY37 revenue / EBIT | $1,267.8M / $103.5M | $1,267.8M / $103.5M |
| Enterprise value (DCF) | $283.3M | $282.2M |
| DCF per share | $1.69 | $1.68 (Base!D253) |
| Year-5 price | $9.16 | $9.15 (Base!D257) |
| 5-year IRR | -6.4% | -6.4% (Base!D259) |

The one-cent gap comes from my simpler quarterly timing. The arithmetic is sound. The problems are in inputs, structure and side tables.

## Convertible: is it counted twice?

- **Year-5 bull price: no.** Bull!X176 (debt) is 0 and 28.8M net new shares enter in FY31. 38.49 x (1 - (18.04 - 11.95) / 24.10) = 28.8, so the capped call is right too.
- **Base and bear: no.** $448.9M leaves cash in FY31 and no shares are added.
- **DCF: no.** $460M is deducted and the share count (367.1M base, 374.3M bull) excludes conversion shares.
- **Sum of the parts and peer cross-check: yes.** See objection 1.

## Objections, most serious first

**1. ERROR (too harsh). The convertible is counted twice in the sum of the parts and in the memo's peer value.**
`SumOfParts` row 20 deducts the $460M at par, then row 22 divides by 420.5M shares, which already include 35.9M shares net from converting it. All the results are under $11.95, so it should be debt only.
- Sum of the parts: $2.43 / $5.30 / $8.54 becomes about $2.78 / $6.06 / $9.49.
- Memo peer value: "$3.74 a share" uses the same mistake. It should be about $4.28. `Comps!C19` shows a third figure, $4.83, because it adds the shares but deducts no debt. So the memo does not match the workbook.
- `Convert` rows 15 to 18 also multiply the weighted value by 420.5M shares, when the scenarios use about 368M. At $12.82 the result is about $6.34, not $6.15.
- No effect on the weighted value or the verdict, but the memo quotes these numbers as support.
- Fix: choose debt or shares by the resulting price, as the DCF loop already does.

**2. JUDGMENT (too harsh). The bull case is not a picture of success, so the odds in the price are never shown.**
The bull is the company hitting its ordinary targets. The October 2025 investor deck targets 20%+ growth and 25%+ EBITDA margin; the bull has 20.2% growth. It is worth $11.80, below the price, so no mix of the three odds can ever equal $12.82. Orbital compute gets no value and no case.
I built a fourth "frontier" case in scratch (my inputs, judgment):

| | FY32 | FY37 |
|---|---|---|
| Data growth | about 30% a year to FY32, then fading to 16% | |
| Sovereign awards | 10.5 programmes a year | 16 a year |
| Revenue | $2.3B | $5.6B (30% a year for ten years) |
| Operating margin | 14% | 27% |
| Price per share | $48 | $111 |

- It is worth about **$25 today** ($22 with a 23% terminal margin and a 22x exit).
- For $12.82 to be fair, this case needs about **40% odds**, with the other three sharing the rest in today's proportions.
- History gives roughly 8% to 12% for the growth alone (objection 3), before asking for a 27% margin.
- At 7.5% odds the weighted value is about $6.0. At 10% it is about $6.5.
- Fix: add the case and lead with the 40%. It is a better answer to the owner's question than the memo's "one in ten chance of $88". The memo should also say what $88 needs: on the `ReverseDCF` grid, about 54% growth a year for ten years at a 30% margin.

**3. ERROR (too harsh). The base-rate comparison leans on the wrong size group.**
The memo says Planet "sits near the line" between companies under and over $325M of sales in 2015 dollars, and leads with the harsher 1.1%. CPI was 237.7 in June 2015 and 337.2 in November 2026. Trailing revenue of $404M is therefore about $285M in 2015 dollars, and FY27 revenue of $434M is about $306M. Both are in the smaller group.
The right figures from the study (page 24, Exhibit 4, which I opened) are 7.7% above 30% growth, 11.9% above 25% and 18.1% above 20%.
Fix: use only the smaller group. Drop the 1.1% and the "5% to 18%" range. The 20% bull odds stay reasonable.

**4. JUDGMENT (too generous). The base value of $3.53 averages two answers that cannot both be true.**
From the model's own later cash flows, the business is worth about $1.16B at January 2032: 5.5 times EBITDA and 1.3 times sales. The exit method pays $3.55B: 17 times EBITDA and 3.9 times sales. That year operating profit is -$7M and free cash flow after stock pay is -$51M.
The memo explains the gap honestly, then averages anyway. The peers used for 17x (L3Harris 14x, Lockheed 16x) turn EBITDA into cash. Viasat, the capital-heavy one, is at 10x.
- Base exit at 11x and bull at 16x: base $2.67, bull $9.95, weighted $3.69 (-$0.76).
- Fix: value the exit on EBITDA less capex, or lower the multiple. Show the two methods as a range.

**5. JUDGMENT (too generous). The base DCF doubles the margin overnight in year 11.**
Operating margin reaches 8.2% in FY37, then `Base!D233` applies 16% from the first fade year. The Inputs note itself says the company's own target works out to about 10%.
- Holding 8.2%: base DCF $0.78 instead of $1.68. Doing the same in the bull (20.3%): weighted $4.18 (-$0.27).
- The first ten years are worth -$400M. Value after year 10 is 242% of the total, so the memo's "most of the value sits beyond year 10" understates it. It is all of it and more.
- Fix: phase the margin in over the fade and say so.

**6. ERROR on fact, size uncertain. "Planet builds and owns the satellites" is not established, and it drives capex per contract.**
The memo's business table says this for sovereign capacity. The capex input (`cx_s`) rests on "Planet keeps ownership", and `hw_sh` says only Sweden takes ownership. The evidence points the other way for the $230M Japanese contract:
- [Via Satellite, 5 February 2025](https://www.satellitetoday.com/imagery-and-sensing/2025/02/05/sky-perfect-jsat-is-planets-customer-for-new-leo-constellation) describes SKY Perfect JSAT investing in "its own" constellation.
- The [10-K policy note](https://www.sec.gov/Archives/edgar/data/1836833/000119312526119957/R14.htm) says some customers buy the satellites, some are booked over time on a cost-to-cost basis, and Planet receives image rights back.
- Planet's own releases do not say who holds title. I could not settle it.
If the customer owns them, the build cost belongs in cost of revenue, not capex, and margins and capex both change.
Fix: reword the memo, and list ownership under "What I could not verify".

**7. JUDGMENT (somewhat harsh). Capex of 22% of contract value is an uplift, not a finding.**
The model's own calibration gives 13%, then adds nine points for unfinished Japanese satellites. The German contract partly reuses those same satellites, and the November contract uses "existing, planned and incremental" ones. Management also says customers fund the build upfront. Against that, own-fleet spending of $50M a year is a guess, so the 13% is soft too.

| Capex, % of value | Base DCF | Base value | Weighted |
|---|---|---|---|
| 13% | $2.20 | $3.88 | $4.71 |
| 22% (bull 20%), as built | $1.68 | $3.53 | $4.45 |
| 30% (bull 28%) | $1.23 | $3.22 | $4.18 |

It does not change the verdict. Fix: show this table in the memo.

**8. JUDGMENT (too harsh). The base case has new awards falling well below the recent pace.**
It signs $320M in FY28 against about $550M a year over the last 24 months, and passes $500M only in FY34. Leaving out the $481M contract gives about $310M, so the input is defensible, but it removes the largest win and keeps no chance of another. Base revenue is 9% under consensus in FY29 and 12% under in FY30, for a company with seven straight beats.
At 3.4 programmes a year (about $550M): base $4.58, weighted $4.92 (+$0.47).

**9. JUDGMENT (too harsh). New programmes are never renewed.**
`ren_rev` applies the 60% renewal rate only to contracts already signed. Programmes signed from FY28 run off to nothing. Adding 60% renewal after about six years, with the same capex, lifts base DCF by about $0.31 (rough estimate). The bull effect is larger because it signs more. Fix: extend the renewal line to new programmes.

**10. JUDGMENT (too harsh). Two items are left out of the base DCF.**
- $931M of tax losses remain at FY37 (`Base` row 184), but later profit is fully taxed. Worth about $0.16.
- The $460M of notes pay 0.5% and fall due in October 2030, yet are deducted at par today. At an 8% yield they are worth about $350M, or $0.30 a share. The year-5 method already discounts the repayment.
Together about +$0.46 on a $1.68 DCF, or about +$0.10 on the weighted value from the base case alone.

**11. JUDGMENT. The 9% data growth is partly an input, not a measurement.**
The split assumes ordinary Asian and European data revenue grows 10%, then reports that data grew 9%. The memo gives the range (4% to 13%) only near the end but states "about 9%" as fact in the case points. The one clean reading is North America at +8%, which supports it. Reported retention of 115% (which includes dedicated capacity) and commercial growth of 39% point higher.
Four more points of yearly data growth: base $5.61, weighted $5.39 (+$0.94). This is the most sensitive operating input. Fix: put the range beside the number.

**12. JUDGMENT (slightly harsh). Bear at 35% stacks every failure.**
Ukraine to zero, no data growth for ten years, a quarter of a signed contract undelivered, awards of $88M a year and no recovery, all at once. Each is possible; together at 35% is heavy for a company with $796M of cash and a contract just signed. Moving ten points from bear to base adds $0.21.

**13. PRESENTATION. The memo leaves out what an owner looking for the future most needs to read.**
From the [Q3 release](https://www.sec.gov/Archives/edgar/data/1836833/000119312526493171/pl-ex99_1.htm) and call: the first Suncatcher satellite launched in September and completed a first test of Google's AI chips in orbit; Planet AI, which searches the archive in plain text, opened to the public in November; and a Pelican ran a customer's AI model in orbit and delivered results in under eight minutes. The memo mentions only "test satellites". It should also say these have no disclosed revenue: Suncatcher funding was $9.7M in nine months and is booked as lower R&D.

**14. PRESENTATION. Smaller wording points.**
- BlackSky's "EBITDA margin near 30%" is one quarter of adjusted EBITDA. The `Comps` tab shows trailing EBITDA of $1.1M on $132M of sales.
- "Ten Pelicans" is cited to the January 2025 contract release, which gives no number. The March 2025 results release does.
- `data/research.md` says the investor deck could not be opened, while the model cites it. I opened it: the 5-8% maintenance capex, $170M average contract and 20%+ growth targets are all correct.

## Inputs checked

Matched to XBRL: Q3 revenue $107.070M; nine-month revenue $317.272M; Q3 operating loss $22.121M; cash and securities $784.6M ($796.2M with restricted cash); notes carried at $448.944M; customer advances $269.3M; nine-month operating cash flow $27.106M; FY26 operating cash flow $134.362M; RPO $715.4M.
Matched to cited pages: guidance, backlog and the EUR 450.8M contract (Q3 release); note terms, capped call and share-sale programme (10-Q R20); Ukraine $35.9M (10-K R51); ten satellites and $230M (company releases); long-term targets (investor deck); base rates (study). No mismatch in any reported number.
Not checked: the November price history, insider trades, and the management discussion in the 10-Q.

## What single change flips the verdict?

None that I could find. Pushing four base inputs to the kind side together (3.4 programmes a year, 13% capex, four more points of data growth, a 10% discount rate) gives base $7.79 and weighted $6.72. Adding the frontier case at 7.5% odds takes that to about $8.1. Still well under $12.82.

What does move is the buy price. With the frontier case at 7.5% it is about $4.50, not $3.34.

**Strongest argument against the verdict:** Planet is one of few Western companies with a working fleet, a factory and a daily archive at the moment governments want their own eyes in space. It has beaten guidance seven times running. The awards that would prove the bull case arrive in single jumps, so waiting for proof may mean paying far more. A model built on average programmes a year cannot capture that.

## Would I sign it?

**Yes, if** the double count is fixed (1), the frontier case and its 40% implied odds are added (2), the base rate is corrected (3), the ownership claim is reworded (6), and the buy price is restated at about $4.50. "Avoid at $12.82" survives every test I ran. "Buy below $3.34" does not.
