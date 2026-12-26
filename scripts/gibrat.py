import pandas as pd, numpy as np, sys; sys.path.insert(0,'scripts'); from style import *
import statsmodels.api as sm
rows=[]
def slope(p0,p1,yrs,label,country,mid):
    p0=np.asarray(p0,float); p1=np.asarray(p1,float); ok=(p0>=1000)&(p1>0)
    g=((p1[ok]/p0[ok])**(1/yrs)-1)*100; x=np.log10(p0[ok]); X=sm.add_constant(x)
    r=sm.RLM(g,X,M=sm.robust.norms.HuberT()).fit()
    rows.append(dict(country=country,period=label,mid=mid,slope=r.params[1],se=r.bse[1],intercept=r.params[0],n=ok.sum(),xmin=x.min(),xmax=x.max()))
import sys; sys.path.insert(0,'scripts'); from units import *
w,FUKU=jp_wide(); ys=sorted(w.columns)
for a,b in zip(ys[:-1],ys[1:]):
    g=(w[b]/w[a])**(1/(b-a))-1; ok=jp_ok(w,a,b,FUKU); slope(w.loc[ok,a],w.loc[ok,b],b-a,f'{a}-{b}','Japan',(a+b)/2)
w=kr_wide()
for a in range(2008,2021,2):
    b=a+5; ok=kr_ok(w,a,b)
    slope(w.loc[ok,a],w.loc[ok,b],5,f'{a}-{b}','Korea',a+2.5)
w=it_wide()
for a in range(2002,2021,2):
    b=a+5; ok=w[a].notna()&w[b].notna(); slope(w.loc[ok,a],w.loc[ok,b],5,f'{a}-{b}','Italy',a+2.5)
M=pd.read_csv('master/growth_windows_municipal.csv')
for a,b in [(1979,1989),(1989,2010),(2002,2021),(2010,2021)]:
    d=M[(M.country=='Russia')&(M.y0==a)&(M.y1==b)]; slope(d.pop0,d.pop1,b-a,f'{a}-{b}','Russia',(a+b)/2)
R=pd.DataFrame(rows); R.to_csv('master/gibrat_slopes.csv',index=False); print(R.round(3).to_string())
