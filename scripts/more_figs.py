import pandas as pd, numpy as np, sys; sys.path.insert(0,'scripts'); from style import *
from statsmodels.nonparametric.smoothers_lowess import lowess
M=pd.read_csv('master/growth_windows_municipal.csv')
# 14 half-life by bucket (latest decade)
ED=[0,1e3,3e3,1e4,3e4,1e5,3e5,1e6,1e9]; LB=['<1k','1–3k','3–10k','10–30k','30–100k','100–300k','300k–1M','>1M']
S={'Japan':(2010,2020),'Korea':(2015,2025),'Italy':(2015,2025),'Russia':(2010,2021)}
fig,ax=plt.subplots(figsize=(10,5.5)); x=np.arange(len(LB)); wd=0.2; rows=[]
for i,(c,(a,b)) in enumerate(S.items()):
    d=M[(M.country==c)&(M.y0==a)&(M.y1==b)].copy(); d['b']=pd.cut(d.pop0,ED,labels=LB,right=False)
    med=d.groupby('b',observed=True).cagr.median().reindex(LB)
    hl=np.where(med<0,np.log(2)/-np.log1p(med),np.nan)
    ax.bar(x+(i-1.5)*wd,hl,wd*0.92,color=COL[c],label=c)
    for xi,h in zip(x+(i-1.5)*wd,hl):
        if np.isfinite(h) and h<390: ax.text(xi,h+3,f'{h:.0f}',ha='center',fontsize=7,color='#191919')
    for k,h,m in zip(LB,hl,med): rows.append(dict(country=c,bucket=k,median_cagr_pct=m*100,half_life_years=h))
ax.set_xticks(x); ax.set_xticklabels(LB); ax.set_ylabel('Years to halve at current median rate'); ax.set_ylim(0,400)
ax.set_title('Implied half-life by municipality size (latest decade; blank = median not shrinking)',loc='left'); ax.legend()
fig.savefig('figs/14_half_life_by_size.png'); plt.close(); pd.DataFrame(rows).to_csv('master/half_life_by_bucket.csv',index=False)
print(pd.DataFrame(rows).pivot(index='bucket',columns='country',values='half_life_years').reindex(LB).round(0).to_string())
# 15 Russia moving threshold across Soviet/post-Soviet censuses
r=pd.read_csv('clean/russia_wikidata_pop_union.csv'); r=r[r.t.astype(str).str.match(r'^\d{4}')]; r['year']=r.t.str[:4].astype(int)
big=pd.read_csv('clean/russia_100k_cities_census_1897_2025.csv'); runame=r.groupby('item').ru.first().fillna('').str.replace(r'^(городское поселение|город|городской округ)\s+','',regex=True)
r=r[~r.item.isin(set(runame[runame.isin(set(big.name_ru))].index))].groupby(['item','year']).pop.max().unstack()
b=big.set_index('name_ru'); b.columns=b.columns.astype(int); R=pd.concat([r,b])
fig,axs=plt.subplots(1,2,figsize=(14,5.2)); out=[]
pairs=[(1959,1970),(1970,1979),(1979,1989),(1989,2002),(2002,2010),(2010,2021)]
for i,(a,bb) in enumerate(pairs):
    ok=R[a].notna()&R[bb].notna()&(R[a]>0); g=((R.loc[ok,bb]/R.loc[ok,a])**(1/(bb-a))-1)*100; g=g[g.abs()<8]
    lx=np.log10(R.loc[g.index,a]); l=lowess(g,lx,frac=.35)
    axs[0].plot(10**l[:,0],l[:,1],color=plt.cm.Blues(0.35+0.65*i/5),lw=2,label=f'{a}–{bb} (n={len(g)})')
    idx=np.where((l[:-1,1]<0)&(l[1:,1]>=0))[0]; out.append(dict(period=f'{a}–{bb}',mid=(a+bb)/2,zero=10**l[idx[-1],0] if len(idx) else (np.nan if (l[:,1]<0).all() else 0),all_neg=(l[:,1]<0).all(),all_pos=(l[:,1]>0).all()))
axs[0].axhline(0,color='#191919',lw=.8); axs[0].set_xscale('log'); axs[0].legend(fontsize=8); axs[0].set_xlabel('Town/city population at start'); axs[0].set_ylabel('Smoothed growth, %/yr')
axs[0].set_title('Russia: towns & cities, census to census 1959–2021',loc='left'); axs[0].set_xticks([1e3,1e4,1e5,1e6,1e7]); axs[0].set_xticklabels(['1k','10k','100k','1M','10M'])
O=pd.DataFrame(out); O.to_csv('master/russia_moving_threshold.csv',index=False); print(O)
o=O[O.zero>0]; axs[1].plot(o.mid,o.zero,color=COL['Russia'],marker='^',ms=9)
for _,q in O.iterrows():
    lab='all sizes grow' if q.all_pos else (f"{q.zero/1e3:,.0f}k" if q.zero>0 else 'all shrink')
    axs[1].annotate(lab,(q.mid,q.zero if q.zero>0 else 2e3),xytext=(0,8),textcoords='offset points',ha='center',fontsize=8)
axs[1].set_yscale('log'); axs[1].set_ylim(1e3,3e6); axs[1].axhline(1e5,color='#666666',ls=':'); axs[1].set_title('Russia: break-even size by census interval',loc='left'); axs[1].set_xlabel('Middle of interval')
fig.savefig('figs/15_russia_moving_threshold_1959_2021.png'); plt.close()
