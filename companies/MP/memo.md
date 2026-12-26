# MP Materials (MP): a strategic mine at a price that already assumes the good outcome

> **Verdict: AVOID at {{price:px2}}.** Start buying at **{{ZN('start')}}** and buy more at **{{ZN('more')}}**, counting my {{FR('me'):p}} odds that MP becomes the West's main magnet maker. I would start at up to about $22 if three things happen first: the notes are converted, mine cost holds under $55 a kilo for two quarters, and Congress funds the floor for more than one year. Confidence: medium that the stock is overpriced, low on the exact value. Prices as of {{date:d}}. With the sale multiples I used before today, it is Avoid too.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| Value per share today | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} | {{V('val','W'):px}} |
| Against price | {{V('UP','Bear'):pp}} | {{V('UP','Base'):pp}} | {{V('UP','Bull'):pp}} | {{V('UP','W'):pp}} |
| Without the government price floor | {{R('v_nf','Bear','FY27'):px}} | {{R('v_nf','Base','FY27'):px}} | {{R('v_nf','Bull','FY27'):px}} | {{R('w_nf','Base','FY27'):px}} |
| Share price in 5 years | {{V('val','Bear')*1.1**3.02:px}}, paid out in 2029 | {{V('p5','Base'):px}} | {{V('p5','Bull'):px}} | {{V('p5','W'):px}} |
| Yearly return, 5 years | {{(V('val','Bear')*1.1**3.02/price)**.2-1:p}} | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return, 10 years | {{(V('val','Bear')*1.1**3.02/price)**.1-1:p}} | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

**How exact is this?** Not very. A fair range for the base case alone is $4 to $13, and for the weighted value $10 to $17. The low ends assume that costs stop falling. The high ends assume that management reaches its cost and magnet targets. In the base case the cash flow model gives {{V('dcf','Base'):px}}, and that is a thin remainder: ten years of heavy spending, then a larger value after 2036. The year-five exit gives {{V('pvexit','Base'):px}}. The plain average of the three five-year returns is {{.25*((V('val','Bear')*1.1**3.02/price)**.2-1)+.5*V('irr5','Base')+.25*V('irr5','Bull'):p}}.

**What changed on 26 December 2026.** One shared formula now sets sale multiples from what past companies with the same growth and margins sold for. It does not fit a mine or a contracted plant like 10X, so here it prices only the first magnet plant. That goes from {{13*(R('mag_eb','Base','FY31')-R('rev_mag','Base','FY31')/R('rev','Base','FY31')*R('co','Base','FY31')):m}} to $700M in the base in 2031, and from $1.6B to $1.3B in the bull. Listed magnet makers sell below the formula, which takes 15% off. The weighted value went from $13.17 to {{V('val','W'):px}} and the start-buying range from $14.56-19.42 to ${{ZV('start',0):n2}}-{{ZV('start',2):n2}}. The price rose from $40.08 to {{price:px2}}.

The lowest close of the last five years was $10.49 in August 2024, when MP had no floor and no magnet sales. So do not expect the buy-more range without bad news. That is why I add the trigger above. With those three things in hand I would shift ten points from bear to bull and lift the base to $12. That is worth about $18, or about $21 counting my odds of the big idea.

The market values MP at about {{mktcap:m}} once every share is counted. Many data sites show about $7B because they miss 58M shares from notes, preferred stock, a warrant and staff awards.

{{BUYZONE}}

## The case in five points

1. **The assets are real and scarce.** Mountain Pass is the only large rare earth mine in the US. Output of NdPr, the metal pair used in strong magnets, reached 1,018 tonnes in the third quarter, up 41% in a year. GM and Apple have signed for magnets.
2. **The floor is protection, not a profit engine.** The Defense Department pays the gap up to $110 a kilo until the end of 2035. It paid $51M in the fourth quarter of 2025 and $8M in the third quarter of 2026, because the market price rose. In my base case the floor is worth {{V('val','Base')-R('v_nf','Base','FY27'):px}} a share.
3. **Costs fall more slowly than promised.** In September 2025 management said cost would go from "the 60s range to the 40s range", mostly by making more. Output has since risen 41% and the finance chief now says "low 60s". Base cost settles about halfway.
4. **The new Texas magnet plant (10X) roughly breaks even for shareholders.** The guarantee is $140M of EBITDA a year in 2025 dollars on a plant costing over $1.25B. Finishing it costs {{abs(R('txn','Base','FY27')):px}} a share in my base case and adds {{R('txn','Bull','FY27'):px}} in the bull. Management says its share could beat the guarantee by over $100M a year. I count $35M, because no resale is signed.
5. **The good case is in the price.** My bull case has Chinese NdPr prices near {{R('np_q','Bull','FY30'):n}} dollars in 2030, {{R('np_t','Bull','FY34'):n}} tonnes a year by 2034, mine cost at management's target and 10X on time. It is worth {{V('val','Bull'):px}}.

![Value per share by scenario against today's price](charts/value.png){4.4}

## Where I differ from the market, and why the market may be right

**The market's view.** The average analyst target is about $63, in a range of $40 to $100. Buyers see a national champion with a floor under its price, a guaranteed customer for its magnets, and the US government as a shareholder.

**My view on revenue.** I have {{R('rev','Base','FY27'):m}} for 2027 against consensus of $659M, and {{R('rev','Base','FY30'):m}} for 2030 against $1.69B. Third-quarter revenue of $148M included a one-off $31.6M sale of heavy rare earth concentrate. I do not carry it forward. I also start 10X sales in 2029, because the company says commissioning begins in late 2028.

**My view on profit.** Consensus sits near my bull case, not my base case.

| Net income | Base | Bull | Consensus |
|---|---|---|---|
| 2028 | {{R('ni','Base','FY28'):m}} | {{R('ni','Bull','FY28'):m}} | $212M |
| 2030 | {{R('ni','Base','FY30'):m}} | {{R('ni','Bull','FY30'):m}} | $365M (range $311M to $453M) |

Consensus EBITDA of $1,063M for 2030 looks inflated: the same source shows $49.6M for 2025, when the company reported $11.4M. The profit figures are harder to dismiss. They need 10X close to full and costs near the target.

**From management's $650M to my number.** In 2025 management said the full business would earn "over $650M" of EBITDA. That was a low marker: it counts only the minimum guarantee at 10X. It gave no date. I compare it with 2032, my first full year of 10X output.

| Step | Base, 2032 |
|---|---|
| Management: mine $410M, 10X $140M, the rest (about $100M) first magnet plant | $650M |
| Mine and overhead cost above management's target | {{R('br6','Base','FY27'):m}} |
| Inflation on costs since 2025, which the floor does not cover | {{R('br4','Base','FY27'):m}} |
| Half of the federal production credit gone | {{R('br5','Base','FY27'):m}} |
| First magnet plant earns less | {{R('br7','Base','FY27'):m}} |
| Price, start-up and other | {{R('br2','Base','FY27')+R('br9','Base','FY27'):m}} |
| More volume, heavy rare earths, 10X growth and upside | {{R('br3','Base','FY27')+R('br8','Base','FY27')+R('br1','Base','FY27'):m}} |
| My EBITDA before stock comp | {{R('br10','Base','FY27'):m}} |

**Does the record support the cost target?** Only in part. Cost of sales per kilo sold went from $70 in the third quarter of 2025 to about ${{R('ct5','Base','FY27'):n}} a year later, after I take out one-off items. If fixed cost explained the whole plan, it should be near ${{R('ct4','Base','FY27'):n}} already. The record fits a fixed share of about {{R('ct0','Base','FY27'):p}}, and that leads to about ${{R('ct7','Base','FY27'):n}} at full output. I use ${{R('ct8','Base','FY27'):n}} in the base and management's target, ${{R('ct9','Base','FY27'):n}}, in the bull, both in today's money. If base cost met the target, base value would be about $10. If it stayed at $65, it would be about $5.

**Why the market may be right.**

- **Scarcity has a price of its own.** Lynas, the Australian producer, trades at roughly $1.4M of enterprise value per tonne of NdPr it made last year. MP trades at about ${{ev/(1.018*4)/1000:n1}}M per tonne of today's output, but near Lynas's level on its design output of 6,075 tonnes. If investors keep paying Lynas-like prices, my exit multiple of {{K('mx_core'):n}}x is too low.
- **Every setback for trade helps the stock.** It jumped 14% on 22 December on fears of a Chinese export ban. A lasting ban is not in my cases.
- **I leave out some projects.** The Saudi joint venture has no signed terms. Jefferies puts it at $2 to $5 a share.

## If the future arrives: the West's magnet maker

Suppose robots, drones and electric cars built outside China need non-Chinese magnets, and MP copies its Texas plant until it makes 50,000 tonnes a year. That is just under half of a possible 105,000 tonnes: 60,000 for electric cars made outside China in 2035 (a Bank of America estimate) and 45,000 for 15 million robots at 3 kilos each. MP's chief executive says a humanoid robot needs three to five. The number of robots is my assumption. Revenue is {{FR('rev'):m}} at a {{FR('mg'):p}} margin.

| If it happens | |
|---|---|
| Share price in 2036 | {{FR('px'):px}} |
| Times your money | {{FR('x'):x}} |
| Return a year | {{FR('ret'):p}} |
| Growth needed | {{FR('gr'):p}} a year for ten years |
| Worth today | {{FR('pv'):px}} |
| Chance the current price needs | {{FR('odds'):p}} |

**This is the real bet, and the price already pays for most of it.** Even if it all happens you earn about {{FR('ret'):p}} a year. I give it {{FR('me'):p}}. GM and Apple have signed, the government is owner and buyer, and the chief executive says customers now ask for more than 10X can make. But MP had not shipped a finished magnet by its November report, and at least four rivals want the same role with the same government money. My odds lift the weighted value from {{V('val','W'):px}} to {{FR('vme'):px}}. Bought near {{ZV('start'):r}}, the same future pays {{FR('px')/ZV('start'):n}} times your money.

**What would raise my odds by 2029:** a signed robot or drone maker with volumes, a second large plant that customers help pay for, first-plant magnets at a disclosed margin above 25%, and 10X on time.

**What growth alone would need.** At a 30% margin, revenue must grow about {{REV(2)['g']:p}} a year for ten years to earn {{K('wacc'):p}} on the stock. That would be about {{REV(2)['rev']:m}}, some 30 times what Lynas sells today and three quarters of what Freeport, one of the largest copper miners, sells. New plants bring in only about 50 cents of revenue per dollar spent.

![Growth needed to justify today's price at different final margins](charts/reverse.png){4.4}

## The business

| Business | Q3 2026 revenue | Who pays | What to know |
|---|---|---|---|
| NdPr oxide and metal | $101M | Japanese and other magnet makers, through Sumitomo and direct | 1,020 tonnes sold at about $99 a kilo, plus $8 from the floor |
| Heavies and other | $33M | One buyer took a $31.6M one-off lot | Normal run rate is about $1M a quarter until new circuits start |
| Magnetics, net of own NdPr | $14M | GM, mostly by using up cash paid in advance | $28M of GM's advance is left. Finished magnets ship from late 2026 |

**Customers.** Four customers made up 89% of product sales in the quarter. The government paid 64% of adjusted EBITDA in the first nine months through the floor, but only 20% in the third quarter.

**Advantages.** MP owns the ore, the refinery and the start of a magnet plant in one country. That is rare outside China. It is not a cost advantage. I estimate Lynas's cash cost at about $55 per kilo of NdPr sold, on twice the volume and including all its products.

**Competition.** China refines over 90% of rare earths. Lynas, Energy Fuels, USA Rare Earth and Vulcan Elements are all adding capacity, several with US government money.

**Management.** Founder James Litinsky runs the company and chairs the board. They sold 885,000 shares at $65 to $71 in May and June outside any trading plan. In November two executives and a director bought about $3.6M at $35 to $37. The chief executive sold $97M in the year.

## The government deal

| Piece | Terms | How I treat it |
|---|---|---|
| Price floor | $110 a kilo, October 2025 to December 2035, no inflation increase, no volume cap | Paid to the end in base and bull. Bear: full to 2028, half in 2029, then nothing |
| Upside share | After 10X reaches full output, MP pays 30% of any price above $110 | Starts 2032 in base, 2031 in bull |
| 10X magnets | Government buys all 7,000 tonnes for ten years at cost, plus at least $140M of EBITDA a year, rising 2% | First sales 2029, full output 2032 in base. Bear: work stops in 2029 |
| Preferred and warrant | $400M preferred and a warrant on 11.2M shares, both at $30.03 | See "Shares and claims" |

**The weak point is funding.** The contract says money beyond fiscal 2025 is "not presently available" and promises only reasonable best efforts to get it. The floor costs the government little today. It would cost over $200M a year at $60 NdPr, which is exactly when MP would need it.

**China's 13% VAT.** The floor is measured against a price quoted inside China. The contract does not say whether the 13% sales tax in that quote is removed. Fourth-quarter guidance implies MP receives about 92% of the quoted price, halfway between the two readings. I run it both ways. If the tax stays in, the weighted value is {{R('w_in','Base','FY27'):px}} ({{R('w_inn','Base','FY27'):px}} with no floor). If it is removed, {{R('w_ou','Base','FY27'):px}} ({{R('w_oun','Base','FY27'):px}}). In the bull case the deal costs shareholders money, because the 30% share takes more than the floor ever pays.

## Growth, margins and cash

![Revenue by segment in the base case](charts/revenue.png){4.4}

| Base case, US$ | FY25 actual | FY26 | FY27 | FY28 | FY31 | FY36 |
|---|---|---|---|---|---|---|
| NdPr tonnes sold | {{HA('NdPr tonnes sold','2025-12-31'):n}} | {{HQ('NdPr tonnes sold','2026-03-31')+HQ('NdPr tonnes sold','2026-06-30')+HQ('NdPr tonnes sold','2026-09-30')+1000:n}} | {{R('np_t','Base','FY27'):n}} | {{R('np_t','Base','FY28'):n}} | {{R('np_t','Base','FY31'):n}} | {{R('np_t','Base','FY36'):n}} |
| Price plus floor, $ a kilo | n/a | {{R('take','Base','FY26'):n}} (Q4) | {{R('take','Base','FY27'):n}} | {{R('take','Base','FY28'):n}} | {{R('take','Base','FY31'):n}} | {{R('take','Base','FY36'):n}} |
| Mine cost, $ a kilo | about 70 | {{R('np_uc','Base','FY26'):n}} (Q4) | {{R('np_uc','Base','FY27'):n}} | {{R('np_uc','Base','FY28'):n}} | {{R('np_uc','Base','FY31'):n}} | {{R('np_uc','Base','FY36'):n}} |
| Revenue | {{HA('Total revenue','2025-12-31'):m}} | {{R('rev','Base','FY26'):m}} | {{R('rev','Base','FY27'):m}} | {{R('rev','Base','FY28'):m}} | {{R('rev','Base','FY31'):m}} | {{R('rev','Base','FY36'):m}} |
| Operating profit | {{HA('Operating income','2025-12-31'):m}} | {{R('ebit','Base','FY26'):m}} | {{R('ebit','Base','FY27'):m}} | {{R('ebit','Base','FY28'):m}} | {{R('ebit','Base','FY31'):m}} | {{R('ebit','Base','FY36'):m}} |
| EBITDA before stock comp | {{HA('EBITDA before stock comp','2025-12-31'):m}} | {{R('ebitda_adj','Base','FY26'):m}} | {{R('ebitda_adj','Base','FY27'):m}} | {{R('ebitda_adj','Base','FY28'):m}} | {{R('ebitda_adj','Base','FY31'):m}} | {{R('ebitda_adj','Base','FY36'):m}} |
| Free cash flow | {{HA('Free cash flow (CFO less capex)','2025-12-31'):m}} | {{R('fcf','Base','FY26'):m}} | {{R('fcf','Base','FY27'):m}} | {{R('fcf','Base','FY28'):m}} | {{R('fcf','Base','FY31'):m}} | {{R('fcf','Base','FY36'):m}} |

My EBITDA includes floor payments and is after start-up costs, which the company leaves out. The FY36 fall in operating profit reflects the end of the floor and of a federal credit worth about 12% of mine cost.

- **Costs fall from 2027.** More tonnes, and the company's own reagent plant, take mine cost from about {{R('np_uc','Base','FY26'):n}} to {{R('np_uc','Base','FY28'):n}} dollars by 2028. After that inflation wins.
- **Volume targets have slipped.** The goal of about 6,000 tonnes a year by the end of 2026 was missed. Guidance for 2027 is 5,000 to 6,000, with the higher rate in the second half. I use {{R('np_t','Base','FY27'):n}}.
- **Cash looks ample but is spoken for.** MP held $1.34B at 30 September. I have it at {{R('cash','Base','FY28'):m}} by the end of 2028, after borrowing $400M. The company has not given a 2027 capex figure. My {{R('capex','Base','FY27'):m}} is an estimate.

![Free cash flow and net cash by scenario. In the bear case the plants are sold in 2029](charts/cash.png){4.4}

## Shares and claims

MP has 178.3M common shares. If everything converts there are 244.6M, or 37% more. I count {{shares:n1}}M today, with the warrant settled net. I use one rule per security, taken from its contract, in every case.

| Security | Shares | What the contract says | How I count it |
|---|---|---|---|
| Notes due March 2030, $863M | 39.7M | Convert at $21.74. MP can call them from 5 March 2027 if the stock was above $28.26 for 20 of 30 trading days | Shares in every case, called in 2027. No debt |
| Government preferred, $436M | 13.3M | Converts at $30.03. The 7% dividend adds to the claim, not the shares. Payable in cash only on insolvency, sale or merger | Shares in base and bull. A claim in the bear, where the plants are sold |
| Government warrant | 11.2M | $30.03, ten years | Net shares when the stock is above that |
| Staff awards | 2.2M | Unvested stock units | Issued. Part of their cost is also in future stock comp, a small double count |

The stock is {{price/28.26-1:p}} above the call price, so MP should use its right. If it never does and the stock falls, the weighted value drops to {{R('w_nc','Base','FY27'):px}} and the bear to {{R('v_nc','Bear','FY27'):px}}. If you deduct the preferred in full in the base case, the weighted value is {{R('w_pf','Base','FY27'):px}}.

## Valuation and scenarios

I weight a ten-year cash flow model, with ten more years of fading growth, equally with a year-five exit value. The exit adds four parts: {{K('mx_core'):n}}x EBITDA for the mine, {{K('mx_tx'):n}}x for 10X, the first magnet plant by the shared formula (2.1x sales in the base, 2.5x in the bull), and the floor payments left. The mine's 13x is over 15x on the basis that data sites use. There Freeport trades at 8x, Southern Copper at 11x and Lynas at 53x. Contracted plants trade at 6x (SunCoke Energy), 8x (Hess Midstream) and 14x (Clearway Energy). At 25x for the mine the weighted value would be $16.87, still Avoid. The cash flow model itself implies only {{V('imp','Base'):x}} in the base and {{V('imp','Bull'):x}} in the bull by 2036, so the exit is generous. The discount rate is {{K('wacc'):p}}.

In the bear case both methods give zero. I use a break-up value instead: the plants are sold at the end of 2029 for 75% of book value and all claims are paid first. At 50% of book, holders get {{R('bk50','Bear','FY27'):px}}. At 100% they get {{R('bk100','Bear','FY27'):px}}.

| | What happens | China NdPr price 2030 | Tonnes 2031 | EBITDA 2031 |
|---|---|---|---|---|
| Bear ({{V('prob','Bear'):p}}) | Prices fall back below the 2025 average. The ramp stalls. A new administration stops the floor and 10X in 2029, with the plant part built | {{R('np_q','Bear','FY30'):n}} | {{R('np_t','Bear','FY31'):n}} | {{R('ebitda_adj','Bear','FY31'):m}} |
| Base ({{V('prob','Base'):p}}) | Prices ease to 100, then rise about 3% a year. Design output is reached in 2030. 10X sells its first magnets in 2029, takes three years to fill and earns a little above its guarantee | {{R('np_q','Base','FY30'):n}} | {{R('np_t','Base','FY31'):n}} | {{R('ebitda_adj','Base','FY31'):m}} |
| Bull ({{V('prob','Bull'):p}}) | Management delivers on cost, volume and 10X timing. Shortages and export curbs lift prices as well | {{R('np_q','Bull','FY30'):n}} | {{R('np_t','Bull','FY31'):n}} | {{R('ebitda_adj','Bull','FY31'):m}} |

**Why these odds.** Bear at {{V('prob','Bear'):p}}: NdPr traded near my bear price as recently as 2025, and the bear's three failures feed each other. Bull at {{V('prob','Bull'):p}}: it needs high prices, a good ramp and a plant on time, but the government has reasons to help.

**What moves the answer.** All figures are per share.

| Change | Base value | Weighted value |
|---|---|---|
| NdPr price in China $10 higher from 2027 | {{R('v_hi','Base','FY27'):px}} | {{R('w_hi','Base','FY27'):px}} |
| NdPr price in China $10 lower from 2027 | {{R('v_lo','Base','FY27'):px}} | {{R('w_lo','Base','FY27'):px}} |
| Mine cost $5 a kilo lower from 2028 | {{R('v_cl','Base','FY27'):px}} | {{R('w_cl','Base','FY27'):px}} |
| Mine cost $5 a kilo higher from 2028 | {{R('v_ch','Base','FY27'):px}} | {{R('w_ch','Base','FY27'):px}} |

Jefferies says each $10 is worth about $7 a share. I get about {{R('w_hi','Base','FY27')-V('val','W'):px}}, because the floor and the 30% share absorb much of any change. In separate runs, a price $10 higher, costs $5 lower and 10X on budget together gave a weighted value of $15 to $16. The bull case with Chinese prices at $225 and 10,000 tonnes gave about $50 a share. {{HALF}}

## Catalysts and entry

- **Late February 2027:** fourth-quarter results, the first 2027 capex figure and first GM magnet sales.
- **March 2027:** the company can start to call its notes. My numbers assume it does.
- **Mid 2027:** Apple magnet production. **10 July:** the US-China truce ends.
- **30 September 2027:** the law behind the government deal expires unless Congress renews it.

**Chart.** The stock is {{abs(T['dd_high']):p}} below its May high and {{abs(T['price']/T['sma200']-1):p}} below its 200-day average. It bounced from $31.63 on 16 December on trade headlines. The trend is down. My ranges are far below any support level.

## Main risks to owning it

- **Rare earth prices.** China sets them and can lower them.
- **Government money.** The floor and 10X need yearly funding. A senator questions the legal basis.
- **Three plants at once.** The heavy circuit, the first magnet plant and 10X are all new to this team.
- **More claims on the shares.** I expect new borrowing by 2028. The preferred is paid before you.

**It is three years on and the stock is down 90%. What happened?** Beijing kept the truce and let output grow. NdPr went back to about {{R('np_q','Bear','FY29'):px}} a kilo. The refinery stayed near {{R('np_t','Bear','FY29'):n}} tonnes. The new administration left the floor out of its budget and stopped 10X with over $1B spent. Cash was down to about {{R('cash','Bear','FY28'):m}} at the end of 2028. The plants were sold, and the government's preferred was paid first.

**What I would sell on, if I owned it.** A missed or late floor payment. NdPr below $85 for two quarters. 2027 output guided below 5,000 tonnes. A 10X budget above $1.6B.

## What I could not verify

- **Cost per kilo.** It is in no filing I read. It comes from conference transcripts and my own division.
- **VAT.** The contract is silent, and MP stopped publishing its realized price.
- **10X economics.** The cost and profit definitions were not filed. Money spent to date is my estimate of $200M. I count $66M of Texas grants and leave out about $135M of tax relief.
- **Magnet margins** at the first plant are my assumption. Lynas results come from press summaries.

_(Sources for every figure are in the Sources and Inputs tabs of model.xlsx and in data/research.md. This is research, not personal financial advice.)_
