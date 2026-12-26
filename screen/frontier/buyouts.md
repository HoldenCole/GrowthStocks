# Do the drug models count a buyout, and do they do it alike?

26 December 2026. Prices of 23 to 25 December 2026. I changed no model. Numbers per company are in [buyouts.csv](buyouts.csv).

**Short answer.**

- **17 of 20 models count a buyout. Three do not: BEAM, NTLA and CRSP.** Only DTIL and ZEAL count one before the main result. The other 15 count it after a win.
- **They do not do it alike.** Odds of a buyer after a win run from 5% to 65%. Prices follow at least five different methods.
- **The crude lift is about 17% to 18% of value. The honest extra is about 2% for each year until the main result, so 0% to 5% per company.** The rest is good news that the models already count.
- **No word should change.** By arithmetic alone ALLO would go from Watch to Start buying, because its price is one cent above its range. That is not evidence.

## 1. What each model does today

(a) before the main result or approval. (b) after a win. (c) not at all. Odds are for bear/base/bull, in %. "Five years" is the total chance by case, then weighted. "Adds" is my rerun of a copy of each model with its good-buyer odds set to zero.

| | Price | Start range | Word | How | Odds of a buyer | Five years | Price paid | Adds now |
|---|---|---|---|---|---|---|---|---|
| BEAM | $26.08 | 11.74–15.66 | Too dear | c | none | 0/0/0 → 0 | Not counted. It does sell one drug (BEAM-302, $127M) in base | $0 (0%) |
| NTLA | $9.52 | 6.40–9.11 | Watch | c | none | 0/0/0 → 0 | Not counted. A side test only (10/15/0%) | $0 (0%) |
| CRSP | $40.21 | 17.48–23.3 | Too dear | c | none | 0/0/0 → 0 | Not counted. A side test only (half the costs cut) | $0 (0%) |
| DTIL | $7.52 | 4.09–5.52 | Watch | a+b | before 0/4/10; win 15/30/50 | 2/14/35 → 13 | 80% of what the drug is worth to a buyer, at most $4.7B, plus cash | $1.54 (31%) |
| ZEAL | DKK 231.5 | 143–191 | Watch | a | before 4/8/12 | 4/8/12 → 8 | Own worth in the case plus half of the costs saved | DKK 3.69 (2%) |
| 504A | ¥422 | 153–212 | Too dear | b | win 30/45/65 | 13/24/42 → 24 | Own worth plus 51% of the gain to a buyer. Base ¥2.6B, bull ¥72.9B | ¥62.1 (34%) |
| 304360 | ₩20,350 | 2,986–4,584 | Too dear | b | win 10/20/30 after a rival wins | 2/5/14 → 6 | Best own route plus half of the gain. Nobody in bear | ₩524 (14%) |
| OCS | $8.34 | 2.73–3.64 | Watch | b | win 10/25/40 | 2/10/23 → 8 | Fixed: $450M / $1,035M / $2,200M plus cash, from eye deals | $0.832 (24%) |
| IMTX | $6.44 | 2.66–3.54 | Too dear | b | win 5/20/40 | 2/12/28 → 12 | 100% of what the drug is worth to a buyer, $55M to $7.8B | $0.230 (7%) |
| PYC | A$1.525 | 0.748–0.997 | Watch | b | win 10/25/40, then 10/25/35 | 1/6/15 → 6 | 12/15/23% of the value today of US sales: US$32M / 311M / 2,118M plus cash | A$0.007 (1%) |
| CU6 | A$2.10 | 0.624–0.831 | Too dear | b | win 25/44/60 | 18/32/43 → 28 (whole life) | Own worth plus 51% of the gain: US$40M / 350M / 2,366M | A$0.132 (17%) |
| ALLO | $0.747 | 0.552–0.736 | Watch | b | win 8/25/42 | 2/12/27 → 11 | 100% of worth to a buyer plus cash: base $339M, bull $3.3B | $0.183 (27%) |
| FDMT | $9.48 | 4.78–6.37 | Watch | b | win 10/25/35 | 4/16/29 → 8 | 100% of worth: $75M / $1.7B / $5.9B plus cash | $0.283 (5%) |
| RNAC | $5.62 | 1.91–2.69 | Too dear | b | win 5/5/5 | 3/3/3 → 3 | $371M: the average worth times the odds of approval | $0.186 (8%) |
| BIOA | $5.21 | 3.27–4.36 | Watch | b | win 30/30/30 | odds sit in one tree → 14 | Fixed $950M with cash, between 19 deals ($1.8B) and worth to a buyer ($512M) | $1.54 (37%) |
| WVE | $2.60 | 1.19–1.59 | Watch | b | win 20/20/20 | up to 12 each → up to 12 | 80% of what it is worth to a buyer | $0.025 (2%) |
| KYTX | $5.29 | 2.01–2.68 | Too dear | b | win 23.5 on the FDA day, again after the second trial | about 18 each (rough) → about 18 (rough) | 100% of worth to a buyer: about $474M with cash | $0.402 (15%) |
| KROS | $11.19 | 9.86–13.15 | Start buying | b | win 25/25/25 | 5/5/5 → 5 | Fixed $450M, a judgment | $0.878 (8%) |
| IMCR | $29.08 | 22.9–30.5 | Start buying | b, and after a loss | win 10/25/35; loss 10/15/20 | 10/20/27 → 18 | Own worth plus half of the costs saved | $0.895 (3%) |
| PRTA | $7.49 | 4.45–5.93 | Watch | b | win 10/10/10 | odds sit in one tree → 5 | What its drug claims are worth, plus all cash | $0.086 (2%) |

Off the live list: ZEAL, BIOA, KROS and IMCR. "Whole life" and the figures for WVE, PYC and KYTX are my own sums and are rough. 304360 also has a buyer at approval in about 2032, outside five years.

**Where it sits (row or key names, then line numbers).** [BEAM](../../companies/BEAM/model.py) model.py:238, 398 (buyer test only) · [NTLA](../../companies/NTLA/model.py) model.py:230-231, 274 · [CRSP](../../companies/CRSP/model.py) model.py:278 · [DTIL](../../companies/DTIL/model.py) qe, q_to, sh_b, model.py:89, 238, 338; inputs.py:13 · [ZEAL](../../companies/ZEAL/model.py) qbid, bsh, model.py:455 · [504A](../../companies/504A/model.py) q_to, b_sh, model.py:118, 133, 266, 331; inputs.py:32 · [304360](../../companies/304360/model.py) q_b, q_to, split, model.py:163-165, 350, 465; inputs.py:41 · [OCS](../../companies/OCS/model.py) q_to, bp, model.py:129, 320, 379; inputs.py:30 · [IMTX](../../companies/IMTX/model.py) q_to, model.py:119, 266, 382; inputs.py:48 · [PYC](../../companies/PYC/model.py) q2, q3, pay, model.py:137-138, 358, 430; inputs.py:33 · [CU6](../../companies/CU6/model.py) q, model.py:122, 359, 432; inputs.py:31 · [ALLO](../../companies/ALLO/model.py) qto, model.py:98, 309, 386; inputs.py:39 · [FDMT](../../companies/FDMT/model.py) q_to, model.py:117, 147, 313, 378; inputs.py:33 · [RNAC](../../companies/RNAC/model.py) q_to, model.py:124, 354; inputs.py:35, 74 · [BIOA](../../companies/BIOA/model.py) q_to, to, model.py:104, 130, 159-161, 329; inputs.py:16 · [WVE](../../companies/WVE/model.py) qto, bp, model.py:112; inputs.py:62 · [KYTX](../../companies/KYTX/model.py) qto, model.py:259-261, 449-451, 555; inputs.py:41 · [KROS](../../companies/KROS/model.py) SALEP, SALEV, model.py:66-67, 161; inputs.py:37 · [IMCR](../../companies/IMCR/model.py) q_s, q_f, b_h, model.py:112-117, 188, 338-342; inputs.py:58, 91 · [PRTA](../../companies/PRTA/model.py) q_won, model.py:162-180, 345, 421; inputs.py:20.

**Where they differ most**

- **Same event, other odds.** Base odds after a win: RNAC 5%, PRTA 10%, IMTX 20%, most 20% to 30%, CU6 44%, 504A 45%.
- **Same buyer, other price.** Full worth of the drug (IMTX, ALLO, FDMT, KYTX), 80% of it (DTIL, WVE), own worth plus half of the gain or savings (ZEAL, 504A, 304360, CU6, IMCR), a fixed sum (OCS, BIOA, KROS), a share of future sales (PYC).
- **It matters most for** BIOA (37% of value), 504A (34%), DTIL (31%), ALLO (27%) and OCS (24%). BIOA's $950M is above what I think the company is worth to a buyer ($512M). At $512M its value is $3.20, not $4.18.
- **Weak sales are separate.** OCS, IMTX, ALLO, FDMT, RNAC and KYTX also count a sale to a single bidder at a low price. I left those in.

## 2. What the record says

**The two study figures hold, but need care.** I recounted the drug cases in the [study](calibration.md) (sales under $50M and a loss, starts March 2012 to 2021): 1,822 cases, 607 companies.

- 283 cases (15.5%) were bought within five years with no approval of their own on the way. They averaged 1.98 times the starting price. **The middle one got only 1.19, and 45% got less than the starting price.** The best 5% make up 28% of the total.
- 51 of the 283 already had an approved drug at the start. So "before any approval" in [multiples.md](multiples.md) is not exact.
- With buyouts after an approval, 21% were bought, at 2.10 on average and 1.28 in the middle.

| At the start | Cases | Bought in 5 years | Before the main result | Deal / start: average, middle | Deal / price before | Not bought: average, middle |
|---|---|---|---|---|---|---|
| Early (Phase 1 or none) | 228 | 17% | 13% | 3.12, 1.64 | 1.88 | 0.65, 0.24 |
| Middle (Phase 2) | 542 | 17% | 12% | 2.10, 1.02 | 1.62 | 0.98, 0.22 |
| Late (Phase 3) | 721 | 18% | 7% | 1.97, 1.45 | 1.54 | 0.84, 0.27 |
| No trial found | 149 | 40% | 30% | 2.69, 1.34 | 1.77 | 0.63, 0.24 |
| Approved, sales under $50M | 182 | 34% | – | 1.16, 0.95 | 1.69 | 1.37, 0.49 |
| Sales of $50M or more | 488 | 21% | – | 2.17, 1.53 | 1.53 | 1.22, 0.77 |
| Worth under $300M | 757 | 18% | 11% | 2.16, 0.93 | 1.59 | 0.84, 0.16 |
| $300M to $1B | 681 | 19% | 10% | 2.25, 1.55 | 1.71 | 1.03, 0.38 |
| $1B to $3B | 310 | 28% | 10% | 1.84, 1.35 | 1.70 | 0.70, 0.31 |
| Over $3B | 74 | 35% | 14% | 1.87, 1.44 | 1.59 | 0.87, 0.32 |

The size rows leave out companies with sales of $50M or more. "Price before" is the middle price one to two and a half months before the deal, one count per company. The middle half of deals paid 1.31 to 2.06 times it. Against the last price before the deal it was 1.4, but I could measure that for only 59 companies.

**Crude against honest.** All in shares of the starting price, per case, over five years.

| What is counted | Extra |
|---|---|
| Crude: 15.5% bought, at 1.98 against 0.89 for those not bought | 0.17 |
| Only the premium over the price before the deal, all buyouts. It is no smaller, because many had fallen first | 0.19 |
| The same, only deals before the main result (10% of cases) | **0.09** (among companies with no approved drug 0.10, 90% range 0.07 to 0.12) |
| The same, and the share had not already risen by half | **about 0.03** |

- **How often.** Before the main result, 3.7% of companies were bought per year (90% range 3.1% to 4.5%). Without those that had already risen by half, 2.5%. Stage hardly matters: 3.0% to 3.6%.
- **Good news comes first in some.** Prometheus went to Merck at [$200, 75% over the last price](https://www.cnbc.com/2023/04/16/merck-to-buy-prometheus-biosciences-for-about-11-billion.html) (16 April 2023). The day before, its shares stood at about seven times their price of March 2021. A model with odds of a win has such a rise already.
- **After a win, buyers are common.** I use a first approval as the stand-in for a win. Of those companies, 31 of 141 were bought within two years (22%) and 41 of 134 within three (31%). The models' usual 20% to 30% fits.
- **After approval a sale is no bonus.** Companies that started with an approved drug got 1.16 on average when bought and 1.37 when not.

## 3. The rule I propose

1. **Before the main result: 3% a year, in every case, until the result is due. Price: 1.65 times what that case is worth on its own.** Use your own value, never the market price. Otherwise a high price would support itself. Nothing once the main result is in or a drug is approved. This replaces the early bids in DTIL and ZEAL.
2. **After a win: count the buyer once, inside the win.** Use 22% within two years unless the company's own list of like deals says otherwise. Say why if base is under 10% or over 30%. The price is what the drug is worth to a buyer in that case, with no premium on top.
3. **Show it on its own line. If a word changes only because of this rule, keep the old word.** A real bid, a sale process or a like deal at a stated price can change it.

**How sure.** Fairly sure that the honest extra is small, and that 18% on every drug model counts twice. Less sure of 3%: 2.5% to 4.5% all fit. Unsure outside the US, because the record holds US-listed companies only. That touches 504A, 304360, PYC, CU6 and ZEAL.

**So change 4 in [multiples.md](multiples.md) should not be used as written.** Most models need nothing more than they have. The gain from this rule is that they would be alike.

## 4. The rule on paper (rough)

Part 1 of the rule only. I scaled value and range top by the same percent and ran no model. In DTIL and ZEAL the old early bid is taken out first.

| | Years to the main result | Odds | Value now → rule | Top of start range | Word | By arithmetic |
|---|---|---|---|---|---|---|
| BEAM | 1.4 | 4.2% | 13.87 → 14.25 (+2.7%) | 15.66 → 16.09 | Too dear | same |
| NTLA | 0.2 | 0.6% | 7.60 → 7.63 (+0.4%) | 9.11 → 9.15 | Watch | same |
| CRSP | 0 | 0.0% | 20.5 → 20.5 (+0.0%) | 23.3 → 23.3 | Too dear | same |
| DTIL | 1.0 | 3.0% | 5.03 → 4.81 (-4.4%) | 5.52 → 5.32 | Watch | same |
| ZEAL | 2.0 | 6.0% | 194 → 198 (+1.9%) | 191 → 198 | Watch | same |
| 504A | 1.6 | 4.8% | 183 → 189 (+3.1%) | 212 → 219 | Too dear | same |
| 304360 | 2.2 | 6.6% | 3,832 → 3,996 (+4.3%) | 4,584 → 4,781 | Too dear | same |
| OCS | 1.4 | 4.2% | 3.42 → 3.52 (+2.7%) | 3.64 → 3.74 | Watch | same |
| IMTX | 0.5 | 1.5% | 3.15 → 3.18 (+1.0%) | 3.54 → 3.58 | Too dear | same |
| PYC | 1.0 | 3.0% | 0.924 → 0.942 (+2.0%) | 0.997 → 1.02 | Watch | same |
| CU6 | 0.4 | 1.2% | 0.773 → 0.779 (+0.8%) | 0.831 → 0.837 | Too dear | same |
| ALLO | 2.2 | 6.6% | 0.673 → 0.702 (+4.3%) | 0.736 → 0.768 | Watch | **Start buying**, held at Watch |
| FDMT | 0.5 | 1.5% | 5.60 → 5.65 (+1.0%) | 6.37 → 6.43 | Watch | same |
| RNAC | 0.3 | 0.9% | 2.45 → 2.46 (+0.6%) | 2.69 → 2.70 | Too dear | same |
| BIOA | 1.1 | 3.3% | 4.18 → 4.27 (+2.1%) | 4.36 → 4.45 | Watch | same |
| WVE | 1.0 | 3.0% | 1.45 → 1.48 (+2.0%) | 1.59 → 1.62 | Watch | same |
| KYTX | 0.5 | 1.5% | 2.61 → 2.64 (+1.0%) | 2.68 → 2.71 | Too dear | same |
| KROS | 1.9 | 5.7% | 11.69 → 12.12 (+3.7%) | 13.15 → 13.64 | Start buying | same |
| IMCR | 0 | 0.0% | 27.0 → 27.0 (+0.0%) | 30.5 → 30.5 | Start buying | same |
| PRTA | 2.7 | 8.1% | 5.47 → 5.76 (+5.3%) | 5.93 → 6.25 | Watch | same |

- **ALLO** has a price of $0.747 and a top of $0.736. Any lift over 1.5% flips it. Its strict range ends at $0.66, which also says Watch.
- **With high inputs** (4.5% a year, 2.16 times) only ALLO moves. **With the bid set on the market price**, also only ALLO.
- **With the crude 18%**, ALLO and NTLA would both reach Start buying. That is the double count.
- **Part 2 of the rule, for the three without a buyer (rougher still).** I give holders half of the costs a buyer could save, from each memo's own test. NTLA would gain about $0.40, and its top would go from $9.11 to about $9.60, just over the price of $9.52. **So NTLA is the second word on the edge.** It too stays at Watch: its strict range ends at $4.75, and the FDA decides on 10 March 2027. BEAM would gain about $0.80 and CRSP about $1.20. Both stay Too dear.
- Setting 504A, CU6 and BIOA down to 22%, or RNAC and PRTA up to it, changes no word on my rough sums.

## 5. How I did it, and what is weak

- **Record.** The study's own files: prices from the [SEC's fails-to-deliver files](https://www.sec.gov/data-research/sec-markets-data/fails-deliver-data), approvals from the [FDA list](https://www.fda.gov/media/135307/download) and openFDA. Links as given in the study. I did not open them again.
- **Stage** comes from the US trial registry's [open program access](https://clinicaltrials.gov/api/v2/studies) (26 December 2026), by sponsor name. Its robots file asks crawlers to stay off that path. The owner [tells programs to use it](https://www.nlm.nih.gov/pubs/techbull/ja25/ja25_clinical_trials_screen-scraping.html), so I did, at one call a second.
- **Trials move to the buyer's name after a deal.** That is why "no trial found" shows 40% bought. The three stage rows are therefore a little low. For 20 bought companies I found the trials under the buyer.
- **"Main result"** means the first Phase 3 main date or approval after the start. A good Phase 2 still counts as "before". That makes the honest extra too high, not too low.
- **Deal premiums** were checked against three outside sources: Prometheus (75% there, 75% here), [Alder](https://www.sec.gov/Archives/edgar/data/1423824/000119312519245893/d801443dex991.htm) (79% there, 88% here) and [Principia](https://www.irishtimes.com/business/health-pharma/french-group-sanofi-to-buy-principia-biopharma-for-3-7bn-1.4331972) (10% there, 18% here, but 65% over the price a month or two before). The price files have gaps, so single deals can be off.
- **Cases overlap.** One company counts in several start years. The 90% range allows for that. Later payments tied to events are left out.
- **Missing cases.** The [check](calibration_check.md) found 34 drug cases that the study lacks. If all were buyouts, the share bought would be 22.5%, not 21%.
- **Two halves.** Before the main result, 3.2% a year were bought for starts in 2012 to 2016 and 4.1% for 2017 to 2021.
