# Check of the calibration study

**The past record stands. The size of the gap does not carry over to today.** I tried to break the $1.42 in both directions and got $1.43 after fixing every error I found. The models do look too low as a group. But 0.59 is the gap against ten start years in which small stocks rose 9% a year and the S&P 500 rose 13% a year. For a market that rises 5% to 7% a year I would use **$1.15, range $0.85 to $1.45**. Against the models' $0.83 that is a gap of **about 0.3, range 0 to 0.6**. It is likely that the models are too low. It is not possible to say by how much from this record alone.

**The cause is only partly right.** Year-five multiples are lower in the models, but "about half" overstates it. The models also assume faster sales growth than the record had. Do not raise the multiples by 1.8 times.

Check of 26 December 2026. Nothing in the study was changed. All links were opened that day.

## 1. Errors found

"Effect" is on the five-year average of +42.2%.

| Error | Recorded | Should be | Effect |
|---|---|---|---|
| **84 cases missing**, 39 companies, mostly 2012 to 2015 starts. Most file net income under a different tag ("available to common stockholders"), so the list never saw them. Among them Incyte, Exact Sciences, Anacor, ImmunoGen, Celldex, Rigel, Momenta, Tesaro, Mellanox | absent | average +64%, middle -17% | **+0.7 points** |
| JDSU 2015: [Lumentum spin-off](https://www.sec.gov/Archives/edgar/data/0001633978/000162828015007281/lumentumfy1510k.htm) missed, 1 share for 5 | -15% | +98% | under +0.1 |
| Colfax 2021: [ESAB spin-off](https://www.sec.gov/Archives/edgar/data/1877322/000119312522077739/d182383dex991.htm) missed, 1 share for 3 | -83% | -9% | under +0.1 |
| Theravance 2013 and 2014: [spin-off](https://www.sec.gov/Archives/edgar/data/0001583107/000104746914004658/a2220057zex-99_1.htm) missed, 1 share for 3.5 | -24%, -51% | +5%, -30% | under +0.1 |
| Ligand 2018 and 2021: [OmniAb spin-off](https://www.businesswire.com/news/home/20221101005642/en/Ligand-Distribution-of-OmniAb-Complete-and-Business-Combination-Closed) missed, 4.9 shares for 1 | -55%, +31% | -45%, +36% | about 0 |
| Xeris 2021: a [change of holding company](https://www.sec.gov/Archives/edgar/data/0001867096/000119312521292225/d184152d8k.htm) booked as a buyout | -44% | +29% | about 0 |
| Pozen 2013 and 2014: became [Aralez](https://www.sec.gov/Archives/edgar/data/0001660719/000155837016005753/arlz-20160331x10q.htm) share for share; frozen at the swap price, then Aralez failed | +42%, -19% | about -74%, -100% | under -0.1 |
| Vital Therapies 2019: price taken after a 1-for-40 reverse split. True value about $8M, so it should not be in the list | -90% | out | about 0 |
| Dead companies' prices come from days when trades failed to settle, not the exact month end. In 2,607 pairs, 27% are off by over 5% and 4% by over 15% | | | record 0.5 to 1 point too high |
| GTx 2014 (dropped after a wrong name match, about -93%) and Aquinox 2018 (dropped by the value rule) | absent | GTx is in the 84 | about 0 |

**All fixes and missing cases together: +43.0% (every case once: +31.4%; middle stock -22%).** The month-end price error would take back up to one point. Three years: +23.9%, from +23.6%.

The Pozen rows are rough: they use the Aralez price of April 2018 ($1.39, SEC price file) and assume zero for 2019, which I did not confirm.

## 2. The seven checks

| Check | Result |
|---|---|
| **1. Prices** | **Pass.** For every case priced from StockAnalysis (3,838 start and end points) I compared the price with the raw SEC price file. No split or reverse split was missed. The other big winners were compared with FMP or deal releases and are real: Immunomedics 2016 +34.1x against +34.0x recorded, MyoKardia 2016 +20.0x against +20.9x, Abiomed 2014 +10.0x against +11.9x. Those errors net to 0.1 to 0.2 points too high. Dead names in the random 60 and worst 30 were checked where FMP has them (about 30). None of the losers I checked was a hidden reverse split. |
| **2. Buyouts** | **Pass.** 36 of 40 were cash deals. The last price was within 1% to 2% of the deal price, apart from extra later payments. Examples: [Cynosure](https://investors.hologic.com/press-releases/press-release-details/2017/Hologic-Completes-Acquisition-of-Cynosure/default.aspx) $66, [Morphic](https://investor.lilly.com/node/51211) $57, [Kadmon](https://www.globenewswire.com/news-release/2021/11/09/2330525/0/en/Sanofi-completes-acquisition-of-Kadmon.html) $9.50. Three were paid in shares and one was a wind-up. |
| **3. Missing cases** | **One real gap** (the 84 above). I drew 40 names from the Nasdaq Biotechnology Index changes of [December 2013](https://mondovisione.com/media-and-resources/news/annual-changes-to-the-nasdaq-biotechnology-index-20131216/) and [December 2017](https://mondovisione.com/news/annual-changes-to-the-nasdaq-biotechnology-index-4-2017129). 29 were in. Seven were rightly out (five had a profit, two are foreign filers). One was truly missing (GTx). For three (Medpace, PetIQ, Santarus) I did not confirm the reason. The draw did not show the tag gap; a scan of all filers did. |
| **4. Tables** | **Pass.** My own code gives every line of table 1. My ranges with blocks of 1, 3 and 5 years: 1.14 to 1.77, 1.16 to 1.74, 1.21 to 1.68. The study says 1.18 to 1.71. But two start years that do not overlap give anything from 1.10 (2015 and 2020) to 1.79 (2012 and 2017). |
| **5. Comparison** | **Not like for like.** See section 3. |
| **6. Multiples** | **Numbers pass, reading does not.** See section 4. |
| **7. Buying-range chances** | **Sound as rough odds.** See section 5. |

**Two points on how table 1 is told.** The mean of years gives 175 cases in 2012 the same weight as 671 in 2021. Counting each case once gives $1.31, and the middle stock is then $0.66, not $0.77. The page gives the first number lower down, not in the headline, and does not give the second. The middle one of the ten yearly averages is $1.21.

## 3. What the record would be in a normal market

| Way to scale | Record against the index | Market +5% a year | +6% | +7% |
|---|---|---|---|---|
| Small-stock fund (IWM) | 0.92 (0.78 to 1.07) | 1.17 | 1.23 | 1.29 |
| S&P 500 fund (SPY) | 0.76 (0.61 to 0.92) | 0.97 | 1.02 | 1.07 |
| Straight line fitted to IWM, ten points | | 1.13 | | 1.27 |

- **My figure is $1.15.** It sits between the two indexes. The range of $0.85 to $1.45 covers both and the resampling error.
- **The record got weaker over time.** Against IWM it was 1.01 for starts in 2012 to 2016 and 0.83 for 2017 to 2021.
- **Pushing the figure up:** weighting the record to the types of the 57 lifts 0.92 to 0.99. That adds about 0.09.
- **Dividends are not the problem.** They add under half a point by the study's own count, which I did not redo.
- **Cannot be fixed:** the 57 were picked by hand and at least 16 trade outside the US. Good picking would raise the true figure. Picking stocks after a strong run could lower it. The record cannot tell which.
- With the big idea counted, the models say $0.91 and my gap is about 0.25.

## 4. Multiples

I rebuilt 40 random survivors from SEC company data and SEC prices.

| Middle of 40 | Study | Mine |
|---|---|---|
| Market value over last year's sales | 4.7 | 4.4 |
| Enterprise value over last year's sales | | 4.4 |
| Market value over next year's sales (36 cases) | | 4.7 |

For a single stock, enterprise value over sales is usually 5% below market value over sales, and next year's sales lower the multiple by about 9%. The study uses market value over last year's sales on both sides, so that part is fair. One case differs a lot: Intrexon 2017, 31 against 4.3, because the company later restated its sales.

**Why "half the multiple" is too strong:**

- **The best fifth was picked by return.** A high multiple helps cause a high return, so this group must show one (11.6). The fifth with the fastest sales growth had 6.2. The models' bull is 5.5.
- **Recent years are lower.** For loss-making companies the middle multiple was 10.8 in 2021 and 4.3, 3.9 and 3.4 in 2024, 2025 and 2026. The models' base is 3.1.
- **Growth offsets part of it.** The models' base has sales up 2.5 times against 2.0 in the record. Growth times multiple is 7.8 against 10.1: about 1.3 times, not 1.6. In the bull it is about 1.5 times, not 2.1.
- **Only survivors count.** 970 of 1,445 cases with sales have a year-five multiple. The rest were mostly bought, 32 went bankrupt, and some lack data.

**What it would take:** base and bull values have to rise about 1.4 times to reach $1.15, and about 1.75 times to reach $1.42. This is a group figure. It does not say which stock is too low.

## 5. Buying-range chances

| Stock | Fall needed | Study | Mine, every case once | Mine, mean of years | Lowest and highest year |
|---|---|---|---|---|---|
| ALLO | 1% | 95 to 99% | 97% | 96% | 80 to 100% |
| TWST | 44% | 60 to 71% | 71% | 65% | 38 to 87% |
| HYLN | 79% | 24 to 41% | 41% | 32% | 5 to 66% |

My lows from daily prices match in 2,599 of 2,601 cases. The top of each span leans on the 2021 and 2022 starts, which are a large share of the cases. Use the lower half of the span for deep falls. The span is also too narrow: the start year matters more than the method.

## 6. What stays unsure

- Ten overlapping start years are about two or three separate tests. No resampling fixes that.
- How the hand-picked list differs from a rule-made one.
- Some small spin-offs (Ironwood, Alkermes, BioTime, Sorrento) were seen but not priced. I expect no visible effect.
- Start prices for the 84 added cases come from the same SEC file or StockAnalysis, with splits joined by hand.
- FMP does not carry Loxo, Array, Pharmacyclics and InterMune. For these I have only the deal price, for example [Loxo](https://investor.lilly.com/node/40671) at $235.

Price sources: SEC [fails-to-deliver files](https://www.sec.gov/data-research/sec-markets-data/fails-deliver-data), [SEC company data](https://data.sec.gov/api/xbrl/companyfacts/CIK0000879169.json) (Incyte as the example), StockAnalysis charts such as [ESAB](https://stockanalysis.com/api/charts/s/esab/MAX/l), and FMP daily closes.
