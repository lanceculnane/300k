import pandas as pd, numpy as np, sys; sys.path.insert(0,'scripts'); from style import *
from statsmodels.nonparametric.smoothers_lowess import lowess
# 17 age structure vs size, Japan 2020 & Italy 2025
j=pd.read_csv('clean/japan_units.csv'); j=j[j.year==2020]; it=pd.read_csv('clean/italy_comuni_2002_2025.csv',dtype={'code':str}); it=it[it.year==2025]
fig,axs=plt.subplots(1,2,figsize=(14,5))
for c,d,col in [('Japan 2020',j,COL['Japan']),('Italy 2025',it,'#00b894')]:
    d=d[d['pop']>0]; s65=d.p65/d['pop']*100; s14=d.p0_14/d['pop']*100; lx=np.log10(d['pop'])
    for ax,y,lab in [(axs[0],s65,'% aged 65+'),(axs[1],s14,'% aged 0–14')]:
        ax.scatter(d['pop'],y,s=3,alpha=.15,color=col,edgecolors='none'); l=lowess(y,lx,frac=.3); ax.plot(10**l[:,0],l[:,1],color=col,lw=2.5,label=c); ax.set_ylabel(lab)
for ax,t in zip(axs,['Older populations in smaller places','Fewer children in smaller places']):
    ax.set_xscale('log'); ax.set_title(t,loc='left'); ax.set_xlabel('Municipality population'); ax.legend(); ax.axvline(1e5,color='#666666',ls=':')
fig.savefig('figs/17_age_structure_vs_size_japan_italy.png'); plt.close()
# 18 Italy Masuda-style index (women 20-39 / 65+) vs size
d=it[it['pop']>0].copy(); d['idx']=d.f20_39/d.p65; lx=np.log10(d['pop'])
fig,ax=plt.subplots(figsize=(9,5)); ax.scatter(d['pop'],d.idx.clip(0,1.5),s=3,alpha=.2,color='#00b894',edgecolors='none'); l=lowess(d.idx,lx,frac=.3); ax.plot(10**l[:,0],l[:,1],color='#191919',lw=2.5)
ax.axhline(0.5,color='#666666',ls='--'); ax.text(60,0.52,'0.5 = Korea/Masuda "extinction risk" line',fontsize=8,color='#666666')
ax.set_xscale('log'); ax.set_xlabel('Comune population 2025'); ax.set_ylabel('Women 20–39 ÷ people 65+'); ax.set_title('Italy 2025: the Lee/Masuda local-extinction index by comune size',loc='left')
fig.savefig('figs/18_italy_extinction_index_vs_size.png'); plt.close()
print('Italy comuni below 0.5:',round((d.idx<0.5).mean()*100,1),'%; by size:'); d['b']=pd.cut(d['pop'],[0,1e3,5e3,2e4,1e5,1e7]); print(d.groupby('b',observed=True).idx.apply(lambda x:(x<0.5).mean()*100).round(1).to_dict())
# exceptions: small places that grew
M=pd.read_csv('master/growth_windows_municipal.csv'); ju=pd.read_csv('clean/japan_units.csv')[['code','name']].drop_duplicates('code')
ex=[]
for c,(a,b) in {'Japan':(2010,2020),'Italy':(2015,2025)}.items():
    d=M[(M.country==c)&(M.y0==a)&(M.y1==b)&(M.pop0<1e4)].sort_values('cagr',ascending=False).head(25).copy(); d['period']=f'{a}-{b}'; ex.append(d)
E2=pd.concat(ex)
itn=pd.read_csv('clean/italy_comuni_2002_2025.csv',dtype={'code':str}).drop_duplicates('code').set_index('code').name
E2['name']=[ (ju.set_index('code').name.get(int(u),'') if c=='Japan' else itn.get(str(u).zfill(6),'')) for u,c in zip(E2.unit,E2.country)]
E2['cagr_pct']=E2.cagr*100; E2[['country','period','unit','name','pop0','pop1','cagr_pct']].round(2).to_csv('reports/small_towns_that_grew.csv',index=False)
print(E2[['country','name','pop0','pop1','cagr_pct']].head(8).round(1).to_string())
print('share of <10k that grew: Japan',round((M[(M.country=='Japan')&(M.y0==2010)&(M.y1==2020)&(M.pop0<1e4)].cagr>0).mean()*100,1),'Italy',round((M[(M.country=='Italy')&(M.y0==2015)&(M.y1==2025)&(M.pop0<1e4)].cagr>0).mean()*100,1))
