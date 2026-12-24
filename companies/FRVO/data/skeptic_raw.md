# FRVO: skeptic review (fresh reader, 24 December 2026)

**Short answer.** AVOID at $17.64 holds. I found real errors, but they point both ways. Fixing the four that move value (objections 1, 2, 3 and 5) leaves the weighted value at $5.92 against $5.91, and $8.23 with the big idea.

I got every "my run" figure by changing cells on the Inputs tab of a scratch copy of model.xlsx and recalculating. The copy reproduces the author's numbers exactly.

**My odds, written down before I read the author's reasons:** bear 35%, base 37%, bull 20%, big idea 8%. The author has 35/45/20 plus 5% for the big idea. At my odds the value is about $9.80 after the four fixes. That is still a clear avoid.

## The odd-looking points you asked about

| Point | Ruling | Why |
|---|---|---|
| 2028 revenue $78M against $206M | Direction right, base a little harsh, almost no effect on value | See 9 |
| Reverse DCF has no answer at base costs, so it uses the $3,000 goal | Right choice and clearly labelled; one sentence overstated | See 11 |
| Two rate points move value from $3.90 to $10.15 | Arithmetic right. The 8% rate is fair. The top end is mostly one method | See 6 |
| Bear loses 36% a year over five years, 43% over ten | Five years fair; ten years too harsh, tiny in value | See 8 |

## Objections, most serious first

**1. ERROR (too harsh, +$0.46 weighted). Interest while building is charged twice in the two cash flow methods.**
- `Inputs c_gg` includes $400 per kW of loan interest ($158M). The `rate_nx` reason says interest on later plants is also "inside the build cost". By my arithmetic (6.8% on the average balance, less interest shown) that is about $490M to FY36, or 5.5% of their cost.
- `Projects` and the company cash flow are before debt. They are discounted at a blend that already includes 65% debt at 6.1% (`dr_gg`). So the lender is paid once in the cost and again in the rate.
- My run, with interest taken out of those two methods only: base $3.40 to $4.04, bull $20.90 to $21.76, weighted $5.91 to $6.37. The Google blocks alone are about $0.14.
- Fix: use cost without interest in Projects and in the company cash flow. Keep interest in the debt and year-5 path, where it is a real payment. State whether `c_nx`, `c_cor` and `c_ca` include interest. If they do not, the year-5 debt is too low instead.
- Related: the company's own cost figures may already include interest. The Q3 release says the $514.3M moved into service for block 1 includes "capitalized interest and financing costs". The memo's caveat (+$0.40 on the base) should cite this, because it makes that outcome more likely.

**2. ERROR (too kind, -$0.45 weighted). The year-5 sale counts unfinished plants twice.**
- `Inputs exit_eb5` adds `cip` at cost ($1,132M base, $1,814M bull) on top of 14x and 17x EBITDA. Those multiples are set against Ormat at 16.9x, but Ormat's value already includes its own $1,093M of unfinished plants (Ormat Q3 release balance sheet).
- Without them Ormat trades at about 14.9x. So 14x is about 6% below Ormat, not 17%, and the bull's 17x is above it.
- My run with `mx_op5` cut 12%: base $3.04, bull $19.64, weighted $5.47.
- Fix: cut the multiples to about 8, 12.3 and 15, or drop the add-on for unfinished plants.

**3. JUDGMENT, with a likely double count (too harsh, about +$0.47 weighted). Overheads and land are the biggest swing item and have the thinnest support.**
- They cost $1.79B today, more than all base plants add ($1.52B).
- `devx` is $65M to $80M a year in the base with no company figure behind it. Its own reason lists "Corsac and Blanford test wells" and "turbine deposits". Those belong in the build cost of plants the model already charges in full. Also, $260M of "land, tests and deposits" is treated as spent, with no credit to later plants.
- My runs: `devx` halved gives $6.38; removed gives $6.83.
- The memo also omits a fact that helps the company. Asked about corporate costs on the Q3 call, the finance chief said outside help was covering gaps and "hopefully, some of that service work will come down in the future". The model rolls Q3 forward flat.
- Fix: halve `devx` or show what is in it that is not plant cost. Quote the finance chief.

**4. JUDGMENT (too kind, headline table). The ten-year returns rest on a sale price the model's own cash flows do not support.**
- Base FY36 value is $16.5B. The same plants run to the end of their lives, less overheads, are worth $11.3B at the model's own rates. A buyer at $16.5B would earn about 4.7% a year. Bull: $41.4B against $27.2B.
- Using the plant values, base ten-year return is about -4% a year instead of +2%, and bull about 13% instead of 19%. On the weighted price, 5% a year becomes about zero.
- Some of the gap is growth after 2036, but in the base the model says that growth adds nothing.
- The same gap shows today. Base is $4.59 on the year-5 sale and $1.51 on company cash flow. That is 3.0x, above the 2x that MODEL_GUIDE says must be explained, and the memo does not explain it.
- Fix: add a short paragraph on why (peer prices imply a lower rate than 10%) and show the ten-year return both ways.

**5. JUDGMENT (too kind, -$0.45 weighted). The bull earns 12% on new plants for ever at a 10% discount rate.**
- `Inputs ronic` is 12% for the bull, although its own reason says tax credits shrink for plants started after 2033.
- The bull company cash flow is $27.32 a share, against $20.16 for the same plants added up. At 10% it drops to $18.37 and the weighted value to $5.47.
- It also contradicts the memo's line "I give no value to plants after 2036". That is true of Projects and of the base, but not of the bull.
- Fix: set it to 10%, or explain the 12%; correct the sentence.

**6. JUDGMENT (rate is fair; the range misleads).**
- 8% for signed plants is right. Lazard's 2026 power cost study uses 60% debt at 8% and 40% equity at 12%, or 7.7% after tax. Third-party estimates for Ormat run from about 6.3% to 8.1% (search results only; Ormat publishes none). At 7% for signed plants the weighted value is only $6.06.
- 10% for the whole company is the harsh end of fair. One point lower gives $7.72, one point higher $4.72.
- The jump to $10.15 comes mostly from the company cash flow method: base goes from $1.51 to $11.68 because growth earning 10% suddenly beats an 8% rate. That method supplies about $2.80 of the $4.24 gain. The year-5 sale barely moves ($4.59 to $5.03).
- The low end is cut off at $0.01 a share, so the range looks more lopsided than it is.
- Fix: show one point each way as the main range, and say which method drives it.

**7. PRESENTATION (hides the best case for the stock). "All of the kind changes at once ... give about $10" leaves out the discount rate.**
- I get $10.30 for the four changes listed. Adding two points off the rates gives $15.15, and about $17.50 with the 5% big idea. That is the current price.
- The fair message is stronger: today's price needs every kind change at the same time.
- Fix: give both numbers.

**8. JUDGMENT (bear: five years fair, ten years too harsh, under $0.15 weighted).**
- The arithmetic is right: the share price falls to $1.86, then to $0.06.
- The ten-year figure subtracts all $807M of debt from the parent's $344M of cash. The 10-Q says lenders to the project companies "do not have recourse to the general credit of the Company". Walking away leaves about $0.73 a share, or roughly -27% a year.
- Two things cut the other way. Fervo has given Google a parent guaranty with no cap stated in the 8-K. And the year-5 bear price uses a $1.18B value for cooling plants whose remaining cash is worth about $0.33B.
- Overall, $0.58 today against $3.79 a share of net cash is severe but believable, because about $920M of the bear's Google money is spent by the end of 2027, before two years of Utah data exist.
- Fix: put a floor under the bear at parent cash less guarantees, and label the ten-year figure as close to a total loss.

**9. JUDGMENT (2028 revenue: right direction, base a little harsh, about +$0.06).**
- The bull's $141M is a fair reading of the company's own dates (first unit in the third quarter of 2028, all by December). It sits just below the lowest analyst ($146M). Consensus needs all 396 MW running from about late July.
- In November management repeated "on track for mid-2028". The base gives one unit of four. Two units in 2028 and two in 2029 gives $5.97 weighted. On time gives $5.99.
- Fix: none needed on value. Say in the memo that this gap hardly matters to the price.

**10. PRESENTATION. Point 3 of the case contradicts itself.**
- The heading says a plant "at today's cost" earns about what the money costs. It then uses $5,500, which is the target, and 11.3%, which is well above the 8% rate for signed plants. Today's cost is $7,000, which earns 7.7%.
- The 11.3% is before tax, leaves out interest and assumes a plant built in a day. With two years of spending it is about 10.5%. The model's own base Google blocks earn about 6.7% after tax on their whole cost, including the $600M already spent.
- Fix: lead with 7.7% at $7,000 and about 6.7% after tax for Google in the base. The point then holds.

**11. PRESENTATION (reverse DCF). Using the $3,000 goal is right, but "adds no value, however fast it is" is too strong.**
- `ValuePerMW` shows each new base-case MW adding $0.32M, so 16,364 MW would justify the price. After fix 1 the need would be somewhat lower, but still out of reach.
- Fix: say "it would take about 16,000 MW, four times all US geothermal".

**12. ERROR (small, cross-check only). The $7.42 check against Ormat is described wrongly and set too high.**
- The memo says it is "before overheads". Ormat's market value is already after Ormat's $119M a year of overheads, so a normal level is in the number.
- The $6.5M per MW includes Ormat's unfinished plants. Without them it is about $5.7M, and the check falls to about $6.20.
- Fix: correct both. It still supports the verdict.

**13. ERROR (workbook trap, no effect on today's value). Changing MW on the Inputs tab does not change spending.**
- `st_cor`, `st_ca` and `st_nx` are typed numbers, not formulas. Doubling `add_nx` in the base doubles the plants with no extra build cost. The weighted value jumps to $8.95 and the base project value from $2.93 to $14.88.
- `gg_mw` and `add_gg` can disagree in the same way.
- Fix: make the spending rows formulas, or add a check that fails when they do not match.

**14. ERROR (small). The "no loan" row on BlockReturns still includes $158M of loan interest.**
- The return should be about 9.3%, not 8.4%.
- Fix: use $6,000 per kW in that row.

## Checked and fine

- **Tax credits.** They are left out of the main multiple and valued once at 5 to 6.5 times. In Projects they are untaxed and stop after about ten years. The investment credit on blocks 1-3 and the production credit are separate in the filings. No double count.
- **Outside owners.** Blocks 1-3 are valued in full and the $219M of stakes is subtracted once.
- **Unpaid building bills.** The $164M is subtracted once, and the plant it paid for sits in "already spent". Consistent.
- **Inputs traced to filings.** Cash $1,916.477M, bills $163.765M, outside owners $219.453M, debt $18.686M + $282.923M, Q3 revenue $0.116M, Q3 overheads $39.35M, and nine-month stock pay $25.066M all match XBRL.
- **Pages opened.** The federal loan 8-K, the Q3 release, the Google 8-K, the Q3 call transcript, the 10-Q, Ormat's Q3 release and the Lazard study. Loan size, 1.40x cover, $60M guarantee, 396 MW, 15 years, 18% drilled, Q4 spending guidance and Ormat's 1,358 MW all match.
- **Value per MW in year 5.** Base is $6.2M per running MW without unfinished plants, close to Ormat.

## What would flip the verdict

No single input does. Even 2% cooling in the base (company simulation) gives $6.37. The price needs lower rates, 10% cheaper plants, slower cooling, lower overheads and higher multiples all together, or about a 25% chance of the big idea.

**Strongest argument against the verdict:** peers are priced at rates well below 10%, the federal government is offering most of the money at near Treasury rates, and a year of good Utah data could move the odds from bear to bull quickly. At 20% bear and 35% bull the author's own number is still only about $9.

**Would I sign it: yes, if** objections 1, 2, 3 and 5 are fixed together (fixing only the harsh ones or only the kind ones would tilt the answer), the ten-year returns are explained (4), and the wording in 7, 10 and 12 is corrected. The verdict stays AVOID.
