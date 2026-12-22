import pandas as pd, numpy as np, sys; sys.path.insert(0,'scripts'); from style import *
from matplotlib.lines import Line2D
R=pd.read_csv('master/gibrat_slopes.csv'); R['breakeven']=10**(-R.intercept/R.slope); R.to_csv('master/paper1_fig5_data.csv',index=False)
fig,axs=plt.subplots(1,2,figsize=(15,6.2),gridspec_kw=dict(width_ratios=[1.3,1]))
ax=axs[0]
for c in ['Japan','Korea','Italy','Russia']:
    d=R[R.country==c]
    ax.errorbar(d.mid,d.slope,yerr=1.645*d.se,color=COL[c],marker=MK[c],ms=7,lw=2,capsize=2.5,elinewidth=1.2)
ax.axhline(0,color='#191919',lw=.9); ax.text(1980.5,0.035,"Gibrat's law: growth independent of size",fontsize=8.5,color='#666666')
for c,(xx,yy) in {'Japan':(1983,1.13),'Korea':(2021.3,0.62),'Italy':(2000.3,0.33),'Russia':(1984,0.32)}.items():
    ax.text(xx,yy,c,fontsize=9.5,fontweight='bold',color='#191919')
ax.set_ylim(-0.08,1.5); ax.set_xlim(1979,2025.5)
ax.set_ylabel('Extra growth per 10× larger size, %/yr'); ax.set_xlabel('Middle of window')
ax.set_title('A   Size advantage (Matthew effect) over time\n',loc='left',fontsize=11)
ax.text(0,1.015,'Robust (Huber) slope of growth on log10 size; bars = 90% CI · units ≥ 1,000 people',transform=ax.transAxes,fontsize=8.5,color='#666666')
ax=axs[1]; J=R[R.country=='Japan'].set_index('period')
sel=['1980-1985','1995-2000','2005-2010','2015-2020']; shades=['#f5b9a6','#ee8d6f','#e4572e','#9c2f12']
xs=np.linspace(3,6.95,50)
for p,col in zip(sel,shades):
    r=J.loc[p]; be=r.breakeven; lab=f"{p[:4]}–{p[7:]}  ·  break-even ≈ {be/1e3:.0f}k"
    ax.plot(10**xs,r.intercept+r.slope*xs,color=col,lw=2.2,label=lab)
    ax.plot(r.breakeven,0,'o',color=col,ms=7,mec='white',mew=1,zorder=4)
ax.axhline(0,color='#191919',lw=.9); ax.axvline(3e5,color='#666666',lw=1.2,ls=':'); ax.text(3e5*1.08,-2.85,'300K',fontsize=8.5,color='#444444')
ax.set_xscale('log'); ax.set_xlim(1e3,1.2e7); ax.set_ylim(-3.0,2.9); ax.legend(loc='upper left',fontsize=8.5,frameon=False)
ax.set_xticks([1e3,1e4,1e5,1e6,1e7]); ax.set_xticklabels(['1k','10k','100k','1M','10M'])
ax.set_xlabel('Municipality population at start of window'); ax.set_ylabel('Fitted annual growth, %/yr')
ax.set_title('B   Japan: similar slope, lower line\n',loc='left',fontsize=11)
ax.text(0,1.015,'Fitted lines from A; dots = where each line crosses zero (implied break-even size)',transform=ax.transAxes,fontsize=8.5,color='#666666')
h=[Line2D([],[],color=COL[c],marker=MK[c],lw=2,ms=7,label=c) for c in ['Japan','Korea','Italy','Russia']]
fig.legend(handles=h,loc='lower center',ncol=4,frameon=False,fontsize=10,bbox_to_anchor=(0.36,-0.01))
fig.tight_layout(rect=(0,0.05,1,1)); fig.savefig('figs/paper1_fig5_matthew_slopes.png',dpi=200); plt.close(); print('ok')
