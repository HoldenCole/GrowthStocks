# OCS catalysts, next 12 to 24 months

Dates marked (est.) are my estimate. Sources are in `data/research.md` section K. Values are the weighted value per share after one change, from the WhatIf tab. It is $3.43 today, and the start-buying range is $2.73 to $3.64.

| When | Event | Good outcome | Bad outcome | What it changes in the model |
|---|---|---|---|---|
| Early January 2027 | PREDICT-1, the dry eye trial, 176 people | Gene carriers feel at least 8 points better than on a dummy drop, and more than on the drop without the gene | No gap, or a gap only in a side measure | `p_l`. $3.55 after a win, $3.36 after a failure. Start range $2.84 to $3.79, or $2.69 to $3.58 |
| About 7 January 2027 | FDA ruling on Aldeyra's appeal, a rival dry eye drug | The FDA gives way: easier rules for all | Refused again | `l_p2` |
| After a PREDICT-1 win, any time | A partner licenses the dry eye drug | $300M up front, as Bayer paid for Perfuse. That gives $6.56 and a range up to $6.89, which is Watch by price | No partner, or Oculis pays for three more trials itself | `l_pk`, `l_sp`. My base counts $14M |
| 31 December 2026 to March 2027 | Last loan date passes. Yearly results on 2 March | A new or longer loan | A lapse fee of CHF 2.6M | `one_d` already counts the fee |
| By 28 February 2027 | Accure purchase closes | Ends most royalties on privosegtor | It does not close, and up to CHF 87.9M of later payments return | `cg` |
| Q2 2027 | First PIONEER-2 site | On time | Another slip. A launch a year late gives $3.25 | `ramp` |
| September 2027 | Dompé's NAION result | It fails, and the field is open | It wins and takes the lead | `q_x`. $3.31 with no wider use at all |
| Q4 2027 | First site of the MS trial | On time | Late | `ramx` |
| **Around year-end 2027 (company), mid-May 2028 (est.)** | **PIONEER-1, 210 people. The date that decides the case** | More people gain 15 pale letters than on a dummy drip, with a gap of 20 points or more | No clear gap, as with erythropoietin | `prior`, `cls`, `bf`, `pow`. I give a win 34%. $8.05 after a win, $1.08 after a failure. On the day my start range would be about $7.24 to $9.66 after a win, or $4.83 to $6.44 on the stricter test, and $0.95 to $1.27 after a failure. The shares would jump that morning too, so a win does not promise a chance to buy |
| Mid-2028 (est.) | New shares after a win | Sold above $20 | Sold near $4 | `plan`, `disc`. $3.45 if selling shares cost nothing |
| About the end of 2029 (est.) | PIONEER-2 | A second win, then a filing in the first half of 2030 | It fails, and about $25M is left before new money. The FDA may still accept one win: I give that 5%, 10% or 15% | `q1`. $3.39 if two wins are always needed, $3.65 if one is always enough |

## What would change the view

The view is Watch, for one dated event only: PIONEER-1. By price alone Watch would end at $4.55, and the price is $8.34. `event.json` holds the date, the odds and the ranges after a win and after a failure. It gets better if:

- The price falls to $4.55 or less with the facts unchanged. Then Watch holds on price too. Start buying begins at $3.64, and both tests agree at $2.69.
- PIONEER-1 wins and the shares trade inside the new range that day.
- A partner pays $300M or more up front for the dry eye drug.
- A large drugmaker buys in before the result.
- New data show that more than half of US patients reach a drip within two weeks.
- An FDA paper says that one winning trial is enough.

It gets worse if:

1. The PIONEER-1 result has not come by the end of September 2028. The company says around year-end 2027. I plan for mid-May 2028. Half a year later than that gives $3.05. After September 2028 the event no longer earns a Watch.
2. The company sells more than $100M of new shares below $7 before the result.
3. PIONEER-1 fails and the board keeps the cash for another idea.
4. A trial stops for safety. The FDA halted this drug once, in 2016, over animal data.

If PIONEER-1 fails, the view becomes Avoid unless the shares trade below about $1.30.

A win could lift the share price well above my value for a time. To make today's price fair at my odds, the shares would have to reach about $26 that day.
