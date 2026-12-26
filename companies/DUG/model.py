"""DUG Technology (ASX: DUG) model configuration. Statements in A$ millions; the business is modelled in US$ millions and converted at one stated rate.
Flow: orders and contracts (US$) -> revenue by line -> costs -> machines bought (contracts, imaging, five-year replacement) -> leases -> cash.
Leased machines and buildings count as capital spending on the day they arrive and as debt until repaid.
Sources: data/research.md, data/processed/accounts.csv, facts.csv and segments.csv."""
import csv, sys
from collections import defaultdict
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'shared/scripts'))
from modelkit import Row, CASES, L, F
import market
HERE = Path(__file__).parent; P = HERE/'data/processed'
D = 'https://dug.com/wp-content/uploads/'
AR26 = D+'2026/08/260827_DUG_FY26_Consolidated_Annual_Report_ASX.pdf'
UPD = D+'2026/11/291116_DUG_Trading_Update_Revenue_up_49_and_Contracted_Revenue_up_52_to_US103.4_million_ASX.pdf'
EPIC = D+'2025/09/250916_DUG_First_year_purchase_order_received_with_material_upgrade_to_contract_value_ASX.pdf'
NOC2 = D+'2026/08/260826_DUG_US9.3_million_Software_and_HPC_Infrastructure_Award_ASX.pdf'
NOC3 = D+'2026/11/261109_US33.7_million_Software_and_HPC_Infrastructure_Award_ASX.pdf'
REL26 = D+'2026/08/260827_DUG_FY26_Financial_Results_Release_ASX.pdf'
SHR = D+'2026/10/261012_DUG_Appendix_3H_ASX.pdf'
NOM = D+'2026/10/271021_DUG_Notice_of_Annual_General_Meeting_ASX.pdf'
CONS = 'https://stockanalysis.com/quote/asx/DUG/forecast/ (last updated 17 Nov 2026)'
RBA = 'RBA F11.1, 24 Dec 2026, shared/data/raw/rba_fx.csv'
PWC = 'https://taxsummaries.pwc.com/australia/corporate/deductions (reviewed 16 Dec 2026)'
PWR = 'https://taxsummaries.pwc.com/australia/corporate/tax-credits-and-incentives (reviewed 16 Dec 2026)'
CGG = 'https://www.sec.gov/Archives/edgar/data/0001037962/000119312517151788/d295758d20f.htm (CGG 20-F for 2016)'
TGSR = 'https://www.tgs.com/press-releases/tgs-announces-q4-2025-results'
VIR = 'https://stockanalysis.com/news/pr/187-viridien-2026-third-quarter-results/'
BRB = 'https://josephnoko.com/wp-content/uploads/2024/04/The-Base-Rate-Book-Michael-Mauboussin.pdf'
SEG, JUDG, PEER = 'data/processed/segments.csv', 'Judgment', 'stockanalysis.com statistics pages, 26 Dec 2026, data/raw/peers'
FX = 0.6519  # US$ per A$1
X = '/Inputs!$E$15'
US = lambda v: f'={round(v, 4)}{X}'


# ---------- reported accounts
def accounts():
    d = defaultdict(dict)
    for x in csv.DictReader(open(P/'accounts.csv')):
        try: d[x['period']][x['line']] = float(x['value_usd'])/1e6
        except ValueError: pass
    s = defaultdict(dict)
    for x in csv.DictReader(open(P/'segments.csv')):
        try: s[x['period']][x['item']] = float(x['value'])/1e3
        except ValueError: pass
    return d, s

MC = {'FY25': 2.4, 'FY26': 4.1, 'H1FY25': 1.2, 'H1FY26': .5}   # shared surveys. Full years reported; the half-year split is mine (FY26: 2.6 of 4.1 came in Q4)
SBC = {'FY26': .977}

def history():
    d, s = accounts(); g = lambda q, k: q.get(k, 0) or 0; A, Q, src = {}, {}, []
    shares = {'FY21': 97, 'FY22': 113, 'FY23': 118, 'FY24': 119, 'FY25': 129.3, 'FY26': 134.8}
    flow = ['revenue', 'other_income', 'd_and_a', 'employee_benefits', 'other_expenses', 'operating_profit', 'finance_income', 'finance_expense', 'net_finance_expense', 'profit_before_tax', 'tax_expense', 'net_profit', 'cash_from_operations', 'capex_ppe', 'capex_intangibles', 'cash_from_investing', 'share_issue_proceeds', 'loan_share_plan', 'share_issue_costs',
            'borrowing_and_lease_proceeds', 'convertible_proceeds', 'convertible_costs', 'borrowing_repaid', 'lease_principal_paid', 'lease_interest_paid', 'convertible_interest_paid', 'debt_interest_paid', 'cash_from_financing', 'net_change_cash', 'fx_on_cash', 'borrowing_costs', 'shareholder_loan_repaid']
    def line(p, i, seg, mc, bal, end, sh):
        st, ot, da = -i['employee_benefits'], -i['other_expenses'], -i['d_and_a']; sb = SBC.get(p, .012*i['revenue'])/(1 if p in SBC or 'FY' == p[:2] else 1)
        if p == 'H1FY26': sb = .45
        if p == 'H2FY26': sb = .977-.45
        intr = g(i, 'lease_interest_paid')+g(i, 'debt_interest_paid')+g(i, 'convertible_interest_paid'); cfo = i['cash_from_operations']+intr; cap = -(g(i, 'capex_ppe')+g(i, 'capex_intangibles')); cfi = i['cash_from_investing']+cap
        eq = g(i, 'share_issue_proceeds')+g(i, 'loan_share_plan')+g(i, 'share_issue_costs'); dc = i['net_change_cash']+g(i, 'fx_on_cash'); coth = i['cash_from_financing']-intr-eq
        h = dict(seg_svc=seg['rev_services']-mc, seg_mc=mc, seg_sw=seg['rev_software'], seg_hpc=seg['rev_hpcaas'], rev=i['revenue'], cogs=.6*st+.4*ot+.85*da, rnd=.25*st, sga=.15*st+.6*ot+.15*da, other_opex=-i['other_income'], int_exp=-i['finance_expense'] if i.get('finance_expense') else -i['net_finance_expense'], int_inc=g(i, 'finance_income') if i.get('finance_expense') else 0,
                 tax=-i['tax_expense'], da=da, sbc=sb, cfo=cfo, capex=cap, acq=0, cfi_oth=cfi, equity_iss=eq, cff_oth=coth, fx=g(i, 'fx_on_cash'))
        z = {k: US(v) for k, v in h.items()}
        z.update(shares_wtd=sh, ebit_rep=f"{i['operating_profit']:.4f}{X}", ni_rep=f"{i['net_profit']:.4f}{X}", dcash_rep=f"{dc:.4f}{X}")
        oi = i['other_income']; z['k_cred'] = US(oi); z['k_ebitx'] = US(i['operating_profit']-oi); lease = -(g(i, 'lease_principal_paid')+g(i, 'lease_interest_paid')); z['k_lease'] = US(lease)
        z['k_after'] = US(i['cash_from_operations']-cap-lease)
        if bal:
            b = bal; debt = g(b, 'borrowings_current')+g(b, 'borrowings_non_current')+g(b, 'lease_liabilities_current')+g(b, 'lease_liabilities_non_current'); ap = b['payables']
            if end == '2026-06-30': debt += MACH; ap -= MACH
            bb = dict(cash=b['cash'], ar=b['receivables']+b['contract_assets'], inv=0, oca=b['prepayments']+g(b, 'tax_receivable')+g(b, 'other_current_assets'), ppe=b['ppe']+b['right_of_use_assets'], intang=b['intangibles'], goodwill=0, onca=g(b, 'other_non_current_assets')+g(b, 'deferred_tax_asset'),
                      ap=ap, cl=g(b, 'contract_liabilities'), ocl=g(b, 'tax_payable')+g(b, 'provisions_current'), debt=debt, oncl=g(b, 'provisions_non_current'), equity=b['total_equity'])
            z.update({k: US(v) for k, v in bb.items()}); z['assets_rep'] = f"{b['total_assets']:.4f}{X}"
        return z
    urls = {}
    for x in csv.DictReader(open(P/'accounts.csv')): urls.setdefault(x['period'], (x['source_url'], x['page']))
    for y in range(21, 27):
        p = f'FY{y}'; e = f'20{y}-06-30'; A[e] = line(p, d[p], s[p], MC.get(p, 0), d[p], e, shares[p])
        for k in ('revenue', 'operating_profit', 'net_profit', 'cash_from_operations', 'total_assets', 'total_equity'): src.append((k, 'Annual', e, d[p][k]*1e6, 'US$, as reported', 'Annual report', urls[p][0], f'20{y}'))
    for y in range(24, 27):
        a, b = d[f'H1FY{y}'], d[f'FY{y}']; h2 = {k: b.get(k, 0)-a.get(k, 0) for k in flow}
        if not a.get('finance_expense'): h2['finance_expense'] = 0
        sa, sb_ = s[f'H1FY{y}'], s[f'FY{y}']; s2 = {k: sb_[k]-sa[k] for k in ('rev_services', 'rev_software', 'rev_hpcaas')}
        m1 = MC.get(f'H1FY{y}', 0); Q[f'20{y-1}-12-31'] = line(f'H1FY{y}', a, sa, m1, a, f'20{y-1}-12-31', shares[f'FY{y}']); Q[f'20{y}-06-30'] = line(f'H2FY{y}', h2, s2, MC.get(f'FY{y}', 0)-m1, b, f'20{y}-06-30', shares[f'FY{y}'])
        src.append(('revenue', 'Half', f'20{y-1}-12-31', a['revenue']*1e6, 'US$, as reported', 'Half-year report', urls[f'H1FY{y}'][0], f'20{y}'))
    return {'A': A, 'Q': Q}, src

MACH = 12.875   # machines received 30 June 2026, inside payables, financed after year-end. Moved to debt


def config():
    date, price = market.close('DUG'); H, src = history(); ser, B = [], lambda b, m, u: {'Bear': b, 'Base': m, 'Bull': u}
    def s(k, lab, u, f, v, why, so=JUDG, seed=None):
        n = 10; v = {c: (list(x)+[x[-1]]*n)[:n] for c, x in v.items()} if isinstance(v, dict) else ([v]*n if not isinstance(v, (list, tuple)) else (list(v)+[v[-1]]*n)[:n])
        ser.append((k, lab, u, f, v, why, so) + ((seed,) if seed is not None else ()))
    # ---- imaging
    s('mk_g', 'Outside imaging work: growth before rivals', '%', 'p', B([0, -.12, -.30, .06, .16, .08, .04, .02, .02], [0, .03, .03, .02, .02, .02, .02, .02], [0, .05, .05, .04, .04, .03, .03, .03]),
      ['One oil bust. Together with the price and share lines, imaging sales fall about 40% in two to three years. CGG imaging fell 42% from 2014 to 2016 (US$697M to 401M). DUG services fell 38% from FY20 to FY22', 'About inflation. New recordings need imaging, and rivals report more ship orders in 2026. But some clients now do the work themselves', 'More new recordings and more buyers in new regions'], CGG+' ; dossier section I')
    s('mk_p', 'Price change forced by rivals', '%', 'p', B([-.01, -.04, -.04, -.02, -.01], [0, -.01, -.01, -.01, -.01], [0]),
      ['TGS and SLB sell the same class of method and cut prices to fill machines in a bust', 'TGS and SLB have like methods since July and August 2026, so the premium wears off slowly', 'DUG stays ahead by a year or so and keeps its price'], 'https://www.slb.com/newsroom/updates/2026/2026-0818-slb-launch-qi-fwi ; https://www.tgs.com/hubfs/2026%20Articles/fb2026046.pdf')
    s('mk_s', 'DUG share of outside imaging awards', '%', 'p', B([.060, .058, .056, .055, .055], [.066, .067, .067, .066, .065, .064], [.072, .078, .083, .087, .090]),
      ['Bigger rivals bundle imaging with their own surveys', 'My count: 8.4% in FY25, 5.2% in FY26, 6.6% at the yearly pace of July to 12 November 2026. Held near the latest pace, then a slow leak to rivals and to clients who rent the tools', 'Back above the FY25 share as new recordings arrive. DUG itself aims for above 10%'], 'Orders = sales + change in order book, '+SEG+' ; '+UPD)
    s('mk_c', 'Share of work in hand and new orders done in the year', '%', 'p', B([.58, .58, .60], [.58, .60], [.59, .60]), 'FY23 59%, FY24 60%, FY25 50%, FY26 64%', SEG)
    # ---- shared surveys
    s('mc_n', 'Shared surveys: new projects sold in the year', '#', 'n2', B([5, 3, 2, 2.5, 3.5, 4], [6, 5, 5.5, 6, 6, 6, 6, 6], [6.5, 7, 8, 9, 10, 10, 10]), ['Buyers stop paying up front in a bust', 'Twelve projects under way in November 2026, all begun in about two years', 'A steady line of new projects with old-data owners'], UPD)
    s('mc_e', 'Shared surveys: early sales per new project', 'US$m', 'n2', B([1.7, 1.2, 1.0, 1.1, 1.3], [1.9, 1.8, 1.8, 1.85, 1.9, 1.95, 2.0, 2.05], [2.1, 2.1, 2.2, 2.3, 2.4]), 'US$7.6M in four months from twelve projects at different stages. No figure per project is published', UPD)
    s('mc_l', 'Shared surveys: late sales per finished project a year', 'US$m', 'n2', B([.25, .15, .10, .12, .15], [.35, .30, .27, .25, .24, .23, .22], [.40, .38, .36, .34, .33]), 'My guess. No figure exists. Falls as the library ages', JUDG)
    s('mc_up', 'Shared surveys: spending up front, % of their sales', '%', 'p', B([.225, .225, .225, .20, .175, .15], [.15], [.15]), 'My guess: no source gives it. No survey asset is on the balance sheet and the staff who make the surveys are already in my costs, so I count half of my first guess. TGS spent half of its sales, but it records new data at sea and DUG reworks old data, often paid for first by buyers', TGSR)
    # ---- contracts
    s('ct_pet', 'Contract: PETRONAS, first term', 'US$m', 'n2', [14.35, 14.2, 2.9, 0], '14.9 in year one, then 14.2 a year, to about September 2028. Includes the part that goes to Cegal', EPIC, 11.6)
    s('ct_n2', 'Contract: oil company, US$9.3M over two years', 'US$m', 'n2', [4.27, 4.65, .38, 0], 'From the first quarter of FY27. I start it on 1 August 2026', NOC2, 0)
    s('ct_n3', 'Contract: oil company, US$33.7M over four years', 'US$m', 'n2', [5.4, 8.43, 8.43, 8.43, 3.01, 0], 'Signed November 2026, equipment already in place. Even spread', NOC3, 0)
    s('nw', 'New hosted contracts won: yearly value', 'US$m', 'n2', B([.5, 1, 1, 2, 2.5, 3], [1, 5, 5, 5.5, 5.5, 6, 6, 6], [1.5, 8, 8, 8.5, 9, 9, 9]), ['State buyers wait in a bust', 'Three awards worth 27 a year came in 14 months to November 2026. I count on one mid-sized award a year', 'An award the size of November 2026 every year'], EPIC+' ; '+NOC3)
    s('nw_x', 'New hosted contracts: value lost each year', '%', 'p', B([.20], [.12], [.08]), 'Prices of computing fall and contracts last two to four years. No record exists yet', JUDG)
    s('sw_g', 'Software licenses outside hosted contracts: growth', '%', 'p', B([-.03, -.12, -.08, 0, .03], [.03, .06, .06, .06, .06, .05], [.06, .11, .11, .10, .10, .08, .07, .06]), 'All software grew 33% in FY26, but I put most of that in the PETRONAS contract. FY22 to FY25: 6.1, 6.6, 7.3, 8.3', SEG)
    s('od', 'Other rented computing', 'US$m', 'n2', B([4.5, 2.5, 2, 2, 2.2], [5, 4.2, 4.4, 4.6, 4.8, 5, 5.2, 5.4, 5.6, 5.8], [5.5, 6, 7, 8.2, 9.5, 11, 12.5, 14, 15.5, 17]), 'What is left of computing sales after the contracts. 2.8 in FY26 and about 2.8 in July to October 2026. Bull includes some buyers outside oil', SEG+' ; '+UPD, 2.8)
    # ---- costs
    I3 = lambda a, g: [round(a*(1+g)**i, 2) for i in range(10)]
    I5 = lambda a, g, h=.07: [round(a*(1+g)**min(i, 4)*(1+h)**max(i-4, 0), 2) for i in range(10)]   # bull: overhead grows with success
    s('dl_f', 'Delivery staff: fixed part', 'US$m', 'n2', B([11, 10.4, 7.39, 6.86, 6.95, 7.13, 7.22, 7.39, 7.57, 7.66], I3(11, .03), I5(11.3, .09)), 'DUG cut cash costs from US$43.1M to 34.8M in FY22. At sales of US$51M to 66M in FY23 to FY25 they were 38M to 52M. Bear follows that record, plus wage growth. With the variable part this gives 23.0 in FY26, my 60% share of staff cost, and the July to October 2026 pace. The company does not split staff by task', AR26)
    s('dl_v', 'Delivery staff: part that moves with imaging', '%', 'p', B([.25], [.24], [.235, .23]), 'Judgment. Falling imaging frees staff only in part', JUDG)
    s('rd', 'Research staff', 'US$m', 'n2', B([10, 9.6, 6.86, 6.51, 6.6, 6.78, 6.86, 7.04, 7.13, 7.3], I3(10.3, .045), I5(10.6, .13)), 'About 9.6 in FY26: the research credit of 4.3 divided by a rate of about 45%. Grows to hold the lead', AR26+' ; '+PWR)
    s('it_f', 'IT, power and halls: fixed part', 'US$m', 'n2', B([9, 8.8, 7.13, 6.86, 6.95, 7.13, 7.22, 7.3, 7.48, 7.57], I3(9, .035), I5(9.2, .09)), 'IT and facilities cost 10.5 in FY26, up from 7.3', AR26)
    s('it_v', 'IT and power: part that moves with rented computing', '%', 'p', B([.14], [.12], [.11]), 'Judgment. Power is not disclosed', JUDG)
    s('cloud', 'Rented outside computing', 'US$m', 'n2', B([3.2, .8, .5], [3.0, .5], [2.7, .3]), '2.5 in July to October 2026. DUG expects it to end. It said the same in 2024 and it came back, so a little stays', UPD)
    s('sga_f', 'Selling and overhead', 'US$m', 'n2', B([20, 19, 15.4, 12.58, 12.76, 12.94, 13.11, 13.29, 13.46, 13.64], I3(20, .04), I5(20.4, .12)), 'Bear includes about 2 of leaving pay in FY29. About 17 in FY26 without Cegal and the legal settlement. The July to October 2026 cost pace is higher: total cash costs of about 25 in four months before cloud', AR26+' ; '+UPD)
    s('sbc_pct', 'Stock pay as % of revenue', '%', 'p', B([.012], [.013], [.015]), '1.1% in FY26', AR26)
    # ---- machines
    s('m_new', 'Machines per dollar of added yearly contract sales', 'x', 'n2', B([1.6], [1.5], [1.3]), 'US$19.9M of machines stand beside new contracts worth about US$13.05M a year', AR26+' ; '+UPD)
    s('m_img', 'Machines per dollar of added imaging sales', 'x', 'n2', B([.35], [.30], [.25]), 'Judgment. The newer method needs three to four times more computing per job', D+'2024/10/241017_DUG_Investor_Presentation_ASX.pdf')
    s('m_rep', 'Cost of replacing machines, against five-year average buying', 'x', 'n2', B([.80, .55, .35, .45, .60, .70], [.75], [.70]), 'Computing gets cheaper per unit, but jobs need more of it. In a bust half the machines stand idle: DUG bought only US$1.5M in FY22 and 3.1M in FY23, after US$6.0M in FY21', JUDG)
    s('hall', 'Halls and power equipment', 'US$m', 'n2', B([1.5, .8, .5], [2, 2, 2], [2.5, 4, 4, 3]), 'About 6.7 was still being built in June 2026 for the Houston hall', AR26)
    s('prop', 'Building, data center and fiber leases renewed', 'US$m', 'n2', B([2.5, 2.2, 1.6, 1.3], [3, 3.1, 3.2, 3.3, 3.4, 3.5, 3.6, 3.7, 3.8, 3.9], [3.2, 3.5, 3.8, 4.1, 4.4, 4.7, 5]), 'Near the yearly charge, so the lease book holds about level', AR26)
    s('dep_hall_r', 'Depreciation: halls', '$m', 'm', B([1.3/FX], [1.3/FX, 1.4/FX, 1.5/FX], [1.3/FX, 1.5/FX, 1.7/FX, 1.9/FX]), 'Halls last 20 years. About 16 net at June 2026', AR26)
    s('dep_prop_r', 'Depreciation: leased buildings, data center and fiber', '$m', 'm', B([2.9/FX, 2.8/FX, 2.5/FX, 2.2/FX, 2/FX, 1.8/FX, 1.6/FX, 1.5/FX], [3/FX, 3.1/FX, 3.2/FX, 3.3/FX, 3.4/FX, 3.5/FX], [3.1/FX, 3.4/FX, 3.7/FX, 4/FX, 4.3/FX, 4.6/FX]), 'Leased assets other than computers cost about 2.6 in FY26, plus 0.3 of fittings', AR26)
    s('dep_lib_r', 'Write-down of shared surveys', '%', 'p', [.40], 'A quarter to a half a year, so about four years. Same idea as other survey owners', JUDG)
    s('amort_d', 'Amortization of software', '$m', 'm', [.16/FX, .16/FX, .16/FX, .16/FX, .16/FX, .1/FX, .1/FX, .07/FX, 0, 0], '0.16 in FY26', AR26)
    # ---- debt
    s('fin', 'Share of new machines paid by leases or loans', '%', 'p', B([.60, .55, .45, .50, .55], [.70, .65, .60, .55, .50, .45, .40], [.70, .60, .50, .40, .30]), ['Lenders ask for more of DUG\'s own money in a bust', 'The machines of June 2026 were financed after year-end; 7.0 since then was paid in cash. The share falls as cash builds, since the debt costs 9.65%', 'As base, less needed'], UPD)
    s('rep_o', 'Machine debt repaid in the year: share of opening balance', '%', 'p', [.34], 'About a third: terms run 24 to 60 months and US$11M of US$23.5M falls due within a year', AR26)
    s('rep_n', 'Machine debt repaid in the year: share of new borrowing', '%', 'p', [.15], 'Half a year of a three-year loan', AR26)
    s('rate_hpc', 'Interest rate: machine leases and loans', '%', 'p', B([.0965, .105, .115, .11], [.0965], [.0965, .095, .09]), 'Average 9.65%. Bear: lenders charge more', AR26)
    s('rate_prop', 'Interest rate: buildings and fiber', '%', 'p', [.08], 'Judgment, a little under the machine rate', AR26)
    s('draw_hpc', 'New borrowing: machines (filled by formula on the case sheets)', '$m', 'm', [0], 'Share financed times machines bought. See the case sheets', JUDG); s('repay_hpc', 'Repayment: machines (filled by formula on the case sheets)', '$m', 'm', [0], 'See the case sheets', JUDG)
    s('draw_prop', 'New leases: buildings and fiber (filled by formula)', '$m', 'm', [0], 'Leases renewed, 90% financed', JUDG); s('repay_prop', 'Repayment: buildings and fiber (filled by formula)', '$m', 'm', [0], '11% of the opening balance. US$1.5M is due in the first year, more later', AR26)
    s('eq_raise', 'Planned share sale', '$m', 'm', B([15, 35, 0], [0, 11.55, 0, EQ30[0], 0, 0, 0, 0, 7.7, 0], [0, 15.4, 0, EQ30[1], 0, 0, 0, 0, 0, 0]), ['The board raises money early, as in 2021 and 2024, before the bust has done its worst. Without these sales the cash would run out in FY28', 'I put 60% on a sale within two years: certain in the bear, 38.5% here, of A$30M. The FY30 sale is sized so that the share count repeats DUG\'s own last five years, 1.36 times: 99.5 million in June 2021, 135.5 in June 2026, after the sales of 2021 and 2024. That gives 184.6 million in June 2031, options inside', 'As base: A$40M times 38.5%, then what brings the count to 184.6 million. DUG\'s sales grew 17.5% a year while its count grew 1.36 times, so the record fits this case too'], D+'2024/10/241017_DUG_Successful_Completion_of_Institutional_Placement_ASX.pdf ; '+D+'2021/09/210922_DUG_Annual_Report_FY21_ASX.pdf ; '+AR26)
    s('cash_yield', 'Interest on cash', '%', 'p', [.02], 'Small: 0.06 on about 13 of cash in FY26', AR26)
    s('px_index', 'Share price against today', 'x', 'n2', PXI, 'Follows each case\'s own year-five and year-ten price. Even yearly steps from today to that price. The bear\'s two sales fund a need, so they go at that path less 13%, the discount of 2021 and 2024. Other sales, and stock pay in every case, go at no more than the case\'s own worth, which is its value today grown at the discount rate', 'This model')
    for k, lab, v, why in [('ar', 'Receivables and work not yet billed', B([.25, .25, .24], [.235, .23], [.235, .23]), '25% at June 2026, high because milestone bills went out after year-end'), ('inv', 'Inventory', [0], 'None'), ('oca', 'Prepayments and other', [.028], '2.7% at June 2026'),
                           ('ap', 'Payables', B([.07, .075, .08, .075], [.07], [.07]), '6.7% at June 2026 without the machines. 14% to 31% in the halves with machine bills'), ('cl', 'Customer money received in advance', B([.10, .09, .07, .08], [.11], [.115]), '9.2% at June 2026. US$18.3M of yearly contract bills went out in September 2026'), ('ocl', 'Tax and leave owed', [.040], '4.2% at June 2026')]:
        s(k+'_pct', lab+' as % of revenue', '%', 'p', v, why, AR26)
    # ---------- constants
    c = lambda k, lab, u, f, v, why, so=JUDG: (k, lab, u, f, v, why, so); u = lambda *v: [round(x/FX, 3) for x in v]
    scal = [c('prob', 'Probability', '%', 'p', [.35, .45, .20], 'Fixed before the first run. Two oil busts in 12 years (2014-16 and 2020) mean about a 57% chance of one in five years. I take about six in ten of those as bad enough for the bear. Bull: 2 of 8 listed peers grew 15% a year or more over five years, one by a merger and one from a bust year; 37% of small US survivors did', 'data/processed/multiple_inputs.json ; data/processed/peer_growth.csv ; '+BRB),
        c('wacc', 'Discount rate', '%', 'p', .11, 'One point above the usual 10%: small, tied to oil, and lenders already charge 9.65% on machines'), c('tg', 'Terminal growth', '%', 'p', [.02, .025, .03], 'About inflation'), c('tm', 'Terminal operating margin', '%', 'p', [.055, .125, .175], 'DUG earned 11% in FY26 without the credit and the legal cost. Viridien 11%, SLB 14%, Computer Modelling Group 20%, TGS 27% today', PEER),
        c('ronic', 'Return on new capital', '%', 'p', [.11, .15, .19], 'Machines pay back in under two years if the contract is renewed. The board\'s own hurdle is 15% to 25%', AR26), c('tax_rate', 'Tax rate', '%', 'p', .28, 'Company rate 30%, less the part of the research offset above the company rate (8.5 to 16.5 points of spending), which stays after losses run out', PWR), c('nol_lim', 'Share of taxable income that losses can offset', '%', 'p', 1, 'Australia: losses carry forward with no end date, and the source names no yearly cap. The owners or the business must stay the same', PWC),
        c('min_tax', 'Minimum annual cash tax (foreign and withholding)', '$m', 'm', u(1.0, 1.6, 2.2), 'FY26 tax net of the research credit was 1.6', AR26), c('dep_cogs', 'Share of depreciation in cost of revenue', '%', 'p', .85, 'Machines are the raw material'), c('am_cogs', 'Share of amortization in cost of revenue', '%', 'p', 0, 'Immaterial'), c('sbc_cogs', 'Share of stock comp in cost of revenue', '%', 'p', 0, 'Immaterial'), c('sbc_rnd', 'Share of stock comp in R&D', '%', 'p', .25, 'As staff'),
        c('min_cash', 'Minimum cash', '$m', 'm', u(6, 6, 6), 'About a month of cash costs. The A$1.0M overdraft is unused', AR26), c('nol0', 'Opening tax losses I count as usable', '$m', 'm', u(45, 70, 95), 'Unrecognized net tax assets are 41.9, about 140 of losses at 30%. They sit in certain countries. I count a third, a half and two thirds', AR26),
        c('other_claims', 'Other claims and assets', '$m', 'm', u(-1.9, -7.7, -12.4), 'Outside owners hold 51% of the Malaysian unit. Their share of its FY26 profit was between 0.82 and 1.21: the reported 0.82 is net of losses in Brazil, where outsiders held 20% until DUG bought them out. I take 1.02, times ten in base: 10.2. Counted once: the 0.82 already came after Malaysian sales rose 2.5 times. Bear 4.4, bull 14.9. Less 2.5 that staff owe on loan-funded shares', AR26+' (changes in equity: outsiders\' balance 0.471 in June 2024, 1.168 in June 2026, with 0.392 of Brazilian losses taken over)'),
        c('exit_metric', 'Exit multiple basis (1 = EBITDA, 2 = revenue)', '#', 'i', 2, 'Sales, by the project rule'), c('exit_eb5', 'Exit EV / EBITDA, year 5', 'x', 'x', 0, 'Not used'), c('exit_s5', 'Exit EV / revenue, year 5', 'x', 'n2', X5, X5W, PEER+' ; screen/frontier/multiples.md'),
        c('exit_eb10', 'Exit EV / EBITDA, year 10', 'x', 'x', 0, 'Not used'), c('exit_s10', 'Exit EV / revenue, year 10', 'x', 'n2', [1.3, 2.3, 2.85], 'My own peer multiples. Sets only the ten-year price', PEER), c('div_ps', 'Dividends per share', '$', 'n2', 0, 'None paid'), c('w_dcf', 'Weight: DCF', '%', 'p', [.35, .5, .5], 'Equal in base and bull. Bear: what is left after the sale of the company below'), c('w_exit', 'Weight: year-5 exit', '%', 'p', [.35, .5, .5], 'As above'), c('w_cust', 'Weight: company sold in June 2029', '%', 'p', [.30, 0, 0], 'Bear only. A board that runs short looks for a buyer. Two of eight listed seismic firms were bought and six ended in a debt failure (dossier, record 2). DUG owns no ships, so I take a little over two in eight'), c('sale_x', 'Price a buyer pays in the bear, EV / revenue', 'x', 'n2', 1.72, 'Same as my bear year-five multiple. CGG sold its software arm for US$95M in 2021', 'https://www.globenewswire.com/news-release/2021/10/01/2307383/0/en/Topicus-com-and-CGG-complete-sale-and-transfer-of-GeoSoftware-Business-to-Topicus-com-and-Vela-Software.html'),
        c('mk0', 'Outside imaging work, FY27', 'US$m', 'm0', 800, 'Two rough counts give 740 and 810: DUG says it has about 7%, Viridien about half', 'https://www.edisongroup.com/research/sorting-signal-from-the-noise/BM-1381/'), c('bk0', 'Imaging orders in hand, 30 June 2026', 'US$m', 'm', 33.6, 'Company', AR26), c('mc0', 'Shared surveys finished before FY27', '#', 'n2', 6, 'Twelve were at different stages in November 2026. I count half as finished', UPD),
        c('sw0', 'Software licenses outside hosted contracts, FY26', 'US$m', 'n2', 8.2, 'Software of 11.1 less a quarter of the PETRONAS sales', SEG), c('sw_sh', 'Software share of hosted contracts', '%', 'p', .25, 'Not disclosed. Fits the split of July to October 2026 sales', UPD), c('ceg', 'Cegal share of PETRONAS sales', '%', 'p', .303, '4.3 of 14.2 a year. In all 13.2 of 43.3', EPIC), c('own', 'Survey sales paid to the owners of the data', '%', 'p', .25, 'My guess. Old surveys were bought for a share of later sales, not for cash. No rate is given', 'https://www.edisongroup.com/research/sorting-signal-from-the-noise/BM-1381/'),
        c('rn_p', 'PETRONAS: share of value kept after September 2028', '%', 'p', [.333, .70, .90], 'PETRONAS holds an option for two more years. Each figure is a chance and a price cut in one number. In the bear it does most of the work itself', EPIC), c('rn_o', 'Other two contracts: share kept after they end', '%', 'p', [.35, .70, .90], 'No renewal has been tested yet'), c('cap27', 'Machines bought in FY27', 'US$m', 'm', [11, 11.5, 12.5], '7.0 was bought by October 2026', UPD)]
    r = lambda k, lab, d, un='US$m', f='n2', **kw: Row(k, lab, un, f, d=d, **kw); usd = lambda k, a: f'={{{a}}}/{{g.fx}}'
    rows = ['Paid imaging: market, share and orders in hand (US$)',
        r('mkv', 'Outside imaging work at today\'s prices and rivals\' prices', '={mkv<}*(1+{mk_g})*(1+{mk_p})', d0='={s.mk0}*(1+{mk_g})*(1+{mk_p})', f='m0'), r('sv_o', 'New imaging orders', '={mkv}*{mk_s}', ab='=41.3'), r('sv_b', 'Orders in hand at the start', '={sv_e<}', d0='={s.bk0}'), r('sv_u', 'Imaging sales', '=({sv_b}+{sv_o})*{mk_c}', ab='=59.7'), r('sv_e', 'Orders in hand at the end', '={sv_b}+{sv_o}-{sv_u}', ab='=33.6'),
        'Shared surveys (US$)', r('mc_lib', 'Finished projects in the library at the start', '={mc_lib<}+{mc_n<}', d0='={s.mc0}', un='#'), r('mc_u', 'Shared survey sales', '={mc_n}*{mc_e}+{mc_lib}*{mc_l}', ab='=4.1'),
        'Hosted contracts for software and computing (US$)', r('ct_sg', 'Signed contracts, first terms', '={ct_pet}+{ct_n2}+{ct_n3}', ab='=11.6'), r('ct_rp', 'PETRONAS after the first term', '={s.rn_p}*(14.2-MIN(14.2,{ct_pet}))'), r('ct_ro', 'Other two after their terms', '={s.rn_o}*((4.65-MIN(4.65,{ct_n2}))+(8.43-MIN(8.43,{ct_n3})))', d0='=0'),
        r('nw_s', 'New contracts: yearly value at year-end', '={nw_s<}*(1-{nw_x})+{nw}', d0='={nw}', ab='=0'), r('nw_u', 'New contracts: sales', '=({nw_s<}*(1-{nw_x})+{nw_s})/2', ab='=0'), r('ct_u', 'All hosted contract sales', '={ct_sg}+{ct_rp}+{ct_ro}+{nw_u}', ab='=11.6'), r('ct_pu', 'of which PETRONAS', '={ct_pet}+{ct_rp}', ab='=11.6'),
        r('sw_o', 'Software licenses outside hosted contracts', '={sw_o<}*(1+{sw_g})', d0='={s.sw0}*(1+{sw_g})', ab='=8.2'), r('sw_u', 'Software sales', '={sw_o}+{s.sw_sh}*{ct_u}', ab='=11.1'), r('hp_u', 'Computing sales', '=(1-{s.sw_sh})*{ct_u}+{od}', ab='=11.5'),
        'Sales in A$', Row('rev_svc_d', 'Paid imaging', d=usd('', 'sv_u'), ab='seg_svc', bold=True), Row('rev_mc_d', 'Shared surveys', d=usd('', 'mc_u'), ab='seg_mc', bold=True), Row('rev_sw_d', 'Software', d=usd('', 'sw_u'), ab='seg_sw', bold=True), Row('rev_hpc_d', 'Computing', d=usd('', 'hp_u'), ab='seg_hpc', bold=True), Row('us_rev', 'All sales in US$', 'US$m', 'm', d='={sv_u}+{mc_u}+{sw_u}+{hp_u}', ab='=86.387', bold=True),
        r('us_net', 'All sales in US$ less Cegal\'s part', '={us_rev}-{s.ceg}*{ct_pu}', f='m', ab='=82.9'), r('mix', 'Software, computing and shared surveys, share of sales', '=1-{sv_u}/{us_rev}', 'none', 'p', ab='=0.309'), r('mk_i', 'DUG sales against outside imaging work', '={sv_u}/{mkv}', 'none', 'p'), r('mc_i', 'Shared surveys against a US$1.5B pool', '={mc_u}/1500', 'none', 'p'),
        'Costs that follow drivers (A$)', Row('x_ceg', 'Cegal\'s part of the PETRONAS contract', d='={s.ceg}*{ct_pu}/{g.fx}', ab='=3.5/{g.fx}'), Row('x_del', 'Delivery staff, fixed', d='={dl_f}/{g.fx}'), Row('x_it', 'IT, power and halls, fixed, and rented outside computing', d='=({it_f}+{cloud})/{g.fx}'), Row('x_rd', 'Research staff', d='={rd}/{g.fx}'), Row('x_sg', 'Selling and overhead', d='={sga_f}/{g.fx}'), Row('x_own', 'Share of survey sales paid to data owners', d='={s.own}*{mc_u}/{g.fx}'),
        'Machines: contracts, imaging and five-year lives (US$)', r('v1', 'Bought one year before', '={mch<}', ab='=8.4'), r('v2', 'Bought two years before', '={v1<}', ab='=31.3'), r('v3', 'Bought three years before', '={v2<}', ab='=3.1'), r('v4', 'Bought four years before', '={v3<}', ab='=1.5'), r('v5', 'Bought five years before', '={v4<}', ab='=6'),
        r('ct_run', 'Hosted contracts at their full yearly rate', '={ct_sg}+{ct_rp}+{ct_ro}+{nw_s}', d0='=14.2+4.65+8.43+{nw_s}'), r('m_g', 'For added contracts and imaging (machines for the two 2026 awards are already bought)', '={m_new}*MAX(0,{ct_run}+{od}-{ct_run<}-{od<})+{m_img}*MAX(0,{sv_u}-{sv_u<})', d0='=0'), r('m_r', 'To replace old machines', '={m_rep}*({v1}+{v2}+{v3}+{v4}+{v5})/5', d0='=0'), r('mch', 'Machines bought, leased ones included', '={m_g}+{m_r}', d0='={s.cap27}', ab='=32'), r('mdep', 'Wear on machines, five-year lives', '=({mch}/2+{v1}+{v2}+{v3}+{v4}+{v5}/2)/5', ab='=10.7'),
        r('mch_p', 'Machines bought, % of sales', '={mch}/{us_rev}', 'none', 'p', ab='=0.37'), Row('capex_hpc_d', 'Machines bought', d='={mch}/{g.fx}'), Row('dep_hpc_r', 'Wear on machines', d='={mdep}/{g.fx}'), Row('capex_hall_d', 'Halls and power equipment', d='={hall}/{g.fx}'), Row('capex_prop_d', 'Building and fiber leases renewed', d='={prop}/{g.fx}'), Row('capex_lib_d', 'Spending on shared surveys', d='={mc_up}*{mc_u}/{g.fx}')]
    for x in rows:
        if not isinstance(x, str): x.agg = None
    costs = [('del', 'Delivery staff', 'cogs', 'svc', 'dl_v', 'x_del'), ('it', 'IT, power and halls', 'cogs', 'hpc', 'it_v', 'x_it'), ('ceg', 'Paid to Cegal', 'cogs', None, None, 'x_ceg'), ('own', 'Paid to owners of survey data', 'cogs', None, None, 'x_own'), ('rd', 'Research staff', 'rnd', None, None, 'x_rd'), ('sg', 'Selling and overhead', 'sga', None, None, 'x_sg')]
    G = lambda k, lab, v, f, why, so, un='$m': (k, lab, un, v, f, why, so)
    return dict(ticker='DUG', name='DUG Technology', cur='AUD', gaap='IFRS (Australian version), audited full years, reported in US$', ppy=2, stub=0, last_actual='2026-06-30', price=round(price, 2), price_date=date, price_src='ASX close, StockAnalysis daily history, shared/data/raw/px_DUG.json', fy_label=lambda d: f'FY{d:%y}',
        segments=[('svc', 'Paid imaging'), ('mc', 'Shared surveys'), ('sw', 'Software'), ('hpc', 'Computing')], hist=H, sources=src, ppe_classes=[('hpc', 'Computers, owned and leased', 'straight'), ('hall', 'Halls and power equipment', 'straight'), ('prop', 'Leased buildings, data center and fiber', 'straight'), ('lib', 'Shared surveys', 'declining')], debt=[('hpc', 'Machine leases and loans'), ('prop', 'Building and fiber leases')],
        globals=[G('fx', 'US$ for one A$', FX, 'n3', 'One rate for all years, past and future. The accounts are in US$ and the shares in A$', RBA, 'US$'), G('open_ppe_hpc', 'Opening computers', US(50.7), 'm', 'Computers and halls of 66.753 (22.104 owned, 25.071 leased, 19.578 being installed) less halls', AR26), G('open_ppe_hall', 'Opening halls', US(16.053), 'm', 'My split. The notes put halls and computers in one line', AR26), G('open_ppe_prop', 'Opening leased buildings, data center and fiber', US(17.584), 'm', 'Offices 10.160, data center 5.695, fiber 0.347, fittings 1.382', AR26), G('open_ppe_lib', 'Opening shared surveys', 0, 'm', 'None on the balance sheet', AR26),
                 G('open_debt_hpc', 'Opening machine debt', US(36.365), 'm', 'Leases of 23.490 plus 12.875 owed for machines received on 30 June 2026', AR26), G('open_debt_prop', 'Opening building and fiber leases', US(19.212), 'm', 'All leases count as debt', AR26)],
        scalars=scal, series=ser, driver_rows=rows, costs=costs, qinputs=[('ph_svc', 'Share of annual revenue: paid imaging', '%', 'p', [.47, .53, .49, .51], '15.6 came in the first four months of FY27', UPD), ('ph_mc', 'Share of annual revenue: shared surveys', '%', 'p', [.62, .38, .48, .52], '7.6 came in the first four months of FY27', UPD), ('ph_sw', 'Share of annual revenue: software', '%', 'p', [.45, .55, .47, .53], 'Second half heavier in every year', SEG), ('ph_hpc', 'Share of annual revenue: computing', '%', 'p', [.47, .53, .5, .5], '7.2 came in the first four months of FY27', UPD)],
        shares=dict(basic=[('Shares on issue', 135.706722, '2026-10-12', SHR)], options=[('Options free to use, not all earned', 3.748895, 0, SHR), ('Options at A$4.00', .328121, 4.0, SHR), ('Approved for the founder, 19 Nov 2026', .288575, 0, NOM)], converts=[], notes=['Shares on issue include 1.58 million paid for with company loans. The loans (US$2.5M) are counted as an asset.', 'The founder\'s new grant can reach 577,150 if every target is beaten.']),
        case_story={'Bear': 'Oil falls in 2028. Imaging sales drop by about 40%, as they did for CGG in 2014-16 and for DUG in 2020-22. PETRONAS takes two thirds of its work in-house in September 2028. Survey buyers stop paying up front. The machines are still being paid for, so DUG sells shares at a low price.', 'Base': 'Imaging settles below its FY26 level and then grows slowly. PETRONAS renews at a lower price. DUG wins one mid-sized hosted contract a year. Surveys grow into a steady side line. New machines take most of the cash.', 'Bull': 'New recordings bring imaging back, and DUG wins a larger share of it. A contract the size of the November 2026 award comes every year and almost all are renewed. The survey library grows to ten new projects a year.'},
        val_note='DCF and year-5 exit weighted equally. All leases count as debt, and leased machines count as spending.', verdict=VERDICT, custom_value=sale, custom_note='Company sold in June 2029, discounted to today. Used in the bear only', extra_tabs={'Contracts': contracts, 'CashAfterLeases': cashtab, 'HistTies': histties},
        inputs_note='The business is modelled in US$ and shown in A$ at A$1 = US$0.6519 (RBA, 24 December 2026). The research credit is not in forecast operating profit; it is inside the tax line.',
        comps_note='Enterprise value and trailing results as published by StockAnalysis, in each company\'s own currency.',
        frontier=dict(title='the imaging and computing arm for everything underground', story='DUG images most hard rocks, carbon stores and hot rock as well as oil, and rents its cooled computing to many industries. I found no sourced case for a DUG this large. This is a picture, built from market sizes and my own shares of them.',
            rev=round(450/FX), rev_why='US$450M in 2036, from the first screen of this company. One way there: imaging 120 (12% of about US$1.0B), shared surveys 80, software and rented computing 160, carbon storage, ore and hot rock 90. One research firm puts seismic checks of carbon stores at US$1.07B in 2025 (https://dataintelo.com/report/co2-storage-monitoring-and-verification-market). I found no such figure for ore or hot rock', margin=.22, margin_why='Judgment. A little above Computer Modelling Group today (20%) and under TGS (27%)', mult=18, mult_why='Judgment: about 25 times profit after tax', shares=185, shares_why='About 1.3 times today, for the machines this size would need',
            my_odds=0, my_odds_why='Counted at zero in my value and ranges, because I found no source for it. My private guess is about 2%, written down before the first run. That would add about 8 cents and must not decide the word. No sourced forecast, no contract outside oil with a value above A$0.5M, and TGS expects its own new-energy unit to shrink in 2026. About one small company in ten or so grows 18% a year for ten years, and those are survivors', notes=['Asteroids are not in this sum. Researchers have only simulated the method on radar echoes from asteroids.', 'I found no sourced case for a much larger DUG. It is not in the value or the ranges. At 2% odds it would add about 8 cents.']),
        reverse=dict(m0=.11, m0_why='FY26 operating profit of US$12.2M, plus US$1.5M legal cost, less US$4.6M of other income, on US$86.4M', s2c=1.2, s2c_why='Machines wear out fast. Base adds about US$1 of sales for each US$0.8 of net new plant and working capital', margins=[.09, .125, .15, .175, .20], verdict=REVV),
        peers=[('TGS', 'TGS', 35130, 13050, 10340, 5430, -.221, PEER+' (NOK)'), ('Viridien', 'VIRI', 1610, 954.66, 208.70, 408.86, -.085, PEER+' (EUR)'), ('Pulse Seismic', 'PSD', 164.29, 29.36, 29.36, 19.99, -.414, PEER+' (C$)'), ('SLB', 'SLB', 78630, 36890, 6120, 7390, .047, PEER+' (US$)'), ('Computer Modelling Group', 'CMG', 387.81, 123.47, 100.34, 32.61, -.045, PEER+' (C$)'), ('Core Laboratories', 'CLB', 516.35, 516.74, 98.69, 53.74, -.001, PEER+' (US$)'), ('Halliburton', 'HAL', 32000, 22480, 3330, 4140, .015, PEER+' (US$)'), ('Baker Hughes', 'BKR', 61370, 28740, 6810, 5020, .037, PEER+' (US$)')],
        comp_gp=round(86.387*.577/FX, 1), comp_ebitda=round((27.422-4.315)/FX, 1), comp_src='Gross margin 57.7% as computed by StockAnalysis. EBITDA normalised, without the research credit',
        guidance=[('Revenue, A$', 'FY27', None, None, round(101.05/FX, 1), '{rev@fy1}', 'm', 'Consensus US$101.05M. The first four months ran at US$8.6M a month', CONS), ('Revenue, A$', 'FY28', None, None, round(113.4/FX, 1), '{rev@fy2}', 'm', 'Consensus growth of 12.2% on the FY27 figure', CONS), ('Net income, A$', 'FY27', None, None, round(6.55/FX, 1), '{ni@fy1}', 'm', 'Consensus US$6.55M. I leave the research credit out of profit, count more wear on the new machines and keep the cloud cost in', CONS)],
        unit_econ=[('Orders in hand, imaging, US$M', 'm', '{sv_e}'), ('New imaging orders over sales', 'n2', '{sv_o}/{sv_u}'), ('Hosted contract sales, US$M', 'm', '{ct_u}'), ('Machines bought, % of sales', 'p', '{mch_p}'), ('Software, computing and surveys, share of sales', 'p', '{mix}'), ('DUG sales against outside imaging work', 'p', '{mk_i}')],
        hist_kpis=[('k_cred', 'Other income, mostly the research credit (inside other operating items)', 'm'), ('k_ebitx', 'Operating income without other income', 'm'), ('k_lease', 'Lease payments with interest', 'm'), ('k_after', 'Cash after leases and new equipment (company definition, before new borrowing)', 'm')],
        summary_notes=['Accounts are in US$. Everything here is in A$ at one rate, A$1 = US$0.6519, 24 December 2026.', 'US$12.9M of machines received on 30 June 2026 but not paid for is counted as debt.', 'A big idea is shown on the Frontier tab. No source supports it, so it counts for nothing in the value and the ranges.'])


# ---------- set after the first run: each case's own share price path (year-5 and year-10 prices), and the exit multiples by the project rule
PXI = {'Bear': [0.5478, 0.5456, 0.221, 0.2453, 0.2723, 0.3022, 0.3354, 0.3723, 0.4133, 0.4515], 'Base': [0.7311, 0.8115, 0.9008, 0.9999, 1.1099, 1.2319, 1.3674, 1.5179, 1.6848, 1.8702], 'Bull': [1.3339, 1.5814, 2.3736, 2.755, 3.0763, 3.4147, 3.7903, 4.2072, 4.67, 5.0529]}
EQ30 = [49.35, 160.99]   # FY30 share sale, base and bull, solved to reach the record's share count
X5 = [1.72, 2.65, 3.85]; X5W = 'Set by the project rule of 26 December 2026 as changed later that day. The formula takes each case\'s own growth, gross margin and operating margin in 2031: 2.89x base and 4.33x bull. Then the industry ratio. Eight oil-service names sell at 0.66 of the formula in the middle, five companies that rent out computing at 0.75; weighted by my 2031 sales (computing is a quarter) 0.68. It counts to the power one third, so times 0.88: 2.54x and 3.80x. The formula leaves out building leases, which I count as debt, so I add them back: 2.72x and 3.93x. Cegal owns 2.4% and 2.0% of those sales, so 2.65x and 3.85x on all sales. Bear: 0.8 times the formula with the same ratio (1.48x), plus building leases (0.28x), less Cegal: 1.72x. Inputs in data/processed/final_inputs.json and industry_peers.csv, written before the run'; VERDICT = 'Start buying'; REVV = [
    'At a 12.5% operating margin, near what I assume in the base case, sales would have to grow about a quarter every year for ten years. At 17.5%, my bull margin, about 16% a year. The reason is that machines wear out in about five years, so growth keeps asking for cash.',
    'Of small US companies that lasted ten years, about 29 in 100 grew sales 15% a year or more for ten years, and about 12 in 100 grew 25% or more. DUG itself grew 11.4% a year from FY20 to FY26, with a bust in the middle.',
    'So the cash flows alone do not support the price. It also needs buyers in 2031 to pay a full price for each dollar of sales.']


def sale(m, si):
    C = L(m.col['fy', 3]); R = m.pos; S = lambda k: f"$D${m.sr[k]}"
    return f"=MAX(0.01,({S('sale_x')}*{C}{R['rev']}+{C}{R['cash']}-{C}{R['debt']}+{S('other_claims')})/{C}{R['sh']})/(1+{S('wacc')})^(({C}$5-{m.G['valdate']})/365)"

# ---------- extra tabs
def fillers(m):
    """Leases follow the machines: the four borrowing rows become live formulas on each case sheet."""
    for n in CASES:
        ws = m.sheets[n]; R = m.R
        for y in range(1, m.Y):
            C, Pv = L(m.col['fy', y]), L(m.col['fy', y-1]); c = lambda k, q=C: f'{q}{R[k]}'
            for k, f in [('draw_hpc', f"={c('fin')}*{c('capex_hpc_d')}"), ('repay_hpc', f"={c('rep_o')}*{c('debt_hpc', Pv)}+{c('rep_n')}*{c('draw_hpc')}"), ('draw_prop', f"=0.9*{c('capex_prop_d')}"), ('repay_prop', f"=0.11*{c('debt_prop', Pv)}")]: m.put(ws, R[k], m.col['fy', y], f, 'm')

def contracts(m, ws):
    fillers(m); m.title('Contracts', 'Contracted sales of US$103.4M on 12 November 2026: when they turn into sales', 'US$ millions. My spread. DUG gives the total and the length of each contract, not the timing.')
    m.head(ws, 4, ['Item', 'Left on 12 Nov 2026', 'Rest of FY27', 'FY28', 'FY29', 'FY30', 'FY31', 'Sum', 'How'])
    rows = [('PETRONAS (Cegal\'s part included)', 9.0, 14.2, 2.9, 0, 0, '14.2 a year to about September 2028', EPIC), ('Oil company, US$9.3M', 2.95, 4.65, .38, 0, 0, 'Two years from August 2026', NOC2), ('Oil company, US$33.7M', 5.4, 8.43, 8.43, 8.43, 3.01, 'Four years from November 2026', NOC3)]
    for i, x in enumerate(rows):
        r = 5+i; m.put(ws, r, 1, x[0]); [m.put(ws, r, 3+j, v, 'm', BLUE_) for j, v in enumerate(x[1:6])]; m.put(ws, r, 8, f'=SUM(C{r}:G{r})', 'm'); m.put(ws, r, 9, x[6]); m.put(ws, r, 10, x[7])
    m.put(ws, 8, 1, 'Software and computing', bold=True); [m.put(ws, 8, j, f'=SUM({L(j)}5:{L(j)}7)', 'm', bold=True) for j in range(3, 9)]; m.put(ws, 8, 2, 67.6, 'm', BLUE_); m.put(ws, 8, 10, UPD)
    m.put(ws, 9, 1, 'Paid imaging'); m.put(ws, 9, 2, 35.8, 'm', BLUE_); m.put(ws, 9, 3, '=0.7*B9', 'm'); m.put(ws, 9, 4, '=0.3*B9', 'm'); m.put(ws, 9, 8, '=SUM(C9:G9)', 'm'); m.put(ws, 9, 9, 'My guess: 70% in the rest of FY27'); m.put(ws, 9, 10, UPD)
    m.put(ws, 10, 1, 'Total contracted', bold=True); [m.put(ws, 10, j, f'={L(j)}8+{L(j)}9', 'm', bold=True) for j in range(2, 9)]
    m.put(ws, 11, 1, 'Base case sales in US$ (FY27: the eight months after October)'); m.put(ws, 11, 3, f"={m.ref('Base','us_rev','fy',1)}-34.4", 'm'); m.put(ws, 11, 4, f"={m.ref('Base','us_rev','fy',2)}", 'm')
    m.put(ws, 12, 1, 'Share of base case sales already signed', bold=True); m.put(ws, 12, 3, '=C10/C11', 'p', bold=True); m.put(ws, 12, 4, '=D10/D11', 'p', bold=True)
    m.put(ws, 14, 1, 'Left out of every contract line above: Cegal\'s part. Base case, US$M a year'); m.put(ws, 14, 4, f"=Base!$D${m.sr['ceg']}*{m.ref('Base','ct_pu','fy',2)}", 'm')
    m.checks += [('Contracts: software and computing spread adds to the reported US$67.6M within 1.0', '=ABS(Contracts!H8-Contracts!B8)<1'), ('Contracts: total is the reported US$103.4M', '=ABS(Contracts!B10-103.4)<0.05')]
    ws.column_dimensions['A'].width = 62; ws.column_dimensions['I'].width = 40; [setattr(ws.column_dimensions[x], 'width', 14) for x in 'BCDEFGH']

def cashtab(m, ws):
    m.title('CashAfterLeases', 'Cash profit after leases and new machines', 'A$ millions. Every leased machine is counted once as spending. "After borrowing" adds new leases and takes off repayments, which is what is left in the bank.'); r = 3
    items = [('Sales', '{rev}'), ('EBITDA before stock pay', '{ebitda_adj}'), ('Less lease and loan payments (repaid and interest)', '-{repay_hpc}-{repay_prop}-{int_exp}'), ('EBITDA after lease payments', None), ('Cash from operations (after interest and tax)', '{cfo}'), ('Machines, halls, buildings and surveys (leased ones included)', '-{capex}'), ('Cash after leases and new machines, before borrowing', None), ('New leases and loans less repayments', '{ddebt}'), ('Cash left after borrowing', None), ('Shares sold', '{raise_s}+{raise_x}'), ('Cash at year-end', '{cash}'), ('Debt with all leases at year-end', '{debt}'), ('Net debt / EBITDA', None), ('Shares (m)', '{sh}')]
    m.cal = {}
    for n in CASES:
        r += 1; m.head(ws, r, [n]+[m.fyl[y] for y in range(1, m.Y)]); a = r
        for i, (lab, f) in enumerate(items):
            r += 1; m.put(ws, r, 1, lab, bold=f is None); m.cal[n, i] = r
            for y in range(1, m.Y):
                C = L(1+y); g = {3: f'={C}{a+2}+{C}{a+3}', 6: f'={C}{a+5}+{C}{a+6}', 8: f'={C}{a+7}+{C}{a+8}', 12: f'=IF({C}{a+2}>0,({C}{a+12}-{C}{a+11})/{C}{a+2},0)'}.get(i) or '='+__import__('re').sub(r'\{(\w+)\}', lambda z: m.ref(n, z[1], 'fy', y), f)
                m.put(ws, r, 1+y, g, 'x' if i == 12 else 'm', bold=f is None)
        r += 1
        m.checks.append((f'{n}: cash left after borrowing plus shares sold ties to the change in cash', f"=ABS(SUM(B{a+9}:K{a+10})-({m.ref(n,'cash','fy',10)}-{m.ref(n,'cash','fy',0)}))<0.05".replace(f'B{a+9}:K{a+10}', f'CashAfterLeases!B{a+9}:K{a+10}')))
    ws.column_dimensions['A'].width = 62

def histties(m, ws):
    d, s = accounts(); m.title('HistTies', 'Eight half years and seven full years against the reports', 'US$ millions, before any conversion. Each sum is rebuilt from the lines and compared with the printed total.')
    m.head(ws, 4, ['Period', 'Sales', 'Services + software + computing', 'Operating profit, rebuilt', 'As printed', 'Net profit, rebuilt', 'As printed', 'Total assets, rebuilt', 'As printed', 'Liabilities + equity', 'All tie?']); r = 4
    P_ = [f'FY{y}' for y in range(20, 27)]+[f'H{h}FY{y}' for y in range(23, 27) for h in (1, 2)]
    fl = ['revenue', 'other_income', 'd_and_a', 'employee_benefits', 'other_expenses', 'operating_profit', 'net_finance_expense', 'tax_expense', 'net_profit']; sg = ['rev_services', 'rev_software', 'rev_hpcaas']; bad = []
    for p in P_:
        if p[:2] == 'H2': a = {k: d['FY'+p[4:]].get(k, 0)-d['H1FY'+p[4:]].get(k, 0) for k in fl}; g = {k: s['FY'+p[4:]][k]-s['H1FY'+p[4:]][k] for k in sg}; b = d['FY'+p[4:]]
        else: a, g, b = d[p], s[p], d[p]
        r += 1; q = lambda j, v: m.put(ws, r, j, v, 'm', None if isinstance(v, str) else BLUE_); z = lambda *k: '='+'+'.join(f'({a.get(x, 0):.6f})' for x in k)
        m.put(ws, r, 1, p); q(2, a['revenue']); q(3, '='+'+'.join(f'{g[k]:.4f}' for k in sg)); q(4, z('revenue', 'other_income', 'd_and_a', 'employee_benefits', 'other_expenses')); q(5, a['operating_profit']); q(6, z('operating_profit', 'net_finance_expense', 'tax_expense')); q(7, a['net_profit'])
        cur = ['cash', 'receivables', 'prepayments', 'contract_assets', 'tax_receivable', 'other_current_assets', 'deferred_tax_asset', 'ppe', 'right_of_use_assets', 'intangibles', 'other_non_current_assets']
        q(8, '='+'+'.join(f'{b.get(k, 0):.6f}' for k in cur)); q(9, b['total_assets']); q(10, f"={b['total_liabilities']:.6f}+{b['total_equity']:.6f}"); m.put(ws, r, 11, f'=AND(ABS(B{r}-C{r})<0.02,ABS(D{r}-E{r})<0.02,ABS(F{r}-G{r})<0.02,ABS(H{r}-I{r})<0.02,ABS(I{r}-J{r})<0.02)')
    m.checks.append(('Seven full years and eight half years rebuild to the printed totals', f'=COUNTIF(HistTies!K5:K{r},TRUE)=ROWS(HistTies!K5:K{r})')); ws.column_dimensions['A'].width = 14
    for i in range(2, 12): ws.column_dimensions[L(i)].width = 19
BLUE_ = '0000FF'
