# CRSP catalysts, next 12 to 24 months

Dates marked (est.) are my estimate from past patterns. Sources are in `data/research.md` sections I and K.

| When | Event | Good outcome | Bad outcome | What it changes in the model |
|---|---|---|---|---|
| Any day to early 2027 | CTX611 Phase 2 in knee surgery | Fewer clots than enoxaparin at two doses, no extra bleeding | No better than enoxaparin | `fxi_p1`. Good takes base from 45% to about 60%. Bad takes it near 10% |
| Around year-end 2026 | Beam files risto-cel in the US | Delay or a request for more data | Priority review, launch in 2027 | `cg_init`. A 2027 launch moves weight from base to bear |
| Feb 2027 (est.) | 4Q26 results; Vertex 2027 guidance | Casgevy above $110M in the quarter; CRSP charge below $38M | Below $90M, or fewer than 100 new starts | `cg_q4`, `cg_init`, `cg_fix` |
| 1Q 2027 | Milvexian trial in atrial fibrillation | Fewer strokes than, or as few as, current drugs | Fails, as it did in secondary stroke prevention | `fxi_pop`, `fxi_p2`. A second failure would leave CTX611 with small uses only |
| 10 Mar 2027 | FDA date, Intellia lonvo-z | First approval of an edit made inside the body | Rejection or a strict liver warning | `c310_p3`, `c460_p3`, `c340_p3` |
| 1H 2027 | FDA talks on CTX611, CTX310 and zugo-cel | One-year endpoint for CTX310; single-arm trial for lymphoma | Long outcome trials required | `c310_p3c`, `fxi_p3c`, launch years |
| 2 May 2027 | FDA date, plozasiran in severe high triglycerides | Delay | Approval with pancreatitis data in the label | `c310_pen`, `c310_price` |
| 2027 | First CTX340 and CTX460 data | Deep effect with clean liver tests | Liver enzyme rises | `c340_p1`, `c460_p1`, and CTX310 by association |
| 2027 | Up to three Phase 3 starts | A partner shares the cost | All three funded alone | `p3c` inputs, `eq_raise` |
| No date | Amgen's OCEAN(a) outcome trial | Lower Lp(a) cuts heart attacks | Neutral, like pelacarsen | `lpa_p1`. Neutral takes it to zero |
| From 6 Mar 2029 | Company may call the notes above about $99.53 a share | Notes convert, $600M of debt goes | n/a | `conv_cv` |
| 1 Mar 2031 | $600M of notes due | Price above $76.56 | Repaid in cash | Already in the model |

## What would break the thesis

I am negative on the price, so the thesis breaks if:

1. Casgevy passes $200M in a quarter while programme cost stays near $200M. That points to a peak near $3B and to my bull case.
2. A large company pays more than $500M upfront for CTX310, CTX611 rights or zugo-cel. That would show buyers value the pipeline well above my figures.
3. Someone buys the whole company. A buyer who drops the overhead could justify much more than I can, as the rNPV tab shows.
