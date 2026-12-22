"""Pooled (population-weighted) growth split into citizens vs foreign residents, 4 size groups. Italy vs Japan."""
import pandas as pd, numpy as np, os
G=[0,1e4,5e4,3e5,1e12]; L=['Small\n<10k','Small-medium\n10–50k','Large-medium\n50–300k','Large\n300k+']
f='clean/italy_citizenship_comuni_2002_2025.csv'; f=f if os.path.exists(f) else f+'.gz'
C=pd.read_csv(f,dtype={'code':str}); C=C[C.code.str.len()==6]
W=C.pivot_table(index='code',columns='year',values=['total','foreign','italian'])
rows=[]
def add(country,win,P0,C0,C1,F0,F1,yrs):
    d=pd.DataFrame(dict(P0=P0,C0=C0,C1=C1,F0=F0,F1=F1)).dropna(); d=d[d.P0>0]
    d['g']=pd.cut(d.P0,G,labels=L,right=False)
    for g,x in d.groupby('g',observed=True):
        P0=x.P0.sum(); dC=x.C1.sum()-x.C0.sum(); dF=x.F1.sum()-x.F0.sum()
        rows.append(dict(country=country,window=win,group=g.replace('\n',' '),n=len(x),pop_start=P0,
          foreign_contrib=dF/P0/yrs*100,citizen_contrib=dC/P0/yrs*100,total=(dF+dC)/P0/yrs*100,
          citizen_only_growth=((x.C1.sum()/x.C0.sum())**(1/yrs)-1)*100,
          foreign_share_start=x.F0.sum()/P0*100,foreign_share_end=x.F1.sum()/(x.C1.sum()+x.F1.sum())*100))
for a,b in [(2005,2015),(2015,2025)]:
    add('Italy',f'{a}–{b}',W[('total',a)],W[('italian',a)],W[('italian',b)],W[('foreign',a)],W[('foreign',b)],b-a)
J=pd.read_csv('clean/japan_nationality_2015_2026.csv',dtype={'c5':str})
add('Japan','2015–2026',J.P0,J.J0,J.J1,J.F0,J.F1,11)
R=pd.DataFrame(rows); R.to_csv('master/immigration_4groups.csv',index=False)
pd.set_option('display.width',220); print(R.drop(columns='pop_start').round(2).to_string())
