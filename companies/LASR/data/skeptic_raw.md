# LASR skeptic review (24 December 2026)

Read: memo_filled.md, model.xlsx (15:15 UTC build, copied before testing), research.md, facts.csv, XBRL, and cited pages.
"Rerun" means I changed one input in a scratch copy and recalculated. Values are per share as base / weighted, against 18.07 / 18.04 as built.

## Recomputed independently
| Item | Mine | Model |
|---|---|---|
| Base DCF per share (rebuilt from revenue and cost lines, own loss, tax, fade and terminal maths) | 14.65 | 14.65 |
| Base FY31 share price | 36.29 | 36.29 |
| Base 5-year IRR | -3.30% | -3.30% |

## Inputs traced (all match unless listed as an objection)
Price 42.945 (px_LASR.json). Shares 58,234,103, RSUs 1,009k, unrecognised stock comp $61.4M, US Government 39% and RTX 11% (10-Q). Revenue Q3 26 73.763 and nine months 236.535 (XBRL, release). Stock comp, nine months, 31.764 (XBRL). Cash 279.4 plus securities 34.8 (10-Q). Adjusted EBITDA 35.612, product margin 47.4%, Q4 guidance (release). JLWS 44 of 86 initial and 627 of 847 ceiling (Breaking Defense). Laser technology line 251.34 to 201.125 (HigherGov). April 2025 low close 6.44.
The filing gives about 3.1M PRSUs in total. The split by grant was not confirmed on the page I could read.
Pages opened: Q3 release, Q3 10-Q, Q2 and Q3 call transcripts, JLWS release, two Breaking Defense articles, two Defense News articles, Defense Post, HigherGov.

## Objections, most serious first

1. **JUDGMENT, too harsh. The bear case is worth less than the cash.**
   - Bear is $4.69. Net cash and other claims alone are $4.86 a share. Bear DCF enterprise value is -$59M (Bear!D241): ten years of operating losses that nobody fixes, sells or closes.
   - At the April 2025 low ($6.44) the market still paid about 1.1x trailing sales on top of net cash, by my estimate, when revenue was $206M.
   - The same multiple on bear revenue of $226M to $301M gives about $8.70 to $9.90.
   - Effect: about +$1.40 to +$1.80 weighted. Fix: floor the bear business at a sale or wind-down value, or show why it deserves less than zero.

2. **JUDGMENT, too harsh, with a missing fact. The fielding date is not in the memo or research.md.**
   - On the Q3 call the CEO said the Department of War "has discussed plans to move the Joint Laser Weapon System, or JLWS, towards fielding in 2028". The memo quotes only "no program of record within a year".
   - First production units are FY31 in base and FY30 in bull (Inputs, por_u).
   - Rerun, units two years earlier: 18.45 / 19.25, and bull rises from 41.32 to 46.54, above the price. That breaks the claim that "even the bull case" is worth less than the price.
   - Fix: add the quote, justify the lag, and add this as a sensitivity.

3. **JUDGMENT, too harsh. FY27 defence products start below the current run rate.**
   - Q4 26 defence products are $39.0M in the model, or $156M a year. FY27 is $152M including $15M of new awards. Other defence hardware is $27M in Q4 ($108M a year), then $89M in FY27.
   - Q4 revenue sits at the guidance midpoint although the company beat the top of its range in six of seven quarters.
   - Rerun, other hardware held at the Q4 rate in FY27: 20.12 / 18.96. Caution: total FY27 revenue already matches consensus, so part of this may be mix.
   - Fix: explain the step down or lift the base.

4. **PRESENTATION. The gap to consensus is shown but never priced.**
   - Rerun, base revenue at consensus through FY30, then my growth rates: 26.25 / 21.72. This moves base value more than any row in the memo's table (+$8.20).
   - Adding exit multiples of 20x and 28x and a 10% discount rate: 31.65 / 26.28. Still well below $42.95.
   - Fix: add both rows. They are the best proof that the verdict holds.

5. **JUDGMENT, both ways. The two valuation methods contradict each other and the average hides it.**
   - The DCF values the business at 6.9x FY36 EBITDA before stock comp (Base!D271). The year-10 exit uses 14x for the same year. Using 14x inside the DCF would add about $6.70 to the DCF.
   - The year-5 exit is generous. 16x is about 38x taxed operating profit for a business the model then grows about 6% a year.
   - Rerun, exit 12x base and 16x bull: 16.10 / 16.00. Exit 20x and 28x: 20.04 / 20.07.
   - Fix: say this in the memo, and show value as a range of about $15 to $22 for the base.

6. **ERROR. "At most about $345M through 2031" is not a maximum.**
   - It applies nLIGHT's 51% share of initial money. Its share of the ceilings is 74% (627 of 847), which gives about $500M.
   - The $676M is FY27 to FY31 money only ($94.8M + $243.3M + $337.8M). The contract was awarded in FY26, so the first $44M is probably on top. The Army also sought $51M of FY26 mandatory money for JLWS (Defense News, 28 April), which the memo and research.md omit.
   - The 82% cross-check (Programmes!B55) counts the funded $44M against FY27 to FY31 money, so it is overstated.
   - It does run the other way that the Navy line also pays for other lasers.
   - Effect: small on value, but this is point 1 of the memo. Fix: "roughly $350M to $550M, depending on the split".

7. **ERROR. Stock comp is counted twice in the DCF.**
   - The $61.4M still to be expensed belongs to awards already in the 63.44M share count. The author adjusts for this in future share issuance (sbc_dil 0.85) but the DCF still charges it as a cash cost.
   - Rerun, adding back about $55M present value: 18.74 / 18.71.
   - Related: the count assumes 200% payouts, which need the stock far ahead of the Russell 2000. That does not fit values of $5 to $18. About 1.0M fewer shares adds roughly $0.30.

8. **ERROR. The E-HEL "26 systems over five years" is not on the cited page.**
   - Defense News and Breaking Defense both say "dozens", over "the next few years". A search found no source for 26 or five years.
   - It supports the $17.9M per system in facts.csv, the $35M price per system (por_p), the size of new orders (aw_m) and the unit ramp (por_u).
   - Effect not known. Fix: find the source, or use a range such as $13M to $19M (24 to 36 systems) and mark it as an estimate.

9. **ERROR. The reverse DCF compares unlike things.**
   - "$2.3B of revenue, about half of the entire laser weapon market" sets whole-company revenue against one market. About 30% of revenue is commercial and more is missile sensing. The Programmes tab strips these out; the memo does not.
   - It uses the lowest forecast ($4.5B in 2035). The other source in research.md has directed energy at $20.5B in 2031.
   - "Grew about 3.5% a year from 2021" mixes in a deliberate exit from cutting and welding. Defence revenue went from $91M in FY23 to $221M in the last twelve months, about 38% a year.
   - Fix: compare laser weapon revenue only, show both forecasts, and show the defence growth rate.

10. **PRESENTATION. "The mix is turning" is one-sided.**
    - The memo cites the Q3 fall in defence products from $34.1M to $26.7M. It does not say management guided that line up in Q4, or that the model has it at $39.0M, a record.
    - It also omits contract liabilities rising from $5.6M to $14.7M and the CFO's "Backlog is strong" (Q2 call), beside a stale year-end 2025 backlog.
    - FY27 product margin is 41.8% before stock comp, against 45.1% in nine months 2026 and a CFO comfort level "north of 40%". Rerun, product cost three points lower: 19.48 / 19.30.

11. **JUDGMENT. "$0.50 if every option were exercised" misleads.**
    - It holds the chance of later production at 35%. Full exercise includes production options, so that chance would rise too.
    - Rerun, all options exercised and production certain in base (bull options also at 100%): 20.77 / 19.75, so nearer $2.70 than $0.50.

12. **JUDGMENT, too generous. Stock comp stays near $36M a year for ten years.**
    - It falls from 12.9% of revenue to 5.2% while revenue more than doubles. It was 12.3% to 12.8% of revenue in FY23 to FY25.
    - Rerun, floor of 8% of revenue: 17.82 / 17.74. With terminal margin cut to match: 17.26 / 17.06.

13. **JUDGMENT. The bull case is an expected value, not a bull.**
    - It still applies 80%, 70%, 45% and 90% odds to its own events. Rerun with JLWS, production and Golden Dome all certain: bull 44.09, weighted 18.59.
    - All three cases sit below the price, so the model gives no weight to the market being right. The "5% chance of $150" line is a patch. Fix: publish a real success case.

14. **PRESENTATION. The best argument for the verdict is missing.**
    - SumOfParts!G11: after valuing the other parts at middle multiples, the price pays 14.0x sales for defence products. The most expensive peer, Karman, trades at 9.1x and grew 56%.
    - Fix: put it in the five points. It does not depend on any forecast beyond FY27.

15. **PRESENTATION. The order market omits a named award.**
    - Germany gave Rheinmetall and MBDA a naval laser contract in July 2026, reported at several hundred million euros. The aw_m note lists only E-HEL and EOS.
    - nLIGHT has no known role, so it may lower the reachable share as much as raise the market.

## Is the verdict too harsh?
The number is, by a few dollars. The verdict is not.

| Rerun | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| As built | 4.69 | 18.07 | 41.32 | 18.04 |
| Consensus revenue, exit 20x / 28x, 10% rate | 4.84 | 31.65 | 51.73 | 26.28 |
| Every kind change together (9.5% rate, 3-point lower cost, Q4 run rate, 20x / 28x, production certain in base and two years early, all JLWS options) | 5.35 | 31.61 | 69.16 | 29.93 |
| The same, plus 9% rate, 40% win rate, sensing 5 points faster | 5.45 | 38.91 | 72.47 | 33.91 |

No single change I tested flips the verdict. Even the last row is 21% below the price. My own weighted value would be about $20 to $23, with a buy price of about $15 to $17.

Peers do not rescue the price: median sales multiple $22, median gross profit multiple $25, sum of parts $17 to $33.

**Strongest argument against the verdict.** Only two vendors were chosen, nLIGHT holds 74% of the ceiling, the Pentagon talks of fielding in 2028, and the customer is closing the rival Army programme. If production orders come in 2028 rather than 2031, the stock could rerate long before the cash flows show it. It closed near $85 in May on less evidence than that. "Avoid" is sound. Shorting it would not be.

**Would I sign it: yes, if** the "at most $345M" claim (6) and the E-HEL citation (8) are corrected, the 2028 fielding quote (2) is added, the bear floor (1) and stock comp double count (7) are fixed, and the memo says the buy price is closer to $15 to $17 than $13.53.
