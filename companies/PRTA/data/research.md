# Prothena (PRTA, Nasdaq): research dossier

As of 2026-12-25. Prices at the 2026-12-24 close. US dollars unless stated.

Labels: reported, guidance, consensus, inference (mine), secondary (press, data vendor or conference summary). "Search extract" means I saw the claim in a search result but did not open the page. Those are weak and are not in `facts.csv`.
Most journal papers were read as abstracts. Long filings and conference pages were read through a page-reading tool, so quotes from them need a check before use.
Statement totals are in `shared/data/raw/facts_PRTA.json`. Model inputs, one per row, are in `processed/facts.csv`. Rows about other companies start with `NOT PRTA` in the note.

**Words used**

- Prasinezumab: antibody for Parkinson's, now Roche's. It binds alpha-synuclein, a protein that clumps in the brain.
- Coramitug (old name PRX004): antibody for heart amyloid (ATTR-CM), sold to Novo Nordisk. A **depleter**: it is meant to clear deposits. Today's drugs only slow new ones.
- Moponetug (BMS-986446, old name PRX005): Bristol's antibody for Alzheimer's. It binds tau, near its MTBR region.
- MDS-UPDRS Part III: a doctor's score of movement. Higher is worse. "OFF" means scored without the daily pills working.
- Hazard ratio (HR): risk of an event against placebo. 0.80 means 20% less. **p-value**: under 0.05 is the usual bar. **Nominal**: not protected against lucky subgroups, so weaker.
- NT-proBNP: blood marker of heart strain. 6MWT: metres walked in six minutes. CDR-SB: dementia score.
- Stabilizer: tafamidis or acoramidis. Silencer: a drug that cuts production of the TTR protein.

## Ten facts that matter most for valuation

1. **The price is mostly cash.** Market value is about $385m. Cash is $271m with no debt. Guided year-end cash is about $259m, or $5.04 a share. So the market pays about $113m to $126m for everything else (inference). [Q3 release][q3r] ; [Prices][stk]
2. **Prothena has no royalty on coramitug.** What is left from Novo is "up to $1.08 billion" of **sales** milestones. No payment for approval is described, and the sales levels are secret. [10-Q][q]
3. **Bristol money is weaker than it looks.** The $80m cited in our screen was for PRX019. Bristol dropped that drug on 28 October 2026, and up to $617.5m of possible payments went with it. [8-K][bms8k]
4. **Good tau data in the first half of 2027 pays nothing by itself.** The $562.5m left on the tau drug is $187.5m for regulatory steps and $375m for sales. I found no stated Phase 3 start payment. [10-Q][q]
5. **I found no partner payment tied to an event in 2027 or 2028.** No Roche payment was reported when Phase 3 began. Its next payments are for later development, regulatory and first-sale steps. [10-Q][q] ; [Deck][deck]
6. **Prasinezumab missed its main goal twice, but the second miss was close.** PADOVA: HR 0.84, p=0.0657. In people on levodopa (74% of the trial, a group named in advance) it was 0.79, nominal p=0.043. The final trial takes only such people. [ADPD slides][adn]
7. **Roche is louder than its own analysts.** Roche shows peak sales above CHF 3bn "unadjusted", still on 22 October 2026. The broker average in Roche's own deck is CHF 0.2bn for 2030. [Roche Q3][ro3] ; [Consensus deck][rocon]
8. **The two big answers come in mid-2029.** Registry dates are 30 June 2029 (Parkinson's) and 29 June 2029 (heart). [PARAISO][par] ; [CLEOPATTRA][cleo]
9. **A direct price exists for this kind of claim.** In July 2026 Royalty Pharma agreed to pay $250m fixed, plus up to $175m, for a 3% to 4% royalty on a rival heart antibody. AstraZeneca's sales target for it is $3bn to $5bn. [Royalty Pharma][rpclir]
10. **Irish tax losses are about $1.4bn and do not expire.** They could shelter royalties taxed at 12.5%. But $237.5m of the cash sits in the US and would face withholding tax if moved. [Tax note][tax] ; [10-Q][q]

## MISSING

| Item | What was tried |
|---|---|
| Sales levels that trigger Novo's $1.08bn, and any approval payment | 10-K, 10-Q note, May 2026 deck, 2021 and 2026 releases. Only the total is given |
| Exact Roche royalty bands and sales steps | Filings say "high single-digit to high double-digit royalties in the teens" only |
| How the Roche $290m splits by trigger | Filings and deck. Only one $5m clinical piece outside Parkinson's is named |
| Royalty end dates | "Product by product, country by country" for Roche. No years |
| Patent end dates by drug | 10-K gives 2026 to 2042 for all issued patents, about 59 families, about 11 for prasinezumab |
| Plan for capital after the buyback ends on 31 December 2026 | Q3 release, 10-Q, two December conference summaries: silent |
| Withholding tax cost in dollars if US cash is moved | 10-K says it is "not practicable" to work out. Dividend withholding rate is 25% |
| Loss-use limit after a change of owner (section 382) | Tax note warns of it. No study or number given |
| Guidance for 2027 | Not given. Piper talk: no 2027 spending figure (secondary) |
| Tau PET result that Bristol would call a success | Evercore summary: success is "Bristol moving that molecule forward" (secondary) |
| Bristol's own words on the tau drug in Q3 2026 | Q3 call and release search: nothing found |
| Roche Pharma Day 2026 deck (28 September) | Server refused (403). October 2026 deck used instead |
| Novo's own peak sales figure for coramitug | Two September 2026 decks: "blockbuster" and "multi-blockbuster" only |
| Eplontersen rate ratio by stabilizer use | ESC release, NEJM abstract, HCPLive: words only |
| Posdinemab effect sizes | Alzforum gives them only in a chart. The J&J page asks for a role check, so I left it |
| Broker odds of success for prasinezumab | Two searches, none found |
| Proof of what holders of PDL BioPharma got in the end | 10-K 2020 gives net assets only |
| Reasons in BofA's $8 target | Only the rating and target seen |
| Q4 2025 call transcript | Page cut off behind a sign-up |

**Search extracts only, so weak:** Xoma paying below the last price for HilleVax and Lava in 2025; Royalty Pharma paying $75m upfront for obexelimab; Vyndaqel 2025 sales of about $6.4bn; Theravance's $100m Trelegy payment.

**Sites that refused:** Fierce, Pfizer annual review, Arrowhead, Zymeworks, Roche Pharma Day 2026 file. I did not try to get round them.

## A. Segments

One segment. No product sales. All revenue comes from partners and is lumpy. [XBRL][xb]

| $m | 2021 | 2022 | 2023 | 2024 | 2025 | 9M26 |
|---|---|---|---|---|---|---|
| Revenue | 200.6 | 53.9 | 91.4 | 135.2 | 9.7 | 52.7 |
| R&D | 82.3 | 135.6 | 220.6 | 222.5 | 134.9 | 29.9 |
| G&A | 46.3 | 49.9 | 61.8 | 67.2 | 59.4 | 34.2 |
| Operating result | 72.0 | -131.6 | -191.0 | -154.6 | -214.6 | -9.9 |
| Net result | 67.0 | -117.0 | -147.0 | -122.3 | -244.1 | -2.4 |
| Operating cash flow | 92.6 | -108.8 | -133.9 | -150.1 | -163.6 | -8.1 |
| Share-based pay | 24.7 | 31.3 | 40.9 | 46.0 | 37.6 | 21.2 |

| $m | 4Q24 | 1Q25 | 2Q25 | 3Q25 | 4Q25 | 1Q26 | 2Q26 | 3Q26 |
|---|---|---|---|---|---|---|---|---|
| Revenue | 2.1 | 2.8 | 4.4 | 2.4 | 0.0 | 51.1 | 1.0 | 0.6 |
| R&D | 50.2 | 50.8 | 40.5 | 28.9 | 14.6 | 12.6 | 8.8 | 8.4 |
| G&A | 16.8 | 17.6 | 15.9 | 13.2 | 12.6 | 12.7 | 10.9 | 10.6 |
| Operating result | -64.9 | -65.6 | -84.6 | -40.2 | -24.2 | 30.0 | -21.1 | -18.8 |
| Net result | -58.0 | -60.2 | -125.8 | -36.5 | -21.6 | 32.7 | -18.6 | -16.5 |
| Operating cash flow | -47.8 | -53.4 | -46.3 | -40.6 | -23.3 | 28.9 | -25.1 | -12.0 |
| Cash at end | 471.4 | 417.9 | 371.4 | 330.8 | 307.5 | 329.5 | 288.2 | 271.4 |

Q4, and some cash flow quarters, are my subtraction. 1Q26 includes $50m from Novo. 2Q25 includes a $32.6m restructuring charge and a $44.8m tax charge.

## B. Drivers

### B1. Prasinezumab (Roche, Parkinson's)

**Terms.** Licensed December 2013. [10-Q][q] ; [10-K][k] ; [Deck][deck]

| Item | Amount | State |
|---|---|---|
| Upfront | $30m | Paid 2014 |
| Milestones earned | $105m: $15m May 2014, $30m June 2017, $60m May 2021 | Paid |
| Left: development, regulatory, first sale | up to $290m, incl. $5m outside Parkinson's | Open |
| Left: US sales steps | up to $155m | Open |
| Left: sales steps outside the US | up to $175m | Open |
| Royalty | Tiered, high single digits to high teens, all countries, can be adjusted | Open |
| US profit share | Given up in May 2021 for US milestones and royalty | Gone |
| US co-promotion | Option still held | Open |

- Total was up to $755m. $135m is in, $620m is left.
- Roche pays all costs since May 2021. Before that Prothena paid 30% in the US.
- Roche can leave at will: 90 days' notice, or 180 days after first sale.
- The earned steps were first doses in Phase 2 and 2b. The Phase 3 start in late 2025 brought no reported payment.

**PASADENA**, Phase 2, 316 people, early Parkinson's, 52 weeks. [NEJM 2022][pas] ; pooled figures [10-K][k]

| Measure | Placebo | 1,500 mg | 4,500 mg |
|---|---|---|---|
| Main goal: total score rise | 9.4 | 7.4 | 8.8 |
| Difference (80% range) | | -2.0 (-4.2 to 0.2), p=0.24 | -0.6 (-2.8 to 1.6), p=0.72 |

- **Main goal missed.** No difference on brain dopamine scans. Infusion reactions: 19% and 34%.
- Motor score, both doses together, central raters: 35% less decline, -1.88 points, p=0.09. By site raters: 25%, p=0.18.

**PADOVA**, Phase 2b, 586 people, at least 76 weeks, on top of daily pills. [ADPD 2026][adn] ; [ADPD 2025][ad25] ; [Lancet 2026][lan] ; [Roche][ro24]

| Measure | Result |
|---|---|
| **Main goal: time to a 5-point motor worsening** | HR 0.84 (0.69 to 1.01), p=0.0657. **Missed** |
| Median time | 61.1 against 49.7 weeks: 11.4 weeks later |
| Same, adjusted for start differences | HR 0.81 (0.67 to 0.98), nominal p=0.033 |
| On levodopa (435 people, planned subgroup) | HR 0.79 (0.63 to 0.99), nominal p=0.043; 64.4 against 48.6 weeks |
| On an MAO-B pill (151 people) | HR 0.96 (0.67 to 1.39): almost nothing |
| **Motor score at week 76** | -0.39 points, p=0.60. Slide title: "no effect on motor progression at 76 weeks" |
| Motor score at week 104, 326 people (56%) | -2.18 points, about 35% less decline, nominal p=0.012 |
| Same, levodopa users | about 40% less decline, nominal p=0.018 |
| Loss of daily function | nominal p=0.091 |
| Serious side effects | 12% in both arms. Deaths: 1 on drug, 2 on placebo |

**The subgroup story turned round.** In PASADENA the drug looked better in faster decliners, such as MAO-B users. In PADOVA those users showed almost nothing and levodopa users did best. [Nature Medicine][nm1] ; [ADPD 2026][adn]

**Open-label data** (no placebo arm). After five years, against an outside group: motor score 41% less decline OFF (-4.75 points), daily function 30% less (-1.59 points). The authors list the limits of this method. [Poster][adg] ; four-year paper [Nature Medicine][nm2]

**A skeptic's count.** An outside Bayesian study of PASADENA put the chance of a real effect below 50% in every subgroup. [Movement Disorders][bay]

**PARAISO**, final trial. [Registry][par]

| Item | Detail |
|---|---|
| Size and design | 900 people, half on placebo, blinded |
| Who | Age 50 to 85, early stage, on stable levodopa only |
| Main goal | Time to confirmed motor worsening, over at least 104 weeks |
| Dates | Started 24 Nov 2025. Recruiting. Main data 30 June 2029. End 30 June 2031 |

- The design fixes two PADOVA problems: it runs longer and takes only levodopa users (inference). It is one trial.
- A second, small Phase 2 (120 people with a GBA1 gene fault) began 28 October 2026. Main data December 2030. [Registry][pre]

**Roche's words.**
- June 2025: "We are encouraged by the efficacy signals observed across the two phase II trials". [Roche][ro25]
- Peak sales above CHF 3bn, "unadjusted" for risk: September 2025, January 2026 and 22 October 2026. Filing: "2029 and beyond". [Pharma Day 2025][ropd] ; [January 2026][ro1] ; [Q3 2026][ro3]
- Prothena quotes the same as above $3.5bn. (search extract)
- Broker averages in Roche decks: CHF 0.3bn for 2029 (September 2025), then CHF 0.2bn for 2030 (April 2026). The deck lists only drugs that more than half of brokers model. [Consensus deck][rocon]

### B2. Coramitug (Novo Nordisk, heart amyloid)

**2021 sale terms.** Novo bought the unit that owned the drug on 8 July 2021, for up to $1.23bn. [10-Q][q] ; [10-K][k]

| Step | Amount | State |
|---|---|---|
| Upfront | $60m | Paid 2021 |
| Phase 2 step | $40m | Paid, November 2022 |
| Phase 3 enrollment step | $50m | Earned Q1 2026 |
| Sales milestones | up to $1.08bn | Open. Levels not disclosed |

Payments are lower if first reached in another disease. Novo can deduct indemnity claims. **There is no royalty.**

**Phase 2**, 104 people dosed, 52 weeks, 84% on tafamidis. [Circulation 2025][circ]

| Measure | 10 mg/kg | 60 mg/kg |
|---|---|---|
| Goal 1: NT-proBNP against placebo | -28%, p=0.10 | **-48%, p=0.0017** |
| Goal 2: walk test against placebo | -0.3 m | +13.5 m (-29.6 to 56.5). **Missed** |
| Deaths (2 on placebo) | 2 | 0 |

- No effect on quality of life, troponin, or the heart scan measure of amyloid. That scan covered only 24 people.
- Against their own start, people on 60 mg/kg fell only 15%. The placebo group rose 63%. So much of the gap is placebo getting worse. [Novo CMD][nocv]

**CLEOPATTRA**, Phase 3. 1,280 people, half on placebo, on top of normal care. Main goal: heart deaths plus repeat heart events, up to about four years. Started 2 October 2025, recruiting. Main data 29 June 2029. [Registry][cleo] Novo expects results in 2029 and launch "by the turn of this decade", and calls it a "blockbuster opportunity". [Novo CMD][nocv]

**Rivals.** Sales are for all uses of each drug unless noted.

| Drug | Type | State | Date |
|---|---|---|---|
| Tafamidis (Pfizer) | Stabilizer, pill | Q3 2026 sales up $193m, 12% [Pfizer][pfe] | US patent deals to 1 June 2031 [Pfizer][pfp] |
| Acoramidis (BridgeBio) | Stabilizer, pill | US sales $253m in Q3 2026, against about $108m [BridgeBio][bbio] | On sale |
| Vutrisiran (Alnylam) | Silencer, shot | $1,130m in Q3 2026, up 65%. TTR guide $4.2bn to $4.5bn [Alnylam][alny] | On sale |
| **Cliramitug, ALXN2220** (AstraZeneca) | **Depleter** | 1,181 enrolled, closed to entry [Registry][dep] | Registry 6 Dec 2027. Results guided for 2028 [Royalty Pharma][rpclir] |
| Cliramitug plus eplontersen | Depleter plus silencer | 326 people [Registry][attr] | 6 Feb 2029 |
| Eplontersen | Silencer, shot | **Missed** August 2026 [NEJM][epl] | |
| Nex-z (Intellia) | One-time gene edit | 1,200 planned. Hold lifted 2 March 2026 after a death [Registry][mag] ; [Release][nexz] | December 2027 |
| Nucresiran (Alnylam) | Silencer, two shots a year | About 2,250 planned [Alnylam][alny] | Launch hoped by 2030 |

- **Cliramitug is about 18 months ahead** on registry dates. A win helps belief in coramitug but takes the first place.
- **Eplontersen is a warning.** Rate ratio 0.89 (0.73 to 1.09), p=0.28, 1,432 people. The 57% already on a stabilizer had no added gain. [ESC][esc] CLEOPATTRA also tests on top of normal care.
- The other side: vutrisiran did show steady benefit with or without tafamidis. [Alnylam][alny]

### B3. Moponetug, BMS-986446 (Bristol, tau for Alzheimer's)

| Item | Amount | State |
|---|---|---|
| 2018 deal, all targets | $100m upfront, $50m shares | Paid. Bristol held about 2.2% in March 2026 |
| Tau rights | $80m in 2021, $55m in 2023 | Paid |
| Regulatory steps | up to $187.5m | Open |
| Sales steps | up to $375m | Open |
| Royalty | Tiered, high single digits to high teens | Open |

[10-Q][q] ; [Proxy][prx] for the holding.

**TargetTau-1.** Phase 2, 310 people with early Alzheimer's, two doses against placebo, main goal tau brain scan at week 76. Clinical scores are secondary. Entry closed. **Registry main data date: 17 December 2026.** Company says results in the first half of 2027. Fast Track since October 2025. [Registry][tt1] ; [Q3 release][q3r]

**PRX019.** Bristol paid $80m in June 2024. On 28 October 2026 it said it would not go on. The license ends 28 January 2027. Prothena says the drug met its Phase 1 targets and may be offered to others. [8-K][bms8k] ; [Evercore][evc] (secondary)

**TDP-43.** Bristol let its option lapse in May 2024. The rights are back with Prothena. [10-K][k]

### B4. The company's own work

| Programme | What happened |
|---|---|
| Birtamimab, AL amyloidosis | AFFIRM-AL failed 23 May 2025: HR 0.915, p=0.77, about 208 people. Dropped. [Release][aff] It was launched on a post hoc subgroup of an earlier failed Phase 3 [Blood][vit] |
| PRX012, Alzheimer's | Cleared amyloid but brain swelling hit 38% at 200 mg and 42% at 400 mg. Stopped August 2025 [Release][p12] |
| PRX012-TfR | New version meant to cause less swelling. In the clinic from 2028 at the earliest, data about 2030 [Piper][pip] ; [Evercore][evc] (secondary) |
| TDP-43 (CYTOPE), ALS | Preclinical [Q3 release][q3r] |

Staff: 67 at year-end 2025, after a 63% cut in June 2025. Another 17 were due to go in 2026. [10-K][k] ; [8-K][cut]

| R&D by programme, $m | 9M25 | 9M26 | Q3 26 |
|---|---|---|---|
| Birtamimab | 52.5 | 0.0 | 0.1 |
| PRX012 | 47.8 | 8.7 | 1.1 |
| PRX019 | 6.1 | 3.7 | 0.4 |
| Other | 13.8 | 17.4 | 6.9 |

[10-Q][q]

### B5. What partners' money could arrive, by date and trigger

| When | Who | Trigger | Amount |
|---|---|---|---|
| 2027 to 2028 | None found | No stated trigger falls here | $0 (inference) |
| Any time | New partner | Deal for PRX012, PRX019 or CYTOPE | Unknown |
| 2029 to 2031 | Roche | Filing, approval, first sale | Within up to $290m. Split unknown |
| 2030 on | Roche | Royalty, plus sales steps | High single digits to high teens; up to $330m |
| 2030 on | Novo | Sales levels | Up to $1.08bn. Levels unknown |
| After a Phase 3 not yet begun, likely 2030s (inference) | Bristol | Regulatory, then sales | Up to $187.5m, then $375m, plus royalty |

The company adds these to "over $2.25 billion". That is $620m + $1,080m + $562.5m. [Q3 release][q3r] ; sum is mine.
**About 79% of it ($1,785m of $2,262.5m) is for sales steps** (inference).

### B6. Records, with the rule stated and losers in

**Alpha-synuclein antibodies.** Rule: every randomized trial against placebo that measured how patients did and has reported. **0 of 5 met the main goal.**

| Trial | People | Result |
|---|---|---|
| Cinpanemab, SPARK, Parkinson's | 357 | Missed. -0.3 to +0.5 points. Stopped [NEJM][cin] |
| Prasinezumab, PASADENA | 316 | Missed [NEJM][pas] |
| Prasinezumab, PADOVA | 586 | Missed, p=0.0657 [Lancet][lan] |
| Amlenetug, AMULET, MSA | 61 | Missed. 19% slower (-13% to 44%). Now in Phase 3 [Lancet Neurology][amu] |
| TAK-341, MSA | 158 | Missed. 5.1 against 5.2 points, p=0.96 [Movement Disorders][tak] |

MSA is a faster cousin of Parkinson's. Prasinezumab has the best result of the five.

**Tau antibodies in Alzheimer's.** Rule: every Phase 2 with a placebo arm that I could find reported. **0 of 7 slowed the clinical score they were built on.**

| Drug | People | Result |
|---|---|---|
| Gosuranemab, TANGO | 654 | CDR-SB -0.01 at high dose, p=0.98. Main goal was safety [Nature Aging][gos] |
| Tilavonemab | 453 | -0.07 to +0.16, not significant [Brain][til] |
| Zagotenemab | 360 | Ratio 1.05 to 1.10, wrong side. No scan effect [Neurology][zag] |
| Semorinemab, Tauriel | 422 | No slowing [JAMA Neurology][sem1] |
| Semorinemab, Lauriet | 272 | Won one of two goals (memory), lost the other (function) [Neurology][sem2] |
| Bepranemab | 466 | **CDR-SB missed: +0.34 (p=0.12) and +0.04.** But tau scans 33% to 58% better, and a memory score favored it [Lancet Neurology][bep] ; [Abstract][bepp] |
| Posdinemab | 523 | No slowing on any score. Dropped November 2025 [Alzforum][pos] |

Bepranemab matters most here. **It moved the tau scan, which is Bristol's main goal, and still did not move CDR-SB.** Moponetug binds a different spot. Eisai's etalanetug is the closest rival, with Phase 2 data also due in the first half of 2027. [Alzforum][eta]

**Amyloid antibodies in Alzheimer's.** Rule: each antibody with finished Phase 3 trials. **2 of 7 won cleanly, 1 split, 4 lost.**
Won: lecanemab [NEJM][lec], donanemab [JAMA][don]. Split: aducanumab, one trial each way [JPAD][adu]. Lost: gantenerumab [NEJM][gan], solanezumab [NEJM][sol], crenezumab [JAMA Neurology][cre], bapineuzumab [NEJM][bap]. So a field can lose for years and then win.

**Phase 3 trials that followed a missed Phase 2 goal.** Rule, from a published study: Phase 3 brain-disease trials, 113 of them, ending 2011 to 2021. [Published review][ovr]

| Group | Met main goal |
|---|---|
| Phase 2 was positive | 34 of 60 (57%) |
| **Phase 2 missed, went on anyway** | **4 of 17 (24%)** |
| Phase 2 skipped, or did not test benefit | 11 of 31 (35%) |

The authors warn that the gap vanishes once diseases where nearly all trials win or lose are taken out. Closest cases I opened: lecanemab missed its 12-month goal, then **won** [Phase 2][lec2]. Crenezumab missed, then **lost** [Phase 2][cre2]. Birtamimab lost, was tried again, and **lost** [Blood][vit].

**Heart amyloid (ATTR-CM), Phase 3.** Rule: every placebo trial with a reported main goal. **4 of 5 won.**

| Drug | Year | Result |
|---|---|---|
| Tafamidis | 2018 | Won. Deaths 29.5% against 42.9% [NEJM][taf] |
| Acoramidis | 2024 | Won. Win ratio 1.8 [NEJM][aco] |
| Vutrisiran | 2024 | Won. Death HR 0.65 [NEJM][vut] |
| Patisiran | 2023 | Won on the walk test, 14.7 m. No gain in deaths or events [NEJM][pat] |
| Eplontersen | 2026 | Missed. 0.89, p=0.28 [NEJM][epl] |

**No depleter is in that list.** In the related AL amyloidosis, antibodies that clear heart deposits are **0 for 3 programmes**: birtamimab VITAL, birtamimab AFFIRM-AL, and anselamimab (win ratio 1.11, p=0.33). [Blood][vit] ; [Release][aff] ; [OncLive][ans] (secondary). AL is a different disease with a different cause of harm.

**What buyers paid for royalties on drugs in final trials.** Rule: deals by one buyer, Royalty Pharma, where I could open the amounts. Not a full list.

| Drug | Deal | Outcome |
|---|---|---|
| Cliramitug, heart amyloid | July 2026. $125m now, $125m in Q1 2027, up to $175m more, for 3% to 4% | Open. Results 2028 [Release][rpclir] |
| Olpasiran, heart | November 2022. $250m, up to $160m more, royalty up to low double digits | Open [Release][rpolp] |
| Aficamten, heart | Funding from 2022 and 2024. 4.5% up to $5bn, then 1% | Approved 19 December 2025 [8-K][rpafi] |
| Pelacarsen, heart | January 2023. $150m of a $500m package, for 25% of Ionis's royalty | **Failed** September 2026. Buyer protected by the other half [Investing.com][rppel] (secondary) |
| Gantenerumab, Alzheimer's | Bought 2021 | **Failed.** $273.6m written off [10-K][rpk] |
| Otilimab, arthritis | Bought 2021 | **Failed.** $160.1m written off [10-K][rpk] |

One of four with an answer won. Fixed money for cliramitug works out near $71m per royalty point (inference: $250m over 3.5 points). Prothena's prasinezumab claim could average far more points. But it has two missed trials behind it, so the odds a buyer would use are lower.

**What holders of royalty shells got.** Hand-picked, so a guide only.

| Company | What happened |
|---|---|
| XOMA Royalty | Bought by Ligand for $39 cash in 2026, about $739m, 14% above its 30-day average [Yahoo][xoma] (secondary) |
| Theravance Biopharma | After a failed trial and a board review, sold for $17.00 cash in 2026, 22% above the price on trial-result day [8-K][tbph]. Closed 23 September 2026 [Release][tbph2] |
| PDL BioPharma | Wound up from 2020. Net assets of $386.9m at the end of 2020, after giving holders shares in two firms [10-K][pdl] |
| Generation Bio (cash shell) | Sold to Xoma for about $4.29, about 20% **below** its last price, plus a contingent right [BioPharma Dive][gen] (secondary) |

The better endings came when the board chose to sell. Prothena has not said it is for sale.

## C. Guidance, record, consensus

| 2026 guidance | Feb 2026 | May 2026 | Aug 2026 | Nov 2026 |
|---|---|---|---|---|
| Cash used, operating and investing | $50m to $55m | $18m to $23m | | $18m to $23m |
| Year-end cash, midpoint | $255m | $273m | $259m | $259m |
| Net loss | $67m to $72m | | | $25m to $30m |

[Q1 release][q1r] ; [Q2 release][q2r] ; [Q3 release][q3r] ; [Buyback release][bb]
The May cut was the $50m from Novo, not lower spending. The August change was buybacks. The net loss includes about $26m of share-based pay. Year-end cash leaves out further buybacks.

- Without Novo's $50m, 2026 cash use would be about $68m to $73m, including severance and contract exits (inference).
- Q3 cash use was $12.0m. That is about $48m a year (inference).
- Runway: "beyond 2030". [Piper][pip] (secondary)

**Consensus.** Seven analysts. Average target $21.40, rating Buy. Targets: Piper $36, HC Wainwright $30, Citizens JMP $20, RBC Hold $13, **BofA Sell $8** (6 November 2026). [Forecast page][fc] (secondary)

| | 2026 | 2027 | 2028 | 2029 | 2030 |
|---|---|---|---|---|---|
| Revenue, $m | 64.7 | 24.5 | 101.1 | 149.4 | 236.3 |
| EPS | see below | -1.02 | -0.25 | -0.48 | 1.64 |
| Analysts, revenue | 5 | 5 | 5 | 2 | 2 |

FMP, secondary, `raw/fmp_estimates.json`. The two vendors disagree on 2026 EPS (0.66 and -0.18). **The 2028 revenue of $101m has no partner trigger I can find.** It may be stale or assume a new deal. 2029 and 2030 rest on two analysts, so they are weak.

**Record.** Two Phase 3 failures with one drug, one dropped Alzheimer's drug, one partner exit. The 2026 cash-use guide was cut once, after Novo paid.

## D. Capital structure

| Item | Number | Date |
|---|---|---|
| Ordinary shares | 51,349,796 | 29 Oct 2026 |
| Options | 10,907,212, average strike $20.98, 5.5 years left; 7,552,265 can be used | 30 Sep 2026 |
| Unvested share units | 944,047 | 30 Sep 2026 |
| Shares free for new awards | 16,780,773 | 31 Dec 2025 |
| Cash | $271.4m, plus $0.9m restricted | 30 Sep 2026 |
| Debt | None. Leases $6.3m | 30 Sep 2026 |

[10-Q][q] ; [10-K][k]. Most options are far above the price, so they add little at $7.49. The 2026 grants at about $9.36 are not far off.

**Buyback.** $100m approved, ends 31 December 2026. Bought 2.75m shares for $26.6m, about $9.69 each. So 27% was used, above today's price. [10-Q][q]
**Room to pay out.** Holders voted 37.8m to 0.05m in November 2025 to turn up to about $480m of share premium into reserves that can be paid out. [Vote][egm] ; [Proxy][egmp]
**The catch.** $237.5m of the cash is held in the US and treated as staying there. Moving it to Ireland would trigger withholding tax. [10-Q][q]

## E. Deals in the last 24 months

| Date | Deal |
|---|---|
| Oct 2026 | Bristol ends PRX019. No cost to Prothena stated [8-K][bms8k] |
| Q1 2026 | $50m earned from Novo [Release][n50] |
| Jun 2025 | Roche moves prasinezumab to Phase 3. No payment reported [Roche][ro25] |

Nothing bought or sold. No shares issued for deals.

## F. Costs, tax, capex

- **Restructuring:** $32.6m expected in all, $28.7m booked. Only $0.6m still owed. [10-Q][q]
- **Commitments:** $8.7m, of which leases $6.6m. The Brisbane sublease runs to 30 September 2028. [10-Q][q]
- **Capex:** near zero.

| Tax losses, end of 2025 | Amount | Expiry |
|---|---|---|
| **Irish trading losses** | **about $1.4bn** | None |
| Irish other losses | $25.7m | None |
| US federal | $14.1m | None, 80% of income a year |
| US state | $211.0m | From 2032 |
| US research credit | $19.8m | From 2042 |
| California research credit | $22.0m | None |

[Tax note][tax]. Irish trading rate is 12.5%. All tax assets are written down to zero: $266.6m. [Detail][dta] Whether royalties count as the same trade is for a tax adviser. A buyer may lose part of the losses.

## G. Concentration

Three partners make up all revenue. In 2026 nearly all of it was one Novo payment.

## H. Management, holders, insiders

**People.** Gene Kinney is chief executive, Tran Nguyen is finance and strategy chief, Daniel Welch chairs. The board is down to seven after two exits. Directors are elected in classes, which slows an activist. [Proxy][prx]
The development chief, Chad Swanson, left on 9 October 2026 to lead a partnered programme at a partner. [8-K][swan]

**Pay.** The chief executive got $5.90m for 2025. **Bonuses were paid at 100% of target in the year the lead drug failed.** [Proxy][prx]

**Holders are restless, but quiet.** In May 2026, 34% of votes cast went against director Shane Cooke and 27% against Dennis Selkoe. [8-K][agm] (shares are my sum)

| Holder | Shares | Share | Source |
|---|---|---|---|
| Fidelity | 7,199,218 | 13.8% | [13G][fid] |
| William Scully | 6,404,846 | 12.5% | [13G/A][scu] |
| Todd Fennell, as trustee | 5,248,846 | 10.2% | [13G][fen] |
| Rubric Capital | 5,000,000 | 9.3% | [13G][rub] |
| BlackRock | 3,587,480 | 6.9% | [13G][blk] |

Do not add Scully and Fennell. The Fennell shares are in trusts that seem tied to Scully (inference). All five file as passive. Dates run from 31 March to 13 November 2026. **I found no activist.** EcoR1, once a large holder, sold out in May 2025 near $4.65 to $7.27. [13D/A][eco]

**Buying and selling, May to December 2026.** Scully bought 1,861,000 shares on the market at an average of $8.51, about $15.8m, most recently 131,000 at $7.84 on 16 December. The list shows no open-market buying by an executive or director. In July the company paid cash for most of the executives' vested share units at $8.56. FMP, secondary, `raw/fmp_insider_trades.json` ; [last Form 4][f4]. FMP lists Scully as a 10% owner. A machine reading of his form said "director", but no filing names him to the board.

## I. Industry

- **Parkinson's:** 1.1 million Americans, nearly 90,000 new cases a year, over 10 million worldwide. [Parkinson's Foundation][pf] Daily pills treat symptoms. No drug is approved to slow it. [Review][asr]
- **ATTR-CM:** up to 150,000 in the US, about 14,000 treated. Broker sales forecasts for the market: DKK 50bn in 2025, 107bn in 2030, 136bn in 2035. [Novo CMD][nocv] The market passed $7bn in 2025, up over 40%. [Royalty Pharma][rpclir]
- **Heart amyloid will be crowded by 2030, and cheaper soon after** (inference). Generic tafamidis can enter the US from June 2031. [Pfizer][pfp]
- **Alzheimer's:** two amyloid antibodies are proven. Roche's trontinemab Phase 3 is due in 2028. [Piper][pip] (secondary)

## J. Strongest bull and bear case

**Bull**
1. **You pay about $2.20 a share for three drugs that partners fund.** Roche and Novo are spending on 2,180 patients between them. Prothena pays nothing for either trial.
2. **PADOVA was a near miss, and the fix is sensible.** The effect grew with time, and it was seen in the group that makes up 74% of patients. PARAISO runs at least 104 weeks in exactly that group. Lecanemab followed this path and won.
3. **Roche saw all the data and chose to spend.** It still shows peak sales above CHF 3bn.
4. **The market for such claims is open.** $250m fixed for 3% to 4% of a drug in Phase 3. A sale of part of the Roche royalty could return a large part of today's market value (inference).
5. **Read-across comes early.** Two rivals report in 2028: cliramitug for coramitug, and amlenetug (MASCOT, registry 17 February 2028) for prasinezumab. A win in either could lift the shares a year before Prothena's own answers.
6. **The floor is real.** Cash lasts beyond 2030, there is no debt, and holders have already cleared payouts of up to about $480m.
7. **One holder with 12.5% keeps buying.**
8. **Royalties could be nearly tax-free for years.**

**Bear**
1. **The record is poor.** Alpha-synuclein antibodies are 0 for 5. Tau antibodies are 0 for 7. Trials that went on after a missed Phase 2 win 24% of the time.
2. **The levodopa story may be luck.** The group was planned, but the favored group switched between the two trials. Its p-value is not corrected. At week 76 there was no effect at all. The week 104 result covers 56% of patients.
3. **Nothing pays before 2029, while cash drains.** At $48m a year, the $259m would be about $115m by the end of 2029, or $2.24 a share (inference).
4. **Novo's $1.08bn needs big sales.** Coramitug would arrive second, on top of cheap tafamidis, in a design that just failed for eplontersen. Clearing deposits has failed in all AL heart trials.
5. **Tau can lose either way.** A scan win without a clinical win is what bepranemab showed. And a win brings no stated cash.
6. **Cash is not simply for you.** Most sits in the US. The buyback ends with 73% unused. Management still wants to spend on a new Alzheimer's drug with data in about 2030.
7. **Pay does not follow results.**
8. **The development chief has left for a partner, and Bristol has dropped one of two drugs.**

**Why is it priced here?** (inference) The fall from $79.65 in May 2023 follows its own failures. The market now fears four dead years, more spending on in-house drugs and a third Parkinson's miss. It hopes for tau data, an early signal from rivals, or a sale. Short sellers hold 14% of shares, or 21% of the float. Trading is thin, about $4m a day. The shares sit within 2% of their one-year low, set the day before. [Statistics][stk]

**Litigation and short reports.** No current case or short report found.

## K. Dated events

**Next 24 months**

| Date | Event | What it could change |
|---|---|---|
| 17 Dec 2026 | Tau trial, registry main data date | Starts the clock |
| 31 Dec 2026 | Buyback ends | New plan, or silence |
| 28 Jan 2027 | PRX019 license ends | Drug free to offer |
| Late Feb 2027 (inference) | 2026 results, 2027 guidance | Size of the burn |
| **First half 2027** | **Tau Phase 2 result** | Bristol's decision. No stated payment |
| First half 2027 | Etalanetug Phase 2 | Read-across for tau |
| May 2027 (inference) | Annual meeting | Votes against directors |
| Dec 2027 | Nex-z heart trial, registry | More competition |
| 6 Dec 2027, results 2028 | **Cliramitug Phase 3** | Best early test of coramitug's idea |
| 17 Feb 2028 | **Amlenetug MSA Phase 3**, registry | Best early test of prasinezumab's idea |
| 2028 | PRX012-TfR enters the clinic. Trontinemab Phase 3 | Own spending rises |

**2029 or later**

| Date | Event |
|---|---|
| 6 Feb 2029 | Cliramitug plus eplontersen |
| **29 June 2029** | **CLEOPATTRA, coramitug** |
| **30 June 2029** | **PARAISO, prasinezumab** |
| 2029 and beyond | Roche filing |
| About 2030 | Novo launch hope; PRX012-TfR data; nucresiran launch hope |
| Dec 2030 | Small GBA1 Parkinson's trial |
| 1 June 2031 | US tafamidis patent deals end |

Sources are in B1 to B4 and [MASCOT][mas].

## L. Unit economics

- No price is set for any of the three drugs.
- Each $1bn of prasinezumab sales would bring about $80m to $180m a year, if the royalty runs from 8% to 18% (inference, my reading of "high single" to "high teens"). Tiers mean low sales earn the low end.
- At the CHF 3bn that Roche shows, a 12% average is CHF 360m a year. At the brokers' CHF 0.2bn for 2030, it is under CHF 25m (inference).
- Royalties carry almost no cost. The company's own overhead was $10.6m in Q3 2026, partly share-based pay.

## Check of the first look

From `screen/frontier/backed.md`.

| Screen said | Source says |
|---|---|
| Price $7.49, value $392m | Price right. Value nearer $385m on 51.35m shares |
| Cash $265m | $271.4m, or $265m after leases |
| Bristol backs it with $80m | That was PRX019. **Dropped October 2026** |
| Novo $50m | Right, earned in early 2026 |
| Roche sells $2.5bn at a 12% royalty | Both are assumptions. Roche says above CHF 3bn unadjusted. Royalty is high single digits to high teens |
| Left out up to $1.08bn from Novo | It is all sales milestones, so it needs heavy discounting, but it is not zero |
| Tau in the first half of 2027 | Right. No stated payment follows |
| Parkinson's in 2029 | Right, mid-2029 |
| "Two earlier trials missed" | Right. The second was close |
| Own odds 15% | Published record after a missed Phase 2: 24%. After 0 for 5 in this class, a lower figure can be argued. After a near miss, a higher one can |

**Is it a frontier company?** The bets are. A first drug to slow Parkinson's, or to clear amyloid from the heart, would be new. The company is not doing that work any more. It has about 50 people, one preclinical Alzheimer's drug and one preclinical ALS platform. It is a cash box with claims on partners' trials (inference).

[q]: https://www.sec.gov/Archives/edgar/data/1559053/000155905326000031/prta-20260930.htm
[q3r]: https://www.sec.gov/Archives/edgar/data/0001559053/000155905326000030/exhibit991q32026earningsre.htm
[q2r]: https://www.sec.gov/Archives/edgar/data/0001559053/000155905326000021/exhibit991q22026earningsre.htm
[q1r]: https://www.sec.gov/Archives/edgar/data/0001559053/000155905326000016/exhibit991q12026earningsre.htm
[k]: https://www.sec.gov/Archives/edgar/data/1559053/000155905326000008/prta-20251231.htm
[tax]: https://www.sec.gov/Archives/edgar/data/1559053/000155905326000008/R18.htm
[dta]: https://www.sec.gov/Archives/edgar/data/1559053/000155905326000008/R64.htm
[xb]: https://data.sec.gov/api/xbrl/companyfacts/CIK0001559053.json
[deck]: https://s201.q4cdn.com/351053094/files/doc_presentations/2026/May/07/Corporate-Presentation_5-7-2026_Final.pdf
[bms8k]: https://www.sec.gov/Archives/edgar/data/1559053/000155905326000026/prta-20261028.htm
[swan]: https://www.sec.gov/Archives/edgar/data/1559053/000155905326000024/prta-20261002.htm
[bb]: https://www.sec.gov/Archives/edgar/data/1559053/000155905326000009/a2026febexx991sharerepurch.htm
[egm]: https://www.sec.gov/Archives/edgar/data/1559053/000155905325000047/prta-20251119.htm
[egmp]: https://www.sec.gov/Archives/edgar/data/1559053/000114036125037500/ny20053507x2_def14a.htm
[agm]: https://www.sec.gov/Archives/edgar/data/1559053/000119312526226968/d48146d8k.htm
[prx]: https://www.sec.gov/Archives/edgar/data/1559053/000155905326000012/prta-20260327.htm
[cut]: https://www.sec.gov/Archives/edgar/data/1559053/000119312525142725/d945146d8k.htm
[fid]: https://www.sec.gov/Archives/edgar/data/1559053/000031506626002104/xslSCHEDULE_13G_X02/primary_doc.xml
[scu]: https://www.sec.gov/Archives/edgar/data/1559053/000104546326000026/xslSCHEDULE_13G_X02/primary_doc.xml
[fen]: https://www.sec.gov/Archives/edgar/data/1559053/000201142026000007/xslSCHEDULE_13G_X02/primary_doc.xml
[rub]: https://www.sec.gov/Archives/edgar/data/1559053/000110465926062524/xslSCHEDULE_13G_X02/primary_doc.xml
[blk]: https://www.sec.gov/Archives/edgar/data/1559053/000201238326002784/xslSCHEDULE_13G_X02/primary_doc.xml
[eco]: https://www.sec.gov/Archives/edgar/data/1559053/000093583625000411/xslSCHEDULE_13D_X01/primary_doc.xml
[f4]: https://www.sec.gov/Archives/edgar/data/1559053/000104546326000032/xslF345X06/primary_doc.xml
[stk]: https://stockanalysis.com/stocks/prta/statistics/
[fc]: https://stockanalysis.com/stocks/prta/forecast/
[n50]: https://www.businesswire.com/news/home/20260309588944/en/
[aff]: https://www.businesswire.com/news/home/20250523499173/en/
[p12]: https://www.businesswire.com/news/home/20250827764180/en
[pip]: https://au.investing.com/news/stock-market-news/prothena-at-piper-sandler-healthcare-conference-cash-catalysts-and-partnerships-93CH-4808469
[evc]: https://www.investing.com/news/transcripts/prothena-at-evercore-isi-healthconx-partner-pipeline-anchors-strategy-93CH-5059407
[pas]: https://pubmed.ncbi.nlm.nih.gov/35921451
[lan]: https://doi.org/10.1016/s0140-6736(26)00865-2
[adn]: https://s201.q4cdn.com/351053094/files/doc_events/2026/Mar/21/ADPD-2026-presentation-nikolcheva-prasinezumab-in-early-stage-parkinsons-disease.pdf
[ad25]: https://s201.q4cdn.com/351053094/files/doc_events/2025/Apr/01/ADPD-2025-presentation-nikolcheva-PADOVA-topline-results-1.pdf
[adg]: https://s201.q4cdn.com/351053094/files/doc_events/2026/Mar/21/ADPD-2026-poster-gullotta-sustained-effect-of-prasinezumab-on-parkinsons-disease-motor-progression.pdf
[nm1]: https://pmc.ncbi.nlm.nih.gov/articles/PMC11031390/
[nm2]: https://pubmed.ncbi.nlm.nih.gov/39379705
[bay]: https://pmc.ncbi.nlm.nih.gov/articles/PMC12006898/
[ro24]: https://www.roche.com/investors/updates/inv-update-2024-12-19
[ro25]: https://www.roche.com/investors/updates/inv-update-2025-06-16
[ropd]: https://assets.roche.com/f/176343/x/059c686d27/20250922_pharma-day-2025_vf_online.pdf
[ro1]: https://assets.roche.com/f/176343/x/dea78e334b/irp260129.pdf
[ro3]: https://www.roche.com/irp261022.pdf
[rocon]: https://roche.com/irp260423-a.pdf
[par]: https://clinicaltrials.gov/study/NCT07174310
[pre]: https://clinicaltrials.gov/study/NCT07055087
[cleo]: https://clinicaltrials.gov/study/NCT07207811
[tt1]: https://clinicaltrials.gov/study/NCT06268886
[dep]: https://clinicaltrials.gov/study/NCT06183931
[attr]: https://clinicaltrials.gov/study/NCT07608354
[mag]: https://clinicaltrials.gov/study/NCT06128629
[mas]: https://clinicaltrials.gov/study/NCT06706622
[circ]: https://pmc.ncbi.nlm.nih.gov/articles/PMC12851541/
[nocv]: https://www.novonordisk.com/content/dam/nncorp/global/en/investors/pdfs/capital-markets-day/2026/CVD-liver-presentation.pdf
[pfe]: https://biospace.com/press-releases/pfizer-reports-strong-third-quarter-2026-results-and-raises-2026-guidance
[pfp]: https://www.pfizer.com/news/press-release/press-release-detail/pfizer-reaches-three-settlement-agreements-vyndamax
[bbio]: https://biospace.com/press-releases/bridgebio-reports-third-quarter-2026-financial-results-and-corporate-updates
[alny]: https://www.sec.gov/Archives/edgar/data/0001178670/000117867026000074/alny2026q3earningsrelease.htm
[nexz]: https://finviz.com/news/326694/intellia-therapeutics-announces-fda-lift-of-clinical-hold-on-magnitude-phase-3-clinical-trial-in-attr-cm
[esc]: https://www.escardio.org/news/press/press-releases/eplontersen-trial-did-not-meet-its-primary-endpoint-in-transthyretin-mediated-amyloid-cardiomyopathy/
[epl]: https://pubmed.ncbi.nlm.nih.gov/42663301
[taf]: https://pubmed.ncbi.nlm.nih.gov/30145929
[aco]: https://pubmed.ncbi.nlm.nih.gov/38197816
[vut]: https://pubmed.ncbi.nlm.nih.gov/39213194
[pat]: https://pmc.ncbi.nlm.nih.gov/articles/PMC10757426/
[vit]: https://pmc.ncbi.nlm.nih.gov/articles/PMC10644097/
[ans]: https://www.onclive.com/view/anselamimab-misses-overall-primary-end-point-but-reduces-mortality-in-kappa-al-amyloidosis
[cin]: https://pubmed.ncbi.nlm.nih.gov/35921450
[amu]: https://pubmed.ncbi.nlm.nih.gov/42044642
[tak]: https://pubmed.ncbi.nlm.nih.gov/43106059
[asr]: https://pmc.ncbi.nlm.nih.gov/articles/PMC13392413/
[gos]: https://pmc.ncbi.nlm.nih.gov/articles/PMC10724064/
[til]: https://pmc.ncbi.nlm.nih.gov/articles/PMC10232284/
[zag]: https://pmc.ncbi.nlm.nih.gov/articles/PMC11067698/
[sem1]: https://pmc.ncbi.nlm.nih.gov/articles/PMC9194753/
[sem2]: https://pubmed.ncbi.nlm.nih.gov/37643887
[bep]: https://pubmed.ncbi.nlm.nih.gov/43008775
[bepp]: https://pmc.ncbi.nlm.nih.gov/articles/PMC12739807/
[pos]: https://www.alzforum.org/news/conference-coverage/posdinemab-epitaph-p-tau217-tanked-dementia-marched
[eta]: https://www.alzforum.org/therapeutics/etalanetug
[lec]: https://pubmed.ncbi.nlm.nih.gov/36449413
[don]: https://pmc.ncbi.nlm.nih.gov/articles/PMC10352931/
[adu]: https://pubmed.ncbi.nlm.nih.gov/35542991
[gan]: https://pmc.ncbi.nlm.nih.gov/articles/PMC10794000/
[sol]: https://pubmed.ncbi.nlm.nih.gov/29365294
[cre]: https://pmc.ncbi.nlm.nih.gov/articles/PMC9486635/
[bap]: https://pmc.ncbi.nlm.nih.gov/articles/PMC4159618/
[lec2]: https://pmc.ncbi.nlm.nih.gov/articles/PMC8053280/
[cre2]: https://pmc.ncbi.nlm.nih.gov/articles/PMC5962917/
[ovr]: https://pmc.ncbi.nlm.nih.gov/articles/PMC11226307/
[rpclir]: https://www.royaltypharma.com/news/royalty-pharma-acquires-royalty-interest-in-astrazenecas-cliramitug-for-up-to-425-million-from-neurimmune/
[rpolp]: https://www.royaltypharma.com/news/royalty-pharma-agrees-acquire-royalty-interest-olpasiran/
[rpafi]: https://www.sec.gov/Archives/edgar/data/1802768/000119312525328100/d35067d8k.htm
[rppel]: https://uk.investing.com/news/stock-market-news/royalty-pharma-expects-modest-return-despite-pelacarsen-trial-failure-93CH-4859333
[rpk]: https://www.sec.gov/Archives/edgar/data/1802768/000180276824000012/rprx-20231231.htm
[xoma]: https://finance.yahoo.com/sectors/healthcare/articles/ligand-pharmaceuticals-buying-xoma-royalty-131039926.html
[tbph]: https://www.sec.gov/Archives/edgar/data/0001583107/000110465926078453/tm2619064d1_ex99-1.htm
[tbph2]: https://finviz.com/news/394889/zymeworks-completes-acquisition-of-theravance-biopharma
[pdl]: https://www.sec.gov/Archives/edgar/data/882104/000088210421000035/pdli-20201231.htm
[gen]: https://www.biopharmadive.com/news/xoma-generation-acquisition-zombie-biotech/807974/
[pf]: https://www.parkinson.org/understanding-parkinsons/statistics.md
