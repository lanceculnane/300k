"""Shared access to the harmonized municipal panels (built by harmonize_units.py) and the one exclusion rule per country.
Every growth calculation in the paper goes through these functions so all figures use the same units and rules."""
import pandas as pd, numpy as np
def jp_wide():
    j=pd.read_csv('clean/japan_units.csv'); return j.pivot_table(index='code',columns='year',values='pop'), set(j.loc[j.fukushima_evac,'code'])
def jp_ok(w,a,b,fuku):
    """Japan unit usable from a to b: present and >0 at both ends; no 5-year census step inside [a,b] with a jump
    above +4%/yr (an absorption before 2010; later mergers are already folded in); Fukushima evacuation-order
    municipalities excluded from any window that includes 2010-2020."""
    ok=w[a].notna()&w[b].notna()&(w[a]>0)&(w[b]>0)
    yrs=[y for y in sorted(w.columns) if a<=y<=b]
    for s,t in zip(yrs[:-1],yrs[1:]):
        g=(w[t]/w[s])**(1/(t-s))-1; ok&=~(g>0.04).fillna(False)
    if b>2010: ok&=~w.index.isin(fuku)
    return ok
def kr_wide():
    k=pd.read_csv('clean/korea_units.csv',dtype={'code':str}); return k.pivot_table(index='code',columns='year',values='pop')
def kr_ok(w,a,b): return w[a].notna()&w[b].notna()&(w[a]>0)&(w[b]>0)
def it_wide():
    i=pd.read_csv('clean/italy_units.csv',dtype={'code':str}); return i.pivot_table(index='code',columns='year',values='pop')
def it_ok(w,a,b): return w[a].notna()&w[b].notna()&(w[a]>0)&(w[b]>0)
def ru_wide():
    r=pd.read_csv('clean/russia_units.csv'); r['year']=r.year.astype(int); return r.pivot_table(index='item',columns='year',values='pop',aggfunc='max')
def ru_ok(w,a,b): return w[a].notna()&w[b].notna()&(w[a]>0)&(w[b]>0)
