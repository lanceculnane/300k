"""Japan: municipalities vs commuting zones (Kanemoto-Tokuoka Urban Employment Areas 2015, CSIS Univ. Tokyo).
Municipalities outside any UEA stay as their own unit. Japanese nationals only vs total, 2015-2026 (resident register)."""
import pandas as pd, numpy as np, statsmodels.api as sm
M=pd.read_csv('raw/japan/uea/cities_map_2015.csv',dtype=str,encoding='utf-8-sig'); M.columns=['code','name','core','uea','cls']
D=pd.read_csv('clean/japan_nationality_2015_2026.csv',dtype={'c5':str}).set_index('c5')
D=D.join(M.set_index('code')[['core','uea']])
print('unmatched',D.core.isna().sum(),'of',len(D))
D['unit']=np.where(D.core.notna(),'U'+D.core.fillna(''),'M'+D.index)
yrs=11
def huber(P0,g):
    m=P0>=1000; X=sm.add_constant(np.log10(P0[m])); r=sm.RLM(g[m],X,M=sm.robust.norms.HuberT()).fit()
    a,b=r.params.iloc[0],r.params.iloc[1]; lo,hi=r.conf_int(0.10).iloc[1]; return b,lo,hi,10**(-a/b) if b>0 else np.nan
ED=[0,1e4,5e4,3e5,1e12]; LB=['<10k','10–50k','50–300k','300k+']; rows=[];cls=[]
Z=D.groupby('unit')[['J0','F0','J1','F1']].sum()
for unit,X in [('municipalities',D[['J0','F0','J1','F1']]),('UEA commuting zones',Z)]:
    X=X.copy(); X['P0']=X.J0+X.F0; X['P1']=X.J1+X.F1; X=X[X.P0>0]
    X['g']=((X.P1/X.P0)**(1/yrs)-1)*100; X['gj']=((X.J1/X.J0)**(1/yrs)-1)*100
    for col,ser in [('g','total'),('gj','Japanese only')]:
        s,lo,hi,be=huber(X.P0,X[col]); rows.append(dict(window='2015-2026',unit=unit,series=ser,n=len(X),slope=s,lo=lo,hi=hi,breakeven=be))
    X['cls']=pd.cut(X.P0,ED,labels=LB,right=False)
    for c,x in X.groupby('cls',observed=True):
        cls.append(dict(window='2015-2026',unit=unit,cls=c,n=len(x),pooled_total=((x.P1.sum()/x.P0.sum())**(1/yrs)-1)*100,
          pooled_citizens=((x.J1.sum()/x.J0.sum())**(1/yrs)-1)*100,median_total=x.g.median()))
R=pd.DataFrame(rows);K=pd.DataFrame(cls); R.to_csv('master/japan_uea_slopes.csv',index=False); K.to_csv('master/japan_uea_classes.csv',index=False)
pd.set_option('display.width',200); print(R.round(3).to_string()); print(K.round(2).to_string())
