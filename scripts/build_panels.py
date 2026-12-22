import pandas as pd, numpy as np, re
# ---------- JAPAN ----------
j=pd.read_csv('clean/japan_census_1980_2020_boundaries_of_time.csv')
j=j[~j.is_pref]
j=j[~j.name.str.endswith('区')]   # drop wards: designated-city wards AND Tokyo's 23 special wards (Tokyo kept as one unit, code 13100 '特別区部', like Seoul in Korea)
j['country']='Japan'
w=j.pivot_table(index='code',columns='year',values='pop')
yrs=sorted(w.columns)
# flag boundary changes: any 5-yr step with |annual growth|>4%/yr or unit appear/disappear
flags={}
for a,b in zip(yrs[:-1],yrs[1:]):
    g=(w[b]/w[a])**(1/(b-a))-1
    flags[(a,b)]=(g.abs()>0.04)
j.to_csv('clean/japan_units.csv',index=False)
def jp_window(y0,y1):
    ok=w[y0].notna()&w[y1].notna()
    for (a,b),f in flags.items():
        if a>=y0 and b<=y1: ok&=~f.fillna(False)
    d=pd.DataFrame({'pop0':w.loc[ok,y0],'pop1':w.loc[ok,y1]}); d['y0']=y0; d['y1']=y1; return d.reset_index().rename(columns={'code':'unit'})
# ---------- ITALY ----------
it=pd.read_csv('clean/italy_comuni_2002_2025.csv',dtype={'code':str})
ric=it[it.source.str.startswith('ISTAT ric')]; pos=it[it.source=='ISTAT POSAS']
wi=pd.concat([ric,pos[pos.year>=2019]]).pivot_table(index='code',columns='year',values='pop',aggfunc='sum')
def it_window(y0,y1):
    ok=wi[y0].notna()&wi[y1].notna()
    d=pd.DataFrame({'pop0':wi.loc[ok,y0],'pop1':wi.loc[ok,y1]}); d['y0']=y0; d['y1']=y1; return d.reset_index().rename(columns={'code':'unit'})
# ---------- RUSSIA (Wikidata census values for small towns + ru.wikipedia/Rosstat table for 100k+ cities) ----------
r=pd.read_csv('clean/russia_wikidata_pop_union.csv'); r=r[r.t.astype(str).str.match(r'^\d{4}')]; r['year']=r.t.str[:4].astype(int)
big=pd.read_csv('clean/russia_100k_cities_census_1897_2025.csv')
runame=r.groupby('item').ru.first().fillna('').str.replace(r'^(городское поселение|город|городской округ)\s+','',regex=True)
matched=set(runame[runame.isin(set(big.name_ru))].index)
r=r[~r.item.isin(matched)]
r=r.groupby(['item','year']).pop.max().unstack()
b=big.set_index('name_ru'); b.columns=b.columns.astype(int); b.index='RU100K:'+b.index
r=pd.concat([r,b]); r.index.name='item'
print('Russia: wikidata items replaced by 100k table:',len(matched),' total units',len(r))
def ru_window(y0,y1):
    ok=r[y0].notna()&r[y1].notna()
    d=pd.DataFrame({'pop0':r.loc[ok,y0],'pop1':r.loc[ok,y1]}); d['y0']=y0; d['y1']=y1; return d.reset_index().rename(columns={'item':'unit'})
k=pd.read_csv('clean/korea_mois_sigungu_2008_2025.csv',dtype={'code':str})
wk=k.pivot_table(index='code',columns='year',values='pop')
def kr_window(y0,y1):
    ok=wk[y0].notna()&wk[y1].notna()
    for a in range(y0,y1):
        g=wk[a+1]/wk[a]-1; ok&=~((g.abs()>0.15)&~wk.index.isin(['3600000000'])).fillna(False)
    d=pd.DataFrame({'pop0':wk.loc[ok,y0],'pop1':wk.loc[ok,y1]}); d['y0']=y0; d['y1']=y1; return d.reset_index().rename(columns={'code':'unit'})
wins=[]
for (c,fn,ws) in [('Japan',jp_window,[(2015,2020),(2010,2020),(2000,2020),(1980,2000),(1980,2020),(2005,2020)]),
                  ('Italy',it_window,[(2020,2025),(2015,2025),(2005,2025),(2002,2018),(2002,2025),(2014,2025)]),
                  ('Korea',kr_window,[(2020,2025),(2015,2025),(2010,2020),(2008,2025),(2010,2025),(2019,2025)]),
                  ('Russia',ru_window,[(2010,2021),(2002,2021),(1989,2010),(1989,2021),(1979,1989),(2021,2025)])]:
    for y0,y1 in ws:
        d=fn(y0,y1); d['country']=c; wins.append(d)
W=pd.concat(wins); W=W[(W.pop0>0)&(W.pop1>0)]
W['years']=(W.y1-W.y0).astype(float); W.loc[(W.country=='Russia')&(W.y0==2021)&(W.y1==2025),'years']=3.25; W['cagr']=(W.pop1/W.pop0)**(1/W.years)-1; W['pct_total']=W.pop1/W.pop0-1
W.to_csv('master/growth_windows_municipal.csv',index=False)
print(W.groupby(['country','y0','y1']).size().to_string())
