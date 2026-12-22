import zipfile, pandas as pd, io, re
z=zipfile.ZipFile('raw/italy/CDROM-Ricostruzione_1982-1991.zip')
rows=[]
for n in z.namelist():
    if re.match(r'COMUNI/\d{3}/T_TXT/\d{6}_T\.TXT$',n,re.I):
        d=pd.read_csv(io.BytesIO(z.read(n)),header=None)
        d=d[pd.to_numeric(d[3],errors="coerce")<=85]; tot=d.iloc[:,4:14].sum(); code=str(d.iloc[0,1]).zfill(6)
        p65=d[d[3]>=65].iloc[:,4:14].sum()
        for i,y in enumerate(range(1982,1992)): rows.append((code,y,int(tot.iloc[i]),int(p65.iloc[i])))
D=pd.DataFrame(rows,columns=['code','year','pop','p65']); D.to_csv('clean/italy_comuni_1982_1991.csv',index=False)
print(D.groupby('year').agg(n=('code','nunique'),pop=('pop','sum')))
