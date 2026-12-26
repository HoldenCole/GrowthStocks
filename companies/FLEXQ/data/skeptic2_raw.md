# FlexQube: second reader's own valuation

26 December 2026. Price SEK 31.70, close of 23 December. Money is in Swedish kronor (SEK), million unless stated. I did not open the other model, memo, scripts, results or rough sum, and I saw no value per share for FlexQube from them. A folder listing showed me file names only. I left `inputs_first.csv` closed because it looked like the other model's inputs. I read `industry_peers.csv` after choosing my multiples but before writing them to file; it changed none of them. No input changed after the first model run.

## Answer

**I would not buy at SEK 31.70 today. I would wait for the full order.** By the guide's rule the word is "Start buying", but only just: the price is in the upper part of the range, and multiples 10% lower turn the word to "Watch". My confidence is low.

| Case | Odds | What happens | Sales 2031 | Price 2031 | Worth today |
|---|---|---|---|---|---|
| Bear | 50% | The large customer leaves, with or without one more full order | 155 | 7 | **4** |
| Base | 30% | It keeps buying about USD 20M a year; the rest grows 8% a year | 467 | 51 | **29** |
| Bull | 20% | It buys USD 45M a year by 2031, and other robot buyers arrive | 979 | 147 | **84** |
| **Weighted** | | | | **48.5** | **27.5** |

| | Low | Middle | Top | Buy more below |
|---|---|---|---|---|
| **Start buying, now** | 21.6 | 27.5 | 34.6 | 25.9 |
| After the full order is signed (money of 31 March 2027) | 28.8 | 36.6 | 45.5 | 34.1 |
| No order by summer (money of 30 June 2027) | 6.7 | 8.6 | 10.6 | 8.0 |

- The weighted 2031 price gives 8.9% a year from SEK 31.70, against the 12% I ask for.
- About half of the odds end in a loss of more than three quarters.
- **At most 0.5% of a portfolio now, if someone insists. Up to 1.5% after the order, at SEK 37 or less.** The middle trading day is only SEK 0.5M to 0.6M ([trading table](processed/trading.csv)).
- **One fact that would change my mind:** a signed order for most of the remaining USD 26M, with a down payment and a price that keeps materials near 53% of sales.

## 1. Facts checked at the source

Opened 26 December 2026.

| Fact | Finding | Source |
|---|---|---|
| Eight quarters of sales, SEK M, Q4 2024 to Q3 2026 | 44.4, 29.4, 22.3, 17.4, 36.1, 55.9, 54.6, 205.8 | [Q3 2026, p. 20](https://storage.mfn.se/8a5e1204-7a3c-4f1e-9c72-ee140aba77ba/q3-2026-report-eng.pdf) |
| Operating result | -2.3, -6.2, -10.7, -10.6, -2.5, 1.0, -11.6, 52.6 | same |
| Orders | 26.6, 21.5, 27.7, 40.1, 54.1, 158.8, 135.4, 73.2 | same, p. 21 |
| Operating cash flow | 4.6, -3.3, -1.2, -6.3, -12.2, 10.2, -2.2, 9.1 | same, p. 20 |
| Cash, 30 September 2026 | 47.1, plus 10.0 pledged for the overdraft | same, p. 16 |
| Debt | Overdraft 30.0 (limit [30.0 at 30 June](https://storage.mfn.se/446ab9f5-8198-402e-8f4a-b0fc23d76d4a/q2-2026-report-eng.pdf), so full), loans 12.6, other long-term 2.1 | same, p. 17 |
| Shares | 17,220,360, plus 288,000 warrants at 15.59, 23.62 and 38.70 | same, p. 13 and 14 |
| Past share sales | 57.00 (2018), 70.00 (2021), 16.30 (2023), 10.22 (October 2025) | [2018](https://mb.cision.com/Main/14828/2685691/954168.pdf), [2021](https://mb.cision.com/Main/14828/3889187/2477391.pdf), [2023](https://mb.cision.com/Main/14828/3842611/2320576.pdf), [2025](https://storage.mfn.se/21f9d3d4-914f-46be-b48e-49fe8027f826/flexqube-completes-a-directed-share-issue-of-approximately-sek-40-million.pdf) |
| Signed for the next phase | USD 4M of about 30M. The rest "could be confirmed during the first quarter of 2027, subject to the outcome of commercial negotiations" | [12 December 2026](https://storage.mfn.se/e6b999ac-b353-49b0-be45-072ce512d9da/flexqube-receives-orders-worth-4-musd-ahead-of-next-project-phase-with-a-potential-value-of-approximately-30-musd.pdf) |
| Other orders reaching into 2027 | USD 1.2M of tugger trains and part of USD 0.9M of aircraft-engine carts | [June 25](https://storage.mfn.se/9c6fe184-7818-406c-9413-df7797697267/flexqube-receives-follow-up-order-worth-1-2-musd-from-automotive-company-in-the-usa.pdf), [June 8](https://storage.mfn.se/f11e2a73-59b9-4396-9292-a0b57ad6d435/flexqube-receives-order-of-approximately-usd-0-9-million.pdf) |
| News since 15 December | None | [News list](https://mfn.se/all/a/flexqube) |
| SEK per USD | 10.508 on 24 December 2026 | [ECB](https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml) |

I opened all 27 order notices in `orders.csv`. Amounts and dates agree.

### Errors and gaps in research.md

1. **"The customer paid ahead, and that money is now spent" is not what the report says.** The company wrote in June that receivables rose "primarily from customer advances invoiced but not recognized as revenue" ([Q2 2026, p. 12](https://storage.mfn.se/446ab9f5-8198-402e-8f4a-b0fc23d76d4a/q2-2026-report-eng.pdf)). So a good part of the 116M of advances was billed, not paid. How much: MISSING. The dossier makes cash look more used up than it was.
2. **The count of one-customer suppliers leaves out two that went well.** Plug Power signed with Amazon in [April 2017](https://www.sec.gov/Archives/edgar/data/0001093691/000110465917021540/a17-10323_18k.htm): sales went from USD 103M in 2017 to 701M in 2022 ([SEC data](https://data.sec.gov/api/xbrl/companyfacts/CIK0001093691.json)). Kornit Digital signed in January 2017 ([2017 report](https://www.sec.gov/Archives/edgar/data/0001625791/000121390018003203/f20f2017_kornitdigital.htm)): sales went from USD 114M to 272M ([SEC data](https://data.sec.gov/api/xbrl/companyfacts/CIK0001625791.json)). Amazon was 13% of Kornit's sales in 2017 and about [30% in 2024](https://www.sec.gov/Archives/edgar/data/1625791/000101376225003018/ea0234152-20f_kornit.htm) (the 2024 share is from a search extract). The dossier's "four of six" is too harsh.
3. **It leaves out the company's own size for the customer.** The Q2 report says solutions verified so far could bring "several hundred million Swedish kronor" over the coming years, more with a wider rollout. It adds that the third project has greater long-term potential than the tugger trains.
4. **A quarter is misplaced.** The USD 455,000 order of 2 January 2026 counts in the [fourth quarter of 2025](https://storage.mfn.se/7ab9a86c-769d-4c65-9d20-d99eafd8a2e7/flexqube-receives-follow-up-order-worth-455-000-from-u-s-customer.pdf), by the company's own words. The table puts it in the first quarter of 2026. That moves about 4M between the customer and others in both quarters. The twelve-month sum is unchanged.
5. **Orders missing from the list:** [EUR 475,000 of carts in England](https://mfn.se/a/flexqube/flexqube-receives-order-worth-approximately-eur-475-000-in-england) (1 April 2026) and a [SEK 1.1M to 2M robot pilot for a European retailer in Poland](https://mfn.se/a/flexqube/flexqube-receives-pilot-order-for-amr-system-from-leading-european-retail-company) (3 December 2025). The company calls the pilot successful. It is the best sign so far of a second robot buyer.
6. Warrants are 1.7% of shares by my sum. The report prints 1.6%.

Everything else I tested held: backlog of about 109M (roll-forward), USD 19.5M for the first phase, half of the plan at two sites, break-even near 40M a quarter in 2025.

## 2. Odds, from counts

**Does the full order come by summer 2027? 70%.** This customer's own record, as told by the company:

| Said | Came |
|---|---|
| Aug 2025: USD 6M or more in early 2026 | 19.5M by April 2026. Met |
| Sep 2025: about 1.5M in the first half of 2026 | 0.9M in June 2026. Partly |
| Oct 2025: 1.6M in the final stage | Signed the next day. Met |
| Feb 2026: SEK 150M after a 9M order for long-lead parts | Signed in March and April. Met |
| Mar 2026: about 4M more within weeks | 3.9M on 3 April. Met |
| May 2026: 5.5M in the autumn after a 1M order for long-lead parts | About 2.5M in all so far. Behind |

Four of six came as said, or 63% to 67%. I add a little because the customer has run the system and returned.

**Does the customer stay? About even.** Two counts:

| Count | Lost or shrunk | 1 to 2 times | Over 2 times |
|---|---|---|---|
| [57 makers of goods](processed/sales_jump_count.csv) five years after a sales jump | 34 (19 of them with no data) | 10 | 13 |
| 7 suppliers with one giant customer: Balyo, Gaussin, Gilimex, Applied Optoelectronics; Plug, Kornit, Symbotic | 4 | 0 | 3 |
| Together, with 4 of the "no data" names moved to the middle | 34 of 64 (53%) | 14 (22%) | 16 (25%) |

- At least one of the "no data" names was bought at a high price: Fusion-io, [about USD 1.1B](https://www.sec.gov/Archives/edgar/data/0001000180/000100018015000013/sndk201410-k.htm). I moved four as a guess; I confirmed only that one.
- I use **50 / 30 / 20**. The bull is a little under the count because FlexQube already lost one jump (2022) and is smaller than most.
- **If signed: 35% bear, 38% base, 27% bull. If not signed: 85%, 12%, 3%.** The first set follows from the 70% and the 50/30/20. The second is my judgment.
- The other way round: the exact count (53/22/25) gives about the same value, because a smaller base and a larger bull cancel.

## 3. The 2031 multiple, set before the model ran

Enterprise value over sales, from StockAnalysis statistics pages, 26 December 2026.

| Company | EV / sales | Operating margin | EV / operating profit |
|---|---|---|---|
| [Kalmar](https://stockanalysis.com/quote/hel/KALMAR/statistics/) | 1.26 | 11.9% | 10.5 |
| [Columbus McKinnon](https://stockanalysis.com/stocks/cmco/statistics/) | 1.65 | 10.0% | 16.6 |
| [Konecranes](https://stockanalysis.com/quote/hel/KCR/statistics/) | 1.74 | 12.8% | 13.7 |
| [Firefly](https://stockanalysis.com/quote/sto/FIRE/statistics/) (Sweden, small) | 1.75 | 13.1% | 13.4 |
| [Daifuku](https://stockanalysis.com/quote/tyo/6383/statistics/) | 2.10 | 14.9% | 14.1 |
| [Interroll](https://stockanalysis.com/quote/swx/INRN/statistics/) | 2.30 | 13.3% | 17.3 |
| [Absolent](https://stockanalysis.com/quote/sto/ABSO/statistics/) (Sweden, small) | 2.34 | 11.3% | 20.7 |

- **Base 1.7 times sales** (about 15 times operating profit). It is the middle of the seven. I took nothing off for one customer, because the bear carries that.
- **Bull 2.7 times** (about 18 times operating profit). That is above the peers' middle, for faster growth.
- **Bear 0.8 times.** FlexQube itself sold at 0.83 to 1.02 times sales at the four quarter ends before this customer, while losing money (my sum from [prices](https://stockanalysis.com/quote/sto/FLEXQ/history/) and the reports).
- Look-alikes that lose money or earn little are lower: [Jungheinrich](https://stockanalysis.com/quote/etr/JUN3/statistics/) 0.85, [KION](https://stockanalysis.com/quote/etr/KGX/statistics/) 1.00, [Geekplus](https://stockanalysis.com/quote/hkg/2590/statistics/) 1.55. Robot leaders are higher: [Symbotic](https://stockanalysis.com/stocks/sym/statistics/) 6.6, [AutoStore](https://stockanalysis.com/quote/osl/AUTO/statistics/) 8.6.

| All three multiples times | Worth today | Start buying | Word at 31.70 |
|---|---|---|---|
| 0.50 | 15.7 | 12.7 to 19.7 | Too dear; Watch only for the dated order |
| 0.75 | 21.6 | 17.2 to 27.2 | Watch |
| 0.90 | 25.2 | 19.8 to 31.6 | Watch, by SEK 0.10 |
| **1.00** | **27.5** | **21.6 to 34.6** | **Start buying** |
| 1.25 | 33.5 | 26.1 to 42.0 | Start buying |
| 1.50 | 39.4 | 30.5 to 49.5 | Buy more |
| Guide's formula: 0.87 / 2.50 / 3.09 | 33.1 | 25.8 to 41.5 | Start buying |

The formula with the project's own peers (ratio 0.64) pays more than today's like companies do. Large American names shaped it. A plain cash-flow sum gives the base case only about 460M at the end of 2031, against 794M from the multiple. So my base multiple is not harsh.

## 4. The model

- **Large customer:** equipment and service in dollars at 10.508. **Everyone else:** about 125M in 2026, from the dossier's order roll-forward, which I could not improve.
- **Costs.** Materials 55% of equipment, 48% of other sales, 35% of service. Outside costs: my fit on eleven quarters gives 6.7M a quarter plus 11.4% of sales. Staff starts from 16.5M a quarter.
- **Fourth quarter 2026:** sales 70M, operating result -1M (my estimate). Year 2026 sales about 386M.
- **Money:** working capital 27% to 30% of sales ([27% to 37% in the last two years](https://storage.mfn.se/8a5e1204-7a3c-4f1e-9c72-ee140aba77ba/q3-2026-report-eng.pdf), except when advances were high). In base and bull the board sells 10% new shares in 2027 at a 10% discount. In the bear the bank ends the overdraft in 2028.
- **Tax:** 21% after 140M of old losses, my estimate of what is left.
- **Discount rate 12%.** The guide starts at 10% and goes up for earlier-stage companies. At 10%, 11% and 14% the worth is 30.1, 28.8 and 25.2.
- **Shares grow 1.14 times in base and bull,** under the guide's 1.2. Topping that up at the case's own worth would not change value. FlexQube's own five-year record is 2.3 times, so this is kind.

```
bearA
  2027 equip  231 serv  32 other  129 sales  391 goods 51% op  40.8 (10.4%) cash   64 debt  42 shares 17.4
  2028 equip   42 serv  21 other  133 sales  196 goods 48% op  -7.8 (-4.0%) cash   82 debt   9 shares 17.5
  2029 equip   16 serv  11 other  137 sales  163 goods 48% op -13.6 (-8.4%) cash   76 debt   6 shares 17.6
  2030 equip   11 serv   5 other  141 sales  156 goods 48% op -17.5 (-11.2%) cash   57 debt   3 shares 17.8
  2031 equip   11 serv   5 other  145 sales  161 goods 48% op -16.8 (-10.5%) cash   36 debt   0 shares 17.9
  EV 129 = 0.80x sales, 0.0x op; price 2031 9.2; raised in need 0
  today 5.2
bearB
  2027 equip   58 serv  21 other  129 sales  208 goods 49% op -14.0 (-6.8%) cash   68 debt  42 shares 17.4
  2028 equip    5 serv  11 other  133 sales  148 goods 47% op -17.8 (-12.0%) cash   36 debt   9 shares 17.5
  2029 equip    0 serv   5 other  137 sales  142 goods 48% op -20.7 (-14.6%) cash   30 debt   6 shares 18.7
  2030 equip    0 serv   5 other  141 sales  146 goods 48% op -20.1 (-13.7%) cash   30 debt   3 shares 21.3
  2031 equip    0 serv   5 other  145 sales  150 goods 48% op -20.4 (-13.6%) cash   30 debt   0 shares 26.1
  EV 120 = 0.80x sales, 0.0x op; price 2031 5.7; raised in need 64
  today 3.3
base
  2027 equip  231 serv  42 other  135 sales  408 goods 51% op  49.0 (12.0%) cash  125 debt  42 shares 19.1
  2028 equip  210 serv  53 other  146 sales  408 goods 50% op  47.0 (11.5%) cash  164 debt  39 shares 19.2
  2029 equip  179 serv  58 other  157 sales  394 goods 49% op  37.4 ( 9.5%) cash  197 debt  36 shares 19.4
  2030 equip  200 serv  65 other  170 sales  435 goods 49% op  47.0 (10.8%) cash  221 debt  33 shares 19.5
  2031 equip  210 serv  74 other  184 sales  467 goods 49% op  53.6 (11.5%) cash  246 debt  30 shares 19.6
  EV 795 = 1.70x sales, 14.8x op; price 2031 51.1; raised in need 0
  today 29.0
bull
  2027 equip  273 serv  42 other  140 sales  455 goods 51% op  62.2 (13.7%) cash  124 debt  42 shares 19.1
  2028 equip  336 serv  63 other  180 sales  579 goods 51% op  86.9 (15.0%) cash  163 debt  39 shares 19.2
  2029 equip  399 serv  84 other  240 sales  723 goods 50% op 114.7 (15.9%) cash  200 debt  36 shares 19.4
  2030 equip  441 serv 105 other  310 sales  856 goods 50% op 131.5 (15.4%) cash  251 debt  33 shares 19.5
  2031 equip  473 serv 126 other  380 sales  979 goods 50% op 144.7 (14.8%) cash  315 debt  30 shares 19.6
  EV 2643 = 2.70x sales, 18.3x op; price 2031 147.4; raised in need 0
  today 83.6
signed odds [0.35, 0.377, 0.273] bear mix A 0.49 bear today 4.2 2031 7.4
WEIGHTED today 27.5, 2031 48.5, return at 31.70 8.9% a year
zone now    low 21.6 mid 27.5 top 34.6 (1.5x 39.4, 7% test 34.6) | buy more 16.2 to 25.9
zone signed (31 Mar 2027) low 28.8 mid 36.6 top 45.5 (1.5x 52.3, 7% test 45.5) | buy more 21.6 to 34.1
```

Bear A is "signed, then leaves". Bear B is "never signs". Each is about half of the bear. The base takes USD 98M of equipment from this customer in five years, about SEK 1 billion. The company's own words were "several hundred million" for what is verified. So the base already needs a wider rollout.

## 5. Tests

| Change | Worth today | Start buying | Word at 31.70 |
|---|---|---|---|
| My numbers | 27.5 | 21.6 to 34.6 | Start buying |
| Customer buys 25% less | 24.2 | 19.0 to 30.5 | Watch |
| Dollar 10% weaker | 24.0 | 18.6 to 30.2 | Watch |
| No service income | 24.2 | 19.1 to 30.4 | Watch |
| 20% new shares in 2027 at SEK 20, on top | 25.1 | 20.0 to 31.5 | Watch |
| Equipment 10 points dearer to make, or price cut | 25.6 | 19.7 to 32.2 | Start buying |
| Bull a quarter smaller | 23.6 | 18.5 to 29.7 | Watch |
| Stronger bull: about 5 times 2026 sales in 2031, worth 151 today | 41.1 | 31.9 to 51.6 | Buy more |

**The five inputs that matter most**

| Input | If wrong | Worth today |
|---|---|---|
| Full order signed by summer (70%) | 50% / 90% | 22.2 / 32.9 |
| Customer leaves after signing (35%) | 55% / 25% | 21.0 / 30.8 |
| 2031 multiples | 0.75 / 1.25 times mine | 21.6 / 33.5 |
| Size of the bull | A quarter smaller / twice as large | 23.6 / 41.1 |
| Dollar | 10% weaker / stronger | 24.0 / 31.0 |

## 6. What the price assumes, and whether to wait

- **For 7% a year, SEK 31.70 needs bear odds of about 55%. For 12% it needs about 41%.** I have 50%. So the price is not silly; it leaves little for the risk.
- In my numbers the share is worth 35.6 today if the order comes and 8.8 if it does not. Weighted, that is below the price.
- **The jump may already have come.** The one like case: on 26 February 2026 a small parts order with a large one in talks moved the price from 11.70 to 15.50. When the large order was signed on 19 March, the price rose only 4% that day, from 19.40 to 20.20. This time the parts order moved it from 22.60 to 31.20 ([prices](https://stockanalysis.com/quote/sto/FLEXQ/history/)).
- **But waiting had a cost then.** From 26 February to 19 March the price rose 30%, and in the next 20 trading days another 25%. The same wait now could mean paying about 40.
- **I would still wait.** After signing I would accept up to 45.5 by the rule, and like it at 37 or less. Buying now risks about 70% against the summer middle if no order comes, for a gain of about 15% to the signed middle. Above about 45 I would let it go.
- The fourth-quarter report on 10 February 2027 is a second test. Cash should rise as the 119M of customer bills is paid.

## 7. Errors in both directions

**Where I may be too harsh:** the price after signing could keep climbing, as in spring 2026. A second robot buyer (Poland, or the car supplier with over 250 plants) is only in the bull. A buyout is in no case. The bear loses 17M to 20M a year to the end, though management would cut or sell.

**Where I may be too kind:** the weighted 2031 price is 1.5 times today's, above the study's long-run average of [1.15 to 1.42](../../../screen/frontier/calibration.md). No full year since 2021 has shown an operating profit, yet the base earns 10% to 12% every year. The base sale multiple is well above its cash-flow sum. Share growth is under the company's record.

## 8. Not checked, or MISSING

- Name of the customer. FlexQube named Amazon as a buyer in [2021](https://mb.cision.com/Main/14828/3372456/1435680.pdf) and [2022](https://mb.cision.com/Main/14828/3594957/1599835.pdf), but not in 2025 or 2026.
- Contract terms: minimums, prices, right to cancel, down payment. MISSING.
- Margin on robots alone, robots delivered, backlog at 30 September. MISSING.
- How much of the bills has been sold for early payment. MISSING. The 4.0M of interest in the quarter shows it is not small.
- Overdraft end date. MISSING.
- Sales to everyone else come from estimates, not a reported split.
- I did not recheck the audited yearly figures line by line, the tariff section, the deals table or Symbotic's customer share.
- Most of the 19 companies with "no data left": I did not look up how each ended.

Scripts: `/tmp/claude-0/s/003028839919/scratchpad/flexq_second/scripts/` (`decisions.txt`, `model.py`, `more.py`, `peers.py`, `own_hist.py`, `count.py`, `reg.py`).
