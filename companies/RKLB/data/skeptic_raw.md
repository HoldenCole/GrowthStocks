# RKLB: skeptical portfolio manager review (2026-12-24, price $57.40)

## Recomputation and checks that passed

- **Base DCF: matches.** I rebuilt unlevered cash flow from EBIT, tax, D&A, capex and working capital (Base rows 164-261), then re-coded discounting, fade, terminal value and dilution in Python. $10.4624 against Base!D292 $10.4624. Bear ($0.01) and Bull ($31.54) also match.
- **Base 5-year IRR: matches.** 22 x 1,263.7 EBITDA + 1,688.9 cash - 801.9 debt - 90, over 750.6m shares = $38.10. That is -7.84% a year against Base!D298 -7.84%. Bear -36.87% and Bull +10.55% match.
- **These match the sheet's method. They do not prove the method is right** (see 1, 7).
- **Falcon 9 claim: correct.** Flights by year: 2010 2, 2011 0, 2012 2, 2013 3, 2014 6, 2015 7, 2016 8, 2017 18. The first flight was June 2010, so 2015 is the sixth calendar year. One of those seven failed. https://en.wikipedia.org/wiki/List_of_Falcon_9_and_Falcon_Heavy_launches_(2010-2019)
- **Inputs that tie to a filing or the cited page:** Q3 revenue 267.8; operating loss 79.2; cash and securities 4,712.3; common 632.0m; preferred 40.95m; pledged 7.45m; 0.4000 ratio and $27 cash; term loan 1,775; Iridium gross debt 2,159.5, cash 97.9, Q3 EBITDA 135.6; backlog 3,573 with 33% due in 12 months; Q4 guidance 270-290. Pages opened: 10-Q R2, R17, R18, R44; Q3 release; closing 8-K; Iridium Q3 release; Q1 and Q3 call transcripts; Payload.
- **Engine logic with no fault found:** cash flow signs, no double count of quarters and years, NOL 80% cap, stock comp charged once in the DCF, treasury method, fade algebra, terminal formula, IRR formula, reverse DCF solver.

Value effects marked "re-run" come from recalculating a scratch copy of the workbook. The rest are arithmetic on sheet values.

## Objections, most serious first

**1. JUDGMENT (too generous): the two valuation methods contradict each other and the memo does not say so.** Base DCF is $10.46 and the discounted year-5 exit is $23.08, a gap of 2.2x. MODEL_GUIDE.md says to explain any gap over 2x.
- On the sheet's own later cash flows at 10.5%, the company is worth $12.8B at end FY31, or 10.2x EBITDA. The exit assumes $27.8B, or 22x (49x EBIT). A buyer at 22x would earn about 7.1% a year.
- Iridium is 49% of FY31 EBITDA (617 of 1,264). At 22x it is worth $13.6B, against $7.35B just paid (13x 2027 EBITDA). The bear break-up uses 8x and Iridium's adviser cites peers at 5.9-10.1x.
- FY31 is also mid-way through the network replacement. The memo itself warns against valuing Iridium before that bill.
- Effect: Iridium at 9x and the rest at 22x takes base from $16.77 to $13.53, and weighted value from $17.65 to about $14.80 (Iridium at 9x in all three cases, the rest at each case's own multiple).
- Fix: split the exit multiple by business, deduct unspent replacement capex, and show both methods in the memo.

**2. ERROR (engine and data, serious for other companies): convertible debt disappears.** `history.py` STOCK['debt_nc'] misses the tags several companies use, and `std.py` then puts the debt in "Other non-current liabilities". All checks still pass, because that line is a plug.
- RKLB: Hist_A row 49, "Debt (incl. converts)", shows $1.7m for 2025. The balance sheet had $152.4m of converts. At 30 Sept the $1.289m convert is outside the 1.716, yet `cv_carry`=1 subtracts it as if it were inside. RKLB effect: about $0.00.
- Running `standard()` on default tags gives debt of **0** for PL (XBRL shows $449m of convertible notes), CRSP ($587m of long-term debt) and ILMN ($1,789m of long-term notes). Those DCFs would be overstated by the full amount unless overridden.
- Fix: add ConvertibleNotesPayable, LongTermNotesPayable, LongTermDebt, OtherLongTermDebt and NotesPayableCurrent without double counting, and add a check that fails when debt is zero but any debt tag is not. Also look at ILMN's other current liabilities, which come out at -$250m.

**3. ERROR: Neutron is not "a year behind plan".** The company plan is 1, 3, 5 flights. From a 2027 first flight that is 2027: 1, 2028: 3, 2029: 5. Base (Base!row 50) has 0, 2, **5**, 9, 13. By 2029 it is on plan. The memo makes the claim three times.
- Effect of a true one-year shift (re-run): base $16.77 to $15.30, weighted $17.65 to $16.99, buy price $13.24 to $12.74.
- Fix: shift the flights or change the words.

**4. JUDGMENT (too generous): the cadence comparison is right but undersells the problem.** If Neutron first flies in 2027, 2031 is its fifth calendar year, not "fourth or so". Falcon 9 flew 6 times in its fifth year. Electron, this company's own rocket, also flew 6 (2021: 1, 3, 6, 7, 6). Base has 13. It also has 147 value-earning flights to FY36 with no failure or stand-down. Electron has 4 failures in about 95 orbital flights. https://en.wikipedia.org/wiki/List_of_Electron_launches
- Fix: use 6-8 flights in 2031, or include one failure year. Effect is probably larger than item 3; I did not run it.

**5. JUDGMENT (too harsh at the top, too kind at the bottom): the scenarios give 0% chance that today's price is fair.** The best case is $44.53. With 90% yearly volatility and a history of adding businesses, that is overconfident. The memo's "10% chance of $415" paragraph concedes a tail that the model leaves out.
- A 5% case worth $150 today, scaling the others down, takes weighted value to about $24.
- At the other end, the bear DCF is $0.01 and is given zero weight, while a 12x exit is used for a business with negative free cash flow through FY35. Treating bear like the others gives $1.73, not $3.43 (weighted -$0.60).
- Fix: add a small fourth case or a stated tail, and disclose the bear DCF result.

**6. JUDGMENT (too harsh): the $13.24 buy price is below the low end of the workbook's own sum of the parts.** SumOfParts low case ($10.5B, Neutron at zero) is about $13.80 a share; the middle case is about $22.25. At $13.24, after Iridium at the price paid, Electron and Space Systems cost about $2.7B, or 3.1x trailing sales, for units growing 49% organically. The 25% margin comes on top of a 10.5% discount rate and a 35% bear weight.
- Fix: reconcile the two in the memo. I would show $13-19, using the $18.90 return-based price as the top.

**7. JUDGMENT, with a small engine inconsistency (too harsh): cash flow falls off a cliff in year 11.** Base goes from 1,241 in FY36 to 653 in the first fade year (-47%); bull from 3,224 to 1,931. Causes:
- Terminal margin is below the modelled FY36 margin (21% against 22.4%; bull 27% against 31.6%).
- Return on new capital of 22% is the *average* return in FY36. The model's own incremental return for FY31-36 is 51%.
- Forecast years are discounted mid-year but fade and terminal flows at year end. This alone is worth +$0.44 on base DCF and +$1.20 on bull, and it affects every company.
- Part of the drop is legitimate, because FY36 Iridium capex (160) is half its depreciation (315).
- Effect of mid-year timing, modelled margins and higher returns (35% base, 50% bull): base DCF $12.60, bull $39.95, weighted value about +$1.30.
- Fix: use mid-year timing throughout, and justify the return on capital from incremental figures.

**8. JUDGMENT (too harsh): the reverse DCF needs twice the capital the base case needs.** It assumes $1.10 of revenue per dollar of new capital (ReverseDCF!B7). Base produces $2.15 over FY26-36. At 2.15 the implied growth is 33% a year to $31.5B, not 36% to $37.4B. The point survives, but the headline is overstated.
- Fix: tie the input to the base case or show both.

**9. PRESENTATION (material omission): "I agree with the near term" is only true for revenue.** Guidance!row 11 has 2027 EBITDA without Iridium at -$31m against consensus of +$134m. The memo discloses only the 2030 gap.
- Fix: state it. It is the first test of the thesis.

**10. ERROR (omitted asset): capped calls worth up to $201.9m are left out.** research.md line 218 has them; the model does not. The cap price is $8.04, far below today's price. The CFO gave a maximum payment of $201.9m by 2029. (10-Q R17; Q1 2026 call.)
- Effect: up to +$0.27 a share before discounting; weighted value to $17.85 (re-run).
- Fix: add it to `other_claims` at a discounted value, after checking none has been unwound.

**11. ERROR (engine design, small here): shares are issued at prices the scenario contradicts.** Base issues stock at $74.60 in FY31 while its own year-5 price is $38.10. Bear raises at $8.61 against $5.70, falling to $3.52. The Inputs note says the path is "near the path of the scenario itself". Dilution is understated.
- Effect: weighted -$0.08 (re-run). It would be large for a company that burns cash and must raise.
- Fix: warn when `px_index` differs from the model's own price path by more than 20%.

**12. ERROR (engine, small): book amortization of acquired intangibles is treated as tax-deductible.** This was a stock deal, and the $1,125m deferred tax liability exists because these costs are not deductible. The sheet deducts about $92m a year for Iridium and Aireon and holds the liability flat forever.
- Effect: about -$0.07 to -$0.15 a share for the intangibles, because losses shelter most of it to FY33. The satellites' low tax basis would add to this; I could not size it.
- Fix: add a non-deductible amortization line to the tax base.

**13. JUDGMENT (too harsh): the 2028 slowdown is unexplained.** Space Systems grows 43% in FY27, then 5.5% in FY28, though 67% of a record backlog falls due after 12 months. The CFO describes about 20% as the long-term rate. Launch and space together grow 9% in FY28.
- Effect of bookings that give roughly 15-18% growth in FY28-29: base +$1.17, weighted +$0.53 (re-run).
- Fix: smooth it, or name the contract that rolls off.

**14. PRESENTATION: two Iridium statements are firmer than the evidence.**
- "It brings about $558M of yearly EBITDA" is the model's FY27 forecast, not today's level. The last four reported quarters sum to $486m (Aireon included only since July), and Q3 annualised is $542m, down 1% on the year.
- research_iridium.md shows conflicting replacement timing: Iridium's CEO said spending would ramp up to 2034-35, while the proxy plan shows a drop from 2031. The memo gives only the harsher reading. A two-year delay adds $0.44 to base and $0.20 to weighted value (re-run).
- Fix: label 558 as a forecast and mention the conflict.

**15. PRESENTATION: two passages do not match the model.**
- The "three years on" story has a $1.5B share sale. The bear sheet raises nothing before FY30, and $964m in total by FY35.
- "97 times Neutron's 2031 gross profit" picks an early ramp year. On FY36 gross profit ($972m) it is 27 times.
- Fix: align the story with the bear case and show both multiples.

## Verdict

**What would flip it?** No single input. To earn 10.5% a year from $57.40 the year-5 price must be about $95, which is the bull case. To earn 15% it must be about $116. The corrections run both ways: items 1, 3 and 4 lower value; items 7, 10 and 13 raise it. My rough range for weighted value is $14-20, or up to about $24 with an explicit tail case.

**Strongest argument against Avoid:** the case rests on year-10-plus margins and a cadence nobody can know, for a company that has met or beaten revenue guidance seven times running, holds 16 booked Neutron flights at rising prices, and faces tight launch supply. The model gives zero probability to the outcome buyers are paying for. Avoid at this price is well supported. The precision of $13.24 is not.

**Would I sign it: yes if** (a) the DCF/exit conflict and Iridium's 22x are fixed or disclosed, (b) the "year behind plan" claim is corrected, (c) the 2027 EBITDA gap with consensus is stated, and (d) the buy price is shown as a range. The convertible debt fault must be fixed before the engine is used on PL, CRSP or ILMN.
