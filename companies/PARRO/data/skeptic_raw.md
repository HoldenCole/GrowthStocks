# Skeptical review of Parrot (PARRO), €9.36

## Part 1. My own rough view, written before I opened the memo

Written 2026-12-26 03:10:05 UTC. Read so far: `research.md`, `accounts.csv`, the brief and the guide. The review request had already told me the odds used (35/50/15), the losing-half figure (20%) and that EV is about 2.45 times 2026 sales. I had not seen the value, the cases or the word. So the odds below are not fully blind.

| 2031, € million | Bear 30% | Base 48% | Bull 22% |
|---|---|---|---|
| Drone sales (2026: about 86) | 55 | 130 | 260 |
| Pix4D sales | 30 | 35 | 45 |
| Operating margin | -5% | 11% | 20% |
| EV / sales | 0.8 | 1.8 | 3.2 |
| Net cash | 5 | 35 | 60 |
| Shares, million | 38.5 | 36.3 | 37.5 |
| Worth in 2031 | €1.90 | €9.15 | €27.63 |
| Worth today at 11% | €1.13 | €5.43 | €16.40 |

**Weighted: about €6.55. With multiples at 0.75 and 1.5 times: €5.04 to €9.57.** At €9.36 that is the very top of my range. My first word is a weak Start buying or Watch, and I would not hold it firmly.

Why: base is a pause in 2027, then about 10% a year in drones, with other costs growing 4% a year from about €75M. Bull needs one large repeat program, such as the US Army or the French framework. Bear is the wave ending, as 2022 to 2023 did, with parts bought ahead and a raise.

## Part 2. After reading the memo and the workbook

**My answer: value €6.70, start buying €5.55 to €9.00, Watch at €9.36.** The memo has €6.53, €5.40 to €8.80, Watch. I am about 60% sure of the word. I put 30% on Start buying and 10% on Avoid.

| Value today | Bear | Base | Bull | Weighted | Range |
|---|---|---|---|---|---|
| My blind view (30 / 48 / 22) | €1.13 | €5.43 | €16.40 | €6.55 | €5.04 to €9.57 |
| Memo (35 / 50 / 15) | €1.53 | €5.93 | €20.23 | €6.53 | €5.40 to €8.80 |
| After my five changes (35 / 50 / 15) | €1.86 | €5.98 | €20.40 | €6.70 | €5.55 to €9.00 |

My blind bull was smaller and likelier. The totals agree by luck as much as by skill. Both of my ranges put the price near the top.

**The sums are right.** I rebuilt all three cases in my own Python, from the input rows only: units, sales, costs, tax, working capital, share sales, cash flows, fade, 2031 price and ranges. I got 1.531, 5.925 and 20.226, weighted 6.533, range 5.398 to 8.801. All match the workbook to the third decimal. Solving the share price path and multiples again gave the same answer.

## The five changes

| Change | Top of range | Why |
|---|---|---|
| 1. Bear's 2031 price to the middle of its two record readings (0.67 of today, not 0.55) | +€0.17 | See point 2 |
| 2. Count the tax losses still unused after 2036 | +€0.12 | Base has €379M left, bull €148M. The model taxes all profit in full from 2037 (`Base!D233`) |
| 3. Selling cost: fixed part €7.6M in 2027, not €8.4M | +€0.09 | Reported selling cost was €10.2M in the last 12 months. Base has €12.0M for 2027. Judgment |
| 4. The one analyst's 2027 growth of 5% on the new 2026 level: 200 more drones | +€0.04 | See objection 2 |
| 5. Price per drone flat at €13,000 in base, not rising to €13,300 in 2031 and €13,500 in 2036 | -€0.21 | No source for a rise. The note beside the input itself says "about flat" |
| **All together** | **+€0.20** | €8.80 to €9.00. Parts are rounded |

## Objections, most serious first

**1. JUDGMENT. The word rests on a multiple richer than today's. Makes the value too high.** Base pays 3.3 times sales in 2031 for a company growing 6% with a 4.5% margin. That is 74 times operating profit. Parrot today, growing 44%, sells at 2.76 times trailing sales. The memo shows the gap, and the project rule asks for this number, so the rule was applied properly. But if every multiple is 7% lower than now assumed the top is about €8.30, and at 18% lower the word is Avoid. At 8% higher it is Start buying. *Fix:* put these two flip points in the table.

**2. ERROR. The analyst's 2027 figure is read against the wrong year. Too harsh.** The memo says €115.2M "implies drone sales a little below 2026". The [same page](https://www.easybourse.com/action-consensus/parrot/FR0004038263-25) (figures dated 19 December 2026, opened 26 December) has 2026 at €109.7M. That is below the company's own floor of €115M, so it was not updated after 10 December. The analyst sees **growth of 5%**, not a fall. On €118M that is about €124M, above the memo's €121M. *Effect:* about +€0.04 on the top. The sentence "a little higher on sales" is also wrong in spirit.

**3. ERROR. The bear's record row is mislabeled.** The memo says "the middle one kept 59%". In `multiples_v2.csv` 0.59 is the **average** of the worst 35%. The middle is 0.65. The words "it fits the record" hold for one reading only. See point 2.

**4. ERROR. The big idea is measured with a shorter ruler than the bull. Too harsh.** The memo says the idea "is no bigger than my bull case" (€71 against €77 in 2036). But the idea has €1.0B of sales and the bull has €462M. The idea is priced at 15 times operating profit, or 3.0 times sales, with no cash. The bull gets 20.7 times, or 4.84 times sales, plus €487M of cash. At the bull's own multiple the idea is worth about €115 a share. *Effect:* none at zero odds. Each 1% of odds would add about €0.34. Zero odds can stand, because no Parrot-specific source exists, but the reason given must change.

**5. MISSING FACT. The third quarter was much worse than "lost money". Too kind in tone.** The memo leaves out that drones lost money in Q3. The size can be bounded. Drones [broke even over the 12 months to September](https://www.parrot.com/assets/s3fs-public/media-public/2026/PARROT_CP_T3-2026_20261028_EN_DEF.pdf) and made €5.5M in the first half. So Q4 2025 and Q3 2026 together lost about €5.5M. The second half of 2025 made €0.7M, and Q4 sold twice what Q3 did, so Q4 2025 was probably positive. Drones then lost **€5.5M or more in Q3 2026 on €16.6M of sales** (my inference; "broke even" is rounded). It shows what one slow quarter costs. The model's second half (-€2.3M for the group) still fits, because Q4 should be strong. *Fix:* say it.

**6. JUDGMENT. Base assumes the US exemption is renewed.** The [FCC order](https://docs.fcc.gov/public/attachments/DA-26-761A1.txt) ends it on 1 January 2028. It was extended once. Only the bear loses it. On my numbers a lapse in base takes the top to €7.94. The memo has €7.68. I keep the base, but this is the largest named risk.

**7. JUDGMENT. The follow-on rate is taken from the two worst examples. Too harsh as evidence.** Britain and Sweden fell. In the same table the US stayed at €22M to €26M for five years. From 2024 to 2025 Japan rose 45%, Canada went from €1.8M to €7.8M and the Netherlands from €0.3M to €4.9M ([annual report p113](https://www.parrot.com/assets/s3fs-public/media-public/2026/PARROT_URD_2025.pdf)). But the rate and the new orders were set together. If the rate rises, 2026 needed fewer new orders. So the memo's line "follow-on 60%: top €10.48" overstates the gain. *Fix:* show the wider sample, change no input.

**8. PRESENTATION. Two different order bars.** The March test uses €55M of orders in hand. "What would make me buy" uses €60M. Pick one.

**9. ERROR, tiny.** The model uses 3,990 drones for 2025. The company says "more than 4,000". The effect is nil.

**10. JUDGMENT. The two methods are 3.5 times apart in base** (€2.61 on cash flows, €9.24 on the 2031 price). The guide asks why when the gap is over two times. The memo answers honestly. A reader should know that the cash flows alone give a top of €3.54, and the 2031 price alone gives €11.52.

## The seven points you asked me to press

**1. The odds. 35 / 50 / 15 is defensible, and I keep it.**

| Cut of the modeler's list | Companies | Bear / base / bull |
|---|---|---|
| All | 84 | 37 / 44 / 19 |
| **Without chips, chip tools, solar and Tesla** | **52** | **35 / 50 / 15** |
| Jumps of 50% to 75%, nearest to Parrot | 44 | 32 / 50 / 18 |
| Starts in 2010 and 2011 | 44 | 50 / 32 / 18 |
| Starts from 2012 | 40 | 22 / 57 / 20 |
| Without the six with no later sales | 78 | 32 / 47 / 21 |

- The memo gave its reason for the cut, but not the test. The test gives its odds exactly. That is the best argument for them, and it should be in the memo.
- **Losers are in and the rule is clear.** I matched 22 of 23 sales figures for 2011 to the [SEC file](https://data.sec.gov/api/xbrl/frames/us-gaap/Revenues/USD/CY2011.json) (opened 26 December). The odd one is Identiv, 89.3 against 77.6, which looks like a restatement.
- **Some "losers" were winners for holders.** Of the six bears with no later sales, two were bought at a premium: AuthenTec at [58% above the last price](https://phys.org/news/2012-07-apple-firm-million.html) and Telular at [31% above](https://www.sec.gov/Archives/edgar/data/0000915324/000143774913004816/wrls20130429_8kex99-1.htm) (both opened 26 December). Too harsh.
- **Three "base" companies had already passed the bull line** when they stopped filing: InvenSense 2.74 times, Nimble 3.2, Vivint Solar 2.52. Too harsh.
- **Some winners look like mergers**, such as Powerfleet. Too kind. The two errors roughly cancel.
- **Parrot is not quite on its own list.** The entry line is a 50% jump. Parrot will do 44% to 48% in euros. Amtech is counted twice.
- **No double use in the bear. A double cut in the bull.** Its odds were cut from 19% to 15%, and its size is 2.35 times sales against 3.56 for the middle winner. Either is fair. Both together are cautious.
- **How firm?** With 8 winners in 52, the error is about 5 points. Each point moved from base to bull adds €0.18 to the top. About three points flip the word. **So the list cannot settle the word either way.** Say that, not "by five cents".

**2. The bear against the record.** It ends at 0.55 of today's price (€5.15).

| Row for the worst 35% | Kept | In € |
|---|---|---|
| Losing money, sales of $100M or more: average / middle | 0.59 / 0.65 | 5.52 / 6.08 |
| Same, under 4 times sales: all years pooled / mean of start years | 0.54 / 0.80 | 5.05 / 7.49 |
| Middle of those last two | 0.67 | 6.27 |

The bear sits on the harshest reading. Lifting it to 0.67 adds €0.17 to the top. It does not flip the word. Bear sales (0.73 of 2026) and share growth (1.22 times) fit the record, so I would not touch those. One caution: I did it through the multiple, which then reads 2.9 times. A slightly better bear for sales is the cleaner way.

**3. The chance of losing half. The premise is wrong: the shared sum does not count Parrot as earning.** `half.py` looks at the last full year. That was a loss of €15.0M in 2025. So it uses "loses money, sales of $100M or more". I rebuilt it: 22% from the cases, 21% from the record, rounded to 20%.
- That class is right. Without insurance the first half made about €0.1M and the last 12 months about €0.3M at the operating line. Drones lost about €66M from 2021 to 2025. It is not an earner in a normal year.
- It is near a cliff. Sales are $111M at the European Central Bank rate of 1.0695 (24 December 2026). 2025 sales were $85M. Under $100M the record is 52% and the answer is about 35%.
- **A trap ahead:** if 2026 ends with one euro of net profit, the sum switches to "earns money" and drops to 15%. Block that by hand.
- My own figure is about 25%.

**4. 2027 and the other risks.**
- *Order book.* I searched again and found no order book and no 2027 figure. The base (€89M) is twice the second half of 2026 and lies between the clues. Fair. A search result showed a Lithuanian contract of €2.5M that is not in the dossier. The ministry's page refused me, so I do not use it.
- *Price per drone.* The largest soft spot. A fall of 3% a year in base alone gives a top of €7.26. In every case it gives €6.04. I found no source for a fall or a rise. The €13,000 for 2026 is a guess, above the best 2025 figure of €12,000 at most.
- *Research.* €53M in 2027 is fair against €25M in the first half before insurance. Growth of 5% a year instead of 3% gives a top of €8.38.
- *US duty.* The rates, the 15% cap and the 180 days match the [proclamation](https://public-inspection.federalregister.gov/2026-16979.pdf). The company claims a parts chain with no Chinese parts, which supports 15%. Press releases still say the company also makes drones in the US. That line is stale: the [half-year report p30](https://www.parrot.com/assets/s3fs-public/media-public/2026/PARROT_RF_S1-2026_20260731.pdf) says US production of ANAFI USA ended in 2025. The contract with the US maker is still in force, a possible way back that the memo does not mention.
- *Cash.* The model burns €10.7M in the second half. The company warned of this. About €13M at year-end, after a €5M draw, is reasonable. A share sale is likely, and it hardly moves the value (€0.11 to €0.25 on the top).
- *The founder.* The 61.5% and the 90% squeeze-out line are right. He can cap the bull with an early bid. The memo adds nothing for a bid and takes nothing off. Fair, but it is a real limit on a €43 bull price.

**5. The sale multiple.** The formula suits a company like this better than I expected. For growth of 0% to 10% with a margin under 5%, 230 past cases sold at 2.7 times against 2.8 from the formula. So I do not cut it. The guide's 0.7 warning is for growth under 5%, and base grows 5.5% to 6.7%.
- *The ratio.* Nine names, written down first with a time stamp. Good practice. But they run from 0.04 to 1.39, and the middle one is Trimble. Primoco has no forecast, so its 122% past growth stands in for next year too. That pushes its ratio down. The middle does not move, because it stays below Trimble.
- *Parrot against the same formula today:* 2.76 paid, 5.1 from the formula, a ratio of 0.54. With that instead of 0.72 the top is €8.16. The market already marks Parrot below its peers.

**6. The March test. Fair, with two flaws.** It was changed after the result and the memo says so. It lowered the chance, it moved no value or word, and the odds before and after average back correctly. My own estimate is 30% to 35%.
- The bar rests on a ratio of 1.8 between drone sales and orders in hand. That came from a boom year. In a flat year the ratio is lower, so €55M may be only an average result. I would use €60M, which also ends the conflict in objection 8.
- The new odds after a good report (27 / 51 / 22) have no stated reason. They decide the €10.52.

**7. Its place on the list. No.** The project's own rule asks for a written big idea. This memo says it has none. Two companies are already kept off for that same reason, SEYE and PRCT (`shared/dashboard_rules.json`). A rival shows that the field can be big: Quantum Systems was [valued at $11B](https://defence-industry.eu/german-drone-maker-quantum-systems-raises-additional-capital-at-11-billion-valuation-in-series-d-extension/) on 22 December 2026. That is evidence for the field, not for Parrot. Keep the page as a priced special case. Bring it back on a US Army award with volume, a large part of the French tender, or the autopilot sold in thousands.

## Inputs checked at the source (all opened 26 December 2026)

| Input | Memo or model | Source | Match |
|---|---|---|---|
| Price, 24 December | 9.36 | [Price history](https://stockanalysis.com/api/symbol/a/epa-parro/history?range=5Y&period=Daily): 9.36 | Yes |
| Shares issued | 31,157,845 | [Company page](https://www.parrot.com/en/corporate/number-shares-and-voting-rights), 30 November 2026 | Yes |
| Diluted shares | 31,580,345 | Half-year report p12 | Yes |
| 2026 outlook | above 115; Q4 drones above 27 | [10 December release](https://www.parrot.com/assets/s3fs-public/media-public/2026/PARROT_CP_Relevement-CA_20261210_EN_DEF.pdf) | Yes |
| Q3 drones and Pix4D | 16.6 and 7.0 | Q3 release | Yes |
| First-half sales, drones | 57.3 and 42.1 | Half-year report p6-7 | Yes |
| Operating result; insurance | 2.6; 2.5 | Half-year report p6-7 | Yes |
| Cash; loan; other debt | 18.8; 5.03; 0.46 | Half-year report p14 | Yes |
| Parts on firm order | 28.5 | Half-year report p30: 28.472 | Yes |
| Orders in hand, March 2026 | close to 2025 drone sales | [2025 results](https://www.parrot.com/assets/s3fs-public/media-public/2026/PARROT_CP_FY-2025_20250327_EN_DEF.pdf) | Yes |
| Research 2025 | 44.8, 56.2% of sales | Annual report | Yes |
| Drones sold in 2025 | 3,990 | Annual report: more than 4,000 | **No, tiny** |
| Analyst | 115.2 for 2027 | Broker page | Number yes, **reading no** |
| Exemption end | 1 January 2028 | FCC order | Yes |
| French tender | €250M, 24 months | [Notice](https://www.marchesonline.com/appels-offres/avis/fourniture-de-nano-micro-et-mini-drones-ainsi-que-la/ao-9580612-1) | Yes |
| French loss rule | €1M plus 50% | [PwC](https://taxsummaries.pwc.com/france/corporate/deductions) | Yes |
| Peers: Trimble, Exail, AeroVironment, Primoco | 3.81, 3.94, 3.47, 4.30 | StockAnalysis pages | Yes |

## What flips the word at €9.36

| To Start buying | To Avoid (top under €7.49) |
|---|---|
| About 3 points of odds from base to bull | A price cut of 3% a year on drones |
| All sale multiples 8% higher | All sale multiples 18% lower |
| New orders 20% higher every year | New orders 20% lower every year |
| Price under about €9.00 on my numbers, €8.80 on the memo's | 100% duty for good, in every case |

Lines on orders and duty are the memo's own reruns. I ran the others.

**Strongest case against my word:** with my five changes and the list's own odds, the top is €9.62 and it is a Start buying. **Strongest case against buying:** the stock rose 35% in a month, trades €0.33M on a middle day, and has no orders on show for 2027. Two reports come within 13 weeks. Waiting costs little.

**Would I sign it: yes, as a Watch, if** objections 2, 3, 4 and 8 are corrected, Q3's drone loss is stated, and the 52-company cut goes in as the reason for the odds.
