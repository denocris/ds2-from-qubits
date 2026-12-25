"""Rational enclosures of the sharp margin. The only rounding uses integer square roots."""
from fractions import Fraction as Q
from math import isqrt
from clock import series

def sqrt_bounds(x):
    assert x>=0
    s=10**36
    r=isqrt(x.numerator*s*s//x.denominator)
    return Q(r,s),Q(r+1,s)

def check(xi):
    values=[series(20,j,Q(1,5),xi) for j in [0,1]]
    (a,b),(e,f)=[(v-t,v+t) for v,t in values]
    assert 0<a<=b<e<=f
    h,H=(a+e)/2,(b+f)/2
    d,D=(e-b)/2,(f-a)/2
    cmin=2*d/(sqrt_bounds(H*H+8*D*D)[1]+H)
    cmax=2*D/(sqrt_bounds(h*h+8*d*d)[0]+h)
    assert 0<cmin<cmax<1
    smin=2*(h+d*cmin)*sqrt_bounds(1-cmax**2)[0]
    smax=2*(H+D*cmax)*sqrt_bounds(1-cmin**2)[1]
    testmin=sqrt_bounds(Q(2))[0]*e
    testmax=sqrt_bounds(Q(2))[1]*f
    assert testmin-smax>Q('0.11225')
    if xi==0:
        assert Q('1.29360968715')<smin<smax<Q('1.29360968725')
        assert Q('1.40643173565')<testmin<testmax<Q('1.40643173575')
    def decimal_floor(x): return (x*10**12).__floor__()/10**12
    print('xi',xi,'margin strictly above','%.12f'%decimal_floor(testmin-smax))
if __name__=='__main__':
    for xi in [-1,0,1]:check(xi)
