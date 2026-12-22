"""Italy: comuni vs commuting zones (ISTAT Sistemi Locali del Lavoro 2011, composition at 1 Jan 2023).
Same growth/size/slope measures, total population and Italian citizens only."""
import pandas as pd, numpy as np, statsmodels.api as sm, os
S=pd.read_excel('raw/italy/sll/Composizione SLL 2011 al 01012023/Composizione Sistemi Locali del Lavoro 2011 al 01012023.xlsx',dtype=str)
S['code']=S.PRO_COM.str.zfill(6); S=S[['code','COD_SLL_2011_2018','DEN_SLL_2011_2018']].rename(columns={'COD_SLL_2011_2018':'sll','DEN_SLL_2011_2018':'sll_name'})
f='clean/italy_citizenship_comuni_2002_2025.csv'; f=f if os.path.exists(f) else f+'.gz'
C=pd.read_csv(f,dtype={'code':str}); C=C[C.code.str.len()==6]
W=C.pivot_table(index='code',columns='year',values=['total','italian']).dropna()
def huber(P0,g):
    m=P0>=1000; X=sm.add_constant(np.log10(P0[m])); r=sm.RLM(g[m],X,M=sm.robust.norms.HuberT()).fit()
    a,b=r.params.iloc[0],r.params.iloc[1]; lo,hi=r.conf_int(0.10).iloc[1]; return b,lo,hi,10**(-a/b) if b>0 else np.nan
rows=[];cls=[]
ED=[0,1e4,5e4,3e5,1e12]; LB=['<10k','10–50k','50–300k','300k+']
for a,b in [(2005,2015),(2015,2025)]:
    yrs=b-a; D=pd.DataFrame({'P0':W[('total',a)],'P1':W[('total',b)],'I0':W[('italian',a)],'I1':W[('italian',b)]})
    Z=D.join(S.set_index('code')).dropna(subset=['sll']).groupby('sll')[['P0','P1','I0','I1']].sum()
    for unit,X in [('comuni',D),('SLL commuting zones',Z)]:
        X=X[X.P0>0].copy(); X['g']=((X.P1/X.P0)**(1/yrs)-1)*100; X['gi']=((X.I1/X.I0)**(1/yrs)-1)*100
        for col,ser in [('g','total'),('gi','Italian citizens only')]:
            s,lo,hi,be=huber(X.P0,X[col]); rows.append(dict(window=f'{a}-{b}',unit=unit,series=ser,n=len(X),slope=s,lo=lo,hi=hi,breakeven=be))
        X['cls']=pd.cut(X.P0,ED,labels=LB,right=False)
        for c,x in X.groupby('cls',observed=True):
            cls.append(dict(window=f'{a}-{b}',unit=unit,cls=c,n=len(x),pooled_total=((x.P1.sum()/x.P0.sum())**(1/yrs)-1)*100,
                pooled_citizens=((x.I1.sum()/x.I0.sum())**(1/yrs)-1)*100,median_total=x.g.median()))
R=pd.DataFrame(rows); K=pd.DataFrame(cls)
R.to_csv('master/italy_sll_slopes.csv',index=False); K.to_csv('master/italy_sll_classes.csv',index=False)
pd.set_option('display.width',200); print(R.round(3).to_string()); print(K.round(2).to_string())
