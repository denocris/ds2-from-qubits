"""Independent exact reduction of the 142506 systems. No imports from the layer code.
Discovery via linear programming only in --discover mode. Default checks rational certificates with stdlib.
"""
import json,sys
from itertools import combinations as choose
from fractions import Fraction as F
from pathlib import Path
I=range(5)
P=list(choose(I,2))
# rows encode vi = sign*vj + t
rows=[(i,j,sg,t) for i,j in P for sg,t in [(-1,0),(-1,-1),(1,0)]]
def solve(R):
    # Solve with doubled coordinates w=2v. For each connected component
    # propagate w_i = a_i*w_root+b_i. A sign reversal fixes the root.
    links=[[] for i in I]
    for i,j,sg,t in R:
        links[j].append((i,sg,t*2));links[i].append((j,sg,-2*sg*t))
    q={};v=[None]*5
    for root in I:
        if root in q:continue
        L=[root];q[root]=(1,0);base=None
        for i in L:
            a,b=q[i]
            for j,sg,t2 in links[i]:
                c,d=sg*a,sg*b+t2
                if j not in q:q[j]=(c,d);L.append(j)
                else:
                    e,f=q[j]
                    if e!=c:
                        assert (d-f)%(e-c)==0
                        h=(d-f)//(e-c)
                        if base is not None and h!=base:return
                        base=h
                    elif d!=f:return
        if base is None:return
        for i in L:v[i]=q[i][0]*base+q[i][1]
    assert all(v[i]==sg*v[j]+2*t for i,j,sg,t in R)
    return tuple(sorted(v))
def make(w):
    v=[F(y,2) for y in w]
    u={(i,j):max([F(0)]+[-v[k]-v[l] for k,l in P if i not in (k,l) and j not in (k,l)]) for i,j in P}
    s=[(sum(v)-v[i]+sum(t for p,t in u.items() if i in p))/2 for i in I]
    return s+[s[i]+s[j]-u[i,j] for i,j in P]
def facets(s):
    u=[];M=[]
    for i,j in P:
        K=sorted(set(I)-{i,j})
        u.append(s[i]+s[j]-s[5+P.index((i,j))])
        M.append(sum(s[5+P.index(p)] for p in choose(K,2))-sum(s[k] for k in K)-s[5+P.index((i,j))])
    return u+M
def discover(vectors):
    import numpy as np
    from scipy.optimize import linprog
    A=np.array([facets(c) for c in np.eye(15)]).T
    lp=np.block([[-A,np.zeros((20,1))],[np.identity(15),-np.ones((15,1))],[-np.identity(15),-np.ones((15,1))]])
    cert={}
    for w in vectors:
        s=np.array(make(w),dtype=float)
        r=linprog([0]*15+[1],A_ub=lp,b_ub=np.r_[np.zeros(20),s,-s],bounds=[(None,None)]*15+[(0,None)],method='highs')
        assert r.success
        cert[str(w)]=[str(F(float(v)).limit_denominator(10000)) for v in r.x[:15]]
    store.write_text(json.dumps(cert,indent=2))
store=Path(__file__).with_name('vertices.json')
if __name__=='__main__':
    count=nonsing=0;ws=set()
    for R in choose(rows,5):
        count+=1;w=solve(R)
        if w is None:continue
        nonsing+=1
        if sum(w[:2])>=-2:ws.add(w)
    print('systems',count,'unique linear solutions',nonsing,'sorted feasible candidates',len(ws))
    assert (count,nonsing,len(ws))==(142506,55564,11)
    if '--discover' in sys.argv:discover(sorted(ws))
    cert=json.loads(store.read_text());assert set(cert)=={str(w) for w in ws}
    worst=0
    for w in sorted(ws):
        s=make(w);x=list(map(F,cert[str(w)]))
        assert len(x)==15 and min(facets(x))>=0
        err=max(abs(p-q) for p,q in zip(s,x));worst=max(worst,err)
        print('2v',w,'certified error',err)
    print('maximum certified error',worst);assert worst==F(1,5)
    assert min(facets(make((-1,)*5)))<0

