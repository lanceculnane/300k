"""Where does the size gradient come from? Births minus deaths vs domestic moves vs international moves, by size,
for municipalities and for commuting zones. Italy: ISTAT monthly demographic balance 2019-2025 (all residents).
Japan: MIC Basic Resident Register flows 2023-2025 (all residents). Rates = flow / starting population / years, pooled."""
import pandas as pd, numpy as np, zipfile, io, glob
ED=[0,1e4,5e4,3e5,1e12]; LB=['<10k','10–50k','50–300k','300k+']
# ---- Italy
fr=[]
for f in sorted(glob.glob('raw/italy/bilancio/Bilancio_demografico_mensile_20*.zip')):
    z=zipfile.ZipFile(f); n=z.namelist()[0]
    d=pd.read_csv(io.BytesIO(z.read(n)),sep=';',encoding='latin-1',dtype={'Codice comune':str})
    d=d[(d.Sesso=='Totale')&d['Codice comune'].notna()].drop_duplicates(subset=['Codice comune','Mese']); d.columns=[c.strip() for c in d.columns]
    c=d.columns
    g=d.groupby('Codice comune').agg(pop_start=(c[4],'first'),births=(c[5],'sum'),deaths=(c[6],'sum'),dom_in=(c[8],'sum'),dom_out=(c[9],'sum'),int_in=(c[11],'sum'),int_out=(c[12],'sum'),pop_end=(c[15],'last'))
    g['year']=int(d.Anno.iloc[0]); fr.append(g)
I=pd.concat(fr).reset_index().rename(columns={'Codice comune':'code'})
yrsI=I.year.nunique(); y0=I.year.min()
IA=I.groupby('code')[['births','deaths','dom_in','dom_out','int_in','int_out']].sum().join(I[I.year==y0].set_index('code')[['pop_start']]).dropna()
S=pd.read_excel('raw/italy/sll/Composizione SLL 2011 al 01012023/Composizione Sistemi Locali del Lavoro 2011 al 01012023.xlsx',dtype=str)
S['code']=S.PRO_COM.str.zfill(6); IA=IA.join(S.set_index('code')['COD_SLL_2011_2018'].rename('zone'))
print('Italy national births/yr',round(IA.births.sum()/yrsI),'pop',IA.pop_start.sum()); print('Italy comuni',len(IA),'unmatched zone',IA.zone.isna().sum(),'years',yrsI)
# ---- Japan
def jp(f):
    d=pd.read_excel('raw/japan/nationality/'+f,header=None,dtype={0:str})
    d=d[d[0].astype(str).str.fullmatch(r'\d{6}')&d[2].notna()]
    o=pd.DataFrame({'code':d[0].str[:5],'name':d[2],'pop_end':d[5],'dom_in':d[7],'int_in':d[8],'births':d[10],'dom_out':d[13],'int_out':d[14],'deaths':d[16],'chg':d[19]})
    for k in o.columns[2:]: o[k]=pd.to_numeric(o[k],errors='coerce').fillna(0)
    o=o[(o.name.astype(str).str.strip()!='-')&(o.code.str[2:]!='000')]
    ward=o.name.str.contains(r'市.+区$'); tok=o.code.str.startswith('131'); t=o[tok].sum(numeric_only=True)
    o=o[~ward&~tok]; t['code']='13100'; t['name']='東京都区部'; o=pd.concat([o,pd.DataFrame([t])])
    o['pop_start']=o.pop_end-o.chg; return o.set_index('code')
JF=[jp(f) for f in ['000959256.xlsx','001023714.xlsx','000892952.xlsx']]
JA=sum(j[['births','deaths','dom_in','dom_out','int_in','int_out']] for j in JF).dropna().join(JF[0][['pop_start']])
M=pd.read_csv('raw/japan/uea/cities_map_2015.csv',dtype=str,encoding='utf-8-sig'); M.columns=['code','name','core','uea','cls']
JA=JA.join(M.set_index('code')['core']); JA['zone']=np.where(JA.core.notna(),'U'+JA.core.fillna(''),'M'+JA.index); JA=JA.drop(columns='core')
print('Japan munis',len(JA),'years 3')
rows=[]
for country,A,yrs,zl in [('Italy',IA,yrsI,'SLL commuting zones'),('Japan',JA,3,'UEA commuting zones')]:
    for unit,X in [('municipalities',A.drop(columns='zone')),(zl,A.groupby('zone').sum(numeric_only=True))]:
        X=X[X.pop_start>0].copy(); X['cls']=pd.cut(X.pop_start,ED,labels=LB,right=False)
        for c,x in X.groupby('cls',observed=True):
            P=x.pop_start.sum()*yrs/100
            rows.append(dict(country=country,unit='municipalities' if unit=='municipalities' else 'commuting zones',cls=c,n=len(x),
              natural=(x.births.sum()-x.deaths.sum())/P,domestic=(x.dom_in.sum()-x.dom_out.sum())/P,international=(x.int_in.sum()-x.int_out.sum())/P,
              births=x.births.sum()/P,deaths=x.deaths.sum()/P,dom_in=x.dom_in.sum()/P,dom_out=x.dom_out.sum()/P))
R=pd.DataFrame(rows); R['sum']=R.natural+R.domestic+R.international
R.to_csv('master/components_by_size_italy_japan.csv',index=False)
pd.set_option('display.width',220); print(R.round(2).to_string())
