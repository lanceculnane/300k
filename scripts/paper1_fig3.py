import pandas as pd, numpy as np, sys; sys.path.insert(0,'scripts'); from style import *
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
M=pd.read_csv('master/growth_windows_municipal.csv')
S={'Japan':(2010,2020),'Korea':(2019,2025),'Italy':(2014,2025),'Russia':(2010,2021)}
ED=[0,1e3,3e3,1e4,3e4,1e5,2e5,3e5,5e5,1e6,1e9]; LB=['<1k','1–3k','3–10k','10–30k','30–100k','100–200k','200–300k','300–500k','500k–1M','>1M']
L=[]
for c,(a,b) in S.items():
    d=M[(M.country==c)&(M.y0==a)&(M.y1==b)].copy(); nat=(d.pop1.sum()/d.pop0.sum())**(1/d.years.iloc[0])-1
    d['rel']=(d.cagr-nat)*100; d['shr']=d.cagr<0; L.append(d)
D=pd.concat(L); D['b']=pd.cut(D.pop0,ED,labels=LB,right=False)
cm=D.groupby(['b','country'],observed=True).agg(rel=('rel','median'),sh=('shr','mean'),n=('rel','size')).reset_index(); cm['b']=cm.b.astype(str)
R=cm.groupby('b').agg(rel=('rel','mean'),sh=('sh','mean'),n=('n','sum'),k=('country','nunique')).reindex(LB)
R['sh']*=100; R.to_csv('master/paper1_fig3_data.csv'); cm.to_csv('master/paper1_fig3_country_data.csv',index=False)
fig,axs=plt.subplots(1,2,figsize=(15,6.4))
x=np.arange(len(LB)); ax=axs[0]
ax.bar(x,R.rel,width=0.66,color=['#d4d4d4' if v<0 else '#6f6f6f' for v in R.rel],zorder=2)
for c in S:
    g=cm[cm.country==c].set_index('b').reindex(LB)
    ax.scatter(x,g.rel,color=COL[c],marker=MK[c],s=34,alpha=.8,zorder=3,edgecolors='white',linewidths=.5)
ax.axhspan(1.12,1.45,color='white',zorder=1)
for xi,v in zip(x,R.rel): ax.text(xi,1.27,f'{v:+.2f}'.replace('-','−'),ha='center',va='center',fontsize=8.5,fontweight='bold',color='#191919',zorder=4)
ax.text(-0.45,1.27,'avg',fontsize=7.5,color='#666666',va='center',ha='right')
ax.axhline(0,color='#191919',lw=.9); ax.set_ylabel('Median growth minus own national average, %/yr'); ax.set_ylim(-2.9,1.45); ax.set_yticks([-2.5,-2,-1.5,-1,-0.5,0,0.5,1])
ax=axs[1]
ax.bar(x,R.sh,width=0.66,color=['#d4d4d4' if v>=50 else '#6f6f6f' for v in R.sh],zorder=2)
for xi,v in zip(x,R.sh): ax.text(xi,v+1.5,f'{v:.0f}%',ha='center',fontsize=8.5,bbox=dict(fc='white',ec='none',pad=0.5))
ax.axhline(50,color='#191919',lw=.9,ls='--'); ax.set_ylim(0,100); ax.set_ylabel('% of municipalities that shrank')
for i,ax in enumerate(axs):
    ax.axvline(6.5,color='#666666',lw=1.2,ls=':'); ax.text(6.42,ax.get_ylim()[0]+0.015*(ax.get_ylim()[1]-ax.get_ylim()[0]),'300k',fontsize=9,color='#444444',va='bottom',ha='right')
    ax.set_xticks(x); ax.set_xticklabels([f'{l}\nn={int(n)}' for l,n in zip(LB,R.n)],fontsize=8)
    ax.set_xlabel('Municipality population at start of window (n = municipalities, all countries)')
axs[0].set_title('A   Growth relative to own country\n',loc='left',fontsize=11); axs[1].set_title('B   Share of municipalities shrinking\n',loc='left',fontsize=11)
for ax in axs: ax.text(0,1.015,'Average of the four country values · JP 2010–20, KR 2019–25, IT 2014–25, RU 2010–21',transform=ax.transAxes,fontsize=8.5,color='#666666')
h=[Line2D([],[],color=COL[c],marker=MK[c],lw=0,ms=7,label=c) for c in S]+[Patch(color='#d4d4d4',label='Average: losing ground / majority shrinking'),Patch(color='#6f6f6f',label='Average: gaining / minority shrinking')]
fig.legend(handles=h,loc='lower center',ncol=6,frameon=False,fontsize=9.5,bbox_to_anchor=(0.5,-0.01))
fig.tight_layout(rect=(0,0.05,1,1)); fig.savefig('figs/paper1_fig3_combined_staircase.png',dpi=200); plt.close()
print(R.round(2).to_string())
