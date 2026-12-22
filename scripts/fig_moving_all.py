import pandas as pd, numpy as np, sys; sys.path.insert(0,'scripts'); from style import *
J=pd.read_csv('master/japan_moving_threshold.csv').rename(columns={'zero_size':'zero'}); K=pd.read_csv('master/korea_moving_threshold.csv')
I=pd.read_csv('master/italy_moving_threshold.csv'); I=I[I.kind=='abs']; R=pd.read_csv('master/russia_moving_threshold.csv')
fig,ax=plt.subplots(figsize=(11,6))
TOP=5e6
OFF={'Italy':(6,9),'Korea':(6,-9),'Japan':(6,0),'Russia':(6,-2)}
def plot(D,c,allneg=None):
    d=D.copy(); d['plotv']=d.zero
    if allneg is not None: d.loc[allneg,'plotv']=TOP
    ax.plot(d.mid,d.plotv,color=COL[c],marker=MK[c],ms=7,lw=2,label=c)
    last=d.dropna(subset=['plotv']).iloc[-1]; ax.annotate(c,(last.mid,last.plotv),xytext=OFF[c],textcoords='offset points',fontsize=9,va='center')
plot(J,'Japan'); plot(K,'Korea'); plot(I,'Italy',I.zero.isna()&(I.mid>2015))
r=R.copy(); r.loc[r.all_neg,'zero']=np.nan; r.loc[r.all_pos,'zero']=np.nan; r.loc[(r.zero==0),'zero']=np.nan
plot(r,'Russia',R.all_neg)
ax.axhline(TOP,color='#666666',lw=.8,ls='--'); ax.text(1961,TOP*1.15,'↑ no size class grows (all shrinking)',fontsize=8,color='#666666')
ax.axhspan(1e5,3e5,color='#efefef',zorder=0); ax.text(1961,1.25e5,'100–300k',fontsize=8,color='#666666')
ax.set_yscale('log'); ax.set_ylim(150,1e7); ax.set_xlim(1958,2026)
ax.set_yticks([3e2,1e3,1e4,1e5,1e6]); ax.set_yticklabels(['300','1k','10k','100k','1M'])
ax.set_xlabel('Middle of the 5–13-year window'); ax.set_ylabel('Smallest municipality size that is NOT shrinking (log)')
ax.set_title('The break-even size is rising in all four countries',loc='left'); ax.legend(loc='lower right',fontsize=9)
fig.text(0.01,-0.03,'Japan: census, 5-yr intervals. Korea: resident registration, rolling 5-yr. Italy: ISTAT, rolling 5-yr. Russia: census-to-census (1959–2021); 1959–70 every size grew (not plotted). Korea 2019–25: smoothed curve never crosses zero, but 300k–1M Gyeonggi satellite cities still grow (not plotted).',fontsize=7,color='#666666')
fig.savefig('figs/20_ALL_moving_threshold_4_countries.png'); plt.close(); print('ok')
