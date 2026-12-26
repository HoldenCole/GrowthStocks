# PODD: rules and inputs, written before the first run

## Rules fixed before any value was seen (25 December 2026)

1. **Odds count.** US filers with a device industry code (3841, 3842, 3843, 3844, 3845, 3851). Start: the first fiscal year with sales of $1bn to $7bn after three years of growth of at least 15% a year. If fewer than 12 companies qualify, the lower size line drops to $500m. End: five fiscal years later, or the last report before a sale (at least three years later if still filing). A third of the cash paid for deals is taken off final sales. Bankrupt counts as bear.
2. **What makes a case.** Five-year sales growth. Under 5.5% a year is bear, 5.5% to 12% is base, 12% or more is bull. One rule moves a company, and only for losses: a company still losing money at the end cannot be bull.
3. **Moved lines.** The count is run again with every qualifying start year, with other size and growth starts, and with both cut lines moved by 1.5 points.
4. **Leaders who met their first real rival** are a second list. It sets price and share, not the odds.
5. **Year-5 and year-10 multiples.** Halfway between what the case's own later cash flows are worth and what device peers fetch today at that growth and margin, losers in. Peers trade on EBITDA after stock pay, so I convert.
6. **Share price path** for the buyback: runs through each case's own 2031 and 2036 share prices.
7. **Terminal margin** equals the case's own 2036 margin, rounded.
8. **Growth test.** The list asks for 15% a year for five years in the bull. I report the result and do not bend the bull to pass.
9. **Big idea.** Counts only if it is larger than the bull (1.5 times or more), sourced, and not already in the bull. If not, it is sized and shown without odds.
10. **EOFlow award:** no value. The appeals court reversed it on 28 May 2026 and refused a rehearing on 19 October 2026.

## Odds count, done before any value was seen

18 companies (data/processed/odds_rule.csv, made by odds.py). Result: bear 50%, base 22%, bull 28%. The $1bn floor gave 10, so the floor dropped to $500m as the rule says. Two companies left out by name: Insulet itself, and Enovis, which was the pump and welding group Colfax at its start year. Moved lines are in odds_moves.csv: bear runs from 27% to 60%, bull from 20% to 40%.

I looked at two reasons to change it and kept it. Five of the bear companies had grown by merging, partly for shares, which the cash test misses; Insulet has not. Against that, of the 13 whose next year grew under 15%, only one became bull, and Insulet's own 2027 guide is about 12%. They pull in opposite ways.

A second list, eleven leaders who met a first real rival (data/processed/leader_cases.csv), gives 45 / 18 / 36.

## Inputs as they stood before the first run

The share price path, exit multiples and terminal margins below are placeholders. Rules 5, 6 and 7 replace them after the first run. Everything else was final when the first run was made; later changes are listed further down.

| Input | Values | Why | Source |
|---|---|---|---|
| Months in the column (#) | 3, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12 | The FY26 column holds only the fourth quarter | n/a |
| New US type 1 users (000) (000) | **Bear** 16.3, 54, 47, 42, 40, 39, 38, 38, 38, 38, 38; **Base** 16.3, 60, 57, 57, 58, 59, 60, 61, 62, 63, 64; **Bull** 16.3, 68, 70, 73, 76, 79, 81, 83, 84, 85, 86 | Three rivals and falling reviews: starts drop by 40% in four years, as Medtronic's and Tandem's did when a better pump came / About 67 in 2026, and type 1 starts were "flattish to down" before rivals came. Management's low view for 2027 has starts flat to down and a mid-single-digit share loss. I take 10% off in 2027 and 5% in 2028. After that more people moving to pumps offsets lost share / Omnipod 6 holds share near today's, and pump use rises to 60% | UserBuild and LeaderCases tabs; https://stockanalysis.com/stocks/podd/transcripts/724970-q3-2026/ (secondary transcript); Wells Fargo conference, Sept to Dec 2026 (secondary transcript, research.md) |
| US type 1 users lost a year (%) | **Bear** 0.1, 0.115, 0.125, 0.125, 0.12, 0.115, 0.115, 0.115, 0.115, 0.115, 0.115; **Base** 0.1, 0.105, 0.105, 0.105, 0.105, 0.105, 0.105, 0.105, 0.105, 0.105, 0.105; **Bull** 0.1, 0.1, 0.1, 0.095, 0.095, 0.09, 0.09, 0.09, 0.09, 0.09, 0.09 | Users now have somewhere else to go without a tube / "About 10%", very steady, with no tubeless rival on sale. I add half a point / Omnipod 6 keeps people | https://stockanalysis.com/stocks/podd/transcripts/724970-q3-2026/ (secondary transcript) |
| New US type 2 users (000) (000) | **Bear** 12, 45, 41, 39, 39, 40, 40, 40, 40, 40, 40; **Base** 12, 53, 60, 67, 74, 80, 84, 87, 90, 92, 94; **Bull** 12, 62, 80, 101, 122, 140, 152, 160, 165, 168, 170 | MiniMed sells the first pump that needs no meal input, holding 300 units. Insulet's own is late or disappoints / About 52 in 2026. Flat in 2027 while rivals arrive and only better patients are signed up. The no-input system launches late in 2028. Starts then grow 10% a year, slowing. In 2031 Insulet has 9% of all 2.2m people / The no-input pump works at family doctors. Starts more than double by 2031 | UserBuild and Market tabs; https://stockanalysis.com/stocks/podd/transcripts/724970-q3-2026/ (secondary transcript) |
| US type 2 users lost a year (%) | **Bear** 0.275, 0.32, 0.33, 0.33, 0.32, 0.32, 0.32, 0.32, 0.32, 0.32, 0.32; **Base** 0.275, 0.275, 0.27, 0.265, 0.26, 0.255, 0.25, 0.25, 0.25, 0.25, 0.25; **Bull** 0.275, 0.25, 0.22, 0.2, 0.19, 0.18, 0.175, 0.17, 0.17, 0.17, 0.17 | The rate moves toward the top of the 20% to 40% range / Never disclosed. Baird says 25% to 30%; the company says more than double type 1 but not as high as 40%. It improves slowly, since most leave in the first 90 days and sales staff are now paid to keep them / A pump without meal input is easier to live with | Wells Fargo conference, Sept to Dec 2026 (secondary transcript, research.md) |
| New users abroad (000) (000) | **Bear** 20, 68, 59, 53, 51, 50, 50, 50, 50, 50, 50; **Base** 20, 81, 82, 83, 85, 87, 88, 89, 90, 91, 92; **Bull** 20.5, 92, 104, 115, 124, 132, 138, 142, 145, 147, 148 | The move to Omnipod 5 is done and tenders favour cheaper pumps / About 85 in 2026 (follows from users up about a quarter). The switch to Omnipod 5 is 80% done and new countries are smaller, so starts hold near 80 to 90 while pump use goes from 25% to about 36% / Middle East, Canada, Australia and type 2 approval in Europe | UserBuild and Market tabs; https://stockanalysis.com/stocks/podd/transcripts/724970-q3-2026/ (secondary transcript) |
| Users abroad lost a year (%) | **Bear** 0.1, 0.11, 0.12, 0.12, 0.115, 0.115, 0.115, 0.115, 0.115, 0.115, 0.115; **Base** 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1; **Bull** 0.1, 0.095, 0.095, 0.095, 0.09, 0.09, 0.09, 0.09, 0.09, 0.09, 0.09 | All-user retention is about 90% | Q1 2026 call (secondary transcript) |
| Type 1 starts lost to cell therapy (%) | **Bear** 0, 0, 0, 0, 0.005, 0.01, 0.015, 0.02, 0.03, 0.035, 0.04; **Base** 0, 0, 0, 0, 0, 0, 0.005, 0.01, 0.015, 0.02, 0.0225; **Bull** 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0 | Threats tab: odds times effect in 2036, reached in even steps | Threats tab |
| Type 2 starts lost to GLP-1 and other drugs (%) | **Bear** 0, 0.01, 0.03, 0.05, 0.07, 0.09, 0.11, 0.12, 0.13, 0.14, 0.15; **Base** 0, 0, 0.01, 0.02, 0.03, 0.04, 0.05, 0.06, 0.07, 0.08, 0.09; **Bull** 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0 | Threats tab: odds times effect in 2036, reached in even steps | Threats tab |
| US net revenue per type 1 user a month ($) | **Bear** 490, 427.8, 402.132, 382.025, 370.565, 363.153, 359.522, 355.927, 352.367, 348.844, 345.355; **Base** 490, 441.6, 428.352, 415.501, 407.191, 399.048, 393.062, 389.131, 385.24, 381.388, 377.574; **Bull** 490, 448.5, 444.015, 439.575, 437.377, 435.19, 435.19, 435.19, 435.19, 435.19, 435.19 | Pharmacy managers play four makers against each other. Down 7%, 6% and 5%, then less: 21% by 2031 / 460 for 2026 as a whole (UserBuild); the fourth quarter is always higher. Down 4% in 2027: half is the lower level reached in Q3 and Q4, half new contracts. Then 3%, 3%, 2%, 2%. That is 13% by 2031, with rebates near 35% of gross. Rebates already rose from 23.1% to 25.4% in 2025, before rivals / Down 2.5% in 2027, then 1% or less, as Align | LeaderCases tab; PriceGap tab; Form 10-K, FY25 (facts.csv) |
| Net revenue per user abroad a month ($) | **Bear** 326, 340.56, 333.749, 327.074, 322.168, 317.335, 314.162, 311.02, 307.91, 304.831, 301.783; **Base** 326, 344, 340.56, 337.154, 333.783, 330.445, 327.141, 323.869, 320.63, 317.424, 314.25; **Bull** 326, 350.88, 350.88, 350.88, 350.88, 350.88, 350.88, 350.88, 350.88, 350.88, 350.88 | Tenders push 2% a year off / 344 for 2026, up from 314 as users moved to Omnipod 5 and the dollar fell. That move is 80% done. Flat in 2027, then down 1% a year. Currency held / The last move to Omnipod 5 adds 2%, then flat | UserBuild tab |
| Drug Delivery sales ($m) | 5.9, 20, 18, 0, 0, 0, 0, 0, 0, 0, 0 | Guide for 2026: down 40%. The Amgen contract ends in December 2028 | Form 10-K, FY25 (facts.csv); https://www.sec.gov/Archives/edgar/data/0001145197/000114519726000190/podd2026-09x30ex991.htm |
| Cash cost of pods per user a month ($) | **Bear** 101, 100, 101.5, 102.5, 103, 103, 103, 103, 103, 103, 103; **Base** 101, 98, 97.5, 96.5, 95.5, 94.5, 93.5, 92.5, 91.5, 90.5, 89.5; **Bull** 101, 97.5, 95.5, 93.5, 91.5, 90, 88.5, 87, 85.5, 84, 82.5 | Lines run below capacity / 583 of cash cost in nine months of 2026 without the recalls, on 652,000 users, is about 99. More machines take it down 1% a year. Type 2 users need more insulin and more pods, which works the other way / Scale and Costa Rica | accounts.csv: cost of sales 681.7 less recalls 38.5, depreciation about 57 and stock pay 3; Form 10-Q, 30 Sep 2026 (facts.csv) |
| Cash cost of Drug Delivery (%) | 0.6, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6 | Not disclosed. Contract work, so a lower margin | Judgment |
| Research and development (cash) ($m) | **Bear** 88, 370, 370, 350, 335, 325, 320, 320, 320, 320, 320; **Base** 88, 375, 395, 412, 428, 443, 457, 470, 483, 495, 507; **Bull** 88, 385, 425, 465, 505, 545, 585, 625, 660, 695, 730 | Programmes are cut from 2029 / 91.6 in Q3 2026, about 86 without stock pay and depreciation. The company plans at least 1,000 over 2026 to 2028, and is above that pace. Up 5% in 2028, then 3% to 4% / More systems and more countries | Form 10-Q, 30 Sep 2026 (facts.csv); Investor Day, Nov 2025 |
| Selling, general and administrative (cash) (%) | **Bear** 0.411, 0.4, 0.402, 0.4, 0.396, 0.392, 0.39, 0.39, 0.39, 0.39, 0.39; **Base** 0.411, 0.396, 0.394, 0.392, 0.39, 0.388, 0.386, 0.384, 0.382, 0.381, 0.38; **Bull** 0.411, 0.392, 0.387, 0.382, 0.377, 0.372, 0.368, 0.364, 0.361, 0.358, 0.355 | Three rivals mean more spending per user. Cuts follow lost sales / 39.4% in nine months of 2026 (1,012.8 less stock pay 49 and depreciation 16); about 40% for the year with the usual heavy fourth quarter. It was 44% of sales in 2024 and 43% in 2025 as reported. The gain slows, because falling prices take sales but not work / Half a point a year | Form 10-Q, 30 Sep 2026 (facts.csv) |
| Recalls and a possible sales stop ($m) | **Bear** 11.5, 70, 40, 25, 20, 20, 20, 20, 20, 20, 20; **Base** 11.5, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16; **Bull** 11.5, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10 | A third correction and an FDA warning letter in 2027 / 38.5 booked of about 50 for the two corrections of 2026. Then the expected yearly cost on the Safety tab / Fewer faults | Safety tab; Form 10-Q, 30 Sep 2026 (facts.csv) |
| Stock compensation as % of revenue (%) | **Bear** 0.026, 0.026, 0.026, 0.028, 0.028, 0.028, 0.028, 0.028, 0.028, 0.028, 0.028; **Base** 0.026, 0.026, 0.025, 0.025, 0.024, 0.024, 0.023, 0.023, 0.023, 0.023, 0.023; **Bull** 0.026, 0.025, 0.024, 0.023, 0.022, 0.021, 0.02, 0.02, 0.02, 0.02, 0.02 | 81.8 in the last four quarters is 2.6% of sales | Form 10-Q, 30 Sep 2026 (facts.csv) |
| Capex, with software ($m) | **Bear** 123, 250, 200, 160, 140, 130, 130, 130, 130, 130, 130; **Base** 123, 265, 265, 255, 250, 258, 265, 270, 275, 280, 285; **Bull** 123, 290, 320, 335, 350, 370, 390, 405, 420, 430, 440 | Costa Rica is built, then little growth to serve / 127 in nine months, and the company says the year will be higher than 2025 (211 with software); its free cash flow guide of 275 needs about 250. Costa Rica opens in 2029. Then about 5.5% of sales. Each year holds 10 for cloud software, which the accounts book as other assets / More lines for a million and a half users | Form 10-Q, 30 Sep 2026 (facts.csv); https://stockanalysis.com/stocks/podd/transcripts/724970-q3-2026/ (secondary transcript) |
| Depreciation rate (%) | 0.108, 0.11, 0.112, 0.115, 0.115, 0.115, 0.115, 0.115, 0.115, 0.115, 0.115 | 25 a quarter on 919 of plant is 10.9% a year. It rises a little when Costa Rica starts | Form 10-Q, 30 Sep 2026 (facts.csv) |
| Amortization of intangibles ($m a year) | 3.2, 13, 13, 13, 13, 13, 13, 13, 10, 5, 0 | 114.8 of intangibles, about 3 a quarter | Form 10-Q, 30 Sep 2026 (facts.csv) |
| Interest earned on cash (%) | 0.029, 0.027, 0.027, 0.027, 0.027, 0.027, 0.027, 0.027, 0.027, 0.027, 0.027 | 4.1 in Q3 2026 on 560 of average cash is 2.9% a year | Form 10-Q, 30 Sep 2026 (facts.csv) |
| Share price path used for the buyback (multiple of today) (x) | **Bear** 1, 0.64, 0.451, 0.496, 0.545, 0.6, 0.627, 0.656, 0.686, 0.717, 0.75; **Base** 1, 0.978, 1.052, 1.157, 1.273, 1.4, 1.532, 1.677, 1.836, 2.01, 2.2; **Bull** 1, 1.407, 2.179, 2.397, 2.636, 2.9, 3.234, 3.606, 4.021, 4.484, 5 | Rule: half way to the case's own line in 2027, on it from 2028. The line is the 2031 price brought back at 10% a year, then on to the 2036 price | Judgment |
| Receivables as % of revenue (%) | **Bear** 0.216, 0.21, 0.205, 0.205, 0.205, 0.205, 0.205, 0.205, 0.205, 0.205, 0.205; **Base** 0.216, 0.21, 0.205, 0.205, 0.205, 0.205, 0.205, 0.205, 0.205, 0.205, 0.205; **Bull** 0.216, 0.21, 0.205, 0.205, 0.205, 0.205, 0.205, 0.205, 0.205, 0.205, 0.205 | 21.6% of the last four quarters at Q3 2026, 19.1% at end 2025. It rose as three wholesalers pay later | Form 10-Q, 30 Sep 2026 (facts.csv) |
| Inventory as % of revenue (%) | **Bear** 0.175, 0.18, 0.18, 0.175, 0.175, 0.175, 0.175, 0.175, 0.175, 0.175, 0.175; **Base** 0.172, 0.168, 0.165, 0.165, 0.165, 0.165, 0.165, 0.165, 0.165, 0.165, 0.165; **Bull** 0.172, 0.165, 0.16, 0.16, 0.16, 0.16, 0.16, 0.16, 0.16, 0.16, 0.16 | 17.3% at Q3 2026, 16.7% at end 2025. About eight months of cost | Form 10-Q, 30 Sep 2026 (facts.csv) |
| Other current assets and contract costs as % of revenue (%) | 0.085, 0.085, 0.085, 0.085, 0.085, 0.085, 0.085, 0.085, 0.085, 0.085, 0.085 | 8.5% at Q3 2026: prepaid 216 and sales commissions 56 | Form 10-Q, 30 Sep 2026 (facts.csv) |
| Payables as % of revenue (%) | 0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.045 | 5.1% at Q3 2026, 2.8% at end 2025 | Form 10-Q, 30 Sep 2026 (facts.csv) |
| Contract liabilities as % of revenue (%) | 0.005, 0.005, 0.005, 0.005, 0.005, 0.005, 0.005, 0.005, 0.005, 0.005, 0.005 | 0.5% | Form 10-Q, 30 Sep 2026 (facts.csv) |
| Accrued and other current liabilities as % of revenue (%) | 0.2, 0.2, 0.2, 0.2, 0.2, 0.2, 0.2, 0.2, 0.2, 0.2, 0.2 | 19.4% at Q3 2026, 21.1% at end 2025. A third is rebates owed | Form 10-Q, 30 Sep 2026 (facts.csv) |
| Term loan repaid ($m) | 1.2, 4.7, 4.7, 4.7, 4.7, 448, 0, 0, 0, 0, 0 | 1% a year, the rest due 2031, paid from cash | Form 10-Q, 30 Sep 2026 (facts.csv) |
| Interest rate: term loan (%) | 0.0525, 0.0525, 0.0525, 0.0525, 0.0525, 0.0525, 0.0525, 0.0525, 0.0525, 0.0525, 0.0525 | SOFR plus 1.75%; 460 swapped to 3.47% plus 1.75% | Form 10-Q, 30 Sep 2026 (facts.csv) |
| Senior notes repaid ($m) | 0, 0, 0, 0, 0, 0, 0, 441.4, 0, 0, 0 | Due April 2033, paid from cash | Form 10-Q, 30 Sep 2026 (facts.csv) |
| Interest rate: senior notes (%) | 0.068, 0.068, 0.068, 0.068, 0.068, 0.068, 0.068, 0.068, 0.068, 0.068, 0.068 | 6.5% coupon plus costs | Form 10-Q, 30 Sep 2026 (facts.csv) |
| Equipment and plant loans repaid ($m) | 1, 20, 29, 0, 0, 0, 0, 0, 0, 0, 0 | Both due 2028 | Form 10-Q, 30 Sep 2026 (facts.csv) |
| Interest rate: equipment and plant loans (%) | 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06 | My estimate | Judgment |
| Buybacks ($m) | **Bear** 400, 150, 100, 100, 100, 0, 100, 0, 100, 150, 150; **Base** 400, 300, 350, 350, 400, 200, 450, 250, 650, 700, 700; **Bull** 400, 350, 365, 450, 550, 350, 850, 650, 1200, 1300, 1400 | Only part of the plan is used / About 400 planned for Q4 2026. 1,115 is approved to the end of 2028. After that most free cash flow, less the loan due in 2031 and the notes due in 2033 / Most free cash flow | https://stockanalysis.com/stocks/podd/transcripts/724970-q3-2026/ (secondary transcript); https://www.sec.gov/Archives/edgar/data/0001145197/000114519726000190/podd2026-09x30ex991.htm |
| Probability (%) | 0.5 / 0.22 / 0.28 | Count of 18 device makers from a rule written first, failures in: 50% ended under 5.5% growth a year, 22% between, 28% at 12% or more. Eleven leaders who met a first rival split 45 / 18 / 36 | OddsRule tab; https://data.sec.gov/api/xbrl/frames/ |
| Type 2 revenue per user against type 1 (%) | 0.9 / 0.9 / 0.9 | Not disclosed. 60% of type 2 is Medicare or Medicaid, against about 40% for type 1. In 2027 rivals' prices are the same for both | UserBuild tab |
| US net revenue per type 1 user a month, all of 2026 ($) | 460 | What 2026 sales need: see UserBuild | UserBuild tab |
| Discount rate (%) | 0.1 | 10-year Treasury 5.03% plus about 5 points. The same in every case and for every company on the list: risk sits in the cases. Beta is 1.06 | US Treasury 2026-12-23 |
| Terminal growth (%) | 0.01 / 0.025 / 0.03 | People with diabetes grow 1% to 2% a year; price falls a little | Judgment |
| Terminal operating margin (after stock comp) (%) | 0.09 / 0.2 / 0.27 | Rule: each case's own 2036 margin, rounded | Judgment |
| Return on new capital after year 10 (%) | 0.1 / 0.15 / 0.2 | Base sales need about $1 of capital for each $2.5 of sales | Judgment |
| Tax rate (%) | 0.21 | 20.0% in nine months of 2026; the company guides to 20% to 20.5%. I add half a point for less Malaysian relief later | Form 10-Q, 30 Sep 2026 (facts.csv) |
| Minimum annual cash tax (state, foreign) ($m) | 0 | Inside the rate | Judgment |
| Tax losses and credits left, as losses ($m) | 210 | Deferred tax asset of 82 at end 2025 less about 38 used in 2026 is 44 of tax, or 210 of income at 21%. The company pays nearly full cash tax after 2027 | Form 10-K, FY25 (facts.csv) |
| Share of depreciation in cost of revenue (%) | 0.7 | My estimate: mostly plants and lines | Judgment |
| Share of depreciation in R&D (%) | 0.1 | My estimate | Judgment |
| Share of amortization in cost of revenue (%) | 0.3 | My estimate | Judgment |
| Share of stock comp in cost of revenue (%) | 0.05 | My estimate | Judgment |
| Share of stock comp in R&D (%) | 0.15 | My estimate | Judgment |
| Minimum cash before the model issues shares ($m) | 100 | A 750 credit line is unused | Form 10-Q, 30 Sep 2026 (facts.csv) |
| Other claims and assets ($m) | -11.6 | Debt is carried at 962.2 after 11.6 of costs not yet written off, so 973.8 is owed. Operating leases (51.9) are left out because rent is in costs. EOFlow: nothing | Form 10-Q, 30 Sep 2026 (facts.csv) |
| Exit multiple basis (1 = EBITDA before stock comp, 2 = sales) (#) | 1 / 1 / 1 | All cases make money | Judgment |
| Year-5 EV / EBITDA (x) | 8 / 11.5 / 15 | Rule on ExitCheck: halfway between the case's own later cash flows and peers of the same growth, losers in | ExitCheck tab; StockAnalysis statistics pages, 25 Dec 2026, data/raw/peers_stockanalysis_2026-12-25.csv |
| Year-5 EV / sales (not used) (x) | 1 / 2 / 4 | Not used | Judgment |
| Year-10 EV / EBITDA (x) | 8 / 11.5 / 13 | Same rule | ExitCheck tab; StockAnalysis statistics pages, 25 Dec 2026, data/raw/peers_stockanalysis_2026-12-25.csv |
| Year-10 EV / sales (not used) (x) | 1 / 2 / 4 | Not used | Judgment |
| Dividends per share ($) | 0 | None | Judgment |
| Premium a buyer pays (%) | 0.3 | Middle of listed health-care bids in the XVIVO work was 33%. Hologic was 46% over the price before the news | companies/XVIVO; Deals tab |
| Weight: DCF (%) | 0.43 | Equal weight with the year-5 exit | Judgment |
| Weight: year-5 exit value (%) | 0.43 | As above | Judgment |
| Weight: company-specific (sale of the company) (%) | 0.14 | Chance of a sale within five years: about half the record of 28% | Deals tab |
| Opening plant ($m) | 918.6 | Balance sheet 30 Sep 2026 | Form 10-Q, 30 Sep 2026 (facts.csv) |
| Opening debt: term loan (after costs) ($m) | 470.8 | Principal 473.8 | Form 10-Q, 30 Sep 2026 (facts.csv) |
| Opening debt: senior notes (after costs) ($m) | 441.4 | Principal 450.0 | Form 10-Q, 30 Sep 2026 (facts.csv) |
| Opening debt: equipment and Costa Rica loans ($m) | 50.0 | 24.9 and 25.1 | Form 10-Q, 30 Sep 2026 (facts.csv) |
| US type 1 users, 30 Sep 2026 (000, my split) (#) | 355 | UserBuild: US users up about 18% in a year to about 433 | UserBuild tab |
| US type 2 users, 30 Sep 2026 (000, my split) (#) | 78 | Same | UserBuild tab |
| Users abroad, 30 Sep 2026 (000) (#) | 265 | All users up just over 20%, US in the high teens, so abroad up about a quarter | UserBuild tab |

## What changed after the first run, and why

The first run used placeholder multiples and price paths. It gave bear 49.71, base 130.67, bull 298.53, weighted 137.19 and **Start buying**. The word has not changed since on the published method.

| Change | Reason, true whichever way the value moves | Effect on weighted value |
|---|---|---|
| Recall and sales-stop cost from 16 to 21 a year in base, 10 to 12 in bull, 20 to 21 in bear | My own check failed: the Safety tab adds up to 20.7 a year | -0.20 |
| Sign of software spending in the history | It was taken off cash flow twice. History only | none |
| Multiples, terminal margins and price paths replaced by rules 5, 6 and 7 | Planned before the run. Six rounds until they settled | +0.58 |
| US price in Q4 2026: 484 / 490 / 495 by case, was 490 in all | The strict test needs sales to rise from bear to base to bull in every year. The three span the Q4 guide | -0.01 |
| Big idea: 62% of US type 2 users on a pump, was 55% | It had fewer users than my bull case, which makes no sense for a bigger idea | none, it is not counted |

**A later look at the odds.** I had two reasons to change the count that pull in opposite ways. I had not run them together. With both, 12 companies are left: 33 / 50 / 17, weighted value 128.4, still Start buying. I kept the rule as written.

## The February guide: odds by case

Good means a guide for 2027 total growth with a middle of 12% or more (about 3,710 of sales). The company said "modestly below the mid-teens". Its low end for the US (9%) with 20% abroad gives 12.3%. My chance of a good guide is 40% in bear, 55% in base and 80% in bull, so 54.5% in all. These three are my judgment. A guide is not proof: the first US guide for 2026 was 20% to 22%, and it was cut to 17% to 19% in August. That is why the bear figure is as high as 40%. The odds then move to 37 / 22 / 41 after a good guide and 66 / 22 / 12 after a weak one. The two average back to today's value.

## Spot checks against filings

Left: what the model uses. Right: the SEC's own data file for the company (shared/data/raw/facts_PODD.json), read again on 25 December 2026. US$ millions. The 10-Q is 0001145197-26-000192, the 10-K is 0001145197-26-000028.

| Input | Model | Filing | Form |
|---|---|---|---|
| Sales, nine months 2026 | 2,405.4 | 2,405.4 | 10-Q |
| Sales, 2025 | 2,708.1 | 2,708.1 | 10-K |
| Operating income, nine months 2026 | 441.6 (sum of quarters) | 441.5 | 10-Q |
| Operating income, 2025 | 473.8 | 473.8 | 10-K |
| Cost of sales, nine months 2026 | 681.7 | 681.7 | 10-Q |
| Selling and administration, nine months 2026 | 1,012.8 | 1,012.8 | 10-Q |
| Research, nine months 2026 | 269.4 | 269.4 | 10-Q |
| Stock pay, nine months 2026 | 61.5 | 61.5 | 10-Q |
| Cash from operations, nine months 2026 | 325.7 | 325.7 | 10-Q |
| Plant 113.9 plus software 13.1, nine months 2026 | 127.0 | 127.0 | 10-Q |
| Cash, 30 September 2026 | 584.4 | 584.4 | 10-Q |
| Debt after costs, 30 September 2026 | 962.2 | 962.2 | 10-Q |
| Inventory, 30 September 2026 | 552.1 | 552.1 | 10-Q |
| Equity, 30 September 2026 | 1,579.1 | 1,579.1 | 10-Q |
| Common shares, 27 October 2026 (m) | 69.371043 | 69.371043 | 10-Q cover |
| Tax rate, nine months 2026 | 20.0% | 81.7 / 408.9 = 20.0% | 10-Q |

## Plugs in the history

- Receivables for 2023 to the third quarter of 2025 are current assets less cash, inventory and prepaid items. The tag is missing in the data file.
- Sales for 2022 come from the total line. The tag the shared tool picks leaves out sales to a related party.
- Cash is the total with restricted cash. The shared tool counts it twice for this company.
- Other long-term liabilities are what is left after the reported lines.
- Diluted shares for the fourth quarters of 2024 and 2025 (74.0m and 70.6m) are my estimates. No filing gives them.

## Revision after the independent review: inputs settled before the rerun (25 December 2026)

Review text: `data/skeptic_raw.md`. Everything in this section was written before the new run.

**1. Bull margin (objection 1). Changed.** The odds stay a count of growth. The bull margin now comes from the same five companies that give the bull its 28%. One rule for all five: operating margin at the end less margin at the start, both without write-downs, closing costs and bought-in research, because my forecast has none. Data: `data/processed/bull_margin.csv`.

| Company | Start | End | Change, points |
|---|---|---|---|
| Abiomed | 26.5% | 24.9% (13.6% reported) | -1.6 |
| Align | 21.8% (15.3% reported) | 24.0% | +2.2 |
| Dexcom | -10.9% | 10.9% | +21.8 |
| Mindray | 19.0% | 14.6% | -4.4 |
| Penumbra | 8.7% | 10.4% (0.8% reported) | +1.8 |
| Average | | | +3.9 |

Insulet made 18.4% over the last four quarters. So the bull has 22.4% in 2031, not 25.7%. I use the average, not the middle (+1.8), because a value weighted by odds is an average. Dexcom gives most of the gain: without it the change is -0.5 and the bull margin 17.9%. That test goes in WhatIf. After year five only two of the five have four years or more on file: Align lost 6.5 points to 2022 and Dexcom gained 8.7 to 2025, so +1.1 on average. The bull has 23.5% in 2036, not 31.1%. In the cost lines: pods cost the same per user as in base, research is a tenth of sales, and selling costs take the rest: 37.7% of sales in 2031, near base.

**2. Base margin (objection 12). Not changed.** The same rule on the three base companies with data gives -4 points on average as reported (Intuitive -8, Tandem -22, Warby +18). The company guides to about +1 point a year and brokers have 23% in 2030. My base has +0.3 by 2031 and +1.7 by 2036. It sits between the two. Nothing says it is a point low by the record.

**3. Rebates owed (objection 2). Support for "higher rebates" raised from 1 point to 2.** Data: `data/processed/rebates_owed.csv`. The rebate share by quarter is not disclosed, so days use 25.4%, the share for 2025.

- Days owed ran at 98 to 108 from December 2024 to March 2026. Then 128 in June and 130 in September 2026. (September 2024: 120.)
- Rebates owed rose 91 in a year, from 184.0 to 275.4. Growth in sales at the same rate and days explains 27. If rebates took 2.1 points more of gross sales, which would explain the whole fall in sales per user, that adds 24. The last 40 can only be slower payment, about 17 more days. With 1 point, the split is 27, 11 and 53.
- If all of it were a higher rate, rebates would be 30.8% of gross and sales per user would be down about 7% more than growth in users explains. It fell 3%. So all of it cannot be rate.
- Slower payment fits the other side of the balance sheet: money owed to Insulet more than doubled in the same year (306.5 to 689.0). The 10-K says rebates are paid 30 to 90 days after the sale, and in some cases up to a year later.
- Price path: unchanged. The lasting part is already in the Q3 level that base starts from. Rebates took 0.4 points more of gross in 2024, 2.3 in 2025 and up to 2.1 in 2026. Base takes about 1.5 a year to 2031 (35% of gross), with 2.9 in 2027. If the whole jump were rate (5.4 points), 2027 would look like my bear (-7%).

**4. Odds (objection 4). Rule unchanged: 50 / 22 / 28.** Any one bull company left out gives 53 / 24 / 24. Any one bear left out gives 47 / 24 / 29. Any one base left out gives 53 / 18 / 29. WhatIf now shows each bull name left out, with its margin left out too. The leaders list used words, not the lines of the rule. By the lines, Myriad (4.7% a year) is bear: 55 / 9 / 36.

**5. The two odd rows (objection 3).** "Slow next year" used another method than the row beside it: it struck names off the list, while the other counted again. Both now count again with odds.py: 53 / 35 / 12 on 17 companies and 33 / 50 / 17 on 12.

**6. The February guide (objection 5).**

- Good line: a middle of 11.6% growth or more, about $3.69B. That is where my base (3,694) and brokers (3,693) sit.
- Chance: `data/processed/guide_record.csv`. In ten years with a broker figure (2016 to 2026 without 2018), the middle of Insulet's first guide was at or above brokers five times and below five times. So 50%. The closest call is 2025; as a miss it would be 40%.
- Values: each company in OddsRule, split by its sales growth in the next year. At 11.6% or more: 0 bear, 4 base, 4 bull. Below: 9, 0 and 1. No case is ever impossible, so I add one to each: 9 / 45 / 45 and 77 / 8 / 15. Both rows are run, with and without the added one.
- Limit: a guide is not a year of sales. In all nine finished years Insulet's sales beat the brokers' earlier figure, whichever way the guide fell. So the true swing should be smaller than the count says.

**7. Premium in a sale (objection 10). Kept at 30%.** The bull is now smaller, so the bid would be too. WhatIf shows the value with no premium.

**8. Sales stop (objection 8). Kept at 1% a year.** The record is one ban in about 125 company years. Two serious corrections in one year argue for more. The reviewer puts 3% a year at $2 to $3 less.

**9. Death reports (objection 8). Text corrected.** FDA database, 25 December 2026, by date of event: 53 in 2025 and 90 in 2026. By date received: 30 and 122. By month received in 2026: 3, 3, 7, 14, 12, 12, 30 (July), 19, 13, 5, 4 (November). The last months can still fill up. 31 of the 122 reports describe deaths dated 2024 or 2025 (28 and 3 by the reviewer's count).

**10. Growth test.** Not touched. 14.8%.

**Result of the rerun.** Bear 48.25, base 121.29, bull 246.93, weighted 119.95. Start buying 104.53 to 139.37, buy more 80.70 to 104.53. Watch. Selling costs in the bull were set twice before the figures settled, both times to reach the 22.4% and 23.5% written above. Multiples (13.1 and 10.6 in the bull) and price paths then followed from their rules in six rounds. No other input moved after the run.

## Change of 26 December 2026: sale multiples and shares

These rows replace the ones above. All other inputs stay. Reasons and results: `review.md`, last section, and `data/processed/multiple_inputs.json`.

| Input | Now | Why |
|---|---|---|
| Year-5 EV / sales | 2.69 / 4.67 / 6.05 | Shared formula at each case's growth and margins in 2031, times 0.91 for the industry, times 0.8 in bear |
| Year-10 EV / sales | 2.55 / 4.51 / 5.29 | The same with 2036 figures |
| Buybacks ($m) | 400 in Q4 2026, then none until 2032 (2034 in bear) | The count has not fallen in five years: 68.97M to 69.37M (10-Q cover pages) |
| New shares sold (bear) | 5.73M in each of 2030 and 2031 | The rule asks for a count at least 1.20 times today's. Sold at what the case is worth |

Weighted value 166.09. Start buying 147.13 to 204.00, buy more 110.35 to 147.13.

## Second change of 26 December 2026

These rows replace the ones above. Reasons and results: `review.md` and `data/processed/multiple_inputs.json`.

| Input | Now | Why |
|---|---|---|
| Year-5 EV / sales | 2.42 / 4.95 / 6.05 | Shared formula. Bear lowered to its row in the record: it ends at 0.80 of today's price |
| Price a buyer pays | The case's own price, no premium | The formula price is already above the market. Same rule in PODD, NVCR, PRCT and BSL |
| Base operating margin | 19.6% in 2027, 22.0% from 2031 | Goal of 100 basis points a year kept at the Wells Fargo conference, about 150 in 2026 (Q3 call). Both opened 26 December 2026. Links in `review.md` and the memo |
| February guide | US middle of 5%, about 10% in total. Chance 50% | The second reader's line. The count of 18 splits the same way |

Weighted value 154.86. Start buying 135.98 to 192.61, buy more 101.98 to 135.98. Of 60 one-change tests, 12 say Buy more, 43 Start buying, 3 Watch and 2 Avoid.
