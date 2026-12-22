import pandas as pd, numpy as np, sys; sys.path.insert(0,'scripts'); from style import *
import statsmodels.api as sm
rows=[]
def slope(p0,p1,yrs,label,country,mid):
    p0=np.asarray(p0,float); p1=np.asarray(p1,float); ok=(p0>=1000)&(p1>0)
    g=((p1[ok]/p0[ok])**(1/yrs)-1)*100; x=np.log10(p0[ok]); X=sm.add_constant(x)
    r=sm.RLM(g,X,M=sm.robust.norms.HuberT()).fit()
    rows.append(dict(country=country,period=label,mid=mid,slope=r.params[1],se=r.bse[1],n=ok.sum()))
j=pd.read_csv('clean/japan_units.csv'); w=j.pivot_table(index='code',columns='year',values='pop'); ys=sorted(w.columns)
for a,b in zip(ys[:-1],ys[1:]):
    g=(w[b]/w[a])**(1/(b-a))-1; ok=w[a].notna()&w[b].notna()&(g.abs()<0.04); slope(w.loc[ok,a],w.loc[ok,b],b-a,f'{a}-{b}','Japan',(a+b)/2)
k=pd.read_csv('clean/korea_mois_sigungu_2008_2025.csv',dtype={'code':str}); w=k.pivot_table(index='code',columns='year',values='pop')
for a in range(2008,2021,2):
    b=a+5; ok=w[a].notna()&w[b].notna()
    for t in range(a,b): ok&=~(((w[t+1]/w[t]-1).abs()>0.15)&(w.index!='3600000000')).fillna(False)
    slope(w.loc[ok,a],w.loc[ok,b],5,f'{a}-{b}','Korea',a+2.5)
it=pd.read_csv('clean/italy_comuni_2002_2025.csv',dtype={'code':str}); ric=it[it.source.str.startswith('ISTAT ric')]; pos=it[it.source=='ISTAT POSAS']
w=pd.concat([ric,pos[pos.year>=2019]]).pivot_table(index='code',columns='year',values='pop',aggfunc='sum')
for a in range(2002,2021,2):
    b=a+5; ok=w[a].notna()&w[b].notna(); slope(w.loc[ok,a],w.loc[ok,b],5,f'{a}-{b}','Italy',a+2.5)
M=pd.read_csv('master/growth_windows_municipal.csv')
for a,b in [(1979,1989),(1989,2010),(2002,2021),(2010,2021)]:
    d=M[(M.country=='Russia')&(M.y0==a)&(M.y1==b)]; slope(d.pop0,d.pop1,b-a,f'{a}-{b}','Russia',(a+b)/2)
R=pd.DataFrame(rows); R.to_csv('master/gibrat_slopes.csv',index=False); print(R.round(3).to_string())
fig,ax=plt.subplots(figsize=(10,5.5))
for c in ['Japan','Korea','Italy','Russia']:
    d=R[R.country==c]; ax.errorbar(d.mid,d.slope,yerr=1.645*d.se,color=COL[c],marker=MK[c],ms=7,lw=2,capsize=2,label=c)
ax.axhline(0,color='#191919',lw=1); ax.text(1981,0.03,"Gibrat's law: growth independent of size (slope = 0)",fontsize=8,color='#666666')
ax.set_ylabel('Extra growth per 10× larger size, %/yr\n(robust regression slope, 90% CI)'); ax.set_xlabel('Middle of window')
ax.set_title('The Matthew effect, measured: how much faster bigger places grow',loc='left'); ax.legend()
fig.savefig('figs/21_gibrat_slope_matthew_effect_over_time.png'); plt.close()
