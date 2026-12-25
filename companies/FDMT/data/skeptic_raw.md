# FDMT: skeptical review, 25 December 2026

Draft tested: Watch at $9.48, value $7.18, start $6.14 to $8.19, buy more $4.68 to $6.14, strict $2.17.
I reran `independent_check.py` and `strict_check.py` as imports, without writing to the folder. The headline, both ranges and the strict figure reproduce. Every what-if below is mine unless marked "draft".

**View: yes, I would sign Watch, if objections 1 to 4 are fixed.** My ranges: value about $6.80, start about $5.80 to $7.75, buy more about $4.40 to $5.80. The price is then about 22% above the start range. Errors run both ways and nearly cancel. The word is right, but it rests on little.

## Objections, most serious first

1. **ERROR of method, strict value too low.** `strict_check.py` gives every input the 63.9/26.8/9.3 odds. Those odds were built so that *approved* worlds match the launch list (51% small, 34% middle, 15% large). Two things break when the inputs are drawn apart.
   - The trial result no longer re-weights the sales inputs, so an approved drug still gets bear patients 64% of the time, not 51%.
   - Patients and price are drawn apart, though the list measured their product. Approved worlds come out 64% / 33% / **3%** against the list's 51% / 34% / 15%. Mean 2036 income falls to $476M, against $873M in the headline.
   - Sales inputs at the list's own odds: **$3.51**, top of range $3.87.
   - Patients, price, diabetic eyes and partners tied as one sales draw at list odds, trial, buyers and lung apart: **$5.77**, start about $4.95 to $6.58. Buyers and lung tied to sales too: $7.06.
   - So the headline is nearer the truth. The memo's "somewhere between" is too vague, and "do not buy here" leans on an artefact.
   - Fix: use the list odds for sales inputs in strict.json, show $5.77 beside it, and explain the gap. The same project rule (one set of odds for every input) was followed, so this is a weakness of the rule for a company whose odds come from a sales record.

2. **ERROR, value too high by about $0.36 to $0.47.** "Lyfgenia with Zynteglo, 436" is one company's total, not a drug. The source gives $327M for nine months for Genetix as a whole, with no split. Genetix also sells a third drug, Skysona. The list's rule is one line per launch. One small line instead gives $6.81. Two small lines give $6.71, top of range $7.65. A single drug above $390M would need about nine tenths of the total. The source is a news reprint, not the company's own page.

3. **ERROR, risk overstated.** The memo says "An eye registry holds far fewer. At 70,000 my value is $2.56." The paper (PMC10767511) does not count new patients. Its 226,767 are those left after filters, including two years of follow-up. Before the filters it had 1,108,707 patients with a first injection over five years, for all eye diseases. So 70,000 is not "the registry count". Remove it or call it a stress test. The headline does not change. Its companion figure, 38.8% of eyes stopping, is right.

4. **ERROR in the memo, big idea.** The reason for dropping it is out of date. The memo compares $61.70 with a bull of $63.70 after two wins. The bull after two wins is now **$56.82** (Parts B17). The idea also carries a 45% margin and 125M shares, while the bull earns 63% on 99M shares. On bull-like terms (62%, 105M shares) it is worth about $101.
   - Leaving it out is still right: no gene therapy has passed $1.35B, and its odds must come out of the bull's.
   - Done that way, 3% adds only about $0.38 (top $8.71, still Watch), not $1.57. At bull-like terms and 2%, it adds about $1.05 (top $9.37, still Watch).
   - The first draft's way (3% taken from all cases) would give $8.81 and a top of $9.96, which flips the word to Start buying. The memo must show this.

5. **JUDGMENT, the word is thin on both sides.** Price or patients 12% higher puts the top of the range at $9.48: Start buying. Patients 6% lower puts the price more than 25% above the range. Watch then rests only on the dated event, which does qualify, because the range after a win ($9.77 to $13.03) reaches the price. The flip table shows only large changes. Add these two.

6. **JUDGMENT, value after two wins may be too low.** The model puts the business at $1.1B after two wins. The Deals tab has Kodiak $7.4B, Belite $4.6B, Viridian $3.9B, Ocular $0.8B, and the Iveric purchase $5.9B. In the bear, 64% of the weight, two wins leave a business worth less than nothing. But the table leaves out a real loser: **Outlook, approved in July 2026, has a market value of $93M.** With it in, the spread is $0.1B to $7.4B, and the market pays on hope that my sales list does not support. I would not raise the value. I would add Outlook and say plainly that a win could send the shares far above $11.61.

7. **JUDGMENT, bull financing too kind, up to $1.00.** In the bull the company sells $350M at **$56.90** the day after the first win, six times today's price and above the highest analyst target ($37). No buyer knows that day which case is true. At $30 the value falls $0.28, at $20 $0.55, at the draft's own average of $11.61 $1.01 (hand sums, bull only). The bear would gain a little by selling at the same price. The project rule of one price path per case allows the draft's method, so show it as a test.

8. **JUDGMENT, value after a miss slightly low, about $0.05 to $0.11.** After a first miss the model spends the same in the second half of 2027 as after a win. A board would pause the diabetic and lung trials. Saving $20M to $45M lifts the miss value from $0.99 to between $1.13 and $1.30. Net cash at mid-June 2027 would be about $2.50 a share, so $1.04 is about 40% of cash. EyePoint trades at a quarter of its cash. The range is fair.

9. **PRESENTATION, evidence left out.** At the investor day (a source already cited), management said early research shows about 20% of newly diagnosed patients "may be considered for a therapy like 4D-150". The draft gives gene therapy as a class 6.6%, 13.6% and 24.5% of new patients. So the bull already goes past management's own figure, and the base is not harsh. This is the best check there is on the input the value hangs on.

10. **PRESENTATION, bear shares.** The Bear sheet runs to 904M shares in 2031 and 993M in 2036, and the Summary tab prints 993M. Those shares are never sold: the case is sold or closed. The value does not use them ($0). The weighted 521M in Parts F51 is meaningless. Show the count at the sale or closure, about 80M.

11. **PRESENTATION, small.** The list's rule says "best year so far", but Eylea is entered at 2016 ($3,323M) while the same tab shows $5,968M for the family in 2024. Same bin, no effect. 4D-150 also carries a second active part, against VEGF-C, which the memo leaves out: neither proven to help nor counted.

## What I tested and accept

- **Failure is not counted twice.** Dividing the list shares by each case's chance of approval gives 63.9/26.8/9.3 and returns 51/34/15 among approved worlds. The bear at 64% is a result of the sum, not an extra penalty.
- **Which launch record.** Neither alone. The retina list answers "will doctors inject it", the gene list "will anyone pay once, up front". Retina alone ($12.27) leans on Vabysmo and Eylea HD, from companies that already led, and on Pavblu, a copy.

| Other fair lists | Value | Top |
|---|---|---|
| Add Cimerli and Byooviz, copies of Lucentis (assumed small: I found no yearly figure) | $6.10 | $6.95 |
| Take out Pavblu and Eylea HD, split Genetix | $5.68 | $6.47 |
| Take out gene therapies for ultra-rare diseases | $8.02 | $9.15 |
| Both clean-ups, Genetix left as one | $6.88 | $7.85 |

   These centre on about $6.90, so equal say is a fair answer.
- **The $390M line.** The cases are in 2036 dollars. At 2% inflation the line is about $320M today, so Casgevy ($99.2M last quarter, up 30% on the quarter) is safely in the middle. Only Genetix is wrong.
- **Trial odds, 61% and 47%.** Ten programmes: six passed at once. Results: 12 of 18 passed (67%), counting Eylea HD's two doses as two. A centre of -1.9 is fair, and each step counts once. EyePoint LUCIA confirmed: 3.7 letters behind, margin 4.5.
- **Net price.** $40,000 to $75,000 is cautious but fair against 6.9 years to pay back. Management again said "south of $100,000". At $45,000, $70,000 and $90,000 the value is $9.01 and the word flips to Start buying. Price deserves its own line in the box at the top.
- **Both eyes.** 1.05 to 1.20 eyes a person fits the registry (254,655 eyes in 226,767 patients, 1.12).
- **Consensus.** A 2027 loss of $4.33 means about $90M more cost than the model. That would leave cash near zero at the end of 2027 and contradict management's "second half of 2028". The draft is the more consistent. If consensus is right, the value is $6.57. For 2030, $130M is after the odds. If approved it is $216M.
- **Accounts.** Cash, securities, loan, liabilities and net loss match the regulator's data. Pre-funded warrants of 16,004,945 confirmed in the S-3, and the $300M includes $207.5M carried over. I could not read the share count there: the page was cut.
- **event.json.** Date, odds (61%) and both ranges follow the rule. **strict.json** follows the shared rule as written, see objection 1.
- **Changes since the first run.** Big idea out: right answer, stale reason (4). List odds, -$1.86: earned, plus the Genetix fix. Bull costs, -$0.75: earned, 32% of sales is close to Catalyst's 35%. Bear sells no shares: right. Gap moved back 0.1 letter, +$0.18: made after the result was seen, but it restores a target set before. I would undo none.
- **Growth test.** Passes on approved sales (base 20% a year from 2031 to 2036), but only if approved, and no sales are contracted. **Frontier fit:** yes, with one drug and no second shot.
- **Rivals.** I found no Regenxbio result as of 25 December. The news feed shows none in December.

## Not checked

Sales figures for most of the 23 launches, the Ocular and Belite values, and the Otsuka terms. I relied on the dossier for these.

**Would I sign it: yes, at Watch, if 1 to 4 are fixed. Start $5.80 to $7.75, buy more $4.40 to $5.80.** My strongest argument against: the value hangs on how many patients choose a gene therapy that has no precedent, and a 12% change in that guess turns the word.

Sources opened: PMC10767511; genengnews top-10 list; EyePoint LUCIA call; FDMT investor day and Piper Sandler call; Vertex Q3 2026 release (sec.gov); FDMT S-3 (sec.gov); Webull reprint on Genetix; FMP quotes and news.
