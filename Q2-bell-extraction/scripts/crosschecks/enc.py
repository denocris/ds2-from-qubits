import itertools
from g8 import x,b,T,M
y=x-b('A','B')
# odd characteristic encoder
v='a b c d e l m h o u v'.split(); 
import sympy as sp
s=dict(zip(v,sp.symbols('a b c d e l m h o u v'))); a,bb,c,d,e,l,m,h,o,u,w=[s[k] for k in v]
D=h-o;P=a+bb+e-D;R=c+d+e-D
B=dict(A=[a,bb,c,d,e],B=[l,m,h,o],C=[a-c-l+m,bb-d+D],D=[a+l,u-P],E=[bb+m,u+P],F=[c+l+h,w-R],G=[d+m+o,w+R],O=[e+o,u,w])
rows={t:[[int(sp.Poly(f,*s.values()).coeff_monomial(z)) for z in s.values()] for f in B[t]] for t in T}
def rank_p(M_,p):
    M_=[r[:] for r in M_]; r=0
    for c in range(len(M_[0]) if M_ else 0):
        q=next((i for i in range(r,len(M_)) if M_[i][c]%p),None)
        if q is None: continue
        M_[r],M_[q]=M_[q],M_[r]; iv=pow(M_[r][c],-1,p)
        for i in range(r+1,len(M_)):
            f=M_[i][c]*iv%p
            if f: M_[i]=[(s-f*t)%p for s,t in zip(M_[i],M_[r])]
        r+=1
    return r
def sel(S): return [r for i,t in enumerate(T) if S>>i&1 for r in rows[t]]
for p in (3,5,7,11,101,65537,2):
    bad=sum(2*rank_p(sel(S),p)!=len(sel(S))+y[S] for S in range(256))
    print("odd-char encoder p=",p,"rank",rank_p(sel(255),p),"mismatched subsets",bad)
# manuscript's fixed-order elimination over Q
from fractions import Fraction as F
piv=set();dens=set()
for S in range(256):
    Mx=[[F(z) for z in r] for r in sel(S)]
    while Mx:
        r=Mx.pop(0); k=next((i for i,z in enumerate(r) if z),None)
        if k is None: continue
        piv.add(r[k]); Mx=[[z-q[k]/r[k]*t for z,t in zip(q,r)] for q in Mx]
        for q in Mx:
            for z in q: dens.add(z.denominator)
print("pivots",sorted(map(int,piv)),"denominators",sorted(dens))
# GF(4)
mul=[[0]*4 for _ in range(4)]
for i in range(1,4):
    for j in range(1,4): mul[i][j]=(i-1+j-1)%3+1   # 1=w^0,2=w,3=w^2=1+w
inv={1:1,2:3,3:2}
def rank4(M_):
    M_=[r[:] for r in M_]; r=0
    for c in range(len(M_[0]) if M_ else 0):
        q=next((i for i in range(r,len(M_)) if M_[i][c]),None)
        if q is None: continue
        M_[r],M_[q]=M_[q],M_[r]; iv=inv[M_[r][c]]
        for i in range(r+1,len(M_)):
            f=mul[M_[i][c]][iv]
            if f: M_[i]=[s^mul[f][t] for s,t in zip(M_[i],M_[r])]
        r+=1
    return r
def fx(*k): return [1 if i+1 in k else 0 for i in range(11)]
dg=lambda s:[int(z) for z in s]
r4=dict(A=[fx(1,3,5),fx(2,4,6),fx(1,7,9),fx(2,8,10),dg('00033303321')],B=[dg('21030001000'),dg('20000300030'),dg('00221230031'),dg('00300323131')],
 C=[fx(1),fx(2)],D=[fx(3),fx(4)],E=[fx(5),fx(6)],F=[fx(7),fx(8)],G=[fx(9),fx(10)],O=[fx(3,6),fx(7,10),fx(11)])
sel4=lambda S:[r for i,t in enumerate(T) if S>>i&1 for r in r4[t]]
print("GF4 rank",rank4(sel4(255)),"mismatched",sum(2*rank4(sel4(S))!=len(sel4(S))+y[S] for S in range(256)))
def triple(rank,sl,n=11):
    cnt=0;hit=[]
    for A in range(1,255):
        for B_ in range(A+1,255):
            if A&B_: continue
            R_=255^A^B_
            if R_<=B_: continue
            z=[0]*n
            J=[r+r for r in sl(A)]+[r+z for r in sl(B_)]+[z+r for r in sl(R_)]
            t=rank(sl(A))+rank(sl(B_))+rank(sl(R_))-rank(J)
            if t: cnt+=1; hit.append((A,B_,R_,t))
    return cnt,hit
c4,h4=triple(rank4,sel4); print("GF4 tripartitions with triple intersection",c4)
c3,h3=triple(lambda q:rank_p(q,3),sel); print("F3 encoder tripartitions",c3); c7,h7=triple(lambda q:rank_p(q,10007),sel); print("p=10007",c7)
nm=lambda S:''.join(T[i] for i in range(8) if S>>i&1)
print([tuple(map(nm,q[:3]))+(q[3],) for q in h4 if {nm(z) for z in q[:3]}=={'ADO','E','BCFG'}],[tuple(map(nm,q[:3]))+(q[3],) for q in h7 if {nm(z) for z in q[:3]}=={'ADF','B','CEGO'}])
