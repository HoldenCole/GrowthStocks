# Screen for new ideas

**Start with [frontier/README.md](frontier/README.md).** The steps below describe the first screen. It required $25M of revenue and leaned towards established companies, so it was replaced by a frontier search with no revenue test: 2,799 companies in `universe.csv`, business descriptions tagged by theme in `frontier_tagged.csv`, then seven studies in `frontier/`. MDA and AeroVironment were dropped and sit in `parked/`.

## The first screen (superseded)

Run 24 December 2026 on StockAnalysis industry, statistics and overview pages (US-listed, including Canadian and other cross-listings). These pages update during the day, so market caps may be a few hours newer than the 23 December closes used in the company models.

**Step 1, universe.** 1,732 companies in 22 industries tied to the themes (space, gene editing and genetic medicine, new defense technology) or next to them (life-science tools, diagnostics, sensors, chips, batteries, critical materials, nuclear fuel). File: `universe.csv`. Each industry page lists at most 500 names; the biotechnology list is therefore cut off at the small end.

**Step 2, size.** Market cap $300M to $10B and at least $25M of trailing revenue: 552 pass. Statistics were downloaded for the 405 of these in 16 theme industries. File: `screened.csv`.

**Step 3, growth and margin.** Trailing revenue growth of 20% or more, or forecast growth of 20% or more a year; gross margin of 20% or more: 161 pass.

**Step 4, judgment.** From those I kept companies where (a) the product is in a theme on your list or directly next to it, (b) revenue could plausibly be several times larger in ten years, (c) there is a reason the company and not only the industry wins, and (d) the price is not already far beyond any peer. One gene-editing name that fails the revenue test (Beam) was added by hand because the revenue test is the wrong filter for that theme.

**Known weaknesses.** A numeric screen misses turnarounds and pre-revenue companies. Trailing growth includes acquisitions. Recent listings have short histories. StockAnalysis figures are secondary; anything that reaches a full model gets rebuilt from filings.
