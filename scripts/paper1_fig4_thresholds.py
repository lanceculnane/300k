"""Recompute break-even sizes for Figure 4 with ONE rule for every country:
break-even = population at the LAST upward zero crossing of the LOWESS curve of growth (%/yr) on log10 starting population.
Windows with no upward crossing are classified: 'allneg' (curve < 0 everywhere: no size class grows),
'allpos' (curve >= 0 everywhere: every size class grows), otherwise 'other'.
National growth = official national totals (Japan census; Korea all si/gun/gu; Italy all comuni; Russia census, 2021 excl. Crimea)."""
import pandas as pd, numpy as np
from statsmodels.nonparametric.smoothers_lowess import lowess
def be(g,lx,frac):
    l=lowess(g,lx,frac=frac); idx=np.where((l[:-1,1]<0)&(l[1:,1]>=0))[0]
    first=10**l[idx[0],0] if len(idx) else np.nan; last=10**l[idx[-1],0] if len(idx) else np.nan
    st='x' if len(idx) else ('allneg' if (l[:,1]<0).all() else ('allpos' if (l[:,1]>=0).all() else 'other'))
    return first,last,st,len(idx)
rows=[]
# Japan census 5-yr
JN={1980:117.060,1985:121.049,1990:123.611,1995:125.570,2000:126.926,2005:127.768,2010:128.057,2015:127.095,2020:126.146}
j=pd.read_csv('clean/japan_units.csv'); w=j.pivot_table(index='code',columns='year',values='pop'); yrs=sorted(w.columns)
for a,b in zip(yrs[:-1],yrs[1:]):
    g=(w[b]/w[a])**(1/(b-a))-1; ok=g.notna()&(g.abs()<0.04)&(w[a]>0)
    f,l,st,n=be(g[ok]*100,np.log10(w.loc[ok,a]),.3)
    rows.append(dict(country='Japan',period=f'{a}–{b}',mid=(a+b)/2,first=f,last=l,state=st,ncross=n,n=int(ok.sum()),
        national=((JN[b]/JN[a])**(1/(b-a))-1)*100,national_sample=((w.loc[ok,b].sum()/w.loc[ok,a].sum())**(1/(b-a))-1)*100))
# Korea rolling 5-yr
k=pd.read_csv('clean/korea_mois_sigungu_2008_2025.csv',dtype={'code':str}); w=k.pivot_table(index='code',columns='year',values='pop'); KT=w.sum()
for a in range(2008,2021):
    b=a+5; ok=w[a].notna()&w[b].notna()
    for t in range(a,b): ok&=~(((w[t+1]/w[t]-1).abs()>0.15)&(w.index!='3600000000')).fillna(False)
    g=((w.loc[ok,b]/w.loc[ok,a])**(1/5)-1)*100
    f,l,st,n=be(g,np.log10(w.loc[ok,a]),.3)
    rows.append(dict(country='Korea',period=f'{a}–{b}',mid=a+2.5,first=f,last=l,state=st,ncross=n,n=int(ok.sum()),
        national=((KT[b]/KT[a])**(1/5)-1)*100,national_sample=((w.loc[ok,b].sum()/w.loc[ok,a].sum())**(1/5)-1)*100))
# Italy rolling 5-yr, 1982-91 and 2002-25
D=pd.read_csv('clean/italy_comuni_1982_1991.csv',dtype={'code':str}); w=D.pivot(index='code',columns='year',values='pop')
it=pd.read_csv('clean/italy_comuni_2002_2025.csv',dtype={'code':str})
ric=it[it.source.str.startswith('ISTAT ric')]; pos=it[it.source=='ISTAT POSAS']
w2=pd.concat([ric,pos[pos.year>=2019]]).pivot_table(index='code',columns='year',values='pop',aggfunc='sum')
for W,rng in [(w,range(1982,1987)),(w2,range(2002,2021))]:
    T=W.sum()
    for a in rng:
        b=a+5; ok=W[a].notna()&W[b].notna()&(W[a]>0); g=((W.loc[ok,b]/W.loc[ok,a])**(1/5)-1)*100
        f,l,st,n=be(g,np.log10(W.loc[ok,a]),.3)
        rows.append(dict(country='Italy',period=f'{a}–{b}',mid=a+2.5,first=f,last=l,state=st,ncross=n,n=int(ok.sum()),
            national=((T[b]/T[a])**(1/5)-1)*100,national_sample=((W.loc[ok,b].sum()/W.loc[ok,a].sum())**(1/5)-1)*100))
# Russia: from master (already last crossing, census totals)
P={1959:117.534,1970:130.079,1979:137.410,1989:147.022,2002:145.167,2010:142.857,2021:147.182-1.934-0.547}
R=pd.read_csv('master/russia_moving_threshold.csv')
for _,r in R.iterrows():
    a,b=[int(x) for x in r.period.split('–')]
    st='allneg' if r.all_neg else ('allpos' if r.all_pos else 'x')
    rows.append(dict(country='Russia',period=r.period,mid=r.mid,first=np.nan,last=r.zero if st=='x' else np.nan,state=st,ncross=np.nan,n=np.nan,
        national=((P[b]/P[a])**(1/(b-a))-1)*100,national_sample=np.nan))
O=pd.DataFrame(rows); O.to_csv('master/fig4_thresholds_unified.csv',index=False)
pd.set_option('display.width',200); print(O.round(3).to_string())
