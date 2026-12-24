# QPS Holdings (464A, Tokyo Growth): research dossier

As of 24 Dec 2026. Share price ¥1,334 (23 Dec close; ¥1,350 on 24 Dec). [Price file][px] Accounts are in yen. The year ends 31 May, so **FY2027 = June 2026 to May 2027**. Japan's government year runs April to March and is marked "gov". Foreign figures keep their own currency; nothing is converted unless marked.

Labels: [R] reported by the company, a government or an exchange. [G] management guidance or claim. [C] broker estimate. [I] my inference or sum. [S] secondary source.

Data files: `processed/accounts.csv` (1,240 rows, every reported line with page), `processed/accounts_checks.csv` (175 checks), `processed/facts.csv` (model inputs), `raw/` (38 source PDFs, prices, peer table; `pdf_manifest.csv` lists all 167 files with hashes and links).

Radar satellite (SAR) = sends its own radio pulses, so it works through cloud and at night. Resolution = size of the smallest detail; lower is sharper. "Ordinary profit" = Japanese profit line after interest and grants. EBITDA here is the company's own: ordinary profit + depreciation + net interest, so **it includes grants**.

## The 10 facts that matter most for valuation

1. **One contract is about 70% of the remaining work.** The defence ministry image contract should bring QPS ¥69.7B before tax from April 2026 to March 2031, after fees. [G] [Contract notice][mod] Total work left was ¥98.8B at 14 Oct 2026, but ¥23.6B of that is grants, not sales. [R] [Q1 slides][q1s], split [I]
2. **The contract ends two months before the company's 2031 target year does.** It runs to 31 March 2031. Extension needs agreement. [R] [Ministry contract terms][b01] Nothing is signed after that date. [I]
3. **The 2031 goal has a thin margin because satellites wear out.** Goal: sales ¥30.0B, EBITDA ¥20.0B, operating profit ¥3.0B. [G] [Five-year plan][plan] The ¥17B gap is mostly depreciation. Replacing 36 satellites every five years at ¥2.0B to ¥2.3B each costs about ¥14B to ¥17B a year. So most of that EBITDA is not free cash. [I]
4. **No QPS satellite has yet proved five years of life.** The company says so itself. [R] [AGM answers][agm] Number 6 worked for 17 months. Number 5 was out from August 2024 to February 2026. Accounts assume five years. [R] [Annual report FY2026][ar26]
5. **The last two years' profit leaned on grants.** FY2026: operating loss ¥833M, ordinary profit ¥1,166M, after ¥1,728M of grants. [R] [FY2026 results][fy26] Q1 FY2027 is the first clean quarter: operating profit ¥594M with ¥2M of grants. [R] [Q1 slides][q1s]
6. **The October profit upgrade was not better trading.** Sales guidance stayed at ¥10.0B. Operating profit went from ¥0.3B to ¥2.0B because ¥1.2B of research moves to a later year and depreciation starts later. [R] [Upgrade][up]
7. **Its images are the least sharp of the five small-radar rivals on a cross-track basis.** 46 cm, against 25 cm for ICEYE and Umbra and 38 cm for Capella; Synspective is level at 46 cm. [R] [Q1 slides][q1s] A government table also gives QPS the smallest coverage per image. [R] [Cabinet Office][cao32]
8. **No foreign sales are disclosed.** FY2026 customers: government 56%, the defence contract company 31%, JSAT 10%. [R] [Annual report FY2026][ar26] The 2031 goal needs ¥13.0B from foreign and private buyers. [G] [Five-year plan][plan]
9. **Shares outstanding rose 54% in under three years after listing**, from 36.3M to 56.0M. [I] A moving-price warrant raised ¥8.0B at an average ¥865. A placement raised ¥15.2B at ¥2,088, now 57% above the share price. [R] [Warrants done][wdone], [Placement paid][plpaid] The company plans no large raise this year. [G] [Q&A, Sept][qa9]
10. **Reported cash burn is overstated in the first look.** The company shows free cash flow of -¥20.0B for FY2026, but ¥13.0B of that was moved into time deposits. True burn was about ¥7.0B after ¥3.1B of grants. [I] [FY2026 results][fy26]

## MISSING

| Item | What was tried |
|---|---|
| Number of images sold, price actually received, share of capacity used | All results, plans and Q&As since listing. The company declines. Section L gives an estimate |
| Payment terms between the contract company (Tri-Sat) and QPS, and the fees taken | [Q&A, March][qa3] says both are confidential. The ministry's terms with Tri-Sat are public and used here |
| Number of satellites QPS must keep working under the contract, and its own penalties | Ministry papers black out or omit supplier splits. Synspective discloses that it faces penalties; QPS does not give amounts |
| Tri-Sat's fee schedule by month | Not published. Flat billing is inferred from two periods |
| Names or size of any foreign image customer | Annual reports (no foreign sales line), Italian partner news. None found |
| Individual broker targets and dates | Kabutan news gives "top rating maintained" only. Kabuyoho refused (403). Yahoo Japan needs a login. Monex page loads no figures |
| Estimates on FMP | Refused on this plan (`raw/fmp_estimates.json`) |
| Reason for the 15.9% rise on 21 Dec 2026 | No company news except a routine Q&A that day. Kabutan shows none |
| Japan's draft budget for gov FY2027 and the new five-year defence plan | Not approved in any source found by 24 Dec. Requests and press reports used |
| Quarterly cash flow and any FY2027 cash flow | The company does not prepare them |
| Umbra and Capella accounts; Capella revenue before sale | Private. IonQ's filing gives price paid, not Capella's sales |
| Airbus price list | None public. A reseller's "from" price is used |
| COSMO-SkyMed and Japanese spy satellite resolution and price | No price list found. The Japanese government does not state resolution in the budget paper read |
| Synspective's own site | Refused (403). Its exchange filings were used |
| Fortune Business Insights and Grand View market pages | Refused (403). Search extracts not used as facts |
| Full terms of the MaiaSpace and Mitsubishi Heavy launch deals | Prices and dates are not disclosed |

## A. Segments and accounts

One reported segment, split two ways: images sold, and development work for others. Grants come below operating profit. [R] [Annual report FY2026][ar26]

| ¥M, year to May | FY2023 | FY2024 | FY2025 | FY2026 | Q1 FY2026 | Q1 FY2027 | Last 12 months [I] |
|---|---|---|---|---|---|---|---|
| Sales | 372 | 1,654 | 2,681 | 3,803 | 425 | 1,895 | 5,273 |
| of which images | n/d | n/d | 1,232 | 2,221 | 325 | 1,764 | 3,660 |
| of which development | n/d | n/d | 1,449 | 1,582 | 100 | 131 | 1,613 |
| Gross profit | 157 | 950 | 918 | 330 | -169 | 961 | 1,460 |
| Gross margin [I] | 42% | 57% | 34% | 9% | -40% | 51% | 28% |
| Operating profit | -315 | 341 | 85 | -833 | -410 | 594 | 171 |
| Grants and joint research below the line | 1 | 0 | 6 | 2,440 | 0 | 2 | 2,442 |
| Ordinary profit | -324 | 208 | -210 | 1,166 | -485 | 530 | 2,181 |
| Net profit | -1,105 | -427 | -1,848 | 1,152 | -487 | 480 | 2,119 |
| Depreciation | 46 | 208 | 522 | 1,678 | n/d | 633 [I] | n/d |
| Company EBITDA | n/d | n/d | 521 | 3,106 | -212 | 1,213 | 4,531 |
| Operating cash flow | -150 | 707 | 1,473 | -526 | n/d | n/d | n/d |
| Spending on fixed assets | 2,386 | 3,756 | 7,774 | 9,555 | n/d | n/d | n/d |

[R] [FY2023, listing filing][s1], [FY2024 report][ar24], [FY2025 report][ar25], [FY2026 report][ar26], [Q1 slides][q1s]. FY2026 grants: ¥1,728M grants plus ¥712M joint research money from the space agency. FY2022: sales ¥19M, net loss ¥387M. FY2021: sales ¥4M, net loss ¥631M. [R] [Listing filing][s1]

**By quarter (¥M; Q2 to Q4 are differences of published totals)** [I]

| | Q1 24 | Q2 | Q3 | Q4 | Q1 25 | Q2 | Q3 | Q4 | Q1 26 | Q2 | Q3 | Q4 | Q1 27 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sales | 175 | 294 | 552 | 631 | 350 | 894 | 592 | 843 | 425 | 490 | 696 | 2,192 | 1,895 |
| Operating profit | -86 | 4 | 192 | 229 | -229 | 235 | -30 | 107 | -410 | -493 | -547 | 617 | 594 |
| Net profit | -87 | -78 | 156 | -419 | -1,904 | 174 | -106 | -15 | -487 | 260 | 40 | 1,339 | 480 |

**The step up is the defence contract, which began on 1 April 2026.** Before it, QPS lost about ¥0.5B a quarter.

**Balance sheet (¥M)** [R] [Q1 results][q1], [FY2026 results][fy26]

| | May 2024 | May 2025 | May 2026 | Aug 2026 |
|---|---|---|---|---|
| Cash and time deposits | 5,868 | 11,833 | 21,248 | 18,983 |
| Loans | 2,100 | 5,300 | 6,300 | 6,300 |
| Net cash [I] | 3,768 | 6,533 | 14,948 | 12,683 |
| Satellites in use | 2,598 | 3,233 | 9,710 | 10,997 |
| Satellites being built | 2,270 | 6,582 | 8,043 | 8,617 |
| Net assets | 8,438 | 14,879 | 31,680 | 32,202 |

### Checks on the accounts

174 of 175 checks pass (`accounts_checks.csv`). Things a modeller must know:

| Item | Detail |
|---|---|
| Cash, May 2026 | Cash flow ends at ¥8,248M; balance sheet shows ¥21,248M. The gap is ¥13,000M of time deposits over three months. [I] |
| Free cash flow, FY2026 | -¥20,023M by the company's sum. Without the time deposits: about -¥7,023M. [I] |
| May 2026 balance sheet | First version left ¥1,250M of loans due within a year out of current liabilities. Corrected 4 Aug 2026. [R] [Correction][corr] |
| Change of reporting company | Q1 and H1 FY2026 are QPS Institute alone. Group accounts start with nine months FY2026. [R] |
| Image sales, Q1 and H1 FY2026 | ¥325M for Q1 but ¥312M for H1. A small later reclassification is likely. [I] |
| Quarterly accounts | Not audited or reviewed. [R] [Q1 results][q1] |
| Development sales | Booked by share of cost spent (¥1,578M in FY2026). This is the auditor's key audit matter. Auditor: Deloitte Tohmatsu. [R] [Annual report FY2026][ar26] |

**Can these support a three-statement model? Yes by year from FY2023 and by quarter for profit.** Drive image sales from the contract schedule in section B, not from a growth rate.

## B. Drivers

### Satellites

| No. | Launched | Rocket | State |
|---|---|---|---|
| 1 | Dec 2019 | PSLV | Never made an image |
| 2 | Jan 2021 | Falcon 9 | 70 cm test unit. Ended April 2024 |
| 3, 4 | Oct 2022 | Epsilon | Lost: rocket failed. Insurance ¥1,489M against loss of ¥1,554M |
| 6 | June 2023 | Falcon 9 | Ended Nov 2024, about 17 months. Thruster fault. ¥583M written off in FY2024 |
| 5 | Dec 2023 | Electron | Stopped Aug 2024: radiation damaged a transmitter. ¥1,636M written off. Back since Feb 2026, stored images only |
| 7 | April 2024 | Falcon 9 | Working |
| 8 | Aug 2024 | Falcon 9 | Working, polar-type orbit |
| 9, 10, 11 | March, May, June 2025 | Electron | Working |
| 12, 14, 15 | Aug, Nov, Dec 2025 | Electron | Working |
| 13, 18 | 6 and 20 Aug 2026 | Electron | Now supplying data |
| 20, 19 | early and 14 Nov 2026 | Electron | First images 25 and 30 Nov. Being commissioned |

[R] [Q1 slides][q1s], [Q&A, 21 Dec][qa12], [No. 5 fault][s5], [No. 5 back][s5b], [No. 19][s19], [QPS news][news] **13 in orbit; 11 can sell, one of them with stored images only.** [I]

**Record: 18 launched, 2 lost with the rocket, 1 failed on arrival, 2 stopped by faults (1 later part-recovered), 1 test unit retired after 39 months.** [I]

| Plan (satellites at year end) | FY2026 | FY2027 | FY2028 | 2030 / May 2031 |
|---|---|---|---|---|
| Target [G] | 9 (actual, with No. 5) | 16 | 24 | 36 or more |
| Launches in the year | 4 (plan was 6) | 7 (4 done) | 9 | |
| Build rate | 6 | 6 | 6 or more | 20 a year |
| Average gap between looks | | 1 to 3 hours | 30 to 60 min | 10 to 40 min |

[Q1 slides][q1s] The headline aim of "about 10 minutes" needs the full fleet plus links between satellites.

**Launches booked:** 14, including the two flown in November. Rocket Lab 7 more, Mitsubishi Heavy H3 3, others 2. A basic deal with France's MaiaSpace is on top. [R] [Q1 slides][q1s]

**What it can do:** 46 cm in spotlight over 7 x 7 km, up to 160 images a day. Strip mode 1.8 m by 46 cm over 14 x 7 km, up to 800 a day. About 180 kg, 3.6 m antenna. Design life five years. [R] [Five-year plan][plan]

**Cost per satellite has doubled**

| Date | All-in cost each | Source |
|---|---|---|
| Dec 2023 | About ¥1.0B (build 0.5, launch and insurance 0.5) | [G] [Listing plan][ipoplan] |
| Jan 2025 | About ¥1.5B, average of Nos. 5 to 18. Dedicated rockets doubled the launch part | [G] [Briefing][lm1] |
| Aug 2026 | ¥2.0B to ¥2.3B | [R] [Annual report FY2026][ar26], per satellite [I] |

A dedicated launch costs US$8M to 9M. A shared ride costs about US$2M. [R] [Q1 slides][q1s]

**Spending plan (¥M)**

| Satellites | 13 | 16-18 | 19-21 | 22-24 | 25-27 | 28-30 | 31-33 | 34-36 | 37-39 | Total |
|---|---|---|---|---|---|---|---|---|---|---|
| Plan | 2,024 | 3,986 | 5,894 | 6,654 | 6,047 | 6,114 | 6,782 | 6,051 | 6,782 | 50,334 |
| Paid when reported | 1,715 | 3,281 | 1,615 | 229 | 546 | 30 | 0 | 0 | 0 | 7,416 |

[R] Nos. 13 to 27: [Annual report FY2026][ar26]. Nos. 28 to 39: [Placement filing][pl]. Totals [I]. About **¥42.9B is still to be paid by August 2029.** Satellites 14 and 15 are finished and not listed.

### The defence contract

| Item | Detail |
|---|---|
| What | Image supply for Japan's long-range strike capability. Private owners build, own and run the satellites |
| Total | ¥283.1B with tax, 19 Feb 2026 to 31 March 2031. [R] [Ministry][modpr] |
| Bidders | One group only, scoring 147.29 of 505. [R] [Ministry evaluation][b11a] |
| Contract company | Tri-Sat Constellation: Mitsubishi Electric 45%, JSAT 45%, Mitsui 10% |
| QPS share | ¥69.7B before tax, after fees. [G] [Contract notice][mod] |
| Synspective share | ¥96.1B before tax. [R] [Synspective Q3][synq3] Axelspace (ordinary cameras): ¥48.0B, tax basis not stated. [S] [Via Satellite][axs] |
| Payment to Tri-Sat | Each quarter, by service level |
| Penalties on Tri-Sat | 0.1% of the year's image fee per 0.1% shortfall in volume; 0.1% per day per satellite below the required count. Large shortfalls allow termination |
| Exit | The ministry can cancel with 180 days' notice and must settle costs |
| Priority | Ministry orders come first. Spare capacity may be sold. Foreign buyers must be notified in advance |
| Phases | Partial service April 2026 to 30 March 2028, full from 31 March 2028 |

Terms: [R] [Ministry terms 1][b01], [Ministry terms 2][b02], [Requirements][m0819]. It needs no dedicated satellites, says QPS. [G] [Q&A, March][qa3]

**When QPS books it.** Shares are the company's. Yen amounts are my product with ¥69.7B. [G] [Contract notice][mod]

| | FY2026 | FY2027 | FY2028 | FY2029 | FY2030 | FY2031 |
|---|---|---|---|---|---|---|
| Share | under 2% | about 11% | 17% | 24% | 25% | 21% |
| ¥B [I] | 1.2 (actual) | 7.7 | 11.9 | 16.7 | 17.4 | 14.6 |

**The fee looks almost flat within a year.** Tri-Sat sales were ¥1,166M for April and May 2026, or ¥583M a month. All image sales were ¥588M a month from June to August. [I] FY2031 holds ten months of contract.

### Other orders (¥100M, company table at 14 Oct 2026)

| Work | Total | Left | Kind |
|---|---|---|---|
| Defence images | 697.3 | 685.7 | Sales |
| Defence prototype satellite | 56.5 | 34.1 | Sales, by progress |
| Launch of it | 15.6 | 15.6 | Sales, mostly after 2028 |
| Running it in orbit | 7.5 | 7.5 | Sales, mostly after 2028 |
| Cabinet Office images and studies | 45.6 | 3.7 | Sales |
| Optical link test (NEDO) | 4.5 | 4.5 | Sales, to March 2029 |
| Space agency computer test | 1.5 | 0.5 | Sales |
| Economy ministry research grant | 41 | 41 | **Grant**, to March 2028 |
| Space Strategic Fund | 212 | 195 | **Grant**, to March 2029, yearly review |
| **Total** | | **987.6** | about 752 sales, 236 grants [I] |

[R] [Q1 slides][q1s] The audited order backlog agrees: ¥75.2B at May 2026, up from ¥7.2B. Of revenue still to be booked, ¥10.0B falls within a year, ¥15.0B in year two and ¥49.8B later. [R] [Annual report FY2026][ar26]

**Cabinet Office work is shrinking**: ¥285M, ¥1,539M, ¥1,538M, ¥856M, ¥370M from gov FY2022 to FY2026. [R] [Latest award][cab] Government work was over 93% of sales until FY2025.

**Grant rule.** Fund money for a satellite is booked when its first image arrives. Most covers satellites from No. 22, so FY2028 and FY2029 get the bulk. [R] [Q&A, 21 Dec][qa12], [Q&A, Sept][qa9] Next review: end of gov FY2026 (March 2027).

## C. Guidance and consensus

| ¥M | FY2027, Oct 2026 | Before | FY2031 goal |
|---|---|---|---|
| Sales | 10,000 (images 8,000) | 10,000 | 30,000 (government 17,000; foreign and private 13,000) |
| Grants | 1,500 | 2,000 | None assumed |
| Operating profit | 2,000 | 300 | 3,000 |
| Ordinary profit | 3,200 | 2,000 | n/d |
| Net profit | 2,700 | 1,900 | n/d |
| EPS | ¥48.29 | n/d | n/d |
| EBITDA | 7,000 | 6,000 | 20,000 |

[G] [Upgrade][up], [Five-year plan][plan], [Q&A, Sept][qa9] FY2028: 24 satellites; no profit target. The plan calls FY2027 to FY2031 an investment period and puts the payoff **after May 2031**.

**Targets against results (¥M)**

| Year | First target: sales / operating / net | Later changes | Result |
|---|---|---|---|
| FY2024 | 1,447 / -470 / -713 | Raised April 2024 to 1,640 / 290 | 1,654 / 341 / -427. **Beat**, but wrote off No. 6 |
| FY2025 | 3,160 / 10 / -310 | Sept: net to -1,620. Jan: sales to 2,850, net -1,960 | 2,681 / 85 / -1,848. **Sales 15% short**; No. 5 written off |
| FY2026 | 4,000 / -2,200 / 500 | April: operating -1,200. July: 3,800 / -800 / 1,100 | 3,803 / -833 / 1,152. Sales 5% short, profit beat |
| FY2027 | 10,000 / 300 / 1,900 | Oct: operating 2,000, net 2,700 | Q1: 1,895 / 594 / 480 |

[R] [FY2024 results][fy24], [FY2025 results][fy25], [July 2026 revision][rev7], [FY2026 results][fy26] **Launches: planned 4, 5 and 6; flown 3, 3 and 4.** Every year since listing fell short. [I] The FY2026 slip was Rocket Lab's. [G] [Briefing, July][lm7]

**First-quarter pace.** Q1 was 19% of the year's sales and 30% of operating profit. Development sales must rise from ¥131M to ¥2,000M for the year. [I]

**Broker estimates** [C] [StockAnalysis][sa], 24 Dec 2026, 5 analysts:

| | Mean | Range | Count |
|---|---|---|---|
| Rating | Buy (2 strong buy, 2 buy, 1 hold) | | 5 |
| Target price | ¥2,573 (median 2,500) | 1,850 to 3,415 | 5 |
| FY2027 sales | ¥10.24B | 10.0 to 10.8 | n/d |
| FY2027 operating profit | ¥1.43B | | n/d |
| FY2027 EPS | ¥41.80 | 38.39 to 46.20 | n/d |
| FY2027 free cash flow | -¥11.58B | | n/d |
| FY2028 sales | ¥16.23B | | n/d |
| FY2028 EPS | ¥177.28 | | n/d |

- Consensus FY2027 profit is **below** company guidance, so some estimates may predate October. [I]
- FY2028 EPS implies about ¥9.9B of net profit on ¥16.2B of sales. That only works if several billions of one-off grants are counted. **Do not put a multiple on it.** [I]
- The company names ten brokers that cover it: Phillip, Mizuho, SMBC Nikko, Nomura, Iwai Cosmo, SBI, Ichiyoshi, Okasan, Daiwa, Morgan Stanley MUFG. SMBC Nikko ran the listing and the warrant, so it is not neutral.
- Kabutan listed "top rating maintained" on [26][k26] and [27 October][k27], with no broker name in the headline. [S]

## D. Capital structure and price

| Shares | Number | Source |
|---|---|---|
| Issued, 31 Aug 2026 | 55,957,800 | [R] [Q1 results][q1] |
| Restricted shares, 25 Sept 2026 | 9,349 | [R] [Notice][rs] |
| Own shares | 568 | [R] |
| Options, 31 July 2026 | 439,500, strikes ¥99 to ¥600, last expiry May 2033 | [R] [Annual report FY2026][ar26] |
| Warrants, convertibles, preferred | None | [R] |
| Authorised | 100,000,000 | [R] |

Diluted by the treasury method: about 56.3M. [I] Market value ¥75.1B; less net cash of ¥12.7B gives **EV of about ¥62.4B**. [I] EV/sales: 11.8x last 12 months, 6.2x FY2027 guidance, 3.8x FY2028 consensus. EV/EBITDA on guidance: 8.9x with grants, 11.3x without. [I]

**Every share issue since listing**

| Date | What | Shares | Price | Raised | Discount |
|---|---|---|---|---|---|
| 30 Aug 2023 | 100-for-1 split | | | | |
| 6 Dec 2023 | Listing, new shares | 8,918,600 | ¥390 offer, ¥358.80 net | ¥3.2B [I] | 8% underwriter spread |
| 9 Jan 2024 | Overallotment | 1,337,700 | ¥358.80 | ¥0.48B [I] | same |
| 30 Jan to 25 April 2025 | Moving-price warrants, SMBC Nikko | 9,280,000 | ¥784.8 to ¥1,243.4, average ¥865 | ¥8,023M against ¥10,871M planned | 8% below the prior day's average price. Floor ¥702 |
| 1 Dec 2025 | Holding company swap | one for one | | | none |
| FY2026 | Staff and officer options | 999,500 | ¥99 to ¥600 | n/d | |
| 23 March 2026 | Placement: JSAT 4.5M, Mitsuuroko 1.4M, Mitsui Sumitomo Insurance 1.4M | 7,300,000 | ¥2,088 | ¥15,242M | About 1%. 15.1% dilution |
| June and July 2026 | Options | 97,300 | ¥119 to ¥600 | n/d | |
| 25 Sept 2026 | Restricted shares | 9,349 | ¥1,836 | ¥17M | |

[R] [Listing results][ipo], [Warrant terms][w1], [Warrants done][wdone], [Placement][pl], [Placement paid][plpaid], [Annual report FY2026][ar26] In the warrant, the bank sold 25% new stock over 12 weeks.

**Holding company (1 Dec 2025).** Stated aims: faster decisions, clearer group roles, and keeping within the limit on foreign votes for radio licences. [R] [Notice][hd] QPS must keep foreign voting power under one third. [R] [Annual report FY2026][ar26] Foreign institutions held 21.3% in May 2026, so room is about 12 points. [I]

**Holders, 31 May 2026** [R] [Annual report FY2026][ar26]

| Holder | Share | Note |
|---|---|---|
| SKY Perfect JSAT | 13.2% | Up from 6.0%. Also 45% of Tri-Sat, a reseller and a customer |
| Shunsuke Onishi, chief executive | 7.2% | 8.4% a year before. Share pledge released 31 July 2026 |
| US Bank custody (Japan) | 4.3% | Nominee |
| Tetsuo Yasaka, founder | 3.8% | |
| State Street | 2.9% | Nominee |
| Mitsui Sumitomo Insurance; Mitsuuroko | 2.5% each | Placement buyers |

Only two holders exceed 5%. Individuals own 45%; there are 48,456 holders.

**Lock-ups: none in force.** Listing lock-ups ended March and June 2024. Placement buyers may sell, but must report sales for two years. They call it a medium to long-term holding without promising it. [R] [Placement][pl]

**Loans**

| Lender group | Limit | Drawn | Due | Conditions |
|---|---|---|---|---|
| SMBC, Oct 2023 | ¥5.0B | ¥5.0B | 31 Oct 2028 | Positive net assets; debt no more than equity; cash at least ¥1.0B |
| Mizuho, Jan 2026 | ¥6.2B | ¥1.0B | 31 March 2031 | Positive net assets; launch insurance pledged |

Rate about 6%. Total ¥6.3B with ¥0.3B of older loans, of which ¥1,875M is due within a year. [R] [Annual report FY2026][ar26], [Loan notice][loan], [Q1 slides][q1s] Far from breach: net assets ¥32.2B, cash ¥19.0B. [I]

**Is the 36-satellite plan paid for? The company says yes.** [G] [Q&A, Sept][qa9] My sum: ¥42.9B left to pay, against ¥19.0B cash, ¥19.5B of fund money if every review passes, ¥5.2B undrawn loan and contract cash. **It works only if the grants and contract arrive on time.** Extra satellites, the next model and 20-a-year production are outside that claim. [I] The plan shows ¥80B of contract income, ¥20B of grants and ¥20B of cash funding ¥50B of satellites, with new funding drawn as a later box. [G] [Five-year plan][plan]

**Dividends:** none paid.

**Trading** [R] [Price file][px], averages [I]

| | |
|---|---|
| Price path | Listed 6 Dec 2023, first close ¥710. High ¥4,975 (22 March 2024). Low ¥643 (7 Dec 2023) |
| 52 weeks | ¥4,485 (29 May 2026) to ¥934 (25 Nov 2026) |
| Change to 23 Dec 2026 | +35% since 20 Nov; -34% since 23 June; -20% in a year; +24% in two years |
| Value traded a day | ¥1.78B over 20 days (median 1.41); ¥1.69B over 60; ¥3.83B over 250 |
| Swings | 68% a year over 60 days |
| Lot and limit | 100 shares; at this price it may move ¥300 a day. [JPX][jpx] |
| Margin loans, 18 Dec | 3.27M shares bought on credit, 0.11M sold short. [S] [Yahoo Japan][yj] |

**The shares move with the space theme.** They fell 16.8% on Monday 15 June 2026. US space stocks had slid on Friday 12 June, SpaceX's first trading day. [S] [Economic Times copy][spx], link [I]

**First look checked.** `screen/ideas/464A.md` is right on price, cash, loans and orders. Three corrections: free cash flow of -¥20.0B is mostly a transfer to deposits; the backlog includes ¥23.6B of grants; the March 2026 placement is missing there, though `screen/frontier/japan.md` names it.

## E. Deals in the last 24 months

| Date | Deal | Amount |
|---|---|---|
| Nov 2024, March 2025 | Space Strategic Fund, first stage to March 2027 | ¥8,465M grant |
| Jan to April 2025 | Moving-price warrants | ¥8,023M |
| March 2025 | Space agency on-board computer test | Now ¥1,548M in all, part offset against launch cost |
| July 2025 | JSAT: images for the government | ¥350M |
| Dec 2025 | Holding company | |
| Dec 2025 | Consortium picked by the ministry | [R] [Award][award] |
| Jan 2026 | Fund limit raised | ¥21,240M to March 2029. [R] [Notice][fund] |
| Jan 2026 | Mizuho loan | ¥6,200M |
| Feb 2026 | Defence image contract | ¥69.7B expected. [R] [Notice][mod] |
| March 2026 | Placement with JSAT, Mitsuuroko, Mitsui Sumitomo Insurance | ¥15,242M |
| March 2026 | Defence: run prototype in orbit | ¥751M |
| April 2026 | Cabinet Office images | ¥370M |
| Sept 2026 | e-GEOS (Italy): sells QPS images; QPS may sell Italian ones, not exclusively | No amount. "Limited" effect in FY2027. [R] [Q&A, 21 Dec][qa12] |
| Sept 2026 | Mitsubishi Heavy (3 launches), MaiaSpace (basic deal) | n/d |
| Oct 2026 | Land ministry institute: joint study on fire damage | n/d. [S] [Kabutan][kfire] |

**The Italian deal is not special to QPS.** Synspective also signed with e-GEOS. [R] [Synspective Q3][synq3] QPS has made no acquisitions.

## F. Costs, tax, spending

| Cost of sales, ¥M | FY2023 | FY2024 | FY2025 | FY2026 |
|---|---|---|---|---|
| Outside work | 72 | 373 | 910 | 1,069 |
| Depreciation | n/d | 175 | 452 | 1,668 |
| Data links | 51 | 110 | 182 | 403 |
| Labour | n/d | 105 | 109 | 131 |
| **Total, with other items** | 215 | 703 | 1,762 | 3,473 |

[R] [FY2024 report][ar24], [FY2025 report][ar25], [FY2026 report][ar26]

- **Q1 FY2027 run rate:** depreciation ¥633M on 8 charged satellites. Other costs of all kinds ¥666M. [I] Satellites 13 and 18 start to be charged in Q2.
- **Depreciation:** straight line over five years, from when the satellite starts work. [R]
- **Write-offs and losses since FY2023:** ¥4.5B before ¥1.5B of insurance. This includes ¥715M paid in advance to a launch firm that went bankrupt. [I] [Listing filing][s1], [FY2025 report][ar25]
- **Tax:** 1.2% of pre-tax profit in FY2026, against a legal rate of 30.5%. Past losses are worth ¥1,119M in tax, so about ¥3.7B of future profit is sheltered. [R] [Annual report FY2026][ar26], gross [I]
- **Research:** ¥239M in FY2026. It jumps when the ¥4.1B economy ministry grant work starts; costs come first and grants later. [R] [Q&A, Sept][qa9]
- **Currency:** launches are paid in dollars. The plan assumes ¥160 per US$. [R] [FY2026 results][fy26] ¥2,777M of dollar purchases are hedged. [R] [Annual report FY2026][ar26]
- **Working capital:** customers' advances ¥1,952M and grants received early ¥1,420M at May 2026. [R]

## G. Customers

| Share of sales | FY2023 | FY2024 | FY2025 | FY2026 |
|---|---|---|---|---|
| Japanese government | 94.1% | 93.8% | 93.1% | 56.1% (¥2,134M) |
| Space agency | 5.3% | 4.5% | 5.3% | n/d |
| Tri-Sat (defence contract) | | | | 30.7% (¥1,166M) |
| JSAT | n/d | n/d | n/d | 10.1% (¥382M) |

[R] Annual reports [FY2024][ar24], [FY2025][ar25], [FY2026][ar26] **Counting Tri-Sat, at least 87% is Japanese public money.** JSAT's sales were largely images for the government too. [I] In Q1 FY2027 images were 93% of sales. [I]

The company expects foreign sales to outweigh private Japanese sales within the ¥13.0B. [G] [Q&A, Sept][qa9] Named private targets are insurance (Mitsui Sumitomo) and infrastructure; both are still trials. [G] [AGM answers][agm]

## H. Management

| Person | Role | Background |
|---|---|---|
| Shunsuke Onishi | President since April 2014 | Joined QPS in October 2013 |
| Yonosuke Miwa | Finance chief | Ex-Mitsui; finance chief of Spaceflight Inc |
| Takayoshi Matsumoto | Director | Ex-JSAT |
| Tatsuhiko Nishimura | Outside director | Ex-INCJ state fund |
| Yoshiaki Nagashima | Outside director | |
| Seiji Sakata, Kazunori Nakahara, Michinari Hashimoto | Audit committee | Sakata: ex-Bank of Fukuoka |

[R] [Annual report FY2026][ar26]

- About 75 staff, average pay ¥7.2M. Plan: 100 to 120. [R]
- Holding company directors: ¥16M for three people. Only 439,500 options remain across all staff and officers. [R]
- Former deputy president Toshimitsu Ichiki held 7.6% at listing, 4.15% in December 2025 and is now outside the top ten. [R]
- **JSAT sits on several sides:** largest holder, 45% of the paying contract company, reseller, customer and a director's former employer. [I]
- **Candour is mixed.** The company publishes long Q&As, but will not state images sold, satellite health or contract terms. [Q&A, 21 Dec][qa12]
- Next results are due **14 January 2027**. [S] [Yahoo Japan][yj]

## I. Industry, rivals, market

### Rivals

| | QPS | Synspective | ICEYE | Capella (IonQ) | Umbra | Airbus (TerraSAR-X) |
|---|---|---|---|---|---|---|
| Country | Japan | Japan | Finland | US | US | Germany |
| Launched / working (Oct 2026) | 16 / 11 | 13 / 8 | 76 / 52 | 20 / 9 | 12 / 5 | 2 in space |
| Detail across track | 46 cm | 46 cm | 25 cm | 38 cm | 25 cm | 25 cm best mode, along track |
| Coverage in table | 14 x 7 km | 50 x 20 km | 50 x 30 km | 100 x 10 km | n/d | 4 x 3.7 km at 25 cm |
| Weight | 180 kg | 100 kg | 80 to 120 kg | 165 to 187 kg | 70 kg | n/d |
| Main contract | ¥69.7B | ¥96.1B | 7 European governments | US | US | Government |
| Money | ¥19.0B cash | ¥11.9B cash, ¥20B loan | EUR 450M new in June 2026 | Owned by IonQ | n/d | Group |

[R] [Q1 slides][q1s] (counts are QPS's own estimates), [Cabinet Office, June 2025][cao32], [ESA][esa]. Synspective says 10 of its satellites work. [R] [Synspective Q3][synq3]

**ICEYE is a different size.** 2025 sales above EUR 250M, EBITDA above EUR 100M, orders above EUR 1.5B, all unaudited. [S] [Insurance Journal][ice2] It raised over EUR 1B in June 2026, partly from selling holders, at a value above EUR 10B. It plans to go from 50 to 100 satellites a year. [R] [ICEYE][ice1] **It is also in Japan:** IHI ordered 4 satellites, with options for 20 more by gov FY2029, and will assemble some locally. [R] [Via Satellite][ihi] No defence ministry order for that group was found.

**Synspective is the closest match.** Nine-month sales ¥3.07B, about 20% below plan after long satellite repairs. It cut the assumed life of two satellites and took extra depreciation. It has 63 launch slots. It also sold shares and moving-price warrants in 2025. [R] [Synspective, Nov 2025][synw] Build ¥1.04B plus launch ¥1.08B; depreciation ¥420M a satellite a year. It says contract customers use 8% to 12% of capacity and aims for about 30%. [R] [Synspective Q3][synq3] **So shorter life is an industry problem, not only QPS's.** [I]

**Free and government radar.** Europe's Sentinel-1 covers 250 km strips at 5 x 20 m, [R] [Copernicus][s1w] too coarse for vehicles but good for ground movement. Japan's own spy satellites cost ¥62.2B in gov FY2026 and are heading for ten craft. [R] [Cabinet Secretariat][cas] They are a complement: the ministry buys private images on top.

### Prices

| Seller | Price per image | Source |
|---|---|---|
| QPS | About ¥400,000 list, up to double; ¥450,000 used in July 2025. Reseller keeps 25% | [G] [Briefing][lm1], [July 2025 plan][plan25] |
| Synspective | ¥200,000 to ¥500,000 actual | [R] [Synspective Q3][synq3] |
| Umbra, 5 x 5 km | US$675 at 1 m, US$950 at 50 cm, US$1,750 at 35 cm, US$3,250 at 25 cm | [R] [Umbra][umb] |
| Airbus TerraSAR-X | From EUR 1,750 to order, EUR 875 from the archive | [S] [UP42][up42], [credit rate][up42c] |
| Sentinel-1 | Free | |

**Umbra sells a sharper or equal image for US$950.** QPS assumes ¥400,000. At the company's ¥160 rate that is US$2,500 before the reseller's cut. The ¥13.0B foreign goal needs QPS's price to hold against that. [I]

### Market size

| Estimate | Now | Later | Scope | Source |
|---|---|---|---|---|
| Precedence | US$7.0B, 2026 | 19.8B, 2034 | All radar imaging, planes and hardware too | [S] [Page][mk1] |
| Market Intelo | US$2.1B, 2025 | 9.8B, 2034 | Commercial radar satellite data | [S] [Page][mk2] |
| NSR | US$0.82B, 2021 | 2.4B, 2031 | Radar satellite images and services | [S] [Page][mk3] |
| Defence ministry budget | ¥26.2B, gov FY2026 | ¥75.3B, gov FY2030 | This contract | [R] [Q1 slides][q1s] |

**The estimates differ by several times because scopes differ.** Use known budgets. ICEYE's EUR 250M alone is a large part of the narrow estimates. [I]

**Other state programmes in Synspective's list:** Germany SPOCK1 EUR 1.7B (40 satellites), Italy IRIDE EUR 1.1B, Poland about EUR 0.9B, South Korea KRW 1.3T, Sweden SEK 1.3B. [S] [Synspective Q3][synq3] Sweden's went to ICEYE and Planet. QPS is not named in any of them. [I]

**Japan's budget.** The ministry asked ¥32.7B of new contracts and ¥30.4B of spending for image data in gov FY2027, plus an unpriced item. [R] [Request, Sept 2026][req] Press says the total defence budget may pass ¥10T, against ¥8.9T asked. For the next five years the government floated ¥50T to ¥60T; some ruling-party members want over ¥86T. [S] [Kabutan, 10 Dec][k1210]

### Longer idea: a near-live view of the whole Earth

- **QPS's goal:** 36 satellites, any place about every 10 minutes, delivered within 10 minutes through links between satellites. [G] [Q1 slides][q1s] The current table says 10 to 40 minutes, and links are still in research.
- **It would not be a film.** At 160 sharp images a day of 49 sq km, 36 satellites see about 280,000 sq km a day, or 0.2% of the land surface. [I, land taken as 149M sq km] It is a fast look at chosen places. QPS's own listing deck said constant cover needs hundreds to thousands of satellites. [G] [Listing plan][ipoplan]
- **Who would pay:** defence first. The US Space Force asked US$1B for tracking ground targets from space in fiscal 2026, [S] [Defense News][gmti] and gave SpaceX US$4.16B to track aircraft. [S] [TWZ][twz] That money buys government-owned systems, so it is also competition.
- **Next buyers:** insurers (flood and fire damage), ports and shipping, energy sites, disaster agencies. No sizeable contract from any of them is public for QPS. [I]

### Peers

StockAnalysis, 24 Dec 2026. EV and sales in local currency. Next-year multiples [I]. `raw/comps_stockanalysis_2026-12-24.csv`

| | EV | EV/sales, 12 months | EV/sales, next year [C] | Sales growth | Gross margin | EBITDA margin |
|---|---|---|---|---|---|---|
| **QPS** (my EV) | ¥62.4B | 11.8x | 6.1x FY27, 3.8x FY28 | +42% FY26 | 28% | see A |
| [Synspective][p1] | ¥130.3B | 34.5x | 21.6x 2026, 8.4x 2027 | +59% | -15% | -101% |
| [Planet][p2] | US$4.33B | 10.7x | 7.6x | +43% | 56% | -12% |
| [BlackSky][p3] | US$754M | 5.7x | 3.8x | +30% | 73% | 1% |
| [Satellogic][p4] | US$403M | 9.1x | 5.8x | +202% | 79% | -23% |
| [Spire][p5] | US$250M | 3.7x | 2.5x | -13% | 40% | -99% |
| [Axelspace][p6] | ¥13.8B | 4.4x | n/d | +120% | 38% | n/d |
| [JSAT][p7] | ¥556.7B | 4.2x | n/d | +8% | 50% | 41% |

StockAnalysis shows 16.5x for QPS because it divides by FY2026 sales. **QPS is much cheaper than Synspective per yen of defence contract:** market value is 1.08 times its contract, against 1.33 times. [I]

### Takeovers

| Deal | Price | Sales multiple |
|---|---|---|
| Maxar by Advent, May 2023 | US$6.4B EV | 4.0x 2022 sales of US$1.6B [I]. [Via Satellite][mx], [Maxar report][mx10k] (sales seen in search extract; page refused) |
| Capella by IonQ, July 2025 | US$424.8M, mostly shares | MISSING. [IonQ filing][ionq] |
| Spire's shipping data by Kpler, April 2025 | US$233.5M plus US$7.5M services | About 5.8x. [Spire][spk], [announcement][spk2] (multiple seen in search extract) |
| 70% of CLS by MDA Space, July 2026 | EUR 567M | 4.0x 2025 sales, grossed up [I]. [Via Satellite][cls] |

**Takeovers cluster at 4x to 6x sales.** A buyer of QPS would face the foreign-vote limit and the defence contract. [I]

## J. Strongest cases

**BULL**
- ¥69.7B of defence images is signed, and Q1 shows it pays: 31% operating margin with almost no grants.
- All 15 satellites released by a working rocket since 2021 have sent images, and the last 12 still run. [I]
- Fund grants cover up to ¥19.5B of the next satellites. JSAT and an insurer paid ¥2,088 a share in March.
- Defence spending is likely to rise again. Extra satellites could serve new orders.
- Consensus sales grow 4.3 times in two years, from ¥3.8B in FY2026 to ¥16.2B in FY2028. [I]

**BEAR**
- After March 2031 there is no signed contract, just as the first big wave of satellites needs replacing.
- The 2031 goal gives ¥3.0B of operating profit. After 30% tax that is about ¥2.1B, or 36 times earnings at today's value. [I]
- Rivals sell sharper images, one of them for less than half the price assumed. ICEYE now has a Japanese partner.
- Launch plans were missed three years running, and cost per satellite has doubled.
- Five-year life is an assumption. At four years, yearly depreciation on 36 satellites at ¥2.2B rises from ¥15.8B to ¥19.8B, which would wipe out the 2031 profit. [I]
- Net profit in FY2027 to FY2029 will be flattered by grants that then stop.

## K. Dated events

| Date | Event |
|---|---|
| About 25 Dec 2026 to early 2027 | Japan's gov FY2027 budget and new five-year defence plan. Date not confirmed |
| 14 Jan 2027 | Half-year results [S] |
| By May 2027 | 3 more launches needed for 7 and 16 satellites |
| March 2027 | Fund review; first stage ends |
| July 2027 | FY2027 results and FY2028 guidance, the first with heavy grants |
| 31 March 2028 | Defence contract reaches full service; research grant work ends |
| May 2028 | 24 satellites due |
| 31 Oct 2028 | SMBC loan due |
| March 2029 | Fund ends |
| 31 March 2031 | Defence contract and Mizuho loan end |

## L. Unit economics

**Company model per satellite** [G] [Briefing, Jan 2025][lm1], [July 2025 plan][plan25]

| | Listing, Dec 2023 | Jan 2025 | July 2025 |
|---|---|---|---|
| Images sold a day | 6 to 15 | 6 to 15 | n/d |
| Price | ¥400,000, up to double | ¥400,000, up to double | about ¥450,000 |
| Reseller share | 25% | 25% | n/d |
| Sales a year | ¥648M at 6 a day | same | ¥700M to ¥1,800M |
| Cost a year | ¥550M (life 200, running 350) | ¥650M (300 + 350) [I] | about ¥650M |

**What the accounts show now** [I]

| Per satellite a year | ¥M | How |
|---|---|---|
| Image sales, Q1 FY2027 | about 880 | ¥1,764M x 4 / 8 fully working |
| Depreciation in Q1 | about 317 | ¥633M x 4 / 8 |
| Other costs | about 330 | ¥666M x 4 / 8 |
| Depreciation at new cost of ¥2.2B | 440 | over five years |
| **Profit at new cost** | **about 110** | before scale gains |
| 2031 goal: sales | 830 | ¥30B / 36 |
| 2031 goal: costs | 750 | ¥27B / 36 |

**Sales per satellite do not rise in the company's own 2031 goal.** Growth comes from adding satellites, not from each earning more. [I]

**Implied use of capacity.** At ¥300,000 net an image, ¥880M is about 2,900 images a year, or 8 a day. That is 5% of the 160-a-day limit. [I] The defence fee is not priced per image, so this is only a guide. The room to sell more is large; demand, not supply, sets it.

| What moves 2031 operating profit [I] | Effect |
|---|---|
| Satellite life 4 years, not 5 | -¥4.0B |
| Life 6 years | +¥2.6B |
| Cost ¥1.8B each, not ¥2.2B | +¥2.9B |
| Foreign and private sales ¥6.5B, not ¥13.0B | up to -¥6.5B |
| Defence contract renewed at the FY2030 level | Keeps ¥17B of sales that otherwise end |

## Audit

| Check | Result |
|---|---|
| Accounts | 174 of 175 tie; the one gap is explained |
| Contract share x ¥69.7B | FY2027 gives ¥7.7B against image guidance of ¥8.0B: consistent |
| Backlog | Slides ¥75.2B of sales, annual report ¥75.2B: match |
| 2031 depreciation | 36 x ¥2.2B / 5 = ¥15.8B, against a ¥17B gap: consistent |
| QPS rival table | 11 working in October excludes the November launches. Synspective's own count is higher than QPS's |
| Not independently checked | Image quality claims, rivals' working satellites, unaudited ICEYE figures |

[px]: https://stockanalysis.com/api/symbol/a/tyo-464a/history?range=5Y&period=Daily
[q1]: https://www2.jpx.co.jp/disc/464A0/140120261014550614.pdf
[q1s]: https://www2.jpx.co.jp/disc/464A0/140120261014550627.pdf
[up]: https://www2.jpx.co.jp/disc/464A0/140120261014550601.pdf
[qa12]: https://www2.jpx.co.jp/disc/464A0/140120261221500103.pdf
[qa9]: https://www2.jpx.co.jp/disc/464A0/140120260925540309.pdf
[qa3]: https://www2.jpx.co.jp/disc/464A0/140120260325588452.pdf
[agm]: https://www2.jpx.co.jp/disc/464A0/140120260904531765.pdf
[rs]: https://www2.jpx.co.jp/disc/464A0/140120260917537658.pdf
[s19]: https://www2.jpx.co.jp/disc/464A0/140120261116580813.pdf
[fy26]: https://www2.jpx.co.jp/disc/464A0/140120260713591990.pdf
[corr]: https://www2.jpx.co.jp/disc/464A0/140120260803507644.pdf
[plan]: https://www2.jpx.co.jp/disc/464A0/140120260713592094.pdf
[rev7]: https://www2.jpx.co.jp/disc/464A0/140120260701586130.pdf
[cab]: https://www2.jpx.co.jp/disc/464A0/140120260401596291.pdf
[plpaid]: https://www2.jpx.co.jp/disc/464A0/140120260319585741.pdf
[pl]: https://www2.jpx.co.jp/disc/464A0/140120260304575960.pdf
[mod]: https://www2.jpx.co.jp/disc/464A0/140120260220566060.pdf
[s5b]: https://www2.jpx.co.jp/disc/464A0/140120260212556116.pdf
[fund]: https://www2.jpx.co.jp/disc/464A0/140120260114533233.pdf
[loan]: https://www2.jpx.co.jp/disc/464A0/140120260114533236.pdf
[award]: https://www2.jpx.co.jp/disc/464A0/140120251223525105.pdf
[hd]: https://www2.jpx.co.jp/disc/464A0/140120251201512383.pdf
[w1]: https://www2.jpx.co.jp/disc/55950/140120250114550239.pdf
[wdone]: https://www2.jpx.co.jp/disc/55950/140120250415516376.pdf
[fy25]: https://www2.jpx.co.jp/disc/55950/140120250609585109.pdf
[plan25]: https://www2.jpx.co.jp/disc/55950/140120250709511074.pdf
[fy24]: https://www2.jpx.co.jp/disc/55950/140120240711548241.pdf
[s5]: https://www2.jpx.co.jp/disc/55950/140120240911583492.pdf
[ipo]: https://www2.jpx.co.jp/disc/55950/140120231205599244.pdf
[ipoplan]: https://www2.jpx.co.jp/disc/55950/140120231205599247.pdf
[ar26]: https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100YYOW.pdf
[ar25]: https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100WLIK.pdf
[ar24]: https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100UAUL.pdf
[s1]: https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100S3N1.pdf
[lm1]: https://finance.logmi.jp/articles/380941
[lm7]: https://finance.logmi.jp/articles/385377
[news]: https://i-qps.net/news/
[modpr]: https://www.mod.go.jp/j/budget/release/pfi/satellite_constellation/pdf/20260220_02.pdf
[b01]: https://www.mod.go.jp/j/budget/release/pfi/satellite_constellation/pdf/20260311b_01.pdf
[b02]: https://www.mod.go.jp/j/budget/release/pfi/satellite_constellation/pdf/20260311b_02.pdf
[b11a]: https://www.mod.go.jp/j/budget/release/pfi/satellite_constellation/pdf/20260311a.pdf
[m0819]: https://www.mod.go.jp/j/budget/release/pfi/satellite_constellation/pdf/20250819.pdf
[req]: https://www8.cao.go.jp/space/comittee/dai124/siryou1-11.pdf
[cao32]: https://www8.cao.go.jp/space/comittee/02-jissyou/eisei-dai32/siryou3-2.pdf
[cas]: https://www.cas.go.jp/jp/gaiyou/jimu/pdf/r07r08_yosanan.pdf
[sa]: https://stockanalysis.com/quote/tyo/464A/forecast/
[k26]: https://kabutan.jp/stock/news?code=464A&b=n202610260860
[k27]: https://kabutan.jp/stock/news?code=464A&b=n202610271016
[k1210]: https://kabutan.jp/stock/news?code=464A&b=n202612101192
[kfire]: https://kabutan.jp/stock/news?code=464A&b=n202610270302
[yj]: https://finance.yahoo.co.jp/quote/464A.T
[jpx]: https://www.jpx.co.jp/equities/trading/domestic/06.html
[spx]: https://www.inkl.com/news/space-stocks-slump-as-blistering-rally-cools-after-spacex-market-debut
[synw]: https://www2.jpx.co.jp/disc/290A0/140120251114504009.pdf
[synq3]: https://www2.jpx.co.jp/disc/290A0/140120261113579609.pdf
[axs]: https://www.satellitetoday.com/imagery-and-sensing/2026/02/20/axelspace-and-synspective-lock-in-imagery-contracts-for-japanese-constellation/
[ihi]: https://www.satellitetoday.com/imagery-and-sensing/2025/10/16/ihi-orders-satellites-from-iceye-in-deal-to-assemble-satellites-in-japan/
[ice1]: https://iceye.com/newsroom/press-releases/iceye-leads-a-new-era-of-sovereign-intelligence-from-space-with-1b-funding-round
[ice2]: https://www.insurancejournal.com/news/international/2026/03/13/861819.htm
[esa]: https://earth.esa.int/eogateway/catalog/terrasar-x-esa-archive
[s1w]: https://sentiwiki.copernicus.eu/web/s1-mission
[umb]: https://umbra.space/pricing/
[up42]: https://docs.up42.com/data/terrasar-x
[up42c]: https://up42.com/pricing
[mk1]: https://www.precedenceresearch.com/synthetic-aperture-radar-market
[mk2]: https://marketintelo.com/report/commercial-sar-satellite-earth-observation-data-market
[mk3]: https://www.analysysmason.com/research/content/articles/earth-observation-growth-engine-sar/
[gmti]: https://www.defensenews.com/?p=70424
[twz]: https://www.twz.com/space/pentagons-plans-to-track-aircraft-from-orbit-accelerated-with-new-4b-spacex-deal
[p1]: https://stockanalysis.com/quote/tyo/290A/statistics/
[p2]: https://stockanalysis.com/stocks/pl/statistics/
[p3]: https://stockanalysis.com/stocks/bksy/statistics/
[p4]: https://stockanalysis.com/stocks/satl/statistics/
[p5]: https://stockanalysis.com/stocks/spir/statistics/
[p6]: https://stockanalysis.com/quote/tyo/402A/statistics/
[p7]: https://stockanalysis.com/quote/tyo/9412/statistics/
[mx]: https://www.satellitetoday.com/business/2023/05/03/maxar-goes-private-after-advent-international-deal-goes-through/
[mx10k]: https://www.sec.gov/Archives/edgar/data/1121142/000155837023001756/maxr-20221231x10k.htm
[ionq]: https://www.sec.gov/Archives/edgar/data/1824920/000119312526071562/ionq-20251231.htm
[spk]: https://ir.spire.com/news-events/press-releases/detail/251/
[spk2]: https://www.businesswire.com/news/home/20241112273569/en
[cls]: https://www.satellitetoday.com/earth-observation/2026/07/09/mda-space-vertically-integrates-in-eo-analytics-with-deal-to-acquire-majority-of-cls/
