# VOYG: skeptical portfolio manager's review (raw), 24 December 2026

Read cold: research facts first, then memo, workbook, config. Reruns were made on a scratch copy of the model; it reproduced $0.01 / $2.10 / $38.78 / $8.70 and a start range of $9.56 to $13.16.
**My own view before reading the reasons:** bear about $0-1 (30-35%), base about $5-7 (45-50%), bull about $40 (20%), so $10-12 weighted, against $8.70. Same verdict.

## Objections, most serious first

**1. JUDGMENT (too harsh and too kind at once): the base value cannot see margins.** The cash flow half is floored at $0.01 (Valuation: enterprise value -$254M, before $862.5M of notes). The other half is a multiple of FY31 sales. So all of the $2.10 is sales x 1.76, less debt.
- Bull gross margins in the base case add only $0.29 ($2.10 to $2.39). No overhead cut at all (148 a year from FY27) costs only $0.37. Yet the memo calls overhead "the lever" and says two quarters of gross margin above 20% would change my mind.
- 1.76x sales is 30x FY31 EBITDA before stock pay (BuyZone). At 15x EBITDA the base is $0.09 (weighted $7.80); with bull margins as well, $1.10.
- Fix: say in the memo that the base rests on the sales multiple alone. Better, tie the FY31 base multiple to the margin reached, so a margin beat shows up in the value.

**2. ERROR in the reason, JUDGMENT on the value (too harsh): the investor-price cross-check is waved away with a reason the filings contradict.** Starlab tab, part E says the money mostly came before NASA said in March 2026 that it cannot afford one station. Most of the dollars did, but the later price was higher.
- XBRL: partners paid in $7.0M in Q1, $12.0M in Q2 and $2.0M in Q3 2026. Voyager's stake was 61.8% at 31 March, 61.2% at 30 June, 61.1% at 30 September (R23 of each 10-Q).
- So Q2 alone, after NASA's paper of 24 March, implies about $1.2B before the money, or about $12.8 per Voyager share ($11 to $15 after rounding of the stakes). 2025 implied $620M, or $7.8. The price roughly doubled after the bad news.
- Caution: small cheques, possibly strategic, my arithmetic. It assumes all cash bought new units at one price.
- Effect: a weighted station value equal to the 2025 price ($464M instead of $199M), put in the base case, gives base $5.07, weighted $10.04, top of start range $14.71. Still Avoid.
- Fix: correct the sentence, show the quarterly prices, and either give the market price some weight (I would take about $5 a share, not $3.37) or say why not with a true reason.

**3. JUDGMENT (too harsh): 2027 defence sales of $275M do not fit the evidence or the model's own fourth quarter.**
- Base sheet: defence is $96M in Q4 26, then $59M in Q1 27 (-38%), and Q4 27 at $77M is 20% below Q4 26. Past first-quarter drops were 8% and 25%.
- At December 2025 firm contracts due in 2026 were $111.8M (10-K R24). Core 2026 sales are heading for about $240M, or 2.1 times. For 2027, $335.3M is already firm (10-Q R19). Take off about $118M to $150M of Astrobotic work and the core has $185M to $217M firm a quarter earlier in the cycle. $275M needs only 1.3 to 1.5 times.
- The company met its 2025 sales range and its first 2026 core range (225-255 against about 240). It misses margins, not sales.
- Base orders of $408M in 2027 are below the last two quarters' pace of $458M a year.
- Effect: 2027 at the $311M guide only pulls backlog forward and is worth nothing ($2.08). Orders 12% higher from 2027 give base $2.61, weighted $8.93. Orders halfway to bull give $3.50 and $9.33.
- Fix: smooth Q4 26 to Q1 27, and raise 2027 core to about $300M and orders to at least $450M.

**4. ERROR (too kind; size is my inference): about $20M to $27M of the Astrobotic earn-out is missing.** The earn-out was worth $116.2M at closing and $69.5M was settled, which leaves about $46.7M; the maximum is $59.3M (R11). The model counts the $24.5M current liability plus $8M in base.
- The $24.5M probably includes about $7.4M for ExoTerra: that line was already $7.4M in June, before Astrobotic.
- Other long-term liabilities rose from $3.6M to $66.1M in the quarter. $34.0M is contract losses (R11). The rest fits a long-term earn-out of about $29.6M, which the model leaves in "other" and never pays.
- The base story says Griffin-1 lands, which is what I would expect to trigger most of it.
- Effect: base $2.10 to $2.02 at the full amount, weighted -$0.03; up to $0.40 a share in any case that is solvent. Part can be paid in stock.
- Fix: base 34.8 in `oc_core`, or show why only 8. Also use $34.0M, not 30.8, for long-dated losses, or explain the difference.

**5. ERROR of logic (small): the "21% chance of a working Starlab" contradicts the model's own rule.** At the low NASA price the base case says the station is worth less than nothing to fund ("no sane investor funds it"). Yet the 14% base odds still include that 70% branch.
- Consistent odds are about 4% in base (0.85 x 0.35 x 0.60 x 0.30 x 0.80) and 16% weighted. Value does not change, because the low branch is already worth zero.
- In return, 60% funding odds are too low once the high price is given, so $0.26 for the base station is too harsh.
- Fix: make funding odds depend on the price, and quote about 16% to 18%.

**6. JUDGMENT (about right, but not shown): the three Moon models fit under NASA's ceiling only if other firms get little.** New awards FY27-36, from the three workbooks, against a $10B ceiling shared by eight firms (the others are SpaceX, Blue Origin, Lockheed, Northrop and ispace):

| US$ M | LUNR | FLY | VOYG | Sum | FY36 alone, against about 1,000 a year |
|---|---|---|---|---|---|
| Base | 2,268 | 2,412 | 1,939 | 6,619 (66%) | 831 (83%) |
| Bull | 4,526 | 4,461 | 4,231 | 13,218 (132%) | 1,807 (181%) |
| Weighted by each company's odds | | | | about 6,300 (63%) | 815 |

- The base cases fit. The three bull cases cannot all happen. VOYG's bull alone needs 42% of the ceiling and 3.2 orders a year from a lander maker that has not landed. FLY's Moon tab adds up only FLY and LUNR.
- LUNR's relay income is a separate NASA contract, so it is outside this sum. The big-idea shares (20%, 15%, 10%) add to 45% of one market, which is possible.
- Margins in 2031 (base, before depreciation): LUNR about 10%, VOYG 13.5%, FLY 22%. VOYG should not be above LUNR before Griffin-1 lands; worth cents. Multiples agree: 1.0x, 1.0x, 1.1x base.
- Fix: add this three-company table, and cap VOYG bull awards near 2.2 a year.

**7. ERROR: the memo gives the wrong bid date.** "Bids were due on 8 December." NASA's page says 14 December 2026, and so does research.md. The page does confirm awards in spring 2027. I also found no word that Starlab bid.

**8. ERROR (stale text): the peer note for the exit multiple.** Inputs says FLY uses "2.0x for its defence software and 1.5x for landers in 2031". FLY's model now says 1.8x and 1.1x. No value effect. The base 2.0x for defence growing 13% is fair beside that.

**9. ERROR of method (small): the buying range stretches the station as if it were a sales multiple.** The FY31 multiple holds the growth of the station's value (about 0.54x of the bull 3.74x). BuyZone scales the whole by 0.75x and 1.5x, though the rule says only multiples move. About $0.15 too low at $9.60 and about $0.25 too high in the $13.80 column. The $13.20 top is set by the 7% rule, so it does not move. Fix: scale `ex5_core` only.

**10. PRESENTATION: consensus EBITDA is not solid.** The memo sets -$94M against -$1M with no warning. research.md calls the vendor's EBITDA lines "weak evidence". The gap is partly real: at the company's sales guide, a 20% margin before depreciation and the model's own overhead I get about -$60M. So consensus looks too rosy and the model about $30M too harsh.

**11. PRESENTATION: "Twelve companies are competing" has no source in the VOYG files, and Voyager is not one of them.** The twelve prime awards ($3.2B, April 2026) went to its possible customers and rivals. Say that Voyager is a supplier to some of them, and cite it.

**12. JUDGMENT (harsh on paper, no effect): bear sales of $301M in 2027 are below the $335M already firm for that year.** A bear should miss on margin and new orders, not on signed work. Value stays near zero either way.

**13. JUDGMENT: about.json is accurate but the tag line oversells.** See below.

## Points I was asked to judge

- **Would holders be left with almost nothing? Right in direction, a little harsh in size.** Checked in R16 and the 10-Q balance sheet: cash $553.6M ($45.3M of it in Starlab), notes $460.0M at 0.75% due 15 Nov 2030 and $402.5M at 0% due 15 Oct 2032. Net debt is $354M today. Base cash burn from Q4 26 to FY30 is about $460M, so the cash is gone before the first notes fall due. Backlog does not rescue this: only $390M of $742M is funded and gross margin was 11.5%. But it is a thin slice under a large debt: orders halfway to bull lift it to $3.50, and the four kinder inputs in the memo lift it to $10.58. I would carry $5 to $7.
- **Notes and capped calls: right.** $30.98 to $59.58 and $40.82 to $78.50 match R16. Counting them at face up to the caps is correct. Selling shares instead of new 7% notes gives almost the same value ($2.27).
- **Share count: right.** 56.34M Class A + 5.76M Class B = 62.10M. Of 5,503,464 prepaid shares, 845,100 are back, so 57.44M; 59.2M diluted. The legal count costs $0.54 of weighted value.
- **Outside owners' share: right.** 38.9% is left out everywhere, and the station's cash, plant and payables tie to R23.
- **Astrobotic price: right** at $275.4M (96.1 cash, 63.1 stock, 116.2 earn-out). The earn-out carried forward is not (point 4).
- **2030 revenue $689M against $2.4B: right to differ.** The company's own frame is about $550M without Astrobotic or Starlab. The memo explains it. Core 2030 of $483M is 12% under that frame, a little harsh.
- **Starlab $3.37: the odds are fair, the price is somewhat harsh.** My odds of being picked from the model are about 33% (20% bull plus 45% x 0.85 x 0.35), sensible for about three bidders and money for perhaps one. NASA's words "today cannot even afford one" are in the March 2026 paper; I read them.
- **Bull orders lift base from $2.10 to $6.24: true, and it shows how much rests on orders,** because sales are the only thing the base values (point 1).
- **NASA awards: right.** $217.5M station agreement ($213M received, per the call), lander awards of nearly $298M and roughly $160M (Post-Gazette, secondary). CLPS 2: eight firms, $10B shared maximum, nothing promised.

## The changes after the first run ($10.91 to $8.70)

- **Working capital: stands.** Payables hold $24.5M of earn-out and $23.1M of contract losses (R15). Without those and without the station they are about 20% of Q3 sales times four, near the model's 19.5%. Receivables are 23.6% on that basis, against 24.5% long run. Holding payables 4 points of sales higher adds only $0.18 to the weighted value, so this is not what cut it.
- **Overhead: direction stands, size is a guess.** The finance chief only said he is "looking for opportunities" to cut. The model takes 17% off in 2027 and 27% by 2028 while sales nearly double. That is kind, but worth $0.37 of base. It raised the value, not lowered it.
- **So the fall must come mostly from the single station price, the higher running cost and the lower 2031 multiple.** These three are pure judgment. The memo should show the step each one caused. As written, a reader cannot check that the changes were not picked to suit the verdict, although the verdict is the same either way.

## What would flip the verdict

Avoid turns to Watch when the top of the start range passes about $18.35.
- Bull odds: 30/40/30 gives $17.55 (still Avoid). 25/40/35 gives $19.81 (Watch). It needs about 32% bull odds.
- My own base (orders +12%, margins halfway to bull, station at the 2025 price, full earn-out): base $7.28, weighted $11.03, start range $11.57 to $15.87. Still Avoid.
- Other way: if NASA's pick is only 60% in the bull, weighted is $7.49.

**Strongest argument against the verdict:** sales guidance has been met, $335M is already firm for 2027, and outside money paid about twice the 2025 price for Starlab after NASA's warning. If margins reach 20% in 2027, buyers will pay 3x sales or more and the stock is not dear. With 24% of the float short, being early could hurt.

## about.json

Accurate, with two repairs. "The landlord of the first private space station" states a hope as fact: Vast plans to launch Haven-1 in early 2027, Starlab is unfunded, and Voyager may own only about a fifth to a half of it after raising money. "Parts and systems" is vague. Suggested:
- what: "Voyager Technologies makes small rocket motors and steering for missile interceptors, and space hardware. It owns Astrobotic, which builds Moon landers, and 61% of Starlab, a planned private space station that is not yet built or funded."
- earns: "Mostly US government defence and space contracts, at a loss so far. Later, if Starlab is built, fees for astronaut stays and research space."
- idea: "Landlord of a private space station that takes over from the International Space Station."

**Would I sign it: yes, if** points 2, 4 and 7 are corrected and the memo says plainly that the base value rests on one sales multiple (point 1). I would raise the weighted value to about $10 to $11. The verdict stays Avoid.
