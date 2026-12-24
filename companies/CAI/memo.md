# Caris Life Sciences (CAI): a frontier business, a little too dear

> **Verdict: WATCH at {{price:px2}}.** Start buying at **{{ZN('start')}}** and buy more at **{{ZN('more')}}**, counting my {{FR('me'):p}} odds that one blood draw becomes the normal way to find cancer early. Wait for the December quarter results, due in late February or early March. Confidence: medium that the price is a little high, low on the exact value, because two numbers decide it (the price per test and future costs) and Caris explains neither well. Prices as of {{date:d}}.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| Value per share today | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} | {{V('val','W'):px}} |
| Against price | {{V('UP','Bear'):pp}} | {{V('UP','Base'):pp}} | {{V('UP','Bull'):pp}} | {{V('UP','W'):pp}} |
| Share price in 5 years | {{V('p5','Bear'):px}} | {{V('p5','Base'):px}} | {{V('p5','Bull'):px}} | {{V('p5','W'):px}} |
| Yearly return, 5 years | {{V('irr5','Bear'):p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return, 10 years | {{V('irr10','Bear'):p}} | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

**How exact is this?** Not very. Changing one assumption at a time moves the weighted value between about $10 and $15. With every choice made kindly to Caris it reaches about $18.

**Why watch and not buy?** The price is {{price/ZV('start',2)-1:p}} above the top of my range. The weighted return is about {{V('irr5','W'):p}} a year, against 4.9% on a five-year Treasury bond, and the plain average of the three returns is about {{V('irr5avg','W'):p}}. There is a {{V('prob','Bear'):p}} chance of losing about 70% over five years. The next results can move the range either way. If cases grow five points a year faster than I assume, it becomes about $14 to $19, which includes today's price. If the new blood test rate fails, it becomes about $11 to $14.

The market values the company at about {{mktcap:m}}, or {{ev:m}} after its net cash. I count {{shares:n1}}M shares, with options and stock units by the accounting method. Counting every award in full gives 300.4M.

{{BUYZONE}}

## The case in five points

1. **The science is strong.** Caris reads nearly all the genes, and which ones are active, in each tumour sample. Many rivals read a list of a few hundred. It holds 1.2 million tumour profiles, which are hard to copy.
2. **Growth is good but not the best.** Cases rose 21% in the September quarter. Tempus grew 32%, Guardant 58% and Natera 61% in cancer tests. Caris guides to 23% for the December quarter.
3. **The price per test is rising far more slowly than the company says.** It reports a 19% rise in a year. Following the same tests over time, I get 0% to 7%. I use about 4%.
4. **Profit is close to zero once you clean it.** Reported EBITDA was $232M over the last four quarters. About $141M of that was late payment for older tests, and $70M of stock pay was left out. What remains is about $21M.
5. **Four things could hurt at once.** A Justice Department case with no reserve, an unconfirmed theft of patient data, a very high test price that can be cut, and 25M of the founder's shares pledged for personal loans.

![Value per share by scenario against today's price](charts/value.png){4.4}

## The two numbers that need cleaning

**First, EBITDA.** These are the company's own figures, less two items.

| US$ millions | Q4 2025 | Q1 2026 | Q2 2026 | Q3 2026 | Four quarters |
|---|---|---|---|---|---|
| EBITDA as the company reports it | 106 | 26 | 56 | 44 | 232 |
| Less payments for tests done in earlier quarters | -90 | -10 | -24 | -17 | -141 |
| Less stock pay | -13 | -16 | -22 | -18 | -70 |
| **EBITDA on own tests, after stock pay** | **3** | **0** | **10** | **9** | **21** |
| Less capital spending | -5 | -10 | -22 | -17 | -55 |

Payments for older tests are real cash. Insurers pay late, and Caris books the extra when it arrives. But they do not repeat once the estimates catch up, and the company guides to none in the December quarter. I give them their own line. It brings in {{R('older','Base','FY27'):m}} in FY27 and fades to nothing by FY31. The good news in the table is the direction: the last two quarters are better than the two before.

**Second, the price per test.** The 19% compares two estimates, $3,335 a year ago and $3,992 now. The first was too low. Tests done in 2025 were first booked at $3,678 each. Adding the $46M collected on older tests in 2026 lifts that to as much as $3,910. Tests done in the first nine months of 2026 are booked at $3,917. So the like-for-like rise is between 0% and 7%. Later payments on 2026 tests could still add to it.

There is a stricter test and a kinder one. Since Caris raised its estimates in late 2025, the price has gone up 9.5% in three quarters. Part of that is more tests moving to MI Cancer Seek, for which Medicare pays $8,455. That move is about three quarters done. If I took the full 19% as real and made prices 10% higher from 2027, my base value would be about $16, still below the price.

## Where I differ from the market, and why the market may be right

**On sales, I hardly differ.** I have ${{R('rev','Base','FY27'):n}}M for FY27 against consensus of $1,254M, and ${{R('rev','Base','FY30'):n}}M for FY30 against $1,901M.

**On profit, I am lower in the near years.** I have EBITDA after stock pay of {{R('ebitda','Base','FY27'):m}} for FY27 against about $140M, and {{R('ebitda','Base','FY28'):m}} for FY28 against $191M. By FY30 the gap closes: {{R('ebitda','Base','FY30'):m}} against $236M. I assume costs keep rising with the sales team, which grew from 270 to 325 people between March and September. Matching analyst costs would lift my weighted value by only about $0.60.

**The real gap is what that profit is worth.** The average analyst target is $30 and the lowest is $18. Guardant and Natera fetch 15 to 19 times sales today, but they grow about 40% a year. By 2031 I have Caris growing 10% in the base case and 16% in the bull case, so I compare it with companies that grow like that now. All EBITDA figures here are after stock pay.

| | Growth | EBITDA margin | EV / sales | EV / EBITDA |
|---|---|---|---|---|
| **My base case, 2031** | 10% | {{R('ebitda','Base','FY31')/R('rev','Base','FY31'):p}} | {{ZV('sBase',1):x}} | {{14*R('ebitda_adj','Base','FY31')/R('ebitda','Base','FY31'):x}} |
| Quest and Labcorp | 6% to 9% | 16% to 20% | 2.6x to 3.0x | 15x to 16x |
| NeoGenomics | 11% | 3% | 3.4x | n/m |
| **My bull case, 2031** | 16% | {{R('ebitda','Bull','FY31')/R('rev','Bull','FY31'):p}} | {{ZV('sBull',1):x}} | {{21*R('ebitda_adj','Bull','FY31')/R('ebitda','Bull','FY31'):x}} |
| Veracyte | 18% | 19% | 4.3x | 22.9x |
| Agilent | 9% | 30% | 7.1x | 24.0x |

My base multiple is a little above the big labs on profit, because Caris would still be widening its margin. My bull multiple is above Veracyte's.

**Why the market may be right.**

- Caris sells at {{C('EV / sales'):x}} sales, against {{C('EV / sales','peer'):x}} for the middle peer. It made a net profit over the last four quarters. Tempus, Guardant and Natera did not.
- Abbott paid roughly 7 times sales for Exact Sciences in March. The same multiple here would be about $27 a share. A buyer is unlikely while the founder holds 43.9%.
- Blood tests grew 67% in the quarter by my count. If total cases grow five points a year faster than I assume to FY31, the base value is about $19.

**What the price assumes.** At a 17% operating margin, sales must grow {{REV(2)['g']:p}} a year for ten years to reach {{REV(2)['rev']:m}}. Leaving out payments for older tests, that is about 18%. My base case grows about 10% a year and my bull case about 16%. I checked how often this happens. Of 119 US companies this size that had just grown 25% or more a year, 17 grew 10% a year over the next ten years and 9 grew 16%. Many of the others were taken over or stopped filing.

## If the future arrives: one blood draw that finds cancer early

Suppose a yearly blood draw becomes as normal as a cholesterol test. The US has 110 million people aged 50 to 79. If 30% are tested each year and Caris wins 30% of them, it runs 10 million screening tests at about $509, the rate the new Medicare law points to. It then chooses and tracks treatment for those who have cancer, and sells the data behind new cancer drugs. Sales reach {{FR('rev'):m}} at a {{FR('mg'):p}} margin.

| If it happens | |
|---|---|
| Share price in 2036 | {{FR('px'):px}} |
| Times your money | {{FR('x'):x}} |
| Return a year | {{FR('ret'):p}} |
| Growth needed a year, for ten years | {{FR('gr'):p}} |
| Worth today | {{FR('pv'):px}} |
| Chance the current price needs | {{FR('odds'):p}} |

**This is the part that fits your search best.** The price needs about a {{FR('odds'):p}} chance of it. I give it about {{FR('me'):p}}, which lifts the weighted value from {{V('val','W'):px}} to {{FR('vme'):px}}, the middle of my start range. At 5% the value is {{FR('v5'):px}}. At 10% it is {{FR('v10'):px}}, about today's price.

**Why so low?** None of the 119 fast growers grew this fast for another ten years. And Caris is behind in this race.

- GRAIL won the first US approval for a many-cancer blood test on 15 December. It then cut its price from $949 to $799. It sells about 56,000 tests a quarter. Caris charges $3,500 and gives no volume.
- The Caris test, Detect, looks better at the early stage. It found 57% of stage I cancers in known patients. But the false alarm rate for people with no symptoms rests on only 141 people. Among people with benign or high-risk conditions, about 4 in 100 had a false alarm.
- Caris has no FDA filing planned. The new Medicare benefit starts in 2028, needs FDA approval, and covers people up to age 68 in its first year.
- In December Caris announced a ten-year study of a million people, who would pay $999 a test themselves. I found no named funder. I assume only about {{R('dt_n','Base','FY31'):n}},000 screening tests of any kind in 2031.

**What would raise my odds in two to three years:** a large trial of healthy people that repeats the early result (first reading due early 2027), an FDA filing, a cost per test below $500, and data sales that approach those of Tempus, which sells $108M a quarter. Caris sold $13M of all pharma work last quarter.

![Growth needed to justify today's price at different final margins](charts/reverse.png){3.7}

## The business

Caris tests tumours so that doctors can choose a treatment. Insurers and Medicare pay per case.

| Product | Q3 2026 | FY31, base | What to know |
|---|---|---|---|
| Tissue tests (MI Profile) | {{HQ('Revenue: Tissue tests','2026-09-30'):m}} | {{R('rev_tissue','Base','FY31'):m}} | About 48,900 cases, up 13%. Medicare pays $8,455 for the newest version, against $5,000 for the next best paid rivals |
| Blood tests (Caris Assure) | {{HQ('Revenue: Blood tests for treatment choice','2026-09-30'):m}} | {{R('rev_blood','Base','FY31'):m}} | About 12,600 cases, up 67%. Guardant runs 117,000 cancer tests a quarter |
| Pharma services and data | {{HQ('Revenue: Pharma services and data','2026-09-30'):m}} | {{R('rev_pharma','Base','FY31'):m}} | Lumpy, from $5M to $35M a quarter. Long contracts still to deliver total only $11M |
| Relapse and screening tests | none yet | {{R('rev_new','Base','FY31'):m}} | Relapse test planned for December. I found no launch notice |
| Payments for older tests | {{HQ('Revenue: Payments for older tests','2026-09-30'):m}} | none | Fades out |

The tissue and blood split is partly my estimate. Caris stopped giving it by price in the second quarter. From January it will report total cases only, so outsiders will see less just as the mix matters more.

**The January rate rise is not final.** Medicare's preliminary rate for the blood test is $5,250 from 1 January, up from $3,649. I could not find a final list. If every insurer followed, it would be worth about $54M a year at today's volume. If only Medicare paid it, about $20M. My base case reaches a bit over half of the full rise in 2028. Without any rise, my base value falls from {{V('val','Base'):px}} to about $8.70.

**Rivals.** Tempus and Foundation Medicine lead in tissue, Guardant in blood, Natera in relapse testing. Natera ran about 316,000 relapse tests in the quarter at about $1,290 each. Management says only about 35% of patients who could use treatment-choice tests get one, so there is room for several.

**Management.** David Halbert founded the company, holds 43.9% and has built and sold two healthcare companies before. The weak points are the pledge of 25M of those shares, worth about $430M, and accounting controls. A material weakness found in the 2024 audit was still open in September.

## Growth, margins and cash

![Revenue by product in the base case](charts/revenue.png){4.2}

| Base case | FY25 actual | FY26 | FY27 | FY28 | FY31 | FY36 |
|---|---|---|---|---|---|---|
| Revenue | {{HA('Total revenue','2025-12-31'):m}} | {{R('rev','Base','FY26'):m}} | {{R('rev','Base','FY27'):m}} | {{R('rev','Base','FY28'):m}} | {{R('rev','Base','FY31'):m}} | {{R('rev','Base','FY36'):m}} |
| of which older tests | {{HA('Revenue: Payments for older tests','2025-12-31'):m}} | {{R('rev_older','Base','FY26'):m}} | {{R('rev_older','Base','FY27'):m}} | {{R('rev_older','Base','FY28'):m}} | none | none |
| Gross margin | {{HA('Gross profit','2025-12-31')/HA('Total revenue','2025-12-31'):p}} | {{R('gp','Base','FY26')/R('rev','Base','FY26'):p}} | {{R('gp','Base','FY27')/R('rev','Base','FY27'):p}} | {{R('gp','Base','FY28')/R('rev','Base','FY28'):p}} | {{R('gp','Base','FY31')/R('rev','Base','FY31'):p}} | {{R('gp','Base','FY36')/R('rev','Base','FY36'):p}} |
| Operating margin | {{HA('Operating income','2025-12-31')/HA('Total revenue','2025-12-31'):p}} | {{R('ebit','Base','FY26')/R('rev','Base','FY26'):p}} | {{R('ebit','Base','FY27')/R('rev','Base','FY27'):p}} | {{R('ebit','Base','FY28')/R('rev','Base','FY28'):p}} | {{R('ebit','Base','FY31')/R('rev','Base','FY31'):p}} | {{R('ebit','Base','FY36')/R('rev','Base','FY36'):p}} |
| EBITDA before stock pay | {{HA('EBITDA before stock comp','2025-12-31'):m}} | {{R('ebitda_adj','Base','FY26'):m}} | {{R('ebitda_adj','Base','FY27'):m}} | {{R('ebitda_adj','Base','FY28'):m}} | {{R('ebitda_adj','Base','FY31'):m}} | {{R('ebitda_adj','Base','FY36'):m}} |
| Free cash flow | {{HA('Free cash flow (CFO less capex)','2025-12-31'):m}} | {{R('fcf','Base','FY26'):m}} | {{R('fcf','Base','FY27'):m}} | {{R('fcf','Base','FY28'):m}} | {{R('fcf','Base','FY31'):m}} | {{R('fcf','Base','FY36'):m}} |

The FY25 figure for older tests counts money for tests done before that year. FY26 counts by quarter, which gives a larger number.

- **Costs rise almost as fast as gross profit.** In the September quarter, gross profit without older tests was about $56M higher than a year before. Running costs were $48M higher. I keep about a quarter of new sales as EBITDA before stock pay to FY31.
- **The final margin is a judgment.** I use {{K('tm'):p}} after stock pay. Exact Sciences, the largest cancer screening company, still made an operating loss on $3.2B of sales in 2025. Quest and Labcorp earn 16% to 20% before depreciation.
- **Cash is sound.** Caris holds {{HQ('Cash, restricted cash and marketable securities','2026-09-30'):m}} against a $400M loan at 8.7%, due in April 2031, with interest only until then. It must keep $50M of cash. A change of control is a default.
- **Last quarter burned {{abs(HQ('Free cash flow (CFO less capex)','2026-09-30')):m}}.** Supplies have more than doubled this year, to {{HQ('Inventory','2026-09-30'):m}}. Management plans no further build by year end.
- **Tax losses help.** About $1.3B of federal losses shelter profit into FY34. Most can cover only 80% of income. The company's ownership check stops at December 2024, before the 2025 listing. Losing them all costs about $0.40 a share.

![Free cash flow and net cash by scenario](charts/cash.png){4.2}

## Valuation and scenarios

I weight a ten-year cash flow model, followed by ten years of fading growth, equally with a sale at the end of 2031. Stock pay counts as a real cost. For the base case the first gives {{V('dcf','Base'):px}} and the second {{V('pvexit','Base'):px}}. As a cross-check, a simple sum of the parts at the sales multiples of similar companies gives about $9, $16 and $27 for low, middle and high multiples. The discount rate is {{K('wacc'):p1}}, about 5.5 points over the ten-year Treasury.

| | What happens | Revenue FY31 | EBITDA before stock pay FY31 |
|---|---|---|---|
| Bear ({{V('prob','Bear'):p}}) | The data theft proves true and some hospitals leave. Insurers cut the tissue price by about a quarter by 2031. The new blood rate does not stick. Legal costs reach $109M. The founder's lenders sell | {{R('rev','Bear','FY31'):m}} | {{R('ebitda_adj','Bear','FY31'):m}} |
| Base ({{V('prob','Base'):p}}) | Management delivers on time. The December guide is met, cases grow 18% in 2027 and Medicare pays $5,250 for blood. New tests stay small | {{R('rev','Base','FY31'):m}} | {{R('ebitda_adj','Base','FY31'):m}} |
| Bull ({{V('prob','Bull'):p}}) | All insurers follow the blood rate, the relapse test wins customers, drug firms buy the data and screening sells {{R('dt_n','Bull','FY31'):n}},000 tests a year by 2031 | {{R('rev','Bull','FY31'):m}} | {{R('ebitda_adj','Bull','FY31'):m}} |

**Why these odds.** My rough chances by 2031 are 25% for a hard cut to the tissue rate, 25% for the blood rate failing, 20% for a confirmed theft that costs customers and 15% for a large settlement. At least one happens about 60% of the time, and two or more about 20%. I add 15 points for plain failure with no shock: slower growth while costs keep rising. That gives {{V('prob','Bear'):p}}. The bull case needs growth that 9 of 119 similar companies reached, so {{V('prob','Bull'):p}} is generous. If you think I am too gloomy, 25% bear and 25% bull gives {{.25*V('val','Bear')+.5*V('val','Base')+.25*V('val','Bull'):px}}.

**What moves the answer.** This table changes the base case only, unless it says otherwise.

| Change | Base value | Weighted value | Start buying |
|---|---|---|---|
| As built | {{V('val','Base'):px}} | {{V('val','W'):px}} | {{ZN('start')}} |
| Tissue price grows 2 points a year faster | $15.40 | $13.90 | $13 to $17 |
| Tissue price falls 2 points a year instead | $8.40 | $10.80 | $10 to $14 |
| No rise in the blood price | $8.70 | $10.90 | $11 to $14 |
| Cases grow 5 points a year faster to FY31 | $18.70 | $15.40 | $14 to $19 |
| Selling, admin and research costs 10% lower by FY30 | $14.10 | $13.30 | $13 to $17 |
| My 2031 multiples 18x base and 25x bull | $13.20 | $13.50 | $13 to $17 |
| Discount rate 9%, all cases | $13.70 | $14.20 | $13 to $17 |
| Justice Department settlement of $300M | $11.10 | $12.00 | $11 to $15 |

## Catalysts and entry

- **Any day:** the final Medicare rate list for 2027, and any company statement on the data theft claim.
- **January 2027:** early volume figures. The test is 65,000 cases in the December quarter.
- **Late February or early March:** December results and the 2027 guide. This is the first quarter meant to be free of payments for older tests, so the price per test will show plainly.
- **About March:** the annual report, with the first formal opinion on accounting controls, and the first reading of the large screening trial.

**Chart.** The stock is {{abs(T['dd_high']):p}} below its October high and {{abs(T['price']/T['sma200']-1):p}} below its 200-day average. It fell 22% on the day of the November guide and a further 24% in the week of the theft claim. The May low of $14.19 sits inside my start-buying range, so a return to it would be a chance to buy if the facts hold.

## Main risks to owning it

- **One very high price.** $8,455 is almost 70% above the next best paid cancer test. Under a bill Congress has passed, Medicare could cut lab prices by up to 15% a year from 2028 to 2030. Caris expects no cut to its own tests before 2029.
- **The Justice Department.** It asked in March 2025 for records on billing dates. Caris paid $2.9M in 2022 for claims before 2018. Genomic Health paid $32.5M over the same rule. The law allows triple damages. No range is disclosed, so the $15M in my base case and the $60M in my bear case are placeholders.
- **The data theft claim.** A criminal group listed about 25 million records on 17 November, and two class actions followed. Caris has not confirmed a breach in any filing I found. 23andMe settled for about $47M over 6.9 million people.
- **The founder's loans.** A forced sale would add 25M shares to a market that trades about 4M a day.

**It is 2030 and the stock is down about 70%. What happened?** The theft was real, and hospital groups moved new patients to Tempus. Insurers stopped paying almost twice the going rate for tissue tests. Sales peaked at {{R('rev','Bear','FY28'):m}} in FY28 and fell to {{R('rev','Bear','FY30'):m}} in FY30. Gross margin dropped from {{R('gp','Bear','FY28')/R('rev','Bear','FY28'):p}} to {{R('gp','Bear','FY30')/R('rev','Bear','FY30'):p}}. Management cut costs hard, but gross profit fell faster.

**What would make me change my mind (up).** Cases growing 23% or more through 2027, with a price per case above $4,250 and no help from older tests. I assume 18% and about $4,140. EBITDA after stock pay, without older payments, above $35M by the June quarter. I expect about $18M. A final $5,250 rate that commercial insurers follow.

**What I would sell on, if I owned it.** Case growth below 12% for two quarters. A price per case that falls while the company stops explaining the mix. A confirmed theft with hospitals leaving. Any sale of the pledged shares.

## What I could not verify

- **The final 2027 rate for the blood test.** The Medicare file was not posted when I checked.
- **Any settlement figure or breach finding.** Both costs in my model are placeholders.
- **Costs by product.** Caris gives one average cost per case. My split between tissue and blood, and the cost of the new tests, are guesses.
- **Company comments from calls.** They come from third-party transcripts. So does the $90M of older payments in Q4 2025.
- **The text of the screening law as signed.** I used a summary of the bill.

_(Sources for every figure are in the Sources and Inputs tabs of model.xlsx and in data/research.md. This is research, not personal financial advice.)_
