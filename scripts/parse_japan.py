import pandas as pd, glob, re
rows=[]
for f in sorted(glob.glob('raw/japan/age3_1980_2020/*.xlsx')):
    x=pd.ExcelFile(f)
    pref=None
    for sh in x.sheet_names:
        if '不詳補完' in sh: continue
        d=pd.read_excel(x, sh, header=None, skiprows=9)
        d=d[pd.to_numeric(d[2],errors='coerce').notna()]
        for _,r in d.iterrows():
            code=int(r[2]); 
            rows.append(dict(year=int(str(r[0]).replace('年','')), code=code, name=str(r[3]).strip(),
                             pop=pd.to_numeric(r[4],errors='coerce'), p0_14=pd.to_numeric(r[5],errors='coerce'),
                             p15_64=pd.to_numeric(r[6],errors='coerce'), p65=pd.to_numeric(r[7],errors='coerce'),
                             f_total=pd.to_numeric(r[12],errors='coerce'), f15_64=pd.to_numeric(r[14],errors='coerce')))
df=pd.DataFrame(rows)
df['pref_code']=df.code//1000
# level: prefecture rows end with 000; designated-city wards: codes like 1101 under 1100
df['is_pref']=df.code%1000==0
df.to_csv('clean/japan_census_1980_2020_boundaries_of_time.csv',index=False)
print(df.shape, df.year.value_counts().sort_index().to_dict())
print(df[~df.is_pref].groupby('year').code.nunique().to_dict())
