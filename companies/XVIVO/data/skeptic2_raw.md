# XVIVO second independent review: raw notes

## Part 1. My own value, written before opening the model, memo, review, results, strict, scorecard or multiple inputs

Written 2026-12-26 01:36 UTC. Price SEK 191.20 (23 Dec 2026).

**Not fully blind.** The task text had already told me the formula multiples (5.4 and 7.4), the 4.1 middle, the word at stake, and the year-five operating margins (about 15% and 27%). I set my own numbers from research.md, the Q3 2026 report and the Q3 call, but I cannot unsee those.

Sources opened: research.md, raw comps and FDA times, first rows of facts.csv; [Q3 2026 report](https://storage.mfn.se/da3d67d3-b4cf-49c1-b30a-7bfd45510b92/xvivo-interim-report-jul-sep-2026.pdf) (22 Oct 2026); [Q3 call](https://stockanalysis.com/quote/sto/XVIVO/transcripts/645265-q3-2026) (22 Oct 2026); [company news feed](https://mfn.se/a/xvivo-perfusion) (latest item 3 Dec 2026, new finance chief). All opened 26 Dec 2026.

Method: sales by product in 2031, a multiple of sales a buyer would pay, plus cash, divided by shares, brought back five years at 11% a year. 2026 sales about SEK 988M.

| 2031, SEK M | Bear | Base | Bull |
|---|---|---|---|
| Odds | 30% | 45% | 25% |
| Cold lung fluid | 270 | 300 | 330 |
| Largest US lung customer | 20 | 45 | 70 |
| Other lung testing | 290 | 440 | 750 |
| Heart, outside US | 150 | 310 | 480 |
| Heart, US (after odds of approval) | 60 | 215 | 600 |
| Liver | 215 | 330 | 430 |
| Kidney | 140 | 210 | 270 |
| Services | 45 | 85 | 120 |
| **Sales** | **1,190** | **1,935** | **3,050** |
| Growth a year from 2026 | 4% | 14% | 25% |
| Gross margin | 71% | 69% | 69% |
| Operating margin | 5% | 16% | 25% |
| Sales multiple | 2.4 | 4.3 | 6.0 |
| Cash added by 2031 | 30 | 600 | 1,350 |
| Shares, M | 33.0 | 32.4 | 32.4 |
| Value in 2031, SEK a share | 93 | 281 | 612 |
| **Value today, SEK a share** | **55** | **167** | **363** |

**My value: SEK 183 a share. Range 55 to 363.** At 9% it is 200, at 10% 191, at 12% 175. With all multiples 20% lower 149, 20% higher 216. My word from this alone: fair price, Watch. The multiple moves it most.

## Part 2. After opening the model and the rules

Written 2026-12-26 01:41 UTC. model.py read at 01:36 UTC, version of 01:26:45 UTC, md5 859c7470. All runs were on a copy. It gave back the published 46 / 175 / 401. I ran about 45 variants. My own mix in the first table was chosen after I had seen earlier runs, so it is a view, not a blind test.

**Would I sign it: yes, Start buying, but thin. About 60% sure.** My blind value was 183, the model's is 181. I had written "fair price, Watch" from it. That was my own feel. Put through the house rule, my blind numbers give a start range of 141 to 219, so Start buying.

| Run (price 191.20) | Base / bull multiple | Weighted | Start range | Word |
|---|---|---|---|---|
| As published | 5.4 / 7.4 | 181 | 162 to 216 | Start |
| **New-share fix only (what I would publish)** | 5.4 / 7.4 | 179 | **161 to 214** | **Start** |
| Base at 4.1, bull kept | 4.1 / 7.4 | 171 | 152 to 203 | Start |
| All multiples 12% lower | 4.8 / 6.5 | 168 | 149 to 198 | Start |
| My own mix: 12% lower, bull margin 25%, share fix | 4.8 / 6.4 | 164 | 145 to 194 | Start, by 1% |
| Base 4.1 and bull 6.3, bear 2.6 | 4.1 / 6.3 | 161 | 142 to 189 | Watch, by 1% |
| All multiples 25% lower | 4.1 / 5.5 | 153 | 135 to 179 | Watch |
| Own named peers | 3.1 / 6.1 | 154 | 135 to 180 | Watch |
| Base margin 12%, bull 22%, formula follows | 5.2 / 6.8 | 166 | 149 to 199 | Start |

### 1. Is 5.4 or 4.1 right?

Between them, near 4.8. I used the study's own rows (scratch folder calib, 1,864 rows; device makers = industry codes 3841 to 3845 and 3851).

| Rows like base in 2031 | Rows / companies | Middle | Against the formula |
|---|---|---|---|
| Growth 10 to 20% last year only, gross margin over 60%, operating margin 10 to 20% (close to the modeler's cut) | 23 / 17 | 4.1 | 0.80 |
| Same idea, but growth weighted as the rule says | 36 / 21 | 4.9 | 1.02 |
| Device makers only, same cut | 21 / 12 | 4.9 | 1.13 |
| Device makers, a bit wider, sales under US$400M | 25 / 12 | 3.7 | 0.76 |
| All fields, same, sales under US$400M | 43 / 23 | 4.2 | 0.76 |
| All device makers, sales under US$500M, gross margin over 60% | 319 / 72 | 5.4 | 0.97 |

- The 4.1 group looks only at last year's growth. The rule counts next year for two thirds. On the rule's own growth the middle is 4.9.
- But small companies like base did sell lower, near 4. That group is small, and I looked at it after the fact. Across all small high-margin device makers the formula fits.
- Today's device makers in raw/comps sell at 0.9 times the formula. The Nordic niche ones are above it: CellaVision 1.3, Vitrolife 1.5, Bonesupport 1.3. Ambu is 0.9. So being Swedish and small is no reason for a cut.
- The modeler's own-peer figure (3.1) is the odd one out. It puts 18.5 times EBITDA, from peers with margins mostly of 18% to 42%, on a company at 17%. The peers with margins of 13% to 18% that grow faster sell at 23 to 59 times (Ambu 23, TransMedics 29, Penumbra 59). At 29 times, base is 4.9 times sales. Penumbra was left out for its thin margin, which is what makes it like XVIVO.
- **Error in the memo and review:** "at 4.1 the weighted value is 175 and the top 207". That leaves the buyer's price path at 5.4. Redrawn, as sensitivity.py does, it is **171 and 203**. The word does not change.
- Base alone must fall to 2.9 for Watch. All three 2031 multiples must fall about 17% together.

### 2. Margins

- **Gross margin 70%: sound.** Last 12 months 71%. Products without services 75% ([Q3 call](https://stockanalysis.com/quote/sto/XVIVO/transcripts/645265-q3-2026), 22 Oct 2026).
- **Base operating margin 14.7%: fair, a little kind.** Own record 11%, 11%, 12.7%. TransMedics and Penumbra 12%, Ambu 13%, Vitrolife 19%. At 12%, with the formula following: -4 on value, -5 on the top.
- **Bull 26.7%: kind.** Above CellaVision (23%), LeMaitre (26%) and Bonesupport (25%). In the study's rows, companies that began at 5% to 18% and grew 20% a year or more had a middle of 9% and an upper quartile of 28% five years on (7 rows only). At 22%: -10 on value, -11 on the top.
- **The formula was fitted on US accounts, which expense development.** On that basis base is 13.2% and bull 25%. The multiples become 5.3 and 7.2: -3 on value, -4 on the top.

### 3. Is the bear too harsh?

No. The record's 0.77 is for companies that earn money. XVIVO earns only because it puts development on the balance sheet. The memo itself says -37M with all of it expensed. Under US rules it sits with the loss-makers: 0.67 for sales over US$100M, 0.31 under, and its sales are right at that line. The bear's 0.52 lies between. If it were set at about 0.73, the top would be 224; with the small loss-maker factor 209. Start both ways.

**The chance of losing half is therefore not "about 9%".** By row it is 9% (earner), 19% (larger loss-maker) or 33% (small). Show 9% to 33%, or about 20%.

### 4. New shares create value in the bear and base

The guide says to sell at the lower of the market path and the case's own worth. Bear sells 657M in 2028 at 117 a share, against its own worth near 58. Base sells at 235 against about 212. Fixed: bear 46 to 43.5, weighted 181 to 179, top 216 to 214.

**Already done while I worked.** At 01:41:57 UTC the live model (01:39:52, md5 6a6f0514) and results.json had this fix: 42 / 174 / 401, weighted 179, start 160 to 214, buy more 122 to 160. My own estimate agrees. Memo, review and strict.json were still the old ones.

### 5. Facts, checked at source on 26 December 2026

- [Q3 report](https://storage.mfn.se/da3d67d3-b4cf-49c1-b30a-7bfd45510b92/xvivo-interim-report-jul-sep-2026.pdf) (22 Oct 2026): sales 252.6M, organic +32%, operating profit 28.0M, cash 313.2M, loans and leases 120.6M, 31,499,470 shares, lung 154.9M, heart 21.8M, liver 40.1M, kidney 22.0M. The 8.5M lease entry and about 10M of stocking are there. All match.
- Heart in Europe: approved August 2026, new centres from December. US file received September 2026. Management aims for late 2027. All match.
- TransMedics: Q3 sales US$203M, +41%; its cold box may be cleared in 2027 ([call](https://stockanalysis.com/stocks/tmdx/transcripts/723973-q3-2026)). Matches.
- [Company feed](https://mfn.se/a/xvivo-perfusion): nothing after 3 December 2026 (new finance chief).
- **Too harsh in the memo:** "the line has not grown for three quarters" (lung testing). The Q3 report says summer is slower for warm lung work. Against the same quarter of 2025, clean lung testing rose about 45% (67.5M against 46.7M, by the modeler's own split).
- **Kind:** the dollar is held at 10.51, the [Riksbank](https://api.riksbank.se/swea/v1/Observations/SEKUSDPMI/2026-12-01/2026-12-23) rate of 23 December. The 2026 average is 9.57. At 2026 averages the value is 164 and the top 196: still Start, by 2%. The house rule asks for the latest rate, so it stays, but the memo should say this near the top.

### 6. News in the next twelve months

| Date | News | Effect |
|---|---|---|
| 28 Jan 2027 | Fourth quarter. Consensus 256M, model 241M | Small. Tests lung testing after the stock build |
| 22 Apr, 14 Jul, 21 Oct 2027 | Reports. First paid hearts in Europe | Half the heart share abroad: top 184, Watch |
| H1 2027 | US liver filing | Never launches: value 165, top 196, still Start |
| 2027, no date | Largest customer opens its own lung service | Gone after 2027: top 206. Never leaves: top 242 |
| 2027, no date | TransMedics' cold box cleared | Heart prices 25% lower: top 189, Watch |
| August 2027 to 2028 | US heart decision. Fastest past review was 351 days, the middle 512 | No US heart at all: top 183, Watch |

**No event.json.** The word is Start buying, and the rule asks for one only when a dated event could lift a Watch.

### 7. Fix before it is shown, by effect on the top of the range

1. **JUDGMENT, about -11 (value -10).** Bull operating margin 27% is above every close peer. Give a reason, or use 22% to 25% (-4 to -11).
2. **ERROR, -4 on a stated figure.** The 4.1 test is 171 / 203, not 175 / 207. In memo, review.
3. **JUDGMENT, -4.** Put the formula's operating margin on the US basis, or say it was not done.
4. **ERROR, -2 (value -2). Fixed in the model.** The text is not yet: money raised by the bear (657M) and base (592M), bear end at 52% of the price, top 216, the change table, strict.json.
5. **PRESENTATION, 0.** Chance of losing half: 9% to 33%, not 9%.
6. **PRESENTATION, 0.** Say summer is slow for lung testing, and that clean sales rose about 45% on the year. Say on page one that the 2026 average dollar would take 20 off the top.
7. **PRESENTATION, 0.** The own-peer test leaves out the thin-margin peers. With them it is near 4.9, and the word is Start buying.

Fixes 1, 3 and 4 together still leave Start buying (top 200 with a bull margin of 22%, 207 with 25%). Strongest argument against: the price is above the weighted value, and a 17% cut to all 2031 multiples, less after the fixes, gives Watch.
