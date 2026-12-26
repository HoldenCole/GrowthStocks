# Planet Labs PBC (PL) research dossier

As of 2026-12-24. Fiscal year ends 31 January (FY27 = year to 2027-01-31). USD unless stated. Price 12.82 (2026-12-23 close).
Labels: [R] reported, [G] company guidance or target, [C] consensus, [I] my inference or arithmetic, [S] secondary source.
Machine-readable numbers: `processed/facts.csv`. Raw FMP files: `raw/`.

**Read-method caveat.** SEC pages were read through WebFetch, which returns extracted text, not the raw page. Call content comes from third-party transcript pages (stockanalysis.com, fool.com), also through WebFetch; quoted wording should be checked before being printed in a memo.

SEC base path used below: `https://www.sec.gov/Archives/edgar/data/1836833/`
- Q3 FY27 10-Q = `000119312526493236/` (R-pages); Q2 = `000119312526382016/`; Q1 = `000119312526258304/`; FY26 10-K = `000119312526119957/`

## Ten facts that matter most for valuation

1. **Contracted backlog fell all year while revenue grew.** RPO 852.4M (Jan) > 816.0M > 753.1M > 715.4M (Oct) [R]. Implied net RPO additions in 9M were about 180M against 317M of revenue, a 0.57x book-to-bill [I]. (10-Q R13 for each quarter)
2. **One contract signed after quarter end reverses that.** A EUR450.8M expansion with a European defence and intelligence customer (November 2026) is not in Q3 RPO or backlog; management expects year-end backlog "well north of $1 billion". Revenue is immaterial in FY27, grows in FY28 and again in FY29 [R/G]. (`000119312526493171/pl-ex99_1.htm`; https://stockanalysis.com/stocks/pl/transcripts/744136-q3-2027/)
3. **Reported revenue fell sequentially in Q3** (116.1M to 107.1M) because Q2 held 14.1M of point-in-time revenue, mainly an early Swedish satellite handover. Over-time revenue rose 102.0M to 106.5M (+4% q/q, +34% y/y) [R, growth I]. (Q3 and Q2 R13)
4. **Growth is a defence story.** Defense & Intelligence was 64% of Q3 revenue and grew 39%. Civil +7%, Commercial +39% [R]. (Q3 R13)
5. **FY27 guide: revenue 430-435M, non-GAAP gross margin 59-60%, adjusted EBITDA 23-28M, capex 100-115M** [G, 2026-12-10]. The revenue top end was cut from 441M, while margin and EBITDA were raised sharply.
6. **Share count: 367.1M basic** (343.6M A + 23.5M B, 2026-12-07) [R]. At 12.82: about 395M with options and warrants (treasury method) and all RSUs, or about 434M if the convertible is treated as shares [I]. (R1, R19, R22, R24)
7. **The convertible is outstanding in full: 460M, 0.50%, October 2030, conversion price 11.95,** capped call to 18.04 [R]. It is slightly in the money at 12.82. There was no early conversion or redemption of the notes; what was redeemed in April 2026 was the public warrants. (R20, R19)
8. **1.5B ATM filed 2026-06-05; only 122.4M used** (3,782,460 shares, about 32.36 gross), none in Q3. About 1.38B of capacity remains [R, remainder I]. Full use at today's price would be about 107M shares, or 29% of basic [I].
9. **Cash 784.6M against 460M of notes** [R]. 9M free cash flow was about -50.8M [I]; company "adjusted" FCF was -34.7M [R]. Management says FY27 adjusted FCF could reach nine figures, which requires about +135M in Q4 alone, driven by contract milestone payments [G/I].
10. **The 51.40 (28 May) to 12.82 fall is mostly multiple compression.** Largest single day: 5 June, -26% (43.53 to 32.22), the day after results and the day the ATM was filed. SpaceX listed on 12 June and the space group derated through November. (Section J)

## MISSING

| Item | What was tried |
|---|---|
| Revenue split: data licences vs satellite services | Not disclosed. 10-Q R13, 10-K R15 region, four call transcripts. Best proxy is point-in-time revenue, which excludes services recognised over time |
| Satellite services gross margin and capex per contract | Not disclosed. Q4 FY26 and Q3 FY26 calls say only that it diluted gross margin |
| Capex split by fleet (Pelican / Tanager / Owl), unit cost per satellite | Not disclosed; the Q4 FY26 call gave no split; web search found nothing reliable |
| Unit price, customer ACV in dollars | Not disclosed |
| US government share of revenue | Not disclosed. All US customers together, business included: $98.7M in FY24, $109.9M in FY25, $123.9M in FY26 [R] ([10-K R51](https://www.sec.gov/Archives/edgar/data/1836833/000119312526119957/R51.htm), read 26 Dec 2026). An earlier version of this row missed that page |
| Value of Swedish contract | "Low nine-figure" only |
| Customer count after January 2026 | Company stopped reporting it |
| Customer count and NDR for Q1 and Q2 FY26; NDR for FY25 interims | Not in the releases; those transcripts not opened |
| MD&A text of all three FY27 10-Qs (cost-of-revenue drivers) | WebFetch text ends at about 45-48k characters, before the MD&A; retried with an offset. Q1 was not attempted beyond its R-pages |
| Beneficial ownership table, May 2026 proxy | Not found in either part of the page read. Marshall from 13D/A instead; Schingler and institutions missing |
| Investor Day October 2025 deck and transcript | PDF over the 10MB fetch limit; Seeking Alpha returned 403. Only a third-party summary (quartr) and management's later references. CORRECTION 24 Dec 2026: the deck was later opened from its download address, and the Investor Day figures in model.py come from it |
| Settlement amounts (Delaware class action, earnout dispute) | Not disclosed; inferred total only (section F) |
| Suncatcher contract value | Not disclosed; funding received to date is disclosed |
| Outcome of the 2026-12-10 Delaware settlement hearing | Not in the 10-Q; not searched further |
| FY27 NRO / EOCL appropriation and Planet's current EOCL status | Search returned 2025 articles only |
| Novaspace 2025 press release | Page did not load; an ESA-hosted Novaspace deck was used |

## A. Segments

One operating and one reportable segment; no segment profit exists (10-K R14). No re-segmentation found. Below, USD thousand [R]; Q4 columns are 10-K less nine months [I].

| Customer type | FY24 | FY25 | FY26 | 9M FY26 | 9M FY27 |
|---|---|---|---|---|---|
| Civil Government | 60,600 | 71,887 | 71,910 | 51,534 | 53,840 |
| Commercial | 65,541 | 56,184 | 55,585 | 41,450 | 52,307 |
| Defense & Intelligence | 94,555 | 116,281 | 180,232 | 127,921 | 211,125 |
| Total | 220,696 | 244,352 | 307,727 | 220,905 | 317,272 |

| Quarter | Civil | Commercial | D&I | N. America | APJ | EMEA | LatAm | Total |
|---|---|---|---|---|---|---|---|---|
| Q1 FY25 | 18,049 | 12,777 | 29,614 | 32,713 | 11,142 | 13,694 | 2,891 | 60,440 |
| Q2 FY25 | 17,179 | 14,232 | 29,681 | 30,797 | 10,298 | 17,226 | 2,771 | 61,092 |
| Q3 FY25 | 18,552 | 14,173 | 28,541 | 27,038 | 10,334 | 20,011 | 3,883 | 61,266 |
| Q4 FY25 [I] | 17,424 | 15,002 | 29,128 | 28,802 | 10,628 | 19,154 | 2,970 | 61,554 |
| Q1 FY26 | 16,280 | 13,338 | 36,647 | 29,533 | 15,307 | 18,849 | 2,576 | 66,265 |
| Q2 FY26 | 16,426 | 15,051 | 41,909 | 31,093 | 16,150 | 23,467 | 2,676 | 73,386 |
| Q3 FY26 | 18,828 | 13,061 | 49,365 | 35,148 | 14,324 | 27,613 | 4,169 | 81,254 |
| Q4 FY26 [I] | 20,376 | 14,135 | 52,311 | 36,236 | 14,032 | 33,746 | 2,808 | 86,822 |
| Q1 FY27 | 16,169 | 16,595 | 61,386 | 37,037 | 19,307 | 35,053 | 2,753 | 94,150 |
| Q2 FY27 | 17,498 | 17,559 | 80,995 | 39,015 | 19,094 | 55,200 | 2,743 | 116,052 |
| Q3 FY27 | 20,173 | 18,153 | 68,744 | 37,890 | 24,005 | 40,494 | 4,681 | 107,070 |

Fiscal-year regions (NAM / APJ / EMEA / LatAm): FY24 113,526 / 37,434 / 60,176 / 9,560; FY25 119,350 / 42,401 / 70,085 / 12,516; FY26 132,010 / 59,813 / 103,674 / 12,230.
Note: the 9M FY25 comparative differs by 683k between Civil and D&I from the sum of the three quarters, so a small reclassification sits in Q4 FY25.
Sources: 10-K R51, R53; Q3/Q2/Q1 FY27 R13; `000119312525314295/R13.htm`; `000183683325000104/R11.htm`; `000183683325000063/R11.htm`

**Recognition model (USD thousand):** point-in-time Q1 FY27 1,841 [I], Q2 14,075, Q3 523; prior-year Q2 830, Q3 1,677 [R]. Satellites sold to customers are generally recognised at a point in time on customer acceptance; operations and engineering over time; some contracts use cost-to-cost (Q3 R26). This makes satellite services revenue lumpy.

## B. Drivers

| | RPO $M | 12m % | 24m % | Backlog $M | 12m % | 24m % | Customers | NDR % (incl. winbacks) | Recurring ACV % |
|---|---|---|---|---|---|---|---|---|---|
| FY24 end | 132.6 | n/a | n/a | 242.4 | 67 | 85 | 1,018 | 101 (103) | 93 |
| Q1 FY25 | 124.9 | 81 | - | 219.8 | 64 | - | 1,031 | MISSING | - |
| Q2 FY25 | 112.1 | 78 | 97 | 213.5 | 65 | 87 | 1,012 | MISSING | - |
| Q3 FY25 | 145.9 | 82 | 98 | 232.1 | 70 | 91 | 1,015 | MISSING | - |
| FY25 end | 412.8 | 37 | - | 503.7 | 38 | - | 976 | 106 (108) | 97 |
| Q1 FY26 | 451.9 | 45 | 76 | 527.0 | 45 | 76 | MISSING | MISSING | 97 |
| Q2 FY26 | 690.1 | 32 | 57 | 736.1 | 35 | 59 | MISSING | MISSING | 98 |
| Q3 FY26 | 672.5 | 33 | 59 | 734.5 | 37 | 61 | 910 | 109 (110) | 97 |
| FY26 end | 852.4 | 34 | 65 | 900.4 | 37 | 67 | 897 | 116 (118) | 98 |
| Q1 FY27 | 816.0 | 35 | 66 | 906.1 | 40 | 69 | discontinued | 113 (114) | 99 |
| Q2 FY27 | 753.1 | 46 | 68 | 814.9 | 50 | 70 | discontinued | 109 (110) | 98 |
| Q3 FY27 | 715.4 | 45 | 67 | 778.1 | 49 | 70 | discontinued | 115 (116) | 98 |

- Backlog = RPO plus the cancellable part of contracts. FY25 year-end was 407.5 / 498.5 in the March 2025 release and 412.8 / 503.7 in the 10-K; the 10-K is used.
- **ACV, NDR and recurring % exclude satellite services**; dedicated-capacity contracts on Planet-owned satellites are included. They describe the data business only. (Q2 and Q3 transcripts)
- The 98% "recurring" figure is not the same as long-duration: about 90% of the ACV book was annual or multi-year at Q3 FY27, 94% at Q2, 92% at Q1, 85% at FY26 year end.
- Twelve-month cover: 49% of 778.1M is about 381M; 45% of RPO is about 322M [I]. Neither includes the EUR450.8M contract. FY28 consensus revenue is about 571M.
- Net RPO additions [I]: Q1 57.8M, Q2 53.2M, Q3 69.4M. FX is included, since some contracts are in euros.

Sources: releases `000119312526493171/pl-ex99_1.htm`, `000119312526381874/pl-ex99_1.htm`, `000119312526257401/pl-ex99_1.htm`, `000119312526115951/pl-ex99_1.htm`, `000119312525314160/pl-ex99_1.htm`, `000183683325000103/exhibit991q22026.htm`, `000183683325000062/exhibit991q12026.htm`, `000183683325000039/exhibit991q42025.htm`, `000183683324000117/exhibit991q32025.htm`, `000183683324000101/exhibit991q22025.htm`, `000183683324000061/exhibit991q12025.htm`, `000183683324000030/exhibit991q42024.htm`; 10-K FY25 `000183683325000050/pl-20250131.htm`; transcripts listed in section C.

### Satellite services contracts

| Contract | Value | Date | Structure and timing | Source |
|---|---|---|---|---|
| SKY Perfect JSAT | 230M | 2025-01-29 | Ten Pelicans; build plus operation, about 7 years; Planet may use the fleet's other capacity | `000183683325000017/exhibit991projectjupiterpr.htm`; `000183683325000039/exhibit991q42025.htm` |
| German-government-funded | EUR240M | 2025-07-01 | Dedicated capacity and direct downlink, partly on the JSAT-programme Pelicans, plus PlanetScope and SkySat data; revenue from Jan 2026 over several years | `000183683325000075/exhibit991projectchronospr.htm` |
| Swedish Armed Forces | Low nine figures, exact MISSING | Signed Dec 2025, announced 2026-01-12 | Sweden owns the satellites; first launched May 2026; handover booked in Q2 FY27 | `000119312526009922/pl-ex99_1.htm`; Q2 transcript |
| European D&I customer expansion | EUR450.8M | Nov 2026 | Dedicated capacity, data and analytics on existing, planned and incremental satellites; term mapped to satellite life; early cash milestones | `000119312526493171/pl-ex99_1.htm`, `pl-ex99_2.htm`; Q3 transcript |
| Germany civil tender | Max EUR25M incl. options | Aug 2026 | Dedicated capacity, 5 years | `000119312526381874/pl-ex99_1.htm` |

- The November customer is unnamed. The release says the original contract was a seven-figure one-year deal signed in June and expanded; ex99.2 calls it the first major renewal and expansion of a satellite services contract. These two descriptions are hard to reconcile, so do not name the customer.
- **Capex and margin profile:** contracts "generally provide upfront capital" matched to procurement (Q4 FY26 call). Management blamed satellite services for the fall in non-GAAP gross margin from 65% (Q4 FY25) to 57% (Q4 FY26). No contract-level margin is disclosed.
- **Pipeline (management claim):** over 4B identified, about 1B near-term (Q2 FY27 call). This is not backlog.

Other notable awards: NGA AAMOR 21.9M one-year extension and US Navy 7.5M six-month renewal (Q1 FY27 release); NGA Global Monitoring Service 8M (Q2 release); NRO baseline 13.2M to June 2026, NASA CSDA 13.5M, NGA Luno B 12.8M (Q3 FY26 release).

### US government orders in the public record (added 26 December 2026)
Government years run October to September. Source: [USAspending](https://www.usaspending.gov/search) and [FPDS](https://www.fpds.gov/ezsearch/search.do?s=FPDS&indexName=awardfull&templateName=1.5.3&q=HQ00342490002+9700+), read 26 Dec 2026.

| $M committed | 2024 | 2025 | 2026 | 2027 so far |
|---|---|---|---|---|
| NASA | 0.0 | 33.5 | 9.6 | 14.5 |
| Navy | 6.5 | 16.2 | 7.5 | 0.0 |
| Pentagon research office (HQ00342490002) | not checked | 10.2 | 3.5 | 0.0 |
| Total, from `screen/frontier/government.md` | 7.1 | 60.0 | 21.8 | 14.6 |

- **Most of the fall is timing.** NASA placed two yearly orders inside government year 2025: $20.0M on 25 Nov 2024, and $13.5M on 26 Sep 2025 for service that only began on 25 Nov 2025. The next, $14.5M, came on 24 Nov 2026, just after year 2026 ended. The Navy placed two main orders in 2025 (Dec 2024 and Sep 2025) and one in 2026.
- **By year of service** the main NASA order went 20.0, then 13.5 (down a third), then 14.5. In September 2026 NASA added three one-year orders worth 8.7 together. The Navy pays about 7.5 for each short renewal.
- **The record is not the whole.** I found no NGA or NRO orders in it, though the company reports them (21.9 and 13.2 above).
- **It does not track sales.** US revenue rose 11% in FY25 and 13% in FY26 (10-K R51), while the public record went from 7.1 to 60.0. North American revenue rose 19% in nine months of FY27 and 8% in the third quarter (table in section A).

### Fleet
- 700+ satellites on 41 launches to date; Pelican-12 (30cm-class capable) launched October 2026; ten high-resolution Pelicans were on orbit in July 2026 (Q2 and Q3 releases).
- Berlin plant scalable to 60 satellites a year; over 60 satellites planned for launch next year (Q3 release and call) [G].
- Owl (1m-class, near-daily): tech demo slated for late 2026, fleet "over the following years" (https://www.planet.com/pulse/introducing-owl-planet-s-most-advanced-satellite-mission-yet/). The Q3 call did not mention it and I found no report of a launch.
- Satellites are depreciated over 2.5 to 9 years (10-K R14).

## C. Guidance and record

| Issued | FY27 revenue | Non-GAAP GM | Adj. EBITDA | Capex |
|---|---|---|---|---|
| 2026-03-19 | 415-440M | 50-52% | 0-10M | 80-95M |
| 2026-06-04 | 425-441M | 52-54% | 0-10M | 80-95M |
| 2026-09-03 | 430-441M | 55-57% | 3-10M | 100-115M |
| 2026-12-10 | 430-435M | 59-60% | 23-28M | 100-115M |

Q4 FY27: revenue 113-118M, non-GAAP GM 59-61%, adjusted EBITDA 1-6M, capex 23-38M.

| Quarter | Revenue guide | Actual | Adj. EBITDA guide | Actual |
|---|---|---|---|---|
| Q1 FY26 | 61-63M | 66.3M | -3 to -2M | 1.2M |
| Q2 FY26 | 65-67M | 73.4M | -4 to -2M | 6.4M |
| Q3 FY26 | 71-74M | 81.3M | -4 to 0M | 5.6M |
| Q4 FY26 | 76-80M | 86.8M | -7 to -5M | 2.3M |
| Q1 FY27 | 87-91M | 94.2M | -6 to -3M | -1.0M |
| Q2 FY27 | 102-107M | 116.1M | 0 to 5M | 13.9M |
| Q3 FY27 | 101-105M | 107.1M | -6 to -1M | 9.3M |

- Seven straight beats above the top of both ranges. FY26 began at 260-280M and ended at 307.7M. Capex ran the other way: FY26 began at 50-65M and ended at 81.5M; FY27 was raised by 20M.
- Why the FY27 top end was cut: timing of converting backlog; some satellite services milestones can slip "a month or 2"; and some data contracts moved into integrated solutions. The CFO called it timing, not run rate.
- **Long-term targets [G]:** adjusted EBITDA margin 25%+, gross margin north of 60% depending on mix, Rule of 40 in FY28 and beyond (Q2 and Q3 calls). A quartr summary of the October 2025 Investor Day gives revenue growth 20%+, GM 60%+, opex below 50% of revenue (https://quartr.com/events/planet-labs-pbc-pl-investor-day-2025_ojoJzZSK) [S]. No numeric FY28 guide exists.

| Consensus [C] | FY27 | FY28 | FY29 | FY30 |
|---|---|---|---|---|
| Revenue, FMP (analysts) | 434.3M (8) | 571.4M (10) | 733.2M (9) | 842.7M (4) |
| Revenue, S&P via stockanalysis | 433.8M (11) | 571.0M | paywalled | paywalled |

FMP EBITDA and EPS lines look model-generated (FY27 EBITDA 48.0M against a 23-28M guide), so do not use them. Price targets: S&P mean 25.46, range 13-50, 14 analysts (https://stockanalysis.com/stocks/pl/forecast/); FMP mean 28.22. After Q3, Morgan Stanley went to 18 and Barclays to 13.

Transcripts: Q3 FY27 https://stockanalysis.com/stocks/pl/transcripts/744136-q3-2027/ and https://www.fool.com/earnings/call-transcripts/2026/12/11/planet-labs-pl-q3-2027-earnings-call-transcript/ ; Q2 https://stockanalysis.com/stocks/pl/transcripts/686059-q2-2027/ ; Q1 https://stockanalysis.com/stocks/pl/transcripts/609898-q1-2027/ ; Q4 FY26 https://www.fool.com/earnings/call-transcripts/2026/03/19/planet-labs-pl-q4-2026-earnings-call-transcript/ ; Q3 FY26 https://www.fool.com/earnings/call-transcripts/2025/12/10/planet-labs-pl-q3-2026-earnings-call-transcript/

## D. Capital structure (2026-10-31 unless stated)

| Instrument | Amount | Terms | Source |
|---|---|---|---|
| Class A (1 vote) | 343,610,113 | at 2026-12-07 | Q3 R1 |
| Class B (20 votes) | 23,493,796 | at 2026-12-07; about 57.8% of votes [I] | Q3 R1 |
| Options | 13,204,299 | average strike 5.84, all vested, 3.7 years left | Q3 R22 |
| RSUs | 20,634,054 | unrecognised cost 135.3M over 2.1 years | Q3 R22 |
| PSUs | 8,533 | | Q3 R24 |
| Other warrants | 1,065,594 | strike 9.38, 3.4 years left | Q3 R19 |
| Public and private placement warrants | 0 | see below | Q3 R19 |
| Convertible notes | 460.0M | 0.50%, due 2030-10-15, 83.6715 per 1,000 = 11.95; 38,488,890 shares | Q3 R20, R24 |

**Convertible.** Issued 2025-09-12. Not redeemable before 2028-10-20, then only if the stock is at 130% of the conversion price. Holders could convert from 2026-05-01 to 2026-10-31 because the 130% price test (about 15.54) was met at April and July quarter ends; it was not met at 31 October, so the notes are not convertible from 1 November 2026 to 31 January 2027. No conversions are reported, and carrying value (448.9M) plus unamortised costs (11.1M) still equals 460M. Settlement may be cash, shares or both. Capped call cost 39.6M, cap 18.04. No financial covenant or default noted. (Q3, Q2, Q1 R20)

**January-February 2026 8-Ks (items 3.02, 3.03, 8.01).** These were merger earnouts, not a financing. Stock closing above 15, 17, 19 and 21 for 20 of 30 days released the four tranches:

| Date | Trigger | Class A | Class B | Source |
|---|---|---|---|---|
| 2026-01-13 | 15 and 17 | 10,286,172 | 1,168,104 | `000119312526014326/pl-20260113.htm` |
| 2026-01-21 | 19 | 5,133,294 | 584,052 | `000119312526020587/pl-20260121.htm` |
| 2026-02-03 | 21 | 5,171,222 | 584,054 | `000119312526038075/pl-20260203.htm` |

Total 22.9M shares, no cash received. The filings state no further contingent consideration is due. All 862,500 sponsor earnout shares and 2,966,667 sponsor warrants also vested. Item 3.03 only cross-references the Class B issue.

**Warrants.** Redemption announced 2026-03-27, completed 2026-04-27. 9,374,075 public warrants exercised at 11.50 for 107.8M; 71,310 redeemed at 0.01. Private warrants were exercised cashless for 1,715,183 shares. The warrant revaluation charge (106.5M in 9M FY27, 122.6M in Q4 FY26) is therefore gone from Q2 FY27 onward. (Q3 R19, R4)

**June 2026 S-3ASR and 424B5.** An at-the-market programme of up to 1.5B, 14 sales agents, commission up to 2%, with range-forward capability through Goldman Sachs and Citibank. Not a fixed-size offering. Sold 3,782,460 shares in Q2 for 122.4M gross, average net 31.95. None in Q3; no range forwards entered. (`000114036126024109/ef20075554_8k.htm`; `000114036126024104/ny20075555x2_424b5.htm`; Q3 R20; Q2 release)

**Subsequent events.** The 10-Q accounting note showed no subsequent-event disclosure (R12); the EUR450.8M contract is in the release.

## E. Deals

| Target | Close | Consideration | Goodwill / intangibles | Revenue |
|---|---|---|---|---|
| Bedrock Research | 2025-11-14 | 6.0M: 5.4M cash, 0.6M holdback, no stock | 3.9M / 2.1M | Immaterial |
| Sinergise | 2023-08-04 | 41.1M: cash 8.6M, stock 21.6M (6,745,438 shares), escrow 10.8M | 25.0M / 14.1M | 5.7M to Jan 2024 |
| Salo Sciences | 2023-01-03 | 11.8M: cash 3.8M, contingent 8.0M | 9.5M / 3.1M | Immaterial |

No pending deal found. Growth in FY26 and FY27 is effectively all organic [I]. Management said on the Q3 call it could buy into new modalities or adjacent areas; the ATM prospectus names acquisitions as a use of proceeds. (10-K R17)

## F. Costs, capex, tax

| USD thousand, ex D&A and SBC | FY24 | FY25 | FY26 | 9M FY26 | 9M FY27 | Q3 FY27 |
|---|---|---|---|---|---|---|
| Cost of revenue | 62,435 | 63,696 | 94,138 | 64,727 | 106,994 | 34,068 |
| R&D | 83,377 | 73,883 | 80,251 | 57,021 | 82,359 | 29,122 |
| S&M | 73,167 | 63,852 | 63,591 | 46,356 | 56,689 | 18,590 |
| G&A | 57,001 | 53,548 | 54,252 | 39,579 | 49,082 | 16,038 |
| D&A | 47,639 | 45,637 | 41,825 | 31,612 | 32,844 | 10,868 |
| SBC, net | 57,132 | 48,485 | 54,995 | 39,471 | 49,479 | 15,958 |
| Certain litigation | 0 | 799 | 11,189 | 1,190 | 10,348 | 4,548 |

SBC gross by line, Q3 FY27 / 9M FY27: cost of revenue 1,908 / 5,684; R&D 6,708 / 19,643; S&M 2,679 / 8,591; G&A 5,743 / 17,993; capitalised -1,080 / -2,432. (10-K R105, R27; Q3 R25, R22)

| Gross margin | Q3 FY25 | Q4 FY25 | Q1 FY26 | Q2 FY26 | Q3 FY26 | Q4 FY26 | Q1 FY27 | Q2 FY27 | Q3 FY27 |
|---|---|---|---|---|---|---|---|---|---|
| GAAP | 61% | 62% | 55% | 58% | 57% | 54% | 54% | 57% | 58% |
| Non-GAAP | 64% | 65% | 59% | 61% | 60% | 57% | 56% | 59% | 61% |

Drivers named by management: satellite services mix, partner (AI solution) fees, infrastructure optimisation, one-to-many data scale.

**Capex incl. capitalised software:** FY24 42.4M, FY25 49.6M, FY26 81.5M; Q1-Q3 FY27 about 18.0M, 29.1M, 30.8M. Stated drivers: Pelican procurement, Owl, San Francisco and Berlin capacity, long-lead items and launch deposits. Fleet split MISSING. Satellites in process rose to 99.0M from 79.1M (Q3 R15). Satellites built for sale go through inventory (15.7M), not capex [I].

**Cash flow.** 9M CFO fell to 27.1M from 113.7M, mainly because deferred revenue added only 17.8M against 96.6M a year earlier (R7). Upfront customer payments, not margins, drove FY26's 52.9M of FCF.

**One-offs.** Litigation accrual went 12.5M (Jan) > 11.0M (Jul) > nil (Oct). Adjusted less computed FCF implies about 16M of settlement payments in 9M [I]. FY26 included a 5.5M insurance gain (10-K R22).

**Tax (2026-01-31):** federal NOL 967.3M (259.2M expires through 2038, 708.1M indefinite, 80% limit); state 603.6M; foreign 2.1M; federal R&D credits 41.9M, California 24.4M. The filing says an "insignificant amount" may be limited under section 382. Valuation allowance 345.8M. Cash tax is on foreign earnings: 2.6M expense in 9M. IRS is auditing the January 2024 year. (10-K R28; Q3 R23)

**Commitments.** Google hosting: 4.4M for the rest of FY27 and 33.4M in FY28, ending 2028-01-31. Launch: 1.5M (Q3 R18). Operating lease liabilities rose to 48.5M from 15.6M at January (R2).

## G. Concentration and geography

- Customers above 10% of revenue: Q3 FY27 17% and 10%; 9M FY27 14%, 10%, 10%; FY26 13% and 12%; FY25 19%; FY24 21%. Unnamed. Receivables: 24% and 10% at October (Q3 R12; 10-K R14).
- Government (Civil plus D&I) was 83% of Q3 and 9M FY27 revenue, 82% of FY26 and 70% of FY24 [I].
- Q3 regions: EMEA 38%, North America 35%, APJ 22%, LatAm 4%. EMEA passed North America in Q2 FY27 [I].
- Named programmes: NGA Luno B / AAMOR, NRO EOCL, US Navy, DIU, NASA CSDA, NATO, German BKG, Brasil MAIS. NASA reductions held civil flat in Q1; Norway's NICFI contract ended in FY26.

## H. Management and governance

- **CEO William Marshall**, co-founder, CEO since 2011, also chair. **CFO Ashley Johnson**, CFO since February 2020, President and CFO since March 2024. Co-founder Robert Schingler is Chief Strategy Officer and a director.
- FY26 pay: Marshall 4.63M, Johnson 2.54M, mostly stock. Bonus: 60% GAAP revenue, 40% adjusted EBITDA; paid at 125%. GAAP revenue as a metric rewards satellite handovers as much as data [I].
- **Dual class.** Class B carries 20 votes, about 57.8% of votes [I]. Marshall's 13D/A implies 11,162,845 Class B, near half.
- Staggered board of nine; classified terms. KPMG replaced Ernst & Young (dismissed April 2024). The June 2026 10-K/A only added omitted 10b5-1 disclosures and an exhibit; no restatement. No material weakness seen in the parts read, but the controls section itself was not reached.
- (`000119312526241945/pl-20260527.htm`; `000114036126001365/primary_doc.xml`; `000119312526258284/pl-20260131.htm`)

**Google.** 35,248,893 Class A at 2026-10-31, 10.3% of Class A [I]. It is also a supplier: hosting cost 24.2M in 9M FY27, 26.0M in FY26. And a customer of R&D: Project Suncatcher (October 2025 agreement) funding is recorded as a **reduction of R&D, not revenue**: 9.7M in 9M FY27, 4.9M in Q3, 9.5M received to date. Without it Q3 R&D would have been 41.6M rather than 36.7M [I], offset by equal programme cost. The first prototype flew on Transporter-18 around 30 September 2026; the original plan was two satellites by early 2027. No launch orders placed by Google with Planet were found. (Q3 R17, R21; 10-K R26; https://www.planet.com/pulse/planet-to-build-and-operate-advanced-space-platform-for-project-suncatcher-moonshot/)

**Insider transactions, 2025-12-24 to 2026-12-24** (FMP Form 4 feed, code S): 1.73M shares sold for about 44.5M; no open-market purchases.

| Seller | Shares | About $M | 10b5-1 status checked |
|---|---|---|---|
| Marshall (CEO) | 600,000 | 16.1 | April and July: plan of 2025-07-12. December 2025 not opened |
| Johnson (CFO) | 572,086 | 15.1 | January (150,731 at about 27) and April (200,000 at about 35) **not flagged as plan sales**; July and December: plan of 2026-04-23 |
| Schingler (CSO) | 341,539 | 7.9 | Not opened |
| Five directors | 217,430 | 5.4 | Not opened |

(`000119312526144100/ownership.xml`, `000183683326000015/ownership.xml`, `000119312526147722/ownership.xml`, `000189846826000004/ownership.xml`, `000157285426000003/ownership.xml`, `000119312526505050/ownership.xml`). Tax-withholding dispositions (code F) and gifts are excluded.

## I. Industry

- Commercial Earth-observation data and services: about 5B in 2024, over 8B by 2033, roughly 5% a year [S, Novaspace, 2024-11-27] (https://satellitemarkets.com/market-trends/commercial-earth-observation-market-reach-us-8-billion-2033).
- EO satellites 2024-2034: 152.1B manufacturing and 47.3B launch revenue [S, Novaspace 2025] (https://philab.esa.int/wp-content/uploads/sites/3/2026/06/01_novaspace.pdf). Planet's growth depends far more on this sovereign hardware pool than on the slow-growing data market [I].
- Competitors named in the 10-K: Airbus, Vantor (formerly Maxar Intelligence), Intuitive Machines, BlackSky, Satellogic, CG Satellite.
- BlackSky Q3 2026: revenue 42.8M (+118%), adjusted EBITDA margin 29.9%, 2026 guide 140-150M (https://www.sec.gov/Archives/edgar/data/0001753539/000175353926000154/exhibit991-blackskyq32026e.htm). It is smaller but currently growing faster and at a higher margin.
- ICEYE: over EUR250M 2025 revenue and EUR1.5B backlog, unaudited, from a search summary only [S, weak].
- Management puts its share of the EO market below 5% excluding satellite services (Q2 call). List prices: MISSING.

## J. Why the stock fell, and the two cases

52-week high 51.76 intraday; low 9.71 (https://www.fool.com/investing/2026/12/11/why-planet-labs-stock-just-crashed/). Closes from FMP.

| Date | Move | Event |
|---|---|---|
| 2026-05-28 | Peak close 51.40 | Run-up in space stocks before the SpaceX IPO |
| 2026-06-03 | 48.09 to 43.13 | No company event identified |
| 2026-06-05 | 43.53 to 32.22, -26% | Q1 results the evening before (beat, guide raised); 1.5B ATM filed that morning; sector selling, rate fears |
| 2026-06-12 | 34.17 to 31.15, -9% | SpaceX first trading day |
| 2026-07-06 to 07-16 | 30.86 to 22.09 | Sector reversal after the IPO; insider sales 10 July. The 07-16 drop (-11%) has no confirmed cause |
| 2026-09-03 to 09-04 | 19.99 to 18.12 | Q2 beat, but Q3 guide of 101-105M implied a sequential fall |
| 2026-10-06 to 11-20 | 18.57 to 10.53, -43% | Sector derating: rival, Neutron-delay and peer-miss headlines; broad tech sell-off in November. No company event found |
| 2026-12-11 | 12.36 to 11.85, -4% (about -17% after hours) | Q4 revenue guide 113-118M vs about 123.5M expected; backlog down; cash burn |

Sources: https://www.fool.com/investing/2026/06/05/why-planet-labs-stock-is-plummeting-today/ ; https://www.fool.com/investing/2026/06/12/why-planet-labs-stock-crashed-today/ ; https://www.trefis.com/stock/pl/articles2/619648/why-did-planet-labs-stock-fall/2026-10-21 ; https://247wallst.com/investing/2026/11/17/planet-labs-has-shed-70-over-6-months-two-highly-respected-wall-street-teams-expect-gains-exceeding-250/ ; https://247wallst.com/investing/2026/12/11/planet-labs-stock-plunges-17-despite-beating-estimates/ [all S]. October-November causes rest partly on FMP headline summaries.

**Bull case.** Revenue grew 44% in 9M with seven straight beats. Four large satellite services contracts in two years add up to roughly 1B or more [I, Swedish value and FX approximate], the latest being an expansion by an existing customer. Customers fund much of the build through early payments, and Planet can resell spare capacity. Over-time revenue is up 34%, commercial has turned from decline to 39% growth, NDR is 115%, non-GAAP gross margin is back at 61% and guided EBITDA rose from 0-10M to 23-28M. Net cash is about 325M before leases [I], so the ATM is optional at these prices.

**Bear case.** Without one contract signed in November, backlog would have fallen 14% in nine months. New orders ran at 0.57x of revenue. The mix is moving from high-margin recurring data toward lumpy, capital-heavy hardware whose margin the company will not disclose, while the customer count has been discontinued and the headline retention metrics leave satellite services out. FCF turned negative and the full-year promise rests on one quarter's milestone receipts. Government is 83% of revenue. GAAP operating loss was 70.5M in 9M. The fleet needs replacing every few years. The 1.5B ATM hangs over the stock, insiders sold 44M with no purchases, and BlackSky has a higher EBITDA margin on a fraction of the revenue.

**Short-seller reports, litigation, going concern.** No short report found in search. Going-concern language: none; management states liquidity suffices for 12 months (10-K). Delaware class action over the dMY IV merger: settled, final hearing was set for 2026-12-10; Planet indemnifies the defendants. Acquisition earnout arbitration settled 2026-05-11 and paid. Short interest 37.3M shares, 12.2% of float (https://stockanalysis.com/stocks/pl/statistics/).

## K. Catalysts

| When | Event | What it could change |
|---|---|---|
| Mid-January 2027 | Delaware settlement distribution (Q3 R18) | Closes the matter |
| Upcoming, date MISSING | Transporter-19: Pelican-13 and -14, Tanager-3, 12 SuperDoves; shipped by 2026-12-18 (Business Wire headline via FMP) | Capacity for sovereign contracts |
| 2027-01-31 | Quarter end; convertible price test resets (needs about 15.54 for 20 of 30 days) | Holder conversion right |
| About March 2027 (prior year 19 March) | Q4 results, first FY28 guide | Backlog above 1B? Nine-figure FCF? The key test |
| Overdue or early 2027 | Owl tech demo | Validates the 1m daily fleet and pricing |
| 2027 | First Berlin-built Pelican on Isar Spectrum; over 60 satellites to launch; second Suncatcher satellite | Execution and capex |
| Late 2027 | First Exolaunch H3 launches | Launch diversification |
| 2028-01-31 | Google hosting contract ends (33.4M minimum in FY28) | Cost of revenue reset, either way |
| 2028-10-20 | Convertible callable if stock at 130% | Forced conversion |

## L. Unit economics

- Contract value per satellite: JSAT 230M for ten Pelicans = 23M each over about 7 years, including operations [I]. Not a unit cost; cost MISSING.
- Non-GAAP gross margin 61% is blended. Incremental 9M gross margin was 55% GAAP (53.1M on 96.4M of added revenue) [I].
- 9M cost of revenue ex D&A and SBC rose 65% against revenue growth of 44% [I], consistent with lower-margin satellite services and partner costs.
- Google hosting was 7.4M of Q3 cost of revenue, 6.9% of revenue, down from 11.7% for FY24 [I].
- S&M ex D&A and SBC: 17.4% of Q3 revenue against 26.1% in FY25 [I].
- Customer acquisition cost, payback and churn: MISSING.
