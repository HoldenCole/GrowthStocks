"""Shared matplotlib style (validated colour order; series colours never used for text)."""
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
C=['#257de0','#f47230','#00b894','#f2a600','#ee7fac','#008a17','#6a4ce2','#ec4647']; INK='#191919'; MUTE='#666666'; GRID='#e6e6e6'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'axes.edgecolor':'#bbbbbb','axes.labelcolor':MUTE,'xtick.color':MUTE,'ytick.color':MUTE,'text.color':INK,'axes.spines.top':False,'axes.spines.right':False,'axes.grid':True,'grid.color':GRID,'grid.linewidth':.6,'axes.axisbelow':True,'figure.dpi':150,'savefig.bbox':'tight','axes.titlesize':10.5,'axes.titleweight':'bold','axes.titlelocation':'left','legend.frameon':False,'lines.linewidth':1.6})
CASE={'Bear':C[1],'Base':C[0],'Bull':C[2]}
