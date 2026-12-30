import csv,sys
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator
plt.rcParams.update({'font.family':['Liberation Sans','DejaVu Sans'],'font.size':9,'mathtext.fontset':'custom','mathtext.it':'Liberation Sans:italic','mathtext.rm':'Liberation Sans'})
R=['1.5','2','2.5','3','4']; V=[('GAPW_gbefore','GAPW, current CP2K master','#c0392b','s'),('GAPW_gslab','GAPW, this pull request','#e07b00','o'),('GPW_gbefore','GPW, current CP2K master (reference)','black','x')]
N={'GAPW_gbefore':'GAPW_master','GAPW_gslab':'GAPW_pull_request','GPW_gbefore':'GPW_master'}
T={(r['method'],r['cell'],r['calculation'],r['RI_AO_RATIO']):r for r in csv.DictReader(open('results.csv'))}
def read(k,s,v,r):
    x=T.get(({'COHSEX':'static_COHSEX'}.get(k,k),s,N[v],r))
    return (float(x['indirect band gap (eV)']),float(x['wall time (s)'])/60) if x else (None,None)
fig,ax=plt.subplots(2,3,figsize=(7.8,5.2),gridspec_kw={'width_ratios':[1,1,.8]})
for i,(k,name) in enumerate((('COHSEX','static COHSEX'),('G0W0','$G$₀$W$₀@PBE'))):
    for j,s in enumerate(('3x3','4x4')):
        a=ax[i,j]
        for v,l,c,m in V:
            p=[(float(r),read(k,s,v,r)[0]) for r in R]; p=[x for x in p if x[1] is not None]; print(k,s,v,p)
            if p: a.plot(*zip(*p),marker=m,color=c,label=l,lw=0 if m=='x' else 1.4,ms=7 if m=='x' else 6,mew=1.4 if m=='x' else 0,zorder=5 if m=='x' else 3)
        a.set_xlim(1.3,4.2); a.xaxis.set_major_locator(MultipleLocator(1)); a.set_xlabel('RI_AO_RATIO'); a.set_ylabel('Indirect band gap (eV)' if j==0 else '')
        a.set_ylim(1,4); a.yaxis.set_major_locator(MultipleLocator(1))
        a.set_title('(%s) MoS₂, %s cell: %s'%('abcd'[2*i+j] if 0 else 'abde'[2*i+j],s.replace('x','×'),name),loc='left',fontsize=9)
    a=ax[i,2]; n=0
    for q,s in enumerate(('3x3','4x4')):
        for w,(v,l,c,m) in enumerate(V):
            t=read(k,s,v,'3')[1]; print(k,s,v,'min',t)
            if t: a.bar(q+(w-1)*.26,t,.24,color=c)
    a.set_xticks([0,1]); a.set_xticklabels(['3×3','4×4']); a.set_xlabel('MoS₂ cell'); a.set_ylabel('Wall time (min)'); a.yaxis.set_major_locator(MultipleLocator(2)); a.set_ylim(0,8.5)
    a.set_title('(%s) %s'%('cf'[i],name),loc='left',fontsize=9)
for a in ax.flat: a.grid(True,color='0.85',lw=.5); a.set_axisbelow(True)
h,l=ax[0,0].get_legend_handles_labels(); fig.legend(h,l,loc='lower center',ncol=3,frameon=True,fancybox=False,edgecolor='black',facecolor='white',framealpha=1)
fig.tight_layout(rect=(0,.07,1,1)); fig.savefig(sys.argv[1],dpi=170)
