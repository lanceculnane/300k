import pandas as pd, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, sys
sys.path.insert(0,'scripts'); from style import COL
T=pd.read_csv('master/settlement_counts_by_bracket.csv'); L=['<5k','5k–50k','50k–500k','500k+']
adm={'Italy':'comuni 2025','Japan':'municipalities 2020 (boundaries of the time)','Korea':'si/gun/gu 2025 (as in our data)','Russia':'towns and cities in our data (no villages)'}
C=['Italy','Russia','Japan','Korea']; x=np.arange(4); w=0.2
fig,ax=plt.subplots(1,2,figsize=(13,5.2))
for k,(src,col,t) in enumerate([(None,'share_units','A. Share of administrative units in each size bracket\n(what statistics offices count: comuni, municipalities, si/gun/gu, towns)'),
                                 ('physical settlements 2020 (GHSL, >=1k)','share_pop','B. Share of PEOPLE living in physical settlements of each size\n(satellite-based 1 km grid, ignores administrative borders, 2020)')]):
    a=ax[k]
    for i,c in enumerate(C):
        s=T[(T.country==c)&(T.source==(src or adm[c]))].set_index('bracket').loc[L,col].values
        a.bar(x+(i-1.5)*w,s,w-0.03,color=COL[c],label=c,edgecolor='white')
        for xi,v in zip(x+(i-1.5)*w,s): a.text(xi,v+0.8,f'{v:.0f}',ha='center',fontsize=7.5,color='#333')
    a.set_xticks(x); a.set_xticklabels(L); a.set_title(t,loc='left',fontsize=10.5); a.set_ylabel('%')
    a.spines[['top','right']].set_visible(False); a.grid(axis='y',color='#e6e6e6',lw=0.6); a.set_axisbelow(True)
ax[0].legend(frameon=False,fontsize=9); ax[0].set_ylim(0,80); ax[1].set_ylim(0,92)
fig.suptitle('Italy really is a country of small towns: 70% of its comuni are under 5,000 people, and 36% of Italians live in physical settlements under 50k (Japan 7%, Korea 6%)',x=0.01,ha='left',fontsize=11.5)
fig.text(0.01,0.005,'Russia in panel A: towns and cities only (our data has no villages). Japan panel A counts designated-city wards and Tokyo wards separately as the census does. Panel B: contiguous 1 km cells with 300+ people/km², settlements of 1,000+;\nvery large metro areas merge into single clusters, which inflates the 500k+ bar for Japan and Korea. Sources: ISTAT, Statistics Japan census, MOIS Korea, Wikidata/Rosstat, EU JRC GHS-POP R2023A.',fontsize=7.5,color='#555')
fig.tight_layout(rect=[0,0.06,1,0.93]); fig.savefig('figs/S17_settlement_size_distribution.png',dpi=170); print('ok')
