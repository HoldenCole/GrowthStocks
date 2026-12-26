# Tempus AI (TEM) research dossier

CIK 1717115. As of 26 December 2026. Price $66.57 (24 December close). December year-end. USD millions unless stated.
Labels: **R** reported, **G** company guidance or target, **C** analysts, **I** my inference. "Secondary" = transcript, press or data vendor. "Search extract" = I saw the text in search results, not the page, so check it before use.
Terms: "relapse test" = a blood test for cancer that is coming back (MRD). "Profiling" = reading a tumor's genes to pick a drug (CGP). "New basis" = since Q1 2026 the inherited-risk test xG sits in hereditary, not oncology.
Tables: [sales](processed/sales_by_line.csv), [volumes and prices](processed/volumes_prices.csv), [purchases](processed/purchases.csv), [shares](processed/share_count.csv), [debt](processed/debt.csv), [events](processed/events.csv), [peers](processed/industry_peers.csv), [past growth record](processed/growth_record.csv), [all facts](processed/facts.csv). The sum is in [rough_sum.md](rough_sum.md).

## Ten facts that matter most for valuation

1. **Growth is now almost all its own: 23% in Q3 2026.** By line: oncology tests +28%, data and applications +33%, hereditary tests +3%. The 83% growth of 2025 was largely the Ambry purchase; without it 2025 grew about 30%. (R, I) [Q3 release][q3r], [Q3 letter][l3]
2. **Oncology growth is volume, not price.** Tests rose 32%. The average price fell about 3%, because cheap relapse tests are mixed in. Without them the price was $1,880, up from $1,820 in Q1. (R, I) [Q3 letter][l3], [Q1 letter][l1]
3. **A dated price rise is close.** From 1 January 2027 Medicare pays $4,500 for all tissue DNA tests, against $2,923 for the older version. The company puts this at about $200 a test and $80 in 2027. An approved xF blood test would add $550 a test and $250 to $300 a year. Together: about $400 in 2028. (G) [Q3 letter][l3], [Q2 letter][l2], [Q3 call][tr] (secondary)
4. **The second half of that rise is not in hand.** It needs an FDA approval, hoped for in H2 2027, and assumes $7,500. Guardant's approved blood test had a first price of $5,000. (G, R) [Medicare list][cms]
5. **The Personalis purchase changed the balance sheet after the last accounts.** It closed on 1 December. Net debt is now about $1.2B, not the $582 in our quick sum. The full share count is about 209M. (I) [closing 8-K][close], [loan 8-K][ares]
6. **Personalis will lose money for years on the company's own plan.** It shows sales of $457 in 2031 and the first real profit in 2032. The price was about $1.5B net. (G) [merger papers][s4]
7. **Two big data renewals came at the same or lower yearly money.** AstraZeneca: at least $220 over about five years before, now $200 over five. Recursion: $42 a year before, now $14, for fewer records. (R) [AstraZeneca 8-K][az], [Recursion 8-K][rx]
8. **But the committed data backlog grew 48% in nine months, to $514.** Sales to customers other than Pathos and SB Tempus rose 71% in Q3. (R, I) [Q3 10-Q][q3q]
9. **It is not yet profitable in the plain sense.** Q3 adjusted EBITDA was +$25.6. The operating loss was $56.9 and stock pay $48.1. Cash from operations was +$9.2 in Q3 and -$71.6 in nine months. (R) [Q3 release][q3r]
10. **The founder holds 57.9% of votes, sells steadily, and sits on both sides of the Pathos deals.** (R) [proxy][px], [Form 4][f4], [Q3 10-Q][q3q]

## MISSING

| Item | What I tried |
|---|---|
| Exact Tempus shares issued for Personalis | Closing 8-K, S-8, final prospectus. My 14.45M comes from the share counts (I); first exact number is due in the 10-K |
| Exercise prices of 5.53M Personalis options | S-8 gives only the formula; the prospectus text I reached gives none |
| Accounts of the two companies combined after the loan | Not published yet |
| Share of private insurers that cover each test | Letters, transcripts, press. Only that about 55% of oncology tests done in 2023 and 2024 were paid |
| Recurring share of data sales, renewal rate by contract, end dates | Not disclosed. Only backlog, total contract value and net retention |
| Value of the Merck data deal (March 2026) | Press release gives none |
| Sales and profit from software and algorithms | Company says not material. "Next" sales are the closest line |
| Foundation Medicine sales; Abbott's Oncotype sales | Roche and Abbott do not split them out |
| Operating profit by line | Company reports one segment |
| Final 2027 Medicare price file; signing of H.R. 2290 | I opened no page that needs an AMA license. Signing not found |
| Limits on the use of tax losses after ownership changes | Tax note does not mention any |
| Rulings in the genetic-privacy case; size of claims | No ruling found |
| Last part of the 2025 10-K, legal item | Page text was cut. The Q3 10-Q note reports no material matter |

## A. Sales and gross profit by line

| | 2023 | 2024 | 2025 | 9M 2025 | 9M 2026 |
|---|---|---|---|---|---|
| Total | 531.8 | 693.4 | 1,271.8 | 904.6 | 1,142.1 |
| Diagnostics | 363.0 | 451.7 | 955.4 | 688.5 | 853.9 |
| Data and applications | 168.8 | 241.6 | 316.4 | 216.1 | 288.2 |
| of which data licensing ("Insights") | 117.6 | 186.8 | 257.7 | 175.7 | 237.9 |
| of which trial matching | 45.6 | 42.4 | 38.5 | 28.7 | 28.5 |
| of which "Next" (software for hospitals) | 5.1 | 12.3 | 20.1 | 11.6 | 21.6 |

R. [2025 10-K note][k14], [Q3 10-Q note][q3n]. 2024 data sales include a one-time $16.3 from the AstraZeneca warrant. [Q4 2024 release][q424]

| Quarter | Total | Diagnostics | Data and apps | Oncology tests | Hereditary | Diagnostics gross margin | Data gross margin | Adj. EBITDA |
|---|---|---|---|---|---|---|---|---|
| Q4 2024 | 200.7 | 120.4 | 80.2 | | | | | -7.8 |
| Q1 2025 | 255.7 | 193.8 | 61.9 | 113 (I) | 66.7 | 56% | 75% | -16.2 |
| Q2 2025 | 314.6 | 241.8 | 72.8 | 128.5 (I) | 102.0 | 59% | 73% | -5.6 |
| Q3 2025 | 334.2 | 252.9 | 81.3 | 134.5 (I) | 107.6 | 61.0% | 68.5% | 1.5 |
| Q4 2025 | 367.2 | 266.9 | 100.4 | 154 (I, old basis) | 99.4 (old basis) | 61% | 74% | 12.9 |
| Q1 2026 | 348.1 | 261.1 | 87.0 | 147 (I) | 100.0 | 61% | 71% | -2.8 |
| Q2 2026 | 382.5 | 289.3 | 93.2 | 166.0 | 107.4 | 63% | 70% | 8.0 |
| Q3 2026 | 411.5 | 303.5 | 108.1 | 172.6 | 111.3 | 62.4% | 71.5% | 25.6 |

R unless marked. Releases: [Q4 24][q424], [Q1 25][q125], [Q2 25][q225], [Q3 25][q325], [Q4 25][q4r], [Q1 26][q1r], [Q2 26][q2r], [Q3 26][q3r].

**Two traps in the company's numbers.**
- In the Q4 2025 and Q1 2026 letters, "oncology revenue" ($167.5 and $161.1) is all diagnostics except hereditary. It holds about $13 to $14 a quarter of other work. Tests times price gives $154 and $147. From Q2 2026 the letters use the narrow figure. (I, checked three ways) [Q4 letter][l4], [Q1 letter][l1]
- The inherited-risk test xG moved to hereditary in Q1 2026. That raised the oncology price by about $100 with no change in business. (R) [Q1 letter][l1]

## B. Drivers

**Question 1, growth without purchases**

| | Q3 2026 against Q3 2025 | Own growth? |
|---|---|---|
| Total | +23% | Yes, nearly all. Ambry is in both periods; Paige, Deep 6 and Center Health are immaterial |
| Oncology tests | +28% (volume +32%, price about -3%) | Yes |
| Profiling only | volume about +22% | Yes |
| Relapse tests | about 12,000, four times a year ago, at about $400 each | Yes, but a sold-on Personalis test until December |
| Hereditary tests | +3% (volume +2%) | Yes. Orders a day were +13% in September and +12% in October |
| Data and applications | +33%; licensing +29% | Yes |

R, I. [Q3 letter][l3], [Q3 10-Q][q3q]. Nine months against the same months with Ambry from 1 January 2025: +21.8% (I). Core growth without Ambry was 33.5% in Q4 2025 and 28.0% in Q3 2025. [Q4 release][q4r], [Q3 2025 release][q325]. **From Q4 2026 on, Personalis will again blur this line.**

**Volumes and prices**

| | Q1 25 | Q2 25 | Q3 25 | Q4 25 | Q1 26 | Q2 26 | Q3 26 |
|---|---|---|---|---|---|---|---|
| Oncology tests, thousand (new basis) | 67.0 | 73.5 | 77.0 | 94.0 old | 85.5 | 96.5 | 101.5 |
| of which relapse | | | 3.0 (I) | 4.7 | 6.5 | 9.0 | 12.0 |
| Average price, $ | | 1,580 old | 1,600 old | 1,640 old | 1,720 | 1,720 | 1,700 |
| Price without relapse tests, $ | | | | | 1,820 | 1,850 | 1,880 |
| Hereditary tests, thousand (new basis) | 123.5 | 138.5 (I) | 140.0 (I) | 125.0 old | 132.5 | 141.5 | 143.0 |
| Hereditary price, $ | | | 790 old | 800 old | 750 | 760 | 780 |

R. Letters: [Q3 25][l325], [Q4 25][l4], [Q1 26][l1], [Q2 26][l2], [Q3 26][l3]. Yearly oncology price: $1,450, $1,510 and $1,600 for 2023 to 2025. [10-K][k25]

**Question 2, the price side**

| Step | Now | New | Effect the company gives | Date | Status |
|---|---|---|---|---|---|
| All tissue DNA tests move to the approved version | $2,923 on part of volume; about 30% was already on the approved version in Q3 2025 | $4,500 | +$200 a test, about $80 in 2027 (was $85 in the Q2 letter) | 1 January 2027 | FDA approval came in May 2026 |
| Blood test xF | about $3,200 | $7,500 assumed | +$550 a test, $250 to $300 a year | FDA decision and price H2 2027 | filed, not approved |
| RNA test xR | | not given | not given | not given | filing in preparation |

G. [Q3 letter][l3], [Q2 letter][l2], [Q3 call][tr] and [September conference][gs] (secondary).

- **How far it goes.** $1,880 today plus $750 is about $2,630 in 2028. That is still below Caris's roughly $3,990 a case (see I). It is a level shift, not yearly price growth. My check: $200 on about 500,000 tests plus $550 on the same is about $375, near the company's $400 (I).
- **Medicare is 26% of oncology tests** and 10% of hereditary ones (2025). So most of the $200 depends on Medicare, and the rest on insurers that follow. [10-K][k25]
- **The price can come down again.** For the first nine months Medicare pays the lab's own list price. After that it pays the middle of what private insurers pay, reset every year. The lab must pay back anything above 130% of that middle. (Search extract: [rule text](https://codes.findlaw.com/cfr/title-42-public-health/cfr-sect-42-414-522/), [MedPAC](https://www.medpac.gov/wp-content/uploads/2024/10/MedPAC_Payment_Basics_25_clinical_lab_FINAL_SEC.pdf)). xT's first period ran 1 July 2024 to 31 March 2025, and it still pays $4,500. [Medicare list][cms], [Q3 letter][l3]
- **First list prices of similar tests:** Guardant360 CDx $5,000 and FoundationOne Liquid CDx $3,500. [Medicare list][cms]. The $7,500 needs a much larger number to hold with private insurers.
- **Private insurers:** about 55% of oncology tests and 50% of hereditary tests done in 2023 and 2024 were paid at all. [10-K][k25]. FDA approval helps this argument. I found no coverage count.

**Question 3, the data business**

| Measure | Value |
|---|---|
| Committed backlog in the accounts | $348.1 (December 2025), $514.0 (September 2026); 44% due in one year, 29% in the second. [10-K][k25], [Q3 10-Q][q3q] |
| Total contract value, with customer options | over $940 (2024), over $1,100 (2025), $350 of it tied to 2026. [Q4 release][q4r] |
| New contracts signed in 2026 to early November | over $550. [Q3 letter][l3] |
| Same customers' spending, year on year | 140% (2024), 126% (2025). [Q4 release][q4r] |
| Customers | about 240 licensees and 19 of the 20 largest drug makers in 2025. Top three = $132.7, or 42% of data sales and 10% of all sales. [10-K][k25] |
| Data gross margin | 67% in 2023, 72% in 2024 (helped by the one-time item) and 72% in 2025, 71.5% in Q3 2026. (I, from sales and costs) |

| Contract | Terms | Yearly money, my reading |
|---|---|---|
| AstraZeneca, old | at least $220, November 2021 to 2026, option to $320 through 2028 | about $44 |
| **AstraZeneca, new (16 Nov 2026)** | $200 over 2027 to 2031; target $40 a year, floor $32, shortfall payable. [8-K][az] | **$40. Renewed, not raised** |
| AstraZeneca and Pathos model (April 2025) | $200 to Tempus over three years, mostly from Pathos; up to half in Pathos shares. Tempus pays Pathos $35. [10-K][k25] | about $67, ends about April 2028 |
| GSK | at least $180 to the end of 2027 ($70 paid in 2022); option of $120 for 2028 to 2030. [10-K][k25] | renewal due in 12 months |
| Bristol Myers and Pathos neurology (Oct 2026) | $137.5 fixed to December 2031, plus up to $55 from Pathos. [8-K][neuro] | about $36 |
| **Recursion (15 Sep 2026)** | $14 a year for three years, at least $4 in cash. It was $42 a year and all payable in shares. Fewer records, and Recursion lost its right to leave. Tempus also pays Recursion $12. [Recursion 8-K][rx] | **a third of the old fee** |

- **Does data earn more over time? Mixed.** For: backlog, more customers, 126% retention, and other-customer sales up 71% in Q3 (nine months: +39%). Against: retention fell from 140%, the gross margin has been flat since 2024, and the two renewals I can price came in flat and lower. The growth comes from new contracts, not from old ones paying more. (I)
- **Pathos:** the founder co-founded it and is its executive chairman. It paid $65.7 of nine-month data sales, up from $41.4. Some was paid in Pathos shares ($17.5). [Q3 10-Q][q3q]. SB Tempus, the SoftBank venture, paid $18.7 in nine months of 2025. Its license ended on 31 March 2026.
- **A hidden asset:** Tempus can buy 23.5M Pathos shares at $0.0125 and carries that right at zero. Pathos raised money at about $3B in October 2026 (secondary). A stake near 12% would be worth up to about $330 to $360, less for ranking below preferred shares (I). [Q3 10-Q][q3q], [Pulse 2](https://pulse2.com/pathos-ai-raises-237-million-series-e-at-3-billion-valuation-to-advance-ai-driven-oncology-pipeline/)

**Question 4, AI company or lab?** Today a lab with a good data business.

| Share of Q3 2026 sales | |
|---|---|
| Lab tests | 74% |
| Data licensing | 22% |
| Trial matching | 2% |
| "Next" software for hospitals | 2.3%, at $9.6 against $3.2 a year earlier |

- Data and applications give 26% of sales and 29% of gross profit (I). The company says its Lens platform and its algorithms are not material. [10-K][k25]
- **FDA-cleared:** heart-tracing algorithms for atrial fibrillation, weak pumping, high lung pressure and valve leaks, and an RNA test kit. [10-K][k25], [releases][q3r]
- **Paid for:** one has a Medicare price, $128.90 for atrial fibrillation since January 2025. Algorithms go with about 45% of genomic tests and are mostly not billed. [Investor day][tid] (secondary)
- **New rule, two-sided:** Medicare created a class for medical software from January 2027. It also moved 14 algorithm-only analyses of lab tests off the lab price list and onto hospital rules, where patients may owe a share. I could not see whether any is a Tempus code. [Reed Smith](https://www.reedsmith.com/our-insights/blogs/health-industry-washington-watch/102o8ks/cms-finalizes-interim-payment-policy-for-software-as-a-medical-service-in-hospita/) (secondary)

## C. Guidance, record and analysts

| Forecast | Said | Came |
|---|---|---|
| 2024 sales | about 700 | 693.4, just short |
| 2024 adjusted EBITDA | about -105 | -104.7 |
| 2025 sales | 1,240, raised to 1,265 | 1,271.8, met |
| 2025 adjusted EBITDA | +5 | **-7.4, missed** |
| 2026 sales | 1,590, now 1,600 to 1,605 | open; Q4 needs about 460, +25% |
| 2026 adjusted EBITDA | about 65 | open; Q4 needs 34 |
| 2026 hereditary growth | high teens | **+5% in Q2, +3% in Q3** |

[Q4 24][q424], [Q4 25][q4r], [Q3 26][q3r], [Q3 letter][l3].

- **Long-term target (May 2026):** about 25% a year for three years and about 30% for data. Two thirds of extra gross profit goes back into spending for three years, then the split turns. [Investor day][tid] (secondary)
- **Analysts, 26 December 2026:** sales of 1,601 / 1,993 / 2,416 / 2,861 / 3,347 for 2026 to 2030 (16, 15, 14, 8 and 12 analysts). EPS -0.05, 0.00, 0.54, 1.53, 2.95. I could not tell whether all include Personalis. FMP, [raw file](raw/fmp_estimates.json). Average target $85.53, range $63 to $120.

## D. Shares, debt and control (question 6)

| Shares, millions | |
|---|---|
| Class A and B outstanding, 29 October 2026 | 182.40 (177.36 + 5.04). [Q3 10-Q][q3q] |
| Issued for Personalis | about 14.45 (I) |
| Tempus stock units | 7.87. [Q3 10-Q][q3q] |
| Personalis units taken over | 1.26. [S-8][s8] |
| Personalis options taken over | 5.53; half counted, strikes MISSING. [S-8][s8] |
| **Full count used** | **208.75, worth $13.9B at $66.57** |
| Notes if converted | 8.91 above $84.19; 6.64 above $69.26 |

I found no Tempus options and no warrants outstanding. $300 of a $500 share-sale program is unused. [Q3 10-Q][q3q]

| Debt | Amount | Terms |
|---|---|---|
| Notes 2030 | 750 | 0.75%, convert at $84.19, capped call to $111.20, callable from 20 July 2028 |
| Notes 2032 | 460 | 0.00%, convert at $69.26, capped call to $98.94, callable from 21 May 2029 |
| Google | 176 | 6%, due 31 December 2030, falls with cloud use, half may be paid in shares |
| Ares loan | 385 | overnight rate + 5.50%, five years; due 91 days before the 2030 notes if they are still there |
| Ares credit line | 115 | overnight rate + 3.75%, fully drawn |
| Cash after closing | about 690 (I) | 637 + Personalis about 160 + 500 drawn - 600 paid - fees |
| **Net debt** | **about 1,200 (I)** | |

[Q3 10-Q][q3q], [loan 8-K][ares], [closing 8-K][close]. The loan has minimum cash and sales tests. Low-coupon notes were partly replaced by a loan that costs close to 10% (I).

- **Control:** Class B has 30 votes. The founder holds 57.9% of votes. The company moved to Nevada in August 2025. B shares convert by about 2044, on departure, or below 10M shares. [Proxy][px]
- **Dealings with the founder's companies:** Pathos (above), an aircraft ($0.5), subleases ($1.0) and Ottimo ($0.25). Pathos's CEO also holds Tempus stock units. [Proxy][px], [Q3 10-Q][q3q]

## E. Purchases

| Company | Closed | Price | Paid with | What it added |
|---|---|---|---|---|
| Ambry (hereditary tests) | 3 Feb 2025 | 692.3 | 375 cash, 4.84M shares | 362.7 of 2025 sales |
| Deep 6 | 11 Mar 2025 | 17.4 | mostly shares | immaterial |
| Paige (digital pathology) | 22 Aug 2025 | 101.5 | mostly shares | immaterial sales, about 5 a quarter of loss |
| Center Health | 7 Aug 2026 | 18.8 | | immaterial |
| **Personalis (relapse test)** | 1 Dec 2026 | about 1,500 net | 600 cash, about 14.45M shares | Q3 sales 25.6 (+77%); nine-month loss 95.5 |

[10-K][k14], [Q3 10-Q][q3q], [closing 8-K][close], [Personalis Q3][psnl].

**Personalis, Tempus's own plan:** sales 115, 172, 242, 333, 457 for 2027 to 2031. Adjusted EBITDA -86, -73, -28, 0, +25. Free cash flow about -403 over the five years. Personalis's own plan was far higher: 1,150 of sales in 2031. [Merger papers][s4]. The 13,157 patient tests it ran in Q3 brought only $4.4, or about $330 each (I). [Personalis Q3][psnl]

## F. Costs, margins and cash (question 5)

| | 2024 | 2025 | 9M 2026 | Q3 2026 |
|---|---|---|---|---|
| Gross margin | 54.9% | 62.7% | 64.4% | 64.8% |
| Adjusted EBITDA | -104.7 | -7.4 | 30.8 | 25.6 |
| Stock pay | | 124.7 | **154.9** | 48.1 |
| Operating profit | | | -217.5 | -56.9 |
| Cash from operations | -189.0 | -218.1 | -71.6 | +9.2 |

[Q3 release][q3r], [Q4 release][q4r]. 

- **The gap between adjusted and real profit:** Q3's $25.6 leaves out stock pay of $48.1 and depreciation. The Q3 net loss of $14.9 was also helped by a $42.8 paper gain on shares it owned.
- **Free cash flow in Q3 was about -$5.5**, after equipment and capitalized software (I). Unpaid cloud bills grew from 41.9 to 69.7 in nine months, which helped cash. [Q3 10-Q][q3q]
- **When does cash turn positive?** Company: Q4 2026, then free cash flow positive in 2027 with Personalis. (G) [Q2 letter][l2], [deal call](https://stockanalysis.com/stocks/tem/transcripts/711009-m-a-announcement/). The new loan adds about $45 to $50 a year of interest (I). I think 2027 is close to zero and 2028 the first clear year.
- Tax losses are worth $332.8 (federal, from 2037 they expire) and $69.6 (states). [Tax note](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/R26.htm)

## G. Concentration

- Medicare: 26% of oncology tests, 10% of hereditary. Three data customers: 10% of all sales in 2025. Illumina is the only sequencer supplier and took 33% of supplier payments. [10-K][k25]

## H. Management and insiders

- Eric Lefkofsky, founder, runs the company. Jim Rogers has been finance chief since 2021. CEO pay was $41.5 in 2025. Pledging is not allowed. [Proxy][px]
- **Insiders sell every quarter and I found no market purchase.** The founder's vehicles sold 1.23M shares for $86.8 between 25 August and 17 December 2026, under a plan adopted on 8 March 2026. (R, my sum of the filings; August may be partial.) [Form 4][f4]

## I. Rivals and market (question 7)

| Q3 2026 | Sales | Growth | Volume | Price evidence | Data |
|---|---|---|---|---|---|
| **Tempus** | 411.5 | +23% | 101,500 oncology, +32% | $1,880 without relapse tests | $108.1 a quarter, the largest I found |
| Caris | 275.4 | +27% | 61,500 cases, +21% | about $3,990 a case; $8,455 Medicare for tissue | drug-company sales guided to about $50 to $60 for the year |
| Guardant | 361.0 | +36% | 117,000 oncology, +58% | $5,000 first price for the approved blood test | not split here |
| Natera | 794.0 | +34% | 339,500 oncology, +61% | $3,500 first price for Signatera | not split here |
| Foundation (Roche) | MISSING | | | $3,500 first price for both main tests | |
| Abbott (Exact Sciences) | 968 cancer tests | +13.8% | | mostly Cologuard | |

Rivals' numbers come from our [Caris dossier](../../CAI/data/research.md) and its sources; prices from the [Medicare list][cms]. Abbott: [Q3 release](https://finviz.com/news/405133/abbott-reports-third-quarter-2026-results-and-reaffirms-full-year-eps-guidance) (search extract).

- **Reading.** Tempus leads in data. It is behind on price: more than half below Caris. That is both its problem and its chance. It is far behind in relapse tests: about 12,000 against Natera's 339,500.
- **Market size.** One broker puts the US relapse-test market at about $20B, with 6% used (secondary, search extract: [Yahoo](https://finance.yahoo.com/sectors/healthcare/articles/natera-stronghold-cancer-recurrence-tests-040100019.html)). I found no sourced size for the health-data market that I would trust.

## J. Best case for and against, and is it a frontier company (question 11)

**For owning it.** It is one of the few companies with both a large lab and a paid data business on top. More than 50M patient records feed 19 of the 20 largest drug makers. Volume grows over 30% without purchases. A known price rise starts in a week, and a second may follow. Committed data backlog rose by half in nine months. If the price rises land and costs grow more slowly, profit could appear fast from 2028.

**Against owning it.** At $13.9B plus $1.2B of debt, it costs about nine times this year's sales for a company with an 18% operating loss. 74% of sales are lab tests sold below rivals' prices. Named data renewals were flat or lower. It bought a relapse test that will lose money to about 2031, far behind Natera, with a loan near 10%. A chairman with a majority of votes is also behind an important data customer. True AI sales are about 2%.

**Frontier?** Partly. Machine reading of tumors plus a very large patient record is frontier work, and drug discovery on that data would be more so. But today's money comes from lab tests. At about $14B it is also past the small end of what this investor wants.

**Question 8, legal and rule risks**

| Matter | Status |
|---|---|
| Material lawsuits, per the company | none reported. [Q3 10-Q][q3q] |
| Genetic privacy (Illinois law), over data that came with Ambry | group cases joined in April 2026; amended complaint 24 August 2026. The law sets $2,500 to $15,000 a violation. No ruling found (search extract: [HIPAA Journal](https://www.hipaajournal.com/tempus-ai-class-action-alawsuit-genetic-data-disclosures/), [case page](https://classlawgroup.com/ambry-genetics-privacy-lawsuit)). **This is aimed at the data business itself** |
| Guardant patent suits, Delaware | survived requests to dismiss in August 2026 (headline only). Tempus's own suit against Guardant ended in early 2026 (search extract) |
| Billing or kickback inquiry | none found in what I could read |
| Short-seller report, 28 May 2025 | A research firm that bet against the stock argued that AI sales were only about 2%, questioned the Pathos and AstraZeneca deal, and pointed to Ambry's billing codes. The company called it hypothetical and inaccurate. A shareholder suit was dropped in November 2025 (secondary) |
| Medicare cuts to lab prices | none through 2027 under a bill passed on 20 December 2026; up to 15% a year for 2028 to 2030. Signing not found. [Policy blog](https://www.discoveriesinhealthpolicy.com/2026/12/congressional-health-extendeers-maybe.html) |

## K. Dated events

Full list: [events.csv](processed/events.csv). The four that matter: 1 January 2027 (new price), late February 2027 (first accounts and guide with Personalis), H2 2027 (blood-test decision and price), end of 2027 (GSK renewal).

## L. The big version, and how often this happens (question 10)

**What five or ten times larger needs** (I; the share count grows and the multiple is stated, see [tests](processed/rough_sum_tests.py)):

| | Value | Sales multiple | Sales needed | Growth a year |
|---|---|---|---|---|
| 5 times in 10 years | $104B | 5.0 | $21B | 29% |
| 10 times in 10 years | $208B | 5.0 | $42B | 38% |
| 5 times in 5 years | $88B | 6.65 | $13B | 51% |

For scale, Tempus, Caris, Guardant, Natera and GRAIL together sell at about $7.5B a year now (Q3 times four, I). So five times needs almost three times the present size of all five. Test volume and the known price rises cannot do it. It would need all of these: profiling as routine care for most cancer patients, a real share of a $20B relapse market, and data sales many times today's, paid by results or by royalties on drugs. No contract I found pays that way yet, apart from the Pathos stake.

**How often do companies this size keep growing above 20%?** From SEC accounts by calendar year, start years 2010 to 2020 ([record](processed/growth_record.csv)):

- Sales of $1.25B to $1.75B: 1,806 company-years with sales five years later. **122, or 7%, averaged 20% a year or more**, purchases included. The middle grew about 5%.
- Growing above 20% in **every** one of the five years: 17 companies in the wider $1.0B to $2.2B group. None is a lab or health-data company.
- Among 16 health names I picked: ICON and Syneos did it through mergers. DexCom did it alone, but sells devices. Veeva, health software, reached 20.0% from $1.1B. Exact Sciences, the closest lab, grew 17% a year from $1.49B. **So no lab, and one health-software company just on the line.**
- Limits: the record leaves out companies that vanished or changed names, some tags are wrong, and my 16 names are a pick, not a full list. Natera and Guardant are too recent to count, and they are the best counter-evidence.
- `screen/frontier/calibration.csv` holds share-price returns after a start value. It has no sales, so it cannot answer this question.

[q3r]: https://www.sec.gov/Archives/edgar/data/1717115/000119312526442619/tem-ex99_1.htm
[q3n]: https://www.sec.gov/Archives/edgar/data/1717115/000119312526442624/R13.htm
[q3q]: https://www.sec.gov/Archives/edgar/data/1717115/000119312526442624/tem-20260930.htm
[q2r]: https://www.sec.gov/Archives/edgar/data/1717115/000119312526326083/tem-ex99_1.htm
[q1r]: https://www.sec.gov/Archives/edgar/data/1717115/000119312526206317/tem-ex99_1.htm
[q4r]: https://www.sec.gov/Archives/edgar/data/1717115/000119312526066931/tem-ex99_1.htm
[q325]: https://www.sec.gov/Archives/edgar/data/1717115/000119312525264616/tem-ex99_1.htm
[q225]: https://www.sec.gov/Archives/edgar/data/1717115/000095017025105441/tem-ex99_1.htm
[q125]: https://www.sec.gov/Archives/edgar/data/1717115/000095017025064419/tem-ex99_1.htm
[q424]: https://www.sec.gov/Archives/edgar/data/1717115/000095017025025587/tem-ex99_1.htm
[k25]: https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm
[k14]: https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/R14.htm
[px]: https://www.sec.gov/Archives/edgar/data/1717115/000119312526145528/d23945ddef14a.htm
[l3]: https://s25.q4cdn.com/316706204/files/doc_financials/2026/q3/Q3-2026_Letter-to-Shareholders_vF_11-2-26.pdf
[l2]: https://s25.q4cdn.com/316706204/files/doc_presentation/TEM-Q2-Letter-to-Shareholders.pdf
[l325]: https://s25.q4cdn.com/316706204/files/doc_presentation/Tempus-AI-Q32025-Overview.pdf
[l1]: https://lefkofsky.com/q1-2026-overview/
[l4]: https://lefkofsky.com/q4-and-full-year-2025-overview/
[ares]: https://www.sec.gov/Archives/edgar/data/1717115/000119312526478564/d51820d8k.htm
[close]: https://www.sec.gov/Archives/edgar/data/1717115/000119312526483808/d165481d8k.htm
[s8]: https://www.sec.gov/Archives/edgar/data/1717115/000119312526482972/d193810ds8.htm
[s4]: https://www.sec.gov/Archives/edgar/data/1717115/000119312526376895/d864810ds4.htm
[az]: https://www.sec.gov/Archives/edgar/data/1717115/000119312526466240/d138111d8k.htm
[neuro]: https://www.sec.gov/Archives/edgar/data/1717115/000119312526429533/d135568d8k.htm
[rx]: https://www.sec.gov/Archives/edgar/data/0001601830/000160183026000112/rxrx-20260915.htm
[psnl]: https://finviz.com/news/415798/personalis-reports-third-quarter-results
[f4]: https://www.sec.gov/Archives/edgar/data/1717115/000111435726000052/form4-12182026_111238.xml
[tr]: https://stockanalysis.com/stocks/tem/transcripts/720224-q3-2026/
[tid]: https://stockanalysis.com/stocks/tem/transcripts/658535-investor-day-2026/
[gs]: https://stockanalysis.com/stocks/tem/transcripts/687473-goldman-sachs-47th-annual-global-healthcare-conference-2026/
[cms]: https://www.cms.gov/files/document/advanced-diagnostic-laboratory-tests-under-medicare-clfs.pdf
