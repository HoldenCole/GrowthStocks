# ONWD: objections of the skeptical portfolio manager (24 December 2026)

Read: filled memo, model.xlsx (values and formulas), inputs.py, research.md. My reruns use `independent_check.py` with changed inputs; the unchanged run gives 0.035 / 0.260 / 1.603, weighted EUR 0.450, the same as the workbook. Every value effect below is on that EUR 0.450 (before the big idea) unless stated.

Originals I opened: HY 2026 report (pp. 57-67), AR 2025 filing (options, warrants, tax losses, units), CMS November 2026 agenda (ExaStim item), ClinicalTrials.gov NCT07147296, Sertkaya PMC9475382, Nature Medicine PMC12443590 (first part), and the H1 2025, H1 2026 and Q3 2026 call transcripts (through a page reader). The price, shares, options, warrants, debt terms, June cash, 1H26 sales, 2025 units and the $542.70 match. The September cash and unit figures I matched to the call transcript, not to the release PDF.

## Objections, most serious first

**1. ERROR. The buyer pays less than the market price that the same case assumes.**
Val_Bear, Val_Base and Val_Bull row 17 (buyer, end 2028) against row 99 (share price in 2028):
| | Buyer pays | Market price that year |
|---|---|---|
| Bear | EUR 0.016 | EUR 1.60 |
| Base | EUR 1.08 | EUR 3.00 |
| Bull | EUR 5.37 | EUR 5.50 |

In bear and base, holders would not accept a bid 64% to 99% below the market. In bear the buyer pays EUR 13m for the whole business, with an approved implant that has no approved rival. One of the two rows must be wrong.
Effect: buyer pays at least the market price: weighted 0.45 to 0.57 (base 0.26 to 0.46). With a 30% premium: 0.67.
Fix: use one price path per case, for share sales and for the buyer.

**2. ERROR against the house rule (px_index must follow the case's own prices). New shares after a win are sold far above the case's own value.**
| | Assumed sale price 2031 / 2036 | Case's own price 2031 / 2036 |
|---|---|---|
| Bear | 1.20 / 1.20 | 0.09 / 0.05 |
| Base | 3.00 / 3.00 | 0.72 / 0.44 |
| Bull | 7.00 / 9.50 | 3.90 / 3.52 |

This makes the value too HIGH. The bull case has the share price rising every year to EUR 9.50 while it is worth EUR 3.52. The memo admits the gap but does not size it.
Effect: selling at the case's own prices takes base from 0.26 to 0.19 and bull from 1.60 to 1.51. In base the share count then passes 3 billion, which means the "goes on alone" path cannot be funded at all.
Fix: tie the path to the case's own values. If base then cannot be funded, model a sale, a licence or a much smaller launch.

**3. JUDGMENT, large. The memo has no real precedent for a sale at approval, and its own figure looks low.**
It uses 4 times 2031 sales, a business value of EUR 116m in base (13m bear, 529m bull). Precedents, from search results and not from opened filings:
- Endotronix, bought by Edwards in 2024, weeks after FDA approval and with minimal sales expected: about $799m in all (Edwards 10-K).
- CardioMEMS, bought by St. Jude two days after approval in 2014: $375m for the 81% it did not own.
- Relievant, 2023: $850m up front. Already selling.
- Nalu, agreed 2025: about $600m for 100%, on about $60m of sales.
- Low end: ImThera, 2018: $78m up front, up to $225m, still in its trial. Nevro: about $250m.

These are winners that found a buyer, and heart failure and back pain are bigger markets. So I would not use the average. The memo's line "if a buyer always steps in at approval, EUR 0.75" rests on the memo's own low prices, not on these deals.
Effect: buyers at EUR 150m / 350m / 600m with the same odds of a buyer: 0.60. A certain buyer at EUR 400m in every case: 1.33. To reach EUR 2.00 at the memo's odds takes a certain buyer at about EUR 620m, or about EUR 445m at 61% approval odds.
Fix: add a precedent table, reset the base buyer price to about EUR 250m to 400m, and print the EUR 620m figure. It is the clearest "what would make me wrong" number.

**4. ERROR against the house rule (no ten-year cash burn without a reaction). After a failure the company sells shares for years to stay alive.**
Spending is cut hard (base cash costs excluding cost of goods fall from EUR 48m in 2027 to 14m in 2031), which is right. But 70% to 80% of the time the company then carries on:
- Bear: raises EUR 76m at EUR 0.20 to 0.24 and ends with 731m shares, to run a business with EUR 1.6m of sales.
- Base: raises EUR 61m at EUR 0.50 and is worth EUR 0.02. Closing is worth EUR 0.32.

Nobody would buy those shares. The company would stop, sell ARC-EX or merge.
Effect: closing every time after a failure: weighted 0.45 to 0.55 (bear 0.03 to 0.13, base 0.26 to 0.38).
Fix: set the closing or break-up odds to at least 70% after a failure, and drop share sales the case cannot support.

**5. ERROR against the house rule (better odds must never lower a case's value). In bear a win is worth less than a failure.**
Val_Bear C19 = 0.029, C27 = 0.038. The memo says so and explains it by launch cost. A board that holds an approval worth less than nothing sells or licenses it.
Effect: small directly. Taking the best of buyer, going alone and failing gives an upper bound of 0.76, mostly from bull, because it assumes the buyer always comes when that is best.
Fix: floor the win at the higher of a sale and the failure value.

**6. JUDGMENT. The launch comparison leaves out the closest company and drops the best one from the average.**
- CVRx is missing. Its Barostim is an implanted neuromodulation device for heart failure, also a small company building a new market. FDA approval 16 August 2019. Sales $6.1m, 13.0m, 22.5m, 39.3m, 51.3m, then 56.7m in 2025 (FMP). Year 5 is $51m.
- The "middle launch" of $22m in year 5 leaves out Axonics because it was bought, after $366m in year 4. Counting it as high gives a middle of $28.5m. Adding CVRx gives $40m.

So base ARC-IM ($35m) is below the middle, not "a little better than the middle". CVRx also cuts the other way: it lost $51m on $57m of sales in 2025, with operating costs of $100m. Base costs in 2033 are EUR 75m in all, on EUR 45m of sales.
Effect: twice the implants gives 0.70, half gives 0.33. ARC-IM launch costs 50% higher gives 0.43.
Fix: add CVRx, treat Axonics as "above 366", rewrite the sentence, and test both sales and costs against CVRx.

**7. JUDGMENT. The approval odds are defensible but the explanation is weak.**
- 60.9% is right, and so is the warning that it treats every completed trial as a success.
- A better check exists: 17 of 54 pivotal studies (31.5%) behind De Novo devices from 2011 to 2019 missed at least one main effectiveness goal (Johnston and Dhruva, seen in search results only). These are devices that reached the market, so this also flatters.
- The memo says the trial must meet "three goals". The registry's third is the rate of serious device effects, with no pass mark given. The pressure goal compares stimulation on with off, which is the easier one. The symptom score is the real hurdle.
- "The bar for that score rose from 4 points to 6" may compare two different scores. The H1 2025 call names "ADS-SCI", the registry "BPI-SCI". The transcript may have misheard it.

Effect: 61% in every case gives 0.47, so this does not decide anything.
Fix: say "two effectiveness goals plus safety", and check the score's name before saying the bar rose.

**8. ERROR. The pool of patients is too big, and its label is wrong.**
Parts rows 51 to 55 use 311,560 x 67% x 28% = 58,449. In the paper the 28% are a share of those who had been told they have the problem (78%). The pool is about 45,600. It counts people already being treated, not "treatable" patients.
Effect: no change in value. Share by 2036 becomes 3% / 10% / 27%, not 3% / 8% / 21%. The bull case needs more than the memo says.
Fix: multiply by 78% and rename the line.

**9. JUDGMENT. The implant price is above what Medicare pays the hospital, and the memo does not say so.**
Inputs says Medicare pays US$31,526 for the outpatient implant step, device included. The model charges about US$35,000 / 43,000 / 50,000 for the device alone. I did not check the Medicare figure at source; it is not in facts.csv.
Effect: EUR 29,500 in every case: 0.45 to 0.38 (bull 1.32).
Fix: put it in the memo, with the extra payment that would have to be won, or cut the price.

**10. JUDGMENT. The bull case is not a real bull.**
It is worth EUR 1.60, below today's price. Even a certain win inside it is only EUR 2.45. Its sales are bold (beats Inspire's first five years, EUR 218m in 2036). The value is held down by an average of "sell in 2031" and "hold to 2036", a buyer only 30% of the time, and failure 39% of the time. No case shows what a holder gets if the trial wins, the launch works and a buyer pays a precedent price.
Effect: buyer at EUR 600m half of the time takes bull to about 2.1 and the weighted value up by about 0.1.
Fix: show bull "if it wins" beside the bull value in the scenario table, and raise the buyer odds after a strong launch.

**11. ERROR (memo). The fourth-quarter unit hurdle is wrong.**
"My base has about 94 a quarter" is the average of the second half (188.7 / 2). The third quarter is known: 88. Base therefore needs about 101 units and EUR 2.4m in the fourth quarter. A reader who sees 94 will think base is on track when it is a miss.
Fix: "about 101 units".

**12. ERROR (memo). Money raised "after a base case win" includes money raised before it.**
EUR 356m counts the EUR 40m sale in 2027, before the result. After the win it is EUR 316m, or 2.3 times today's market value, not 2.6.
Fix: correct both numbers, or say "from 2027 on".

**13. ERROR against the house rule (the sell trigger must not fire in the base case).**
"Sell if the company raises money below EUR 1.50." Base raises at EUR 1.48 after costs, bear at 0.72, and the average of the three cases is about 1.36.
Fix: set it below base and say whether it is before or after costs, for example an issue price under EUR 1.20.

**14. PRESENTATION. Two house rules on method are not followed, and the memo does not say so.**
- A company valued by the odds of a trial should take its buying range from a discount rate two points higher and lower. ONWD uses market multiples of 0.75 and 1.5 instead. Weighted value at 14% and 10% is 0.42 and 0.49, a much narrower range than 0.36 to 0.63. Using multiples can be defended, because the model has sales multiples, but say why.
- The 2036 business value in base is EUR 41m by cash flow and EUR 170m by sales multiple, four times apart. The rule says explain a gap above two times. The 10% margin used after 2036 follows a year that still loses EUR 23m on EUR 61m of sales, with no cost to get from one to the other.

Fix: one sentence on each, and show the two 2036 values.

**15. PRESENTATION. The loan is handled well, and the memo could say so more simply.**
The convertible half is counted once, as debt or as shares, never both. In a buyout it is paid at the higher of its two values. EUR 3.90 is a guess and is labelled as one. HY 2026 p. 67 gives no price, as the memo says. At EUR 2.00 the value moves by one cent. No change needed, beyond noting that the lender may convert on the day of a trial win and not only in 2031, as the model assumes.

## Verdict check
The errors run both ways. Closing after a failure and a buyer who pays at least the market price, taken together, give a weighted value of about EUR 0.67, or 0.76 with the big idea. Selling shares at the case's own prices pulls the other way. For the signal to become Watch, the top of the start range must reach EUR 1.60. None of my corrections gets there.

**Strongest argument against the verdict:** the shares are an option on December 2027. The memo's own prices on that day are worth EUR 1.71 today. A certain buyer at about EUR 620m, below what Edwards paid for Endotronix, supports EUR 2.00 at the memo's own odds. The Avoid is a view that such a buyer is unlikely, and the memo should say that plainly.

**Would I sign it: yes if** objections 1, 2 and 4 are fixed together, precedents for a sale at approval are added (3), and the memo errors in 8, 11, 12 and 13 are corrected. I expect it to stay an Avoid, with a higher start range, roughly EUR 0.6 to 0.9. That range is my estimate, not a model run.
