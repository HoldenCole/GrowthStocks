# Extra research rules for companies outside the US feed

Read with RESEARCH_SPEC.md. Same sections A to L, same outputs, same rules. These add to it.

1. **Primary sources** are the company's own annual, half-year and quarterly reports, prospectus, results slides and announcements, in the local language as well as English, plus the local exchange or regulator's filing site. Try the site's plain file links. If a site refuses, use another source; do not get round it.
2. **`data/processed/accounts.csv`**: columns `period,period_end,line,value_<currency>,source_url,page`. All three full statements for the last 4 to 5 fiscal years and every quarter or half-year published (at least the last 8 quarters if they exist), line by line as reported, signs as printed. Say which periods are audited and under which accounting standard. Working examples: `companies/ONWD`, `companies/PRIUA`, `companies/SLX`.
3. **`data/processed/accounts_checks.csv`**: every balance sheet balances, cash movement ties to the change in cash, quarters add up to the year. List what does not and why.
4. **Shares**: every issue since listing with date, price, number and discount. All options, warrants (with any moving strike price), convertible bonds (with any reset price) and preferred shares outstanding, with counts, strikes and expiry. South Korean and Japanese small companies use these a lot.
5. **Trading**: average daily value, trading unit, price limits, whether foreigners can buy, holdings above 5%, lock-ups with dates.
6. **Money**: state the currency on every figure. Do not convert. If the accounts and the share price use different currencies, say so at the top.
7. **Raw files** go in `companies/T/data/raw/`. Before saving, check that no home address, birth date, personal phone or signature of a private person sits in a file under 1 MB that will be shared; leave such a file out and cite its link instead. The repository is public.

For a medicine or device also collect: trial design (size, control, blinding, main measure, dates, enrolment), every result with its numbers and who published it, regulator status, published approval rates for that stage and field with source, patients who could really use it by country, prices and sales of the closest existing treatments, sales in years 1 to 10 of comparable launches including failures, partner terms (upfront, milestones, royalty rate, who pays for trials), patent expiry, and prices paid for similar companies.
