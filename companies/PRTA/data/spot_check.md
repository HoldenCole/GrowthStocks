# PRTA: inputs fixed before any value, and checks against filings

Written 25 December 2026. Price rule: the last close the file allows, $7.49 on 24 December 2026.

## What was known when the inputs were fixed

No model had been run. While choosing the shape of the tree I made rough sums in my head of what a win might be worth. I did not go back to an input because of them. Three changes came after the first run. They are listed at the end, with their effect.

## Why these three cases

The cases split by what happens in the world: neither drug is approved, only the heart drug, or the Parkinson's drug. The two trials test different ideas in different organs, so one result says nothing about the other. The board's choices and the launch sizes sit inside each case. Every input is the same in all three.

## Inputs, reasons, sources

| Input | Value | Reason | Source |
|---|---|---|---|
| Discount rate | 11% | Same as other drug developers on the list with no sales. Trial risk sits in the odds | List practice |
| Parkinson's trial wins | 27% | Average of two routes. (1) Record: 4 of 17 final brain trials that followed a missed phase 2, 24%. (2) Trial sums: 28% for everyone in PADOVA, 32% for the levodopa group, middle 30%. They start from a doubt centred on no effect, with a spread of 0.10 on the log scale. That is where the 0-of-5 class record enters, once | Published review of 113 trials; Lancet 2026; registry |
| Filing approved after a win | 86.7% brain, 82.5% heart | Published rates | BIO report |
| Heart trial wins | 38% | Average of 55% (all heart drugs), 40% (middle of 57% and 24%, as phase 2 won one goal of two) and 20% (deposit clearers 0 for 3 in a sister disease) | BIO report; Circulation 2025 |
| Tau drug approved | 6.1% | Half the published 12.3%, as the class is 0 for 7 | BIO report; dossier B6 |
| Board gives up its plan by the end of 2027 | 20% | Record of 34 firms priced below cash: 4 of 15 losers stopped early, 27%; wide line 21%, tight line 30%. Together with the next line 36%. For: it cut 63% of staff, won the vote for payouts, bought back $26.6M. Against: 27% of the buyback used, a new trial in 2028, full bonuses in a failure year | BIOA model; 10-Q; proxy |
| Board stops after a double failure | 20% | Same | Same |
| If it gives up early, it sells the whole company | 50% | XOMA and Theravance were sold whole, Generation Bio below its price, PDL was wound up. Judgment | Dossier B6 |
| Share of the last cash that holders get | 71% | Jounce, Pardes, HilleVax, Cyteir | BIOA model |
| Cost of moving US cash | 4.4% of what is paid out | 5% treaty rate on dividends to a parent that owns 10% or more, on the 87.5% held in the US. The 25% in the dossier is Irish tax on dividends to shareholders, from which most US holders are exempt | US-Irish tax treaty; 10-K |
| Cash costs | 14.6 in Q4 2026, then 44, 48, 50, 50 | Q3 research and office 19.0 less 6.4 pay in shares is 12.6 a quarter. 17 people leave. A new drug enters the clinic in 2028 | Q3 release; 8-K |
| Cost after a win | 25 a year; bare shell 18 | XOMA Royalty's office cost 26.8 in cash in 2025 | XOMA release |
| Interest | 3.3% | 2.3 a quarter on about 280 | 10-Q |
| Own drug finds a partner | 20%, at 100 up front | Middle of five deals for similar antibodies: 30, 30, 100, 165, 1,400 | Record tab |
| New staff awards | 3% of shares a year | Options for 4.5% of shares in nine months, each worth less than a share | 10-Q |
| Parkinson's patients, US | 200,000 | 90,000 new a year, about five years in the early stage, half on stable levodopa and fit for a drip | Parkinson's Foundation; judgment |
| Share that takes it | 4%, 16%, 33% | Small and middle follow eight brain drugs. Large lands on Roche's "above CHF 3bn" by 2042 | Record tab; Roche |
| Price | $30,000 a year | Leqembi lists at $26,500, Kisunla at about $32,000 | Press |
| Sales elsewhere | 30% of US | 1.4 times the patients, 60% of the uptake, a third of the price | GlobalData; judgment |
| Royalty steps | 8% to 500, 12% to 1,000, 15% to 2,000, 18% above | "High single-digit to high double-digit royalties in the teens" | 10-Q; my reading |
| Roche lump sums | 225 of the 285 left for filings and first sales; all 330 of the sales steps, at 500, 1,000 and 2,000 | Totals are public, the split is my guess | 10-Q |
| Heart patients, US | 80,000 on treatment in the mid-2030s | Broker market of $19.5bn in 2035, 65% of it in the US, about $160,000 each | Novo slides |
| Share that adds the drug | 4%, 13%, 26%, at $130,000 | Second of its kind. Large lands in AstraZeneca's $3bn to $5bn hope for the first | Royalty Pharma release |
| Novo steps | 80, 150, 250, 300, 300 at 500, 1,000, 2,000, 3,000, 5,000 | Total of 1,080 is public, the levels are secret | 10-Q; my guess |
| Size odds | Parkinson's 3, 4, 1 of 8. Heart 3, 2, 1 of 6 | Lists with a rule, losers in. One large heart drug moved to middle because this one comes second | Record tab |
| Sales start, end | 2031 to 2042; tau 2034 to 2045 | Result in autumn 2029, filing, a year of review. Twelve years of US shield for a new antibody | Registry; 10-K |
| Irish losses used | 1,050 of 1,400 | The rest may not count as the same trade | 10-K note; judgment |
| Royalty fund's return | 8% a year | Checked against the cliramitug deal | Judgment |
| Result day | 30 September 2029 | Three months after the registry's main data date | Registry; judgment |
| Big idea | 1%, $121 a share in 2037 | 23% approval, 1 in 8 a large launch, 1 in 3 as large as this | Frontier tab |

## Ten inputs against the filings

| # | Item | In the model | In the filing | Where |
|---|---|---|---|---|
| 1 | Cash, 30 September 2026, with restricted cash | 272.228 | 271.368 + 0.860 = 272.228 | 10-Q, balance sheet |
| 2 | Shares, 29 October 2026 | 51.349796 | 51,349,796 | 10-Q, cover |
| 3 | Options, average strike | 10.907 at $20.98 | 10,907,212 at $20.98. My two groups give 2.20 x 9.46 + 8.707 x 23.89 = 10.907 x 20.98 | 10-Q, share pay note |
| 4 | Revenue, nine months 2026 | 52.714 | 52,714 thousand | 10-Q |
| 5 | Research and office cost, third quarter | 8.427 and 10.594 | 8,427 and 10,594 thousand | 10-Q |
| 6 | Pay in shares, third quarter | 6.408 | 6,408 thousand | 10-Q |
| 7 | Equity and total assets | 268.837 and 283.520 | 268,837 and 283,520 thousand | 10-Q |
| 8 | Left from Roche | 290, 155 and 175 | "up to $290.0 million", "up to $155.0 million", "up to $175.0 million" | 10-Q, note 7 |
| 9 | Left from Novo | 1,080, no royalty | Up to $1.08 billion in one-time payments tied to worldwide yearly sales. No royalty described | 10-Q, note 7 |
| 10 | Cash held in the US | 237.5 | "$237.5 million ... considered permanently reinvested" | 10-Q, liquidity section |

Items 1 to 7 were read from the tagged data that the SEC publishes. Items 8 to 10 were read through a page-reading tool on 25 December 2026. Bristol: up to 187.5 for regulatory steps and up to 375.0 for sales steps, same note.

History: three years and nine quarters rebuild to the cent on the Hist8 tab. No line was plugged by me.

## Changes after the first run

First run: weighted value $4.04, start range $3.46 to $4.61 without the big idea. The word was "too dear" on price, and Watch only through the 2029 result. It is the same now.

| Change | Reason that holds either way | Weighted value |
|---|---|---|
| Middle Parkinson's launch: 13% to 16% of patients | Leqembi and Kisunla are still growing fast, so their sales today are below their peak | 4.04 to 4.19 |
| A route in which the board sells the whole company | Two of four royalty shells ended that way. Leaving it out assumed that the board never takes its best route | 4.19 to 4.36 |
| After a double failure the shares trade at 77% of net cash | The house rule asks for the record of failed companies. I had counted only the last payout in 2031. Twelve companies with $100M or more of net cash, average 77%, middle 71% | 4.36 to 4.51 |

All three went up. I looked for the opposite kind of error too: costs that are too low, odds used twice, a claim counted after a sale. I found none that I could source. With the big idea at 1%, the value is $4.85 and the range $4.03 to $5.37.

## Second calculation

`independent_check.py` works from `inputs.py` alone in plain Python. It matches the workbook in every case and on all three points of the start range. It also writes the what-if table.

## After the review: inputs written before the rerun

Three of these inputs changed again on 26 December: the share bought, the cost after a win and the big idea. See the last section.

Written 25 December 2026, after `data/skeptic_raw.md` and before any new value. All of these go in together, and the model runs once.

| Input | Was | Now | Evidence |
|---|---|---|---|
| Parkinson's trial wins | 27% | 32% | Prasinezumab's own two trials leave the class record: 0 of 3 others. The same rule of thumb as for the heart drug (half a win over four trials) gives a prior chance of 12.5%. That fixes the spread of my doubt at 0.106 instead of 0.10. The sums then give 30% for everyone in PADOVA and 35% for the levodopa group, middle 32%. The 4-of-17 record (24%) is now a check, not half of the answer: PADOVA's miss was in both. Range shown: 20% to 40% |
| Size odds, Parkinson's | 3, 4, 1 of 8 | 5, 4, 3 of 12 | The FDA's own file of all 465 new drugs of its drug centre, 2015 to 2024. Rule: label covers adults; a disease of brain or spinal cord that gets steadily worse; the main trial's main goal was that worsening over at least 24 weeks, or the marker accepted for it. Size is what a drug has sold: its best year, or its latest quarter times four. No forecast in any row. Added: Spinraza (large), Evrysdi (large), Mayzent (small), Miplyffa (small). Out: relapse drugs for multiple sclerosis and NMOSD, muscle disease, nerve amyloid, children-only drugs, drugs for symptoms, Aqneursa (12-week trial). Growth is counted once: my middle launch of $1.2bn is 1.7 times what the four middle drugs sell now |
| Cost after a win | 25 a year | 55 a year (2026 dollars) | 18 US-listed companies whose drug a partner sells. Cash cost in the three years after approval against the year before: middle 1.27 times. 48 x 1.27 = 61 in about 2031, 55 in 2026 dollars. No case for a fall to half |
| Buyer's yearly return, drug approved | none (75% of my own value) | 10% | Royalty Pharma: target "high-single to low-double-digit", since 2020 "low double-digit". Middle of 8% to 12% |
| Buyer's yearly return, drug untested | 8% | 12.5%, range 10% to 15% | Royalty Pharma says "teens". It does not say whether that is after the odds of failure. Its notes speak of analyst sales, and its 10-K says it cannot separate the odds in those. It says "the range of commercial scenarios we model supports returns in the teens". 90% of its bets were approved. If 15% is what it earns when the drug works, the return after odds is less. No buyer asks less for an untested drug than the 10% for an approved one. So 10% to 15% |
| After a win: company sold whole within three years | none | 7% | All companies worth less than $5bn whose drug, new in the FDA file 2015 to 2023, is sold in the US by a partner: 30. Two were bought within three years (Acceleron, Cidara), both for another drug |
| After a win: company goes on | alone to 2042, or 75% of my value | the better of (a) alone to 2042, (b) it sells the claim to a buyer who asks 10%, and its shares fetch 77% of the cash | The same 77% as after a loss. At least 6 of the 30 sold the claim within three years (Zealand, Agios, PTC, AnaptysBio, MacroGenics, Arbutus) |
| If the board stops early, it sells the whole company | 50% | cut | No list supports it. Of the five boards on the BIOA list that stopped with cash left, three were bought for cash plus a paper right to later money, and two merged. So all early stops now pay 71% of the cash and leave holders 85% of the claims. Jounce holders kept 80%, HilleVax holders 90%. A sale stays as a what-if |
| Big idea | 1% | 2% | Same chain, new list: 28% for approval x 3 of 12 large x 1 of 3 as large as Ocrevus = 2.3% |
| Unchanged | | | 20% + 20% for the board, 77% after a failure, heart odds 38% and sizes, tax, 11%, case odds by the same formula, all costs to 2030 |

**Roche licence.** The agreement of 11 December 2013 is public with the numbers blacked out (exhibit 10.4 to the 10-K/A for 2013). Royalties run country by country, from the first sale to the last of three events. All three are hidden. They fall in two steps: one on a hidden event, one when a copy arrives. There is a floor, also hidden. Both sides share payments to third parties. The amendment of June 2018 shows no change to royalties. So 2042 and no cut stay as the main case, and the flip table shows an end in 2036 and a cut of a fifth.

**Rival results.** If amlenetug fails, the class is 0 of 4 and the sums give 26%. For a 25% chance of a win to average back to 32%, a win must mean 51%.

**Checks only.** BioArctic was worth SEK 24.0bn at the end of 2022. Roche pays 8%, 11%, 14% and 16% on Evrysdi, with steps at $500m, $1bn and $2bn, close to my reading here.

### Effects, after the one rerun

Step by step from $4.51: odds 32% +$0.33, launch list +$0.29, cost after a win -$0.15, buyers' price for a win +$0.31, early sale route cut and its 8% buyer gone -$0.17. End: $5.13. The big idea at 2% moves only the ranges: the top from $5.87 to $6.18.

- **Cost after a win.** Under the new rule the claim is sold after every win in the main case, so $40M or $55M a year gives the same $5.13. That is why it does nothing. It matters again only if no buyer pays the 10% price.
- **No input was changed after the result was seen.** One line was added for the Base statements only: a yearly cost of $25M, because lump sums cannot carry $55M. It does not touch the value.

## The second follow-up: inputs written before the rerun

Written 26 December 2026, before any new value. Two inputs had weak support: the share of companies bought after a win, and the odds of the big idea. All changes go in together, and the model runs once.

**The list of companies whose drug a partner sells.** In the first version the partner and the outcome of 19 of the 30 rows came from my own knowledge. I looked up all 30. Each now has a link, its date, the FDA date and, if there was one, the date the deal was agreed. No row had to go.

- **The rule was not applied in full.** I had written "all" companies. On a second pass through the FDA file I found 11 more that fit: Sage, Cassiopea, Infinity, Athenex, HUTCHMED, Neuren, Hanmi, Ligand, Idorsia, Cosmo and TaiMed. They are in, from sources only. The list now says "every one I found".
- **Three years, one way for all.** A company counts as bought if the deal was agreed no later than three years after the FDA date of the drug. The sheet works this out from the two dates. For every other row the source shows the company on its own, or insolvent, and is dated after the three years. ImmunoGen (3.7 years), Cara (3.3), Paratek (4.7), MorphoSys (6.6) and Theravance (7.6) were bought or merged later, so they do not count. Athenex went insolvent inside the three years and was sold in parts, so it does not count.
- **Left out.** Junshi was worth HK$39.6bn at the end of 2023, just over $5bn. I could not source the size or the terms for Richter, Nippon Shinyaku, Daewoong and Yifan. All five were still on their own, so leaving them out lifts the share a little: with them it is 4 of 46, or 9%. The note on Emisphere had no source and is gone.
- **Size.** For 22 companies with SEC accounts the value of the freely held shares near the approval was under $5bn. For nine others a market page shows less than $5bn at the end of 2021 to 2023, in four cases some years after the approval. BioArctic was worth SEK 24.0bn at the end of 2022. For the other nine I found no figure.

| Input | Was | Now | Evidence |
|---|---|---|---|
| Whole company bought within three years of a win | 7% (2 of 30) | 10% (4 of 41) | Acceleron, bought by Merck, agreed 30 September 2021. Cidara, Merck, 14 November 2025. Sage, Supernus, 16 June 2025. Cassiopea, by its largest holder Cosmo, 4 October 2021. Merck wanted another drug both times. Supernus and Cosmo wanted the drug on this list |
| Sold all or part of the claim within three years | "at least 6 of 30" | 7 of 41 | Infinity is the seventh. Idorsia gave its claim up in a swap and is not counted |
| Yearly cost after a win | 55 | 48 | Same list, same rule. Four of the new companies file full US accounts: Sage 0.79, Athenex 0.79, Ligand 0.75, Infinity 0.99. The middle of 22 is 1.10 times, not 1.27. 1.10 x 43.5 = 48 |
| Big idea | 2% | 1% | The chain below gives 0.9% |

**The big idea, step by step.** It needs all of these.

| Step | Chance | Why | So far |
|---|---|---|---|
| PARAISO wins | 32% | Record tab, A | 32% |
| The drug is approved | 87% | Rate after a won final trial | 28% |
| The launch is large | 3 in 12 | Record tab, D | 6.9% |
| It is as large as this | 1 in 3 | Of the three large drugs only Ocrevus sells this much | 2.3% |
| The board has not stopped before the result | 80% | The same input as in the cases | 1.8% |
| Holders still own the company and the claim in 2037 | 48% | 11 of 41 were bought or sold the claim within three years, so 73% kept both. The same pace over the seven years to 2037 gives 48% | 0.9% |

I use 1%. The 2% stopped at the fourth step. "The list holds more large launches" was not enough to double the odds. Two doubts are not in the chain, because no list gives them a number: the end of the royalty is secret, and copies could come sooner.

**A wider search for rows without a source.** `inputs.py`, `research.md`, the memo and the workbook have no other row from my own knowledge. Repairs: Aduhelm now links to Biogen's release of 31 January 2024. Each cost ratio links to the company's SEC data. That the relapse drugs for multiple sclerosis (Zeposia, Briumvi, Zinbryta) fall outside the launch rule is now checked: their main trials counted relapses.

### Effects, after the one rerun

| Change | Weighted value | Top of the start range | The same without the big idea |
|---|---|---|---|
| Before | 5.13 | 6.18 | 5.57 |
| Bought after a win: 7% to 10% | +0.03 | +0.03 | +0.03 |
| Cost after a win: 55 to 48 | 0.00 | +0.03 | +0.03 |
| Big idea: 2% to 1% | none | -0.30 | none |
| Now | 5.16 | 5.94 | 5.63 |

No input was changed after the result was seen.
