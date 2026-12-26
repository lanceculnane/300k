import pandas as pd, numpy as np, sys; sys.path.insert(0,'scripts'); from style import *
from statsmodels.nonparametric.smoothers_lowess import lowess
C=pd.read_csv('clean/japan_mesh_clusters_thr300.csv'); C=C[C.pop2010>=500].copy()
C['cagr']=((C.pop2020/C.pop2010)**(1/10)-1)*100
big=C[C.pop2020>=1e6][['lat','lon']].values
la=np.radians(C.lat.values)[:,None]; lo=np.radians(C.lon.values)[:,None]
d=6371*np.arccos(np.clip(np.sin(la)*np.sin(np.radians(big[:,0]))[None]+np.cos(la)*np.cos(np.radians(big[:,0]))[None]*np.cos(lo-np.radians(big[:,1])[None]),-1,1)).min(1)
C['dist']=d; C['band']=pd.cut(C.dist,[-1,30,80,1e4],labels=['<30 km from a 1M+ city','30–80 km','>80 km'])
fig,ax=plt.subplots(figsize=(9,5.5)); cols=['#3b1f6b','#7d62b8','#c4b5e6']
for (b,g),c in zip(C.groupby('band',observed=True),cols):
    l=lowess(g.cagr,np.log10(g.pop2010),frac=.4); ax.plot(10**l[:,0],l[:,1],color=c,lw=2.5,label=f'{b} (n={len(g):,})')
ax.axhline(0,color='#191919',lw=.8); ax.axvline(1e5,color='#666666',ls=':'); ax.set_xscale('log'); ax.legend(fontsize=8,loc='lower right')
ax.set_xlabel('Settlement population 2010 (1 km census grid)'); ax.set_ylabel('Smoothed growth 2010–2020, %/yr'); ax.set_title('Japan: size effect by distance to a 1M+ city (merger-proof settlements)',loc='left')
ax.set_xticks([1e3,1e4,1e5,1e6]); ax.set_xticklabels(['1k','10k','100k','1M'])
fig.savefig('figs/22_japan_size_by_distance_mesh.png'); plt.close()
# boxplots per country by bucket (latest decade)
M=pd.read_csv('master/growth_windows_municipal.csv')
S={'Japan':(2010,2020),'Korea':(2015,2025),'Italy':(2015,2025),'Russia':(2010,2021)}
ED=[0,1e3,3e3,1e4,3e4,1e5,3e5,1e6,1e9]; LB=['<1k','1–3k','3–10k','10–30k','30–100k','100–300k','300k–1M','>1M']
fig,axs=plt.subplots(2,2,figsize=(14,9),sharey=True)
for ax,(c,(a,b)) in zip(axs.flat,S.items()):
    d=M[(M.country==c)&(M.y0==a)&(M.y1==b)].copy(); d['b']=pd.cut(d.pop0,ED,labels=LB,right=False)
    data=[d[d.b==k].cagr*100 for k in LB]; pos=[i for i,x in enumerate(data) if len(x)>=3]
    bp=ax.boxplot([data[i] for i in pos],positions=pos,widths=0.6,patch_artist=True,showfliers=False,medianprops=dict(color='#191919'))
    for p in bp['boxes']: p.set_facecolor(COL[c]); p.set_alpha(0.6)
    for i in pos: ax.text(i,-4.6,f'n={len(data[i])}',ha='center',fontsize=7,color='#666666')
    for i,x in enumerate(data):   # classes with only 1-2 places (e.g. Rome and Milan): show each place, never drop them
        if 0<len(x)<3:
            ax.scatter([i]*len(x),x,color=COL[c],edgecolors='#191919',linewidths=.6,s=36,zorder=4)
            ax.plot([i-0.25,i+0.25],[x.median()]*2,color='#191919',lw=1.2,zorder=4)
            ax.text(i,-4.6,f'n={len(x)}',ha='center',fontsize=7,color='#666666')
    ax.axhline(0,color='#191919',lw=.8); ax.set_xticks(range(len(LB))); ax.set_xticklabels(LB,rotation=30); ax.set_title(f'{c} {a}–{b}',loc='left'); ax.set_ylim(-5,3)
axs[0,0].set_ylabel('%/yr'); axs[1,0].set_ylabel('%/yr')
fig.suptitle('Spread of growth rates within each size class (box = middle 50%, whiskers = 1.5×IQR)',x=.01,ha='left',fontweight='bold')
fig.savefig('figs/23_boxplots_by_size_country.png'); plt.close(); print('ok')
