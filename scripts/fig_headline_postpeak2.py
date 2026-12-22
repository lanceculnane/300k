import pandas as pd, numpy as np, sys; sys.path.insert(0,'scripts'); from style import *
M=pd.read_csv('master/growth_windows_municipal.csv')
C=pd.read_csv('clean/japan_mesh_clusters_thr300.csv')
W={'~5 years (post-peak)':{'Japan':(2015,2020),'Korea':(2020,2025),'Italy':(2020,2025),'Russia':(2021,2025)},
   '~10 years (post-peak)':{'Japan':(2010,2020),'Korea':(2019,2025),'Italy':(2015,2025),'Russia':(2010,2021)},
   'Longest post-peak window':{'Japan':(2010,2020),'Korea':(2019,2025),'Italy':(2014,2025),'Russia':(2002,2021)}}
ED=[0,1e3,3e3,1e4,3e4,1e5,3e5,1e6,1e9]; LB=['<1k','1–3k','3–10k','10–30k','30–100k','100–300k','300k–1M','>1M']
def bs(d,rel=False):
    d=d.copy(); d['b']=pd.cut(d.pop0,ED,labels=LB,right=False)
    nat=(d.pop1.sum()/d.pop0.sum())**(1/d.years.iloc[0])-1
    s=d.groupby('b',observed=True).agg(n=('cagr','size'),med=('cagr','median'),dec=('cagr',lambda x:(x<0).mean()))
    if rel: s['med']=s.med-nat
    return s
fig,axs=plt.subplots(2,3,figsize=(16,9),sharex=True)
rows=[]
for j,(wn,S) in enumerate(W.items()):
    for i,rel in enumerate([False,True]):
        ax=axs[i,j]; rels=[]
        for c,(a,b) in S.items():
            pass
            s=bs(M[(M.country==c)&(M.y0==a)&(M.y1==b)],rel); x=[LB.index(k) for k in s.index]
            ax.plot(x,s.med*100,color=COL[c],marker=MK[c],ms=6,label=f'{c} {a}–{b}')
            sm=s[s.n<3]
            for k,r in sm.iterrows(): ax.annotate(f'n={int(r.n)}',(LB.index(k),r.med*100),xytext=(4,4),textcoords='offset points',fontsize=6.5,color='#666666')
            rels.append(s.med.rename(c))
            for k,r in s.iterrows(): rows.append(dict(window=wn,country=c,period=f'{a}-{b}',bucket=k,n=r.n,median_pct=r.med*100,relative=rel,share_shrinking=r.dec*100))
        if rel and len(rels)>1:
            m=pd.concat(rels,axis=1); m.index=m.index.astype(str); m=m.reindex([b for b in LB if b in m.index]).mean(axis=1); ax.plot([LB.index(k) for k in m.index],m*100,color='#191919',lw=3,ls='--',label='Average of countries')
        ax.axhline(0,color='#191919',lw=.8); ax.axvspan(LB.index('100–300k')-0.5,LB.index('100–300k')+0.5,color='#efefef',zorder=0)
        ax.set_xticks(range(len(LB))); ax.set_xticklabels(LB,rotation=40,ha='right')
        ax.set_title(f'{wn} — {"relative to own national average" if rel else "absolute"}',loc='left',fontsize=10)
        if j==0: ax.set_ylabel('Median growth, %/yr' if not rel else 'Median growth minus national, %/yr')
        ax.legend(fontsize=7,loc='lower right')
fig.text(0.01,0.005,'Small grey n= labels mark buckets with only 1–2 municipalities (e.g. Italy >1M = Rome + Milan).',fontsize=8,color='#666666')
fig.suptitle('POST-PEAK ONLY: growth by starting municipality size, windows after each country\'s population peak (Japan 2010, Korea 2019, Italy 2014, Russia 1993)',x=.01,ha='left',fontweight='bold')
fig.savefig('figs/00c_HEADLINE_POSTPEAK_flagcolors_nomin.png'); plt.close()
pd.DataFrame(rows).to_csv('master/headline_bucket_table_postpeak_nomin.csv',index=False)
t=pd.DataFrame(rows); print(t[(t.window=='~10 years (post-peak)')&(~t.relative)].pivot(index='bucket',columns='country',values='median_pct').reindex(LB).round(2).to_string())
print(t[(t.window=='~10 years (post-peak)')&(~t.relative)].pivot(index='bucket',columns='country',values='share_shrinking').reindex(LB).round(0).to_string())
