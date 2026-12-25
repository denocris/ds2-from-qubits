"""Reproduce the bulk, Mellin, global-block, contact and phase checks. Python >=3.10."""
from fractions import Fraction as Q
from math import comb, factorial as fac, prod
from functools import cache

@cache
def rise(a,k):
    return prod(range(a,a+k))

@cache
def block(a,k,n):
    if k<n: return Q(0)
    return Q(rise(n+2,k-n)**2,fac(k-n)*rise(a+2+2*n,k-n))

@cache
def p(a,n):
    return Q(rise(2,n)*rise(a,n),fac(n)*rise(a+1+n,n))

def spectrum(a,n,m):
    r=min(n,m)
    return -8*(r+1)*(a+r)*(1-Q(int(n==m),a+2*r+1))

@cache
def bare(a,k,n):
    return p(a,n)*block(a,k,n)/(k+1)

def rest(a,k,j):
    return sum(bare(a,k,n)*bare(a,j,m)*spectrum(a,n,m)
               for n in range(k+1) for m in range(j+1))

@cache
def log_moment(a,d,b,e,nu):
    # Polynomial weight (t)_nu^2 (2-t)_b (2-t)_e times the three
    # Mellin structures. Evaluate on t=0,-1,... after removing the t=1 pole.
    def poly(t):
        return rise(t,nu)**2*rise(2-t,b)*rise(2-t,e)
    pole=-4*a*(a-1)*nu*(nu+1)*poly(1)
    def value(t):
        pt=poly(t)
        if d==1: return Q(pt)
        if d==2: return Q(t*pt)
        # At t=0 the zero in (t)_nu^2 cancels 1/t for nu >= 1.
        return (Q(-8*a*nu*(nu+t)*pt,t) if t else 0)+Q(-4*a*(a-1)*nu*(nu+t)*pt-pole,t-1)
    # Newton forward differences of F(-i), (t)_h coefficient = (-1)^h delta^h/h!
    y=[value(-i) for i in range(2*nu+b+e+2)]
    ans=Q(pole,a*(a-1)) if d==0 else Q(0)
    for h in range(len(y)):
        ans+=y[0]*(-1)**h*Q(rise(2,h)*rise(a,h),fac(h)*a*(a+1)*rise(a+2,h))
        y=[v-u for u,v in zip(y,y[1:])]
    return ans/(fac(nu)**2*fac(b)*fac(e))

@cache
def entry(a,k,j,d):
    if k<j: return entry(a,j,k,d)
    # H coefficients. d=0 includes restored Ward terms, d=1,2 are pure contacts.
    return (-4*a*(k+1)*(j+1)**2 if d==0 else 0)-sum(
        log_moment(a,d,k-nu,j-nu,nu) for nu in range(j+1))

def mellin(a,k,j,delta=0,B=0):
    return 2*(entry(a,k,j,0)+(delta-4*a*a)*entry(a,k,j,1)
              +(B*entry(a,k,j,2) if B else 0))/((k+1)*(j+1))

def project(a,N,d):
    mat=[[entry(a,i,j,d) for j in range(N)] for i in range(N)]
    for _ in range(2):
        for i in range(N):
            for j in range(N):
                mat[i][j]-=sum(block(a,i,n)*mat[n][j] for n in range(i))
        mat=list(map(list,zip(*mat)))
    return [[2*mat[i][j]/(p(a,i)*p(a,j)) for j in range(N)] for i in range(N)]

def weights(D,j):
    r=j+3
    return [(-1)**(r-k)*comb(r,k)*Q(rise(2+k,r-k)*rise(D+1+r,k),rise(D,r))
            for k in range(r+1)]

def radial(a,k,j):
    # Static metric of a clock ground state. Variable w = r^2/(1+r^2).
    # Wavefunction w^(l/2) (1-w) sum_i c_i w^i, up to normalization.
    n,l=min(k,j),abs(k-j)
    E=k+j+2
    c=[Q(rise(-n,i)*rise(n+l+2,i),fac(i)*rise(l+1,i)) for i in range(n+1)]
    def beta(t,b):
        return Q(fac(t)*fac(b),fac(t+b+1)) # integral w^t(1-w)^b
    norm=total=0
    for i,ci in enumerate(c):
        for h,ch in enumerate(c):
            t=l+i+h
            norm+=ci*ch*beta(t,1)
            for u,scale in [(1,2),(a,-1)]:
                # 4 w (dpsi/dw)^2 and E^2 psi^2/(1-w)
                total+=ci*ch*scale*((l+2*i)*(l+2*h)*beta(t-1,u+2) if t else 0)
                total+=ci*ch*scale*((E**2-4*t)*beta(t,u+1)+4*beta(t+1,u))
            if l: total+=ci*ch*l*l*beta(t-1,a+1)
    return -4*a*total/(2*E*norm)

def main():
    counts=[0]*4
    for a in [2,3,4,5,8,11,20,21,33,81]:
        mats=[project(a,13,d) for d in range(3)]
        for n in range(13):
            assert sum(bare(a,n,i) for i in range(n+1))==1
            for m in range(13):
                assert mats[0][n][m]-4*a*a*mats[1][n][m]==spectrum(a,n,m)
                counts[0]+=1
                assert mats[1][n][m]==Q(-2*int(n==m),a*(a+2*n+1))
                if abs(n-m)>1: assert mats[2][n][m]==0
                counts[1]+=2
        for d in [1,2]:
            mat=mats[d]
            assert mat[0][0]==Q(-2,a*(a+1))*(1 if d==1 else Q(2*a,a+2))
            assert mat[1][0]==Q(-4*(d==2),(a+1)*(a+2)*(a+3))
            assert mat[1][1]==Q(a+1,a+3)*mat[0][0]-Q(3*a*a+4*a+4,a*(a+4))*mat[1][0]
    for a in [2,3,5,8,20,21]:
        for k in range(9):
            for j in range(k+1):
                assert radial(a,k,j)==mellin(a,k,j)==rest(a,k,j),(a,k,j)
                counts[2]+=1
    for D in [2,3,8,13,20,21,55,80]:
        for j in range(7):
            w=weights(D,j)
            assert sum(w)==1
            for t in range(D+2,D+5+j):
                assert sum(x*Q(rise(2,k),rise(t,k)) for k,x in enumerate(w))==0
            for c,b in [((0,0),(0,0)),((2,0),(-7,1)),((5,11),(3,-19)),((Q(7,3),Q(-1,5)),(Q(5,2),Q(8,3)))]:
                assert sum(x*(mellin(D+1,k,j,*b)-mellin(D,k,j,*c)) for k,x in enumerate(w))==-8*(j+1)
                counts[3]+=1
    print('Exact checks (projected Einstein entries, contact entries in support test, radial integrals, weighted phases)',counts)
    print('D=20, j=0 weights',*[str(x) for x in weights(20,0)])
if __name__=='__main__': main()
