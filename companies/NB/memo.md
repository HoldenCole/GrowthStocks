# NioCorp (NB): cheaper than its cash, but the cash is being spent

> **Verdict: AVOID at {{price:px2}}.** My weighted value is {{V('val','W'):px2}}. I would start buying at **{{ZN('start')}}** and buy more at **{{ZN('more')}}**. The next date that matters is the loan decision of the US export bank (EXIM). I give a yes by 31 December 2027 a chance of {{R('z_app_w','Base','FY27'):p}}. After a yes my start range would be {{R('z_ey_s0','Base','FY27'):px2}} to {{R('z_ey_s1','Base','FY27'):px2}}, just short of today's price. Without one it would be {{R('z_en_s0','Base','FY27'):px2}} to {{R('z_en_s1','Base','FY27'):px2}}. The gap is small, so look again when the bank decides. Confidence: low. Prices as of {{date:d}}.

NioCorp wants to build a mine in Nebraska for niobium (makes steel strong), scandium (makes aluminium strong), titanium and magnet metals. It sells nothing today. It holds $403M of cash, or $2.69 a share, and the shares cost less than that. **There are two real futures: a good mine in a good market, or what is left of the cash.** I think the second is about eight times as likely.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear')*100:n1}}% | {{V('prob','Base')*100:n1}}% | {{V('prob','Bull'):p}} | |
| Value per share today | {{V('val','Bear'):px2}} | {{V('val','Base'):px2}} | {{V('val','Bull'):px2}} | {{V('val','W'):px2}} |
| Against price | {{V('UP','Bear'):pp}} | {{V('UP','Base'):pp}} | {{V('UP','Bull'):pp}} | {{V('UP','W'):pp}} |
| Share price, June 2032 | {{V('p5','Bear'):px2}} | {{V('p5','Base'):px2}} | {{V('p5','Bull'):px2}} | {{V('p5','W'):px2}} |
| Yearly return, 5 years | {{V('irr5','Bear'):p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return, 10 years | {{V('irr10','Bear'):p}} | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

Bear and base are close because the mine is worth building in neither, so holders have the cash. Bull is below the price too, because even in a good market the loan is not sure.

![Worth of a share today, by outcome, over all three cases](charts/outcomes.png){4.7}

{{BUYZONE}}

("Too dear" is the workbook's word for Avoid.)

**Why Avoid and not Watch.** Watch needs one of two things.

- **A price near the range.** Watch would need {{1.25*ZV('start',2):px2}} or less. The price is {{price:px2}}.
- **A dated event that could lift the range to the price.** A yes lifts the top to {{R('z_ey_s1','Base','FY27'):px2}}. That is {{price-R('z_ey_s1','Base','FY27'):px2}} short.

**What kind of holding this is.** A dated bet on one mine. It is not a frontier company: a mine supplies the future, and it runs out. If it ever belongs on the list, it is as a case with a date.

## The case in six points

1. **The cash is worth less than its face.** On the day of a refusal at the end of 2027 I value a share at {{R('z_rv_no_w','Base','FY27'):px2}}, or {{R('z_rs_no_w','Base','FY27'):p}} of the cash that is left.
2. **The cash is shrinking.** The company plans to spend $85M to $95M in the 12 months to September 2027. I count {{R('z_cashD27ps','Base','FY27'):px2}} a share at the end of 2027 and {{R('z_cashD29ps','Base','FY27'):px2}} two years later.
3. **There is no loan yet.** NioCorp applied 42 months ago. The bank has approved one loan of this size for a US mine.
4. **The mine pays only in a good market.** In my base market, at the average overrun, it earns {{R('z_pirr1','Base','FY27')*100:n1}}% a year on its cost. The loan alone charges {{K('rate')*100:n1}}%.
5. **Most of what it sells has no committed buyer.** Only the niobium has. The scandium plan, 107 tonnes a year, is more than the whole world used in 2025, about 60.
6. **The good outcomes are good, and rare.** A mine built as planned in a good market is worth {{R('z_v_b0_w','Base','FY27'):px2}} a share today. I give that {{R('z_planb','Base','FY27'):p}}.

## Where I differ from the market, and why the market may be right

**The analysts.** Six follow the shares. Their average target is $8.86, above my best outcome. Two of them expect a loss of $0.14 a share for the year to June 2027. I have a loss of {{-R('ni','Base','FY27')/150.3:px2}}, because I count the paper gain of the September quarter. Their sales estimates are not usable: one has $69.8M for this year, when no mine could sell anything.

**What today's price needs.** One change at a time.

| Today's price is fair if | Needed | Mine |
|---|---|---|
| The chance that the mine is built is | {{R('z_mine_n','Base','FY27'):p}} | {{R('z_mine_p','Base','FY27'):p}} |
| Or the odds of a good market are | even 100% is not enough | {{V('prob','Bull'):p}} |
| Or a share on the day of a yes is worth | {{R('z_n_yes','Base','FY27'):px2}} | {{R('z_ey','Base','FY27'):px2}} |

**Why the market may be right.**

- **A yes could lift the shares far above my value.** Today's price needs a company worth about {{R('z_n_yesm','Base','FY27'):m}} on that day. Perpetua Resources, with a loan approved but not closed, is worth $2.09B. That is the best argument for the shares. Against it: Perpetua sells gold, which always finds a buyer, and its shares still fell 22% in the five weeks after its yes.
- **Washington wants this mine.** The head of the bank visited the site in October and signed a letter of support. Congress renewed the bank to 2031.
- **A refused company can trade at its cash.** Berkeley Energia did after Spain refused its permit. It kept 87% of its cash over four years. If holders got the full cash on the day of a refusal, my value would be {{R('z_wi_cashfull','Base','FY27'):px2}}.
- **The board could stop spending.** With no spending on site my value is {{R('z_wi_nospend','Base','FY27'):px2}}. If the board handed back all cash now, holders would get about {{R('z_wi_hand','Base','FY27'):px2}}.

**No big idea on top.** The idea would be a scandium age. But my bull case already sells every tonne the plan allows from 2035, at $2,900. The study's own consultant says $6,250 is not a realistic market price. So success is the bull case, and I count it once.

## The mine

**The study is not a promise.** The August 2026 study puts the mine at $3.4B after tax, about nine times what the shares cost. With its inputs my model gives {{R('z_st8','Base','FY27'):m}}, so the arithmetic holds. The inputs are the problem.

- **It is not a full feasibility study under US rules.** The company's own yearly report calls the work a pre-feasibility study, because the reserve for surprises is still 14% of the budget and must fall to 10%.
- **It uses two prices for scandium.** It tests the ore at $1,966 a kilogram and values the mine at $3,443. China's price was $850 to $900 in June 2026.
- **It leaves out** interest, bank fees, the lender's reserve, head office and working capital. I put them in.
- **The budget rose 62% in four years**, from $1,141M to $1,849M. The company now speaks of first sales in late 2029.

| Price, before 2% inflation a year | Must anyone buy? | Study | Bear | Base | Bull |
|---|---|---|---|---|---|
| Niobium, a kilogram | Yes: Traxys, thyssenkrupp | $52 | ${{K('p_nb','Bear'):n}} | ${{K('p_nb'):n}} | ${{K('p_nb','Bull'):n}} |
| Scandium oxide, a kilogram | No | $3,443 | ${{K('p_sc','Bear'):n}} | ${{K('p_sc'):n}} | ${{K('p_sc','Bull'):n}} |
| Share sold, to June 2035 / after | | 100% | {{K('sc1','Bear'):p}} / {{K('sc2','Bear'):p}} | {{K('sc1'):p}} / {{K('sc2'):p}} | {{K('sc1','Bull'):p}} / {{K('sc2','Bull'):p}} |
| Titanium tetrachloride, a tonne | No | $1,860 | $1,100 | $1,600 | $1,860 |
| Share sold | | 100% | {{K('s_ti','Bear'):p}} | {{K('s_ti'):p}} | {{K('s_ti','Bull'):p}} |
| Main magnet metals, a kilogram | No | $138 | ${{K('p_nd','Bear'):n}} | ${{K('p_nd'):n}} | ${{K('p_nd','Bull'):n}} |
| Dysprosium, 2031 | No | $1,308 | ${{R('z_pdy31_be','Base','FY27'):n}} | ${{R('z_pdy31','Base','FY27'):n}} | ${{R('z_pdy31_bu','Base','FY27'):n}} |
| Dysprosium, from 2036 | No | $1,308 | ${{R('z_pdy36_be','Base','FY27'):n}} | ${{R('z_pdy36','Base','FY27'):n}} | ${{R('z_pdy36_bu','Base','FY27'):n}} |
| Terbium, 2031 | No | $4,523 | ${{R('z_ptb31_be','Base','FY27'):n}} | ${{R('z_ptb31','Base','FY27'):n}} | ${{R('z_ptb31_bu','Base','FY27'):n}} |
| Terbium, from 2036 | No | $4,523 | ${{R('z_ptb36_be','Base','FY27'):n}} | ${{R('z_ptb36','Base','FY27'):n}} | ${{R('z_ptb36_bu','Base','FY27'):n}} |

- **Two small metals matter.** Dysprosium and terbium cost about $1,200 and $4,250 delivered to the US, four times the price leaving China, because China limits exports. I let that gap close in a straight line: by 2031 to China's price in bear, by 2033 to the report's reserve price in base, by 2036 half of the way in bull. If they stay at today's US price in bull, my value is {{R('z_wi_dyhi','Base','FY27'):px2}}.
- **Scandium decides the case.** With none sold my value is {{R('z_wi_sc0','Base','FY27'):px2}}. The consultant's 2025 table shows too much supply every year from 2030 to 2034, just when this mine would start. Its June 2026 text is more hopeful.
- **Rivals are cheaper.** Sunrise in Australia plans 60 tonnes a year at a cash cost of $534 a kilogram, from 2028. Bloom Energy, the biggest possible user, says its suppliers are enough.
- **"100% under sales agreements" is not 100% sold.** For everything but niobium, the trader Traxys has the right to sell it, not the duty to buy it.

![The mine in a full year, in today's money, at the average building result](charts/mine.png){5.0}

### Building it: the same record in every case

| How the building goes | Chance | Cost against budget | Months | Profit a year in bull | A share at closing in bull |
|---|---|---|---|---|---|
| As planned | {{K('pr0'):p}} | on budget | 35 | {{R('z_m_eb0_bu','Base','FY27'):m}} | {{R('z_G0_bu','Base','FY27'):px2}} |
| Average | {{K('pr1'):p}} | {{K('over1'):pp}} | 42 | {{R('z_m_eb_bu','Base','FY27'):m}} | {{R('z_G1_bu','Base','FY27'):px2}} |
| Bad | {{K('pr2'):p}} | {{K('over2'):pp}} | 49 | lower still | {{R('z_G2_bu','Base','FY27'):px2}} |

A quarter of 56 mine projects came in on time and on budget. Across 63 projects the average overrun was 25%, and large projects that ran over did so by 62%. My three odds match all three facts. So one built mine in four is a mine on plan, and a mine on plan in a good market is rare. (Profit is before interest, tax and wear.)

**The record has a hole.** It covers only mines that were built. I found no figure for how many finished studies ever become a mine. I get {{R('z_built_w','Base','FY27'):p}} for this one, and I cannot check that against a record.

**A mine ends.** I value each year of ore, 39 in all, and nothing after.

## The loan, and who decides what

**Where it stands.** The bank wrote in October that it aims for about 65% of the building cost, or $1.2B. That is not a promise. An environmental study must be public for 30 days, and Congress needs 25 days of notice. The bank's own list says the study is "not yet publicly available". So I see no vote before about March 2027.

**My odds of a yes, by a counting rule.** One of two US mine-size applications older than a year was approved. With seven Australian projects that have letters, it is one of nine. Add one yes and one no to each list and take the middle: {{R('z_rule','Base','FY27'):p}}. The honest range is 18% to 50%. I use {{K('qA','Bear'):p}}, {{K('qA'):p}} and {{K('qA','Bull'):p}} by case. An approved loan then closes in {{K('fund'):p}} of cases. Molycorp and Thacker Pass got their money, General Moly did not.

**One world: people act on what they know that day.** At closing, the bank, the board and the buyers of new shares see metal prices and signed contracts. Nobody sees how the building will go. So all new shares are sold at one price in each market, the average over the three building results. If the mine is then worth less than the cash, they stop.

ioneer shows this happens. The US energy department closed a $996M loan for its Nevada mine in January 2025. Five weeks later its partner left, because the mine missed its return target at careful prices. The loan is still not drawn. If instead nobody could tell a good market from a bad one, all would pay one price, the mine would not be built at all, and my value would be {{R('z_wi_blind','Base','FY27'):px2}}.

| On the closing day, June 2028 | Bear | Base | Bull |
|---|---|---|---|
| New shares to sell | {{R('z_r1_be','Base','FY27'):m}} | {{R('z_r1','Base','FY27'):m}} | {{R('z_r1_bu','Base','FY27'):m}} |
| What all shares would then be worth | nothing | {{R('z_E','Base','FY27'):m}} | {{R('z_E_bu','Base','FY27'):m}} |
| So a share is worth, if they build | nothing | nothing | {{R('z_F_bu','Base','FY27'):px2}} |
| If they stop | {{R('z_ref_be','Base','FY27'):px2}} | {{R('z_ref','Base','FY27'):px2}} | {{R('z_ref_bu','Base','FY27'):px2}} |
| They build | no | no | yes |

**What building costs holders in bull.** They sell {{R('z_r1_bu','Base','FY27'):m}} of shares at {{R('z_F_bu','Base','FY27'):px2}} and keep {{R('z_keep_bu','Base','FY27'):p}} of the company. An average overrun needs {{R('z_lat1_bu','Base','FY27'):m}} more, a bad one {{R('z_lat2_bu','Base','FY27'):m}}. The loan grows to {{R('z_ld1_bu','Base','FY27'):m}} with fees and interest. I charge {{K('rate')*100:n2}}%, the 30-year Treasury plus one point, as Perpetua pays.

**Does a yes say something about the market?** The report's consultant writes that neither Traxys nor Lockheed "is willing" to sign the kind of contract a bank lends against. So a yes would mean such contracts exist. That argues for a link, but not for its size. I show both.

| | Weighted value | Start range today | Start range after a yes |
|---|---|---|---|
| **My method, with the link** | **{{R('z_wi_base','Base','FY27'):px2}}** | **{{R('z_ws_base','Base','FY27'):px2}} to {{R('z_wt_base','Base','FY27'):px2}}** | **{{R('z_wa_base','Base','FY27'):px2}} to {{R('z_wb_base','Base','FY27'):px2}}** |
| My method, no link | {{R('z_wi_nolink','Base','FY27'):px2}} | {{R('z_ws_nolink','Base','FY27'):px2}} to {{R('z_wt_nolink','Base','FY27'):px2}} | {{R('z_wa_nolink','Base','FY27'):px2}} to {{R('z_wb_nolink','Base','FY27'):px2}} |
| Stricter test, loan follows scandium | {{R('z_wi_strict','Base','FY27'):px2}} | {{R('z_ws_strict','Base','FY27'):px2}} to {{R('z_wt_strict','Base','FY27'):px2}} | {{R('z_wa_strict','Base','FY27'):px2}} to {{R('z_wb_strict','Base','FY27'):px2}} |
| Stricter test, no link | {{R('z_wi_strictn','Base','FY27'):px2}} | {{R('z_ws_strictn','Base','FY27'):px2}} to {{R('z_wt_strictn','Base','FY27'):px2}} | {{R('z_wa_strictn','Base','FY27'):px2}} to {{R('z_wb_strictn','Base','FY27'):px2}} |

The stricter test draws scandium apart from the other metals. No version reaches today's price.

**Every claim counted once.** I start from {{K('n0'):n1}}M shares: 146.5M common, 3.5M that swap from the Nebraska unit, and 1.3M cheap warrants. Staff awards add {{K('staff')*100:n1}}% a year. Options count above $3.64 and earnout shares above $12 and $15, or when the cash is returned.

## The cash, and what a refusal leaves

| Refused or stopped at the end of | Dec 2027 | June 2028 | Dec 2029 |
|---|---|---|---|
| Cash a share that day | {{R('z_rc_no_w','Base','FY27'):px2}} | {{R('z_rc_stopA_w','Base','FY27'):px2}} | {{R('z_rc_late_w','Base','FY27'):px2}} |
| Cash returned, or a buyer pays for it, 18 months later | {{R('z_rr_no_w','Base','FY27'):px2}} | {{R('z_rr_stopA_w','Base','FY27'):px2}} | {{R('z_rr_late_w','Base','FY27'):px2}} |
| Cash kept, five years later | {{R('z_rk_no_w','Base','FY27'):px2}} | {{R('z_rk_stopA_w','Base','FY27'):px2}} | {{R('z_rk_late_w','Base','FY27'):px2}} |
| New plan or legal claim, five years later | {{R('z_rp_no_w','Base','FY27'):px2}} | {{R('z_rp_stopA_w','Base','FY27'):px2}} | {{R('z_rp_late_w','Base','FY27'):px2}} |
| **Worth of a share that day** | **{{R('z_rv_no_w','Base','FY27'):px2}}** | **{{R('z_rv_stopA_w','Base','FY27'):px2}}** | **{{R('z_rv_late_w','Base','FY27'):px2}}** |
| As a share of the cash | {{R('z_rs_no_w','Base','FY27'):p}} | {{R('z_rs_stopA_w','Base','FY27'):p}} | {{R('z_rs_late_w','Base','FY27'):p}} |

I follow the cash quarter by quarter: $20M to close the site and cut staff, then $14M a year, with 3.5% earned on the rest. A new plan costs $25M a year. The money spent on it is worth nothing in bear, half in base and all in bull. I take no extra cut on the day of the refusal.

| What others did with real money | | Odds I use |
|---|---|---|
| Returned most of it | Leo Lithium (A$537M in 2025), Winshear, Montero. Intrepid bought back A$110M of shares after a fight | {{K('w_ret')*100:n1}}% |
| Kept it | Berkeley Energia: A$78.6M at the end of 2021, A$68.4M four years later | {{K('w_kept'):p}} |
| Burned it on a claim or a new plan | Gabriel Resources lost its claim and nearly all its cash. Clean TeQ became Sunrise, now worth A$2.85B | {{100-K('w_ret')*100-K('w_kept')*100:n1}}% |

The first four count half, because their cash was the price of the project itself. That is easier to return than money raised for a mine. NioCorp also has a poison pill until its 2027 meeting.

## Growth, money and what moves the value

**How I measure growth from zero.** A growth rate from zero means nothing. So I ask how many dollars the mine sells, when, and how fast it grows once it is full. FY36 is the year to June 2036.

| Sales, money of the day | FY32 | FY33 | FY36 | After all odds, FY36 |
|---|---|---|---|---|
| Bear, if it were built | {{R('z_sy32_be','Base','FY27'):m}} | {{R('z_sy33_be','Base','FY27'):m}} | {{R('z_sy36_be','Base','FY27'):m}} | none |
| Base, if it were built | {{R('z_sy32','Base','FY27'):m}} | {{R('z_sy33','Base','FY27'):m}} | {{R('z_sy36','Base','FY27'):m}} | none |
| Bull, average building | {{R('z_sy32_bu','Base','FY27'):m}} | {{R('z_sy33_bu','Base','FY27'):m}} | {{R('z_sy36_bu','Base','FY27'):m}} | {{R('z_so36_bu','Base','FY27'):m}} |

Weighted over the cases, sales in FY36 are {{R('z_so36_w','Base','FY27'):m}}. A full mine then grows about {{R('z_gr_bu','Base','FY27'):p}} a year. So it fails the 15% growth test of this list, except as one jump from zero.

**What moves the value, and what flips the view.** One change at a time.

| Change | Weighted | Top of start range | Top after a yes | View |
|---|---|---|---|---|
| Everything as the study says | {{R('z_wi_all','Base','FY27'):px2}} | {{R('z_wt_all','Base','FY27'):px2}} | {{R('z_wb_all','Base','FY27'):px2}} | Buy more |
| Study prices, all sold, in every case | {{R('z_wi_study','Base','FY27'):px2}} | {{R('z_wt_study','Base','FY27'):px2}} | {{R('z_wb_study','Base','FY27'):px2}} | Start buying |
| Loan certain by the end of 2027, and it closes | {{R('z_wi_loan1','Base','FY27'):px2}} | {{R('z_wt_loan1','Base','FY27'):px2}} | | Watch |
| Every mine is built as planned | {{R('z_wi_plan','Base','FY27'):px2}} | {{R('z_wt_plan','Base','FY27'):px2}} | {{R('z_wb_plan','Base','FY27'):px2}} | Watch |
| Discount rate 10%, not {{K('wacc'):p}} | {{R('z_wi_r10','Base','FY27'):px2}} | {{R('z_wt_r10','Base','FY27'):px2}} | {{R('z_wb_r10','Base','FY27'):px2}} | Watch, on a yes only |
| Every approved loan closes | {{R('z_wi_fund1','Base','FY27'):px2}} | {{R('z_wt_fund1','Base','FY27'):px2}} | {{R('z_wb_fund1','Base','FY27'):px2}} | Watch, on a yes only |
| Odds of a good market 30%, not {{V('prob','Bull'):p}} | {{R('z_wi_bull30','Base','FY27'):px2}} | {{R('z_wt_bull30','Base','FY27'):px2}} | {{R('z_wb_bull30','Base','FY27'):px2}} | Watch, on a yes only |
| **Today's inputs** | **{{R('z_wi_base','Base','FY27'):px2}}** | **{{R('z_wt_base','Base','FY27'):px2}}** | **{{R('z_wb_base','Base','FY27'):px2}}** | **Avoid** |
| Half the cash lost on the day of a refusal | {{R('z_wi_cashhalf','Base','FY27'):px2}} | {{R('z_wt_cashhalf','Base','FY27'):px2}} | {{R('z_wb_cashhalf','Base','FY27'):px2}} | Avoid |
| Bad building twice as likely | {{R('z_wi_bad2','Base','FY27'):px2}} | {{R('z_wt_bad2','Base','FY27'):px2}} | {{R('z_wb_bad2','Base','FY27'):px2}} | Avoid |
| Scandium in bull at $2,500, not $2,900 | {{R('z_wi_sc2500','Base','FY27'):px2}} | {{R('z_wt_sc2500','Base','FY27'):px2}} | {{R('z_wb_sc2500','Base','FY27'):px2}} | Avoid |
| No loan ever | {{R('z_wi_loan0','Base','FY27'):px2}} | {{R('z_wt_loan0','Base','FY27'):px2}} | | Avoid |

**Two lessons.** A yes that also surely closes would reach today's price, so the view is close. And the value with no loan at all is {{R('z_wi_loan0','Base','FY27'):px2}}, about the same as now. On average the hope of a mine adds nothing, because waiting for it costs as much as it is worth.

## Valuation in short

Each case has twelve endings, with odds. I add up what a share gets in each: dividends of the mine to 2075 after the loan and the new shares, or what is left of the cash. The discount rate is {{K('wacc'):p}}: a 10-year Treasury at 5.04% plus seven points, one point more than for Silex, because holders stand behind a 65% loan. After a refusal I use the Treasury rate, because the odds of each route already carry the risk. I use no peer multiple: listed metal companies have sales, and NioCorp has none.

**The odds of the cases** come from a count of the independent views on scandium in the 2030s, plus one for each group. Two are poor (China's price, Bloom Energy), two in the middle (the consultant in 2025, Sunrise's plan) and one is good (the consultant in June 2026). NioCorp's own view is left out.

**What changed after a first run.** I fixed three mistakes in the first draft after its first run, and the value went from $1.50 to $1.54. A reviewer then found larger faults. I wrote down every new input with its reason, ran once, and changed no input after that. The value went from $1.54 to {{V('val','W'):px2}}, and the view from a weak Watch to Avoid.

## Dates, and the range after each

| When | What | Start range after it |
|---|---|---|
| About 5 February 2027 | December-quarter report. My plan is $20M of spending | {{R('z_ws_nospend','Base','FY27'):px2}} to {{R('z_wt_nospend','Base','FY27'):px2}} if work on site stops |
| Any day | The bank posts the environmental study. It starts the 30 days | no change by itself |
| Not before about March 2027 | **Bank vote on the loan** | **{{R('z_ey_s0','Base','FY27'):px2}} to {{R('z_ey_s1','Base','FY27'):px2}}** after a yes |
| 2027 | New building budget, and a full study under US rules | {{R('z_ws_over10','Base','FY27'):px2}} to {{R('z_wt_over10','Base','FY27'):px2}} if costs rise 10% |
| 31 December 2027 | Traxys may leave if there is no loan | {{R('z_en_s0','Base','FY27'):px2}} to {{R('z_en_s1','Base','FY27'):px2}} with no yes by then |
| About June 2028, no date set | The loan closes and new shares are sold | {{R('z_wa_fund1','Base','FY27'):px2}} to {{R('z_wb_fund1','Base','FY27'):px2}} if a yes is sure to close |

## Main risks

**If I am wrong, this is how.** It is December 2027. The bank said yes in the summer, and Lockheed and a fuel cell maker signed for 60 tonnes of scandium at over $3,000. A builder gave a fixed price. NioCorp trades like Perpetua, near $2B. I treated thin markets as if they could not grow.

**If a buyer today is wrong.** It is December 2029. The environmental study came late, the bank wanted more buyers, and Traxys left. The company has {{R('z_cashD29ps','Base','FY27'):px2}} a share and a new plan. I give a slip like that {{R('z_o_delay_w','Base','FY27'):p}}.

**What would change my mind:** a buyer who must take 50 tonnes or more of scandium a year at $2,000 or more, a fixed-price building contract near the budget, a written promise to return the cash if there is no loan, or a price of {{ZV('start',2):px2}} or less with the facts unchanged.

**If you own it, sell** if no loan has come by 31 December 2027 and the board keeps spending, if the company sells more than $100M of new shares below $3 before a loan, or if the new budget is above $2.3B.

**US tax, a fact to check with an adviser.** The company believes it was a passive foreign investment company in fiscal 2025 and 2026. That can mean higher tax and extra forms for US holders.

## What I could not verify

- The size, rate, term and fees of the loan. None is set. Mine are copied from Perpetua.
- How often the bank refuses, and how many finished studies become a mine.
- Intrepid's buy-back, the last Leo Lithium payment, Gabriel, Winshear, Montero, Thacker Pass and the reason ioneer's partner left: from search summaries, not opened pages.
- The spending plan's wording. I have it from a website that quotes the quarterly report.
- Why the shares rose 17% on 22 December. I found no company news.

**Sources.** Company filings with the US regulator, the August 2026 technical report, the export bank's lists, Perpetua's release of May 2026, the US Geological Survey, two reviews of mine projects, reports of the companies named above, and price pages. Links are in the workbook.
