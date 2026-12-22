"""Japan: split municipal population change 2015-01-01 -> 2026-01-01 into Japanese vs foreign residents
(Basic Resident Register, MIC/Soumu). Designated-city wards dropped (city rows kept); Tokyo 23 wards -> 13100.
Sources (soumu.go.jp/main_content/): h27_000366469.xls (Japanese, 2015), h27_000366475.xls (foreign, 2015),
000892956.xlsx (Japanese, 2026), 000892960.xlsx (foreign, 2026)."""
import pandas as pd, numpy as np, statsmodels.api as sm
R='raw/japan/nationality/'  # from repo: data/raw/japan/nationality/ (copy or run from a folder that has raw/)
def load(f):
    d=pd.read_excel(R+f,header=None,dtype={0:str})
    d=d[d[0].astype(str).str.fullmatch(r'\d{6}')&d[2].notna()].copy()
    d=d[[0,2,5]]; d.columns=['code','name','pop']
    d['pop']=pd.to_numeric(d['pop'],errors='coerce').fillna(0)
    d['c5']=d.code.str[:5]
    ward=d.name.str.contains(r'市.+区$')
    tok=d.c5.str.startswith('131')
    t=d.loc[tok,'pop'].sum()
    d=d[~ward&~tok]
    d=pd.concat([d,pd.DataFrame([{'code':'131001','name':'東京都区部','pop':t,'c5':'13100'}])])
    return d.set_index('c5')['pop']
J0,F0=load('h27_000366469.xls'),load('h27_000366475.xls')
J1,F1=load('000892956.xlsx'),load('000892960.xlsx')
D=pd.concat({'J0':J0,'F0':F0,'J1':J1,'F1':F1},axis=1).dropna()
yrs=11.0
D['P0']=D.J0+D.F0; D['P1']=D.J1+D.F1
D=D[D.P0>0]
D['g_tot']=((D.P1/D.P0)**(1/yrs)-1)*100
D['g_jp']=((D.J1/D.J0)**(1/yrs)-1)*100
D['c_jp']=(D.J1-D.J0)/D.P0/yrs*100; D['c_fr']=(D.F1-D.F0)/D.P0/yrs*100
D['fshare0']=D.F0/D.P0*100; D['fshare1']=D.F1/D.P1*100
bins=[0,1e3,3e3,1e4,3e4,1e5,3e5,1e6,1e9]; lab=['<1k','1-3k','3-10k','10-30k','30-100k','100-300k','300k-1M','>1M']
D['cls']=pd.cut(D.P0,bins,labels=lab)
T=D.groupby('cls',observed=True).agg(n=('P0','size'),med_total=('g_tot','median'),med_japanese=('g_jp','median'),
  mean_contrib_japanese=('c_jp','mean'),mean_contrib_foreign=('c_fr','mean'),foreign_share_2015=('fshare0','median'),foreign_share_2026=('fshare1','median')).round(2)
print(T.to_string())
nat=lambda a,b:((D[b].sum()/D[a].sum())**(1/yrs)-1)*100
print('national total %.3f, japanese %.3f'%(((D.P1.sum()/D.P0.sum())**(1/yrs)-1)*100,nat('J0','J1')))
out=[]
X=sm.add_constant(np.log10(D.P0[D.P0>=1000]))
for y in ['g_tot','g_jp']:
    r=sm.RLM(D.loc[D.P0>=1000,y],X,M=sm.robust.norms.HuberT()).fit(); a,b=r.params
    ci=r.conf_int(0.10).iloc[1].values
    out.append(dict(series=y,slope=b,lo=ci[0],hi=ci[1],intercept=a,breakeven=10**(-a/b) if b>0 else np.nan))
S=pd.DataFrame(out); print(S.round(3).to_string())
T.to_csv('master/japan_nationality_decomposition.csv'); S.to_csv('master/japan_nationality_slopes.csv',index=False)
D.to_csv('clean/japan_nationality_2015_2026.csv')
