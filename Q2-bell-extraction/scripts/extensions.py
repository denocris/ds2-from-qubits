"""State-vector and LP checks. Python, NumPy, SciPy. Absolute tolerance fixed in plan."""
from itertools import combinations as choose
import numpy as np
from scipy.optimize import linprog
from math import log2
rng=np.random.default_rng(2206)
tol=1e-8
T=set(range(5));P=list(choose(range(5),2));K=list(choose(range(5),3))
cuts=[(i,) for i in range(5)]+P
def rho(y,A):
    a=tuple(sorted(A));b=tuple(sorted(T-set(A)))
    h=y.transpose(a+b).reshape(int(np.prod([y.shape[i] for i in a])),-1)
    return h@h.conj().T
def entropy(r):
    p=np.linalg.eigvalsh(r)
    assert min(p)>=-tol and abs(sum(p)-1)<tol
    q=p[p>1.e-14]
    return -q@np.log2(q)
def coords(y):return np.array([entropy(rho(y,c)) for c in cuts])
def inequalities(v):
    s=dict(zip(cuts,v));q=[s[(i,)]+s[(j,)]-s[i,j] for i,j in P]
    m=[sum(s[p] for p in choose(t,2))-sum(s[(i,)] for i in t)-s[tuple(sorted(T-set(t)))] for t in K]
    return np.array(q+m)
A=np.stack([inequalities(v) for v in np.eye(15)],axis=1)
def distance(v):
    r=linprog([0]*15+[1],A_ub=np.block([[-A,np.zeros((20,1))],[np.eye(15),-np.ones((15,1))],[-np.eye(15),-np.ones((15,1))]]),b_ub=np.r_[np.zeros(20),v,-v],bounds=[(None,None)]*15+[(0,None)],method='highs')
    assert r.success
    return r.fun
def random_iso(m,n):
    a=rng.normal(size=(m,n))+1j*rng.normal(size=(m,n))
    return np.linalg.qr(a)[0]
def sample():
    mx=0;bad=0;cnt=0
    for _ in range(30):
        for r in [1,2,3,4]:
            d=rng.exponential(size=r);d/=sum(d);V=random_iso(4,r)
            m=(V*d**.5).reshape(2,2,r)
            ab=(V*d)@V.conj().T
            H=entropy(ab)
            cp=np.zeros((r,r,r,r))
            for i in range(r):cp[i,i,i,i]=1
            cases=[(m[:,:,:,None,None],0.),(np.einsum('abr,rijk->abijk',m,cp),H)]
            cases+=[((m@random_iso(8,r).T).reshape(2,2,2,2,2),None) for k in range(4)]
            for y,expect in cases:
                cnt+=1;assert np.max(abs(rho(y,(0,1))-ab))<tol
                v=coords(y);M=inequalities(v)[10:];delta=max(0,-min(M))
                assert delta<=H+tol
                if expect is not None:
                    mx=max(mx,abs(delta-expect));assert abs(delta-expect)<tol
                if H>tol and expect==H:bad+=int(delta>tol)
    print('Extensions tested',cnt,'max endpoint error below tolerance',mx<tol,'mixed spectral-copy counterexamples',bad)
    assert bad==90
def check3():
    best=0;num=0
    for _ in range(48):
        # ABC has three independent maximally mixed qubits. D,O hold a random isometry.
        y=(random_iso(16,8).T/np.sqrt(8)).reshape(2,2,2,4,4)
        assert np.max(abs(rho(y,[0,1,2])-np.eye(8)/8))<tol
        v=coords(y);delta=max(0,-min(inequalities(v)[10:]))
        assert delta<tol;best=max(best,delta)
        if num==0:initial=v
        num+=int(max(abs(initial-v))>tol or _==0)
    print('48 extensions with fixed ABC. Different cut vectors from first',num-1,'all pass',best<tol)
    assert num>1
def endpoints():
    for active,expected in [([1,2,3,4],1/7),([0,1,2,3,4],1/5)]:
        for p in [.01,.23,.5]:
            y=np.zeros((2,)*5);y[(0,)*5]=np.sqrt(p)
            y[tuple(int(i in active) for i in range(5))]=np.sqrt(1-p)
            h=entropy(rho(y,[0,1]));ratio=distance(coords(y))/h
            print('active',len(active),'p',p,'distance / S(AB)',round(ratio,12))
            assert abs(ratio-expected)<tol
    # Second extremal direction: tensor products add their entropy vectors.
    a=np.zeros((3,3,3,3,1),complex)
    for i in range(3):
        for j in range(3):a[i,j,(i+j)%3,(i+2*j)%3,0]=1/3
    g=np.zeros((3,)*5)
    for i in range(3):g[(i,)*5]=1/np.sqrt(3)
    v=(2*coords(g)+coords(a))/(2*log2(3))
    assert np.max(abs(v-np.array([1.5]*4+[1]+[2 if 4 not in p else 1.5 for p in P])))<tol
    print('second extremal ray, distance in normalized units',distance(v));assert abs(distance(v)-.2)<tol
def counter():
    for d in (2,3,4,8):
        r=np.zeros((d,d,d,d))
        for t in range(d):r[t,t,t,t]=1/np.sqrt(d)
        M=r.transpose(0,2,1,3).reshape(d*d,-1)
        reflected=entropy(M@M.T);joint=entropy(np.diag(np.ones(d)/d));mi=2*log2(d)-joint
        assert abs(reflected-mi)<tol and mi>0
        print('classical shared labels',d,'gap below tolerance',abs(reflected-mi)<tol,'deficit',round(mi,8))
if __name__=='__main__':
    sample();check3();endpoints();counter()

