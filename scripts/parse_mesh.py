import zipfile, glob, pandas as pd, io, os
Y={'T001140':2020,'T000846':2015,'T000608':2010,'T000387':2005,'T000386':2000}
out=[]
for s,y in Y.items():
    for z in glob.glob(f'raw/japan/mesh/{s}/*.zip'):
        try: zz=zipfile.ZipFile(z)
        except Exception: continue
        for n in zz.namelist():
            raw=zz.read(n).decode('cp932',errors='replace')
            d=pd.read_csv(io.StringIO(raw),skiprows=[1],dtype=str)
            col=[c for c in d.columns if c.endswith('001')][0]
            p=pd.to_numeric(d[col].str.strip(),errors='coerce').fillna(0)
            key=d['KEY_CODE'].str.strip()
            m1=key.str[:8]  # 1km code (500m codes have 9 digits)
            t=pd.DataFrame({'mesh1k':m1,'pop':p}).groupby('mesh1k').pop.sum().reset_index(); t['year']=y; out.append(t)
M=pd.concat(out).groupby(['mesh1k','year']).pop.sum().unstack().fillna(0)
M.columns=[f'pop{c}' for c in M.columns]
# mesh centroid
k=M.index.astype(str)
lat=(k.str[:2].astype(int)/1.5 + k.str[4].astype(int)*(2/3/8) + k.str[6].astype(int)*(2/3/80)) + (2/3/80)/2
lon=(k.str[2:4].astype(int)+100 + k.str[5].astype(int)*(1/8) + k.str[7].astype(int)*(1/80)) + (1/80)/2
M['lat']=lat.values; M['lon']=lon.values
M.to_csv('clean/japan_census_1km_mesh_2000_2020.csv')
print(M.shape, M.filter(like='pop').sum().round(-3).to_dict())
