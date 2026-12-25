"""Numerical comparison: contact integrals before shifts vs. subtracted exchange.
Double precision, absolute residuals at finite grids. Not error certificates.
"""
from scipy.special import loggamma
import numpy as np
from math import log
def test(a,z,h=.055,limit=16,moved=False):
    u,v=abs(z)**2,abs(1-z)**2
    def integral(t0,part):
        line=1j*np.arange(-int(limit/h),int(limit/h)+1)*h
        s=((-0.57,-0.23,-0.34)[part] if moved else -t0/2)+line[:,None]
        t=t0+line
        logW=(2*loggamma(-s)+2*loggamma(s+t)+loggamma(2-t)+loggamma(a-t)
              -loggamma(a)+s*log(u)+(t-2)*log(v))
        if part==0:
            amp=-8*a*s*(s+t)*(1/t+(a-1)/(2*(t-1)))-4*a*a
        if part==1:
            amp=-4*a*(a-2)/(3*(1-t))
        if part==2:
            w=(u-1)/v
            L2=(2*s+t+(t-a)*w)**2+(t-a)*(2*u/v-w*(1+w))
            amp=-4*a*(a+1)*(2-t)/3+L2*(4*a+a*(a+1)*(2-t)/3)
        return np.sum(amp*np.exp(logW))*(h/(2*np.pi))**2
    F0=-12-6*(1+u)/(1-u)*log(u)
    F1=-6*u/(1-u)*(2*log(u)/(1-u)**2+(1+u)/(u*(1-u)))
    restored=2*a/3*(F0/v**2+F1/v)
    if moved:
        return np.array([integral(1.64,0)+restored,integral(.59,1)+integral(.77,2)])
    return np.array([integral(1.43,0)+restored,integral(0.667,1)+integral(1.43,2)])
if __name__=='__main__':
    peak=0
    for a in [2,3,7,20,21]:
        for z in [.21+.12j,.31+.19j]:
            new=test(a,z,.041,20)
            diff=max(abs(new[0]-new[1]),max(abs(new-test(a,z))),max(abs(new-test(a,1/z,.041,20)/abs(z)**4)))
            print(a,z,'max residual %.3g'%diff)
            peak=max(diff,peak)
    print('max absolute discrepancy %.3g'%peak)
    assert peak<1e-7
    shifted=0
    for a in [2,2.5,7,20]:
        for z in [.21+.12j,-.25+.2j]:
            left=test(a,z,.032,20,True)
            orig=test(a,z,.041,20)
            scale=max(1.,abs(orig[0]))
            shifted=max(shifted,max(abs(orig-left))/scale,abs(left[0]-left[1])/scale)
    print("moved contours incl. t<1 on all contact lines, max scaled residual %.3g"%shifted)
    assert shifted<1e-7
