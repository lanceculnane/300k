import pandas as pd, numpy as np
from scipy import ndimage
M=pd.read_csv('clean/japan_census_1km_mesh_2000_2020.csv',dtype={'mesh1k':str})
k=M.mesh1k
M['row']=k.str[:2].astype(int)*80+k.str[4].astype(int)*10+k.str[6].astype(int)
M['col']=k.str[2:4].astype(int)*80+k.str[5].astype(int)*10+k.str[7].astype(int)
r0,c0=M.row.min(),M.col.min(); H=M.row.max()-r0+1; W=M.col.max()-c0+1
Y=[2000,2005,2010,2015,2020]
grid={y:np.zeros((H,W),np.float32) for y in Y}
for y in Y: grid[y][M.row-r0,M.col-c0]=M[f'pop{y}'].values
mx=np.maximum.reduce([grid[y] for y in Y])
for thr in [300,1000]:
    lab,n=ndimage.label(mx>=thr,structure=np.ones((3,3)))
    idx=np.arange(1,n+1); df=pd.DataFrame({'cluster':idx})
    for y in Y: df[f'pop{y}']=ndimage.sum(grid[y],lab,idx)
    df['cells']=ndimage.sum(np.ones_like(mx),lab,idx)
    cy,cx=np.array(ndimage.center_of_mass(mx,lab,idx)).T
    df['lat']=(cy+r0+0.5)/80/1.5; df['lon']=(cx+c0+0.5)/80+100
    df.to_csv(f'clean/japan_mesh_clusters_thr{thr}.csv',index=False)
    print(thr,n,'cluster share 2020',round(df.pop2020.sum()/grid[2020].sum(),3))
    M[f'lab{thr}']=lab[M.row-r0,M.col-c0]
# abandonment: meshes inhabited in 2000 that are empty in 2020
inh=M[M.pop2000>0]
print('meshes inhabited 2000:',len(inh),' empty by 2020:',int((inh.pop2020==0).sum()),f'({(inh.pop2020==0).mean()*100:.1f}%)')
M.to_csv('clean/japan_census_1km_mesh_2000_2020.csv',index=False)
