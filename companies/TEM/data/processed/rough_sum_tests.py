"""Tests on the rough sum. Inputs of the main run are not changed by this file."""
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from rough_sum import *
def f(label,z): print(f'{label:<58}{z[0]:7.2f}{z[1]:7.2f}{z[2]:7.2f}   price vs top {PRICE/z[2]-1:+.0%}')
print(f'{"test":<58}    low    mid    top')
f('main run',zone())
f('11% a year',zone(rate=.11))
B=C['Base']['odds'];b=C['Bear']['odds']
for p in (.15,.30,.35,.40,.45,.50):
    r=(1-p)/(b+B); f(f'bull odds {p:.0%}',zone(odds={'Bear':b*r,'Base':B*r,'Bull':p}))
f('no hidden Pathos stake',zone(over={'Base':dict(pathos=0),'Bull':dict(pathos=0)}))
f('data grows 5 points a year slower, base and bull',zone(over={n:dict(dg=[x-.05 for x in C[n]['dg']]) for n in('Base','Bull')}))
f('data grows 5 points a year faster, base and bull',zone(over={n:dict(dg=[x+.05 for x in C[n]['dg']]) for n in('Base','Bull')}))
f('operating margin 5 points higher, base and bull',zone(over={n:dict(om=C[n]['om']+.05) for n in('Base','Bull')}))
f('base sales at analyst path (2031: 3,816)',zone(over={'Base':dict(oth=[70,82,95,107,285,381,435])}))
import rough_sum as R
s=R.SHARES0;R.SHARES0=s+4;f('4M more shares',zone());R.SHARES0=s
q=dict(R.MIN_SHARE_GROWTH);R.MIN_SHARE_GROWTH.update(Bear=1.2,Base=1.1,Bull=1.1);f('fewer record shares (1.2, 1.1, 1.1)',zone());R.MIN_SHARE_GROWTH.update(q)
R.RATIO=1.0;f('no industry ratio',zone());R.RATIO=1.12
print('\nEvents: range in the money of the event day')
def ev(label,t,odds=None,over={}):
    v,px5,_=allc(odds=odds,over=over);lo=allc(k=.75,odds=odds,over=over)[1];hi=allc(k=1.5,odds=odds,over=over)[1]
    g=1.1**(5-t);print(f'{label:<58}{lo/g:7.2f}{px5/g:7.2f}{min(hi/g,px5/1.07**(5-t)):7.2f}')
hi_asp=[1875,2060,2450,2620,2650,2680,2710];lo_asp=[1875,2060,2040,2050,2060,2070,2080]
ev('Feb 2027 no news',.17)
ev('Feb 2027 good: odds 22/47/31',.17,{'Bear':.22,'Base':.47,'Bull':.31})
ev('Feb 2027 bad: odds 40/46/14',.17,{'Bear':.40,'Base':.46,'Bull':.14})
ev('end 2027 no news',1.0)
ev('xF approved near $7,500: base price up, odds 22/47/31',1.0,{'Bear':.22,'Base':.47,'Bull':.31},{'Base':dict(asp=hi_asp,gm=.68,om=.11)})
ev('xF approved near $5,000: base as is, odds 26/50/24',1.0,{'Bear':.26,'Base':.50,'Bull':.24})
ev('xF refused or two years late: odds 42/46/12',1.0,{'Bear':.42,'Base':.46,'Bull':.12},{'Base':dict(asp=lo_asp,gm=.64,om=.05)})
print('\nBig version: price x shares, sales needed')
for m in(5,10):
    for yrs,ev_s,sh in((5,6.65,1.27),(10,5.0,1.5)):
        mv=PRICE*m*SHARES0*sh; print(f'{m}x in {yrs} years: value {mv/1000:,.0f}B at {ev_s} times sales needs {mv/ev_s/1000:,.1f}B of sales, {((mv/ev_s/1684)**(1/yrs)-1):.0%} a year; return {m**(1/yrs)-1:.0%} a year')
