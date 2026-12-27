# split cost: identities, bounds, tightness formula, adversarial search for a counterexample
import numpy as np,itertools
from scipy.optimize import minimize
rng=np.random.default_rng(77)
def S(psi,K):
    K=sorted(K);r=[i for i in range(psi.ndim) if i not in K]
    if not K or not r: return 0.
    sv=np.linalg.svd(psi.transpose(K+r).reshape(int(np.prod([psi.shape[k] for k in K])),-1),compute_uv=False)**2
    sv=sv[sv>1e-14]; return float(-(sv*np.log2(sv)).sum())
I=lambda p,a,b:S(p,a)+S(p,b)-S(p,a+b)
cI=lambda p,a,b,c:S(p,a+c)+S(p,b+c)-S(p,c)-S(p,a+b+c)
def rs(d,sp=1): 
    v=(rng.normal(size=d)+1j*rng.normal(size=d))*(rng.random(d)<sp); n=np.linalg.norm(v); return v/n if n else rs(d,1)
# 1. L_V identities and purity formula; general tightness identity for k=1,2,3
e1=e2=e3=0
for t in range(240):
    k=1+t%3;n=2*k+1
    if k==3 and t%2: continue
    p=rs([2,2]+[2]*n,[1,.3,.1][t%3 if t>30 else 0]); P,Q=[0],[1];A=lambda c,l:[2+(c+j)%n for j in range(l)]
    X=A(0,k);R=A(k,k+1);L=cI(p,Q,X,P)+I(p,P,R)
    e1=max(e1,abs(L-(I(p,P+Q,X)-I(p,P,X)+I(p,P,R))),abs(I(p,P,R)-(S(p,P)+S(p,P+Q+X)-S(p,Q+X))))
    C=sum(S(p,A(i,k+1))-S(p,A(i,k)) for i in range(n))-S(p,P+Q)
    rhs=sum(cI(p,P,A(j+k,1),A(j,k))+cI(p,Q,A(j,1),P+A(j+1,k)) for j in range(k))+cI(p,P,A(2*k,1),A(k,k))
    e2=max(e2,abs(C+L-rhs))
print("max error: L_V identities",e1,"; slack identity C+L_V",e2)
# exact extraction version: O=P Q with P Bell-paired into W_0 by a scrambling unitary
from scipy.stats import unitary_group
for t in range(60):
    k=1+t%2;n=2*k+1; bell=np.eye(2)/2**.5; rest=rs([2]+[2]*n,[1,.3][t%2])       # Q,A_0..  ; W0 gets extra qubit P'
    p=np.einsum('pr,q...->prq...',bell,rest); # axes P,P',Q,A0..
    U=unitary_group.rvs(4,random_state=int(rng.integers(1e9))).reshape(2,2,2,2)
    p=np.einsum('abcd,pcqd...->paqb...',U,p)    # scramble P' with A0 
    reg=lambda i:[1,3] if i%n==0 else [3+i%n]
    A=lambda c,l:sum([reg(c+j) for j in range(l)],[])
    C=sum(S(p,A(i,k+1))-S(p,A(i,k)) for i in range(n))-S(p,[0,2]); X=A(0,k); D=I(p,[0,2],X)-2
    e3=max(e3,abs(C+D-sum(cI(p,[0],A(j+k,1),A(j,k))+cI(p,[2],A(j,1),[0]+A(j+1,k)) for j in range(k))))
print("max error: tightness identity with an extracted (scrambled) Bell half",e3)
# 2. necessity example GHZ_ABD: every split of A costs exactly one
g=np.zeros([2]*3);g[0,0,0]=g[1,1,1]=2**-.5; w=[]
for _ in range(200):
    dP,dQ=rng.choice([1,2,3,4]),rng.choice([1,2,3,4])
    if dP*dQ<2: continue
    V=np.linalg.qr(rng.normal(size=(dP*dQ,2))+1j*rng.normal(size=(dP*dQ,2)))[0].reshape(dP,dQ,2)
    p=np.einsum('pqa,abd->pqbd',V,g); w.append(cI(p,[1],[2],[0])+I(p,[0],[3]))
print("GHZ_ABD split costs in [",min(w),max(w),"]")
# 3. adversarial: maximise delta - max_b L_b over pure 5-party states and splits of A,B,C  (dims PQ=2x2 for A,B,C; D,O=2)
prs=list(itertools.combinations(range(5),2)); pt=[[0,1],[2,3],[4,5],[6],[7]]
def delta(p):
    f=lambda A:S(p,sum((pt[a] for a in A),[])); m=-9
    for i,j in prs:
        K=[k for k in range(5) if k not in(i,j)]
        m=max(m,-(sum(f(q) for q in itertools.combinations(K,2))-sum(f([k]) for k in K)-f([i,j])))
    return m
def costs(p):
    out=[]
    for b in range(3):
        P,Q=[pt[b][0]],[pt[b][1]];X=sum((pt[a] for a in range(3) if a!=b),[]);Z=pt[3]+pt[4]; out.append(cI(p,Q,X,P)+I(p,P,Z))
    return out
def obj(v):
    p=v.reshape([2]*8); n=np.linalg.norm(p); p=p/n; return max(costs(p))-delta(p)
g8=np.zeros([2]*8);  # five-party GHZ on second halves
g8[0,0,0,0,0,0,0,0]=g8[1,0,1,0,1,0,1,1]=2**-.5
print("GHZ5: delta",delta(g8),"costs",costs(g8)); best=9
starts=[g8+.05*rng.normal(size=[2]*8) for _ in range(5)]+[rng.normal(size=[2]*8)*(rng.random([2]*8)<.05) for _ in range(5)]
for st in starts:
    v=st.ravel();f=obj(v) if np.linalg.norm(v)>0 else 9;s=.05   # adaptive random search
    for it in range(1500):
        q=v+s*rng.normal(size=256)*(rng.random(256)<.2);h=obj(q)
        if h<f: v,f=q,h;s*=1.3
        else: s=max(s*.97,1e-5)
    best=min(best,f)
assert np.isfinite(best) and best >= -1e-8, best
print("ten perturbation searches passed at absolute tolerance 1e-8")
# 4. two split tests never suffice; which triples of ordered tests do
T5=range(5);tri=[frozenset(k) for k in itertools.combinations(T5,3)]
def cover(X,Y):
    Z=[i for i in T5 if i not in X+Y];pa=[X,Y,Z];sz=sorted(map(len,pa));one=frozenset(q[0] for q in pa if len(q)==1)
    return frozenset(k for k in tri if sz in([1,1,3],[1,2,2]) and one<=k)
ts=[]
for a in itertools.product(range(3),repeat=5):
    X=[i for i in T5 if a[i]==0];Y=[i for i in T5 if a[i]==1]
    if X and Y: ts.append(cover(X,Y))
print("ordered tests",len(ts),"best coverage by two tests:",max(len(a|b) for a in set(ts) for b in set(ts)),"of 10; by three:",max(len(a|b|c) for a in set(ts) for b in set(ts) for c in set(ts)))

assert max(e1,e2,e3) <= 1e-8 and max(abs(x-1) for x in w) <= 1e-8
