# Skeptic review of DTIL and what changed

A fresh reader with no stake in the model attacked it. Full text: `data/skeptic_raw.md`. They raised 13 objections. I checked each at source. The signal moves from Avoid to Watch, and it hangs on one dated event. The stricter test still says the price is far too high.

| Per share, US$ | Before (price 8.00) | After (price 7.52) |
|---|---|---|
| Bear / base / bull value | 0.71 / 3.93 / 13.64 | 0.45 / 2.74 / 20.55 |
| The same, if Phase 2 works (weighted) | 2.45 / 7.17 / 19.28 (9.91) | 0.54 / 5.26 / 32.58 (12.67) |
| The same, if it fails (weighted) | 0.40 / 1.41 / 4.11 (1.19) | 0.43 / 1.13 / 2.85 (0.97) |
| Weighted value | 4.39 | 5.03 |
| Weighted value, with my 1% odds of the big idea | 4.85 | 5.49 |
| Start buying | 3.97 to 5.36 | 4.55 to 6.07 |
| Buy more | 2.98 to 3.97 | 3.42 to 4.55 |
| Stricter test: start buying / buy more | none | 2.97 to 3.97 / 2.30 to 2.97 |
| Phase 2 odds the price needs (mine: 30%) | 73% | 52% |
| Weighted return a year, 5 years / 10 years | -3% / 2% | 1% / 4% |

The weighted win and failure use the odds of each result in each case, because a win is likelier in the better cases. My first memo table used plain case odds there, which did not blend to the weighted value. No input or value changed with that fix.

The new share price alone moves the old value by 2 cents. The new values were written down with their evidence before the first run. What I changed after it is listed below.

| # | Objection | Verdict | What I did | Effect on the weighted value |
|---|---|---|---|---|
| 1 | The dated-event rule for Watch is not argued | Right | Applied as written. The company dates the first Phase 2 data to the second half of 2027. Good data would lift my start range to 7.12 to 10.63, which holds the price (45% chance). Bad data: 2.57 to 3.66. A Phase 2 win, which I date to the end of 2028: 13.00 to 18.98. A failure: 1.00 to 1.33. The memo gives the case against too | None |
| 2 | The sell trigger fires in my own base case | Right, my error | Now nine or more relapses in the first ten (15% likely in base), or under 20% controlled in 20 or more people (11%). The share-sale trigger had the same flaw, since my base path sells near $4, so it is now $3 | None |
| 3, 5, 7 | Buyer and licence prices ignore what the drug is worth | Right | A buyer pays 80% of the drug's value to it, up to Akero's $4.7bn. A licence is worth 25%. The 80% is the middle of Bluejay (70%) and 89bio (95%), run through the same formula. Six deals after Phase 2 and seven companies with no buyer are in the Deals tab. Bear 400 to 0, base 820 to 574, bull 1,210 to 2,955 | 4.38 with the old fixed prices |
| 4 | Base pace is not Japan's pace | Right, my error | 5,600 patients out of 188,000 on pills is 3.0%, or 4.0% of the three in four who qualify | See 8 |
| 6 | The company's own words on the August 2025 event are missing | Right | Added in full, next to the fact that the November table does not mention it. My guess at a reason is gone | None |
| 8 | Lowest patient counts used everywhere, Korea and Taiwan left out | Right on the counts | Polaris everywhere: US 120,000 to 144,000. Korea and Taiwan added, at a lower price | 3.81 with the old counts, pace and prices. 4.15 without Korea and Taiwan |
| 9 | Partner income has no derivation | Right | New Partners tab: nine payments under three contracts, at published odds, less a quarter for Servier | 5.33 with the old figures |
| 10 | The licence route has no closing cost | Right, my error | It now pays 18 to close, and the cash left is treated as after a failure. The part not returned stands for the overhead of the muscle drug and partner contracts | 5.12 without it |
| 11 | Money spent on a muscle drug worth nothing | Right, my error | Spending stops after the first biopsies in bear | Under 0.01 |
| 12 | "That is the real opening" is too strong | Right | Now says how many patients are above the limit is not known: 4,203 is a mean and no median is given | None |
| 13 | My range moves deal prices, the other gene editors' ranges do not | Right | The range now moves only the discount rate, as theirs do. Deal prices follow, because they are a share of value. The memo says so in one sentence | None on the value. The range is a little narrower |

**What moved the value most.** Each step is taken alone from the final model.

1. Patient counts, pace and prices outside the US together: 3.81 to 5.03. Korea and Taiwan are 0.88 of that.
2. Deal prices tied to value: 4.38 to 5.03. This cuts bear and base and lifts bull.
3. Partner income by contract: 5.33 to 5.03.

**What I changed after seeing a first result.** Three things.

- The cash in the licence route is now treated as after a failure. In bear the drug is worth nothing, and the first run handed holders all the cash just because it was called a licence. This cut the value from 5.08 to 5.03. It also took the edge of Watch on price from 7.66 to 7.59, close to the price of 7.52.
- The share price path was refitted to the new case values, and the warrant cost in a sale was recomputed. Both together: under 0.01.
- The bull case now treats almost as many people as the big idea did, so the big idea is restated as 100,000 people at $45,000, not 60,000 at $75,000. Its sales do not change.

**What I rejected.**

- Dividing the old 4.7% pace by 0.75 and then using the Polaris counts (4 with 8). The 4.7% is measured on GSK's 120,000 Japanese patients. On Polaris it is 3.0%. A pace must go with the count it came from. GSK's counts and pace together give 5.79. My pair gives 5.03.
- A post-win price of 1.5 times the pre-win one (5). The deals differ in what the drugs could sell, not only in stage, so I tie the price to value instead.
- A buyer at 60% of value (3). The two liver deals sit at 70% and 95%. At 60% the value is 4.38 and the price would not be a Watch on price alone.
- Halving partner income (9). I built it up instead. It came out about four tenths lower: 34 in base to 2036, against 55 before.

**Not confirmed.**

- The lines on Arbutus, Altimmune, Assembly and the Vir and Norgine deal rest on search results. I did not open those pages.
- How each partner contract splits its payments, Servier's share, and any price for a hepatitis B cure in Korea or Taiwan. I found no Hibsago filing in either.
- The sales forecasts used for Bluejay and 89bio are broker figures quoted in the press. The trial costs left are my guess.
- The two rates behind the first-data table (80% of drugs that work look good early, and 30% of those that fail) are my judgment.

**Strongest argument against my verdict, which I accept as unresolved.** Watch on price holds by 7 cents, and inputs 1% to 5% worse end it. That leaves the event. The first data may be markers and early pill stops that settle little, and two in three outcomes still end under $2. Most of the value now sits in a bull case where the drug sells as much as GSK hopes for from Hibsago. When price, patients and trial result are drawn apart, the top of the range is $3.97, and the shares would have to fall by almost half to reach it.
