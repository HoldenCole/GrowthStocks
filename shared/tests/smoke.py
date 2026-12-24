"""Engine test: one-segment dummy config on RKLB history. Verifies checks pass and scenario/selector mechanics work."""
import sys; sys.path.insert(0,'/home/user/GrowthStocks/shared/scripts')
from modelkit import *; from std import standard; from recalc import recalc
H,src=standard('RKLB')
for fr in H:
    for e in H[fr]: H[fr][e]['seg_all']=H[fr][e]['rev']
S=lambda k,l,u,f,v,w='test',s='test':(k,l,u,f,v,w,s)
q=H['Q']['2026-09-30']; n=11
cfg=dict(ticker='TEST',name='Test',cur='USD',gaap='US GAAP',stub=1,last_actual='2026-09-30',price=57.4,price_date='2026-12-23',price_src='x',fy_label=lambda d:f'FY{d:%y}',
 segments=[('all','All')],hist=H,sources=src,ppe_classes=[('core','Core','declining')],debt=[('t','Term')],
 globals=[('open_ppe_core','o','m',q['ppe'],'m','',''),('open_debt_t','o','m',q['debt'],'m','','')],
 scalars=[S('prob','p','%','p',[.3,.5,.2]),S('wacc','w','%','p',.12),S('tg','g','%','p',.03),S('tm','m','%','p',[.1,.2,.25]),S('ronic','r','%','p',.2),S('tax_rate','t','%','p',.23),S('dep_cogs','d','%','p',.6),S('am_cogs','d','%','p',.6),S('sbc_cogs','d','%','p',.2),S('sbc_rnd','d','%','p',.4),S('min_cash','c','m','m',300),S('nol0','n','m','m',600),S('other_claims','c','m','m',0),S('exit_metric','x','#','i',1),S('exit_eb5','x','x','x',20),S('exit_s5','x','x','x',5),S('exit_eb10','x','x','x',15),S('exit_s10','x','x','x',4),S('div_ps','d','$','n2',0),S('w_dcf','w','%','p',.5),S('w_exit','w','%','p',.5),S('w_cust','w','%','p',0)],
 series=[S('g','growth','%','p',{'Bear':[0]+[.1]*10,'Base':[0]+[.35]*5+[.2]*5,'Bull':[0]+[.5]*5+[.25]*5}),S('vc','var','%','p',[.6]*n),S('fx','fix','$m','m',[90]+[400]*10),S('sbc_pct','sbc','%','p',[.08]*n),S('capex_core_p','cx','%','p',[.08]*n),S('dep_core_r','dr','%','p',[.15]*n),S('amort_d','am','$m','m',[8]+[32]*10),S('cash_yield','y','%','p',[.04]*n),S('px_index','px','x','n2',[1+.1*i for i in range(n)]),
  *[S(k+'_pct',k,'%','p',[v]*n) for k,v in dict(ar=.25,inv=.3,oca=.13,ap=.12,cl=.45,ocl=.1).items()]],
 driver_rows=[Row('rev_all_d','Revenue',d='={rev_all_d<}*(1+{g})',d0='=285',ab='rev')],
 costs=[('v','Variable','cogs',None,'vc',None),('f','Fixed','rnd',None,None,'fx')],
 shares=dict(basic=[('Common',632.02,'2026-11-04','10-Q')],options=[('opt',10,5,'x')],converts=[('cv',0,20,'x')]),
 case_story={n:n for n in CASES},val_note='t',verdict='t',
 reverse=dict(m0=-.25,m0_why='',s2c=1.5,s2c_why='',margins=[.1,.15,.2,.25,.3],verdict=['t']),
 peers=[('A','A',100,50,20,10,.1,'x')],comp_gp=319,comp_ebitda=None,guidance=[('Rev','Q4',280,300,None,'{rev@fq0}','m','x','y')])
for k in list(cfg['hist']['Q']):
    pass
m=Model(cfg); p='/tmp/claude-0/s/003028839919/scratchpad/smoke.xlsx'; meta=m.build(p); e=recalc(p); print('errors',len(e),e[:15])
from openpyxl import load_workbook
wb=load_workbook(p,data_only=True); print(wb['Checks']['D2'].value); [print(r[0].value,r[1].value) for r in wb['Checks'].iter_rows(min_row=5) if r[1].value is not True]
def show(s,a,b,w=9):
    for r in wb[s].iter_rows(min_row=a,max_row=b):
        print(' | '.join((f'{c.value:.3g}' if isinstance(c.value,float) else str(c.value or ''))[:40 if i==0 else w] for i,c in enumerate(r[:16])))
if __name__=='__main__':
    show('Summary',1,30); show('Valuation',4,40); show('ReverseDCF',60,75); show('Sensitivity',20,50)
