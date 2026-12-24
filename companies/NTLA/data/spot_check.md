# NTLA spot check, 2026-12-24

Fifteen key inputs, read back from the workbook inputs and compared with the filing or source page. US$ millions unless stated. All match, allowing for rounding.

| Input | In the model | In the source | Source |
|---|---|---|---|
| Shares outstanding, 30 Oct 2026 (m) | 140.358512 | 140,358,512 | https://www.sec.gov/Archives/edgar/data/1652130/000119312526470525/d150437ds3asr.htm |
| Options (m) and average strike | 5.70049 at 36.57 | 5,700,490 at 36.57 | https://www.sec.gov/Archives/edgar/data/1652130/000119312526449862/R20.htm |
| Unvested stock units (m) | 6.298156 | 6,298,156 | same page |
| Unbooked cost of those units | 50.6 | 50.6, over 1.75 years | same page |
| Cash and marketable securities, 30 Sep 2026 | 614.807 | 614.8 (156.098 + 318.012 + 140.697) | https://www.sec.gov/Archives/edgar/data/1652130/000119312526448673/ntla-ex99_1.htm and XBRL |
| Term loan: principal, exit fee, carried | 75.0, 3.563, 73.731 | 75.0, 3.563, 73.731 | https://www.sec.gov/Archives/edgar/data/1652130/000119312526449862/R19.htm |
| Total equity, 30 Sep 2026 | 613.089 | 613.089 | XBRL, 10-Q 0001193125-26-449862 |
| Revenue, R&D, G&A, 3Q26 | 7.2, 83.3, 46.1 | 7.2, 83.3, 46.1 | https://www.sec.gov/Archives/edgar/data/1652130/000119312526448673/ntla-ex99_1.htm |
| Net loss, 3Q26 | -127.485 | -127.5 | same release |
| Stock compensation, 3Q26 | 14.396 | 14.396 | https://www.sec.gov/Archives/edgar/data/1652130/000119312526449862/R20.htm |
| Outside trial cost, 3Q26: nex-z, lonvo-z | 21.449, 10.216 | 21.449, 10.216 | 10-Q segment note, 0001193125-26-449862 |
| Lonvo-z FDA decision date | 10 March 2027 | March 10, 2027; priority review; no advisory meeting planned | company release, 8 September 2026, listed in research.md section B |
| Eplontersen heart trial: all, on stabiliser, off | 0.89, 1.14, 0.71 | 0.89 (0.73 to 1.09), 1.14 (0.85 to 1.53), 0.71 (0.54 to 0.93) | https://www.ajmc.com/view/eplontersen-misses-attr-cm-end-point-shows-less-functional-decline |
| Vutrisiran heart trial: on tafamidis, off | 0.79, 0.67 | 0.79 (0.51 to 1.21), 0.67 (0.49 to 0.93) | listed on the NexzOdds tab |
| Hemgenix patients, July 2026 | 100 | "more than 100" worldwide | https://newsroom.csl.com/2026-07-24-Our-Continued-Commitment-to-the-Hemophilia-B-Community-An-Update-on-HEMGENIX-R-etranacogene-dezaparvovec-drlb-Supply-and-Patient-Access |

I also read the list of filings on data.sec.gov and the FMP list. They agree. There is no financing filing after the shelf of 20 November 2026. The latest filing seen is a Form 4 of 11 December.

## Corrections made to the dossier

- The 80% share of trial patients on a stabiliser comes from the second-quarter call, not the Jefferies talk.
- "A lot of resistance" at the top of the price range comes from the Morgan Stanley talk.
- The three stock unit types in the filing add to 6,290,156. The total is 6,298,156. The filing does not explain the other 8,000. I use the total.

- "Most payers may require other drugs first" was cited to the Jefferies talk. I could not find it there. It is now marked as not confirmed.

## Independent recalculation

`independent_check.py` works out the whole rNPV again in plain Python from the inputs alone. It covers the patient pool, all three drugs, go-or-stop tests, company costs, tax losses, all working capital and the choice to close.

- All three case values match the workbook to the cent at 9%, 11% and 13%. The workbook checks this at each build.
- It also works out the year-five share price: cash, loan, interest, tax, working capital and share count, quarter by quarter to 2028. All three cases match the workbook.
- `sensitivity.py` rebuilds the workbook for eight changes in a temporary copy. All eight match the second calculation to the cent in every case.
- **One part is not worked out in the workbook: the strict test.** The script draws the lonvo-z price, the heart trial odds and the nex-z price apart: 27 mixes in each case. The workbook shows the results as typed in from the script, on the rNPV tab, section I. The outcome odds, reruns and flip points are also typed in from the script. Checks fail if they go out of date.
- It raised nine odds and prices step by step in each of three cases, for the headline and the strict test. Value per share fell in none of the 54 tests.

It checks the arithmetic, not the assumptions.

## Plugs in the history

- **Other operating items** is zero in every period: revenue less R&D less G&A equals the reported operating loss.
- **Interest income and other** is pretax income less operating income. It includes gains and losses on shares held. That is why 3Q26 shows -4.5: it holds a 10.4 unrealised loss.
- **Debt and other financing** and **securities and other investing** are what is left after the tagged lines. The Hist tabs show 0.3 a year of acquisitions in 2022 to 2024. I did not trace that. It has no effect on value.
- **Restricted cash** of 15.4 is left out of cash.
