# LUNR: skeptical portfolio manager review, 24 December 2026

**Bottom line.** AVOID survives. The $2.79 buy price and the $3.73 weighted value are less solid than they look. Four large judgments pull in opposite directions and mostly cancel. Corrected for the points below, the base case is about $2.8 to $3.3 a share (memo: $2.67). The weighted value is about $3.8 to $4.0, or about $6 with a small lunar-boom tail. The price is $10.11.

## What I recomputed

- **Base DCF, rebuilt in Python from the driver rows** (orders, price, conversion, costs, capex, working capital, tax losses, ten-year fade): **$2.03**, against $2.03 in the model. Every yearly free cash flow matched to the nearest $1M. For opening working capital I took the model's own Q4 26 change.
- **Base 5-year IRR**: 12.0 x 144.5 EBITDA, plus 177.8 cash, less 225 debt, less 45 other claims, over 294.0M shares = $5.59. That is **-11.1% a year**, matching the model. Exit EBITDA was rebuilt; exit cash, debt and share count were read from the model.
- **Memo sensitivity table**: I re-ran relay at zero, relay price +50%, satellite orders +/-25%, margin +/-2 points, unnamed programme out and in full, and overhead -20%. All reproduce. I did not re-run the "all together" $5.31.
- **Inputs**: Q3 and nine-month cash flow, revenue, G&A, R&D, stock comp, cash, notes, pension (44.9), legal accrual (13.1) and contract liabilities match the XBRL file. Share count, note terms, capped call, backlog and guidance match the filing or release pages I opened, or the dossier. I found no wrong historical input.

All "my run" effects below come from scratch copies of model.xlsx, one change at a time, on the base case unless stated.

## Objections, most serious first

**1. JUDGMENT (too generous). Missile-tracking orders of 28 a year rising to 52 in 2031 and 71 in 2036 have no precedent.**
- The company has won about 72 of these satellites in total: Tranche 1 (16), Tranche 2 (18), Tranche 3 (18), AMDT3 (18), Hartford (2). The first L3Harris award was in 2022, so that is roughly 14 to 18 a year. 2026 (38) was the peak.
- The base needs 522 more over 2027 to 2036. In 2031 it needs 52 in one year, when the whole Tranche 3 tracking layer was 72 satellites split four ways. AMDT3 added 36, split two ways.
- The model calls 28 "a normal year" (`ns_n`). The record does not support that.
- Effect: flat at 28 gives a base of $1.06 (-$1.61). Starting at 18 and reaching 36 gives $0.80 (-$1.87).
- Fix: base 28 rising to about 40 to 44. Put 52 and above in the bull. State the historical average in the memo.
- Evidence: Base row 50; research.md section B; [Tranche 3 awards](https://spaceflightnow.com/2025/12/20/space-development-agency-awards-roughly-3-5-billion-to-4-companies-for-72-missile-tracking-and-warning-satellites/).

**2. ERROR (omission, too harsh). Overhead: the memo leaves out two facts that cut against it.**
- It says underlying overhead "runs at about $43M a quarter". The same arithmetic for Q1 26 gives $21.9M (50.7 less 20.0 deal costs less 8.8 stock comp). Q2 was $41.9M. The nine-month average is $35.6M a quarter, or $142M a year. Q1 misses only the first 12 days of Lanteris.
- On the Q1 call the CFO said "we expect quarterly SG&A to normalize materially as integration activities wind down". Neither the memo nor research.md mentions it.
- The other side: overhead then doubled, and the CFO blamed added headcount. So a high number is defensible. Hiding the evidence is not.
- Effect: $142M in 2027 growing 3.5% a year gives a base of $3.34 (+$0.67) and a weighted value of $4.06.
- Fix: show all three quarters, quote the CFO, and use about $145M to $155M in 2027, or defend $161M.
- Evidence: [Q1 release](https://www.sec.gov/Archives/edgar/data/1844452/000162828026034807/lunr-20260331xexx991.htm); [Q1 call](https://www.fool.com/earnings/call-transcripts/2026/06/02/lunr-q1-2026-earnings-transcript/).

**3. ERROR (reason given is false, too harsh). The relay price does not "earn back its cost".**
- The model says $125 a minute is "set so the constellation earns back its cost", and the base story says "a modest return". It does neither. Revenue less running cost for 2027 to 2033 totals about $257M. Spending to the end of 2028 is about $313M ($335M to 2029), and another $141M follows in 2030 to 2033.
- At NASA's floor of 500,000 minutes, an 11% return over the seven-year life needs about $190 a minute. At one million minutes it needs about $100. Either route gives about $96M to $100M of revenue in 2030, against $64M in the base.
- The volume is a floor. The CEO called 0.5 million "the bottom end" and said navigation and timing revenue comes on top. The model has no such line. A 2024 article quoted "something like a million minutes a year".
- Effect: +$0.9 to +$1.0 (price at $180 gives $3.58; price +50% gives $3.70). But no price is disclosed, so this is a wide range, not a correction. The memo's downside row ($0.67) assumes all the spending continues with no revenue. If the build stops after 2026, base value is $2.08.
- Fix: change the reason, and pair volume and price: 500,000 at about $190, or 1 million at about $100. Show both the "stranded" and "not built" downside.
- Evidence: Base rows 61, 62, 68, 74; [Q2 call](https://www.fool.com/earnings/call-transcripts/2026/08/20/intuitive-machines-lunr-q2-2026-earnings-call-transcript/); [2024 article](https://www.fool.com/investing/2024/09/28/48-billion-nasa-contract-boosts-intuitive-machines).

**4. ERROR. Tax agreement: an amount was disclosed, the direction is wrong, and the trigger that matters is missing.**
- The memo says "No amount is disclosed". The 2024 prospectus estimated $148.2M of payments over 20 years out of $170.4M of savings, and a **$100.4M** lump sum on early termination. Those figures assume a $10.00 share price and are dated. The latest 10-Q gives no figure.
- The memo says leaving it out makes the bull "slightly generous". The covered items are tax basis and imputed interest, not operating losses. The model does not count those savings either, so leaving both out is about neutral.
- A change of control makes the lump sum due at once. The memo itself leans on a "Strategic Review" committee, a break-up and a buyer.
- Effect: none on the weighted value today. In a sale, up to about -$0.41 a share, which comes off the $3.31 to $7.73 sum of the parts.
- Fix: give the dated figures, correct the direction, deduct in any sale case.
- Evidence: [2024 prospectus](https://www.sec.gov/Archives/edgar/data/1844452/000121390024010145/f424b30224_intuitive.htm); [agreement, sections 1.1 and 4.1(b)](https://www.sec.gov/Archives/edgar/data/1844452/000121390023011809/ea173674ex10-1_intuitive.htm).

**5. ERROR. "What the price needs" contradicts the memo's own bull case.**
- The memo says that to earn 11% a year, revenue must reach $7.5B (24% a year). ReverseDCF row 72 says "even the bull falls well short of what the price needs".
- The bull reaches only $3.5B (15% a year), yet is worth $11.48, above the price. It earns 13% a year over ten years.
- The two tools use different margin paths, and the bull leans on a 14.5x exit multiple. The reader is told both.
- Effect: none on value. It overstates how absurd the price is.
- Fix: say "$7.5B at a 10% margin on cash flows alone, or about $3.5B at a 12% margin if buyers still pay 14.5x EBITDA". Delete the row 72 sentence.

**6. JUDGMENT (too harsh). No scenario is above consensus.**
- Bull 2030 is $2.01B of revenue and $233M of EBITDA. Consensus is $2.12B and $267M. The bull is a slightly-below-consensus case, not a real bull. For a frontier stock with 110% volatility the right tail is where much of the value sits.
- The memo's own 5% boom test moves the weighted value from $3.73 to $6.04 (+62%). It is mentioned in one line and left out of the buy price.
- Fix: a fourth case, or a buy range. The verdict does not change; the $2.79 does.

**7. ERROR (omission, too harsh). The CFO said revenue would not fall back.**
- On the Q3 call: "We are probably getting to a new level of revenue going forward versus seeing a decline over time." Neither the memo nor research.md records it.
- The base goes from $279M in Q4 26 to $245M in Q1 27 and stays at $241M to $247M all year. That is 11% below the second-half 2026 pace. The memo calls it "flat".
- New Lanteris and lander orders in the 2027 base are about $930M for the year. Awards were $1.77B in nine months, or about $1.2B without the three-satellite programme.
- Effect: 2027 revenue of $1.10B adds only $0.14 to base value. It matters for the headline and for the "guided below $1.05B" test, not for value.
- Fix: quote the CFO and say the base assumes a step down.
- Evidence: Base row 135; [Q3 call](https://singjupost.com/?p=65204).

**8. JUDGMENT (too harsh). Stock comp of $41M in 2027 carries a one-off forward.**
- 1.52M deal shares at $19.76 (about $30M) are expensed over one year and vest about January 2027. That is roughly $6M to $7.5M of the $10.6M a quarter. What remains unrecognised is $27.2M over 2.8 years, before new grants.
- Effect: 2.3% of sales instead of 4.2% falling to 3.0% gives $2.95 (+$0.28). It also narrows the 2027 EBITDA gap to consensus by about $19M.
- Fix: about $20M to $25M in 2027.
- Evidence: [10-Q stock comp note](https://www.sec.gov/Archives/edgar/data/1844452/000162828026073512/R22.htm).

**9. JUDGMENT (too harsh). Bear and bull odds use different logic.**
- Bull gets 20% because "four things" must go right. The bear needs the unnamed customer to leave, the third lander and first relay satellite to be lost, the NASA engineering contract to lapse, a $74M legal allowance, and weaker satellite orders, all together. It gets 30%.
- The unnamed customer's decision has little to do with a moon landing.
- Effect: 20% bear and 60% base gives $3.96 (+$0.23).
- Fix: 20% to 25%, or a milder bear at 30%.

**10. JUDGMENT (too generous). The base sells shares above its own value.**
- It issues stock at $8.09, $7.08 and $6.07 in 2028 to 2030. The model's own path, working back from $5.59 in 2031 at 11%, implies about $4.10 to $5.00. The input note says the path "follows the scenario's own prices".
- Effect: -$0.13 on base value (319M shares in 2031, not 294M).
- Fix: use $4.1, $4.5 and $5.0.

**11. JUDGMENT. The valuation spread is hidden.**
- The cash flow model implies 5.2x EBITDA at the end of 2036. The same workbook uses 10.5x for the year-ten exit. That exit, discounted, is worth **$4.60** and is not shown in the memo.
- York, the closest peer and heavily loss-making, trades at 1.13x sales. On that multiple this company is worth about $4.40 a share, more than the $3.73 weighted value.
- Fix: show base as "$2.0 / $3.3 / $4.6" and say the range of $3 to $6 matters more than $2.79.

**12. PRESENTATION. The $587M customer is described too harshly in words and handled well in numbers.**
- "May not be real yet" omits that the Q2 release says "Signed $600+ million contract". The same release confirms a $45.0M authority to proceed and an "estimated" total value. Both belong in the memo.
- The value effect checks out: cancelled $2.51, in full $2.72.

**13. PRESENTATION. "The price is roughly what the company is worth if consensus comes true" is a little low.** Lifting bull satellite orders 12% gives 2030 revenue of $2.08B and EBITDA of $253M, still just under consensus, and a value of $12.37. Say "$12 to $13, about 20% to 30% above the price".

## Tested and accepted

- **$11 a satellite body.** Q1 awards were $428.9M, of which $180.4M was a lander, so Tranche 3 cannot exceed about $13.8M each. Defence backlog of $467M over about 40 to 45 unbuilt bodies gives $10M to $12M. At $9M base value is $1.93; at $14M it is $3.78.
- **Convertible notes.** Face, coupon, price, capped call and 2030 maturity match the 10-Q. Debt treatment is right, and the bull's 2030 price sits under the $20.98 cap. The base needs a $250M refinancing at about 2.5x EBITDA, which is plausible. The bear assumes $200M at 11.5% on $1M of EBITDA, which is not, but equity is near zero there anyway.
- **One-time $19M gain, $9.5M reserve, 40% to 45% conversion.** All on the Q3 call.

## What I could not check

SEC refused direct downloads, so I read filings through a fetch tool that summarises and sometimes cuts long pages. The first two digest amounts in the backlog bridge ($586.8M and $226.8M) are still unverified in a filing. No source gives a relay price or a satellite body price.

## Verdict

**Strongest argument against AVOID.** The company won $1.77B of work in nine months, its CFO says revenue is at a new level, and a case slightly below consensus is already worth more than the price. If overhead normalises as he said, most of the bear argument goes. My answer: overhead at $142M, relay at $180 and lower stock comp, with satellite orders kept to 28 rising to 44, still give only $3.25 for the base. Without that cut to satellite orders, the three upgrades give $4.44. Neither gets near $10.11.

**Would I sign it: yes if** (a) objections 2, 3, 4, 5 and 7 are corrected, (b) the satellite order path is cut or defended against the record, and (c) the buy price is shown as a range of about $3 to $4.50, not $2.79.
