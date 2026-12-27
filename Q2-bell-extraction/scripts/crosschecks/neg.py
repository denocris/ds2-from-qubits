# eq (neg): direct partial transpose of actual code states vs subspace formula m = dim(UA^UB) - dim(UA^UB^UR)
import numpy as np,random,itertools
from resid import rk
def run(p,k,sizes,rnd):
    n=sum(sizes);G=[[rnd.randrange(p) for _ in range(k)] for _ in range(n)] # rows=coordinate forms
    if rnd.random()<.6:
        for r in range(n):
            if rnd.random()<.6: G[r]=[0]*k;G[r][rnd.randrange(k)]=1
    if rk(G,p)<k: return None
    ps=np.zeros([p**s for s in sizes]);
    for z in itertools.product(range(p),repeat=k):
        w=[sum(a*b for a,b in zip(g,z))%p for g in G];i=0;ix=[]
        for s in sizes:
            v=0
            for q in w[i:i+s]:v=v*p+q
            ix.append(v);i+=s
        ps[tuple(ix)]+=1
    ps/=np.linalg.norm(ps);da,db,dr=ps.shape;m=ps.reshape(da*db,dr);rho=(m@m.T).reshape(da,db,da,db).transpose(0,3,2,1).reshape(da*db,-1)
    ln=np.log(abs(np.linalg.eigvalsh(rho)).sum())/np.log(p)
    a,b=sizes[0],sizes[0]+sizes[1];A,B,R=G[:a],G[a:b],G[b:];z=[0]*k
    W=rk(A,p)+rk(B,p)-rk(A+B,p);t=rk(A,p)+rk(B,p)+rk(R,p)-rk([r+r for r in A]+[r+z for r in B]+[z+r for r in R],p)
    return ln,W-t,t
rnd=random.Random(5);err=0;cnt=0;ts=[];ms=[]
for p,k,sz in [(2,3,(3,3,3)),(2,4,(3,3,3)),(3,2,(2,2,2)),(3,3,(2,2,2)),(5,2,(1,2,1)),(2,5,(4,3,3))]:
    for _ in range(80):
        o=run(p,k,sz,rnd)
        if o is None: continue
        cnt+=1;err+=abs(o[0]-o[1])>1e-8;ts.append(o[2]);ms.append(o[1])
print("codes",cnt,"mismatches",err,"with t>0:",sum(t>0 for t in ts),"with m>0:",sum(m>0 for m in ms))

assert cnt == 464 and err == 0
