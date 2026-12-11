import csv, math
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
ROOT=Path(__file__).resolve().parents[1]/'reference'/'Day_34_VALUORA'
def read(name):
 with open(ROOT/(name+'.csv'),newline='') as f:
  return [{k:convert(v) for k,v in r.items()} for r in csv.DictReader(f)]
def convert(v):
 try:return float(v)
 except ValueError:return v
H=read('historical_financials'); A=read('scenario_assumptions'); anchor=H[-1]
def forecast(scenario='Base',growth=None,margin=None):
 rows=[]; rev=anchor['revenue']; op=anchor['opex']; owc=anchor['owc']; cash=anchor['cash']; debt=anchor['short_debt']+anchor['long_debt']
 for a in sorted([a for a in A if a['scenario']==scenario],key=lambda a:a['year']):
  rev*=1+(a['growth'] if growth is None else growth); cogs=rev*a['cogs_share']; op=op*(1+a['opex_growth']) if margin is None else rev-cogs-rev*margin; gp=rev-cogs; ebitda=gp-op; da=rev*a['da_share']; ebit=ebitda-da; interest=a['interest'] if a['interest']>=0 else debt*a['cost_debt']; pbt=ebit-interest; tax=max(0,pbt)*a['tax_rate']; ni=pbt-tax; ar=rev*(1-a['cash_sales_share'])*a['collection_days']/365; inventory=cogs*a['inventory_days']/365; ap=cogs*a['supplier_days']/365; newowc=ar+inventory-ap; delta=newowc-owc; capex=a['capex']; fcff=ebit*(1-a['tax_rate'])+da-capex-delta; borrowing=a['loan_proceeds']-a['debt_repayment']; fcfe=ni+da-capex-delta+borrowing; oc=cash; od=debt; debt+=borrowing; cash+=fcfe-a['dividend']; owc=newowc
  rows.append(dict(scenario=scenario,year=a['year'],revenue=rev,cogs=cogs,gross_profit=gp,opex=op,ebitda=ebitda,da=da,ebit=ebit,interest=interest,pbt=pbt,tax=tax,net_income=ni,ar=ar,inventory=inventory,ap=ap,owc=owc,delta_owc=delta,capex=capex,fcff=fcff,fcfe=fcfe,debt=debt,cash=cash,opening_cash=oc,opening_debt=od,gross_margin=gp/rev,ebitda_margin=ebitda/rev,funding_gap=max(0,75-cash)))
 return rows
def capital(s):
 a=next(a for a in A if a['scenario']==s); d=a['debt_weight']; e=1-d; beta=a['unlevered_beta']*(1+(1-a['tax_rate'])*d/e); ke=a['rf']+beta*a['erp']; kd=a['cost_debt']*(1-a['tax_rate']); return dict(scenario=s,levered_beta=beta,cost_equity=ke,after_tax_debt=kd,equity_weight=e,wacc=ke*e+kd*d)
def dcf(s='Base',w=None,g=None,m=None,growth=None,margin=None):
 a=next(a for a in A if a['scenario']==s); w=capital(s)['wacc'] if w is None else w; g=a['terminal_growth'] if g is None else g; m=a['exit_multiple'] if m is None else m
 if not all(map(math.isfinite,[w,g,m])) or w<=max(g,0) or m<=0:raise ValueError('Require positive WACC > terminal growth and positive multiple')
 f=forecast(s,growth,margin); pv=sum(r['fcff']/(1+w)**i for i,r in enumerate(f,1)); tv=f[-1]['fcff']*(1+g)/(w-g); ex=f[-1]['ebitda']*m; pvt=tv/(1+w)**5; pve=ex/(1+w)**5; ev=pv+pvt; ee=pv+pve; nd=616; eq=ev-nd; eqe=ee-nd; gs='OK' if tv>0 and ev>0 else 'N/M: nonpositive terminal FCFF or EV'; es='OK' if ee>0 else 'N/M: nonpositive EV'
 return dict(scenario=s,pv_fcff=pv,terminal_growth_value=tv,exit_terminal_value=ex,pv_terminal_growth=pvt,pv_terminal_exit=pve,ev_growth=ev,ev_exit=ee,net_debt=nd,equity_growth=eq,equity_exit=eqe,per_share_growth=eq/10,per_share_exit=eqe/10,terminal_share=pvt/ev if ev else None,growth_status=gs,exit_status=es,indicative_share_growth=eq/10 if gs=='OK' else 'N/M',indicative_share_exit=eqe/10 if es=='OK' else 'N/M')
def relative():
 peers=read('comparable_companies'); out=[]
 for method,num,den in [('ev_ebitda','enterprise_value','ebitda'),('ev_revenue','enterprise_value','revenue'),('pe','equity_value','net_income'),('pb','equity_value','book_equity')]:
  vals=[p[num]/p[den] for p in peers if p[den]>0 and p[num]>0]; q1,med,q3=np.quantile(vals,[.25,.5,.75]); metric=anchor['equity' if den=='book_equity' else den]; isev=num=='enterprise_value'; eq=med*metric-(616 if isev else 0); out.append(dict(method=method,mean=float(np.mean(vals)),median=float(med),q1=float(q1),q3=float(q3),enterprise_value=float(eq+616),equity_value=float(eq),per_share=float(eq/10),low_equity=float(q1*metric-(616 if isev else 0)),high_equity=float(q3*metric-(616 if isev else 0))))
 return out
def sensitivity():
 out=[]
 for r in read('expected_sensitivity'):
  x,y=r['x'],r['y']; t=r['table']; v=dcf(w=x,g=y)['ev_growth'] if t=='WACC-growth' else dcf(w=x,m=y)['ev_exit'] if t=='WACC-exit' else dcf(growth=x,margin=y)['ev_growth']; out.append(dict(table=t,x=x,y=y,ev=v))
 return out
def reverse(target):
 f=lambda m:dcf(growth=.06,margin=m)['ev_growth']-target
 m=brentq(f,.05,.30);return dict(margin=m,residual=f(m))
def validate():
 groups=[('projected_financials',[r for s in ['Bear','Base','Bull'] for r in forecast(s)]),('cost_of_capital',[capital(s) for s in ['Bear','Base','Bull']]),('expected_dcf_results',[dcf(s) for s in ['Bear','Base','Bull']]),('expected_relative_valuation',relative()),('expected_sensitivity',sensitivity())]; out=[]
 for name,actual in groups:
  ref=read(name); n=0; fail=[]
  for i,(r,a) in enumerate(zip(ref,actual)):
   for k,v in r.items():
    n+=1; x=a.get(k); ok=abs(x-v)<=1e-6 if isinstance(v,float) and isinstance(x,(float,int)) else x==v
    if not ok:fail.append([i,k,v,x])
  out.append(dict(name=name,total=n,passed=n-len(fail),failures=fail))
 return out
if __name__=='__main__':
 print(validate());print(reverse(2000))
