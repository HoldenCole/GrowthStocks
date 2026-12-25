# Zealand Pharma (ZEAL, Copenhagen): a cash box with an option on one gentle drug

> **Verdict: WATCH at {{price:px2}}, and it does not fit your list.** The price is {{price/ZV('start',2)-1:p}} above my start-buying range. Start buying at **{{ZN('start')}}** and buy more at **{{ZN('more')}}**, counting my {{FR('me'):p1}} odds of the big idea. It fails the growth test over five years and over ten. Confidence is low. The signal hangs on the odds of my bull case. I use {{V('prob','Bull'):p}}, by a rule. At about 9% it would say start buying, and the stricter test below says Avoid. Prices as of {{date:d}}. All figures are Danish kroner (DKK) unless marked US$. Dollars are converted at {{K('fx'):n2}} kroner, the rate of 24 December 2026.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| Value per share today | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} | {{V('val','W'):px}} |
| Against price | {{V('UP','Bear'):pp}} | {{V('UP','Base'):pp}} | {{V('UP','Bull'):pp}} | {{V('UP','W'):pp}} |
| Share price in 5 years | {{V('p5','Bear'):px}} | {{V('p5','Base'):px}} | {{V('p5','Bull'):px}} | {{V('p5','W'):px}} |
| Yearly return, 5 years | {{V('irr5','Bear'):p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return, 10 years | {{V('irr10','Bear'):p}} | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

The last column is the return on the average price. The average of the three five-year returns, weighted by their odds, is {{V('irr5avg','W'):p}} a year. **In two of my three cases, with {{V('prob','Bear')+V('prob','Base'):p}} of the odds, the shares are worth less than today's price.**

{{BUYZONE}}

**How the range is built.** It does not come straight from the 13% and 9% rates. Its top is the price that returns 7% a year on my own 2031 forecast. Its bottom is 25% under the top. The value at a 13% rate would be {{ZV('fv',0):px}}.

## The case in five points

1. **The cash is real, but nearly half of it will be spent before the answer.** Zealand held {{HQ('Cash, restricted cash and marketable securities','2026-09-30'):m}} on 30 September. Roche pays about 2.6B more, net, this quarter. I expect {{(V('prob','Bear')*R('f_cash28x','Bear','FY26')+V('prob','Base')*R('f_cash28x','Base','FY26')+V('prob','Bull')*R('f_cash28x','Bull','FY26')):m}} at the end of 2028, without lucky income. After debt that is DKK 125 a share, or 102 in today's money.
2. **So the drugs are not free.** The price less that cash is about DKK 130 a share, or US$1.3 billion. For that you get half of petrelintide in the US and Europe, a combination drug, a royalty on survodutide and a possible US$575M milestone.
3. **A win alone is not enough.** If petrelintide is approved, the shares are worth about DKK 194 today. If it fails, DKK 137. Both are under the price. The price needs an approved drug that also sells well.
4. **Petrelintide is gentle, not strong, and it is third.** It took off 10.7% of weight in 42 weeks. Drugs on sale take off 22% to 28%. Novo's similar drug should report in May 2027 and Lilly's in March 2028.
5. **Consensus for 2027 rests on one payment.** Analysts have revenue of 4.2B. That only works if Roche very probably pays the US$575M Phase 3b milestone in 2027. I have {{R('rev','Base','FY27'):m}}.

![Weighted value a share, part by part, in kroner](charts/parts.png)

## Where I differ from the market, and why the market may be right

**The market's view.** Sixteen analysts have an average target of 365. The range is 250 to 550, so even the lowest is above the price. Six say buy.

**Mine is lower.** My weighted value is {{V('val','W'):px}}, or {{FR('vme'):px}} with the big idea. Here is how approval, failure and that value fit together.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Odds of the case | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| Chance of approval | {{R('f_ps','Bear','FY26'):p}} | {{R('f_ps','Base','FY26'):p}} | {{R('f_ps','Bull','FY26'):p}} | {{(V('prob','Bear')*R('f_ps','Bear','FY26')+V('prob','Base')*R('f_ps','Base','FY26')+V('prob','Bull')*R('f_ps','Bull','FY26')):p}} |
| Chance it is approved and also sold alone | {{R('f_pl','Bear','FY26'):p}} | {{R('f_pl','Base','FY26'):p}} | {{R('f_pl','Bull','FY26'):p}} | {{(V('prob','Bear')*R('f_pl','Bear','FY26')+V('prob','Base')*R('f_pl','Base','FY26')+V('prob','Bull')*R('f_pl','Bull','FY26')):p}} |
| Value if approved | {{R('f_vs','Bear','FY26'):px}} | {{R('f_vs','Base','FY26'):px}} | {{R('f_vs','Bull','FY26'):px}} | DKK 194 |
| Value if it fails | {{R('f_vf','Bear','FY26'):px}} | {{R('f_vf','Base','FY26'):px}} | {{R('f_vf','Bull','FY26'):px}} | DKK 137 |
| Added by the chance of a bid | DKK {{R('v_bid','Bear','FY26'):n}} | DKK {{R('v_bid','Base','FY26'):n}} | DKK {{R('v_bid','Bull','FY26'):n}} | DKK {{(V('prob','Bear')*R('v_bid','Bear','FY26')+V('prob','Base')*R('v_bid','Base','FY26')+V('prob','Bull')*R('v_bid','Bull','FY26')):n}} |
| Together | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} | {{V('val','W'):px}} |

The weighted column counts each case at its own odds of approval or failure. {{(V('prob','Bear')*R('f_ps','Bear','FY26')+V('prob','Base')*R('f_ps','Base','FY26')+V('prob','Bull')*R('f_ps','Bull','FY26')):p}} times 194, plus {{1-(V('prob','Bear')*R('f_ps','Bear','FY26')+V('prob','Base')*R('f_ps','Base','FY26')+V('prob','Bull')*R('f_ps','Bull','FY26')):p}} times 137, plus the bid gives {{V('val','W'):px}}. **No chance of approval reaches today's price**, not even 100%. Bull odds do: they must be {{(price-(V('prob','Bear')*V('val','Bear')+V('prob','Base')*V('val','Base'))/(1-V('prob','Bull')))/(V('val','Bull')-(V('prob','Bear')*V('val','Bear')+V('prob','Base')*V('val','Base'))/(1-V('prob','Bull'))):p}} for my value to equal the price. I have {{V('prob','Bull'):p}}.

**The gap on 2027, line by line.** Analysts publish only revenue and earnings. The rest is what those two imply.

| FY27, DKK M | Implied by consensus | Mine (base) | Why |
|---|---|---|---|
| Phase 3b milestone, times its chance | 3,114 | 0 | Consensus holds about 77% of it. The company has given no date in 2026 |
| Other revenue | 1,056 | 1,056 | The anniversary payment |
| Half of the Phase 3b trial | -152 | 0 | Comes with the milestone |
| All other costs | -3,667 | -3,283 | About 0.4B more than I have. Nobody has published why |
| Interest and tax | 213 | 267 | |
| Net result | 564 | -1,959 | |
| Earnings a share, DKK | 8.33 | {{R('eps','Base','FY27'):n}} | |

**How I get my costs.** The trials and research the company names add up to about 3.15B for 2027. The 2026 guide leaves about 0.86B for the fourth quarter, or 3.4B a year. I take the middle, {{R('rnd','Base','FY27')+R('sga','Base','FY27'):m}}. If the analysts are right on both years, my value falls to {{R('tw_ghi','Base','FY26'):px}}. For 2026 my net result is {{R('ni','Base','FY26'):m}} against 2.3B, because I include the 631M gain from selling rusfertide rights.

**Why the shares halved this year, and why the market may be right.**

- **March: -36%.** Petrelintide took off 10.7%. Brokers wanted 13% to 15%.
- **June: -23%.** About 19% of people stopped survodutide over stomach trouble. Jefferies cut its odds for that drug from 60% to 40%.
- **November: -4.3%, -3.4% and -4.1% on three days in a row** (17 to 19 November). I found no reason.
- **Nobody inside is buying.** I found no open-market purchase by an insider this year. Short positions are 3.67% of the shares.
- **Promises slipped.** Management aimed for 15% to 20% weight loss in Phase 3. After March this became "mid-teens".

**Why I may be too low.** KBC cut its peak for petrelintide to US$7B and still kept a target of 500. Novo's similar drug passed a large trial with 11.8%, so approval may be likelier than my {{R('f_ps','Base','FY26'):p}}. And my rule for the odds is hard on good results that are not great ones (see "Valuation and scenarios").

## If the future arrives: gentle drugs people stay on for life

**How far is this a frontier company? Not very.** Petrelintide is a new use of a known hormone. Novo and Lilly own drugs of the same kind and are ahead. Zealand has a good chemistry group, but Roche runs the trials, owns the factories and has a stronger drug of its own. There is one real big idea, and it is not Zealand's alone.

**The idea.** Weight comes back when people stop. Suppose most people lose weight on a strong drug and then stay on a gentle one for years. Petrelintide, alone and mixed with Roche's drug, becomes one of the two main choices. In 2038 it sells US$20B a year, about twice the US${{(R('f_pkw','Bull','FY26')+R('f_pkc','Bull','FY26'))/1000:n1}}B that both products reach in my bull case. Zealand's share is {{FR('rev'):m}}.

| If it happens | |
|---|---|
| Share price in 2038 | {{FR('px'):px}} |
| Times your money | {{FR('x'):x}} |
| Return a year | {{FR('ret'):p}} |
| Growth needed, from the last four quarters | {{FR('gr'):p}} a year for {{FR('yr'):n}} years |
| Worth today | {{FR('pv'):px}} |
| Chance the current price needs | {{FR('odds'):p1}} |

**I give it {{FR('me'):p1}}.** That is {{(V('prob','Bear')*R('f_ps','Bear','FY26')+V('prob','Base')*R('f_ps','Base','FY26')+V('prob','Bull')*R('f_ps','Bull','FY26')):p}} for approval, times one in eight that gentle long-term use becomes normal, times one in five that the third drug to arrive becomes a leader. It lifts the weighted value from {{V('val','W'):px}} to {{FR('vme'):px}}. That is a lot of weight on a guess. Without it I would start buying only up to DKK 170.

**What would raise my odds by 2029:** a trial in which people keep weight off on petrelintide after a stronger drug, weight loss of 15% or more in ZUPREME-3, and insurers paying for years of treatment.

## The business

Zealand finds hormone-like drugs and sells most rights to larger companies. It has 605 people in Denmark and the US. Roche paid 99.9% of its revenue this year.

| Drug | State | Zealand gets | Weighted value a share |
|---|---|---|---|
| Petrelintide alone | Phase 3, main result December 2028 | Half of US and European profit, 12% to 19% royalty elsewhere, half of all costs | {{(V('prob','Bear')*R('v_pet','Bear','FY26')+V('prob','Base')*R('v_pet','Base','FY26')+V('prob','Bull')*R('v_pet','Bull','FY26')):px}}, before trials of {{-(V('prob','Bear')*R('v_ptr','Bear','FY26')+V('prob','Base')*R('v_ptr','Base','FY26')+V('prob','Bull')*R('v_ptr','Bull','FY26')):px}} |
| Petrelintide with Roche's enicepatide | Phase 2, result March 2028 | The same | DKK {{(V('prob','Bear')*R('v_cmb','Bear','FY26')+V('prob','Base')*R('v_cmb','Base','FY26')+V('prob','Bull')*R('v_cmb','Bull','FY26')):n}}, before trials of DKK {{-(V('prob','Bear')*R('v_ctr','Bear','FY26')+V('prob','Base')*R('v_ctr','Base','FY26')+V('prob','Bull')*R('v_ctr','Bull','FY26')):n}} |
| Roche milestones | US$575M at Phase 3b, about US$75M other, up to US$2.4B on sales | | DKK {{(V('prob','Bear')*R('v_b575','Bear','FY26')+V('prob','Base')*R('v_b575','Base','FY26')+V('prob','Bull')*R('v_b575','Bull','FY26'))+(V('prob','Bear')*R('v_oms','Bear','FY26')+V('prob','Base')*R('v_oms','Base','FY26')+V('prob','Bull')*R('v_oms','Bull','FY26')):n}} |
| Survodutide (Boehringer) | Phase 3 done for weight, running for liver disease | High single to low double-digit royalty, up to EUR 315M, no costs | {{(V('prob','Bear')*R('v_sur','Bear','FY26')+V('prob','Base')*R('v_sur','Base','FY26')+V('prob','Bull')*R('v_sur','Bull','FY26')):px}} |
| Rare disease drugs | One EU approval, two US questions open | All, but it wants partners | DKK {{(V('prob','Bear')*R('v_rar','Bear','FY26')+V('prob','Base')*R('v_rar','Base','FY26')+V('prob','Bull')*R('v_rar','Bull','FY26')):n}} |

### Petrelintide

**The result.** In Phase 2, 493 people took it for 42 weeks. The best dose took off 10.7% against 1.7% on placebo. Counting everyone, it was 10.2% against 1.4%. Doses above 5 mg did no better, so a higher dose will not fix it. Women lost about 6 points more than men, and only 53% of the trial were women. That is management's reason to hope for more. No trial has tested it.

**It really is gentle.** At the best dose 4.8% stopped for side effects, against 4.9% on placebo.

**What is gentle worth?** I tested this, because the story rests on it.

| Test, whole model rerun | Weighted value |
|---|---|
| Worth nothing: people pay for 8 months a year, as in my bear case | {{R('tw_mon0','Base','FY26'):px}} |
| My cases: 8, 9 and 10 months | {{V('val','W'):px}} |
| Side-effect quits halve: 5% more months | {{R('tw_mon5','Base','FY26'):px}} |
| All quits fall by a third: 20% more months | {{R('tw_mon20','Base','FY26'):px}} |
| Half as many again choose a gentle drug | {{R('tw_clsup','Base','FY26'):px}} |

In a Cleveland Clinic study 47.6% stopped over money and 14.6% over side effects. A Goldman survey of doctors says much the same. The CEO says side effects are the main reason. So staying on longer adds little. Choosing it in the first place adds more. Nobody publishes a forecast for that, so 12% of patients on a gentle drug alone is my guess.

**Its place in the queue.** I give petrelintide 22% of that group in the base case, below an even third. Novo's cagrilintide alone took off 11.8% in 68 weeks and about 1% of people stopped. Lilly's eloralintide reached 9.5% to 20.1%.

**The price is falling.** Here is the path so far, and mine.

| US price for a month | US$ |
|---|---|
| List price before November 2025 | over 1,000 |
| White House deal, cash price | 350, heading to 245 |
| Medicare | 245 |
| Glemway in cash from January 2027, after the first month | 299 |
| My base for petrelintide: 2027 level, then 2030 launch, then 2035 | {{R('u_p','Base','FY27'):n}}, {{R('u_p','Base','FY30'):n}}, {{R('u_p','Base','FY35'):n}} |

The number of people grows as the price falls. Morgan Stanley counted 8 million in the US in 2025 and expects 30 million in 2035. I use the same 30 million. A step down from 255 to 200 cuts the weighted value to {{R('tw_step','Base','FY26'):px}}. Two steps, to 150, cut it to {{R('tw_step2','Base','FY26'):px}}.

![Net US price a month assumed for petrelintide, US$](charts/us_price.png)

| Petrelintide, if approved | Bear | Base | Bull |
|---|---|---|---|
| Chance of approval (industry record for this stage: 57%) | {{K('ps','Bear'):p}} | {{K('ps','Base'):p}} | {{K('ps','Bull'):p}} |
| First sales | {{K('ln','Bear'):yr}} | {{K('ln','Base'):yr}} | {{K('ln','Bull'):yr}} |
| People on obesity drugs, US, 2035 | {{K('us35','Bear'):n}}M | {{K('us35','Base'):n}}M | {{K('us35','Bull'):n}}M |
| Share on a gentle drug alone | {{K('cls','Bear'):p}} | {{K('cls','Base'):p}} | {{K('cls','Bull'):p}} |
| Petrelintide's part of that | {{K('shr','Bear'):p}} | {{K('shr','Base'):p}} | {{K('shr','Bull'):p}} |
| Chance the partners launch it after approval | {{R('f_go','Bear','FY26'):p}} | {{R('f_go','Base','FY26'):p}} | {{R('f_go','Bull','FY26'):p}} |
| Best year of world sales, alone | not launched | US${{R('f_pkw','Base','FY26')/1000:n1}}B | US${{R('f_pkw','Bull','FY26')/1000:n1}}B |
| The same for the combination | not launched | US${{R('f_pkc','Base','FY26')/1000:n1}}B | US${{R('f_pkc','Bull','FY26')/1000:n1}}B |
| Best year to Zealand, petrelintide alone | none | US${{R('f_pkz','Base','FY26'):n}}M | US${{R('f_pkz','Bull','FY26'):n}}M |

For scale: after the March result KBC used a peak of US$7B and ZKB used CHF 1B, for petrelintide alone. My bull has US${{R('f_pkw','Bull','FY26')/1000:n1}}B alone and US${{(R('f_pkw','Bull','FY26')+R('f_pkc','Bull','FY26'))/1000:n1}}B with the combination, which is above both.

**The base case sits close to a cliff.** The drug's profit there is less than twice the cost still to pay, so the partners might stop. I use a chance, not a switch. What the drug earns lies anywhere from zero to twice my estimate, about the size of past forecast errors. The partners launch if it beats the cost. A 5% smaller share now costs DKK {{V('val','W')-R('tw_shr95','Base','FY26'):n}} a share. With the old switch it cost about 20.

### What Roche pays, and when

| Item | US$ | When | How sure |
|---|---|---|---|
| Phase 3 start, less CT-388 rights | +400M net | Q4 2026 | Booked |
| Second anniversary | +125M | May 2027 | Certain, by contract |
| Last CT-388 payments to Roche | -175M | 2027 | Certain, and not on the balance sheet |
| Phase 3b start | +575M | CFO said 2027, in December 2025 | {{R('f_q575','Bear','FY26'):p}}, {{R('f_q575','Base','FY26'):p}} and {{R('f_q575','Bull','FY26'):p}} at any time. {{(V('prob','Bear')*R('f_q575','Bear','FY26')+V('prob','Base')*R('f_q575','Base','FY26')+V('prob','Bull')*R('f_q575','Bull','FY26')):p}} weighted |
| Approval and other steps | about +75M | 2030 | Only if approved and launched |
| Sales steps | up to +2,400M | 2031 and later | Steps are secret. I assume 200M at US$1B of yearly sales up to all of it at US$10B |

**Would Roche pay it?** Only if the drug is worth it to Roche. In my base case Roche's half of the profit, its sales elsewhere and its share of the combination are worth about US${{R('f_rw','Base','FY26'):n}}M today. The trials and other payments still ahead cost it US${{R('f_rc','Base','FY26'):n}}M, before the US$575M. So the payment is unlikely there and likely in the bull. In December 2025 the finance chief said 2027. The medical chief said Phase 3b follows the filing, which means 2029. He was replaced this December. If the money never comes, my value is {{R('tw_b0','Base','FY26'):px}}. If it comes in 2027 for certain, it is {{R('tw_b1','Base','FY26'):px}}, after half of that trial's cost.

### Survodutide

The headline is 16.6% weight loss. Counting everyone who started, it was 13% against 5% on placebo. So the drug itself did about 8 points. About 19% stopped over stomach trouble. I give it {{K('svs','Base'):p}} of US patients. The liver use looks better: 84% of people cut liver fat by at least 30%, against 24% on placebo. Most of its {{(V('prob','Bear')*R('v_sur','Bear','FY26')+V('prob','Base')*R('v_sur','Base','FY26')+V('prob','Bull')*R('v_sur','Bull','FY26')):px}} comes from there. A first look at the large liver trial is due in 2027.

### Rare disease drugs

- **Glepaglutide (short bowel):** approved in the EU on 12 November 2026. Refused in the US in December 2024. A new trial of 90 people ends in October 2028. The rival drug sold about JPY 146B last year.
- **Dasiglucagon (babies with low blood sugar):** the FDA accepted it again on 21 December 2026 and should decide by the end of June 2027. Only 180 to 300 babies a year are born with this in the US and EU, so I count at most US$60M of sales.

## Growth, margins and cash

**Does it grow 15% a year? No. It fails over five years, and over ten.** The test uses the bull case.

| Reported revenue, growth a year | Bear | Base | Bull |
|---|---|---|---|
| Five years, FY26 to FY31 | {{(R('rev','Bear','FY31')/R('rev','Bear','FY26'))**.2-1:p}} | {{(R('rev','Base','FY31')/R('rev','Base','FY26'))**.2-1:p}} | {{(R('rev','Bull','FY31')/R('rev','Bull','FY26'))**.2-1:p}} |
| Ten years, FY26 to FY36 | {{(R('rev','Bear','FY36')/R('rev','Bear','FY26'))**.1-1:p}} | {{(R('rev','Base','FY36')/R('rev','Base','FY26'))**.1-1:p}} | {{(R('rev','Bull','FY36')/R('rev','Bull','FY26'))**.1-1:p1}} |

The start year holds US$700M from Roche, which makes the five-year number look worse than the business is. But there is also nothing to build on. Petrelintide launches in 2030 at the earliest and adds no profit by 2031, even in the bull. Without lump sums revenue grows fast, but from {{R('rev','Base','FY26')-R('rev_mil','Base','FY26'):m}}, so I do not count that.

**What kind of holding is this?** It is a cash box with an option on one drug. It is not a company that builds year by year, and not a mature royalty company. It could be worth several times more, but only if one trial in late 2028 goes well and people then choose the drug. Judge it as a trial bet: value after success, times the odds. For a list of steady growers it does not belong, whatever its price signal says.

| Base case, after chances | FY24 | FY25 | FY26 | FY27 | FY28 | FY31 | FY36 |
|---|---|---|---|---|---|---|---|
| Revenue | {{HA('Total revenue','2024-12-31'):m}} | {{HA('Total revenue','2025-12-31'):m}} | {{R('rev','Base','FY26'):m}} | {{R('rev','Base','FY27'):m}} | {{R('rev','Base','FY28'):m}} | {{R('rev','Base','FY31'):m}} | {{R('rev','Base','FY36'):m}} |
| Operating result | {{HA('Operating income','2024-12-31'):m}} | {{HA('Operating income','2025-12-31'):m}} | {{R('ebit','Base','FY26'):m}} | {{R('ebit','Base','FY27'):m}} | {{R('ebit','Base','FY28'):m}} | {{R('ebit','Base','FY31'):m}} | {{R('ebit','Base','FY36'):m}} |
| Free cash flow | {{HA('Free cash flow (CFO less capex)','2024-12-31'):m}} | {{HA('Free cash flow (CFO less capex)','2025-12-31'):m}} | {{R('fcf','Base','FY26'):m}} | {{R('fcf','Base','FY27'):m}} | {{R('fcf','Base','FY28'):m}} | {{R('fcf','Base','FY31'):m}} | {{R('fcf','Base','FY36'):m}} |
| Cash, year end | {{HA('Cash, restricted cash and marketable securities','2024-12-31'):m}} | {{HA('Cash, restricted cash and marketable securities','2025-12-31'):m}} | {{R('cash','Base','FY26'):m}} | {{R('cash','Base','FY27'):m}} | {{R('cash','Base','FY28'):m}} | {{R('cash','Base','FY31'):m}} | {{R('cash','Base','FY36'):m}} |

These are averages over success and failure. No real year will look like them.

**Where the cash goes by the end of 2028** (weighted, no lucky income):

| | DKK a share |
|---|---|
| Cash today, plus the Roche payment this quarter | {{((V('prob','Bear')*R('v_cash','Bear','FY26')+V('prob','Base')*R('v_cash','Base','FY26')+V('prob','Bull')*R('v_cash','Bull','FY26'))+(V('prob','Bear')*R('v_q4','Bear','FY26')+V('prob','Base')*R('v_q4','Base','FY26')+V('prob','Bull')*R('v_q4','Bull','FY26'))):px}} |
| Anniversary payment, less CT-388 rights and Generate | -DKK {{-(125*K('fx')-175*K('fx')-30*K('fx'))/shares:n}} |
| Petrelintide and combination trials, half share | -DKK 40 |
| Own research, rare drugs, overhead | -DKK 69 |
| Interest, less tax | DKK 8 |
| Left at the end of 2028, before DKK 5 of debt | {{(V('prob','Bear')*R('f_cash28x','Bear','FY26')+V('prob','Base')*R('f_cash28x','Base','FY26')+V('prob','Bull')*R('f_cash28x','Bull','FY26'))/shares:px}} |

- **Costs keep climbing.** They were 1.3B in 2024 and 2.1B in 2025. Guidance for 2026 is 2.7B to 3.0B, and I have {{R('rnd','Base','FY26')+R('sga','Base','FY26'):m}}. I expect {{R('rnd','Base','FY27')+R('sga','Base','FY27'):m}} in 2027 and {{R('rnd','Base','FY28')+R('sga','Base','FY28'):m}} in 2028. The company gives its 2027 figure on 25 February.
- **I count near-certain spending in full.** Money that leaves before the main result is valued at the 2.1% that cash earns, not at 11%. That takes DKK {{-(V('prob','Bear')*R('v_low','Bear','FY26')+V('prob','Base')*R('v_low','Base','FY26')+V('prob','Bull')*R('v_low','Bull','FY26')):n}} off the value. Doing the same for 2029 and 2030 would take off about DKK 12 more. I do not, because those costs can still be cut.
- **A win also eats cash.** If petrelintide is approved in the base case, cash falls to about {{R('f_mincs','Base','FY26'):m}} before profits arrive. So do not expect large payouts to holders in either outcome.
- **If it fails,** about {{R('f_cf29','Base','FY26'):m}} is left at the end of 2029. I assume the board halves its costs and wastes {{K('waste','Base'):p}} of the rest on weak deals. Research is never more than the cash can pay for until 2036. In the bear case that leaves only {{R('f_keff','Bear','FY26'):p}} of it.
- **Tax.** Old losses are nearly used. Later profit is taxed at 22%, and losses can cover only 60% of a year's profit.
- **Own research.** Zealand plans about 5B over five years. Drug makers as a group earn less on research than my 11% rate, so I value each krone at {{K('kres','Bear'):n2}}, {{K('kres','Base'):n2}} and {{K('kres','Bull'):n2}}.

![Cash at year end, DKK bn. Solid: petrelintide is approved. Dashed: it fails](charts/cash_paths.png)

## Valuation and scenarios

Each cash flow is multiplied by the chance of getting that far, then discounted at {{K('wacc'):p}}. A multiple of sales means nothing here.

- **Bear ({{V('prob','Bear'):p}}).** Prices fall 9% a year. Novo and Lilly take the small market for gentle drugs. Approved or not, petrelintide alone would lose money, so nobody sells it. The combination is not worth a Phase 3. Cash goes into trials, staff and weak deals. **You lose about {{abs(V('UP','Bear')):p}}.**
- **Base ({{V('prob','Base'):p}}).** Petrelintide has two chances in three and launches in 2030. If the partners go ahead, it becomes a US$1.4B drug at my first estimate. The Phase 3b money probably never comes. Survodutide earns a modest royalty.
- **Bull ({{V('prob','Bull'):p}}).** Phase 3 lands near 15%. Roche has an even chance of paying for Phase 3b in 2027. Prices settle and the combination works. This is the case in which management delivers on time.

**Where these odds come from.** Not from feel. The inputs fall into seven groups that nothing ties together. In each, my low, middle and high values get 25%, 50% and 25%. That makes 2,187 mixes. Each mix counts for the case whose value is nearest. A full bull needs all seven at once, which happens once in 16,000. Even "nearer to the bull than to the base" happens only {{V('prob','Bull'):p}} of the time.

| From base to bull, one step at a time | Adds, DKK a share |
|---|---|
| Base case | 171 |
| A better petrelintide trial: more people choose it and stay | +119 |
| US prices fall 4% a year, not 7% | +159 |
| 38 million US patients in 2035, not 30 million | +152 |
| The combination works | +65 |
| Survodutide does well | +63 |
| The rare drugs do well | +33 |
| Own research earns more than it costs | +54 |
| **Bull case** | **{{V('val','Bull'):px}}** |

**The weak side of that rule.** It rounds good but not great outcomes down to the base. The plain average of the 2,187 mixes is DKK 214, not {{V('val','W'):px}}. On that average I would start buying up to DKK 230, just under the price, so the signal would still be Watch. I wrote the rule down before I saw this, and I kept it.

**What would change the signal.** Each line reruns the whole model.

| Change | Weighted value | Start buying, up to | Signal at {{price:px}} |
|---|---|---|---|
| Own research returns nothing | DKK 115 | DKK 120 | Avoid |
| Survodutide earns nothing | DKK 139 | DKK 149 | Avoid |
| US price two steps lower | DKK 144 | DKK 152 | Avoid |
| Petrelintide certain to fail | DKK 148 | DKK 156 | Avoid |
| Only 5% choose a gentle drug alone, in every case | DKK 150 | DKK 159 | Avoid |
| US price one step lower | DKK 152 | DKK 161 | Avoid |
| Discount rate 13% | DKK 162 | DKK 177 | Avoid |
| Petrelintide gets a 5% smaller share | DKK 168 | DKK 181 | Avoid |
| Dollar 10% weaker | DKK 170 | DKK 182 | Avoid |
| Approval odds at the 57% industry record in every case | DKK 172 | DKK 184 | Avoid |
| Costs 0.4B a year higher in 2027 and 2028 | DKK 168 | DKK 185 | Avoid |
| **As modelled** | **DKK 177** | **DKK 191** | **Watch** |
| Dollar 10% stronger | DKK 184 | DKK 200 | Watch |
| Discount rate 9% | DKK 195 | DKK 204 | Watch |
| Petrelintide certain to be approved | DKK 190 | DKK 206 | Watch |
| Phase 3b milestone paid in 2027 for certain | DKK 210 | DKK 212 | Watch |
| US price holds at 299 | DKK 204 | DKK 219 | Watch |
| Own research earns back what it costs | DKK 203 | DKK 219 | Watch |
| An even third of that group | DKK 223 | DKK 240 | Start buying |
| Bull odds of 10%, taken from the base | DKK 222 | DKK 243 | Start buying |
| The reviewer's odds: 38%, 47% and 15% | DKK 222 | DKK 245 | Start buying |
| Half as many again choose a gentle drug | DKK 230 | DKK 248 | Start buying |
| My first odds: 35%, 45% and 20% | DKK 258 | DKK 286 | Start buying |

Watch is a close call against Avoid. With the case odds not rounded, the value is {{R('tw_exact','Base','FY26'):px}} and the signal still Watch. With the bull at 2% instead of 3% it is Avoid.

**A takeover.** I give a bid before the main result a chance of {{K('qbid','Bear'):p}}, {{K('qbid','Base'):p}} and {{K('qbid','Bull'):p}}. A buyer pays what the company is worth in that case, plus half of the overhead and research it can save. That adds DKK {{(V('prob','Bear')*R('v_bid','Bear','FY26')+V('prob','Base')*R('v_bid','Base','FY26')+V('prob','Bull')*R('v_bid','Bull','FY26')):n}} a share. Any buyer must live with Roche as partner. A price like Metsera's US$10B is in no case. A 5% chance of it would add about {{.05*(10000*K('fx')/shares/1.11**1.5+(V('prob','Bear')*R('v_cash','Bear','FY26')+V('prob','Base')*R('v_cash','Base','FY26')+V('prob','Bull')*R('v_cash','Bull','FY26'))+(V('prob','Bear')*R('v_q4','Bear','FY26')+V('prob','Base')*R('v_q4','Base','FY26')+V('prob','Bull')*R('v_q4','Bull','FY26'))-V('val','W')):px}}.

**Cross-check.** The standard reverse test gives no answer here, because last year's sales were almost all one-off payments. Failed drug companies often trade below their cash. In the bear case Zealand is worth {{V('val','Bear'):px}} today. Grown at 11% to the end of 2029, that is {{V('val','Bear')*1.11**3.02*shares/R('f_cf29','Bear','FY26'):p}} of the cash left then.

![Free cash flow and net cash by scenario](charts/cash.png)

## Catalysts and entry

What each result would do to my numbers, in today's money:

| When | Event | Result, and my odds | Start buying after it | Signal at today's price |
|---|---|---|---|---|
| 25 February 2027 | Cost guidance for 2027 | About 3.0B or less | up to DKK 195 | Watch |
| | | 3.7B or more | up to DKK 185 | Avoid |
| **May 2027 (registry date)** | Novo: cagrilintide alone | Close to its earlier 11.8% (70%) | DKK 157 to 209 | Watch |
| | | Clearly better (30%) | DKK 125 to 166 | Avoid |
| March 2028 | Petrelintide with enicepatide, Phase 2 | Works (45%) | up to DKK 201 | Watch |
| | | Does not (55%) | up to DKK 180 | Avoid |
| October to December 2028 | The main petrelintide results | Approval then certain ({{(V('prob','Bear')*R('f_ps','Bear','FY26')+V('prob','Base')*R('f_ps','Base','FY26')+V('prob','Bull')*R('f_ps','Bull','FY26')):p}}) | DKK 154 to 206 | Watch |
| | | Failure certain | DKK 117 to 156 | Avoid |

**No single event on this list brings my range up to the price.** Certain approval and a good cagrilintide result together reach DKK 231, which is about today's price. Add a combination that works and it is DKK 242. Also due: a US decision on dasiglucagon by the end of June 2027, and a first look at the survodutide liver trial in 2027.

**Chart.** The price is {{abs(T['dd_high']):p}} below its 52-week high and {{abs(T['price']/T['sma200']-1):p}} below a falling 200-day average. It has moved sideways near its 50-day average for a month. It fell 36% and 23% in single days this year. There is no hurry. If you follow it, wait for May 2027.

## Main risks to owning it

- **Being third.** Novo and Lilly can set the price and sign the insurers before petrelintide exists as a product.
- **Roche decides.** It runs the trials and has a stronger drug ahead in the queue. Zealand cannot launch alone.
- **The cash earns little and invites spending.** The company bought back 1.3B of its shares this year at an average of 295, 27% above today's price.
- **Patents.** The listed ones end in 2037. The CEO says protection runs into the 2040s and gives no detail. I assume 2042 in the base case, after an extension.

**It is three years on and the stock is down {{abs(V('UP','Bear')):p}}. What happened?** Cagrilintide reported first and Novo sold it for US$150 a month. ZUPREME-3 worked, at 11%, but nobody saw a reason to sell it. Roche put its money behind enicepatide and never started Phase 3b. Zealand had spent {{16156-R('f_cash28x','Bear','FY26'):m}}, net of interest and the last Roche payment, by the end of 2028. It then bought a company nobody else wanted. The money comes from my bear case. The events are my illustration.

**What would make me buy more.** Cagrilintide alone below 12% with side effects worse than petrelintide's. Phase 3b started and paid. A large insurer paying for gentle drugs over the long term. Or a price inside {{ZN('more')}}.

**What would end my interest.** A US net price for obesity drugs below US$150 a month before 2029. Roche delaying or cutting ZUPREME-3 or ZYNERGY. Yearly operating costs above 4.0B before the main result. A large purchase of another company. None of these happens in my base case.

## What I could not verify

- **The trial budget.** The company refuses to give it. I use 7,000 people at US$75,000 each, from a published median of US$41,000 a decade ago. The 2027 and 2028 totals include DKK 150M a year that I cannot tie to a named project.
- **Phase 3b.** No source says what counts as its start, or gives a date since December 2025.
- **Forecast errors.** The study behind my chance of a launch was read through a quotation, not in full.
- **Sales steps and royalty bands** with Roche and Boehringer. Both are secret.
- **How many people want a gentle, weaker drug.** No forecast exists. This matters most of all.
- **Weak sources.** The Morgan Stanley patient count and the order-of-entry study were read through search extracts. Call quotes come from machine transcripts.
- **European prices and patient numbers,** and the survodutide patents. My own fill-ins, marked in the Inputs tab.
- **The planned Danish tax cut** is not law. At 20% tax the weighted value would be {{R('tw_tax19','Base','FY26'):px}}.

_(Sources for every figure are in the Sources and Inputs tabs of model.xlsx and in data/research.md. This is research, not personal financial advice.)_
