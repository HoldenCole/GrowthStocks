# PONY: skeptical portfolio manager review (cold read)

24 December 2026. Snapshot reviewed: `model.xlsx` and `writeup.docx` saved at 16:52. All $ per share unless stated. "My arithmetic" means I computed it; it is not in a source.

**Would I sign it: no as "buy more". Yes as one small "start buying" position, if objections 1, 2, 5 and 6 are fixed.**

## My own case, written before I read the memo or model

I used only `research.md` and general growth base rates (judgment).

| Case | My odds | Revenue 2031 | Year-5 price | Memo: odds, year-5 price |
|---|---|---|---|---|
| Bear | 45% | $250M | $1.0 | 40%, $0.28 |
| Base | 40% | $500M | $3.1 | 45%, $2.47 |
| Bull | 13% | $1.5B | $11 | 15%, $16.75 |
| Tail | 2% | over $4B | $30 | 3%, about $45 (big idea carried to 2031) |

My average year-5 price is $3.72. The memo's is $3.74 without the big idea. I expect 4.8% a year from $2.94; the memo's Valuation tab says 4.9%. At 12% mine is worth about $2.0 today. We agree on the exit value. We disagree on what the rule does with it.

## Why 5%, 16% and "buy more" sit in one workbook

| Step (from $2.94) | Average year-5 price | Return a year |
|---|---|---|
| Three cases at my multiples (`Valuation!E28`, `E29`) | $3.74 | 4.9% |
| Add the 3% big idea (`Frontier!B17`) | $4.97 | 11.1% |
| Replace exit prices with fair value grown at 12% (`BuyZone!D27`) | $6.13 | 15.8% |

- **Big idea: +6 points.** 3% x $25.50 adds $0.68 net to fair value ($2.80 to $3.48).
- **Cash flow value: +5 points.** Discounted exits alone give $2.12. Blending in cash flow and break-up values gives $2.80. The bull cash flow half adds $0.64, the bear break-up half $0.13, and the base takes off $0.08.
- **Price returns to fair value.** $6.13 needs a bull price near $24.7 in 2031, not the model's own $16.75. That is 4.7x sales, the "high" multiple. So 16% is not the return "on my multiples".

## Objections, most serious first

**1. ERROR (shared engine): the 7% safety check does not test what it says.**
- The guide says the top of the start range must return 7% a year "on your own multiples". `BuyZone!D20` tests fair value grown at 12% instead. It never looks at the model's year-5 prices.
- At the top, $3.93, the model's own year-5 prices return 4.8% a year with the big idea and -1.0% without it. That is the lowest of all 23 companies (median 10%). The memo says "at least 7%" and shows 9%.
- Fix for every company: top = the lower of value at high multiples and [average year-5 price including the big idea / 1.07^5]. The rest of the rule stays.
- PONY becomes **start $2.66 to $3.55, buy more $2.44 to $2.66**. Signal: **start buying**.
- Fairness test on all 23 workbooks (snapshot; some were being edited): start top rises for 12, is unchanged for 9, falls for 2 (PONY -9.8%, NTLA -2.2%). Average change +1.2%. Buy-more limit: average +0.2%. Only PONY's signal changes. So it is neither harsher nor kinder overall.

**2. ERROR: the 16% return is mislabelled.** `BuyZone!D27` says "Return a year, my multiples"; the memo says "if I am right". On its own multiples it is 11.1% with the big idea and 4.9% without. Fix for all: compute it from the year-5 prices. Most other companies then show a higher return than today (CAI 4.9% to 7.5%, for example), so this is not a one-way change.

**3. JUDGMENT: the bull cash flow value contradicts the bull exit value, and it carries the signal.**
- Bull is $17.96 on cash flow and $9.48 on exit: 1.9x, the widest of the 23 (median about 0.7x). 88% of the cash flow value comes after 2036.
- The cash flows imply $28 a share in 2031, or 29x EBITDA before stock pay. The exit uses $16.75, or 16.8x. Both cannot be "mine".
- I side with the exit. 16.8x is already high for a company run from China: Baidu is at 2.5x and Uber at 16.5x.
- Effect: bull on exit only takes the weighted value from $2.80 to $2.16. A 15% bull terminal margin (now 21.5%) gives $2.50.
- Fix: explain the gap and show both. Do not change the weights for PONY alone.

**4. JUDGMENT: the odds are generous, in base as well as bull.**
- The memo admits only about 2% of small companies matched the bull. It leaves out of the memo that its **base** case also needs about 29% a year after inflation for ten years. Its own source gives 7.7% above 30% and 11.9% above 25% (stated only in the Frontier tab notes). Yet base and bull together get 60%.
- In fairness: revenue is up 75%, the fleet beat targets, and the bull's 2030 revenue ($1.74B) is below the lowest analyst ($2.06B). So I would not go to 2%.
- Effect of bull odds, with the difference split between bear and base: 12% gives value $2.41 and corrected start top $3.23. 10% gives $2.16 and $3.01. Moving 15 points from base to bear costs only $0.11.
- Fix: put the base-case base rate in the memo. I would use 12% bull.

**5. ERROR of omission: the US investment-ban risk is missing.**
- The annual report says Pony is "likely to be deemed a Covered Foreign Person" under US outbound investment rules, because it builds AI for controlling robots. It warns that changes could make the shares, "in extreme cases, become worthless" ([20-F, p.48](https://www.hkexnews.hk/listedco/listconews/sehk/2026/0422/2026042201812.pdf)).
- On 26 October 2026 the US Treasury proposed to move AI from "notify" to "prohibit", and its definition names "robotic or other autonomous or unmanned systems" ([proposed rule](https://www.govinfo.gov/content/pkg/FR-2026-10-26/html/2026-21786.htm); [Cleary summary](https://www.clearygottlieb.com/news-and-insights/publication-listing/treasury-proposes-rule-implementing-coins-act)). Law firms expect a final rule by March 2027.
- What it does not do: listed securities stay excepted, so buying PONY on Nasdaq stays legal under the proposal. Follow-on shares identical to listed ones are excepted under current guidance.
- What it could do: shut US investors out of private placements and strategic stakes. The base case must raise about $823M from 2029.
- Delisting over audit access is already covered fairly in the memo: inspectors have had access since 2022, and the Hong Kong listing is a real fallback. The investment rule is not covered in the memo, `research.md` or `catalysts.md`. Fix: add the risk, a March 2027 catalyst, and a sell trigger if the listed-share exception narrows.

**6. ERROR of omission: US tax is worse than the memo says.**
- The memo says extra tax applies "unless an election is made". The 20-F says the company does **not** intend to supply the data for the main election (QEF). Only the mark-to-market election is left: gains taxed each year as ordinary income.
- At about $3, cash and listed shares are over 80% of market value plus liabilities; the test is 50%. On that method Pony is very likely a passive foreign investment company in 2027 unless the shares average about $4 or more (my arithmetic).
- No effect on value before tax. It is a large cut to a US taxpayer's bull-case gain. Fix: say so in the verdict box.

**7. PRESENTATION: the "buy more" label was one cent wide and has already gone.**
- The shares traded at $3.06 on 24 December, above the $2.95 line, so the current rule already says "start buying".
- I ran eight adverse changes and one favourable one, each on its own. All eight adverse ones cut "buy more" to "start buying". Lower bull fares (base level) give a line of $2.66, a 14% discount rate $2.41, research 25% higher in all cases $2.65.
- "Buy more 25% below" is also misread easily: $2.95 is only 15% below the $3.48 middle, because the range is measured from its high end.
- The memo overrides its own signal in words, yet its generated section still says "The signal today is **buy more**". Fix the formula (objection 1) rather than override by hand.

**8. JUDGMENT, in the company's favour: most of the cash is legally reachable. Control is the real barrier.**
- At December 2025, $1,173M sat in the Cayman parent as cash, short-term and long-term investments (20-F note 18), against $1,360M for the group on the new measure. That is up to 86%; a little of it may be private stakes. $247.6M in yuan was under Chinese currency control. The contract (VIE) structure ended in 2024. Class A and B rank equally in a wind-up.
- The $918.9M of "restricted net assets" is mostly money already sent to China, not cash on hand. The parent lent subsidiaries $193.5M in 2025. Money that goes in does not come back.
- Nobody can force a payout: the chief executive has 51.5% of votes. No buyback is running.
- The memo's "about a fifth in yuan" is right but undersells the parent's holding. Fix: add the parent figure, and say the split has not been updated since December.

**9. ERROR (small): "no loan that it discloses" is wrong.** The [interim report, p.16](https://www.hkexnews.hk/listedco/listconews/sehk/2026/0923/2026092300694.pdf) says $1.4M of deposits were pledged "as security for bank borrowings of the Group". The model does deduct $17M as a possible loan (about $0.04 a share), and the Inputs tab knows about the pledge. Fix the memo sentence.

**10. PRESENTATION, too harsh: the Uber deal.** The memo quotes only "under agreements in negotiation". The interim report calls Uber's 2,000 cars a "contracted deployment", then counts them inside the 4,000 "in negotiation". The filing contradicts itself. Say so. This is the biggest swing in the base case: $1.22 to $2.53.

**11. JUDGMENT, mixed: base revenue against consensus.**
- 2027: $224M is below the **lowest** of 16 analysts ($234M; average $325M). Growth drops from 80% to 38%, then rises to 44% and 46%. That dip needs a reason. The memo should say it is below the low end.
- 2030: $664M is under a third of the lowest estimate ($2,060M). I trust the memo more here. Consensus needs revenue to double every year for four years, and only two analysts forecast 2030 earnings.
- I would raise 2027 modestly and leave 2030. Little value moves: 2027 is a loss year.

**12. JUDGMENT: fares, car ownership and research spending hold up, with two soft spots.**
- Fares: my separate check agrees. Q3 service revenue of $25.2M less trucks of $18.0M leaves at most $7.2M for fares, engineering and other services. The memo's $3.5M fits. But 2027 needs $35M, 2.5x the Q3 pace.
- Car sales: in 2031 the base books $146M (16% of revenue) from cars sold to Chinese partners that Pony then rents back. That is close to financing its own fleet. The low 0.6x multiple covers it, but the memo should say it.
- Research: about $212M a year at the Q3 pace, against $208M in 2027. It then grows only 3% to 4% a year while the fleet grows eighteenfold. 25% more in every case takes the weighted value to $2.42.

**13. PRESENTATION: founders' pledges. Forced-sale risk is small; the signal about trust is not.**
- 5.5M pledged shares are 1.3% of all shares and about one and a half days of US trading. A prepaid forward is not a margin loan: below the floor the founder keeps the cash and hands over shares. A bank hedging the contract can still sell shares short as the price falls. The memo should add that.
- The policy ban on pledging "in any circumstance" is quoted correctly (20-F insider trading policy, part E). The chief executive raised cash near $6.54, and the stock has since more than halved.
- Not verified at source: SEC.gov refused my requests, so I relied on the project's own reading. The FMP feed confirms the chief executive's 3.0M-share forward of 30 September.

**14. PRESENTATION: the short-seller table is fair but skips two points.** The [report](https://grizzlyreports.com/pony/) also says California revoked the with-driver test permit in May 2022 for failing to monitor safety drivers' records (restored that December), and that Pony paused service in Yizhuang after the 2025 fire. Neither is in the table. The revocation is a control failure and should be easy to confirm at the regulator. I agree the falsified-data claim rests on one anonymous post and is unproven.

## Checked and correct

| Item | Source | Result |
|---|---|---|
| Class A 354,115,466; Class B 81,088,770; options 1,044,929; units 15,293,765 | November monthly return | Match |
| Cash $1,154.0M; June restated to $1,206.1M | Q3 release, p.7 | Match |
| June as first published, $1,390.5M | Interim report, p.16 | Match |
| Cash rebuild: 358.1 + 722.9 + about 180 - about 107 listed shares | Q3 balance sheet | Ties to $1,154M |
| Q3 revenue $44.6M, cash burn $78.2M, burn over 12 months $276M | Q3 release | Match |
| Fare per car $27.4; 202 of 726 cars charging | Prospectus summary | Match |
| Consensus $324.9M (2027) and $2,668M (2030) | FMP | Match |

**The restated cash looks like a definition change, not missing money.** The gap equals listed shares now left out, and the new caption says "debt instruments". The memo is right to use the lower figure.

**Is the signal sound for a company like this?** Not as "buy more". One feature I expected to be unusual is not: 79% of fair value comes from bull and big idea, against a project median of 77%. A penalty for lottery-like value would hit nearly every company, so I do not propose one. What is unusual is that PONY's exit value is only 81% of its fair value, the lowest of the 23. The corrected 7% check catches exactly that. NTLA also shows "start buying" today, so PONY is the first "buy more", not the only buy signal.

**Strongest argument against owning it:** you pay about $3 for $2.56 of cash that falls by roughly $0.60 a year, under one person's control, for a service with about $3.5M of fares a quarter.

## Would I sign it

**Yes if:** the label is "start buying"; the 7% check and return label are fixed for all companies; the memo adds the US investment rule and the missing tax election; and the position is one that can go to zero. I would not add before the March results.
