# Immunocore (IMCR): research dossier

As of 25 December 2026. The shares trade on Nasdaq in US dollars as American depositary shares (ADS). One ADS is one ordinary share ([10-K cover][k1]). The company is run from Oxfordshire, UK. Accounts are in US dollars under US rules since 2023. Before that they were in pounds. Years are audited by Deloitte LLP, Cambridge ([10-K][k2]); quarters are not audited.

Labels: **reported** is a company, regulator, registry or journal figure. **Guidance** is what management expects. **Consensus** is brokers. **Inference** is my own sum or reading. **Secondary** is press, a data site or a search summary.

The drugs:
- **Kimmtrak (tebentafusp)**: a weekly drip that ties killer T cells to a melanoma protein. It works only in people with one tissue type, HLA-A*02:01. Sold since 2022 for eye melanoma that has spread. Two more final-stage trials: **TEBE-AM** (skin melanoma after other drugs failed) and **ATOM** (eye melanoma before it spreads).
- **Brenetafusp**: the same idea aimed at PRAME, a protein on many tumors. Final-stage trial: **PRISM-MEL-301** (first treatment for skin melanoma).
- Early work in HIV and autoimmune disease.

SEC pages were read with a web-fetch tool, because the site refuses plain downloads.

## The ten facts that matter most

1. **US sales fell 7.5% in the quarter after a 5% list price rise.** Q3 2026 US sales were $62.2M against $67.3M. The company blames $6M of distributor stocking in Q2 and one extra week in Q3 2025, and puts underlying growth at about 10%. My check: Q2 and Q3 together, US sales grew 4.3%. The list price rose from $20,990 to $22,050 a vial on 1 July 2026, so buying ahead of the rise is a likely cause (inference). [Q3 release][q3], [Q2 call][q2call], [price notice][wac]
2. **About $120M of the cash belongs to governments and is due this quarter.** Rebates owed were $176.6M at 30 September. Cash of $901.3M less the $402.5M notes is $499M. Less the rebates it is about $322M (inference). [Q3 release][q3], [10-Q][q3bs]
3. **The skin cancer result has slipped from 2026 to the second quarter of 2027.** The US registry still says March 2028. The company says deaths are coming more slowly than planned, across all arms together. That can be good or neutral; nobody knows. [Q3 release][q3], [registry][tebeam]
4. **No drug has yet lengthened life in a final-stage trial after PD-1 drugs failed in skin melanoma.** I found two finished trials: one lost, one won on time to progression. The TEBE-AM case rests on one early trial with no control group. [ILLUMINATE][ill], [TIL trial][til], [early trial][jitc]
5. **But this drug type has a clean record.** All three final-stage trials I found that tested T-cell binders on survival in solid tumors won, Kimmtrak's own among them. [Kimmtrak][asco3], [DeLLphi-304][d304], [DeLLphi-305][d305]
6. **The first rival for Kimmtrak's own patients is close.** IDEAYA's pill pair has an FDA date of 30 May 2027. The main trial was in people without the tissue type. In people with it, 13 untreated patients had median survival of 27.1 months, against 21.6 for Kimmtrak in its big trial. Thirteen patients prove little, but doctors will notice. [FDA date][daro], [ESMO data][idyaesmo]
7. **Eye melanoma alone is near its ceiling.** The company counts about 1,000 patients a year in the US and Europe, treats about 1,000 a year worldwide, and claims over 70% of the market. At today's price full use would be roughly $560M to $620M (inference). [Deck][deck], [Q2 call][q2call]
8. **There are no first-line data for brenetafusp with nivolumab, though the final trial is running.** Alone, in 66 heavily treated patients, 12% responded. The bar has also moved: nivolumab alone reached 7.4 months in a 2026 trial, against the 4.6 months in the company's deck. [ASCO data][asco26], [HBI-8000][hbi], [deck][deck]
9. **Hepatitis B has vanished from the pipeline without a word.** The single-dose data came in November 2025. It is not in the 2026 quarterly releases or the November 2026 deck, and the follow-on trial entry is marked withdrawn with no patients. HIV is the one early program with a real signal. [Hep B release][hbv], [registry][hbvreg], [HIV release][hiv]
10. **Brokers' 2030 sales of $897M already assume a skin cancer win.** Only five analysts give that number. The 2028 range runs from $280M to $795M. Eye melanoma cannot get there. [FMP, secondary](raw/fmp_estimates.json)

## What is missing

| Missing | What I tried |
|---|---|
| Kimmtrak patients by quarter or by region | All releases 2022 to 2026, 10-K, 10-Q, Q4 2025 and Q2 2026 calls. Only "about 1,000 a year" |
| Company figure for discounts as a share of gross sales | 10-K and 10-Q notes. I worked it out from the rebate table (section B) |
| TEBE-AM statistical plan, number of interim looks, expected control survival in writing | Calls, deck, registry. The company declines to say |
| Mix of drugs in the TEBE-AM control group | Asked twice on calls. Only "about one third" get a PD-1 drug again and few get TIL cells |
| Any analyst's stated odds for TEBE-AM | Two searches. None shown publicly |
| Why hepatitis B stopped | Releases, deck, registry. No statement found |
| Filing for the skin autoimmune drug (IMC-U120AI), promised by end 2026 | Company site to 24 December. No release found |
| Results of the Tebe-MRD trial (stopped June 2026) | Registry, search. None posted |
| Eligible patients by country | Only Germany (100 to 130) and the company's total |
| Sales history for Imlygic, Bavencio, Lutathera, Poteligeo | Searches. No clean yearly series, so left out of the list in section I. This may hide some flat or falling drugs |
| Medicare price-talk exposure in the company's own words | 10-K risk text only through a third-party summary |
| UK tax losses at one date | 10-K table says $525.5M (December 2025); a third-party summary of the September 10-Q says $773.7M. Resolved on 26 December: the 10-Q itself says UK $773.7M and US $113.6M |
| Investor call for Q3 2026 | None was held |

**Sites that refused, left alone:** benzinga.com, investor.regeneron.com, fiercepharma.com, news.abbvie.com, morningstar.com, biopharmadive.com (403); businesswire.com and nasdaq.com (connection failed); barchart.com and live.euronext.com (empty). Facts known only from a search summary of such pages are marked "search summary".

## A. Segments

One segment, one product. Kimmtrak net sales, $M. 2022 and most of 2023 were first published in pounds or under other rules, so small differences to later filings exist.

| Quarter | US | Europe | Other | Total | Growth on year before |
|---|---|---|---|---|---|
| Q1 2022 | | | | 13.8 | launch |
| Q2 2022 | 22.1 | | | 33.7 | |
| Q3 2022 | 25.1 | | | 40.4 | |
| Q4 2022 | 38.8 | 12.2 | 0.1 | 51.1 | |
| Q1 2023 | 36.5 | 15.2 | 0.2 | 52.0 | +277% |
| Q2 2023 | 41.7 | 15.5 | 0.6 | 57.8 | +72% |
| Q3 2023 | 42.1 | 18.3 | 0.3 | 60.7 | +50% |
| Q4 2023 | 49.1 | 18.3 | 0.2 | 67.6 | +32% |
| Q1 2024 | 50.0 | 19.0 | 1.4 | 70.3 | +35% |
| Q2 2024 | 55.6 | 15.4 | 4.3 | 75.3 | +30% |
| Q3 2024 | 57.3 | 21.0 | 1.9 | 80.2 | +32% |
| Q4 2024 | 63.8 | 17.8 | 2.5 | 84.1 | +24% |
| Q1 2025 | 56.6 | 32.8 | 4.5 | 93.9 | +34% |
| Q2 2025 | 64.1 | 33.0 | 0.8 | 98.0 | +30% |
| Q3 2025 | 67.3 | 33.5 | 2.9 | 103.7 | +29% |
| Q4 2025 | 69.0 | 32.1 | 3.4 | 104.5 | +24% |
| Q1 2026 | 67.4 | 34.4 | 4.8 | 106.7 | +14% |
| Q2 2026 | 74.9 | 34.1 | 6.9 | 115.9 | +18% |
| **Q3 2026** | **62.2** | **34.9** | **5.1** | **102.2** | **-1%** |

| Year | US | Europe | Other | Total |
|---|---|---|---|---|
| 2022 | 97.2 | 42.9 | 1.1 | 141.1 |
| 2023 | 169.8 | 67.6 | 1.3 | 238.7 |
| 2024 | 226.7 | 73.2 | 10.1 | 310.0 |
| 2025 | 257.0 | 131.4 | 11.6 | 400.0 |
| Nine months 2026 | 204.6 | 103.5 | 16.8 | 324.8 |

Sources: quarterly releases [2022 Q1][r39], [Q2][r27], [Q3][r25], [Q4][r12]; [2023 Q1][r7], [Q2][r70], [Q3][r77], [Q4][r84]; [2024 Q1][r89], [Q2][r96], [Q3][r100], [Q4][r110]; [2025 Q1][r114], [Q2][r117], [Q3][r119], [Q4][r125]; [2026 Q1][r130], [Q2][r133], [Q3][q3]. Each fourth quarter is the year less nine months.

**One-offs in the table.** Q1 2024 Europe is after a $5.4M rise in rebate reserves. Q2 2024 is after $6.7M for earlier periods. Q1 2025 includes a $6.0M gain when French and German prices were settled. Europe's jump in 2025 (+79%) is largely the French price deal, not new patients (inference).

## B. Drivers

### B1. Why sales fell in Q3 2026
- **The company's words:** sales were affected by "(i) United States wholesaler stocking that occurred in Q2 of 2026 and (ii) one additional week of sales in the U.S. in Q3 2025". "Normalizing for the two US-related items above, underlying revenue growth for this quarter was approximately 10%." [Q3 release][q3]
- The stocking was flagged in August: "This increase in inventory will create a headwind in Q3". [Q2 call][q2call]
- The extra week in Q3 2025 was **not** flagged in the [Q3 2025 release][r119].
- **My checks (inference).** Move $6M from Q2 to Q3 and cut one thirteenth from Q3 2025: US growth is 9.8%. So the company's sum works, if you accept both items in full. Without the extra-week item, US growth is +1.3%. Q2 plus Q3, US: $137.1M against $131.4M, up 4.3%. Total for the two quarters: up 8.1%.
- **Volume.** US hospital chargebacks rose 9.5% in nine months and 6% in Q3. Corrected on 26 December: these are dollars and include the price rise, so they are not a guide to volume. US nine-month sales rose 8.8%, part of it from list price rises of up to 5% a year. Volume growth is about 4% in nine months and about 1% in Q3 (inference). [10-Q][q3bs]
- **The other side.** In the same disease, Delcath's liver treatment Hepzato sold $32.7M in Q3, up 69%. Some patients get both, so it need not be taken from Kimmtrak, but the market is not standing still. [Delcath][dcth]

### B2. Patients, time on drug, price
| Item | Value | Date | Source |
|---|---|---|---|
| Patients treated a year | about 1,000 | Aug 2026 | [Q2 call][q2call] |
| Company's market: right tissue type, spread, US and Europe | about 1,000 a year | Nov 2026 | [deck][deck] |
| Share of market | over 70% in all major markets | Aug 2026 | [Q2 call][q2call] |
| US prescriptions from local (non-teaching) clinics | 70% | Feb 2026 | [Q4 call][q4call] |
| Mean time on drug | 14 months, "stable" | Aug 2026 | [Q2 call][q2call] |
| Countries approved / launched | 39 / over 30 | Nov 2026 | [Q3 release][q3] |
| US list price a vial | $18,760 (2022, search summary), $20,990 (July 2025, secondary), **$22,050** (1 July 2026) | | [price notice][wac] |
| Germany, cost a patient-year | €605,882 to €619,990, before the 2025 price cut | June 2024 | [G-BA][gba] |
| Germany, eligible patients | 100 to 130 a year | June 2024 | [G-BA][gba] |
| UK list price a vial | £10,114, with a secret discount | 2024 | [NICE][nice] |
| Scotland, list cost a year | £525,928; accepted June 2026 | June 2026 | [SMC][smc] |
| Net sales a patient a year | about $400,000 | 2025 | inference |

**The company's 1,000 count is hard to square.** If 1,000 is the market and share is 70% to 80%, it should treat 700 to 800 there. The rest would be other countries, or patients staying past a year. It does not explain.

**My own count of the US.** New eye melanoma: 5.2 per million a year ([SEER study][seer]). About 45% have the tissue type and up to half of tumors spread ([SMC][smc]). With about 340M people (my assumption) that is about 400 new US patients a year (inference). US sales of about $270M a year over 400 is about $675,000 each. A full 14 months is about 61 weekly vials, or $1.3M at list and about $0.9M after average discounts. So about three quarters of the US market looks treated, which fits the company's claim.

**Europe.** 3.1 to 5.8 cases per million; higher in the north ([Europe study][eu1], [EUROCARE][eu2]).

**What is left:** the last 25% or so, testing in local clinics, new countries, treating past progression, and price. Management itself says "moderating growth". [Q2 call][q2call]

### B3. Discounts (gross to net), all inference from the rebate table
| | 2024 | 2025 | 9M 2025 | 9M 2026 |
|---|---|---|---|---|
| Net sales $M | 310.0 | 400.0 | 295.5 | 324.8 |
| Discounts booked, own period | 119.6 | 199.1 | 154.4 | 112.5 |
| Changes for earlier periods | +18.1 | -6.0 | -6.0 | 0 |
| Discounts as share of gross | 30.8% | 32.6% | 33.4% | 25.7% |

Sources: [10-K 2025][k], [10-Q Q3 2026][q3bs], [10-Q Q3 2025][q325]. **Gross sales fell about 1.5% in nine months of 2026 while net sales rose 9.9%.** The likely cause is that the French list price came down to the agreed net price, which cuts both gross and rebates. It still means that part of net growth is accounting for discounts, not patients.

Rebates owed, $M: 30.9 (end 2022), 66.7 (2023), 110.9 (2024), 132.8 (2025), 161.7 (June 2026), **176.6** (September 2026). The company calls $28.3M of it a critical estimate. One part of the French deal is in dispute. After $120M is paid, 2027 payments should fall to $65M to $70M. [10-Q][q3bs], [Q2 call][q2call]

### B4. How good is Kimmtrak?
- Trial of 378 untreated patients. Alive at five years: 16% against 8%. Median survival 21.6 against 16.9 months. Risk of death ratio 0.67 (95% range 0.54 to 0.85). [Five-year release][r129]
- The ratio was 0.51 at first and 0.68 at three years. Many control patients later got the drug. [ASCO Post][asco3]
- Real world: 28 months median in 150 French patients ([Q2 call][q2call]); 21 months in 88 UK patients ([PubMed][uk88]).
- Main harm is cytokine release (fever, low blood pressure): 89% of patients, 0.8% severe. The US label still asks for a 16-hour stay for each of the first three doses. [Label][label]

### B5. Protection
| | Date | Status |
|---|---|---|
| US patents with extension | 2035 | reported, [10-K][k] |
| Europe and Australia, extension certificates | Q2 2035 | reported |
| Canada | Q2 2032 | reported |
| Other countries | 2030 | reported |
| Pending patents | 2037 to 2042 | reported, not granted |
| US rare-disease protection | January 2029 | inference: approval 25 Jan 2022 plus 7 years |
| US biologic protection | January 2034 | inference: plus 12 years |
| EU rare-disease protection | 2032 | inference: plus 10 years |
| Brenetafusp, US | 2038 | reported |

### B6. TEBE-AM (skin melanoma after other drugs)
| | |
|---|---|
| Who | HLA-A*02:01 patients whose melanoma grew on a PD-1 drug, after ipilimumab and, if mutant, BRAF drugs |
| Arms | Three equal arms of about 180: Kimmtrak; Kimmtrak plus pembrolizumab; doctor's choice. Open label |
| Size | 540, full on 14 September 2026 |
| Main goal | Survival. Triggered by number of deaths |
| Interim looks | None done. The CMO says looks may be in the plan but need not be used. The first plan (phase 2/3, drop an arm) was scrapped in May 2024 |
| Company date | Q2 2027 |
| Registry date | March 2028, last updated February 2026, still "recruiting" |
| Aim | "At least a 30% difference". About a third of controls get a PD-1 drug again; few get TIL cells |
| Where | 82 sites. 10% to 15% of patients in the US |

Sources: [registry][tebeam], [conversion release][r90], [enrollment release][r135], [Q4 call][q4call], [Q2 call][q2call].

**The date slipped four times:** enrollment "first half 2026" became September; data went from "2026" to "as early as second half 2026" to "as early as the end of 2026" to "second quarter of 2027".

**What size of effect wins (inference).** If about 250 of the 360 patients in each two-arm comparison have died, a ratio of about 0.78 is just significant at the usual 5%. If the 5% is split across two drug arms, about 0.75 is needed. The company has not published the plan, so 250 is my guess.

**The case for.**
- Early trial: 60 or more patients who had failed PD-1 drugs got Kimmtrak plus durvalumab. One-year survival 75%, against about 55% in past trials. 41% had some shrinkage. [JITC paper][jitc], [deck][deck]
- Three for three for this drug type on survival (section B9).
- The control is weak. After PD-1 failure, ipilimumab patients in ILLUMINATE-301 lived a median of 10 months. [ILLUMINATE][ill]
- Deaths are slower than planned.

**The case against.**
- All that evidence is from Kimmtrak **plus** a checkpoint drug, in one trial with no control. There is no strong evidence for Kimmtrak alone in this group.
- Only 14% responded (72 patients).
- Two-year survival was 34% overall and 22% to 23% in the PD-1 failures. The curves fall.
- Past benchmarks mislead: ipilimumab patients in the TIL trial lived 18.9 months, nearly twice those in ILLUMINATE. Rival RP1's early trial had 75.3% alive at one year, the same as Kimmtrak's. [TIL trial][til], [Replimune][repl]
- Slow deaths may simply mean that all arms do better than in the past.

**Patients:** up to 4,000 a year, treated, right tissue type, US and five European countries (company estimate, 2024). [Deck][deck]

**Rivals after PD-1**
| Drug | Status | Data | Price and sales |
|---|---|---|---|
| Amtagvi (lifileucel, cells from the tumor), Iovance | On sale. First-line trial has an early look on response | 31.4% responded, 13.9 months median survival | $515,000 plus 9%. Q3 2026 $102M, up 77% ([release][iova]) |
| Tudriqev (RP1, virus injection), Replimune | Approved 6 Aug 2026; survival trial enrolling | 33.6% by the company, 24.2% by the FDA | $450,000 ([release][repl]) |
| Anzu-cel (IMA203), Immatics | Final trial of 450; first result H1 2027 | 7 of 14 skin melanoma patients responded ([ASCO 2026][anzu]) | Not approved ([release][imtx], [registry][suprame]) |
| Fianlimab, Regeneron | First-line final trial failed May 2026 | Ratio 0.845, p=0.063 | ([release][fian]) |
| Intismeran (vaccine), Merck and Moderna | After surgery; ratio 0.58 | Fewer relapses means fewer late patients | ([Cancer Network][intis]) |

Kimmtrak's edge: off the shelf, no chemotherapy first, no surgery, any clinic. Anzu-cel needs the same tissue type, so it fights for the same people.

### B7. PRISM-MEL-301 (brenetafusp with nivolumab, first treatment)
| | |
|---|---|
| Design | 680 planned. Brenetafusp 160 mcg plus nivolumab against nivolumab alone or nivolumab with relatlimab |
| Main goal | Time to progression, judged blind |
| Dates | Started June 2024. Enrollment ends late 2027. Registry main completion October 2027, which looks too early |
| Dose | 160 mcg picked by the outside board in late 2025; the 40 mcg arm was closed |
| Partner | Bristol Myers gives the nivolumab, no money |
| Patients | about 10,000 a year (company) |

Sources: [registry][prism], [deck][deck], [Q2 call][q2call], [JPM 2026][r122].

Earlier data, all in heavily treated patients: alone, 66 patients, 12% responded, 52% stable or better, median survival 14.3 months. At 160 mcg (24 patients): 17% and 67%. At 40 mcg (16): 6%. With pembrolizumab (10): 20%. [ASCO 2026][asco26]

**Odds.** Nine like trials, three wins (section B9). The bar is rising: tucidinostat plus nivolumab reached 11.7 months against 7.4 on nivolumab alone. No results before 2028 on the enrollment plan (inference). My reading: a one-in-three base rate, less a little for the low response rate alone and for allowing relatlimab in the control group.

### B8. ATOM and other late work
- **ATOM:** about 290 high-risk patients after eye treatment; Kimmtrak for up to six months or watching. Main goal: no relapse. Run by the European group EORTC. Began November 2024. Registry completion November 2032. Up to 1,200 patients a year. [Registry][atom], [Q3 release][q3]
- **A warning.** Oxford's Tebe-MRD trial, also in early disease, was stopped in June 2026: "Insufficient recruitment to main study". [Registry][mrd]
- **A rival.** IDEAYA has begun OptimUM-011, about 450 patients, same setting, **any** tissue type. It may finish first. [IDEAYA Q3][idya3]
- **DUET-UVEAL (planned):** Kimmtrak plus brenetafusp, first treatment in eye melanoma. In 17 patients: 29% responded, 8.1 months to progression, 70% alive at two years. For Kimmtrak alone: 11%, 3.4 months, 45%. This is the answer to IDEAYA. Small, not randomized. [SITC release][sitc]

### B9. Trial success rates, losers in
**All cancer drugs, 2011 to 2020:** final trial to filing 47.7% (495 cases). Final trial to approval 43.9%. [BIO][bio]

**Rule A, like PRISM:** final-stage trial, untreated advanced skin melanoma, PD-1 or PD-L1 mix against a PD-1 drug, result out by December 2026.

| Trial | Result |
|---|---|
| Relatlimab, RELATIVITY-047 | **Won.** 10.1 against 4.6 months, ratio 0.75 ([link][relat]) |
| Tucidinostat, HBI-8000-303 | **Won.** 11.7 against 7.4 months ([link][hbi]) |
| Encorafenib and binimetinib, STARBOARD (BRAF mutant only) | **Won.** 33.0 against 3.4 months, ratio 0.33 ([link][star]) |
| Epacadostat, ECHO-301 | Failed, 1.00 ([link][echo]) |
| Bempegaldesleukin, PIVOT IO 001 | Failed, 1.09 ([link][pivot]) |
| T-VEC, MASTERKEY-265 | Failed ([link][mk265]) |
| Lenvatinib, LEAP-003 | Failed; survival worse, 1.20 ([link][leap]) |
| Atezolizumab and cobimetinib, IMspire170 | Failed, 1.15 ([link][im170]) |
| Fianlimab | Failed, 0.845 ([link][fian]) |

**3 of 9.** Without the BRAF trial, 2 of 8. COMBI-i is left out because its control had no PD-1 drug; it also failed ([link][combi]).

**Rule B, like TEBE-AM:** randomized final-stage trial after PD-1 failure in skin melanoma. Tilsotolimod **failed** on survival (ratio 0.96). TIL cells **won** on time to progression (0.50); survival 25.8 against 18.9 months was not proven. **1 of 2, and 0 of 2 on survival.** Too few to lean on. [ILLUMINATE][ill], [TIL][til]

**Rule C, same drug type:** T-cell binders in solid tumors, final stage, survival reported. Kimmtrak (0.51), tarlatamab second line (0.60), tarlatamab first line (0.42). **3 of 3.** All in cancers with weak controls. I may have missed some. [Kimmtrak][asco3], [304][d304], [305][d305]

**Eye melanoma final trials:** selumetinib failed ([SUMIT][sumit]); Kimmtrak won; darovasertib won.

**Reading for TEBE-AM (inference).** Start at 44% to 48%. Move up for rule C and two shots on goal. Move down for the uncontrolled signal and rule B. A range of 40% to 55% is fair. The bear can argue 30%.

### B10. The frontier part
What each has shown, what comes next, and what I would count as proof.

| Program | Data so far | Next | What would count as proof |
|---|---|---|---|
| **Ovarian**, brenetafusp | Upkeep with bevacizumab: 4 of 11 responded, 10.8 months to progression. Alone, resistant disease: 48 patients, median survival 12.1 months ([ESMO-IO][r142]) | Randomized trial planned | A randomized gain of three months or more. Eleven patients is a hint |
| **Lung**, brenetafusp | Alone 3% of 36 responded; with chemotherapy 12% of 25; with pembrolizumab 1 of 8. "Activity in refractory NSCLC was limited" ([ESMO-IO][r142]) | None dated | Looks closed in late disease. Would need over 30% in first-line mixes |
| **Longer-lasting PRAME** (IMC-P115C) | None. Slipped from second half 2026 | 2027 or later ([Q3 release][q3]) | More responders than 17% at a dose given every few weeks |
| **Bowel and stomach**, PIWIL1 (IMC-R117C) | None. Up to 600 patients ([registry][piwil]) | 2027 | Any confirmed responses in bowel cancer, where immune drugs mostly fail |
| **HIV** (IMC-M113V) | 15 people stopped their pills. Virus return was delayed or held in 0 of 5 at 60 mcg, 1 of 5 at 120, 2 of 5 at 300. Past rate about 5% ([CROI 2025][hiv]) | Up to 1,200 mcg, first half 2027 | Four of ten or more holding under 200 copies for 24 weeks with no pills, against a control. Then a drop in the hidden virus |
| **Hepatitis B** (IMC-I109V) | One dose, 20 people. Small marker drop in 2 of 8 at the top dose; one serious reaction ([AASLD][hbv]) | None. Looks shelved | Loss of the surface marker after repeat doses |
| **Type 1 diabetes** (IMC-S118AI) | First patient October 2026 ([release][t1d]) | 154 patients, main completion November 2030 ([registry][t1dreg]) | Slower loss of the body's own insulin (C-peptide) at week 25, randomized, and no broad immune damage |
| **Eczema** (IMC-U120AI) | None in people | Filing due by end 2026 | Skin clearance in a randomized trial. Would not need the tissue type |

**Size.** HIV: over 500,000 people with the tissue type on pills ([deck][deck]). The Gates Foundation has rights to low-cost supply. Rivals: antibody mixes have held the virus in some people too (search summary). Diabetes: about 50,000 new patients a year with the tissue type. Caution: Tzield, the one drug that delays type 1 diabetes, sold only $54M in the US in 2024 after a $2.9B purchase (search summary, [Close Concerns][tz]).

**My view of the frontier value.** The autoimmune idea is the most original: calm T cells only where the target tissue is. It has no human data. HIV has the best human signal for its size. Together the infection programs cost $3.3M outside spend in nine months, so the price of these options is small.

## C. Guidance, consensus and record

- **2026 guidance:** no sales number. "Moderating" growth. Research cost up "modestly", slower than in 2025. Selling cost up a little to prepare for skin melanoma. $120M rebates in Q4. [Q4 call][q4call], [Q2 call][q2call]
- **Record:** good on sales; poor on dates. TEBE-AM slipped four times. The longer-lasting PRAME data slipped from 2026. Hepatitis B stopped quietly.
- **Q3 against forecasts:** sales $102.2M against about $113M; loss $0.28 against $0.12 (search summary). The shares rose 9.1% the next day, to $30.99.

| Consensus | 2026 | 2027 | 2028 | 2029 | 2030 |
|---|---|---|---|---|---|
| Sales $M, average | 436.9 | 479.1 | 533.6 | 731.7 | 897.4 |
| Low to high | 434 to 443 | 446 to 538 | 280 to 795 | 639 to 859 | 783 to 1,054 |
| Analysts | 9 | 9 | 10 | 5 | 5 |
| Earnings a share $ | -0.23 | -0.46 | -0.26 | 2.27 | 4.21 |

Source: FMP, 25 December 2026, secondary, in `raw/fmp_estimates.json`. StockAnalysis (16 December): 12 analysts, average target $59.3, range $33 to $84. FMP's own target average is $39, from few recent notes. [StockAnalysis][sa]

Recent notes: Mizuho hold $33 (16 Dec), H.C. Wainwright buy $80 (15 Dec), Goldman buy $79 (12 Nov), Morgan Stanley hold $42 (13 Nov). [StockAnalysis][sa]

## D. Capital

| | | |
|---|---|---|
| Ordinary shares, 31 October 2026 | 51,681,376 | [10-Q][q3bs] |
| of which without a vote | 734,397 | [10-K][k16] |
| Deferred shares (no value, no vote) | 5,793,501 | [10-K][k16] |
| Options | 10,713,054 at $30.99 average; 7,858,731 usable at $29.40 | [10-Q][q3bs] |
| Share awards | 913,757 | [10-Q][q3bs] |
| Shares from the notes | 4.25M at $94.70; at most 5.95M in a takeover | [pricing release][r81] |
| Cash and securities, 30 September 2026 | $901.3M | [Q3 release][q3] |

**Convertible notes.** $402.5M, 2.50%, due 1 February 2030. Sold February 2024. Conversion price $94.70. The company may call them from 5 February 2027 only if the shares trade above about $123. Holders can demand full repayment on a takeover. Market value $363.6M in September. No capped call. [Pricing release][r81], [10-Q][q3bs]. **In practice this is debt due in early 2030.**

**No other debt.** A $50M Pharmakon loan was repaid in November 2024. I found no royalty debt. Lease payments of $68.2M run to 2043 ($41.0M in today's money). Supply commitments $25.1M. [10-K][k], [10-Q][q3bs]

**Share sale program:** $250M with Jefferies since 2022, unused ([third-party summary][merlin] of the 10-Q).

**Options are not cheap money for holders.** 10.7M options are 21% of the share count, struck close to today's price.

**Value today (inference), at $29.08 on 24 December 2026:**
| | $M |
|---|---|
| Market value | 1,503 |
| Business value after cash and notes | 1,004, or 2.3 times 2026 sales |
| Same, counting rebates owed as debt | 1,181, or 2.7 times |

**Trading.** Average $9.0M a day over 20 days, $13.0M over 60. 52-week range $25.61 to $37.95. High $76.98 in February 2024. Short interest 7.6M shares, 15.4% of the float. [Prices][px], [Finviz][fv]

## E. Deals

**Own deals, last 24 months:** none of size. Medison and Er-Kim sell Kimmtrak in smaller countries ($30.9M in nine months). Medison paid $5M for South America. [10-Q][q3bs]

**Takeovers of like companies.** Rule: US-listed company, one or two approved cancer or rare tumor drugs, bought 2022 to 2026, price and sales both found. Losers in.

| Target, buyer, date | Price $M | Prior-year sales $M | Times sales | Premium |
|---|---|---|---|---|
| CTI BioPharma, Sobi, May 2023 | 1,700 | 53.9 | 31.5 | 89% ([link][cti]) |
| ImmunoGen, AbbVie, Nov 2023 | 10,100 | 454 (Q3 times four) | 22 | not stated ([link][imgn]) |
| SpringWorks, Merck KGaA, Apr 2025 | 3,900 | 191.6 | 20 | 26% to 20-day average ([link][swtx]) |
| Blueprint, Sanofi, Jun 2025 | 9,100 | 508.8 | 18 | 27% ([link][bpmc]) |
| Day One, Servier, Mar 2026 | 2,500 | 155.4 | 16 | 68% ([link][dawn]) |
| Deciphera, Ono, Apr 2024 | 2,400 | 163.4 | 15 | 75% ([link][dcph]) |
| Epizyme, Ipsen, Jun 2022 | 247 | 37.4 | 6.6 | 144% to 30-day average ([link][epzm]) |
| Y-mAbs, SERB, Aug 2025 | 412 | 87.7 | 4.7 | 105% ([link][ymab]) |
| Clovis, Rubraca only, sold in bankruptcy, Apr 2023 | 70 up front | about 130 | 0.5 | none ([Willkie][clvs], price from a search summary) |

Sales are from company XBRL data, listed in section I. **Immunocore's shares trade at 3.4 times 2026 sales.** Fast growers with room to run got 15 to 30 times. Slow or troubled ones got 0.5 to 7. A buyer would also have to repay the notes at par. Immunocore today looks like the second group; a TEBE-AM win would move it to the first.

**Two views.** Y-mAbs' multiple gives about $2.1B, or $38 to $40 a share after cash and rebates (inference: 437 times 4.7, plus 322, over 60M to 62M diluted shares). So even a slow grower's price is above today's.

## F. Costs

| $M | 2023 | 2024 | 2025 | 9M 2025 | 9M 2026 |
|---|---|---|---|---|---|
| Net sales | 238.7 | 310.0 | 400.0 | 295.5 | 324.8 |
| Cost of sales | 1.0 | 2.7 | 5.1 | | 2.2 |
| Research | 163.5 | 222.2 | 274.9 | 196.0 | 209.8 |
| Selling and overhead | 144.5 | 155.8 | 165.4 | 122.8 | 122.2 |
| Net loss | 55.3 | 51.1 | 35.5 | 5.5 | 2.1 |
| Cash from operations | 2.9 | 26.1 | -10.7 | | 22.2 |

**Research by line, outside spend, $M**
| | 2023 | 2024 | 2025 | 9M 2026 |
|---|---|---|---|---|
| PRAME drugs | 54.8 | 90.4 | 82.6 | 65.5 |
| Kimmtrak trials | 16.0 | 31.2 | 40.8 | 30.4 |
| Infection (HIV, hep B) | 5.1 | 6.7 | 6.5 | 3.3 |
| Other, includes autoimmune and PIWIL1 | 23.2 | 23.7 | 59.7 | 36.4 |
| Pay | 38.2 | 43.7 | 49.9 | 42.2 |

Sources: [10-K 2025][k], [10-Q][q3bs]. The company does not split out autoimmune.

- **Nine-month cash flow flatters.** Rebates owed rose $43.8M in the period. Without that, cash from operations was about -$22M (inference). Q4 will show a large outflow.
- **Stock pay:** $37.7M in 2025; $25.4M in nine months of 2026. **Capital spending:** $4.3M in 2025.
- **Tax:** UK losses $525.5M and US losses $73.6M at December 2025 ([10-K tax table][k72]); a later summary says $773.7M and $113.6M ([merlin][merlin]). A full reserve sits against most of it. UK patent income is taxed at 10%. UK research credits were $5.3M in nine months.
- **Profit from Kimmtrak alone (inference):** 2025 sales of $400M less cost of sales, less all selling and overhead, is about $230M before research. The market pays about 4 to 5 years of that.

## G. Customers and regions

Four US wholesalers made up 23%, 23%, 17% and 18% of 2025 sales ([10-K][k]). US 63%, Europe 32%, other 5% in nine months of 2026. Large European payers set price by country deal. Medicare: makers must refund part of the price of drug left in the vial; Kimmtrak has a 45% allowance against 10% for most, and expects no refunds ([third-party summary][merlin] of the 10-K).

## H. Management and insiders

- CEO Bahija Jallal (pay $10.9M in 2025), CFO Travis Coy (since January 2025), medical chief Mohammed Dar, commercial chief Ralph Torbay. [Proxy][proxy]
- **Research chief David Berman left in February 2026 and was not replaced.** He sold about 260,000 option shares at $35 to $40 between September and December 2025. [Release][r123], FMP insider file.
- **No open-market buying by executives** in the file (100 rows back to February 2024). Small tax sales in February 2026.
- **One large outside buyer:** Baker Brothers, with a board seat, bought about 807,000 shares near $29.60 in March 2025, about $24M. That is close to today's price. (`raw/fmp_insider_trades.json`)
- **Owners, April 2026:** Wellington 10.1%, RTW 9.6%, Fidelity 8.6%, PRIMECAP 7.4%, T. Rowe 6.0%, Bellevue 5.5%, Tang 5.1%, directors and officers 10.1%. [Proxy][proxy] Since then Point72 disclosed 5.2%, partly through the notes; Bellevue fell to 4.4% ([merlin][merlin]).
- No material lawsuit, no weakness in controls, no auditor change found. 524 staff, 276 in research. [10-K][k]

## I. The market

### Rivals in eye melanoma
| | Kimmtrak | Darovasertib plus crizotinib | Hepzato |
|---|---|---|---|
| Form | Weekly drip | Pills | Liver wash in theater |
| Tissue type | Only HLA-A*02:01 | Any | Any |
| Proof | Survival, randomized | Time to progression, randomized: 6.9 against 3.1 months, ratio 0.42. 37.1% responded | Response, one arm |
| In HLA-A*02:01, untreated | 21.6 months median survival, 378-patient trial | 13 patients: 36% responded, 27.1 months median survival | |
| After Kimmtrak | | 15 patients: 36% responded, 5.7 months to progression | |
| Harm | Fever reaction, first doses | Diarrhea 82%, swelling 70%; 8.9% stopped | |
| Dates and sales | On sale | FDA date 30 May 2027 | 2026 sales $115M to $117M |

Sources: [FDA date][daro], [ESMO release][idyaesmo], [Delcath][dcth].

**What it means.** Without the tissue type, darovasertib takes a group Kimmtrak never had. The threat is a broad label or US guidelines that list it for all. Most likely early use is **after** Kimmtrak, which hurts little except where doctors now treat past progression. Management: "I see KIMMTRAK being very much anchored in first line." [Q2 call][q2call]

### Sales of one-cancer drugs after year four, and what a second use added
Rule: first US approval 2012 to 2021 for one narrow tumor type, with at least four years of sales visible in filings. Two exceptions: Optune (first approved 2011, main use 2015), and Tazverik, kept as a loser though its sales line ended when it was bought. $M.

| Drug (company) | Sales path | Second use | Verdict |
|---|---|---|---|
| Cabozantinib (Exelixis), thyroid 2012 | 15, 25, 34, then 135 in 2016; company 1,611 in 2022 | Kidney 2016 | Huge |
| Libtayo (Regeneron), one skin cancer 2018 | 869 (2023), 1,217, 1,453 (2025) | Lung 2021 | Huge |
| Welireg (Merck), rare inherited 2021 | 218 (2023), 509, 716 (2025) | Kidney late 2023 | Large |
| Ayvakit (Blueprint), rare stomach tumor 2020 | company 204 (2022), 249, 509 (2024) | Mast cell disease 2021 | Large, not a cancer line |
| Zepzelca (Jazz), small-cell lung 2020 | 247 (2021), 289 (2023), 320, 307 (2025) | Earlier line, October 2025 | Flat, then +15% in the first quarter after |
| Qinlock (Deciphera), 2020 | 42, 96, 134, 163 (2023) | None | Still growing 22% in year 3 to 4 |
| Danyelza (Y-mAbs), 2020 | 21, 35, 65, 85, 88 (2024) | None | Stalled at year 4 |
| Xpovio (Karyopharm), 2019 | 108, 210, 157, 146, 145, 146 (2025) | Lymphoma, earlier myeloma | Flat for four years |
| Nerlynx (Puma), 2017 | 251 (2018), 272, 225, 253, 228, 236, 231, 228 (2025) | Metastatic breast 2020 | Flat; second use added nothing visible |
| Rubraca (Clovis), 2016 | 95, 143, 165, 149 (2021) | Prostate 2020 | Fell, then bankrupt in December 2022 |
| Optune (Novocure), brain 2011 and 2015 | 83 (2016), 177, 248, 351, 494, 535, 538, 509, 605, 655 (2025) | Lung 2024: about $5M a quarter | Flat 2020 to 2023; second use tiny |
| Zynlonta (ADC Therapeutics), 2021 | 75 (2022), 69, 71, 81 (2025) | None yet | Flat |
| Tazverik (Epizyme), 2020 | 37 (2021) | Lymphoma 2020 | Pulled from sale March 2026 on safety |
| **Kimmtrak**, 2022 | 141, 239, 310, 400, about 437 (2026 consensus) | | Slowing to 9% in year 5 |

Figures are company revenue, so some include license income. Sources: company XBRL files for [Exelixis][f1], [Blueprint][f2], [Deciphera][f3], [Y-mAbs][f4], [Karyopharm][f5], [Puma][f6], [Clovis][f7], [Novocure][f8], [ADC][f9], [Epizyme][f10]; [Regeneron][regn]; [Merck 2024][mrk24], [Merck 2025][mrk25]; [Jazz][jazz]; [Tazverik recall][taz]. Some Zepzelca years, Novocure's lung sales and the 2025 Exelixis split come from search summaries.

**Count.** Of the 13 others, 4 grew strongly after year four. All four had a second use in a **bigger** disease. One more (Qinlock) was still growing when bought. The other eight went flat, fell or were pulled. A second use of similar size or weaker benefit (Xpovio, Nerlynx, Rubraca, Optune) added little. **TEBE-AM would be a use about four times larger, with a survival claim, so it fits the winning pattern.** ATOM is about the same size as the current use.

## J. The two cases

### What the market may fear
- Kimmtrak is near its peak. Jefferies cut to hold in March 2026: "nearing peak sales" and "shots on goal look risky" ([Yahoo][jef]).
- Darovasertib takes some patients from mid-2027.
- TEBE-AM fails, and the company keeps spending $275M or more a year on research.
- The cash is smaller than it looks.
- Delays and a departed research chief.

### What it may hope
- One trial could open a group four times larger, with a sales force and doctors already in place.
- The base business pays for almost everything: the nine-month loss was $2M.
- Cheap against past takeovers.

### Strongest bear case
Sales have stopped growing in the US once stocking is evened out over two quarters. Gross sales fell this year. In 2027 a pill arrives with 27-month survival in a small group with the same tissue type. TEBE-AM is an open-label trial that rests on 60 uncontrolled patients, in a setting where nothing has proved longer life. Even if it wins, Amtagvi, Tudriqev and perhaps anzu-cel will be there first. PRISM is a one-in-three shot in 2028 or later. If TEBE-AM fails, sales drift down to $300M to $400M. At 1.5 to 2.5 times sales plus $322M of real cash, the shares are worth about $15 to $25 (inference: 300 times 1.5 or 400 times 2.5, plus 322, over 52M shares).

### Strongest bull case
Kimmtrak doubled five-year survival. No rival has survival proof. The US list price still rises 5% a year. Before research the business makes about $230M a year, and it is protected to 2035. TEBE-AM has two shots at a weak control group, with a drug type that has won all three of its survival trials. Deaths are slower than planned. A win brings a survival claim no rival has, in up to 4,000 patients, sold by the same team. At 25% to 35% share and $300,000 to $400,000 a patient that adds $300M to $560M a year (inference). At 5 times $900M of sales in 2030, plus cash, the shares would be worth over $75 at that date (inference: 4,500 plus 322, over 62M diluted shares, is $78). DUET-UVEAL, ovarian, HIV and autoimmune come on top at small cost.

### Could sales grow 15% a year or more for five years?
From $437M in 2026 that needs **$879M in 2031**.
- Eye melanoma alone: no. Its ceiling is about $560M to $620M, plus price, less darovasertib.
- With a TEBE-AM win and approval in 2028: yes, in the good case. $500M from eye melanoma plus $380M from skin melanoma gets there. That is about 1,000 to 1,250 skin patients, at $300,000 to $380,000 each, or 25% to 32% of the company's own count.
- The five analysts who look out to 2030 have $897M, or 19.7% a year from 2026.
- So the whole growth case is one trial. PRISM is too late to help much before 2031.

## K. Dates ahead

| When | What | Kind | What it could change |
|---|---|---|---|
| January 2027 | JPMorgan health conference; new goals | expected | HIV date, autoimmune filing, hepatitis B |
| Late February 2027 | Q4 results | expected | US rebound or not; cash after $120M rebates |
| 5 February 2027 | Notes may be called | reported | Nothing at this price |
| First half 2027 | HIV at doses up to 1,200 mcg | guidance | First real proof test outside cancer |
| First half 2027 | Anzu-cel (Immatics) first result | guidance | A win helps the PRAME idea and adds a rival |
| **Q2 2027** | **TEBE-AM survival** | guidance | The main event |
| 30 May 2027 | FDA decision on darovasertib | reported | Watch if the label covers all tissue types |
| 2027 | Longer-lasting PRAME; PIWIL1 data | guidance | First look at bowel cancer |
| 2027 | Start of DUET-UVEAL and an ovarian trial | guidance | Spending |
| Late 2027 | PRISM enrollment complete | guidance | |
| Late 2027 to 2028 | TEBE-AM filing and decision | inference | First skin melanoma sales |
| 2027 to 2028 | Lifileucel first-line look | [release][iova] | Fewer later-line patients |
| March 2028 | TEBE-AM registry completion | registry | The real backstop date |
| 2028 | ATOM enrollment complete | guidance | |
| January 2029 | US rare-disease protection ends | inference | Little, because of patents |

## L. Unit economics

- Net sales a patient-year: about $400,000 worldwide (inference); list $22,050 a vial, or about $1.1M for 52 weekly vials before discounts.
- Cost of sales: about 1% of sales.
- Selling and overhead: 38% of sales in nine months of 2026, down from 61% in 2023.
- Research: 65% of sales in nine months of 2026.
- A skin melanoma patient would likely stay on a shorter time than 14 months, since the disease moves faster. No figure is published, so the good case uses less per patient.

## Accounts: what is in the files

`processed/accounts.csv` has 1,517 rows: US dollar accounts 2022 to Q3 2026 with quarters worked out, and pound accounts 2020 to 2022 kept apart. `processed/accounts_checks.csv` has 217 add-up checks. One does not tie: 2023 liabilities are $978,000 too high because a later filing moved a lease item and both tags remain in the data.

`raw/` holds 11 trial-registry records with contact blocks and site names removed, the insider file and the FMP estimates.

## Checks on the first look (`screen/frontier/backed.md`)

- Price, market value and the 1% fall in Q3 sales: confirmed.
- Cash of $466M net: I get $499M on face value of the notes, and about $322M after rebates owed. The first look did not count the rebates.
- "Real growth near 10%": it is the company's figure. My two-quarter check gives 8.1% in total and 4.3% in the US.
- "Skin cancer trial reports in the second quarter of 2027": confirmed as the company's date; the registry says March 2028.

[q3]: https://www.immunocore.com/investors/news/press-releases/detail/138/immunocore-reports-third-quarter-financial-results-and-provides-a-business-update
[q3bs]: https://www.sec.gov/Archives/edgar/data/1671927/000167192726000035/R2.htm
[q325]: https://www.sec.gov/Archives/edgar/data/1671927/000167192725000018/R2.htm
[k]: https://www.sec.gov/Archives/edgar/data/1671927/000167192726000005/R10.htm
[k1]: https://www.sec.gov/Archives/edgar/data/1671927/000167192726000005/R1.htm
[k2]: https://www.sec.gov/Archives/edgar/data/1671927/000167192726000005/R2.htm
[k16]: https://www.sec.gov/Archives/edgar/data/1671927/000167192726000005/R16.htm
[k72]: https://www.sec.gov/Archives/edgar/data/1671927/000167192726000005/R72.htm
[proxy]: https://www.sec.gov/Archives/edgar/data/1671927/000114036126015122/ny20070395x1_def14a.htm
[q2call]: https://www.webull.com/news/15695769830884352
[q4call]: https://www.fool.com/earnings/call-transcripts/2026/02/25/immunocore-imcr-q4-2025-earnings-call-transcript/
[wac]: https://www.immunocore.com/download_file/force/321/0
[deck]: https://d1io3yog0oux5.cloudfront.net/_d0904be3368637e2a4e048b08ccc3dd9/immunocore/db/2265/23007/pdf/IMCR_Corporate_Deck_November_2026.pdf
[tebeam]: https://clinicaltrials.gov/study/NCT05549297
[prism]: https://clinicaltrials.gov/study/NCT06112314
[atom]: https://clinicaltrials.gov/study/NCT06246149
[mrd]: https://clinicaltrials.gov/study/NCT05315258
[piwil]: https://clinicaltrials.gov/study/NCT06840119
[t1dreg]: https://clinicaltrials.gov/study/NCT07493122
[hbvreg]: https://clinicaltrials.gov/study/NCT05867056
[suprame]: https://clinicaltrials.gov/study/NCT06743126
[jitc]: https://pmc.ncbi.nlm.nih.gov/articles/PMC10254987/
[ill]: https://pubmed.ncbi.nlm.nih.gov/40048691/
[til]: https://pubmed.ncbi.nlm.nih.gov/36477031/
[asco3]: https://ascopost.com/articles/2023/11-november/three-year-overall-survival-with-tebentafusp-in-previously-untreated-advanced-uveal-melanoma/
[d304]: https://pubmed.ncbi.nlm.nih.gov/40454646/
[d305]: https://pubmed.ncbi.nlm.nih.gov/42929702/
[daro]: https://www.onclive.com/view/fda-accepts-nda-grants-priority-review-to-darovasertib-plus-crizotinib-in-metastatic-uveal
[idyaesmo]: https://finviz.com/news/403760/ideaya-biosciences-and-servier-announce-data-from-three-clinical-trials-at-esmo-2026-supporting-the-potential-of-darovasertib-to-become-a-foundational-new-therapy-for-patients-across-the-treatment-journey-of-uveal-melanoma
[idya3]: https://finviz.com/news/413961/ideaya-biosciences-reports-financial-results-for-the-third-quarter-2026-and-provides-a-business-update
[dcth]: https://finviz.com/news/419283/delcath-systems-reports-70-revenue-growth-in-q3-2026-and-raises-full-year-guidance-to-115-million-117-million
[asco26]: https://www.immunocore.com/investors/news/press-releases/detail/131/immunocore-presents-updated-phase-1-data-of-brenetafusp-in-patients-with-heavily-pretreated-advanced-melanoma
[hbi]: https://www.targetedonc.com/view/tucidinostat-plus-nivo-improves-pfs-vs-nivo-alone-in-advanced-melanoma
[star]: https://www.cancernetwork.com/view/encorafenib-binimetinib-plus-pembrolizumab-extends-pfs-in-braf-v600-melanoma
[relat]: https://pubmed.ncbi.nlm.nih.gov/34986285/
[echo]: https://pubmed.ncbi.nlm.nih.gov/31221619/
[pivot]: https://pubmed.ncbi.nlm.nih.gov/37651676/
[mk265]: https://pubmed.ncbi.nlm.nih.gov/35740539/
[leap]: https://pubmed.ncbi.nlm.nih.gov/40885529/
[im170]: https://pubmed.ncbi.nlm.nih.gov/33309774/
[combi]: https://pubmed.ncbi.nlm.nih.gov/35030011/
[sumit]: https://pubmed.ncbi.nlm.nih.gov/29528792/
[fian]: https://finviz.com/news/355040/regeneron-provides-update-on-phase-3-trial-of-fianlimab-lag-3-inhibitor-combination-in-first-line-unresectable-or-metastatic-melanoma
[hbv]: https://www.immunocore.com/investors/news/press-releases/detail/120/immunocore-presents-phase-1-data-for-hepatitis-b-candidate-at-aaslds-the-liver-meeting
[hiv]: https://www.immunocore.com/investors/news/press-releases/detail/112/immunocore-presents-initial-multiple-ascending-dose-data-for-hiv-functional-cure-candidate-in-an-oral-presentation-at-croi-2025
[t1d]: https://www.immunocore.com/investors/news/press-releases/detail/136/immunocore-announces-first-patient-dosed-in-the-phase-1-trial-of-imc-s118ai-its-first-tissue-specific-autoimmune-candidate-for-patients-with-type-1-diabetes
[sitc]: https://www.immunocore.com/investors/news/press-releases/detail/139/immunocore-presents-promising-data-from-phase-12-trial-cohort-evaluating-brenetafusp-plus-kimmtrak-tebentafusp-tebn-in-metastatic-uveal-melanoma
[gba]: https://www.g-ba.de/downloads/91-1455-1022/2024-06-25_Current-Version_Tebentafusp_D-995_EN.pdf
[nice]: https://nice.org.uk/guidance/TA1027/chapter/information-about-tebentafusp
[smc]: https://scottishmedicines.org.uk/media/10462/tebentafusp-kimmtrak-resubmission-final-june-2026-for-website.pdf
[seer]: https://pubmed.ncbi.nlm.nih.gov/29765944/
[eu1]: https://pubmed.ncbi.nlm.nih.gov/39726825/
[eu2]: https://pubmed.ncbi.nlm.nih.gov/17498805/
[uk88]: https://pubmed.ncbi.nlm.nih.gov/42640561/
[label]: https://dailymed.nlm.nih.gov/dailymed/services/v2/spls/24a49f57-d2fc-4ffe-9eb1-fe0460c6b067.xml
[anzu]: https://finviz.com/news/358412/immatics-presents-clinical-activity-and-response-dynamics-of-anzu-cel-prame-cell-therapy-at-2026-asco-annual-meeting
[iova]: https://www.sec.gov/Archives/edgar/data/1425205/000110465926123030/tm2628901d1_ex99-1.htm
[repl]: https://finviz.com/news/409818/replimune-reports-fiscal-second-quarter-2027-financial-results-and-provides-corporate-update
[imtx]: https://finviz.com/news/419836/immatics-announces-third-quarter-2026-financial-results-and-business-update
[intis]: https://www.cancernetwork.com/view/intismeran-plus-pembrolizumab-reduces-recurrence-risk-in-resected-melanoma
[tz]: https://cckb.closeconcerns.com/r/c38c47d9/pdf
[bio]: https://www.cphi-online.com/46/resourcefile/11/36/30/2021%20Clinical%20Development%20Success%20Rates%202011-2020%20v17.pdf
[sa]: https://stockanalysis.com/stocks/imcr/forecast/
[px]: https://stockanalysis.com/api/symbol/s/imcr/history?range=1Y&period=Daily
[fv]: https://finviz.com/quote.ashx?t=IMCR
[merlin]: https://www.merlintrader.com/?p=43109
[jef]: https://finance.yahoo.com/markets/stocks/articles/jefferies-downgrades-immunocore-holdings-plc-170007674.html
[cti]: https://www.biospace.com/sobi-to-acquire-cti-biopharma
[imgn]: https://www.sec.gov/Archives/edgar/data/1551152/000110465923122241/tm2331814d1_ex99-1.htm
[swtx]: https://pharmaphorum.com/news/merck-agrees-39-billion-takeover-springworks
[bpmc]: https://www.statnews.com/2025/06/02/sanofi-blueprint-immunology-ayvakit-acquisition/
[dawn]: https://www.aol.com/articles/servier-buy-day-one-biopharma-153615775.html
[dcph]: https://www.sec.gov/Archives/edgar/data/1654151/000119312524119762/d831713dex991.htm
[epzm]: https://www.biospace.com/ipsen-to-acquire-epizyme-expanding-its-portfolio-in-oncology
[ymab]: https://www.sec.gov/Archives/edgar/data/1722964/000110465925073993/tm2522584d1_ex99-1.htm
[clvs]: https://www.willkie.com/news/2023/04/willkie-advises-clovis-oncology-in-ch11-sale-of-rubraca-cancer-drug
[regn]: https://finviz.com/news/293129/regeneron-reports-fourth-quarter-and-full-year-2025-financial-and-operating-results
[mrk24]: https://www.merck.com/?p=3663043
[mrk25]: https://www.merck.com/wp-content/uploads/sites/124/2026/02/4Q25-Merck-Earnings-Announcement.pdf
[jazz]: https://tools.prnewswire.com/en-us/live/20813/release/20260224EN93982
[taz]: https://www.targetedonc.com/view/tazemetostat-withdrawn-from-all-trials-and-markets-due-to-safety-concerns
[f1]: https://data.sec.gov/api/xbrl/companyfacts/CIK0000939767.json
[f2]: https://data.sec.gov/api/xbrl/companyfacts/CIK0001597264.json
[f3]: https://data.sec.gov/api/xbrl/companyfacts/CIK0001654151.json
[f4]: https://data.sec.gov/api/xbrl/companyfacts/CIK0001722964.json
[f5]: https://data.sec.gov/api/xbrl/companyfacts/CIK0001503802.json
[f6]: https://data.sec.gov/api/xbrl/companyfacts/CIK0001401667.json
[f7]: https://data.sec.gov/api/xbrl/companyfacts/CIK0001466301.json
[f8]: https://data.sec.gov/api/xbrl/companyfacts/CIK0001645113.json
[f9]: https://data.sec.gov/api/xbrl/companyfacts/CIK0001771910.json
[f10]: https://data.sec.gov/api/xbrl/companyfacts/CIK0001571498.json
[r100]: https://www.immunocore.com/investors/news/press-releases/detail/100/immunocore-reports-third-quarter-financial-results-and-provides-a-business-update
[r110]: https://www.immunocore.com/investors/news/press-releases/detail/110/immunocore-reports-fourth-quarter-and-full-year-2024-financial-results-and-provides-a-business-update
[r114]: https://www.immunocore.com/investors/news/press-releases/detail/114/immunocore-reports-first-quarter-financial-results-and-provides-a-business-update
[r117]: https://www.immunocore.com/investors/news/press-releases/detail/117/immunocore-reports-second-quarter-financial-results-and-provides-a-business-update
[r119]: https://www.immunocore.com/investors/news/press-releases/detail/119/immunocore-reports-third-quarter-financial-results-and-provides-a-business-update
[r12]: https://www.immunocore.com/investors/news/press-releases/detail/12/immunocore-reports-2022-financial-results-and-provides-business-update
[r122]: https://www.immunocore.com/investors/news/press-releases/detail/122/immunocore-announces-2026-strategic-priorities-at-44th-annual-j-p-morgan-healthcare-conference
[r123]: https://www.immunocore.com/investors/news/press-releases/detail/123/immunocore-announces-rd-leadership-evolution
[r125]: https://www.immunocore.com/investors/news/press-releases/detail/125/immunocore-reports-fourth-quarter-and-full-year-2025-financial-results-and-provides-a-business-update
[r129]: https://www.immunocore.com/investors/news/press-releases/detail/129/kimmtrak-doubles-the-likelihood-of-being-alive-at-five-years-for-first-line-hla-a02-01-patients-with-metastatic-uveal-melanoma
[r130]: https://www.immunocore.com/investors/news/press-releases/detail/130/immunocore-reports-first-quarter-financial-results-and-provides-a-business-update
[r133]: https://www.immunocore.com/investors/news/press-releases/detail/133/immunocore-reports-second-quarter-financial-results-and-provides-a-business-update
[r135]: https://www.immunocore.com/investors/news/press-releases/detail/135/immunocore-announces-achievement-of-target-enrollment-in-registrational-tebe-am-trial-with-kimmtrak-tebentafusp-in-previously-treated-advanced-melanoma
[r142]: https://www.immunocore.com/investors/news/press-releases/detail/142/immunocore-presents-phase-1-data-for-brenetafusp-monotherapy-and-in-combination-with-bevacizumab-in-hla-a02-01-positive-women-with-advanced-ovarian-cancer-during-an-oral-presentation-at-esmo-immuno-oncology-2026
[r25]: https://www.immunocore.com/investors/news/press-releases/detail/25/immunocore-reports-third-quarter-2022-financial-results-and-provides-business-update
[r27]: https://www.immunocore.com/investors/news/press-releases/detail/27/immunocore-reports-second-quarter-2022-financial-results-and-provides-business-update
[r39]: https://www.immunocore.com/investors/news/press-releases/detail/39/immunocore-reports-first-quarter-2022-financial-results-and-provides-business-update
[r7]: https://www.immunocore.com/investors/news/press-releases/detail/7/immunocore-reports-first-quarter-2023-financial-results-and-provides-business-update
[r70]: https://www.immunocore.com/investors/news/press-releases/detail/70/immunocore-reports-second-quarter-2023-financial-results-and-provides-business-update
[r77]: https://www.immunocore.com/investors/news/press-releases/detail/77/immunocore-reports-third-quarter-2023-financial-results-and-provides-business-update
[r81]: https://www.immunocore.com/investors/news/press-releases/detail/81/immunocore-prices-upsized-convertible-senior-notes-offering
[r84]: https://www.immunocore.com/investors/news/press-releases/detail/84/immunocore-reports-fourth-quarter-and-full-year-2023-financial-results-and-provides-a-business-update
[r89]: https://www.immunocore.com/investors/news/press-releases/detail/89/immunocore-reports-first-quarter-financial-results-and-provides-a-business-update
[r90]: https://www.immunocore.com/investors/news/press-releases/detail/90/immunocore-converts-phase-23-tebe-am-clinical-trial-into-registrational-phase-3-trial-evaluating-kimmtrak-for-previously-treated-advanced-cutaneous-melanoma
[r96]: https://www.immunocore.com/investors/news/press-releases/detail/96/immunocore-reports-second-quarter-financial-results-and-provides-a-business-update
