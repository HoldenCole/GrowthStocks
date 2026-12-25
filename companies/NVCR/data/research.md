# Novocure (Nasdaq: NVCR): research dossier

As of 25 Dec 2026. Share price **$12.90** (23 Dec close, valuation date); $13.05 on 24 Dec. [S] [Price history][px] December year end, US accounting rules, US domestic filer. Dollars in millions unless marked.

**Where it is run from.** Jersey company since 2000. Its registered principal office is in St Helier, Jersey. [R] [10-K][k] But day-to-day management is in **Switzerland**: the tax note says so, and it pays Swiss tax. [R] [Tax note][r23] Global head office: Baar, Switzerland (leased). US flagship: Portsmouth, New Hampshire (owned). Research: Haifa, Israel (leased). [R] [10-K][k] The CEO's contract is with the Baar company and says he works in central Switzerland. [R] [Contract][ceo] **So: legal home Jersey, run from Switzerland, about 58% of sales in the US.**

Labels: [R] reported by the company, a regulator or a journal. [G] management guidance or claim. [C] broker estimate. [I] my inference or sum. [S] secondary source; all call transcripts are third-party text. **"Extract"** means I saw only a search result's extract. Treat those as weaker.

Files: `processed/facts.csv` (446 inputs), `processed/accounts.csv` (7,602 rows, 2015 to Q3 2026, plus country, product and patient rows), `processed/accounts_checks.csv` (488 checks; 2 gaps, both 2016 and explained), `raw/` (broker estimates and insider trades, 101 trials of this method, 59 FDA records).

Words used: **TTFields** = the electric fields. **Array** = the sticky pad that carries them. **Gio** = brain device. **Lua** = lung device, also used for mesothelioma. **Pax** = pancreas device. **Mya** = device for cancer that spread to the brain. **GBM** = glioblastoma, the main brain cancer. **HR** = hazard ratio: 0.80 means 20% fewer deaths at any time; a range that crosses 1 means no proof. **Earlier-period revenue** = money booked now for care given in past quarters. **MGMT** = a gene marker that predicts response to chemotherapy.

## The 10 facts that matter most for valuation

1. **A second team has now tested the method, and it is a rival.** Healthy Life of Jiangsu won Chinese approval in December 2026. Its randomised brain trial reported survival of 27.57 against 19.93 months, HR 0.628. That matches Novocure's own 0.63. It supports the science and ends the Chinese monopoly. [S] [TMTPost][tmt]. No journal paper found, and patient numbers not given.
2. **The brain business still grows about 10%.** Gio patients +10.6% in a year. Japan +25%, Germany +10%, US +7%, France -1%. [R] [Q3][q3], [I]. Sales growth is **about 14%, not 16%,** without earlier-period revenue. [I] on [10-Q note][r34]
3. **Medicare pays far below list.** It allowed about **$15,659 a month in 2024**, against a US list price of $24,700. Only 833 patients in traditional Medicare used the device that year. [R] [Medicare data][m24], [Japan ministry paper][jp]
4. **The pancreas launch stalled in its second full quarter.** New prescriptions 418, then 238. Patients 285, then 276. Sales $3.7M, booked mostly when cash arrives. [R] [Q2][q2], [Q3][q3]. Management blames a rival drug launch that swamped clinics. [G] [S] [Q3 call][c3]
5. **The pancreas trial is weaker than the headline.** Survival gain 2.0 months, HR 0.82 (0.68 to 0.99). More device patients withdrew consent: **13.0% against 4.9%**. Fewer device patients became operable: 7.0% against 10.1%. [R] [FDA summary][paxs]
6. **Four of seven main randomised trials met their goal.** One of those four was still refused by the FDA. None used a dummy device. [R] (Section B4)
7. **Next big trial results are far off.** KEYNOTE D58 in brain cancer: first half of 2029. LUNAR-2 in lung: registry says October 2028. [R] [D58][d58], [Registry][l2]
8. **Costs are now under control, but share pay hides the loss.** Q3 adjusted EBITDA was +$15.7M. The operating loss was -$6.2M. Share pay was $17.5M. [R] [Q3][q3]
9. **Dilution is twice what the idea page showed.** 9.6M options at an average $28.06, mostly worthless today, **plus 10.8M stock units**. Together 17% of shares. [R] [10-Q][tq3]. Holders passed a bigger share plan by only 50.3% to 49.7%. [R] [Vote][agm]
10. **Brokers expect less than the board's own target.** The board set $865M of 2027 sales for full payout in March 2025. Brokers expect about $805M. [R] [Proxy][prx], [C] [Forecasts][fc]

## Corrections to the idea page

| It said | Now |
|---|---|
| Option strike MISSING; 9.6M options would add 8% | $28.06 average. It left out 10.8M stock units |
| "The science failed twice in 2026" | TRIDENT failed. The brain-spread trial (METIS) met its main goal; the FDA refused because the benefit was uncertain. It is a failure to win approval, not a failed trial |
| 276 patients "used the pancreatic device in Q3" | 276 is the count on 30 September |
| Rivals in China "are building similar devices" | Two Chinese devices are **approved**: December 2025 and December 2026 |
| Trial, refusal, D58 and guideline news cited to news sites | Replaced below by company filings and FDA papers |

## MISSING

| Item | What was tried |
|---|---|
| Months on treatment, by product | Not in the 10-K, 10-Q or releases. I infer it (B2). Trials give device time |
| Share of claims refused; private and Medicare Advantage share of sales | 10-K gives no figure; four searches |
| New brain prescriptions in 2026 | Company stopped reporting them from Q1 2026 |
| Overall survival in METIS | Abstract does not give it; no results on the registry |
| TRIDENT range around its HR, tumour-growth data, subgroups | Not in the release. Two searches for the ASTRO talk |
| Full text of the FDA's refusal of Mya | Only the company's words are public |
| Paper for the Chinese survival trial; patient numbers | Journal and news searches |
| Prices of the Chinese devices | Articles say not disclosed |
| French tariff; current official German price | Legifrance and AMELI refused or failed. German list price comes from the Japanese paper |
| Key patents one by one, end dates by country, split of method and array | 10-K gives only a US range. Google Patents failed. The older 10-K's patent section was not read |
| Success rate for randomised device trials | Found only a related figure (B5) |
| Losing deals among cancer-device peers, with prices | Two searches failed. ViewRay's end is unverified here |
| Full ownership table in the proxy | Page cut off; 13G filings used |
| Reason the former CEO left; reason for the COO's share sale | Neither filing says |
| US long-lived assets by country; legal cases by name | 10-K names no case |
| Causes of moves on 4 June, 3 and 14 December | 14 December is the guideline day; the other two not found |

## A. Segments

One reporting segment. No profit by product or country. [R] [10-K][k]

| $M | 2023 | 2024 | 2025 | 9M 25 | 9M 26 |
|---|---|---|---|---|---|
| United States | 349.7 | 391.8 | 385.6 | 284.0 | 310.8 |
| Germany | 60.2 | 65.3 | 79.4 | 58.1 | 72.8 |
| France | 11.7 | 55.7 | 76.2 | 55.9 | 62.9 |
| Japan | 31.7 | 32.6 | 37.8 | 27.6 | 36.5 |
| Other markets | 32.8 | 42.5 | 56.9 | 40.6 | 52.7 |
| China, through Zai Lab | 23.2 | 17.4 | 19.4 | 14.8 | 15.2 |
| **Revenue** | **509.3** | **605.2** | **655.4** | **481.0** | **551.0** |
| of which earlier periods | 17.2 | 36.4 | 23.0 | 19.4 | 19.6 |
| Gross margin | 75% | 77% | 75% | 74% | 77% |
| Operating loss | -232.9 | -170.5 | -153.8 | -113.4 | -84.2 |

[R] [Country note][r73], [10-Q note][r34], [accounts][xb]

| $M | Q4 24 | Q1 25 | Q2 25 | Q3 25 | Q4 25 | Q1 26 | Q2 26 | Q3 26 |
|---|---|---|---|---|---|---|---|---|
| United States | 107.2 | 93.2 | 94.3 | 96.6 | 101.6 | 96.0 | 103.0 | 111.9 |
| Germany | 17.4 | 18.7 | 19.1 | 20.3 | 21.3 | 24.5 | 23.3 | 24.9 |
| France | 15.7 | 17.9 | 18.4 | 19.6 | 20.3 | 22.9 | 21.3 | 18.7 |
| Japan | 8.5 | 8.7 | 9.5 | 9.4 | 10.2 | 10.2 | 11.8 | 14.5 |
| Other markets | 10.4 | 11.9 | 13.0 | 15.7 | 16.3 | 15.7 | 18.2 | 18.8 |
| China | 2.0 | 4.6 | 4.6 | 5.6 | 4.6 | 4.8 | 6.0 | 4.5 |
| **Revenue** | **161.3** | **155.0** | **158.8** | **167.2** | **174.4** | **174.1** | **183.6** | **193.4** |
| Lung device | n/a | 1.5 | 2.4 | 3.1 | 3.5 | 3.1 | 5.4 | 8.2 |
| Pancreas device | 0 | 0 | 0 | 0 | 0 | small | 1.6 | 3.7 |
| Brain device, without China [I] | n/a | 148.9 | 151.8 | 158.5 | 166.3 | 166.2 | 170.6 | 177.0 |

[Q4 24][q424], [Q1 25][q125], [Q2 25][q225], [Q3 25][q325], [Q4 25][q4], [Q1 26][r34q1], [Q2 26][q2], [Q3 26][q3]. Q1 to Q3 2024 were 138.5, 150.4 and 155.1. [Q1][q124], [Q2][q224], [Q3][q324]

Lung sales were $10.4M in 2025: $5.8M lung, $4.6M mesothelioma. In Q2 26 they were US $1.9M, Germany $1.7M, Japan $1.8M. [R] [Q4 25][q4], [Q2 26][q2]

## B. Drivers

### B1. Patients on the device, end of quarter

| | Dec 24 | Mar 25 | Jun 25 | Sep 25 | Dec 25 | Mar 26 | Jun 26 | Sep 26 | 1 year |
|---|---|---|---|---|---|---|---|---|---|
| Brain, US | 2,161 | 2,157 | 2,177 | 2,176 | 2,251 | 2,250 | 2,341 | 2,324 | +7% |
| Brain, Germany | 564 | 573 | 581 | 595 | 623 | 641 | 637 | 656 | +10% |
| Brain, France | 426 | 463 | 453 | 499 | 509 | 503 | 471 | 493 | -1% |
| Brain, Japan | 420 | 445 | 451 | 474 | 542 | 535 | 553 | 592 | +25% |
| Brain, other | 506 | 524 | 532 | 533 | 539 | 614 | 634 | 664 | +25% |
| **Brain total** | 4,077 | 4,162 | 4,194 | 4,277 | 4,464 | 4,543 | 4,636 | 4,729 | +11% |
| Lung | 49 | 106 | 137 | 139 | 156 | 165 | 207 | 255 | +83% |
| Pancreas | 0 | 0 | 0 | 0 | 0 | 83 | 285 | 276 | new |
| **All** | 4,126 | 4,268 | 4,331 | 4,416 | 4,620 | 4,791 | 5,128 | 5,260 | +19% |

[R] Same releases as above; [Q1 26][q126]. Totals were 3,430 in Dec 2022 and 3,755 in Dec 2023. [R] [Q4 23][q423]

- Lung patients in Sep 2026: Japan 110, US 97, Germany 42, others 6. **US lung is shrinking: 106, 99, 97 through 2026.** [R] [Q3][q3]
- Pancreas: 266 US, 10 Germany. [R] [Q3][q3]

### B2. New prescriptions and months on the device

| Brain | Q1 25 | Q2 25 | Q3 25 | Q4 25 |
|---|---|---|---|---|
| All | 1,608 | 1,598 | 1,675 | 1,609 |
| US | 908 | 963 | 954 | 950 |
| Germany | 198 | 199 | 227 | 178 |
| France | 207 | 179 | 191 | 197 |
| Japan | 118 | 101 | 130 | 139 |

- All products: 6,083 in 2023, 6,472 in 2024, 7,035 in 2025. [R] [10-K][k]. Brain prescriptions grew only 1.7% in 2025 (6,383 to 6,490), and US ones not at all (3,778 to 3,775). [I] on the 2024 and 2025 releases. **So patient growth came from longer use, not more starts.** [I]
- Pancreas: 169, 418, 238 in Q1 to Q3 2026. [R] [Q1][q126], [Q2][q2], [Q3][q3]

**Months on the brain device in 2025 [I]:** all 7.8; US 6.9; Germany 8.8; France 7.3; Japan 11.4. This is average patients divided by monthly prescriptions. Some prescriptions never start, so real use is longer. In trials, median device time was 6.3 months in pancreas and about 3 months in lung. [R] [Pancreas][paxs], [Lung][luas]. Management puts lung use at about 4 months. [G] [S] [Q2 call][c2]

### B3. Net sales per patient-month [I]

| $ thousand | Q1 25 | Q2 25 | Q3 25 | Q4 25 | Q1 26 | Q2 26 | Q3 26 |
|---|---|---|---|---|---|---|---|
| All, without China | 12.0 | 12.0 | 12.3 | 12.5 | 12.0 | 11.9 | 12.1 |
| Also without earlier-period sales | 11.1 | 11.4 | 11.6 | n/a | 11.3 | 11.4 | 11.2 |
| US* | 14.4 | 14.5 | 14.8 | 15.3 | 14.2 | 15.0 | 16.0 |
| Germany* | 11.0 | 11.0 | 11.5 | 11.7 | 12.9 | 12.2 | 12.9 |
| France* | 13.4 | 13.4 | 13.7 | 13.4 | 15.1 | 14.6 | 12.9 |
| Japan* | 6.7 | 7.1 | 6.8 | 6.7 | 6.3 | 7.2 | 8.5 |
| Lung | 6.5 | 6.6 | 7.5 | 7.9 | 6.4 | 9.7 | 11.8 |
| Pancreas | | | | | | 2.9 | 4.4 |

*Country sales over brain patients only. New products inflate Q2 and Q3 2026, most in Japan and the US.

**Late money.** Named one-offs: 2022 $32M from old Medicare appeals; 2023 lost $48M as the old US claims ran out; 2024 US $14.0M in nine months and $8.3M in Q4. [R] [Q4 23][q423], [Q4 24][q424]. In 2026: Q1 Germany $2.5M and France $1M; Q2 $2.8M; Q3 $4.4M in the US and Germany. [R] [Q1][q126], [Q2][q2], [Q3][q3]. The wider accounting figure in table A is larger. **Growth without it: 13.9%, 15.8%, 13.9% in Q1 to Q3 2026.** [I]

### B4. Evidence

Every device trial was open label: patients and doctors knew who had it. No trial used a dummy device. [R] Registry file; [EF-14][ef14]

**Hope against result**

| Trial | Cancer, patients | HR planned for | Survival, device v control, months | HR (range) | Result |
|---|---|---|---|---|---|
| EF-11 | Returned GBM, 237 | better than chemo | 6.6 v 6.0 | 0.86 (0.66-1.12) | Missed; FDA approved in 2011 |
| EF-14 | New GBM, 695 | 0.76 | 20.9 v 16.0 | **0.63 (0.53-0.76)** | Won |
| LUNAR | Lung, second line, 291 | 0.75 | 13.2 v 9.9 | 0.76 (0.58-0.99) | Won, after a cut in size |
| PANOVA-3 | Pancreas, local, 571 | 0.75 | 16.2 v 14.2 | 0.82 (0.68-0.99) | Won, narrowly |
| METIS | Lung spread to brain, 298 | 0.57 | survival MISSING | 0.72 (0.53-0.98), brain growth | Won main goal; **FDA refused** |
| INNOVATE-3 | Ovary, 558 | MISSING | 12.2 v 11.9 | 1.01 (0.83-1.24) | Failed |
| TRIDENT | New GBM, earlier start, 981 | 0.80 | 17.7 v 17.5 | 0.953 | Failed, p=0.519 |

[R] [EF-11][ef11], [EF-14][ef14], [LUNAR, FDA figures][luas], [PANOVA-3][pan], [METIS][met], [METIS plan][metp], [INNOVATE-3][inn], [TRIDENT][tri], [TRIDENT plan][trip]

**Pattern [I]: after EF-14 no trial reached the effect it was sized to find.** The two later wins had upper limits of 0.99.

- **EF-14.** Two-year survival 43% v 31%; five-year 13% v 5%. All subgroups agree: under 65 HR 0.67, 65 and over 0.51; MGMT-methylated 0.62, unmethylated 0.66. Of device patients, 75% wore it 18 hours a day. Those who wore it more lived longer, but they were not randomised to do so. 11% of control patients crossed over. A blinded panel read the scans. [R] [JAMA][ef14]
- **LUNAR.** Planned for 534, cut to 276 after an interim look. With immune drugs: 19.0 v 10.8 months, HR 0.63 (0.42-0.95), 141 patients. With docetaxel: 11.1 v 8.9, HR 0.88 (0.61-1.26), no proof. Only 32% had taken an immune drug before, which is now normal care. Only 23% wore it 18 hours a day. [R] [FDA summary][luas]
- **PANOVA-3.** Tumour growth was not delayed: 10.6 v 9.3 months, HR 0.85 (0.68-1.05). Pain-free time was longer: 15.2 v 9.1 months. Skin problems in 76%, serious grade 7.7%. One-year survival 68% v 60%. [R] [JCO][pan], [FDA summary][paxs]. Note: the FDA's sentence on operability swaps the arms; I use its Table 14.
- **METIS.** Cancer had grown in the brain in 33.7% v 46.4% of patients at 6 months and 53.6% v 65.2% at 24. New spots elsewhere in the brain were not clearly fewer: HR 0.76 (0.51-1.12). Median time 15.0 v 7.5 months, a company figure that the abstract does not give. With immune drugs, 118 patients, HR 0.63 (0.39-1.0). [R] [Paper][met]
- **TRIDENT.** Both arms got the device after radiation, so it tests **timing, not whether the device works**. Three-year survival 22.5% v 18.4%. About 25% in each arm never reached the second stage. [R] [Release][tri]. A separate randomised study of the same idea, 66 patients, also missed: survival 18.5 v 16.5 months, p=0.95. [R] [Neuro-Oncology Advances][ph2]
- **PANOVA-4.** Pancreas that has spread, 78 patients, no control group. Disease control 74.4% against 48% in history. [R] [Release][p4]
- **LUNAR-4.** Stopped in February 2026 after 31 patients. **KEYNOTE B36** stopped at 15. [R] Registry file

**Running**

| Trial | Design | Size | Result due |
|---|---|---|---|
| KEYNOTE D58 | New GBM. Device in both arms; drug or placebo, blinded, 2:1 | 767, full | H1 2029 [G] [Release][d58] |
| LUNAR-2 | First-line lung, open label | 734 planned | Oct 2028, registry [R] [Registry][l2] |
| PANOVA-5, PANOVA-6 | Pancreas with new KRAS drugs, no control | about 25 each | Start H1 2027 [G] [S] [Q3 call][c3] |

D58 tests the drug, not the device. A win would lift use of both. A loss says nothing about the device. [I]

**Critics.** A 2026 review in the European Journal of Cancer names four gaps: no dummy device; thin biology; weak control care in half of six key trials; changed plans and odd drop-out patterns. It adds that one company produced nearly all the evidence. [R] [Paper][crit]. An earlier paper argues the same on the lung trial. [R] [Olivier][oliv]. On PANOVA-3, a critic says moving ten early drop-outs would erase the result. [S] [OncoDaily][onco]. The Chinese trial partly answers the "one company" point, but not the dummy-device point. [I]

Support outside trials: 12 studies, 2,761 patients, HR 0.68 (0.60-0.78), but 11 of the 12 were not randomised. [R] [Review][meta]

### B5. Odds of success

| Base rate | |
|---|---|
| Cancer drugs passing phase 2 | 24.6% |
| Cancer drugs passing phase 3 | 47.7% of 495 |
| Cancer drugs approved once filed | 92.0% |
| Novocure main randomised trials that met their goal | 4 of 7 [I] |
| Novocure full FDA filings approved: Gio twice, Lua, Pax. Mya refused | 4 of 5 [I] |

[R] [BIO, 2011-2020][bio]. For high-risk devices, 14 of 107 approved in 2016-2020 (13.1%) had missed at least one main goal. [R] [JAMA Internal Medicine][dev] (extract). That is the share among approved devices, not a success rate.

### B6. How far can it go?

| US patients a year, company estimate | Cases | Suited to device |
|---|---|---|
| New and returned GBM | 15,000 | 8,200 |
| Lung, second line, spread | 114,000 | 30,000 |
| Pancreas, locally advanced | 60,000 | 15,000 |
| Lung spread to brain, not approved | n/a | 16,000 |

[G] [10-K][k]. France: 1,500 to 2,100 GBM patients. [R] [HAS][hasg]. Japan lung: 1,046. [R] [Ministry][jp]. France lung: 934. [R] [HAS][hasl]

- US brain prescriptions of 3,775 in 2025 are **46% of the 8,200**. [I] Management says about 40% in mature markets. [G] [S] [Q4 call][c4]
- At 60%, US brain starts would rise by about 30%. [I] That is the honest size of the mature prize.
- **Japan lung is close to its official ceiling.** The ministry forecast a peak of 142 patients in year four and JPY 1.37 billion of sales. There were already 110 in September 2026, seven months after listing. [R] [Ministry][jp], [Q3][q3]
- New countries: Spain drove growth in 2026; Italy is expected in steps in 2027; British Columbia and Czechia widened access. [G] [S] [Conference summary][pip]

### B7. Payment

**Traditional Medicare, brain device (code E0766)** [R] [2024 file][m24]; other years in facts.csv

| | 2020 | 2021 | 2022 | 2023 | 2024 |
|---|---|---|---|---|---|
| Patients | 581 | 754 | 873 | 820 | 833 |
| Paid months | 2,522 | 3,506 | 4,098 | 4,167 | 4,353 |
| Allowed per month, $ | 13,356 | 13,386 | 14,066 | 15,286 | 15,659 |

- Total allowed was about $68M in 2024, 17% of US sales. [I] Medicare Advantage is not in this file.
- All federal health payers were worth about **$13M a month**, some 40% of US sales. [R] [8-K][cms8k], [I]
- **Rules:** cover for new GBM only, started within seven weeks of radiation, 18 hours a day, with a review at days 60 to 91. Returned GBM is denied. [R] [Policy L34823][lcd]. The fee is monthly and not capped. Lung and pancreas have no Medicare cover policy yet. [R] [10-K][k]
- **Billing shock.** Medicare revoked the company's billing rights on 30 January 2026 over a re-registration error, then restored them on 24 February. [R] [Revoked][cms8k], [Restored][cmsr]
- **Private cover.** Anthem's policy, revised in 2026, covers GBM **and locally advanced pancreas**, at 12 hours a day, renewed every 90 days. It does not cover lung. [R] [Anthem][anth]. Cigna and Blue Cross of Illinois: GBM only (extracts). Management says pancreas cover will take one to two years. [G] [S] [Q4 call][c4]
- Pancreas claims are booked when cash arrives until there is enough history. [R] [10-Q][tq3] So early sales understate use. [I]

| Country | Payment facts |
|---|---|
| Germany | GBM covered for new patients since 2020. List EUR 24,700 a month for lung. [R] [Ministry][jp] |
| France | Listed since 2023; ends 15 March 2028 unless renewed with a new study. [R] [HAS][hasg]. For lung, HAS rated the added benefit "minor" (level IV; company asked for II) in April 2026 and regretted that only 22.4% wore it 18 hours. [R] [HAS][hasl] |
| Japan | Brain array JPY 35,900, up to 40 a month. Lung array JPY 48,800 or 65,000, up to 60 a month; company asked for 62,200 and 95,700. Only with immune drugs. [R] [Ministry][jp] |
| China | Self-pay and city insurance. Zai Lab says Optune sales fell in Q3 on "evolving competition". [R] [Zai][zai] |

**Price pressure.** France's health economists put the cost at EUR 232,739 per quality-adjusted year of life and said the price should fall. [R] [HAS 2021][hase]. For pancreas in the US, one study puts it at **$1.0M**, far above the usual $150,000 line. [R] [Scientific Reports][cea]

## C. Guidance, record, consensus

| 2026 | Feb | Apr | Jul | 29 Oct |
|---|---|---|---|---|
| Revenue | 675-705 | 690-710 | 710-725 | **736-743** |
| Adjusted EBITDA | -20 to 0 | -15 to 0 | 0 to 15 | **24 to 34** |
| Lung plus pancreas | 15-25 | 15-25 | 20-30 | **30-34** |

[G] [Q4 25][q4], [Q1][q126], [Q2][q2], [Q3][q3]. Q4 is implied at $185M to $192M, up 6% to 10%. [I]

- **Record:** three raises in 2026. No numeric sales guidance in 2024 or 2025. The bigger promises slipped: neither lung nor pancreas has yet become a second business.
- **2027 hints:** research spending flat or slightly lower; double-digit sales growth; cash breakeven, then profit. No date for net profit. [G] [S] [Q3 call][c3]
- **Board targets for 2027 share awards, set March 2025:** sales $692M minimum, $865M target, $951.5M stretch; adjusted EBITDA above -$40M, zero and $35M. [R] [Proxy][prx]

| Brokers | 2026 | 2027 | 2028 | 2029 | 2030 |
|---|---|---|---|---|---|
| Revenue | 741 | 805 | 897 | 1,407 | 1,740 |
| EPS, $ | -1.06 | -0.68 | -0.26 | 1.90 | 4.53 |
| Analysts | 5 | 5 | 6 | 4 | 3 |

[C] [S] `raw/fmp_estimates.json`. **Do not lean on 2029-2030:** the 57% jump rests on three or four analysts and may predate the 2026 setbacks. [I]. Seven analysts, average target $25.14, median $20, range $12 to $52. [C] [S] [Forecasts][fc]

## D. Capital structure, 30 September 2026

| | |
|---|---|
| Shares | 116,915,959 on 23 Oct 2026; 112.5M Dec 2025; 108.5M Dec 2024. One class |
| Options | 9,594,161 at $28.06; 6,595,152 can be used now, at $32.97 |
| Stock units | 10,822,678 not yet earned, average grant value $15.39. Of these, 1,800,308 depend on goals not judged likely |
| Free to grant | 13.9M in the 2024 plan; 6.0M in the staff purchase plan |
| Warrants, preferred, convertible | None. The $575M zero-coupon note is gone; the last $560.9M was repaid in November 2025 |
| Loan | $200M from Pharmakon funds. Rate: 3-month SOFR (3.25% floor) plus 6.25%. True cost 11.7%. Eight repayments of $25M from Q3 2027. Due on a takeover |
| Cash and short investments | $463.5M, plus $10.1M restricted |

[R] [10-Q][tq3], [10-K][k], [accounts][xb]. Market value $1,508M; value less net cash $1,245M, or 1.7 times 12-month sales of $725M. [I]

**Options by strike, December 2025** (10.8M then):

| Strike, $ | 0-10 | 10-20 | 20-30 | 30-60 | 60-220 |
|---|---|---|---|---|---|
| Million | 0.28 | 6.18 | 1.50 | 1.17 | 1.70 |

[R] [10-K][k]. Nine months of 2026: options granted 0.99M at $13.69, used 0.53M, lapsed 1.70M. Stock units granted 5.07M at $13.48, vested 3.71M, lapsed 3.63M. [R] [10-Q][tq3]. Shares grew 3.7% in 2025 and 3.9% in 2026 to October. [I]

**After the quarter:** see K. No share sale, buyback or new debt found in filings since 30 September.

## E. Deals

- **No acquisition in 24 months.** All growth is internal. [R] [10-K][k]
- **Zai Lab (China):** pays royalties of 10% to the mid-teens and up to $78M of milestones, and buys devices at cost. [R] [10-K][k]
- **Verastem:** a trial and supply deal for pancreas, October 2026. [R] [Q3][q3]

**Peers**

| Deal | Price | Note |
|---|---|---|
| Varian, radiation machines, 2020 | $16.4B, $177.50 a share | [S] [Fortune][var] (extract) |
| HistoSonics, sound waves that destroy tumours, 2025 | $2.25B for a majority | [S] [Michigan][hist] |
| ViewRay and other losers | MISSING | Two searches |

The winners alone would mislead. Do not use them as a price guide. [I]

## F. Costs

| $M | 2023 | 2024 | 2025 | Q3 25 | Q4 25 | Q1 26 | Q2 26 | Q3 26 |
|---|---|---|---|---|---|---|---|---|
| Cost of revenue | 128.3 | 137.2 | 166.9 | 44.7 | 42.2 | 38.9 | 41.1 | 44.5 |
| Research | 223.1 | 209.6 | 224.5 | 54.0 | 60.9 | 58.3 | 51.4 | 58.1 |
| Sales and marketing | 226.8 | 239.1 | 240.1 | 58.5 | 68.7 | 58.4 | 61.7 | 53.3 |
| Office and general | 164.1 | 189.8 | 177.7 | 45.9 | 43.0 | 85.9* | 39.9 | 43.6 |
| Operating loss | -232.9 | -170.5 | -153.8 | -36.0 | -40.4 | -67.4 | -10.6 | -6.2 |
| Share pay | 115.6 | 160.0 | 104.8 | 29.3 | 19.8 | 63.0* | 17.0 | 17.5 |
| Adjusted EBITDA | -106.3 | 0.8 | -34.3 | -3.0 | -16.4 | -0.3 | 10.8 | 15.7 |
| Operating cash flow | -73.3 | -26.4 | -49.0 | 20.6 | -18.0 | -13.5 | 8.1 | 22.7 |
| Capital spending | 27.1 | 42.9 | 26.6 | 5.7 | 4.9 | 5.2 | 6.9 | 6.9 |
| Depreciation | 11.0 | 11.2 | 14.7 | 3.7 | 4.2 | 4.1 | 4.3 | 4.4 |

[R] [accounts][xb], releases. *Includes a **$43.4M non-cash charge** for a 2020 award to an executive officer. The pancreas approval triggered the charge. The shares were never handed over and are cancelled. [R] [10-Q][tq3]

- **Share pay by line, Q3 26:** cost of revenue 0.6, research 4.1, sales 3.2, general 9.7. [R] [Note][r41]
- **Gross margin** 77% in Q3 26 against 73%. Q2's 78% had a $4.9M tariff refund. Guidance: mid to high 70s. [R]/[G] [Q2][q2], [Q3][q3]
- **Cost per patient-month** $2,950 in 2025, against $2,683. Causes: tariffs $5.2M, new arrays $3.4M, lung launch $3.6M, $3.2M of unused lung stock. [R] [10-K][k]
- **Research by programme, 2025:** LUNAR-2 23.1; D58 16.8; TRIDENT 13.0; PANOVA-3 4.5; METIS 1.6; other trials 12.1; trial staff and office 26.6; product design 25.6; early science 20.0; other 55.2; share pay 25.5. [R] [10-K][k] Three-year detail in facts.csv. The TRIDENT cost ends; LUNAR-2 and D58 grow. [I]
- **Cuts:** a smaller LUNAR-2 saves about $90M over its life, but the money goes to pancreas. [G] [S] [Q2 call][c2]
- **Tax:** Swiss rate 13.4%. Tax losses of $1.24B federal, expiring 2026 to 2032, against which nothing is booked. It still paid $30.7M of cash tax in 2025, mostly in the US, Luxembourg and Israel. [R] [Tax note][r23]
- **Purchase commitments** $38.9M. [R] [10-K][k]

**Path to profit [I].** Nine-month operating cash flow was +$17.3M. Interest runs near $20M a year, tax near $10M and share pay near $70M. A net profit on today's margins needs roughly $40M more gross profit a year, or about $52M more sales with flat costs.

## G. Customers, government, geography

- No customer named above 10%. One buyer in China, Zai Lab: 2% of Q3 sales. [I] on [Note][r34]
- US 58%, Germany 13%, France 10%, Japan 8%, other 10%, China 2% of Q3 26. [I]
- Government reliance is high: federal payers about 40% of US sales, and state-led systems in Europe and Japan. [I]
- Some key suppliers are in Israel. [R] [10-K][k]. Outside makers build everything; new capacity is being added in Mexico and Ireland. [R] [10-K][k]
- Trade receivables $100.5M, against $81.6M in December. [R] [accounts][xb]. Up 23% while quarterly sales rose 11%. Watch this. [I]

## H. Management, governance, insiders

| Role | Who | Since |
|---|---|---|
| CEO | Frank Leonard, joined 2010 | 1 Dec 2025 |
| Executive chairman | William Doyle | 2016 |
| CFO | Christoph Brackmann | 1 Jan 2025 |

[R] [CEO release][ceor], [Proxy][prx]

- **Three CEOs in 12 months.** Asaf Danziger retired on 1 January 2025. Ashley Cordova resigned on 30 November 2025, with no reason given. [R] [CEO release][ceor]
- Also in 2026: the chief medical officer resigned in February, and the lead director stepped down. From 1 February 2027 the COO becomes technology chief, the general counsel adds the COO job, and the head of research moves to a narrower role. [R] [15 Dec release][dec15]
- **Pay 2025:** Leonard $7.0M, Cordova $13.2M, Danziger $13.1M as adviser. Lung goal scored 0%; the bonus still paid 100%. [R] [Proxy][prx]
- **Good:** one share class, 8 of 11 nominees independent, no related-party deals above $120,000, same auditor (EY Israel) since 2003.
- **Bad:** the share plan passed by 41.68M to 41.16M votes. [R] [Vote][agm]

**Insiders [R]/[S].** No open-market buying in 2026. Last buys: Cordova 81,550 shares at $12.22 on 5 September 2025, twelve weeks before she left; Brackmann 20,000 at about $11.50 in July 2025 ([S] `raw/fmp_estimates.json`).

| Sale | Shares | Price | Kind |
|---|---|---|---|
| Leonard, 4 Jun 2026 | 34,273 | $17.93 | Tax on vesting [Form 4][f4l] |
| Doyle, 3 Mar 2026 | 71,887 | $12.79-13.43 | Tax on vesting [Form 4][f4d] |
| **COO Paravasthu, 5 Mar 2026** | **43,246** | $13.77 | **Open market. No tax or trading-plan note. 37% of his shares** [Form 4][f4p] |

**Holders:** Soleus 9.4M shares (8.1%), **down from 10.5M in March**. [R] [13G][sol]. Vanguard 6.3M (5.6%). [R] [13G][van]. Short sellers hold 11.3M shares. [S] [Statistics][st]

## I. Industry, rivals, patents

**Devices**

| Rival | Status |
|---|---|
| Healthy Life, Jiangsu | Approved in China, December 2026. Pancreas trial of 512 patients due to finish about now; lung trial of 348. [S] [TMTPost][tmt], [R] [Registry][hl] |
| Antai Kangcheng, Hunan | Approved in China, December 2025, for new GBM. No randomised control seen. [S] [Science Daily, China][std] |
| FieldCure, US | Sued by Novocure in Florida in 2022 over patent US 8,715,203. (extract) |
| QV Bioelectronics, UK | Implant, early. [S] (extract) |

None of the Chinese devices is approved in the US or Europe, as far as I found. A win in the Chinese pancreas trial would support the method but strengthen a rival. [I]

**Patents.** "Hundreds" issued. US end dates run from **2025 to 2041**. The first ones began to lapse in 2021, and the 10-K says rivals may use expired technology for "less sophisticated" devices. It names no rival. [R] [10-K][k]. A Chinese article says over 100 core patents have lapsed from 2021. [S] [TMTPost][tmt]. **[I] The basic method is probably open; the newer arrays, FDA approvals, service network and payer contracts are the real barrier.** The key dates are MISSING.

**Drugs that could take the brain business**

| | Status |
|---|---|
| Vaccine SurVaxM | Missed: 22.8 v 20.3 months, HR 0.75 (0.54-1.03). [S] (extract) |
| Vaccine DCVax-L | Still under UK review. [S] (extract) |
| Niraparib, new GBM without MGMT marker | 450 patients, due December 2027. [R] [Registry][nir] |
| SonoCloud ultrasound plus chemo, returned GBM | 560 patients, due January 2028. [R] [Registry][son] |
| GammaTile, radiation at surgery | 766 patients, due December 2031. [R] [Registry][gam] |

Most would be added to the device rather than replace it. [I] The nearest real threat is niraparib. [I]

**Pancreas.** Daraxonrasib was approved on 26 August 2026 for cancer that has spread and been treated: 13.2 v 6.7 months, HR 0.40. [R] [FDA][dar] (extract). A first-line trial of 900 is due in April 2028. [R] [Registry][r303]. The device's niche is cancer that has not spread. If the drug moves there, a 2-month gain will look small. [I]

**Guidelines (US, NCCN).** New GBM: Category 1, preferred. Returned GBM: 2B. Local pancreas: **2A, added 14 December 2026**. [R] [8-K][nccn]

## J. Bull and bear

**Strongest bull case**
1. The core is sturdy. Brain patients have grown in every quarter since Dec 2024, 15 years after the first approval, and are up 11% in a year.
2. The key brain result has now been seen twice: 0.63 and 0.628, from two companies.
3. The base trades at 1.7 times sales with 77% gross margin, $463M of cash and positive cash flow in the last two quarters.
4. Three guidance raises in 2026. Adjusted EBITDA went from -$20M expected to about +$29M.
5. Pancreas has approval in the US, Europe and Japan, a 2A guideline and cover from at least one big US insurer. Sales are booked late, so use runs ahead of reported sales.
6. Fixed costs are flat: sales grew 15% in nine months while research and sales spending barely moved.

**Strongest bear case**
1. Survival gains outside brain are smaller: HR 0.76 in lung, 0.82 in pancreas, 1.01 in ovary. The FDA refused brain spread, and starting earlier in GBM added nothing. A true small effect with open-label care around it could explain them all.
2. New starts in brain hardly grew in 2025 (+1.7%), and **US starts were flat (3,778 to 3,775)**. The company then **stopped publishing them**. Longer use cannot rise for ever. France already shrank.
3. The pancreas launch fell 43% in new prescriptions in its second full quarter. US lung patients fell through 2026.
4. Price is exposed. Net price without late money was flat to slightly down in a year ($11,600 to $11,200 a month). Health economists call it poor value, and China now has two rival makers. Against this: what Medicare allows rose 17% from 2020 to 2024.
5. Owners pay the staff: 5M stock units a year, and a cancelled award still cost $43M on paper. Nearly half of votes cast opposed the plan.
6. Three CEOs, a medical chief, a lead director and a COO change in two years. The COO sold 37% of his shares.
7. No large trial can change the story before late 2028. The $200M loan starts to fall due in Q3 2027.
8. One paperwork mistake nearly stopped $13M a month.

**My reading [I].** The brain business supports most of the price. The new uses are cheap options, but weaker than the slides suggest. What would change my mind upward: pancreas prescriptions back above 400 a quarter, or a published Chinese trial. Downward: US brain patients flat for two quarters.

**Is it a frontier company?** Partly. The method is new physics in cancer care, and it helped in brain cancer. But it has been sold since 2011, and recent trials narrowed its promise. **The sourced case for something much bigger is LUNAR-2:** 734 patients in first-line lung cancer. Immune-drug patients in LUNAR did best (HR 0.63). The second-line pool alone is 30,000 US patients. [I]: 20% of 30,000 for 4 months at $12,000 is about $290M a year. For pancreas, 20% of 15,000 for 6 months is about $215M. Together that is 70% of today's sales. Useful, not a revolution.

## K. Dated events

**What moved the shares** (close to close) [S] [Price history][px]

| Date | Move | Close | Event |
|---|---|---|---|
| 5 Jan 2023 | +69% | 118.81 | LUNAR headline win |
| 6 Jun 2023 | -43% | 47.00 | LUNAR detail at ASCO |
| 28 Aug 2023 | -38% | 18.61 | Ovarian trial failed |
| 2 Dec 2024 | +49% | 29.85 | PANOVA-3 headline win |
| 24 Jul 2025 | -24% | 12.54 | Q2 results |
| 5 Feb 2026 | -13% | 10.09 | Medicare billing filing [8-K][cms8k] |
| 12 Feb 2026 | +19% | 12.53 | Pancreas approval [Release][paxr]; -12% next day |
| 25 Feb 2026 | +28% | 14.99 | Medicare billing restored [8-K][cmsr] |
| 30 Apr 2026 | +28% | 15.21 | Q1 results, first raise [Release][q126] |
| 18 Jun 2026 | -20% | 14.28 | TRIDENT failed [Release][tri] |
| 23 Jul 2026 | +28% | 19.99 | Q2 results, second raise [Release][q2] |
| 29 Oct 2026 | -8% | 13.11 | Q3: third raise, pancreas stall [Release][q3] |
| 9 Nov 2026 | -6% | 12.53 | FDA refused Mya [Release][nal]; -6% next day |

**The FDA's reason for refusing Mya:** "uncertainty around the degree of clinical benefit". It raised no safety concern. The company will ask for a route without a new trial. [R] [Release][nal]

**Ahead**

| When | Event | What it could change |
|---|---|---|
| Any time | Healthy Life pancreas trial; registry end date 25 Dec 2026 [Registry][hl] | Second proof, or first contradiction |
| 1 Feb 2027 | New management roles [Release][dec15] | Delivery |
| Late Feb 2027 | Q4 results, 2027 guidance (last year's date) | Growth and pancreas path |
| Q1 2027 | Japan payment for pancreas [G] [Release][paxj] | A third pancreas market |
| H1 2027 | Start of PANOVA-5 and 6; talks with FDA on Mya | Small |
| 2027 | Italy, in steps; more pancreas cover [G] [S] | Core growth |
| Jun 2027 | Shareholder meeting (last year's timing) | Share plan |
| Q3 2027 | First $25M loan repayment | Cash |
| Dec 2027 | Niraparib trial end | Threat to brain |
| 15 Mar 2028 | French brain listing ends unless renewed | 10% of sales |
| Oct 2028 | LUNAR-2, registry date | The big one |
| H1 2029 | D58 | Outside 24 months |

## L. Unit economics [I]

| Per patient-month, without China | 2025 | Q3 26 |
|---|---|---|
| Net sales | $12,200 | $12,100 |
| Cost | $2,950 [R] | about $2,650 |
| Gross profit | $9,250 | about $9,450 |

- Q3 cost assumes China supply cost ran at its 2025 pace ($12.8M a year).
- One average brain patient (7.8 months) brings about $95,000 of sales and $72,000 of gross profit.
- Sales and marketing of $240M over 7,035 prescriptions is $34,000 each. Adding general costs makes it $59,000. **That leaves about $13,000 a patient before research.**
- One pancreas patient-month brings only $4,400 today, while use costs about the same to supply. The launch loses or barely makes money until insurers pay. [I]

[px]: https://stockanalysis.com/stocks/nvcr/history/
[st]: https://stockanalysis.com/stocks/nvcr/statistics/
[fc]: https://stockanalysis.com/stocks/nvcr/forecast/
[xb]: https://data.sec.gov/api/xbrl/companyfacts/CIK0001645113.json
[k]: https://www.sec.gov/Archives/edgar/data/1645113/000164511326000017/nvcr-20251231.htm
[r23]: https://www.sec.gov/Archives/edgar/data/1645113/000164511326000017/R23.htm
[r73]: https://www.sec.gov/Archives/edgar/data/1645113/000164511326000017/R73.htm
[tq3]: https://www.sec.gov/Archives/edgar/data/1645113/000164511326000080/
[r34]: https://www.sec.gov/Archives/edgar/data/1645113/000164511326000080/R34.htm
[r41]: https://www.sec.gov/Archives/edgar/data/1645113/000164511326000080/R41.htm
[r34q1]: https://www.sec.gov/Archives/edgar/data/1645113/000164511326000042/R34.htm
[q3]: https://www.sec.gov/Archives/edgar/data/1645113/000164511326000081/nvcr-20260930xpr.htm
[q2]: https://www.sec.gov/Archives/edgar/data/1645113/000164511326000063/nvcr-20260630xpr.htm
[q126]: https://www.novocure.com/novocure-reports-first-quarter-2026-financial-results
[q4]: https://www.sec.gov/Archives/edgar/data/1645113/000164511326000018/nvcr-20251231xpr1.htm
[q325]: https://www.sec.gov/Archives/edgar/data/1645113/000164511325000043/nvcr-20250930xpr1111.htm
[q225]: https://www.sec.gov/Archives/edgar/data/1645113/000164511325000030/nvcr-20250630xpr111.htm
[q125]: https://www.sec.gov/Archives/edgar/data/1645113/000164511325000009/nvcr-20250331xpr11.htm
[q424]: https://www.novocure.com/novocure-reports-fourth-quarter-and-full-year-2024-financial-results-and-provides-company-update
[q324]: https://www.sec.gov/Archives/edgar/data/1645113/000164511324000033/nvcr-20240930xpr1.htm
[q224]: https://www.sec.gov/Archives/edgar/data/1645113/000164511324000018/nvcr-20240630xpr.htm
[q124]: https://www.sec.gov/Archives/edgar/data/1645113/000164511324000014/nvcr-20230331xpr.htm
[q423]: https://www.sec.gov/Archives/edgar/data/1645113/000164511324000007/nvcr-20231231xpr.htm
[ceo]: https://www.sec.gov/Archives/edgar/data/1645113/000164511326000038/flceoemploymentagreementex.htm
[ceor]: https://www.sec.gov/Archives/edgar/data/1645113/000164511325000045/testpr.htm
[prx]: https://www.sec.gov/Archives/edgar/data/1645113/000164511326000033/nvcr-20260420.htm
[agm]: https://www.sec.gov/Archives/edgar/data/1645113/000164511326000050/nvcr-20260603.htm
[dec15]: https://www.sec.gov/Archives/edgar/data/1645113/000164511326000093/dec15pr.htm
[sol]: https://www.sec.gov/Archives/edgar/data/1645113/000121390026117546/xslSCHEDULE_13G_X02/primary_doc.xml
[van]: https://www.sec.gov/Archives/edgar/data/1645113/000210012126000048/xslSCHEDULE_13G_X02/primary_doc.xml
[f4l]: https://www.sec.gov/Archives/edgar/data/1645113/000182287926000004/xslF345X06/primarydocument.xml
[f4d]: https://www.sec.gov/Archives/edgar/data/1194459/000119445926000001/xslF345X05/primarydocument.xml
[f4p]: https://www.sec.gov/Archives/edgar/data/1645113/000203907826000005/xslF345X05/primarydocument.xml
[cms8k]: https://www.sec.gov/Archives/edgar/data/1645113/000164511326000007/nvcr-20260130.htm
[cmsr]: https://www.sec.gov/Archives/edgar/data/1645113/000164511326000013/nvcr-20260224.htm
[paxr]: https://www.sec.gov/Archives/edgar/data/1645113/000164511326000010/paxfdadecisionpr.htm
[paxj]: https://www.sec.gov/Archives/edgar/data/1645113/000164511326000071/paxjapandecisionpr.htm
[p4]: https://www.sec.gov/Archives/edgar/data/1645113/000164511326000023/nvcr-20260326.htm
[tri]: https://www.sec.gov/Archives/edgar/data/1645113/000164511326000053/tridentdatapr.htm
[nal]: https://www.sec.gov/Archives/edgar/data/1645113/000164511326000085/myadecisionpr.htm
[d58]: https://www.sec.gov/Archives/edgar/data/1645113/000164511326000088/d58lpipr.htm
[nccn]: https://www.sec.gov/Archives/edgar/data/1645113/000164511326000091/nccnpr.htm
[paxs]: https://www.accessdata.fda.gov/cdrh_docs/pdf25/P250034B.pdf
[luas]: https://www.accessdata.fda.gov/cdrh_docs/pdf23/P230042B.pdf
[pan]: https://pmc.ncbi.nlm.nih.gov/articles/PMC13472160/
[ef14]: https://pmc.ncbi.nlm.nih.gov/articles/PMC5820703/
[ef11]: https://doi.org/10.1016/j.ejca.2012.04.011
[met]: https://doi.org/10.1016/j.ijrobp.2025.08.066
[metp]: https://pmc.ncbi.nlm.nih.gov/articles/PMC9354224/
[trip]: https://pmc.ncbi.nlm.nih.gov/articles/PMC9354170/
[inn]: https://doi.org/10.1016/j.ejca.2025.115306
[ph2]: https://pmc.ncbi.nlm.nih.gov/articles/PMC13228130/
[crit]: https://doi.org/10.1016/j.ejca.2026.116897
[oliv]: https://pmc.ncbi.nlm.nih.gov/articles/PMC12020894/
[onco]: https://oncodaily.com/science/timothee-olivier-640181
[meta]: https://doi.org/10.1007/s10143-026-04155-7
[cea]: https://doi.org/10.1038/s41598-026-54203-x
[bio]: https://www.cphi-online.com/46/resourcefile/11/36/30/2021%20Clinical%20Development%20Success%20Rates%202011-2020%20v17.pdf
[dev]: https://pmc.ncbi.nlm.nih.gov/articles/PMC8218229
[l2]: https://clinicaltrials.gov/study/NCT06216301
[hl]: https://clinicaltrials.gov/study/NCT05653453
[nir]: https://clinicaltrials.gov/study/NCT06388733
[son]: https://clinicaltrials.gov/study/NCT05902169
[gam]: https://clinicaltrials.gov/study/NCT07195591
[r303]: https://clinicaltrials.gov/study/NCT07491445
[dar]: https://www.fda.gov/drugs/resources-information-approved-drugs/fda-approves-daraxonrasib-metastatic-pancreatic-adenocarcinoma
[tmt]: https://www.tmtpost.com/8235110.html
[std]: https://www.stdaily.com/web/gdxw/2025-12/29/content_454638.html
[zai]: https://biospace.com/press-releases/zai-lab-announces-third-quarter-2026-financial-results-and-recent-corporate-updates
[jp]: https://www.mhlw.go.jp/content/10808000/001639438.pdf
[m24]: https://data.cms.gov/data-api/v1/dataset/27c150fd-8578-43b1-bba5-6388987e32af/data?filter%5BHCPCS_Cd%5D=E0766
[lcd]: https://www.cms.gov/medicare-coverage-database/view/lcd.aspx?lcdid=34823
[anth]: https://www.anthem.com/medpolicies/abcbs/active/gl_pw_d080161.html
[hasg]: https://www.has-sante.fr/upload/docs/evamed/CNEDIMTS-7362_OPTUNE_19%20d%C3%A9cembre%202023_7362_avis.pdf
[hasl]: https://www.has-sante.fr/upload/docs/evamed/CNEDIMTS-8017_OPTUNE_LUA_14%20avril%202026_8017_avis.pdf
[hase]: https://has-sante.fr/upload/docs/application/pdf/2021-07/optune_13042021_avis_economique.pdf
[c3]: https://www.tradingkey.com/news/transcripts/262259068-
[c2]: https://www.webull.com.au/news-detail/15276766716830720
[c4]: https://www.fool.com/earnings/call-transcripts/2026/02/26/novocure-nvcr-q4-2025-earnings-call-transcript/
[pip]: https://quartr.com/events/novocure-limited-nvcr-piper-sandler-38th-annual-healthcare-conference_3gLcfswi
[var]: https://fortune.com/2020/08/03/in-the-biggest-health-care-deal-of-the-year-siemens-arm-buys-cancer-treatment-specialists-for-16-4-billion/
[hist]: https://innovationpartnerships.umich.edu/stories/u-m-startup-histosonics-announces-2-25b-acquisition/
