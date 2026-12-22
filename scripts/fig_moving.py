import pandas as pd, numpy as np, sys; sys.path.insert(0,'scripts'); from style import *
from statsmodels.nonparametric.smoothers_lowess import lowess
j=pd.read_csv('clean/japan_units.csv'); w=j.pivot_table(index='code',columns='year',values='pop')
yrs=sorted(w.columns); seqc=['#b6d5f8','#84b9f3','#519ced','#2370cd','#1757ac','#0e3d7e','#191919','#191919']
fig,axs=plt.subplots(1,2,figsize=(14,5.2))
rows=[]
for i,(a,b) in enumerate(zip(yrs[:-1],yrs[1:])):
    g=(w[b]/w[a])**(1/(b-a))-1; ok=g.notna()&(g.abs()<0.04)&(w[a]>0)
    lx=np.log10(w.loc[ok,a]); y=g[ok]*100
    l=lowess(y,lx,frac=.3); axs[0].plot(10**l[:,0],l[:,1],color=plt.cm.Reds(0.3+0.7*i/7),lw=2,label=f'{a}–{b}')
    idx=np.where((l[:-1,1]<0)&(l[1:,1]>=0))[0]; z=10**l[idx[-1],0] if len(idx) else np.nan
    nat=(w.loc[ok,b].sum()/w.loc[ok,a].sum())**(1/(b-a))-1
    rows.append(dict(period=f'{a}–{b}',mid=(a+b)/2,zero_size=z,national=nat*100,share_neg=(y<0).mean()*100))
axs[0].axhline(0,color='#191919',lw=.8); axs[0].set_xscale('log'); axs[0].set_xlabel('Municipality population at start of 5-yr period'); axs[0].set_ylabel('Smoothed growth, %/yr')
axs[0].legend(fontsize=8,ncol=2); axs[0].set_title('Japan: every 5-year census interval, 1980–2020',loc='left')
axs[0].set_xticks([1e3,1e4,1e5,1e6]); axs[0].set_xticklabels(['1k','10k','100k','1M'])
R=pd.DataFrame(rows); R.to_csv('master/japan_moving_threshold.csv',index=False)
axs[1].plot(R.mid,R.zero_size,color=COL['Japan'],marker='o',ms=8)
for _,r in R.iterrows(): axs[1].annotate(f"{r.zero_size/1e3:,.0f}k" if pd.notna(r.zero_size) else '',(r.mid,r.zero_size),xytext=(0,8),textcoords='offset points',ha='center',fontsize=8)
axs[1].set_yscale('log'); axs[1].axhline(1e5,color='#666666',ls=':'); axs[1].set_ylabel('Break-even municipality size (growth = 0)'); axs[1].set_xlabel('Middle of 5-year census interval')
axs[1].set_title('The break-even size keeps rising',loc='left'); axs[1].set_yticks([1e4,3e4,1e5,3e5,1e6]); axs[1].set_yticklabels(['10k','30k','100k','300k','1M'])
fig.savefig('figs/12_japan_moving_threshold_1980_2020.png'); plt.close(); print(R.round(2).to_string())
