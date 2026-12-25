# Skeptic review of 464A and what changed

A fresh reader with no stake in the model attacked it. Full text: `data/skeptic_raw.md`. The reader traced cash, loans, sales, the contract and its yearly split to the sources, and they match. They then raised twelve points. I checked each at source. The verdict stays Avoid. The value is a little lower and rests on better reasons.

| Per share, ¥ (price 1,350) | Before | After |
|---|---|---|
| Bear / base / bull value | 278 / 442 / 2,059 | 246 / 520 / 1,562 |
| The same, if the contract is renewed | 326 / 442 / 2,059 | 246 / 520 / 1,562 |
| The same, if it is lost | 278 / 341 / 432 | 246 / 328 / 254 |
| Weighted value | 708 | 646 |
| Weighted value, with my 4% odds of the big idea | 816 | 757 |
| Start buying | 723 to 963 | 671 to 894 |
| Buy more | 556 to 723 | 516 to 671 |
| Weighted return a year, 5 years / 10 years | -1% / 5% | -2% / 2% |

A renewal that is certain gives 818 weighted, or 921 with the big idea (before: 939 and 1,038). The top of the start range would then be 1,117, a Watch. In bear, a small renewal is worth 191 if taken. That is less than letting the fleet run off, so I assume the board turns it down.

Every input was written down with its evidence in `data/spot_check.md` before the first run. One was changed after it, and I say so below.

| # | Objection | Verdict | What I did | Before to after |
|---|---|---|---|---|
| 1 | The US$950 image covers a smaller area | Half right | Right: 25 sq km against 49. For the same area Umbra lists US$1,900, about ¥308,000. But the reader compared that list price with QPS's net price. The buyer pays QPS ¥400,000, so QPS is still about 30% dearer. Two price histories show no collapse: Umbra up 27% since 2023, Airbus down 12% over some years | Net price in FY32, ¥000: 150 / 215 / 275 to 190 / 250 / 300 |
| 2 | Peers are compared on different years | Right, my error | New PeerYear tab, all on calendar 2027 sales. The middle peer sells for 5.8 times, QPS for 5.2 on my sales. The memo now says peers make QPS look cheap | Price at the middle peer: 1,250 to between 1,470 and 1,650 |
| 3 | Satellite life is generous | Right | Life from Synspective's write-offs, sudden failures from both fleets, each counted once. QPS's last 12 are clean for 14 satellite-years, but that would happen half the time even at 5% a year | Life 4.5 / 5 / 6 years to 4 / 4.5 / 5. Early loss 8% / 5% / 3% to 10% / 7% / 5% |
| 4 | Bull overhead is fitted to a margin; radar deals are missing | Right | Overhead grows one for one with sales after FY32. Ten businesses in the price list, winners and losers. The reader's 35 times for Capella uses 2023 sales. On its latest rate it is 9.4 times, or 7.1 as announced | Bull margin in FY37 37%, but 29% after that. The memo tells the story of the first draft |
| 5 | Images outside defence are too high | Right | Start at ¥0.3B. Pace from Capella (about ¥7.3B a year, five years after its first images) and Synspective. Possible buyers named | Base FY32 ¥5.5B to ¥3.3B, FY37 ¥9.6B to ¥6.6B. Bull FY32 ¥11.5B to ¥7.7B |
| 6 | The base exit falls in a trough year | Right | The 2032 price is now the settled years after it, brought back at the 8% a buyer wants | Base exit 1.25 to 2.1 times sales |
| 7 | The ten-year price contradicts the cash flows | Right, my error | The 2037 price is the same later cash flows, valued at 8% instead of 10% | Base 15 to 8 times profit. Base ten-year return 4% to -1% |
| 8 | Renewal odds leave out 2010; no early stop | Right | 2010 added: one loss in five, plus ten points. Early stop at 1% a year | Odds of a loss 35% to 30% |
| 9 | The dated-event clause is not explained | Right | The memo says why. No renewal date exists. The new defence plan came out on 18 December, before the review, and neither of us had it. It sets about ¥0.9 trillion for image satellites to March 2032 and names no supplier | Renewed fee 0.75 / 0.90 / 1.35 to 0.75 / 1.00 / 1.50 of the last rate |
| 10 | The fee is not tied to the fleet | Right | Full fee needs 19.2 satellites: 80% of the 24 planned. Below that it falls in step. The base buys fewer later satellites | If all 24 are needed: 568 with the big idea. If 15 are enough: 901 |
| 11 | What-if rows leave out costs | Right, my error | The rows for a larger renewal and for ¥3B more sales now carry satellites and overhead | ¥3B more sales: top of range 1,009, no longer a Watch |
| 12 | Only the base gap between the two methods is shown | Right | Both are shown. The whole gap is the buyer's 8% against my 10% | Bull 1,592 and 2,527 to 1,376 and 1,867 |

**Also changed.** `catalysts.md`, `technicals_note.md` and `scorecard.json` follow the new numbers. The big idea is unchanged. Its Japanese part now rests on the new plan. It is worth 3,402 today against 1,562 for the bull.

**What moved the value most.** Each old choice is put back alone into the final model. The weighted value with the big idea is 757.

- Old image volumes: 1,011, top of range 1,209, a **Watch**. So the lower volumes took off 254.
- Old size of the renewal: 617. The new plan added 140.
- Old exits and final margins: 651. The new ones added 105.
- Old image prices: 660. The new ones added 97.
- Old satellite life: 821. The new one took off 64.
- Old overhead 730, old odds 743, old launches and no fleet test 748, no early stop 773.

**What I changed after seeing a first result.** One thing, and it raised the value. I had written that the fee is multiplied by the chance that the contract still runs. In the run this cut the fee for good, while the model still bought every satellite and never sold the fleet. The odds are the same, 1% a year. They now give a 4.5% chance that the fleet is sold at half its book value. Effect: 231 / 437 / 1,456 to 246 / 520 / 1,562, weighted with the big idea 692 to 757, top of the start range 818 to 894. Avoid both ways. A reader who wants only what was fixed beforehand should use 692 and 818. The share price path was also set to follow each case, as planned (694 to 692). Two formula faults stopped the first build before it showed any value.

**What I rejected.** The flat ¥300,000 in the base case (1), because it mixes list and net prices; it would give a top of 947, still Avoid. Capella at about 35 times sales (4). The 28 / 50 / 22 odds (8): the 2010 case lowers the odds of a loss, but gives no reason for a likelier bull.

**Not confirmed.** The two Airbus price lists: I saw them only in search extracts, and the later one has no date. The number of satellites the contract needs is secret. QPS does not publish its image volumes. Capella's yearly sales are my sum from under six months. The final defence budget for April 2027 on was not out in my searches.

**Strongest argument against my verdict, which I accept as unresolved:** the lower image volumes alone decide between Avoid and Watch. They rest on one rival's half-year and on one other's words, because QPS publishes nothing. The new plan also puts three times the present money into image satellites. If a renewal were certain and QPS kept about a quarter of that growth in base, a fee half again as large, today's price would be inside my start range.
