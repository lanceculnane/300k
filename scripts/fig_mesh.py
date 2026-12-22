import pandas as pd, numpy as np, sys; sys.path.insert(0,'scripts'); from style import *
from statsmodels.nonparametric.smoothers_lowess import lowess
C=pd.read_csv('clean/japan_mesh_clusters_thr300.csv'); Mu=pd.read_csv('master/growth_windows_municipal.csv')
fig,axs=plt.subplots(1,2,figsize=(14,5.2),sharey=True)
for ax,(a,b) in zip(axs,[(2000,2020),(2010,2020)]):
    d=C[C[f'pop{a}']>=500].copy(); d['cagr']=((d[f'pop{b}']/d[f'pop{a}'])**(1/(b-a))-1)*100
    ax.scatter(d[f'pop{a}'],d.cagr.clip(-6,4),s=5,alpha=.2,color=COL['Japan'],edgecolors='none')
    l=lowess(d.cagr,np.log10(d[f'pop{a}']),frac=.3); ax.plot(10**l[:,0],l[:,1],color=COL['Japan'],lw=2.5,label=f'1 km census-grid settlements (n={len(d):,})')
    m=Mu[(Mu.country=='Japan')&(Mu.y0==a)&(Mu.y1==b)]; l2=lowess(m.cagr*100,np.log10(m.pop0),frac=.3)
    ax.plot(10**l2[:,0],l2[:,1],color='#191919',lw=2,ls='--',label=f'Municipalities (n={len(m):,})')
    ax.axhline(0,color='#191919',lw=.8); ax.axvline(1e5,color='#666666',ls=':'); ax.set_xscale('log'); ax.set_ylim(-6,4)
    ax.set_title(f'Japan {a}–{b}',loc='left'); ax.set_xlabel(f'Population in {a}'); ax.legend(fontsize=8,loc='lower right')
    ax.set_xticks([1e3,1e4,1e5,1e6,1e7]); ax.set_xticklabels(['1k','10k','100k','1M','10M'])
axs[0].set_ylabel('%/yr')
fig.suptitle('Japan, merger-proof: settlements built from official 1 km census mesh vs municipalities',x=.01,ha='left',fontweight='bold')
fig.savefig('figs/08_japan_mesh_settlements_vs_municipal.png'); plt.close()
# cell abandonment 2010->2020 by cell pop and by distance to 1M+ settlement
M=pd.read_csv('clean/japan_census_1km_mesh_2000_2020.csv',dtype={'mesh1k':str})
big=C[C.pop2020>=1e6][['lat','lon']].values
la=np.radians(M.lat.values)[:,None]; lo=np.radians(M.lon.values)[:,None]; bl=np.radians(big[:,0])[None]; bo=np.radians(big[:,1])[None]
dist=6371*np.arccos(np.clip(np.sin(la)*np.sin(bl)+np.cos(la)*np.cos(bl)*np.cos(lo-bo),-1,1)).min(1); M['dist_1M_km']=dist
M.to_csv('clean/japan_census_1km_mesh_2000_2020.csv',index=False)
inh=M[M.pop2010>0].copy(); inh['empty2020']=inh.pop2020==0
inh['pb']=pd.cut(inh.pop2010,[0,5,10,25,50,100,250,1000,1e6],labels=['1–5','6–10','11–25','26–50','51–100','101–250','251–1000','>1000'])
inh['db']=pd.cut(inh.dist_1M_km,[-1,25,50,100,200,2000],labels=['<25 km','25–50','50–100','100–200','>200 km'])
t=inh.pivot_table(index='pb',columns='db',values='empty2020',aggfunc='mean',observed=True)*100
t.round(1).to_csv('reports/japan_cell_abandonment_2010_2020.csv')
print('cells inhabited 2010',len(inh),'empty 2020',int(inh.empty2020.sum()),round(inh.empty2020.mean()*100,1),'%'); print(t.round(1).to_string())
fig,ax=plt.subplots(figsize=(9,5))
seq=['#b6d5f8','#84b9f3','#519ced','#2370cd','#0e3d7e']
x=np.arange(len(t.index)); wdt=0.16
for i,(c,cc) in enumerate(zip(t.columns,seq)): ax.bar(x+(i-2)*wdt,t[c],wdt*0.9,color=cc,label=f'{c} from a 1M+ city')
ax.set_xticks(x); ax.set_xticklabels(t.index); ax.set_xlabel('Residents in the 1 km cell in 2010'); ax.set_ylabel('% of cells with ZERO residents by 2020')
ax.set_title('Japan: share of inhabited 1 km cells that emptied completely, 2010→2020',loc='left'); ax.legend(fontsize=8)
fig.savefig('figs/09_japan_cells_emptied_2010_2020.png'); plt.close()
