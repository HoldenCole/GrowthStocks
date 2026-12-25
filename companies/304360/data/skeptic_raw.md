# 304360 S.Biomedics: objections of the skeptical portfolio manager (24 December 2026)

Read: filled memo, model.xlsx (values, BuyZone, Checks), inputs.py, independent_check.py, model.py reasons, research.md, facts.csv. My reruns use a scratch copy of `independent_check.py`. Unchanged it gives 274 / 1,517 / 13,979, weighted ₩3,263, as in the workbook.

Originals I opened: 7th convertible filing (DART 20260414002171), preferred filing (20260414002160), DS Investment & Securities report (30 April 2026), BIO success-rate report, DBS study PMC10593574. From the Japan price list (MHLW) I confirmed only the ¥55,306,737 price; the rest of its text did not extract, so I did not re-check the 133 patients. The November reset notice did not open in full. Cash of the listed company ties to the saved Q3 statement text (5,845.0 + 34,755.3).

**Price.** I was told the price file holds the 24 December close of ₩20,350. It does not: the newest row of `shared/data/raw/px_304360.json` is 23 December, ₩20,100, and `market.close` returns that. Only `screen/ideas/304360.md` has ₩20,350. At ₩20,350: weighted ₩3,272, start range top ₩4,686, after a BlueRock win ₩13,800 to ₩19,239. The gap to the price is then 5.8% of the range top, not "about 4%".

## Objections, most serious first

**1. ERROR, too low. "If approval were certain, ₩9,325" is wrongly weighted, and it carries the memo's bold headline.**
The row averages 906 / 4,337 / 39,671 with the plain case weights. Two project rules forbid that. MODELER_BRIEF: average the wins by each case's own odds before showing them beside one overall chance. MODEL_GUIDE: a certain-approval test must drop the case in which the drug is stopped. In bear nobody pays and the trial stops (`p_mkt` = 0), so its ₩906 is not an approval at all.
| Weighting (price ₩20,100) | Value | Top of range |
|---|---|---|
| As printed | 9,325 | 17,590 |
| Bear dropped, 70/30 | 14,937 | 23,638 |
| By each case's four-step odds | 17,976 | 26,940 |
| By the odds that also count the money | 28,011 | 37,794 |

Every correct version puts today's price inside the range, not at "Watch". The headline "Even a sure approval would not make today's price fair" cannot stand. The row "trial starts and BlueRock wins, for certain" has the same fault: ₩6,942 should be ₩10,898. The weighted value of ₩3,263 is not affected.
Fix: weight by own odds, state which odds, rewrite the headline, the flip table, VERDICT and scorecard.

**2. ERROR, too high. The buyer ignores what the drug is worth.**
`bp` is a fixed US$236M / 405M / 950M. I worked out what the drug is worth to a buyer in early 2029 on each case's own patients, prices, margins and remaining trial cost, with no fixed launch cost: about -US$76M, -US$9M and +US$554M. So bear and base buyers pay hundreds of millions for something the same case says is worth less than nothing. The buyer supplies 68% of bear's win value (92 of 136), 64% of base's (629 of 978) and 43% of bull's.
The tell: doubling the patients moves bear by ₩0 and base by ₩34.
Effect, buyer pays worth (0 / 0 / US$554M): weighted 3,272 to 2,419; after-win range 11,150 to 15,069.
Fix: tie `bp` to the case's own value. If real buyers would pay US$405M, then the patient counts in bear and base are too low. Settle one of the two.

**3. ERROR, too low. Odds used twice: the memo shows 12.1%, the value uses 7.2%.**
The chain itself passes the test. With the memo's own base rates, 75% x 46% x 42.4% x 86.7% = 12.7%, against 12.3% published. But after that the model stops the drug again when nobody pays (all of bear, 55% of base). `p_mkt` is 0% / 5.7% / 26.9%, weighted 7.2%. The BIO rate already counts programmes suspended by the sponsor, and the report names commercial viability as a reason. MODEL_GUIDE also says the memo must show the odds the value uses.
Effect: raising `p_br` until the money-counted chance is 12.3% gives ₩5,027 (top 7,334). With objection 2 also fixed, ₩3,578 (top 5,734). Still Avoid.
Fix: calibrate `p_mkt`, not `p_all`, to the published rate, or argue for 7.2% openly.

**4. JUDGMENT. The dated-event clause: Avoid is right as written, but it hangs on a hair.**
The rule says Watch also covers "a dated event that could move the range up to the price". It does not say whose event. BlueRock's result counts only because it enters this model (`p_br`) and moves this range, which it does: top ₩4,686 to ₩19,239. It must reach the price, and it stops ₩1,111 short of ₩20,350. The 25% margin belongs to the other half of the rule and cannot be added. So: no Watch, as the memo says.
But small, defensible changes cross the line in both directions:
| Change | Top after a win |
|---|---|
| Buyer pays what the drug is worth | 15,069 |
| No buyer at all (at ₩20,100) | 13,499 |
| Case weights 30/50/20 (at ₩20,100) | 20,041 |
| TED-A9's own trial odds x1.3 | 22,776 |
| Bull growth and selling cost as I rebuild them from the first draft | about 26,250 |
| Twice the patients (at ₩20,100) | 28,625 |

Fix: rerun after objections 1 to 3, apply the clause as written to whatever comes out, print this table. Do not describe it as "about 4%".

**5. ERROR in disclosure, direction unclear. Why the value fell from ₩4,721.**
The memo names the changes but no sizes, and says "the verdict did not change". The first inputs were not saved. Putting back a bull with about 5,400 patients and a margin near 46% (`g37` 30%, `sell` 12%) returns the weighted value to ₩4,469, so these two bull inputs explain most of the ₩1,458 fall. Growth alone is about ₩700. They also take the after-win top to about ₩26,250, above the price. So the change does decide between Watch and Avoid under the dated-event clause. The reason given for the cut also rests on a stale number (objection 6).
Fix: give the size of each change and say it decides the clause.

**6. ERROR, slightly too low. The yardstick for patients is about ten years old.**
"About 3,700" US stimulator operations for Parkinson's is 5,547 a year, the average of the last five years to 2017, times 67%. DS, which the memo cites, gives about 7,600 for 2019. At the same 67% that is about 5,100. Then base's 1,248 US patients are 24% of it, not 34%, and bull's 4,679 are 92%, not 126%. The claims "bull assumes more people than have stimulators today" and "more than all US stimulator surgery" fail or nearly fail.
On the counts: 155 / 488 / 2,786 compare with 6,993 in DS (2043) and about 5,800 in the listing plan. DS itself thinks about 2,900 a year is realistic early on (US 2,000, Japan 600, Korea 300), slightly more than this bull's peak in 2046. I found no public patient or sales forecast for BlueRock. Reuters says Bayer gives none and there is no consensus. The memo should say so.
Japan's 133 is for a conditional product tested in seven people. It is a fair low anchor, not a centre. Twice the patients: ₩4,874.

**7. JUDGMENT, too high. Base breaks "one share price path".**
Base sells shares from ₩17,298 in 2027 (at ₩20,350). BlueRock then wins, and the shares are worth ₩4,575. Good news costs holders 74%. Bear goes from ₩10,175 to ₩1,145 on a win. Only bull rises (₩29,508 to ₩35,438). The rule lets "the next sale, months away" follow the market, and the memo says it does, but base raises ₩81B, about a third of the market value, in the year the trial is cleared. At each case's own value: ₩1,897, after-win top 13,497.
Fix: keep the exception if you must, but show both prices side by side and the 42% of value that rests on it.

**8. ERROR of omission. No sourced case of what a leader's win does to a follower.**
This is the memo's central event, and it uses only its own guess (back to ₩42,600). Cases I found:
- Vertex bought Semma for US$950M in 2019. Its cell product worked in the first patient in October 2021. Nine months later the follower, ViaCyte, sold for US$320M, a third of the leader's price.
- When lecanemab won in September 2022, Prothena rose 64% and Acumen 61% in a day. I found no takeover of either. Prothena later fell heavily.

So: a sharp jump, a low chance of a buyer, and a follower's price well below the leader's. Bull uses the leader's price (Semma). At US$320M bull is ₩9,562 and the weighted value ₩2,471. A 60% jump would put the shares near ₩32,600, far above the after-win range. That supports Avoid.

**9. ERROR of wording. Buyer base rate has no losers, and "none since 2022" is too broad.**
AstraZeneca paid US$425M up front for EsoBiotec, an early clinical cell therapy company, in 2025. AbbVie agreed up to US$2.1B for Capstan (Phase 1) in June 2025. Both make immune cells inside the body, a different field, so say "in replacement cells". The 5% / 10% / 20% has no count of cell companies that found no buyer. No buyer ever: ₩2,062.

**10. ERROR, small. "Eight trials have compared brain surgery for Parkinson's with fake surgery. One won."**
Focused ultrasound beat a sham procedure in 94 patients (69% against 32%) and the FDA approved it. The claim is true only for cells, genes and proteins put into the brain. No change to value if reworded.

**11. PRESENTATION. "Look again when a partner agrees to pay" cannot change the signal.**
A certain partner after a BlueRock win adds ₩83 (₩3,346). Somebody paying the whole trial for nothing gives a top of ₩5,969. Both are Avoid in the memo's own table. In bear and bull the partner odds and terms change nothing at all: bear's royalty leaves 0.5% after what is owed, and bull always prefers to go alone. Fix the trigger, and say the partner inputs matter only in base.

**12. JUDGMENT, slightly too low. The same facts are used for the odds and again for the case weights.**
Inside the chain the 12 patients with no control are weighed once, because the product is pinned to the industry rate. But seven of eight failures, the slipped filing and the missing partner set `p_br`, `p_go` and `q_pt`, and then justify bear's 40% as well. At 30/50/20: ₩3,636.

**13. JUDGMENT. How much leans on BlueRock.**
About 86% of the weighted value comes from the branch where BlueRock wins. TED-A9's chance after a miss is exactly zero. That is harsh but fair for a company that cannot pay. If BlueRock's chance is 25% in every case the value is ₩2,090; at 50%, ₩3,418. Say so in the memo.

**14. ERROR, immaterial. Convertible and preferred terms are incomplete.**
What is right: 28,266, floor 19,790, reset both ways every seven months up to 28,266, cash back from 22 April 2028 and every three months after. What is missing: a share sale below market lowers both prices by formula, so the 19,790 floor is not final. In base (20% discount) both fall about 6%: the convertible to about 26,460, the preferred floor to about 18,520, or 0.06M more shares. The company can also call 30% of the convertible from April 2027 to April 2028.

**15. PRESENTATION. The sell trigger sits ₩38 under the bear case.**
"Issue price below ₩7,500" against bear's 7,538 at ₩20,100. It would stay silent through the whole bear case. Set it from the base case.

**What holds up.** Trial cost (two brokers, ₩150B over four years), price per treatment (Japan's US$341,000 in base moves the value by ₩3), partner royalties, listed-company cash, repayment of the bond in bear and base, and share counts within each case.

## Would I sign it: yes, if ...

Yes to Avoid at ₩20,350. Every correction I tried leaves today's top of range between about ₩3,100 and ₩7,700. No to this memo as it stands. I would sign once objections 1, 2 and 3 are fixed together, the headline on certain approval is withdrawn, and the after-win range is rerun and judged by the clause as written, whichever way it falls.

**Strongest argument against Avoid:** the signal depends on a bull case that was cut late, on a yardstick from 2017, and that cut alone moves the after-win range from above the price to below it.

## Sources opened for this review
- https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20260414002171 and rcpNo=20260414002160
- https://stock.pstatic.net/stock-research/company/66/20260430_company_426292000.pdf (stimulator count and early capacity, pages 15 and 16)
- https://www.cphi-online.com/46/resourcefile/11/36/30/2021%20Clinical%20Development%20Success%20Rates%202011-2020%20v17.pdf
- https://pmc.ncbi.nlm.nih.gov/articles/PMC10593574/
- https://www.unc.edu/posts/2023/03/02/new-focused-ultrasound-effective-for-treating-parkinsons-movement-disorders/
- https://finance.yahoo.com/news/biogen-eisai-stocks-soar-alzheimers-091354450.html
- https://www.biopharmadive.com/news/vertex-viacyte-acquisition-diabetes-cell-therapy/626941/
- Read only as search extracts: Vertex day-90 release of 18 October 2021; AstraZeneca on EsoBiotec; AbbVie on Capstan; Prothena's later fall; Reuters on Bayer's lack of a sales forecast
