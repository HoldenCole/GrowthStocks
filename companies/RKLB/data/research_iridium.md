# Iridium Communications: research dossier (a segment inside Rocket Lab from 2026-12-17)

As of 2026-12-24. CIK 1418819. All dollar figures are US dollars.
Tags: **[R]** reported, **[G]** management guidance or projection, **[I]** my inference (the formula is given), **[S]** secondary source.
Machine-readable version: `processed/facts_iridium.csv`.

**How the data was read.** Filings were read through a page-reading tool that returns extracts, not full pages. Revenue lines were checked to sum to totals and quarters to full years; debt lines sum to the reported total. The proxy's free-cash-flow rows were read twice. Check exact wording against the filing before quoting it in a memo.

## Sources (short codes used below)

| Code | Document |
|---|---|
| PR3Q26 | https://www.sec.gov/Archives/edgar/data/1418819/000141881926000053/pressreleaseq32026.htm |
| PR2Q26 | https://www.sec.gov/Archives/edgar/data/1418819/000141881926000046/pressreleaseq22026.htm |
| PR1Q26 | https://www.sec.gov/Archives/edgar/data/1418819/000141881926000027/pressreleaseq12026.htm |
| PR4Q25 | https://www.sec.gov/Archives/edgar/data/1418819/000141881926000008/pressreleaseq42025.htm |
| PR3Q25 | https://www.sec.gov/Archives/edgar/data/1418819/000141881925000008/pressreleaseq32025.htm |
| PR2Q25 | https://www.sec.gov/Archives/edgar/data/1418819/000162828025035834/pressreleaseq22025.htm |
| PR4Q24 | https://www.sec.gov/Archives/edgar/data/1418819/000162828025005300/pressreleaseq42024.htm |
| 10Q3Q26 | https://www.sec.gov/Archives/edgar/data/1418819/000141881926000052/irdm-20260930.htm (full text: https://www.sec.gov/Archives/edgar/data/1418819/000141881926000052/0001418819-26-000052.txt) |
| 10K25 | https://www.sec.gov/Archives/edgar/data/1418819/000141881926000009/irdm-20251231.htm (full text: https://www.sec.gov/Archives/edgar/data/1418819/000141881926000009/0001418819-26-000009.txt; note tables R40-R75.htm in the same folder) |
| PROXY | https://www.sec.gov/Archives/edgar/data/1418819/000175392626001637/0001753926-26-001637.txt (DEFM14A, 2026-08-26; projections pp. 78-81, Evercore pp. 81-90, background pp. 64-73) |
| PROXY-SUP | https://www.sec.gov/Archives/edgar/data/1418819/000095010326014197/dp253526_8k.htm (extra Evercore inputs, 2026-09-18) |
| AIR-8K | https://www.sec.gov/Archives/edgar/data/1418819/000110465926081335/tm2619278d14_8k.htm |
| AIR-PR | https://www.sec.gov/Archives/edgar/data/1418819/000141881926000032/pressrelease-aireonannounc.htm |
| AMEND4 | https://www.sec.gov/Archives/edgar/data/1418819/000095010326013945/dp253331_8k.htm |
| CLOSE | https://www.sec.gov/Archives/edgar/data/1819994/000175392626002444/g086077_8k.htm (release: https://www.sec.gov/Archives/edgar/data/1819994/000175392626002444/g086077_ex99-1.htm) |
| EMSS19 | https://www.sec.gov/Archives/edgar/data/0001418819/000119312519245338/d803636d8k.htm |
| CALL4Q25 | https://filecache.investorroom.com/mr5ir_iridium/888/Transcript_IRDM%20Q4-25%20%282_12_26%29.pdf (2026-02-12) |
| CALL1Q26 | https://www.fool.com/earnings/call-transcripts/2026/04/23/iridium-irdm-q1-2026-earnings-call-transcript/ [S] |
| CALL3Q25 | https://www.fool.com/earnings/call-transcripts/2026/04/10/iridium-irdm-q3-2025-earnings-call-transcript/ [S] |
| CALL2Q25 | https://www.fool.com/earnings/call-transcripts/2026/04/10/iridium-irdm-q2-2025-earnings-call-transcript/ [S] |
| XBRL | https://data.sec.gov/api/xbrl/companyfacts/CIK0001418819.json (local: shared/data/raw/facts_IRDM.json) |

## The 10 facts that matter most for value

1. **Management's own long-range plan shows free cash flow falling from $529m in 2030 to -$21m in 2031**, then only $28m, $66m, $103m and $135m through 2035. The proxy says those years were added to cover spending on "expected constellation upgrades". The plan includes Aireon and assumes Iridium stays independent. [G] PROXY
2. That implies roughly **$3.0bn of constellation spending over 2031-35**. [I] Sum of OEBITDA less unlevered FCF for 2031-35 ($4,312m), less the 2030 ratio (219/748) applied to 2031-35 OEBITDA. Capex is not disclosed as such, and tax timing is mixed in.
3. **Evercore's stand-alone values all sit below the $54 price**: DCF $29.97-45.54, trading multiples $19.35-41.07, precedent deals $28.69-47.77. [R] PROXY
4. **Evercore's DCF depends on a normalised terminal-year FCF of about $584m, against $135m in the plan's last year.** My rebuild gives $28-44 a share, with about 64-73% of EV from the terminal value. [R] PROXY-SUP; [I] rebuild
5. **Growth had nearly stopped before Aireon.** Service revenue grew 5% in 2024 and 3% in 2025, and was guided to 0-2% for 2026. Counting Aireon in both periods, Q3 2026 total revenue **fell 1.4%** ($245.7m vs $249.3m). [R] 10Q3Q26; [I] percentage
6. **OEBITDA is flat to down.** It was $495.3m in 2025 and guided to $480-490m for 2026 without Aireon. Q3 2026 was $135.6m *including* Aireon, against $136.6m a year earlier. [R]/[G] PR3Q26, PR1Q26
7. **The EMSS airtime contract ($110.5m a year) has only a six-month extension to March 2027.** No successor contract was signed as of the Q3 10-Q. [R] 10Q3Q26
8. **The debt came with the company.** Gross debt was $2,159m at 2026-09-30. The $1,775m term loan stays in place after closing at SOFR + 2.50-3.00% (was 2.25%). The rate cap expired in November 2026, which adds about $23.3m a year of interest. [R]/[G] CLOSE, 10Q3Q26
9. **Q3 2026 net income of $106.9m is not a run-rate.** It includes a $103.9m non-cash gain on the old Aireon stake; pre-tax income was $5.2m. [R] PR3Q26
10. **Spectrum is what Rocket Lab paid for.** The preliminary allocation puts $3.32bn on spectrum (indefinite life, no amortisation) and $2.20bn on goodwill. Definite-lived intangibles add about $67.6m a year of amortisation. [R] PROXY

## MISSING

- **Capex by year in the 2031-35 plan, and any official cost estimate for the next constellation.** Checked: proxy, 10-K, four calls, Rocket Lab's June and August filings and the closing release.
- **Reason for the 2028 jump to $614m** in the first forecast's unlevered FCF. The proxy does not explain it. One possible cause is Aireon's $120m redemption obligation, which existed when that forecast excluded the purchase [I, unconfirmed].
- **Aireon's EBITDA for Q3 2026.** Not disclosed; an implied figure is given in section E.
- **Successor to the EMSS contract**: price, term and status after the March 2027 extension.
- **A new interest-rate hedge** after November 2026. The 10-Q says options were being evaluated.
- **Number of in-orbit spares.** Not found in the parts of the 10-K I could read.
- **Total Rocket Lab shares issued at close.** Not in either closing 8-K.
- **Q4 2026 results.** Not published. Iridium stopped giving guidance from 2026-07-22.
- **Whether the $183.4m Aireon seller loan has been repaid.** The closing 8-K does not mention it.
- **Remaining performance obligations.** I did not find a table in the note pages opened.
- **Analyst consensus for Iridium.** Not collected, since the stock has been delisted.

## A. Revenue by line

Iridium reports one segment, with no gross profit by line. [R] PR3Q26, PR2Q26, PR1Q26, PR4Q25, PR3Q25, PR4Q24. All lines were checked to sum to totals. $ thousands.

| Line | FY2023 | FY2024 | FY2025 |
|---|---|---|---|
| Voice and data | 219,242 | 226,197 | 232,237 |
| IoT data | 141,036 | 166,166 | 181,380 |
| Broadband | 57,878 | 56,095 | 50,720 |
| Hosted payload and other data | 60,298 | 60,160 | 61,586 |
| **Commercial service** | 478,454 | 508,618 | 525,923 |
| Government service (EMSS) | 106,000 | 106,296 | 108,035 |
| **Total service** | 584,454 | 614,914 | 633,958 |
| Equipment | 105,136 | 91,416 | 81,109 |
| Engineering and support: commercial | 11,050 | 7,307 | 7,597 |
| Engineering and support: government | 90,083 | 117,045 | 148,995 |
| **Total revenue** | 790,723 | 830,682 | 871,659 |
| **OEBITDA** (excludes SBC) | 463,095 | 470,576 | 495,330 |

| Line | 4Q24 | 1Q25 | 2Q25 | 3Q25 | 4Q25 | 1Q26 | 2Q26 | 3Q26 |
|---|---|---|---|---|---|---|---|---|
| Voice and data | 57,072 | 55,942 | 56,810 | 59,930 | 59,555 | 57,433 | 58,387 | 58,002 |
| IoT data | 41,407 | 43,856 | 44,741 | 46,707 | 46,077 | 45,966 | 47,071 | 48,669 |
| Broadband | 13,376 | 12,876 | 12,724 | 12,970 | 12,150 | 12,222 | 11,674 | 11,822 |
| Hosted payload and other | 15,410 | 14,868 | 14,545 | 18,726 | 13,446 | 14,783 | 16,571 | 41,432* |
| **Commercial service** | 127,265 | 127,542 | 128,820 | 138,333 | 131,228 | 130,404 | 133,703 | 159,925 |
| Government service | 26,750 | 26,750 | 26,750 | 26,910 | 27,625 | 27,625 | 27,625 | 27,573 |
| **Total service** | 154,015 | 154,292 | 155,570 | 165,243 | 158,853 | 158,029 | 161,328 | 187,498 |
| Equipment | 21,597 | 23,121 | 19,455 | 21,507 | 17,026 | 20,219 | 20,767 | 19,045 |
| Eng. and support: commercial | 2,903 | 1,638 | 2,404 | 1,852 | 1,704 | 1,344 | 1,689 | 317 |
| Eng. and support: government | 34,476 | 35,827 | 39,477 | 38,333 | 35,358 | 39,465 | 41,453 | 38,873 |
| **Total revenue** | 212,991 | 214,878 | 216,906 | 226,935 | 212,941 | 219,057 | 225,237 | 245,733 |
| **OEBITDA** | 117,107 | 122,118 | 121,313 | 136,587 | 115,312 | 116,341 | 119,107 | 135,621 |

*Includes $26.3m of Aireon revenue, consolidated from 2026-07-02 (10Q3Q26). Without it the line is about $15.1m [I].

## B. Drivers

**Subscribers (thousands, period end).** [R] same releases

| | FY23 | FY24 | 1Q25 | 2Q25 | 3Q25 | 4Q25 | 1Q26 | 2Q26 | 3Q26 |
|---|---|---|---|---|---|---|---|---|---|
| Commercial voice and data | 408 | 415 | 409 | 415 | 411 | 402 | 399 | 402 | 396 |
| Commercial IoT | 1,709 | 1,887 | 1,885 | 1,924 | 1,991 | 1,998 | 2,019 | 2,091 | 2,163 |
| Broadband | 16.7 | 16.6 | 16.3 | 16.3 | 16.3 | 16.1 | 16.1 | 16.0 | 16.0 |
| Government voice and data | 62 | 62 | 54 | 49 | 45 | 43 | 43 | 42 | 44 |
| Government IoT | 83 | 79 | 79 | 79 | 79 | 78 | 78 | 76 | 77 |
| **Total** | 2,279 | 2,460 | 2,443 | 2,483 | 2,542 | 2,537 | 2,555 | 2,627 | 2,696 |

**ARPU ($ per month, commercial).** [R]

| | FY23 | FY24 | FY25 | 4Q24 | 1Q25 | 2Q25 | 3Q25 | 4Q25 | 1Q26 | 2Q26 | 3Q26 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Voice and data | 45 | 46 | 47 | 45 | 45 | 46 | 48 | 49 | 48 | 49 | 48 |
| IoT | 7.45 | 7.70 | 7.78 | 7.29 | 7.75 | 7.83 | 7.95 | 7.70 | 7.63 | 7.64 | 7.63 |
| Broadband | 305 | 282 | 259 | 268 | 261 | 260 | 265 | 250 | 254 | 243 | 246 |

Government ARPU is not meaningful: EMSS is a fixed fee and does not move with subscribers or usage.

**What drives each line**
- **Voice**: price, not volume. A price rise in Q3 2025 lifted ARPU, and its benefit had run out by Q3 2026, when revenue fell 3%. (10K25, 10Q3Q26)
- **IoT**: subscribers up 9% but revenue up only 4% in Q3 2026. About 900,000 are low-ARPU personal devices. (PR3Q26, CALL3Q25)
- **Broadband**: ships now use Starlink-type terminals as the main link and Iridium as a cheaper backup. (CALL2Q25, 10Q3Q26)
- **PNT (timing and positioning)**: target of at least $100m a year by 2030. Revenue expected in 2025 slipped, and PNT revenue fell in Q3 2026. (CALL4Q25, CALL3Q25, 10Q3Q26)
- **NTN Direct (standards-based IoT and device-to-satellite)**: commercial service started 2026-11-17. Chips with Release 19 support are expected in 2027. [S] https://satnews.com/2026/11/18/iridium-activates-commercial-service-on-standards-based-nb-iot-direct-to-device-network/ ; CALL1Q26

**EMSS (Space Force airtime contract).** [R] EMSS19

| Contract year from 15 Sept | 2019/20 | 20/21 | 21/22 | 22/23 | 23/24 | 24/25 | 25/26 | Extension to March 2027 |
|---|---|---|---|---|---|---|---|---|
| Annual fee, $m | 100 | 103 | 106 | 106 | 106 | 107 | 110.5 | 110.5 (annualised) |

- Seven years, $738.5m in total. **There is no further step-up built in.**
- What replaced it: only the six-month option, exercised 2026-09-11 at the same rate. The company "expects" a renewal in 2027. (10Q3Q26)
- Ground-support work is separate and sits in engineering and support. It includes a five-year award of up to $85.8m from December 2025. [S] https://satellitetoday.com/government-military/2025/12/02/iridium-receives-space-force-award-up-to-85-8m-for-emss-upgrades/
- Iridium's share of a Space Development Agency ground programme is $240m over five years, from July 2024. This drove most of the growth in engineering revenue. (10K25)

## C. Guidance and projections

**Public guidance for 2026** (February, repeated in April; withdrawn 2026-07-22 because of the deal). [G] PR1Q26, CALL4Q25
- Service revenue flat to +2%. OEBITDA $480-490m, after a $17m reduction from paying bonuses wholly in cash. All before Aireon.
- Capex similar to 2025 ($100.3m), with about $90m used in the FCF bridge. Pro forma FCF $318m. Cumulative FCF for 2026-30 of $1.5-1.8bn.
- Cash taxes below $10m a year through 2027, reaching the full statutory rate in 2029.
- Equipment revenue normalises at $80-90m a year.

**Track record**
- 2025 service growth was guided to 5-7%, cut to 3-5% in July and about 3% in October. The actual was 3.1%. OEBITDA of $495.3m landed inside the original $490-500m. (PR4Q24, PR2Q25, PR3Q25, PR4Q25)
- The target of $1bn of service revenue in 2030, repeated in July 2025, was dropped in October 2025. (CALL3Q25; [S] https://isstracker.pl/en/news/iridium-rezygnuje-z-celu-1-miliarda-dolarow-przychodow-z-uslug-do-2030-roku-w-obliczu-rozwoju-spacex-w-zakresie-d2d,4b4y_H)

**Stand-alone projections in the proxy ($m).** [G] PROXY

First forecast, without Aireon:

| | 2026 | 2027 | 2028 | 2029 | 2030 |
|---|---|---|---|---|---|
| Revenue | 892 | 896 | 929 | 972 | 1,016 |
| Adjusted OEBITDA | 475 | 509 | 540 | 570 | 603 |
| Unlevered FCF | 383 | 430 | 614 | 415 | 427 |

Extended forecast, with Aireon (used by Evercore):

| | 2H26 | 2027 | 2028 | 2029 | 2030 | 2031 | 2032 | 2033 | 2034 | 2035 |
|---|---|---|---|---|---|---|---|---|---|---|
| Revenue | 505 | 1,039 | 1,099 | 1,167 | 1,242 | 1,323 | 1,405 | 1,466 | 1,531 | 1,594 |
| Adjusted OEBITDA | 269 | 577 | 633 | 687 | 748 | 814 | 880 | 928 | 977 | 1,024 |
| Unlevered FCF | 196 | 395 | 444 | 484 | 529 | (21) | 28 | 66 | 103 | 135 |

Points to weigh before using these:
- The first forecast's 2026 OEBITDA of $475m is **below** the public $480-490m guidance.
- Aireon adds $143m of revenue and $68m of OEBITDA in 2027 (difference between the tables). In public, management promised only "at least" $100m and $30m.
- Revenue grows about 6% a year in 2028-32 (about 4% after), against 3% in 2025 and about 1% pro forma so far in 2026. That is a sharp acceleration.
- To reach the 2H26 figures, Q4 2026 needs about $259m of revenue and $133m of OEBITDA. [I]

## D. Capital structure

**Debt at 2026-09-30** ($ thousands). [R] PR3Q26, 10Q3Q26, AIR-8K

| Item | Principal | Terms |
|---|---|---|
| Term loan | 1,774,721 | Due Sept 2030. SOFR + 2.25% to closing, 2.50-3.00% after. 0.75% floor. 1% a year amortisation resumes Q4 2026 |
| Revolver ($100m) | 50,000 | Due Sept 2028. $100m drawn 2026-07-01, half repaid in the quarter |
| Aireon seller loan | 183,361 | **New.** No interest. Due one year after 2026-07-02. Carried at 172,789 |
| Aireon term loan | 151,376 [I] | **Taken on.** Due Oct 2028. SOFR + 6.25%. Leverage limit 5.0x |
| **Gross debt** | **2,159,458** | The four lines sum exactly to the reported total |
| Net debt | 2,061,605 | 4.2x trailing OEBITDA (3.4x at year-end 2025) |

- The 10-Q's "$2,109.5m" excludes the revolver.
- **It is an interest-rate cap, not a swap.** $1.0bn notional, 1.436% strike on one-month SOFR, 0.31% annual premium, ending November 2026. It saved $17.0m in the first nine months of 2026. Its expiry adds about $23.3m a year, and each 25bp of SOFR then costs about $4.4m a year. (10Q3Q26)
- **After closing** the term loan carries a Rocket Lab USA guarantee and a 1% exit fee on repayments after the first anniversary. The deal does not count as a change of control. (AMEND4, CLOSE)
- The seller loan falls due on a change of control *as defined in the Iridium credit agreement*. Since that agreement was amended, the deal probably did not trigger it, so plan for about $183m of cash out around July 2027. [I] https://www.sec.gov/Archives/edgar/data/1418819/000110465926081335/tm2619278d14_ex10-1.htm
- The proxy's pro formas assumed Iridium's debt would be repaid with a $3.6bn bridge. **That did not happen**: the bridge was cancelled undrawn on 2026-09-15. Do not use the pro forma interest figures. (https://www.sec.gov/Archives/edgar/data/1819994/000181999426000074/rklb-20260930.htm)
- Equity before closing: 106.2m shares at 2026-10-13; 4.3m RSUs at 2026-09-30, which became Rocket Lab RSUs. (XBRL, 10Q3Q26, CLOSE)

## E. Aireon: what happened in Q3 2026

Iridium already owned 39.5% of Aireon, which tracks aircraft from space using receivers on Iridium's satellites. It bought the other 60.5% on **2026-07-02**. This explains the jumps in goodwill, intangibles, PP&E and debt.

| Question | Answer | Source |
|---|---|---|
| Price | $366.7m: $183.4m cash at closing, $183.4m seller loan due in a year | AIR-8K |
| Accounting value | $352.2m paid, plus $171.6m for the old stake, equals $523.8m | 10Q3Q26 |
| Debt taken on | $154.7m Aireon term loan, plus the $183.4m seller loan | 10Q3Q26 |
| Assets | PP&E $161.9m, intangibles $285.1m (customers $210.0m over 13 years, technology $69.6m over 10, name $5.5m over 4), goodwill $167.2m | 10Q3Q26 |
| Gain | $135.3m before tax, $31.4m tax, **$103.9m after tax**, booked below the pre-tax line. So 5.2 - 2.2 + 103.9 = 106.9 | 10Q3Q26, PR3Q26 |
| Investing cash flow | $179.8m for Aireon plus $27.4m capex equals $207.2m | 10Q3Q26, XBRL |
| Q3 revenue | $34.5m as a stand-alone business; **$26.3m** within hosted payload and other | 10Q3Q26 |
| Q3 net result | -$0.1m, before the gain | 10Q3Q26 |
| Q3 EBITDA | Not disclosed. **About $11.4m** = 26.3 revenue - 10.1 cost of services - 4.8 SG&A [I] | 10Q3Q26 |
| Annualised | About $105m revenue and $46m EBITDA on that basis [I]. Public guide: at least $100m and $30m [G] | AIR-PR |

- **Do not add the gross $34.5m.** Iridium used to earn about $32.7m a year ($8.2m a quarter) from Aireon in hosting, data and power fees. The gap between $34.5m and $26.3m is also $8.2m, which fits those fees now being internal [I]. (10K25)
- The $11.4m is therefore likely net of revenue Iridium lost, or partly offset by it. The filing does not say. Management's $30m is the safer base case.
- Without the $11.4m, Iridium's Q3 OEBITDA would be about $124m, down about 9% on the year. Of that fall, $4.5m is the bonus change, and last year's quarter had one-off PNT revenue. [I]

**Current liabilities of $337.3m at 2026-09-30.** [R] https://www.sec.gov/Archives/edgar/data/1418819/000141881926000052/R2.htm

| Item | $m |
|---|---|
| Aireon seller loan (carrying value) | 172.8 |
| Current part of the two term loans | 41.6 [I: 214.3 less 172.8] |
| Accrued expenses and other | 83.1 |
| Deferred revenue | 31.0 |
| Accounts payable | 8.8 |

**Pro forma growth, Aireon in both periods.** Q3: $245.7m vs $249.3m (-1.4%). Nine months: $733.8m vs $726.4m (+1.0%). [R] 10Q3Q26

Earlier deal: Satelles (now Iridium PNT), bought in 2024. Its terms were not collected here.

## F. Costs, capex, tax and constellation life

| $ thousands | FY23 | FY24 | FY25 | 4Q24 | 1Q25 | 2Q25 | 3Q25 | 4Q25 | 1Q26 | 2Q26 | 3Q26 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Capex | 73,487 | 69,890 | 100,300 | 24,268 | 24,546 | 20,710 | 21,535 | 33,489 | 29,955 | 21,836 | 27,447 |
| SBC | 57,455 | 63,457 | 51,579 | 12,431 | 11,748 | 19,089 | 13,155 | 7,587 | 11,382 | 17,359 | 20,231 |
| D&A | 320,000 | 203,127 | 210,207 | 51,447 | 51,667 | 52,837 | 52,975 | 52,728 | 53,741 | 53,863 | 62,094 |
| Cash taxes | 4,225 | 5,248 | 7,007 | 1,682 | 2,401 | 1,593 | 1,485 | 1,528 | 2,628 | 2,276 | 1,649 |

[R] releases above; XBRL (quarters derived from year-to-date figures); 10K25 R69.

- **SBC is excluded from OEBITDA.** From 2026 bonuses are paid in cash, which moves about $17m a year from SBC into OEBITDA costs. GAAP profit does not change. (CALL4Q25)
- **Transaction costs**: $36.3m in the first nine months of 2026, also excluded from OEBITDA. (PR3Q26)
- **Depreciation**: satellites are written off over 17.5 years, extended from 12.5 in Q4 2023. That is why D&A fell from $320m to $203m. Satellites in orbit had a net book value of $1,607m at year-end 2025. (10K25, R43, R74)
- **Life**: 66 operating satellites plus spares, no in-orbit insurance. Management says the fleet should last to about 2035 or longer. (10K25; https://www.sec.gov/Archives/edgar/data/1418819/000175392626001394/g085852_425.htm)

**Next constellation: the statements conflict**

| Source | What it says |
|---|---|
| 10K25 | Low capex expected "until at least 2031" |
| CEO, Feb 2026 (CALL4Q25) | Start no earlier than 2031, "a little bit of money" in 2031-32, ramping up to 2034-35 |
| CFO, early 2025 [S] https://ng.investing.com/news/transcripts/iridium-at-deutsche-bank-conference-strategic-growth-and-challenges-93CH-1806968 | "Significantly less" than the $3bn spent on the current fleet |
| CEO, Apr 2026 (CALL1Q26) | Ten times the capacity and maybe four times the satellites; bus and launch cost no greater than last time |
| **Proxy plan (Jun 2026)** | **FCF drops by $550m in 2031 straight away and stays low for five years** |
| Rocket Lab, Dec 2026 (closing release) | Will build in-house, up to 20 times more beams per satellite, and **accelerate** development. No cost given |

The plan in the proxy is more cautious than the public comments. If Rocket Lab accelerates, spending could start before 2031.

**Tax.** [R] 10K25 income tax note
- Deferred tax assets at 2025-12-31, already multiplied by the tax rate: federal NOLs and interest carryforwards $155.7m, state NOLs $50.7m ($32.6m reserved), R&D credits $45.3m, foreign tax credits $7.0m.
- The 2017 federal NOL expires in 2037. Later ones do not expire.
- Management valued the NOLs and credits at $244m in present value. (PROXY-SUP)
- The merger may trigger Section 382 limits on their use. (PROXY p. 32)
- Effective tax rate was 19.1% in 2025.

**Rocket Lab's preliminary purchase accounting** ($m, before Aireon, as of 2026-06-30). [R] PROXY
- Spectrum 3,315.5 (indefinite), technology 566.5 and customer relationships 447.4 (15 years each), goodwill 2,201.8, deferred tax liability 1,125.4.
- PP&E is allocated at book value, so there is little or no step-up in satellite depreciation. Final values may differ, and must now add Aireon.

## G. Customers and geography

- US government: $257.0m, 29% of 2025 revenue. (10K25)
- 2025 revenue by region: US $479.0m, Canada $84.1m, other $308.5m. (10K25 R75)
- **Lost customers and churn:**
  - No loss of a named major customer was found.
  - One large IoT customer changed its retail plans, which cut IoT subscribers in Q4 2024 and Q1 2025. The contract was fixed-price, so revenue did not change. It has since been renewed with growth. (PR4Q24, CALL4Q25)
  - Government voice and data users fell from 62,000 to 43,000 in 2025, with no revenue effect under the fixed fee. (PR4Q25)
  - Cuts to USAID funding cost some commercial voice users. (CALL2Q25)

## H. Why Iridium holders sold

| Date (2026) | Event | Price |
|---|---|---|
| 1 Apr | Last close before Amazon-Globalstar reports | $28.52 |
| 15 Apr | Rocket Lab's first offer, all stock | $42.50 |
| 2 Jun | Party A, all cash | $41.00-45.00 |
| 3 Jun | Rocket Lab's second offer | $52.00 ($15 cash) |
| 23 Jun | Agreed | $54.00 ($27 cash, $27 stock) |
| 26 Jun | Last close before signing | $43.52 |
| 17 Dec | Closed | $27.00 cash plus 0.4000 Rocket Lab shares |

[R] PROXY, CLOSE

- Ten other parties were approached. Only Party A made a rival bid.
- $54 was an 89% premium to the 1 April price and 24% to the last close.
- The ratio settled at 0.4000, the collar's limit, which applies when Rocket Lab's average price is $67.50 or less. **Holders therefore received $54 or less**, depending on that average.
- The board cited the risks of its stand-alone plan, half the price in cash, and the lack of a comparable bid.

**Evercore's inputs.** [R] PROXY, PROXY-SUP

| Method | Range | Per share |
|---|---|---|
| 2026E EBITDA multiple | 8.0-12.0x | $19.35-38.54 |
| 2027E EBITDA multiple | 7.5-11.5x | $20.17-41.07 |
| Precedent deals, trailing EBITDA | 10.0-14.0x | $28.69-47.77 |
| DCF, 9-10% WACC, 2.5-3.5% growth | - | $29.97-45.54 |

- Inputs: net debt $2,102m, 110.5m diluted shares, trailing OEBITDA $527m.
- Price paid at $54: **15.3x trailing and 14.0x 2027E** OEBITDA. [I]
- Peer 2026E multiples: Viasat 8.8x, SES 6.5x, Eutelsat 5.9x, Gogo 6.2x, Space42 10.1x, Iridium 13.0x.

## I. Competition and spectrum

- **Iridium's spectrum**: 8.725 MHz of global L-band, of which 7.775 MHz is exclusive and 0.95 MHz is shared with Globalstar. In April 2026 the FCC threw out SpaceX's requests to use the band, and also Iridium's own request for more. https://docs.fcc.gov/public/attachments/DA-26-398A1.txt
- **SpaceX / EchoStar**: a purchase worth about $17bn, approved by the FCC on 2026-05-12, gives Starlink its own spectrum for phones. [S] https://www.telecompetitor.com/fcc-approves-att-and-starlink-purchases-of-echostar-spectrum/ Iridium's CEO expects an effect "as early as the latter years of this decade". (CALL3Q25)
- **Amazon / Globalstar / Apple**: Amazon agreed in April 2026 to pay $90 a share. Amazon will serve iPhone and Apple Watch, and plans to start deploying its own device-to-satellite system in 2028. https://press.aboutamazon.com/2026/4/amazon-to-acquire-globalstar-and-Expand-Amazon-Leo-Satellite-Network
- **AST SpaceMobile**: Iridium's CEO says AST lacks global spectrum and relies on Ligado in North America. This is a rival's view. (CALL4Q25)
- **Where it already hurts**: maritime broadband. Voice and personal IoT are the next most exposed. Safety services, aviation and government are better protected. [I]
- **What it means for spectrum value**: 8.7 MHz is small beside SpaceX's 50 MHz of S-band. Its worth lies in being global, clear and hard to copy, not in bandwidth.

## J. Bull and bear

**Bull**
- Recurring service revenue, about $400m a year of operating cash flow (2025), and low capex until 2031.
- Cash taxes stay small through 2027.
- Rocket Lab could build and launch replacements at cost, which attacks the largest item in the plan.
- Deals for Globalstar and EchoStar show how scarce this kind of spectrum is.
- NTN Direct is live, and Aireon and PNT give growth outside voice.

**Bear**
- Service growth fell from 9% (2023) to 5%, 3%, then a 0-2% guide. Pro forma revenue is shrinking.
- The internal plan needs growth to double and still shows almost no free cash flow in 2031-35.
- Free cash flow through 2030 of $1.5-1.8bn, before new needs, is less than the $2.2bn of gross debt.
- EMSS ($110.5m a year) has no signed successor.
- Better-funded rivals may arrive later this decade, before a new Iridium fleet exists.

## K. Dates to watch

| When | What |
|---|---|
| Early 2027 | Rocket Lab's first results with Iridium: purchase accounting, hedge, new guidance |
| By about early March 2027 | Audited accounts and pro formas for Iridium, due within 71 days after the closing 8-K deadline (CLOSE) |
| March 2027 | EMSS extension ends |
| About 2 July 2027 | $183.4m Aireon seller loan falls due |
| 2027 | Chips for NTN Direct; Amazon-Globalstar closing expected |
| 2028 | Amazon starts deploying its device-to-satellite system; Aireon term loan and revolver mature |
| 2029 | Iridium becomes a full cash taxpayer |
| Sept 2030 | About $1.72bn term loan balloon |
| 2031 | Constellation spending begins in management's plan |

## L. Unit economics

- OEBITDA margin: 57% in 2025, 53% in Q2 2026, 55% in Q3 2026. [I from section A]
- Revenue per added user is falling at the edge: IoT earns $7.63 a month, against $48 for voice and $246 for broadband.
- FCF bridge for 2026 before Aireon ($m): OEBITDA 485, less interest 82, capex 90, cash tax 6, plus working capital 11, equals 318. [G] CALL4Q25

## Modelling notes

1. **Split hosted payload and other** into Aireon (about $26m a quarter) and the rest (about $15m in Q3 2026).
2. **Remove the $103.9m gain** and the $36.3m of deal costs from any base period.
3. **Consolidate from 2026-12-17 only.** Rocket Lab's Q4 2026 has about two weeks of Iridium.
4. **Do not cap a 2030 cash flow** at a normal multiple. Model the 2031-35 spending explicitly.
5. **Rebuilding interest**: $1.775bn at SOFR + 2.50-3.00%, unhedged unless a new cap is confirmed.
6. **OEBITDA is before SBC.** Do not mix it with Rocket Lab's own adjusted EBITDA without checking definitions.
