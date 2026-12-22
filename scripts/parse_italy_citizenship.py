"""Build clean/italy_citizenship_comuni_2002_2025.csv.gz from ISTAT 'Ricostruzione della popolazione per cittadinanza'
(raw/italy/Dati_RCS.zip, files Dati_cittadinanza_YYYY.csv). Italian citizens = citizenship code 100.
Output keeps all codes; analysis scripts filter to 6-character comune codes (aggregate rows for Italy/regions/provinces also present)."""
import zipfile, io, pandas as pd
z=zipfile.ZipFile('raw/italy/Dati_RCS.zip'); out=[]
for n in sorted(z.namelist()):
    if not n.startswith('Dati_cittadinanza_'): continue
    d=pd.read_csv(io.BytesIO(z.read(n)),sep=';',dtype={'Codice Istat':str,'Codice stato di cittadinanza':str})
    d['ita']=d['Codice stato di cittadinanza'].str.strip()=='100'
    g=d.groupby(['Codice Istat','Anno']).apply(lambda x: pd.Series({'foreign':x.loc[~x.ita,'Totale'].sum(),'italian':x.loc[x.ita,'Totale'].sum()}),include_groups=False).reset_index()
    out.append(g)
C=pd.concat(out).rename(columns={'Codice Istat':'code','Anno':'year'}); C['total']=C.foreign+C.italian
C[['code','foreign','italian','year','total']].to_csv('clean/italy_citizenship_comuni_2002_2025.csv.gz',index=False)
print(C.shape)
