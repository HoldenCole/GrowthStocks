# Fervo Energy (FRVO) - research dossier

As of 2026-12-24; price $17.64 at the 2026-12-23 close [SA-px](https://stockanalysis.com/api/symbol/s/FRVO/history?range=5Y&period=Daily). $ millions unless stated. December year-end; latest 10-Q is the quarter ended 2026-09-30. Listed on Nasdaq since 2026-05-13 at $27.00.

Labels: **reported** = company filing or regulator record; **guidance** = company target; **consensus** = analysts; **inference** = my arithmetic or judgement; *secondary* = press, transcript or AI-written summary; *search snippet* = seen only in a search result, page not opened. MW are net unless marked gross. Consolidated totals are in `shared/data/raw/facts_FRVO.json` and are repeated here only where needed.

## The 10 facts that matter most for valuation

1. **About 400 MW of the 1,054 MW "binding" backlog is being renegotiated and is now "circling 2032".** By size this looks like the California contracts for 2028: SCE 336 MW plus Clean Power Alliance 48 MW (inference; the company did not name them on the call). Google's 396 MW took the eight blocks once meant for them. [Q3call](https://www.fool.com/earnings/call-transcripts/2026/11/09/fervo-energy-frvo-q3-2026-earnings-call-transcript/), [E-5404](https://docs.cpuc.ca.gov/PublishedDocs/Published/G000/M571/K376/571376556.PDF), [CPA25](https://files.cleanpoweralliance.org/uploads/2025/02/Clean-Power-Alliances-Expanded-Carbon-Free-Geothermal-Supply-Will-Avoid-173-Million-Pounds-of-Greenhouse-Gas-Emissions-Annually-Press-Release-2-28-2025.pdf), [Morph](https://www.morpheus-research.com/fervo/)
2. **What is contracted and dated before 2031 is about 600 MW**: 93 MW of Phase I (now to Jan 2027), Google 396 MW (mid to end 2028), Corsac 115 MW (Jan 2030). That is about $380m of revenue a year in 2029 and $473m with Corsac (inference: Google backlog over 15 years, Phase I at 83% and $99/MWh). Consensus has $504m in 2029 and $780m in 2030, so it needs plants with no dated contract today. [GOOG8K](https://www.sec.gov/Archives/edgar/data/1853868/000162828026059707/frvo-20260826.htm), [IRP26](https://www.nvenergy.com/publish/content/dam/nvenergy/brochures_arch/about-nvenergy/rates-regulatory/recent-regulatory-filings/irp/IRP-Volume-26.pdf), FMP file in `data/raw`
3. **The pilot's rock is cooling.** I read the Nevada regulator's workbook myself: 344F in Nov 2025 to 332F in May 2026, a straight-line rate of about -24.6F a year (inference). The well held roughly flat for its first two years. [NDOM](https://www.arcgis.com/sharing/rest/content/items/dcccb7e35aee4885aa4e2aed84b505cf/data)
4. **The pilot lost 25% of its water** over the full record: 760.4 million gallons in, 567.5 out (inference from regulator data). Fervo says a two-well pilot always leaks, cites 90% retention in a Utah three-well test, and models 99% for a full field. [NDOM](https://www.arcgis.com/sharing/rest/content/items/dcccb7e35aee4885aa4e2aed84b505cf/data), [Heatmap](https://heatmap.news/energy/fervo-short-seller-report)
5. **Utah looks better, but nobody outside has seen plant data.** The 30-day test in 2024 ran at 93-121 kg/s and about 383F, against about 32-34 kg/s in Nevada. Management says block 1 meets flow and temperature targets, on "a few weeks" of data. [Fercho](https://pangea.stanford.edu/ERE/pdf/IGAstandard/SGW/2025/Fercho.pdf), [McClure](https://pangea.stanford.edu/ERE/pdf/IGAstandard/SGW/2025/Mcclure.pdf), [Q3call](https://www.fool.com/earnings/call-transcripts/2026/11/09/fervo-energy-frvo-q3-2026-earnings-call-transcript/)
6. **No published independent report vouches for Cape's output or decline.** The prospectus engineer (DeGolyer and MacNaughton) measured heat in place at Cape and said a recovery factor still had to be assessed. The 30.5% recovery factor is Fervo's own; the pilot has reached about 20%. [D&M-Cape](https://www.sec.gov/Archives/edgar/data/1853868/000162828026025821/exhibit991-sx1.htm), [424B4](https://www.sec.gov/Archives/edgar/data/1853868/000162828026034849/fervoenergy-424b4.htm), [GFJ](https://www.greenfueljournal.com/post/next-generation-geothermal-investment-2026-2030-what-fervo-s-cape-station-proves-and-what-it-does)
7. **Cost has to fall by a fifth now and by more than half later**: about $7,000/kW for blocks 1-3, $5,500 target for blocks 4-11, $3,000 long term. Drilling was only 18% complete at November. [Q3call](https://www.fool.com/earnings/call-transcripts/2026/11/09/fervo-energy-frvo-q3-2026-earnings-call-transcript/), [Q3PR](https://www.sec.gov/Archives/edgar/data/1853868/000162828026071911/exhibit991earningsrelease1.htm)
8. **The $4.8bn federal loan is a conditional offer, not a loan.** Only $1.9bn is for contracted work. The other $2.9bn needs an approved power contract and must be elected by 30 Sep 2027. If it closes, equity is about $1.1m per MW on the Google 400 (inference). [DOE8K](https://www.sec.gov/Archives/edgar/data/1853868/000162828026079475/frvo-20261216.htm)
9. **Economics are thin at today's prices.** Fervo's own example ($115/MWh, 83% capacity factor, $160/kW-year cost) gives $650-700k EBITDA per MW before credits, or about 12% on $5,500/kW. At the one public price, $107/MWh, I get about $618k (inference). Neither figure takes off replacement wells. [DRS/A2](https://www.sec.gov/Archives/edgar/data/1853868/000162827926000385/filename1.htm), [IRP26](https://www.nvenergy.com/publish/content/dam/nvenergy/brochures_arch/about-nvenergy/rates-regulatory/recent-regulatory-filings/irp/IRP-Volume-26.pdf)
10. **Tax credits are safer than for wind and solar.** Geothermal that starts construction by end-2033 gets the full credit, then 75% and 50%. Foreign-content limits apply to anything started from 2026. [45Y](https://www.law.cornell.edu/uscode/text/26/45Y), [7701](https://www.law.cornell.edu/uscode/text/26/7701)

## MISSING

| Item | What was tried |
|---|---|
| Flow, temperature, water loss from operating Cape plants | 10-Q, Q3 release, call, investor-slide summaries: words only. Utah regulator monthly data not found |
| Names of the PPAs in the ~400 MW being amended, and new terms | Q3 call gives the total only; identity is my inference from size and date |
| Google 396 MW price | 8-K says not disclosed; I give a backlog-implied range in G |
| SCE, Shell, CCA, CPA, EBCE prices | CPUC resolutions redact; agenda packets redact. $99/MWh for SCE is Jefferies quoted by a short seller |
| EBCE 40 MW current status and date | Only 2022 announcements found |
| Lender's engineer (Black & Veatch) and subsurface (Jacobs) reports; DOE engineer's P90 | Named in filings, not public |
| Decline rate assumed in company or lender models; make-up well count and timing | 424B4, drafts, exhibits, calls: principle stated, no number |
| All-in cost per well, split of drilling and completion | $/ft for six wells and a "half of capex" remark only |
| Actual plant operating cost | One plant, open since 30 Sep 2026; no figure |
| Depreciation lives for wells and plant; auditor name | Main filings truncate; not in pages read |
| Exact lock-up exceptions and early-release terms | Prospectus truncates; quotation from the 10-Q found via a newsletter |
| Weighted option strike at 30 Sep 2026 | Only the IPO-date figure ($2.43) found |
| Official investor deck | ir.fervoenergy.com returns 403; press summaries used |
| Fervo blog posts on pilot data (Apr 2026) and earthquakes (Oct 2026) | Pages load empty; trade press and search snippets used |
| Causes of the 25 May 2026 blowout | Axios paywalled; no filing explains it |
| Class action docket number and complaint | Only law-firm releases found |
| Whether Google's expansion offer has been made; Utah SB 132 approvals | 8-K and press; no regulator filing found |
| Equity need stated by the company for the Google 400 | Not disclosed; inferred in E |
| Fervo's foreign-content ratio | Not disclosed |
| Sage and XGS pages; Ormat call transcript | 403; snippets or Ormat release used |

## A. Segments and quarters

One operating and reportable segment [R58](https://www.sec.gov/Archives/edgar/data/1853868/000162828026072482/R58.htm). The company is pre-revenue in practice: block 1 opened on the last day of Q3.

| $m | Q1'25 | Q2'25 | Q3'25 | Q1'26 | Q2'26 | Q3'26 | FY24 | FY25 |
|---|---|---|---|---|---|---|---|---|
| Revenue | 0 | 0 | 0.055 | 0.061 | 0.113 | 0.116 | 0.199 | 0.138 |
| Cost of revenue | 0.3 | 0.2 | 0.4 | 0.5 | 0.3 | 1.5 | | |
| G&A | 7.7 | 9.5 | 8.1 | 17.0 | 27.4 | 39.4 | | |
| Operating loss | (9.9) | (10.3) | (13.7) | (20.1) | (28.7) | (43.7) | (41.8) | (48.8) |
| Net loss to Fervo | (9.1) | (11.4) | (15.8) | (31.8) | (55.9) | (19.5) | (41.1) | (57.8) |
| Capex (cash) | 105.4 | 107.9 | 91.8 | 172.8 | 226.5 | 256.7 | | |

Source: [XBRL](https://data.sec.gov/api/xbrl/companyfacts/CIK0001853868.json); annual figures [DRS/A2](https://www.sec.gov/Archives/edgar/data/1853868/000162827926000385/filename1.htm). Q2'25 and Q3'25 capex are differences between year-to-date totals.

- Q3'26 was flattered by a $29.9m tax-credit benefit, and $31.2m of income went to the project's outside owners. Interest income was $15.4m. [10-Q3](https://www.sec.gov/Archives/edgar/data/1853868/000162828026072482/frvo-20260930.htm), [R56](https://www.sec.gov/Archives/edgar/data/1853868/000162828026072482/R56.htm), [XBRL](https://data.sec.gov/api/xbrl/companyfacts/CIK0001853868.json)
- G&A rose almost fivefold in a year (inference from the table).

## B. Drivers

### B1. The rock: Nevada pilot (Project Red)

Two wells at the Blue Mountain field; about 7,500 ft deep, 3,000 ft sideways, about 350F, rated 3 MW gross [424B4](https://www.sec.gov/Archives/edgar/data/1853868/000162828026034849/fervoenergy-424b4.htm). Producer 34(31-23)-22 (permit 1506), injector 34A(14-23)-22 (permit 1505). Monthly regulator record, read directly from the state workbook [NDOM](https://www.arcgis.com/sharing/rest/content/items/dcccb7e35aee4885aa4e2aed84b505cf/data); the same series is saved in `data/raw/ndom_project_red_monthly.json`.

|  | Dec23 | Jan24 | Feb24 | Mar24 | Apr24 | May24 | Jun24 | Aug24 | Sep24 | Oct24 | May25 | Jun25 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Out, Mgal | 38.03 | 36.90 | 25.20 | 18.40 | 19.83 | 24.35 | 21.18 | 22.19 | 23.36 | 24.54 | 7.49 | 20.55 |
| Out, F | 343 | 345 | 346 | 256 | 299 | 347 | 312 | 345 | 347 | 347 | 338 | 344 |
| In, Mgal | 28.93 | 32.14 | 31.97 | 42.66 | 26.65 | 32.84 | 28.96 | 32.88 | 30.18 | 32.09 | 12.81 | 28.10 |

|  | Jul25 | Aug25 | Sep25 | Oct25 | Nov25 | Dec25 | Jan26 | Feb26 | Mar26 | Apr26 | May26 | Jun26 | Jul26 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Out, Mgal | 19.48 | 19.77 | 6.40 | 20.61 | 24.35 | 25.60 | 25.69 | 24.05 | 25.80 | 24.97 | 26.68 | 18.24 | 22.81 |
| Out, F | 345 | 345 | 115 | 320 | 344 | 342 | 341 | 338 | 336 | 334 | 332 | 242 | 316 |
| In, Mgal | 30.52 | 31.61 | 10.30 | 30.16 | 33.97 | 33.54 | 33.47 | 31.58 | 34.72 | 34.86 | 36.66 | 27.93 | 29.50 |

Shut in or near zero: Jul 2024 and Nov 2024 to Apr 2025. Low-flow months (Mar 2024, Sep 2025, Jun 2026) give unreliable temperatures.


| Test of the record | Result | Type |
|---|---|---|
| Water in / out, Dec 2023 - Jul 2026 | 760.4 / 567.5 Mgal; 192.9 not recovered (25.4%) | inference [NDOM](https://www.arcgis.com/sharing/rest/content/items/dcccb7e35aee4885aa4e2aed84b505cf/data) |
| Loss by month, Nov 2025 - Jul 2026 | 28.3, 23.7, 23.3, 23.9, 25.7, 28.4, 27.2, 34.7, 22.7% | inference [NDOM](https://www.arcgis.com/sharing/rest/content/items/dcccb7e35aee4885aa4e2aed84b505cf/data) |
| Temperature trend, Nov 2025 - May 2026 | -24.6F a year, linear | inference [NDOM](https://www.arcgis.com/sharing/rest/content/items/dcccb7e35aee4885aa4e2aed84b505cf/data) |
| Producer flow in steady months | about 32-34 kg/s, assuming 890 kg/m3 | inference [NDOM](https://www.arcgis.com/sharing/rest/content/items/dcccb7e35aee4885aa4e2aed84b505cf/data) |
| Fervo's own summary, first 614 operating days | 2.1 MW gross and about 1.4 MW net average; about 36 kg/s; 347F average; 98.4% uptime excluding surface and grid outages; >500 flat days, then about 2.5F of decline; about 70% of water recaptured; about 20% thermal recovery | reported via [TGE600](https://www.thinkgeoenergy.com/fervo-highlights-stable-operations-of-project-red-geothermal-project-after-600-days/), [GeoX1](https://geoexpro.com/has-enhanced-geothermal-been-proven-at-scale/), [GFJ](https://www.greenfueljournal.com/post/next-generation-geothermal-investment-2026-2030-what-fervo-s-cape-station-proves-and-what-it-does) |
| Original design | 3.5 MW, 63 L/s (2023); paper forecast 5.1 MW at about 80 kg/s | [GeoX1](https://geoexpro.com/has-enhanced-geothermal-been-proven-at-scale/), [Zem](https://zemanium.com/fervo-project-red) |
| Independent analyst, 18 steady months | 72.7% of water back by volume, 65.9% by mass; 32-63% of fracture area working | [Zem](https://zemanium.com/fervo-project-red) secondary |
| Same analyst's logged forecast | median 318F Dec 2026, 298F Jul 2027, 285F Dec 2027 (range 266-300) | [Zem](https://zemanium.com/fervo-project-red) secondary |
| Pumped Nevada fields, average | about 1.5F a year | [GeoX1](https://geoexpro.com/has-enhanced-geothermal-been-proven-at-scale/) secondary |

Zemanium says it holds no position. It confirmed that the short seller's numbers reproduce, and also that both 90F drops fall in months of low production and later recovered. The monthly record cannot say where the lost water went. [Zem](https://zemanium.com/fervo-project-red)

### B2. The rock: Utah (Cape Station) and the government site next door

| Measure | Value | Source |
|---|---|---|
| Phase I wells | 9,000 ft deep, 14,000 ft long, 5,000 ft sideways, 400F, 7-inch casing | [424B4](https://www.sec.gov/Archives/edgar/data/1853868/000162828026034849/fervoenergy-424b4.htm) |
| 2024 test, one producer and two injectors, 30 days | 121 kg/s peak, 93 kg/s stabilised, 382.9F, >12 MW gross peak, 8-10 MW sustained | [Fercho](https://pangea.stanford.edu/ERE/pdf/IGAstandard/SGW/2025/Fercho.pdf), [McClure](https://pangea.stanford.edu/ERE/pdf/IGAstandard/SGW/2025/Mcclure.pdf) |
| Water kept in that test; model for full field | 90% measured; 99% modelled | company deck via [Heatmap](https://heatmap.news/energy/fervo-short-seller-report) secondary |
| Next-phase target rock | 430F average, 27% more output than at 400F | [Q3call](https://www.fool.com/earnings/call-transcripts/2026/11/09/fervo-energy-frvo-q3-2026-earnings-call-transcript/), [Q2call](https://www.fool.com/earnings/call-transcripts/2026/08/19/fervo-energy-frvo-q2-2026-earnings-call-transcript/) |
| Sawtooth 7 well (Jul 2026) | 19,448 ft, 7,500 ft sideways, 460F, 21 days | [Jul8](https://fervoenergy.com/fervo-energy-learning-curve-continues-on-3rd-generation-well-design-boosting-drilling-rates-by-143-since-its-first-cape-station-well/) |
| Cottonwood well (Blanford site) | 555F at 11,200 ft | [Q1PR](https://www.sec.gov/Archives/edgar/data/1853868/000162828026044474/exhibit991-earningsrelease.htm) |
| Company simulation, Cape-like field | 100 kg/s per producer; 220C falls to 180C over 30 years; 59% recovery | modelled, [Fercho](https://pangea.stanford.edu/ERE/pdf/IGAstandard/SGW/2025/Fercho.pdf) |
| Utah FORGE test wells | 26-28 kg/s from about 1,000 ft of lateral | [McClure](https://pangea.stanford.edu/ERE/pdf/IGAstandard/SGW/2025/Mcclure.pdf) |
| Operating blocks | "meeting" flow and temperature targets; no figures | [Q3call](https://www.fool.com/earnings/call-transcripts/2026/11/09/fervo-energy-frvo-q3-2026-earnings-call-transcript/) |
| Utah State University estimate | 195 gal/MWh, under 1% operating loss | [CleanT](https://cleantechnica.com/2026/12/20/fervos-geothermal-pilot-recovered-70-of-its-water-cape-targets-more-than-99/) secondary |

GeoExpro notes that data for 29 of the 30 test days, and injection data, were not published, and says re-injection pumps take about 30% of gross power [GeoX2](https://geoexpro.com/how-fervo-is-digging-a-deep-financial-hole/) (secondary, critical). D&M also uses a 30% total parasitic load [D&M-Star](https://www.sec.gov/Archives/edgar/data/1853868/000162828026025821/exhibit996-sx1.htm).

### B3. The short report and the reply, point by point

Morpheus Research, 6 Oct 2026, short the stock [Morph](https://www.morpheus-research.com/fervo/). Fervo's replies come through [Heatmap](https://heatmap.news/energy/fervo-short-seller-report); it has not published a full rebuttal that I could open.

| Claim | Reply or outside view | My check |
|---|---|---|
| Pilot decline has sped up to 24F a year | Fervo: no "rapid early declines"; a slight fall late in life was expected. In November the CEO said "a decline in the production temperature... was expected" [Q3call](https://www.fool.com/earnings/call-transcripts/2026/11/09/fervo-energy-frvo-q3-2026-earnings-call-transcript/) | **True** on regulator data for Nov 2025 - May 2026 [NDOM](https://www.arcgis.com/sharing/rest/content/items/dcccb7e35aee4885aa4e2aed84b505cf/data) |
| 90F drops in Mar 2024 and Jun 2026 | March 2024: water flow was halted for a time (Fervo, Leveille). GA Drilling calls it "debunked" [GA](https://www.gadrilling.com/blog/morpheus-researchs-recent-report-on-fervo-energy-a-mythbusters-like-approach-to-assessing-their-claims) | Drops are in the record, but output was low in both months and temperature recovered. **Weak evidence of lasting cooling.** Fervo's reason is also incomplete: injection in March 2024 was the highest of any month [NDOM](https://www.arcgis.com/sharing/rest/content/items/dcccb7e35aee4885aa4e2aed84b505cf/data) |
| Water loss near 30%, 193 Mgal | Two-well design; 90% kept in Utah test | **True** for volume (192.9 Mgal); 25.4% over the whole record |
| Output 41% of forecast | None found | 2.1 against 5.1 MW gross is 41%: arithmetic holds [TGE600](https://www.thinkgeoenergy.com/fervo-highlights-stable-operations-of-project-red-geothermal-project-after-600-days/), [Zem](https://zemanium.com/fervo-project-red) |
| Only 24 hours of the 30-day test shown | None found | GeoExpro makes the same point [GeoX2](https://geoexpro.com/how-fervo-is-digging-a-deep-financial-hole/). **Open** |
| Cost rose from $5,000 to $7,000/kW | $5,500 target kept [Q3call](https://www.fool.com/earnings/call-transcripts/2026/11/09/fervo-energy-frvo-q3-2026-earnings-call-transcript/) | $7,000 confirmed; earlier figures not checked in a filing |
| Fracking is over $3,000/kW | None found | One ex-employee. **Unverified** |
| Best drilling already done; one slow well left off a chart | GA Drilling: plateau claim "debunked" [GA](https://www.gadrilling.com/blog/morpheus-researchs-recent-report-on-fervo-energy-a-mythbusters-like-approach-to-assessing-their-claims) | 21 days repeated in 2026 on a well 34% longer [Jul8](https://fervoenergy.com/fervo-energy-learning-curve-continues-on-3rd-generation-well-design-boosting-drilling-rates-by-143-since-its-first-cape-station-well/): **claim looks weak** |
| Nevada contract: >$500,000 a week for delay, then cancellable at 180 days | None found | $563,500 a week from day 121 is **right**. Cancellation is after **360** days, not 180 [IRP26](https://www.nvenergy.com/publish/content/dam/nvenergy/brochures_arch/about-nvenergy/rates-regulatory/recent-regulatory-filings/irp/IRP-Volume-26.pdf) |
| No way to send 290 MW to California before 2032 | "Delivery picture has changed"; new line rights signed for 2028 [APPA](https://www.publicpower.org/periodical/article/fervo-energy-executes-105-mw-transmission-service-agreement-tied-utah-geothermal-energy-project) | **Substantially true**: company now "circling 2032" [Q3call](https://www.fool.com/earnings/call-transcripts/2026/11/09/fervo-energy-frvo-q3-2026-earnings-call-transcript/). RBC shared this concern [Heatmap](https://heatmap.news/energy/fervo-short-seller-report) |
| Earthquakes threaten the project | Pauses made, stimulation changed [CleanT](https://cleantechnica.com/2026/12/20/fervos-geothermal-pilot-recovered-70-of-its-water-cape-targets-more-than-99/) | Three quakes above M3 since Sept (B4) |
| Lock-up expiry would hit the shares | n/a | Shares rose 26% on 9 Nov, the day before [SA-px](https://stockanalysis.com/api/symbol/s/FRVO/history?range=5Y&period=Daily) |

### B4. Earthquakes, water, safety

- Quakes above M3.0 near Milford: 3.13 on 12 Sep, 3.12 on 7 Nov, 3.21 on 29 Nov 2026. Fervo reported them and paused at least 24 hours each time. Utah expects new rules by mid-2027. [SLT18](https://www.sltrib.com/news/environment/2026/12/18/utah-seismologist-weighs-recent/)
- Conflict: Fervo's October post counts three red events in September alone, using its own network's higher magnitudes, and 167 yellow events since Feb 2024. [Seis-s](https://fervoenergy.com/october-2026-insights-on-seismic-behavior-at-cape-station/) (*search snippet*)
- Water: state engineer's order of 3 Mar 2026 on application 71-5995 [Granite](https://www.sec.gov/Archives/edgar/data/1853868/000162828026025821/exhibit1016-sx1.htm). Fervo asked for 9,490 acre-feet and may lease up to 4,750 until June [SLT17](https://www.sltrib.com/news/environment/2026/12/17/what-fervos-cape-station-could/). PacifiCorp's protest says supply for its own wells under two miles away is not proven [Deseret](https://www.deseret.com/environment/2026/12/16/fervos-geothermal-cape-station-plant-receives-loan/). The permit rests on use being non-consumptive, so high losses would be a legal problem as well as a cost [Heatmap](https://heatmap.news/energy/fervo-short-seller-report).
- A well blew out on 25 May 2026; no injuries [UtilDive](https://www.utilitydive.com/news/fervo-energy-geothermal-transmission-constraints/822141/). Fervo says it carries no control-of-well insurance [DRS/A2](https://www.sec.gov/Archives/edgar/data/1853868/000162827926000385/filename1.htm).

### B5. What drives revenue

Net MW online x hours x price, less curtailment. Backlog divided by contract life gives about $92.5/MWh for the old 658 MW and $95.5/MWh for all 1,054 MW at a 90% capacity factor; at 83% these are $100 and $104 (inference from [Q3PR](https://www.sec.gov/Archives/edgar/data/1853868/000162828026071911/exhibit991earningsrelease1.htm)).

## C. Guidance, record, consensus

| Guidance | Figure | Source |
|---|---|---|
| 2027 revenue | $60-80m, "not our formal revenue guidance"; low end assumes long curtailment | [Q2call](https://www.fool.com/earnings/call-transcripts/2026/08/19/fervo-energy-frvo-q2-2026-earnings-call-transcript/) |
| Q4 2026 revenue | mid-single-digit $m | [Q3call](https://www.fool.com/earnings/call-transcripts/2026/11/09/fervo-energy-frvo-q3-2026-earnings-call-transcript/) |
| Capex Q4 / H2 2026 | 450-500 / 700-750 (H2 was 850-900) | [Q3PR](https://www.sec.gov/Archives/edgar/data/1853868/000162828026071911/exhibit991earningsrelease1.htm) |
| Blocks 2 and 3 | commercial by 1 Jan 2027 | [Q3PR](https://www.sec.gov/Archives/edgar/data/1853868/000162828026071911/exhibit991earningsrelease1.htm) |
| Google 400 | first power mid-2028, all by end-2028, about $2.2bn, $5,500/kW | [Q3call](https://www.fool.com/earnings/call-transcripts/2026/11/09/fervo-energy-frvo-q3-2026-earnings-call-transcript/) |
| Installed by end-2030 | 1.1 GW (was 1.0) | [Q2call](https://www.fool.com/earnings/call-transcripts/2026/08/19/fervo-energy-frvo-q2-2026-earnings-call-transcript/) |
| Formal guidance | due with Q4 results | [Q3call](https://www.fool.com/earnings/call-transcripts/2026/11/09/fervo-energy-frvo-q3-2026-earnings-call-transcript/) |

**Record so far**

| Promise | Result |
|---|---|
| Shell unit by 1 Oct 2026 | Met on 30 Sep, one day early [CODPR](https://www.sec.gov/Archives/edgar/data/1853868/000162828026064103/exhibit991pressrelease10126.htm), [E-5404](https://docs.cpuc.ca.gov/PublishedDocs/Published/G000/M571/K376/571376556.PDF) |
| California community contracts, 1 Jun 2026 | Moved to 1 Jan 2031, blamed on financing and procurement [DCE](https://docs.cpuc.ca.gov/PublishedDocs/Efile/G000/M571/K368/571368861.PDF) |
| California Phase II, Jun 2028 | Now "circling 2032" [Q3call](https://www.fool.com/earnings/call-transcripts/2026/11/09/fervo-energy-frvo-q3-2026-earnings-call-transcript/) |
| Zero thermal decline (2024) | Decline admitted Nov 2026 [Heatmap](https://heatmap.news/energy/fervo-short-seller-report), [Q3call](https://www.fool.com/earnings/call-transcripts/2026/11/09/fervo-energy-frvo-q3-2026-earnings-call-transcript/) |
| H2 2026 capex 850-900 | Cut by 150; dates unchanged, the company says [Q3PR](https://www.sec.gov/Archives/edgar/data/1853868/000162828026071911/exhibit991earningsrelease1.htm) |
| Early-2027 output | Curtailment expected from a third party's substation tie-in [Q2call](https://www.fool.com/earnings/call-transcripts/2026/08/19/fervo-energy-frvo-q2-2026-earnings-call-transcript/) |

**Consensus**

| $m | 2026 | 2027 | 2028 | 2029 | 2030 |
|---|---|---|---|---|---|
| Revenue average | 5.5 | 70.5 | 205.7 | 504.1 | 779.8 |
| Range | 3.4-7.7 | 66.7-72.1 | 145.6-232.2 | 403.6-565.9 | 624.4-875.4 |
| Analysts | 12 | 12 | 15 | 10 | 7 |
| EBITDA average | (108.0) | (90.9) | (49.7) | 243.1 | 485.1 |
| EPS average (analysts) | (0.57) (7) | (0.41) (7) | (0.34) (4) | 0.25 (**1**, weak) | 0.57 (**1**, weak) |

FMP, 2026-12-24, raw JSON in `data/raw/fmp_estimates.json`; [FMP](https://financialmodelingprep.com/stable/analyst-estimates?symbol=FRVO&period=annual). EBITDA looks model-generated; trust revenue more. StockAnalysis (S&P data) shows 17 analysts, average target $29.44, median $26, low $16 (Jefferies), high $48; 11 Strong Buy, 6 Buy, no Hold; 2026 revenue $5.9m, EPS -$0.56 [SA-fcst](https://stockanalysis.com/stocks/frvo/forecast/). FMP's target average is $26.

- Roth's Justin Clare models 2028 revenue of $158m and adjusted EBITDA of +$32.7m [Cantech](https://www.cantechletter.com/2026/12/fervo-energy-is-a-buy-this-analyst-says/). His target went from $37 to $39 on 18 Dec; Morgan Stanley's from $23 to $25 on 17 Dec [SA-fcst](https://stockanalysis.com/stocks/frvo/forecast/).
- J.P. Morgan and BofA control the IPO lock-up [Lockup](https://nvariant.substack.com/p/fervo-frvo-unlocks-99-of-shares-tomorrow) and RBC has done banking work for Fervo [Heatmap](https://heatmap.news/energy/fervo-short-seller-report). Treat the zero Holds with care (inference).

## D. Capital structure

| Item | Figure | Source |
|---|---|---|
| Class A / Class B, 5 Nov 2026 | 287,225,439 / 7,795,412; total 295.02m | [10-Q3](https://www.sec.gov/Archives/edgar/data/1853868/000162828026072482/frvo-20260930.htm) |
| Votes | B has 40; converts after 7 years or on a 25% test of founders' holdings | [R52](https://www.sec.gov/Archives/edgar/data/1853868/000162828026072482/R52.htm) |
| Founders | 2.7% of stock, 52.1% of votes; 61.1% if options are used | [10-Q1](https://www.sec.gov/Archives/edgar/data/1853868/000162828026044799/frvo-20260331.htm) |
| Options out, 30 Sep 2026 | 30.196m; average strike $2.43 at IPO on 32.407m | [10-Q3](https://www.sec.gov/Archives/edgar/data/1853868/000162828026072482/frvo-20260930.htm), [424B4](https://www.sec.gov/Archives/edgar/data/1853868/000162828026034849/fervoenergy-424b4.htm) |
| of which founders, exchangeable into Class B | 20.270m | [424B4](https://www.sec.gov/Archives/edgar/data/1853868/000162828026034849/fervoenergy-424b4.htm) |
| of which 6 Mar 2026 market/performance tranches | 7.294m, three tranches, none expensed yet | [R53](https://www.sec.gov/Archives/edgar/data/1853868/000162828026072482/R53.htm) |
| Share awards (RSUs) | 2.860m; 2.005m of them ($33.5m) granted 24 Sep 2026 | [R53](https://www.sec.gov/Archives/edgar/data/1853868/000162828026072482/R53.htm), [10-Q3](https://www.sec.gov/Archives/edgar/data/1853868/000162828026072482/frvo-20260930.htm) |
| New plan reserve | 35.108m plus up to 5% a year; ESPP 5.671m plus 1% | [424B4](https://www.sec.gov/Archives/edgar/data/1853868/000162828026034849/fervoenergy-424b4.htm) |
| Convertibles / warrants | none / none; Centaurus used the last for 2.554m shares at $18.75m | [10-Q3](https://www.sec.gov/Archives/edgar/data/1853868/000162828026072482/frvo-20260930.htm), [R55](https://www.sec.gov/Archives/edgar/data/1853868/000162828026072482/R55.htm) |
| IPO, 14 May 2026 | 80.5m at $27.00 including 10.5m extra; gross $2,173.5m; underwriting $130.4m | [424B4](https://www.sec.gov/Archives/edgar/data/1853868/000162828026034849/fervoenergy-424b4.htm) |
| Reverse split | 0.7194 for 1 | [XBRL](https://data.sec.gov/api/xbrl/companyfacts/CIK0001853868.json) |
| Lock-up | expired "on or about November 10, 2026"; covered about 99.0% of stock and options | [Lockup](https://nvariant.substack.com/p/fervo-frvo-unlocks-99-of-shares-tomorrow) secondary, quoting the 10-Q |
| Share sale since IPO | none found | submissions list to 22 Dec 2026 |
| Short interest | 23.99m shares, 13.0% of float | [SA-stats](https://stockanalysis.com/stocks/frvo/statistics/) |

**Diluted count (inference):** 295.02 + 30.196 x (1 - 2.43/17.64) + 2.860 = **323.9m**, or $5.71bn at $17.64. The basic value is $5.20bn. This counts performance options that have not vested.

**Enterprise value (inference):** $5.71bn + 0.317 debt + 0.219 project partners - 1.916 cash = **$4.33bn** ($3.82bn on basic shares). Leases of $129.7m are left out [R51](https://www.sec.gov/Archives/edgar/data/1853868/000162828026072482/R51.htm).

| Holder | Shares m | % of A | As of | Source |
|---|---|---|---|---|
| Devon Energy | 35.73 | 12.5 | 30 Jun 2026 | [13G-Devon](https://www.sec.gov/Archives/edgar/data/1853868/000119312526349396/xslSCHEDULE_13G_X02/primary_doc.xml) |
| Technology Impact funds (Saluja, Yadigaroglu) | 34.23 | 11.9 | 30 Jun 2026 | [13G-Capricorn](https://www.sec.gov/Archives/edgar/data/1853868/000189037526000003/xslSCHEDULE_13G_X02/primary_doc.xml) |
| DCVC funds | 18.11 | 6.3 | 30 Jun 2026 | [13G-DCVC](https://www.sec.gov/Archives/edgar/data/1853868/000110465926097085/xslSCHEDULE_13G_X02/primary_doc.xml) |
| Centaurus / John Arnold | 15.29 | 5.3 | 22 Oct 2026 | [13G-Arnold](https://www.sec.gov/Archives/edgar/data/1853868/000101143826000617/xslSCHEDULE_13G_X02/primary_doc.xml) |

**Debt and cash, 30 Sep 2026** [10-Q3](https://www.sec.gov/Archives/edgar/data/1853868/000162828026072482/frvo-20260930.htm)

| Facility | Drawn / limit | Terms |
|---|---|---|
| Project Granite (Phase I) | 287.5 / 421.4 | Closed 6 Mar 2026. SOFR+3.0% (tax-credit bridge 2.375%), due 31 Mar 2031; 1.50x cover on P90, at least 25% equity [Granite](https://www.sec.gov/Archives/edgar/data/1853868/000162828026025821/exhibit1016-sx1.htm). Swaps up to $262.4m at 3.9445% |
| Mercuria corporate | 30.0 / 100 | SOFR+7.50%, 3% floor, due Nov 2027 [DRS/A2](https://www.sec.gov/Archives/edgar/data/1853868/000162827926000385/filename1.htm) |
| Principal / net of costs | 317.5 / 301.6 | |
| Cash | 1,916.5 | plus 152.7 undrawn debt |
| Surety bonds / purchase commitments | 44.7 / 658.7 | |

## E. Deals of the last 24 months

| Date | Deal | Terms | Source |
|---|---|---|---|
| 2024 | Series D | $368.3m gross | [DRS/A2](https://www.sec.gov/Archives/edgar/data/1853868/000162827926000385/filename1.htm) |
| 9 Jan 2025 | SCE contracts resized | 320 to 398 MW | [E-5404](https://docs.cpuc.ca.gov/PublishedDocs/Published/G000/M571/K376/571376556.PDF) |
| Feb 2025 | Clean Power Alliance | +18 MW, total 48 | [CPA25](https://files.cleanpoweralliance.org/uploads/2025/02/Clean-Power-Alliances-Expanded-Carbon-Free-Geothermal-Supply-Will-Avoid-173-Million-Pounds-of-Greenhouse-Gas-Emissions-Annually-Press-Release-2-28-2025.pdf) |
| Mid-2025 | Catalyst (Breakthrough) project stake | $100m preferred; about $139.0m of payments to 2041 (5%), then bought out for $1 | [DRS/A2](https://www.sec.gov/Archives/edgar/data/1853868/000162827926000385/filename1.htm), [HoldCo](https://www.sec.gov/Archives/edgar/data/1853868/000162828026025821/exhibit1013-sx1.htm) |
| 2025 | Series E | $452.0m gross | [DRS/A2](https://www.sec.gov/Archives/edgar/data/1853868/000162827926000385/filename1.htm) |
| 2025-26 | Centaurus project stake | $75m: takes 60% of cash until repaid, 53.6% until 12.5% return, then 20% until 15 years after opening | [R56](https://www.sec.gov/Archives/edgar/data/1853868/000162828026072482/R56.htm), [Intermediate](https://www.sec.gov/Archives/edgar/data/1853868/000162828026025821/exhibit1014-sx1.htm) |
| 6 Mar 2026 | Project Granite loan | $421.4m | [10-Q3](https://www.sec.gov/Archives/edgar/data/1853868/000162828026072482/frvo-20260930.htm) |
| 19 Mar 2026 | Google framework | Up to 3 GW through 2033; **not binding**; 1 GW to be proposed in first two years | [DRS/A2](https://www.sec.gov/Archives/edgar/data/1853868/000162827926000385/filename1.htm), [GOOGPR](https://www.sec.gov/Archives/edgar/data/1853868/000162828026059707/exhibit991pressrelease9126.htm) |
| 10 Apr 2026 | Tax credit sale, Liberty Mutual | expected at least $0.87 per $ of ITC, $0.91 of PTC | [10-Q2](https://www.sec.gov/Archives/edgar/data/1853868/000162828026056457/frvo-20260630.htm), [Granite](https://www.sec.gov/Archives/edgar/data/1853868/000162828026025821/exhibit1016-sx1.htm) |
| 14 May 2026 | IPO | above | [424B4](https://www.sec.gov/Archives/edgar/data/1853868/000162828026034849/fervoenergy-424b4.htm) |
| 2026 | Turboden, Vallourec | up to 35 turbine units (1,750 MW); five-year US pipe supply | [Q1PR](https://www.sec.gov/Archives/edgar/data/1853868/000162828026044474/exhibit991-earningsrelease.htm) |
| 26 Aug 2026 | Google Cape contract | 396 MW, 15 years, parent guarantees on both sides | [GOOG8K](https://www.sec.gov/Archives/edgar/data/1853868/000162828026059707/frvo-20260826.htm) |
| 18 Nov 2026 | Longroad line rights | +105 MW, total 505 MW firm from 2028, subject to approval | [APPA](https://www.publicpower.org/periodical/article/fervo-energy-executes-105-mw-transmission-service-agreement-tied-utah-geothermal-energy-project) |
| 16 Dec 2026 | DOE conditional commitment | below | [DOE8K](https://www.sec.gov/Archives/edgar/data/1853868/000162828026079475/frvo-20261216.htm) |

### The federal loan offer [DOE8K](https://www.sec.gov/Archives/edgar/data/1853868/000162828026079475/frvo-20261216.htm)

| Term | Phase 400 | Phase 600 |
|---|---|---|
| Size | $1.9bn = 1.75 cost + 0.158 interest | $2.9bn = 2.55 + 0.345 |
| Condition | due diligence, final documents | elect by 30 Sep 2027 with a DOE-approved contract |
| Price | Treasuries + about 0.525%, fixed at each draw; fees 0.60% on first $1bn, 0.10% above | same |
| Repayment | about 15 years after opening, to contract expiry | same |
| Sizing | 1.40x cover on DOE engineer's P90 output | same |
| Parent guarantee | capped at $60m | $79m |

- The company says terms may change and gives no assurance of closing. Press reports of a "$4.3bn loan" leave out capitalised interest [SLT17](https://www.sltrib.com/news/environment/2026/12/17/what-fervos-cape-station-could/).
- **Equity (inference):** $2.2bn less $1.75bn = $450m, or $1.1m per MW, for the Google 400. Without the loan, management's earlier plan was project debt at about 70% loan-to-value in mid-2027 [Q3call](https://www.fool.com/earnings/call-transcripts/2026/11/09/fervo-energy-frvo-q3-2026-earnings-call-transcript/): $660m, or $1.65m per MW. Both fit inside $1.9bn of cash; 1 GW without federal money would not leave much.
- **Does the debt fit? (inference, rate assumed):** $1.9bn over 15 years at an assumed 5% costs $183m a year. Google revenue of about $313m less $63m of operating cost covers it 1.37x, close to the 1.40x test. There is little room for lower output.

### Tax credits in force

| Rule | Detail | Source |
|---|---|---|
| Phase-out | "Applicable year" is 2032: 100% for starts to end-2033, 75% in 2034, 50% in 2035, zero after | [45Y](https://www.law.cornell.edu/uscode/text/26/45Y) |
| Wind and solar cut-off | in service by end-2027; does **not** apply to geothermal | [45Y](https://www.law.cornell.edu/uscode/text/26/45Y) |
| Production credit | $31/MWh for 2026 sales if wage rules are met ($6 if not), for 10 years | [FR45Y](https://www.govinfo.gov/content/pkg/FR-2026-09-04/pdf/2026-18105.pdf), [45Y](https://www.law.cornell.edu/uscode/text/26/45Y) |
| Foreign content | share of equipment cost not from "prohibited foreign entities" must be at least 40% for 2026 starts, 45% 2027, 50% 2028, 55% 2029, 60% after | [7701](https://www.law.cornell.edu/uscode/text/26/7701), [N2615](https://www.irs.gov/pub/irs-drop/n-26-15.pdf) |
| Selling credits | cash only, tax-free to seller, no sale to specified foreign entities | [6418](https://www.law.cornell.edu/uscode/text/26/6418) |
| Fervo's use | Phase I: ITC on wells and field, PTC on plant; later blocks: PTC assumed | [DRS/A2](https://www.sec.gov/Archives/edgar/data/1853868/000162827926000385/filename1.htm) |

The 10-Q's text on an earlier phase-out describes the wind and solar rule [10-Q3](https://www.sec.gov/Archives/edgar/data/1853868/000162828026072482/frvo-20260930.htm). A start in 2026-28 is well inside the window; the risk is parts, not dates (inference).

**Permits law.** The Bipartisan American Affordability and Jobs Act was signed on 3 Dec 2026 and makes data centres pay for the grid that serves them [DLA](https://www.dlapiper.com/en/insights/publications/2026/12/baaja-permitting-reform). Snippets say it speeds BLM geothermal drilling permits but disagree on 30 or 60 days (*search snippet*).

## F. Costs

- Stock pay: $14.2m in Q3 ($13.8m awards, $0.4m ESPP), $25.1m in nine months, against $1.7m a year earlier [R53](https://www.sec.gov/Archives/edgar/data/1853868/000162828026072482/R53.htm). Unrecognised market-based grants of $41.6m fair value are still to come (sum of three tranches, inference). Split by income-statement line: not in the pages read.
- Capex $656.0m in nine months; $6.2m of interest capitalised in Q3 [XBRL](https://data.sec.gov/api/xbrl/companyfacts/CIK0001853868.json). Assets of $514.3m went into service with block 1, including shared field and lines [Q3PR](https://www.sec.gov/Archives/edgar/data/1853868/000162828026071911/exhibit991earningsrelease1.htm).
- Depreciation was $0.3m in Q3 and will step up from Q4 [XBRL](https://data.sec.gov/api/xbrl/companyfacts/CIK0001853868.json).
- Federal losses carried forward: $124.0m at Jun 2026, no expiry [10-Q2](https://www.sec.gov/Archives/edgar/data/1853868/000162828026056457/frvo-20260630.htm).
- Royalty of $5/MWh inside the Phase I partnership [Intermediate](https://www.sec.gov/Archives/edgar/data/1853868/000162828026025821/exhibit1014-sx1.htm). Lease payments $237.6m undiscounted [R51](https://www.sec.gov/Archives/edgar/data/1853868/000162828026072482/R51.htm).
- DOE grant $23.1m to Jul 2027; $20.0m of further awards selected, not signed [10-Q3](https://www.sec.gov/Archives/edgar/data/1853868/000162828026072482/frvo-20260930.htm).
- Fervo's pre-opening spend is about half drilling and completions [Q2call](https://www.fool.com/earnings/call-transcripts/2026/08/19/fervo-energy-frvo-q2-2026-earnings-call-transcript/).

## G. Customers and contracts

| Buyer (project) | MW | Start | Price | Length | Source |
|---|---|---|---|---|---|
| Shell Energy NA (Cape 5) | 31 | deadline 1 Oct 2026 | not public | 15 | [E-5404](https://docs.cpuc.ca.gov/PublishedDocs/Published/G000/M571/K376/571376556.PDF), [Granite](https://www.sec.gov/Archives/edgar/data/1853868/000162828026025821/exhibit1016-sx1.htm) |
| SCE (Cape 3) | 62 | 1 Jan 2027 | not public; about $99/MWh average per Jefferies [Morph](https://www.morpheus-research.com/fervo/) | 15 + 5 | [E-5404](https://docs.cpuc.ca.gov/PublishedDocs/Published/G000/M571/K376/571376556.PDF) |
| SCE (Cape 4) | 336 | was 1 Jun 2028; see fact 1 | as above | 15 + 5 | [E-5404](https://docs.cpuc.ca.gov/PublishedDocs/Published/G000/M571/K376/571376556.PDF) |
| Clean Power Alliance (Cape 2) | 48 (30 + 18) | was Q2 2028; see fact 1 | not public; "best-priced geothermal offer" in 2022 (*search snippet*) | 15 | [CPA25](https://files.cleanpoweralliance.org/uploads/2025/02/Clean-Power-Alliances-Expanded-Carbon-Free-Geothermal-Supply-Will-Avoid-173-Million-Pounds-of-Greenhouse-Gas-Emissions-Annually-Press-Release-2-28-2025.pdf), [CPA22](https://cities-index.com/ccas/clean_power_alliance/2022-09-01-board-of-directors/agenda-packet.html) |
| CalChoice, Clean Energy Alliance, Desert (Cape 1) | 26 | 1 Jan 2031, was 1 Jun 2026 | not public | 15 | [DCE](https://docs.cpuc.ca.gov/PublishedDocs/Efile/G000/M571/K368/571368861.PDF), [CEA](https://thecleanenergyalliance.org/wp-content/uploads/2026/06/06-25-2026-CEA-Agenda-Packet.pdf) |
| NV Energy for Google (Corsac) | 115 (94.6 average) | about 1 Feb 2030 | **$107.00 flat** | 15 | [IRP26](https://www.nvenergy.com/publish/content/dam/nvenergy/brochures_arch/about-nvenergy/rates-regulatory/recent-regulatory-filings/irp/IRP-Volume-26.pdf) |
| East Bay Community Energy (Churchill Co., NV) | 40 | was Q4 2026; status MISSING | not public | MISSING | [EBCE](https://cal-cca.org/fervo-energy-signs-40-mw-geothermal-ppa-with-ebce/) (*search snippet*) |
| Google Energy (Cape 6) | 396 in four 99s | from Q3 2028 | not public | 15 | [GOOG8K](https://www.sec.gov/Archives/edgar/data/1853868/000162828026059707/frvo-20260826.htm) |
| **Sum** | **1,054** | | $11.9bn total | about 15 | [Q3PR](https://www.sec.gov/Archives/edgar/data/1853868/000162828026071911/exhibit991earningsrelease1.htm) |

My sum matches the reported total exactly, which supports the list, including the older EBCE deal (inference).

**Google Cape price (inference).** Backlog rose from $7.2bn to $11.9bn when 396 MW was added. That is $99-113/MWh at capacity factors of 91% down to 80%, and $109 at Fervo's 83%. It is wrong if older contracts were re-priced in the same quarter.

**Concentration.** Google stands behind 511 MW (48%) and SCE 398 MW (38%) (inference). About $5.7bn of the earlier $7.2bn depended on federal land [10-Q1](https://www.sec.gov/Archives/edgar/data/1853868/000162828026044799/frvo-20260331.htm).

**Nevada contract in detail** (the only full text found, [IRP26](https://www.nvenergy.com/publish/content/dam/nvenergy/brochures_arch/about-nvenergy/rates-regulatory/recent-regulatory-filings/irp/IRP-Volume-26.pdf)): 872,140 MWh a year (86.6% of nameplate); surplus $61.50, test power $53.50, early power $80.25. Delay costs $233 per MW-day to day 60, $467 to day 120, then $700; the buyer may end it after 360 days. Below 90% of supply over two years Fervo pays replacement cost; below 80% is a default. Security rises to $9.66m, then $12.7m. Tax-law risk sits with Fervo. State approval came in May 2025 [TGE-NV-s](https://www.thinkgeoenergy.com/nevada-approves-first-of-its-kind-geothermal-power-supply-agreement/) (*search snippet*).

**Other contracts.** Missed deadlines bring damages, and buyers may leave if a plant is not running within six months [DRS](https://www.sec.gov/Archives/edgar/data/1853868/000162827925000825/filename1.htm). Google's Cape contract is take-or-pay even if its Utah campus is never built [DCF](https://www.datacenterfrontier.com/energy/article/55418235/googles-utah-deal-puts-geothermal-power-on-the-data-center-map). If Fervo does not make the promised offer of about 600 MW more, it must repay some Google payments; the filing says the sum cannot be estimated [GOOG8K](https://www.sec.gov/Archives/edgar/data/1853868/000162828026059707/frvo-20260826.htm).

**The 3 GW framework is not binding** [GOOGPR](https://www.sec.gov/Archives/edgar/data/1853868/000162828026059707/exhibit991pressrelease9126.htm), [DRS/A2](https://www.sec.gov/Archives/edgar/data/1853868/000162827926000385/filename1.htm). The option for about 600 MW needs Google's acceptance, a final contract and Utah SB 132 approvals [GOOG8K](https://www.sec.gov/Archives/edgar/data/1853868/000162828026059707/frvo-20260826.htm).

**Government.** No federal revenue; exposure is through the loan offer, credits, grants and federal land (66% of acreage) [10-Q1](https://www.sec.gov/Archives/edgar/data/1853868/000162828026044799/frvo-20260331.htm).

## H. Management, governance, insiders

CEO Tim Latimer and CTO Jack Norbeck (founders); CFO David Ulrey; COO Sarah Jewett (from 15 Jun 2026, $400,000 salary, 55% bonus target [8K-Jun10](https://www.sec.gov/Archives/edgar/data/1853868/000162828026042278/frvo-form8xkitem502lwdraft.htm)); Chief Legal Officer Gustavo Torres. Change-of-control pay for the CEO is 36 months of salary [Severance](https://www.sec.gov/Archives/edgar/data/1853868/000162828026029515/exhibit107-sx1a.htm). Founders control the vote (D). The company reported material weaknesses in financial controls at FY2025 [DRS](https://www.sec.gov/Archives/edgar/data/1853868/000162827925000825/filename1.htm); no statement that they are fixed was found.

| Insider | Date | Shares sold | Price | Proceeds | Type | Source |
|---|---|---|---|---|---|---|
| Latimer (CEO) | 1 Dec 2026 | 314,897 | 11.11 and 11.86 | $3.65m | 10b5-1, adopted 2 Sep | [F4-Latimer](https://www.sec.gov/Archives/edgar/data/1853868/000149315226055307/xslF345X06/ownership.xml) |
| Norbeck (CTO) | 3 Dec 2026 | 191,000 | 12.57 and 12.99 | $2.43m | 10b5-1, adopted 4 Sep | [F4-Norbeck](https://www.sec.gov/Archives/edgar/data/1853868/000162828026077740/xslF345X06/wk-form4_1796680850.xml) |
| Gradl (SVP) | 15 Dec 2026 | 27,767 | 12.90 | $0.36m | 10b5-1, adopted 3 Sep; from options at $1.31 | [F4-Gradl](https://www.sec.gov/Archives/edgar/data/1853868/000162828026079719/xslF345X06/wk-form4_1797455206.xml) |
| **Total** | | **533,664** | | **$6.44m** | all planned; no open-market buying | inference |
| Gradl, notice only | 22 Dec 2026 | 27,767 | | $0.47m | Form 144 | [144-Gradl](https://www.sec.gov/Archives/edgar/data/1853868/000195917326008961/xsl144X01/primary_doc.xml) |

- Latimer still holds 5.99m Class B and 1.39m options in one grant; Norbeck 1.30m Class B directly [F4-Latimer](https://www.sec.gov/Archives/edgar/data/1853868/000149315226055307/xslF345X06/ownership.xml), [F4-Latimer-Oct](https://www.sec.gov/Archives/edgar/data/1853868/000149315226049664/xslF345X06/ownership.xml), [F4-Norbeck](https://www.sec.gov/Archives/edgar/data/1853868/000162828026077740/xslF345X06/wk-form4_1796680850.xml). Sales were about 5% and 13% of those Class B holdings (inference).
- The plans were set up a month before the short report and after the Google deal was signed, and the CEO sold within three weeks of the lock-up ending. Whether the founders knew of the pilot's decline in September is a fair question, not a finding (inference).
- Jewett, Torres and Latimer used options in October and kept the shares (FMP insider list, [F4-Latimer-Oct](https://www.sec.gov/Archives/edgar/data/1853868/000149315226049664/xslF345X06/ownership.xml)).

## I. Industry and rivals

| Rival | Method | Status | Money and price | Source |
|---|---|---|---|---|
| Ormat | Natural fields; two EGS pilots | 1,358 MW geothermal and solar. Pilots with SLB and Sage start drilling late 2026 or early 2027. First commercial EGS planned at Dixie Valley, contract in negotiation. 170,000 EGS acres, 5-6 GW | 2025 average price $92.6; new contracts over $100; 150 MW for Google at $107 pending | [OrmatQ3](https://www.sec.gov/Archives/edgar/data/0001296445/000143774926034968/ex_1038582.htm); prices [CR160](https://abundanceeconomicsresearch.substack.com/p/fervo-energy-company-nasdaq-frvo) secondary |
| Sage | Pressure-driven wells | Up to 150 MW for Meta; first phase was 2027. No pilot result found | $97m raised Jan 2026, Ormat $25m of it | [Sage-s](https://www.datacenterdynamics.com/en/news/meta-backed-geothermal-firm-sage-closes-97m-funding-round-announces-first-commercial-facility/) (*search snippet*) |
| Quaise | Very deep, very hot rock | 50 MW for Google in Oregon, as early as 2030; two stages cost about $350m | Contract worth over $500m, which is about $85/MWh over an assumed 15 years at 90% (inference) | [Quaise](https://www.utilitydive.com/news/google-signs-50-mw-superhot-geothermal-ppa-with-quaise-energy/875217/) |
| XGS | Closed loop | 150 MW agreement with Meta; $10m test well started Dec 2026 near Socorro; service by 2030 | Early stage | [XGS-s](https://www.datacenterdynamics.com/en/news/xgs-starts-test-drilling-for-meta-linked-enhanced-geothermal-project-in-new-mexico/) (*search snippet*) |
| Eavor | Closed loop | Bavaria: planned 8 MW electric, got 0.5-1.0 gross, about zero net; one of four well pairs; staff 147 to 80 | About EUR 350-368m project | [Eavor](https://cleantechnica.com/2026/05/13/eavors-geretsried-pivot-raises-hard-questions-about-next-gen-closed-loop-geothermal/) secondary |
| Zanskar | AI-found natural fields | 100 MW for Amazon, 20 years | about $105/MWh | [CR160](https://abundanceeconomicsresearch.substack.com/p/fervo-energy-company-nasdaq-frvo) secondary |

**What else the same customers can buy** ($/MWh)

| Source | Cost | Note |
|---|---|---|
| New geothermal, Fervo-like inputs | 107; **78** with investment credit | $7,000/kW, $160/kW-year [Lazard](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf) |
| Geothermal, all | 67-111; 46-95 with credit | [Lazard](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf) |
| Gas, combined cycle | 51-129; 107 at today's $2,400-2,600/kW quotes | gas at $3.45 [Lazard](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf) |
| Solar with storage | 61-156; 43-135 with credit | not round the clock: 4-hour battery at half of solar size [Lazard](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf) |
| New nuclear, Vogtle basis | 175-255 | [Lazard](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf) |
| Nuclear restarts / small reactors | 71 / 214 | illustrative [Lazard](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf) |
| Existing nuclear for hyperscalers | Vistra-Meta about 101; Crane 101-115; Talen-Amazon 65-92 | third-party estimates [SEQH](https://www.seqhresearch.com/p/hyperscaler-nuclear-ppa-economics) |
| Nevada solar with storage, same docket | average 102.76 (84.64-101.41 for three named bids) | [IRP26](https://www.nvenergy.com/publish/content/dam/nvenergy/brochures_arch/about-nvenergy/rates-regulatory/recent-regulatory-filings/irp/IRP-Volume-26.pdf) |
| NV Energy 2026 plan | geothermal average 105.56 (3 offers); solar with storage 113.89 (11) | [CR160](https://abundanceeconomicsresearch.substack.com/p/fervo-energy-company-nasdaq-frvo) secondary |

Reading (inference): at $100-110 Fervo is level with new gas at current turbine prices and with Nevada solar plus storage, and cheaper than new nuclear. It is not the cheapest power; it sells steady, clean and deliverable by 2028-30. Google's deal with Quaise shows it is not relying on Fervo alone.

### Earlier failures, and what is different

| Project | What happened | Source |
|---|---|---|
| Raser, Thermo No. 1, **same Utah county** | Natural field. About 10 MW planned (*search snippet*, [Raser08-s](https://www.sec.gov/Archives/edgar/data/0001103078/000119312509056940/d10k.htm)); about 8 gross and 6 net reached. Cooler, weaker wells and faulty units; 3 of 7 producers idle. Sold at $78/MWh. Wrote off $67.6m in 2010, bankrupt Apr 2011, shares cancelled | [Raser10K](https://www.sec.gov/Archives/edgar/data/0001103078/000114420411022542/v218751_10k.htm), [Raser8K](https://www.sec.gov/Archives/edgar/data/0001103078/000118143111048005/rrd321208.htm) |
| Geodynamics, Habanero, Australia | EGS at 4.2 km, up to 215C but only 19 kg/s in 2013; 1 MW pilot; A$88.8m written off as weak power demand and the need for new lines made it uneconomic | [Habanero](https://publications.mygeoenergynow.org/grc/1033770.pdf), [Geodyn](https://reneweconomy.com.au/geodynamics-writes-cooper-basin-geothermal-assets-40047/amp) |
| Basel 2006, Pohang 2017 | Quakes of 3.4 and about 5.5; both stopped | [SLT18](https://www.sltrib.com/news/environment/2026/12/18/utah-seismologist-weighs-recent/) |
| Soultz, France | Runs, but at 1.5 MW after decades | [WikiEGS](https://en.wikipedia.org/wiki/Enhanced_geothermal_system) |

**Different now:** horizontal wells with many separate fractures (93-121 kg/s against 19 at Habanero); drilling days down about 70%; a buyer with a strong balance sheet; $1.9bn of cash. **Not different:** output still depends on temperature holding for 15 years or more, and no EGS plant of this size has done that. Raser shows how cooler wells and a fixed price wipe out shareholders even when the plant runs.

## J. Strongest cases

**Bull**
- Block 1 opened on time and at 33 MW net, 23 months after construction began [CODPR](https://www.sec.gov/Archives/edgar/data/1853868/000162828026064103/exhibit991pressrelease10126.htm), [Q3PR](https://www.sec.gov/Archives/edgar/data/1853868/000162828026071911/exhibit991earningsrelease1.htm).
- Google signed 396 MW take-or-pay with an Alphabet guarantee, six weeks before the short report [GOOG8K](https://www.sec.gov/Archives/edgar/data/1853868/000162828026059707/frvo-20260826.htm).
- Federal money near 80% of cost at close to Treasury rates would cut the equity need (E).
- Beaver County approved 4 GW more on 1 Dec 2026, ninefold the earlier limit; 900 of 4,800 acres still need federal approval [Cantech](https://www.cantechletter.com/2026/12/fervo-energy-is-a-buy-this-analyst-says/).
- Heat estimate for Cape doubled to 8.4 GW [Q3PR](https://www.sec.gov/Archives/edgar/data/1853868/000162828026071911/exhibit991earningsrelease1.htm). Land cost about $4 an acre; top 2025 federal bids were $344 in Utah and $410 in Nevada [10-Q1](https://www.sec.gov/Archives/edgar/data/1853868/000162828026044799/frvo-20260331.htm).
- Third-generation wells carry about 15 MW gross against 3 for the first [InvQ3](https://uk.investing.com/news/stock-market-news/fervo-energy-q3-2026-slides-first-commercial-geothermal-plant-online-93CH-4969191).

**Bear**
- The one well pair with a long public record is cooling at about 24F a year after two flat years, and never made its design output (B1).
- Backlog is softer than it looks: about 400 MW is being amended to about 2032, and 26 MW slipped nearly five years (facts 1 and 2, table G).
- Contract penalties bite if output falls: default below 80% in Nevada (G). Replacement wells are not in the company's unit example.
- Phase I partners take most early cash: Centaurus gets 60% then 53.6%, and Catalyst is paid first (E).
- Consensus for 2029-30 is above what dated contracts give (fact 2).
- Three earthquakes above M3 in eleven weeks, with new state rules due (B4).
- GeoExpro puts Phase II's return at about 8% before tax at $100/MWh and 67% capacity factor, 5% at 50% [GeoX2](https://geoexpro.com/how-fervo-is-digging-a-deep-financial-hole/).

**Litigation.** A class action covers buyers in the May 2026 IPO and alleges the prospectus left out pilot temperatures, water loss, drilling costs and transmission limits. Lead-plaintiff deadline 19 Jan 2027 [KaplanFox](https://www.financialcontent.com/article/newmediawire-2026-12-17-kaplan-fox-announces-a-securities-class-action-filed-against-fervo-energy-company-nasdaq-frvo-lead-plaintiff-deadline-is-january-19-2027). Filed 19 Nov 2026 in the Southern District of Texas per another law firm ([Class-s](https://www.prnewswire.com/news-releases/frvo-shareholder-alert-fervo-energy-company-securities-class-action-lawsuit---investors-with-losses-may-contact-suewallst-302969537.html), *search snippet*). These are allegations. The 10-Q, filed 10 Nov, listed no material legal matters [10-Q3](https://www.sec.gov/Archives/edgar/data/1853868/000162828026072482/frvo-20260930.htm).

## K. Dated catalysts

| Date | Event | Source |
|---|---|---|
| 28 Dec 2026 | Utah board considers up to $6.1bn of tax incentives for Google's campus | [GoogUT-s](https://constructionreviewonline.com/googles-utah-data-center-plan-faces-6-1b-incentive-vote/) (*search snippet*) |
| 1 Jan 2027 | Blocks 2 and 3 due; SCE 62 MW start date | [Q3PR](https://www.sec.gov/Archives/edgar/data/1853868/000162828026071911/exhibit991earningsrelease1.htm), [E-5404](https://docs.cpuc.ca.gov/PublishedDocs/Published/G000/M571/K376/571376556.PDF) |
| 19 Jan 2027 | Class-action deadline | [KaplanFox](https://www.financialcontent.com/article/newmediawire-2026-12-17-kaplan-fox-announces-a-securities-class-action-filed-against-fervo-energy-company-nasdaq-frvo-lead-plaintiff-deadline-is-january-19-2027) |
| Early 2027 | Curtailment during substation work | [Q2call](https://www.fool.com/earnings/call-transcripts/2026/08/19/fervo-energy-frvo-q2-2026-earnings-call-transcript/) |
| Feb-Mar 2027 (my estimate) | Q4 results and first formal guidance | [Q3call](https://www.fool.com/earnings/call-transcripts/2026/11/09/fervo-energy-frvo-q3-2026-earnings-call-transcript/) |
| Monthly | Nevada data for the pilot: a forecast of 318F for Dec 2026 is on record | [NDOM](https://www.arcgis.com/sharing/rest/content/items/dcccb7e35aee4885aa4e2aed84b505cf/data), [Zem](https://zemanium.com/fervo-project-red) |
| June 2027 | Utah delivery point into California retired; water lease ends (press says only "June") | [Morph](https://www.morpheus-research.com/fervo/), [SLT17](https://www.sltrib.com/news/environment/2026/12/17/what-fervos-cape-station-could/) |
| Mid-2027 | Google 400 project financing; Utah quake rules | [Q3call](https://www.fool.com/earnings/call-transcripts/2026/11/09/fervo-energy-frvo-q3-2026-earnings-call-transcript/), [SLT18](https://www.sltrib.com/news/environment/2026/12/18/utah-seismologist-weighs-recent/) |
| 30 Sep 2027 | Last day to elect the $2.9bn loan phase | [DOE8K](https://www.sec.gov/Archives/edgar/data/1853868/000162828026079475/frvo-20261216.htm) |
| Nov 2027 | Mercuria facility due | [DRS/A2](https://www.sec.gov/Archives/edgar/data/1853868/000162827926000385/filename1.htm) |
| Mid to end 2028 | Google 400 blocks | [Q3call](https://www.fool.com/earnings/call-transcripts/2026/11/09/fervo-energy-frvo-q3-2026-earnings-call-transcript/) |
| 1 Feb 2030 / Jun 2030 | Corsac deadline / Google expansion date | [IRP26](https://www.nvenergy.com/publish/content/dam/nvenergy/brochures_arch/about-nvenergy/rates-regulatory/recent-regulatory-filings/irp/IRP-Volume-26.pdf), [GOOG8K](https://www.sec.gov/Archives/edgar/data/1853868/000162828026059707/frvo-20260826.htm) |

## L. Unit economics

### Blocks and cost

| | Phase I (blocks 1-3) | Google 400 (4-11) | Later |
|---|---|---|---|
| MW | 3 x 33 = about 100 (lender papers: 93-97) | 8 x 50 = 400 | |
| Capex per kW | about $7,000 | $5,500 target, about $2.2bn | $3,000 target |
| Gross MW per producer | MISSING | about 15 | over 25 |
| Wells | MISSING | 8-10 per block; up to 80 | |
| Build time | 23 months | | 18-month aim |
| Capacity factor | 83% in company model; 91.3% in D&M's; 78% implied by SCE volumes (inference) | | |
| Life | 30 years or more claimed; contracts are 15 | | |

Sources: [Q3call](https://www.fool.com/earnings/call-transcripts/2026/11/09/fervo-energy-frvo-q3-2026-earnings-call-transcript/), [Q3PR](https://www.sec.gov/Archives/edgar/data/1853868/000162828026071911/exhibit991earningsrelease1.htm), [Granite](https://www.sec.gov/Archives/edgar/data/1853868/000162828026025821/exhibit1016-sx1.htm), [HoldCo](https://www.sec.gov/Archives/edgar/data/1853868/000162828026025821/exhibit1013-sx1.htm), [InvQ2](https://ng.investing.com/news/company-news/fervo-q2-2026-slides-drilling-gains-offset-559m-loss-93CH-2656112), [424B4](https://www.sec.gov/Archives/edgar/data/1853868/000162828026034849/fervoenergy-424b4.htm), [D&M-Cape](https://www.sec.gov/Archives/edgar/data/1853868/000162828026025821/exhibit991-sx1.htm), [E-5404](https://docs.cpuc.ca.gov/PublishedDocs/Published/G000/M571/K376/571376556.PDF). The first design cost over $15,000/kW [InvQ2](https://ng.investing.com/news/company-news/fervo-q2-2026-slides-drilling-gains-offset-559m-loss-93CH-2656112).

### Learning curve

| Well | Days | Feet | $/ft | Drilling cost $m (inference) |
|---|---|---|---|---|
| Project Red 1 (2022) | 71 | 11,220 | 994.62 | 11.2 |
| Project Red 2 | 58 | 11,211 | 1,106.74 | 12.4 |
| Cape 3 | 33.75 | 13,316 | 633.45 | 8.4 |
| Cape 4 | 25.91 | 13,272 | 471.59 | 6.3 |
| Cape 5 | 24.26 | 13,601 | 395.71 | 5.4 |
| Cape 6 | 20.10 | 13,289 | 346.45 | 4.6 |
| Cape 7 | 23.71 | 13,949 | 394.08 | 5.5 |
| Cape 8 | 22.27 | 13,734 | 357.36 | 4.9 |
| Fastest Phase I | 21 | 14,483 | | |
| Sawtooth 7 (Jul 2026) | 21 | 19,448 | MISSING | |

[Akindipe](https://pangea.stanford.edu/ERE/db/GeoConf/papers/SGW/2025/Akindipe.pdf) (after El-Sadi 2024); last two [Jul8](https://fervoenergy.com/fervo-energy-learning-curve-continues-on-3rd-generation-well-design-boosting-drilling-rates-by-143-since-its-first-cape-station-well/). Fervo claims time down 75% and cost per foot down 70% over 2022-25 [424B4](https://www.sec.gov/Archives/edgar/data/1853868/000162828026034849/fervoenergy-424b4.htm). Four rigs are running; 1.5 wells per rig per month would give over 400 MW a year [Q3call](https://www.fool.com/earnings/call-transcripts/2026/11/09/fervo-energy-frvo-q3-2026-earnings-call-transcript/), [Q2call](https://www.fool.com/earnings/call-transcripts/2026/08/19/fervo-energy-frvo-q2-2026-earnings-call-transcript/). Cape's first wells cost 84% of budget [Akindipe](https://pangea.stanford.edu/ERE/db/GeoConf/papers/SGW/2025/Akindipe.pdf).

### One MW-year

| Per MW, before replacement wells | At $115 (company) | At $107 (Corsac price) | At $99 (SCE, Jefferies) |
|---|---|---|---|
| Revenue at 83%, $000 | 836 | 778 | 720 |
| Operating cost, $000 | 160 | 160 | 160 |
| EBITDA, $000 | 676 | 618 | 560 |
| Yield on $7,000/kW | 9.7% | 8.8% | 8.0% |
| Yield on $5,500/kW | 12.3% | 11.2% | 10.2% |
| Yield on $3,000/kW | 22.5% | 20.6% | 18.7% |

Company example [DRS/A2](https://www.sec.gov/Archives/edgar/data/1853868/000162827926000385/filename1.htm): $650-700k without credits, $850-950k with. Other cells are inference. The $31 production credit adds about $225k for ten years at 83%.

### Decline and redrilling (inference, wide error)

- Half of $5,500/kW is drilling and completions [Q2call](https://www.fool.com/earnings/call-transcripts/2026/08/19/fervo-energy-frvo-q2-2026-earnings-call-transcript/): $137.5m per 50 MW block, or **$14-17m per well** with 8-10 wells. Drilling alone was about $5-8m, so fracturing and the rest cost as much or more. That fits the short seller's source on direction.
- Replacing one well per block every five years would cost $55-69k per MW a year, about 9-11% of EBITDA at $107. Two wells per block every five years takes 18-22%. The real rate is MISSING; the Nevada trend is a warning, not a model for Utah, where test flow per well was about three times higher.
- Phase I partners must fund replacement wells in proportion [Intermediate](https://www.sec.gov/Archives/edgar/data/1853868/000162828026025821/exhibit1014-sx1.htm); the Granite loan holds a reserve for them [Granite](https://www.sec.gov/Archives/edgar/data/1853868/000162828026025821/exhibit1016-sx1.htm).

### Resource claims

| Site | Low / best / high MW | Basis | Source |
|---|---|---|---|
| Cape, UT | 13,969 gross, heat in place, **no recovery factor** | D&M, 30 Jun 2024 | [D&M-Cape](https://www.sec.gov/Archives/edgar/data/1853868/000162828026025821/exhibit991-sx1.htm) |
| Cape, company view | 4,300, now 8,400 | Fervo's 30.5% recovery; newer D&M heat study | [424B4](https://www.sec.gov/Archives/edgar/data/1853868/000162828026034849/fervoenergy-424b4.htm), [Q3PR](https://www.sec.gov/Archives/edgar/data/1853868/000162828026071911/exhibit991earningsrelease1.htm) |
| Swift, NV | 1,655 / 3,363 / 5,587 | D&M, 31 Dec 2025 | [D&M-Swift](https://www.sec.gov/Archives/edgar/data/1853868/000162828026025821/exhibit993-sx1.htm) |
| Star, ID | 1,285 / 1,789 / 2,565 | same | [D&M-Star](https://www.sec.gov/Archives/edgar/data/1853868/000162828026025821/exhibit996-sx1.htm) |
| Marble, NV | 395 / 1,399 / 2,766 | same | [D&M-Marble](https://www.sec.gov/Archives/edgar/data/1853868/000162828026025821/exhibit992-sx1.htm) |
| Cross, NV | 297 / 1,194 / 2,831 | same | [D&M-Cross](https://www.sec.gov/Archives/edgar/data/1853868/000162828026025821/exhibit9910-sx1.htm) |
| Aspen, NV | 501 / 636 / 822 | same | [D&M-Aspen](https://www.sec.gov/Archives/edgar/data/1853868/000162828026025821/exhibit999-sx1.htm) |

D&M states there is "no certainty that it will be commercially viable" and that it did not verify company data.

### Pipeline by site

| Site | Stage | Permits, land, grid |
|---|---|---|
| Cape Phase I, 100 MW | Block 1 running since 30 Sep 2026; 2 synchronised 4 Nov; 3 in commissioning | All 80 permits held [10-Q3](https://www.sec.gov/Archives/edgar/data/1853868/000162828026072482/frvo-20260930.htm) |
| Cape Google 400 | Under construction; drilling 18% done | 96 of 179 permits held, 83 in process [10-Q3](https://www.sec.gov/Archives/edgar/data/1853868/000162828026072482/frvo-20260930.htm); line rights 400 + 105 MW to 2028 [APPA](https://www.publicpower.org/periodical/article/fervo-energy-executes-105-mw-transmission-service-agreement-tied-utah-geothermal-energy-project) |
| Cape 600 expansion | Offer stage | County approval Dec 2026 [Cantech](https://www.cantechletter.com/2026/12/fervo-energy-is-a-buy-this-analyst-says/); private line to Google's campus proposed [GOOG8K](https://www.sec.gov/Archives/edgar/data/1853868/000162828026059707/frvo-20260826.htm) |
| Corsac, NV, 115 MW (400-500 possible) | Pre-construction; notice to proceed due 1 Jan 2029 | Grid agreement 2 Jun 2022; half federal land [IRP26](https://www.nvenergy.com/publish/content/dam/nvenergy/brochures_arch/about-nvenergy/rates-regulatory/recent-regulatory-filings/irp/IRP-Volume-26.pdf). Nevada injection permit not yet held in Mar 2026; 30-day permits used [DRS/A2](https://www.sec.gov/Archives/edgar/data/1853868/000162827926000385/filename1.htm) |
| Blanford, UT | Appraisal, 555F well | [Q1PR](https://www.sec.gov/Archives/edgar/data/1853868/000162828026044474/exhibit991-earningsrelease.htm) |
| Marble, Swift, Aspen, Cross (NV), Star (ID) | Land and studies | up to $20m DOE awards, unsigned [10-Q3](https://www.sec.gov/Archives/edgar/data/1853868/000162828026072482/frvo-20260930.htm) |

Company totals: 36 MW operating, 466 building, 550 ready to build, 3,000 advanced, 54,700 early; 670,000 net acres, of which 260,000 are prospects [10-Q3](https://www.sec.gov/Archives/edgar/data/1853868/000162828026072482/frvo-20260930.htm). The 54.7 GW is land times a heat model, not projects (inference).

## Check of the first-look note (`screen/ideas/FRVO.md`)

- Confirmed: price, 1,054 MW and $11.9bn, $7,000/$5,500/$3,000 per kW, net cash, loan terms.
- **Correct:** "no temperature or flow figures for Utah" is too strong. Published papers give a 30-day test; what is missing is operating data.
- **Refine:** diluted shares ignore option prices; with a $2.43 strike the count is 323.9m, not 328.1m.
- **Add:** the note treats 1,054 MW as firm. About 400 MW is being amended.
- **Refine:** "30% or higher" water loss holds for recent short-seller months; the full-record figure is 25%.
