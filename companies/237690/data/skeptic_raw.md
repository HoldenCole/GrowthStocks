# ST Pharm (237690): skeptic review

Written 26 December 2026. Price ₩81,800 (24 December 2026).

## Blind view

Written before I opened `model.py`, `memo.md`, `results.json`, `scorecard.json` or `review.md`. I read `data/research.md`, the `.csv` files in `data/processed`, `data/raw`, the guide, `fair_multiple.py`, `multiples.md` section 8 and the exchange rate file.

**Not fully blind.** The request told me three things about the model: it uses about ₩1,335 a dollar, its bear ends at 44% of today's price, and it gives the bull 25% while its past-company list gives 55%. I also saw that list in `odds_rule.csv`.

| | Bear | Base | Bull |
|---|---|---|---|
| Odds | 30% | 42% | 28% |
| 2031 sales, ₩B | 480 | 740 | 1,080 |
| Growth a year from the last 12 months (₩402B) | about 3.5% | about 12% | about 21% |
| 2031 growth, then 2032 growth | 5%, 5% | 11%, 10% | 17%, 15% |
| 2031 gross margin | 35% | 40% | 43% |
| 2031 operating margin | 12% | 20% | 26% |
| Sale multiple (formula, industry ratio 1.17; bear at 0.8 times) | 2.3 | 4.0 | 5.3 |
| Net cash in 2031, ₩B | 60 | 130 | 250 |
| Shares, millions | 25.4 | 24.3 | 23.5 |
| 2031 price | ₩45,400 | ₩127,600 | ₩254,200 |
| Value today at 10.5% a year | ₩27,600 | ₩77,400 | ₩154,300 |

- **Weighted value: about ₩84,000** (₩85,900 at 10%, ₩82,100 at 11%).
- **Start-buying range:** about ₩64,000 to ₩98,600. The top is set by the 7% a year test.
- **Word: Start buying**, about 60% sure. The price is just under my weighted value, not far below it.
- My first bear had sales of ₩440B and a 10% margin and ended at 46% of today's price. I raised it to ₩480B and 12% (56%) after I set it beside the past record. Both runs came before I opened the model.
- What worries me most: Tryngolza orders far above that drug's sales, no new Rytelo orders, Novartis making its own ingredient, and new shares for a second site.
- What I like most: a $325M order book, net cash, and research fully expensed.

## After opening the model

**The model:** ₩65,447, start buying at ₩57,523 to ₩81,294, Watch by 0.6%. All reruns below were done in a scratch copy. My rerun of the untouched model gives ₩65,439 and the same word.

**Why my blind value was higher (₩84,000).** I used only the 2031 sale. The model gives half its weight to cash flows, which are worth ₩54,818. On the 2031 sale alone the model itself gives ₩76,506. I also did not adjust for the stronger won, and I had higher base sales (₩740B against ₩617B). The model's line-by-line build is better evidence than my top-down guess, so I moved down.

### Objections, most serious first

**1. The kidney drug is too big, and a published size exists. ERROR of fact in the memo, JUDGMENT on the new size. Value too high.**
- The memo says "I found no source for its size". There is one. Roche's head of investor relations said most analyst models hold about 400 million (euros in one report, francs in another; about $457M) of sales by 2030. Roche sees a peak of 1 to 2 billion. These come from Fierce Biotech's reports on the 2026 trial result. I read them only as search extracts on 26 December 2026, because the site refused my request: [first](https://fiercebiotech.com/biotech/roches-phase-3-win-tees-fight-novartis-blockbuster-kidney-disease-market), [second](https://www.fiercebiotech.com/biotech/roches-igan-kidney-disease-drug-sefaxersen-snags-ph3-win). Check them at source before use.
- The base has ST Pharm selling $62M of ingredient in 2031. That is roughly 10% of the drug's likely sales then. Leqvio, by the model's own split, gives ST Pharm $40M on about $2.0B a year, or 2%.
- The dose is small: 70 mg in weeks 1, 3 and 5, then every four weeks ([trial poster, Ionis site](https://ionis.com/sites/default/files/2026-06/Barratt%20J%20et%20al%20-%20IMAGINATION%20-%20A%20Global%20Phase%203%20Trial%20of%20RO7434656%20an%20Antisense%20Oligonucleotide%20Inhibitor%20of%20Complement%20Factor%20B%20in%20IgA%20Nephropathy_0.pdf)). That is about 0.9 grams a patient each year.
- **Supplier odds are missing.** The heart drugs carry one chance in five that ST Pharm is the supplier. The kidney drug carries 100%, though the memo says nobody confirms it. The link is good but not proved: ST Pharm's December 2025 deck, page 13, lists a kidney drug in phase 3, and a European firm paid for its own lines. I use 85%.

| Kidney drug | Value | Start buying | Word |
|---|---|---|---|
| Supplier odds 90% | ₩63,428 | ₩55,678 to ₩78,927 | Watch |
| Supplier odds 80% | ₩62,013 | ₩54,434 to ₩77,171 | Watch |
| Size cut to 0.6 times | ₩58,626 | ₩51,386 to ₩73,107 | Watch |
| **0.6 times and 85% (mine)** | **₩57,447** | **₩50,358 to ₩71,625** | **Watch** |
| 0.4 times and 80% | ₩54,249 | ₩47,476 to ₩67,794 | Watch |

**2. The bull odds of 25% are lower than the evidence supports. JUDGMENT. Value too low.**
- The list gives 6 of 11 (55%) and 9 of 17 (53%). I would not use that. Halozyme lives on royalties and Albany Molecular bought another firm. The list also asks only for 16% growth, while the modeler's bull grows 18.6%.
- Without those two firms, 2 of 9 and 5 of 15 grew 18.6% or more: 22% and 33%. With them, 4 of 11 and 7 of 17: 36% and 41%.
- For the bear, adding ST Pharm's own past gives 3 of 12 and 4 of 18: 25% and 22%.
- **I would defend 25 / 45 / 30.** The list is short, so this is a middle reading, not a measurement.
- "Hundreds of buyers" at the list firms is a belief. The memo says so. It should not carry half of the cut.
- **Partly counted twice.** The log cuts the bull because pelacarsen failed, Rytelo lost a use and Tryngolza cut its forecast. All three are already in the base sales lines. The published trial odds themselves are counted once. That part is right.

| Odds | Value | Start buying | Word |
|---|---|---|---|
| 25 / 45 / 30 | ₩70,839 | ₩62,282 to ₩87,953 | Start buying |
| 30 / 40 / 30 | ₩68,516 | ₩60,245 to ₩85,058 | Start buying |
| 25 / 50 / 25 | ₩67,762 | ₩59,554 to ₩84,177 | Start buying |
| List, 18 / 27 / 55 | ₩89,077 | ₩78,419 to ₩110,393 | Start buying |

**3. The bear is a little too deep. JUDGMENT. Value too low.**
- It ends at 44% of today's price. The record says 64% to 72%. The modeler wrote 45% to 60% before the run, so it missed their own range.
- The guide allows a lower bear for a sourced fact written down first. The 2018 fall in sales from ₩203B to ₩98B is one, so a bear below the record is allowed.
- But 2018 is used twice: to raise the odds from 18% to 30%, and to deepen the fall.
- The guide says to look at bear sales first. They are 0.89 times today's in 2031. The record's worst third had 1.4 times.
- It is not too kind either way: profit almost vanishes in 2028 and the case is worth ₩17,515.

| Bear gene-drug volume from 2028 | 2031 price against today | Value | Start buying to | Word |
|---|---|---|---|---|
| 1.1 times | 52% | ₩66,670 | ₩82,726 | Start buying |
| 1.2 times | 60% | ₩67,958 | ₩84,235 | Start buying |
| 1.3 times | 69% | ₩69,300 | ₩85,807 | Start buying |

**4. The bull's share count rests on a reason that no longer holds. ERROR of logic. Value too low, small.**
- The log gives 1.2 times "for the later plant". The first run then showed that no case needs money, and the plant moved to 2034 to 2036. The 1.2 stayed. The bull now sells ₩648B of shares in 2030 and 2031 and holds ₩1,045B of cash.
- The guide accepts the company's own record, 1.11 times, which the base already uses. **At 1.11: ₩65,846, start range to ₩82,292, Start buying.** This alone flips the word.

**5. Small omissions that all point one way. ERROR (the bond) and JUDGMENT (tax). Value too low, small.**
- The bear repays the bond and still counts its 270,568 shares: about ₩60. The modeler states this.
- Tax assets of ₩14.8B are left out. In full: ₩66,005, range to ₩81,848, Start buying. At half, which I prefer: ₩65,722, range to ₩81,565, Watch.
- Long-run margins are rounded down. Unrounded: ₩65,597, range to ₩81,441, Watch.
- So a tax line worth under ₩600 a share decides the word. The word is a tie and should be read as one.

**6. "Two things would have made it Start buying" is wrong. ERROR in the memo.**
- The modeler's own what-if file shows many more single changes that do it: prepayments that stay (₩67,667, range to ₩83,510), no share sales in base and bull (₩66,760, to ₩84,567), the bull's share count at 1.11 (₩65,846, to ₩82,292), the bear at 0.66 (₩67,098, to ₩83,720), prices that hold, lower costs, or more new drugs.
- The first three are missing from the flip table. The memo gives two of their values without saying that they change the word. The guide wants every flip in that table.

**7. The event file leans on the kidney drug. JUDGMENT.**
- A good fourth quarter is said to give Start buying, with a range to ₩88,532. With my kidney drug the same odds give ₩62,654 and a range to ₩78,077: still Watch. A poor quarter gives a range to ₩65,173: Avoid.
- The 50% chance is fair. The base sits on both marks (₩128B of sales, a $290M order book), and the case odds after each result average back to 30 / 45 / 25.

**8. The cash table hides one line. PRESENTATION.** The memo's "What is left" is +₩39.7B. The workbook's CashBridge tab ends at −₩7.8B. The memo adds back ₩47.5B of stock that was built up. That is real cash spent. Show both.

**9. "About 3 near approval" may be counted twice. JUDGMENT. Value too high, small, not sized.** That company count dates from March 2026 and covers approvals within three years. Pelacarsen, since failed, and the kidney drug are probably two of them. The "other new drugs" line still cites all three.

### Tested and found right

- **Exchange rate.** The European Central Bank gives 1,427.52 won and 1.0695 dollars a euro on 24 December 2026, or 1,334.76 won a dollar. The fourth-quarter average to that day is 1,336 ([bank file](https://www.ecb.europa.eu/stats/eurofxref/eurofxref-hist-90d.xml)). The guide names this source, and the other Korean company here with a stated rate (368770) uses 1,335. The 1,381 in the research is the rate at which September orders were booked, not today's. No change. At 1,381: ₩72,182, Start buying. At 1,300: ₩59,698, Watch.
- **Sale multiple.** It follows `fair_multiple.py` with each case's own growth and margins: 1.96, 3.83 and 5.10. The industry ratio of 1.17 is right for the six peers with data. Porton is left out for missing growth, and the list was fixed first. Without the ratio: ₩63,685, Watch.
- **Big idea.** The word must not rest on it, so Watch is the right word under the guide. The memo shows both results and says the 3% was cut to zero after a run. That is honest. Another company here (DUG) was handled the same way. Leaving 3% on show beside the word would do as well.
- **Leqvio.** The link is strong. The December 2025 deck, page 13, lists a high-cholesterol drug on sale with a heart-risk extension. Press reports say the March 2026 European order is for a drug already on sale, so it is not the kidney drug ([CEO Score Daily, 16 March 2026](https://ceoscoredaily.com/page/view/2026031617385970655), search extract).
- **Tryngolza.** I opened the January 2026 contract. It says $56.34M, a US biotech, severe high triglycerides, no advance payment ([filing](https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20260123900243)). The 2028 dip is fair.
- **Prepayments.** Running them down to 10% of sales fits year-ends of 7% and 10%. At 13%: ₩66,165, range to ₩82,008, Start buying.
- **Phase 2.** ₩120B is a reasoned guess. At ₩200B: ₩63,413, Watch. **Tax.** 22% is fair. At 24%: ₩64,462, Watch.
- **Convertible bond.** Counted once in base and bull.
- **Statements.** Nine-month sales (₩273.023B), operating profit (₩45.529B), cash (₩78.421B), other current liabilities (₩88.633B) and operating cash (₩115.359B) match the saved text of the Q3 2026 report. All three balance sheets balance in the years I read.
- **Stricter test.** It reruns to ₩60,119, range ₩52,546 to ₩75,264, Watch by 9%. It keeps the same kidney drug and the same odds, so it has the same faults.

**Not checked at source.** The Korean filing site dropped my requests for the March and September 2026 contracts, and I did not reopen the Q3 report there.

### All my changes together

| Step (each added to the one before) | Value | Start buying | Word |
|---|---|---|---|
| Kidney drug 0.6 times, supplier odds 85% | ₩57,447 | ₩50,358 to ₩71,625 | Watch |
| Bull shares 1.11 times, half of the tax assets | ₩58,075 | ₩50,716 to ₩72,794 | Watch |
| Odds 25 / 45 / 30 | ₩62,937 | ₩54,953 to ₩78,906 | Watch |
| **Bear volume 1.15 times from 2028 (2031 price at 50%)** | **₩64,399** | **₩56,295 to ₩80,608** | **Watch** |

- By case: ₩21,018, ₩56,494 and ₩112,408.
- With the modeler's kidney drug and my other changes: ₩73,209, range to ₩91,316, Start buying.
- With no kidney drug and my other changes: ₩55,153, range to ₩69,444, Watch.
- **So the kidney drug decides the word.** It deserves more work than any other line.

### Errors to fix and judgments

**Fix:** the "no source" line on the kidney drug (1), the bull's share reason (4), the bond's shares in the bear (5), "two things" and the flip table (6), the cash table (8).

**Judgment:** kidney size and supplier odds (1), case odds (2), bear depth (3), tax assets (5), event wording (7), the near-approval count (9).

**Strongest argument against my word:** I cut the one line I could check and left the others. The base grows 9% a year, while the middle firm on the list grew 16%, and the base sits 11% below the 2027 forecasts.

**My weighted value: ₩64,400. My word: Watch, by 1.5%. I am about 55% sure.** I put Start buying at about 35% and something lower at about 10%.

**Would I sign it: yes, if** the kidney drug is resized from a source and given supplier odds, the odds and bear are reset together with it, and the memo calls the word a tie. Changing only the items that raise the value, or only the one that lowers it, would be wrong.
