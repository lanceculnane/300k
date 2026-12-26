"""Plain-language supplementary charts: example towns (raw population) and size-class trajectories.
Same unit rules as build_panels.py: Japan merger steps (>4%/yr) excluded, wards dropped (Tokyo one unit);
Korea boundary jumps (>15%/yr) excluded; Italy fixed 2021 boundaries; Russia Wikidata towns + Rosstat 100k+ table."""
import pandas as pd, numpy as np, re, sys; sys.path.insert(0,'scripts'); from style import *
import pykakasi; from korean_romanizer.romanizer import Romanizer
_kk=pykakasi.kakasi()
def _jp(n):
    suf={'市':' (city)','町':' (town)','村':' (village)'}; t=suf.get(n[-1],''); base=n[:-1] if t else n
    if n=='特別区部': return 'Tokyo (23 wards)'
    return ''.join(x['hepburn'] for x in _kk.convert(base)).title()+t
def _kr(n):
    n=n.split()[-1]; suf={'시':' (city)','군':' (county)','구':' (district)'}; t=suf.get(n[-1],''); base=n[:-1] if t else n
    for full,eng in {'특별시':'','광역시':'','특별자치시':''}.items(): base=base.replace(full,eng)
    return Romanizer(base).romanize().title()+t
_RU=dict(zip('абвгдеёжзийклмнопрстуфхцчшщъыьэюя',['a','b','v','g','d','e','e','zh','z','i','y','k','l','m','n','o','p','r','s','t','u','f','kh','ts','ch','sh','shch','','y','','e','yu','ya']))
def _ru(n):
    n=re.sub(r'\s*\(.*\)','',str(n)); out=''.join((_RU.get(ch.lower(),ch).capitalize() if ch.isupper() else _RU.get(ch,ch)) for ch in n); return out
ROM={'Japan':_jp,'Korea':_kr,'Italy':lambda n:n,'Russia':_ru}
# ---- build wide tables (unit x year) with names ----
import sys; sys.path.insert(0,'scripts'); from units import *
wj,FUKU=jp_wide(); nj=pd.read_csv('clean/japan_units.csv').groupby('code').name.last()
J=wj.loc[jp_ok(wj,2000,2020,FUKU),[2000,2005,2010,2015,2020]].dropna()
wk=kr_wide(); nk=pd.read_csv('clean/korea_units.csv',dtype={'code':str}).groupby('code').name.last()
K=wk.loc[kr_ok(wk,2008,2025),list(range(2008,2026))].dropna()
I=it_wide()[list(range(2005,2026))].dropna(); ni=pd.read_csv('clean/italy_units.csv',dtype={'code':str}).groupby('code').name.last()
R=ru_wide()[[2002,2010,2021]].dropna(); R=R[R[2002]>0]
rw=pd.read_csv('clean/russia_wikidata_pop_union.csv'); runame=rw.groupby('item').ru.first().fillna('').str.replace(r'^(городское поселение|город|городской округ)\s+','',regex=True)
nr=pd.concat([runame,pd.Series([i.replace('RU100K:','') for i in R.index if str(i).startswith('RU100K:')],index=[i for i in R.index if str(i).startswith('RU100K:')])])
D={'Japan':(J,nj,'census'),'Korea':(K,nk,'resident registration'),'Italy':(I,ni,'ISTAT, 2021 boundaries'),'Russia':(R,nr,'census')}
ED=[0,5e3,3e4,1e5,3e5,1e12]; LB=['under 5k','5k–30k','30k–100k','100k–300k','300k and over']
SZ=['#d9cdee','#b29ddb','#8a6cc4','#5a3a9a','#2a1257']   # small = light ... large = dark
rows=[]; ex=[]
for c,(W,N,src) in D.items():
    y0=W.columns[0]; idx=W.div(W[y0],axis=0)*100; bk=pd.cut(W[y0],ED,labels=LB,right=False)
    for lab in LB:
        m=bk==lab
        if m.sum()==0: continue
        med=idx[m].median()
        for yr,v in med.items(): rows.append(dict(country=c,bucket=lab,year=yr,years_since_start=yr-y0,median_index=v,n=int(m.sum())))
        last=idx.loc[m,W.columns[-1]]; u=(last-med.iloc[-1]).abs().idxmin()   # the town closest to its class median
        ex.append(dict(country=c,bucket=lab,unit=u,name=N.get(u,u),name_en=ROM[c](N.get(u,u)),n=int(m.sum()),pct=last[u]-100,**{str(y):W.loc[u,y] for y in W.columns}))
T=pd.DataFrame(rows); T.to_csv('master/supp_size_class_trajectories.csv',index=False); E=pd.DataFrame(ex); E.to_csv('master/supp_example_towns.csv',index=False)
print(E[['country','bucket','name','name_en','n','pct']].round(1).to_string())
# ---- S12: example towns, raw population, y from 0 ----
fig,axs=plt.subplots(4,5,figsize=(16,12.5))
for i,c in enumerate(D):
    W=D[c][0]; yrs=list(W.columns)
    for jx,lab in enumerate(LB):
        ax=axs[i,jx]; e=E[(E.country==c)&(E.bucket==lab)]
        if jx==0: ax.text(-0.42,0.5,c,transform=ax.transAxes,fontsize=13,fontweight='bold',rotation=90,va='center',color=COL[c])
        if i==0: ax.set_title(lab,fontsize=11.5,pad=10)
        if e.empty: ax.axis('off'); ax.text(.5,.5,'no units\nthis small',ha='center',va='center',fontsize=9,color='#888888',transform=ax.transAxes); continue
        e=e.iloc[0]; v=[e[str(y)] for y in yrs]
        ax.fill_between(yrs,v,color=COL[c],alpha=.18,lw=0); ax.plot(yrs,v,color=COL[c],lw=2.4,marker=MK[c],ms=4)
        ax.set_ylim(0,max(v)*1.25); ax.set_xlim(yrs[0],yrs[-1]); ax.set_xticks([yrs[0],yrs[-1]])
        ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x,_: f'{x/1e6:.1f}M' if x>=1e6 else (f'{x/1e3:.0f}k' if x>=1e4 else (f'{x/1e3:.1f}k' if x>=1e3 else f'{x:.0f}'))))
        ax.text(.05,.22,f"{e['name_en']}",transform=ax.transAxes,fontsize=9.5,va='bottom',fontweight='bold')
        ax.text(.05,.08,f"{e.pct:+.0f}% in {yrs[-1]-yrs[0]} yrs".replace('-','−'),transform=ax.transAxes,fontsize=11,va='bottom',fontweight='bold',color='#191919')
        ax.tick_params(labelsize=8.5)
fig.suptitle('Typical towns by size: population over the last ~20 years (y-axis starts at zero)',x=.01,ha='left',fontsize=13,fontweight='bold')
fig.text(.01,.955,'Each panel is the real place whose change is closest to the median of its size class (classes by population at the start). Not hand-picked.',fontsize=9.5,color='#666666')
fig.tight_layout(rect=(0.02,0,1,0.95)); fig.savefig('figs/S12_example_towns_raw.png',dpi=170); plt.close()
# ---- S13: one chart per country, median index by size class ----
fig,axs=plt.subplots(2,2,figsize=(14,9.5),sharey=True)
for ax,c in zip(axs.flat,D):
    W=D[c][0]
    labs=[]
    for lab,col in zip(LB,SZ):
        t=T[(T.country==c)&(T.bucket==lab)]
        if t.empty: continue
        ax.plot(t.year,t.median_index,color=col,lw=2.6,marker='o' if c in('Japan','Russia') else None,ms=4)
        labs.append([t.median_index.iloc[-1],t.median_index.iloc[-1],f'{lab} ({t.median_index.iloc[-1]-100:+.0f}%)'.replace('-','−'),t.year.iloc[-1]])
    labs.sort(key=lambda z:-z[0])
    for q in range(1,len(labs)):
        if labs[q-1][1]-labs[q][1]<1.9: labs[q][1]=labs[q-1][1]-1.9
    for v,yv,txt,xe in labs: ax.text(xe+0.4,yv,txt,fontsize=8.5,va='center')
    ax.axhline(100,color='#191919',lw=.9); ax.set_xlim(W.columns[0],W.columns[-1]+7)
    ax.set_title(f'{c}, {W.columns[0]}–{W.columns[-1]}\n',loc='left',fontsize=11.5,color='#191919'); ax.text(0,1.015,f'{D[c][2]} · n = {len(W):,} places',transform=ax.transAxes,fontsize=8.5,color='#666666',va='bottom')
for ax in axs[:,0]: ax.set_ylabel('Typical place (median), start = 100')
fig.suptitle('The smaller the place, the faster it shrinks',x=.01,ha='left',fontsize=13,fontweight='bold')
fig.tight_layout(rect=(0,0,1,0.97)); fig.savefig('figs/S13_size_class_trajectories_by_country.png',dpi=170); plt.close()
# ---- S14: all four combined (average of country medians, years since start; linear interpolation between census years) ----
G=[]
for c in D:
    for lab in LB:
        t=T[(T.country==c)&(T.bucket==lab)]
        if t.empty: continue
        xs=np.arange(0,18); G.append(pd.DataFrame(dict(country=c,bucket=lab,t=xs,v=np.interp(xs,t.years_since_start,t.median_index))))
G=pd.concat(G); C=G.groupby(['bucket','t']).agg(v=('v','mean'),k=('country','nunique')).reset_index(); C.to_csv('master/supp_size_class_combined.csv',index=False)
fig,ax=plt.subplots(figsize=(11,6.4))
for lab,col in zip(LB,SZ):
    t=C[C.bucket==lab]; ax.plot(t.t,t.v,color=col,lw=3.2)
    k=t.k.iloc[0]; ax.text(17.3,t.v.iloc[-1],f'{lab}: {t.v.iloc[-1]-100:+.0f}%'.replace('-','−')+('' if k==4 else f'  ({k} countries)'),fontsize=10,va='center')
ax.axhline(100,color='#191919',lw=.9); ax.set_xlim(0,22.5); ax.set_xticks(range(0,18,2))
ax.set_xlabel('Years since start (Japan & Italy from 2000/2005, Korea 2008, Russia 2002)'); ax.set_ylabel('Typical place (median), start = 100')
ax.set_title('All four countries: typical place by size class over 17 years\n',loc='left',fontsize=12)
ax.text(0,1.015,'Average of the four country medians (Japan, Korea, Italy, Russia); census years linearly interpolated',transform=ax.transAxes,fontsize=8.5,color='#666666')
fig.tight_layout(); fig.savefig('figs/S14_size_class_trajectories_combined.png',dpi=170); plt.close(); print('ok')
