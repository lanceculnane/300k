import pandas as pd, numpy as np, sys; sys.path.insert(0,'scripts'); from style import *
from matplotlib.colors import TwoSlopeNorm, ListedColormap
M=pd.read_csv('clean/japan_census_1km_mesh_2000_2020.csv',dtype={'mesh1k':str})
d=M[(M.pop2010>0)|(M.pop2020>0)].copy(); d['chg']=np.where(d.pop2010>0,(d.pop2020/d.pop2010.clip(lower=1))**(1/10)-1,np.nan)*100
d.loc[(d.pop2010>0)&(d.pop2020==0),'chg']=-99
fig,ax=plt.subplots(figsize=(10,11)); ax.set_facecolor('#ffffff')
# diverging: orange (loss) - gray - blue (gain)
cmap=ListedColormap(['#b8460f','#f47230','#f9b48c','#e3e3e3','#9dc8f7','#338ced','#1757ac'])
bins=[-100,-3,-1.5,-0.5,0.5,1.5,3,100]; d['cls']=np.digitize(d.chg.fillna(0),bins)-1
e=d[d.chg==-99]; o=d[d.chg!=-99]
ax.scatter(o.lon,o.lat,c=o.cls,cmap=cmap,vmin=0,vmax=6,s=0.35,marker='s',linewidths=0)
ax.scatter(e.lon,e.lat,color='#191919',s=0.6,marker='s',linewidths=0)
ax.set_xlim(128.5,146); ax.set_ylim(30.5,46); ax.set_aspect(1.2); ax.grid(False); ax.set_xticks([]); ax.set_yticks([])
for s in ax.spines.values(): s.set_visible(False)
labs=['< −3%/yr','−3 to −1.5','−1.5 to −0.5','±0.5','+0.5 to 1.5','+1.5 to 3','> +3%/yr']
for i,l in enumerate(labs): ax.scatter([],[],color=cmap(i),marker='s',s=40,label=l)
ax.scatter([],[],color='#191919',marker='s',s=40,label='emptied to zero')
ax.legend(loc='lower right',fontsize=9,title='Change 2010→2020',frameon=False)
ax.set_title('Japan, every inhabited 1 km census cell: population change 2010→2020',loc='left')
fig.savefig('figs/16_japan_map_1km_change_2010_2020.png',dpi=160); plt.close(); print(len(d), (d.chg==-99).sum())
