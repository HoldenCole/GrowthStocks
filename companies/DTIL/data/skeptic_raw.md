# DTIL skeptic review, 24 December 2026

Reruns use a scratch copy of `independent_check.py`. As filed: weighted value $4.39, top of start range $5.36, Watch from $6.70. "High" means the filed value is too high.

1. **JUDGMENT. The verdict rule is not fully applied.** MODEL_GUIDE allows Watch when "a dated event" could move the range up to the price. The memo says a Phase 2 win gives a range of $7.41 to $16.34, which holds today's $8.00. It never says why that is not a Watch. Fix: argue it. Good reasons exist: 30% odds, no firm date for the cure test (my reading: end of 2028), and 67% of outcomes under $2.

2. **ERROR. The sell trigger fires in the base case.** "Sell if the virus returns in most of the first ten people who stop pills." Base cures 30% (`cure`), so seven of ten relapse when the drug works as modelled. Chance of six or more relapses: 85%, and 50% even in bull. No value effect. Fix: for example, sell if nine or more of the first ten relapse, or if control is under 20% in 20 or more people.

3. **JUDGMENT. Buyer price ignores market size, in opposite directions.** Deals tab, value of the drug to a buyer against the price paid: bear -$95M against $400M, base $468M against $820M, bull $2,458M against $1,210M. The memo admits the weakness but does not size it. Buyer at 60% of case value and licence at 25%: $0.50 / $2.62 / $14.89, weighted $3.98. Buyer at 100%: $4.97. High in bear and base, low in bull. Fix: tie `bp` and `wk` to `bnv` and show both.

4. **ERROR. "My base uses the same pace" as Japan's forecast is not true.** 5,600 of 120,000 is 4.7% of everyone on pills. The model applies 4.7% to the 75% who qualify, so 3.5%. Bull is 1.36 times Japan's pace, not "not quite double". Low. Dividing `up_` by 0.75 in all cases: weighted $4.66, top $5.67. All of it falls in bull.

5. **JUDGMENT. Prices after a win come from deals made before one.** Verve was bought at Phase 1b, and the model pays the same for the drug before and after the result. The four-in-13 odds are not from Phase 2 winners either. Capstan and Kelonia count in the odds, but their prices are dropped. Later-stage liver deals are missing: Roche paid $2.4bn for 89bio and Novo about $4.7bn for Akero (both Phase 3, a bigger market, and winners only). Low. Post-win price 1.5 times: $4.98. Fix: add post-Phase 2 deals, with those that found no buyer.

6. **ERROR (omission). The August 2025 event is told one-sidedly.** The release also says "transient", "quickly resolved within minutes", the patient "is doing well", and the safety committee "deemed the event not dose-related or dose-limiting". The memo leaves out all of this. It also says the slide "does not explain", but slide 30 limits its no-SAE claim to the "current infusion protocol", and slides 17 and 18 define evaluable as 28 days of data. Fix: add these facts. Keep the point that the event is absent from the table.

7. **ERROR. "Certain success" is understated.** Making approval certain leaves bear at $2.45 and base at $7.52, because base still licenses for $200M a drug its own sheet then values at $1,024M. If buyer (60%) and licence (25%) prices respond, the weighted value is about $10.30, not $9.11. The claim that certain Phase 3 and approval "does not even reach Watch" rests on the same fixed prices. Fix: let both prices move with the odds.

8. **JUDGMENT. Patient counts are the lowest in every market, and one source is hidden.** The memo shows 250,000 and 120,000 for the US. The peer-reviewed Polaris count, 144,000, is in research.md but not in the memo. South Korea and Taiwan (361,000 treated) are left out. Low. Polaris counts: $4.72. Korea and Taiwan alone: $4.83.

9. **JUDGMENT. Partner income is 15% of the value with no derivation.** It is worth $0.68 of $4.39 (PV $42M base, $123M bull), from Phase 1 partners. High. Half as much: $4.05. Fix: build it from milestones times published Phase 1 odds, less Servier's share.

10. **ERROR. The licence route has no costs.** After a win with no buyer, holders get all the cash, with no closing cost. After a failure they get 60% less $18M. High by $0.10. After a failure the muscle drug and partner income also carry no overhead. Fix: same treatment on both routes.

11. **ERROR, small. Better odds lower a case.** Certain good muscle biopsies cut bear from $0.71 to $0.65 (WhatIf), because bear pays for a trial it values at nothing. Under $0.03 weighted. Fix: stop the spending there.

12. **PRESENTATION. "That is the real opening" is too strong.** 4,203 is a mean across a range of 178 to 34,489, and the deck gives no median. The typical patient may be under Hibsago's limit of 3,000.

13. **PRESENTATION. The range moves two things.** NTLA, BEAM and CRSP move only the discount rate. DTIL also moves deal prices. Rate only gives $4.46 / $4.85 / $5.35, so the signal is the same. The memo should say it differs.

**Tested and passed**
- *Filings opened.* 10-Q: cash $81.698M plus $26.336M restricted, loan, 27,935,719 shares, warrants, no old pre-funded left, R&D and G&A. 424B5: $116.5M net, no underwriter option. GSK call. Japan's ministry file (5,600; JPY 39.8bn). August 2025 release. I could not open the paper behind the 30% cure figure.
- *Thin proof is not counted twice in a way that matters.* Weighted Phase 2 odds are 30.6% against 38.4%. Published rates in every case give $4.22, lower than the filed value.
- *Cash.* About $80M at the end of 2028 without new shares fits the 3Q26 burn.
- *Phase 3 cost* ($220M, paid by new shares or a buyer) and the share price path are reasonable. No share sales changes the value by $0.06.
- *Workbook.* No formula errors, no failed checks.

**Together.** Polaris counts, the pace fix, half the partner income, and buyer at 60% and licence at 25% of case value: weighted $5.01, top $6.07. Watch would start at $7.59. That is still Avoid at $8.00, but Watch at the 24 December close of $7.52. The main case against the verdict: the value sits in an 18% bull case, and each point of bull odds adds about $0.11.

**Would I sign it: yes, if** items 2, 4, 6, 7 and 10 are fixed, item 1 is argued, and the memo says Avoid is close to Watch. The stock is not a buy on any single fix I tested.
