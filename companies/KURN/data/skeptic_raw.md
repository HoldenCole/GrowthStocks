# KURN: sceptical portfolio manager's review

25 December 2026. Fresh read of the memo, workbook, dossier and checks. Price CHF 18.77. Values are Swiss francs a share.

**Would I sign "Start buying"? No. I would sign Watch, with the results due on 3 March 2027 as the event.**

| | Folder | Mine |
|---|---|---|
| Case odds, bear / base / bull | 30 / 40 / 30 | 32 / 42 / 26 |
| Value per case | 3.02 / 15.49 / 34.24 | 3.7 / 14.0 / 30.1 |
| Weighted value | 17.37 | 14.9 |
| Start buying | 14.11 to 18.81 | **12.1 to 16.1** |
| Buy more | 11.99 to 14.11 | **about 10.3 to 12.1** |
| Word at 18.77 | Start buying | Watch (17% above the top) |

**What I changed.** Commissions reach 41.3% in 2031, not 40.5%. Own costs end 5% higher, so the base operating margin in 2031 is 16%, not 18%. The bear board cuts its own costs by 10%. The XOMA claim comes out. Then the odds. With my inputs and the folder's own 30/40/30 the top is 17.0, still Watch. With the folder's inputs and my odds the top is about 17.7, also Watch. These are judgments, not measurements.

**Rerun.** I copied the folder to scratch and ran `sensitivity.py --dry`. All 37 rows reproduce, the stricter test included (15.33; 12.23 to 16.31). No formula error found. Both the ranges and the count "14 of 26 Watch, 4 Avoid" are right.

## Objections, most serious first

**1. The word contradicts the advice, and rests on nothing measurable. JUDGMENT. Too high.**
The box says START BUYING. The same box says "I would wait for the results on 3 March 2027", and the stricter test says Watch. An owner with real money cannot follow both. The margin is 4 centimes. Two tenths of one point of odds, moved from bull to base, removes it. Moving from the 24 December to the 23 December currency rate shifts the top by 3 centimes. House rules allow Watch where a dated event could move the range. *Fix:* settle items 2 to 7 first, then publish whatever word results. If it is still inside by centimes, drop the "I would wait" or explain how both can hold.

**2. The odds rule turns on two companies that clear the line by less than half a point. ERROR of robustness. Too high.**
The bull group starts at 20.0% growth a year. SI-BONE has 20.26% and MiMedx 20.42% (OddsRule tab). Put the line at 20.5% and the count goes from 30 / 32 / 38 to 30 / 47 / 23. At about 30/45/25 the folder's own model gives 16.44, top 17.79: Watch. The list also treats companies unevenly:
- Orthovita has one later year and counts in full. SeaSpine and Bonesupport also have one later year and are left out.
- LifeCell (tissue repair) is missing. Sales were US$94.4m, 141.7m and 191.1m in 2005 to 2007, with a 23.5% operating margin in 2006 (its 10-K filings). It would help the bull.

The 10-point shift follows no rule, only a cap. The corrected count supports a shift of about that size, so I do not call 30/40/30 wrong. I call it soft by at least 5 points each way, or about CHF 1 on the top. *Fix:* show the count with the line at 19%, 20% and 21%, and treat one-year records alike.

**3. The margin record is misstated. ERROR. Too harsh in the text; the 18% itself is a little too kind.**
The memo says that of 14 records, up to five years on, only Globus earned an operating margin above 7%. The sources say otherwise:

| Company | Operating margin | Source |
|---|---|---|
| Kyphon, 2006 | 15.0% (61.2 on 407.8) | Its 30 January 2007 release. It is in the folder's own list |
| MiMedx, 2015 and 2017 | 13% and 14% | SEC data. Within its five years |
| Organogenesis, 2021 | 15% | SEC data. Within its five years |
| LifeCell, 2006 | 23.5% | 10-K. Not in the list |
| Bonesupport, 2025 | 19.7% (231.7 on 1,174.7) | Its fourth-quarter 2025 report. It is in the folder's peer table |

So a high margin at this size has been done several times. But Bonesupport paid 28.0% of sales in commissions and fees (329.5 on 1,174.7). Kuros pays 42.4%. That gap of 14 points is the real argument against 18%, and the memo does not have it. The company's own 2028 goal (20% adjusted) is about 14% after tariffs, share pay and wear, by my sum. *Fix:* correct the sentence, add the commission comparison, use about 16% in 2031. Effect of 5% more own cost alone: 16.51, top 17.88.

**4. Commissions fall further than the reasons given can carry. JUDGMENT. Too high.**
They rose from 39.9% to 42.4% in two years. Base has 40.5% in 2031. Foot and ankle going from 7% to 15% of sales at five points less saves about 0.4 points. Sales abroad through distributors save about 0.6. That gives about 41.3%. Effect: 16.34, top 17.78: Watch. The share of own costs in sales also stopped falling: 38.1% in the second half of 2025, 38.6% in the first half of 2026 (company chart, August slides p10). The memo shows only the good stretch since 2024.

**5. The March 2027 event cannot be scored as written, and 51% looks high. ERROR in the definition.**
"Good" needs a 2027 guide "with a middle of 20% growth or more". Kuros opens the year with a floor, not a range: "at least 60%" in March 2025 and "at least 35%" in March 2026 (both releases). There will probably be no middle. It then beat the floor (72%; now 36% to 40%). A company that expects my 20.7% would guide to "at least" something lower. Base 2026 sales are also only US$0.1m above the mark. I give 42%. On my inputs a good result gives about 16.5 to 21.9 and a weak one 8.9 to 11.8. *Fix:* define good as 2026 sales of US$198.6m or more and a floor of 17% or more, or say how a floor is read.

**6. Trial and recall risk. JUDGMENT. Right in structure, but say why.**
Base and bull contain no failed trial and no recall. I would not add the full losses (7.47 and 4.12) to them. The odds list already includes companies hurt by such events, and a Kuros that loses 31% of spine sales is a bear by definition. But then 30% has to pay for a stall, a recall, FDA action, a weak trial and the Medtronic loss together. That is why I use 32%. For size: a 15% chance of a failed trial inside base and bull takes the value to 16.25 (top 17.58). A 10% chance of a recall takes it to 16.96 (top 18.37). Either one alone ends the word. *Fix:* put these two rows in the memo.

**7. The FDA paragraph leaves out the two worst reports. PRESENTATION. Reader sees too little risk.**
The memo gives the count (20, eleven late; I confirm both). It leaves out what the dossier has:
- One report is a death about three weeks after surgery. The patient had influenza, and the company could not rule the graft in or out.
- One surgeon reported deep infection in 11 of 93 patients, and in trauma cases 12.7% with the graft against 6.2% without. The company says it sees no trend elsewhere.

These are reports, not findings of fault. *Fix:* add both in one sentence each.

**8. A trial was missed. ERROR of omission. Direction unknown.**
NCT06415123 compares MagnetOs Flex Matrix with cellular donor bone in 30 patients, randomised. Its registry entry gives May 2026 for the main data (an estimate, last updated August 2025). It is in the same registry search that the dossier cites. The memo says the next new trial data come in mid to late 2027 "at the earliest". Results could appear sooner. The memo should also say that the published trial was designed to show "not worse than". Its authors say superiority needs further confirmation.

**9. Insider trades are shown one-sided. ERROR of omission. Too kind.**
The memo closes with one executive buying 1,800 shares at CHF 17.00 in September. The folder's own file shows an executive selling 30,000 shares at CHF 18.40 on 6 October 2026 (CHF 552,000, stated reason: tax). *Fix:* give both, or neither.

**10. The board paragraph. ERROR of wording.**
The memo described an allegation about a former director in words the company did not use. *Fix:* use only the company's own statement, say that it called the matter personal and without effect on the company, and that no finding was reported. (Shortened before publication: name and detail left out.) The rest of the statements about people are sourced and neutral.

**11. The ceiling is tested in operations only. JUDGMENT. Base is demanding, bull very demanding.**
11% to 17% of operations sounds small. In money it is not. From the June slides, MagnetOs' US$141m was 6% of its target market, so that market is about US$2.35bn. All man-made grafts together took 24%, about US$560m. Base US spine sales in 2031 (307) equal more than half of today's whole man-made group. Bull in 2036 (558) equals all of it. Nobody but Infuse has done that. *Fix:* add this row. It supports lower bull odds, not lower base sales.

**12. The returns shown flatter. PRESENTATION. Too kind.**
The table shows a weighted return of 7% a year. That is the return on the averaged price. The average of the three returns is 1.7% (Valuation tab, row 32). House rules ask for both. The returns are also dollar returns at a fixed rate, which only the Inputs tab says.

**13. Medtronic's conflict is dated 2030 but exists now. JUDGMENT. Too high.**
Infuse gained FDA approval for the common lower-back fusion in February 2026 and extra Medicare pay in October. The same sales force sells both. Losing half that route from 2028 in base and bull gives 15.74, top 16.99. It belongs in the table beside the 2030 row. The Medicare sizing itself is fair: the 30.3% share is from 2008, but the exposure is small.

**14. The third-quarter cash rise is handled honestly.** At worst it costs 0.16. One thing is missing: "other receivables" rose from US$3.0m (2024) to 10.0m (2025) and 16.9m (June 2026), and include sales not yet invoiced (3.98m at the end of 2025, 0.94m a year earlier). That is worth a line beside thin cash.

## Too harsh: the owner should get these back

- **The bear board does nothing.** Sales are flat, yet its own costs rise from about US$69m in 2027 to 74m in 2031 and 81m in 2036. A 10% cut lifts the bear to 3.66 and the top to 18.89. The bear's buyer pays 1.2 times sales; stalled graft makers fetched 1.3 to 3.3.
- **The US$3.58m "owed to a former research partner" is not a plain debt.** XOMA bought a share of possible milestones. Kuros passes money on only "upon receiving these milestones" (2025 report, note 26). Taking it out adds 0.06, more than the margin that decides the word.
- **About 0.30m shares may be counted twice**: options and units used in the first half are in both the June share count and the December list. Worth up to 0.13.
- **Deal and sales multiples use June sales.** On the known US$186.8m to September, Kuros trades at about 4.8 times, not 5.2, and the best deal multiple gives about CHF 18.4, not 17.0.
- **Base sales are fair, not kind.** 279 for 2028 is 11% below the middle of the company's goal. A US$52m fourth quarter that is only late barely moves the value. I would leave sales alone.
- **Exit multiples** (10.5 and 14.8 times EBITDA) follow a stated rule and sit near peers. Fair.

Together these add about 0.3 to the top. They do not offset items 2 to 4.

## Numbers checked at their source

| Number | Folder | Source | |
|---|---|---|---|
| Price, 23 December | 18.77 | 18.77, price history page | ok |
| Sales, first half 2026 | 92.354 | 92,354 thousand, half-year report | ok |
| Nine-month sales; guidance | 141.8; 36% to 40% | same, 15 October release | ok |
| Quarters 2024 to Q2 2026 | as listed | August and June slides. Q2 2026 is printed as 49.0, so not only a subtraction | ok |
| Operating profit; adjusted EBITDA; tariffs | 5.177; 12.536; 3.262 | same | ok |
| Cash June; September | 9.733; 19.6 | same | ok |
| Leases | 10.067 | 8,027 + 2,040 | ok |
| Shares; options; units | 39.459m; 2,247,300 at 4.45; 540,199 | same | ok |
| US accounts | 246 to 692 | Bars fit. But the same slide says "164% growth in last 24 months" and these give 181% (perhaps another count) | note it |
| Surgeons 16%; patients over 150,000 | same | August slides | ok |
| Fusions 968,949; brand sales | same | June slides, p9 and p13 | ok |
| Trial 79% v 47%, 91 patients | same | Paper | ok, "not worse than" design left out |
| Extra Medicare pay 4,396.60; 3,380 | same | HFMA summary | ok |
| FDA reports 20, 11 late | same | FDA file, read one by one | ok, contents left out |
| Bonesupport | 13.7 times sales | Peer page; its own report for margin and commissions | margin not used in memo |
| Orthovita 2010 | 94.7 | 94,663, 10-K. Operating loss 2.0 | ok |
| Paragon 28 | about 1,200, 4.7 times | Release: about 1.2bn enterprise value | ok |
| Kyphon margin 2006 | "only Globus above 7%" | 15.0% | **wrong** |
| "Finance chief" on commissions | finance chief | The August transcript gives the words to the chief executive | **wrong name in Inputs and spot_check** |

## Not checked
iData's own report, the Infuse figures of 2011 to 2013, the 2006 share of Infuse in fusions, most of the odds list's sales, and the operating margins behind "ten lost money" beyond those named above.

## Would I sign it?
**No. Yes to Watch.** I would sign Start buying at 16 or below, or after a March result with 2026 sales inside guidance and a 2027 floor of about 17% or more. The strongest argument against me: Kuros beat its first guide in 2025 and has already raised the 2026 one, my changes are judgments, and a good March result could lift the price past my range in a day.
