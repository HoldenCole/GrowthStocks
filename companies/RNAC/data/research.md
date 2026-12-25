# Cartesian Therapeutics (RNAC): research dossier

As of 2026-12-24, prices at that day's close ($5.62). USD unless stated. Labels: reported, guidance, consensus, inference (my sums or judgement), secondary (press, data sites, or a data vendor).
Statements line by line are in `processed/accounts.csv`. Model inputs, one per row, are in `processed/facts.csv`. Rows about others start with `NOT RNAC` in the note column.

**Words used**

- Myasthenia gravis (gMG when it spreads beyond the eyes): the body's own antibodies cut the signal from nerve to muscle. AChR-positive: the commonest type.
- MG-ADL: an 8-question daily-life score, 0 to 24. MGC and QMG: scores that include a doctor's tests. Lower is better in all three.
- CAR-T: immune cells changed to attack a chosen cell. BCMA: a marker on the cells that make antibodies.
- Descartes-08: Cartesian's CAR-T. RNA carries the instructions, so they fade within days. Rivals use DNA, which stays.
- Conditioning: chemotherapy given before most cell therapies. Descartes-08 does not use it.
- AURORA: the final-stage trial. BLA: the filing for US approval.
- Old-shareholder rights (CVRs): a promise to pass on money from a drug licensed to Sobi.
- p-value: how often chance alone would give a gap this big. Below 0.05 is the usual bar.

## Ten facts that matter most for valuation

1. **The answer is weeks away.** First AURORA results are "expected in the first quarter of 2027 (1Q27)"; the filing is planned for mid-2027. [Q3 release][q3] (guidance)
2. **The earlier trial was thin, and its numbers changed.** Announced in July 2024: 10 of 14 on drug against 3 of 12, p = 0.018. Published in January 2026: 10 of 15 against 3 of 11, p = 0.047. An exact test gives p = 0.11 (my sum). [2024 release][j24] ; [Nature Medicine][nm]
3. **Ten of 36 randomised patients were left out of the main count.** Nine came from community clinics and one dropped out. The rule was finalised 13 days before the announcement, on the day the data were cut. The result for all 36 on the main goal has not been found. [Nature Medicine][nm]
4. **For one patient in five, a full course could not be made.** Nine of 45 got fewer than six doses and were never randomised. That is a separate nine from the clinic patients. [Nature Medicine][nm]
5. **Placebo is the main danger in AURORA.** The goal is a 3-point gain on MG-ADL at month 4. In two recent rival trials 44% and 52% of placebo patients managed that. If the drug repeats its 64%, the chance of a win is 98% with placebo at 25%, but 50% at 44% and 21% at 52% (my sums, 50 patients a side). [NIMBLE][nim] ; [PREVAIL][kly] (secondary)
6. **The trial is bigger than the company says.** It says about 100. The registry says 128, actual, and closed to new patients. No explanation is given. [Registry][reg]
7. **"Into 2028" leaves out a cash floor in the loan.** From April 2027 it must hold 80% of what it owes, about $40m, while its market value is under $750m. At this year's pace cash meets that floor around August 2027 (inference). [Loan agreement][loan]
8. **The loan asks for sales nobody forecasts.** From January 2029: at least $40m each three months, and rising. Brokers expect $87m for the whole of 2029 (two analysts only). [Loan agreement][loan] ; FMP (consensus)
9. **The rival cell therapies hit trouble; this one has not.** Novartis stopped eight trials in August 2026 after three deaths. Cabaletta paused on 14 December after one. Both use lasting DNA cells after chemotherapy. Cartesian's trial had no severe immune storm called. [Healio, Novartis][nov] ; [Healio, Cabaletta][cab] (secondary)
10. **The $346m debt-like item is not a normal debt.** It is owed to old shareholders only out of Sobi money received. The FDA refused that drug in June 2026, yet the valuation still uses a 95% to 100% chance of success. [10-Q][q] ; [Sobi release][sobi]

## MISSING

| Item | What was tried |
|---|---|
| Result for all 36 randomised patients on the main goal | Paper, 2024 release and deck |
| Results of the nine who got short courses | Paper says they will be reported separately |
| AURORA: chance of a win it was built for, and its assumed placebo rate | Registry, 10-Q, releases, decks |
| Why the registry says 128 | Registry, Q3 release. It may count people who gave cells but were not randomised (inference) |
| Share of AURORA patients for whom a course could not be made | Not disclosed |
| Cost to make a course, yearly capacity, planned price | 10-K, decks. The company says only "potential biologic-like margins" |
| Payer view on a repeat cell therapy in this disease | Two searches |
| Waiver of the missed NCI licence deadline | 10-Q licence note |
| Prepayment charges on the loan | In a fee letter that was not published |
| New filing date for Sobi's drug | Sobi release and one search |
| Yearly limit on use of old tax losses (section 382) | 10-K tax tables R91 to R94 |
| Sales of Imaavy | J&J does not list it. Two searches |
| Myasthenia-only sales for Vyvgart, Ultomiris, Soliris, Uplizna | Makers give one total for all uses |
| List price of Klygefa | One search |
| How many patients would accept a cell therapy | No survey found |
| Reason for the fall of 7 and 8 December | Two searches. One press report says no company news |
| Full MD&A of the September 10-Q | Page cut off; tables and release used instead |

**Seen only in search summaries, not opened:** rows in `facts.csv` that say so, mainly some rival trial gaps, list prices and takeover prices. **Sites that refused, so left:** BioPharma Dive, Fierce Biotech, AstraZeneca and GlobeNewswire.

## A. Segments and accounts

One segment, no product sales. Revenue so far came from Sobi and small grants, both now finished. [10-Q][q] ; [10-K][k]

| $m | FY2023 | FY2024 | FY2025 | 9M25 | 9M26 |
|---|---|---|---|---|---|
| Revenue | 26.0 | 38.9 | 2.8 | 1.9 | 0.1 |
| R&D | 71.3 | 45.1 | 58.0 | 43.3 | 55.5 |
| G&A | 40.5 | 30.1 | 31.5 | 23.3 | 25.2 |
| Write-offs | 0.7 | 7.6 | 56.7 | 0 | 0 |
| Operating loss | (86.4) | (43.9) | (143.4) | (64.8) | (80.7) |
| Net loss | (219.7) | (77.4) | (130.3) | (37.7) | (34.9) |
| Operating cash flow | (51.2) | (23.7) | (73.9) | (56.2) | (70.9) |

| $m | 4Q24 | 1Q25 | 2Q25 | 3Q25 | 4Q25 | 1Q26 | 2Q26 | 3Q26 |
|---|---|---|---|---|---|---|---|---|
| R&D | 11.3 | 14.7 | 14.9 | 13.8 | 14.7 | 19.5 | 20.4 | 15.6 |
| G&A | 7.1 | 8.3 | 7.2 | 7.7 | 8.2 | 7.1 | 8.7 | 9.4 |
| Operating loss | (26.7) | (21.9) | (21.8) | (21.1) | (78.6) | (26.5) | (29.2) | (25.0) |
| Net result | (10.3) | (17.7) | 15.9 | (35.9) | (92.6) | (39.2) | 15.8 | (11.5) |
| Operating cash flow | (7.0) | (23.1) | (17.5) | (15.6) | (17.7) | (22.1) | (21.1) | (27.7) |

Fourth quarters and most quarterly cash flows are derived by subtraction. Net results swing with the old-shareholder liability, so use the operating loss.

**Where research money goes** ($m; [10-Q table][r72], [10-K table][k98])

| | FY2024 | FY2025 | 9M26 | 3Q26 |
|---|---|---|---|---|
| Descartes-08, myasthenia | 12.1 | 22.9 | 31.1 | 6.5 |
| Descartes-08, myositis | 0 | 0 | 1.1 | 0.6 |
| Early programmes | 1.0 | 5.8 | 2.6 | 1.2 |
| Old Selecta programmes | 6.2 | 0 | 0 | 0 |
| Staff | 12.0 | 16.8 | 11.9 | 4.1 |
| Share awards | 3.2 | 4.8 | 2.5 | 0.9 |
| Buildings and other | 10.6 | 7.7 | 6.3 | 2.3 |

Myasthenia spending fell from about $12m a quarter to $6.5m as the trial filled (inference).

## B. Drivers: the drug and the trials

### How it works

Doctors draw a patient's immune cells once. The Frederick factory adds RNA telling them to attack BCMA cells, and splits them into six doses. Nurses give one 20-minute drip a week for six weeks in a clinic, with an hour of watching. Release takes about three weeks. [Paper][nm] ; [May deck][deck]

**Why no chemotherapy.** Lasting cells must multiply inside the body, and chemotherapy clears space for that. These cells do not need to multiply; repeated large doses replace it. The RNA thins out as cells divide, so the effect on the cells ends within days. It does not enter the DNA. The FDA's boxed warning on second cancers covers the DNA products. [Companion paper][nm2] ; [10-K][k]

**What that means for cost and repeats.** One blood draw makes one course. A second course needs a new draw. In the first small trial, three of seven relapsed within 18 months. A model needs a repeat rate; every 12 to 18 months is what the data hint at (inference).

**Second courses, September 2026.** Five patients, a median 16.6 months after the first. MG-ADL fell 6.6 points at month 12, and four kept the benefit. No serious side effects. There was no control group. [Release][ret]

### The mid-stage trial in full (MG-001, part 3)

[Nature Medicine][nm], unless marked.

| Step | Drug | Placebo |
|---|---|---|
| Screened 50, cells drawn 45, course could not be made 9 | | |
| Randomised and dosed: 36 | 20 | 16 |
| Community-clinic patients left out: 9 | 5 | 4 |
| Main count: 26, after one more drop-out | 15 | 11 |

**Why the nine were left out.** The company says its main count is the academic sites. The rule went into the trial plan on 19 June 2024, the day the data were cut. The announcement followed on 2 July. The main goal itself had changed from MG-ADL to MGC in January 2024, after 44 people had joined, before unblinding.

| Month 3 | Drug | Placebo | Note |
|---|---|---|---|
| Main goal: 5 points or more on MGC | 66.7% (10/15) | 27.3% (3/11) | p = 0.047; my exact test 0.11 |
| As first announced | 71% (10/14) | 25% (3/12) | p = 0.018; one patient later changed arm |
| Wider count, as first announced | 69% (11/16) | 33% (5/15) | p = 0.048 [deck][j24d] |
| AChR-positive, same goal | 63.6% (7/11) | 12.5% (1/8) | p = 0.026; my exact test 0.06 |
| **AChR-positive, 3 points on MG-ADL** | **63.6%** | **25.0%** | The AURORA yardstick, a month earlier |
| Average change, MG-ADL | -4.1 | -1.6 | Not significant |
| Average change, MGC | -5.0 | -2.3 | Not significant |

**Durability.** At month 12, 12 patients averaged -4.8 on MG-ADL; 10 kept a 2-point gain and 4 had almost no symptoms. Three were lost from follow-up. No placebo group remained. Patients who had never used a biologic did better (89% responders) than those who had (33%), in tiny groups.

| Side effects | Drug (20) | Placebo (16) |
|---|---|---|
| Serious | 25.0% | 18.8% |
| Infusion reaction | 80.0% | 56.3% |
| Fever | 55.0% | 6.3% |
| Chills | 60.0% | 0% |
| Herpes flare | 15.0% | 0% |

One serious event, a 40°C fever, was tied to the drug. No immune storm (CRS) or nerve toxicity was called, though the authors say the fevers could be read as mild CRS. They also say fever may have told patients which arm they were in. MG-ADL is reported by patients, so that matters. The arms also differed: 36% on placebo had a thymus tumour, 7% on drug.

### AURORA

[Registry NCT06799247][reg] ; [Q3 release][q3]

| Item | Detail |
|---|---|
| Design | Random, 1:1, double-blind, placebo. Placebo patients may cross over later |
| Who | AChR-positive gMG, MG-ADL of 6 or more, earlier treatment, up to 40 mg prednisone |
| Size | "Approximately 100" (company); 128 actual (registry) |
| Goal | Share with a 3-point gain on MG-ADL at month 4 |
| Second goals | MGC, QMG, quality of life, one-year results |
| Dates | Started 6 May 2025. Last main visit 30 December 2026. Trial ends 30 September 2027 |
| FDA | Written agreement in January 2025 that the design can support a filing, "subject to outcome". It does not promise approval |
| Status | RMAT (fast help for cell therapies) and orphan drug |

**It fixes two old flaws.** It takes only AChR-positive patients, and it counts a goal fixed in advance with the FDA. **It adds two risks.** The goal is one the last trial did not lead with, and month 4 is a new time point.

**Chance of a win at different placebo rates** (my sums: drug 63.6%, two-sided 5%)

| Placebo rate | 50 a side | 64 a side | Seen in |
|---|---|---|---|
| 25% | 98% | near 100% | Descartes-08 Phase 2b |
| 31% | 91% | 96% | Batoclimab, a sustained goal |
| 44% | 50% | 60% | NIMBLE |
| 52% | 21% | 26% | PREVAIL |

If the drug scores only 55%, those chances fall to 88%, 67%, 19% and 5% at 50 a side. Goals and patients differ between trials, so this shows direction only.

### Patient funnel

| Step | Number | Source |
|---|---|---|
| US patients with gMG | 106,000+ | [Company deck][deck] |
| Press estimate, diagnosed | 90,000 | [DelveInsight][kly] (secondary) |
| AChR-positive | about 85%, so 77,000 to 90,000 | Same; product is mine |
| On a biologic, among treated | 7% (219 of 2,943, commercial claims, 2016 to September 2024) | [Conference abstract][claims] (secondary) |
| New US starts on eight branded drugs, nine months 2026 | 11,088 | [Veeva][veeva] (secondary), my sum |
| Willing to take a cell therapy | MISSING | |

The company claims a US market of "about $1B or more", counting repeat courses. [Deck][deck] (guidance)

### Other programmes

| Programme | Status |
|---|---|
| Myositis, adults (TRITON) | Phase 2, started April 2026. Up to 50 patients (registry 60), against placebo. Part of the data in 1H27 |
| Myositis, children (HELIOS) | Phase 1/2, started January 2026, about 50. Data 1H27; in May the company said 4Q26 |
| Lupus | Stopped. Four dosed, three doing well. $56.7m written off in 2025 |
| Cells made inside the body (WestGene licence, June 2026) | August: human trial to start in 2H26. November: only "preclinical development". The date vanished without comment |
| Myeloma | Ended |

Sources: [Q3 release][q3], [Q2 release][q2], [10-K][k], registry entries NCT07391605, NCT07089121, NCT06038474.

## C. Guidance and brokers

| Said | When | What happened |
|---|---|---|
| Cash "into mid-2027" | January and March 2026 | "Into 2028" since the May loan |
| AURORA results in 1Q27 | May 2026 | Unchanged in November. No date was given in [March][mar] |
| Childhood trial data in 4Q26 | May 2026 | Now 1H27 |
| Inside-the-body trial starts 2H26 | June, August 2026 | Dropped from the text in November |
| Filing by 4Q26 (licence duty to the NCI) | 2019 | Will be missed; plan is mid-2027 |

**Brokers** (consensus, S&P through [stockanalysis][fc], secondary): seven analysts, average target $33.67, from $16 to $44. Leerink $39 on 22 December. HC Wainwright cut from $30 to $25 in November over a later launch.

| Consensus (FMP, secondary) | 2026 | 2027 | 2028 | 2029 | 2030 |
|---|---|---|---|---|---|
| Sales, $m | 0.4 | 0.4 | 22 | 87 | 235 |
| Earnings per share | -2.18 | -3.55 | -3.69 | -3.26 | -1.53 |
| Analysts on sales | 5 | 5 | 4 | 2 | 2 |

## D. Capital structure

### All shares on one count

| | Shares | Source |
|---|---|---|
| Common, 31 October 2026 | 30,503,005 | [10-Q][q] |
| Conversion by Kalayoglu, 2 December | 1,122,074 | [Holder filing][d13] |
| Series A preferred left, as common | 2,146,271 | 64,388.148 x 33.333 |
| Series B preferred | 437,927 | [10-Q][q] |
| **Economic count** | **34,209,277** | $192m at $5.62 (inference) |
| Options, average $10.72 | 3,547,608 | [Table][r61] |
| Unvested awards | 637,225 | [Table][r62] |
| Warrants, average $46.76 | 692,272 | [Table][r58] |
| Lender conversion, most possible at $8.2526 | 1,817,609 | [Loan][loan] |
| **Everything, strikes ignored** | **40,903,991** | $230m (inference) |

Data sites show $171m because they miss the conversion and the preferred. The preferred has no claim ahead of common stock. Most options and warrants are above today's price, so 34.8m, with awards, is the fair count now.

### Cash, debts and claims

| 30 September 2026 | $m |
|---|---|
| Cash, with $1.7m restricted | 124.7 |
| Loan drawn (repayments with final fee 53.5) | 50.0 |
| Leases | 10.1 |
| Old-shareholder rights, fair value | 346.0 |

Enterprise value is about $121m: $192m plus loan repayments, less cash. It leaves out leases and the old-shareholder rights (inference).

**The loan** (K2 HealthVentures, 22 May 2026). [Agreement][loan] ; [8-K][k28]
- $50m drawn. Interest is 8.95% or prime plus 2.20%, whichever is higher. Interest only for three years, then twelve payments to 1 June 2030, plus a 6.95% fee.
- Next $25m: 2027 only. Needs good AURORA data **and** $125m of new net financing, $75m of it from one share sale.
- Next $25m: needs approval and a first US sale by 1 June 2028. The last $50m is up to the lender.
- The lender may turn up to $15m into shares at $8.2526, or at a lower price if the next big share sale is cheaper.
- It has a claim on everything except patents, and patents cannot be pledged elsewhere.

**Old-shareholder rights.** Holders of Selecta in December 2023 get Sobi milestones (up to $630m) and royalties, after tax and costs. The company keeps up to $750,000 each half-year for overhead. If nothing arrives, nothing is owed. So leave it out of debt, and leave Sobi income out of the model too. [Merger 8-K][m23] ; [fair value table][r11]

**Royalties owed.** NCI: a low single-digit royalty and up to $0.8m. Its deadline for a US filing is 4Q26, which the company will miss. No waiver is mentioned. The licence is not exclusive, and its patents end in 2033 and 2034. Own patents run to 2040 to 2044. Biogen: no fees. [Licence table][r19] ; [10-K][k]

### How long the cash lasts

| Test (all inference) | Months from 30 September | Runs to |
|---|---|---|
| Nine-month pace, $8.0m a month | 15.6 | January 2028 |
| Third-quarter pace, $9.4m a month | 13.3 | November 2027 |
| Nine-month pace, down to the $40m loan floor | 10.4 | August 2027 |

"Into 2028" is just possible on the first line. It ignores the floor and any launch spending. The first look's 1.4 years ties to last year's pace. Either way, a share sale soon after the result looks likely, win or lose.

### Shares sold

| When | What | Price |
|---|---|---|
| November 2023 | $60.25m of preferred at the merger | about $12.10 a share (my sum) |
| July 2024 | $130m, Springer $32.7m, TAS $14.4m | $20.00 |
| 1Q26 | 2.27m into the market | about $6.42 |
| 2Q26 | 0.54m | about $8.64 |
| 3Q26 | 0.38m | about $9.08 |

$75.5m is left on that market programme. [10-Q][q] ; [10-K][k]. Every buyer in 2023 and 2024 is under water at $5.62.

## E. Deals

The present company is a November 2023 merger of private Cartesian into Selecta Biosciences. [8-K][m23]. Since then only licences: 3SBio (up to $15m in milestones, $7.0m paid) and WestGene (terms partly private, $1.0m expensed).

### What buyers have paid for cell therapy in immune disease

| Deal | Price | What they got |
|---|---|---|
| [Lilly, Kelonia][kel], April 2026 | $3.25B upfront, up to $7.0B | Cells made inside the body, first in cancer |
| [Lilly, Orna][orna], February 2026 | Up to $2.4B; upfront not given | RNA, inside the body |
| [AbbVie, Capstan][capn], June 2025 | Up to $2.1B at closing | RNA, inside the body, Phase 1 |
| [UCB, Candid][cand], May 2026 | $2.0B upfront, up to $2.2B | Antibody drug aimed at BCMA, ready for a myasthenia Phase 2 |
| Gilead, Ouro, March 2026 | $1.675B upfront (one report) | Antibody drug aimed at BCMA |
| [BMS, Orbital][orb], October 2025 | $1.5B | RNA, before human trials |
| Gilead, Interius, August 2025 | $350m | Inside the body |

**Buyers paid for cells made inside the body, or antibodies off the shelf. None of these paid for a cell therapy made patient by patient, which is what Cartesian has.**

**The losers.**
- Artiva ended its donor-cell therapy in October 2026 after two deaths and fading benefit. It is cutting 94% of staff and may be wound up, with $319m of cash. [Release][art]
- Novartis has stopped eight trials; Bristol Myers paused enrolment. [Healio][nov] (secondary)
- Cabaletta has paused everything and withdrawn its guidance. [Healio][cab] (secondary)
- Adicet cut 43% of staff and halted its lupus cells. Caribou dropped lupus. Nkarta cut a third of staff. (secondary, search summaries; dates not checked)
- Cartesian itself wrote off lupus.

## F. Costs

Pay in shares: $10.5m in 2025, $7.2m in nine months of 2026 ($2.5m research, $4.7m overhead). Plant spending is small: $0.7m in nine months. Federal tax losses are $209.0m and state losses $265.2m; none is on the balance sheet. [Tax table][r91]. The balance sheet carries $93.9m for Descartes-08 and $48.2m of goodwill. A failed trial would likely mean a write-off with no cash effect (inference).

**The factory.** Frederick, Maryland, over 35,000 square feet, leased to 2031, with more than 200 production runs so far. All cells are made in-house. Old offices in Watertown are sublet until 2028. [10-K][k] ; [Deck][deck]

## G. Customers

None. Two NIH grants ended on 31 May 2026.

## H. Management and holders

- Chief executive Carsten Brunn since December 2018, also chairman since October 2025. Paid $4.3m in 2025. Finance chief Blaine Davis since 2022. [Proxy][pxy]
- **Four senior people left in 19 months:** technology chief (April 2025), science chief (October 2025), chairwoman (October 2025) and medical chief (May 2026, the same day as the loan). No reasons beyond standard wording.
- An accounting weakness from 2023 was fixed by the end of 2024. No major lawsuit found.
- Officers, directors and 5% holders have 67% of votes.

| Holder | Shares | Date |
|---|---|---|
| Timothy Springer | 9,809,877 (33.3%) | [April 2026][pxy] |
| Kalayoglu and trust | 5,942,334 (18.8%) | [December 2026][d13] |
| Squarepoint | 2,209,601 (8.3%) | [March 2026][sq] |
| JPMorgan | 1,486,252 (4.8%) | [June 2026][jpm] |
| Fidelity | 799,743 (3.0%) | [March 2026][fmr] |

**Insider trades, last 12 months** (Form 4, facts only)
- 1 December 2026: the Kalayoglu family trust sold 1,000,000 shares for about $6.2m. Two private sales at $6.21 and $6.20 made up all but 2,743 shares. The box for a pre-set plan is not ticked. [Form 4/A][f4a]
- 6 January 2026: Brunn sold 23,766, Davis 10,591 and Miljkovic 3,573 at $6.82. This looks tied to tax on awards.
- No open-market purchase in the period. The last was director Barabe, 30,000 at $6.86 on 4 December 2025. Springer last bought in April 2025 at $9.43 to $10.92.

**Short interest:** 1.70m shares, 14.7% of the free float, down from 2.07m a month earlier. About 8.5 days to cover. [Statistics][st] (secondary)

## I. Rivals and prices

### Sales

| Drug (all uses unless marked) | 2025 | Latest | Source |
|---|---|---|---|
| Vyvgart (argenx) | $4.2B | $4,534m in 9M26; 3Q26 up 54% | [Release][argx] |
| Ultomiris (AstraZeneca) | $4,718m | $4,016m in 9M26, up 16% | [2025][az25], [9M26][az9] |
| Soliris (AstraZeneca) | $1,837m | $1,076m in 9M26, down 26% | Same |
| Rystiggo (UCB), myasthenia only | €332m | €192m in 1H26, up 32% | [2025][ucb], [1H26][uch] |
| Zilbrysq (UCB), myasthenia only | €217m | €139m in 1H26, up 49% | Same |
| Uplizna (Amgen) | not taken | $451m in 3Q26, up 191% | [Release][amg] |
| Imaavy (J&J) | MISSING | MISSING | not listed |
| Klygefa, Livsayis | none | approved in November 2026 | |

Patients: Vyvgart 19,000 across all uses in 2025. Rystiggo over 2,400 and Zilbrysq over 1,300 by the end of 2025.

### Effect against placebo

| Drug, trial | MG-ADL gap | Responders, drug and placebo | How given |
|---|---|---|---|
| **Descartes-08, Phase 2b** | -2.5, not significant | 64% and 25% (3 points, 19 people) | 6 drips, then none for a year or more |
| Vyvgart, [ADAPT][ada] | not taken | 68% and 30% (2 points, held 4 weeks) | Weekly drips or shots in cycles |
| Rystiggo, [MycarinG][myc] | -2.6 | not taken | Weekly shots in cycles |
| Imaavy, [Vivacity][viv3] | -1.45 | not taken | Drip every 2 weeks |
| Uplizna, [MINT][mint] | -1.9 | not taken | Drip twice a year |
| Livsayis, [NIMBLE][nim] | -2.3 | 77% and 44% (3 points) | Shot four times a year |
| Klygefa, [PREVAIL][kly] | -1.6 | 66% and 52% (3 points) | Weekly self-injection |

Trials differ, so read down with care. The point stands: **Descartes-08 has not shown a bigger effect at three months. Its case is a long gap without treatment.** Livsayis at four shots a year narrows even that.

**Cell therapy rivals.** Kyverna's cells cut MG-ADL by 8.3 points at 24 weeks in seven patients after one dose, some for 18 months, but after chemotherapy. Its Phase 3 fills by mid-2027. [Release][ky]. Cabaletta showed -7.9 in ten patients before its pause. [Release][cab3]. Neither had a placebo group.

### What payers pay now

| | A year | Source |
|---|---|---|
| Soliris | $767,000 | [Milliman, 2022 claims, paid for by UCB][mil] |
| Ultomiris | $585,000 | Same |
| Vyvgart | $327,000 to $409,000 | Same |
| Livsayis | $410,000 list | BioPharma Dive, seen in a search summary (secondary) |
| Fair price for Vyvgart, by ICER | $18,300 to $28,400 | [ICER, 2021][icer] |
| Six cancer CAR-T drugs, one time | $373,000 to $475,000 at launch | [HMPI][hmpi], search summary (secondary) |

US insurers already pay $300,000 to $600,000 a year. A course lasting a year could fit in that range (inference, no payer has said so). ICER's fair value is far lower, and Europe will follow that kind of sum. **Cost to make is unknown.** One study of ordinary patient-made cells put it at $78,000 to $93,000 a patient (search summary, secondary). Cartesian saves the virus, but makes six doses.

### Published approval rates, 2011 to 2020

| Group | Final trial works | Final stage to approval |
|---|---|---|
| Immune diseases | 65.3% | 61.4% |
| Neurology | 53.1% | 46.0% |
| Rare diseases, not cancer | 60.4% | 56.6% |
| All drugs | 57.8% | 52.4% |
| CAR-T | 66.7%, only 3 trials | 66.7%, all cancer |

[BIO, QLS and Informa report][bio]. Myasthenia sits between immune disease and neurology.

## J. The two cases

**Bull.** The first cell therapy for an immune disease that works like an ordinary outpatient drug. No chemotherapy, no lasting change to DNA, no deaths in the mid-stage trial, while bigger rivals have stopped after deaths. Patients got a year from six visits, and a second course worked. AURORA enrolled more people than planned, with an agreed design. The stock carries about $121m for all of it, in a market where Vyvgart alone sells over $6B a year at its current pace. Seven brokers average $33.67.

**Bear.** The proof is 26 chosen patients, with numbers that moved and an exact test that fails. The average gains were not significant. Placebo rates in this disease have climbed to 44% and 52%. One in five may not get a full course. Two easy new drugs arrived in November 2026, one needing four shots a year. Buyers want cells made inside the body, and Cartesian's own version has slipped. Even a win brings a share sale, a cash floor and a sales floor no broker expects it to meet. Four leaders left, and a former director's family trust sold $6m of stock four weeks before the last trial visit.

**Contradictions to weigh**
- "Up to $150m of non-dilutive financing": $50m is in hand, $15m can become shares, and $25m needs a $75m share sale.
- "Durable": yes in 10 of 12 followed patients, but no control group after month 3.
- "No chemotherapy" is a real edge on safety. It may also be why the effect looks smaller than Kyverna's (inference).

## K. Dates ahead

| When | What | Source |
|---|---|---|
| 30 December 2026 | Last main AURORA visit | [Registry][reg] |
| 1Q27 | **AURORA first results** | [Q3 release][q3] |
| 1 April 2027 | Loan cash floor starts | [Loan][loan] |
| 11 April 2027 | 2022 warrants expire | [10-K][k] |
| 1H27 | Part of the myositis data, adults and children | [Q3 release][q3] |
| 15 June 2027 | FDA decision on Kyverna's cells in stiff person syndrome, the first of its kind | [Kyverna][kyd] (secondary) |
| Mid-2027 | Filing for approval | [Q3 release][q3] |
| 1 December 2027 | Last day for the second loan slice | [Loan][loan] |
| 1 June 2028 | Approval and first sale needed for the third slice | [Loan][loan] |
| 1 January 2029 | Loan sales floor starts | [Loan][loan] |

## L. Unit economics

Almost nothing is disclosed. Known: one blood draw, six doses, about three weeks to release, all made at Frederick, given by ordinary infusion nurses. Unknown: price, cost, capacity, repeat rate, share of failed batches at scale. A model must assume all five and show them as assumptions. The loan's sales floor, $160m a year from 2029, is a useful cross-check: at $300,000 a course that is about 530 courses a year (inference).

## Is it a frontier company?

**Yes on the science, but only narrowly as a company.** Cells given a short-lived RNA instruction, at an ordinary clinic, with no chemotherapy, would be new to medicine, and this is the first to reach a final-stage trial against placebo as far as I found. If it works it opens cell therapy to common immune diseases. But the company is one drug and one trial, made patient by patient, while the big money has moved to cells made inside the body. Its own entry there is early and slipping. It is a frontier bet decided by one result in 1Q27, not yet a frontier platform. (my view)

## Checks on the earlier screen

| Screen said | Found |
|---|---|
| Price $5.55, 23 December | $5.62 at the 24 December close |
| 39.7m diluted shares | Ties to the 10-Q. But it counts 605,869 lender shares, leaves out about 1.2m more, and counts options and warrants far above the price. 34.2m is the economic count |
| Nine clinic patients left out | Right, but there was a second, different nine: no full course could be made |
| 10 of 14 against 3 of 12 | Replaced in January 2026 by 10 of 15 against 3 of 11, p = 0.047 |
| About 100 patients | Registry says 128 |
| Cash 1.4 years, company says into 2028 | Both are roughly right. Neither counts the $40m loan floor from April 2027 |
| $50m loan | Up to $15m may become shares; the rest has hard tests |
| Average of 61% to approval | Right for immune disease. Neurology is 46% |
| Net cash $64m | Ties with leases in |
| Not mentioned | Sobi drug refused, NCI deadline, the December sale and conversion, two new rivals, deaths at rivals, four departures |

**What ties:** all but one of 51 checks in `processed/accounts_checks.csv`. FY2023 is off by $3.7m, because one line held outside equity is not tagged. **Accounts** are US GAAP; full years audited, quarters not. Prices, short interest and broker figures come from data sites and are marked secondary.

[q3]: https://stockanalysis.com/news/pr/640-cartesian-therapeutics-reports-third-quarter-2026-financial-results-and-provides-business-update/
[q2]: https://stockanalysis.com/news/pr/26108-cartesian-therapeutics-reports-second-quarter-2026-financial-results-and-provides-business-update/
[mar]: https://www.sec.gov/Archives/edgar/data/1453687/000145368726000063/exhibit991_earningsrelease.htm
[j24]: https://www.sec.gov/Archives/edgar/data/1453687/000114036124032080/ef20031962_ex99-2.htm
[j24d]: https://www.sec.gov/Archives/edgar/data/1453687/000114036124032080/ef20031962_ex99-3.htm
[nm]: https://pmc.ncbi.nlm.nih.gov/articles/PMC13004676/
[nm2]: https://pmc.ncbi.nlm.nih.gov/articles/PMC13004674/
[nim]: https://www.neurologylive.com/view/cemdisiran-shows-therapeutic-potential-phase-3-nimble-trial-generalized-myasthenia-gravis
[kly]: https://www.delveinsight.com/blog/klygefa-approval-for-gmg
[reg]: https://clinicaltrials.gov/study/NCT06799247
[loan]: https://www.sec.gov/Archives/edgar/data/1453687/000145368726000087/cartesian-k2hvxloanandsecu.htm
[k28]: https://www.sec.gov/Archives/edgar/data/1453687/000145368726000087/rnac-20260522.htm
[deck]: https://www.sec.gov/Archives/edgar/data/1453687/000145368726000087/rnaccorpdeckmay2026.htm
[nov]: https://www.healio.com/news/rheumatology/20260902/three-deaths-halt-novartis-car-tcell-trials-in-autoimmune-diseases
[cab]: https://www.healio.com/news/rheumatology/20261221/cabaletta-bio-pauses-car-tcell-program-in-autoimmune-diseases-after-patient-death
[cab3]: https://biospace.com/press-releases/cabaletta-bio-reports-third-quarter-2026-financial-results-and-provides-business-update
[q]: https://www.sec.gov/Archives/edgar/data/1453687/000145368726000111/rnac-20260930.htm
[r11]: https://www.sec.gov/Archives/edgar/data/1453687/000145368726000111/R11.htm
[r19]: https://www.sec.gov/Archives/edgar/data/1453687/000145368726000111/R19.htm
[r58]: https://www.sec.gov/Archives/edgar/data/1453687/000145368726000111/R58.htm
[r61]: https://www.sec.gov/Archives/edgar/data/1453687/000145368726000111/R61.htm
[r62]: https://www.sec.gov/Archives/edgar/data/1453687/000145368726000111/R62.htm
[r72]: https://www.sec.gov/Archives/edgar/data/1453687/000145368726000111/R72.htm
[k]: https://www.sec.gov/Archives/edgar/data/1453687/000145368726000064/rnac-20251231.htm
[k98]: https://www.sec.gov/Archives/edgar/data/1453687/000145368726000064/R98.htm
[r91]: https://www.sec.gov/Archives/edgar/data/1453687/000145368726000064/R91.htm
[sobi]: https://www.inderes.fi/en/releases/swedish-orphan-biovitrum-ab-sobi-receives-complete-response-letter-from-fda-for-nasp-nanoencapsulated-sirolimus-plus-pegadricase
[ret]: https://www.sec.gov/Archives/edgar/data/1453687/000145368726000105/pressrelease9292026.htm
[claims]: https://www.aan.com/msa/public/events/abstractdetails/62724
[veeva]: https://www.veeva.com/resources/gmg-treatments-commercial-performance-q3-2026/
[fc]: https://stockanalysis.com/stocks/rnac/forecast/
[st]: https://stockanalysis.com/stocks/rnac/statistics/
[d13]: https://www.sec.gov/Archives/edgar/data/1453687/000119312526486940/xslSCHEDULE_13D_X02/primary_doc.xml
[m23]: https://www.sec.gov/Archives/edgar/data/1453687/000119312523275461/d869185d8k.htm
[pxy]: https://www.sec.gov/Archives/edgar/data/1453687/000145368726000072/rnac-20260428.htm
[sq]: https://www.sec.gov/Archives/edgar/data/1453687/000164257526000003/xslSCHEDULE_13G_X01/primary_doc.xml
[jpm]: https://www.sec.gov/Archives/edgar/data/1453687/000001961726000272/xslSCHEDULE_13G_X02/primary_doc.xml
[fmr]: https://www.sec.gov/Archives/edgar/data/1453687/000031506626001134/xslSCHEDULE_13G_X02/primary_doc.xml
[f4a]: https://www.sec.gov/Archives/edgar/data/1453687/000206483226000377/xslF345X06/form4a.xml
[kel]: https://investor.lilly.com/news-releases/news-release-details/lilly-acquire-kelonia-therapeutics-advance-vivo-car-t-cell
[orna]: https://investor.lilly.com/news-releases/news-release-details/lilly-acquire-orna-therapeutics-advance-cell-therapies
[capn]: https://news.abbvie.com/2025-06-30-AbbVie-to-Acquire-Capstan-Therapeutics,-Further-Strengthening-Commitment-to-Transforming-Patient-Care-in-Immunology
[cand]: https://pharmaphorum.com/news/ucb-buys-cell-therapy-biotech-candid-2bn-upfront
[orb]: https://www.businesswire.com/news/home/20251009968216/en/Bristol-Myers-Squibb-Strengthens-and-Diversifies-Cell-Therapy-Portfolio-with-Acquisition-of-Orbital-Therapeutics
[art]: https://www.sec.gov/Archives/edgar/data/0001817241/000119312526432806/d102135dex991.htm
[argx]: https://www.sec.gov/Archives/edgar/data/0001697862/000169786226000034/a02earningspressreleaseq3.htm
[az25]: https://mb.cision.com/Public/309/4305098/80ce8f98cc37eca1.pdf
[az9]: https://www.sec.gov/Archives/edgar/data/901832/000165495426009256/a0835b.htm
[ucb]: https://www.ucb.com/sites/default/files/2026-02/UCB-PR-2025-FY-Results-ENG.pdf
[uch]: https://www.ucb.com/sites/default/files/2026-07/260729_HY%20Management%20Report_2026-EN.pdf
[amg]: https://www.amgen.com/newsroom/press-releases/2026/11/amgen-reports-third-quarter-2026-financial-results
[ada]: https://pmc.ncbi.nlm.nih.gov/articles/PMC13233976/
[myc]: https://pubmed.ncbi.nlm.nih.gov/37059507/
[viv3]: https://med.muni.cz/neurosciencehub/news/safety-and-efficacy-of-nipocalimab-in-adults-with-generalised-myasthenia-gravis-vivacity-mg3-a-phase-3-randomised-double-blind-placebo-controlled-study
[mint]: https://www.neurology.org/doi/10.1212/WNL.0000000000211217
[ky]: https://stockanalysis.com/news/pr/2806-kyverna-therapeutics-announces-completion-of-bla-submission-for-miv-cel-in-stiff-person-syndrome-and-reports-third-quarter-2026-financial-results/
[kyd]: https://finviz.com/news/433661/kyverna-therapeutics-announces-fda-acceptance-and-priority-review-of-bla-for-miv-cel-in-stiff-person-syndrome
[mil]: https://milliman.com/-/media/milliman/pdfs/2023-articles/11-16-23_gmg-treatment-cost-analysis.ashx
[icer]: https://icer.org/news-insights/press-releases/icer-publishes-final-evidence-report-and-policy-recommendations-on-therapies-for-myasthenia-gravis/
[hmpi]: https://hmpi.org/2026/02/18/car-t-therapy-escalating-costs-in-an-expanding-market/
[bio]: https://www.cphi-online.com/46/resourcefile/11/36/30/2021%20Clinical%20Development%20Success%20Rates%202011-2020%20v17.pdf
