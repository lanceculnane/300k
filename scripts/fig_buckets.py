import pandas as pd, numpy as np, sys; sys.path.insert(0,'scripts'); from style import *
W=pd.read_csv('master/growth_windows_municipal.csv')
W['bucket']=pd.cut(W.pop0,EDGES,labels=LAB,right=False)
def summ(d):
    return pd.Series(dict(n=len(d),median=d.cagr.median()*100,mean=d.cagr.mean()*100,
        q25=d.cagr.quantile(.25)*100,q75=d.cagr.quantile(.75)*100,pw=(d.pop1.sum()/d.pop0.sum())**(1/d.years.iloc[0])*100-100,
        share_declining=(d.cagr<0).mean()*100))
S=W.groupby(['country','y0','y1','bucket'],observed=True).apply(summ,include_groups=False).reset_index()
S.to_csv('master/bucket_summary_municipal.csv',index=False)
# headline: most recent ~10-20y window per country
main={'Japan':(2000,2020),'Italy':(2005,2025),'Russia':(2002,2021)}
fig,axes=plt.subplots(1,3,figsize=(15,4.6),sharey=True)
for ax,(c,(a,b)) in zip(axes,main.items()):
    s=S[(S.country==c)&(S.y0==a)&(S.y1==b)&(S.n>=5)]
    x=np.arange(len(s))
    ax.bar(x,s['median'],color=COL[c],width=0.7)
    ax.errorbar(x,s['median'],yerr=[s['median']-s.q25,s.q75-s['median']],fmt='none',ecolor='#666666',lw=1,capsize=2)
    ax.axhline(0,color='#191919',lw=0.8)
    ax.set_xticks(x); ax.set_xticklabels(s.bucket,rotation=55,ha='right')
    ax.set_title(f'{c}  {a}–{b}'); 
    for xi,(n) in zip(x,s.n): ax.text(xi,ax.get_ylim()[0] if False else -0.05, '', fontsize=6)
    ax.text(0.02,0.96,f"n={int(s.n.sum()):,} municipalities",transform=ax.transAxes,fontsize=8,color='#666666',va='top')
axes[0].set_ylabel('Median annual growth, %/yr\n(bar = median, whisker = IQR)')
fig.suptitle('Annual population growth by starting municipality size',x=0.01,ha='left',fontweight='bold')
fig.savefig('figs/01_headline_buckets_by_country.png'); print(S[S.country=='Japan'].tail(12).round(2).to_string())
