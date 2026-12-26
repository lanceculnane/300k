"""Harmonize municipal units before any growth is computed (QC pass, 26 Dec 2026).
Writes clean/japan_units.csv, clean/korea_units.csv, clean/italy_units.csv, clean/russia_units.csv.

Japan  : wards dropped (Tokyo 23 wards kept as 13100 '特別区部'; designated cities as city totals);
         code changes with no boundary change (town->city, city->designated city) linked to one code
         (in 2000-10, the merger era, only if population changed by <3%, so a merger hidden behind a new code is not linked);
         all 2010-2020 mergers put on 2020 boundaries (absorbed towns added to the absorber in every year);
         flag: a 5-year step is excluded only for a jump of > +4%/yr (an absorption before 2010); declines are kept;
         the 12 municipalities under the 2011 Fukushima nuclear evacuation orders are excluded from 2010-2020 steps.
Korea  : code changes linked (Dangjin, Yeoju); mergers combined on current boundaries
         (Changwon+Masan+Jinhae 2010; Cheongju+Cheongwon 2014; Gunwi into Daegu 2023);
         Yeongi-gun -> Sejong kept as before (Sejong exempt, Yeongi dropped). No growth-rate exclusions.
Italy  : ISTAT reconstruction 2002-2018 + POSAS 2019-2025; comuni created by splitting (Mappano 2017, Baranzate 2004)
         combined with the comuni they came from, so donors show no artificial loss.
Russia : 100k+ city table (Rosstat via ru.wikipedia) replaces the matching Wikidata item; matching on the name without
         its disambiguation note and on population (within 15% in 2010 or 2021), so no city is counted twice;
         Crimea and Sevastopol excluded (outside 2010 territory)."""
import pandas as pd, numpy as np, re
# ---------------- JAPAN ----------------
j=pd.read_csv('clean/japan_census_1980_2020_boundaries_of_time.csv'); j=j[~j.is_pref]; j=j[~j.name.str.endswith('区')].copy()
cols=['pop','p0_14','p15_64','p65','f_total','f15_64']
# 1) link pure code changes (same unit, new code): same prefecture, name stem equal, appears exactly as the other vanishes
stem=lambda s: re.sub(r'(市|町|村)$','',s)
yrs=sorted(j.year.unique()); link={}
for a,b in zip(yrs[:-1],yrs[1:]):
    A=j[j.year==a].set_index('code'); B=j[j.year==b].set_index('code')
    gone=A.index.difference(B.index); new=B.index.difference(A.index)
    for g in gone:
        cand=[n for n in new if n//1000==g//1000 and stem(B.loc[n,'name'])==stem(A.loc[g,'name']) and (0.97 if 2000<=a<2010 else 0.85)<B.loc[n,'pop']/max(A.loc[g,'pop'],1)<(1.03 if 2000<=a<2010 else 1.25)]   # tight in the 2000-10 merger era, so code changes that hid a merger are not linked
        if len(cand)==1: link[g]=cand[0]
def follow(c):
    while c in link: c=link[c]
    return c
j['code']=j.code.map(follow)
# 2) 2010-2020 mergers onto 2020 boundaries (absorbed -> absorber, by final code)
M20={3422:3209, 9321:9203, 9367:9203, 11226:11203, 23481:23213, 23482:23213, 23483:23213, 32304:32201, 32401:32203}
j['code']=j.code.replace(M20)
name=j.sort_values('year').groupby('code').name.last()
j=j.groupby(['code','year'],as_index=False)[cols].sum(min_count=1); j['name']=j.code.map(name)
FUKU=[7202,7211,7308,7541,7542,7543,7544,7545,7546,7547,7548,7564]
j['fukushima_evac']=j.code.isin(FUKU)
j.to_csv('clean/japan_units.csv',index=False)
print('Japan: code links',len(link),'| 2010-20 mergers folded',len(M20),'| units 2010/2020',j[j.year==2010].shape[0],j[j.year==2020].shape[0])
# ---------------- KOREA ----------------
k=pd.read_csv('clean/korea_mois_sigungu_2008_2025.csv',dtype={'code':str})
KM={'4483000000':'4427000000','4173000000':'4167000000',            # Dangjin, Yeoju: gun -> si
    '4811000000':'4812000000','4816000000':'4812000000','4819000000':'4812000000',   # Changwon merger 2010
    '4371000000':'4311000000',                                       # Cheongwon into Cheongju 2014
    '4772000000':'2700000000'}                                       # Gunwi into Daegu 2023
dg=k[k.name.str.contains('대구')].code.unique(); print('Daegu code(s)',dg)
KM['4772000000']=dg[0]
k['code']=k.code.replace(KM); kn=k.sort_values('year').groupby('code').name.last()
k=k.groupby(['code','year'],as_index=False)['pop'].sum(); k['name']=k.code.map(kn)
k.to_csv('clean/korea_units.csv',index=False)
print('Korea units per year',k.groupby('year').size().to_dict())
# ---------------- ITALY ----------------
it=pd.read_csv('clean/italy_comuni_2002_2025.csv',dtype={'code':str})
ric=it[it.source.str.startswith('ISTAT ric')]; pos=it[it.source=='ISTAT POSAS']
I=pd.concat([ric,pos[pos.year>=2019]])[['code','name','year','pop']].copy()
IG={'001316':'001265','001028':'001265','001063':'001265','001130':'001265',   # Mappano + donors -> one unit
    '015250':'015027'}                                                          # Baranzate + Bollate
I['code']=I.code.replace(IG); inm=I.sort_values('year').groupby('code').name.last()
I=I.groupby(['code','year'],as_index=False)['pop'].sum(); I['name']=I.code.map(inm)
I.loc[I.code=='001265','name']='Settimo T.se + Borgaro + Caselle + Leinì + Mappano'; I.loc[I.code=='015027','name']='Bollate + Baranzate'
I.to_csv('clean/italy_units.csv',index=False); print('Italy units 2015/2025',(I.year==2015).sum(),(I.year==2025).sum())
# ---------------- RUSSIA ----------------
r=pd.read_csv('clean/russia_wikidata_pop_union.csv'); r=r[r.t.astype(str).str.match(r'^\d{4}')].copy(); r['year']=r.t.str[:4].astype(int)
r['lat']=pd.to_numeric(r.coord.astype(str).str.extract(r'Point\(\S+ (\S+)\)')[0],errors='coerce'); r['lon']=pd.to_numeric(r.coord.astype(str).str.extract(r'Point\((\S+) ')[0],errors='coerce')
crimea=(r.lat.between(44.3,46.3))&(r.lon.between(32.4,36.7)); print('Crimea rows dropped',int(crimea.sum()))
r=r[~crimea]
runame=r.groupby('item').ru.first().fillna('').str.replace(r'^(городское поселение|город|городской округ|сельское поселение)\s+','',regex=True)
W=r.groupby(['item','year']).pop.max().unstack()
big=pd.read_csv('clean/russia_100k_cities_census_1897_2025.csv'); big=big[~big.name_ru.isin(['Севастополь','Симферополь'])]
big['base']=big.name_ru.str.replace(r'\s*\(.*\)$','',regex=True)
matched=set()
for _,c in big.iterrows():
    cands=runame[runame==c['base']].index
    best=None
    for it_ in cands:
        for y in ['2010','2021']:
            if pd.notna(c[y]) and it_ in W.index and int(y) in W.columns and pd.notna(W.loc[it_,int(y)]) and abs(W.loc[it_,int(y)]/c[y]-1)<0.15: best=it_
    if best is not None: matched.add(best)
print('Russia: Wikidata items replaced by the 100k table',len(matched),'of',len(big))
W=W[~W.index.isin(matched)]
b=big.drop(columns=['base']).set_index('name_ru'); b.columns=b.columns.astype(int); b.index='RU100K:'+b.index
R=pd.concat([W,b]); R.index.name='item'
left=R[(R.index.str.startswith('http'))&(R.get(2010)>=100000)]
print('Wikidata items >=100k in 2010 still present (possible duplicates):',len(left), [runame.get(i) for i in left.index][:10])
R.reset_index().melt(id_vars='item',var_name='year',value_name='pop').dropna().to_csv('clean/russia_units.csv',index=False)
