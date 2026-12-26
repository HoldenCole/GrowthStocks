# Scribe Therapeutics (SCTX): research dossier

As of 2026-12-26. Price is the 24 December close, $12.86. USD unless stated.
Labels: reported, company claim, consensus, secondary (press, data vendors), inference (mine).
"Extract" means the words came from a search result limited to sec.gov. The prospectus page cuts off before that part, so I could not read it in place.
`processed/accounts.csv` has the statements line by line. `processed/facts.csv` has model inputs, one per row. Rows about others start with `NOT SCTX`.

**Words used**

- LDL cholesterol: the "bad" kind. PCSK9: a liver gene. Less PCSK9 means less LDL cholesterol.
- Silencing: putting chemical marks on a gene so it turns off. The DNA letters do not change. Also called epigenetic editing.
- Base editing: changing one DNA letter for good. This is Lilly's route.
- STX-1150: Scribe's lead drug, one drip into a vein. It silences PCSK9.
- Lp(a) and triglycerides: two other blood fats. STX-1200 and STX-1400 aim at them, by cutting DNA.
- Outcome trial: a large trial that counts heart attacks, strokes and deaths.
- mg/kg: dose by body weight.

## The five facts that would change the value most

1. **How far LDL cholesterol falls in people, and at what dose.** First data are due in the first half of 2027. The bar is about 55% to 60%. Lilly's one-time drug reached 62%, and a daily pill reaches 56% to 59%. Sections B1, I.
2. **Whether it stays down, and whether the liver is fine.** The two-year claim rests on one group of four monkeys. First data will show months, not years. Section B1.
3. **Who pays for the late trials.** LDL cholesterol alone has been enough for FDA approval of PCSK9 drugs. No one has shown that holds for a one-time gene treatment. Scribe cannot fund a big heart outcome trial. Section B3.
4. **Whether second place is worth much.** Lilly is already in Phase 2. A pill costs $315 a month at list and can be stopped. Section I.
5. **How many shares are sold on the way.** Cash is $174m against a market value of $244m. About 48% of the shares come free after 19 January 2027. Section D.

## Ten facts that matter most for valuation

1. **There is no human result yet.** All of Scribe's cholesterol data are from animals, and the monkey drug was a prototype. [Prospectus][p] ; [May release][eas]
2. **The market pays about $69m above cash.** Market value $244m less $174m of cash. That covers three programs, two partner deals and the tools. (inference) [Price][px] ; [SEC data][x]
3. **Cash is $9.20 a share, but not all of it is spare.** After liabilities other than deferred revenue it is about $7.91. (inference) [SEC data][x]
4. **The company says cash lasts into the first half of 2029.** That covers Phase 1, not a large trial. [Third quarter][pr] (company claim)
5. **Lilly is about two years ahead.** VERVE-102 has data from 35 people and started a 175-person Phase 2 on 24 September 2026. [Lilly][v102] ; [Registry][v2]
6. **Silencing has now worked in people, for another disease.** Tune reports effects out to 17 months after one dose in hepatitis B. This is the best outside support for Scribe. [Tune][tune] (company claim)
7. **A close cousin stopped.** nChroma halted its silencing trial in November 2026 after nine people. It gave no reason. [Boston Report][nc] (secondary, written with AI) ; [Registry][ncr]
8. **The FDA accepts LDL cholesterol as a stand-in measure.** Its July 2026 review of Merck's pill says so in plain words. That was for a pill, not a gene treatment. [FDA review][fda]
9. **A similar target sold for about $0.94bn in cash.** Lilly bought Verve in July 2025 with early human data in hand. Scribe has none yet. [Verve release][vd] ; `companies/CRSP/data/research.md`
10. **The stock fell 65% from its August high.** It closed at $37.25 on 24 August and $12.86 on 24 December. I found no news that explains it. [Price][px]

## MISSING

| Item | What was tried |
|---|---|
| Dose levels, people per dose, how many have been dosed | Registry, S-1, prospectus, both 10-Qs, all releases |
| Date the first person was dosed | Registry gives a start of 30 June 2026. No release names the day |
| Liver tests in the 3.0 and 1.5 mg/kg monkeys | Extract says only "no prolonged liver toxicity". It does not rule out a short rise |
| Doses in the formal safety studies | May and November releases say no harm at the highest doses. No numbers |
| Two-year monkey data in a journal | Two searches. Only posters and releases |
| Any US trial filing, or a Phase 2 plan | Prospectus, 10-Q, releases. The trial is in Australia and New Zealand only |
| FDA view on LDL alone for a one-time gene treatment | FDA search, Verve's last 10-K (part read), Scribe's prospectus |
| Cost of a heart outcome trial from a page I opened | Four searches. Figures seen only in extracts, below |
| Why nChroma stopped | Endpoints refused. Pharma Letter page came back empty. A third report says no reason was given |
| Why SCTX fell on 30 September, 5 October, 8 and 22 December | News searches, filings list. Nothing found |
| Research against overhead costs for 2024 and 2025 | The filing page cuts off. Totals only, from a vendor |
| Spending by program | 10-Q note 24 splits by type of cost, not by program |
| Full table of holders before the IPO | Cut off. Holder filings used instead |
| Whether rivals' silencing patents block Scribe | Extract only. No outside legal opinion found |
| Terms and end of the Biogen deal | Prospectus gives no detail |
| A chief medical officer | Company site lists none. Development is led by a senior vice president |
| Date of the first annual report | Not announced. Likely March 2027 (inference) |
| Company view on price per patient | None found |

**Seen only in search summaries, so not in facts.csv**

- A study of 138 main trials put the dearest at $346.8m on average. Another review was quoted at $200m to $400m for a heart outcome trial.
- YOLT-101: drip reactions in most people and raised liver enzymes in about half.
- One summary said six people had been dosed in three groups. I could not trace it to Scribe. Do not use it.

## A. Segments

One business: research. All revenue is from partners.

| $m | 2024 | 2025 | 9M 2025 | 9M 2026 |
|---|---|---|---|---|
| Revenue | 27.4 | 51.2 | 42.1 | 5.8 |
| Operating loss | -42.8 | -26.1 | -15.0 | -32.7 |
| Net loss | -47.8 | -21.8 | -11.9 | -33.7 |

2024 and 2025 are vendor copies of the audited accounts. The prospectus confirms the net losses. [Vendor][saf] ; [Prospectus][p] ; [SEC data][x]

**Do not treat 2025 revenue as a base.** Much of it was old upfront money being counted as work was done. Deferred revenue fell from $72.4m at the end of 2024 to $38.4m. [SEC data][x]

## B. Drivers

### B1. STX-1150: the science and what is shown

It is a set of RNA instructions in a fat particle made by Acuitas. The liver makes a protein that finds PCSK9 and marks it as "off". The protein then goes away. The marks should stay. [Prospectus][p]

**Monkeys, all company claims, with a prototype**

| Dose, once | Animals | Average PCSK9 drop | LDL cholesterol |
|---|---|---|---|
| 3.0 mg/kg | 2 | 90% | not split by dose |
| 1.5 mg/kg | 4 | 84% | not split by dose |
| 0.75 mg/kg | 4 | 64% | over 50% on average for two years |
| None | 2 | | |

[S-1][s1] (extract). Best single figures: PCSK9 down about 90%, LDL cholesterol down 68%. [May release][eas]

- **Only the lowest dose was followed for two years.** The two higher doses were tracked for at least 180 days. [S-1][s1] (extract)
- **Liver.** At 0.75 mg/kg, liver tests matched untreated animals. For all doses the filing says "no prolonged" harm. [S-1][s1] (extract)
- **Second study.** At 0.75 mg/kg LDL cholesterol fell by 40% to 60% over 180 days. That is a wide spread. [Prospectus][p]
- **The company says the drug is 2 to 5 times stronger in human cells and mice with human genes.** That may allow a lower dose. It is not proven in people. [Prospectus][p]
- **The company warns the effect could fade in people**, so repeat doses could be needed. [Prospectus][p]

**What helps:** people born with a broken PCSK9 gene have far fewer heart attacks, so the target is about as well proven as any. The open questions are delivery, safety and how long it lasts.

**What silencing offers over editing:** no cut and no permanent DNA change. If trouble shows up, though, the effect may still last for years. "No DNA change" is not the same as "can be switched back". (inference)

### B2. The human trial

| Item | Detail |
|---|---|
| Registry | [NCT07428473][ct], updated 17 December 2026. Run by Monash University with Scribe |
| Design | Phase 1. Everyone knows they get the drug. No dummy group |
| Parts | One rising dose per group, then larger groups with one or more doses |
| People | Up to 64, aged 18 to 70, raised LDL cholesterol. Inherited high cholesterol is excluded, as are liver disease and recent heart events |
| Start | 30 June 2026. Four sites in Australia and New Zealand |
| Main goal | Safety to one year. LDL cholesterol and PCSK9 are second |
| Main completion | 30 December 2028 |
| First data | First half of 2027: safety and LDL cholesterol from the rising-dose part. [Third quarter][pr] (guidance) |

**How to read the first data (inference)**

| Result | Reading |
|---|---|
| LDL cholesterol down 55% or more, no serious liver signal, flat for 3 months or more | Strong. In line with Lilly at its top dose |
| Down 40% to 55% | Useful, but the pill does as well |
| Down under 40%, or creeping back up | Bad. Silencing would lose its point |
| Severe liver enzyme rise or a serious drip reaction | Bad at any effect size. Healthy-feeling people will not accept it |

Two traps. There is no dummy group, so small groups can mislead. And Lilly's own results were uneven: 45% at 0.6 mg/kg but 33% at 0.7.

### B3. What the FDA would need

| Question | What is known |
|---|---|
| Is LDL cholesterol enough? | The FDA calls it "an accepted surrogate endpoint" for primary high cholesterol. Merck's pill was approved on it in July 2026. [FDA review][fda] |
| Did the pill have to finish an outcome trial first? | No. It is still running: 14,550 people, October 2023 to November 2029. [Registry][eo] |
| Was a heart outcome trial demanded after approval? | The section on required studies that I read lists a trial in children. I did not see an outcome trial there. [FDA review][fda] |
| What did Verve plan? | Phase 3 on LDL cholesterol in inherited disease, then in heart patients, with an outcome trial as "potential". All subject to talks with regulators. [Verve slides][vs] |
| Extra burden for gene treatments | Follow-up of up to 15 years for edited patients. [Prospectus][p] |

**My reading (inference).** Approval on LDL cholesterol looks possible, first for people with inherited disease or heart disease. The FDA may still ask for a larger safety group, since the effect cannot simply be stopped. Broad use would likely need outcome data.

**Time and size of outcome trials, from the registry**

| Drug | People | Time |
|---|---|---|
| Repatha, [FOURIER][fo] | 27,564 | 2013 to 2016 |
| Leqvio, [ORION-4][or4] | 16,124 | about 8 years |
| Merck's pill, [NCT06008756][eo] | 14,550 | 2023 to 2029 |
| AstraZeneca's pill, [NCT07000357][az] | 15,100 | to October 2029 |

**Scribe's likely path (inference):** Phase 2 in 2028 to 2029, Phase 3 in 2030 to 2032, launch about 2033 at best. A partner or buyer is needed well before that.

**Odds for the modeler.** Heart drugs overall pass at 50% (Phase 1), 21% (Phase 2), 55% (Phase 3) and 83% (approval). See `companies/CRSP/data/research.md`. PCSK9 is a proven target, so Phase 2 odds should be higher. I would test 50%, 55%, 65% and 85%, or about 15% in all. (inference)

### B4. The other programs

| Program | Target | Best data | Next step |
|---|---|---|---|
| STX-1200 | Lp(a), by cutting DNA | Over 95% drop at 10 weeks in monkeys, with a stand-in version | Phase 1 in 2027 or 2028 |
| STX-1400 | APOC3, for very high triglycerides, by cutting DNA | Over 75% of liver cells edited in monkeys, stand-in version | Phase 1 in 2027 or 2028 |

One may start as early as 2027 and the other in 2028. [Prospectus][p]

- **STX-1200 has a new problem.** Novartis's pelacarsen cut Lp(a) by 78% in 8,323 people and did not cut heart events. [AHA news][hor] I would give STX-1200 little or no value until another Lp(a) trial works. (inference)
- **STX-1400 faces approved shots.** Olezarsen won FDA approval in very high triglycerides in June 2026. A second drug has an FDA date of 2 May 2027. See `companies/CRSP/data/research.md`.

## C. Guidance and consensus

| Item | Value | Label |
|---|---|---|
| Cash lasts | Into the first half of 2029 | [Company][pr] |
| First human data | First half of 2027 | [Company][pr] |
| IPO money for STX-1150 | $30m to $35m, Phase 1 only | [Prospectus][p] |
| IPO money for STX-1200, STX-1400 | $15m to $20m each | [Prospectus][p] |
| IPO money for tools and partner work | $20m to $25m | [Prospectus][p] |

| $m, consensus | 2026 | 2027 | 2028 |
|---|---|---|---|
| Revenue | 7.2 | 4.0 | 7.0 |
| Net loss | -42.4 | -75.9 | -98.5 |

FMP estimates, two or three analysts, so weak. stockanalysis shows $11.1m and -$51.0m for 2026. [Forecast page][fc]

**Price targets mean little here.** The page shows four strong buys with an average of $57. Leerink, Goldman, Guggenheim and Wells Fargo all helped sell the IPO. Leerink's target was $37 in August. [Forecast page][fc] (secondary)

**Record.** Scribe said the clinic start would come in mid-2026, and it did.

## D. Capital structure

| 30 September 2026 | $m |
|---|---|
| Cash and securities | 174.2 |
| Total assets | 187.9 |
| Deferred revenue (work owed, not cash) | 38.4 |
| All other liabilities, including $5.1m of leases | 24.4 |
| Equity | 125.2 |
| Debt | 0 |

[SEC data][x]

**Shares**

| Item | Shares | Note |
|---|---|---|
| Outstanding, 6 November 2026 | 18,937,519 | [10-Q][q] |
| Options | 3,007,765 | Average strike $12.37. [Note 21][r21] |
| of which at the $15 IPO price | 2,066,997 | Above today's price |
| of which the rest, about | 941,000 | About $6.59 on average (inference) |
| Warrants, preferred, convertible debt | none | [10-Q][q] |
| Every option counted | 21,945,284 | (inference) |
| **Treasury method at $12.86, about** | **19.4m** | **Use this near today's price. Use 21.9m less option money at high prices** (inference) |

Some manager options pay only at set share prices. The CEO has 101,320 more that vest on first proof in people. [Note 21][r21]

**IPO.** Priced on 23 July 2026 at $15. With the banks' extra shares, 9,867,000 were sold, plus 500,000 to Sanofi. Net cash was $140.2m. [Prospectus][p] ; [SEC data][x] Series B holders paid $35.83 a share after the reverse split, 2.8 times today's price. [Note 19][r19]

**Lock-up: 19 January 2027 is right.** The prospectus is dated 23 July 2026 and the lock-up runs 180 days. The 10-Q names 19 January 2027. Leerink and Goldman can release holders early. [10-Q][q] ; [Agreement][ua]

- About 9.1m shares, or 48% of the total, come free. (inference)
- Some sites give 23 January. They count from the closing date.
- A holder filing mentions 28 September 2026. That was the last day to sign the IPO, not the end of the lock-up.
- Rights to register 6.5m shares also wake up then. [Prospectus][p]
- Early holders are mostly at a loss, except founders, Series A holders and staff. That may slow selling. (inference)

**Who owns it**

| Holder | Shares | % |
|---|---|---|
| [Avoro][o1] (its head is a director) | 3,088,888 | 16.3 |
| [Andreessen Horowitz bio funds][o2] | 3,082,725 | 16.3 |
| [RA Capital][o3] | 1,802,178 | 9.5 |
| [Eli Lilly][o4] | 1,388,161 | 7.3 |
| [OrbiMed][o5] (a partner is a director) | 1,348,825 | 7.1 |
| Jennifer Doudna, co-founder and adviser | 603,547 | 3.2 |
| Benjamin Oakes, chief executive | 660,998 | 3.5 |
| [Sanofi][p] | 500,000 | 2.6 |

Percentages use 18.94m shares. Avoro bought 2,333,333 in the IPO and 57,905 more at $18.25 to $22.31. The CEO bought none. No insider sales were found.

**Use of cash.** Operations used $11.3m in the third quarter and $24.1m in nine months. Spending will rise as trials grow. [SEC data][x]

**Trading.** Only about 6.9m shares trade freely, and 24% of those are sold short. Moves will be sharp. [Vendor][st] (secondary)

## E. Deals

### E1. Partners

| Partner | Paid so far | Still possible | Royalty | Left to count as revenue |
|---|---|---|---|---|
| Sanofi, 2023, treatments inside the body, sickle cell first | $40m upfront, about $15m more | Up to $410m development, $825m sales | High single digit to low teens | $28.6m |
| Lilly (Prevail), 2023, nerve and muscle disease | $45m upfront, $10m more | Up to $110m development, $1.1bn sales | Mid single digit to low teens | $9.8m |

[Prospectus][p] ; [10-Q note 15][r15]. Either can leave on notice. Sanofi widened its deal in July 2026 to use silencing on one more target.

- **Give the headline sums little weight.** No program is in people and no payment has a known date. (inference)
- **No partner has STX-1150.** Scribe owns it, as far as I found. That is its main bargaining chip.
- California's stem cell agency granted $25.7m for STX-1200 and STX-1400. It gets a low single-digit royalty. [Note 16][r16]

### E2. What Scribe owes

| To | Payments | Royalty |
|---|---|---|
| University of California | Up to $27.7m development, $3.6m sales, and a cut of partner money | Low to mid single digit |
| Acuitas (the fat particle) | Up to $20m development and $40m sales for each product | Low single digit |

[Prospectus][p]. The Acuitas option agreement ends on 7 November 2027. Check that STX-1150's license is already signed. A model should take off about 5% to 8% of sales. (inference)

### E3. What buyers paid

| Deal | Price | Stage |
|---|---|---|
| Lilly buys Verve, July 2025 | $10.50 a share, about $0.94bn, plus up to $3.00 later. [Release][vd] | Early human data on PCSK9 |
| Lilly buys Beam's rights to the same heart targets, October 2023 | $200m plus $50m of stock, about $300m more possible | See `companies/BEAM/data/research.md` |
| Epicrispr lists through a shell company, December 2026 | $275m before new money. [Release][epi] | Six people treated, muscle disease |

**What a Verve-size sale means here (inference).** Corrected on 26 December 2026. The $936m bought $497m of Verve's own cash, so the drug and tools fetched $439m. Add Scribe's cash of $174m, or $153m after bills: that is about $27 to $32 a share, on 21.9m or 18.9m shares. An earlier figure of $44.50 gave Scribe holders Verve's cash. It needs good human data first.

**Lilly cuts both ways.** It owns 7.3% of Scribe and knows the tools. But it already owns VERVE-102, so it has less need to buy a second one.

## F. Costs, taxes and what is owed

| $m, nine months 2026 | |
|---|---|
| Research and development | 28.4 |
| General and administrative | 10.1 |
| Share-based pay, inside those | 3.4 |
| Outside research | 9.8 |
| Staff | 10.3 |
| Buildings | 4.7 |

[SEC data][x] ; [Note 24][r24]

- Overhead rose to $4.2m in the third quarter, the first as a listed company.
- About 77 staff. [Vendor][st] (secondary)
- Federal tax losses that do not expire were about $49.0m at the end of 2025, and state losses $59.9m. [S-1][s1] (extract). An ownership change in 2018 limits older ones, and the IPO may add another limit.

## G. Patients, prices and doctors

| Group | Size | Source |
|---|---|---|
| Raised cholesterol, US and Europe | Over 200m | [Prospectus][p] (company claim) |
| Inherited high cholesterol, US | About 1.4m | [Verve 10-K][vk] (company claim) |
| US heart patients still above goal after a year | 77% of 322,820 | [Study of 17 health systems][pmc] |
| US heart patients who began a PCSK9 drug within a year | 1.4% of 712,057 | [Same study][pmc] |

**Need is real.** Most people miss their goal, and many stop their pills. The company cites 71% of statin users stopping by day 300. [Prospectus][p] (company claim)

**Prices today, list**

| Drug | How taken | A year |
|---|---|---|
| Merck's Lipfendra (enlicitide) | Pill, daily | $3,780 |
| Novartis's Leqvio (inclisiran) | Two shots a year | $7,175, and $10,763 in year one |
| Amgen's Repatha | Shot at home | About $7,010. Cash price $239 a month |

[Price page][pep] (secondary, checked 2 September 2026). Real prices after rebates are lower.

**How doctors would use it (inference).**
- First: people with inherited disease, or a past heart attack, who fail or refuse other drugs.
- Shots twice a year already solve much of the forgetting problem. A one-time drip must beat that, not just a daily pill.
- Payers dislike large one-time bills when patients change insurers. A price near $20,000 to $40,000 equals about 5 to 10 years of Merck's pill at list.
- A young, healthy person is the best medical case for one dose, and the hardest safety case.

## H. Management

| Person | Role | Record |
|---|---|---|
| Benjamin Oakes | Co-founder, chief executive | Trained in Berkeley gene-editing labs. First company. No approved drug found |
| Svetlana Lucas | Chief operating officer | Deal roles at Tizona, Amgen, Onyx |
| David Parrot | Finance chief since late 2021 | Former health care banker |
| Chitra Sharma | Development | No chief medical officer is listed |
| Jennifer Doudna | Co-founder, adviser | Nobel winner for CRISPR. Also tied to rivals such as Intellia and Mammoth |

[Company site][ab] ; [Prospectus][p]

- **For them:** they met the clinic date, raised money at the top of the range, and signed two large partners.
- **Against them:** it took eight years or so to reach the clinic. They cut about 20% of staff in early 2025 (secondary). The top team has not taken a drug to approval together.
- The board is staggered, which makes a hostile bid harder. Two directors' funds bought heavily in the IPO. The CEO did not.

## I. Industry and rivals

### I1. One-time treatments for LDL cholesterol

| Drug | Route | Stage | LDL cholesterol | Side effects |
|---|---|---|---|---|
| **VERVE-102**, Lilly | PCSK9, permanent letter change | Phase 2, 175 people, main completion August 2028. [Registry][v2] | -44% at 0.45 mg/kg, -51% at 0.8, **-62% at 1.0**. Up to 18 months. [Lilly][v102] | No serious related events in 35 people. Drip reactions in 7. Mild liver enzyme rises in 3. [PACE][pace] |
| VERVE-101 | Same, older particle | Stopped April 2024 | | Severe liver enzyme rise and low platelets in one person |
| **CTX310**, CRISPR | ANGPTL3, cut | Phase 1b | **-53%** at top dose, one year. [CRISPR][ctx] | No serious related events. One death after a low dose, judged unrelated |
| YOLT-101, YolTech | PCSK9, letter change | Early | -52% in 3 people at 24 weeks. [Report][yo] | |
| EDIT-401, Editas | Raises the LDL receptor | About to dose | -90% or more in monkeys, 10 months. [Editas][ed] | Short liver enzyme rises in monkeys |
| **STX-1150**, Scribe | PCSK9, silencing | Phase 1 | -50% or more in monkeys, two years | Not known in people |

VERVE-101 and CTX310 safety notes come from `companies/DTIL/data/research.md` and `companies/CRSP/data/research.md`.

### I2. Other silencing companies

| Company | News | Meaning for Scribe |
|---|---|---|
| Tune | Hepatitis B, one dose up to 0.85 mg/kg. Effects out to 17 months. Mild to moderate drip reactions. Short liver enzyme rises that settled in days. [Tune][tune] | Good. The method works and can last in people |
| nChroma, formed from Chroma Medicine | Stopped dosing after nine people in November 2026. Cut about half its staff. Has a PCSK9 program not yet in people. [Boston Report][nc] | Unclear. One rival is weaker, but no one knows if it was safety |
| Epicrispr (Epic Bio) | Six-month data in six people with a muscle disease. No related serious events. [Release][epi] | Mild plus |

### I3. Pills and shots

| Drug | Result | Next |
|---|---|---|
| Lipfendra, Merck | Approved 16 July 2026. LDL cholesterol -56% against placebo, -59% in inherited disease. Safety like placebo. [FDA review][fda] ; [HCPLive][hcp] | Outcome trial to November 2029 |
| Leqvio, Novartis | $506m in the third quarter, up 63%. [Novartis][nvs] Its outcome trial met the main goal on 23 November 2026. Size not given. [HCPLive][or4] | Full data first half of 2027 |
| Repatha, Amgen | $1.09bn in the third quarter, up 37%, mostly volume. [Amgen][amg] | |
| AstraZeneca's pill | Late trials | Outcome trial to October 2029 |

**Read:** the market is growing fast, which is good. But the easy-to-use options now have proof and scale. By 2033 some may be cheap.

### I4. Patents

- The tool is CasX, not the better-known Cas9. It is licensed only to Scribe by the University of California. The last licensed patents end about 2039. [S-1][s1] (extract)
- Scribe's own CasX patents run to 2041 and 2042. One US patent covers the PCSK9 silencer and ends in June 2043. Many more are pending. [S-1][s1] (extract)
- The long Cas9 fight went to the Broad Institute again in March 2026. [Berkeley][ptab] It is about Cas9, so it should not decide CasX. (inference)
- **The real gap:** other groups hold patents on silencing itself. I found no clear answer on whether Scribe is free to use the method.

## J. Strongest case for and against

**For**

1. The target is proven by human genes, shots and now a pill. Few first-in-human trials start from here.
2. Silencing works in people for at least 17 months in another liver disease.
3. A drug with no DNA change may be easier to accept than a permanent edit, for doctors and the FDA.
4. The price holds about 72% cash. Good data could lead to a partner or a sale, and Verve set a price of about $0.94bn.
5. Specialist funds bought large stakes in the IPO at $15, above today's price.

**Against**

1. It is second or worse. Lilly has more data, more money and about a two-year lead.
2. The gap between "one dose" and "two shots a year" is small. The gap in safety proof is large.
3. The two-year claim rests on four monkeys with a prototype.
4. A nearby rival stopped its trial without saying why.
5. The second program lost much of its logic when pelacarsen failed.
6. Even success needs many hundreds of millions of dollars more. Today's holders may own half or less by launch. (inference)

### If the data are bad (inference)

| Item | Low | High |
|---|---|---|
| Cash at mid-2027, $m | 128 | 140 |
| Less liabilities other than deferred revenue, $m | 24 | 24 |
| Less closing costs, $m | 10 | 8 |
| Per share, if it closed and paid out | **$4.90** | **$5.70** |

Companies seldom close and pay out at once. The stock could trade at $3 to $5 while they spend on the next program. The earlier screen used $2.50 to $3.50. That is harsh but not silly.

## K. Dates ahead

| Date | Event | Weight |
|---|---|---|
| **19 January 2027** | Lock-up ends. [10-Q][q] | High, for the price |
| First quarter 2027 | First safety data on Editas's EDIT-401. [Editas][ed] | Medium |
| 10 March 2027 | FDA date for Intellia's lonvo-z, a gene editor given by drip. See `companies/NTLA` | Medium |
| About March 2027 | First annual report. Look for doses and people treated (inference) | Medium |
| **First half of 2027** | **First human data on STX-1150.** [Third quarter][pr] | **Decides the case** |
| First half of 2027 | Full Leqvio outcome data. [HCPLive][or4] | Medium |
| 2027 | STX-1200 or STX-1400 enters the clinic. [Prospectus][p] | Low |
| 7 November 2027 | Acuitas option agreement ends. [Prospectus][p] | Low |
| August 2028 | Lilly's Phase 2 main completion. [Registry][v2] | High |
| 30 December 2028 | STX-1150 trial main completion. [Registry][ct] | Medium |
| First half of 2029 | Cash runs out, by the company's word. [Third quarter][pr] | High. Expect a stock sale well before |

## L. Unit economics and rough size (inference)

| Input | Value |
|---|---|
| Price of one treatment, my range | $20,000 to $40,000, before rebates |
| People treated a year for $1bn of sales at $30,000 | About 33,000 |
| As a share of 1.4m US people with inherited disease | 2.4% a year |
| Royalties and fees owed | 5% to 8% of sales |

One-time drugs have a catch. Each patient pays once, so sales need new patients every year. A long backlog helps early on.

**What five times the money needs.** $64 a share at 35m shares is $2.25bn. At four times sales that is about $560m of sales, or a sale of the company at more than twice Verve's price. **Ten times** needs $4.5bn. That means STX-1150 as a leading drug, and the tools working in more than one disease.

**For the modeler**

- Treat it as one dated event: first human data, first half of 2027. It fits an `event.json`.
- Shares: 19.4m now. Assume 28m to 40m by launch.
- Net loss: consensus $76m in 2027 and $99m in 2028. I would test $60m in 2027, since it now runs near $40m a year.
- Use one royalty or partner case and one sale case. A solo launch is not realistic.
- Give STX-1200 almost nothing. Give partner deals a small value.
- Odds that the first data are clearly good: I would start at 45% to 50%.

## Is it a frontier company?

Yes, in the plain sense. Turning genes off without cutting them is a new way to treat disease, and it could reach common illness. If it works for cholesterol it could work for many liver targets. But being on the frontier is not the same as owning it. Tune is ahead in people with this method, and Lilly is ahead on this gene.

**My view: model it now, wait for the date to buy.** The price is near sensible, not cheap. You pay about $3.70 a share above cash for a real but unproven idea, and could lose 60% or more on bad data. A price near cash, $8 to $9, would pay for that risk better. The lock-up end on 19 January could offer it. If human data show a drop of 55% or more with a clean liver, paying more later would still be reasonable, because the largest unknown would be gone.

## Checks on the earlier screen

- **Lock-up:** 19 January 2027 is confirmed by the company's own 10-Q. It is no longer one weak source.
- **Value of $282m** counts every option in full. Two-thirds of them have a $15 strike, above the price. The treasury method gives about $249m.
- **Cash of $7.95 a share** uses the same full count. On shares that exist it is $9.20.
- **"Over half for two years in monkeys"** is right, but it is four animals on the lowest dose, with a prototype.
- **50% odds of failure** look fair to me.

[ab]: https://www.scribetx.com/about
[amg]: https://www.sec.gov/Archives/edgar/data/0000318154/000031815426000153/amgn-20260930earningsrelea.htm
[az]: https://clinicaltrials.gov/study/NCT07000357
[ct]: https://clinicaltrials.gov/study/NCT07428473
[ctx]: https://crisprtx.com/about-us/press-releases-and-presentations/crispr-therapeutics-presents-phase-1a-data-for-ctx310-demonstrating-deep-and-durable-angptl3-editing-triglyceride-and-ldl-lowering-at-esc-congress-2026
[eas]: https://www.scribetx.com/newsroom/scribe-therapeutics-presents-late-breaking-preclinical-data-supporting-stx-1150-a-clinical-stage-epigenetic-silencing-therapy-designed-to-achieve-years-of-ldl-c-lowering-after-a-single-dose
[ed]: https://www.sec.gov/Archives/edgar/data/0001650664/000165066426000100/editasmedicinepressrelease.htm
[eo]: https://clinicaltrials.gov/study/NCT06008756
[epi]: https://www.sec.gov/Archives/edgar/data/0002147219/000110465926136116/tm2631628d1_ex99-1.htm
[fc]: https://stockanalysis.com/stocks/sctx/forecast/
[fda]: https://www.accessdata.fda.gov/drugsatfda_docs/nda/2026/220848Orig1s000MultidisciplineR.pdf
[fo]: https://clinicaltrials.gov/study/NCT01764633
[hcp]: https://www.hcplive.com/view/fda-approves-enlicitide-ldl-c-lowering-adults-hypercholesterolemia
[hor]: https://newsroom.heart.org/news/lp-a-horizon-trial-lp-a-fell-by-78-but-cardiovascular-outcomes-unexpectedly-neutral
[nc]: https://thebostonreport.com/2026/11/20/nchroma-bio-layoffs-hepatitis-b-trial/
[ncr]: https://clinicaltrials.gov/study/NCT07200193
[nvs]: https://www.sec.gov/Archives/edgar/data/0001114448/000111444826000014/a261027-99_1.htm
[o1]: https://www.sec.gov/Archives/edgar/data/1853921/000090266426003281/xslSCHEDULE_13D_X02/primary_doc.xml
[o2]: https://www.sec.gov/Archives/edgar/data/1853921/000172572126000009/xslSCHEDULE_13G_X02/primary_doc.xml
[o3]: https://www.sec.gov/Archives/edgar/data/1853921/000134682426000210/xslSCHEDULE_13G_X02/primary_doc.xml
[o4]: https://www.sec.gov/Archives/edgar/data/1853921/000005947826000072/xslSCHEDULE_13D_X02/primary_doc.xml
[o5]: https://www.sec.gov/Archives/edgar/data/1853921/000094787126000732/xslSCHEDULE_13D_X02/primary_doc.xml
[or4]: https://www.hcplive.com/view/inclisiran-reduces-cardiovascular-events-orion-4-outcomes-trial
[p]: https://www.sec.gov/Archives/edgar/data/0001853921/000119312526316503/d21355d424b4.htm
[pace]: https://pace-cme.org/news/interim-phase-1-results-of-verve-102-for-in-vivo-pcsk9-base-editing/2487682/
[pep]: https://peptidenewsdigest.org/pricing/lipfendra-enlicitide-pricing-2026/
[pmc]: https://pmc.ncbi.nlm.nih.gov/articles/PMC13524565/
[pr]: https://www.sec.gov/Archives/edgar/data/1853921/000119312526458486/sctx-ex99_1.htm
[ptab]: https://news.berkeley.edu/2026/03/26/ptab-sides-with-broad-institute-over-university-of-california-on-patent-priority-for-use-of-crispr-in-eukaryotic-cells/
[px]: https://stockanalysis.com/api/symbol/s/sctx/history?range=1Y&period=Daily
[q]: https://www.sec.gov/Archives/edgar/data/1853921/000119312526458503/sctx-20260930.htm
[r15]: https://www.sec.gov/Archives/edgar/data/1853921/000119312526458503/R15.htm
[r16]: https://www.sec.gov/Archives/edgar/data/1853921/000119312526458503/R16.htm
[r19]: https://www.sec.gov/Archives/edgar/data/1853921/000119312526458503/R19.htm
[r21]: https://www.sec.gov/Archives/edgar/data/1853921/000119312526458503/R21.htm
[r24]: https://www.sec.gov/Archives/edgar/data/1853921/000119312526458503/R24.htm
[s1]: https://www.sec.gov/Archives/edgar/data/1853921/000119312526294804/d21355ds1.htm
[saf]: https://stockanalysis.com/stocks/sctx/financials/
[st]: https://stockanalysis.com/stocks/sctx/statistics/
[tune]: https://tunetx.com/tune-therapeutics-presents-positive-phase-1b-2a-proof-of-concept-data-on-tune-401-a-first-in-class-epigenetic-silencer-for-patients-with-hepatitis-b-at-easl-2026/
[ua]: https://www.sec.gov/Archives/edgar/data/1853921/000119312526308330/d21355dex11.htm
[v102]: https://www.biospace.com/press-releases/a-single-dose-of-lillys-pcsk9-base-editor-verve-102-reduced-pcsk9-by-up-to-88-and-ldl-c-by-up-to-62-with-durable-effects-supporting-its-potential-as-a-one-time-treatment-for-hypercholesterolemia
[v2]: https://clinicaltrials.gov/study/NCT07839936
[vd]: https://www.sec.gov/Archives/edgar/data/1840574/000119312525163856/d948476dex99a5b.htm
[vk]: https://www.sec.gov/Archives/edgar/data/1840574/000095017025028376/verv-20241231.htm
[vs]: https://www.vervetx.com/sites/default/files/2024-10/Khera_ESGCT%202024%20FINAL_0.pdf
[x]: https://data.sec.gov/api/xbrl/companyfacts/CIK0001853921.json
[yo]: https://www.insideprecisionmedicine.com/topics/precision-medicine/hefh-base-editor-shows-promise-in-chinese-clinical-trial/
