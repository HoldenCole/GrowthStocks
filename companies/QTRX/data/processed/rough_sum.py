"""Three linked cases for Quanterix. Reads rough_inputs.json. Run: python3 rough_sum.py"""
import json,sys,os
here=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(here,'../../../../shared/scripts'))
from fair_multiple import look
I=json.load(open(os.path.join(here,'rough_inputs.json')))
YR={'2027':1,'2028':2,'2029':3,'2030':4,'2031':5}
def case(c,mode,scale=1,rate=None):
    s=sum(c['lines_2031'].values()); a=(c['g5'],c['g6'],c['gm'],c['om'])
    f=look(*a)['middle']; r=look(*a,I['industry_ratio'])['middle']
    m={'named':(f*I['named_middle'])**.5,'rule':r}.get(mode,mode)
    if isinstance(mode,str): m*=c['factor']
    m*=scale
    cash=I['cash_sep26']+sum(c['flows'].values())+sum(c['raises'].values())
    eq=max(0,s*m+cash-I['leases_2031'])
    px=I['price']
    for _ in range(500):
        path=lambda y:max(.05,I['price']+(px-I['price'])*y/5)
        sold=sum(v/(path(YR[y])*(1-I['new_share_discount'])) for y,v in c['raises'].items())
        pay=sum(c['new_stock_pay']/5/path(y) for y in range(1,6))
        sh=I['basic_shares']+I['awards_counted']+sold+pay; px=.5*px+.5*eq/sh
    bal=I['cash_sep26']; low=9e9
    for y,v in c['flows'].items(): bal+=v+c['raises'].get(y,0); low=min(low,bal)
    return dict(sales=s,formula=f,mult=m,ev=s*m,cash=cash,low=low,eq=eq,sold=sold,pay=pay,sh=sh,px5=px,now=px/(1+(rate or I['discount']))**5)
def weigh(mode,scale=1,rate=None):
    q={k:case(c,mode,scale,rate) for k,c in I['cases'].items()}; w=lambda f:sum(I['cases'][k]['odds']*q[k][f] for k in q)
    return q,w('now'),w('px5')
if __name__=='__main__':
    for mode,name in (('named','MAIN: square root of formula times named companies (1.85)'),('rule','TEST A: formula with industry ratio 1.12'),(.88,'TEST B: Harvard Bioscience multiple in every case'),(.51,"TEST C: today's Quanterix multiple in every case")):
        q,v,p=weigh(mode); lo=weigh(mode,.75)[1]; hi=weigh(mode,1.5)[1]; cap=p/1.07**5
        print('\n'+name)
        for k,x in q.items(): print(k,{a:round(b,2) for a,b in x.items()})
        print(f'fair {v:.2f}; at 0.75x {lo:.2f}; at 1.5x {hi:.2f}; 7% a year price {cap:.2f}; START RANGE {lo:.2f} to {min(hi,cap):.2f}; year-5 weighted {p:.2f}; at 12% rate fair {weigh(mode,1,.12)[1]:.2f}')
        a=q['Good']['now'];o=I['cases'];b=(o['Bear']['odds']*q['Bear']['now']+o['Middle']['odds']*q['Middle']['now'])/(1-o['Good']['odds'])
        print(f'good odds the price needs: {(I["price"]-b)/(a-b):.0%}')
