import pandas as pd, numpy as np, sys; sys.path.insert(0,'scripts'); from style import *
from statsmodels.nonparametric.smoothers_lowess import lowess
rng=np.random.default_rng(0)
G=pd.read_csv('master/growth_windows_ghsl_clusters.csv'); M=pd.read_csv('master/growth_windows_municipal.csv')
CS=['Japan','Korea','Italy','Russia']
def bucket_med(d):
    d=d.copy(); d['bucket']=pd.cut(d.pop0,EDGES,labels=LAB,right=False)
    s=d.groupby('bucket',observed=True).agg(n=('cagr','size'),med=('cagr','median'),q25=('cagr',lambda x:x.quantile(.25)),q75=('cagr',lambda x:x.quantile(.75)),
        dec=('cagr',lambda x:(x<0).mean()),pw=('pop1','sum'),p0=('pop0','sum'))
    s['pw']=(s.pw/s.p0)**(1/d.years.iloc[0])-1; return s.reset_index()
xmid={l:np.sqrt(max(a,300)*min(b,3e7)) for l,a,b in zip(LAB,EDGES[:-1],EDGES[1:])}
def lineplot(ax,D,title,minn=3,combined=True):
    meds=[]
    for c in CS:
        d=D[D.country==c]
        if not len(d): continue
        s=bucket_med(d); s=s[s.n>=minn]; x=[xmid[b] for b in s.bucket]
        ax.plot(x,s.med*100,color=COL[c],marker=MK[c],ms=6,label=c,lw=2)
        ax.annotate(c,(x[-1],s.med.iloc[-1]*100),xytext=(6,0),textcoords='offset points',color='#191919',fontsize=9,va='center')
        meds.append(s.set_index('bucket').med.rename(c))
    if combined and len(meds)>1:
        m=pd.concat(meds,axis=1); cm=m.mean(axis=1,skipna=True)[m.notna().sum(axis=1)>=2]
        ax.plot([xmid[b] for b in cm.index],cm*100,color='#191919',lw=3,ls='--',label='Average of countries')
    ax.axhline(0,color='#191919',lw=0.8); ax.axvline(1e5,color='#666666',lw=1,ls=':'); ax.text(1.05e5,ax.get_ylim()[1]*0.9 if ax.get_ylim()[1]>0 else 0.1,'100K',color='#666666',fontsize=8)
    ax.set_xscale('log'); ax.set_xlabel('Settlement population at start of period (log scale)'); ax.set_ylabel('Median growth, %/yr'); ax.set_title(title,loc='left')
    ax.set_xticks([1e3,1e4,1e5,1e6,1e7]); ax.set_xticklabels(['1k','10k','100k','1M','10M'])
    ax.legend(loc='lower right',fontsize=8)
# FIG 1 headline: GHSL 2000-2020
fig,ax=plt.subplots(figsize=(9,5.5))
lineplot(ax,G[(G.y0==2000)&(G.y1==2020)],'Growth by settlement size, 2000–2020 (fixed 1 km footprints, merger-proof)')
fig.text(0.01,-0.02,'Source: GHSL GHS-POP R2023A 1 km grid; settlements = connected cells ≥300 people/km² (ever, 1975–2020), start pop ≥500. Dashed = unweighted mean of country medians (≥2 countries).',fontsize=7,color='#666666')
fig.savefig('figs/Z_GHSL_caution_HEADLINE_ghsl_2000_2020_all_countries.png'); plt.close()
# FIG 2 era shift
fig,axs=plt.subplots(1,2,figsize=(14,5.2),sharey=True)
lineplot(axs[0],G[(G.y0==1975)&(G.y1==2000)],'1975–2000: the old regime')
lineplot(axs[1],G[(G.y0==2000)&(G.y1==2020)],'2000–2020: the new regime')
fig.savefig('figs/Z_GHSL_caution_era_shift_1975_2000_vs_2000_2020.png'); plt.close()
# FIG 3 small multiples scatter + lowess, GHSL 2000-2020
fig,axs=plt.subplots(2,2,figsize=(12,9),sharex=True,sharey=True)
TH={}
for ax,c in zip(axs.flat,CS):
    d=G[(G.country==c)&(G.y0==2000)&(G.y1==2020)]; lx=np.log10(d.pop0); y=d.cagr*100
    ax.scatter(d.pop0,y.clip(-6,6),s=6,alpha=0.25,color=COL[c],edgecolors='none')
    lw=lowess(y,lx,frac=0.3,return_sorted=True); ax.plot(10**lw[:,0],lw[:,1],color='#191919',lw=2)
    ax.axhline(0,color='#191919',lw=0.8); ax.axvline(1e5,color='#666666',ls=':')
    ax.set_xscale('log'); ax.set_title(f'{c}  (n={len(d):,})',loc='left'); ax.set_ylim(-6,6)
axs[1,0].set_xlabel('Population 2000'); axs[1,1].set_xlabel('Population 2000'); axs[0,0].set_ylabel('%/yr 2000–2020'); axs[1,0].set_ylabel('%/yr 2000–2020')
fig.savefig('figs/Z_GHSL_caution_scatter_lowess_ghsl_by_country.png'); plt.close()
# FIG 4 share declining
fig,ax=plt.subplots(figsize=(9,5))
for c in CS:
    s=bucket_med(G[(G.country==c)&(G.y0==2000)&(G.y1==2020)]); s=s[s.n>=3]; x=[xmid[b] for b in s.bucket]
    ax.plot(x,s.dec*100,color=COL[c],marker=MK[c],label=c)
ax.axhline(50,color='#666666',ls='--',lw=1); ax.axvline(1e5,color='#666666',ls=':'); ax.set_xscale('log'); ax.set_ylabel('% of settlements that shrank 2000–2020'); ax.set_xlabel('Population 2000')
ax.set_xticks([1e3,1e4,1e5,1e6,1e7]); ax.set_xticklabels(['1k','10k','100k','1M','10M']); ax.legend(); ax.set_title('Share of settlements shrinking, by size (GHSL 2000–2020)',loc='left')
fig.savefig('figs/Z_GHSL_caution_share_shrinking_by_size.png'); plt.close()
# FIG 5 municipal versions
fig,ax=plt.subplots(figsize=(9,5.5))
MM=pd.concat([M[(M.country=='Japan')&(M.y0==2010)&(M.y1==2020)],M[(M.country=='Italy')&(M.y0==2015)&(M.y1==2025)],M[(M.country=='Russia')&(M.y0==2010)&(M.y1==2021)]])
lineplot(ax,MM,'Official municipal data: Japan 2010–20, Italy 2015–25, Russia 2010–21')
fig.savefig('figs/05_municipal_official_recent_decade.png'); plt.close()
