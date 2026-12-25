# Allogene Therapeutics (ALLO): research dossier

As of 2026-12-24, prices at that day's close ($0.747). USD unless stated. Labels: reported, guidance, consensus, inference (mine), secondary (press, transcripts read on a data site, or a data vendor).
Statements line by line are in `processed/accounts.csv` (from [XBRL][xb]; its links point to the filing each figure came from). Model inputs, one per row, are in `processed/facts.csv`. Rows about others start with `NOT ALLO` in the note column.

**Words used**

- LBCL: large B-cell lymphoma, a fast blood cancer. R-CHOP: the usual first treatment.
- CAR-T: immune cells changed to attack cancer. Yescarta and Breyanzi are made from each patient's own cells. Allogene makes them in batches from donors.
- Cema-cel: Allogene's lead cells. They aim at CD19, a marker on B-cells. ALPHA3 is the main trial.
- MRD: traces of tumour DNA left in blood after treatment. "Test positive" means traces were found.
- EFS: time until relapse, new treatment or death. It is the main goal of ALPHA3.
- Hazard ratio: 0.5 means half the risk. IPI: a 0 to 5 risk score.
- CRS and ICANS: immune storm and nerve toxicity, the usual CAR-T side effects.

## Ten facts that matter most for valuation

1. **The famous result is 24 patients and is not a cure result.** Tumour DNA cleared in 7 of 12 treated and 2 of 12 watched. A two-sided test gives p = 0.089 (my sum), so chance is not ruled out. The company printed no p-value. [8-K][fut]
2. **Nobody outside knows who relapsed.** Relapse and survival are still blinded, and management has no plan for another update on DNA clearance before the mid-2027 look. [8-K][fut] ; [April call][apr] (secondary)
3. **Enrolment must run several times faster.** The first 24 counted patients took about 20 months, leaving out an arm that was dropped, whose size is unknown. About 196 more are needed by the end of 2027, or about 10 a month. No enrolment count has been given. (inference) [10-Q][q] ; [3Q call][q3c]
4. **The older proof used a drug that has been dropped.** All 33 comparable patients had ALLO-647 with the cells. A patient later died from an infection tied to that drug. The new plan has only the 24-patient result behind it. [Paper][jco] ; [August 2025][aug]
5. **Durability was weaker than patient-made cells.** 42% complete response, and 24% still in complete response at a year. Yescarta had 58% complete response in its first trial. Different trials, so a rough guide only. [Paper][jco] ; [ZUMA-1][z1]
6. **The new first treatments attack the same patients.** Epkinly with R-CHOP cut progression risk by half (hazard ratio 0.49). Fewer relapses mean fewer test-positive patients. Management guesses 5% to 10% fewer. [OncLive][epc] (secondary) ; [Jefferies talk][jef] (secondary)
7. **The company is worth less than its cash.** $259m of market value against $389m of cash and investments, or $312m after leases. [10-Q balance sheet][bs] ; [Price][px]
8. **The cash is said to last into the first quarter of 2029.** The main result is due mid-2028, then a filing, then "at least a year, if not 18 months" of review. So cash runs out before a likely first sale. More shares look certain. [10-Q][q] ; [Citi talk][cit26] (secondary)
9. **The stock has closed under $1 since 10 November.** 22 December was the 30th trading day in a row, the usual trigger for a Nasdaq warning. No filing mentions a warning or a reverse split. (inference) [Price][px]
10. **TPG left; insiders bought.** TPG sold all 18.7m shares at $1.55 on 28 September. On 21 December ten insiders bought $1.83m of new shares from the company at $0.789. [TPG filing][tpg] ; [Form 4, Belldegrun][f4b]

## MISSING

| Item | What was tried |
|---|---|
| Patients enrolled in ALPHA3, and number screened | 10-Q, seven call transcripts, registry. Management will not say |
| Relapses, deaths or later DNA tests in the first 24 | 8-K, April call. Blinded or not shared |
| Number of patients in the dropped arm | August 2025 8-K and call |
| Exact share of error spent at the early look, and events needed | UBS and Piper talks: only "on the high end" and "in the ballpark" |
| Written FDA agreement on the main goal | Only management's word. No special protocol assessment found |
| Company's step-by-step patient count, and split by region | December release, April call, two deck summaries. Only totals |
| Whether the 14,000 already allows for patients never tested | Not stated |
| Cost per dose from a filing | The 10-K says it cannot be reliably estimated. A March deck summary says under $10,000 to $20,000 |
| Price after discounts | No company figure. Medicare payment used as a guide |
| Arbor licence payments | 10-K and one search. Not disclosed |
| Exact Servier US royalty | 10-K says "low tens to mid-teens" only |
| CIRM grant liability on its own | Only a combined line of $12.2m |
| Patent expiry years for cema-cel | 10-K, first 300,000 characters of 526,000 |
| Permanent finance chief | None named by 24 December |
| Nasdaq warning | No 8-K up to 22 December; one search |
| Columvi sales for 2024 and 2025 | Roche 2025 release does not list it; two searches |
| Breyanzi TRANSFORM long follow-up paper | Journal page not opened. Search summary only |
| Success rates for donor cells alone | Three studies read. None separates them |
| European filing plan agreed with regulators | Piper talk: still under discussion |
| An old restatement of accounts | A Nasdaq.com page title mentions one. The page returned 503 |

**Seen only in search summaries, not opened, so not in facts.csv:** Breyanzi TRANSFORM event-free at 36 months 46% against 19%; tafasitamab plus lenalidomide with R-CHOP hazard ratio 0.75 ([ASCO Post][front]); about 77,000 new cases in seven large countries in 2024, about 32,300 in the US ([DelveInsight][delv]); making one patient-made dose costs about $170,000 to $220,000 (KPMG); Natera paid $275m upfront for Foresight; Columvi refused by the FDA for second line in July 2025. Fierce Biotech refused two pages (403), so they were left.

## A. Segments

One segment, no product sales. The only recent revenue is $4.6m in 2Q26 from ending the Overland licence. No cash came with it. [8-K][ov] ; [XBRL][xb]

| $m | FY2022 | FY2023 | FY2024 | FY2025 | 9M26 |
|---|---|---|---|---|---|
| Revenue | 0.2 | 0.1 | 0.0 | 0.0 | 4.6 |
| R&D | 256.4 | 242.9 | 192.3 | 150.2 | 104.7 |
| G&A | 79.3 | 71.7 | 65.2 | 56.8 | 47.8 |
| Operating loss | (335.5) | (327.7) | (273.2) | (209.3) | (147.8) |
| Net loss | (340.4) | (327.3) | (257.6) | (190.9) | (135.7) |
| Operating cash flow | (220.5) | (237.7) | (200.3) | (149.2) | (81.0) |

| $m | 4Q24 | 1Q25 | 2Q25 | 3Q25 | 4Q25 | 1Q26 | 2Q26 | 3Q26 |
|---|---|---|---|---|---|---|---|---|
| R&D | 45.0 | 50.2 | 40.2 | 31.2 | 28.6 | 32.0 | 30.7 | 41.9 |
| G&A | 15.5 | 15.0 | 14.3 | 13.7 | 13.8 | 14.1 | 20.8 | 12.9 |
| Operating loss | (60.5) | (65.2) | (56.8) | (44.9) | (42.4) | (46.1) | (46.9) | (54.8) |
| Net loss | (59.9) | (59.7) | (50.9) | (41.4) | (38.8) | (42.6) | (42.7) | (50.4) |
| Operating cash flow | (36.7) | (52.9) | (39.0) | (29.7) | (27.6) | (12.9) | (32.0) | (36.1) |

Fourth quarters, and cash flow after each first quarter, are totals less earlier periods. 1Q26 cash flow includes $23.7m released from escrow after a legal win. [XBRL][xb] ; [10-K licences][lic]

## B. Drivers

### B1. The main trial, ALPHA3

| Point | Fact |
|---|---|
| Who | LBCL patients in remission after first treatment whose blood test still shows tumour DNA. Prior CD19 drugs are barred. [Registry][reg] |
| Design | About 220 randomised one to one, cells or watching. It was about 240. A side group of about 140 test-negative patients is only watched. [10-Q][q] |
| Test | Foresight CLARITY, now owned by Natera. Still experimental, so it needs approval too. [10-K][k] |
| Goal | Main: EFS, judged by outside reviewers. Then progression, survival, safety, DNA clearance. [Registry][reg] |
| Size of effect sought | Hazard ratio 0.5. [8-K][fut] |
| What the FDA accepts | Management: EFS "is the endpoint that we have agreed with FDA". Longer survival is not required, but survival must not be shorter. The 10-K still warns that the FDA may not accept a Phase 2 as final proof. [UBS talk][ubs] (secondary) ; [10-K][k] |
| Status | RMAT and Fast Track, July 2026. These speed talks, not proof. [10-Q][q] |
| Sites | Over 85, going to about 100 with Europe in 1H27. [Jefferies talk][jef] (secondary) |
| Dates | Early look mid-2027. Enrolment done end 2027. Main result mid-2028. [10-Q][q] The registry says December 2027. [Registry][reg] |

**The early look is a high bar.** Management says only "overwhelming" benefit counts, with about half the events in hand. [Piper talk][pip] (secondary) ; [UBS talk][ubs] (secondary) By a textbook formula, 80% to 90% power needs about 65 to 87 events. A win at half of those needs a hazard ratio of about 0.35 to 0.41. (inference) So "no early win" in 2027 would not mean failure.

**Enrolment pace (inference).** Trial opened June 2024; the 24 kept patients had day-45 tests by April 2026. That is about 1.2 a month, leaving out the dropped arm, whose size is unknown. Finishing needs about 9.8 a month. In favour: sites went from over 50 to over 85, and Asia only opened in mid-2026. One in four to one in six tested people is positive, so 220 patients need about 880 to 1,320 screened. [August 2025 call][au25] (secondary)

### B2. The April 2026 look, in full

| | Cells (12) | Watched (12) |
|---|---|---|
| Tumour DNA cleared | 7 (58.3%) | 2 (16.7%) |
| Median DNA change, day 45 | -97.7% | +26.6% |
| Advanced stage (III-IV) | 100% | 83.3% |
| Highest risk score (IPI 4-5) | 41.7% | 16.7% |
| Double hit, a high-risk gene change | 50.0% | 16.7% |
| CRS, ICANS, graft-versus-host | 0 | not applicable |
| Infections, none severe | 2 | 2 |
| Other nerve events, none severe | 6 | 1 |

Source: [8-K][fut].

- Difference 41.6 points, against the company's bar of 25 to 30.
- Fisher exact test (inference): one-sided p = 0.045, two-sided p = 0.089.
- The cell arm had sicker patients. That makes the result look better, not worse.
- Two watched patients cleared without treatment. In August 2025 management expected "virtually no" such cases; by March 2026 it modelled about 20%. [August 2025 call][au25] ; [March call][q4c] (both secondary)
- Ten of 12 were treated fully as outpatients. Two short stays, for a heart rhythm problem and chest pain, were judged unrelated. The company reported no serious side effect tied to treatment. Deaths were not reported either way.

**The dropped arm.** On 1 August 2025 the company closed the arm using ALLO-647, which clears the patient's own immune cells. One patient died on day 54 of liver failure from an adenovirus infection. The company blamed ALLO-647, not the cells. DNA clearance was "highly similar" without it. [8-K][aug] A separate trial meant to prove ALLO-647 stopped after two patients. [Registry][exp]

### B3. How long the cells last, against rivals

Different trials and patients. Do not read small gaps.

| Treatment, later-line LBCL | Patients | Response | Complete | How long |
|---|---|---|---|---|
| Cema-cel and its first version | 33 | 58% | 42% | 24% in complete response at 12 months; median response 11.1 months. [Paper][jco] |
| Same, chosen dose plan | 12 | 67% | 58% | 33% at 12 months. [Paper][jco] |
| Yescarta | 101 | 83% | 58% | 42.6% alive at 5 years. [ASCO Post][z1] |
| Breyanzi | 257 | 73% | 53% | Median response 23.1 months; 40.6% free of progression at 2 years. [Abstract][tr] |
| Epkinly | 148 | 61% | 38% | Median response 15.6 months. [FDA][ep] Complete responses last a median 36.1 months. [3-year paper][ep3] |
| Columvi | 132 | not shown | 43% | Median response 18.4 months. [FDA][col] Complete responses last a median 43.4 months. [Pharmacy Times][col5] (secondary) |

- The case for ALPHA3 rests on small tumours: six of six such patients had a complete response. [Paper][jco]
- Safety in the older trials: 24% had CRS, none severe; no ICANS. Severe infection 15%. Two deaths from side effects in patients whose cancer had progressed. [Paper][jco]

### B4. Does a positive blood test really mean relapse?

| Study | Patients | Positive | Free of progression if positive | If negative |
|---|---|---|---|---|
| [Roschewski, JCO 2025][ros] | 137 | 22% | 29% at 2 years | 97% |
| [HOVON-902][hov] | 134 | 17% | 17% at 3 years | 85% |
| [DIRECT, UK][dir] | 155 | 24.5% | 42% at 2 years | 95% |

So about one in three positive patients never relapses soon. Treating them gives cost and risk with no gain.

### B5. Patients by step

| Step | Figure | Label |
|---|---|---|
| New US cases | 5.6 per 100,000 people a year, falling 0.8% a year | [SEER][seer] |
| Relapse after first treatment | About 30% | [10-K][k] |
| Get this blood test today | 10% to 20% | [ASH event][ash] (secondary) |
| Doctors who would test if it changed care | 83% | [ASH event][ash] (secondary) |
| Test positive | 17% to 25% | Table above; [August 2025 call][au25] |
| Too frail | About 10% | One doctor's view, [April call][apr] (secondary) |
| Would be treated | 50% to 70% | Company picture, [December release][ashpr] |
| Eligible patients offered CAR-T today | 15% to 20% | [Jefferies talk][jef] (secondary) |
| Company pool, US and larger Europe | About 14,000 a year | [December release][ashpr] |
| Company sales picture | 7,000 to 10,000 patients, $3.0bn to $4.5bn | "Illustrative", [December release][ashpr] |

**Checks (inference).**
- $6bn over 14,000 is about $429,000 each. In April it was $5bn over 14,700, or $340,000. The market grew because the price did. Patients did not.
- 14,000 positive patients at 17% to 25% positive needs 56,000 to 84,000 people tested each year. That looks like nearly every patient in those countries.
- If 14,000 is before testing, then 75% to 80% tested and 50% to 70% treated gives 5,250 to 7,840 patients, below the company's 7,000 to 10,000. The company does not say which it is.
- The December survey had 152 doctors. The company says it is not a price forecast. [December release][ashpr]

## C. Guidance and record

| Item | Latest | Before |
|---|---|---|
| Cash lasts | "into the first quarter of 2029" [10-Q][q] | Into 1Q28, before the April sale. [March call][q4c] |
| 2026 operating expense, cash | About $165m [3Q release][pr] | About $150m. [March call][q4c] |
| 2026 total operating expense | About $225m, with $35m of share cost [3Q release][pr] | About $210m. [March call][q4c] |

- The $225m implies $72.6m in 4Q26, against $54.8m in 3Q26. (inference) Either spending jumps or the guide is loose.
- The latest release calls the $165m just "operating expense". The March and May calls called it cash expense. [1Q call][q1c] (secondary)

**Record.** Mixed.
- The April 2026 DNA look came on time. [8-K][fut]
- The trial shrank from about 240 to about 220. [10-Q][q]
- First autoimmune patient data was promised for June 2026 and came in November. [March call][q4c] ; [November call][ai] (both secondary)
- Management says the trial started slowly and it moved the dates early. [3Q call][q3c] (secondary)

**Brokers (consensus).** Average target $9.00, range $4 to $14, 12 analysts. Latest: Piper $10 (14 December), Citi $4 and Canaccord $14 (10 November). [Forecast page][fc] A second source has an average of $6.43. FMP, raw file `raw/fmp_estimates.json`.

| FMP, secondary | 2026 | 2027 | 2028 | 2029 | 2030 |
|---|---|---|---|---|---|
| Revenue, $m | 4.7 | 11.6 | 79.3 | 350.5 | 667.8 |
| Analysts | 8 | 8 | 10 | 5 | 5 |
| Profit a share, $ | (0.60) | (0.64) | (0.57) | (0.03) | 0.70 |

The 2028 revenue cannot be cema-cel sales on the company's own dates. The main result is due mid-2028.

## D. Capital structure

| Item | Number |
|---|---|
| Common shares, 3 November 2026 | 346.5m. [10-Q][q] |
| New insider shares, 21 December | 2.3m, sum of ten filings. [Form 4][f4b] |
| Options | 37.9m at an average $5.43. Almost all far above the price. [Note][eq] |
| Share awards | 16.7m, of which 4.7m need an FDA approval before 22 March 2028. [Note][eq] ; [Proxy][px26] |
| Warrants, converts, preferred, bank debt | None found. [Balance sheet][bs] |
| Cash and investments, 30 September | $388.9m: $29.3m cash, $263.7m short, $95.9m long. [Balance sheet][bs] |
| Restricted cash | $10.3m, on top. [Balance sheet][bs] |
| Lease debt | $76.9m now; $96.1m of payments to 2036. [10-Q][q] |
| California grant (CIRM) | $9.2m received. Repaid by a low single-digit royalty, up to nine times the award. [10-Q][q] |
| Cash less leases and grant | $302.7m, or $0.87 a share. (inference) |
| At-the-market programme | $135.0m unused, about half the market value. [Note][eq] |

The 4.7m performance awards look hard to earn. The main result comes after their March 2028 deadline, unless the early look wins.

**Share sales**

| Date | Shares | Price | Money |
|---|---|---|---|
| May 2024 | 37.9m | $2.90 | $110.0m. [Proxy][px26] |
| Jan to Sept 2026, at the market | 12.5m | $1.68 average | $20.7m net. [Note][eq] ; [Prospectus][off] |
| 16 April 2026 | 100.2m | $2.00 | $200.4m, $187.9m net. [Note][eq] |

Shares rose from 144.4m at the end of 2022 to 346.3m, about 26% a year. [XBRL][xb] The April buyers are down 63%.

**Burn.** Last 12 months used $108.6m, or $132.3m without the escrow receipt. At the 3Q26 pace cash lasts about 2.7 years, to mid-2029, before any launch cost. (inference)

**Nasdaq.** A stock that closes under $1 for 30 business days gets a warning, then 180 days to fix it, and at most 360 days in all. [Nasdaq rule][nas] First close under $1 was 10 November; 24 December was the 32nd. (inference) The rule uses the closing bid, which can differ a little. Holders doubled authorised shares to 800m in June, for new shares and not for a reverse split. [Vote][vote] A reverse split would normally need another vote. (inference)

## E. Deals, last 24 months and pending

| Deal | Terms |
|---|---|
| Overland (Asia venture) | Licence ended 12 May 2026. No payments. Allogene gave up 40.4m Overland shares and keeps about 3%. [8-K][ov] |
| Servier and Cellectis | Allogene won European and UK rights. €20m left escrow in February 2026, $23.7m to Allogene. [10-K licences][lic] |
| Foresight, now Natera | About $37.3m promised for the test. Natera bought Foresight in December 2025. [10-Q][q] ; [10-K][k] |
| Notch | Partner dissolved September 2025. [10-K licences][lic] |
| ALLO-316, kidney cancer | Partner wanted. None announced. [10-Q][q] |

No company bought, so no bought sales.

**Who is owed what on success**

| Owner | Terms |
|---|---|
| Servier (cema-cel) | €60.0m left for the first use, up to €80.0m on sales. US royalty from low tens to mid-teens percent; 10% elsewhere. [10-K licences][lic] |
| Pfizer | $30m or $60m a target, up to $840m in all; up to $325m a target on sales; single-digit royalty. [10-K licences][lic] |
| Cellectis | Up to $185m a product plus high single-digit royalty, on other targets such as CD70, not CD19. [10-K licences][lic] |
| CIRM | Low single-digit royalty, capped. [10-Q][q] |
| Arbor (ALLO-329 editing tool) | Terms not disclosed. |

So a US cema-cel sale could carry royalties in the high teens to low twenties percent. (inference, adding the ranges)

## F. Costs

- Share cost: $37.6m in 2025, $27.7m in 9M26, of which $20.1m sits in G&A. [Note][eq] G&A jumped in 2Q26, when share cost rose to $12.4m and the chief executive changed. That link is my inference.
- Outside spending on cema-cel: $14.0m in 3Q26 against $6.1m. [10-Q][q]
- Depreciation $12.4m in 2025. Capital spending under $0.4m. The Newark plant is already built. [XBRL][xb]
- Write-downs: $13.2m in 2023, $15.7m in 2024, $2.4m in 2025. [XBRL][xb]
- Staff cut 28% in May 2025. [10-Q][q] 152 people in March 2026. [10-K][k]
- Tax losses at the end of 2025: $1,121m federal with no expiry, $1,147m state expiring 2037 to 2045. A change in ownership could limit them. [Tax note][tax]

## G. Customers and geography

No customers. No government sales; one state grant. Cema-cel rights cover the US, EU and UK, with options on China and Japan. [10-K licences][lic] Sites: 67 US, 9 South Korea, 7 Australia, 6 Canada. [Registry][reg]
Single points of failure: one plant in Newark, one test maker, and gene-editing supply from Cellectis, which is leaving donor CAR-T. Allogene is looking at other sources. [10-K][k] ; [10-Q][q]

## H. Management, governance, insiders

- **New chief executive.** Zachary Roberts since 1 July 2026, still acting chief medical officer. David Chang stepped down and stays a director. [8-K][ceo]
- **No permanent finance chief.** Geoffrey Parker gave notice on 31 August and left on 6 November. [8-K][cfo] Annie Yoshiyama is standing in. [10-Q][q]
- Arie Belldegrun is executive chair. His firm is also paid about $41,000 a month. [Proxy][px26]
- The board has staggered terms. An old weakness in accounting controls was fixed in 4Q24. [Proxy][px26] ; [10-K][k]
- 2025 pay: Chang $6.1m, Roberts $2.3m, Parker $2.3m. The first proxy had the last two wrong and was corrected. [Supplement][da]

**Insider trades, last 12 months (facts only)**

| Date | Who | What |
|---|---|---|
| 21 Dec 2026 | Ten insiders | Bought 2,318,982 new shares from the company at $0.7889, $1.83m. Belldegrun 1,267,587; Chang 500,000; Kazam 158,448; Roberts and Douglas 126,758 each; Witte and Humer 31,689 each; Mayo, Barrett and Beneski 25,351 each. [Form 4][f4b] |
| 21 Dec 2026 | Messemer | Sold 23,850 at $0.7412 under a preset plan. [Form 4][f4m] |
| 21 Oct 2026 | Parker | Sold 36,342 at $1.34. [Form 4][f4p] |
| Jan to Aug 2026 | Six officers | Sold about 0.32m at $1.56 to $2.60. [FMP copy, `raw/fmp_insider_trades.json`] |

The purchases went through a new plan for up to 10m shares, with no holding period and no holder vote. They are not open-market buys. [S-8][s8] No open-market buy was found.

**Holders**

| Holder | Shares | Date |
|---|---|---|
| Citadel | 24.7m | [Nov 2026][cit] |
| BlackRock | 23.2m | [Oct 2026][blk] |
| Pfizer | 22.0m | [Feb 2026][pfe] |
| Frazier public fund | 19.4m | [Jun 2026][fra] |
| State Street | 16.3m | [Nov 2026][stt] |
| Belldegrun | 13.6m, before December | [Jun 2026][bell] |
| TPG | None. Sold 18.7m at $1.55 on 28 September 2026 | [13D/A][tpg] |

Short interest: 56.9m shares, 22% of the free float, 4.9 days to cover. [Statistics page][stat] (secondary)

## I. Industry

**Prices of patient-made cells**

| | US list 2025 | List at launch | Medicare pays, July 2026 |
|---|---|---|---|
| Yescarta | $503,580 | $373,000 | $562,501 |
| Breyanzi | $531,350 | $410,300 | $579,571 |
| Kymriah | $593,533 | $475,000 | $611,693 |

[HMPI][hm] (secondary) ; [Medicare table, third-party copy][cms]. Medicare payment is built on average selling price, so US discounts look small. (inference) Europe is lower, but no net price was found.

**Sales, $m**

| | FY2024 | FY2025 | 9M25 | 9M26 | 3Q26 |
|---|---|---|---|---|---|
| Yescarta | 1,570 | 1,495 | 1,127 | 973 | 294 |
| Tecartus | 403 | 344 | 254 | 206 | 60 |
| Breyanzi | 747 | 1,358 | 966 | 1,422 | 526 |
| Epkinly | n/a | n/a | 333 | 491 | 179 |
| Columvi, CHF m | MISSING | MISSING | n/a | 327 | n/a |

[Gilead FY25][gfy] ; [Gilead 3Q26][gild] ; [BMS 3Q26][bms] ; [BMS FY25][bfy] ; [Genmab 3Q26][gmab] ; [Roche 3Q26][roc]. Yescarta is shrinking and Breyanzi is taking over. Breyanzi covers other lymphomas too.

**Rivals for the same moment**

| Rival | State |
|---|---|
| **Breyanzi in the same test-positive patients** | MD Anderson trial, 50 patients, one arm, same Foresight test. Recruiting since March 2026; main completion March 2029. [Registry][mda] |
| Yescarta in first line, ZUMA-23 | 300 high-risk patients, Phase 3, enrolment closed. March 2031. [Registry][z23] The small earlier trial had 86% complete response and 73% event-free at 3 years. [Abstract][z12] |
| Epkinly with R-CHOP | Phase 3 win, October 2026. Hazard ratio 0.49. [OncLive][epc] (secondary) |
| Columvi with Polivy mix, SKYGLO | 1,130 patients. October 2027. [Registry][sky] |
| Tafasitamab mix | Aims at CD19 as well. ALPHA3 bars prior CD19 drugs, so wide use would shut patients out. [Registry][reg] |

**Donor-cell companies: how it ended**

| Company | Result |
|---|---|
| Poseida | Won: Roche paid $1.0bn upfront, up to $1.5bn, November 2024. [Roche][pos] |
| Caribou | Lost: stopped both drugs on 6 October 2026 and may liquidate. $94.8m left. It blamed "the current financing environment for allogeneic CAR-T". [Release][crb] (secondary) |
| Cellectis | Leaving donor CAR-T, 70% of staff cut, September 2026. [BioPharma Dive][clls] (secondary) |
| Atara | Refused twice by the FDA, last in January 2026 over a one-arm trial. New decision date 31 March 2027. [Cancer Network][ata] (secondary) |
| Allogene | Alone in a final-stage donor CAR-T trial for lymphoma, on the names checked here |

Buyers have moved to making the cells inside the body. Deal values with links are in `companies/IMTX/data/research.md`, section I5.

**Published odds**

| Start point | Reaches approval |
|---|---|
| Cancer, Phase 3 | 43.9%; with a patient-picking test 65.5%. [BIO][bio] |
| CAR-T, Phase 3 | 66.7%, three cases. [BIO][bio] |
| Cancer, Phase 2 | About 11%. [BIO][bio] |
| Blood-cancer CAR-T, Phase 1 | 17.2%. [Tufts][nd] |
| CAR-T, Phase 1 | 13.6%, range 7.3% to 23.9%. [Study][msk] |

No study splits out donor cells. Large CAR-T trials against standard care: Yescarta won (0.40), Kymriah failed (1.07). Breyanzi won too, seen in a search summary. [ZUMA-7][z7] ; [BELINDA][bel] ALPHA3 is called Phase 2, but it is randomised and meant for approval. Read it as near Phase 3, with less proof behind it.

## J. Strongest bull and bear case

**Bull**
- The design is clever: treat when the tumour is smallest, with cells ready on the shelf. All six patients with small tumours cleared in the older trials.
- The treated arm had worse disease and still did better, with no immune storm and mostly no hospital stay. That fits the 80% of patients treated outside big centres.
- One trial, one agreed goal, control arm of plain watching. Watched patients relapse fast, at a median of about six months by management's view.
- The price gives nothing for the drug. Insiders put in $1.83m.
- Two real rivals in donor cells quit in 2026.

**Bear**
- 24 patients, a borderline p-value, and a stand-in measure. Relapse data are hidden until mid-2027.
- The cells faded sooner than patient-made ones, even with the stronger drug that has since been dropped. If they fade again, clearance will not become cure.
- Better first treatments shrink the group, and MD Anderson is testing Breyanzi in the very same patients.
- Enrolment needs a big jump. A delay of a year would push the result past the cash.
- Cash is not a floor. It is spent at $130m or more a year. TPG sold everything at twice today's price.
- Finance chief gone, reverse split likely, and up to $135m of new shares ready against a $259m value.

No short-seller report and no going-concern warning was found. The FDA halted the company's trials in October 2021 after a finding in an ALPHA2 patient, and lifted the halt in January 2022. [10-K][k]

## K. Dated events

| When | Event | What it could change |
|---|---|---|
| Late Dec 2026 to Jan 2027 | Possible Nasdaq warning (inference) | Starts a 180-day clock |
| Early 2027 | Choice of autoimmune disease for ALLO-329. [November call][ai] (secondary) | Spending, partner |
| 1H 2027 | European sites open. [Jefferies talk][jef] (secondary) | Pace |
| 31 Mar 2027 | FDA decision on Atara's donor cells. [Cancer Network][ata] (secondary) | Mood towards donor cells |
| Mid-2027 | **Early look at EFS** | Early win, carry on, or stop |
| Oct 2027 | SKYGLO main completion. [Registry][sky] | Size of the market |
| End 2027 | ALPHA3 full | A slip here moves everything |
| Mid-2028 | **Main result** | The whole value |
| 1Q 2029 | Cash runs out on guidance | New shares well before |

## L. Unit economics

| Item | Figure |
|---|---|
| Price | Management: in the "ballpark" of patient-made cells. [Piper talk][pip] (secondary) |
| Cost to make a dose | Target under $10,000 to $20,000. [Summary of March 2026 deck][deck] (secondary). Not in a filing |
| Plant | 30,000 to 60,000 doses a year claimed. More work needed before filing. [Piper talk][pip] (secondary) |
| Royalties | High teens to low twenties percent, US. (inference) |
| Patient-made cells, for scale | Yescarta was given to about 3,900 people worldwide in 2024. [HMPI][hm] (secondary) |

The company's 7,000 to 10,000 patients is two to two and a half times Yescarta's worldwide use in 2024. (inference)

**Other programmes**

*ALLO-329, autoimmune, early trial.* 18 treated. Of 10 scleroderma patients, 8 reached the 5-point skin gain and 9 are off immune drugs. Two later relapsed or got worse. Four mild immune storms, no ICANS. [November call][ai] (secondary) The stock fell 12% the next day. [Price][px] CRISPR Therapeutics has a donor-cell rival in 21 patients, seen in a search summary.

*ALLO-316, kidney cancer, waiting for a partner.* 5 of 20 responded; 5 of 16 with high target levels. Median survival 15.2 months. 36% had a dangerous immune overreaction called IEC-HS; in 9% it was severe. [10-Q][q]

## Is it a frontier company?

**Yes, in a narrow sense.** It is trying something nobody has done: treat a blood cancer on a blood test, before it returns, with cells from a stranger. A win could change care and open CAR-T to ordinary clinics. But it is one shot, not a platform with many tries. The wider field is moving to cells made inside the body, and two peers have left. The second idea, autoimmune disease, is early and crowded. (my view)

## Checks on the earlier screen

| Screen said | Found |
|---|---|
| Operating loss $194m | $190.2m from filings |
| Net cash $303m | Ties, at $302.7m. The "loan" is a grant repaid by royalty |
| Cash "into 2029" | Into the first quarter of 2029 |
| 402.5m diluted shares | Ties, but counts 37.9m options that are far above the price. 365.5m is fairer today |
| 7 of 12 against 2 of 12 | Right. Left out: p = 0.089, uneven arms, no relapse data |
| $6bn and 14,000 patients | Right. It was $5bn in April with as many patients |
| Not mentioned | TPG's exit, new chief executive, no finance chief, the insider purchase, the death and dropped drug, the $1 rule, the Epkinly win, Caribou and Cellectis leaving, the Breyanzi trial in the same patients |

**What ties:** 101 of 102 checks in `processed/accounts_checks.csv`. The one that does not is 4Q24, because a $0.4m tax charge is not tagged by quarter. **What to treat with care:** call transcripts were read on a data site by a summary tool, so quote them only after checking.

[xb]: https://data.sec.gov/api/xbrl/companyfacts/CIK0001737287.json
[fut]: https://www.sec.gov/Archives/edgar/data/1737287/000119312526151999/d49895d8k.htm
[apr]: https://stockanalysis.com/stocks/allo/transcripts/648671-study-result/
[q]: https://www.sec.gov/Archives/edgar/data/1737287/000162828026071191/allo-20260930.htm
[q3c]: https://stockanalysis.com/stocks/allo/transcripts/731639-q3-2026/
[jco]: https://ascopubs.org/doi/10.1200/JCO-24-01933
[aug]: https://www.sec.gov/Archives/edgar/data/1737287/000119312525171091/d75167d8k.htm
[z1]: https://ascopost.com/articles/2023/03-march/axicabtagene-ciloleucel-in-refractory-large-b-cell-lymphoma-5-year-results-of-the-zuma-1-trial/
[epc]: https://www.onclive.com/view/epcoritamab-plus-r-chop-meets-pfs-end-point-in-newly-diagnosed-dlbcl
[jef]: https://stockanalysis.com/stocks/allo/transcripts/782494-jefferies-global-healthcare-conference/
[bs]: https://www.sec.gov/Archives/edgar/data/1737287/000162828026071191/R2.htm
[px]: https://stockanalysis.com/api/symbol/s/allo/history?range=1Y&period=Daily
[cit26]: https://stockanalysis.com/stocks/allo/transcripts/743576-citigroup-s-biopharma-back-to-school-summit-2026/
[tpg]: https://www.sec.gov/Archives/edgar/data/1737287/000199937126021654/xslSCHEDULE_13D_X02/primary_doc.xml
[f4b]: https://www.sec.gov/Archives/edgar/data/1737287/000129654926000010/xslF345X06/wk-form4_1797882827.xml
[front]: https://ascopost.com/articles/2026/06-june/tafasitamablenalidomide-combination-vs-r-chop-in-high-risk-dlbcl-phase-iii-frontmind-trial/
[delv]: https://www.delveinsight.com/report-store/diffuse-large-b-cell-lymphoma-epidemiology-forecast
[ov]: https://www.sec.gov/Archives/edgar/data/1737287/000162828026034583/allo-20260512.htm
[lic]: https://www.sec.gov/Archives/edgar/data/1737287/000162828026017242/R14.htm
[reg]: https://clinicaltrials.gov/study/NCT06500273
[k]: https://www.sec.gov/Archives/edgar/data/1737287/000162828026017242/allo-20251231.htm
[ubs]: https://stockanalysis.com/stocks/allo/transcripts/782493-ubs-global-biopharma-conference-2026/
[pip]: https://stockanalysis.com/stocks/allo/transcripts/782502-piper-sandler-38th-annual-healthcare-conference/
[au25]: https://stockanalysis.com/stocks/allo/transcripts/369953-study-result/
[q4c]: https://stockanalysis.com/stocks/allo/transcripts/415520-q4-2025/
[exp]: https://clinicaltrials.gov/study/NCT05714345
[tr]: https://pubmed.ncbi.nlm.nih.gov/37890149/
[ep]: https://www.fda.gov/drugs/drug-approvals-and-databases/drug-trials-snapshots-epkinly
[ep3]: https://link.springer.com/10.1007/s00277-026-06798-4
[col]: https://www.fda.gov/drugs/drug-trials-snapshots/drug-trials-snapshots-columvi
[col5]: https://www.pharmacytimes.com/view/glofitamab-shows-durable-5-year-remissions-in-r-r-lbcl
[ros]: https://pubmed.ncbi.nlm.nih.gov/40802906/
[hov]: https://pubmed.ncbi.nlm.nih.gov/41385760/
[dir]: https://pubmed.ncbi.nlm.nih.gov/41428995/
[seer]: https://seer.cancer.gov/statfacts/html/dlbcl.html
[ash]: https://stockanalysis.com/stocks/allo/transcripts/807351-investor-update/
[ashpr]: https://stockanalysis.com/news/pr/367479-allogene-therapeutics-presents-new-research-highlighting-the-potential-for-allogeneic-car-t-to-reshape-lbcl-treatment-and-unlock-a-multibillion-dollar-market/
[pr]: https://www.sec.gov/Archives/edgar/data/1737287/000162828026071040/allo-20260930xexx991q326.htm
[q1c]: https://stockanalysis.com/stocks/allo/transcripts/596007-q1-2026/
[ai]: https://stockanalysis.com/stocks/allo/transcripts/788419-study-update/
[fc]: https://stockanalysis.com/stocks/allo/forecast/
[eq]: https://www.sec.gov/Archives/edgar/data/1737287/000162828026071191/R8.htm
[px26]: https://www.sec.gov/Archives/edgar/data/1737287/000162828026028948/allo-20260430.htm
[off]: https://www.sec.gov/Archives/edgar/data/1737287/000119312526157128/d112190d424b5.htm
[nas]: https://www.sec.gov/files/rules/sro/nasdaq/2025/34-102245.pdf
[vote]: https://www.sec.gov/Archives/edgar/data/1737287/000162828026044618/allo-20260618.htm
[tax]: https://www.sec.gov/Archives/edgar/data/1737287/000162828026017242/R20.htm
[ceo]: https://www.sec.gov/Archives/edgar/data/1737287/000119312526245484/d65280d8k.htm
[cfo]: https://www.sec.gov/Archives/edgar/data/1737287/000119312526379423/d522964d8k.htm
[da]: https://www.sec.gov/Archives/edgar/data/1737287/000162828026036992/allo-20260520xdefa14a.htm
[f4m]: https://www.sec.gov/Archives/edgar/data/1737287/000175442426000005/xslF345X06/wk-form4_1797976141.xml
[f4p]: https://www.sec.gov/Archives/edgar/data/1737287/000149187426000005/0001491874-26-000005-index.htm
[s8]: https://www.sec.gov/Archives/edgar/data/1737287/000119312526501722/d158153ds8.htm
[cit]: https://www.sec.gov/Archives/edgar/data/1737287/000110465926128279/xslSCHEDULE_13G_X02/primary_doc.xml
[blk]: https://www.sec.gov/Archives/edgar/data/1737287/000201238326003872/xslSCHEDULE_13G_X02/primary_doc.xml
[pfe]: https://www.sec.gov/Archives/edgar/data/1737287/000007800326000022/xslSCHEDULE_13D_X01/primary_doc.xml
[fra]: https://www.sec.gov/Archives/edgar/data/1737287/000123191926000912/xslSCHEDULE_13G_X02/primary_doc.xml
[stt]: https://www.sec.gov/Archives/edgar/data/1737287/000009375126000608/xslSCHEDULE_13G_X02/primary_doc.xml
[bell]: https://www.sec.gov/Archives/edgar/data/1737287/000129654926000008/xslSCHEDULE_13G_X02/primary_doc.xml
[stat]: https://stockanalysis.com/stocks/allo/statistics/
[hm]: https://hmpi.org/2026/02/18/car-t-therapy-escalating-costs-in-an-expanding-market/?pdf=6087
[cms]: https://cdn.ymaws.com/www.apheresis.org/resource/resmgr/guideline_file/addendum_b_cms_09-2026_final.pdf
[gfy]: https://www.sec.gov/Archives/edgar/data/0000882095/000088209526000003/exhibit991earningspressrel.htm
[gild]: https://www.gilead.com/news/news-details/2026/gilead-sciences-announces-third-quarter-2026-financial-results
[bms]: https://www.sec.gov/Archives/edgar/data/0000014272/000001427226000022/a2026q3ex991-filing.htm
[bfy]: https://www.boardroomalpha.com/sec/bmy-8-k-2026-02-05-0000014272-26-000002/a2025q4ex991.htm
[gmab]: https://www.sec.gov/Archives/edgar/data/0001434265/000143426526000146/genmabinterimreportq32026.htm
[roc]: https://www.roche.com/media/releases/med-cor-2026-10-22
[mda]: https://clinicaltrials.gov/study/NCT07316010
[z23]: https://clinicaltrials.gov/study/NCT05605899
[z12]: https://pubmed.ncbi.nlm.nih.gov/39938019/
[sky]: https://clinicaltrials.gov/study/NCT06047080
[pos]: https://www.roche.com/investors/updates/inv-update-2024-11-26b
[crb]: https://finviz.com/news/417709/caribou-biosciences-reports-third-quarter-2026-financial-results
[clls]: https://www.biopharmadive.com/news/cellectis-restructure-in-vivo-gene-editing-allogeneic-heart-disease/830281/
[ata]: https://www.cancernetwork.com/view/fda-accepts-resubmitted-tabelecleucel-bla-for-ebv-positive-ptld
[bio]: https://www.cphi-online.com/46/resourcefile/11/36/30/2021%20Clinical%20Development%20Success%20Rates%202011-2020%20v17.pdf
[nd]: https://newdigs.tuftsmedicalcenter.org/wp-content/uploads/2023/10/NEWDIGS-Success-Rate-Comparison-2023F210v056.pdf
[msk]: https://synapse.mskcc.org/synapse/works/224822
[z7]: https://pubmed.ncbi.nlm.nih.gov/34891224/
[bel]: https://pubmed.ncbi.nlm.nih.gov/34904798/
[deck]: https://quartr.com/events/allogene-therapeutics-inc-allo-corporate-presentation_ozAJLEWD
