import pandas as pd, numpy as np
NAME={'JPN':'Japan','ITA':'Italy','KOR':'Korea','RUS':'Russia'}
L=[]
for iso,c in NAME.items():
    d=pd.read_csv(f'clean/ghsl_clusters_{iso}_thr300.csv'); d['country']=c; L.append(d)
G=pd.concat(L)
rows=[]
for y0,y1 in [(2000,2020),(2010,2020),(1975,2000),(1975,1985),(1985,2000),(1975,2020)]:
    d=G[['country','iso','cluster','lat','lon','cells',f'pop{y0}',f'pop{y1}']].rename(columns={f'pop{y0}':'pop0',f'pop{y1}':'pop1'})
    d=d[(d.pop0>=500)&(d.pop1>0)].copy(); d['y0']=y0; d['y1']=y1; rows.append(d)
W=pd.concat(rows); W['years']=W.y1-W.y0; W['cagr']=(W.pop1/W.pop0)**(1/W.years)-1
W.to_csv('master/growth_windows_ghsl_clusters.csv',index=False)
print(W.groupby(['country','y0','y1']).size().unstack(0))
