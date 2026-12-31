"""Static preview of public-data analytics; not an Amazon screenshot."""
import os,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
os.environ.setdefault('MPLCONFIGDIR','/tmp/kdp_public_mpl')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
m=json.loads((ROOT/'analysis/results.json').read_text());s=m['sample'];t=m['tracker_reported']
navy='#183442';teal='#087E84';orange='#B55A33';bg='#F1F5F5';gray='#557078'
fig=plt.figure(figsize=(14,8.5),dpi=120,facecolor=bg)
fig.text(.05,.945,'VINAYAK SINGH • PUBLIC CATALOG SNAPSHOT',fontsize=22,fontweight='bold',color=navy)
fig.text(.05,.908,'Historical third-party report • Dec 23, 2026 • Descriptive analysis only',fontsize=11,color=gray)
for i,(label,val,detail) in enumerate([('TRACKED BOOKS','109','Tracker-reported count'),('ON LISTS • LAST 30D','38','Reported; not sales'),('REPORTED MEDIAN PRICE','$2.99','Middle 50%: $0.99–$3.99'),('DISPLAYED TITLE SAMPLE','10','Rank-selected; not random')]):
 ax=fig.add_axes([.05+i*.232,.76,.22,.12]);ax.set_facecolor('#E2EBEC');ax.set_xticks([]);ax.set_yticks([]);[sp.set_visible(False) for sp in ax.spines.values()]
 ax.text(.06,.74,label,transform=ax.transAxes,fontsize=10,fontweight='bold',color=gray)
 ax.text(.06,.35,val,transform=ax.transAxes,fontsize=24,fontweight='bold',color=navy)
 ax.text(.06,.1,detail,transform=ax.transAxes,fontsize=9,color=gray)
def style(ax,title):
 ax.set_facecolor('white');ax.set_title(title,loc='left',fontsize=13,fontweight='bold',color=navy,pad=12)
 ax.grid(axis='y',alpha=.16);ax.set_axisbelow(True);ax.spines[['right','top']].set_visible(False);ax.tick_params(colors=gray,labelsize=10)
price=fig.add_axes([.07,.40,.39,.29]);style(price,'Displayed sample • price tiers')
names=list(s['price_tiers']);vals=list(s['price_tiers'].values());b=price.bar(['Free',*[f'${n}' for n in names[1:]]],vals,color=[orange]+[teal]*4)
price.bar_label(b,padding=3,fontsize=11,color=navy);price.set_ylim(0,6.4);price.set_yticks(range(7));price.set_ylabel('Sample rows',color=gray)
cat=fig.add_axes([.61,.40,.32,.29]);style(cat,'Reported category labels • overlapping')
names=list(m['overlapping_category_counts']);vals=list(m['overlapping_category_counts'].values())
b=cat.barh(names,vals,color=teal);cat.invert_yaxis();cat.bar_label(b,padding=3,fontsize=10,color=navy);cat.set_xlim(0,40);cat.grid(False)
# Separate data completeness strip, not rankings or quality.
bx=fig.add_axes([.05,.14,.90,.17]);bx.set_facecolor('#FFFFFF');bx.set_xticks([]);bx.set_yticks([]);[sp.set_visible(False) for sp in bx.spines.values()]
bx.text(.025,.76,'MISSINGNESS CHECK',fontsize=12,fontweight='bold',color=navy,transform=bx.transAxes)
bx.text(.025,.46,'Review count / rating displayed',fontsize=11,color=gray,transform=bx.transAxes)
bx.text(.025,.16,'2 observed • 8 missing (not zero)',fontsize=12,fontweight='bold',color=navy,transform=bx.transAxes)
for i in range(10):
 color=teal if i<2 else '#D7E1E2'
 bx.add_patch(plt.Rectangle((.40+i*.048,.35),.04,.33,transform=bx.transAxes,facecolor=color,edgecolor='none'))
bx.text(.91,.50,'10 rows',fontsize=11,color=gray,transform=bx.transAxes,ha='center')
fig.text(.05,.075,'Source: KDPTop historical author tracker (Dec 23, 2026). Amazon storefront link was third-party reported; direct Amazon verification blocked.',fontsize=9,color=gray)
fig.text(.05,.048,'No sales, royalties, current ranks, official catalog totals, or unique category market shares are inferred.',fontsize=9,fontweight='bold',color=gray)
fig.savefig(ROOT/'images/public_catalog_snapshot.png',facecolor=bg);plt.close(fig)
