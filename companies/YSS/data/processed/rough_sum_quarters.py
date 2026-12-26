"""Written AFTER the first run. Splits the first three years of rough_sum.py into quarters and adds tests thought of later. Changes no input.
Timing is my choice: losses 30/27/23/20% over 2027 and 25% a quarter in 2028; customer money and one-time costs evenly; bank loan repaid in the second quarter of 2027.
Run from the repo root: python3 companies/YSS/data/processed/rough_sum_quarters.py"""
import csv
import rough_sum as r
W={2027:[.30,.27,.23,.20],2028:[.25]*4}; out=[]
for n,c in r.C.items():
    cash=r.CASH0; debt=r.LOAN; path=r.run(n)['rows']; p5=r.run(n)['p5']; p=r.S26; raised=0
    out.append([n,'2026 Q4',-50.0,0,0,round(cash,1),debt,''])
    for i,y in enumerate((2027,2028)):
        s=c['s'][i]; op=s*c['gm'][i]-c['opex'][i]; op+=c['da'][i]-c['capex'][i]
        w=c['wc'][i] if c['wc'][i] is not None else -r.WC*(s-p); p=s
        for q in range(4):
            f=op*W[y][q]+(w-c['one'][i])/4+.03/4*max(0,cash)-.075/4*debt; pay=0
            if not c['keep'] and y==2027 and q==1: pay=debt; debt=0
            cash+=f-pay; new=max(0,c['mincash']-cash); cash+=new; raised+=new
            px=r.PRICE+(p5-r.PRICE)*(i+(q+.5)/4)/5
            out.append([n,f'{y} Q{q+1}',round(f,1),round(pay,1),round(new,1),round(cash,1),round(debt,1),round(new/(px*.9),1)])
csv.writer(open(r.H/'MODEL_OUTPUT_rough_sum_cash_by_quarter.csv','w',newline='')).writerows([['case','quarter','cash_flow_before_loan_repayment','loan_repaid','shares_sold_for','cash_end','loan_left','new_shares_m']]+out)
for o in out: print(*o)
T=[]
def f(l,z): T.append([l]+[round(a,2) for a in z]+[r.word(z)]); print(l,[round(a,2) for a in z],r.word(z))
od=lambda a,b,c:dict(Bad=a,Middle=b,Good=c)
f('good odds halved and no big idea',r.zone(odds=od(.525,.40,.075),io=0))
f('good odds halved, sales 5 points slower',r.zone(odds=od(.525,.40,.075),shift=-.05))
f('good case never happens (55/45/0)',r.zone(odds=od(.55,.45,0)))
r.C['Good']['keep']=False; f('loan repaid in every case',r.zone()); r.C['Good']['keep']=True
old=dict(r.C['Middle']); r.C['Middle']['bearx']=.8; f('middle case multiple a fifth lower',r.zone()); r.C['Middle']['bearx']=old['bearx']
b=[c['one'][:] for c in r.C.values()]
for c in r.C.values(): c['one'][0]+=60
f('60 more cash used in 2027, every case',r.zone())
for c,o in zip(r.C.values(),b): c['one'][:]=o
f('check: base again',r.zone())
csv.writer(open(r.H/'later_tests.csv','w',newline='')).writerows([['test','bottom','fair_value','top','fair_at_high_multiples','price_for_7pct_a_year','word']]+T)
for n in r.C: print(n,[round(2*0+sum(r.C[n]['odds']*0 for _ in [0]),1)],round(r.run(n)['p5'],2))
