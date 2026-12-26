# Skeptic review of MP and what changed

**Where it stands: Avoid.** The price of $41.56 (24 December 2026) is 116% above the top of my start-buying range. With the sale multiples I used before, it is Avoid too. The newest change is first. The older section stands as it was written then.

# Year-five sale multiples, 26 December 2026

One formula now sets the sale multiples of every company outside drugs (`screen/frontier/multiples.md`, section 8). Miners and others priced on plant do not use it. The inputs are in `data/processed/multiple_inputs.json`, written before the run.

**Which part of MP can the formula judge?** Only the first magnet plant. All multiples below are EV/EBITDA from StockAnalysis, read 26 December 2026.

| Part | Method | Named companies | Used |
|---|---|---|---|
| Mine | EBITDA multiple | Freeport 8.0, Albemarle 5.8, Southern Copper 11.1, BHP 7.0, Rio Tinto 6.7, Lynas 52.7 | 13x, as before |
| 10X: one buyer, cost plus a fixed sum, ten years | EBITDA multiple | SunCoke Energy 5.8, Hess Midstream 8.2, Clearway Energy 13.7 | 8x, as before |
| First magnet plant: sells to GM and Apple | The formula | Nine listed magnet makers for the industry ratio | 2.1x sales in base, 2.5x in bull |
| Floor payments | Present value | None needed | As before |

| US$ per share, price 41.56 | Before | After | Test: my old multiples, 13x for mine and plant |
|---|---|---|---|
| First magnet plant in FY31, base / bull | $763M / $1,614M | $700M / $1,252M | $763M / $1,614M |
| All of MP in FY31, times sales, base / bull | 2.6 / 5.5 | 2.5 / 5.4 | 2.6 / 5.5 |
| Bear / base / bull value | 4.02 / 7.95 / 32.74 | 4.02 / 7.89 / 32.27 | 4.02 / 7.97 / 32.72 |
| Weighted value | 13.17 | 13.02 | 13.17 |
| Start buying / buy more | 14.56 to 19.42 / 11.34 to 14.56 | 14.41 to 19.22 / 11.26 to 14.41 | 14.57 to 19.42 / 11.34 to 14.57 |
| Signal | Avoid | **Avoid** | **Avoid** |

| Formula inputs for the first magnet plant, FY31 | Base | Bull |
|---|---|---|
| Sales with its own NdPr | $339M | $492M |
| Sales growth, FY31 / FY32 | 20% / 10% | 6% / 12% |
| Gross margin / operating margin after stock pay | 21% / 6% | 29% / 16% |
| Lower quartile / middle / upper quartile, times sales | 1.5 / 2.1 / 2.9 | 1.9 / 2.5 / 3.6 |

**Margins checked, because the formula counts them again.** The plant's own EBITDA margin looks high (28% in the base) because MP reports its sales without the metal. Listed magnet makers buy their metal and count it. So I put the metal in sales and in cost, and took off depreciation, stock pay and a share of the head office. That is why the operating margin is only 6%. The profit on the metal stays with the mine.

**Industry ratio: 0.61, which counts as 0.85.** USA Rare Earth was already named. I listed eight more magnet makers before I saw their ratios. They sell at 0.36 (Neo Performance) to 1.18 times the formula, and USA Rare Earth at 6.1. Five have no forecast, so their growth of the last twelve months stands in. With only the four that have one, there would be too few to adjust: the weighted value would be $13.16. The word was Avoid before this step and is Avoid after it. The evidence is thin.

**Shares.** No change. The count in FY31 is 1.38 to 1.40 times the shares issued today, because the notes, the preferred stock and the warrant are counted from day one. MP's issued count did not grow in the last five years.

**The bear against the record.** The bear is a break-up in 2029, so I kept it. It pays $5.36 then, or 13% of today's price. The record's worst quarter kept 7% where the start was above 20 times sales, and 46% for other large loss-makers. MP starts at 21.5 times.

**The chance of losing half** is about 65% (`shared/scripts/half.py`, the same sum for every company): 62% from my own cases, 64% from past companies that sold above 20 times sales.

**A check on the whole company.** If the formula judged all of MP, it would give 2.65 times sales in the base and 4.79 in the bull, and a weighted value of $12.70. So the two ways agree.

**What would it take to reach today's price?** Buyers would have to pay for scarcity for good. At 30 times EBITDA for the mine the top of the range is $26.58. With the bull case certain it is $40.83, still just under the price.

**Also moved:** the price, from $40.08 (23 December) to $41.56.

# First review, 24 December 2026

A fresh reader with no stake in the model attacked it. Full text: `data/skeptic_raw.md`. The reader rebuilt the base case independently and matched the workbook, then raised 14 objections. I re-opened the sources for every one called an error. Weighted value moved from $11.36 to $13.17 and the buy price from $8.52 to $9.87. The verdict stays Avoid.

| Value per share | Bear | Base | Bull | Weighted | Buy below |
|---|---|---|---|---|---|
| Before | $1.33 | $4.85 | $34.39 | $11.36 | $8.52 |
| After | $4.02 | $7.95 | $32.74 | $13.17 | $9.87, or $12.41 with 10% Frontier odds |

| # | Objection | Verdict | What I did |
|---|---|---|---|
| 1 | "Over $650M" is a minimum, not a full-output upside figure | Right. The finance chief said it "just assumes the minimum contracted EBITDA" for 10X (Q2 2025 call), and slide 7 of the July 2025 deck stacks it that way | Memo, Guidance tab and research.md corrected. New Bridge tab goes from $650M to my $460M in 2032 line by line. The largest line is cost, -$182M. I did not raise the base to $650M |
| 2 | Management gave a cost target and no case reaches it | Right. "From the 60s range to the 40s range", Jefferies, 4 September 2025. Speaker not named | Bull now reaches it: about $45 a kilo from 2028 (before: $49 at best). Base settles near $53 in today's money |
| 3 | The 70% fixed-cost split fails a back-test | Right in direction, overstated in size. Cost of sales follows output through inventory. Output rose 22% to the first half of 2026 and 41% to the third quarter, not 92% | New CostTest tab. The record fits a fixed share of about 26%, not 0 to 10%. Base now has about 40% fixed. It lands between the record ($60) and the target ($41 to $45) |
| 4 | The government preferred is deducted as debt but cannot be collected in a going concern | Right. The 2025 10-K says it is payable "only upon the occurrence of certain insolvency events", which include a sale or merger. The 7% dividend adds no shares | Counted as 13.3M shares in base and bull, as a claim only in the bear, where the plants are sold. I rejected the suggested midpoint: the contract supports one or the other, not half of each. Full deduction in the base would take the weighted value to $12.50 |
| 5 | The notes are modelled as a 2030 repayment, but MP can call them in March 2027 | Right. The test is $28.26 for 20 of 30 trading days from 5 March 2027 | Counted as 39.7M shares in every case and never as debt. I rejected a 50% probability: a simple simulation puts the chance of meeting the test by the end of 2027 at about 90%. If MP never calls, the weighted value is $11.46 and the bear $1.32 (Dilution tab) |
| 6 | The buy price is below the worst close in five years | Right as a check ($10.49 on 7 August 2024). It is not a reason to raise the number | Memo says so and adds a trigger: up to $14 once the notes are converted, mine cost is under $55 for two quarters, and the floor has money for more than a year |
| 7 | The bull used 16x and the memo did not say so | Right | Bull cut to the base multiples: 13x for the mine and first magnet plant (was 16x), 8x for 10X (was 9x). Memo says 13x is about 15x after stock comp and that the cash flow model implies only 5x to 7x |
| 8 | The profit gap with consensus was explained with only the weakest number | Right | Net income table added. 2028: base -$54M, bull $211M, consensus $212M. 2030: $26M, $467M, $365M. Memo says consensus sits near my bull |
| 9 | 10X grants are public; two source errors | Right | $66.3M of Texas grants now lower 10X capex. The "over $1.25B" now cites the February 2026 release. The 48C credit is in the 10-K. I count $35M of it, because $31.2M was already recorded |
| 10 | "10X earns a little less than its cost of capital" is too firm | Right on wording. I keep the $35M upside against management's $100M or more, because no resale is signed | Now "roughly breaks even": -$0.93 a share in base, +$0.89 in bull, with management's claim stated. Taking the full $115M would add about $1.70 to the base |
| 11 | 2027 volume is below the bottom of guidance | Right. The finance chief said 5,000 to 6,000 | Base raised from 4,950 to 5,200 tonnes, bull from 5,300 to 5,700. I stay below the middle, because the 2026 target was missed. "Low 60s" now credited to the finance chief, and the $65 to $67 to the moderator |
| 12 | The base cash flow value is a thin remainder | Right | Memo says so. It gives a base range of $4 to $13, from full re-runs with costs stuck near $65 and with management's targets met |
| 13 | The $9 to $15 range is too narrow at the top | Right | Now $10 to $17. My re-runs give $10.51 with the generous points fixed and $15.90 with the harsh points fixed. The rest is room for the odds |
| 14 | The Frontier section is missing | Right | Added: 50,000 tonnes of magnets, $6.5B of revenue, $122 a share in 2036. The price needs an 80% chance. I give it 10%. That lifts the weighted value to $16.55 and the buy price to $12.41 |

**Found on the way.** The base terminal margin fell from 16% to 14%, because final-year EBITDA after stock comp less upkeep is now about 14% of revenue. Share issue prices follow each case's new price path.

**Strongest argument against my verdict, which I accept as unresolved:** the base case assumes that about half of the promised cost fall arrives, and nobody outside the company can test that yet. If all of it arrives, 10X earns what management says and the first magnet plant does well, the weighted value is still only about $16. The price needs the bull case, or buyers who keep paying for scarcity.
