"""Inputs for Wave Life Sciences (WVE). US$ millions unless marked. Written 25 December 2026 before any value was calculated. Revised the same day after the review, again before the new run.
Each entry: key: ([bear, base, bull] or one number for all, label, unit, format, reason, source). model.py puts them in the workbook; independent_check.py uses the same numbers in a second calculation."""
import datetime as dt
CASES = ['Bear', 'Base', 'Bull']; PRICE = 2.60; VAL = dt.date(2026, 12, 24)
TF = dt.date(2027, 6, 30)                                                            # fat-drug data: the middle of the company's window, which is '2027'
T1, T2, T3 = dt.date(2027, 12, 31), dt.date(2028, 6, 30), dt.date(2029, 6, 30)      # deal or no deal, and the board's choice on WVE-006; Beam's pivotal data known; one-year look at WVE-006
Y0, Y1 = 2029, 2050                                                                  # years of the drug sheets
N0 = 197.228968+7.093656+2.76101+.286447; OPT = (24.367464, 7.97)                    # common, pre-funded warrants, stock units; options and strike
C0, AR0, LEASE = 431.0, 12.0, 43.271
Q3 = 'https://www.sec.gov/Archives/edgar/data/1631574/ (10-Q for 30 September 2026)'; K10 = 'https://www.sec.gov/Archives/edgar/data/1631574/000119312526073472/wve-20251231.htm'
BIO = 'https://www.cphi-online.com/46/resourcefile/11/36/30/2021%20Clinical%20Development%20Success%20Rates%202011-2020%20v17.pdf'; RES = 'companies/WVE/data/research.md'; J = 'Judgment'
BEAM = 'companies/BEAM, tab rNPV and data/research.md'; RID = 'https://zenodo.org/record/896657'; CIT = 'https://insights.citeline.com/IV004439/Deal-Terminations-Not-The-End-Of-The-Road-For-Licensed-Drugs'
CMS = 'https://data.cms.gov, Medicare Part B spending by drug (J0256, J0257) and Medicare Monthly Enrollment'; DLI = 'Deals tab'
RONA = 'https://www.dcatvci.org/top-industry-news/roche-rona-therapeutics-in-1-16-bn-rnai-obesity-drug-deal/'; PNP = 'https://www.nasdaq.com/press-release/arrowhead-pharmaceuticals-licenses-clinical-mash-program-targeting-pnpla3-madrigal'; SIR = 'https://www.biopharminternational.com/view/gsk-licenses-siranbio-sirna-candidate-sa030-for-cardiometabolic-disease-pipeline'; GUB = 'https://medcitynews.com/2025/03/abbvie-obesity-weight-loss-amylin-calcitonin-dacra-gubra-abbv/'
STATES = ['A', 'B', 'C']; SN = {'A': 'Beam approved', 'B': "Beam fails on safety or effect", 'C': 'FDA refuses the blood marker'}
I = {
 # ---- odds that are the same in every case, because one trial and one rival decide for all
 'prob': ([.42, .42, .16], 'Probability of the case', '%', 'p', "From a list with a fixed rule: small-patient-group RNA drugs approved in the US 2013 to 2023, plus the four plasma brands of this disease, losers in. Each product counts for the one or two cases its sales lie closest to, by ratio. Two counts, averaged: all 17 products, and the eight that were not first for their disease. Wave will not be first. It gives 41.5, 42.4 and 16.1. The odds move with my own sales: lower sales mean fewer launches lie below them", 'Launches tab'),
 'wacc': (.11, 'Discount rate', '%', 'p', 'Same as Intellia, CRISPR, Precision, Immatics and Cartesian on this list: no product on sale. Trial risk sits in the odds', J),
 'pA': (.637, "Chance Beam's drug is approved on the blood marker", '%', 'p', "Taken from the Beam model on this list: data hold (weighted 82%) times FDA accepts the marker (weighted 76%), case by case", BEAM),
 'pB': (.179, "Chance Beam's data do not hold: a liver event, or a weaker effect", '%', 'p', 'Beam model: one less 82%', BEAM),
 'pS': (.75, 'Chance the pivotal trial of WVE-006 starts on time with a design the FDA accepts', '%', 'p', 'Rare-disease drugs go from Phase 2 to Phase 3 45% of the time. Higher here because the company has said it will run it. Lower than certain because size, dose, start and cost are not agreed in public, there is no dose response, and the 600 mg result is not out. The full chain is tied to three published anchors on the Odds tab', BIO+' ; '+RES),
 'pP': (.58, 'Chance the one-year look is good enough to file', '%', 'p', 'Rare-disease drugs go from Phase 3 to filing 60% of the time. Up: the protein already rises in all three dose groups, to 11.9 to 13.6 uM. Down: those are peaks, 8 people a group with no control, higher doses did no better, and the FDA line used for plasma (11 uM) is a low point, not a peak. GSK saw the data and gave the drug back', BIO+' ; '+RES),
 'eA': (.85, 'Chance of early approval on blood markers after a good look, if Beam got it that way', '%', 'p', 'The path is then proven. Rare-disease filings pass 94% of the time. Lower, because a one-time fix is already on sale and the FDA can ask for more', BIO),
 'eB': (.55, 'Same, if Beam failed on its data', '%', 'p', 'The FDA has said so only in private talks. Its public table does not list the marker for this disease', RES),
 'eC': (.10, 'Same, if the FDA refused the marker to Beam', '%', 'p', 'A second refusal is the plain outcome', J),
 'pF': (.25, 'Chance of full approval on the two-year data, if there was no early approval', '%', 'p', "The company says breathing tests are not feasible, and lung scans are not accepted yet. An FDA panel once asked plasma makers for clinical proof. Sanofi and Takeda needed controlled trials", RES),
 'keep': (.92, 'Sales kept from the fourth year on, for the risk that the later proof fails', '%', 'p', "Two of Sarepta's three marker-approved drugs missed their proof trial in 2025 and stay on sale. So a loss, but a small one", 'companies/PYC/data/research.md'),
 # ---- patients
 'pool': ([10000, 12500, 15000], 'US patients already diagnosed, 2026', '#', 'n0', 'The company and Beam say 10,000 to 15,000. The same group as in the Beam model. The 200,000 who exist are not counted', BEAM),
 'new': ([150, 300, 600], 'New US patients a year, net of deaths', '#', 'n0', 'Three readings on 12,500 people: 150 at the Medicare pace since 2023, 210 from counts of plasma users in 2017 and 2026, 570 at the Medicare pace of 2020 to 2025. Bear: the first. Base: the average. Bull: the best five years go on. My version before this check was 500 / 800 / 1,500. No source supports that', 'companies/WVE/data/new_patients.md'),
 'treat': ([.68, .68, .75], 'Share of them on a repeated treatment', '%', 'p', '8,000 to 9,000 of 10,000 to 15,000 are on weekly plasma today, 68% at the middle of both. Bull: an injection under the skin wins a few who refuse infusions', RES),
 'r1': ([.12, .08, .05], 'Share of the group that takes a one-time gene fix each year at peak, any brand', '%', 'p', "The Beam model's own span, turned round: what is good for Beam is bad for Wave. These people leave Wave's market for good", BEAM),
 'n1': ([5, 6, 7], 'Years from first gene fix to that peak', '#', 'i', 'As in the Beam model, turned round', BEAM),
 'rB': (.5, 'Gene fixes if Beam fails: share of that pace, from 2032', 'x', 'n2', 'Serapha, Prime, Tessera and CRISPR follow about a year or more behind, and doctors would be warier', J),
 'rC': (.6, 'Gene fixes if the FDA refuses the marker: share of that pace, from 2032', 'x', 'n2', "The Beam model's own bear case: a longer trial with lung scans, first sales 2032", BEAM),
 'sA': ([.14, .29, .38], 'Wave share of the patients left, if Beam is on sale', '%', 'p', 'The study of US launches gives 10%, 20% and 34% of the whole market. The gene fix already takes its patients out of the count, so I divide by the part not yet fixed when Wave reaches full share: about 68% in the base and 88% in the bull. The bear uses 68% too, not its own 41%, because a weak drug does not gain when the gene fix does better', RID),
 'sB': ([.18, .33, .50], 'Same, if Beam failed', '%', 'p', 'Wave would lead the new class. A third of promotion, on time, third drug coming: 32%. Sanofi still has controlled data', RID),
 'sC': ([.14, .27, .42], 'Same, if the FDA refused the marker', '%', 'p', 'Sanofi and plasma have full approval and Wave comes late with two-year data', RID),
 'px': ([80, 100, 140], 'Net price: what a payer spends a year on an average user, in 2026 dollars ($ thousand)', '$k', 'n0', 'Medicare paid $99,565 a plasma user in 2025. Insurers paid $82,002. Bear: Wave must undercut. Bull: near the top of the list prices of $100,000 to $150,000. Canada asked for a 93% cut', RES),
 'pg': ([0, .02, .02], 'Price growth a year', '%', 'p', 'About inflation. Bear: four or more ways to treat', J),
 'comp': ([1, 1, .90], 'Part of that price really paid after missed doses and part years', '%', 'p', 'The bear and base prices are averages over real users, so missed doses are already in them. My draft took 15% off again. The bull price is a list price for a full year, so 10% comes off', CMS),
 'exus': ([.20, .30, .35], 'Sales outside the US, share of US sales', '%', 'p', 'Same as the Beam model', BEAM),
 'L': ([2032.0, 2031.0, 2030.5], 'First sale after early approval (year)', 'year', 'n1', 'Trial starts mid-2027, a year to fill, one-year look in mid-2029, half a year to file, a year of review. Bull: fast review. Bear: a year lost to more patients or a control group', RES),
 'dF': (1.25, 'Extra years if it must wait for the two-year data', 'yrs', 'n2', 'One more year of treatment and the fuller file', J),
 'ramp': ([6, 5, 4], 'Years from first sale to full share', '#', 'i', 'Onpattro, Givlaari and Vyondys still grew in year five', 'Launches tab'),
 'X': ([2041, 2043, 2045], 'Last year before copies', 'year', '0', 'The 10-K gives patent families only: composition 2033 to 2045 or later. No date for this drug. Orphan status adds seven years from approval, so to 2038 at least', K10),
 'ero': (.5, 'Sales lost each year after that', '%', 'p', 'RNA drugs are hard to copy, but the price falls', J),
 # ---- what it costs to sell
 'cg': ([.15, .12, .10], 'Making and shipping, share of sales', '%', 'p', 'Wave makes its own RNA. Beam model: 8% plus 10%', J),
 'fix': ([55, 65, 90], 'Lung sales team and support a year ($m)', '$m', 'm0', 'Beam model: 55 / 75 / 110. Wave sells for the lung only', BEAM),
 'fb': (.5, 'Share of that team a buyer or partner needs', '%', 'p', 'Grifols, Takeda, CSL and Sanofi already call on these doctors', J),
 'post': ([35, 28, 28], 'Trials after the look, a year to 2033 ($m)', '$m', 'm0', 'Same as the Beam model: the second trial year, longer follow-up', BEAM),
 'corp': (40, 'Overhead and basic research if it sells the drug alone, a year ($m)', '$m', 'm0', 'G&A was $72M in nine months of 2026. A one-drug company needs about a third of today', Q3),
 'infl': (.02, 'Cost inflation', '%', 'p', 'About inflation', J),
 'wc': (.12, 'Working capital, share of added sales', '%', 'p', 'About six weeks of sales', J),
 'tax': (.21, 'Tax rate', '%', 'p', 'US federal rate', J),
 'nol': (750, 'Tax losses it can use if it sells the drug alone ($m)', '$m', 'm0', 'US federal $501M at the end of 2025, plus about two years of US losses. Past share sales may limit it. UK $415M and Singapore $145M are not counted', K10),
 'nll': (.8, 'Share of profit that old losses can offset', '%', 'p', 'US rule', J),
 'fil': (20, 'Filing cost ($m)', '$m', 'm0', 'File, plant checks', J),
 # ---- who sells it
 'qto': (.20, 'Chance a buyer takes the whole company after a good look', '%', 'p', 'The Cartesian and 4D models count two in ten and two in eleven late-stage winners bought. Sanofi paid $1,700M for the owner of its lung-protein drug after early data', 'companies/RNAC and FDMT, Deals tabs'),
 'bp': (.8, 'What that buyer pays, share of what the drug is worth to it', '%', 'p', 'Bids compete, but the buyer must earn something', J),
 'fl': (.5, 'What a licence brings after a good look, share of what the drug is worth to the partner', '%', 'p', "GSK's deal on this very drug: up to $525M of milestones and royalties up to the high teens. On a drug earning half its sales, about 20% of sales is near 40% to 50% of the profit", RES),
 'f1': (.30, 'Same, if it is licensed at the end of 2027, before the look', '%', 'p', 'GSK has just handed it back and no one took the other two drugs in two years', RES),
 'qL': (.5, 'Chance that a partner can be found at the end of 2027', '%', 'p', 'GSK gave this drug back. Wave looked for partners for two other drugs for two years and found none. On the other side it has signed four partners in its life. If none comes, the board picks the better of selling shares to run the trial, or stopping', RES),
 'own': (.5, 'Part of a licence that follows sales', '%', 'p', 'Royalties and sales payments follow the case, up-front money does not', J),
 # ---- money
 'cQ': (66, 'Cash costs, fourth quarter of 2026 ($m)', '$m', 'm', 'Research 53.8 plus overhead 25.4, less share pay 10.3 and depreciation 0.9, is 68.0 in the third quarter', Q3),
 'fq': (30, 'Cash saved in 2027 if the fat drug fails ($m)', '$m', 'm0', 'Data in the middle of the year, spread evenly over 2027, leave about one quarter after a failure once staff notice and trial close-out are served. A quarter costs 63 today and about 19 for one drug and its trial. I count two thirds of the gap', J),
 'c27': (252, 'Cash costs, 2027 ($m)', '$m', 'm0', 'About 63 a quarter. With interest and the GSK money that leaves the cash at zero in the third quarter of 2028, as the company says', RES),
 'yc': (.04, 'Interest earned on cash', '%', 'p', '$4.4M in the third quarter on about $460M', Q3),
 'sb': (25, 'New share awards to the end of 2027, at market value ($m)', '$m', 'm0', '11.0M shares approved in November 2026, at about $2.60. Awards already made are in the share count. They cost holders value but no cash, so they do not add to the cash the trial needs', RES),
 'rs': (35, 'Cost of shrinking to one drug at the end of 2027 ($m)', '$m', 'm0', '317 staff, about 200 leave at about $130,000 each, plus ending contracts', J),
 'cl': (30, 'Extra cost of closing for good ($m)', '$m', 'm0', '$43M of lease debt to 2038, part of it passed on, plus the last staff and patient follow-up', Q3),
 'lean': (45, 'Cost a year of the one-drug company, without the trial ($m)', '$m', 'm0', 'About a sixth of today. Rent alone is about 5', J),
 'tr12': (20, 'Pivotal trial, first half of 2028 ($m)', '$m', 'm0', 'No size or cost is published. I assume about 120 patients and $90M in all, $750,000 each: 15 in the 2027 budget, 20, 40, and the rest after the look. The record does not ask for more. A study of pivotal trials gives a middle of $41,117 a patient. Kamada spent 5 to 6 a year on a two-year controlled trial in this disease. Beam plans 45 a year', RES),
 'tr23': (40, 'Pivotal trial, mid-2028 to mid-2029 ($m)', '$m', 'm0', 'As above', J),
 'buf': (20, 'Cash the board wants left at the look ($m)', '$m', 'm0', 'About five months of costs', J),
 'disc': (.25, 'Discount, warrants and fees when shares are sold after a failure', '%', 'p', 'The last four offerings of Wave came 2%, 27%, 2% and 11% below the last close, average 11%, plus 6% in fees. All followed calm or good news. Precision Bio, in need, had to add warrants twice: about 30% and 50% in all. One sale in three on such terms makes 25%', 'Deals tab'),
 'shl': (10, 'Cost of living off a licence, all years, worth at the look ($m)', '$m', 'm0', 'A handful of people', J),
 # ---- fat drug
 'oC': (.20, 'Chance the 2027 data show a clear gain on top of tirzepatide', '%', 'p', "Seven tests added a drug that does not cut appetite to a GLP-1 drug. By six months two of seven gained 4 points, both by silencing this pathway in 9 and 23 people with diabetes, as in Wave's trial. A third got there after 72 weeks. That is 29% to 43%, middle 36%. Times 70%, because Wave saw no more effect at higher doses and only 0.9% alone. Times 80%, because the gap must also be statistically clear, in 2027", 'Odds tab'),
 'oA': (.03, 'Chance it shows 5% or more weight loss alone', '%', 'p', 'The FDA line. The drug showed 0.9% in six months', RES),
 'up': ([100, 185, 350], 'Up-front money after a good result ($m)', '$m', 'm0', 'Rule: every licence since 2023 of one weight-loss drug that was in human tests but not past Phase 2, with a published up-front sum. Nine deals, from 70 to 1,650. Cut into three equal groups, I take the middle one of each. A silencer without weight data brought 100. The 1,650 went to a drug that had shown 8.6%, so it is not my bull', DLI),
 'ms': (1000, 'Later payments in such a deal, at most ($m)', '$m', 'm0', 'The two silencer deals: Rona 1,060, SiranBio up to 1,005 in all. Others promise about 1,900, but most of that follows sales far above the ones I assume', RONA+' ; '+SIR),
 'msf': (.16, 'Worth of those payments at the end of 2027, share of the most', '%', 'p', '40% tied to trials and approval at 45% odds, 60% to sales at 15%, is 27%. Five years away on average', J),
 'ry': (.11, 'Royalty', '%', 'p', 'High single digits to mid-teens in the Arrowhead deal', PNP),
 'op': ([1000, 2000, 4000], 'Peak sales of the fat drug if approved ($m)', '$m', 'm0', 'A muscle-sparing add-on beside much stronger drugs, with Arrowhead, Rona, Alnylam and five more on the same path', J),
 'os': (.45, 'Chance of approval after a good result', '%', 'p', 'Metabolic drugs: 55.7% from Phase 3, lower because Phase 2b is still to come', BIO),
 'oy': (2.9, 'Years of peak sales, worth at the end of 2027', 'x', 'n1', 'First sale 2033, five years to peak, copies from 2043, 11% a year', J),
 'od': (.75, 'Chance a deal follows a good result', '%', 'p', 'Wave found no partner for two other drugs in two years. A deal would need a buyer without its own', RES),
 'ox': (2.5, 'If it works alone: worth, times the add-on deal', 'x', 'n1', 'It would then be a drug of its own. Roche paid $2,700M for Carmot', J),
 # ---- GSK drugs and the platform
 'gn': (4, 'GSK drugs picked', '#', 'i', 'Four picked. The first term ends about 27 January 2027. I count no more', RES),
 'gk': ([.4, .6, .75], 'Chance GSK keeps going', '%', 'p', 'It can quit at will and has given one Wave drug back', RES),
 'gd': (150, 'Trial and approval payments per drug, at most ($m)', '$m', 'm0', 'Up to $1,200M over eight drugs', RES),
 'gf': (.09, 'Worth of those at the end of 2027, share of the most', '%', 'p', 'From before human trials: 65% start, 35% reach Phase 2, 10% Phase 3, 6% approval. Paid late and mostly at the end: 15%, then six years or so', J),
 'gp3': ([.05, .08, .11], 'Chance of approval per GSK drug', '%', 'p', 'RNA silencers: 13.5% from Phase 1, all drugs 7.9%. Times 65% to get into people', BIO),
 'gs': (700, 'Peak sales per GSK drug ($m)', '$m', 'm0', 'A middling large-disease drug', J),
 'gr': (.12, 'Royalty', '%', 'p', 'Low teens', RES),
 'gy': (1.9, 'Years of peak sales, worth at the end of 2027, sales payments included', 'x', 'n1', 'First sale 2036', J),
 'pl': ([0, 30, 65], 'WVE-008, the technology and the rest, worth at the end of 2027 ($m)', '$m', 'm0', "Partners returned about 33 cents for each dollar Wave has spent over its life. About $200M of research not tied to a named drug runs to the end of 2027. Base: half that return. Bull: all of it. Bear: nothing. WVE-008 has only mouse data", RES),
}
SCAL = {k: (list(v[0]) if isinstance(v[0], list) else [v[0]]*3) for k, v in I.items()}; WHY = {k: v[1:] for k, v in I.items()}
DRAFT = dict(new=0, sA=[.10, .20, .34], comp=[.85, .85, .90], up=[50, 125, 300], oC=.15, disc=.15, fq=0, prob=[.33, .475, .195])   # first draft
OLD = {'qL': 1.0}                                                                     # the first run had a partner for certain

# ---- launch list. Product, year approved, US sales used, first for its disease?, note, source. Rivfloza (Novo) is left out: no sales figure is published, and unknown is not the same as nothing
PYC_, AL10, SRP, IO25 = 'companies/PYC/data/research.md, table I5', 'https://app.edgar.tools/companies/ALNY/disclosures/revenue', 'https://investorrelations.sarepta.com/static-files/c10ec226-e90e-4f62-a722-ed73fa1dc486', 'https://ir.ionis.com/news-releases/news-release-details/ionis-reports-fourth-quarter-and-full-year-2025-financial'
ALQ = 'https://www.businesswire.com/news/home/20260212811388/en'; MKT = 'https://www.fortunebusinessinsights.com/industry-reports/aatd-augmentation-therapy-market-100169'
LAUNCH = [('Kynamro (Ionis)', 2013, 0, 'No', 'Off the market in 2018. Counted as zero', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC7854307'), ('Exondys 51 (Sarepta)', 2016, 422, 'Yes', 'Fifth year, 2021', PYC_), ('Spinraza (Biogen)', 2016, 1905, 'Yes', 'Fifth year, 2021, worldwide. Far above the border in the US too', PYC_), ('Onpattro (Alnylam)', 2018, 97.7, 'Yes', 'Fifth year, 2023, US. Its successor had taken over', AL10), ('Tegsedi (Ionis)', 2018, 0, 'No', 'Taken off the US market from 2023. Counted as zero', 'https://www.goodrx.com/tegsedi'), ('Givlaari (Alnylam)', 2019, 165.4, 'Yes', 'Fifth year, 2024, US', AL10), ('Vyondys 53 (Sarepta)', 2019, 137.5, 'Yes', 'Fifth year, 2024', SRP),
 ('Viltepso (Nippon Shinyaku)', 2020, 112.2, 'No', 'Fifth year, to March 2025, US. 108.9 the year after', 'https://www.nippon-shinyaku.co.jp/file/download.php?file_id=11065, page 7'), ('Oxlumo (Alnylam)', 2020, 191.4, 'Yes', 'Fifth year, 2025, worldwide: no US split found', ALQ), ('Amondys 45 (Sarepta)', 2021, 299.1, 'Yes', 'Fourth full year, 2025. On the border', SRP), ('Amvuttra (Alnylam)', 2022, 1731.2, 'No', 'Third full year, 2025, US. Helped by a much larger heart use', AL10), ('Qalsody (Biogen)', 2023, 87, 'Yes', 'Second full year, 2025, worldwide', PYC_), ('Wainua (Ionis, AstraZeneca)', 2023, 212, 'No', 'Second year, 2025, worldwide', IO25),
 ('Prolastin (Grifols), this disease', 1987, 536, 'Yes', '63% of a US plasma market of about $850M', MKT), ('Aralast (Takeda), this disease', 2002, 90, 'No', 'Half of what Prolastin and Glassia leave: my split', MKT), ('Zemaira (CSL), this disease', 2003, 90, 'No', 'Half of what Prolastin and Glassia leave: my split', MKT), ('Glassia (Kamada, Takeda), this disease', 2010, 134, 'No', '16% of the market, its share of what Medicare paid for all four brands in 2025 (25.4 of 160.6)', CMS)]
