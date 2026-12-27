import itertools,numpy as np
rng=np.random.default_rng(11)
def S(psi,K):
    K=sorted(K);r=[i for i in range(psi.ndim) if i not in K]
    if not K or not r: return 0.
    sv=np.linalg.svd(psi.transpose(K+r).reshape(int(np.prod([psi.shape[k] for k in K])),-1),compute_uv=False)**2
    sv=sv[sv>1e-13]; return float(-(sv*np.log2(sv)).sum())
def lneg(psi,X,Y):
    R=[i for i in range(psi.ndim) if i not in X+Y];dx=int(np.prod([psi.shape[i] for i in X]));dy=int(np.prod([psi.shape[i] for i in Y]))
    m=psi.transpose(X+Y+R).reshape(dx*dy,-1);rho=m@m.conj().T
    return np.log2(abs(np.linalg.eigvalsh(rho.reshape(dx,dy,dx,dy).transpose(0,3,2,1).reshape(dx*dy,-1))).sum())
# missed-triple state
s2=np.sqrt(.5);pa=[np.eye(2),np.array([[0,1],[1,0]]),np.array([[0,-1],[1,0]]),np.diag([1,-1])]
psi=np.zeros((4,4,4,2,2))
for t in range(4): psi[t,t,t]=.5*pa[t]*s2
print("norm",np.linalg.norm(psi)); K0={0,1,2}
def tests():
    for a in itertools.product(range(3),repeat=5):
        X=[i for i in range(5) if a[i]==0];Y=[i for i in range(5) if a[i]==1]
        if X and Y and X[0]<Y[0]: yield X,Y
def covers(X,Y,K):
    Z=[i for i in range(5) if i not in X+Y];p=[X,Y,Z];sz=sorted(map(len,p));one=[q[0] for q in p if len(q)==1]
    if sz==[1,1,3]: return set(one)<=K
    if sz==[1,2,2]: return set(one)<=K
    return False
# Delta lower bound I-2*logneg ; for this state uncovered tests should have I=2 logneg (=> consistent w. zero deficit), covered ones should be >0
unc=cov=0;bad=[]
for X,Y in tests():
    D=S(psi,X)+S(psi,Y)-S(psi,X+Y)-2*lneg(psi,X,Y)
    c=covers(X,Y,K0); unc+=not c;cov+=c
    if c!=(D>1e-9): bad.append((X,Y,D,c))
print("tests",unc+cov,"covering",cov,"mismatch criterion vs (I-2logneg>0):",bad)
pr=list(itertools.combinations(range(5),2));v=np.array([S(psi,[i]) for i in range(5)]+[S(psi,list(p)) for p in pr]);print("entropies",v.round(6))
# min covering families
allT=list(tests());tri=[set(k) for k in itertools.combinations(range(5),3)]
cv=[frozenset(i for i,k in enumerate(tri) if covers(X,Y,k)) for X,Y in allT]
def mincov(fs):
    fs=list(set(fs))
    for r in range(1,8):
        for c in itertools.combinations(fs,r):
            if len(frozenset().union(*c))==10: return r
sg=[c for (X,Y),c in zip(allT,cv) if len(X)==len(Y)==1]; noO=[c for (X,Y),c in zip(allT,cv) if 4 not in X+Y]
print("min #tests: region",mincov(cv),"region w/o purifier",mincov(noO),"singleton",mincov(sg),"singleton w/o O",mincov([c for (X,Y),c in zip(allT,cv) if len(X)==len(Y)==1 and 4 not in X+Y]))
print("three tests on ABC cover all:",len(frozenset().union(*[c for (X,Y),c in zip(allT,cv) if sorted(X+Y)==[0,1,2]]))==10)
# random checks of delta<=max of anchor RHS using random splits: 5 parties qubits, A,B,C split? use b=PQ: dims (2x2),(2x2),(2x2),2,2
idx={(i,):i for i in range(5)}
def delta(psi,pt):
    f=lambda A:S(psi,[k for a in A for k in pt[a]]);m=0
    for i,j in pr:
        K=[k for k in range(5) if k not in(i,j)]
        m=max(m,-(sum(f(q) for q in itertools.combinations(K,2))-sum(f([k]) for k in K)-f([i,j])))
    return m
pt=[[0,1],[2,3],[4,5],[6],[7]];w=9
for t in range(300):
    psi=rng.normal(size=[2]*8)*(rng.random([2]*8)<rng.choice([.04,.08,.2,1]));
    if np.linalg.norm(psi)==0: continue
    psi/=np.linalg.norm(psi);d=delta(psi,pt);rh=[]
    s=lambda K:S(psi,K)
    for b in range(3):
        P,Q=[pt[b][0]],[pt[b][1]];X=[k for a in range(3) if a!=b for k in pt[a]];Z=pt[3]+pt[4]
        rh.append(s(P+Q)+s(X+P)-s(P)-s(P+Q+X)+s(P)+s(Z)-s(P+Z))
    w=min(w,max(rh)-d)
print("min[max RHS(anchor)-delta]",w)
# partially entangled pair: graph vector, Delta=I
for p in (.5,.499,.4,.1):
    h=-(p*np.log2(p)+(1-p)*np.log2(1-p)); print(f"pair p={p}: I(A:BC)={2*h:.6f}, exact m={'1' if p==.5 else '0'}, Delta={0 if p==.5 else 2*h:.6f}, distance to cone=0")
# star identity
bad=0
for n in (4,5,6,7):
    for U in range(1,2**n-1):
        for a in range(n):
            for b in range(n):
                if not(U>>a&1) or (U>>b&1): continue
                l=bin(U).count('1')-1;oth=n-2-l;r=oth*(l+1);m=l+r+1;w0=[1 if U>>i&1 else l+1 for i in range(n)];w0[a]=m-l;w0[b]=m-r
                F=lambda w:np.array([min(z:=sum(w[i] for i in range(n) if T>>i&1),2*m-z) for T in range(2**n)])
                wp=w0[:];wp[a]+=1;wp[b]-=1;wm=w0[:];wm[a]-=1;wm[b]+=1
                D=2*F(w0)-F(wp)-F(wm);e=np.zeros(2**n);e[U]=e[2**n-1-U]=2;bad+=not np.array_equal(D,e) or min(wm+wp)<0
print("star identity failures",bad)
# orbit 8 and C5: facet test on 6 terminals with random graphs
def cutv(E,n,vi):
    N=n+vi;x=np.full(2**n,1e9);mm=np.arange(2**N);c=np.zeros(2**N)
    for a,b,wt in E:c+=wt*(((mm>>a)^(mm>>b))&1)
    return c.reshape(2**vi,2**n).min(0)
nm="ABCDEO";M=lambda s:sum(1<<nm.index(c) for c in s)
def Ic(x,a,b,c=''): return x[M(a+c)]+x[M(b+c)]-x[M(c)]-x[M(a+b+c)]
F8=lambda x:Ic(x,'B','A','DE')+Ic(x,'B','E','C')+Ic(x,'A','D','CE')-Ic(x,'B','AE')-Ic(x,'A','D')
def C5(x):
    c="ABCDE";g=lambda i,l:''.join(c[(i+j)%5] for j in range(l));return sum(x[M(g(i,3))]-x[M(g(i,2))] for i in range(5))-x[M('O')]
z8,z5=[],[];mn=[9,9]
for t in range(60000):
    vi=rng.integers(1,4);E=[]
    for v in range(vi):
        for i in range(6):
            if rng.random()<.5:E.append((i,6+v,rng.integers(1,4)))
        for u in range(v):
            if rng.random()<.7:E.append((6+u,6+v,rng.integers(1,4)))
    if not E: continue
    x=cutv(E,6,vi);a,b=F8(x),C5(x);mn=[min(mn[0],a),min(mn[1],b)]
    if a==0 and len(z8)<4000:z8.append(x[1:32])
    if b==0 and len(z5)<4000:z5.append(x[1:32])
print("min F8,C5 on random graphs",mn,"rank of zero sets (facet=30):",np.linalg.matrix_rank(np.array(z8)),np.linalg.matrix_rank(np.array(z5)))

assert bad == 0 and w >= -1e-8
