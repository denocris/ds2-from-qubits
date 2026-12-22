"""Intermediate Barnes factors (C.3) and contact-independent diagnostic (B.3).
Also reproduce the two distinct subtractions in Appendix D.1. All tests are exact.
"""
from fractions import Fraction as Q
from math import factorial as fac
from checks import rise,block,bare,project,spectrum,mellin

def unit(a,j,k,nu,m,q):
    # Evaluate the four Barnes gamma factors for (t+nu)_q. For integral
    # arguments use factorials directly, then normalize as in C.1--C.3.
    A,B,C,D=nu+q,-m,2+k-nu,a
    def gamma(x): return fac(x-1)
    result=Q(gamma(A+C)*gamma(A+D)*gamma(B+C)*gamma(B+D),gamma(A+B+C+D))
    result/=gamma(a)*fac(nu)**2*fac(k-nu)*fac(j-nu)*block(a,k,0)
    L=a+2
    P=Q(gamma(a+nu+q)*gamma(a-m),gamma(a)*gamma(L)*fac(nu)**2*fac(j-nu))
    P*=Q(rise(k+1-nu,1-m),k+1)
    P*=rise(k+2,q)
    P=P*(k+L-1) if q<m else P/rise(k+L,q-m)
    assert result==P,(a,j,k,nu,m,q)

def trajectory(a,n,m):
    r=min(n,m)
    return -8*(r+1)*(a+r)

def main():
    count=0
    for a in (2,3,7,20,21):
        for j in range(9):
            for k in range(j,13):
                for nu in range(j+1):
                    for m in range(2 if nu else 1):
                        for q in range(j+2):
                            unit(a,j,k,nu,m,q)
                            count+=1
    print('Barnes unit factors in (C.3):',count)
    count=0
    for a in (2,3,4,5,7,8,11,20,21,33,81):
        M,A,B=(project(a,2,d) for d in range(3))
        def diagnostic(x,y,z):
            return z-Q(a+1,a+3)*x+Q(3*a*a+4*a+4,a*(a+4))*y
        for mat in [A,B]:
            assert diagnostic(mat[0][0],mat[1][0],mat[1][1])==0
        # The pole part plus any linear combination of A and B therefore
        # gives the same residual from the spin-independent trajectory.
        assert diagnostic(M[0][0]-trajectory(a,0,0),M[1][0]-trajectory(a,1,0),
                          M[1][1]-trajectory(a,1,1))==Q(8*(a+2),a+3)
        for k in range(9):
            for j in range(k+1):
                vtr=sum(bare(a,k,n)*bare(a,j,m)*trajectory(a,n,m)
                        for n in range(k+1) for m in range(j+1))
                diff=sum(bare(a,k,s)*bare(a,j,s)*Q(8*(s+1)*(a+s),a+2*s+1)
                         for s in range(j+1))
                assert mellin(a,k,j)-vtr==diff
                if j==0:
                    assert vtr==-8*a
                    assert diff==Q(8*a,a+1)*bare(a,k,0)
                if k==j==1:
                    assert vtr+16*a==Q(16*a,a+2)
                count+=1
    print('Low-spin residual: both contact directions and pole part at 11 dimensions.')
    print('Projected trajectory subtractions:',count)
if __name__=='__main__':main()
