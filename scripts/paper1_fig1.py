import pandas as pd, numpy as np, sys; sys.path.insert(0,'scripts'); from style import *
from statsmodels.nonparametric.smoothers_lowess import lowess
JN={1980:117.060,1985:121.049,1990:123.611,1995:125.570,2000:126.926,2005:127.768,2010:128.057,2015:127.095,2020:126.146}  # official census totals, millions
j=pd.read_csv('clean/japan_units.csv'); w=j.pivot_table(index='code',columns='year',values='pop'); yrs=sorted(w.columns)
fig,axs=plt.subplots(1,2,figsize=(14,5.9),sharey=True); rows=[]
P=list(zip(yrs[:-1],yrs[1:]))
for i,(a,b) in enumerate(P):
    g=(w[b]/w[a])**(1/(b-a))-1; ok=g.notna()&(g.abs()<0.04)&(w[a]>0)
    lx=np.log10(w.loc[ok,a]); y=g[ok]*100; nat=((JN[b]/JN[a])**(1/(b-a))-1)*100
    post=a>=2010; col=plt.cm.Reds(0.28+0.72*i/7) if not post else ('#b3361a' if a==2010 else '#5e1607')
    for k,(ax,yy) in enumerate(zip(axs,[y,y-nat])):
        l=lowess(yy,lx,frac=.3)
        ax.plot(10**l[:,0],l[:,1],color=col,lw=3.2 if post else 1.6,zorder=3 if post else 2,label=f'{a}–{str(b)[2:]}  (national {nat:+.2f}%/yr)'.replace('-0','−0').replace('+','+') if k==0 else None)
        rows+=[dict(period=f'{a}-{b}',panel='absolute' if k==0 else 'relative',log10_pop=p,smoothed=v,national=nat) for p,v in l[::5]]
for k,ax in enumerate(axs):
    ax.axhline(0,color='#191919',lw=.9); ax.axvline(3e5,color='#666666',lw=1.2,ls=':'); ax.text(3e5*1.1,1.05,'300k',fontsize=8.5,color='#444444')
    ax.set_xscale('log'); ax.set_xticks([1e3,1e4,1e5,1e6,1e7]); ax.set_xticklabels(['1k','10k','100k','1M','10M']); ax.set_xlim(400,1.5e7); ax.set_ylim(-3,1.3)
    ax.set_xlabel('Municipality population at start of 5-year interval')
axs[0].set_ylabel('Smoothed annual growth, %/yr')
axs[0].set_title('A   Absolute growth\n',loc='left',fontsize=11); axs[1].set_title('B   Relative to national growth\n',loc='left',fontsize=11)
axs[0].text(0,1.015,'Japan, every 5-year census interval 1980–2020 · thick lines = after the 2010 peak',transform=axs[0].transAxes,fontsize=8.5,color='#666666')
axs[1].text(0,1.015,'Same curves minus national growth in each interval',transform=axs[1].transAxes,fontsize=8.5,color='#666666')
axs[0].legend(loc='lower right',fontsize=8.3,frameon=False,title='Interval',title_fontsize=8.5)
fig.tight_layout(); fig.savefig('figs/paper1_fig1_japan_5yr_curves.png',dpi=200); plt.close()
pd.DataFrame(rows).to_csv('master/paper1_fig1_data.csv',index=False); print('ok')
