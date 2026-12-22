import pandas as pd, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, sys
sys.path.insert(0,'scripts'); from style import COL
R=pd.read_csv('master/immigration_4groups.csv')
S=[('Italy','2005–2015','#007a62','Italy 2005–15 (immigration boom)'),('Italy','2015–2025',COL['Italy'],'Italy 2015–25'),('Japan','2015–2026',COL['Japan'],'Japan 2015–26')]
groups=['Small <10k','Small-medium 10–50k','Large-medium 50–300k','Large 300k+']; gl=['Small\n<10k','Small-medium\n10–50k','Large-medium\n50–300k','Large\n300k+']
fig,ax=plt.subplots(1,2,figsize=(13,5.4)); x=np.arange(4); w=0.26
panels=[('foreign_contrib','A. Growth added by foreign residents\n(% of starting population per year)'),
        ('citizen_only_growth','B. Growth of citizens only (immigrants removed)\n(% per year)')]
for k,(col,t) in enumerate(panels):
    a=ax[k]
    for i,(c,wn,clr,lab) in enumerate(S):
        v=R[(R.country==c)&(R.window==wn)].set_index('group').loc[groups,col].values
        b=a.bar(x+(i-1)*w,v,w-0.03,color=clr,label=lab,edgecolor='white',linewidth=0.8)
        for xi,vi in zip(x+(i-1)*w,v): a.text(xi,vi+(0.03 if vi>=0 else -0.03),f'{vi:+.2f}',ha='center',va='bottom' if vi>=0 else 'top',fontsize=8,color='#333')
    a.axhline(0,color='#555',lw=0.8); a.set_xticks(x); a.set_xticklabels(gl,fontsize=9.5); a.set_title(t,fontsize=11,loc='left')
    a.spines[['top','right']].set_visible(False); a.grid(axis='y',color='#e6e6e6',lw=0.6); a.set_axisbelow(True)
ax[0].set_ylim(-0.1,0.75); ax[1].set_ylim(-2.25,0.35)
ax[0].legend(frameon=False,fontsize=9,loc='upper left')
fig.text(0.01,0.005,'Pooled across municipalities in each group (sum of change ÷ sum of starting population). Size = population at start of window. Italy: ISTAT population by citizenship; Japan: MIC Basic Resident Register.\nItalian "citizens" include people naturalised during the window, which mostly matters for 2015–25.',fontsize=8,color='#555')
fig.suptitle('Immigration lifted Italian towns of every size, but even without immigrants Italy\'s small towns barely trail its big cities',fontsize=12.5,x=0.01,ha='left')
fig.tight_layout(rect=[0,0.06,1,0.95]); fig.savefig('figs/S15_immigration_by_size_italy_japan.png',dpi=170); print('ok')
