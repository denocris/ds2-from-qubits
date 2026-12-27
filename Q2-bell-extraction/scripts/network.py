"""Exact witnesses for network G. Standard library only, no inputs from a previous archive.
Reads the network and small encoder digits from the manuscript. All ranks are finite-field
ranks except for the explicitly labelled rational elimination.
"""
from pathlib import Path
from collections import defaultdict,deque
from hashlib import sha256
from itertools import combinations
from fractions import Fraction
import re, json,sys
source=Path(__file__).with_name('Bell_extraction.tex').read_text()
T="ABCDEFGO"
vertices="abcdefghijk"
edges=source.split('% G-EDGES ')[1].splitlines()[0].split()
assert edges=='ae ec cf fb bg gd dh ha ai ib aj bk'.split()
labels=re.findall('[A-Z]+',source.split('Terminal neighbours &')[1].split('\\\\')[0])
assert len(labels)==11
edges.extend(t+w for t,S in zip(vertices,labels) for w in S)
assert len(edges)==36
def flow(S):
    g=defaultdict(lambda:defaultdict(int))
    for a,b in edges:g[a][b]+=1;g[b][a]+=1
    for t in T:
        if t in S:g['+'][t]=37
        else:g[t]['-']=37
    m=0
    while True:
        parent={'+':None};q=deque(['+'])
        while q and '-' not in parent:
            a=q.popleft()
            for b,c in g[a].items():
                if c>0 and b not in parent:parent[b]=a;q.append(b)
        if '-' not in parent:return m
        b='-'
        while b!='+':
            a=parent[b];g[a][b]-=1;g[b][a]+=1;b=a
        m+=1
sets=[''.join(t for j,t in enumerate(T) if i>>j&1) for i in range(256)]
x=[flow(S) for S in sets]
unit=lambda S,a,b:int((a in S)!=(b in S))
y=[n-unit(S,'A','B') for n,S in zip(x,sets)]
assert x==x[::-1] and [x[sets.index(t)] for t in ['A','B','AB']]==[6,5,9]
def rows(u,S):return [r for t in S for r in u[t]]
def triples():
    for a in range(1,255):
        for b in range(a+1,255):
            c=255^a^b
            if a&b==0 and b<c:yield a,b,c
assert len(list(triples()))==966

# Check the printed quaternary encoder in binary coordinates.
def vec(*S):return [int(i in S) for i in range(1,12)]
digits=re.findall(r'\\mathtt\{([0-3]{11})\}',source)
assert len(digits)==5
ds=[list(map(int,t)) for t in digits]
u=dict(A=[vec(1,3,5),vec(2,4,6),vec(1,7,9),vec(2,8,10),ds[0]],B=ds[1:],
       O=[vec(3,6),vec(7,10),vec(11)])
for j,t in enumerate('CDEFG'):u[t]=[vec(2*j+1),vec(2*j+2)]
def binrow(vals):return sum(k<<(2*i) for i,k in enumerate(vals))
def br(S):return [binrow(z) for v in rows(u,S) for z in (v,[(0,2,3,1)[x] for x in v])]
def rank2(L):
    piv={}
    for v in L:
        while v:
            k=v.bit_length()
            if k not in piv:piv[k]=v;break
            v^=piv[k]
    return len(piv)
def rank4(L):
    d=rank2(L);assert d%2==0
    return d//2
R=[rank4(br(S)) for S in sets]
assert R[-1]==11 and all(2*r==len(rows(u,S))+v for S,r,v in zip(sets,R,y))
assert [a+b-11 for a,b in zip(R,R[::-1])]==y
bad=sum(z+unit(S,'E','B')!=v for S,z,v in zip(sets,y,x));assert bad==128
def t4(U,V,W):
    a,b,c=br(U),br(V),br(W)
    w=rank4(a)+rank4(b)-rank4(a+b)
    t=rank4(a)+rank4(b)+rank4(c)-rank4([i+(i<<22) for i in a]+b+[i<<22 for i in c])
    return w,t
assert sum(t4(sets[a],sets[b],sets[c])[1]>0 for a,b,c in triples())==129
assert t4('E','BCFG','ADO')==t4('E','ADO','BCFG')==(1,1)
assert [x[sets.index(s)] for s in ['E','BCFG','ADO']]==[2,11,11]
assert [y[sets.index(s)] for s in ['E','BCFG','ADO']]==[2,10,10]
assert all(6*2*z+12*unit(S,'A','B')==12*v for S,z,v in zip(sets,y,x))
print('Quaternary encoder: 256 subsets, 129 nonzero triple intersections. E:BCFG W=1, t=1, m=0.')
print('12x in bits: 256 cuts match after AB completion. Wrong EB completion fails on',bad)

# Odd encoder. Each column is obtained by evaluating the displayed formula on a basis input.
def encode(a,b,c,d,e,l,m,h,o,i,j):
    L=h-o;P=a+b+e-L;R=c+d+e-L
    return [a,b,c,d,e,l,m,h,o,a-c-l+m,b-d+L,a+l,i-P,b+m,i+P,c+l+h,j-R,d+m+o,j+R,e+o,i,j]
vals=iter([list(r) for r in zip(*(encode(*vec(i)) for i in range(1,12)))])
odd={t:[next(vals) for _ in u[t]] for t in T}
piv=set();wrong=0
for S,z in zip(sets,y):
    v=rows(odd,S)
    wrong+=2*rank2([sum((k%2)<<i for i,k in enumerate(r)) for r in v])!=len(v)+z
    M=[list(map(Fraction,r)) for r in v];r=0
    while M:
        a=M.pop(0)
        if not any(a):continue
        j=next(i for i,t in enumerate(a) if t)
        piv.add(a[j]);r+=1
        M=[[k-b[j]*l/a[j] for k,l in zip(b,a)] for b in M]
        assert all(not (k.denominator&(k.denominator-1)) for row in M for k in row)
    assert 2*r==len(v)+z
assert piv=={-1,1,2} and wrong==38
print('Odd encoder: 256 rational ranks, pivots -1,1,2. Characteristic-two control fails on',wrong)

# A distinct witness over F_4096. Basis 1,t,...,t^11, t^12=t^6+t^4+t+1.
exp=[];log=[-1]*4096;val=1
for i in range(4095):
    assert val and log[val]==-1
    log[val]=i;exp.append(val);val<<=1
    if val>4095:val^=0x1053
assert val==1 and min(log[1:])==0
exp*=2
def mul(a,b):return exp[log[a]+log[b]] if a and b else 0
def inv(a):
    assert a
    return exp[4095-log[a]]
def dot(v,w):
    assert len(v)==len(w)
    z=0
    for a,b in zip(v,w):z^=mul(a,b)
    return z
def combine(v,c,l):
    assert len(v)==len(c)
    return [a^mul(l,b) for a,b in zip(v,c)]
def reduce_rows(M):
    piv={}
    for row in M:
        a=row[:]
        for j in range(len(a)):
            k=a[j]
            if not k:continue
            if j in piv:
                b=piv[j];a=combine(a,b,k)
            else:
                h=inv(k);piv[j]=[mul(h,x) for x in a];break
    return piv
def rank(M):return len(reduce_rows(M))
def null(M,n):
    piv=reduce_rows(M);basis=[]
    for j in range(n):
        if j in piv:continue
        v=[0]*n;v[j]=1
        for k in sorted(piv,reverse=True):v[k]=dot(piv[k],v)
        assert not any(dot(r,v) for r in M)
        basis.append(v)
    return basis
def checks(trial):
    H=[]
    for v in vertices:
        inc=[i for i,e in enumerate(edges) if v in e]
        assert len(inc)%2==0
        for r in range(len(inc)//2):
            row=[0]*36
            for i in inc:
                b=f'Bell7:{trial}:{v}:{r}:{i}'.encode('ascii')
                row[i]=int.from_bytes(sha256(b).digest(),'big')%4096
            H.append(row)
    return H
def audit(U,n,X):
    reg=[rows(U,S) for S in sets]
    R=[rank(m) for m in reg]
    assert R[-1]==n
    assert [a+b-n for a,b in zip(R,R[::-1])]==X
    assert all(2*r==len(m)+d for r,m,d in zip(R,reg,X))
    z=[0]*len(reg[-1][0])
    for a,b,c in triples():
        J=[v+v for v in reg[a]]+[v+z for v in reg[b]]+[z+v for v in reg[c]]
        assert rank(J)==R[a]+R[b]+R[c],(a,b,c)
    print('F4096 code dimension',n,'all 256 ranks and 966 zero triple intersections verified')
H=checks(0)
assert len(H)==rank(H)==24
assert rank([[0]*36]+H[1:])==23
N=null(H,36)
U={t:[[v[i] for v in N] for i,e in enumerate(edges) if t in e] for t in T}
audit(U,12,x)
# Intersect row spaces at A and B. Restrict all forms to the complement of the shared symbol.
A=U['A'];B=U['B']
rel=null([list(r) for r in zip(*(A+B))],len(A)+len(B))
assert len(rel)==1
f=[dot(rel[0][:len(A)],col) for col in zip(*A)]
rest=rows(U,T[2:]);assert rank(rest+[f])==rank(rest)+1
h=next(v for v in null(rest,12) if dot(v,f))
h=[mul(v,inv(dot(h,f))) for v in h]
assert dot(h,f)==1
V={}
for t in T:
    v=[combine(w,f,dot(w,h)) for w in U[t]]
    V[t]=list(reduce_rows(v).values())
    assert len(V[t])==len(U[t])-int(t in 'AB')
audit(V,11,y)
assert rank(U['E'])+rank(rows(U,'BCFG'))-rank(rows(U,'EBCFG'))==1
print('Trial 0, field period 4095. Erasing a check row reduces rank. E:BCFG W=1, t=0, m=1 at q=4096.')
data={'field_polynomial':'0x1053','trial':0,'edge_order':edges,'checks':H,'terminal_rows':U,'after_removal':V}
dest=Path(__file__).with_name('network_witness.json')
if '--export' in sys.argv:dest.write_text(json.dumps(data,indent=2)+'\n')
assert data==json.loads(dest.read_text())

# Recompute the large witness after restriction of scalars. No log/exp calls.
def expanded(row):
    for _ in range(12):
        yield sum(z<<(12*j) for j,z in enumerate(row))
        row=[(z<<1)^((z>>11)*0x1053) for z in row]
for W,n,targ in [(U,12,x),(V,11,y)]:
    table={t:[r for row in W[t] for r in expanded(row)] for t in T}
    blocks=[rows(table,S) for S in sets]
    ranks=list(map(rank2,blocks))
    assert ranks[-1]==12*n and all(a+b==12*(n+z) for a,b,z in zip(ranks,ranks[::-1],targ))
    assert all(2*r==len(m)+12*z for r,m,z in zip(ranks,blocks,targ))
    for a,b,c in triples():
        J=[v+(v<<144) for v in blocks[a]]+blocks[b]+[v<<144 for v in blocks[c]]
        assert rank2(J)==ranks[a]+ranks[b]+ranks[c]
    print('Binary recheck:',n*12,'input bits, 256 cuts and 966 partitions verified.')
assert all(12*len(U[t])==12*len(u[t])+12*int(t in 'AB') for t in T)
