import pandas as pd, numpy as np, sys; sys.path.insert(0,'scripts'); from style import *
M=pd.read_csv('master/growth_windows_municipal.csv')
S={'Japan':(2010,2020),'Korea':(2019,2025),'Italy':(2014,2025),'Russia':(2010,2021)}
ED=[0,1e3,3e3,1e4,3e4,1e5,2e5,3e5,5e5,1e6,1e9]; LB=['<1k','1–3k','3–10k','10–30k','30–100k','100–200k','200–300k','300–500k','500k–1M','>1M']
L=[]
for c,(a,b) in S.items():
    d=M[(M.country==c)&(M.y0==a)&(M.y1==b)].copy(); nat=(d.pop1.sum()/d.pop0.sum())**(1/d.years.iloc[0])-1
    d['abs']=d.cagr*100; d['rel']=(d.cagr-nat)*100; d['w']=1/len(d); L.append(d)
D=pd.concat(L); D['b']=pd.cut(D.pop0,ED,labels=LB,right=False)
def wmed(x,w):
    o=np.argsort(x); x=np.asarray(x)[o]; w=np.asarray(w)[o]; c=np.cumsum(w)/w.sum(); return x[np.searchsorted(c,0.5)]
rows=[]
for k,g in D.groupby('b',observed=True):
    cm=g.groupby('country').agg(rel=('rel','median'),ab=('abs','median'),sh=('abs',lambda z:(z<0).mean()*100))
    rows.append(dict(bucket=k,n=len(g),countries=g.country.nunique(),rel=cm.rel.mean(),abs=cm.ab.mean(),shrink=cm.sh.mean(),
        pooled_rel=g.rel.median(),pooled_shrink=(g['abs']<0).mean()*100))
R=pd.DataFrame(rows).set_index('bucket').reindex(LB); R.to_csv('master/combined_postpeak_buckets.csv'); print(R.round(2).to_string())
fig,axs=plt.subplots(1,2,figsize=(15,5.8))
x=np.arange(len(LB))
for ax,k,yl in [(axs[0],'rel','Median growth minus own national average, %/yr'),(axs[1],'shrink','% of municipalities that shrank')]:
    if k=='rel':
        for c in S:
            dd=D[D.country==c]; m=dd.groupby('b',observed=True).rel.median().reindex(LB)
            ax.scatter(x,m,color=COL[c],marker=MK[c],s=28,alpha=0.55,label=c,zorder=3)
        cols=['#c81e1e' if v<0 else '#2a64c9' for v in R.rel]
        ax.bar(x,R.rel,color=['#cfcfcf' if v<0 else '#8fb3ec' for v in R.rel],width=0.7,label='Average of the country medians',zorder=2)
        ax.axhline(0,color='#191919',lw=.9)
    else:
        ax.bar(x,R.shrink,color='#cfcfcf',width=0.7,zorder=2); ax.axhline(50,color='#191919',lw=.9,ls='--'); ax.set_ylim(0,100)
        for xi,v in zip(x,R.shrink): ax.text(xi,v+1.5,f'{v:.0f}%',ha='center',fontsize=8)
    for xi,(n,cn) in enumerate(zip(R.n,R.countries)): ax.text(xi,ax.get_ylim()[0]+0.02*(ax.get_ylim()[1]-ax.get_ylim()[0]),f'n={int(n)}' + ('' if cn==4 else f'\n{int(cn)} ctry'),ha='center',fontsize=6.5,color='#666666',va='bottom')
    ax.axvspan(LB.index('300–500k')-0.5,len(LB)-0.5,color='#eef4fd',zorder=0)
    ax.set_xticks(x); ax.set_xticklabels(LB,rotation=35,ha='right'); ax.set_ylabel(yl)
axs[0].set_title('Growth vs own country (bar = average of 4 countries)',loc='left'); axs[0].legend(fontsize=8,loc='upper left')
axs[1].set_title('Share shrinking (average of the 4 countries)',loc='left')
fig.suptitle('ALL FOUR COUNTRIES COMBINED, post-peak (~10 yr): Japan 2010–20, Korea 2019–25, Italy 2014–25, Russia 2010–21. Shaded = 300k+',x=.01,ha='left',fontweight='bold')
fig.savefig('figs/00d_COMBINED_all_countries_postpeak.png'); plt.close()
