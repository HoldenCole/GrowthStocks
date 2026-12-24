# FRVO spot check: key inputs against the source

Sources were opened again on 2026-12-24. Dollar values in millions unless shown. XBRL means the SEC company facts file (https://data.sec.gov/api/xbrl/companyfacts/CIK0001853868.json, filing 0001628280-26-072482). Web pages were read through a web reader that answers questions about the page, so wording may differ slightly from the filing.

| # | Input | In the model | In the source | Match | Source |
|---|---|---|---|---|---|
| 1 | Cash, 30 Sep 2026 | 1,916.477 | $1,916,477,000 | Yes | XBRL |
| 2 | Total assets, 30 Sep 2026 | 3,638.547 | $3,638,547,000 | Yes | XBRL |
| 3 | Debt, net of costs, 30 Sep 2026 | 18.686 + 282.923 = 301.609 | $301,609,000 | Yes | XBRL |
| 4 | Unpaid building bills | 163.765 | $163,765,000 | Yes | XBRL |
| 5 | Outside owners' stakes | 106.408 + 113.045 = 219.453 | $219,453,000 | Yes | XBRL |
| 6 | Capital spending, Q3 2026 | 256.744 | $656,022,000 for nine months less $399,278,000 for six = $256,744,000 | Yes | XBRL |
| 7 | Shares, 5 Nov 2026 | 287.225439 Class A; 7.795412 Class B | 287,225,439; 7,795,412 | Yes | [10-Q cover](https://www.sec.gov/Archives/edgar/data/1853868/000162828026072482/R1.htm) |
| 8 | Federal loan, first part | 1,750 of cost + 158 of interest | About $1.75B of cost and $158M of interest | Yes | [8-K, 16 Dec 2026](https://www.sec.gov/Archives/edgar/data/1853868/000162828026079475/frvo-20261216.htm) |
| 9 | Federal loan, cover and margin | 1.40x; 0.525% | 1.40x on the cautious output case; about 52.5 basis points over Treasuries | Yes | Same 8-K |
| 10 | Google contract | 396 MW, 15 years, first unit due Q3 2028 | Four 99 MW units, 15 years, from Q3 2028; price not disclosed | Yes | [8-K, 26 Aug 2026](https://www.sec.gov/Archives/edgar/data/1853868/000162828026059707/frvo-20260826.htm) |
| 11 | Build cost target | $5,500 per kW, before my own additions | $5,500 target; about $7,000 for blocks 1 to 3 | Yes | [Q3 release](https://www.sec.gov/Archives/edgar/data/1853868/000162828026071911/exhibit991earningsrelease1.htm) |
| 12 | Q4 2026 spending | 461.9 in the base case | Guidance of $450M to $500M | In range | Same release |
| 13 | Ormat size and 2026 EBITDA | 1,358 MW; 645 | 1,358 MW; $640M to $650M | Yes (middle) | Ormat Q3 2026 release, linked on the ValuePerMW tab |
| 14 | Ormat's own unfinished plants | 1,093.232 | $1,093,232 thousand, construction in process | Yes | Same Ormat release |
| 15 | Company spending plan behind the land and test well estimate | about 135 outside Cape | About $1.2B over 12 months, of which $125.0M for Cape Phase I and $940.0M for Phase II. The $135M is what is left; the split between new land and signed plants is not given | Yes for the total, my estimate for the half I use | Fervo prospectus draft (link in the `devx` row of the Inputs tab) |
| 16 | Interest inside the company's cost figures | Not in the $5,500 target (assumed) | The $514.3M moved into service for block 1 includes "capitalized interest and financing costs". Nothing says whether the target does | Open question | Same Q3 release |
| 17 | Typical cost of money for power plants | Used as a comparison only | 60% debt at 8% and 40% equity at 12%, 7.7% after tax | Yes | [Lazard](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf) |

**Not checked again.** Options (30.196M) and share awards (2.860M) come from the dossier. The stock pay page I opened lists grants, not the totals. The $2.43 option price dates from May. The Nevada contract price ($107) and the state's monthly pilot record were not opened again for this check.

**Corrections made to the earlier draft.** Balance sheets for March and June 2026 were added. Interest while building was missing from the Google blocks and is now in. The federal loan in the BlockReturns tab now equals cost plus interest ($1,908M). Google's agreement does not contain the words take-or-pay in the filing I read; only the trade press uses them, so the memo does not.
