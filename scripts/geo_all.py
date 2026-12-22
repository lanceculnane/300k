import pandas as pd, numpy as np, re
def pt(s):
    m=re.match(r'Point\((\S+) (\S+)\)',str(s)); return (float(m.group(2)),float(m.group(1))) if m else (np.nan,np.nan)
def hav(lat,lon,blat,blon):
    la=np.radians(np.asarray(lat))[:,None]; lo=np.radians(np.asarray(lon))[:,None]; bl=np.radians(np.asarray(blat))[None]; bo=np.radians(np.asarray(blon))[None]
    return 6371*np.arccos(np.clip(np.sin(la)*np.sin(bl)+np.cos(la)*np.cos(bl)*np.cos(lo-bo),-1,1))
out=[]
# JAPAN municipalities (2020)
j=pd.read_csv('clean/japan_units.csv'); j20=j[j.year==2020][['code','name','pop']].copy()
w=pd.read_csv('raw/geo/wd_japan_muni_coords.csv',dtype={'code':str}); w['c5']=w.code.str[:5].astype(int)
w[['lat','lon']]=w.coord.apply(lambda s:pd.Series(pt(s))); w=w.drop_duplicates('c5')
j20=j20.merge(w[['c5','lat','lon']],left_on='code',right_on='c5',how='left')
# designated cities (aggregates) may lack coords -> fill from Wikidata by name later; report
print('Japan coords',j20.lat.notna().sum(),'/',len(j20)); print(j20[j20.lat.isna()].sort_values('pop',ascending=False).head(8)[['code','name','pop']].to_string())
j20['country']='Japan'; j20['unit']=j20.code.astype(str); out.append(j20[['country','unit','name','pop','lat','lon']])
# KOREA
k=pd.read_csv('clean/korea_mois_sigungu_2008_2025.csv',dtype={'code':str}); k25=k[k.year==2025].copy()
k25['muni']=k25.name.str.split().str[-1]; k25['prov']=k25.name.str.split().str[0]
kw=pd.read_csv('raw/geo/wd_korea_coords.csv'); kw[['lat','lon']]=kw.coord.apply(lambda s:pd.Series(pt(s)))
kw['parentko']=kw.parentko.fillna('').str.replace('강원특별자치도','강원도').str.replace('전북특별자치도','전라북도')
def match(r):
    c=kw[kw.ko==r.muni]
    if len(c)>1: c2=c[c.parentko==r.prov]; c=c2 if len(c2) else c
    return pd.Series([c.lat.iloc[0],c.lon.iloc[0]] if len(c) else [np.nan,np.nan])
k25[['lat','lon']]=k25.apply(match,axis=1)
print('Korea coords',k25.lat.notna().sum(),'/',len(k25)); print(k25[k25.lat.isna()][['name','pop']].to_string())
k25['country']='Korea'; k25['unit']=k25.code; out.append(k25[['country','unit','name','pop','lat','lon']])
# ITALY
g=pd.read_csv('clean/italy_comuni_geo.csv',dtype={'code':str}); it=pd.read_csv('clean/italy_comuni_2002_2025.csv',dtype={'code':str}); i25=it[it.year==2025].groupby('code')['pop'].sum()
g['pop']=g.code.map(i25); g=g.rename(columns={'COMUNE':'name','code':'unit'}); g['country']='Italy'; out.append(g[['country','unit','name','pop','lat','lon']])
# RUSSIA
r=pd.read_csv('clean/russia_wikidata_pop_union.csv'); r[['lat','lon']]=r.coord.apply(lambda s:pd.Series(pt(s)))
rc=r.dropna(subset=['lat']).groupby('item').agg(lat=('lat','first'),lon=('lon','first'),ru=('ru','first'),name=('itemLabel','first'))
rc['ru2']=rc.ru.fillna('').str.replace(r'^(городское поселение|город|городской округ)\s+','',regex=True)
big=pd.read_csv('clean/russia_100k_cities_census_1897_2025.csv')
extra=[]
for f in ['raw/russia/wd_russia_capitals.csv','raw/russia/wd_russia_bigcities.csv']:
    e=pd.read_csv(f); e[['lat','lon']]=e.coord.apply(lambda s:pd.Series(pt(s))); extra.append(e)
E2=pd.concat(extra).dropna(subset=['lat']).drop_duplicates('item')
b=big[['name_ru','2021']].rename(columns={'2021':'pop'}).copy()
m=rc.drop_duplicates('ru2').set_index('ru2')
b['lat']=b.name_ru.map(m.lat); b['lon']=b.name_ru.map(m.lon)
print('Russia 100k+ coords matched',b.lat.notna().sum(),'/',len(b)); print(b[b.lat.isna()].name_ru.tolist()[:40])
b['unit']='RU100K:'+b.name_ru; b['name']=b.name_ru; b['country']='Russia'
rt=r.dropna(subset=['lat']).copy(); rt['y']=rt.t.astype(str).str[:4]
p21=rt[rt.y=='2021'].groupby('item')['pop'].max()
rs=rc.reset_index(); rs['pop']=rs.item.map(p21); rs=rs[~rs.ru2.isin(set(big.name_ru))]; rs['unit']=rs.item; rs['country']='Russia'
out.append(pd.concat([b[['country','unit','name','pop','lat','lon']],rs[['country','unit','name','pop','lat','lon']]]))
G=pd.concat(out,ignore_index=True)
G.to_csv('clean/geo_units_all.csv',index=False); print(G.groupby('country').agg(n=('unit','size'),coords=('lat','count')))
