# Illumina (ILMN): a mature yardstick, priced for growth it has not shown

> **This is a yardstick, not a frontier idea.** Illumina is a mature company that has led its market for years. At about {{mktcap:m}} it is also far above the small and mid cap size you asked for. I modelled it in full so you can hold smaller, faster companies against it.
> **Verdict: WATCH at {{price:px2}}.** Start buying at **{{ZN('start')}}** and buy more at **{{ZN('more')}}**. The word rests on one new input. With my own peers' multiples, as before, it would still be Avoid, with a top of $172. Confidence: medium that the price is too high, low to medium on the value itself. The accounts are clean, but the split between volume and price is my own estimate. Prices as of {{date:d}}.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| Value per share today | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} | {{V('val','W'):px}} |
| Against price | {{V('UP','Bear'):pp}} | {{V('UP','Base'):pp}} | {{V('UP','Bull'):pp}} | {{V('UP','W'):pp}} |
| Share price in 5 years | {{V('p5','Bear'):px}} | {{V('p5','Base'):px}} | {{V('p5','Bull'):px}} | {{V('p5','W'):px}} |
| Yearly return, 5 years | {{V('irr5','Bear'):p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return, 10 years | {{V('irr10','Bear'):p}} | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

**Two ways to state the return.** The weighted column is the return on the average future price: {{V('irr5','W'):p1}} a year over five years. The average of the three returns is lower, {{(V('prob','Bear')*V('irr5','Bear')+V('prob','Base')*V('irr5','Base')+V('prob','Bull')*V('irr5','Bull')):p1}} a year, because one big win lifts the average price more than it lifts the average return.

**What changed on 26 December 2026.** Before: Avoid, weighted value $137, start range $118 to $175. One shared formula now sets every company's sale multiples, from what past companies with the same growth and margins sold for. For 2031 the bear goes from 2.4 to {{K('exit_s5','Bear'):n1}} times sales, the base from 5.9 to {{K('exit_s5'):n1}} and the bull from 7.9 to {{K('exit_s5','Bull'):n1}}. Each includes 26% extra, because lab companies sell far above the formula today. Without that the word would be Avoid. I also cut buybacks to the pace of the last five years, which takes off $0.70. The stricter test, which draws inputs apart, also says Watch: $130 to $197. {{HALF}}

**How exact is this?** A fair range for the weighted value is $135 to $175. Two methods feed it. My cash flow model gives {{V('dcf','Base'):px}} in the base case and the year-five sale value gives {{V('pvexit','Base'):px}}. That gap is wide. Buyers of lab companies accept lower returns than the {{K('wacc'):p}} a year I ask for, and the formula assumes they still will in 2031.

{{BUYZONE}}

## The case in five points

1. **The business is healthy again.** Sales excluding tariff refunds rose 7.6% in the third quarter. The operating margin was 25%, up from 21% for all of 2024. Net debt is under half a billion dollars.
2. **All of the growth is clinical.** Clinical consumables grew 14% last quarter outside China. Research fell 6%. Without the SomaLogic purchase and currency, total sales grew about 5%.
3. **Customers sequence far more and pay far less per unit.** Volume grows more than 30% a year, yet consumables sales grow about 6%. So sales per unit of output fall 18-19% a year. Part of that ends when customers finish moving to the newest machine. Part does not.
4. **The price needs a much faster company.** To earn {{K('wacc'):p}} a year from here, sales must grow about {{REV(2)['g']:p}} a year for ten years, at a margin equal to the best of the last eight. My base case grows about {{(R('rev','Base','FY36')/R('rev','Base','FY26'))**.1-1:p}}.
5. **A well-informed holder has mostly gone.** Funds run by a sitting director (Corvex) sold 3.6 million shares for $719M between May and November 2026, about 94% of their stake. The average price was $198.52.

![Value per share by scenario against today's price](charts/value.png){4.1}

## Where I differ from the market, and why the market may be right

**The market's view.** The average analyst target is about $247. The argument goes like this. Customers are moving to the NovaSeq X, a new machine that cuts the cost of sequencing by about two thirds. That move hides strong demand, because each customer who switches pays less per unit. Once they have all switched, volume growth should turn into sales growth.

**What I found.** The company discloses what share of output and what share of sales run on the NovaSeq X. From those two numbers I can work out its price against the older machines.

| | Q4 24 | Q1 25 | Q2 25 | Q3 25 | Q4 25 | Q1 26 | Q2 26 | Q3 26 |
|---|---|---|---|---|---|---|---|---|
| NovaSeq X price as a share of older machines' | 36% | 36% | 35% | 29% | 31% | 27% | 29% | 29% |

- **It fell in one step, not steadily.** Nearly all of the drop came in the third quarter of 2025. There has been no clear trend since.
- **Management agrees that most of the drag is over.** In November it said pricing headwinds on the NovaSeq X were "largely behind the business in research and substantially behind in clinical" (Quartr's summary of the UBS conference). In October the finance chief said the drag from the switch would be lower in 2027 than in 2026.
- **But the price is still falling.** Output grew more than 30% this year while clinical sales rose and research sales shrank. In my fit, those facts go together only if the NovaSeq X price fell at least about 6% (Evidence tab). I use 6% for 2027, then 7% for two years as cheaper rivals and Illumina's own larger flow cell arrive.

**How the pieces add up.** On this measure the average price fell 11% in the latest quarter, and between 24% and 29% in the three before. The 18-19% a year above is a different measure. It also moves with which customers and machines are growing, and mine holds older machines' prices flat. The NovaSeq X itself getting cheaper explains about a third of the fall over four quarters, but only about an eighth in the latest one.

**Against consensus.** My base case is close to consensus: sales are {{1-R('rev','Base','FY27')/4943.8:p1}} lower in 2027 and {{1-R('rev','Base','FY28')/5322.3:p1}} lower in 2028. Earnings are slightly higher because I use an adjusted operating margin of about 25.3% for 2027. Analysts seem to use about 24.5%. My figure comes from the company's aim of 500 basis points of expansion since 2024, before deals, less about a point for SomaLogic. **So I do not disagree with the forecasts very much. I disagree with paying {{price/((R('ni','Base','FY27')+(R('amort','Base','FY27')+R('c_one','Base','FY27'))*.79)/R('sh','Base','FY27')):n}} times 2027 earnings for them.**

| | My base case | Consensus |
|---|---|---|
| Sales 2027 | ${{R('rev','Base','FY27'):n}}M | $4,944M |
| Sales 2028 | ${{R('rev','Base','FY28'):n}}M | $5,322M |
| Adjusted earnings per share 2027 | {{(R('ni','Base','FY27')+(R('amort','Base','FY27')+R('c_one','Base','FY27'))*.79)/R('sh','Base','FY27'):px}} | $6.17 |
| Adjusted earnings per share 2028 | {{(R('ni','Base','FY28')+(R('amort','Base','FY28')+R('c_one','Base','FY28'))*.79)/R('sh','Base','FY28'):px}} | $7.08 |

**My three cases together are more cautious.** Weighted by their odds, sales are {{1-(V('prob','Bear')*R('rev','Bear','FY27')+V('prob','Base')*R('rev','Base','FY27')+V('prob','Bull')*R('rev','Bull','FY27'))/4943.8:p}} below consensus in 2027 and {{1-(V('prob','Bear')*R('rev','Bear','FY28')+V('prob','Base')*R('rev','Base','FY28')+V('prob','Bull')*R('rev','Bull','FY28'))/5322.3:p}} below in 2028. Only the bull case has management reaching its high single digit aim on time ({{R('rev','Bull','FY27')/(R('rev','Bull','FY26')+37)-1:p}} growth in 2027).

**Why the market may be right.**

- Customers who finished switching saw growth speed up in the second year, the company says.
- About 360 NovaSeq X machines were placed in the last four quarters, even as three rivals launched cheaper ones. That is more than in the launch year.
- Growth of this kind has been done from this size. Intuitive Surgical went from $4.5B of sales in 2019 to $10.1B in 2025, 14.5% a year. But Thermo Fisher managed 10.1% a year from 2015 to 2025 with large purchases. Illumina's own sales fell between 2021 and 2025.
- If you give a 5% chance to a company worth $600 a share today (sequencing becomes routine medical care and Illumina keeps its lead), the weighted value rises to {{.95*V('val','W')+.05*600:px}}. You need about a {{(price-V('val','W'))/(600-V('val','W')):p}} chance of that outcome to justify today's price.

![Growth needed to justify today's price at different final margins](charts/reverse.png){4.1}

## The business

Illumina sells machines that read DNA, and the chemicals and flow cells each run uses up. The machine is the razor and the consumables are the blades. A NovaSeq X costs about $1M.

**Use per machine is a place where I differ from management.** In April the chief executive said each NovaSeq X uses "around or above $1.3 million" of consumables a year and should stay "at that level, if not above". My estimate of the average slipped about 7% this year, because machines were added faster than work. The company does not disclose this split. I have it going from ${{R('pt','Base','FY26'):n2}}M in 2026 to ${{R('pt','Base','FY27'):n2}}M in 2027. New clinical machines take at least six to nine months to fill, so management may be right. If use held at the 2026 level, 2027 sales would be about ${{(R('pt','Base','FY26')-R('pt','Base','FY27'))*(R('xb','Base','FY26')+R('xb','Base','FY27'))/2:n}}M higher, enough to reach the company's aim.

| Business | First nine months of 2026, before refund credits | What to know |
|---|---|---|
| Sequencing consumables | $2,293M | About 65% clinical: cancer, prenatal and rare disease tests |
| Sequencing machines | $349M | Low margin, sold to win consumables |
| Service and licensing | $463M | Contracts on installed machines; drug-company deals |
| Arrays and SomaLogic | $311M | Old genotyping product, slowly shrinking; protein tests bought in January 2026 |

**Greater China is modelled on its own.** Sales fell from $384M in 2023 to $243M in 2025. The export ban was lifted in November 2025, but Illumina is still on China's Unreliable Entity List. In October 2026 the US put rivals BGI and MGI on an import blacklist, which could bring a response. My bear case has China sales nearly gone by 2028.

**Advantages.** Labs build approved tests around one machine, and changing it means proving the test again. That is why about a fifth of clinical volume still runs on the older NovaSeq 6000. The company has about 70% of the market by one analyst estimate.

**Competition is new and real.** These are prices quoted by the makers for the chemicals to read one human genome.

| Machine | List price | Chemicals per genome | Status |
|---|---|---|---|
| Illumina NovaSeq X | $0.985M | about $200 | Leader |
| Roche AXELIOS 1 | $0.75M | about $150 | Launched June 2026 |
| Element VITARI | $0.689M | $100 | Shipping in the second half of 2026 |
| Ultima UG200 | from $0.85M | $60-80 | Shipping since the second quarter |

Complete Genomics and its former parent MGI matter less in the US now, because of the import blacklist. So far the rivals have changed price talks, not visible market share.

**Management.** Jacob Thaysen has run the company since 2023. Costs came down fast, and guidance has been beaten in each of the last four quarters. Neither the chief executive nor the finance chief has bought stock since May 2025, at $81-85.

## Growth, margins and cash

**Read the third quarter with care.** Import duties were refunded. That cut costs by $79M, while credits to customers cut sales by $37M. Neither will repeat.

| Third quarter 2026 | Reported | Without refunds |
|---|---|---|
| Sales | $1,129M (+4%) | $1,166M (+7.6%) |
| Adjusted operating margin | 28.8% | 25.0% |
| Adjusted earnings per share | $1.62 | $1.44 |

The forecast starts from the clean figures. The fourth quarter also has an extra week. I take it as worth about $22M, from the company's "maybe half a point" of the year in July.

| Base case | FY25 actual | FY26 without refunds | FY27 | FY28 | FY31 | FY36 |
|---|---|---|---|---|---|---|
| Sales | ${{HA('Total revenue','2025-12-31'):n}}M | ${{R('rev','Base','FY26')+37:n}}M | ${{R('rev','Base','FY27'):n}}M | ${{R('rev','Base','FY28'):n}}M | ${{R('rev','Base','FY31'):n}}M | ${{R('rev','Base','FY36'):n}}M |
| Growth in output (DNA read) | | {{R('g_vt','Base','FY26'):p}} | {{R('g_vt','Base','FY27'):p}} | {{R('g_vt','Base','FY28'):p}} | {{R('g_vt','Base','FY31'):p}} | {{R('g_vt','Base','FY36'):p}} |
| Change in price per unit | | {{R('g_rg','Base','FY26'):p}} | {{R('g_rg','Base','FY27'):p}} | {{R('g_rg','Base','FY28'):p}} | {{R('g_rg','Base','FY31'):p}} | {{R('g_rg','Base','FY36'):p}} |
| Gross margin | {{HA('Gross profit','2025-12-31')/HA('Total revenue','2025-12-31'):p1}} | {{(R('gp','Base','FY26')-42)/(R('rev','Base','FY26')+37):p1}} | {{R('gp','Base','FY27')/R('rev','Base','FY27'):p1}} | {{R('gp','Base','FY28')/R('rev','Base','FY28'):p1}} | {{R('gp','Base','FY31')/R('rev','Base','FY31'):p1}} | {{R('gp','Base','FY36')/R('rev','Base','FY36'):p1}} |
| Operating margin | {{HA('Operating income','2025-12-31')/HA('Total revenue','2025-12-31'):p1}} | {{(R('ebit','Base','FY26')-33)/(R('rev','Base','FY26')+37):p1}} | {{R('ebit','Base','FY27')/R('rev','Base','FY27'):p1}} | {{R('ebit','Base','FY28')/R('rev','Base','FY28'):p1}} | {{R('ebit','Base','FY31')/R('rev','Base','FY31'):p1}} | {{R('ebit','Base','FY36')/R('rev','Base','FY36'):p1}} |
| Free cash flow | ${{HA('Free cash flow (CFO less capex)','2025-12-31'):n}}M | ${{R('fcf','Base','FY26')-32:n}}M | ${{R('fcf','Base','FY27'):n}}M | ${{R('fcf','Base','FY28'):n}}M | ${{R('fcf','Base','FY31'):n}}M | ${{R('fcf','Base','FY36'):n}}M |
| Diluted shares, millions | {{HA('Weighted diluted shares (m)','2025-12-31'):n}} | {{R('sh','Base','FY26'):n}} | {{R('sh','Base','FY27'):n}} | {{R('sh','Base','FY28'):n}} | {{R('sh','Base','FY31'):n}} | {{R('sh','Base','FY36'):n}} |

FY26 leaves out the refunds: $37M added back to sales, $33M taken off operating profit and $32M of refund cash taken off free cash flow. As reported, the FY26 operating margin would be {{R('ebit','Base','FY26')/R('rev','Base','FY26'):p1}}. Output and price rows cover high-volume machines outside China, and FY26 is my fit to reported growth. That is why the price fall is 17% here and 18-19% for all consumables. Operating margin here is after stock compensation and all other costs.

- **Adjusted earnings already include stock compensation.** Illumina does not add it back, unlike many technology companies. I checked: every listed adjustment last quarter came to $20M, against $74M of stock compensation. I do not deduct it a second time.
- **2027 is slower than the company's aim.** Growth is {{R('rev','Base','FY27')/(R('rev','Base','FY26')+37)-1:p1}}, or about 6% without the extra week. The aim is high single digits. Machine sales fall from a record year. Outside China, the company's own like-for-like growth was 8.1% in the second quarter and 4.7% in the third. Its guidance for the fourth is about 4.5%, in a quarter with an extra week. The company's definition of like-for-like does not mention that week. If it is worth the $22M I use, growth without it is nearer 2.5%. If it is "quite minimal", 4.5% stands.
- **The base case already assumes some recovery.** High-volume clinical sales grow {{R('g_ch','Base','FY27'):p}} in 2027, the same as my estimate for 2026. But reported clinical growth, which includes smaller machines, slowed from 20% to 14% during the year. The adjusted margin rises from 23.6% to about 25.3%. That needs about 55 cents of profit from each extra dollar of sales. It is possible because consumables earn about 85 cents before overhead, but it leaves no room for a price cut. One point less margin every year takes about $4 to $5 off the base value.
- **Capital spending has to rise.** It was 3.4% of sales in 2025, well below depreciation. That cannot last with output up more than 20% a year.
- **Buybacks are the main use of cash.** The company bought 7.8 million shares in 2025 at about $96. It nearly stopped at $191 in the third quarter. Its share count fell only 3% in five years. I assume the same for the next five, so about half of free cash flow stays as cash.
- **Debt is easy to carry.** There is $1.8B of fixed-rate notes, the next due in December 2027, against $1.3B of cash. I assume each is replaced when due.
- **What is left of GRAIL is small.** The stake is sold and the EU fine is cancelled. A duty to pay a share of GRAIL's sales until 2033 is on the books at $36M, and I deduct it.

![Revenue by segment in the base case](charts/revenue.png){4.1}

## Valuation and scenarios

I weight two methods equally: ten years of cash flow plus a ten-year fade, and a sale value in year five. The discount rate is {{K('wacc'):p}}. That is my usual start for a profitable, moderate-risk company and I see no reason to move it. Repeat sales and low debt argue for less. A volatile stock and a few large customers argue for more.

| | What happens | Sales 2031 | Operating margin 2031 | Price in 2031, times sales |
|---|---|---|---|---|
| Bear ({{V('prob','Bear'):p}}) | Orders in hand carry 2027. From 2028 a price war, second suppliers at big labs, a new China ban and a class action settlement. R&D and overhead are cut by about a fifth | {{R('rev','Bear','FY31'):m}} | {{R('ebit','Bear','FY31')/R('rev','Bear','FY31'):p}} | {{K('exit_s5','Bear'):x}} |
| Base ({{V('prob','Base'):p}}) | High-volume clinical sales grow {{R('ch','Base','FY27')/R('ch','Base','FY26')-1:p}} in 2027, fading to about {{R('ch','Base','FY31')/R('ch','Base','FY30')-1:p}} by 2031. Research is flat. Prices keep slipping | {{R('rev','Base','FY31'):m}} | {{R('ebit','Base','FY31')/R('rev','Base','FY31'):p}} | {{K('exit_s5','Base'):x}} |
| Bull ({{V('prob','Bull'):p}}) | Management hits its 2027 aim on time. Rivals stay small. Cancer-recurrence tests and national genome projects scale. New products become a second business | {{R('rev','Bull','FY31'):m}} | {{R('ebit','Bull','FY31')/R('rev','Bull','FY31'):p}} | {{K('exit_s5','Bull'):x}} |

**These multiples look high to me.** They equal about {{K('exit_s5','Bear')*R('rev','Bear','FY31')/R('ebitda','Bear','FY31'):n}}, {{K('exit_s5')*R('rev','Base','FY31')/R('ebitda','Base','FY31'):n}} and {{K('exit_s5','Bull')*R('rev','Bull','FY31')/R('ebitda','Bull','FY31'):n}} times EBITDA after stock compensation. The base is what Danaher, Agilent and Thermo Fisher fetch today, and close to Illumina's own price now. My cash flow model supports only about 12 times at that date. The base margin also counts twice, in profit and in the multiple, and {{R('ebit','Base','FY31')/R('rev','Base','FY31'):p}} is as good as the best of the last eight years.

**Why these odds.** Bear at {{V('prob','Bear'):p}}: three cheaper rivals arrived within months, buyers are few and large, and sales in 2025 were below 2021. Bull at {{V('prob','Bull'):p}}: it needs strong clinical growth, firm prices and new products together. With 25% bear, 55% base and 20% bull it is about ${{.25*V('val','Bear')+.55*V('val','Base')+.2*V('val','Bull'):n}}. With 10 points moved from bear to bull it is still well short of the price.

**The bear case is not a bankruptcy.** Illumina still makes money in it. Sales fall about a fifth, the operating margin drops to {{R('ebit','Bear','FY29')/R('rev','Bear','FY29'):p}} in 2029, and the multiple shrinks with it. That is enough to lose {{abs(V('UP','Bear')):p}} of value. The stock has already fallen 83% from a peak once in the past five years.

![Free cash flow and net cash by scenario](charts/cash.png){4.1}

**What moves the answer.**

- **Growth matters most.** Three points more growth every year lifts the base cash flow value by about a third. It takes about six more points to reach today's price.
- **The discount rate.** At 8% instead of {{K('wacc'):p}}, the base cash flow value is about $190, still short of the price.
- **Margins matter less.** Three points more margin every year adds about a tenth.

**Peers.** Thermo Fisher, Danaher and Agilent trade at 23 to 25 times EBITDA after stock compensation. Illumina trades at {{C('EV / EBITDA'):n}} times. At the peer multiple it would be worth about $183 a share.

**A simple sum of the parts says about {{(10*R('ch','Base','FY27')+4*(R('rh','Base','FY27')+R('mt','Base','FY27')+R('cn_cons','Base','FY27'))+R('rev_inst','Base','FY27')+3*R('rev_svc','Base','FY27')+2*R('rev_arr','Base','FY27')+V('eq0','Base')-V('ev','Base'))/shares:px}}.** It uses 2027 sales: 10 times for high-volume clinical consumables, 4 times for other consumables, 3 times for service, 2 for arrays and 1 for machines. The multiples are my judgment, at today's generous level, and there is no bear case in it.

## Catalysts and entry

- **11 January 2027:** J.P. Morgan conference. Last year the company gave early fourth-quarter figures that week.
- **About 4 February 2027:** fourth-quarter results and the first formal 2027 guidance. This is the main test. High single digits needs like-for-like growth to nearly double.
- **During 2027:** clinical use of the NovaSeq X should pass 80%. Watch whether its share of sales catches up with its share of output. That would show use per machine and price holding together.
- **20 March 2028:** trial date for a class action in California. The company has set aside nothing and gives no estimate.

**Chart.** The stock is {{abs(T['dd_high']):p}} below its October high and {{T['price']/T['sma200']-1:p}} above its 200-day average. It fell 18.6% after third-quarter results that beat guidance, which shows how much was expected. The top of my start range lies near the support at $203.

## Main risks to owning it

- **Price.** If rivals force cuts of 15% or more a year for several years, volume cannot make up for it.
- **Large labs.** The company warns that a few big labs are a growing part of sales. It gives no percentage. One of them moving a major test would hurt.
- **Research money.** Research sales have shrunk for a year and depend on public grants.
- **China.** About 5% of sales can stop on one decision, as machine sales did in 2025.
- **Patents and lawsuits.** By Element's account, a Munich court ruled in July 2026 that some Illumina machines infringe its patent. The 10-Q does not mention it.

**It is three years on and the stock has lost a third, to about ${{R('px_index','Bear','FY29')*price:n}}. What happened?** During 2027 two of the largest cancer and prenatal test makers qualified Roche and Ultima for new products. In 2028 they moved volume and Illumina cut prices to keep the rest. Then China shut it out again. Sales in 2029 were {{R('rev','Bear','FY29'):m}} and adjusted earnings were about {{(R('ni','Bear','FY29')+(R('amort','Bear','FY29')+R('c_one','Bear','FY29'))*.79)/R('sh','Bear','FY29'):px}} a share instead of the $7.90 analysts expected. By 2031 the multiple had shrunk too, and the price was {{V('p5','Bear'):px}}.

**What would make me change my mind (up).** Two quarters in a row of like-for-like growth above 8%, with NovaSeq X's share of sales rising faster than its share of output. That would show price is holding. Or a price in my start-buying range. The stock was at $113 in February 2026.

**What I would sell on, if I owned it.** Clinical growth below 10%. NovaSeq X placements below 60 in a quarter. A large customer naming a second supplier. Operating margin guided below 25% for 2027.

## What I could not verify

- **Clinical and research sales in dollars.** The company gives growth rates and a rough share. My split of consumables is an estimate built from the NovaSeq X figures.
- **Price per unit of output.** Not disclosed. I worked it out from rounded shares. One point of rounding moves the latest NovaSeq X price ratio between 27% and 31%, which is as large as most of the moves since the step.
- **Margins by product.** Not disclosed. I fitted costs to the clean third-quarter margin.
- **SomaLogic sales.** Not disclosed. I inferred about $26M a quarter.
- **Call details.** Machine counts, volume growth, use per machine and pricing comments come from third-party transcripts and summaries, not filings. A 25.5% margin "starting point" for 2027 appears in one article as the company's. The transcript extract shows the conference moderator said it. The chief executive repeated only the 500 basis point aim and declined to guide.
- **Market share.** Analysts quoted by Reuters say about 70% of a $7.3B market. My sales figure divided by that market gives about 58%, so one of the two is defined differently.
- **Rival prices.** These are makers' claims. They leave out sample preparation and labour, and are not like for like.
- **The German ruling and its cost.** I have only Element's version.

_(Sources for every figure are in the Sources and Inputs tabs of model.xlsx and in data/research.md. This is research, not personal financial advice.)_
