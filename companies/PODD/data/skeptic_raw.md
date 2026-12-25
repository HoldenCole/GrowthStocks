# PODD: sceptical portfolio manager's review, 25 December 2026

Price $143.90 (24 December 2026). Folder: bear $48, base $121, bull $310 at 50 / 22 / 28, weighted $138, start buying $118 to $157 (shown as $120 to $155), second calculation $120 and $103 to $137.

**Would I sign "Start buying"? No. I would sign Watch until the February guide.** The arithmetic is clean and the word follows the house rule. My own cases also land inside the range, by $4. But I would pay 15% more than my value, my second calculation says Watch, and in about seven weeks one event moves the range by tens of dollars either way. I do not think the shares are clearly dear. I think there is no edge at this price.

## What I reran

| | Bear | Base | Bull | Odds | Weighted | Start buying | Buy more | Word by the rule |
|---|---|---|---|---|---|---|---|---|
| Folder, whole cases (reproduced to the cent) | 48.3 | 121.3 | 309.9 | 50/22/28 | 137.6 | 118 to 157 | 93 to 118 | Start buying |
| Folder, second calculation (reproduced: 81 mixes) | | | | | 120.5 | 103 to 137 | 81 to 103 | Watch |
| **Mine, whole cases** | **48** | **127** | **262** | **42/35/23** | **125** | **111 to 148** | **84 to 111** | Start buying, by $4 |
| **Mine, second calculation** | | | | | **118** | **103 to 138** | **79 to 103** | Watch |
| Mine at 45/33/22 | 48 | 127 | 262 | | 121 | 108 to 143 | 81 to 108 | Watch, by $0.50 |
| Mine at 40/35/25 | 48 | 127 | 262 | | 129 | 115 to 153 | 87 to 115 | Start buying |

How mine differ. **Bull:** same sales, but an operating margin of 22.7% in 2031 and 26.6% in 2036, not 25.7% and 31.1%, and no takeover premium. **Base:** same sales, margin one point higher, because the company still guides to about a point a year. **Bear:** unchanged. **Odds:** the plain average of the folder's own four counts (50/22/28, 53/35/12, 31/31/38, 33/50/17) is 42/34/24. I rounded one point from bull to base, since the bull also needs a margin that the list does not test.

## Objections, most serious first

**1. The bull odds count growth only, but the bull case also needs a margin nobody on the list reached. JUDGMENT, value too high.**
Twenty-eight percent is the share of 18 companies that grew 12% or more. The case it is attached to also has a 25.7% margin in 2031 and 31.1% in 2036. None of the 18 ended with both. The closest is Align in 2017 (21% growth, 24.0% margin), and the folder itself dates Align's first real rival to October 2017, so that rise came before the rival. After it, Align's margin went from 24.0% to 17.2% (2022) and 13.5% (2025). All five companies on the list that began at 18% or more, as Insulet does, ended lower: Hologic 44 to 17, Intuitive 39 to 31, West 27 to 19, Abiomed 27 to 14, Mindray 19 to 15. The five bull companies ended at 13.6% in the middle.
The bull is 63% of the weighted value. Size: a bull margin of 23.7% in 2031 and 28.1% in 2036 takes the weighted value to $131. At 22.1% and 25.1% it is $125 (start 109 to 145). At 20.2% and 22.1% it is $118 and Watch.
Fix: lower the bull margin, or count growth and margin together. Say in the memo that the bull needs share, price and margin at once, with price only 5% lower against three rivals.

**2. The memo missed the strongest price evidence: rebates owed are up 50% on the year. JUDGMENT, risk understated.**
10-Q note 7 and the year-ago note 8: accrued rebates were $184.0M at 30 September 2025, $205.5M at year end and **$275.4M at 30 September 2026**. US sales in the quarter rose 14.7% on the year and were flat on Q4 2025 ($570.4M against $567.8M). Rebates owed went from 37% to 48% of the quarter's US sales. The model knows only that "a third" of accrued items is rebates. PriceGap says rebates can support one point of the gap and that "none explains it alone". It needs 2.1 points, or rebates about 27% higher on the year. The balance rose 50%.
Caution: slower payment, more Medicaid (paid late) or higher list prices would also raise the balance, and the company says US price was only "down slightly" in Q3 and flat for the year. So this is a sign, not proof.
Size: rebates are lasting, unlike wholesaler stock or paused users. The folder's own test, US price 10% lower by 2031, gives $120 and Watch. Fix: add the table, raise the rebate line in PriceGap, and ask how much is timing.

**3. The $85 "Avoid" row was made by a different method from the row beside it. ERROR, too harsh.**
The memo shows "Slow next year only: 69 / 23 / 8" and "Both corrections: 33 / 50 / 17". The second comes from `odds.py`, which re-picks each company's start year. The first was typed in `sensitivity.py` as (9, 3, 1) from a filter on the fixed list of 18. `odds.py` and the OddsRule tab give **53 / 35 / 12 on 17 companies** for the same filter: $105, start 91 to 122, **Watch**, not Avoid. If the fixed-list method is used for both rows, "both" becomes 50 / 38 / 12 on 8 companies: $108, 94 to 126, Watch, not "Start buying, by $4".
So the kind row and the harsh row are each the extreme one of its method. Fix: one method for both.

**4. The word hangs on one name out of 18. JUDGMENT.**
Take out any one bull company (Abiomed, Align, Dexcom, Mindray or Penumbra) and the odds are 53/24/24: $127, 109 to 145, Start buying by about $1.50. Take out any one bear and it is $142. Neither list is what it should be: OddsRule is not chosen by "a first real rival came", and the eleven leaders are, but they were hand-picked. Ten of the 18 are measured over less than five years. The leaders list also uses softer lines: Myriad (4.7% a year, part of it bought) is "slowed", but the rule's line is 5.5%. On the rule's lines it is 55/9/36 ($150, not $157).
Losers are in, and the start and end figures I checked match the SEC data. The rule was applied as written. The fault is treating 28% as if it were known.

**5. The February event is three guesses, and they clash with the cases. ERROR in logic, no effect on today's value, large effect on event.json.**
"Good" is a guide of 12% or more. The base case itself grows 11.6% in 2027 and the bear 6.6%. Yet the folder gives a good guide a 55% chance in base and 40% in bear. The pharmacy contracts that cut price in those cases would be known by February. On the model's own world I get about 25% / 45% / 90%, or 48% in all, and then $202 against $79. If instead management has already told the market most of it ("modestly below the mid-teens"), the guide says less: 48% / 55% / 66% gives $153 against $119. **The $172 and $96 are therefore not known to within $25.**
Should anyone buy before it? No. The two outcomes average back to a value below the price, so there is no reward for going early.
Fix: show a range for both outcomes, and state plainly to wait.

**6. Rival momentum today is missing. PRESENTATION, risk understated.**
MiniMed said new US pump sales rose **more than 30%** last quarter and called it "clearly share gain". That was with tubed pumps. Insulet's new US users were flat. It is in `research.md` and not in the memo, which says growth faded "before any rival arrived". The tubeless rivals had not arrived. A rival was already taking new users.

**7. The price gap to rivals is misstated in the dossier. ERROR, small.**
`research.md` fact 6 says Insulet earns about $415 a month per US user, "close to" Tandem's $400. That divides by 435,000 average users, which is nearer the September count than the nine-month average (about 385,000 to 433,000). The model and `about.json` use about $450. I get $442 for nine months and $445 for Q3. Tandem reports "exceeding $350", lately "closer to $400"; Beta Bionics plans about six times $70, or $420. So Insulet sells at roughly **6% to 11% above** rivals. The base path (13% lower by 2031) ends near parity, which supports it. The bull keeps most of the premium. The memo's rival table should show price.

**8. Death reports: the wording is neutral, but it leaves out facts that calm it. PRESENTATION, too harsh.**
I counted the records again: 30 in 2025 and 122 in 2026 (data to 9 December). By date of the event, 28 of the 122 describe deaths dated in 2025 and 3 in 2024; 90 are dated 2026. By event date the rise so far is about 53 to 90, not 30 to 122. Reports peaked at 30 in July and fell to 5 in October and 4 in November. At least one could not say whether an Insulet device was used. They are still unverified, can repeat, and cause is not shown. Later reports may add to 2026.
The cost side is fair in size. A three-month stop with 12% of users lost costs $15 a share. The 1% a year is the record for any pump maker, not for one with two Class I corrections in a year. At 3% a year I estimate about $2 to $3 more, roughly. The warning letter sits only in the bear.

**9. Users against sales: the base is sound enough, but the definition is unknown. JUDGMENT.**
The 10-K says "estimated active users". The chief executive said the measure "allows for people to have a pump holiday", so attrition shows late. `research.md` states that paused users still count; the memo says the company does not say. The second is right. If 12,000 paused users drop out, that is under 3% of US users. Sales today would not change; revenue per user would be higher and user growth lower. I cannot size it better than small. Type 2 loss stays unknown: at 40% the value is $123 and Watch.

**10. A buyer pays 30% over the bull price. JUDGMENT, value too high.**
14% of the bull is a sale at 30% above about $400, or over $30B, in 2029. The folder itself says the natural buyers would face competition questions. Without the premium in the bull: about $3.50 less. Without any premium: $132.

**11. Bear multiple: fair, not harsh. No change.**
8.5 times EBITDA looks low beside 11.8, but the 11.8 is lifted by ICU, Integer and Solventum (15 to 20 times, on thin margins). The bear's 2031 price is 18.7 times that year's earnings, for a company whose sales shrink. embecta trades at 5.9 times EBITDA and 4.3 times earnings. Base is 18.0 times earnings and bull 23.1. Bull at 15.3 times EBITDA after stock pay, 14% growth and 29% EBITDA margin is close to Dexcom's group (15.2). The multiples fit.

**12. Base is a little harsh. JUDGMENT, value too low.**
Base grows 7.3%; the four base companies grew 8.9% to 13.4%, and the band's middle is 8.75%. Brokers have a 23% margin in 2030, the company guides to about a point a year, and says price will be "stable". Base has no margin gain and a 4% price cut in 2027. Two points more margin is worth $11 in base, only $2.40 weighted.

**13. Small print. PRESENTATION.**
`catalysts.md` shows today's range as 118 to 157, the memo as 120 to 155. Same model, two roundings: use one, because the price is near the edge. The February row should not be quoted to the dollar.

## Points I tested and found right

- **Stock pay** is a cost once: cash cost in the cash flows, share growth in the exit. Old awards are in the count once.
- **Buyback, tax, debt, leases.** $400M in Q4 2026 is the company's own figure and is taken off cash. Tax is 21% against 20.0% paid. Leases are left out because rent is in costs. Debt of $973.8M at face is used.
- **Big idea** is left out, and that is right. It would be the bull twice.
- **Growth test.** 14.8% against 15% is honest. This is a maturing device maker with one frontier project, as the memo says. It does not meet the list's own aim.
- **No-input pump timing** is as the companies state it: MiniMed second half of 2027, both types; Insulet 2028, type 2 only.
- **Discount rate** at 10% is the house rule. At 11% the word does not change.

## Numbers checked at source (30)

SEC data file for Insulet, read again: sales nine months 2026 $2,405.4M; sales 2025 $2,708.1M; Q3 sales $842.0M; operating income nine months $441.5M (model 441.6, rounding) and 2025 $473.8M; cost of sales $681.7M; selling and administration $1,012.8M; research $269.4M; stock pay $61.5M; cash from operations $325.7M; plant $113.9M; software $13.1M; inventory $552.1M; debt $962.2M; equity $1,579.1M; tax $81.7M; shares 69,371,043. All match.
Q3 release: US $570.4M, up 14.7%; abroad $266.2M, up 31.7%; guide 17.5% to 18.5% US; cash $584.4M; $1B buyback with $400M in Q4. Match.
10-K: rebates $367.3M, $452.7M, $654.7M; "more than 600,000 estimated active" users. Match. 10-Q: loans, correction cost of $38.5M and about $50M, shareholder suit. Match. New: accrued rebates (objection 2).
Calls (secondary transcripts): "high teens" US users; flat US starts; 9% to 14%; one of three contracts signed; free cash flow about $275M; type 2 loss "more than double", below 40%; Baird 25% to 30%, not confirmed. Match. Tandem, Beta Bionics and MiniMed prices and dates: match.
StockAnalysis: price $143.90, 3.27 times sales, 15.05 times EBITDA; embecta 5.92 and Solventum 20.1 times EBITDA. Match.
Odds list: sales and margins of Abiomed, Align, Intuitive, West, Penumbra and Tandem against the SEC data file. Match.
Not checked: Cypher, Eylea, Watchman and Botox figures (press sources), and the "one import ban in 25 years" record.

## The strongest argument against me

The house rule was followed, my own cases pass it by $4, and the bear is not a disaster: the company still earns over $400M of cash a year in it. A good guide could move the shares past my range in a day. That is a real cost of waiting. I accept it because a weak guide costs about as much and is about as likely.

## The one fact that would change my mind

**The signed 2027 pharmacy contracts, all three, with the rebate rate.** US net price flat or better for 2027 lifts the value to about $148 in the folder's model (each 1% is about $2), and I would sign. If net price falls by more than about 5%, I would not buy above about $130.

Would I sign it: **no. Yes if the February guide shows US net price flat for 2027 and total growth of 12% or more, or if the price falls below about $125 first.**
