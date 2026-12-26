# uniQure: inputs, where they come from, and checks

## 1. Inputs, written down before the first run (2026-12-26 08:00 UTC)

No value had been worked out with these inputs when I wrote them. The researcher's rough sum (fair value $19.94) was known to me. I did not start from its patient counts.

**What is judgment and what is not**

| Input | Value | Kind | Why |
|---|---|---|---|
| Approved by 1 May 2027 | 60% | Judgment on a count | 20 of 27 gene therapies passed first time. With an outside comparison group 4 of 6. Adding Biohaven's troriluzole, refused in November 2025 over just such a comparison, 4 of 7 (57%). Range 45% to 75%. Same as the ClearPoint sum |
| Refusal turns into an approval in 2030 | 5 of 40 | Judgment | 6 of 7 refused gene therapies were approved later, but four of those were about manufacturing. Here a blinded sham trial would come first |
| After approval: few, middling, wide use | 35% / 45% / 20% | Judgment on a list | Eight one-time therapies for pools above about 1,000 US patients: best year above $1.3B one (Zolgensma), $0.3B to $1.3B two (Elevidys, Casgevy), below that five (Zynteglo, Lyfgenia, Hemgenix, Roctavian, Beqvez). That is 63 / 25 / 12. Of the five without a good older drug: two, two and one, or 40 / 40 / 20. Huntington has no older drug that slows it, so I start from the five, and move five points from few to middling because the pool is the largest |
| US people with symptoms | 40,000 | Company | 10-K 2025 |
| New US cases a year | 2,000 | Judgment | Between two regional rates that give 1,300 and 4,100 |
| Early enough | 25% / 33% / 40% | Between sources | Early stage: 23% on Medicare and Medicaid, 54% with an employer plan |
| Fit for the operation | 31% / 45% / 55% | 31% is reported | 44 of 144 people screened got into the first trial |
| Say yes | 10% / 25% / 40% | **Judgment, no source** | A survey of 87 people: willingness falls with each more invasive route, but stays positive for brain injection. It gives no percentage in the text. Hemgenix treated about 100 people in 3.7 years |
| People who leave the early stage each year | 15% | Worked out | 2,000 new cases a year keep a group of about 13,200 (33% of 40,000) steady only if 15% leave |
| Hospitals | 15, 30 and 40 at most | Company for the first two | About 15 ready at launch, perhaps 25 to 30 later |
| Operations per hospital a year | 6, 15 and 28 at most | **Judgment** | One takes 12 to 18 hours, so a team can do one a day. Yale's large center does just over 50 shorter brain-implant operations a year |
| Net US price | $1.5M / $1.85M / $2.0M | Judgment | List prices $2.1M to $4M, discounts 19% to mid-20s. One broker guesses $1.7M |
| Patients lost to pills | 13% in 2031, 38% from 2034 in the middle | **Judgment** | Votoplam reports in April 2030. An agency that accepts an outside comparison here may accept it for a pill too, so a little starts in 2029 |
| Confirming trial wins / approval lost | 65% / 20% in the middle | Judgment on a count | Of all fast approvals to 2021, 12% were withdrawn. Outside cancer 4 of 57. Those had stronger data on average, so I go higher |
| Trial cost | $130M over seven years | **Judgment** | 192 people, two in three operated on |
| Making it, and royalties | 18%, 28% if few patients | Judgment | Cold Spring Harbor gets a single-digit royalty |
| Selling and office, research | see inputs.py | Judgment | 2026 run rate about 90 and 140. Eight analysts expect a loss of $2.87 a share for 2027, about 207 in all |
| Discount rate | 11%, tested at 9% and 13% | House rule | The same for every one-drug company here. The rough sum used 12% |
| Tax | 25.8%, losses cover half of a year's profit | Reported / Dutch rule as used in the rough sum | |
| Cash at the end of 2026 | 720.4 | 768.4 less a quarter like the last | 10-Q |
| After a final no | 0.80 of cash less debt | Record | Twelve failed drug firms: middle 0.71, average 0.77. A longer list of 48: 0.87 and 0.94. Same figure as for Scribe |
| Share sale after approval | $250M, 6% under the market | Own record | $45.50 in June 2026 against $48.16 on the news. The market price that day is worked out from today's price: what is left after 40% odds of a refusal |
| Buyer within two years of approval | 22%, no premium | House rule | Saves a quarter of selling cost and 40% of research cost |
| Other drugs | $40M / $80M / $120M | Judgment | Six people with mixed results in epilepsy; Fabry paused for two liver signals. UCB paid $650M for a later-stage epilepsy cell therapy |
| Big idea | 1.5% | Judgment in three steps | Approved with wide use (12%), and the drug also works before symptoms and in most new patients, and brain gene therapy works in epilepsy (together 12%) |

## 2. What I changed after seeing a result

Every version is listed, including the one I took back.

| Run (26 December 2026, UTC) | Bear | Base | Bull | Fair value | Start-buying range | Word |
|---|---|---|---|---|---|---|
| 1. Inputs as first written (08:01) | $4.61 | $10.78 | $38.27 | $12.03 | $9.36 to $12.49 | Avoid |
| 2. With cost caps, taken back (08:02) | $5.36 | $16.76 | $44.26 | $15.04 | $12.03 to $16.04 | Watch |
| 3. Final (08:03) | $5.31 | $11.37 | $38.27 | $12.60 | $9.92 to $13.23 | Avoid |

**Run 2 is not used.** After seeing run 1, I capped selling cost at 30% of sales and research at 10% from 2033. I had chosen both percentages after seeing a value. Alone they lifted fair value by about $2.20 and turned Avoid into Watch. That is tuning, so I took them out. After the review they are gone for good, and section 6 replaces them.

**What run 3 keeps.** Three repairs that need no chosen percentage. I fixed their form before I worked out their effect. Together they add $0.57.

| Repair | Why | Effect if undone |
|---|---|---|
| No operating loss from 2033 | Run 1 lost money for ever with over $700M in the bank | $12.60 to $12.50 |
| Few patients: the board stops at the end of 2029, and the shares are then worth 0.80 of cash less debt | Run 1 went on losing money until 2045. The guide asks for a wind-down here. The year is my judgment: 2028 gives $12.83, 2031 gives $12.34 | about -$0.3 |
| A late approval is never worth less than winding down | Run 1 had the board choose the worse of two paths | about -$0.1 |

The low end of the buying range also now follows the house rule (the lower of the 13% value and three quarters of the top).

No patient count, price, cost, odds or launch input from section 1 was changed at any point.

## 3. Spot checks against filings (26 December 2026)

| Number | Used | Source shows | OK |
|---|---|---|---|
| Cash, bonds due within a year, bonds due later, 30 September 2026 | 768.4 | 98.442 + 570.021 + 99.967 = 768.430 | Yes |
| Research cost, nine months 2026 | 98.7 | 98.657 | Yes |
| Selling and office cost, nine months | 61.4 | 61.353 | Yes |
| Cash used in operations, nine months | 114.6 | 114.646 | Yes |
| Net loss, nine months | 195.8 | 195.811 | Yes |
| Stock pay, nine months | 15.6 | 15.552 | Yes |
| Equity and total assets | 294.7, 940.6 | 294.653, 940.551 | Yes |
| Research cost, 2025 | 140.7 | 140.673 | Yes |
| Common shares, 2 November 2026 | 70.139M | 70,138,860 | Yes |
| Options and price; restricted; performance units | 4.899M at $16.14; 2.535M; 0.029M | 4,898,890 at $16.14; 2,535,055; 28,750 (note page R15, opened) | Yes |
| Hercules loan | 50 | "$50.0 million" (R12, opened). The extra $100M can be drawn from 15 June to 30 September 2027 | Yes |
| Genezen note and shares | 31.5 on the books | Other long-term investments 31.539 | Yes |
| Confirming trial | 192 people, December 2032, not yet recruiting | Registry record, last posted 22 December 2026, opened | Yes |
| Price | $19.09 | Close of 24 December 2026, price file | Yes |

First group: data.sec.gov company facts, 10-Q filed 4 November 2026 and 10-K filed 2 March 2026.

**The two debt warnings in the build.** The tag LongTermDebt shows 66.0 (2024) and 71.9 (2025). My reading is that these are the table of future payments with interest. The loan itself is $50.0M, and the balance sheet shows 51.3 and 49.7. The model uses the balance sheet.

**History fix.** The shared reader leaves out bonds held to maturity, which are most of the cash. model.py moves them into cash. The cash line also holds $1.5M of restricted cash.

## 4. Facts I added to the research

| Fact | Source |
|---|---|
| 278 fast approvals from 1992 to 2021: 139 confirmed, 32 withdrawn (12%) | pmc.ncbi.nlm.nih.gov/articles/PMC9332089 |
| Outside cancer: 57 uses, 43 confirmed, 4 withdrawn | pmc.ncbi.nlm.nih.gov/articles/PMC9463606 |
| Yale: more than 50 brain-implant operations a year, "one of the highest-volume" in its area (January 2019) | yalemedicine.org, story on deep brain stimulation |
| Survey of 87 people: less will to accept more invasive treatment, no percentage in the text | pmc.ncbi.nlm.nih.gov/articles/PMC6398921 |
| Biohaven's troriluzole refused, November 2025: bias, design, a larger effect needed. By the company's account | neurologylive.com/view/fda-issues-complete-response-letter-spinocerebellar-ataxia-agent-troriluzole (5 November 2025) |
| The FDA took it back, decision due in the first quarter of 2027, advisers to meet | neurologylive.com/view/fda-accepts-troriluzole-nda-resubmission-spinocerebellar-ataxia (22 October 2026) |
| Hemophilia gene therapies: weak uptake, Pfizer withdrew Beqvez, BioMarin wants to sell Roctavian | biopharmadive.com/news/hemophilia-gene-therapy-market-biomarin-csl-pfizer/807128 (5 December 2025) |
| Share prices around refusals (Odds tab, section E) | Daily closes from FMP. Shares and cash from data.sec.gov company facts |

I learned of the new Biohaven date after the final run. I left the odds at 60%, because it points both ways.

data/processed/events.csv holds the researcher's earlier ranges for the FDA date. Mine replace them (event.json).

## 5. Does it fit the ClearPoint sum?

The odds of approval match (60%). Since that sum was updated on 26 December the patients nearly match too. In 2031 it has 80, 450 and 1,100. I have 90, 455 (420 in the US, 35 abroad) and 1,130 (988 and 142). After a yes it splits the 60 points 18 / 29 / 13, and so do I. The two were lined up through the same review, so this is agreement and not a second proof. Its first version had 600 and 1,500. I did not edit that folder.

## 6. After the review: rules fixed before the second model run (08:24 UTC, 26 December 2026)

I had read the review, so I knew that items 1 to 3 would lift the value. I set each rule from its source and wrote it here before any run. One run follows, and its word stands.

**1. Late costs.** Reported accounts (data.sec.gov company facts, read 26 December 2026):

| Company | Year | Sales, $M | Selling and office | Research |
|---|---|---|---|---|
| Krystal, a gene therapy gel (10-K filed 17 February 2026) | 2025 | 389.1 | 146.7 = 37.7% | 58.0 = 14.9% |
| Krystal (10-Q filed 2 November 2026) | nine months 2026 | 362.9 | 114.6 = 31.6% | 44.7 = 12.3% |
| Sarepta, seller of Elevidys | 2025 | 2,198.2 | 491.7 = 22.4% | not used |
| PTC, seller of Kebilidi | 2024 | 806.8 | 300.9 = 37.3% | 534.5 = 66% |
| Ultragenyx, very costly rare-disease drugs | 2025 | 673.0 | 349.0 = 51.9% | 750.0 = 111% |
| bluebird, three one-time therapies | 2024 | 83.8 | 167.9 = 200% | 94.3 = 113% |

- **Rule:** a company moves to a mature seller's shares three years after its sales first pass Krystal's 2025 sales ($389M), and not before 2032. Until then my launch costs stand.
- **Selling share:** Krystal's 37.7% up to $389M of sales, falling in a straight line to Sarepta's 22.4% at $2,198M. Bigger sellers spend a smaller share. **Research share:** Krystal's 14.9%.
- It replaces my path in both directions, also where it costs more. The weak case never passes $389M, so it never gets there. bluebird shows why.
- I use the full audited year, not the lower 2026 shares. Krystal's gel is given outside hospital again and again, so it may be easier to sell. PTC and Ultragenyx spend far more on research because they build many drugs. Both are tested.
- The three-year wait is my judgment. The withdrawn cap (30% and 10%) is gone.

**2. Pills.** Patients treated = the lower of what hospitals can do and 60% of the people waiting who do not take a pill. Before, pills also emptied operating rooms while people waited.

**3. Launch list.** The reviewer is right that Zolgensma had an older rival, Spinraza. But their count needs care. "No older drug", taken literally, drops Zolgensma and leaves sickle cell and Duchenne middling and beta thalassemia few: 33 / 67 / 0. The count holds under a better rule. A therapy that did well against a rival would have done at least as well without one, so it stays. A therapy that did poorly against a good rival tells us nothing about a disease with none, so hemophilia goes. Counting each disease once, that gives spinal muscular atrophy good, Duchenne and sickle cell middling, beta thalassemia few: **25 / 50 / 25**. Four diseases, none with brain surgery. With both hemophilias in as few it is 50 / 33 / 17. I use the reviewer's **30 / 48 / 22**, a small step from the first count toward the second. All are tested.

**Kept:** approval odds, 11%, 0.80 after a refusal, the share sale, the stop at the end of 2029, 25% who say yes, at most 15 operations a hospital, prices, big idea at 1.5%.

## 7. Runs after the review, and one correction

| Run (26 December 2026) | Bear | Base | Bull | Fair value | Start-buying range | Top after a yes | Word |
|---|---|---|---|---|---|---|---|
| 3. Before the review | $5.31 | $11.37 | $38.27 | $12.60 | $9.92 to $13.23 | $18.12 | Avoid |
| 4. Rules of section 6 as written | $5.46 | $15.16 | $42.46 | $14.98 | $11.90 to $15.87 | $22.31 | Watch |
| 5. Wait of four years, not three | $5.46 | $15.03 | $42.57 | $14.96 | $11.88 to $15.84 | $22.29 | Watch |
| **6. Final** | $5.46 | $15.03 | $42.46 | $14.94 | $11.86 to $15.82 | $22.26 | **Watch** |

**It was meant to be one run. It took three.** The middle case has to reach a mature seller's costs later than the good one. In run 4 both got there in 2032, because the middle case passes Krystal's yearly sales by less than 1% in 2029 and the good case just misses them in 2028. Run 5 only moved both to 2033. The final rule adds a second sign of scale: total sales since launch must also reach Krystal's $730.3M (50.7 + 290.5 + 389.1, 2023 to 2025). The wait is three years again. The good case gets there in 2032, the middle one in 2033, a late approval in 2036, the weak one never while it runs. I saw a value before each fix. Both fixes lowered it slightly, and the word was the same in all three runs.

**How I came to 30 / 48 / 22.** It is the point halfway between 35 / 45 / 20 and the corrected 25 / 50 / 25. Section 6 words this badly.

**What each change adds, with the others in place**

| Change | Fair value | Top after a yes |
|---|---|---|
| Late costs from real sellers | +$1.54 | +$2.75 |
| Odds of use 30 / 48 / 22 | +$0.69 | +$1.21 |
| Pills inside the limit of the hospitals | +$0.35 | +$0.46 |
| Undo all three | back to $12.60 | back to $18.12 |

**Patients never exceed the pool.** Checked for every year in Excel, and once in plain Python.

| | Few | Middling | Wide |
|---|---|---|---|
| Early, fit and willing at launch | 310 | 1,485 | 3,520 |
| New ones each year | 62 | 225 | 440 |
| Treated in the US by the end of 2031 | 296 | 1,029 | 2,414 |
| Highest share of those waiting treated in one year | 44% | 47% | 54% |

In the few case the board stops at the end of 2029, so later patients do not count in the value.

**Sources added**

| Fact | Source and state |
|---|---|
| Krystal 2025: sales 389.1, selling and office 146.7, research 58.0, operating profit 161.3 | Release of 17 February 2026, opened at biospace.com. Same figures in the company facts, 10-K 0001711279-26-000016 |
| Krystal's gel can be applied by a caregiver or the patient, and repeated | Same release |
| Sarepta, PTC, Ultragenyx, bluebird | data.sec.gov company facts, annual reports. I did not open the reports. Sarepta's is total revenue with partner income. I show PTC for 2024 because 2025 holds an unusual jump in revenue |
| More than 15 hospitals, "Could it be 30? Could it be 25?"; "two a week to one a month, and it varies center to center"; limited by hospitals and not by demand | uniQure call, 4 November 2026: stockanalysis.com/stocks/qure/transcripts/718303-q3-2026, opened. **The Webull link in research.md is ClearPoint's call and does not hold this** |
| About 6,000 first patients, 30% of about 20,000 diagnosed; Leerink's guess of $1.7M in the US and $1.0M in Europe | GEN, 28 September 2025. Read in a reprint at healsecurity.com, not on GEN's own page |
| Deramiocel refused about 20 November 2026 by the biologics center, after a 9 to 3 vote in July | neurologylive.com/view/fda-issues-second-complete-response-letter-deramiocel-dmd, opened |
| Spinraza: more than 10,000 people by 31 December 2019, all countries, trials included | Biogen release, April 2020. **Search extract only.** Biogen's site refused the page |
| Hemophilia: weak uptake, good other drugs | biopharmadive.com, 5 December 2025, opened |

The reviewer's own numbers for epilepsy surgery, Elevidys patients and Zolgensma patients are search extracts. I do not use them.
