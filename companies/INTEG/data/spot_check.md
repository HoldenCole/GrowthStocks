# Integrum: inputs written down before the first run, and checks against filings

## 1. Rule for the odds, written before I looked at what became of the companies (26 December 2026, 08:24 UTC)

The list is `data/processed/tiny_device_record.csv`: US device companies with sales of $5M to $30M. I take the first case of each company with growth of 10% to 20% in the start year, because Integrum grew 11.6% in twelve months.

- Sales five years later under 1.3 times the start: bear.
- 1.3 to 2.5 times: base.
- 2.5 times or more: bull.
- A company that stopped reporting: bought (a tender or merger form on file at the SEC) counts half base and half bear if I cannot see its growth, because buyers take good and bad ones. Any other end counts as bear.
- Second reading: the same rule on all first cases with growth of 0% to 20%, because five points of growth is within the noise.
- I take the middle of the two readings and round to 5 points. At most one shift of 5 to 10 points for a reason special to Integrum, named here before the run.

## 2. The count and the odds (written 26 December 2026, 08:29 UTC, before the first run)

Fates come from the SEC's list of filings for each company (data.sec.gov, read 26 December 2026). List: `data/processed/odds_rule.csv`.

| | Companies | Bear | Base | Bull | Bought within five years |
|---|---|---|---|---|---|
| Growth of 10% to 20% at the start | 27 | 13.5 (50%) | 8.5 (31%) | 5 (19%) | 5 (19%) |
| Growth of 0% to 20% at the start | 49 | 23.5 (48%) | 15.5 (32%) | 10 (20%) | 9 (18%) |

Middle of the two, rounded: 50 / 30 / 20. **One shift of 5 points from bear to base: 45 / 35 / 20.** Reason, named now: first operations rose 24% in the last six months, faster than this group at its start, and the cost cuts brought the company close to break-even. Middle sales after five years in the groups: 0.71, 1.57 and 6.9 times. My bull stays far below 6.9 times, because there are not enough patients under today's label.

## 3. Inputs, chosen before the first run (same time)

Money in SEK million unless shown. Years end on 31 October, because the company's quarters end then and the April year no longer exists. FY27 is November 2026 to October 2027. One rate for the dollar: 10.507714 kronor (European Central Bank, 24 December 2026).

**Correction to the dossier.** It turned US sales into dollars at today's rate and got US$59,000 a patient. The average rate of the twelve months was 9.44 kronor, so the true figure is about US$65,800. At today's rate the same dollars bring 11% more kronor. That lifts my sales, and the dollar part of the costs.

| Input | Bear | Base | Bull | Reason |
|---|---|---|---|---|
| US first operations, FY27 / FY29 / FY31 / FY36 (127 in the last twelve months) | 122 / 115 / 118 / 130 | 143 / 175 / 207 / 285 | 158 / 240 / 337 / 540 | +5% over twelve months, +19% over the last six. Built as waiting pool x share treated a year x payer access |
| Waiting pool in the US | 6,500 at the start, plus 217 a year, less those treated | same | same | 603 new people a year who suit it (Young 2025) x 36% with skin trouble. 6,500 = 30 years of that: judgment |
| Payer access, today = 1 | 0.98, 0.93, then 0.90 | 1.00 to 1.15 in FY31, 1.30 in FY36 | 1.05 to 1.50 in FY31, 1.80 in FY36 | VA and Anthem pay, Aetna does not. Bear: one payer tightens or a press-fit rival is approved. Bull: insurers follow Anthem and a billing code comes |
| Other first operations, FY27 / FY31 / FY36 (68) | 62 / 62 / 67 | 76 / 106 / 145 | 86 / 172 / 262 | Germany and Ukraine. Bear: Ukraine's program stays a pilot |
| US income per first operation, system only, US$000 | 57.5, flat | 57.5, +1% a year | 57.5, +2% a year | Without study income and currency, sales grew as fast as operations, so price did not rise |
| Parts for earlier US patients, US$000 a patient a year | 1.7 | 1.75 | 1.8 | My split: about an eighth of US sales. 600 US patients to date is my estimate from past sales |
| Income per first operation elsewhere, SEK million | 0.34, flat | +1% a year | +2% a year | 23.1 over 68 |
| Study income, FY27 on | 2, then 0 | 5.5, 4, 2, 0 | 8, 8, 6, 4, 2, 0 | 6.2 in the last six months. Below-knee study runs to 2028 |
| Product cost, % of sales | 18% | 17% | 16.5% to 16% | 16.7% last quarter, 18.2% the quarter before without the customs refund |
| Commissions, freight, storage, % of sales | 13% | 13% | 13% | 11.9 moved in 2025/26 (13.0% of sales) |
| Other running costs, FY27 / FY28 / FY31 | 88 / 78 / 74 | 90 / 96 / 118 | 95 / 109 / 158 | 88.5 a year at the last six months' pace, all development staff included, about 92 at today's dollar with 40% of it in dollars. Of that I show 4 as development. Bear: the board cuts. Base: +7% a year. Bull: +14% to +12% |
| Development (own staff 4 and bought-in 4) | 7, 4, 3 ... | 8 to 9.5 | 9 to 14 | All booked as cost. The company puts most of it on its balance sheet |
| Share pay | 1% of sales | 1% | 1% | None reported: options are sold at market value. I count about 370,000 a year as a cost |
| New money for the plan | 30 in FY27, 20 in FY28, 10 in FY29 | 25 in FY27 | 30 in FY27 | They sold shares in Feb 2025, Dec 2025 and Sep 2026, 32 a time on average. Sold on the market path at 15% below it: past discounts averaged 7.7%, and costs took about 8% more |
| Shares in FY31 against today, at least | 1.5 | 1.3 | 1.2 | Guide. The rest is sold in FY29 to FY31 at the lower of the path and the worth in the case |
| Discount rate | 12% | 12% | 12% | 10% for a steady company; two points more for a tiny one that loses money |
| Sale multiple FY31 and FY36 | 0.5 x formula | formula | formula | `fair_multiple.py` with the ratio of 14 limb and bone companies. Development as cost, write-offs of old development added back |
| A buyer within five years | 18% | 18% | 18% | 5 of 27 and 9 of 49 in the list. The price is the case's own at the end of FY29 plus 30%. SEK 44 is not used |
| Weights | Cash flows 41%, FY31 price 41%, buyer 18% | | | |
| Big idea | 3% | | | 4 of 47 list companies that started in 2011 to 2015 reached 13 times their sales in about ten years. It needs three things at once, so I take about a third of that |

**Tiny listed device companies**, named before I looked at their prices: Bactiguard, OssDsign, Promimic, Episurf, ClearPoint Neuro, CVRx, Myomo, Lifeward, Ekso Bionics, IRIDEX, NeuroOne, Xtant. Rule: drop those that changed business. Ekso became a computing company in 2026, and Episurf's sales rose more than sixfold through a purchase. Ten are left.

**Next report, 11 February 2027.** It covers two months. Good = 32 or more first operations in November and December. My cases give 27, 32 and 36, with a spread of 6.6 to 8.0. So the chance of good is 25%, 53% and 70% by case, 44% in all. A good report moves the odds to 25 / 43 / 32, a weak one to 60 / 29 / 11.

**What I expect the word to rest on:** first operations a year. I will not change these inputs because of the value that comes out. Any later change is listed in part 5.

### Smaller inputs, same status (26 December 2026, 08:32 UTC, still before the first run)

| Input | Value | Reason |
|---|---|---|
| Receivables, % of sales | 27% in FY27, then 25% | 29% of twelve-month sales in October, but 24% of the last quarter's yearly pace |
| Stock, % of sales | 23.5%, falling to 20% by FY32 | 27% in October. Stock has stayed near 30 for two years while sales rose |
| Prepaid 3%, payables 10%, other short debts 4% | flat | October 2026 |
| Tools and machines bought | bear 1; base 1.5 to 2.5; bull 2 to 4 | 5.4 on the balance sheet, five-year life. Worn down by 33% a year |
| Leases | renewals of 1.7 a year, matched by new lease debt | 2.3 owed today |
| Old development (67.3) | written off at 7 a year | Six-month charge 5.3, less leases 0.8 and tools 1.0. No new development goes on the balance sheet in my model |
| Tax | 21% | The 2026 annual report counts 37.1 of tax value on 180.3 of old losses, so 20.6% in Sweden |
| Old losses I expect to use | 60 / 150 / 180, against up to 80% of a year's profit | 180.3 in April 2026, no end date (annual report). The 80% is my guess, for profit taxed in the US |
| Growth after the fade | 1.5% / 2% / 2.5% | Judgment |
| Return on new capital after year ten | 10% / 15% / 20% | Judgment |
| Long-run margin | each case's own margin in FY36, old write-offs added back, at least 3% | Rule |
| Share price path | even yearly steps from SEK 12.50 to the case's own FY31 price, then even steps to FY36 | Guide, point 6a |
| Least cash | 12 | About five weeks of costs |
| Quarters of FY27 and FY28 | 22%, 25.5%, 25.5%, 27% of the year | November to January was the weakest quarter in the last twelve months (38 of 195 first operations) |
| Big idea in 2036 | 2,000 first operations at the bull's price, 9,000 people with an implant buying parts, 25% margin, 24 times operating profit, 42 million shares, no cash | Below-knee label, broad payment and e-OPRA on sale, all together. The 2,000 is judgment: I found no count of below-knee candidates |

**Check I set for the patient numbers:** no case may treat more than 60% of new people who suit it plus the pool's own yearly inflow by FY31, and the pool may not run empty by FY36.

## 5. What I saw, and what I changed afterwards

**First result, 26 December 2026, 08:39 UTC, inputs exactly as in part 3:** bear 2.68, base 9.08, bull 27.47. Weighted 9.88. With 3% for the big idea the fair value is 11.84 and the start range is 10.33 to 13.78. (Before that, one run gave nonsense because I had divided by the dollar rate the wrong way round. That was a unit fault, not an input.)

**Change 1: money raised in the bear.** I had written 30, 20 and 10 (60 in all). The bear uses about 43 before it stops burning, and starts with 31. So it needs about 35, not 60. The guide (shares, 6a) lets only shares sold for a real need fetch the market path; the rest must fetch no more than the case's own worth. The other 25 broke that rule and made the bear look better. New: 25 in FY27 and 10 in FY28. This would be right whichever way the value moved.

**Change 2: the big idea no longer counts.** At my 3% it is worth SEK 2 a share and it alone lifted the word from Watch to Start buying. The guide says it must not decide the word. So value and ranges leave it out, and the memo shows both. The word is Watch.

**So my first run said Start buying, and I publish Watch.** Both changes lower the value: from 11.84 to 9.83. Neither came from a wish to reach a number: change 1 is a rule of the guide that I had broken, change 2 is a rule for how to publish.

**The bear against the record.** In my bear the share is worth 0.41 times today's price after five years, with odds of 45%. Past small loss-makers priced under 4 times sales: the worst 35% were worth 0.29 (all years together) or 0.65 (average of start years). My bear lies between the two, so I left it. The row for all small loss-makers says 0.31 for the worst 40%. A bear moved down to that row takes about SEK 0.3 off the weighted value, and the word stays Watch.

**Faults found in tabs, no effect on any value:** the list of companies in the odds tab dropped two that sit in different groups in the two readings; the audited years picked English lines and missed two Swedish reports; one sentence about the base case promised a profit in 2029, but the model shows an operating profit from 2032.

**One test I redefined after seeing it:** "the pool is half as big" at first also halved today's 127 operations, which is wrong, because those are known. Now it starts from the same 127 and the smaller pool runs down.

**The patient check I set beforehand:** in 2031 my cases treat 118, 207 and 337 people in the US, against 820 a year who are new or join the pool: 14%, 25% and 41%. In 2036 the bull treats 540, or 66%, and the pool still holds 5,100. Passed.

**After the outside review (26 December 2026):** no input changed, so no value moved. I corrected text, checked the reviewer's sources and added tests: costs 5% up and down, buyer odds of 25%, the dollar at its twelve-month average, and better payers only from 2029. See `review.md`.

## 6. Ten key inputs against the filing (read again 26 December 2026)

Source: interim report August to October 2026, unless shown. SEK thousand.

| Input | In the report | In the model |
|---|---|---|
| Sales, quarter | 32,753 | 32.753M |
| US sales, quarter | 26,360 | 26.360M |
| Other sales, quarter | 6,393 | 6.393M |
| Product cost, quarter | 5,471 | 5.471M |
| Cash | 30,996 | 30.996M |
| Shares | 29,334,701 | 29.334701M, plus options by the usual method |
| Receivables / stock | 30,361 / 29,123 | same |
| Development on the balance sheet | 67,224 | same |
| Equity | 196,015 | same |
| First operations, quarter / six months | 56 / 104 | same |

## 7. The account checks that fail

21 of 253 sums in the dossier do not tie. The model's AuditedYears tab lists each with its reason. The ones that touch the model:

- **Cash flow by line, 2023/24 and 2025/26.** The four quarters and the full year split cash differently between operating and financing (gap 0.4M and 2.2M). Total cash ties. I use the quarters as printed.
- **Audited against year-end reports, 2021/22 to 2024/25.** Small audit changes: 0.25M on the 2024/25 operating result, 0.14M on the 2023/24 result. The quarters were never restated. The tab shows both.
- **2022/23 result:** 16.2M loss audited, 3.7M in the year-end report, because of tax. This lies before the model's first year.
- **Rounding of up to 0.003M** in the quarters sits in "other short debts", so that each balance ties.
- Two failing checks are misprints in old reports (H1 2023/24 and Q2 2024/25). The parts add up and I use the parts.
