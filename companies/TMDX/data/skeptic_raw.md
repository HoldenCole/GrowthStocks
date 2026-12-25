# TransMedics (TMDX): skeptical review of the first draft, 25 December 2026

Draft under review: Watch at $98.80. Weighted $73.60, start $65.93 to $88.93, buy more $49.45 to $65.93. Cases $8.63 / $71.75 / $167.52 at 35 / 40 / 25.

**Would I sign it: yes, as Watch, if objections 1 to 4 are fixed.** My odds are 32 / 40 / 28. With them and two small fixes (6 and 7) the weighted value is about $80, start buying $72 to $96, buy more $54 to $72. The price is about 3% above that top. I would not sign Start buying: 29 / 41 / 30 does not survive a recount with the losers in. I would not sign the event as drafted.

How I tested: I reran the draft's own formulas (copy of `sensitivity.py`, nothing in the folder changed). It reproduced the published cases to the cent. Values below are weighted value per share, one change at a time, unless marked. J = my judgment.

## Objections, most serious first

**1. ERROR (event; the win is too high, the loss too kind, the chance too low). The 29% chance contradicts the draft's own source.**
- At Stifel the chief executive was asked how the trials fit into 20% to 25% growth. The answer: "we are not issuing guidance in this meeting, but our expectation is the 20%-25% range that we talked about, that is at least for the first guidance we will issue in 2027, it is going to be inclusive of everything." (transcript 788425, secondary, read today). The dossier says the same in section C.
- A middle of $924M is the bottom of that range. The draft gives it 29%. Its chances per case (10 / 25 / 60%) treat a trailed guide as a surprise.
- The hurdle is also a little off. "The first guide was 3.6% under" compares $742M with $770M, which includes about $14M from the German firm bought in July. Without it the gap is about 1.9%.
- With 35 / 60 / 95% per case (J) the chance is 60%. Under the draft's own case odds: good guide $97 (start $87 to $117), other $39 (start $35 to $47). They tie back to $73.60. Draft: $114 and $57.
- In the draft a good guide lifts the bottom of the range to $102.30, above today's price. The signal would jump from Watch to Buy more on one press release. The memo does not say so.
- Does one guide deserve a big move? One year of *actual* growth does. In my recount below (oil, shipping, utilities and finance out), companies that grew 20% or more the next year ended in the bull band 77% of the time, against 23% for the rest. A guide that was announced in advance is weaker evidence.
- Fix: chance near 60%, and rebuild `event.json`. Its format and the name of the event follow the rule in MODEL_GUIDE.

**2. JUDGMENT, decides the signal (the draft is $5 too low; its alternative is $4 too high). Case odds.**

I pulled the same SEC sales data again (771 starts, 550 still filing after five years; the draft has 812 and 565). Then I read the filing lists of the 221 that stopped.

| What happened to the 221 that stopped filing | Number |
|---|---|
| Taken over | 176 (23% of all starts) |
| Bankrupt | 26 |
| Still file, tag gap | 4 |
| Not clear | 15 |

| Five-year count, at the draft's own cuts (3.1% and 13.7%) | Bear | Base | Bull |
|---|---|---|---|
| Still filing only (the draft's way) | 28% | 35% | 37% |
| Bankrupt = bear, takeovers by growth up to the sale | 30% | 33% | 37% |
| Same, flat 2 points off | 37% | 32% | 32% |
| Same, each company's own purchases taken off at 3x sales | 40% | 31% | 30% |
| Same, at 4x sales | 36% | 33% | 31% |
| Oil, mining, shipping, utilities, finance out; own purchases off at 3x | 35% | 29% | 36% |

- **The 2-point deduction is earned.** Cash paid for businesses is in the filings. Taking it off company by company gives an average deduction of 1.8 to 2.8 points at 4x and 3x sales. The middle company bought far less (0.3 to 0.4 points), so a flat cut is crude but lands close. It should be called a measurement, not a guess. Limits: cash deals only, and bought sales are held flat.
- **So the rule's "own odds" of 29 / 41 / 30 do not stand.** They leave out 26 bankruptcies and all bought growth. The written rule on corrected data gives about 36 / 38 / 26: $73.90, top $89.40. The draft's number is right for the rule as repaired.
- **But the draft counts the organ limit twice.** Its bull grows 18.1% a year, when the middle company in the bull band grew 21.7%. That is where the limit belongs. Then the bull odds go down again "because organs are limited".
- **And it leaves out the best evidence there is.** 2027 growth is seen at 17.8% (consensus) to 20-25% (company). The middle company on the list grew 13% in the next year. For those that grew 13% to 23%, the count is 23 / 36 / 41 with purchases off. I give this only part weight, because 2027 is a forecast and liver share is already near half.
- Odds I sign: **32 / 40 / 28** (J). $78.40, start $70.20 to $94.70: Watch. At 29 / 41 / 30 it is $82.20 and $99.30.
- The step was written after the run. `spot_check.md` part 6 says so. The memo does not. It must.

**3. ERROR, a missing fact that hurts the thesis (value too high if ignored). What the court let through.**
- The memo says only that the court "let part of the case go on". Open sources say which part: the **"forced-bundling"** claim, that hospitals were pressed to buy the company's service with the machine. Bloomberg Law reports that the judge found the chief executive's repeated denials support a plausible inference of "conscious intent or a high degree of recklessness". Lead counsel for the holders says the same claim survived (an interested party). I could not read the order itself: the open page shows only its first line. I do not know what the court did with the kickback claims.
- Neither the dossier nor the memo contains the word "bundling". This is not an old accusation. It is about flights and surgeons, 39% of Q3 sales, and it is in discovery now.
- If 30% of flight and surgeon sales per case went away from 2028, the draft falls from $73.60 to $62.70. This is a test, not a forecast.
- Fix: report it in the lawsuit bullet, add the row to the flip table, and add a sell trigger on unbundling.

**4. JUDGMENT, wrong way to state the gap with consensus (the memo makes the draft look closer than it is).**

| Sales, $M | 2027 | 2028 | 2029 |
|---|---|---|---|
| My three cases, weighted | 888 | 966 | 1,001 |
| Base | 909 | 1,007 | 1,061 |
| Consensus (lowest broker) | 906 (888) | 1,046 (985) | 1,150 (1,106) |

- The value comes from the weighted view, and that sits at or below the **lowest** of six to nine brokers in every year. "Close, then lower" is true of base only.
- Weighted operating profit is $124M / $125M / $163M against $137M / $197M / $226M.
- Bear has 2027 sales of $790M, less than four times the third quarter ($812M) and 11% under the lowest broker. That is a severe start for a 35% case. At 32 / 40 / 28 the weighted 2027 sales are about $894M.
- The 2028 profit gap of $34M is only partly explained: the lawsuit is $15M. "Close on lower sales" is wrong for a 14% gap in 2029.

**5. ERROR in the story, small in value (+$0.20). The notes in the base case.**
- Base says the notes turn into shares because the price is above $94 in June 2028. That path starts from today's $98.80. The memo also says base is worth $72 today. Grown at 10%, that is about $83 in mid-2028, below $94. Holders would then ask for cash.
- Repaid in cash, base ends 2028 with $110M, not $574M. The engine spreads the payment over four quarters. Paid on the real date, base has about $20M left at the end of June 2028, below its own $75M minimum. It would need a bigger loan or new shares. In the all-cash test the bull case also sells $36M of shares.
- "No case needs to sell new shares" holds only if the notes convert. Say so and show both columns.

**6. JUDGMENT (too low by about $1.40 to $2.70). Chance of a sale, 10%.**
- 23% of the starts above were taken over within five years. Some are partnerships folded into a parent. The draft uses 10% and cites only the 33% of nine small makers.
- The two natural buyers own rivals, so I would use 15%, not 23%. At 20% the draft moves to $76.30.

**7. ERROR (too low by $0.70). The FDA rate is out of date.**
- The Trials tab uses 104 of 136, 76%, "as counted in companies/XVIVO". XVIVO has since corrected it to 111 of 136, 82%, because the 104 was counted by decision day. XVIVO is right. Heart 44% becomes 47%, lung 37% becomes 39%, kidney 35% becomes 38%.

**8. JUDGMENT. US organs and prices: where this model and XVIVO disagree.**

| Item | TMDX | XVIVO | Which is better supported |
|---|---|---|---|
| US hearts, base, 2027 / 2031 / 2036 | 4,520 / 4,722 / 5,048 | 4,720 / 5,109 / 5,641 | TMDX. It starts from donors, which are falling. XVIVO grows 2% a year from a higher start, 12% more hearts by 2036 |
| US livers with living donors, base, 2036 | about 14,700 | 16,110 | TMDX, same reason |
| Price for the new heart use | $69,200 a set, about $120,000 with service | $40,000 for a cold box | Neither is proven. Both cannot win the same hearts at these prices. The memo should name $40,000 as the price to beat |
| Hearts in both bull cases, 2036 | 56% if the trial wins | 27% | With the cold box that already had 27%, that is 110% of hearts. The two bulls exclude each other. Two base cases fit (about 84%) |
| A pumped liver | OrganOx at $40,000, assumed | GBP 6,000 a set plus lease; $15,000 to $17,000 a run in Canada | Open. At $25,000 OrganOx has 46%, which with TransMedics' 46% leaves almost nothing |
| Livers pumped in 2023 | TransMedics alone 17% | All machines 15.5% | They clash. TransMedics' sales support its count. The registry probably misses cases |

- Terumo's transcript confirms JPY 25.5bn, 40% growth and flight partners. It gives no North America share, no liver count and no price. So "28%" rests on two assumptions, not one. "Easy gains are running out" is too firm. The value of being wrong is small: 65% share in base is +$3, 50% is -$5.50.

**9. JUDGMENT (too high by up to $3.20). Flight sales per case.**
- They rose from $21,700 to $26,600 in a year. The call names "pricing adjustments to offset higher fuel cost". The draft keeps all of it for ever and adds 1% a year. A fuel charge can go back.
- The 21% margin is Strata's, not the company's. Five points less is -$2.20. The split is fairly labelled as an estimate.
- The pushback is real and dated: the Medicare check from October 2028 is in bear only. Base should carry some of it. A 10% cut in flights and surgeons in every case is -$3.80.

**10. JUDGMENT, about right. Is the bear too harsh?**
- Everything goes wrong together: donors, share, price, trials, lawsuit, notes in cash. Of all starts, 18% shrank by 3.2% a year or more, or went bankrupt. As the middle of the worst third it fits: survivors in that band shrank by 4% a year at the middle.
- It hardly matters. The business is worth $377M in this case, about $11 a share, and debt net of cash takes $7.50 of it. If share and price hold and donors stay at 15,300, bear is only $16.10, and the weighted value $76.20.
- The value is not a liquidation floor. An enterprise value of $377M equals the net plant ($376M), so the bear pays nothing for the business. Say this in the memo.
- The building, lease and rent are counted once. I checked the lease ($351.5M less $95M) and the option ($374.6M to 31 December 2027) at the filing.

**11. JUDGMENT, accepted. Exit multiples.**
- Base at 12.0x before stock pay is 14.4x after it, below every profitable peer but Globus. It is 1.4 times the case's own cash flow value (8.4x). Halfway is a fair rule and it was written first. Stock pay is treated the same way on both sides.
- Say what it means: base is sold at about 28 times 2031 earnings. Cash flow alone gives $61.70 and Avoid.

**12. The stricter test: the workaround is right.**
- `strict.py` expects a big idea and stops without one. Putting in zero value at zero odds changes nothing: it still reproduces the published cases and both ranges. I got $63.04 and $56.72 to $75.69 again.
- The word Avoid is not robust. Half linked, the test gives $82.30 and Watch. With donors tied to the core it gives $81.80 and Watch. At 32 / 40 / 28 it gives $60.90 to $81.30, Watch. Report this beside the word.

**13. PRESENTATION. Growth test and frontier fit.**
- Bull passes at 18.1%, base fails at 9.4%. That is reported honestly, and leaving the big idea out is right.
- I would keep it on the list as a borderline name. The gate is met only in a case I give 28%, and the size limit ($5.7B for every organ) is real.

**14. PRESENTATION. Allegations.**
- Wording is fair, but thin. The company's reply to the Gosar letter exists on its own site; it refused me too (403). A search extract says the reply calls the letter "based upon inaccurate third-hand reports" and disputes its price figures. The first class action complaint could not be opened (404). I found no sign of an open inquiry by Congress or the health department's inspector into the company itself. The House inquiries I found are about the regional agencies.

**15. PRESENTATION. Changes after the first run.**
- The first run gave $76.54, now $73.60. The memo does not say so. The odds step, the reversed peer formula (+$1) and the bear cost cut (+$0.60) belong in one line near the top.

## Inputs checked

Same in the SEC data feed: Q3 sales 203.005, Q3 and nine-month operating profit 28.141 and 65.174, cash with restricted 511.4, notes 454.994, bank loan 54.818, lease 351.533, operating cash flow 77.846, capital spending 52.149, stock pay 31.155, equity 550.712, shares 34,733,883. Opened today: 10-Q notes on debt (R17) and leases and lawsuit (R20), and four transcripts (Q3 call, Piper, Stifel, Terumo). No mismatch. All model checks pass.

## Strongest argument against my own verdict

The gap to Start buying is about $3, and it rests on odds that nobody can know to two points. If the February guide lands where the chief executive said it would, my range moves above the price. A small first position today would not be foolish. I would still wait: without that guide the value is near $40.

**Would I sign it: yes if** the event is rebuilt (1), the odds are explained by the recount and set near 32 / 40 / 28 (2), the bundling ruling goes in (3), and the weighted gap with consensus is stated (4). Word: **Watch**. Start buying $72 to $96, buy more $54 to $72.
