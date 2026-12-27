import itertools,re,numpy as np
from scipy.optimize import linprog
t=open('ms.tex').read()
prs=list(itertools.combinations(range(5),2))
def lyr():
    seg=t[t.index('% BEGIN-LAYERS'):t.index('% END-LAYERS')]
    out={}
    for c,s,p in re.findall(r'\\layerrow\{(\d{3})\}\{([+\-.]{3})\}\{([+\-.]{6})\}',seg):
        m={'+':1,'-':-1,'.':0}; out[c]=([m[z] for z in s],[m[z] for z in p])
    return out
def strict():
    seg=t[t.index('% BEGIN-STRICT'):t.index('% END-STRICT')]; out={}
    for line in seg.splitlines()[1:]:
        f=[z.strip().rstrip('\\') for z in line.split('&')]
        if len(f)==10: out[f[0]]=([None if z=='.' else int(z) for z in f[1:4]],[None if z=='.' else int(z) for z in f[4:]])
    return out
A,Q=lyr(),strict(); print(len(A),"rows in table 4;",len(Q),"in strict table")
pi={(-1,-1):0,(-1,0):1,(-1,1):2,(0,0):3,(0,1):4,(1,1):5}
def corr(w,tab):
    c=''.join(str(w.count(s)) for s in(-1,0,1)); s,p=tab[c]
    return [s[a+1] for a in w],{(i,j):p[pi[tuple(sorted((w[i],w[j])))]] for i,j in prs}
def UM(z1,z2):
    u={};m={}
    for i,j in prs:
        K=[k for k in range(5) if k not in(i,j)]
        u[i,j]=z1[i]+z1[j]-z2[i,j]; m[i,j]=sum(z2[q] for q in itertools.combinations(K,2))-sum(z1[k] for k in K)-z2[i,j]
    return u,m
ell=lambda w,K:max([0]+[-w[a]-w[b] for a,b in itertools.combinations(K,2)])
bad5=bad13=n13=act=0
for w in itertools.product((-1,0,1),repeat=5):
    d=ell(w,range(5))
    if d==0: continue
    act+=1
    u,m=UM(*corr(w,A))
    for i,j in prs:
        K=[k for k in range(5) if k not in(i,j)]
        bad5+=(5*ell(w,K)+d*u[i,j]<0)+(5*(w[i]+w[j])+d*m[i,j]<0)
    if w.count(-1)<4:
        n13+=1; z=corr(w,Q); assert None not in z[0] and None not in z[1].values() and max(map(abs,z[0]+list(z[1].values())))<=2
        u,m=UM(*z)
        for i,j in prs:
            K=[k for k in range(5) if k not in(i,j)]
            bad13+=(13*ell(w,K)+d*u[i,j]<0)+(13*(w[i]+w[j])+d*m[i,j]<0)
print("active sign vectors",act,"violations of 1/5 table",bad5,"| strict layers",n13,"violations of 2/13 table",bad13)
# LP distance: vars x(15), r
idx={(i,):i for i in range(5)}; idx.update({p:5+k for k,p in enumerate(prs)})
def rowsUM():
    R=[]
    for i,j in prs:
        r=np.zeros(15);r[i]+=1;r[j]+=1;r[idx[i,j]]-=1;R.append(r)
    for i,j in prs:
        K=[k for k in range(5) if k not in(i,j)];r=np.zeros(15)
        for q in itertools.combinations(K,2): r[idx[q]]+=1
        for k in K:r[k]-=1
        r[idx[i,j]]-=1;R.append(r)
    return np.array(R)
C=rowsUM()
def d8(s):
    c=np.zeros(16);c[15]=1
    Au=np.vstack([np.hstack([-C,np.zeros((20,1))]),np.hstack([np.eye(15),-np.ones((15,1))]),np.hstack([-np.eye(15),-np.ones((15,1))])])
    r=linprog(c,A_ub=Au,b_ub=np.concatenate([np.zeros(20),s,-s]),bounds=[(None,None)]*15+[(0,None)],method='highs'); assert r.success; return r.fun
def from_uv(u,v):  # u dict -> 15, v len5
    H=2*sum(v)/ (5*2-4) if 0 else None
    h=[(sum(v)-v[i])/2 for i in range(5)]
    s=np.zeros(15)
    for i in range(5): s[i]=h[i]+.5*sum(u[tuple(sorted((i,j)))] for j in range(5) if j!=i)
    for (i,j) in prs: s[idx[i,j]]=s[i]+s[j]-u[i,j]
    return s
def getv(s): return None
g=np.ones(15); print("5-GHZ dist",d8(g)*5,"/5")
g4=np.array([1]*4+[0]+[1]*10,float); print("4-GHZ dist",d8(g4)*7,"/7")
# reserve formula and 2/13 example
def mk(v,extra): return from_uv({(i,j):ell(v,[k for k in range(5) if k not in(i,j)])+extra[k0] for k0,(i,j) in enumerate(prs)},v)
v=[-1,-1,-1,1,1]; s=mk(v,[0]*10); print("2/13 example d*13 =",13*d8(s),"check M12",(C@s)[10:].min())
fr=C[prs.index((0,1))]+C[10+prs.index((0,2))]+C[10+prs.index((1,2))]; print("u12+M13+M23 value",fr@s,"norm",abs(fr).sum())
s=mk([-.5]*4+[.5],[0]*10); a5=np.array([1,1,1,1,0]+[2 if 4 not in p else 1 for p in prs],float); print("direction = g+a5/2:",np.allclose(s,g+a5/2),"d*5/delta",5*d8(s))
rng=np.random.default_rng(7);viol=0;mx=0;eqbad=0;lo=9;N=4000;finer=0
for it in range(N):
    v=rng.integers(-3,4,5)*1.0 if it%2 else rng.normal(size=5)
    ex=rng.exponential(.3,10)*(rng.random(10)<.4)
    if it%4==0: v=np.array([-1.]*4+[rng.choice([-1,1])*rng.random()*3 if rng.random()<.8 else -1]);v[4]=max(v[4],-1)
    v=rng.permutation(v);s=mk(list(v),ex);dl=max(0,-(C@s)[10:].min())
    if dl<1e-9: assert d8(s)<1e-7; continue
    vv=sorted(v); gam=2*max(0,-vv[3]); D=d8(s); viol+=D>dl/5+1e-7 or D<dl/7-1e-7; finer+=D>2/13*(dl-gam)+gam/5+1e-7
    mx=max(mx,D/dl);lo=min(lo,D/dl)
    form=np.allclose(vv[:4],-dl/2)
    eqbad+= (abs(D-dl/5)<1e-7)!=form
print("random:",N,"bound violations",viol,"finer violations",finer,"range",lo,mx,"equality-characterisation mismatches",eqbad)
# four terminals: exact 1/7 stated

assert not (bad5 or bad13 or viol or finer or eqbad)
