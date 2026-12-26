"""Side tests for rough_sum.md. Run: python3 rough_extras.py"""
import copy,rough_sum as r
I=r.I; base=copy.deepcopy(I['cases'])
def show(n,mode='named'):
    q,v,p=r.weigh(mode); lo=r.weigh(mode,.75)[1]; hi=r.weigh(mode,1.5)[1]; print(f"{n}: "+', '.join(f"{k} {x['now']:.2f} ({x['mult']:.2f}x)" for k,x in q.items())+f"; fair {v:.2f}; range {lo:.2f} to {min(hi,p/1.07**5):.2f}")
def odds(b,m,g):
    for k,x in zip(('Bear','Middle','Good'),(b,m,g)): I['cases'][k]['odds']=x
show('main')
lo,hi=.2,6
for _ in range(60):
    m=(lo+hi)/2
    if r.weigh(m)[1]<I['price']: lo=m
    else: hi=m
print(f'one multiple for all cases that gives {I["price"]}: {m:.2f}x')
for a in (1.0,1.25,1.5,2.0): print(a, {k:round(x['now'],2) for k,x in r.weigh(a)[0].items()}, round(r.weigh(a)[1],2))
q=r.weigh('named')[0]; c=I['cases']; thin={k:q[k]['now'] for k in q}
t=r.case(c['Middle'],.7*q['Middle']['formula']); print('middle case at 0.7 of formula', round(.7*q['Middle']['formula'],2), round(t['now'],2), 'fair', round(.42*thin['Bear']+.42*t['now']+.16*thin['Good'],2))
odds(.30,.47,.23); show('after a good report 1 March 2027 (odds 30/47/23)')
odds(.60,.33,.07); show('after a bad report (odds 60/33/7)')
odds(.40,.43,.17); show('FDA clearance only (odds 40/43/17)')
odds(.46,.42,.12); show('FDA refusal or long delay (odds 46/42/12)')
odds(.42,.42,.16)
for k in base: 
    for y in list(I['cases'][k]['raises']): I['cases'][k]['raises'][y]=0
print('cash low without new money',{k:round(x['low'],1) for k,x in r.weigh('named')[0].items()})
