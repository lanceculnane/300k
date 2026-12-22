import re, pandas as pd, numpy as np
Y=[1897,1926,1939,1959,1970,1979,1989,2002,2010,2016,2021,2023,2024,2025]
rows=[]
for line in open('raw/russia/ru100k.wiki',encoding='utf8'):
    if not line.startswith('|') or '[[' not in line or '||' not in line: continue
    parts=[p.strip() for p in line.strip().lstrip('|').split('||')]
    # find city cell
    ci=[i for i,p in enumerate(parts) if '[[' in p]
    if not ci: continue
    i=ci[0]; name=re.search(r"\[\[([^\]|]+)",parts[i]).group(1)
    vals=parts[i+1:i+1+len(Y)]
    def num(v):
        v=re.sub(r'\{\{[^}]*\}\}|<[^>]+>','',v).replace(' ','').replace('\xa0','').replace(',','.')
        try: return float(v)*1000
        except: return np.nan
    if len(vals)<len(Y): continue
    r={'name_ru':name}; r.update({y:num(v) for y,v in zip(Y,vals)}); rows.append(r)
d=pd.DataFrame(rows).drop_duplicates('name_ru'); d.to_csv('clean/russia_100k_cities_census_1897_2025.csv',index=False)
print(len(d)); print(d.head(3).to_string()); print(d[[1989,2002,2010,2021]].notna().sum().to_dict())
