"""Figure 4: break-even size over time (A) and against national growth (B).
Inputs: master/fig4_thresholds_unified.csv from paper1_fig4_thresholds.py (one rule for all countries:
last upward zero crossing of the LOWESS growth curve; national growth from official totals)."""
import pandas as pd, numpy as np, sys; sys.path.insert(0,'scripts'); from style import *
from scipy.stats import spearmanr
from matplotlib.lines import Line2D
TOP,BOT=6e6,180
D=pd.read_csv('master/fig4_thresholds_unified.csv')
D['y']=np.select([D.state=='allneg',D.state=='allpos'],[TOP,BOT],D['last'])
D.loc[D.state=='other','y']=np.nan
D[['country','period','mid','last','state','national','y']].to_csv('master/paper1_fig4_data.csv',index=False)
fig,axs=plt.subplots(1,2,figsize=(15,6.3),gridspec_kw=dict(width_ratios=[1.35,1]))
for ax in axs:
    ax.set_yscale('log'); ax.set_ylim(120,1.3e7)
    ax.axhline(TOP,color='#888888',lw=.8,ls='--'); ax.axhline(BOT,color='#888888',lw=.8,ls='--')
    ax.axhline(3e5,color='#666666',lw=1.2,ls=':')
    ax.set_yticks([BOT,1e3,1e4,1e5,3e5,1e6,TOP]); ax.set_yticklabels(['every size\ngrows','1k','10k','100k','300k','1M','no size\ngrows'])
    ax.set_ylabel('Break-even size, people (log scale)')
ax=axs[0]
for c in ['Japan','Korea','Italy','Russia']:
    d=D[(D.country==c)&D.y.notna()].sort_values('mid')
    seg=(d.mid.diff()>6).cumsum() if c!='Russia' else pd.Series(0,index=d.index)
    for _,g in d.groupby(seg): ax.plot(g.mid,g.y,color=COL[c],lw=2,marker=MK[c],ms=6.5,zorder=3)
OFF={'Japan':(2018.3,5.8e5),'Korea':(2023.6,2.6e6),'Italy':(2023.4,TOP*0.62),'Russia':(1996.8,3.3e6)}
for c,(xx,yy) in OFF.items(): ax.text(xx,yy,c,color='#191919',fontsize=9.5,fontweight='bold',va='center')
ax.set_xlim(1960,2028.5); ax.set_xlabel('Middle year of window')
ax.set_title('A   Break-even size over time\n',loc='left',fontsize=11)
ax.text(0,1.015,'Japan: 5-year census intervals; Korea and Italy: rolling 5-year windows; Russia: census to census',transform=ax.transAxes,fontsize=8.5,color='#666666')
ax=axs[1]
for c in ['Japan','Korea','Italy','Russia']:
    d=D[(D.country==c)&D.y.notna()]
    ax.scatter(d.national,d.y,color=COL[c],marker=MK[c],s=48,edgecolors='white',linewidths=.6,zorder=3)
ax.axvline(0,color='#191919',lw=.9)
ax.set_xlabel('Growth of the whole country\'s population in the same window, %/yr')
ax.text(0.98,0.34,'country growing →\neven small towns can grow',transform=ax.transAxes,ha='right',va='top',fontsize=8.5,color='#444444',style='italic')
ax.text(0.02,0.87,'← country shrinking:\nonly big places hold steady',transform=ax.transAxes,ha='left',va='top',fontsize=8.5,color='#444444',style='italic')
v=D[D.y.notna()]; rho,p=spearmanr(v.national,v.y)
ax.set_title('B   Break-even size vs whole-country growth\n',loc='left',fontsize=11)
ax.text(0,1.015,f'Each point = one country in one window · Spearman ρ = {rho:.2f} (n = {len(v)})'.replace('-','−'),transform=ax.transAxes,fontsize=8.5,color='#666666')
for ax in axs: ax.text(ax.get_xlim()[0],3e5*1.12,' 300k',fontsize=8.5,color='#444444')
h=[Line2D([],[],color=COL[c],marker=MK[c],lw=2,ms=7,label=c) for c in ['Japan','Korea','Italy','Russia']]
fig.legend(handles=h,loc='lower center',ncol=4,frameon=False,fontsize=10,bbox_to_anchor=(0.5,0.035))
fig.text(0.005,0.005,'Break-even size = population at which the smoothed (LOWESS) growth curve last crosses from negative to positive. "No size grows" = curve below zero at every size; "every size grows" = curve above zero at every size.',fontsize=7.5,color='#666666')
fig.tight_layout(rect=(0,0.1,1,1)); fig.savefig('figs/paper1_fig4_moving_threshold.png',dpi=200); plt.close()
print('rho',round(rho,3),'p',p,'n',len(v)); print(D[D.y.isna()][['country','period','state']])
