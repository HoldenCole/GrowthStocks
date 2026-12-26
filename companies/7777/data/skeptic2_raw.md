# 3-D Matrix (7777): second reader's own value

Written before opening any model file. Inputs fixed 2026-12-26 03:21 UTC. Price ¥342 (25 December 2026).
Read so far: only the files allowed in step 1. Every fact below is from [research.md](research.md), whose links I did not open yet. Judgments are mine.

## 1. Inputs, written down before the run

Fiscal years end in April. FY2032 = May 2031 to April 2032. Rate: $1 = ¥160 throughout (ECB file of 24 December 2026 gives 162; the plan uses 160.4). Horizon: 5.35 years. Discount rate 11%: one product, one country, one supplier, but it earns money.

**Odds: bad 35%, middle 45%, good 20%.**

| FY2032 driver | Bad | Middle | Good |
|---|---|---|---|
| Average US hospitals using the gel regularly (about 880 on 31 October 2026) | 950 | 1,700 | 2,400 |
| Gut sales per user, a year (today about $62,000 after my guess for nose and throat) | $50,000 | $63,000 | $78,000 |
| US ear, nose, throat and new uses, $M | 9 | 23 | 45 |
| Europe and Middle East, ¥M | 2,100 | 3,010 | 4,500 |
| Japan, ¥M | 900 | 1,090 | 1,300 |
| Australia and other, ¥M | 750 | 1,170 | 1,800 |
| Gross margin, full cost | 72% | 79% | 82% |
| Research, % of sales | 7% | 7.5% | 7% |
| Selling and admin incl. stock pay, % of sales | 57% | 49% | 45% |
| Equipment written off, % | 0.3% | 0.3% | 0.3% |
| Growth FY2032 / FY2033 | from the path / 1% | path / 6% | path / 13% |
| Cash tax to FY2030, then to FY2032 | 15%, 25% | 20%, 25% | 22%, 28% |
| Working capital, % of sales (46% today) | 42% | 39% | 36% |
| Shares FY2032 over 128.0M basic | 1.25x | 1.30x | 1.20x |

- Shares: 9.9M in-the-money warrants and options come first (cash ¥1.35B). The rest follow the guide: sold at the lower of the price path less 10% and the case's own worth. The company's own record is far worse (2.9 times), but the need has gone.
- Sale multiple: the guide's formula at each case's own numbers, peer ratio 0.69 (times 0.88). Bad case times 0.8, since the company earns money today.
- Value = half sale value, half cash flows. I show each alone.
- Why the bad case may end under the earners' row (0.66 to 0.72 of today's price): sourced facts, fixed now. The basic RADA16 patents have run out. One Chinese maker supplies the powder. The best random trial for prevention failed. The going-concern note was removed only in June 2026, and the company lost money in FY2025. It sits between the earners' row and the small loss-makers' row (0.29 to 0.65). I accept 0.50 to 0.72.
- No separate line for the big idea. The good case holds part of it.

## 2. What came out (finished 2026-12-26 03:22 UTC, before opening any model file)

**One change after the first run, by the guide's bear test.** My first bad case ended at ¥311, or 0.91 of today's price. That is above the row, so it was not a bad case. I cut it: 820 average users, $46,000 a user, $7M other US uses, Europe ¥1.95B, Japan ¥0.85B, other ¥0.69B, gross margin 71%, selling cost 59%, research 7.5%, growth after 0%. US sales then peak at about $60M this year and fall to $45M. It ends at ¥243, or 0.71 of today's price, against the row's 0.66 to 0.72. Nothing else was changed.

| FY2032 | Bad 35% | Middle 45% | Good 20% |
|---|---|---|---|
| US sales, $M (FY2027 first) | 60 to 45 | 61 to 130 | 64 to 232 |
| Group sales, ¥B (12.8 today) | 10.6 | 26.1 | 44.8 |
| Growth a year from today | −3% | 14% | 26% |
| Gross margin | 71% | 79% | 82% |
| Operating margin after stock pay | 4.2% | 22.2% | 29.7% |
| Operating profit, ¥B (2.2 today) | 0.4 | 5.8 | 13.3 |
| Sale multiple of sales | 2.4 | 5.0 | 6.9 |
| Shares, M | 160 | 166 | 154 |
| Price in April 2032 | ¥243 | ¥990 | ¥2,295 |
| Worth today, sale multiple only | ¥139 | ¥567 | ¥1,313 |
| Worth today, cash flows only | ¥62 | ¥307 | ¥778 |

| | Fair | Start buying | Buy more |
|---|---|---|---|
| **Half and half (my answer)** | **¥441** | **¥378 to ¥566** | **¥284 to ¥424** |
| Sale multiple only | ¥566 | ¥441 to ¥689 | ¥331 to ¥517 |
| Cash flows only | ¥316 | no range | ¥237 |

**Word by the rule: Buy more, with low confidence.** ¥342 is inside the buy-more range.

- **What weakens it.** Cash flows alone give ¥316, under the price. The middle case sells at 22 times operating profit while it grows 7%. That is dear. The formula carries the word, not the cash.
- **Named peers instead of the formula** (their middle, 3.8 times, in the middle and good cases; 0.8 of it in the bad): fair ¥365, or about ¥313 to ¥470 for start buying. Word: Start buying.
- **Discount rate** 9%, 10%, 12%, 13%: fair ¥524, ¥478, ¥409, ¥382.
- **US users 20% lower by FY2032, or sales per user 20% lower:** fair ¥387. **Margin 3 points lower in all cases:** ¥404. **$1 = ¥140:** ¥401.
- **Odds 45/40/15:** fair ¥377, buy more up to ¥362. **25/50/25:** ¥505.
- **Chance of losing half:** 9% from my cases as an earner, 15% as a loss-maker, plus the record of 10%: about 10%. I think that is too low. The company has one year of profit. The small loss-maker record is 52%.

---

*Everything above was written before I opened a model file. Everything below came after.*

## 3. Against our own model (opened after 03:22 UTC)

**A slip of mine first.** The project's code stops the buy-more range at the bottom of the start range. So my buy-more range is **¥284 to ¥378**, not ¥424. The word does not change. On named peers it is about ¥235 to ¥313, so Start buying.

| | Ours | Mine | Yen on the weighted value, theirs less mine |
|---|---|---|---|
| Weighted value | ¥397 | ¥441 | −44 |
| Start buying | ¥345 to ¥500 | ¥378 to ¥566 | |
| Buy more, top | ¥345 | ¥378 | |
| Word | Buy more, by ¥3 | Buy more, by ¥36 | |
| Odds | 35 / 40 / 25 | 35 / 45 / 20 | +30 |
| Dollar rate | 161.95 | 160 | +4 |
| Bad: US sales FY2032 | $52M | $45M | +1 |
| Bad: margins and stock | 5% | 4% | +2 |
| Middle: US sales FY2032 and growth after | $120M, 3.4% | $130M, 6% | −17 |
| Middle: margins, stock and receivables | 20.3% | 22.2% | −2 |
| Good: US sales FY2032 and growth after | $204M, 8.6% | $232M, 13% | −47 |
| Good: margins, stock and receivables | 27.6% | 29.7% | −6 |
| Other areas, all cases | near the same | | 0 |

I put their inputs into my sheet one after another. It then gives ¥406 against their ¥397. The ¥9 left is method: when each yen arrives, tax and the years after 2032.

**Who is right?**

1. **Good case: they are.** My $232M is too much. The company puts the world market for gut products at [¥41.9B today plus ¥104.3B not yet served](https://www2.jpx.co.jp/disc/77770/140120260730502859.pdf) (read 26 December 2026). In the same deck it takes the US as 40% of the world device market. That makes about ¥17B and ¥42B for the US [my sum]. My good case needs over half of both together. Theirs needs about half.
2. **Odds: between us.** They counted 48 device firms and 56% kept growing 20% or more. I counted nothing. But their good case still needs half of a market the company has only estimated. I would use 22.5%.
3. **Middle case, last two years: closer to me.** Their US growth falls to 5.8% and 4.2%. They cut use per hospital each year, but the company says orders per site are [at or above last year](https://www2.jpx.co.jp/disc/77770/140120261210594446.pdf) (10 December 2026). Against me: their $105M of gut sales in FY2032 already equals the whole US market served today, by the sum in point 1.
4. **Bad case: the same.** Theirs ends at 73% of today's price and mine at 71%. The record says 66% to 72%.
5. **Discount rate, sale-multiple rule, shares and the half-and-half weights: the same.** I chose mine before I saw theirs. So this is not a full second opinion on method: both of us follow one guide.

**Errors I looked for, both directions**

| Point | Direction | Size |
|---|---|---|
| Second half FY2027: they have ¥1.41B of operating profit. The plan leaves ¥0.42B, and the company says some costs [moved into the second half](https://www2.jpx.co.jp/disc/77770/140120261210594446.pdf). Selling cost should be about ¥0.3B higher | Ours too high | about −¥1.5 |
| Old tax losses: they count ¥6.0B in the middle case. The [annual report](https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100YR3G.pdf) gives a tax value of ¥746M in the US unit and ¥1,612M in the parent. That is about ¥8.4B of losses, or ¥7.7B after what H1 used [my sum] | Ours too low | about +¥2 |
| Chance of losing half: 10%. The script calls this a company that earns money, on one year of profit | Too low, in words | none on value |
| No test against the company's own market size. The memo uses a ceiling of about $300M from its own sum | Missing | none on value |
| The cash-flow half says ¥289 and the sale half ¥505. The memo says so openly | Fair | none |

I found no arithmetic error in the model.

**Six key inputs, read at the company's own reports on 26 December 2026.** I downloaded six company files again. All six are byte for byte the same as our copies.

| Input | Company says | Model | Where |
|---|---|---|---|
| US sales, H1 FY2027 | ¥4,525M, +75.1% | 4,525 | [H1 results](https://www2.jpx.co.jp/disc/77770/140120261210594446.pdf), 10 December 2026 |
| Sales and operating profit, H1 | ¥6,712M and ¥1,230M | same | same |
| Cash, bank loans, stock | ¥2,111M, ¥600M, ¥4,438M | same | same |
| Operating cash flow, tax paid | −¥649M, ¥564M | same | same |
| Shares; 36th warrant | 127,998,181 issued, 246 held; 8,622,600 | same | same; [annual report](https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100YR3G.pdf), July 2026 |
| Tax value of old losses | ¥5,382M | same | annual report, page 95 |

Also read: about 880 of 4,500 hospitals, 128 new accounts, about half of 228 from chain contracts. All match. PubMed did not let me open the PURPLE trial page, so its 11.7% and 6.3% are **not checked by me**.

## 4. News after 20 December 2026

- **22 December 2026:** a Japanese patent, shared with Gunma University, on the gel mixed with either of two drugs for inflamed bowel. It rests on mice. It does not cover the gel alone. The company says it has [no effect on this year's results](https://www2.jpx.co.jp/disc/77770/140120261222500539.pdf). No change to value.
- **25 December 2026:** close ¥342, down 1.7%, on [StockAnalysis](https://stockanalysis.com/quote/tyo/7777/). No analysts.
- One standard search found nothing newer. That does not prove there is nothing.

## 5. Where I end

**Value ¥402. Start buying ¥345 to ¥514. Buy more ¥259 to ¥345. Word: Buy more, by ¥3.** This is my own model with their good case in place of mine. I kept my odds and my middle case.

**How sure: 50% on Buy more, 85% that it is at least Start buying.** The line between the two words is inside the noise. US sales 5% lower in the middle case give ¥391 and Start buying. So do the plain prices of the peers. I would buy only a first position.

**Five changes I would make to our model**

| Change | Yen |
|---|---|
| 1. Middle case: let US growth end near 7%, not 4%. Use per hospital has not slipped yet | about +15 |
| 2. Good case odds 22.5%, middle 42.5%. The good case needs about half of the company's whole US market estimate | −11 |
| 3. Old tax losses ¥7.7B, not ¥6.0B, in the middle case | about +2 |
| 4. Selling cost ¥0.3B higher in the second half of FY2027 | about −1.5 |
| 5. Say that the 10% chance of losing half is likely too low, and set US sales beside the company's own market estimate | 0 |

Together they add about ¥5. **Change 2 alone would turn the word to Start buying. Change 1 alone would make Buy more firmer.**

**The one fact that would flip the word:** US sales for November 2026 to January 2027, due about 11 to 12 March 2027. At or under last quarter's $15.5M, I would say Start buying.
