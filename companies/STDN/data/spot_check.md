# STDN spot check, 24 December 2026

Inputs that matter, checked again against the filing text after the model was built. US$ millions unless stated. The SEC company-facts file holds no 10-K year for this company yet, so every line was checked by eye against the document.

| # | Input | In the model | In the filing | Match | Source |
|---|---|---|---|---|---|
| 1 | Revenue, Q3 2026 (product, service) | 3.719 + 2.246 = 5.964 | 3,718,831 + 2,245,648 = 5,964,479 | yes | [10-Q, 30 Sep 2026][q3], statements of operations |
| 2 | Operating loss, 9M 2026 | 8.244 + 4.295 + 15.068 = 27.608 | 27,608,188 | yes | same |
| 3 | Cash; plant; total assets, 30 Sep 2026 | 223.144; 46.799; 287.226 | 223,143,551; 46,798,813; 287,226,168 | yes | same, balance sheet |
| 4 | Operating cash flow and capex, 9M 2026 | -16.567; -32.206 | (16,566,644); (32,205,821) | yes | same, cash flows |
| 5 | Net loss, FY2025 and 2024 (part year) | 15.541; 56.596 | 15,540,945; 56,596,406 | yes | [Prospectus][ipo], F-pages |
| 6 | Funded backlog, options, not binding | 119.6; 443.5; 14.1 | $119.6; $443.5; $14.1 | yes | 10-Q, key performance indicators |
| 7 | Signed work due in 12 months, and after | 41.4; 73.8 | $41.4 million; $73.8 million (total $115.2 million) | yes | 10-Q, note 2 |
| 8 | Antares contract | 1 tonne firm, 7 optional, notice by 31 Dec 2027, price fixed to 2030 | "one MTU", "up to seven additional MTU", notice "no later than December 31, 2027", "fixed pricing through 2030" | yes | 10-Q, fuel supply agreement |
| 9 | Shares, 1 Nov 2026 | 146.252 A + 11.578 B | 146,251,897; 11,578,308 | yes | 10-Q cover |
| 10 | Options; awards; officer shares not vested | 12.264 at $0.60; 9.135; 3.577 | 12,264,306 at $0.60; 9,134,602; 3,577,100 | yes | 10-Q, note 10 |
| 11 | Stock pay still to be expensed | 112.0 | $112,008,010 over 2.88 years | yes | 10-Q, note 10 |
| 12 | Cost of the first tonne of capacity at SN-TN | 11.9 | "approximately $11.9 million" | yes | Prospectus, page 106 |
| 13 | Order book price; process yield | 50 to 80 a tonne; 63.3% | "approximately $50.0 - 80.0 million per MTU"; 63.3% | yes | Prospectus, page 107; 10-Q indicators |
| 14 | Price paid by holders before the IPO | $1.44 | $1.44 on 149,726,488 shares | yes | Prospectus, dilution |
| 15 | X-energy fuel income and cost, four reactors over 60 years | 1,560 to 3,125; 1,095 to 1,250 | "$1,560 - $3,125"; "$1,095 - $1,250"; "we only provide fuel processing" | yes | [X-energy 8-K copy][xe], slides 4, 9 and 16 |
| 16 | X-energy TX-1 | 6.25 rated, 5 expected, 11 reactors | same | yes | same, slide 9 |
| 17 | Radiant orders | 15 Army, 4 Air Force, 1 Navy, 20 Equinix (preorder) | same | yes | [POWER][pw] |
| 18 | Antares order at BWXT | 1 tonne | "an initial allocation of one metric ton of uranium" | yes | [POWER][pa] |

Not checkable, because nobody publishes it: uranium per reactor (110 kg and 200 kg are my estimates), Radiant's firm tonnes and price, exit fees, fixed cost per plant, BWXT's cost and date, X-energy's plant cost (a search extract only).

## History ties

- All statements balance for the two reporting periods and the seven quarters that exist. There is no third year: the company was formed on 15 July 2024.
- The prospectus gives no accounts for Ultra Safe Nuclear, the bankrupt firm whose assets it bought for $32.9M. Its text says the assets were idle with no operations at the time. So there is no predecessor record to test.
- No balance sheets were published for March, June and September 2025. The model shows cash only for those dates.
- Preferred stock held outside equity ($145.0M at the end of 2025) sits inside equity in the model. It converted to common shares at the IPO.
- "Interest and other" for 2024 and 2025 includes paper losses of $25.6M and $7.7M on early investor notes, and a $0.9M gain in 2025.
- D&A for Q3 2026 is negative (-$0.15M). The company corrected earlier depreciation by about $0.5M that quarter.

**Added after the review (24 December 2026).** All three match.

- Antares option: one-tonne steps, notice by 31 December 2027, "fixed pricing through 2030 and a stated target price subject to a floor and ceiling thereafter". [10-Q][q3]
- Antares deliveries "through 2035". 27 August 2026 8-K text and the Q3 call transcript.
- BWXT fuel for Mark-1: quoted from Antares' chief executive by [World Nuclear News](https://www.world-nuclear-news.org/articles/antares-bwxt-in-triso-procurement-deal). Secondary source.

[q3]: https://www.sec.gov/Archives/edgar/data/2086716/000162828026073090/nucl-20260930.htm
[ipo]: https://www.sec.gov/Archives/edgar/data/0002086716/000121390026078747/ea0276071-13.htm
[xe]: https://www.stocktitan.net/sec-filings/XE/8-k-x-energy-inc-reports-material-event-81728d42cae6.html
[pw]: https://www.powermag.com/radiants-kaleidos-microreactor-achieves-criticality-at-inls-dome-advancing-toward-full-power-demonstration/
[pa]: https://www.powermag.com/antares-secures-bwxt-fuel-agreement-advances-doe-review-for-electricity-producing-mark-1/
