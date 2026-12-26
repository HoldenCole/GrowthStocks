# PROCEPT BioRobotics: inputs, checks and later changes, 25 December 2026

Part 1 checks ten key inputs against filings. Parts 3 and 4 show the inputs as they stand after the review. Part 7 lists what the review changed. The first version of every input was set before I saw any value. The one exception is the three rows on stock awards (share units earned, new awards, old awards), which replaced a single stock pay row after the first run. Part 5 lists each later change with its size. US$ millions unless stated.

## 1. Ten inputs against filings

The model's figure comes from `data/processed/accounts.csv` or `facts.csv`. The second figure comes from the SEC's own data feed (`shared/data/raw/facts_PRCT.json`), form 10-Q, filing 0001588978-26-000039, unless stated.

| # | Input | In the model | In the filing | Match |
|---|---|---|---|---|
| 1 | Revenue, Q3 2026 | 98.291 | 98.291 | Yes |
| 2 | Cost of sales, Q3 2026 | 33.143 | 33.143 | Yes |
| 3 | Selling and administration, Q3 2026 | 72.513 | 72.513 | Yes |
| 4 | Research and development, Q3 2026 | 20.011 | 20.011 | Yes |
| 5 | Net loss, Q3 2026 | -26.516 | -26.516 | Yes, after I replaced the automatic tag (see part 6) |
| 6 | Cash, with 3.038 tied up, 30 Sep 2026 | 221.407 | 221.407 | Yes |
| 7 | Bank loan in the books, 30 Sep 2026 | 51.767 | 51.767 | Yes |
| 8 | Receivables, 30 Sep 2026 | 105.030 | 105.030 | Yes |
| 9 | Stock pay, nine months 2026 | 42.686 | 42.686 | Yes |
| 10 | Common shares, 29 Oct 2026 | 57.536121 | 57.536121 (cover page) | Yes |

Not in the data feed, so checked only against the dossier's reading of the filing or call: options (3.934M at 18.55), stock units (4.736M and 0.336M), cost still to be booked (125.6), robots in use (858), operations (13,400), Medicare rate (9,672) and average case cost (10,342).

## 2. Rules set before the first run

Rules 1, 2 and 5 were changed after the review: see part 7.

1. **Case odds.** Count US device companies from the first year with sales of $250M to $550M and growth of 15% or more, starting by 2022. Measure growth over the next five years, or to the last report before a sale. Take off bought sales. Cut halfway between my cases (3.9% and 15.0% a year). Growth sets the case. An operating loss at the end moves a company down one case. Bankrupt counts as bear. Average the count over small moves of both lines. Result: 35 / 42 / 23.
2. **Exit multiples.** Halfway between what the case's own later cash flows are worth and what a line through 20 device companies gives for its growth and margin.
3. **Share price path.** It runs through each case's own 2031 and 2036 price, brought back at 11%. Repeat until it stops moving.
4. **Terminal margin.** Each case's own 2036 margin, rounded.
5. **Weights.** Cash flow 40%, sale price in 2031 40%, a buyer 20%. The record of sales on my list is 30%.
6. **Cancer odds.** 75% x 65% x 82%. The case odds must weigh back to that within 1.5 points.
7. **Big idea.** In only if it rests on a source, is not in the bull case already, and is worth at least 1.5 times the bull case today.
8. **Growth test.** Bull must reach 15% a year for five years. I report the result whatever it is.

## 3. Inputs by year (FY26 column holds the fourth quarter only, then FY27 to FY36)

| Input | Values | Reason | Source |
|---|---|---|---|
| New US accounts: robots added (FY26 column: fourth quarter only) (#) | **Bear** 50, 130, 85, 60, 45, 35, 28, 24, 20, 20, 20; **Base** 58, 175, 150, 125, 105, 88, 74, 62, 52, 45, 40; **Bull** 62, 195, 200, 190, 175, 158, 140, 120, 100, 85, 75 | Bear: Q4 falls short again. Hospitals see quiet robots next door and laser removal at half the pay, so orders fall by a third in 2027 and again in 2028. Base: 190, 213 and about 198 robots added in 2024 to 2026. Q3 2026 added 42 against 58 a year before. The company plans about as many robots in 2027 as in 2026, with more replacements. New accounts then shrink about 15% a year, because the large hospitals went first. By 2036 about half of the 2,700 hospitals have one. Bull: New sites hold near today's 200 a year until 2029, helped by the HYDROS PRO, stronger guidelines and a cancer win. | https://www.sec.gov/Archives/edgar/data/1588978/000158897826000007/investordaypresentationf.htm; https://stockanalysis.com/stocks/prct/transcripts/723929-q3-2026/ (secondary transcript) |
| Replacement robots, US (#) | **Bear** 16, 65, 50, 38, 28, 22, 25, 30, 35, 35, 35; **Base** 18, 82, 78, 66, 50, 36, 50, 75, 95, 110, 115; **Bull** 20, 100, 105, 85, 60, 45, 80, 115, 140, 155, 165 | Bear: Hospitals keep old robots longer. Base: 36 in nine months of 2026, 50 to 60 guided for the year. About 350 first-generation AquaBeams remain at the end of 2026, so this pool is used up by about 2031. HYDROS robots sold from 2025 then come up for renewal after about 7 years. Bull: Faster swap to the HYDROS PRO. | https://stockanalysis.com/stocks/prct/transcripts/723929-q3-2026/ (secondary transcript) |
| Robots switched off, share of the base a year (%) | **Bear** 0, 0.01, 0.03, 0.03, 0.03, 0.03, 0.03, 0.03, 0.03, 0.03, 0.03; **Base** 0, 0.005, 0.01, 0.01, 0.01, 0.01, 0.01, 0.01, 0.01, 0.01, 0.01; **Bull** 0, 0, 0.005, 0.005, 0.005, 0.005, 0.005, 0.005, 0.005, 0.005, 0.005 | Bear: Quiet sites hand robots back. Base: None visible so far: robots added equal robots sold less replacements in every quarter. Some quiet sites will stop as robots age. Bull: Few. | https://www.sec.gov/Archives/edgar/data/1588978/000158897826000007/investordaypresentationf.htm |
| Operations per US robot per month (#) | **Bear** 5.25, 5.05, 4.85, 4.65, 4.55, 4.5, 4.45, 4.4, 4.35, 4.3, 4.3; **Base** 5.34, 5.35, 5.35, 5.35, 5.35, 5.35, 5.35, 5.35, 5.35, 5.35, 5.35; **Bull** 5.7, 5.6, 5.95, 6.25, 6.5, 6.7, 6.8, 6.9, 7, 7, 7 | Bear: Laser removal, artery blocking and heat treatments take patients while more robots share the same surgeons. Use falls by a fifth, at half the pace of the last year and then slower. Base: 5.34 in Q3 2026, held flat. 5.8, 5.8, 6.0 and about 5.5 a month in 2023 to 2026: no rise in four years. The 500 or so robots from before 2025 did 5.9 a month in 2025 and robots added that year about 5.5, so robots do not get busier with age. HYDROS sites do about 35% more, but surgeons move cases to them from older robots. Replacing old robots helps a little and newer, smaller sites pull down. Bull: Rises to today's use at HYDROS sites (about 6.05) by 2028 and past it later: every site gets the new robot, the launch team spreads its method, guidelines bring in surgeons. Needs proof. | https://www.sec.gov/Archives/edgar/data/1588978/000158897826000007/investordaypresentationf.htm; https://stockanalysis.com/stocks/prct/transcripts/723929-q3-2026/ (secondary transcript) |
| Handpieces on hospital shelves, per robot (#) | **Bear** 11, 7.5, 6, 6, 6, 6, 6, 6, 6, 6, 6; **Base** 11.4, 10, 9.2, 8.5, 8.5, 8.5, 8.5, 8.5, 8.5, 8.5, 8.5; **Bull** 11.6, 11, 10.5, 10, 9.5, 9.5, 9.5, 9.5, 9.5, 9.5, 9.5 | Bear: Hospitals cut to six weeks of use: about 3,500 fewer sold over 2027 and 2028. Base: Units sold beat operations by about 10,000 from 2023 to 2025. That is about 11.5 a robot, two months of use. New robots absorb it, so sales run level with use. Bull: Stays near today. | PastQuarters tab |
| Price per handpiece, US (US$) | **Bear** 3580, 3580, 3560, 3530, 3512.35, 3494.79, 3477.31, 3459.93, 3442.63, 3425.41, 3408.29; **Base** 3590, 3650, 3705, 3760.57, 3816.98, 3874.24, 3932.35, 3991.34, 4051.21, 4111.98, 4173.65; **Bull** 3600, 3680, 3772, 3866.3, 3962.96, 4062.03, 4163.58, 4267.67, 4374.36, 4483.72, 4595.82 | Bear: Rivals and tight hospital margins stop increases, and copies can come after the first patents lapse in 2028. Base: 3,200 in Q1 2025 and 3,570 in Q3 2026. The rise came from ending bulk discounts, so it comes once. Medicare pays hospitals about 670 less than an average case costs. So 1.5% a year, below the usual rise in hospital rates. Bull: 2.5% a year, in line with hospital rates. | https://stockanalysis.com/stocks/prct/transcripts/723929-q3-2026/ (secondary transcript); HospitalMaths tab |
| Price per robot, new accounts (US$000) | **Bear** 485, 480, 470, 465.3, 460.647, 456.041, 451.48, 446.965, 442.496, 438.071, 433.69; **Base** 485, 490, 494.9, 499.849, 504.848, 509.896, 514.995, 520.145, 525.346, 530.6, 535.906; **Bull** 490, 500, 510, 520.2, 530.604, 541.216, 552.04, 563.081, 574.343, 585.83, 597.546 | Bear: Discounts return. Base: 495 in Q2 and Q3 2026, 425 to 455 in 2025. Two of 58 go out on lease, which lowers the average. 1% a year. Bull: A new model lifts price. | https://stockanalysis.com/stocks/prct/transcripts/723929-q3-2026/ (secondary transcript) |
| Price per replacement robot, after trade-in (US$000) | **Bear** 312, 305, 305, 305, 305, 305, 305, 305, 305, 305, 305; **Base** 315, 315, 318.15, 321.332, 324.545, 327.79, 331.068, 334.379, 337.723, 341.1, 344.511; **Bull** 315, 325, 331.5, 338.13, 344.893, 351.791, 358.826, 366.003, 373.323, 380.789, 388.405 | About 315 in Q3 2026, 275 in Q1 | https://stockanalysis.com/stocks/prct/transcripts/723929-q3-2026/ (secondary transcript) |
| Service per US robot a year (US$000) | **Bear** 34.6, 35, 35, 35, 35, 35, 35, 35, 35, 35, 35; **Base** 35, 36, 37, 37.74, 38.4948, 39.2647, 40.05, 40.851, 41.668, 42.5014, 43.3514; **Bull** 35, 36.5, 38, 38.95, 39.9237, 40.9218, 41.9449, 42.9935, 44.0683, 45.1701, 46.2993 | 34.8 in Q3 2026 at a yearly rate, 30 a year before, as first-year warranties end. Then about 2% a year | https://www.sec.gov/Archives/edgar/data/1588978/000158897826000036/prct_q32026earningsrelease.htm |
| US tissue-removing prostate operations a year (#) | **Bear** 75000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000, 300000; **Base** 75000, 303000, 306030, 309090, 312181, 315303, 318456, 321641, 324857, 328106, 331387; **Bull** 75000, 307500, 315188, 323067, 331144, 339422, 347908, 356606, 365521, 374659, 384025 | Bear: Flat. Base: 300,000 is the company's count. A federal report finds the rate flat from 2016 to 2023. Older men grow in number by about 1% a year. Bull: Some of the men on drugs or lighter office treatments come for this operation. UroLift and Rezum lost 26% and 20% in 2024. | https://www.sec.gov/Archives/edgar/data/1588978/000158897826000009/prct-20251231.htm; https://www.niddk.nih.gov/-/media/Files/Strategic-Plans/urologic/2025/UDA-ADR-BPHLUTS-2025_508.pdf |
| Robots sold outside the US (#) | **Bear** 13, 42, 32, 24, 18, 15, 14, 14, 14, 14, 14; **Base** 17, 62, 64, 64, 62, 60, 58, 55, 52, 50, 48; **Bull** 19, 68, 78, 86, 92, 96, 98, 98, 96, 94, 92 | Bear: UK budgets tighten; low prices keep it out of the rest of Europe. Base: Not disclosed. Sales of 11.8 in nine months of 2026 at about US$280,000 are 42 robots. 912 robots worldwide less 718 in the US leaves 194 at end 2025. About half of sales is the UK; Japan is next. The company guides 60 to 65 of sales in 2027; mine is just below. Bull: Japan and Europe open up. | https://www.sec.gov/Archives/edgar/data/1588978/000158897826000009/prct-20251231.htm; https://stockanalysis.com/stocks/prct/transcripts/805827-piper-sandler-38th-annual-healthcare-conference/ (secondary transcript) |
| Price per robot outside the US (US$000) | **Bear** 275, 270, 270, 270, 270, 270, 270, 270, 270, 270, 270; **Base** 278, 280, 282.8, 285.628, 288.484, 291.369, 294.283, 297.226, 300.198, 303.2, 306.232; **Bull** 280, 285, 289.275, 293.614, 298.018, 302.489, 307.026, 311.631, 316.306, 321.05, 325.866 | Not disclosed: my estimate, below the US as management says prices are lower | https://stockanalysis.com/stocks/prct/transcripts/805827-piper-sandler-38th-annual-healthcare-conference/ (secondary transcript) |
| Operations per robot per month outside the US (#) | **Bear** 4.8, 4.6, 4.6, 4.6, 4.6, 4.6, 4.6, 4.6, 4.6, 4.6, 4.6; **Base** 4.9, 4.7, 4.75, 4.8, 4.8, 4.8, 4.8, 4.8, 4.8, 4.8, 4.8; **Bull** 5, 4.9, 5.05, 5.2, 5.3, 5.4, 5.5, 5.5, 5.5, 5.5, 5.5 | About 4.6 in Q3 2026, if a handpiece sells for US$2,200 there. The fourth quarter is strong | Judgment |
| Handpiece price outside the US (US$) | **Bear** 2200 in every year; **Base** 2210, 2235, 2257.35, 2279.92, 2302.72, 2325.75, 2349.01, 2372.5, 2396.22, 2420.18, 2444.39; **Bull** 2220, 2260, 2293.9, 2328.31, 2363.23, 2398.68, 2434.66, 2471.18, 2508.25, 2545.87, 2584.06 | Not disclosed: my estimate, about 60% of the US price | Judgment |
| Service per robot outside the US a year (US$000) | **Bear** 17 in every year; **Base** 17.5, 17.5, 17.85, 18.207, 18.5711, 18.9426, 19.3214, 19.7078, 20.102, 20.504, 20.9141; **Bull** 17.5, 18, 18.45, 18.9112, 19.384, 19.8686, 20.3653, 20.8745, 21.3963, 21.9313, 22.4795 | 0.99 in Q3 2026 on about 229 robots is 17.3 a year | data/processed/accounts.csv |
| US men a year with low or middle-risk prostate cancer (#) | 40000, 161600, 163216, 164848, 166497, 168162, 169843, 171542, 173257, 174990, 176740 | 160,000 a year, a company figure, up 1% a year with the number of older men | https://stockanalysis.com/stocks/prct/transcripts/342980-jefferies-global-healthcare-conference-2025/ (secondary) |
| Share treated with the water jet, if it works (%) | **Bear** 0, 0, 0, 0, 0.005, 0.01, 0.015, 0.02, 0.025, 0.03, 0.035; **Base** 0, 0, 0, 0.005, 0.015, 0.03, 0.045, 0.057, 0.067, 0.074, 0.08; **Bull** 0, 0, 0.003, 0.02, 0.045, 0.075, 0.105, 0.135, 0.16, 0.18, 0.2 | Bear: Little use, like focused ultrasound after ten years. Base: First sales 2029: 12-month cancer data comes in late 2027, a filing in 2028. 8% by 2036 is about 14,000 men, twice what focused ultrasound sells today by value. The robots are already in place. Bull: First sales in late 2028, a fifth of the men by 2036. | https://clinicaltrials.gov/study/NCT06651632; https://www.sec.gov/Archives/edgar/data/0001041934/000117184326007181/exh_991.htm |
| Sales per cancer case (US$) | **Bear** 5000 in every year; **Base** 6000, 6060, 6120.6, 6181.81, 6243.62, 6306.06, 6369.12, 6432.81, 6497.14, 6562.11, 6627.73; **Bull** 8000, 8120, 8241.8, 8365.43, 8490.91, 8618.27, 8747.55, 8878.76, 9011.94, 9147.12, 9284.33 | Bear: A little above today's handpiece. Base: Not set yet. Management expects more than today's 3,570 because the operation takes longer. 6,000 is my guess. Bull: Priced close to a robotic removal set. | https://stockanalysis.com/stocks/prct/transcripts/805827-piper-sandler-38th-annual-healthcare-conference/ (secondary transcript) |
| Cash cost per robot (US$000) | **Bear** 178, 180, 181.8, 183.618, 185.454, 187.309, 189.182, 191.074, 192.984, 194.914, 196.863; **Base** 178 in every year; **Bull** 178, 177, 175.23, 173.478, 171.743, 170.025, 168.325, 166.642, 164.976, 163.326, 161.693 | My fit to cost over eleven quarters: about 179 a robot. Tariffs count as normal cost; the refund is left out | Costs tab |
| Cash cost per handpiece, other parts included (US$) | **Bear** 745, 755, 762.55, 770.176, 777.877, 785.656, 793.513, 801.448, 809.462, 817.557, 825.732; **Base** 745, 740, 732.6, 725.274, 718.021, 710.841, 703.733, 696.695, 689.728, 682.831, 676.003; **Bull** 745, 735, 721.77, 708.778, 696.02, 683.492, 671.189, 659.107, 647.244, 635.593, 624.153 | Bear: Less volume through one plant. Base: My fit: about 800 with service in it, so 745 without. Falls 1% a year with volume. Bull: Falls faster with volume. | Costs tab |
| Cash cost of US service (%) | **Bear** 0.46 in every year; **Base** 0.46, 0.455, 0.45, 0.445, 0.44, 0.44, 0.44, 0.44, 0.44, 0.44, 0.44; **Bull** 0.46, 0.45, 0.44, 0.43, 0.42, 0.42, 0.42, 0.42, 0.42, 0.42, 0.42 | Not disclosed: my estimate | Judgment |
| Cash cost outside the US (%) | **Bear** 0.47 in every year; **Base** 0.47, 0.465, 0.46, 0.455, 0.45, 0.44, 0.44, 0.44, 0.44, 0.44, 0.44; **Bull** 0.47, 0.46, 0.45, 0.44, 0.43, 0.42, 0.42, 0.42, 0.42, 0.42, 0.42 | Not disclosed. Prices are lower, so the margin is lower than in the US | Judgment |
| Cash cost of cancer cases (%) | 0.25 in every year | A longer case with the same kind of set | Judgment |
| Research and development without cancer trials (cash) ($m) | **Bear** 13, 50, 44, 38, 35, 33, 33, 33, 33, 33, 33; **Base** 13.1, 54.5, 56.5, 58.5, 60.5, 62.5, 64.5, 66.5, 68.5, 70.5, 72.5; **Bull** 13.2, 57, 66, 77, 90, 103, 116, 129, 141, 152, 162 | Bear: Cut to what the robot needs to stay on sale. Base: Q3 2026: 20.0 with 3.6 of stock pay, about 0.4 of depreciation and about 3 for cancer. Management says 2027 is flat on 2026. Bull: Success brings more programmes. | https://www.sec.gov/Archives/edgar/data/1588978/000158897826000036/prct_q32026earningsrelease.htm; https://stockanalysis.com/stocks/prct/transcripts/805827-piper-sandler-38th-annual-healthcare-conference/ (secondary transcript) |
| Cancer trials (cash) ($m) | **Bear** 3, 12.5, 8, 4, 3, 2, 2, 2, 2, 2, 2; **Base** 3, 12.5, 12, 10, 8, 6, 5, 4, 3, 3, 3; **Bull** 3, 13, 14, 14, 12, 10, 8, 6, 5, 5, 5 | Bear: Follow-up only after a poor result. Base: The trial cost is not disclosed. One remark: 10 to 15 a year extra for cancer. 280 men followed for ten years, and a second trial of up to 333 men to the end of 2028. Bull: A further trial. | TD Cowen and Jefferies talks 2025, in data/research.md |
| Selling, general and administrative (cash) ($m) | **Bear** 61, 252, 222, 192, 172, 162, 156, 152, 149, 146, 144; **Base** 61, 266, 278, 286, 292, 298, 305, 312, 319, 327, 335; **Bull** 62, 275, 305, 340, 378, 418, 455, 490, 525, 555, 585 | Bear: The board cuts 12% a year from 2028 to 2030 once growth stops, then less, so that the company roughly breaks even by 2031. It does not run losses for ten years. Base: 72.5 in Q3 2026 with 10.0 of stock pay and about 1.1 of depreciation. Management wants operating costs to grow at half the pace of sales in 2027 with flat R&D: that is about 12% for this line. Then 4.5%, 3% and 2% a year as new accounts slow. Bull: Grows with the company: 30% more people selling by 2029. | https://www.sec.gov/Archives/edgar/data/1588978/000158897826000036/prct_q32026earningsrelease.htm; https://stockanalysis.com/stocks/prct/transcripts/805827-piper-sandler-38th-annual-healthcare-conference/ (secondary transcript) |
| Cost of a cancer launch, if it works ($m) | **Bear** 0, 0, 0, 0, 6, 8, 8, 8, 8, 8, 8; **Base** 0, 0, 3, 12, 16, 18, 20, 22, 24, 25, 26; **Bull** 0, 0, 10, 18, 28, 36, 44, 52, 58, 62, 66 | Same surgeons, but payers and centres must be won. Multiplied by the odds | Judgment |
| Lawsuit cost after insurance ($m) | **Bear** 0, 0, 25, 0, 0, 0, 0, 0, 0, 0, 0; **Base** 0, 0, 8, 0, 0, 0, 0, 0, 0, 0, 0; **Bull** 0, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0 | Bear: A settlement above the usual size. Base: Holders sued in July 2026 over bulk sales at quarter end. No reserve. The middle US settlement was 17.3 in 2025 and insurance usually pays part. Bull: Insurance pays. | https://www.cornerstone.com/insights/reports/securities-class-action-settlements-2025-review-analysis; https://www.sec.gov/Archives/edgar/data/1588978/000158897826000039/prct-20260930.htm |
| Share units already awarded but not yet earned: how many are earned (m) | 0.45, 1.6, 1.15, 0.65, 0.2, 0, 0, 0, 0, 0, 0 | 5.07m units are out; 157.7 of cost at the average award price of 31.10, of which 125.6 is still to be booked. So 1.03m are earned (counted in the shares) and 4.05m are not. They cost holders shares at the case's own price, whatever the accounts say | https://www.sec.gov/Archives/edgar/data/1588978/000158897826000039/prct-20260930.htm |
| New stock awards wanted, cost a year (before the limit on shares) ($m) | **Bear** 0, 9, 18, 23, 24, 24, 23, 22, 21, 20, 20; **Base** 0, 10, 27, 45, 62, 68, 67, 67, 67, 67, 67; **Bull** 0, 12, 33, 55, 78, 88, 92, 96, 99, 102, 105 | Bear: Fewer staff. Base: Stock pay in the accounts was 47.6 in 2025 and 58.2 is guided for 2026. New awards replace the old ones over four years, so that the accounts show about 67 to 70 a year. The limit on shares cuts this while the share price is low. Bull: Grows with staff. | https://www.sec.gov/Archives/edgar/data/1588978/000158897826000039/prct-20260930.htm |
| Old awards: cost in the accounts ($m) | 15.5, 56.6, 41.6, 23.6, 6.2, 0, 0, 0, 0, 0, 0 | 4.05m units at 31.0 and 17.7 for options. The accounts book the price on the day of the award | https://www.sec.gov/Archives/edgar/data/1588978/000158897826000039/prct-20260930.htm |
| Capital spending ($m) | **Bear** 1.8, 8, 7, 6, 6, 6, 6, 6, 6, 6, 6; **Base** 2, 11, 12, 13, 13.5, 14, 14.5, 15, 15.5, 16, 16.5; **Bull** 2.2, 14, 17, 21, 24, 27, 29, 31, 32, 33, 34 | 4.4, 9.4 and 6.5 in 2024, 2025 and nine months of 2026. Robots out on lease add to it. No guide | https://www.sec.gov/Archives/edgar/data/1588978/000158897826000039/prct-20260930.htm |
| Depreciation rate a year (%) | 0.32, 0.31, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3 | 2.54 in Q3 2026 on about 31 of plant is 33% a year | https://www.sec.gov/Archives/edgar/data/1588978/000158897826000039/prct-20260930.htm |
| Interest earned on cash (%) | 0.03, 0.029, 0.027, 0.027, 0.027, 0.027, 0.027, 0.027, 0.027, 0.027, 0.027 | 1.66 in Q3 2026 on 231 is 2.9% a year | https://www.sec.gov/Archives/edgar/data/1588978/000158897826000039/prct-20260930.htm |
| Receivables as % of revenue (%) | 0.292, 0.275, 0.265, 0.255, 0.255, 0.255, 0.255, 0.255, 0.255, 0.255, 0.255 | 29.8% at Q3 2026, 27.1% at end 2025, 37% at end 2024. Hospitals pay slowly: 98 days. Improves a little as robot sales shrink in the mix | https://www.sec.gov/Archives/edgar/data/1588978/000158897826000039/prct-20260930.htm |
| Inventory as % of revenue (%) | 0.215, 0.195, 0.185, 0.175, 0.175, 0.175, 0.175, 0.175, 0.175, 0.175, 0.175 | 23.1% at Q3 2026, 22.9% at end 2025. Falls as volume grows | https://www.sec.gov/Archives/edgar/data/1588978/000158897826000039/prct-20260930.htm |
| Other current assets as % of revenue (%) | 0.026 in every year | 2.7% | https://www.sec.gov/Archives/edgar/data/1588978/000158897826000039/prct-20260930.htm |
| Payables as % of revenue (%) | 0.048 in every year | 4.7% | https://www.sec.gov/Archives/edgar/data/1588978/000158897826000039/prct-20260930.htm |
| Prepaid service contracts as % of revenue (%) | 0.043 in every year | 4.4% | https://www.sec.gov/Archives/edgar/data/1588978/000158897826000039/prct-20260930.htm |
| Accrued pay and other current liabilities as % of revenue (%) | 0.108, 0.105, 0.102, 0.102, 0.102, 0.102, 0.102, 0.102, 0.102, 0.102, 0.102 | 10.8% | https://www.sec.gov/Archives/edgar/data/1588978/000158897826000039/prct-20260930.htm |
| Bank loan repaid ($m) | 0, 0, 51.767, 0, 0, 0, 0, 0, 0, 0, 0 | 52.0 is due on 1 October 2028. Paid from cash in every case | https://www.sec.gov/Archives/edgar/data/1588978/000158897826000039/prct-20260930.htm |
| Interest rate: bank loan (%) | 0.066 in every year | 6.1% plus fees: 0.86 a quarter on 51.8 | https://www.sec.gov/Archives/edgar/data/1588978/000158897826000039/prct-20260930.htm |

## 4. Single inputs (bear / base / bull where three)

| Input | Value | Reason | Source |
|---|---|---|---|
| Probability (%) | 0.3 / 0.31 / 0.39 | A count of US device companies from a fixed starting line, failures in, averaged over small moves of the two cuts: see OddsRule | https://data.sec.gov/api/xbrl/frames/; data/processed/odds_rule.csv |
| Chance that the cancer programme works and the FDA agrees (%) | 0.17 / 0.36 / 0.6 | Weighted 40%: 75% that the function test succeeds, 65% that cancer control is good enough, 82% that the FDA agrees | Cancer tab; https://www.urologytimes.com/view/tulsa-shows-functional-benefits-over-prostatectomy-in-captain-trial (secondary) |
| US robots on 30 September 2026 (#) | 858 | Reported | https://stockanalysis.com/stocks/prct/transcripts/723929-q3-2026/ (secondary transcript) |
| Robots outside the US on 30 September 2026 (#) | 236 | 194 at end 2025 plus about 42 sold in nine months: my estimate | https://www.sec.gov/Archives/edgar/data/1588978/000158897826000009/prct-20251231.htm |
| Handpieces on US hospital shelves on 30 September 2026 (#) | 9850 | Units sold less operations since 2023: my estimate | PastQuarters tab |
| Other single-use parts, on top of handpieces (%) | 0.06 | 6% in Q3 2026 and 3% to 7% in the five quarters before | PastQuarters tab |
| Robots shipped in Q3 with sales booked in Q4 ($m) | 1.5 | Three robots waiting for cash | https://stockanalysis.com/stocks/prct/transcripts/723929-q3-2026/ (secondary transcript) |
| Discount rate (%) | 0.11 | 10-year Treasury 5.03% plus 6 points. Still loss-making, one operation, payer risk: a point above TransMedics in this project. $221m of cash and little debt argue against more. The same in every case: risk sits in the cases | US Treasury 2026-12-23 |
| Terminal growth (%) | 0.01 / 0.025 / 0.03 | Older men grow about 1% a year. Price adds a little | Judgment |
| Terminal operating margin (after stock comp) (%) | 0.05 / 0.11 / 0.2 | Rule: the case's own 2036 margin, rounded. The upper quarter of device companies earned 11% or more | Costs and OddsRule tabs |
| Return on new capital after year 10 (%) | 0.11 / 0.18 / 0.24 | Little plant is needed; stock and receivables are | Judgment |
| Tax rate (%) | 0.25 | US federal 21% plus states | Judgment |
| Minimum annual cash tax (state, foreign) ($m) | 0.5 | Tax was close to zero in 2025 | https://www.sec.gov/Archives/edgar/data/1588978/000158897826000009/prct-20251231.htm |
| Tax losses available at start ($m) | 500 | 446.9 federal at end 2025 plus my estimate for 2026. A change of ownership rule may limit use | https://www.sec.gov/Archives/edgar/data/1588978/000158897826000009/prct-20251231.htm |
| Share of depreciation in cost of revenue (%) | 0.4 | Not disclosed: my estimate | Judgment |
| Share of depreciation in R&D (%) | 0.15 | Not disclosed: my estimate | Judgment |
| Share of amortization in cost of revenue (%) | 0 | None | Judgment |
| Share of stock comp in cost of revenue (%) | 0.19 | Q3 2026: 3.1 of 16.7 before the part put into inventory | https://www.sec.gov/Archives/edgar/data/1588978/000158897826000039/prct-20260930.htm |
| Share of stock comp in R&D (%) | 0.215 | Q3 2026: 3.6 of 16.7 | https://www.sec.gov/Archives/edgar/data/1588978/000158897826000039/prct-20260930.htm |
| Minimum cash before the model issues shares ($m) | 60 | About two months of cost | Judgment |
| Other claims and assets ($m) | 0 | Office and plant leases (25.2) are left out because rent is in costs | https://www.sec.gov/Archives/edgar/data/1588978/000158897826000039/prct-20260930.htm |
| Exit multiple basis (1 = EBITDA before stock comp, 2 = sales) (#) | 2 | Profit in 2031 is thin in two cases, so times sales, with the margin inside the rule | Judgment |
| Year-5 EV / sales (x) | 0.87 / 1.65 / 3.52 | Rule on ExitCheck: a line through 36 device companies, at the case's growth and margin | ExitCheck tab; StockAnalysis statistics pages, 24 and 25 Dec 2026, data/raw/peers.csv |
| Year-10 EV / sales (x) | 0.99 / 1.58 / 2.46 | Same rule | ExitCheck tab; StockAnalysis statistics pages, 24 and 25 Dec 2026, data/raw/peers.csv |
| Dividends per share ($) | 0 | None | Judgment |
| Premium a buyer pays (base and bull) (%) | 0.4 | Middle of 17 device deals, against the price the day before | Deals tab |
| Most new shares a year from staff awards, share of all shares (%) | 0.04 | Nevro, Tandem, NovoCure, iRhythm, Inspire, AtriCure, AngioDynamics, Inogen, Treace and SI-BONE grew 1% to 4% in years without a share sale; the highest year was 4.1%. Procept 2.9% in 2025. The plan adds up to 5% a year and the staff purchase plan 1% | https://data.sec.gov/api/xbrl/companyfacts/ ; S-1 of 2021 (search extract) |
| Weight: DCF (%) | 0.35 / 0.4 / 0.4 | Equal weight with the year-5 exit | Judgment |
| Weight: year-5 exit value (%) | 0.35 / 0.4 / 0.4 | As above | Judgment |
| Weight: company-specific (sale of the company) (%) | 0.3 / 0.2 / 0.2 | Chance of a sale within five years. Bear: about three in ten stalled makers were bought. Base and bull: below the record of the whole list; see Deals | Deals tab |

## 5. What changed after the first build

**Before I saw any value**, after reading only the sales, margin and share lines:

- Bear selling cost from 2028: about 10% a year of cuts became 12%. The first draft lost money for ten years with no reaction from the board, which is not realistic. Bear stock pay fell with it.
- Terminal margins moved to each case's own 2036 margin, as the rule says: base 13% to 12%, bull 24% to 20%.

**After I saw the values:**

| Change | Reason | Weighted value |
|---|---|---|
| First run | | $11.07 |
| Share units not yet earned (4.04M) are now paid at each case's own share price. Before, the model issued their accounting cost in shares at the case's low price, which counted far more units than exist | One world: 4.04M units are 4.04M shares, whatever the price. The earned part (1.03M) now sits in today's count | $11.84 |

Nothing else in the cases moved before the review. Part 7 has what came after it. I then added tests to the WhatIf tab, a check on an early sale of the bear company (Deals tab), today's peer line (ExitCheck tab), and set "sales per dollar of new capital" in the reverse test to what the base case shows (5.0, before 2.7). None of these touches the value. The signal was Avoid each time.

**Odds of the first 2027 guide.** I use a middle of $470M or more as the mark, 20% above my 2026 sales. Chance by case: 10% / 50% / 90%, or 54% with today's case odds. Management already said "about 20%" in November. Against that, the 2026 sales guide was cut once and the 2027 target has already fallen once, and the new team wants a mark it can beat. These are my guesses.

## 6. History and tool notes

- `std.py` mixes quarters and years for this company's pretax, tax and net income tags. I take net income, tax, interest cost and operating profit from `accounts.csv` and let interest income close the gap (1.66 in Q3 2026, against 1.66 in the release).
- The fourth quarter is the year less three quarters. Fourth-quarter diluted shares are four times the year less three quarters.
- Year totals for 2024 and 2025 differ from the sum of quarters by 0.7 and 0.1, between robots and handpieces. Total sales match.
- US handpieces sold in Q2 2024 are missing. I use 8,000, which sales over price implies.

## 7. Settled after the review, written before the new run

I fixed each rule and its reason here first, then changed them together and ran the model.

| # | Input | Before | Now | Reason |
|---|---|---|---|---|
| 1 | Multiple of sales in 2031 and 2036 | Half later cash flows, half peer line | Peer line alone | Cash flow already has its own weight. Half of it again in the exit made its true weight about 70%. The list grows from 20 to 36 US-listed device makers: every one whose page I could open, with sales above $100M and a growth forecast. Outset, AngioDynamics, Orthofix and Integra are in it. Paid deals stay out of the line, because they hold only firms that found a buyer and a premium. They sit in the sale route |
| 2 | Loss rule in the odds | Any operating loss moves a company down one case | A loss moves it down one case only if it is still there after stock pay is added back | Growth sets the case. A loss paid in shares does not force a company to ask holders for cash. The old rule put firms bought at 8 to 9 times sales in the base case for losing 3% to 7% of sales. Stock pay comes from SEC data for each company. No name is moved by hand |
| 2b | Who is on the list | Six SEC industry codes | The same, without five firms that sell no medical device to hospitals or doctors | I had marked them before the review: glasses, foam parts, virus tests, beauty treatments, security scanners |
| 3 | Bear: chance of an early sale | 20% at end 2029, at the case's own price plus a premium | 30%, at the end of 2028 | Record: companies that end in the bear group of the list, plus the robot makers that stalled. The deals came two to five years after the start, and three years from 2025 is 2028 |
| 3b | Bear: price in that sale | n/a | 1.3 times sales plus cash less loan | Middle of eleven stalled device makers that left the market, with three bankruptcies at zero (Deals tab) |
| 4 | Share awards | No limit on shares: 5% to 8% a year | Old and new awards together at most 4% of shares a year | Real growth in years without a share sale or deal: 1% to 4% a year at Nevro, Tandem, NovoCure, iRhythm, Inspire, AtriCure, AngioDynamics, Inogen, Treace and SI-BONE. The highest single year is 4.1%. Procept: 2.9% in 2025. The plan allows 5% and the staff purchase plan 1%. Cost and shares move together, so each award still counts once. Units already awarded stay as they were |
| 5 | Medicare 2027 | Range from 9,894 to 10,797 | Table shows 10,797 proposed and 10,688* final | *Seen only in a search extract. The Federal Register text I opened has the proposed rate only. The laser group is 6,292 proposed (+15%), not +2.3% |
| 5b | Handpiece price in base | +1.5% a year | Unchanged | The extra pay over laser rises by 5% to 7%, but after the handpiece only 750 to 860 is left. The case still earns the hospital about nothing. The past price rise came from ending discounts. I tested 2% |
| 6 | Base use | 5.55, 5.45, then 5.50 a month | 5.34 in Q4 2026, then 5.35 flat | The reported figure for Q3. The third quarter is not weak by season: it was 2% under the year in 2025 and above it in 2024. Bear starts at 5.25 and 5.05, so it stays under base |
| 7 | Use by age | "Not disclosed" | About 500 robots from before 2025: 36,000 operations in 2025, 5.9 a month | Flat use still holds as the middle. Older robots do not get busier, newer ones start near 5.5, and today's average is 5.34 |
| 8 | Premium a buyer pays | 33%, health-care bids | 40% | Middle of 17 device deals, price against the day before |

Follow-on inputs move by the old rules: the last margin is the case's own 2036 margin, the share price path runs through the case's own prices, and the cuts between cases sit halfway between their growth rates.

**What the rules then gave.** I read these off the first new run, before any further change:

| Input | Before | After | From |
|---|---|---|---|
| Case odds | 35 / 42 / 23 | 30 / 31 / 39 | Average of the main count and its eight moved lines. I had typed 30 / 42 / 28 as a stand-in, which gave $15.23 before the other rules had run |
| 2031 multiple | 0.73 / 1.55 / 3.30 | 0.87 / 1.65 / 3.52 | Peer line at each case's growth and margin |
| 2036 multiple | 0.79 / 1.48 / 2.32 | 0.99 / 1.58 / 2.46 | Same |
| Last margin | 4 / 12 / 20% | 5 / 11 / 20% | The case's own 2036 margin |
| Cancer odds by case | 20 / 42 / 70% | 17 / 36 / 60% | The chain stays at 40%. More weight on bull would have pushed the average to 46%. Effect: -$0.50 |

Weighted value after all of it: **$16.78**. No input moved after that.

**Share growth in years without a share sale or a deal**, from the cover-page share counts in SEC data: Nevro 1.2, 1.4, 2.4, 4.1%; Tandem 1.0, 1.7, 1.3, 2.8%; NovoCure 1.6, 2.6, 3.5%; iRhythm 2.5, 1.4, 2.9%; Inspire 1.8, 0.3%; AtriCure 1.2, 2.2, 2.7, 1.9%; AngioDynamics 0.9 to 1.8%; Inogen 1.0 to 2.6%; Treace 1.0, 1.3, 3.2%; SI-BONE 3.4 to 4.0%.

## Change of 26 December 2026: sale multiples and shares

These rows replace the ones above. All other inputs stay. Reasons and results: `review.md`, last section, and `data/processed/multiple_inputs.json`.

| Input | Now | Why |
|---|---|---|
| Year-5 EV / sales | 2.28 / 3.34 / 4.74 | Shared formula at each case's growth and margins in 2031, all planned stock pay as a cost, times 0.87 for the industry, times 0.8 in bear |
| Year-10 EV / sales | 2.32 / 3.78 / 4.70 | The same with 2036 figures |
| New shares sold | None / 2.99M / 1.65M in each of 2030 and 2031 | Base to its own five-year record, 1.32 times. Bull to 1.20. Sold at the lower of the price path and what the case is worth |

Weighted value 21.47. Start buying 19.30 to 25.73, buy more 14.50 to 19.30.

## Second change of 26 December 2026

These rows replace the ones above. Reasons and results: `review.md` and `data/processed/multiple_inputs.json`.

| Input | Now | Why |
|---|---|---|
| Year-5 EV / sales | 2.20 / 3.24 / 4.60 | Shared formula, times 0.848 |
| Industry list | 36 makers, middle 0.61 | Penumbra out: Boston Scientific is buying it (https://stockanalysis.com/stocks/pen/, 26 December 2026) |
| Price a buyer pays in base and bull | The case's own price, no premium | Same rule in all four |
| Price a buyer pays in bear, end of 2028 | 2.20 times sales | The bear's own 2031 multiple. Before: 1.3 |

Weighted value 19.57. Start buying 17.50 to 23.70, buy more 13.12 to 17.50. After a good February guide 24.0 to 32.7, after a weak one 10.0 to 13.4. Of 60 one-change tests, 1 says Buy more, 4 Start buying, 19 Watch and 36 Avoid.
