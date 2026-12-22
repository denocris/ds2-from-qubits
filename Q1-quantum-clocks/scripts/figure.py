"""Generate the manuscript figure. The R=0 value of the normalized signal is a limit."""
from clock import coeff
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.size':10,'font.family':'serif','mathtext.fontset':'stix','axes.spines.right':False,'axes.spines.top':False,'pdf.fonttype':42})
fig,(ax,ay)=plt.subplots(1,2,figsize=(7.1,2.52))
teal='#00635f';red='#b54a2d';navy='#26496b'
R=np.linspace(0,1.8,451)
x=R**2/(1+R**2);norm=8*np.sqrt(2*x)*(1-x)**2
ax.plot(R,norm,ls='--',color=navy,lw=1.6,label='Point limit')
def gains(D):
    return [np.polynomial.polynomial.polyval(x,[float(coeff(D,j,k)) for k in range(320)]) for j in [0,1]]
for D,c in [(4,red),(20,teal)]:
    g0,g1=gains(D)
    ax.plot(R,norm*(g1-g0),lw=1.8,color=c,label=r'$D='+str(D)+'$')
ax.set(xlim=(0,1.8),ylim=(0,3.8),xlabel=r'Orbit radius $R$',ylabel=r'$-\Delta\mathcal{A}_L$')
ax.legend(frameon=False,fontsize=9)
g0,g1=gains(20)
h,d=abs(g0+g1)/2,abs(g1-g0)/2
c=(np.sqrt(h*h+8*d*d)-h)/(4*d)
sep=2*(h+d*c)*np.sqrt(1-c*c);test=np.sqrt(2)*g1
ay.fill_between(R,sep,test,alpha=.09,color=teal,lw=0)
ay.plot(R,test,color=teal,lw=1.8,label=r'Test state $|\psi\rangle$')
ay.plot(R,sep,color=navy,ls='--',lw=1.6,label='Separable maximum')
ay.set(xlim=(0,1.8),ylim=(1.19,1.465),xlabel=r'Orbit radius $R$',ylabel=r'Normalized signal $S_{20}$')
ay.legend(frameon=False,loc='lower right',fontsize=9,handlelength=2,ncol=1,labelspacing=.14,borderpad=.05)
for a in (ax,ay):
    a.tick_params(direction="in")
    a.set_xticks([0,.5,1,1.5])
fig.subplots_adjust(left=.077,right=.982,top=.964,bottom=.22,wspace=.34)
fig.savefig('signals.pdf',metadata={'CreationDate':None})
