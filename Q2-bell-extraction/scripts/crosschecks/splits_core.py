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
g8=np.zeros([2]*8);  # five-party GHZ on second halves
g8[0,0,0,0,0,0,0,0]=g8[1,0,1,0,1,0,1,1]=2**-.5
