# MOBI spot check: key inputs against the source

Opened on 24 December 2026. US$ millions unless shown. "10-Q" is the report for 30 September 2026. Its figures come from the SEC's company facts file for CIK 1489993 (`shared/data/raw/facts_MOBI.json`), and I also read the balance sheet page.

| # | Input | In the model | In the source | Match | Source |
|---|---|---|---|---|---|
| 1 | Sales, Q3 2026 | 15.616 | $15,616,000 | Yes | 10-Q facts; [Q3 release](https://www.sec.gov/Archives/edgar/data/0001489993/000119312526449807/mobi-ex99_1.htm) |
| 2 | Cost of sales, Q3 2026 | 2.616 | $2,616,000 | Yes | 10-Q facts |
| 3 | Selling and overhead, Q3 2026 | 28.983 | $28,983,000 | Yes | 10-Q facts |
| 4 | Research, Q3 2026 | 2.548 | $2,548,000 | Yes | 10-Q facts |
| 5 | Cash used in operations, Q3 2026 | -12.922 | -$46,320,000 for nine months less -$33,398,000 for six = -$12,922,000 | Yes | 10-Q facts |
| 6 | Cash, 30 September 2026 | 160.692 | $160,692,000 | Yes | 10-Q facts; Q3 release |
| 7 | Stock of goods | 8.351 | $8,351,000 | Yes | 10-Q facts |
| 8 | Shares outstanding | 33.326 | 33,326,104 on the 30 September balance sheet. The cover shows 33,327,912 on 30 October | Yes, 1,808 shares apart | 10-Q balance sheet and cover |
| 9 | Active territories, average | 40, against 22.5 | 40, against 22.5 | Yes | Q3 release |
| 10 | 2026 sales guide | 57.0 to 57.5, so 15.8 to 16.3 for Q4 | $57.0 million to $57.5 million, less $41,195,000 for nine months | Yes | Q3 release; 10-Q facts |
| 11 | Arm score gain, device and sham | 5.0 and 2.4 | 5.0 and 2.4, p = 0.0014 | Yes | [FDA review](https://www.accessdata.fda.gov/cdrh_docs/pdf21/P210007B.pdf) |
| 12 | Gained 6 points or more | 47% and 24% | 25 of 53 (47.2%) and 13 of 55 (23.6%) | Yes | FDA review |
| 13 | Medicare payment now, code 64568 | $45,000 | Group 1580, $45,000.50 for 2026. Kept in 1580 for 2027 | Yes | LivaNova 2026 code sheet; HFMA summary of the 2027 final rule |
| 14 | Cigna's policy dates | 15 December 2026 and 2027 | Effective 12/15/2026, next review 12/15/2027 | Yes | Cigna policy 0350 |

**Weaker inputs, not checked against a primary source.**

- The next payment group's 2027 rate, $35,071.57, comes from a medical society's summary of the final rule. The proposed rate was $35,413.65.
- Units sold in Q2 and Q3 2026 (367 and 425) come from call transcript copies. Earlier quarters are my sums from sales and price.
- The Q1 2026 territory count is my estimate.
- Payer mix, approval rates, hospital stock, how new territories compare with old ones, and the share who accept surgery are my estimates. No source gives them.
- The December 2024 balance sheet comes from StockAnalysis.
- Peer multiples come from StockAnalysis pages of 24 December 2026.

---

# Inputs settled before the second run (25 December 2026)

Written before any new run, after the review in `skeptic_raw.md`. Everything below goes in together. Two items are rules, not numbers, because they depend on the result: the case odds and the price of new shares.

| Input | First draft | Now | Why, and the source |
|---|---|---|---|
| Share price | $17.73, 23 December | $18.66, 24 December | Latest close in `shared/data/raw/px_MOBI.json` |
| Case odds | 35 / 42 / 23, with a cut I asserted | By rule. Take all 31 companies, Co-Diagnostics included. Turn each growth rate into year-five sales as a multiple of year-zero sales. A company below my bear or above my bull counts there in full. One between two cases is shared between them, by distance. Nuvectra, which went bankrupt, counts as bear | This makes a winner match the bull's own growth. No cut for insurer cover: I checked one winner for it, not several, so I cannot support a cut. Co-Diagnostics sold 74.6 in 2020 and 0.6 in 2025 (SEC XBRL) |
| Medicare's rate from 2028 | Base: cut for certain in 2029. Bear: certain in 2028. Bull: never | A chance each year from 2028 that the group ends: bear 35%, base 15%, bull 5%. If it stays, $45,000 flat | The 2027 final rule keeps a service until claims are sufficient and sets no year limit. The three nerve or vessel stimulators placed in group 1580 have been reviewed about eight times (Barostim for 2025, 2026 and 2027; the phrenic device for 2024 to 2027; the vagus code for 2027) with no cut. In 2024 Medicare proposed moving two of them down to group 5465 and then dropped it. Heart PET scans stayed seven years and moved only when a group's cost matched. Eye stents moved after two. None cut in eight, with one added for caution, is about 10%. I use 15% because Medicare calls the group temporary, refuses a sixth level, and will have separate claims for 2028. $45,000.50 has been the rate for this group since 2024 |
| Lower rate, if cut | 35,072 in 2027 | Same | Unconfirmed. The Federal Register text shows the group (5465) but not the rate. The proposed rate was 35,413.65 |
| Hospital cost without the device | 7,500 | Same, marked weak | Medicare says its claims for this code mix in sleep-apnoea implants. No better figure exists yet |
| Bear: when the board sells | End of 2028 | End of 2027 | The final 2028 rate is published in November 2027, and by then a year of refusals has been seen |
| Sale multiple, bear | 1.0x | 0.6x | What Globus paid for Nevro, the only sale of a stalled nerve-stimulator maker I have. CVRx, with no buyer, trades at 0.2x; Pulmonx, Treace and Inspire at 1.4x to 1.9x |
| Year-five multiple, base | 3.8x | 3.4x | The middle of 15: my 14 listed peers plus Nevro at 0.6x |
| Year-five multiple, bull | 6.5x | 6.5x | The average of four nerve and artery implant deals, the loser included: Nevro 0.6x, Silk Road 6.4x, Axonics 9.3x, Nalu a little under 10x |
| Odds of a sale | Not stated | 11 of 31 were bought (35%). No takeover premium added | Shockwave, Inari, HeartWare, Zeltiq, Silk Road, Entellus, Antares, Nevro, Intersect and Apollo by larger companies, Eargo by a fund. Nuvectra, Biolase and Sientra went bankrupt |
| Price of new shares | 0.92 of today in base, 1.25 in bull | By rule: the case's own worth. It runs in even yearly steps from value today to the case's own share price in 2031, then to 2036 | I found no source for why buyers would pay more |
| Bull long-run margin | 22% | 20% | Dexcom in 2025, the only sourced figure I have (SEC XBRL) |
| Big idea: sales in 2036 | $2.2B, 55,000 implants | $1.5B, 40,000 implants | Must fit the pool. 40% growth a year from 1,389 gives 138,000 implants in all, against a pool of 173,000. The old figure needed 177,000 |
| Big idea: margin | 28% | 20% | Dexcom again |
| Big idea: my odds | 3% | 3% | One of 31, Dexcom, passed $1.5B within ten years. Inspire does not count: 881 over the last year, down from 912. Shockwave does not count: it was bought at 730 |
| Territory pace | Said "none for five quarters" | Same forecast, corrected text | $361,000 in Q2 2025 to $390,000 is up 8% in five quarters, about 6% a year. My base has patients per mature territory up 4.4% a year |
| Stricter test | Four groups | Three: patients, hiring and insurers together; Medicare; device price | The model itself says refusals cut referrals |

Not changed: territories added, approval rates by case, running costs, discount rate, weights of the two methods, size of the share sales. The review did not challenge them with evidence.

## Notes added after the run

- **No number in the table above changed after the run.** One reason was wrong and is corrected here. The Medicare record is not "eight reviews and no cut". I can source seven yearly reviews: Barostim for 2025 and 2026, the phrenic device for 2024 to 2027, and the vagus code for 2027. One was a cut of about $10,000, when the phrenic device went from group 1581 to 1580 in 2024 (88 FR 81645). One in seven is 14%, so 15% stands. The 2027 text does not name Barostim's group. The proposal to move two devices to 5465 was for 2025, not 2024. The prospectus says these groups normally last two to three years.
- **Odds the rule gave:** 40% / 26% / 34% (0.401, 0.255, 0.344). Bull growth is 41% a year and base 27%. Six of 31 companies grew as fast as the bull.
- **Share price path the rule gave:** the base sells at about $4.65 in 2027 and $7.78 in 2030, the bull at about $27 in 2027. In the bear I left the rule as written, though it uses the price path without a sale. Bear shares given to staff in 2027 are then priced below the sale value. This makes the bear a little too low.
- **Patent 9,522,274:** listed among pending extension requests at the US patent office (filed 25 October 2021). Not in its list of granted certificates, updated 8 September 2026. So there is no outcome yet. The request is for 1,359 days (Federal Register, 14 February 2024).
- **Sales confirmed as closed deals:** Shockwave, HeartWare, Zeltiq, Entellus, Antares, Silk Road, Nevro, Apollo, Eargo. Inari and Intersect were bought by Stryker and Medtronic.
- **The 2027 rate for group 5465, $35,071.57, stays unconfirmed.** The Federal Register text puts the rates in files behind a licence page, which I did not open.
