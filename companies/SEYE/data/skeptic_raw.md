# Sceptical review of the Smart Eye folder (SEYE), 25 December 2026

Read: memo, workbook (values and formulas), research file, model inputs, and 20 source documents opened today. All what-ifs below are full reruns of the model's own formulas from a copy in my scratch folder. SEK a share unless marked. Price 42.58.

**Would I sign it: yes for the word (Avoid), no for the text and the numbers as they stand.** Errors run both ways. The net effect of my changes is up by about 3 on the weighted value (12.9 to about 16). No fair set of changes I tried reaches Watch, which needs a top of 34.1.

| | Folder | Mine |
|---|---|---|
| Bear / base / bull, value | 1.0 / 8.9 / 56.7 | 1.9 / 13.7 / 51.5 |
| Odds | 40 / 45 / 15 | 37 / 45 / 18 |
| Weighted value | 12.9 | 16.1 |
| Start buying | 10.8 to 17.7 | **about 13 to 22** |
| Buy more | 8.1 to 10.8 | **about 10 to 13** |
| Bull sales growth, five years | 13.4% | 15.2%, honest range 11.6% to 15% or a little more |

With my cases, a 40% bull (20/40/40) gives a top of 34.5, just Watch. A 50% bull gives 39.9, still not a buy.

## Objections, most serious first

**1. One unpublished split decides the base value and the growth test. ERROR in the what-if, JUDGMENT on the input. Mostly too low.**
Third-quarter car software was 50.1M. The model says 12M of it was one-off licences, so 38 a car on 1.0M cars. Neither figure is published. The reason given is that "software doubled in one quarter in early 2026, which cars alone do not explain". The folder's own CarSoftware tab refutes this: Seeing Machines' cars went from 0.58M to 1.28M to 2.11M in the same two quarters. Smart Eye's Q2 report gives rising vehicle production as the main driver. The Q3 report speaks of royalty growth. No 2026 report names a large one-off licence. Lump-sum licences do exist: the 2025 annual report spreads them over the contract. So zero is not proven either.
The "no licences" what-if (base falls to 1.0) removes the money and leaves the fee at 38. That breaks the one number that is known. Holding the 50.1M fixed in every case:

| One-off part of Q3 software | Fee | Base | Bull | Weighted | Bull growth |
|---|---|---|---|---|---|
| 0 | 50 | 15.1 | 70.8 | 17.8 | 15.1% |
| 6M | 44 | 12.3 | 63.8 | 15.5 | 14.3% |
| 12M (model) | 38 | 8.9 | 56.7 | 12.9 | 13.4% |
| 24M | 26 | 1.6 | 42.4 | 7.5 | 11.6% |

So licences do not "carry nearly the whole base value". The guess about the split does, and it cuts both ways. Fix: replace the row with this table, use about 6M, and say that the base is worth 2 to 15.

**2. "Orders do not become sales in full" is mostly a currency effect. ERROR. Too low in tone, small in value.**
The memo compares 9,015M with 7,600M and says 1,415M left the book against 721M of car sales. The Q2 report values the first at the exchange rate on each win date and the second at Q1 2026 rates, 9.15 to the dollar and 10.70 to the euro. The big orders were won at 10.4 to 10.8 to the dollar. I repriced each order in `design_win_orders.csv` with the Riksbank monthly averages. On the 9,015M the currency effect is about 760M (note-based mix; 835M if all dollars, 285M if all euros). That leaves about 650M, near the 721M that was booked. The 721M includes hardware and engineering, so the test is rough. But it gives no evidence that half was lost. The research file has the exchange-rate fact. The memo leaves it out. The same argument supports the 8 to 10 models a year that "never start". Fix: drop the claim and that reason.

**3. The list is misread, and the line between cases does not fit the bull. ERROR. Odds probably 3 to 5 points too low.**
- The file says two of 13 met one half of the test. Its own table shows sales at least doubled at Seeing Machines (US$39.0M to 82.3M), Innoviz (ninefold), Horizon (fourfold), RoboSense (almost fourfold) and Hesai (2.5 times). With Cerence on cash, six of 13 met one half, not two. The 15% therefore has no arithmetic behind it.
- "Worked" needs sales to double in four years. The model's bull reaches 1.88 times in five. The model's own bull fails that half of its line. It passes only on share price.
- Smart Eye itself has gone from 219.5M in 2022 to about 554M. Both surviving listed specialists doubled. Doubling is common here. Profit is not: nobody did both.
- Start dates differ: Minieye, Seyond, Horizon and RoboSense are measured from first trading in 2024 or 2025, not end 2022. Nine of 13 sell sensors, chips or camera systems, not software paid by the car.
Fix: state odds as 35 to 40% / 45% / 15 to 20%, call it judgment, and show the list's 0% beside it. A move of 5 points from bear to bull adds 2.8.

**4. The bull is thin on sales and rich on margin. JUDGMENT. The two errors offset.**
- *Too low:* it is called "management delivers on time", yet 2027 sales are 640M. The board's staff programme starts to pay only above 800M (2027) and 925M (2028). The one forecast is 857M. That forecaster's record matters: Redeye had 723M for 2026 in February, now 552M is expected, 24% less. The same miss on 857M gives 654M. So the bull equals the forecast after a normal miss. It delivers 6,700M from Q4 2026 to 2036 including all later wins. By my count of model-years about 30% of that is from later wins, so it delivers less than two thirds of the existing 7,600M.
- *Too high:* its 2031 margin is 30% with all development expensed. The six profitable peers in the folder earn 7% to 23% (EV/sales divided by EV/EBITDA: Tobii 6.8%, Visteon 8.5%, Cerence 11%, BlackBerry 21%, ArcSoft 22%, Gentex 23%). The input note says Gentex and Cerence earn 15% to 25%; on these figures Cerence earns 11%. With 25% the bull is 41, below today's price. At Gentex's 23% it is 38. The memo does not say that its only case above the price needs a margin no peer has.
Fix: about 18% more cars (sales 674M in 2027, 1,126M in 2031), fixed costs 17% higher, margin 27%. Value 51.5.

**5. The growth test: a near miss set by one input, not a finding. JUDGMENT.**
Bull growth of 13.4% needs 1,118M in 2031 to pass and has 1,043M, 7% short. It passes with no one-off licences in the third quarter (15.1%), with a 2031 fee of 52 in place of 44 (15.3%), or with 18% more cars (15.2%). It falls to 11.6% with 24M of licences. The memo prints "The growth test fails" as if it were settled. Say: borderline, 12% to 15%, and the fourth-quarter report will say more. Do not change an input to pass it. A stock also needs a written big idea to join, and there is none here, so this line alone does not decide.

**6. The base case cuts work but not cost. JUDGMENT. Too low by about 3 to 5 on the base.**
- Engineering fees fall from 117M to 62M because they are tied to waiting models. The past does not support the tie. In 2025 about 265 models waited and fees were 90M, or 0.34M each. In 2026 about 220 wait and fees are 117M, or 0.53M each. Fewer waited and fees rose. Fees held near 107M: base 12.5. The other way, at 0.34M each: 5.9.
- Fixed cost still rises from 389M to 421M by 2031 while starts fall from 50 to 30 a year. No management does that. Held at 397M: base 12.4. Falling to 385M: 14.0.
- Base sales add 32M in 2027 and then 15M to 24M a year. The least added in any year since 2022 was 49M.
- Against this, the exit pays 10 times profit in 2031 for a business whose own path then shrinks by a quarter to 2036. That is why the sale method (11.3) is twice the cash flow method (5.8). At 7 times the base is 6.8. Fix the later costs and the gap closes.

**7. Currency is missing from the memo. ERROR of omission. Too low today.**
The words dollar, euro, currency and exchange rate do not appear. North America was 40% of 2025 sales. The fee is set from the third quarter, when the dollar averaged 9.65 kronor. On 24 December it was 10.51 (European Central Bank: 11.238 / 1.0695). With 4% more sales and 2% more fixed cost, base 11.0, bull 60.9, weighted 14.5. It can reverse as fast. The memo also shows the rival's fee at SEK 79, today's rate, beside a Smart Eye fee earned at the old rate. Fix: add the 10% test the house rules ask for.

**8. The bear buyer ignores what they buy. JUDGMENT. Too low, small.**
The middle price is 413M. In that year the bear still books 144M of royalties at nearly full margin from cars already in production. The research unit alone is put at 215M to 285M in the folder's own note. Management also makes no cut before 2028 and sells no shares, though the file says a 150M issue would lift the value to 2.2. With 0.7, 1.1 and 1.6 times sales the bear is 1.9. A cut of a few percent a year earlier gives 1.5. I would not go higher: Tobii's driver unit has no buyer after a 180M write-down, and Harman gave no price for Cipia's. Effect on the weighted value: +0.3.

**9. Bond terms: two slips. ERROR, no real value effect.**
"Then holders can demand 101%" is right only up to 18 December 2027 (clause 15.10.8). After that it is the call price of that month: 100.35% in September 2028. And holders of half the bonds are needed to force the agent; the agent may also act alone. The bear charges 101% in a sale after the due date, where par is owed. Worth less than 0.1.

**10. The bonds are otherwise handled properly. No change.**
Counted once: the DCF takes off 294.9 + 64.0 + 4.8 less 64.0 of cash, the November 60M adds cash and debt together, rent is a cost and leases are not debt too. A new 300M bond is plausible: 1.7 times old-rules EBITDA of about 172M in 2028, limit 3.0. It rests on adding back 108M of development. On the memo's own yardstick it is 4.7 times. The November bonds sold at 102.5% of par, so 10.2% is a little dear. At 14% the base loses 0.3. With no lender the weighted value is 12.1. The memo should name an outside chance of no lender within the base, which it now treats as none.

**11. Unbilled work deserves a line. OMISSION. Too kind.**
Prepaid costs and accrued income rose from 92.2M to 138.4M in nine months, 46M against 95M more car software than a year earlier. Part is normal, because car makers report late. The model lets the ratio fall from 29% to 25% of sales and calls it shrinking engineering. The research file calls this "the line to check first". The memo never mentions it.

**12. What a buyer would pay is shown but not reconciled. PRESENTATION.**
The weighted value of 12.9 means a business value of about 804M, or 1.5 times the last twelve months of sales. Seeing Machines, with losses and a dear loan, trades at 3.1 times today. That would leave SEK 34. The parts table gives 23. The memo says the gap to 23 is "the odds of failure", but those multiples already carry market odds. The better answer is that the market pays for hope in both and no recent deal does. Say that.

**13. Wording. PRESENTATION.**
- "Tobii wants out of its own": Tobii says the unit is under strategic review and that it weighs all options.
- "In the bull, management delivers on time, but even there sales miss both bars": the two halves contradict.
- "The first operating profit came from new accounting rules" is right on the old rules (about -17M). Add that Q3 also carried one-off costs of the change, and that everything-expensed EBITDA improved by 18M in a year.
- "None of the savings", 35 of 40M: the company measures the 40M against an underlying third quarter without holiday effects. The model's 126M a quarter does this properly. Say so.
- The year-end report is 18 February in the Q3 report and 24 February in the MFN calendar.

## Second calculation

- `sensitivity.py --dry`: 1.04 / 8.86 / 56.70, no gap; range 10.8 to 17.7 reproduced; all rows of the what-if table reproduced. It reads the same formulas, so it proves the sums, not the logic.
- My own from the printed cash flows and 2031 rows, without the engine: base 8.6, bull 56.0. Close enough. 119 rows on the Checks tab, none failing.

## Accounting basis

Checked and right. EBITDA of 113.0 less rent 34.8 less development 94.1 gives -15.9 for nine months, 2.2 for Q3, -43.9 for twelve months. Rent and development are treated the same way in the 2031 multiple. Peers' multiples are after share pay, the input is before it: in base that makes 10 times into about 11.

## Numbers traced to source (28 rows)

| Number | Folder | Source today |
|---|---|---|
| Price 23 December | 42.58 | 42.58, StockAnalysis |
| Shares | 39,198,762 | same, Q3 report |
| Sales 9M / Q3 2026 | 402.1 / 134.8 | same, Q3 report |
| Car software 9M / Q3 / 2025 | 143.3 / 50.1 / 70.3 | same, Q3 note |
| Services and hardware, 9M | 89.5 / 54.3 | same |
| EBITDA 9M / Q3 | 113.0 / 41.7 | same |
| Development paid, 9M / Q3 | 94.1 / 27.5 | same |
| Cash, 30 September | 64.0 | 63.987 |
| Bond, book / other long debt | 294.9 / 64.0 | same |
| Prepaid and accrued | 138.4 | 138.378 |
| Models won, started, stopped | 382 / 185 / 15 | same; 388 in December |
| Orders, total and still to come | 9,015 / 7,600 | same, but at different exchange rates |
| November bonds | 60M at 102.5% | same, release |
| Margin, due date, cash rule, debt limit | 7%, 18 Dec 2028, lower of two, 3.0 | same, clauses 13.1 and 13.2 |
| Price after a broken rule | 101% | 101% only to December 2027 |
| Staff programme bars | 800M, 12.5%; 925M, 19% | same; both are the lowest paying level |
| Largest order | 1,550M, 46 models, from 2027 | same |
| Cabin order | 75M, 46 models, driver watching from early 2028 | same; "already included in Smart Eye's wins". The link to the 1,550M order is fair |
| Forecast 2026 / 2027 | 551.7 / 857.1 | same; one forecaster |
| 2026 operating result forecast | -30 | same |
| Price targets | 88 to 108 | same, two analysts |
| Redeye, February | 723 / 1,018 / 1,184 | same |
| Seeing Machines cars, last five quarters | 0.51 to 2.11, then 1.96 | same |
| Seeing Machines royalty year to June 2026 | 33.9 (US$M) | same |
| Seeing Machines sales | 39.0 to 82.3 (US$M) | same; cash flow positive in the last half |
| Peer multiples: Cerence, Visteon, Gentex, Tobii, Seeing Machines | 11.7, 6.6, 6.7, 16.7, 3.1x sales | same |
| Cars on the road | over 4M | "shortly after year-end", annual report |
| Mobileye's US order | from 2027, millions of cars | same |

Not opened: S&P car output, ResearchInChina, prices of the smaller names on the list, the prospectus.

**Would I sign it: yes for Avoid. Before it goes out: fix 1, 2, 3, 7 and 9, say plainly that the only case above the price needs a 30% margin no peer earns, and call the growth test borderline.** The strongest argument against the word is that car software tripled, a rival on the same law runs at two million cars a quarter, and one hidden split moves the base from 2 to 15. Even at the kind end of that split the top of the range is about 24.
