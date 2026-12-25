# Kyverna Therapeutics (KYTX): research dossier

As of 2026-12-24. Prices at the 2026-12-23 close ($5.17). US dollars unless stated. Labels: reported, guidance, consensus, management claim (said by the company, not checked by anyone), inference (my sums or judgement), secondary (press, data sites, search summaries).
Statements line by line are in `processed/accounts.csv`, with the tie-out in `accounts_checks.csv`. Model inputs, one per row, are in `processed/facts.csv`. Rows about others start with `NOT KYTX` in the note column.

**Where it is run from.** Emeryville, California. A Delaware company, founded in June 2018. All employees and all long-lived assets are in the US. [10-K][k] ; [10-Q segment note][r22]
**Ties to China: none found that matter.** No staff, plant, partner, licensee or major holder there in the 10-K. The makers are in Massachusetts, Pennsylvania and England. What does turn up: one granted Chinese patent inside the NIH patent family, general US-China risk wording, and a director who earlier worked on a Chinese launch for another cell-therapy company. [10-K][k]

**Words used**

- Stiff person syndrome (SPS): a rare nerve disease. The body's own antibodies cause painful stiffness and spasms.
- Myasthenia gravis (MG; gMG when it spreads beyond the eyes): antibodies cut the signal from nerve to muscle.
- CAR-T: a patient's own immune cells, changed in a factory to attack a chosen cell, then put back. Miv-cel (once KYV-101) attacks cells that carry CD19, which make antibodies.
- T25FW: seconds to walk 25 feet. 20% faster is usually called a real gain. MG-ADL and QMG: scores of how bad MG is. Lower is better.
- CRS: a body-wide immune reaction, graded 1 to 4. ICANS: the same in the brain. IEC-HS: a rarer and deadlier form.
- IVIg: an infusion of donated antibodies, the usual drug for SPS.
- BLA: the filing for US approval. PDUFA date: the day the FDA aims to decide.
- NTAP: an extra Medicare payment to hospitals for new, costly drugs. MS-DRG 018: Medicare's fixed hospital payment for a CAR-T stay.

## Ten facts that matter most for valuation

1. **The whole case for approval is 26 patients with no control group.** KYSA-8 was one-arm and open-label at three US sites. Everyone knew they had the drug, and the main test was a walking test. [JAMA Neurology][jama] (reported)
2. **Placebo has fooled this field before.** The one sizeable blinded trial in SPS (rituximab, 24 patients) failed. Four patients in each group felt better, and the authors blamed "a considerable placebo effect". [PubMed][ritux] (reported)
3. **The effect is still far larger than drift would explain.** Patients walked 46% faster at 16 weeks (median) and 49% faster at one year. Eight of the 12 who used a walking aid no longer needed it. [JAMA][jama] ; [one-year release][y1] (reported)
4. **But "95% sustained" is not the full count.** It covers only week-16 responders. Of all 26, those at least 20% faster went from 21 to 20, and two went back on IVIg. [One-year release][y1] ; [24 Sept call][c924] (reported)
5. **FDA decision: 15 June 2027, priority review.** The filing had first been promised for the first half of 2026 and was finished in November. [FDA acceptance][fda] ; [10-K][k] (reported)
6. **The main factory had never been inspected by the FDA, by its own account in November 2025.** ElevateBio's site in Waltham is the lead commercial source. A failed inspection would delay approval whatever the data say. [Pharma Manufacturing][pmfg] (secondary) ; [supply 8-K][k27]
7. **Rivals' deaths hang over the whole class.** Novartis stopped eight trials in August 2026 after three deaths. Cabaletta paused everything on 14 December after one. Kyverna reports no deaths in its SPS trial and says it has seen no high-grade CRS or ICANS in over 100 patients. [Healio, Novartis][nov] ; [Healio, Cabaletta][cab] ; [JAMA][jama]
8. **Medicare's extra payment looks out of reach until October 2028.** For the year starting October 2027 a drug must be approved by 1 May 2027. The decision is due six weeks later, and applications have closed. [CMS][ntap] (reported, timing is inference)
9. **Cash ends around December 2027 without new money.** $170.6m at 30 September, about $35m used a quarter. "Into 2028" counts loan money not yet drawn. In December 2025 the promise was "through 2028". [Q3 release][q3] ; [December 2025 prospectus][b5] (inference on date)
10. **The patient count is the company's own.** It says 6,000 diagnosed in the US. The one US study gives about 3,700 to 5,700 when scaled up, and found that only 59 of 273 people with the billing code truly had the disease. Denmark's rate would give about 1,350. [Crane 2024][crane] ; [Denmark][dk] (scaling is inference)

**Plain verdict on the evidence.** The effect in SPS looks real, but it rests on a tiny, uncontrolled trial. The evidence that Kyverna can become far bigger is weak. SPS alone is likely a small market. A much larger company needs MG or multiple sclerosis to work, and those rest on seven and about eight patients. (inference)

## MISSING

| Item | What was tried |
|---|---|
| Any FDA word on label, follow-up trial, outside panel or factory inspection | FDA acceptance release, December 8-K, 11 transcripts, press. The CEO said in September it was "difficult to predict" on a panel |
| Whether ElevateBio's site has been inspected since November 2025 | Makers' pages, trade press, one search |
| Planned list price | Only "significant premium" to cancer CAR-T |
| Cost to make one dose | Only "biologics-like margins". Prices in the supply contract are blacked out |
| Yearly batches the makers can supply, and minimum purchase amounts | Blacked out in the [supply contract][ex102] |
| Cash floor and sales floor in the loan | Blacked out in the [July amendment][ex104]. Only dates are public |
| Whether the last $15m of the first loan slice was drawn by 31 December | No filing yet |
| How the $3.8m owed to Kite by 31 December was paid | No filing yet |
| Results by antibody level, and details of the patients who did not respond | JAMA article body and the 24 September call |
| Hospital days and factory turnaround time in KYSA-8 | JAMA text as far as readable |
| Full natural-history results (153 patients) | [AAN abstract][nh] describes 183 patients and gives no walking results |
| SPS cost of care from an outside source | Three searches. Only company claims |
| SPS patients in Europe and Japan, and any plan to sell there | Company says it is "assessing". Danish and Orphanet rates used |
| Options by strike price | Filings give averages only. Officers' strikes are in section D |
| Reason for the 27% rise on 17 December | Two searches. Press ties it to the FDA news of the 15th |
| Payer policies for miv-cel | None published. One search |
| SPS-only sales for any rival | No drug is approved for SPS |
| Accounts before 2023 | Not in the XBRL file; 2021 and 2022 revenue only |
| MD&A of the September 10-Q | Page cut off. Note pages and release used |

**Sites that refused, so left:** ir.kyvernatx.com, Benzinga, Neurology, Fierce Biotech, Medscape, NeurologyAdvisor. **Seen only in search summaries, page not opened:** the 2001 and 2017 to 2024 deal and price facts marked secondary, bluebird patient starts, the published cost of a dose, the outpatient rule and JY231. Rival sales, prices and takeovers reused from the other dossiers in this project were checked there, not again here.

## A. Segments and accounts

One segment. No product sales, ever. Gilead paid $7.0m in 2022 and $5.7m in 2021; nothing since. [10-Q segment note][r22] ; [IPO prospectus][ipo]

| $m | FY2023 | FY2024 | FY2025 | 9M25 | 9M26 | 3Q26 |
|---|---|---|---|---|---|---|
| Research and development | 49.9 | 112.5 | 133.7 | 103.7 | 81.9 | 27.0 |
| General and administrative | 12.5 | 30.1 | 36.1 | 26.8 | 41.9 | 15.9 |
| Net loss | 60.4 | 127.5 | 161.3 | 123.5 | 120.0 | 41.9 |
| Cash used in operations | 52.4 | 114.3 | 153.7 | 120.2 | 117.3 | 35.4 |
| Pay in shares | 2.2 | 8.4 | 10.1 | 7.4 | 10.3 | 3.6 |

[XBRL][x] ; [10-K][k] ; [Q3 release][q3]. Overhead nearly doubled in a year (3Q26 $15.9m against $8.3m) as the company got ready to sell. Research fell.

| Research spending, $m | FY2025 | 9M26 |
|---|---|---|
| Miv-cel, outside costs | 76.1 | 38.9 |
| Other programs | 3.2 | 1.2 |
| Staff and other | 54.4 | 41.7 |

[10-K][k] ; [10-Q segment note][r22]

## B. The drug and its trials

### Stiff person syndrome: KYSA-8, the trial the FDA is reviewing

| | |
|---|---|
| Design | Phase 2, one arm, open-label, **no control**, 3 US sites, September 2024 to May 2025 |
| Who | Adults 18 to 75, antibody-positive, not helped enough by at least one immune drug. Median 3.2 years since diagnosis |
| Numbers | 27 enrolled, **26 treated**. One left after an unrelated injury |
| Before | All had tried IVIg or a similar infusion; 4 rituximab; 4 plasma exchange |
| Treatment | 3 days of low-dose chemotherapy, then one infusion of 100 million cells. Other immune drugs stopped |

[JAMA Neurology, November 2026][jama] ; [Registry][reg8]

| Result | Week 16 | One year (data cut July 2026) |
|---|---|---|
| T25FW, median change | 46% faster | 49% faster |
| T25FW, mean change | 7.69 s faster (95% range 3.64 to 11.74); start median 11.1 s | not taken |
| At least 20% faster | 21 of 26 (81%) | 20 of 26 (77%) |
| Walking aid no longer needed | 8 of 12 | 8 of 12 |
| Off long-term immune drugs | 26 of 26 | **24 of 26 (92%)** |
| Disability score (mRS) | 0.8 better | 1.0 better |
| Six-minute walk, median | 89 m further | 119 m further |

[JAMA][jama] ; [one-year release][y1] ; [October release][y1b] ; [April slides][sl]

- **How long it lasts.** One year is the longest full read. Two patients went back on IVIg after eight months: one had never responded, one chose to. [24 Sept call][c924] Two of the first three patients treated outside the trial stayed off drugs for 15 to 26 months. The third had a severe form and gained little. [April slides][sl]
- **A warning on lasting effect.** B cells had returned in 54% by week 16 and about 65% by a year. The authors note that relapse could come from antibody-making cells that lack CD19. [JAMA][jama] ; [touchNEUROLOGY][touch] (secondary)
- **The comparison group.** The company also filed a look back at more than 150 patients on usual drugs for up to ten years. It says walking did not improve. The public abstract gives no such numbers, and three of its authors work for Kyverna. [AAN abstract][nh] ; [Q3 release][q3]
- **Against the "nothing works" claim.** In a separate study 24 of 36 SPS patients had a meaningful response to monthly IVIg over a median of 40 months. IVIg also won a small placebo trial in 2001. [IVIg study][ivig] ; [NEJM 2001][nejm]

**Side effects in the 26** [JAMA][jama]

| | |
|---|---|
| CRS, any | 24 (92%): 10 grade 1, **14 grade 2** |
| Needed tocilizumab, and steroids | 21 each (81%) |
| ICANS | 3 (12%), all grade 1 |
| Drug-related events of grade 3 or worse | 11 (42%). Low white cells in 5 (19%) |
| Serious, drug-related | 3. One was **grade 4 neck swelling that needed a breathing tube**, gone in 9 days |
| Deaths | None |

"No high-grade CRS or ICANS" is true. "Outpatient" is harder to square with four in five patients needing rescue drugs (inference). CAR-T labels in cancer carry the FDA's strongest warnings, including second cancers, and the 10-K expects similar risk. [10-K][k]

**What the FDA has, and has said**

- Speed-up status (RMAT) for SPS in July 2024 and orphan status in August 2024. [10-K][k]
- Filed in parts. Manufacturing section in by August 2026, all of it on 12 November 2026, with one-year data and the natural-history study. [Q2 release][q2] ; [Q3 release][q3]
- Accepted with priority review. Decision date 15 June 2027. [FDA acceptance][fda]
- **On label:** "We're not disclosing specific label" (April). Asked then if approval might be limited to antibody-positive patients, the company did not answer. The trial took only antibody-positive patients. [April call][c422] HC Wainwright calls label width the "biggest variable" for early sales. [Investing.com][hcw] (secondary)
- **On safety after Novartis:** the FDA "did not reach out" about it, and had agreed the safety file at the pre-filing meeting. This was said before Cabaletta's death. [24 Sept call][c924] (management claim)
- **On further trials and inspection:** nothing found. The MG Phase 3 has a control group and could serve as support (inference).
- **Odds of a clean yes.** From 2011 to 2020, 94% of immune-disease filings were in the end approved. [BIO][bio] Recent cell and gene filings did worse: refusals rose from 18% to 42% of decisions, by the trade body's count. [Adia Med citing ARM][arm] (secondary, periods not given) About 75% of 426 refusal letters, all products, raised a manufacturing point. [Cell and Gene][crl] (secondary)

### Myasthenia gravis: KYSA-6

| | |
|---|---|
| Phase 2 | **7 patients**, one arm, all had failed immune drugs |
| 24 weeks | MG-ADL down 8.3, QMG down 11.7 |
| 52 weeks | MG-ADL down 8.2, QMG down 12.8. All responded; 57% nearly symptom-free; 6 of 7 off immune drugs |
| Safety | CRS in all, mostly grade 1; no ICANS. The 10-K lists one grade 4 low white-cell count |
| Phase 3 | About 60, split 1 to 1 against usual care, open-label, cross-over allowed. MG-ADL and QMG at 24 weeks |
| Timing | First patient December 2025. All enrolled by mid-2027. Main data September 2027 on the registry |

[Q3 release][q3] ; [10-K][k] ; [Registry][reg6]. In November the CEO said there had been no severe side effects in MG. The 10-K shows three patients with grade 3 or 4 events. [Jefferies, November][jef] ; [10-K][k]

### The rest

| Use | Stage | Patients | Note |
|---|---|---|---|
| Progressive multiple sclerosis | Two university trials | 6 at Stanford, 2 at UCSF | Five of five assessable patients stable or better. Plan due early 2027 |
| Rheumatoid arthritis | Phase 1 done, Berlin | 6 | Half in remission at last check. [Nature Medicine][ra] |
| Lupus kidney disease | **Stopped** | 8 on the registry | Both company trials ended early |
| Systemic sclerosis | **Stopped** | 3 | |
| KYV-102, made from whole blood | **Put aside, November 2026** | none | This was the cheaper, faster version |
| KYV-201, donor cells, with Intellia | Before trials | none | |

[Registry file in raw][regk] ; [Q3 release][q3] ; [PMS release][pms] ; [UCSF preprint][ucsf]

## C. Guidance and consensus

| Promise | Made | What happened |
|---|---|---|
| File in SPS in 1H26 | [Dec 2025][dec25], [10-K, Mar 2026][k] | **Missed.** Done 12 November 2026 |
| Cash "through 2028" | [Dec 2025][b5] | Now "into 2028", loan included. [Q3][q3] |
| Launch in 2027 | 2026 calls | Still held |
| MG Phase 3 enrolled by mid-2027 | [Q3][q3] | Open |
| About 10 centers at launch, reaching half of 2,000 to 2,500 patients | [April call][c422] | Open |
| Price at a "significant premium" to $500,000 to $600,000 | 2026 calls | Open |

**Brokers** (consensus, secondary): six, all positive. Average $32, from $25 (HC Wainwright, 15 December) to $41 (Wells Fargo, 8 December, up from $33). Morgan Stanley $33. [stockanalysis][fc] The average is six times the price, so treat it as a sign of doubt in the market, not as a guide to value.

| Consensus (FMP, secondary) | 2027 | 2028 | 2029 | 2030 |
|---|---|---|---|---|
| Sales, $m | 17.5 | 114.7 | 394.0 | 609.8 |
| Range, $m | 6 to 32 | 40 to 280 | 129 to 922 | 199 to 1,427 |
| Loss per share | 2.93 | 2.12 | 0.06 | 0.12 |
| Analysts on sales | 5 | 5 | **2** | **2** |
| Patients that needs at $700,000 each (inference) | 25 | 164 | 563 | 871 |

2029 and 2030 are weak evidence, and 871 patients a year cannot come from SPS alone (inference). File: `raw/fmp_estimates.json`.

## D. Capital structure

### Shares

| | Shares | Note |
|---|---|---|
| Common, 6 November 2026 | 63,221,970 | [10-Q][q]. Worth $327m at $5.17 |
| Options | 9,939,059 | Average $6.08. 3,686,252 can be used now, at $5.01 |
| Stock units | 1,919,385 | |
| Performance units | 150,486 | |
| Warrants, pre-funded warrants | none listed | [Per-share note][r20] |
| **Everything** | **75,230,900** | $389m, strikes ignored (inference) |

[Option table][r19]. The plan grows by 5% of shares each year (3.0m added in January 2026).

**Strikes seen in officers' filings** [FMP, Form 4 data in raw]: CEO 2,579,259 at $6.89 and 332,500 at $2.06; medical chief 425,000 at $3.29; new finance chief 325,000 at $8.54; commercial chief 300,000 at $9.00; technology chief 300,000 at $8.08; CEO again 350,000 at $8.95. **Every grant made in 2026 found there is under water.**

### Money

| 30 September 2026 | $m |
|---|---|
| Cash and securities | 170.6 |
| Loan | 25.0 |
| Leases | 7.5 |
| Owed to Kite by 31 December 2026, cash or shares | 3.8 |

Net of the loan the market pays about $181m for the business, or nearer $217m on my guess of year-end cash ($135m). [10-Q liquidity note][r10] ; [Q3 release][q3] (inference)

**The Oxford Finance loan**, October 2025, changed July 2026. [8-K][loan] ; [Amendment 8-K][loan2] ; [Amendment text][ex104] ; [10-K][k]

| | |
|---|---|
| Drawn | $25m |
| Next $15m | Only until 31 December 2026 |
| Then $5m to $20m | Until September 2027. Needs a step that is blacked out |
| Then two lots of $20m | Until March 2028. One needs sales, one needs good trial data |
| Last $50m | At the lender's choice |
| Cost | Overnight rate or 3.75%, plus 5%. Never below 8.75%. Works out at 10.8% |
| Repaid | From November 2028, or a year later if sales goals are met. Ends October 2030 |
| Security | Everything, patents included |
| **Cash floor** | From 28 February 2027. A blacked-out share of the loan |
| **Sales floor** | First tested June, September or December 2027, depending on money raised. Excused by enough cash or market value |
| Default if | Missed floors, Nasdaq delisting, a "material adverse change" |

The July changes hold only if the $15m is drawn. The sales floor could start within weeks of approval (inference).

**How long the cash lasts** (inference): 14 months at the third-quarter pace, to about December 2027. Another $15m adds one month. Launch spending would shorten it, first sales would help. **A share sale around the FDA decision looks close to certain.**

### Shares sold

| When | Shares | Price |
|---|---|---|
| IPO, February 2024 | 14.5m | **$22.00** [Prospectus][ipo] |
| November 2025, into the market | 2.48m | about $6.60 (my sum) |
| 18 December 2025 | 13.33m, plus 0.70m | **$7.50**, against $10.24 the day before. [Prospectus][b5] |
| 2Q26, into the market | 0.43m | about $7.90 net |
| 3Q26, into the market | 0.73m | about $7.27 net |

$90.7m is left on that market program. [Stock note][r18]. Every buyer in a listed offering is under water at $5.17. The company sold shares within three days of its best news, and the price fell 32.5% on 17 December.

## E. Deals and rights

| Partner | What | Owed |
|---|---|---|
| NIH, May 2021 | Exclusive world rights to the CAR design | $3.3m paid upfront, $0.2m a year, low single-digit royalty, $5.7m of stage payments to first approval, a share of any sublicence income |
| Kite (Gilead), settled October 2025 | Old agreement ended | $2.5m paid; **$3.8m due by 31 December 2026**. In shares at $5.17 that is 0.74m (inference) |
| Intellia, December 2021 | KYV-201 only | Up to $64.5m, low to mid single-digit royalty |
| Oxford Biomedica, September 2023 | Virus that carries the gene | Licence and supply; terms private |
| ElevateBio, July 2026 | Makes the drug for sale | Five years, then yearly. Minimum volumes in some years. Exit fees if Kyverna leaves early |

[Licence note][r15] ; [10-K][k] ; [Supply 8-K][k27] ; [Supply contract][ex102]. No company bought or sold.

## F. Costs, taxes, makers

**Who makes it.** ElevateBio in Waltham, Massachusetts, is the main source. Minaris in Philadelphia is second. No plant of its own. Over 98% of batches worked in trials (management claim). [Supply news][bpi] ; [Jefferies, June][jun]

- ElevateBio's technology chief in November 2025: "We haven't been audited by the FDA yet." Its fact sheet says the same of all regulators. [Pharma Manufacturing][pmfg] ; [Fact sheet][cirm]
- Minaris says it has three plants "with commercial approvals" in Philadelphia. It does not say from whom. [Minaris][min] So a proven back-up exists, if it is in the filing. Whether it is has not been said.
- The 10-K warns that some suppliers are the only source. [10-K][k]

**Cost to make a dose.** Not given. What others show:

| | |
|---|---|
| Published 2019 estimate, one CAR-T dose | about $95,800 (secondary) |
| Autolus, 3Q26, sales of $41.2m, cost of sales $17.9m | gross margin **57%**, nine months 44% [10-Q][autq] |
| Abeona, 3Q26, sales of $13.5m, cost of sales $5.7m | **58%**, nine months 63% [Release][abeq] |
| bluebird, FY2024, $84m a year | cost of goods above sales [10-K][blue] |
| Iovance, 3Q26, $121m a quarter | 60%, without depreciation and amortization [Data][iova] |

Corrected on 25 December 2026. The first version said -18% for Autolus and 30% for Abeona. The data site adds research to the cost of revenue. The figures above are US GAAP cost of sales, with write-downs and royalties in it. Stock made before approval may flatter Abeona.

**"Biologics-like margins at launch" has no support in these peers** (inference). They reach 57% to 60% after one to two and a half years.

**Taxes.** Old losses: $245.1m federal, $333.8m California and other states. Little expected to be lost to ownership changes, except $12.1m of federal credits. [10-K][k]

## G. Patients, payers and centers

### How many patients

| Source | Rate | US patients |
|---|---|---|
| Company, from billing codes | | **6,000**, of whom 2,000 to 2,500 not helped by immune drugs |
| Colorado study, loose rules | 2.11 per 100,000 adults | 5,700 |
| Colorado study, strictest rules | 1.36 | 3,700 |
| Colorado study, antibody-positive only (59%) | 1.25 | 3,400 |
| Denmark, whole country, 2022 | 0.39 of all ages | 1,350 |

[April slides][sl] ; [Crane 2024][crane] ; [Denmark][dk]. Scaling to 269.8m adults or 341.8m people is mine. [Census][cens] The Colorado center is an SPS referral center and ran the trial, so its rate may be high (inference). New cases were 0.35 per 100,000 a year, or about 940. Europe: Orphanet says 1 to 9 per million. [Orphanet][orph]

If a third of them fail immune drugs, the ready pool is 1,100 to 2,500, and a one-time drug uses it up (inference).

### What they get now

Muscle relaxants for about 90%; IVIg off-label for many. Nothing is approved. [April slides][sl] Management puts care at $700,000 to over $1.5m across three years. No outside figure was found, so do not lean on it. [Jefferies, November][jef] (management claim)

### Price against other one-time cell drugs

| Drug | Price |
|---|---|
| Yescarta, Breyanzi, Kymriah (cancer CAR-T) | $503,580; $531,350; $593,533 [HMPI][hmpi] |
| Tecelra (cancer) | $727,000 at launch [Fierce Pharma][tecp] (secondary) |
| Miv-cel | "Significant premium" to $500,000 to $600,000 (management claim) |

I use $700,000 net in sums here (inference).

### How hospitals get paid

Management expects about half of patients on Medicare or Medicaid. [Morgan Stanley, September][ms] (management claim)

- **Hospital stay, Medicare:** a flat rate of about $333,500 in the year to September 2027. [DRG page][drg] (secondary) Medicare then pays 80% of costs beyond that plus $49,346. [Rule summary][hfma]
- **My sum:** at a $700,000 drug and $60,000 of care, the hospital is about $125,000 short before local extras.
- **Extra new-drug payment:** up to 65% of the drug's cost. Not before October 2028, as fact 8 explains.
- **Outpatient, Medicare:** the drug's average price plus 6%. [Avalere][aval] (secondary) So **outpatient use decides whether hospitals want this drug**. Management expects it, while 81% in the trial needed rescue drugs.
- **State Medicaid:** varies by state and slow. [AJMC][ajmc] (secondary)

**Centers.** About ten at launch, all already set up for CAR-T. The company says they cover about half of the ready patients. In a survey of 20 doctors with many patients, 85% would use it. [April slides][sl] (management claim)

## H. Management, holders, lawsuits

| Role | Who | Since |
|---|---|---|
| Chief executive | Warner Biddle, ex-Kite | September 2024 |
| Executive chair | Christi Shaw, ex-Kite chief executive | January 2026 |
| Finance chief | Gregory Martini, ex-Ironwood | **18 May 2026** |
| Commercial chief | Nadia Dac | **May 2026** |
| Technology chief | Mayo Pujols | **February 2026** |
| Medical chief | Naji Gehchan | January 2025 |

[10-K][k] ; [January 8-K][k0112] ; [May 8-K][k18] ; [CCO letter][ex101] ; [February 8-K][k0203]. **Finance, commercial, factory and legal heads all changed in the year of the filing.** [Q2 release][q2] The last finance chief stayed under a year. Shares fell about 20% over the two trading days around that news. CEO pay was $1.8m in 2025 and $15.0m in 2024, mostly options at $6.89. [10-K][k]

| Holder | Shares | Date |
|---|---|---|
| Vida Ventures | 4,777,060 (7.9%) | [March 2026][pxy] |
| Westlake | 4,657,257 (7.7%) | [March 2026][pxy] |
| GordonMD | 4,521,318 (7.3%) | [Sept 2026][g1], up from 3.06m |
| Gilead | 4,126,119 (6.8%) | [March 2026][pxy] |
| AIGH | 3,650,000 (5.9%) | [Sept 2026][g2], new |
| Northpond | 3,466,826 (5.7%) | [March 2026][pxy] |
| BlackRock | 3,103,757 (5.1%) | [June 2026][g3] |
| Bain Capital Life Sciences | 2,885,000 (4.75%) | [June 2026][g4], down from 3.11m |

**Insider trades** (Form 4 data, facts only)
- **No open-market purchase or sale by an officer or director was found in 2026.** Data run to 29 May.
- 18 December 2025: Westlake, tied to director Beth Seidenberg, bought 133,333 at $7.50 in the offering.
- 15 December 2025: technology chief Karen Walker sold 23,998 at $12.20, straight after using options at $4.83. That was the day of the trial result. She left in February.
- The CEO set up a selling plan for up to 434,998 shares, running to 15 December 2026. No sale under it was found. [10-K][k]

**Lawsuits** (from the [10-Q][r16]). A shareholder class action from December 2024 in federal court in California says the IPO papers were misleading. In October 2026 the judge ended one claim for good and let two go on. Two related suits are on hold. The company says it has "good and substantial defenses" and has set nothing aside.

**Short interest:** 10.27m shares, 27% of the free float, up from 9.80m a month earlier. About 11 days to cover. [Statistics][st] (secondary) That is high.

**Auditor:** BDO. No accounting weakness found in the 10-K.

## I. Rivals, launches and takeovers

### In stiff person syndrome

| Rival | Stage | Patients | Main result due |
|---|---|---|---|
| Vyvgart Hytrulo | Phase 2/3, university-run | 26 | December 2027 |
| IVIg (Kedrion) | Phase 3 | 38 | January 2028 |
| CTX112, donor cells (CRISPR) | Phase 1, several nerve diseases | 220 | December 2029 |
| C-CAR168 (China) | Phase 1, several nerve diseases | 15 | June 2027 |

[Registry file in raw][regs]. Kyverna has a clear lead of a year or more. An approved IVIg would give payers a cheaper first step (inference).

### In myasthenia gravis

| Drug | Sales, 2025 | Latest |
|---|---|---|
| Vyvgart, all uses | $4.2B | $4,534m in 9M26 [argenx][argx] |
| Ultomiris, all uses | $4,718m | $4,016m in 9M26 [AstraZeneca][az9] |
| Rystiggo | EUR 332m | EUR 192m in 1H26 [UCB][ucb] |
| Zilbrysq | EUR 217m | EUR 139m in 1H26 [UCB][ucb] |
| Klygefa, Livsayis | none | Approved November 2026 (secondary) |

These cost insurers about $327,000 to $767,000 a year in 2022. [Milliman][mil] That helps the case for one $700,000 dose. But they are shots with no chemotherapy, and one is given four times a year.

**Cell therapy in MG:**

| | Result | State |
|---|---|---|
| Descartes-08 (Cartesian), no chemotherapy | 10 of 15 against 3 of 11 on placebo | Phase 3 result in 1Q27 |
| Rese-cel (Cabaletta) | MG-ADL down 7.9 in ten | **Paused** after a death |
| Rap-cel (Novartis) | | **Stopped** after three deaths |
| Zola-cel (BMS) | | Enrollment paused; one death from infection |
| JY231, made inside the body | 3 MG patients improved | Phase 1 (secondary) |
| TPST-4003, made inside the body | none | First patients due late 2026 (secondary) |

[Cartesian release][rnac] ; [Nature Medicine][nm] ; [Healio][cab] ; [Healio][nov] ; [Medscape, search summary][jy] ; [Tempest][tpst]. Making cells inside the body needs no factory step and no chemotherapy. That is the long-term threat. It has its own trouble: a patient died in a Chinese trial in August 2026. [Autoimmune Institute][ai] (secondary)

Kyverna says its design (a different "on switch" and slow, usual manufacturing) is safer. Cabaletta also had 96% of 71 patients with no brain reaction before its death. **About 100 patients cannot rule out a 1 to 3% death rate** (inference).

### How one-time drugs for rare diseases sold

| Drug | First years | Read |
|---|---|---|
| Zolgensma | $361m, $920m, $1,350m; since about $1,210m to $1,230m | Fast. Fatal in babies, nothing else like it, then flat |
| Elevidys | $200m, $821m, $899m (secondary) | Fast. Then deaths, and shipments cut back |
| Papzimeos | $151m by 3Q26, $73m in that quarter | Fast |
| Ryoncil | $11m, then $115m a year | Good. Children, rare disease |
| Casgevy | $10m, $116m, $219m in 9M26 | Slow, then building |
| bluebird, three drugs | $4m, $29m, $84m. **26 patients started in 2023**, over 100 treated in 2025 | Slow. Cost more to make than it sold for |
| Zevaskyn | $5m, $9m, $11m, $13m a quarter | Slow. 15 patients by autumn (secondary) |
| Luxturna | $27m, about $250m over six years; CHF 41m in 2025 | Pool of patients ran out |
| Hemgenix | under 20 patients by August 2024; $65m in the year to June 2025; over 100 patients by July 2026 | Slow. Good drugs exist |
| Kebilidi, Lenmeldy | $57m and $40m in 2025 | Small. Very rare childhood diseases |
| Roctavian | $3.5m, $26m, then up for sale | Failure |
| Tecelra | $1m, $4m, $11m a quarter, then sold for $55m | Failure for its owner |
| Aucatzyl | $9m to $46m a quarter over two years | Steady, still loses money on each sale |

[Swissinfo][swi] ; [GEN][gen] ; [Precigen][pgen] ; [Mesoblast data][meso] ; [Vertex][vrtx] ; [bluebird 10-K][blue] ; [bluebird 2023][blue23] ; [Abeona data][abeo] ; [Abeona, Stifel][abst] ; [Recon][recon] ; [CSL][hem] ; [BioPharma Dive][roc] ; [Tecelra sale][tec] ; [Autolus data][autl]

**What fits SPS?** Not deadly in months, patients known and few, cell-therapy center care, about ten centers. That looks like bluebird and Abeona, with perhaps 15 to 60 patients in the first full year, not Zolgensma (inference).

### What buyers paid

| Target | Price | Stage |
|---|---|---|
| AveXis (Novartis), 2018 | $8.7B | Before approval |
| Spark (Roche), Feb 2019 | $4.3B, 122% premium | Just approved. Sales then faded |
| Kite (Gilead), 2017 | $11.9B | Filed |
| Arcellx (Gilead), Feb 2026 | $7.8B | Filed; approved 22 December 2026 |
| Orchard (Kyowa Kirin), Oct 2023 | $387m, up to $478m; 144% premium | Approved in Europe |
| 2seventy (BMS), Mar 2025 | $286m | On sale, shrinking |
| **bluebird (Carlyle), 2025** | **$5.00 a share** | Three approved drugs |
| **Tecelra (US WorldMeds), 2025** | **$55m** plus up to $30m | On sale |
| Kelonia, Orna, Capstan, Orbital, 2025-26 | $1.5B to $3.25B upfront or in total | **Cells made inside the body** |

[Reuters via Yahoo][avx] ; [Roche][spk] ; [Orchard][orch] ; [Carlyle][carl] ; [Gilead, Kite][kite] ; [ApexOnco table][apex] ; [2seventy][two] ; [Tecelra sale][tec] ; [Nature][nat]. **For immune disease, buyers have paid for in-body cells, not for patient-by-patient ones.** Gilead owns 6.8% of Kyverna and both bosses came from Kite. That is a possible buyer, no more (inference).

### Patents

| | End |
|---|---|
| NIH design, granted in the US | **2035**, plus up to 5 years if extended |
| Own patents on use in kidney lupus | 2042 to 2043, still pending |
| Own patents on use in MG, SPS and MS | 2044, still pending |
| No close copies after US approval | 12 years, so to 2039 |
| Orphan protection | 7 years, same drug and disease only. It does not stop another CAR-T |

[10-K][k]

## J. Bull and bear

**Bull.** Patients in wheelchairs and on canes walked again after one dose. The effect held for a year with 92% off drugs, against a disease with nothing approved. The company says the FDA agreed the trial plan. The FDA gave speed-up status and priority review, and decides in June 2027. It would be the first approved CAR-T for any immune disease. Its rivals have stopped after deaths, and the MG scores are the deepest around. The market pays under $220m for all this, and seven patients with MG point at a market where one drug sells above $6B a year across its uses. If approved, a short interest of 27% could add fuel.

**Bear.** The file is 26 patients, unblinded, with a test that depends on effort, in a disease where blinded patients on placebo also felt better. The main factory had never seen an FDA inspector a year ago. Even with a yes, ten centers, chemotherapy, low Medicare rates and perhaps 2,000 ready patients point to a bluebird-like start. Cash runs out in late 2027, the loan has blacked-out floors, and the company has shown it will sell shares into good news. One death could stop the program. MG has many drugs already, and in-body cells are coming. Makers of approved one-time drugs such as bluebird and Tecelra were sold for little.

**What the price assumes** (inference). About $217m for the business after year-end cash. My cost sum: at $700,000 a dose, $150,000 to make and treat, and 3% royalty, each patient leaves about $530,000. Yearly spending is running near $150m in cash. So **it takes about 285 patients a year to break even.** That is one in eight of the company's own ready pool, every year.

| 2031, SPS only (inference) | Patients | Sales | Worth at 3 times sales |
|---|---|---|---|
| Poor launch | 60 | $42m | $126m |
| Middling | 175 | $123m | $368m |
| Strong | 350 | $245m | $735m |

New shares needed first: perhaps $150m to $250m, or 25% to 50% more shares at about today's price. So **SPS alone does not make it "far bigger"; it needs MG.** The project's earlier notes gave $6.19 a share if it works and $0.92 if it does not, so today's price already needs about 81% odds. (`screen/frontier/us_health.md`)

## K. Dates to watch

| When | What | Source |
|---|---|---|
| 31 December 2026 | Last day for the next $15m of loan; Kite's $3.8m due | [Loan][loan2], [10-Q][r15] |
| 1Q27 | Cartesian's MG trial result, first controlled look at the idea | [Release][rnac] |
| Early 2027 | Plan for progressive multiple sclerosis | [Q3][q3] |
| 28 February 2027 | Loan cash floor starts | [Loan][ex104] |
| Any day | FDA factory inspection; Cabaletta and Novartis findings | |
| 1 May 2027 | Medicare cut-off, which Kyverna would miss | [CMS][ntap] |
| Mid-2027 | MG Phase 3 fully enrolled | [Q3][q3] |
| **15 June 2027** | **FDA decision** | [Release][fda] |
| June to December 2027 | First sales floor in the loan | [Loan][ex104] |
| 2H27 | First sales; share sale likely | (inference) |
| Late 2027 to early 2028 | MG Phase 3 result | [Registry][reg6] |
| October 2028 | First chance of Medicare's extra payment | [CMS][ntap] (inference) |

**How the price has moved.** First close $30.00 in February 2024. Low $1.78 in April 2025. $5.17 now. [Prices][px]

| Date | Move | Why |
|---|---|---|
| 15 Dec 2025 | +23.2% to $10.82 | Trial result |
| 17 Dec 2025 | **-32.5%** | Share sale |
| 20 to 23 Apr 2026 | up 13%, then -14%, +5%, -13% | Full data; the market sold it |
| 15 and 18 May 2026 | -11.6%, -10.0% | Finance chief left |
| 10 Jul 2026 | -13.5% | Two days after the loan change |
| 14 Dec 2026 | -13.5% | Cabaletta death |
| 15 and 17 Dec 2026 | +16.7%, +26.6% | FDA acceptance |

## L. Unit economics

Nothing disclosed. My frame per patient, all inference: price $700,000; making it $100,000 to $150,000; royalty about 3%; support and freight extra. That is 75% to 80% gross margin **only at a few hundred patients a year**. At the 15 to 60 of a slow start, fixed factory minimums would push it far lower, as at bluebird in 2024.

[k]: https://www.sec.gov/Archives/edgar/data/1994702/000119312526126242/kytx-20251231.htm
[q]: https://www.sec.gov/Archives/edgar/data/1994702/000119312526457043/kytx-20260930.htm
[r10]: https://www.sec.gov/Archives/edgar/data/1994702/000119312526457043/R10.htm
[r15]: https://www.sec.gov/Archives/edgar/data/1994702/000119312526457043/R15.htm
[r16]: https://www.sec.gov/Archives/edgar/data/1994702/000119312526457043/R16.htm
[r18]: https://www.sec.gov/Archives/edgar/data/1994702/000119312526457043/R18.htm
[r19]: https://www.sec.gov/Archives/edgar/data/1994702/000119312526457043/R19.htm
[r20]: https://www.sec.gov/Archives/edgar/data/1994702/000119312526457043/R20.htm
[r22]: https://www.sec.gov/Archives/edgar/data/1994702/000119312526457043/R22.htm
[ex102]: https://www.sec.gov/Archives/edgar/data/1994702/000119312526457043/kytx-ex10_2.htm
[ex104]: https://www.sec.gov/Archives/edgar/data/1994702/000119312526344607/kytx-ex10_4.htm
[ex101]: https://www.sec.gov/Archives/edgar/data/1994702/000119312526344607/kytx-ex10_1.htm
[x]: https://data.sec.gov/api/xbrl/companyfacts/CIK0001994702.json
[pxy]: https://www.sec.gov/Archives/edgar/data/1994702/000119312526152835/kytx-20260410.htm
[ipo]: https://www.sec.gov/Archives/edgar/data/1994702/000119312524028334/d530411d424b4.htm
[b5]: https://www.sec.gov/Archives/edgar/data/1994702/000121390025123032/ea0270045-424b5_kyverna.htm
[k27]: https://www.sec.gov/Archives/edgar/data/1994702/000119312526316916/kytx-20260723.htm
[k18]: https://www.sec.gov/Archives/edgar/data/1994702/000119312526227920/kytx-20260514.htm
[k0203]: https://www.sec.gov/Archives/edgar/data/1994702/000119312526034464/kytx-20260129.htm
[loan]: https://www.sec.gov/Archives/edgar/data/1994702/000119312525261719/kytx-20251102.htm
[loan2]: https://www.sec.gov/Archives/edgar/data/1994702/000119312526298979/kytx-20260708.htm
[g1]: https://www.sec.gov/Archives/edgar/data/1994702/000091957426008017/xslSCHEDULE_13G_X02/primary_doc.xml
[g2]: https://www.sec.gov/Archives/edgar/data/1994702/000149315226047551/xslSCHEDULE_13G_X02/primary_doc.xml
[g3]: https://www.sec.gov/Archives/edgar/data/1994702/000201238326002893/xslSCHEDULE_13G_X02/primary_doc.xml
[g4]: https://www.sec.gov/Archives/edgar/data/1994702/000119312526350332/xslSCHEDULE_13G_X02/primary_doc.xml
[sl]: https://www.sec.gov/Archives/edgar/data/1994702/000119312526168287/d100817dex991.htm
[fda]: https://stockanalysis.com/news/pr/369386-kyverna-therapeutics-announces-fda-acceptance-and-priority-review-of-bla-for-miv-cel-in-stiff-person-syndrome/
[q3]: https://stockanalysis.com/news/pr/2806-kyverna-therapeutics-announces-completion-of-bla-submission-for-miv-cel-in-stiff-person-syndrome-and-reports-third-quarter-2026-financial-results/
[q2]: https://stockanalysis.com/news/pr/7176-kyverna-therapeutics-reports-pipeline-progress-and-second-quarter-2026-financial-results/
[y1]: https://stockanalysis.com/news/pr/7174-kyverna-therapeutics-reports-positive-one-year-data-demonstrating-durable-clinical-responses-and-favorable-safety-profile-for-miv-cel-in-stiff-person-syndrome-and-generalized-myasthenia-gravis/
[y1b]: https://stockanalysis.com/news/pr/7172-kyverna-therapeutics-presents-full-one-year-registrational-data-set-demonstrating-sustained-clinical-benefit-of-miv-cel-in-stiff-person-syndrome-at-ms-toronto/
[pms]: https://stockanalysis.com/news/pr/7171-kyverna-therapeutics-highlights-promising-updated-clinical-data-with-miv-cel-in-progressive-multiple-sclerosis-at-ms-toronto-2026/
[c924]: https://stockanalysis.com/stocks/kytx/transcripts/759296-study-update/
[c422]: https://stockanalysis.com/stocks/kytx/transcripts/648370-status-update/
[dec25]: https://stockanalysis.com/stocks/kytx/transcripts/531151-study-result/
[jef]: https://stockanalysis.com/stocks/kytx/transcripts/796846-jefferies-global-healthcare-conference/
[jun]: https://stockanalysis.com/stocks/kytx/transcripts/671934-jefferies-global-healthcare-conference-2026/
[ms]: https://stockanalysis.com/stocks/kytx/transcripts/745855-morgan-stanley-24th-annual-global-healthcare-conference/
[st]: https://stockanalysis.com/stocks/kytx/statistics/
[fc]: https://stockanalysis.com/stocks/kytx/forecast/
[px]: https://stockanalysis.com/api/symbol/s/kytx/history?range=5Y&period=Daily
[jama]: https://jamanetwork.com/journals/jamaneurology/fullarticle/2856388
[touch]: https://touchneurology.com/insight/miv-cel-shows-sustained-one-year-clinical-improvements-in-stiff-person-syndrome-phase-2-kysa-8-findings/
[k0112]: https://www.sec.gov/Archives/edgar/data/1994702/000119312526009810/kytx-20260108.htm
[ritux]: https://pubmed.ncbi.nlm.nih.gov/28749549/
[ivig]: https://pubmed.ncbi.nlm.nih.gov/35798561/
[nejm]: https://pubmed.ncbi.nlm.nih.gov/11756577/
[crane]: https://pubmed.ncbi.nlm.nih.gov/39621949/
[dk]: https://pmc.ncbi.nlm.nih.gov/articles/PMC13412219/
[cens]: https://www.census.gov/newsroom/press-releases/2026/vintage-2025-pop-estimates.html
[orph]: https://www.orpha.net/en/disease/detail/3198
[nh]: https://index.mirasmart.com/AAN2026/PDFfiles/AAN2026-000966.html
[ra]: https://pubmed.ncbi.nlm.nih.gov/42661098/
[ucsf]: https://pubmed.ncbi.nlm.nih.gov/42818477/
[reg8]: https://clinicaltrials.gov/study/NCT06588491
[reg6]: https://clinicaltrials.gov/study/NCT06193889
[regk]: https://clinicaltrials.gov/search?term=KYV-101
[regs]: https://clinicaltrials.gov/search?cond=Stiff%20person%20syndrome
[nov]: https://www.healio.com/news/rheumatology/20260902/three-deaths-halt-novartis-car-tcell-trials-in-autoimmune-diseases
[cab]: https://www.healio.com/news/rheumatology/20261221/cabaletta-bio-pauses-car-tcell-program-in-autoimmune-diseases-after-patient-death
[ai]: https://www.autoimmuneinstitute.org/articles/car-t-cell-therapy-for-autoimmune-disease/
[hcw]: https://www.investing.com/news/analyst-ratings/kyverna-therapeutics-stock-holds-buy-rating-after-fda-accepts-bla-for-mivcel-93CH-5092378
[bio]: https://www.cphi-online.com/46/resourcefile/11/36/30/2021%20Clinical%20Development%20Success%20Rates%202011-2020%20v17.pdf
[arm]: https://adiamed.com/alliance-for-regenerative-medicine-2026-data/
[crl]: https://www.cellandgene.com/doc/complete-response-letters-for-cgts-share-this-common-theme-0001
[pmfg]: https://www.pharmamanufacturing.com/production/scale-up/article/55327475/well-funded-startup-elevatebio-looks-to-attain-critical-manufacturing-mass
[cirm]: https://www.cirm.ca.gov/wp-content/uploads/2025/03/ElevateBio-summary-sheet.pdf
[bpi]: https://www.biopharminternational.com/view/kyverna-therapeutics-and-elevatebio-sign-commercial-manufacturing-agreement-for-miv-cel
[min]: https://minaris.com/global-footprint-for-local-manufacture/
[ntap]: https://www.cms.gov/medicare/payment/prospective-payment-systems/acute-inpatient-pps/new-medical-services-and-new-technologies
[hfma]: https://www.hfma.org/wp-content/uploads/2026/08/510155-FY-2027-IPPS_LTCH-PPS-Final-Rule-Summary.pdf
[drg]: https://quickintell.com/medical-coding/drg/018
[aval]: https://avalerehealth.com/thought-leadership/new-car-t-policies-affect-access-and-reimbursement/
[ajmc]: https://www.ajmc.com/view/it-s-time-to-reimagine-reimbursement-for-car-t-cell-therapy
[hmpi]: https://hmpi.org/2026/02/18/car-t-therapy-escalating-costs-in-an-expanding-market/?pdf=6087
[tecp]: https://www.fiercepharma.com/pharma/adaptimmune-scores-fda-nod-first-engineered-cell-therapy-solid-tumor
[tec]: https://www.biopharmadive.com/news/adaptimmune-sale-tecelra-us-worldmeds-cell-therapy/754231/
[autl]: https://stockanalysis.com/stocks/autl/financials/?p=quarterly
[autq]: https://www.sec.gov/Archives/edgar/data/0001730463/000173046326000148/autl-20260930.htm
[abeq]: https://www.sec.gov/Archives/edgar/data/0000318306/000149315226050609/ex99-1.htm
[abeo]: https://stockanalysis.com/stocks/abeo/financials/?p=quarterly
[iova]: https://stockanalysis.com/stocks/iova/financials/?p=quarterly
[meso]: https://stockanalysis.com/stocks/meso/financials/?p=quarterly
[blue]: https://www.sec.gov/Archives/edgar/data/1293971/000129397125000009/R5.htm
[blue23]: https://www.sec.gov/Archives/edgar/data/1293971/000129397124000010/exhibit99120240324.htm
[abst]: https://www.investing.com/news/transcripts/abeona-at-stifel-2026-healthcare-conference-launch-gains-and-pipeline-bet-93CH-5019182
[recon]: https://reconstrategy.com/2025/02/commercial-performance-of-aav-gene-therapies-market-review-and-future-implications/
[swi]: https://www.swissinfo.ch/eng/multinational-companies/whatever-happened-to-the-worlds-most-expensive-drug/75388576
[gen]: https://www.genengnews.com/topics/genome-editing/top-10-best-selling-gene-therapies-2/
[pgen]: https://www.sec.gov/Archives/edgar/data/0001356090/000095010326016970/dp256359_ex9901.htm
[vrtx]: https://www.sec.gov/Archives/edgar/data/875320/000087532026000287/ex-991_q32026.htm
[hem]: https://newsroom.csl.com/2026-07-24-Our-Continued-Commitment-to-the-Hemophilia-B-Community-An-Update-on-HEMGENIX-R-etranacogene-dezaparvovec-drlb-Supply-and-Patient-Access
[roc]: https://biopharmadive.com/news/biomarin-divest-roctavian-hemophilia-gene-therapy/803931
[avx]: https://ca.finance.yahoo.com/news/novartis-boosts-2019-targets-third-052753944.html
[spk]: https://www.roche.com/investors/updates/inv-update-2019-02-25.htm
[orch]: https://www.sec.gov/Archives/edgar/data/1748907/000119312523251143/d537538dex991.htm
[carl]: https://www.carlyle.com/media-room/news-release-archive/carlyle-sk-capital-partners-and-bluebird-bio-amend-merger-agreement
[kite]: https://www.gilead.com/news-and-press/press-room/press-releases/2017/8/gilead-sciences-to-acquire-kite-pharma-for-119-billion
[apex]: https://www.gilead.com/news/news-details/2026/gilead-sciences-completes-acquisition-of-arcellx-ahead-of-potential-commercial-launch-of-anito-cel
[two]: https://www.fiercepharma.com/pharma/bristol-myers-buys-cell-therapy-partner-2seventy-286m-taking-full-control-abecma
[nat]: https://www.nature.com/articles/d41573-026-00068-8
[argx]: https://www.sec.gov/Archives/edgar/data/0001697862/000169786226000034/a02earningspressreleaseq3.htm
[az9]: https://www.sec.gov/Archives/edgar/data/901832/000165495426009256/a0835b.htm
[ucb]: https://www.ucb.com/sites/default/files/2026-07/260729_HY%20Management%20Report_2026-EN.pdf
[mil]: https://milliman.com/-/media/milliman/pdfs/2023-articles/11-16-23_gmg-treatment-cost-analysis.ashx
[rnac]: https://ir.cartesiantherapeutics.com/news-releases/news-release-details/cartesian-therapeutics-highlights-recent-progress-and-outlines
[nm]: https://pmc.ncbi.nlm.nih.gov/articles/PMC13004676/
[jy]: https://www.medscape.com/viewarticle/good-first-try-vivo-car-t-neurologic-autoimmune-disease-2026a1000yc3
[tpst]: https://ir.tempesttx.com/news-releases/news-release-details/tempest-unveils-next-generation-vivo-car-t-pipeline-first
