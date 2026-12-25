# Ten key inputs checked against filings

Checked again on 24 December 2026 by opening each page. Amounts in US$ millions unless stated. The 10-Q is accession 0001193125-26-444455.

| # | Input | In the model | In the filing | Source |
|---|---|---|---|---|
| 1 | Cash and marketable securities, 30 Sep 2026 | 1,043.9 | 213.267 + 830.606 = 1,043.873 | [Balance sheet](https://www.sec.gov/Archives/edgar/data/1745999/000119312526444455/R2.htm) |
| 2 | Loan, carrying value | 100.4 | 100.364 | Same page |
| 3 | Total liabilities | 316.4 | 316.398 | Same page; also XBRL company facts |
| 4 | Research cost, 3Q26 | 110.1 | 110.110 | [XBRL company facts](https://data.sec.gov/api/xbrl/companyfacts/CIK0001745999.json) |
| 5 | Net loss, first nine months of 2026 | -351.4 | -351.401 | Same file |
| 6 | Cash used in operations, first nine months of 2026 | -305.4 | -305.357 | Same file |
| 7 | Common shares, 21 Dec 2026 | 104.598695m | 104,598,695 | [S-3ASR](https://www.sec.gov/Archives/edgar/data/1745999/000119312526508549/d193165ds3asr.htm) |
| 8 | Options | 8.206874m at $39.19 and 4.525745m at $27.18 | 12,732,619 at $34.92, of which 8,206,874 exercisable at $39.19 | [Awards note](https://www.sec.gov/Archives/edgar/data/1745999/000119312526444455/R19.htm). The $27.18 is my arithmetic from those two lines |
| 9 | Unvested stock units | 3.825844m | 3,825,844; 81.6 of cost not yet booked | Same page |
| 10 | Loan: rate, due date, minimum cash | 10.6%; 24 Feb 2033; 40, then 80, then 125 | Effective rate 10.6%; February 24, 2033; $40, $80 and $125 million, if market value is below $1.75 billion | [Debt note](https://www.sec.gov/Archives/edgar/data/1745999/000119312526444455/R22.htm) |

Runway guidance was checked too. The [third-quarter release](https://www.sec.gov/Archives/edgar/data/0001745999/000119312526444454/beam-ex99_1.htm) says cash lasts "into mid-2029" with "an additional $200 million expected to be drawn". My base case without share sales runs out in the first half of 2029.

## Added 25 December 2026: new alpha-1 patients

| Input | In the model | In the source | Source |
|---|---|---|---|
| New US patients a year, net of deaths | 150 / 300 / 600 | Medicare plasma users: 1,542 (2020), 1,645 (2023), 1,638 (2025) | [Medicare yearly file](https://data.cms.gov/data-api/v1/dataset/76a714ad-3a2c-43ac-b76d-9dadf8f7d890/data?filter[HCPCS_Cd]=J0256) |
| Same, from a test lab | 675 finds a year in base, before deaths | 515,480 tested from 2003 to 2017, 0.4% severe; more than 100,000 tests a year by 2017, so about 400 finds | [US National Detection Program](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7168939/) |
| Patients already found | 10,000 / 12,500 / 15,000 | 10,000 to 15,000 | [Beam at UBS](https://stockanalysis.com/stocks/beam/transcripts/796968-ubs-global-biopharma-conference-2026/) |

Sums and reasons: `data/new_patients.md`.

## Adjustments to reported history

- **Restricted cash** (6.7) is moved from cash to other assets, so the cash line ties to the filing's cash and securities.
- **Loan interest in 2026** is added to both interest cost and interest income. The filing nets the two. The split of 3.7 between the second quarter (2.7) and first quarter (1.0) is mine.
- **Interest income** includes changes in the value of holdings and, in the fourth quarter of 2025, the gain on the sale of Orbital. That is why 2025 shows a small net loss.
- **2023 net income** includes an item from a company accounted for by the equity method.
- **2025 interim equity** differs a little from the first filings, because an accounting rule change (ASU 2025-07) restated those quarters.
- Fourth quarters are the full year less nine months.
