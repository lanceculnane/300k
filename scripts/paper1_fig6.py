import pandas as pd, numpy as np, sys; sys.path.insert(0,'scripts'); from style import *
import statsmodels.formula.api as smf
from statsmodels.nonparametric.smoothers_lowess import lowess
from matplotlib.lines import Line2D
D=pd.read_csv('master/postpeak_growth_with_distance.csv',dtype={'unit':str})
D['is_1M']=D.dist_1M_km<0.5          # the 1M+ cities themselves (float noise ~1e-4 km)
X=D[~D.is_1M].copy()
B=[(0,30,'< 30 km'),(30,100,'30–100 km'),(100,1e5,'> 100 km')]; SH=['#3b1f6b','#7d62b8','#c4b5e6']
res=[]
for c,d in X.groupby('country'):
    d=d.assign(ls=np.log10(d.pop0),ld=np.log10(d.dist_1M_km+10))
    m=smf.ols('rel~ls+ld',d).fit(cov_type='HC1')
    res.append(dict(country=c,n=len(d),size_coef=m.params['ls'],size_se=m.bse['ls'],dist_coef=m.params['ld'],dist_se=m.bse['ld'],dist_p=m.pvalues['ld'],r2=m.rsquared))
R=pd.DataFrame(res).set_index('country'); R.to_csv('reports/paper1_fig6_regressions.csv'); print(R.round(3).to_string())
fig,axs=plt.subplots(2,2,figsize=(13,9.2),sharex=True,sharey=True); rows=[]
for k,(ax,c) in enumerate(zip(axs.flat,['Japan','Korea','Italy','Russia'])):
    d=X[X.country==c]; W=D[D.country==c].win.iloc[0]
    for (lo,hi,lab),col in zip(B,SH):
        g=d[(d.dist_1M_km>=lo)&(d.dist_1M_km<hi)]
        if len(g)<10: continue
        l=lowess(g.rel,np.log10(g.pop0),frac=0.6 if len(g)<80 else 0.35)
        ax.plot(10**l[:,0],l[:,1],color=col,lw=2.4,ls='-' if len(g)>=30 else '--')
        ax.text(0.985,0.05+0.065*(2-B.index((lo,hi,lab))),f'{lab}: n={len(g)}',transform=ax.transAxes,ha='right',fontsize=8,color='#555555')
        rows+= [dict(country=c,band=lab,logsize=a,smoothed_rel=b) for a,b in l]
    big=D[(D.country==c)&D.is_1M]; ax.scatter(big.pop0,big.rel,s=22,color='#191919',marker='x',lw=1.2,zorder=4)
    ax.axhline(0,color='#191919',lw=.9); ax.axvline(3e5,color='#666666',lw=1.2,ls=':')
    ax.set_xscale('log'); ax.set_xticks([1e3,1e4,1e5,1e6,1e7]); ax.set_xticklabels(['1k','10k','100k','1M','10M']); ax.set_ylim(-3,1.6); ax.set_xlim(250,1.6e7)
    r=R.loc[c]; star='' if r.dist_p<0.05 else ' (n.s.)'
    ax.set_title(f'{"ABCD"[k]}   {c}, {W}\n',loc='left',fontsize=11)
    ax.text(0,1.02,f'Per 10× farther from a 1M+ city: {r.dist_coef:+.2f} %/yr (SE {r.dist_se:.2f}){star} · {len(big)} cities ≥1M'.replace('-','−').replace('+','+'),transform=ax.transAxes,fontsize=8.3,color='#666666')
    if k in (2,3): ax.set_xlabel('Municipality population at start of window')
    if k in (0,2): ax.set_ylabel('Growth minus national, %/yr (smoothed)')
for ax in axs[0]: ax.text(3e5*1.1,1.4,'300k',fontsize=8.5,color='#444444')
pd.DataFrame(rows).to_csv('master/paper1_fig6_data.csv',index=False)
h=[Line2D([],[],color=col,lw=2.6,label=f'{lab} from nearest 1M+ city') for (lo,hi,lab),col in zip(B,SH)]+[Line2D([],[],color='#191919',marker='x',lw=0,ms=7,label='1M+ cities themselves'),Line2D([],[],color='#999999',lw=2,ls='--',label='dashed: n < 30')]
fig.legend(handles=h,loc='lower center',ncol=5,frameon=False,fontsize=9.5,bbox_to_anchor=(0.5,-0.01))
fig.tight_layout(rect=(0,0.045,1,1)); fig.savefig('figs/paper1_fig6_distance_to_1M_city.png',dpi=200); plt.close(); print('ok')
