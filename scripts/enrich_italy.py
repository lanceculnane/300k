import geopandas as gpd, pandas as pd, numpy as np
g=gpd.read_file('zip://raw/italy/geo/Limiti01012024_g.zip!Limiti01012024_g/Com01012024_g/Com01012024_g_WGS84.shp')
g['code']=g.PRO_COM_T.astype(str); g['area_km2']=g.geometry.area/1e6
c=g.geometry.representative_point(); g['x']=c.x; g['y']=c.y
cent=gpd.GeoSeries(c,crs=g.crs).to_crs(4326); g['lat']=cent.y; g['lon']=cent.x
it=pd.read_csv('clean/italy_comuni_2002_2025.csv',dtype={'code':str})
p25=it[it.year==2025].set_index('code')
g=g.merge(p25[['pop','p65','f20_39']],left_on='code',right_index=True,how='left')
def dist_to(mask):
    S=g[mask][['x','y']].values; P=g[['x','y']].values
    d=np.sqrt(((P[:,None,:]-S[None,:,:])**2).sum(-1)).min(1)/1000; return d
g['dist_1M_km']=dist_to(g['pop']>=1e6)
g['dist_250k_km']=dist_to(g['pop']>=2.5e5)
g['dist_100k_km']=dist_to(g['pop']>=1e5)
g[['code','COMUNE','COD_REG','COD_PROV','area_km2','lat','lon','dist_1M_km','dist_250k_km','dist_100k_km']].to_csv('clean/italy_comuni_geo.csv',index=False)
print(len(g), g[['dist_1M_km','dist_250k_km']].describe().round(1).to_string())
