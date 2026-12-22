"""Rational series certificates for the two gains, sharp witness and signed contrasts."""
from checks import Q, bare, spectrum, mellin, project
from functools import cache
import mpmath as mp
mp.mp.dps=48
def real(q):return mp.mpf(q.numerator)/q.denominator
def fmt(x):return mp.nstr(x,17)
@cache
def gam(a,n,m,xi):
    v=spectrum(a,n,m)
    if xi==0 or abs(n-m)>1:return v
    # In the two columns use a direct triangular decomposition of rest data.
    return v+xi*shift(a,n,m)
@cache
def shift(a,n,m):
    return a*a*(project(a,3,2)[n][m]-Q(2*a,a+1)*project(a,3,1)[n][m])
@cache
def v(a,k,j,xi):
    # Appendix C: for n>j+1 the contact corrections vanish, and the
    # Einstein value depends only on m. The Casimir sum supplies the baseline.
    assert 0<=j<=1
    ans=Q(-8*a*(j+1))
    for m in range(j+1):
        for n in range(min(k,j+1)+1):
            ans+=bare(a,k,n)*bare(a,j,m)*(gam(a,n,m,xi)+8*(m+1)*(a+m))
    return ans
@cache
def coeff(D,j,k,xi=0):
    def f(i):return v(D+1,i,j,xi)-v(D,i,j,xi)
    return (k+1)*(k+2)*(f(k)-f(k+1))/16
def series(D,j,x,xi=0,N=160):
    r=Q(0)
    for k in reversed(range(N)):
        r=x*r+coeff(D,j,k,xi)
    def bound(a):
        return max(abs(gam(a,n,m,xi)) for n in range(4) for m in range(j+1))
    tail=(bound(D)+bound(D+1))*x**N/8*((N+1)*(N+2)/(1-x)+
            (2*N+3)*x/(1-x)**2+x*(1+x)/(1-x)**3)
    return r,tail
def sharp(g0,g1):
    h,d=abs((g1+g0)/2),abs((g1-g0)/2)
    c=(mp.sqrt(h*h+8*d*d)-h)/(4*d) if d else mp.mpf(0)
    return 2*(h+d*c)*mp.sqrt(1-c*c),(1+c)/2
def run():
    count=0
    for a in [2,3,4,5,20,21]:
        for xi in [0,1,-1]:
            for j in [0,1]:
                for k in range(161 if a in (20,21) else 12):
                    assert v(a,k,j,xi)==mellin(a,k,j,-Q(2*a**3,a+1)*xi,xi*a*a)
                    count+=1
    print(count,'rest entries agree with Mellin')
    for xi in [0,1,-1]:
        pairs=[series(20,j,Q(1,5),xi) for j in [0,1]]
        g0,g1=[real(y) for y,t in pairs]
        h=max(t for y,t in pairs)
        sharpval,u=sharp(g0,g1)
        graph=-8*mp.sqrt(mp.mpf(2)/5)*mp.mpf('0.64')*(g1-g0)
        if xi==0:
            base=graph
            largest=mp.sqrt(2*(g0*g0+g1*g1))
            print('quantum maximum, difference from test',fmt(largest),fmt(largest-mp.sqrt(2)*g1))
        print('xi',xi,'g0 g1 tail<=',fmt(g0),fmt(g1),fmt(real(h)))
        print('sharp, u, old bound, test, graph, % change',*[fmt(w) for w in
              [sharpval,u,2*abs(g0)+3*mp.sqrt(3)/4*(g1-g0),mp.sqrt(2)*g1,graph,100*(graph/base-1)]])
    print('root bracket in R')
    for i,rs in enumerate(['1.06709578875','1.06709578876']):
        R=Q(rs)
        x=R*R/(1+R*R)
        g,h=series(20,0,x)
        assert (-1)**i*g>h
        print(rs,fmt(real(g)),fmt(real(h)))
    for D in [4,20]:
        for xi in [0,1]:
            print('plot',D,xi,'max gain tail',fmt(real(max(series(D,j,Q(81,106),xi,320)[1] for j in (0,1)))))
if __name__=='__main__':run()
