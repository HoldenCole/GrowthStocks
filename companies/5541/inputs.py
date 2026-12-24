"""Every assumption of the 5541 model in one place. model.py turns them into workbook inputs and live formulas; calc.py repeats the arithmetic in plain Python as a second calculation and for the what-if table.
Yen millions unless stated. FY28 = year to March 2028. The FY27 column is the unreported half, October 2026 to March 2027. Lists of three are bear, base, bull."""
PM = 'https://www.pacific-metals.co.jp/file/news/'
H1 = PM+'261110_1143_Consolidated_Financial_Results_for_the_Six_Months_Ended_September_30_2026.pdf'
DECK = PM+'261113_1149_Financial_Results_Briefing_Session_for_the_Six_Months_Ended_September_30_2026_Main.pdf'
QA = PM+'261119_1154_Financial_Results_Briefing_Session_for_the_Six_Months_Ended_September_30_2026_Q_A_Summary.pdf'
QAMAY = PM+'260525_1107_Financial_Results_Briefing_Session_for_Fiscal_Year_Ended_March_31_2026_Q_A_Summary.pdf'
YUHO = PM+'260619_1113_20260619_%E6%9C%89%E4%BE%A1%E8%A8%BC%E5%88%B8%E5%A0%B1%E5%91%8A%E6%9B%B8.pdf'
FB = PM+'260519_1101_2026%E5%B9%B43%E6%9C%88%E6%9C%9F_%E6%9C%9F%E6%9C%AB%E6%B1%BA%E7%AE%97%E8%AA%AC%E6%98%8E%E4%BC%9A%E8%B3%87%E6%96%99_FACTBOOK.pdf'
PLAN = 'https://www2.jpx.co.jp/disc/55410/140120250424523242.pdf'
NAC, NACQ = 'https://nickelasia.com/assets/documents/NAC-17-A-Annual-Report-2025.pdf', 'https://nickelasia.com/assets/documents/Nickel-Asia-Corporation-and-Subsidiaries_CFS0926-NIKL-17Q.pdf'
WB = 'https://thedocs.worldbank.org/en/doc/2ac43f46629cf90c2ea5b8929a343593-0050012026/related/CMO-October-2026-Forecasts.pdf'
PINK = 'https://thedocs.worldbank.org/en/doc/74e8be41ceb20fa0da750cda2f6b9e4e-0050012026/related/CMO-Pink-Sheet-December-2026.pdf'
PINK25 = 'https://thedocs.worldbank.org/en/doc/18675f1d1639c7a34d463f59263ba0a2-0050012025/related/CMO-Pink-Sheet-December-2025.pdf'
CBNC = 'https://news.metal.com/newscontent/TM6YWZCLAS46EMD4CHZMH4FCG333RXCT3LWYLYA-sumitomo-metal-mining-to-end-production-at-philippine-coral-bay-nickel-cobalt-plant-in-april-2028'
TMC = 'https://www.sec.gov/Archives/edgar/data/1798562/000110465926139440/tm2632447d1_ex99-1.htm'
TRS = 'https://metals.co/wp-content/uploads/2025/08/0225054-TRS-PFS-for-NORI-Area-D_31-July-2025_FOR-FILING.pdf'
FX = 'https://api.frankfurter.dev/v1/latest?base=USD&symbols=JPY,PHP'
IRS = 'https://www.irs.gov/pub/irs-lbi/dlom.pdf'
TOHO = 'https://www2.jpx.co.jp/disc/57070/140120250530573975.pdf'
MOZ = 'https://finance.yahoo.com/news/south32-h1-earnings-call-highlights-013912945.html ; https://www.lse.co.uk/rns/S32/mozal-aluminium-placed-on-care-maintenance-dz804e4i0z1pg06.html'
MOZA = 'https://canadianconsultingengineer.com/features/award-of-excellence-mozal-aluminum-smelter'
JDI = 'https://pc.watch.impress.co.jp/docs/news/2045555.html'
SA = 'https://stockanalysis.com/quote/tyo/2195/statistics/'
J = 'Judgment'
PRICE_SH = 17.395351
Y0, YN = 2027, 2050

# key: (label, unit, format, value or [bear, base, bull], reason, source)
S = dict(
 prob=('Probability', '%', 'p', [.35, .45, .20], 'Bear 35%: spot nickel (US$14,880) is already near the bear path, the last three-year plan missed operating profit by about 32,000, and the matte start has slipped once. Bull 20%: needs nickel up a third, a matte plan that works, and at least the US permit. The weight also stands for half-wins: nickel up without matte, or matte without nickel. The strict test splits them', PINK+' ; '+PLAN),
 wacc=('Discount rate', '%', 'p', .10, 'Project start point for a business of moderate risk. The country and lock-in risk of the mines is in the separate minority discount, and the nodule risk is in the odds, so neither is charged twice', J),
 fx=('Yen per US dollar, from FY28', 'JPY', 'n0', [148, 158, 162], 'Spot 161.95. The company uses 157.94 for the second half. FY26 averaged 150.87. The mines and the nickel price are in dollars', FX+' ; '+DECK),
 php=('Pesos per US dollar, from 2027', 'PHP', 'n1', 62, 'Spot 64.1 (161.95 / 2.5264). Nickel Asia realised 61.34 in nine months of 2026 and 57.22 in 2025', FX+' ; '+NACQ),
 infl=('Rise in yen costs a year', '%', 'p', .02, 'Applied to labour, power, closing cost and head office, and to nickel after FY30', J),
 pinf=('Rise in mine costs a year, pesos', '%', 'p', .03, 'Nickel Asia\'s full cost per tonne rose 10% in nine months of 2026, part of it royalties and fuel. I take less because the peso rate is held flat', NACQ),
 disc=('Discount because the mine stakes are minority holdings that cannot be sold easily', '%', 'p', .25, 'PAMCO cannot set the dividend and I found no agreement that lets it sell to anyone. Studies of shares that cannot be traded average 13% to 45% (IRS job aid). 25% is below the middle because these mines do pay out nearly all profit', IRS),
 wht=('Tax taken from dividends received', '%', '0.0%', .098, 'Current income tax over dividends received by the parent: 9.4% to 9.8% in each of the last four years. It is mostly Philippine withholding tax', YUHO),
 pay=('Share of mine profit paid out', '%', 'p', .98, 'Both mines together paid 11,300M pesos of dividends in 2024 and 2025 on 11,489M of profit', NAC),
 resx=('Saprolite reserves mined, against those reported', 'x', 'n2', [.85, 1.0, 1.25], 'Reported December 2025: 37.0M wet tonnes at Rio Tuba and 76.3M at Taganito. Bull adds conversion of resources. Bear loses some to grade or permits', NAC),
 ren=('Chance Taganito\'s mining right is renewed in 2034', '%', 'p', [.60, .85, .95], 'The right runs 25 years to 2034 and may be renewed for another 25. Rio Tuba\'s was renewed in 2021. Applies to all Taganito profit after 2034', NAC),
 sap_rt=('Rio Tuba: high-grade ore exported, M wet tonnes a year', 'Mt', 'n1', [2.3, 2.5, 2.7], '1.5, 1.6, 1.8 and 2.8 in 2022 to 2025. 1.92 in nine months of 2026 against 2.12 a year before', NAC+' ; '+NACQ),
 lim_rt=('Rio Tuba: low-grade ore sold to the Coral Bay plant, M wet tonnes a year', 'Mt', 'n1', 2.4, '2.7, 2.6, 2.4 and 2.5 in 2022 to 2025. It ends in April 2028: on 21 December 2026 Sumitomo Metal Mining decided to close Coral Bay', NAC+' ; '+CBNC),
 sap_tg=('Taganito: ore exported, M wet tonnes a year', 'Mt', 'n1', [3.8, 4.2, 4.6], '3.2, 3.7, 4.1 and 3.9 in 2022 to 2025. 3.65 in nine months of 2026 against 2.96 a year before', NAC+' ; '+NACQ),
 lim_tg=('Taganito: low-grade ore sold to the plant next door, M wet tonnes a year', 'Mt', 'n1', [4.6, 4.8, 4.9], '4.7, 4.5, 4.5 and 4.9 in 2022 to 2025. Reserves of 47.2M last about ten years', NAC),
 lratio=('Low-grade ore price per US$ of nickel price', 'x', '0.00000', .00070, 'US$18.72, 14.66, 10.50, 10.63 and 12.67 a wet tonne in 2022 to 2026, over nickel of 25,834, 21,521, 16,814, 15,162 and 17,344: between 0.00062 and 0.00073 every year', NAC+' ; '+PINK+' ; '+PINK25),
 prem=('Taganito export price against Nickel Asia\'s average', 'x', 'n2', 1.12, 'Set so that the mine model fits reported profit for 2024, 2025 and nine months of 2026. See MineCheck', NAC),
 cs_rt=('Rio Tuba cost per wet tonne exported, 2025 pesos', 'PHP', 'n0', 1250, 'Fitted on MineCheck, before royalties', NAC),
 cs_tg=('Taganito cost per wet tonne exported, 2025 pesos', 'PHP', 'n0', 950, 'Fitted on MineCheck, before royalties', NAC),
 cl=('Cost per wet tonne of low-grade ore, 2025 pesos', 'PHP', 'n0', 250, 'My split. Much of it comes from stockpiles', J),
 roy_rt=('Rio Tuba: excise and royalties, share of sales', '%', '0.0%', [.09, .08, .08], '5.0% in 2025. The new law adds a royalty of 1% to 5% outside mineral reservations and a windfall tax', NAC+' ; '+NACQ),
 roy_tg=('Taganito: excise and royalties, share of sales', '%', '0.0%', [.115, .105, .105], '9.6% in 2025. It already paid the 5% reservation royalty. The windfall tax is new', NAC+' ; '+NACQ),
 mtax=('Philippine income tax', '%', 'p', .25, 'Effective 24% to 25% at both mines in 2025', NAC),
 real=('Sales value as share of the nickel price', '%', 'p', .95, '95% in FY26 and 94% in the first half, slag included', DECK),
 wmt=('Wet tonnes of ore per tonne of nickel sold', 't', 'n0', 95, 'About 1.6% nickel in dry ore, a third water, 97% recovered. My estimate: ore tonnage is not disclosed', J),
 frt=('Ship and land the ore, US$ a wet tonne', 'US$', 'n0', 15, 'My estimate', J),
 othv=('Power, coal and other variable cost, JPY m a tonne of nickel', 'JPYm', 'n2', 1.75, 'With the ore cost and the fixed cost below, this rebuilds the first half: a loss of 2.5B before stock write-downs against 2.5B reported in the nickel segment', DECK),
 fixp=('Fixed plant cost a year, cash', '$m', 'm', 3800, 'Cost before stock write-downs fell from 38.5B to 16.7B as tonnes fell from 12,393 to 3,962. A line through those points leaves about 6.4B of fixed cost, head office included', YUHO+' ; '+DECK),
 ga=('Head office and research overhead a year, cash', '$m', 'm', 1640, '1,637 in FY26', YUHO),
 lean=('Head office a year once the plant is shut', '$m', 'm', [900, 800, 700], 'A listed holding company with stakes, gas and power sales. My estimate', J),
 sav=('Matte plan: cost saved per tonne of nickel, JPY m', 'JPYm', 'n2', [.10, .35, .70], 'The plan says about 10% off cost, which is 0.4 on a full cost of 4.0, plus cheap recycled feed. In November the company withheld the size. Base close to the 10%. Bull adds the feed and lands near the plan\'s break-even', PLAN+' ; '+QA),
 capc=('Upkeep spending a year while the plant runs', '$m', 'm', 400, '435 in FY26, guidance 303 for FY27', DECK),
 yc=('Year the smelter shuts if there is no nodule work', 'year', 'i', [2030, 2031, 2099], 'Bear: cash gets short and the board has no choice. Base: a review after two years of matte and one more round of seabed rules. Bull: matte covers its costs, so it stays open', J),
 clo=('Closing cost before sale of land, 2026 money', '$m', 'm', [12000, 8000, 6000], 'Not disclosed by the company. Range built on ClosureCost: about 3,600 if only staff and ore contracts are paid, about 12,000 if the site is cleared as at a large aluminium smelter', TOHO+' ; '+MOZ+' ; '+JDI),
 wcl=('Loss on selling stock at closure, share of book', '%', 'p', [.35, .25, .20], 'Stock of 6,952. Finished metal sells. Ore and work in process do not fetch cost', J),
 land=('Land sold two years later, share of book', '%', 'p', [.3, .5, .7], 'Land book value 3,622 for about 600,000 square metres of port-side land in Hachinohe', YUHO),
 pn=('Chance the nodule work goes ahead on terms PAMCO can accept', '%', 'p', [.02, .10, .45], 'Six gates: US permit, US waiver for processing abroad, TMC\'s money, a signed contract, PAMCO\'s board, seabed politics. At 70% each that is 12%. The company says it cannot say when it will invest, and that long delay would make it reconsider', QA+' ; '+TMC),
 yd=('Year of the nodule decision; refit takes that year and the next', 'year', 'i', [2031, 2030, 2029], 'The US permit is hoped for by the end of 2027. The 2025 study has the furnace rebuilt by the third quarter of 2028. PAMCO waits for international rules', TMC+' ; '+TRS+' ; '+QA),
 refit=('Cost to refit the furnace and add plant, 2026 money', '$m', 'm', [14000, 12000, 10000], 'Not disclosed. The plan holds 16,000 over seven years for upkeep and nodules together. Upkeep at 400 a year leaves about 13,000', PLAN),
 share=('Share of the refit paid by TMC or the state', '%', 'p', [0, .25, .50], 'TMC says it would be fair to contribute. A state grant of up to half is possible and not promised. PAMCO is responsible today', TMC),
 nv=('Nodules processed a year, M wet tonnes', 'Mt', 'n1', [.8, 1.0, 1.3], 'One line is planned at 1.3. TMC expects 1.0 in its first year', PLAN),
 fee=('Processing fee, US$ a wet tonne, before the refund of the refit', 'US$', 'n0', [130, 150, 170], '170 quoted by TMC\'s chief executive for early years at small scale. Its study implies 130. Indonesia is 80. At cost plus a margin, the fee level matters little to profit', TMC+' ; '+TRS),
 mk=('Profit margin on cost', '%', 'p', [.08, .10, .15], '15% is the placeholder in the 2023 study, not agreed', TRS),
 rec=('Share of PAMCO\'s refit money returned through the fee over five years', '%', 'p', [.5, .8, 1.0], 'The 2023 formula returns capital in five years. It is not in a contract', TRS),
 nl=('Years the nodule work lasts', 'yrs', 'i', [8, 10, 15], 'TMC calls Japan the route until a plant in Texas is ready', TMC),
 absb=('Share of head office cost the nodule fee covers', '%', 'p', [.3, .5, .7], 'My estimate', J),
 sowa=('Pacific Sowa (45.2%): worth against its share of net assets, 7,420', 'x', 'n2', [.60, .75, .90], 'It earned 1,217 for PAMCO in FY26, 6.1 times earnings at book. Unlisted, so the same 25% cut in the base case', FB),
 mir=('MiRESSO (beryllium start-up): worth against cost, 1,521', 'x', 'n2', [.2, .6, 1.2], 'Bought in 2025. No sales yet', PM+'20250807030453-1.pdf'),
 sell=('Other stakes sold when the plant shuts (1 = yes)', '#', 'i', [1, 0, 0], 'In the bear case cash alone does not pay for closing. A board would sell the listed and unlisted stakes before it sold new shares near the low', J),
 doe=('Dividend as share of equity at the last year end', '%', '0.0%', .037, 'Policy is 4%. The declared 130 a share for FY27 is 3.6% of equity', H1),
 floor=('Cash level below which the dividend is cut', '$m', 'm', 6000, 'The company paid nothing for two years when cash fell to about 17,000 in FY23, so this is generous', J),
)
f = lambda *a: list(a)
def path(*a): return f(*a)+[round(a[-1]*1.02**(k+1), 1) for k in range(11-len(a))]
# key: (label, unit, format, [bear], [base], [bull] or one list, reasons, source, seed)
Y = dict(
 lme=('Nickel price, US$ a tonne', 'US$', 'n0', path(15300, 14000, 13800, 14000), path(15500, 16000, 16500, 17000), path(15900, 17500, 19000, 20300), ['Spot is 14,880 and a study group sees a larger surplus in 2027. Falls 6% more, then rises with costs', 'Half way between spot and the World Bank forecast of 17,250 for 2027, then up to 17,000 by FY30. Every case uses one path for both the mines and the smelter', 'The World Bank forecast for 2027, then up to the 20,295 long-run price in TMC\'s 2025 study'], PINK+' ; '+WB+' ; '+TRS, 15234),
 ratio=('Export ore price per US$ of nickel price (US$ a wet tonne)', 'x', '0.00000', f(.0021, .0019, .0017)+[.0016]*8, f(.0023, .0022, .0021)+[.0020]*8, f(.0024, .0023)+[.0021]*9, ['Back to the 2022 to 2024 level: 0.00152, 0.00142, 0.00163', 'Between that and today\'s 0.00228. Indonesia\'s quotas lifted ore well above its usual level. I let half of that fade', 'Most of the gain stays'], NAC+' ; '+NACQ+' ; '+PINK, .00238),
 vol=('Nickel sold by the smelter, tonnes', 't', 'n0', f(1956, 3800)+[3600]*9, f(1956, 3800)+[4500]*9, f(1956, 3900, 5500)+[6500]*8, ['No growth', 'Guidance is 1,956 for the half. Matte feed starts in the second half of FY28, one slip after the plan. Volume rises a little', 'Recycled feed adds up to 2,500 tonnes'], DECK+' ; '+QA, 3962),
 w_sav=('Share of the matte saving in place', '%', 'p', f(0, .5)+[1.0]*9, None, None, 'Matte feed starts between October 2027 and March 2028', QA, 0),
 r_gas=('Gas sales', '$m', 'm', f(360, 720)+[round(720*1.01**k, 1) for k in range(1, 10)], None, None, 'Sales to others only: 711 in FY26 and 363 in the first half of FY27', DECK, 711),
 r_oth=('Power, calcium and other sales', '$m', 'm', f(180, 300, 400)+[500]*8, f(250, 500, 800, 1000, 1200)+[1400]*6, f(300, 900, 1800, 2600, 3200)+[3500]*6, ['Stays tiny', 'A third of the plan\'s 3,500 of power sales plus calcium products', 'The plan, two years late'], PLAN+' ; '+DECK, 42),
 g_oth=('Profit of gas, power, calcium and other', '$m', 'm', f(-200, -300)+[-150]*9, f(-200, -250, -100)+[0]*8, f(-200, -100, 100)+[300]*8, ['-212 in the first half of FY27. These lines keep losing a little', 'Reaches break-even', 'Plan: about 500 from power and 162 from calcium by FY32. I take half'], PLAN+' ; '+DECK, -156),
 div0=('Mine profit share and dividends for the open half only', '$m', 'm', f(4300)+[0]*10, f(4800)+[0]*10, f(5200)+[0]*10, ['A weak last quarter', 'July to September is known: PAMCO\'s share was about 1,190M pesos, or 2,900. A quarter in the rainy season adds about 1,000. Last year\'s second half brought in 5,463', 'A strong last quarter'], NACQ+' ; '+H1, 0),
 sowa_p=('Pacific Sowa and small affiliates: profit share', '$m', 'm', f(550)+[1100]*10, None, None, '1,217 in FY26. Half is paid as dividends, my estimate', FB, 1217),
)
OTH = dict(cash=18073, interim=1131, minor=226, sowa=7420, amita=2058, nac=1273, mir=1521, small=493, inv=6952, land=3622)     # balance sheet 30 Sep 2026; interim dividend 65 yen x 17.395M paid 3 Dec 2026; Amita 32.2% of 6.39B market value on 24 Dec 2026
