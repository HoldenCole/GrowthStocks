# Skeptic review of LUNR and what changed

A fresh reader with no stake in the model attacked it. Full text: `data/skeptic_raw.md`. The reader rebuilt the base-case cash flow model and five-year return independently and matched the workbook, then raised 13 objections. Weighted value moved from $3.73 to $3.13 and the buy price from $2.79 to $2.35, or $3.03 with my 5% odds of a Moon-base boom. The verdict stays Avoid. (Numbers of 24 December. The last section has the current ones.)

| Value per share | Bear | Base | Bull | Weighted | Buy below |
|---|---|---|---|---|---|
| Before | $0.32 | $2.67 | $11.48 | $3.73 | $2.79 |
| After | $0.11 | $1.79 | $10.99 | $3.13 | $2.35 |

"Effect" below is the change in base value from that item alone, measured on the final model.

| # | Objection | Verdict | What I did |
|---|---|---|---|
| 1 | Satellite orders of 28 to 71 a year have no precedent | Right | About 72 bodies won since 2022 is 14 to 18 a year; 2026 was the peak at 38. Base now runs from 20 in 2027 to 30 in 2031 and 40 in 2036. Bull cut from 36-100 to 32-72, bear from 20-24 to 12-15. I went below the suggested 28 to 44 because no quantity is published for the next batch. Effect: -$1.52 on base; 28 to 44 would give $2.25 |
| 2 | Overhead: Q1 pace and the finance chief's comment left out | Right | All three quarters ($22M, $42M, $43M) and both comments are in the memo and the Quality tab. FY27 falls from $161M to $150M, FY36 from $230M to $209M. Effect: +$0.33 |
| 3 | The relay price does not earn back its cost | Right | Price raised from $125 to $155 a minute. At that price my minutes earn 11% by 2035. The false reason is gone. At NASA's minimum use it would take about $215 by my arithmetic (reader: $190). Memo shows "built but earns nothing" ($0.06) and "cancelled now" ($0.77). Effect: +$0.45 |
| 4 | Tax agreement: amount disclosed, direction wrong, sale trigger missing | Right | Checked in the 2024 prospectus and the agreement. Dated figures added, wording corrected, $100.4M deducted in the sum of the parts and the bear break-up. Bear -$0.13 |
| 5 | "What the price needs" contradicts the bull case | Right | Memo now gives both routes: about $7.8B at a 10% margin on cash flows alone, or $3.2B at 12% with 16x EBITDA after stock pay. The wrong sentence is deleted. Second base rate added |
| 6 | No scenario above consensus | Partly right | No fourth case. The new frontier section does that job: $60 a share in 2036, $21 today, 39% odds needed, 5% given. The old 5% boom sentence is removed, so it counts once |
| 7 | The finance chief said revenue would not fall back | Right on the omission | Quoted. I keep the step down to about $240M a quarter and say so: it already needs $170M won and earned inside 2027, against $62M to $115M in 2026. FY27 is $961M (was $975M). The reader found that $1.1B in 2027 adds only $0.14 to base value; I did not re-run that |
| 8 | Stock pay carries a one-off forward | Right | The Lanteris grant ends in January 2027. FY27 falls from 4.2% to 2.4% of sales ($23M), then stays there. Effect: +$0.25 |
| 9 | Bear and bull odds use different logic | Rejected | Odds stay 30/50/20. The bear does not need every accident: satellite orders at 16 a year, the record pace, take the base to $0.80 alone. 20/60/20 would give $3.29 weighted |
| 10 | Base sells shares above its own value | Right | Shares are now sold at $2.60 to $3.20 in 2028 to 2030, the base's own path. Shares in 2031 rise from 294M to 334M. Effect: -$0.18 |
| 11 | The valuation spread is hidden | Right | Year-ten exit added to the table: base methods run $1.48, $2.10 and $3.16. York's sales multiple (about $4.50) and a buy range of about $2 to $4 are stated |
| 12 | $587M customer described too harshly | Right | Memo now says the contract is signed, more than $600M, an estimate, with $45M authorised at the start |
| 13 | Value if consensus comes true is understated | Right | Now "about $12, some 20% above the price" |

**Changes the reader did not ask for.** Exit multiples now allow for stock pay: peers trade at 14x to 16x EBITDA after it, and my multiple applies before it. Year five falls from 12x to 11x (base) and 14.5x to 13.7x (bull); effect -$0.11 on base. Base terminal margin falls from 9.5% to 9%, in line with the smaller business; effect -$0.06.

**Where I end up against the reader's range.** They would sign with a buy price shown as $3 to $4.50. I show about $2 to $4. The gap is the satellite path and the exit multiple.

**Strongest argument against my verdict, which I accept as unresolved:** the company won $1.77B of work in nine months, its finance chief says revenue is at a new level, and a case close to consensus is worth more than the price. The relay price and the next satellite batch are unknown, and either could move the base by more than a dollar.

**Correction, 24 December.** Fourth-quarter 2026 amortization was entered as a yearly rate ($24.6M) when the model wanted the amount left in the year ($6.1M). Found while reviewing Firefly. FY26 operating margin moves from -18% to -16%. Weighted value moves by a tenth of a cent, and the verdict does not change.

## 26 December 2026: the year-five sale multiple

The project now takes this multiple from past prices of companies with the same growth and margins (`shared/MODEL_GUIDE.md`; inputs in `data/processed/multiple_inputs.json`, written before the run; live in the PastPrices tab). Case odds, sales and margins did not change.

| | Bear | Base | Bull | Weighted | Start buying |
|---|---|---|---|---|---|
| 2031 multiple of sales, before | 0.70 | 1.01 | 2.27 | | |
| 2031 multiple of sales, after | 1.29 | 1.89 | 2.47 | | |
| Value before | $0.11 | $1.79 | $10.98 | $3.13 | $3.62-4.87 |
| Value after | $0.30 | $3.08 | $11.22 | $3.88 | $4.20-5.91 |
| Value with my own named peers, same share rule | $0.05 | $1.81 | $10.75 | $3.07 | $3.56-4.75 |

- **Steps in the weighted value:** new share prices and extra shares -$0.06, new multiples +$0.81.
- **Gross margin.** The company reports it before depreciation. I take depreciation off for the formula: 25.7% becomes 19.5% in the base, 29.7% becomes 24.6% in the bull. Without that the base multiple would be 2.06.
- **Shares.** Base 1.37 times today's before, 1.22 after, because new shares fetch a higher price. Bull 1.05 before, 1.20 after. Sales in base and bull only match the record, so they get the lower of the market path and the case's own worth. Without them the weighted value would be $4.00. The bear sells because it needs the cash, so it gets the market path less 10% (NewShares tab). That replaced a path I had typed by hand.
- **Bear.** Half of its weight is still on the break-up. It ends at 9% of today's price, against 53% in the record. I leave it: sales fall 31% below today's because the unnamed customer, the lander program and an engineering contract go.
- **Range.** With the lower and upper quarter of past prices in base and bull the weighted value is $2.96 and $5.39. The top of the start range is $4.59 and $8.08. The price is above both.
- **My doubt.** The base multiple looks high. It is 21 times EBITDA before stock pay for a company with no operating profit. York sells at 1.1 times sales and Lanteris was bought at 1.4. With 1.4 the weighted value would be $0.36 lower.
- **Peers.** All nine listed companies the model already named, none left out. I had seen most of these ratios in another company's file before I fixed the list.

**Stock pay, third run of 26 December 2026.** Stock pay now turns into shares at the market path, not at a case's own worth and with no 10% discount, because staff get shares at the market price of the day (guide point 6c). The weighted value went from $3.77 to $3.88 and the start range from $4.12-5.75 to $4.20-5.91. Still Avoid.
The audit expected +2.3% and this is +2.9%: the bear's own share sales also move up with its higher 2031 price. I left the planned sales in dollars as they were, so the base count in 2031 is 1.22 times today's, below the 1.3 of the record. Selling enough to reach about 1.3 would give $3.84 instead of $3.88.
