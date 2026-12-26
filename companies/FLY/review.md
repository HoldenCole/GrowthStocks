# Skeptic review of FLY and what changed

**Where it stands: Avoid.** The price of $19.97 (24 December 2026) is 108% above the top of my start-buying range. With my own named peers it is Avoid too. The newest change is first. The older section stands as it was written then.

# Year-five sale multiples, 26 December 2026

One formula now sets the sale multiples of every company outside drugs: the middle of what past companies sold for, by growth, gross margin and operating margin (`screen/frontier/multiples.md`, section 8). The inputs are in `data/processed/multiple_inputs.json`.

| US$ per share, price 19.97 | Before | After | Test: my own peers |
|---|---|---|---|
| Sale multiple in FY31, times sales: bear / base / bull | 0.9 / 2.4 / 4.2 | 1.0 / 2.1 / 3.1 | 0.9 / 2.4 / 4.2 |
| Bear / base / bull value | 1.87 / 3.98 / 25.05 | 1.93 / 3.16 / 21.63 | 1.88 / 3.57 / 24.71 |
| Weighted value | 7.45 | 6.43 | 7.21 |
| Start buying / buy more | 8.17 to 11.18 / 6.13 to 8.17 | 7.20 to 9.60 / 5.53 to 7.20 | 7.93 to 10.72 / 5.95 to 7.93 |
| Shares in five years, bear / base / bull | 1.34 / 1.41 / 1.13 times | 1.33 / 1.60 / 1.20 times | as after |
| Signal | Avoid | **Avoid** | **Avoid** |

| Formula inputs, FY31 | Bear | Base | Bull |
|---|---|---|---|
| Sales growth, FY31 / FY32 | -18.5% / -4.9% | 4.2% / 15.1% | 25.7% / 22.9% |
| Gross margin / operating margin after stock pay | 16% / -12% | 16% / -21% | 28% / 0% |
| Lower quartile / middle / upper quartile | 0.8 / 1.2 / 2.0 | 1.3 / 2.1 / 3.4 | 1.9 / 3.1 / 5.1 |

**Margins checked, because the formula counts them again.** Gross margin holds the full cost of flights, pads and depreciation. It was 23% in the last four quarters. Operating margin is after stock pay. I found no kind margin. The kindness is in the formula: it counts a loss as zero, so it does not see that the base still loses a fifth of its sales in FY31.

**Industry ratio: 1.02, which counts as 1.01.** The eleven peers this model already named sell at 0.54 to 6.15 times the formula (`data/processed/industry_peers.csv`). Rocket Lab (6.15) and SpaceX (3.41) are the only two launch companies, and an exception needs three, so I made none. Without this step the weighted value is $6.40 and the top of the range $9.57. The word was Avoid before this step and is Avoid after it. The evidence behind the ratio is thin.

**Shares.** The base runs out of cash and sells $396M of shares in FY30 to FY33. They used to go at the price path, about $9 to $16. Now they go at what the case is worth, $4.90 to $6.80. The bull sells $283M in FY28 to FY30, so that its count grows 1.2 times. Its value does not move by more than 4 cents. Together this takes the weighted value from $6.60 to $6.43. The big idea starts from the bull's count, so it now has 301M shares, not 290M. Firefly listed in August 2025, so it has no five-year record of its own.

**The bear against the record.** My bear ends at 13% of today's price in five years. The record's worst 35% of loss-makers of this size kept 59%. Half of my bear is a break-up in 2029, which I kept. Bear sales are 1.12 times today's, against 1.4 in the record. At 1.4 times it would still end near 16%. The gap comes from the start: 8 times sales. I leave it. The chance that this stock loses half or more in five years is about 40% (`shared/scripts/half.py`): 62% from my own cases, 21% from past companies of its kind.

**Is the range too low?** Firefly sells today at 1.19 times what the formula gives. If buyers keep that premium, the weighted value is $7.02 and the top of the range $10.45. With all multiples doubled the top is $14.06, still Avoid. Tripled it is $18.52, which would be Watch. If analysts are right on sales and profit, the formula gives about 3.1 times FY31 sales, or about $21 today: the price is then fair.

**Also moved:** the price, from $20.46 (23 December) to $19.97. All lines on the Stress tab were run again. The line that put the Moon and SciTec at 1.0 times sales is gone, because the blend by business no longer sets the multiple.

# First review, 24 December 2026

A fresh reader with no stake in the model attacked it. Full text: `data/skeptic_raw.md`. The reader raised 15 objections and would sign Avoid once five of them were fixed. I reopened AST's filings and both November calls for objections 4, 9 and 14, compared the figures with companies/RKLB, companies/LUNR and companies/ASTS, and ran 24 versions of the model (tab Stress). The verdict stays Avoid. The main sentence of the memo was wrong and is rewritten.

| | Before | After |
|---|---|---|
| Bear / base / bull value | $0.96 / $3.78 / $26.60 | $1.87 / $3.98 / $25.05 |
| Weighted value | $7.36 | $7.45 |
| Start buying | $8.05 to $11.13 | $8.17 to $11.18 |
| Buy more | $6.04 to $8.05 | $6.13 to $8.17 |
| Five-year return a year, bear / base / bull | -44% / -11% / +20% | -35% / -11% / +19% |
| Five-year return on the weighted price / average of the three | -5% / -16% | -5% / -13% |
| Bull value without Eclipse | not shown | $13.73 |
| Worth today if consensus sales are right | not shown | $16 to $28 |
| Revenue FY27, bear / base / bull | $710M / $808M / $1,027M | $715M / $823M / $1,047M |
| Revenue FY36, bear / base / bull | $459M / $2,026M / $4,382M | $459M / $1,994M / $4,114M |

The weighted value moved by 9 cents because the errors ran in both directions. AST terms and cost were too harsh. The Moon awards and the sales multiples were too kind.

| # | Objection | Verdict | What I did |
|---|---|---|---|
| 1 | "Almost all of the value rests on Eclipse" is not what the model says | Right. My own run without Eclipse gives $3.21 / $4.22 / $13.73, or $5.77 weighted. Eclipse adds $11.32 to the bull, not $24 | Thesis restated: about three quarters of my value does not need Eclipse, but today's price does, because even the bull is worth $14 without it. With-and-without table added |
| 2 | Eclipse and Stress tabs disagree on the sign in the base case | Right | The Eclipse tab now values the years after FY36 at Eclipse's share of what the cash flow model gives the group, not at 12x cash flow. Base is now -$1.27 a share there and -$0.24 on the full test; bull +$11.2 and +$11.3. The two base figures differ because the full test also counts the sales multiple. The memo says why the company builds it anyway, and that stopping it and cutting overhead lifts the base to $5.19 |
| 3 | The Firefly bull is the Rocket Lab base | Right as a disclosure. Flights unchanged | Table and reason added: Electron flew 25 times in 2026, Alpha once. Neutron's bull pace a year late would give a $33.65 bull and $9.17 weighted |
| 4 | AST terms do not match companies/ASTS | Right on shares and on the licence cash. Partly rejected on engines | Now 12.0M shares: 10.0M issued plus the middle of a 0 to 4.0M top-up. Licence and services paid in full in the bear. I still have no engine sales in the bear, because engines are paid mostly on delivery. ASTS has AST spend that money. Each model takes the careful side for its own company, and Inputs says so |
| 5 | Value if consensus is right is missing | Right | Memo and SumOfParts tab: about $16 at 2.4x and $28 at 4.2x. The price needs 3.0x. The smaller base loss in 2029 (-$73M against -$100M) is stated too |
| 6 | Moon awards do not fit under NASA's ceiling | Right | Bull held at about half of the ceiling (2.4 awards a year at most, was 4.0). Base held at 1.4 (was rising to 1.7). The two base cases take 48% in 2031 and 57% in 2036. Both bulls take 92% and 113%, so they cannot both come fully true, and the memo says so. The tab runs to 2036 with Intuitive Machines beside Firefly |
| 7 | 2.5x sales against 1.0x for Intuitive Machines | Accepted in part | Moon part cut to 1.1x (was 1.5x) and SciTec to 1.8x (was 2.0x). Base blend is now 2.4x and bull 4.2x (was 4.4x). The rockets stay at 4x, what companies/RKLB gives the whole of Rocket Lab. The memo explains the gap and says that my own cash flows after 2031 support only about 0.8x. The old multiples would add $0.19 |
| 8 | The bear uses two harsh choices at once | Right | AST pays in full (+$0.16 weighted). I kept the 2029 stop, which matches the Rocket Lab bear. Stopping at the end of 2027 would add $0.24 |
| 9 | AST services earn nothing | Right. The input did not match its own reason | Cost cut from 27% to 21% of licence and services revenue (bear 23%, bull 20%). SumOfParts uses the same margins |
| 10 | Tax losses after 2036 not in the memo | Right as a disclosure | Both the tax losses (about +$0.10 weighted) and the kind margin jump in 2037 are in the memo. Not added to value, because they partly offset |
| 11 | Fourth-quarter amortization four times too high | Right | 6.745 entered, was 26.98. FY26 operating margin is -89%, was -93%. No effect on cash or value. companies/LUNR has the same slip (24.56 against 6.14). I did not touch it |
| 12 | The zero floor hides part of the AST loss | Right. The size is now smaller | On the new inputs the floor hides about 11 cents. In the memo |
| 13 | Peer multiples differ between memos | Right | One definition for all: enterprise value after completed deals over 12-month sales that include the businesses bought. Rocket Lab 23.8x (was 36x) and Intuitive Machines 2.7x (was 3.4x), read from their own models. Median 3.1x. companies/LUNR still shows Firefly at 8.1x against 8.4x here |
| 14 | Engine price used as cost; favourable remarks left out | Right on both | Eight engines now cost about $44M in the text. Both quotes confirmed in the call transcript (secondary) and added. Eclipse flight cost unchanged: Neutron's cost would add $0.31 weighted |
| 15 | The sum of the parts is false support | Right | Sentence deleted. Stock pay and half of other research are now deducted. The range is about $1 to $10, middle $6 (was $4 to $13, middle $9) |

**The AST share count.** AST's prospectus of 17 November and its 10-Q say 10,000,000 shares were issued and that the total is "estimated" at 10 to 14 million, set by a forward average price. AST's finance chief said some shares are held back to true up. No filing I found gives the formula, a cap or a date. So companies/FLY was wrong: it counted only the shares already issued. The 12.0M in companies/ASTS is a fair middle, not a fact. At 14.0M the weighted value here is $7.62; at 10.0M it is $7.29.

**Payment terms.** On 9 November AST said the upfront cash and stock would be paid "within days", services over three years about evenly, and engines with a little upfront and the rest on delivery (call transcript, secondary). No filing confirms that the $400M arrived. All three cases now assume it does. If it never comes, the weighted value is $6.46.

**Also tested and not adopted.** The reader's 1.0x sales for SciTec as well as the Moon gives a $3.50 base and $7.24 weighted. I kept 1.8x for SciTec because Firefly paid 2.7x for it in 2025.

**Other changes.** The share price path used for stock pay follows the new case values. The bear no longer sells new shares, because AST's cash covers it, so the story of what went wrong is rewritten. Memo text was trimmed to stay at eight pages.

**Strongest argument against my verdict, which I accept as unresolved:** Firefly has the only upright commercial lander, a customer that agreed to pay about $1.3B for its engine, and 2027 sales close to consensus in my own base case. If analysts are also right about 2030, today's price is about 3x 2031 sales, which buyers of space companies have paid. My case rests on Eclipse being later and less profitable than they expect, and the company discloses nothing that would settle it.
