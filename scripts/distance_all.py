import pandas as pd, numpy as np, sys; sys.path.insert(0,'scripts'); from style import *
import statsmodels.formula.api as smf
from statsmodels.nonparametric.smoothers_lowess import lowess
G=pd.read_csv('clean/geo_units_all.csv',dtype={'unit':str})
def hav(lat,lon,blat,blon):
    la=np.radians(lat)[:,None]; lo=np.radians(lon)[:,None]; bl=np.radians(blat)[None]; bo=np.radians(blon)[None]
    return 6371*np.arccos(np.clip(np.sin(la)*np.sin(bl)+np.cos(la)*np.cos(bl)*np.cos(lo-bo),-1,1))
CAP={'Japan':'特別区部','Korea':'서울특별시','Italy':'Roma','Russia':'Москва'}
rows=[]
for c,g in G.groupby('country'):
    g=g.dropna(subset=['lat']).copy(); big=g[g['pop']>=1e6]
    D=hav(g.lat.values,g.lon.values,big.lat.values,big.lon.values)
    # distance to nearest OTHER 1M+ city (a big city itself gets 0)
    g['dist_1M_km']=D.min(1)
    cap=g[g.name==CAP[c]].iloc[0]; g['dist_capital_km']=hav(g.lat.values,g.lon.values,np.array([cap.lat]),np.array([cap.lon]))[:,0]
    g['n_1M_cities']=len(big); rows.append(g)
G=pd.concat(rows); G.to_csv('master/geo_distance_all_countries.csv',index=False)
print(G.groupby('country').agg(n=('unit','size'),cities_1M=('n_1M_cities','first'),med_dist_1M=('dist_1M_km','median'),med_dist_cap=('dist_capital_km','median')).round(0))
M=pd.read_csv('master/growth_windows_municipal.csv',dtype={'unit':str})
S={'Japan':(2010,2020),'Korea':(2019,2025),'Italy':(2014,2025),'Russia':(2010,2021)}
L=[]
for c,(a,b) in S.items():
    d=M[(M.country==c)&(M.y0==a)&(M.y1==b)].copy()
    if c=='Japan': d['unit']=d.unit.astype(float).astype(int).astype(str)
    nat=(d.pop1.sum()/d.pop0.sum())**(1/d.years.iloc[0])-1
    d['rel']=(d.cagr-nat)*100; g=G[G.country==c][['unit','dist_1M_km','dist_capital_km','lat','lon']]
    d=d.merge(g,on='unit',how='inner'); d['win']=f'{a}–{b}'; L.append(d)
D=pd.concat(L); D=D[D['pop0']>=300]; D.to_csv('master/postpeak_growth_with_distance.csv',index=False)
print(D.groupby('country').size())
# regressions: rel growth ~ log size + log distance (+ interaction)
res=[]
for c,d in D.groupby('country'):
    d=d.assign(ls=np.log10(d.pop0),ld=np.log10(d.dist_1M_km+10))
    m=smf.ols('rel~ls+ld',d).fit(cov_type='HC1'); m2=smf.ols('rel~ls',d).fit()
    res.append(dict(country=c,n=len(d),size_coef=m.params['ls'],size_se=m.bse['ls'],dist_coef=m.params['ld'],dist_se=m.bse['ld'],r2_size_only=m2.rsquared,r2_size_dist=m.rsquared))
R=pd.DataFrame(res); R.to_csv('reports/distance_regressions.csv',index=False); print(R.round(3).to_string())
# figure: 4 panels lowess by distance band
B=[(-1,30,'< 30 km'),(30,100,'30–100 km'),(100,1e5,'> 100 km')]; shades=['#1f4e79','#5b8fc9','#a9c5e8']
fig,axs=plt.subplots(2,2,figsize=(13,9.5),sharey=True)
for ax,c in zip(axs.flat,['Japan','Korea','Italy','Russia']):
    d=D[D.country==c]
    for (lo,hi,lab),col in zip(B,shades):
        g=d[(d.dist_1M_km>lo)&(d.dist_1M_km<=hi)&(d.dist_1M_km>0)]
        if len(g)<12: continue
        l=lowess(g.rel,np.log10(g.pop0),frac=0.5 if len(g)<80 else 0.35)
        ax.plot(10**l[:,0],l[:,1],color=col,lw=2.4,label=f'{lab} from a 1M+ city (n={len(g)})')
    ax.axhline(0,color='#191919',lw=.8); ax.axvline(3e5,color='#666666',ls=':')
    ax.set_xscale('log'); ax.set_xticks([1e3,1e4,1e5,1e6]); ax.set_xticklabels(['1k','10k','100k','1M'])
    ax.set_title(f"{c} {d.win.iloc[0]}",loc='left',color=COL[c]); ax.legend(fontsize=7.5,loc='lower right'); ax.set_ylim(-3,1.5)
axs[0,0].set_ylabel('Growth minus national, %/yr (smoothed)'); axs[1,0].set_ylabel('Growth minus national, %/yr (smoothed)')
axs[1,0].set_xlabel('Population at start'); axs[1,1].set_xlabel('Population at start')
fig.suptitle('Does being near a 1M+ city help? Post-peak growth by size, split by distance (dotted line = 300k)',x=.01,ha='left',fontweight='bold')
fig.savefig('figs/24_distance_to_1M_city_4_countries.png'); plt.close()
