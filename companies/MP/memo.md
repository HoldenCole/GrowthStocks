# MP Materials (MP): a strategic mine at a price that already assumes the good outcome

> **Verdict: AVOID at {{price:px2}}.** Buy below **{{buy:px}}**. Confidence: medium that the stock is overpriced, low on the exact value. Most of the value depends on rare earth prices after 2028, a magnet business that has barely started, and costs the company does not disclose. Prices as of {{date:d}}. On 24 December the stock was indicated about 6% lower before the open, after the US and China extended their truce to 10 July 2027. I use the 23 December close.

| | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| Probability | {{V('prob','Bear'):p}} | {{V('prob','Base'):p}} | {{V('prob','Bull'):p}} | |
| Value per share today | {{V('val','Bear'):px}} | {{V('val','Base'):px}} | {{V('val','Bull'):px}} | {{V('val','W'):px}} |
| Against price | {{V('UP','Bear'):pp}} | {{V('UP','Base'):pp}} | {{V('UP','Bull'):pp}} | {{V('UP','W'):pp}} |
| Without the government price floor | {{R('v_nf','Bear','FY27'):px}} | {{R('v_nf','Base','FY27'):px}} | {{R('v_nf','Bull','FY27'):px}} | {{R('w_nf','Base','FY27'):px}} |
| Share price in 5 years | about zero | {{V('p5','Base'):px}} | {{V('p5','Bull'):px}} | {{V('p5','W'):px}} |
| Yearly return, 5 years | near-total loss | {{V('irr5','Base'):p}} | {{V('irr5','Bull'):p}} | {{V('irr5','W'):p}} |
| Yearly return, 10 years | near-total loss | {{V('irr10','Base'):p}} | {{V('irr10','Bull'):p}} | {{V('irr10','W'):p}} |

**How exact is this?** Not very. A fair range for the weighted value is $9 to $15. In the base case the cash flow model gives only {{V('dcf','Base'):px}} and the year-five exit gives {{V('pvexit','Base'):px}}. About $1.3B of notes and preferred stock rank ahead of the shares there, so small changes in the business make large changes in the share value. My first draft of the inputs gave a weighted value of about $9. After reviewing it I raised later rare earth prices and magnet profits, cut the bear's odds from 30% to 25% and the discount rate from 10.5% to 10%, and valued the bear on a sale of the plants. All of that helped the stock. Treating the notes as debt in the base case then took some back. The verdict was the same each time.

The market values MP at about {{mktcap:m}} once every share is counted. Many data sites show about $7B because they miss 58M shares from notes, preferred stock, a warrant and staff awards.

## The case in five points

1. **The assets are real and scarce.** Mountain Pass is the only large rare earth mine in the US. Output of NdPr, the metal pair used in strong magnets, reached 1,018 tonnes in the third quarter, up 41% in a year. GM and Apple have signed for magnets.
2. **The floor is protection, not a profit engine.** The Defense Department pays the gap up to $110 a kilo until the end of 2035. It paid $51M in the fourth quarter of 2025 and $8M in the third quarter of 2026, because the market price rose. In my base case the floor is worth {{V('val','Base')-R('v_nf','Base','FY27'):px}} a share.
3. **Costs have not fallen yet.** I estimate mine cost at $65 to $70 per kilo of NdPr sold in every period since early 2025, though volume doubled. The company's July 2025 illustration of $410M of mine EBITDA at $110 needs an all-in cost near $43, after overhead and tax credits.
4. **The new Texas magnet plant (10X) earns a little less than its cost of capital.** The guarantee is $140M of EBITDA a year in 2025 dollars on a plant costing over $1.25B. On my numbers, finishing it costs shareholders about {{abs(R('txn','Base','FY27')):px}} a share, before over $200M of state and local incentives that I do not count.
5. **The good case is in the price.** My bull case has Chinese NdPr prices near {{R('np_q','Bull','FY30'):n}} dollars in 2030, {{R('np_t','Bull','FY34'):n}} tonnes a year by 2034 and 10X on time. It is worth {{V('val','Bull'):px}}.

![Value per share by scenario against today's price](charts/value.png)

## Where I differ from the market, and why the market may be right

**The market's view.** The average analyst target is about $63, in a range of $40 to $100. Buyers see a national champion with a floor under its price, a guaranteed customer for its magnets, and the US government as a shareholder.

**My view on revenue.** I have {{R('rev','Base','FY27'):m}} for 2027 against consensus of $659M, and {{R('rev','Base','FY30'):m}} for 2030 against $1.69B. Third-quarter revenue of $148M included a one-off $31.6M sale of heavy rare earth concentrate. I do not carry it forward. I also start 10X sales in 2029, because the company says commissioning begins in late 2028.

**My view on profit.** Before start-up costs I have EBITDA of {{R('ebitda_adj','Base','FY27')+R('su','Base','FY27'):m}} in 2027 and {{R('ebitda_adj','Base','FY30')+R('su','Base','FY30'):m}} in 2030. Consensus shows $235M and $1,063M. Treat those consensus EBITDA figures with care: the same source shows $49.6M for 2025, and the company reported $11.4M. The 2030 number is also far above the company's own illustration of "over $650M" at full output. For 2027 earnings per share I have a loss of {{abs(R('eps','Base','FY27')):px2}} against a consensus profit of $0.17. I count start-up costs, the non-cash write-down of the floor contract, and the preferred dividend.

**Why the market may be right.**

- **Scarcity has a price of its own.** Lynas, the Australian producer, trades at roughly $1.4M of enterprise value per tonne of NdPr it made last year. MP trades at about ${{ev/(1.018*4)/1000:n1}}M per tonne of today's output, but near Lynas's level on its design output of 6,075 tonnes. If investors keep paying Lynas-like prices, my exit multiple of {{K('mx_core'):n}}x is too low.
- **Every setback for trade helps the stock.** It jumped 14% on 22 December on fears of a Chinese export ban. A lasting ban is not in my cases.
- **MP can get rid of its notes.** They convert at $21.74 and it can call them from March 2027. If it forces conversion while the stock is high, base value rises to about $7 and the weighted value to about $12.60.
- **I leave out some projects.** The Saudi joint venture has no signed terms. Jefferies puts it at $2 to $5 a share.

**A tail case.** I ran the bull case with Chinese prices at $225 and output of 10,000 tonnes. It gave about $57 a share. A 5% chance of that instead of my weighted average adds about {{.05*(57-V('val','W')):px}}. It does not close the gap.

**What the price needs.** At a 30% operating margin, revenue must grow {{REV(2)['g']:p}} a year for ten years to earn {{K('wacc'):p}} on the stock. That would be {{REV(2)['rev']:m}} of revenue, about 30 times what Lynas sells today. New plants bring in only about 50 cents of revenue per dollar spent, so growth alone cannot justify the price. Much higher rare earth prices could.

![Growth needed to justify today's price at different final margins](charts/reverse.png)

## The business

| Business | Q3 2026 revenue | Who pays | What to know |
|---|---|---|---|
| NdPr oxide and metal | $101M | Japanese and other magnet makers, through Sumitomo and direct | 1,020 tonnes sold at about $99 a kilo, plus $8 from the floor |
| Heavies and other | $33M | One buyer took a $31.6M one-off lot | Normal run rate is about $1M a quarter until new circuits start |
| Magnetics, net of own NdPr | $14M | GM, mostly by using up cash paid in advance | $28M of GM's advance is left. Finished magnets ship from late 2026 |

**Customers.** Four customers made up 89% of product sales in the quarter. The government paid 64% of adjusted EBITDA in the first nine months through the floor, but only 20% in the third quarter.

**Advantages.** MP owns the ore, the refinery and the start of a magnet plant in one country. That is rare outside China. It is not a cost advantage. I estimate Lynas's cash cost at about $55 per kilo of NdPr sold, on twice the volume and including all its products.

**Competition.** China refines over 90% of rare earths. Lynas, Energy Fuels, USA Rare Earth and Vulcan Elements are all adding capacity, several with US government money. Outside China, NdPr sold at $95 in August, below the floor.

**Management.** Founder James Litinsky runs the company and chairs the board. They sold 885,000 shares at $65 to $71 in May and June outside any trading plan. In November two executives and a director bought about $3.6M at $35 to $37. That is a mildly good sign, but small next to $97M of sales by the chief executive in the year.

## The government deal

| Piece | Terms | How I treat it |
|---|---|---|
| Price floor | $110 a kilo, October 2025 to December 2035, no inflation increase, no volume cap | Paid to the end in base and bull. Bear: full to 2028, half in 2029, then nothing |
| Upside share | After 10X reaches full output, MP pays 30% of any price above $110 | Starts 2032 in base, 2031 in bull |
| 10X magnets | Government buys all 7,000 tonnes for ten years at cost, plus at least $140M of EBITDA a year, rising 2% | First sales 2029, full output 2032 in base. Bear: work stops in 2029 |
| Preferred and warrant | $400M preferred, now $436M with its 7% dividend, and a warrant on 11.2M shares, both at $30.03 | Shares in bull. A debt-like claim in base and bear |

**The weak point is funding.** The contract says money beyond fiscal 2025 is "not presently available" and promises only reasonable best efforts to get it. The floor costs the government little today. It would cost over $200M a year at $60 NdPr, which is exactly when MP would need it.

**China's 13% VAT.** The floor is measured against a price quoted inside China. The contract does not say whether the 13% sales tax in that quote is removed. Fourth-quarter guidance implies MP receives about 92% of the quoted price, halfway between the two readings. I run it both ways.

| Weighted value per share | With floor | Without floor |
|---|---|---|
| As modelled (92% of the quote) | {{V('val','W'):px}} | {{R('w_nf','Base','FY27'):px}} |
| Tax stays in (100%) | {{R('w_in','Base','FY27'):px}} | {{R('w_inn','Base','FY27'):px}} |
| Tax removed (88.5%) | {{R('w_ou','Base','FY27'):px}} | {{R('w_oun','Base','FY27'):px}} |

The answer moves by a dollar or two. In the bull case the deal costs shareholders money, because the 30% share takes more than the floor ever pays.

## Growth, margins and cash

![Revenue by segment in the base case](charts/revenue.png)

| Base case, US$ | FY25 actual | FY26 | FY27 | FY28 | FY31 | FY36 |
|---|---|---|---|---|---|---|
| NdPr tonnes sold | {{HA('NdPr tonnes sold','2025-12-31'):n}} | {{HQ('NdPr tonnes sold','2026-03-31')+HQ('NdPr tonnes sold','2026-06-30')+HQ('NdPr tonnes sold','2026-09-30')+1000:n}} | {{R('np_t','Base','FY27'):n}} | {{R('np_t','Base','FY28'):n}} | {{R('np_t','Base','FY31'):n}} | {{R('np_t','Base','FY36'):n}} |
| Price plus floor, $ a kilo | n/a | {{R('take','Base','FY26'):n}} (Q4) | {{R('take','Base','FY27'):n}} | {{R('take','Base','FY28'):n}} | {{R('take','Base','FY31'):n}} | {{R('take','Base','FY36'):n}} |
| Mine cost, $ a kilo | about 70 | {{R('np_uc','Base','FY26'):n}} (Q4) | {{R('np_uc','Base','FY27'):n}} | {{R('np_uc','Base','FY28'):n}} | {{R('np_uc','Base','FY31'):n}} | {{R('np_uc','Base','FY36'):n}} |
| Revenue | {{HA('Total revenue','2025-12-31'):m}} | {{R('rev','Base','FY26'):m}} | {{R('rev','Base','FY27'):m}} | {{R('rev','Base','FY28'):m}} | {{R('rev','Base','FY31'):m}} | {{R('rev','Base','FY36'):m}} |
| Operating profit | {{HA('Operating income','2025-12-31'):m}} | {{R('ebit','Base','FY26'):m}} | {{R('ebit','Base','FY27'):m}} | {{R('ebit','Base','FY28'):m}} | {{R('ebit','Base','FY31'):m}} | {{R('ebit','Base','FY36'):m}} |
| EBITDA before stock comp | {{HA('EBITDA before stock comp','2025-12-31'):m}} | {{R('ebitda_adj','Base','FY26'):m}} | {{R('ebitda_adj','Base','FY27'):m}} | {{R('ebitda_adj','Base','FY28'):m}} | {{R('ebitda_adj','Base','FY31'):m}} | {{R('ebitda_adj','Base','FY36'):m}} |
| Free cash flow | {{HA('Free cash flow (CFO less capex)','2025-12-31'):m}} | {{R('fcf','Base','FY26'):m}} | {{R('fcf','Base','FY27'):m}} | {{R('fcf','Base','FY28'):m}} | {{R('fcf','Base','FY31'):m}} | {{R('fcf','Base','FY36'):m}} |

My EBITDA includes floor payments and is after start-up costs, which the company leaves out. The FY36 fall in operating profit reflects the end of the floor and of a federal production credit.

- **Costs should fall from 2027.** I treat about 70% of mine cost as fixed. More tonnes, and the company's own reagent plant, take cost from about {{R('np_uc','Base','FY26'):n}} to {{R('np_uc','Base','FY28'):n}} dollars by 2028. That is my estimate. It has not shown up in the numbers yet.
- **Volume targets have slipped.** The goal of about 6,000 tonnes a year by the end of 2026 was missed. Guidance for 2027 is above 5,000, with the higher rate in the second half.
- **Cash looks ample but is spoken for.** MP held $1.34B at 30 September. I have it at {{R('cash','Base','FY28'):m}} by the end of 2028, after borrowing $400M. The company has not given a 2027 capex figure. My {{R('capex','Base','FY27'):m}} is an estimate.
- **Taxes.** A federal credit worth about 12% of mine cost steps down from 2031 and ends in 2034.

![Free cash flow and net cash by scenario. In the bear case the plants are sold in 2029](charts/cash.png)

## Shares and claims

MP has 178.3M common shares. If everything converts there are 244.6M, or 37% more. The two ways of counting matter.

| Security | Shares | If the stock is high | If the stock is low |
|---|---|---|---|
| Notes due March 2030 | 39.7M | Convert at $21.74, and $863M of debt goes away | MP must repay $863M in cash |
| Government preferred | 13.3M | Converts, worth doing above about $33 | Stays as a claim that grows 7% a year |
| Government warrant | 11.2M | Brings in $336M, or fewer shares if settled net | Lapses |
| Staff awards | 2.2M | Issued | Issued |

At today's price I count {{shares:n1}}M shares, with the warrant settled net. In my base case the stock falls below both conversion prices. The shares are then not issued, but $1.3B of claims rank ahead of holders. This is why the base case is worth so little per share.

## Valuation and scenarios

I weight a ten-year cash flow model, with ten more years of fading growth, equally with a year-five exit value. The two differ in the base case because the exit multiple is more generous than the cash flows support: it values the business at {{K('exit_eb5'):x}} EBITDA, and the cash flow model implies about {{V('imp','Base'):x}} by 2036. Debt then magnifies the gap. The exit adds three parts: {{K('mx_core'):n}}x for the mine and first magnet plant, {{K('mx_tx'):n}}x for 10X, and the present value of the floor payments left. The discount rate is {{K('wacc'):p}}.

In the bear case both methods give zero. I use a break-up value instead: the plants are sold at the end of 2029 for 75% of book value and all claims are paid first. At 50% of book, holders get nothing. At 100% they get {{R('bk100','Bear','FY27'):px}}.

| | What happens | China NdPr price 2030 | Tonnes 2031 | EBITDA 2031 |
|---|---|---|---|---|
| Bear ({{V('prob','Bear'):p}}) | Prices fall back below the 2025 average. The ramp stalls. A new administration stops the floor and 10X in 2029, just before $863M of notes fall due | {{R('np_q','Bear','FY30'):n}} | {{R('np_t','Bear','FY31'):n}} | {{R('ebitda_adj','Bear','FY31'):m}} |
| Base ({{V('prob','Base'):p}}) | Prices ease to 100, then rise about 3% a year. Design output is reached in 2030. 10X sells its first magnets in 2029, takes three years to fill and earns a little above its guarantee | {{R('np_q','Base','FY30'):n}} | {{R('np_t','Base','FY31'):n}} | {{R('ebitda_adj','Base','FY31'):m}} |
| Bull ({{V('prob','Bull'):p}}) | Shortages and export curbs lift prices. The mine expands. Magnet margins match the company's illustration | {{R('np_q','Bull','FY30'):n}} | {{R('np_t','Bull','FY31'):n}} | {{R('ebitda_adj','Bull','FY31'):m}} |

**Why these odds.** Bear at {{V('prob','Bear'):p}}: NdPr traded near my bear price as recently as 2025, and the bear's three failures feed each other. Bull at {{V('prob','Bull'):p}}: it needs high prices, a good ramp and a plant on time, but the government has reasons to help.

**What moves the answer.** All figures are per share.

| Change | Base value | Weighted value |
|---|---|---|
| NdPr price in China $10 higher from 2027 | {{R('v_hi','Base','FY27'):px}} | {{R('w_hi','Base','FY27'):px}} |
| NdPr price in China $10 lower from 2027 | {{R('v_lo','Base','FY27'):px}} | {{R('w_lo','Base','FY27'):px}} |
| Mine cost $5 a kilo lower from 2028 | {{R('v_cl','Base','FY27'):px}} | {{R('w_cl','Base','FY27'):px}} |
| Mine cost $5 a kilo higher from 2028 | {{R('v_ch','Base','FY27'):px}} | {{R('w_ch','Base','FY27'):px}} |

Jefferies says each $10 is worth about $7 a share. I get about {{R('w_hi','Base','FY27')-V('val','W'):px}}, because the floor and the 30% share absorb much of any change, and I use lower multiples. Even with a price $10 higher, costs $5 lower and 10X on budget together, a separate run gave a weighted value of about $15.

**A simple sum of the parts.** In the base case in 2031 the mine and first magnet plant are worth {{13*(R('ebitda_adj','Base','FY31')-R('ppa_d','Base','FY31')-R('tx_eb','Base','FY31')):m}}, 10X {{8*R('tx_eb','Base','FY31'):m}}, and the remaining floor payments about $0.1B. Take off {{R('debt','Base','FY31')-R('cash','Base','FY31')+57:m}} of net claims and divide by {{R('sh','Base','FY31'):n}}M shares. That gives {{V('p5','Base'):px}} in 2031, or {{V('pvexit','Base'):px}} today, close to my buy price.

**A test of the price.** At today's price, buyers pay {{ev/R('ebitda_adj','Base','FY31'):n}} times my base EBITDA for 2031, five years out. To earn {{K('wacc'):p}} a year from here, holders need the stock near {{price*1.1**5:px}} in five years. That is close to my bull case ({{V('p5','Bull'):px}}).

## Catalysts and entry

- **Late February 2027:** fourth-quarter results, the first 2027 capex figure and first GM magnet sales.
- **March 2027:** the company can start to call its notes. Forcing conversion would remove $863M of debt.
- **Mid 2027:** Apple magnet production. **10 July:** the US-China truce ends.
- **30 September 2027:** the law behind the government deal expires unless Congress renews it.

**Chart.** The stock is {{abs(T['dd_high']):p}} below its May high and {{abs(T['price']/T['sma200']-1):p}} below its 200-day average. It bounced from $31.63 on 16 December on trade headlines, and those headlines have now reversed. The trend is down. My buy price is far below any support level on the chart.

## Main risks to owning it

- **Rare earth prices.** China sets them and can lower them.
- **Government money.** The floor and 10X both need yearly funding, and a senator has questioned the legal basis.
- **Building and ramping three plants at once.** The heavy circuit, the first magnet plant and 10X are all new to this team.
- **More claims on the shares.** I expect new borrowing by 2028.

**It is three years on and the stock is down 90%. What happened?** Beijing kept the truce and let output grow. NdPr went back to about {{R('np_q','Bear','FY29'):px}} a kilo. The refinery stayed near {{R('np_t','Bear','FY29'):n}} tonnes. The new administration left the floor out of its budget and stopped 10X with over $1B spent. Cash was down to about {{R('cash','Bear','FY28'):m}} at the end of 2028, with $863M of notes due in March 2030.

**What would make me change my mind (up).** Two quarters of mine cost below $55 a kilo. Finished magnets at a disclosed margin above 25%. Notes converted. Multi-year money for the floor and 10X written into the budget. With all of these I would pay over $15.

**What I would sell on, if I owned it.** A missed or late floor payment. NdPr below $85 for two quarters. 2027 output guided below 5,000 tonnes. A 10X budget above $1.6B.

## What I could not verify

- **Cost per kilo.** It is not in any filing I read. The figures come from conference remarks and my own division. The split into fixed and variable cost is a judgment.
- **VAT.** The contract is silent, and MP stopped publishing its realised price.
- **10X economics.** The cost and profit definitions are in schedules that were not filed. Money spent to date is my estimate of $200M. I give no credit for over $200M of state and local incentives.
- **Magnet margins** at Independence are my assumption, set between the guarantee and the company's illustration for 10X.
- **The price test for calling the notes.** I did not find it in the pages I could open.
- **Lynas results** come from press summaries, and MP's call remarks from third-party transcripts.

_(Sources for every figure are in the Sources and Inputs tabs of model.xlsx and in data/research.md. This is research, not personal financial advice.)_
