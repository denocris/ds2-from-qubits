"""Exact integer checks reading both sign certificates from the manuscript.
No floating point calculations. Usage: python3 -I layers.py Bell_extraction.tex
"""
from itertools import product,combinations,combinations_with_replacement
from pathlib import Path
from fractions import Fraction as Q
import re,sys
D=(-1,0,1); P=list(combinations(range(5),2)); order=list(combinations_with_replacement(D,2))
def parse(tex):
    body=tex.split('% BEGIN-LAYERS')[1].split('% END-LAYERS')[0]
    base={k:[{'-':-1,'.':0,'+':1}[a] for a in ss+pp] for k,ss,pp in re.findall(r'\\layerrow\{(\d{3})\}\{([+\-.]{3})\}\{([+\-.]{6})\}',body)}
    more={}
    body=tex.split('% BEGIN-STRICT')[1].split('% END-STRICT')[0]
    for line in body.strip().splitlines():
        k,*vs=line.strip().rstrip('\\').replace(' ','').split('&')
        assert len(vs)==9 and k not in more
        more[k]=[None if v=='.' else int(v) for v in vs]
    return base,more
def vec(u,v):
    s=[(sum(v)-v[i]+sum(u[p] for p in P if i in p))/2 for i in range(5)]
    return s+[s[i]+s[j]-u[(i,j)] for i,j in P]
def f(x):
    u={};M={}
    for i,j in P:
        p=(i,j);U=[a for a in range(5) if a not in p]
        u[p]=x[i]+x[j]-x[5+P.index(p)]
        M[p]=sum(x[5+P.index(pair)] for pair in combinations(U,2))-sum(x[h] for h in U)-x[5+P.index(p)]
    return u,M
def graphs(x):
    u,M=f(x)
    h=[x[i]-sum(u[p] for p in P if i in p)/2 for i in range(5)]
    v=[sum(h)/2-2*t for t in h]
    stars=[]
    if min(v)<0:
        k=v.index(min(v));c=-v[k];stars.append([c*(1+(i==k)) for i in range(5)])
        v=[0 if i==k else v[i]-c for i in range(5)]
    stars.extend([[a/2 if i!=k else Q(0) for i in range(5)] for k,a in enumerate(v) if a>0])
    assert min(v)>=0 and min(u.values())>=0
    for z in product([0,1],repeat=5):
        edge=sum(u[p]/2 for p in P if z[p[0]]!=z[p[1]])
        # Each independent interior vertex is tested on both shores.
        val=edge+sum(min(sum(c[i] for i in range(5) if z[i]!=b) for b in (0,1)) for c in stars)
        K=tuple(i for i in range(5) if z[i]==(1 if sum(z)<=2 else 0))
        expect=0 if not K else x[K[0]] if len(K)==1 else x[5+P.index(K)]
        assert val==expect
def reserve(w):return {p:max(0,max(-w[i]-w[j] for i,j in P if i not in p and j not in p)) for p in P}
def run(tex):
    base,more=parse(tex)
    hit=set();used=set();bad=0;worst=0
    for w in product(D,repeat=5):
        k=''.join(str(w.count(c)) for c in D)
        d=max(0,max(-w[i]-w[j] for i,j in P));r=reserve(w)
        s=vec(r,list(map(Q,w)))
        u,m=f(s)
        assert u==r and all(m[i,j]==w[i]+w[j] for i,j in P)
        if d:hit.add(k)
        def fix(tab,N,limit):
            row=tab[k] if d else [0]*9
            a=[row[x+1] for x in w]+[row[3+order.index(tuple(sorted((w[i],w[j]))))] for i,j in P]
            assert None not in a and max(map(abs,a))<=limit
            y=[p+Q(d*q,N) for p,q in zip(s,a)]
            return y
        y=fix(base,5,1)
        assert all(t>=0 for r0 in f(y) for t in r0.values())
        if d and k=='401':
            alter={**base,'401':base['401'].copy()}
            alter['401'][3]=1
            assert min(min(b.values()) for b in f(fix(alter,5,1)))>=0
        if d and k[0]<'4':
            used.add(k);y=fix(more,13,2)
        assert all(t>=0 for r0 in f(y) for t in r0.values())
        graphs(y)
        diff=max(abs(a-b) for a,b in zip(s,y));gamma=max(0,-2*sorted(w)[3])
        assert diff<=Q(gamma,5)+Q(2*(d-gamma),13)
        if d and gamma==d:assert diff==Q(d,5)
        if d and k[0]<'4':
            worst=max(worst,diff/d)
            # Zero out all pair corrections to test whether verification detects a broken proof.
            damaged=y[:5]+s[5:]
            bad+=any(t<0 for h in f(damaged) for t in h.values())
    assert hit==set(base) and used==set(more) and bad>0
    print(len(hit),'base and',len(used),'refined types, 243 labelled layers,',243*32,'reconstructed cuts')
    print('Maximum refined small-layer radius',worst,'corrupted-layer failures',bad)
    # Exact obstruction to 3/20, via SA(01)+MMI(02)+MMI(12).
    for w in [(-1,-1,-1,1,1),(-1,0,0,1,1)]:
        def witness(x):
            u,M=f(x)
            return u[0,1]+M[0,2]+M[1,2] if w[1]<0 else u[1,2]+M[0,1]+M[0,2]
        norm=sum(abs(witness([int(i==j) for i in range(15)])) for j in range(15))
        s=vec(reserve(w),list(map(Q,w)))
        d=-min(f(s)[1].values());v=-witness(s)
        assert Q(v,norm*d)==Q(2,13)>Q(3,20)
        print('3/20 obstruction',w,'slack',-v,'coefficient norm',norm,'ratio',Q(v,norm*d))
    for w in [(-1,-1,-1,-1,1),(-1,-1,-1,1,1),(-1,-1,-1,-1,-1)]:
        s=vec({p:r+3 for p,r in reserve(w).items()},list(map(Q,w)))
        a,b=f(s);d=-min(b.values())
        print('positive edge shift, v',w,'delta',d,'gamma',max(0,-2*sorted(w)[3]))
    print('All exact layer checks passed.')
if __name__=='__main__':run(Path(sys.argv[1]).read_text())

if __name__=='__main__':
    import json
    tex=Path(sys.argv[1]).read_text()
    one,two=parse(tex)
    def row(c):
        return re.search(r' '+c+r'&=\(([^)]+)\)',tex.split('Orienting cuts away')[1])[1].split(',')
    data=dict(layer_columns=['-','0','+','--','-0','-+','00','0+','++'],base=one,refined=two,
              contraction=dict(L=row('L'),a=list(map(int,row('a'))),R=row('R'),b=list(map(int,row('b'))),
                               words=re.findall(r'\b[0-9]{11}\b',tex.split('% BEGIN-DATA')[1].split('% END-DATA')[0])))
    assert len(data['contraction']['words'])==128
    where=Path(__file__).with_name('certificates.json')
    if '--export' in sys.argv:where.write_text(json.dumps(data,indent=2)+'\n')
    assert json.loads(where.read_text())==data
    print('Printed certificate data match certificates.json')
