# Oculis (OCS): one trial decides it, and the price already pays for a win

> **Verdict: WATCH at {{price:px2}}, for one dated event only.** On price alone the shares are too dear. My weighted value is {{V('val','W'):px2}}. I would start buying at **{{ZV('start',0):px2}} to {{ZV('start',2):px2}}** and buy more at **{{ZV('more',0):px2}} to {{ZV('more',2):px2}}**. The event is PIONEER-1, the trial that decides the case. The company expects it around year-end 2027, and I plan for mid-May 2028. I give a win {{R('z_p1_w','Base','FY26'):p}}. After a win my start range would reach today's price: {{R('z_aPwl','Base','FY26'):px2}} to {{R('z_aPwt','Base','FY26'):px2}}. After a failure it would be about {{R('z_aPll','Base','FY26'):px2}} to {{R('z_aPlt','Base','FY26'):px2}}. A stricter test, shown below, does not reach today's price even after a win. Confidence: low. Prices as of {{date:d}}.

**The dry eye result in early January hardly matters.** My weighted value would be {{R('z_t_plw','Base','FY26'):px2}} after a win and {{R('z_t_pll','Base','FY26'):px2}} after a failure. What decides this company is whether privosegtor saves sight, how many patients get it in time, and at what price.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| Chance PIONEER-1 wins | {{R('z_p1_be','Base','FY26'):p}} | {{R('z_p1','Base','FY26'):p}} | {{R('z_p1_bu','Base','FY26'):p}} | {{R('z_p1_w','Base','FY26'):p}} |
| Value per share today | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} | {{V('val','W'):px}} |
| If PIONEER-1 wins | {{R('z_win_be','Base','FY26'):px}} | {{R('z_win','Base','FY26'):px}} | {{R('z_win_bu','Base','FY26'):px}} | {{R('z_win_w','Base','FY26'):px}} |
| If PIONEER-1 fails | {{R('z_lose_be','Base','FY26'):px}} | {{R('z_lose','Base','FY26'):px}} | {{R('z_lose_bu','Base','FY26'):px}} | {{R('z_lose_w','Base','FY26'):px}} |
| Against price | {{V('UP','Bear'):pp}} | {{V('UP','Base'):pp}} | {{V('UP','Bull'):pp}} | {{V('UP','W'):pp}} |
| Share price in 5 years | {{V('p5','Bear'):px}} | {{V('p5','Base'):px}} | {{V('p5','Bull'):px}} | {{V('p5','W'):px}} |
| Yearly return, 5 years | {{V('irr5','Bear'):p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return, 10 years | {{V('irr10','Bear'):p}} | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

_(The company reports in Swiss francs. I turn every franc figure into dollars at one rate: 1.1563 dollars, European Central Bank, 24 December 2026.)_

**How to read the win and failure rows.** {{R('z_p1_w','Base','FY26'):p}} of the time you hold something worth {{R('z_win_w','Base','FY26'):px2}} today, and otherwise {{R('z_lose_w','Base','FY26'):px2}}. Together that is {{V('val','W'):px2}}. The average win counts the bull case more, because a win is likelier there. No single future looks like the average.

{{BUYZONE}}

**Why Watch and not Avoid.** The rule allows Watch in two ways, and I tested both.

- **By price: no.** Watch reaches 25% above the start range, which is {{1.25*ZV('start',2):px2}}. The price is {{price/ZV('start',2)-1:p}} above the range.
- **By a dated event: yes, narrowly.** After a PIONEER-1 win the range would hold today's price. On the stricter test it would be {{R('z_aSl','Base','FY26'):px2}} to {{R('z_aSt','Base','FY26'):px2}}, and it would not.

**What to do.** Buy nothing now. A win does not promise a bargain either: the shares would jump that morning, before you could buy. Even if I knew today that PIONEER-1 will win, the shares would be worth {{R('z_t_p1w','Base','FY26'):px2}}, a little less than they cost.

## The case in five points

1. **The evidence is 29 people.** 15 got the drug at the dose that goes forward and 14 a dummy drip. On average they read 48.1 against 30.0 more pale letters after three months (p=0.004). On the measure PIONEER-1 uses, gaining 15 letters or more, it was 14 of 15 against 8 of 13, and p=0.069.
2. **A similar drug looked hopeful, then failed.** Erythropoietin was tested in the same disease, at the same ages, on top of the same steroid drip. 108 people, no effect.
3. **There are fewer patients than the company says.** The best US study points to about 13,300 new cases a year, not over 30,000. In insurer records only 18.2% got a steroid drip within 30 days.
4. **The cash lasts until the answer, but little is left if it is no.** I count {{R('z_cs1n','Base','FY26'):m}} when PIONEER-1 reports. After a failure, holders get about {{R('z_c1','Base','FY26'):px2}} a share if the company closes at once, and {{R('z_c2','Base','FY26'):px2}} if it first spends another year.
5. **The dry eye trial rests on weaker ground than it did.** The paper behind its gene test was retracted in 2024. That does not touch privosegtor, which is another drug. Win or lose, it moves my value by {{R('z_t_plw','Base','FY26')-R('z_t_pll','Base','FY26'):px2}}.

![Value per share today if PIONEER-1 fails or wins](charts/futures.png){3.8}

## Where I differ from the market, and why the market may be right

**The market's view.** Ten analysts follow the shares and all say buy. Their average target is $35.34, about four times the price. For 2029 they expect about $80M of sales, and for 2030 about $313M, if their figures are in francs. I see no US launch before the second half of 2030: PIONEER-2 opens only in the second quarter of 2027, and the company plans to file on both trials. If the drug is approved, my base sells {{R('z_sl2030','Base','FY26'):m}} in 2030 and {{R('z_sl2031','Base','FY26'):m}} in 2031. On losses we are close. For 2026 they have $1.63 a share, and I have {{-R('ni','Base','FY26')/59.5:px2}}.

**What today's price needs.** One change at a time, with the rest of my model as it is. No chance of a win is high enough alone.

| Today's price is fair if | Needed | Mine |
|---|---|---|
| The shares on the day of a win reach | {{R('z_n_win','Base','FY26'):px2}} | {{R('z_win28_w','Base','FY26'):px2}} |
| Or a buyer is certain after a win and pays, on top of cash | {{R('z_n_bp','Base','FY26'):m}} | {{R('z_qto','Base','FY26'):p}} chance of {{K('bp'):m}} in base |
| Or the drug's price or patient number is, times mine | {{R('z_n_px','Base','FY26'):n1}} | 1.0 |

**What the market pays after such trials.** On the day of a win, today's price needs a company worth about {{R('z_n_winv','Base','FY26'):m}}, cash included. Beside that:

| | What happened | Business value today |
|---|---|---|
| Belite | Won, under FDA review | $4.7B |
| Viridian | Won, approved June 2026 | $3.9B |
| Ocular | Won one final trial, February 2026 | $0.8B |
| Aldeyra | Refused three times by the FDA | $22M |

**Why the market may be right.**

- **The shares could jump past my value on a win.** Viridian and Belite are worth about twice what today's price needs. If Oculis were valued like them on that day, the shares would be cheap now, even at my odds. This is the best argument for the shares. But Oculis would have one win of two on that day, and fewer patients, and Ocular shows that a win can also be worth little.
- **Buyers have paid up for eye drugs still in trials.** J&J paid $2.2B up front for Ollin in November 2026. If a buyer is certain after a win and pays that, my value is {{R('z_t_b22','Base','FY26'):px}}.
- **The FDA is helpful.** It agreed the PIONEER-1 design in writing and gave the drug Breakthrough status.
- **A specialist fund, TCGX, put in $50M on 7 December** at $9.25, just above the market.

## If the future arrives: I count no big idea on top

For most companies on this list I add a big idea, larger than the bull case. Here I dropped it. The idea was that privosegtor also works in sudden attacks of multiple sclerosis (MS) and in NAION, a stroke of the eye nerve, and sells about $2B a year. But that is my bull case with wider use working, and the bull already counts it at {{K('q_x','Bull'):p}}. The two are worth about the same today: $27 a share for that bull, and $27 to $31 for the idea. Adding it again counts one future twice. The chief executive says MS attacks could be a "multi-billion dollar" market. No patient data supports that yet, and insurers refuse to pay for Acthar, the drug that already sells for MS attacks at such a price. I found no larger idea with a source behind it.

## The business

Oculis is a Swiss company with about 60 people and nothing on sale.

### Privosegtor: does it work?

Optic neuritis is an attack on the eye nerve, often the first sign of MS. Sight mostly returns, but some nerve cells die. A steroid drip speeds recovery and does not change where it ends. Nothing approved protects the nerve. Privosegtor is a drip given with the steroid.

**Why I am careful with the first trial.** Safety was its main goal. The treated group began with better sight on the normal chart (54.1 letters against 42.6), though close on the pale one (19.4 against 17.8). The company worked out the 15-letter result after the fact.

**Others who tried.** Erythropoietin failed. Opicinumab missed. A drug for NAION failed in 725 people. Phenytoin cut nerve loss by 30% in 86 people ten years ago, and I found no final trial since.

**How I set the odds.** I use one chain, and each step counts once.

1. **The start.** {{K('prior'):p}} of eye and nerve drugs that enter mid-stage trials truly work. I chose that figure because a typical drug run through this chain then gives back the published record: 16.6% of eye drugs and 12.3% of nerve drugs reach approval.
2. **A cut for the class.** Nobody has yet confirmed a drug that saves the eye nerve. I halve the odds. That is judgment.
3. **The 29-person trial.** A typical mid-stage win multiplies the odds by 15. I allow this one less, by a standard test of what a small trial shows.
4. **PIONEER-1, then PIONEER-2.** Each is won {{K('pow'):p}} of the time if the drug works.
5. **The FDA.** It approves {{K('p3'):p}} of filings.

| | Bear | Base | Bull |
|---|---|---|---|
| Result I weigh | 15-letter gain, p=0.069 | Between the two | Average letters, p=0.004 |
| It multiplies the odds by | {{K('bf','Bear'):n1}} | {{K('bf'):n1}} | {{K('bf','Bull'):n1}} |
| The drug truly works | {{R('z_q_be','Base','FY26'):p}} | {{R('z_q','Base','FY26'):p}} | {{R('z_q_bu','Base','FY26'):p}} |
| PIONEER-1 wins | {{R('z_p1_be','Base','FY26'):p}} | {{R('z_p1','Base','FY26'):p}} | {{R('z_p1_bu','Base','FY26'):p}} |
| PIONEER-2 wins after that | {{R('z_p2_be','Base','FY26'):p}} | {{R('z_p2','Base','FY26'):p}} | {{R('z_p2_bu','Base','FY26'):p}} |
| If it fails, the FDA accepts one win | {{R('z_q1_be','Base','FY26'):p}} | {{R('z_q1','Base','FY26'):p}} | {{R('z_q1_bu','Base','FY26'):p}} |
| Approved | {{R('z_p_be','Base','FY26'):p}} | {{R('z_p','Base','FY26'):p}} | {{R('z_p_bu','Base','FY26'):p}} |

The weighted chance of approval is {{R('z_p_w','Base','FY26'):p}}. Eye drugs that enter final trials reach 46.7%, so I stand well below them. Without the cut for the class my value is {{R('z_t_cls1','Base','FY26'):px2}}.

**One trial or two?** In February 2026 two FDA leaders wrote that one final trial plus other evidence is now the default. The agency can still ask for two. The chief executive said in November that two studies are "aligned with FDA", because 300 people must have had the drug and PIONEER-1 gives it to 140. I found no FDA paper on it. So I expect two trials. If the second fails, one win may still do: the FDA approved Syfovre in 2023 after one win and one miss. But a failure is evidence against the drug, so I give that a small chance. If two wins are always needed, my value is {{R('z_t_two','Base','FY26'):px2}}. If one is always enough, {{R('z_t_one','Base','FY26'):px2}}.

**Is the trial big enough?** By my sum, it wins 82% of the time if 80 in 100 respond on the drug, and 53% if 75 do. So I use {{K('pow'):p}}.

### Who really gets treated

| US, if approved | Bear | Base | Bull | The company's view |
|---|---|---|---|---|
| New cases a year | {{K('cases','Bear'):n}} | {{K('cases'):n}} | {{K('cases','Bull'):n}} | Over 30,000 |
| Reached in time and sent to a drip | {{K('reach','Bear'):p}} | {{K('reach'):p}} | {{K('reach','Bull'):p}} | All |
| Of those, treated | {{K('take','Bear'):p}} | {{K('take'):p}} | {{K('take','Bull'):p}} | All |
| Patients a year at peak | {{R('z_peak_be','Base','FY26'):n}} | {{R('z_peak','Base','FY26'):n}} | {{R('z_peak_bu','Base','FY26'):n}} | 30,000 |
| Net price at launch | ${{K('px0','Bear')*1000:n}} | ${{K('px0')*1000:n}} | ${{K('px0','Bull')*1000:n}} | $100,000 to $400,000 |
| Peak US sales, launch price | {{R('z_pkus_be','Base','FY26'):m}} | {{R('z_pkus','Base','FY26'):m}} | {{R('z_pkus_bu','Base','FY26'):m}} | About $3B, my reading of its slides |

- **Cases.** The company's rate comes from US soldiers. A study of a whole US county gives 3.9 per 100,000 people a year. Management also counts about 90,000 people in 2025 insurance claims, then says "we don't have a precise number". Claims can include old cases and wrong diagnoses. I need new cases, so I do not use that figure.
- **Time.** PIONEER-1 takes people within 12 days. One expert centre sees half its patients within four days. Most patients start elsewhere, and 60% of people sent to one clinic with "optic neuritis" had something else.
- **Today's drip.** I assume a drug that saves sight would lift the 18.2%. If it does not, my value is {{R('z_t_c18','Base','FY26'):px2}}.
- **Price.** I set one price per case from what is on record. Bear: Medicare paid $73,093 for each filled Acthar prescription in 2024, before rebates. Rare-disease drugs give up about 20% of the list price, so about $60,000. Base: the chief executive uses $100,000. Less the same 20%, that is ${{K('px0')*1000:n}}. Bull: all $100,000 is kept. Three insurers' 2026 policies call Acthar not medically necessary for MS attacks and optic neuritis, because it does not beat steroids. Privosegtor must show that it does. At double my price the value is {{R('z_t_px2','Base','FY26'):px2}}, at half {{R('z_t_pxh','Base','FY26'):px2}}.
- **Wider use.** An MS trial starts at the end of 2027. The NAION trial has no design, and Dompé is ahead there. I give either a {{K('q_x'):p}} chance in base after approval.

### What protects sales in the mid 2030s?

The molecule patent ends in 2031. US law can add five years at most, so 2036. If approval comes in the second half of 2030, rare-disease status blocks copies until the second half of 2037. After that only the dosing patents protect it. They run to 2040 and are mostly not granted yet. I give them a {{K('q_pat'):p}} chance in base. If they fail, my value is {{R('z_t_pat0','Base','FY26'):px2}}. If they hold, it is {{R('z_t_pat1','Base','FY26'):px2}}. The base company has about seven good years, and that is why I pay only {{K('x_m'):n}} times 2034 sales for it.

### Licaminlimab: the January result

PREDICT-1 tests an eye drop in 176 people with dry eye. Two-thirds carry a gene type called CC, which about one in five Europeans have. The result is due in early January 2027.

**What was retracted.** One paper: "Pharmacogenomic Analysis of Response to... Licaminlimab (OCS-02) in Dry Eye Disease", by Donnenfeld and others, in the journal Cornea. It has nothing to do with privosegtor. PubMed marks it "RETRACTED ARTICLE", with a notice of 1 October 2024. The paper held the gene result of the first trial: discomfort fell by 29.5 points in **four** treated carriers. I could not open the notice. Retraction Watch, a public list, gives the reason as unreliable data. Oculis still cites the finding, and I found no mention of the retraction.

**What the trial still rests on.** Two things:

- The main paper of that first trial, which stands. The drop beat a dummy by 4.3 points in 134 people (p=0.04). It says nothing about genes.
- A second trial, from a company release only. It missed overall. In 12 treated and 10 untreated carriers, the eye surface improved. At the usual 95% range that includes no effect.

| | Weighted value | Start buying | Buy more below |
|---|---|---|---|
| PREDICT-1 wins | {{R('z_t_plw','Base','FY26'):px2}} | {{R('z_aLwl','Base','FY26'):px2}} to {{R('z_aLwt','Base','FY26'):px2}} | {{R('z_aLwm','Base','FY26')*0.75:px2}} |
| PREDICT-1 fails | {{R('z_t_pll','Base','FY26'):px2}} | {{R('z_aLll','Base','FY26'):px2}} to {{R('z_aLlt','Base','FY26'):px2}} | {{R('z_aLlm','Base','FY26')*0.75:px2}} |
| It wins and a partner pays $300M up front | {{R('z_t_l300','Base','FY26'):px2}} | {{R('z_t_l300_l','Base','FY26'):px2}} to {{R('z_t_l300_t','Base','FY26'):px2}} | |

**Why a win adds so little.** Three more trials must follow, and the company has not funded them. Novartis is owed up to CHF 76.9M and a royalty. Dry eye drops can sell poorly: Tyrvaya reached $42M a year. I assume a licence worth {{R('z_lic','Base','FY26'):m}} in base and {{R('z_lic_bu','Base','FY26'):m}} in bull. The shares may still jump that day. I would not bet on it.

**OCS-01, the diabetic eye drop, is worth nothing to me.** Both final trials failed in May 2026. In one, treated patients gained 1.2 letters and dummy patients 5.1. The company will not file for approval. I value it at zero.

## Would a buyer come?

- **What eye deals paid up front.** Iveric $5.9B, Apellis $5.6B, Ollin $2.2B, EyeBio $1.3B, Aerie $770M, Alkeus $450M, Oyster Point $415M, Perfuse $300M. The middle is {{R('z_dmid','Base','FY26'):m}}.
- **Most winners stay alone.** Of about ten eye companies with a late-stage win, I count two bought within two years. Viridian, Belite and Ocular are still alone, at the values shown above.
- **What I use.** After a win, the chance of a strong buyer is {{K('q_to','Bear'):p}}, {{K('q_to'):p}} and {{K('q_to','Bull'):p}}. It pays {{K('bp','Bear'):m}}, {{K('bp'):m}} and {{K('bp','Bull'):m}} on top of the cash. With no such buyer, the board takes the best route left. If a buyer always comes, my value is {{R('z_t_buy','Base','FY26'):px2}}. If none ever does, it is {{R('z_t_nob','Base','FY26'):px2}}.

## Growth, margins and cash

**The growth test.** Sales are zero today, so a growth rate from now means nothing. If the drug is approved, my base grows {{R('z_gw','Base','FY26'):p}} a year from 2031 to 2036, far above the 15% floor for this list. The size matters more:

| If privosegtor is approved | 2031 | 2033 | 2036 | 2039, after copies may arrive |
|---|---|---|---|---|
| Sales, bear | {{R('z_sl2031_be','Base','FY26'):m}} | {{R('z_sl2033_be','Base','FY26'):m}} | {{R('z_sl2036_be','Base','FY26'):m}} | {{R('z_sl2039_be','Base','FY26'):m}} |
| Sales, base | {{R('z_sl2031','Base','FY26'):m}} | {{R('z_sl2033','Base','FY26'):m}} | {{R('z_sl2036','Base','FY26'):m}} | {{R('z_sl2039','Base','FY26'):m}} |
| Sales, bull | {{R('z_sl2031_bu','Base','FY26'):m}} | {{R('z_sl2033_bu','Base','FY26'):m}} | {{R('z_sl2036_bu','Base','FY26'):m}} | {{R('z_sl2039_bu','Base','FY26'):m}} |
| Cash operating result, base | {{R('z_eb2031','Base','FY26'):m}} | {{R('z_eb2033','Base','FY26'):m}} | {{R('z_eb2036','Base','FY26'):m}} | |

Uplizna, for a rare nerve disease, sold $61M in its first year and $655M in its fifth. My base starts higher and ends more than a third lower. I have cash costs of {{R('z_spend','Base','FY26'):m}} over 2027 to 2029 in base. In 2033 base costs are {{R('z_c33','Base','FY26'):m}} on {{R('z_sl2033','Base','FY26'):m}} of sales. Krystal spent $167M on $291M in 2024.

**Dates.** The yearly figures are laid out as if PIONEER-1 reported at the end of 2027. I then move the whole path back by four and a half months in the value.

**Cash.** The company speaks of $302M, at its own exchange rate and with the $50M sale in December. At today's rate, and after a quarter of costs, I count {{R('z_cs0','Base','FY26'):m}} when the dry eye result arrives. With no new shares, base has {{R('z_cs1n','Base','FY26'):m}} when PIONEER-1 arrives. After a win it has {{R('z_cs25','Base','FY26'):m}} when PIONEER-2 arrives, about the end of 2029, and {{R('z_cs3','Base','FY26'):m}} half a year after that. The company says its cash lasts into 2030, which is close to mine. The backup loan from BlackRock may be gone, because most of its dates have passed.

### Shares sold, and shares given to staff

| If PIONEER-1 wins and no buyer comes | Bear | Base | Bull |
|---|---|---|---|
| Sold after the win | None. It would need {{R('z_r2_be','Base','FY26'):m}}, and is sold or closed instead | {{R('z_r2','Base','FY26'):m}}: {{R('z_sh2','Base','FY26'):n}}M shares at {{R('z_px2','Base','FY26'):px2}} | {{R('z_r2_bu','Base','FY26'):m}}: {{R('z_sh2_bu','Base','FY26'):n}}M shares at {{R('z_px2_bu','Base','FY26'):px2}} |
| Shares at end 2036 | Sold or closed | {{R('z_n10','Base','FY26'):n}}M | {{R('z_n10_bu','Base','FY26'):n}}M |
| Value if sales cost nothing | {{R('z_nf_be','Base','FY26'):px2}} | {{R('z_nf','Base','FY26'):px2}} | {{R('z_nf_bu','Base','FY26'):px2}} |
| Value with no staff awards | {{R('z_ns_be','Base','FY26'):px2}} | {{R('z_ns','Base','FY26'):px2}} | {{R('z_ns_bu','Base','FY26'):px2}} |

I start from {{R('z_n0','Base','FY26'):n1}}M shares, with awards and a patent deal. **Selling shares** takes only {{R('z_df_w','Base','FY26'):p}} off the weighted value. Each case sells at its own value, so the cost is the discount and fees.

**Staff awards** take {{R('z_ds_w','Base','FY26'):p}}. I use {{K('staff'):p}} of shares a year to 2030 and {{K('staff2')*100:n1}}% once a drug is on sale. Six drug developers of this size gave 1.9% in the middle year and 2.6% on average before their first sales. Oculis plans about $20M for 2027, which is {{R('z_ownsp','Base','FY26')*100:n1}}% of today's value. Four companies with a drug on sale gave 1.4%. I expect no large sale before the result, but up to about $75M in small daily sales is allowed. Options and warrants bring the count to 79.3M, but they pay off only at $11 or more, and I count them there.

## Valuation and scenarios

Each case has two futures from the day PIONEER-1 reports. If PIONEER-1 wins, a strong buyer may come. If not, the board picks the best of going on alone, a cheap sale and closing. If it fails, half the time the company closes at once and half the time a year later. A win is never worth less than a failure.

| | What happens |
|---|---|
| Bear ({{V('prob','Bear'):p}}) | The small trial misled. Few patients reach a drip in time. Sales peak near {{R('z_sl2036_be','Base','FY26'):m}}, which cannot pay for the company, so even a win ends in a cheap sale or closure |
| Base ({{V('prob','Base'):p}}) | {{R('z_p1','Base','FY26'):p}} chance of a win. Launch in the second half of 2030, about {{R('z_pt36','Base','FY26'):n}} US patients by 2036 at ${{K('px0')*1000:n}} each. A buyer comes one time in four after a win |
| Bull ({{V('prob','Bull'):p}}) | A large, real effect. Four in ten US patients are treated, at ${{K('px0','Bull')*1000:n}}. MS or NAION adds {{R('z_ex36_bu','Base','FY26'):m}} by 2036, or a buyer pays $2.2B |

**Why these odds.** One rule sets all three. I compare with eight real launches: three stayed small, three reached a middle size and two got large. So the worlds where privosegtor is approved should split the same way. A win is likelier in the better cases, so those cases need less weight. That gives {{V('prob','Bear'):p}}, {{V('prob','Base'):p}} and {{V('prob','Bull'):p}}. The bull is then {{R('z_bsh','Base','FY26'):p}} of approved worlds, against two in eight. The discount rate is {{K('wacc'):p}}. Six listed companies with one or two such drugs trade at 1.8 to 19.7 times sales, with a middle of 5.3.

**What moves the weighted value of {{V('val','W'):px2}}, and what flips the signal.** One change to the whole model at a time.

| Change | Weighted | Top of start range | By price alone |
|---|---|---|---|
| PIONEER-1 wins for certain | {{R('z_t_p1w','Base','FY26'):px2}} | {{R('z_t_p1w_t','Base','FY26'):px2}} | Start buying |
| A buyer always pays $2.2B after a win | {{R('z_t_b22','Base','FY26'):px2}} | {{R('z_t_b22_t','Base','FY26'):px2}} | Start buying |
| 30,000 cases a year and nine in ten reached | {{R('z_t_c30r','Base','FY26'):px2}} | {{R('z_t_c30r_t','Base','FY26'):px2}} | Watch |
| Double my price | {{R('z_t_px2','Base','FY26'):px2}} | {{R('z_t_px2_t','Base','FY26'):px2}} | Too dear |
| The price in my last version, up to $200,000 | {{R('z_t_pxo','Base','FY26'):px2}} | {{R('z_t_pxo_t','Base','FY26'):px2}} | Too dear |
| The case odds in my last version, 35/45/20 | {{R('z_t_wo','Base','FY26'):px2}} | {{R('z_t_wo_t','Base','FY26'):px2}} | Too dear |
| The small trial counts for the most it can | {{R('z_t_bfo','Base','FY26'):px2}} | {{R('z_t_bfo_t','Base','FY26'):px2}} | Too dear |
| Result at the end of 2027 | {{R('z_t_early','Base','FY26'):px2}} | {{R('z_t_early_t','Base','FY26'):px2}} | Too dear |
| Discount rate 9% | {{R('z_t_r9','Base','FY26'):px2}} | {{R('z_t_r9_t','Base','FY26'):px2}} | Too dear |
| PIONEER-1 fails for certain | {{R('z_t_p1l','Base','FY26'):px2}} | {{R('z_t_p1l_t','Base','FY26'):px2}} | Too dear |

Only a certain win, a very generous buyer, far more patients or a $300M partner for the dry eye drop bring the price within reach. The WhatIf tab has every change I tested.

## Catalysts and entry

| When | What | What it could change |
|---|---|---|
| Early January 2027 | PREDICT-1, dry eye | {{R('z_t_plw','Base','FY26'):px2}} or {{R('z_t_pll','Base','FY26'):px2}} |
| Second quarter 2027 | First PIONEER-2 site | A year's delay costs {{V('val','W')-R('z_t_late','Base','FY26'):px2}} |
| **Around year-end 2027 (company), mid-May 2028 (my plan)** | **PIONEER-1** | {{R('z_t_p1w','Base','FY26'):px2}} or {{R('z_t_p1l','Base','FY26'):px2}} |

**Why I plan for mid-May 2028.** The company says "around year-end 2027". Its slides promise the last patient in "before end of 2027", and the measure comes three months later. So the window ends in March 2028, and its middle is mid-February. Two thirds of company final trials end within a month of plan, and the rest run later. Oculis's own dates have slipped by up to half a year. I add three months.

## Main risks

**If I am wrong, this is how.** It is spring 2028. PIONEER-1 won clearly, close to the first trial. The shares opened above $25, and two large drugmakers are said to be looking. I put too much weight on a failed drug that works in another way, and insurers pay well over $100,000.

**If a buyer today is wrong.** It is spring 2028. Three in four patients on a dummy drip recovered 15 letters without help, and the drug did not beat them. The company has {{R('z_cps','Base','FY26'):px2}} a share before closing costs. Managers want to try MS.

**What would change my mind.**

- A PIONEER-1 win with a gap of 20 points or more, and shares inside the new range.
- A large partner or buyer before the result, with money up front.

**If you own it, sell** if PIONEER-1 fails and the board does not return the cash, if the company sells more than $100M of new shares below $7 before the result, or if the result has not come by the end of September 2028.

## What I could not verify

- The full text of the retraction notice and its reasons.
- What the FDA itself told Oculis about one or two trials. I have only management's words.
- Whether the BlackRock loan was extended, and the currency of the analysts' figures.

**Sources.** Company filings with the US regulator, company releases and calls, the US trial registry, PubMed, the BIO success-rate report, the ECB and price pages. Links are in the workbook.
