# Skeptic review of VOYG and what changed

A fresh reader with no stake in the model attacked it. Full text: `data/skeptic_raw.md`. They confirmed the share count, the capped calls, the 38.9% outside share of Starlab, the Astrobotic price and the NASA awards, then raised 13 objections. I reopened the sources behind objections 2, 3, 4, 7 and 11 and the LUNR and FLY models behind 6 and 8. I fixed the new inputs in writing before I ran the model, and changed the errors in both directions together. The verdict stays Avoid. (Numbers of 24 December. The last section has the current ones.)

| | Before | After |
|---|---|---|
| Bear / base / bull value | $0.01 / $2.10 / $38.78 | $0.01 / $0.89 / $34.88 |
| Weighted value | $8.70 | $7.38 |
| Start buying (counts 3% odds of the big idea) | $9.60 to $13.20 | $8.60 to $11.40 |
| Buy more | $7.20 to $9.60 | $6.60 to $8.60 |
| Five-year return on the weighted price | -3% | -7% |
| Average of the three five-year returns | -31% | -37% |
| Base revenue FY27 / FY28 / FY31 | $439M / $549M / $751M | $462M / $549M / $747M |
| Bear / bull revenue FY27 | $301M / $554M | $338M / $566M |
| Base EBITDA before stock pay FY27 / FY31 | -$94M / $44M | -$91M / $36M |
| Base 2031 multiple of sales, without the station | 1.75x | 1.12x (15x EBITDA on the average 2031 and 2036 margin) |
| Station, weighted, per share | $3.37 | $4.40 |
| Weighted chance of a working station | 21% | 17% |

| # | Objection | Verdict | What I did |
|---|---|---|---|
| 1 | The base value is one sales multiple and cannot see margins | Right | The 2031 multiple in base and bull is now a formula: 15x or 18x EBITDA before stock pay, on the average margin of 2031 and 2036. Both numbers were already on the Inputs tab, unused. The memo says near the top that the base rests on this. On the EBITDA of 2031 alone the base is $0.25 and the weighted value $6.84. At the old 1.75x and 3.2x of sales they are $1.91 and $8.27 |
| 2 | The outside price for Starlab was dismissed for a wrong reason | Right on the reason, part on the value | Outsiders paid $82M in 2025, $7M in Q1, $12M in Q2 and $2M in Q3 2026. The Q2 money came after NASA's paper of 24 March and implies about $1.2B for the venture, or $13 a share. The 2025 money implies about $630M, or $8. All of it averages about $9. I give that average a 25% weight in base. Not more, because only $14M came after March, the terms are not public, and some buyers are suppliers or customers. At full weight in base the weighted value is $8.02 |
| 3 | 2027 defence sales too low | Mostly right | Work in hand now covers the $335.3M of firm contracts due, so 2027 core sales go from $275M to $299M, close to the company's 25% growth. The drop from the fourth to the first quarter is smaller. I kept orders at $408M, between the $329M of the last 12 months and the $458M pace of the last two quarters. Bull orders in base would give $8.51 and $10.81 |
| 4 | Part of the Astrobotic earn-out is missing | Right | $116.2M less $69.5M paid leaves $46.7M at fair value and at most $59.3M. About $17.1M is in current payables. Base and bull now carry the other $42.2M, bear $29.6M, once each. The balance sheet supports this: $66.1M of long-term liabilities is about $29.6M of earn-out, $32.9M of contract losses and $3.6M that was there before |
| 5 | The odds of a working station break the model's own rule | Right | At the low price the base case gives no funding. At the high price I raise the funding odds from 60% to 75%, because the old figure mixed both. Base odds fall from 14% to 5% |
| 6 | Three Moon forecasts share one $10B ceiling | Right | New MoonCeiling tab, a check and a memo table. Bases take 66%. The three bulls took 132%; they now take 123% and cannot all come true. Voyager's bull awards are cut from $4.2B to $3.3B, so that they fit beside the other two bases with a fifth left for others. The base lander margin in 2031 falls from 13.5% to 10%, the LUNR figure |
| 7 | Wrong bid date | Right | 14 December, not 8 December (NASA's page) |
| 8 | Old Firefly multiples in a note | Right | Now 1.8x for defence software and 1.1x for landers. No effect on value |
| 9 | The buying range stretched the station value | Right | The shared BuyZone tab scales the whole exit multiple. I rewrite those cells from `model.py`, so only the sales multiple moves. Alone, the bottom of the range rises from $9.56 to $9.70 |
| 10 | Consensus EBITDA is weak evidence | Right as a disclosure, not adopted as a number | The memo and Guidance tab now say so. I kept my overhead and margin. The reader's -$60M for 2027 needs a 20% margin before depreciation, and the last quarter was 11.5% as reported |
| 11 | "Twelve companies are competing" had no source, and Voyager is not one | Right | I found the published list. Voyager is not on it. The memo now says so and links it |
| 12 | Bear 2027 sales below firm contracts | Right | $338M, up from $301M. Part of the firm work still slips a year with Griffin-1. No effect on value |
| 13 | The tag line in `about.json` oversells | Right | Already corrected outside this revision |

**From $10.91 to $8.70 to $7.38.** Each line is a full run that adds one step to the line above.

| Step | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| First full run | $0.01 | $3.03 | $47.71 | $10.91 |
| Base overhead, research, stock pay and capex cut | $0.01 | $3.35 | $47.71 | $11.05 |
| Base defence margin 1 to 2 points higher | $0.01 | $3.40 | $47.71 | $11.08 |
| Bear costs cut after 2027 | $0.01 | $3.40 | $47.71 | $11.08 |
| Bull costs lower, break-even at the end of 2027 | $0.01 | $3.40 | $50.47 | $11.63 |
| Final operating margin 7.5% base and 13% bull, not 9% and 14.5% | $0.01 | $3.40 | $49.43 | $11.42 |
| Base 2031 multiple 1.75x sales, not 2.1x | $0.01 | $2.49 | $49.43 | $11.01 |
| Bull station price $350M per crew-year, not $420M | $0.01 | $2.49 | $43.85 | $9.89 |
| Station running cost $500M to $600M a year, not $380M to $430M | $0.01 | $2.40 | $39.50 | $8.98 |
| Bull odds of the high price 70%, not 80% | $0.01 | $2.40 | $38.21 | $8.72 |
| Working capital fitted to the balance sheet without the station | $0.01 | $2.46 | $38.73 | $8.86 |
| New shares sold at each case's own prices | $0.01 | $2.10 | $38.78 | **$8.70** |
| Review: earn-out and long-term liabilities | $0.01 | $2.01 | $38.78 | $8.66 |
| Review: 2027 sales cover firm contracts | $0.01 | $1.99 | $38.77 | $8.65 |
| Review: 2031 multiple tied to the margin | $0.01 | $0.89 | $36.84 | $7.77 |
| Review: bull Moon awards cut | $0.01 | $0.89 | $34.93 | $7.39 |
| Review: base lander margin | $0.01 | $0.54 | $34.93 | $7.23 |
| Review: station funding odds | $0.01 | $0.57 | $34.93 | $7.24 |
| Review: outside investors' price | $0.01 | $1.21 | $34.93 | $7.53 |
| Review: new shares sold at the lower prices | $0.01 | $0.89 | $34.88 | **$7.38** |

Two steps that did not change these values are left out: the 2036 multiple, which only sets the ten-year price, and the amortization of the first quarter. The three station judgments took $2.29 off the first version. They were made after I had seen the first result, so weigh them with that in mind.

**Also tested and not adopted.** The reader would carry about $5 a share for the station and gets a base of $5 to $7 and a weighted value of $10 to $12. I did not follow them that far. Their base needs a sales multiple that a 5% EBITDA margin does not support, and full weight on small cheques with unknown terms.

**Other changes.** The ownership and cash figures behind the outside price are now shown by quarter on the Starlab tab. The Capital tab has a part D on the earn-out. The Stress tab was run again with new lines. The station's advances from partners now leave through customer advances, where they most likely sit. I also ran two read-only git commands during this work, against the instruction. They changed nothing.

**Strongest argument against my verdict, which I accept as unresolved:** the base case turns on orders. If they follow the bull path, the base is worth $8.51, not $0.89, and with bull margins and lower overhead as well $14.92. The last two quarters ran at $458M a year, and one large interceptor order could put Voyager on that path. Outside investors also kept buying Starlab after NASA's warning, at a higher price than before. With all of those kinder base choices the weighted value is $13.69, still well below $22.93.

## 26 December 2026: the year-five sale multiple

The project now takes this multiple from past prices of companies with the same growth and margins (`shared/MODEL_GUIDE.md`; inputs in `data/processed/multiple_inputs.json`, written before the run; live in the PastPrices tab). Case odds, sales, margins and the station did not change. Multiples are without the station.

| | Bear | Base | Bull | Weighted | Start buying |
|---|---|---|---|---|---|
| 2031 multiple of sales, before | 0.90 | 1.12 | 2.78 | | |
| 2031 multiple of sales, after | 1.19 | 1.94 | 2.76 | | |
| Value before | $0.01 | $0.89 | $34.88 | $7.38 | $8.59-11.45 |
| Value after | $0.01 | $3.48 | $34.59 | $8.49 | $9.53-13.17 |
| Value with my own named peers, same share rule | $0.01 | $0.87 | $34.68 | $7.33 | Avoid |

- **Steps in the weighted value:** new price rule for new shares -$0.05, new multiples +$1.16.
- **Shares.** All share sales here pay for needs in the cash plan, so they get the market path less 10%: about $11 to $14 in the base from 2029 to 2031. Stock pay gets the path itself (NewShares tab). The base count in 2031 is 1.5 times today's. In a first run of the day every new share sold at the case's own worth. That gave a base of $1.27 and $7.50 weighted, and the guide was changed because past companies did sell shares above what later proved to be their worth.
- **An error of method is gone.** The old base and bull multiples used the margin of FY36, so part of the 2031 price came from the model's own later years. The guide no longer allows that.
- **Margins.** Gross margin is after 70% of depreciation (factories). With all of it, the base multiple would be 1.91. Operating margin is after stock pay and all research.
- **Bear.** It ends near zero, against 59% in the record. I leave it. Sales are 1.2 times today's, but $862.5M of notes come first.
- **My doubt.** 1.94 times sales is 40 times the base EBITDA of 2031. The record has few companies with 10% growth and no profit that also owe this much. The direction of the error is up, by at most $1.16 a share weighted.

**Stock pay, third run of 26 December 2026.** Stock pay now turns into shares at the market path, not at a case's own worth and with no 10% discount, because staff get shares at the market price of the day (guide point 6c). The weighted value went from $7.91 to $8.49 and the start range from $9.17-12.22 to $9.53-13.17. Still Avoid.
The audit expected +5.6% and this is +7.2%. The audit held the price of share sales still. Here sales follow the same path, and that path ends higher once fewer shares go to staff. With sale prices held, this model also gives +5.6%.

## 26 December 2026: two Pentagon research deals

The project's search of award records found two deals that our files did not name. Both are real.

- **[$22.4M](https://www.fpds.gov/ezsearch/search.do?s=FPDS&indexName=awardfull&templateName=1.5.3&q=HY02332690030+9700+) from the Strategic Capabilities Office** to the Nanoracks unit, signed 7 August 2026 and running to 10 October 2030. "Birdcage and Waldos" is a set of prototype dispensers that release small satellites. Voyager announced it on 5 October 2026.
- **[$16.5M](https://s206.q4cdn.com/740209347/files/doc_news/Voyager-Awarded-16-5M-DARPA-Contract-2026.pdf) from DARPA** to the Valley Tech unit for rocket motors with thrust that can be set after they are made. It runs to 26 November 2027.
- **Already inside the forecast.** Both were signed before 30 September. The company counts every written contract in funded backlog, and the model starts from that backlog ($742.1M less $347M of Astrobotic). The November sales guide came later still. Voyager does not list the deals by name, so this rests on its definition. If it booked the $22.4M in the fourth quarter instead, that is part of the $91M of new orders I already assume there.
- **Decision: no input changed.** Adding them would count them twice. $0.01 / $3.48 / $34.59, weighted $8.49, start $9.53 to $13.17, Avoid.
