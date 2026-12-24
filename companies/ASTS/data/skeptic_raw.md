# ASTS skeptic review (fresh reader, 24 December 2026)

**Bottom line: the Avoid is right, and it survives every test I would call reasonable.** The weighted value of $7.08 is about right, perhaps $0.50 to $1 either way. The faults are in what the memo says would change its mind, in a buying range that moves when the price moves, and in facts it leaves out.

**My own view, written before I read the reasons.** 2031: about 30M US users at $1.75 and 40M abroad at $0.50, so $0.9B of phone revenue and $1.2B to $1.3B in total. EBITDA multiple of 15x to 18x in the base and 20x to 22x in the bull. Odds 40-45 / 35-40 / 20. After reading, I would run 15x / 16x and 38 / 42 / 20. That gives $6.21 weighted and a start range of $8.36 to $11.86.

"Runs" below are full rebuilds of `model.py` in a scratch folder. My baseline reproduces the published numbers. Where users, pay or fleet change in the base, new shares are sold at that run's own prices.

## Answers to the points raised

| Point | View | Why |
|---|---|---|
| Base 2030 revenue $1.4B against $3.3B | About right, slightly kind | The base has 30M monthly users in 2029, its second year of near-constant service. SpaceX has 22M worldwide today with about 650 satellites. My cases weighted by the odds give $1.27B in 2030, 39% of consensus (two analysts) |
| A single base case understates value | True, small | Five base levels: $3.81 against $2.23, weighted $7.71 (reproduced). Doing the same in the bull gives $30.90 against $29.13 and adds $0.35. Together about $8.07, or about $11.30 with the big idea. No change of verdict |
| Bear at 40% | Defensible, high end | Notes' fair values in the 10-Q (30 Sept, stock at $58.86) imply roughly 25% to 40% odds of default in five years. That is my rough sum: 40% to 70% volatility, 20% recovery. It is a market-price measure, so real odds would be lower, but the stock has halved since. 35 / 45 / 20 gives $7.14, so it hardly matters. The bull odds matter: each point moved from bear to bull adds about $0.28 |
| $165M government backlog | An estimate, not flagged in the memo | $100M or $250M instead moves weighted value by $0.03. Disclose it, nothing more |

## Objections, most serious first

1. **ERROR: the main "change my mind" trigger does almost nothing in the model.** The memo names a carrier contract with fixed payments of $500M a year. `catalysts.md` says it "would move my base revenue towards consensus". But phone revenue is MAX(usage, minimum) (Base row 158), and base usage already passes $500M in 2029. *Runs:* $500M a year from 2028 moves the base from $2.23 to $2.27 and the weighted value to $7.09. $1B a year gives $2.64 and $7.24. *Fix:* restate the trigger as a payment on top of usage, or a price per user, or say it works by moving odds and by how much. What does move the answer is base pay about 2.9 times higher, which puts 2030 near consensus: weighted $24.79, start range $23 to $34, and today's price falls inside it. The memo should say that plainly: **if consensus revenue is right, this is a buy.**

2. **JUDGMENT (too kind): the buying range is worked out at a share price of $28.56.** Planned share sales use today's price as their starting point (base: $1.2B at $22.85 in 2027). If the stock falls into the range, those sales dilute more. *Runs, with later prices re-solved:* at $13.00 the range becomes $8.43 to $11.99, so the published top is already out of range when reached. At $10.34 it is $8.26 to $11.64. A plain refresh at $10.34 gives $8.04 to $11.09. *Fix:* publish the range that is consistent with itself, about $8.30 to $11.90, or warn that it falls with the price.

3. **ERROR: the $3.8B market figure is cited to a page that does not appear to carry it.** The "26% / 66% / 87% share" argument rests on ResearchAndMarkets' $3.79B for 2030. The cited ComSoc post is dated 11 May 2026. My reading of it found no such figure, and a search extract says that report came out in October 2026. The extract confirms the number, and says carrier partnerships are one of three revenue channels. *Fix:* correct the source (`facts.csv` rows 501-502, `research.md`, MarketCheck) and label it a search extract. No effect on value.

4. **PRESENTATION (hurts the bull side): a lower user forecast on that same page is left out.** Juniper expects just over 150M monthly users worldwide by 2031. The base has 68M in 2031 (45% of that) and the bull 133M (89%). The memo's fivefold range covers revenue only, and the big idea starts from Omdia's 411M. *Fix:* show both user forecasts. It is the best outside evidence that the base is not harsh.

5. **PRESENTATION: management's own revenue claim is missing.** The Q3 call says revenue is "approaching a billion dollars in the 12 months following commercial service launch". In March the same figure was for 2027. The base has $637M in 2028. This is the bull's best line, and its slip is the bear's. It is in `research.md` but not the memo. The Q3 release also says the 2026 guide has "upside based on recent contract signatures"; the memo sits at the low end and does not mention it. *Fix:* one sentence on each.

6. **PRESENTATION: the FCC deadline is missing from the memo.** Half the licence (124 satellites) must be working by 2 August 2030. The base has 104 at the end of 2030, so **the base case misses a licence condition**. Only `catalysts.md` says so. *Fix:* add it to the satellite section. I did not price a licence cut.

7. **JUDGMENT (too kind): the base exit multiple is propped up by another assumption.** 20x EBITDA before stock pay is about 40x after it. The stated reason is that it agrees with the assumed 10x in 2036. The model's own cash flows after 2031 support only about 12x (my estimate). *Runs:* 12x in the base gives $0.75 and $6.48 weighted; 15x in both base and bull gives $5.99. *Fix:* use 15x, or say the base is worth about zero without a growth multiple.

8. **JUDGMENT (too kind): launch cost falls while another memo here says launches are getting scarcer.** Cost per satellite drops from $26M to $15M in the base and to $10M in the bull. The RKLB memo reports SpaceX winding down Falcon 9 and Neutron's list price rising from $50-55M to $70M. The ASTS memo does not mention it. *Run:* a floor of $25M in the base and $20M in the bull gives $6.59 weighted. *Fix:* cite the RKLB evidence and show this line.

9. **PRESENTATION: "twice my users is worth $23" breaks the model's own capacity limit.** Base use of US capacity is 56% in 2036; doubling users makes it 112%. "Extra users cost AST almost nothing" fails at that point. *Run:* with enough satellites to carry them, the base is $21.96 and weighted $14.96. *Fix:* say "twice the users or twice the pay" and use $22 for users.

10. **PRESENTATION: the memo understates how much rests on a few outcomes.** It says half the bull's value uses a 2031 multiple. Half is the weight; the exit supplies 70% ($20.26 of $29.13). The bull is 82% of the $7.08. Bull and big idea together, 25 points of odds, are close to 90% of the $10.34 fair value. *Fix:* say so beside the range.

11. **JUDGMENT: the "$4 to $11" range is too narrow.** The memo's own table runs from $2.07 (bull pay halved) to $15.43 (base demand doubled). Bull users 40% lower gives $2.45; 50% higher gives $12.95. *Fix:* "$2 to $15, most likely $5 to $9".

12. **PRESENTATION: owner costs left out of the memo.** (a) AST must pay 85% of some future tax savings to former LLC holders. The model's note admits it is not modelled, while LUNR's model deducts its own version. It matters mainly in the bull. (b) 11.4M unvested share units are counted at zero; all in, weighted value is $6.91. (c) Avellan's two prepaid forwards cover 5M shares with floors near $56 and $60, so at this price the shares go to the bank in March 2027 and March 2028 unless settled in cash. *Fix:* one line each.

13. **PRESENTATION: the ASTS and FLY bear cases tell different stories.** In FLY's bear, AST pays half the licence cash and drops its rocket in 2028. In ASTS's bear it pays everything and stops in 2029. ASTS books the $400M in Q4 2026; FLY's base books it in 2027. *Fix:* use one story, or say each memo is cautious for its own company. Little effect here, because the bear's value is a rescue bid.

14. **PRESENTATION: "No satellite date in the record was met" is too strong.** The record shows the test satellite launching on 10 September 2022, inside its revised September date. *Fix:* "no original date was met". Also missing, and favourable: the 10-Q expects a replacement launch for the lost BlueBird 7 under the launch contract.

## Checked and found sound

- **Share classes.** 11,215,111 Class B and 78,163,078 Class C swap one for one (17 Nov prospectus). By themselves they carry only par value; the claim on profits comes from matching LLC units. 408M is right and 311M is wrong.
- **Convertible notes.** Principal and conversion prices match the 10-Q debt note and prospectus, including the $96.30 that `spot_check.md` could not see (10.3845 shares per $1,000). Debt is $4,160.969M. Treating the notes as debt at $28.56 is right.
- **Firefly.** $400M cash, 10M to 14M shares, 2.4M free to sell at once, then six months, one year and three years: same in ASTS, FLY and the prospectus. Neither memo claims the cash was paid.
- **Launch price and SpaceX.** Falcon 9 at $74M matches RKLB. SpaceX's 22M+ users, up 37% in a quarter, and $5,248M of segment revenue match the cited page. It gives no phone satellite count, so I did not confirm the 650.
- **Satellite accounts.** $506.6M against $235.4M, $1,711.5M under construction, $126.0M loss after $32.4M insurance: all match. The 10-Q does not say how many satellites the $271.2M covers, as the memo says.
- **Overbuilding.** Holding the base fleet at 104 adds only $0.08 to weighted value.

**Not confirmed:** the $1 to $2 T-Mobile pays per user, the Deutsche Bank and Berenberg figures, the tax agreement terms (from `research.md`), any December price for the notes, and any price in the carrier deal.

## Verdict

**Strongest argument against Avoid.** Three carriers with 310M phones have picked AST as their first partner, extra users cost little until capacity fills, and equity holders keep all the upside. If consensus revenue is right, fair value is about $27 and the stock is a buy today. The answer: that needs nearly three times my view of phone revenue, from a company with 12 of the 45 satellites it needs, no signed price and no phone customer yet.

**Would I sign it: yes, if** objections 1, 2, 3 and 6 are fixed before it goes out. None of them changes Avoid.
