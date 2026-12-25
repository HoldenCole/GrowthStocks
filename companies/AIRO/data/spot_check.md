# AIRO: inputs with reasons, checks against filings, and later changes

## Part 1. Every input as set before the first run of the model, 25 December 2026

Written before any value was seen. Money in US$ millions unless stated. The rule for the yearly share price path is mechanical: 2027 is 65% today's price and 35% the case's own path, and from 2028 it is the case's own path to its year-5 and year-10 prices. Its first numbers below are placeholders. `path.py` solves them after each run.

### Single numbers (bear / base / bull)

| Input | Bear | Base | Bull | Why |
|---|---|---|---|---|
| Probability (%) | 0.45 | 0.4 | 0.15 | Bear: all twelve listed drone shares in the dossier lost 64% or more from their peak and five lost 95% or so; two buyers decide each year; the book outside the US shrank. Bull: needs 26% growth a year for five years, against 5% in 2025 and about 15% in 2026 |
| Discount rate (%) | 0.13 | 0.13 | 0.13 | 10-year Treasury 5.0% plus 8 points: two customers, open weaknesses in financial controls, doubt about survival in the April 2025 audit report. Primoco, a similar maker without those faults, has 12% here |
| Terminal growth (%) | 0.03 | 0.03 | 0.03 | About inflation plus a little |
| Long-run operating margin after stock pay (%) | 0.03 | 0.11 | 0.16 | Elbit and Leonardo DRS earn about 8% to 11%. The bull keeps some of the edge |
| Return on new capital after year 10 (%) | 0.13 | 0.15 | 0.18 | Close to the discount rate, because rivals are many and rich |
| Tax rate (%) | 0.25 | 0.25 | 0.25 | The drone unit booked 25% in nine months of 2026 and Denmark 26% in 2025 |
| Share of depreciation in cost of revenue (%) | 0.4 | 0.4 | 0.4 | Not disclosed |
| Share of amortization in cost of revenue (%) | 0 | 0 | 0 | Sits in development and overhead |
| Share of amortization that is tax deductible (%) | 0 | 0 | 0 | Bought through shares |
| Share of stock pay in cost of revenue (%) | 0 | 0 | 0 | None shown |
| Share of stock pay in development (%) | 0.2 | 0.2 | 0.2 | Judgment |
| Cash the company must keep ($m) | 6 | 10 | 12 | Cash swings by 20 to 30 a quarter. The Danske overdraft of about 9 covers part of that |
| US tax losses counted ($m) | 0 | 0 | 0 | US losses of 50.5 exist, but profits arise in Denmark, and limits after a change of ownership may apply. Counted at zero; the most they could add is about 0.30 a share |
| Share of income losses can offset (%) | 0 | 0 | 0 | See above |
| Other claims ($m) | 0 | 0 | 0 | Dangroup is inside costs. Leases are inside costs |
| Exit multiple on (1 EBITDA before stock pay, 2 sales) (#) | 2 | 1 | 1 | The bear case earns almost nothing |
| Year-5 EV / EBITDA before stock pay (x) | 5 | 9 | 11 | Primoco work in this project: the middle of five controlled European defence makers is 13.5x, less 15% for size and 15% for one product, is 9.8x. Less again here for weak controls. The bull grows faster |
| Year-5 EV / sales (x) | 0.5 | 1 | 2.5 | Bear only. AIRO sells at 0.6x today, AgEagle at under 0.1x, Draganfly below its cash |
| Year-10 EV / EBITDA (x) | 5 | 8.5 | 9.5 | Growth has slowed |
| Year-10 EV / sales (x) | 0.5 | 1 | 2 | Bear only |
| Dividends ($) | 0 | 0 | 0 | None expected |
| Weight: cash flow model (%) | 0.1 | 0.425 | 0.45 | What is left after the odds of a sale, split evenly. The bear case is mostly a sale or a sales multiple |
| Weight: year-5 exit (%) | 0.4 | 0.425 | 0.45 | As above |
| Weight: company sold at the end of 2028 (my odds of it) (%) | 0.5 | 0.15 | 0.1 | No holder controls it, and rivals are buying. In the bear case a board that cannot fund itself sells. Three of six drone makers on the Deals tab found a buyer |
| Sale: price / drone sales (x) | 0.5 | 1.1 | 2.2 | Winners got 4.2x to 4.8x at EBITDA margins of 32% to 42%; with the failures at zero the average is 2.3x. The base case earns about half those margins |
| Sale: least premium over the market price (%) | 0.25 | 0.25 | 0.25 | A usual bid premium |
| Sale: cost to close the rest, and the last year of the claim ($m) | 4 | 10 | 12 | Judgment |
| Order book outside the US: share that becomes revenue (%) | 0.55 | 0.75 | 0.95 | Past books brought in 69% to 82% in their window, on the most generous count. No signed share is published. Bear: only what past deliveries prove. Bull: late but complete |
| Order book in the US: share that becomes revenue (%) | 0.1 | 0.35 | 0.8 | The finance chief calls them "opportunities" and says the win rate is "harder to determine". One order is known |
| Share of gifts to Ukraine that goes on after a ceasefire (%) | 0.2 | 0.35 | 0.5 | No source gives a figure. Europe will still arm Ukraine, but scouts are used up in fighting |
| Price of an RQ-70 ($000) | 200 | 250 | 260 | Not published. Quantum's Vector was about EUR 180,000 in 2022 and its Falke EUR 404,000. Weak evidence |
| RQ-70 cost, share of price (%) | 0.6 | 0.5 | 0.45 | New product |
| Service cost, share of price (%) | 0.4 | 0.4 | 0.4 | Judgment |
| Share of depreciation in development (%) | 0.1 | 0.1 | 0.1 | Not disclosed |

### Yearly numbers, FY26 (Q4 only) to FY36

| Input | Case | Values | Why |
|---|---|---|---|
| Order book outside the US: when the counted part arrives (%) | Bear | 0.327, 0.533, 0.14, 0, 0, 0, 0, 0, 0, 0, 0 | Q4 lands about 8 short of the low guide after another slip |
| Order book outside the US: when the counted part arrives (%) | Base | 0.292, 0.558, 0.15, 0, 0, 0, 0, 0, 0, 0, 0 | Q4 set to meet the low end of the guide, 34.95 for the group. Management says the majority of the book comes within 12 months |
| Order book outside the US: when the counted part arrives (%) | Bull | 0.253, 0.61, 0.137, 0, 0, 0, 0, 0, 0, 0, 0 | Q4 beats the low end by about 3 |
| Order book in the US: when the counted part arrives (%) | Bear | 0, 0.5, 0.5, 0, 0, 0, 0, 0, 0, 0, 0 | The first US order came on 2 November 2026 and includes the RQ-70, which starts production in January 2027 |
| Order book in the US: when the counted part arrives (%) | Base | 0, 0.5, 0.5, 0, 0, 0, 0, 0, 0, 0, 0 | same |
| Order book in the US: when the counted part arrives (%) | Bull | 0, 0.55, 0.45, 0, 0, 0, 0, 0, 0, 0, 0 | same |
| RQ-35 for Ukraine if the war goes on: new units a year (#) | Bear | 0, 90, 320, 300, 280, 260, 240, 220, 200, 180, 160 | Donors move to Dutch, German and Ukrainian makers; the Dutch have already set aside EUR 250M for their own |
| RQ-35 for Ukraine if the war goes on: new units a year (#) | Base | 0, 160, 430, 430, 430, 430, 420, 410, 400, 390, 380 | About 600 a year came from the two large buyers in 2025 (79% of 90.9 at 0.1 each, less service). I use less: Ukraine now builds its own winged scouts. The 2027 figure is only what is not in the book yet |
| RQ-35 for Ukraine if the war goes on: new units a year (#) | Bull | 0, 210, 650, 700, 700, 700, 690, 680, 660, 640, 620 | Back to the 2025 pace. Germany has EUR 11.6B for Ukraine in 2027 and may sign deals to 2031 |
| Chance that a lasting ceasefire holds before the year starts (%) | Bear | 0, 0.04, 0.45, 0.65, 0.75, 0.8, 0.83, 0.85, 0.87, 0.88, 0.89 | Peace comes sooner |
| Chance that a lasting ceasefire holds before the year starts (%) | Base | 0, 0.026, 0.206, 0.326, 0.438, 0.53, 0.599, 0.658, 0.695, 0.723, 0.75 | Weighted over the cases this gives 3%, 30%, 45%, 55%, 62% and 78% in the end. See the Peace tab |
| Chance that a lasting ceasefire holds before the year starts (%) | Bull | 0, 0.01, 0.1, 0.18, 0.25, 0.32, 0.38, 0.43, 0.47, 0.5, 0.53 | The war drags on |
| RQ-35 for European armies' own use: new units a year (#) | Bear | 0, 40, 110, 150, 180, 200, 210, 215, 220, 220, 220 | Two or three small armies buy, then only replace losses |
| RQ-35 for European armies' own use: new units a year (#) | Base | 0, 100, 230, 360, 470, 560, 630, 690, 740, 780, 810 | Norway took 24 in 2026 and the Dutch army won value is not published. I assume two armies the size of the Dutch join each year to 2030. Slower after that as rivals fill the need |
| RQ-35 for European armies' own use: new units a year (#) | Bull | 0, 120, 420, 680, 900, 1100, 1270, 1420, 1550, 1660, 1750 | Framework deal with the NATO agency turns into a standard scout for about ten armies |
| RQ-35 for the US: new units a year (#) | Bear | 0, 5, 15, 30, 45, 60, 65, 70, 70, 70, 70 | US units buy a few; the Army stays with cheaper Skydio machines |
| RQ-35 for the US: new units a year (#) | Base | 0, 15, 80, 160, 240, 310, 370, 420, 460, 490, 510 | US drone sales were 0.1 in 2025. One order so far. The approved list keeps foreign rivals out but Phoenix must build them. Phoenix can make 1,200 a year |
| RQ-35 for the US: new units a year (#) | Bull | 0, 50, 230, 420, 620, 820, 990, 1130, 1250, 1350, 1430 | Phoenix fills by 2033 |
| Price of an RQ-35 ($000) | Bear | 100, 90, 84, 79, 76, 75, 75, 75, 75, 75, 75 | Skydio charges the Army about 20.8 and Ukrainian makers less still |
| Price of an RQ-35 ($000) | Base | 100, 96, 93, 91, 90, 90, 90, 90, 90, 90, 90 | The chief executive said "100,000-ish" in March 2026. The 10-K names discounting. I take 10% off by 2030, then flat, which is a fall after inflation |
| Price of an RQ-35 ($000) | Bull | 100, 99, 98, 97, 97, 97, 98, 99, 100, 101, 102 | In the Dutch tender price had a 1% weight |
| RQ-70 units a year (#) | Bear | 0, 0, 5, 10, 15, 18, 20, 20, 20, 20, 20 | Late, and not on the US approved list |
| RQ-70 units a year (#) | Base | 0, 5, 20, 45, 70, 90, 110, 130, 145, 160, 175 | Production starts in January 2027 and one US order is booked. About one RQ-70 for every ten RQ-35 by 2031 |
| RQ-70 units a year (#) | Bull | 0, 20, 70, 140, 210, 280, 350, 415, 470, 520, 560 | Sold beside the RQ-35 to the same armies |
| Service and spares, share of new product sales (%) | Bear | 0.05, 0.05, 0.05, 0.05, 0.05, 0.05, 0.05, 0.05, 0.05, 0.05, 0.05 | 8% in 2025 and 5% in nine months of 2026. It rises as the fleet with armies grows: the Dutch deal has seven years of support |
| Service and spares, share of new product sales (%) | Base | 0.05, 0.055, 0.06, 0.07, 0.08, 0.09, 0.1, 0.1, 0.1, 0.1, 0.1 | same |
| Service and spares, share of new product sales (%) | Bull | 0.05, 0.06, 0.07, 0.08, 0.09, 0.1, 0.11, 0.12, 0.12, 0.12, 0.12 | same |
| Cost to build an RQ-35 (cash, varies with volume) ($000) | Bear | 36, 37, 37, 37, 37.5, 38, 38, 38.5, 38.5, 39, 39 | Nine months of 2026: 24.5 of cost, less about 1.2 for service and 2.5 fixed, over about 599 units = 34.7. Danish and Phoenix wages rise; more volume offsets part of it |
| Cost to build an RQ-35 (cash, varies with volume) ($000) | Base | 34.7, 34.5, 34.5, 34.5, 35, 35.5, 36, 36.5, 37, 37.5, 38 | same |
| Cost to build an RQ-35 (cash, varies with volume) ($000) | Bull | 33, 33.5, 33.5, 34, 34.5, 35, 35.5, 36, 36.5, 37, 37.5 | same |
| Fixed cost of the drone factories (cash) ($m) | Bear | 0.9, 3.5, 2.5, 2, 2, 2, 2, 2, 2, 2, 2 | A straight line through seven quarters gives about 0.7 a quarter. Phoenix only made demo units until now; real output adds staff and rent |
| Fixed cost of the drone factories (cash) ($m) | Base | 0.9, 4, 5, 5.5, 6, 6.5, 7, 7.3, 7.6, 7.9, 8.2 | same |
| Fixed cost of the drone factories (cash) ($m) | Bull | 0.9, 4.5, 6, 8, 10, 12, 14, 15.5, 17, 18.5, 20 | same |
| Drone unit: development, selling and overhead (cash, before stock pay and before the 20% claim) ($m) | Bear | 9.3, 31, 20, 15, 14, 14, 14, 14.3, 14.6, 15, 15.3 | Cut back to the 2024 level (15.8) once orders fail |
| Drone unit: development, selling and overhead (cash, before stock pay and before the 20% claim) ($m) | Base | 9.3, 36.5, 37.5, 39, 41, 43, 45, 46.8, 48.5, 50, 51.5 | Q3 2026 ran at 9.0 a quarter. It was 17 a year before the claim in 2025. I assume the growth stops now that cash is short |
| Drone unit: development, selling and overhead (cash, before stock pay and before the 20% claim) ($m) | Bull | 9.5, 40, 50, 62, 75, 88, 99, 108, 116, 123, 129 | Grows with sales, to about 26% of them. Success costs money |
| Avionics revenue ($m) | Bear | 1.1, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0 | Closed at the end of 2027 |
| Avionics revenue ($m) | Base | 1.3, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5 | Falling since 2023 (9.4, 8.7, 6.9, about 5.6). Kept for its autopilots in the drones |
| Avionics revenue ($m) | Bull | 1.4, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15 | Drone autopilots sold to others |
| Avionics EBITDA ($m) | Bear | -1.4, -3, 0, 0, 0, 0, 0, 0, 0, 0, 0 | It loses about 4.5 a year in cash. The base case folds it into Phoenix and cuts its development spending |
| Avionics EBITDA ($m) | Base | -1.3, -3.5, -2, -1, -0.5, -0.5, 0, 0, 0, 0, 0 | same |
| Avionics EBITDA ($m) | Bull | -1.3, -3, -1.5, 0, 0.5, 1, 1.5, 1.5, 1.5, 1.5, 1.5 | same |
| Training revenue ($m) | Bear | 0.8, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0 | Management sees "limited synergies" and promised a decision by the end of 2026. I assume it is sold for nothing or closed in 2027 in every case |
| Training revenue ($m) | Base | 0.8, 1.4, 0, 0, 0, 0, 0, 0, 0, 0, 0 | same |
| Training revenue ($m) | Bull | 0.9, 1.6, 0, 0, 0, 0, 0, 0, 0, 0, 0 | same |
| Training EBITDA ($m) | Bear | -0.5, -1.5, 0, 0, 0, 0, 0, 0, 0, 0, 0 | It loses about 2.7 a year in cash |
| Training EBITDA ($m) | Base | -0.5, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0 | same |
| Training EBITDA ($m) | Bull | -0.5, -0.8, 0, 0, 0, 0, 0, 0, 0, 0, 0 | same |
| Electric aircraft: cash cost ($m) | Bear | 1.9, 3.5, 0, 0, 0, 0, 0, 0, 0, 0, 0 | Stopped in mid-2027 when cash runs short |
| Electric aircraft: cash cost ($m) | Base | 1.9, 5, 0, 0, 0, 0, 0, 0, 0, 0, 0 | Q3 2026 ran at 1.9 a quarter in cash. It has no sales. Stopped in the autumn of 2027, after the first flight, for lack of money. The finance chief said stopping "would provide a significant reduction to our cash burn" |
| Electric aircraft: cash cost ($m) | Bull | 1.9, 7, 2, 0, 0, 0, 0, 0, 0, 0, 0 | A partner takes it over in 2028 |
| Head office (cash, before stock pay) ($m) | Bear | 5.8, 18, 9, 7, 6.5, 6.5, 6.7, 6.9, 7.1, 7.3, 7.5 | Cut to little more than the cost of a listing |
| Head office (cash, before stock pay) ($m) | Base | 5.6, 20, 17, 15.5, 15.5, 16, 16.5, 17, 17.5, 18, 18.5 | Nine months of 2026: 20.8 less 2.4 of stock pay, so about 24.5 a year. Needing to sell shares at a low price forces cuts of a third by 2029 |
| Head office (cash, before stock pay) ($m) | Bull | 5.6, 21.5, 20, 20, 21, 22, 23.5, 25, 26.5, 28, 29.5 | Smaller cuts, then growth |
| Closing costs of units, and of staff cuts ($m) | Bear | 0.5, 4, 3, 1, 0, 0, 0, 0, 0, 0, 0 | No plan published. Judged from the size of the units |
| Closing costs of units, and of staff cuts ($m) | Base | 0, 2.5, 1.5, 0, 0, 0, 0, 0, 0, 0, 0 | same |
| Closing costs of units, and of staff cuts ($m) | Bull | 0, 1.5, 1, 0, 0, 0, 0, 0, 0, 0, 0 | same |
| Dangroup claim in force (1 = yes) (#) | all | 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0 | Five years from 1 January 2025. Renewal needs both sides. I assume it ends |
| Danish tax that US losses cannot reduce, share of the gap (%) | Bear | 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1 | In 2025 Denmark earned 26.8 and the US lost 23.9, and the group paid tax on the 26.8. Fees from head office to Denmark should narrow the gap over time |
| Danish tax that US losses cannot reduce, share of the gap (%) | Base | 1, 1, 1, 0.9, 0.8, 0.7, 0.6, 0.5, 0.5, 0.5, 0.5 | same |
| Danish tax that US losses cannot reduce, share of the gap (%) | Bull | 1, 1, 0.8, 0.6, 0.5, 0.4, 0.3, 0.3, 0.3, 0.3, 0.3 | same |
| Capital spending ($m) | Bear | 2, 3, 1.5, 1, 1, 1, 1, 1, 1, 1, 1 | Only repairs |
| Capital spending ($m) | Base | 2.2, 6, 4.5, 4.5, 5, 5.5, 5.5, 6, 6, 6.5, 6.5 | Nine months of 2026: 7.1. Most of the factory work is done; Denmark has 30% spare room |
| Capital spending ($m) | Bull | 2.4, 8, 10, 12, 13, 14, 15, 16, 17, 18, 19 | New plant at Rebild and a second line in Phoenix |
| Depreciation, share of plant (%) | all | 0.24, 0.24, 0.24, 0.24, 0.24, 0.24, 0.24, 0.24, 0.24, 0.24, 0.24 | Depreciation and amortization of 9.7 in nine months, of which I put about 2.4 on plant of 9 to 14 |
| Amortization of bought intangibles ($m) | all | 2.35, 9.2, 9, 8.8, 8.6, 8.4, 8.2, 8, 7.5, 7, 0 | About 2.35 a quarter. No cash and no tax effect (share deals), so it does not move the value. Would stop early if the aircraft unit is written off |
| Stock pay (%) | Bear | 0.04, 0.05, 0.05, 0.045, 0.04, 0.04, 0.04, 0.04, 0.04, 0.04, 0.04 | 3.9 in nine months of 2026, or 5.6% of sales. Fifth of a year at 1.3 in Q3 |
| Stock pay (%) | Base | 0.04, 0.05, 0.05, 0.045, 0.04, 0.04, 0.035, 0.035, 0.035, 0.035, 0.035 | same |
| Stock pay (%) | Bull | 0.04, 0.045, 0.045, 0.04, 0.04, 0.035, 0.035, 0.035, 0.035, 0.035, 0.035 | same |
| Interest earned on cash (%) | all | 0.02, 0.02, 0.02, 0.02, 0.02, 0.02, 0.02, 0.02, 0.02, 0.02, 0.02 | 0.7 net in nine months on about 45 |
| Receivables (%) | Bear | 0.15, 0.15, 0.15, 0.15, 0.15, 0.15, 0.15, 0.15, 0.15, 0.15, 0.15 | 13% to 15% of a year's sales at year ends, but 40% in June 2026. Swings of 20 to 30 inside a year do not show here |
| Receivables (%) | Base | 0.15, 0.155, 0.155, 0.155, 0.155, 0.155, 0.155, 0.155, 0.155, 0.155, 0.155 | same |
| Receivables (%) | Bull | 0.15, 0.165, 0.165, 0.165, 0.165, 0.165, 0.165, 0.165, 0.165, 0.165, 0.165 | same |
| Inventory (%) | Bear | 0.17, 0.18, 0.16, 0.16, 0.16, 0.16, 0.16, 0.16, 0.16, 0.16, 0.16 | 16% now, 13% at the end of 2025 |
| Inventory (%) | Base | 0.16, 0.16, 0.155, 0.155, 0.155, 0.155, 0.155, 0.155, 0.155, 0.155, 0.155 | same |
| Inventory (%) | Bull | 0.16, 0.17, 0.165, 0.165, 0.165, 0.165, 0.165, 0.165, 0.165, 0.165, 0.165 | same |
| Other current assets (%) | all | 0.062, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06 | 6.2% now |
| Payables and accrued (%) | all | 0.148, 0.145, 0.145, 0.145, 0.145, 0.145, 0.145, 0.145, 0.145, 0.145, 0.145 | 14.8% now |
| Customer advances (%) | all | 0.052, 0.05, 0.05, 0.05, 0.05, 0.05, 0.05, 0.05, 0.05, 0.05, 0.05 | 5.2% now. Advances are not taken off the cash today or at the exit, the same way in both |
| Other current liabilities (%) | all | 0.039, 0.035, 0.035, 0.035, 0.035, 0.035, 0.035, 0.035, 0.035, 0.035, 0.035 | 3.9% now, mostly owed to related parties |
| Planned share sales, after the 3% fee ($m) | Bear | 0, 18, 0, 0, 0, 0, 0, 0, 0, 0, 0 | Price below about $3.04 brings in the rule that caps sales at a third of the float a year |
| Planned share sales, after the 3% fee ($m) | Base | 0, 30, 8, 0, 0, 0, 0, 0, 0, 0, 0 | Cash is thin through 2028. The plan with Cantor allows 50 |
| Planned share sales, after the 3% fee ($m) | Bull | 0, 20, 0, 0, 0, 0, 0, 0, 0, 0, 0 | Sold early in 2027 as a cushion |
| Repayment of debt ($m) | all | 0.6, 0.57, 0, 0, 0, 0, 0, 0, 0, 0, 0 | All due within a year |
| Share price path used when shares are sold (multiple of today) (x) | Bear | 1, 0.8, 0.3, 0.2, 0.2, 0.2, 0.2, 0.2, 0.2, 0.2, 0.2 | One path per case: near today's price in 2027, then the case's own path. See the ShareSale tab |
| Share price path used when shares are sold (multiple of today) (x) | Base | 1, 0.9, 0.7, 0.8, 0.8, 0.9, 1, 1.1, 1.2, 1.3, 1.4 | same |
| Share price path used when shares are sold (multiple of today) (x) | Bull | 1, 1.9, 4, 4.7, 5.3, 6, 6.6, 7.2, 7.8, 8.5, 9 | same |

## Part 2. Key inputs read again in the filings, 25 December 2026

US$ thousands unless stated. "XBRL" is the company's tagged data at data.sec.gov (`shared/data/raw/facts_AIRO.json`), which I read apart from the statements in `accounts.csv` that feed the model.

| # | Input | In the model | In the source | Match | Source |
|---|---|---|---|---|---|
| 1 | Sales, nine months 2026 | 69,591 | 69,591 | Yes | XBRL, 10-Q of November 2026 |
| 2 | Sales, third quarter 2026 | 17,510 | 17,510 | Yes | Same |
| 3 | Sales 2025; gross profit 2025 | 90,907; 54,415 | 90,907; 54,415 | Yes | XBRL, 10-K 2025 |
| 4 | Operating loss, nine months 2026; 2025 | -28,637; -28,765 | -28,637; -28,765 | Yes | XBRL, both |
| 5 | Net loss, nine months 2026 | -29,444 | -29,444 | Yes | XBRL and the earnings release |
| 6 | Operating cash flow; capital spending, nine months 2026 | -27,112; 7,080 | -27,112; 7,080 | Yes | XBRL |
| 7 | Inventory; plant, 30 September 2026 | 18,368; 13,662 | 18,368; 13,662 | Yes | XBRL |
| 8 | Goodwill; equity, 30 September 2026 | 567,447; 707,891 | 567,447; 707,891 | Yes | XBRL |
| 9 | Stock pay, nine months 2026 | 3,918 | 3,918 | Yes | XBRL and the release |
| 10 | Drone sales; gross profit, nine months 2026 | 62,882; 38,409 | 62,882; 38,409 | Yes | 10-Q segment note, read on the page |
| 11 | Depreciation and amortization, nine months 2026 | 9,651 | 9,651 in the release. XBRL tags 7,856, which leaves out part of it | Yes, to the release | Earnings release, EBITDA table |
| 12 | Dangroup claim | 20% of Sky-Watch EBITDA, 1 January 2025 for five years, renewable | "20% of Sky-Watch EBITDA as an incentive bonus", "commencing on January 1, 2025 for an initial term of five years, which shall renew upon mutual agreement" | Yes. The paid amount differs: $6.2M in April in the proxy, $6.1M in June in the 10-Q | Proxy 2026 |
| 13 | 2026 guide | Low end of 15% to 25% growth, EBITDA "negative mid- to high-teens" | Same words | Yes | Earnings release, November 2026 |
| 14 | Edge Autonomy deal | $925M, sales 222M, EBITDA 72M | Same | Yes | Redwire release, January 2025 |
| 15 | Ceasefire odds | 17.5% by 31 March 2027, about 44% by 31 December 2027 | Same, with $27,000 traded in the later contract | Yes | Rio Times, 5 November 2026 |
| 16 | Growth base rate | 20% grew more than 25% a year over five years, after inflation | 4.8 + 3.2 + 3.0 + 1.9 + 7.2 = 20.1% | Yes | Base Rate Book, Exhibit 4, sales up to $325M |

**History.** Three years and the last eight quarters tie to the filings: net income, balance sheet, change in cash, operating result and segment sales all come out within $1,000 or rounding. Two choices: $0.259M of electric aircraft sales in 2023 sits in avionics, and fourth quarters are the year less nine months. Other income is a plug between the operating result and pretax result. Balance sheets for March, June and September 2024 were never published.

**Not checked again:** RQ-35 deliveries to Ukraine, rivals' prices, and the budgets of Germany and the Netherlands. These come from the dossier.

## Part 3. What changed after the first run, and by how much

US$ a share. The first run with the price path solved gave 0.19 bear, 1.00 base, 14.11 bull, 2.60 weighted, with a start-buying range of 2.56 to 3.42. That is a **Watch** at 3.46, by four cents.

| # | Change | Why it holds whichever way the value moves | Effect on weighted value | Top of range after it |
|---|---|---|---|---|
| 1 | Bear costs from 2029: drone overhead 14 to 8.5, head office 6.5 to 2 | The company was selling shares at cents every year to 2036. No board can do that. The drone unit ran on 8.1 in 2023 | +0.07 (bear 0.19 to 0.35) | 3.50 |
| 2 | Base share sales 30 and 8 cut to 20 and 9 | My own volume and float check failed. Selling 30 in 2027 broke the small-company rule at the price of that case | -0.01 (base 1.00 to 0.97) | 3.49 |
| 3 | Big idea: 60M shares, was 85M | The 85M was built on the base case. A company that gets there sells shares at the prices of a success. One price path per case | None. Range only | 3.63 |
| 4 | 0.7M unvested stock units taken out of the share count | Their cost is already in future stock pay. The model guide says never both | +0.06 | 3.70 |
| 5 | Head office held to what the group can pay for, from 2029, at least 8 | Same reason as 1, now as a rule for every case. Head office cost 5.6 in 2023 and 3.4 in 2024 | +0.07 (base 0.98 to 1.16) | 3.77 |

Four of the five moved the value up, and together they moved the signal from Watch to Start buying. I made them for the reasons shown, not for the signal, but a reader should know it. Changes 1, 2 and 5 remove outcomes that could not happen. Change 3 rests on my judgment: with 85M shares the top is 3.63 and the signal is the same.

**Odds kept.** After the first run I looked up how often small companies grow as fast as the bull case. I fixed the rule before I read the table: keep 15% if the share lies between 10% and 20%. It is 20.1%, on a sample that flatters, so I kept 15%.

**No value effect:** labels, two cross-check multiples on the SumOfParts tab (5.8 to 6.1 and 11.9 to 12.2, to match the Deals tab), wording, and the solved share price path, which `path.py` works out again after each change.

## Part 4. Round two, after the review: how I make the list behind the case odds

Written before any company was counted, 25 December 2026.

**The question.** Of companies like AIRO, how many ended five years later nearest to my bear, base or bull case?

**Who is on the list.** Every company in the SEC's tagged data (XBRL frames at data.sec.gov) that had sales of $50M to $200M in 2010, 2015 or 2020, the three starts for which five-year windows do not overlap. It must be a maker of hardware for defence, aircraft or communications by its SEC industry code: 3480 to 3489 (ordnance), 3661, 3663, 3669 (telephone, radio and other communications gear), 3720 to 3729 (aircraft and parts), 3760 to 3769 (missiles and space), 3812 (navigation and search), 3827 and 3829 (optical and measuring instruments). Chips, computers and medical devices stay out, because their economics differ. A company can count once per start.

**One or two main customers.** Its yearly report for the start year must name a customer or the government as a large share of sales. I test this with the SEC's full-text search for a fixed set of phrases. If the search cannot be made for a company, it stays in.

**Losers stay in.** A company with no accounts five years later is looked up in its SEC filing list: bankruptcy notice, takeover papers, or neither.

**Where each one goes.** By sales in year five over sales in the start year, and by EBITDA before stock pay (operating result plus depreciation, amortization, stock pay and goodwill write-offs) over sales in year five. My cases have 2031 over 2026 sales of 0.33, 1.36 and 3.3. The borders are the geometric middles.
- **Bull:** sales at least 2.1 times the start, and an EBITDA margin of at least 16%, the middle between my base and my bull.
- **Bear:** sales below 0.67 times the start; or a negative EBITDA in year five; or a bankruptcy.
- **Base:** everything else, including fast growth at a thin margin.
- **Taken over before year five:** the same borders turned into yearly growth (-7.7% and +16% a year), on the last yearly accounts. A year-one takeover has no growth to measure and goes to base, unless it lost money, which is bear.

**The rule for the odds.** The shares of the list, rounded to a whole percent, become the case odds. No adjustment for taste. The big idea's odds, if it stays, come out of the bull's. I also show the companies that lost money at the start, and a second list of small drone makers known today. Neither sets the odds: the second is picked by who is known today and most began far smaller.

**The rule for the big idea, also written before counting.** It needs sales about 17.6 times today's within ten years (AeroVironment's size). On the same list, for the 2010 and 2015 starts, I count how many reached 17.6 times in ten years. That share becomes its odds, taken out of the bull's. If none did, I have no source for its odds, and I leave it out.

**What the count gave.** 86 entries fit the size and trade rule. 63 of them pass the customer rule. The full list, with every company's sales, margin and place, is in `data/processed/similar_companies.csv` and in the Similar tab.

| Group | Companies | Bear | Base | Bull |
|---|---|---|---|---|
| **Counted by my rule** | **63** | **19 (30.2%)** | **40 (63.5%)** | **4 (6.3%)** |
| All 86, no customer rule | 86 | 24 (28%) | 56 (65%) | 6 (7%) |
| Defence and aircraft codes only, customer rule on | 14 | 4 (29%) | 9 (64%) | 1 (7%) |
| Lost money in the start year | 13 | 5 (38%) | 8 (62%) | 0 |

The four in the bull are Axon (2015), Camtek (2020), CyberOptics (2020, bought in 2022) and Powerfleet (2020, by merger). Ten of the 63 grew sales 2.1 times or more, which is 16%. Most of them failed the margin half. That explains the gap to my old 15%: it counted growth and forgot profit.

**Three choices the rule left open, settled before the odds went into the model.** (1) Three companies left the exchange without a bankruptcy notice or takeover papers and stopped filing (Alvarion, Telestone, Ability). I put them in the bear. (2) Companies that file foreign yearly reports cannot be searched with these phrases. They stay in, as the rule says. (3) Nine searches failed on the SEC's side the first time. I repeated them until all worked. Before that the count was 64: 20, 40 and 4.

**Weak points of the list.** Small companies hardly filed tagged data for 2010, so that start is thin. The phrase search misses some companies with one main customer (CPI Aero, for one). Most names make communications gear or instruments, not drones. Only 14 are in defence or aircraft, and they give nearly the same odds.

**Case odds: bear 30%, base 64%, bull 6%.** They were 45%, 40% and 15%.

**Big idea: left out.** None of the 35 companies with ten years of accounts reached 17.6 times its sales. The best were Axon at 14.0 and Ubiquiti at 9.4. I have no source for odds above zero, and the reviewer is right that it is my bull carried on. The Frontier tab stays as a picture, at 0% odds.

**Known drone makers, shown and not used.** Of fourteen drone makers I looked up, three were bought at good prices (Edge Autonomy, Arcturus, DZYNE), five went bankrupt (Nordic Unmanned, PrecisionHawk, CybAero, Swoop Aero, Aerit) and six trade 64% to 99% below their peak (Red Cat, Unusual Machines, AgEagle, Draganfly, ZenaTech, ParaZero). Nearly all were far smaller than AIRO.

## Part 5. Every changed input and its reason, written before the run

| Input | Before | Now | Reason |
|---|---|---|---|
| Case odds | 45/40/15 | 30/64/6 | The count above |
| Big idea odds | 2% of all cases | 0% | The count above |
| Ceasefire odds, base case, 2027 to 2036 | 2.6% to 75% | 2.7, 25, 38, 48, 56, 62, 67, 70, 73, 75% | Not a new view. The average over the cases must stay at my overall odds (3%, 30%, 45% ...) when the case odds change |
| Head office, starting point | 24.5 a year | 19.6 a year | 20.8 in nine months, less 2.4 of stock pay, less 3.7 for the two payments to insiders. Both notes say the 3.7 sits in general and administrative cost (10-Q note, R21; 10-K note, R24). In Q2 2025 the payments were 2.0 and the drone unit's whole administration was 1.748 (Q2 10-Q, R47), so they cannot be in the drone unit |
| Head office by year | base 5.6, 20, 17, 15.5 ... 18.5 | 4.9, 16, 13.6, 12.4, 12.4 ... 14.8. Bull 4.9, 17.2, 16, 16 ... 23.6. Bear 5.0, 14.4, 7.2, 3, 2 | Same percentage cuts as before, from the right start |
| Payment to insiders | 20% of drone EBITDA to 2029 | 22.5% to 2029, then 2.5% | The 2026 proxy: a director gets "annual variable compensation equal to 2.5%" of Sky-Watch EBITDA, with no end date and 30 days' notice. The 10-K expense of 6.5 in 2025 is 22% of my drone EBITDA of 29.5, which fits |
| One-off to Dangroup | none | 0.2 in Q4 2026 | DKK 1.3M due by 15 December 2026 (10-Q note) |
| Exit multiples | 9x and 11x in 2031, 8.5x and 9.5x in 2036 | Set by a rule: the middle between (a) 9.8x EBITDA after stock pay and before the extra Danish tax, and (b) what the case's own later cash flows are worth at 13% | (a) is 13.5x for five European defence makers less 15% for size and 15% for one product. Peers count stock pay as a cost and pay no such extra tax, so both sides now match. (b) keeps the multiple honest. The engine wants a multiple of EBITDA before stock pay and after the tax, so path.py converts it. The Multiples tab shows both |
| Share price for new shares | 2027: 65% today's price, 35% the case's value | The case's own value that day. In 2027 never above today's price, in 2028 never above the middle between today's price and the case's value | A buyer in early 2027 does not know which case is true. The old rule let base and bear sell shares at twice their worth, and the bull at $8.08 |
| New shares, amount | bear 18; base 20 and 9; bull 20 | The same plans, base 2028 now 12, but cut to what volume and the small-company rule allow at that price | At the case's own price the limits bite sooner. If cash still falls below the floor, the model sells more at the same price, as a private rescue sale |
| Cash inside the year | not tested | June 2027 low point, by case. Any gap left after the overdraft costs 25% of the gap | In the first half of 2026 customers and stock tied up 33.8, or 71% of drone sales in those months. The model repeats that in 2027, pays the 2026 insider claim in June, and assumes all of the year's planned shares are sold by then. 25% is my judgment of the discount and warrants in a rescue |
| Bull price in a sale of the company | the market price plus 25%, $24.09 | 2.7x drone sales, no floor | Two ways: winners' 4.6x scaled to the bull's margin and cut 30% gives 3.0x; 9.8x the unit's EBITDA after stock pay and 8 of office gives 2.5x. The base gives 1.6x and 0.5x, so 1.1x stays |
| Order book outside the US, bear | 55% | 65%, with the same dollars in Q4 2026 | On drone sales alone the three past books brought in 64%, 74% and 75% in their window. The bear takes the lowest |
| Closing costs, 2027 | base 2.5, bull 1.5, bear 4 | base -0.9, bull -1.9, bear 2.3 | Training has 6.8 of plant, mostly aircraft (10-Q, R48). I count half in base and bull and a quarter in the bear. Judgment |

**Looked at and kept.** Base order book outside the US at 75%: the record is 64% to 75% inside the window, and some orders come later. Base sales in 2027 near 100 for drones: 64% to 75% of a 200 book is 128 to 150 over about 15 months, less about 33 in Q4 2026, which gives 95 to 117. The reviewer would centre on 105 to 125 for the group; my base is about 107. RQ-70 units and price: still no source, so the what-if table shows it. Discount rate, long-run margins and odds of a sale: no new evidence.

**Order of work.** All of the above goes in together. One run. The shared rule gives the signal. No input changes afterwards except to repair a plain error, which I would list below with its size.

## Part 6. The run, and the dated events

**The run.** Bear 0.23, base 1.39, bull 11.39. Weighted 1.64. Start buying 1.43 to 1.90, buy more 1.13 to 1.43. At 3.46 the engine says too dear. No input was changed afterwards.

**Dated events, odds written before their ranges were worked out.** The cases stay as they are. Only their odds move, by how likely the news is in each case.

- **The 2027 sales guide, with the 2026 results in late March 2027.** Good news is a middle of $125M or more, the reviewer's own mark. The company's guides have been near the mark: 2025 came in about 5% above its guide of 86.9, and 2026 is landing about 4% under the middle of its guide. I assume a guide 4% above what the case delivers, give or take 15%. My cases sell 75, 107 and 162 in 2027. That gives a chance of 1%, 22% and 95%.
- **One signed order of $50M or more from a named army, by the end of 2027.** None has ever been published. The largest value known is far smaller. Judgment: 3%, 12% and 60%.
- **A ceasefire that holds by mid-2027.** Here the inputs move, not the odds: the chance in 2027 is set to 50% and to 100% from 2028, in every case. My odds of it by then are about 15%, half of my 30% for the whole year.
