# Growth stock research

Small and mid caps that could be much bigger in 5 to 10 years, and what they are worth today.
Start with `summary.md`, then open any `companies/TICKER/writeup.docx`.

| Where | What |
|---|---|
| `summary.xlsx`, `summary.md` | All companies side by side, ranks, shared risks |
| `companies/TICKER/writeup.docx` | Memo with the verdict (5 to 8 pages) |
| `companies/TICKER/model.xlsx` | Three linked statements, three scenarios, DCF, reverse DCF, peers, checks. Blue = input, black = formula, green = link to another tab |
| `companies/TICKER/catalysts.md`, `technicals.md` | Dated events; chart levels for entry timing |
| `companies/TICKER/review.md` | What a skeptical reader attacked and what I did about it |
| `companies/TICKER/data/` | `raw` downloads, `processed` figures with source and date, `research.md` |
| `screen/` | New ideas: criteria, full list, one-page summaries |
| `shared/` | Market data, model engine, scripts, guides |
| `shared/risk_map.json` | Which stocks share which risk. Edit it by hand; the dashboard and summary both read it |
| `shared/strict/` | The stricter test: what a stock is worth if unrelated good things do not all arrive together |

## Dashboard

`dashboard/index.html` is the front page of the project: ranking, signals, chart readings and a full page per stock. It opens from disk too, but needs the other files in the folder beside it.

- **Live page:** the private Claude artifact "Frontier stocks" (slug `2904d5c8-f93c-4b96-a0a5-41ba140fb4dd`). A scheduled task refreshes it on weekdays at 17:41 New York time. The live page's `history.csv` is the master copy of the signal history: copy it to `dashboard/history.csv` before updating by hand.
- **Update it:** `python3 shared/scripts/update.py` (prices, filings, ranks, signals), then `node shared/tests/dashboard.js`.
- **Add a company:** put it in `shared/scripts/universe.py`, give it a theme in `shared/dashboard_rules.json`, and finish its folder, including `about.json` (country, what it does, how it earns, why it could be big: this opens its page). It joins at the next update. Without `review.md` it shows as a draft and never gives a buy signal.
- **Countries:** only companies run from the US, Australia, Europe, Japan or South Korea. None from China. The list is in `shared/dashboard_rules.json`.
- **Remove a company:** it leaves by itself when it breaks a rule in `shared/dashboard_rules.json`. To drop one by hand, add it under `manual` with a reason. No files are deleted.
- **Stricter test:** any stock on Watch or closer needs `strict.json`. Rerun `shared/strict/` after rebuilding its model; nothing does this by itself.
- **Ranges and values** change only when a model is rebuilt. The daily update moves prices, signals, ranks and chart readings.

## Change an assumption
Open `model.xlsx`, edit a blue cell on **Inputs**, and pick the case shown in the statements with the selector. Values for all three cases update at once.
To keep your change when data is refreshed, save the file, then run the refresh below: it copies your edited inputs into `inputs_override.json` first.

## Refresh prices and check for new quarters
```bash
python shared/scripts/refresh.py
```
It pulls prices, filings data and rates, flags any company that has reported a new quarter, rebuilds every workbook, chart and memo number, and updates `summary.xlsx`.
A new quarter still needs judgment: update the driver inputs, dated events and memo text. Numbers typed into memo text (contract sizes, dates, quotes from filings) do not update by themselves; numbers that come from the model do.

Needs Python 3 with openpyxl, pandas, python-docx and matplotlib, plus LibreOffice for recalculation.

## Limits
- Figures come from SEC and ASX filings where possible. Items from call transcripts, news or data sites are labelled secondary in `research.md`.
- `www.sec.gov` blocks scripted downloads, so filing text was read page by page and some long filings were cut off. Anything not found is marked MISSING.
- This is research, not personal financial advice.
