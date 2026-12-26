import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, matplotlib.image as mpimg, textwrap, json
from matplotlib.backends.backend_pdf import PdfPages
secs=json.load(open('reports/chart_notes_v4.json'))
with PdfPages('reports/300k_rule_chart_book.pdf') as pdf:
    f=plt.figure(figsize=(11,8.5)); f.text(.06,.9,'The Rule of 300k: chart book v4',fontsize=22,weight='bold')
    f.text(.06,.86,'Post-peak focus. Japan, Korea, Italy, Russia. Preliminary, not peer-reviewed. Updated 21 Dec 2026.  P1 = look first.',fontsize=10.5,color='#666666')
    f.text(.06,.83,'Colors: Japan red · Korea yellow · Italy green · Russia blue (flag colors)',fontsize=10.5,color='#666666')
    y=.78; n=1
    for s in secs:
        f.text(.06,y,s['section'],fontsize=11,weight='bold'); y-=.03
        for it in s['items']:
            f.text(.08,y,f"P{it['p']}  ·  {it['title']}",fontsize=9.5); y-=.026
        y-=.01
    pdf.savefig(f); plt.close(f)
    for s in secs:
        f=plt.figure(figsize=(11,8.5)); f.text(.06,.5,s['section'],fontsize=20,weight='bold'); pdf.savefig(f); plt.close(f)
        for it in s['items']:
            f=plt.figure(figsize=(11,8.5))
            f.text(.04,.955,f"P{it['p']} · {it['title']}",fontsize=14,weight='bold')
            img=mpimg.imread('figs/'+it['file']); ax=f.add_axes([.04,.25,.92,.68]); ax.imshow(img); ax.axis('off')
            f.text(.04,.205,'\n'.join(textwrap.wrap(it['note'],150)),fontsize=9.5,va='top',linespacing=1.4)
            pdf.savefig(f); plt.close(f)
print('ok')
