# AMBQ: skeptic's review, 25 December 2026

Reviewed: build of 24 December 2026 (price $49.21; bear $8.05, base $26.62, bull $66.67; weighted $26.13; fair value $30.18 with the big idea; start range top $35.60). Effects are my own reruns of the model through `sensitivity.py`, one change at a time. "Weighted" leaves the big idea out. "Top" is the top of the start range. The signal turns to Watch when the top reaches $39.37.

## Objections, most serious first

1. **JUDGMENT, too high. The base exit is four times what the base's own cash flows support.** Base sheet row 258 (FY32 to FY36) plus D268 has a present value of $178M. Moved to the end of FY31 that is about $308M, or 1.0x FY31 sales. The exit uses 4.0x ($1,216M) for a business with a 0.5% operating margin that year. The memo admits the two-times gap per share but not this. Cash hides it: most of the $16.31 is cash. The peers earn far more (NXP 34%, Microchip 22%) than the 12% this case ever assumes. Fix: 3.0x in the base. Base $24.01, weighted $24.83, top $33.72.

2. **JUDGMENT, slightly too low. Neither 35/50/15 nor 25/50/25 fits a wider record.** The nine names are hand-picked. I took every filer in SEC XBRL frames with chip code SIC 3674 whose sales first showed at $80M to $220M in 2009 to 2020: 65 names, 41 after I removed solar, equipment, foundry and optical firms by name (my sorting; code and tags miss some, and many start in the 2009 slump).
   - Grew about 32% a year or more: 5 of 41, about 12%. InvenSense, MaxLinear (partly bought) and Mellanox did it over five years. Spreadtrum and NetLogic grew faster but left the data after two or three years.
   - Ended lower than they started: 10 of 41, about 24%. Shrank as fast as my reading of the bear (12% a year): 3 of 41.
   - Left the data within five years: 17 of 41. I did not check why each left, but it suggests the 15% odds of a sale are not too high.
   So 15% bull holds and 25% bull does not. 35% is heavy for a bear that halves sales, even with four customers at 79%. Fix: 25/60/15. Weighted $27.99, top $37.85, still Avoid.

3. **ERROR (undisclosed assumption), too high. The bull needs over half of the world's watches, bands and rings.** `ChipsAndPrice` row 48: 43% in FY31 and 54% in FY36, though Apple, Huawei, Xiaomi and others use their own chips. The memo states only the base share (31%). The bull also has Whoop buying 22M chips a year against about 2.8M bands shipped now. Fix: disclose and cut. Chip growth four points a year slower gives bull $56.35, weighted $24.58, top $33.79.

4. **JUDGMENT, too low. The near-term base is timid.** FY27 is $189M, below the lowest of five analysts ($195.9M). FY28 is $220M, below the lowest of three ($250.0M). Q4 2026 annualised is already $179M, so the base adds 6% to the current rate in a year management calls "another year of strong growth". Q1 2027 is flat on Q4. The memo compares only with the average. Fix: say so, and move FY27 to about $196M to $201M. At consensus in both years: base $31.75, weighted $28.70, top $38.44. With 25/60/15 as well: top $41.25 and **Watch**. With 3.0x as well: top $38.66 and Avoid.

5. **ERROR of process, too high. Costs were cut because of the result.** Summary A46 says R&D and SG&A growth was cut to about 3% a year "because the first version never earned a profit while the long-run margin assumed one". That reason works in one direction only, which the brief forbids. It also says "bull costs trimmed late" with no reason and no earlier bull value. Evidence points the other way: operating cost on the company's measure rose from $13.2M to $22.8M in a year, and Atomiq still has to launch. The memo mentions none of these changes. Fix: justify from evidence, record the earlier bull value, disclose in the memo. At 6% a year: base $24.96, top $34.80.

6. **JUDGMENT, too high. The base ignores its own Whoop warning.** `StockCheck` finds 4.1 chips per band, yet the base slips only 10% and 5%, then sales rise from $31M to $54M. That builds in a mismatch for ten years. Fix: give the run-down a stated chance in the base. Full run-down: base $22.96, weighted $24.30.

7. **ERROR, direction: more risk. Customer names are far firmer than the memo says.** The January 2026 prospectus names Garmin, Google and Whoop as the Q3 2025 customers above 10%. The Q2 2026 10-Q note gives 28.9%, 24.4% and 24.2%, then says "these same three end customers" were 32.7%, 11.5% and 38.1% a year earlier. That order fixes the mapping. The Q3 10-Q says the 2025 top three are among the 2026 top four, and the nine-month dollars tie. Only the 18% for nine months of 2025 is called "confidential". So "the customer is not Whoop" is close to ruled out, and the puzzle is more serious. Fix: rewrite the caveat and `StockCheck` row 19.

8. **ERROR, no value effect. "One in nine (InvenSense) grew as fast as my bull case for five years" is wrong.** The dossier's own table has MaxLinear from $71.9M (2011) to $387.8M (2016), 40% a year. It bought Entropic in 2015 (2014 sales $191.6M). Fix: "two of nine, one by buying a company as large as itself".

9. **ERROR against the guide, too high. The big idea overlaps the bull.** The engine takes the 4% evenly from all cases, but the idea is the bull going further. Its wearable volume (40% of 226M, about 90M chips) is even below the bull's 111M in FY36. Fix: take the 4% from the bull. Fair value $28.56, top about $33.4.

10. **ERROR, small, too low. The bear buyer pays less than that case's market price.** At end FY28 the sale is worth about $13.15 a share, while the price path has $18.70. The guide forbids this. With $266M of cash, a sale also beats holding ($10.55 against $5.56), so a 50% sale chance is harsh. Fix: lower the path, or raise the odds. Always sold: bear $10.55, weighted $27.01.

11. **ERROR, no value effect. `Guidance` F13 shows FY26 profit per share of -$0.55.** The formula adds only Q4 depreciation ($1.80M) and not the year's $7.14M. The right figure is about -$0.35, better than consensus (-$0.43), not worse.

12. **PRESENTATION. Insider facts need two additions.** I read the chief executive's November Form 4: 104,821 shares with no plan footnote is right, and the plan box is ticked for other rows. But all came from options exercised at $12.60, and direct holdings were 443,900 shares before and after. The memo omits both. `research.md` still says most checked sales ran under plans, which contradicts the memo's 74%.

13. **PRESENTATION. Source slips.** Whoop's 0.7M bands are not on the page `StockCheck` cites; they are on magica.com, quoting Omdia. The exit note says fast growers trade at "12 to 48x sales"; 48 is a gross profit multiple, sales is 34. MaxLinear is left out of the nine peers without being mentioned, yet is used to support the bull multiple.

14. **PRESENTATION. The price ladder is weaker than described.** The analyst's "1.5x to 2x" was about content uplift and "a pricing premium in a similar ballpark". The finance chief answered in general terms and gave no number. The $2.67 is a teardown estimate, not a price paid; a second search showed the same figure, still not the original page. The damage is limited: base $24.71 to $28.86 across the range.

## Checked and sound

- Q3 sales, margins, cash of $363.5M, customer and country shares, Q4 guidance: tie to the 10-Q note and release.
- No debt tag in XBRL. Lease liabilities are $4.4M; other long-term liabilities are $1.0M and counted.
- Capex: investing outflow of $7.685M against licences of $6.281M. The fix for untagged plant spending is right.
- Share count: unvested units are not counted twice.
- Peer median of 8.9x gross profit recomputes. Without the two companies under offer it is 7.9x, or 3.9x sales.
- Break-even on the company's measure (late 2028, or end 2027 with interest) matches rows 169 and 175.
- The sell triggers do not fire in the base case.

Not verified: original teardown, original Omdia data, the third-quarter call, current energy tests, insider forms other than the one above.

## Strongest argument against the verdict

Sales doubled, every guide collected was beaten, and rivals are being bought. Accept analysts' sales and kinder bear odds, and this is a Watch, not an Avoid.

## Would I sign it

**Yes if** items 3, 5, 7, 8, 9, 10 and 11 are fixed and the memo says the signal is close to Watch. Avoid holds: the errors run both ways, and my own mix (25/60/15, consensus sales, 3.0x) gives a top of $38.66, before item 9 lowers it. That is only $0.71 short of Watch.
