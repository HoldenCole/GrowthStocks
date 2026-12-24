# LPTH: skeptic review, 2026-12-24 (prices are 2026-12-23 closes)

Reviewed: memo_filled.md, model.xlsx (values and formulas), research.md, facts.csv, XBRL facts. The engine code was not reviewed. "W" is the weighted value per share ($4.44 as built). Every "effect" figure marked (run) comes from rebuilding a scratch copy of the model with only that input changed. Others are my arithmetic.

## Recompute (done once, from the Base sheet lines)
| | Mine | Model |
|---|---|---|
| Base DCF per share | $3.10 | $3.11 |
| Base year-5 price (15.0 x 38.97 EBITDA + 139.19 cash - 1.33 debt + 2.5 other, over 81.05M shares) | $8.94 | $8.94 |
| Base 5-year IRR (5.52 years from $7.00) | 4.5% | 4.5% |

The DCF gap (0.2%) comes from my simpler linear growth fade. I took the forecast EBIT, tax, D&A, capex and working capital lines as given; this checks the valuation arithmetic, not the forecast.

## Inputs traced
All match the filing data: price 7.00; Class A shares 70,088,026; cash 82,934,165; inventory 31,486,533; Q1 FY27 revenue 20,762,654 and gross margin 41.4%; capex 2,525,423; operating cash flow -8,326,292; six straight operating losses FY21 to FY26 (XBRL); backlog 132.9 with 110.8 due in 12 months (release); top customers 24% / 7% / 6% (10-K R28); border order 9.8 for summer 2027; drone-defence order 19.9 for FY28; camera order 11.0.
Pages opened today: FY26 10-K, 10-K R28, Q1 FY27 10-Q, Q1 release, Series G certificate, Q1 call transcript (secondary), Army Recognition, two finviz releases, the July PR Newswire release. The fetch tool returns extracts, not full pages. The September 2025 orders, the February 2026 deck and the August 2026 deck were not reopened.

## Objections, most serious first

**1. ERROR. The exit multiple is applied to the wrong profit.** Inputs `exit_eb5` (15.0x base, 18.5x bull) is anchored on Teledyne and Leonardo DRS "near 19x" and L3Harris 14x. Those are StockAnalysis multiples, where EBITDA = EBIT + D&A, so stock pay is already deducted (DRS: 422 + 101 = 523; TDY: 1,315 + 342 = about 1,660). The model multiplies EBITDA *before* stock pay (Base!D256 uses row 142; 39.0 against 30.7 after stock pay in FY32). Share-count growth covers dilution up to FY32 but not after it, and the multiple capitalises what comes after. The Comps tab itself puts LightPath on an after-stock-pay basis.
Effect (run, multiples scaled to after-stock-pay EBITDA): base 4.01 to 3.59, bull 11.79 to 10.96, W 4.44 to 4.08, buy price 3.33 to 3.06. The base gap between exit and DCF falls from 1.6x to 1.3x, so this explains about half of the disagreement the memo puts down to rich defence multiples.
Fix: use row 141, or cut the multiples to about 12x and 16x and say why.

**2. ERROR. The camera customer's order pace is contradicted by the model's own opening backlog.** The `tc_book` reason says "about 28 a year" and the memo says the base customer "keeps ordering at about the recent pace". The 10-K says the FY26 backlog increase "includes approximately $58.0 million in orders" from this customer, and another 11.0 followed on 15 July 2026. That is about 69 in roughly 13 months, for delivery over calendar 2026 and 2027, or about 35 a year of deliveries. The base has 0 new orders for the rest of FY27 and 25 in FY28.
Effect (run): 15 in FY27 then 35 a year and growing: base 4.29, W 4.57. At 55 a year: base 4.92, W 4.85.
Fix: rebase to about 35 a year, or keep 25 and say openly that it is below the recent pace.

**3. JUDGMENT, too harsh. No case delivers on time, not even the bull.** FY27 revenue is 83 / 92 / 103 in bear / base / bull. All three are below consensus (104.7) and below the CFO's "similar if not more" growth (about 106 in dollars). The memo does not say so. Orders for the camera customer in hand (64) are all due by December 2027, yet the base still has 24% of them (15.2) unshipped in June 2028. Group check: the base books 100.6 of total revenue in the 12 months to September 2027 against 110.8 of backlog due (0.91x). At December 2025 about 68.5 was scheduled for calendar 2026 (70% of 97.8, company deck via facts.csv), and nine months alone produced 61.1, so the full year is heading for about 83 (1.2x).
Effect (run): camera backlog on time gives FY27 revenue of 107 and moves base value by about $0.00. The argument with consensus over FY27 is about timing and is worth almost nothing.
Fix: give the bull on-time delivery. Say in the memo that the real disagreement is long-run margin, discount rate and multiple, not FY27 revenue.

**4. PRESENTATION. Management's strongest contrary statement is missing.** On the Q1 call the CEO said they feel "very confident in our ability to deliver on the $110 million backlog" (secondary transcript). The memo quotes the CFO on growth but not this, while its base case assumes the opposite. It also omits that about 31% growth excluding Amorphous Materials in Q1 FY27 (research.md, section E) was faster than the 25% it quotes for FY26, and that the inventory build was raw material (9.5 to 17.4) and work in process (8.0 to 13.3), not finished goods (2.9 to 3.3). That supports the "parts ahead of deliveries" reading.
Fix: add all three to "Why the market may be right".

**5. ERROR. The $50M raise also needs a shareholder vote.** The memo says only the $100M sale at $4 "needs more shares than the charter leaves free". The Stress tab gives 14.7M new shares for the $50M sale (D24) against 12.1M free (B30). Both fail.
Effect on value: none, but the financing flexibility is overstated at a weak price.
Fix: "Either sale at that price would need a vote."

**6. ERROR. The pre-mortem does not match the bear sheet.** The memo says "The main customer took its last cameras in December 2027". The bear still has 22.0 of that customer's backlog at June 2028, ships 16.0 in FY29 and about 6 a year for good. The bear text elsewhere ("brings in a second supplier") does match.
Effect (run): a real stop takes bear from 0.79 to 0.68, W down 0.04.
Fix: change the story, or make the bear a true stop.

**7. JUDGMENT, too harsh in total. Risk is charged several times.** 35% bear weight, 11.5% discount rate, 25% margin of safety and a 15% return hurdle all sit on the same one-customer risk. The $3.33 buy price is about 2.2x trailing sales, against a peer median of 5.3x, for a company with 1.7 years of sales in backlog.
Effect (run): 10% discount rate gives W 5.06; 25/50/25 odds give 5.15.
Fix: keep the rule, but tell the reader that $3.33 is a no-regret price and not a fair value, which is nearer $4 to $5.

**8. JUDGMENT, too harsh. Base operating costs never scale.** R&D plus SG&A is still 32% of revenue at $206M of sales in FY32, and 29% in FY37. That is why a 42% gross margin yields only a 10% operating margin. The memo states margins but never this ratio.
Effect (run): SG&A 15% lower from FY29 gives base 4.51, W 4.67.
Fix: show the ratio and defend it, or trim it.

**9. ERROR. "The Army is asking each alternate supplier for 1,100."** The cited article gives a manufacturing requirement of at least 11,000 missiles over ten years and does not say whether that is per supplier or in total. It also describes the *third supplier's* solicitation, not Lockheed's volume.
Effect: small (NGSRI is 6 of revenue in FY32).
Fix: "The solicitation asks for capacity of about 1,100 a year; Lockheed's own volume is not disclosed."

**10. PRESENTATION. The consensus profit comparison flatters the base.** Guidance row 10 sets base FY28 EBITDA before stock pay (19.8) against consensus 17.2 and shows the base 15% ahead. FMP's FY28 EBIT is 10.9 against the base's 5.1. That points to an EBITDA after stock pay, where the base has 12.6, or 27% below. Net income looks close (6.5 against 8.3) mainly because of 2.2 of interest income and almost no tax.
Fix: compare EBIT, and state that the base is about half of consensus.

**11. JUDGMENT, slightly too generous. The preferred stock keeps growing.** The certificate defines the liquidation preference as stated value plus accrued and unpaid dividends, divided by $2.15. The memo treats this as "up to 0.4M" more shares. At 6.5% compounding it is up to about 1.8M more by June 2032 (4.85M against 3.02M), unless accrual stops earlier under the certificate's price test. The proxy and past conversions used stated value only, so this is open.
Effect: up to about -2% on year-5 prices.
Fix: say the gap grows, and ask the company.

**12. PRESENTATION. "About $58M of orders in the June backlog" is firmer than the filing.** The 10-K calls it orders included in the increase. If some had shipped by June, less was left. The 64 opening balance also rests on a 5 shipment guess.
Effect (run): opening balance of 50 gives W 4.40. Not decision-relevant.
Fix: say "up to".

**13. PRESENTATION. The 7% weighted return is the kinder of two measures.** Valuation!E32 shows the probability-weighted average of the scenario returns at about 0% a year. 7% is the return on the average price, which the bull case dominates. The memo gives only the 7%.
Fix: show both. It makes the case for Avoid stronger.

**14. PRESENTATION. Peer multiples point to about today's price.** Comps gives $6.42 on sales and $7.93 on gross profit. The memo shows the multiples but not these values, while showing a sum of the parts at $3.30 to $6.70 that uses lower multiples picked by hand.
Fix: print both values. This is the best evidence against the memo.

**15. PRESENTATION. China cash is an open item with a known ceiling.** The 10-Q says about 6% of cash (about $5.0M) sat in China and Latvia together at 30 September, and the China unit left on 30 October. The memo lists the issue without a size. The most it can be worth is $0.07 a share.
Fix: add the number.

## What would flip the verdict
No single reasonable change does. At the case values as built, with base held at 45%, the bull needs about 43% and the bear only 12% for W to reach $7.00. Stacking every upward fix I would entertain (35 a year of camera orders, lower SG&A, bear exit at 1.5x sales, 10% discount rate, 25/45/30 odds) and ignoring objection 1 gives W of $6.73 (run). My own preferred corrections (1, 2 and bear exit at 1.5x sales) give W of $4.24 (run).

## Verdict: Avoid or Watch
**I would sign Avoid.** The wording of the rule lets both labels apply: the price is 2.1x the buy price and there are dated events, which fits Watch. Avoid fits better for three reasons.
1. The odds are not paid for: about 7% a year on the average price, about 0% on the average return, with a 35% chance of losing about three quarters.
2. It survives my corrections in both directions ($4.24 on my numbers, $6.73 with everything stacked upward).
3. The catalyst file says that even after the best event, a $40M repeat camera order, value would be $6 to $7. A Watch needs an event that could make today's price a buy. None listed does.

Avoid means do not own it here. It does not mean short it: short interest is 17% of shares, the stock moves about 7% a day, and it trades in line with its group.

**Strongest argument against Avoid:** the backlog is firm and funded, on-time delivery alone lands FY27 near $107M, management says it is confident of doing that, and peers on sales and gross profit value the stock at $6.42 to $7.93. If the February and May quarters show $25M and $28M, the shares will probably be higher long before my model agrees.

**Would I sign it: yes, as Avoid, if** objections 1, 2, 5, 6 and 9 are corrected and the memo adds the CEO statement (4) and says that no case has on-time delivery (3). Keep the February results and the camera reorder as dated review points.
