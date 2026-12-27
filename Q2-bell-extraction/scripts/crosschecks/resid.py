# end-to-end: random code on graph G, extract the A-B pair, check the residual code directly
import itertools,random,sys
from g8 import x,E,T,M,b,iv,it,e,W
y=x-b('A','B')
def rref(M_,p):
    M_=[r[:] for r in M_];r=0;pv=[]
    n=len(M_[0]) if M_ else 0
    for c in range(n):
        q=next((i for i in range(r,len(M_)) if M_[i][c]%p),None)
        if q is None: continue
        M_[r],M_[q]=M_[q],M_[r];z=pow(M_[r][c],-1,p);M_[r]=[v*z%p for v in M_[r]]
        for i in range(len(M_)):
            if i!=r and M_[i][c]: f=M_[i][c];M_[i]=[(s-f*t)%p for s,t in zip(M_[i],M_[r])]
        pv.append(c);r+=1
        if r==len(M_):break
    return M_[:r],pv
rk=lambda M_,p:len(rref(M_,p)[0]) if M_ else 0
def null(M_,p):
    R,pv=rref(M_,p);n=len(M_[0]);fr=[c for c in range(n) if c not in pv];o=[]
    for f in fr:
        v=[0]*n;v[f]=1
        for r,c in zip(R,pv):v[c]=-r[f]%p
        o.append(v)
    return o
def code(p,seed):
    rnd=random.Random(seed);m=len(E);H=[]
    for v in iv:
        inc=[i for i,ed in enumerate(E) if v in ed]
        for _ in range(len(inc)//2):
            r=[0]*m
            for i in inc:r[i]=rnd.randrange(p)
            H.append(r)
    N=null(H,p) # rows basis of kernel: k x m
    return {t:[[N[a][i] for a in range(len(N))] for i,ed in enumerate(E) for w in ed if w==t] for t in T},len(N)
def ent(U,k,S,p): 
    A=[r for i,t in enumerate(T) if S>>i&1 for r in U[t]];B=[r for i,t in enumerate(T) if not S>>i&1 for r in U[t]]
    return rk(A,p)+rk(B,p)-k
def triples(U,k,p):
    c=0;sl=lambda S:[r for i,t in enumerate(T) if S>>i&1 for r in U[t]];z=[0]*k;rr={}
    for S in range(1,255): rr[S]=rk(sl(S),p)
    for A in range(1,255):
        for B in range(A+1,255):
            if A&B: continue
            R=255^A^B
            if R<=B: continue
            J=[r+r for r in sl(A)]+[r+z for r in sl(B)]+[z+r for r in sl(R)]
            c+=rr[A]+rr[B]+rr[R]-rk(J,p)>0
    return c
p=65537;U,k=code(p,1);print("dim C",k,"entropies==x",all(ent(U,k,S,p)==x[S] for S in range(256)))
# common form of A and B
A,B=U['A'],U['B'];K=null([list(c) for c in zip(*(A+[[-v%p for v in r] for r in B]))],p)
w=[tuple(sum(a*r[j] for a,r in zip(v[:len(A)],A))%p for j in range(k)) for v in K];w=[u for u in rref([list(u) for u in w],p)[0]]
print("dim W_AB",len(w))
f=w[0]
rest=[r for t in T if t not in'AB' for r in U[t]];print("in span of rest:",rk(rest+[f],p)==rk(rest,p))
# retraction p_AB: vector c0 in C with f(c0)=1 and rest forms zero -> set pair variable to zero = restrict to code complement: kernel K of p (forms) => new forms r - r(c0) f
c0=next(v for v in null(rest,p) if sum(a*b_ for a,b_ in zip(f,v))%p);s=pow(sum(a*b_ for a,b_ in zip(f,c0))%p,-1,p);c0=[v*s%p for v in c0]
V={t:[[(q-sum(a*b_ for a,b_ in zip(r,c0))*fj)%p for q,fj in zip(r,f)] for r in U[t]] for t in T}
k2=rk([r for t in T for r in V[t]],p);sy=[ent(V,k2,S,p) for S in range(256)]
import numpy as np
print("residual dim",k2,"entropies==y",all(sy[S]==y[S] for S in range(256)),"e",e(np.array(sy)),"W",W(np.array(sy)))
print("nonzero triple intersections before/after removal:",triples(U,k,p),triples(V,k,p))
