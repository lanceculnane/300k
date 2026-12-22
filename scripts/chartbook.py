import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, matplotlib.image as mpimg, textwrap, json, sys
from matplotlib.backends.backend_pdf import PdfPages
items=json.load(open('reports/chart_notes.json'))
with PdfPages('reports/100K_rule_chart_book.pdf') as pdf:
    f=plt.figure(figsize=(11,8.5)); f.text(.06,.86,'The 100K Rule — overnight chart book',fontsize=22,weight='bold')
    f.text(.06,.81,'Preliminary EDA, not peer-reviewed. Generated 12 Dec 2026. Charts ranked by importance (P1 = look first).',fontsize=11,color='#666666')
    y=.74
    for it in items:
        f.text(.06,y,f"P{it['p']}  ·  {it['title']}",fontsize=10.5,color='#191919'); y-=.033
    pdf.savefig(f); plt.close(f)
    for it in items:
        f=plt.figure(figsize=(11,8.5))
        f.text(.04,.955,f"P{it['p']} · {it['title']}",fontsize=14,weight='bold')
        img=mpimg.imread('figs/'+it['file']); h,w=img.shape[:2]
        ax=f.add_axes([.04,.25,.92,.68]); ax.imshow(img); ax.axis('off')
        f.text(.04,.205,'\n'.join(textwrap.wrap(it['note'],150)),fontsize=9.5,va='top',color='#191919',linespacing=1.4)
        pdf.savefig(f); plt.close(f)
print('ok')
