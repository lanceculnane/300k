"""How 'connected' is each country's settlement network? For every unit: distance to the nearest OTHER unit of 50k+, 100k+, 300k+ and 1M+,
number of 10k+ places within 30 km, and population within 50 km (excluding itself). Then country summaries and within-country regressions."""
import pandas as pd, numpy as np, statsmodels.formula.api as smf
from sklearn.neighbors import BallTree
G=pd.read_csv('master/geo_distance_all_countries.csv',dtype={'unit':str}); R=6371.0
out=[]
for c,g in G.groupby('country'):
    g=g.dropna(subset=['lat','lon','pop']).reset_index(drop=True); X=np.radians(g[['lat','lon']].values)
    for th in [5e4,1e5,3e5,1e6]:
        m=g['pop']>=th; T=BallTree(X[m],metric='haversine'); k=min(2,m.sum())
        d,i=T.query(X,k=k); d=d*R; idx=np.where(m)[0][i]
        self_=idx[:,0]==np.arange(len(g)); g[f'd{int(th/1e3)}k']=np.where(self_, d[:,1] if k>1 else np.nan, d[:,0])
    T=BallTree(X,metric='haversine')
    nb=T.query_radius(X,r=30/R); big=g['pop'].values>=1e4
    g['n10k_30km']=[big[j].sum()-big[n] for n,j in enumerate(nb)]
    nb=T.query_radius(X,r=50/R); p=g['pop'].values
    g['pop_50km']=[p[j].sum()-p[n] for n,j in enumerate(nb)]
    out.append(g)
G=pd.concat(out); G.to_csv('master/network_geography_units.csv',index=False)
# country summary for small places (<10k) and for all, population-weighted medians
def wmed(v,w):
    o=np.argsort(v.values); v=v.values[o]; w=w.values[o]; c=np.cumsum(w)/w.sum(); return v[np.searchsorted(c,0.5)]
rows=[]
for c,g in G.groupby('country'):
    for lab,s in [('all units',g),('units <10k',g[g['pop']<1e4]),('units 10–50k',g[(g['pop']>=1e4)&(g['pop']<5e4)])]:
        if len(s)<5: continue
        r=dict(country=c,group=lab,n=len(s),residents=s['pop'].sum())
        for k in ['d50k','d100k','d300k','d1000k','n10k_30km','pop_50km']: r[k+'_wmedian']=wmed(s[k],s['pop'])
        r['share_within_30km_of_50k']=(s['pop'][s.d50k<=30].sum()/s['pop'].sum())*100
        r['share_within_30km_of_100k']=(s['pop'][s.d100k<=30].sum()/s['pop'].sum())*100
        rows.append(r)
S=pd.DataFrame(rows); S.to_csv('master/network_geography_summary.csv',index=False)
pd.set_option('display.width',250); print(S.round(1).to_string())
# regressions: post-peak relative growth on size and each distance, units >=300 people, excluding 1M+ cities
P=pd.read_csv('master/postpeak_growth_with_distance.csv',dtype={'unit':str})
P['unit']=P.unit.astype(str)
G['unit']=G.unit.astype(str)
def norm(c,u): return u.lstrip('0') if c in('Japan','Korea') else u
P['k']=[norm(c,u) for c,u in zip(P.country,P.unit)]; G['k']=[norm(c,u) for c,u in zip(G.country,G.unit)]
M=P.merge(G[['country','k','d50k','d100k','d300k','d1000k','n10k_30km','pop_50km']],on=['country','k'],how='inner')
M=M[(M.pop0>=300)&(M.pop0<1e6)].copy()
for k in ['d50k','d100k','d300k','d1000k']: M['l'+k]=np.log10(M[k].fillna(M[k].max())+10)
M['lpop']=np.log10(M.pop0); M['lpop50']=np.log10(M.pop_50km+1e3)
rr=[]
for c,g in M.groupby('country'):
    for f in ['rel ~ lpop','rel ~ lpop + ld1000k','rel ~ lpop + ld100k','rel ~ lpop + ld50k','rel ~ lpop + ld50k + ld1000k','rel ~ lpop + lpop50']:
        try: r=smf.ols(f,g).fit(cov_type='HC1')
        except Exception as e: continue
        d=dict(country=c,model=f,n=int(r.nobs),r2=r.rsquared)
        for t in r.params.index[1:]: d['b_'+t]=r.params[t]; d['p_'+t]=r.pvalues[t]
        rr.append(d)
RR=pd.DataFrame(rr); RR.to_csv('master/network_geography_regressions.csv',index=False)
print(RR.round(3).to_string())
