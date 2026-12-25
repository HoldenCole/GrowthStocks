# Fiberpro (368770): independent sceptic, 25 December 2026

Price ₩12,240 (close of 24 December 2026). I did not build this. All work was done on a copy. Values are won per share.

## Result

**I would not sign the word Watch. I would write Avoid ("too dear"), with the August 2027 report as a date to look again. I would sign the price range after small changes.**

| | Builder | Mine | Why |
|---|---|---|---|
| Bear: odds, value | 25%, 1,352 | 27%, 1,520 | Exit at 2.1 times sales, not 1.5 |
| Base: odds, value | 47%, 4,428 | 50%, 5,051 | Home orders, test gear and margin were a little harsh |
| Bull: odds, value | 28%, 12,318 | 23%, 12,318 | The count was never sorted by profit, and three companies do not belong in it |
| Weighted value | 5,868 | 5,769 | |
| Start buying | 5,971 to 7,962 | 5,883 to 7,843 | |
| Buy more | 4,516 to 5,971 | 4,412 to 5,883 | |
| Start buying, big idea left out | 5,201 to 7,202 | 5,115 to 7,080 | |
| After a good export half | 9,200 to 12,548 | 7,341 to 9,853 | The signal is weaker than the builder assumes |
| After a weak export half | 4,544 to 6,059 | 5,258 to 7,011 | Same reason |
| Odds of a good half | 29% | 29% | Agree |

**Each change in turn, on the weighted value:** start 5,868. Home orders +108. Faster test gear recovery +90. Base margin 22% +95. Bear exit multiple +42. Odds -434. End 5,769. Four of my five changes raise the value. The odds take it back.

## The word: why Watch fails

The word rests on one figure. The top of the range after a good half is ₩12,548, only 2.5% above the price. It needs all of points 1, 2, 3 and 5 to go its way.

**1. ERROR. The big idea decides the word, and the memo does not say so. (Too high.)** Without the 3% idea, the top after a good half is **₩11,927**, under the price. `shared/MODELER_BRIEF.md` says the big idea must not decide the word, and asks for the signal with and without it. The memo gives that test only "on price alone", where the answer is "too dear" both ways. It leaves out the test that matters. Fix: Avoid.
Fairness the other way: a good export half should also lift the odds of the idea. At 7.5% after a good half, the builder's top is ₩13,471. But then the idea decides even more.

**2. JUDGMENT, close to error. The noise measure cannot carry the word. (Too high.)** I get the same 37.9% from the same data. The word flips at **41.8%**.
- It compares a half with the average of the half before **and the half after**. Nobody has the half after when forecasting. It smooths the past. It does not measure forecast error.
- It rests on seven figures, five of them for halves of ₩0.1B to ₩1.7B of exports. The usual small-sample step gives 40.9%. The last three alone give 41%. A 95% range for a spread from seven figures is about 25% to 77%, so 42% is well inside.
- Real steps from one half to the next were -40%, +356%, +68%, +79%, +33%, +254%, +62% and -26%.
- In the builder's favor: noise also sits in the two neighbors. If halves were pure noise around a level, the true figure would be 31%, and the top ₩13,207. My own build of the first half, order by order, gives about 28% to 35% inside a case. So the measure can be wrong either way.
- The change from a guessed 50% to a measured 38% was made in the open, and the method comes from `companies/BSL`. I see no bad faith. But it was the third event tried, and the step that gave the word came after the answer was known. The memo should say that a noise of 50% gave Avoid.

**3. JUDGMENT, the largest point. In the builder's own list, a good second year says little about year five. (Too high.)** I took the 32 strong years and looked at sales growth in the next year. The ten best of 32 (31%, near the 29% chance of a good half) ended as **2 bears, 5 bases and 3 bulls**. That is 20/50/30 after the news, against 25/47/28 before it. The builder uses 0/34/66. Middle second-year growth was +14% in the base group and +17% in the bull group, so almost the same. The model has bull exports 61% above base in the first half of 2027. The list gives no support for that gap. Limits: whole companies and whole years, only 32 rows. So I take a point about halfway between the two: 12/50/38. Top: **₩9,853**. The record alone gives about ₩8,300.

**4. JUDGMENT. The line is close to standing still. (Too high.)** The builder's own base has exports of ₩11.2B in the second half of 2026 (₩6.63B reported in the third quarter plus ₩4.56B forecast). A "good" half of ₩11.6B is about 3% more. ₩5.5B of it is the Halcon order already signed, due 30 June 2027. One repeat VIAVI order like January 2026 (₩4.9B) plus small orders reaches the line. That is good news, but it is not proof of three times the units by 2031.

**5. Known to the builder. The word also needs all four product lines tied together.** Drawn apart, the top is ₩10,007 even with the builder's odds. I reran it and agree.

**What is right about the event.** The figure is public. The half-year report prints "navigation, exports" for the six months in one cell: ₩7,277M for 2026. The date is fair. The chance of 29% is fair: I get 26% to 29%. My updated model with the builder's odds of a good half by case gives a top of ₩12,251, 11 won over the price, and ₩11,624 without the idea. A buy signal cannot hang on 11 won.

**Small fault:** `event.json` says 43%, the memo about 42%. The figure is 41.8%.

## The value: attacks in both directions

**6. JUDGMENT. Bull 28% is too kind, because nobody sorted the list by profit. (Too high, about -430 together with point 7.)** I rebuilt the count: 8, 15 and 9 of 32. It matches. I then added operating margin from the same filings:
- Of 12 strong years with a margin of 10% or more, **6 were bears, 5 bases and 1 bull** (Camtek 2018).
- Six of the nine bulls lost money in the strong year (Rocket Lab, EHang, Redwire, Sequenom, Gresham and Aehr). Fiberpro earns 29%. High profit in a strong year has more often marked a top.
- Caution: three of the six bears made gear for oil exploration. Without them it is 3, 5 and 1. So I move the odds only a little.

**7. ERROR in the list. (Slightly too high.)** Sequenom (genetic tests, two rows) and Birchtech (emission control for coal plants) are not sensor or defense makers. The industry code let them in. Rocket Lab is both one of the bulls and the only support for the big idea, so it counts twice. Without these four rows the count is 7, 14 and 7 of 28, or **25/50/25**.

**8. JUDGMENT. Margins do not match what the groups did. (Base and bull may be too high.)** Among the 12 profitable rows the margin fell by a middle 18 points by the last year. Only one rose. The nine bulls ended with a middle margin of -6%, the best at 21%. The model has 26%. In the builder's favor: Civitanavi earned 23% to 27%, and Fiberpro has made an operating profit every year since 2020. I leave the bull at 26%.

**9. JUDGMENT. The base is a little too harsh. (Too low, about +200.)** 1.6% a year is under the 2.8% average of its own group. Mine grows 3.1%, with point 10.
- **Home (+108).** The builder's own reason adds to ₩18.5B a year (₩12.1B of large orders and ₩6.4B of small ones). The model then uses ₩16.5B. Home sales rose from ₩7.9B in 2022 to about ₩16.8B in 2026. I use ₩17.5B, ₩18.5B, ₩19.5B, ₩20.5B and ₩21.5B for 2027 to 2031.
- **Margin (+95).** With those sales the model's own cost lines give 23% in 2036. By the builder's own rule the long-run margin should follow. I use 22%, not 20.5%.

**10. JUDGMENT. Test gear: the fall is right, the slow return is not, and the cause is misread. (Too low, +90.)** Fiberpro's test gear fell in 2023 and 2025, for one year each time, and then reached a new high: 5.6, 2.5, 11.4, 5.0 and about 18 (₩B). Santec's **own** yearly sales rose every year: +18%, +72%, +24%, +27% and +31% to March 2026. When customer C cut its buying by 75% in 2025, Santec's instrument sales had fallen 29% over half a year and then doubled. So this looks like stock being run down at the buyer, not the end of a boom. EXFO in 2001 is a different kind of event.
- **Is the AI demand different?** Evidence for a longer run: Santec raised its operating profit forecast from ¥12B to ¥18B on 6 November 2026, and plans about ¥14.4B of sales a quarter in the second half (secondary). VIAVI's network and test sales rose 74% in the September quarter (secondary). Evidence against: some of Santec's customers can stop buying without penalty, and most of Fiberpro's test gear seems to go through one buyer.
- A trough of about half in 2028 fits the record. I bring sales back to near the 2026 level by 2030. If test gear never falls in the base, the weighted value is only ₩6,063, so this question does not change the signal.
- The TestGear tab counts one event twice (all test gear and customer C, 2024 to 2025). The middle hardly moves.

**11. JUDGMENT. The bear is too harsh at the exit. (Too low, +42.)** It sells at 1.5 times sales with a 12% margin and is worth ₩1,352, under the book value of ₩1,667. In 2022 the lowest close was ₩2,105, or about 3.7 times sales, on about half the sales of this bear. The builder's lower-quarter peer multiple times 12% is 2.0. I use 2.1.

**12. ERROR. "Where the margin came from" is built on a misprint. (The memo's claim is wrong. Value too low if anything.)** The Margins tab says staff cost rose 73%, from ₩5.4B to ₩9.4B. The ₩5.4B is the group's nine-month 2025 figure in note 24. It cannot be right: the first half of 2025 was already ₩4.9B and the full year ₩9.7B. That column adds to ₩17.3B of costs, while the income statement shows ₩24.1B. The parent's own note has ₩7.0B. So staff cost rose about 30% while sales rose 51%.
- Redone: running costs explain about 2.8 points, plant staff 3.5 to 4.7, depreciation about 0.7. That is all of the 6.5 points. Mix, prices and the won explain **none** of it, or slightly less than none. The memo says about 4 points. The builder's first text had this right and the "correction" broke it.
- Plant staff is about ₩8B to ₩9B a year, not the ₩6.4B in the model. If only the split changes, the weighted value moves about +50. If plant staff also grows three quarters as fast as modeled, it moves about +360. I do not count this, because the margin record in point 8 points the other way.
- Fix the Margins tab, the memo and `spot_check.md` Part 3.

## Other tests

**13. Orders and secret contracts.**
- The won book is spread sensibly. ₩5.7B has a printed 2027 date. The other ₩4.1B in the base is the builder's own split of the Saudi, Iraqi and older orders, and the files say so.
- The note on secret contracts is real. They are missing from the order book but not from sales. The "short orders" of ₩19B to ₩26B a year are sales less large orders, so they already hold them. They would add sight, not value. Do not add anything.
- **Missing fact that helps the company.** The July 2026 Halcon notice answers "yes" to having done the same kind of contract with this buyer in the last three years. So Halcon had bought before, in amounts too small to print. The memo's "two orders" is too thin.
- **The first Halcon order went out fast.** Deliveries on large dollar orders were $7.15M in the third quarter. The older orders can explain at most $4.2M. So at least $2.9M of the $4.18M shipped within ten weeks, and perhaps nearly all of it. The buyer then ordered again. That supports the 74%.
- The American buyer's fall is right: ₩5.62B in the first half and ₩5.84B in nine months.

**14. Cash.**
- Working capital matches the past. Stock at 39% to 43% of sales sits inside the record of 35% to 64%. No fault found.
- **PRESENTATION.** "Free cash of minus ₩6.6B" includes the second site at ₩5.65B, a one-off. Without it the total is about minus ₩1B. Say so.
- Dividends stay inside the value. That is stated and is correct.

**15. Rates, tax, currency and peers against 475040 and 304360.**
- 10% against 12%: the reason (steady profit) is fair. At 12% the weighted value is ₩4,872.
- Tax of 19.5% against 22% to 24%: fair. Fiberpro paid 9% in 2025 and 16% in nine months.
- 1,335 won per dollar ties to the European Central Bank file. A 10% move matters more than most inputs (₩4,398 to ₩7,335), and it is shown.
- **ERROR, small. (Too high, -27.)** The peer tab says Duksan Navcours and MNC Solution are out "because they lose money or show none". Both made an operating profit in 2025: ₩4.1B and ₩56B (Naver). They are the nearest Korean names. With them the lower quarter is 15.0, not 16.6. I did not put this in my value.
- Deals: losers are in, and I saw no year out of place. The simple sum of the parts (₩6,650) is above the weighted value but inside the range.

**16. The big idea.** The size has a source. 3% is about the most the list allows, and the list's one case used large share sales. By my estimate, growing to that size takes roughly ₩560B of capital, not ₩250B, because stock and unpaid bills need money too. Profit pays most of it. I get about 37M shares against 36M: about -25 on the range. On price alone the word is the same with and without the idea. On the event it is not (point 1).

**17. Is it a frontier company, and is 16.3% honest?** Navigation without satellites fits the theme. But test gear gave 69% of the growth in 2026, and foreign navigation sales are 29% of nine-month sales. I would keep it, with that said. The bull growth was set at about 16% before the count. Without Rocket Lab, the middle bull in the list grew 17% a year. So it is not bent. But it passes narrowly: bull sales in 2031 only 6% lower would fail the 15% test. It also needs about 3.4 Halcon-size orders a year and a new large buyer every year.

**18. PRESENTATION: the second calculation is not independent.** `sensitivity.py` and `strict_test.py` rerun the workbook's own formulas. They cannot catch a wrong formula. I rebuilt the value from the typed inputs with my own code: bear 1,301, base 4,367, bull 12,217, **weighted 5,798 against 5,868** (-1.2%). So the arithmetic is sound. Say in the memo what the rerun is.

## Checked at the source

Opened on DART unless marked. All agree unless noted.

| # | Figure | Source value |
|---|---|---|
| 1 | Sales, nine months 2026 and 2025 | 47,314.2M and 31,244.5M |
| 2 | Operating profit, nine months and third quarter | 13,897.7M and 6,443.4M |
| 3 | Net profit and tax, nine months | 11,185.0M and 2,105.3M |
| 4 | Navigation exports and home, nine months | 13,903M and 12,569M |
| 5 | Navigation exports, first half 2026 | 7,277M |
| 6 | Navigation exports, 2025 and 2024 | 15,886M and 3,006M |
| 7 | Test gear, nine months 2026, 2025, 2024 | 13,662M, 4,974M, 11,360M |
| 8 | Chips, nine months 2026 | 5,645M |
| 9 | Customers A, B, C, nine months 2026 | 9,780M, 5,835M, 8,912M |
| 10 | Customer B, first half 2026 | 5,618M |
| 11 | Order book, September 2026 | 33,029M won and $7.983M |
| 12 | Order book, June 2026 | 35,335M won and $4.212M |
| 13 | Shares and treasury shares | 32,854 and 35 thousand (rounded in the table) |
| 14 | Options | 300,000 at ₩22,856, worth ₩14,568 each at grant; 35,250 at ₩308 |
| 15 | Cash, deposits, funds | 8,405.8M, 6,220.9M, 206.8M |
| 16 | Loans and leases | 500.0M, 1,479.4M, 11,358.1M, 97.9M, 324.8M |
| 17 | Stock, customer bills, equity | 23,907.5M, 11,703.2M, 54,710.1M |
| 18 | Plant bought, dividend paid, nine months | 5,613.4M and 2,817.4M |
| 19 | Research expensed, nine months 2026 and 2025 | 2,739.2M and 2,173.7M |
| 20 | Halcon, first order | 6,172.9M won; to 14 December 2026; nothing in advance; paid in 60 days |
| 21 | Halcon, second order | 5,526.2M won; to 30 June 2027 |
| 22 | VIAVI order, January 2026 | 4,892.0M won; first end date 19 May 2026 |
| 23 | Santec order, April 2026 | 4,626.7M won. The buyer is Santec LIS |
| 24 | Second site | 5,650M won, for navigation capacity |
| 25 | Staff cost, nine months 2025 | **5,425.6M printed for the group, 7,025.4M for the parent. The model uses the wrong one** |
| 26 | Won per dollar | 1,427.52 / 1.0695 = 1,335 (European Central Bank file) |
| 27 | Forecast for the fourth quarter | 17.2B and 5.1B (Naver) |
| 28 | Santec, twelve months to September 2026 | ¥39,887M (StockAnalysis) |

**Read from the copies that the builder's research saved from DART**, because the site dropped some of my connections: the dollar amounts of the Halcon, VIAVI, August Santec and May 2025 Inertial Labs orders, and staff cost for the first half and full year of 2025. **Not opened by me:** the 2022 listing document, the notice that moved the ₩17.9B order, and the Interbest sales of February. The big deals in the Deals tab were compared with the dossier only.

## Strongest case against me

Every broker forecast found since 2024 was too low. Halcon had bought before, took the first large order in weeks and came back. Santec raised its forecast. If plant staff grows more slowly than sales, as in 2026, the bull is worth more than ₩13,000. If the bull odds after a good half are 66% and not 38%, the range just reaches the price. None of this lifts the range today. On my values the bull odds must be about 42% for a Watch on price, and about 65% to start buying.

## Would I sign it

- **The word Watch: no.** It should be Avoid.
- **The start range ₩5,971 to ₩7,962: yes, nearly.** Mine is ₩5,883 to ₩7,843, 1.5% lower.
- **I would sign the whole if** the word becomes Avoid, `event.json` goes, the August 2027 report stays as a date to look again, and points 1, 7, 12 and 15 are fixed.
