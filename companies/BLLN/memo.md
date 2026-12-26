# BillionToOne (BLLN): fast and profitable, but still a little too dear

> **Verdict: WATCH at {{price:px2}}. Do not buy yet.** Start buying at **{{ZN('start')}}** and buy more at **{{ZN('more')}}**. My weighted value is {{V('val','W'):px}}. The price is only {{price/ZV('start',2)-1:p}} above the top of my range. **The word rests on the new sale multiples.** With what listed labs fetch today, my old measure, it would be Avoid, by about $1. A slightly milder bear would make it Start buying. The stricter test below says Watch. No big idea is counted. Prices are the close of {{date:d}}.

**What changed on 26 December 2026.** Before: Watch, value $62, start range $55 to $77. The 2031 sale multiples now follow past companies with the same growth and margins, times {{R('z_ratio_x','Base','FY26'):n2}} because listed labs sell a little above that: {{ZV('sBear',1):n2}} times sales in bear (was 1.50), {{ZV('sBase',1):n2}} in base (4.00) and {{ZV('sBull',1):n2}} in bull (7.30), and it adds about $13. Each case also sells new shares, 1.2 times the count by 2031, which takes off $0.50. **Last, I tested the bear** and took out two losses that no fact supports, which adds $0.35. The strict test went from Avoid to Watch.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| Value per share today | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} | {{V('val','W'):px}} |
| Against price | {{V('UP','Bear'):pp}} | {{V('UP','Base'):pp}} | {{V('UP','Bull'):pp}} | {{V('UP','W'):pp}} |
| Share price in 5 years | {{V('p5','Bear'):px}} | {{V('p5','Base'):px}} | {{V('p5','Bull'):px}} | {{V('p5','W'):px}} |
| Yearly return, 5 years | {{V('irr5','Bear'):p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return, 10 years | {{V('irr10','Bear'):p}} | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

**How sure is this?** I am fairly sure the price is above fair value, but not by how much. Fair changes to one input give a weighted value from about $57 to $87. Bull odds of 24% would give Start buying, and 10% Avoid. I use {{V('prob','Bull'):p}}. {{HALF}}

{{BUYZONE}}

## The case in five points

1. **Growth is real.** Sales were {{HQ('Total revenue','2026-09-30'):m}} in the September quarter, up 47% in a year. It makes money, unlike Natera, Guardant and Tempus.
2. **The clean profit is thin.** Operating profit was $45M over four quarters. Of that, $28M was money won late for old tests. Without it the margin is {{R('z_own_m','Base','FY26'):p}}, not 10%.
3. **The main market has a ceiling.** About 85% of sales come from blood tests in pregnancy. There are 3.6 million US births a year. If every one of them took both tests at today's price, the whole market would be about ${{R('z_pool','Base','FY26'):n1}}B.
4. **Cancer tests must carry the next leg.** They are 14% of sales, almost doubled in a year, and earn a lower margin.
5. **Three risks are hard to size:** a short seller's Medicaid claims, a patent suit by Illumina, and slower payment by insurers.

![Value per share by scenario against today's price](charts/value.png){4.2}

## Where I differ from the market

**On sales I agree.** I have {{R('rev','Base','FY27'):m}} for 2027, and analysts have $589M. For 2030 I have ${{R('rev','Base','FY30')/1000:n2}}B, and they have $1.03B.

**On profit I am lower.** I have earnings per share of {{R('eps','Base','FY27'):px}} for 2027 against $1.10, and {{R('eps','Base','FY30'):px}} for 2030 against $2.97. I charge legal costs and a royalty at its odds. The company says it will "invest more in 2027". From 2027 to 2030 my base case turns 28 cents of each new dollar of sales into operating profit. Listed labs of this size managed 24 cents in the middle.

**The larger gap is the price of that profit.** Today's price is {{price/2.965:n}} times what analysts expect it to earn in 2030. Their average target is $127.

**What the price assumes.** At a 20% operating margin, sales must grow {{REV(2)['g']:p}} a year for ten years. At 25% it is {{REV(3)['g']:p}}, and at 30% it is {{REV(4)['g']:p}}. My base case has {{R('z_g10_base','Base','FY26'):p}} and my bull case {{R('z_g10_bull','Base','FY26'):p}}. So the price needs growth much nearer my bull case than my base case. Three listed test labs grew 20% or more a year for ten years from sales above $100M: Natera (28%, still with a loss), Myriad (21%, with a gene patent) and Bio-Reference (21%, with an 11% margin). All three started smaller than BillionToOne is now.

**Why the market may be right.**

- The company has beaten its own plans. It projected $220M for 2025 and sold $305M.
- The company says its single-gene test is paid only about 20% of the time. If payers covered everything, it says the price per test would rise from about $500 to $800 or more.
- Health systems are 60% of the pregnancy market, and it has won only about four. More than 20 are in talks.
- Abbott paid about 7.7 times sales for Exact Sciences. If a buyer paid that here in 2031 in my base case, today's price would be inside my range.

## Is this a frontier company?

**Only in part.** The method is new: it counts single DNA molecules in blood. But most sales come from a limited market whose prices are set by insurers and states. In cancer, larger rivals lead.

**It passes your growth test.** In the bull case sales grow {{R('z_g5_bull','Base','FY26'):p}} a year for five years and {{R('z_g10_bull','Base','FY26'):p}} for ten. In the base case they grow {{R('z_g5_base','Base','FY26'):p}} and {{R('z_g10_base','Base','FY26'):p}}.

**I tested a big idea and left it out.** In it, the company tests 30% of pregnancies, follows as many cancer patients as Natera does today, and sells a yearly test that finds cancer early. Sales reach {{R('z_idea_rev','Base','FY26'):m}} in 2036. That would be worth {{R('z_idea_pv','Base','FY26'):px}} a share today, {{R('z_idea_x','Base','FY26'):x}} my bull case. I ask for 1.5 times, so it is too small. Early detection has no product, trial or price yet, though the company's five-year plan includes money for research. Everything else in the idea is already in my bull case.

At 5%, taken from the bull odds, my start-buying range would be $68 to $97, which just includes today's price. I set the bar of 1.5 times before the first run, so I do not count it.

## The business

| Product | Q3 2026 | 2027, base | 2031, base | What to know |
|---|---|---|---|---|
| Pregnancy tests (Unity) | {{HQ('Revenue: Pregnancy tests','2026-09-30'):m}} | {{R('rev_pre','Base','FY27'):m}} | {{R('rev_pre','Base','FY31'):m}} | About 187,000 tests at about $517. Gross margin about 75% |
| Cancer: choosing and following treatment | {{HQ('Revenue: Cancer: treatment choice and response','2026-09-30'):m}} | {{R('rev_onc','Base','FY27'):m}} | {{R('rev_onc','Base','FY31'):m}} | About 19,000 tests at about $898. Gross margin about 45% |
| Leftover cancer (Clear) | none | {{R('rev_mrd','Base','FY27'):m}} | {{R('rev_mrd','Base','FY31'):m}} | On sale since 15 December 2026. No insurer covers it yet |
| Trial work | {{HQ('Revenue: Trial work and other','2026-09-30'):m}} | {{R('rev_oth','Base','FY27'):m}} | {{R('rev_oth','Base','FY31'):m}} | |
| Late money for old tests | {{HQ('Revenue: Late money for old tests','2026-09-30'):m}} | {{R('rev_late','Base','FY27'):m}} | none | Has no cost beside it. I never grow it |

**The split of tests is not published.** The company gives only the total of 206,000. One analyst spoke of "about 190,000" pregnancy tests, and nobody confirmed it. The company said special Medicare status could "literally triple" the price of its Select cancer test. That points to 15,000 to 22,000 cancer tests. I use 19,000. More tests on the same sales mean a lower price per test, about $898 and not $1,066. Growth in tests stays the same, and prices close half of that gap by 2031. Today's 45% cancer margin holds in every split. With 14,000 tests my weighted value is $64 (Watch). With 22,000 it is $80 (Start buying).

**Pregnancy tests against births.** The company assumes two tests per pregnancy, so 187,000 tests a quarter reach about {{R('z_sh_now','Base','FY26'):p1}} of births. Its "about 20%" is a share of the tests sold today, not of births.

| | Past pace | Base case |
|---|---|---|
| All tests, growth a year (published) | 53% in 2024, 51% in 2025, 25% in Q3 2026 | {{R('tests','Base','FY28')/R('tests','Base','FY27')-1:p}} in 2028, {{R('tests','Base','FY31')/R('tests','Base','FY30')-1:p}} in 2031 |
| Pregnancy tests, growth a year (my split) | 39% at the end of 2025, 20% now | 15% in 2027, 10% in 2028, 5% in 2031 |
| Price per test, no late money | $367 at the end of 2024, $517 now | {{R('pre_p','Base','FY27'):px}} in 2027, {{R('pre_p','Base','FY31'):px}} in 2031 |
| Share of births | 6% at the end of 2024, 10.4% now | {{R('pre_s','Base','FY31'):p}} in 2031, {{R('z_sh_b36','Base','FY26'):p}} in 2036 |

The bull case ends at {{R('z_sh_u36','Base','FY26'):p}} of births. Natera's tests outside cancer equal about 42% of the two-test ceiling, so this is large but possible.

**Rivals.** Natera ran 1.09 million tests last quarter, and it launched its own single-gene test in January 2026. Labcorp is buying Myriad's pregnancy tests for about 1.3 times sales.

## The short seller, Medicaid and slow payment

**Read this with care.** Fuzzy Panda published a report on 18 November 2026. It gains if the shares fall. Everything it says here is an allegation. The company "categorically rejects" the report and says its practices follow the law.

| Alleged | The company says | Public records show |
|---|---|---|
| Tennessee sent the company to its Medicaid fraud unit in 2024 | It rejects the report. It has said nothing on Tennessee itself | I found no case, charge or statement by the state. The annual report says in general words that it gets subpoenas about Medicaid patients. The latest quarterly report says no matter is material |
| It runs too many carrier tests for Medicaid patients | The comparison mixes unlike codes, and many patients were never screened before | In 2024 Medicaid paid for 82 carrier tests per 100 chromosome tests here, against 58 at Natera and 59 at Myriad. The gap is real, but smaller than alleged. It does not show wrongdoing |
| A state paper calls an allegation of fraud "credible" | It rejects the report | I found no public case. If a state does find that, a federal rule (42 CFR 455.23) makes it suspend Medicaid payments for a time, in whole or part, unless it has good cause not to. I found no record of a suspension here |
| Penalties could pass $1.2B | It rejects the report | This is the author's own estimate. Similar cases cost $9M to $106M |
| Payers are slow to pay | A new payer is still loading billing codes | True. Days to collect went from 38 to 66 in a year |

**How much is at stake?** Medicaid paid at least 25% of 2024 sales. The company does not publish the figure, and I assume {{K('md_s','Base'):p}} of pregnancy sales now. I model one event that moves several lines at once: lost Medicaid payments, a settlement and lawyers. If tests were lost and private insurers followed too, then in the base case it would take away about $164M of sales in 2029 and would cost $154M in settlement and lawyers over four years. The base value would fall from {{V('val','Base'):px}} to $48. **My chance for such an event is about one in five within five years. That is my judgment, not a finding.** It sits only in the bear case, in {{K('md_x','Bear'):p}} of it. The federal rule does not change its size or odds, because the event already takes about half of Medicaid sales for years. But it means cash can stop before anything is proved.

**The fine is not the main risk.** The company holds {{HQ('Cash, restricted cash and marketable securities','2026-09-30'):m}}. Progenity paid about $106M in all to the government and insurers, and closed its pregnancy lab the next year.

**Slow payment.** Receivables are about ${{R('z_ar_x','Base','FY26'):n}}M above what 38 days of sales would give. The company explains more than $10M of that. If all of it were never paid, the lost cash is only about $0.53 a share. But it would also mean the true pregnancy price is about {{R('z_ar_px','Base','FY26'):p}} lower. The base value would then be $59. The company also reports three open weaknesses in its accounting controls, and one of them is too few accounting staff.

## The Illumina suit

Illumina sued over three patents in Delaware on 7 May 2026. The suit names the pregnancy test. The company asked the court to dismiss it on 23 October. There is no ruling. I treat two outcomes apart:

- **A royalty.** I give it {{K('roy_o','Bear'):p}}, {{K('roy_o','Base'):p}} and {{K('roy_o','Bull'):p}} in the bear, base and bull cases, about one in three overall. I assume 5% of pregnancy sales from 2028. I charge it as a cost at those odds. If it were certain in every case, the weighted value would be $68.
- **A ban on sales.** I give it about {{R('z_ban_all','Base','FY26'):p}}: one chance in five that Illumina wins in court, times one in four that a win brings a ban. The company would then be worth about {{R('z_ban_px','Base','FY26'):px}} a share. The record points both ways. Judges banned two rival cancer tests at Natera's request: NeoGenomics in 2024 (the patents were later found invalid) and Invitae, in part, in 2023. A judge refused Illumina a ban on Ariosa's pregnancy test and set a royalty. Ravgen won money, not bans, from Labcorp ($273M) and Natera ($57M).

## Growth, margins and cash

![Revenue by product in the base case](charts/revenue.png){4.2}

| Base case | 2025 actual | 2026 | 2027 | 2028 | 2031 | 2036 |
|---|---|---|---|---|---|---|
| Sales | {{HA('Total revenue','2025-12-31'):m}} | {{R('rev','Base','FY26'):m}} | {{R('rev','Base','FY27'):m}} | {{R('rev','Base','FY28'):m}} | {{R('rev','Base','FY31'):m}} | {{R('rev','Base','FY36'):m}} |
| Gross margin | {{HA('Gross profit','2025-12-31')/HA('Total revenue','2025-12-31'):p}} | {{R('gp','Base','FY26')/R('rev','Base','FY26'):p}} | {{R('gp','Base','FY27')/R('rev','Base','FY27'):p}} | {{R('gp','Base','FY28')/R('rev','Base','FY28'):p}} | {{R('gp','Base','FY31')/R('rev','Base','FY31'):p}} | {{R('gp','Base','FY36')/R('rev','Base','FY36'):p}} |
| Operating margin | {{HA('Operating income','2025-12-31')/HA('Total revenue','2025-12-31'):p}} | {{R('ebit','Base','FY26')/R('rev','Base','FY26'):p}} | {{R('ebit','Base','FY27')/R('rev','Base','FY27'):p}} | {{R('ebit','Base','FY28')/R('rev','Base','FY28'):p}} | {{R('ebit','Base','FY31')/R('rev','Base','FY31'):p}} | {{R('ebit','Base','FY36')/R('rev','Base','FY36'):p}} |
| Earnings per share | n/m | {{R('eps','Base','FY26'):px}} | {{R('eps','Base','FY27'):px}} | {{R('eps','Base','FY28'):px}} | {{R('eps','Base','FY31'):px}} | {{R('eps','Base','FY36'):px}} |
| Free cash flow | {{HA('Free cash flow (CFO less capex)','2025-12-31'):m}} | {{R('fcf','Base','FY26'):m}} | {{R('fcf','Base','FY27'):m}} | {{R('fcf','Base','FY28'):m}} | {{R('fcf','Base','FY31'):m}} | {{R('fcf','Base','FY36'):m}} |

- **Why the margin dips first.** Late money fades and cancer tests with a lower margin grow fastest. A new cancer lab opens in 2027.
- **Why it then rises.** Sales double from 2027 to 2031. Selling costs grow by two thirds. The company aims for 30% or more by product. If the whole company reached 30% by 2031, the base value would be $92, and the signal would be Start buying.
- **My margins are on the kind side.** I have {{R('ebit','Base','FY31')/R('rev','Base','FY31'):p}} in 2031 in base and {{R('ebit','Bull','FY31')/R('rev','Bull','FY31'):p}} in bull. Of similar US companies, 30% and 12% got there; the middle ones earned 9% and 17%. A kind margin now counts twice, in profit and in the sale multiple. At 9% in base the value is $68: still Watch. With 17% in bull too it is $58: Avoid.
- **Stock pay is a cost here.** It was $9.7M last quarter, 8% of sales. The free cash flow line above is before stock pay. My valuation takes it off.
- **Cash is strong.** The only debt is an $80M loan at 8%, due in 2031. It needs no new shares. I count some all the same, because most companies sell them.

![Free cash flow and net cash by scenario](charts/cash.png){4.2}

## Valuation and scenarios

I give equal weight to a ten-year cash flow model and to a sale price in 2031. In base the first gives {{V('dcf','Base'):px}} and the second {{V('pvexit','Base'):px}}. The discount rate is {{K('wacc'):p1}}, about 5.5 points above the ten-year Treasury. I count {{shares:n1}}M shares: both share classes, plus options net of what they pay.

**The 2031 price tag.** It follows 1,864 past prices of US companies outside drugs. It rises with growth, gross margin and operating margin, and explains about a third of the spread. The middle one of 13 listed US labs sells at {{R('z_ratio','Base','FY26'):n2}} times that formula today. About a third of such a gap lasts, so I take {{R('z_ratio_x','Base','FY26'):n2}} times the result in every case. The evidence is thin: labs run from 0.3 (Myriad) to 6.5 (GRAIL). The eight slower labs alone give 0.97 and $71, also Watch. The bear takes 0.8. Base is sold at {{ZV('sBase',1):n2}} times sales, or {{R('z_eb5_base','Base','FY26'):n}} times EBITDA after stock pay. That is dear next to Quest and Labcorp (15 to 16 times, slow growth) and Veracyte (23 times, 18% growth). In 2031 I have sales growing {{R('rev','Base','FY31')/R('rev','Base','FY30')-1:p}}. By those labs base would fetch 4.0 times sales, bear 1.5 and bull 7.3. The value would be $62 and the range $55 to $75: Avoid. 

**The bear is severe.** It ends 2031 at {{V('p5','Bear')/price:p}} of today's price. The worst 35% of past companies that earned money and sold at 8 to 20 times sales kept 62% to 73%. Four things take it lower. Each rests on a fact, but its size is my judgment. Taking one out lifts the bear value by: Illumina suit $3.10, lost Medicaid payments $2.50, settlement $1.40, unpaid receivables $0.30. Without the first or the second alone, the word would be Start buying.

| | What happens | Sales 2031 | Operating profit 2031 |
|---|---|---|---|
| Bear ({{V('prob','Bear'):p}}) | Health systems stay with Labcorp and Natera. Prices slip and some receivables are never paid. In {{K('md_x','Bear'):p}} of these futures the Medicaid event comes too. Cancer tests sell but earn little. Management cuts trials in 2028 | {{R('rev','Bear','FY31'):m}} | {{R('ebit','Bear','FY31'):m}} |
| Base ({{V('prob','Base'):p}}) | Sales come close to what the company talks of for 2027 and match the analysts after that. Medicare covers the Response test in 2027 or 2028. Growth slows as the share of births rises | {{R('rev','Base','FY31'):m}} | {{R('ebit','Base','FY31'):m}} |
| Bull ({{V('prob','Bull'):p}}) | More than 20 health systems sign. Payers cover the single-gene test. Cancer tests pass 600,000 a year and Clear finds a place | {{R('rev','Bull','FY31'):m}} | {{R('ebit','Bull','FY31'):m}} |

**Why these odds.** I counted 25 US test labs from the first year they had $100M of sales, and looked five years later. The rule: a lab is a bear if it failed or grew less than 10% a year, a bull if it grew more than 25%, and a base case otherwise. A fast grower that still lost money counts two thirds as base and one third as bull. Eight are bears. Five failed (Invitae, Progenity, IMPATH, Health Diagnostic Laboratory, Atherotech) and three grew slowly (Sequenom, NeoGenomics, Sema4). Four are clear bulls: Myriad, Genoptix, Ambry and Athena.

| Way of counting | Bear | Base | Bull | Signal |
|---|---|---|---|---|
| **The rule, 25 labs** | **{{V('prob','Bear'):p}}** | **{{V('prob','Base'):p}}** | **{{V('prob','Bull'):p}}** | **Watch** |
| Growth alone, losses ignored | {{R('z_c_abe','Base','FY26'):p}} | {{R('z_c_aba','Base','FY26'):p}} | {{R('z_c_abu','Base','FY26'):p}} | Start buying |
| Fast growers with a loss are all base | {{R('z_c_bbe','Base','FY26'):p}} | {{R('z_c_bba','Base','FY26'):p}} | {{R('z_c_bbu','Base','FY26'):p}} | Watch |
| The rule, only the 17 listed labs | 29% | 49% | 22% | Watch |
| The first rule on the longer list | 40% | 37% | 23% | Watch |
| One more failed lab, True Health, just under the line | 35% | 44% | 22% | Watch |
| Listed labs counted from BillionToOne's size today (5) | 40% | 40% | 20% | Watch |
| My chances for named events, as a cross-check | 35% | 45% | 20% | Watch |
| Price cuts for three sold labs moved with the new multiples | 40% | 41% | 19% | Watch |

## What would flip the signal

Each line is one change, rerun through every formula.

| Change | Weighted value | Start buying | Signal |
|---|---|---|---|
| **As built** | {{V('val','W'):px}} | {{ZV('start',0):px}} to {{ZV('start',2):px}} | **Watch** |
| 2027 sales guide of $560M or more (odds 20/49/31) | $89 | $78 to $111 | **Start buying** |
| Response earns as in the bull, base | $79 | $69 to $99 | **Start buying** |
| A buyer pays 7.7 times sales in 2031, base | $78 | $68 to $98 | **Start buying** |
| Selling and research costs 5% lower by 2029, base | $76 | $67 to $95 | **Start buying**, by cents |
| The same costs 3.5% higher (24 cents kept per new dollar) | $74 | $65 to $92 | Watch |
| Base operating margin 9% in 2031 | $68 | $59 to $85 | Watch |
| The same, and 17% in bull | $58 | $50 to $73 | **Avoid** |
| Discount rate 12% | $67 | $59 to $85 | Watch |
| Medicare never covers Response, base | $67 | $59 to $83 | Watch |
| Medicaid event in the base case too | $64 | $56 to $80 | Watch |
| Multiples of listed labs | $62 | $55 to $75 | **Avoid** |
| 2027 guide below $560M (odds 46/40/14) | $58 | $51 to $73 | **Avoid** |

**The first 2027 guide decides the word.** I put the chance of a middle of $560M or more at about 54%. That is below the {{R('rev','Base','FY27'):m}} I forecast, because the first guide for 2026 was about 9% under where sales will land. A good guide would bring today's price into my range. The better odds are a judgment: they are those of the labs that kept growing 20% in their next year, and BillionToOne had already done so in 2025.

**Two cross-checks.** A simple sum of the parts at what similar labs fetch gives {{R('z_sp_lo','Base','FY26'):px}}, {{R('z_sp_mid','Base','FY26'):px}} and {{R('z_sp_hi','Base','FY26'):px}} for low, middle and high multiples. Giving BillionToOne each counted lab's own later growth and market value makes $81 in the middle.

## Dates

- **Mid January 2027:** J.P. Morgan conference. Last year the company gave its sales guide there.
- **Early March 2027:** fourth-quarter results and annual report. Look at days to collect, the accounting weaknesses and any new words on Medicaid. The question to ask: did any state stop payments?
- **Any day:** Medicare's decision on the Response test. "By year-end" became "timing is uncertain" in November.
- **31 March 2027:** the delay of Medicare lab price cuts ends, unless Congress extends it.
- **2027, no date:** the ruling on the motion to dismiss the Illumina suit.

**Chart.** The stock is {{abs(T['dd_high']):p}} below its August high and {{abs(T['price']/T['sma200']-1):p}} below its 200-day average. It needs to fall about {{1-ZV('start',2)/price:p}} to reach my range.

## If I am wrong

**It is late 2031 and the stock is at {{V('p5','Bear'):px}}. What happened?** Health systems stayed with Labcorp and Natera, which sold wider test menus. Growth in pregnancy tests stopped near {{R('pre_n','Bear','FY31')/3558/2:p}} of births. Some receivables were written off. Sales were {{R('rev','Bear','FY27'):m}} in 2027 and {{R('rev','Bear','FY28'):m}} in 2028. The company lost {{abs(R('ebit','Bear','FY28')):m}} from operations in 2028, stopped hiring and cut trials.

**What would change my mind (up).** Pregnancy tests growing 20% or more through 2027, against my 15%. Days to collect back under 50. An operating margin above 10% without late money. My base case has {{(R('ebit','Base','FY27')-R('rev_late','Base','FY27'))/(R('rev','Base','FY27')-R('rev_late','Base','FY27')):p}} for 2027.

**What I would sell on, if I owned it.** Growth in pregnancy tests below 10% over the year for two quarters before the end of 2027. My base case has 15%. Days to collect above 80. A large write-down of receivables. A public Medicaid case. A court order that stops sales.

## What I could not verify

- **The Medicaid share of sales.** The last public figure is for 2024 and is a floor. My {{K('md_s','Base'):p}} is an estimate.
- **The Tennessee papers.** Only the short seller has shown them.
- **What Illumina asks for.** A press report, which I saw only as a search extract, says a ban or royalties, plus past damages. The 5% royalty is my assumption.
- **Company comments from calls and conferences.** They come from third-party transcripts.
- **Private labs.** Four of the eight labs I added rest on press reports or search extracts. Labs that failed quietly are still missing.

_(Sources for every figure are in the Sources and Inputs tabs of model.xlsx and in data/research.md. This is research, not personal financial advice.)_
