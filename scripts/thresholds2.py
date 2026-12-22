import pandas as pd, numpy as np
from statsmodels.nonparametric.smoothers_lowess import lowess
rng=np.random.default_rng(1)
M=pd.read_csv('master/growth_windows_municipal.csv')
S={'Japan':[(2015,2020),(2010,2020),(2000,2020),(1980,2000)],'Italy':[(2020,2025),(2015,2025),(2005,2025)],'Russia':[(2010,2021),(2002,2021),(1989,2010)],'Korea':[(2020,2025),(2015,2025),(2008,2025)]}
grid=np.linspace(2.5,7,181)
def cross(lx,y):
    l=lowess(y,lx,frac=0.35,xvals=grid[(grid>=lx.min())&(grid<=lx.max())]); g=grid[(grid>=lx.min())&(grid<=lx.max())]
    ok=~np.isnan(l); g,l=g[ok],l[ok]
    idx=np.where((l[:-1]<0)&(l[1:]>=0))[0]
    return 10**g[idx[-1]] if len(idx) else np.nan
def share50(lx,dec):
    l=lowess(dec.astype(float),lx,frac=0.35,xvals=grid[(grid>=lx.min())&(grid<=lx.max())]); g=grid[(grid>=lx.min())&(grid<=lx.max())]
    idx=np.where((l[:-1]>0.5)&(l[1:]<=0.5))[0]; return 10**g[idx[-1]] if len(idx) else np.nan
rows=[]; pooled=[]
for c,ws in S.items():
    for a,b in ws:
        d=M[(M.country==c)&(M.y0==a)&(M.y1==b)].copy(); nat=(d.pop1.sum()/d.pop0.sum())**(1/(b-a))-1
        d['rel']=d.cagr-nat; lx=np.log10(d.pop0.values)
        est={k:f(lx,v) for k,f,v in [('abs0',cross,d.cagr.values),('rel0',cross,d.rel.values),('dec50',share50,(d.cagr<0).values)]}
        bs={k:[] for k in est}
        for _ in range(100):
            i=rng.integers(0,len(d),len(d))
            bs['abs0'].append(cross(lx[i],d.cagr.values[i])); bs['rel0'].append(cross(lx[i],d.rel.values[i])); bs['dec50'].append(share50(lx[i],(d.cagr.values[i]<0)))
        r=dict(country=c,window=f'{a}-{b}',n=len(d),national_cagr_pct=round(nat*100,2))
        for k in est:
            arr=np.array(bs[k]); r[k]=est[k]; r[k+'_lo']=np.nanpercentile(arr,5) if np.isfinite(arr).any() else np.nan; r[k+'_hi']=np.nanpercentile(arr,95) if np.isfinite(arr).any() else np.nan; r[k+'_found_pct']=np.isfinite(arr).mean()*100
        rows.append(r)
        if (a,b) in [(2010,2020),(2015,2025),(2010,2021)] and not (c=='Italy' and False): pooled.append(d[['pop0','rel','cagr']].assign(country=c))
P=pd.concat(pooled)
def avgcurve(P):
    cs=[]
    for c,g in P.groupby('country'):
        lx=np.log10(g.pop0.values); gg=grid[(grid>=3.0)&(grid<=6.5)]
        cs.append(lowess(g.rel.values,lx,frac=0.35,xvals=gg))
    m=np.nanmean(np.vstack(cs),axis=0); gg=grid[(grid>=3.0)&(grid<=6.5)]
    idx=np.where((m[:-1]<0)&(m[1:]>=0))[0]; return 10**gg[idx[-1]] if len(idx) else np.nan
est=avgcurve(P); vals=[]
for _ in range(100):
    Q=pd.concat([g.sample(len(g),replace=True,random_state=int(rng.integers(1e9))) for _,g in P.groupby('country')])
    vals.append(avgcurve(Q))
rows.append(dict(country='AVERAGE of country curves (relative growth)',window='latest decade',n=len(P),rel0=est,rel0_lo=np.nanpercentile(vals,5),rel0_hi=np.nanpercentile(vals,95),rel0_found_pct=np.isfinite(vals).mean()*100))
T=pd.DataFrame(rows); T.to_csv('master/threshold_estimates_municipal.csv',index=False)
pd.set_option('display.width',250)
f=lambda v: '' if pd.isna(v) else f'{v/1e3:,.0f}k'
out=T[['country','window','n']].copy()
for k in ['abs0','rel0','dec50']: out[k]=[f"{f(a)} [{f(b)}–{f(c)}] ({p:.0f}%)" if pd.notna(a) or pd.notna(b) else '—' for a,b,c,p in zip(T[k],T[k+'_lo'],T[k+'_hi'],T[k+'_found_pct'].fillna(0))]
print(out.to_string()); out.to_csv('reports/threshold_table.csv',index=False)
