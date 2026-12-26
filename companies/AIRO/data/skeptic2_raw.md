# AIRO: second reviewer's own value, written blind

Written 2026-12-26 01:13 UTC. Before this I had read research.md, facts.csv, the raw estimate file, the 10-Q for September 2026, the Q3 call and live price pages. I had NOT opened model.py, memo.md, review.md, results.json, strict.json, multiple_inputs.json, memo_filled.md, skeptic_raw.md or spot_check.md. The instruction that started me told me the modeler's multiples (0.8, 2.2, 3.41) and the word. So this is blind to the model, but not to the argument.

**Value today: $5.2 a share at 14% a year. Working range $3.3 to $7.4. Price $3.46.**

| 2031 | Bear | Base | Bull |
|---|---|---|---|
| Odds | 40% | 43% | 17% |
| Drone sales, $M | 72 | 214 | 510 |
| Other units, $M | 5 | 11 | 20 |
| Total sales, $M | 77 | 225 | 530 |
| EBITDA after stock pay | 0% | 10.5% | 18% |
| What a buyer pays, x sales | 0.5 | 1.8 | 3.0 |
| Same, x EBITDA | none | 17 | 17 |
| New shares sold | $45M at $2.60 and $1.60 | $40M at $3.20 | $50M at $5.00 |
| Cash at end, $M | 39 | 53 | 96 |
| Shares, millions | 61 | 52 | 49 |
| Price in 2031 | $1.23 | $8.71 | $34.11 |
| Worth today at 14% | $0.64 | $4.53 | $17.71 |

- Average 2031 price $10.04, or about 24% a year from $3.46. Base alone is about 20% a year.
- Over half the value ($3.0 of $5.2) sits in a 17% bull case. That is the weak point.
- Base multiple alone, all else fixed: 0.76x gives $4.21; 1.6x $5.02; 2.2x $5.60; 3.41x $6.76.
- With odds of 50/38/12 the value is $4.16. With 35/43/22 it is $6.07.
- Low end: 16% a year, base 1.2x, odds 50/38/12. High end: 12%, base 2.4x, odds 33/45/22.
- My word at this point, before any house rule: a small buy, high risk. Not a clear miss, not a table-pounder.

Why 1.8 times sales. Live figures from stockanalysis.com/stocks/TICKER/statistics/, read 2026-12-26 (sales multiple, EBITDA margin):
AVAV 3.47 at 11.1%; KTOS 3.14 at 5.5%; MRCY 5.55 at 9.9%; ESLT 4.32 at 11.8%; CVU 1.32 at 8.6%; PSN 1.13 at 7.5%; VVX 0.65 at 6.3%; DCO 2.90 at 14.7%; CDRE 2.35 at 15.7%; TATT 2.75 at 14.1%; DRS 2.59 at 13.5%.
Large product makers with thin margins fetch 3 to 5.5 times. The small one (CVU) gets 1.3. Service firms get 0.6 to 1.1. AIRO in 2031 would be small, with two main buyers and weak controls, but still growing. So 1.8, with 1.2 to 2.6 as honest bounds.

Facts checked in the 10-Q ([link](https://www.sec.gov/Archives/edgar/data/1927958/000149315226051387/form10-q.htm)): cash $37.8M, debt $1.17M, owed to related parties $3.5M, no earn-out left, 31,857,420 shares.

---

# Part 2: after reading the model, memo, review and guide (2026-12-26 01:17 UTC)

Nothing above was changed. I ran a copy of the model and got the published values to the cent.

**My word: START BUYING, very small, low confidence. I am about 60% sure of the word.** Value $2.90 to $3.40. Start buying $2.50 to $3.90, buy more $1.90 to $2.50. The base should be about 2.5 times sales, not 3.41.

## The multiple

| Base / bull, x sales | Base value | Weighted | Start-buying top | Word at $3.46 |
|---|---|---|---|---|
| 0.76 / 2.26 (modeler's peers) | 1.36 | 1.65 | 1.93 | Avoid |
| 1.61 / 3.18 (both halfway) | 2.09 | 2.24 | 2.77 | Watch by a cent |
| 1.61 / 4.47 (halfway in the base only) | 2.09 | 2.41 | 3.02 | Watch |
| 2.2 / 4.47 | 2.63 | 2.75 | 3.52 | Start by cents |
| **2.5 / 4.47 (my choice)** | 2.89 | 2.92 | 3.77 | Start |
| 2.5 / 3.7 | 2.89 | 2.82 | 3.62 | Start |
| 3.41 / 4.47 (published) | 3.61 | 3.38 | 4.45 | Start |

With the bull at 4.47 the word turns at about 2.13 in the base.

**1. 3.41 is too high, but not by a third (JUDGMENT, value too high by about $0.45).** I redid the sums on the study's own rows (non-drug, sales over $20M, 2013 to 2026, each year weighed the same; EBITDA = operating result plus depreciation, so after stock pay).

| Group, sales growth 5% to 25% | Lower quartile, middle, upper | Rows / companies |
|---|---|---|
| Gross margin 35-60%, EBITDA margin 5-13%, growth 10-20% only | 0.55, 2.08, 3.91 | 13 / 12 |
| Gross margin 35-60%, EBITDA margin 5-13% | 1.39, 2.39, 3.91 | 34 / 26 |
| Gross margin 35-60%, operating margin -10% to +5% (closest to AIRO's base) | 2.03, 2.57, 4.65 | 72 / 45 |
| Same, sales under $300M | 1.83, 2.37, 3.16 | 19 / 15 |
| Any gross margin, EBITDA margin 5-13% | 2.26, 3.10, 4.23 | 91 / 55 |

The modeler's 2.2 rests on 13 rows and leans on cheap names such as GoPro and Inseego. The wider groups say 2.4 to 3.1. The list also holds AeroVironment itself, at 12 times in March 2026. 3.41 is still inside the quartiles.

**2. 44 times EBITDA is odd but not proof.** Today KTOS sells at 57 times, MRCY 56, ESLT 37 and AVAV 31, with EBITDA margins of 5% to 12%. All are far bigger. Small CPI Aero sells at 15 times (1.32 times sales, 8.6% margin). At 2.5 AIRO's buyer pays about 32 times.

**3. The seven drone makers do not settle the exception (JUDGMENT).** EBITDA margins, last 12 months: Red Cat -174%, Ondas -88%, Unusual Machines -75%, DroneShield -11%, Kratos 5%, AeroVironment 11%, Primoco 36%. Four of seven lose money. All grow 28% or more, several by buying companies. The base case is a 16% grower. They price hopes for 2027, not a thin, slower AIRO in 2031. Only AVAV and KTOS are thin and earning: 3.1 to 3.5 times, at 14 to 18 times AIRO's size. (stockanalysis.com statistics pages, read 26 December 2026.)

**4. Does the halfway exception apply?** By its letter there is a fair case: gross margin does not show overheads, and the whole thin-margin group's middle (2.4) is under 3.41, which is the modeler's own test. That gives 1.61 and Watch. But the 0.76 it is averaged with is itself wrong. It takes a middle of five firms, cuts it 30%, and applies it to a profit that has not matured. Only 3 of 34 thin-margin rows sold that low. I would use the record's thin-margin middle directly. Halfway between my blind 1.8 and 3.41 is also 2.5.

**5. Was 0.8 plainly too low? Yes** as a 2031 price for a company growing 16%. AIRO sells at 0.62 now while losing money and shrinking in the fourth quarter.

## The base case

**6. ERROR, value too low.** review.md says base sales grow 1.56 times against 1.5 for the list. The 1.56 is 2031 over 2025, which is six years. Over five years it is 1.34 to 1.36 times (2030/2025 or 2031/2026). The list's own middle would give about $157M in 2031, not $142M. Raising the base's own-use, US and RQ-70 units by 25% gives $169M and, at 2.5 times, a weighted value of $3.74 and a top of $4.71. So half of that lifts the value by roughly $0.40. The base is cautious, not generous. It sits far under analysts ($394M in 2030).

**7. Bull odds of 6% look low, bear odds of 30% look low too.** I had 17% and 40%. At 2.5 times, odds of 40/52/8 give $2.93, and 35/53/12 give $3.61. The two mostly cancel. Neither moves the word.

**8. The 2028 buyer pays less than the market (JUDGMENT, too low).** A board does not sell a third below the market price. At 1.6 times drone sales the weighted value rises $0.08, with the base at 3.41 or at 2.5.

**9. The price path is odd.** Base goes from $11.53 in 2031 to $8.28 in 2036, because the multiple falls from 3.41 to 1.38. At 2.5 the 2031 price is $8.44, so the two years nearly agree. This is one more sign for 2.5.

## Facts

- Cash $37.818M, debt $1.166M, owed to related parties $3.5M, no earn-out, 31,857,420 shares, 0.1M warrants at $16.83, 0.3M at $11.00, 0.7M stock units: all match the [10-Q](https://www.sec.gov/Archives/edgar/data/1927958/000149315226051387/form10-q.htm). Q3 sales $17.5M and operating loss $13.1M match SEC data.
- Share sale: $100M shelf, $50M at market inside it ([S-3](https://www.sec.gov/Archives/edgar/data/1927958/000149315226051460/forms-3.htm)); Cantor takes 3% ([8-K](https://www.sec.gov/Archives/edgar/data/1927958/000149315226051518/form8-k.htm)). No effectiveness notice on the [SEC list](https://data.sec.gov/submissions/CIK0001927958.json) today.
- **ERROR in wording.** "2027 growth faster than 2026" was said on the May call ([Q1](https://stockanalysis.com/stocks/airo/transcripts/629055-q1-2026/)), not in August. I did not find it on the August or November calls. The memo lists it as current guidance. Date it May and say it was not repeated.
- **Odds of a good 2027 guide: 20% looks too low (JUDGMENT).** In March 2026 the guide was about 70% to 76% of a $150M book. The same share of the $150M foreign book gives about $105M to $114M of sales, and of the full $200M about $140M to $152M. I would say 40% for $125M or more. A guide is management's hope, not delivered sales. But a guide under the analysts' $158M is about 85% likely, so the price may well fall on the day.
- Contract values are still not published. I could not check them.
- I did not open the proxy, so the 20% and 2.5% payments are taken from the folder.

## Fix before it is shown

1. Base multiple about 2.5, or show 2.5 and 3.41 side by side with the top of $3.77. As published, a $4.45 top is too generous.
2. Correct the 1.56 (six years, not five).
3. Date the 2027 growth claim to May.
4. Raise the good-guide odds or defend them, and rerun the event ranges.
5. Say plainly: at 1.6 times it is a Watch. The stricter test at 2.5 would top out near $3.30 (my scaling, not a run), also a Watch.

**Strongest case against me:** the word rests on buyers paying four times today's sales multiple (2.5 against 0.62) for a company that must sell shares first.

## What the guide should say about thin margins

"If year-five EBITDA after stock pay is under about 13% of sales, use the middle for thin-margin companies (about 2.5 times sales at a 35% to 60% gross margin, about 3 for all), not the growth and gross-margin middle." Evidence: 58 companies growing 5% to 25% with EBITDA margins of 3% to 13% had a middle of 2.9 times sales (90% range 2.5 to 3.4), against 3.8 at margins of 13% to 20% (57 companies) and 4.9 at 20% to 30% (40 companies). One middle per company. US survivors only.
