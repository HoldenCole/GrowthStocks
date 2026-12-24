# ILMN: skeptic review, 24 December 2026

Price $231.91 (23 December close). Read: `memo_filled.md`, `model.xlsx` (values and formulas), `research.md`, `facts.csv`, XBRL facts, and the cited pages listed at the end. US$ millions unless stated.

**Independent recompute.** I rebuilt all three cases from the Inputs sheet only, in separate code. Base DCF $127.08 per share (model $127.08). Base year-5 price $276.18 and return 3.54% a year (model the same). Bear $38.52, bull $248.52, weighted $135.82: all match. Effects below come from that rebuild. "Weighted" means the change in the $136 weighted value.

## Objections, most serious first

**1. JUDGMENT. The NovaSeq X price path reads one step down as a trend.**
- `PriceVolume` row 7, X price ratio by quarter from Q4 2024: 0.359, 0.355, 0.353, then 0.294, 0.306, 0.268, 0.295, 0.286. Nearly all the fall came in one quarter, Q3 2025, when X volume share jumped from 69% to 78%. The five quarters since show no clear trend. The "about 15% lower" average mostly counts that one step four times.
- The memo leaves out management's stronger statement. At UBS (Quartr summary), X pricing headwinds were "largely behind the business in research and substantially behind in clinical". The model still cuts research X price 9% in 2027.
- Against my point: older machines are assumed flat, so the ratio understates the absolute fall. The company's own long-run planning (2025) was a mid-teens price decline.
- Effect over the 3% to 15% evidence range: 3% every year gives base $191, weighted $157 (overstated, because costs do not rise and the 2036 margin reaches 38%). 15% for two years, then a slower fade, gives base $121, weighted $122. The price is out of reach at both ends.
- Fix: show the quarterly ratio in the memo and call it a step. Use about -6% in the base (base about $161, weighted about $142), or keep -9% and justify it by rival prices, not by the ratio.

**2. JUDGMENT. Consumables per NovaSeq X fall 9% in 2027, against what management says.**
- `Base` row 146: 1.25 in FY26, 1.14 in FY27, 1.07 by FY29. Q1 2026 call: "around or above $1.3 million", expected to "continue to be at that level, if not above". Q2 call: clinical customers take six to nine months to reach normal use, with most of the benefit of recent placements in 2027.
- Holding 1.25 in FY27 would add about $155M of X sales. If nothing else changed, sales would be about $5,020M, up about 8% without the extra week. This one input is most of the gap to the company's high-single-digit aim.
- Effect: overlaps with objection 1. Do not add the two.
- Fix: say this in the memo and quote management's view beside the $1.1M.

**3. ERROR. The "three years on, down 70%" story does not match the bear case.**
- It uses bear FY29 sales ($3.7B) and earnings ($3.08), both correct. But the bear price path for FY29 is 0.48 of today (`Inputs` px_index; `Bear` row 269), about $111, or down 52%. Down 70% is the FY31 price ($69).
- Effect: none on value. Fix: "down about half", or move the story to five years.

**4. ERROR. "I use the clean figures throughout" is not true of the main forecast table.**
- The FY26 column mixes in the refunds. Its footnote admits the $37M sales credit but not the $33M of profit or the cash. Clean FY26 operating margin is 21.7% (1,008 / 4,656), not 23%. Clean gross margin is 66.6%, not 68%.
- The table therefore shows margins flat into 2027 when the model assumes a rise of about 1.7 points. FY26 free cash flow of $1,080M includes $32M of refunds received by 27 September (10-Q).
- Effect: none on value, because the forecast itself starts from clean numbers. Fix: show FY26 clean, or footnote all three lines.

**5. JUDGMENT. The bear case starts too soon and stacks everything; the memo then says it barely differs from forecasts.**
- Bear FY27 sales fall 9% without the extra week. That year starts in days, with backlog at $933M, up 25% on the year, and 76% of it due within 12 months. High-volume clinical growth drops from about 13% to 1% at once.
- Price war, China ban, settlement, German injunction and an 8.5x multiple all land together, at 30%. Implied market share halves from 58% to 30% by 2031 while the market still grows 9% a year (`MarketShare`), which does not fit a price war.
- Probability-weighted sales are $4,716M in FY27, below the lowest analyst ($4,794M), and $4,890M in FY28, 8% below consensus. "I do not disagree with the forecasts very much" is true of the base case only.
- Effect: odds of 25/50/25 add about $10 to the weighted value; 20/55/25 add about $16.
- Fix: start the bear in 2028, cut market growth in that case, and state the weighted gap with consensus.

**6. JUDGMENT, the other way. The base already assumes a recovery, and the memo does not say so.**
- My rebuild of the model's FY26 gives high-volume clinical sales growth of about 13%, output growth of 32% and price down about 21%. FY27 assumes 18%, 26% and -12%. So clinical growth speeds up by 5 points while reported clinical growth has slowed from 20% to 14%.
- FY27 adjusted operating margin rises from 23.6% to 25.45% on 4.5% sales growth: about 66 cents of profit per extra dollar of sales. The margin aim was paired with high-single-digit growth. The model takes the margin and not the growth.
- Effect: one point less margin every year takes about $5 off the base and $2.50 off the weighted value.
- Fix: put FY26 output and price in the memo table, and use about 25% for FY27 or explain the leverage.

**7. PRESENTATION. The 25.5% margin is quoted as the company's words, and it is not.**
- The Guidance tab says: Company said "no less than 25.5%". In the cited UBS article the moderator says "at least 25.5%". The article's own summary credits Illumina. The chief executive confirmed only the 500 basis point goal, excluding acquisitions. The memo calls it "the company's 25.5% starting margin", with a caveat only at the end.
- Effect: up to objection 6. Fix: remove the quotation marks and say it was put by the moderator and not disputed.

**8. JUDGMENT. The exit multiple is converted correctly, but the reason given for it is weak.**
- Basis check: 15.5x before stock comp is 18.2x after it (EBITDA 2,385 and 2,030). Bear 10.9x and bull 21.8x also convert correctly. Stock comp is not charged twice.
- The stated reason for a one-fifth discount to Danaher, Agilent and Thermo is growth "about 6% by then". Danaher's own trailing growth is 5.5% and it trades at 22.8x.
- In the other direction, 18x is generous next to the cash flow model, which implies 12.1x after stock comp at the same date. It is also 26 times 2031 adjusted earnings.
- Effect: Danaher's multiple (19.4x before stock comp) adds $21 to the base and $10 to the weighted value.
- Fix: keep 15.5x, but argue it from today's high multiples coming down.

**9. PRESENTATION. A fact that hurts the company is missing.**
- Fourth-quarter guidance is only about 4.5% like-for-like growth outside China, and that quarter has 14 weeks. The extra week is worth about 2 points of the quarter. The sources do not say whether the like-for-like figure removes it. If it does not, underlying growth is about 2.5%.
- The memo lists 8.1% then 4.7% and stops. This is direct evidence on the 2027 aim. Fix: add it, with the uncertainty.

**10. PRESENTATION. Two different price declines, not reconciled.**
- The memo says price per unit falls 18-19% a year. `PriceVolume` row 9 shows -10.9% for the latest quarter. The gap comes from product mix and from assuming older-machine prices never fall. "About a third of the fall will not end" uses the tab's four-quarter average; in the latest quarter the share is about 13%.
- Fix: one sentence explaining the gap, and give the range for "a third".

**11. ERROR, tiny. Refund balances are left in opening working capital.**
- The 10-Q shows a $47M refund receivable inside the $293M of other current assets and a $37M customer credit inside accrued liabilities. The model turns both into permanent percentages of sales (6.0% and 19.6%; clean 5.4% and 19.0%).
- Effect: under $0.10 per share, because the two offset. Fix: strip both, and set the ratios from clean balances.

**12. JUDGMENT, small. New products sit at the very bottom of guidance.**
- FY27 adds 25 (new products) plus 20 (SomaLogic) = 45, against 46 to 93 implied by "1 to 2 points". The reason column says "lower half". The UBS article puts it at roughly $90M.
- Effect: a further $35M a year adds about $1 to the base. Fix: use the midpoint, or say it is the floor.

**13. PRESENTATION. The average return is not shown.**
- The memo's 2% weighted yearly return is the return on the weighted price. The average of the three returns is -1.7% (`Valuation` B32). The project guide asks for both.

## Checked and correct

- **Opening cash fix.** 1,289 cash plus 48 short-term investments = 1,337. Other current assets are 293, as reported, so cash is no longer in there as well. Assets add to the reported 6,812. The old error would have added about $8 to the DCF per share.
- **Debt.** 1,789 carrying value, all long-term after the September repayment. Nothing missing.
- **Shares.** 151.2m on the 10-Q cover, plus 3.8m net for unvested units.
- **Third quarter without refunds.** Sales 1,166, adjusted operating profit 292, margin 25.0%, earnings $1.44: all match the release.
- **Extra week.** $22M is left out of the growth base. The finance chief called it "largely a consumables story"; the model gives 36% of it to service, with no effect on value.
- **Refunds in the multiples.** Trailing sales (4,575) and EBITDA (1,204) are clean.
- **Other memo sums.** Reverse DCF, sum of the parts, the $600 outcome odds and the Corvex figures all recompute.

## What would flip the verdict

No single change does. Price falling 3% a year forever, plus Danaher's multiple, gives a base of $217 and a weighted value of $169. Adding odds of 20/50/30 gives $190. All are below $231.91.

**Strongest argument against Avoid:** the price drag from the machine switch is ending, about 360 new machines are still ramping up, and use per machine has held at $1.3M. If volume turns into sales in 2027, growth reaches 8% or more and the base case is too low for every later year. The answer is that even then I get a value well under the price.

## Would I sign it

**Yes, if** objections 3, 4 and 7 are corrected and objections 1, 2 and 9 are disclosed in the memo. The Avoid verdict holds under every test I ran. I would put the weighted value at about $135 to $150 and would not defend the $102 buy price to the dollar.

## Pages opened

- Q3 2026 release: https://www.sec.gov/Archives/edgar/data/1110803/000111080326000202/q326earningsrelease.htm
- Q3 2026 10-Q: https://www.sec.gov/Archives/edgar/data/1110803/000111080326000207/ilmn-20260927.htm and legal note R14.htm in the same filing
- Q3 2026 call: https://www.fool.com/earnings/call-transcripts/2026/10/30/illumina-ilmn-q3-2026-earnings-call-transcript/
- Q2 2026 call: https://stockanalysis.com/stocks/ilmn/transcripts/658557-q2-2026/
- Q1 2026 call: https://equibles.com/stocks/ilmn/calls/2026-q1
- UBS conference: https://za.investing.com/news/stock-market-news/illumina-at-ubs-global-healthcare-conference-clinical-demand-drives-growth-93CH-4565668 and https://quartr.com/events/illumina-inc-ilmn-ubs-global-healthcare-conference_3YN8IIOW
- Jefferies conference: https://quartr.com/events/illumina-inc-ilmn-jefferies-global-healthcare-conference_3YN8IiXZ
- Bernstein conference 2025: https://ng.investing.com/news/transcripts/illumina-at-bernstein-conference-strategic-insights-and-challenges-93CH-1941895

I read these through a page-reading tool that returns extracts, not the full text. No separate `web-fetch` agent was available to me.
