# Sceptic review of BIOA and what changed

**Latest: 26 December 2026.** The buyer now pays what the company is worth to it. Value $4.18 to $3.06. The last section says why. The tables below show the round before it.

A fresh reader with no stake in the model attacked it. Full text: `data/skeptic_raw.md`. I checked each point at source, wrote the new inputs down with their evidence (`data/spot_check.md`, "After the review"), changed them together and ran the model once. That run gave 4.39. Then I changed one more input, the launch record (row 13), and it fell to 4.18. The signal stays Watch.

| Per share, US$ | First run | Before the review | After | The reviewer |
|---|---|---|---|---|
| Bear | | 0.69 at 40% | 0.66 at 40% | 0.85 at 39% |
| Base | | 2.84 at 18% | 2.79 at 18% | 2.81 at 19% |
| Bull | | 7.79 at 43% | 8.00 at 43% | 8.17 at 42% |
| Weighted value | 4.12 | 4.11 | 4.18 | 4.33 |
| Start buying | top 4.14 | 3.16 to 4.22 | 3.27 to 4.36 | 3.33 to 4.44 |
| Buy more | | 3.00 to 3.16 | 3.02 to 3.27 | 3.17 to 3.33 |
| Watch by price ends at | 5.18 | 5.27 | 5.45 | 5.55 |
| Return a year, 5 / 10 years | | 3% / 5% | 5% / 6% | |
| Range after an eye win | | 6.69 to 8.93 | 7.12 to 9.49 | 7.62 to 10.16 |
| Range after an eye failure | | 1.70 to 2.26 | 1.84 to 2.45 | 1.77 to 2.36 |

| # | Objection | Verdict | What I did | Effect on the value |
|---|---|---|---|---|
| 1 | A win with no buyer is valued as a closure | Right | Half the time a partner: $130M and an 11% royalty. Otherwise a share sale, with its cost. The buyer is not in this number | Up 0.30 |
| 1 | $600M after a win counts the buyer twice | Right | Left out. Checked against nine companies instead: middle $417M all in. Mine is $460M | None |
| 2 | The buyer pays more than the drug is worth | Partly right | New rule: 19 deals (middle $1.8B) and the worth to a large buyer ($512M), joined on a ratio scale. Eye $950M, second use $900M, from 1,000 and 750. The low end is in the memo: 3.20, too dear | Under 0.01 |
| 3 | Buyers do not pay on the day | Right | Eight months later. Ten deals took seven on average | Down 0.19 |
| 4 | $100M a year after a failure is too much | Rejected | Eight companies: the middle one spent as much the next year. BioAge went from $52M in 2024 to $82M in 2025; the reviewer saw nine months. $80M would add 0.13 | None |
| 5 | The change that set the price word is not in the memo | Right | One sentence in the memo. It no longer sets the word: without it the top is still 4.36 | None |
| 6 | The company's claim on the retina is missing | Right | In the memo, with "no data shown". I looked for figures and found none | None |
| 7 | Eye odds of 22% | Agreed | Unchanged | None |
| 8 | 29% against 15% | Right | The memo now says biotech rose 2.1 times, so the record says fair, not cheap | None |
| 9 | Talaris was bought, not stopped | Right | Five of 34 bought, 4 of 15 stopped early. The board's odds stay at 25%, between 27% and 21% | None |
| 10 | Novartis money counted twice | Right, my error | Only $1.9M of new cash, not $6.5M | Down 0.04 |
| 11 | ARTEMIS is missing from the event | Right | Named in the note of `event.json`, and in the memo | None |
| 12 | Dead inputs | Right | That part of the memo is cut. With a partner's royalty in, the eye price now moves the value a little: 0.03 at $5,000 | None |
| 13 | Uplizna is not an eye launch | Right, and it matters | Out. Large launches are now 1 in 7, not 2 in 8, and the rule for the buyer's price then gives 950 and 900, not 1,050 and 950 | Down 0.21 |

Each effect is that change alone, taken out of the final model. They do not add up exactly.

**The change that raised the value most** is the partner route. With the old closure the value would be 3.88 and the top of the range 4.01, so the price test would say too dear. This change now sets the price word.

**The weakest number was the buyer's price** (replaced on 26 December, see below)**.** The worth sum already flatters the pill: published odds, cheap money, sales abroad. Even so the price is 86% above it. It rests on what buyers have paid, and the list surely misses small private sales. Under about $860M the price test says too dear.

**Sources corrected in `data/research.md`.** The "90% power, 4 letters" claim comes from the Jefferies call, not the 8-K. Two deals of 10 December 2026 are added.

## 26 December 2026: the buyer after a win

An audit of all the drug models found that my buyer paid $950M while my own sum of the worth to a buyer was $512M. That was right, and my error: I had put a premium on top with no fact behind it. I settled two inputs first (`data/spot_check.md`, last section), then ran once and kept the result.

- **Price: $512M after an eye win, $462M after a second-use win.** No sourced fact supports more. BioAge has no bid. Ventyx was bought before ZEUS failed, Halia's pill had helped patients, and the six eye deals have a middle of $375M.
- **Odds: 22%, from 30%.** 31 of 141 companies were bought within two years of a first approval. My own eye list gives 2 of 10.

| Per share, US$ | Before | After |
|---|---|---|
| Bear / base / bull | 0.66 / 2.79 / 8.00 | 0.66 / 2.79 / 5.42 |
| Weighted value | 4.18 | 3.06 |
| Start buying | 3.27 to 4.36 | 2.40 to 3.20 |
| Buy more | 3.02 to 3.27 | 2.21 to 2.40 |
| Watch by price ends at | 5.45 | 4.00 |
| Range after an eye win | 7.12 to 9.49 | 5.24 to 6.98 |
| Range after an eye failure | 1.84 to 2.45 | 1.52 to 2.03 |
| Word on price alone | Watch | Too dear |
| Word | Watch | Watch, on the eye trial only |

The price does most of it. With 22% and the old price the value would be 3.76. With 30% and the new price it would be 3.22.

**What speaks against the new number.** Nine listed companies were worth a middle of $417M a week after a good mid-stage eye result. My tree gives BioAge about $322M that day. At $417M my value would be 4.25. That is still under the price.
