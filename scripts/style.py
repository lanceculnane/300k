import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
COL={'Japan':'#257de0','Korea':'#f2a600','Italy':'#00b894','Russia':'#e4572e','Combined':'#191919'}
MK={'Japan':'o','Italy':'s','Russia':'^','Korea':'D','Combined':'o'}
plt.rcParams.update({'font.size':10,'axes.edgecolor':'#bbbbbb','axes.labelcolor':'#666666','xtick.color':'#666666','ytick.color':'#666666',
 'axes.grid':True,'grid.color':'#e7e7e7','grid.linewidth':0.6,'axes.spines.top':False,'axes.spines.right':False,'lines.linewidth':2,
 'figure.dpi':130,'savefig.bbox':'tight','axes.titleweight':'bold','axes.titlesize':11,'legend.frameon':False})
EDGES=[0,1e3,2.5e3,5e3,1e4,2.5e4,5e4,1e5,2.5e5,5e5,1e6,3e6,1e9]
LAB=['<1k','1–2.5k','2.5–5k','5–10k','10–25k','25–50k','50–100k','100–250k','250–500k','500k–1M','1–3M','>3M']
