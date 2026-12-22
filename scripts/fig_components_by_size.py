import pandas as pd, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, sys
sys.path.insert(0,'scripts'); from style import COL
R=pd.read_csv('master/components_by_size_italy_japan.csv'); R=R[R.unit=='commuting zones']
cls=['<10k','10–50k','50–300k','300k+']; x=np.arange(4); w=0.36
P=[('natural','A. Births minus deaths'),('domestic','B. Net moves within the country'),('international','C. Net moves from abroad'),('dom_out','D. How often people move away (gross domestic out-moves)')]
fig,ax=plt.subplots(2,2,figsize=(12,8.4)); ax=ax.ravel()
for k,(col,t) in enumerate(P):
    a=ax[k]
    for i,c in enumerate(['Italy','Japan']):
        v=R[R.country==c].set_index('cls').loc[cls,col].values
        a.bar(x+(i-0.5)*w,v,w-0.04,color=COL[c],label=c+(' (2019–25)' if c=='Italy' else ' (2023–25)'),edgecolor='white')
        for xi,vi in zip(x+(i-0.5)*w,v): a.text(xi,vi+(0.03 if vi>=0 else -0.03),f'{vi:+.2f}' if col!='dom_out' else f'{vi:.1f}',ha='center',va='bottom' if vi>=0 else 'top',fontsize=8.5,color='#333')
    a.axhline(0,color='#555',lw=0.8); a.set_xticks(x); a.set_xticklabels(['Small zones\n<10k','10–50k','50–300k','Large zones\n300k+'],fontsize=9)
    a.set_title(t,loc='left',fontsize=11); a.spines[['top','right']].set_visible(False); a.grid(axis='y',color='#e6e6e6',lw=0.6); a.set_axisbelow(True)
    a.set_ylabel('% of population per year',fontsize=9)
ax[0].set_ylim(-1.95,0.2); ax[1].set_ylim(-0.95,0.25); ax[2].set_ylim(0,0.5); ax[3].set_ylim(0,5)
ax[0].legend(frameon=False,fontsize=9,loc='lower right')
fig.suptitle('Same direction, different strength: in Japan both births-minus-deaths and moving away punish small places far more than in Italy',x=0.01,ha='left',fontsize=12)
fig.text(0.01,0.005,'Units are commuting zones (Italy: 610 ISTAT local labour market areas; Japan: Kanemoto–Tokuoka urban employment areas, municipalities outside them kept as their own units), so suburban moves inside a zone cancel out.\nAll residents. Italy: ISTAT demographic balance; Japan: Basic Resident Register. Size = zone population at start.',fontsize=8,color='#555')
fig.tight_layout(rect=[0,0.05,1,0.95]); fig.savefig('figs/S16_components_by_size_italy_japan.png',dpi=170); print('ok')
