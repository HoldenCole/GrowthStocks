# QNT: skeptic review (cold read, 24 December 2026)

**Bottom line.** AVOID at $62.59 is right and is not close. The start-buying range of $15 to $20 is too high. I get a fair value of about $12 to $16, centre near $14, against $17.73. The base and bear cases are fair. The excess sits in the big idea, which is valued by a kinder method than the other cases, and in bull odds that count the same event twice.

**My view before reading the reasons.** Four outcomes for 2036 at a 13% rate: failure 30% at $5, niche 35% at $8, solid supplier 25% at $25, big winner 10% at $88. That gave $19 to $20. I now think that was too high: I had not counted the $2.8B of share sales the base case needs. I moved towards the author on the base case and away from the author on the big idea.

"Fair value" below means the published $17.73, which includes the big idea. Effects are one at a time and overlap. "Rerun" means a full model run in my scratch folder. The rest is arithmetic on workbook cells.

## The points I was asked to test

| Point | Verdict | Test in both directions (fair value) |
|---|---|---|
| Base 2031 exit at 18x sales against 7x on cash flows | **Slightly kind, mostly right** | 7x base and 12x bull: $14.95. 14x base only: $17.39. 27x and 36x: $20.41. At 18x a 2031 buyer earns 7% a year to 2036 (B28, B30). Infleqtion's review settled on a multiple that leaves about 5%, so the two match |
| Half of fair value from 6% odds | **Too kind, mainly the value and not the odds** | 3% odds: $13.60. 10%: $23.24. Valued like the other cases, at 6%: $14.23 (objection 1) |
| Bull 15% plus 6% | **Too kind** | Bull 9%, base 46%: $15.68. Bull 20%, bear 40%: $19.61 (objection 2) |
| 2032 arrival in the base | **Right as a middle guess** | 2030: base $12.15. 2034: base $4.46. With odds of 25/50/25 for 2030, 2032 and 2034 the base is worth about $7, so the point estimate is not too kind. See objection 5 |
| Backlog $149.4M, bookings $89.6M, $104M | **Right, and it does not matter** | 74.2 + 84.0 - 9.05 = 149.2. The $104M is the call's 98 plus 5.6 for the first half. The unexplained $14M at a 50% margin is about $0.03 a share |
| Bull and big idea overlap | **Yes** | Objection 2 |
| Year-ten multiples cut to 6x and 7.5x | **Right** | They change only the ten-year returns. The model's own 2036 cash flows support about 4x, so 6x is not harsh |

## Against Infleqtion

| Item | QNT | INFQ | Justified? |
|---|---|---|---|
| Discount rate | 12% | 12% | Yes |
| Odds of a very large market by 2036 | 1 in 4 for $71B | 1 in 4 for $57B | **No.** The larger market must be less likely |
| Big-idea odds taken out of the bull | No | Yes, 20% cut to 18% | **No** |
| Big-idea share count above the bull | +6% (322M to 340M) | about +25% | Partly. QNT would sell shares at far higher prices. At +25%: $16.37 |
| Useful machines by about 2032 | 58% | "one in four" that they "sell in real numbers by the early 2030s" | **Not explained** |
| Year-5 multiple | 18x base, 24x bull | 5x and 10x for its computer arm | Mostly. QNT leads on error rates and grows 63% the next year. The memo should say so |
| Growth record used as a check | No | Yes: 2% of small companies beat 45% a year | **No** |
| Chance of a sale in the base | None | 25% | Partly (objection 7) |
| Board cuts research in the base | No | Yes, after 2028 | Partly (objection 7) |

## Objections, most serious first

**1. JUDGMENT: the big idea is valued by a kinder method than every other case.**
- Bear, base and bull are each half cash value (or a sale) and half year-five exit. The big idea is 100% a 2036 multiple: 25x profit, or 8.75x sales, with no charge for the losses on the way (Frontier B7, B8).
- I ran the same outcome through the author's own LongCurve on bull costs: arrival 2030, 25% share, a market reaching about $71B in 2036. It is worth **$85 on cash flows and $89 on the usual half-and-half blend, not $147** (rerun). Letting margins reach 35% gives $97.
- The 35% margin is also above anything the model produces. The bull tops out at 27% on $24B of sales (LongCurve row 50).
- Size: fair value falls from $17.73 to **$14.23** (about $14.70 at the higher margin).
- Fix: add this run to the ArrivalGrid tab and use $89 to $97. If the house method must stay, print both and say so. This is a shared method, so other companies with a large big-idea share need the same check.

**2. JUDGMENT: bull odds and big-idea odds count the same event twice.**
- The bull needs a $57B market in 2036. The big idea needs $71B. Together they carry 20% (0.06 + 0.94 x 0.15).
- The author gives only one chance in four to the $71B market. Unless a $57B market is much more likely than that, Quantinuum wins 14% or more of it in about 70% to 80% of those worlds, against eight or more funded rivals. The big idea itself gives it one in four to lead.
- Infleqtion's review removed this overlap. Here the memo calls the sum "generous" and leaves it.
- Size: bull 9%, base 46% gives a weighted value of $7.29 and fair value of **$15.68**. With objection 1 as well, about **$12.20**.
- Fix: bull at 9% to 10%.
- The other way: there is no case between $1.7B and $8.1B of 2036 sales. If the six points went to a middle outcome worth about $20, the cut would be $1.20 and not $2.05.

**3. JUDGMENT: the memo leaves out the growth record that the Infleqtion memo relies on.**
- The base needs 50% a year for ten years from $29M, or 42% a year after 2027, when signed work lifts sales. The bull needs 76% and the big idea 90%.
- The Base Rate Book, already cited in INFQ, says about 2% of small companies beat 45% a year after inflation. QNT gives 58% to outcomes of 50% or better. The memo says only "I have no sourced example".
- Size: ten points from base to bear takes off about $0.33, because the base is worth little. It matters more for the bull.
- Fix: print the growth needed in each case and the 2% record.

**4. ERROR (omission): a sale of the company triggers a large tax payment, and the bear case is a sale.**
- The [December prospectus](https://www.sec.gov/Archives/edgar/data/2110105/000162828026078680/quantinuum-424b3.htm) says a change of control brings an immediate cash payment, as if all future tax benefits were used. It says termination payments "could amount to billions of dollars" and could delay or prevent a merger.
- The memo says "I count neither the savings nor the payments". That works for a going concern. It does not work for the bear, which sells the company in 2029 for about $1.4B including cash.
- Size: small at bear prices, because the payment falls with the share price. I estimate $0.15B to $0.25B, or about $0.10 of fair value (my inference from $3.0B at $54). At high prices it is a real barrier to a bid.
- Fix: deduct an estimate in `windup`, and add the clause to the memo's risks and to `research.md`.

**5. JUDGMENT: the evidence on dates is incomplete.**
- The BCG page the memo uses for market size also dates the stages: "broad quantum advantage, 2030-2040" and "full-scale fault tolerance, after 2040". Neither the memo nor `research.md` mentions this.
- It cuts both ways: useful work could be paid for from 2030, but full error correction comes much later than the 2029 to 2032 used here.
- The SoftBank paper puts accurate chemistry at Lumos, the machine after Apollo, which is due "by 2033". So 2032 buyers would mostly be governments and early testers.
- Size: a bull arriving in 2031 is worth $32, not $42 (rerun), or $1.40 of fair value. A base arriving in 2033 is worth $4.69, or $0.34.
- Fix: quote BCG's dates and say who pays in 2032.

**6. JUDGMENT: "one in four" is used for two different markets.** QNT applies it to $71B, INFQ to $57B. McKinsey's own range ends at $71B and is for 2035. The [article cited](https://postquantum.com/industry-news/mckinsey-quantum-monitor-2026/) does not define what the $43B to $71B counts.
- Size: one in five for $71B gives 5% odds, or $16.36.
- Fix: one shared line of market odds for both companies.

**7. JUDGMENT, too harsh: nobody reacts and nobody buys in the base case.**
- Base research stays at $335M a year while the company sells $2.8B of stock. Infleqtion's base cuts research after 2028 and has a 25% chance of a sale. Honeywell has said it wants cash for its stake, so a sale is at least as likely here.
- Size: research 20% lower takes the base from $5.60 to $6.91, or +$0.49. A 25% chance of a sale at the end of 2028 for $3B to $5B plus cash adds $0.50 to $1.00 before the tax payment in objection 4, which would take back part of it.
- Fix: state both as a sensitivity. I would not add the sale mechanically, because of the tax clause.

**8. ERROR: the machine prices are credited to the wrong person and called prices.**
- The memo says "The chief executive puts Helios in the high tens of millions ... and Apollo well north of hundreds of millions". The [10 December transcript](https://stockanalysis.com/stocks/qnt/transcripts/834990-investor-update/) gives both lines to Nitesh Sharan, the finance chief. He was describing the "value of a system", not a price. The `pre_p` note in `model.py` has the same slip.
- Size: none, because the model already uses lower prices ($45M and $200M).
- Fix: "The finance chief says a Helios holds ... of system value".

**9. PRESENTATION: the bear is sold in 2029 yet trades in 2030 and 2036.**
- The table shows a five-year price of $1.21 and a ten-year return of -38%. The failure story has the stock trading in 2030 with $392M of cash. The scenario table says the board sells the company. A sale pays about $4.85 a share in 2029.
- Fix: say the bear is half "sold in 2029" and half "carries on", and show "n/a" for ten years, as INFQ does.

**10. PRESENTATION: the $0.60 double count is overstated.** Removing the 5.8M unvested units lifts fair value by about 2%, or $0.40. Removing their cost affects only the cash flow half, about $0.20. Fix: say "about $0.20 to $0.40".

**11. PRESENTATION: only Honeywell's shares are named as a possible sale.** `research.md` has Cambridge Quantum Holdings at 82.9M shares, about 31%, and says lock-ups ended on 2 December. The memo does not mention it. Fix: add one line.

**12. PRESENTATION: say what odds would change the verdict.** Watch needs about 25% odds of the big idea on the author's numbers. Start buying needs about 33%. That tells a reader more than "39%" alone.

## Checked and found right

- **Shares.** 43,313,266 Class A and 222,338,654 Class B on 30 September ([10-Q](https://www.sec.gov/Archives/edgar/data/2110105/000162828026072454/qnt-20260930.htm)). Total units of 263,282,392 equal Class B plus the 40,943,738 units the listed company holds. So Class A already includes the Commerce Department's 2,369,528, and I found no other exchangeable units.
- **Awards.** 5,584,728 and 189,452 stock units, 122,791 options and 939,755 restricted shares ([R36](https://www.sec.gov/Archives/edgar/data/2110105/000162828026077513/R36.htm)). Restricted shares are inside Class A: shares issued exceed shares outstanding by only 72,863.
- **Cash.** $1,936.114M, no borrowings, licence $59.952M. The tax on staff shares is not counted twice, because new shares are issued net of it (Bull row 224).
- **Commerce money.** Nothing drawn yet: $56M available, $44M on milestones. The model counts it correctly.
- **Backlog.** $149.4M and 46.9 / 82.6 / 94.1 / 99.2% match the filing. The base uses $148.5M of it, so it allows for no cancellations.
- **Market.** Quantum Insider's $1.79B, $5.41B and $15.2B, and BCG's $1B to $2B and $90B to $170B, match the pages.
- **Workbook.** The bull rerun reproduces $42.06, $27.99 and $56.13. The buying ranges follow the project rule. The Word file matches the memo source.

**Not verified.** The 2 December lock-up date: I could not reach that text in either prospectus. The $3.0B tax estimate at $54 is second hand.

**What flips the verdict?** No single input. It takes big-idea odds of 25% or more, or a bull that is the likely case.

**Strongest argument against Avoid.** Quantinuum has the best published error rates, $1.9B of cash and a kept record of promises. IBM alone talks of $30B a year from quantum. If Sol works in 2027, the odds I call one in four could double within a year, and the stock will not wait for revenue. That is a reason to watch Sol closely and not to short the stock.

**Would I sign it: yes if** the big idea is valued the same way as the other cases or both values are shown (1), the overlap in odds is removed as it was for Infleqtion (2), the change-of-control payment is disclosed and taken off the bear sale (4), and the misattributed quote is fixed (8). The verdict stays Avoid. With fixes 1 and 2 alone, fair value lands at $12.20 to $12.70 and the start-buying range at about $10.50 to $14.60.
