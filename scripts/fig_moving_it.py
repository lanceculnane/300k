import pandas as pd, numpy as np, sys; sys.path.insert(0,'scripts'); from style import *
from statsmodels.nonparametric.smoothers_lowess import lowess
it=pd.read_csv('clean/italy_comuni_2002_2025.csv',dtype={'code':str})
ric=it[it.source.str.startswith('ISTAT ric')]; pos=it[it.source=='ISTAT POSAS']
w=pd.concat([ric,pos[pos.year>=2019]]).pivot_table(index='code',columns='year',values='pop',aggfunc='sum')
rows=[]
for a in range(2002,2021):
    b=a+5; g=(w[b]/w[a])**(1/5)-1; ok=g.notna()&(w[a]>0)
    lx=np.log10(w.loc[ok,a]); y=g[ok]*100; nat=(w.loc[ok,b].sum()/w.loc[ok,a].sum())**(1/5)-1
    for k,yy in [('abs',y),('rel',y-nat*100)]:
        l=lowess(yy,lx,frac=.3); idx=np.where((l[:-1,1]<0)&(l[1:,1]>=0))[0]
        rows.append(dict(period=f'{a}–{b}',mid=a+2.5,kind=k,zero=10**l[idx[0],0] if len(idx) else np.nan,national=nat*100,peak=10**l[np.argmax(l[:,1]),0]))
R=pd.DataFrame(rows); R.to_csv('master/italy_moving_threshold.csv',index=False)
print(R[R.kind=='abs'].round(2).to_string()); print(R[R.kind=='rel'][['period','zero','peak']].round(0).to_string())
fig,ax=plt.subplots(figsize=(9,5))
for k,c,lab in [('abs','#00b894','growth = 0'),('rel','#191919','growth = national average')]:
    r=R[R.kind==k]; ax.plot(r.mid,r.zero,marker='o',color=c,label=f'Smallest comune size where {lab}')
ax2=ax.twinx(); ax2.set_visible(False)
ax.set_yscale('log'); ax.set_ylabel('Comune size (first upward zero-crossing)'); ax.set_xlabel('Middle of rolling 5-year window'); ax.legend(fontsize=8)
ax.set_title('Italy: the size where comuni stop shrinking, rolling 5-yr windows 2002–2025',loc='left')
ax.set_yticks([1e3,3e3,1e4,3e4,1e5]); ax.set_yticklabels(['1k','3k','10k','30k','100k'])
fig.savefig('figs/13_italy_moving_threshold.png'); plt.close()
