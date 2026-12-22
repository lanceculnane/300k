import pandas as pd, glob, re, io
L=[]
for f in glob.glob('raw/korea/mois/*.csv')+['raw/korea/nat.csv']:
    t=open(f,'rb').read().decode('cp949',errors='replace')
    d=pd.read_csv(io.StringIO(t),dtype=str)
    for _,r in d.iterrows():
        m=re.match(r'(.*)\((\d{10})\)',r.iloc[0].strip());
        if not m: continue
        name=re.sub(r'\s+',' ',m.group(1)).strip(); code=m.group(2)
        for c in d.columns[1:]:
            mm=re.match(r'(\d{4})년_총인구수',c)
            if mm: L.append(dict(code=code,name=name,year=int(mm.group(1)),pop=float(str(r[c]).replace(',','') or 'nan')))
K=pd.DataFrame(L)
K['name']=K.name.str.replace('강원특별자치도','강원도').str.replace('전북특별자치도','전라북도')
K['code']=K.code.str.replace(r'^51','42',regex=True).str.replace(r'^52','45',regex=True)
K=K[K['pop']>0].drop_duplicates(['code','year'])
K['sido']=K.code.str[:2]; K['sgg5']=K.code.str[:5]
sidos=K[K.code.str[2:]=='00000000']
metro=sidos[sidos.name.str.contains('특별시|광역시|특별자치시')].sido.unique()
units=[]
# metropolitan/special cities as single units
units.append(K[K.code.str[2:]=='00000000'][lambda x:x.sido.isin(metro)].assign(level='metropolitan city'))
prov=K[(~K.sido.isin(metro))&(K.code.str[2:]!='00000000')]
# drop non-autonomous gu inside cities: 5-digit code not ending in 0 whose parent (4 digits+0) exists
parents=set(prov.sgg5)
prov=prov[~((prov.sgg5.str[-1]!='0')&(prov.sgg5.str[:4]+'0').isin(parents))]
units.append(prov.assign(level='si/gun'))
U=pd.concat(units); U['country']='Korea'
U.to_csv('clean/korea_mois_sigungu_2008_2025.csv',index=False)
print(U.groupby('year').agg(n=('code','nunique'),pop=('pop','sum')).loc[[2008,2015,2020,2025]])
print(U[U.year==2025].sort_values('pop',ascending=False).head(5)[['name','pop']])
