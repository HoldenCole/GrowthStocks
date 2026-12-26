# PKSHA Technology Inc. (Tokyo 3993): research dossier

As of 25 December 2026. Money is in yen. The year ends on 30 September, so FY26 ended on 30 September 2026. IFRS since FY24, with FY23 restated; Japanese rules (JGAAP) before that. KPMG AZSA audited every annual account used here. EY takes over for FY27 ([notice][d10]).

Labels: **[reported]** company document. **[guidance]** company forecast or aim. **[consensus]** outside forecast. **[inference]** my sum or judgment. **[secondary]** press or data site. **[search only]** seen in a search result, page not opened. Figures with no label are reported.

PKSHA builds AI for Japanese companies. It has three parts.

- **AI Research & Solution.** AI projects for large firms, plus I-Tech, which sells parking machines. FY26 sales ¥13.7B.
- **AI SaaS.** Chatbots, voicebots, FAQ search and helpdesk tools on subscription. ¥11.8B.
- **AI Powered Worker.** Circulation, which places freelance experts, and Triumph, an outsourced HR office. ¥13.6B.

Documents used often: [FY26 annual report][d3], [FY26 results][d12], [FY26 deck, English][d16], [FY26 deck, Japanese][d17], [FY25 deck][d73], [FY24 deck][d107], [FY23 deck][d140], [FY21 deck][d219].

## The ten facts that matter most

1. **Without purchases, sales grew about 16% a year for five years.** The reported rate is 34.7%. My yearly estimates are 6%, 6%, 21%, 17%, 15% and 21% for FY21 to FY26. The last two are the least certain, because PKSHA hides the sales of small purchases. [inference; working in section A]
2. **The pure AI work is under half of sales.** SaaS plus AI projects made ¥18.9B of ¥38.7B in FY26. Expert placement and HR outsourcing made ¥13.6B. Parking machines made ¥6.7B, or 49% of the segment called "AI Research & Solution". [Deck p.63][d16]
3. **Subscriptions slowed in the last half-year.** Yearly recurring revenue (ARR) rose 25% to ¥11.7B. But it grew only 6% over the last two quarters, against 17% in the same half of FY25. The last quarter also had help from buying VideoTouch. Spending by existing customers peaked at 114.7% and fell to 106.0%. [Deck][d17]
4. **It earns real cash.** FY26 operating cash flow was ¥7.0B, and ¥4.8B was left after software, equipment and leases [inference]. That is 5.6% of the ¥86.0B market value. Net cash is ¥9.2B. [Annual report][d3]
5. **R&D expense is ¥179M, or 0.5% of sales.** It was ¥182M in FY23. Another ¥0.9B of software and other intangibles was capitalized. This is an AI applier, not a model lab. [Annual report][d3]
6. **The ¥100B sales aim has no date, and the last dated aim was missed.** In November 2019 PKSHA aimed for ¥25B of sales and over ¥5B of operating profit in FY24. It [dropped the plan in 2021][d219]. FY24 came in at ¥16.9B and ¥3.1B, even after about ¥14B of purchases. [2019 deck][d284], [FY24 results][d105]
7. **Its own yearly forecasts have become cautious.** From FY23 to FY26 it beat its first sales and profit forecasts every time. From FY19 to FY21 it missed its first operating profit forecast every time. [Section C]
8. **Purchases drove the size, and prices were mostly fair.** Five deals with known prices cost about ¥24.0B. That is 28% of today's market value. Goodwill and intangibles are ¥20.8B of ¥36.7B of equity. Write-downs so far are tiny. [Section E]
9. **The peak price was 138 times forecast profit; today it is 21 times.** Profit grew while the multiple fell by about 85%. So the 58% fall is a change in price paid, not a fall in results. [inference from [price history][px] and [forecasts][d12]]
10. **Rivals with stronger models are now on the same ground.** SoftBank launched a voice agent built on OpenAI models in November 2025, and [ten or more firms][sbgen] were using or adopting it. Anthropic says its Japanese business customers rose [about tenfold in a year][anth1]. PKSHA still wins deals, such as [22,600 users at Dentsu][n1223]. No measured win rate exists for either side.

## What is MISSING

| Missing | What I tried |
|---|---|
| Growth without purchases, as stated by the company | All decks, reports and results since 2019. It gives only "existing business" (Circulation removed) and one pro forma year. My estimate is in section A |
| Prices of Infinity, Xtone, X Capital, Biz Freak, VideoTouch | Purchase notices say not disclosed |
| FY26 sales added by each small purchase | Annual report calls them not material |
| Share of ARR from AI agents | All decks. PKSHA counts agents (10,000+), not their sales |
| ARR by product (chat, voice, FAQ, helpdesk, meetings) | Same |
| Gross customer or revenue churn | Printed once, in [November 2021][d219] (p.28), and net of upsell |
| Gross margin by segment | Not in decks, reports or segment notes |
| Cloud and AI model fees on their own | Only one "communications" line |
| Orders in hand for AI projects | Report says not suited to disclosure |
| Number of researchers and engineers | Staff by segment only. A 2023 chart showed about 70 people in AI projects |
| Named lost customers; price cuts | Company papers, Japanese press searches. None found. That is not proof of none |
| Win rate against SoftBank, NEC, ExaWizards | Not published by anyone I found |
| Performance of its own language model | One [2024 release][n0328]; no later mention in annual reports |
| Broker reports and full consensus | Kabuyoho and Minkabu refused (403). FMP plan does not cover Tokyo. Only search snippets |
| Reasons for the 2024 fall and for the drops on 3 June, 6 November and 16 to 20 November 2026 | Company news, Kabutan news list, web searches |
| Accounts of Preferred Networks (private rival) | Web searches |
| Dropped-out names in the listing record | JPX archive for 2017 to 2021 returned 404 |

Refused or failed, and left alone: EDINET, Kabuyoho, Minkabu, the JPX archive before 2022. Filings came from the [company's own filing feed][feed]. The FY21 to FY26 annual report PDFs are copy-protected, so I read the company's XBRL files of the same reports. That is why `accounts.csv` has blank page numbers for them.

## A. Segments, and growth without purchases

### Group

| ¥M | FY20 | FY21 | FY22 | FY23 | FY24 | FY25 | FY26 | FY27 forecast |
|---|---|---|---|---|---|---|---|---|
| Sales | 7,394 | 8,727 | 11,510 | 13,909 | 16,893 | 21,771 | 38,697 | 46,000 |
| Growth, reported | 142% | 18% | 32% | 21% | 21% | 29% | 78% | 19% |
| Operating profit, JGAAP | 634 | 713 | 1,565 | 1,719 | | | | |
| Business profit, IFRS | | | | 858 | 3,122 | 3,876 | 6,017 | 7,400 |
| EBITDA (adjusted from FY23) | 1,166 | 1,484 | 3,006 | 3,543 | 4,138 | 5,443 | 7,722 | 9,100 |
| Net profit | 1,753 | 147 | 836 | 760 JGAAP, 4 IFRS | 2,082 | 2,655 | 3,300 | 4,100 |

Sources: [FY20][d247], [FY21][d215], [FY22][d178], [FY23][d137], [FY24][d99], [FY25][d68] and [FY26][d3] annual reports; EBITDA from the decks; forecast from the [FY26 results][d12]. FY24 and FY25 are as later restated. FY20 profit had a [¥2.6B gain][d247] on selling an investment. FY23 IFRS profit took a [¥1.47B staff-option tax loss][d156].

### Segments by year

| ¥M | FY25 sales | FY25 profit | FY25 EBITDA | FY26 sales | Growth | FY26 profit | FY26 EBITDA | Margin |
|---|---|---|---|---|---|---|---|---|
| AI Research & Solution | 10,259 | 2,349 | 2,818 | 13,716 | +33.7% | 3,346 | 3,613 | 26.3% |
| of which parking | 5,810 | | | 6,657 | +14.6% | | | |
| of which AI projects and other | 4,449 | | | 7,059 | +58.7% | | | |
| AI SaaS | 9,049 | 3,109 | 3,960 | 11,796 | +30.4% | 3,749 | 4,742 | 40.2% |
| AI Powered Worker | 2,657 | 171 | 303 | 13,631 | +412.9% | 789 | 1,135 | 8.3% |
| Head office | | −1,753 | | | | −1,866 | | |

[Annual report][d3], [deck pp.61 to 63][d16]. FY25 is recast to the new segments. Parking is the I-Tech line in the deck; "AI projects" is my subtraction. Its +58.7% includes X Capital, Biz Freak and extra months of Xtone.

I-Tech alone made ¥1,170M of ordinary profit on ¥6,657M of sales in FY26 (JGAAP, [annual report][d3]). So parking may give about a third of the segment's profit [inference; the two accounting bases differ].

### Segments by quarter

| ¥M | Q1 | Q2 | Q3 | Q4 | Q1 | Q2 | Q3 | Q4 | Q1 | Q2 | Q3 | Q4 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | **FY24** | | | | **FY25** | | | | **FY26** | | | |
| Group sales | 3,864 | 4,258 | 4,179 | 4,590 | 4,864 | 5,207 | 5,316 | 6,382 | 8,862 | 9,850 | 9,625 | 10,359 |
| Business profit | 784 | 1,235 | 435 | 666 | 1,019 | 1,125 | 1,077 | 653 | 1,619 | 1,781 | 1,313 | 1,303 |
| Adjusted EBITDA | 1,055 | 1,195 | 797 | 1,090 | 1,339 | 1,480 | 1,442 | 1,180 | 2,066 | 2,187 | 1,742 | 1,726 |
| Solution sales | 2,247 | 2,525 | 2,469 | 2,766 | 2,493 | 2,515 | 2,590 | 2,659 | 3,020 | 3,543 | 3,424 | 3,727 |
| Solution profit | 323 | 721 | 392 | 492 | 571 | 609 | 648 | 520 | 919 | 966 | 633 | 826 |
| Solution EBITDA | 436 | 677 | 519 | 660 | 663 | 706 | 769 | 678 | 970 | 1,011 | 715 | 916 |
| SaaS sales | 1,675 | 1,753 | 1,769 | 1,833 | 1,974 | 2,264 | 2,287 | 2,522 | 2,697 | 2,916 | 2,985 | 3,197 |
| SaaS profit | 731 | 764 | 472 | 527 | 709 | 815 | 799 | 785 | 942 | 913 | 983 | 908 |
| SaaS EBITDA | 887 | 826 | 673 | 734 | 888 | 1,039 | 1,009 | 1,022 | 1,145 | 1,152 | 1,214 | 1,228 |
| Worker sales | | | | | 447 | 460 | 479 | 1,269 | 3,196 | 3,506 | 3,331 | 3,597 |
| Worker profit | | | | | 57 | 62 | 56 | −4 | 188 | 348 | 143 | 109 |
| Worker EBITDA | | | | | 83 | 83 | 73 | 63 | 339 | 434 | 198 | 162 |

[Deck p.62][d17]. The FY24 Solution line still holds Triumph (from June 2024) and Sapeet, so it does not compare with FY25. FY24 Q2 business profit had a one-time ¥342M gain. The second half of FY26 earned less than the first.

| ¥M | Q1 | Q2 | Q3 | Q4 | Q1 | Q2 | Q3 | Q4 | Q1 | Q2 | Q3 | Q4 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | **FY21** | | | | **FY22** | | | | **FY23** | | | |
| Group sales | 2,130 | 2,059 | 1,921 | 2,615 | 2,657 | 3,027 | 2,865 | 2,959 | 3,199 | 3,462 | 3,477 | 3,770 |
| Profit (IFRS in FY23) | 259 | 220 | −55 | 226 | 346 | 492 | 376 | 350 | 505 | 394 | −643 | 603 |
| Solution sales | 1,923 | 1,819 | 1,620 | 1,517 | 1,531 | 1,778 | 1,620 | 1,613 | 1,788 | 1,977 | 1,955 | 2,116 |
| Solution profit | 272 | 209 | 188 | 27 | 139 | 276 | 156 | 106 | 186 | 234 | −211 | 330 |
| SaaS sales | 211 | 242 | 301 | 1,099 | 1,127 | 1,251 | 1,246 | 1,347 | 1,412 | 1,486 | 1,522 | 1,653 |
| SaaS profit | 83 | 85 | −154 | 292 | 322 | 375 | 375 | 445 | 499 | 498 | 112 | 547 |

FY21 and FY22 are JGAAP, [FY23 deck p.51][d140]; FY23 is IFRS, [FY25 deck p.76][d73].

**FY20 quarters**, group sales: 1,856, 1,913, 1,747 and 1,878 (from cumulative results). The old segments were:

| ¥M, sales to customers | FY19 | FY20 | FY21 |
|---|---|---|---|
| Mobility & MaaS (parking and image AI) | 1,153 | 5,226 | 5,119 |
| Cloud Intelligence (chat, voice, projects) | 1,909 | 2,167 | 3,608 |
| Mobility profit | 210 | 327 | 79 |
| Cloud Intelligence profit | 681 | 477 | 786 |

[FY20][d247] and [FY21][d215] annual reports. FY20 mobility sales jumped because I-Tech was included for a full year.

### Growth without purchases [all inference]

| Year | Reported | Estimate | How |
|---|---|---|---|
| FY21 | 18% | **6%** | Cloud Intelligence without its two purchases grew [26.6%][d219], as the company said. Mobility fell 2% |
| FY22 | 32% | **6%** | ¥11.5B against [¥10.9B][d219] for FY21 with both purchases for 12 months |
| FY23 | 21% | **21%** | No purchase in the year. The clean year |
| FY24 | 21% | **17%** | Removes Triumph's [¥556M][d99] |
| FY25 | 29% | **15%** | Removes [one month of Circulation][d68] (¥824M), about ¥1,275M of extra Triumph, and my guesses for Infinity (¥450M) and Xtone (¥500M). Takes Sapeet out of the base |
| FY26 | 78% | **20% to 22%** | Base is the company's [¥30.1B pro forma][d68] for FY25. Removes my guess of ¥1.8B to ¥2.5B for X Capital, Biz Freak, VideoTouch, and extra months of Xtone and Infinity |
| Five years | 34.7% a year | **about 16% a year** | Compound of the above |

By part, FY26 [inference]:

| Part | Reported | Without purchases |
|---|---|---|
| AI projects | +59% | +9% to +22%. The widest range, and the most important unknown |
| Parking | +15% | +15%. The company credits hardware sales ([deck p.63][d16]). Connected parking spaces are up about 37% since 2019 |
| AI SaaS | +30% | about +27% |
| Circulation | | about +28%, against about ¥9.15B in FY25 |
| Triumph and other | | about +2% |

FY27 guidance of 18.9% is about 15% to 16.5% once the extra months of FY26 purchases come out [inference].

## B. Drivers: subscriptions and AI projects

| AI SaaS | Q1 | Q2 | Q3 | Q4 | Q1 | Q2 | Q3 | Q4 | Q1 | Q2 | Q3 | Q4 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | **FY21** | | | | **FY22** | | | | **FY23** | | | |
| ARR, ¥M | 3,428 | 3,671 | 3,735 | 3,983 | 4,167 | 4,510 | 4,620 | 4,935 | 5,113 | 5,478 | 5,497 | 5,917 |
| Net retention, % | 100.2 | 100.1 | 102.7 | 107.0 | 105.9 | 104.9 | 105.8 | 104.7 | 106.4 | 104.0 | 102.3 | 103.3 |
| Customers | 1,605 | 1,687 | 1,717 | 1,860 | 1,948 | 2,060 | 2,125 | 2,214 | 2,282 | 2,378 | 2,462 | 2,603 |
| | **FY24** | | | | **FY25** | | | | **FY26** | | | |
| ARR, ¥M | 6,018 | 6,503 | 6,413 | 6,789 | 7,007 | 8,019 | 8,408 | 9,348 | 10,108 | 11,007 | 11,097 | 11,693 |
| Net retention, % | 101.2 | 103.6 | 101.3 | 100.4 | 101.4 | 101.5 | 104.3 | 108.2 | 110.2 | 114.7 | 107.7 | 106.0 |
| Customers | 2,669 | 2,803 | 2,927 | 3,088 | 3,223 | 3,968 | 4,223 | 4,465 | 4,618 | 4,812 | 4,906 | 5,030 |

FY21 to FY22: [FY23 deck p.51][d140]. FY23: [FY25 deck p.76][d73]. FY24 on: [FY26 deck p.62][d17]. The 2021 purchases are counted in all periods. Infinity joins in Q2 FY25 and VideoTouch in Q4 FY26, so both quarters have a bought step. ARR is the last month times 12 and now includes overage fees. Net retention compares the same customers a year apart.

- **Older ARR:** ¥1,930M in September 2018, ¥2,712M in 2019 and ¥3,232M in 2020, with later purchases included. [FY22 deck][d185]
- **Growth by year:** 24%, 20%, 15%, 38% and 25% from FY22 to FY26. FY25 had Infinity in it. FY26 without VideoTouch is about 22% [inference].
- **Per customer:** ¥2.32M a year, up 11% [inference]. The top 10 give 13% of SaaS sales, the next 40 give 15%, and the rest 72%. [Deck][d16]
- **Cross-sale:** customers who also buy project work reached 142.5% on the company's retention measure. [Deck][d17]
- **Churn:** the only figure is −0.25% a month in 2021. The minus sign means upsell beat losses. It is not gross churn. [FY21 deck p.28][d219]
- **Recurring share:** ¥27.9B of FY26 sales was recurring and ¥10.8B one-time. By part: Solution 5.7 and 7.9, SaaS 10.6 and 1.0, Worker 11.6 and 1.9. [Annual report][d3]. "Recurring" includes expert placement and parking upkeep, so it is not all software.
- **Use:** 1.4B dialogues in total, 10,000+ agents, and 800,000 meetings a month. [Deck][d16]

**What is really AI agents today?** MISSING. The company markets the whole SaaS line as agents, but older chatbots, FAQ search and helpdesk tools sit in the same ARR.

### What it owns

| Asset | Evidence | Strength |
|---|---|---|
| Installed base | 5,030 SaaS customers. First place in FY24 in chatbots (19.5%), voicebots (24.7%) and FAQ tools (37.0%), per Fuji Chimera. [Company release][share] | Real. The shares are low outside FAQ |
| Data | 1.4B dialogues, and customer manuals and FAQs | Real, but customers own much of it. The company also counts dialogue data as its own. Rights by contract: MISSING |
| Modules | 165 in-house algorithm modules. [Deck][d16] | Helps speed. No outside test found |
| Own language model | 7B-parameter Japanese and English model, built with [Microsoft Japan in 2024][n0328] | Weak. Small by today's standard, and later reports drop it |
| Private AI agents | Run inside a customer's own network on open models, [September 2026][n0909] | Real need in finance and defense. Others can do it too |
| Patent | FAQ search patent No. 4512103, in the [same release][share] | Narrow |
| Staff | 1,241 people. Founder and early team come from university AI labs. [Annual report][d3] | Good, but average tenure at the parent is 1.9 years |
| Owners and partners | Toyota holds 2.5%. Microsoft Japan is a [development partner][n0328] | Useful doors, not a lock |

### What can a Japanese buyer of a large US model not get?

**For PKSHA**
- [Dentsu, 23 December 2026][n1223]: about 22,600 users. PKSHA replaced tools whose license cost was rising.
- [Chugoku Electric, 4 November 2026][n1104]; Asahi Life; DOCOMO and Shiseido in the deck.
- Panasonic Projector & Display [replaced its in-house AI][d16] with PKSHA's.
- Work around the model: phone lines, old systems, Japanese call-center talk, staff to run it. Its joint HR work with Triumph cut [work by 42%][d16] in one case.
- Japanese use is still shallow. About 40% use AI tools and 12% use agents, the [founder said][ez] [secondary].

**Against PKSHA**
- [SoftBank's X-Ghost][sbgen] uses OpenAI's voice model. Sumitomo Mitsui Card aims to hand it about 70% of its phone work. [JAL Card][jal] chose it in April 2026.
- SoftBank and OpenAI's joint firm planned to [roll out agents to firms in 2026][sboai].
- [NEC and Anthropic][necan] build products for finance, manufacturing and customer service. Anthropic's Tokyo office grew from [3 to over 50 people][anth2].
- PKSHA's new [Voice KIT][voicekit] carries other makers' voice engines. That is sensible, and shows its own engine is not the draw.
- The founder says the fight has moved [from base models to applications][appbank] [secondary]. If so, the model gives PKSHA no edge.
- Its own [risk section][d3] says general products could cut orders and retention.

**My reading [inference]:** the edge is fitting AI into messy Japanese work, with a large installed base. It is a service edge, not a technology edge. Retention of 104% to 115% since mid-2025 says customers are not leaving in numbers. The drop to 106% is the thing to watch.

## C. Forecasts, aims and record

**FY27 [guidance]:** sales ¥46.0B (+18.9%), adjusted EBITDA ¥9.1B (+17.8%), business profit ¥7.4B (+23.0%), net profit ¥4.1B (+24.2%), ¥132.40 a share, dividend ¥10. [Results][d12]
By segment, EBITDA is to rise 14.7% in Solution, 18.7% in SaaS and 20.2% in Worker, at margins of 26.0%, 39.4% and 8.4%. [Deck p.54][d16]

**Long-term aim [guidance]:** ¥100B of sales, first given in [November 2024][d107], and ¥30B of EBITDA, added in [May 2025][d85]. Neither has a date.

**A dated hint:** options for three outside partners vest only if one year in FY27 to FY29 has sales over ¥40B and business profit over ¥7B. FY27 guidance already clears both. [Notice][d125]

| Year | First sales forecast | Actual | First profit forecast | Actual | First net forecast | Actual |
|---|---|---|---|---|---|---|
| FY19 | 2,500 | 3,061 | 900 | 720 | 615 | 409 |
| FY20 | 7,500 | 7,393 | 750 | 634 | 450 | 1,753 (share-sale gain) |
| FY21 | 9,000 to 10,000 | 8,727 | 760 | 713 | 350 to 450 | 147 |
| FY22 | 12,000 | 11,509 | 1,000 | 1,565 | 260 | 836 |
| FY23 | 13,300 | 13,908 | 1,600 | 1,719 | 500 | 760 |
| FY24 | 16,000 | 16,893 | 2,500 | 3,148 | 1,500 | 2,100 |
| FY25 | 20,000 | 21,771 | 3,350 | 3,922 | 2,600 | 2,683 |
| FY26 | 35,000 | 38,697 | 5,000 | 6,017 | 2,850 | 3,300 |

¥M, as first printed. [FY19][d285], [FY20][d264], [FY21][d230], [FY22][d195], [FY23][d164], [FY24][d123], [FY25][d105], [FY26][d14]. FY19 sales include three months of I-Tech, which came after the forecast. FY24 had a ¥342M one-time gain. FY25 sales had Circulation for one month and Infinity and Xtone, which were not in the first forecast.

**The missed plan:** [November 2019][d284] aim for FY24: sales ¥25B, operating profit ¥5B or more. Sales missed by 32%.

**Broker views [consensus, search only]:** one analyst was neutral with a target of ¥2,700 in July 2026, then ¥3,300 in October. Another site showed an average of ¥3,900 from two analysts on 7 November. Too few to lean on. [Kabutan][kb] shows 20.9 times forecast profit and 2.37 times book [secondary].

## D. Balance sheet, shares and price

| 30 September 2026, ¥M | |
|---|---|
| Cash | 15,956 (2,943 pledged for loans) |
| Borrowings | 5,232 |
| Leases | 1,515 |
| **Net cash** | **9,209** [inference] |
| Payments owed to buy out minorities | 1,829 book; 2,250 undiscounted, of which 808 within a year |
| Goodwill | 14,072 |
| Other intangibles | 6,707 (customer lists 4,791; software 1,722) |
| Total equity | 36,743 (owners 36,200) |
| Total assets | 54,970 |

[Annual report][d3], audited.

**Loans, all Mizuho:** ¥610M due January 2032, ¥1,385M due May 2029, ¥2,830M due August 2030. Tests: equity stays above 75% of the year before, and no two loss years in a row.

**Goodwill tests.** By unit, ¥M: Circulation 4,151; Associates 2,116; other SaaS 1,917; I-Tech 1,682; Communication 1,648; other Solution 1,301; Triumph 1,256. Discount rates run from 14.2% to 40.0%, with 1.5% long-term growth. Write-downs in FY26 were ¥32M. The company says a large one is unlikely.

### Shares and holders

| | |
|---|---|
| Issued; treasury; outstanding | 31,948,000; 1,206,109; 30,741,891 |
| Market value; enterprise value | ¥86.0B; ¥76.8B, or ¥79.2B with minority payments and holdings [inference] |
| Options | 40,000 at ¥5,290, far above today's price. Trust options over 240,000 existing shares at ¥3,170, to September 2028 |
| Restricted shares | 17,500 in 2026 |
| Possible dilution | Under 1% [inference] |
| Founder-CEO Katsuya Uenoyama | 30.76%, plus 3.60% through his company LUCE Capital: **34.36%** |
| Co-founder Naofumi Yamada | 6.96% |
| Toyota Motor | 2.49% |
| Foreign companies; individuals | 5.34%; 67.2% |

[Annual report][d3]. A holder above one-third can normally block special votes [general rule, not sourced here]. The founder's 9,455,500 direct shares have not changed since September 2021. Yamada has sold every year: 3.56M shares in 2020, 2.14M in 2026.

**Buybacks:** 192,900 shares for ¥525M, then 236,600 for ¥712M. A new one covers up to 400,000 shares and ¥1.0B from 27 November 2026 to 30 September 2027. [Notice][d8]. The first dividend ever, ¥10, was [set in July 2026][d30].

**The 2019 offering:** 3,537,400 new shares at ¥5,897 raised ¥20.0B. [Notice][d293]. Today's price is 53% lower. In May 2021, ¥9.6B planned for servers, offices and algorithm R&D was [moved to two purchases][d239].

### Price

| | |
|---|---|
| Close, 25 December 2026 | ¥2,798 |
| First trade, September 2017 (split adjusted) | ¥2,740 |
| Highest price ever, 2018 | ¥8,365 |
| Highest close since 2024 | ¥6,720 on 28 February 2024. Now 58% lower |
| 52-week range | ¥2,484 (26 June) to ¥3,895 (28 October) |
| Year-end closes, 2017 to 2025 | 6,725; 3,535; 3,970; 2,565; 2,512; 1,659; 3,375; 3,835; 3,510 |
| Value traded a day, 60-day average | ¥951M |

[Kabutan][px] and [StockAnalysis][sa] [secondary]. A buyer on the first day has made 2% in nine years. Sales rose about 41-fold over that time.

### Why the shares fell

| Date | Move | Stated reason |
|---|---|---|
| 15 May 2024 | −10.4% | None found. It came a day after a 16% jump on a raised forecast |
| 5 August 2024 | −16.5% | None stated for PKSHA. No company filing that week before the fall |
| 14 November 2025 | −15.1% | Small quarterly loss, and FY26 net profit guided up [only about 6%][k1114] |
| February 2026 | −6.9% and −5.6% on the 4th and 6th | World software selloff after [new Anthropic agent tools][money] |
| 15 May 2026 | −12.1% | First-half net profit fell 11% against a year with one-time gains |
| 6 and 16 to 25 November 2026 | From 3,335 to 2,543 in the second spell | None found |

[secondary]. Invesco also cut its stake. It reported 6.11% in December 2025 and [under 5% on 20 August 2026][invesco]. Co-founder Yamada reported a cut in March 2026.

**The wider reason [inference]:** the February 2024 price was 138 times forecast profit. FY25 had one-time gains of over ¥1.3B, which then hid real growth in FY26. Net profit rose 24% as reported, and 93% by the company's measure [without one-time items][d16].

## E. Purchases

| Date | Bought | Price, ¥M | Sales; operating profit before, ¥M | Price/sales |
|---|---|---|---|---|
| July 2018 | Sapeet | MISSING | Listed October 2024; stake now 32.9%, not consolidated ([notice][d110]) | |
| 5 July 2019 | [I-Tech][d302], parking | 2,802, plus up to 2,266 by results | 4,458; 225 | 0.6 to 1.1 |
| May 2021 | [Ashirirela][d238], office robots | 5,000 | 898; 562 | 5.6 |
| 30 June 2021 | [PRAZNA][d237], FAQ | 7,090 | 2,094; 844 | 3.4 |
| 31 May 2024 | [Triumph][d126], HR office work | 1,687 | 1,688; 246 | 1.0 |
| 25 December 2024 | [Infinity][d102], meeting notes | Not disclosed | 494; 78 | |
| 31 January 2025 | [Xtone][d95], 70% | Not disclosed | 758; 27 | |
| 26 August 2025 | [Circulation][d81], experts | 7,435 | about 9,150 in FY25; MISSING on the same basis | 0.8 |
| 30 January 2026 | [X Capital][d63], 62% | Not disclosed | 1,752; 194 | |
| 6 March 2026 | [Biz Freak][d53], 53.7% | Not disclosed | 354; 30 | |
| 22 June 2026 | [VideoTouch][d36], 39% to 59% | Not disclosed | 209; −359 | |

Known prices add up to about ¥24.0B [inference]. The FY26 purchases added ¥1.5B of goodwill and took ¥0.5B of net cash. The rest of Xtone is due by March 2028, VideoTouch by March 2029 and X Capital by December 2030.

**Did they work?** I-Tech did: ordinary profit is now ¥1.17B on a ¥2.8B base price. Circulation grew about 28% in its first full year. Triumph looks flat. The founder calls the record [ten out of ten][nb] [secondary]. The accounts do not let an outsider check that claim.

On 1 January 2027 PKSHA folds two main SaaS units, Associates and Infinity, [into the parent][d20].

## F. Costs, tax and cash

| ¥M | FY23 | FY24 | FY25 | FY26 |
|---|---|---|---|---|
| Gross margin | 44.5% | 50.5% | 53.0% | 47.3% |
| Staff | | | 6,787 | 10,955 |
| Outsourcing in cost of sales | | | 3,578 | 10,970 |
| Communications, including cloud | 734 | 1,030 | 1,470 | 2,872 |
| R&D expense | 182 | 150 | 110 | 179 |
| Stock pay | | | 275 | 118 |
| Operating cash flow | 3,085 | 3,013 | 5,177 | 6,995 |
| Software and other intangibles bought | | | 702 | 905 |
| Equipment | | | | 333 |
| Lease payments | | | | 978 |

[FY26][d3] and [FY24][d99] annual reports. FY23 gross margin is my sum. FY25 is as restated.

- **Margin fall:** Circulation's expert fees sit in outsourcing. Its arrival explains most of the drop in gross margin.
- **Cloud and communications** rose 95%, faster than the 40% growth of the two AI parts [inference]. It went from 6.8% to 7.4% of sales. Part of that is purchases. This is the line where AI model fees would show.
- **SaaS margin** (EBITDA) fell from 43.8% to 40.2%. Extra SaaS sales of ¥2.75B brought ¥0.78B of extra EBITDA, or 28% [inference].
- **Tax:** 34.9% in FY26 and 41.5% in FY25. The legal rate goes from 34.59% to 35.43% from October 2026. Tax losses of ¥2.8B are not recognized as an asset.
- **One-time items:** FY25 gained ¥0.71B on Sapeet, ¥0.38B on share sales and ¥0.23B on a step purchase. FY26 paid ¥0.36B of finance cost on promises to buy out minorities, and lost ¥0.20B on affiliates.
- **Cash quality:** operating cash flow was 2.1 times net profit in FY26. No sign of paper profit [inference].

## G. Customers

No customer is 10% of sales. Sales abroad are too small to report. [Annual report][d3]. Names in the [deck][d16] and releases include Toyota, Dentsu, DOCOMO, Asahi Life and Chugoku Electric. I found no sales to China, no China unit and no China-based holder of note. Foreign companies as a group hold 5.34%.

Government share: MISSING. The founder advises the Digital Agency and the Defense Ministry.

## H. Management

- Founder-CEO Uenoyama came from Boston Consulting Group and an assistant professor post at the University of Tokyo. He has been chief since 2016. He holds 34%.
- Board: 7, of whom 6 are outsiders. [Governance report][d1]
- Staff: 419 (FY22), 465, 683, 1,001 and 1,241 (FY26). Average pay at the parent is ¥10.1M, age 36, tenure 1.9 years.
- **Marks against:** the FY23 staff-option tax loss, the 2019 cash raised for one use and spent on another, and the dropped 2024 plan. On 4 December 2026 it disclosed that a leak at an outside tool exposed [staff names and other data][n1204].
- **Marks for:** no share sale by the founder since 2021, small dilution, buybacks at low prices, and prudent forecasts for four years.
- The market moved it from Mothers (2017) to Standard (2022) and Prime (27 September 2024).

## I. Market, rivals and records

**Market:** Japanese firms spend [¥179B on generative AI and agents in 2026][yano], up 76%, and ¥387B by 2030 (Yano, 18 December 2026) [consensus]. That is 21% a year from 2026 to 2030 [inference]. Of 408 firms asked, 72.8% use generative AI, up from 43.4% in 2025. PKSHA's own market sums, such as ¥1.1T for contact centers, are sales claims.

| Rival | Last year's sales, growth | Next forecast | Operating margin | Market value | Value/sales |
|---|---|---|---|---|---|
| **PKSHA** | 38.7, +78% (about +21% without purchases) | +19% | 15.4% | 86.0 | 2.2 |
| ExaWizards 4259 | 12.0, +22% | +30% | 13% | 53.0 | 4.4 |
| ABEJA 5574 | 4.6, +28% | +30% | 16% | 19.3 | 4.2 |
| Headwaters 4011 | 3.9, +34% | +119% (merger) | 6% | 11.6 | 3.0 |
| Laboro.AI 5586 | 2.6, +37% | +43% | 15% | 11.5 | 4.4 |
| Sapeet 269A | 1.9, +93% | +41% | 9% | 3.6 | 1.9 |
| AI inside 4488 | 4.7, +8% | +14% | 7% | 6.8 | 1.4 |
| HEROZ 4382 | 6.4, +8% | +6% | 8% | 13.3 | 2.1 |
| Appier 4180 | 43.7, +28% | +24% | 7% | 149.4 | 3.4 |
| NEC 6701 | 3,580 | | 10% | 8,120 | 2.3 |

¥B. Kabutan company pages (pattern: [ExaWizards][k4259]), 25 December 2026 [secondary]; ratios are mine. PKSHA is cheaper per yen of sales, but a third of its sales is low-margin placement. ExaWizards, ABEJA, Laboro.AI and Sapeet grow at least as fast from a smaller base. AI inside and HEROZ grow more slowly.

**What buyers paid:** Fujitsu bought BrainPad, a data and AI firm, in December 2025 for [about ¥56.5B][bp], a 100% premium. That was 4.8 times sales and 36 times operating profit [inference]. PKSHA trades at 2.0 times sales and 12.8 times business profit after net cash [inference]. With 34%, the founder could probably block a sale.

### Records [inference, from Kabutan pages, secondary]

**A. AI and software companies after listing in Tokyo.**
Rule: every name on Kabutan's [AI theme list][theme] in December 2026 (381 names) whose code falls in the ranges Tokyo mostly used for new listings in those years, and whose first trade was in 2017 to 2021. That gives 87. Change runs from the first trade to the last close of the fifth calendar year after listing. For 2021 listings that is 25 December 2026. Dividends are left out.

| Listed | Names | Median result | Above the first trade |
|---|---|---|---|
| 2017 | 12 | −50% | 1 |
| 2018 | 22 | −71% | 1 |
| 2019 | 11 | −47% | 1 |
| 2020 | 12 | −79% | 1 |
| 2021 | 30 | −58% | 6 |
| **All** | **87** | **−68%** | **10 (11%)** |

- Losers: 77 of 87. 52 more than halved. Examples: code 4052 −94%, Neural Group −92%, HEROZ −86%, CINC −91%, AI inside −74%.
- Winners: 5 more than doubled. [Amiya][k4258] (security) rose 9.1 times and Simplex 3.3 times. [Sansan][k4443] rose 1.9 times.
- PKSHA: −39% after five years, and +2% today.
- Limits: names that left the market are missing. Some failed; others were bought at a premium, like BrainPad. First-trade prices sit above offer prices in most hot listings, so buyers at the offer did better. A few names are relistings of holding companies.
- What it means: most of this is price, not business. PKSHA paid that bill between 2018 and 2022, and again from 2024. The record warns about paying a high multiple. It says less about a buyer at 21 times profit.

**B. Growth of like firms from this size.**
Rule: all names on the same list with sales of ¥10B to ¥60B three fiscal years ago. Growth is a year over three years and **includes purchases**.

| Starting sales | Names | Median growth | 10% or more | 15% or more | Shrank |
|---|---|---|---|---|---|
| ¥10B to ¥60B | 95 | 7.5% | 35 (37%) | 16 (17%) | 14 |
| of which ¥20B to ¥60B | 46 | 7.8% | 14 (30%) | 4 (9%) | 5 |

The 16 include PKSHA (41%), Change Holdings (38%), Appier (31%), Sansan (28%) and Simplex (19%). From PKSHA's present size, only about one in eleven kept up 15% for three years, purchases included. Five years without purchases is harder still. Tables: `raw/record_listings.csv`, `raw/record_growth.csv`.


## J. Strongest cases

### Bull

1. **Japan is short of workers and early in AI.** Spending is forecast to more than double by 2030. PKSHA is already in 5,000 firms and leads three product types.
2. **It can sell more to the same firms.** Retention went from 101% to 106% in two years, and to 115% at best. Customers who also buy projects spent far more.
3. **Agents change what it can charge for.** Selling finished work, not seats, opens labor budgets. Circulation and Triumph give it live work to automate. In one case hours fell 42%. If the Worker margin rose from 8% to 20%, EBITDA would gain ¥1.6B on today's sales [inference].
4. **It earns more than any Japanese AI specialist in the table.** It has cash, buys back shares and can fund more purchases without new stock.
5. **The price asks little.** 21 times forecast profit and a 5.6% free cash yield. At the ¥100B and ¥30B aims, 12 times EBITDA would be ¥360B, about four times today's value [inference]. At 15% growth a year, ¥100B comes in about seven years.
6. **It uses any model.** Cheaper and better models cut its costs. It does not have to win the model race.

### Bear

1. **This is a services group with an AI label.** Placement, HR outsourcing and parking are 52% of sales. R&D is 0.5% of sales.
2. **The subscription engine is slowing.** Two quarters added 6% to ARR, part of it bought. Net new customers were 565 in FY26 and 485 in FY24. FY25's 1,377 was swollen by Infinity.
3. **The edge can be copied.** SoftBank, NEC, NTT and the US labs have the models, the sales forces and the same customers.
4. **Growth leans on purchases.** Without them it was 6% in FY21 and FY22, and about 16% over five years. The founder must keep finding good deals. Some small ones are growing out of sight.
5. **Margins are sliding.** Group EBITDA margin went from 25.0% to 20.0%, SaaS from 43.8% to 40.2%, and Q4 was 16.7%. Extra cloud cost may be model fees.
6. **The last big plan failed.** Nine years after listing, the price is where it began.
7. **If retention falls to 100% and growth to 8%,** 12 times forecast profit plus net cash is about ¥58B, or a third less than today [inference].

### Is it a frontier company?

**No, not in the sense of making the frontier [inference].** It does not build leading models. It spends little on research. Its best chance is as the firm that puts frontier models to work in Japan. That can still grow large. The honest name is an AI services and software company with some staffing and parking.

### Could sales grow 15% a year for five years without purchases?

**In a good case, yes [inference].** It did about 16% a year over the last five, and guides to about 16% for FY27. 15% a year means ¥77.8B in FY31. One route: SaaS 19%, AI projects 20%, placement 14%, parking 6%.

| Part, ¥B | FY26 | Growth a year | FY31 |
|---|---|---|---|
| AI SaaS | 11.8 | 19% | 28.2 |
| AI projects | 7.1 | 20% | 17.6 |
| Worker | 13.6 | 14% | 26.2 |
| Parking | 6.7 | 6% | 8.9 |
| Total before internal sales | 39.1 | 15.6% | 80.9 |

It is not my middle case. It needs SaaS to stay near its present pace while the market matures, and the last half-year points the other way. A plain case of 10% to 12% looks as likely or more so.

## K. Dated events

| Date | Event | What it could change |
|---|---|---|
| 1 January 2027 | Associates and Infinity merge into the parent ([notice][d20]) | Lower overhead; may blur unit figures |
| About 12 February 2027 | Q1 FY27 results (pattern of past years) | ARR and retention: does the slowdown go on? |
| About mid-May 2027 | First-half results | Easier comparison: FY26's second half was weak |
| About mid-August 2027 | Q3 results | |
| 30 September 2027 | Buyback ends; FY27 closes ([notice][d8]) | First year that can meet the option test |
| About mid-November 2027 | FY27 results, FY28 forecast | Whether a dated mid-term plan appears |
| December 2027 | Shareholder meeting | First year under EY |
| 31 March 2028 | Rest of Xtone due ([notice][d95]) | Cash out |
| 30 September 2028 | Trust options lapse | |
| From FY28 | New income statement rules (IFRS 18) | Profit lines renamed |
| After window | VideoTouch by March 2029; loans due 2029, 2030, 2032; X Capital by December 2030 | |

Result dates are inference from past dates (12 February, 14 May, 13 August, 12 November 2026).

## L. Unit economics

| [inference unless marked] | |
|---|---|
| ARR per SaaS customer | ¥2.32M |
| ARR added in FY26 | ¥2,345M: about ¥560M from existing customers (106.0%), about ¥1,785M from new and bought ones |
| New customers, net | 565, some of them bought with VideoTouch |
| Advertising, whole group | ¥1,037M, from ¥470M [reported] |
| SaaS EBITDA margin | 40.2% [reported] |
| Sales per head | Solution ¥37.8M, SaaS ¥30.9M, Worker ¥32.9M (year-end staff) |
| Placement and HR EBITDA margin | 8.3% [reported] |
| Extra EBITDA on extra sales, group without Circulation | 23% (¥1.41B on ¥5.99B) |
| Cost to win a customer; lifetime | MISSING. Needs sales cost by segment and gross churn |

## Check of the first-look notes

The [screen note](../../../screen/ideas/3993.md) used data sites. I re-checked each figure in filings.

| Note said | Finding |
|---|---|
| Sales ¥38.7B, +78%; gross margin 47%; operating profit ¥6.0B | Confirmed |
| Net cash ¥9.2B; free cash ¥5.8B after software | Confirmed. ¥4.8B after leases |
| "The two AI businesses alone ¥25.2B" | The sum is right on sales to customers. The name is wrong: ¥6.7B is parking machines |
| Options MISSING | Found. Under 1% of shares |
| ARR ¥11.7B, +25%; about 5,000 customers; top ten 13% | Confirmed |
| Old customers spend 6% more, and slipping | Confirmed: 114.7% to 106.0% in two quarters. It was 100.4% two years ago |
| Expert placement earns about 6% | Confirmed on segment profit (5.8%); 8.3% on EBITDA |
| Goodwill and similar ¥20.8B of ¥36.7B | Confirmed |
| Founder about 34% | Confirmed: 34.36% |
| ¥100B and ¥30B, no date | Confirmed. New: an older dated aim was missed |
| Growth without purchases MISSING | Estimated: about 16% a year for five years |
| No reason found for the fall | Partly answered in section D |

## What is audited, and data files

- Annual accounts: audited by KPMG AZSA. The pro forma ¥30.1B is unaudited.
- Quarterly figures: reviewed or unaudited, as marked line by line in `processed/accounts.csv`.
- ARR, retention, customers, adjusted EBITDA and parking sales: company measures, not audited.
- `processed/accounts.csv`: 2,037 lines, FY21 to FY26. `processed/accounts_checks.csv`: 168 checks, 1 that does not tie. That one is FY24 business profit, ¥3,120M by quarters against ¥3,149M first printed. Later Triumph accounting explains it.
- `processed/facts.csv`: every number a model needs, with links. `raw/pksha_document_index.csv`: 345 filings with dates and links.
- Annual reports are not stored here because they hold directors' birth dates.

[d10]: https://contents.xj-storage.jp/xcontents/AS81483/bf24abe5/5e93/4d4e/b554/a62c30178ece/140120261125585768.pdf
[d3]: https://contents.xj-storage.jp/xcontents/AS81483/c7c14af3/5ae4/42fe/b65d/42f63a8a02aa/S100ZPIH.pdf
[d12]: https://contents.xj-storage.jp/xcontents/AS81483/04b2f09e/b28e/488b/950d/8cfb9a1cfb94/140120261112575615.pdf
[d16]: https://contents.xj-storage.jp/xcontents/AS81483/d387fbf5/a1b8/47d1/a9a7/31bdcb1c7f75/20261112153458274s.pdf
[d17]: https://contents.xj-storage.jp/xcontents/AS81483/b426330f/36f9/44ce/8fa8/437ce6bd0109/20261112152832808s.pdf
[d73]: https://contents.xj-storage.jp/xcontents/AS81483/0332a946/609d/4a9c/81aa/0724187d6c2b/20251113155806160s.pdf
[d107]: https://contents.xj-storage.jp/xcontents/AS81483/dc5a3d2b/888b/4521/829b/ba03461d7e0c/20241114153727010s.pdf
[d140]: https://contents.xj-storage.jp/xcontents/AS81483/b4821411/1879/45f4/ae7a/5d02be882eb5/20231113175353554s.pdf
[d219]: https://contents.xj-storage.jp/xcontents/AS81483/26d1617b/ce7f/455a/98b2/7d9646938bbb/20211112235859331s.pdf
[d284]: https://contents.xj-storage.jp/xcontents/AS81483/627e694f/5543/402b/b8ac/da2e142198a1/20191114193438878s.pdf
[d105]: https://contents.xj-storage.jp/xcontents/AS81483/3739fb97/d5f6/46a3/b8d8/6eee8300fa10/140120241114523378.pdf
[px]: https://kabutan.jp/stock/kabuka?code=3993&ashi=yar
[sbgen]: https://www.softbank.jp/sbnews/entry/20251113_02
[anth1]: https://pc.watch.impress.co.jp/docs/news/2148019.html
[n1223]: https://www.pkshatech.com/news/20261223/
[n0328]: https://www.pkshatech.com/news/20240328/
[feed]: https://www.xj-storage.jp/public-list/GetList2.aspx?company=AS81483&len=0&output=json
[d247]: https://contents.xj-storage.jp/xcontents/AS81483/bf4a8b34/e8a2/47cb/9771/fd1fed36ce39/S100KFNB.pdf
[d215]: https://contents.xj-storage.jp/xcontents/AS81483/a5d4acc9/76c4/4704/9ac4/00a1669d3229/S100N53X.pdf
[d178]: https://contents.xj-storage.jp/xcontents/AS81483/566b6120/bb00/4a96/8f10/cf64a55e2b4d/S100PVNM.pdf
[d137]: https://contents.xj-storage.jp/xcontents/AS81483/2147f1e3/d922/4bbd/a8c0/8e99c6d6bc2b/S100SJ2N.pdf
[d99]: https://contents.xj-storage.jp/xcontents/AS81483/bfe6b496/aa2b/4a13/b112/2a134b197f14/S100UYWD.pdf
[d68]: https://contents.xj-storage.jp/xcontents/AS81483/7fafe086/1daa/4d5c/b3ca/26aa0ce1761e/S100XC4P.pdf
[d156]: https://contents.xj-storage.jp/xcontents/AS81483/f2904183/918c/4ad8/8c6d/98ea72ee1b98/140120230814542651.pdf
[d185]: https://contents.xj-storage.jp/xcontents/AS81483/829f4a37/3041/44ac/b984/128da21568fc/20221114165916412s.pdf
[share]: https://prtimes.jp/main/html/rd/p/000000246.000022705.html
[n0909]: https://www.pkshatech.com/news/20260909/
[n1104]: https://www.pkshatech.com/news/20261104/
[ez]: https://enterprisezine.jp/article/detail/23233
[jal]: https://prtimes.jp/main/html/rd/p/000000014.000151940.html
[sboai]: https://www.softbank.jp/corp/news/press/sbkk/2026/20260206_01/
[necan]: https://www.anthropic.com/news/anthropic-nec
[anth2]: https://www.watch.impress.co.jp/docs/news/2147983.html
[voicekit]: https://cloud.watch.impress.co.jp/docs/news/2133928.html
[appbank]: https://www.appbank.net/?p=2900020
[d85]: https://contents.xj-storage.jp/xcontents/AS81483/71396322/b0c5/41c9/b557/dc3c1235c580/20250514161226604s.pdf
[d125]: https://contents.xj-storage.jp/xcontents/AS81483/d7cdcb37/a7c7/4473/837e/90387bf54537/140120240412570252.pdf
[d285]: https://contents.xj-storage.jp/xcontents/AS81483/d9781524/dda0/473b/b5a2/f23d201e4715/140120191112425464.pdf
[d264]: https://contents.xj-storage.jp/xcontents/AS81483/a2f39586/25e8/451b/acad/5be357622ecf/140120200813481048.pdf
[d230]: https://contents.xj-storage.jp/xcontents/AS81483/02da15c0/1d4f/4d06/9459/b956b5bce493/140120210813486199.pdf
[d195]: https://contents.xj-storage.jp/xcontents/AS81483/2afb0e09/2947/4107/95e3/7f1c07a0828c/140120220812519147.pdf
[d164]: https://contents.xj-storage.jp/xcontents/AS81483/3516e3f4/7b6f/476c/8711/9e10e0de7407/140120230512570270.pdf
[d123]: https://contents.xj-storage.jp/xcontents/AS81483/66cf9eb8/16f0/4508/afb9/98aaf43d587e/140120240513591905.pdf
[d14]: https://contents.xj-storage.jp/xcontents/AS81483/e6fc485c/7adf/42fc/b73f/c1fa6801a935/140120261112576442.pdf
[kb]: https://kabutan.jp/stock/finance?code=3993
[d8]: https://contents.xj-storage.jp/xcontents/AS81483/4eeeb51d/0666/4192/b3fb/1e817492b179/140120261126586725.pdf
[d30]: https://contents.xj-storage.jp/xcontents/AS81483/763e203d/0894/4214/9c3b/1e561f6c1cfb/140120260731505872.pdf
[d293]: https://contents.xj-storage.jp/xcontents/AS81483/62617066/a278/4b4f/bc1d/4bc7fa2eaced/140120190723474845.pdf
[d239]: https://contents.xj-storage.jp/xcontents/AS81483/a6d4f41d/fd53/45ea/bf8c/359642525055/140120210513415334.pdf
[sa]: https://stockanalysis.com/quote/tyo/3993/history/
[k1114]: https://kabutan.jp/stock/news?code=3993&b=n202511140929
[money]: https://www.moneypost.jp/1372952
[invesco]: https://kabutan.jp/stock/news?code=3993&b=n202608200979
[d110]: https://contents.xj-storage.jp/xcontents/AS81483/df942991/b2e1/49fc/89da/1c5632376315/140120240924587922.pdf
[d302]: https://contents.xj-storage.jp/xcontents/AS81483/b2a3f7df/1776/4e65/827c/2b9ef3d6de2e/140120190618456797.pdf
[d238]: https://contents.xj-storage.jp/xcontents/AS81483/52e09182/779a/4832/84f3/ec7f87b9b0b4/140120210513415227.pdf
[d237]: https://contents.xj-storage.jp/xcontents/AS81483/7dc1bc18/406c/48f4/abda/b7ad67c16785/140120210513415181.pdf
[d126]: https://contents.xj-storage.jp/xcontents/AS81483/bd8c6f0e/26f4/4ae9/b268/ed97a24ac445/140120240410568443.pdf
[d102]: https://contents.xj-storage.jp/xcontents/AS81483/7f32dfea/6a95/4fcc/ac95/08b68bd1fa4d/140120241206535329.pdf
[d95]: https://contents.xj-storage.jp/xcontents/AS81483/760f3ba8/a220/44ef/8544/acef211002f1/140120250116551812.pdf
[d81]: https://contents.xj-storage.jp/xcontents/AS81483/bac98128/9559/43b4/9a2c/55e74330a043/140120250704508653.pdf
[d63]: https://contents.xj-storage.jp/xcontents/AS81483/e20cd152/2d8a/4b22/854e/d142f987bd7b/140120260126538630.pdf
[d53]: https://contents.xj-storage.jp/xcontents/AS81483/c8099f8c/70fd/4a66/89f8/5a4a8acb07e6/140120260227571984.pdf
[d36]: https://contents.xj-storage.jp/xcontents/AS81483/fbe01677/dc60/4918/989b/4f5cbc62dcdd/140120260618573535.pdf
[nb]: https://business.nikkei.com/atcl/gen/19/00940/101300001/
[d20]: https://contents.xj-storage.jp/xcontents/AS81483/8b14d7b5/a8d9/49c4/9fcd/f2312ed25712/140120260917537855.pdf
[d1]: https://contents.xj-storage.jp/xcontents/AS81483/0dfc4ac8/d4ec/4f5e/bbd4/97983bbcbc1a/140120261223501719.pdf
[n1204]: https://www.pkshatech.com/news/20261204/
[yano]: https://www.yano.co.jp/press-release/show/press_id/4276
[k4259]: https://kabutan.jp/stock/finance?code=4259
[bp]: https://maonline.jp/news/20251030e
[theme]: https://kabutan.jp/themes/?theme=%E4%BA%BA%E5%B7%A5%E7%9F%A5%E8%83%BD
[k4258]: https://kabutan.jp/stock/kabuka?code=4258&ashi=yar
[k4443]: https://kabutan.jp/stock/kabuka?code=4443&ashi=yar
