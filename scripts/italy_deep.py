import pandas as pd, numpy as np, sys; sys.path.insert(0,'scripts'); from style import *
import statsmodels.formula.api as smf
from statsmodels.nonparametric.smoothers_lowess import lowess
it=pd.read_csv('clean/italy_comuni_2002_2025.csv',dtype={'code':str}); geo=pd.read_csv('clean/italy_comuni_geo.csv',dtype={'code':str})
w=it.pivot_table(index='code',columns='year',values='pop',aggfunc='sum')
a=it[it.year==2005].set_index('code')
d=pd.DataFrame({'pop0':w[2005],'pop1':w[2025],'p65s':a.p65/a['pop'],'ext':a.f20_39/a.p65}).dropna()
d=d.join(geo.set_index('code'),how='inner'); d['cagr']=((d.pop1/d.pop0)**(1/20)-1)*100
d['macro']=pd.cut(d.COD_REG,[0,8,12,20],labels=['North','Centre','South+Islands'])
d['lsize']=np.log10(d.pop0); d['ldist']=np.log10(d.dist_250k_km+5)
d.to_csv('master/italy_comuni_2005_2025_features.csv')
m1=smf.ols('cagr~lsize',d).fit(); m2=smf.ols('cagr~lsize+ldist+p65s+C(macro)',d).fit()
open('reports/italy_regressions.txt','w').write(m1.summary().as_text()+'\n\n'+m2.summary().as_text())
print('R2 size only',round(m1.rsquared,3),' full',round(m2.rsquared,3)); print(m2.params.round(3).to_dict())
# fig: lowess by distance tercile
fig,axs=plt.subplots(1,2,figsize=(14,5),sharey=True)
d['dband']=pd.cut(d.dist_250k_km,[-1,30,80,1e4],labels=['<30 km from a 250k+ city','30–80 km','>80 km (remote)'])
cols=['#257de0','#f47230','#00b894']
for (lab,g),cc in zip(d.groupby('dband',observed=True),cols):
    l=lowess(g.cagr,g.lsize,frac=0.4); axs[0].plot(10**l[:,0],l[:,1],color=cc,label=f'{lab} (n={len(g):,})')
axs[0].axhline(0,color='#191919',lw=.8); axs[0].axvline(1e5,color='#666666',ls=':'); axs[0].set_xscale('log'); axs[0].legend(fontsize=8,loc='lower right')
axs[0].set_title('Italy 2005–2025: size effect by remoteness',loc='left'); axs[0].set_xlabel('Comune population 2005'); axs[0].set_ylabel('Smoothed growth, %/yr')
for (lab,g),cc in zip(d.groupby('macro',observed=True),cols):
    l=lowess(g.cagr,g.lsize,frac=0.4); axs[1].plot(10**l[:,0],l[:,1],color=cc,label=f'{lab} (n={len(g):,})')
axs[1].axhline(0,color='#191919',lw=.8); axs[1].axvline(1e5,color='#666666',ls=':'); axs[1].set_xscale('log'); axs[1].legend(fontsize=8,loc='lower right')
axs[1].set_title('Italy 2005–2025: size effect by macro-region',loc='left'); axs[1].set_xlabel('Comune population 2005')
fig.savefig('figs/10_italy_size_by_remoteness_and_region.png'); plt.close()
# fig: age structure vs size
fig,ax=plt.subplots(figsize=(8,5))
ax.scatter(d.pop0,d.p65s*100,s=4,alpha=.2,color='#00b894',edgecolors='none'); l=lowess(d.p65s*100,d.lsize,frac=.3); ax.plot(10**l[:,0],l[:,1],color='#191919')
ax.set_xscale('log'); ax.set_xlabel('Comune population 2005'); ax.set_ylabel('% aged 65+ (2005)'); ax.set_title('Italy: smaller comuni are older (the engine of decline)',loc='left')
fig.savefig('figs/11_italy_age65_share_vs_size.png'); plt.close()
