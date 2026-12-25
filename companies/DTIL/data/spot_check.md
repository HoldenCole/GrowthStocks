# DTIL spot check, 2026-12-24

Key inputs, read back from the finished workbook and compared with the source. I reopened each source for this check unless the last column says otherwise. US$ millions unless stated. All match, allowing for rounding.

| Input | In the model | In the source | Source |
|---|---|---|---|
| Share price, 24 Dec 2026 (US$) | 7.52 | 7.52 | shared/data/raw/px_DTIL.json |
| Common shares after the sale (m) | 38.170796 | 27,935,719 on 29 Oct 2026 + 10,235,077 sold | 10-Q cover (from facts.csv) and prospectus 424B5, 5 Nov 2026 |
| Pre-funded warrants (m), strike | 5.893964 at $0.000005 | 5,893,964 at $0.000005 | 424B5, 5 Nov 2026 |
| Offering price (US$) and net proceeds | 7.75; 116.5 | $7.75; "approximately $116.5 million" | 424B5 |
| Stock units (m) | 3.028292 | 2,899,866 + 128,426 = 3,028,292 | 424B5 |
| Warrants (m), strikes (US$) | 6.1075 at 7.25; 2.5 at 20 | 6,107,500 at $7.25; 2,500,000 at $20.00 | 10-Q, 30 Sep 2026, note 5 |
| Warrants, average strike (US$), check | 10.95 | $10.95 on 8,607,500 | 424B5 |
| Options (m), average strike (US$) | 0.146113 at 151.40 | 15,549 at $264.61; 35,626 at $191.74; 94,938 at $117.73 | 424B5 |
| Cash, 30 Sep 2026 | 108.18, with about 0.15 of small stakes | 81.698 + 26.336 restricted = 108.034 | 10-Q |
| Loan, carrying value and principal | 22.424; 22.5 | 22,424 thousand; $22.5 million | 10-Q, balance sheet and note 3 |
| Loan rate | 5.69% | "effective interest rate was 5.69%" | 10-Q, note 3 |
| Loan due | 31 Dec 2029 | "from June 30, 2027, to December 31, 2029" | 8-K, 10 Jun 2026 |
| Owed to Servier | 10.0 | "contingent liabilities of $10.0 million" | 10-Q, note 4 |
| R&D and G&A, 3Q26 | 12.745; 7.683 | 12,745; 7,683 thousand | 10-Q and XBRL |
| Net loss, 3Q26 | -7.586 | (7,586) thousand | 10-Q and XBRL |
| Cash used in operations, nine months | 40.51 | (40,511) thousand | XBRL |
| Spending on hepatitis B and the muscle drug, 3Q26 | 3.013; 3.537 | 3,013; 3,537 thousand | 10-Q |
| Hibsago cure rates and limit | 19% to 20%; 23%; 3,000 | 127/650 and 106/570; 151/650 and 132/570; at or below 3,000 IU/mL | US label, DailyMed |
| Hibsago price | GBP 100,000 US, 50,000 Japan | "about GBP 50,000 in Japan, just over GBP 100,000 in the U.S." | GSK 3Q26 call transcript |
| People treated, US and Japan | 120,000 each | "120,000 treated"; "120,000 are treated" | same |
| Verve price | 940, or 1,210 with later payment | $10.50 cash and up to $3.00 a share. The totals are my sum on about 89.6m shares | Tender offer release |
| Safety counts by dose | see the Safety tab | read by eye from the slide picture | Investor deck, Nov 2026, slide 29 |
| August 2025 serious event | see the Safety tab | "transient infusion-related serious adverse event that led to dose interruption at minute two" | Release, 6 Aug 2025 |

## Added in the revision, 24 December 2026

| Input | In the model | In the source | Source |
|---|---|---|---|
| 89bio, by Roche | 2,400; 3,500 | $14.50 cash, up to $6.00 more. "approximately US$2.4 billion", "up to US$3.5 billion" | Roche release, 18 Sep 2025 |
| Akero, by Novo | 4,700; 5,200 | $54 cash, up to $6 more. $4.7 billion and up to $0.5 billion | Novo release, 9 Oct 2025 |
| Efimosfermin, by GSK | 1,200; 2,000 | "$1.2 billion upfront", up to $800 million more | GSK 6-K, May 2025 |
| Bluejay, by Mirum | 620; 820 | $250 million cash, $370 million stock, up to $200 million more | Mirum 8-K, 8 Dec 2025 |
| Cidara, by Merck | 9,200 | $221.50 a share, "approximately $9.2 billion" | Merck release, 14 Nov 2025 |
| MYR, by Gilead (EUR) | 1,150; 1,450 | EUR 1.15 billion, up to EUR 300 million more | Gilead release, 10 Dec 2020 |
| Brelovitug sales and odds | 665; 70% | "about 70% probability of success", "around $665 million" | Morgan Stanley, by MT Newswires |
| Pegozafermin sales | 2,100 | "about $2.1 billion in peak annual sales" | RBC, in BioPharma Dive |
| 89bio cash, 30 June 2025 | 561.2 | $561.2 million | Release of 7 Aug 2025 (search result) |
| Vir's hepatitis B pair | 4% and 10% cured, no partner | 2 of 51 and 3 of 30. "will not move forward without a global development and commercialization partner" | Vir release, 9 May 2025 |
| Korean drug prices | about two thirds | 64.8% of the OECD average for 222 drugs, adjusted for buying power | Korea's HIRA, slides of 25 Feb 2019 |
| Success rates by step | 55.2, 31.4, 65.3, 94.1; 47.7, 92.0; 19.3 | same | BIO report, 2011 to 2020 |
| TG and Imugene milestones left | 288.6; 198.0 | up to $288.6 million; up to $206.0 million including $8.0 million received | 10-Q, 30 Sep 2026; 10-K 2025 |
| August 2025 event, company's words | see the Safety tab | "quickly resolved within minutes of ceasing the infusion, and the patient is doing well"; "not dose-related or dose-limiting" | Release, 6 Aug 2025 |
| "Evaluable" | 28 days of data from the first dose | "Evaluable patients defined as those who have 28 days of data from initial dose" | Deck, slides 17 and 18 |

## The big idea, decided 25 December 2026 before the rerun

| Input | Before | Now | Why |
|---|---|---|---|
| The big idea | 1% odds, $4,500M of sales in 2040, worth $50.77 today | Left out | It must be worth clearly more than the bull case with the drug approved. That is worth $50.70, so the idea is the same size. It is also the same future: this drug, for hepatitis B, used widely |

I looked in the dossier for a larger idea with a source behind it. There is none.

- **Hepatitis B forecasts are not larger.** GSK hopes for over GBP 2bn a year from Hibsago. GlobalData sees a $3.2bn market in 2034. My bull case already peaks at $3.5bn of worldwide sales in 2037, or about $2.8bn in today's money.
- **Gilead's hepatitis C cures are larger, but do not fit.** They sold $19.1bn in 2015. They cured nearly everyone, and sales fell 81% in three years. Nobody has yet stopped pills on Precision's drug, and my bull case cures 45%. I have no source for what share of Gilead's sales to use, so any figure would be my own choice.
- **Other liver diseases** were in the old story with no sales figure and no source.

I knew before the rerun that leaving it out lowers both ranges and could end Watch on price alone. That is not a reason to keep it. No other input changes.

## Second calculation

`independent_check.py` works out the value in plain Python from `inputs.py`, without the workbook. It gives the same value in all three cases to within $0.002. The workbook tests this on its Checks tab.

## Not confirmed on this pass

- **Loan exit fee, $0.225M.** The page I reopened does not show it. The figure comes from facts.csv. It is worth less than one cent a share.
- **GSK call.** The transcript is a third party's. It gives patients "treated" and does not say with which drug.
- **Published values of a cure and the Japan forecast** come from facts.csv. I did not reopen them.

- **Cidara's cash and sales range, and Assembly's search for a partner,** come from press reports. The page on Assembly refused to open, so that line rests on a search result.
- **The trial costs left at Bluejay, 89bio and Cidara** are my guess.
- **Medians.** The deck gives a mean and a range for HBsAg, not a median.

## Not in any source I found

The size, control group and pill-stop rules of Phase 2. The royalty owed to Acuitas. The cost of a Phase 3 trial. Why the August 2025 event is not on slide 29. A Phase 1 patient off pills.
