import pandas as pd, numpy as np, sys; sys.path.insert(0,'scripts'); from style import *
from statsmodels.nonparametric.smoothers_lowess import lowess
k=pd.read_csv('clean/korea_mois_sigungu_2008_2025.csv',dtype={'code':str}); w=k.pivot_table(index='code',columns='year',values='pop')
rows=[]; fig,axs=plt.subplots(1,2,figsize=(14,5))
for i,a in enumerate(range(2008,2021)):
    b=a+5; ok=w[a].notna()&w[b].notna()
    for t in range(a,b): ok&=~(((w[t+1]/w[t]-1).abs()>0.15)&(w.index!='3600000000')).fillna(False)
    g=((w.loc[ok,b]/w.loc[ok,a])**(1/5)-1)*100; lx=np.log10(w.loc[ok,a]); l=lowess(g,lx,frac=.3)
    if a in (2008,2012,2016,2020): axs[0].plot(10**l[:,0],l[:,1],color=plt.cm.YlOrBr(0.35+0.6*(a-2008)/12),lw=2,label=f'{a}–{b}')
    idx=np.where((l[:-1,1]<0)&(l[1:,1]>=0))[0]; nat=(w.loc[ok,b].sum()/w.loc[ok,a].sum())**(1/5)-1
    rows.append(dict(period=f'{a}–{b}',mid=a+2.5,zero=10**l[idx[0],0] if len(idx) else np.nan,national=nat*100,share_neg=(g<0).mean()*100))
R=pd.DataFrame(rows); R.to_csv('master/korea_moving_threshold.csv',index=False); print(R.round(1).to_string())
axs[0].axhline(0,color='#191919',lw=.8); axs[0].set_xscale('log'); axs[0].legend(fontsize=8); axs[0].set_title('Korea si/gun/gu, rolling 5-year windows',loc='left'); axs[0].set_xlabel('Population at start'); axs[0].set_ylabel('Smoothed growth, %/yr')
axs[1].plot(R.mid,R.share_neg,color='#f2a600',marker='D'); axs[1].set_ylabel('% of si/gun/gu shrinking'); axs[1].set_xlabel('Middle of window')
ax2=axs[1].twinx(); ax2.plot(R.mid,R.national,color='#666666',ls='--'); ax2.set_ylabel('National growth, %/yr (dashed)',color='#666666'); ax2.grid(False)
axs[1].set_title('Korea: share of municipalities shrinking keeps rising',loc='left')
fig.savefig('figs/19_korea_rolling_windows.png'); plt.close()
