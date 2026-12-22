"""Algebraic checks. No analytic continuation or contour identities are assumed proved by code."""
import sympy as S
a,s,t,y,r,u=S.symbols('a s t y r u',positive=True)
def same(x,y): assert S.factor(x-y)==0,S.factor(x-y)
# Static Einstein solution and radial gauge change.
Y=1/(1+r*r)
same(S.diff(2*(1-Y),r),4*r*Y**2)
same(S.diff(8*Y**2,r),-32*r*Y**3)
xi=8*r*Y/3
time=-16*Y+2*r*Y*xi
rr=16*Y*(1-Y)+2*S.diff(xi,r)-2*r*Y*xi
ang=2*xi/r
same(rr,ang)
same(ang,16*Y/3)
same(ang-time,16*Y+16*Y**2/3)
kin=(time+rr+ang)/2-ang
same(kin,-16*Y/3-8*Y**2/3)
same(S.diff(r/Y*S.diff(kin,r),r)/(2*r),64*Y**3/3)
# Contour translation on the meromorphic part.
def L(f):
    return S.factor((2*s+t)*f+(s**2*f.subs({s:s-1,t:t+1}, simultaneous=True)-(s+t)**2*f.subs(t,t+1))/(t-1))
m1=1/(4*(1-t));m2=a/4;m3=a*(a+1)*(2-t)/16
P=16*m2+S.Rational(16,3)*m3
U=-S.Rational(16,3)*a*(a-2)*m1-S.Rational(64,3)*m3
M=U+L(L(P))
same(L(P),2*a*(2*s+t)*((a+1)*(t-1)-6)/(3*(t-1)))
same(M,-8*a*s*(s+t)*(1/t+(a-1)/(2*(t-1)))-4*a*a)
same(S.limit((t-1)*L(P),t,1),-4*a*(2*s+1))
same(S.limit((t-1)*M,t,1),-4*a*(a-1)*s*(s+1))
# Start at Perlmutter (4.12)-(4.13), keeping the published variables.
S0,T0,G=S.symbols('S0 T0 G',positive=True)
def published_residue(m):
    return -3*S0*(2*m+S0)/(2*S.factorial(m)*S.rf(2,m)*S.gamma(2-m)*S.gamma(a-m))
# Delta_1=2, Delta_3=a. The reciprocal Gamma(2-m) kills every m>=2.
for m0 in range(2,8):
    assert (1/S.gamma(2-m0)) == 0
cft_c=S.Rational(3,2)/G
poles=2/cft_c*2*a*sum(published_residue(j)/(T0-2*j) for j in (0,1))
poly=3*S.gamma(a+1)*(S0-2*a-S0*(2+a))/(cft_c*S.gamma(2)**2*S.gamma(a)**2)
def convert(expr):
    return S.gammasimp(S.gamma(a)/G*expr.subs({S0:2*s,T0:2*t}))
same(convert(poles),-8*a*(s**2/t+(a-1)*s*(s+1)/(2*(t-1))))
same(convert(poly),-4*a*(a+(a+1)*s))
same(convert(poles)+convert(poly),M)
# CGP (142),(157) with positions 1,z,infinity,0. Compare powers of u,v,
# Mellin gamma arguments and measure factors before the pole prescription.
same((-T0/2+(S0+T0)/2).subs(S0,2*s),s)
same((-2+T0/2).subs(T0,2*t),t-2)
for arg,expected in zip([2-T0/2,a-T0/2,-S0/2,(S0+T0)/2],[2-t,a-t,-s,s+t]):
    same(arg.subs({S0:2*s,T0:2*t}),expected)
same(S.Matrix([2*s,2*t]).jacobian([s,t]).det()/4,S.Integer(1))
H=-S.log(u)/(1-u)
F=-12-6*(1+u)/(1-u)*S.log(u)
same(4*a*(1-u)*(2*u*S.diff(H,u)+H),2*a*F/3)
same(4*a*(u*S.diff(u*S.diff(H,u),u)+u*S.diff(H,u)),2*a*u*S.diff(F,u)/(3*(1-u)))
# Chiral replica kernel. z and w are holomorphic local coordinates of ket and bra.
e,z,w=S.symbols('e z w',nonzero=True)
f=S.sqrt((1-z/e)/(1-z*e))
g=S.sqrt((1-w*e)/(1-w/e))/e
ker=-S.diff(f,z)*S.diff(g,w)/(f-g)**2
q=1-(e+1/e)/2
A=1-q/2
for i,j,expected in [(0,0,A),(1,0,-A*q),(0,1,-A*q),(1,1,2*A*(1+q*(q-1)/2))]:
    same(S.diff(ker,z,i,w,j).subs({z:0,w:0}),expected)
# VMFT expansion for h=1,a/2, b^2=6/c and G=3/(2c).
m=S.symbols('m')
h=1+a/2+m
same(8*(a/2*(a/2-1)+h-h**2),-8*(m+1)*(a+m))
print('Symbolic identities passed: static metric, gauge, contact reduction, meromorphic shifts,')
print('published amplitude, both explicit subtractions, replica derivatives, VMFT coefficient.')
# KSS (4.32), with full shift G times our coefficient.
C=lambda h:h*(h-1)
same(-12/cft_c*(C(1+a/2+m)-C(1)-C(a/2)),-8*G*(m+1)*(a+m))
# Characteristic polynomial of the calibrated two-orientation observable.
g0,g1,z0=S.symbols('g0 g1 z0', real=True)
sx=S.Matrix([[0,1],[1,0]])
gain=S.diag(g0,g1)
O=S.kronecker_product(sx,gain)+S.kronecker_product(gain,sx)
same((z0*S.eye(4)-O).det(),z0**2*(z0**2-2*(g0**2+g1**2)))
# r=0 family at general external dimension B. w=1-y.
B,l=S.symbols('B l',positive=True)
same((l*y-B*(1-y))**2/(1-y)+(B+l)**2*y-l**2*y/(1-y)-B*(B-2),2*B)
print("Published conventions, KSS, witness spectrum and lowest-family overlap passed.")
