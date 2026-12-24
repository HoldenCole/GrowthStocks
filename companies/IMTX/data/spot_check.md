# IMTX spot check, 24 December 2026

The accounts are in euros. The model holds US dollars. The table gives the euro figure in the filing, the euro figure times 1.0695 (European Central Bank, 24 December 2026) and what the workbook holds. The Q3 2026 report is the 6-K at https://www.sec.gov/Archives/edgar/data/0001809196/000119312526454401/imtx-ex99_1.htm, read again today. It is unaudited.

## Accounts: euros in the filing against dollars in the model (millions)

| Input | Filing, EUR | x 1.0695 | Workbook, USD | Source |
|---|---|---|---|---|
| Partner income, Q3 2026 | 6.923 | 7.404 | 7.404 | Q3 2026 report |
| Research, Q3 2026 | 70.270 | 75.154 | 75.154 | same |
| Overhead, Q3 2026 | 15.810 | 16.909 | 16.909 | same |
| Operating result, Q3 2026 | -78.542 | -84.001 | -84.001 | same |
| Net result, Q3 2026 | -76.022 | -81.306 | -81.306 | same |
| Cash 276.614 plus deposits 195.655 | 472.269 | 505.092 | 505.092 | same |
| Payables 40.275 plus provisions 8.402 | 48.677 | 52.060 | 52.060 | same |
| Deferred revenue 11.113 plus 10.922 | 22.035 | 23.566 | 23.566 | same |
| Property and equipment | 38.572 | 41.253 | 41.253 | same |
| Partner income, 2025 | 48.266 | 51.620 | 51.620 | FY 2025 release, https://finviz.com/news/330509/ |
| Net result, 2025 | -196.447 | -210.100 | -210.100 | same |

## Other inputs

| Input | In the model | In the source | Source | Read again today? |
|---|---|---|---|---|
| Share price, 24 December 2026 | 6.44 | 6.44 | shared/data/raw/px_IMTX.json | Yes |
| Ordinary shares (m) | 152.266773 | 152,266,773 | 13G/A of Baker Bros, 30 September 2026 | No, from the dossier |
| Pre-paid warrants (m) | 4.315304 | 4,315,304 | August 2026 offering release | Yes |
| August 2026 share price | 8.69 on 25 August | $8.69, 25 August 2026 | https://finviz.com/news/385133/ | Yes |
| Staff options (m) and strike | 15.195989 at 9.39 | 15,195,989 at $9.39 | Q3 2026 report | Yes |
| Performance options (m) and strike | 3.577334 at 10.04 | 3,577,334 at $10.04 | same | Yes |
| Share units (m) | 1.369700 | 1,369,700 | same | Yes |
| SUPRAME: size, power, date | 450, 90%, first half of 2027 | "approximately 450 patients", "power of 90%", "first half of 2027" | Q2 2026 release, 18 August 2026, https://finviz.com/news/383108/ | Yes |
| Skin melanoma responses | 7 of 14, 6.0 and 13.9 months | 50% (7/14), 6.0 and 13.9 months | ASCO 2026 release, https://finviz.com/news/358412/ | Yes |
| Amtagvi, Q3 2026 | 102 | "~$102 million" | Iovance release, 5 November 2026 | Yes |
| Iovance sales, cost of sales, research, overhead, Q3 2026 | 121.5, 48.0, 49.3, 38.6 | 121.469, 48.028, 49.337, 38.575, before depreciation | same | Yes |
| Iovance gross margin | 60% | "~60%", before depreciation | same | Yes |
| Tecelra sale | 55 up front, 85 with later payments | $55 million, up to $30 million more. Tecelra, lete-cel and uza-cel | https://www.biopharmadive.com/news/adaptimmune-sale-tecelra-us-worldmeds-cell-therapy/754231/ | Yes |
| TIL trial, 168 people | 7.2 against 3.1 months, 0.50 | same in the dossier | https://pubmed.ncbi.nlm.nih.gov/36477031/ | Tried. The page did not open for the reader, so this rests on the dossier |

**A check on patients.** My sums give Amtagvi about 1,090 commercial patients by the end of September 2026. Iovance reports "more than 1,000".

**History.** Operating result, net result, cash change and balance sheet tie for 2021 to 2025 and for all eleven quarters from Q1 2024 to Q3 2026. One gap of EUR 0.018M on 31 March 2024 is a misprint in the company's own release.

**An earlier correction.** My deals table first said Tecelra was sold with three other products. The source names two. No number changed.

# Revision after the skeptic review: inputs fixed before any run

Written on 24 December 2026, before the revised model was built or run. All of it goes in together, then one run. The verdict is whatever the rule in `shared/MODEL_GUIDE.md` then gives. Price: $6.44, close of 24 December 2026.

| # | Input | Old | New | Evidence and reason |
|---|---|---|---|---|
| 1 | Verdict | Extra conditions of my own | The rule as written: price within 25% of the top of the start range, or a dated event that could move the range up to the price | MODEL_GUIDE. The event is SUPRAME, first half of 2027. The test is the top of the range on 1 July 2027 after a win |
| 2 | Averages of a win and a failure | Case odds 35/45/20 in both | Each case weighted by its own chance of the event. Win and failure then add up to the weighted value | Arithmetic. A win is likelier in the better cases. The big idea gets new odds the same way |
| 3 | What an early buyer pays (bear, base, bull) | $286M, $1,500M, $3,250M, typed | 100% of what anzu-cel alone is worth to a buyer in that case at the end of 2027, never outside $55M to $7,800M | A typed price ignored patients. Two bidders with the same facts would pay up to that worth. The span is Tecelra (sold cheaply) to Arcellx (won its trial): real deals for personal cell therapies. Kelonia and Orbital make cells inside the body and are out |
| 4 | What a weak-sale buyer pays | $85M, $286M, $415M, typed | 50% of the same worth, same span | One bidder, a seller short of money. Check: weak sales fetched 0.8 times a year of sales (2seventy: $102M after cash, for half of $242M), 1.4 times (Provenge: $415M on about $304M) and 1.4 times (Tecelra: $55M on a 2025 guide of $35M to $45M). I report what mine comes to |
| 5 | A buyer's costs for anzu-cel | n/a | Making and selling as in each case. Research for this drug only, 2028 falling to 2033 and later: $55M to $16M in bear, $60M to $18M in base, $65M to $40M in bull (more trials). Overhead: 20% of mine. No early drugs, and nothing paid for them. Tax 27%, no old losses, 11% | A drug maker has its own overhead. Early research is dropped, as Bristol Myers did with IMA401 |
| 6 | Buyer's margin after 2036 | n/a | 18% / 32% / 38% | My own 8% / 22% / 32% plus most of the overhead saved. Kept below the 2036 margin because the core patent ends in 2038 |
| 7 | Chance of a weak sale after a win, if it cannot go on alone | 80% | 60% | Full list below. Owners with an approved product: 4 of 5 found a buyer. All owners: 4 of 10. Immatics would have a won trial but no approval or sales, so halfway |
| 8 | Price for the other drugs and the plant after a failure | $20M, $55M, $102M | $0M, $5M, $12M | The five owners without a product got 12, about 9, 0, 0 and nothing I could find. The old figures were for approved products |
| 9 | Chance of an early buyer after a win | 5% / 20% / 40% | Unchanged | Weighted 19%, against 2 of 10 companies with a late-stage win |
| 10 | Chance SUPRAME wins | 45% / 62% / 75% | 41% / 58% / 71% | Corrected list: T-cell therapies 5 of 7 (71%), all personal cell therapies 7 of 16 (44%). Halfway is 58%. Then +5 for the early data (7 of 14 responded against 31% for Amtagvi, six months without growth against two to three: the same 14 people, so counted once), -3 for August 2026 (one announcement, counted once: we lose an early look, and slower events can mean either thing), -2 for a stronger other group. The share sale carries no news: 0. Sum 58%. The spread between cases stays |
| 11 | Eye melanoma | Left out | 600 Americans and 700 Europeans a year, same share treated as in skin, one year after it, times 35% / 50% / 65% for the wider label | Company counts. 10 of 15 responded. About 30 more people are being treated, with no comparison group. The FDA refused RP1 twice on such data, then approved it. No cut for Kimmtrak: 6 of 11 responded after such a drug |
| 12 | Mucosal melanoma | Left out | 200 Americans and 200 Europeans a year added to the skin pool | SUPRAME admits it. About 800 US cases a year, 28% alive after five years, 41% with the tissue type, 90% with PRAME: about 210. The same sum by population for Europe. I found only two treated people, so this is a guess about response |
| 13 | Cash in dollars | $505.1M | Unchanged, with a test at $536.3M | The company does not give the split. Exchange gains of EUR 8.8M in nine months, while the dollar rose 3.5%, suggest that about half is in dollars. But the Houston costs are in dollars too and are translated at the same low rate. Lifting only the cash would be one-sided |
| 14 | Costs after a win and after a failure | As in the first version | Unchanged | Iovance's real spending supports them. The reviewer agrees |
| 15 | Range method | Multiples x0.75 and x1.5 | Unchanged. Discount rate two points up and down shown beside it | Most of the value is one sale price, so a rate range would look too exact |

**Owners of a personal cell therapy business who ran short or wanted out, 2014 to 2026.**

| Owner | Product on sale or approved? | What happened | Paid for the business |
|---|---|---|---|
| Dendreon (Provenge) | Yes | Bankrupt in 2014, sold to Valeant | $415M |
| 2seventy (half of Abecma) | Yes | Sold to Bristol Myers in 2025 | $286M with its cash, $102M after cash |
| Adaptimmune (Tecelra) | Yes | Products sold to US WorldMeds in 2025 | $55M, up to $30M later |
| bluebird bio (inherited blood diseases) | Yes | Sold to Carlyle and SK Capital in 2025 | About $29M for the shares, plus its debts |
| Gamida Cell (cells for transplants) | Yes | Found no partner. Its lender took it in 2024 | Nothing for the old shares up front |
| Galapagos | No | No workable offer. Closed. Early pieces sold in October 2026 | EUR 8M |
| Takeda | No | Left in October 2025. No partner named | Wrote off about $394M |
| Cargo | No | Bought by Concentra in 2025 for its cash | Nothing beyond later rights |
| Achilles | No | Closed. Data sold to AstraZeneca in December 2024 | $12M |
| Medigene | No | Insolvent in 2025 | No sale found |

Not counted: Artiva and Caribou (October 2026, not finished) and TCR2 (merged for shares in 2023). Instil and Carisma: nothing found.

**Trials.** Out: satri-cel, a Phase 2 trial. In: D9902A (Provenge, stopped early, missed its goal), DCVax-L (brain cancer: the first goal was not met, and the comparison group was swapped), MIND-DC (skin melanoma, hazard ratio 1.25) and the 2006 dendritic cell trial against dacarbazine (melanoma, no survival gain). All four are losses.

**After the run.** No input above was changed. The weak-sale price in base came to 1.3 times sales in the third full year, inside the 0.8 to 1.4 of the real ones. In bull it is 2.2 times, but that case never needs a weak sale.

**Read at source on 24 December 2026 for this revision.** 2seventy: "a total equity value of approximately $286 million, or $102 million net of estimated cash" (https://www.biospace.com/press-releases/2seventy-bio-enters-into-definitive-agreement-to-be-acquired-by-bristol-myers-squibb). SUPRAME: "based on feedback from the FDA", "a lower prespecified number of PFS events", about 90 more people for survival power (https://finviz.com/news/383108/). All advanced melanoma, 2028: about 4,500 US and 5,500 Europe (October 2026 deck). Cargo: $4.379 a share, at least $217.5M of cash at closing. Takeda: no partner named, about $394M written off. From search summaries only: Achilles, bluebird, Gamida, Medigene, the Galapagos sale, DCVax-L, D9902A, MIND-DC, mucosal case counts, Abecma's $242M, the Tecelra guide.
