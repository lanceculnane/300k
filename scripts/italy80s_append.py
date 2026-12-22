import pandas as pd, numpy as np
from statsmodels.nonparametric.smoothers_lowess import lowess
D=pd.read_csv('clean/italy_comuni_1982_1991.csv',dtype={'code':str}); w=D.pivot(index='code',columns='year',values='pop'); out=[]
for a in range(1982,1987):
    b=a+5; g=((w[b]/w[a])**(1/5)-1)*100; lx=np.log10(w[a]); l=lowess(g,lx,frac=.3)
    idx=np.where((l[:-1,1]<0)&(l[1:,1]>=0))[0]; nat=((w[b].sum()/w[a].sum())**(1/5)-1)*100
    out.append(dict(period=f'{a}–{b}',mid=a+2.5,kind='abs',zero=10**l[idx[0],0] if len(idx) else np.nan,national=nat))
I=pd.read_csv('master/italy_moving_threshold.csv'); I=I[I.mid>=2000]
pd.concat([pd.DataFrame(out),I]).to_csv('master/italy_moving_threshold.csv',index=False); print('ok')
