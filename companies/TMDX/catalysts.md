# TransMedics catalysts, next 24 months

Dates marked (est.) are my estimate. Sources are in `data/research.md` section K. Values are the weighted value per share after one change, with the start-buying range in brackets, from the WhatIf tab. Today it is $69 (62 to 83).

| When | Event | Good outcome | Bad outcome | What it changes in the model |
|---|---|---|---|---|
| 7 Jan 2027 | US safety rules on pumping blood inside the donor, first phase | Fewer centres use it. $72 (64 to 85) if base liver share reaches 65% | No effect. $64 (57 to 76) if it stops at 50% | `lv_s` |
| Late Feb 2027 (est.) | Fourth-quarter results, 2026 case count, first 2027 guide | Middle of the guide at $924M or more: $92 (83 to 110). My chance: 63% | Below that: $30 (27 to 36), for all weaker guides together | Case odds move to 26 / 38 / 36 or 69 / 28 / 3. Reasons in `data/spot_check.md` part 7.3 |
| Q1 2027 | Heart trial (ENHANCE B) and lung trial (DENOVO) start | First patients by March | Both approvals two years later: $66 (59 to 78) | `ht_t`, `lg_t`, `ht_u`, `lg_u` |
| H1 2027 | Service opens in Italy, the Netherlands and Belgium | More than 140 cases a quarter outside the US by the end of 2027. Twice my cases: $74 (66 to 88) | Volume stays near 95 a quarter: $58 (52 to 69) | `eu_n` |
| About May 2027 | First data on longer heart storage (ENHANCE A) | Filing in 2027 | Data are weak or late | `ht_s`. Small effect |
| July 2027 | Bank loan ends, $55M | Replaced by a larger, cheaper loan | A costly loan | `draw_nl`, `rate_nl` |
| 2027 (est.) | Yearly donor count for 2026 | Growth of 3% a year from 2028: $74 (66 to 88) | Falls of 3% a year: $63 (56 to 75) | `don` |
| H2 2027 | Cold box (CHOPS) decision, first kidney patients | Kidney certain: $72 (64 to 85) | No kidney: $64 (58 to 78) | `p_kd` |
| 31 Dec 2027 | Fixed price for the headquarters ends, $374.6M | Bought from cash and a loan | Fitting out costs $50M more: $68 (61 to 82) | `repay_hq`, `capex_core_d` |
| 2028 | Heart trial results, then the FDA | Win: $71 (64 to 85) | Fails: $66 (59 to 79) | `p_ht` |
| 1 June 2028 | $460M of notes fall due | Shares above $94: they become shares, $69 (62 to 82) in base | Below $94: cash, with a $200M loan. This is my base case | `conv_cv`, `repay_cv` |
| 1 Oct 2028 | Medicare starts to check agency charges for hearts, livers and lungs | Price holds | Product price 10% lower: $61 (54 to 72) | `p_pr` |
| Any time | Securities lawsuit, now in discovery | Settled by insurers, the bundle stays | $100M more: $68 (61 to 81). If the bundle ends and 30% of flight and surgeon sales per case go: $59 (53 to 71) | `leg`, `p_fl`, `p_su` |

## What would break the thesis

1. A ruling, settlement or company step lets hospitals buy the machine without its flights and surgeons.
2. US product sales fall for two quarters in a row.
3. The product price per case drops more than 5%.
4. Donors fall more than 5% again in 2027.
5. The 2027 guide has a middle below $850M.

## What would make me pay more

1. Liver share above 55% with a steady price.
2. Two quarters in which US cases grow 5% or more.
3. An operating margin above 18% in 2027 without cutting the trials.
