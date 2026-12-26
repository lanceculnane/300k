import pandas as pd, numpy as np, sys; sys.path.insert(0,'scripts'); from style import *
from matplotlib.lines import Line2D
M=pd.read_csv('master/growth_windows_municipal.csv')
W={'~5 years':{'Japan':(2015,2020),'Korea':(2020,2025),'Italy':(2020,2025),'Russia':(2021,2025)},
   '~10 years':{'Japan':(2010,2020),'Korea':(2019,2025),'Italy':(2015,2025),'Russia':(2010,2021)}}
ED=[0,1e3,3e3,1e4,3e4,1e5,3e5,1e6,1e9]; LB=['<1k','1–3k','3–10k','10–30k','30–100k','100–300k','300k–1M','>1M']
def bs(d,rel):
    d=d.copy(); d['b']=pd.cut(d.pop0,ED,labels=LB,right=False); nat=(d.pop1.sum()/d.pop0.sum())**(1/d.years.iloc[0])-1
    s=d.groupby('b',observed=True).agg(n=('cagr','size'),med=('cagr','median'))
    if rel: s['med']=s.med-nat
    s.index=s.index.astype(str); return s
fig,axs=plt.subplots(2,2,figsize=(13,9),sharex=True,sharey='row')
rows=[]
for j,(wn,S) in enumerate(W.items()):
    for i,rel in enumerate([False,True]):
        ax=axs[i,j]; rels=[]
        for c,(a,b) in S.items():
            s=bs(M[(M.country==c)&(M.y0==a)&(M.y1==b)],rel); x=[LB.index(k) for k in s.index]
            ax.plot(x,s.med*100,color=COL[c],marker=MK[c],ms=6.5,lw=2)
            for k,r in s[s.n<3].iterrows(): ax.annotate(f'n={int(r.n)}',(LB.index(k),r.med*100),xytext=(0,9 if c=='Korea' else -13),textcoords='offset points',ha='center',fontsize=7,color='#555555',bbox=dict(fc='white',ec='none',pad=0.3,alpha=.85),zorder=5)
            rels.append(s.med.rename(c))
            for k,r in s.iterrows(): rows.append(dict(panel=f'{wn} {"relative" if rel else "absolute"}',country=c,window=f'{a}-{b}',bucket=k,n=int(r.n),median_pct=round(r.med*100,3)))
        if rel:
            m=pd.concat(rels,axis=1).reindex([b for b in LB if b in pd.concat(rels,axis=1).index]).mean(axis=1)
            ax.plot([LB.index(k) for k in m.index],m*100,color='#191919',lw=2.6,ls='--')
        ax.axhline(0,color='#191919',lw=.8)
        ax.axvline(5.5,color='#666666',lw=1.2,ls=':'); 
        if i==0: ax.text(5.55,ax.get_ylim()[0] if False else 0.55,'300k',fontsize=9,color='#444444',va='bottom')
        ax.set_xticks(range(len(LB))); ax.set_xticklabels(LB,rotation=35,ha='right')
        win=', '.join(f'{c[:2] if c!="Korea" else "KR"} {a}–{str(b)[2:]}' for c,(a,b) in S.items()).replace('Ja','JP').replace('It','IT').replace('Ru','RU')
        letter='ABCD'[i*2+j]
        ax.set_title(f'{letter}   {wn}, {"absolute" if not rel else "relative to own national average"}\n',loc='left',fontsize=11)
        ax.text(0,1.015,win,transform=ax.transAxes,fontsize=8.5,color='#666666')
        if i==1: ax.set_xlabel('Municipality population at start of window')
axs[0,0].set_ylabel('Median growth, %/yr'); axs[1,0].set_ylabel('Median growth minus national, %/yr')
for ax in axs[1]: ax.text(5.55,ax.get_ylim()[1]*0.85,'300k',fontsize=9,color='#444444')
h=[Line2D([],[],color=COL[c],marker=MK[c],lw=2,ms=6.5,label=c) for c in ['Japan','Korea','Italy','Russia']]+[Line2D([],[],color='#191919',lw=2.6,ls='--',label='Average of the four countries (relative panels)')]
fig.legend(handles=h,loc='lower center',ncol=5,frameon=False,fontsize=9.5,bbox_to_anchor=(0.5,-0.02))
fig.tight_layout(rect=(0,0.04,1,1))
fig.savefig('figs/paper1_fig2_growth_by_size_postpeak.png',dpi=200); plt.close()
pd.DataFrame(rows).to_csv('master/paper1_fig2_data.csv',index=False); print('ok')
