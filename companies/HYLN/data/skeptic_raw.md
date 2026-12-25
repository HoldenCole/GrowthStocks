# HYLN: skeptic review, 25 December 2026

Price $2.06. The folder says Avoid, weighted $0.19 (big idea counted $0.28), start $0.24 to $0.32, buy more $0.20 to $0.24.

**My view in one line.** I sign the word Avoid. I do not sign the range. It is too low, mostly because the bull is not a real bull and the stop value in the bear counts the burn twice.

| | Bear | Base | Bull | Weighted | With big idea at 2% | Start | Buy more |
|---|---|---|---|---|---|---|---|
| Folder | $0.12 (75%) | $0.23 (15%) | $0.67 (10%) | $0.19 | $0.28 | $0.24 to $0.32 | $0.20 to $0.24 |
| Mine | $0.17 (73%) | $0.29 (15%) | $1.42 (12%) | $0.34 | $0.40 | **$0.34 to $0.50** | **$0.26 to $0.34** |

At my numbers the price is still four times the top of the range. My inputs are at the end. Reruns used `shared/strict/evaluator.py` with changed inputs; nothing in the folder or in `shared/` was edited.

## Objections, most serious first

1. **The bull destroys value on its own cash flows, and the floor hides it. JUDGMENT, too low.** Valuation shows $0.01. Behind the floor the enterprise value is -$264M and equity is -$145M, or -$0.81 a share. So in the "good outcome" the money spent on growth earns less than 13%. That is not a good outcome; a sensible board would license or sell. Yet 47.5% of the bull rests on the $0.01. On the 2031 exit alone the bull is $1.53. MODEL_GUIDE asks for the cause of a DCF and exit gap above 2x before publishing. The cause is the unit economics in objection 2, not a law of nature.
   Fix: give the bull unit economics that pay, and say in the memo that the published bull has a negative cash-flow value.

2. **The bull is a bull on volume only. JUDGMENT, too low, +$0.75 on the bull, about +$0.09 weighted.** It has the same learning rate and first-unit cost as the base, and a lower price than the base ($2,500 against $2,650).
   - Price: management said on both the Q2 and Q3 2026 calls that 1 MW of capacity is "approximately $2.5 -$3 million worth of annual revenue". The bull uses the bottom of that. The letters imply $2,667 or more. At $2,750, falling 1.5% a year, the bull is $0.87.
   - Plant: $1.5M per MW falls only to $1.2M. Mainspring's $175M factory for up to 1,000 generators is about $0.7M per MW. A fall to $1.0M by 2033 gives $0.70 alone.
   - Learning at 23%, inside the source's 21% plus or minus 4, gives $0.73 alone.
   - Together, with objection 3, the bull is $1.42. With learning left at 20% it is $1.12.
   - I leave the volume alone. 100 MW in 2031 is four years after a 2027 launch. Mainspring shipped first in 2020 and its first 190 MW tranche is for delivery from 2027. The brokers' $366M for 2029 deserves no weight in a case.
   - A stretched bull (about 160 MW in 2031) would be worth about $2.5 to $2.8. It belongs in the memo as the certain-success value.

3. **Two values in one case: the bull's share price path. ERROR against the house rule, too low, +$0.13 on the bull.** path.py starts at the blended $0.67, half of it the $0.01 floor, and climbs to the exit-only $2.46 in 2031. That is about 30% a year. So 2028 buyers pay $1.13 for a share the same case says will be $2.46 three years later. At the case's own 13% they would pay $1.70. Solve that again, with fewer shares sold, and the 2028 price is $2.03, the 2031 price $2.93 and the bull $0.80. The base barely moves ($0.22).

4. **The bear counts the burn twice. ERROR in method, too low, +$0.03 on the bear, +$0.02 weighted.** The 45 cents per dollar comes from market values on bad days, over gross cash. Those prices already held the market's fear of more burn. The model first burns cash to $85M and then takes the 55% cut.
   - It uses gross cash and ignores debts. From SEC data, liabilities were $28M at Embark, $21M at ElectraMeccanica, $76M at FREYR. On cash less all liabilities the ratios are about 0.37 Hyliion, 0.50 XL Fleet, 0.57 ElectraMeccanica, 0.72 Embark, 1.4 FREYR.
   - Hyzon had $30.4M of cash against $39.5M of liabilities. Its 0.28 cannot stand for a wind-up at a company with no debt.
   - The table is headed "what holders got", but only the Embark and ElectraMeccanica rows are deals. The rest are one-day prices. Hyliion's own rose 3.7 times after.
   - A wind-up at the end of 2028: $85M less closing 12, leases about 8, running costs and claims 8 leaves about 0.67 of the cash. I use 0.58 for the mix.

5. **The big idea uses fewer shares than the bull. ERROR, too high, about -$0.03 on the middle of the range.** Frontier says 420M shares, "the bull case, plus about 100M shares". The Bull sheet has 531M shares in 2036. Bull plus 100M is 631M, which gives $10.65 in ten years and about $3.13 today, not $4.71. Even at 531M it is $3.72. It is still far larger than either bull. The 1,500 MW also needs about $1.8B of plant at the bull's $1.2M per MW, and the tab does not show who pays. The 2% is sourced (1 of 59). The word does not depend on it. But a third of the published middle ($0.28 against $0.19) does, so show the range without it in the verdict box (the memo does).

6. **The case odds are fair, the yardstick is weak. JUDGMENT, neutral.** The list has losers in it, which is right. But sales are a poor sign of holder value:
   - T1 Energy counts as a bull on $983M of sales. Its market value is $159M and its shares are down 95%.
   - QuantumScape counts as a bear with a market value of $1.6B.
   - Eos is judged on 2025 ($114M). Its last four quarters are about $266M, still at a gross loss.
   - The list is SEC filers only, so it leaves out private makers, winners (Mainspring) and losers alike.
   So the 17% is no better founded than the 10%, and going below it is fair. If the rule moves, my weighted value runs from $0.26 (80/14/6) to $0.39 (60/25/15). The word never changes.

7. **An outside check the memo should carry, because it supports the word. PRESENTATION.** The memo's 0.17 average starts at 2020 and 2021 bubble prices, which a reader will dismiss. I restarted 11 of the 12 at 30 December 2022, after the bust, and ran them to now: Eos 1.16, Energy Vault 1.07, Solid Power 0.55, QuantumScape 0.46, SES 0.12, Enovix 0.11, Plug 0.09, T1 0.06, ESS, Hyzon and Nuvve about 0. Average 0.33. None doubled. (2022 prices and today's Eos, QuantumScape, Enovix and Plug from FMP; the other end prices from `similar_companies.csv`.) That times $2.06, discounted four years at 13%, is about $0.42. It backs Avoid and it backs a value nearer $0.40 than $0.19.

8. **Magnets look harmless because the test leaves out the harm. ERROR of design, too high in that test.** "Even a certain stop in both years moves the weighted value by less than a cent." The model only removes units that sell at a loss, so losing them costs nothing. A five-month stop during launch delays proof. With the stop and a one-year delay together the bull falls from $0.67 to $0.26 and the weighted value from $0.19 to $0.15. MODELER_BRIEF: an input that changes nothing is a fault or an irrelevance. Rewrite the sentence.

9. **The four reversals were not sound. JUDGMENT, too low.** "Every change raised the value, so I took back four" is itself a rule about direction. The test is evidence. For price there was evidence already: the $2.5M to $3M quoted on both calls. The base price should move to about $2,750 and the bull should not sit below the base. The four kept changes are fair. The weakest is the 40% sale odds in the base, since 7 of 59 were bought. It works better as "sold or wound up", which the board can always do. I use 50% on that basis.

10. **The base goes on when stopping is better. JUDGMENT, too low, about +$0.03 on the base.** Going on is worth about $0.08, a sale at the end of 2028 $0.45. A board with 19% founder ownership would not choose 1.18 billion shares and cash flows below zero in every year to 2036. I checked the loop of cheap shares: the arithmetic is honest and it does not make its own answer. The fault is the choice, not the sum. With my inputs the base is $0.29.

11. **"No odds for the bull case alone reach a Watch, not even 100%" depends on the thin bull. PRESENTATION.** With my bull certain, the top of the range is about $2.21, which is a start-buying signal. The statement needs the condition. The same goes for "even my bull case is worth less than the cash": mine is about twice the cash.

12. **A quotation that is not in the filing. ERROR, no effect on value.** The memo, dossier and model quote the 10-K as calling magnet imports "currently restricted". Four reads across the whole 10-K did not find the phrase. It says "We are currently experiencing limitations on the importation of high strength rare earth magnets that we previously sourced from China". Use that wording.

13. **Left out: management's statement on cash. PRESENTATION, too harsh.** On the Q3 call it said that capital on hand "is sufficient to carry us through commercialization". It also said more capital will be needed for growth. The memo gives only the second half. I would still keep the planned sale.

## Questions I was asked and where I came down

- **A value below cash is believable.** The stop value today is $0.47, or $0.66 with the technology. I redid it: 121.4 less 12, 8.7, 10 and 3 is $87.7M, over 187.8M shares. No one is proposing to stop, and the weighted value should sit below it. The gap was too wide. Mine is $0.34.
- **Navy work alone.** $45.5M left at a 7.5% margin is about $3.4M of gross profit in all. It cannot carry a listed company. At one times $20M of yearly sales it adds at most $0.11 a share, and the price of a sale in the base already pays for it.
- **Exit multiples.** 4.0, 2.1 and 0.8 follow the stated rule. GE's sale at 2.5 times checks. No change.
- **Class action at $3M, stock pay and the share count.** Fair, and unvested units are not counted twice.
- **Mainspring** is the best yardstick for a win. Six years after first shipment it was valued at $1.07B in July 2026 (Forge, from company certificates). My bull is worth about $1.1B in 2031.

## Second calculation

I reran `second.py` as it stands: bear $0.13, base $0.26, bull $0.76, weighted $0.21, as stated in spot_check.md. The formula evaluator gives $0.12, $0.23, $0.67 and $0.19 with no gap to the workbook. second.py uses the same inputs, floor and kind of share path, so it cannot find objections 1 to 4.

## Checked at source

| Item | Folder | Source |
|---|---|---|
| Price, 24 Dec 2026 | 2.06 | 2.06, price file; 2.06 implied by FMP market value |
| Cash and investments | 121.4 | 16.706 + 37.914 + 66.740, 10-Q |
| Shares, 6 Nov 2026 | 178.92M | 178,923,821, 10-Q cover |
| Unvested units | 8.88M | 8,878,685, 10-Q |
| Leases | 8.7 | 1.482 + 7.166, 10-Q |
| Share program used | none | "No shares were sold", 10-Q |
| Q3 sales, net loss | 7.45, 11.1 | $7.5M, $11.1M, release |
| 2026 sales guide | 18 | about $18M, release |
| Year-end cash guide | 115 to 120 | same, release |
| Money left on contracts | 45.5 | $45.5M, release ("military contracts") |
| Large Navy contract | 41.7, to July 2029 | about $42M, 36 months, cost plus fixed fee, 8-K |
| Older Navy contract | 21.6 | $21.6M, 10-Q |
| Output now, later, Austin | 5 to 10, 15, 250 MW | same, Q3 call |
| Plant per MW | $1.5M | about $1.5M, Q2 and Q3 calls |
| Sales per MW | $2,500 per kW used | **$2.5M to $3M**, both calls |
| Letters | 750 units, over $400M | same, Q1 release |
| VFG letter | 250 units, 50 MW | same, Q1 release |
| Staff | 113 | about 113, 10-K |
| First efficiency | 45% | about 45%, 10-K |
| Federal tax losses | 447.4 | $447.4M, 10-K |
| Mainspring and AEP | 190 MW "firm" | "initial" 190 MW, up to 1.6 GW through 2034, POWER, Utility Dive |
| Mainspring plant | about $0.7M per MW | $175M, up to 1,000 units a year, Latitude |
| Mainspring value | $1.07B | $1.07B, July 2026, Forge |
| Bloom | 33.8%, 17.8%, $4.4B to $4.6B | same, Q3 release |
| GE engine unit | 2.5 times | $3.25B over $1,317M, GE |
| Learning | 21%, give or take 4 | same, abstract |

**Not checked.** The Enverus article (4 GW a year, behind the big idea) returned only a verification screen, and I did not work around it. USAspending returned no contract data, so I used the 8-K. Hyzon's final payment to holders was not found. Wide-list entries were not checked one by one.

## My inputs

- **Bear:** 0.58 of cash at the end of 2028, not 0.45. Spending of $40M and $26M in 2027 and 2028, not $41M and $33M, because the board sees the failure in 2027.
- **Base:** price $2,750 in 2027, falling 1% a year. Plant $1.6M per MW falling to $1.2M. Sold or wound up 50%, not 40%.
- **Bull:** price $2,750, falling 1.5% a year. Learning 23%. Plant $1.5M per MW falling to $1.0M by 2033. Volume, spending, weights and exit multiples as in the folder.
- **All cases:** new shares sell on one path, the 2031 price discounted at 13%, with 2027 halfway from today's price.
- **Big idea:** 2%, at $3.1 to $3.7 today.
- **Range:** 0.75x multiples give $0.34 to $0.35, 1.5x give $0.50 to $0.51.

**Strongest argument against Avoid:** a rival has just won a large utility order at a similar price, buyers are short of power, and a small company with a working unit can multiply on one firm order. It fails on price: even a certain bull at my kinder numbers is worth $1.42 at normal multiples, less than $2.06. Only a certain bull and generous multiples together reach the price.

**Would I sign it:** yes for the word Avoid. Yes for the range only if objections 1 to 5 are fixed, which should bring it to about $0.34 to $0.50.
