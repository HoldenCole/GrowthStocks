"""Second calculation in plain Python. It reads the inputs and nothing else: it solves the share price path, values Titan and works out the stop value of every case itself.
The workbook's results are read at the end, only to print them next to mine. Half years to June 2028, whole years after that."""
import importlib.util as u, sys, json, csv
R='/home/user/GrowthStocks/'; sys.path[:0]=[R+'shared/scripts']; D=R+'companies/IPX/data/processed/'
sp=u.spec_from_file_location('mm',R+'companies/IPX/model.py'); m=u.module_from_spec(sp); sp.loader.exec_module(m); c=m.config(); PRICE=c['price']
def titan():
    """After-tax value of the mine at study prices, with yttrium at its past average. 2026 money, 8% a year, middle of each year."""
    h=.5*sum(float(r['percent_of_concentrate'])*10*float(r['average_2021_2025_usd_kg' if r['oxide']=='Y' else 'study_price_usd_kg']) for r in csv.DictReader(open(D+'titan_oxides.csv')))
    tot=nol=0
    for y in range(16):
        a=(0,.2,1,1,1,.8)[y] if y<6 else 0; b=0 if y<5 else .2 if y==5 else .8 if y==15 else 1
        rev=(a*(1981*h+46228*353+9772*1471+27622*829)+b*(5287*h+118658*353+24656*1471+65668*829))/1e6; cap={0:228.126*.65,1:228.126*.35,4:76.599,5:76.599}.get(y,0); e=rev-a*45.333-b*109.255
        ti=e-cap-min(.14*rev,max(0,.5*(e-cap)))
        if ti<0: nol-=ti; tax=0
        else: x=min(nol,.8*ti); nol-=x; tax=(ti-x)*(.21*.935+.065)
        tot+=(e-cap-tax)/1.08**(y+.5)
    return tot
TN=titan()
def run(j,n,px):
    """px: price of new shares by fiscal year. Returns the value parts of one case."""
    S={x[0]:(x[4][j] if isinstance(x[4],list) else x[4]) for x in c['scalars']}; X={x[0]:(x[4][n] if isinstance(x[4],dict) else x[4]) for x in c['series']}
    w=S['wacc']; cash=cash0=35.244+46.1; debt=debt0=4.159; sh=sh0=36.971305; ppe=41.186; nwc0=3.282+3.908+1.534-10.45-1.772-.738; cap=200; pv=prf=new=rai=0; nol=149; out={}; TI=S['ti_pct']*TN; prev=0
    pay=lambda: max(0,S['proc_px']+cash-debt+TI-S['close_c'])/sh
    for y in range(10):
        cap=cap if y==0 else cap+X['add'][y-1]; t=X['t_sold'][y]; pt=t*X['mx_part'][y]; mt=t*X['mx_mill'][y]; rp=pt*X['p_part'][y]/1000; rev=rp+mt*X['p_mill'][y]/1000+(t-pt-mt)*X['p_pow'][y]/1000; inf=1.025**(1.5+y)
        plant=X['cf'][y]*inf*(X['fixf'][y]*(S['fx0']+S['fx1']*cap/1000)+S['varc']*max(t,X['minrun'][y])/1000); make=rp*X['part_c'][y]+mt*X['mill_c'][y]/1000
        fixed=X['rnd_f'][y]+X['sga_f'][y]+X['oneoff'][y]-X['army'][y]+plant; gross=(X['add'][y]*S['k_unit']/1000*S['over']+X['finish'][y]+S['maint']*cap*S['k_unit']/1000)*inf-X['paid'][y]; capex=gross-min(X['grant'][y],gross*.5)
        for h,ph in (((0,(.3,.35)[y]),(1,(.7,.65)[y])) if y<2 else ((None,1.),)):
            fr=.5 if h is not None else 1.; mid=(y+.25+.5*h if h is not None else y+.5)-.48; r_=rev*ph; eb=r_-make*ph-fixed*fr; cx=capex*fr; dep=(ppe+cx/2)*(1-(1-.09)**fr) if fr<1 else (ppe+cx/2)*.09; ppe+=cx-dep; sbc=X['sbc_pct'][y]*fr
            ti=eb-dep-1.3*fr-sbc; tax=0
            if ti<0: nol-=ti
            else: q=min(nol,.8*ti); nol-=q; tax=(ti-q)*S['tax_rate']
            ttm=r_ if h is None else (prev+r_ if h==0 else rev); wc=lambda a: X[a+'_fl'][y]+X[a+'_pct'][y]*ttm; nwc=wc('ar')+wc('inv')+wc('oca')-wc('ap')-wc('cl')-wc('ocl'); f=eb-cx-tax-(nwc-nwc0); nwc0=nwc
            dr=(X['draw_new'][y]-X['repay_new'][y]-X['repay_loan'][y])*fr; fin=cash*X['cash_yield'][y]*fr-debt*.08*fr+dr; debt+=dr; d=(1+w)**-max(.02,mid); pv+=(f-sbc)*d; cash+=f+fin; plan=X['eq_raise'][y] if h==1 else 0; cash+=plan
            r=max(0,S['min_cash']-cash); cash+=r; r+=plan; q=r/(px[y]*PRICE); new+=q; rai+=r; prf+=r*d; sh+=q+sbc/(px[y]*PRICE); prev=r_ if h==1 else prev
            if (y,h)==(0,1): jun27=pay()
            if (y,h)==(1,0): early=pay()
            if y==2: late=pay()
        out[27+y]=dict(rev=rev,eb=rev-make-fixed,cash=cash,debt=debt,sh=sh,ebit=ti)
    o=out[31]; e=out[36]; g=S['tg']; mg=max(0,e['ebit']/e['rev']); tv=e['rev']*(1+g)*mg*(1-S['tax_rate'])*(1-g/S['ronic'])/(w-g)*(1+w)**-9.02
    own=(pv+tv+cash0-debt0+TI+prf)/(sh0+new); p5,p10=((S[k]*a['rev']+a['cash']-a['debt']+TI)/a['sh'] for k,a in (('exit_s5',o),('exit_s10',e))); E,L=early/(1+w)**1.02,late/(1+w)**2.52; stop=S['p_early']*E+(1-S['p_early'])*L; k=S['w_exit']
    if not k: p5=p10=S['p_early']*early+(1-S['p_early'])*late
    val=k*p5/(1+w)**4.52+(1-k)*max(own,(stop-k*p5/(1+w)**4.52)/(1-k)) if k else max(own,stop)
    return dict(val=val,run=own,early=E,late=L,stop=stop,p5=p5,p10=p10,rai=rai,rev31=o['rev'],eb31=o['eb'],sh31=o['sh'],jun27=jun27,k=k,w=w,ti=TI)
def solve(j,n):
    px=[.85]+[.5]*9
    for _ in range(400):
        r=run(j,n,px); p5,p10=max(r['p5'],.05),max(r['p10'],.05)
        new=[.85]+[.9/PRICE*(r['jun27'] if not r['k'] else p5/(1+r['w'])**(4.5-y) if y<=4.5 else p5*(p10/p5)**((y-4.5)/5)) for y in range(1,10)]; gap=max(abs(a/b-1) for a,b in zip(new,px)); px=[.6*a+.4*b for a,b in zip(px,new)]
        if gap<1e-7: break
    return r,px
if __name__=='__main__':
    res=json.load(open(D+'results.json')); path=json.load(open(D+'px_path.json')); print('Titan study value without the yttrium spike: %.0f here, %.0f in the workbook'%(TN,res['rows']['Base']['v_ti']['FY27']/.10)); tot=0
    for j,n in enumerate(('Bear','Base','Bull')):
        r,px=solve(j,n); W=res['rows'][n]; V=lambda k: W[k]['FY27']; P=[x for x in c['scalars'] if x[0]=='prob'][0][4][j]; tot+=P*r['val']
        print(f"{n}: VALUE {r['val']:.2f}/{res['V']['val'][n]:.2f} | stop early {r['early']:.2f}/{V('v_early'):.2f} late {r['late']:.2f}/{V('v_late'):.2f} both {r['stop']:.2f}/{V('v_sale'):.2f} | carry on {r['run']:.2f}/{V('v_run'):.2f} | FY31 price {r['p5']:.2f}/{res['V']['p5'][n]:.2f} sales {r['rev31']:.1f}/{W['rev']['FY31']:.1f} EBITDA {r['eb31']:.1f}/{W['ebitda_adj']['FY31']:.1f} shares {r['sh31']:.1f}/{W['sh']['FY31']:.1f} | raised {r['rai']:.0f}/{V('v_rai'):.0f} | sale price FY28 {px[1]*PRICE:.2f}/{path[n][2]*PRICE:.2f}, FY31 {px[4]*PRICE:.2f}/{path[n][5]*PRICE:.2f}")
    print(f"weighted {tot:.2f}/{res['V']['val']['W']:.2f}   (mine/workbook)")
