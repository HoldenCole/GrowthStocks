"""Every assumption for Precision BioSciences (DTIL), used by model.py (the workbook) and independent_check.py (the second calculation).
US$ millions unless stated. Three values = bear, base, bull. After a change: run independent_check.py, then shared/scripts/build.py DTIL."""
CASES = ('Bear', 'Base', 'Bull')
Y0, YN = 2026, 2050                                             # 2026 = fourth quarter only
SCAL = dict(
    prob=[.40, .42, .18], wacc=[.11]*3,
    p2=[.15, .35, .55], p3=[.50, .60, .68], pa=[.85, .90, .93], L=[2034, 2033, 2032],                 # hepatitis B odds and first sales year
    us0=[144]*3, elig=[.75]*3, new=[.03]*3, drain=[.03, .02, .01], leave=[1]*3, up_=[.017, .040, .072], ramp=[7, 6, 5],                    # thousand US patients
    jp0=[687.3]*3, cn0=[5076]*3, exf=[.50, .70, .85], cnu=[.0005, .0020, .0045],
    cure=[.20, .30, .45], hp=[45, 75, 115], jpx=[25, 34, 47], cpx=[6, 9, 13], infl=[.02]*3, xr=[.10, .15, .20], upf=[0, 30, 80],
    cog=[.20, .15, .10], roy=[.05]*3, selv=[.12, .10, .08], fix=[60, 70, 85], exyr=[12]*3, ero=[.25]*3,
    pd1=[.08, .15, .22], pd2=[.25, .30, .33], dL=[2032]*3, dpk=[.06, .12, .22], dpx=[1.8, 2.2, 2.6], dfix=[20, 25, 30], vou=[100, 150, 200],
    q_to=[.15, .30, .50], qe=[0, .04, .10], pe=[.30, .50, .70], sh_b=[.80]*3, bcap=[4700]*3, bsw=[1, 19, 7], sh_l=[.25]*3, keep=[.40, .60, .80], wu=[18, 18, 18], disc=[.12, .10, .08], staff=[.045, .04, .035], minc=[25, 30, 35],
    tax=[.25]*3, nol0=[170]*3, lim=[.8]*3, yld=[.038]*3, kwc=[.20]*3)
B = lambda a, b, c: dict(Bear=a, Base=b, Bull=c)
# ---- partner income, contract by contract: (contract, step, amount, chance, what it adds in FY26 ... FY36 after the odds and Servier's share)
_at = lambda y, a, p, keep: [round(a*p*keep, 4) if 2026+j == y else 0 for j in range(11)]
_ro = lambda y0, sales, rate, p, keep: [round(sales*min(1, max(0, (2026+j-y0+.5)/4))*rate*p*keep, 4) for j in range(11)]
SERV_KEEP = .75; SHOW = dict(Bear=.4, Base=1, Bull=1.8)
P1A, P2A, P3A, PAA = .552, .314, .653, .941; P3O, PAO = .477, .920; GT2 = .193                      # BIO: autoimmune steps, cancer steps, gene therapy from Phase 2 to approval
PARTNER = [
    ('TG, azer-cel in multiple sclerosis', 'Phase 2 starts, 2028', 10, P1A, _at(2028, 10, P1A, SERV_KEEP)),
    ('TG, azer-cel in multiple sclerosis', 'Phase 3 starts, 2031', 20, P1A*P2A, _at(2031, 20, P1A*P2A, SERV_KEEP)),
    ('TG, azer-cel in multiple sclerosis', 'Approval, 2035', 60, P1A*P2A*P3A*PAA, _at(2035, 60, P1A*P2A*P3A*PAA, SERV_KEEP)),
    ('TG, azer-cel in multiple sclerosis', 'Royalty of 10% and sales payments on 400 a year', 400, P1A*P2A*P3A*PAA, _ro(2035, 400, .14, P1A*P2A*P3A*PAA, SERV_KEEP)),
    ('Imugene, azer-cel in lymphoma', 'Late trial starts, 2028', 15, .30, _at(2028, 15, .30, SERV_KEEP)),
    ('Imugene, azer-cel in lymphoma', 'Approval, 2032', 50, .30*P3O*PAO, _at(2032, 50, .30*P3O*PAO, SERV_KEEP)),
    ('Imugene, azer-cel in lymphoma', 'Royalty of 12% and sales payments on 150 a year', 150, .30*P3O*PAO, _ro(2032, 150, .16, .30*P3O*PAO, SERV_KEEP)),
    ('iECURE, OTC deficiency in babies', 'Approval, 2030', 10, GT2, _at(2030, 10, GT2, 1)),
    ('iECURE, OTC deficiency in babies', 'Royalty of 5% on 60 a year', 60, GT2, _ro(2030, 60, .05, GT2, 1))]
SERIES = dict(                                                  # FY26 (fourth quarter), FY27 ... FY36
    hdev=B([3.5, 15, 17, 40, 65, 65, 45, 20, 10, 8, 8], [3.5, 17, 21, 60, 75, 60, 25, 10, 10, 10, 10], [3.5, 19, 26, 80, 90, 45, 15, 12, 12, 12, 12]),
    ddev=[3.5, 14, 13, 30, 35, 25, 10, 8, 8, 8, 8], dfu=[0, 0, 3]+[0]*8,
    res=B([5.4, 21, 20, 20, 19, 18, 16, 14, 12, 10, 10], [5.4, 22, 23, 26, 27, 28, 26, 20, 18, 16, 15], [5.4, 23, 25, 30, 33, 35, 35, 34, 34, 34, 34]),
    gna=B([5.5, 21, 20, 20, 20, 20, 20, 22, 22, 22, 22], [5.5, 22, 22, 23, 24, 25, 28, 30, 31, 32, 33], [5.5, 22, 23, 25, 28, 32, 35, 37, 39, 41, 43]),
    sbc=B([2.8, 9, 6, 6, 6, 6, 6, 7, 7, 7, 7], [2.8, 11, 10, 10, 10, 11, 12, 12, 13, 13, 13], [2.8, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22]),
    part={n: [round(SHOW[n]*sum(x[4][j] for x in PARTNER), 2) for j in range(11)] for n in CASES},
    capex=[.05]+[.3]*10, atm=B([0, 10, 10]+[0]*8, [0, 15, 15]+[0]*8, [0, 25, 0]+[0]*8),
    pxi=B([1, .55, .25, .081, .085, .089, .095, .102, .109, .117, .125], [1, .82, .58, .47, .51, .55, .59, .63, .67, .72, .77], [1, 1.40, 2.40, 3.49, 3.85, 4.22, 4.60, 5.00, 5.40, 5.85, 6.28]))
# ---- share count and claims
BASIC = 38.170796+5.893964; RSU = 3.028292; W1, K1 = 6.1075, 7.25; W2, K2 = 2.5, 20.0; OPT = (.146113, 151.40)
PRICE = 7.52; VAL = '2026-12-24'; OFFER = 116.5; CASH0 = 108.18; LOAN, LOANP, LOANF, RATE = 22.424, 22.5, .225, .0569; SERV = 10.0
ZONE = [.11, .13, .09]                                            # discount rate: as used, low, high. Deal prices follow, because they are a share of what the drug is worth
FRONT = dict(years=14, rev=4500, margin=.42, mult=11, shares=95, odds=0)   # the old big idea. Left out: it is worth no more than the bull case with the drug approved. Odds of zero take it out of every sum. See data/spot_check.md
