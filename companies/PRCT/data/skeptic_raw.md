# PRCT: sceptical review, 25 December 2026

**Would I sign it? Yes to the word (Avoid at $31.00). No to the range.** $10.40 to $13.90 is too low. Mine is about **$14.30 to $19.00**. The price is still 63% above my top, so the word stands. Watch would start near $23.80.

| | Bear | Base | Bull | Weighted | Start buying | Buy more |
|---|---|---|---|---|---|---|
| Folder | $2.71 | $8.98 | $31 | $11.84 | $10.40 to $13.90 | $8.10 to $10.40 |
| Folder odds | 35% | 42% | 23% | | | |
| **Mine** | **$5.40** | **$12.10** | **$35.60** | **$16.10** | **$14.30 to $19.00** | **$11.00 to $14.30** |
| **My odds** | **32%** | **42%** | **26%** | | | |

**Rerun.** I reran `sensitivity.py --dry` in a scratch copy. It gives 2.71 / 8.98 / 30.97, weighted 11.84, range 10.4 to 13.9, the same as published. All 40 what-if rows match. Checks tab: all true.

**How I got mine.** Same operations in all three cases. Changes: the peer line alone sets the 2031 and 2036 multiples (1.1x, 2.2x, 4.1x); new staff awards capped at 4% of shares a year; base handpiece price up 2% a year. That gives $3.74 / $12.08 / $35.64, from the model's own formulas. The bear is then half that and half the folder's own early-sale value of $7.14. The last step is by hand, so the range edges are good to about $0.30. Effects below are each on their own, on the weighted value, and do not add up exactly.

## Objections, most serious first

1. **JUDGMENT, too harsh, +$2.10. The 2031 price is half cash flow again.** ExitCheck averages the peer line with the case's own later cash flows. Cash flow already has 40% of the weight. Through this rule, and through the buyer who pays the case's own price, it really carries about 70%. The memo says 40%. Peer line alone: base 2.0x, bull 4.1x, bear 1.1x, weighted $13.92. The line is not too kind: peers sit on average 9% above it. Its miss is wide (60%) but goes both ways. Fix: use the line, or say that the true cash flow weight is about 70%.

2. **JUDGMENT, too harsh, +$0.90 to +$1.40. The loss rule sorts companies by profit, not by what holders got.** It moves Axonics (paid about 9 times sales), Inari (about 8) and Penumbra (now 8.0 times, margin then -1%) down from bull to base, which is worth 1.55 times sales. It moves Glaukos (now 23.6 times), NovoCure and Volcano (bought at about $1.2B, 3 times sales) into the bear, which is worth 0.73 times. If only a loss worse than 5% of sales counts, the odds are 33 / 38 / 29. The two companies on the line matter less than this rule. Ignoring losses (38% bull) goes too far: use per robot is falling and this company missed its first guides. I use 32 / 42 / 26.
   - The list also holds glasses shops, virus tests, beauty treatments, foam parts and X-ray machines. Without them the folder's own rule gives 27 / 46 / 27.

3. **ERROR against its own rule, too harsh, +$0.90 (+$1.55 at the folder's own figure). The bear board does not take the best route open to it.** The Deals tab shows a sale at one times sales at the end of 2027 is worth $7.14 today. The case still uses $2.71. MODELER_BRIEF asks for the best route. What failing or stalled makers fetch, checked today:

   | | Times sales | | Times sales |
   |---|---|---|---|
   | Outset Medical | 0.17 | Inspire | 1.44 |
   | Accuray (robot) | 0.29 | TCMD | 1.69 |
   | InMode | 0.52 | Treace | 1.94 |
   | Teleflex urology and acute care, $530M | about 0.53 (my sum) | Stereotaxis (robot) | 2.76 |
   | Nevro, $252M | 0.6 | Volcano, sold 2014 | 3.0 |
   | Tandem | 1.38 | Cardiovascular Systems, sold 2023, sales down 9% | 3.8 (share value) |
   | AngioDynamics | 1.44 | | |

   The middle is 1.4. Accuray and Outset are low because gross margins are 28% and 42%. Procept's bear keeps 68%. One times sales is a fair, not generous, floor. It is no certainty either, so I give it half.

4. **ERROR, too harsh, +$0.50. Shares grow faster than the plan allows, or any peer did.** Base goes from 60.6M to 79.3M in five years, 5.5% a year. Bear grows 7.2% a year. In 2029 the bear hands out about 5.7M new shares, 8% of the count. The plan adds 5% a year and the staff purchase plan 1% (2.816M and 0.563M shares in January 2026). Real pace when prices fell: Nevro 3.5% a year with stock pay at 8% to 14% of sales; iRhythm, AtriCure and Inspire about 1.5% to 2%. Procept itself: 2.9% in 2025. A cap at 4% gives base $9.81 and bear $3.21. Not a double count: awards are a cost in the cash flow and shares in the 2031 price, never both in one method.

5. **ERROR, small, too harsh and too kind at once. Medicare 2027.** A search extract of a urology society's summary gives a final rate of **$10,688** for this price group, up 10.5%. I did not open that site or the rate files, so check it before use. It turns the hospital's loss of $670 a case into about nothing. But HospitalMaths lifts the laser group by only 2.3%. The same extracts show **$6,292 proposed** for it, up 15%. The extra left after the handpiece is then about $750, not the $1,543 in the memo's last column. Net: a little more room for price. At 2% a year instead of 1.5% base is $10.11, weighted +$0.50.

6. **PRESENTATION, a missing fact that supports the folder. The age groups were disclosed.** The investor day (slide 88 and talk) says about 500 robots from before 2025 did 36,000 operations in 2025. That is 5.9 a month. Robots added in 2025 did about 7,000, near 5.5. The plan for 2026 was 38,000 + 14,000 + 8,000 = 60,000. The company now expects 54,000. If the newer groups did their usual 5.5, the oldest fell to about 5.5, down 7% (my estimate). So robots do not get busier with age. The dossier says no figure by age exists. It should show this.
   - Mako's use fell from 7.2 to 6.6 a month in its last full year. Intuitive's rose only from about 159 to 175 a year per robot between 2010 and 2014, with many kinds of operation. **Flat at 5.5 is fair.**

7. **JUDGMENT, slightly too kind, -$0.40. Base starts above today.** Q3 was 5.34. Base needs 5.5 for ten years. At 5.35 base is $8.12.

8. **JUDGMENT, too harsh, up to +$0.50. The deal list lacks the closest cases.** Mako is "not checked", though the folder holds its sales. Stryker paid $1.65B on $103M of sales, 16 times, after use per robot had fallen 8%, with a premium of about 85%. The folder uses 33%. Cardiovascular Systems is missing. If a bull buyer paid 6 times sales the bull would be $33.

9. **PRESENTATION. The kindest mix is understated.** The memo's mix of three kind changes stops at $21, top $24. With objections 1, 4 and 5 fixed as well it is $24.50, top $28.90, and the signal is Watch. No honest mix reaches Start buying. Say so.

## Tested and found fair

- **Operating loss in 2030 against the brokers' $49M.** The gap is sales, not cost. At the brokers' sales the model earns $67M, more than they expect. At $500M to $750M of sales, selling cost was 58% to 72% at AtriCure, Inspire and iRhythm, and 40% to 52% at Globus, Abiomed, Insulet, Penumbra and Dexcom. Base has 56%. The middle margin at this size is about zero.
- **Unearned share units at each case's own price: right on merit.** 4.04M units are 4.04M shares at any price. The logic is not used for new awards: see 4.
- **Base growth.** 10% a year is the middle of the list. New hospitals shrinking 15% a year is harsh against management's plan for 2027, but 42 robots in Q3 against 58 supports it.
- **Bull.** A real bull. Use of 6.7 to 7.0 is above any quarter on record (6.4), and sales of $994M need four in ten operations.
- **Cancer.** Odds of 40% and the values look fair. TULSA figures (60% against 32%, 211 men) match the source.
- **Big idea left out: agreed.** Five points taken from the bull add about $1.20. No word depends on it.
- **Rivals.** Laser removal +13% and Aquablation +58% in 2024 match Medicare's own data. If rivals hit use and price in the base too, the folder shows $9.40.

## Numbers checked at source

From the 10-Q (page read through the web tool) and the SEC data feed: Q3 sales 98.291; nine months 275.922; Q3 cost of sales 33.143; selling 72.513; research 20.011; operating loss 27.376; receivables 105.030; stock pay 42.686; shares 57.536121M; cash 218.369 plus 3.038; loan 52.0, due 1 October 2028; options 3.934M at 18.55 and 2.912M at 13.97; units 4.736M at 31.10; awards 3.709M at 24.38; unbooked cost 125.6; tariff refund 3.2. **All match.** One small gap: performance units have a further 4.0 unbooked, so the earned part is 0.90M units, not 1.03M (under $0.05 a share).

From other sources: robots 718 and 912 (10-K); price $3,570 and $495,000, 62 shipped with 20 swaps, about 54,000 operations, 35% more at HYDROS sites, about 20% growth in 2027 (Q3 call, third-party text); cost per case $10,342 over 7,557 cases (2026 rule); $10,797 proposed (2027 rule); 8,772 Medicare patients in 2024 (data.cms.gov); Teleflex urology $71.8M in Q3 2025; average target $25.42; Procept, Inspire, SI-BONE and InMode multiples. **All match.**

**Not confirmed:** broker sales for 2030 (paid page; only 2026 at $394.8M seen), and the plan's 5% and 1% wording (I saw the share numbers, which fit).

## Sources

- 10-Q: https://www.sec.gov/Archives/edgar/data/1588978/000158897826000039/prct-20260930.htm ; 10-K: https://www.sec.gov/Archives/edgar/data/1588978/000158897826000009/prct-20251231.htm ; investor day: https://www.sec.gov/Archives/edgar/data/1588978/000158897826000007/investordaypresentationf.htm
- Investor day talk, Q3 call: https://stockanalysis.com/stocks/prct/transcripts/547559-investor-day-2026/ , https://stockanalysis.com/stocks/prct/transcripts/723929-q3-2026/
- Medicare rules: https://www.govinfo.gov/content/pkg/FR-2026-11-06/html/2026-22739.htm , https://www.govinfo.gov/content/pkg/FR-2025-11-25/html/2025-20907.htm
- Teleflex: https://finviz.com/news/220554/teleflex-reports-third-quarter-financial-results-and-full-year-2025-outlook (OEM 223.0 in nine months), https://businesswire.com/news/home/20260226570435/en/ (sold units: 1,304.3 of sales, extract). 0.53 is 530 over 1,304 less about 300 for OEM.
- Nevro: https://www.sec.gov/Archives/edgar/data/1237831/000156276225000118/gmed-20250331x10q.htm (extract). Cardiovascular Systems: https://www.nasdaq.com/press-release/abbott-to-acquire-cardiovascular-systems-inc.-2023-02-08 (extract). Volcano: https://www.sec.gov/Archives/edgar/data/0001354217/000119312514444478/d838128dex991.htm (extract)
- Mako: https://investors.stryker.com/press-releases/news-details/2013/Stryker-Announces-Definitive-Agreement-to-Acquire-MAKO-Surgical-Corp-for-165-Billion/default.aspx (extract); use per robot, Q4 2012 release (extract)
- Intuitive: 10-K for 2010 (278,000 operations, 1,752 robots) and 2014 (570,000; 3,266)
- Low multiples: https://stockanalysis.com/stocks/aray/statistics/ and the same page for om, inmd, insp, ango, tcmd, stxs. Peer costs and share counts: https://data.sec.gov/api/xbrl/companyfacts/

"Extract" means I saw a search result's text, not the page.

**Would I sign it: yes for Avoid; yes for the range only if objections 1 to 4 are settled.** Strongest argument against Avoid: use turns up with HYDROS, the February guide is $470M or more, and a robot maker with falling use still found a buyer at 16 times sales.
