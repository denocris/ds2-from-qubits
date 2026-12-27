# Independent rebuild of the explicit code from the appendix rule alone
import hashlib,itertools,json,sys
import numpy as np
from g8 import x,T,b,e,W,it
POLY=(1<<12)|(1<<6)|(1<<4)|2|1
EXP=[1]
for _ in range(4094):
    v=EXP[-1]<<1
    if v>>12: v^=POLY
    EXP.append(v)
assert len(set(EXP))==4095 and ((EXP[-1]<<1)^POLY)==1; print("t is primitive: 4095 distinct powers")
LOG={v:i for i,v in enumerate(EXP)}
ex=np.array(EXP*2+[0]*2,int); lg=np.zeros(4096,int)
for v,i in LOG.items(): lg[v]=i
def mul(a,c): a=np.asarray(a);c=np.asarray(c); return np.where((a==0)|(c==0),0,ex[(lg[a]+lg[c])%4095])
inv=lambda a:EXP[(-LOG[int(a)])%4095]
def rref(M):
    M=np.array(M,int); r=0;pv=[]
    if M.size==0: return M,pv
    for c in range(M.shape[1]):
        nz=np.nonzero(M[r:,c])[0]
        if len(nz)==0: continue
        q=r+nz[0]; M[[r,q]]=M[[q,r]]; M[r]=mul(M[r],inv(M[r,c]))
        o=[i for i in np.nonzero(M[:,c])[0] if i!=r]
        if o: M[o]^=mul(M[o,c][:,None],M[r][None,:])
        pv.append(c); r+=1
        if r==len(M): break
    return M[:r],pv
rk=lambda M:len(rref(M)[1])
def null(M):
    R,pv=rref(M);n=M.shape[1];o=[]
    for f in (c for c in range(n) if c not in pv):
        v=np.zeros(n,int);v[f]=1
        for r,c in zip(R,pv): v[c]=r[f]
        o.append(v)
    return np.array(o)
inter="ae ec cf fb bg gd dh ha ai ib aj bk".split()
tn=dict(a="AA",b="AA",c="AC",d="AC",e="BD",f="BF",g="BG",h="BE",i="BO",j="DEO",k="FGO")
edges=[tuple(s) for s in inter]+[(v,t) for v in "abcdefghijk" for t in tn[v]]
def H():
    rows=[]
    for v in "abcdefghijk":
        inc=[i for i,ed in enumerate(edges) if v in ed]
        for r in range(len(inc)//2):
            row=np.zeros(36,int)
            for i in inc: row[i]=int.from_bytes(hashlib.sha256(f"Bell7:0:{v}:{r}:{i}".encode()).digest(),'big')&4095
            rows.append(row)
    return np.array(rows)
def forms(h):
    N=null(h).T   # 36 x 12
    return {t:N[[i for i,ed in enumerate(edges) if t in ed]] for t in T}
sel=lambda U,S:np.vstack([U[t] for i,t in enumerate(T) if S>>i&1]+[np.zeros((0,U['A'].shape[1]),int)])
def analyse(U,k,target):
    r=[rk(sel(U,S)) if S else 0 for S in range(256)]
    ok=all(r[S]+r[255^S]-k==target[S] for S in range(256)); bad=0;red=0
    for A in range(1,255):
        for B in range(A+1,255):
            if A&B: continue
            R=255^A^B
            if R<=B: continue
            a,c,d=sel(U,A),sel(U,B),sel(U,R);z=np.zeros_like
            J=np.vstack([np.hstack([a,a]),np.hstack([c,z(c)]),np.hstack([z(d),d])])
            t=r[A]+r[B]+r[R]-rk(J); bad+=t>0
            for p,q in((A,B),(A,R),(B,R)): red+= (r[p]+r[q]-r[p|q]-t)*2!=target[p]+target[q]-target[p|q]
    return ok,bad,red
if __name__=="__main__":
    h=H(); print("H",h.shape,"rank",rk(h)); U=forms(h)
    print("dim C",rk(sel(U,255)),"registers",[len(U[t]) for t in T])
    print("x: entropies ok, nonzero triples, pairs with 2m!=I:",analyse(U,12,x))
    # remove AB pair
    A,B=U['A'],U['B'];K=null(np.vstack([A,B]).T); w=rref([[int(np.bitwise_xor.reduce(mul(v[:len(A)],A[:,j]))) for j in range(12)] for v in K])[0]
    print("dim W_AB",len(w)); f=w[0]
    dot=lambda M,v:np.bitwise_xor.reduce(mul(M,v),axis=-1)
    c=next(v for v in null(np.vstack([U[t] for t in T if t not in "AB"])) if dot(f,v)); c=mul(c,inv(dot(f,c)))
    V={t:U[t]^mul(dot(U[t],c)[:,None],f[None,:]) for t in T}; y=x-b('A','B')
    k2=rk(sel(V,255)); print("residual dim",k2,"y: ",analyse(V,k2,y))
    s=np.array([ (rk(sel(V,S)) if S else 0)+(rk(sel(V,255^S)) if S<255 else 0)-k2 for S in range(256)]); print("e,W on residual",e(s),W(s))
    # matched partition
    S=lambda n:sum(1<<it[t] for t in n)
    a,c_,d=sel(U,S("E")),sel(U,S("BCFG")),sel(U,S("ADO")); wd=rk(a)+rk(c_)-rk(np.vstack([a,c_])); z=np.zeros_like
    t=rk(a)+rk(c_)+rk(d)-rk(np.vstack([np.hstack([a,a]),np.hstack([c_,z(c_)]),np.hstack([z(d),d])]))
    print("E|BCFG|ADO in this code: dim W",wd,"t",t,"=> Bell rank 4096^",wd-t,"; x cuts",[int(x[S(n)]) for n in("E","BCFG","ADO")],"y cuts",[int(y[S(n)]) for n in("E","BCFG","ADO")])
    # negative control: change one coefficient
    cnt=0
    for q in range(6):
        h2=h.copy();i=np.nonzero(h2[3*q])[0][0];h2[3*q,i]=0; U2=forms(h2) if rk(h2)==24 else None
        if U2 is None: cnt+=1;continue
        cnt+=not all(rk(sel(U2,S_))+rk(sel(U2,255^S_))-12==x[S_] for S_ in range(1,255))
    print("control: zeroing one coefficient breaks the entropies in",cnt,"/6 cases")
