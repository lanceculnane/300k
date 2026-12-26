import pandas as pd, numpy as np, re
import sys; sys.path.insert(0,'scripts'); from units import *
# all unit harmonization and exclusion rules live in harmonize_units.py and units.py
wj,FUKU=jp_wide(); wi=it_wide(); wk=kr_wide(); r=ru_wide()
def mk(w,ok,y0,y1,idx='unit'):
    d=pd.DataFrame({'pop0':w.loc[ok,y0],'pop1':w.loc[ok,y1]}); d['y0']=y0; d['y1']=y1; d.index.name='unit'; return d.reset_index()
jp_window=lambda a,b: mk(wj,jp_ok(wj,a,b,FUKU),a,b)
it_window=lambda a,b: mk(wi,it_ok(wi,a,b),a,b)
kr_window=lambda a,b: mk(wk,kr_ok(wk,a,b),a,b)
ru_window=lambda a,b: mk(r,ru_ok(r,a,b),a,b)
wins=[]
for (c,fn,ws) in [('Japan',jp_window,[(2015,2020),(2010,2020),(2000,2020),(1980,2000),(1980,2020),(2005,2020)]),
                  ('Italy',it_window,[(2020,2025),(2015,2025),(2005,2025),(2002,2018),(2002,2025),(2014,2025)]),
                  ('Korea',kr_window,[(2020,2025),(2015,2025),(2010,2020),(2008,2025),(2010,2025),(2019,2025)]),
                  ('Russia',ru_window,[(2010,2021),(2002,2021),(1989,2010),(1989,2021),(1979,1989),(2021,2025)])]:
    for y0,y1 in ws:
        d=fn(y0,y1); d['country']=c; wins.append(d)
W=pd.concat(wins); W=W[(W.pop0>0)&(W.pop1>0)]
W['years']=(W.y1-W.y0).astype(float); W.loc[(W.country=='Russia')&(W.y0==2021)&(W.y1==2025),'years']=3.25; W['cagr']=(W.pop1/W.pop0)**(1/W.years)-1; W['pct_total']=W.pop1/W.pop0-1
W.to_csv('master/growth_windows_municipal.csv',index=False)
print(W.groupby(['country','y0','y1']).size().to_string())
