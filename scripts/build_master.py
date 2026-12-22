import pandas as pd, numpy as np
L=[]
j=pd.read_csv('clean/japan_units.csv')
L.append(pd.DataFrame(dict(country='Japan',unit_type='municipality (boundaries of census year)',unit_id='JP'+j.code.astype(str).str.zfill(5),name=j.name,year=j.year,pop=j['pop'],
    p0_14=j.p0_14,p15_64=j.p15_64,p65=j.p65,f20_39=np.nan,source='e-Stat census time series T6')))
it=pd.read_csv('clean/italy_comuni_2002_2025.csv',dtype={'code':str}); geo=pd.read_csv('clean/italy_comuni_geo.csv',dtype={'code':str}).set_index('code')
t=pd.DataFrame(dict(country='Italy',unit_type='comune (2021 boundaries to 2018; then boundaries of year)',unit_id='IT'+it.code,name=it.name,year=it.year,pop=it['pop'],p0_14=it.p0_14,p15_64=it.p15_64,p65=it.p65,f20_39=it.f20_39,source=it.source))
t=t.join(geo[['lat','lon','area_km2','dist_1M_km','dist_250k_km','dist_100k_km']],on=it.code.values if False else None) if False else t
g=geo.reindex(it.code.values); 
for c in ['lat','lon','area_km2','dist_1M_km','dist_250k_km','dist_100k_km']: t[c]=g[c].values
L.append(t)
r=pd.read_csv('clean/russia_wikidata_pop_union.csv')
r['lat']=pd.to_numeric(r.coord.astype(str).str.extract(r'Point\(\S+ (\S+)\)')[0],errors='coerce'); r['lon']=pd.to_numeric(r.coord.astype(str).str.extract(r'Point\((\S+) ')[0],errors='coerce')
r=r.sort_values('pop').drop_duplicates(['item','y'],keep='last')
L.append(pd.DataFrame(dict(country='Russia',unit_type='town/city (Wikidata, mostly census values)',unit_id='WD'+r.item.str.split('/').str[-1],name=r.itemLabel,year=r.y,pop=r['pop'],lat=r.lat,lon=r.lon,source='Wikidata P1082')))
c=pd.read_csv('clean/japan_mesh_clusters_thr300.csv')
for y in [2000,2005,2010,2015,2020]:
    L.append(pd.DataFrame(dict(country='Japan',unit_type='settlement from 1km census mesh (>=300/km2 ever, 8-connected)',unit_id='JPM'+c.cluster.astype(str),name='',year=y,pop=c[f'pop{y}'],lat=c.lat,lon=c.lon,area_km2=c.cells,source='e-Stat census mesh')))
k=pd.read_csv('clean/korea_mois_sigungu_2008_2025.csv',dtype={'code':str})
L.append(pd.DataFrame(dict(country='Korea',unit_type='si/gun (metropolitan cities as one unit)',unit_id='KR'+k.code,name=k.name,year=k.year,pop=k['pop'],source='MOIS resident registration')))
b=pd.read_csv('clean/russia_100k_cities_census_1897_2025.csv').melt(id_vars='name_ru',var_name='year',value_name='pop').dropna()
L.append(pd.DataFrame(dict(country='Russia',unit_type='city 100k+ (city proper; Rosstat via ru.wikipedia)',unit_id='RU100K:'+b.name_ru,name=b.name_ru,year=b.year.astype(int),pop=b['pop'],source='Rosstat census/estimates via ru.wikipedia')))
i8=pd.read_csv('clean/italy_comuni_1982_1991.csv',dtype={'code':str})
L.append(pd.DataFrame(dict(country='Italy',unit_type='comune (1991 codes; ISTAT reconstruction 1982-91)',unit_id='IT91_'+i8.code,name='',year=i8.year,pop=i8['pop'],p65=i8.p65,source='ISTAT ricostruzione 1982-1991')))
M=pd.concat(L,ignore_index=True)
M.to_csv('master/MASTER_population_long.csv',index=False)
print(M.groupby(['country','unit_type']).agg(units=('unit_id','nunique'),rows=('pop','size'),y0=('year','min'),y1=('year','max')).to_string())
import os; print(round(os.path.getsize('master/MASTER_population_long.csv')/1e6,1),'MB')
