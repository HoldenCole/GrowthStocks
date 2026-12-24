# BWXT: skeptical PM review, 24 December 2026

Reviewed: `data/processed/memo_filled.md`, `model.xlsx` (values and formulas), `data/research.md`. Per-share effects are on base unless stated, holding everything else fixed.

**Independent recompute (own script, rebuilt from the Inputs drivers, annual periods).** Base DCF **$87.4** (model $87.5). Base 5-year return **8.98%** (model 8.98%). Bear 23.3 / Bull 173.3 DCF, against 23.4 / 173.5. Not rebuilt: the FY31 cash, debt and share count used in the exit price, which I took from the workbook.

**Direction of error.** The DCF leg is on the harsh side (9% rate) and the exit leg is generous (SBC basis, JV profit at 16x, 28x earnings). They largely cancel. With my changes together (8.5% rate, items 1, 3, 6 and 7) the weighted value is about $113, against $110.7. The verdict holds. The $83 buy price and the "12% growth" headline do not.

| Test (bear / base / bull, weighted) | Values | Weighted |
|---|---|---|
| As built | 28.8 / 112.4 / 208.3 | 110.7 |
| Discount rate 8.5% | 30.7 / 118.9 / 222.0 | 117.5 |
| Discount rate 8.0% | 32.9 / 126.4 / 238.3 | 125.4 |
| Discount rate 7.0% | 38.5 / 146.2 / 283.1 | 146.6 |
| Exit on EBITDA after stock comp (item 1) | 27.3 / 108.7 / 202.6 | 107.1 |
| JV profit at 9x in the exit (item 3) | 28.6 / 109.3 / 202.8 | 107.8 |
| Bear exit 12x (item 7) | 34.1 / 112.4 / 208.3 | 112.0 |
| 8.5% rate, items 1, 3, 6, 7 | 34.6 / 113.4 / 211.9 | 113.4 |
| 8.0% rate, items 1, 3, 6, 7 | 36.9 / 120.8 / 227.9 | 121.2 |

## Objections, most serious first

**1. ERROR: the exit multiple is applied to the wrong EBITDA (too generous).** `Base!D321` multiplies 16.0x by row 203, EBITDA *before* stock comp ($1,171M). The peer multiples that justify 16x (`Comps`, StockAnalysis) are operating income plus D&A, so *after* stock comp: Curtiss-Wright 745.9 + 116.7 = 862.5. The FY31 figure on that basis is $1,109M.
Effect: base -$3.7, weighted -$3.6. Year-10 return is overstated the same way. The setting is shared (`exit_metric` = 1), so other EBITDA-valued tickers need the same check.
Fix: point the exit at row 202, or use multiples quoted before stock comp.

**2. JUDGMENT: "the price needs about 12% growth a year for ten years" is the harshest of several readings and is stated as fact.** It uses only the DCF leg at 9%, which values year 10 at 8.9x EBITDA, while the model's own year-10 exit uses 14x. My replica of the reverse DCF gives 12.3% at 9%, 9.6% at 8%, 8.2% at 7.5% and 6.8% at 7%. On the model's 14x year-10 exit, a 9% return needs revenue of about $8.8B, or 8.8% a year from FY26, against 6.7% in base.
A fairer statement: at $141 a buyer of my base case earns about 7% a year (DCF equals the price at a 7.0% rate; the 10-year return is 7.1%).
Effect: none on value. It is point 3 of the case and the scorecard's valuation reason.
Fix: lead with the 7% implied return and give growth as a range of 9% to 12%.

**3. JUDGMENT: joint venture profit is capitalised at 16x (too generous).** FY31 EBITDA includes $118M of site-management JV income. The memo itself says these contracts are re-bid; `Inputs` says five-year terms with options. That is a government-services stream, not a sole-source reactor stream.
Effect: at 9x (my number), base -$3.1, weighted -$2.9.
Fix: value it separately in the exit and in SumOfParts.

**4. JUDGMENT: the discount rate is at the harsh end, and the memo's own evidence argues for less.** Stated support: Treasury 5.03% "plus about 4 points", beta 0.75, BBB, no second supplier. With a 4.5% equity premium (my assumption), that beta gives a cost of equity of 8.4%, and roughly 8.1% after about 10% debt. At a beta of 1.0 it is about 9.1%. The memo cites beta as support, then uses a rate that needs a beta near 1.
I would use 8.5%: beta 0.75 sits badly with 47% volatility and a 54% drawdown.
Effect: weighted +$6.8 at 8.5%, +$14.7 at 8.0%. It takes about 7.2% to reach the price.
Fix: 8.5%, or show 8% beside 9% in the top table.

**5. JUDGMENT: the $83 buy price is not credible for the most mature company in the project (too harsh).** At $83 the weighted 5-year return is about 20% a year and the base about 21%, at 17.5x 2026 earnings and 13.1x EBITDA. The low close in the November sell-off was $108.54. The uniform 25% margin sits on top of a bear case that is already -80%. The model's own 15% return hurdle gives $101 (about $104 with dividends, item 9).
Fix: keep the uniform rule in the workbook if the project needs it, but tell the reader that $83 implies 20% a year and that $95 to $105 is where I would start buying.

**6. ERROR (small, too harsh): the 0% convertible is deducted at face.** $1,250M due November 2030 with no coupon is worth about $1.0B at 5.75%. The 10-Q fair value was $1,092M. The PostQuarter tab admits "slightly harsh"; the memo does not. The exit leg is right, because it repays the notes in 2030.
Effect: DCF about +$2.7, base +$1.3, weighted +$1.3.
Fix: deduct present value in the DCF bridge.

**7. JUDGMENT: the bear value of $29 is too low, though not by enough to matter.** It is about 6x 2026 earnings and 5.9x 2026 EBITDA for a sole-source supplier. Terminal margin is 9.5%, below the bear's own FY36 margin (10.5%) and below every year since the 2015 spin-off (lowest 12.6%, 2025). The 9.5x exit is below the February 2022 trough, about 12x trailing EBITDA at $42.78.
Effect: exit at 12x gives bear $34 and weighted +$1.3; terminal margin at 12% gives bear $31. The operating path does most of the damage, so a milder bear is a different story, not a parameter tweak.
Fix: set terminal margin at 10.5% to 12% and the exit at 11x to 12x, or say that this is a stacked worst case and lower its odds.

**8. JUDGMENT: the memo does not say what the stock is worth if management simply hits its plan.** The base case is a miss: 2030 EBITDA $996M against $1,100M to $1,200M, revenue $5.2B against $5.5B to $6.0B. The bull is a beat ($1.34B EBITDA, $6.3B revenue). Interpolating at the plan midpoint gives roughly **$155 to $163** a share, above the price. The whole call therefore rests on "they will miss", after two years of meeting or beating guidance.
Fix: add one line with the plan value, and defend the miss with item 10.

**9. ERROR (small): weighted returns leave out dividends.** `Valuation!E29` and `E31` use price only. The three case returns include dividends (`Base!D324`). With about $5.9 of dividends the weighted 5-year return is 8.3%, not 7.7%, and the 10-year is about 7.3%, not 6.8%. `Valuation!B37` has the same gap ($104, not $101). Rounded, the memo still reads 8% and 7%. Every dividend payer in the project is affected.
Fix: add the dividend term.

**10. PRESENTATION: the strongest facts for a miss are in the research but not the memo.**
- Two 2026 segment guides were cut: Government growth from low-to-mid teens to high single digits, Commercial margin from about 14% to 13% (research.md section C). The memo says only that guidance was raised twice.
- The FY25 "beat" includes Kinectrics, which was not in the first guide (research.md section C).
- The 2030 target is not purely organic. CFO: "We did include M&A as part of additional growth opportunity set", though "we are not beholden to M&A". Just over half the growth is "predictable core" ([Investor Day transcript](https://stockanalysis.com/stocks/bwxt/transcripts/742527-investor-day-2026/), secondary). The memo compares its no-purchase base with that target without saying so.
- Canada's Competition Bureau widened its Kinectrics probe in November 2025; outcome not found.
Fix: add all four.

**11. PRESENTATION: the medical sale can be narrowed; $600M cash is the right treatment.**
- A press summary of Fitch's September report says Fitch assumed "approximately $600 million of proceeds from the medical business divestiture" ([securities.io](https://www.securities.io/bwx-technologies-secures-inaugural-bbb-rating-from-fitch/), secondary; I did not see Fitch's own text).
- The [10-Q](https://www.sec.gov/Archives/edgar/data/1486957/000148695726000051/R11.htm) expects no "significant gain or loss" on net assets of $654.6M. Cash of $600M plus a $150M stake gives a gain of about $75M after costs. $750M cash plus a stake worth about $188M on top gives about $260M.
- The [Q2 call](https://www.webull.com/news/15381645396173824) says "$750 million of consideration" plus "shared economics", with a 20% stake kept. It gives no cash figure.
So the evidence favours $750M including the kept stake. It is strong, but not company confirmation. All-cash upside is +$1.6 a share. Conversely, the model gives no value to the $50M contingent piece (at most about $0.5).
Fix: cite this in the memo and downgrade the item from "could not verify" to "supported, not confirmed".

**12. PRESENTATION: BWXT looks cheaper than its peers on an unlike basis.** 22.2x uses company-adjusted EBITDA ($627M, one-offs excluded). Peers are on reported EBITDA. Reported operating income plus D&A for BWXT is about $568M over twelve months ($564M after the medical and PCG adjustments), or about **24.7x**. So it trades above Curtiss-Wright (22.3x), which has a 20% operating margin.
Also, medical EBITDA is 25 in SumOfParts and about 19 in Comps.
Fix: show both bases and use one medical figure.

**13. JUDGMENT: the 16x exit is rich for a capital-heavy business.** It equals 28x FY31 earnings, 20.7x EBIT and a 3.0% free cash flow yield, for growth of about 5% after 2031. General Dynamics and Lockheed trade at 18x EBIT and 22x earnings. At 9% the model's own cash flows support 9.8x in FY31; at 8%, 11.8x. The $88 to $137 gap is mostly this, not only "defence buyers accept a lower return".
Effect: each turn is about $8.6 on the exit leg, $4.3 on base.
Fix: 14.5x to 15x with an 8.5% rate. The two legs then converge and the base barely moves.

**14. JUDGMENT: the naval driver is a relabelled total, and slightly conservative.** Three sets times $581M is one known number split by an assumption. "Three" has support: "At least two a year, more like three a year" (Investor Day). Management guides shipbuilding growth at 4% to 6% a year; base is 4.2% to 2030, then about 3.7%, with sets flat from 2034. The memo's "naval output grows by a step, not a leap" hides that base sits at the bottom of the guided range.
Effect: one point more a year is worth very roughly +$7 on base.
Fix: state the 4% to 6% range and show this sensitivity.

**15. PRESENTATION: 2027 "I agree with guidance" is loose.** Adjusted EPS of $5.32 is just above the top of the guided range ($5.08 to $5.31), while EBITDA of $724M is below its midpoint ($730M). The gap is the lower share count after a buyback that came after guidance.
Fix: say so.

## Checked and fine
- **Inputs.** Q3 revenue 953.0, operating income 132.1, adjusted EBITDA 179.7, bookings 538.2, backlog 8,556.2, 46% conversion in 15 months, 2026 guidance, segment lines and medical net assets all match the filings opened (Q3 release, 10-Q R11 and R36).
- **Buyback.** The release gives dollars only. Any sensible price window gives 2.67M to 2.85M shares (mine: $121.9 to $130.3 average); the model uses 2.81M. Worst case is about $0.2 a share.
- **Note swap.** The November notes are plain 6.5% debt. The converts are $1,250M (SEC cash flow data: proceeds of 1,250.0), with principal settled in cash, $262.51 conversion and $396.24 cap. The bull 2030 price ($311) is under the cap, so no dilution is missed. Interest accrued on the old notes at the tender looks light by single-digit millions.
- **Free cash flow.** Base totals $2.06B over 2026 to 2030, in line with management's "over $2 billion". Base cash flow is not harsh.
- **Working capital and capex.** Customer advances unwind and payables normalise, both at a cost. Capex is 6% falling to 4.6%. No free growth found.

## Verdict
What flips it: a discount rate near 7.2%, bull odds near 45%, or confidence that management hits the 2030 plan. Only the last is plausible, and it is the strongest argument against WATCH: a sole supplier with $8.6B of backlog, a record of meeting guidance, 42% off its high, and worth about $155 or more if the plan is merely met.

**Would I sign it: yes, if** (a) the exit basis and weighted-return errors (1, 9) are fixed, (b) the "12% growth" line becomes a 9% to 12% range or a 7% implied return, (c) the plan value of about $155 and the segment guidance cuts are in the memo, and (d) the $83 buy price is explained as a 20% a year hurdle or raised to about $95 to $105. WATCH is right. Base near $112 is about right, partly because a harsh DCF leg and a generous exit leg offset.
