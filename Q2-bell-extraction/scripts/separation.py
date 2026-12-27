"""Independent check of network G, Appendix D, and the orbit-8 entropy expansion."""
from itertools import combinations as choose
from fractions import Fraction as Q
from pathlib import Path
from collections import Counter
import re,sys
def key(S):return ''.join(sorted(set(S)))
def add(v,S,n):
    if S:v[key(S)]+=n
def mi(v,a,b,c='',sign=1):
    for S,k in [(a+c,1),(b+c,1),(c,-1),(a+b+c,-1)]:add(v,S,k*sign)
# Table 1, row 8 of arXiv:1903.09148, checked against the public PDF.
target=Counter('AD BC ABE ACE ADE BDE CDE'.split())
target.subtract('A B C D AE DE BCE ABDE ACDE'.split())
actual=Counter()
mi(actual,'B','A','DE');mi(actual,'B','E','C');mi(actual,'A','D','CE')
mi(actual,'B','AE',sign=-1);mi(actual,'A','D',sign=-1)
assert {s:n for s,n in actual.items() if n}==dict(target)
actual['AD']-=1;assert actual['AD']!=target['AD']
print('Facet 8 holds coefficientwise. Mutation detected.')
tex=Path(sys.argv[1]).read_text()
def row(c):
    return re.search(r' '+c+r'&=\(([^)]+)\)',tex.split('Orienting cuts away')[1])[1].split(',')
L=row('L');R=row('R');a=list(map(int,row('a')));b=list(map(int,row('b')))
f=[list(map(int,x)) for x in re.findall(r'\b[0-9]{11}\b',tex.split('% BEGIN-DATA')[1].split('% END-DATA')[0])]
assert len(f)==128 and len(L)==len(a)==7 and len(b)==len(R)==11
assert all(x<=cap for p in f for x,cap in zip(p,b))
T='ABCDEFGO'
def valid(table):
    for h in T:
        u=sum((h in s)<<i for i,s in enumerate(L))
        if table[u]!=[n*int(h in s) for n,s in zip(b,R)]:return False
    return True
assert valid(f)
mut=[r[:] for r in f];mut[0][0]=1;assert not valid(mut)
for p,q in choose(range(128),2):
    assert sum(abs(x-y) for x,y in zip(f[p],f[q]))<=sum(n for i,n in enumerate(a) if (p^q)>>i&1)
print('8 boundary checks, 8128 pairs, zero-input mutation detected.')
E='ae ec cf fb bg gd dh ha ai ib aj bk'.split()
labels=re.findall('[A-Z]+',tex.split('Terminal neighbours &')[1].split('\\\\')[0])
assert len(labels)==11
E+=[k+r for k,h in zip('abcdefghijk',labels) for r in h]
assert len(E)==36
# Minimize over internal assignments first. Independent per-terminal costs.
cut=[100]*256
for q in range(2048):
    def val(c):return q>>(ord(c)-97)&1
    base=sum(val(i)^val(j) for i,j in E if j.islower())
    arr=[base]
    for k in T:
        n=[val(i) for i,j in E if j==k]
        arr=[v+sum(n) for v in arr]+[v+len(n)-sum(n) for v in arr]
    cut=list(map(min,cut,arr))
assert all(cut[i]==cut[255-i] for i in range(256))
def x(S):return cut[sum(1<<T.index(h) for h in set(S))]
def W(s):return sum(n*s(t) for t,n in zip(L,a))-sum(n*s(t) for t,n in zip(R,b))
def e(s):return sum(n*s(t) for t,n in zip('ACDE BCDF BCEG ACFG B ADE ACEF BCDEF ACDG AFG BCEFG'.split(),[5,4,4,5,-4,-2,-3,-2,-1,-2,-2]))
def old(s):return e(s)-sum(n*(s(h)+s('O')-s(h+'O')) for h,n in zip('CDG',(5,2,2)))
for i in range(1,128):
    y=lambda S:int(sum(1<<T.index(t) for t in set(S)) in (i,255-i))
    assert old(y)==W(y)
assert [x(t) for t in ['A','B','AB']]==[6,5,9]
def unit(S):return int(('A' in S)!=('B' in S))
def y(S):return x(S)-unit(S)
assert all(y(i)+y(j)==y(i+j) for i,j in choose(T,2))
for r in [Q(0),Q(1,2),Q(1),Q(2)]:
    z=lambda S:y(S)+r*unit(S)
    print('restored',r,'e',e(z),'W',W(z))
    assert W(z)==e(z)==2*(r-1)
print('256 graph cuts, 127 independent coefficients, 28 residual mutual informations passed.')

w={i+j:W(lambda S:int((i in S)!=(j in S))) for i,j in choose(T,2)}
assert w['AB']==2 and w['AC']==w['BD']==0 and all(w[i+'O']==0 for i in 'BCDEFG')
print('W responses in order AB, AC, BD, BO, CO, DO, EO, FO, GO:',[w[t] for t in 'AB AC BD BO CO DO EO FO GO'.split()])
