# 3-D Matrix (7777): skeptical review, 26 December 2026

**My word: Start buying, not Buy more.** My value is ¥374. My start range is ¥325 to ¥475, and buy more is ¥245 to ¥325. I am about 65% sure of the word. The memo has ¥397, ¥345 to ¥500, and Buy more by ¥3.

The filing inputs are clean. I found no wrong number that feeds the value. The faults are in evidence left out, how the record is told, and four judgments. They cut both ways. The gap between ¥342 and ¥345 is smaller than any one of them.

I did not open the other reader's file. I did not run the workbook's build.

## Objections, most serious first

**1. A ¥3 margin should not carry the headline. JUDGMENT. Word too kind.**
- Evidence: the memo's own three cross-checks all say Start buying: strict test ¥328, peers ¥305, plan sales ¥312. In `whatif.json`, 19 of the 34 other tests say Start buying, 14 Buy more and 1 Watch.
- One test sits on an edge the memo does not mention. If the stock keeps today's discount to the formula ("own"), the start range is ¥257 to ¥342. Its top is today's price, so that test is a hair from Watch.
- Effect: none on value. It decides the word.
- Fix: say "Start buying, at the edge of Buy more", or keep the rule's word and add the edge case.

**2. The base sale multiple does the work. JUDGMENT. Too high.**
- Evidence: Base sells at 4.51 times sales in April 2032. That is about 22 times operating profit and about 31 times profit after tax, for sales growing 4.1% that year and 3.4% the next. Today the stock sells at 3.46 times while US sales grow 75%. The peers' middle is 3.8.
- In the project's own peer file, the slowest grower (Integra, 1% to 2%) sells at 1.69 times and Artivion (about 10%) at 2.93. I did not re-check those peer pages.
- The formula was applied as the guide says. This is not an error. The guide's lookup note also says the formula runs high for slow growers with thin margins.
- Effect: base at 3.9 and bull at 5.3, about -¥24. Base alone at 3.8, about -¥13.
- Fix: show the implied 22 times operating profit beside the multiple.

**3. Needless share sales in base and bull. JUDGMENT. Too low.**
- Evidence: Base sells ¥5.1B of shares in FY28 and ¥6.8B in FY30. Bull sells ¥8.3B in FY29. The memo says "No case needs the money". Base cash reaches ¥29.9B by FY32 and earns 0.4%. The record of 1.3 times comes mostly from firms that needed cash or paid staff in shares.
- Effect: +¥20 (the workbook's own test "sh1" gives ¥418, and Buy more).
- Fix: keep the warrant, the options and stock pay. Drop the rest, or put a use on the cash.

**4. The bear is classed as an earner on one year of profit. JUDGMENT. Too high.**
- Evidence: the bear's 2032 price is 73% of today's. That fits the earner row (0.66 to 0.73). The row for loss-makers with sales under $100M is 0.26 overall, and 0.29 to 0.65 for those under 4 times sales (`multiples.md`, "The bear").
- The firm lost ¥9.2B on operations in the four years before FY26. FY26 pre-tax profit was ¥4.2B, but only ¥1.3B came from operations. The rest was mostly currency gain. H1 FY27 net profit was only ¥128M after a ¥845M currency loss.
- By the rule it is an earner, even without the currency gain. By history it is between the two groups. The bear multiple of 2.33 is also about 44 times bear operating profit.
- On the other side, bear sales are harsh. Sales fall below today's while the company opens 100 or more accounts a quarter.
- Effect: a bear at half of today's price (¥170), about -¥8. That alone gives Start buying in my model.
- Fix: put the bear at about ¥170 to ¥200, or say why the earner row fits so new an earner.

**5. The chance of losing half is nearer 20% than 10%. JUDGMENT. Too kind.**
- Evidence: `half.py` reads last year's net income and picks the 10% row. If it picked the small loss-maker row, the record would be 52%, my own-case reading about 16%, and the answer about 35%. The stock itself ran from ¥793 to ¥277 within a year.
- Effect: none on value. It matters for the size of the position.
- Fix: keep the shared figure, and add a sentence that gives the other row.

**6. US sales are 25% above plan in dollars by FY29, not 11%. PRESENTATION, with a JUDGMENT.**
- Evidence: the 11% is group sales. In US sales the base has $99M against about $79M in the plan (12,666 at 160.40). Europe sits a third below plan and hides it. The memo says the whole gap is the US, but gives no percentage.
- For the base: H1 was already 54% of the year's US plan in dollars. My second-half figure times two is about $69M, so FY28 at $84M needs 23% growth.
- Against it: the 290 hospitals added in FY28 are net. The company reports new accounts (228 in H1), not losses. About half came from chain contracts. The user count rose by 180 in a quarter with 128 new accounts, so the measure itself is unclear.
- Like products slowed early. Nexpowder, sold by Medtronic and cleared in the US in September 2022, [grew about 10% in the first nine months of 2026](https://www.koreabiomed.com/news/articleView.html?idxno=33894) (18 November 2026). Intersect ENT sold $61.6M in 2015, $108.5M in 2018 and $109.1M in 2019 ([SEC company facts](https://data.sec.gov/api/xbrl/companyfacts/CIK0001271214.json)). research.md has the Nexpowder figure. The memo leaves it out.
- Effect: 240, 160 and 110 net hospitals in FY28 to FY30, with less after, takes off about ¥13. Plan sales from FY28 take off ¥37 (workbook).
- Fix: show the US gap in dollars, and put both like products beside the forecast.

**7. "Beat its last three plans by 24%, 15% and 17%" is partly the yen. ERROR of framing. Too kind for FY26, too harsh for FY25.**
- Evidence: the [FY26 plan](https://www2.jpx.co.jp/disc/77770/140120250612587965.pdf) used 145 yen a dollar and 160 a euro. The year ended at 160.40 and 187.36. At the plan's own rates I get a US beat of about 15%, a **miss in Europe of about 11%**, and a group beat of about 6% to 7%, not 17%.
- In FY25 the yen rose, so the true beat was larger than 15%. FY23 was a miss of 37%.
- Effect: none in the model. It weakens the main reason given for going above plan.
- Fix: give the beats by area, at plan rates.

**8. Evidence on prevention is missing. ERROR of omission. Too kind.**
- The memo reports the failed German trial correctly. I checked it at [source](https://pmc.ncbi.nlm.nih.gov/articles/PMC12611798/): 11.7% against 6.3%, p=0.227.
- It leaves out the only **US** comparison I found. In [several New York hospitals and one in Arkansas](https://pmc.ncbi.nlm.nih.gov/articles/PMC12914181/) (3 December 2025), late bleeding was 12% with the gel and 3% without (p=0.03). The authors report no funding. It looks back at records, so sicker cases may have got the gel.
- At least two more prevention studies are silent: a French randomized trial of 288 patients ([NCT05031325](https://clinicaltrials.gov/api/v2/studies/NCT05031325), last checked by its owner February 2024) and a 144-patient study without a control group ([NCT04516460](https://clinicaltrials.gov/api/v2/studies/NCT04516460), August 2020).
- On the other side, and also missing: an [Italian registry](https://pmc.ncbi.nlm.nih.gov/articles/PMC11518632/) with 3.9% late bleeding in preventive use. It had no control group. **310 of its 401 uses (77%) were preventive.** That is the only sourced split of use I found. It is Italy, 2021 to 2023, not the US.
- Effect: cases per hospital 15% lower in the base is -¥31 (workbook). I made no change, because US orders per site have not fallen.
- Fix: add the US study and the Italian split. Say that preventive use could be most of the total, not a side use.

**9. The UK trial: no result, and that is a mild negative. PRESENTATION.**
- Evidence: the [WHO copy of the registry](https://trialsearch.who.int/Trial2.aspx?TrialID=ISRCTN14491102) shows 540 patients, first enrollment 9 December 2021, completion 8 December 2024, funder 3-D Matrix. The [UK research authority](https://www.hra.nhs.uk/planning-and-improving-research/application-summaries/research-summaries/colostat-trial/) lists it as COLOSTAT.
- The WHO copy was last refreshed in January 2024 and says "Ongoing". It also says "Results available: Yes", but gives no link or date. The main registry refused my requests with a 503 error, so I left it alone.
- Three web searches and Europe PMC found no result. The company's November and July question-and-answer papers do not mention it in what I read.
- Fix: say 540 patients, two years past its date, paid for by the company. It is the largest single event for the prevention case, and it has no date.

**10. "I found no sourced case" for a big idea is not accurate. ERROR of omission. Too harsh in words, not in value.**
- Evidence: neither the memo nor research.md mentions A6K, MIRX002 or PURMX. A [filing of 8 June 2026](https://www2.jpx.co.jp/disc/77770/140120260608565378.pdf) says a first human study met its safety goal. The company's peptide carried a microRNA drug into patients with mesothelioma. The partner plans a global Phase 1/2, and the FDA gave orphan status. The company took [10% of the partner](https://www2.jpx.co.jp/disc/77770/140120210910496662.pdf) in 2021.
- It is very early: 13 dosings, safety only, and no money in the plan. I found no royalty or supply terms.
- Healing evidence is also wider than "eight patients and mice". There is a US clearance for rectal sores ([K213552, April 2022](https://api.fda.gov/device/510k.json?search=k_number:K213552)) and a [20-patient study on the gullet](https://pubmed.ncbi.nlm.nih.gov/41970677/), with no control group.
- Effect: ¥0. Zero odds in the value is still right.
- Fix: name drug delivery, and say why it counts for nothing today.

**11. The odds list broke one of its own rules. ERROR. Slightly too harsh.**
- Evidence: rule 6 of `odds_list_rule.md` says merger starts "are marked, and the count is shown with and without them". `odds_rule.csv` has no such mark, and I found no second count.
- Two starts are not real growth. [Apollo Endosurgery](https://data.sec.gov/submissions/CIK0001251769.json) was Lpath, so its 5.1 is another firm's sales. [Venus Concept](https://data.sec.gov/submissions/CIK0001409269.json) was Restoration Robotics. Xtant, Star and Dynatronics show jumps that look like purchases. I did not confirm those three.
- All five are bears. Without them the count is 13 / 3 / 27, or 30% / 7% / 63%.
- The other way: eight of the 27 bulls are measured over four years or less, because the firm was bought or stopped reporting. One is measured over a single year (MAKO).
- Effect: none direct. The memo's five-point bull odds move is worth about ¥24.
- Fix: mark the merger starts and print both counts.

**12. Bull odds of 25% are defensible, but the memo's reason needs a number. JUDGMENT. Perhaps too low.**
- The list is sound as a list of device firms. It is weak as a list of like products. The bull band asks for 20% a year, about $200M in five years. The memo's own ceiling for today's US use is $300M. Few list firms had so near a ceiling.
- The closest names on the list are Apollo, Intersect and Xtant (bears), Anika and Axogen (base), and Cerus and MiMedx (bulls). That is 3 / 2 / 2. It is my pick and too few to lean on, but it sits near the memo's odds.
- Effect: 35 / 35 / 30 gives Buy more in the memo's model and just gives it in mine (¥398, start ¥345). The list's own odds give ¥532.

**13. Working capital: the cause is right, the memo is a little kind. JUDGMENT.**
- The half used ¥649M of cash. Stock took ¥1,328M and tax ¥564M. Both match the filing. Stock was 35% of sales, about 620 days of cost.
- Base cuts stock from 35% to 25% of sales. In June the company [said it wants to hold as much stock as it can](https://finance.logmi.jp/articles/384724), so the cut has no source. If it stays at 35%: -¥12, and Start buying.
- New shares do not look forced. Cash is ¥2.1B. Credit lines are ¥1.0B and ¥0.5B, with ¥0.6B drawn. The warrant would bring ¥1.07B.
- One line needs cash of at least 1.2 times loans and net assets of ¥0.5B or more. Both are met. The memo omits this. Fix: add it.

**14. The 1,000 contract sites have the wrong link. ERROR, small.**
- The memo links the November question-and-answer paper. The figure is not there. It is in the [H1 results](https://www2.jpx.co.jp/disc/77770/140120261210594446.pdf). The November paper says about 90 contracts, and that a contract does not promise sales. Effect: ¥0.

**15. The $450 is at the top of the published range. PRESENTATION.**
- A [2024 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC11294863/) puts the gel at $300 to $450 for 2.4 mL, with no country given. No US price turned up.
- Only price times cases is tied to sales, so a lower price means more cases, and the value does not move today. But the memo's 25% share of suitable cases would be about 37% at $300. Less room would be left.
- Fix: show the share of cases at $300 and $450.

## Your eight points in short

1. **US sales:** high but not wild. See 6, 7 and 15.
2. **Prevention:** evidence is worse than the memo says. US share unknown. Italy was 77%. See 8 and 9.
3. **Bear and losing half:** the rule was followed. I would use a bear near ¥170 and about 20%. See 4 and 5.
4. **Odds:** 25% can stand. The list has two false starts, and the marking rule was not kept. See 11 and 12.
5. **Cash:** new shares are not needed in any case. See 3 and 13.
6. **Multiple, margin, tax, yen:** 4.51 is by the rule but rich (see 2). Base margin is 20% in FY32, against 17% in the company's FY29 plan. Tax after losses is right, and no old losses at all costs only ¥9. A yen 10% stronger costs about ¥50 and gives Start buying. That is more than a 15% cut in use per hospital (¥31).
7. **Rivals and MIT:** I found no cleared copy in the [FDA list for this class](https://api.fda.gov/device/510k.json?search=product_code:QAU&limit=100) (updated 14 December 2026). A new Hemospray was cleared on 2 June 2026 (K253302), and the memo does not mention it. The MIT license is still a listed material contract. No rate or end date is given in the annual report. Any fee is already in reported costs, so it is not a hidden charge. If it ends with the patents, that is a small gain.
8. **Frontier list:** no. See below.

## Key inputs checked at the source

| Input | Source figure | Model | Match |
|---|---|---|---|
| H1 sales, JPY M | 6,712 ([H1, 10 Dec 2026](https://www2.jpx.co.jp/disc/77770/140120261210594446.pdf)) | 6,712 | Yes |
| H1 US sales | 4,525, +75.1% (same) | 4,525 | Yes |
| H1 Europe / Japan | 1,192 / 567 (same) | same | Yes |
| H1 operating profit | 1,230 (same) | 1,231 | Yes, rounding |
| Cash / bank loans | 2,111 / 600 (same) | same | Yes |
| Stock on hand | 4,437.7 (same) | 4,438 | Yes |
| Cash from operations | -648 (same) | -649 | Yes, rounding |
| Shares | 127,998,181 less 246 (same) | 128.0M | Yes |
| Plan sales FY27 / 28 / 29 | 13,422 / 16,143 / 18,792 ([plan, 30 Jul 2026](https://www2.jpx.co.jp/disc/77770/140120260730502859.pdf)) | same | Yes |
| Plan US sales FY27 / FY29 | 8,590 / 12,666 (same) | same | Yes |
| Tax value of old losses | 5,382 ([annual report](https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100YR3G.pdf)) | 5,382 | Yes |
| Euro in dollars and yen | 1.0695 / 173.21 ([ECB, 24 Dec 2026](https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml)) | 161.95 yen a dollar | Yes |
| German trial | 14 of 120, 7 of 112 ([paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC12611798/)) | same | Yes |
| UK trial end date | 8 Dec 2024 ([WHO copy](https://trialsearch.who.int/Trial2.aspx?TrialID=ISRCTN14491102)) | 2024 | Yes |
| Contract sites | not in the linked paper | about 1,000 | Wrong link |

## My value, worked out outside the workbook

I wrote my own yearly model in plain Python. I typed the case inputs in. It uses no project code. With the memo's inputs it gives ¥103 / ¥384 / ¥838 and ¥399, against ¥102 / ¥380 / ¥835 and ¥397. So the workbook's arithmetic holds.

| One step on top of another | Bear | Base | Bull | Weighted | Start range |
|---|---|---|---|---|---|
| Memo's inputs in my model | 103 | 384 | 838 | 399 | 347 to 503 |
| 1. Fewer hospitals join from FY28 (base) | 103 | 352 | 838 | 386 | 336 to 487 |
| 2. Sale multiples of 3.9 (base) and 5.3 (bull) | 103 | 333 | 789 | 366 | 321 to 457 |
| 3. No needless share sales in base and bull | 103 | 350 | 822 | 382 | 330 to 484 |
| 4. Bear's 2032 price at half of today's | 81 | 350 | 822 | **374** | **325 to 473** |

I kept the odds at 35 / 40 / 25 and the rate at 11%. Changes 1, 2 and 4 are my judgment, not corrections. The guide's formula multiples with my other three changes give ¥397 and ¥342 to ¥507. That is again right on the line.

## What flips the word

Values are from the workbook's own tests unless marked "mine".

| Change | Value | Word |
|---|---|---|
| As it stands | 397 | Buy more by ¥3 |
| Bear at half of today's price (mine) | 391 | Start buying |
| Old tax losses worth nothing | 388 | Start buying |
| Stock stays at 35% of sales | 385 | Start buying |
| Base multiple at the peers' 3.8 (mine) | 386 | Start buying |
| Company's plan from FY28 | 360 | Start buying |
| Yen 10% stronger | 347 | Start buying |
| Odds 45 / 40 / 15 | 323 | Start buying |
| Cash flows only | 289 | Watch |
| No needless share sales | 418 | Buy more |
| Odds 30 / 35 / 35 | 456 | Buy more |

From my own ¥374, bull odds of 30% taken from the base give ¥398 and Buy more by ¥3. Bull odds of 20% give ¥337 and Start buying. Nothing I tried gives Avoid.

## Past mistakes, line by line

- One price path per case: kept. Shares are sold near each case's own path.
- Best route open to the board: kept. The bear cuts cost and research. A sale of the company is not tested.
- Base rates with losers: kept. The merger marks are missing (11).
- Peers: nine, enough. Fast growers and slow growers are mixed.
- Past pace beside future pace: partly. The memo gives no like product beside the hospital forecast.
- Advances owed back: none found.
- Payer price: no US price. The clip is named as the cheaper rival.
- Flip table: good. It lacks the "own" test at the Watch edge, no needless share sales, and the list's own odds.
- Sell trigger: I found no plain sell trigger in the memo. Add one, such as US sales under $14M in a quarter, or orders per site falling.
- Typed numbers: those I checked match the model.
- Big idea: zero in the value, so it does not decide the word.

## Does it belong on the frontier list?

**No, not on today's evidence.** The memo's own bull has sales 4.3 times today's in ten years and a share price 7.3 times. Today's US use tops out near $300M by the memo's sum. The two ideas that could be far bigger are gut healing and drug delivery. Both have only small, early studies. Keep it as an ordinary small-company holding. Look again if there is a controlled healing trial, a US filing with a date, or disclosed terms on the drug-delivery work.

## What I could not check

- I read the US study and the Italian registry through Europe PMC's copy, not the journal page.
- The main UK registry page (503 error), any US price, the US split between treating and preventing, the MIT rate, terms with PURMX, and the nine peer pages.

**Would I sign it: yes if** the word is changed to Start buying, or the headline says it is a tie; the US study and the drug-delivery work are added; and the plan record is shown at constant currency.
