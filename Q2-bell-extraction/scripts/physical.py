"""Independent checks for the split costs and the ordered prefix witness.
Random seed 2206, absolute tolerance 1e-8. The split tests evaluate specified
isometries only. They are not optimizations over output dimensions.
"""
import numpy as np
from itertools import combinations,product
from functools import lru_cache
from pathlib import Path
import re
tol=1e-8
rng=np.random.default_rng(2206)
def funcs(psi):
    n=psi.ndim
    assert abs(np.linalg.norm(psi)-1)<tol
    @lru_cache(None)
    def S(M):
        a=[i for i in range(n) if M>>i&1]
        b=[i for i in range(n) if i not in a]
        h=psi.transpose(a+b).reshape(int(np.prod([psi.shape[i] for i in a])),-1)
        p=np.linalg.svd(h,compute_uv=False)**2
        p=p[p>1e-14]
        return float(-p@np.log2(p))
    def I(A,B):return S(A)+S(B)-S(A|B)
    return S,I
def ghz(n):
    v=np.zeros((2,)*n);v[(0,)*n]=v[(1,)*n]=2**-.5
    return v
for p,expected in [(.499,1.99999422921599),(.5,0.)]:
    v=np.diag(np.sqrt([p,1-p]))
    S,I=funcs(v)
    deficit=I(1,2)-2*int(p==.5)
    assert abs(deficit-expected)<tol and abs(I(1,0))<tol
    print('Biased pair p',p,'deficit',round(deficit,8),'keep-all split cost zero')
S,I=funcs(ghz(5))
ex=I(1,2)+I(1,8)-I(1,10)
assert abs(ex-1)<tol
for P in (0,1):
    loss=I(1,6)-I(P,6);leak=I(P,24)
    assert abs(ex-loss-leak)<tol and min(loss,leak)<tol
    assert abs(loss-(1-P))<tol and abs(leak-P)<tol
    print('GHZ keep',P,'loss and leak',round(loss),round(leak),'I3',round(ex))
# Generic pure states with b a four-level system (P,Q), and X and Z each two qubits.
# Test all 3 x 3 nonempty y,z, including merged blocks.
for k in range(120):
    a=rng.normal(size=64)+1j*rng.normal(size=64)
    S,I=funcs((a/np.linalg.norm(a)).reshape((2,)*6))
    b,P,Q,X,Z=3,1,2,12,48
    loss=I(b,X)-I(P,X);leak=I(P,Z)
    assert min(loss,leak)>-tol
    assert abs(leak-S(P)-S(b|X)+S(Q|X))<tol
    for y,z in product((4,8,12),(16,32,48)):
        assert I(b,y)+I(b,z)-I(b,y|z)<=loss+leak+tol
print('120 generic pure inputs, 1080 anchor comparisons and 120 reduced-state leakage identities passed')
# Parse the ten printed gates. Compute entropies directly from the amplitudes.
source=Path(__file__).with_name('Bell_extraction.tex').read_text()
raw=source.split('each of the ten edges')[1].split(r'\[')[1].split(r'\]')[0]
labels=['A','B','C','d',"d'",'e',"e'",'O']
L=[tuple(labels.index(z) for z in re.findall("[A-Za-z]'?",s)) for s in raw.replace(r'\quad','').split(',')]
assert len(set(L))==len(L)==10
for omit in (False,True):
    e=[(i,j) for i,j in L if not omit or (i,j)!=(0,5)]
    psi=np.array([(-1)**sum(x[i]*x[j] for i,j in e)/16 for x in product((0,1),repeat=8)]).reshape((2,)*8)
    S,I=funcs(psi)
    a=[1,2,4,24,96]
    f=[I(a[i],a[(i+1)%5]|a[(i+2)%5]) for i in range(5)]
    p=[I(sum(a[:i]),a[i]) for i in range(1,5)]
    assert np.max(abs(np.array(p)-([0,0,3,3] if omit else [0,0,2,4])))<tol
    assert abs(sum(f)-7)<tol and abs(S(128)-1)<tol
    if not omit:
        assert np.max(abs(np.array(f)-[0,1,2,3,1]))<tol
        h=psi.reshape(32,8)
        # M and N as 5-qubit Pauli matrices, in the order ABCdd'.
        def pauli(word):
            m=np.array([[1]])
            for c in word:m=np.kron(m,{'I':np.eye(2),'X':np.array([[0,1],[1,0]]),'Z':np.diag([1,-1])}[c])
            return m
        M=pauli('IXXZZ');N=pauli('ZIZXZ')
        assert np.max(abs(h@h.T-(np.eye(32)+M)@(np.eye(32)+N)/32))<tol
    print('Amplitude check omit Ae',omit,'twice H',round(sum(f)),'prefix MI',list(map(round,p)))
for n in range(5,2002,2):
    k=n//2
    pos=[i*n//5 for i in range(5)]
    assert all([j for j in range(1,5) if 0<(pos[(i+j)%5]-pos[i])%n<=k]==[1,2] for i in range(5))
print('Window spacing at all odd lengths 5 to 2001 passed.')
# Six unit singleton values after all atomic Bell edges have been removed.
triples=[1+(1<<i)+(1<<j) for i,j in combinations(range(1,6),2)]
parts={tuple(sorted(sum(1<<j for j in range(6) if p[j]==k) for k in range(4))) for p in product(range(4),repeat=6) if len(set(p))==4}
assert len(parts)==65
pop=lambda x:bin(x).count('1')
valid=[]
for w in range(1024):
    s=[min(pop(i),6-pop(i)) for i in range(64)]
    for j,h in enumerate(triples):
        if w>>j&1:s[h]=s[63-h]=1
    if any(s[a]+s[b]+s[c]+s[d]>s[a|b]+s[a|c]+s[b|c] for a,b,c,d in parts):continue
    valid.append(w)
    for i in range(64):
        if not w:cost=min(pop(i),pop(i^63))
        else:
            h=triples[w.bit_length()-1]
            cost=min(pop(i^(a*h)^(b*(63^h)))+(a!=b) for a,b in product([0,1],repeat=2))
        assert cost==s[i]
assert valid==[0]+[1<<i for i in range(10)]
print('Six active terminals: 1024 patterns screened by 65 partitions, 11 survive, 704 cuts rebuilt.')

rng=np.random.default_rng(2206)
detected=0
for k in (1,2,3):
    n=2*k+1
    for _ in range(30):
        a=rng.normal(size=1<<(n+2))+1j*rng.normal(size=1<<(n+2))
        S,I=funcs((a/np.linalg.norm(a)).reshape((2,)*(n+2)))
        P,Q,O=1,2,3
        A=[1<<(i+2) for i in range(n)]*2
        W=[sum(A[j:j+k]) for j in range(n)]
        R=sum(A[k:n])
        def cond(a,b,c):return I(a,b|c)-I(a,c)
        C=sum(S(W[j]|A[j+k])-S(W[j]) for j in range(n))-S(O)
        cost=cond(Q,W[0],P)+I(P,R)
        partial=sum(cond(P,A[j+k],W[j])+cond(Q,A[j],P|W[j+1]) for j in range(k))
        end=cond(P,R^W[k],W[k])
        assert abs(C+cost-partial-end)<tol and min(end,partial,cost)>-tol
        detected+=abs(C+cost-partial)>tol
assert detected>0
print('90 cyclic slack identities passed, missing final term detected in',detected)
