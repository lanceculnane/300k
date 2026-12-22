import rasterio, rasterio.mask, numpy as np, pandas as pd, geopandas as gpd, sys, os
from rasterio.features import rasterize
from scipy import ndimage
EP=[int(e) for e in sys.argv[2].split(',')]; ISO=sys.argv[1]; THR=float(sys.argv[3]) if len(sys.argv)>3 else 300
ne=gpd.read_file('zip://raw/ne/ne10.zip').to_crs('ESRI:54009')
geom=ne[ne.ADM0_A3==ISO].geometry
def path(y): return f'/vsizip/raw/ghsl/GHS_POP_E{y}_GLOBE_R2023A_54009_1000_V1_0.zip/GHS_POP_E{y}_GLOBE_R2023A_54009_1000_V1_0.tif'
arrs={}
for y in EP:
    with rasterio.open(path(y)) as src:
        a,tr=rasterio.mask.mask(src,geom,crop=True,filled=True,nodata=0)
        a=a[0].astype(np.float32); a[a<0]=0; arrs[y]=a
print(ISO,'shape',a.shape,{y:round(float(arrs[y].sum())/1e6,2) for y in EP},flush=True)
mx=np.maximum.reduce([arrs[y] for y in EP])
lab,n=ndimage.label(mx>=THR,structure=np.ones((3,3)))
idx=np.arange(1,n+1)
df=pd.DataFrame({'cluster':idx})
for y in EP: df[f'pop{y}']=ndimage.sum(arrs[y],lab,idx)
df['cells']=ndimage.sum(np.ones_like(mx),lab,idx)
cy,cx=np.array(ndimage.center_of_mass(mx,lab,idx)).T
xs,ys=rasterio.transform.xy(tr,cy,cx)
pts=gpd.GeoSeries(gpd.points_from_xy(xs,ys),crs='ESRI:54009').to_crs(4326)
df['lon']=pts.x.values; df['lat']=pts.y.values; df['iso']=ISO
# rural remainder (outside clusters)
out={y:float(arrs[y][lab==0].sum()) for y in EP}
df.to_csv(f'clean/ghsl_clusters_{ISO}_thr{int(THR)}.csv',index=False)
pd.Series(out).to_csv(f'clean/ghsl_rural_{ISO}_thr{int(THR)}.csv')
print(ISO,'clusters',n,'cluster pop share',{y:round(df[f"pop{y}"].sum()/(df[f"pop{y}"].sum()+out[y]),3) for y in EP})
