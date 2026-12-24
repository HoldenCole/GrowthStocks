# EOS: skeptical portfolio manager review, 24 December 2026

Read: memo_filled.md, model.xlsx (values and formulas), research.md, facts.csv, and the ASX texts in data/raw/text (Kuwait 9 Oct, 1 Dec; business update 11 Dec; ATS and 2027 outlook 17 Dec; September 4C; 1H26 report and deck; FY25 report; MARSS terms 15 May; ATS deck 21 Dec). Checked against the local filing texts, not re-downloaded. Money in A$.

## Independent recompute

I rebuilt the base and bull cases in a separate Python script from the driver inputs, without importing modelkit.

| | Workbook | Mine |
|---|---|---|
| Base DCF per share | 2.721 | 2.722 |
| Base year-5 price / 5-year IRR | 7.344 / -0.47% | 7.345 / -0.47% |
| Base scenario value | 3.536 | 3.536 |
| Bull DCF / scenario value | 8.865 / 12.62 | 8.866 / 12.62 |
| Weighted value (bear 0.418 taken from workbook) | 4.60 | 4.60 |

The seven rows of the memo's "what moves the base case" table that I re-ran also reproduce to within about $0.05.

## Inputs traced to filing text (all match)

Shares 244,991,568; options 2,754,626 at 1.13 and rights 1,427,751 (03182834). Close 7.52 (px_EOS.json). Unrestricted cash 256.0 at June, 133.1 at September, 204.0 on 23 October. Deposits 147.1, borrowings 69.4, contract liabilities 163.8, earn-out 164.1. 1H26 revenue 168.782, materials 71.693, underlying EBITDA 21.6. Order book 471 / 88 / 840 / 21 = 1,420. Guidance 360-400 and 500-700. Kuwait GBP 370m, bond GBP 37.1m, cash cover GBP 40.3m. Loan 14.75%, February 2028, no financial covenants. Covenant 220 / 35. Tax losses 67.118. No input mismatch found.

## Objections, most serious first

**1. ERROR. The covenant paragraph leads with a test the company's own record rules out, and draws an alarm from it.**
The memo uses equity less goodwill and all intangibles: 212.7 at December 2025 and 148.1 at June 2026. Both are below 220, and EOS stated compliance both times (FY25 report note on borrowings; 1H26 report). So that version has failed twice as a description of the real test. The model's own Covenant tab (row 9) has a version that fits both dates: equity less goodwill only, 235.5 and 244.1. The memo does not mention it. On that version base headroom is 208 at December 2026, not 81, and the bear low is 125 at mid-2027, not 3.
The bear point survives, but later and for another reason. Take out the shares the bear case sells and the goodwill-only measure falls to about 201 in the first half of 2028, below 220, after the bond call. Cash runs out first.
Also missing: the $35M cash floor applies to "certain Group entities designated as guarantors", not group cash. The tab tests group cash, so that headroom may be overstated.
Value effect: none directly. It matters to the risk story. Fix: lead with the goodwill-only version, give both numbers, say neither is confirmed, and say the terms were amended again on 11 December.

**2. PRESENTATION, material. "Costs are rising almost as fast as sales" (point 4) is true for one half-year only.**
Without one-offs, overhead goes from about 75 in 1H26 to 102 in 2H26 (+36%) against sales up 35%, so the claim holds there. It does not hold for 2027, the year the point is used to explain: overhead rises 27% (177 to 224) against sales up 51%. From 1H25 to 1H26 underlying overhead rose about 57% against sales up 283%. The comparison of 57.7 with "about 39 a quarter in the first half" also hides the path: March quarter 33.6, June quarter 45.1, September 57.7. The June quarter had only six weeks of MARSS.
What mostly holds 2027 profit down is mix: margin after materials falls from 52% to 45%. Fix: say "overhead has stepped up and the new sales carry thin margins". Show all three quarters.

**3. ERROR. "One half-year of profit so far", and "a normal profit margin that EOS has not yet earned for a full year", leave out 2021.**
The FY22 preliminary report (02637436) gives 2021 underlying EBITDA from continuing operations of +22.8 on revenue of 212.3, about 11%. research.md fact 6 has it. It included EM Solutions (since sold) and excluded SpaceLink; as first published, with SpaceLink, 2021 was -0.9. Fix: "one profitable half since 2021", with that footnote. The scorecard and SumOfParts tab need the same change. This omission makes the case look worse than the record.

**4. PRESENTATION, material. The peer-multiple line understates the strongest opposite case.**
The memo says that at 25x EBITDA in 2031 the base case "would be worth about $5". That is a 50/50 blend with a DCF that does not change. On the exit method alone, base at 25.3x is $12.4 a share in 2031, $7.36 today, and a 10.5% yearly return. In other words, today's price is about right if peers keep today's multiples and my base case merely happens. Two paragraphs later the Elbit case ($34) uses the pure exit method, so the two are not comparable. Fix: state both figures and use one method for both.

**5. PRESENTATION, material. "Sales must grow about 33% a year for ten years" starts from stale sales.**
The reverse DCF starts at trailing sales of 253, with MARSS contributing zero revenue. The year that ends next week is guided to 360-400. Starting from the model's own 396, my rebuild needs about 27% a year at a 12.5% margin, and 23% at 15%. The end point is unchanged at about $4.2-4.3B. The model's own bull case reaches only $2.7B in 2036 and is valued at $12.62, because growth and margin arrive early. So "needs a decade of wins" is too strong. Fix: quote the 2026 base as well, and say the price sits about 44% of the way from base to bull.

**6. JUDGMENT. The bear odds rest on a selective count.**
"Four big conditional contracts, three failed" counts one Ukrainian announcement (April 2023, conditional on testing) as two, and Goldrone, a counterparty with no track record. It leaves out orders that also needed export approval and are proceeding: the Dutch laser (EUR 71.4m, since enlarged), the US$42m Slinger order and the US$124m Gen5 order. The memo also omits favourable evidence in the filings: the UK Ministry of Defence announced the Kuwait contract itself, EOS thanks both governments for support (9 October), and Export Finance Australia finalised amended terms ten days after the contract came into force. That is no guarantee, especially for third-party parts of other origin.
At 25 / 50 / 25 the weighted value is $5.03. At 20 / 50 / 30 it is $5.64. Neither changes the verdict. Fix: keep 30% if wanted, but justify it by contract terms, inexperience at this scale and lost funding, not by the count.

**7. JUDGMENT. The funding comfort for Kuwait is out of date, and the memo repeats it without saying so.**
"The company says Kuwait needs significant funding until mid-2027" comes from 9 October, when a GBP 74m (about $145M) customer advance was still in the contract. It was removed on 1 December, and the company has not updated the mid-2027 statement. The base cash path has only $65M of working capital outflow for the whole group in 2027. An extra $100M tied up at the end of 2027 forces about $37M of share sales in 2027 and more in early 2028. Value falls only $0.02 because the money comes back, but the unrestricted cash cushion goes. Fix: date the statement, add this stress to the cash section, and name it as a trigger.

**8. JUDGMENT. The 24% Kuwait margin is a guess, and there is one piece of evidence the memo does not use.**
EOS agreed to pay MARSS sellers 20 cents per dollar of new orders. On Kuwait that is up to EUR 88m, about $145M before the cap. The model earns $164M on the whole contract after bought-in cost and damages, before the delivery team. So either the margin is better than 24% or the order was worth almost nothing to EOS holders after the earn-out. Both readings belong in the memo.
Sensitivity is small: 34% gives base $3.73, 40% gives $3.85. I agree with the memo that Kuwait is mainly a risk. But the test "no Kuwait" ($3.15 in my run) leaves the Kuwait delivery team in overhead. Removing about $7-15M a year of it gives about $3.36, so the contract adds only about $0.20.

**9. JUDGMENT. The overhead path is too harsh in 2028-2030, though not by the end.**
2027 at 224 is fair: the 2H26 rate annualised is 204, plus half a year of ATS, pay and recruitment. But overhead then rises from 254 to 294 (+16%) while sales fall from 833 to 790 and Kuwait work runs off. The "record 29 cents" is also understated: 1H25 held $12.0M of reversed late-delivery penalties in revenue, and 1H26 carried MARSS costs with no MARSS revenue. Adjusting for the penalties alone gives about 35 cents.
Using about 36 cents from 2027 to 2031 lifts base to about $4.07. Overhead of 254 / 258 / 266 / 285 in FY28 to FY31 gives about $4.29. Against that, base EBITDA margin already reaches 15% by 2036, above the 12-13% the model cites for Elbit and Leonardo DRS. Not a bias I would push further. Fix: hold overhead near 255-270 through 2030 and show the cleaned drop-through.

**10. JUDGMENT. 60% of the weighted value comes from a bull case with margins above the peers the model cites.**
Bull contributes $2.78 of $4.60. Its EBITDA margin reaches 20.8% in 2036, against 12-13% for Elbit and Leonardo DRS. Capped at 16% from 2030, with a 12% terminal operating margin, bull falls to about $9.36 and the weighted value to about $3.88. This is the main place the model is too generous, and it offsets item 9. Fix: show this as a sensitivity.

**11. JUDGMENT. The discount rate counts Kuwait twice.**
11% is justified by "one contract is half the order book". That risk is already in a 30% bear case worth $0.42, and the buy price then takes off another 25%. The house rule says risk belongs in the scenarios. At 10%, base is $3.86, bull $13.72 and the weighted value about $5.00. The lender's 14.75% and four years of losses still support something above 10%. Fix: drop the concentration argument; keep 11% on the record of losses, or use 10.5%.

**12. JUDGMENT. The cash forecast for December 2026 looks low, which will confuse the January check.**
From 1 July to 23 October free cash flow was about -$1M (operating -57.2, capex -13.3, leases -1.3, then +70.9). The model has -$60M for the half, so about -$59M in the last ten weeks, although the company says a key delivery and its cash collection fall in that quarter. Without the $75M deposit release and the ATS payment, base cash at year end would be about $147M. catalysts.md calls anything below $150M without the release a "bad outcome". So the base case is itself the bad outcome in our own table. Little value effect, because later balances are set by ratios. Fix: state the January test excluding the release: good above $180M, bad below $130M.

**13. PRESENTATION. The last MARSS payment is treated as settled in the December 2026 balance sheet.**
The model moves the whole $160M earn-out liability to equity in 2H26. Only tranches 1 and 2 (the first EUR 100m) are settled. By my count orders since January are about EUR 578m, so roughly EUR 15m ($25M) of tranche 3 is already earned and stays a liability until about May 2027. Equity and covenant headroom at December are overstated by at least that. The share count is not understated: 5.41M shares is the cap, and I estimate about 3M earned so far.

**14. PRESENTATION. The licence change is described loosely in the workbook.**
Inputs (Kuwait timing) says the condition "slipped from two months to six". The first version ran two months from receipt of customer documents, with no fixed date. The new one is six months from signing, a fixed date of about 9 April, and a contract term, not a condition. Missing it would now, as I read it, be a breach of a live contract. That is worse than a slip, and the memo should say so.

## Too harsh or too generous?

Both, and they roughly cancel. Harsh: overhead 2028-2030, discount rate, cash at year end, tone on covenant and history. Generous: bull margins, and the assumption that $75M of deposits returns in every case. Bear is severe but its value cannot fall much further: zero instead of $0.42 costs $0.13 on the weighted value.

I tried to break the verdict. Overhead 10% lower in all cases, a 10% discount rate, and odds of 20 / 50 / 30 together give about $6.62. The same with the April "good news" odds of 12 / 58 / 30 gives about $6.95. Neither reaches $7.52. My own range for the weighted value is $4.25 to $5.50. A buy price of $3.45 is at the low end; $3.45 to $4.10 is defensible.

## Avoid or Watch?

**I would sign Avoid.** Under the house rule Avoid applies when the odds of a large loss are not paid for. The weighted return is about 6% a year against a 4.7% government bond, with a 30% chance of losing nearly everything. Watch would suit a stock where a dated event could make it a buy. April cannot do that: with licences granted, the weighted value is about $5.89, or $6.39 with lighter overhead in the base case. The first limb of the rule (negative expected return) is not met on the five-year measure, so the memo should rest on the second limb and say so.

**Strongest argument against.** The base case is close to guidance on sales, so the whole gap is margin and multiple, and margin by product is undisclosed. At the peer median multiple the base case alone returns 10.5% a year. Four or five brokers expect about $42M of 2027 profit where we have a loss. If the February result shows second-half underlying EBITDA above about $20M (the base case implies about $9M), overhead is too high in our numbers and the case for Avoid weakens to Watch. With 14% of shares sold short, being wrong will be fast. The memo should name that February test beside April.

## Would I sign it

**Yes, if** items 1 and 3 are corrected and items 2, 4 and 5 are restated. None of them moves the verdict. Verdict: Avoid. Confidence medium that it is too dear, low on the exact value.
