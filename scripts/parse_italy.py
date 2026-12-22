import glob, re, csv, collections, pandas as pd, zipfile, io
out=[]
for f in glob.glob('raw/italy/x/ric/*.csv'):
    sec=None; year=None; sex=None
    for line in open(f, encoding='utf-8-sig', errors='replace'):
        if 'Anno:' in line:
            sec='all' if 'Tutte' in line else 'other'; year=int(re.search(r'Anno: (\d{4})',line).group(1)); continue
        if line.startswith('Codice comune'):
            sex=line.strip().split(';')[2]; continue
        if sec!='all' or not re.match(r'^\d{6};',line): continue
        p=line.rstrip('\n').split(';'); ages=[int(v or 0) for v in p[2:103]]
        out.append((p[0],p[1],year,sex,sum(ages),sum(ages[0:15]),sum(ages[15:65]),sum(ages[65:]),sum(ages[20:40])))
r=pd.DataFrame(out,columns='code name year sex pop p0_14 p15_64 p65 a20_39'.split())
tot=r[r.sex=='Totale'].drop(columns=['sex','a20_39'])
fem=r[r.sex=='Femmine'][['code','year','a20_39']].rename(columns={'a20_39':'f20_39'})
ric=tot.merge(fem,on=['code','year'],how='left'); ric['source']='ISTAT ricostruzione 2002-2019'
# POSAS 2019-2025 (1 Jan)
ps=[]
for z in sorted(glob.glob('raw/italy/POSAS_*.zip')):
    y=int(re.search(r'(\d{4})',z).group(1))
    with zipfile.ZipFile(z) as zz:
        d=pd.read_csv(zz.open(zz.namelist()[0]),sep=';',skiprows=1,dtype={'Codice comune':str})
    d=d[d['Età']!=999]; d['age']=d['Età'].astype(int)
    g=d.groupby(['Codice comune','Comune'])
    a=g.apply(lambda x: pd.Series(dict(pop=x['Totale'].sum(), p0_14=x.loc[x.age<15,'Totale'].sum(), p15_64=x.loc[(x.age>=15)&(x.age<65),'Totale'].sum(),
        p65=x.loc[x.age>=65,'Totale'].sum(), f20_39=x.loc[(x.age>=20)&(x.age<40),'Totale femmine'].sum())),include_groups=False).reset_index()
    a=a.rename(columns={'Codice comune':'code','Comune':'name'}); a['year']=y; a['source']='ISTAT POSAS'; ps.append(a)
ps=pd.concat(ps)
allit=pd.concat([ric[ric.year<2019], ps])
allit.to_csv('clean/italy_comuni_2002_2025.csv',index=False)
print(allit.groupby('year').agg(n=('code','nunique'),pop=('pop','sum')).to_string())
