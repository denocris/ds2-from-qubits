import itertools,re,numpy as np
T="ABCDEFGO"; 
# graph from Table 2
inter="abcdefghijk"
E=[]
cyc="aecfbgdha"
E+=[(cyc[i],cyc[i+1]) for i in range(8)]+[('a','i'),('i','b'),('a','j'),('b','k')]
tn=dict(a="AA",b="AA",c="AC",d="AC",e="BD",f="BF",g="BG",h="BE",i="BO",j="DEO",k="FGO")
E+=[(v,t) for v in inter for t in tn[v]]
print("edges",len(E),"internal degs",{v:sum(v in e for e in E) for v in inter})
iv={v:i for i,v in enumerate(inter)}; it={t:i for i,t in enumerate(T)}
def mincuts(E):
    m=np.arange(1<<11); x=np.zeros(256,int)
    for S in range(256):
        c=np.zeros(1<<11,int)
        def side(u): return ((m>>iv[u])&1) if u in iv else np.full(1<<11,(S>>it[u])&1)
        for u,v in E: c+=side(u)!=side(v)
        x[S]=c.min()
    return x
x=mincuts(E)
def M(s): return sum(1<<it[c] for c in s)
def b(i,j): return np.array([((S>>it[i])&1)!=((S>>it[j])&1) for S in range(256)],int)
eT=dict(ACDE=5,BCDF=4,BCEG=4,ACFG=5,B=-4,ADE=-2,ACEF=-3,BCDEF=-2,ACDG=-1,AFG=-2,BCEFG=-2)
def e(s): return sum(c*s[M(k)] for k,c in eT.items())
def I(s,A,B): return s[M(A)]+s[M(B)]-s[M(A+B)]
def W(s): return e(s)-5*I(s,'C','O')-2*I(s,'D','O')-2*I(s,'G','O')
if __name__=="__main__":
    print("x(A),x(B),x(AB)",x[M('A')],x[M('B')],x[M('AB')])
    print("nonzero pair MI",{(p,q):int(I(x,p,q)) for p,q in itertools.combinations(T,2) if I(x,p,q)})
    print("terms",{k:int(x[M(k)]) for k in eT},"e(x)",e(x),"norm",sum(map(abs,eT.values())))
    y=x-b('A','B')
    print("e(bAB)",e(b('A','B')),"e(y)",e(y),"W(x),W(y)",W(x),W(y))
    print("W(b)",{p+q:int(W(b(p,q))) for p,q in itertools.combinations(T,2)})
    print("e(b)",{p+q:int(e(b(p,q))) for p,q in itertools.combinations(T,2) if e(b(p,q))})
    print("singletons y",[int(y[1<<i]) for i in range(8)], "min atomic MI",min(I(y,p,q) for p,q in itertools.combinations(T,2)))
    # contraction
    L="ACDE,BCDF,ABCDEF,BCEG,ACFG,ABCEFG,ABDEFG".split(',');a=[5,4,2,4,5,2,5]
    R="B,C,D,ADE,ACEF,BCDEF,G,ACDG,AFG,BCEFG,ABCDEFG".split(',');bb=[4,5,2,2,3,2,2,1,2,2,9]
    rng=np.random.default_rng(1)
    for _ in range(5): # symbolic identity check on random complement-symmetric s
        s=rng.integers(0,99,256); s=s+s[::-1]; s[0]=s[255]=0
        assert W(s)==sum(c*s[M(k)] for c,k in zip(a,L))-sum(c*s[M(k)] for c,k in zip(bb,R))
    t=open('ms.tex').read(); d=re.findall(r'\b\d{11}\b',t[t.index('% BEGIN-DATA'):t.index('% END-DATA')])
    f=np.array([[int(c) for c in w] for w in d]); print("words",f.shape)
    assert (f<=np.array(bb)).all()
    for tt in T:
        u=sum(1<<i for i,l in enumerate(L) if tt in l)
        assert list(f[u])==[bb[j]*(tt in R[j]) for j in range(11)],tt
    bad=0;tight=0
    for u in range(128):
        for v in range(u):
            l=abs(f[u]-f[v]).sum(); r=sum(a[i] for i in range(7) if (u^v)>>i&1)
            bad+=l>r; tight+=l==r
    print("contraction violations",bad,"tight",tight)
    # negative control: corrupt single digits
    det=0
    for _ in range(300):
        g=f.copy();i=rng.integers(128);j=rng.integers(11);g[i,j]=(g[i,j]+1)%(bb[j]+1)
        det+=any(abs(g[i]-g[v]).sum()>sum(a[k] for k in range(7) if (i^v)>>k&1) for v in range(128) if v!=i)
    print("control: corrupted digit detected",det,"/300")
