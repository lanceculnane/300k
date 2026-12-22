"""Fact-check: how many towns of each size does each country have, and how close are they to each other?
(1) administrative units (what each country's statistics office counts); (2) physical settlements from GHSL 1 km grids
(contiguous cells >=300 people/km2, 2020), which ignore administrative boundaries."""
import pandas as pd, numpy as np
from sklearn.neighbors import BallTree
B=[0,5e3,5e4,5e5,1e12]; L=['<5k','5k–50k','50k–500k','500k+']
def tab(pop,country,source):
    c=pd.cut(pop,B,labels=L,right=False); n=c.value_counts().reindex(L).fillna(0); p=pop.groupby(c,observed=False).sum().reindex(L)
    return [dict(country=country,source=source,bracket=b,units=int(n[b]),share_units=n[b]/n.sum()*100,share_pop=p[b]/p.sum()*100,total_units=int(n.sum())) for b in L]
rows=[]
I=pd.read_csv('clean/italy_comuni_2002_2025.csv',dtype={'code':str}); rows+=tab(I[I.year==2025]['pop'],'Italy','comuni 2025')
I8=pd.read_csv('clean/italy_comuni_1982_1991.csv',dtype={'code':str}) ; yr=I8.year.min(); rows+=tab(I8[I8.year==yr]['pop'],'Italy',f'comuni {yr} (2021 boundaries)')
J=pd.read_csv('clean/japan_census_1980_2020_boundaries_of_time.csv'); J=J[~J.is_pref]
for y in [1980,2000,2020]: rows+=tab(J[J.year==y]['pop'],'Japan',f'municipalities {y} (boundaries of the time)')
K=pd.read_csv('clean/korea_mois_sigungu_2008_2025.csv'); rows+=tab(K[K.year==2025]['pop'],'Korea','si/gun/gu 2025 (as in our data)')
R=pd.read_csv('master/geo_distance_all_countries.csv'); rows+=tab(R[R.country=='Russia']['pop'],'Russia','towns and cities in our data (no villages)')
for iso,c in [('ITA','Italy'),('JPN','Japan'),('KOR','Korea'),('RUS','Russia')]:
    G=pd.read_csv(f'clean/ghsl_clusters_{iso}_thr300.csv'); G=G[G.pop2020>=1000]
    rows+=tab(G['pop2020'],c,'physical settlements 2020 (GHSL, >=1k)')
T=pd.DataFrame(rows); T.to_csv('master/settlement_counts_by_bracket.csv',index=False)
pd.set_option('display.width',220)
print(T.pivot_table(index=['country','source'],columns='bracket',values='share_units',sort=False)[L].round(1).assign(total=T.groupby(['country','source'],sort=False).total_units.first()).to_string())
print(T.pivot_table(index=['country','source'],columns='bracket',values='share_pop',sort=False)[L].round(1).to_string())
# spacing of physical settlements
AREA={'Italy':302e3,'Japan':378e3,'Korea':100e3,'Russia':17.1e6}
sp=[]
for iso,c in [('ITA','Italy'),('JPN','Japan'),('KOR','Korea'),('RUS','Russia')]:
    G=pd.read_csv(f'clean/ghsl_clusters_{iso}_thr300.csv'); G=G[G.pop2020>=1000].reset_index(drop=True)
    X=np.radians(G[['lat','lon']].values)
    r=dict(country=c,settlements_1k=len(G),per_1000km2=len(G)/AREA[c]*1e3,per_million_people=len(G)/G.pop2020.sum()*1e6)
    small=(G.pop2020<5e3).values
    for th in [1e3,5e3,1e4,5e4,1e5]:
        m=(G.pop2020>=th).values; T2=BallTree(X[m],metric='haversine'); d,i=T2.query(X[small],k=2); d*=6371
        own=np.where(m)[0][i[:,0]]==np.where(small)[0]; dd=np.where(own,d[:,1],d[:,0])
        r[f'small_to_nearest_{int(th/1e3)}k_km']=np.median(dd)
    T3=BallTree(X,metric='haversine'); nb=T3.query_radius(X[small],r=10/6371)
    r['small_neighbours_within_10km']=np.median([len(n)-1 for n in nb])
    sp.append(r)
S=pd.DataFrame(sp); S.to_csv('master/settlement_spacing.csv',index=False); print(S.round(1).T.to_string())
