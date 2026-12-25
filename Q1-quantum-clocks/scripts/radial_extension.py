"""Appendix D. Evaluate the radial bilinear as sums over pairs of monomials.
The bulk calculation in this file uses neither Mellin residues nor a spectrum.
All entries are exact fractions. B and a denote the two external dimensions.
"""
from functools import cache
from fractions import Fraction as Q
from math import factorial, prod

@cache
def rf(x,n):
    return prod(x+i for i in range(n))

@cache
def beta(i,b):
    # integral w^(i-1) (1-w)^(b-1) dw. i is a positive integer.
    assert i>=1 and b>0
    return Q(factorial(i-1),rf(b,i))

def bulk(B,a,k,j):
    n,l=min(k,j),abs(k-j)
    E=B+k+j
    c=[Q(rf(-n,i)*rf(n+l+B,i),factorial(i)*rf(l+1,i)) for i in range(n+1)]
    norm=cone=overlap=Q(0)
    # All three integrals have a common 1/2 from r dr = dw/(2 y^2).
    for i,ci in enumerate(c):
        for h,ch in enumerate(c):
            z=ci*ch
            t=l+i+h
            norm+=z*beta(t+1,B)
            def kinetic(u):
                grad=((l+2*i)*(l+2*h)*beta(t,B+u+1) if t else 0)
                grad+=B**2*beta(t+2,B+u-1)-2*B*t*beta(t+1,B+u)
                return grad+E**2*beta(t+1,B+u)
            cone+=z*2*kinetic(1)
            overlap+=z*(-kinetic(a)+B*(B-2)*beta(t+1,B+a-1)
                        +(l*l*beta(t,B+a) if l else 0))
    factor=-2*a/(E*norm)
    return factor*cone, factor*overlap

@cache
def prob(B,a,k,n):
    p=Q(rf(B,n)*rf(a,n),factorial(n)*rf(a+B+n-1,n))
    coefficient=Q(rf(B+n,k-n)**2,rf(B+a+2*n,k-n)*factorial(k-n))
    return p*coefficient*Q(factorial(k),rf(B,k))

def extract(B,a,N):
    data={}
    for k in range(N+1):
        assert sum(prob(B,a,k,n) for n in range(k+1))==1
        for j in range(N+1):
            cone,overlap=bulk(B,a,k,j)
            assert cone==-4*a*(B+2*min(k,j))
            if j==0:
                assert overlap==4*a*B*prob(B,a,k,0)/(B+a-1)
            if B==2 and k==j==1:
                trajectory=-8*a-8*(a+2)*prob(B,a,1,1)**2
                assert trajectory-cone==16*a/(a+2)
            v=cone+overlap
            lower=sum(prob(B,a,k,n)*prob(B,a,j,m)*data[n,m]
                      for n in range(k+1) for m in range(j+1) if (n,m)!=(k,j))
            data[k,j]=(v-lower)/(prob(B,a,k,k)*prob(B,a,j,j))
    return data

def prediction(B,a,n,m):
    r=min(n,m)
    return -8*(B*a/2+r*(B+a+r-1))*(1-Q(int(n==m),B+a+2*r-1))

def check():
    # Eight dimensions, including two distinct nonintegers, in each direction.
    dims=list(map(Q,[2,3,4,5,7,9,'5/2','17/3']))
    N=6
    matrices={}
    count=0
    for B in dims:
        for a in dims:
            values=extract(B,a,N)
            for (n,m),v in values.items():
                assert v==prediction(B,a,n,m),(B,a,n,m,v)
                count+=1
            matrices[B,a]=values
    assert all(v==matrices[a,B] for (B,a),v in matrices.items())
    print('Ordered dimension pairs:',len(matrices),'levels 0 through',N)
    print('Exact matches:',count,'including',len(matrices)*N*N,'with min(n,m) > 0')
    print('Conical part, lowest-family overlap, projection and interchange verified on this grid.')
if __name__=='__main__': check()
