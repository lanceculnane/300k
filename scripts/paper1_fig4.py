import pandas as pd, numpy as np, sys; sys.path.insert(0,'scripts'); from style import *
from scipy.stats import spearmanr
from matplotlib.lines import Line2D
TOP,BOT=6e6,180
J=pd.read_csv('master/japan_moving_threshold.csv').rename(columns={'zero_size':'zero'})[['period','mid','zero','national']]; J['state']='x'
K=pd.read_csv('master/korea_moving_threshold.csv')[['period','mid','zero','national']]; K['state']=np.where(K.zero.isna(),'nocross','x')
I=pd.read_csv('master/italy_moving_threshold.csv'); I=I[I.kind=='abs'][['period','mid','zero','national']].copy()
I['state']=np.where(I.zero.isna()&(I.mid>2015),'allneg',np.where(I.zero.isna(),'nocross','x'))
R=pd.read_csv('master/russia_moving_threshold.csv')
# Russia national growth from censuses (millions): 1959 117.5, 1970 130.1, 1979 137.4, 1989 147.0, 2002 145.2, 2010 142.9, 2021 147.2
P={1959:117.534,1970:130.079,1979:137.410,1989:147.022,2002:145.167,2010:142.857,2021:147.182-1.934-0.547}  # 2021 excl. Crimea & Sevastopol, to match 2010 territory
def nat(p):
    a,b=[int(x) for x in p.split('–')]; return ((P[b]/P[a])**(1/(b-a))-1)*100
R['national']=R.period.map(nat); R['state']=np.where(R.all_neg,'allneg',np.where(R.all_pos,'allpos','x'))
R=R[['period','mid','zero','national','state']]
D=pd.concat([J.assign(country='Japan'),K.assign(country='Korea'),I.assign(country='Italy'),R.assign(country='Russia')])
D['y']=np.select([D.state=='allneg',D.state=='allpos'],[TOP,BOT],D.zero)
D.to_csv('master/paper1_fig4_data.csv',index=False)
fig,axs=plt.subplots(1,2,figsize=(15,6.3),gridspec_kw=dict(width_ratios=[1.35,1]))
for ax in axs:
    ax.set_yscale('log'); ax.set_ylim(120,1.3e7)
    ax.axhline(TOP,color='#888888',lw=.8,ls='--'); ax.axhline(BOT,color='#888888',lw=.8,ls='--')
    ax.axhline(3e5,color='#666666',lw=1.2,ls=':')
    ax.set_yticks([BOT,1e3,1e4,1e5,3e5,1e6,TOP]); ax.set_yticklabels(['all grow','1k','10k','100k','300k','1M','none grow'])
    ax.set_ylabel('Break-even size (smallest size class that is not shrinking)')
ax=axs[0]
for c in ['Japan','Korea','Italy','Russia']:
    d=D[(D.country==c)&D.y.notna()].sort_values('mid')
    # break line across gaps (Italy 1991-2002)
    seg=(d.mid.diff()>6).cumsum() if c!='Russia' else pd.Series(0,index=d.index)
    for _,g in d.groupby(seg): ax.plot(g.mid,g.y,color=COL[c],lw=2,marker=MK[c],ms=6.5,zorder=3)
OFF={'Japan':(2018.3,5.8e5),'Korea':(2021.5,2.5e5),'Italy':(2023.4,TOP),'Russia':(1996.8,3.3e6)}
for c,(xx,yy) in OFF.items(): ax.text(xx,yy,c,color='#191919',fontsize=9.5,fontweight='bold',va='center')
ax.set_xlim(1960,2027.5); ax.set_xlabel('Middle of window')
ax.set_title('A   Break-even size over time\n',loc='left',fontsize=11)
ax.text(0,1.015,'Japan census 5-yr; Korea & Italy rolling 5-yr; Russia census-to-census',transform=ax.transAxes,fontsize=8.5,color='#666666')
ax=axs[1]
for c in ['Japan','Korea','Italy','Russia']:
    d=D[(D.country==c)&D.y.notna()]
    ax.scatter(d.national,d.y,color=COL[c],marker=MK[c],s=48,edgecolors='white',linewidths=.6,zorder=3)
ax.axvline(0,color='#191919',lw=.9)
ax.set_xlabel('National population growth in the same window, %/yr')
v=D[D.y.notna()]; rho,p=spearmanr(v.national,v.y)
ax.set_title('B   Break-even size vs national growth\n',loc='left',fontsize=11)
ax.text(0,1.015,f'All windows, four countries · Spearman ρ = {rho:.2f} (n = {len(v)})'.replace('-','−'),transform=ax.transAxes,fontsize=8.5,color='#666666')
for ax in axs: ax.text(ax.get_xlim()[0],3e5*1.12,' 300K',fontsize=8.5,color='#444444')
h=[Line2D([],[],color=COL[c],marker=MK[c],lw=2,ms=7,label=c) for c in ['Japan','Korea','Italy','Russia']]
fig.legend(handles=h,loc='lower center',ncol=4,frameon=False,fontsize=10,bbox_to_anchor=(0.5,-0.01))
fig.tight_layout(rect=(0,0.05,1,1)); fig.savefig('figs/paper1_fig4_moving_threshold.png',dpi=200); plt.close()
print(rho,p,len(v)); print(D[D.y.isna()][['country','period','state']])
