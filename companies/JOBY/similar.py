"""Counts what became of companies like Joby and writes data/processed/similar_companies.csv and similar_counts.json. The rule is in data/spot_check.md part 3 and was written before the count."""
import csv, json, statistics as st; from pathlib import Path
R = Path(__file__).resolve().parents[2]; P = R/'companies/JOBY/data/processed'
W = 'data/research.md section B'; TC = 'https://techcrunch.com/2025/09/07/hyundais-evtol-startup-supernal-pauses-work-following-ceo-and-cto-departures'; CT = 'https://cleantechnica.com/2025/09/11/from-kitty-hawk-to-supernal-the-shrinking-future-of-evtols/'
# list 1: new makers of a new aircraft. got = certificate reached
A = [('Cirrus', 'yes', 'Bull', 'Near failure, sold in 2011. 721 aircraft in 2006, 797 in 2025, mostly propeller planes. US$139M profit in 2025', W), ('Robinson', 'yes', 'Bull', 'Over 12,000 helicopters since 1979', W), ('Columbia (Lancair)', 'yes', 'Bear', 'Bankrupt 2007', W), ('Adam', 'yes', 'Bear', 'Closed 2008', W),
     ('Sino Swearingen SJ30', 'yes', 'Bear', 'Bankrupt 2010', W), ('Eclipse', 'yes', 'Bear', '161 delivered in 2008, 260 in all, bankrupt that November', W), ('Honda Aircraft', 'yes', 'Base', '11 to 37 jets a year, still aims for a profit', W), ('Epic', 'yes', 'Base', 'About 100 built in six years', W), ('EHang', 'yes', 'Base', 'Certified in China. Three aircraft in Q3 2026 against 45', W),
     ('Lilium', 'no', 'Bear', 'Insolvent. Patents sold for EUR 18M', 'https://www.knobbe.com/?p=62675'), ('Volocopter', 'no', 'Bear', 'Insolvent December 2024, bought by Wanfeng', 'https://en.wikipedia.org/wiki/Volocopter'), ('Kitty Hawk', 'no', 'Bear', 'Closed 2022', CT), ('Supernal (Hyundai)', 'no', 'Bear', 'Work paused September 2025', TC), ('Eviation', 'no', 'Bear', 'Work suspended', 'https://en.wikipedia.org/wiki/Eviation_Alice'), ('Zunum', 'no', 'Bear', 'Closed after staff cuts in 2018', 'https://en.wikipedia.org/wiki/Zunum_Aero')]
# list 2: makers of new vehicles, batteries, sensors, rockets and power machines, typed before I looked at any return. Joby itself is left out
NEW = 'NKLA WKHS RIDE FUV PLUG TSLA FSR GOEV LAZR VLDR QS RKLB ACHR EOSE FCEL BE LCID PTRA CHPT BLNK ASTS SPIR SSYS XONE DM MKFG VLD MVIS EVEX ENVX SES MVST OUST AEVA ENPH AMSC WPRT MXWL SOLO'.split()
C = list(csv.DictReader(open(R/'screen/frontier/calibration.csv'))); f = lambda v: None if v in ('', 'NOT YET') else 1+float(v); case = lambda x: 'Bear' if x <= .5 else 'Bull' if x >= 2 else 'Base'
rows = [('1 new aircraft makers', a, 'certificate' if g == 'yes' else 'no certificate', '', c, h, u) for a, g, c, h, u in A]
for t in NEW:
    for tag, key, cut, y in (('2 listed hardware makers, 5 years', 'return_5y', 500, 'five'), ('4 same makers, 3 years, runs one to four', 'return_3y', 1000, 'three')):
        v = [f(r[key]) for r in C if r['ticker_then'] == t and r['type'] == 'loss-making' and float(r['value_then_usd_m']) >= cut and f(r[key]) is not None]
        if v: rows.append((tag, t, f'{len(v)} start years', round(st.mean(v), 3), case(st.mean(v)), f'average worth after {y} years, start = 1', 'screen/frontier/calibration.csv'))
rows.sort(key=lambda r: r[0])
B = [f(r['return_5y']) for r in C if r['type'] == 'loss-making' and 1500 <= float(r['value_then_usd_m']) <= 8000 and f(r['return_5y']) is not None]
with open(P/'similar_companies.csv', 'w', newline='') as h: w = csv.writer(h); w.writerow('list company detail worth case what_happened source'.split()); w.writerows(rows)
sh = lambda L: [round(sum(c == k for c in L)/len(L), 4) for k in ('Bear', 'Base', 'Bull')]
c1 = [a[2] for a in A if a[1] == 'yes']; ever = .775; s1 = sh(c1); l1 = [round(ever*s1[0]+1-ever, 4), round(ever*s1[1], 4), round(ever*s1[2], 4)]
l2 = sh([r[4] for r in rows if r[0][0] == '2']); l3 = sh([case(x) for x in B]); av = [round(sum(x)/3, 4) for x in zip(l1, l2, l3)]; o = dict(certified=s1, certified_n=len(c1), list1=l1, all1=sh([a[2] for a in A]), list2=l2, n2=sum(r[0][0] == '2' for r in rows), list3=l3, n3=len(B), average=av, median3=round(st.median(B), 3), mean3=round(st.mean(B), 3))
old = [r for r in rows if r[0][0] == '4']; o['old2'] = sh([r[4] for r in old]); o['old2_n'] = len(old); two = [float(r[3]) for r in rows if r[0][0] == '2']; o['mean2'] = round(st.mean(two), 3); o['old2_mean'] = round(st.mean(float(r[3]) for r in old), 3); o['fail5'] = round(st.mean(x for x in two if x <= .5), 3); fail = [float(r[3]) for r in old if r[4] == 'Bear']; o['fail_worth'] = round(st.mean(fail), 3); o['fail_n'] = len(fail); srt = sorted(B); n = len(srt); k = lambda a, b: round(st.mean(srt[int(a*n):int(b*n)]), 3); o['record_worth'] = [k(0, .5), k(.5, .83), k(.83, 1)]
(P/'similar_counts.json').write_text(json.dumps(o, indent=1)); print(json.dumps(o, indent=1)); [print(r[1], r[3], r[4]) for r in rows if r[0][0] == '2']
