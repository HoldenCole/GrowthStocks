# Ambiq Micro (AMBQ): research dossier

As of 2026-12-24. Price is the 2026-12-23 close ($48.87). Fiscal year is the calendar year. USD.
Labels: **R** reported, **G** company guidance or claim, **C** analyst consensus, **I** my inference. Links marked *secondary* are press, teardown sites or data vendors. The Q3 2026 call was read as a third-party copy with gaps in the Q&A; earlier calls are the company's own transcripts. Numbers a model needs are in `processed/facts.csv`.

## Ten facts that matter most for valuation

1. **Growth is now driven by units and price together.** Q3 2026 sales were $38.14M, up 110% (R). Q4 guidance is $43.5-44.5M (G). Fiscal 2026 should be about $140M against $72.5M in 2025. ([Q3 release](https://www.sec.gov/Archives/edgar/data/0001500412/000119312526454445/ambq-ex99_1.htm))
2. **Price per chip rose by about half in 2025.** Units fell from "more than 42 million" to "more than 26 million" while sales fell only 5%. That implies about $1.81 a chip in 2024 and $2.79 in 2025 (I, ceilings because units are floors). The company gives no price and no quarterly units. ([IPO prospectus](https://www.sec.gov/Archives/edgar/data/1500412/000119312525169401/d377490d424b4.htm), [January 2026 prospectus](https://www.sec.gov/Archives/edgar/data/1500412/000119312526021460/d62272d424b4.htm))
3. **Garmin sales fell about 17% in Q3 2026 while the total doubled** (I, from the 10-Q percentages). Garmin went from about $7.4M to $6.2M. A new fourth customer supplied $6.1M. ([Q3 10-Q, concentration note](https://www.sec.gov/Archives/edgar/data/1500412/000119312526455152/R9.htm))
4. **Yet Garmin is moving its main watch processor to Ambiq.** A teardown found an Apollo510 running the whole Fenix 9 Pro, replacing an NXP chip. Ambiq used to supply only the small sensor chip. ([Garmin News, secondary](https://www.garminnews.com/garmin-fenix-9-pro-teardown-reveals-new-ambiq-apollo510-chip-618mah-battery-and-more/), [chip table, secondary](https://garminrumors.com/teardowns/chips/))
5. **China is not being exited.** It fell from 66% of sales in 2023 to 6% in Q1 2025, then climbed to about 14% in the first half of 2026 and 17.3% in Q3 (R). The low-margin Huawei business has gone; its export licence expired on 31 March 2026. ([Q3 10-Q](https://www.boardroomalpha.com/sec/ambq-10-q-2026-11-10-0001193125-26-455152), [June 2026 prospectus](https://www.sec.gov/Archives/edgar/data/1500412/000119312526281376/d152097d424b4.htm))
6. **Break-even needs about $60M a quarter on standard accounting (I),** against $38M in Q3. On the company's own measure it needs about $47M. That measure adds back depreciation and amortisation as well as stock pay. ([Q3 release](https://www.sec.gov/Archives/edgar/data/0001500412/000119312526454445/ambq-ex99_1.htm))
7. **Three close rivals were bought or agreed to be bought in 2026.** Analog Devices paid $1.35B for Alif, Texas Instruments agreed about $7.5B for Silicon Labs (9.6 times 2025 sales, I), and onsemi agreed about $5.7B for Synaptics (4.8 times trailing sales, I). ([Alif, secondary](https://india.entrepreneur.com/business-news/analog-devices-completes-acquisition-of-alif-semiconductor), [TI filing](https://www.sec.gov/Archives/edgar/data/97476/000119312526036729/d100130d425.htm), [onsemi](https://www.onsemi.com/company/newsroom/news-and-insights/onsemi-and-synaptics-announce-revised-merger-agreement))
8. **Net cash is $363.5M, about 30% of the basic market value.** There is no debt, convertible or warrant. Treasury-method shares are about 27.6M (I), not the 28.9M in the screen file. ([Q3 release](https://www.sec.gov/Archives/edgar/data/0001500412/000119312526454445/ambq-ex99_1.htm), [equity note](https://www.sec.gov/Archives/edgar/data/1500412/000119312526455152/R40.htm))
9. **The next product line earns little before 2028.** Atomiq110 (12nm, with a neural processor) samples in Q1 2027. The June 2026 prospectus expects sales to begin in 2028. ([June 2026 prospectus](https://www.sec.gov/Archives/edgar/data/1500412/000119312526281376/d152097d424b4.htm), [Q3 call, secondary](https://www.earningswhispers.com/transcript/AMBQ/Q32026))
10. **Wearables alone may be too small for a very large outcome.** Watches, bands and rings total about 205M units a year (C). Every one of them at $2.79 a chip would be about $570M a year (I), and Apple, Samsung, Huawei and Xiaomi use some in-house chips. ([forecast by type, secondary](https://sahha.ai/blog/wearable-market-splitting-in-two-2026/), [January 2026 prospectus](https://www.sec.gov/Archives/edgar/data/1500412/000119312526021460/d62272d424b4.htm))

## MISSING

| Item | What was tried |
|---|---|
| Units and price per chip by quarter | Every 10-Q, five call transcripts, two decks, three prospectuses. Only annual unit floors and "units are the primary driver" |
| Sales by chip generation (Apollo3, 4, 5) | Same. Management declined to give the split; only growth rates for Q2 2026 |
| Share of sales from chips running AI | Only a share of units is given (over 40% in 2024, over 80% in 2025) |
| Name of the fourth 10% customer (16% of Q3) | 10-Q, calls, search. Oura uses an Apollo3 chip but the link to this customer is not established. The parts of Oura's S-1/A that could be read name no chip maker |
| Fiscal 2022 sales | Omitted from both draft registration statements |
| Whether Google was 36% and Garmin 29% of 2025, or the reverse | 10-K uses letters. See section G |
| Smart-glasses sales | No filing or call names a glasses customer or gives a figure |
| Independent power tests of Apollo4 Plus, Apollo510 or Atomiq against rivals | EEMBC tables load by script and could not be read; MLPerf Tiny results on GitHub not reachable; two academic papers cover older chips only |
| Alif revenue at the sale | ADI filing and press: not disclosed |
| Distributor prices for Apollo chips | DigiKey refused access. Seen only in a search summary |
| TechInsights' full Whoop 5.0 parts cost | Paywalled; Globalspec copy returned 403. $2.67 seen only in a search summary |
| Reason for BofA's December target cut | FMP news, two searches |
| Whether the broad "phase two" chip tariff was imposed after July 2026 | White House text and two searches; nothing dated after February 2026 |
| Official Q3 2026 transcript | Company site, search. Third-party copy only |
| Quarterly consensus | Denied on the FMP plan |
| Royalty and wafer cost per chip; TSMC contract terms | Filings say there is no long-term agreement |

## A. Segments and financial history

One reportable segment. No product split.

| $M | Sales | Gross profit | Gross margin | R&D | SG&A | Net loss |
|---|---|---|---|---|---|---|
| 2020 | 50.97 | 21.57 | 42.3% | 27.8 | 14.0 | -25.2 |
| 2021 | 91.01 | 30.77 | 33.8% | 36.1 | 19.1 | -25.3 |
| 2022 | MISSING | | | | | |
| 2023 | 65.54 | 19.44 | 29.7% | 44.0 | 26.7 | -50.3 |
| 2024 | 76.07 | 24.29 | 31.9% | 37.2 | 27.7 | -39.7 |
| 2025 | 72.51 | 32.10 | 44.3% | 38.5 | 33.2 | -36.5 |

Sources (R): [2022 draft](https://www.sec.gov/Archives/edgar/data/1500412/000095012322012507/filename1.htm), [2025 draft](https://www.sec.gov/Archives/edgar/data/1500412/000095012325001897/filename1.htm), [10-K](https://www.sec.gov/Archives/edgar/data/1500412/000119312526094004/ambq-20251231.htm), [XBRL](https://data.sec.gov/api/xbrl/companyfacts/CIK0001500412.json).

| $M | Sales | Growth | Gross margin | Non-GAAP margin | R&D | SG&A | Operating loss |
|---|---|---|---|---|---|---|---|
| Q1 24 | 15.21 | | 41.0% | | | | |
| Q2 24 | 20.25 | | 31.7% | | 9.39 | 7.98 | -10.96 |
| Q3 24 | 20.27 | | 32.6% | 34.4% | 9.57 | 7.12 | -10.09 |
| Q4 24 | 20.34 | | 24.8% | 26.4% | 8.77 | 6.65 | -10.37 (I) |
| Q1 25 | 15.73 | 3% | 53.3% | 47.1% | 8.69 | 8.44 | -8.74 |
| Q2 25 | 17.87 | -12% | 40.1% | 42.7% | 8.90 | 7.07 | -8.80 |
| Q3 25 | 18.17 | -10% | 42.3% | 44.8% | 8.89 | 8.83 | -10.04 |
| Q4 25 | 20.74 | 2% | 42.7% | 45.5% | 12.01 | 8.81 | -11.96 |
| Q1 26 | 25.06 | 59% | 43.5% | 46.2% | 12.83 | 9.75 | -11.69 |
| Q2 26 | 33.90 | 90% | 45.0% | 47.2% | 14.14 | 9.86 | -8.73 |
| Q3 26 | 38.14 | 110% | 46.7% | 48.7% | 16.30 | 11.55 | -10.03 |

Sources (R): [Q3 release](https://www.sec.gov/Archives/edgar/data/0001500412/000119312526454445/ambq-ex99_1.htm), [XBRL](https://data.sec.gov/api/xbrl/companyfacts/CIK0001500412.json), [Q4 2025 deck](https://s206.q4cdn.com/849744944/files/doc_financials/2025/q4/Ambiq-Q4-2025-Earnings-Presentation_030526.pdf), [Q2 2026 deck](https://s206.q4cdn.com/849744944/files/doc_financials/2026/q2/Ambiq-Q2-2026-Earnings-Presentation-vF.pdf).

- **Data trap.** Q1 2025 margin includes a $1.6M non-cash gain on mask sets received free. Without it the margin was about 43% (I). ([Q1 2026 10-Q](https://www.sec.gov/Archives/edgar/data/1500412/000119312526219341/ambq-20260331.htm))
- **Sales history is lumpy.** Sales fell 28% between 2021 and 2023, then stayed between $66M and $76M through 2025. The present rise is six quarters old.

## B. Drivers: units, price, products, end markets

### Units and price

| | Units | Share running AI | Sales, $M | Sales per unit (I) |
|---|---|---|---|---|
| 2024 | over 42M | over 40% | 76.07 | about $1.81 |
| 2025 | over 26M | over 80% | 72.51 | about $2.79 |

Sources: [IPO prospectus](https://www.sec.gov/Archives/edgar/data/1500412/000119312525169401/d377490d424b4.htm), [January 2026 prospectus](https://www.sec.gov/Archives/edgar/data/1500412/000119312526021460/d62272d424b4.htm). Units are floors, so the per-unit figures are slightly too high.

- Total shipped: over 188M by October 2022, over 260M by February 2025, over 270M by July 2025, over 290M by January 2026, over 300M by June 2026 (R). ([2022 draft](https://www.sec.gov/Archives/edgar/data/1500412/000095012322012507/filename1.htm), [2025 draft](https://www.sec.gov/Archives/edgar/data/1500412/000095012325001897/filename1.htm), [IPO prospectus](https://www.sec.gov/Archives/edgar/data/1500412/000119312525169401/d377490d424b4.htm), [January 2026](https://www.sec.gov/Archives/edgar/data/1500412/000119312526021460/d62272d424b4.htm), [June 2026](https://www.sec.gov/Archives/edgar/data/1500412/000119312526281376/d152097d424b4.htm))
- Q1 2026: over 80% of units ran at least one AI task (R). ([Q1 call](https://s206.q4cdn.com/849744944/files/doc_financials/2026/q1/Ambiq-1Q26-Earnings-Call-Transcript.pdf)) The definition is broad. It includes heart-rate and sleep models on older Cortex-M4 chips.
- 2026: management says units are the main driver, with price also up. The 10-Qs credit gross profit growth first to higher prices as customers move to new chips. The two statements are compatible but no split is given. ([Q2 call](https://s206.q4cdn.com/849744944/files/doc_financials/2026/q2/Transcript-Ambiq-Micro-s-Second-Quarter-2026-Financial-Results.pdf), [Q2 10-Q](https://www.boardroomalpha.com/sec/ambq-10-q-2026-08-11-0001193125-26-344145))
- An analyst put the content gain at 1.5 to 2 times per chip generation, with a pricing premium in a similar range. The CFO answered in general terms and gave no number. ([Q1 call](https://s206.q4cdn.com/849744944/files/doc_financials/2026/q1/Ambiq-1Q26-Earnings-Call-Transcript.pdf))

### Checks on price per device

| Customer | Q3 2026 sales, $M (I) | Outside device estimate | Sales per device (I) |
|---|---|---|---|
| Whoop | 7.6 | about 0.7M bands | about $10.8 |
| Google | 10.3 | 1.7M basic bands, plus an unknown number of Pixel Watches | under $6.1 |

Sources: [10-Q note](https://www.sec.gov/Archives/edgar/data/1500412/000119312526455152/R9.htm), [Omdia via 9to5Google, secondary](https://9to5google.com/2026/12/03/fitbit-air-is-outselling-whoop-as-googles-tracker-shipments-skyrocket/), [Magica, secondary](https://magica.com/news/fitbit-air-outpaces-whoop-q3-2026-screenless-band-shipments), [Gadgets & Wearables, secondary](https://gadgetsandwearables.com/2026/12/03/fitbit-air-screenless-fitness-tracker-shipments-q3-2026/).

**This is a warning sign, not a finding.** A TechInsights teardown is reported to value the Ambiq chip in the Whoop 5.0 at $2.67 ([search summary only, page refused access](https://electronics360.globalspec.com/article/23159/techinsights-teardown-whoop-5-0)). At that price $7.6M is about 2.8M chips, four times the estimated bands. Either Whoop pays far more, Omdia is low, my customer mapping is wrong, or chips are being stocked ahead of sales. Management says channel stock is lean and orders reflect real use. ([Q2 call](https://s206.q4cdn.com/849744944/files/doc_financials/2026/q2/Transcript-Ambiq-Micro-s-Second-Quarter-2026-Financial-Results.pdf))

### Product line

| Family | Node | Processor | Relative price | Status |
|---|---|---|---|---|
| Apollo3 | 40nm / 22nm | Cortex-M4 | $ | Selling; new 330 Plus version ships in devices early 2027 |
| Apollo4 | 22nm | Cortex-M4 | $$ | Selling; double-digit growth in Q2 2026 |
| Apollo5 (510, 510B, 510 Lite) | 22nm | Cortex-M55 | $$$ | Sales more than doubled in Q2 2026 |
| Apollo340 | not given | | | Samples H1 2027, first ramps end 2027, revenue 2028 |
| Atomiq110 / 120 | 12nm FinFET | adds neural processor, graphics, DRAM | $$$$ | 110: tape-out by end 2026, samples Q1 2027. 120 adds vision for glasses |

Sources: [Q2 deck](https://s206.q4cdn.com/849744944/files/doc_financials/2026/q2/Ambiq-Q2-2026-Earnings-Presentation-vF.pdf), [Q2 call](https://s206.q4cdn.com/849744944/files/doc_financials/2026/q2/Transcript-Ambiq-Micro-s-Second-Quarter-2026-Financial-Results.pdf), [Q3 call, secondary](https://www.earningswhispers.com/transcript/AMBQ/Q32026), [June 2026 prospectus](https://www.sec.gov/Archives/edgar/data/1500412/000119312526281376/d152097d424b4.htm).

- **Timing differs by source.** The Q1 call spoke of a first ramp in late 2027. The June prospectus says sales are expected to begin in 2028. Use 2028.
- The company says 12nm at about 300-350 millivolts uses about a quarter of the energy of a normal 700-millivolt design (G). ([Q3 2025 call](https://s206.q4cdn.com/849744944/files/doc_financials/2025/q3/110625AMBQ.pdf))
- Licensing the low-power design method is a goal for 3 to 5 years out (G). ([Q3 2025 call](https://s206.q4cdn.com/849744944/files/doc_financials/2025/q3/110625AMBQ.pdf))

### End markets

Most sales are personal devices. Everything else should more than double in 2026 to a mid-single-digit share, and reach low double digits of sales in 2028 (G). About a quarter of the design pipeline is outside wearables. ([Q1 call](https://s206.q4cdn.com/849744944/files/doc_financials/2026/q1/Ambiq-1Q26-Earnings-Call-Transcript.pdf), [Q2 call](https://s206.q4cdn.com/849744944/files/doc_financials/2026/q2/Transcript-Ambiq-Micro-s-Second-Quarter-2026-Financial-Results.pdf))

### Orders and supply

- No backlog is disclosed. Orders come 16 to 36 weeks ahead, with no long-term contracts. ([10-K](https://www.sec.gov/Archives/edgar/data/1500412/000119312526094004/ambq-20251231.htm))
- Purchase commitments to manufacturers: $10.7M (December 2025), $27.7M (March), $32.2M (June), $33.6M (September 2026) (R). ([commitments note](https://www.sec.gov/Archives/edgar/data/1500412/000119312526455152/R14.htm))
- Inventory: $16.9M at December 2025, $30.1M at September 2026 (R), of which $20.0M is unfinished. ([inventory note](https://www.sec.gov/Archives/edgar/data/1500412/000119312526455152/R11.htm))
- Wafers, packaging and test are tight in the second half. Some Q4 demand cannot be met (G). ([Q3 call, secondary](https://www.earningswhispers.com/transcript/AMBQ/Q32026))

## C. Guidance, record and consensus

| Quarter | Sales guide, $M | Actual | Margin guide | Actual | Non-GAAP EPS guide | Actual |
|---|---|---|---|---|---|---|
| Q4 25 | 18.5-19.5 | 20.7 | | 45.5% | | |
| Q1 26 | 21-22 | 25.1 | 44-45% | 46.2% | -0.39 to -0.33 | -0.25 |
| Q2 26 | 31-32 | 33.9 | 45-46% | 47.2% | -0.29 to -0.23 | -0.07 |
| Q3 26 | 36-37 | 38.1 | 46.5-47.5% | 48.7% | -0.20 to -0.12 | -0.05 |
| Q4 26 | 43.5-44.5 | | about flat on 48.7% | | -0.09 to -0.03 | |

Sources: [Q3 2025 call](https://s206.q4cdn.com/849744944/files/doc_financials/2025/q3/110625AMBQ.pdf), [Q4 call](https://s206.q4cdn.com/849744944/files/doc_financials/2025/q4/Transcript-Ambiq-Micro-s-Fourth-Quarter-2025-Financial-Results-Conference-Call-and-Webcast-CID-3633496-Updated.pdf), [Q1 call](https://s206.q4cdn.com/849744944/files/doc_financials/2026/q1/Ambiq-1Q26-Earnings-Call-Transcript.pdf), [Q2 call](https://s206.q4cdn.com/849744944/files/doc_financials/2026/q2/Transcript-Ambiq-Micro-s-Second-Quarter-2026-Financial-Results.pdf), [Q3 release](https://www.sec.gov/Archives/edgar/data/0001500412/000119312526454445/ambq-ex99_1.htm), [Q3 call, secondary](https://www.earningswhispers.com/transcript/AMBQ/Q32026).

- **All four quarterly guides collected were beaten.** Sales beat the midpoint by 9%, 17%, 8% and 4% (I). The beat is shrinking as supply tightens.
- 2026 sales outlook rose from "over $100M" (March) to about $135M (August) and about $140M (November).
- 2026 operating costs are about $85M on the company's measure, including $7-10M for bought-in designs. That spending carries into 2027 (G).
- 2027: "another year of strong growth". No number until the Q1 2027 call.

| Consensus | 2026 | 2027 | 2028 | 2029 |
|---|---|---|---|---|
| Sales, $M (FMP) | 141.1 | 200.9 | 255.3 | 209.2 |
| Range | 138.4-143.4 | 195.9-204.4 | 250.0-264.7 | 205.1-212.6 |
| EPS, non-GAAP | -0.43 | 0.05 | 0.51 | 1.12 |
| Analysts | 5 | 5 | 3, weak | 1, stale |

Sources (C): [FMP, secondary](raw/fmp_estimates.json), [StockAnalysis, 7 analysts, secondary](https://stockanalysis.com/stocks/ambq/forecast/). StockAnalysis shows an average target of $65.29 (low $50, high $75), with 5 buys and 2 holds. FMP's $90.20 average is stale. BofA cut its target from $60 to $50 on 14 December 2026.

## D. Capital structure

| Item | Number | Terms |
|---|---|---|
| Shares, 6 November 2026 | 24,880,872 | one class |
| Shares, 30 September 2026 | 24,516,643 | |
| RSUs, 30 September 2026 | 2,026,681 | $49.7M of cost still to expense over 3.3 years |
| Options and employee stock plan reserve | 2,016,792 | |
| of which options (I) | about 1.31M | average strike about $11.23 |
| Warrants, converts, preferred, debt | none | last warrants exercised February 2026 |
| Treasury-method shares at $48.87 (I) | about 27.55M | |
| Cash | $363.5M | |

Sources: [Q3 10-Q](https://www.sec.gov/Archives/edgar/data/1500412/000119312526455152/ambq-20260930.htm), [reserve note](https://www.sec.gov/Archives/edgar/data/1500412/000119312526455152/R40.htm), [stock pay note](https://www.sec.gov/Archives/edgar/data/1500412/000119312526455152/R16.htm), [Q1 10-Q](https://www.sec.gov/Archives/edgar/data/1500412/000119312526219341/ambq-20260331.htm), [10-K](https://www.sec.gov/Archives/edgar/data/1500412/000119312526094004/ambq-20251231.htm).

- **Option count check (I).** Reserve less the 707,058-share stock purchase plan pool gives 1,309,734. December options of 2,241,610 less 922,026 exercised gives 1,319,584. The two agree. The screen file counted the purchase-plan pool as options.
- The 2025 share plan adds up to 5% of shares each year. ([10-K](https://www.sec.gov/Archives/edgar/data/1500412/000119312526094004/ambq-20251231.htm))
- **Value at $48.87 (I):** $1.35B diluted, $983M after cash. That is 7.0 times 2026 consensus sales and 4.9 times 2027. StockAnalysis shows $1.22B basic, enterprise value $865M and 7.5 times trailing sales. ([secondary](https://stockanalysis.com/stocks/ambq/statistics/))

| Share sale | Date | Price | Shares | Net to company |
|---|---|---|---|---|
| Series G preferred | 2023-24 | $0.904 (about $25.3 after the reverse split, I) | | about $89.7M gross |
| IPO | 29-31 July 2025 | $24.00 | 4.6M | $102.7M before other costs |
| First follow-on | 26 January 2026 | $31.00 | 2,679,600 | $75.3M |
| Second follow-on | 25 June 2026 | $78.00 | 2,300,000 | $167.9M |

Sources: [IPO](https://www.sec.gov/Archives/edgar/data/1500412/000119312525169401/d377490d424b4.htm), [January 2026](https://www.sec.gov/Archives/edgar/data/1500412/000119312526021460/d62272d424b4.htm), [June 2026](https://www.sec.gov/Archives/edgar/data/1500412/000119312526281376/d152097d424b4.htm), [shareholder letter](https://www.sec.gov/Archives/edgar/data/1500412/000119312526325025/d88803dex991.htm). The shares trade 37% below the June price. The 180-day IPO lock-up and the 60-day June lock-up have ended. Singapore secondary listing began 30 July 2026.

| Holder | Shares | % | As of |
|---|---|---|---|
| Kleiner Perkins funds | 2,081,831 | 9.5% before, 8.7% after the June sale | June 2026 |
| BlackRock | 1,628,207 | 6.7% | 30 September 2026 |
| T. Rowe Price Investment Mgmt | 1,006,359 | 4.3%, down from 6.0% | 30 June 2026 |
| All directors and officers (9) | 2,279,031 | 10.0% | 13 April 2026 |

Sources: [proxy](https://s206.q4cdn.com/849744944/files/doc_events/2026/Jun/08/AMBQ-2026-Proxy-Statement.pdf), [June 2026 prospectus](https://www.sec.gov/Archives/edgar/data/1500412/000119312526281376/d152097d424b4.htm), [BlackRock 13G](https://www.sec.gov/Archives/edgar/data/1500412/000201238326003873/), [T. Rowe 13G](https://www.sec.gov/Archives/edgar/data/1500412/000189761226000621/), [Kleiner 13G](https://www.sec.gov/Archives/edgar/data/1500412/000110465925105804/).

## E. Deals

None made by Ambiq in the last 24 months. Bought-in designs (licences) cost $6.3M in cash in the first nine months of 2026. ([Q3 10-Q](https://www.sec.gov/Archives/edgar/data/1500412/000119312526455152/ambq-20260930.htm))

## F. Costs, margin and path to break-even

- **Stock pay:** $5.17M (2024), $6.84M (2025), $10.94M (nine months 2026). Q3 was $4.02M. Nine-month split: cost of sales $0.64M, R&D $5.14M, SG&A $5.17M (R). ([stock pay note](https://www.sec.gov/Archives/edgar/data/1500412/000119312526455152/R16.htm))
- **Depreciation and amortisation:** $7.2M (2025), $5.34M (nine months 2026) (R). ([Q3 release](https://www.sec.gov/Archives/edgar/data/0001500412/000119312526454445/ambq-ex99_1.htm))
- **Operating cash flow:** -$21.4M (2024), -$19.7M (2025), -$25.4M (nine months 2026), of which $13.1M was inventory (R). ([Q3 10-Q](https://www.sec.gov/Archives/edgar/data/1500412/000119312526455152/ambq-20260930.htm))
- Interest and other income was $2.98M in Q3. It hides part of the loss.

| Break-even test (I) | Operating cost, $M | Gross margin | Sales needed a quarter |
|---|---|---|---|
| GAAP, Q3 2026 run rate | 27.85 | 46.7% | $59.6M |
| Company measure, Q3 2026 | 22.76 | 48.7% | $46.7M |
| Company measure, Q4 2026 guide | 26.0 | 48.7% | $53.4M |

Inputs: [Q3 release](https://www.sec.gov/Archives/edgar/data/0001500412/000119312526454445/ambq-ex99_1.htm). In May management moved its break-even date from mid-2028 to early 2028, or possibly the second half of 2027 (G). In August it said it was too early to update. ([Q1 call](https://s206.q4cdn.com/849744944/files/doc_financials/2026/q1/Ambiq-1Q26-Earnings-Call-Transcript.pdf), [Q2 call](https://s206.q4cdn.com/849744944/files/doc_financials/2026/q2/Transcript-Ambiq-Micro-s-Second-Quarter-2026-Financial-Results.pdf))

**What moves gross margin.** Up: fewer Chinese customers, dearer Apollo5 chips, better yield and test time. Down: wafer, substrate and test prices. In 2023 China earned 21.8% and the rest 44.6% (R). So most of the 2024-25 gain was mix, and that source is used up (I). ([2025 draft](https://www.sec.gov/Archives/edgar/data/1500412/000095012325001897/filename1.htm), [Q2 call](https://s206.q4cdn.com/849744944/files/doc_financials/2026/q2/Transcript-Ambiq-Micro-s-Second-Quarter-2026-Financial-Results.pdf))

- TSMC plans price rises of up to 10% from 2027, including 12, 16 and 28nm. The report does not name 22nm. ([Reuters via The Star, secondary](https://www.thestar.com.my/tech/tech-news/2026/07/21/tsmc-to-raise-chipmaking-prices-by-up-to-10-in-2027-nikkei-asia-reports))
- **Tax losses:** federal $202.8M at December 2025, of which $51.6M expires 2032-2037; foreign $21.4M. A $69.7M allowance offsets all deferred tax assets. Ownership-change limits may apply. No tax is due soon. ([10-K](https://www.sec.gov/Archives/edgar/data/1500412/000119312526094004/ambq-20251231.htm))
- **Employees:** 202 at December 2025, 140 in R&D; 29 added in nine months of 2026. ([10-K](https://www.sec.gov/Archives/edgar/data/1500412/000119312526094004/ambq-20251231.htm), [Q3 10-Q](https://www.sec.gov/Archives/edgar/data/1500412/000119312526455152/ambq-20260930.htm))

## G. Customers and geography

### By customer

| % of sales | Huawei | Xiaomi | Garmin | Google | Whoop | Fourth |
|---|---|---|---|---|---|---|
| 2020 | 60.8 | | | | | |
| 2021 | 34.8 | | | | | |
| 2023 | 30 | 31 | | 13 | | |
| 2024 | 41 | | 24 | 21 | | |
| 9M 2025 | | | 39 | 28 | 18 | |
| 2025 | 0.1 | | 29 or 36 | 36 or 29 | 20 | |

| Quarter, % (names I) | Garmin | Google | Whoop | Fourth |
|---|---|---|---|---|
| Q1 25 | 38.3 | 25.0 | 22.9 | |
| Q2 25 | 38.1 | 32.7 | 11.5 | |
| Q3 25 | 40.8 | 26.1 | 21.4 | |
| Q1 26 | 24.3 | 18.3 | 28.9 | |
| Q2 26 | 24.2 | 28.9 | 24.4 | |
| Q3 26 | 16.2 | 27.1 | 19.8 | 16.1 |
| 9M 26 | 21.1 | 25.5 | 23.7 | 11.1 |

Sources: [2022 draft](https://www.sec.gov/Archives/edgar/data/1500412/000095012322012507/filename1.htm), [IPO](https://www.sec.gov/Archives/edgar/data/1500412/000119312525169401/d377490d424b4.htm), [January 2026 prospectus, names Garmin, Google and Whoop](https://www.sec.gov/Archives/edgar/data/1500412/000119312526021460/d62272d424b4.htm), [10-K](https://www.sec.gov/Archives/edgar/data/1500412/000119312526094004/ambq-20251231.htm), [Q2 note](https://www.sec.gov/Archives/edgar/data/1500412/000119312526344145/R9.htm), [Q3 note](https://www.sec.gov/Archives/edgar/data/1500412/000119312526455152/R9.htm).

- **Names in 2026 (corrected 25 December).** The [January 2026 prospectus](https://www.sec.gov/Archives/edgar/data/1500412/000119312526021460/d62272d424b4.htm) names Garmin, Google and Whoop as the customers above 10% in Q3 2025. The [Q2 2026 10-Q](https://www.boardroomalpha.com/sec/ambq-10-q-2026-08-11-0001193125-26-344145) gives 28.9%, 24.4% and 24.2%, and says "these same three end customers" were 32.7%, 11.5% and 38.1% a year before. That order fits only Google, Whoop and Garmin. The newest filings do not print the names. Only the letters used for 2024 and 2025 still conflict.
- **Unresolved conflict.** In 2024 the 10-K's Customer F is Garmin and E is Google. In 2025 E is 36% and F 29%, so Google leads. But Garmin had already reached $20.2M after nine months. That leaves $0.8M for Q4 if Garmin is 29%. If Garmin is 36%, Q4 is a normal $5.6M. Either Garmin nearly stopped buying in Q4 2025 or the letters changed.
- **Fourth customer (I).** It began production in Q1 2026. A $2.5M shift in the nine-month table suggests it is classed as American, having been "rest of world" earlier.
- All other customers together were $7.9M in Q3, up about 270% (R/I). Seven customers now spend over $1M a quarter, against three in 2025. ([Q3 release](https://www.sec.gov/Archives/edgar/data/0001500412/000119312526454445/ambq-ex99_1.htm))
- Top five were 91% of 2025 sales. Sales run through distributors; two carried 21% and 20% in 2025. ([10-K](https://www.sec.gov/Archives/edgar/data/1500412/000119312526094004/ambq-20251231.htm))

### By customer headquarters

| $M | US | China | Other | China % |
|---|---|---|---|---|
| 2023 | | 43.1 | | 66% |
| 2024 | 36.55 | 38.02 | 1.50 (I) | 50% |
| 2025 | 61.98 | 6.23 | 4.31 | 8.6% |
| Q1 26 | 20.19 | 3.44 | 1.43 | 13.7% |
| Q2 26 | 26.39 | 4.63 | 2.88 | 13.7% |
| Q3 26 | 30.45 | 6.61 | 1.09 | 17.3% |

Sources (R): [10-K](https://www.sec.gov/Archives/edgar/data/1500412/000119312526094004/ambq-20251231.htm), [Q1 10-Q](https://www.sec.gov/Archives/edgar/data/1500412/000119312526219341/ambq-20260331.htm), [Q2 note](https://www.sec.gov/Archives/edgar/data/1500412/000119312526344145/R9.htm), [Q3 note](https://www.sec.gov/Archives/edgar/data/1500412/000119312526455152/R9.htm), [2025 draft](https://www.sec.gov/Archives/edgar/data/1500412/000095012325001897/filename1.htm). Chinese sales were 5.4 times their Q3 2025 level. In March the company expected the shift away from China to continue. By November it spoke of "end customer value" instead of geography. Chinese margins today are not disclosed.

### Design wins and devices, with evidence

| Device | Chip | Date | Evidence |
|---|---|---|---|
| Garmin Fenix 9 Pro | Apollo510 as main processor, replacing NXP | launched August 2026 | [teardown, secondary](https://www.garminnews.com/garmin-fenix-9-pro-teardown-reveals-new-ambiq-apollo510-chip-618mah-battery-and-more/), [launch, secondary](https://www.bikeradar.com/news/garmin-fenix-9-and-fenix-9-pro-released) |
| Garmin Venu X1, Vivoactive 6 | Apollo510, single processor | June, April 2025 | [chip table, secondary](https://garminrumors.com/teardowns/chips/) |
| Garmin Fenix 8 Pro, Forerunner 570, others | Apollo3 as helper chip beside NXP | 2025 | [chip table, secondary](https://garminrumors.com/teardowns/chips/) |
| Google Fitbit Air | Apollo510B | May 2026 | [FCC photos, secondary](https://gadgetsandwearables.com/2026/12/13/fitbit-air-internal-hardware-teardown/) |
| Google Pixel Watch 4 | Apollo510 as helper beside Qualcomm | 2025 | [iFixit, secondary](https://www.ifixit.com/Guide/Google+Pixel+Watch+4+Chip+ID/197389) |
| Oura Ring 5 | Apollo3 Blue | 2026 | [TechInsights, secondary](https://www.techinsights.com/ja/node/61995) |
| Whoop 5.0 | Ambiq Cortex-M4 | 2025 | [TechInsights via Globalspec, search summary](https://electronics360.globalspec.com/article/23159/techinsights-teardown-whoop-5-0) |
| Even Realities G2 glasses | Apollo510 | 2025-26 | [Electronic Design, secondary](https://www.electronicdesign.com/technologies/embedded/video/55404374/electronic-design-spot-helps-knock-down-edge-ai-noise), [ARMdevices, secondary](https://armdevices.net/?p=138676) |
| ThinkAR AiLens glasses | Apollo4 | January 2025 | [company release](https://ambiq.com/news/ambiq-and-thinkar-disrupt-the-ar-glasses-industry-with-the-ailens/) |
| Suunto Race 3S; Amazfit Helio Strap | Apollo510; Apollo4 Blue Lite | | [secondary](https://www.garminnews.com/garmin-fenix-9-pro-teardown-reveals-new-ambiq-apollo510-chip-618mah-battery-and-more/), [secondary](https://gadgetsandwearables.com/2026/12/13/fitbit-air-internal-hardware-teardown/) |

- Two Garmin watches of 2026 (Forerunner 70 and 170) show an NXP processor and no readable Ambiq chip. The table's author warns that blanks mean unreadable, not absent. ([secondary](https://garminrumors.com/teardowns/chips/))
- **Glasses are real but tiny.** Even Realities shipped 102,000 units in the first half of 2026, 2.4% of the market. Meta had 81%. TechInsights found three processor families in the screenless glasses it opened: Qualcomm's AR1, Huawei's own Kirin, and Ambiq's Apollo. ([Omdia, secondary](https://fashionunited.com/news/business/global-ai-glasses-shipments-reach-4-2-million-units-in-first-half-of-2026/2026092374786), [TechInsights, secondary](https://www.techinsights.com/blog/screenless-smart-glasses-teardown-analysis))
- Company-announced wins without names: next-generation line at one of the largest customers, production 2027; an AI glass-break sensor for a cloud security provider, revenue 2027; factory monitoring for US energy operators, revenue 2027. ([Q1 call](https://s206.q4cdn.com/849744944/files/doc_financials/2026/q1/Ambiq-1Q26-Earnings-Call-Transcript.pdf), [Q3 call, secondary](https://www.earningswhispers.com/transcript/AMBQ/Q32026))

## H. Management, pay and insiders

| Person | Role | Since | 2025 pay |
|---|---|---|---|
| Fumihide Esaka | CEO | over 10 years at Ambiq | $6.27M |
| Scott Hanson | co-founder, CTO | over 15 years | $3.33M |
| Jeff Winzeler | CFO | June 2025; earlier CFO at Kandou, roles at Everspin, Intel | $4.21M |
| Sean Chen | President, COO | November 2016 | not listed |

Source: [proxy](https://s206.q4cdn.com/849744944/files/doc_events/2026/Jun/08/AMBQ-2026-Proxy-Statement.pdf). 2025 bonuses were discretionary, plus one-time IPO bonuses of $328,000 each for the CEO and CTO. No award in the proxy pages read is tied to performance targets. A third of the CFO's options vested early.

- **Insiders only sold.** In 2026 they sold 774,296 shares for about $46.8M, with no open-market purchase. The CEO sold 381,881 ($22.1M), the President 144,692 ($8.9M), the CTO 118,880 ($6.7M) and director Timothy Chen 70,592 ($5.6M). (FMP insider data, *secondary*; sample checked against Form 4 text.)
- **Corrected 25 December.** By value, about 74% of insider sales show no trading plan (section on Form 4s). Plans set in May and June 2026 cover only part: CEO 130,500 shares to September 2027, CTO 84,000 to August 2027, President 135,000 to May 2027. ([Q2 10-Q](https://www.boardroomalpha.com/sec/ambq-10-q-2026-08-11-0001193125-26-344145)) The CEO also sold about 104,800 shares on 12-13 November, two and three days after results. Those were options used at $12.60 and sold at once, with no plan in the footnotes. The CEO's direct holding was 443,900 shares before and after.
- **Governance flags:** classified board; no auditor test of internal controls yet; options repriced to $12.60 in May 2024; the chair's affiliate exercised 238,931 warrants at $12.60 in February 2026; the President's child is employed. KPMG is auditor. No material litigation. ([10-K](https://www.sec.gov/Archives/edgar/data/1500412/000119312526094004/ambq-20251231.htm), [proxy](https://s206.q4cdn.com/849744944/files/doc_events/2026/Jun/08/AMBQ-2026-Proxy-Statement.pdf), [related-party note](https://www.sec.gov/Archives/edgar/data/1500412/000119312526455152/R18.htm))
- **Conflict to note (I).** Kleiner Perkins, the largest holder, was also lead investor in Alif, the closest rival, now owned by Analog Devices. ([secondary](https://india.entrepreneur.com/business-news/analog-devices-completes-acquisition-of-alif-semiconductor))

## I. Industry

### Market size

| Market, $B (Gartner, quoted by the company) | 2025 | 2030 |
|---|---|---|
| 32-bit microcontrollers | 3.0 | 11.6 |
| Connectivity | 2.9 | 4.3 |
| Application processors | 6.1 | 9.9 |
| AI accelerators, not graphics | 0.175 | 1.4 |
| Total | 12.1 | 27.2 |

Source: [June 2026 prospectus](https://www.sec.gov/Archives/edgar/data/1500412/000119312526281376/d152097d424b4.htm). The IPO filing used $12.8B (2023) and $22.5B (2028).

| Units, millions | 2023 | 2024 | 2025 | 2026 | 2030 | Source (secondary) |
|---|---|---|---|---|---|---|
| All wearables | | | 611.5 | 621 (C) | 655 (C) | [IDC](https://www.idc.com/promo/wearablevendor/vendor), [IDC 2025](https://www.smartwatchlife.jp/72584/) |
| Smartwatches | | | about 164 (I) | 159.7 (C) | | [IDC July 2026](https://sahha.ai/blog/wearable-market-splitting-in-two-2026/) |
| Wristbands | | | about 43 (I) | 40.2 (C) | | [IDC July 2026](https://sahha.ai/blog/wearable-market-splitting-in-two-2026/) |
| Smart rings, IDC | | | about 4.3 (I) | 4.9 (C) | | [IDC July 2026](https://sahha.ai/blog/wearable-market-splitting-in-two-2026/) |
| Smart rings, Omdia | 0.85 | 1.8 | about 4 (C) | | | [Omdia](https://omdia.tech.informa.com/blogs/2025/nov/empowering-the-health-and-fitness-ecosystem-with-smart-rings) |
| Glasses without display | | 2.7 | | 13.6 (C) | 27.3 (C) | [IDC June 2026](https://www.idc.com/resource-center/blog/smart-glasses-surge-the-xr-market-is-rewriting-its-own-rules/) |
| Display glasses | | | | 3.0 (C) | 12.2 (C) | [IDC June 2026](https://www.idc.com/resource-center/blog/smart-glasses-surge-the-xr-market-is-rewriting-its-own-rules/) |
| AI glasses, Omdia | | | 8.7 | over 15 (C) | | [Omdia](https://omdia.tech.informa.com/pr/2026/mar/global-ai-glasses-shipments-reach-8point7-million-units-with-Mainland-China-emerging-as-the-fastest-growing-market) |
| Industrial edge-AI chips | | | 155 | | 406 in 2032 (C) | [IoT Analytics](https://iot-analytics.com/edge-ai-chipset-market/) |

- Q3 2026: wearables fell 3.6%, smartwatches fell 2.5%, bands rose 1.8% and rings rose 67%. ([IDC, secondary](https://www.idc.com/promo/wearablevendor/vendor)) **Ambiq is growing inside a flat market.** The gain comes from share, new forms and price.
- Ambiq's 26M chips in 2025 equal about 12% of watches, bands and rings sold (I).
- Glasses estimates clash. IDC expects 13.6M in 2026. Omdia counted only 4.2M in the first half. ([secondary](https://fashionunited.com/news/business/global-ai-glasses-shipments-reach-4-2-million-units-in-first-half-of-2026/2026092374786))
- Fitbit Air shipped about 1.1M in Q3 2026 and Whoop about 0.7M. Screenless bands may pass 10M in 2027 (C). ([Omdia, secondary](https://gadgetsandwearables.com/2026/12/03/fitbit-air-screenless-fitness-tracker-shipments-q3-2026/), [secondary](https://magica.com/news/fitbit-air-outpaces-whoop-q3-2026-screenless-band-shipments)) Oura sold 3.6M rings in the year to June 2026 (R). ([Oura S-1/A](https://www.sec.gov/Archives/edgar/data/2133022/000119312526396051/d119865ds1a.htm))

### Rivals and in-house chips

| Rival | Relevant fact |
|---|---|
| Nordic | Q3 2026 sales $235M, up 32%, 53% margin. nRF54LM20B adds a neural processor to a 22nm Bluetooth chip. ([results, secondary](https://www.inderes.dk/en/releases/nod-third-quarter-results-2026), [CNX, secondary](https://www.cnx-software.com/2026/01/07/nordic-semi-nrf54lm20b-wireless-soc-integrates-128-mhz-axon-npu-for-edge-ai-workloads/)) |
| STMicro | STM32U3 also uses near-threshold voltage. A 2MB version adds AI signal processing. ([ST blog, vendor claim](https://blog.st.com/?p=42833)) |
| Analog Devices (Alif) | Alif chips carry neural processors in production now, about two years before Atomiq sales. ([secondary](https://thenextweb.com/news/analog-devices-alif-semiconductor-edge-ai-acquisition)) |
| Qualcomm | Snapdragon Wear Elite, March 2026, has a neural processor for watches, pins and pendants. ([GSMArena, secondary](https://www.gsmarena.com/snapdragon_wear_elite_arrives_with_ondevice_ai_capabilities_performance_and_battery_gains-news-71793.php)) |
| Synaptics, Silicon Labs | Both being absorbed by larger groups. The 10-K also lists Infineon, Microchip, NXP, Renesas and TI. ([10-K](https://www.sec.gov/Archives/edgar/data/1500412/000119312526094004/ambq-20251231.htm)) |
| Apple | Uses its own S11 chip. ([Counterpoint, secondary](https://www.counterpointresearch.com/en/insights/apple-watch-series-12-ultra-s11-chip)) |
| Xiaomi | Own XRING T1 watch chip since May 2025; was 31% of Ambiq's 2023 sales. ([secondary](https://www.notebookcheck.net/Xiaomi-refreshes-Watch-S4-smartwatch-with-new-Xring-T1-in-house-chipset-to-celebrate-15th-anniversary.1022392.0.html)) |
| Huawei | Moving to its own chips. ([Counterpoint, secondary](https://counterpointresearch.com/en/reports/global-hlos-smartwatch-shipment-forecast-by-chipsets-july-2025-update)) |
| Google | A July 2025 Counterpoint note expected its own watch chip in 2026. The Pixel Watch 5 shipped on Qualcomm. ([Counterpoint, secondary](https://counterpointresearch.com/en/reports/global-hlos-smartwatch-shipment-forecast-by-chipsets-july-2025-update), [Google](https://blog.google/products-and-platforms/devices/pixel/pixel-watch-5/)) |

### Power use: independent tests only

| Test | Result |
|---|---|
| EPFL study of five chips on medical wearable tasks, 2024 | Apollo3 Blue was "the most energy-efficient all-around" chip. It used up to 3 times less energy than an ST chip with the same core, partly for reasons unrelated to the core. GAP9 was better on heavy computing. ([paper](https://arxiv.org/pdf/2411.09534)) |
| ETH-led object detection test, 2023 | Analog Devices' MAX78000, which has a neural accelerator, used 196 microjoules. Apollo4 was second at 6.1 millijoules, about 32 times more. ([paper](https://arxiv.org/pdf/2306.00001)) |
| Cambridge-led study of small neural chips, 2025 | Did not test Ambiq. Chips without neural hardware were far less efficient. ([paper](https://arxiv.org/html/2503.22567v3)) |

**Reading.** Independent evidence supports low power for always-on sensing on older chips. For heavier AI, a dedicated neural processor wins, and Ambiq does not yet sell one. Company claims of 2 to 5 times less power were not independently confirmed for current chips.

### Peers

| Company | EV / trailing sales | Trailing growth | Gross margin | Operating margin |
|---|---|---|---|---|
| Ambiq | 7.5 | 63% (I) | 45% | -36% |
| SiTime | 22.4 | 143% | 57% | 7% |
| Lattice | 33.6 | 63% | 69% | 13% |
| Impinj | 16.5 | Q3 17% | 53% | -1% |
| QuickLogic | 12.1 | Q3 153% | 35% | -48% |
| Silicon Labs (deal price) | 7.8 | 21% | 61% | 1% |
| MaxLinear | 6.7 | 56% | 58% | -1% |
| Nordic | 4.8 | 26% | 53% | 8% |
| CEVA | 4.5 | 8% | 87% | -10% |
| Synaptics (deal price) | 4.3 | 8% | 46% | -3% |
| STMicro | 2.8 | Q3 18% | 36% | 8% |
| Ambarella | 2.8 | 14% | 58% | -14% |
| indie | 2.8 | 14% | negative | -59% |
| Himax | 1.9 | Q3 24% | 32% | 7% |

Source: StockAnalysis statistics and revenue pages, 24 December 2026, *secondary* (each URL is in facts.csv). SiTime's Q3 sales jump of 257% may include a purchase; not checked. **Ambiq's margin is among the lowest here,** so EV to gross profit is a fairer comparison than EV to sales.

### What happened to chip companies from about $80M of sales

| Company | Start, $M | 5 years later | Latest or end | Annual growth | Outcome |
|---|---|---|---|---|---|
| InvenSense | 79.6 (FY10) | 372.0 (FY15) | 418.4 (FY16) | 36% over 5 | Margin fell from 55% to 42%. Sold for about $1.3B, 4.0 times forward sales |
| Inphi | 83.2 (2010) | 192.7 (2015) | 683.0 (2020) | 23% over 10 | Bought by Marvell, 13.3 times forward sales |
| SiTime | 85.2 (2018) | 144.0 (2023) | 326.7 (2025) | 21% over 7 | Halved in 2023, then grew |
| Impinj | 77.4 (2015) | 138.9 (2020) | 361.1 (2025) | 17% over 10 | Operating loss every year from 2016 to 2025 |
| MaxLinear | 71.9 (2011) | 387.8 (2016) | 467.6 (2025) | 14% over 14 | Peak $1,120M in 2022, then down 68% by 2024 |
| Ambarella | 94.7 (FY11) | 316.4 (FY16) | 390.7 (FY26) | 10% over 15 | Sales fell from FY16 to FY21; operating loss every year since FY19 |
| Audience | 97.7 (2011) | sold | 113.3 (2014) | 5% over 3 | Operating loss of $71M in 2014. Sold for $85M net of cash |
| Pixelworks | 80.6 (2017) | 55.1 (2021, year 4) | 43.2 (2024) | -9% over 7 | Never regained $80M; sales base mostly gone by 2025 |
| DSP Group | 225.5 (2010) | 144.3 (2015) | 124.8 (2017) | decline | Shrank for years. Bought by Synaptics in 2021 (search summary of SEC filings) |

Source: XBRL company facts for each name (URLs in facts.csv), [Silicon Labs proxy for multiples](https://www.sec.gov/Archives/edgar/data/1038074/000119312526128959/d34834ddefm14a.htm), [Knowles release](https://investor.knowles.com/news/news-details/2015/Knowles-to-Acquire-Audience-04-30-2015/default.aspx). Growth rates are mine. The InvenSense price was seen in a search summary only; TDK's page refused access. **Consensus for Ambiq implies 52% a year for three years (2025-28).** That is faster than any five-year run above. SiTime's best three years, 2019 to 2022, were 50%. The list is hand-picked, so it is not a base rate.

### Takeovers

| Target | Buyer | Date | Value | Multiple |
|---|---|---|---|---|
| Alif Semiconductor | Analog Devices | September 2026, closed November | $1.35B plus up to $0.2B | sales not public |
| Synaptics | onsemi | revised October 2026 | $5.7B, $123 a share | 4.8x trailing (I) |
| Silicon Labs | Texas Instruments | February 2026 | $7.5B, $231 a share | 9.6x 2025 sales (I) |
| Kinara | NXP | October 2025 | $307M cash | not public |
| Dialog | Renesas | February 2021 | | 3.8x forward |
| Inphi | Marvell | October 2020 | | 13.3x forward |
| InvenSense | TDK | December 2016 | about $1.3B | 4.0x forward |
| Atmel | Microchip | January 2016 | | 2.9x forward |
| Audience | Knowles | April 2015 | $85M net of cash | 0.75x 2014 (I) |

Sources: [Alif](https://www.sec.gov/Archives/edgar/data/0000006281/000119312526391414/d72941d424b2.htm), [onsemi](https://www.onsemi.com/company/newsroom/news-and-insights/onsemi-and-synaptics-announce-revised-merger-agreement), [TI](https://www.sec.gov/Archives/edgar/data/97476/000119312526036729/d100130d425.htm), [NXP, seen in search summary](https://www.nxp.com/company/about-nxp/newsroom/NW-NXP-COMPLETES-ACQUISITIONS-AVIVA-LINKS-KINARA), [Silicon Labs proxy](https://www.sec.gov/Archives/edgar/data/1038074/000119312526128959/d34834ddefm14a.htm), [Knowles](https://investor.knowles.com/news/news-details/2015/Knowles-to-Acquire-Audience-04-30-2015/default.aspx). In the Silicon Labs fairness opinion, Qatalyst chose 3.5 to 7.5 times forward sales from 35 deals. Applied to Ambiq's 2027 consensus plus cash, that gives about $39 to $68 a share (I).

### Tariffs, export rules, Taiwan

- All wafers come from TSMC in Taiwan, with no long-term contract. Packaging and test are mainly in Taiwan and China. ([10-K](https://www.sec.gov/Archives/edgar/data/1500412/000119312526094004/ambq-20251231.htm))
- A 25% US tariff has applied since 15 January 2026 to a narrow set of advanced computing chips. A second, broader phase was left open. Ambiq's chips do not fit the narrow class described (I). ([proclamation](https://www.whitehouse.gov/presidential-actions/2026/01/adjusting-imports-of-semiconductors))
- Most risk is indirect: tariffs on watches and bands could cut demand.
- Huawei is on the US Entity List. Sales needed a licence, which expired on 31 March 2026. ([June 2026 prospectus](https://www.sec.gov/Archives/edgar/data/1500412/000119312526281376/d152097d424b4.htm))

## J. Bull and bear cases

**Bull.** Ambiq has the sensing socket in three leading devices without screens: Fitbit Air, Whoop and Oura. It is now taking the main socket in Garmin's flagship, with a better chip at a higher price. Units and price are both rising in a flat market. Margins grew from 30% to 47% in under three years. Cash covers many years of losses at the current rate. Two listed rivals have just fetched about 5 and 10 times sales, and a private one $1.35B. Glasses, security sensors and Atomiq are upside from 2028.

**Bear.** Four customers are 79% of sales and buy by purchase order. Two of its past top three, Huawei and Xiaomi, now make their own chips, and sales fell 28% from 2021 to 2023. Whoop's purchases look high against estimated shipments. Garmin's fell. Rival low-power chips with AI accelerators are on sale one to two years before Atomiq. One independent test found an accelerator chip used 32 times less energy than Apollo4 on image work. TSMC prices rise in 2027. The company's profit measure leaves out stock pay and depreciation. Insiders sold $47M and bought nothing. Audience is the warning: 2014 sales of $113M, sold for $85M.

No short-seller report, going-concern language or product recall was found. Short interest is 2.28M shares, 9.2% of shares outstanding. ([secondary](https://stockanalysis.com/stocks/ambq/statistics/))

## K. Catalysts

| Window | Event | What it could change |
|---|---|---|
| By 31 December 2026 | Atomiq110 tape-out (G) | A slip delays 2028 sales |
| January 2027 | TSMC price rises (secondary) | Gross margin |
| Q1 2027 | Atomiq110 samples (G) | First outside test of the 12nm power claim |
| About early March 2027 (I, last year 5 March) | Q4 results, 10-K, customer split | Resolves the Garmin and Google mapping; may be the first year with an auditor's control test |
| Early 2027 | First 330 Plus and 510 Lite devices (G) | New lower-price volume |
| About May 2027 (I) | First 2027 sales outlook (G) | Consensus is $200.9M |
| Q2 2027 | Garmin Forerunner 980, expected by a reviewer to use the Apollo510 platform ([secondary](https://idevice.com/fenix-9-pro-teardown-finds-a-new-ambiq-processor-the-fenix-line-s-first-chip.md)) | Garmin sales |
| H1 2027 | Apollo340 samples (G); TI-Silicon Labs close | Product line; rival strength |
| Mid-2027 | onsemi-Synaptics close | Rival strength |
| Second half 2027 | Possible break-even on the company's measure (G) | Funding need |
| 2028 | Atomiq and Apollo340 sales (G) | Long-term case |

**Price history.** Closed at $38.53 on its first day. High $91.61 (18 June 2026). 12-month low $22.75 (30 March 2026). It rose 45% on 12 May after Q1 results. It fell 15% on 5 November 2026, when the chip index fell 12.25% in one day, so that drop was mostly the sector. ([price history, secondary](https://stockanalysis.com/stocks/ambq/history/), [index, secondary](https://247wallst.com/investing/2026/11/06/chip-stocks-just-had-their-second-worst-day-on-record/))

## L. Unit economics

| Per chip (I) | 2024 | 2025 |
|---|---|---|
| Sales | $1.81 | $2.79 |
| Cost of sales | $1.23 | $1.55 |
| Gross profit | $0.58 | $1.23 |
| R&D and SG&A | $1.55 | $2.76 |

Built from [10-K](https://www.sec.gov/Archives/edgar/data/1500412/000119312526094004/ambq-20251231.htm) totals and unit floors. Gross profit per chip doubled. Cost per chip rose 26%, which fits larger chips on newer processes.

- Outside wearables, a glass-break sensor or factory sensor sells in smaller numbers. No price is given.
