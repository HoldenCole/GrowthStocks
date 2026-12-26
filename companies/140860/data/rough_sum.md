# Park Systems (140860): rough sum

26 December 2026. Price ₩162,800 (24 December close). Facts and links are in [research.md](research.md). The sum runs from `processed/rough_sum.py`. I wrote the inputs down before the first run and kept them. Afterwards I added checks only. **The odds, growth and margins are my judgment.**

## Answer

**Build a full model now, as a good supplier. It is not a frontier company that could grow ten times.** The price is inside the range today. After a bad February report it would still be inside, and after a good one it would be below. So there is no reason to wait.

| | |
|---|---|
| Fair value today | **₩201,000** |
| Start-buying range | **₩151,000 to ₩231,000** |
| Buy-more range (25% lower) | ₩113,000 to ₩173,000 |
| Price against fair value | 19% below |
| Word under the guide | **Start buying**, on this rough sum only |

The price is also inside the top of the buy-more range. I would not use that word on a rough sum.

**This word is not firm.** It rests on the guide's sales multiple. That gives about 32 times the next year's profit in 2031. If Park sold at its rivals' 22 times instead, fair value would be ₩138,000 and the range ₩103,000 to ₩159,000. The price would then be 3% above the top, and the word would be **Watch**. The full model must settle this first.

## Three linked cases to the end of 2031

| ₩B unless marked | Bad | Middle | Good |
|---|---|---|---|
| **Odds** | **35%** | **45%** | **20%** |
| Sales 2026 | 225 | 234 | 240 |
| Sales 2027 | 240 | 275 | 300 |
| Sales 2028 | 222 | 311 | 372 |
| Sales 2029 | 235 | 330 | 428 |
| Sales 2030 | 256 | 369 | 513 |
| **Sales 2031** | **269** | **417** | **626** |
| Growth a year, 2025 to 2031 | 5% | 13% | 20% |
| Growth in 2031 and 2032 | 5%, 4% | 13%, 12% | 22%, 18% |
| Gross margin 2031 | 65% | 66% | 68% |
| Operating margin 2031 | 10% | 22% | 28% |
| Operating profit 2031 | 27 | 92 | 175 |
| Sale multiple (guide's formula) | 3.17 | 6.00 | 8.13 |
| **Value of the business** | **852** | **2,503** | **5,088** |
| Net cash today | 28 | 28 | 28 |
| Cash made to 2031, after dividends | +55 | +191 | +293 |
| Land, new building, purchases, own shares | −69 | −129 | −129 |
| **Net cash 2031** | **15** | **91** | **192** |
| Money from new shares | +107 | 0 | 0 |
| June bond | −120, as debt | in shares | in shares |
| Shares, M | 8.38 | 7.71 | 7.71 |
| **Price in 2031** | **₩101,800** | **₩336,500** | **₩685,000** |
| Times today's price | 0.63 | 2.1 | 4.2 |
| **Value today at 10% a year** | **₩63,200** | **₩208,900** | **₩425,300** |

Weighted: 0.35 × 63.2 + 0.45 × 208.9 + 0.20 × 425.3 = **₩201,200**.

**The range:**
- **Bottom:** the same sum with multiples at 0.75 times, ₩150,800.
- **Top:** the lower of two. Multiples at 1.5 times give ₩299,700. The price that still returns 7% a year is ₩324,000 / 1.07⁵ = ₩231,000. The second is lower.

### What each case is

- **Bad.** China sales halve by 2028, through US rules or local tools, and the chip cycle turns. Park has hired ahead, so margin drops to 4% in 2028 and climbs back to 10%.
- **Middle.** Park keeps its lead. Sales grow a little faster than the industrial AFM market in 2027, slow in 2029, then grow 12% to 13%.
- **Good.** Chip makers use AFM for regular checks in bonding, masks and packaging. This is about half of the market QY Research sees for 2031, or a market larger than it sees.

### Where each number comes from

- **2026 sales.** Nine months gave ₩154.4B. The middle case ships 73% of the September backlog in Q4, or ₩80B. Past fourth quarters shipped 84% and 88%, but this year's quarters ran slower. Consensus is ₩240B.
- **2027 sales.** If Q4 orders are ₩55B, the year-end backlog is near ₩84B. Year-end backlogs were 0.30 of the next year's sales three times running. That gives ₩281B. I take ₩275B. Consensus is ₩288B.
- **2027 profit.** 19% of ₩275B is ₩52B. Brokers have about ₩64B. They have been too high for a year.
- **2028 and after.** SEMI sees equipment sales up 16% in 2028. I put in one weak year after that in every case.
- **Margins.** The best year was 26.2%, in 2022. The five-year average was 21.7%. The middle case takes 22%. The good case needs a record.
- **Sale multiple.** `fair_multiple.py` with each case's growth and margins, and 0.95 as the industry ratio from seven rivals. The bad case takes 0.8 times.
- **Cash made.** Tax 21%. Depreciation equals ordinary plant spending, 5% of sales each. Each extra won of sales ties up ₩0.45, because receivables and inventory are now 61% of sales. Dividends ₩3.5B a year.
- **Land and purchases.** ₩23.5B still owed for Uiwang, ₩40B of bond money for purchases, ₩5B for own shares. ₩60B for a Uiwang building in the middle and good cases is **my guess**. No cost is published. Sales from purchases are inside the growth rates.
- **June bond.** At a 2031 price above ₩267,747 it becomes 373,486 shares and no debt. Below that it is debt. With the interest that builds up I count ₩120B.
- **Shares.** Today 6.96M outstanding, plus 0.03M for options. The middle and good cases add 5% over five years. That is above Park's own record of about 0.2% a year. The bad case grows 1.2 times, as the guide asks. The new shares sell at 10% below the market path, or at the case's own worth if lower.
- **10% a year.** The guide's start for a profitable business of moderate risk.

### Why these odds

1. **Bad 35%.** Growth without purchases was 2% this year, forecasts missed five times, and China is about 30% of sales with new US rules on the way. But orders are up 31%, and Park grew through the 2019 and 2023 dips.
2. **Good 20%.** Of 4,372 past cases, 13% tripled in five years. Of ten earning chip-tool cases, four did, mostly in one artificial intelligence boom. The good case is 4.2 times. No source counts AFM tools per factory, so I stay well below 40%.
3. **Middle 45%.** The rest. It asks for growth at half of Park's ten-year pace.

**Bad case against the record.** The worst 35% of past earning companies at 4 to 8 times sales were worth 0.64 to 0.72 of the start after five years. Mine is 0.63, just below the row. Only a sourced fact may hold it lower, and the China share is one.

## What the next reports would do

| Event | Odds bad / middle / good | Fair value | Range | ₩162,800 is |
|---|---|---|---|---|
| Today | 35 / 45 / 20 | ₩201,000 | ₩151,000 to ₩231,000 | Inside |
| **Good Q4** (about 4 February): sales ₩85B or more, operating profit ₩25B or more, backlog ₩95B or more | 25 / 45 / 30 | **₩237,000** | ₩179,000 to ₩273,000 | Below, so cheaper |
| **Bad Q4:** sales under ₩70B, or backlog under ₩85B without strong sales | 50 / 38 / 12 | **₩162,000** | ₩121,000 to ₩186,000 | Inside, at fair value |
| **AFM put on the US control list,** and Korea follows | 55 / 35 / 10 | **₩150,000** | ₩112,000 to ₩173,000 | Inside, above fair value |

- The cases stay the same. Only the odds move.
- Park gives no yearly forecast, so the Q4 report and the annual report in March carry the news. The annual report gives the year-end backlog.
- The share price would move on the day too. A buyer may not get ₩162,800 after good news.

## What moves the answer

| Change | Fair value | Range | ₩162,800 is |
|---|---|---|---|
| As above | ₩201,000 | ₩151,000 to ₩231,000 | Inside |
| **Rivals' 22.3 times profit in place of the formula** | ₩138,000 | ₩103,000 to ₩159,000 | **3% above** |
| 28 times profit | ₩174,000 | ₩130,000 to ₩200,000 | Inside |
| 12% a year in place of 10% | ₩184,000 | ₩138,000 to ₩231,000 | Inside |
| Middle case sales 10% lower from 2028 | ₩192,000 | ₩143,000 to ₩220,000 | Inside |
| Middle case margin 18% | ₩194,000 | ₩145,000 to ₩222,000 | Inside |
| Bad case with no China sales at all: sales 200, margin 4%, price ₩57,900 | ₩192,000 | ₩143,000 to ₩220,000 | Inside |
| Odds 30 / 45 / 25 | ₩219,000 | ₩165,000 to ₩252,000 | Inside |

**Fair value equals today's price if the bad case has 53% odds.**

**The formula hardly notices a lower margin.** Cutting the middle margin from 22% to 18% takes off only 4%, although profit falls by a fifth. That is a weakness of a sales multiple, and one more reason to test profit in the full model.

**Against the quick sum** in `screen/frontier/improving.csv`: that had fair value ₩231,000 and ₩177,000 to ₩265,000. Mine is 13% lower. I give the good case 20% in place of 25%, and expect ₩417B in place of ₩420B in the middle. I also count more shares in the bad case.

## Can it be many times larger?

- **Five years:** 4 times, at 20% odds.
- **Ten years, good case only:** sales of about ₩1,160B in 2036 and a price near ₩1,065,000, or 6.5 times. This assumes 12% growth a year after 2032 and a 30% margin.
- **Ten times by 2036** needs about ₩1,860B of sales, or $1.4B. QY Research's growth rate, carried on, gives a whole AFM market of $1.6B then. Park would need 85% of it, or success in other tools.

## What to do and when

1. **Now:** build the full model. Settle the multiple first: sales or profit.
2. **About 4 February 2027:** put in Q4 sales, orders and backlog. Good is a backlog at or above ₩95B after shipments of ₩85B.
3. **When the export act is signed:** read the control list, due 90 days later, for AFM and for service at Chinese factories.
4. **Drop it if** orders fall below sales for two more quarters while costs keep rising, or if AFM is listed and China sales halve.
