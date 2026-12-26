# Basler AG (BSL): skeptic review

Written 26 December 2026, 02:48 UTC. Price 23.55 euros (23 December 2026). My own value came first: [skeptic2_raw.md](skeptic2_raw.md).

**Version compared:** model.py of 02:36 UTC, memo and results of 02:39 UTC, 26 December 2026 (value 20.09, range 17.50 to 25.27). At 02:45 UTC model.py and multiple_inputs.json changed: the bear's buyer now pays the bear's own 2031 multiple. Results were not rebuilt when I last looked, so I have not reviewed that version. Effects below come from the project's own rerun code, run on a copy in scratch. No model file was edited.

## Verdict

**Start buying holds, by a hair. Would I sign it: yes, if the bull and the chance of losing half are fixed and the memo says a small position only.** My value is 19, range 16.5 to 25.

| | Value | Start range | Word |
|---|---|---|---|
| Model as reviewed | 20.09 | 17.50 to 25.27 | Start buying |
| My own model, written first | 19.8 | 16.5 to 26.3 | Start buying |
| Our model with my four value changes | 18.67 | 16.20 to 23.60 | Start buying, by 0.05 |
| Same, at 11% discount rate | 17.47 | 15.11 to 22.18 | Watch |
| **My final view** (middle of rows two and three, rounded) | **19** | **16.5 to 25** | **Start buying** |

The two models agree on value but not on the cases. My base is worth more (47 against 37 in 2031). My bull is richer (90 against 73) but has 20% odds, not 35%. With my odds on our cases the top falls to 21.44: Watch.

## Objections, most serious first

1. **JUDGMENT, value too high. The bull needs high growth and peak margins together.** The 35% odds come from growth alone (30 of 86 booms). The bull also needs 19.7% operating margin after development in 2031. Our own input file says 11% of past companies with such sales reached that. Basler's own average for 2017 to 2026 is about 9.4%. Fix: long-run bull margin 16%, not 18%, and 2.5 points more variable cost from 2029. Effect: -1.03, top 24.00.
2. **JUDGMENT, too high. Odds of 31 / 34 / 35 look too kind for that bull.** I would use 33 / 37 / 30. Effect: -1.18, top 23.80. For fairness: Basler's own booms support the model. Five years after 2017 and 2021, sales were up 1.8 and 1.4 times, so both count as bull growth. But the market value five years later was 1.41 and 0.46 times the start. Sales growth did not pay when the multiple fell.
3. **JUDGMENT, too low. Base sales of 309M in 2031 are only 4% above 2026.** The base takes a market of USD 7.8bn, halfway between Interact (May 2026, 7.2% a year) and Yole (2024, about 2%). The newer source and management's own 7% to 8% deserve more weight. Fix: add about 2.5 points of growth in 2029 to 2031, with costs growing alongside, so sales reach 330M. Effect: +0.36.
4. **JUDGMENT, too low. The bear ends at 0.57 of today's price. The record's row is 0.66 to 0.72.** Fix: 2031 sales of 230M, not 202M, at a 5% margin. That gives 15.5, or 0.66. Effect: +0.23. The other way: the 27 bear booms in our own sample ended at 0.61 times boom sales in the middle. The model uses 0.68. So the bear's sales are mild and its price is harsh. Do not lift it above the row.
5. **ERROR in what it tells the reader. The chance of losing half is given as 10%.** The tool treats Basler as an earner because 2025 made money. It lost money in 2023 and 2024. Market value more than halved over five years from two of the last five possible year ends (2019: 0.35, 2021: 0.46). On the loss-maker table our own cases give 20% and the record 21%. Fix: say 15% to 20%. No effect on value.
6. **JUDGMENT, too high. The formula does not fit Basler at the top of a cycle.** On its own year ends 2017 to 2025 Basler sold at a middle 0.84 times the formula. The last three readings are 0.40, 0.41 and 0.48. The formula rests on US companies and gives 26 times profit in a year with above-average margins. Rule followed correctly, so I do not change it. With Basler's own gap of today, the value is 18.08 and the word Watch. With its own middle multiple since 2017 (3.3 times sales) in base and bull, 18.53 and Watch. The memo gives the first and should add the second.
7. **JUDGMENT, both ways. The peer factor is soft.** Seven European names sell at a middle 0.67 of the formula, the other nine at 1.26. The European group alone cuts multiples by 10%, right at the flip point of 11%. My own seven gave 1.32, which adds 13%. The 16-name middle of 0.93 is a fair choice. Say how wide it is.
8. **MISSING FACT, risk understated. Currency helped 2026.** The nine-month report says favorable moves against the dollar and the yuan supported profitability, with no figure. The memo names the duty refund and the software rule only. Fix: one line under "What does Basler really earn?".
9. **MISSING FACT, risk understated. AI data center demand is mostly China demand.** Management said this field is "highly linked to China" ([Q4 2025 call](https://stockanalysis.com/quote/etr/BSL/transcripts/415576-q4-2025/)). The memo lists it as new demand and lists China apart. They are largely one risk.
10. **PRESENTATION. One claim has no source I could find.** "Its parent dropped the plan to list it in December" (Hikrobot). It has no link in the memo and is not in the dossier, spot check or model file. Source it or cut it. I did not check it on the web, so it may be true.
11. **PRESENTATION. "Start buying" sits beside a value 15% below the price.** The rule allows it. The first line should say that the price is above fair value and that the word uses the high end of the range.

**Not faults:** the value of the cases adds up (45 / 45 / 10). Leases are treated the same way as spending and as debt. Tax, working capital and the balance sheet tie. New shares do not create value. Dividends left out cost about 0.10, as the memo says. There is no pay in shares to speak of. The sell triggers do not fire in the base case.

## Inputs checked against the company's own reports

I downloaded and read these on 26 December 2026.

| Input | Model | Report | Source |
|---|---|---|---|
| Sales, nine months 2026 | 227.4 | 227.4 | [Q3 2026](https://irpages2.eqs.com/Download/Companies/basler/Quarterly%20Reports/DE0005102008-Q3-2026-EQ-E-00.pdf), p2 |
| Orders, nine months | 278.6, +62% | same | p2 |
| Operating profit, nine months | 51.12 | 51.119 | p12, p24 |
| Gross margin, nine months and Q3 | 52.9%, 55.4% | same | p2, p11 |
| One-offs in Q3 | 3.2 points | 3.2 points | p12 |
| Order book | 100.5 | 100.5 | p4 |
| Guidance for 2026 | 295 to 300, 17.5% to 19.5% | same | p8 |
| Cash | 43.791 | 43.791 | p26 |
| Long bank debt; leases | 27.686; 17.626 | 27.686; 14.804 + 2.822 | p27 |
| Net cash, company measure | 6.6 | 6.6 | p2 |
| Shares outstanding | 30,757,530 | 30,757,530 | p2 |
| German industry, orders and sales | +33%, +14% | same | p6 |
| China sales 2025 and 2024 | 58.8, 42.7 | 58.843, 42.709 | [Annual report 2025](https://irpages2.eqs.com/Download/Companies/basler/Annual%20Reports/DE0005102008-JA-2025-EQ-E-00.pdf), p94 |
| Development on balance sheet, written off, 2025 | 8.2, 8.1 | 8.2, 8.1 | same, research section |
| Operating profit 2022 and 2023 | 28.9, -21.9 | 28.930, -21.902 | [Annual report 2023](https://irpages2.eqs.com/Download/Companies/basler/Annual%20Reports/DE0005102008-JA-2023-EQ-E-00.pdf) |
| Average shares 2021, before the split | 9,971,231 | same | [Annual report 2021](https://irpages2.eqs.com/Download/Companies/basler/Annual%20Reports/DE0005102008-JA-2021-EQ-E-00.pdf), p60 |

**No input error found.** The 50M of extra order book is in the [Q3 call](https://stockanalysis.com/quote/etr/BSL/transcripts/664384-q3-2026/). Peers: I pulled seven of the 16 again from StockAnalysis. EV/sales match within 1%, growth within about one point.

## How much of 2026 is cycle

Sales rise by about 74M in 2026.

- About 17M is normal growth, at management's 7% to 8% a year.
- German peers grew 14%. The extra 6 points or so, about 14M, looks like the industry's cycle.
- The rest, about 43M, is Basler doing better than its peers. Some is real share. Some is China and electronics, which swing most. The company does not split it. The chief executive was asked and gave no number.
- Of the 107M rise in orders, about 50M is timing, by management's own count.

**My estimate: half to two thirds of the 2026 growth is cycle.** The model's base gives back 48M of the 74M by 2028, or 64%. That is at the harsh end of my range, but fair.

## China

- **Share:** 23% of sales in 2024, 26% in 2025, 28% in nine months of 2026, worked from a chart.
- **Rivals:** Hikvision's robot unit, mostly Hikrobot, sold RMB 4.03bn in the first half of 2026, up 28% ([Sina](https://cj.sina.com.cn/articles/view/7950358917/1d9e0d98502001f4q2), 27 July 2026). OPT grew 38% over the last year ([StockAnalysis](https://stockanalysis.com/quote/sha/688686/financials/), read 26 December 2026). Basler's own report speaks of "intense competitive pressure" and rivals "pursuing a low-price strategy" (annual report 2025, risk section).
- **Test:** if China sales halve after 2028, the value is 16.40 and the word Watch. The base already keeps China almost flat after 2028. That is right.
- **MISSING:** Chinese camera prices after mid 2023.

## News after the research date

One search on 26 December 2026. **Nothing that changes the value.** The dossier is dated 24 December, so little could be newer.

- 17 December: shares up 4.7% to 24.45 with no company news. The article puts it down to a rise in chip stocks ([aktiencheck](https://aktiencheck.de/artikel/warum-steigt-basler-aktie-heute-17-dezember-2026)). This is older than our price.
- A notice on a new employee board member carries "2026" in its text, but was published on 16 December 2025 ([finanzen.net](https://www.finanzen.net/nachricht/aktien/eqs-news-change-of-employee-representative-on-the-supervisory-board-of-basler-ag-15361202)). Not news.
- The share moved 4% to 9% on many days in late November and December with chip stocks ([list](https://aktiencheck.de/artikel/basler-news-aktuell)). The top of the range is 7% away. The word can flip on an ordinary day.

## Does it belong on the frontier list? No

- Ten times today's sales is about 3bn euros. The whole market is USD 5.9bn, and 8.3bn in 2030 ([Wiley](https://www.wileyindustrynews.com/en/news/global-machine-vision-market-set-to-grow-to-8-3-billion-dollars-by-2030), 26 May 2026).
- My bull grows 12% a year from 2026 to 2031, ours 9.7%. The list asks for 15%.
- No robot or 3D sales figure is given. Two to three times in ten years is a fair good outcome.

Keep it off. A printed 3D or robot figure above about 10% of sales would reopen the question.

## The five changes I would make

| Change | Effect on value | Top of range |
|---|---|---|
| 1. Odds 33 / 37 / 30 | -1.18 | 23.80 |
| 2. Bull long-run margin 16%, not 18% | -1.03 | 24.00 |
| 3. Base sales 330M in 2031 | +0.36 | 25.77 |
| 4. Bear at its row, 0.66 of today | +0.23 | 25.59 |
| 5. Chance of losing half 15% to 20%, not 10% | none | none |
| All together | -1.42 | 23.60 |

## End

**Value 19. Start buying 16.5 to 25. Word: Start buying, small position only. How sure: 55%.** The other 45% is nearly all Watch.

**The one fact that would flip it:** orders for the second quarter of 2027, due 4 August 2027. Under about 68M, the range falls to about 14 to 20 and the word is Watch.
