# Joby Aviation (JOBY): skeptical review

Reviewer read `data/research.md`, `data/processed/*.csv`, the project calibration files and the sources below first. This Part 1 was written before `model.xlsx`, `memo.md`, `spot_check.md`, build scripts or any JSON were opened. Read 26 December 2026.

## Part 1. Blind valuation

**Pages I opened myself:** [Q3 2026 letter](https://www.sec.gov/Archives/edgar/data/1819848/000181984826000531/joby-8kx20261104xexx99_2.htm), [legal note](https://www.sec.gov/Archives/edgar/data/1819848/000181984826000533/R16.htm), [equity note](https://www.sec.gov/Archives/edgar/data/1819848/000181984826000533/R17.htm), [2021 plan](https://www.sec.gov/Archives/edgar/data/1819848/000119312521053632/d135823dex992.htm), [Resonant 8-K](https://www.sec.gov/Archives/edgar/data/1819848/000162828026055505/joby-20260808.htm), [Toyota venture 8-K](https://www.sec.gov/Archives/edgar/data/1819848/000181984826000378/joby-20260629.htm), SEC frames for cash and operating cash flow of 2011 to 2020 filers, FMP daily prices.

**Record I built from calibration.csv, five-year worth (start = 1, loss-makers outside drugs-with-no-sales):**

| Group | Cases | Mean | Middle | Worst 35% | Next 45% | Best 20% | Above 3x |
|---|---|---|---|---|---|---|---|
| All with SEC cash data | 1,054 | 1.38 | 0.82 | 0.13 | 1.05 | 4.31 | 12% |
| Worth $1B to $10B at start | 438 | 1.41 | 0.91 | 0.21 | 1.15 | 4.06 | 13% |
| Cash over 40% of value, value over $300M | 43 | 1.91 | 1.11 | 0.17 | 1.31 | 6.05 | 9% |
| Operating cash burn over 10% of value a year, value over $300M | 93 | 1.80 | 0.43 | 0.03 | 0.76 | 7.05 | 16% |
| Same, over 5%, March 2021 start only | 57 | 0.71 | 0.17 | 0.01 | 0.40 | 2.49 | 5% |

Joby is in both of the middle-lower groups: cash is 57% of market value and it burns about 21% of its value a year. Many of the big winners in those two groups sold medicines.

**Three linked cases, year-end 2031, 12% discount rate, one price path per case, new shares sold 10% under it:**

| | Bear | Base | Bull |
|---|---|---|---|
| Odds | 40% | 38% | 22% |
| Certificate | none by 2031 | late 2028 to 2029 | early 2028 |
| Sales 2031 | $420M (helicopters and defense) | $1.2B | $3.6B |
| Cash use 2027 to 2031 | $1.9B, cut after 2028 | $3.95B | $4.05B |
| Sale multiple | about 1.5 less wind-down | 3.8 | 5.4 |
| Shares | 1.53B | 2.55B | 1.84B |
| Price 2031 | $0.26 | $1.72 | $10.60 |
| Worth against $3.60 | 0.07 | 0.48 | 2.9 |

- Weighted 2031 price $3.09, worth today **$1.75**. Big idea: $20B sales, 20% margin, 16 times, 2.7B shares = about $24 in 2036, $7.6 today, at 4% odds adds about $0.24.
- **Fair value about $2.00. Start-buying range about $1.45 to $2.50.** Word at $3.60: **Avoid, or Watch** because of the dated test-flight event.
- **After FAA pilots fly for credit:** middle about $2.60, range $1.90 to $3.40 (odds 30/43/27, and better terms for new shares).
- **After a certificate:** middle about $4.00, range $3.00 to $5.20 (odds 12/50/38).
- My weighted five-year worth is 0.86 (about 0.95 with the big idea), below the record mean of 1.4 to 1.9. What could earn that: seven missed launch dates, a burn of a fifth of market value a year, a jury verdict, and most makers of new aircraft failing after a certificate. I hold it loosely.

## Part 2. After opening the model and memo

| | Blind | Model |
|---|---|---|
| Odds bear / base / bull | 40 / 38 / 22 | 56 / 26 / 18 |
| Sales 2031, $M | 420 / 1,200 / 3,600 | 326 / 1,479 / 3,113 |
| Sale multiple 2031 | 1.5 / 3.8 / 5.4 | 1.7 / 4.0 / 4.8 |
| Shares 2031, M | 1,530 / 2,550 / 1,840 | 2,320 / 3,357 / 1,801 |
| Price 2031 | 0.26 / 1.72 / 10.60 | 0.01 / 1.62 / 8.11 |
| Fair value, start range | 2.00, 1.45 to 2.50 | 1.23, 1.10 to 1.49 |

Tests below are full reruns of a scratch copy, share price path and multiples solved again.

1. **ERROR in fact and size, too low. The big idea.** The memo says none of the 25 listed hardware makers "became this large". Tesla is one of the 25 (`similar_companies.csv`). It had $94.8B of sales in 2025 and a market value of $1,450B (FMP, FY2025), against $20B and $69B here. The model's own note admits it; the memo drops it. The idea is also smaller than the bull: margin 22% against 29.6% in the bull's 2036, $34.50 in 2040 against $32.49 in 2036. In today's money that is $7.06 against $10.46, which breaks the guide. With 28%, 18 times and $10B cash it is about $55, or $11.30 today. At 4% odds, fair value rises about $0.25. RKLB, ASTS and FLY all have 5%.
2. **ERROR on the day the range is measured, too harsh; it decides the word.** "Even then my range would be $2.22 to $3.19, still under today's price, so this is not a Watch." That range is in December 2026 money, for an event the base puts at the end of 2028. On the same odds and cases, in money of that day, it is about **$2.80 to $3.85** (my scaling: values grown two years at 12%, top held to 7% a year on three years left; not a rerun), which holds $3.60. `sensitivity.py` itself prints `win_signal: Watch`. Under the guide (dated event within three years, limit 24 December 2029) the word is Watch, on the certificate only. Either change it or state the date convention and why it blocks a Watch.
3. **ERROR against the model's own input, too low. Staff shares.** The stock pay line says "about 45 million shares a year". The solved path hands staff 455M shares at $0.29 in 2027 in the bear (market path then: $2.38) and 260M at $0.60 in the base (market: $3.07), 788M over five years in the base. Guide rule 6b asks for the lower price, but the half-weighted zero from the cash flow method makes "own worth" collapse. At the market path less 10%: base shares 2,631M, base 2031 price $2.07 (0.57 of today, so it then passes the memo's own "half" line), weighted $1.16, top of range $1.56.
4. **ERROR in use of evidence, too low. List 2 gives its odds but not its winners.** 25 makers: 80 / 4 / 16. Their average worth after three years is **1.70 times**, because the four winners average 9.8 times (Tesla 5.6, Rocket Lab 9.1, Bloom 2.7, Enphase 21.9). The model takes 16% bull odds from it and then pays a bull of 2.25 times. Horizon is three years for a five-year case. The $1B cut also leaves out AST SpaceMobile (2.3 times from March 2022, 16 times from March 2023) and Archer (1.5 and 1.8). Joby itself was 0.9 and 1.9. With five years and a $500M cut: 65 / 18 / 18, average 1.71. The three-list average would be 52 / 30 / 18.
5. **JUDGMENT, too low. Weighted 2031 worth is 0.52 of today's price (0.57 with the bear's own floor price); the record is 1.31 for list 3 and 1.7 for list 2.** Company facts do earn a gap: cash use of a fifth of value a year, missed dates, a $117M award. Of 57 March 2021 starts with heavy cash use the average was 0.71. They do not earn all of it. My blind figure was 0.86. The biggest piece is the bull: 2.25 times against 4.0. I would build about 20% more in the bull (sales $3.6B, value $6.46).
6. **ERROR, too kind. "If the board stopped today, holders would get about $1.40."** It uses 30 September cash. The model itself burns $217M in the fourth quarter, and the 54.6M stock awards are left out. After both it is about $1.13, equal to the weighted value, not above it.
7. **ERROR of row, wording too harsh on itself. Bear against the record.** The memo uses the row for 8 to 20 times sales (0.32 to 0.41). Market value over reported sales is 24.9 times, so the guide's row is "over 20": 0.13, or $0.47. That is what the model's $0.45 floor gives. Only by counting Resonant's sales (14.7 times) does the memo's row apply. No change in value; the paragraph should say so.
8. **ERROR in fact. "Two reached 100 aircraft a year."** Eclipse delivered 161 in 2008 ([Wikipedia](https://en.wikipedia.org/wiki/Eclipse_500)), so three did. It still belongs in the bear.
9. **PRESENTATION, slants harsh. Cirrus is shown by its small jets only (81, 106).** Cirrus delivered over 4,000 SR aircraft in its first ten years, 721 aircraft in 2006 and 797 in 2025 ([Wikipedia](https://en.wikipedia.org/wiki/Cirrus_Aircraft)). Base output (255 in 2031, 2,900 by 2036) is bold for the early years but inside that history. The bull (1,250 a year) is above it.
10. **PRESENTATION, slightly kind. "Joby hopes the flights start in the first half of 2027."** The letter says FAA pilot *training* and *Joby's own* flight testing then, not FAA pilots flying for credit. The bull text repeats this.
11. **JUDGMENT, too harsh. After a missed event the range is $0.12 to $0.16 (pilots) and $0.06 to $0.08 (certificate).** At the end of 2027 even the bear has $947M of cash. A board and a 13% holder have more options than that.
12. **PRESENTATION. The bear shows $0.01 in 2031 while its value uses $0.45 and $0.17.** Returns and the weighted $1.89 use one cent. Consistent figure: $0.34, weighted about $2.07. Range top moves one cent.
13. **JUDGMENT, both ways. Changes between runs.** Fair on their own evidence: four aircraft a month (guided), spending cuts after certificate or failure, 12% rate (ASTS and AMPX have 12%), test aircraft moved out of development (the size is a guess), bear floor. Weak: raising long-run margins to sit nearer the model's own 2036 margins, which is no outside evidence. A 30% bull margin in 2036 against about 10% at Cirrus is generous.

**Checked and sound:** gross cash $2,198M, debt and the $450M purchase are each counted once. The Aerosonic award sits in 2028 only. Multiples follow the formula and the peer ratio; the cap of 12 does not bind. Raise timing and cash use ($4.0B in the base) match mine. Toyota's $250M is properly tied to unsigned contracts. Dubai, ANA, Delta and defense claims match the sources in research. Lawsuit text is neutral and names nobody. FAA shares, guide, award dates, offering, sale program and Resonant terms match the filings I opened. The January high was $16.30, so "78% down" is right.

**Final view after both parts.** Odds about 48 / 32 / 20, fair value about **$1.70**, start-buying range about **$1.40 to $2.20**. After FAA pilots fly for credit about $2.00 to $3.00; after a certificate about $2.90 to $4.00. Too dear on price. **Watch, on the certificate alone**, by the letter of the rule. No input I would defend makes it a buy at $3.60.

**Strongest case against me:** cash is 57% of market value and past loss-makers that rich in cash averaged 1.9 times in five years (43 cases). **Strongest case against the stock:** the burn group's middle result was 0.43.

**Not checked:** build cost, any fare, New York trip counts, KPMG, McKinsey, Bain and Eve figures, ITC odds, AW609 status after February 2026, the FAA order, whether consensus counts Resonant, whether awards were counted with sponsor shares.

**Would I sign it:** yes if points 1, 2, 3, 6 and 8 are fixed and 4 is shown.
