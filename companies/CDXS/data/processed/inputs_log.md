# Codexis: odds and drivers, written before the first run

Written 26 December 2026, 03:17 UTC. No model had been run. All money in US$ millions.
I had read the filings, ten calls and talks, and run only the history check and the sale-multiple formula.

## 1. What the filings say about lasting sales (10-Q note, R20.htm)

| | 9M 2025 | 9M 2026 | Change |
|---|---|---|---|
| Product sales | 20.2 | 36.1 | +79% |
| Customer A (11% and 33% of all sales) | 3.5 | 16.3 | +12.8 |
| All other product sales, if customer A bought only products | 16.8 | 19.8 | +18% |

So one customer brought about four fifths of the growth. Customer A bought nothing large in the first half of 2025.
It has now bought in five quarters. Management says two branded drugs drive the growth and that some buyers stockpile.
Customer E (15% of nine-month sales, under 10% in Q3) fits Merck and its 6.3 payment. That is my inference.

## 2. Odds of the cases

Bear 42%, base 42%, bull 16%.
- Record: 183 loss-making US companies worth $70M to $250M at the start (screen/frontier/calibration.csv). After five years 58% had lost half or more and 15% had doubled.
- Technology list (data/processed/technologies.csv), losers in: 7 of 14 got a real paid deal or use at scale by others, 2 more were built for own use, 5 did neither. Known winners are easier to recall, so I cut.
- My odds for ECO: a first real deal (at least $5M up front, or several years of supply) signed by the end of 2027: 35%. By the end of 2028: 50%. A one-kilogram batch by the end of 2028: 30%. In an approved drug by 2036: 15%.
- Against it: two finished contract-maker studies led to nothing, the licence date moved from 2026 to 2027, and joining fragments is ahead at Alnylam and Hongene.

## 3. The loan

Rule: cash must be at least the loan (42.5) while market value is under $400M. Usable cash is about 29.
- 2027, every case: a share sale of 30 in the first half, because the board does not know its case yet.
- After that path.py sells the shares needed to end each year with cash of 1.06 times the loan plus 1.6 of restricted cash. If market value is above $400M the target is 20. With no loan it is 8 in the bear, 12 in the base, 20 in the bull.
- Bear: cash falls to the line in 2027 to 2028. The lender may call the loan but the cash is there, so it is repaid in full at the end of 2028 with the 5% and 2% fees. The company is then nearly out of cash and sells shares or itself.
- Base: loan kept to the end of 2030, when payments of principal begin, then repaid. Bull: repaid at the end of 2031.
- Lenders in other cases cut the minimum, took a fee or asked for new shares (FibroGen 2025, Karyopharm 2026). None is counted as a gift here.
- Price of new shares: even yearly steps from $1.12 to the case's own year-five price, less 15%: the middle of the open program (3% fee) and the July 2026 sale (about 25% under the last price).
- Bear share count: at least 1.5 times in five years. Base at least 1.3 times, bull at least 1.2 times.

## 4. Drivers, base case

- Customer A: 8 in Q4, 18 in 2027, 16 in 2028, then slow growth. So about 8 of the 24 in 2026 is stock building. Bear: down to 5. Bull: grows 7% a year.
- Other product sales: 27 in 2026, then 6% to 8% a year. Management said "high single digits". Bear: flat. Bull: 12%.
- Paid research and milestones: about 6 a year. 9M 2026 without Merck, ECO and one milestone was 3.4.
- ECO supply: contracts x grams x price per gram. Start: 50 grams for a low seven-figure sum, half of it product, or about $15,000 a gram. Falls to $1,100 in 2031 at 2 kg a contract and $350 in 2036 at 10 kg. The company's own market figure ($2B at 10 to 30 tonnes) means $67 to $200 a gram for the technology at scale.
- ECO licences: Codexis's own record is $18M to $25M in all for each platform licence (GSK 2014, Merck 2015, Novartis 2019). I take 5.5 up front and 2.5 a year, fading a fifth a year. Base 0.6 licences by the end of 2028.
- ECO in the bear is closed at the end of 2028.
- Merck's 37.8 is in the history and in no forecast year.
- Costs: cash research about 11 a quarter now, of which I give ECO two thirds. The board cuts ECO spending each year in the base because the loan leaves it no choice.
- Plant: base 21 spread over 2027 to 2029, a slower pace than the company's end of 2027. Bull 24 by the end of 2028 and more later.

## 5. Valuation rules

- Discount rate 13%: the first-lien loan already costs 10.5% plus fees, and shares stand behind it.
- Sale multiple: project formula with the industry ratio of 1.34 (times 1.10). Half of the middle in the bear. path.py fills it in from each case's own growth and margins. No exception is claimed.
- Gross margin counts the cost of paid services too, so it is lower than the 73% the company shows.
- Bear check, both ways, before the run: at odds of about 42% past small loss-makers kept about 0.31 of their price (range of the two readings by price to sales 0.29 to 0.65). So the bear should end near 0.31 x $1.12 = $0.35 and must not be above today's price.
- Buyer: counted once, only in the bear, with a weight of 40%. Price: 2.0 times enzyme sales, the middle of my bear multiple (about 1.6) and the cheapest enzyme deal (Biocatalysts 2.4). Other deals: dsm-firmenich feed enzymes 5.0, c-LEcta about 7 to 15. In the base and bull a buyer must pay at least the market price of that case, so a sale adds nothing. I show what it could add as a test.
- Weights: cash flows and 2031 exit, equal.
- Reverse split: no change to value. A cost of under 1. The effect is on the price of new shares, already in the 15%.
- Big idea: enzymes make most gene-silencing drugs and Codexis technology half of that. Sales of 1,100 in 2036. Odds 3%, out of the bull's 16%.

## 6. After the run

**First run with the settled inputs:** bear $0.17, base $0.45, bull $2.85, weighted $0.72. Start-buying range $0.76 to $1.13. At $1.12 the word was Start buying, by one cent.

**One rule changed after seeing it, and it changed the word.** All three cases sell $30M of shares in the first half of 2027, because nobody knows the case yet. But the first version sold them at a different price in each case: $0.82 in the bear, $1.04 in the base and $1.97 in the bull. One sale cannot have three prices. It now goes at today's price less 15%, or $0.95, in all three. Result: bear $0.18, base $0.44, bull $2.60, weighted $0.67, range $0.73 to $1.06. The word is now Watch.

**Event odds were changed after a first run of the what-ifs.** They do not touch the values or the word today. They only set the ranges after an event.
- 2027 guidance of $70M or more: from 15%, 50% and 85% (bear, base, bull) to 3%, 25% and 85%. My base has $59M. The first version also asked for a good fourth quarter; I dropped that part.
- Customer A buys $12M or more in the first half of 2027: from 8%, 35% and 85% to 5%, 20% and 80%. My base has $16M for the whole year.
- The first ECO deal by the end of 2027 was not changed: 12%, 40% and 85%.

**Two what-ifs never settle:** half the royalty in the bull, and bull ECO in the base. Market value sits right at the $400M limit, so the loan rule switches on and off. Over the last 40 rounds the values move by less than a cent.

**How many versions I ran.** The model had two versions that count (before and after the 2027 share price). The what-ifs are 25 single changes: 17 give Watch, 7 Start buying and 1 Avoid (my own peers).

**One date fixed late.** The value of the enzymes alone was for the start of 2028, but I had set it against today's price. It is now cut by one year: $104M, not $117M. It is a side calculation and feeds no value.

**Kept, though it looks odd.**
- Base cash flows are worth less than nothing and stand at the $0.01 floor. The base uses up about $133M to 2033, stock pay counted, before it turns, then has a margin of only 4% in 2036. So the base value is half of its 2031 exit.
- In the bear the shares of 2028 are sold on the market path at $0.69, while a buyer of the company pays $0.39. The project rule sets the path. Selling at the case's own worth would lower the bear by a few cents.
- The bull breaks no rule in 2028 only because its market value is then above $400M. If the price does not follow the news, it must sell more shares.

**Bear check, both ways.** The bear share is at $0.34 in 2031, or 0.30 of today's price. The row for these odds is about 0.31. By price to sales it is 0.29 to 0.65. Shares grow 1.8 times. No change.

**The loan rule moves timing, not size.** Without it the weighted value is a cent higher. The shares sold to 2031 are about the same, because the losses must be paid for either way.

## 7. After the review: inputs settled before the second run

Written 26 December 2026, 03:45 UTC, before any run with them. One run follows, with all of them together. Review: data/skeptic_raw.md.

| Input | Was | Now | Evidence |
|---|---|---|---|
| Odds bear / base / bull | 42 / 42 / 16 | 44 / 42 / 14 | My bull makes 5.5 times in five years. In calibration.csv the best 12% of all 1,063 loss-makers made that on average, the best 14% of the 295 worth $50M to $400M, and only the best 5% of the 183 worth $70M to $250M. That last list is not sorted by sales, and Codexis has about $50M. So 14% is near the top of what the record allows |
| First share sale, 2027 | 15% under the market | 20% | Net of costs, July 2026 brought $24.9M for 18.0M shares, $1.38 against $1.99: 30% under. The open program of 2025 brought 16.4 of 17.3: 5%. The simple middle is 18%, by dollars 22% |
| Later share sales | 15% | 15% | Not disputed. They are spread over a year, so more can go through the open program |
| Customer A, base | 18, then 16 | same | New evidence for it: 10% of 2024 sales ($5.9M), under 10% of 2025 (under $7.0M), then about $24M in 2026. Evidence against: part of what it buys may be for launches. The bear's $5M is its 2024 level |
| All other enzyme sales, base | 29.5 in 2027, then 6% to 8% | 28.5, then 5% | $5.0M of the $15.9M growth is enzymes for trials, which can stop. Sales without customer A were about $30.9M in 2024, $19M to $23M in 2025 and will be about $27M in 2026: no growth over two years. Management says high single digits |
| ECO in the base | goes on to 2036 | closed in the middle of 2028, as no deal is signed by then | Two finished studies led to no contract, and the old base burned cash to 2033. A board would stop |
| Base costs that follow | | ECO research 23 in 2027, 10 in 2028, then none. Plant 4 in 2027. Closing cost 4. Selling and overhead 27 in 2028, 20 in 2029, then up 2.5% a year. Stock pay 3.5 from 2029 | Overhead: the old enzyme unit spent 14.7 in 2022, plus 5 for being listed. The bear has 15 on much lower sales |
| Loan in the base | repaid end of 2030 | repaid end of 2028, fees 3.0 | Without ECO it costs 10.5% and guards cash that earns about 4% |
| Base margin after 2036 | 15% | 12% | The 15% counted licence income. Without it: between my bear (8%) and PolyPeptide to Bachem (10% to 22%) |
| First ECO deal by the end of 2027 / 2028 | 35% / 50% | 30% / 45% | The list counts wins at any date, not within a year. Two dates were missed. Two of the seven wins are Codexis's own older products. By case: 10%, 31%, 85% |
| One kilogram by the end of 2028 | 30% | 40% | Upward: scale rose tenfold in a year, and 500 grams is planned for early 2027. Feeds no value |
| Enzymes alone | profit before capital spending, growing 5%; 2.4 times sales | profit after capital spending and stock pay, growing 4%; 1.86 times sales, what Codexis sells for now | The 2.4 divides a 2021 price by sales of 2016/17, so it was too high |

**Not changed, with the reason.** Bull and bear drivers: not disputed on evidence. Sale multiples: project formula. Big idea at 3%: no new evidence, and it must not decide the word. Weight of a sale in the bear 40%: no list supports or refutes it; tested at 25%.

**In about a third of base worlds a small licence is signed.** I leave its income out of the base. A what-if shows the base with such a deal and ECO going on.

## 8. After the second run

One run with everything in part 7. Bear $0.18, base $0.43, bull $2.57, weighted $0.62, with the big idea $0.79. Start buying $0.69 to $0.99. No input was changed after it.

- **Word on price alone:** Watch with the idea (top $0.99, price 13% above). Avoid without it (top $0.82, line $1.03). Before, it was Watch without the idea by one cent. So the idea would now decide, which it must not. The Watch rests on the ECO deal: after one the range without the idea is $1.05 to $1.68.
- **Stricter test:** top $0.86, Avoid. Without the idea $0.69, Avoid.
- **Odds of a deal by the end of 2027:** the three cases add to 29%, so I write 29% and not 30%.
- **Base:** grows about 4% with a 4% margin in 2031. The guide says such companies sold at about 0.7 of the formula. The rule for a base is the middle, so I kept it and show the test: base $0.31, top $0.91.
- **Enzymes alone** came out at $62M, below the $70M in the review, because other enzyme sales are lower too. It feeds no value.
- **Bear check:** $0.33 in 2031, 0.30 of today's price, row 0.31. Shares up 1.84 times.
- One what-if still does not settle: half the bull royalty (market value sits at the $400M limit).
