import pandas as pd, numpy as np, sys; sys.path.insert(0,'scripts'); from style import *
import statsmodels.api as sm
import os; f='clean/italy_citizenship_comuni_2002_2025.csv'; f=f if os.path.exists(f) else f+'.gz'
C=pd.read_csv(f,dtype={'code':str}); C=C[C.code.str.len()==6]
W=C.pivot_table(index='code',columns='year',values=['total','foreign','italian'])
ED=[0,1e3,3e3,1e4,3e4,1e5,3e5,1e9]; LB=['<1k','1–3k','3–10k','10–30k','30–100k','100–300k','>300k']
out=[];slopes=[]
for a,b in [(2005,2015),(2015,2025),(2005,2025)]:
    P0=W[('total',a)];P1=W[('total',b)];I0=W[('italian',a)];I1=W[('italian',b)];F0=W[('foreign',a)];F1=W[('foreign',b)]
    ok=(P0>0)&(P1>0)&(I0>0)&(I1>0); yrs=b-a
    d=pd.DataFrame({'P0':P0,'g_tot':((P1/P0)**(1/yrs)-1)*100,'g_ita':((I1/I0)**(1/yrs)-1)*100,
       'c_ita':(I1-I0)/P0/yrs*100,'c_for':(F1-F0)/P0/yrs*100,'fshare0':F0/P0*100,'fshare1':F1/P0*100})[ok]
    d['b']=pd.cut(d.P0,ED,labels=LB,right=False)
    nat_t=((P1[ok].sum()/P0[ok].sum())**(1/yrs)-1)*100; nat_i=((I1[ok].sum()/I0[ok].sum())**(1/yrs)-1)*100
    g=d.groupby('b',observed=True).agg(n=('P0','size'),med_total=('g_tot','median'),med_italians=('g_ita','median'),
        mean_contrib_italians=('c_ita','mean'),mean_contrib_foreign=('c_for','mean'),foreign_share_start=('fshare0','median'),foreign_share_end=('fshare1','median')).reset_index()
    g['window']=f'{a}-{b}'; g['nat_total']=nat_t; g['nat_italians']=nat_i; out.append(g)
    x=sm.add_constant(np.log10(d.P0[d.P0>=1000]))
    for col in ['g_tot','g_ita']:
        r=sm.RLM(d.loc[d.P0>=1000,col],x,M=sm.robust.norms.HuberT()).fit()
        slopes.append(dict(window=f'{a}-{b}',series='total' if col=='g_tot' else 'Italian citizens only',slope=r.params.iloc[1],se=r.bse.iloc[1],n=int((d.P0>=1000).sum()),breakeven=10**(-r.params.iloc[0]/r.params.iloc[1])))
O=pd.concat(out); S=pd.DataFrame(slopes)
O.to_csv('master/italy_citizenship_decomposition.csv',index=False); S.to_csv('master/italy_citizenship_slopes.csv',index=False)
pd.set_option('display.width',200); print(O.round(2).to_string()); print(S.round(3).to_string())
