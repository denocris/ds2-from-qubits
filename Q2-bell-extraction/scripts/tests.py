"""Exact independent checks for the five-terminal test criterion and the loss controls.
Usage: python3 -I tests.py. Python 3.9+.
"""
from itertools import combinations as choices, product
from collections import Counter
T=frozenset(range(5))
triples=list(map(frozenset,choices(T,3)))
def split(u):
    return [frozenset(i for i,v in enumerate(u) if v==k) for k in (0,1,2)]
def tests():
    for u in product(range(3),repeat=5):
        x,y,z=split(u)
        if x and y and min(x)<min(y):yield x,y,z
def covered(test,k):
    parts=sorted(test,key=len)
    if not parts[0]:return False
    if len(parts[1])==1:return (parts[0]|parts[1])<=k
    return parts[0]<=k
def rank(vs):
    basis={}
    for v in vs:
        while v:
            j=v.bit_length()
            if j not in basis:
                basis[j]=v;break
            v^=basis[j]
    return len(basis)
def parity(a):return bin(a).count('1')%2
# Binary stabilizer of sum (-1)^(pr) |pq,pq,pq,r,r+q>.
def group():
    xp,xq,xr=21,42+128,64+128
    gens=[(xp,64),(xq,0),(xr,1)]
    zs=[z for z in range(256) if not any(parity(z&x) for x in (xp,xq,xr))]
    assert len(zs)==32 and rank(zs)==5
    g={(0,z) for z in zs}
    for x,z in gens:g|={(a^x,b^z) for a,b in g}
    assert len(g)==256 and all(not parity((x&b)^(a&z)) for x,z in g for a,b in gens)
    return g
G=group()
def data(k):
    masks=dict(zip(sorted(k)+sorted(T-k),[3,12,48,64,128]))
    def bits(A):return sum(masks[j] for j in A)
    def S(A):
        m=bits(A)
        q=sum(not ((x|z)&~m) for x,z in G)
        assert not q&(q-1)
        return bin(m).count('1')-q.bit_length()+1
    def deficit(test):
        a,b,c=test
        m=bits(a);n=m|bits(b)
        g=[(x,z) for x,z in G if not (x|z)&~n]
        # Restricted symplectic form on a basis of the supported stabilizer.
        H=[];r=0
        for x,z in g:
            if rank([u+256*v for u,v in H+[(x,z)]])>r:H.append((x,z));r+=1
        b2=rank(sum(parity(((x&v)^(z&u))&m)<<j for j,(u,v) in enumerate(H)) for x,z in H)
        assert b2%2==0
        return S(a)+S(b)-S(a|b)-b2
    def excess(A):
        return sum(S([i]) for i in A)+S(A)-sum(S(p) for p in choices(A,2))
    assert excess(k)==2
    return deficit,S
def minimum(rows):
    for n in range(1,len(rows)+1):
        m=sum(len(set.union(*F))==10 for F in choices(rows,n))
        if m:return n,m
def run():
    ts=list(tests())
    assert len(ts)==90
    oracle=[data(k)[0] for k in triples]
    hits={}
    for t in ts:
        ds=[f(t) for f in oracle]
        assert all((d>0)==covered(t,k) for k,d in zip(triples,ds))
        hits[t]={i for i,d in enumerate(ds) if d>0}
    print('Exact witness checks',len(ts)*len(triples), 'by type',sorted(Counter((tuple(sorted(map(len,t))),len(h)) for t,h in hits.items()).items()))
    for singleton,noO,pred in [(False,False,(3,15795)),(False,True,(3,585)),(True,False,(4,10)),(True,True,(6,1))]:
        rows=[hits[t] for t in ts if (not singleton or len(t[0])==len(t[1])==1) and (not noO or 4 in t[2])]
        r=minimum(rows)
        print('singleton only',singleton,'exclude O',noO,'minimum and count',r);assert r==pred
    U=frozenset((0,1,2));F=[(frozenset([b]),U-{b},T-U) for b in U]
    assert set.union(*(hits[t if min(t[0])<min(t[1]) else (t[1],t[0],t[2])] for t in F))==set(range(10))
    for j in range(3):
        others=[t for i,t in enumerate(F) if i!=j]
        missed=[tuple(k) for k,f in zip(triples,oracle) if all(f(t)==0 for t in others)]
        assert len(missed)==1 and set(missed[0])=={j,3,4}
        print('After omitting anchor',j,'unseen triple',missed[0])
    # Merge b=0 with 4, once in Z and once in X (A7 ordering).
    test,S=data(frozenset((1,2,3)))
    def I(x,y):return S(x)+S(y)-S(x|y)
    b={0}; merged={0,4}
    extra=I(merged,{1})+I(merged,{2})-I(merged,{1,2})
    for x,z,p in [({1,2},{3,4},set()),({4,1},{2,3},b)]:
        loss=I(b,x)-I(p,x);leak=I(p,z)
        assert test((b,x,z))==0 and (loss,leak,extra)==(0,0,2)
        print('Uncovered. X',sorted(x),'P',sorted(p),'loss',loss,'leakage',leak,'excess',extra)
    print('All exact tests passed.')
if __name__=='__main__':run()
