import pandas as pd, numpy as np, sys; sys.path.insert(0,'scripts'); from style import *
from statsmodels.nonparametric.smoothers_lowess import lowess
M=pd.read_csv('master/growth_windows_municipal.csv')
sets={'Japan':(2010,2020),'Korea':(2015,2025),'Italy':(2015,2025),'Russia':(2010,2021)}
sets20={'Japan':(2000,2020),'Korea':(2008,2025),'Italy':(2005,2025),'Russia':(2002,2021)}
def prep(sets):
    L=[]
    for c,(a,b) in sets.items():
        d=M[(M.country==c)&(M.y0==a)&(M.y1==b)].copy()
        nat=(d.pop1.sum()/d.pop0.sum())**(1/(b-a))-1
        d['rel']=(d.cagr-nat)*100; d['abs']=d.cagr*100; d['win']=f'{a}–{b}'; L.append(d)
    return pd.concat(L)
for tag,S in [('decade',sets),('20yr',sets20)]:
    D=prep(S)
    fig,axs=plt.subplots(1,2,figsize=(14,5.3))
    for k,ax,yl in [('abs',axs[0],'Smoothed growth, %/yr'),('rel',axs[1],'Growth relative to national average, %/yr')]:
        for c in sets:
            d=D[D.country==c]; l=lowess(d[k],np.log10(d.pop0),frac=0.35)
            ax.plot(10**l[:,0],l[:,1],color=COL[c],lw=2.2); ax.annotate(f"{c} {d.win.iloc[0]}",(10**l[-1,0],l[-1,1]),xytext=(5,0),textcoords='offset points',fontsize=8,va='center')
        if k=='rel':
            l=lowess(D[k],np.log10(D.pop0),frac=0.35,weights=None) if False else None
            # equal-weight pooled: resample each country to same n
            n=min(D.groupby('country').size()); P=D.groupby('country',group_keys=False).apply(lambda g:g.sample(n,random_state=0))
            l=lowess(P[k],np.log10(P.pop0),frac=0.35); ax.plot(10**l[:,0],l[:,1],color='#191919',lw=3,ls='--'); ax.annotate('Pooled (equal weight)',(10**l[-1,0],l[-1,1]),xytext=(5,-10),textcoords='offset points',fontsize=8)
        ax.axhline(0,color='#191919',lw=.8); ax.axvline(1e5,color='#666666',ls=':'); ax.set_xscale('log'); ax.set_ylabel(yl); ax.set_xlabel('Municipality population at start (log)')
        ax.set_xticks([1e2,1e3,1e4,1e5,1e6,1e7]); ax.set_xticklabels(['100','1k','10k','100k','1M','10M']); ax.set_xlim(80,3e7)
    axs[0].set_title('Absolute growth',loc='left'); axs[1].set_title('Relative to own country (removes national trend)',loc='left')
    fig.suptitle(f'Official municipal data, {"latest decade" if tag=="decade" else "~20 years"}: Japan, Korea, Italy, Russia',x=0.01,ha='left',fontweight='bold')
    fig.savefig(f'figs/0{6 if tag=="decade" else 7}_combined_municipal_lowess_{tag}.png'); plt.close()
print('ok')
