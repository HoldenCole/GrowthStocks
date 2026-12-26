# ST Pharm spot check, 26 December 2026

Key inputs, compared with the text of the filings, which I opened again on 26 December 2026. Billions of won unless marked. "Q3" is the [Q3 2026 report](https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20261116001993). "Deck" is the [Q3 2026 results deck](https://www.stpharm.co.kr/ko/ir/ir-materials/download/1988).

| Input | Filing | Model | Where | Match |
|---|---|---|---|---|
| Sales, nine months 2026 | 273.023 | 273.023 | Q3, sales table | Yes |
| Sales, 2025 and 2024 | 331.681 and 273.751 | same | Q3, summary of accounts | Yes |
| Operating profit, nine months | 45.529 | 45.529 | Q3, summary of accounts | Yes |
| Operating profit, 2025 and 2024 | 54.933 and 27.693 | same | Q3, summary of accounts | Yes |
| Cash | 78.421 | 78.421 | Q3, balance sheet | Yes. The 53.452 of funds is added |
| Customer bills | 50.947 | 50.947, plus 1.558 of contract assets | Q3, balance sheet | Yes |
| Stock | 211.464 | 211.464 | Q3, balance sheet | Yes |
| Plant and equipment | 355.837 | 355.837, land of 59.900 taken out | Q3, balance sheet and plant table | Yes |
| Land, Sihwa and Banwol | 17.855 and 42.045 | 59.900 | Q3, plant table | Yes |
| Other current liabilities | 88.633, from 33.434 | same | Q3, balance sheet | Yes |
| Bank loans | 30.372 | 30.372 | Q3, balance sheet | Yes |
| Convertible bond, book value | 17.836 | 17.836 | Q3, balance sheet | Yes |
| Convertible bond, shares and price | 270,568 at 79,648 won | same | Q3, securities section | Yes |
| Shares issued | 20,876,638 | 20.876638M | Q3, share section | Yes |
| Cash from operations, nine months | 115.359 | 115.359 | Q3, cash flow | Yes |
| Plant and equipment bought | 25.167 | 25.167 | Q3, cash flow | Yes |
| Rise in other current liabilities, stock built, bills paid in | 53.464, 47.544, 44.494 | same (CashBridge) | Q3, note 17 | Yes |
| Tax rate, nine months | 24.14% | 24%, my forecast 22% | Q3, note 16 | Yes |
| Stock pay, nine months | 1.542 | 1.542 | Q3, note 15 | Yes |
| Plant in use | 77.7% (875 of 1,308 days) | 77.7% | Q3, plant table | Yes. Days alone give 66.9% |
| Orders still open | $305.3M and CHF 16.8M | same | Q3, order table | Yes |
| Largest five customers | 27.73, 18.40, 9.91, 8.68, 4.59% | same | Q3, sales section | Yes |

History: five full years and nine quarters rebuild to the printed totals (tab HistTies).

**Not from a filing.** These are my estimates, marked so on Inputs: which drug each order belongs to, the kidney drug's ingredient sales and the odds that ST Pharm supplies it, the price path, the split of cost into fixed and moving parts, the cost of phase 2, and the split of stock pay between the second and third quarter.

**Second calculation.** `independent_check.py` works out the three cases again without the engine. It reads the case inputs from the workbook and has the opening balances typed in. The gap is 5 won in the bear, 42 in the base and 159 in the bull, or 0.15% at most. The cash-flow part of it is now traced. After 2036 growth fades to its long-run rate in eleven steps in the engine and in ten in my check. With eleven steps the cash-flow gap is zero. The check found one real fault earlier, a double count of the bond's shares, now fixed.

**The bond in the bear.** It is paid back in cash in 2027, and its 270,568 shares now come out of the count in the same year. This was a known small bias in the first version. It was worth 45 won on the weighted value.

**Tax credits.** The [2025 report](https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20260602000343), tax note, lists unused credits of 7.513 at the end of 2025. The model counts them as 34.150 of old losses at a 22% tax rate. The rest of the 14.771 tax asset on the Q3 2026 balance sheet is timing and is left out.

**Left out.** The dividend of 500 won a share (about 10.4 a year) is not taken off the 2031 cash. The holder would have received it instead, so the effect on value is small.
