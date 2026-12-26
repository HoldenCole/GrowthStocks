# Myomo (MYO): skeptic review, 26 December 2026

## Part 1. Blind valuation (written before opening the model, memo, multiple_decision.md, rough_sum, spot_check or any results file)

Read first: `research.md`, the fact tables, SEC company facts (curl), filing pages R2, R36, R44 and the loan 8-K (WebFetch), and the full text of nine call and conference pages. The research file and `facts.csv` themselves state the peers' ratios and the 1.63 middle, so I was blind to the model and its values, but not to the peers.

**Funnel, my reading.** Counting people added times a fixed conversion gives $43M to $49M for 2027. I think that is a little too low, because the mix is changing. Sales by source: referrals $2.0M, $2.7M, $3.3M in the last three quarters (20%, 23%, 27% of sales); abroad about $2.1M a quarter and growing 30% to 40% (company); US clinics about $1.0M; advertising-led sales flat at $5.2M to $5.6M. Advertising-led sales falling 15% after the weak September quarter, with referrals averaging $4.2M a quarter, gives about $50M.

| Case | Odds | 2027 sales | 2031 sales | Growth in 2031, 2032 | Gross margin | Operating margin 2031 | Shares 2031 | EV/sales | Price end 2031 | Today at 13% |
|---|---|---|---|---|---|---|---|---|---|---|
| Bear | 50% | $44M | $48M | 3%, 3% | 68% | loss | 125M | 1.2 | $0.42 | $0.23 |
| Base | 32% | $50M | $74M | 9%, 8% | 72% | 5.5% | 70M | 2.7 | $2.94 | $1.60 |
| Bull | 18% | $54M | $110M | 16%, 14% | 73% | 14% | 66M | 3.1 | $5.54 | $3.01 |

**Weighted: $1.17.** Base sales 1.6 times 2026, matching the middle of past device companies growing 15% to 25% (1.55). Bear: the lender forces a raise near $0.50 and one more later.

**Multiple, and why.** Billing insurers for a device sold one patient at a time is a fact about this company that growth and margin do not show. Five sourced companies of that kind sold at a middle of 1.63 over 30 readings. By the guide's exception: square root of (1.63 times the formula). Same cases, other multiples: industry-ratio rule $1.57; named peers alone (1.63, bull 2.3) $0.80. **Evidence favors the low end**: 14 device companies growing 10% to 35% sell at a middle of 2.0, the nine under $150M at 1.5, and Myomo itself at 0.85 to 0.95.

**Start buying now: $0.88 to $1.73, middle $1.17.** Word at $0.84: at or just under the bottom of the range, so Start buying or Buy more by the rule. On named peers alone the middle is $0.80, still a Start buying.

**After the Q4 report (early March 2027).** Dividing line: 2027 sales forecast with a middle of $50M or more and at least 700 people added in Q4.
- Strong (45%): odds 40/38/22, middle about $1.36, range about $1.02 to $2.00.
- Weak (55%): odds 60/28/12, middle about $0.95, range about $0.71 to $1.40.

## Part 2. After opening the rest

Tests were run on a copy of the project's own rerun code (scratchpad `myo_skeptic`). It reproduced the published $0.78 and $0.67 to $0.89.

| | Bear | Base | Bull | Weighted | Start buying | Word |
|---|---|---|---|---|---|---|
| Mine, blind | 0.23 | 1.60 | 3.01 | 1.17 | 0.88 to 1.73 | Buy more (just under the range) |
| Model as published | 0.07 | 0.51 | 2.95 | 0.78 | 0.67 to 0.89 | Start buying |
| Model, guide's root | 0.10 | 0.92 | 3.82 | 1.09 | 0.98 to 1.31 | Buy more |
| Model, old claims at their record (item 2) | 0.07 | 0.62 | 3.06 | 0.84 | 0.72 to 0.96 | Start buying |
| Both | 0.11 | 1.05 | 3.94 | 1.16 | 1.04 to 1.38 | Buy more |
| Old claims fixed, base at 0.33 of the formula, bull at 2.7 times sales | 0.07 | 0.62 | 3.49 | 0.92 | 0.80 to 1.07 | Start buying |

My base differs from the model mostly in the multiple (2.7 against 1.4), then 2027 sales (50 against 46), then shares (70M against 94M).

### Objections, most serious first

1. **ERROR against the guide, value too low. The sale multiple.** Rule 3 allows the industry ratio or one exception, and the exception is the square root. Taking the whole discount (0.33 of the formula) is neither. The researcher followed the guide; the modeler did not. Effect: 0.78 becomes 1.09, and Start buying becomes Buy more.
   - *Was a value seen first?* Yes. `multiple_decision.md` is timed 09:37, the rough sum 09:41, the new rule 09:49. The rough sum already showed 1.59 with the root and 0.86 at 0.26 of the formula. The spot check and memo admit this. The pass mark ("under 0.5 in four of five years") was nearly certain to be met, since EV/sales near 1.6 and formula values near 5 were in the files. So it is not a real test.
   - *What the test shows.* It compares each year with itself in 2021 to 2024, one falling market for small device shares. It does not ask whether today's gap is there five years later. The project's own study does: groups at 0.63 stood at 0.83 five years on (`multiples.md`, section 8; three groups only).
   - *Peers left out.* iRhythm bills Medicare itself ([10-K for 2022](https://www.sec.gov/Archives/edgar/data/1388658/000138865823000007/irtc-20221231.htm), search extract) and sells at [5.04 times sales, 7.88 a year-end before](https://stockanalysis.com/stocks/irtc/financials/ratios/). Novocure is a Medicare supplier ([billing rights halted and restored](https://www.novocure.com/novocure-reports-fourth-quarter-and-full-year-2025-financial-results-and-provides-company-update), search extract) and sells at [1.78, before that 1.85 and 4.86](https://stockanalysis.com/stocks/nvcr/financials/ratios/). My rough ratios to the formula: iRhythm 0.9 to 1.5, Novocure 0.4 to 1.1. Going the other way, Orthofix is at 0.51 and Quipt at 1.00. So billing insurers does not by itself bring a 0.33 ratio. Slow growth and trouble do.
   - *By the evidence.* For the base case (9% growth, 1.5% margin) 1.4 is closer to real prices than 2.6: Tactile gets 1.7 with a 9% margin. **For the bull (17% growth, 17% margin) 2.1 is too low:** Electromed gets 2.5 with slower growth, BrainsWay 5.6 with like margins. At 2.7 for the bull alone, add about $0.08.
   - *Fix:* publish the guide's root as the main value, show the peers' own price as the guide's test, and say in the first paragraph that the word differs.

2. **ERROR, too low by about $0.06 (0.07 with the root). Old claims paid late.** The model takes $0.69M out of third-quarter direct sales as a one-off, then adds back only $0.5M a year in base and $0.2M in bear. The [10-Q](https://www.sec.gov/Archives/edgar/data/1369290/000119312526453623/myo-20260930.htm) says **$1.35M in nine months of 2026 and $1.25M in nine months of 2025**. It comes every year with no cost beside it. I used 1.0 / 1.5 / 1.7. Range becomes 0.72 to 0.96.

3. **MISSING FACT, value too high if the bull is wrong. Elevance's own policy says no.** Myomo's main payer contract is with Elevance (Anthem plans). Anthem's policy OR-PR.00005 on this kind of brace, reviewed 13 August 2026 and published 1 October 2026, calls it ["investigational and not medically necessary for all indications"](https://www.anthem.com/medpolicies/abcny/active/mp_pw_c174286.html) and lists L8701 and L8702. Research and memo do not mention it. The contract gives a price and case-by-case review, not coverage. The bull needs private plans to say yes 13% more often by 2031. With no gain there the bull is $1.87, the weighted value **$0.56** and the range **$0.50 to $0.66** (with the root 0.87, 0.77 to 1.06). A fact the other way is also missing: Commonwealth Care Alliance covers it by a [written guideline](https://www.commonwealthcarealliance.org/ma/wp-content/uploads/2026/01/MyoPro-Upper-Limb-Compensatory-Device-MNG-126.pdf) (22 January 2026, prior approval always needed).

4. **JUDGMENT, too low. Base sales of $45.9M in 2027 are flat after a year up about 13%.** By source I get about $50M (Part 1). At $51.1M the project's own run gives base 1.70, value 1.13, Buy more. But the funnel is a real warning, so I would use $47M to $48M, not the consensus. With 12% more referred people (about 180 a quarter) and item 2: value 0.94.
   - *Inconsistent:* base sales are $45.9M, yet the event gives base a 45% chance of a forecast of $50M or more. Lower the chance or raise the sales. After a good report the base case is not raised either.

5. **ERROR in the memo, no effect on value. "Equity falls below zero in the first quarter of 2027 in all three cases, even the bull."** The model leaves out the liability for the lender's warrant and right to take shares: $3.08M on 30 September, when the share was $1.56 (note R44). At $0.84 it falls by roughly $1.5M (my option sum), and equity rises by as much in the fourth quarter. The bull's -1.4 becomes about zero. Equity still fails the $6M test in every case.

6. **ERROR of wording. The exchange rule is not only "an older text".** A company notice of [26 June 2026](https://finviz.com/news/364424/) (Matinas) states the current test: $4.0M after losses in three of four years. Another part covers five years; a search extract gives $6.0M. Matinas's plan was accepted to October 2027. So Myomo is likely to get about 18 months, not a quick removal. I did not find the current $50M exception stated in 2026.

7. **ERROR in research. Private plans' first approvals.** It says the May 2025 call gave about 30% and "I could not square the two". [The call](https://stockanalysis.com/stocks/myo/transcripts/325974-q1-2025/) says it "used to be" about 30% and is now "less than half of that". That agrees with 15%.

8. **ERROR of wording, too harsh. Germany.** "Only about 35% of German users go on after a six-month trial." In the [same talk](https://stockanalysis.com/stocks/myo/transcripts/349198-investor-day-2025/) 35% of approvals skip the trial and get their own device at once. So about 58% end with one (35% + 65% x 35%). The company says some insurers refuse and some users no longer need it.

9. **PRESENTATION. "Of 27 claims checked, 21 were paid"** is from the [August 2025 call](https://stockanalysis.com/stocks/myo/transcripts/343613-q2-2025/), 16 months old. The memo gives no date and the model cites the 10-K. Research cites nothing. I found no newer count.

10. **ERROR in research. "Ten times better" is misread.** The second-quarter and September 2026 talks tie ten times to leads that become people added, not to people added who become sales. (The November call does say sales, loosely.) The model's 45% against 14% is a fair reading.

11. **JUDGMENT. No case meets the company's own cash forecast.** It expects under $0.5M used in the fourth quarter. The model has 2.0 / 1.3 / 0.6. Bear sales of $11.0M that quarter sit below the $11.85M low end of a forecast given on 9 November. Too harsh; about $0.01 to $0.02.

12. **JUDGMENT, guide departure, too low by up to $0.12.** The guide's fair value counts the big idea at its odds (4%: value 0.90, range 0.76 to 1.01). The memo leaves it out and says so. INTEG did the same. I would leave it out too, but it should be called a departure.

13. **JUDGMENT. The bear is harsh on three counts at once:** half multiple, 25% lender odds, shares at 4.0 times. It ends at 0.15 of today's price against 0.31 in the record. Raising it to the record adds $0.04. Leave it: the loan is a sourced fact.

### Checked and found sound
- Sales, costs, cash, debt, equity, orders, backlog and people added tie to the filings and calls.
- Shares: 40.10M + 3.76M + 1.77M = 45.6M. The 10-Q's average count of 43.57M supports the prepaid warrants. New shares are counted once and sold on the market path less 25%. No reverse split is needed for value.
- Loan: 2.08M due within twelve months of 30 September is four payments of 0.52M, so June 2027 is right.
- Zynex's shares were cancelled on 26 March 2026. The Ohio trial is described fairly: it tested recovery, not help while worn.
- **Changes after the first run:** both are repairs. The bear's cost cuts moved a cent. The bull's cost rise (28% margin to 20%) lowered the value and is written down. No sign of tuning to a word. The multiple was chosen before the run, but not blind.
- **Odds:** the count supports 45/30/25. The 5-point shift counts the loan and equity a second time, since the bear already holds them. Without it 0.92. I keep 50/30/20 because of the Anthem policy.
- **Costs:** a 1.5% operating margin on $70M is low but fair beside Tactile's 9% on $356M.
- **INTEG and ONWD:** both use the formula with the industry ratio and a 12% rate. INTEG noted tiny peers under 1 times sales and still kept the guide's rule. Myomo alone takes the full discount. The three should follow one rule.
- **Fall since August:** research's account holds. I found no cause for 16 and 17 November either. A search extract mentions one downgrade in the month to 20 November; the ratings page shows none.

### Not checked
The full 10-K's claim figures, paid Medicare claims, the exchange's own rule book, the lender's budget, and the 13G/A page. iRhythm's and Novocure's billing rest on search extracts.

### My final view
**Word: Start buying, very small, low confidence.** On the evidence: value about $0.92, start buying **$0.80 to $1.07**. After a good report $1.56 to $2.08, after a weak one $0.39 to $0.52 (money of 8 March 2027). I put good at 40%.
**By the guide as written: Buy more**, value $1.16, start buying $1.04 to $1.38; good $1.92 to $2.56, weak $0.54 to $0.75.

**Would I sign it: yes, if** the multiple follows the guide with the peers' test beside it, the late claims are put right, and Anthem's policy is in the memo. Strongest argument against buying at all: about three quarters of the value is the bull, the bull needs private plans to open, and the largest contracted plan wrote in August that the brace is unproven.
