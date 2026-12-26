# Skeptic review of STDN and what changed

A fresh reader with no stake in the model attacked it. Full text: `data/skeptic_raw.md`. The reader matched the share count, the contract terms and the memo's sensitivity table, then raised 14 objections. I went back to the 10-Q, the prospectus text, the Q3 call, World Nuclear News and our own BWXT file, and reran the model for every item with a number. The verdict stays Avoid at $7.81.

| | Before | After |
|---|---|---|
| Bear / base / bull value | $0.26 / $1.13 / $8.34 | $0.29 / $1.39 / $8.43 |
| Weighted value | $2.27 | $2.41 |
| Weighted value, counting my 5% odds of the frontier idea | $3.04 | $3.17 |
| Start buying (exact) | $2.64 to $3.52 | $2.74 to $3.66 |
| Buy more (exact) | $2.09 to $2.64 | $2.20 to $2.74 |
| Five-year return on the weighted price | -10% | -10% |
| Average of the three five-year returns | -22% | -21% |
| Base cash flow value / exit value | $0.69 / $1.57 | $1.10 / $1.67 |
| Bull cash flow value / exit value | $7.75 / $8.94 | $8.12 / $8.74 |
| Base revenue FY28 / FY31 / FY36 | $65M / $89M / $267M | $65M / $89M / $267M |
| Bull operating margin FY36 | 43% | 40% |
| Shares today / base 2031 / bull 2031 | 168M / 201M / 183M | 182M / 195M / 186M |
| Frontier odds the price needs | 36% | 35% |

Sizes below are changes in the weighted value, one at a time. They do not add up exactly.

| # | Objection | Verdict | What I did |
|---|---|---|---|
| 1 | Awards already granted are overcharged | Right | Same treatment as CRSP. All 25M options and awards are counted as shares. Their $112.0M of unbooked cost comes out of future stock pay, in the value and in later share issues. New awards are charged in full. I also raised new awards, to about $7M in 2028 and $12M a year from 2030, because the old figures left almost no room for them. Base +$0.20, bull -$0.13, weighted +$0.07. The memo says so |
| 2 | "68 tonnes" contradicted by my own bull | Right | The memo shows both routes: 23 tonnes at $33M with a 40% margin (the bull), or about 75 tonnes at $26M with 25%. It was 68: the company is worth more at today's price once every award is counted. The line on how sure you must be of the bull now says that it leaves out the Frontier case |
| 3 | The price does not agree with consensus | Right | Added. If $0.75 of profit in 2028 were certain, the stock would be worth about $12 to $15, so the price gives it roughly 50% to 65% odds. I give it about 5%, already covered by my Frontier odds. Each ten points adds $1.0 to $1.3 |
| 4 | Base 2028 revenue a little harsh | Rejected as a number, its sum accepted | Kept at $65M. By the end of 2028 the base has shipped about 80% of the firm orders, with 43% (Radiant) to 53% (Antares) of the contract time gone. That is not slow. The $408M against $563M sum is in the memo |
| 5 | Antares option used in a way the contract does not allow | Right. The 10-Q confirms one-tonne steps and a fixed price through 2030 | Now 0, 1 and 4 whole tonnes at $41M. Later tonnes sell at the market price. Under $0.01 |
| 6 | Three Antares facts missing | Right. All three confirmed | The price floor and ceiling after 2030, deliveries to 2035, and BWXT fuel for Mark-1 are in the memo, research file, facts file and spot check |
| 7 | Price halving about right, with two weak points | Accepted as text, no number changed | The memo shows the base price in today's money ($21M in 2036). It says the rule is a little harsh in 2028 and a little kind in 2036. I left both, because they pull in opposite directions |
| 8 | Bull unit cost too low, margin drop too sudden | Right, both fixed together | The bull now has the same plant and material costs as the base and gains only from size and yield: $11.8M a tonne in 2036 (was $10.75M), -$0.05. I did not go to $12.4M, because X-energy does not say whether its $10M to $11.5M includes inflation. Margins now reach the long-run level in ten steps in every case. That adds to the bull and takes from the base, whose margin has to climb: about +$0.04 net |
| 9 | Idaho staffed without orders | Right | In the base case it opens in 2027, then keeps a quarter crew in 2028 and 2029. Base +$0.05, weighted +$0.02 |
| 10 | Show options used by customer | Right | Table added: Radiant 50%, Antares 18%, both 29%, with each case |
| 11 | BWXT facts differ from our own file | Right | Comps tab, exit reasons and memo now use companies/BWXT: 3.8x sales, 24.8x EBITDA after stock pay, 7% to 9% organic growth. The 2028 finish date is gone from the catalysts, and marked as my guess in Inputs. No effect on value |
| 12 | 5x sales generous in base, 8x fair in bull | Right that it is generous. Kept | Working back at 12% a year from my year-ten multiples gives 4.3x for the base and 8.3x for the bull. I moved neither this nor item 4. Moving only one would tilt the answer. Moving both (Radiant a year faster, 4.5x) gives $1.66 base and $2.54 weighted. The memo shows it |
| 13 | Tax losses left after year ten are dropped | Right, but smaller | $283M was left. About $56M of it is stock pay that will never be deductible at my share prices. The rest is now worth $14M today in the base case, +$0.02 |
| 14 | "Down 85%" too mild | Right | Now "down about 90%" |

**Also tested and not adopted.** 4.5x and 7x sales give $2.29. A 14% discount rate gives $2.06. Fixed plant cost 25% higher gives $2.15. The reader's odds (40 / 42 / 18) give about $2.22.

**How it is built.** The shared engine cannot leave granted awards out of future stock pay, step a margin down after year ten, or carry tax losses past it. A new tab, AfterYear10, does the last two, and `model.py` patches the first into the case tabs. Six checks were added (91 in all).

**Still open.** Radiant's tonnes, option price and end date are my guesses, and they supply most of the options used. So are the cost of a plant and the uranium per core. I found no source that explains the 2028 consensus. Mark-1's fuel supplier rests on one secondary source that quotes Antares' chief executive.

**Strongest argument against my verdict, which I accept as unresolved.** Most of my fair value comes from the bull and Frontier cases, and their odds are judgment. The product runs in a reactor, cash is $223M, and firm orders rose 15 times in six months. A third firm customer above $40M a tonne would show that both price and volume here are too low. If the price never fell and a third more reactors were built, the weighted value would be $6.70. That is still below $7.81.

## 26 December 2026: year-five sale prices from outside evidence

The project changed one rule for every company. Year-five prices now come from a formula fitted on 1,864 past prices, moved by a third of the gap at which the industry sells today.

| | Before | After |
|---|---|---|
| Year-five multiple of sales, bear / base / bull | 0.7 / 5 / 8 | 0.90 / 3.35 / 8.54 |
| Bear / base / bull value | $0.29 / $1.39 / $8.43 | $0.29 / $1.15 / $8.66 |
| Weighted value | $2.41 | $2.35 |
| With my 5% odds of the frontier idea | $3.17 | $3.11 |
| Start buying | $2.74 to $3.66 | $2.67 to $3.57 |
| Buy more | $2.20 to $2.74 | $2.17 to $2.67 |
| Shares in 2031 against today, bear / base / bull | 1.21 / 1.23 / 1.18 | 1.50 / 1.30 / 1.20 |
| Verdict | Avoid | Avoid |

- **Industry step.** Without it the multiples are 0.77, 2.87 and 7.31, the weighted value $2.22 and the start range $2.53 to $3.38. The verdict is the same before and after this step. The six companies are BWXT, Curtiss-Wright, GE Vernova, Cameco, Centrus and X-energy, all named in this model before today. Curtiss-Wright and GE Vernova do much besides nuclear.
- **Year-ten multiples** follow the same formula: 1.03, 4.62 and 7.96, from 0.5, 3 and 4.5. They move only the ten-year return.
- **Old reasoning dropped.** The old 5 and 8 were partly checked against my own later cash flows. That is no longer allowed.
- **New shares:** small planned sales bring the counts to what past companies show. In a sale year the price is never above the case's own worth per share.
- **Test with my own peer multiples of 5 and 8:** weighted value $2.40, same verdict.
- **Chance of losing half.** The stock sells above 20 times sales. In the worst third of past cases like that, all lost half. So the record gives 35%, all of my bear odds. In my own cases the base also ends below half of today's price, which makes it 80%.
- **Bear check:** the bear's price in five years is 0.05 of today's, against 0.08 in the record. I left it: half of the bear is a wind-up that pays out its cash.
