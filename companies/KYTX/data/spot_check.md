# KYTX: inputs, checks and changes, 25 December 2026

Money in US$ millions unless stated. Three figures are bear / base / bull. "Version 1" is what the reviewer saw. "First" is what I wrote before I had seen any value. Where it says "same", nothing changed. Bold marks what changed after the review. Parts 5 and 6 give the reasons and the effect. Part 7 is the second round. The reasons are those on the Inputs tab.

# Part 1. Every input, its earlier values and its reason

| Input | Now | Version 1 | First | Reason | Source |
|---|---|---|---|---|---|
| Probability (`prob`) | 45% / 30% / 25% | same | 50% / 30% / 20% | Twenty cell and gene drugs of small companies, cancer and failures in: 9 sell like my bear, 6 like my base, 5 like my bull. A thin list: each name is 5 points. Odds tab, section C | Odds tab |
| Discount rate (`wacc`) | 11% | same | same | Same as the other one-drug companies on this list. Trial and FDA risk sits in the odds | Judgment |
| Chance of a safety event: a death that stops trials (`ps`) | **27% / 29% / 37%** | 35% / 26% / 18% | same | No death in just over 100 people. Three rivals had deaths. The chance grows with the number of patients treated until the myasthenia result: 73, 83 and 119. Odds tab, section D | Odds tab ; https://www.healio.com/news/rheumatology/20260902/three-deaths-halt-novartis-car-tcell-trials-in-autoimmune-diseases |
| After it: chance of myasthenia approval, times (`ps_mg`) | 0.55 | same | same | Novartis stopped its trial for good after three deaths, Cabaletta was put on hold after one | https://www.healio.com/news/rheumatology/20260902/three-deaths-halt-novartis-car-tcell-trials-in-autoimmune-diseases |
| After it: patients, times (`ps_pt`) | **0.65** | 0.6 / 0.65 / 0.75 | same | Elevidys lost about half of its sales pace after deaths. No source says the bull suffers less | companies/KYTX/data/research.md |
| After it: myasthenia result later by (`ps_q`) | 3 | same | same | A hold of some months, then new starts | Judgment |
| After it: odds of a good buyer, times (`ps_to`) | 0.5 | same | same | Buyers wait | Judgment |
| Refused at first over the factory (`pf`) | 17% | same | same | 3 of 20, plus two points: the main factory had never had an FDA inspection in November 2025 | Odds tab ; https://www.pharmamanufacturing.com |
| Refused at first over the data (`pd`) | 16% | same | same | 3 of 20, plus one point: 26 patients, no control group, and placebo has fooled this field once. The walking gain is far beyond drift, and the review is a priority one | Odds tab |
| After a safety event: refused over the factory (`pfs`) | **20%** | 23% | same | More questions. Only half of the patients at risk are treated before the decision, so half of the increase | Judgment |
| After a safety event: refused over the data (`pds`) | **25%** | 35% | same | The FDA may want more patients first. Half of the increase, for the same reason | Judgment |
| Approved in the end after a factory refusal (`fixf`) | 85% | same | same | 6 of 7 on the list | Odds tab |
| Approved in the end after a data refusal (`fixd`) | 25% | same | same | 1 of 3 so far (RP1). A small company has less time | Odds tab |
| How much later, in quarters (`dl`) | 7 / 5 / 4 | same | same | Middle of six factory refusals: 21 months. Fastest 12 | Odds tab |
| Chance that myasthenia wins its final trial (`pw`) | **69%** | 72% | same | Odds tab, section E | Odds tab |
| Chance of approval after that win (`pa`) | 85% | same | same | Odds tab, section E | Odds tab |
| Quarter of the myasthenia result, counted from the end of 2026 (`tmq`) | **7** | 8 / 6 / 5 | same | Third quarter of 2028. Enrollment ends mid-2027 by the company plan, then 24 weeks. The first filing slipped by half a year. The registry still says September 2027, which cannot be | https://clinicaltrials.gov/study/NCT06193889 |
| Quarters from that result to the first sale (`lagm`) | **8 / 6 / 4** | 7 / 6 / 5 | same | Filing takes three to five months, then eight months of review or more. Bear waits a year longer than bull | https://stockanalysis.com/stocks/kytx/transcripts/531151-study-result/ |
| Stiff person: US patients diagnosed, with the antibody (`diag`) | 1,800 / 2,800 / 4,500 | same | 1,350 / 2,600 / 4,500 | Bear: Danish rate, 1,350, a third higher because Denmark tests less. Base: Between Denmark (1,350) and Colorado (3,400 with the antibody). Bull: Company's 6,000 less a quarter without the antibody. Only 59 of 273 people with the billing code had the disease | https://pmc.ncbi.nlm.nih.gov/articles/PMC13412219/ ; https://pubmed.ncbi.nlm.nih.gov/39621949/ |
| Not helped enough by today's drugs (`fail`) | 35% / 37% / 42% | same | 33% / 37% / 42% | The company says 2,000 to 2,500 of 6,000. In one study a third of patients got nothing from IVIg | https://www.sec.gov/Archives/edgar/data/1994702/000119312526168287/d100817dex991.htm ; https://pubmed.ncbi.nlm.nih.gov/35798561/ |
| Fit and willing (`fit`) | 65% / 70% / 80% | same | 60% / 70% / 80% | Chemotherapy, weeks near a hospital, 81% needed rescue drugs. 85% of 20 busy doctors would use it, but that was the company's survey | https://jamanetwork.com/journals/jamaneurology/fullarticle/2856388 |
| Within reach of a center (`reach`) | 55% / 70% / 85% | same | 50% / 70% / 85% | About ten centers at launch, said to see half of the ready patients. More open later | https://stockanalysis.com/stocks/kytx/transcripts/648370-status-update/ |
| New patients a year (`newd`) | 200 / 370 / 750 | same | 147 / 370 / 750 | Bear: Danish rate, 0.43 a million, is 147. Rounded up. Base: Between Denmark and Colorado. Bull: Colorado, 944, less those without the antibody | https://pubmed.ncbi.nlm.nih.gov/39621949/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC13412219/ |
| Deaths in the pool a year (`mort`) | 4.8% | same | same | 48 per 1,000 patient years in Denmark | https://pmc.ncbi.nlm.nih.gov/articles/PMC13412219/ |
| Share of the pool treated a year at full pace (`pace`) | 15% / 22% / 25% | same | same | Hemgenix treated about 100 people in three years, bluebird 26 in a year, Zevaskyn 15 in half a year. Hospitals must agree each case with the insurer | https://www.sec.gov/Archives/edgar/data/1293971/000129397124000010/exhibit99120240324.htm ; https://www.investing.com/news/transcripts/abeona-at-stifel-2026-healthcare-conference-launch-gains-and-pipeline-bet-93CH-5019182 |
| Years to full pace (`ry`) | 4.5 / 3.5 / 3 | same | same | Autolus was still growing after two years, Abeona after one | Judgment |
| Fewer patients until October 2028: Medicare pays hospitals too little (`med`) | 25% / 17.5% / 7.5% | same | same | Half of patients are on public plans. The flat rate leaves the hospital about $125,000 short. Extra pay cannot start before October 2028 | https://www.hfma.org/wp-content/uploads/2026/08/510155-FY-2027-IPPS_LTCH-PPS-Final-Rule-Summary.pdf ; https://www.cms.gov/medicare/payment/prospective-payment-systems/acute-inpatient-pps/new-medical-services-and-new-technologies |
| Myasthenia: share of new starts at full pace (`sh`) | 0.8% / 2.2% / 4% | same | same | Bear: Like a drug that doctors keep for the last step. Base: About one in five of the 10% to 11% who resist drugs. Bull: Four in ten of them. Cartesian's drug, with no chemotherapy, gets 1.8%, 4% and 7.5% | companies/RNAC, inputs.py and Launches tab ; https://pmc.ncbi.nlm.nih.gov/articles/PMC7109164/ |
| Years to full pace (`rym`) | 4.5 / 4 / 3.5 | same | same | Centers are open by then | Judgment |
| Income from partners abroad, % of US sales, from 2031 (`eu`) | 0% / 3% / 6% | same | same | As for Cartesian. No filing plan yet | companies/RNAC, inputs.py and Launches tab |
| Net price of the one infusion, mid-2028 (`px`) | 0.5 / 0.64 / 0.76 | same | same | Bear: What cancer CAR-T costs. Base: Tecelra listed at $0.727m. Less a tenth in rebates and unpaid cases. Bull: A "significant premium" to $0.5m to $0.6m, net | https://www.fiercepharma.com/pharma/adaptimmune-scores-fda-nod-first-engineered-cell-therapy-solid-tumor ; https://stockanalysis.com/stocks/kytx/transcripts/745855-morgan-stanley-24th-annual-global-healthcare-conference/ |
| Price growth a year (`pg`) | 1% / 2% / 2.5% | same | 0 / 1% / 2% | Drug makers pay a penalty to Medicare above inflation | Judgment |
| Cost to make and ship a dose (`vc`) | 0.19 / 0.15 / 0.12 | same | same | Published $0.10m, plus failed batches, transport and a maker's margin | https://bioprocesstools.com/blog/cell-therapy-manufacturing-cost-analysis/ |
| Plant slots and yearly minimums (`fixc`) | **21 / 24 / 27** | 32 / 35 / 38 | same | Blacked out in the contract. Autolus sold 41.2 in the third quarter with cost of sales of 17.9 (57% margin), Abeona 13.5 with 5.7 (58%). Less doses, royalties and write-downs that leaves a fixed cost of about 17 to 37 a year at Autolus and 14 to 19 at Abeona. Two outside makers add their own margin | https://www.sec.gov/Archives/edgar/data/0001730463/000173046326000148/autl-20260930.htm ; https://www.sec.gov/Archives/edgar/data/0000318306/000149315226050609/ex99-1.htm |
| Part of that paid while approval is late (`fixl`) | 50% | same | not in the first list | The contract has minimum volumes in some years and exit fees | companies/KYTX/data/research.md |
| Royalty to NIH and others (`roy`) | 4.5% / 4% / 3.5% | same | same | Low single digits, 3% in the dossier, plus small ones | https://www.sec.gov/Archives/edgar/data/1994702/000119312526126242/kytx-20251231.htm |
| Paid to NIH on the first approval (`m1`) | 5 | same | same | 5.7 in all, part already paid | https://www.sec.gov/Archives/edgar/data/1994702/000119312526126242/kytx-20251231.htm |
| Research, fourth quarter of 2026, cash (`rq0`) | 25.5 | same | same | 27.0 in the third quarter, less its part of share pay | https://www.sec.gov/Archives/edgar/data/1994702/000119312526457043/kytx-20260930.htm |
| Research, first quarter of 2027, cash (`rq1`) | 25 | same | same | Same pace | https://www.sec.gov/Archives/edgar/data/1994702/000119312526457043/kytx-20260930.htm |
| Research, second quarter of 2027, cash (`rq2`) | 25 | same | same | Same pace | https://www.sec.gov/Archives/edgar/data/1994702/000119312526457043/kytx-20260930.htm |
| Overhead, fourth quarter of 2026, cash (`gq0`) | 13.5 | same | same | 15.9 in the third quarter, less its part of share pay | https://www.sec.gov/Archives/edgar/data/1994702/000119312526457043/kytx-20260930.htm |
| Overhead, first quarter of 2027, cash (`gq1`) | 16 | same | same | Sales team hired before the decision | https://www.sec.gov/Archives/edgar/data/1994702/000119312526457043/kytx-20260930.htm |
| Overhead, second quarter of 2027, cash (`gq2`) | 16 | same | same | Same | https://www.sec.gov/Archives/edgar/data/1994702/000119312526457043/kytx-20260930.htm |
| Paid to Kite in the fourth quarter of 2026 (`kite`) | 3.8 | same | same | Due by 31 December. I assume cash, not shares | https://www.sec.gov/Archives/edgar/data/1994702/000119312526457043/R15.htm |
| Research a year after a yes on time, until the myasthenia result (`rd_o`) | **90** | 88 / 90 / 100 | same | 108 a year now. The filing work ends, the trial goes on. The same in every case: nobody knows the case yet | https://www.sec.gov/Archives/edgar/data/1994702/000119312526457043/kytx-20260930.htm |
| Selling and overhead a year, same time (`sg_o`) | **85** | 75 / 85 / 110 | same | 64 a year now with share pay, plus the launch. Autolus and Iovance spend 120 to 150 | https://www.sec.gov/Archives/edgar/data/1994702/000119312526457043/kytx-20260930.htm |
| Research a year while approval is late (`rd_l`) | **86** | 82 / 86 / 98 | 80 / 84 / 92 | New factory runs, the trial goes on | Judgment |
| Selling and overhead a year while late (`sg_l`) | **55** | 48 / 55 / 72 | 48 / 50 / 55 | Most of the sales team is let go. 9% to 25% cuts are usual | Judgment |
| Extra cost of answering the refusal (`rem`) | **15** | 20 / 15 / 12 | not in the first list | New batches and a second filing | Judgment |
| Research a year after a final refusal, until the myasthenia result (`rd_n`) | **60** | 55 / 60 / 65 | same | Only that trial | Judgment |
| Selling and overhead a year, same time (`sg_n`) | **32** | 30 / 32 / 36 | same | Back to the level of 2025 | https://data.sec.gov/api/xbrl/companyfacts/CIK0001994702.json |
| Research a year after a myasthenia win (`rd_1`) | 35 / 42 / 75 | same | 45 / 55 / 75 | Follow-up of patients for 15 years, next uses | Judgment |
| Selling and overhead a year between that win and its first sale (`sg_p`) | 65 / 80 / 110 | same | 70 / 85 / 110 | As before | Judgment |
| Selling and overhead a year with both on sale (`sg_1`) | 75 / 100 / 160 | same | 85 / 110 / 160 | Iovance about 150 at 486 of sales | companies/KYTX/data/research.md |
| Research a year after a myasthenia failure (`rd_x`) | 15 / 20 / 30 | same | same | Cut to one drug | Judgment |
| Selling and overhead a year, same time (`sg_x`) | 42 / 52 / 75 | same | same | Catalyst ran one rare-disease drug on 37 in 2019 | companies/RNAC, inputs.py and Launches tab |
| From 2031 a weak seller cuts costs by (`cut`) | 20% / 20% / 0% | same | not in the first list | Firms with one weak drug cut 20% to 25% | companies/RNAC, Deals tab |
| Growth of those costs a year (`inf`) | 2.5% | same | same | Inflation | Judgment |
| Capital spending a year (`cx`) | 1 / 2 / 4 | same | same | No plant of its own | Judgment |
| Working capital, % of income (`wc`) | 20% | same | same | Hospitals pay in about two months | Judgment |
| A large owner still pays this part of research (`brd`) | 60% | same | same | It drops the search for new drugs | Judgment |
| and this part of selling and overhead (`bsg`) | 45% | same | same | It has its own hospital sales team | Judgment |
| and this part of the plant cost (`bfx`) | 70% | same | same | It can fill or leave slots | Judgment |
| Shares sold before the FDA day, chance times size (`r0`) | **60** | 10 | 10 | 11 of 17, times 28% of market value | Part 7 |
| and how far under today's price (`r0d`) | **15%** | 5% | 5% | Record 2% plus 6% fees. Kyverna 27% once | Part 7 |
| After a refusal: weight of the record (`refv`) | **100%** | none | none | A holder can sell at that price | Part 7 |
| Refused over the factory, times cash less loan (`rmp`) | **2.95** | none | none | Average of seven | Part 7 |
| Refused over the data, the same (`rmd`) | **2.11** | none | none | Average of seven | Part 7 |
| Years until that price (`rt`) | **0.375** | none | none | Middle of three to six months | Part 7 |
| After a safety event: part of the market prices that holds (`rz`) | **50%** | none | none | Half of those events come after the FDA day | Part 7 |
| After a yes: chance of a sale near the market (`mkw`) | **6 of 11** | none | none | Count | Part 7 |
| and that price, times today's (`mkr`) | **1.02** | none | none | 1.08 less 6% in fees | Part 7 |
| New shares sold just after a yes on time (`r1`) | **150** | 120 / 150 / 175 | same | The company sold $98.7m net three days after its best news | https://www.sec.gov/Archives/edgar/data/1994702/000119312526126242/kytx-20251231.htm |
| Discount and fees on shares sold between the FDA day and the myasthenia result (`d1`) | **25%** | 30% / 25% / 20% | same | December 2025: 27% under the last close. One price needs one discount | Deals tab |
| The same after a refusal (`dn`) | 35% | same | same | Worse than after good news. Also used after a safety event | Judgment |
| The same after the myasthenia result (`d2`) | 20% / 15% / 10% | same | same | Deals after wins: 5% to 27% | Deals tab |
| Lowest cash (`minc`) | 40 | same | same | The loan has a cash floor from 28 February 2027. The amount is blacked out. This is the whole loan | https://www.sec.gov/Archives/edgar/data/1994702/000119312526344607/kytx-ex10_4.htm |
| Loan, yearly cost (`lr`) | 10.8% | same | same | Works out at 10.8% | https://www.sec.gov/Archives/edgar/data/1994702/000119312526126242/kytx-20251231.htm |
| Closing: staff, trials, leases, factory exit (`wu_s`) | 32 / 28 / 24 | same | same | About 130 people, a running trial, leases of 7.5, exit fees to the factory | https://www.sec.gov/Archives/edgar/data/1994702/000119312526126242/kytx-20251231.htm |
| Unpaid bills settled (`bills`) | **20.3** | 24 | same | Payables of 3.4 and other current liabilities of 21.7, less leases, less the 3.75 for Kite that is paid before | https://www.sec.gov/Archives/edgar/data/1994702/000119312526457043/kytx-20260930.htm |
| Price for what is left (`wu_a`) | 0 / 8 / 15 | same | same | Owners without a product got 0 to 12 | Deals tab |
| Chance of a good buyer (`qto`) | **23.5%** | 20% | same | 4 of 17 | Deals tab |
| It pays this share of the drugs' worth to it (`be`) | 100% | same | same | Up to that worth | Deals tab |
| A buyer in a sale from weakness pays (`bw`) | 50% | same | same | One bidder | Deals tab |
| Chance of finding that weak buyer (`qwk`) | 60% | same | same | Owners who ran short | Deals tab |
| Lowest real deal (`blo`) | 55 | same | 25 / 55 / 55 | Tecelra | Deals tab |
| Highest real deal (`bhi`) | 7,800 | same | same | Arcellx. Never binds here | Deals tab |
| Multiple sclerosis, worth to a buyer or a company that goes on (`oth`) | 0 / 0 / 25 | same | same | Bear: No money for it. Base: No money for it. Bull: About 10% odds of a drug worth 700 to a partner, less its trials, discounted. Eight patients so far | companies/KYTX/data/research.md |
| Growth in 2037, both on sale (`g36`) | 0% / 2% / 4% | same | same | One infusion, new patients only | Judgment |
| Growth in 2037, stiff person alone (`g36x`) | 0% | same | same | New cases only | Judgment |
| Market value without cash / sales at end 2036, both on sale (`ms_s`) | 1.5 / 3 / 4.5 | same | same | Peers without argenx and Krystal: 1.9 to 6.8 times. One-time cells: Autolus 3.4, Legend 1.9 | Comps tab |
| The same, stiff person alone (`msx`) | 0.9 / 1.8 / 2.7 | same | same | 60% of that | Judgment |
| Terminal growth (`tg`) | 0% / 1% / 1.5% | same | same | NIH patent ends 2035, up to 5 years more. Close copies are barred for 12 years | https://www.sec.gov/Archives/edgar/data/1994702/000119312526126242/kytx-20251231.htm |
| Return on new capital after 2036 (`ronic`) | 11% / 11% / 14% | same | same | Near the discount rate | Judgment |
| Tax rate (`tax_rate`) | 25% | same | same | 21% federal plus state | Judgment |
| Usable tax losses (`nol0`) | 340 | same | same | $245m federal at end 2025 plus most of 2026 | https://www.sec.gov/Archives/edgar/data/1994702/000119312526126242/kytx-20251231.htm |
| Share of profit they can offset (`nol_l`) | 80% | same | same | US rule | Judgment |
| Interest on cash (`yc`) | 3.8% | same | same | Near short-term rates | https://www.sec.gov/Archives/edgar/data/1994702/000119312526457043/kytx-20260930.htm |
| Share of share pay in research (`sbc_rnd`) | 40% | same | same | Not a driver | Judgment |
| Share of annual revenue: Stiff person syndrome, after the odds (`ph_sp`) | 100% / 25% / 25% | same | same | Shown only: the Val tabs give the quarters | Judgment |
| Share of annual revenue: Myasthenia gravis, after the odds (`ph_mg`) | 100% / 25% / 25% | same | same | Shown only: the Val tabs give the quarters | Judgment |
| Share of annual revenue: Old partner income (`ph_pt`) | 100% / 25% / 25% | same | same | Shown only: the Val tabs give the quarters | Judgment |
| US myasthenia patients who start a branded drug (`starts`) | 13,000 / 17,600 / 20,000 in 2036, from 13,300 today | same | same | The same as companies/RNAC, so the two memos agree: 11,088 new patients on eight brands in nine months of 2026, 90% of them with the right antibody | companies/RNAC, inputs.py |
| Share left after later rivals (`riv`) | 53% / 80% / 90% in 2036 | same | same | The same as companies/RNAC | companies/RNAC, inputs.py |

# Part 2. Checked against filings and sources

XBRL is `shared/data/raw/facts_KYTX.json`. 10-Q is accession 0001193125-26-457043, 10-K is 0001193125-26-126242.

| # | Figure | In the model | In the source | Where |
|---|---|---|---|---|
| 1 | Cash and securities, 30 September 2026 | 170.572 | 31.818 + 138.754 = 170.572 | XBRL, 10-Q |
| 2 | Loan on the books | 24.958 | 24.958 | XBRL, 10-Q |
| 3 | Shares, 6 November 2026 | 63.221970M | 63,221,970 | XBRL, 10-Q cover |
| 4 | Options and average strike | 9.939M at $6.08 | 9,939,059 at $6.08 | XBRL, 10-Q |
| 5 | Research, third quarter 2026 | 27.0 with share pay, 25.5 cash used ahead | 27.023 | XBRL, 10-Q |
| 6 | Overhead, third quarter 2026 | 15.9 with share pay, 13.5 cash in Q4 | 15.876 | XBRL, 10-Q |
| 7 | Net loss, third quarter 2026 | 41.9 | 41.941 | XBRL, 10-Q |
| 8 | Cash used by operations, nine months 2026 | 117.3 | 117.270 | XBRL, 10-Q |
| 9 | Net loss 2025 | 161.3 | 161.307 | XBRL, 10-K |
| 10 | Research 2025 | 133.7 | 133.720 | XBRL, 10-K |
| 11 | Payables, and all current liabilities | 3.4 and 25.1, bills of 20.3 in a closing, without the 3.75 for Kite | 3.402 and 25.136 | XBRL, 10-Q |
| 12 | Equity, 30 September 2026 | 133.154 | 133.154 | XBRL, 10-Q |
| 13 | December 2025 share sale | $7.50 against $10.24, 26.8% under | 13.33M at $7.50, last close 10.24 | [Prospectus](https://www.sec.gov/Archives/edgar/data/1994702/000121390025123032/ea0270045-424b5_kyverna.htm) and price file |
| 14 | FDA date | 15 June 2027 | 15 June 2027, priority review | Company release of 15 December 2026 |
| 15 | Denmark: rate, new cases, deaths | 0.39 per 100,000, 0.43 a million a year, 4.8% a year | the same | [PMC13412219](https://pmc.ncbi.nlm.nih.gov/articles/PMC13412219/), page read |
| 16 | Cabaletta: all trials on hold | 22 December 2026 | FDA told the company on 22 December, 8-K on 23 December | [Streetwise Reports](https://www.streetwisereports.com/article/2026/12/24/pharma-co-faces-fda-clinical-hold-across-rese-cel-trials-following-patient-death.html), page read by a tool, the 8-K itself not opened. New since the dossier |
| 17 | Last close | $5.29 on 24 December 2026 | 5.29 | shared/data/raw/px_KYTX.json. The dossier uses $5.17 of the 23rd |
| 18 | Autolus, third quarter 2026 | 57% gross margin | Sales 41.238, cost of sales 17.927. Nine months 113.128 and 62.963, 44% | [10-Q](https://www.sec.gov/Archives/edgar/data/0001730463/000173046326000148/autl-20260930.htm), read. Version 1 had -18% |
| 19 | Abeona, third quarter 2026 | 58% gross margin | Sales 13.491, cost of sales 5.713. Nine months 33.591 and 12.586, 63% | [Release](https://www.sec.gov/Archives/edgar/data/0000318306/000149315226050609/ex99-1.htm), read. Version 1 had 30% |
| 20 | Kite, last payment | 3.8 paid in the fourth quarter of 2026 | Due by 31 December 2026, a current liability | [10-Q note](https://www.sec.gov/Archives/edgar/data/1994702/000119312526457043/R15.htm) |

One tag needed a repair: in the first quarter of 2026 the loan (24.812) sits under another tag in the filing. I moved it to debt. The balance sheet ties.

**Which margin is which.** All figures in rows 18 and 19 are US GAAP product sales less US GAAP cost of sales, before research. The data site puts research into the cost of revenue. For Abeona, 13.49 less 5.71 less 3.67 of research is its "gross profit" of 4.11. Autolus includes $1.9M of write-downs and $1.6M of royalties. Iovance's 60% leaves out depreciation and amortization. Stock made before an approval may flatter new sellers, and neither release says by how much.

# Part 3. What changed in version 1, before the review

**Before any value was seen.** I first looked only at sales and costs. The bear and base were weaker than the evidence, so I raised their patients (bear to 1,800, base to 2,800, and the steps after that), raised price growth by up to one point, and cut the research and sales costs after myasthenia in bear and base. Bull patients did not change.

| Step | Bear | Base | Bull | Odds | Weighted |
|---|---|---|---|---|---|
| 1. First value seen | 0.38 | 0.75 | 11.52 | 50/30/20 | 2.72 |
| 2. A weak seller cuts costs by 20% from 2031. A good buyer can also come on the FDA day | | | | | 2.93 |
| 3. Lowest deal $55M in bear too. A refusal costs money to answer, higher spending while late, and the worse share discount after it | | | | | 3.02 |
| 4. Half of the plant minimums run on during a delay | 0.65 | 1.30 | 11.46 | 50/30/20 | 3.01 |
| 5. Case odds tied to the list, with lines from the model's own sales in 2032 | 0.65 | 1.30 | 11.46 | 45/30/25 | 3.55 |

Why step 5. My first lines were $100M and $374M a year, set from targets I had in mind. The model sells $24M, $154M and $568M in 2032. A name on the list belongs to the case it is nearest to, so the lines are $60M and $296M. That rule would hold whichever way the value moved. It raised the value by 54 cents. The direction was plain before the run, so a reader should test this step first.

**Every run of version 1 said too dear on price.** The word changed through the trial. With the odds of step 4 the start range after a myasthenia win ends at $5.25, under the price of $5.29. That is Avoid. With step 5 it ends at $6.26. That is Watch. With the very first inputs of Part 1 it ends at $4.80. The border is a bull weight of 20.2%, about four names of twenty.

**Added on the last day, no change in value:** the table of what breaks the Watch (Events tab, section C), the share price test for new shares (WhatIf tab), and the chance of each ending (Odds tab).

# Part 4. Known weak points

- **After a refusal I use market prices, after a yes my own value.** The market pays more than I think the drug is worth, so this flatters the refusal. The ratio of 0.77 to the day before fits the record of 0.78.
- **On the day of a yes the board first looks for a buyer.** 69% of the clean futures after a yes end in a sale that day. If nobody ever paid a good price, fair value is 2.21.
- **New shares after a yes** sell near the market in 6 of 11 futures. If they never did, fair value is 2.52. Always: 2.69.
- **The safety odds are rounded from patient counts by hand** (3, 13 and 49 paying patients). The workbook counts 3, 15 and 58, which would give 27 / 30 / 39%, not 27 / 29 / 37%. I kept the inputs written down before the run.
- **The case lines** of $60M and $296M were set from the sales of version 1. The sales of today would give 57 and 274. Papzimeos at $292M would then be a bull, 30%, and fair value 2.90. The range after a trial win would then reach today's price. I kept the lines, because moving them after seeing a value was the mistake of version 1.

# Part 5. After the review: every input settled before the rerun

Written on 25 December 2026, before the new model existed, so no value of the new model was known. I did know the first version ($3.55) and the reviewer's figure ($2.93). Where a source could be opened I opened it.

| Input | Was | Now | Why |
|---|---|---|---|
| Who knows the case | The board, the market and the buyer knew it on the FDA day | Nobody knows it on the FDA day or on the day of the myasthenia result. The case shows after a year of sales | You can know what the FDA said and what a trial showed. Sales of 2032 you cannot. Same cure as companies/RNAC |
| Who knows about approval | On the day of a trial win the model knew if the FDA would later approve | Known only at the decision | Same error, found by me |
| Who knows if a refusal can be repaired | The model knew on the refusal day | Known when the new decision comes, 4 to 7 quarters later. Until then it spends the money for an answer, or it drops the drug and runs only the myasthenia trial | Same error, found by me |
| Plant slots and yearly minimums (`fixc`) | 32 / 35 / 38 | **21 / 24 / 27** | Own releases: Autolus $41.2M of sales and $17.9M cost of sales, 57% margin. Abeona $13.5M and $5.7M, 58%. Take $0.09M to $0.15M a dose, royalties and write-downs away, and a fixed cost of $17M to $37M a year is left at Autolus (nine months) and $14M to $19M at Abeona. Two outside makers want their own margin, so I stay above Abeona. At $165M of sales, base then gives 58%, against 57% at Autolus |
| Unpaid bills in a closing (`bills`) | 24 | **20.3** | The $3.75M owed to Kite was in both places |
| Chance of a good buyer (`qto`) | 4 of 20 | **4 of 17, 23.5%** | The three refused firms leave the count, because after a refusal the model has no buyer at all. The firms still on their own stay in: nobody bought them. I do not go to 4 of 10, which leaves out every firm that did not sell |
| A board that looks for a buyer and finds none | Had to sell cheaply or close | Can still go on alone if that is worth more | Nothing forces a sale |
| A refused drug sold the same day | At full price | **No sale after a refusal**, until a trial win or an approval | My own Deals tab: none of three was bought |
| Buyer's worth of the drug on the FDA day | Left out the buyer's own spending until the trial result | Counted | Error found by me |
| New shares until the case is known | Priced at each case's own worth, up to $16.50 in the bull | **One price, averaged over all that is still open** | The buyer of new shares knows the FDA news, no more |
| Discount on them (`d1`, `dn`) | 30 / 25 / 20%, and 35% after a refusal | **25%** in every case. 35% after a refusal or a safety event | One price needs one discount. December 2025: 27% |
| Budget until the case is known | Each case its own | The base budget for all, and $150M of new shares after a yes | Same reason |
| Chance of a safety event (`ps`) | 35 / 26 / 18% | **27 / 29 / 37%** | One rule: no death in 100 patients so far, and one in 100 was as likely as none before we looked. Then the chance over the next n patients is n / (200 + n). About 70 in trials by the third quarter of 2028, plus 3, 13 and 49 paying patients. More patients, more risk |
| Patients after such an event (`ps_pt`) | 0.60 / 0.65 / 0.75 | **0.65** in every case | No source says the bull suffers less |
| Refusal odds after such an event (`pfs`, `pds`) | 23% and 35% | **20% and 25%** | Only about half of those patients are treated before June 2027. A later death cannot sway that decision. Halfway to the old figures |
| Day of the myasthenia result (`tm`) | End 2028, mid-2028, early 2028 | **Third quarter of 2028** in every case | The average of my old dates, 6.7 quarters. The date does not tell who will buy the drug. The registry still says September 2027, which cannot be: enrollment ends in mid-2027 and the test is at 24 weeks |
| From there to the first sale (`lagm`) | 7 / 6 / 5 quarters | **8 / 6 / 4** | Keeps the old launch dates of the cases |
| Chance of a myasthenia trial win (`pw`) | 72% | **69%** | Rule: half the general record, half the record of the trials most like it. General: 53% in nerve, 60% in rare, 65% in immune disease, average 59%. Like it: 13 of 17 final placebo trials of drugs in this disease, 76%, and 4 of 5 trials of CAR-T against usual care, 80%, average 78%. Lists below |
| Case odds (`prob`) | 45 / 30 / 25 | **Same** | One rule for both lists: all cell and gene drugs approved since 2010, cancer in, losers in, no figure counts as zero. Reasons below |

**The rule for the lists.** Cancer drugs stay in both. A dose that is given once, after chemotherapy, in a hospital with a CAR-T team meets the same limits whatever the disease. The other choice is fair too, and leaves 14 names with 2 bulls (50 / 36 / 14%), or 1 of 6 on the list of drugs made for each patient. Both are tested. **The list is thin:** 5 of 20 fits any true share from about 9% to 49%, and each name moves the odds by 5 points. Papzimeos misses the bull line by $4M. RNAC also uses 21 ordinary drugs for nerve and immune diseases, 10 of which would be bulls here. I leave them out: patients refill those drugs, need no chemotherapy and can go to any clinic.

**The myasthenia list.** Final trials of a drug against placebo in generalized myasthenia, with a published main result. Won: [ADAPT](https://pubmed.ncbi.nlm.nih.gov/34146511/), [ADAPT SERON](https://www.ajmc.com/view/adapt-seron-trial-shows-positive-results-for-seronegative-gmg), [MycarinG](https://pubmed.ncbi.nlm.nih.gov/37059507/), [RAISE](https://pubmed.ncbi.nlm.nih.gov/37059508/), [CHAMPION](https://pubmed.ncbi.nlm.nih.gov/38319212/), [Vivacity-MG3](https://pubmed.ncbi.nlm.nih.gov/39862879/), [LUMINESCE](https://pubmed.ncbi.nlm.nih.gov/39862880/) (a small gain), [MINT](https://pubmed.ncbi.nlm.nih.gov/40202593/), [PREVAIL](https://pubmed.ncbi.nlm.nih.gov/42507440/), [NIMBLE](https://pubmed.ncbi.nlm.nih.gov/42030965/), [batoclimab in China](https://pmc.ncbi.nlm.nih.gov/articles/PMC10913013), [batoclimab, Immunovant](https://www.immunovant.com/investors/news-events/press-releases/detail/71/immunovant-announces-positive-results-for-batoclimab), [telitacicept in China](https://www.neurologylive.com/view/telitacicept-moves-forward-global-phase-3-study-generalized-myasthenia-gravis). Lost: [REGAIN](https://pubmed.ncbi.nlm.nih.gov/29066163/), mycophenolate [twice](https://pubmed.ncbi.nlm.nih.gov/18434638/) [in 2008](https://pubmed.ncbi.nlm.nih.gov/18434639/), [tacrolimus](https://pubmed.ncbi.nlm.nih.gov/21784757/). My "11 of 12" had no list behind it and is gone. I may have missed old trials.

**CAR-T against usual care.** Won: [ZUMA-7](https://pubmed.ncbi.nlm.nih.gov/34891224/), [TRANSFORM](https://pubmed.ncbi.nlm.nih.gov/35717989/), [KarMMa-3](https://pubmed.ncbi.nlm.nih.gov/36762851/), [CARTITUDE-4](https://pubmed.ncbi.nlm.nih.gov/37272512/). Lost: [BELINDA](https://pubmed.ncbi.nlm.nih.gov/34904798/).

**Why 69% here and 52% in companies/RNAC, the same disease.** Cartesian must beat a dummy drug on a count of patients who improve, and 44% to 52% of dummy patients did so in two recent trials. Its own mid-stage gap was modest. Kyverna is compared with usual care, both sides know what they get, and its seven patients improved by 8.3 points against about 2 on a dummy drug. That makes a win more likely and the proof weaker. Seven patients without a control group is why I do not go above 69%.

**Errors that made the value too low, looked for once:** plant cost, bills counted twice, forced cheap sale, refusal odds after a late safety event, buyer count with refused firms in it.

**Errors that made it too high, looked for once:** known case, known approval, known repair, price of new shares, sale of a refused drug, buyer's own spending left out, safety better with more patients, old trial date in the bull, trial odds without a source.

# Part 6. The rerun after the first round

All inputs of Part 5 went in together, and I ran the model once. No input changed after that. I added three what-if runs later (lower research after a refusal, buyers after a refusal, an early trial result) and a separate range for a win that follows a yes.

| | Version 1 | Version 1 with only the new inputs | Now |
|---|---|---|---|
| Bear / base / bull | 0.65 / 1.30 / 11.46 | 0.69 / 1.40 / 9.33 | 1.58 / 1.57 / 1.76 |
| Weighted | 3.55 | 3.06 | 1.62 |
| Start buying | 2.82 to 3.95 | | 1.20 to 1.65 |
| Strict start range | 2.18 to 2.96 | | 1.18 to 1.60 |

**Each new input alone, on the version 1 model:** plant cost +0.17, buyers +0.08, one budget +0.06, refusal odds after a safety event +0.03, bills 0.00, share discount and size -0.01, patients after an event -0.02, trial odds -0.13, dates -0.25, safety odds -0.47. They overlap. Together -0.49.

**Who knows what** takes off the other 1.44: nobody knows the case, the later approval or the repair, new shares have one price, a refused drug has no buyer, and a buyer counts its own spending. Put back alone in the new model, a buyer for refused drugs adds 0.52 and the buyer's own spending adds 0.41.

# Part 7. Second round: three points from the record

Written before the run. Prices are daily closes from stockanalysis.com. Cash, shares and money raised are from the SEC's data service (data.sec.gov) unless a filing is linked. The groups are listed small companies whose first FDA answer on a main drug came between February 2023 and October 2026: 11 with a cell or gene drug that got a first yes or a no, and the refused companies in the FDA's own file of letters. Table 3 also takes the later approvals of Mesoblast and Abeona, which had been refused first. I may have missed some. Prices are missing for Gamida, Adaptimmune, Iterum and Achieve, which no longer trade under those names or are not in the price source.

**What went in**

| Input | Before | Now | Reason |
|---|---|---|---|
| New money before the FDA day (`r0`) | $10M | **$60M** | 11 of 17 companies with about a year of cash sold shares in the six months before their FDA date. Average size 28% of market value. 65% times 28% times $346M is $63M |
| Price of that sale against the market (`r0d`) | 5% lower | **15% lower**, fees included | Record: about 2% below the last price, and about 6% in fees. Kyverna's own: near the market in four small sales, 27% below in December 2025 |
| Worth of the company after a refusal | My own estimate, 0 to 3 cents | **The record:** 2.95 times cash less loan after a factory refusal (`rmp`), 2.11 times after a data refusal (`rmd`), reached 4.5 months later (`rt`) | Seven companies in each group, below |
| Chance that the first sale after a yes finds a price near the market (`mkw`) | None | **6 of 11** | Six of 11 approvals of a cell or gene drug were followed by a sale within 30 days |
| Price in that sale, after fees (`mkr`) | None | **1.02 times today's price** | Average of the six: 1.08 times the price before the approval, less 6% in fees |

**1. Money before the FDA day.** I took every company with cash for 6 to 20 months, counted six months before its first FDA answer. Kyverna has about 12 months.

| Sold shares (11) | Size, % of market value | Price against the last close |
|---|---|---|
| Achieve, April 2026 | 96 | about the same, with a warrant ([8-K](https://www.sec.gov/Archives/edgar/data/949858/000119312526159189/achv-20260415.htm)) |
| Atara, September 2024 | 96 | 9% above ([prospectus](https://www.sec.gov/Archives/edgar/data/1604464/000119312524213178/d616463d424b5.htm)) |
| Aquestive, August 2025 | 23 | the same ([prospectus](https://www.sec.gov/Archives/edgar/data/1398733/000114036125031320/ny20053995x1_424b5.htm)) |
| Madrigal, September 2023 | 18 | the same ([8-K](https://www.sec.gov/Archives/edgar/data/1157601/000119312523249192/d485845d8k.htm)) |
| Unicycive, first half of 2025 | 17 | at the market |
| Abeona, winter 2023/24 | 14 | at the market |
| Adaptimmune, early 2024 | 12 | at the market |
| Gamida, winter 2022/23 | 10 | at the market, plus a $25M loan that can turn into shares |
| Mesoblast, April 2023 | 8 | 15% below a five-day average ([20-F](https://www.sec.gov/Archives/edgar/data/1345099/000134509923000059/meso-20230630.htm)) |
| Humacyte, October and November 2024 | 7 | the same, with a warrant ([8-K](https://www.sec.gov/Archives/edgar/data/1818382/000110465924106404/tm2425697d1_8k.htm)) |
| Citius, May 2023 | 7 | 20% below, with a warrant ([8-K](https://www.sec.gov/Archives/edgar/data/1506251/000121390023037345/ea178024-8k_citiuspharma.htm)) |

Did not (6): bluebird, Iovance (it sold seven months before), Precigen, Phathom, X4, and Outlook (2% only). Companies with more cash mostly waited. Of six with less than six months of cash, five sold: Inovio, Checkpoint, Cingulate, Iterum and ImmunityBio. Biohaven did not. The middle size is 14%, so the average leans on two very large deals. The model uses the average amount in every future. The two ends, no sale and $97M, are tested.

**Kyverna's own record:** 13.3M shares at $7.50 in December 2025, against $10.24 the day before and three days after its best data. About 3.6M shares at the market since November 2025, at $6.60 to $7.90. $90.7M is left on that program. It has never had an FDA date before.

**2. A refused company.** Average market value from day 90 to day 180 after the refusal, against cash less loans at the last quarter end before it.

| Factory | Times cash less loans | Price against the day before | Data | Times | Price |
|---|---|---|---|---|---|
| Rocket 2024 | 4.23 | 0.72 | Capricor 2025 | 5.38 | 1.27 |
| Citius 2023 | 3.67 | 0.71 | ARS 2023 | 2.61 | 0.92 |
| Cingulate 2026 | 3.48 | 1.12 | Replimune 2025 | 2.00 | 0.75 |
| Abeona 2024 | 3.41 | 0.74 | Regenxbio 2026 | 1.96 | 0.90 |
| Unicycive 2025 | 2.86 | 0.78 | Aldeyra 2023 | 1.75 | 1.49 |
| Grace 2026 | 1.93 | 0.49 | Applied 2024 | 0.53 | 0.04 |
| Atara 2025 | 1.06 | 0.60 | Minerva 2024 | 0.52 | 0.45 |
| **Average** | **2.95** | 0.74 | **Average** | **2.11** | 0.83 |

- **Bankrupt:** I found none within six months of a refusal in this group. Applied, the worst, is in. It was later sold for a few cents.
- **Left out of the multiple:** seven with loans above a third of their cash (Mesoblast, Phathom, Lexicon, Milestone, Outlook, Aquestive, Biohaven), because cash less loans is then close to zero, and Checkpoint, which had $2M. Their market value was 0.8 to 4.2 times cash before loans. Scholar Rock and Disc are too large.
- **A second look:** all 21 traded on average at 0.78 times the price before the refusal. That does not depend on cash.
- **Why the record and not my estimate:** a holder can sell at that price. The market pays for the repair, for the myasthenia trial and for the chance of new money. I still think that is dear, but it is what refused companies fetch.
- **A limit:** the multiple is a market price, while a yes stays at my own estimate, which is below the market. That flatters the refusal next to the yes. As a check, the average ratio of 0.78 on my own worth the day before should give about the same.

**3. New shares after a yes.** First sale within 30 days of the approval, against the last close before the day of the approval.

| Company | Sale price | Close before | Ratio | A year later, against the sale price |
|---|---|---|---|---|
| Krystal, May 2023 | [92.50](https://www.sec.gov/Archives/edgar/data/1711279/000171127923000039/krys-20230522.htm) | 87.45 | 1.06 | 83% up |
| Gamida, April 2023 | [1.30](https://www.sec.gov/Archives/edgar/data/1600847/000121390023031376/f424b50423_gamidacellltd.htm), with a warrant | about 0.80, from its [market value](https://en.globes.co.il/en/article-1001444052) after a 40% rise | 1.63 | lost all |
| bluebird, December 2023 | [1.50](https://www.sec.gov/Archives/edgar/data/1293971/000119312523300016/d39295d424b5.htm) | 4.81 | 0.31 | 72% down |
| Iovance, February 2024 | [9.15](https://www.sec.gov/Archives/edgar/data/1425205/000110465924025617/tm246746d1_8k.htm) | 9.87 | 0.93 | 39% down |
| Mesoblast, January 2025 | [A$2.50](https://www.sec.gov/Archives/edgar/data/1345099/000134509925000002/exhibit991.htm), $15.45 for a US share | 12.51 | 1.24 | 26% up |
| Inovio, November 2026 | [1.05](https://biospace.com/press-releases/inovio-announces-pricing-of-approximately-75-million-public-offering) | 0.77 | 1.36 | too early |

- **No sale within 30 days (5):** Adaptimmune, Autolus, Humacyte, Precigen and Abeona. Humacyte sold on day 97 at $2.00, 0.57 times the price before the approval.
- **Real buyers paid about the old market price.** Three of the five old enough to judge lost money within a year. So the price was often above what the drug proved to be worth, and the holders before the sale gained.
- **How it goes in:** 6 of 11 times the first $150M is sold at 1.02 times $5.29. Otherwise at what all cases leave, less 25%, as before. Money needed later is also sold at that lower price. After a safety event there is no sale near the market.
- **Not a bull price.** It is today's price, whatever the case. It assumes that the market still pays about $5.29 on the eve of the decision.

**The run.** The first run gave 2.74, with ranges of 2.11 to 2.81 now, 2.36 to 3.15 after a yes and 1.87 to 2.49 after a refusal. It showed an error of logic: after a death a refused company was worth more than an approved one. I had counted the record in full there, although Part 5 says that only about half of those patients are treated before the FDA day. So a new input, `rz` = 50%, holds the two market prices back for half of the safety futures. The value is 2.61. Without `rz` it is 2.74, with no market price at all after a safety event 2.49.

| | Value | Start range | After a yes | After a refusal | After a yes and a win |
|---|---|---|---|---|---|
| Version before | 1.62 | 1.20 to 1.65 | 2.01 to 2.69 | 0.00 to 0.03 | 0.24 to 1.95 |
| Only the money before the FDA day | 2.06 | 1.59 to 2.11 | 2.23 to 2.97 | 0.50 to 0.84 | 1.79 to 3.09 |
| Only the record after a refusal | 1.93 | 1.47 to 1.96 | 2.01 to 2.69 | 0.67 to 0.90 | 0.24 to 1.95 |
| Only the price after a yes | 1.75 | 1.34 to 1.79 | 2.18 to 2.91 | 0.00 to 0.03 | 2.43 to 3.61 |
| **All three** | **2.61** | **2.01 to 2.68** | **2.36 to 3.15** | **1.60 to 2.13** | **3.32 to 4.43** |

The check on the refusal: Kyverna drops to 0.77 of my value the day before, the record says 0.78. The average amount of $60M in every future gives nearly the same as no sale in 6 of 17 and $97M in 11 of 17: 2.58.
